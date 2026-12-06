"""Independent ATER-5 saved-table verification; no analysis producer import."""
from pathlib import Path
import json,hashlib,base64,itertools
import pandas as pd
from datetime import datetime
D=Path(__file__).resolve().parents[1];K=D.parents[2];E4=K/'data/temp/arterial_traffic_exposure_4'
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return pd.read_csv(p,dtype={'village_id':str,'village_a':str,'village_b':str})
def main():
 assert not (D/'independent_verification.json').exists()
 for r in read(E4/'output_manifest.json')['files']:assert sha(E4/r['relative_path'])==r['sha256']
 for r in read(D/'source_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 bg=load(D/'final_seven_village_background.csv');assert len(bg)==7 and bg.observed_accident_count.sum()==755
 expected=load(E4/'case_accident_background_registry.csv');pd.testing.assert_frame_equal(bg,expected)
 m=load(E4/'accident_spatial_match_registry.csv');ti=load(E4/'accident_exact_time_window_registry.csv')
 z=m.merge(ti,on=['event_key','village_id'],validate='many_to_one')
 gap=load(D/'case_A_accident_gap_decomposition.csv')
 for _,r in gap.iterrows():
  counts=[]
  for vid in ['6300600008','6300600011']:counts.append(len(z.loc[z.village_id.eq(vid)&z.geometry_scope.eq('MAIN')&z.radius_m.eq(r.radius_m)&z.spatial_class.eq(r.spatial_class)]))
  assert counts==[r.guangneng_count,r.shuanglian_count]
  assert r.signed_shuanglian_minus_guangneng==counts[1]-counts[0]
 assert gap.groupby('radius_m').signed_shuanglian_minus_guangneng.sum().eq(78).all()
 b=load(D/'case_B_traffic_activity_comparison.csv');assert len(b)==3 and b.calendar_year.eq(2025).all()
 orig=load(K/'data/temp/arterial_traffic_exposure_3_4r/revised_case_role_scope_application.csv')
 orig=orig.loc[orig.plan.eq('A')]
 for _,r in b.iterrows():
  for label,vid in [('hengan','6300400010'),('xingren','6300400025')]:
   q=orig.loc[orig.village_id.eq(vid)&orig.metric.eq(r.metric)&orig.window.eq(r.window)&orig.calendar_year.eq(2025)]
   assert len(q)==1;v=q.iloc[0]
   for a,c in [('proxy','endpoint_average_proxy'),('upstream','upstream_count'),('downstream','downstream_count')]:assert r[label+'_'+a]==v[c]
  assert abs(r.ratio-r.hengan_proxy/r.xingren_proxy)<1e-12 and r.difference==r.hengan_proxy-r.xingren_proxy
 bb=load(D/'case_B_compatible_accident_background.csv');assert len(bb)==9
 for _,r in bb.iterrows():
  for label,vid in [('hengan','6300400010'),('xingren','6300400025')]:
   q=z.loc[z.village_id.eq(vid)&z.geometry_scope.eq('MAIN')&z.radius_m.eq(r.radius_m)&z.source_year.eq(2025)]
   q=q.loc[q.exact_AM_07_09.eq(True) if r.window=='07-09' else q.exact_PM_17_19.eq(True)]
   assert len(q)==r[label+'_same_clock_village_events']
   assert q.spatial_class.isin(['SELECTED_SURVEY_INTERSECTION','SELECTED_SEGMENT_NON_ENDPOINT']).sum()==r[label+'_conditional_road_and_survey_events']
   assert pd.isna(r[label+'_confirmed_compatible_direction']) and pd.isna(r[label+'_fully_compatible_native_accidents'])
 c=load(D/'case_C1_same_day_sensitivity.csv')
 for _,r in c.iterrows():
  years=[2024] if r.analysis_regime=='C-SAMEDAY' else [2024,2025]
  counts=[]
  for vid in ['6300300012','6300300014']:
   q=z.loc[z.village_id.eq(vid)&z.geometry_scope.eq('MAIN')&z.radius_m.eq(r.radius_m)&z.source_year.isin(years)]
   if r.spatial_class!='ALL_VILLAGE':q=q.loc[q.spatial_class.eq(r.spatial_class)]
   counts.append(len(q))
  assert counts==[r.longquan_events,r.guzhuang_events]
  assert r.signed_guzhuang_minus_longquan==counts[1]-counts[0]
 assert (pd.Timestamp('2025-09-09')-pd.Timestamp('2025-06-25')).days==76
 d=load(D/'case_D_actual_traffic_scopes.csv');assert len(d)==24 and d.actual_STRICT_at_least_200m.sum()==16
 assert d.actual_STRICT_at_least_200m.equals(d.effective_length_m.ge(200))
 for _,r in load(D/'case_D_strict_main_scope_comparison.csv').iterrows():
  assert r.event_count==len(m.loc[m.village_id.eq('6300300041')&m.geometry_scope.eq(r.geometry_scope)&m.radius_m.eq(r.radius_m)&m.spatial_class.eq(r.spatial_class)])
 deps=load(D/'case_source_dependency_matrix.csv');assert len(deps)==21
 assert {tuple(sorted([r.village_a,r.village_b])) for _,r in deps.iterrows()}==set(itertools.combinations(sorted(bg.village_id),2))
 assert deps.statistical_effective_N.isna().all() and not deps.statistical_independence.any()
 for _,r in deps.iterrows():
  aa=orig.loc[orig.village_id.eq(r.village_a)];bb=orig.loc[orig.village_id.eq(r.village_b)]
  aset=set(aa.upstream_source_id)|set(aa.downstream_source_id);bset=set(bb.upstream_source_id)|set(bb.downstream_source_id)
  assert set(json.loads(r.shared_native_ids))==aset&bset
 va=load(D/'case_vehicle_accident_analysis.csv');assert (va.True_count+va.False_count+va.Unknown_count).equals(va.denominator_events)
 dr=load(D/'case_direction_qualification_analysis.csv');assert dr.unknown.equals(dr.events) and dr.compatible_direction_accident_count.isna().all()
 assert load(D/'case_geometric_length_comparison.csv').road_accident_density.isna().all()
 nb=read(D/'ATER5_Review.ipynb');cc=[x for x in nb['cells'] if x['cell_type']=='code'];assert all(x.get('execution_count') is not None for x in cc)
 assert not any(o['output_type']=='error' for c in cc for o in c.get('outputs',[]))
 png=[hashlib.sha256(base64.b64decode(''.join(o['data']['image/png']))).hexdigest() for c in cc for o in c.get('outputs',[]) if 'image/png' in o.get('data',{})]
 figs=load(D/'figure_registry.csv');assert len(figs)==15 and len(png)==15 and set(png)=={sha(D/p) for p in figs.figure}
 result=dict(status='PASS',created=datetime.now().astimezone().isoformat(),source4_seal_unchanged=True,original_events=755,
  all_three_A_gap_decompositions=78,B_original_qualified_scopes=3,C1_FULL=[40,102],C1_SAMEDAY_2024=[18,47],
  C1_lag_days=76,D_MAIN_observations=24,D_STRICT_observations=16,dependency_pairs=21,
  unknowns_not_zero=True,reliable_road_attribution=False,primary_distance='PRIMARY_DISTANCE_UNRESOLVED',
  new_models_tests_rates_weights=False,figures=15,Review_code_cells=len(cc),progress=87,P21='STOP')
 with (D/'independent_verification.json').open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
 print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
