"""Independent scipy-density and arithmetic checks; two prespecified refits only on request."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.stats import multivariate_normal
from scipy.special import logsumexp,xlogy
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score
import taipei_gmm_probabilistic_clustering_support as a

def independent_posterior(z,p):
    k=p['k'];dim=z.shape[1];cov=np.array(p['covariances']);typ=p['covariance_type'];matrices=[]
    for j in range(k):
        matrix=cov[j] if typ=='full' else cov if typ=='tied' else np.diag(cov[j]) if typ=='diag' else np.eye(dim)*cov[j]
        matrices.append(matrix)
    logits=np.column_stack([np.log(p['mixing_weights'][j])+multivariate_normal.logpdf(z,mean=p['means'][j],cov=matrices[j]) for j in range(k)])
    density=logsumexp(logits,axis=1)
    return np.exp(logits-density[:,None]),density,np.array(matrices)

def synthetic():
    result=[]
    def check(name,test):a.s.require(bool(test),'Synthetic '+name);result.append({'case':name,'passed':True,'research_evidence':False})
    base={'k':1,'covariance_type':'full','covariances':[[[1.]]],'means':[[0.]],'mixing_weights':[1.]}
    p,_,_=independent_posterior(np.array([[0.],[1.]]),base);check('K1',np.allclose(p,1) and np.isnan(a.uncertainty(p)['entropy']).all())
    two={'k':2,'covariance_type':'spherical','covariances':[1.,1.],'means':[[-10.],[10.]],'mixing_weights':[.5,.5]}
    p,_,_=independent_posterior(np.array([[-10.],[10.]]),two);check('complete_separation',np.all(p.max(1)>.999))
    overlap={**two,'means':[[0.],[.1]]};p,_,_=independent_posterior(np.array([[.05]]),overlap);check('high_overlap',np.allclose(p,.5))
    equal=np.full((2,3),1/3);check('uniform_entropy',np.allclose(a.uncertainty(equal)['entropy'],1))
    absent=np.tile([.7,.3],(4,1));check('no_MAP_member',not np.any(absent.argmax(1)==1) and absent[:,1].sum()>0)
    ref=np.array([[.9,.1],[.2,.8]]);alignment=a.align(ref,ref[:,::-1]);check('component_label_permutation',alignment['reference_to_other']=={0:1,1:0})
    check('partial_alignment',a.align(np.eye(3),np.array([[1.,0],[1.,0],[1.,0]]))['status']=='partial')
    eigen=np.linalg.eigvalsh(np.diag([1e-12,1.]));check('near_singular_covariance',eigen[0]>0 and eigen[-1]/eigen[0]>1e8)
    logits=np.array([[1000.,999.],[-1000.,-1001.]]);prob=np.exp(logits-logsumexp(logits,axis=1)[:,None]);check('logsumexp_normalization',np.allclose(prob.sum(1),1))
    check('entropy_boundaries',np.allclose(a.uncertainty(np.array([[1.,0.],[.5,.5]]))['entropy'],[0,1]))
    check('soft_mass',np.allclose(ref.sum(0),[1.1,.9]) and np.isclose(ref.sum(),2))
    values=np.array([1.,np.nan,3.]);weights=np.array([.2,.7,.1]);valid=np.isfinite(values)
    check('weighted_missingness',np.isclose(np.sum(values[valid]*weights[valid])/weights[valid].sum(),5/3))
    check('posterior_TV',np.isclose(.5*np.abs(np.array([.9,.1])-[.1,.9]).sum(),.8))
    check('same_entropy_different_probabilities',np.isclose(a.uncertainty(np.array([[.9,.1],[.1,.9]]))['entropy'][0],a.uncertainty(np.array([[.9,.1],[.1,.9]]))['entropy'][1]) and not np.allclose([.9,.1],[.1,.9]))
    return result

def refits(root,data):
    baseline=a.s.read(root/a.OUT/'gmm_model_parameters.json')['models'];records=[]
    for spec in a.gate.protocol()['independent_refits']:
        mid=f"GMM-{spec['covariance']}-K{spec['K']}";p=baseline[mid]
        repeat=a.fit(root,'VERIFY-'+mid,data['z'],spec['K'],spec['covariance'],seed=spec['seed'],fit_ids=data['ids'])
        a.s.require(repeat['technical_valid'],'Independent representative refit valid')
        pp,_,_=independent_posterior(data['z'],p);rr,_,_=independent_posterior(data['z'],repeat)
        cost=np.mean(np.abs(pp[:,:,None]-rr[:,None,:]),axis=0);rows,cols=linear_sum_assignment(cost);rr=rr[:,cols]
        gap=abs(p['total_log_likelihood']-repeat['total_log_likelihood']);maxdiff=np.abs(pp-rr).max()
        a.s.require(gap<=1e-6 and maxdiff<=1e-6,'Fixed-seed representative refit posterior/likelihood')
        records.append({'reference':mid,'reference_fingerprint':p['model_fingerprint'],'refit_fingerprint':repeat['model_fingerprint'],
          'comparison_mapping':cols,'loglik_absolute_difference':gap,'max_posterior_absolute_difference':maxdiff,'tolerance':1e-6,'passed':True})
    a.save(root,'gmm_independent_refit_verification.json',{'prespecified':True,'records':records})

def verify(root):
    d=a.load(root);out=root/a.OUT;read=lambda n:a.s.read(out/n)
    params=read('gmm_model_parameters.json')['models'];allparams=read('gmm_all_fitted_parameters.json')['models'];metrics=read('gmm_model_selection_metrics.json')['models']
    for p in allparams.values():
        if p['status']=='fitted':a.s.require(a.s.digest({key:value for key,value in p.items() if key!='model_fingerprint'})==p['model_fingerprint'],'Saved model canonical fingerprint')
    posterior_csv=pd.read_csv(out/'gmm_posterior_memberships.csv.gz',dtype={'village_id':str});unc=pd.read_csv(out/'gmm_classification_uncertainty.csv',dtype={'village_id':str})
    prof=read('gmm_cluster_profiles.json')['models'];maxdiff=0.;checked=[];posteriors={}
    for mid,p in params.items():
        if not p['technical_valid']:continue
        prob,ll,cov=independent_posterior(d['z'],p);posteriors[mid]=prob;k=p['k'];n=len(prob);dim=8
        q=(k-1)+k*dim+({'spherical':k,'diag':k*dim,'tied':dim*(dim+1)//2,'full':k*dim*(dim+1)//2}[p['covariance_type']])
        a.s.require(q==p['q'] and np.isclose(ll.sum(),p['total_log_likelihood'],atol=1e-7,rtol=1e-10),'Independent parameters/LL '+mid)
        a.s.require(np.allclose([2*q-2*ll.sum(),q*np.log(n)-2*ll.sum()],[p['aic'],p['bic']],atol=1e-7,rtol=1e-10),'AIC/BIC '+mid)
        a.s.require(np.all(np.linalg.eigvalsh(cov)>0) and np.allclose(np.array(p['mixing_weights']).sum(),1),'Covariance/weights')
        precision=np.array(p['precisions'])
        for j in range(k):
            pp=precision[j] if p['covariance_type']=='full' else precision if p['covariance_type']=='tied' else np.diag(precision[j]) if p['covariance_type']=='diag' else np.eye(dim)*precision[j]
            a.s.require(np.allclose(pp,np.linalg.inv(cov[j]),rtol=1e-8,atol=1e-8),'Saved precision representation')
        saved=posterior_csv[posterior_csv.model_id.eq(mid)].pivot(index='village_id',columns='original_component_id',values='posterior').loc[d['ids']].to_numpy()
        error=np.max(np.abs(saved-prob));maxdiff=max(maxdiff,error);a.s.require(error<1e-8 and np.allclose(prob.sum(1),1),'Independent posterior '+mid)
        rows=unc[unc.model_id.eq(mid)].set_index('village_id').loc[d['ids']];labels=prob.argmax(1)
        a.s.require(np.array_equal(rows['map'],labels) and np.allclose(rows.max_posterior,prob.max(1)),'MAP/maxposterior')
        if k==1:a.s.require(rows.entropy.isna().all() and metrics[mid].get('k')==1,'K1 entropy NA')
        else:
            entropy=-np.sum(xlogy(prob,prob),axis=1)/np.log(k);ordered=np.sort(prob,axis=1)
            a.s.require(np.allclose(rows.entropy,entropy) and np.allclose(rows.probability_margin,ordered[:,-1]-ordered[:,-2]),'Entropy/probability margin')
        if mid in prof:
            for component in prof[mid]:
                j=component['component'];w=prob[:,j];selected=labels==j
                a.s.require(component['hard_count']==int(selected.sum()) and np.isclose(component['soft_mass'],w.sum()),'Hard/soft mass')
                a.s.require(np.isclose(component['effective_weight_size'],w.sum()**2/np.sum(w*w)),'Effective concentration size')
                raw=(w[:,None]*d['raw']).sum(0)/w.sum();acc=(w[:,None]*d['x']).sum(0)/(w[:,None]*d['n']).sum(0)
                a.s.require(np.allclose(component['soft_profile']['raw_mean'],raw) and np.allclose(component['soft_profile']['accident_weighted'],acc),'Soft raw/accident profiles')
                if selected.any():
                    hard=component['hard_profile'];a.s.require(np.allclose(hard['raw_mean'],d['raw'][selected].mean(0)) and np.allclose(hard['numerator_sum'],d['x'][selected].sum(0)) and np.allclose(hard['denominator_sum'],d['n'][selected].sum(0)),'Hard raw numerator/denominator profile')
                    for field,quantile in [('q1',.25),('q3',.75),('median',.5),('p5',.05),('p95',.95)]:a.s.require(np.allclose(hard[field],np.quantile(d['raw'][selected],quantile,axis=0)),'Hard profile distribution')
                    a.s.require(np.allclose(hard['accident_weighted'],d['x'][selected].sum(0)/d['n'][selected].sum(0)) and np.allclose(hard['smooth_mean'],d['smooth'][selected].mean(0)),'Hard weighted/smoothed profile')
                    a.s.require(np.allclose(component['soft_profile']['smooth_mean'],(w[:,None]*d['smooth']).sum(0)/w.sum()),'Soft smoothed profile')
                else:a.s.require(component['hard_profile'] is None,'Absent MAP profile NA')
        checked.append(mid)
    a.s.require(np.isclose(params['GMM-tied-K1']['total_log_likelihood'],params['GMM-full-K1']['total_log_likelihood'],atol=1e-8),'K1 tied/full equivalence')
    comp=read('kmeans_gmm_comparison.json')['models']
    for mid,prob in posteriors.items():
        p=params[mid]
        if p['k']>1:
            a.s.require(np.isclose(comp[mid]['ari'],adjusted_rand_score(d['y_km'],prob.argmax(1))) and np.isclose(comp[mid]['nmi'],normalized_mutual_info_score(d['y_km'],prob.argmax(1))),'Independent ARI/NMI')
    stability=read('gmm_stability_results.json')['models'];valid_counts={};alignment_count=0
    for mid,families in stability.items():
        ref=posteriors[mid]
        valid_counts[mid]={}
        for family,fam in families.items():
            valid=0;complete=0
            for ex in fam['experiments']:
                if not ex['technical_valid']:continue
                valid+=1;p=allparams[ex['experiment_id']];prob,ll,_=independent_posterior(d['z'],p);ix=np.array(ex['fit_indices']);cost=np.abs(ref[ix,:,None]-prob[ix,None,:]).mean(0)
                a.s.require(np.allclose(ex['alignment']['cost_matrix'],cost),'Independent soft alignment cost')
                a.s.require(np.isclose(ex['ari'],adjusted_rand_score(ref[ix].argmax(1),prob[ix].argmax(1))),'Subsample ARI')
                if ex['alignment']['status']=='complete':
                    complete+=1;mapping=ex['alignment']['reference_to_other'];aligned=prob[:,[mapping[str(k)] for k in range(ref.shape[1])]]
                    tv=.5*np.abs(ref-aligned).sum(1);a.s.require(np.allclose(ex['tv_by_village'],tv,atol=1e-8),'Independent posterior TV')
                    a.s.require(np.isclose(ex['agreement'],np.mean(ref[ix].argmax(1)==aligned[ix].argmax(1))),'Aligned MAP agreement')
                    for k,value in enumerate(ex['jaccard']):
                        yy=ref[ix].argmax(1)==k;zz=aligned[ix].argmax(1)==k;expected=(yy&zz).sum()/(yy|zz).sum() if (yy|zz).any() else None
                        a.s.require((value is None and expected is None) or np.isclose(value,expected),'Subsample component Jaccard')
                alignment_count+=1
            a.s.require(fam['valid_experiments']==valid and fam['complete_alignment_experiments']==complete,'Effective experiment denominator')
            valid_counts[mid][family]={'planned':fam['planned_experiments'],'valid':valid,'aligned':complete}
    cases=read('gmm_representative_village_cases.json')['cases'];main=read('gmm_candidate_screening.json')['deep_candidates'][0];prob=posteriors[main]
    oldcases=a.s.read(root/a.P51/'representative_village_cases.json')['cases'];a.s.require({c['village_id'] for c in oldcases}.issubset({c['village_id'] for c in cases}),'Retain every old case')
    for case in cases:
        i=d['ids'].index(case['village_id']);a.s.require(np.allclose(case['posterior'],prob[i]),'Case posterior')
        if case['role']=='maximum_component_posterior':
            k=case['GMM_component'];pool=np.flatnonzero(prob.argmax(1)==k);best=min(pool,key=lambda j:(-prob[j,k],d['ids'][j]));a.s.require(i==best,'Representative highest posterior')
        elif case['role']=='nearest_posterior_weighted_center':
            k=case['GMM_component'];pool=np.flatnonzero(prob.argmax(1)==k);center=np.average(d['z'],axis=0,weights=prob[:,k]);dist=np.sum((d['z']-center)**2,axis=1)
            best=min(pool,key=lambda j:(dist[j],d['ids'][j]));a.s.require(i==best,'Representative posterior center')
        for row in case['score_decomposition']:
            j=row['component'];a.s.require(np.isclose(row['unnormalized_log_posterior_score'],np.log(params[main]['mixing_weights'][j])-.5*(row['log_determinant']+row['mahalanobis_squared']+8*np.log(2*np.pi))),'Gaussian score decomposition')
    sens=read('gmm_method_sensitivity.json')['experiments']
    for name,experiment in sens.items():
        if name=='S1_frozen_assignment':continue
        if not experiment['technical_valid']:continue
        p=allparams[experiment['experiment_id']];zz=d['matrices'][p['matrix_key']];prob,_,_=independent_posterior(zz,p)
        a.s.require(np.allclose(prob.sum(1),1),'Sensitivity posterior normalized')
        source=d['frames']['S1' if name=='S1_refit_spec' else 'S0'];raw=source[a.F].to_numpy(float);xx=source[[f.removesuffix('_ratio')+'_numerator' for f in a.F]].to_numpy(float);nn=source[[f.removesuffix('_ratio')+'_denominator' for f in a.F]].to_numpy(float)
        if name=='M09':
            strictcols=['strict_intersection_ratio','strict_intersection_numerator','strict_intersection_denominator']
            strict=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=['village_id','specification']+strictcols,dtype={'village_id':str},na_values=['__MISSING__']);strict=strict[strict.specification.eq('S0')].set_index('village_id').loc[d['ids']]
            raw[:,4]=strict[strictcols[0]];xx[:,4]=strict[strictcols[1]];nn[:,4]=strict[strictcols[2]]
        for q in experiment['profiles']:
            w=prob[:,q['component']];a.s.require(np.isclose(q['soft_mass'],w.sum()) and np.allclose(q['soft_profile']['raw_mean'],(w[:,None]*raw).sum(0)/w.sum()),'Sensitivity soft mass/raw profile')
            a.s.require(np.allclose(q['soft_profile']['accident_weighted'],(w[:,None]*xx).sum(0)/(w[:,None]*nn).sum(0)),'Sensitivity valid-denominator profile')
    geo=a.old.geography(root);a.s.require(geo.index.tolist()==d['ids'] and geo.district_id.nunique()==12 and geo.crs.to_epsg()==3826,'Fixed GIS join')
    snapshot=read('workspace_preflight.json')
    for rel,fp in snapshot['protected_files'].items():a.s.require(a.s.sha(root/rel)==fp,'Protected prior '+rel)
    ledger=read('gmm_execution_ledger.json')['attempts'];fits=len(ledger);em=sum(t['actual_initializations'] for t in ledger)
    a.s.require(fits<=200 and em<=1800 and all(t['status']!='started' for t in ledger),'Actual budget/state')
    refitpath=out/'gmm_independent_refit_verification.json';a.s.require(refitpath.is_file(),'Prespecified independent refits required')
    return {'status':'passed','baseline_models_verified':checked,'maximum_posterior_absolute_error':maxdiff,'stability_models_checked':alignment_count,
      'valid_experiment_denominators':valid_counts,'manual_cases':synthetic(),'negative_tests':a.gate.negative(root),
      'fixed_source_count':len(a.gate.FIXED),'protected_existing_files':len(snapshot['protected_files']),
      'geography':{'village_n':456,'district_n':12,'EPSG':3826},'GMM_fit_calls':fits,'EM_initialization_attempts':em,
      'internal_KMeans_initializations':em,'formal_KMeans_refit_calls':0,'GMM_temporal_analysis':False,'B_C_group_analysis':False,
      'GMM_final_approval':False,'unit52_authorized':False,'Full_ModeB':False,'refits':read(refitpath.name)}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);parser.add_argument('--refit',action='store_true');args=parser.parse_args()
    if args.refit:refits(args.root,a.load(args.root))
    result=verify(args.root);a.save(args.root,'unit51a_reproducibility.json',result);print(result,flush=True)
