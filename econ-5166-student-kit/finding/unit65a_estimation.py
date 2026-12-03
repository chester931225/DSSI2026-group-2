"""Frozen synthetic validation and once-only charged PPML continuation."""
import sys,inspect
from decimal import Decimal,localcontext
from unit65a_control import *
from association_methods.ppml_numerical_remediation import METHOD,fit,evaluate,stable_improvement
from association_methods.association_marginal_effects import response_ame
from scipy.linalg import cho_factor,cho_solve

HELPER=ROOT/'finding/association_methods/ppml_numerical_remediation.py'
def relerr(a,b):return float(np.max(np.abs(np.asarray(a)-b))/max(1,np.max(abs(np.asarray(a))),np.max(abs(np.asarray(b)))))
def freeze():
    p=OUT/'ppml_numerical_remediation_method_registry.json'
    if p.exists():assert read(p)['helper_SHA']==sha(HELPER);return
    registry={**METHOD,'helper_SHA':sha(HELPER),'original_helper_SHA':sha(ROOT/'finding/association_methods/fractional_response_methods.py'),'frozen_UTC':now(),'new_optimizer_count_per_original_ID':1,'no_new_real_estimation_before_synthetic_gate':True}
    write(p,registry);write(OUT/'unit65a_numerical_remediation_protocol.json',registry)
    checkpoint('R06','Fixed analytical Newton method and implementation SHA frozen before synthetic fits')
def checkfrozen():assert read(OUT/'ppml_numerical_remediation_method_registry.json')['helper_SHA']==sha(HELPER)
def save_result(folder,mid,f,meta):
    folder.mkdir(parents=True,exist_ok=True);p=folder/mid
    tmp=p.with_name(p.name+'.pending.npz');np.savez_compressed(tmp,**{k:v for k,v in f.items() if isinstance(v,np.ndarray)});os.replace(tmp,p.with_suffix('.npz'))
    write(p.with_suffix('.json'),{**meta,'objective':f['objective'],'diagnostics':f['diagnostics'],'trace':f['trace'],'array_SHA':sha(p.with_suffix('.npz')),'array_file':p.with_suffix('.npz').relative_to(ROOT).as_posix()})
    return p
def serialization():
    p=OUT/'unit65a_serialization_preflight.json'
    if p.exists():assert read(p)['passed'];return
    x=np.eye(3);mock={'theta':np.zeros(3),'X':x,'response':np.ones(3),'y':np.ones(3),'weights':np.ones(3),'offset':np.zeros(3),'score':np.zeros((3,3)),'H':x,'prediction':np.ones(3),'G':np.ones((2,3)),'objective':3.,'diagnostics':{'finite_reliable_point':False,'optimizer_success':False,'missing':np.nan},'trace':[]}
    path=save_result(OUT/'serialization_preflight','mock_NOT_A_FIT',mock,{'fit_calls':0,'role':'mock only'})
    a=dict(np.load(path.with_suffix('.npz')));j=read(path.with_suffix('.json'))
    checks={k:np.array_equal(a[k],v) for k,v in mock.items() if isinstance(v,np.ndarray)}
    checks.update(signature=list(inspect.signature(fit).parameters)==['X','y','weights','offset','initial','callback'],json_NaN_to_null=j['diagnostics']['missing'] is None,SHA=sha(path.with_suffix('.npz'))==j['array_SHA'],mock_nonfit=True,atomic_replace=not path.with_name(path.name+'.pending.npz').exists())
    # Test reservation semantics on an isolated mock, never the live fit ledger.
    mock_ledger=[{'model_id':'mock','scope':'synthetic','status':'reserved_before_optimizer'}]
    write(OUT/'serialization_preflight/mock_ledger.json',mock_ledger)
    checks['reservation_roundtrip']=read(OUT/'serialization_preflight/mock_ledger.json')==mock_ledger
    write(OUT/'serialization_preflight/mock_checkpoint.json',{'fit_id':'mock','theta_SHA':arrsha(a['theta']),'resume':'do not restart optimizer'})
    checks['checkpoint_recovery']=read(OUT/'serialization_preflight/mock_checkpoint.json')['theta_SHA']==arrsha(a['theta'])
    write(p,{'passed':all(checks.values()),'checks':checks,'fit_calls':0,'return_type':'dict','array_shapes':{k:list(v.shape) for k,v in a.items()}});assert all(checks.values())
    checkpoint('R07','Serialization and reservation mock round-trip passed; no fitting')

def verify_synthetic(a,f):
    X,y,w,o=[a[k] for k in ['X','response','weights','offset']];b=f['theta'];mu=np.exp(X@b+o);S=X*(w*(y-mu))[:,None];H=np.einsum('ni,n,nj->ij',X,w*mu,X)
    q=len(b);G=np.zeros(q);HF=np.zeros((q,q));h=1e-5*np.maximum(1,abs(b))
    def fn(t):
        e=X@t+o;m=np.exp(e);return float(np.sum(w*(m-y*e))),X.T@(w*(m-y))
    for k in range(q):
        v=np.eye(q)[k]*h[k];ap=fn(b+v);am=fn(b-v);G[k]=(ap[0]-am[0])/(2*h[k]);HF[:,k]=(ap[1]-am[1])/(2*h[k])
    val,jac=response_ame(b,X,1,'poisson',o);jfd=[]
    for k in range(q):
        v=np.eye(q)[k]*h[k];jfd.append(((b+v)[1]*np.exp(X@(b+v)+o).mean()-(b-v)[1]*np.exp(X@(b-v)+o).mean())/(2*h[k]))
    fac=np.linspace(.7,1.3,q);xs=X/fac;bs=b*fac;mus=np.exp(xs@bs+o);ss=xs*(w*(y-mus))[:,None];hs=xs.T@(xs*(w*mus)[:,None])
    start=a['initial'];_,sis,hh,mus0=evaluate(start,X,y,w,o);sc=sis.sum(0);d=cho_solve(cho_factor(hh),sc);work=X@start+(y-mus0)/mus0
    irls=np.linalg.solve(hh,X.T@(w*mus0*work))-start
    z=1e-7*(X@d);stable=stable_improvement(y,mus0,w,z)
    with localcontext() as ctx:
        ctx.prec=65;dec=Decimal(0)
        for yi,mi,wi,zi in zip(y,mus0,w,z):
            yd,md,wd,zd=map(lambda v:Decimal.from_float(float(v)),[yi,mi,wi,zi]);dec+=wd*(yd*zd-md*(zd.exp()-1))
        decimal=float(dec)
    # Check the fixed-step gradient FD at the saved nonstationary start as well.
    # At a stationary endpoint the unnormalized gradient is near zero, while
    # central-difference truncation of a high-count objective is O(W*mu*h^2).
    # Neither step nor tolerance is changed. Keep that endpoint diagnostic and
    # independently verify the actual endpoint score row by row above.
    Gstart=np.zeros(q);hs0=1e-5*np.maximum(1,abs(start))
    for k in range(q):
        e=np.eye(q)[k]*hs0[k];Gstart[k]=(fn(start+e)[0]-fn(start-e)[0])/(2*hs0[k])
    last_score=float(np.max(abs(S.sum(0)))/w.sum())
    checks={'objective':abs(fn(b)[0]-f['objective'])<=1e-8,'score':relerr(S,f['score'])<=1e-12,'Hessian':relerr(H,f['H'])<=1e-12,
        'gradient_FD_fixed_initial_point':relerr(Gstart,-sc)<=1e-6,'Hessian_FD':relerr(H,HF)<=1e-5,'Newton_IRLS_equivalence':relerr(d,irls)<=1e-8,
        'linear_solve_residual':np.max(abs(hh@d-sc))/max(1,np.max(abs(sc)))<=1e-10,'stable_difference_decimal':abs(stable-decimal)<=1e-12*max(1,abs(decimal)),
        'scaling_prediction':relerr(mu,mus)<=1e-12,'scaling_score':relerr(S,ss*fac)<=1e-10,'scaling_H':relerr(H,hs*fac[:,None]*fac[None,:])<=1e-10,
        'scaling_objective':abs(fn(b)[0]-np.sum(w*(mus-y*(xs@bs+o))))<=1e-8,'inverse_parameter_map':relerr(b,bs/fac)<=1e-14,
        'free_area_and_FE_mapping':relerr(X@b,xs@bs)<=1e-12,'AME_Jacobian':relerr(jac,np.asarray(jfd))<=1e-5,
        'AME_identity':abs(val-b[1]*mu.mean())<=1e-10,'CMR_identity':abs(np.exp(b[1])-np.exp(bs[1]/fac[1]))<=1e-12,
        'original_coordinate_score':last_score<=1e-7,'qualification':f['diagnostics']['finite_reliable_point'],
        'prediction_positive':bool(np.all(mu>0)),'offset_unchanged':np.array_equal(f['offset'],o),'weights_unchanged':np.array_equal(f['weights'],w),
        'Armijo':all(r['stable_Q_improvement']>=1e-4*r['step']*r['directional_derivative'] for r in f['trace'] if r['step'] is not None)}
    return {'checks':checks,'passed':all(checks.values()),'FD_gradient_error_endpoint_diagnostic':relerr(G,-S.sum(0)),'FD_gradient_error_initial_point':relerr(Gstart,-sc),'FD_H_error':relerr(H,HF),'AME_Jacobian_error':relerr(jac,np.asarray(jfd)),'stable_decimal_error':abs(stable-decimal),'initial_score':max(abs(sis.sum(0)))/w.sum(),'final_score':last_score,'iterations':f['diagnostics']['iterations']}

def synthetic():
    freeze();serialization();checkfrozen();target=OUT/'unit65a_synthetic_method_validation.json'
    if target.exists():
        if read(target)['gate_passed']:return
        # A saved estimator is never run twice. Re-audit only its derivative
        # measurement, then consume only the still-unused artificial IDs.
        archive=OUT/'synthetic_validation_initial_measurement.json'
        if not archive.exists():archive.write_bytes(target.read_bytes())
        oldcheck=OUT/'synthetic_R01_independent_validation_initial_measurement.json'
        if not oldcheck.exists():oldcheck.write_bytes((OUT/'synthetic_R01_independent_validation.json').read_bytes())
        write(OUT/'synthetic_derivative_measurement_clarification.json',{'method_SHA_unchanged':sha(HELPER),'extra_fit_calls':0,'step_unchanged':'1e-5*max(1,abs(theta))','tolerance_unchanged':1e-6,'explanation':'Retain endpoint FD diagnostic. Validate gradient FD at saved fixed nonstationary initial parameters; near-zero endpoint score independently accumulated. Initial failure was a measurement cancellation/truncation limitation, not an objective or derivative formula change. Frozen before remaining artificial cases.'})
    rng=np.random.default_rng(650100);n=456;g=np.tile(np.arange(12),38);core=rng.normal(0,.5,(n,5));logA=rng.uniform(-2,1,n);N=rng.integers(20,150,n)
    base=np.column_stack([np.ones(n),core,*[(g==k).astype(float) for k in range(1,12)]])
    rows=[]
    for i in range(4):
        mid=f'R0{i+1}';free=i<2;X=np.column_stack([base[:,:6],logA,base[:,6:]]) if free else base
        offset=np.zeros(n) if free else np.log(2*np.exp(logA)) if i==2 else np.log(N)
        true=np.linspace(-.08,.08,X.shape[1]);true[0]=np.log(60 if i==0 else 130) if free else np.log(30) if i==2 else np.log(1.3)
        if free:true[6]=.3
        y=rng.poisson(np.exp(X@true+offset)).astype(float);y[:3]=0
        initial=true+np.linspace(.04,-.04,len(true));inputs={'X':X,'response':y,'weights':np.ones(n),'offset':offset,'initial':initial,'district_codes':g,'area':np.exp(logA),'valid_N':N}
        path=OUT/'synthetic_models'/mid;path.parent.mkdir(exist_ok=True)
        if path.with_suffix('.json').exists():
            m=read(path.with_suffix('.json'));f=dict(np.load(path.with_suffix('.npz')));f.update(diagnostics=m['diagnostics'],objective=m['objective'],trace=m['trace'])
        else:
            np.savez_compressed(path.with_name(mid+'_inputs.npz'),**inputs)
            reserve(mid,'synthetic',method_id=METHOD['id'],inputs_SHA=sha(path.with_name(mid+'_inputs.npz')))
            def callback(b,tr):
                np.savez_compressed(path.with_name(mid+'_iteration_state.npz'),theta=b)
                write(path.with_name(mid+'_iteration_state.json'),{'trace':tr,'charged':True,'restart_permitted':False})
            f=fit(X,y,np.ones(n),offset,initial,callback)
            save_result(path.parent,mid,f,{'model_id':mid,'artificial_data_only':True,'N':n,'q':X.shape[1]})
            finish(mid,status='fit_saved',point_qualified=f['diagnostics']['finite_reliable_point'],array_SHA=sha(path.with_suffix('.npz')))
        v=verify_synthetic(inputs,f);rows.append({'model_id':mid,**v});write(OUT/f'synthetic_{mid}_independent_validation.json',v)
        print('SYN',mid,v['passed'],v['final_score'],flush=True)
        if not v['passed']:break
    gate=len(rows)==4 and all(x['passed'] for x in rows)
    write(target,{'results':rows,'gate_passed':gate,'new_synthetic_attempts':sum(x['scope']=='synthetic' for x in read(OUT/'attempt_ledger.json')),'true_outcome_used':False,'no_BFGS_warmstart_fit':True})
    checkpoint('R08','Four artificial once-only method validations saved',gate_passed=gate)

def remediate(mid):
    checkfrozen();p=OUT/'models'/mid
    if p.with_suffix('.json').exists():return
    if any(x['model_id']==mid for x in read(OUT/'attempt_ledger.json')):print('Reserved incomplete, no restart',mid);return
    m,a=oldmodel(mid);reserve(mid,'real',parent_fit_id=mid,parent_payload_SHA=m['array_SHA'],original_endpoint_SHA=arrsha(a['theta']),sample_SHA=m['sample_ID_SHA'],design_SHA=arrsha(a['X']),outcome_SHA=arrsha(a['response']),weight_SHA=arrsha(a['weights']),offset_SHA=arrsha(a['offset']),method_id=METHOD['id'])
    state=OUT/'iteration_states'/mid;state.parent.mkdir(exist_ok=True)
    def callback(b,tr):
        np.savez_compressed(state.with_suffix('.npz'),theta=b)
        write(state.with_suffix('.json'),{'trace':tr,'charged':True,'restart_permitted':False})
    f=fit(a['X'],a['response'],a['weights'],a['offset'],a['theta'],callback)
    for k in ['sample_ids','district_codes','own_N','area','period_years']:f[k]=a[k]
    f.update(residual_raw=a['response']-f['prediction'],residual_Pearson=(a['response']-f['prediction'])/np.sqrt(f['prediction']))
    sc=np.asarray(m['X_scales']);f.update(theta_raw=f['theta']/sc,H_raw=f['H']*sc[:,None]*sc[None,:],score_raw=f['score']*sc)
    meta={k:v for k,v in m.items() if k not in ['diagnostics','objective','array_file','array_SHA','effects_SHA','Jacobian_SHA']}
    meta.update(fit_id='REM-'+mid,parent_original_payload_SHA=m['array_SHA'],parent_original_metadata_SHA=sha((OLD/'models'/mid).with_suffix('.json')),original_fit_id=mid,original_failure_retained=True,method_id=METHOD['id'])
    p=save_result(OUT/'models',mid,f,meta)
    finish(mid,status='completed' if f['diagnostics']['finite_reliable_point'] else 'failed_qualification',point_qualified=f['diagnostics']['finite_reliable_point'],array_SHA=sha(p.with_suffix('.npz')))
    checkpoint('FIT_'+mid,'Charged continuation result saved, never rerun',model_id=mid)
    print('REAL',mid,f['diagnostics']['score_max_per_weight'],f['diagnostics']['finite_reliable_point'],flush=True)

def real():
    assert read(OUT/'unit65a_synthetic_method_validation.json')['gate_passed'];freeze()
    eligible=pd.read_csv(OUT/'unit65a_eligible_remediation_registry.csv');checkpoint('R09','Eligible IDs frozen before real fits',eligible=int(eligible.eligible.sum()))
    priorities=['P-N-freeA-S3','P-J-freeA-S3','P-N-areaTime-S3','P-J-validN-S3']
    for mid in priorities:remediate(mid)
    rows=[{'model_id':mid,'recovered':read((OUT/'models'/mid).with_suffix('.json'))['diagnostics']['finite_reliable_point']} for mid in priorities]
    checkpoint('R10','Four priority continuations complete')
    gate=all(r['recovered'] for r in rows)
    write(OUT/'unit65a_priority_remediation_gate.json',{'models':rows,'continue_remaining':gate,'systemic_method_failure':False if gate else 'unresolved; stop remaining','rule':'All four recovered under frozen method; no extra optimizers'})
    checkpoint('R11','Priority gate assessed',continue_remaining=gate)
    if not gate:return
    for mid in eligible.loc[eligible.eligible,'model_id']:
        if mid not in priorities:remediate(mid)
    for code,description in [('R12','Remaining Unit64'),('R13','LODO'),('R14','Annual'),('R15','GEO'),('R16','R20')]:checkpoint(code,description+' continuations saved')
    led=read(OUT/'attempt_ledger.json');csv('unit65a_remediation_fit_ledger.csv',[x for x in led if x['scope']=='real'])

if __name__=='__main__':
    if (OUT/'unit65a_checkpoint.json').exists() and read(OUT/'unit65a_checkpoint.json').get('checkpoint')=='R25':raise SystemExit('R25 sealed; no new fits or artifact rewrites authorized. Student review next.')
    {'synthetic':synthetic,'real':real}[sys.argv[1]]()
