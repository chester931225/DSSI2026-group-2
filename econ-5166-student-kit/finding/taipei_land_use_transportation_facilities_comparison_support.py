"""Unit 5.3: frozen-classification descriptive supplementary comparison.

No model fitting, hypothesis tests, GMM external weighting, or new GIS processing.
Original B2 identification intervals are conditional bounds, never confidence intervals.
"""
from pathlib import Path
import json, sys, platform
import numpy as np
import pandas as pd
import validate_taipei_land_facilities_execution as gate
import taipei_population_road_network_comparison_support as prior

OUT=gate.OUT; V=gate.VARS; Z=V[:5]; T=V[5:]; P52=prior.OUT; P47=prior.P47; P51=prior.P51
clean=prior.clean; describe=prior.describe; contrast=prior.contrast
ZH=dict(zip(V,['住宅分區觀測比例','商業分區觀測比例','工業分區觀測比例','教育分區觀測比例','公園綠地分區觀測比例','號誌觀測位置密度','行穿道觀測面積比例','已註記道路寬度中位數','捷運500m緩衝區覆蓋','捷運出入口密度']))
MULT={v:100 if v in Z or v in ['crosswalk_area_ratio','mrt_entrance_buffer_500m_ratio'] else 1 for v in V}
UNIT=dict(zip(V,['%']*5+['位置/km²','%','m','%','出入口/km²']))
DATES=dict(zip(V,['2025-01說明／2026-04-09資源；法定生效年未確認']*5+['檔名20230706／資源2025-07-15；觀測日未確認','封裝2024-07-12／資源2026-03-19','ZIP2023-12-28／XML2021／資源2026-06-17','快照2026-08-04','快照2026-08-04']))
LIMIT=dict(zip(V,['已識別分區/完整里面積；非實際活動，Grade B工作幾何，觀測零非確認無分區']*5+['去重觀測位置非實體路口；快照時點未確認','六明示圖層有效面聯集，非行人流量／安全','註記樣本按唯一中點，非全道路或長度加權路寬','2026現況直線緩衝，非已驗證2024–2025環境或步行可達','2026出入口非站數、旅次或已驗證事故前環境']))
BASE=['specification','village_id','period','district_name','standard_village_name','fixed_village_area_km2','fixed_village_area_m2']
QUALITY=['candidate_zoning_area_m2','candidate_zoning_coverage_share','classified_candidate_coverage_share','identified_zoning_area_m2','identified_zoning_coverage_share','uncertain_union_area_m2','uncertain_union_share','unclassified_coverage_share','geometry_sensitive_coverage_share','non_zoning_boundary_area_m2','non_zoning_boundary_share','core_five_identified_area_m2','core_five_identified_share','other_noncore_identified_area_m2','other_noncore_identified_share','identified_uncertain_overlap_m2','quality_share_roundoff_flag','quality_share_roundoff_max_excess_m2','coverage_ratio_roundoff_flag','coverage_ratio_max_excess_m2']+['coverage_ge_'+str(q) for q in [50,70,80,90,95,99]]
FAC=['signal_filename_date','signal_observation_date_status','crosswalk_packaging_date','mrt_snapshot_date','mrt_pre_accident_environment_verified','observed_unique_signal_location_count','observed_signal_record_count','signal_same_coordinate_record_count','signal_source_district_conflict_record_count','signal_source_district_unknown_record_count','observed_crosswalk_area_m2','annotated_road_width_sample_count','annotated_road_width_no_valid_samples','observed_mrt_entrance_count','mrt_entrance_buffer_500m_area_m2','mrt_entrance_buffer_500m_crossborder_extra_area_m2']+[v+s for v in T for s in ['_readiness_status','_value_state']]
BOUND=[v.replace('_observed_share','')+s for v in Z for s in ['_identified_area_m2','_conditional_lower_bound','_conditional_upper_bound','_conditional_bound_width']]

def save(root,name,obj):
    (root/OUT/name).write_text(json.dumps(clean(obj),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8',newline='\n')

def read(root,name):return gate.read(root/OUT/name)

def check_bounds(x,l,u,w):
    x,l,u,w=[np.asarray(y,dtype=float) for y in [x,l,u,w]]
    ok=np.isfinite(x)&np.isfinite(l)&np.isfinite(u)&np.isfinite(w)
    gate.require(np.all((x[ok]>=0)&(x[ok]<=1)&(l[ok]>=0)&(u[ok]<=1)&(u[ok]>=l[ok])),'Illegal proportion/bounds')
    gate.require(np.allclose(w[ok],u[ok]-l[ok],atol=1e-12),'Illegal bound width')

def load(root,check_sources=True):
    gate.authorize(root)
    if check_sources:gate.verify_sources(root)
    path=root/'data/processed/taipei_final_analytical_pooled.csv'
    header=pd.read_csv(path,nrows=0).columns
    # Only explicit approved variables, original bounds, and relevant quality metadata.
    cols=list(dict.fromkeys(BASE+V+QUALITY+BOUND+[c for c in FAC if c in header]))
    f=pd.read_csv(path,usecols=cols,dtype={'village_id':str},na_values=['__MISSING__'])
    f=f.loc[f.specification.eq('S0')].copy()
    labels=pd.read_csv(root/P47/'final_pooled_cluster_assignments.csv',usecols=prior.LABELCOLS,dtype={'village_id':str,'district_id':str})
    gate.require(len(f)==456 and f.village_id.is_unique and labels.village_id.is_unique,'Unique456 skeleton')
    f=f.merge(labels,on='village_id',how='outer',validate='one_to_one',indicator=True)
    gate.require(f['_merge'].eq('both').all(),'Every key matches');f=f.drop(columns='_merge').sort_values('village_id').reset_index(drop=True)
    models=gate.read(root/P47/'final_cluster_model_registry.json')['models'];names=gate.read(root/P47/'final_cluster_naming_proposals.json')
    for mid,col in [('A-M03-K3','primary_label'),('A-M04-K2','comparison_label')]:
        m=models[mid];gate.require(m['model_fingerprint']==gate.MODEL_FP[mid],'Frozen model fingerprint')
        lookup=dict(zip(m['fitting_village_ids'],m['original_labels']))
        gate.require(f[col].tolist()==[lookup[i] for i in f.village_id],'Original labels')
        f[col.replace('_label','_name')]=f[col].map({x['original_label']:x['zh'] for x in names[mid]})
    for v in V:
        ok=np.isfinite(f[v])&f.fixed_village_area_m2.gt(0)
        if v=='median_annotated_road_width':ok &= f.annotated_road_width_sample_count.gt(0)&~f.annotated_road_width_no_valid_samples
        f['eligible_'+v]=ok
    gate.require(f.village_id.str.fullmatch(r'\d{10}').all() and f.village_id.eq('6300700015').sum()==1,'IDs and Tangbu')
    return f

def bounds(f):
    groups=[];pairs=[]
    for role,col,ks,comparisons in [('primary','primary_label',range(3),prior.PAIRS),('comparison','comparison_label',range(2),[(1,0)])]:
        for v in Z:
            stem=v.replace('_observed_share','');l=stem+'_conditional_lower_bound';u=stem+'_conditional_upper_bound';w=stem+'_conditional_bound_width'
            valid=f['eligible_'+v]&np.isfinite(f[l])&np.isfinite(f[u])&np.isfinite(f[w])
            for k in ks:
                g=f.loc[valid&f[col].eq(k)];n=len(g)
                groups.append({'model_role':role,'variable':v,'cluster':k,'total_n':int(f[col].eq(k).sum()),'eligible_n':n,'observed_mean':g[v].mean(),'lower_bound':g[l].mean(),'upper_bound':g[u].mean(),'width':g[w].mean(),'same_valid_set':True,'reason':None if n else 'no_joint_valid_bounds'})
            for a,b in comparisons:
                ga=next(x for x in groups if x['model_role']==role and x['variable']==v and x['cluster']==a);gb=next(x for x in groups if x['model_role']==role and x['variable']==v and x['cluster']==b)
                lo=ga['lower_bound']-gb['upper_bound'];hi=ga['upper_bound']-gb['lower_bound']
                direction='positive' if lo>0 else 'negative' if hi<0 else 'not_identified'
                pairs.append({'model_role':role,'variable':v,'comparison':f'{a}-{b}','n_a':ga['eligible_n'],'n_b':gb['eligible_n'],'observed_difference':ga['observed_mean']-gb['observed_mean'],'lower_bound':lo,'upper_bound':hi,'width':hi-lo,'direction_identifiable':direction,'conditional_not_CI':True})
    return pd.DataFrame(groups),pd.DataFrame(pairs)

def source_verify(f):
    checks={};area=f.fixed_village_area_m2.to_numpy()
    for v in Z:
        s=v.replace('_observed_share','');x=f[v].to_numpy();l=f[s+'_conditional_lower_bound'].to_numpy();u=f[s+'_conditional_upper_bound'].to_numpy();w=f[s+'_conditional_bound_width'].to_numpy()
        checks[v]={'observed_formula_max_error':np.nanmax(abs(x-f[s+'_identified_area_m2']/area)),'lower_max_error':np.nanmax(abs(l-x)),'upper_max_error':np.nanmax(abs(u-np.minimum(1,x+f.uncertain_union_area_m2/area))),'width_max_error':np.nanmax(abs(w-(u-l)))}
        gate.require(all(z<1e-10 for z in checks[v].values()),'Original bounds formulas')
        check_bounds(x,l,u,w)
    for name,num,den in [('identified_zoning_coverage_share','identified_zoning_area_m2','fixed_village_area_m2'),('uncertain_union_share','uncertain_union_area_m2','fixed_village_area_m2'),('observed_signal_location_density','observed_unique_signal_location_count','fixed_village_area_km2'),('crosswalk_area_ratio','observed_crosswalk_area_m2','fixed_village_area_m2'),('mrt_entrance_density','observed_mrt_entrance_count','fixed_village_area_km2'),('mrt_entrance_buffer_500m_ratio','mrt_entrance_buffer_500m_area_m2','fixed_village_area_m2')]:
        e=np.nanmax(abs(f[name]-f[num]/f[den]));gate.require(e<1e-9,'Formula '+name);checks[name]={'max_error':e}
    checks['roundoff']={c:{'max':f[c].max(),'exceed_one':int(f[c].gt(1).sum())} for c in ['candidate_zoning_coverage_share','classified_candidate_coverage_share','identified_zoning_coverage_share','uncertain_union_share','unclassified_coverage_share','geometry_sensitive_coverage_share','non_zoning_boundary_share','core_five_identified_share','other_noncore_identified_share','mrt_entrance_buffer_500m_ratio']}
    return checks

def execute(root):
    prior.block_fitting();f=load(root);out=root/OUT
    f.to_csv(out/'unit53_analytical_dataset.csv',index=False,encoding='utf8',lineterminator='\n')
    save(root,'unit53_analytical_dataset_schema.json',{'rows':len(f),'primary_key':['village_id'],'columns':{c:str(f[c].dtype) for c in f},'source_sha256':gate.FIXED['data/processed/taipei_final_analytical_pooled.csv'],'dataset_sha256':gate.sha(out/'unit53_analytical_dataset.csv'),'sample':'All456 S0 Pooled, variable-specific eligibility','GMM_included':False,'no_imputation_no_renormalization':True})
    save(root,'analysis_variable_summary.json',prior.summary_variables(f))
    save(root,'source_definition_verification.json',source_verify(f))
    registry=read(root,'unit53_variable_registry.json')['variables'];quality={};city={};distr={};statistics={};comparisons={}
    for v in V:
        ok=f['eligible_'+v];x=f.loc[ok,v].to_numpy();d=describe(x,456);city[v]=d
        lo=d['q1']-1.5*d['iqr'];hi=d['q3']+1.5*d['iqr'];ext=f.loc[ok&((f[v]<lo)|(f[v]>hi)),['village_id','village_name',v]].to_dict('records')
        quality[v]={'total_n':456,'eligible_n':len(x),'missing_n':int(f[v].isna().sum()),'ineligible_n':int((~ok).sum()),'zero_n':int((x==0).sum()),'zero_meaning':'Observed zero; zoning zero does not establish class absence','unit':registry[v]['unit'],'source_date':DATES[v],'readiness':registry[v]['readiness'],'limitation':LIMIT[v],'min':d['min'],'max':d['max'],'extremes_count':len(ext),'extremes_retained':ext,'invalid_villages':f.loc[~ok,['village_id','village_name','district_name',v]].to_dict('records')}
        edges=np.linspace(min(x),max(x),21) if max(x)>min(x) else np.linspace(min(x)-.5,max(x)+.5,21)
        distr[v]={'edges':edges,'city':d,'groups':{}}
        for role,col,ks,ps in [('primary','primary_label',range(3),prior.PAIRS),('comparison','comparison_label',range(2),[(1,0)])]:
            statistics.setdefault(role,[]);comparisons.setdefault(role,[])
            for k in ks:
                y=f.loc[ok&f[col].eq(k),v].to_numpy();s=describe(y,int(f[col].eq(k).sum()))
                statistics[role].append({'variable':v,'cluster':k,**s})
                distr[v]['groups'][role+str(k)]={'hist_counts':np.histogram(y,bins=edges)[0],'ecdf_x':np.sort(y),'ecdf_y':np.arange(1,len(y)+1)/len(y) if len(y) else []}
            for a,b in ps:
                xa=f.loc[ok&f[col].eq(a),v].to_numpy();xb=f.loc[ok&f[col].eq(b),v].to_numpy()
                comparisons[role].append({'variable':v,'comparison':f'{a}-{b}',**contrast(xa,xb),**prior.overlap(xa,xb,edges),'display_unit':UNIT[v],'display_multiplier':MULT[v]})
    for role in statistics:
        pd.DataFrame(statistics[role]).to_csv(out/(role+'_model_descriptive_statistics.csv'),index=False,lineterminator='\n')
        pd.DataFrame(comparisons[role]).to_csv(out/(role+'_model_pairwise_effect_sizes.csv'),index=False,lineterminator='\n')
    save(root,'supplementary_data_quality.json',quality);save(root,'city_reference_statistics.json',city);save(root,'external_distribution_summary.json',distr)
    gb,pb=bounds(f);gb.to_csv(out/'zoning_group_identification_bounds.csv',index=False,lineterminator='\n');pb.to_csv(out/'zoning_pairwise_identification_bounds.csv',index=False,lineterminator='\n')
    cov=[]
    for role,col,ks in [('primary','primary_label',range(3)),('comparison','comparison_label',range(2))]:
        for k in ks:
            g=f.loc[f[col].eq(k)];cov.append({'model_role':role,'cluster':k,'n':len(g),'identified_coverage':describe(g.identified_zoning_coverage_share,len(g)),'uncertain_union':describe(g.uncertain_union_share,len(g)),'unclassified':describe(g.unclassified_coverage_share,len(g)),'geometry_sensitive':describe(g.geometry_sensitive_coverage_share,len(g)),'non_zoning_boundary':describe(g.non_zoning_boundary_share,len(g)),'core_five_sum':describe(g.core_five_identified_share,len(g)),'threshold_diagnostics_only':{str(q):int(g['coverage_ge_'+str(q)].sum()) for q in [50,70,80,90,95,99]}})
    save(root,'zoning_coverage_diagnostics.json',{'city':{c:describe(f[c],456) for c in ['identified_zoning_coverage_share','uncertain_union_share','unclassified_coverage_share','geometry_sensitive_coverage_share','non_zoning_boundary_share','core_five_identified_share']},'groups':cov,'no_threshold_exclusion':True,'uncertainty_union_not_component_sum':True,'bounds_assumptions':'Original classification/geometric envelope adequacy; working Grade B geometry; not official legal/actual-use truth, not CI or sharp joint bounds; no midpoint or bounds SMD','noncore_area_not_forced_into_five':True})
    weights=gate.read(root/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json')
    spatial=[prior.moran(f,v,weights) for v in V];save(root,'supplementary_spatial_diagnostics.json',spatial)
    geo=prior.geography(root);gate.require(set(geo.index.astype(str))==set(f.village_id) and str(geo.crs).upper()=='EPSG:3826','Fixed geographic join')
    save(root,'geographic_join_verification.json',{'n':len(geo),'district_n':int(geo.district_id.nunique()),'crs':str(geo.crs),'geometry_operations':0,'all_keys_match':True,'bounds':geo.total_bounds.tolist()})
    previous=gate.read(root/P52/'external_cluster_profiles.json');cards=[]
    # Preserve old core results verbatim; extend each original card with supplementary evidence.
    for c in previous['cards']:
        k=c['original_label'];card=dict(c);card['supplementary_environment']={v:next(s for s in statistics['primary'] if s['variable']==v and s['cluster']==k) for v in V};card['zoning_coverage']=next(q for q in cov if q['model_role']=='primary' and q['cluster']==k);card['zoning_bounds']=gb.loc[(gb.model_role=='primary')&gb.cluster.eq(k)].to_dict('records');card['accident_burden']='not_evaluated';cards.append(card)
    save(root,'integrated_external_cluster_profiles.json',{'cards':cards,'core_source':(P52/'external_cluster_profiles.json').as_posix(),'core_source_sha256':gate.sha(root/P52/'external_cluster_profiles.json'),'core_variables':prior.V,'supplementary_variables':V,'no_fifteen_variable_clustering':True,'all_supplementary_pairwise':comparisons['primary'],'naming_unchanged':True})
    save(root,'land_use_profiles.json',{'variables':Z,'city':{v:city[v] for v in Z},'statistics':[s for s in statistics['primary'] if s['variable'] in Z],'comparisons':[s for s in comparisons['primary'] if s['variable'] in Z],'group_bounds':gb.to_dict('records'),'pair_bounds':pb.to_dict('records'),'limitation':'Observed zoning differences confounded with identification coverage; conditional bounds only'})
    save(root,'transportation_facility_profiles.json',{'variables':T,'city':{v:city[v] for v in T},'statistics':[s for s in statistics['primary'] if s['variable'] in T],'comparisons':[s for s in comparisons['primary'] if s['variable'] in T],'source_dates':{v:DATES[v] for v in T},'limits':{v:LIMIT[v] for v in T}})
    finish(root,f);evidence(root)
    return f

def finish(root,f):
    out=root/OUT
    comparisons={r:pd.read_csv(out/(r+'_model_pairwise_effect_sizes.csv')).replace({np.nan:None}).to_dict('records') for r in ['primary','comparison']}
    pb=pd.read_csv(out/'zoning_pairwise_identification_bounds.csv')
    cases=gate.read(root/P52/'representative_village_external_profiles.json')
    save(root,'representative_village_supplementary_profiles.json',{'original_core_cases':cases,'cases':[{**c,'supplementary':{v:clean(f.set_index('village_id').loc[c['village_id'],v]) for v in V},'identified_coverage':float(f.set_index('village_id').loc[c['village_id'],'identified_zoning_coverage_share']),'uncertain_share':float(f.set_index('village_id').loc[c['village_id'],'uncertain_union_share'])} for c in cases['roles']]})
    # Select only future schema/role metadata from the already-frozen Chapter5 contract.
    handoff=gate.read(root/P52/'unit53_handoff.json')
    save(root,'unit54_handoff.json',{'unit':'5.4','execution_authorized':False,'previous_handoff_sha256':gate.sha(root/P52/'unit53_handoff.json'),'models':gate.MODEL_FP,'method_protocol_sha256':gate.FIXED[(P52/'chapter5_external_comparison_protocol_approved_v1_0.json').as_posix()],'unit53_protocol_sha256':gate.sha(out/'unit53_analysis_protocol.json'),'core_results_reference':P52.as_posix(),'supplementary_results_reference':OUT.as_posix(),'Finding05':'candidate; evidence extension only','GMM_role':'Option C; no external analysis','DatasetC':'Metadata only; observed burden, not exposure-adjusted risk; two fatality definitions/windows kept separate and never added; R20 and density definitions original contract only','frozen_prior_metadata_handoff':handoff,'unit55':'District, reliability and finite one-factor sensitivity pending authorization','TrackB':False,'model_fit_calls':0})
    save(root,'environment_versions.json',{'Python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'package_installation':False})
    save(root,'execution_summary.json',{'unit':'5.3','rows':456,'supplementary_variables':10,'core_results_reused':5,'primary_comparisons':len(comparisons['primary']),'comparison_comparisons':len(comparisons['comparison']),'undefined_primary_smd':sum(x['undefined_reason'] is not None for x in comparisons['primary']),'undefined_comparison_smd':sum(x['undefined_reason'] is not None for x in comparisons['comparison']),'identified_bound_directions_primary':pb.loc[pb.model_role=='primary','direction_identifiable'].value_counts().to_dict(),'model_fit_calls':0,'GMM_external':False,'C_analysis':False,'iid_inference':False,'unit54_authorized':False})
    return f

def evidence(root):
    """Versioned interpretation and metadata handoff; preserve all original evidence."""
    p=pd.read_csv(root/OUT/'primary_model_pairwise_effect_sizes.csv');gb=pd.read_csv(root/OUT/'zoning_group_identification_bounds.csv');pb=pd.read_csv(root/OUT/'zoning_pairwise_identification_bounds.csv')
    old=gate.read(root/P52/'hypothesis_evidence_registry.json')
    texts=[
      ('H5-1','側撞／路口與設施',['observed_signal_location_density','crosswalk_area_ratio'],['0-1','0-2'],
       '群0號誌22.278位置/km²，較群1高2.720、較群2低2.658；行穿平均0.617%。',
       '號誌SMD +0.180/-0.148；行穿SMD +0.031/-0.138。非最高設施密度，部分均數/中位排序不同。',
       '設施快照未同時點；5.5地理/可靠性，Chapter6直接關聯。'),
      ('H5-2','追撞與已註記路寬',['median_annotated_road_width'],['0-1','1-2'],
       '群1路寬mean9.644m，高於群0的9.188與群2的9.087；原5.2主要道路比例亦較高。',
       '三群median均8m；SMD群0-1=-0.120、1-2=+0.149；有效N161/130/162，非完整道路寬度。',
       '不得推論車速或容量；涵蓋/空間敏感度待5.5。'),
      ('H5-3','人車代理與行穿',['crosswalk_area_ratio'],['0-2','1-2'],
       '群2行穿平均0.674%，高於群0的0.617%、群1的0.604%；核心人口密度亦較高。',
       '差僅+0.057/+0.069pp；固定0-2/1-2 SMD=-0.138/-0.165，仍大量重疊，非行人流量。',
       '5.5地理/分類敏感度；多變量直接關聯待Chapter6。'),
      ('H5-4','週末與分區觀測組成',Z,['0-2','1-2'],
       '群2住宅/商業觀測mean33.211%/12.707%，均較群0/1高；工業/教育/公園綠地較低。',
       '辨識覆蓋C0/1/2=78.209/74.838/73.625%；全部15組分區差異界限含0，方向均未辨識。',
       '分區非實際土地使用；5.5有限敏感度，不能自行提升為住宅/商業型。'),
      ('H5-5','事故負擔尚待5.4',[],[],
       '本單元沒有事故負擔數值或群組比較。',
       '都市環境差異不替代事故負擔證據；Dataset C與事故來源非完全獨立。',
       '5.4須另行明示授權；C四核心及死亡口徑保留原metadata。'),
      ('H5-6','年齡結構沿5.2',[],[],
       '沿5.2：群0高齡22.248%、幼年12.645%；相對其他兩群呈部分差異。',
       '群1/2高齡僅差0.200pp、SMD0.061；本單元未重估核心結果。',
       '5.5地理/可靠性；直接多變量關聯待Chapter6。')]
    rows=[]
    for hid,title,vs,ps,support,counter,follow in texts:
        rows.append({'hypothesis_id':hid,'short_title':title,'original':next(x['original'] for x in old['evidence'] if x['hypothesis_id']==hid),'variables':vs,'comparisons':p.loc[p.variable.isin(vs)&p.comparison.isin(ps)].replace({np.nan:None}).to_dict('records'),'zoning_bounds':pb.loc[pb.model_role.eq('primary')&pb.variable.isin(vs)&pb.comparison.isin(ps)].to_dict('records'),'support':support,'counter':counter,'follow_up':follow,'interpretation':'有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證','missing_scope':'Full spatial/classification sensitivity pending5.5'})
    save(root,'hypothesis_evidence_registry.json',{'approved_original_hypotheses':old['approved_original_hypotheses'],'original_sha256':old['original_sha256'],'unit52_evidence_unchanged':old['evidence'],'unit52_evidence_sha256':gate.sha(root/P52/'hypothesis_evidence_registry.json'),'unit53_evidence':rows,'MRT':'supplementary exploratory only; not a new post-result directional hypothesis','no_iid_inference':True})
    integrated=read(root,'integrated_external_cluster_profiles.json')
    descriptions=[
     '原事故：側撞較高/深夜較低。核心年齡較年輕；補充分區工業/公園綠地觀測較高，號誌介於另兩群。分區方向未被辨識；不是設施最密群。',
     '原事故：追撞較高/路口較低。核心主要道路比例較高；註記路寬平均略高而中位同8m；2026 MRT覆蓋較高。不是完整交通型自然群。',
     '原事故：追撞較低/週末較高，人車代理相對較高。核心人口較密；住宅/商業觀測均值較高；號誌/行穿略高，2026 MRT覆蓋反較低。分區方向未辨識。']
    for c in integrated['cards']:
        k=c['original_label'];c['land_use']={v:c['supplementary_environment'][v] for v in Z};c['traffic_facilities']={v:c['supplementary_environment'][v] for v in T};c['source_dates']=DATES;c['supplementary_counter_evidence']=[LIMIT[v] for v in V]+['All primary zoning-difference bounds contain zero','All facility comparisons overlap; annotated-width median8m in all groups','5.5 sensitivity not performed; geography uncontrolled; low original classification separation'];c['external_interpretation']=descriptions[k];c['external_evidence_status']='Core5 and supplementary10 described, equal village; burden not evaluated';c['supplementary_pairwise']=[r for r in p.to_dict('records') if str(k) in r['comparison'].split('-')];c['source_quality_hierarchy']={'core':prior.V,'conditional_supplementary':Z+T[:3],'2026_current_supplementary':T[3:]}
    save(root,'integrated_external_cluster_profiles.json',integrated)
    save(root,'finding_05_evidence_extension.json',{'finding_id':'05','status':'candidate_pending_student_review','approved':False,'previous_candidate':(P52/'research_finding_05_candidate.json').as_posix(),'previous_candidate_sha256':gate.sha(root/P52/'research_finding_05_candidate.json'),'approved_Findings01_04_unchanged':True,'claim':'不同事故描述群具有部分都市環境觀測輪廓差異，但分布重疊、分區辨識與來源時間限制使完整外部分離不足。','core_results_source':(P52/'external_cluster_profiles.json').as_posix(),'supplementary_all_30_comparisons':p.replace({np.nan:None}).to_dict('records'),'support':[c['external_interpretation'] for c in integrated['cards']],'counter':['B2全部15主比較與5對照的條件式差異界限含0；未辨識方向','路寬三群中位8m，設施SMD相對有限；MRT2026不是已證實事故前環境','來源涵蓋不均、空間相依、原分類低分離/方法敏感及5.5未完成'],'new_separate_finding_created':False,'reason':'本次補充同一實質外部描述問題，沒有足夠理由拆成新Finding','no_natural_group_or_causal_claim':True})
    hand=read(root,'unit54_handoff.json');registry=gate.read(root/'data/processed/taipei_feature_registry.json');mult=gate.read(root/P51/'multiple_comparison_plan.json');c4=mult['families']['C_primary']['variables'];cvars={x['column_name']:x for x in registry['features'] if x['analytical_role']=='burden_outcome'}
    schema_path=Path('data/processed/taipei_dataset_c_pooled_schema.json');c_schema=gate.read(root/schema_path)
    hand.update({'completed_variables':prior.V+V,'primary_supplementary_comparisons':30,'comparison_supplementary_comparisons':10,'current_profiles':[c['external_interpretation'] for c in integrated['cards']],'counter_evidence':['All zoning-difference bounds include0','Width median8m all3; facility effects mostly small','MRT2026 after accident period','Original KM low separation and uncontrolled geography; no complete5.5'],'C_primary_four':c4,'DatasetC_registry_metadata':cvars,'DatasetC_schema':{'path':schema_path.as_posix(),'sha256':gate.sha(root/schema_path),'primary_key':c_schema.get('primary_key'),'columns':c_schema.get('columns'),'limitations':c_schema.get('limitations')},'C_values_read_for_research':False,'hypothesis_status':{'H5-5':'pending5.4','other_evidence':'hypothesis_evidence_registry.json'},'unit53_source_limitations':LIMIT,'identification_bounds':'All15 primary and5comparison contain0; conditional notCI; no full-share claim','next_authorization':False})
    save(root,'unit54_handoff.json',hand)
    save(root,'teacher_question_response.json',{'response':'十五項外部變數增加有條件的描述資訊：核心人口/年齡/major有部分差異；補充分區有觀測輪廓，但方向在辨識界限下不確定；設施多小差異、MRT有2026時點限制。仍不足定義清楚都市環境自然類型。','support':[c['external_interpretation'] for c in integrated['cards']],'counter':'重疊、來源涵蓋、空間組成、低分類分離、未完成5.5；不提供完整機制/因果/預測證明','follow_up':'5.4負擔、5.5有限敏感度、5.6整合；Chapter6連續多變量直接關聯均另行授權'})

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];f=execute(root);print(json.dumps(read(root,'execution_summary.json'),ensure_ascii=False))
