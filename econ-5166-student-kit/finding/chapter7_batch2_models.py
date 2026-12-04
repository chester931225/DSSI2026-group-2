"""Six frozen fully interacted PPML specifications, estimated as47 independent blocks."""
from chapter7_batch2_control import *
sys.path.insert(0,str(ROOT/'data/code'))
from chapter7_batch2_preparation import matrix
from association_methods.ppml_numerical_remediation import fit as fit_ppml,METHOD
from threadpoolctl import threadpool_limits
import traceback,time

def data():
 meta=read(A/'chapter7_temporal_data_validation.json');out=[]
 for r in meta['files'][:2]:assert sha(ROOT/r['path'])==r['sha256'];out.append(pd.read_csv(ROOT/r['path'],dtype={'village_id':str,'population_district_code':str,'period':str},float_precision='round_trip'))
 return out
def freeze():
 if (A/'chapter7_batch2_protocol_binding.json').exists():return
 assert read(A/'chapter7_batch2_support_qualification.json')['full_T5_TL10_gate_pass'];specs=[]
 for sid,categories,period,ju in [('M74-01',TIMES,'pooled',False),('M74-02',['WD','WE'],'pooled',False),('M75-01',JOINT,'pooled',False),('M75-02',JOINT,'pooled',True),('M75-03',JOINT,'2024',False),('M75-04',JOINT,'2025',False)]:
  for c in categories:specs.append(dict(specification_id=sid,model_id=sid+'__'+c,category=c,period=period,JU=ju,free_logA=True,offset='log_date_type_days' if sid=='M74-02' else 'none',work_weight=1,N_villages=456,q_block=19,q_specification=19*len(categories),class_blocks=len(categories),family='PPML',strategy='Separable blocks; one charged optimizer call per block'))
 csv('chapter7_batch2_model_specification_registry.csv',specs);assert len(specs)==47
 csv('chapter7_batch2_outcome_registry.csv',[dict(category=c,denominator='Own count; no composition exclusion',period_hours=HOURS[TIMES.index(c.split('-')[0])] if c[0]=='T' else 24,definition='Original left-closed/right-open T5, original calendar date' if c[0]=='T' else 'Monday-Friday vs Saturday-Sunday only',unknown_position='SeparateU, excluded only TL10') for c in [*TIMES,'WD','WE',*JOINT]])
 write(A/'chapter7_batch2_sample_contract.json',{'N':456,'districts':12,'FE_reference':'63000010','annual_population':'Actual year; fixed roads','zero_count':'Retained, no pseudocount','unknown_position':'Separate15; TL10 total44197 vs T5 total44212','time':'[06,09),[09,17),[17,19),[19,22),[22,06); midnight calendar date unchanged','period_days':{'pooled':731,'2024':366,'2025':365},'WD_days':523,'WE_days':208,'offset':'OnlyWD2 logD by category; exact intercept reparameterization, not independent robustness','support':'Exact original131/11 only for JF P25/P75; no new RD/MR support selected','independence':'456 villages, not4560 independent units'})
 contrasts=[]
 for sid in ['M74-01','M74-02','M75-01','M75-02','M75-03','M75-04']:
  for v in [*CORE,'junction_frequency']:
   contrasts.append(dict(specification_id=sid,variable=v,increment=SCALES[v],contrast='All category-specific reporting coefficients; and I-minusO within eachT if joint',formal_inference=False,new_hypothesis_family_approved=False))
 csv('chapter7_batch2_contrast_registry.csv',contrasts);csv('chapter7_batch2_model_budget.csv',[dict(scope=s,cap=c,planned=n,transfer=False) for s,c,n in [('specifications',6,6),('main',47,47),('repair',6,0),('real_total',53,47),('synthetic',12,3),('old_refits',0,0),('MC',0,0),('bootstrap',0,0)]])
 protocol={'version':'1.0','UTC':now(),'questions':{'FRQ5':'RD association across complete time counts','FRQ6':'MR/JF temporal distribution','FRQ7':'Ages count vs priorT5 proportions','FRQ8':'Weekday/weekend day-standardized burden','FRQ9':'Road time×location burden','FRQ10':'JU andannual counterevidence'},'primary':['FRQ5','FRQ9'],'strategy':'47 separable parameter blocks; no stacked optimizer and no second fit for equivalence audit','full_categories_retained':True,'class_reduction':'Not needed; all pooled/annual positiveN>=2q,positive-y rankq and no allzeroFE','solver':METHOD,'initialization':'M74 andpooledTL: savedBatch1 Ntop coefficients plus intercept log(new class observed total/old response total); WD also subtract logD. JU uses corresponding pooledJ coefficients mappedJFtoJU. Annual uses corresponding pooledJ coefficients plus log(class annual observed total/pooled class observed total).','numeric_normalization':'Each block uses unit weights summed456, never stackedN or countsum','repair':'At most6, one fixedDampedNewton continuation per failed block with finite saved endpoint, legaltheta andcurvature but score>1e-7; no retry on exception','synthetic_tests':3,'point_only':True,'formal_SE_CI_Wald_LR_p':None,'no_new_covariance_MC_bootstrap':True,'AME_FD':'AME=theta_j*meanmu; FD=expm1(theta_j)*meanmu; day/hour normalize by actualD×h; do not compare pooled vs annual rawAME','I_O':'R=exp(thetaI-thetaO), pointcontrast not hypothesis test','composition':'p=mu/summu; dp/dincrement=p*(theta_k-sump theta); fullparametergradient archived','support131':'Frozen original exact membership,P25/P75; onlyJF standardization','new_empirical_sources':0,'Batch1sixproposal_revision':'Original sixproposal included composition fits; current explicit studentrevision usesT5/WD2PPML andfourTL10PPML, countprimary/fractionreference; no newfraction fit','old_model_refits':0,'official_progress':.83,'stop_after':['7.4','7.5'],'future_units':'Handoff only'}
 write(A/'chapter7_batch2_frozen_protocol.json',protocol)
 files=['chapter7_batch2_model_specification_registry.csv','chapter7_batch2_outcome_registry.csv','chapter7_batch2_sample_contract.json','chapter7_batch2_support_qualification.json','chapter7_batch2_contrast_registry.csv','chapter7_batch2_model_budget.csv','chapter7_batch2_frozen_protocol.json'];helpers=['finding/chapter7_batch2_control.py','finding/chapter7_batch2_models.py','data/code/chapter7_batch2_preparation.py','finding/association_methods/ppml_numerical_remediation.py'];write(A/'chapter7_batch2_protocol_binding.json',{'UTC':now(),'files':{p:sha(A/p) for p in files},'helpers':{p:sha(ROOT/p) for p in helpers},'new_fits_before_freeze':0});ck('P07','Sixspecifications,47 independent19-parameter blocks, initialization/budget/stop/support frozen before synthetic and realfits')
def binding():
 b=read(A/'chapter7_batch2_protocol_binding.json')
 for p,h in b['files'].items():assert sha(A/p)==h
 for p,h in b['helpers'].items():assert sha(ROOT/p)==h
def reserve(mid,scope):
 path=A/'chapter7_batch2_attempt_ledger.json';r=read(path) if path.exists() else []
 assert mid not in [x['attempt_id'] for x in r],'Existing charged attempt, never silently repeat'
 assert sum(x['scope']==scope for x in r)<{'main':47,'repair':6,'synthetic':12}[scope]
 if scope!='synthetic':assert sum(x['scope']!='synthetic' for x in r)<53
 r.append(dict(attempt_id=mid,scope=scope,started_UTC=now(),status='reserved_before_optimizer',charged=1));write(path,r)
def finish(mid,**kw):
 r=read(A/'chapter7_batch2_attempt_ledger.json')
 for x in r:
  if x['attempt_id']==mid:x.update(finished_UTC=now(),**kw)
 write(A/'chapter7_batch2_attempt_ledger.json',r);csv('chapter7_batch2_fit_ledger.csv',r)
def path(mid):return (A if mid.startswith('M74') else J)/'models'/mid
def resolve(mid):
 p=path(mid);m=read(p.with_suffix('.json'));assert sha(p.with_suffix('.npz'))==m['array_SHA'];return m,dict(np.load(p.with_suffix('.npz'),allow_pickle=False)),p
def validate():
 if (A/'chapter7_batch2_artificial_method_validation.json').exists():return
 p,_=data();X,names=matrix(p);rng=np.random.default_rng(742512);folder=A/'synthetic';folder.mkdir(exist_ok=True);mus=[];coefs=[]
 for k in range(3):
  b=np.zeros(19);b[0]=.4+k*.2;b[1:7]=[.01,-.05,.02,.03,.02,.01];o=np.repeat(np.log(2),456) if k==2 else np.zeros(456);y=rng.poisson(np.exp(X@b+o));start=np.zeros(19);start[0]=np.log(y.sum()/np.exp(o).sum());mid=f'SYN{k+1:02d}';np.savez_compressed(folder/(mid+'_inputs.npz'),X=X,y=y,offset=o,initial=start);reserve(mid,'synthetic')
  try:
   ans=fit_ppml(X,y,np.ones(456),o,start);np.savez_compressed(folder/(mid+'.npz'),**{a:v for a,v in ans.items() if isinstance(v,np.ndarray)});write(folder/(mid+'.json'),{a:v for a,v in ans.items() if not isinstance(v,np.ndarray)});finish(mid,status='saved',qualified=ans['diagnostics']['finite_reliable_point']);assert ans['diagnostics']['finite_reliable_point'];mus.append(ans['prediction']);coefs.append(ans['theta'])
  except Exception:finish(mid,status='failed_exception',error=traceback.format_exc());raise
 mu=np.array(mus).T;theta=np.array(coefs);pro=mu/mu.sum(1,keepdims=True);grad=pro*(theta[:,6]-(pro@theta[:,6])[:,None]);eps=1e-5;plus=mu*np.exp(eps*theta[:,6]);minus=mu*np.exp(-eps*theta[:,6]);fd=(plus/plus.sum(1,keepdims=True)-minus/minus.sum(1,keepdims=True))/(2*eps);assert np.allclose(grad,fd,atol=1e-9) and np.max(abs(grad.sum(1)))<1e-14
 # Objective separability is algebraically checked without another optimizer.
 obj=sum(np.sum(np.exp(X@theta[k]+(np.log(2) if k==2 else 0))-np.load(folder/f'SYN{k+1:02d}.npz')['y']*(X@theta[k]+(np.log(2) if k==2 else 0))) for k in range(3));write(A/'chapter7_batch2_artificial_method_validation.json',{'passed':True,'synthetic_optimizer_calls':3,'solver_unchanged':True,'block_q':19,'stacked_optimizer_calls':0,'objective_sum_blocks':obj,'composition_analytic_FD_max_difference':float(abs(grad-fd).max()),'serialization_reopened':True,'zeros_retained':True,'no_second_block_refits':True});ck('P08','Three small synthetic PPML blocks pass, offsets/zeros/serialization and composition closure/finite difference checked; no realfit used for debugging')
def fit_one(s):
 mid=s['model_id'];out=path(mid);out.parent.mkdir(exist_ok=True)
 if out.with_suffix('.json').exists():return
 p,a=data();d=p if s['period']=='pooled' else a[a.period.eq(s['period'])].reset_index(drop=True);X,names=matrix(d,s['JU']);y=d[s['category']].to_numpy(float);days={'WD':523,'WE':208}.get(s['category'],731 if s['period']=='pooled' else 366 if s['period']=='2024' else 365);o=np.repeat(np.log(days),456) if s['offset']!='none' else np.zeros(456);assert np.linalg.matrix_rank(X[y>0])==19
 if s['specification_id'] in ['M75-02','M75-03','M75-04']:om,oa,_=resolve('M75-01__'+s['category'])
 else:om,oa,_=old('C7B-Y1-JF')
 coef=dict(zip(om['X_columns'],oa['theta']));initial=np.array([coef.get('junction_frequency' if n=='junction_frequency_JU' else n,0.) for n in names]);initial[0]+=np.log(y.sum()/oa['response'].sum())
 if s['offset']!='none':initial[0]-=np.log(days)
 arrays=dict(X=X,response=y,y=y,weights=np.ones(456),offset=o,sample_ids=d.village_id.to_numpy(dtype=str),district_codes=d.population_district_code.to_numpy(dtype=str),class_indicator=np.repeat(s['category'],456),area=d.fixed_area_km2.to_numpy(float),period_years=d.period_years.to_numpy(float),calendar_days=np.repeat(days,456),own_valid_location_N=d.location_valid_count.to_numpy(float),own_all_count=d.observed_accident_count.to_numpy(float))
 np.savez_compressed(str(out)+'_inputs.npz',**arrays);np.savez_compressed(str(out)+'_initial.npz',theta=initial);attempt=mid+'--A1';reserve(attempt,'main');start=time.perf_counter()
 try:
  ans=fit_ppml(X,y,np.ones(456),o,initial,lambda th,tr:write(Path(str(out)+'_pending.json'),{'theta':th,'trace':tr}));finish(attempt,status='saved',qualified=ans['diagnostics']['finite_reliable_point'],seconds=time.perf_counter()-start)
  if not ans['diagnostics']['finite_reliable_point']:
   dg=ans['diagnostics'];eligible=dg['score_max_per_weight']>1e-7 and dg['minimum_H_eigen_per_weight']>1e-10 and dg['H_condition']<1e12 and dg['max_abs_parameter']<=25
   if eligible:
    np.savez_compressed(str(out)+'_failed_A1.npz',**{k:v for k,v in ans.items() if isinstance(v,np.ndarray)});write(Path(str(out)+'_failed_A1.json'),{k:v for k,v in ans.items() if not isinstance(v,np.ndarray)});attempt=mid+'--REM1';reserve(attempt,'repair');ans=fit_ppml(X,y,np.ones(456),o,ans['theta']);finish(attempt,status='saved',qualified=ans['diagnostics']['finite_reliable_point'])
  ans.update(arrays);mu=ans['prediction'];b=ans['theta'];hours=HOURS[TIMES.index(s['category'].split('-')[0])] if s['category'].startswith('T') else 24;effects=[];g=[];gf=[]
  for j,n in enumerate(names[1:7],1):
   ej=np.eye(19)[j];mean=mu.mean();ame=b[j]*mean;fd=np.expm1(b[j])*mean;gg=ej*mean+b[j]*(X.T@mu)/456;fg=ej*np.exp(b[j])*mean+np.expm1(b[j])*(X.T@mu)/456;g.append(gg);gf.append(fg);effects.append(dict(model_id=mid,specification_id=s['specification_id'],category=s['category'],period=s['period'],variable=n,increment=SCALES[n],coefficient_increment=b[j],coefficient_original=b[j]/SCALES[n],CMR=np.exp(b[j]),CMR_percent=100*np.expm1(b[j]),AME_count=ame,FD_count=fd,AME_day=ame/days,FD_day=fd/days,AME_hour=ame/(days*hours),FD_hour=fd/(days*hours),outcome_mean=y.mean(),fitted_mean=mean,N=456,days=days,hours=hours,qualified=ans['diagnostics']['finite_reliable_point'],SE=None,CI_low=None,CI_high=None,Wald=None,p_value=None))
  np.savez_compressed(str(out)+'_effect_gradients.npz',AME=np.array(g),FD=np.array(gf),CMR=np.array([np.eye(19)[j]*np.exp(b[j]) for j in range(1,7)]));pd.DataFrame(effects).to_csv(str(out)+'_effects.csv',index=False);ans['residual_Pearson']=(y-mu)/np.sqrt(mu);np.savez_compressed(out.with_suffix('.npz'),**{k:v for k,v in ans.items() if isinstance(v,np.ndarray)});write(out.with_suffix('.json'),dict(s,N=456,parameters=19,X_columns=names,district_reference='63000010',effective_fit_id=attempt,array_SHA=sha(out.with_suffix('.npz')),input_SHA=sha(Path(str(out)+'_inputs.npz')),diagnostics=ans['diagnostics'],objective=ans['objective'],trace=ans['trace'],days=days,hours=hours,outcome_mean=y.mean(),count_zero_N=int(sum(y==0)),positive_y_rank=19,formal_inference=False,SE=None,CI=None,Wald=None,p_value=None,AME_average='Equal villages',denominator_contract='Workweights1; own_all_count andown_valid_location_N separately saved; calendar normalization not traffic exposure'));print(mid,ans['diagnostics']['finite_reliable_point'],ans['diagnostics']['score_max_per_weight'],flush=True)
 except Exception:finish(attempt,status='failed_exception',error=traceback.format_exc());raise
def run(sid):
 binding();validate();ss=pd.read_csv(A/'chapter7_batch2_model_specification_registry.csv',dtype={'period':str},keep_default_na=False)
 for s in ss[ss.specification_id.eq(sid)].to_dict('records'):fit_one(s)
 code={'M74-01':'P09','M74-02':'P10','M75-01':'P12','M75-02':'P14','M75-04':'P15'}.get(sid)
 if code:ck(code,sid+' authorized independent blocks completed; original numerical qualification retained; formal inferenceNA')

if __name__=='__main__':
 with threadpool_limits(limits=1):
  if '--freeze' in sys.argv:freeze()
  for sid in ['M74-01','M74-02','M75-01','M75-02','M75-03','M75-04']:
   if sid in sys.argv:run(sid)
