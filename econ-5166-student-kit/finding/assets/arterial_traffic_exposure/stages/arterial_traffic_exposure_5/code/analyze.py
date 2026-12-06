"""Fixed A/B/C1/D descriptive questions from sealed ATER-4 only. No new matching."""
from common5 import *
import itertools

def main():
 assert not (D/'evidence/CP10.json').exists()
 seal4=read(E4/'output_manifest.json');assert read(E4/'independent_verification.json')['status']=='PASS'
 for x in seal4['files']:assert sha(E4/x['relative_path'])==x['sha256']
 files=['micro_accident_event_registry.csv','accident_spatial_match_registry.csv','accident_exact_time_window_registry.csv',
 'accident_event_vehicle_registry.csv','case_accident_background_registry.csv','accepted_role_traffic_scope_registry.csv',
 'selected_case_analysis_unit_registry.csv','traffic_accident_comparability_registry.csv','output_manifest.json','independent_verification.json',
 'ATER_4_Spatial_Matching_Protocol.json','ATER_4_Vehicle_Semantics_Protocol.json','code/common.py']
 save(D/'source_input_pins.json',dict(created=now(),files=[pin(E4/n) for n in files]+[pin(S32/'village_master_456.csv'),pin(P/'all_candidate_village_pairs_6441.csv')]))
 save(D/'ATER_5_Analysis_Protocol.json',dict(created=now(),source4_seal_sha256=sha(E4/'output_manifest.json'),
  cases=IDS,research_questions=['A: signed 78-event difference decomposition','B: exactly three MAIN W14 2025 scopes','C1: C-FULL 2024+2025 and C-SAMEDAY 2024 only','D: MAIN24 / STRICT16 separated'],
  primary_distance='PRIMARY_DISTANCE_UNRESOLVED',distances_m=[10,20,30],spatial_evidence='CONDITIONAL_EXPLORATORY_ONLY',
  first_party_groups='Official accident code subgroups; native vehicle/lane/action equivalence PARTIAL',
  any_involvement='First-party-implied lower bound; additional parties and simultaneous involvement unknown',
  direction='All original directions UNKNOWN, no directional accident comparison',
  traffic='Original single-pair endpoint averages; no 2580-weighted-layer mixing, no new weighting',
  density='NA: uncertified spatial attribution and compatible non-endpoint denominator',
  no_case_or_protocol_changes=True,no_models_tests_or_rates=True,original_expected_preserved=True))
 write(D/'README.md','# ATER-5 — 固定七里案例描述研究\n\n先核對ATER-4完整本地seal及PASS，再執行analyze → present → execute_review → verify → closeout。只用封存4的事件與情境，不重新配對／解析交通量。datum／精度未認證，10/20/30m均條件式；全部行向未知、全涉及者不完整。原生端點平均分方向／年／車種／窗／日期保存，不混3.1加權。重建於相同兄弟目錄的獨立副本；原件、精確事件及坐標HOLD。正式87%，P21 STOP。\n')
 save(D/'processing_attempt_log.json',[])
 cp(D,10,[D/'ATER_5_Analysis_Protocol.json',D/'source_input_pins.json'],'Fixed Case A signed decomposition')
 e=load(E4/'micro_accident_event_registry.csv');m=load(E4/'accident_spatial_match_registry.csv')
 ti=load(E4/'accident_exact_time_window_registry.csv');v=load(E4/'accident_event_vehicle_registry.csv')
 back=load(E4/'case_accident_background_registry.csv');obs=load(E4/'accepted_role_traffic_scope_registry.csv')
 main=m.loc[m.geometry_scope.eq('MAIN')].merge(ti,on=['event_key','village_id'],validate='many_to_one')
 main=main.merge(v.drop(columns=['source_year']),on=['event_key','village_id'],validate='many_to_one')
 main=main.merge(e[['event_key','injured_count','injured_count_structural_valid']],on='event_key',validate='many_to_one')
 table(D/'final_seven_village_background.csv',back)
 table(D/'case_geometric_length_comparison.csv',load(E4/'selected_case_analysis_unit_registry.csv'))
 table(D/'case_spatial_sensitivity_analysis.csv',load(E4/'spatial_match_distance_sensitivity.csv'))
 a=back.loc[back.case_role.eq('A')]
 table(D/'case_A_model_gap_analysis.csv',a)
 gap=[]
 for radius in [10,20,30]:
  q=main.loc[main.radius_m.eq(radius)]
  for cls in CLASSES:
   low=len(q.loc[q.village_id.eq(IDS[0])&q.spatial_class.eq(cls)]);high=len(q.loc[q.village_id.eq(IDS[1])&q.spatial_class.eq(cls)])
   gap.append(dict(radius_m=radius,spatial_class=cls,guangneng_count=low,shuanglian_count=high,signed_shuanglian_minus_guangneng=high-low,
    original_full_village_difference=78,classification='CONDITIONAL_EXPLORATORY',reliable_road_difference=None,
    not_a_road_residual_decomposition=True))
 assert all(sum(r['signed_shuanglian_minus_guangneng'] for r in gap if r['radius_m']==rad)==78 for rad in [10,20,30])
 table(D/'case_A_accident_gap_decomposition.csv',gap)
 cp(D,11,[D/'case_A_model_gap_analysis.csv',D/'case_A_accident_gap_decomposition.csv'],'Three fixed Case B scopes, no 2024 traffic inference')
 # Every comparison uses its original endpoint source level. No accidents divided by traffic proxy.
 bobs=obs.loc[obs.case_type.eq('B')]
 pairs=[];backgrounds=[]
 for (year,metric,window),b in bobs.groupby(['calendar_year','metric','window']):
  assert year==2025 and len(b)==2
  a1=b.loc[b.village_id.eq(IDS[2])].iloc[0];b1=b.loc[b.village_id.eq(IDS[3])].iloc[0]
  pairs.append(dict(calendar_year=year,metric=metric,window=window,hengan_upstream=a1.upstream_count,hengan_downstream=a1.downstream_count,
   xingren_upstream=b1.upstream_count,xingren_downstream=b1.downstream_count,hengan_proxy=a1.endpoint_average_proxy,
   xingren_proxy=b1.endpoint_average_proxy,difference=a1.endpoint_average_proxy-b1.endpoint_average_proxy,
   ratio=a1.endpoint_average_proxy/b1.endpoint_average_proxy,hengan_effective_m=a1.effective_length_m,xingren_effective_m=b1.effective_length_m,
   hengan_ordered_dates=a1.endpoint_date_regime,xingren_ordered_dates=b1.endpoint_date_regime,
   date_qualification='MAIN_W14_NOT_E0_NOT_SYNCHRONOUS',traffic_level='Same original single-pair endpoint average',
   first_party_accident_group='ordinary_motorcycle' if 'MOTORCYCLE' in metric else 'civilian_small'))
  for radius in [10,20,30]:
   record=dict(calendar_year=year,metric=metric,window=window,radius_m=radius)
   for label,vid in [('hengan',IDS[2]),('xingren',IDS[3])]:
    z=main.loc[main.village_id.eq(vid)&main.radius_m.eq(radius)&main.source_year.eq(2025)]
    clock=z.loc[z.exact_AM_07_09.eq(True) if window=='07-09' else z.exact_PM_17_19.eq(True)]
    physical=clock.loc[clock.spatial_class.isin(CLASSES[:2])]
    column='first_party_ordinary_motorcycle' if 'MOTORCYCLE' in metric else 'first_party_civilian_small'
    for field,value in [('same_clock_village_events',len(clock)),('conditional_road_and_survey_events',len(physical)),
      ('conditional_same_vehicle_first_party',int(physical[column].eq(True).sum())),('first_party_vehicle_unknown',int(physical[column].isna().sum())),
      ('direction_unknown',len(physical)),('confirmed_compatible_direction',None),('fully_compatible_native_accidents',None),
      ('ambiguous_same_clock_events',int(clock.spatial_class.eq('AMBIGUOUS').sum()))]:record[label+'_'+field]=value
   record['conditional_road_background_difference']=record['hengan_conditional_road_and_survey_events']-record['xingren_conditional_road_and_survey_events']
   record['evidence_qualification']='CONTEXT_ONLY; CONDITIONAL SPATIAL; direction UNKNOWN / vehicle PARTIAL / annual vs survey-day'
   backgrounds.append(record)
 assert len(pairs)==3
 table(D/'case_B_traffic_activity_comparison.csv',pairs);table(D/'case_B_compatible_accident_background.csv',backgrounds)
 cp(D,12,[D/'case_B_traffic_activity_comparison.csv',D/'case_B_compatible_accident_background.csv'],'C1 shared sources and 2024 same-day-only sensitivity')
 cobs=obs.loc[obs.case_type.eq('C1')].copy()
 table(D/'case_C1_shared_activity_analysis.csv',cobs)
 csen=[]
 for radius in [10,20,30]:
  for regime,years in [('C-FULL',[2024,2025]),('C-SAMEDAY',[2024])]:
   q=main.loc[main.radius_m.eq(radius)&main.source_year.isin(years)]
   for cls in ['ALL_VILLAGE']+CLASSES:
    counts=[]
    for vid in IDS[4:6]:
     z=q.loc[q.village_id.eq(vid)]
     if cls!='ALL_VILLAGE':z=z.loc[z.spatial_class.eq(cls)]
     counts.append(len(z))
    csen.append(dict(radius_m=radius,analysis_regime=regime,years=json.dumps(years),spatial_class=cls,longquan_events=counts[0],guzhuang_events=counts[1],
     signed_guzhuang_minus_longquan=counts[1]-counts[0],traffic_dates='2024 both 05-23' if regime=='C-SAMEDAY' else '2024 05-23/05-23; 2025 06-25/09-09 (76 days)',
     exclusion_interpretation='Year/sample composition changes too; not isolated causal effect of date lag',qualification='CONDITIONAL_EXPLORATORY'))
 table(D/'case_C1_same_day_sensitivity.csv',csen)
 fullcity=load(S32/'village_master_456.csv');env=[]
 for role,ida,idb in [('A',IDS[0],IDS[1]),('B',IDS[2],IDS[3]),('C1',IDS[4],IDS[5])]:
  aa=back.loc[back.village_id.eq(ida)].iloc[0];bb=back.loc[back.village_id.eq(idb)].iloc[0]
  for col in ['RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2']:
   sd=fullcity[col].std(ddof=1)
   env.append(dict(case_type=role,village_a=ida,village_b=idb,variable=col,value_a=aa[col],value_b=bb[col],a_minus_b=aa[col]-bb[col],whole_city_SD=sd,standardized_difference=(aa[col]-bb[col])/sd,scale='Original 456-village sample SD, descriptive only'))
 table(D/'case_environment_actual_differences.csv',env)
 cp(D,13,[D/'case_C1_shared_activity_analysis.csv',D/'case_C1_same_day_sensitivity.csv',D/'case_environment_actual_differences.csv'],'D MAIN vs actual STRICT subset; no control-group claim')
 dref=back.loc[back.case_role.eq('D')]
 table(D/'case_D_reference_analysis.csv',dref)
 table(D/'case_D_actual_traffic_scopes.csv',obs.loc[obs.case_type.eq('D')].assign(actual_STRICT_at_least_200m=obs.loc[obs.case_type.eq('D'),'effective_length_m'].ge(200)))
 dsens=load(E4/'spatial_match_distance_sensitivity.csv');dsens=dsens.loc[dsens.village_id.eq(IDS[6])]
 table(D/'case_D_strict_main_scope_comparison.csv',dsens)
 cp(D,14,[D/'case_D_reference_analysis.csv',D/'case_D_actual_traffic_scopes.csv',D/'case_D_strict_main_scope_comparison.csv'],'Cross-case time / vehicle / direction / dependency and counterevidence')
 times=[];vehicle=[];directions=[]
 vehiclecols=['first_party_civilian_small','first_party_ordinary_motorcycle','any_civilian_small','any_ordinary_motorcycle','both_small_and_ordinary_motorcycle']
 for (vid,radius,year),group in main.groupby(['village_id','radius_m','source_year']):
  for spatialscope in ['ALL_VILLAGE','CONDITIONAL_SELECTED_PHYSICAL','AMBIGUOUS']:
   z=group if spatialscope=='ALL_VILLAGE' else group.loc[group.spatial_class.isin(CLASSES[:2])] if spatialscope=='CONDITIONAL_SELECTED_PHYSICAL' else group.loc[group.spatial_class.eq('AMBIGUOUS')]
   for win in ['ALL_DAY','AM_07_09','PM_17_19','T1','T2','T3','T4','T5']:
    zz=z if win=='ALL_DAY' else z.loc[z.exact_AM_07_09.eq(True)] if win=='AM_07_09' else z.loc[z.exact_PM_17_19.eq(True)] if win=='PM_17_19' else z.loc[z.time_class.eq(win)]
    times.append(dict(village_id=vid,year=year,radius_m=radius,spatial_scope=spatialscope,time_window=win,events=len(zz),
     denominator_year_village_events=len(group),injuries_observed_sum=zz.loc[zz.injured_count_structural_valid.eq(True),'injured_count'].sum(),
     injuries_valid_accident_count=int(zz.injured_count_structural_valid.eq(True).sum()),
     qualification='Conditional physical scope; all village independent of search radius; AM subset of T1, PM equals T3, do not add overlapping windows'))
   for col in vehiclecols:vehicle.append(dict(village_id=vid,year=year,radius_m=radius,spatial_scope=spatialscope,indicator=col,
    True_count=int(z[col].eq(True).sum()),False_count=int(z[col].eq(False).sum()),Unknown_count=int(z[col].isna().sum()),denominator_events=len(z),
    qualification='Native equivalence PARTIAL; any only known-positive lower bound; simultaneous involvement UNRESOLVED'))
   directions.append(dict(village_id=vid,year=year,radius_m=radius,spatial_scope=spatialscope,events=len(z),
    confirmed_compatible=0,confirmed_incompatible=0,unknown=len(z),ambiguous_direction=0,
    compatible_direction_accident_count=None,reason='Zero qualified confirmed events; not zero true same-direction accidents'))
 table(D/'case_time_window_analysis.csv',times);table(D/'case_vehicle_accident_analysis.csv',vehicle);table(D/'case_direction_qualification_analysis.csv',directions)
 dep=[]
 for a,b in itertools.combinations(sorted(IDS),2):
  aa=obs.loc[obs.village_id.eq(a)];bb=obs.loc[obs.village_id.eq(b)]
  def sets(z):return dict(logical_pairs=set(z.logical_pair_id),endpoints=set(z.upstream_site+'|'+z.upstream_approach)|set(z.downstream_site+'|'+z.downstream_approach),
    native_ids=set(z.upstream_source_id)|set(z.downstream_source_id),original_edges=set(v for x in z.original_directed_edge_ids for v in arr(x)),workbooks=set(z.upstream_source_SHA)|set(z.downstream_source_SHA),road_families=set(z.road_family))
  sa,sb=sets(aa),sets(bb);row=dict(village_a=a,village_b=b)
  for field in sa:row['shared_'+field]=json.dumps(sorted(sa[field]&sb[field]),ensure_ascii=False);row['shared_'+field+'_count']=len(sa[field]&sb[field])
  row['statistical_independence']=False;row['statistical_effective_N']=None;row['dependency_scope']='All accepted original observations; full source-edge identity vs local physical scope kept distinct'
  dep.append(row)
 table(D/'case_source_dependency_matrix.csv',dep)
 # Original reported I/O/U and new spatial categories are independent classifications.
 pos=main.groupby(['village_id','radius_m','spatial_class','location_class']).size().rename('events').reset_index()
 table(D/'original_location_vs_survey_spatial_classes.csv',pos)
 cp(D,15,[D/'case_time_window_analysis.csv',D/'case_vehicle_accident_analysis.csv',D/'case_direction_qualification_analysis.csv',D/'case_source_dependency_matrix.csv'],'Inspect actual results, write interpretations, figures and saved-output Notebook')
 print('CP10-15 complete; signed A decomposition, three B scopes, C1 year sensitivity, D MAIN/STRICT, all 21 dependencies')
if __name__=='__main__':main()
