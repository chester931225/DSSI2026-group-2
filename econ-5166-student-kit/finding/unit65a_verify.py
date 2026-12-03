"""Independent audit: direct source reconstruction, long-double sums, edge loops.
No optimizer is imported or called by this audit.
"""
from unit65a_control import *
from unit65a_results import effective
from scipy.linalg import cho_solve,cho_factor
from scipy.spatial.distance import cdist

def verify():
    checks=[]
    def ck(name,passed,detail=None):checks.append({'check':name,'passed':bool(passed),'detail':detail})
    protection=read(OUT/'protected_artifact_registry.json')['files']
    for rel,v in protection.items():
        p=ROOT/rel;ck('protected:'+rel,p.exists() and sha(p)==v['sha256'] and p.stat().st_size==v['bytes'])
    for rel,h in read(OLD/'analysis_input_bindings.json').items():ck('original source pin:'+rel,sha(ROOT/rel)==h)
    ck('B27 immutable manifest',sha(OLD/'delivery_manifest.json')=='a45ae9c7e7a8ff566a654157a4774eaa8cf1ce5ffb2c61ad340122addcf53a87')
    led=read(OUT/'attempt_ledger.json');real=[r for r in led if r['scope']=='real'];syn=[r for r in led if r['scope']=='synthetic']
    ck('budget48',len(real)==48);ck('synthetic4',len(syn)==4);ck('realunique48',len(set(r['model_id'] for r in real))==48);ck('totalreal222',174+len(real)==222<=223)
    ck('original historical190 attempts',len(read(OLD/'fit_attempt_ledger.json'))==190)
    # Existing reader only reconstructs source arrays; no processing/preflight mutation.
    from chapter6_batch_data import model_data,specs
    specmap={s['model_id']:s for s in specs()}
    for row in real:
        mid=row['model_id'];m,a,p,rec=effective(mid);old,oa=oldmodel(mid);b=a['theta'];X,y,w,o=[a[k] for k in ['X','response','weights','offset']]
        for key in ['X','response','weights','offset','sample_ids','district_codes','area','period_years']:
            ck(mid+' unchanged '+key,np.array_equal(a[key],oa[key]))
        d,xs,ys,N,ws,offs,meta=model_data(specmap[mid])
        for key,v in [('X',xs),('response',ys),('weights',ws),('offset',offs),('sample_ids',d.village_id.to_numpy(str))]:ck(mid+' direct source '+key,np.array_equal(a[key],v))
        ck(mid+' column FE reference unchanged',m['X_columns']==old['X_columns'] and m['district_reference']==old['district_reference'])
        xl=X.astype(np.longdouble);bl=b.astype(np.longdouble);mu=np.exp(xl@bl+o.astype(np.longdouble));res=w.astype(np.longdouble)*(y.astype(np.longdouble)-mu)
        S=np.asarray([res*xl[:,k] for k in range(X.shape[1])],float).T
        H=np.asarray([[np.sum(w*mu*xl[:,k]*xl[:,j]) for j in range(len(b))] for k in range(len(b))],float)
        ck(mid+' score row precision',np.max(abs(S-a['score']))<1e-8)
        sp=max(abs(S.sum(0)))/w.sum();ck(mid+' original score threshold',sp<=1e-7,float(sp))
        ck(mid+' Hessian independent',np.max(abs(H-a['H']))/np.max(abs(H))<1e-12)
        ev=np.linalg.eigvalsh(H);ck(mid+' original full qualification',ev.min()/w.sum()>1e-10 and np.linalg.cond(H)<1e12 and max(abs(b))<=25 and np.isfinite(b).all() and m['diagnostics']['finite_reliable_point'])
        ck(mid+' finite solution certificate',np.linalg.matrix_rank(X[y>0])==len(b))
        ck(mid+' prediction independent',np.max(abs(np.asarray(mu,float)-a['prediction']))<1e-9)
        ck(mid+' no count trials',np.all(w==1) and m['denominator_total'] is None)
        trace=m['trace'];ck(mid+' exactly one update',len(trace)==2 and m['diagnostics']['iterations']==1)
        t=trace[0];dire=np.array(t['direction']);first=oa['theta'];m0=np.exp(xl@first.astype(np.longdouble)+o.astype(np.longdouble));s0=np.asarray(xl.T@(w*(y-m0)),float)
        h0=np.asarray(xl.T@(xl*(w*m0)[:,None]),float);di=cho_solve(cho_factor(h0),s0)
        ck(mid+' direction independent',np.max(abs(di-dire))<1e-10)
        ck(mid+' exact saved update',np.array_equal(b,first+t['step']*dire))
        z=(t['step']*(xl@dire.astype(np.longdouble)));rem=z*z/2;term=rem.copy()
        for k in range(3,19):term*=z/k;rem+=term
        dq=float(np.sum(w*((y-m0)*z-m0*rem)))
        ck(mid+' stable objective independent',abs(dq-t['stable_Q_improvement'])<1e-18*max(1,abs(dq)))
        ck(mid+' Armijo fixed',t['step']==1 and t['backtracking']==0 and t['stable_Q_improvement']>=1e-4*t['step']*t['directional_derivative'])
        fx=pd.read_csv(p.with_name(mid+'_effects.csv'));G=np.load(p.with_name(mid+'_effect_Jacobians.npz'))['G']
        for j,r in enumerate(fx.to_dict('records')):
            k=m['X_columns'].index(r['variable']);mean=float(np.mean(mu));gi=np.eye(len(b))[k]*mean+b[k]*np.asarray((mu[:,None]*xl).mean(0),float)
            ck(mid+' AME '+r['variable'],abs(r['AME']-b[k]*mean)<1e-9)
            ck(mid+' CMR '+r['variable'],abs(r['CMR']-np.exp(b[k]))<1e-13)
            ck(mid+' fullJac '+r['variable'],np.max(abs(G[j]-gi))<1e-8)
            if m['offset']!='none':ck(mid+' rateAME '+r['variable'],abs(r['model_implied_rate_AME']-b[k]*np.exp(xl@bl).mean())<1e-8)
        ck(mid+' outcome mean on sample',abs(m['outcome_mean']-y.mean())<1e-12)
        ck(mid+' original still failed',not old['diagnostics']['finite_reliable_point'])
    # Independent dense-kernel arithmetic with direct distance formulas.
    sp=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');index={v:i for i,v in enumerate(sp['village_id_order'])};coords=np.asarray(sp['representative_points_m'])
    cov=read(OUT/'covariance_operation_ledger.json');blocked={x['operation_id'] for x in read(OLD/'covariance_operation_ledger.json') if x['status']=='Blocked'}
    ck('only27originalcovariance',len(cov)==27 and {x['operation_id'] for x in cov}==blocked)
    for r in cov:
        m,a,p,_=effective(r['model_id']);s=a['score'];H=a['H'];n,q=s.shape
        if r['bandwidth_m']:
            c=coords[[index[v] for v in a['sample_ids']]];D=cdist(c,c)/r['bandwidth_m'];u=np.maximum(1-D,0);K=u**4*(1+4*D) if r['family']=='wendland' else u
        else:K=np.eye(n) if r['family'] in ['HC0','HC1'] else np.equal.outer(a['district_codes'],a['district_codes']).astype(float)
        M=s.T@K@s;hi=cho_solve(cho_factor(H),np.eye(q));V=hi@M@hi.T*(n/(n-q) if r['family']=='HC1' else 1)
        saved=dict(np.load(ROOT/r['array_file']));ck(r['operation_id']+' covariance',np.max(abs(V-saved['V']))/max(1,np.max(abs(V)))<1e-8)
        eig=np.linalg.eigvalsh((saved['V']+saved['V'].T)/2);rank=np.linalg.matrix_rank(saved['V']);ck(r['operation_id']+' rank diagnostics',rank==r['diagnostics']['rank']);ck(r['operation_id']+' no clipping',r['diagnostics']['clipped']==False)
        ck(r['operation_id']+' Delta',np.max(abs(saved['AME_covariance']-saved['G']@V@saved['G'].T))<1e-6)
        ck(r['operation_id']+' no formal inference',not r['substantive_inference_qualified'])
    mor=pd.read_csv(OUT/'unit65a_recovered_moran_results.csv');ck('Moran12',len(mor)==12)
    for r in mor.to_dict('records'):
        m,a,p,_=effective(r['model_id']);ids0=list(a['sample_ids']);loc={v:i for i,v in enumerate(ids0)};neighbors=[set() for _ in ids0]
        for u,v in sp['undirected_edges'][r['W']]:
            if u in loc and v in loc:neighbors[loc[u]].add(loc[v]);neighbors[loc[v]].add(loc[u])
        e=a['residual_Pearson']-np.mean(a['residual_Pearson']);numer=sum(e[i]*sum(e[j] for j in ns)/len(ns) for i,ns in enumerate(neighbors) if ns)
        S0=sum(bool(ns) for ns in neighbors);ival=len(e)/S0*numer/sum(e**2)
        ck(r['model_id']+' Moran '+r['W'],abs(ival-r['I'])<1e-12)
    pc=pd.read_csv(OUT/'primary_hypothesis_results_v2.csv');ck('11fixed df4/4',len(pc)==11 and pc.loc[pc.contrast_id.isin(['PC05','PC06']),'df'].eq(4).all())
    ck('formalallNA',pc[['raw_p','Holm_adjusted_p','Wald','SE','CI_low','CI_high']].isna().all().all());ck('Holm11',pc.family_size.eq(11).all() and pc.Holm_internal_input.eq(1).all())
    ck('126acceptedunchanged',sum(oldmodel(mid)[0]['diagnostics']['finite_reliable_point'] for mid in ids())==126)
    ck('174uniqueeffectivequalified',pd.read_csv(OUT/'chapter6_model_result_resolution_registry.csv').effective_qualified.sum()==174)
    cf=pd.read_csv(OUT/'all_sensitivity_comparisons_v2.csv')
    for r in cf.to_dict('records'):
        ck(r['model_id']+' comparison '+str(r['variable'])+str(r['component']),abs(r['AME']-r['parent_AME']-r['AME_difference'])<1e-9)
    failed=[x for x in checks if not x['passed']]
    write(OUT/'unit65a_independent_verification.json',{'checks':checks,'total':len(checks),'failed':len(failed),'fit_calls':0,'old_helper_called_as_independent_evidence':False,'source_reader_reused_only_for_input_reconstruction':True,'new_score_H_cov_Moran_independent_arithmetic':True})
    print('Independent',len(checks),'failed',len(failed));print(failed[:12])
    if failed:raise SystemExit(1)
    checkpoint('R24','Independent source/numerical/protection audit passed',checks=len(checks))

if __name__=='__main__':verify()
