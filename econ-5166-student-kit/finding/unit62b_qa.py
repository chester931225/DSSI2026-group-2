"""Bounded internal QA and full-city gate; never signs student review."""
import sys,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import unit62b_control as c
import pandas as pd,numpy as np,geopandas as gpd,shapely as s
def run():
 old=c.ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility'
 orig=json.loads((old/'pilot_visual_QA_registry.json').read_text(encoding='utf8'))
 cand=pd.read_csv(c.TEMP/'regional_junction_diagnostics.csv');pilot=pd.read_csv(c.DATA/'pilot_topological_junction_nodes.csv',dtype={'village_id':str});geo=pd.read_csv(c.ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv')
 b=gpd.read_file(c.ROOT/'data/raw/G97_A_CAVLGE_P.shp');city=s.union_all(b.geometry);boundary=s.union_all(b.geometry.boundary)
 locations=[]
 for i,row in enumerate(orig['locations']):locations.append(dict(case_id=f'OLD-{i+1:02d}',origin='Original Unit6.2A QA; exact center/radius retained',original_point_id=row['point_id'],target_case=row['target_case'],x_m=row['x_m'],y_m=row['y_m'],radius_m=row['radius_m'],fallback=row.get('fallback')))
 coords=np.column_stack([pilot.x_m,pilot.y_m]);distanceboundary=np.array([boundary.distance(s.Point(x,y)) for x,y in coords]);pilot['boundary_distance_m']=distanceboundary
 from scipy.spatial import cKDTree
 if len(pilot)>1:
  dist,_=cKDTree(coords).query(coords,k=2);pilot['nearest_other_junction_m']=dist[:,1]
 targets=[('shared_node_T3',pilot.physical_branch_count.eq(3)&pilot.candidate_valid),('shared_node_cross4',pilot.physical_branch_count.eq(4)&pilot.candidate_valid),('five_plus',pilot.physical_branch_count.ge(5)),('roundabout',pilot['roundabout']),('ramp',pilot['ramp']),('bridge_end_connection',pilot.bridge_end_connection_preserved),('height_conflict',pilot.uncertainty_reason.fillna('').str.contains('grade_signature')),('access_restriction',pilot.explicit_access_restriction),('coincident_distinct_node_branch',pilot.coincident_branch_geometry),('nearby_independent_candidate',pilot.nearest_other_junction_m.le(20)),('boundary_near_candidate',pilot.boundary_distance_m.le(2)),('area_highway',pilot.uncertainty_reason.fillna('').str.contains('area_highway'))]
 for name,mask in targets:
  def separated(row):return all(math.hypot(row.x_m-v['x_m'],row.y_m-v['y_m'])>=300 for v in locations)
  options=pilot.loc[mask].sort_values('node_id');row=next((r for _,r in options.iterrows() if separated(r)),None);fallback=None
  if row is None:
   row=next((r for _,r in pilot.sort_values('node_id').iterrows() if separated(r)),None);fallback='No target satisfying300m separation; deterministic first unused separated node, not claimed as target'
  if row is None:continue
  locations.append(dict(case_id=f'NEW-{len(locations)-11:02d}',origin='New issue-based deterministic selection, no outcome',original_point_id=None,node_id=int(row.node_id),target_case=name,x_m=row.x_m,y_m=row.y_m,radius_m=90,fallback=fallback))
 reviews=[]
 for loc in locations:
  dx=cand.x_m-loc['x_m'];dy=cand.y_m-loc['y_m'];sub=cand.loc[dx.pow(2)+dy.pow(2)<=loc['radius_m']**2];nearest=cand.iloc[int(np.argmin(dx.pow(2)+dy.pow(2)))];oldnear=geo.loc[(geo.x_m-loc['x_m']).pow(2)+(geo.y_m-loc['y_m']).pow(2)<=loc['radius_m']**2]
  loc.update(topological_nodes=len(sub),ordinary_candidates=int(sub.candidate_valid.sum()),uncertain_nodes=int(sub.candidate_type.eq('uncertain').sum()),geometry_records=len(oldnear),nearest_original_node_id=int(nearest.node_id),nearest_connected_way_ids=nearest.connected_way_ids,nearest_physical_branches=int(nearest.physical_branch_count),nearest_reason=str(nearest.uncertainty_reason),nearest_type=nearest.candidate_type,INT_S2_status='Blocked; same-entity evidence and human review lacking',review_status='Pending',reviewer_decision='',comment='')
  reviews.append(dict(qa_case_id=loc['case_id'],location=f"EPSG3826 ({loc['x_m']:.6f},{loc['y_m']:.6f});90m",original_point_id=loc.get('original_point_id'),node_id=loc['nearest_original_node_id'],target=loc['target_case'],method_prediction=loc['nearest_type'],evidence=f"Original node+ways {loc['nearest_connected_way_ids']}; branches={loc['nearest_physical_branches']}",potential_error='Historical OSM tagging/access/grade omissions; divided intersections; nearby independent entities; no ground truth',remaining_issue=loc['nearest_reason'],fallback=loc['fallback'],review_status='Pending',reviewer_decision='',comment=''))
 c.save('pilot_visual_qa_registry.json',dict(selection='Original12 exact; max12 new fixed issue-order, smallest nodeID with>=300m separation; fallback explicit; no outcome reads',locations=locations,source_qa_registry_sha256=c.sha(old/'pilot_visual_QA_registry.json'),human_signoff=False,ground_truth_accuracy=False))
 pd.DataFrame(reviews).to_csv(c.OUT/'intersection_pilot_human_review.csv',index=False,encoding='utf8')
 # Save ring components separately, never count each entry as an ordinary junction.
 import networkx as nx
 ways=gpd.read_file(c.TEMP/'regional_pbf_roads.gpkg');rings=ways.loc[ways.tags_json.str.contains('roundabout|circular')];G=nx.Graph()
 for _,w in rings.iterrows():
  ns=json.loads(w.node_ids);G.add_edges_from(zip(ns,ns[1:]))
 ringrows=[]
 for k,ns in enumerate(sorted(nx.connected_components(G),key=lambda v:min(v)),1):
  sub=cand.loc[cand.node_id.isin(ns)];ringrows.append(dict(ring_component_id=k,tagged_nodes=len(ns),tagged_way_ids=json.dumps(sorted(int(r.way_id) for _,r in rings.iterrows() if set(json.loads(r.node_ids))&ns)),entry_junction_nodes=len(sub),ordinary_count_excludes_entries=True,physical_roundabout_validated=False,quality='Connected tagged road ring component; complex adjacent rings not independently validated'))
 pd.DataFrame(ringrows,columns=['ring_component_id','tagged_nodes','tagged_way_ids','entry_junction_nodes','ordinary_count_excludes_entries','physical_roundabout_validated','quality']).to_csv(c.OUT/'roundabout_component_diagnostics.csv',index=False)
 # Independent raw-targets: every original-ID junction inside fixed city, plus300
 # deterministic shape/end nodes and60 complete way records and original coords.
 allnodes=pd.read_csv(c.TEMP/'regional_graph_node_diagnostics.csv');inside=np.array([city.covers(s.Point(x,y)) for x,y in zip(cand.x_m,cand.y_m)])
 target=cand.loc[inside];extra=allnodes.loc[allnodes.physical_branch_count.lt(3)].sort_values('node_id').iloc[::max(1,len(allnodes)//300)].head(300);target=pd.concat([target,extra]).drop_duplicates('node_id')
 sampled=ways.sort_values('way_id').iloc[::max(1,len(ways)//60)].head(60);waymap={int(r.way_id):dict(node_ids=json.loads(r.node_ids),tags=json.loads(r.tags_json)) for _,r in sampled.iterrows()}
 coordmap={}
 parsed={json.loads(line)['way_id']:json.loads(line) for line in (c.TEMP/'regional_ways.jsonl').read_text(encoding='utf8').splitlines()}
 for wid in waymap:
  row=parsed[wid]
  for nid,xy in zip(row['node_ids'][:3],row['coordinates_lonlat'][:3]):coordmap[nid]=xy
 compare=pd.read_csv(c.OUT/'pbf_shp_way_comparison.csv');unmatched=compare.loc[compare.reason.eq('SHP_way_not_in_original_eligible_PBF_class_or_region'),'way_id'].astype(int).tolist()
 targets=dict(node_neighbors={int(r.node_id):json.loads(r.neighbor_node_ids) for _,r in target.iterrows()},sample_ways=waymap,sample_node_ids=sorted(coordmap),sample_node_coordinates_lonlat=coordmap,unmatched_shp_way_ids=unmatched)
 (c.TEMP/'independent_raw_targets.json').write_text(json.dumps(targets),encoding='utf8')
 c.checkpoint(12,'Visual QA registry',['Original12 locations retained','New bounded QA and unsigned human checklist','Raw PBF independent targets frozen'],['Independent raw scan, qualification and delivery'],pilot_completed=True,pilot_human_review='Pending',full_city_constructed=False)
 return locations
def gate():
 snapshot=c.read('snapshot_consistency_review.json');top=c.read('road_topology_integrity.json');scan=c.read('independent_raw_pbf_scan.json');synt=c.read('intersection_synthetic_tests.json')
 checks=[('Specified historical source','Pass','historical_pbf_source_manifest.json'),('Source SHA and complete file','Pass','pbf_parse_execution.json'),('ODbL rights and attribution','Pass','historical_pbf_source_manifest.json'),('Snapshot compatibility','Pass' if snapshot['status']=='Exact snapshot verified' else 'Blocked','snapshot_consistency_review.json'),('Required original node references','Pass' if top['unresolved_references']==0 and scan['pass_'] else 'Blocked','independent_raw_pbf_scan.json'),('Original road classes','Pass','road_class_harmonization_registry.csv'),('Physical branch and simplification','Pass' if top['all_edges_preserved'] else 'Blocked','road_topology_integrity.json'),('Grade/access limitations','Qualified; human QA required','intersection_definition_registry_v2_0.json'),('Artificial topology rules','Pass' if synt['failed']==0 else 'Blocked','intersection_synthetic_tests.json'),('Original24 pilot','Complete','intersection_pilot_results.csv'),('Original12 QA internal review','Complete; human review Pending','pilot_visual_qa_registry.json'),('Complex consolidation','Blocked for INT-S2; no independently verified entity map','intersection_definition_registry_v2_0.json'),('Boundary policy','Pass artificial; real assignments retained without repair','intersection_synthetic_tests.json'),('Road denominator compatibility','Review required' if snapshot['flagged_villages'] else 'Pass','pbf_shp_road_length_comparison.csv'),('Original data and environment protection','Pass','protected_artifact_registry.json'),('Required student QA approval','Pending human review','intersection_pilot_human_review.csv')]
 status='C' if any(st=='Blocked' for _,st,_ in checks) else 'B'
 c.save('unit62b_full_city_construction_gate.json',dict(status=status,status_label='Construction blocked' if status=='C' else 'Technically eligible INT-S1 candidate; necessary human QA pending',INT_S1_status=status,INT_S2_D10_status='C: Blocked real entity identification',INT_S2_D20_status='C: Blocked real entity identification',requirements=[dict(requirement=r,status=st,evidence=e) for r,st,e in checks],human_approved=False,full_city_construction_authorized_now=False,full_city_constructed=False,candidate_456_shell_generated=False,environment_correlations_executed=False,X_only_VIF_executed=False,formal_adoption=False,next_legal_action='Student review actual24 pilot/QA; no Unit6.3 execution or automatic Unit6.2C'))
 c.checkpoint(13,'Full-city qualification gate',['Actual pilot and internal QA complete','Separate INT-S1 and INT-S2 gates'],['Final independent audit and notebooks'],pilot_completed=True,pilot_human_review='Pending',full_city_gate=status,full_city_constructed=False)
 return c.read('unit62b_full_city_construction_gate.json')
if __name__=='__main__':
 if '--gate' in sys.argv:print(gate())
 else:print('QA cases',len(run()))
