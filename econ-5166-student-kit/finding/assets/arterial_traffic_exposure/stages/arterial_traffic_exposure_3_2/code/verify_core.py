"""Independent standard-library arithmetic and source readback; no model fitting."""
from common import D,K,R,C,E,V,F,J,M,HEAD,MODEL,read,save,sha,git,now
import csv,json,math,statistics,collections
import numpy as np

def records(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def number(s):return float(s) if s not in ['',None] else None
def close(a,b,tol=1e-9):
 if a in ['',None] or b in ['',None]:assert a in ['',None] and b in ['',None],(a,b)
 else:assert math.isclose(float(a),float(b),rel_tol=1e-10,abs_tol=tol),(a,b)
def quant(x,p):
 x=sorted(x);n=(len(x)-1)*p;i=math.floor(n);j=math.ceil(n)
 return x[i]+(x[j]-x[i])*(n-i)

def main():
 assert not (D/'evidence/independent_core_verification.json').exists()
 base=read(D/'protection_baseline.json');pins=read(D/'source_input_pins.json')
 for r in pins['files']:assert sha(K/r['path'])==r['sha256'] and (K/r['path']).stat().st_size==r['bytes']
 for p,h in base['files'].items():assert sha(K/p)==h,('Protected formal/control changed',p)
 for p,h in base['Git_metadata'].items():assert sha(R/'.git'/p)==h,('Git metadata changed',p)
 sealed=0
 for root in [C,V,E]:
  for f in read(root/'output_manifest.json')['files']:
   assert sha(root/f['relative_path'])==f['sha256'] and (root/f['relative_path']).stat().st_size==f['bytes'];sealed+=1
 master=records(D/'village_master_456.csv');mm={r['village_id']:r for r in master};assert len(mm)==len(master)==456
 source=records(J/'chapter7_temporal_joint_pooled.csv');ss={r['village_id']:r for r in source};assert set(mm)==set(ss)
 traffic={r['village_id']:r for r in records(C/'updated_village_eligibility_456.csv')};assert set(mm)==set(traffic)
 for vid,r in mm.items():
  a=ss[vid];t=traffic[vid]
  for col in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','intersection_count','nonintersection_count','location_unknown_count','T1','T2','T3','T4','T5','WD','WE']:close(r[col],a[col])
  for field,origin in [('RD','osm_road_density'),('MR','osm_major_road_ratio'),('JF','junction_frequency'),('area_km2','fixed_area_km2'),('ordinary_junction_nodes','J_VB1'),('uncertain_junction_nodes','U_VB1')]:close(r[field],a[origin])
  for field,origin in [('original_104_flag','original_104'),('new_10_flag','new_eligible'),('updated_114_flag','updated_union'),('original_base6_positive_flag','original_Base6_positive')]:assert r[field]==t[origin]
  for q in range(1,8):assert r['updated_Q'+str(q)]==t['Q'+str(q)] and r['original_Q'+str(q)]==t['original_Q'+str(q)]
  for c in ['updated_effective_m','updated_inclusive_m','updated_shared_boundary_m']:close(r[c],t[c])
  assert r['updated_road_families']==t['updated_road_families']
  close(sum(float(r[x]) for x in ['T1','T2','T3','T4','T5']),r['observed_accident_count'])
  close(float(r['intersection_count'])+float(r['nonintersection_count'])+float(r['location_unknown_count']),r['observed_accident_count'])
  close(float(r['WD'])+float(r['WE']),r['observed_accident_count'])
  close(r['injuries_per_valid_accident'],float(r['injuries_observed_sum'])/float(r['injuries_valid_accident_count']))
  close(r['annual_mean_accidents_per_km2'],float(r['observed_accident_count'])/2/float(r['area_km2']))
  assert r['exact_AM_07_09_accidents']==r['actual_monitored_length_m']==r['annual_exposure']==''
 groups={'ALL_456':set(mm),'ORIGINAL_104':{v for v,r in mm.items() if r['original_104_flag']=='True'},
  'NEW_10':{v for v,r in mm.items() if r['new_10_flag']=='True'},'UPDATED_114':{v for v,r in mm.items() if r['updated_114_flag']=='True'}}
 groups['NON_CANDIDATE_342']=set(mm)-groups['UPDATED_114']
 assert [len(groups[x]) for x in groups]==[456,104,10,114,342] and groups['ORIGINAL_104'].isdisjoint(groups['NEW_10'])
 assert groups['ORIGINAL_104']|groups['NEW_10']==groups['UPDATED_114']
 assert sum(r['original_base6_positive_flag']=='True' for r in master)==218
 assert sum(r['positive_geometry_flag']=='True' for r in master)==119 and sum(r['micro_geometry_warning_flag']=='True' for r in master)==5
 assert [sum(mm[v]['updated_Q'+str(q)]=='True' for v in groups['UPDATED_114']) for q in range(1,8)]==[114,82,114,112,111,11,32]
 assert sum(float(r['observed_accident_count']) for r in master)==44212 and sum(float(r['injuries_observed_sum']) for r in master)==58663
 assert sum(float(r['injuries_valid_accident_count']) for r in master)==44211
 assert [sum(float(r[x]) for r in master) for x in ['T1','T2','T3','T4','T5']]==[7406,20455,6659,5578,4114]
 assert sum(float(r['location_unknown_count']) for r in master)==15
 annual=records(D/'village_year_accident_background.csv');origin_annual=records(J/'chapter7_temporal_joint_annual.csv')
 assert len(annual)==912 and len({(r['village_id'],r['year']) for r in annual})==912
 for original,r in zip(origin_annual,annual):
  assert original['village_id']==r['village_id'] and original['year']==r['year']
  for col in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','T1','T2','T3','T4','T5','WD','WE']:close(original[col],r[col])
 for vid in mm:
  ar=[r for r in annual if r['village_id']==vid]
  for col in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count']:close(sum(float(r[col]) for r in ar),mm[vid][col])
 tl=records(D/'village_time_location_accident_background.csv');assert len(tl)==912*15
 assert sum(float(r['accident_count']) for r in tl)==44212 and sum(float(r['accident_count']) for r in tl if r['TL10_applicable']=='True')==44197
 veh=records(D/'village_vehicle_accident_background.csv');assert len(veh)==456
 assert all(r[c]=='' for r in veh for c in ['first_party_small_car_accidents','first_party_ordinary_motorcycle_accidents','any_small_car_involved_accidents','any_ordinary_motorcycle_involved_accidents','small_and_motorcycle_joint_accidents'])
 # Independent scalar prediction replay and all formula checks, no optimizer/inference invoked.
 meta=read(M.with_suffix('.json'));arr=np.load(M.with_suffix('.npz'),allow_pickle=False)
 assert sha(M.with_suffix('.npz'))==meta['array_SHA'] and meta['model_id']==MODEL and meta['free_area'] is True and meta['offset']=='none'
 predicted={};max_replay=0
 for i,vid in enumerate(arr['sample_ids'].astype(str)):
  r=ss[vid];row=[]
  for col,scale in zip(meta['X_columns'],meta['X_scales']):
   v=1 if col=='Intercept' else math.log(float(r['fixed_area_km2'])) if col=='log_fixed_area' else float(r['population_district_code']==col[9:]) if col.startswith('district_') else float(r[col])
   row.append(v/scale)
  for x,y in zip(row,arr['X'][i]):close(x,y,1e-12)
  mu=float(arr['prediction'][i]);independent=math.exp(math.fsum(x*float(b) for x,b in zip(row,arr['theta']))+float(arr['offset'][i]));close(mu,independent,1e-8)
  max_replay=max(max_replay,abs(mu-independent));predicted[vid]=mu
  out=mm[vid];y=float(out['observed_accident_count']);close(out['fitted_conditional_mean'],mu)
  close(out['raw_residual'],y-mu);close(out['absolute_residual'],abs(y-mu));close(out['observed_to_fitted_ratio'],y/mu);close(out['relative_difference'],(y-mu)/mu)
 cases=records(D/'original_case_reconciliation.csv');assert len(cases)==4 and all(r['updated_114_flag']=='False' for r in cases)
 assert sorted(float(r['observed']) for r in cases)==[6,19,29,112]
 for r in cases:close(r['fitted_mean'],predicted[r['village_id']],1e-9)
 # Full fixed-group summaries and differences using sorted interpolation/statistics instead of pandas.
 summary_rows=records(D/'candidate_population_comparison.csv')
 for r in summary_rows:
  vals=[number(mm[v][r['variable']]) for v in groups[r['group']]];x=[v for v in vals if v is not None]
  assert int(r['N_valid'])==len(x) and int(r['N_missing'])==len(vals)-len(x)
  if x:
   for field,value in [('Mean',statistics.mean(x)),('Median',statistics.median(x)),('SD',statistics.stdev(x)),('Min',min(x)),('Max',max(x)),
    ('P10',quant(x,.1)),('P25',quant(x,.25)),('P75',quant(x,.75)),('P90',quant(x,.9))]:close(r[field],value)
  complement=set(mm)-groups[r['group']]
  if complement:
   other=[number(mm[v][r['variable']]) for v in complement];other=[v for v in other if v is not None]
   sd=math.sqrt((statistics.variance(x)+statistics.variance(other))/2)
   close(r['SMD_vs_named_complement'],(statistics.mean(x)-statistics.mean(other))/sd if sd>0 else None)
  else:assert r['SMD_vs_named_complement']==''
 bins=records(D/'common_quantile_cutpoints.csv');assignment={r['village_id']:r for r in records(D/'village_common_quantile_assignments.csv')}
 historic={r['feature']:json.loads(r['cutpoints']) for r in records(E/'village_environment_quantile_coverage.csv') if r['row_kind']=='QUINTILE'}
 bin_checks=0
 for r in bins:
  col=r['variable'];values=[float(mm[v][col]) for v in mm if mm[v][col]!=''];cuts=[float(r[p]) for p in ['P20','P40','P60','P80']]
  expected=historic.get(col,[quant(values,p) for p in [.2,.4,.6,.8]])
  for a,b in zip(cuts,expected):close(a,b)
  for vid,row in mm.items():
   x=number(row[col]);expect=next((i+1 for i,c in enumerate(cuts) if x<=c),5) if x is not None else None
   close(assignment[vid][col+'_common_bin'],expect);bin_checks+=1
 for r in records(D/'common_quantile_coverage.csv'):
  col=r['variable']
  chosen={v for v in mm if (number(assignment[v][col+'_common_bin'])==float(r['bin']) if r['row_kind']=='QUINTILE' else mm[v][col]=='' if r['row_kind']=='MISSING' else number(mm[v][col])==0)}
  assert len(chosen)==int(r['all456_n'])
  for group,vids in groups.items():assert len(chosen&vids)==int(r[group+'_n'])
  if r['row_kind']=='QUINTILE':
   for q in [2,4,5,6]:
    assert sum(mm[v]['updated_Q'+str(q)]=='True' for v in chosen&groups['UPDATED_114'])==int(float(r[f'updated114_Q{q}_n']))
   if not chosen:assert r['updated_candidate_rate_in_bin']==''
 for r in records(D/'accident_burden_group_comparison.csv'):
  a=[mm[v] for v in groups[r['group']]];y=sum(float(v['observed_accident_count']) for v in a);ar=sum(float(v['area_km2']) for v in a)
  close(r['accidents_sum'],y);close(r['annual_accidents_per_km2_ratio_of_sums'],y/2/ar)
  close(r['annual_accidents_per_km2_equal_village_mean'],statistics.mean(float(v['annual_mean_accidents_per_km2']) for v in a))
  close(r['injuries_per_valid_accident_ratio_of_sums'],sum(float(v['injuries_observed_sum']) for v in a)/sum(float(v['injuries_valid_accident_count']) for v in a))
 # Every native input column is preserved; no accident value is multiplied through this many-row table.
 native=records(C/'updated_village_segment_activity_long.csv');integrated=records(D/'village_traffic_activity_integrated_long.csv');assert len(native)==len(integrated)==2808
 for a,b in zip(native,integrated):
  assert a['village_id']==b['village_id'] and a['observation_id']==b['observation_id']
  for col in a:
   if a[col]!=b[col]:
    try:close(a[col],b[col])
    except (ValueError,TypeError):raise AssertionError(('Native source value changed',col))
  assert b['village_accident_results_joined_to_this_table']=='False'
 sourceq=records(C/'updated_q6_comparable_peer_registry.csv');q=records(D/'q6_scope_level_background_registry.csv');assert len(sourceq)==len(q)==40
 for a,b in zip(sourceq,q):
  assert all(a[k]==b[k] for k in a)
  for side in ['a','b']:
   close(b[side+'_observed_accident_count'],mm[b['village_'+side]]['observed_accident_count'])
   close(b[side+'_fitted_conditional_mean'],predicted[b['village_'+side]])
 pairs=records(D/'q6_village_pair_background_comparison.csv');assert len(pairs)==8 and len({x for r in pairs for x in [r['village_a'],r['village_b']]})==11
 assert len(records(D/'q6_existing_versioned_lineage.csv'))==88
 deps=records(D/'shared_corridor_background_registry.csv');assert len(deps)==6441 and len({(r['village_a'],r['village_b']) for r in deps})==6441
 original_dep={(r['village_a'],r['village_b']):r for r in records(C/'updated_shared_source_dependency.csv')}
 for r in deps:
  a=original_dep[r['village_a'],r['village_b']]
  for k in a:assert a[k]==r[k]
  assert r['accident_background_repeated_reference_not_segment_Outcome']=='True' and r['A_or_Q6_statistically_independent']=='False'
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main'
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only')
 result={'created':now(),'status':'PASS','fixed_master_rows':456,'annual_rows':912,'time_location_background_rows':len(tl),
  'observed_accidents':44212,'injury_person_instances':58663,'valid_injury_denominator':44211,'unknown_location_events':15,
  'original104_new10_updated114':True,'original_Base6_and_Q_flags_unchanged':True,'native_source_rows_preserved':len(native),
  'scalar_prediction_replays':456,'maximum_saved_prediction_replay_difference':max_replay,'new_model_fits':0,
  'independent_standard_library_summary_rows':len(summary_rows),'independent_bin_assignments':bin_checks,
  'Q6_original_scopes':40,'Q6_pool_pairs':8,'Q6_versioned_lineage':88,'shared_pool_pair_backgrounds':len(deps),
  'source_pins_unchanged':len(pins['files']),'original_sealed_members_unchanged':sealed,'protected_formal_and_control_files':len(base['files']),
  'no_event_level_data_or_accident_road_matching':True,'no_significance_or_case_threshold':True,
  'Git_metadata_unchanged':len(base['Git_metadata']),'progress':87,'P21':'STOP',
  'limits':'Finite source identity/arithmetic and saved-scope checks, not ground truth, representativeness, independence, accident exposure or causal inference'}
 save(D/'evidence/independent_core_verification.json',result);print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
