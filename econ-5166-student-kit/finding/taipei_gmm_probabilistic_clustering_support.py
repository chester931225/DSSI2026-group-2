"""Finite GMM experiments on the immutable M03 matrix. B/C values are never loaded."""
from pathlib import Path
import argparse,contextlib,inspect,itertools,platform,warnings
import numpy as np
import pandas as pd
import scipy,sklearn,threadpoolctl
from scipy.special import logsumexp,xlogy
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from scipy.stats import spearmanr
from sklearn.mixture import GaussianMixture
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score,silhouette_samples,calinski_harabasz_score,davies_bouldin_score
import validate_taipei_gmm_execution as gate
import taipei_cross_year_temporal_stability_support as old

s,OUT=gate.s,gate.OUT
F,ZH=old.FEATURES,old.LABELS_ZH
TEMP=Path('data/temp/unit51a_gmm')
P51=gate.previous.OUT
P47=gate.previous.previous.OUT
IN_GMM=False

def save(root,name,value):s.write(root/OUT/name,old.clean(value))

def guard():
    from sklearn.cluster import KMeans,AgglomerativeClustering
    from sklearn.preprocessing import StandardScaler,RobustScaler
    if getattr(KMeans.fit,'_gmm_guard',False):return
    for cls in [KMeans,AgglomerativeClustering,StandardScaler,RobustScaler]:
        for method in ['fit','fit_predict','partial_fit']:
            if not hasattr(cls,method):continue
            original=getattr(cls,method)
            def blocked(*args,_original=original,_cls=cls,**kwargs):
                if _cls is KMeans and IN_GMM:return _original(*args,**kwargs)
                raise RuntimeError('Unit5.1A forbids formal KMeans/Ward/scaler fitting; only GMM internal initialization allowed')
            blocked._gmm_guard=True;setattr(cls,method,blocked)

class AuditedGMM(GaussianMixture):
    def _print_verbose_msg_init_beg(self,n_init):
        if not hasattr(self,'attempt_log'):self.attempt_log=[]
        self.attempt_log.append({'initialization':int(n_init),'iterations':0,'completed':False})
        return super()._print_verbose_msg_init_beg(n_init)
    def _print_verbose_msg_iter_end(self,n_iter,diff_ll):
        self.attempt_log[-1]['iterations']=int(n_iter)
        return super()._print_verbose_msg_iter_end(n_iter,diff_ll)
    def _print_verbose_msg_init_end(self,ll,converged):
        self.attempt_log[-1].update(completed=True,lower_bound=float(ll),converged=bool(converged))
        return super()._print_verbose_msg_init_end(ll,converged)

def parameters_number(k,cov,p=8):return (k-1)+k*p+{'spherical':k,'diag':k*p,'tied':p*(p+1)//2,'full':k*p*(p+1)//2}[cov]

def covariance_matrices(p):
    k=p['k'];v=np.asarray(p['covariances']);c=p['covariance_type'];dim=len(p['feature_order'])
    if c=='full':return v
    if c=='tied':return np.repeat(v[None,:,:],k,axis=0)
    if c=='diag':return np.array([np.diag(row) for row in v])
    return np.array([np.eye(dim)*w for w in v])

def posterior(z,p,details=False):
    means=np.array(p['means']);cov=covariance_matrices(p);scores=[];parts=[]
    for k in range(p['k']):
        sign,logdet=np.linalg.slogdet(cov[k]);s.require(sign>0,'Positive covariance determinant')
        dif=z-means[k];quad=np.einsum('ij,ji->i',dif,np.linalg.solve(cov[k],dif.T))
        score=np.log(p['mixing_weights'][k])-.5*(logdet+quad+z.shape[1]*np.log(2*np.pi))
        scores.append(score);parts.append({'log_weight':np.log(p['mixing_weights'][k]),'log_determinant':logdet,'mahalanobis_squared':quad,'score':score})
    scores=np.stack(scores,axis=1);density=logsumexp(scores,axis=1);prob=np.exp(scores-density[:,None])
    return (prob,density,parts) if details else (prob,density)

def uncertainty(prob):
    k=prob.shape[1];order=np.argsort(-prob,axis=1,kind='stable');first=prob.max(1)
    second=prob[np.arange(len(prob)),order[:,1]] if k>1 else np.full(len(prob),np.nan)
    entropy=-np.sum(xlogy(prob,prob),axis=1)/np.log(k) if k>1 else np.full(len(prob),np.nan)
    return {'map':order[:,0],'max_posterior':first,'second_posterior':second,'probability_margin':first-second,'entropy':entropy,
      'tie':first==second if k>1 else np.zeros(len(prob),bool)}

def load(root):
    gate.verify_sources(root);gate.authorize(root);guard()
    km=gate.previous.verify_model_fingerprints(root)['A-M03-K3'];ids=km['fitting_village_ids']
    keys=['A:S0:Pooled:'+q+':fit' for q in ['M02','M03','M06','M09']]+['A:S1:Pooled:M03:fixed_S0','A:S1:Pooled:M03:refit_spec']
    registry={r['matrix_key']:r for r in s.read(root/old.PREP/'candidate_pipeline_registry.json')['manifest']}
    long=pd.read_csv(root/old.PREP/'candidate_feature_matrices.csv.gz',dtype={'village_id':str,'period':str},converters={'value':float})
    matrices={key:long[long.matrix_key.eq(key)].pivot(index='village_id',columns='feature',values='value').reindex(columns=registry[key]['features']).sort_index() for key in keys}
    for key,t in matrices.items():
        s.require(t.index.tolist()==ids and np.isfinite(t).all().all(),'Fixed matrix sample/order '+key)
        s.require(s.prep.matrix_digest(ids,registry[key]['features'],t.to_numpy())==registry[key]['matrix_sha256'],'Official matrix '+key)
    z=matrices[gate.MATRIX_KEY].to_numpy();s.require(s.prep.matrix_digest(ids,F,z)==gate.MATRIX_FP,'M03 expected fingerprint')
    columns=['specification','village_id']+F+[f.removesuffix('_ratio')+e for f in F for e in ['_numerator','_denominator']]
    frame=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=columns,dtype={'village_id':str},na_values=['__MISSING__'])
    frames={spec:t.set_index('village_id').loc[ids] for spec,t in frame.groupby('specification')}
    q=frames['S0'];raw=q[F].to_numpy(float);x=q[[f.removesuffix('_ratio')+'_numerator' for f in F]].to_numpy(float);n=q[[f.removesuffix('_ratio')+'_denominator' for f in F]].to_numpy(float)
    smooth=(x+km['prior_alpha'])/(n+np.array(km['prior_alpha'])+km['prior_beta'])
    s.require((n>0).all() and np.allclose(raw,x/n) and np.allclose((smooth-km['preprocessing']['centers'])/km['preprocessing']['scales'],z),'A-only raw/smooth contract')
    metadata=pd.read_csv(root/P51/'village_assignment_explanations.csv.gz',dtype={'village_id':str,'district_id':str}).set_index('village_id').loc[ids]
    parameters=s.read(root/old.PREP/'candidate_preprocessing_parameters.json')['parameters']
    return {'ids':ids,'z':z,'matrices':{k:v.to_numpy() for k,v in matrices.items()},'registry':registry,'preprocessing':{key:parameters[registry[key]['parameter_id']] for key in keys},'km':km,'y_km':np.array(km['original_labels']),
      'raw':raw,'x':x,'n':n,'smooth':smooth,'frames':frames,'metadata':metadata}

def fit(root,eid,z,k,cov,seed=51001,n_init=20,reg=1e-6,matrix_key=gate.MATRIX_KEY,fit_ids=None,feature_order=None):
    global IN_GMM
    checkpoint=root/TEMP/'checkpoints'/f'{eid}.json';checkpoint.parent.mkdir(exist_ok=True)
    if checkpoint.is_file():return s.read(checkpoint)
    gate.authorize(root);ledgerpath=root/OUT/'gmm_execution_ledger.json';ledger=s.read(ledgerpath) if ledgerpath.is_file() else {'attempts':[]}
    attempts=ledger['attempts'];s.require(len(attempts)<200 and sum(r['requested_n_init'] for r in attempts)+n_init<=1800,'GMM execution budget exhausted')
    attempt={'experiment_id':eid,'requested_n_init':n_init,'status':'started','K':k,'covariance':cov,'seed':seed};attempts.append(attempt);save(root,ledgerpath.name,ledger)
    model=AuditedGMM(n_components=k,covariance_type=cov,**{**gate.CONFIG,'random_state':seed,'n_init':n_init,'reg_covar':reg})
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter('always')
        try:
            IN_GMM=True
            with threadpoolctl.threadpool_limits(limits=1):model.fit(z)
            prob=model.predict_proba(z);ll=model.score_samples(z)
            p={'experiment_id':eid,'status':'fitted','k':k,'covariance_type':cov,'configuration':model.get_params(),
             'feature_order':feature_order or F,'matrix_key':matrix_key,'matrix_fingerprint':s.prep.matrix_digest(fit_ids or [str(i) for i in range(len(z))],feature_order or F,z),
             'fit_ids':fit_ids,'mixing_weights':model.weights_,'means':model.means_,'covariances':model.covariances_,
             'precisions':model.precisions_,'precisions_cholesky':model.precisions_cholesky_,
             'converged':bool(model.converged_),'n_iter':model.n_iter_,'lower_bound':model.lower_bound_,
             'initialization_attempts':model.attempt_log,'total_log_likelihood':ll.sum(),'average_log_likelihood':ll.mean(),
             'q':parameters_number(k,cov),'aic':model.aic(z),'bic':model.bic(z)}
            cm=covariance_matrices(p);eig=np.linalg.eigvalsh(cm);hard=np.bincount(prob.argmax(1),minlength=k);mass=prob.sum(0)
            p['covariance_diagnostics']={'eigenvalues':eig,'minimum_eigenvalues':eig[:,0],'maximum_eigenvalues':eig[:,-1],
             'condition_numbers':eig[:,-1]/eig[:,0],'positive_definite':bool((eig>0).all()),'hard_counts':hard,'soft_mass':mass,
             'no_MAP_components':np.where(hard==0)[0],'small_weight_components':np.where(model.weights_<.02)[0],
             'small_hard_components':np.where(hard<10)[0],'small_soft_components':np.where(mass<10)[0],
             'near_singular_components':np.where((eig[:,0]<1e-5)|(eig[:,-1]/eig[:,0]>1e8))[0],
             'minimum_mean_distance':float(np.min(cdist(model.means_,model.means_)+np.eye(k)*1e99)) if k>1 else None}
            p['technical_valid']=bool(model.converged_ and np.isfinite(ll).all() and np.allclose(prob.sum(1),1) and (prob>=0).all() and (eig>0).all() and np.all(model.weights_>0) and np.isclose(model.weights_.sum(),1))
            recomputed,density=posterior(z,p);s.require(np.allclose(recomputed,prob,rtol=1e-8,atol=1e-10) and np.allclose(density,ll,rtol=1e-8,atol=1e-8),'Saved parameter likelihood/posterior')
            attempt.update(status='completed',actual_initializations=len(model.attempt_log),iterations=sum(t['iterations'] for t in model.attempt_log))
        except Exception as e:
            p={'experiment_id':eid,'status':'failed','k':k,'covariance_type':cov,'configuration':model.get_params(),'technical_valid':False,'error':repr(e),
             'initialization_attempts':getattr(model,'attempt_log',[])}
            attempt.update(status='failed',error=repr(e),actual_initializations=len(p['initialization_attempts']))
        finally:IN_GMM=False
    p['warnings']=[{'category':v.category.__name__,'message':str(v.message)} for v in seen];p=old.clean(p)
    if p['status']=='fitted':p['model_fingerprint']=s.digest(p)
    s.write(checkpoint,p);save(root,ledgerpath.name,ledger);return p

def align(ref,other,indices=None):
    ix=np.arange(len(ref)) if indices is None else indices;k=ref.shape[1];cost=np.abs(ref[ix,:,None]-other[ix,None,:]).mean(0)
    rows,cols=linear_sum_assignment(cost);mapping={int(r):int(c) for r,c in zip(rows,cols) if cost[r,c]<=.5 and np.isfinite(cost[r,c])}
    margins=[float(np.min(np.delete(cost[r],c))-cost[r,c]) for r,c in mapping.items()] if k>1 else []
    return {'cost_matrix':cost,'reference_to_other':mapping,'status':'complete' if len(mapping)==k else ('partial' if mapping else 'unmatched'),
      'ambiguous':bool(any(x<.01 for x in margins)),'cost_gap_to_row_alternative':margins,
      'hard_absent_reference_common':np.where(np.bincount(ref[ix].argmax(1),minlength=k)==0)[0],
      'hard_absent_other_common':np.where(np.bincount(other[ix].argmax(1),minlength=k)==0)[0],
      'hard_absent_reference':np.where(np.bincount(ref.argmax(1),minlength=k)==0)[0],
      'hard_absent_other':np.where(np.bincount(other.argmax(1),minlength=k)==0)[0],'soft_mass_reference_common':ref[ix].sum(0),'soft_mass_other_common':other[ix].sum(0)}

def compare(ref,p,common=None):
    ref=np.asarray(ref);p=np.asarray(p);idx=np.arange(len(ref)) if common is None else np.asarray(common)
    mapping=align(ref,p,idx);y=ref.argmax(1);yp=p.argmax(1)
    result={'alignment':mapping,'ari':adjusted_rand_score(y[idx],yp[idx]),'nmi':normalized_mutual_info_score(y[idx],yp[idx]),'common_n':len(idx)}
    if mapping['status']=='complete':
        aligned=p[:,[mapping['reference_to_other'][k] for k in range(ref.shape[1])]];yn=aligned.argmax(1)
        result.update(agreement=float(np.mean(y[idx]==yn[idx])),all456_agreement=float(np.mean(y==yn)),
         jaccard=[float(np.sum((y[idx]==k)&(yn[idx]==k))/np.sum((y[idx]==k)|(yn[idx]==k))) if np.any((y[idx]==k)|(yn[idx]==k)) else None for k in range(ref.shape[1])],
         tv_by_village=.5*np.abs(ref-aligned).sum(1),L1_by_village=np.abs(ref-aligned).sum(1),
         absolute_posterior_change=np.abs(ref-aligned),aligned_MAP_by_village=yn,
         max_posterior_change=aligned.max(1)-ref.max(1),entropy_change=uncertainty(aligned)['entropy']-uncertainty(ref)['entropy'],component_mass_change=aligned.sum(0)-ref.sum(0))
    else:result['posterior_difference_unavailable_reason']='Incomplete mapping; do not zero-fill or omit failed experiments.'
    return result

def profiles(data,p,z=None,raw=None,x=None,n=None,smooth=None):
    z=data['z'] if z is None else z;raw=data['raw'] if raw is None else raw;x=data['x'] if x is None else x;n=data['n'] if n is None else n;smooth=data['smooth'] if smooth is None else smooth
    prob,_=posterior(z,p);u=uncertainty(prob);city=np.nanmean(raw,0);result=[]
    preprocessing=data['preprocessing'][p['matrix_key']]
    for k in range(p['k']):
        weight=prob[:,k];selected=u['map']==k;mass=weight.sum();hard=raw[selected]
        safe=np.isfinite(raw)&(n>0);den=np.sum(weight[:,None]*safe,axis=0)
        soft=np.divide(np.nansum(weight[:,None]*np.where(safe,raw,np.nan),axis=0),den,out=np.full(8,np.nan),where=den>0)
        accident_den=np.sum(weight[:,None]*np.where(safe,n,0),axis=0)
        accident=np.divide(np.sum(weight[:,None]*np.where(safe,x,0),axis=0),accident_den,out=np.full(8,np.nan),where=accident_den>0)
        cov=covariance_matrices(p)[k];diff=z-np.average(z,axis=0,weights=weight)
        result.append({'component':k,'name':'Component '+str(k)+' (provisional; no forced K-means name)',
         'mixing_weight':p['mixing_weights'][k],'hard_count':int(selected.sum()),'soft_mass':mass,'effective_weight_size':mass**2/np.sum(weight**2),
         'hard_profile':{'raw_mean':np.mean(hard,0),'median':np.median(hard,0),'sd':np.std(hard,axis=0,ddof=1) if len(hard)>1 else np.full(8,np.nan),
          'q1':np.quantile(hard,.25,axis=0),'q3':np.quantile(hard,.75,axis=0),'p5':np.quantile(hard,.05,axis=0),'p95':np.quantile(hard,.95,axis=0),
          'numerator_sum':x[selected].sum(0),'denominator_sum':n[selected].sum(0),'accident_weighted':x[selected].sum(0)/n[selected].sum(0),
          'smooth_mean':smooth[selected].mean(0),'model_mean':z[selected].mean(0),'city_difference_pp':100*(hard.mean(0)-city)} if selected.any() else None,
         'soft_profile':{'raw_mean':soft,'accident_weighted':accident,'valid_posterior_weight_sum':den,'weighted_numerator':np.sum(weight[:,None]*np.where(safe,x,0),axis=0),
          'weighted_denominator':accident_den,'smooth_mean':np.average(smooth,axis=0,weights=weight),'model_mean':np.average(z,axis=0,weights=weight),'city_difference_pp':100*(soft-city)},
         'model_mean':p['means'][k],'inverse_preprocessed_proportion':np.array(p['means'][k])/preprocessing['root_weights']*preprocessing['scales']+preprocessing['centers'],
         'inverse_scale_semantics':'Raw proportion for M02; otherwise the source matrix smoothing/strict/specification contract, not raw observed proportions.',
         'model_covariance':cov,'MAP_sample_covariance':np.cov(z[selected].T) if selected.sum()>1 else None,
         'posterior_weighted_covariance':(diff*weight[:,None]).T@diff/mass,
         'naming_limitations':'Only DatasetA evidence; covariance scale/tails may differ without a distinct mean typology. Component IDs retained; no external urban labels.'})
    return old.clean(result)

def hard_metrics(z,labels,kmy,k):
    unique=np.unique(labels)
    if k==1:return {'ari':None,'nmi':None,'silhouette':None,'CH':None,'DB':None,'reason':'K1 is a single density, not multi-group classification'}
    result={'ari':adjusted_rand_score(kmy,labels),'nmi':normalized_mutual_info_score(kmy,labels),
      'contingency':pd.crosstab(pd.Series(kmy),pd.Series(labels)).reindex(index=range(3),columns=range(k),fill_value=0).to_numpy()}
    if 1<len(unique)<len(labels):
        sil=silhouette_samples(z,labels);result.update(silhouette=sil.mean(),negative_silhouette_share=float(np.mean(sil<0)),CH=calinski_harabasz_score(z,labels),DB=davies_bouldin_score(z,labels))
    return old.clean(result)

def execute(root):
    data=load(root);z=data['z'];ids=data['ids'];out=root/OUT
    plan=gate.protocol();samples=s.read(root/plan['subsampling']['source'])['routes']['A']
    s.require(len(samples)==50 and all(t['n']==365 and len(set(t['included_village_ids']))==365 and set(t['included_village_ids']).issubset(ids) for t in samples.values()),'Historical compatible50 subsamples')
    registry={'fixed_before_fitting':True,'protocol_sha256':s.sha(out/'gmm_analysis_protocol.json'),'baseline':[{'id':f'GMM-{cov}-K{k}','k':k,'covariance':cov,**gate.CONFIG} for cov in ['spherical','diag','tied','full'] for k in range(1,6)],
      'initialization_seed_registry':plan['initialization'],'subsample_seed_registry':plan['subsampling'],'subsamples':samples,
      'sensitivity_registry':plan['sensitivity'],'independent_verification_refits':plan['independent_refits'],'budget':plan['budget']}
    path=out/'gmm_experiment_registry.json'
    if path.is_file():s.require(s.read(path)==old.clean(registry),'Frozen experiment registry changed')
    else:save(root,path.name,registry)
    versions={'Python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'pandas':pd.__version__,'sklearn':sklearn.__version__,'threadpoolctl':threadpoolctl.__version__}
    save(root,'environment_versions.json',{'versions':versions,'thread_limit':1,'GaussianMixture_source_sha256':s.digest(inspect.getsource(GaussianMixture))})
    baseline={}
    for spec in registry['baseline']:
        mid=spec['id'];baseline[mid]=fit(root,mid,z,spec['k'],spec['covariance'],fit_ids=ids)
        print('baseline',mid,baseline[mid].get('bic'),baseline[mid]['technical_valid'],flush=True)
    valid=[p for p in baseline.values() if p['technical_valid']];k3=sorted([p for p in valid if p['k']==3],key=lambda p:(p['bic'],p['experiment_id']))
    selected=k3[:1];others=sorted([p for p in valid if p['k']>=2 and p not in selected],key=lambda p:(p['bic'],p['experiment_id']))
    if others:selected+=others[:1]
    decision={'rule':plan['selection'],'deep_candidates':[p['experiment_id'] for p in selected],'best_BIC_including_K1':min(valid,key=lambda p:p['bic'])['experiment_id'] if valid else None,
      'selection_before_stability':True,'no_B_C_values_used':True,'BIC_is_working_iid_density_diagnostic_not_natural_K':True}
    decisionpath=out/'gmm_candidate_screening.json'
    if decisionpath.is_file():s.require(s.read(decisionpath)==decision,'Frozen GMM candidate choice')
    else:save(root,decisionpath.name,decision)
    save(root,'gmm_model_parameters.json',{'models':baseline})
    save(root,'gmm_model_selection_metrics.json',{'models':{mid:{k:p.get(k) for k in ['k','covariance_type','q','total_log_likelihood','average_log_likelihood','aic','bic','converged','n_iter','lower_bound','technical_valid','warnings','covariance_diagnostics']} for mid,p in baseline.items()}})
    postrows=[];uncrows=[];comparison={};prof={}
    for mid,p in baseline.items():
        if not p['technical_valid']:continue
        prob,_=posterior(z,p);u=uncertainty(prob)
        for i,vid in enumerate(ids):
            uncrows.append({'model_id':mid,'village_id':vid,**{k:v[i] for k,v in u.items()},'eligible':True})
            postrows.extend({'model_id':mid,'village_id':vid,'original_component_id':k,'posterior':prob[i,k]} for k in range(p['k']))
        comparison[mid]=hard_metrics(z,u['map'],data['y_km'],p['k'])
        if p in selected:prof[mid]=profiles(data,p)
    pd.DataFrame(postrows).to_csv(out/'gmm_posterior_memberships.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    pd.DataFrame(uncrows).to_csv(out/'gmm_classification_uncertainty.csv',index=False)
    save(root,'gmm_cluster_profiles.json',{'feature_order':F,'models':prof})
    save(root,'kmeans_gmm_comparison.json',{'models':comparison,'same_matrix_key':gate.MATRIX_KEY,'approved_KMeans_unchanged':True})
    results={};members=[];allparams=dict(baseline)
    for reference in selected:
        mid=reference['experiment_id'];ref,_=posterior(z,reference);families={}
        for family,count,n_init in [('init',20,1),('sub',50,10)]:
            experiments=[]
            for j in range(count):
                eid=f'{mid}-{family}-{j+1:02d}';ix=np.arange(456) if family=='init' else np.array([ids.index(v) for v in list(samples.values())[j]['included_village_ids']])
                p=fit(root,eid,z[ix],reference['k'],reference['covariance_type'],seed=(52001 if family=='init' else 53001)+j,n_init=n_init,fit_ids=[ids[i] for i in ix])
                allparams[eid]=p;rec={'experiment_id':eid,'fit_indices':ix,'status':p['status'],'technical_valid':p['technical_valid'],'warnings':p['warnings']}
                if p['technical_valid']:
                    prob,ll=posterior(z,p);rec.update(compare(ref,prob,ix));rec['log_likelihood_all']=float(ll.sum());rec['bic_fit_sample']=p['bic'];rec['mixing_weights']=p['mixing_weights'];rec['covariance_diagnostics']=p['covariance_diagnostics']
                    omitted=np.setdiff1d(np.arange(456),ix);refll=posterior(z,reference)[1]
                    rec['out_of_subsample_density']={'n':len(omitted),'sub_mean_loglik':float(ll[omitted].mean()),'reference_mean_loglik':float(refll[omitted].mean()),'difference':float((ll-refll)[omitted].mean())} if len(omitted) else None
                    if family=='sub':
                        for i,vid in enumerate(ids):
                            members.append({'reference_model':mid,'experiment_id':eid,'village_id':vid,'included_in_fit':bool(i in set(ix)),
                              'original_MAP':int(prob[i].argmax()),'aligned_MAP':int(rec['aligned_MAP_by_village'][i]) if rec['alignment']['status']=='complete' else None,
                              **{f'posterior_component_{k}':prob[i,k] for k in range(reference['k'])}})
                experiments.append(old.clean(rec))
                if (j+1)%10==0:print(mid,family,j+1,'/',count,flush=True)
            families[family]={'planned_experiments':count,'valid_experiments':sum(r['technical_valid'] for r in experiments),
              'complete_alignment_experiments':sum(r.get('alignment',{}).get('status')=='complete' for r in experiments),'experiments':experiments}
            save(root,'gmm_stability_results.json',{'models':{**results,mid:families}});save(root,'gmm_all_fitted_parameters.json',{'models':allparams})
        results[mid]=families
    pd.DataFrame(members).to_csv(out/'gmm_subsample_memberships.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    sensitivity={}
    if k3:
        reference=k3[0];ref,_=posterior(z,reference)
        keymap={'M02':'A:S0:Pooled:M02:fit','M06':'A:S0:Pooled:M06:fit','M09':'A:S0:Pooled:M09:fit','S1_refit_spec':'A:S1:Pooled:M03:refit_spec'}
        for label in plan['sensitivity']:
            key=keymap.get(label,gate.MATRIX_KEY);zz=data['matrices'][key];reg=float(label.split('_')[1]) if label.startswith('reg_') else 1e-6
            eid=reference['experiment_id']+'-'+label;p=fit(root,eid,zz,reference['k'],reference['covariance_type'],reg=reg,matrix_key=key,fit_ids=ids,feature_order=data['registry'][key]['features']);allparams[eid]=p
            rec={'experiment_id':eid,'matrix_key':key,'feature_order':data['registry'][key]['features'],'technical_valid':p['technical_valid'],'reg_covar':reg,'no_cross_space_BIC_ranking':True,
              'profile_scale_note':'M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately.'}
            if p['technical_valid']:
                prob,_=posterior(zz,p);rec.update(compare(ref,prob));spec='S1' if label=='S1_refit_spec' else 'S0';source=data['frames'][spec]
                rr=source[F].to_numpy(float);xx=source[[f.removesuffix('_ratio')+'_numerator' for f in F]].to_numpy(float);nn=source[[f.removesuffix('_ratio')+'_denominator' for f in F]].to_numpy(float)
                if label=='M09':
                    strictcols=['strict_intersection_ratio','strict_intersection_numerator','strict_intersection_denominator']
                    strict=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=['village_id','specification']+strictcols,dtype={'village_id':str},na_values=['__MISSING__']);strict=strict[strict.specification.eq('S0')].set_index('village_id').loc[ids]
                    rr[:,4]=strict[strictcols[0]];xx[:,4]=strict[strictcols[1]];nn[:,4]=strict[strictcols[2]]
                prep=data['preprocessing'][key];native_proportion=zz/prep['root_weights']*prep['scales']+prep['centers']
                rec['profiles']=profiles(data,p,z=zz,raw=rr,x=xx,n=nn,smooth=native_proportion)
                rec['common_S0_raw_profiles']=profiles(data,p,z=zz,raw=data['raw'],x=data['x'],n=data['n'],smooth=data['smooth'])
            sensitivity[label]=old.clean(rec)
        zz=data['matrices']['A:S1:Pooled:M03:fixed_S0'];prob,_=posterior(zz,reference)
        sensitivity['S1_frozen_assignment']={'fitted':False,'matrix_key':'A:S1:Pooled:M03:fixed_S0',**compare(ref,prob),'posterior':prob,'entropy':uncertainty(prob)['entropy']}
    save(root,'gmm_method_sensitivity.json',{'reference':k3[0]['experiment_id'] if k3 else None,'experiments':sensitivity})
    save(root,'gmm_all_fitted_parameters.json',{'models':allparams})
    save(root,'gmm_model_registry.json',{'models':{mid:{'role':'deep_candidate' if p in selected else 'density_diagnostic','k':p['k'],'covariance':p['covariance_type'],'model_fingerprint':p.get('model_fingerprint'),'technical_valid':p['technical_valid']} for mid,p in baseline.items()},'final_adoption_approved':False})
    print('GMM research fits completed; independent refits remain; formal KMeans refits=0',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=parser.parse_args();execute(args.root)
