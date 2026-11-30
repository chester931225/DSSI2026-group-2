"""Actual case explanations, stability summaries and pending GMM recommendations."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.stats import spearmanr
import taipei_gmm_probabilistic_clustering_support as a

s,OUT=a.s,a.OUT

def stats(values):
    x=np.asarray(values,float);x=x[np.isfinite(x)]
    return {'n':len(x),'mean':float(x.mean()),'median':float(np.median(x)),'p5':float(np.quantile(x,.05)),'p25':float(np.quantile(x,.25)),'p75':float(np.quantile(x,.75)),'p95':float(np.quantile(x,.95)),'min':float(x.min()),'max':float(x.max())} if len(x) else {'n':0,'reason':'No valid experiments/observations'}

def build(root):
    d=a.load(root);out=root/OUT;read=lambda name:s.read(out/name)
    params=read('gmm_model_parameters.json')['models'];selection=read('gmm_candidate_screening.json');deep=selection['deep_candidates'];main=deep[0]
    p=params[main];prob,ll,parts=a.posterior(d['z'],p,details=True);u=a.uncertainty(prob);idx=np.arange(456)
    contingency=np.zeros((3,p['k']),int);np.add.at(contingency,(d['y_km'],u['map']),1);rr,cc=linear_sum_assignment(-contingency)
    mapping={int(r):int(c) for r,c in zip(rr,cc) if contingency[r,c]>0}
    alignment={'model':main,'KMeans_original_to_GMM_original':mapping,'contingency':contingency,'positive_overlap_counts':[int(contingency[r,c]) for r,c in mapping.items()],
      'status':'complete' if len(mapping)==3 else 'partial','unmatched_GMM_components':list(set(range(p['k']))-set(mapping.values())),
      'comparison_only':True,'original_labels_unchanged':True,'interpretation_limit':'Formal Hungarian correspondence is not proof of identical accident types.'}
    a.save(root,'gmm_component_alignment.json',alignment)
    uncertainty_summary={}
    for mid,model in params.items():
        if not model['technical_valid']:continue
        pp,_=a.posterior(d['z'],model);uu=a.uncertainty(pp)
        uncertainty_summary[mid]={'K':model['k'],'entropy':stats(uu['entropy']),'max_posterior':stats(uu['max_posterior']),'probability_margin':stats(uu['probability_margin']),
         'max_posterior_ge090':int((uu['max_posterior']>=.9).sum()),'max_posterior_ge075':int((uu['max_posterior']>=.75).sum()),'max_posterior_ge060':int((uu['max_posterior']>=.60).sum()),
         'max_posterior_lt060':int((uu['max_posterior']<.60).sum()),'entropy_bins':np.histogram(uu['entropy'][np.isfinite(uu['entropy'])],bins=[0,.25,.5,.75,1])[0],
         'K1_NA_reason':'Normalized entropy and multi-group comparison not applicable.' if model['k']==1 else None}
    a.save(root,'gmm_uncertainty_summary.json',uncertainty_summary)
    # Keep every historical case role and village; no result-driven deletion.
    previous=s.read(root/a.P51/'representative_village_cases.json')['cases'];roles=[{'village_id':c['village_id'],'role':'Unit5.1 '+c['case_type'],'reference_cluster':c['cluster']} for c in previous]
    for k in range(p['k']):
        pool=np.flatnonzero(u['map']==k);fallback=not len(pool)
        if fallback:pool=idx
        top=min(pool,key=lambda i:(-prob[i,k],d['ids'][i]));center=np.average(d['z'],axis=0,weights=prob[:,k]);distance=np.sum((d['z']-center)**2,axis=1)
        near=min(pool,key=lambda i:(distance[i],d['ids'][i]))
        for role,i in [('maximum_component_posterior',top),('nearest_posterior_weighted_center',near)]:roles.append({'village_id':d['ids'][i],'role':role,'GMM_component':k,'MAP_absent_fallback':fallback})
    for i in sorted(idx,key=lambda i:(-u['entropy'][i],d['ids'][i]))[:3]:roles.append({'village_id':d['ids'][i],'role':'top3_entropy'})
    records=[]
    for role in roles:
        i=d['ids'].index(role['village_id']);metadata=d['metadata'].iloc[i]
        records.append({**role,'district':metadata.district_name,'village':metadata.village_name,'raw_proportions':d['raw'][i],
          'KMeans_original_label':int(d['y_km'][i]),'KMeans_distance_to_all':np.sqrt([metadata[f'distance_squared_cluster_{k}'] for k in range(3)]),
          'KMeans_absolute_margin':metadata.absolute_margin,'KMeans_relative_margin':metadata.relative_margin,'KMeans_subsample_stability':metadata.assignment_stability,
          'minimum_denominator':float(d['n'][i].min()),'GMM_original_component':int(u['map'][i]),'posterior':prob[i],
          'max_posterior':u['max_posterior'][i],'probability_margin':u['probability_margin'][i],'normalized_entropy':u['entropy'][i],
          'score_decomposition':[{'component':k,'log_mixing_weight':q['log_weight'],'log_determinant':q['log_determinant'],
           'mahalanobis_squared':q['mahalanobis_squared'][i],'unnormalized_log_posterior_score':q['score'][i]} for k,q in enumerate(parts)],
          'K3_covariance_comparison':{mid:{'posterior':a.posterior(d['z'][i:i+1],model)[0][0],'component_ids_are_original':True} for mid,model in params.items() if model['k']==3 and model['technical_valid']},
          'no_feature_independence_claim':'Diagonal model constrains within-component covariance to zero; full/tied quadratic cross-terms cannot be called independent feature contributions.'})
    a.save(root,'gmm_representative_village_cases.json',{'main_model':main,'roles':len(roles),'distinct_villages':len({r['village_id'] for r in records}),'cases':records})
    sanyu=[r for r in records if r['village']=='三玉里'];s.require(len(sanyu)>0,'Original SanYu case retained')
    a.save(root,'san_yu_complete_case.json',{'source':str(a.P51/'representative_village_cases.json'),'case':sanyu[0],'GMM_ambiguity_not_assumed':True})
    uncertainty=pd.DataFrame({'village_id':d['ids'],'KMeans_original_label':d['y_km'],'GMM_original_MAP':u['map'],
      'KMeans_absolute_margin':d['metadata'].absolute_margin.to_numpy(),'KMeans_subsample_stability':d['metadata'].assignment_stability.to_numpy(),
      'max_posterior':u['max_posterior'],'entropy':u['entropy'],'probability_margin':u['probability_margin']})
    reverse={v:k for k,v in mapping.items()};uncertainty['GMM_aligned_to_KMeans']=pd.Series(u['map']).map(reverse).to_numpy()
    uncertainty['hard_assignment_disagrees']=uncertainty.GMM_aligned_to_KMeans.ne(uncertainty.KMeans_original_label)
    uncertainty['KMeans_low_margin']=d['metadata'].absolute_margin.le(np.quantile(d['metadata'].absolute_margin,.1)).to_numpy()
    uncertainty['GMM_high_entropy']=u['entropy']>=.75
    uncertainty.to_csv(out/'gmm_kmeans_village_comparison.csv',index=False)
    associations={'margin_vs_entropy_spearman':float(spearmanr(uncertainty.KMeans_absolute_margin,u['entropy']).statistic),
      'resample_stability_vs_maxposterior_spearman':float(spearmanr(uncertainty.KMeans_subsample_stability,u['max_posterior']).statistic),
      'low_KMeans_margin_by_GMM_entropy':pd.crosstab(uncertainty.KMeans_low_margin,uncertainty.GMM_high_entropy).to_dict(),
      'disagreeing_villages':uncertainty.loc[uncertainty.hard_assignment_disagrees,'village_id'].tolist(),
      'interpretation':'Both diagnostics depend on different model assumptions; no iid p-values or calibrated truth labels.'}
    a.save(root,'gmm_uncertainty_comparison.json',associations)
    stability=read('gmm_stability_results.json')['models'];summary={}
    for mid,families in stability.items():
        summary[mid]={}
        for family,record in families.items():
            ex=record['experiments'];valid=[q for q in ex if q['technical_valid']];mapped=[q for q in valid if q['alignment']['status']=='complete']
            tv=np.array([q['tv_by_village'] for q in mapped]);post=np.array([a.posterior(d['z'],s.read(root/a.TEMP/'checkpoints'/f"{q['experiment_id']}.json"))[0][:,[q['alignment']['reference_to_other'][str(k)] for k in range(params[mid]['k'])]] for q in mapped])
            ref=a.posterior(d['z'],params[mid])[0]
            agreement=np.array([q['aligned_MAP_by_village'] for q in mapped])==ref.argmax(1)
            summary[mid][family]={'planned':record['planned_experiments'],'technically_valid':len(valid),'complete_alignment':len(mapped),
              'ambiguous_mapping_count':sum(q['alignment']['ambiguous'] for q in valid),
              'ari':stats([q['ari'] for q in valid]),'nmi':stats([q['nmi'] for q in valid]),'tv':stats(tv.ravel()),
              'experiment_mean_TV':stats(tv.mean(1)),'village_mean_TV':tv.mean(0),'village_assignment_agreement':agreement.mean(0),
              'posterior_quantiles_by_village':{f'p{percentile}':np.quantile(post,percentile/100,axis=0) for percentile in [5,25,50,75,95]},
              'mean_absolute_posterior_change':np.abs(post-ref).mean(0),'cluster_Jaccard':{str(k):stats([q['jaccard'][k] for q in mapped if q['jaccard'][k] is not None]) for k in range(params[mid]['k'])},
              'all_experiment_denominator':record['planned_experiments'],'mapping_valid_denominator':len(mapped),
              'hard_absence_experiment_count':sum(bool(q['alignment']['hard_absent_other']) for q in valid),
              'out_of_sample_density_difference':stats([q['out_of_subsample_density']['difference'] for q in valid if q['out_of_subsample_density']])}
    a.save(root,'gmm_stability_summary.json',summary)
    geo=a.old.geography(root);s.require(geo.index.tolist()==d['ids'],'456 fixed geographic join')
    districts=[]
    for district,g in d['metadata'].groupby('district_id',sort=True):
        ix=np.array([d['ids'].index(v) for v in g.index]);districts.append({'district_id':district,'district_name':g.district_name.iloc[0],'village_n':len(ix),
          'component_MAP_counts':np.bincount(u['map'][ix],minlength=p['k']),'soft_mass':prob[ix].sum(0),'component_probability_min':prob[ix].min(0),
          'component_probability_max':prob[ix].max(0),'mean_entropy':u['entropy'][ix].mean(),'high_entropy_n':int((u['entropy'][ix]>=.75).sum()),
          'disagreement_n':int(uncertainty.hard_assignment_disagrees.iloc[ix].sum())})
    a.save(root,'gmm_geographic_diagnostics.json',{'village_n':456,'district_n':12,'CRS':3826,'fixed_area_km2':geo.area_km2.sum(),
      'districts':districts,'high_entropy_ids':uncertainty.loc[uncertainty.GMM_high_entropy,'village_id'].tolist(),
      'original_isolates':['6300300008','6301100034','6301100037'],'no_nominal_Moran':True,'no_new_GIS_or_geometry_repair':True,'posterior_not_traffic_risk':True})
    names={'GMM-diag-K3':{'0':'側撞較高、深夜較低成分','1':'週末及人車碰撞代理較高成分','2':'追撞較高、路口較低成分'}}
    prof=read('gmm_cluster_profiles.json')['models']
    proposals={mid:[{'component':q['component'],'proposed_name':names.get(mid,{}).get(str(q['component']),'Component '+str(q['component'])),
      'support_raw_soft':q['soft_profile']['raw_mean'],'hard_profile':q['hard_profile'],'model_variance':np.diag(q['model_covariance']),
      'approval':'provisional_pending_review','limitations':'MAP and soft means differ; variance/tail components may not be a distinct substantive type.'} for q in rows] for mid,rows in prof.items()}
    a.save(root,'gmm_component_naming_proposals.json',{'names':proposals,'source':'Actual GMM raw profiles; IDs independent of KMeans labels.'})
    sensitivity=read('gmm_method_sensitivity.json')['experiments']
    sensitivity_evidence={name:{'ari':q.get('ari'),'mean_TV':float(np.mean(q['tv_by_village'])) if 'tv_by_village' in q else None,
      'alignment_status':q.get('alignment',{}).get('status')} for name,q in sensitivity.items()}
    recommend={'recommended_option':'C','option_title':'Uncertainty Diagnostic Only; optional future complementary soft comparison requires further review',
      'recommended_GMM':main,'model_fingerprint':p['model_fingerprint'],'GMM_final_approval':False,'KMeans_primary_remains':True,
      'support':{'best_BIC_model':selection['best_BIC_including_K1'],'K3_BIC':p['bic'],'K1_diag_BIC':params['GMM-diag-K1']['bic'],
        'hard_counts':[q['hard_count'] for q in prof[main]],'mean_normalized_entropy':uncertainty_summary[main]['entropy']['mean'],'subsampling':summary[main]['sub']},
      'counter_evidence':{'KMeans_GMM_ARI':read('kmeans_gmm_comparison.json')['models'][main]['ari'],
        'GMM_silhouette':read('kmeans_gmm_comparison.json')['models'][main]['silhouette'],'initialization':summary[main]['init'],
        'method_sensitivity':sensitivity_evidence,'no_same_model_temporal_validation':True,'no_external_differentiation_tested':True},
      'alternatives':{'A':'Conditional future complementary soft external comparison if student explicitly accepts preprocessing sensitivity and approves a bounded descriptive comparison contract; retain KMeans primary.',
       'B':'Parallel-primary status not recommended on present evidence; lower BIC alone is insufficient.',
       'D':'Do not use GMM in external comparison; retain all exploratory evidence and original KMeans contract.'},
      'limits':['Working Gaussian densities of standardized ratios, not proven true mixture','Diagonal assumes zero within-component covariance','Different event denominators remain unmodeled measurement error',
       'Posterior conditional on one fitted model; not calibrated truth or uncertainty over model selection','Spatial dependence and full-data preprocessing remain','No GMM annual analysis','Method recommendations require explicit review'],
      'effect_on_Chapter5':'Recommend no default GMM soft external analysis at this stage. Preserve a reviewable optional MAP/soft contract; student must separately decide whether to adopt it and authorize5.2.'}
    a.save(root,'gmm_model_recommendation.json',recommend)
    candidate={'finding_id':'04','status':'pending_student_review','title':'機率式事故分類提供不同於硬分類距離的條件歸屬資訊，且對模型設定及擬合擾動敏感',
      'statement':'固定M03下Diagonal K3呈現程度不一的成分重疊；後驗資訊與K-means margin／重抽樣一致性並不等同。',
      'model':main,'fingerprint':p['model_fingerprint'],'numerical_evidence':{'uncertainty':uncertainty_summary[main],'KMeans_comparison':read('kmeans_gmm_comparison.json')['models'][main],
       'SanYu':sanyu[0],'method_sensitivity':sensitivity_evidence,'stability':{'initialization_ARI':summary[main]['init']['ari'],'subsample_ARI':summary[main]['sub']['ari'],'subsample_TV':summary[main]['sub']['experiment_mean_TV']}},
      'counter_evidence':['Some villages have very high posterior despite KMeans boundary proximity; not all accidents highly overlap','Lower GMM hard silhouette and nontrivial seed/subsample/method sensitivity',
       'Posterior depends on Gaussian/diagonal assumptions; no independent external or temporal validation'],'scope':'Only this fixed pooledM03 GMM; no natural types, causation, true probability calibration or individual risk.'}
    a.save(root,'research_finding_04_candidate.json',candidate)
    contract={'version':'1.0_after_GMM','status':'proposed_pending_student_method_and_GMM_review','source_unit51_contract':str(a.P51/'external_comparison_analysis_protocol.json'),
      'source_sha256':s.sha(root/a.P51/'external_comparison_analysis_protocol.json'),'original_KMeans_primary':True,
      'estimands':{'KMeans_hard':'mean of valid X among fixed KMeans group members','GMM_MAP':'mean of valid X among GMM MAP members',
       'GMM_soft':'sum_valid(gamma_ik X_i)/sum_valid(gamma_ik) conditional model-weighted observed-village mean; not unbiased latent-class mean without further assumptions/correction'},
      'weight_contract':{'missing':'Exclude missing X from numerator and weight denominator only; preserve full village skeleton, no zero-fill.',
       'weight_sum':'sum_valid gamma','weighted_median':'Smallest observed X with cumulative normalized gamma>=0.5; tie by village_id.',
       'weighted_variance':'sum_valid gamma*(X-weighted_mean)^2 / sum_valid gamma, descriptive population-weight variance; not an automatic independent-sample estimator.',
       'effective_size':'(sum gamma)^2/sum gamma^2 concentration diagnostic, not independent N',
       'effect_size':'Primary original-unit weighted mean difference; optional divide by sqrt((weighted_variance_g+weighted_variance_h)/2), NA if zero/inadequate. No iid SE implied.'},
      'inference_policy':'Shared villages contribute to multiple soft groups. Do not apply ordinary Welch/KW to replicated weighted classes; model estimation, shared observations and spatial dependence require new approved uncertainty design.',
      'core_B_variables':s.read(root/a.P51/'chapter5_variable_registry.json')['groups']['B_core'],
      'main_C_variables':s.read(root/a.P51/'chapter5_variable_registry.json')['groups']['C_primary'],
      'unit51_statistical_protocol_approved':False,'GMM_adoption_approved':False,'unit52_authorized':False,'B_C_numeric_analysis':False,
      'roadmap':[{'unit':u,'authorized':u=='5.1A'} for u in ['5.1','5.1A','5.2','5.3','5.4','5.5','5.6']],
      'TrackB':'Independent Chapter6 continuous association, unexecuted; not used for retuning hard or soft models.'}
    a.save(root,'chapter5_soft_comparison_contract.json',contract)
    a.save(root,'unit52_handoff_after_gmm.json',{'previous_handoff':str(a.P51/'unit52_handoff.json'),'previous_sha256':s.sha(root/a.P51/'unit52_handoff.json'),
      'original_KMeans_registry':str(a.P47/'final_cluster_model_registry.json'),'GMM_candidate':main,'fingerprint':p['model_fingerprint'],
      'recommendation':'OptionC uncertainty diagnostic only; OptionA requires additional explicit review and adoption','soft_contract':str(OUT/'chapter5_soft_comparison_contract.json'),
      'required_before_execution':['Student GMM role decision','Unit5.1 detailed method/soft inference review','Explicit Unit5.2 authorization'],
      'GMM_final_model_approved':False,'Finding04_approved':False,'statistical_methods_approved':False,'unit52_execution_authorized':False,'TrackB_authorized':False,
      'temporal_GMM_evaluated':False,'Full_ModeB':'unverified; original ZIP fixed hash and licensing dependencies retained'})
    print('main',main,'SanYu',sanyu[0]['posterior'],'entropy',sanyu[0]['normalized_entropy'],'named model IDs unchanged',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=p.parse_args();build(args.root)
