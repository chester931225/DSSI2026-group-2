"""Additional saved-scope and missing-data documentation; no new source qualification."""
from common import *
from describe import ENV

def main():
 m=load_master();bins=pd.read_csv(D/'village_common_quantile_assignments.csv',dtype={'village_id':str}).set_index('village_id')
 pairs=pd.read_csv(D/'q6_village_pair_background_comparison.csv',dtype={'village_a':str,'village_b':str})
 rr=[]
 for p in pairs.to_dict('records'):
  for col in ENV:
   x=bins.loc[p['village_a'],col+'_common_bin'];y=bins.loc[p['village_b'],col+'_common_bin']
   rr.append({'village_a':p['village_a'],'village_b':p['village_b'],'variable':col,'a_full_city_bin':x,'b_full_city_bin':y,
              'same_bin':x==y,'same_bin_is_not_matching_or_independence':True})
 out('q6_pair_environment_common_quantiles.csv',rr)
 long=pd.read_csv(D/'village_traffic_activity_integrated_long.csv',dtype={'village_id':str})
 ids=read(C/'evidence/unresolved_source_exclusion_registry.json')['source_ids']
 caveats=input_csv(C/'native_source_semantic_caveats.csv')
 out('native_proxy_semantic_use_registry.csv',[{'canonical_source_id':source,'final_long_rows_using_source':int((long.upstream_source_id.eq(source)|long.downstream_source_id.eq(source)).sum()),
    'unadjusted_claim_permitted':False,'source_values_preserved_locally':True,
    'reason':'EI064D lane-scope unresolved' if source in set(caveats.canonical_source_id) else 'EI022 noninteger native saved-value semantics unresolved',
    'not_used_in_Q6':True,'qualification_not_changed':True} for source in ids])
 out('saved_lane_scope_caveats.csv',caveats)
 calendar=input_csv(F/'taipei_temporal_accident_burden/chapter7_calendar_day_contract.csv')
 out('saved_calendar_observation_contract.csv',calendar)
 issues=[('LABEL','PARTIAL','Same fixed ID6300700015 labelled糖廍里 in original formal and糖蔀里 in traffic source','Both labels retained, ID-only join; no upstream spelling rewrite'),
 ('AM','UNRESOLVED','Saved T1 covers06-09, trafficAM07-09; exact07-09 aggregate not present in selected qualified sources','No2/3 scaling, no event reclassification; later authorization if needed'),
 ('VEHICLE','UNRESOLVED','No qualified first-party versus all-involved village vehicle aggregate in selected original formal source set','All5 requested vehicle fields NA; do not infer involvement from native traffic modes'),
 ('SPATIAL','NOT_COMPARABLE','Whole-village annual/two-year incidents versus local specified-day traffic actions','Context only; road matching deferred toATER4'),
 ('DATES','PARTIAL','Original endpoint dates retained; even equal dates not proven synchronous','No temporal denominator or annual exposure'),
 ('MODEL','PARTIAL','Existing core in-sample conditional means support descriptive gaps','No causal residual explanation, newfit, significance, outlier or typical threshold; spatial/temporalOrange retained'),
 ('EI022','UNRESOLVED','Two2025A motorcycle source IDs have fractional saved values with unresolved adjustment semantics','Preserve values/warnings, unadjusted_count_proxyNA; no rounding orPCU reconstruction'),
 ('EI064D','UNRESOLVED','Two2024D motorcycle source IDs include motorcycle special-lane scope','No cross-station ordinary-general claim; unadjustedNA and source values retained'),
 ('WEIGHTED_C','PARTIAL','3.1C saved2716 ambiguity audits but no new local weighted scalar source table found','Reuse3.1 saved2580 strata; C new rows retain endpoint means only, no new weighting or village composite'),
 ('Q6','PARTIAL','Eight candidatepairs/11villages;40city scopes/88lineage only2025 threecorridors','No independence, environmental similarity or suitable final pair guaranteed'),
 ('SHARED','PARTIAL','111/114Q5; source/edge/endpoint/native/name sharing differs','No effective sample size, true-exposure control or independent flow claim'),
 ('SUPPORT','PARTIAL','114 candidates across12districts remain purposive, highRD and limited extreme area/RD support','Describe fixed support; no renewed expansion'),
 ('ORIGINAL_CASES','CONFIRMED_LIMITATION','Original four Unit7.6 cases none has accepted traffic proxy in114','Do not expand roads or assume new traffic evidence'),
 ('GIT','PENDING_STUDENT','New3.2 outputs isolated in ignoredtemp; no formal copy orGitwrite','Only proposal;3.2A and manual studentGit after review'),
 ('FULLFLOW','NOT_QUALIFIED','Full directional totals qualified0; actual monitored length and annual exposureNA','NoAADT/VKT/accident rate')]
 out('unresolved_issue_registry.csv',[{'issue_id':i,'status':s,'finding':f,'handling':h,'new_qualification_or_case_selected':False} for i,s,f,h in issues])
 # Explicit source-field/use and missingness dictionary for all main handoff tables.
 tables=['village_master_456.csv','village_year_accident_background.csv','village_time_location_accident_background.csv',
         'village_vehicle_accident_background.csv','village_traffic_activity_integrated_long.csv','village_model_fitted_residual_registry.csv',
         'village_traffic_activity_local_weighted_registry.csv','q6_scope_level_background_registry.csv']
 dictionary=[]
 for name in tables:
  a=pd.read_csv(D/name,low_memory=False)
  for col in a:
   unit='Source-defined metadata/flag; see Protocol and producing code'
   if col in ['observed_accident_count','accidents_2024','accidents_2025','intersection_count','nonintersection_count','location_unknown_count','T1','T2','T3','T4','T5','WD','WE']:unit='Observed village accident events, not road-segment counts or exposure rates'
   elif 'injuries_observed' in col:unit='Observed injury-person instances, not deduplicated people'
   elif 'length' in col or col.endswith('_m'):unit='Saved geometric meters unless name explicitly km; not monitored road length'
   elif col in ['endpoint_average_proxy','upstream_count','downstream_count','unadjusted_count_proxy','village_stratum_proxy']:unit='Specified-date two-hour native lane/straight/vehicle action-event proxy; unresolved unadjusted values remainNA'
   elif col in ['raw_residual','absolute_residual','fitted_conditional_mean']:unit='Accident-event scale, saved core conditional mean or arithmetic difference; not causal/excess risk'
   elif col=='observed_to_fitted_ratio':unit='Y/mu, mu>0 only; descriptive ratio, no exposure denominator'
   dictionary.append({'table':name,'column':col,'dtype':str(a[col].dtype),'rows':len(a),'nonmissing':int(a[col].notna().sum()),'missing':int(a[col].isna().sum()),
    'unit_and_scope':unit,'join_key':'village_id, plus exact year/road/segment/direction/mode/window/date-regime for traffic strata',
    'source_binding':'source_input_pins.json + original source column names / code/integrate.py or traffic_context.py',
    'missingness':'NA preserved; no unknown-to-zero; unqualified/not available is not zero activity',
    'flags_and_histories':'Original104/new10/updated114 and original/updatedQ preserved; legacy3.1 snapshot fields not substituted'})
 out('integration_data_dictionary.csv',dictionary)
 save(D/'evidence/supplement_checkpoint.json',{'created':now(),'dictionary_rows':len(dictionary),'all_missing_vehicle_fields_explicit':True,
   'original_source_village_label_discrepancies':1,'no_new_weighted_estimates_or_source_qualification':True})
 print('Saved supplemental dictionary, original scope flags and missing-data limits')

if __name__=='__main__':main()
