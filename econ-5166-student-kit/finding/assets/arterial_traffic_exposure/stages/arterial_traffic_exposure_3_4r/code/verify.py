"""Independent sealed-source/role/identity validation; no original producer, model or event execution."""
from common import *
from decimal import Decimal
import nbformat,base64
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3';V=K/'data/temp/arterial_traffic_exposure_3_4'
def yes(x):return x is True or x=='True'
def main():
 assert not (D/'independent_verification.json').exists();protected_check();checks={}
 for r in read(D/'source_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 checks['source_pins']=len(read(D/'source_input_pins.json')['files'])
 assert read(Q/'independent_verification.json')['status']=='PASS'
 for r in read(Q/'output_manifest.json')['files']:assert sha(Q/r['relative_path'])==r['sha256']
 assert read(D/'ATER_3_4R_Case_Design_Protocol.json')['input_manifest_sha256']==sha(Q/'output_manifest.json')
 checks['sealed3_3R_before3_4R']=True
 master={r['village_id']:r for r in rows(P/'village_case_input_114.csv')};assert len(master)==114
 original={(r['village_id'],r['observation_id']):r for r in rows(P/'reviewed_case_traffic_observations.csv')}
 sc={r['scope_id']:r for r in rows(Q/'scope_pair_date_compatibility_registry.csv')};app=rows(D/'revised_case_role_scope_application.csv');ps=rows(D/'applied_pair_scope_registry.csv');roles=rows(D/'revised_case_role_registry.csv');om={(r['scenario'],r['pair_id']):r for r in rows(P/'case_threshold_membership_registry.csv')};dm={(r['scenario'],r['village_id']):r for r in rows(P/'type_D_reference_candidates.csv')}
 b={(r['case_scenario'],r['date_scenario'],r['pair_id']):set(j(r['scope_ids'])) for r in rows(Q/'type_B_temporal_case_registry.csv')}
 rg={r['role_id']:r for r in roles};seen=set()
 for r in app:
  assert r['village_id'] in master and r['status']=='PROPOSED_PENDING_STUDENT_ACCEPTANCE';o=original[r['village_id'],r['observation_id']];role=rg[r['role_id']];h=THRESH[role['case_scenario']]
  key=(r['role_id'],r['village_id'],r['observation_id']);assert key not in seen;seen.add(key)
  for f in ['upstream_count','downstream_count','endpoint_average_proxy','effective_length_m','inclusive_length_m','shared_boundary_length_m']:
   assert Decimal(r[f])==Decimal(o[f]),(key,f)
  for f in ['source_pair','original_directed_edge_ids','endpoint_identity','upstream_date','downstream_date','endpoint_date_regime']:
   assert canon(r[f])==canon(o[f])
  for f in ['upstream_source_SHA','downstream_source_SHA','unadjusted_count_status','unadjusted_count_proxy','native_unresolved_source_caveat']:assert r[f]==o[f]
  assert float(r['effective_length_m'])>=h['length'] and yes(o['interpretable'])
 for role in roles:
  ty=role['case_type'];level=role['case_scenario'];unit=role['unit_id'];dt=role['date_scenario'];use=[r for r in app if r['role_id']==role['role_id']];assert use
  if ty in ['A','C1']:assert yes(om[level,unit]['A' if ty=='A' else 'C']) and dt=='E0'
  elif ty=='B':assert (level,dt,unit) in b and dt=='W14' and level=='MAIN'
  elif ty=='D':assert yes(dm[level,unit]['D'])
  actual=[r for r in ps if r['role_id']==role['role_id']]
  if ty!='D':
   assert actual
   for sr in actual:
    o=sc[sr['scope_id']];assert o['pair_id']==unit and yes(o['semantic_qualified']);assert float(o['minimum_effective_m'])>=THRESH[level]['length']
    for f in o:assert sr[f]==o[f],(role['role_id'],f)
    if ty=='B':assert sr['scope_id'] in b[level,dt,unit] and yes(o['Q6_'+dt]) and not yes(o['C1_exact_shared']) and not yes(o['C2_partial_shared'])
    else:assert yes(o.E0 if hasattr(o,'E0') else o['E0'])
    if ty=='C1':assert yes(o['C1_exact_shared'])
   assert {(r['village_id'],r['observation_id']) for r in use}=={(r['village_'+pre],r[pre+'_observation_id']) for r in actual for pre in ['a','b']}
 checks['role_applications']=len(app);checks['pair_role_scopes']=len(ps);checks['role_case_date_length_gates']=len(roles)
 comp={r['plan']:r for r in rows(D/'original_and_revised_plan_comparison.csv')};baseline=rows(D/'comparison_baseline_scope_application.csv');allapp=app+baseline
 for plan,rr in comp.items():
  u={(r['village_id'],r['observation_id']):r for r in allapp if r['plan']==plan};values=list(u.values());vids={r['village_id'] for r in values}
  assert len(vids)==int(rr['distinct_villages']) and len(u)==int(rr['unique_village_observation_rows'])
  sets={'logical_pairs':{r['logical_pair_id'] for r in values},'original_directed_edges':{e for r in values for e in j(r['original_directed_edge_ids'])},'native_source_IDs':{e for r in values for e in j(r['source_pair'])},'endpoint_approaches':{e for r in values for e in j(r['endpoint_identity'])},'workbooks':{r[f] for r in values for f in ['upstream_source_SHA','downstream_source_SHA']}}
  for k,z in sets.items():assert len(z)==int(rr[k+'_count'])
 assert [int(comp[x]['distinct_villages']) for x in ['ORIGINAL_A','ORIGINAL_B','ORIGINAL_C','ORIGINAL_A_PLUS','A','B','C','D']]==[7,5,6,7,7,5,7,7]
 assert [int(comp[x]['unique_village_observation_rows']) for x in ['ORIGINAL_A','ORIGINAL_B','ORIGINAL_C']]==[72,48,56]
 assert all(int(comp[x]['exploratory_roles'])==0 for x in 'ABCD')
 checks['eight_plan_deduplicated_counts']=True
 # Independently reconstruct plan source intersections from actual applications.
 for r in rows(D/'revised_case_source_dependency_registry.csv'):
  def ev(vid):
   x=[a for a in app if a['plan']==r['plan'] and a['village_id']==vid];return {'pair':{s['logical_pair_id'] for s in x},'source':{e for s in x for e in j(s['source_pair'])},'edge':{e for s in x for e in j(s['original_directed_edge_ids'])},'endpoint':{e for s in x for e in j(s['endpoint_identity'])},'workbook':{s[f] for s in x for f in ['upstream_source_SHA','downstream_source_SHA']},'road':{s['road_family'] for s in x}}
  a,c=ev(r['village_a']),ev(r['village_b'])
  for k in a:assert set(j(r['shared_'+k]))==a[k]&c[k]
  assert not yes(r['statistical_independence'])
 # Each geometry is an exact saved original row, unique village×edge. No new routing/overlay.
 og={(r['village_id'],r['directed_edge_id']):r for r in rows(C/'evidence/cumulative_edge_village_geometry.csv')};geo=rows(D/'revised_case_segment_geometry_registry.csv');gkeys=set()
 for r in geo:
  k=(r['village_id'],r['directed_edge_id']);assert k not in gkeys;gkeys.add(k)
  for f,value in r.items():assert value==og[k][f]
 checks['exact_original_geometry_rows']=len(geo)
 # Alternatives remain qualified and are never scored using accidents for B/C.
 alt=rows(D/'selected_vs_alternative_candidate_registry.csv')
 for r in alt:
  assert not yes(r.get('B_C_outcomes_used_for_rank'))
  if not r['alternative_unit_id']:continue
  if r['case_type']=='B':assert (r['case_scenario'],r['date_scenario'],r['alternative_unit_id']) in b
  elif r['case_type'] in ['A','C1']:assert yes(om[r['case_scenario'],r['alternative_unit_id']]['A' if r['case_type']=='A' else 'C'])
  else:assert yes(dm[r['case_scenario'],r['alternative_unit_id']]['D'])
 checks['qualified_alternative_review_rows']=len(alt)
 for role in roles:
  z=[r for r in alt if r['role_id']==role['role_id'] and yes(r.get('among_three_closest'))]
  q=next(r for r in rows(D/'case_role_qualification_evidence.csv') if r['role_id']==role['role_id']);assert len(z)>=min(3,int(q['same_threshold_alternatives_available']))
 assert len(list((D/'case_cards').glob('*.md')))==11 and len(list((D/'pair_cards').glob('*.md')))==5
 for vid in set(r['village_id'] for r in app):
  text=(D/'case_cards'/f'{vid}.md').read_text(encoding='utf-8');assert 'PROPOSED_PENDING_STUDENT_ACCEPTANCE' in text and master[vid]['village_name'] in text and 'unadjusted_count_proxy' in text
 for unit in set(r['unit_id'] for r in roles if r['case_type']!='D'):assert (D/'pair_cards'/f'{unit.replace("|","_")}.md').exists()
 checks['case_cards']=11;checks['pair_cards']=5
 nb=nbformat.read(D/'ATER3_4R_Review.ipynb',as_version=4);cells=[c for c in nb.cells if c.cell_type=='code'];assert all(c.execution_count for c in cells)
 pngs={sha(D/r['figure']) for r in rows(D/'figure_registry.csv')};emb=[]
 for c in cells:
  for o in c.get('outputs',[]):
   assert o.output_type!='error'
   if 'image/png' in o.get('data',{}):emb.append(hashlib.sha256(base64.b64decode(o.data['image/png'])).hexdigest())
 assert len(emb)==12 and set(emb)==pngs
 checks['clean_review_cells']=len(cells);checks['matched_embedded_figures']=12
 for text in ['ATER_4_Revised_Spatial_Matching_Design.md','ATER_4_Revised_Vehicle_Semantics_Audit_Design.md','ATER_5_Revised_Case_Analysis_Design.md','ATER_6_Revised_Integration_Framework.md']:
  assert '未執行' in (D/text).read_text(encoding='utf-8')
 protected_check();checks['old_seals_formal_controls_Git_unchanged']=True
 save(D/'independent_verification.json',{'status':'PASS','created':now(),'checks':checks,'student_acceptance':False,'event_data_loaded_or_micro_matched':False,'new_traffic_GIS_routing_models_weights':False,'progress':87,'P21':'STOP'})
 checkpoint('CP14',['independent_verification.json','ATER_3_4R_Completion_Report.md','ATER3_4R_Review.ipynb','figure_registry.csv'],'3.4R independent technical PASS; all revised cases still proposed','Four-stage publication proposal and finalseal; no executionATER4/5/6')
 print('3.4R independent PASS',checks)
if __name__=='__main__':main()
