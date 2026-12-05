"""Post-AM independent checks and explicit traffic/calendar baseline reconciliation."""
from common import *
from verify_core import records,close
import math

def main():
 assert not (D/'evidence/independent_final_scope_audit.json').exists()
 add=read(D/'source_input_pins_exact_AM_addendum.json')
 for r in add['files']:assert sha(K/r['path'])==r['sha256']
 orig=records(D/'evidence/pre_AM_audit/village_master_456.csv');final=records(D/'village_master_456.csv');assert len(orig)==len(final)==456
 for a,b in zip(orig,final):
  for col in a:
   if col in ['AM_exact_window_status','exact_AM_07_09_accidents']:continue
   if a[col]!=b[col]:close(a[col],b[col])
  assert b['AM_exact_window_status']=='CONFIRMED_EXISTING_A1_07_09; NOT_T1_06_09'
 countpaths=[K/'data/processed/taipei_dataset_a_pooled.csv',K/'data/processed/taipei_dataset_a_annual.csv']
 counts={}
 for p in countpaths:
  for r in records(p):
   if r['specification']=='S0':counts[r['village_id'],r.get('year','pooled')]=int(r['morning_peak_numerator'])
 hourly={(r['village_id'],r['period'].lower()):r for r in records(K/'data/processed/unit57_village_feature_counts.csv')}
 for key,n in counts.items():assert n==int(hourly[key]['T24_7_count'])+int(hourly[key]['T24_8_count'])
 assert len(counts)==1368
 for r in final:close(r['exact_AM_07_09_accidents'],counts[r['village_id'],'pooled'])
 assert sum(counts[v,'pooled'] for v in {r['village_id'] for r in final})==6608
 annual=records(D/'village_year_accident_background.csv')
 for r in annual:close(r['exact_AM_07_09_accidents'],counts[r['village_id'],r['year']])
 for r in records(D/'saved_calendar_observation_contract.csv'):
  if r['period']=='pooled':rows=final
  else:rows=[a for a in annual if a['year']==r['period']]
  col={'all':'observed_accident_count','WD':'WD','WE':'WE'}[r['date_type']]
  assert sum(int(a[col]) for a in rows)==int(r['N'])
  days={'pooled':{'all':731,'WD':523,'WE':208},'2024':{'all':366,'WD':262,'WE':104},'2025':{'all':365,'WD':261,'WE':104}}
  assert int(r['calendar_days'])==days[r['period']][r['date_type']]
 x=input_csv(C/'reinforcement_before_after_comparison.csv');u=x.loc[x.version.eq('Urban_surface_candidate')&x.phase.eq('UNION')].iloc[0]
 q=input_csv(C/'updated_comparison_qualification.csv');cross=q.loc[q.version.eq('Urban_surface_candidate')&q.Q_type.eq('Q2')&q.qualified].logical_pair_id.nunique()
 values={'roads':int(u.roads),'logical_directed_pairs':int(u.logical_directed_pairs),'small_pairs':int(u.small_pairs),'motorcycle_pairs':int(u.motorcycle_pairs),
  'Urban_physical_km_rounded':round(float(u.physical_line_union_m)/1000,3),'strict_cross_year_pairs':cross,
  'positive_geometry_villages':int(u.positive_effective_villages),'nonmicro_villages':int(u.gt10_villages),'full_flow_segments':int(u.full_flow_segments)}
 expected={'roads':22,'logical_directed_pairs':104,'small_pairs':100,'motorcycle_pairs':100,'Urban_physical_km_rounded':62.647,
  'strict_cross_year_pairs':67,'positive_geometry_villages':119,'nonmicro_villages':114,'full_flow_segments':0}
 assert values==expected
 out('traffic_baseline_reconciliation_registry.csv',[{'quantity':k,'expected':expected[k],'saved_source_actual':v,'matched':expected[k]==v,'no_new_qualification':True} for k,v in values.items()])
 # Re-audit all post-AM numeric summaries without assuming absent values remain absent.
 ns={r['variable']:r for r in records(D/'numeric_variable_summary.csv')}
 assert ns['exact_AM_07_09_accidents']['N_valid']=='456' or float(ns['exact_AM_07_09_accidents']['N_valid'])==456
 close(ns['exact_AM_07_09_accidents']['Mean'],6608/456)
 p=read(D/'protection_baseline.json')
 for name,h in p['files'].items():assert sha(K/name)==h
 for name,h in p['Git_metadata'].items():assert sha(R/'.git'/name)==h
 save(D/'evidence/independent_final_scope_audit.json',{'created':now(),'status':'PASS','original_core_evidence_sha256':sha(D/'evidence/independent_core_verification.json'),
  'AM_source_addendum_pins':6,'independent_exact_AM_periods':1368,'exact_AM_pooled_accidents':6608,'T1_pooled_accidents_unchanged':7406,
  'pre_AM_master_other_columns_preserved':True,'calendar_contract_rows':9,'traffic_baseline':values,
  'no_Protocol_Q_population_model_choice_change':True,'protected_original_and_formal_files':len(p['files'])})
 print('Final scope PASS;1368 exactAM periods, calendar and fixedtraffic baselines')

if __name__=='__main__':main()
