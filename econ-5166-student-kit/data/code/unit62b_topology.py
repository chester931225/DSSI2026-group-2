"""Historical OSM topology/pilot processing. Never reads accident outcomes."""
from pathlib import Path
import sys,json,collections,math,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit62b_control as c
import pandas as pd,numpy as np,geopandas as gpd,shapely as s
from pyproj import Transformer
OLD=c.ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility'
def csv(name,f,processed=False):
 p=(c.DATA if processed else c.OUT)/name;f.to_csv(p,index=False,encoding='utf8');return p
def line_union(geometries):
 parts=[]
 def add(g):
  if g.is_empty:return
  if g.geom_type in ['LineString','LinearRing']:parts.append(g)
  elif hasattr(g,'geoms'):
   for p in g.geoms:add(p)
 for g in geometries:add(g)
 return s.union_all(parts) if parts else s.LineString()
def load():
 p=c.TEMP/'regional_ways.jsonl';expected=c.read('pbf_parse_execution.json')['regional_ways_sha256'];assert c.sha(p)==expected
 ways=[json.loads(line) for line in p.read_text(encoding='utf8').splitlines()]
 trans=Transformer.from_crs(4326,3826,always_xy=True);nodes={};records=[]
 for w in ways:
  coords=w['coordinates_lonlat'];assert all(x is not None for x in coords)
  x,y=trans.transform([a[0] for a in coords],[a[1] for a in coords]);xy=list(zip(x,y))
  nodes.update(zip(w['node_ids'],xy));tags=w['tags']
  if len(xy)<2:continue
  records.append(dict(way_id=w['way_id'],highway=tags['highway'],node_ids=json.dumps(w['node_ids']),tags_json=json.dumps(tags,ensure_ascii=False),geometry=s.LineString(xy)))
 return ways,nodes,gpd.GeoDataFrame(records,crs=3826)
def signature(tags):return (tags.get('layer','0'),tags.get('bridge','no'),tags.get('tunnel','no'))
def graph(ways,nodes):
 edges={};adj=collections.defaultdict(set);incident=collections.defaultdict(set);waymap={w['way_id']:w for w in ways};repeated=[];selfedges=[]
 for w in ways:
  refs=w['node_ids']
  if len(refs)!=len(set(refs)) and not (refs[0]==refs[-1] and len(set(refs))==len(refs)-1):repeated.append(w['way_id'])
  for a,b in zip(refs,refs[1:]):
   if a==b:selfedges.append([w['way_id'],a]);continue
   key=tuple(sorted((a,b)));edges.setdefault(key,set()).add(w['way_id']);adj[a].add(b);adj[b].add(a);incident[a].add(w['way_id']);incident[b].add(w['way_id'])
 rows=[]
 for nid,neighbors in sorted(adj.items()):
  ids=sorted(incident[nid]);ws=[waymap[k] for k in ids];tags=[w['tags'] for w in ws];sigs={signature(t) for t in tags};degree=len(neighbors)
  ramp=any(t['highway'].endswith('_link') or t['highway']=='motorway' for t in tags)
  roundabout=any(t.get('junction') in ['roundabout','circular'] for t in tags)
  access=any(any(t.get(k) in ['no','private'] for k in ['motor_vehicle','vehicle','access']) for t in tags)
  area=any(t.get('area')=='yes' for t in tags)
  duplicate_geometry=len({nodes[n] for n in neighbors})!=degree
  at_endpoint=any(nid in [w['node_ids'][0],w['node_ids'][-1]] and (w['tags'].get('bridge','no')!='no' or w['tags'].get('tunnel','no')!='no') for w in ws)
  reasons=[]
  if len(sigs)>1:reasons.append('grade_signature_conflict_bridge_end_review' if at_endpoint else 'grade_signature_conflict')
  if access:reasons.append('explicit_access_restriction')
  if area:reasons.append('area_highway_representation')
  if duplicate_geometry:reasons.append('coincident_distinct_node_branches')
  if any(w['way_id'] in repeated for w in ws):reasons.append('way_revisits_node')
  if degree<3:kind='dead_end' if degree==1 else 'degree2_shape_or_transition'
  elif reasons:kind='uncertain'
  elif roundabout:kind='roundabout_entry_node'
  elif ramp:kind='ramp_network_junction'
  else:kind='ordinary_topological_junction'
  rows.append(dict(node_id=nid,x_m=nodes[nid][0],y_m=nodes[nid][1],physical_branch_count=degree,connected_way_ids=json.dumps(ids),neighbor_node_ids=json.dumps(sorted(neighbors)),road_classes='|'.join(sorted({t['highway'] for t in tags})),grade_signatures=json.dumps(sorted(sigs)),roundabout=roundabout,ramp=ramp,bridge_end_connection_preserved=at_endpoint,explicit_access_restriction=access,coincident_branch_geometry=duplicate_geometry,candidate_valid=kind=='ordinary_topological_junction',candidate_type=kind,uncertainty_reason='|'.join(reasons),formal_feature_adoption=False))
 return edges,adj,incident,pd.DataFrame(rows),waymap,dict(repeated_node_ways=repeated,self_edges=selfedges)
def simplify(edges,adj,incident,waymap,nodes):
 # Each undirected physical edge visited once. Retain class/grade/access transitions.
 def tagsig(n):return {(waymap[w]['tags']['highway'],*signature(waymap[w]['tags']),waymap[w]['tags'].get('junction',''),waymap[w]['tags'].get('access',''),waymap[w]['tags'].get('motor_vehicle','')) for w in incident[n]}
 anchors={n for n,ns in adj.items() if len(ns)!=2 or len(tagsig(n))>1};seen=set();segments=[]
 def trace(a,b):
  path=[a,b];seen.add(tuple(sorted((a,b))));prev=a;cur=b
  while cur not in anchors:
   nxt=next((v for v in adj[cur] if v!=prev),None)
   if nxt is None or tuple(sorted((cur,nxt))) in seen:break
   seen.add(tuple(sorted((cur,nxt))));path.append(nxt);prev,cur=cur,nxt
  lineage=[tuple(sorted(z)) for z in zip(path,path[1:])]
  ids=sorted(set().union(*(edges[z] for z in lineage)))
  segments.append(dict(segment_id=len(segments)+1,from_node=path[0],to_node=path[-1],original_node_ids=json.dumps(path),original_way_ids=json.dumps(ids),edge_count=len(lineage),length_m=sum(s.Point(nodes[a]).distance(s.Point(nodes[b])) for a,b in zip(path,path[1:])),geometry=s.LineString([nodes[n] for n in path])))
 for a in sorted(anchors):
  for b in sorted(adj[a]):
   if tuple(sorted((a,b))) not in seen:trace(a,b)
 for a,b in sorted(edges):
  if (a,b) not in seen:trace(a,b)
 assert len(seen)==len(edges)
 return gpd.GeoDataFrame(segments,crs=3826),anchors
def assignment(points,b):
 geoms=np.array(b.geometry);tree=s.STRtree(geoms);out=[]
 for p in points:
  hits=tree.query(p);inside=[int(i) for i in hits if geoms[i].contains(p)];covered=[int(i) for i in hits if geoms[i].covers(p)]
  unique=len(inside)==len(covered)==1
  status='unique_interior' if unique else 'micro_overlap' if len(inside)>1 else 'shared_boundary' if len(covered)>1 and not inside else 'city_boundary' if len(covered)==1 and not inside else 'outside_or_original_hole'
  out.append(dict(village_id=str(b.iloc[inside[0]].CPTVID) if unique else None,spatial_assignment=status,covered_village_ids=json.dumps([str(b.iloc[i].CPTVID) for i in covered]),vb_s2_weight=1/len(covered) if status in ['shared_boundary','city_boundary'] else 1. if unique else np.nan))
 return pd.DataFrame(out)
def lengths(roads,b,original):
 tree=s.STRtree(np.array(roads.geometry));major=c.read('unit62b_research_protocol.json')['major_classes'];rows=[];vg=np.array(b.geometry);bt=s.STRtree(vg)
 for i,row in b.iterrows():
  geom=row.geometry;ii=tree.query(geom,predicate='intersects');clips=[roads.geometry.iloc[k].intersection(geom) for k in ii];mclips=[roads.geometry.iloc[k].intersection(geom) for k in ii if roads.highway.iloc[k] in major]
  u=line_union(clips);mu=line_union(mclips)
  shared=line_union([geom.boundary.intersection(vg[j].boundary) for j in bt.query(geom,predicate='intersects') if j!=i])
  orig=original.loc[str(row.CPTVID)];inc=u.length;eff=u.difference(shared).length;mi=mu.length;me=mu.difference(shared).length
  rows.append(dict(village_id=str(row.CPTVID),district_name=row.TNAME,standard_village_name=row.VNAME,fixed_area_km2=geom.area/1e6,original_effective_m=orig.osm_road_length_m,original_inclusive_m=orig.osm_inclusive_road_length_m,pbf_effective_m=eff,pbf_inclusive_m=inc,original_major_effective_m=orig.osm_major_road_length_m,pbf_major_effective_m=me,original_major_inclusive_m=orig.osm_inclusive_major_road_length_m,pbf_major_inclusive_m=mi,effective_difference_m=eff-orig.osm_road_length_m,inclusive_difference_m=inc-orig.osm_inclusive_road_length_m,effective_relative_difference=(eff-orig.osm_road_length_m)/orig.osm_road_length_m,inclusive_relative_difference=(inc-orig.osm_inclusive_road_length_m)/orig.osm_inclusive_road_length_m))
 return pd.DataFrame(rows)
def harmonize(ways,roads,b):
 oldinfo=json.loads((OLD/'regional_road_read.json').read_text());p=ROOT/oldinfo['cache_path'];assert c.sha(p)==oldinfo['cache_sha256'];old=gpd.read_file(p);old['way_id']=old.osm_id.astype('int64')
 study=s.union_all(b.geometry).buffer(2000)
 pbf=roads.loc[roads.intersects(study)].set_index('way_id');rows=[]
 for wid,group in old.groupby('way_id',sort=True):
  match=wid in pbf.index
  cls=group.fclass.unique().tolist();pc=pbf.loc[wid].highway if match else None
  oldgeom=s.union_all(group.geometry);newgeom=pbf.loc[wid].geometry if match else None
  rows.append(dict(way_id=wid,shp_rows=len(group),shp_classes='|'.join(sorted(cls)),pbf_highway=pc,way_match=match,class_agreement=match and cls==[pc],shp_length_m=oldgeom.length,pbf_length_m=newgeom.length if match else np.nan,hausdorff_m=oldgeom.hausdorff_distance(newgeom) if match else np.nan,reason='matched_original_way_id' if match else 'SHP_way_not_in_original_eligible_PBF_class_or_region'))
 oldids=set(old.way_id)
 for wid in sorted(set(pbf.index)-oldids):
  row=pbf.loc[wid];rows.append(dict(way_id=wid,shp_rows=0,shp_classes=None,pbf_highway=row.highway,way_match=False,class_agreement=False,shp_length_m=np.nan,pbf_length_m=row.geometry.length,hausdorff_m=np.nan,reason='PBF_way_without_SHP_eligible_region_match'))
 compare=pd.DataFrame(rows);csv('pbf_shp_way_comparison.csv',compare)
 classes=c.read('unit62b_research_protocol.json')['road_classes'];national=c.read('pbf_structure_audit.json')['tag_values']['highway']
 cr=[]
 for cl in sorted(set(national)|set(old.fclass)):
  subset=compare.loc[compare.pbf_highway.eq(cl)];cr.append(dict(pbf_highway=cl,original_fclass=cl if cl in classes else None,eligible=cl in classes,major=cl in c.read('unit62b_research_protocol.json')['major_classes'],national_highway_ways=national.get(cl,0),regional_matched_way_ids=int(subset.way_match.sum()),regional_class_agreements=int(subset.class_agreement.sum()),mapping='matched tag identity subject to per-way audit' if cl in classes else 'excluded by original15-class contract',original_road_variable_modified=False))
 csv('road_class_harmonization_registry.csv',pd.DataFrame(cr))
 original=pd.read_csv(ROOT/'data/processed/taipei_dataset_b3.csv',dtype={'village_id':str}).set_index('village_id')
 lf=lengths(roads,b,original);csv('pbf_shp_road_length_comparison.csv',lf);csv('road_length_compatibility.csv',lf,True)
 header=c.read('pbf_header_metadata.json');stamp=header.get('osmosis_replication_timestamp') or header.get('timestamp');exact=stamp=='2025-01-01T21:21:00Z'
 stats={}
 for col in ['effective_difference_m','inclusive_difference_m','effective_relative_difference','inclusive_relative_difference']:
  v=lf[col].abs();stats[col]=dict(mean=v.mean(),median=v.median(),P95=v.quantile(.95),max=v.max())
 c.save('snapshot_consistency_review.json',dict(status='Exact snapshot verified' if exact else 'Unverified' if not stamp else 'Temporal mismatch',original_shp_timestamp='2025-01-01T21:21:00Z',pbf_timestamp=stamp,original_prj='EPSG4326',working_crs='EPSG3826',evidence='Raw ZIP README vs actual PBF replication header plus original way IDs/classes/geometry; download date not snapshot',shp_unique_way_ids=len(oldids),pbf_regional_way_ids=len(pbf),matched_unique_way_ids=int(compare.way_match.sum()),matched_class_agreements=int(compare.class_agreement.sum()),length_absolute_difference_statistics=stats,flagged_villages=lf.loc[(lf.effective_relative_difference.abs()>.01)&(lf.effective_difference_m.abs()>10),'village_id'].tolist(),original_data_modified=False))
 c.checkpoint(7,'Road harmonization',['Original15 classes and separate inclusive/effective456 road lengths compared'],['Graph reconstruction and frozen synthetic validation']);return old,lf
def main():
 c.check_pins()
 if (c.OUT/'topology_processing_execution.json').exists():print('Topology outputs already built; use saved-file validation');return
 started=time.perf_counter();ways,nodes,roads=load();b=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp').reset_index(drop=True)
 old,lf=harmonize(ways,roads,b)
 edges,adj,incident,allnodes,waymap,exceptions=graph(ways,nodes);segments,anchors=simplify(edges,adj,incident,waymap,nodes)
 original_edge_length=sum(s.Point(nodes[a]).distance(s.Point(nodes[z])) for a,z in edges)
 assert abs(segments.length_m.sum()-original_edge_length)<1e-6
 c.save('road_topology_integrity.json',dict(raw_regional_nodes=len(nodes),graph_nodes=len(adj),regional_ways=len(ways),physical_undirected_edges=len(edges),physical_branch_incidences=sum(map(len,adj.values())),dead_end_nodes=int(allnodes.physical_branch_count.eq(1).sum()),degree2_nodes=int(allnodes.physical_branch_count.eq(2).sum()),degree_ge3_nodes=int(allnodes.physical_branch_count.ge(3).sum()),simplified_anchors=len(anchors),simplified_segments=len(segments),original_physical_edge_length_m=original_edge_length,simplified_length_m=segments.length_m.sum(),unresolved_references=c.read('pbf_structure_audit.json')['counts'].get('regional_unresolved_node_references',0),duplicate_way_edge_pairs=sum(len(v)>1 for v in edges.values()),simplification_edge_coverage=len(edges),all_edges_preserved=True,exceptions=exceptions,extent_limit='Entire ways selected by city+2km envelope. City node incidence checked by independent full-PBF way scan; outside extractor ends not assumed complete'))
 # Freeze detailed definitions before synthetic and actual pilot outputs.
 c.save('intersection_definition_registry_v2_0.json',dict(version='2.0',physical_branch='Unique unordered neighboring original node-ID pair; not directed degree; exact same pair multiple ways collapsed, distinct chains retained',ordinary_candidate='>=3 unique physical branches, no ramp/roundabout or grade/access/area/duplicate-geometry/revisit uncertainty',grade='Shared original node preserves connectivity. Conflicting signatures uncertain, bridge/tunnel endpoints remain connected and separately flagged, not blanket deleted',roundabout='junction=roundabout/circular node entries excluded from ordinary totals; connected tagged ring groups separate, not each entry a physical roundabout',ramp='Any incident motorway or *_link classified broad network ramp junction, not ordinary intersection',S2='Blocked on real data pending same-entity evidence and student QA; distance10/20 alone never merges',physical_ground_truth=False,formal_feature_adoption=False,branch_duplicate_limit='Distinct coincident node IDs flagged; near-parallel branches not merged by angle',synthetic_frozen_before_pilot=True))
 from unit62b_synthetic import run as synthetic
 synthetic()
 pilot=pd.read_csv(OLD/'intersection_pilot_sample.csv',dtype={'village_id':str});assert len(pilot)==24
 originalpilot=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_environment.csv',dtype={'village_id':str});assert set(pilot.village_id)==set(originalpilot.village_id)
 csv('intersection_pilot_sample.csv',pilot)
 cand=allnodes.loc[allnodes.physical_branch_count.ge(3)].copy().reset_index(drop=True)
 ass=assignment([s.Point(x,y) for x,y in zip(cand.x_m,cand.y_m)],b);cand=pd.concat([cand,ass],axis=1)
 # Only pilot junction records are materialized. Full regional graph stays a cache.
 pc=cand.loc[cand.village_id.isin(pilot.village_id)].copy();csv('pilot_topological_junction_nodes.csv',pc,True)
 summary=[];oldres=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_village_results.csv',dtype={'village_id':str}).set_index('village_id');lfi=lf.set_index('village_id')
 for _,row in originalpilot.iterrows():
  sub=pc.loc[pc.village_id.eq(row.village_id)];n=int(sub.candidate_valid.sum());length=lfi.loc[row.village_id].pbf_inclusive_m/1000;area=row.village_area_km2
  summary.append(dict(village_id=row.village_id,district_name=row.district_name,standard_village_name=row.standard_village_name,fixed_area_km2=area,original_effective_road_km=row.osm_road_length_km,original_inclusive_road_km=row.osm_inclusive_road_length_m/1000,original_road_density=row.osm_road_density,pbf_inclusive_road_km=length,pbf_effective_road_km=lfi.loc[row.village_id].pbf_effective_m/1000,GEO_P1=int(oldres.loc[row.village_id].geometry_proxy_unique_count),INT_S1_ordinary_count=n,INT_S2_D10_count=np.nan,INT_S2_D20_count=np.nan,uncertain_count=int(sub.candidate_type.eq('uncertain').sum()),ramp_junction_node_count=int(sub.candidate_type.eq('ramp_network_junction').sum()),roundabout_entry_node_count=int(sub.candidate_type.eq('roundabout_entry_node').sum()),boundary_count=int(sum(row.village_id in json.loads(v) for v in cand.loc[cand.spatial_assignment.eq('shared_boundary'),'covered_village_ids'])),INT_S1_density=n/area,INT_S1_per_inclusive_road_km=n/length,pbf_inclusive_road_density=length/area,method_id='INT-S1 / VB-S1',physical_intersection_confirmed_count=np.nan,formal_feature_adoption=False,quality='OSM topology node candidate, not physical intersection census; human QA pending; S2 blocked'))
 result=pd.DataFrame(summary);csv('intersection_pilot_results.csv',result);csv('pilot_intersection_features.csv',result,True)
 gp=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv',dtype={'village_id':str})
 compare_geometry(gp,cand,nodes,ways)
 # Explicit reproducible cached graph with no village candidate feature table.
 roads.to_file(c.TEMP/'regional_pbf_roads.gpkg',driver='GPKG');segments.to_file(c.TEMP/'topological_segments.gpkg',driver='GPKG')
 allnodes.to_csv(c.TEMP/'regional_graph_node_diagnostics.csv',index=False)
 cand.to_csv(c.TEMP/'regional_junction_diagnostics.csv',index=False)
 c.save('topology_processing_execution.json',dict(seconds=time.perf_counter()-started,script_sha256=c.sha(__file__),regional_roads_cache_sha256=c.sha(c.TEMP/'regional_pbf_roads.gpkg'),segments_cache_sha256=c.sha(c.TEMP/'topological_segments.gpkg'),pilot_rows=len(result),pilot_node_rows=len(pc),fullcity_village_candidate_rows=0,real_accident_outcome_fits=0,new_accident_outcome_associations=0,cache_reproduction='Original DSSI Python data/code/unit62b_topology.py after isolated parser; source download/parse not rerun on review'))
 c.checkpoint(11,'Original24 pilot complete',['PBF-SHP and node graph rebuilt','Synthetic rules executed before24 pilot','Pilot candidates saved; S2 blocked'],['Original12 QA and independent raw-PBF verification'],pilot_completed=True,pilot_human_review='Pending',full_city_constructed=False)
 print(result[['district_name','standard_village_name','GEO_P1','INT_S1_ordinary_count','uncertain_count']].to_string(index=False));print(c.read('road_topology_integrity.json'))
def compare_geometry(gp,cand,nodes,ways):
 # Match representation locations only, no truth-based sensitivity/recall claim.
 points=[s.Point(x,y) for x,y in zip(cand.x_m,cand.y_m)];tree=s.STRtree(points);rows=[]
 for _,row in gp.iterrows():
  p=s.Point(row.x_m,row.y_m);idx=int(tree.nearest(p));d=p.distance(points[idx]);node=cand.iloc[idx]
  rows.append(dict(point_id=row.point_id,village_id=row.unique_village_id,old_x_m=row.x_m,old_y_m=row.y_m,old_proxy_candidate=row.proxy_candidate,nearest_topological_node_id=int(node.node_id),distance_m=d,representation_match_0_10m=d<=.10,new_candidate_type=node.candidate_type,old_grade_conflict=row.grade_conflict_excluded,new_grade_signatures=node.grade_signatures,new_uncertainty=node.uncertainty_reason,interpretation='Representation comparison, no ground truth; distant nearest node does not establish connectivity'))
 f=pd.DataFrame(rows);csv('geometry_topology_comparison.csv',f)
 c.save('geometry_topology_comparison_summary.json',dict(old_geometry_records=len(gp),representation_matches_0_10m=int(f.representation_match_0_10m.sum()),no_topological_match_0_10m=int((~f.representation_match_0_10m).sum()),match_status_counts=f.loc[f.representation_match_0_10m].new_candidate_type.value_counts().to_dict(),ground_truth_accuracy_computed=False,grade_conflict_field=next((col for col in gp.columns if 'conflict' in col),'See original source columns')))
if __name__=='__main__':main()
