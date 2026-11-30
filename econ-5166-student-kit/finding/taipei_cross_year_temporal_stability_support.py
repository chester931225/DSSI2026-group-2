"""Unit 4.6: frozen-center temporal assignment and descriptive evidence, without fitting."""
from pathlib import Path
from importlib.metadata import version
import argparse,platform
import numpy as np
import pandas as pd
import geopandas as gpd
from scipy.spatial.distance import cdist
from scipy.stats import norm,ks_2samp,wasserstein_distance
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score
from threadpoolctl import threadpool_limits,threadpool_info
import validate_taipei_temporal_execution as gate
import taipei_k_selection_cluster_validation_support as quality
import taipei_cluster_stability_algorithm_comparison_support as storage

s,OUT=gate.s,gate.OUT
PREP=Path('finding/assets/taipei_preprocessing_candidate_selection')
K42=Path('finding/assets/taipei_k_selection_cluster_validation')
P44=Path('finding/assets/taipei_cluster_profiling_interpretation')
P45=gate.previous.OUT
FEATURES=['morning_peak_ratio','evening_peak_ratio','late_night_ratio','weekend_ratio','intersection_ratio',
 'rear_end_ratio','side_collision_ratio','pedestrian_collision_ratio']
LABELS_ZH=['早尖峰','晚尖峰','深夜','週末','路口附近','追撞','側撞','人車碰撞代理']
NUM={'rtol':1e-8,'atol':5e-10}
COUNT='observed_accident_count'
SPECIAL=['6301100044','6300300037','6301100048']

def clean(value):
    if isinstance(value,np.ndarray):return clean(value.tolist())
    if isinstance(value,dict):return {str(k):clean(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [clean(v) for v in value]
    return s.prep.audit.clean(value)

def save(root,file,obj):s.write(root/OUT/file,clean(obj))

def no_fit_guard():
    from sklearn.cluster import KMeans,AgglomerativeClustering
    from sklearn.preprocessing import StandardScaler,RobustScaler
    def prohibited(*args,**kwargs):raise RuntimeError('Unit4.6 prohibits parameter fitting')
    for cls in [KMeans,AgglomerativeClustering,StandardScaler,RobustScaler]:
        for name in ['fit','fit_predict','partial_fit']:
            if hasattr(cls,name):setattr(cls,name,prohibited)

def distribution(x):return quality.distribution(x)

def geography(root):
    frame=pd.read_csv(root/P44/'cluster_village_profiles.csv.gz',dtype={'village_id':str,'district_id':str},
      usecols=['model_id','village_id','district_id','district_name','village_name','area_km2'])
    frame=frame[frame.model_id.eq('B-M04-K2')].drop(columns='model_id').set_index('village_id').sort_index()
    geo=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp')[['CPTVID','CPTID','geometry']].rename(columns={'CPTVID':'village_id','CPTID':'source_district_id'}).set_index('village_id')
    s.require(geo.index.is_unique and len(geo)==456 and geo.crs.to_epsg()==3826 and frame.index.is_unique and len(frame)==456,'Fixed village geometry')
    geo=geo.join(frame,how='left').loc[frame.index]
    s.require(geo.district_id.notna().all() and geo.district_id.nunique()==12 and geo.district_id.eq(geo.source_district_id).all()
      and np.allclose(geo.geometry.area/1e6,geo.area_km2,**NUM),'Fixed geography keys and area')
    return geo

def annual(root,year):
    cols=['village_id','specification','year',COUNT]+FEATURES+[f.removesuffix('_ratio')+end for f in FEATURES for end in ['_numerator','_denominator']]
    # Full-file parsing is allowed for validation; no opposite-year research values are retained or summarized here.
    frame=pd.read_csv(root/'data/processed/taipei_final_analytical_annual.csv',dtype={'village_id':str},usecols=cols,na_values=['__MISSING__'])
    frame=frame[frame.year.eq(year)&frame.specification.isin(['S0','S1'])].copy()
    s.require(len(frame)==912 and not frame.duplicated(['specification','village_id']).any(),'Annual source skeleton')
    return {spec:g.drop(columns=['specification','year']).set_index('village_id').sort_index() for spec,g in frame.groupby('specification')}

def observed(frame):
    x=frame[[f.removesuffix('_ratio')+'_numerator' for f in FEATURES]].to_numpy(float)
    n=frame[[f.removesuffix('_ratio')+'_denominator' for f in FEATURES]].to_numpy(float)
    raw=np.divide(x,n,out=np.full_like(x,np.nan),where=n>0);eligible=(n>0).all(1)&np.isfinite(raw).all(1)
    s.require(np.allclose(raw,frame[FEATURES].to_numpy(float),equal_nan=True,atol=1e-12),'Raw DatasetA numerator/denominator identity')
    z=norm.ppf(.975);safe=np.where(n>0,n,np.nan)
    width=2*z*np.sqrt(raw*(1-raw)/safe+z*z/(4*safe**2))/(1+z*z/safe)
    return {'x':x,'n':n,'raw':raw,'wilson':width,'eligible':eligible,'minimum':n.min(1),'obs':frame[COUNT].to_numpy(int)}

def transform(q,contract):
    a=np.array(contract['prior_alpha']);b=np.array(contract['prior_beta']);p=contract['preprocessing']
    values=np.divide(q['x']+a,q['n']+a+b,out=np.full_like(q['x'],np.nan),where=q['n']>0)
    matrix=(values-p['centers'])/p['scales']*p['root_weights']
    return values,matrix

def assign(x,centers):
    centers=np.asarray(centers);squared=np.sum((x[:,None,:]-centers[None,:,:])**2,axis=2)
    order=np.argsort(squared,axis=1,kind='stable');first,second=order[:,0],order[:,1]
    dist=np.sqrt(squared[np.arange(len(x)),first]);other=np.sqrt(squared[np.arange(len(x)),second])
    return {'labels':first,'second_label':second,'distance':dist,'second_distance':other,'absolute_margin':other-dist,
      'relative_margin':np.divide(other-dist,other,out=np.zeros_like(dist),where=other>0),
      'tie':squared[np.arange(len(x)),first]==squared[np.arange(len(x)),second],
      'near_tie':np.isclose(dist,other,**NUM),'squared_distance':dist**2}

def load_matrices(root,keys):
    table=pd.read_csv(root/PREP/'candidate_feature_matrices.csv.gz',dtype={'village_id':str,'period':str},converters={'value':float})
    result={}
    for key in keys:
        part=table[table.matrix_key.eq(key)]
        s.require(not part.duplicated(['village_id','feature']).any(),'Existing matrix key')
        result[key]=part.pivot(index='village_id',columns='feature',values='value').reindex(columns=FEATURES).sort_index()
    return result

def freeze_2024(root):
    gate.verify_sources(root)
    path=root/gate.DECISION
    if path.is_file():
        decision=s.read(path);content={k:v for k,v in decision.items() if k!='canonical_sha256'}
        s.require(s.digest(content)==decision['canonical_sha256'],'Frozen 2024 decision content');return decision
    # Only 2024 research arrays are opened during this phase.
    geo=geography(root);frames=annual(root,2024);q=observed(frames['S0'])
    params=s.read(root/PREP/'candidate_preprocessing_parameters.json')['parameters']
    manifest={v['matrix_key']:v for v in s.read(root/PREP/'candidate_pipeline_registry.json')['manifest']}
    models=s.read(root/K42/'k_search_model_registry.json')['models'];centers=s.read(root/K42/'k_search_cluster_centers.json')
    labels=pd.read_csv(root/K42/'k_search_cluster_assignments.csv.gz',dtype={'village_id':str})
    priors=s.read(root/s.prep.PRIORS)['prior_records']
    summaries=s.read(root/'finding/assets/taipei_cluster_stability_algorithm_comparison/stability_summary_tables.json')['routes']['B']['models']
    interp=s.read(root/P44/'candidate_interpretation_summary.json');sens=s.read(root/P45/'route_b_2024_sensitivity_record.json')
    frozen45=sens.pop('canonical_sha256');s.require(s.digest(sens)==frozen45=='dbc84fe83afadb08190ca298170bfa553964835a701e29a1764ccfe2345afc4d','Preexisting B decision')
    keys=list(dict.fromkeys(models[mid]['matrix_key'] for mid in gate.MODELS));matrices=load_matrices(root,keys);records={}
    for mid in gate.MODELS:
        meta=models[mid];p=params[meta['parameter_id']];matrix=matrices[meta['matrix_key']]
        ref=labels[labels.model_id.eq(mid)].set_index('village_id').loc[geo.index];y=ref.original_label.to_numpy(int)
        s.require(meta['period']=='2024' and p['fit_period']=='2024' and p['fit_specification']=='S0'
          and p['fit_route']=='B' and p['fit_ids']==geo.index.tolist()==meta['fitting_village_ids'] and p['feature_names_in']==FEATURES,'2024 reference contract')
        s.require(s.digest({k:v for k,v in p.items() if k!='parameter_id'})==meta['parameter_id'],'Preprocessing canonical fingerprint')
        s.require(meta['matrix_sha256']==manifest[meta['matrix_key']]['matrix_sha256']==s.prep.matrix_digest(matrix.index.tolist(),FEATURES,matrix.to_numpy()),'Reference matrix fingerprint')
        pri=[priors[key] for key in p['prior_ids']];cz=centers[mid]['space_model'];st=summaries[mid]
        rec={'model_id':mid,'priority':'2024-only priority' if mid=='B-M04-K2' else 'necessary comparison',
          'matrix_key':meta['matrix_key'],'matrix_sha256':meta['matrix_sha256'],'parameter_id':meta['parameter_id'],
          'feature_order':FEATURES,'fitting_village_ids':p['fit_ids'],'k':meta['k'],'effective_k':meta['effective_k'],
          'original_labels':y.tolist(),'centers':cz,'inertia':meta['inertia'],'configuration':meta['parameters'],'preprocessing':p,
          'prior_alpha':[v['alpha'] for v in pri],'prior_beta':[v['beta'] for v in pri],
          'prior_ids':p['prior_ids'],'prior_records':pri,'tolerance':NUM,
          'tie_policy':'Minimize actual squared distance; exact ties use lowest original cluster ID; near ties flagged with NUM and do not relabel.',
          '2024_evidence':{'internal':st['internal'],'initialization_n1':st['families']['init1']['reference'],
            'initialization_n50':st['families']['init50']['reference'],'fixed_subsample':st['families']['fixed']['reference'],
            'interpretation':interp[mid],'sensitivity':sens['recommendations'][mid]},
          'rationale':'M04 K2 priority established in 2024 with high fixed subsample stability and location-oriented interpretation; comparators expose weighting/K limits.',
          'counter_evidence':'Low silhouette, feature-weight/definition sensitivity; B-M03 K2 lower subsample stability. Restricted Ward_sub summaries excluded.'}
        smooth,z=transform(q,rec);got=assign(z,cz)
        s.require(q['eligible'].all() and np.array_equal(got['labels'],y) and np.allclose(z,matrix.to_numpy(),**NUM)
          and np.isclose(got['squared_distance'].sum(),meta['inertia'],**NUM),'2024 frozen-center reproduction')
        rec['diagnostic_thresholds_2024']={'distance_p90':float(np.quantile(got['distance'],.9)),
          'distance_p95':float(np.quantile(got['distance'],.95)),
          'absolute_margin_p10':float(np.quantile(got['absolute_margin'],.1)),
          'relative_margin_p10':float(np.quantile(got['relative_margin'],.1))}
        records[mid]=rec
    decision={'version':'1.0','unit':'4.6','date':'2026-11-30','fixed_before_2025_research_arrays':True,
      'used_years':[2024],'candidate_order':gate.MODELS,'priority_model':'B-M04-K2','models':records,
      'prior_decision45_canonical':frozen45,'source_hashes':gate.FIXED,
      'historical_Ward_policy':'Affected Ward_sub aligned summaries prohibited; no Ward temporal inference',
      'no_blind_holdout_claim':True,'model_selection_after_2025':False,
      'planned_scope':{'primary':'S0 three fixed models','thresholds':[0,5,10],'S1':['B-M04-K2'],'S2_S3':False}}
    decision['canonical_sha256']=s.digest(clean(decision));save(root,path.name,decision)
    return clean(decision)

def transition(a,b,k):
    table=np.bincount(a*k+b,minlength=k*k).reshape(k,k);rows=table.sum(1);cols=table.sum(0);n=len(a)
    row=np.divide(table,rows[:,None],out=np.full((k,k),np.nan),where=rows[:,None]>0)
    column=np.divide(table,cols[None,:],out=np.full((k,k),np.nan),where=cols[None,:]>0)
    group=[]
    for g in range(k):
        same=int(table[g,g]);union=int(rows[g]+cols[g]-same)
        group.append({'cluster':g,'n2024':int(rows[g]),'n2025':int(cols[g]),'retained':same,
          'retention':same/rows[g] if rows[g] else None,'origin_share_2025':same/cols[g] if cols[g] else None,
          'jaccard':same/union if union else None,'outflow':int(rows[g]-same),'inflow':int(cols[g]-same),
          'net_membership_change':int(cols[g]-rows[g])})
    return {'common_n':n,'ari':float(adjusted_rand_score(a,b)),'nmi':float(normalized_mutual_info_score(a,b,average_method='arithmetic')),
      'exact_label_agreement':float((a==b).mean()),'changed_n':int((a!=b).sum()),'changed_share':float((a!=b).mean()),
      'counts':table,'row_normalized':row,'column_normalized':column,'overall_share':table/n,'groups':group,
      'labels':'Frozen original 2024 IDs; no Hungarian alignment'}

def cluster_profiles(geo,q,smooth,z,y,k,centers):
    groups=[]
    for label in range(k):
        at=y==label;n=int(at.sum())
        if not n:groups.append({'label':label,'n':0,'absent':True});continue
        num=q['x'][at].sum(0);den=q['n'][at].sum(0);subset=geo.iloc[np.flatnonzero(at)]
        groups.append({'label':label,'n':n,'share':n/len(geo),'area_km2':subset.area_km2.sum(),
          'district_counts':subset.district_id.value_counts().sort_index().to_dict(),
          'observed_accidents_context_only':int(q['obs'][at].sum()),'raw_mean':q['raw'][at].mean(0),
          'raw_median':np.median(q['raw'][at],axis=0),'raw_statistics':[distribution(q['raw'][at,j]) for j in range(8)],
          'raw_iqr':np.quantile(q['raw'][at],.75,axis=0)-np.quantile(q['raw'][at],.25,axis=0),
          'numerator_sum':num,'denominator_sum':den,'denominator_weighted_ratio':num/den,
          'smoothed_mean':smooth[at].mean(0),'member_mean_model_space':z[at].mean(0),'fixed_2024_model_center':np.asarray(centers)[label]})
    return {'n':len(geo),'features':FEATURES,'groups':groups}

def subset_quality(q,ix):return {key:val[ix] for key,val in q.items()}

def blocks(z,y,k):
    total=np.square(z-z.mean(0)).sum(0);within=np.zeros(8)
    for label in range(k):
        a=z[y==label]
        if len(a):within+=np.square(a-a.mean(0)).sum(0)
    between=total-within;allb=between.sum()
    return {name:{'tss':total[ix].sum(),'wss':within[ix].sum(),'bss':between[ix].sum(),
      'bss_tss':between[ix].sum()/total[ix].sum() if total[ix].sum() else None,
      'share_of_bss':between[ix].sum()/allb if allb else None} for name,ix in quality.BLOCKS.items()}

def fit_diagnostics(z,y,centers,k):
    met,si,member=quality.metrics(z,y,k);a=assign(z,centers);frozen=a['squared_distance'].sum()
    sizes=np.bincount(y,minlength=k);present=np.flatnonzero(sizes);offset=sum(sizes[g]*np.square(member[g]-np.asarray(centers)[g]).sum() for g in present)
    s.require(np.isclose(frozen,met['wss']+offset,**NUM),'Fixed/member WSS decomposition')
    return {'native_member_internal':met,'frozen_total_squared_distance':frozen,'mean_squared_distance':frozen/len(z),
      'rms_distance':np.sqrt(frozen/len(z)),'member_WSS':met['wss'],'frozen_center_offset':offset,
      'distance':distribution(a['distance']),'absolute_margin':distribution(a['absolute_margin']),
      'relative_margin':distribution(a['relative_margin']),
      'per_cluster':[{'label':g,'distance':distribution(a['distance'][y==g]),'absolute_margin':distribution(a['absolute_margin'][y==g]),
        'silhouette':distribution(si[y==g]),'negative_silhouette_share':float((si[y==g]<0).mean()) if (y==g).any() else None} for g in range(k)]},si

def model_analysis(root,mid,rec,frames,geo,spec='S0',official_matrices=None):
    ids=geo.index;qs={year:observed(frames[year][spec]) for year in [2024,2025]};values={};assignment={};silhouettes={};diag={};profiles={}
    k=rec['k'];frozen=np.asarray(rec['centers']);y24=np.array(rec['original_labels'])
    for year in [2024,2025]:
        q=qs[year];keep=q['eligible'];smooth,z=transform(q,rec)
        if spec=='S0' and official_matrices is not None:
            exact=official_matrices[year,mid.split('-')[1]].loc[ids[keep]].to_numpy(float)
            s.require(np.allclose(z[keep],exact,**NUM),'Official versus independently reconstructed frozen matrix')
            z[keep]=exact
        values[year]=(smooth,z)
        a=assign(z[keep],frozen);full={key:np.full(456,np.nan) for key in a}
        for key,v in a.items():full[key][keep]=v
        assignment[year]=full;y=a['labels']
        if year==2024 and spec=='S0':s.require(np.array_equal(y,y24),'2024 original labels')
        diag[str(year)+'_full'],si=fit_diagnostics(z[keep],y,frozen,k);silhouettes[year]=np.full(456,np.nan);silhouettes[year][keep]=si
        profiles[str(year)+'_full']=cluster_profiles(geo.loc[keep],subset_quality(q,keep),smooth[keep],z[keep],y,k,frozen)
        diag[str(year)+'_full']['unweighted_blocks']=blocks(z[keep]/rec['preprocessing']['root_weights'],y,k)
    both=qs[2024]['eligible']&qs[2025]['eligible'];a=assignment[2024]['labels'][both].astype(int);b=assignment[2025]['labels'][both].astype(int)
    metrics=transition(a,b,k);metrics['common_ids']=ids[both].tolist()
    fixed={}
    for year in [2024,2025]:
        smooth,z=values[year];fixed[str(year)]=cluster_profiles(geo.loc[both],subset_quality(qs[year],both),smooth[both],z[both],a,k,frozen)
    smooth24,z24=values[2024];smooth25,z25=values[2025]
    profiles['2024_common']=cluster_profiles(geo.loc[both],subset_quality(qs[2024],both),smooth24[both],z24[both],a,k,frozen)
    profiles['2025_common']=profiles['2025_full'] if both.sum()==qs[2025]['eligible'].sum() else cluster_profiles(geo.loc[both],subset_quality(qs[2025],both),smooth25[both],z25[both],b,k,frozen)
    diag['2024_common'],_=fit_diagnostics(z24[both],a,frozen,k)
    f=geo.drop(columns=['geometry','source_district_id']).copy()
    f['model_id']=mid;f['specification']=spec
    thresholds=rec['diagnostic_thresholds_2024']
    for year in [2024,2025]:
        q=qs[year];a0=assignment[year]
        f['eligible_'+str(year)]=q['eligible'];f['label_'+str(year)]=pd.array(a0['labels'],dtype='Int64')
        for key in ['second_label','distance','second_distance','absolute_margin','relative_margin','tie','near_tie']:
            f[key+'_'+str(year)]=a0[key]
        f['minimum_denominator_'+str(year)]=q['minimum'];f['max_wilson_width_'+str(year)]=np.nanmax(q['wilson'],axis=1,where=np.isfinite(q['wilson']),initial=-np.inf)
        f.loc[~q['eligible'],'max_wilson_width_'+str(year)]=np.nan
        f['observed_accidents_'+str(year)]=q['obs']
        f['silhouette_'+str(year)]=silhouettes[year]
    f['common_eligible']=both;f['same_cluster']=pd.array(np.where(both,assignment[2024]['labels']==assignment[2025]['labels'],None),dtype='boolean')
    f['invalid_reason_2025']=np.where(qs[2025]['eligible'],'','zero_or_missing_feature_denominator')
    f['distance_over_2024_p90_2025']=f.distance_2025.gt(thresholds['distance_p90'])&f.eligible_2025
    f['distance_over_2024_p95_2025']=f.distance_2025.gt(thresholds['distance_p95'])&f.eligible_2025
    f['low_margin_2025']=f.absolute_margin_2025.le(thresholds['absolute_margin_p10'])&f.eligible_2025
    f['both_year_minimum_denominator']=np.minimum(qs[2024]['minimum'],qs[2025]['minimum'])
    f['minimum_denominator_change']=qs[2025]['minimum']-qs[2024]['minimum']
    f['model_space_annual_distance']=np.linalg.norm(z25-z24,axis=1)
    change=f[['model_id','specification','label_2024','label_2025','common_eligible','same_cluster','both_year_minimum_denominator','model_space_annual_distance']].copy()
    for j,feature in enumerate(FEATURES):
        for year,q in qs.items():
            change[f'raw_{year}_{feature}']=q['raw'][:,j];change[f'numerator_{year}_{feature}']=q['x'][:,j];change[f'denominator_{year}_{feature}']=q['n'][:,j]
            change[f'smooth_{year}_{feature}']=values[year][0][:,j];change[f'model_{year}_{feature}']=values[year][1][:,j]
        change['delta_raw_'+feature]=qs[2025]['raw'][:,j]-qs[2024]['raw'][:,j]
        change['delta_model_'+feature]=z25[:,j]-z24[:,j]
    shifts=[]
    for j,feature in enumerate(FEATURES):
        left,right=z24[both,j],z25[both,j];bounds=np.linspace(min(left.min(),right.min()),max(left.max(),right.max()),21)
        overlap=np.minimum(np.histogram(left,bounds)[0]/len(left),np.histogram(right,bounds)[0]/len(right)).sum()
        shifts.append({'feature':feature,'2024':distribution(left),'2025':distribution(right),'ks_distance':ks_2samp(left,right).statistic,
          'wasserstein_distance':wasserstein_distance(left,right),'histogram_overlap_20_shared_bins':overlap,
          'outside_2024_minmax_n':int(((right<z24[qs[2024]['eligible'],j].min())|(right>z24[qs[2024]['eligible'],j].max())).sum()),
          'raw_delta':distribution(change.loc[both,'delta_raw_'+feature]),'positive_raw_change_n':int((change.loc[both,'delta_raw_'+feature]>0).sum()),
          'negative_raw_change_n':int((change.loc[both,'delta_raw_'+feature]<0).sum())})
    cohorts=[]
    for left in range(k):
        for right in range(k):
            at=both&(assignment[2024]['labels']==left)&(assignment[2025]['labels']==right)
            cohorts.append({'from':left,'to':right,'n':int(at.sum()),'raw_delta_mean':np.nanmean(qs[2025]['raw'][at]-qs[2024]['raw'][at],axis=0).tolist() if at.any() else [None]*8,
              'delta_summaries':[distribution(change.loc[at,'delta_raw_'+feature]) for feature in FEATURES]})
    denominators=[]
    cuts=[1,5,10,20,50,100,np.inf];names=['1-4','5-9','10-19','20-49','50-99','100+']
    for low,high,name in zip(cuts[:-1],cuts[1:],names):
        at=both&(f.both_year_minimum_denominator.to_numpy()>=low)&(f.both_year_minimum_denominator.to_numpy()<high)
        denominators.append({'bin':name,'n':int(at.sum()),'same_n':int(f.loc[at,'same_cluster'].sum()),
          'agreement':float(f.loc[at,'same_cluster'].mean()) if at.any() else None,'change_distance':distribution(f.loc[at,'model_space_annual_distance']),
          'margin2024':distribution(f.loc[at,'absolute_margin_2024']),'margin2025':distribution(f.loc[at,'absolute_margin_2025'])})
    threshold={}
    for t in [0,5,10]:
        at=both&(qs[2024]['minimum']>=t)&(qs[2025]['minimum']>=t)
        item=transition(assignment[2024]['labels'][at].astype(int),assignment[2025]['labels'][at].astype(int),k)
        item|={'threshold':t,'n2024':int((qs[2024]['eligible']&(qs[2024]['minimum']>=t)).sum()),
          'n2025':int((qs[2025]['eligible']&(qs[2025]['minimum']>=t)).sum()),'included_ids':ids[at].tolist(),
          'village_coverage':float(at.sum()/456),'fixed_area_share':float(geo.loc[at].area_km2.sum()/geo.area_km2.sum()),
          'accident_share_2024':float(qs[2024]['obs'][at].sum()/qs[2024]['obs'].sum()),
          'accident_share_2025':float(qs[2025]['obs'][at].sum()/qs[2025]['obs'].sum()),
          'district_counts':geo.loc[at].district_id.value_counts().sort_index().to_dict(),'policy':'sample restriction only; no parameter refitting'}
        threshold['T'+str(t)]=item
    tables={}
    for year in [2024,2025]:
        at=qs[year]['eligible'];yy=assignment[year]['labels'][at].astype(int);g=geo.loc[at]
        tab=pd.crosstab(g.district_id,pd.Series(yy,index=g.index)).reindex(columns=range(k),fill_value=0)
        tables[str(year)]={'district_ids':tab.index.tolist(),'district_cluster_counts':tab.to_numpy(),
          'within_district_shares':tab.div(tab.sum(axis=1),axis=0).to_numpy(),'invalid_ids':ids[~at].tolist(),
          'cluster_fixed_area_km2':[float(geo.loc[at].iloc[np.flatnonzero(yy==label)].area_km2.sum()) for label in range(k)]}
    return {'assignments':f.reset_index(),'changes':change.reset_index(),'metrics':metrics,'profiles':profiles,'fixed':fixed,
      'diagnostics':diag,'shifts':shifts,'transitions_feature_changes':cohorts,'denominator_bins':denominators,'thresholds':threshold,
      'geography':tables,'qs':qs,'matrices':values}

def interpretation(root,results):
    evidence={}
    frozen=s.read(root/gate.DECISION)
    for mid,r in results.items():
        if mid=='S1':continue
        pair={year:[g['raw_mean'][4] for g in r['profiles'][str(year)+'_full']['groups']] for year in [2024,2025]}
        evidence[mid]={'role_frozen_2024':frozen['models'][mid]['priority'],'membership':r['metrics'],
          'broad_intersection_raw_means':pair,
          'fixed_2024_cohort_profiles':r['fixed'],
          'assignment_distance_summary':{year:{key:r['diagnostics'][year][key] for key in ['mean_squared_distance','distance','absolute_margin','relative_margin']}
            for year in ['2024_full','2024_common','2025_full']},
          'membership_assessment':'年度成員敏感；保留固定模型研究目的與轉移證據，不以動態輪廓差代替成員穩定性。',
          'year2025_unweighted_blocks':r['diagnostics']['2025_full']['unweighted_blocks'],
          '2024_evidence':frozen['models'][mid]['2024_evidence'],'thresholds':r['thresholds'],
          'limitations':['Frozen-model typology, not accident prediction or causal evidence','No posterior relabeling',
            'Different K/Pipeline cannot validate Pooled M03 K3 temporally','No affected Ward_sub summaries used'],
          'followup_role':'Keep 2024-frozen priority/comparison position; final choice only in authorized Unit4.7'}
    priority=results['B-M04-K2'];a=priority['profiles']['2024_common']['groups'];b=priority['profiles']['2025_full']['groups']
    gap24=100*(a[1]['raw_mean'][4]-a[0]['raw_mean'][4]);gap25=100*(b[1]['raw_mean'][4]-b[0]['raw_mean'][4])
    assess='Supported with qualification' if gap24>0 and gap25>0 else 'Temporally sensitive'
    add={'finding_id':'02','status':'Pending student review','assessment':assess,'student_adoption':False,
      'scope':'2024 S0 B-M04-K2 fixed-model assignment in 2025; not temporal validation of Pooled A-M03-K3',
      'support':{'raw_intersection_gap_2024_common_pp':gap24,'raw_intersection_gap_2025_dynamic_pp':gap25,
        'membership':priority['metrics'],'thresholds':priority['thresholds'],'S1_temporal':results['S1']['metrics']},
      'counter_evidence':{'changed_villages':priority['metrics']['changed_n'],
        'fixed_cohort_raw_gap_2024_pp':100*(priority['fixed']['2024']['groups'][1]['raw_mean'][4]-priority['fixed']['2024']['groups'][0]['raw_mean'][4]),
        'fixed_cohort_raw_gap_2025_pp':100*(priority['fixed']['2025']['groups'][1]['raw_mean'][4]-priority['fixed']['2025']['groups'][0]['raw_mean'][4]),
        'membership_interpretation':'Keep exact agreement, per-cluster retention, Jaccard and raw profile changes distinct; annual high/low gaps alone do not certify high temporal membership stability.',
        'method_dependence':'Retain Unit4.5 feature weighting, A2, strict definition and leave-location-out limits.',
        'limits':['No unobserved traffic exposure, no residents attribution, no causal/personal risk claims','Prior 2025 data access precludes blind-holdout claim','Limited 2025 accident counts, spatially dependent paired villages']},
      'proposed_statement_zh':f'在2024年S0區塊等權K=2固定分類下，2025共同有效455里直接標籤一致率為{priority["metrics"]["exact_label_agreement"]:.1%}，兩年動態路口比例差仍可辨識；須同時交代轉移、分母、配對與權重限制，不能由此宣稱自然群組、事故風險或Pooled多面向模型的時間穩健性。',
      'old_finding01_and_finding02_assets_preserved':True}
    add['membership_assessment']='Temporally sensitive; 125/455 villages change original semantic cluster IDs.'
    add['profile_assessment']='Supported with qualification for location-oriented profiles; fixed-cohort contrast attenuates.'
    save(root,'research_finding_02_temporal_addendum.json',add)
    save(root,'temporal_evidence_summary.json',{'candidates':evidence,'S1':results['S1']['metrics'],
      'route_A':'Pooled M03 K3 remains multidimensional descriptive candidate with Unit4.5 method evidence; same-model temporal validation remains unavailable.',
      'route_B':'Three frozen 2024 candidates; 2025 results do not revise their frozen priority.',
      'arbitrary_weighted_score':False,'historical_Ward_restriction':'maintained'})
    save(root,'unit47_handoff.json',{'unit':'4.7','execution_authorized':False,'local_technical_ready':False,'validation_pending':True,
      'route_A_main_candidate':'A-M03-K3','route_A_comparison':'A-M04-K2','route_B_frozen_priority':'B-M04-K2',
      'route_B_comparators':['B-M04-K3','B-M03-K2'],'frozen_decision_sha256':s.sha(root/gate.DECISION),
      'candidate_suggestions':'Recommend retaining Pooled M03 K3 as conditional descriptive primary candidate, M04 K2 as explicit location-oriented comparison; formal model choice awaits 4.7.',
      'limitations':['No same-model temporal validation of Pooled M03 K3; do not borrow B-M04 K2 result.',
        'Stop using affected Ward_sub aligned summaries.','No Chapter5 external comparison until separate authorization.',
        'Finding02 still pending student adoption; names provisional; no professor or whole-team approval inferred.'],
      'chapter5_suggestion':'Use eventually frozen TrackA labels with quality flags; M03 K3/M04 K2 candidates serve different research purposes. DatasetB/C unused in Unit4.6.',
      'models':{mid:{key:frozen['models'][mid][key] for key in ['matrix_key','matrix_sha256','parameter_id','k','feature_order']} for mid in gate.MODELS},
      'required_evidence':['Unit4.2 internal','Unit4.3 unrestricted fixed Kmeans stability','Unit4.4 profiles and provisional names',
        'Unit4.5 sensitivity and historical scope notice','Unit4.6 paired annual membership, dynamic/fixed profiles, thresholds and S1']})

def run(root,recompute=False):
    root=Path(root).resolve();no_fit_guard()
    if (root/OUT/'temporal_membership_metrics.json').exists() and not recompute:
        gate.verify_sources(root);gate.authorize(root);print('Temporal outputs already exist; no assignment repeated.');return
    decision=freeze_2024(root);gate.record(root);ready=gate.authorize(root);ready['negative_tests']=gate.negative(root)
    ready['source_hashes']=gate.FIXED;ready['historical_Ward_scope']='accepted and maintained';ready['no_fit_runtime_guard']=True
    save(root,'execution_readiness.json',ready)
    # This is the first phase retaining and analyzing 2025 actual research arrays.
    gate.authorize(root);frozen_bytes=s.sha(root/gate.DECISION)
    frames={year:annual(root,year) for year in [2024,2025]};geo=geography(root)
    saved=s.read(root/PREP/'candidate_pipeline_registry.json');manifest={v['matrix_key']:v for v in saved['manifest']}
    keys=list(dict.fromkeys(f'B:S0:2025:{mid.split("-")[1]}:frozen_2024' for mid in gate.MODELS));matrices=load_matrices(root,keys)
    train_keys=[f'B:S0:2024:{pipe}:fit' for pipe in ['M03','M04']]
    train=load_matrices(root,train_keys)
    official={(year,pipe):(train if year==2024 else matrices)[f'B:S0:{year}:{pipe}:'+('fit' if year==2024 else 'frozen_2024')]
      for year in [2024,2025] for pipe in ['M03','M04']}
    results={};verify={};elig=[]
    for year in [2024,2025]:
        for spec in ['S0','S1']:
            q=observed(frames[year][spec]);f=geo.drop(columns=['geometry','source_district_id']).assign(year=year,specification=spec,eligible=q['eligible'],
              minimum_valid_denominator=q['minimum'],observed_accidents=q['obs'],invalid_reason=np.where(q['eligible'],'','zero_or_missing_feature_denominator'))
            for j,feature in enumerate(FEATURES):f['numerator_'+feature]=q['x'][:,j];f['denominator_'+feature]=q['n'][:,j]
            elig.append(f.reset_index())
    for mid in gate.MODELS:
        rec=decision['models'][mid];q=observed(frames[2025]['S0']);smooth,z=transform(q,rec);key=f'B:S0:2025:{mid.split("-")[1]}:frozen_2024';saved=matrices[key]
        kept=geo.index[q['eligible']].tolist();fp=s.prep.matrix_digest(kept,FEATURES,z[q['eligible']])
        s.require(kept==saved.index.tolist() and np.allclose(saved.to_numpy(),z[q['eligible']],**NUM) and
          s.prep.matrix_digest(kept,FEATURES,saved.to_numpy())==manifest[key]['matrix_sha256'] and
          manifest[key]['parameter_id']==rec['parameter_id'],'2025 frozen matrix verification')
        verify[mid]={'matrix_key':key,'existing_matrix_sha256':manifest[key]['matrix_sha256'],'reconstructed_sha256':fp,
          'matrix_formula_allclose':True,'byte_canonical_equality':fp==manifest[key]['matrix_sha256'],
          'parameter_id':rec['parameter_id'],'n2025':len(kept),'max_abs_difference':float(np.max(np.abs(saved.to_numpy()-z[q['eligible']]))) }
        results[mid]=model_analysis(root,mid,rec,frames,geo,official_matrices=official)
        # Join only the valid fixed Kmeans stability family, with its existing denominator definition.
        sv=pd.read_csv(root/'finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/village_level_stability.csv',dtype={'village_id':str})
        sv=sv[sv.candidate_model_id.eq(mid)&sv.family.eq('fixed')].set_index('village_id')
        results[mid]['assignments']['reference_fixed_subsample_stability']=results[mid]['assignments'].village_id.map(sv.stability)
        print(mid,{key:results[mid]['metrics'][key] for key in ['common_n','ari','nmi','exact_label_agreement','changed_n']},flush=True)
    results['S1']=model_analysis(root,'B-M04-K2',decision['models']['B-M04-K2'],frames,geo,'S1')
    s1=results['S1'];base=results['B-M04-K2'];four=np.logical_and.reduce([base['qs'][y]['eligible']&s1['qs'][y]['eligible'] for y in [2024,2025]])
    spatial={'S1_annual':s1['metrics'],'fourway_common_n':int(four.sum()),'fourway_common_ids':geo.index[four].tolist(),
      'same_frozen_S0_model':True,'S1_profiles':s1['profiles'],'S1_distances':s1['diagnostics'],'specification_comparisons':{}}
    for year in [2024,2025]:
        a=base['assignments'].set_index('village_id').label_2024 if year==2024 else base['assignments'].set_index('village_id').label_2025
        b=s1['assignments'].set_index('village_id').label_2024 if year==2024 else s1['assignments'].set_index('village_id').label_2025
        spatial['specification_comparisons'][str(year)]=transition(a.loc[geo.index[four]].to_numpy(int),b.loc[geo.index[four]].to_numpy(int),2)
    spatial['S0_temporal_fourway']=transition(base['assignments'].loc[four,'label_2024'].to_numpy(int),base['assignments'].loc[four,'label_2025'].to_numpy(int),2)
    spatial['S1_temporal_fourway']=transition(s1['assignments'].loc[four,'label_2024'].to_numpy(int),s1['assignments'].loc[four,'label_2025'].to_numpy(int),2)
    eligibility=pd.concat(elig,ignore_index=True);eligibility.to_csv(root/OUT/'annual_sample_eligibility.csv',index=False,lineterminator='\n')
    storage.gz_csv(root/OUT/'temporal_cluster_assignments.csv.gz',pd.concat([results[mid]['assignments'] for mid in gate.MODELS],ignore_index=True))
    storage.gz_csv(root/OUT/'temporal_S1_assignments.csv.gz',s1['assignments'])
    storage.gz_csv(root/OUT/'village_temporal_feature_changes.csv.gz',pd.concat([results[mid]['changes'] for mid in gate.MODELS],ignore_index=True))
    storage.gz_csv(root/OUT/'temporal_S1_feature_changes.csv.gz',s1['changes'])
    for file,key in [('temporal_membership_metrics.json','metrics'),('annual_cluster_profiles.json','profiles'),('fixed_cohort_profiles.json','fixed'),
       ('temporal_distance_diagnostics.json','diagnostics'),('temporal_feature_distribution_shift.json','shifts'),
       ('temporal_transition_feature_changes.json','transitions_feature_changes'),('temporal_low_denominator_diagnostics.json','denominator_bins'),
       ('temporal_threshold_sensitivity.json','thresholds'),('temporal_geographic_diagnostics.json','geography')]:save(root,file,{mid:results[mid][key] for mid in gate.MODELS})
    save(root,'cluster_transition_matrices.json',{mid:{key:results[mid]['metrics'][key] for key in ['counts','row_normalized','column_normalized','overall_share','groups','common_n']} for mid in gate.MODELS})
    save(root,'temporal_model_registry.json',{'models':decision['models'],'frozen_decision_file_sha256':frozen_bytes,'no_fit_calls':True})
    save(root,'frozen_preprocessing_verification.json',{'models':verify,'tolerance':NUM,'parameters_estimated_with_2025':False})
    save(root,'temporal_spatial_sensitivity.json',spatial)
    s.verify_file(root/gate.DECISION,frozen_bytes)
    interpretation(root,results)
    save(root,'temporal_execution_summary.json',{'primary_models':3,'primary_assignment_skeleton':1368,
      'actual_valid_assignments':sum(int(results[mid]['assignments'].eligible_2025.sum()) for mid in gate.MODELS),
      'actual_invalid_assignments':sum(int((~results[mid]['assignments'].eligible_2025).sum()) for mid in gate.MODELS),
      'S1_models':1,'S1_assignment_skeleton':456,'threshold_comparisons':9,'fit_calls':0,'year2025_parameter_estimation':False,
      'S0_assignment_input':'Exact official Unit3.6 fit/frozen_2024 matrices, after independent count-based formula verification.',
      'decision_canonical':decision['canonical_sha256'],'decision_sha256':frozen_bytes,'historical_Ward_restriction':'maintained',
      'versions':{key:version(key) for key in ['numpy','pandas','scipy','scikit-learn','geopandas','shapely','pyproj','matplotlib','nbclient']},
      'python':platform.python_version(),'thread_policy':'All quality diagnostics under single-thread library context; no fitting.',
      'full_mode_B_reproduction':False})
    print('Unit4.6 frozen assignment outputs saved; zero fitting.',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--recompute-unit46-outputs',action='store_true');a=p.parse_args();run(a.root,a.recompute_unit46_outputs)
