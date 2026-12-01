"""Unit5.2 finite-population descriptive comparisons of five frozen B variables.
No cluster fitting, GMM membership, inferential tests or unauthorized external values.
"""
from pathlib import Path
import json,sys,copy,platform
import numpy as np
import pandas as pd
import validate_taipei_population_road_execution as gate
OUT=gate.OUT;V=gate.VARS
P47=Path('finding/assets/taipei_final_cluster_selection_delivery')
P51=Path('finding/assets/taipei_external_comparison_design_explainability')
PG=Path('finding/assets/taipei_gmm_probabilistic_clustering')
ZH={'population_density':'人口密度','elderly_ratio':'高齡人口比例','children_ratio':'幼年人口比例','osm_road_density':'OSM道路密度','osm_major_road_ratio':'OSM主要道路比例'}
UNITS=['人／km²','%','%','km／km²','%'];PAIRS=[(0,1),(0,2),(1,2)]
MULT={v:(100 if 'ratio' in v else 1) for v in V}
NAMES={0:'側撞偏高、深夜偏低型',1:'追撞偏高、路口比例偏低型',2:'追撞偏低、週末偏高型'}
META=['specification','village_id','period','district_name','standard_village_name','fixed_village_area_km2','population_district_code',
 'valid_total_population_month_count','pooled_total_population_month_sum','mean_monthly_population','total_population_complete',
 'valid_elderly_population_month_count','elderly_population_complete','valid_children_population_month_count','children_population_complete',
 'elderly_ratio_numerator','elderly_ratio_denominator','children_ratio_numerator','children_ratio_denominator','population_quality_flag',
 'population_geographic_comparability_flag','population_geographic_comparability_note','osm_snapshot_time','osm_road_length_m','osm_major_road_length_m',
 'osm_road_length_km','osm_major_road_length_km','osm_major_ratio_roundoff_flag','osm_road_density_readiness_status','osm_road_density_value_state',
 'osm_major_road_ratio_readiness_status','osm_major_road_ratio_value_state']
LABELCOLS=['village_id','district_id','village_name','primary_label','comparison_label',
 'primary_reference_silhouette','primary_reference_margin','primary_assignment_stability','primary_minimum_valid_denominator',
 'primary_stability_lt075','primary_stability_lt090','primary_margin_bottom_decile','primary_silhouette_negative','primary_denominator_lt5','primary_denominator_lt10',
 'comparison_reference_silhouette','comparison_reference_margin','comparison_assignment_stability','comparison_minimum_valid_denominator']

def clean(x):
    if isinstance(x,dict):return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple,np.ndarray,pd.Series)):return [clean(v) for v in x]
    if isinstance(x,(np.bool_,)):return bool(x)
    if isinstance(x,(np.integer,)):return int(x)
    if isinstance(x,(float,np.floating)):return float(x) if np.isfinite(x) else None
    if x is pd.NA:return None
    return x
def save(root,name,obj):
    p=root/OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(clean(obj),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8',newline='\n')
def read(root,name):return gate.read(root/OUT/name)
def block_fitting():
    from sklearn.cluster import KMeans,AgglomerativeClustering
    from sklearn.mixture import GaussianMixture
    from sklearn.preprocessing import StandardScaler,RobustScaler,MinMaxScaler
    def denied(*args,**kwargs):raise RuntimeError('All model/scaler fitting prohibited in Unit5.2')
    for cls in [KMeans,AgglomerativeClustering,GaussianMixture,StandardScaler,RobustScaler,MinMaxScaler]:
        for method in ['fit','fit_predict','fit_transform','partial_fit']:
            if hasattr(cls,method):setattr(cls,method,denied)
def geography(root):
    # Reuse unchanged fixed geography reader, without any fitting/assignment.
    import taipei_cross_year_temporal_stability_support as old
    return old.geography(root)
def eligible(frame,v):
    ok=np.isfinite(pd.to_numeric(frame[v],errors='coerce'))
    if v=='population_density':ok &= frame.total_population_complete.eq(True)&frame.valid_total_population_month_count.eq(24)&frame.fixed_village_area_km2.gt(0)
    if v in ['elderly_ratio','children_ratio']:
        stem=v.split('_')[0];ok &= frame[stem+'_population_complete'].eq(True)&frame.total_population_complete.eq(True)&frame[stem+'_ratio_denominator'].gt(0)
    if v=='osm_road_density':ok &= frame.fixed_village_area_km2.gt(0)
    if v=='osm_major_road_ratio':ok &= frame.osm_road_length_m.gt(0)
    return np.asarray(ok,dtype=bool)
def load(root,check_sources=True):
    gate.authorize(root)
    if check_sources:gate.verify_sources(root)
    path=root/'data/processed/taipei_final_analytical_pooled.csv'
    # Strict usecols stops B2, supplementary B3, DatasetC or accident features entering analysis memory.
    frame=pd.read_csv(path,usecols=META+V,dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'],keep_default_na=True)
    frame=frame.loc[frame.specification.eq('S0')].copy()
    labels=pd.read_csv(root/P47/'final_pooled_cluster_assignments.csv',usecols=LABELCOLS,dtype={'village_id':str,'district_id':str})
    gate.require(len(frame)==456 and frame.village_id.is_unique and labels.village_id.is_unique and len(labels)==456,'One-to-one456 skeleton')
    frame=frame.merge(labels,on='village_id',how='outer',validate='one_to_one',indicator=True)
    gate.require(frame['_merge'].eq('both').all(),'No missing join keys');frame=frame.drop(columns='_merge').sort_values('village_id').reset_index(drop=True)
    models=gate.read(root/P47/'final_cluster_model_registry.json')['models'];names=gate.read(root/P47/'final_cluster_naming_proposals.json')
    for mid,col,expected in [('A-M03-K3','primary_label',[161,132,163]),('A-M04-K2','comparison_label',[177,279])]:
        m=models[mid];gate.require(m['model_fingerprint']==gate.MODEL_FP[mid],'Model content fingerprint')
        lookup=dict(zip(m['fitting_village_ids'],m['original_labels']))
        gate.require(frame[col].tolist()==[lookup[i] for i in frame.village_id],'Exact original labels')
        gate.require(frame[col].value_counts().sort_index().tolist()==expected,'Original sizes')
        prefix=col.replace('_label','');nm={q['original_label']:q['zh'] for q in names[mid]}
        frame[prefix+'_name']=frame[col].map(nm)
    gate.require(all(frame.loc[frame.primary_label.eq(k),'primary_name'].eq(v).all() for k,v in NAMES.items()),'Approved primary names')
    gate.require(frame.loc[frame.village_id.eq('6300700015')].shape[0]==1,'Tangbu included')
    for v in V:frame['eligible_'+v]=eligible(frame,v)
    gate.require(not any('posterior' in c.lower() or c.startswith('gmm') for c in frame),'No GMM values')
    return frame
def describe(x,total=None):
    a=np.asarray(x,dtype=float);a=a[np.isfinite(a)];n=len(a);total=n if total is None else total
    q=np.quantile(a,[.05,.25,.5,.75,.95],method='linear') if n else [np.nan]*5
    return {'total_n':total,'n':n,'missing_n':total-n,'zero_n':int((a==0).sum()),'mean':a.mean() if n else None,'median':q[2],'sd':a.std(ddof=1) if n>1 else None,
       'q1':q[1],'q3':q[3],'iqr':q[3]-q[1],'p5':q[0],'p95':q[4],'min':a.min() if n else None,'max':a.max() if n else None}
def overlap(a,b,edges):
    a=np.asarray(a);b=np.asarray(b)
    if not len(a) or not len(b):return {'histogram_overlap':None,'ecdf_sup_difference':None,'iqr_intersection':None}
    pa=np.histogram(a,bins=edges)[0]/len(a);pb=np.histogram(b,bins=edges)[0]/len(b)
    points=np.unique(np.r_[a,b]);d=np.max(np.abs(np.searchsorted(np.sort(a),points,side='right')/len(a)-np.searchsorted(np.sort(b),points,side='right')/len(b)))
    qa=np.quantile(a,[.25,.75]);qb=np.quantile(b,[.25,.75])
    return {'histogram_overlap':np.minimum(pa,pb).sum(),'ecdf_sup_difference':d,'iqr_intersection':bool(max(qa[0],qb[0])<=min(qa[1],qb[1]))}
def contrast(a,b):
    a=np.asarray(a,dtype=float);b=np.asarray(b,dtype=float);a=a[np.isfinite(a)];b=b[np.isfinite(b)];n,m=len(a),len(b)
    diff=a.mean()-b.mean() if n and m else np.nan;med=np.median(a)-np.median(b) if n and m else np.nan
    reason='one_group_n_lt2' if min(n,m)<2 else None
    sp=np.sqrt(((n-1)*a.var(ddof=1)+(m-1)*b.var(ddof=1))/(n+m-2)) if reason is None else np.nan
    if reason is None and sp==0:reason='pooled_sd_zero'
    smd=diff/sp if reason is None else np.nan
    return {'n_a':n,'n_b':m,'mean_a':a.mean() if n else np.nan,'mean_b':b.mean() if m else np.nan,'sd_a':a.std(ddof=1) if n>1 else np.nan,'sd_b':b.std(ddof=1) if m>1 else np.nan,
      'mean_difference':diff,'median_a':np.median(a) if n else np.nan,'median_b':np.median(b) if m else np.nan,'median_difference':med,'pooled_sd':sp,'signed_smd':smd,'absolute_smd':abs(smd),'undefined_reason':reason}
def moran(frame,v,weights):
    ids=frame.loc[frame['eligible_'+v],'village_id'].tolist();pool=set(ids);edges=[(a,b) for a,b in weights['undirected_edges']['Queen'] if a in pool and b in pool]
    neighbors={i:[] for i in ids}
    for a,b in edges:neighbors[a].append(b);neighbors[b].append(a)
    isolates=[i for i in ids if not neighbors[i]];active=[i for i in ids if neighbors[i]]
    vals=frame.set_index('village_id')[v];x=vals.loc[active].to_numpy();z=x-x.mean() if len(x) else x;index=dict(zip(active,range(len(active))))
    wz=np.array([np.mean([z[index[j]] for j in neighbors[i]]) for i in active]);denom=float(z@z);I=float(z@wz/denom) if len(x)>=3 and denom>0 else None
    return {'variable':v,'eligible_n':len(ids),'spatial_n':len(active),'isolates':isolates,'undirected_edges':len(edges),'directed_links':2*len(edges),'weight_sum':len(active),'weight_standardization':'row-standardized on active valid induced Queen; isolates excluded only from statistic','I':I,'reason':None if I is not None else 'constant_or_insufficient','permutations':0,'p_value':None,'limitation':'Descriptive raw-scale autocorrelation; not significant clustering, causation, or removal from analysis sample.'}
def summary_variables(frame):
    rows=[]
    cats={'village_id','district_id','district_name','village_name','standard_village_name','primary_label','comparison_label','population_district_code'}
    for c in frame:
        x=frame[c];missing=int(x.isna().sum())
        if c in cats or not pd.api.types.is_numeric_dtype(x) or pd.api.types.is_bool_dtype(x):
            counts=x.value_counts(dropna=True);rows.append({'variable':c,'type':'categorical','n':int(x.notna().sum()),'missing_n':missing,'percentage_denominator':int(x.notna().sum()),'top10':[{'value':str(k),'count':int(n),'share':n/x.notna().sum()} for k,n in counts.head(10).items()]})
        else:rows.append({'variable':c,'type':'numeric',**describe(x,len(x))})
    return rows
def execute(root):
    block_fitting();frame=load(root);out=root/OUT
    frame.to_csv(out/'unit52_analytical_dataset.csv',index=False,encoding='utf-8',lineterminator='\n')
    reopened=pd.read_csv(out/'unit52_analytical_dataset.csv',dtype={'village_id':str,'district_id':str,'population_district_code':str})
    gate.require(len(reopened)==456 and reopened.village_id.is_unique,'Serialized456 unique')
    save(root,'unit52_analytical_dataset_schema.json',{'source':'data/processed/taipei_final_analytical_pooled.csv','source_sha256':gate.FIXED['data/processed/taipei_final_analytical_pooled.csv'],'dataset':'unit52_analytical_dataset.csv','sha256':gate.sha(out/'unit52_analytical_dataset.csv'),'rows':456,'columns':{c:str(frame[c].dtype) for c in frame},'primary_key':['village_id'],'GMM_included':False,'variablewise_eligibility':True,'no_rows_deleted':True,'transformations':'S0 select, authorized usecols, one-to-one frozen labels; no substantive cleaning'})
    save(root,'analysis_variable_summary.json',summary_variables(frame))
    quality={};city={};bins={};stats={};pairwise={}
    registry=read(root,'unit52_variable_registry.json')['variables']
    for v in V:
        raw=frame[v].to_numpy(float);ok=frame['eligible_'+v];x=raw[ok]
        city[v]=describe(x,456);q=city[v];lo=q['q1']-1.5*q['iqr'];hi=q['q3']+1.5*q['iqr']
        extreme=frame.loc[ok&((frame[v]<lo)|(frame[v]>hi)),['village_id','village_name',v]].to_dict('records')
        quality[v]={'total_n':456,'eligible_n':int(ok.sum()),'missing_n':int(frame[v].isna().sum()),'ineligible_n':int((~ok).sum()),'missing_rate':frame[v].isna().mean(),'zero_n':int((x==0).sum()),'negative_n':int((raw<0).sum()),'nonfinite_n':int((~np.isfinite(raw)).sum()),'min':x.min() if len(x) else None,'max':x.max() if len(x) else None,'unit':registry[v]['unit'],'definition':registry[v]['definition'],'source':registry[v]['dataset_variants']['pooled']['source'],'missing_rule':registry[v]['missing_rule'],'extremes_1_5_iqr_retained':extreme,'extremes_count':len(extreme),'invalid_ids':frame.loc[~ok,'village_id'].tolist()}
        bins[v]=np.linspace(x.min(),x.max(),21) if x.max()>x.min() else np.array([x.min()-.5,x.max()+.5])
    for model,col,k,pairs in [('primary','primary_label',3,PAIRS),('comparison','comparison_label',2,[(1,0)])]:
        rows=[];effects=[]
        for v in V:
            for label in range(k):
                sub=frame[frame[col].eq(label)];x=sub.loc[sub['eligible_'+v],v]
                rows.append({'model':model,'cluster':label,'variable':v,'unit':registry[v]['unit'],**describe(x,len(sub))})
            for left,right in pairs:
                a=frame.loc[frame[col].eq(left)&frame['eligible_'+v],v].to_numpy();b=frame.loc[frame[col].eq(right)&frame['eligible_'+v],v].to_numpy()
                row={'model':model,'variable':v,'cluster_a':left,'cluster_b':right,'comparison':f'{left}-{right}',**contrast(a,b),**overlap(a,b,bins[v])}
                row.update({'mean_difference_display':row['mean_difference']*MULT[v],'median_difference_display':row['median_difference']*MULT[v],'difference_unit':'pp' if MULT[v]==100 else registry[v]['unit'],'quality_limit':'Fixed estimates, overlapping distributions, source snapshots, geographic composition; no iid inference','mean_median_direction_disagreement':bool(np.sign(row['mean_difference'])!=np.sign(row['median_difference']))})
                effects.append(row)
        stats[model]=pd.DataFrame(rows);pairwise[model]=pd.DataFrame(effects)
        stats[model].to_csv(out/f'{model}_model_descriptive_statistics.csv',index=False,lineterminator='\n')
        pairwise[model].to_csv(out/f'{model}_model_pairwise_effect_sizes.csv',index=False,lineterminator='\n')
    save(root,'external_data_quality.json',quality);save(root,'city_reference_statistics.json',city)
    distribution={}
    for v in V:
        distribution[v]={'common_city_bins':bins[v],'overlap_method':'sum min of20common bin frequencies; bin-dependent; ECDF sup is descriptive','mean_rank_high_to_low':stats['primary'].query('variable==@v').sort_values('mean',ascending=False).cluster.tolist(),'median_rank_high_to_low':stats['primary'].query('variable==@v').sort_values('median',ascending=False).cluster.tolist(),'all_pairwise':pairwise['primary'].query('variable==@v').to_dict('records'),'max_absolute_smd':pairwise['primary'].query('variable==@v').absolute_smd.max()}
    save(root,'external_distribution_summary.json',distribution)
    for name,vs in [('population_structure_profiles.json',V[:3]),('road_network_profiles.json',V[3:])]:save(root,name,{'city':{v:city[v] for v in vs},'primary':stats['primary'][stats['primary'].variable.isin(vs)].to_dict('records'),'comparison':stats['comparison'][stats['comparison'].variable.isin(vs)].to_dict('records')})
    save(root,'cross_model_external_comparison.json',{'estimands_differ':True,'no_model_reselection':True,'variables':{v:{'M03_all_pairs':pairwise['primary'].query('variable==@v').to_dict('records'),'M04_high1_minus_low0':pairwise['comparison'].query('variable==@v').to_dict('records')[0]} for v in V}})
    ct=pd.crosstab(frame.district_id,frame.primary_label).reindex(columns=range(3),fill_value=0)
    district={'counts':ct.to_dict(orient='index'),'within_district_shares':ct.div(ct.sum(axis=1),axis=0).to_dict(orient='index'),'district_composition_within_cluster':ct.div(ct.sum(axis=0),axis=1).to_dict(orient='index'),'district_names':frame.set_index('district_id').district_name.to_dict(),'external_summaries':{d:{v:describe(f.loc[f['eligible_'+v],v],len(f)) for v in V} for d,f in frame.groupby('district_id')},'limitation':'Geographic composition is described, not controlled; leave-one-district-out deferred5.5.'}
    save(root,'district_composition_diagnostics.json',district)
    weights=gate.read(root/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');save(root,'external_spatial_diagnostics.json',{v:moran(frame,v,weights) for v in V})
    geo=geography(root);gate.require(geo.index.tolist()==frame.village_id.tolist(),'Geographic456 alignment');gate.require(np.allclose(geo.area_km2,frame.fixed_village_area_km2),'Fixedarea')
    save(root,'geographic_join_verification.json',{'n':len(geo),'district_n':geo.district_id.nunique(),'EPSG':geo.crs.to_epsg(),'area_km2':geo.area_km2.sum(),'geometry_repaired':False,'new_spatial_join':False})
    cases=gate.read(root/P51/'representative_village_cases.json')['cases'];indexed=frame.set_index('village_id')
    save(root,'representative_village_external_profiles.json',{'source':(P51/'representative_village_cases.json').as_posix(),'roles':[{k:c[k] for k in ['case_type','cluster','village_id','district','village']}|{'external':{v:indexed.loc[c['village_id'],v] for v in V}} for c in cases],'selection_unchanged':True,'not_group_representatives_by_external_selection':True})
    source_schema=gate.read(root/'data/processed/taipei_dataset_b3_schema.json')
    save(root,'source_definition_verification.json',{'B1':'24 population months; density=mean_monthly_population/area; ratios=sumage_months/sumtotal_months; no annual or monthly ratio averaging','B1_pooling':gate.read(root/'data/processed/taipei_dataset_b1_pooled_schema.json')['pooling'],'B3_road_classification':source_schema['road_classification'],'B3_source_metadata':source_schema['source_metadata'],'B3_limitations':source_schema['limitations'],'actual_snapshot_values':frame.osm_snapshot_time.unique().tolist(),'formula_checks_done_by_independent_verifier':True})
    # Versioned adopted finding04 references existing executed GMM notebook; no redundant GMM computation.
    original=gate.read(root/PG/'research_finding_04_candidate.json')
    f04={'finding_id':'04','approval_status':'approved_with_qualifications','title':'機率式事故分類揭露群組重疊，但分類結果仍具有方法依賴性。','title_en':'Probabilistic Accident Classification Reveals Component Overlap and Sensitivity to Modeling Choices.','approval_source':(OUT/'unit51a_final_student_approval.json').as_posix(),'approval_sha256':gate.sha(out/'unit51a_final_student_approval.json'),'candidate_source':(PG/'research_finding_04_candidate.json').as_posix(),'candidate_sha256':gate.FIXED[(PG/'research_finding_04_candidate.json').as_posix()],'original_candidate':original,'formal_notebook':'finding/taipei_gmm_probabilistic_clustering.ipynb','notebook_sha256':gate.FIXED['finding/taipei_gmm_probabilistic_clustering.ipynb'],'adoption_scope':'Supplementary methodology only; Option C; not every village overlaps highly; conditional posterior; no temporal/external validation or natural/causal classes.'}
    save(root,'research_finding_04_approved.json',f04)
    previous=gate.read(root/P51/'approved_finding_registry.json')
    save(root,'approved_finding_registry.json',{'version':'effective-5.2','previous_registry':(P51/'approved_finding_registry.json').as_posix(),'previous_sha256':gate.FIXED[(P51/'approved_finding_registry.json').as_posix()],'findings':{**previous['findings'],'04':f04},'findings_01_to_03':'Approved existing exact versions preserved; resolve previous_registry','teacher_and_whole_team_approval':'not established'})
    save(root,'execution_summary.json',{'unit':'5.2','rows':456,'variables':V,'primary_comparisons':15,'comparison_comparisons':5,'model_fit_calls':0,'iid_inference_executed':False,'GMM_external_executed':False,'unauthorized_B2_B3_C_values_compared':False,'unit53_authorized':False,'TrackB_executed':False,'external_values_loaded_only_after_gate':True,'actual_analysis_usecols':META+V,'fixed_labels_usecols':LABELCOLS})
    save(root,'environment_versions.json',{'Python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scipy':__import__('scipy').__version__,'sklearn':__import__('sklearn').__version__,'geopandas':__import__('geopandas').__version__,'matplotlib':__import__('matplotlib').__version__,'package_installation':False})
    print({'rows':len(frame),'eligible':{v:int(frame['eligible_'+v].sum()) for v in V},'means':stats['primary'][['cluster','variable','mean','median']].to_dict('records'),'SMD':pairwise['primary'][['variable','comparison','signed_smd']].to_dict('records')},flush=True)
    return frame,stats,pairwise
def synthesize(root):
    frame=load(root);out=root/OUT;stats=pd.read_csv(out/'primary_model_descriptive_statistics.csv');pairs=pd.read_csv(out/'primary_model_pairwise_effect_sizes.csv');city=read(root,'city_reference_statistics.json');dist=read(root,'external_distribution_summary.json')
    previous=gate.read(root/P51/'chapter5_hypothesis_registry.json');hyp=copy.deepcopy(previous)
    messages={
      'H5-1':('群0道路密度平均24.545，低於群1的27.457及群2的26.000 km/km²；SMD為−0.301／−0.150。群0主要道路比例高於群2但低於群1。','道路密度差異相對較有限；側撞或路口組成不必對應較密道路網，不能將道路密度當路口數。','號誌與行穿設施留待5.3；地理及有限敏感度留待5.5。'),
      'H5-2':('群1主要道路比例平均12.960%，高於群0的6.147%及群2的4.828%，差6.813／8.132pp；對應反向固定比較SMD為−0.617／+0.799。','群1仍有38/132里主要道路比例為0；分布重疊，OSM主要道路非速度或交通量。','路寬待5.3，空間組成與分類可靠性敏感度待5.5。'),
      'H5-3':('群2人口密度平均33,562.075、中位34,652.346人/km²，均高於群0／1；固定比較SMD約−0.561／−0.515。','群內SD與分布重疊仍大；戶籍非行人流量或交通暴露，人車代理較高不等於人口密度造成事故。','行穿設施待5.3，地理敏感度待5.5。'),
      'H5-6':('群0高齡比例平均22.248%，群1／2為24.341%／24.141%，SMD約−0.627／−0.574；群0幼年比例12.645%亦高於群1／2的11.861%／10.986%。','群1與2高齡比例僅差0.200pp、SMD0.061；幼年最大SMD0.456且分布重疊。年齡結構不是事故當事人年齡。','來源及地理／分類敏感度待5.5，直接多變量關聯另待6.1授權。')}
    evidence=[]
    for h in previous['hypotheses']:
        hv=[v for v in h['external_variables'] if v in V];focus=h['hypothesis_id'];pp=pairs[pairs.variable.isin(hv)]
        if focus=='H5-1':pp=pp[(pp.cluster_a.eq(0))]
        if focus=='H5-2':pp=pp[(pp.cluster_a.eq(1))|pp.cluster_b.eq(1)]
        if focus=='H5-3':pp=pp[(pp.cluster_a.eq(2))|pp.cluster_b.eq(2)]
        text=messages.get(focus,('本單元未執行。','尚無本單元該範圍外部數值證據。','土地使用5.3／事故負擔5.4另行授權。'))
        evidence.append({'hypothesis_id':focus,'original':h,'evaluated_variables':hv,'comparisons':pp.to_dict('records'),'comparison_orientation':'Fixed pair0-1/0-2/1-2; H-specific wording preserves signs; not repeated statistics','observed_evidence':text[0],'counter_evidence':text[1],'required_followup':text[2],'status':'descriptive_evidence_only_partial_scope' if hv else 'not_evaluated','conclusion':'觀察到部分外部差異；不進行假說拒絕或接受。' if hv else '尚待指定後續單元。'})
    save(root,'hypothesis_evidence_registry.json',{'approved_original_hypotheses':previous,'original_sha256':gate.FIXED[(P51/'chapter5_hypothesis_registry.json').as_posix()],'evidence':evidence,'no_iid_inference':True})
    cards=copy.deepcopy(gate.read(root/P51/'cluster_explainability_cards.json')['cards'])
    for c in cards:
        k=c['original_label'];sub=stats[stats.cluster.eq(k)]
        c['external_population_and_roads']={r['variable']:{**r,'difference_from_city_mean':r['mean']-city[r['variable']]['mean']} for r in sub.to_dict('records')}
        c['all_pairwise_external_comparisons']=pairs[pairs.cluster_a.eq(k)|pairs.cluster_b.eq(k)].to_dict('records')
        c['land_use']='not_evaluated';c['traffic_facilities']='not_evaluated';c['accident_burden']='not_evaluated'
        c['external_interpretation']={0:'平均人口密度近群1，高齡比例較低、幼年比例較高；道路密度略低。事故命名保持原樣。',1:'人口密度近群0；主要道路比例平均與中位最高，高齡比例近群2；仍有大量群內異質性。',2:'平均與中位人口密度最高、幼年比例較低，主要道路比例平均最低；不能命名住宅型或風險型。'}[k]
        c['external_counter_evidence']='完整分布重疊；原分類低分離／方法敏感；行政區組成未控制，原始觀測並非因果。'
    save(root,'external_cluster_profiles.json',{'model':'A-M03-K3','cards':cards,'source_accident_cards':(P51/'cluster_explainability_cards.json').as_posix(),'accident_profiles_recomputed':False,'label_names_unchanged':True})
    candidate={'finding_id':'05','status':'candidate_pending_student_review','title':'不同事故描述群具有部分人口及主要道路輪廓差異，但群內分布仍明顯重疊。','scope':'A-M03-K3 fixed S0 Pooled456; five authorized B variables; equal-village descriptive differences','support':{'primary_all15_pairs':pairs.to_dict('records'),'max_absolute_smd_by_variable':{v:dist[v]['max_absolute_smd'] for v in V},'population':'群2人口密度較高；群0高齡較低／幼年較高。','road':'群1主要道路比例平均與中位較高。'},'counter_evidence':['道路密度最大|SMD|約0.301；群0與1人口密度SMD約−0.024；群1與2高齡SMD約0.061。','主要道路比例群0／2中位皆0，平均差1.319pp不能當兩群典型里明顯分離。','全部20共同bin重疊仍約0.597–0.848；分箱依賴，非唯一重疊量。','行政區組成及正向空間自相關未控制；5.5未完成。','M04對照的方向／幅度依分類目的不同；不可據此換主模型。'],'research_followup':['5.3土地使用與設施','5.4負擔','5.5有限預先指定敏感度','5.6整合','Chapter6直接關聯另行授權'],'approved':False,'not_causal_or_significance_claim':True}
    save(root,'research_finding_05_candidate.json',candidate)
    teacher={'internal_characterization':'Chapter4/5.1已核准八事故組成分類及逐里距離解釋；低分離與方法依賴限制保持。','external_characterization':'五項非分群輸入顯示部分人口與主要道路輪廓：群2人口較密、群0年齡結構不同、群1主要道路比例較高。','limits':'道路密度較弱，分布重疊與地理組成限制，不能把三群充分對應三種都市環境或證明分群自然／因果／預測價值。','pending':'土地使用、設施、事故負擔與完整穩健性須5.3–5.6；連續與多變量直接關聯較適合Chapter6。'}
    save(root,'teacher_question_response.json',teacher)
    original_contract=gate.read(root/P47/'chapter5_external_comparison_contract.json')
    save(root,'unit53_handoff.json',{'unit':'5.3','execution_authorized':False,'local_technical_ready':True,'models':gate.MODEL_FP,'current_statistical_protocol':(OUT/'chapter5_external_comparison_protocol_approved_v1_0.json').as_posix(),'protocol_sha256':gate.sha(out/'chapter5_external_comparison_protocol_approved_v1_0.json'),'completed_variables':V,'comparisons':{'primary15':pairs.to_dict('records'),'comparison5':pd.read_csv(out/'comparison_model_pairwise_effect_sizes.csv').to_dict('records')},'population_and_road_profiles':(OUT/'external_cluster_profiles.json').as_posix(),'hypothesis_evidence':evidence,'remaining_B2_B3_contract_metadata':original_contract,'metadata_only_no_B2_B3_values':True,'source_year_and_coverage_limits':'OSM2025-01-01 fixed snapshot; B2/B3 mixed years/readiness as original contract; no full census claim','sensitivity_plan':gate.read(root/P51/'external_sensitivity_plan.json'),'sensitivity_execution_deferred':'5.5; finite one-factor comparisons only with separate execution authorization','Finding05':{'candidate':True,'approved':False},'GMM_external_comparison_enabled':False,'TrackB_authorized':False,'Full_ModeB':'unverified; original fixedZIP and licensing dependencies retained'})
if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];execute(root);synthesize(root)
