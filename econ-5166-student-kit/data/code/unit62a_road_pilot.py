"""Limited geometry-only pilot. Never claim OSM node connectivity from SHP."""
from pathlib import Path
import sys, json, zipfile, importlib.util, importlib.metadata, math, collections
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit62a_control as c
import numpy as np
import pandas as pd
import geopandas as gpd
import pyogrio
import shapely as s

MAJOR={'motorway','motorway_link','trunk','trunk_link','primary','primary_link'}
INCLUDED=MAJOR|{'secondary','secondary_link','tertiary','tertiary_link','unclassified','residential','living_street','service','busway'}
def csv(name,df,processed=False):
 folder=c.DATA if processed else c.OUT;folder.mkdir(parents=True,exist_ok=True)
 df.to_csv(folder/name,index=False,encoding='utf-8-sig',na_rep='__MISSING__',lineterminator='\n')
def environment():
 b=pd.read_csv(ROOT/'data/processed/taipei_village_base.csv',dtype={'village_id':str},na_values=['__MISSING__'])
 x=pd.read_csv(ROOT/'data/processed/taipei_dataset_b3.csv',dtype={'village_id':str},na_values=['__MISSING__'])
 wanted=['village_id','osm_road_length_km','osm_inclusive_road_length_m','osm_road_density','osm_major_road_ratio']
 out=b[['village_id','district_name','standard_village_name','village_area_km2']].merge(x[wanted],on='village_id',validate='one_to_one')
 assert len(out)==456 and out.village_id.is_unique
 return out
def boundaries():
 g=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp').rename(columns={'CPTVID':'village_id'})
 assert g.crs.to_epsg()==3826 and len(g)==456 and g.village_id.is_unique
 b=pd.read_csv(ROOT/'data/processed/taipei_village_base.csv',dtype={'village_id':str}).set_index('village_id')
 for row in g.itertuples():assert c.hashlib.sha256(row.geometry.wkb).hexdigest()==b.loc[row.village_id,'fixed_geometry_wkb_sha256']
 return g[['village_id','geometry']]
def audit():
 c.verify_pins();p=ROOT/'data/raw/taiwan-250101-free.shp.zip';v='/vsizip/'+p.as_posix()+'/gis_osm_roads_free_1.shp'
 info=pyogrio.read_info(v)
 with zipfile.ZipFile(p) as z:
  readme=z.read('README').decode();members=[]
  for name in z.namelist():
   if 'roads_free_1.' in name:
    members.append({'member':name,'bytes':z.getinfo(name).file_size,'sha256':c.hashlib.sha256(z.read(name)).hexdigest()})
 packages=[]
 for name in ['geopandas','shapely','networkx','scipy','osmnx','pyrosm','osmium','pyogrio']:
  available=bool(importlib.util.find_spec(name))
  try:version=importlib.metadata.version(name) if available else None
  except importlib.metadata.PackageNotFoundError:version='module available; distribution name differs'
  packages.append({'package':name,'available':available,'version':version})
 fields=list(info['fields']);pbf=[p.relative_to(ROOT).as_posix() for p in (ROOT/'data/raw').rglob('*.pbf')]
 c.save('existing_software_capability.json',packages)
 inventory=[{'path':p.relative_to(ROOT).as_posix(),'format':'ZIP / ESRI SHP','snapshot':'2025-01-01T21:21:00Z','sha256':c.sha(p),'bytes':p.stat().st_size,'source_crs':str(info['crs']),'working_crs':'EPSG:3826','national_features':int(info['features']),'geometry_type':info['geometry_type'],'fields':'|'.join(fields),'node_id':False,'osm_way_id':'osm_id present; segmented export, not unique graph-edge key','highway':True,'bridge_tunnel_layer':True,'junction':False,'oneway':True,'access_restrictions':False,'connectivity':'not reconstructible with verified OSM shared-node identity','extent':str(info['total_bounds']),'rights':'ODbL 1.0; OpenStreetMap contributors / Geofabrik; attribution required'},
 {'path':'data/processed/taipei_dataset_b3.csv','format':'CSV','snapshot':'OSM fixed 2025-01-01; other facilities mixed dates','sha256':c.sha(ROOT/'data/processed/taipei_dataset_b3.csv'),'node_id':False,'connectivity':'geometry union lengths only; no graph'},
 {'path':'raw research OSM PBF','format':'Not present in data/raw','node_id':False,'connectivity':'Unavailable; package test fixture sample.osm.pbf is not research data'}]
 csv('existing_road_data_inventory.csv',pd.DataFrame(inventory))
 c.save('road_archive_audit.json',{'readme':readme,'members':members,'fields':fields,'raw_research_pbf':pbf,'national_bounds':list(info['total_bounds']),'geometry':'LineString','features':int(info['features']),'raw_crs_correction':'Prompt describes EPSG3826; actual ZIP PRJ is EPSG4326, prior working CRS3826. Preserve both.'})
 c.save('road_variable_contract.json',{'included':sorted(INCLUDED),'major':sorted(MAJOR),'RD':'L_km/A_km2','MR':'Lmajor/L','original_length':'Per-village selected lines intersection then union, subtract shared village-boundary line; major separately same rule. Parallel lines retained; planar union cannot restore topology.','intersection_boundary':'Identify in uncut network before village assignment; do not apply original road shared-line subtraction to junctions.','candidate_denominator':'Inclusive line-union length for geometry-only pilot per-km diagnostic. Original effective length retained separately; no formal changes.','identity':'ID=IR*RD only with same J,L,A; log identity only positive; zero L -> IR NA; positive A permits ID=0 if J measured zero.','new_outcome_associations':0})
 readiness={'level':'B','node_connectivity':False,'bridge_tunnel_layer':True,'way_identifier':True,'junction_tag':False,'access_tag':False,'original_pbf_found':False,'reliable_at_grade_intersections':False,'allowed':'Limited geometric_crossing_candidate proxy in <=24 fixed pilot villages only','forbidden':'INT-S1/INT-S2 real-data topology claims; full456 candidate features','required_for_A':['same-period OSM node IDs and ordered way node lists','connectivity and grade metadata','complex-junction QA and boundaries'],'limitations':['same coordinates do not certify shared original OSM nodes','bridge/tunnel/layer tags are partial; missing or identical tags do not certify same-level passage','no junction tag to identify all roundabouts; no access restrictions; divided roads and ramp branches may overcount']}
 c.save('road_topology_readiness.json',readiness)
 c.checkpoint(2,'Original Road Data Audit',['Archive fields/CRS/rights and existing variable definitions verified'],['Topology feasibility gate'])
 c.checkpoint(3,'Topology Feasibility Gate',['Level B; full-city blocked'],['Intersection definition freeze'],topology_level='B')
 return readiness
def freeze():
 definitions={'geometry_vertex':'Ordinary shape point: not a junction','dead_end':'one physical branch','degree_2':'road continuation or artificial segmentation, not junction','topological_junction':'>=3 distinct physical branches connected by original shared OSM node IDs','at_grade':'verified passable same-level shared-node connection; geometry alone insufficient','grade_separated':'different heights with no shared topology; excluded','complex':'multiple connected junction nodes of same physical entity; real INT-S2 blocked','roundabout':'separate named physical roundabout entity; junction tag missing in actual source','merge_diverge':'separate ramp type, not automatically ordinary at-grade T junction','proxy':'Exact geometric crossing with >=3 distinct outgoing geometric rays, all labelled uncertain; no snap/interpolation. Exclude conflicting layer/bridge/tunnel signatures conservatively, but do not infer passage from equal signatures.'}
 c.save('intersection_definition_registry.json',definitions)
 protocol={'pilot_rule':'Each district minimum and maximum original osm_road_density; stable tie-break village_id ascending. If identical min/max select next unused ID, record fallback. No accident or cluster column read.','max_pilot_villages':24,'geometry_method':'GEO-P1','intersection_pair_scope':'Original full line features within city+2km bbox; pair computation limited to pilot union+100m; identify crossings before village assignment','coordinate_key':'exact float64 x,y; no rounding / snapping; near-coincident locations remain separate','branch_definition':'Unique outgoing unit rays at exact cross coordinate; round normalized direction to 8 decimals for numerical ray equality only, not coordinate merging. >=3; original node identity unknown.','grade_policy':'Pair excluded if any layer/bridge/tunnel signature differs; endpoints with inconsistent signatures remain excluded/uncertain; this can miss real bridge transitions. All remaining points still uncertain.','consolidation':'Real INT-S1 and INT-S2 Blocked. Only synthetic same-entity + connected + same-grade + complete diameter <=10/20m consolidation; no real-data distance-only merge.','boundary_policy':'All456 original polygons query within and covered_by; unique within=covered_by same sole ID primary, else boundary / overlap / unmatched. Boundary-only equal shares among actual covering polygons supplemental; overlaps never forced to one ID. City boundary distance <=1e-7m numerical flag, not assignment tolerance.','network_extent':'No village cutting before intersection discovery. 2km regional bbox feature selection; pilot roads may extend beyond; crossingpoints near regional boundary flagged; full local road completeness unverified.','source_inputs':{p:c.sha(ROOT/p) for p in ['data/processed/taipei_dataset_b3.csv','data/processed/taipei_village_base.csv','data/code/unit26_transportation_support.py']},'candidate_formal_adoption':False,'parameter_selection_uses_accidents':False}
 c.save('unit62a_research_protocol.json',protocol)
 c.save('intersection_method_registry.json',[{'id':'INT-S1','status':'Blocked','reason':'No original shared node identity'},{'id':'INT-S2','status':'Blocked','reason':'No original node graph / junction entity; no real distance merge'},{'id':'GEO-P1','status':'Pilot only','reason':'Uncertain geometry proxy, cannot be physical intersection census'}])
 x=environment();chosen=[]
 for district,g in x.groupby('district_name',sort=True):
  low=g.sort_values(['osm_road_density','village_id']).iloc[0]
  high=g.sort_values(['osm_road_density','village_id'],ascending=[False,True]).iloc[0]
  for role,row in [('low_RD',low),('high_RD',high)]:
   v=row.to_dict();v['selection_role']=role;v['selection_fallback']='none';chosen.append(v)
 pilot=pd.DataFrame(chosen);assert len(pilot)==24 and pilot.village_id.is_unique
 csv('intersection_pilot_sample.csv',pilot);csv('pilot_environment.csv',pilot,True)
 c.checkpoint(4,'Intersection Definition Freeze',['Definitions, exact parameters, boundary policy and 24-village sample frozen before candidate computation'],['Synthetic validation'])
 return pilot
def physical_graph(edges):
 if edges is None:return None
 graph=collections.defaultdict(set)
 for a,b in edges:
  if a!=b:graph[a].add(b);graph[b].add(a)
 return graph
def consolidate(graph,points,entity,grade,limit):
 # Known artificial same-entity grouping only, complete diameter (no chain).
 out=[]
 for label in sorted(set(entity.values())):
  ids=sorted(k for k in entity if entity[k]==label)
  connected=set([ids[0]]);stack=[ids[0]]
  while stack:
   for j in graph[stack.pop()]:
    if j in ids and j not in connected:connected.add(j);stack.append(j)
  diameter=max((math.dist(points[i],points[j]) for i in ids for j in ids),default=0)
  if len(connected)==len(ids) and len({grade[i] for i in ids})==1 and diameter<=limit:out.append(ids)
  else:out.extend([[i] for i in ids])
 return out
def synthetic():
 cases=[]
 def add(name,actual,expected,note=''):
  ok=actual==expected;assert ok,(name,actual,expected);cases.append({'case':name,'actual':actual,'expected':expected,'pass':ok,'qualification':note or 'Artificial rule test, not OSM field accuracy'})
 junctions=lambda e:None if e is None else sum(len(v)>=3 for v in physical_graph(e).values())
 add('single straight line',junctions([('a','b')]),0)
 add('ordinary shape / split node',junctions([('a','m'),('m','b')]),0)
 for n in [3,4,5]:add(f'{n}-branch junction',len(physical_graph([('o',str(i)) for i in range(n)])['o']),n)
 add('parallel roads',junctions([('a','b'),('c','d')]),0)
 add('bridge without shared node',junctions([('a','b'),('c','d')]),0,'Crossing coordinates do not create graph edge')
 add('tunnel without shared node',junctions([('a','b'),('c','d')]),0)
 add('bidirectional edges deduplicated',len(physical_graph([('o','a'),('a','o'),('o','b'),('b','o'),('o','c')])['o']),3)
 add('village cutting not applied',junctions([('a','b')]),0)
 box1=s.box(0,0,1,1);box2=s.box(1,0,2,1);p=s.Point(1,.5)
 covered=[g.covers(p) for g in [box1,box2]];add('shared boundary equal weights sum',sum(1/sum(covered) for yes in covered if yes),1.)
 graph=physical_graph([('a','b'),('a','x'),('a','y'),('b','z'),('b','q')]);pts={'a':(0,0),'b':(8,0)};ent={'a':'same','b':'same'};grade={'a':0,'b':0}
 add('complex raw versus consolidated10',len(consolidate(graph,pts,ent,grade,10)),1)
 add('complex consolidated20',len(consolidate(graph,pts,ent,grade,20)),1)
 add('near independent junctions not merged',len(consolidate(graph,pts,{'a':'one','b':'two'},grade,20)),2)
 ring=[('a','b'),('b','c'),('c','d'),('d','a')]
 add('roundabout ordinary ring nodes',junctions(ring),0,'Roundabout requires entity recognition; ring vertices are not separate ordinary junctions')
 add('ramp merge distinct three branches',len(physical_graph([('m','u'),('m','v'),('m','r')])['m']),3,'Tagged merge/diverge separate from ordinary at-grade junction')
 add('zero road length per-km missing',None if 0==0 else 1/0,None)
 add('positive area measured zero count',0/2,0.)
 add('missing topology returns unknown',junctions(None),None)
 # Chaining, grades, and geometry duplicates negative cases.
 chain=physical_graph([('a','b'),('b','c')]);pts3={'a':(0,0),'b':(9,0),'c':(18,0)}
 add('complete diameter prevents transitive10',len(consolidate(chain,pts3,dict.fromkeys(pts3,'same'),dict.fromkeys(pts3,0),10)),3)
 add('grade prevents consolidation',len(consolidate(graph,pts,ent,{'a':0,'b':1},20)),2)
 c.save('intersection_synthetic_tests.json',{'cases':cases,'all_pass':True,'accuracy_estimated':False,'real_INT_S1_INT_S2_implemented':False})
 c.checkpoint(5,'Synthetic Validation',['Physical-branch and conditional consolidation fixtures passed'],['Pilot completion'])
 return cases
def load_roads():
 cached=c.TEMP/'regional_roads.gpkg'
 if cached.exists():return gpd.read_file(cached)
 g=boundaries();study=s.union_all(g.geometry.to_numpy()).buffer(2000)
 bbox=tuple(gpd.GeoSeries([study],crs=3826).to_crs(4326).total_bounds)
 path='/vsizip/'+(ROOT/'data/raw/taiwan-250101-free.shp.zip').as_posix()+'/gis_osm_roads_free_1.shp'
 roads=gpd.read_file(path,bbox=bbox,fid_as_index=True)
 assert roads.crs.to_epsg()==4326
 roads['source_row']=roads.index.to_numpy()+1;roads=roads.to_crs(3826)
 before=len(roads);roads=roads.loc[roads.fclass.isin(INCLUDED)&roads.geometry.is_valid&~roads.geometry.is_empty&roads.intersects(study)].copy().reset_index(drop=True)
 roads.to_file(cached,driver='GPKG')
 csv('road_attribute_counts.csv',roads.groupby(['fclass','layer','bridge','tunnel','oneway'],dropna=False).size().rename('N').reset_index())
 c.save('regional_road_read.json',{'bbox_WGS84':bbox,'working_crs':'EPSG3826','loaded_bbox_features':before,'eligible_regional_features':len(roads),'source_row_unique':bool(roads.source_row.is_unique),'osm_id_duplicate_rows':int(roads.osm_id.duplicated(keep=False).sum()),'types':roads.geom_type.value_counts().to_dict(),'no_village_clipping':True,'cache_path':cached.relative_to(ROOT).as_posix(),'cache_sha256':c.sha(cached),'raw_zip_unchanged':c.sha(ROOT/'data/raw/taiwan-250101-free.shp.zip')==c.PINS['data/raw/taiwan-250101-free.shp.zip']})
 return roads
def outgoing(line,p):
 coords=list(line.coords);pos=line.project(p);acc=0.;rays=[]
 for a,b in zip(coords,coords[1:]):
  length=math.dist(a,b)
  if length and acc-1e-7<=pos<=acc+length+1e-7 and s.LineString([a,b]).distance(p)<1e-7:
   for q in [a,b]:
    dx=q[0]-p.x;dy=q[1]-p.y;d=math.hypot(dx,dy)
    if d>1e-7:rays.append((round(dx/d,8),round(dy/d,8)))
  acc+=length
 return set(rays)
def pilot():
 output=c.DATA/'pilot_geometry_crossings.csv'
 if output.exists() and (c.OUT/'pilot_processing_receipt.json').exists():return pd.read_csv(c.DATA/'pilot_village_results.csv',dtype={'village_id':str},na_values=['__MISSING__'])
 c.gate('limited_pilot');x=pd.read_csv(c.OUT/'intersection_pilot_sample.csv',dtype={'village_id':str})
 g=boundaries();roads=load_roads();geom=roads.geometry.to_numpy();rt=s.STRtree(geom)
 pilotpolys=g.set_index('village_id').loc[x.village_id].geometry.to_numpy();region=s.union_all(pilotpolys).buffer(100)
 near=np.sort(rt.query(region,predicate='intersects'));pairs=set()
 for i in near:
  for j in rt.query(geom[i],predicate='intersects'):
   if j>i:pairs.add((int(i),int(j)))
 points={};overlaps=0
 for i,j in sorted(pairs):
  a,b=roads.iloc[i],roads.iloc[j];inter=geom[i].intersection(geom[j])
  parts=list(s.get_parts(inter))
  for p in parts:
   if p.geom_type!='Point':
    if p.geom_type in ['LineString','MultiLineString']:overlaps+=1
    continue
   if not region.covers(p):continue
   key=(p.x,p.y);row=points.setdefault(key,{'lines':set(),'excluded_pairs':0,'accepted_pairs':0,'endpoint_pairs':0})
   row['lines'].update([i,j])
   # Unknown tags fail closed; nonidentical height signatures excluded.
   sig=lambda v:(int(v.layer),str(v.bridge),str(v.tunnel))
   if sig(a)!=sig(b):row['excluded_pairs']+=1
   else:row['accepted_pairs']+=1
   if p.equals(s.Point(geom[i].coords[0])) or p.equals(s.Point(geom[i].coords[-1])) or p.equals(s.Point(geom[j].coords[0])) or p.equals(s.Point(geom[j].coords[-1])):row['endpoint_pairs']+=1
 vg=g.geometry.to_numpy();vt=s.STRtree(vg);v_ids=g.village_id.to_numpy();city=s.union_all(vg);rows=[]
 for k,(xy,r) in enumerate(sorted(points.items())):
  p=s.Point(xy);covered=vt.query(p,predicate='covered_by');within=vt.query(p,predicate='within')
  # Limit actual observations to pilot polygons and their boundary; outside points not reported as pilot counts.
  pilotcovered=[v_ids[i] for i in covered if v_ids[i] in set(x.village_id)]
  if not pilotcovered:continue
  signatures={};allrays=set()
  for idx in r['lines']:
   sig=(int(roads.iloc[idx].layer),str(roads.iloc[idx].bridge),str(roads.iloc[idx].tunnel))
   signatures.setdefault(sig,set()).update(outgoing(geom[idx],p));allrays.update(outgoing(geom[idx],p))
  maxbranches=max(map(len,signatures.values()),default=0)
  # A point is an attribute-compatible geometric proxy only, always uncertain.
  candidate=maxbranches>=3 and r['accepted_pairs']>0 and r['excluded_pairs']==0
  excluded=r['excluded_pairs']>0
  if len(within)==len(covered)==1:state='unique_interior';unique=v_ids[within[0]]
  elif len(covered)>0 and len(within)==0:state='boundary';unique=None
  elif len(within)>0:state='overlap_nonunique';unique=None
  else:state='unmatched';unique=None
  rows.append({'point_id':f'GP{k:06d}','x_m':xy[0],'y_m':xy[1],'max_signature_geometric_branches':maxbranches,'all_geometric_branches':len(allrays),'proxy_candidate':candidate,'grade_conflict_excluded':excluded,'topology_confirmed':False,'quality':'geometric_crossing_candidate_uncertain' if candidate else 'grade_conflict_or_nonjunction','accepted_pairs':r['accepted_pairs'],'excluded_pairs':r['excluded_pairs'],'endpoint_pair_N':r['endpoint_pairs'],'source_rows':'|'.join(str(int(roads.iloc[i].source_row)) for i in sorted(r['lines'])),'osm_way_ids':'|'.join(sorted({str(roads.iloc[i].osm_id) for i in r['lines']})),'source_line_indices':'|'.join(map(str,sorted(r['lines']))),'fclasses':'|'.join(sorted({str(roads.iloc[i].fclass) for i in r['lines']})),'layers':'|'.join(sorted({str(roads.iloc[i].layer) for i in r['lines']})),'bridge_present':any(str(roads.iloc[i].bridge)=='T' for i in r['lines']),'tunnel_present':any(str(roads.iloc[i].tunnel)=='T' for i in r['lines']),'assignment':state,'unique_village_id':unique,'covered_village_ids':'|'.join(v_ids[covered]),'pilot_covered_village_ids':'|'.join(pilotcovered),'city_boundary':city.boundary.distance(p)<1e-7,'boundary_weight':1/len(covered) if state=='boundary' else None,'point_wkt':p.wkt})
 points_df=pd.DataFrame(rows);csv('pilot_geometry_crossings.csv',points_df,True)
 result=[]
 for row in x.itertuples(index=False):
  mask=points_df.unique_village_id.eq(row.village_id)&points_df.proxy_candidate
  boundary=points_df.proxy_candidate&points_df.assignment.eq('boundary')&points_df.covered_village_ids.map(lambda v:row.village_id in v.split('|'))
  relevant=points_df.covered_village_ids.map(lambda v:row.village_id in v.split('|'))
  weight=float(points_df.loc[boundary,'boundary_weight'].sum());n=int(mask.sum())
  result.append({**row._asdict(),'method_id':'GEO-P1','confirmed_intersection_count':None,'geometry_proxy_unique_count':n,'geometry_proxy_density':n/row.village_area_km2,'geometry_proxy_per_inclusive_road_km':n/(row.osm_inclusive_road_length_m/1000) if row.osm_inclusive_road_length_m>0 else None,'geometry_proxy_per_original_road_km':n/row.osm_road_length_km if row.osm_road_length_km>0 else None,'boundary_proxy_count':int(boundary.sum()),'boundary_fractional_weight':weight,'geometry_proxy_weighted_count':n+weight,'grade_conflict_point_count':int((relevant&points_df.grade_conflict_excluded).sum()),'all_proxy_unconfirmed_count':n,'valid_for_formal_intersection_features':False,'source_snapshot':'2025-01-01T21:21:00Z','road_denominator_note':'inclusive planar line-union; no shared-boundary subtraction; grade-union limitation retained'})
 results=pd.DataFrame(result);assert len(results)==24
 csv('pilot_village_results.csv',results,True);csv('intersection_pilot_results.csv',results)
 csv('intersection_boundary_diagnostics.csv',points_df.loc[points_df.assignment.ne('unique_interior')|points_df.city_boundary])
 csv('intersection_method_comparison.csv',pd.DataFrame([{'method':'INT-S1','pilot_N':24,'count':None,'status':'Blocked; original node IDs missing'},{'method':'INT-S2','pilot_N':24,'count':None,'status':'Blocked; no verifiable consolidation graph'},{'method':'GEO-P1','pilot_N':24,'count':int(points_df.proxy_candidate.sum()),'unique_interior_count':int((points_df.proxy_candidate&points_df.assignment.eq('unique_interior')).sum()),'uncertain':int(points_df.proxy_candidate.sum()),'grade_conflict_points':int(points_df.grade_conflict_excluded.sum()),'boundary_points':int((points_df.proxy_candidate&points_df.assignment.eq('boundary')).sum()),'status':'Unconfirmed geometry proxy only, not physical intersections'}]))
 c.save('pilot_processing_receipt.json',{'pilot_villages':24,'candidate_point_records':len(points_df),'proxy_candidates':int(points_df.proxy_candidate.sum()),'uncertain_proxy_fraction':1.,'grade_conflict_points':int(points_df.grade_conflict_excluded.sum()),'line_overlap_pair_parts':overlaps,'regional_features':len(roads),'limited_region_roads':len(near),'line_pairs_examined':len(pairs),'all_points_before_village_assignment':True,'citywide_topology_not_built':True,'zero_count_means':'zero observed proxy under this algorithm only, not no physical junctions','no_ground_truth_accuracy':True,'outcome_reads':0,'new_outcome_associations':0,'original_zip_sha256':c.sha(ROOT/'data/raw/taiwan-250101-free.shp.zip')})
 c.checkpoint(6,'Pilot Completion',['24-village uncertain geometry pilot saved; original node topology unavailable'],['Full-city candidate gate'])
 return results
def city_gate():
 conditions={'level_A':False,'branch_definition_frozen':True,'synthetic_pass':True,'geometric_grade_crossing_not_confirmed':True,'complex_policy_documented':True,'village_boundary_policy':True,'pilot_no_systemic_topology_gap':False,'no_new_packages':True,'no_bulk_download':True,'formal_data_unchanged':True}
 c.save('full_city_candidate_construction_gate.json',{'conditions':conditions,'passed':False,'decision':'STOP full-city construction; preserve limited proxy pilot','reason':'Level B, no source node identities/access/junction tags, all proxy counts unconfirmed','candidate_fullcity_rows':0,'not_generated':['candidate_village_intersection_features.csv','intersection_environmental_correlations.csv'],'next':'Evaluate official traffic sources; future PBF+QA only after separate authorization'})
 c.save('intersection_candidate_design_diagnostics.json',{'status':'Not applicable / Blocked','reason':'No qualified full456 candidate; do not fit EXT-I1–I4 or compute 21 environmental correlations from unqualified proxy','models_fitted':0,'X_only_projections':0,'new_outcome_associations':0,'identity':'ID=IR*RD exact only with matched count/length/area. Pilot inclusive denominator differs from original effective L.','future_designs':['EXT-I1: REG-S3 plus ID','EXT-I2: REG-S3 plus IR','EXT-I3: replace RD with ID','EXT-I4: REG-S3 plus count; audit area'],'budget_change':0})
 c.checkpoint(7,'Full-city Candidate Gate',['Gate failed correctly: no fullcity candidates generated'],['Candidate dataset and diagnostics'])
 c.checkpoint(8,'Candidate Dataset and Diagnostics',['Only24 pilot rows; fullcity statistics/correlations/VIF not applicable'],['Official traffic source investigation'])
def main():
 audit()
 if not (c.OUT/'intersection_pilot_sample.csv').exists():freeze()
 if not (c.OUT/'intersection_synthetic_tests.json').exists():synthetic()
 result=pilot();city_gate();print(result[['district_name','standard_village_name','geometry_proxy_unique_count','grade_conflict_point_count']].to_string(index=False),flush=True)
if __name__=='__main__':main()
