"""Independent checks of saved new QA, never calls supplemental production helpers."""
import json,math,collections,sys
import pandas as pd,numpy as np,geopandas as gpd,shapely
from pyproj import Transformer
import unit62b_continuation_control as c

def run():
 checks=[]
 def ck(name,value):
  checks.append(dict(check=name,passed=bool(value)));assert value,name
 count=c.protected_check();ck('All protected previous artifacts, input pins and original environment unchanged',count>0)
 old=c.verify_old_manifest();ck('Original109 manifest entries preserved',old['files_verified']==109)
 center=pd.read_csv(c.DATA/'qa_center_node_location_audit.csv');fallback=pd.read_csv(c.DATA/'qa_fallback_target_verification.csv');boundary=pd.read_csv(c.DATA/'qa_boundary_assignment_review.csv');review=pd.read_csv(c.DATA/'intersection_pilot_human_review_v2.csv');summary=pd.read_csv(c.DATA/'unit62b_supplemental_qa_results.csv')
 ck('Exactly24 QA cases, unique',len(review)==24 and review.original_qa_case_id.is_unique)
 ck('Exactly16 accepted original IDs',set(review.loc[review.student_review_completed,'original_qa_case_id'])==set(c.ACCEPTED))
 ck('Exactly8 pending supplemental IDs',set(summary.case_id)==set(c.PENDING) and len(summary)==8)
 for row in review.loc[review.student_review_completed].itertuples():ck(row.original_qa_case_id+' exact accepted class',row.student_accepted_classification==c.ACCEPTED[row.original_qa_case_id])
 ck('New8 decisions all unapproved',not summary.student_supplemental_approval.any())
 ck('No independent physical ground truth claimed',not review.independent_ground_truth_verified.any())
 # Independent reconstruction from immutable complete original Way refs, not saved helper.
 ways={}
 needed=set()
 evidence=c.read('unit62b_supplemental_qa_evidence.json')['cases']
 for e in evidence.values():
  ne=e.get('target_node_evidence',e.get('fallback_node_evidence'));needed.update(ne['connected_way_ids'])
 all_area=0
 with (c.ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf8') as f:
  for line in f:
   w=json.loads(line);all_area+=int(w['tags'].get('area')=='yes' or 'area:highway' in w['tags'])
   if w['way_id'] in needed:ways[w['way_id']]=w
 trans=Transformer.from_crs('EPSG:4326','EPSG:3826',always_xy=True)
 b=gpd.read_file(c.ROOT/'data/raw/G97_A_CAVLGE_P.shp');ck('Original456 polygon skeleton retained',len(b)==456 and b.CPTVID.astype(str).is_unique)
 for case,e in evidence.items():
  ne=e.get('target_node_evidence',e.get('fallback_node_evidence'));nid=ne['node_id'];neighbors=set();xy=[]
  for wid in ne['connected_way_ids']:
   w=ways[wid];ix=[j for j,n in enumerate(w['node_ids']) if n==nid]
   ck(f'{case} Way{wid} original ref incidence',len(ix)>0)
   for j in ix:
    xy.append(w['coordinates_lonlat'][j])
    neighbors.update(w['node_ids'][max(0,j-1):min(j+2,len(w['node_ids']))])
   ck(f'{case} Way{wid} exact original full tags',next(z['tags'] for z in ne['ways'] if z['way_id']==wid)==w['tags'])
  neighbors.discard(nid);ck(case+' distinct physical branches from original refs',len(neighbors)==ne['physical_branch_count'] and sorted(neighbors)==ne['neighbor_node_ids'])
  xx,yy=trans.transform(xy[0][0],xy[0][1]);ck(case+' original coordinate transform',np.allclose([xx,yy],[ne['x_m'],ne['y_m']],atol=1e-7,rtol=0))
  if case in center.case_id.tolist():
   r=center.loc[center.case_id.eq(case)].iloc[0];d=float(np.linalg.norm(np.array([xx,yy])-np.array([r.original_center_x_m,r.original_center_y_m])))
   ck(case+' independent center distance',abs(d-r.center_node_distance_m)<1e-7);ck(case+' original center not target Node',d>1 and r.original_location_result=='no_topological_junction_at_original_location')
  if case=='NEW-11':
   p=shapely.Point(xx,yy);inside=[str(r.CPTVID) for r in b.itertuples() if p.within(r.geometry)];covered=[str(r.CPTVID) for r in b.itertuples() if r.geometry.intersects(p)];distance=min(r.geometry.boundary.distance(p) for r in b.itertuples());r=boundary.iloc[0]
   ck('NEW11 strict unique interior6300800036',inside==covered==['6300800036']);ck('NEW11 independent nearest-boundary distance',abs(distance-r.nearest_village_boundary_distance_m)<1e-8);ck('NEW11 both exact weights1',json.loads(r.VB_S1_assignment)==json.loads(r.VB_S2_assignment)=={'6300800036':1.0});ck('NEW11 no area overlap',not r.overlap_flag)
 graph=pd.read_csv(c.ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv',usecols=['node_id','x_m','y_m']);ck('Original graph IDs unique',graph.node_id.is_unique)
 xycounts=collections.Counter(zip(graph.x_m,graph.y_m));duplicates=sum(n for n in xycounts.values() if n>1);ck('NEW09 independent exact coordinate frequency duplicates0',duplicates==0)
 statuses=pd.read_csv(c.ROOT/'data/temp/unit62b/regional_junction_diagnostics.csv',usecols=['spatial_assignment','node_id','candidate_type','candidate_valid']);ck('OLD03 no observed shared-boundary ordinary candidate',not ((statuses.spatial_assignment=='shared_boundary')&statuses.candidate_valid).any());ck('OLD04 no observed positive-area overlap candidate',not statuses.spatial_assignment.isin(['micro_overlap']).any());ck('NEW12 no original eligible regional area tags',all_area==0)
 for r in fallback.itertuples():ck(r.case_id+' fallback never promoted',not r.real_case_found and r.matching_real_case_count==0 and not r.fallback_is_actual_target and r.technical_status=='real_case_not_observed')
 ck('Graph candidate classification exclusivity preserved',set(statuses.candidate_type)<=set(['ordinary_topological_junction','uncertain','ramp_network_junction','roundabout_entry_node']))
 ck('Ordinary J iff candidate_valid',np.array_equal(statuses.candidate_valid,statuses.candidate_type.eq('ordinary_topological_junction')))
 ck('No same Node counted twice in saved junction cache',statuses.node_id.is_unique)
 ck('New focused two fixtures passed; accepted24 not rerun',c.read('supplemental_focused_policy_tests.json')['passed']==2 and c.read('supplemental_focused_policy_tests.json')['original24_not_rerun'])
 contract=c.read('intersection_definition_registry_v2_1.json');ck('Exactly four fixed specifications',len(contract['specifications'])==4);ck('Original algorithm hash retained',contract['classification_algorithm_sha256']==c.sha(c.ROOT/'data/code/unit62b_topology.py'))
 ck('INT-S2 both Deferred',c.read('intersection_method_deferral.json')['INT_S2_D10']=='Deferred' and c.read('intersection_method_deferral.json')['INT_S2_D20']=='Deferred')
 ck('VB-S2 includes exact boundary only, not positive-area overlap','positive area overlap' in contract['VB_S2']);ck('Undefined uncertainty share NA contract','NA if J+U=0' in contract['uncertainty_share'])
 ck('Fullcity conditional execution not performed',not c.read('unit62b_full_city_construction_gate_v2.json')['full_city_constructed']);ck('No empty456 placeholders',not (c.ROOT/'data/processed/unit62b_full_city_intersections').exists())
 for fld,value in [('chapter6_model_budget',171),('official_research_progress',.74),('new_accident_outcome_association_analysis',0),('real_accident_outcome_model_fits',0),('formal_new_feature_adoption_authorized',False),('unit63_execution_authorized',False)]:ck(fld+' retained',c.read('unit62b_final_student_decision_handoff.json')[fld]==value)
 negative=[]
 for action in ['download','original_environment','repeat_accepted_work','mark_student_approved','fallback_as_target','INT-S2','fullcity','formal_data','outcome_correlation','outcome_fit','budget_change','hypothesis_change','unit62c','unit63','git_write']:
  rejected=False
  try:c.guard(action,case='OLD-01',student_approved=False)
  except AssertionError:rejected=True
  negative.append(dict(action=action,rejected=rejected,pass_=rejected))
 ck('All15 negative authorization cases rejected',all(t['rejected'] for t in negative))
 for t in negative:t['pass']=t.pop('pass_')
 c.save('unit62b_continuation_negative_tests.json',dict(cases=negative,passed=len(negative),actual_forbidden_actions_attempted=False,test_type='Guard inputs only; no forbidden side effects'))
 # Forty requested domains: do not mislabel skipped conditional domains as verified.
 labels=['PBF SHA','SHP SHA','Association SHA','original roads/major unchanged','original24 pilot unchanged','original24 QA immutable','accepted16 correct','pending8 exact','center coordinates/distances','fallback vs real target','no fabricated pass','INTS2 Deferred','original classification unchanged','J/U mutually exclusive','unique Node IDs','ramp/roundabout separate','VB1 unique interior NEW11','VB2 boundary policy and original fixtures','NEW11 weights sum1','original456 skeleton retained','fullcity J+U arithmetic','fullcity uncertainty share','accepted compatible road length reference','fixed original area reference','fullcity J/A formula evaluation','fullcity J/L formula evaluation','NA/zero contract','fullcity definition sensitivity','fullcity boundary sensitivity','21 environmental pairs','Pearson/Spearman environmental calculations','EXT-I1-I4 design matrices','VIF/rank','core protocol unchanged','budget171','progress74','new outcome associations0','actual outcome fits0','formal new variables0','Git writes0']
 skipped={21,22,25,26,28,29,30,31,32,33}
 domains=[dict(number=i+1,domain=l,status='Not executed' if i+1 in skipped else 'Pass',qualification='Task17 StatusB; no numerical verification claimed' if i+1 in skipped else 'Within local cache QA / immutable source / contract scope; not physical truth') for i,l in enumerate(labels)]
 git=c.gitstate();ck('Same legitimate main/HEAD/cached ref baseline',git['HEAD']==git['cached_origin_main']==c.read('workspace_preflight_continuation.json')['git']['HEAD'] and git['branch']=='main');ck('Index remains empty',git['staged']=='')
 c.save('unit62b_continuation_final_verification.json' if '--final' in sys.argv else 'unit62b_continuation_independent_verification.json',dict(checks=checks,checks_passed=len(checks),protected_previous_files=count,old_manifest=old,requested40_domains=domains,conditional_numeric_domains_not_executed=sorted(skipped),independent_methods='Separate immutable ref loop, np.linalg.norm, inverse polygon predicates, frequency Counter, saved source fingerprints; never calls supplemental QA producer',accepted_phase1_not_recomputed=True,original24_synthetic_not_rerun=True,raw_PBF_reparse_calls=0))
 c.checkpoint('C15',['Independent saved-evidence verification completed',f'{len(negative)} guard rejections passed; conditional numerical domains Not executed'],['Notebook clean reviews and final delivery'])
 print('Independent checks',len(checks),'protected files',count,'guard cases',len(negative))
if __name__=='__main__':run()
