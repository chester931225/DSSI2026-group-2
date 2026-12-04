"""Offline descriptive road/name/candidate inventory. No traffic values read."""
from ater1_control import *
import itertools,collections,math
import numpy as np,pandas as pd,geopandas as gpd,shapely as sh
from pyproj import Transformer
def lines(g):
 if g is None or g.is_empty:return []
 if g.geom_type in ['LineString','LinearRing']:return [g]
 return [p for child in getattr(g,'geoms',[]) for p in lines(child)]
def union(gs):
 p=[x for g in gs for x in lines(g)]
 return sh.union_all(p) if p else sh.LineString()
def key_for(r):return siteid(r)
def main():
 protocol=read(OUT/'ater1_protocol.json')
 for p,v in protocol['inputs'].items():assert sha(ROOT/p)==v['sha256'],p
 assert not (OUT/'city_summary.csv').exists(),'Do not overwrite completed inventory'
 bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');assert len(bd)==456 and bd.crs.to_epsg()==3826
 bd['vid']=bd.CPTVID.astype(str);city=sh.union_all(bd.geometry.array)
 roads=gpd.read_file(ROOT/'data/temp/unit62a/regional_roads.gpkg');assert roads.crs.to_epsg()==3826
 assert sha(ROOT/'data/temp/unit62a/regional_roads.gpkg')==read(ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility/regional_road_read.json')['cache_sha256']
 roads=roads.loc[roads.geometry.intersects(city)].copy();roads['name_original']=roads['name'].fillna('');roads['name_exact']=roads.name_original.map(clean);roads['family']=roads.name_original.map(family)
 famclasses={k:set(g.fclass) for k,g in roads.groupby('family') if k}
 selected=roads.loc[roads.fclass.isin(SENS)].copy().reset_index(drop=True)
 selected.geometry=sh.intersection(selected.geometry.array,city);selected=selected.loc[sh.length(selected.geometry.array)>0].reset_index(drop=True)
 selected.to_file(OUT/'selected_road_lines.gpkg',layer='fixed_snapshot_selected_lines',driver='GPKG')
 # Inherited exact shared-boundary exclusion, no geography repair.
 vgeoms=np.asarray(bd.geometry.array,dtype=object);vtree=sh.STRtree(vgeoms);edges=[[] for _ in bd.index]
 for i,j in vtree.query(vgeoms,predicate='intersects').T:
  if i>=j:continue
  e=union([vgeoms[i].boundary.intersection(vgeoms[j].boundary)])
  if e.length:edges[i].append(e);edges[j].append(e)
 shared=[union(g) for g in edges]
 tree=sh.STRtree(selected.geometry.array);vp=[];roadv=[]
 for i,v in enumerate(vgeoms):
  ids=tree.query(v,predicate='intersects');clips=sh.intersection(selected.geometry.array[ids],v)
  effective=[g.difference(shared[i]) for g in clips]
  vp.append((ids,effective))
  for fam in sorted({selected.family.iloc[k] for k in ids}):
   for version,classes in [('base6',BASE),('plus_secondary8',SENS)]:
    ll=union([g for k,g in zip(ids,effective) if selected.family.iloc[k]==fam and selected.fclass.iloc[k] in classes]).length
    if ll>0:roadv.append(dict(version=version,village_id=bd.vid.iloc[i],road_family=fam or None,effective_length_m=ll))
 print('Fixed road and456-village geometry complete',flush=True)
 stations=csvread(ACQ/'survey_station_inventory.csv');old=csvread(ACQ/'osm_name_match_candidates.csv');oldmap={r['station_key']:r for r in old}
 assert len(stations)==len(oldmap)==525 and len({r['station_key'] for r in stations})==525
 groups=collections.defaultdict(list)
 for r in stations:groups[key_for(r)].append(r)
 sites=[];site_of={}
 for k,rr in sorted(groups.items()):
  site={'site_proxy':k,'category':rr[0]['category'],'original_names':sorted({r['station_name_raw'] for r in rr}),'source_records':[r['station_key'] for r in rr],'years':sorted({r['calendar_year'] for r in rr}),'name_tokens_exact':tokens(rr[0]['station_name_raw']),'record_count':len(rr),'downloaded_primary_files':sum(int(r['downloaded_primary_files']) for r in rr),'failed_primary_files':sum(int(r['failed_primary_files']) for r in rr),'physical_site_confirmed':False}
  site['road_families']=list(dict.fromkeys(family(t) for t in site['name_tokens_exact']))
  site['source_record_count2024']=sum(r['calendar_year']=='2024' for r in rr);site['source_record_count2025']=sum(r['calendar_year']=='2025' for r in rr)
  site['legacy_candidate_village_ids']=sorted(set(v for r in rr for v in json.loads(oldmap[r['station_key']]['candidate_village_ids'])))
  sites.append(site)
  for r in rr:site_of[r['station_key']]=site
 write('survey_site_proxy_inventory.csv',sites)
 write('catalogue_record_site_crosswalk.csv',[dict(station_key=r['station_key'],calendar_year=r['calendar_year'],category=r['category'],physical_station_code=r['physical_station_code'],station_name_raw=r['station_name_raw'],site_proxy=key_for(r),downloaded_primary_files=int(r['downloaded_primary_files']),failed_primary_files=int(r['failed_primary_files']),legacy_name_match_status=oldmap[r['station_key']]['status'],legacy_geometric_candidates=int(oldmap[r['station_key']]['geometric_crossing_candidate_count'])) for r in stations])
 # Original Node-Way evidence, never a survey location certification.
 wanted={x for s in sites for x in s['road_families']};ways={};nw=collections.defaultdict(set);xy={}
 with (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8') as f:
  for line in f:
   w=json.loads(line);fam=family(w['tags'].get('name',''))
   if fam not in wanted:continue
   w['family']=fam;ways[int(w['way_id'])]=w
   for n,coord in zip(w['node_ids'],w['coordinates_lonlat']):nw[n].add(int(w['way_id']));xy[n]=coord
 possible={n for n,ww in nw.items() if len({ways[w]['family'] for w in ww})>=2}
 diagnostics={}
 with (ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   n=int(r['node_id'])
   if n in possible and int(r['physical_branch_count'])>=3:diagnostics[n]=r
 tr=Transformer.from_crs(4326,3826,always_xy=True)
 for n in diagnostics:xy[n]=tr.transform(*xy[n])
 family_nodes=collections.defaultdict(set)
 for n in diagnostics:
  for w in nw[n]:family_nodes[ways[w]['family']].add(n)
 nodes=[];node_by_site=collections.defaultdict(list);incident=[]
 for site in sites:
  if site['category'] not in ['intersections','pedestrians'] or len(site['road_families'])<2:continue
  cand=set()
  for a,b in itertools.combinations(site['road_families'],2):cand|=family_nodes[a]&family_nodes[b]
  for n in sorted(cand):
   fs=set(site['road_families']);ww=[w for w in nw[n] if ways[w]['family'] in fs]
   local={fam:sorted({ways[w]['tags']['highway'] for w in ww if ways[w]['family']==fam}) for fam in sorted(fs) if any(ways[w]['family']==fam for w in ww)}
   pt=sh.Point(*xy[n]);hits=vtree.query(pt,predicate='covered_by');interior=vtree.query(pt,predicate='within');d=diagnostics[n]
   rec=dict(site_proxy=site['site_proxy'],node_id=n,x=pt.x,y=pt.y,matched_road_families=sorted(local),required_families=site['road_families'],all_named_families_present=set(local)==fs,local_family_classes=local,way_ids=ww,compatible_village_ids=sorted(bd.vid.iloc[hits]),unique_strict_village=bd.vid.iloc[interior[0]] if len(hits)==len(interior)==1 else None,physical_branch_count=int(d['physical_branch_count']),candidate_type=d['candidate_type'],uncertainty_reason=d['uncertainty_reason'],grade_signatures=d['grade_signatures'],survey_position_confirmed=False)
   nodes.append(rec);node_by_site[site['site_proxy']].append(rec)
   for w in ww:
    way=ways[w]
    if way['tags']['highway'] not in SENS:continue
    for ix,nid in enumerate(way['node_ids']):
     if nid!=n:continue
     for j in [ix-1,ix+1]:
      if not 0<=j<len(way['node_ids']):continue
      coords=tr.transform(*way['coordinates_lonlat'][j]);line=sh.LineString([xy[n],coords]).intersection(city)
      if line.length:incident.append(dict(site_proxy=site['site_proxy'],node_id=n,way_id=w,neighbor_node_id=way['node_ids'][j],fclass=way['tags']['highway'],family=way['family'],geometry=line))
 write('original_node_candidate_inventory.csv',nodes)
 ig=gpd.GeoDataFrame(incident,geometry='geometry',crs=3826);ig.to_file(OUT/'candidate_adjacent_original_edges.gpkg',driver='GPKG',layer='candidate_edges_not_monitored')
 print('Original Node candidates',len(nodes),'incident edge records',len(incident),flush=True)
 # Existing planar candidates remain a different evidence tier.
 planar=csvread(ACQ/'unconfirmed_geometric_crossings.csv');planar_site=collections.defaultdict(list)
 for r in planar:
  if r['station_key'] in site_of:planar_site[site_of[r['station_key']]['site_proxy']].append(r)
 # Carry prior G1 operational complexes; do not certify new coordinates.
 g1=collections.defaultdict(set);g1nodes=collections.defaultdict(set)
 for r in csvread(PILOT/'pilot_geographic_station_year_registry.csv'):
  if r['geographic_qualification']!='G1':continue
  yy='2024' if r['survey_year']=='113' else '2025';key=f"{r['survey_year']}/intersections/{r['station_id_original']}"
  site=site_of[key];g1[(site['site_proxy'],yy)].update(json.loads(r['compatible_village_ids']));g1nodes[site['site_proxy']].update(json.loads(r['selected_original_node_ids']))
 write('existing_G1_operational_complexes.csv',[dict(site_proxy=k[0],calendar_year=k[1],compatible_village_ids=sorted(v),original_node_ids=sorted(g1nodes[k[0]]),status='PREVIOUS_TV_P1_G1_OPERATIONAL_COMPLEX_ONLY',official_coordinate=False,qualified_flow_coverage=None) for k,v in sorted(g1.items())])
 roadrows=[];classrows=[];vrows=[];summary=[];type_rows=[];typereg=[];candidate_vrows=[];rankrows=[];versiongeoms={}
 village_families=collections.defaultdict(set)
 for r in roadv:
  if r['road_family']:village_families[(r['version'],r['village_id'])].add(r['road_family'])
 b3=pd.read_csv(ROOT/'data/processed/taipei_dataset_b3.csv',usecols=['village_id','osm_major_road_length_m'],dtype={'village_id':str});base_lookup=b3.set_index('village_id').osm_major_road_length_m.to_dict()
 def membership(period):return [s for s in sites if period=='2024_2025_union' or period in s['years']]
 def classify(fams,cls,local=None):
  if len(fams)<2:return 'UNRESOLVED_INSUFFICIENT_NAMED_BRANCHES'
  look=local if local is not None else famclasses
  if any(f not in look for f in fams):return 'UNRESOLVED_UNMATCHED_NAME_OR_BRANCH'
  m=sum(bool(set(look[f])&set(cls)) for f in fams)
  return 'MAJOR_MAJOR' if m>=2 else 'MAJOR_OTHER' if m==1 else 'NON_MAJOR'
 for version,classes in [('base6',BASE),('plus_secondary8',SENS)]:
  rr=selected.loc[selected.fclass.isin(classes)].copy();whole=union(rr.geometry);versiongeoms[version]=whole
  byfam={k:g for k,g in rr.groupby('family') if k};byexact={k:g for k,g in rr.groupby('name_exact') if k}
  nm=union(rr.loc[rr.family!=''].geometry);unnamed=union(rr.loc[rr.family==''].geometry)
  effective=[];inclusive=[]
  for i,(ids,geoms) in enumerate(vp):
   gg=union([g for k,g in zip(ids,geoms) if selected.fclass.iloc[k] in classes]);effective.append(gg)
   inclusive.append(whole.intersection(vgeoms[i]))
  if version=='base6':
   errors=[abs(g.length-base_lookup[vid]) for vid,g in zip(bd.vid,effective)]
   assert max(errors)<=.1,('B3 road policy mismatch',max(errors))
   assert sum(g.length>0 for g in effective)==218
   save('B3_218_village_reconciliation.json',{'matched_villages':456,'positive_villages':218,'max_length_difference_m':max(errors),'effective_sum_m':sum(g.length for g in effective),'old_effective_sum_m':sum(base_lookup.values()),'tolerance_m':.1})
  for period in PERIODS:
   ss=membership(period);ssmap={s['site_proxy']:s for s in ss};allf={f for s in ss for f in s['road_families']};alln={n for s in ss for n in s['name_tokens_exact']};vehiclef={f for s in ss if s['category']!='pedestrians' for f in s['road_families']}
   matchedf=set(byfam)&allf;matchedn=set(byexact)&alln
   name_geom=union(rr.loc[rr.family.isin(matchedf)].geometry);exact_geom=union(rr.loc[rr.name_exact.isin(matchedn)].geometry);vehicle_geom=union(rr.loc[rr.family.isin(vehiclef)].geometry)
   applicable_nodes=[n for n in nodes if n['site_proxy'] in ssmap and ssmap[n['site_proxy']]['category']=='intersections' and any(set(c)&set(classes) for c in n['local_family_classes'].values())]
   applicable_key={(n['site_proxy'],n['node_id']) for n in applicable_nodes}
   aa=ig.loc[ig.site_proxy.isin(ssmap)&ig.fclass.isin(classes)&np.array([(s,n) in applicable_key for s,n in zip(ig.site_proxy,ig.node_id)])]
   edge_union=union(aa.geometry);common_edges=union([edge_union.intersection(whole)])
   nodal_v=collections.defaultdict(set);planar_v=collections.defaultdict(set);g1v=collections.defaultdict(set);edge_v=collections.defaultdict(set);section_v=collections.defaultdict(set)
   for n in applicable_nodes:
    for vid in n['compatible_village_ids']:nodal_v[vid].add(n['site_proxy'])
   for site in ss:
    k=site['site_proxy']
    if site['category'] in ['intersections','roundabouts','road_sections'] and set(site['road_families'])&set(byfam):
     for p in planar_site[k]:
      pt=sh.Point(float(p['x_3826']),float(p['y_3826']))
      if whole.distance(pt)<=1e-6:
       for vid in json.loads(p['covered_village_ids']):planar_v[vid].add(k)
    for yy in (['2024','2025'] if period=='2024_2025_union' else [period]):
     if set(site['road_families'])&set(byfam):
      for vid in g1.get((k,yy),set()):g1v[vid].add(k)
   for k,gg in aa.groupby('site_proxy'):
    line=union(gg.geometry)
    for i in vtree.query(line,predicate='intersects'):
     if line.intersection(effective[i]).length>0:edge_v[bd.vid.iloc[i]].add(k)
   for fam,gg in byfam.items():
    matched=[s for s in ss if fam in s['road_families']]
    stats={c:sum(s['category']==c for s in matched) for c in ['intersections','roundabouts','road_sections','pedestrians']}
    rg=union(gg.geometry);fmnames=sorted(set(gg.name_exact));length=rg.length
    roadrows.append(dict(version=version,period=period,road_family=fam,original_full_names=sorted(set(gg.name_original)),classes=sorted(set(gg.fclass)),length_m=length,strict_names_any_survey=[n for n in fmnames if n in alln],family_name_present_in_survey=bool(matched),strict_name_present_in_survey=any(n in alln for n in fmnames),intersection_site_proxies=stats['intersections'],road_section_site_proxies=stats['road_sections'],roundabout_site_proxies=stats['roundabouts'],pedestrian_site_proxies=stats['pedestrians'],all_category_site_proxies=len(matched),vehicle_site_proxies=sum(stats[c] for c in ['intersections','roundabouts','road_sections']),site_proxies=[s['site_proxy'] for s in matched],catalogue_record_count=sum(sum(period=='2024_2025_union' or r['calendar_year']==period for r in groups[s['site_proxy']]) for s in matched),name_associated_length_m=length if matched else 0,actual_monitored_length_m=None,qualified_flow_length_m=None,evidence='NAME_ASSOCIATION_NOT_CONTINUOUS_MONITORING'))
   for cls in classes:
    cc=rr.loc[rr.fclass==cls];cg=union(cc.geometry);mg=union(cc.loc[cc.family.isin(matchedf)].geometry)
    names=set(cc.family)-{''}
    classrows.append(dict(version=version,period=period,osm_class=cls,road_family_count=len(names),length_m=cg.length,unnamed_length_m=union(cc.loc[cc.family==''].geometry).length,named_families_in_survey=len(names&allf),name_fraction=len(names&allf)/len(names) if names else None,name_associated_length_m=mg.length,name_associated_length_fraction=mg.length/cg.length if cg.length else None,actual_monitored_length_fraction=None))
   inter=[s for s in ss if s['category']=='intersections'];ct=collections.Counter()
   for site in inter:
    typ=classify(site['road_families'],classes);ct[typ]+=1
    local_candidates=node_by_site[site['site_proxy']];localtypes=[classify(site['road_families'],classes,n['local_family_classes']) for n in local_candidates]
    possible_types=sorted(set(localtypes));resolution=possible_types[0] if len(possible_types)==1 else 'UNRESOLVED_MIXED_OR_NO_NODE_CANDIDATES'
    typereg.append(dict(version=version,period=period,site_proxy=site['site_proxy'],road_families=site['road_families'],family_city_class_sets={f:sorted(famclasses.get(f,set())) for f in site['road_families']},name_screen_type=typ,node_candidate_count=len(local_candidates),node_candidate_type_set=possible_types,node_candidate_consensus=resolution,physical_intersection_type_confirmed=None,limitation='A road family can change class along its length; name screening and unverified local Node topology are separate. Grade/branch uncertainty is retained.'))
   for typ,n in sorted(ct.items()):type_rows.append(dict(version=version,period=period,name_screen_type=typ,site_proxy_count=n,all_intersection_site_proxies=len(inter),fraction_all_intersections=n/len(inter),evidence='NAME_SCREEN_ONLY_NOT_CONFIRMED_LOCAL_JUNCTION_TYPE'))
   for i,row in bd.iterrows():
    vid=row.vid;L=effective[i].length;nameL=name_geom.intersection(effective[i]).length;adjL=common_edges.intersection(effective[i]).length
    section_sites=[s['site_proxy'] for s in ss if s['category']=='road_sections' and set(s['road_families'])&village_families[(version,vid)]]
    # Name-corridor section candidates do not acquire a point or monitored segment.
    node_ids=sorted(nodal_v[vid]);adj_ids=sorted(edge_v[vid]);direct=sorted(set(node_ids)|planar_v[vid]|g1v[vid]);potential=sorted(set(direct)|set(adj_ids))
    vrows.append(dict(version=version,period=period,village_id=vid,district_name=row.TNAME,village_name=row.VNAME,original_base218=base_lookup[vid]>0,major_effective_length_m=L,major_inclusive_length_m=inclusive[i].length,major_shared_boundary_length_m=inclusive[i].intersection(shared[i]).length,name_associated_major_length_m=nameL,name_association_potential_fraction=nameL/L if L else None,original_node_candidate_site_count=len(node_ids),original_node_candidate_site_ids=node_ids,planar_crossing_candidate_site_count=len(planar_v[vid]),planar_crossing_candidate_site_ids=sorted(planar_v[vid]),existing_G1_compatible_complex_count=len(g1v[vid]),existing_G1_site_ids=sorted(g1v[vid]),direct_candidate_site_count=len(direct),direct_candidate_site_ids=direct,incident_original_edge_potential_site_count=len(adj_ids),incident_original_edge_potential_site_ids=adj_ids,any_direct_or_incident_potential_count=len(potential),unlocated_road_section_name_corridor_sites=section_sites,unlocated_road_section_name_corridor_count=len(section_sites),candidate_incident_common_SHP_length_m=adjL,candidate_incident_length_fraction=adjL/L if L else None,confirmed_official_station_count=None,actual_monitored_length_m=None,qualified_flow_coverage_fraction=None,warning='Candidate counts/lengths only. G1 is operational compatible complex. Same-name section station is unlocated. No flow estimation.'))
   vv=[r for r in vrows if r['version']==version and r['period']==period];orig=[r for r in vv if r['original_base218']]
   summary.append(dict(version=version,period=period,network_snapshot=protocol['network_snapshot'],road_family_count=len(byfam),exact_road_name_count=len(byexact),total_city_union_length_m=whole.length,named_road_union_length_m=nm.length,unnamed_road_union_length_m=unnamed.length,family_names_in_all_survey=len(matchedf),family_name_fraction=len(matchedf)/len(byfam),exact_names_in_all_survey=len(matchedn),exact_name_fraction=len(matchedn)/len(byexact),family_name_associated_length_m=name_geom.length,family_name_associated_length_fraction=name_geom.length/whole.length,exact_name_associated_length_m=exact_geom.length,exact_name_associated_length_fraction=exact_geom.length/whole.length,vehicle_only_name_associated_length_m=vehicle_geom.length,vehicle_only_name_associated_length_fraction=vehicle_geom.length/whole.length,all_category_site_proxies=len(ss),intersection_site_proxies=len(inter),roundabout_site_proxies=sum(s['category']=='roundabouts' for s in ss),road_section_site_proxies=sum(s['category']=='road_sections' for s in ss),pedestrian_site_proxies=sum(s['category']=='pedestrians' for s in ss),villages_with_positive_selected_length=sum(r['major_effective_length_m']>0 for r in vv),original218_direct_candidate_villages=sum(r['direct_candidate_site_count']>0 for r in orig),original218_incident_edge_potential_villages=sum(r['incident_original_edge_potential_site_count']>0 for r in orig),original218_any_direct_or_incident_villages=sum(r['any_direct_or_incident_potential_count']>0 for r in orig),original218_section_name_only_potential_villages=sum(r['unlocated_road_section_name_corridor_count']>0 for r in orig),original218_existing_G1_compatible_villages=sum(r['existing_G1_compatible_complex_count']>0 for r in orig),candidate_incident_PBF_union_length_m=edge_union.length,candidate_incident_common_SHP_length_m=common_edges.length,original_node_candidate_sites=len({n['site_proxy'] for n in applicable_nodes}),actual_monitored_road_length_m=None,qualified_traffic_coverage_fraction=None,formal_progress_percent=87,P21_STOP=True))
   ranking=sorted([r for r in roadrows if r['version']==version and r['period']==period],key=lambda r:(-r['vehicle_site_proxies'],-r['intersection_site_proxies'],-r['road_section_site_proxies'],r['road_family']))[:20]
   rankrows.extend([dict(rank=j+1,**r) for j,r in enumerate(ranking)])
   print('Summarized',version,period,'families',len(byfam),'sites',len(ss),flush=True)
 write('city_summary.csv',summary);write('road_inventory.csv',roadrows);write('road_class_summary.csv',classrows);write('village_coverage_inventory.csv',vrows);write('road_village_effective_lengths.csv',roadv);write('intersection_name_type_summary.csv',type_rows);write('intersection_type_evidence_registry.csv',typereg);write('top20_major_road_names.csv',rankrows)
 delta=[]
 for period in PERIODS:
  a=next(r for r in summary if r['version']=='base6' and r['period']==period);b=next(r for r in summary if r['version']=='plus_secondary8' and r['period']==period)
  for key in ['road_family_count','total_city_union_length_m','family_names_in_all_survey','family_name_fraction','family_name_associated_length_m','family_name_associated_length_fraction','villages_with_positive_selected_length','original218_any_direct_or_incident_villages']:
   delta.append(dict(period=period,metric=key,base6=a[key],plus_secondary8=b[key],difference=b[key]-a[key]))
 write('secondary_sensitivity_comparison.csv',delta)
 save('processing_summary.json',{'original_catalogue_records':len(stations),'site_proxies_union':len(sites),'city_related_all15_road_features':len(roads),'selected8_road_features':len(selected),'original_node_candidates':len(nodes),'incident_edge_records':len(incident),'G1_operational_complexes':len(g1nodes),'original_boundaries_unchanged':True,'all_outputs_in_isolated_directory':True})
if __name__=='__main__':main()
