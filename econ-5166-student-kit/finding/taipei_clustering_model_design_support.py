"""Chapter 4.1 K=1 analytic and K=2 fitted baselines on approved matrices."""

from importlib.metadata import version
from pathlib import Path
import platform
import warnings

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
from threadpoolctl import threadpool_info, threadpool_limits

import validate_taipei_clustering_execution as gate

s=gate.synthesis
OUT=gate.OUT
ATOL,RTOL=1e-10,1e-10
SPECIAL=['6300300037','6301100044','6301100048']
PLAN=[(r,'S0',p,f'M{i:02}') for r,p in [('B','2024'),('A','Pooled')] for i in range(1,5)]


def distribution(x):
    x=np.asarray(x,float)
    return {k:float(v) for k,v in zip(('min','p25','median','p75','p95','max','mean','sd'),
            [*np.quantile(x,[0,.25,.5,.75,.95,1]),x.mean(),x.std(ddof=1) if len(x)>1 else 0.])}


def model_settings(route,approved):
    return {k:v for k,v in approved['model_implementation'].items() if k!='sample_weight'}|{
        'n_clusters':approved['execution']['fitted_K'],'random_state':approved['route_seeds'][route]}


def quality_inputs(root,loaded,columns):
    # CSV order is pinned by Unit 3.5, first five cohorts end with 2024.
    src=s.prep.ESTIMATES
    table=pd.read_csv(root/src,nrows=5*s.prep.COHORT_ROWS,usecols=['specification','period','village_id','feature','method','estimate','wilson_width'],
                      dtype={k:'string' for k in ('specification','period','village_id','feature','method')},keep_default_na=False,na_values=['__MISSING__'])
    s.require('2025' not in set(table.period),'2025 prohibited in fitting side inputs')
    by_period={}
    for period in ('2024','Pooled'):
        frame=loaded['frames']['S0',period]
        contracts=loaded['contracts'].loc[columns]
        subset=table[(table.period==period)&(table.specification=='S0')&table.feature.isin(columns)]
        def wide(method,value): return subset[subset.method==method].pivot(index='village_id',columns='feature',values=value).loc[frame.index,columns].to_numpy(float)
        raw=frame[columns].to_numpy(float); candidates={m:wide(m,'estimate') for m in ('raw','compatible')}
        n=frame[contracts.denominator.tolist()].to_numpy(int); x=frame[contracts.numerator.tolist()].to_numpy(int)
        wilson=wide('raw','wilson_width')
        s.require(np.all(n>0) and np.isfinite(wilson).all() and np.allclose(raw,candidates['raw'],atol=ATOL,rtol=0) and
                  np.allclose(raw,x/n,atol=ATOL,rtol=0),'Quality/source proportions contract')
        by_period[period]=dict(raw=raw,x=x,n=n,wilson=wilson,candidates=candidates,ids=frame.index.to_numpy(),
            village=frame.standard_village_name.to_numpy(),district=frame.district_name.to_numpy(),accidents=frame.observed_accident_count.to_numpy(int))
    return by_period


def null(x,ids):
    center=x.mean(axis=0); squares=np.sum((x-center)**2,axis=1); total=squares.sum(); variance_tss=x.var(axis=0,ddof=0).sum()*len(x)
    s.require(np.isclose(total,variance_tss,atol=ATOL,rtol=RTOL),'Independent K=1 variance identity')
    return dict(n=len(x),p=x.shape[1],center=center.tolist(),tss=float(total),tss_from_variance=float(variance_tss),
                mean_squared_distance=float(squares.mean()),mean_distance=float(np.mean(np.sqrt(squares))),
                village_ids=ids.tolist(),squared_distances=squares.tolist(),distances=np.sqrt(squares).tolist())


def assignment(X,centers,labels):
    sq=np.sum((X[:,None,:]-centers[None,:,:])**2,axis=2)
    assigned=sq[np.arange(len(labels)),labels]; ordered=np.sort(sq,axis=1); nearest=ordered[:,0]; second=ordered[:,1]
    tie=np.isclose(nearest,second,atol=ATOL,rtol=RTOL)
    verified=np.isclose(assigned,nearest,atol=ATOL,rtol=RTOL)
    return {'sq':sq,'assigned_sq':assigned,'nearest_sq':nearest,'second_sq':second,'gap_sq':second-nearest,'tie':tie,'verified':verified,
            'nearest':np.sqrt(nearest),'second':np.sqrt(second),'gap':np.sqrt(second)-np.sqrt(nearest)}


def inverse(z,params):
    return z/np.asarray(params['root_weights'])*np.asarray(params['scales'])+np.asarray(params['centers'])


def inspect_fit(X,labels,centers,model_inertia,center0):
    size=np.bincount(labels,minlength=len(centers)); present=np.flatnonzero(size)
    computed=assignment(X,centers,labels)
    by_group=np.full_like(centers,np.nan)
    for c in present:
        by_group[c]=X[labels==c].mean(0)
    shift=centers-by_group; maxdelta=np.max(np.abs(shift),axis=1); normdelta=np.linalg.norm(shift,axis=1)
    inertia=float(computed['assigned_sq'].sum())
    tss=float(center0['tss']); wss=float(np.sum((X-by_group[labels])**2)); bss=float(np.sum(size[present]*np.sum((by_group[present]-center0['center'])**2,axis=1)))
    assert len(centers)==2
    overlap=bool(np.allclose(centers[0],centers[1],rtol=RTOL,atol=ATOL))
    verified=bool(computed['verified'].all()); inertia_ok=bool(np.isclose(inertia,model_inertia,rtol=RTOL,atol=ATOL)); partition_ok=bool(np.isclose(tss,wss+bss,rtol=RTOL,atol=ATOL))
    center_ok=[bool(size[i] and np.allclose(c,by_group[i],atol=ATOL,rtol=RTOL)) for i,c in enumerate(centers)]
    return dict(assign=computed,size=size,centers_from_members=by_group,center_max_abs=maxdelta,center_norm=normdelta,
                center_match=center_ok,assigned_to_nearest=verified,duplicate_center=overlap,effective_k=len(present),
                tss=tss,wss=wss,bss=bss,reported_inertia=float(model_inertia),independent_inertia=inertia,
                inertia_abs_diff=abs(inertia-model_inertia),inertia_relative_diff=abs(inertia-model_inertia)/max(abs(model_inertia),np.finfo(float).tiny),
                inertia_ok=inertia_ok,partition_ok=partition_ok,inertia_minus_wss=model_inertia-wss,
                relative_inertia_drop=1-model_inertia/tss if tss else None,partition_share=bss/tss if tss else None)


def fit(x,params):
    with threadpool_limits(limits=1),warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        backend=[{k:p[k] for k in ('user_api','internal_api','num_threads','prefix','version') if k in p} for p in threadpool_info()]
        km=KMeans(**params).fit(x,sample_weight=None)
    return km,[dict(category=w.category.__name__,message=str(w.message)) for w in caught],backend


def synthetic_examples():
    # Expected answers below are hand calculations, not Taipei estimates.
    ids=np.array(['a','b','c','d']); x=np.array([[0.],[2.],[8.],[10.]])
    m=inspect_fit(x,np.array([0,0,1,1]),np.array([[1.],[9.]]),4.,null(x,ids))
    s.require(m['wss']==4 and m['bss']==64 and m['tss']==68 and all(m['center_match']) and m['assigned_to_nearest'],'Separated hand example')
    base=null(np.array([[0.,2.],[2.,4.]]),ids[:2]); s.require(base['center']==[1.,3.] and base['tss']==4,'Analytic K=1 hand example')
    tied=assignment(np.array([[1.]]),np.array([[0.],[2.]]),np.array([1])); s.require(tied['tie'][0] and tied['verified'][0] and tied['gap'][0]==0,'Ties preserve model label')
    z=inverse(np.array([[4.,1.]]),{'root_weights':[2.,.5],'scales':[.1,.2],'centers':[.2,.3]})
    s.require(np.allclose(z,[[.4,.7]]) and np.sum(np.array([4.,1.])**2)==17,'Scale and root-weight inverse')
    repeat=np.zeros((4,1)); fitted,alerts,_=fit(repeat,{k:v for k,v in gate.BASE_PARAMS.items() if k!='sample_weight'}|{'n_clusters':2,'random_state':11})
    d=inspect_fit(repeat,fitted.labels_,fitted.cluster_centers_,fitted.inertia_,null(repeat,ids))
    s.require(d['effective_k']==1 and d['duplicate_center'] and d['tss']==0 and d['independent_inertia']==0,'Duplicate point degeneracy')
    return [dict(case='separated',expected={'centers':[1,9],'TSS':68,'WSS':4,'BSS':64},passed=True),
            dict(case='null_centroid',expected={'center':[1,3],'TSS':4},passed=True),dict(case='tie',expected={'label':1,'gap':0,'tie':True},passed=True),
            dict(case='different_scales',expected={'inverse':[.4,.7],'weighted_sq_distance':17},passed=True),
            dict(case='duplicates',expected={'effective_K':1,'duplicate_centers':True,'inertia':0},alerts=alerts,passed=True)]


def profile_groups(candidate,features,quality,labels,fit_centers,member_centers,check,params):
    n=quality['n']; mn=n.min(axis=1); wx=quality['wilson']; raw=quality['raw']; x=quality['x']
    p=quality['candidates'][candidate]; compatible=quality['candidates']['compatible']; back=inverse(fit_centers,params)
    bounds=bool(np.all((back>=-ATOL)&(back<=1+ATOL)))
    groups=[]
    for lab,k in enumerate(check['size']):
        if not k:
            groups.append(dict(label=lab,n=0,status='empty')); continue
        a=labels==lab; total=n[a].sum(axis=0)
        expected=p[a].mean(axis=0); b=back[lab]; err=b-expected
        member_back=inverse(member_centers[lab],params)
        s.require(np.allclose(member_back,expected,atol=ATOL,rtol=RTOL),'Member center inverse mismatch')
        item=dict(label=lab,n=int(k),share=float(a.mean()),raw_minimum_denominator=distribution(mn[a]),
            n_1_to_4=int(((mn[a]>=1)&(mn[a]<=4)).sum()),n_lt5=int((mn[a]<5).sum()),share_lt5=float((mn[a]<5).mean()),
            n_lt10=int((mn[a]<10).sum()),share_lt10=float((mn[a]<10).mean()),observed_accidents=distribution(quality['accidents'][a]),
            wilson_all_feature_widths=distribution(wx[a].ravel()),wilson_max_width_by_village=distribution(wx[a].max(axis=1)),
            nearest_centroid_distance=distribution(check['assign']['nearest'][a]),euclidean_margin=distribution(check['assign']['gap'][a]),
            proxy_center_raw_or_smoothed=expected.tolist(),center_back_transformed=b.tolist(),
            center_vs_candidate_mean_max_abs=float(abs(err).max()),center_vs_candidate_mean_l2=float(np.linalg.norm(err)),
            feature_rows=[dict(feature=f,raw_village_mean=float(raw[a,j].mean()),raw_village_median=float(np.median(raw[a,j])),
                raw_numerator_sum=int(x[a,j].sum()),valid_denominator_sum=int(total[j]),raw_denominator_weighted=float(x[a,j].sum()/total[j]),
                original_scale_model_candidate_mean=float(expected[j]),compatible_candidate_mean=float(compatible[a,j].mean()),
                wilson_width=distribution(wx[a,j]),model_space_center=float(fit_centers[lab,j]),
                proportion_scale_center=float(back[lab,j]),member_model_space_center=float(member_centers[lab,j])) for j,f in enumerate(features)])
        groups.append(item)
    return groups,back,bounds


def pair_comparison(a,b,labels_l,labels_r,ids,profiles,asgn):
    table=np.array([[( (labels_l==i)&(labels_r==j) ).sum() for j in (0,1)] for i in (0,1)])
    mapping={0:0,1:1} if int(np.trace(table))>=int(table[0,1]+table[1,0]) else {0:1,1:0}
    matched=np.array([mapping[int(k)] for k in labels_r])
    delta=labels_l!=matched
    profile=[]
    for j in (0,1):
        paired=[i for i,r in mapping.items() if r==j][0]
        left,right=profiles[a][j],profiles[b][paired]
        if not left['n'] or not right['n']:
            continue
        profile.append(dict(before_label=j,after_original_label=paired,
            feature_delta=[{'feature':x['feature'],'raw_village_mean_delta_after_minus_before':y['raw_village_mean']-x['raw_village_mean'],
                           'original_scale_model_center_delta_after_minus_before':y['proportion_scale_center']-x['proportion_scale_center']}
                           for x,y in zip(left['feature_rows'],right['feature_rows'])]))
    return dict(before=a,after=b,n_common=len(ids),raw_label_contingency=table.tolist(),
                map_after_to_before={str(k):v for k,v in mapping.items()},matched_after_labels=matched.tolist(),village_ids=ids.tolist(),
                raw_before_labels=labels_l.tolist(),raw_after_labels=labels_r.tolist(),
                alignment_purpose='descriptive overlap on the same route; tie favors unchanged numeric labels; original labels retained',
                matched_agreement=float((~delta).mean()),changed_ids=ids[delta].tolist(),
                ari=float(adjusted_rand_score(labels_l,labels_r)),nmi=float(normalized_mutual_info_score(labels_l,labels_r,average_method='arithmetic')),
                aligned_profile_changes=profile,
                low_cases=[dict(village_id=i,before_label=int(labels_l[j]),after_original_label=int(labels_r[j]),after_matched_label=int(matched[j]),
                                changed=bool(delta[j]),minimum_valid_denominator=int(asgn[a].iloc[j].minimum_valid_denominator),
                                before_margin=float(asgn[a].iloc[j].margin),after_margin=float(asgn[b].iloc[j].margin)) for j,i in enumerate(ids) if i in SPECIAL or asgn[a].iloc[j].minimum_valid_denominator<5])


def run(root):
    root=Path(root).resolve(); gate.fixed37(root); loaded=s.load(root)
    audit,all_matrices=s.audit_matrices(root,loaded)
    access=gate.execute_gate(root,'4.1',loaded,audit); denied=gate.failure_cases(root)
    s.require(access['technical_ready'] and access['protocol_approved'] and access['chapter4_execution_authorized'] and
              access['authorized_unit']=='4.1','Fitting gate is closed')
    _,approved=gate.approval_check(root); features=loaded['catalog']['feature_sets']['A1']
    # Model functions only receive the eight approved matrices. Other periods were checked by the readiness gate.
    matrices={':'.join([r,sp,p,m,'fit']):all_matrices[':'.join([r,sp,p,m,'fit'])] for r,sp,p,m in PLAN}; del all_matrices
    quality=quality_inputs(root,loaded,features); parameters=loaded['parameters']['parameters']
    registry={}; centers={}; diagnostics={}; assignments={}; profiles={}; fitted_labels={}; inputs={}
    runtime={'python':platform.python_version(),**{p:version(p) for p in ('numpy','scipy','pandas','scikit-learn','threadpoolctl')},'fit_thread_limit':1}
    for route,sp,period,cand in PLAN:
        key=':'.join([route,sp,period,cand,'fit']); row=audit['matrix_manifest'][key]; table=matrices[key]
        q=quality[period]; ids=q['ids']; X=np.ascontiguousarray(table.to_numpy(dtype='float64'))
        s.require(list(table.columns)==features and np.array_equal(table.index,ids) and X.shape==(456,8) and np.isfinite(X).all(),'Fit shape/order')
        p=parameters[row['parameter_id']]; chosen='raw' if cand in ('M01','M02') else 'compatible'
        s.require(p['fit_route']==route and p['fit_period']==period and list(p['fit_ids'])==list(ids) and
                  p['candidate']['method']==chosen and s.digest({k:v for k,v in p.items() if k!='parameter_id'})==row['parameter_id'], 'Frozen preprocessing join')
        s.require(np.allclose(inverse(X,p),q['candidates'][chosen],atol=ATOL,rtol=RTOL),'Frozen matrix and original candidate inverse')
        base=null(X,ids)
        if cand!='M01':
            s.require(np.isclose(base['tss'],456*8,atol=ATOL,rtol=RTOL),'Complete standardized total variance')
        settings=model_settings(route,approved); fitted,alerts,backend=fit(X,settings)
        mid=f'{route}-{cand}-K2'; c=fitted.cluster_centers_; y=fitted.labels_; fitted_labels[mid]=y
        chk=inspect_fit(X,y,c,fitted.inertia_,base); actual=chk['assign']; n=q['n']; mn=n.min(axis=1)
        s.require(chk['inertia_ok'] and chk['partition_ok'] and chk['assigned_to_nearest'],'Baseline numerical verification failed')
        s.require(np.all((fitted.predict(X)==y)|actual['tie']),'Predict vs fitted labels')
        groups,back,bounds=profile_groups(chosen,features,q,y,c,chk['centers_from_members'],chk,p)
        s.require(bounds,'Back-transformation out of proportion bounds')
        status='degenerate' if chk['effective_k']<2 or chk['duplicate_center'] else 'centroid_review' if not all(chk['center_match']) else 'iteration_review' if fitted.n_iter_>=settings['max_iter'] else 'verified'
        registry[mid]=dict(model_id=mid,route=route,specification=sp,period=period,candidate_id=cand,k=2,
            matrix_key=key,matrix_sha256=row['sha256'],parameter_id=row['parameter_id'],parameters=settings|{'sample_weight':None},
            fitting_village_ids=ids.tolist(),center_ref=f'baseline_cluster_centers.json#{mid}',status=status,
            assignment_ref={'file':'baseline_cluster_assignments.csv','model_id':mid,'label_field':'assigned_label'},
            effective_k=chk['effective_k'],inertia=float(fitted.inertia_),n_iter=int(fitted.n_iter_),warning_records=alerts,
            approval={'id':access['approval_id'],'path':gate.APPROVAL.as_posix(),'sha256':s.sha(root/gate.APPROVAL)},
            software=runtime,threadpool=backend,feature_order=features,
            interpretation='K=2 baseline; n_init=50 selects a tested objective, not a formal stability evaluation')
        centers[mid]=dict(feature_order=features,original_label_order=[0,1],space_model=c.tolist(),
            scale_proportion=back.tolist(),member_mean_model_space=chk['centers_from_members'].tolist(),
            proportion_type=chosen,center_max_abs=chk['center_max_abs'].tolist(),center_l2=chk['center_norm'].tolist(),center_match=chk['center_match'],
            inverse_max_abs_to_candidate_mean=[g.get('center_vs_candidate_mean_max_abs') for g in groups],inverse_range_valid=bounds,atol=ATOL,rtol=RTOL)
        labels_frame=pd.DataFrame(dict(model_id=mid,route=route,period=period,specification=sp,candidate_id=cand,village_id=ids,village=q['village'],
            eligible=np.ones(len(ids),bool),assigned_label=y,nearest_centroid_distance=actual['nearest'],second_nearest_centroid_distance=actual['second'],
            margin=actual['gap'],assigned_centroid_sq_distance=actual['assigned_sq'],nearest_centroid_sq_distance=actual['nearest_sq'],
            second_centroid_sq_distance=actual['second_sq'],sq_margin=actual['gap_sq'],distance_center_0_sq=actual['sq'][:,0],distance_center_1_sq=actual['sq'][:,1],
            tie=actual['tie'],assignment_verified=actual['verified'],minimum_valid_denominator=mn,denominator_1_4=(mn>=1)&(mn<=4),
            denominator_lt5=mn<5,denominator_lt10=mn<10,observed_accident_count=q['accidents'],wilson_max_width=q['wilson'].max(axis=1),
            null_center_distance=base['distances'],null_center_sq_distance=base['squared_distances']))
        assignments[mid]=labels_frame; profiles[mid]=groups
        size=chk.pop('size'); chk.pop('assign'); chk.pop('centers_from_members')
        chk['center_max_abs']=chk['center_max_abs'].tolist(); chk['center_norm']=chk['center_norm'].tolist()
        diagnostics[mid]=dict(null=base,**chk,cluster_sizes=size.tolist(),cluster_shares=(size/len(ids)).tolist(),
            smallest_cluster=int(size.min()),largest_cluster=int(size.max()),large_small_ratio=float(size.max()/size.min()) if size.min() else None,
            singleton=bool((size==1).any()),empty=bool((size==0).any()),warning_records=alerts,n_iter=int(fitted.n_iter_),
            max_iter_reached=bool(fitted.n_iter_>=settings['max_iter']),status=status,ties=int(actual['tie'].sum()),
            assign_verified_count=int(actual['verified'].sum()),profile=groups,
            special_villages=labels_frame[labels_frame.village_id.isin(SPECIAL)].to_dict('records'))
        inputs[key]={'matrix_sha256':row['sha256'],'parameter_id':row['parameter_id'],'shape':[456,8],'feature_order':features,
                     'fit_period':period,'fit_route':route,'eligibility':'S0 / T0 all valid; 456 identifiers','eligibility_reference':(s.SOURCE/'candidate_sample_eligibility.csv').as_posix()}
    comparisons=[]
    for r in ('A','B'):
        for left,right,purpose in [('M01','M02','尺度'),('M02','M03','比例估計'),('M03','M04','特徵與區塊等權')]:
            a,b=(f'{r}-{m}-K2' for m in (left,right)); joint=assignments[a].village_id.to_numpy()
            s.require(np.array_equal(joint,assignments[b].village_id),'Common village set and order')
            row=pair_comparison(a,b,fitted_labels[a],fitted_labels[b],joint,profiles,assignments)
            row.update(route=r,purpose=purpose,sizes_before=diagnostics[a]['cluster_sizes'],sizes_after=diagnostics[b]['cluster_sizes'],
                       shares_before=diagnostics[a]['cluster_shares'],shares_after=diagnostics[b]['cluster_shares'],
                       relative_drop_before=diagnostics[a]['relative_inertia_drop'],relative_drop_after=diagnostics[b]['relative_inertia_drop'])
            comparisons.append(row)
    source_hashes=loaded['info']['chapter2']['five_output_hashes']|loaded['info']['handoff']|gate.FIXED37|loaded['info']['geography']
    return dict(registry=registry,centers=centers,diagnostics=diagnostics,assignments=pd.concat(assignments.values(),ignore_index=True),
                inputs=inputs,gate=access,negative=denied,comparisons=comparisons,software=runtime,features=features,
                source_hashes=source_hashes,synthetic=synthetic_examples())


def save(root,ret):
    out=Path(root)/OUT
    payloads={'baseline_model_registry.json':{'models':ret['registry'],'fit_order':'Route B then Route A','software':ret['software']},
              'baseline_cluster_centers.json':ret['centers'],
              'baseline_clustering_diagnostics.json':{k:v for k,v in ret.items() if k in ('diagnostics','inputs','comparisons','synthetic','source_hashes')},
              'execution_readiness.json':{'gate':ret['gate'],'negative_tests':ret['negative']}}
    for name,data in payloads.items(): s.write(out/name,data)
    ret['assignments'].to_csv(out/'baseline_cluster_assignments.csv',float_format='%.17g',lineterminator='\n',index=False)
