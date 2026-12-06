from common6R import *
import base64,hashlib,subprocess

def main():
 assert not (D6/'independent_verification.json').exists();protected();verify_pins(D6)
 sealed=0
 for root in [O4,O5,O6,D4,D5]:
  for x in read(root/'output_manifest.json')['files']:assert sha(root/x['relative_path'])==x['sha256'];sealed+=1
 for p in O6.glob('original_*.csv'):assert (D6/p.name).read_bytes()==p.read_bytes()
 orig=load(O6/'review_macro_village_background.csv');sh=load(D6/'original_shilin_case_preservation_registry.csv')
 assert len(orig)==456 and orig.village_id.is_unique and orig.observed_accident_count.sum()==44212 and orig.injuries_observed_sum.sum()==58663 and orig.injuries_valid_accident_count.sum()==44211
 assert len(sh)==4 and not sh.updated_114.any() and not sh.traffic_Q1.any()
 assert sh.loc[sh.pair.eq('B'),'evidence_qualification'].eq('MIXED_EVIDENCE').all()
 v=load(D4/'village_proximity_summary.csv');m=load(O4/'accident_spatial_match_registry.csv')
 e=load(O4/'micro_accident_event_registry.csv');audit=load(D4/'observation_main_scope_difference_audit.csv')
 for _,r in v.iterrows():
  z=m.loc[m.village_id.eq(r.village_id)&m.geometry_scope.eq(r.geometry_scope)&m.radius_m.eq(r.radius_m)]
  assert len(z)==r.N
  assert (z.selected_road_nearby|z.survey_complex_nearby).sum()==r.NEAR_SELECTED_SCOPE
 assert v.loc[v.geometry_scope.eq('MAIN')].groupby('radius_m').NEAR_SELECTED_SCOPE.sum().tolist()==[163,208,232]
 assert v.loc[v.geometry_scope.eq('MAIN')].groupby('radius_m').original_ambiguous_near.sum().tolist()==[130,198,231]
 counts=load(D6/'ambiguity_composition_summary.csv');dg=load(D4/'road_candidate_ambiguity_diagnostic.csv')
 for _,r in counts.iterrows():assert len(dg.loc[dg.geometry_scope.eq('MAIN')&dg.radius_m.eq(r.radius_m)&dg.original_class.eq('AMBIGUOUS')&dg.candidate_composition.eq(r.candidate_composition)])==r.events
 assert int(audit.loc[audit.case_role.eq('D')&audit.regime.eq('SAME_YEAR_AND_CLOCK'),'different_rows'].iloc[0])==98
 # Source-specific count / share / SCI sensitivity, preserving all competing directions.
 bs=load(D5/'case_B_observation_specific_traffic_accident_background.csv');bs=bs.loc[bs.regime.eq('OBS_YEAR_CLOCK_FIRST_PARTY')]
 for radius in [10,20,30]:
  g=bs.loc[bs.radius_m.eq(radius)&bs.metric.str.contains('MOTORCYCLE')].set_index('village_id')
  assert [g.loc[IDS[2],'N_near'],g.loc[IDS[3],'N_near']]==[5,2]
  assert g.loc[IDS[2],'SCI']<g.loc[IDS[3],'SCI'] and g.loc[IDS[2],'endpoint_average_proxy']>g.loc[IDS[3],'endpoint_average_proxy']
  assert all(abs(r.SCI-r.N_near/r.N/r.P_area)<1e-9 for _,r in bs.loc[bs.radius_m.eq(radius)].iterrows())
 cs=load(D5/'case_C1_year_and_date_sensitivity.csv')
 for radius in [10,20,30]:
  z=cs.loc[cs.radius_m.eq(radius)&cs.regime.eq('ALL_2024_2025')].set_index('village_id')
  assert z.loc[IDS[4],'N_near']<z.loc[IDS[5],'N_near'] and z.loc[IDS[4],'P_near']>z.loc[IDS[5],'P_near'] and z.loc[IDS[4],'SCI']<z.loc[IDS[5],'SCI']
 assert len(load(D6/'final_research_question_answers.csv'))==30
 cross=load(D6/'original_to_revised_finding_crosswalk.csv');ef=load(D6/'final_revised_evidence_registry.csv')
 assert len(cross)==10 and cross.original_result_preserved.all() and ef.exploratory_revision.all() and not ef.causal_claim.any()
 assert ef.formal_SE.isna().all() and ef.formal_CI.isna().all() and ef.formal_p.isna().all()
 report=(D6/'ATER_6R_Final_Integrated_Research_Report.md').read_text('utf-8')
 assert all(f'## {i}. ' in report for i in range(1,20))
 for term in ['76天','不是','PRIMARY_DISTANCE_UNRESOLVED','SCI不是交通暴露事故率','Mixed Evidence','Outcome-aware','35／45／51','98不同列','不重fit']:
  assert term in report,term
 # Original annual scalars are read only by whitelist, not reprocessed events.
 wide=O6/'macro_village_background_456.csv';needed=['accidents_2024','accidents_2025','injuries_observed_sum_2024','injuries_observed_sum_2025','injuries_valid_accident_count_2024','injuries_valid_accident_count_2025']
 annual=pd.read_csv(wide,usecols=needed)
 out=[dict(year=yr,accidents=int(annual[f'accidents_{yr}'].sum()),injuries_observed=int(annual[f'injuries_observed_sum_{yr}'].sum()),valid_injury_accidents=int(annual[f'injuries_valid_accident_count_{yr}'].sum()),calendar_days=366 if yr==2024 else 365) for yr in [2024,2025]]
 table(D6/'original_macro_annual_background.csv',out)
 nb=read(D6/'ATER6R_Review.ipynb');cc=[c for c in nb['cells'] if c['cell_type']=='code'];assert all(c.get('execution_count') is not None for c in cc)
 assert not any(o['output_type']=='error' for c in cc for o in c.get('outputs',[]))
 imgs=[hashlib.sha256(base64.b64decode(''.join(o['data']['image/png']))).hexdigest() for c in cc for o in c.get('outputs',[]) if 'image/png' in o.get('data',{})]
 figs=load(D6/'figure_registry.csv');assert set(imgs)=={sha(D6/p) for p in figs.figure} and len(imgs)==28 and not figs.exact_event_points.any()
 for c in cc:
  for o in c.get('outputs',[]):
   txt=''.join(o.get('text',[]))+''.join(o.get('data',{}).get('text/plain',[]))
   assert 'tpe-crash:' not in txt and 'point_easting_3826_m' not in txt
 # Every checkpoint retains its original expected output bytes.
 transitions=read(D6/'evidence/checkpoint_notebook_execution_transition.json')['transitions']
 for root in [D4,D5,D6]:
  for cpfile in sorted((root/'evidence').glob('RCP*.json')):
   for x in read(cpfile)['outputs']:
    if sha(root/x['path'])==x['sha256']:continue
    transition=next(t for t in transitions if t['stage']==root.name and t['checkpoint']==cpfile.stem and t['path']==x['path'])
    assert transition['unexecuted_snapshot_sha256']==x['sha256']
    assert sha(D6/transition['reconstructed_snapshot'])==x['sha256']
    assert transition['executed_notebook_sha256']==sha(root/x['path'])
 result=dict(status='PASS',created=now(),original_and_revised_sealed_members_verified=sealed,
  macro_N=456,macro_accidents=44212,injuries=58663,valid_injury_accidents=44211,original_ShIlin_cases=4,new_cases=7,events=755,
  proximity_totals=[163,208,232],original_ambiguous_with_proximity=[130,198,231],
  original_road_qualification_unchanged=True,SCI_direction_competing_patterns_preserved=True,
  evidence_crosswalk=10,explicit_answers=30,report_sections=19,final_figures=28,Review_code_cells=len(cc),embedded_PNGs=len(imgs),
  primary_distance='PRIMARY_DISTANCE_UNRESOLVED',new_models=0,new_tests=0,Git_writes=False,progress=87,P21='STOP')
 save(D6/'independent_verification.json',result)
 print(json.dumps(result))
if __name__=='__main__':main()
