"""Single frozen temporal multiplier qualification; all artificial optimizers charged."""
from chapter7_batch3_temporal import *
from association_methods.ppml_numerical_remediation import fit as original_fit,stable_improvement
from scipy.stats import norm
import time,sys
F=I/'artificial_fits';S=I/'MC_replicates'
def resources():
 p=read(I/'chapter7_temporal_inference_frozen_protocol.json');b=read(I/'chapter7_temporal_inference_protocol_binding.json');assert sha(I/'chapter7_temporal_inference_frozen_protocol.json')==b['protocol_SHA'];assert sha(ROOT/'finding/chapter7_batch3_temporal.py')==b['preparation_script_SHA'];a=dict(np.load(D/'temporal_score_inputs.npz',allow_pickle=False));return p,a
def charged(fid,kind,X,y,initial,delta=None):
 F.mkdir(exist_ok=True);meta=F/(fid+'.json');arr=F/(fid+'.npz')
 if meta.exists():
  m=read(meta)
  if m['status']!='finished':raise RuntimeError('Reserved optimizer has no finalized result; do not retry '+fid)
  if not m['qualified']:return None
  assert sha(arr)==m['array_SHA'];return dict(np.load(arr,allow_pickle=False))
 count=sum(read(p)['kind']==kind for p in F.glob('*.json'));assert count<(8 if kind=='small_method' else 2000)
 save(fid+'.json',{'fit_id':fid,'kind':kind,'status':'reserved','UTC':now(),'optimizer':'Original PPML-DampedNewton' if delta is None else 'Explicit nonlinear perturbed estimating equation; not count-data refit','delta_supplied':delta is not None},F)
 try:
  if delta is None:r=original_fit(X,y,np.ones(456),np.zeros(456),initial);theta=r['theta'];mu=r['prediction'];H=r['H'];score=X.T@(y-mu);passed=r['diagnostics']['finite_reliable_point'];iterations=r['diagnostics']['iterations']
  else:
   theta=initial.copy();passed=False
   for iterations in range(51):
    mu=np.exp(X@theta);H=X.T@(X*mu[:,None]);score=X.T@(y-mu)+delta;ev=np.linalg.eigvalsh(H/456)
    if max(abs(score))/456<=1e-7 and ev.min()>1e-10 and ev.max()/ev.min()<1e12 and max(abs(theta))<=25:passed=True;break
    if iterations==50 or ev.min()<=1e-10 or ev.max()/ev.min()>=1e12:break
    direction=cho_solve(cho_factor(H),score);sd=score@direction
    if sd<=0:break
    for j in range(26):
     alpha=.5**j;step=alpha*direction;change=stable_improvement(y,mu,np.ones(456),X@step)+delta@step
     if np.isfinite(change) and change>=1e-4*alpha*sd and max(abs(theta+step))<=25:theta+=step;break
    else:break
  np.savez_compressed(arr,theta=theta,mu=mu,H=H,score=score,initial=initial,y=y,delta=np.zeros(19) if delta is None else delta)
  save(fid+'.json',{'fit_id':fid,'kind':kind,'status':'finished','qualified':bool(passed),'iterations':iterations,'score_per456':float(max(abs(score))/456),'array_SHA':sha(arr),'UTC':now(),'delta_supplied':delta is not None},F);return dict(np.load(arr,allow_pickle=False)) if passed else None
 except Exception as e:
  save(fid+'.json',{'fit_id':fid,'kind':kind,'status':'finished','qualified':False,'error':repr(e),'UTC':now()},F);return None
def ar(rng,phi,shape):
 z=np.empty(shape);z[0]=rng.normal(size=shape[1:])
 for t in range(1,T):z[t]=phi*z[t-1]+np.sqrt(1-phi**2)*rng.normal(size=shape[1:])
 return z
def generate(seed,spec,a):
 rng=np.random.default_rng(seed);X=a['X'];theta=a['theta'][0].copy();theta[[4,6]]=0.;base=np.exp(X@theta);theta[0]+=np.log(44212/base.sum());base=np.exp(X@theta);parts=np.array([26899,17298,15])/44212
 dates,Z,q=calendar();wday=dates.dayofweek.to_numpy();v=np.array([.1,.08,.04,.02,.04,-.12,-.16])[wday];v-=v.mean();g=1+spec['calendar_amplitude']*v/.16+.08*Z[:,-2]+.04*(Z[:,7]-Z[:,7].mean());g/=g.mean();assert g.min()>0 and np.isclose(g.sum(),T)
 globalz=ar(rng,spec['phi'],(T,));regional=ar(rng,spec['regional_phi'],(T,12));district=a['X'][:,8:].argmax(1)+1;district[np.all(a['X'][:,8:]==0,axis=1)]=0
 zrd=(X[:,4]-X[:,4].mean())/X[:,4].std();zjf=(X[:,6]-X[:,6].mean())/X[:,6].std();loading=.7+.45*np.tanh(zrd+zjf);rl=.6+.35*np.tanh(X[:,1]-X[:,1].mean());regime=np.where(np.arange(T)>=365,1.7,1.) if spec['regime_variance'] else np.ones(T)
 Y=[]
 for k,cat in enumerate([1.2,.8,1.]):
  gs=spec['sigma']*regime[:,None]*loading[None,:]*cat;rs=spec['regional_sigma']*regime[:,None]*rl[None,:];shock=np.exp(gs*globalz[:,None]-.5*gs**2+rs*regional[:,district]-.5*rs**2);lam=g[:,None]*base[None,:]*parts[k]/T*shock;assert np.isfinite(lam).all() and lam.min()>=0;Y.append(rng.poisson(lam))
 Y=np.stack(Y);out=np.stack([Y.sum(0),Y[0],Y[1],Y[2]]);truth=np.stack([theta.copy(),theta.copy(),theta.copy()]);truth[1,0]+=np.log(parts[0]);truth[2,0]+=np.log(parts[1]);assert np.array_equal(out[0],out[1]+out[2]+out[3]);return out,truth
def examine(Y,results,a,rng):
 X=a['X'];_,_,q=calendar();mu=[r['mu'] for r in results];h=[Y[k]@X for k in range(3)];H,s,f=influences(X,mu,h,q);xi=multipliers(rng);draws=xi@f;psi=contrasts([r['theta'] for r in results]);critical=np.quantile(abs(draws),.95,axis=0,method='linear');p=(1+(abs(draws)>=abs(psi)).sum(0))/(B+1);return dict(H=np.stack(H),s=np.stack(s),f=f,xi=xi,draws=draws,psi=psi,critical=critical,p=p)
def small():
 if (I/'chapter7_temporal_small_method_validation.json').exists():return
 p,a=resources();binding={'UTC':now(),'simulation_script_SHA':sha(__file__),'original_solver_SHA':sha(ROOT/'finding/association_methods/ppml_numerical_remediation.py'),'protocol_SHA':sha(I/'chapter7_temporal_inference_frozen_protocol.json')};save('chapter7_temporal_simulation_binding.json',binding)
 Y,truth=generate(779991,p['main_DGPs'][2],a);results=[charged('SMALL-base-'+str(k),'small_method',a['X'],Y[k].sum(0),truth[k]) for k in range(3)];assert all(r is not None for r in results)
 v=examine(Y,results,a,np.random.default_rng(779992));refs=[];one=[];delta=[]
 for k in range(3):
  d=v['xi'][0]@v['s'][k];delta.append(d);r=charged('SMALL-perturbed-'+str(k),'small_method',a['X'],Y[k].sum(0),results[k]['theta'],d);assert r is not None;refs.append(r);one.append(cho_solve(cho_factor(v['H'][k]),d))
 approx=contrasts(one);exact=contrasts([refs[k]['theta']-results[k]['theta'] for k in range(3)]);sd=v['draws'].std(0,ddof=1);err=abs(approx-exact)/sd;passed=bool(np.max(err)<=.10)
 np.savez_compressed(I/'small_method_validation_arrays.npz',Y=Y,truth=truth,reference_perturbation=exact,one_step=approx,scale=sd,error_over_scale=err,xi=v['xi'],score=v['s'],influence=v['f'],draws=v['draws'],delta=np.stack(delta))
 save('chapter7_temporal_small_method_validation.json',{'passed':passed,'fits':6,'one_step_error_over_reference_distribution_SD':err.tolist(),'finite_count_and_N_IOU':True,'shared_multiplier':True,'perturbed_equation_not_count_bootstrap':True,'numerical_gates_unchanged':True,'serialization_SHA':sha(I/'small_method_validation_arrays.npz'),'normalization':'Pooled H, pooled score; noextra731/456','initial_accuracy_gate':'Each absolute contrast error <=.10 reference multiplier SD; fuller RMSE and MAE assessed in40MC reference cases','CMR_transform':'exp(psi), exp(TC03 difference)','no_real_data_draws':True});ck('P12','Six charged artificial fits, shared Gaussian multiplier and nonlinear perturbed-equation checks complete',passed=passed);print('SMALL',passed,err,flush=True)
def montecarlo():
 p,a=resources();assert sha(__file__)==read(I/'chapter7_temporal_simulation_binding.json')['simulation_script_SHA'];assert read(I/'chapter7_temporal_small_method_validation.json')['passed'];S.mkdir(exist_ok=True)
 for j,spec in enumerate(p['main_DGPs']):
  for rep in range(150):
   tag=f'T{j}-{rep:03d}';out=S/(tag+'.npz');meta=S/(tag+'.json')
   if meta.exists():assert sha(out)==read(meta)['SHA'];continue
   seed=770000+j*10000+rep;Y,truth=generate(seed,spec,a);results=[charged(tag+'-base'+str(k),'MC',a['X'],Y[k].sum(0),truth[k]) for k in range(3)];valid=all(r is not None for r in results)
   if not valid:
    np.savez_compressed(out,Y=Y,truth=truth);save(tag+'.json',{'scenario':spec['scenario'],'replicate':rep,'seed':seed,'qualified':False,'SHA':sha(out),'inner_draws':0},S);continue
   v=examine(Y,results,a,np.random.default_rng(seed+500000));ref=np.full(3,np.nan);approx=v['draws'][0];refsvalid=True;hchange=[]
   if rep<10:
    refs=[]
    for k in range(3):
     delta=v['xi'][0]@v['s'][k];r=charged(tag+'-perturb'+str(k),'MC',a['X'],Y[k].sum(0),results[k]['theta'],delta);refs.append(r);refsvalid &= r is not None
     hchange.append(float(np.linalg.norm(r['H']-results[k]['H'])/np.linalg.norm(results[k]['H'])) if r is not None else np.nan)
    if refsvalid:ref=contrasts([refs[k]['theta']-results[k]['theta'] for k in range(3)])
   np.savez_compressed(out,Y=Y,truth=truth,theta=np.stack([r['theta'] for r in results]),psi=v['psi'],draws=v['draws'],critical=v['critical'],p=v['p'],influence=v['f'],reference=ref,approx=approx,H_change=np.array(hchange))
   save(tag+'.json',{'scenario':spec['scenario'],'replicate':rep,'seed':seed,'multiplier_seed':seed+500000,'qualified':True,'reference_planned':rep<10,'reference_qualified':bool(refsvalid),'SHA':sha(out),'multiplier_SHA':__import__('hashlib').sha256(v['xi'].tobytes()).hexdigest(),'inner_draws':B,'common_sequence_for_all_models':True},S)
   if (rep+1)%25==0:print(spec['scenario'],rep+1,'/150 saved',flush=True)
 ck('P13','All four frozen required time DGPs attempted, no replacement; optimizer charges and shared inner draws saved')
def summarize():
 p,a=resources();files=[read(f) for f in F.glob('*.json')];csv('chapter7_temporal_simulation_fit_ledger.csv',files);csv('chapter7_temporal_simulation_failure_registry.csv',[f for f in files if not f.get('qualified',False)],columns=sorted(set().union(*(f.keys() for f in files))));metrics=[];accuracy=[]
 def wilson(n,N):
  z=norm.ppf(.975);pp=n/N;den=1+z*z/N;mid=(pp+z*z/(2*N))/den;rad=z*np.sqrt(pp*(1-pp)/N+z*z/(4*N*N))/den;return mid-rad,mid+rad
 for j,spec in enumerate(p['main_DGPs']):
  metas=[read(S/f'T{j}-{rep:03d}.json') for rep in range(150)];vals=[dict(np.load(S/f'T{j}-{rep:03d}.npz',allow_pickle=False)) for rep in range(150) if metas[rep]['qualified']];n=len(vals);failed=150-n;psi=np.stack([v['psi'] for v in vals]);cr=np.stack([v['critical'] for v in vals]);se=np.stack([v['draws'].std(0,ddof=1) for v in vals]);pv=np.stack([v['p'] for v in vals]);errcases=[v for v in vals if np.isfinite(v['reference']).all()];ref=np.stack([v['reference'] for v in errcases]);appro=np.stack([v['approx'] for v in errcases]);refsd=ref.std(0,ddof=1);error=appro-ref
  for k in range(3):
   reject=int(sum(pv[:,k]<=.05));cover=int(sum(abs(psi[:,k])<=cr[:,k]));wl,wu=wilson(reject+failed,150);cl,cu=wilson(cover,150);rate=(reject+failed)/150;cov=cover/150;rmse=float(np.sqrt(np.mean(error[:,k]**2))/refsd[k]);mae=float(np.mean(abs(error[:,k]))/refsd[k]);acc=rmse<=.10 and mae<=.05 and len(errcases)==10;passed=rate<=.075 and wu<=.10 and cov>=.925 and cl>=.90 and n/150>=.99 and acc
   metrics.append(dict(scenario=spec['scenario'],contrast_id='TC%02d'%(k+1),planned=150,valid=n,failed=failed,type1_success_only=reject/n,type1_conservative=rate,type1_Wilson_low=wl,type1_Wilson_high=wu,type1_MCSE=np.sqrt(rate*(1-rate)/150),coverage_success_only=cover/n,coverage_conservative=cov,coverage_Wilson_low=cl,coverage_Wilson_high=cu,coverage_MCSE=np.sqrt(cov*(1-cov)/150),empirical_SD=psi[:,k].std(ddof=1),mean_estimated_SE=se[:,k].mean(),relative_SE_bias=se[:,k].mean()/psi[:,k].std(ddof=1)-1,average_CI_width=2*cr[:,k].mean(),one_step_RMSE_over_reference_SD=rmse,one_step_MAE_over_reference_SD=mae,qualified=passed,rejection_reason='None' if passed else 'Required TypeI/coverage/Wilson/one-step threshold failed; no result-driven revision',null_truth=0,coverage_type1_relation='Inverted symmetric interval/p procedure nearly complementary; quantile and discrete-p rounding disclosed, not independent validation'))
   accuracy.append(dict(scenario=spec['scenario'],contrast_id='TC%02d'%(k+1),reference_cases=10,reference_valid=len(errcases),reference_SD=refsd[k],mean_abs_error=float(np.mean(abs(error[:,k]))),RMSE=float(np.sqrt(np.mean(error[:,k]**2))),maximum_abs_error=float(max(abs(error[:,k]))),RMSE_over_SD=rmse,MAE_over_SD=mae,mean_relative_H_change=float(np.mean([v['H_change'].mean() for v in errcases])),qualified=acc))
  holmrej=[]
  for r in pv:
   order=np.argsort(r);adj=np.maximum.accumulate(r[order]*np.array([3,2,1]));holmrej.append(bool(np.min(adj)<=.05))
  save('MC_'+spec['scenario']+'_family_audit.json',{'family_size':3,'all_null_FWER':float(np.mean(holmrej)),'planned':150,'valid':n,'alternative_or_partial_null_validated':False})
 csv('chapter7_temporal_monte_carlo_type1.csv',metrics);csv('chapter7_temporal_monte_carlo_coverage.csv',metrics);csv('chapter7_temporal_monte_carlo_se_performance.csv',metrics);csv('chapter7_temporal_one_step_validation.csv',accuracy)
 assert sum(f['kind']=='small_method' for f in files)<=8 and sum(f['kind']=='MC' for f in files)<=2000;inner=sum(read(f)['inner_draws'] for f in S.glob('*.json'));assert inner<=350000
 save('chapter7_temporal_inference_budget_audit.json',{'small_method_optimizer':sum(f['kind']=='small_method' for f in files),'MC_optimizer':sum(f['kind']=='MC' for f in files),'MC_perturbed_equation_optimizer':sum(f['kind']=='MC' and f.get('delta_supplied',False) for f in files),'MC_common_inner_draws':inner,'real_model_refits':0,'new_substantive_models':0,'real_formal_draws':0,'failures':sum(not f.get('qualified',False) for f in files),'repairs':0,'historical_real_fits_unchanged':342,'historical_effective_models_unchanged':294,'historical_MC_fits_unchanged':14000});print(pd.DataFrame(metrics)[['scenario','contrast_id','type1_conservative','coverage_conservative','one_step_RMSE_over_reference_SD','qualified']].to_string(index=False),flush=True)
if __name__=='__main__':
 if '--small' in sys.argv:small()
 if '--MC' in sys.argv:montecarlo();summarize()
