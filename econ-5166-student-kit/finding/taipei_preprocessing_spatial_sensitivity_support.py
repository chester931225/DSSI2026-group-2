"""Finite fixed-K sensitivity experiments for Unit 4.5, with B frozen before A."""
from pathlib import Path
import argparse, copy
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from scipy.sparse.csgraph import connected_components
from sklearn.preprocessing import StandardScaler
import validate_taipei_sensitivity_execution as gate
import taipei_cluster_profiling_interpretation_support as p44
import taipei_cluster_stability_algorithm_comparison_support as p43
import taipei_k_selection_cluster_validation_support as k42

s,OUT=gate.s,gate.OUT
TIER1=['B-M04-K2','A-M03-K3','A-M04-K2']
TIER2=['B-M03-K2','B-M04-K3','A-M03-K2','A-M04-K3']
REPRESENTATIVES=['B-M04-K2__S1_full','A-M03-K3__raw','A-M04-K2__leave_location_out']

def clean(x):
    if isinstance(x,np.ndarray):return clean(x.tolist())
    if isinstance(x,dict):return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [clean(v) for v in x]
    return s.prep.audit.clean(x)

def save(root,name,obj):s.write(root/OUT/name,clean(obj))

def design():
    rows=[]
    def add(mid,name,factor,alternative,preprocessing='alternative_fitted',centers='refitted',required=True):
        route,pipe,ks=mid.split('-');k=int(ks[1:])
        rows.append({'experiment_id':mid+'__'+name,'route':route,'period':'2024' if route=='B' else 'Pooled',
          'reference_model_id':mid,'tier':1 if mid in TIER1 else 2,'changed_factor':factor,'alternative':alternative,
          'name':name,'pipeline':pipe,'k':k,'original_specification':'S0/T0/A1/compatible/standard/'+('feature' if pipe=='M03' else 'block'),
          'preprocessing_policy':preprocessing,'centers_policy':centers,'required':required,
          'expected_comparison':'common-village membership, profiles and appropriate common feature spaces',
          'sample_weight':None,'configuration':k42.settings(route,k)})
    for mid in TIER1+TIER2:
        pipe=mid.split('-')[1]
        for name in ['raw','eb']:add(mid,name,'proportion',name+' / standard / '+('feature' if pipe=='M03' else 'block'))
        add(mid,'A2','feature_set','A2; M08 additionally redefines four equal blocks' if pipe=='M04' else 'A2 M07')
        add(mid,'strict','intersection_definition','strict replaces broad; no duplicated location dimension')
        add(mid,'T10_fixed','threshold','T10 with T0 preprocessing','frozen_T0')
        add(mid,'S1_fixed_refit','spatial','S1 with S0 preprocessing, refitted centers','frozen_S0')
        add(mid,'weight','weighting','M04' if pipe=='M03' else 'M03','existing_alternative')
        if mid in TIER1:
            for name in ['T5_fixed','T5_refit','T10_refit']:
                add(mid,name,'threshold',name,'frozen_T0' if name.endswith('fixed') else 'threshold_refitted')
            add(mid,'S1_assignment','spatial','S1 same-period nearest frozen S0 centers','frozen_S0','frozen_S0')
            add(mid,'S1_full','spatial','S1-specific prior and scaler','specification_refitted')
            add(mid,'leave_location_out','leave_location_out','A1_without_location; M04 seven-dimensional two-block weighting','frozen_S0_projected')
    for name in ['M01','M05','M10']:
        add('A-M03-K3',name,'scaling',name)
    for strength in [5,10,20]:add('A-M03-K3','fixed'+str(strength),'fixed_smoothing','M03-Fixed'+str(strength),required=False)
    for mid in ['A-M03-K3','A-M04-K2']:
        for spec in ['S2','S3']:
            add(mid,spec+'_assignment','historical_boundary',spec+' frozen S0','frozen_S0','frozen_S0',False)
            add(mid,spec+'_full','historical_boundary',spec+' refit_spec','specification_refitted','refitted',False)
    rows.sort(key=lambda x:(x['route']!='B',x['reference_model_id'],x['name']))
    s.require(len(rows)==81 and len({r['experiment_id'] for r in rows})==81,'finite experiment plan')
    return {'unit':'4.5','created_before_any_sensitivity_fit':True,'route_order':['B','A'],
      'experiments':rows,'tiers':{'1':TIER1,'2':TIER2,'3':['A-M03-K8','B-M03-K6','B-M03-K8']},
      'independent_refit_representatives':REPRESENTATIVES,'fit_call_ceiling':120,
      'not_executed':['2025 assignment','new K search','Ward fits','Dataset B/C comparisons','Track B association',
        'Route B historical S2/S3 (no frozen annual matrices; supplementary not required)'],
      'limitations':['Alternative proportion methods also change their fitted scalers.',
        'A2 block equal uses four blocks, not a strict one-factor eight-dimensional comparison.',
        'Historical village IDs do not imply equal geographic areas. Fixed geography used only for display.',
        'Threshold retained samples are re-clustered; no permanent exclusions.']}

def inputs(root):
    gate.verify44(root);access,loaded,_,_,st=gate.previous.validate(root)
    audit,matrices=s.audit_matrices(root,loaded)
    geo,edges,adj=p44.geo_contract(root,loaded)
    base=root/gate.previous.previous.previous.OUT
    meta=s.read(base/'k_search_model_registry.json')['models']
    centers=s.read(base/'k_search_cluster_centers.json')
    labels=pd.read_csv(base/'k_search_cluster_assignments.csv.gz',dtype={'village_id':str,'period':str})
    catalog=loaded['catalog'];manifest={r['matrix_key']:r for r in catalog['manifest']}
    features=catalog['feature_sets']['A1'];extras=['multi_injury_ratio','strict_intersection_ratio']
    cols=['district_name',s.prep.REGION.COUNT]+[v for f in features+extras for v in [f,loaded['contracts'].loc[f,'numerator'],loaded['contracts'].loc[f,'denominator']]]
    # B/C values are discarded after the mandatory full-table structural audit.
    frames={key:df[cols].copy() for key,df in loaded['frames'].items() if key[1] in ['2024','Pooled']}
    prior=s.read(root/s.prep.PRIORS)
    return {'access':access,'loaded':loaded,'matrices':matrices,'manifest':manifest,'params':loaded['parameters']['parameters'],
      'geo':geo,'edges':edges,'adj':adj,'meta':meta,'centers':centers,'labels':labels,'features':features,
      'contracts':loaded['contracts'],'frames':frames,'priors':prior,'stability':st,'matrix_audit':audit}

def counts(d,route,spec='S0',features=None,ids=None):
    features=features or d['features'];period='2024' if route=='B' else 'Pooled'
    f=d['frames'][spec,period].loc[ids if ids is not None else d['geo'].index]
    x=np.column_stack([f[d['contracts'].loc[j,'numerator']].to_numpy(float) for j in features])
    n=np.column_stack([f[d['contracts'].loc[j,'denominator']].to_numpy(float) for j in features])
    raw=np.divide(x,n,out=np.full_like(x,np.nan),where=n>0)
    s.require(np.allclose(raw,f[features].to_numpy(float),equal_nan=True,atol=1e-12),'Dataset A counts contract')
    return x,n,raw,f[s.prep.REGION.COUNT].to_numpy(int)

def existing_matrix(d,key):
    m=d['manifest'][key];df=d['matrices'][key];p=copy.deepcopy(d['params'][m['parameter_id']]);v=df.to_numpy(float)
    return {'matrix_key':key,'source':'Unit3.6 immutable','newly_derived':False,'route':m['route'],'specification':m['specification'],
      'period':m['period'],'features':list(df.columns),'village_ids':df.index.tolist(),'parameter_id':m['parameter_id'],
      'matrix_sha256':m['matrix_sha256'],'parameters':p,'values':v}

def matrix_for(d,e):
    r=e['route'];period=e['period'];pipe=e['pipeline'];name=e['name'];base=f'{r}:S0:{period}:'
    if name in ['raw','eb','strict','A2','weight','M01','M05','M10'] or name.startswith('fixed'):
        alt={'raw':'M02','eb':'M06','strict':'M09','A2':'M07' if pipe=='M03' else 'M08','weight':'M04' if pipe=='M03' else 'M03'}.get(name,name)
        if name.startswith('fixed'):alt='M03-Fixed'+name[5:]
        m=existing_matrix(d,base+alt+':fit')
        if pipe=='M04' and name in ['raw','eb','strict']:
            weights=np.asarray(d['params'][d['manifest'][base+'M04:fit']['parameter_id']]['weights'])
            m['values']=m['values']*np.sqrt(weights)
            p=m['parameters'];p['weights']=weights.tolist();p['root_weights']=np.sqrt(weights).tolist();p['candidate']['weighting']='block'
            m|={'matrix_key':base+'U45-'+name+'-block:derived','source':m['matrix_key']+' plus existing M04 block weights','newly_derived':True}
        return finalize_matrix(m)
    if name.startswith('T'):
        cut=name.split('_')[0];variant='fixed_T0' if name.endswith('fixed') else 'fit'
        return finalize_matrix(existing_matrix(d,base+pipe+'-'+cut+':'+variant))
    if name=='leave_location_out':
        m=existing_matrix(d,base+'M03:fit');ix=[j for j,f in enumerate(m['features']) if f!='intersection_ratio']
        p=m['parameters'];weights=np.r_[np.full(4,7/8),np.full(3,7/6)] if pipe=='M04' else np.ones(7)
        m['values']=m['values'][:,ix]*np.sqrt(weights);m['features']=[m['features'][i] for i in ix]
        for field in ['centers','scales','fit_variance_ddof0','fit_iqr','prior_ids','block_names']:
            p[field]=[p[field][i] for i in ix]
        p['weights']=weights.tolist();p['root_weights']=np.sqrt(weights).tolist();p['feature_names_in']=m['features']
        p['candidate']['features']=m['features'];p['candidate']['feature_set']='A1_without_location';p['candidate']['weighting']='block' if pipe=='M04' else 'feature'
        p['blocks']={'Temporal':4,'Collision':3}
        m|={'matrix_key':base+'U45-'+pipe+'-leave-location:derived','source':base+'M03:fit, frozen scaler projection','newly_derived':True}
        return finalize_matrix(m)
    spec=name.split('_')[0];full=name.endswith('_full');variant='refit_spec' if full else 'fixed_S0'
    key=f'{r}:{spec}:{period}:{pipe}:{variant}'
    if key in d['matrices']:return finalize_matrix(existing_matrix(d,key))
    s.require(r=='B' and spec=='S1','Annual extension limited to B/2024/S1')
    m=existing_matrix(d,base+pipe+':fit');p=m['parameters'];fs=m['features'];x,n,_,_=counts(d,r,spec,fs)
    usable=(n>0).all(1);ids=d['geo'].index[usable].tolist()
    if full:
        strength=np.array([d['priors']['compatible_m_by_feature'].get(f,d['priors']['compatible_m_other_features']) for f in fs])
        center=x[usable].sum(0)/n[usable].sum(0);alpha=strength*center;beta=strength*(1-center)
        est=(x[usable]+alpha)/(n[usable]+alpha+beta)
        scaler=StandardScaler().fit(est)
        p['centers']=scaler.mean_.tolist();p['scales']=scaler.scale_.tolist();p['fit_variance_ddof0']=scaler.var_.tolist()
        p['fit_iqr']=(np.quantile(est,.75,axis=0)-np.quantile(est,.25,axis=0)).tolist()
        p['fit_ids']=ids;p['n_samples_seen']=len(ids);p['fit_specification']='S1';p['fit_variant']='unit45_refit_spec'
        p['prior_ids']=[f'U45/B/S1/2024/{f}/compatible' for f in fs]
        p['unit45_priors']={'alpha':alpha.tolist(),'beta':beta.tolist(),'strength':strength.tolist(),'center':center.tolist(),'fit_ids':ids}
    else:
        prior=[d['priors']['prior_records'][v] for v in p['prior_ids']]
        alpha=np.array([v['alpha'] for v in prior]);beta=np.array([v['beta'] for v in prior])
        est=(x[usable]+alpha)/(n[usable]+alpha+beta)
    m['values']=((est-p['centers'])/p['scales'])*p['root_weights']
    m|={'matrix_key':key,'source':'Chapter2 annual S1 counts, 2024 only','newly_derived':True,'specification':'S1','village_ids':ids}
    return finalize_matrix(m)

def finalize_matrix(m):
    p=m['parameters']
    if m['newly_derived']:
        p.pop('parameter_id',None);p['unit45_derivation']=m['source'];p['parameter_id']=s.digest(clean(p))
        m['parameter_id']=p['parameter_id'];m['matrix_sha256']=s.prep.matrix_digest(m['village_ids'],m['features'],m['values'])
    s.require(s.prep.matrix_digest(m['village_ids'],m['features'],m['values'])==m['matrix_sha256'],'candidate matrix fingerprint '+m['matrix_key'])
    s.require(m['period'] in ['2024','Pooled'] and (m['route']!='B' or m['period']=='2024'),'2024 fitting isolation')
    return m

def history(root,d):
    results={};unmapped=[];all_families={}
    for route in ['B','A']:
        folder=root/gate.previous.previous.OUT/p43.CUTS[route]
        frame=pd.read_csv(folder/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},keep_default_na=False)
        diag=s.read(folder/'experiment_diagnostics.json')
        bad=frame[frame.aligned_label.lt(0)]
        all_families[route]=bad.experiment_id.str.extract(r'-(init1|init50|fixed|refit|ward_sub|ward_full)-')[0].value_counts().to_dict()
        fixed=frame[frame.experiment_id.str.contains('-fixed-')]
        for mid,f in fixed.groupby('reference_id',sort=False):
            k=int(mid.rsplit('K',1)[1]);groups={g:{'included_attempts':0,'positive_matches':0,'jaccard_all_included':[],'jaccard_matched_only':[]} for g in range(k)}
            affected=[]
            for eid,g in f.groupby('experiment_id',sort=False):
                cmp,aligned=p43.alignment(g.reference_label.to_numpy(int),g.original_label.to_numpy(int),k)
                s.require(np.array_equal(aligned,g.aligned_label),'Historical saved alignment differs')
                s.require(cmp==diag[eid]['compare'] or clean(cmp)==diag[eid]['compare'],'Historical mapping record differs')
                missing=g[aligned<0]
                for v in cmp['groups']:
                    a=groups[v['reference_label']]
                    if v['sampled_reference_n']:
                        a['included_attempts']+=1;a['jaccard_all_included'].append(v['jaccard'] if v['jaccard'] is not None else 0)
                    if v['jaccard'] is not None:a['positive_matches']+=1;a['jaccard_matched_only'].append(v['jaccard'])
                if len(missing):
                    affected.append({'experiment_id':eid,'sample_id':g.sample_id.iloc[0],'requested_k':k,'effective_k':diag[eid]['effective_k'],
                      'unmapped_rows':len(missing),'mapping':cmp['map_original_to_reference'],'table':cmp['table'],
                      'unmatched_original':cmp['unmatched_original'],'unmatched_reference':cmp['unmatched_reference'],
                      'reason':'Hungarian optimum includes zero-overlap pair(s); positive-overlap-only mapping omits those original labels. Not a degenerate K model.'})
                    unmapped+=missing[['experiment_id','reference_id','village_id','sample_id','original_label','reference_label','aligned_label']].to_dict('records')
            for a in groups.values():
                a['jaccard_all_included']=p44.distribution(a['jaccard_all_included']);a['jaccard_matched_only']=p44.distribution(a['jaccard_matched_only'])
            results[mid]={'unmapped_rows':int((f.aligned_label<0).sum()),'experiments':affected,'groups':groups,
              'affected_statistics':['Matched-only Jaccard/profile quantiles have group-specific attempt denominators; inclusive Jaccard here assigns zero for unmatched present groups.',
                'Village stability on all inclusions differs from conditional valid-alignment stability. ARI/NMI are label invariant and unaffected by mapping omissions.']}
    s.require({m:v['unmapped_rows'] for m,v in results.items() if v['unmapped_rows']}=={'B-M03-K6':58,'B-M03-K8':104,'A-M03-K8':71},'Historical 233 rows')
    s.require(all(results[m]['unmapped_rows']==0 for m in TIER1+TIER2),'Major candidate historical alignment issue; stop')
    save(root,'unit43_historical_alignment_addendum.json',{'status':'independent corrective supplement; originals preserved','fixed_family_total_unmapped':len(unmapped),
      'old_summary_inconsistent_with_saved_rows':True,'models':results,'unmapped_rows':unmapped,'other_families_unmapped_counts':all_families,
      'seven_detailed_candidates_unmapped':0,'high_k_limit':'No blanket immunity claim. Use per-cluster matching counts and conditional versus inclusion denominators.'})
    return results

def build_registry(root,d):
    plan=s.read(root/gate.PLAN);matrices={};rows=[]
    for e0 in plan['experiments']:
        e=copy.deepcopy(e0);m=matrix_for(d,e);key=m['matrix_key'];matrices[key]=m
        e|={'candidate_matrix_key':key,'matrix_sha256':m['matrix_sha256'],'parameter_id':m['parameter_id'],
          'feature_set':m['features'],'sample_policy':m['village_ids'],'alternative_specification':m['specification']}
        rows.append(e)
    serial={key:{k:v for k,v in m.items() if k!='values'}|({'derived_values':m['values'].tolist()} if m['newly_derived'] else {}) for key,m in matrices.items()}
    previous=gate.previous.previous
    previous.write_once(root/OUT/'sensitivity_matrix_registry.json',clean({'matrices':serial,'upstream_80_matrix_audit':d['matrix_audit']['n_matrices']}))
    previous.write_once(root/OUT/'sensitivity_experiment_registry.json',clean({'plan_sha256':s.sha(root/gate.PLAN),'written_before_any_sensitivity_fit':True,'experiments':rows}))
    return rows,matrices

def blocks(x,y,features,k):
    grand=x.mean(0);tss=np.square(x-grand).sum(0);wss=np.zeros(len(features))
    for a in range(k):
        group=x[y==a]
        if len(group):wss+=np.square(group-group.mean(0)).sum(0)
    bss=tss-wss;total=bss.sum();out={}
    for b in dict.fromkeys(s.prep.BLOCK[f] for f in features):
        ix=np.array([s.prep.BLOCK[f]==b for f in features]);t,w,v=tss[ix].sum(),wss[ix].sum(),bss[ix].sum()
        out[b]={'tss':t,'wss':w,'bss':v,'bss_tss':v/t if t else None,'share_of_bss':v/total if total else None}
    return out

def profile(d,e,m,y,centers):
    ids=m['village_ids'];r=e['route'];spec=m['specification'];features=d['features']+['multi_injury_ratio','strict_intersection_ratio']
    x,n,raw,obs=counts(d,r,spec,features,ids);_,_,s0raw,_=counts(d,r,'S0',features,ids)
    pp=m['parameters'];smooth=m['values']/pp['root_weights']*pp['scales']+pp['centers']
    inverse=centers/pp['root_weights']*pp['scales']+pp['centers'];groups=[]
    city=np.nanmean(counts(d,r,spec,features)[2],axis=0)
    for label in range(e['k']):
        at=y==label
        if not at.any():groups.append({'label':label,'n':0,'absent':True});continue
        num=x[at].sum(0);den=n[at].sum(0);mu=np.nanmean(raw[at],axis=0)
        groups.append({'label':label,'n':int(at.sum()),'raw_mean':mu,'raw_median':np.nanmedian(raw[at],axis=0),
          'raw_statistics':[p44.distribution(raw[at,j]) for j in range(len(features))],
          'numerator_sum':num,'denominator_sum':den,'weighted_ratio':np.divide(num,den,out=np.full(len(features),np.nan),where=den>0),
          'smoothed_mean':smooth[at].mean(0),'inverse_fit_center':inverse[label],
          's0_raw_mean':np.nanmean(s0raw[at],axis=0),'city_difference_pp':100*(mu-city),
          'min_denominator':p44.distribution(n[at,:8].min(1)),'low_lt5':int((n[at,:8].min(1)<5).sum()),'low_lt10':int((n[at,:8].min(1)<10).sum()),
          'observed_accidents_context_only':int(obs[at].sum())})
    pair=[{'left':a,'right':b,'pp_right_minus_left':100*(np.asarray(groups[b]['raw_mean'])-groups[a]['raw_mean'])}
      for a in range(e['k']) for b in range(a+1,e['k']) if groups[a]['n'] and groups[b]['n']]
    return {'features':features,'model_features':m['features'],'city_equal_village_mean':city,'groups':groups,'pairwise_pp':pair,
      'inverse_center_scale':'method-specific input proportion; fixed-assignment fit center differs from member mean'}

def compare(d,e,m,y):
    mid=e['reference_model_id'];ref=d['labels'][d['labels'].model_id.eq(mid)].set_index('village_id')
    ids=m['village_ids'];common=[i for i in ids if i in ref.index];ix=np.array([ids.index(i) for i in common])
    a=ref.loc[common].original_label.to_numpy(int);b=y[ix];cmp,aligned=p43.alignment(a,b,e['k'])
    s.require(len(common)>0,'No common eligible villages')
    return cmp|{'reference_n':len(ref),'alternative_n':len(ids),'common_n':len(common),'changed_n':int((aligned!=a).sum()),
      'unmapped_rows':int((aligned<0).sum()),'common_village_ids':common,'excluded_reference_ids':sorted(set(ref.index)-set(ids))},ix,aligned

def geographic(d,e,m,y,cmp,aligned):
    ids=m['village_ids'];geo=d['geo'].loc[ids];left=d['labels'][d['labels'].model_id.eq(e['reference_model_id'])].set_index('village_id')
    district=pd.crosstab(geo.district_id,pd.Series(y,index=geo.index)).reindex(columns=range(e['k']),fill_value=0)
    original=d['geo'].index;ix=original.get_indexer(ids);adj=d['adj'][ix][:,ix];components=[]
    for label in range(e['k']):
        sel=np.flatnonzero(y==label)
        if len(sel):num,lab=connected_components(adj[sel][:,sel],directed=False);size=np.bincount(lab)
        else:num,size=0,np.array([],int)
        components.append({'label':label,'n':len(sel),'components':num,'largest_component':int(size.max()) if len(size) else 0,
          'area_km2_fixed_display_only':float(geo.area_km2.to_numpy()[sel].sum()),'isolates':int((np.asarray(adj[sel].sum(1)).ravel()==0).sum())})
    full=d['frames']['S0',e['period']][s.prep.REGION.COUNT]
    kept=full.loc[ids];excluded=cmp['excluded_reference_ids']
    coverage={'retained_n':len(ids),'excluded_n':len(excluded),'retained_accidents':int(kept.sum()),
      'accident_share':float(kept.sum()/full.sum()),'fixed_area_share':float(geo.area_km2.sum()/d['geo'].area_km2.sum()),
      'excluded_by_reference_cluster':left.loc[excluded].original_label.value_counts().sort_index().to_dict() if excluded else {},
      'excluded_ids':excluded,'excluded_by_district':d['geo'].loc[excluded].district_id.value_counts().sort_index().to_dict() if excluded else {}}
    return {'district_ids':district.index.tolist(),'district_cluster_counts':district.to_numpy().tolist(),
      'district_cluster_shares':district.div(district.sum(axis=1),axis=0).to_numpy().tolist(),'components':components,'coverage':coverage,
      'changed_by_district':d['geo'].loc[cmp['common_village_ids']].loc[aligned!=left.loc[cmp['common_village_ids']].original_label.to_numpy()].district_id.value_counts().to_dict(),
      'crs':'EPSG:3826','geometry_join':'fixed village_id; historical specs area used only for display; no geometric modifications'}

def fit_one(root,d,e,m,cache):
    gate.authorize(root)
    x=m['values'];k=e['k'];identity=(m['matrix_key'],k,e['configuration']['random_state'],e['centers_policy'])
    if identity in cache:return cache[identity]|{'origin':'reused within-unit fit','reused_model':cache[identity]['first_experiment']}
    if e['centers_policy']=='frozen_S0':
        centers=np.asarray(d['centers'][e['reference_model_id']]['space_model']);dist=cdist(x,centers);y=dist.argmin(1)
        result={'y':y,'centers':centers,'inertia':float(np.square(dist[np.arange(len(x)),y]).sum()),'iterations':None,'warnings':[],'threadpool':[],
          'origin':'frozen same-period assignment','fit_performed':False}
    else:
        reusable=[]
        for mid,meta in d['meta'].items():
            if meta['matrix_key']==m['matrix_key'] and meta['k']==k and meta['parameters']==e['configuration']:reusable.append(mid)
        if reusable:
            s.require(len(reusable)==1,'Ambiguous reuse');mid=reusable[0];meta=d['meta'][mid]
            labels=d['labels'][d['labels'].model_id.eq(mid)].set_index('village_id').loc[m['village_ids']].original_label.to_numpy(int)
            s.require(meta['matrix_sha256']==m['matrix_sha256'] and meta['parameter_id']==m['parameter_id'],'Existing model fingerprint')
            result={'y':labels,'centers':np.asarray(d['centers'][mid]['space_model']),'inertia':meta['inertia'],'iterations':meta['n_iter'],
              'warnings':meta['warning_records'],'threadpool':meta['threadpool'],'origin':'reused Unit4.2 '+mid,'fit_performed':False}
        else:
            model,w,t=k42.baseline.fit(x,{key:v for key,v in e['configuration'].items() if key!='sample_weight'})
            result={'y':model.labels_,'centers':model.cluster_centers_,'inertia':float(model.inertia_),'iterations':int(model.n_iter_),
              'warnings':w,'threadpool':t,'origin':'new sensitivity fit','fit_performed':True}
    result['first_experiment']=e['experiment_id'];cache[identity]=result
    return result

def run_route(root,d,route,experiments,matrices):
    cache={};models={};profiles={};comparisons={};block={};geography={};assign=[];center={}
    for e in experiments:
        if e['route']!=route:continue
        eid=e['experiment_id'];m=matrices[e['candidate_matrix_key']];res=fit_one(root,d,e,m,cache);x=m['values'];y=res['y'];cz=res['centers']
        met,si,member=k42.metrics(x,y,e['k']);dist=cdist(x,cz);order=np.sort(dist,axis=1)
        s.require(np.array_equal(dist.argmin(1),y) and np.isclose(np.square(x-cz[y]).sum(),res['inertia'],rtol=1e-8,atol=5e-10),'Nearest centers or inertia')
        cmp,ix,aligned=compare(d,e,m,y);comparisons[eid]=cmp
        profiles[eid]=profile(d,e,m,y,cz)
        mid=e['reference_model_id'];refkey=d['meta'][mid]['matrix_key'];refmatrix=d['matrices'][refkey].loc[m['village_ids']].to_numpy(float)
        refp=d['params'][d['manifest'][refkey]['parameter_id']]
        common=refmatrix/refp['root_weights']
        block[eid]={'native_unweighted':blocks(x/m['parameters']['root_weights'],y,m['features'],e['k']),
          'common_S0_A1_unweighted':blocks(common,y,d['features'],e['k']),
          'common_A1_internal':k42.metrics(common,y,e['k'])[0]}
        if e['name']=='leave_location_out':block[eid]['common_seven_unweighted']=blocks(common[:,[0,1,2,3,5,6,7]],y,m['features'],e['k'])
        geography[eid]=geographic(d,e,m,y,cmp,aligned)
        center[eid]={'features':m['features'],'fitted_model_space':cz,'member_model_space':member,
          'inverse_proportion':cz/m['parameters']['root_weights']*m['parameters']['scales']+m['parameters']['centers']}
        ref=d['labels'][d['labels'].model_id.eq(mid)].set_index('village_id');baseids=d['geo'].index
        f=pd.DataFrame({'village_id':baseids,'experiment_id':eid,'reference_model_id':mid,'family':e['changed_factor'],'route':route,
          'eligible':baseids.isin(m['village_ids']),'reference_label':ref.loc[baseids].original_label.to_numpy(int)})
        af=pd.DataFrame({'village_id':m['village_ids'],'original_label':y,'silhouette':si,
          'nearest_distance':order[:,0],'margin':order[:,1]-order[:,0]}).set_index('village_id')
        af['aligned_label']=-1;af.loc[cmp['common_village_ids'],'aligned_label']=aligned
        f=f.join(af,on='village_id');f['valid_comparison']=f.eligible & f.aligned_label.ge(0)
        f['agrees']=f.valid_comparison & f.aligned_label.eq(f.reference_label)
        f['changed']=f.eligible & ~f.agrees
        assign.append(f)
        models[eid]={k:v for k,v in res.items() if k not in ['y','centers']}|{'matrix_key':m['matrix_key'],'matrix_sha256':m['matrix_sha256'],
          'parameter_id':m['parameter_id'],'configuration':e['configuration'],'native_metrics':met,'sample_n':len(x),'effective_k':len(np.unique(y))}
        print(eid,res['origin'],'N',len(x),'ARI',round(cmp['ari'],6),flush=True)
    decision={'route':route,'period':'2024' if route=='B' else 'Pooled','models':models,'comparisons':comparisons,
      'profiles':profiles,'blocks':block,'geography':geography}
    if route=='B':
        decision|={'fixed_before_route_a_fit':True,'used_periods':['2024'],'pooled_or_2025_fit':False,
          'recommendations':route_recommendations(decision),'Unit46_execution_authorized':False}
        decision['canonical_sha256']=s.digest(clean(decision))
        gate.previous.previous.write_once(root/OUT/'route_b_2024_sensitivity_record.json',clean(decision))
    return decision,pd.concat(assign,ignore_index=True),center

def route_recommendations(result):
    rows={};models=result['models'];cmp=result['comparisons'];route=result['route']
    for mid in (TIER1+TIER2):
        if not mid.startswith(route+'-'):continue
        rows[mid]={'status':'retain candidate; final model undecided','evidence_by_family':{}}
        for family in ['raw','eb','weight','A2','strict','T10_fixed','S1_fixed_refit','leave_location_out']:
            eid=mid+'__'+family
            if eid in cmp:rows[mid]['evidence_by_family'][family]={key:cmp[eid][key] for key in ['ari','nmi','aligned_agreement','changed_n','common_n']}
        vals=[r['ari'] for r in rows[mid]['evidence_by_family'].values() if r['ari'] is not None]
        rows[mid]['minimum_descriptive_ari']=min(vals);rows[mid]['assessment']='方法敏感' if min(vals)<.5 else '部分穩健'
        rows[mid]['criterion']='Minimum ARI <0.5 marks membership sensitivity in this selected method family; no weighted score and no rejection threshold.'
        rows[mid]['next_unit_role']='M04 K2 primary cross-year candidate, M04 K3 and M03 K2 necessary comparisons' if route=='B' else 'M03 K3 multidimensional candidate and M04 K2 location-oriented comparison; K2/K3 complementary controls'
    return rows

def method_summary(root,assign,d):
    old=pd.read_csv(root/gate.previous.OUT/'cluster_village_profiles.csv.gz',dtype={'village_id':str})
    output=[]
    for (mid,family),f in assign.groupby(['reference_model_id','family']):
        b=old[old.model_id.eq(mid)].set_index('village_id')
        g=f.groupby('village_id').agg(eligible_specs=('eligible','sum'),valid_specs=('valid_comparison','sum'),agreements=('agrees','sum'))
        # All eligible comparisons are primary; unmatched assignments count as non-agreements.
        g['agreement_all_eligible']=g.agreements/g.eligible_specs.replace(0,np.nan)
        g['agreement_valid_alignment']=g.agreements/g.valid_specs.replace(0,np.nan)
        g['reference_label']=b.label;g['reference_silhouette']=b.reference_silhouette;g['reference_margin']=b.reference_margin
        g['resampling_stability']=b.assignment_stability;g['min_valid_denominator']=b.minimum_valid_denominator
        g['denominator_lt5']=g.min_valid_denominator.lt(5);g['denominator_lt10']=g.min_valid_denominator.lt(10)
        g['reference_model_id']=mid;g['family']=family;output.append(g.reset_index())
    return pd.concat(output,ignore_index=True)

def restore_route(root,d,route,experiments,matrices):
    """Recover already frozen B results without another fit after serialization failure."""
    path=root/OUT/'route_b_2024_sensitivity_record.json';record=s.read(path)
    content={k:v for k,v in record.items() if k!='canonical_sha256'}
    s.require(s.digest(content)==record['canonical_sha256'] and route=='B','Frozen route B content')
    output=[];centers={}
    for e in experiments:
        if e['route']!=route:continue
        eid=e['experiment_id'];m=matrices[e['candidate_matrix_key']];p=m['parameters'];x=m['values']
        inv=np.array([g['inverse_fit_center'] for g in record['profiles'][eid]['groups']])
        cz=(inv-p['centers'])/p['scales']*p['root_weights'];dist=cdist(x,cz);y=dist.argmin(1)
        cmp,ix,aligned=compare(d,e,m,y)
        s.require(clean(cmp)==record['comparisons'][eid],'Recovered B labels differ from frozen comparison')
        s.require(np.bincount(y,minlength=e['k']).tolist()==record['models'][eid]['native_metrics']['sizes'],'Recovered B group sizes')
        met,si,member=k42.metrics(x,y,e['k']);order=np.sort(dist,axis=1)
        ref=d['labels'][d['labels'].model_id.eq(e['reference_model_id'])].set_index('village_id');ids=d['geo'].index
        f=pd.DataFrame({'village_id':ids,'experiment_id':eid,'reference_model_id':e['reference_model_id'],'family':e['changed_factor'],
          'route':route,'eligible':ids.isin(m['village_ids']),'reference_label':ref.loc[ids].original_label.to_numpy(int)})
        a=pd.DataFrame({'village_id':m['village_ids'],'original_label':y,'aligned_label':aligned,'silhouette':si,
          'nearest_distance':order[:,0],'margin':order[:,1]-order[:,0]}).set_index('village_id')
        f=f.join(a,on='village_id');f['valid_comparison']=f.eligible&f.aligned_label.ge(0)
        f['agrees']=f.valid_comparison&f.aligned_label.eq(f.reference_label);f['changed']=f.eligible&~f.agrees;output.append(f)
        centers[eid]={'features':m['features'],'fitted_model_space':cz,'member_model_space':member,'inverse_proportion':inv}
    print('Restored frozen B: no new K-means fits.',flush=True)
    return record,pd.concat(output,ignore_index=True),centers

def findings(root,all_results):
    support={};contra={}
    for mid in ['B-M04-K2','A-M04-K2']:
        rows=[]
        for eid,p in all_results['profiles'].items():
            if not eid.startswith(mid+'__'):continue
            means=[g['raw_mean'][4] for g in p['groups'] if g['n']]
            strict=[g['raw_mean'][9] for g in p['groups'] if g['n']]
            weight=[g['weighted_ratio'][4] for g in p['groups'] if g['n']]
            rows.append({'experiment_id':eid,'broad_gap_pp':100*(max(means)-min(means)),'strict_gap_pp':100*(max(strict)-min(strict)),
              'weighted_broad_gap_pp':100*(max(weight)-min(weight)),
              'location_share_common_bss':all_results['blocks'][eid]['common_S0_A1_unweighted']['Location']['share_of_bss'],
              'ari':all_results['comparisons'][eid]['ari']})
        support[mid]=rows;contra[mid]=[r for r in rows if r['ari']<.5 or r['broad_gap_pp']<10]
    finding={'finding_id':'02','status':'Pending student review','assessment':'Supported with qualification',
      'scope':'Location-oriented M04 K2 under explicitly specified feature weighting; no universal natural cluster claim.',
      'supported_evidence':support,'counter_evidence':contra,
      'proposed_statement_zh':'在明定的區塊等權事故組成分類下，路口及附近事故比例是可辨識的里級區隔面向；逐里分類及其區隔強度依特徵權重、路口定義及是否保留位置特徵而變，不能推論為自然群組或個人風險。',
      'limits':['Not independent validation: Dataset A constructed the clusters.','No 2025 assignment or temporal transfer has yet been evaluated.',
        'Future Unit4.6 required, methods are not random independent draws, no causal interpretation.'],
      'original_unit44_draft_preserved':True,'student_adoption':False}
    save(root,'research_finding_02_evidence_addendum.json',finding)
    return finding

def run(root):
    root=Path(root).resolve()
    if (root/OUT/'sensitivity_execution_summary.json').is_file():
        gate.verify44(root);gate.authorize(root)
        print('Completed Unit 4.5 outputs already exist; no sensitivity fit repeated.',flush=True)
        return None,{k:s.read(root/OUT/f) for k,f in [('models','sensitivity_model_registry.json'),
          ('comparisons','sensitivity_comparison_metrics.json'),('profiles','sensitivity_cluster_profiles.json'),
          ('blocks','sensitivity_block_diagnostics.json'),('geography','sensitivity_geographic_diagnostics.json')]}
    plan=design()
    gate.previous.previous.write_once(root/gate.PLAN,plan);gate.record(root)
    ready=gate.authorize(root);ready['negative_tests']=gate.negative(root)
    d=inputs(root);ready['source_hashes']=d['access']['source_hashes']|gate.FIXED44
    save(root,'execution_readiness.json',ready)
    history(root,d);experiments,matrices=build_registry(root,d)
    ready['registry_sha256']=s.sha(root/OUT/'sensitivity_experiment_registry.json');save(root,'execution_readiness.json',ready)
    result={key:{} for key in ['models','comparisons','profiles','blocks','geography']};assign=[];centers={}
    frozen=None
    for route in ['B','A']:
        if route=='A':
            path=root/OUT/'route_b_2024_sensitivity_record.json';s.verify_file(path,frozen)
        if route=='B' and (root/OUT/'route_b_2024_sensitivity_record.json').is_file():
            r,a,c=restore_route(root,d,route,experiments,matrices)
        else:
            r,a,c=run_route(root,d,route,experiments,matrices)
        if route=='A':
            save(root,'route_a_sensitivity_record.json',r)
            p43.gz_csv(root/OUT/'route_a_assignments.csv.gz',a)
        for key in result:result[key]|=r[key]
        assign.append(a);centers|=c
        if route=='B':frozen=s.sha(root/OUT/'route_b_2024_sensitivity_record.json')
    labels=pd.concat(assign,ignore_index=True)
    p43.gz_csv(root/OUT/'sensitivity_assignments.csv.gz',labels)
    method=method_summary(root,labels,d);p43.gz_csv(root/OUT/'village_method_sensitivity.csv.gz',method)
    for file,key in [('sensitivity_model_registry.json','models'),('sensitivity_comparison_metrics.json','comparisons'),
       ('sensitivity_cluster_profiles.json','profiles'),('sensitivity_block_diagnostics.json','blocks'),('sensitivity_geographic_diagnostics.json','geography')]:save(root,file,result[key])
    save(root,'sensitivity_cluster_centers.json',centers)
    recommendations={route:route_recommendations({'route':route,**result}) for route in ['B','A']}
    save(root,'candidate_sensitivity_recommendations.json',{'routes':recommendations,'final_selection':False,'B_record_sha256':frozen,
      'scope':'Tier3 historical correction only; no new high-K fitting','families_separate':True})
    finding=findings(root,result)
    attempts=root/OUT/'execution_attempt_history.json'
    attempt_history=s.read(attempts) if attempts.is_file() else {'recovery_repeated_fit_calls':0}
    retry_count=attempt_history['recovery_repeated_fit_calls']
    counts0={'experiments':len(experiments),'new_fit_calls':sum(v['fit_performed'] and v['origin']=='new sensitivity fit' for v in result['models'].values()),
      'reused_unit42':sum(v['origin'].startswith('reused Unit4.2') for v in result['models'].values()),
      'reused_within_unit':sum(v['origin']=='reused within-unit fit' for v in result['models'].values()),
      'fixed_assignments':sum(v['origin']=='frozen same-period assignment' for v in result['models'].values()),
      'matrices_used':len(matrices),'new_derived_matrices':sum(m['newly_derived'] for m in matrices.values()),
      'independent_refit_calls_planned':len(REPRESENTATIVES),'B_frozen_sha256':frozen,
      'initial_serialization_failure_A_fit_calls_repeated':retry_count,
      'recovery_note':attempt_history.get('description','No recovery fits recorded for this execution.')}
    counts0['total_actual_kmeans_calls_including_recovery_and_planned_verification']=counts0['new_fit_calls']+retry_count+len(REPRESENTATIVES)
    s.require(counts0['total_actual_kmeans_calls_including_recovery_and_planned_verification']<=120,'Fit ceiling including recovery')
    save(root,'sensitivity_execution_summary.json',counts0)
    save(root,'unit46_handoff.json',{'unit':'4.6','execution_authorized':False,'local_technical_ready':False,'verification_pending':True,
      'route_B_recommendations':recommendations['B'],'route_A_recommendations':recommendations['A'],
      'B_sensitivity_record_sha256':frozen,'finding02_status':finding['assessment']+'; pending student review',
      'no_2025_assignment':True,'final_k_selected':False,'final_pipeline_selected':False,
      'needed':['Obtain separate student authorization.','Use frozen 2024 parameters and centers for 2025; eligibility and coverage first.',
        'Preserve 2024-only candidate rationale; prior Chapter3 2025 access means no claim of pristine blind holdout.'],
      'limits':plan['limitations']})
    print(counts0,flush=True)
    return d,result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args();run(a.root)
