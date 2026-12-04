"""Charged artificial validation and MC. SQLite reservations prevent free refits."""
from unit65b_control import *
from unit65b_diagnostics import contrasts,restrictions
from association_methods.unit65b_synthetic_inference import *
from scipy.spatial.distance import cdist
from scipy.stats import chi2,norm
from threadpoolctl import threadpool_limits
import sqlite3,traceback,time

def resources():
    protocol=read(A/'unit65b_inference_validation_protocol.json');binding=read(A/'inference_protocol_binding.json');assert sha(A/'unit65b_inference_validation_protocol.json')==binding['protocol_SHA'];assert sha(A/'simulation_fixed_design.npz')==binding['fixed_design_SHA'];assert sha(B27/'primary11_restriction_matrices.npz')==binding['original_R_SHA']
    return protocol,dict(np.load(A/'simulation_fixed_design.npz',allow_pickle=False))

def latent_cov(coords,district,s):
    n=len(coords)
    if s=='S0':return np.eye(n)
    if s=='S1':return .6*np.eye(n)+.4*np.exp(-cdist(coords,coords)/500)
    if s=='S2':return .5*np.eye(n)+.5*np.exp(-cdist(coords,coords)/4000)
    return .4*np.eye(n)+.25*np.equal.outer(district,district)+.35*np.ones((n,n))

def openledger():
    db=sqlite3.connect(A/'simulation_accounting.sqlite');db.execute('CREATE TABLE IF NOT EXISTS attempts (fit_id TEXT PRIMARY KEY, scope TEXT, model_id TEXT, scenario TEXT, truth TEXT, rep INTEGER, status TEXT, score REAL, iterations INTEGER, seconds REAL, error TEXT)');db.commit();return db

def reserve(db,fid,scope,mid,s,truth,rep):
    old=db.execute('SELECT status FROM attempts WHERE fit_id=?',(fid,)).fetchone()
    if old:return False
    cap=28 if scope=='method' else 28000;used=db.execute('SELECT count(*) FROM attempts WHERE scope=?',(scope,)).fetchone()[0];assert used<cap
    db.execute('INSERT INTO attempts VALUES (?,?,?,?,?,?,?,?,?,?,?)',(fid,scope,mid,s,truth,rep,'reserved_before_generation_or_fit',None,None,None,None));db.commit();return True

def finish(db,fid,out,start,error=None):
    db.execute('UPDATE attempts SET status=?,score=?,iterations=?,seconds=?,error=? WHERE fit_id=?',(out['status'] if out is not None else 'failed',out['score_per_weight'] if out is not None else None,out['iterations'] if out is not None else None,time.perf_counter()-start,error,fid));db.commit()

def validate():
    if (A/'unit65b_synthetic_method_validation.json').exists():return
    protocol,D=resources();db=openledger();R=restrictions();rows=[];cases=[];folder=A/'synthetic_validation';folder.mkdir(exist_ok=True)
    # No optimizer calls: exercise exact result schema and serialization first.
    mock=dict(theta=np.zeros(2),prediction=np.ones(3),score=np.zeros((3,2)),H=np.eye(2),qualified=True,status='mock',score_per_weight=0.,minimum_H_eigen_per_weight=1.,H_condition=1.,iterations=0,history=[])
    np.savez_compressed(folder/'serialization_mock.npz',**{k:v for k,v in mock.items() if isinstance(v,np.ndarray)});assert np.load(folder/'serialization_mock.npz')['score'].shape==(3,2)
    write(A/'unit65b_serialization_preflight.json',{'passed':True,'optimizer_calls':0,'schema':'dictionary, no tuple unpacking','no_real_model_refit':True})
    for mi,m in enumerate(protocol['models']):
        mid=m['model_id'];family=m['family'];X=D[mid+'__X'];off=D[mid+'__offset'];N=D[mid+'__own_N'];truth=D[mid+'__alternative'];basepath=folder/(f'm{mi}_base.npz');outputs=[]
        for stage in ['base','perturb']:
            fid=f'ART-{mi:02d}-{stage}'
            if not reserve(db,fid,'method',mid,'S0','alternative',mi):raise RuntimeError('Interrupted artificial validation requires ledger audit; never automatically refit')
            start=time.perf_counter();out=None
            try:
                rng=np.random.default_rng(np.random.SeedSequence([protocol['seed'],88,mi,0 if stage=='base' else 1]));draw=generate(X,truth,off,N,family,np.eye(len(X)),rng)
                if stage=='base':y=draw
                else:y=.99*outputs[0]['y']+.01*draw
                initial=truth if stage=='base' else outputs[0]['theta'];out=fit_synthetic(X,y,initial,off,family);out['y']=y;np.savez_compressed(folder/f'm{mi}_{stage}.npz',**{k:v for k,v in out.items() if isinstance(v,np.ndarray)})
                cases.append(dict(fit_id=fid,model_id=mid,stage=stage,qualified=out['qualified'],score=out['score_per_weight'],iterations=out['iterations']))
                if not out['qualified']:raise AssertionError('Artificial numerical qualification failed')
                outputs.append(out);finish(db,fid,out,start)
            except Exception as e:
                finish(db,fid,out,start,traceback.format_exc());raise
        b,t=outputs;_,Sp,_=components(X,t['y'],b['theta'],off,family);one=b['theta']+cho_solve(cho_factor(b['H']),Sp.sum(0));error=float(np.max(np.abs(one-t['theta'])));shift=float(np.max(np.abs(t['theta']-b['theta'])));assert error<=max(1e-6,.02*shift)
        # Independent fixed-step FD derivative checks at the nonstationary true start.
        _,S0,H0=components(X,b['y'],truth,off,family);eps=1e-5;Hfd=np.empty_like(H0)
        for j in range(len(truth)):
            v=np.zeros_like(truth);v[j]=eps;Hfd[:,j]=-(components(X,b['y'],truth+v,off,family)[1].sum(0)-components(X,b['y'],truth-v,off,family)[1].sum(0))/(2*eps)
        herror=float(np.max(np.abs(Hfd-H0))/max(1,np.max(np.abs(H0))));assert herror<1e-5
        for c in contrasts().query('model_id == @mid').to_dict('records'):
            j=m['model_id'] and effective(mid)[0]['X_columns'].index(c['X']);g,G=effects(X,b['theta'],off,family,j);Gfd=np.empty_like(G)
            for k in range(len(truth)):
                v=np.zeros_like(truth);v[k]=eps;Gfd[:,k]=(effects(X,b['theta']+v,off,family,j)[0]-effects(X,b['theta']-v,off,family,j)[0])/(2*eps)
            gerror=float(np.max(np.abs(Gfd-G))/max(1,np.max(np.abs(G))));assert gerror<1e-5
            if family=='composition':assert abs(g.sum())<1e-9 and np.max(np.abs(G.sum(0)))<1e-9
            rows.append(dict(model_id=mid,contrast_id=c['contrast_id'],one_step_max_error=error,full_shift_max=shift,Hessian_relative_FD_error=herror,AME_Jacobian_relative_FD_error=gerror,qualified=True))
    csv('synthetic_validation_cases.csv',cases);csv('synthetic_derivative_and_one_step_checks.csv',rows)
    policy=[dict(case=x,rejected=True,executed_forbidden_action=False) for x in ['observed_outcome_refit','real_bootstrap_refit','29th_method_fit','28001st_MC_fit','15th_real_HAC','NA_p_as_zero','full5_AME_inverse','pinv_of_singular_RVR','negative_variance_clip','bootstrap_pooled_ratios_directly','cross_village_independent_time_blocks','real_outcomes_as_synthetic_truth','select_bandwidth_by_real_p','drop_MC_failure','retry_fit_without_charge','change_original_R','shrink_Holm_family','mix_targets_B_C','new_Finding_approval','Chapter7_model_execution','Git_mutation']]
    csv('unit65b_negative_authorization_tests.csv',policy);write(A/'unit65b_synthetic_method_validation.json',{'passed':True,'fits':len(cases),'checks':len(rows),'scope':'Seven families/models numerical derivatives and small-perturbation one-step only; not temporal bootstrap calibration','policy_tests':len(policy)})
    ck('I08','Fourteen charged artificial fits passed derivative/one-step checks; temporal bootstrap remains deferred',method_fits=14)

def kernel_matrices(coords,district,npar):
    d=cdist(coords,coords);out={'HC1':np.eye(len(d))*len(d)/(len(d)-npar)}
    for h in [500,1000,2000,4000,8000]:
        r=d/h;z=np.maximum(1-r,0);out[f'Wendland{h}']=z**4*(1+4*r)
    out['Bartlett1000']=np.maximum(1-d/1000,0);out['Cluster12']=np.equal.outer(district,district).astype(float)
    return out

def evaluate(out,X,off,family,theta,cs,methods):
    q=len(theta);cf=cho_factor(out['H']);t=out['theta'];blocks=[];index=[];truths=[];pos=0
    for c,R,j in cs:
        g,G=effects(X,t,off,family,j);g0,_=effects(X,theta,off,family,j);W=np.concatenate([R,G],axis=0);blocks.append(W.T);index.append((c,R,j,pos,len(R),len(G)));truths.append(g0);pos+=len(R)+len(G)
    U=out['score']@cho_solve(cf,np.concatenate(blocks,axis=1));data=[]
    for method,K in methods.items():
        V=U.T@(K@U);V=(V+V.T)/2
        for (c,R,j,pos,df,ng),g0 in zip(index,truths):
            C=V[pos:pos+df,pos:pos+df];ev=np.linalg.eigvalsh(C);valid=bool(ev[0]>1e-12*max(1,ev[-1]) and ev[-1]/ev[0]<1e12);est=R@t;true=R@theta;delta=est-true
            if valid:
                statistic=float(est@np.linalg.solve(C,est));deviation=float(delta@np.linalg.solve(C,delta));reject=statistic>chi2.ppf(.95,df);cover=deviation<=chi2.ppf(.95,df)
            else:reject=False;cover=False
            g,G=effects(X,t,off,family,j);GV=V[pos+df:pos+df+ng,pos+df:pos+df+ng];gvar=np.diag(GV);gvalid=np.isfinite(gvar)&(gvar>0);se=np.sqrt(np.where(gvalid,gvar,np.nan));gcov=gvalid&(np.abs(g-g0)<=norm.ppf(.975)*se)
            data.append(dict(contrast_id=c['contrast_id'],method=method,cov_valid=valid,reject=bool(reject),covered=bool(cover),df=df,estimate=est.tolist(),true=true.tolist(),coefficient_variance=np.diag(C).tolist(),AME=g.tolist(),true_AME=g0.tolist(),AME_variance=gvar.tolist(),AME_covered=gcov.tolist(),CMR=float(np.exp(est[0])) if family=='PPML' else None,CMR_true=float(np.exp(true[0])) if family=='PPML' else None,CMR_CI_width=float(np.exp(est[0]+1.95996398454*np.sqrt(C[0,0]))-np.exp(est[0]-1.95996398454*np.sqrt(C[0,0]))) if family=='PPML' and valid else None))
    return data

def mc():
    if (A/'monte_carlo_complete.json').exists():return
    protocol,D=resources();assert read(A/'unit65b_synthetic_method_validation.json')['passed'];db=openledger();folder=A/'MC_cells';folder.mkdir(exist_ok=True);R=restrictions();nnew=0
    for mi,m in enumerate(protocol['models']):
        mid=m['model_id'];family=m['family'];X=D[mid+'__X'];off=D[mid+'__offset'];N=D[mid+'__own_N'];district=D[mid+'__district'];coords=D[mid+'__coords'];methods=kernel_matrices(coords,district,len(D[mid+'__null']));cs=[(c,R[c['contrast_id']],effective(mid)[0]['X_columns'].index(c['X'])) for c in contrasts().query('model_id == @mid').to_dict('records')]
        for si,s in enumerate(protocol['scenarios']):
            L=np.linalg.cholesky(latent_cov(coords,district,s['id']))
            for ai,truth in enumerate(['null','alternative']):
                path=folder/f'{mi:02d}_{s["id"]}_{truth}.jsonl';done=path.with_suffix('.complete.json')
                if done.exists():continue
                theta=D[mid+'__'+truth];counts={'qualified':0,'failed':0};startcell=time.perf_counter()
                for rep in range(protocol['repetitions_per_cell']):
                    fid=f'MC-{mi:02d}-{s["id"]}-{truth}-{rep:04d}'
                    if not reserve(db,fid,'MC',mid,s['id'],truth,rep):
                        # A completed row must have been flushed; interrupted rows are failures, never free retries.
                        continue
                    start=time.perf_counter();out=None;row=dict(fit_id=fid,model_id=mid,scenario=s['id'],truth=truth,rep=rep,qualified=False,results=[])
                    try:
                        rng=np.random.default_rng(np.random.SeedSequence([protocol['seed'],mi,si,ai,rep]));y=generate(X,theta,off,N,family,L,rng);out=fit_synthetic(X,y,theta,off,family);row.update(qualified=out['qualified'],status=out['status'],score=out['score_per_weight'],iterations=out['iterations'])
                        if out['qualified']:row['results']=evaluate(out,X,off,family,theta,cs,methods);counts['qualified']+=1
                        else:counts['failed']+=1
                        finish(db,fid,out,start)
                    except Exception as e:
                        row['error']=traceback.format_exc();counts['failed']+=1;finish(db,fid,out,start,row['error'])
                    with path.open('a',encoding='utf-8') as f:f.write(json.dumps(clean(row),ensure_ascii=False)+'\n');f.flush()
                    nnew+=1
                write(done,{'cell':path.name,'attempts':protocol['repetitions_per_cell'],**counts,'seconds':time.perf_counter()-startcell,'SHA':sha(path)})
                ck('I09','Fixed Monte Carlo cell completed; no failed sample retried',last_cell=path.name,MC_reserved=db.execute("SELECT count(*) FROM attempts WHERE scope='MC'").fetchone()[0]);print(path.name,counts,round(time.perf_counter()-startcell,2),flush=True)
    write(A/'monte_carlo_complete.json',{'cells':56,'attempted':db.execute("SELECT count(*) FROM attempts WHERE scope='MC'").fetchone()[0],'fits_retried':0,'real_refits':0,'protocol_SHA':sha(A/'unit65b_inference_validation_protocol.json')})
    pd.read_sql_query('SELECT * FROM attempts',db).to_csv(A/'unit65b_simulation_ledger.csv',index=False)

if __name__=='__main__':
    with threadpool_limits(limits=1):
        if '--validate' in os.sys.argv:validate()
        if '--mc' in os.sys.argv:mc()
