"""Candidate probability estimators for Unit 3.5, entirely on frozen handoffs."""

from pathlib import Path
import gzip
import hashlib
import io
import json

import numpy as np
import pandas as pd
from scipy.optimize import minimize, minimize_scalar
from scipy.special import betaln, digamma, expit, gammaln, logit, xlogy, xlog1py
from scipy.stats import beta as beta_dist, norm, rankdata

import taipei_spatial_heterogeneity_support as spatial

audit = spatial.audit
OUT = Path('finding/assets/taipei_low_count_proportion_estimation')
HANDOFF34 = {
    'finding/taipei_spatial_heterogeneity_analysis.ipynb':'18cee91349a2a956f235368030f04266be1d106139b9d14d385cb9cd04c3bdda',
    'finding/taipei_spatial_heterogeneity_support.py':'1158f77290f3306043a5fdac017ee4e16746462779789b537f3d95f830383141',
    'finding/taipei_spatial_heterogeneity_plots.py':'d00358caadbce2b62cee5baf36e8329f15d48e48131e928a6bb394615a96c312',
    str(spatial.ASSETS/'spatial_tables.json').replace('\\','/'):'1823bddf9ef96e38cd98bd5461434750a6b63622ccbbaa5cd87de1fa602a8825',
    str(spatial.ASSETS/'spatial_weights.json').replace('\\','/'):'67423c50a985ab476ae11331f46ffe21a7c468ee7788c0d6c55fef9dacbbf927',
}
FEATURE_BLOCKS = {
    'time':['morning_peak_ratio','evening_peak_ratio','late_night_ratio'],
    'collision':['rear_end_ratio','side_collision_ratio','pedestrian_collision_ratio'],
    'intersection':[spatial.STRICT,spatial.BROAD],
}
BLOCK_STRENGTH = {feature:m for block,m in [('time',10),('collision',20),('intersection',10)] for feature in FEATURE_BLOCKS[block]}
STRENGTHS=(5,10,20,50,100)
METHODS=('raw','laplace','jeffreys',*(f'city{m}' for m in STRENGTHS),'eb','compatible')
SPATIAL_METHODS=('raw','city10','city20','city50','eb','compatible')
GROUPS=('1–4','5–9','10–19','20–29','30–49','50–99','100+')
BOUNDS=np.array([1,5,10,20,30,50,100])
WIDTHS=(.1,.2,.3,.5)
REPEATS=30
SIM_REPEATS=40
VALIDATION_SEEDS={'A':35031,'B':35032}
SIMULATION_SEEDS={'A':35731,'B':35732}
EPS=1e-12
FIT_BOUNDS=((-18.,18.),(np.log(.05),np.log(100000.)))
MAIN={'A':('S0','Pooled'),'B':('S0','2024')}
COHORTS=[('S0','Pooled'),('S1','Pooled'),('S2','Pooled'),('S3','Pooled'),('S0','2024'),('S0','2025')]
Z=norm.ppf(.975)


def load(root):
    root=Path(root)
    for path,expected in HANDOFF34.items():
        audit.require(audit.sha(root/path)==expected,f'Unit 3.4 hash mismatch: {path}')
    versions,registry,geo,groups,prior31=spatial.load(root)
    previous=json.loads((root/spatial.ASSETS/'spatial_tables.json').read_text('utf8'))['tables']
    weights=json.loads((root/spatial.ASSETS/'spatial_weights.json').read_text('utf8'))
    ids=geo.index.to_numpy()
    audit.require(list(ids)==weights['village_id_order'],'Fixed weights order')
    pos={vid:i for i,vid in enumerate(ids)}
    graphs={k:spatial.adjacency([[pos[a],pos[b]] for a,b in edges],len(ids)) for k,edges in weights['undirected_edges'].items()}
    for name,g in graphs.items():
        audit.require(g.nnz==weights['diagnostics'][name]['directed_links'] and (g!=g.T).nnz==0 and not g.diagonal().any(),name)
    versions['handoff'] |= HANDOFF34
    contracts=audit.ratio_contracts(registry).set_index('feature')
    return versions,registry,geo,groups,contracts,prior31['eligibility'],previous,graphs


def ratio(x,n):
    return np.divide(x,n,out=np.full(np.shape(x),np.nan,dtype=float),where=n>0)


def wilson(x,n):
    p=ratio(x,n)
    inverse=ratio(np.ones_like(n),n)
    half=Z*np.sqrt(p*(1-p)*inverse+Z**2*inverse**2/4)/(1+Z**2*inverse)
    center=(p+Z**2*inverse/2)/(1+Z**2*inverse)
    return np.maximum(center-half,0), np.minimum(center+half,1)


def counts(groups,contracts):
    checked={}
    for key in COHORTS:
        frame=groups[key]
        obs=frame[spatial.COUNT].to_numpy(dtype=int)
        checked[key]={}
        for f,c in contracts.iterrows():
            xs,ns,ms,fs=(spatial.array(frame[c[k]]) for k in ('numerator','denominator','missing_count','false_count'))
            audit.require(np.all(np.isfinite(xs)&np.isfinite(ns)&(xs>=0)&(xs<=ns)&(xs==np.floor(xs))&(ns==np.floor(ns))),f'{key} {f} integer counts')
            x,n=xs.astype(int),ns.astype(int)
            p=ratio(x,n)
            audit.require(np.array_equal(n+ms,obs) and np.array_equal(x+fs,n),f'{key} {f} count identities')
            audit.require(np.allclose(p,spatial.array(frame[f]),equal_nan=True,rtol=0,atol=1e-12),f'{key} {f} ratios')
            lo,hi=wilson(x,n); ok=n>0
            audit.require(np.all((lo[ok]>=0)&(hi[ok]<=1)&(lo[ok]<=p[ok]+EPS)&(hi[ok]>=p[ok]-EPS)), 'Wilson interval')
            checked[key][f]={'x':x,'n':n,'raw':p,'wilson_lo':lo,'wilson_hi':hi,'width':hi-lo,
                             'plugin_se':np.sqrt(ratio(p*(1-p),n)),'bucket':np.searchsorted(BOUNDS,n,side='right')-1}
    return checked


def log_likelihood(x,n,alpha,beta,terms=None):
    choose=gammaln(n+1)-gammaln(x+1)-gammaln(n-x+1) if terms is None else terms
    return float(np.sum(choose+betaln(x+alpha,n-x+beta)-betaln(alpha,beta)))


def fit_eb(x,n,detail=False):
    valid=n>0
    x,n=x[valid],n[valid]
    p0=float(x.sum()/n.sum()) if len(n) else None
    record={'p0':p0,'village_mean':float(np.mean(x/n)) if len(n) else None,'fit_villages':len(n),'fit_accidents':int(n.sum()),
            'optimizer':'L-BFGS-B analytic gradient','bounds_logit_mu_log_kappa':FIT_BOUNDS,'starts':[]}
    if len(n)<3 or not 0<p0<1:
        return record|{'status':'insufficient_or_degenerate','alpha':None,'beta':None,'mu':None,'kappa':None}
    y=n-x; choose=gammaln(n+1)-gammaln(x+1)-gammaln(y+1)

    def objective(v):
        mu,k=expit(v[0]),np.exp(v[1]); a,b=mu*k,(1-mu)*k
        common=digamma(k)-digamma(n+k)
        g_a=np.sum(digamma(x+a)-digamma(a)+common)
        g_b=np.sum(digamma(y+b)-digamma(b)+common)
        return -log_likelihood(x,n,a,b,choose),-np.array([(g_a-g_b)*k*mu*(1-mu),g_a*a+g_b*b])

    initials=[(p0,5.),(p0,50.),(record['village_mean'],250.),(p0,2500.)]
    converged=[]
    for m,k in initials:
        start=[logit(np.clip(m,1e-7,1-1e-7)),np.log(k)]
        fit=minimize(objective,start,jac=True,bounds=FIT_BOUNDS,method='L-BFGS-B',options={'ftol':1e-12,'gtol':1e-6,'maxiter':400})
        success=bool(fit.success and np.isfinite(fit.fun))
        if success:
            converged.append(fit)
        record['starts'].append({'initial_mu':m,'initial_kappa':k,'converged':success,'message':str(fit.message),
                                 'iterations':int(fit.nit),'ll':-float(fit.fun),'final_mu':float(expit(fit.x[0])),
                                 'final_kappa':float(np.exp(fit.x[1]))})
    if not converged:
        return record|{'status':'nonconverged','alpha':None,'beta':None,'mu':None,'kappa':None}
    best=min(converged,key=lambda f:f.fun)
    mu,k=float(expit(best.x[0])),float(np.exp(best.x[1])); a,b=mu*k,(1-mu)*k
    at_bound=any(min(abs(v-q) for q in limits)<.02 for v,limits in zip(best.x,FIT_BOUNDS))
    spread=max(f.fun for f in converged)-best.fun
    # Profile kappa at half/double strength using re-optimized prior mean.
    profile=[]
    for scale in (.5,2.):
        klog=float(np.clip(np.log(k*scale),*FIT_BOUNDS[1]))
        result=minimize_scalar(lambda lm:objective([lm,klog])[0],bounds=FIT_BOUNDS[0],method='bounded')
        profile.append(max(0.,float(result.fun-best.fun)))
    weak=at_bound or min(profile)<.25 or spread>.1 or k<.1 or k>50000
    status='weak_identification' if weak else 'ok'
    variance=n*mu*(1-mu)*(n+k)/(1+k)
    record.update(status=status,alpha=a,beta=b,mu=mu,kappa=k,ll=-float(best.fun),at_bound=at_bound,
                  convergence_ll_spread=float(spread),profile_ll_drop_half_double=profile,
                  grad_norm=float(np.linalg.norm(best.jac)),residual_dispersion=float(np.mean((x-n*mu)**2/variance)),
                  fit_data_sha256=hashlib.sha256(np.column_stack([x,n]).astype('<i8').tobytes()).hexdigest())
    if not detail:
        record.pop('starts')
    return record


def parameters(f,x,n,detail=False):
    eb=fit_eb(x,n,detail)
    center=eb['p0']
    records={'raw':{'alpha':0.,'beta':0.,'status':'ok'},'laplace':{'alpha':1.,'beta':1.,'status':'ok'},
             'jeffreys':{'alpha':.5,'beta':.5,'status':'ok'},'eb':eb}
    for method,m in [(f'city{k}',k) for k in STRENGTHS]+[('compatible',BLOCK_STRENGTH.get(f,5))]:
        records[method]={'alpha':m*center if center is not None else None,
                         'beta':m*(1-center) if center is not None else None,'status':'ok' if center is not None else 'unavailable'}
    return records


def estimate(x,n,prior,interval=False):
    a,b=prior['alpha'],prior['beta']
    ok=(n>0) & (prior['status']=='ok')
    result=np.full(len(n),np.nan)
    weight=np.full(len(n),np.nan)
    sd,lo,hi=(np.full(len(n),np.nan) for _ in range(3))
    if np.any(ok):
        total=n[ok]+a+b
        aa=x[ok]+a; bb=n[ok]-x[ok]+b
        result[ok]=aa/total
        weight[ok]=(a+b)/total
        if interval and a>0 and b>0:
            sd[ok]=np.sqrt((aa/total)*(bb/total)/(total+1))
            lo[ok]=beta_dist.ppf(.025,aa,bb); hi[ok]=beta_dist.ppf(.975,aa,bb)
    return dict(q=result,prior_weight=weight,posterior_sd=sd,posterior_lo=lo,posterior_hi=hi)


def summarize(a):
    a=np.asarray(a,float); a=a[np.isfinite(a)]
    if not len(a):
        return {'n':0,**dict.fromkeys(('min','p25','median','p75','p95','max','mean','sd','iqr','zero','one'))}
    p0,p25,p50,p75,p95,pmax=np.quantile(a,[0,.25,.5,.75,.95,1])
    return dict(n=len(a),min=p0,p25=p25,median=p50,p75=p75,p95=p95,max=pmax,mean=a.mean(),
                sd=a.std(ddof=1) if len(a)>1 else None,iqr=p75-p25,zero=int((a==0).sum()),one=int((a==1).sum()))


def order_stats(a,b,ids):
    good=np.isfinite(a)&np.isfinite(b)
    a,b,ids=a[good],b[good],ids[good]
    if len(a)<2:
        return dict(n=len(a),pearson=None,spearman=None,shift=summarize([]),top_overlap=None,bottom_overlap=None)
    ra,rb=rankdata(a,method='average'),rankdata(b,method='average')
    k=int(np.ceil(.1*len(a)))
    def share(sign):
        aa=np.lexsort((ids,sign*a))[:k]; bb=np.lexsort((ids,sign*b))[:k]
        return len(set(aa)&set(bb))/k
    return dict(n=len(a),pearson=float(np.corrcoef(a,b)[0,1]) if a.std() and b.std() else None,
                spearman=float(np.corrcoef(ra,rb)[0,1]) if ra.std() and rb.std() else None,
                shift=summarize(abs(ra-rb)),top_overlap=share(-1),bottom_overlap=share(1))


def logical_block(values):
    tests={}
    for name,features in FEATURE_BLOCKS.items():
        a=np.column_stack([values[f] for f in features]); valid=np.isfinite(a).all(axis=1)
        excess=a[:,0]-a[:,1] if name=='intersection' else a.sum(axis=1)-1
        tests[name]=(valid,excess,features)
    return tests


def build_candidates(data,groups,geography):
    ids=geography.index.to_numpy()
    prior_by_source={}
    for key in COHORTS[:-1]:
        prior_by_source[key]={f:parameters(f,r['x'],r['n'],detail=True) for f,r in data[key].items()}
    outputs,logic,distribution,precision,ranks=[],[],[],[],[]
    all_estimates={}
    for key in COHORTS:
        spec,period=key
        route='A' if period=='Pooled' else 'B'
        source=key if period!='2025' else ('S0','2024')
        base=data[key]
        prior=prior_by_source[source]
        estimates={f:{m:estimate(r['x'],r['n'],prior[f][m],interval=True) for m in METHODS} for f,r in base.items()}
        all_estimates[key]=estimates
        flags={(f,m):np.full(len(ids),'outside_shared_blocks',dtype=object) for f in base for m in METHODS}
        for name,features in FEATURE_BLOCKS.items():
            denominator=np.column_stack([base[f]['n'] for f in features]); numerator=np.column_stack([base[f]['x'] for f in features])
            audit.require(np.all(denominator==denominator[:,[0]]),f'Shared block denominator discrepancy {key} {name}')
            audit.require(np.all(numerator[:,0]<=numerator[:,1]) if name=='intersection' else np.all(numerator.sum(axis=1)<=denominator[:,0]),f'Observed logical count bounds {key}')
        for method in METHODS:
            values={f:estimates[f][method]['q'] for f in base}
            for name,(valid,excess,features) in logical_block(values).items():
                bad=valid&(excess>EPS)
                for f in features:
                    flags[f,method][valid]='applicable_no_violation'
                    flags[f,method][bad]='violation'
                    flags[f,method][~valid]='block_unavailable'
                logic.append(dict(route=route,spec=spec,period=period,method=method,block=name,checked=int(valid.sum()),
                                  violation_count=int(bad.sum()),violations=[{'id':i,'excess':d} for i,d in zip(ids[bad],excess[bad])]))
                if method in ('raw','compatible'):
                    audit.require(not bad.any(),f'Logic contract {key} {method} {name}')
        for f,r in base.items():
            ok=r['n']>0
            for bucket in range(-1,len(GROUPS)):
                select=r['bucket']==bucket
                width=r['width'][select]
                precision.append(dict(route=route,spec=spec,period=period,feature=f,group=GROUPS[bucket] if bucket>=0 else '0',
                                      villages=int(select.sum()),wilson=summarize(width),extreme=int(np.isin(r['raw'][select],[0.,1.]).sum()),
                                      width_exceeds={str(w):int((width>w).sum()) for w in WIDTHS}))
            for m in METHODS:
                p=prior[f][m]; est=estimates[f][m]; q=est['q']; d=q-r['raw']
                audit.require(np.isnan(q[~ok]).all() and np.all((q[np.isfinite(q)]>=0)&(q[np.isfinite(q)]<=1)),'Estimation domain')
                interval_width=r['width'] if m=='raw' else est['posterior_hi']-est['posterior_lo']
                distribution.append(dict(route=route,spec=spec,period=period,feature=f,method=m,raw=summarize(r['raw']),estimated=summarize(q),
                                         abs_adjustment=summarize(abs(d)),posterior_or_wilson_width=summarize(interval_width),prior_weight=summarize(est['prior_weight']),
                                         up=int((d>EPS).sum()),down=int((d<-EPS).sum()),unchanged=int((abs(d)<=EPS).sum()),
                                         group_adjustment={g:summarize(abs(d[r['bucket']==i])) for i,g in enumerate(GROUPS)}))
                ranks.append(dict(route=route,spec=spec,period=period,feature=f,method=m,**order_stats(r['raw'],q,ids)))
                status=np.where(~ok,'zero_denominator',np.where(np.isfinite(q),'ok',p['status']))
                outputs.append(pd.DataFrame(dict(route=route,specification=spec,period=period,village_id=ids,feature=f,method=m,
                    numerator=r['x'],valid_denominator=r['n'],raw_proportion=r['raw'],estimate=q,prior_id=f'{route}/{source[0]}/{source[1]}/{f}/{m}',
                    alpha=p['alpha'],beta=p['beta'],prior_weight=est['prior_weight'],own_data_weight=1-est['prior_weight'],plugin_se=r['plugin_se'],
                    wilson_lo=r['wilson_lo'],wilson_hi=r['wilson_hi'],wilson_width=r['width'],raw_is_extreme=np.isin(r['raw'],[0.,1.]),
                    raw_minus_estimate=r['raw']-q,posterior_sd=est['posterior_sd'],posterior_lo=est['posterior_lo'],posterior_hi=est['posterior_hi'],
                    posterior_width=est['posterior_hi']-est['posterior_lo'],eligible=np.isfinite(q),status=status,logical_status=flags[f,m])))
    return pd.concat(outputs,ignore_index=True),prior_by_source,all_estimates,dict(logic=logic,distribution=distribution,precision=precision,ranking=ranks)


def threshold_results(data,groups,geography,sets,prior31,previous):
    ids=geography.index.to_numpy(); area=spatial.array(geography.area_km2)
    by_district={d:geography.district.eq(d).to_numpy(bool) for d in sorted(geography.district.unique())}
    records=[]; old31={(r['specification'],r['period'],r['feature_set'],r['threshold'],r['definition']):r for r in prior31}
    old34={(r['period'],r['policy'],r['threshold']):r for r in previous['selection']}
    for (spec,period),block in data.items():
        frame=groups[spec,period]; obs=frame[spatial.COUNT].to_numpy(dtype=int); density=spatial.array(frame.population_density)
        for name,features in list(sets.items())+[(f,[f]) for f in block]:
            den=np.column_stack([block[f]['n'] for f in features]); widths=np.column_stack([block[f]['width'] for f in features])
            multi=name in sets
            for threshold in spatial.THRESHOLDS:
                valid=(den>0).all(axis=1)
                masks={'B_min_denominator':valid&(den.min(axis=1)>=threshold),'A_count_valid':valid&(obs>=threshold)} if multi else {
                      'C_single_feature':valid&(den[:,0]>=threshold)}
                for rule,mask in masks.items():
                    r=dict(spec=spec,period=period,group=name,rule=rule,threshold=threshold,villages=int(mask.sum()),
                           eligible_ids=ids[mask].tolist(),observed=int(obs[mask].sum()),village_share=mask.mean(),
                           accident_share=obs[mask].sum()/obs.sum(),area_km2=area[mask].sum(),area_share=area[mask].sum()/area.sum(),
                           wilson_width={f:summarize(widths[mask,j]) for j,f in enumerate(features)},population_retained=summarize(density[mask]),
                           population_excluded=summarize(density[~mask]),districts=[dict(district=d,villages=int((mask&dm).sum()),
                               village_share=(mask&dm).sum()/dm.sum(),accident_share=obs[mask&dm].sum()/obs[dm].sum(),
                               area_share=area[mask&dm].sum()/area[dm].sum()) for d,dm in by_district.items()])
                    if multi:
                        old=old31[spec,period,name,threshold,rule]
                        audit.require((r['villages'],r['observed'])==(old['retained_N'],old['retained_accidents']),'Unit 3.1 selection counts')
                        if spec=='S0':
                            old=old34[period,name,threshold]
                            expected=set(old['retained_ids'])
                            if rule=='A_count_valid':
                                expected^=set(old['count_valid_symmetric_difference_ids'])
                            audit.require(set(r['eligible_ids'])==expected and np.isclose(r['area_km2'],old['retained_area_km2']), 'Unit 3.4 selection identity')
                            r['unit34_ids_and_area_match']=True
                    records.append(r)
    return records


def dependence(data,estimates,sets):
    results=[]
    for key,block in data.items():
        for name,features in sets.items():
            for method in METHODS:
                a=np.column_stack([block[f]['raw'] for f in features]); b=np.column_stack([estimates[key][f][method]['q'] for f in features])
                valid=np.isfinite(a).all(1)&np.isfinite(b).all(1)
                if valid.sum()<3:
                    results.append(dict(spec=key[0],period=key[1],group=name,method=method,n=int(valid.sum()),status='unavailable'))
                    continue
                row=dict(spec=key[0],period=key[1],group=name,method=method,n=int(valid.sum()),status='ok',features=features)
                original=a[valid]; current=b[valid]; ii,jj=np.triu_indices(len(features),1)
                def vif(c):
                    return float(np.diag(np.linalg.inv(c)).max()) if np.linalg.matrix_rank(c)==len(c) else None
                for kind in ('pearson','spearman'):
                    v1,v2=(original,current) if kind=='pearson' else (rankdata(original,axis=0),rankdata(current,axis=0))
                    c1,c2=np.corrcoef(v1,rowvar=False),np.corrcoef(v2,rowvar=False)
                    delta=c2[ii,jj]-c1[ii,jj]
                    row[kind]=dict(raw=c1.tolist(),estimated=c2.tolist(),mean_abs=float(abs(delta).mean()),max_abs=float(abs(delta).max()),
                                   sign_changes=int((c1[ii,jj]*c2[ii,jj]<0).sum()))
                    if kind=='pearson':
                        row['vif_raw_max'],row['vif_estimated_max']=vif(c1),vif(c2)
                row['variance_ratio']=(current.var(0,ddof=1)/original.var(0,ddof=1)).tolist()
                results.append(row)
    return results


def split_counts(x,n,rng):
    train_n=np.clip(np.floor(.7*n+.5),1,n-1).astype(int)
    train_x=rng.hypergeometric(x,n-x,train_n)
    val_x,val_n=x-train_x,n-train_n
    audit.require(np.all((train_x>=0)&(train_x<=train_n)&(val_x>=0)&(val_x<=val_n)&(train_n>0)&(val_n>0))
                  and np.array_equal(train_x+val_x,x) and np.array_equal(train_n+val_n,n),'Count split')
    return train_x,train_n,val_x,val_n


def losses(q,x,n):
    target=x/n
    qlog=np.clip(q,EPS,1-EPS)
    return np.column_stack([abs(q-target),(q-target)**2,(x*(1-q)**2+(n-x)*q*q)/n,
                            -(xlogy(x,qlog)+xlog1py(n-x,-qlog))/n])


def score(loss,n,mask):
    if not mask.any():
        return None
    equal=loss[mask].mean(0); weighted=np.average(loss[mask],axis=0,weights=n[mask])
    equal[1]=np.sqrt(equal[1]); weighted[1]=np.sqrt(weighted[1])
    return dict(zip(('mae','rmse','brier','log_loss'),equal))|{f'{k}_weighted':v for k,v in zip(('mae','rmse','brier','log_loss'),weighted)}


def validation(data,sets,ids):
    rep_rows,group_rows,exclusions,threshold_rows=[],[],[],[]
    diagnostics=[]
    for route,key in MAIN.items():
        rng=np.random.default_rng(VALIDATION_SEEDS[route])
        block=data[key]
        eligibility={g:np.column_stack([block[f]['n'] for f in names]).min(axis=1) for g,names in sets.items()}
        for f,r in block.items():
            valid=r['n']>=2; x,n=r['x'][valid],r['n'][valid]
            exclusions.append(dict(route=route,feature=f,raw_villages=len(valid),split_villages=int(valid.sum()),
                                   denominator_1_ids=ids[r['n']==1].tolist(),zero_denominator_ids=ids[r['n']==0].tolist()))
            for rep in range(REPEATS):
                tx,tn,vx,vn=split_counts(x,n,rng)
                fit=parameters(f,tx,tn)
                signature=hashlib.sha256(np.column_stack([tx,tn,vx,vn]).astype('<i8').tobytes()).hexdigest()
                diagnostics.append(dict(route=route,feature=f,repeat=rep,split_sha256=signature,x_train=int(tx.sum()),n_train=int(tn.sum()),
                                        x_validation=int(vx.sum()),n_validation=int(vn.sum()),prior_training=fit))
                raw=tx/tn; raw_loss=losses(raw,vx,vn); whole=np.ones(len(n),bool)
                raw_record=score(raw_loss,vn,whole)
                for method,p in fit.items():
                    q=estimate(tx,tn,p)['q']; finite=np.isfinite(q)
                    metrics=losses(q,vx,vn)
                    overall=score(metrics,vn,finite)
                    infinite=(finite&(((q==0)&(vx>0))|((q==1)&(vx<vn))))
                    rep_rows.append(dict(route=route,feature=f,repeat=rep,method=method,status=p['status'],split_sha256=signature,
                                         n=int(finite.sum()),validation_accidents=int(vn[finite].sum()),boundary_loss_cases=int(infinite.sum()),metrics=overall,
                                         paired_raw_delta={k:overall[k]-v for k,v in raw_record.items()} if overall else None))
                    for j,g in enumerate(GROUPS):
                        mask=(r['bucket'][valid]==j)&finite
                        a=score(metrics,vn,mask); b=score(raw_loss,vn,mask)
                        if a:
                            group_rows.append(dict(route=route,feature=f,repeat=rep,method=method,group=g,n=int(mask.sum()),
                                                   validation_accidents=int(vn[mask].sum()),metrics=a,paired_raw_delta={k:a[k]-b[k] for k in a}))
                    if method not in SPATIAL_METHODS:
                        continue
                    for g,values in eligibility.items():
                        if f not in sets[g]:
                            continue
                        for threshold in spatial.THRESHOLDS:
                            mask=(values[valid]>=max(1,threshold))&finite
                            a=score(metrics,vn,mask); b=score(raw_loss,vn,mask)
                            if a:
                                threshold_rows.append(dict(route=route,feature=f,method=method,group=g,threshold=threshold,n=int(mask.sum()),
                                                           metrics=a,paired_raw_delta={k:a[k]-b[k] for k in a}))
    return dict(validation_repeats=rep_rows,validation_strata=group_metric_rows(group_rows,['route','feature','method','group']),
                validation=group_metric_rows(rep_rows,['route','feature','method']),validation_exclusions=exclusions,
                validation_training_diagnostics=diagnostics,
                validation_threshold=group_metric_rows(threshold_rows,['route','feature','method','group','threshold']))


def group_metric_rows(rows,keys):
    grouped={}
    for r in rows:
        grouped.setdefault(tuple(r[k] for k in keys),[]).append(r)
    result=[]
    for key,group in grouped.items():
        available=[r for r in group if r['metrics'] is not None]
        def stat(field):
            return {m:summarize([r[field][m] for r in available]) for m in available[0][field]} if available else {}
        result.append(dict(zip(keys,key))|dict(repeats=len(group),successful=len(available),failed=len(group)-len(available),
                     villages=available[0]['n'] if available else 0,boundary_loss_cases=sum(r.get('boundary_loss_cases',0) for r in group),
                     metrics=stat('metrics'),paired_raw_delta=stat('paired_raw_delta')))
    return result


def simulation(data):
    summaries=[]
    for route,key in MAIN.items():
        rng=np.random.default_rng(SIMULATION_SEEDS[route]); field='side_collision_ratio'
        r=data[key][field]; n=r['n'][r['n']>0]; center=r['x'].sum()/n.sum()
        for scenario,kappa in [('concentrated',100),('heterogeneous',12),('mixture',70)]:
            truth=rng.beta(kappa*center,kappa*(1-center),size=len(n))
            outliers=np.zeros(len(n),bool)
            if scenario=='mixture':
                outliers[rng.choice(len(n),size=int(np.ceil(.06*len(n))),replace=False)]=True
                truth[outliers]=rng.beta(24,8,size=outliers.sum())
            errors={m:[] for m in METHODS}
            for _ in range(SIM_REPEATS):
                x=rng.binomial(n,truth)
                priors=parameters(field,x,n)
                for m,p in priors.items():
                    q=estimate(x,n,p)['q']
                    if np.isfinite(q).all():
                        errors[m].append(q-truth)
            low=set(r['bucket'][r['n']>0]); bucket=r['bucket'][r['n']>0]
            scopes={'all':np.ones(len(n),bool),'extreme_true':outliers if scenario=='mixture' else (truth>=np.quantile(truth,.95))|(truth<=np.quantile(truth,.05))}
            scopes.update({GROUPS[j]:bucket==j for j in sorted(low)})
            for method,arr in errors.items():
                err=np.asarray(arr).reshape(-1,len(n))
                for name,mask in scopes.items():
                    e=err[:,mask]
                    mean=e.mean(0) if len(err) else np.array([])
                    mse=float(np.mean(e**2)) if e.size else None
                    variance=float(np.mean(np.var(e,axis=0,ddof=0))) if e.size else None
                    squared=float(np.mean(mean**2)) if mean.size else None
                    audit.require(mse is None or np.isclose(mse,variance+squared),'Simulation decomposition')
                    summaries.append(dict(route=route,scenario=scenario,feature=field,method=method,group=name,villages=int(mask.sum()),
                                          successes=len(err),failed=SIM_REPEATS-len(err),bias=e.mean() if e.size else None,
                                          bias_squared=squared,variance=variance,mse=mse,rmse=np.sqrt(mse) if mse is not None else None,
                                          truth=summarize(truth[mask]),truth_center=center,dgp_beta_strength=kappa))
    return summaries


def dimension(x,districts):
    valid=np.isfinite(x)
    if not valid.any():
        return dict(total_ss=None,within_ss=None,between_ss=None,between_share=None,village_variance=None)
    x,districts=x[valid],districts[valid]
    total=float(np.sum((x-x.mean())**2))
    within=sum(np.sum((x[districts==d]-x[districts==d].mean())**2) for d in set(districts))
    between=sum((districts==d).sum()*(x[districts==d].mean()-x.mean())**2 for d in set(districts))
    audit.require(np.isclose(total,within+between),'Spatial variance decomposition')
    return dict(total_ss=total,within_ss=within,between_ss=between,between_share=between/total if total else None,
                village_variance=total/(len(x)-1) if len(x)>1 else None)


def spatial_analysis(data,estimates,geo,graphs,thresholds,previous):
    ids=geo.index.to_numpy(); districts=geo.district.to_numpy(); all_results=[]
    for route,key in MAIN.items():
        spec,period=key
        selections=[r for r in thresholds if r['spec']==spec and r['period']==period and r['group']=='A2' and r['rule']=='B_min_denominator']
        for group in selections:
            t=group['threshold']; mask=geo.index.isin(group['eligible_ids'])
            for feature,row in data[key].items():
                for method in SPATIAL_METHODS:
                    q=estimates[key][feature][method]['q']
                    used=np.where(mask,q,np.nan)
                    spatial_stats={}
                    for name,graph in graphs.items():
                        rec,_=spatial.moran(used,graph,ids)
                        if method=='raw' and t==0:
                            prior=next(r for r in previous['moran'] if r['spec']==spec and r['period']==period and r['feature']==feature and r['weight']==name)
                            audit.require(np.isclose(rec['I'],prior['I']) and rec['n']==prior['n'],'Unit 3.4 Moran baseline')
                        spatial_stats[name]={k:rec[k] for k in ('I','n','edges','isolates','component_count','spatial_weight_sum')}
                    all_results.append(dict(route=route,period=period,feature=feature,method=method,threshold=t,eligible=int(mask.sum()),
                                            effective=int(np.isfinite(used).sum()),weights=spatial_stats,**dimension(used,districts)))
    return all_results


def compare_specs(data,estimates,priors,ids):
    rows=[]
    base=('S0','Pooled')
    for spec in ('S1','S2','S3'):
        key=(spec,'Pooled')
        for f,r in data[key].items():
            for method in METHODS:
                original=estimates[base][f][method]['q']; refit=estimates[key][f][method]['q']
                fixed=estimate(r['x'],r['n'],priors[base][f][method])['q']
                rows.append(dict(spec=spec,group='A',period='Pooled',feature=f,method=method,
                                 fixed_minus_S0=summarize(abs(fixed-original)),refit_minus_S0=summarize(abs(refit-original)),
                                 refit_minus_fixed=summarize(abs(refit-fixed)),
                                 max_fixed_id=ids[np.nanargmax(abs(fixed-original))] if np.isfinite(fixed-original).any() else None,
                                 original_prior={k:priors[base][f][method][k] for k in ('alpha','beta','status')},
                                 refit_prior={k:priors[key][f][method][k] for k in ('alpha','beta','status')}))
    return rows


def compare_years(data,estimates,ids,sets):
    before=estimates['S0','2024']; after=estimates['S0','2025']; rows=[]
    for m in METHODS:
        for f in before:
            a,b=before[f][m]['q'],after[f][m]['q']
            rows.append(dict(feature=f,method=m,n2024=int(np.isfinite(a).sum()),n2025=int(np.isfinite(b).sum()),
                             abs_delta=summarize(abs(b-a)),signed_delta=summarize(b-a),ranking=order_stats(a,b,ids)))
        for label,fs in sets.items():
            a=np.column_stack([before[f][m]['q'] for f in fs]); b=np.column_stack([after[f][m]['q'] for f in fs]); valid_a=np.isfinite(a).all(1); valid_b=np.isfinite(b).all(1)
            rows.append(dict(feature=label,method=m,n2024=int(valid_a.sum()),n2025=int(valid_b.sum()),joint=int((valid_a&valid_b).sum()),
                             joint_ids=ids[valid_a&valid_b].tolist()))
    return rows


def decision_evidence(tables, priors, data, estimates, sets, geo):
    results=[]; recommendations=[]
    for route,(spec,period) in MAIN.items():
        val={(r['method'],r['group'],r['threshold'],r['feature']):r for r in tables['validation_threshold'] if r['route']==route}
        spatial_rows={(r['method'],r['threshold'],r['feature']):r for r in tables['spatial'] if r['route']==route}
        for eligible in tables['thresholds']:
            if (eligible['spec'],eligible['period'])!=(spec,period) or eligible['rule']!='B_min_denominator':
                continue
            group=eligible['group']; t=eligible['threshold']; fs=sets[group]
            mask=geo.index.isin(eligible['eligible_ids'])
            for m in SPATIAL_METHODS:
                common=mask & np.isfinite(np.column_stack([estimates[spec,period][f][m]['q'] for f in fs])).all(1)
                details={}
                for f in fs:
                    est=estimates[spec,period][f][m]; q=est['q']; p=data[spec,period][f]['raw']
                    spatial_rec=spatial_rows[m,t,f]; raw_rec=spatial_rows['raw',t,f]
                    a=np.where(common,p,np.nan); b=np.where(common,q,np.nan)
                    detail={'wilson_width':eligible['wilson_width'][f],
                            'conditional_width':summarize((est['posterior_hi']-est['posterior_lo'])[common]),
                            'change':summarize(abs(b-a)),'ranking':order_stats(a,b,geo.index.to_numpy()),
                            'validation':val.get((m,group,t,f)), 'fit_status':priors[spec,period][f][m]['status'],
                            'variance_retained':spatial_rec['village_variance']/raw_rec['village_variance'] if spatial_rec['village_variance'] is not None and raw_rec['village_variance'] else None,
                            'queen_I':spatial_rec['weights']['Queen']['I'],'queen_I_raw_same_A2_mask':raw_rec['weights']['Queen']['I']}
                    details[f]=detail
                findings=logical_block({f:np.where(common,estimates[spec,period][f][m]['q'],np.nan) for f in data[spec,period]})
                violations={block:int((valid&(excess>EPS)).sum()) for block,(valid,excess,_) in findings.items()}
                results.append(dict(route=route,period=period,group=group,method=m,threshold=t,retained=eligible['villages'],
                                    candidate_complete=int(common.sum()),observed=eligible['observed'],area_share=eligible['area_share'],
                                    district_coverage=eligible['districts'],violations=violations,features=details))
        validated=[r for r in tables['validation'] if r['route']==route]
        for m in METHODS:
            rows=[r for r in validated if r['method']==m]; good=[r for r in rows if r['paired_raw_delta']]
            evidence={k:sum(r['paired_raw_delta'][k]['mean']<0 for r in good) for k in ('brier','brier_weighted','log_loss','log_loss_weighted')}
            logics=[r for r in tables['logic'] if r['route']==route and r['spec']==spec and r['period']==period and r['method']==m]
            problems=sum(r['violation_count'] for r in logics)
            recommendation=('基準' if m=='raw' else '保留相容候選' if m=='compatible' else '僅單變量比較' if problems else '補充比較')
            recommendations.append(dict(route=route,period=period,method=m,evidence_features=len(good),improved_features=evidence,
                                        failed_repeats=sum(r['failed'] for r in rows),logical_violations=problems,
                                        recommended_role=recommendation))
    return results,recommendations


def run(registry,geography,groups,contracts,prior31,previous,graphs):
    sets={m:registry['candidate_feature_sets'][m] for m in ('A1','A2')}
    ids=geography.index.to_numpy(); data=counts(groups,contracts)
    candidates,priors,estimates,tables=build_candidates(data,groups,geography)
    tables['thresholds']=threshold_results(data,groups,geography,sets,prior31,previous)
    tables['dependence']=dependence(data,estimates,sets)
    tables |= validation(data,sets,ids)
    tables['simulation']=simulation(data)
    tables['spatial']=spatial_analysis(data,estimates,geography,graphs,tables['thresholds'],previous)
    tables['specification']=compare_specs(data,estimates,priors,ids)
    tables['frozen_years']=compare_years(data,estimates,ids,sets)
    tables['tradeoff'],tables['recommendations']=decision_evidence(tables,priors,data,estimates,sets,geography)
    tables['counts_contract']=contracts.reset_index().to_dict('records')
    tables['samples']=[dict(spec=s,period=p,villages=len(groups[s,p]),observed=int(groups[s,p][spatial.COUNT].sum()),
                            valid={f:int((rec['n']>0).sum()) for f,rec in d.items()}) for (s,p),d in data.items()]
    return tables,candidates,priors


def save(root,versions,tables,candidates,priors):
    base=Path(root)/OUT
    base.mkdir(parents=True,exist_ok=True)
    params={'source_for_2025':'B/S0/2024','routes':{'A':[f'A/{s}/{p}' for s,p in priors if p=='Pooled'],'B':['B/S0/2024']},
            'methods':list(METHODS),'compatible_m_by_feature':BLOCK_STRENGTH,'compatible_m_other_features':5,
            'fixed_strengths':[0,*STRENGTHS],'seed_validation':VALIDATION_SEEDS,'validation_repeats':REPEATS,
            'validation_split':'round-half-up(0.7 n) constrained 1 to n-1; independent feature hypergeometric',
            'simulation_seed':SIMULATION_SEEDS,'simulation_repeats':SIM_REPEATS,'log_loss_clip':EPS,'prior_records':{}}
    for (spec,period),features in priors.items():
        route='A' if period=='Pooled' else 'B'
        for f,methods in features.items():
            for m,p in methods.items():
                params['prior_records'][f'{route}/{spec}/{period}/{f}/{m}']=p
    for name,payload in [('proportion_estimation_tables.json',{'versions':versions,'tables':tables}),('candidate_prior_parameters.json',params)]:
        (base/name).write_text(json.dumps(audit.clean(payload),ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf8')
    with (base/'candidate_proportion_estimates.csv.gz').open('wb') as raw:
        with gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0) as zipped:
            with io.TextIOWrapper(zipped,encoding='utf-8',newline='') as stream:
                candidates.to_csv(stream,index=False,na_rep='__MISSING__',lineterminator='\n',float_format='%.16g')
