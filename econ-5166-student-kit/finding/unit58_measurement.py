"""Finite-population measurement/denominator checks; no cross-dataset association."""
import sys
import numpy as np
import pandas as pd
from unit58_control import ROOT,OUT,DATA,U57,read,save,sha,checkpoint
sys.path.insert(0,str(ROOT/'data/code'))
from unit58_association_preparation import csv,FAMILIES
def load():return {p:csv(DATA/f'taipei_association_{p}.csv',read(DATA/f'taipei_association_{p}_schema.json')) for p in ['pooled','annual']}
def close(a,b):return bool(np.allclose(np.asarray(a,dtype=float),np.asarray(b,dtype=float),rtol=1e-10,atol=1e-10,equal_nan=True))
def run():
    frames=load();p=frames['pooled'].set_index('village_id');a=frames['annual'];den=[];closure=[];recon=[]
    ratios=[n for n in p if n.endswith('_ratio') and n.removesuffix('_ratio')+'_numerator' in p]
    for period,d in frames.items():
        for n in ratios:
            stem=n.removesuffix('_ratio');num=d[stem+'_numerator'];dd=d[stem+'_denominator'];v=d[n]
            assert ((num>=0)&(num<=dd)).all()
            assert close(v,num/dd.where(dd>0))
            assert v[dd.eq(0)].isna().all()
            den.append({'period':period,'variable':n,'numerator':stem+'_numerator','denominator':stem+'_denominator','rows':len(d),'valid_ratio_N':int(v.notna().sum()),'zero_denominator_N':int(dd.eq(0).sum()),'min_N':int(dd.min()),'median_N':float(dd.median()),'max_N':int(dd.max()),'city_numerator':int(num.sum()),'city_denominator':int(dd.sum()),'ratio_contract':'T/N; N=0 -> NA; original per-feature effective N'})
        for fam,k in FAMILIES.items():
            counts=d[[f'{fam}_{i}_count' for i in range(k)]].to_numpy(dtype=float);raw=d[[f'{fam}_{i}_raw' for i in range(k)]].to_numpy(dtype=float);n=d[fam+'_n'].to_numpy(dtype=float)
            assert close(counts.sum(axis=1),n)
            assert close(raw,counts/np.where(n>0,n,np.nan)[:,None])
            closure.append({'period':period,'family':fam,'rows':len(d),'valid_N':int((n>0).sum()),'zero_denominator_rows':int((n==0).sum()),'city_effective_accidents':int(n.sum()),'max_closure_error':float(np.nanmax(abs(np.nansum(raw,axis=1)[n>0]-1))),'NA_at_N0':bool(np.isnan(raw[n==0]).all()),'counts_sum_N':True})
        joint=d[[f'TC20_{i}_count' for i in range(20)]].to_numpy(dtype=float).reshape(-1,5,4)
        c4=d[[f'C4_{i}_count' for i in range(4)]].to_numpy(dtype=float)
        assert close(joint.sum(axis=1),c4)
        tcl=d[[f'TCL40_{i}_count' for i in range(40)]].to_numpy(dtype=float).reshape(-1,5,4,2)
        assert close(tcl.sum(axis=3),joint)
        assert close(tcl.sum(axis=2).reshape(-1,10),d[[f'TL10_{i}_count' for i in range(10)]])
        assert close(tcl.sum(axis=1).reshape(-1,8),d[[f'CL8_{i}_count' for i in range(8)]])
        for g in ['elderly','children']:
            assert close(d[g+'_ratio'],d[g+'_ratio_numerator']/d[g+'_ratio_denominator'])
        assert close(d.population_density,d.mean_monthly_population/d.fixed_village_area_km2)
        assert close(d.osm_road_density,d.osm_road_length_km/d.fixed_village_area_km2)
        assert close(d.osm_major_road_ratio,d.osm_major_road_length_km/d.osm_road_length_km)
        assert close(d.mean_injuries_per_accident,d.injuries_observed_sum/d.injuries_valid_accident_count.where(d.injuries_valid_accident_count>0))
        assert close(d.mean_annual_observed_accidents_per_fixed_km2,d.observed_accident_count/(d.period_years*d.fixed_village_area_km2))
    for n in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count']+[f'{n.removesuffix("_ratio")}_{suffix}' for n in ratios for suffix in ['numerator','denominator']]+[f'{fam}_{j}_count' for fam,k in FAMILIES.items() for j in range(k)]+[f'{fam}_n' for fam in FAMILIES]:
        total=a.groupby('village_id')[n].sum(min_count=1).reindex(p.index)
        assert close(total,p[n]),n
        recon.append({'measurement':n,'2024':float(a.loc[a.year.eq(2024),n].sum()),'2025':float(a.loc[a.year.eq(2025),n].sum()),'Pooled':float(p[n].sum()),'max_per_village_sum_error':float(abs(total-p[n]).max()),'validation':'Pass'})
    popmap={'total_population_month_sum':'pooled_total_population_month_sum','elderly_population_month_sum':'pooled_elderly_population_month_sum','children_population_month_sum':'pooled_children_population_month_sum'}
    for an,pn in popmap.items():assert close(a.groupby('village_id')[an].sum().reindex(p.index),p[pn])
    assert close(p.mean_monthly_population,p.pooled_total_population_month_sum/24)
    assert close(a.mean_monthly_population,a.total_population_month_sum/12)
    pd.DataFrame(den).to_csv(OUT/'accident_denominator_registry.csv',index=False,encoding='utf-8-sig')
    save('composition_closure_audit.json',{'families':closure,'TC20_collision_marginal_matches_C4':True,'TCL40_all_pair_margins_match':True,'TC20_time_vs_T5':'Different collision-valid denominator (44197 versus44212); do not force common-denominator equality','A8':'Overlapping marginal features; not an eight-category multinomial','fit_calls':0})
    save('pooled_annual_reconciliation.json',{'measurements':recon,'population_person_month_sums_reconcile':True,'population_mean_denominators':{'2024':12,'2025':12,'Pooled':24},'ratios':'Sum numerators / sum effective denominators, never mean annual ratios','zero_accident_2025':a.loc[a.year.eq(2025)&a.observed_accident_count.eq(0),['village_id','standard_village_name','observed_accident_count']].to_dict('records'),'fixed_area_km2_sum':float(p.fixed_village_area_km2.sum()),'source_count_semantics':'first-party records under original S0; no official unique accident ID; missing casualty distinct from zero'})
    popschema=read(ROOT/'data/processed/taipei_dataset_b1_pooled_schema.json')
    save('population_measurement_contract.json',{'original_schema_path':'data/processed/taipei_dataset_b1_pooled_schema.json','sha256':sha(ROOT/'data/processed/taipei_dataset_b1_pooled_schema.json'),'raw_contract':popschema['raw_contract'],'age_groups':popschema['age_groups'],'pooling':popschema['pooling'],'verified':'Annual12/Pooled24 person-month means; age person-month ratios; fixed area density','limitations':popschema['limitations'],'no_imputation':True,'denominator_original':True})
    b3schema=read(ROOT/'data/processed/taipei_dataset_b3_schema.json')
    save('road_network_measurement_contract.json',{'original_schema_path':'data/processed/taipei_dataset_b3_schema.json','sha256':sha(ROOT/'data/processed/taipei_dataset_b3_schema.json'),'length_fields':['osm_road_length_m','osm_road_length_km','osm_major_road_length_m','osm_major_road_length_km'],'formula':'road density=L/A; major share=Lmajor/L','unit_conversion':'1000 m =1 km; 1e6m² =1km²','major_subset':bool((p.osm_major_road_length_m<=p.osm_road_length_m+1e-8).all()),'positive_total_length':bool((p.osm_road_length_m>0).all()),'major_zero_villages':int(p.osm_major_road_length_m.eq(0).sum()),'snapshot':p.osm_snapshot_time.unique().tolist(),'source_metadata':b3schema.get('source_metadata',{}),'limitations':'OSM line representation and original six major classes, no traffic flow, speed, capacity or VKT; fixed snapshot repeated, not annual observations.'})
    save('accident_burden_measurement_contract.json',{'counts':[r for r in recon if r['measurement'] in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count']],'J':'Known valid injury partial sum; not distinct injured people','valid_N':'44211, one missing injury among44212; not total accidents','mean':'J/N_valid, not J/N_all','density':'N/(t × original fixed area), t=1 annual/2 pooled; aggregate and equal-village differ','deaths':'Original source and2–30d scopes separate, never add; not normalized severity','historical_density':'Original historical area-time separate; applicability flags retained','R20':'Original include all; alternate removes explicitly True only, Unknown retained','area':'EPSG3826 frozen original geometry area, not source AREA; no repair/GIS','actual_research_fits':0})
    checkpoint('06_measurement_audit',['shared denominators and scale','methods','verification','handoff'])
    shared=[{'variables':'population_density; osm_road_density; observed accident density; facilities area densities','numerators':'P;L;N;facility count/area','denominator':'fixed area A (and t for annualized accident density)','potential_issue':'Common 1/A can induce mathematical association; offset constrains coefficient and does not remove all coupling.','action':'Audit original counts, area and estimand before model; no observed correlation computed'}, {'variables':'elderly_ratio;children_ratio','numerators':'age-group person-month stocks','denominator':'total person-month stock','potential_issue':'Shared population, disjoint age categories and omitted middle-age composition; do not include a full closed set with intercept.'}, {'variables':'A marginal accident ratios','numerators':'feature true counts','denominator':'feature-specific valid N','potential_issue':'Some share N; overlap and missingness mean not a single composition.'}, {'variables':'T5;T24;C4;TC20','numerators':'mutually exclusive category counts','denominator':'own valid accident N','potential_issue':'Closure; reference category / reduced dimension required; empirical zeros not structural zeros.'}, {'variables':'injuries_observed_sum;mean_injuries_per_accident','numerators':'J','denominator':'N_valid','potential_issue':'J=N_valid × mean injury; burden outcomes dependent and share accident source.'}, {'variables':'osm_major_road_ratio;osm_road_density','numerators':'Lmajor;L','denominator':'L;A','potential_issue':'Nested road numerator and shared L; not interchangeable flow exposure.'}]
    save('shared_denominator_registry.json',{'groups':shared,'actual_correlation_or_VIF':False,'formal_remedy_selected':False})
    raw=['mean_monthly_population','elderly_ratio_numerator','elderly_ratio_denominator','children_ratio_numerator','children_ratio_denominator','osm_road_length_km','osm_major_road_length_km','fixed_village_area_km2','observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','period_years']
    save('original_scale_availability.json',{'fields':[{'field':n,'pooled_valid_N':int(p[n].notna().sum()),'annual_valid_N':int(a[n].notna().sum()),'original_not_reverse_from_rounded':True} for n in raw],'original_population_person_month_fields':popmap,'new_substantive_proxies':0})
    offsets=[]
    for period,d in frames.items():
        for name,v,outcome,unit in [('area_time',d.fixed_village_area_km2*d.period_years,'observed_accident_count','year×km²'),('valid_accidents',d.injuries_valid_accident_count,'injuries_observed_sum','valid accident'),('time',d.period_years,'observed_accident_count / injuries_observed_sum','year')]:
            ok=v.notna()&(v>0)
            offsets.append({'period':period,'offset_candidate':name,'compatible_numerator':outcome,'exposure_unit':unit,'eligible_N':int(ok.sum()),'zero_N':int(v.eq(0).sum()),'missing_N':int(v.isna().sum()),'negative_N':int(v.lt(0).sum()),'log_min':float(np.log(v[ok]).min()),'log_max':float(np.log(v[ok]).max()),'formula':'log(original positive input); N0 never assigned log0','approved':False,'meaning':'Area exposure describes spatial concentration; valid accidents describe injury per recorded valid accident, neither traffic exposure.'})
    save('offset_readiness_registry.json',{'candidates':offsets,'road_length_offset':'Further conceptual validation; not selected','unit_coefficient_assumption_approved':False,'models_fit':0})
    scales=[]
    for c in read(DATA/'taipei_association_pooled_schema.json')['columns']:
        scales.append({'variable':c['name'],'stored_unit':c.get('unit'),'stored_definition':c.get('definition'),'display_candidate':'×100 percent; differences in pp' if c.get('unit')=='fraction' else c.get('unit'),'numerical_transformation_performed':False,'possible_model_scaling':'population per10000; major per0.10 are display/model candidates only' if c['name'] in ['population_density','osm_major_road_ratio'] else 'Original scale retained','model_scaling_approved':False})
    save('association_variable_scale_registry.json',{'variables':scales,'no_standardization_or_smoothing':True,'A1morning':'07–09','T5morning':'06–09; distinct existing definitions, never silently equate'})
    quality=[]
    for period,d in frames.items():
        for n in d:
            quality.append({'period':period,'variable':n,'N':len(d),'valid_N':int(d[n].notna().sum()),'missing_N':int(d[n].isna().sum()),'observed_zero_N':int(d[n].eq(0).sum()) if pd.api.types.is_numeric_dtype(d[n]) else None,'dtype':str(d[n].dtype)})
    save('association_data_quality_registry.json',{'columns':quality,'global_complete_case_filter':False,'lowN_exclusion':False,'B2_coverage_exclusion':False,'widthNA_exclusion':False,'three_widthNA_preserved':True,'2025_zero_accident_village_retained':True,'environment_annual':'B1 annual genuine; B2/B3 fixed flags preserved; MRT2026 late; no temporal interpolation'})
    sources=[]
    for fam,paths,period,lim,role in [('A/C',['taipei_dataset_a_annual','taipei_dataset_c_annual'],'2024–2025','Original first-party record contract; source injury missing, deaths distinct, R20 uncertainties','raw outcomes/counts'),('B1',['taipei_dataset_b1_annual'],'2024–2025 monthly stocks','Registered population not flow/exposure; geographic/time changes retained','3 core candidates'),('B2',['taipei_dataset_b2'],'Fixed zoning source; legal historical applicability unknown','GradeB3826, Q93.6225km², no whole-city full composition; U53A pilot not substituted','limited supplement'),('B3',['taipei_dataset_b3'],'OSM2025-01-01; crosswalk package2024; signal filename2023; width resource mixed; MRT2026','Metadata release/package/acquisition not observation date; no complete traffic exposure','2 core plus conditional facilities'),('U57',['unit57_village_feature_counts'],'Pooled and2024/2025','Finite count and sparse zeros; full original categories, time ≠ travel purpose','complete composition candidates')]:
        sources.append({'family':fam,'paths':[f'data/processed/{q}.csv' for q in paths],'measurement_period':period,'publication_update_acquisition':'See exact source schema/metadata; do not conflate with observation','role':role,'main_limitation':lim,'availability':'Available locally under original licensing / fixed ZIP limitations','annual':'B2/B3 only repeated snapshot' if fam in ['B2','B3'] else 'Available','default_model_inclusion':False})
    save('association_source_suitability_registry.json',{'sources':sources,'B3_exact_date_fields':{n:p[n].dropna().unique().tolist() for n in ['osm_snapshot_time','signal_filename_date','signal_observation_date_status','crosswalk_packaging_date','road_width_resource_date','mrt_snapshot_date']},'B2_exact_date_fields':{n:p[n].dropna().unique().tolist() for n in ['snapshot_source_description','snapshot_resource_version','source_dbf_header_date','legal_snapshot_effective_date']},'new_acquisition':False,'license':'Original permissions remain; public site does not authorize restricted vector redistribution'})
    save('missing_research_inputs.json',{'unavailable':['traffic flow','VKT','pedestrian flow','measured speed','independent full-area speed-limit inventory','activity population','employment','complete year-matched actual land use','true traffic exposure'],'not_invented_or_downloaded':True,'existing_first_party_speed_field':'Retained source contextual field by reference; cannot become an all-village road speed limit proxy','blocking_for':'exposure-risk / causal interpretations; not needed to describe original data or design conditional associations','land_use_C':'Blocked acquisition/year/rights; no application/payment'})
    paths=['data/processed/taipei_final_analytical_annual.csv','data/processed/taipei_final_analytical_pooled.csv','finding/assets/taipei_external_comparison_robustness/robustness_case_registry.json','finding/assets/taipei_clustering_design_reassessment/candidate_feature_denominator_registry.csv']
    save('association_sensitivity_source_registry.json',{'references':[{'path':q,'sha256':sha(ROOT/q)} for q in paths],'S0_S3':'Final long tables preserve each original assignment/boundary specification; same villages, not independent replicates','R20':'Existing excluded_ fields; remove True only; unknown retained','low_count':'Existing flags thresholds5/10/20/30/50; no threshold adopted','B2':'Existing coverage50/70/80/90/95/99 and original L/U; do not select by larger effect','U57':'Only S0 feature counts; S1/S2/S3 full joint not constructed, unavailable until separately scoped','historical_area':'Existing applicability flags separate from fixed area','additional_GIS_or_cluster_fit':False})
    other_audit()
    checkpoint('07_shared_scale_audit',['methods','descriptive integration','verification','handoff'])
def other_audit():
    source='data/temp/unit57/unit57_accident_events.csv.gz';h='800decc5ac7bbc7be46c493328a92fce93c5c55ab2e65f64041bbaa4b9480dd8';assert sha(ROOT/source)==h
    e=pd.read_csv(ROOT/source,usecols=['source_year','accident_type_code','C4_bin'])
    labels=read(ROOT/'data/processed/taipei_crashes_2024_2025_standardized_schema.json')['reference_codebooks']['accident_type']['labels']
    rows=[]
    for period,q in [('Pooled',e),('2024',e[e.source_year.eq(2024)]),('2025',e[e.source_year.eq(2025)])]:
        other=q[q.C4_bin.eq(3)];valid=q.C4_bin.notna().sum()
        for code,n in other.accident_type_code.value_counts().items():
            code=str(int(code));assert code not in [str(i) for i in range(1,10)]+['13','16'];assert code in labels
            rows.append({'period':period,'original_code':code,'official_label_from_saved_codebook':labels[code],'count':int(n),'share_of_Other':n/len(other),'share_of_all_known_valid':n/valid,'label_evidence':'data/processed/taipei_crashes_2024_2025_standardized_schema.json reference_codebooks.accident_type; saved official PDF p1 section15','definition_changed':False,'new_split_variable_created':False})
    pd.DataFrame(rows).to_csv(OUT/'c4_other_collision_audit.csv',index=False,encoding='utf-8-sig')
    save('c4_other_audit_evidence.json',{'source_local_restricted':source,'sha256':h,'missing_unknown_not_Other':15,'C4_definition':'13 rear,16 side,1–9 pedestrian proxy, other known valid; unchanged','no_C5_C6_created':True})
if __name__=='__main__':run();print('Measurement / composition / scale audits passed')
