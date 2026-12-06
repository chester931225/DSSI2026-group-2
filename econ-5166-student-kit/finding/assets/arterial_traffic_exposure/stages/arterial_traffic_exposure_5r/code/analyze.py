from common5R import *

def gap_table(p,field,levels,with_hours=False):
 rows=[]
 for radius in [10,20,30]:
  a=p.loc[p.radius_m.eq(radius)&p.village_id.isin(IDS[:2])]
  for scope,h in [('ALL',a),('NEAR',a.loc[a.near_selected_scope]),('NEITHER',a.loc[a.proximity_class.eq('NEITHER')]),('UNKNOWN',a.loc[a.proximity_class.eq('UNKNOWN')])]:
   for val in levels:
    z=h.loc[h[field].eq(val)];n=z.groupby('village_id').size();x=int(n.get(IDS[0],0));y=int(n.get(IDS[1],0))
    hours=731*dict(zip(['T1','T2','T3','T4','T5'],[3,8,2,3,8])).get(val,0) if with_hours else None
    rows.append(dict(radius_m=radius,scope=scope,variable=field,category=val,guangneng=x,shuanglian=y,signed_shuanglian_minus_guangneng=y-x,
     calendar_observation_hours=hours,difference_per_1000_calendar_hours=(y-x)/hours*1000 if hours else None,
     not_vehicle_hours_or_exposure_rate=True))
 return pd.DataFrame(rows)

def main():
 assert read(D4/'independent_verification.json')['status']=='PASS'
 protected()
 save(D5/'source_input_pins.json',dict(files=[pin(D4/x['relative_path']) for x in read(D4/'output_manifest.json')['files']]+[pin(D4/'output_manifest.json')]+[pin(O5/n) for n in ['case_B_traffic_activity_comparison.csv','case_geometric_length_comparison.csv','case_environment_actual_differences.csv']]+[pin(O6/'review_final_seven_case_summary.csv')]))
 save(D5/'ATER_5R_Analysis_Protocol.json',dict(created=now(),exploratory_after_original_results=True,accepted_cases_unchanged=True,
  radius_policy='All10/20/30, no primary',units='Separate all-village, MAIN/STRICT_D and observation-specific scopes',
  SCI='Read independently qualified4R scopes; subgroup N matches year/clock/first-party; no averaging into score',
  A='Signed Shuanglian minus Guangneng; full78 decomposition; T5 calendar hours731*window, not vehicle hours',
  B='Only original three2025 comparisons; full-village counterpatterns retained; first-party is not all involved',
  C1='Full2024-25,2024same-day and2025 separately; 76days not isolated effect',D='Reference only; not control/risk/out-of-sample',
  no_models_tests_or_new_geometry=True))
 save(D5/'processing_attempt_log.json',dict(events=[]))
 rcp(D5,10,[D5/'ATER_5R_Analysis_Protocol.json',D5/'source_input_pins.json'],'Case A')
 p=load(D4/'spatial_proximity_time_vehicle_registry.csv');sci=load(D4/'spatial_concentration_index_registry.csv');obs=load(D4/'observation_scope_key_registry.csv')
 v=load(D4/'village_proximity_summary.csv');areas=load(D4/'geometry_union_area_registry.csv')
 a=p.loc[p.village_id.isin(IDS[:2])&p.geometry_scope.eq('MAIN')];gap=[]
 for radius in [10,20,30]:
  for cls in PROX+['NEAR_SELECTED_SCOPE']:
   z=a.loc[a.radius_m.eq(radius)&(a.near_selected_scope if cls=='NEAR_SELECTED_SCOPE' else a.proximity_class.eq(cls))];g=z.groupby('village_id').size()
   x=int(g.get(IDS[0],0));y=int(g.get(IDS[1],0));gap.append(dict(radius_m=radius,proximity_class=cls,guangneng=x,shuanglian=y,signed_shuanglian_minus_guangneng=y-x,full_village_difference=78))
 table(D5/'case_A_revised_gap_decomposition.csv',gap)
 for file,field,levels,hours in [('case_A_time_gap_decomposition.csv','time_class',['T1','T2','T3','T4','T5'],True),
  ('case_A_vehicle_gap_decomposition.csv','first_party_group',['SMALL','MC','OTHER_KNOWN','UNKNOWN'],False),
  ('case_A_original_location_gap_decomposition.csv','location_class',['I','O','U'],False)]:table(D5/file,gap_table(a,field,levels,hours))
 table(D5/'case_A_scope_and_concentration_comparison.csv',sci.loc[sci.village_id.isin(IDS[:2])&sci.scope_key.eq('MAIN')])
 rcp(D5,11,[D5/'case_A_revised_gap_decomposition.csv',D5/'case_A_time_gap_decomposition.csv'],'Case B')
 obmeta=obs[['observation_key','village_id','village_name','case_type','calendar_year','metric','window','direction','logical_pair_id','endpoint_average_proxy','effective_length_m','upstream_date','downstream_date']]
 bs=sci.loc[sci.village_id.isin(IDS[2:4])&sci.scope_key.isin(set(obs.observation_key))].merge(obmeta,left_on=['scope_key','village_id'],right_on=['observation_key','village_id'],validate='many_to_one')
 bs['traffic_date_qualification']='MAIN_W14_NOT_E0_NOT_SYNCHRONOUS'
 bs['direction_qualification']='UNKNOWN';bs['vehicle_equivalence']='PARTIAL_FIRST_PARTY_ONLY'
 table(D5/'case_B_observation_specific_traffic_accident_background.csv',bs)
 table(D5/'case_B_scope_area_and_concentration_comparison.csv',bs)
 table(D5/'case_B_vehicle_time_proximity_comparison.csv',bs.loc[bs.regime.ne('OBS_YEAR_CLOCK_ALL_VEHICLES')])
 # Independent full-village backgrounds remain visible even when local direction differs.
 bg=[]
 q=p.loc[p.geometry_scope.eq('MAIN')&p.radius_m.eq(10)].drop_duplicates('event_key')
 for _,o in obs.loc[obs.case_type.eq('B')].iterrows():
  g=q.loc[q.village_id.eq(o.village_id)&q.source_year.eq(o.calendar_year)];g=g.loc[g.exact_AM_07_09 if o.window=='07-09' else g.exact_PM_17_19]
  kind='SMALL' if o.metric.endswith('SMALL') else 'MC'
  bg.append(dict(observation_key=o.observation_key,village_id=o.village_id,village_name=o.village_name,calendar_year=o.calendar_year,metric=o.metric,window=o.window,
   traffic_proxy=o.endpoint_average_proxy,all_vehicle_clock_events=len(g),first_party_clock_events=int(g.first_party_group.eq(kind).sum()),unknown_clock_events=int(g.first_party_group.eq('UNKNOWN').sum()),
   all_involvement_events=None,not_direct_traffic_effect=True))
 background=pd.DataFrame(bg);table(D5/'case_B_whole_village_to_local_comparison.csv',background)
 rcp(D5,12,[D5/'case_B_observation_specific_traffic_accident_background.csv',D5/'case_B_whole_village_to_local_comparison.csv'],'Case C1')
 c=sci.loc[sci.village_id.isin(IDS[4:6])&sci.scope_key.eq('MAIN')].copy();c['date_caveat']='2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days'
 table(D5/'case_C1_count_share_concentration_comparison.csv',c);table(D5/'case_C1_year_and_date_sensitivity.csv',c)
 type_rows=[]
 for (vid,radius,year,cls),g in p.loc[p.geometry_scope.eq('MAIN')].groupby(['village_id','radius_m','source_year','proximity_class']):
  for field in ['time_class','location_class','first_party_group','weekday','date_type','daytype']:
   for value,h in g.groupby(field,dropna=False):
    type_rows.append(dict(village_id=vid,radius_m=radius,year=year,proximity_class=cls,variable=field,category=str(value),event_count=len(h),
     injured_observed_sum=h.loc[h.injured_count_structural_valid,'injured_count'].sum(),valid_injury_events=int(h.injured_count_structural_valid.sum())))
 types=pd.DataFrame(type_rows);table(D5/'all_case_time_vehicle_position_background.csv',types)
 table(D5/'case_C1_accident_type_comparison.csv',types.loc[types.village_id.isin(IDS[4:6])])
 rcp(D5,13,[D5/'case_C1_count_share_concentration_comparison.csv',D5/'case_C1_accident_type_comparison.csv'],'Case D')
 d=sci.loc[sci.village_id.eq(IDS[6])]
 table(D5/'case_D_main_strict_proximity_comparison.csv',d.loc[d.scope_key.isin(['MAIN','STRICT_D'])])
 dd=d.loc[d.scope_key.isin(set(obs.observation_key))].merge(obmeta,left_on=['scope_key','village_id'],right_on=['observation_key','village_id'],validate='many_to_one')
 dd['original_STRICT_at_least200m']=dd.effective_length_m.ge(200)
 table(D5/'case_D_observation_specific_analysis.csv',dd)
 table(D5/'case_D_observation_scope_difference.csv',load(D4/'observation_main_scope_difference_audit.csv').loc[lambda x:x.case_role.eq('D')])
 rcp(D5,14,[D5/'case_D_main_strict_proximity_comparison.csv',D5/'case_D_observation_specific_analysis.csv'],'Cross-case sensitivity / source dependence')
 # No cross-observation averaging: retain each actual comparison/metric/year.
 sensitivity=[]
 for role,ids in [('A',IDS[:2]),('C1',IDS[4:6])]:
  for regime in ['ALL_2024_2025','YEAR_2024','YEAR_2025']:
   for measure in ['N_near','P_near','SCI']:
    values=[]
    for radius in [10,20,30]:
     x=sci.loc[sci.scope_key.eq('MAIN')&sci.regime.eq(regime)&sci.radius_m.eq(radius)].set_index('village_id')
     values.append(float(x.loc[ids[1],measure]-x.loc[ids[0],measure]))
    sensitivity.append(dict(case_type=role,comparison=ids[1]+' minus '+ids[0],regime=regime,metric=measure,value10=values[0],value20=values[1],value30=values[2],
     radius_qualification='DIRECTION_CONSISTENT_ACROSS_RADII' if len(set(np.sign(values)))==1 else 'RADIUS_SENSITIVE',
     year_caution='C1 year subset changes accidents and traffic-date regime' if role=='C1' else 'Specified years; no annual exposure',
     source_independence=False))
 for (metric,window,regime),g in bs.groupby(['metric','window','regime']):
  for measure in ['N_near','P_near','SCI']:
   values=[]
   for radius in [10,20,30]:
    z=g.loc[g.radius_m.eq(radius)].set_index('village_id');values.append(float(z.loc[IDS[2],measure]-z.loc[IDS[3],measure]))
   sensitivity.append(dict(case_type='B',comparison=metric+' '+window,regime=regime,metric=measure,value10=values[0],value20=values[1],value30=values[2],
    radius_qualification='UNRESOLVED' if any(pd.isna(x) for x in values) else 'DIRECTION_CONSISTENT_ACROSS_RADII' if len(set(np.sign(values)))==1 else 'RADIUS_SENSITIVE',year_caution='2025 only; W14 dates not synchronized; sparse events',source_independence=False))
 table(D5/'cross_case_radius_year_metric_sensitivity.csv',sensitivity)
 evidence=[dict(case_type='A',qualification='OBSERVED_DESCRIPTIVE',support='All-radius signed78 gap reproduced; NEITHER difference dominates under saved working coordinate scenarios',counterevidence='Near gap changes sign across radii; NEITHER not certified other roads; does not explain causal residual'),
  dict(case_type='B',qualification='ILLUSTRATIVE_COMPATIBILITY',support='Actual three proxies and corresponding local first-party/year/clock counts preserved; inspect SCI separately',counterevidence='Whole-village AM counterpattern, sparse small-car events, unknown direction, PARTIAL vehicle and W14 dates; SCI can reverse count comparison'),
  dict(case_type='C1',qualification='MIXED_EVIDENCE',support='Different environment with exact shared traffic source; counts and shares/year regimes explicit',counterevidence='Count/share/SCI and yearly directions differ; 76days and other environments unresolved; no full exposure control'),
  dict(case_type='D',qualification='OBSERVED_DESCRIPTIVE',support='Near whole-village fit and actual MAIN/STRICT/observation-specific contexts',counterevidence='Not control/low-risk/out-of-sample; MAIN union overstates some observation backgrounds; source sharing withC1')]
 table(D5/'case_evidence_qualification_registry.csv',evidence);table(D5/'support_and_counterevidence_registry.csv',evidence)
 table(D5/'case_source_dependency_registry.csv',load(O5/'case_source_dependency_matrix.csv'))
 table(D5/'case_environment_comparison.csv',load(O5/'case_environment_actual_differences.csv'))
 table(D5/'case_geometric_length_comparison.csv',load(O5/'case_geometric_length_comparison.csv'))
 table(D5/'case_village_model_background.csv',load(O6/'review_final_seven_case_summary.csv'))
 rcp(D5,15,[D5/'cross_case_radius_year_metric_sensitivity.csv',D5/'support_and_counterevidence_registry.csv'],'Presentation and saved-output review')
 print('RCP10-15 case tables complete; no new geometry/model/traffic analysis')
if __name__=='__main__':main()
