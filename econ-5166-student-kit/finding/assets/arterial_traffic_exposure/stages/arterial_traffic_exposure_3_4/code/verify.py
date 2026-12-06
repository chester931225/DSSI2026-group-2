"""Independent3.4 role, scope, card, saved Notebook and frozen3.3 verification."""
from common import *
import nbformat,base64
Q=K/'data/temp/arterial_traffic_exposure_3_3'
def main():
 assert not (D/'independent_verification.json').exists();protected_check()
 for r in read(D/'source_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 seal=read(Q/'output_manifest.json')
 for r in seal['files']:assert sha(Q/r['relative_path'])==r['sha256']
 assert sha(Q/'output_manifest.json')==read(D/'ATER_3_4_Case_Design_Protocol.json')['input3_3_seal_sha256']
 vv={r['village_id']:r for r in rows(Q/'village_case_input_114.csv')};assert len(vv)==114
 mem={(r['scenario'],r['pair_id']):r for r in rows(Q/'case_threshold_membership_registry.csv')}
 dd={(r['scenario'],r['village_id']):r for r in rows(Q/'type_D_reference_candidates.csv')}
 roles=rows(D/'case_role_registry.csv');assert len(roles)==11
 byrole={r['role_id']:r for r in roles};plans={};rolecounts={}
 for plan,n in [('A',7),('B',5),('C',6)]:
  rr=rows(D/f'proposed_case_package_{plan}.csv');ids={r['village_id'] for r in rr};plans[plan]=ids
  assert len(ids)==n and ids<=set(vv) and all(r['status']=='PROPOSED_PENDING_STUDENT_ACCEPTANCE' for r in rr)
  expected={i for r in roles if r['plan']==plan for i in r['unit_id'].split('|')};assert ids==expected
  rolecounts[plan]=sum(r['plan']==plan for r in roles)
 assert rolecounts=={'A':4,'B':3,'C':4}
 for r in roles:
  ty=r['case_type'];s=r['scenario'];u=r['unit_id']
  assert (dd[s,u]['D'] if ty=='D' else mem[s,u][ty])=='True'
  if r['strict_qualified']=='True':assert (dd['STRICT',u]['D'] if ty=='D' else mem['STRICT',u][ty])=='True'
  if r['plan']=='B':assert r['strict_qualified']=='True'
  if r['plan']=='A':assert s=='MAIN' and ty in ['A','C','D']
  if ty=='B':assert s=='RELAXED' and mem['MAIN',u]['B']=='False' and r['exploratory_not_MAIN']=='True'
 rank=rows(Q/'candidate_display_priority_registry.csv')
 assert next(r['unit_id'] for r in roles if r['role_id']=='A_A_1')==next(r['unit_id'] for r in rank if r['case_type']=='A' and r['rank']=='1')
 assert next(r['unit_id'] for r in roles if r['role_id']=='A_C_2')==next(r['unit_id'] for r in rank if r['case_type']=='C' and r['rank']=='1')
 assert next(r['unit_id'] for r in roles if r['role_id']=='A_D_4')==next(r['unit_id'] for r in rank if r['case_type']=='D' and r['rank']=='1')
 case=rows(D/'proposed_final_case_registry.csv');ids={r['village_id'] for r in case};assert len(case)==len(ids)==12 and ids==set.union(*plans.values())
 for r in case:
  src=vv[r['village_id']]
  for c in ENV+['observed_accident_count','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio']:
   assert abs(float(r[c])-float(src[c]))<1e-9
  assert r['selected_final_case']=='False' and r['status']=='PROPOSED_PENDING_STUDENT_ACCEPTANCE'
  for q in range(1,8):assert r['updated_Q'+str(q)]==src['updated_Q'+str(q)]
 obs={(r['village_id'],canon(r['observation_id'])):r for r in rows(Q/'reviewed_case_traffic_observations.csv')}
 app=rows(D/'case_role_scope_application.csv');seen=set()
 for r in app:
  k=(r['application_role_id'],r['village_id'],canon(r['observation_id']));assert k not in seen;seen.add(k)
  role=byrole[r['application_role_id']];src=obs[r['village_id'],canon(r['observation_id'])]
  assert r['village_id'] in role['unit_id'].split('|') and r['application_plan']==role['plan']
  expected='STRICT' if role['plan']=='B' and role['strict_qualified']=='True' else role['scenario'];assert r['application_scenario']==expected
  assert float(r['effective_length_m'])>=THRESH[expected]['length'] and src['interpretable']=='True' and src['unresolved_native_source_flag']=='False'
  for c in ['endpoint_average_proxy','upstream_count','downstream_count','effective_length_m','inclusive_length_m','shared_boundary_length_m']:
   assert abs(float(r[c])-float(src[c]))<1e-9
  for c in ['source_pair','endpoint_identity','original_directed_edge_ids','endpoint_date_regime']:assert j(r[c])==j(src[c])
  if src['unadjusted_count_proxy']=='':assert r['unadjusted_count_proxy']==''
  assert not (r['upstream_site'].split('|')[1]=='EI022' and r['upstream_approach']=='A' and 'MOTORCYCLE' in r['metric'])
  assert not (r['upstream_site'].split('|')[1]=='EI064' and r['upstream_approach']=='D' and 'MOTORCYCLE' in r['metric'])
 scopes=rows(D/'applied_pair_scope_registry.csv');orig={r['scope_id']:r for r in rows(Q/'pair_traffic_scope_eligibility.csv')}
 q6=set(r['pair_id'] for r in orig.values() if r['Q6_source_qualified']=='True');assert len(q6)==8
 for r in scopes:
  src=orig[r['scope_id']];role=byrole[r['role_id']];h=THRESH[r['application_scenario']]
  assert r['pair_id']==role['unit_id'] and min(float(r['a_effective_m']),float(r['b_effective_m']))>=h['length']
  assert r['analysis_level']=='SINGLE_LOGICAL_PAIR_ENDPOINT_MEAN'
  for c in ['a_value','b_value','a_effective_m','b_effective_m']:assert float(r[c])==float(src[c])
  if role['case_type']=='B':assert r['pair_id'] in q6 and r['Q6_source_qualified']=='True' and r['direct_shared']=='False' and float(r['traffic_ratio'])>=h['traffic_ratio']
  if role['case_type']=='C':assert r['shared_type']=='C1_EXACT_SHARED_PROXY' and j(r['a_source_pair'])==j(r['b_source_pair']) and r['a_logical_pair']==r['b_logical_pair']
 sharing=rows(D/'applied_case_source_sharing_registry.csv')
 for r in sharing:
  oo=[x for x in app if x['application_plan']==r['plan']];aa=[x for x in oo if x['village_id']==r['village_a']];bb=[x for x in oo if x['village_id']==r['village_b']]
  for rawcol,outcol in [('source_pair','shared_native_IDs'),('original_directed_edge_ids','shared_directed_edges'),('endpoint_identity','shared_endpoint_approaches')]:
   a={e for x in aa for e in j(x[rawcol])};b={e for x in bb for e in j(x[rawcol])};assert set(j(r[outcol]))==a&b
 inv={r['plan']:r for r in rows(D/'case_package_applied_source_inventory.csv')}
 for plan in plans:
  oo=[r for r in app if r['application_plan']==plan];r=inv[plan]
  assert int(r['unique_villages'])==len(plans[plan]) and int(r['native_source_IDs'])==len({e for x in oo for e in j(x['source_pair'])})
  assert int(r['original_directed_edges'])==len({e for x in oo for e in j(x['original_directed_edge_ids'])}) and not r['statistical_effective_N']
 # Geometry is an exact saved clipped-row subset, never new segmentation or event matching.
 gg={(r['village_id'],r['directed_edge_id']):r for r in rows(C/'evidence/cumulative_edge_village_geometry.csv')}
 selgeo=rows(D/'selected_candidate_segment_geometry_registry.csv');assert len({(r['village_id'],r['directed_edge_id']) for r in selgeo})==len(selgeo)
 for r in selgeo:
  src=gg[r['village_id'],r['directed_edge_id']]
  for c in ['inclusive_m','effective_m','shared_boundary_m']:assert float(r[c])==float(src[c])
  for c in ['effective_geometry_wkt','inclusive_geometry_wkt']:assert r[c]==src[c]
 for r in case:
  path=D/'case_cards'/(r['village_id']+'.md');text=path.read_text(encoding='utf-8');assert 'PROPOSED_PENDING_STUDENT_ACCEPTANCE' in text and r['village_id'] in text
  for c in ['fitted_conditional_mean','raw_residual','observed_to_fitted_ratio']:assert format(float(r[c]),'.6f') in text
 assert len(list((D/'pair_cards').glob('*.md')))==6
 assert len(rows(D/'case_research_question_matrix.csv'))==11 and all(r['analysis_not_executed']=='True' for r in rows(D/'case_research_question_matrix.csv'))
 assert all(r['actual_match_performed']=='False' for r in rows(D/'case_analysis_unit_registry.csv'))
 for name in ['ATER_4_Spatial_Matching_Design.md','ATER_4_Vehicle_Semantics_Audit_Design.md','ATER_5_Case_Analysis_Design.md','ATER_6_Research_Integration_Framework.md']:assert (D/name).is_file()
 nb=nbformat.read(D/'ATER3_4_Review.ipynb',as_version=4);cc=[c for c in nb.cells if c.cell_type=='code'];assert all(c.execution_count is not None for c in cc)
 images=[]
 for c in cc:
  for o in c.get('outputs',[]):
   assert o.output_type!='error'
   if 'image/png' in o.get('data',{}):images.append(base64.b64decode(o['data']['image/png']))
 figs=rows(D/'figure_registry.csv');assert len(figs)==12 and len(images)==12;permitted={(D/r['figure']).read_bytes() for r in figs};assert all(i in permitted for i in images)
 assert read(D/'evidence/notebook_execution.json')['errors']==0
 # Future designs mention events, but actual loaders are restricted to explicit pinned saved aggregates/geometry.
 assert all(not any(x in r['path'].lower() for x in ['accident_events.csv','accident_event_clean','事故原始']) for r in read(D/'source_input_pins.json')['files'])
 before=protected_check()
 save(D/'independent_verification.json',{'status':'PASS','created':now(),'3_3_sealed_files_unchanged':len(seal['files']),
   'plans_distinct_villages':{k:len(s) for k,s in plans.items()},'across_plan_distinct_villages':12,'roles':11,'pair_cards':6,'case_cards':12,
   'case_role_application_rows_verified':len(app),'matched_pair_scope_rows_verified':len(scopes),'saved_geometry_subset_rows':len(selgeo),
   'Q6_original_pairs_unchanged':8,'C1_vs_C2_C3_and_source_levels_checked':True,'PlanB_strict200m_primary_scopes_checked':True,
   'EI022_EI064D_and_unadjusted_NA_preserved':True,'actual_sources_and_no_effective_N_checked':True,'all_case_status':'PROPOSED_PENDING_STUDENT_ACCEPTANCE',
   'raw_micro_Outcome_loaded':False,'new_GIS_accident_matching_or_vehicle_classification':False,'new_models_tests_weights':False,
   'Notebook_clean_review':True,'saved_code_cells':len(cc),'embedded_final_figures':len(images),'protected_files_unchanged':len(before['files']),
   'Git_metadata_unchanged':len(before['Git_metadata']),'Git_write':False,'progress':87,'P21':'STOP','technical_not_human_acceptance':True})
 checkpoint('CP11',['independent_verification.json','figure_registry.csv','ATER3_4_Review.ipynb'],'3.4 independent roles/scopes/geometry/cards/Review PASS','Final report/archival proposal/manifest then STOP')
 print('3.4 independent verification PASS',len(app),'role-scoped observations')
if __name__=='__main__':main()
