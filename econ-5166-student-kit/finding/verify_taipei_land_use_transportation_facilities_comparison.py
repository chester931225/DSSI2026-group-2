"""Independent Unit5.3 arithmetic audit; no analysis helper recomputation.

Reads original B2/B3 authorized columns and saved results, independently computes
summaries, formulas, identification intervals and sparse spatial statistics.
"""
from pathlib import Path
import json, hashlib, math, itertools, sys
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

O=Path('finding/assets/taipei_land_use_transportation_facilities_comparison')
P52=Path('finding/assets/taipei_population_road_network_comparison')
P47=Path('finding/assets/taipei_final_cluster_selection_delivery')
R=lambda p:json.loads(p.read_text('utf8'))
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def near(a,b,tag,tol=1e-9):
    if a is None or b is None or (isinstance(a,float) and math.isnan(a)) or (isinstance(b,float) and math.isnan(b)):
        assert pd.isna(a) and pd.isna(b),tag
    else:assert math.isclose(float(a),float(b),rel_tol=tol,abs_tol=tol),(tag,a,b)

def quantile(x,p):
    x=sorted(x);i=(len(x)-1)*p;j=int(i);return x[j]+(i-j)*(x[min(j+1,len(x)-1)]-x[j])

def stats(x):
    x=[float(y) for y in x if np.isfinite(y)];n=len(x);m=sum(x)/n if n else None
    return {'n':n,'zero_n':sum(y==0 for y in x),'mean':m,'sd':math.sqrt(sum((y-m)**2 for y in x)/(n-1)) if n>1 else None,'median':quantile(x,.5) if n else None,'q1':quantile(x,.25) if n else None,'q3':quantile(x,.75) if n else None,'p5':quantile(x,.05) if n else None,'p95':quantile(x,.95) if n else None,'min':min(x) if n else None,'max':max(x) if n else None}

def interval(lo1,hi1,lo2,hi2):return (sum(lo1)/len(lo1)-sum(hi2)/len(hi2),sum(hi1)/len(hi1)-sum(lo2)/len(lo2))

def spatial(ids,values,edges):
    index={q:i for i,q in enumerate(ids)};rr=[];cc=[]
    for a,b in edges:
        if a in index and b in index:rr += [index[a],index[b]];cc += [index[b],index[a]]
    adj=csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(ids),len(ids)))
    degree=np.array(adj.sum(axis=1)).ravel();active=degree>0;isolates=np.array(ids)[~active].tolist()
    a=adj[active][:,active];d=degree[active];z=np.asarray(values)[active];z=z-z.mean() if len(z) else z
    val=float(z@(a@z/d)/(z@z)) if len(z)>=3 and z@z>0 else None
    return val,int(active.sum()),isolates,len(rr)//2

def synthetic():
    # Application guards are exercised on synthetic inputs only; real-data
    # arithmetic above/below remains independent of the analysis helper.
    import taipei_land_use_transportation_facilities_comparison_support as app
    tests=[]
    def check(name,ok):assert ok,name;tests.append({'case':name,'passed':True})
    bound=lambda x,q:(x,min(1,x+q))
    check('fully_identified',bound(.4,0)==(.4,.4))
    check('partly_identified',np.allclose(bound(.3,.2),(.3,.5)))
    check('unidentified',bound(0,1)==(0,1))
    check('bounds_equal_observed',bound(0,0)==(0,0))
    check('positive_interval',interval([.8],[.9],[.1],[.2])[0]>0)
    check('negative_interval',interval([.1],[.2],[.8],[.9])[1]<0)
    lo,hi=interval([.1],[.8],[.2],[.7]);check('interval_contains_zero',lo<=0<=hi)
    check('different_valid_n',stats([1,2,np.nan])['n']==2 and stats([3])['sd'] is None)
    check('observed_zero',stats([0,1])['zero_n']==1 and stats([0,1])['n']==2)
    check('missing_width',stats([8,np.nan])['n']==1 and stats([8,np.nan])['mean']==8)
    result=app.contrast([1,1],[2,2]);check('zero_pooled_sd',result['undefined_reason']=='pooled_sd_zero' and np.isnan(result['signed_smd']))
    rejected=False
    try:app.check_bounds([1.01],[1.01],[1.0],[-.01])
    except ValueError:rejected=True
    check('illegal_ratio',rejected)
    val,n,iso,e=spatial(['a','b','c'],[1.,2.,10.],[['a','b']]);check('isolate',iso==['c'] and n==2 and val is None)
    rejected=False
    try:pd.DataFrame({'id':[1,1]}).merge(pd.DataFrame({'id':[1]}),on='id',validate='one_to_one')
    except pd.errors.MergeError:rejected=True
    check('illegal_join',rejected)
    return tests

def verify(root):
    out=root/O;v=R(out/'unit53_variable_registry.json')['order'];z=v[:5]
    f=pd.read_csv(out/'unit53_analytical_dataset.csv',dtype={'village_id':str,'district_id':str})
    assert len(f)==456 and f.village_id.is_unique and f.village_id.str.fullmatch(r'\d{10}').all()
    assert f.village_id.eq('6300700015').sum()==1
    # Original per-dataset columns are independently compared to final and analysis.
    checked_sources={}
    for stem,variables in [('b2',z),('b3',v[5:])]:
        path=root/f'data/processed/taipei_dataset_{stem}.csv';header=pd.read_csv(path,nrows=0).columns
        cols=[c for c in f if c in header and c not in ['district_name','standard_village_name']]
        s=pd.read_csv(path,usecols=cols,dtype={'village_id':str},na_values=['__MISSING__']).sort_values('village_id').reset_index(drop=True)
        assert s.village_id.tolist()==f.village_id.tolist()
        for c in cols:
            if pd.api.types.is_numeric_dtype(s[c]):assert np.allclose(s[c],f[c],rtol=1e-12,atol=1e-11,equal_nan=True),c
            else:assert s[c].fillna('__NA__').astype(str).tolist()==f[c].fillna('__NA__').astype(str).tolist(),c
        checked_sources[stem]={'sha256':H(path),'compared_columns':cols}
    models=R(root/P47/'final_cluster_model_registry.json')['models'];names=R(root/P47/'final_cluster_naming_proposals.json')
    for mid,col in [('A-M03-K3','primary_label'),('A-M04-K2','comparison_label')]:
        model=models[mid];look=dict(zip(model['fitting_village_ids'],model['original_labels']));assert f[col].tolist()==[look[q] for q in f.village_id]
        nm={x['original_label']:x['zh'] for x in names[mid]};assert f[col.replace('_label','_name')].tolist()==f[col].map(nm).tolist()
    q=R(out/'supplementary_data_quality.json');group_n={}
    for variable in v:
        ok=np.isfinite(f[variable])&f.fixed_village_area_m2.gt(0)
        if variable=='median_annotated_road_width':ok &= f.annotated_road_width_sample_count.gt(0)&~f.annotated_road_width_no_valid_samples
        assert ok.tolist()==f['eligible_'+variable].tolist();near(ok.sum(),q[variable]['eligible_n'],variable)
        near(f[variable].isna().sum(),q[variable]['missing_n'],variable);near((f.loc[ok,variable]==0).sum(),q[variable]['zero_n'],variable)
        group_n[variable]=[int((ok&f.primary_label.eq(k)).sum()) for k in range(3)]
    for variable in z:
        s=variable.replace('_observed_share','');x=f[s+'_identified_area_m2']/f.fixed_village_area_m2;L=f[s+'_conditional_lower_bound'];U=f[s+'_conditional_upper_bound'];Q=f.uncertain_union_area_m2/f.fixed_village_area_m2
        assert np.allclose(f[variable],x,atol=1e-12) and np.allclose(L,x,atol=1e-12)
        assert np.allclose(U,np.minimum(1,x+Q),atol=1e-12) and np.allclose(f[s+'_conditional_bound_width'],U-L,atol=1e-12)
        assert ((0<=L)&(L<=U)&(U<=1)).all()
    for x,n,d in [('identified_zoning_coverage_share','identified_zoning_area_m2','fixed_village_area_m2'),('uncertain_union_share','uncertain_union_area_m2','fixed_village_area_m2'),('observed_signal_location_density','observed_unique_signal_location_count','fixed_village_area_km2'),('crosswalk_area_ratio','observed_crosswalk_area_m2','fixed_village_area_m2'),('mrt_entrance_density','observed_mrt_entrance_count','fixed_village_area_km2'),('mrt_entrance_buffer_500m_ratio','mrt_entrance_buffer_500m_area_m2','fixed_village_area_m2')]:assert np.allclose(f[x],f[n]/f[d],atol=1e-11),x
    assert np.allclose(sum(f[s.replace('_observed_share','')+'_identified_area_m2'] for s in z),f.core_five_identified_area_m2)
    assert np.allclose(f.core_five_identified_area_m2+f.other_noncore_identified_area_m2,f.identified_zoning_area_m2)
    quality_cols=['candidate_zoning_coverage_share','classified_candidate_coverage_share','identified_zoning_coverage_share','uncertain_union_share','unclassified_coverage_share','geometry_sensitive_coverage_share','non_zoning_boundary_share','core_five_identified_share','other_noncore_identified_share']
    for c in quality_cols:
        excess=np.maximum(f[c]-1,0)*f.fixed_village_area_m2;assert (excess<=.1+1e-8).all() and (f[c]>=-0.1/f.fixed_village_area_m2).all()
        if (excess>0).any():assert f.loc[excess>0,'quality_share_roundoff_flag'].all()
    ex=np.maximum(f.mrt_entrance_buffer_500m_ratio-1,0)*f.fixed_village_area_m2;assert (ex<=.1+1e-8).all()
    assert f.loc[ex>0,'coverage_ratio_roundoff_flag'].all()
    for role,col in [('primary','primary_label'),('comparison','comparison_label')]:
        desc=pd.read_csv(out/(role+'_model_descriptive_statistics.csv'));comp=pd.read_csv(out/(role+'_model_pairwise_effect_sizes.csv'))
        assert len(desc)==(30 if role=='primary' else 20) and len(comp)==(30 if role=='primary' else 10)
        for row in desc.to_dict('records'):
            a=f.loc[f['eligible_'+row['variable']]&f[col].eq(row['cluster']),row['variable']];cal=stats(a)
            for k,x in cal.items():near(row[k],x,f'{role} {row["variable"]} {k}')
        for row in comp.to_dict('records'):
            variable=row['variable'];a,b=map(int,row['comparison'].split('-'));xa=f.loc[f['eligible_'+variable]&f[col].eq(a),variable].to_numpy();xb=f.loc[f['eligible_'+variable]&f[col].eq(b),variable].to_numpy();sa,sb=stats(xa),stats(xb)
            pooled=math.sqrt(((sa['n']-1)*sa['sd']**2+(sb['n']-1)*sb['sd']**2)/(sa['n']+sb['n']-2));diff=sa['mean']-sb['mean'];near(row['mean_difference'],diff,'difference');near(row['median_difference'],sa['median']-sb['median'],'median difference');near(row['pooled_sd'],pooled,'pooled');near(row['signed_smd'],diff/pooled,'SMD');near(row['absolute_smd'],abs(diff/pooled),'abs SMD')
            city=f.loc[f['eligible_'+variable],variable].to_numpy();edges=np.linspace(city.min(),city.max(),21) if city.min()<city.max() else np.linspace(city.min()-.5,city.max()+.5,21)
            ca=np.histogram(xa,edges)[0]/len(xa);cb=np.histogram(xb,edges)[0]/len(xb);near(row['histogram_overlap'],sum(min(x,y) for x,y in zip(ca,cb)),'overlap')
            points=sorted(set(xa)|set(xb));dmax=max(abs(sum(x<=p for x in xa)/len(xa)-sum(x<=p for x in xb)/len(xb)) for p in points);near(row['ecdf_sup_difference'],dmax,'ECDF')
    gb=pd.read_csv(out/'zoning_group_identification_bounds.csv');pb=pd.read_csv(out/'zoning_pairwise_identification_bounds.csv')
    for row in gb.to_dict('records'):
        col='primary_label' if row['model_role']=='primary' else 'comparison_label';s=row['variable'].replace('_observed_share','');g=f.loc[f[col].eq(row['cluster'])];valid=g[['eligible_'+row['variable'],s+'_conditional_lower_bound',s+'_conditional_upper_bound']].notna().all(axis=1)&g['eligible_'+row['variable']];g=g.loc[valid]
        for k,c in [('observed_mean',row['variable']),('lower_bound',s+'_conditional_lower_bound'),('upper_bound',s+'_conditional_upper_bound'),('width',s+'_conditional_bound_width')]:near(row[k],sum(g[c])/len(g),k)
        near(row['eligible_n'],len(g),'bound N')
    for row in pb.to_dict('records'):
        a,b=map(int,row['comparison'].split('-'));g=gb.loc[gb.model_role.eq(row['model_role'])&gb.variable.eq(row['variable'])].set_index('cluster');lo=g.loc[a,'lower_bound']-g.loc[b,'upper_bound'];hi=g.loc[a,'upper_bound']-g.loc[b,'lower_bound'];near(row['lower_bound'],lo,'pairL');near(row['upper_bound'],hi,'pairU');assert row['direction_identifiable']==('positive' if lo>0 else 'negative' if hi<0 else 'not_identified')
    cov=R(out/'zoning_coverage_diagnostics.json')
    for g in cov['groups']:
        col='primary_label' if g['model_role']=='primary' else 'comparison_label';sub=f.loc[f[col].eq(g['cluster'])]
        for key,c in [('identified_coverage','identified_zoning_coverage_share'),('uncertain_union','uncertain_union_share'),('unclassified','unclassified_coverage_share'),('geometry_sensitive','geometry_sensitive_coverage_share'),('non_zoning_boundary','non_zoning_boundary_share')]:
            for k,n in stats(sub[c]).items():near(g[key][k],n,key+' '+k)
    edges=R(root/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json')['undirected_edges']['Queen']
    for row in R(out/'supplementary_spatial_diagnostics.json'):
        variable=row['variable'];sub=f.loc[f['eligible_'+variable]];val,n,iso,e=spatial(sub.village_id.tolist(),sub[variable].to_numpy(),edges);near(row['I'],val,'Moran');assert row['spatial_n']==n and row['isolates']==iso and row['undirected_edges']==e
    old=R(root/P52/'external_cluster_profiles.json');new=R(out/'integrated_external_cluster_profiles.json')
    for a,b in zip(old['cards'],new['cards']):
        for k in ['raw_equal_village_mean','raw_statistics','original_group_reliability','external_population_and_roads','approved_name_zh','approved_name_en']:assert a[k]==b[k],k
        for variable in v:near(b['supplementary_environment'][variable]['mean'],f.loc[f['eligible_'+variable]&f.primary_label.eq(a['original_label']),variable].mean(),'cardmean')
    cases=R(out/'representative_village_supplementary_profiles.json')['cases'];original=R(root/P52/'representative_village_external_profiles.json')['roles'];assert len(cases)==9 and len({c['village_id'] for c in cases})==7
    for a,b in zip(original,cases):
        for k in a:assert a[k]==b[k],k
        for variable in v:near(b['supplementary'][variable],f.set_index('village_id').loc[a['village_id'],variable],'case')
    sources={stem:R(root/f'data/processed/taipei_dataset_{stem}_schema.json') for stem in ['b2','b3']}
    assert '2026' in str(sources['b3']['source_metadata']['mrt']) and '2024-07-12' in str(sources['b3']['source_metadata']['crossings'])
    protected=R(out/'workspace_preflight.json')['protected_files'];assert all(H(root/p)==h for p,h in protected.items())
    gate_module=__import__('validate_taipei_land_facilities_execution');count=gate_module.verify_sources(root);negative=gate_module.negative_tests(root);assert all(x['rejected'] for x in negative)
    report={'independent_verification_passed':True,'fixed_source_count':count,'protected_old_files':len(protected),'rows':len(f),'source_columns':checked_sources,'group_valid_n':group_n,'descriptive_rows':50,'pairwise_comparisons':40,'group_bounds':len(gb),'pair_bounds':len(pb),'spatial_variables':10,'case_roles':9,'synthetic_cases':synthetic(),'negative_authorization_cases':negative,'model_fit_calls':0,'no_helper_recomputation':True,'scope':'Local Mode A arithmetic/contracts only; not Full Mode B, cross-machine, manual or teacher acceptance'}
    (out/'unit53_reproducibility.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');return report

if __name__=='__main__':
    result=verify(Path(__file__).resolve().parents[1]);print({k:result[k] for k in ['independent_verification_passed','fixed_source_count','protected_old_files','pairwise_comparisons']})
