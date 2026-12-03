"""Single-attempt fixed-registry estimation and fully saved score/Hessian states.

Review/render entrypoints never invoke this command implicitly.
"""
import sys, traceback, copy
import numpy as np
import pandas as pd
from scipy.special import expit, softmax
from chapter6_batch_control import *
from chapter6_batch_data import *
from association_methods.fractional_response_methods import fit_response, components as rc, diagnostics
from association_methods.multivariate_fractional_methods import fit_composition, components as cc, predict as cp
from association_methods.association_marginal_effects import response_ame, composition_ame, delta
from association_methods.spatial_score_covariance import sandwich, covariance_diagnostics

def normalized(a,b):return float(np.max(np.abs(a-b))/max(1,np.max(abs(a)),np.max(abs(b))))
def model_path(mid,synthetic=False):return OUT/('synthetic_models' if synthetic else 'models')/mid
def load_model(mid):
    p=model_path(mid);return read(p.with_suffix('.json')),dict(np.load(p.with_suffix('.npz'),allow_pickle=False))
def save_fit(mid,result,meta,arrays=None,synthetic=False):
    p=model_path(mid,synthetic);p.parent.mkdir(parents=True,exist_ok=True)
    numeric={k:v for k,v in result.items() if isinstance(v,np.ndarray)}
    numeric.update(arrays or {});np.savez_compressed(p.with_suffix('.npz'),**numeric)
    write(p.with_suffix('.json'),{**meta,'diagnostics':result['diagnostics'],'objective':result['objective'],
       'array_file':str(p.with_suffix('.npz').relative_to(ROOT)),'array_SHA':sha(p.with_suffix('.npz'))})
    finish_attempt(mid,status='completed' if result['diagnostics']['finite_reliable_point'] else 'failed_qualification',
       diagnostics=result['diagnostics'],array_SHA=sha(p.with_suffix('.npz')),metadata_SHA=sha(p.with_suffix('.json')))

def synthetic():
    assert read(OUT/'additional_synthetic_budget_approval.json')['additional_attempts_authorized']==8
    final=OUT/'high_dimensional_synthetic_validation_recovery.json'
    if final.exists():print('Synthetic validation already saved; no refits');return
    rng=np.random.default_rng(61300);n=456;group=np.tile(np.arange(12),38)
    raw=rng.normal(size=(n,6));X=np.column_stack([np.ones(n),raw[:,:5],*[(group==c).astype(float) for c in range(1,12)]])
    N=rng.integers(50,151,size=n);Xextra=np.column_stack([X,raw[:,5]])
    configurations=[('HD-F17','fractional',X,2,0,False,False),('HD-F18','fractional',Xextra,2,0,False,False),
      ('HD-T5-E','composition',X,5,1,False,False),('HD-T5-W','composition',X,5,1,True,False),
      ('HD-C4-E','composition',X,4,3,False,False),('HD-C4-W','composition',X,4,3,True,False),
      ('HD-PPML-freeA18','poisson',Xextra,1,0,False,False),('HD-PPML-offset17','poisson',X,1,0,False,True)]
    rows=[]
    for mid,kind,x,J,ref,weighted,use_offset in configurations:
        mid=mid+'-R2'
        w=N.astype(float) if weighted else np.ones(n)
        if kind=='composition':
            B=rng.normal(scale=.1,size=(J,x.shape[1]));B[ref]=0
            prob=softmax(x@B.T,axis=1);counts=np.array([rng.multinomial(int(N[i]),prob[i]) for i in range(n)])
            y=counts/N[:,None];offset=np.zeros(n)
        elif kind=='fractional':
            b=rng.normal(scale=.1,size=x.shape[1]);b[0]=-.5;y=rng.binomial(N,expit(x@b))/N;y[:2]=[0,1];offset=np.zeros(n)
        else:
            b=rng.normal(scale=.08,size=x.shape[1]);b[0]=2;offset=np.log(rng.uniform(.5,2,n)) if use_offset else np.zeros(n)
            y=rng.poisson(np.exp(x@b+offset))
        existing=model_path(mid,True).with_suffix('.json')
        if existing.exists():
            meta=read(existing);rows.append(meta['validation']);continue
        raw_path=model_path(mid,True);raw_path.parent.mkdir(parents=True,exist_ok=True)
        cached=raw_path.with_name(raw_path.name+'_prevalidation.npz')
        if not cached.exists():
            np.savez_compressed(raw_path.with_name(raw_path.name+'_inputs.npz'),X=x,response=y,weights=w,offset=offset)
            start_attempt(mid,'synthetic',{'kind':kind,'n':n,'q':x.shape[1],'categories':J,'reference':ref,'weighted':weighted},sha(raw_path.with_name(raw_path.name+'_inputs.npz')))
        try:
            if cached.exists():
                f=dict(np.load(cached));saved=read(raw_path.with_name(raw_path.name+'_prevalidation.json'))
                f.update(diagnostics=saved['diagnostics'],objective=saved['objective'],J=J,reference=ref)
            else:
                f=fit_composition(x,y,w,reference=ref) if kind=='composition' else fit_response(x,y,w,kind,offset)
            # Checkpoint fitted arrays immediately. Validation/reporting failures must
            # never discard an optimizer result or require a duplicate fit.
            raw_path=model_path(mid,True);raw_path.parent.mkdir(parents=True,exist_ok=True)
            raw_arrays={k:v for k,v in f.items() if isinstance(v,np.ndarray)}
            raw_arrays.update(offset=offset,response=y)
            np.savez_compressed(raw_path.with_name(raw_path.name+'_prevalidation.npz'),**raw_arrays)
            write(raw_path.with_name(raw_path.name+'_prevalidation.json'),{'diagnostics':f['diagnostics'],
                  'objective':f['objective'],'kind':kind,'J':J,'reference':ref,
                  'status':'fit saved before validation','optimizer_attempt_already_charged':True})
            theta=f['theta'];fn=(lambda t:cc(t,x,y,w,ref)) if kind=='composition' else (lambda t:rc(t,x,y,w,kind,offset))
            obj,g,H,S,pred=fn(theta);steps=1e-5*np.maximum(1,abs(theta));G=np.empty_like(g);HF=np.empty_like(H)
            for k,h in enumerate(steps):
                e=np.eye(len(theta))[k]*h;ap=fn(theta+e);am=fn(theta-e)
                G[k]=(ap[0]-am[0])/(2*h);HF[:,k]=(ap[1]-am[1])/(2*h)
            # Independent score/bread accumulation by row and category blocks.
            if kind=='composition':
                active=[j for j in range(J) if j!=ref];si=np.hstack([x*(w*(y[:,j]-pred[:,j]))[:,None] for j in active]);Hi=np.zeros_like(H)
                for j,c in enumerate(active):
                    for l,d in enumerate(active):
                        z=w*pred[:,c]*((c==d)-pred[:,d]);Hi[j*x.shape[1]:(j+1)*x.shape[1],l*x.shape[1]:(l+1)*x.shape[1]]=x.T@(x*z[:,None])
                value,jac=composition_ame(theta,x,J,ref,1)
                ame_fn=lambda t:composition_ame(t,x,J,ref,1)[0]
            else:
                si=x*(w*(y-pred))[:,None];curv=w*(pred*(1-pred) if kind=='fractional' else pred)
                Hi=x.T@(x*curv[:,None]);value,jac=response_ame(theta,x,1,kind,offset)
                ame_fn=lambda t:response_ame(t,x,1,kind,offset)[0]
            jfd=np.column_stack([(np.atleast_1d(ame_fn(theta+np.eye(len(theta))[k]*h))-np.atleast_1d(ame_fn(theta-np.eye(len(theta))[k]*h)))/(2*h) for k,h in enumerate(steps)])
            covariance_result=sandwich(S,H);V=covariance_result['covariance'];vd=covariance_result['diagnostics']
            dj=delta(jac,V);Hiinv=np.linalg.solve(Hi,np.eye(len(theta)));Vi=Hiinv@(si.T@si)@Hiinv.T
            factors=np.linspace(.8,1.2,x.shape[1]);xz=x/factors
            thz=theta*np.tile(factors,J-1) if kind=='composition' else theta*factors
            pz=cp(thz,xz,J,ref) if kind=='composition' else (expit(xz@thz) if kind=='fractional' else np.exp(xz@thz+offset))
            checks={'parameter_dimension':len(theta)==x.shape[1]*(J-1 if kind=='composition' else 1),
              'full_design_rank':np.linalg.matrix_rank(x)==x.shape[1],
              'gradient_FD':normalized(g,G)<=1e-6,'Hessian_FD_all_blocks':normalized(H,HF)<=1e-5,
              'independent_score':normalized(S,si)<=1e-6,'independent_H_all_blocks':normalized(H,Hi)<=1e-5,
              'AME_Jacobian_FD':normalized(np.atleast_2d(jac),jfd)<=1e-5,
              'covariance_independent':normalized(V,Vi)<=1e-8,
              'Delta_full_cross_blocks':normalized(np.atleast_2d(dj),np.atleast_2d(jac)@Vi@np.atleast_2d(jac).T)<=1e-8,
              'scale_invariance_no_new_fit':normalized(pred,pz)<=1e-5,
              'finite_predictions':bool(np.isfinite(pred).all()),'reliable_stationary_curvature':f['diagnostics']['finite_reliable_point']}
            if kind in ['fractional','composition']:checks['prediction_range']=bool(np.all((pred>=0)&(pred<=1)))
            if kind=='composition':checks.update(simplex=np.max(abs(pred.sum(1)-1))<=1e-10,AME_sum_zero=np.max(abs(np.sum(value)))<=1e-10)
            status='Pass' if all(checks.values()) and f['diagnostics']['optimizer_success'] else 'Qualified pass' if all(checks.values()) else 'Failed'
            row={'model_id':mid,'kind':kind,'n':n,'design_columns':x.shape[1],'parameters':len(theta),'status':status,
                'checks':checks,'gradient_FD_error':normalized(g,G),'H_FD_error':normalized(H,HF),
                'AME_Jac_FD_error':normalized(np.atleast_2d(jac),jfd),'diagnostics':f['diagnostics'],
                'qualification':'Optimizer flag retained; stationary positive curvature accepted only under frozen Unit61 criteria; artificial arithmetic, not Taipei inference coverage'}
            save_fit(mid,f,{'validation':row},synthetic=True);rows.append(row);print(mid,status,flush=True)
        except Exception as e:
            finish_attempt(mid,status='failed_exception',error=repr(e));rows.append({'model_id':mid,'kind':kind,'status':'Failed','error':repr(e)})
            print(traceback.format_exc(),flush=True)
            raise  # Do not consume further attempts on a reporting defect.
    # Nonfit rejection/limiting examples, not additional initialization attempts.
    rejects=[]
    for name,fn in [('rank',lambda:rc(np.zeros(17),X*0,np.zeros(n))),
                    ('illegal_fraction',lambda:rc(np.zeros(17),X,np.full(n,1.1))),
                    ('absent_category',lambda:cc(np.zeros(68),X,np.tile([1,0,0,0,0],(n,1)),reference=1))]:
        try:fn();rejects.append({'case':name,'rejected':False})
        except ValueError:rejects.append({'case':name,'rejected':True})
    sep=diagnostics(np.full(17,26.),np.eye(17),np.zeros(17),456,True)
    rejects.append({'case':'large_parameter_not_reliable','rejected':not sep['finite_reliable_point']})
    write(final,{'results':rows,'nonfit_rejection_cases':rejects,'new_synthetic_attempts':balance()['attempts']['synthetic'],
      'gates':{kind:all(x['status'] in ['Pass','Qualified pass'] for x in rows if x['kind']==kind) for kind in ['fractional','composition','poisson']},
      'no_tolerance_relaxation':True,'new_optimizers':False,'true_Taipei_data_used':False})
    checkpoint('B05','Eight high-dimensional synthetic attempts saved; method-specific gates',gates=read(final)['gates'])

def effects(f,meta,d,N):
    rows=[];jacobians=[];beta=f['theta'];X=f['X'];composition=meta['family']=='composition';kind='poisson' if meta['family']=='PPML' else 'ols' if meta['family']=='OLS' else 'fractional'
    for k,var in enumerate(meta['X_columns']):
        if k==0 or var.startswith('district_'):continue
        v,g=composition_ame(beta,X,f['J'],f['reference'],k) if composition else response_ame(beta,X,k,kind,f.get('offset'))
        vn,gn=composition_ame(beta,X,f['J'],f['reference'],k,average_weights=N) if composition else response_ame(beta,X,k,kind,f.get('offset'),average_weights=N)
        # One fixed increment on computational X equals the registered display increment.
        xp=X.copy();xp[:,k]+=1
        pp=cp(beta,xp,f['J'],f['reference']) if composition else expit(xp@beta) if kind=='fractional' else xp@beta if kind=='ols' else np.exp(xp@beta+f['offset'])
        change=np.mean(pp-f['prediction'],axis=0)
        city_out=int(np.sum(xp[:,k]>X[:,k].max()));within_out=sum(int(np.sum(xp[d.population_district_code==c,k]>X[d.population_district_code==c,k].max())) for c in meta['districts'])
        for j,(val,denval,fc) in enumerate(zip(np.atleast_1d(v),np.atleast_1d(vn),np.atleast_1d(change))):
            factor=100 if composition or kind=='fractional' or meta['outcome'].endswith('_ratio') and meta['outcome']!='mean_injuries_per_accident' else 1
            gg=np.atleast_2d(g)[j]*factor
            row={'model_id':meta['model_id'],'unit':meta['unit'],'role':meta['role'],'outcome':meta['outcome'],
              'variable':var,'increment':meta['X_scales'][k],'component':j if composition else None,'N':meta['N'],
              'AME':float(val*factor),'denominator_average_AME':None if kind=='poisson' else float(denval*factor),
              'denominator_average_AME_applicable':kind!='poisson',
              'finite_change':float(fc*factor),'effect_unit':'pp per increment' if factor==100 else 'expected count per increment' if kind=='poisson' else 'outcome units per increment',
              'CMR':float(np.exp(beta[k])) if kind=='poisson' else None,
              'CMR_percent':float(100*np.expm1(beta[k])) if kind=='poisson' else None,
              'beta_increment':float(beta[k]) if not composition else None,
              'finite_change_outside_city_support_N':city_out,'finite_change_outside_district_support_N':within_out,
              'SE':None,'CI_low':None,'CI_high':None,'p_value':None,'formal_inference_admissible':False}
            if meta['offset']!='none' and kind=='poisson':
                row['model_implied_rate_AME']=float(beta[k]*np.exp(X@beta).mean())
                row['rate_target']='injuries per valid accident' if 'injuries_valid' in meta['offset'] else 'observed accidents per year per fixed km2'
            rows.append(row);jacobians.append(gg)
    return rows,np.array(jacobians)

def run_model(spec):
    mid=spec['model_id'];path=model_path(mid)
    if path.with_suffix('.json').exists():
        m=read(path.with_suffix('.json'));assert sha(path.with_suffix('.npz'))==m['array_SHA'];print('REUSE',mid,flush=True);return
    ledger=read(OUT/'fit_attempt_ledger.json')
    if any(x['model_id']==mid for x in ledger):
        print('NO RETRY existing charged incomplete/failed attempt',mid,flush=True);return
    try:
        d,X,y,N,w,o,meta=model_data(spec)
        kind='composition' if spec['family']=='composition' else 'poisson' if spec['family']=='PPML' else 'ols' if spec['family']=='OLS' else 'fractional'
        gate=read(OUT/'high_dimensional_synthetic_validation_recovery.json')['gates']
        if not gate['fractional' if kind=='ols' else kind]:raise ValueError('Method-specific high-dimensional synthetic gate blocked')
        if np.linalg.matrix_rank(X)<X.shape[1]:raise ValueError('Rank deficient; no automatic deletion')
        if kind=='composition' and np.any(y.sum(0)==0):raise ValueError('Absent full category')
    except Exception as e:
        write(OUT/'blocked_models'/f'{mid}.json',{'model_id':mid,'status':'Blocked before optimizer','reason':repr(e),'attempt_charged':False});print('BLOCKED',mid,str(e),flush=True);return
    budget=spec.get('budget','core');start_attempt(mid,budget,spec,meta['sample_ID_SHA'])
    try:
        f=fit_composition(X,y,w,meta['reference_category']) if kind=='composition' else fit_response(X,y,w,kind,o)
        # Save the expensive fit before any supplementary arithmetic.
        arrays={'sample_ids':d.village_id.to_numpy(str),'district_codes':d.population_district_code.to_numpy(str),
            'own_N':N,'offset':o,'response':y,'area':d.fixed_village_area_km2.to_numpy(float),
            'period_years':d.period_years.to_numpy(float),'residual_raw':y-f['prediction']}
        if kind=='poisson':arrays['residual_Pearson']=(y-f['prediction'])/np.sqrt(f['prediction'])
        if kind=='poisson':
            meta.update(denominator_total=None,own_denominator_min=None,
              own_N_saved_role='Unit working-weight placeholder, not binomial trials or valid accident N',denominator_average_AME_applicable=False)
            if meta['offset']!='none':
                den=d.injuries_valid_accident_count.to_numpy(float) if 'injuries_valid' in meta['offset'] else (d.period_years*d.fixed_village_area_km2).to_numpy(float)
                meta.update(offset_denominator_sum=float(den.sum()),offset_denominator_min=float(den.min()),
                            offset_denominator_units='valid accident records' if 'injuries_valid' in meta['offset'] else 'km2-years')
        scale=np.tile(meta['X_scales'],f['J']-1) if kind=='composition' else np.array(meta['X_scales'])
        arrays.update(theta_raw=f['theta']/scale,H_raw=f['H']*scale[:,None]*scale[None,:],score_raw=f['score']*scale)
        save_fit(mid,f,meta,arrays)
        row,jac=effects(f,meta,d,N)
        pd.DataFrame(row).to_csv(path.with_name(path.name+'_effects.csv'),index=False)
        np.savez_compressed(path.with_name(path.name+'_effect_Jacobians.npz'),G=jac)
        sample=pd.DataFrame({'village_id':d.village_id,'district_code':d.population_district_code,'own_N':N,'objective_weight':w,
                     'offset':o,'fixed_area_km2':d.fixed_village_area_km2})
        if kind=='poisson':
            sample=sample.rename(columns={'own_N':'unit_working_weight_placeholder'});sample['period_years']=d.period_years.to_numpy()
            sample['injuries_valid_accident_count_source']=d.injuries_valid_accident_count.to_numpy()
            if meta['offset']!='none':sample['actual_offset_denominator_source']=den
        sample.to_csv(path.with_name(path.name+'_sample.csv'),index=False)
        meta_saved=read(path.with_suffix('.json'));meta_saved['effects_SHA']=sha(path.with_name(path.name+'_effects.csv'));meta_saved['Jacobian_SHA']=sha(path.with_name(path.name+'_effect_Jacobians.npz'))
        write(path.with_suffix('.json'),meta_saved)
        finish_attempt(mid,status='completed' if f['diagnostics']['finite_reliable_point'] else 'failed_qualification',metadata_SHA=sha(path.with_suffix('.json')))
        checkpoint('MODEL_'+mid,'Exact model attempt saved',model_id=mid,fit_status=f['diagnostics'])
        print(mid,len(d),meta['parameters'],f['diagnostics']['finite_reliable_point'],f['diagnostics']['score_max_per_weight'],flush=True)
    except Exception as e:
        finish_attempt(mid,status='failed_exception',error=repr(e),traceback=traceback.format_exc());print(traceback.format_exc(),flush=True)

def run_unit(unit):
    if unit=='6.4':assert read(OUT/'unit63_technical_gate.json')['continue_authorized'],'Unit63 gate must be sealed before Unit64'
    if unit=='6.5':assert read(OUT/'unit64_technical_gate.json')['continue_authorized'],'Unit64 gate must be sealed before Unit65'
    for spec in specs():
        if spec['unit']==unit:run_model(spec)
    summary=[]
    for s in specs():
        if s['unit']!=unit:continue
        p=model_path(s['model_id']).with_suffix('.json')
        summary.append(read(p) if p.exists() else read(OUT/'blocked_models'/f"{s['model_id']}.json") if (OUT/'blocked_models'/f"{s['model_id']}.json").exists() else {'model_id':s['model_id'],'status':'charged incomplete; no retry'})
    write(OUT/f'unit{unit.replace(".","")}_model_status.json',summary)
    all_effects=[pd.read_csv(model_path(s['model_id']).with_name(s['model_id']+'_effects.csv')) for s in specs() if s['unit']==unit and model_path(s['model_id']).with_name(s['model_id']+'_effects.csv').exists()]
    if all_effects:pd.concat(all_effects,ignore_index=True).to_csv(OUT/f'unit{unit.replace(".","")}_effects.csv',index=False)
    print('UNIT DONE',unit,balance(),flush=True)

if __name__=='__main__':
    if (OUT/'latest_checkpoint.json').exists() and read(OUT/'latest_checkpoint.json').get('checkpoint')=='B27':
        raise SystemExit('B27 Final Handoff: STOP. No new fits or Chapter7 authorized.')
    if sys.argv[1]=='synthetic':synthetic()
    else:run_unit(sys.argv[1])
