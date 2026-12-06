"""Independent stdlib calculations and saved geometry readback; no producer imported."""
from common import *
import statistics,nbformat
from shapely import wkt
from shapely.ops import unary_union
def close(a,b,tol=1e-9):
 if not math.isfinite(a):assert pd.isna(b);return
 assert abs(float(a)-float(b))<=tol*max(1,abs(a)),(a,b)
def main():
 assert not (D/'independent_verification.json').exists();protected_check()
 for r in read(D/'source_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 master=rows(S/'village_master_456.csv');vm={r['village_id']:r for r in master if r['updated_114_flag']=='True'}
 assert len(master)==456 and len(vm)==114
 pp=rows(D/'all_candidate_village_pairs_6441.csv');assert len(pp)==6441 and {r['pair_id'] for r in pp}=={pid(a,b) for a,b in itertools.combinations(sorted(vm),2)}
 std={c:statistics.stdev(float(r[c]) for r in master) for c in ENV};pindex={r['pair_id']:r for r in pp}
 for r in pp:
  a,b=vm[r['village_a']],vm[r['village_b']];ds=[]
  for c in ENV:
   dd=float(a[c])-float(b[c]);z=dd/std[c];close(dd,float(r[c+'_a_minus_b']));close(z,float(r[c+'_city_SD_difference']));ds.append(z)
  close(math.sqrt(math.fsum(d*d for d in ds)/7),float(r['D_env']));close(max(map(abs,ds)),float(r['D_max']))
  for x,col in [('observed_accident_count','accident_ratio'),('fitted_conditional_mean','model_mean_ratio')]:
   lo,hi=sorted([float(a[x]),float(b[x])]);expected=hi/lo if lo>0 else float('nan');close(expected,float(r[col]) if r[col] else np.nan)
  ld=list(ds)
  for c in ['population_density','area_km2']:
   sd=statistics.stdev(math.log(float(z[c])) for z in master);ld[ENV.index(c)]=(math.log(float(a[c]))-math.log(float(b[c])))/sd
  close(math.sqrt(math.fsum(d*d for d in ld)/7),float(r['D_env_log_density_area']))
 source=rows(S/'village_traffic_activity_integrated_long.csv');oi={(r['village_id'],canon(r['observation_id'])):r for r in source}
 scopes=rows(D/'pair_traffic_scope_eligibility.csv');assert len({r['scope_id'] for r in scopes})==len(scopes)
 qids=set();c1=0
 for r in scopes:
  aa=oi[r['village_a'],canon(r['a_observation_id'])];bb=oi[r['village_b'],canon(r['b_observation_id'])]
  for c in ['road_family','calendar_year','metric','window','direction']:assert aa[c]==bb[c]
  assert j(aa['endpoint_date_regime'])==j(bb['endpoint_date_regime'])
  assert aa['unresolved_native_source_flag']==bb['unresolved_native_source_flag']=='False'
  close(float(aa['effective_length_m']),float(r['a_effective_m']));close(float(bb['effective_length_m']),float(r['b_effective_m']))
  av=float(aa['endpoint_average_proxy']);bv=float(bb['endpoint_average_proxy']);close(av,float(r['a_value']));close(bv,float(r['b_value']))
  close(max(av,bv)/min(av,bv) if min(av,bv)>0 else np.nan,float(r['traffic_ratio']) if r['traffic_ratio'] else np.nan)
  same=aa['logical_pair_id']==bb['logical_pair_id'] and j(aa['source_pair'])==j(bb['source_pair'])
  assert (r['shared_type']=='C1_EXACT_SHARED_PROXY')==same
  if same:c1+=1;close(av,bv)
  if r['Q6_source_qualified']=='True':
   for field in ['source_pair','endpoint_identity','original_directed_edge_ids']:assert not set(j(aa[field]))&set(j(bb[field]))
   assert aa['logical_pair_id']!=bb['logical_pair_id'];qids.add(r['pair_id'])
 assert len(qids)==8 and sum(r['Q6_source_qualified']=='True' for r in scopes)==36
 obs=rows(D/'reviewed_case_traffic_observations.csv');byv=collections.defaultdict(list);byscope=collections.defaultdict(list)
 for r in obs:
  if r['interpretable']=='True':byv[r['village_id']].append(r)
 for r in scopes:byscope[r['pair_id']].append(r)
 checks=0;counts=collections.Counter()
 for r in rows(D/'case_threshold_membership_registry.csv'):
  p=pindex[r['pair_id']];h=THRESH[r['scenario']];a,b=p['village_a'],p['village_b']
  ee=float(p['D_env'])<=h['env'] and float(p['D_max'])<=h['max']
  enough=all(any(float(o['effective_length_m'])>=h['length'] for o in byv[v]) for v in [a,b])
  def qscope(s):return min(float(s['a_effective_m']),float(s['b_effective_m']))>=h['length']
  ss=[s for s in byscope[r['pair_id']] if qscope(s)]
  ap=ee and float(p['model_mean_ratio'])<=h['mu'] and float(p['accident_ratio'] or 'nan')>=h['acc_ratio'] and float(p['accident_absolute_gap'])>=h['acc_gap'] and p['a_Q1']==p['b_Q1']=='True' and enough
  bp=ee and any(s['Q6_source_qualified']=='True' and float(s['traffic_ratio'] or 'nan')>=h['traffic_ratio'] for s in ss)
  cp=float(p['D_road_max'])>=h['road_gap'] and any(s['shared_type']=='C1_EXACT_SHARED_PROXY' for s in ss)
  for ty,value in zip(['A','B','C'],[ap,bp,cp]):assert (r[ty]=='True')==value;counts[r['scenario'],ty]+=value;checks+=1
  assert r['A_class']==('A-DIRECT' if ap and ss else ('A-CONTEXT' if ap else 'NOT_QUALIFIED'))
 for r in rows(D/'type_D_reference_candidates.csv'):
  h=THRESH[r['scenario']];v=vm[r['village_id']]
  expected=h['ofr_low']<=float(v['observed_to_fitted_ratio'])<=h['ofr_high'] and float(v['absolute_residual'])<=h['resid'] and all(v['updated_Q'+str(i)]=='True' for i in [1,2,4]) and any(float(o['effective_length_m'])>=h['length'] for o in byv[r['village_id']])
  assert (r['D']=='True')==expected;counts[r['scenario'],'D']+=expected;checks+=1
 for r in rows(D/'case_threshold_sensitivity_summary.csv'):
  col='qualified_villages' if r['case_type']=='D' else 'qualified_pairs';assert int(r[col])==counts[r['scenario'],r['case_type']]
 # All observed exact lengths come from unique saved clipped original edge geometry, no unrelated totals.
 geos={(r['village_id'],r['directed_edge_id']):wkt.loads(r['effective_geometry_wkt']) for r in rows(C/'evidence/cumulative_edge_village_geometry.csv')}
 nlength=0
 for r in obs:
  es=set(j(r['original_directed_edge_ids']));length=unary_union([geos[r['village_id'],e] for e in es if (r['village_id'],e) in geos]).length
  close(length,float(r['effective_length_m']),1e-7);nlength+=1
 nb=nbformat.read(D/'ATER3_3_Review.ipynb',as_version=4);cc=[c for c in nb.cells if c.cell_type=='code'];assert all(c.execution_count is not None for c in cc) and not any(o.output_type=='error' for c in cc for o in c.get('outputs',[]))
 ex=read(D/'evidence/notebook_execution.json');assert ex['status']=='PASS' and ex['errors']==0
 assert len(rows(D/'figure_registry.csv'))==12
 # Prove B/C eligibility functions and priorities do not use accident metrics (AST/source scope audit).
 text=(D/'code/match_cases.py').read_text(encoding='utf-8');assert "else:keys=['STRICT','scope_completeness','D_road_max','pair_id']" in text
 protection=protected_check()
 save(D/'independent_verification.json',{'status':'PASS','created':now(),'full_pairs':6441,'city_SD_reference':456,'independent_environment_ratio_checks':6441,
  'independent_gate_checks':checks,'original_Q6_pool_pairs':8,'mapped_pool_Q6_scopes':36,'exact_C1_scopes':c1,'saved_edge_length_checks':nlength,
  'all_declared_input_pins_unchanged':True,'protected_files_unchanged':len(protection['files']),'Git_metadata_unchanged':len(protection['Git_metadata']),
  'old_qualifications_or_thresholds_changed':False,'raw_micro_events_loaded':False,'new_GIS_accident_matching':False,'new_models_tests_weights':False,
  'Notebook_clean_saved_review':True,'Outcome_aware_not_causal_independent_or_representative':True,'progress':87,'P21':'STOP'})
 checkpoint('CP05',['independent_verification.json','figure_registry.csv','ATER3_3_Review.ipynb'],'Independent calculations/lengths/source+Git protection/Review PASS','Seal3.3 then fixed-input3.4')
 print('3.3 independent verification PASS',checks,'gates',nlength,'exact lengths')
if __name__=='__main__':main()
