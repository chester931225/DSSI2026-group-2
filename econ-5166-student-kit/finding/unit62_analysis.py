"""Unit6.2 finite, descriptive association analysis. No accident-outcome models.
X-only projections for VIF are explicitly logged and cached by design/sample.
"""
import itertools,json,datetime,hashlib
import numpy as np,pandas as pd
from scipy.stats import rankdata
from scipy.spatial.distance import cdist
from unit62_control import *

def pair(x,y,w=None):
    x=np.asarray(x,float);y=np.asarray(y,float);w=np.ones(len(x)) if w is None else np.asarray(w,float)
    valid=np.isfinite(x)&np.isfinite(y)&np.isfinite(w)&(w>0);x=x[valid];y=y[valid];w=w[valid]
    if len(x)<2:return np.nan,'insufficient N'
    xm=np.sum(w*x)/w.sum();ym=np.sum(w*y)/w.sum();xx=x-xm;yy=y-ym;vx=np.sum(w*xx**2);vy=np.sum(w*yy**2)
    if vx<=0:return np.nan,'constant X'
    if vy<=0:return np.nan,'constant Y'
    return float(np.clip(np.sum(w*xx*yy)/np.sqrt(vx*vy),-1,1)),None
def quantiles(x):
    x=np.asarray(x,float);edges=np.unique(np.quantile(x,[0,.25,.5,.75,1],method='linear'))
    if len(edges)==1:return np.zeros(len(x),int),edges
    return np.asarray(pd.cut(x,edges,labels=False,include_lowest=True,right=True),int),edges
def denom(y):
    if y in A8:return y.removesuffix('_ratio')+'_denominator'
    if y=='mean_injuries_per_accident':return 'injuries_valid_accident_count'
    if y.startswith('T5_'):return 'T5_n'
    if y.startswith('C4_'):return 'C4_n'
    return None
def sample(d,x,y):
    ok=np.isfinite(d[x].to_numpy(float))&np.isfinite(d[y].to_numpy(float));N=denom(y)
    if N:ok &=d[N].to_numpy(float)>0
    return d.loc[ok].copy()
def quality(x):
    return 'Core; registered stocks / fixed OSM, not traffic exposure' if x in CORE else ('Measurement-limited B2 identified class area / full fixed area; unknown not0' if x in LAND else ('Time-limited MRT2026 after2024–2025' if x.startswith('mrt') else 'Supplementary facilities; incomplete coverage / mixed source dates'))
def correlation(d,x,y,pid):
    s=sample(d,x,y);r,reason=pair(s[x],s[y]);rho,rankreason=pair(rankdata(s[x],method='average'),rankdata(s[y],method='average'))
    n=denom(y);missingX=d[x].isna();missingY=d[y].isna();areaX=[CORE[0],CORE[3],FAC[0],FAC[1],FAC[3],FAC[4]]+LAND
    return {'pair_id':pid,'X':x,'Y':y,'X_role':'Core' if x in CORE else ('Measurement-limited' if x in LAND else ('Time-limited' if x.startswith('mrt') else 'Supplementary')),'Y_dimension':'Time' if y in A8[:4] else ('Location' if y==A8[4] else ('Collision' if y in A8[5:] else 'Burden')),'skeleton_N':len(d),'X_valid_N':int((~missingX).sum()),'Y_valid_N':int((~missingY).sum()),'N':len(s),'missing_X_only':int((missingX&~missingY).sum()),'missing_Y_only':int((missingY&~missingX).sum()),'missing_both':int((missingX&missingY).sum()),'zero_denominator_exclusions':int(d[n].eq(0).sum()) if n else 0,'other_illegal_exclusions':int(len(d)-len(s)-(missingX|missingY).sum()-((~(missingX|missingY))&d[n].eq(0)).sum()) if n else int(len(d)-len(s)-(missingX|missingY).sum()),'pearson':r,'spearman':rho,'absolute_difference':abs(r-rho),'direction_agreement':bool(r*rho>=0) if np.isfinite(r) and np.isfinite(rho) else None,'method_difference_ge_015':bool(abs(r-rho)>=.15),'near_zero_vs_larger':bool((abs(r)<.1 and abs(rho)>=.3) or (abs(rho)<.1 and abs(r)>=.3)),'X_zero_N':int(s[x].eq(0).sum()),'Y_zero_N':int(s[y].eq(0).sum()),'X_tie_fraction':1-s[x].nunique()/len(s) if len(s) else np.nan,'Y_tie_fraction':1-s[y].nunique()/len(s) if len(s) else np.nan,'shared_area':x in areaX and y==CS[3],'dependent_burden_source':y in CS,'quality':quality(x),'hypothesis_link':';'.join(h for xx,yy,h in COREPAIRS if xx==x and yy==y) or 'exploratory only','NA_reason':reason or rankreason,'interpretation':'Observed pairwise equal-village association; no causal, adjusted-model or significance claim'}

def registries(d):
    outcomes=read(PREV/'association_outcome_registry.json')['outcomes'];oldx=read(PREV/'association_explanatory_registry.json')['variables'];rows=[]
    for v in XS+YS:
        source=next((r for r in oldx if r['variable']==v),None) or next(r for r in outcomes if r['outcome']==v)
        rows.append({'variable':v,'type':'X' if v in XS else 'Y','role':quality(v) if v in XS else source['role'],'unit':source.get('unit','count / original ratio per outcome'),'denominator':source.get('denominator','see original measurement contract'),'report_increment':INCREMENTS.get(v),'source_file':'data/processed/association/taipei_association_pooled.csv','source_sha256':PINS['data/processed/association/taipei_association_pooled.csv'],'definition':source.get('definition',source.get('limitation','original definition')),'missing':'__MISSING__ parsed asNA; no imputation; true zero retained','primary_sample':'S0 pooled456; pairwise valid; equal village'})
    for r in rows:
        if r['variable'] in LAND:r['definition']='original identified class area / full fixed village area, NOT identified-total area';r['denominator']='fixed_village_area_m2'
    csv('exploratory_variable_registry.csv',rows)
    inv=pd.read_csv(U58/'full_variable_inventory.csv');b2=[]
    for v in LAND:
        c=v.removesuffix('_observed_share');assert np.allclose(d[v],d[c+'_identified_area_m2']/d.fixed_village_area_m2,atol=1e-12)
        b2.append({'variable':v,'definition':str(inv.loc[inv.source_column.eq(v),'definition'].iloc[0]),'identity_max_abs_error':float(np.max(abs(d[v]-d[c+'_identified_area_m2']/d.fixed_village_area_m2))),'source_columns':[c+'_identified_area_m2','fixed_village_area_m2',c+'_conditional_lower_bound',c+'_conditional_upper_bound'],'N':int(d[v].notna().sum()),'zero_N':int(d[v].eq(0).sum()),'coverage':'identified_zoning_coverage_share','uncertain_area':'uncertain_union_area_m2','unchanged':True})
    keep=['village_id','identified_zoning_area_m2','fixed_village_area_m2','identified_zoning_coverage_share','uncertain_union_area_m2']+[c for c in d if any(c.startswith(v.removesuffix('_observed_share')) for v in LAND) and any(s in c for s in ['conditional_','zero_flag','interpretation_state','observed_share'])]
    csv('B2_measurement_context.csv',d[keep]);save('measurement_limitations.json',{'B2':b2,'B2_threshold_correlations':'Not predeclared; not run','B2_bounds':'Original village fraction L/U and original group-difference bounds are NOT correlation bounds','TL10':read(PREV/'TL10_denominator_audit.json'),'T5':'06–09 /09–17 /17–19 /19–22 /22–06; lengths3/8/2/3/8h; original A8 morning07–09 distinct','facilities':read(U58/'association_source_suitability_registry.json'),'MRT':'2026 spatial snapshot vs2024–2025 accident data; not concurrent causal facility effect','no_definition_changes':True})
    desc=[]
    for v in XS+YS:
        s=d[v].dropna();q=s.quantile([.01,.05,.25,.5,.75,.95,.99],interpolation='linear');iq=q.loc[.75]-q.loc[.25];N=denom(v)
        desc.append({'variable':v,'N':len(s),'missing':int(d[v].isna().sum()),'zero_N':int(s.eq(0).sum()),'mean':s.mean(),'sd_ddof1':s.std(ddof=1),'min':s.min(),'P1':q.loc[.01],'P5':q.loc[.05],'P25':q.loc[.25],'P50':q.loc[.5],'P75':q.loc[.75],'P95':q.loc[.95],'P99':q.loc[.99],'max':s.max(),'IQR':iq,'skew_descriptive':s.skew(),'outside_1_5IQR_N':int(((s<q.loc[.25]-1.5*iq)|(s>q.loc[.75]+1.5*iq)).sum()),'denominator':N,'denominator_sum':d[N].sum() if N else np.nan,'denominator_min':d[N].min() if N else np.nan,'denominator_median':d[N].median() if N else np.nan,'quality':quality(v) if v in XS else 'source missing / effective N retained; no exposure risk'})
    csv('descriptive_statistics.csv',desc);save('descriptive_policy.json',{'IQR_flag':'1.5×IQR only descriptive; no removal/Winsorize','quantiles':'linear','SD':'ddof1','missing':'__MISSING__','group_boundaries':'frozen protocol; ties not split','no_automatic_outliers_excluded':True})
    checkpoint('04_variables_samples',['180Pearson/Spearman','scatter registry','geography','design diagnostics'])

def primary(d):
    rows=[correlation(d,x,y,f'P{i*12+j+1:03d}') for i,x in enumerate(XS) for j,y in enumerate(YS)];csv('primary_cross_dataset_correlations.csv',rows);r=pd.DataFrame(rows)
    for value,name in [('pearson','pearson_correlation_matrix.csv'),('spearman','spearman_correlation_matrix.csv'),('N','pairwise_valid_n_matrix.csv')]:r.pivot(index='X',columns='Y',values=value).reindex(index=XS,columns=YS).reset_index().to_csv(OUT/name,index=False,encoding='utf-8-sig')
    csv('pearson_spearman_diagnostics.csv',r[['pair_id','X','Y','pearson','spearman','absolute_difference','direction_agreement','method_difference_ge_015','near_zero_vs_larger','X_zero_N','Y_zero_N','X_tie_fraction','Y_tie_fraction','quality']]);checkpoint('05_primary_correlations',['predefined scatter / profiles','geography','X design / measurement'])

def scatter_profiles(d):
    main=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');core=[{'X':x,'Y':y,'H':h,'role':'prespecified core','pair_id':main.loc[(main.X==x)&(main.Y==y),'pair_id'].iloc[0]} for x,y,h in COREPAIRS]
    fixed=[(CS[0],CS[1]),('mean_monthly_population',CS[0]),('osm_road_length_km',CS[0]),(LAND[0],'intersection_ratio'),(FAC[3],'pedestrian_collision_ratio')]
    extra=[{'X':x,'Y':y,'role':'Exploratory diagnostic','selection':'predefined measurement / scale / dependence example'} for x,y in fixed];used={(r['X'],r['Y']) for r in core+extra}
    for r in main.sort_values(['absolute_difference','pair_id'],ascending=[False,True]).itertuples():
        if (r.X,r.Y) not in used:extra.append({'X':r.X,'Y':r.Y,'role':'Exploratory diagnostic','selection':'pre-frozen method-discrepancy ordering','pair_id':r.pair_id});used.add((r.X,r.Y))
        if len(extra)==12:break
    save('core_scatterplot_registry.json',{'core':core,'supplementary':extra,'core9_all_retained':True,'extra_cap12':12,'selection_changes_primary_hypotheses':False,'selection_rule_pre_frozen':True})
    profiles=[];bounds=[]
    for r in core:
        s=sample(d,r['X'],r['Y']);g,edges=quantiles(s[r['X']]);bounds.append({'X':r['X'],'Y':r['Y'],'edges':edges.tolist(),'actual_groups':int(len(np.unique(g))),'sample_N':len(s),'ties_split':False})
        for group in sorted(set(g)):
            z=s.iloc[np.flatnonzero(g==group)];y=z[r['Y']];N=denom(r['Y']);profiles.append({'pair_id':r['pair_id'],'X':r['X'],'Y':r['Y'],'group':f'Q{group+1}','lower':float(edges[group]),'upper':float(edges[group+1]) if len(edges)>1 else float(edges[0]),'N':len(z),'X_median':z[r['X']].median(),'Y_mean':y.mean(),'Y_median':y.median(),'Y_P25':y.quantile(.25),'Y_P75':y.quantile(.75),'valid_accidents_sum':z[N].sum() if N else np.nan})
    csv('quantile_group_descriptive_profiles.csv',profiles);save('quantile_boundary_registry.json',bounds);checkpoint('06_scatter_profiles',['180geographic associations','design diagnostics','fullcomposition'])

def geographic(d):
    rows=[];means=[];decomp=[];individual=[]
    for i,x in enumerate(XS):
        for j,y in enumerate(YS):
            pid=f'P{i*12+j+1:03d}';s=sample(d,x,y);g=s.groupby('district_name',sort=True);xm=g[x].transform('mean');ym=g[y].transform('mean');wx=s[x]-xm;wy=s[y]-ym
            rw,reason=pair(wx,wy);rx=pd.Series(rankdata(s[x],method='average'),index=s.index);ry=pd.Series(rankdata(s[y],method='average'),index=s.index);rwr,_=pair(rx-rx.groupby(s.district_name).transform('mean'),ry-ry.groupby(s.district_name).transform('mean'))
            agg=g.agg(mx=(x,'mean'),my=(y,'mean'),n=('village_id','size'));be,_=pair(agg.mx,agg.my);bw,_=pair(agg.mx,agg.my,agg.n);br,_=pair(rankdata(agg.mx),rankdata(agg.my));full,_=pair(s[x],s[y]);fullrho,_=pair(rx,ry)
            covT=float(((s[x]-s[x].mean())*(s[y]-s[y].mean())).sum()/len(s));covW=float((wx*wy).sum()/len(s));covB=float((agg.n*(agg.mx-s[x].mean())*(agg.my-s[y].mean())).sum()/len(s));error=abs(covT-covW-covB);assert error<=1e-10*max(1,abs(covT),abs(covW),abs(covB))
            rows.append({'pair_id':pid,'X':x,'Y':y,'N':len(s),'districts':len(agg),'full_r':full,'full_rho':fullrho,'within_r':rw,'district_adjusted_rank_association':rwr,'between_equal_district_r':be,'between_villageN_weighted_r':bw,'between_equal_district_rho':br,'direction_reversal':full*rw<0,'material_direction_reversal':full*rw<0 and min(abs(full),abs(rw))>=.1,'abs_within_minus_full':abs(rw)-abs(full),'within_NA_reason':reason,'meaning':'pair-sample district demeaning; not multivariable REG-S3'})
            decomp.append({'pair_id':pid,'X':x,'Y':y,'N':len(s),'cov_total_N':covT,'cov_within_N':covW,'cov_between_N':covB,'identity_absolute_error':error,'correlations_are_not_additive':True,'no_fraction_explained_claim':True})
            for district,z in agg.iterrows():means.append({'pair_id':pid,'district':district,'N':int(z.n),'X_mean':z.mx,'Y_mean':z.my})
            if (x,y) in {(xx,yy) for xx,yy,_ in COREPAIRS}:
                for district,z in g:
                    r,why=pair(z[x],z[y]);rr,rwhy=pair(rankdata(z[x]),rankdata(z[y]));eligible=len(z)>=10
                    individual.append({'pair_id':pid,'X':x,'Y':y,'district':district,'N':len(z),'pearson':r if eligible else np.nan,'spearman':rr if eligible else np.nan,'NA_reason':why or rwhy if eligible else 'districtN<10','N_rule':'per-district display only, not city sample exclusion'})
    csv('within_district_correlations.csv',[{k:r[k] for k in ['pair_id','X','Y','N','districts','within_r','district_adjusted_rank_association','within_NA_reason']} for r in rows]);csv('between_district_correlations.csv',[{k:r[k] for k in ['pair_id','X','Y','N','districts','between_equal_district_r','between_villageN_weighted_r','between_equal_district_rho']} for r in rows]);csv('geographic_association_comparison.csv',rows);csv('district_pair_means.csv',means);csv('within_between_covariance_decomposition.csv',decomp);csv('core_district_specific_correlations.csv',individual);checkpoint('07_geographic',['X-only collinearity','measurement scales','full composition'])

def matrix_info(X,continuous_indices):
    X=np.asarray(X,float);sing=np.linalg.svd(X,compute_uv=False);rank=int(np.linalg.matrix_rank(X));scaled=X.copy()
    for j in continuous_indices:
        sd=scaled[:,j].std(ddof=0)
        if sd>0:scaled[:,j]=(scaled[:,j]-scaled[:,j].mean())/sd
    return {'N':len(X),'columns':X.shape[1],'rank':rank,'singular_values':sing,'condition_original_units':float(np.linalg.cond(X)),'condition_continuous_zscore':float(np.linalg.cond(scaled)),'constant_column_indices':[j for j in range(X.shape[1]) if np.ptp(X[:,j])==0],'exact_rank_deficiency':rank<X.shape[1],'scaling':'Continuous predictors centered / populationSD scaled; intercept and district0/1 dummies unchanged; not new research variables'}

def designs(d):
    env=[]
    for i,x in enumerate(XS):
        for y in XS[i+1:]:
            s=d[[x,y]].dropna();r,why=pair(s[x],s[y]);rho,rwhy=pair(rankdata(s[x]),rankdata(s[y]));env.append({'X':x,'Y':y,'N':len(s),'pearson':r,'spearman':rho,'NA_reason':why or rwhy})
    csv('environmental_variable_correlations.csv',env)
    primary=read(PREV/'association_model_specification_registry.json')['models'];main=[m for m in primary if m['role']=='primary'];cache={};projection=[];vifs=[];details=[];elig=[]
    def design(s,name,fe,extra=None,within=False):
        variables=CORE+(extra or []);ids=s.village_id.tolist();D=pd.get_dummies(s.population_district_code,drop_first=True,dtype=float).to_numpy() if fe else np.empty((len(s),0));values=s[CORE].to_numpy(float)
        for v in extra or []:values=np.column_stack([values,np.log(s.fixed_village_area_km2) if v=='log_fixed_area' else s[v].to_numpy(float)])
        if within:
            values=values-pd.DataFrame(values,index=s.index).groupby(s.district_name).transform('mean').to_numpy();X=values.copy();names=variables.copy();cont=list(range(len(variables)))
        else:X=np.column_stack([np.ones(len(s)),values,D]);names=['Intercept']+variables+[f'district={c}' for c in sorted(s.population_district_code.unique())[1:]] if fe else ['Intercept']+variables;cont=list(range(1,1+len(variables)))
        key=hashlib.sha256(X.astype('<f8').tobytes()+'|'.join(ids).encode()).hexdigest()
        if key in cache:return cache[key]
        info=matrix_info(X,cont);incrementX=X.copy()
        for j,v in zip(cont,variables):incrementX[:,j]/=INCREMENTS.get(v,1)
        info.update(design=name,design_id=key,column_names=names,condition_reporting_increment_scale=float(np.linalg.cond(incrementX)),sample_village_ids=ids,within_design=within);details.append(info)
        # All dependent variables below are X only. No accident outcomes are projected.
        for j,v in zip(cont,variables):
            target=X[:,j];others=np.delete(X,j,axis=1);call={'projection_id':f'XP{len(projection)+1:03d}','design_id':key,'dependent_X':v,'regressor_columns':[n for k,n in enumerate(names) if k!=j],'rows':len(s),'purpose':'X-only VIF projection; not accident-outcome model','status':'started'};projection.append(call);save('X_projection_ledger.json',{'projection_count':len(projection),'calls':projection,'accident_outcome_fits':0})
            coef=np.linalg.lstsq(others,target,rcond=None)[0];SSE=float(np.sum((target-others@coef)**2));TSS=float(np.sum((target-target.mean())**2));vif=np.inf if SSE<=1e-12*TSS else TSS/SSE;reason='constant X' if TSS<=0 else ('exact / numerical collinearity' if not np.isfinite(vif) else None);call.update(status='completed',SSE=SSE,TSS=TSS)
            vifs.append({'design':name,'design_id':key,'variable':v,'N':len(s),'VIF':vif if TSS>0 else np.nan,'R_squared':1-SSE/TSS if TSS>0 else np.nan,'flag_ge5':bool(vif>=5),'flag_ge10':bool(vif>=10),'within_VIF':within,'reason':reason,'dependent_variable_is_X':True})
        save('X_projection_ledger.json',{'projection_count':len(projection),'calls':projection,'accident_outcome_fits':0});cache[key]=info;return info
    common=d.dropna(subset=CORE);design(common,'REG-S2 full456',False);s3=design(common,'REG-S3 full456',True);design(common,'Within-district coreX VIF',False,within=True);design(common,'REG-S3 count free logA',True,['log_fixed_area'])
    width=d.dropna(subset=CORE+[FAC[2]]);design(width,'REG-S3 matched width453',True);design(width,'REG-S4 rear matched width453',True,[FAC[2]]);design(d.dropna(subset=CORE+FAC[:2]),'REG-S4 signal+crosswalk',True,FAC[:2])
    for m in main+[next(m for m in primary if m['model_id']=='M-C4-S3-E')]:
        y=m['outcome'];mask=d[CORE].notna().all(axis=1)
        if m['family']=='composition':mask &=d[y+'_n'].gt(0);cells=[f'{y}_{j}_count' for j in range(5 if y=='T5' else 4)];present=bool((d.loc[mask,cells].sum()>0).all());Nfield=y+'_n'
        else:
            mask &=d[y].notna()
            if m['family']=='fractional':mask &=d[denom(y)].gt(0)
            cells=[];present=True;Nfield=denom(y)
        if m['free_area_term']!='none' or m['offset']!='none':mask &=d.fixed_village_area_km2.gt(0)
        s=d.loc[mask];inf=design(s,'model-specific '+m['model_id'],True,['log_fixed_area'] if m['free_area_term']!='none' else [])
        mult=4 if y=='T5' else (3 if y=='C4' else 1);elig.append({'model_id':m['model_id'],'outcome':y,'role':m['role'],'eligible_N':len(s),'design_columns':inf['columns'],'design_rank':inf['rank'],'parameters':inf['columns']*mult,'composition_categories_present':present,'offset':m['offset'],'free_area':m['free_area_term'],'effective_N_field':Nfield,'excluded_village_ids':d.loc[~mask,'village_id'].tolist(),'design_id':inf['design_id'],'rank_ready':inf['rank']==inf['columns'],'zero_cells':int(d.loc[mask,cells].eq(0).sum().sum()) if cells else None,'convergence_claim':False,'readiness':'Data/design ready; high-dimensional synthetic test and Unit63 authorization required' if present and inf['rank']==inf['columns'] else 'Blocked; preserve explicit issue'})
    csv('vif_diagnostics.csv',vifs);save('design_matrix_diagnostics.json',{'unique_designs':details,'X_only_projection_count':len(projection),'no_accident_outcome_regression':True,'dummy_VIF_not_reason_to_remove_district':True});csv('primary_model_sample_eligibility.csv',elig);save('unit63_model_readiness.json',{'models':elig,'REG_S3_base_dimension':17,'C4_dimension':51,'T5_dimension':68,'nonlinear_convergence_not_implied_by_full_rank':True,'high_dimensional_synthetic_tests':'Deferred until Unit63 authorization; not executed','existing_scalar_synthetic_validation':'Unit61 small artificial tests retained; no new fits here','X_only_projection_count':len(projection),'new_substantive_variables':0});checkpoint('08_multicollinearity',['shared denominator diagnostics','composition','data quality and evidence'])

def scale(d):
    pairs=[('mean_monthly_population',CS[0]),(CORE[0],CS[3]),('osm_road_length_km',CS[0]),(CORE[3],CS[3])]+[('fixed_village_area_km2',v) for v in ['mean_monthly_population','osm_road_length_km',CS[0],CORE[0],CORE[3],CS[3]]]
    rows=[]
    for x,y in pairs:
        s=d[[x,y]].dropna();r,reason=pair(s[x],s[y]);rho,_=pair(rankdata(s[x]),rankdata(s[y]));rows.append({'X':x,'Y':y,'N':len(s),'pearson':r,'spearman':rho,'NA_reason':reason,'interpretation':'Scale changes target; difference alone does not prove denominator-induced bias'})
    csv('shared_denominator_diagnostics.csv',rows);csv('original_quantity_density_comparison.csv',rows[:4]);dep=[]
    for x,y in itertools.combinations(CS,2):
        s=sample(d,x,y);r,why=pair(s[x],s[y]);rho,_=pair(rankdata(s[x]),rankdata(s[y]));dep.append({'X':x,'Y':y,'N':len(s),'pearson':r,'spearman':rho,'dependence':'Same accident records / shared numerator / part-whole; not independent validations','NA_reason':why})
    err=float(np.max(abs(d.injuries_observed_sum-d.injuries_valid_accident_count*d.mean_injuries_per_accident)));assert err<1e-8
    csv('accident_burden_dependence.csv',dep);save('measurement_identity_checks.json',{'injuries_J_equals_Nvalid_times_mean_max_abs_error':err,'population_density_identity':float(np.max(abs(d.population_density-d.mean_monthly_population/d.fixed_village_area_km2))),'road_density_identity':float(np.max(abs(d.osm_road_density-d.osm_road_length_km/d.fixed_village_area_km2))),'accident_density_identity':float(np.max(abs(d[CS[3]]-d[CS[0]]/(2*d.fixed_village_area_km2)))),'no_area_regression_or_offset_fit':True});checkpoint('09_shared_denominators',['T5 / C4 complete descriptive profiles','lowN / weighted diagnostics','integration'])

def compositions(d):
    components=[];profilefiles={};low=[]
    for fam,J,xs in [('T5',5,CORE[1:3]),('C4',4,[CORE[4],CORE[3],CORE[0]])]:
        raw=[f'{fam}_{j}_raw' for j in range(J)];counts=[f'{fam}_{j}_count' for j in range(J)];N=fam+'_n';s=d.loc[d[N]>0];assert np.max(abs(s[raw].sum(axis=1)-1))<1e-10;rows=[]
        for x in ['CITY']+xs:
            grp,edges=(np.zeros(len(s),int),np.array([0,1])) if x=='CITY' else quantiles(s[x]);s=s.copy();s['_temporary_quantile_group']=grp
            for threshold in ([1,10,20] if fam=='T5' and x!='CITY' else [1]):
                for group,z0 in s.groupby('_temporary_quantile_group'):
                    z=z0[z0[N]>=threshold]
                    eq=z[raw].mean().to_numpy();weighted=z[counts].sum().to_numpy()/z[N].sum() if len(z) else np.full(J,np.nan)
                    for weighting,values in [('equal village',eq),('valid-accident denominator',weighted)]:
                        rr={'family':fam,'X':x,'group':'CITY' if x=='CITY' else f'Q{group+1}','N_threshold':threshold,'N':len(z),'excluded_N':len(z0)-len(z),'effective_accidents':int(z[N].sum()),'X_mean':z[x].mean() if x!='CITY' else np.nan,'X_median':z[x].median() if x!='CITY' else np.nan,'lower':float(edges[group]),'upper':float(edges[group+1]),'weighting':weighting,'composition_sum':float(values.sum()) if len(z) else np.nan,'fixed_main_quantile_boundaries':True,**{f'component_{j}':values[j] for j in range(J)}}
                        if threshold==1:rows.append(rr)
                        else:low.append(rr)
        csv(f'{fam.lower()}_complete_composition_profiles.csv',rows);profilefiles[fam]=rows
        for x in CORE:
            for y in raw:
                z=sample(d,x,y);r,why=pair(z[x],z[y]);rho,_=pair(rankdata(z[x]),rankdata(z[y]));components.append({'X':x,'Y':y,'family':fam,'N':len(z),'pearson':r,'spearman':rho,'NA_reason':why,'role':'bounded supplemental composition description; not independent hypothesis','closure_warning':True})
    csv('composition_component_correlations.csv',components);csv('T5_low_denominator_composition_profiles.csv',low)
    save('preserved_joint_distribution_registry.json',{'families':['T24','TC20','TL10','CL8','TCL40','WD24','WE24'],'source':'Original pooled/annual829fields + U57 complete figures and distributions; exact prior hashes protected','new_large_X_joint_matrix':False,'original_figures':{p.name:sha(p) for p in (ROOT/'finding/assets/taipei_clustering_design_reassessment').glob('0[4-6]-*.png')}})
    checkpoint('10_full_compositions',['low denominator / weighted40','annual data readiness','research interpretation'])

def quality_diagnostics(d):
    rows=[];weighted=[];excluded=[]
    for x,y,_ in COREPAIRS[:4]:
        s=sample(d,x,y);base,_=pair(s[x],s[y]);N=denom(y)
        for threshold in [1,10,20]:
            z=s[s[N]>=threshold];r,why=pair(z[x],z[y]);rho,_=pair(rankdata(z[x]),rankdata(z[y]));rows.append({'X':x,'Y':y,'threshold':threshold,'N':len(z),'excluded_N':len(s)-len(z),'pearson':r,'spearman':rho,'delta_r':r-base,'NA_reason':why,'denominator':N})
            for district,count in s.loc[s[N]<threshold].groupby('district_name').size().items():excluded.append({'X':x,'Y':y,'threshold':threshold,'district':district,'excluded_N':int(count)})
    for x in CORE:
        for y in A8:
            s=sample(d,x,y);r,why=pair(s[x],s[y]);rw,wreason=pair(s[x],s[y],s[denom(y)]);weighted.append({'X':x,'Y':y,'N':len(s),'equal_r':r,'weighted_r':rw,'delta_r':rw-r,'weight':denom(y),'weight_sum':s[denom(y)].sum(),'NA_reason':why or wreason,'weighted_Spearman':'not defined or executed','interpretation':'valid-denominator weighted descriptive association; not inverse-variance or grouped model'})
    csv('low_denominator_diagnostics.csv',rows);csv('lowN_exclusions_by_district.csv',excluded);csv('denominator_weighted_correlations.csv',weighted)
    annual=pd.read_csv(ROOT/'data/processed/association/taipei_association_annual.csv',dtype={'village_id':str},na_values=['__MISSING__']);readiness=[]
    for year,z in annual.groupby('year'):readiness.append({'year':int(year),'rows':len(z),'villages':z.village_id.nunique(),'count_zero_rows':int(z[CS[0]].eq(0).sum()),'T5_positiveN':int(z.T5_n.gt(0).sum()),'C4_positiveN':int(z.C4_n.gt(0).sum()),'validN_offset_positive':int(z.injuries_valid_accident_count.gt(0).sum()),'area_time_offset_positive':int(z.fixed_village_area_km2.gt(0).sum()),'B1':'true yearly12-month measurements','B2_B3':'fixed snapshots repeated; MRT2026 late'})
    save('annual_alternative_data_readiness.json',{'annual':readiness,'annual_correlations_run':False,'S1_S3':'Original per-feature A8 and C alternatives retained;18model ceiling conditional on sample/area/environment compatibility','U57_full_compositions':'S0only; no S1–S3 T5/C4 arrays generated','R20':'Existing C only; excludeTrue10 retainUnknown418','source_registry':{'path':(U58/'association_sensitivity_source_registry.json').relative_to(ROOT).as_posix(),'sha256':sha(U58/'association_sensitivity_source_registry.json')},'Unit65_models_executed':0})
    # Outcome-blind original representative-point geometry; no bandwidth search.
    w=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');xy=np.asarray(w['representative_points_m']);D=cdist(xy,xy);np.fill_diagonal(D,np.inf);support=[];detail=[]
    for h in [500,1000,2000]:
        degree=(D<h).sum(axis=1);r=D/h;t=np.maximum(1-r,0)
        for name,K in [('Bartlett',t),('Wendland',np.where(np.isfinite(r),t**4*(1+4*np.where(np.isfinite(r),r,0)),0))]:
            sw=K.sum(axis=1);sq=(K*K).sum(axis=1);eff=np.divide(sw*sw,sq,out=np.zeros(len(sw)),where=sq>0);support.append({'cutoff_m':h,'kernel':name,'pair_count':int(degree.sum()/2),'neighbors_mean':degree.mean(),'neighbors_median':np.median(degree),'neighbors_P5':np.quantile(degree,.05),'neighbors_P25':np.quantile(degree,.25),'neighbors_P75':np.quantile(degree,.75),'neighbors_P95':np.quantile(degree,.95),'isolated_N':int((degree==0).sum()),'isolated_share':float((degree==0).mean()),'offdiagonal_weight_sum_total':float(sw.sum()),'offdiagonal_weight_sum_median':float(np.median(sw)),'offdiagonal_weight_sum_P5':float(np.quantile(sw,.05)),'offdiagonal_weight_sum_P95':float(np.quantile(sw,.95)),'offdiagonal_weight_below1_N':int((sw<1).sum()),'effective_nonself_neighbor_median':float(np.median(eff)),'diagonal_weight':1})
            detail.extend({'village_id':vid,'cutoff_m':h,'kernel':name,'nonself_neighbors':int(n),'offdiagonal_weight_sum':float(ww),'effective_nonself_neighbors':float(ne)} for vid,n,ww,ne in zip(w['village_id_order'],degree,sw,eff))
    csv('spatial_neighborhood_by_village.csv',detail);save('spatial_neighborhood_support.json',{'CRS':'originalEPSG3826 meters','coordinate_source_SHA':sha(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json'),'support':support,'selection':'Wendland1000 retained from approval; no outcome-based bandwidth selection','qualification':'Count neighbors alone overstates effective Wendland support; nonself weight sums and concentration reported; no claim spatial asymptotics established','real_residuals_used':False})
    checkpoint('11_quality_and_support',['sixH / cross-track evidence','independent validation','Notebook / report / STOP'])

def integration():
    main=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');geo=pd.read_csv(OUT/'geographic_association_comparison.csv');wt=pd.read_csv(OUT/'denominator_weighted_correlations.csv');low=pd.read_csv(OUT/'low_denominator_diagnostics.csv');parts=[]
    for x,y,h in COREPAIRS:
        r=main.loc[(main.X==x)&(main.Y==y)].iloc[0];g=geo.loc[geo.pair_id==r.pair_id].iloc[0];ww=wt.loc[(wt.X==x)&(wt.Y==y)];nn=low.loc[(low.X==x)&(low.Y==y)&low.threshold.eq(20)];status='Geographic sensitivity' if bool(g.material_direction_reversal) or abs(g.within_r-r.pearson)>=.15 else ('Weak exploratory association' if max(abs(r.pearson),abs(r.spearman))<.1 else ('Mixed exploratory evidence' if r.pearson*r.spearman<0 else 'Descriptive evidence consistent with proposed question'))
        parts.append({'H':h,'X':x,'Y':y,'N':int(r.N),'pearson':r.pearson,'spearman':r.spearman,'within_r':g.within_r,'adjusted_rank':g.district_adjusted_rank_association,'weighted_r':ww.weighted_r.iloc[0] if len(ww) else np.nan,'N20_r':nn.pearson.iloc[0] if len(nn) else np.nan,'status':status,'quality':r.quality,'shared_area':bool(r.shared_area),'next_model':'Original frozen REG-S3; no hypothesis modification','formal_test_performed':False})
    t5=pd.read_csv(OUT/'t5_complete_composition_profiles.csv');components=pd.read_csv(OUT/'composition_component_correlations.csv')
    for x in CORE[1:3]:
        z=t5.loc[t5.X.eq(x)&t5.weighting.eq('equal village')];a=z.iloc[0];b=z.iloc[-1];parts.append({'H':'H6-4','X':x,'Y':'T5 complete5','N':int(z.N.sum()),'pearson':np.nan,'spearman':np.nan,'within_r':np.nan,'adjusted_rank':np.nan,'weighted_r':np.nan,'N20_r':np.nan,'status':'Mixed exploratory evidence; complete profile, no global test','quality':'registered age stock; closure; unadjusted quantile groups','shared_area':False,'T5_Q4_minus_Q1_pp':json.dumps(((b[[f'component_{j}' for j in range(5)]].to_numpy(float)-a[[f'component_{j}' for j in range(5)]].to_numpy(float))*100).tolist()),'next_model':'Original full T5 age global4 restrictions; needs high-dimensional synthetic tests / Unit63 authorization','formal_test_performed':False})
    csv('core_hypothesis_exploratory_evidence.csv',parts)
    save('track_a_b_preliminary_comparison.json',{'original_sources':{n:sha(U58/n) for n in ['research_finding_05_approved.json','research_finding_06_approved.json']},'original_evidence':['Original M03 group1 major proportion and rear-end profile higher; fixed cluster descriptions only','Original group2 population denser; original04/05 cautions retained','Group1 mean accident128.431818 /injuries172.621212 vs group0 96.732919 /126.813665 and group2 71.687117 /94.846626','Equal-village density rank1>2>0 vs aggregate area density0>1>2'], 'new_evidence':parts,'interpretation':'Group contrast vs continuous correlation different estimands; same sources not independent validation; disagreement preserved. Full cross-track integration deferred Chapter7.','new_cluster_comparison':False})
    candidates=[]
    for cid,title,hlist in [('E62-A','主要道路與事故組成之連續描述',['H6-1','H6-2']),('E62-B','人口與事故空間集中：尺度與區內差異',['H6-3','H6-6']),('E62-C','年齡結構與完整時間輪廓',['H6-4']),('E62-D','道路與觀測事故／受傷負擔',['H6-5'])]:
        evidence=[p for p in parts if p['H'] in hlist];candidates.append({'candidate_id':cid,'title':title,'evidence':evidence,'support':'Exact full-city, rank, within and bounded sensitivity values attached; both stronger and weaker prespecified outcomes retained','counterevidence':'Geography, ties/extremes, weaker counterparts, weighting/lowN differences and full composition closure as attached','limitation':'Unadjusted exploratory association; source time/quality, shared denominators, finite city spatial dependence; no effect/causal claim','next':'Frozen REG-S3 later; no automatic model change or Finding approval','figure_family':['core scatters','geographic comparison','complete compositions' if cid=='E62-C' else 'scale / weighting diagnostics'],'approved':False,'Finding08':False})
    save('exploratory_finding_candidates.json',{'candidates':candidates,'formal_number_assigned':False,'new_findings_approved':0,'no_high_r_only_selection':True})
    readiness=read(OUT/'unit63_model_readiness.json');blocked=[r for r in readiness['models'] if not r['rank_ready'] or not r['composition_categories_present']]
    save('protocol_amendment_candidates.json',{'changes_applied':False,'technical_blockers':blocked,'candidate_amendments':[] if not blocked else [{'models':blocked,'discovered':datetime.datetime.now().isoformat(),'seen_results':'Unit62 full exploratory matrices / geography / VIF','proposal':'Human review of support/rank; do not auto-delete predictors','approval':False}],'weak_or_reversed_correlations_are_not_amendment_reasons':True,'NB2_remains_deferred':True,'neighborhood_caution':'Wendland weight support disclosed; retain approved1000m; no bandwidth amendment based on outcome association'})
    checkpoint('12_evidence_integration',['independent numerical / synthetic / negative checks','Notebook / research report','final human handoff and STOP'])

def complete_H4_quality_details():
    """Complete H4 geography/lowN disclosures, reusing existing45 component pairs.
    No new unique pairing family, no recomputation of completed180 associations.
    """
    if (OUT/'T5_geographic_component_diagnostics.csv').exists():return
    d=inputs();components=pd.read_csv(OUT/'composition_component_correlations.csv');rows=[]
    for x in CORE[1:3]:
        for j in range(5):
            y=f'T5_{j}_raw';s=d.loc[d.T5_n>0];dx=s[x]-s.groupby('district_name')[x].transform('mean');dy=s[y]-s.groupby('district_name')[y].transform('mean');rw,why=pair(dx,dy);old=components.loc[components.X.eq(x)&components.Y.eq(y)].iloc[0];rows.append({'X':x,'Y':y,'N':len(s),'full_r':old.pearson,'within_r':rw,'NA_reason':why,'role':'H6-4 ten within-district diagnostics of already-included45 component pairs; no global composition test'})
    csv('T5_geographic_component_diagnostics.csv',rows)
    low=pd.read_csv(OUT/'T5_low_denominator_composition_profiles.csv');base=pd.read_csv(OUT/'t5_complete_composition_profiles.csv');summ=[]
    for (x,weight,threshold),z in low.groupby(['X','weighting','N_threshold']):
        b=base.loc[base.X.eq(x)&base.weighting.eq(weight)].set_index('group');z=z.set_index('group');cols=[f'component_{j}' for j in range(5)];delta=(z[cols]-b[cols])*100;summ.append({'X':x,'weighting':weight,'N_threshold':threshold,'retained_villages':int(z.N.sum()),'excluded_villages':int(z.excluded_N.sum()),'max_abs_group_component_change_pp':float(delta.abs().to_numpy().max()),'fixed_main_quantile_boundaries':True})
    csv('T5_low_denominator_summary.csv',summ);excluded=[]
    for threshold in [10,20]:
        for district,n in d.loc[d.T5_n<threshold].groupby('district_name').size().items():excluded.append({'threshold':threshold,'district':district,'excluded_villages':int(n),'X_profiles':'elderly and children use same T5 denominator; one geographic exclusion list, not twice the observations'})
    csv('T5_lowN_exclusions_by_district.csv',excluded)
    evidence=pd.read_csv(OUT/'core_hypothesis_exploratory_evidence.csv')
    evidence['T5_within_component_r']=None
    for x in CORE[1:3]:evidence.loc[evidence.X.eq(x)&evidence.H.eq('H6-4'),'T5_within_component_r']=json.dumps([r['within_r'] for r in rows if r['X']==x])
    csv('core_hypothesis_exploratory_evidence.csv',evidence)
    cand=read(OUT/'exploratory_finding_candidates.json');c=next(c for c in cand['candidates'] if c['candidate_id']=='E62-C');c['within_T5_components']=rows;c['lowN_profile_sensitivity']=summ;save('exploratory_finding_candidates.json',cand)

def alternative_readiness_details():
    """Read existing alternative domains only; no annual/alternative correlations."""
    if (OUT/'alternative_data_eligibility.csv').exists():return
    protected=read(OUT/'protected_artifact_registry.json')['observed_baseline'];rows=[]
    for kind in ['pooled','annual']:
        rel=f'data/processed/taipei_final_analytical_{kind}.csv';assert sha(ROOT/rel)==protected[rel]
        df=pd.read_csv(ROOT/rel,dtype={'village_id':str},na_values=['__MISSING__'])
        keys=['specification']+(['year'] if kind=='annual' else [])
        for key,g in df.groupby(keys):
            key=key if isinstance(key,tuple) else (key,)
            for y in YS:
                mask=g[CORE].notna().all(axis=1)&g[y].notna();N=denom(y)
                if N:mask &=g[N].gt(0)
                if y==CS[3]:mask &=g.fixed_village_area_km2.gt(0)
                rows.append({'source_kind':kind,'source_path':rel,'source_sha256':protected[rel],'specification':key[0],'year':key[1] if kind=='annual' else '2024–2025','outcome':y,'skeleton_rows':len(g),'unique_villages':g.village_id.nunique(),'coreX_valid_rows':int(g[CORE].notna().all(axis=1).sum()),'outcome_and_X_eligible_N':int(mask.sum()),'own_denominator':N,'zero_own_denominator_rows':int(g[N].eq(0).sum()) if N else 0,'fixed_area_positive_rows':int(g.fixed_village_area_km2.gt(0).sum()),'valid_injury_offset_positive_rows':int(g.injuries_valid_accident_count.gt(0).sum()),'qualification':'Existing per-feature A8/C domains only; historical-vs-fixed area and environment compatibility still required before18alternative fits; no new U57 composition alternatives','correlations_or_models_executed':False})
    csv('alternative_data_eligibility.csv',rows)

def main():
    verify_history();d=inputs();assert d.shape==(456,829)
    stages=[('04_variables_samples',registries),('05_primary_correlations',primary),('06_scatter_profiles',scatter_profiles),('07_geographic',geographic),('08_multicollinearity',designs),('09_shared_denominators',scale),('10_full_compositions',compositions),('11_quality_and_support',quality_diagnostics)]
    for name,fn in stages:
        if not (OUT/f'checkpoint_{name}.json').exists():fn(d);print(name,flush=True)
    if not (OUT/'checkpoint_12_evidence_integration.json').exists():integration()
    complete_H4_quality_details()
    alternative_readiness_details()
    print({'primary_pairs':180,'environment_pairs':105,'component_pairs':45,'weighted_pairs':40,'X_only_projections':read(OUT/'X_projection_ledger.json')['projection_count'],'outcome_fits':0})
if __name__=='__main__':main()
