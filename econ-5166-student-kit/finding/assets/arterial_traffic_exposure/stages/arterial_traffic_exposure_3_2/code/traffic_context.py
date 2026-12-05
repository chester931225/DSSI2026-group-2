"""Saved traffic strata, Q6 and shared-source backgrounds; no new qualifications."""
from common import *

BG=['RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2','observed_accident_count',
    'injuries_observed_sum','intersection_count','nonintersection_count','intersection_share_known',
    'T1_share','T2_share','T3_share','T4_share','T5_share','fitted_conditional_mean','raw_residual','observed_to_fitted_ratio']

def main():
 assert not (D/'village_traffic_activity_integrated_long.csv').exists()
 m=load_master();master=m.set_index('village_id');long=input_csv(C/'updated_village_segment_activity_long.csv')
 assert not long.duplicated(['village_id','observation_id']).any()
 assert set(long.village_id)<=set(m.village_id)
 # Preserve values, including any existing NA, instead of inferring an unadjusted count claim.
 long['unadjusted_count_status']=np.where(long.unadjusted_count_proxy.notna(),'EXISTING_SOURCE_QUALIFIED_VALUE','NA_PRESERVED_FROM_FINAL_SOURCE_LAYER')
 long['traffic_year']=long.calendar_year;long['vehicle_type']=long.metric;long['time_window']=long.window
 long['village_accident_results_joined_to_this_table']=False
 long['not_a_segment_accident_count_or_exposure_denominator']=True
 long['original_104_flag']=long.village_id.map(master.original_104_flag)
 long['new_10_flag']=long.village_id.map(master.new_10_flag)
 long['updated_114_flag']=long.village_id.map(master.updated_114_flag)
 native_villages={}
 for row in long[['village_id','upstream_source_id','downstream_source_id']].to_dict('records'):
  for k in ['upstream_source_id','downstream_source_id']:native_villages.setdefault(row[k],set()).add(row['village_id'])
 long['shared_source_flag']=[len(native_villages[r.upstream_source_id])>1 or len(native_villages[r.downstream_source_id])>1 for r in long.itertuples()]
 long['shared_source_flag_definition']='Same canonical endpoint native source used by >1 village; version/window/mode rows not independent samples'
 excluded=read(C/'evidence/unresolved_source_exclusion_registry.json')['source_ids']
 # This additional evidence identity is inside the previously pinned full3.1C seal.
 source_seal=read(C/'output_manifest.json');exp=next(r['sha256'] for r in source_seal['files'] if r['relative_path']=='evidence/unresolved_source_exclusion_registry.json')
 assert sha(C/'evidence/unresolved_source_exclusion_registry.json')==exp
 affected=long.upstream_source_id.isin(excluded)|long.downstream_source_id.isin(excluded)
 assert long.loc[affected,'unadjusted_count_proxy'].isna().all(),'Do not silently repair unresolved source semantics'
 long['unresolved_native_source_flag']=affected
 long['native_unresolved_source_caveat']=np.where(affected,'EI022 noninteger source semantics or EI064D lane scope; unadjusted claim remains NA','Preserve original native scope/date/lane caveats')
 out('village_traffic_activity_integrated_long.csv',long)
 weighted=input_csv(V/'village_traffic_activity_proxy.csv')
 assert not weighted.duplicated(['village_id','version','calendar_year','metric','window','road_family','direction','endpoint_date_regime']).any()
 weighted['source_stage']='ATER3.1 saved strict local weighted strata; no scalar global village value'
 weighted['new_3_1C_local_weighted_values']='No published new weighted value source found;3.1C scope audit retained separately, new long values remain endpoint proxies'
 out('village_traffic_activity_local_weighted_registry.csv',weighted)
 out('updated_aggregation_scope_audit.csv',input_csv(C/'updated_village_aggregation_scope_audit.csv'))
 # No many-to-many Outcome join: exactly one row per existing unordered village pair.
 dep=input_csv(C/'updated_shared_source_dependency.csv');pool=set(m.loc[m.updated_114_flag].village_id)
 dep=dep.loc[dep.village_a.isin(pool)&dep.village_b.isin(pool)].copy();assert len(dep)==114*113//2
 for side in ['a','b']:
  for col in ['district_name','village_name']+BG:dep[side+'_'+col]=dep['village_'+side].map(master[col])
 def kinds(r):
  x=[]
  if json.loads(r['shared_logical_pairs']):x.append('SAME_LOGICAL_SOURCE_PAIR')
  if r['shared_original_directed_edge_count']>0:x.append('SAME_ORIGINAL_DIRECTED_EDGE')
  if json.loads(r['shared_endpoint_approaches']):x.append('SAME_ENDPOINT_APPROACH')
  if json.loads(r['shared_source_ids']):x.append('SAME_NATIVE_SOURCE')
  if json.loads(r['shared_road_families']):x.append('ROAD_FAMILY_NAME_ALSO_SHARED')
  return x or ['NO_DIRECT_SHARING_IDENTIFIED_IN_SAVED_REGISTRY_NOT_INDEPENDENCE']
 dep['shared_scope_types']=[kinds(r) for r in dep.to_dict('records')]
 dep['accident_background_repeated_reference_not_segment_Outcome']=True
 dep['shared_proxy_is_not_controlled_true_exposure']=True
 out('shared_corridor_background_registry.csv',dep)
 q=input_csv(C/'updated_q6_comparable_peer_registry.csv');pairs=input_csv(C/'updated_q6_unique_village_pairs.csv')
 assert len(q)==40 and len(pairs)==9
 pairs=pairs.loc[pairs.both_updated_union].copy();assert len(pairs)==8
 global_sd=m[BG].std(ddof=1);oldbins=input_csv(E/'village_environment_bin_assignments.csv')
 for side in ['a','b']:
  for col in ['district_name','village_name']+BG:pairs[side+'_'+col]=pairs['village_'+side].map(master[col])
 for col in BG:
  pairs[col+'_difference_a_minus_b']=pairs['a_'+col]-pairs['b_'+col]
  pairs[col+'_difference_city_SD_units']=(pairs['a_'+col]-pairs['b_'+col])/global_sd[col] if global_sd[col]>0 else np.nan
 pairs['not_ranked_or_matched']=True;pairs['accident_unit']='Whole-village background; not Q6-road/segment accidents'
 out('q6_village_pair_background_comparison.csv',pairs)
 longindex=long.groupby(['village_id','observation_id'],sort=False)
 windex=weighted.set_index(['village_id','version','calendar_year','metric','window','road_family','direction','endpoint_date_regime'])
 for i,r in q.iterrows():
  scope=json.loads(r.comparison_scope);version,yr,metric,window,road,direction,regime=scope
  q.loc[i,'both_updated_114']=r.village_a in pool and r.village_b in pool
  for side in ['a','b']:
   vid=r['village_'+side]
   for col in BG:q.loc[i,side+'_'+col]=master.loc[vid,col]
   oid=json.loads(r[side+'_observation_ids']);sub=long.loc[long.village_id.eq(vid)&long.observation_id.isin(oid)]
   assert set(sub.observation_id)==set(oid) and sub.version.eq(version).all()
   assert sub.calendar_year.eq(int(yr)).all() and sub.metric.eq(metric).all() and sub.window.eq(window).all()
   assert sub.road_family.eq(road).all() and sub.direction.eq(direction).all() and sub.endpoint_date_regime.eq(regime).all()
   q.loc[i,side+'_saved_endpoint_average_values']=json.dumps(sub.endpoint_average_proxy.tolist())
   q.loc[i,side+'_saved_effective_lengths_m']=json.dumps(sub.effective_length_m.tolist())
   q.loc[i,side+'_original_source_pairs']=json.dumps(sub.source_pair.tolist(),ensure_ascii=False)
   key=(vid,version,int(yr),metric,window,road,direction,regime)
   q.loc[i,side+'_saved_local_weighted_proxy']=windex.loc[key,'village_stratum_proxy'] if key in windex.index else np.nan
  q.loc[i,'Outcome_scale_warning']='Repeated village background only; not matched road accident count, causal effect or accident rate'
 out('q6_scope_level_background_registry.csv',q)
 out('q6_existing_versioned_lineage.csv',input_csv(C/'updated_q6_versioned_lineage.csv'))
 # Per existing year/window/mode the background and proxy are only contextual, not a denominator.
 compare=[]
 for (yr,metric,window),a in long.groupby(['calendar_year','metric','window'],sort=True):
  compare.append({'traffic_year':yr,'native_vehicle_metric':metric,'traffic_time_window':window,'long_rows_including_versions_villages':len(a),
   'unique_villages':a.village_id.nunique(),'annual_accident_background_available':True,
   'temporal_status':'NOT_COMPARABLE_EXACT_AM_T1_06_09' if window=='07-09' else 'LIMITED_TEMPORAL_COMPARABILITY',
   'flags':['COMPATIBLE_FOR_DESCRIPTIVE_CONTEXT','LIMITED_TEMPORAL_COMPARABILITY','LIMITED_SPATIAL_COMPARABILITY','LIMITED_VEHICLE_COMPARABILITY','SHARED_SOURCE_COMPARISON'],
   'accident_time':'T1=06-09, exact07-09 unavailable' if window=='07-09' else 'T3=17-19 label compatible; full-year incidents versus specified-date proxy',
   'vehicle_status':'UNRESOLVED existing qualified village-level first-party/all-involved aggregates not available in selected sources',
   'direction_status':'UNRESOLVED; village aggregate has no compatible traffic direction',
   'space_status':'Whole456 village incidents versus limited saved corridor edges; no road assignment',
   'dates_status':'Endpoint dates preserved; same-date not proven synchronous; not annual exposure',
   'accident_rate_qualified':False,'future_task':'ATER4 accident-road spatial matching requires separate authorization'})
 out('traffic_accident_comparability_registry.csv',compare)
 types=[('A','Model Discrepancy','All114 saved Y/mu/RawResidual/OFR and environment; qualified native long',114,'Similarity and model-mean conditions must be preregistered; no threshold, pair ranking or causal traffic effect'),
        ('B','Traffic Activity Contrast','8 existing Q6 unordered pairs,11 candidate villages,40 city scopes/88 lineage; all2025',8,'Only exact same corridor/direction/mode/window/ordered date regime; no independence or guaranteed environment similarity'),
        ('C','Shared Corridor','111 of114 Q5; complete saved source pair/edge/endpoint/native/name distinctions',111,'Shared source is not measured equal exposure; dependence and partial scopes must enter design'),
        ('D','Typical Reference','Saved full456/114 discrepancy distributions without typical threshold',114,'Typical closeness definition and reference purpose must be fixed in3.3; no best case selected')]
 out('case_type_feasibility_registry.csv',[{'type':t,'question':q,'available_inputs':inp,'available_context_units':n,'limitations':lim,
   'ready_for_design_review':True,'final_case_selected':False,'future_rules':'Predefine environment/model/proxy compatibility, pairing scope and comparison purpose; no posthoc weights'} for t,q,inp,n,lim in types])
 out('ater_3_3_input_readiness_registry.csv',[{'component':name,'status':status,'evidence':ev,'remaining_need':need,'execute3_3_now':False} for name,status,ev,need in [
  ('456/114 population','CONFIRMED','Master1row/village, original104/new10 preserved','Researcher accepts support-domain and dependence limits'),
  ('Original PPML conditional means','CONFIRMED','C7B-Y1-JF saved456 predictions/design replay','No new model or causal residual interpretation'),
  ('Q6 backgrounds','CONFIRMED','8 poolpairs,40 original scopes/88 lineage retained','Predefine pair compatibility; none ranked'),
  ('Shared corridor contexts','PARTIAL','6441 poolpair backgrounds, saved direct source distinctions','Specify comparison scope/dependence design'),
  ('ExactAM07-09 incidents','UNRESOLVED','T1 only06-09','Later separately authorized aggregate preparation if needed'),
  ('Vehicle-specific incident backgrounds','UNRESOLVED','No qualified aggregate in selected original source set','Later source-definition audit; first party differs from all involved'),
  ('Road-segment accidents/exposure rates','NOT_COMPARABLE','No new incident-road matching; native action proxy not traffic denominator','ATER4 separate authorization; no AADT/VKT/exposure'),
  ('New3.1C local weighted scalar by stratum','PARTIAL','Endpoint proxies and2716 saved ambiguity-scope audits; no saved new stratum value table','Do not fabricate local weighted values or single-village score')]])
 save(D/'evidence/traffic_context_checkpoint.json',{'created':now(),'long_rows':len(long),'long_unique_villages':long.village_id.nunique(),
  'qualified_source_values_not_changed':True,'unadjusted_nonmissing_rows':int(long.unadjusted_count_proxy.notna().sum()),
  'unresolved_source_rows':int(affected.sum()),'saved_local_weighted_rows':len(weighted),'q6_city_scopes':40,'q6_pool_pairs':8,
  'pool_pair_backgrounds':len(dep),'accident_join_in_long':False,'no_new_traffic_qualification':True})
 print(read(D/'evidence/traffic_context_checkpoint.json'))

if __name__=='__main__':main()
