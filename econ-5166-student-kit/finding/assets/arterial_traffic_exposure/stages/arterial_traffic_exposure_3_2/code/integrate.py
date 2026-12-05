"""Integrate saved village aggregates/predictions; no new fits or spatial matching."""
from common import *
from datetime import date,timedelta

ENV={'osm_road_density':'RD','osm_major_road_ratio':'MR','junction_frequency':'JF','fixed_area_km2':'area_km2',
     'osm_road_length_km':'road_length_km','osm_major_road_length_km':'major_road_length_km','J_VB1':'ordinary_junction_nodes','U_VB1':'uncertain_junction_nodes'}

def main():
 assert not (D/'village_master_456.csv').exists()
 pooled=input_csv(J/'chapter7_temporal_joint_pooled.csv');annual=input_csv(J/'chapter7_temporal_joint_annual.csv')
 assert len(pooled)==456 and pooled.village_id.is_unique and len(annual)==912 and not annual.duplicated(['village_id','year']).any()
 t=input_csv(C/'updated_village_eligibility_456.csv');assert len(t)==456 and t.village_id.is_unique
 assert set(pooled.village_id)==set(t.village_id)==set(annual.village_id)
 checks=[]
 for src,target in ENV.items():
  if target in t:
   a=pooled.set_index('village_id')[src];b=t.set_index('village_id')[target].reindex(a.index)
   assert np.allclose(a,b,rtol=1e-11,atol=1e-10),(src,'Environment differs')
 for c in ['population_density','elderly_ratio']:
  assert np.allclose(pooled.set_index('village_id')[c],t.set_index('village_id')[c].reindex(pooled.village_id),rtol=1e-11)
 assert (pooled.set_index('village_id').district_name==t.set_index('village_id').district_name.reindex(pooled.village_id)).all()
 labels=pooled[['village_id','district_name','standard_village_name']].merge(t[['village_id','village_name']],on='village_id',validate='one_to_one')
 differences=labels.loc[labels.standard_village_name!=labels.village_name].copy()
 assert differences.village_id.tolist()==['6300700015'] and differences.iloc[0].standard_village_name=='糖廍里' and differences.iloc[0].village_name=='糖蔀里','Unresolved additional source name discrepancy'
 differences['join_policy']='Exact fixed village_id retained; both source labels preserved; no upstream correction or name-only join'
 out('source_village_label_discrepancies.csv',differences)
 b1=input_csv(K/'data/processed/taipei_dataset_b1_pooled.csv');b3=input_csv(K/'data/processed/taipei_dataset_b3.csv')
 for p,columns in [(b1,['children_ratio','elderly_ratio','population_density']),(b3,['osm_road_density','osm_major_road_ratio','osm_road_length_km','osm_major_road_length_km'])]:
  assert p.village_id.is_unique
  for col in columns:assert np.allclose(pooled.set_index('village_id')[col],p.set_index('village_id')[col].reindex(pooled.village_id),rtol=1e-11)
 m=pooled.rename(columns=ENV).copy()
 keep=['village_id','village_name','district_id','original_104','new_eligible','updated_union','original_Base6_positive',
       'updated_effective_m','updated_inclusive_m','updated_shared_boundary_m','updated_road_families','updated_logical_pairs',
       'updated_dates','updated_windows','micro_fragment_warning','actual_monitored_length_m','annual_exposure','selected_final_case']
 keep+=['Q'+str(i) for i in range(1,8)]+['original_Q'+str(i) for i in range(1,8)]
 m=m.merge(t[keep].rename(columns={'village_name':'traffic_source_village_name'}),on='village_id',validate='one_to_one',indicator=True);assert m['_merge'].eq('both').all();m=m.drop(columns='_merge')
 m=m.rename(columns={'standard_village_name':'village_name','original_104':'original_104_flag','new_eligible':'new_10_flag',
                     'updated_union':'updated_114_flag','original_Base6_positive':'original_base6_positive_flag',
                     **{'Q'+str(i):'updated_Q'+str(i) for i in range(1,8)}})
 m['non_candidate_342_flag']=~m.updated_114_flag
 m['positive_geometry_flag']=m.updated_effective_m.gt(0)
 m['micro_geometry_warning_flag']=m.positive_geometry_flag & ~m.updated_114_flag
 m['accidents_2024']=m.village_id.map(annual.loc[annual.year==2024].set_index('village_id').observed_accident_count)
 m['accidents_2025']=m.village_id.map(annual.loc[annual.year==2025].set_index('village_id').observed_accident_count)
 for yr in [2024,2025]:
  for col in ['injuries_observed_sum','injuries_valid_accident_count']:
   m[f'{col}_{yr}']=m.village_id.map(annual.loc[annual.year==yr].set_index('village_id')[col])
 m['annual_mean_accidents']=m.observed_accident_count/2
 m['annual_mean_accidents_per_km2']=m.annual_mean_accidents/m.area_km2.where(m.area_km2>0)
 m['injuries_per_valid_accident']=m.injuries_observed_sum/m.injuries_valid_accident_count.where(m.injuries_valid_accident_count>0)
 m['intersection_share_known']=m.intersection_count/m.location_valid_count.where(m.location_valid_count>0)
 m['nonintersection_share_known']=m.nonintersection_count/m.location_valid_count.where(m.location_valid_count>0)
 m['location_unknown_share_all']=m.location_unknown_count/m.observed_accident_count.where(m.observed_accident_count>0)
 for q in ['T1','T2','T3','T4','T5','WD','WE']:
  m[q+'_share']=m[q]/m.observed_accident_count.where(m.observed_accident_count>0)
  annual[q+'_share']=annual[q]/annual.observed_accident_count.where(annual.observed_accident_count>0)
 weekdays={};weekends={}
 for yr in [2024,2025]:
  days=[date(yr,1,1)+timedelta(days=i) for i in range((date(yr+1,1,1)-date(yr,1,1)).days)]
  weekdays[yr]=sum(d.weekday()<5 for d in days);weekends[yr]=len(days)-weekdays[yr]
 annual['weekday_days']=annual.year.map(weekdays);annual['weekend_days']=annual.year.map(weekends)
 annual['weekday_mean_daily']=annual.WD/annual.weekday_days;annual['weekend_mean_daily']=annual.WE/annual.weekend_days
 m['weekday_days']=sum(weekdays.values());m['weekend_days']=sum(weekends.values())
 m['weekday_mean_daily']=m.WD/m.weekday_days;m['weekend_mean_daily']=m.WE/m.weekend_days
 m['exact_AM_07_09_accidents']=np.nan;m['AM_exact_window_status']='AM_EXACT_WINDOW_UNAVAILABLE'
 # Optional fatality values remain explicitly source-defined with their validity denominator.
 fatal=input_csv(K/'data/processed/taipei_dataset_c_pooled.csv');fatal=fatal.loc[fatal.specification=='S0']
 assert len(fatal)==456 and fatal.village_id.is_unique
 for col in [c for c in fatal if c.startswith('fatalities_')]:m[col]=m.village_id.map(fatal.set_index('village_id')[col])
 m['fatality_definition_caveat']='Saved source-defined values/validity counts only; no new fatality definition or severity metric'
 # Saved core predictions: exact model resolution, ids, design, response, scale, FE and free-area terms.
 spec=input_csv(F/'taipei_focused_road_network_research_design/chapter7_model_specification_registry.csv')
 resolution=input_csv(F/'taipei_focused_road_network_research_design/chapter7_model_result_resolution_registry.csv')
 rr=resolution.loc[resolution.model_id==MODEL].iloc[0];meta=read(M.with_suffix('.json'))
 assert meta['model_id']==MODEL and meta['outcome']=='observed_accident_count' and meta['family']=='PPML' and meta['N']==456
 assert meta['array_SHA']==rr.array_SHA==sha(M.with_suffix('.npz')) and str(rr.qualified).lower()=='true'
 arr=np.load(M.with_suffix('.npz'),allow_pickle=False);ids=arr['sample_ids'].astype(str)
 assert len(set(ids))==456 and set(ids)==set(m.village_id)
 ordered=pooled.set_index('village_id').loc[ids];X=[]
 for col,scale in zip(meta['X_columns'],meta['X_scales']):
  if col=='Intercept':v=np.ones(456)
  elif col=='log_fixed_area':v=np.log(ordered.fixed_area_km2.to_numpy())
  elif col.startswith('district_'):v=ordered.population_district_code.astype(str).eq(col[9:]).to_numpy(float)
  else:v=ordered[col].to_numpy(float)
  X.append(v/scale)
 design=np.column_stack(X);assert np.allclose(design,arr['X'],rtol=1e-12,atol=1e-12),'Saved full design not reconstructed'
 assert np.array_equal(ordered.observed_accident_count.to_numpy(),arr['y'])
 mu=arr['prediction'];replay=np.exp(design@arr['theta']+arr['offset'])
 assert np.allclose(mu,replay,rtol=1e-12,atol=1e-10) and np.all(mu>0)
 fit=pd.DataFrame({'village_id':ids,'model_id':MODEL,'model_effective_fit_id':meta['effective_fit_id'],
  'observed_accident_count':arr['y'],'fitted_conditional_mean':mu,'raw_residual':arr['y']-mu,
  'observed_to_fitted_ratio':arr['y']/mu,'relative_difference':(arr['y']-mu)/mu,'absolute_residual':abs(arr['y']-mu),
  'saved_Pearson_residual':arr['residual_Pearson'],'model_refits':0,'causal_or_traffic_effect':False})
 assert np.allclose(fit.raw_residual,arr['residual_raw'],atol=1e-9)
 out('village_model_fitted_residual_registry.csv',fit)
 m=m.merge(fit.drop(columns='observed_accident_count'),on='village_id',validate='one_to_one')
 out('model_specification_registry.csv',[{'model_id':MODEL,'effective_fit_id':meta['effective_fit_id'],'outcome':meta['outcome'],'family':'PPML',
  'link':'log','sample':456,'period':'2024-2025 pooled','controls':meta['X_columns'],'original_X_scales':meta['X_scales'],
  'fixed_effects':'11 district indicators; reference '+meta['district_reference'],'area':'Free log_fixed_area coefficient; no offset','offset':'none; saved offset all zero',
  'coefficients_scaled':arr['theta'].tolist(),'source_prediction':'Saved npz prediction keyed by sample_ids','fitted_value_replay_max_abs_diff':float(abs(mu-replay).max()),
  'design_reconstruction_max_abs_diff':float(abs(design-arr['X']).max()),'refits':0,'formal_inference':'Original spatial/temporal Orange limitations retained; no new SE/CI/p-value',
  'RD_plus5_percent':100*np.expm1(arr['theta'][meta['X_columns'].index('osm_road_density')]),
  'MR_plus10pp_percent':100*np.expm1(arr['theta'][meta['X_columns'].index('osm_major_road_ratio')]),
  'JF_plus1_percent':100*np.expm1(arr['theta'][meta['X_columns'].index('junction_frequency')])}])
 # Exact original Unit7.6 values are a validation target only, not a new selection scheme.
 cases=input_csv(F/'taipei_road_network_geographic_case_studies/chapter7_case_existing_model_comparison.csv')
 cases=cases.loc[cases.model_id==MODEL].merge(m[['village_id','district_name','village_name','fitted_conditional_mean','observed_accident_count','updated_114_flag','updated_Q1','updated_Q6']],on='village_id',validate='one_to_one')
 cases['fitted_difference']=cases.fitted_conditional_mean-cases.fitted_mean
 cases['observed_difference']=cases.observed_accident_count-cases.observed
 assert np.allclose(cases.fitted_difference,0,atol=1e-9) and cases.observed_difference.eq(0).all()
 cases['selection_system']='Original Unit7.6 environment-first cases; distinct from frozen ATER114 population; no expansion'
 out('original_case_reconciliation.csv',cases)
 # Outcome backgrounds at valid pre-existing units; unknown location retained separately.
 out('village_year_accident_background.csv',annual)
 tl=[]
 for rr in annual.to_dict('records'):
  for time in ['T1','T2','T3','T4','T5']:
   for loc,label in [('I','INTERSECTION'),('O','NONINTERSECTION'),('U','UNKNOWN')]:
    tl.append({'village_id':rr['village_id'],'year':rr['year'],'time_bin':time,'time_definition':read(D/'ATER_3_2_Integration_Protocol.json')['time'][time],
      'location_class':label,'accident_count':rr[time+'-'+loc],'TL10_applicable':loc!='U','source':'Saved annual temporal joint aggregate; no new accident assignment',
      'AM07_09_compatible':False if time=='T1' else None,'accidents_are_village_background_not_road_segment_counts':True})
 out('village_time_location_accident_background.csv',tl)
 veh=pd.DataFrame({'village_id':m.village_id})
 for col in ['first_party_small_car_accidents','first_party_ordinary_motorcycle_accidents','any_small_car_involved_accidents','any_ordinary_motorcycle_involved_accidents','small_and_motorcycle_joint_accidents']:veh[col]=np.nan
 veh['status']='UNRESOLVED';veh['missing_reason']='No qualified village-level vehicle-definition aggregate in the selected formal source set; raw events not reclassified in this unit'
 out('village_vehicle_accident_background.csv',veh)
 m=m.merge(veh,on='village_id',validate='one_to_one')
 for n,mask in group_masks(m).items():
  filename={'ALL_456':'456','ORIGINAL_104':'original_104','NEW_10':'new_10','UPDATED_114':'updated_114','NON_CANDIDATE_342':'non_candidate_342'}[n]
  out('village_master_'+filename+'.csv',m.loc[mask].copy())
 counts={'villages':len(m),'districts':m.district_name.nunique(),'Base6_positive':int(m.original_base6_positive_flag.sum()),
  'pooled_accidents':int(m.observed_accident_count.sum()),'injury_person_instances':float(m.injuries_observed_sum.sum()),
  'valid_injury_accidents':int(m.injuries_valid_accident_count.sum()),'J':int(m.ordinary_junction_nodes.sum()),'U':int(m.uncertain_junction_nodes.sum()),
  'location_unknown':int(m.location_unknown_count.sum()),'T5_total':[int(m[x].sum()) for x in ['T1','T2','T3','T4','T5']]}
 expected={'villages':456,'districts':12,'Base6_positive':218,'pooled_accidents':44212,'injury_person_instances':58663,'valid_injury_accidents':44211,'J':24448,'U':2046,'location_unknown':15,'T5_total':[7406,20455,6659,5578,4114]}
 out('baseline_reconciliation_registry.csv',[{'quantity':k,'expected':expected[k],'actual':v,'matched':v==expected[k],'action':'Preserve actual source, never force expected'} for k,v in counts.items()])
 assert counts==expected,counts
 assert (annual.groupby('village_id').observed_accident_count.sum().reindex(m.village_id).to_numpy()==m.observed_accident_count).all()
 assert sum(m.original_104_flag)==104 and sum(m.new_10_flag)==10 and sum(m.updated_114_flag)==114 and sum(m.positive_geometry_flag)==119
 save(D/'evidence/integration_checkpoint.json',{'created':now(),'rows':456,'annual_rows':912,'baseline':counts,'source_joins':'one-to-one or exact year keys, 0 unmatched','model':MODEL,'source_model_refits':0,'Protocol_unchanged':sha(D/'ATER_3_2_Integration_Protocol.json')})
 print(json.dumps(counts,ensure_ascii=False))

if __name__=='__main__':main()
