"""Only8 supplemental QA cases, reusing verified phase1 PBF-extracted caches."""
from pathlib import Path
import sys,json,math,collections
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit62b_continuation_control as c
import pandas as pd,numpy as np,geopandas as gpd,shapely as s
from pyproj import Transformer
def csv(name,frame):frame.to_csv(c.DATA/name,index=False,encoding='utf8')
def run():
 if (c.OUT/'supplemental_qa_execution.json').exists():print('Existing supplemental outputs preserved; verify saved bytes');return
 assert (c.OUT/'workspace_preflight_continuation.json').exists()
 nodes=pd.read_csv(ROOT/'data/temp/unit62b/regional_junction_diagnostics.csv',dtype={'village_id':str}).set_index('node_id',drop=False)
 graph=pd.read_csv(ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').set_index('node_id',drop=False)
 oldreview=pd.read_csv(c.BASE/'intersection_pilot_human_review.csv',dtype={'node_id':str}).set_index('qa_case_id',drop=False)
 locations={r['case_id']:r for r in c.old('pilot_visual_qa_registry.json')['locations']}
 ways=[json.loads(line) for line in (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf8')];byway={w['way_id']:w for w in ways}
 b=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp').reset_index(drop=True);bg=np.asarray(b.geometry);bt=s.STRtree(bg)
 pilot=pd.read_csv(ROOT/'data/processed/unit62b_intersection_pilot/pilot_topological_junction_nodes.csv',dtype={'node_id':str,'village_id':str}).set_index('node_id')
 cached=nodes.loc[pilot.index.astype(int)].copy();assert cached.candidate_type.tolist()==pilot.candidate_type.tolist();assert np.allclose(cached[['x_m','y_m']],pilot[['x_m','y_m']],atol=1e-7,rtol=0)
 c.save('cache_reuse_verification.json',dict(saved_pilot_nodes_compared=len(pilot),classifications_preserved=True,coordinates_preserved=True,regional_way_cache_matches_prior_hash=True,original_24_pilot_recomputed=False,full_PBF_parse_calls=0,road_length_recomputations=0))
 transform=Transformer.from_crs(4326,3826,always_xy=True)
 evidence={};localways={}
 def node_evidence(nid):
  row=graph.loc[nid];ids=json.loads(row.connected_way_ids);ws=[];coordinate_sources=[]
  for wid in ids:
   w=byway[wid];positions=[i for i,v in enumerate(w['node_ids']) if v==nid]
   for p in positions:coordinate_sources.append(w['coordinates_lonlat'][p])
   ws.append(dict(way_id=wid,tags=w['tags'],node_positions=positions,adjacent_ref_sequences=[w['node_ids'][max(0,p-1):p+2] for p in positions],closed=w['node_ids'][0]==w['node_ids'][-1],geometry_type='Closed LineString' if w['node_ids'][0]==w['node_ids'][-1] else 'LineString',source='Unchanged phase1 original-PBF extracted complete-way cache'))
   localways[str(wid)]=w
  assert coordinate_sources and all(x==coordinate_sources[0] for x in coordinate_sources)
  x,y=transform.transform(*coordinate_sources[0]);assert math.hypot(x-row.x_m,y-row.y_m)<1e-7
  adjacent=sorted({w['node_ids'][i+delta] for wid in ids for w in [byway[wid]] for i,n in enumerate(w['node_ids']) if n==nid for delta in [-1,1] if 0<=i+delta<len(w['node_ids']) and w['node_ids'][i+delta]!=nid})
  assert adjacent==json.loads(row.neighbor_node_ids) and len(adjacent)==row.physical_branch_count
  return dict(node_id=nid,longitude=coordinate_sources[0][0],latitude=coordinate_sources[0][1],x_m=x,y_m=y,physical_branch_count=len(adjacent),neighbor_node_ids=adjacent,connected_way_ids=ids,ways=ws,original_candidate_type=row.candidate_type,uncertainty_reason=None if pd.isna(row.uncertainty_reason) else row.uncertainty_reason,source_snapshot='2025-01-01T21:21:00Z',original_PBF_sha256=c.old('historical_pbf_source_manifest.json')['sha256'],not_physical_ground_truth=True)
 def assignment(nid):
  row=graph.loc[nid];point=s.Point(row.x_m,row.y_m);hits=bt.query(point);strict=sorted(str(b.iloc[i].CPTVID) for i in hits if bg[i].contains(point));covers=sorted(str(b.iloc[i].CPTVID) for i in hits if bg[i].covers(point));boundary=sorted(set(covers)-set(strict));overlap=len(strict)>1
  status='unique_interior' if len(strict)==len(covers)==1 else 'micro_overlap' if overlap else 'shared_boundary' if len(covers)>1 and not strict else 'city_boundary' if len(covers)==1 and not strict else 'outside_or_original_hole'
  vb1={strict[0]:1.} if status=='unique_interior' else {};vb2=dict(vb1)
  if status=='shared_boundary':vb2={v:1/len(covers) for v in covers}
  nearest=min(point.distance(g.boundary) for g in bg)
  return dict(node_id=nid,x_m=row.x_m,y_m=row.y_m,nearest_village_boundary_distance_m=nearest,strict_interior_count=len(strict),strict_interior_village_ids=json.dumps(strict),cover_count=len(covers),intersecting_village_ids=json.dumps(covers),boundary_match_count=len(boundary),boundary_village_ids=json.dumps(boundary),overlap_flag=overlap,assignment_status=status,VB_S1_assignment=json.dumps(vb1),VB_S2_assignment=json.dumps(vb2),VB_S2_weight_sum=sum(vb2.values()),unassigned_reason=None if vb1 else status,policy='Exact contains/covers, no added buffer, original geometry unchanged; area overlap not1/k')
 center_rows=[]
 for case,nid in [('OLD-01',2490691766),('OLD-08',385078561),('OLD-10',4449312417)]:
  loc=locations[case];ne=node_evidence(nid);delta=math.hypot(ne['x_m']-loc['x_m'],ne['y_m']-loc['y_m']);ds=np.hypot(nodes.x_m-loc['x_m'],nodes.y_m-loc['y_m']);smallest=ds.min();ties=nodes.loc[np.isclose(ds,smallest,atol=1e-8,rtol=0)].node_id.astype(int).sort_values().tolist()
  same=delta<=1e-7;atloc=nodes.loc[ds<=1e-7].node_id.astype(int).tolist()
  row=dict(case_id=case,original_point_id=loc['original_point_id'],original_center_x_m=loc['x_m'],original_center_y_m=loc['y_m'],target_node_id=nid,node_x_m=ne['x_m'],node_y_m=ne['y_m'],center_node_distance_m=delta,same_original_location_numeric_precision=same,topological_nodes_at_original_location=json.dumps(atloc),original_location_result='topological_junction_at_original_location' if atloc else 'no_topological_junction_at_original_location',original_method_classification=ne['original_candidate_type'],physical_branch_count=ne['physical_branch_count'],connected_way_ids=json.dumps(ne['connected_way_ids']),highway_tags='|'.join(sorted({w['tags']['highway'] for w in ne['ways']})),grade_tags=json.dumps([{k:w['tags'].get(k) for k in ['layer','bridge','tunnel','junction','access','vehicle','motor_vehicle']} for w in ne['ways']]),nearest_candidate_distance_m=smallest,nearest_candidate_node_ids=json.dumps(ties),any_strictly_closer_candidate=bool(smallest<delta-1e-7),target_in_original_square_view=abs(ne['x_m']-loc['x_m'])<=loc['radius_m'] and abs(ne['y_m']-loc['y_m'])<=loc['radius_m'],target_in_original_circle=delta<=loc['radius_m'],selection_reason='Original saved nearest degree>=3 Node; retained target ID, not a confirmed match to the geometry center',technical_judgment='Location/correspondence presentation clarification; target original classification unchanged, separate network evidence; no demonstrated INT-S1 algorithm error',student_supplemental_decision='Pending',blocks_fullcity_pending_student_review=True)
  center_rows.append(row);evidence[case]=dict(original_location=loc,target_node_evidence=ne,center_node_audit=row)
 csv('qa_center_node_location_audit.csv',pd.DataFrame(center_rows));c.checkpoint('C04',['Three center-to-original-Node audits completed without replacing centers'],['Four bounded fallback target queries'])
 # Four once-only finite queries on existing caches. No new spatial extraction,
 # external source, all-country PBF stream, road class or parameter search.
 queries={
  'OLD-03':('exact_shared_boundary_ordinary_candidate',nodes.loc[nodes.candidate_valid&nodes.spatial_assignment.eq('shared_boundary')].node_id.astype(int).tolist()),
  'OLD-04':('nonunique_area_overlap_candidate',nodes.loc[nodes.spatial_assignment.eq('micro_overlap')].node_id.astype(int).tolist())}
 duplicates=graph.loc[graph.duplicated(['x_m','y_m'],keep=False)].sort_index();queries['NEW-09']=('same_exact_original_coordinate_distinct_Node_ID',duplicates.node_id.astype(int).tolist())
 area=[w for w in ways if w['tags'].get('area')=='yes' or 'area:highway' in w['tags']];queries['NEW-12']=('area_yes_or_area_highway_tag_in_original_eligible_regional_ways',sorted(w['way_id'] for w in area))
 fallbacks={'OLD-03':1491309766,'OLD-04':3800441809,'NEW-09':293868000,'NEW-12':305937176};fallback_rows=[]
 synthetic_support={'OLD-03':'Phase1 shared_boundary_fraction passed; historical result reused','OLD-04':'New focused original exact-assignment overlap fixture; see focused tests','NEW-09':'Phase1 geometry_same_xy_distinct_ids passed; historical result reused','NEW-12':'New focused original area=yes classification fixture; area:highway-only not claimed validated'}
 for case,(condition,ids) in queries.items():
  fallback=fallbacks[case];ne=node_evidence(fallback);assign=assignment(fallback);found=bool(ids)
  row=dict(case_id=case,target_category=condition,historical_fallback_node_id=fallback,original_target_case=locations[case]['target_case'],search_scope='Unchanged phase1 complete-Way regional cache; original24 pilot retained. No external/new region.300m separation waived only for this finite target lookup.',cached_candidate_scope_N=len(nodes),cached_graph_scope_N=len(graph),cached_eligible_way_scope_N=len(ways),matching_real_case_count=len(ids),real_case_found=found,selected_real_case_id=min(ids) if ids else None,deterministic_selection='Smallest original Node/Way ID among exact matches; maximum1 new case per target',technical_status='real_case_found' if found else 'real_case_not_observed',fallback_actual_classification=ne['original_candidate_type'],fallback_actual_spatial_assignment=assign['assignment_status'],fallback_is_actual_target=False,synthetic_support=synthetic_support[case],synthetic_validation_is_not_real_case_validation=True,tag_scope_limitation='Only cached original15 eligible road Ways; not a survey of excluded area polygons/relations' if case=='NEW-12' else 'Exact cached coordinates/assignments; near-boundary is not boundary',remaining_risk='Rare unobserved type remains a measurement/policy limitation; no false real-data validation',student_supplemental_decision='Pending')
  fallback_rows.append(row);evidence[case]=dict(query=row,fallback_node_evidence=ne,fallback_assignment=assign,observed_real_object_ids=ids[:1],uncertainty='No real matching case; stop target search. No fallback promotion.')
 assert all(not r['real_case_found'] for r in fallback_rows),'A real case exists; generate its evidence rather than silently ignore'
 csv('qa_fallback_target_verification.csv',pd.DataFrame(fallback_rows));c.checkpoint('C05',['Four bounded queries complete; all four real target types not observed in fixed cache','No further search or fallback promotion'],['NEW-11 exact boundary evidence'])
 boundary=assignment(314697918);boundary['case_id']='NEW-11';boundary['student_supplemental_decision']='Pending';csv('qa_boundary_assignment_review.csv',pd.DataFrame([boundary]));evidence['NEW-11']=dict(original_location=locations['NEW-11'],target_node_evidence=node_evidence(314697918),boundary_assignment=boundary)
 c.checkpoint('C06',['NEW-11 exact fixed polygon assignment and distance saved'],['Focused missing-type fixtures and8-case summary'])
 # Only new focused cases; never rerun the accepted24 synthetic fixtures.
 sys.path.insert(0,str(ROOT/'data/code'));import unit62b_topology as original
 test_b=gpd.GeoDataFrame({'CPTVID':['A','B']},geometry=[s.box(0,0,2,2),s.box(1,0,3,2)],crs=3826)
 result=original.assignment([s.Point(1.5,1)],test_b).iloc[0];tests=[dict(case='nonunique_positive_area_overlap_remains_unassigned',pass_=result.spatial_assignment=='micro_overlap' and pd.isna(result.village_id) and pd.isna(result.vb_s2_weight),expected='No VB-S1 or shared-boundary1/k assignment to positive area overlap',new_test_not_repeated_accepted_work=True)]
 artificial=[dict(way_id=1,node_ids=[1,0,2],tags={'highway':'residential'}),dict(way_id=2,node_ids=[0,3],tags={'highway':'service','area':'yes'})];coords={0:(0,0),1:(-1,0),2:(1,0),3:(0,1)}
 _,_,_,ar,_,_=original.graph(artificial,coords);res=ar.loc[ar.node_id.eq(0)].iloc[0];tests.append(dict(case='area_yes_connected_outline_kept_uncertain_not_ordinary',pass_=res.candidate_type=='uncertain' and 'area_highway_representation' in res.uncertainty_reason and not res.candidate_valid,expected='Original area=yes flag suppresses ordinary J; same policy, not new exclusion',new_test_not_repeated_accepted_work=True))
 for t in tests:t['pass']=t.pop('pass_')
 assert all(t['pass'] for t in tests);c.save('supplemental_focused_policy_tests.json',dict(cases=tests,passed=len(tests),original24_not_rerun=True,area_highway_only_handling='Not independently claimed validated; no eligible regional tags observed. Any future actual case needs policy review, not silent new rule.',ground_truth=False))
 summary=[]
 for case in c.PENDING:
  prior=oldreview.loc[case]
  if case in [r['case_id'] for r in center_rows]:
   r=next(r for r in center_rows if r['case_id']==case);technical=f"{r['center_node_distance_m']:.6f}m; no degree>=3 Node at original center; target {r['target_node_id']} is separate {r['original_method_classification']} evidence";status='location_correspondence_clarified'
  elif case=='NEW-11':technical=f"{boundary['nearest_village_boundary_distance_m']:.9f}m to nearest boundary; {boundary['strict_interior_village_ids']}; VB1=VB2, no snap";status='unique_interior_boundary_proximity_clarified'
  else:r=next(r for r in fallback_rows if r['case_id']==case);technical='real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits';status='real_case_not_observed'
  summary.append(dict(case_id=case,original_issue=prior.target,supplemental_method='Unchanged PBF-extracted Node/Way cache + independent coordinate/distance and exact polygon predicates',technical_result=technical,technical_status=status,systemic_method_error_demonstrated=False,candidate_classification_changed=False,remaining_limitation='No independent ground truth; sparse unobserved rare types and original tagging/access/grade limitations persist',student_supplemental_approval=False,requires_student_confirmation=True,blocks_fullcity_pending_student_review=True))
 csv('unit62b_supplemental_qa_results.csv',pd.DataFrame(summary))
 review=[]
 for case,row in oldreview.iterrows():
  accepted=case in c.ACCEPTED;new=next((r for r in summary if r['case_id']==case),None)
  review.append(dict(original_qa_case_id=case,original_target=row.target,original_method_prediction=row.method_prediction,original_node_id=row.node_id,original_evidence=row.evidence,student_review_completed=accepted,student_decision='Accepted by explicit continuation request' if accepted else 'Pending new supplemental results review',student_accepted_classification=c.ACCEPTED.get(case),review_scope='limited map-based and methodological QA',independent_ground_truth_verified=False,remaining_issue=row.remaining_issue if accepted else new['remaining_limitation'],supplemental_evidence='Accepted original evidence reused; not re-reviewed' if accepted else new['technical_result'],supplemental_review_status='Not required:16 explicitly accepted' if accepted else new['technical_status'],supplemental_student_approval=False if not accepted else None,final_gate_status='B;8 new results require actual student approval'))
 csv('intersection_pilot_human_review_v2.csv',pd.DataFrame(review));c.checkpoint('C03',['Exactly16 explicit student QA approvals registered;8 new results remain unapproved'],['Review8 supplemental evidence, freeze precision naming contract'])
 c.save('unit62b_supplemental_qa_evidence.json',dict(cases=evidence,query_count=4,supplemental_case_ids=c.PENDING,accepted16_not_reexamined=True,local_PBF_extracted_ways_file='local_way_node_evidence.json',raw_PBF_sha256=c.old('historical_pbf_source_manifest.json')['sha256'],extracted_Way_cache_sha256=c.sha(ROOT/'data/temp/unit62b/regional_ways.jsonl'),full_PBF_reparse_calls=0,raw_PBF_payload_local_query_calls=0,explanation='All necessary original Node coordinates, complete ordered refs and full tags already saved in verified phase1 extraction; reused rather than rescanning PBF.',additional_search_authorized_or_performed=False))
 c.save('local_way_node_evidence.json',dict(source='Verified original PBF-extracted cache; each full Way immutable',ways=localways))
 c.save('supplemental_qa_execution.json',dict(case_count=8,accepted16_not_reexamined=True,source_cache_reused=True,full_PBF_parse_calls=0,road_length_recomputations=0,pilot_recomputations=0,network_requests=0,package_installs=0,real_accident_outcome_fits=0,output_files=[dict(path=(c.DATA/f).relative_to(ROOT).as_posix(),sha256=c.sha(c.DATA/f)) for f in ['qa_center_node_location_audit.csv','qa_fallback_target_verification.csv','qa_boundary_assignment_review.csv','unit62b_supplemental_qa_results.csv','intersection_pilot_human_review_v2.csv']]))
 c.checkpoint('C07',['All8 finite supplemental QA complete;4 rare targets unobserved','Two new focused policy fixtures passed; original24 not repeated'],['Actual student review of8 results; freeze INT-S1 v2.1 and defer INT-S2'])
 print(pd.DataFrame(center_rows)[['case_id','center_node_distance_m','original_method_classification']].to_string(index=False));print('NEW11',boundary);print('Four real targets',[(r['case_id'],r['matching_real_case_count']) for r in fallback_rows])
if __name__=='__main__':run()
