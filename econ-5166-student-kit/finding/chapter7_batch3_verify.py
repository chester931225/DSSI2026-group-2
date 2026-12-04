"""Independent saved-array/count/selection/method verification. No optimizer imports or calls."""
from chapter7_batch3_control import *
from collections import Counter
from scipy.stats import norm
import math
groups=Counter();integer_cells=Counter()
def check(group,ok):
 if not bool(ok):raise AssertionError(group)
 groups[group]+=1
def verify():
 sealed=read(C/'chapter7_case_selection_frozen.json');protocol=read(C/'chapter7_case_selection_protocol.json');x=pd.read_csv(D/'chapter7_case_selection_X_only.csv',dtype={'village_id':str},float_precision='round_trip');forbidden=['observed_accident_count','intersection_count','injuries_observed_sum','intersection_ratio','prediction','residual']
 check('X-only outcome isolation',not set(forbidden)&set(x.columns));check('Frozen selection bytes',sha(D/'chapter7_case_selection_X_only.csv')==sealed['X_only_SHA'] and sha(C/'chapter7_case_selection_protocol.json')==sealed['protocol_SHA']);check('Freeze before outcome access',sealed['UTC']<read(C/'chapter7_case_first_outcome_access.json')['UTC'])
 cols=[*CORE,'junction_frequency','log_fixed_area'];Z=(x[cols].to_numpy()-x[cols].mean().to_numpy())/x[cols].std(ddof=1).to_numpy();cand=pd.read_csv(C/'chapter7_case_candidate_registry.csv',dtype={'village1':str,'village2':str},float_precision='round_trip');candidates=[]
 for pair,control,target in [('A',[0,1,2,4,6],5),('B',[0,1,2,5,6],4)]:
  for rr in cand[cand.pair==pair].itertuples():
   i,j=rr.i,rr.j;delta=abs(Z[i,control]-Z[j,control]);dr=abs(Z[i,3]-Z[j,3]);rms=math.sqrt(sum(delta**2)/5);gap=abs(Z[i,target]-Z[j,target]);strict=dr<=.25 and max(delta)<=.75 and rms<=.5 and gap>=.75;fall=dr<=.4 and max(delta)<=1 and rms<=.65 and gap>=.5
   check('Independent all candidate calipers',strict==rr.strict and fall==rr.fallback and np.isclose(dr,rr.RD_sd_difference) and np.isclose(rms,rr.control_RMS))
   support=bool(x.iloc[i].IQR_contrast_supported and x.iloc[j].IQR_contrast_supported)
   if pair=='B':
    support=True;controlrd=control+[3]
    for k in [i,j]:
     neighbors=(x.district_name.to_numpy()==x.iloc[k].district_name)&(np.sqrt(np.mean((Z[:,controlrd]-Z[k,controlrd])**2,axis=1))<=2);v=x.loc[neighbors,'osm_major_road_ratio'];low=min(x.iloc[i].osm_major_road_ratio,x.iloc[j].osm_major_road_ratio);high=max(x.iloc[i].osm_major_road_ratio,x.iloc[j].osm_major_road_ratio);support &= len(v)>=8 and low>=v.min() and high<=v.max()
   check('Independent target-specific support',support==rr.target_support);candidates.append(dict(pair=pair,village1=rr.village1,village2=rr.village2,strict=strict,fallback=fall,support=support,distance=math.sqrt((dr**2+sum(delta**2))/6),gap=gap))
 used=set();chosen=[]
 for pair in ['A','B']:
  subset=[r for r in candidates if r['pair']==pair];strict=[r for r in subset if r['strict']];eligible=strict if strict else [r for r in subset if r['fallback']];eligible.sort(key=lambda r:(-int(r['support']),r['distance'],-r['gap'],r['village1'],r['village2']));eligible=[r for r in eligible if not {r['village1'],r['village2']}&used]
  if eligible:chosen.append(eligible[0]);used|={eligible[0]['village1'],eligible[0]['village2']}
 check('Independent deterministic ranking',[(r['village1'],r['village2']) for r in chosen]==[(r['village1'],r['village2']) for r in sealed['selected']]);check('Four distinct villages maximum',len(used)<=4 and len(chosen)<=2)
 profiles=pd.read_csv(D/'chapter7_case_selected_village_profiles.csv',dtype={'village_id':str},float_precision='round_trip');points=pd.read_csv(D/'case_S0_accident_points.csv',dtype={'village_id':str});tem=pd.read_csv(C/'chapter7_case_temporal_comparison.csv',dtype={'village_id':str});joint=pd.read_csv(C/'chapter7_case_joint_spatiotemporal_counts.csv',dtype={'village_id':str});maprecords=read(C/'case_data_validation.json');check('Original case geodata CRS',maprecords['CRS']=='EPSG:3826')
 for r in profiles.itertuples():
  pp=points[points.village_id==r.village_id];check('Source S0 case count',len(pp)==r.observed_accident_count and pp.eligible_s0.all());check('Original case road denominators',np.isclose(r.junction_frequency,r.J_VB1/r.compatible_road_length_km) and np.isclose(r.osm_road_density,r.osm_road_length_km/r.fixed_area_km2))
  for t in ['T1','T2','T3','T4','T5']:
   check('Independent case T5 counts',sum(pp.time_class==t)==int(tem[(tem.village_id==r.village_id)&(tem.time==t)]['count'].iloc[0]))
   for loc in ['I','O','U']:check('Independent case joint count',sum((pp.time_class==t)&(pp.location_class==loc))==int(joint[(joint.village_id==r.village_id)&(joint.time==t)&(joint.location==loc)]['count'].iloc[0]))
 modeltable=pd.read_csv(C/'chapter7_case_existing_model_comparison.csv',dtype={'village_id':str});a=dict(np.load(D/'temporal_score_inputs.npz',allow_pickle=False));ids=a['ids'].astype(str);X=a['X'];T=731
 for r in modeltable.itertuples():
  k=['C7B-Y1-JF','C7L-I-JF','C7L-O-JF'].index(r.model_id);i=list(ids).index(r.village_id);check('Case fitted from original named sample',np.isclose(r.fitted_mean,math.exp(X[i]@a['theta'][k])))
 events=pd.read_csv(ROOT/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv',usecols=['village_id','accident_date','location_class'],dtype={'village_id':str});dates=pd.date_range('2024-01-01','2025-12-31');dateindex={v:i for i,v in enumerate(dates.strftime('%Y-%m-%d'))};idindex={v:i for i,v in enumerate(ids)};raw=np.zeros((4,731,456),dtype=int)
 for r in events.itertuples():
  t=dateindex[r.accident_date];i=idindex[r.village_id];k={'I':1,'O':2,'U':3}[r.location_class];raw[0,t,i]+=1;raw[k,t,i]+=1
 check('Independent original-event daily counts',np.array_equal(raw,a['counts']));integer_cells['observed_daily_count_positions']=int(raw.size)
 Z=np.column_stack([np.ones(731),*[dates.dayofweek==j for j in range(1,7)],dates.year==2025,np.sin(2*np.pi*np.arange(731)/365.25),np.cos(2*np.pi*np.arange(731)/365.25)]).astype(float);check('Independent calendar columns',np.array_equal(Z,a['calendar']));h=np.stack([raw[k]@X for k in range(3)]);res=np.stack([v-Z@np.linalg.lstsq(Z,v,rcond=None)[0] for v in h]);check('Independent calendar OLS residual',np.allclose(res,a['adjusted_score'],atol=1e-8));check('Residual deterministic calendar orthogonality',np.max(abs(np.einsum('tq,ktp->kqp',Z,res)))<1e-6)
 f=[]
 for k,mid in enumerate(['C7B-Y1-JF','C7L-I-JF','C7L-O-JF']):
  m,oldarr,_=old(mid);mu=np.exp(X@a['theta'][k]);H=sum(mu[i]*np.outer(X[i],X[i]) for i in range(456));score=(raw[k].sum(0)-mu)@X;check('Original score and daily decomposition',np.allclose(score,a['score'][k].sum(0),atol=1e-8));check('Independent outer product Hessian',np.allclose(H,a['H'][k]));f.append(np.linalg.solve(H,res[k].T).T)
 ff=np.column_stack([f[0][:,4],f[1][:,6],f[1][:,6]-f[2][:,6]]);check('Three jointly linearized contrasts',np.allclose(ff,a['influence'],atol=1e-10));check('TC03 covariance cross term',np.isclose(np.var(ff[:,2]),np.var(f[1][:,6])+np.var(f[2][:,6])-2*np.cov(f[1][:,6],f[2][:,6],ddof=0)[0,1]))
 bind=read(I/'chapter7_temporal_simulation_binding.json');check('Frozen simulation code',sha(ROOT/'finding/chapter7_batch3_simulation.py')==bind['simulation_script_SHA']);check('Frozen method protocol',sha(I/'chapter7_temporal_inference_frozen_protocol.json')==bind['protocol_SHA'])
 fits=[read(p) for p in (I/'artificial_fits').glob('*.json')];check('Method optimizer cap',sum(p['kind']=='small_method' for p in fits)<=8);check('MC optimizer cap',sum(p['kind']=='MC' for p in fits)<=2000)
 for m in fits:
  check('Every charge finalized',m['status']=='finished');p=I/'artificial_fits'/(m['fit_id']+'.npz')
  if not m['qualified']:continue
  check('Artificial fit payload SHA',sha(p)==m['array_SHA']);v=dict(np.load(p,allow_pickle=False));mu=np.exp(X@v['theta']);s=(v['y']-mu)@X+v['delta'];H=X.T@(mu[:,None]*X);ev=np.linalg.eigvalsh(H/456);check('Independent artificial stationary score',np.max(abs(s))/456<=1e-7);check('Independent artificial curvature',ev.min()>1e-10 and ev.max()/ev.min()<1e12 and max(abs(v['theta']))<=25);check('Artificial nonlinear perturbation equation',np.allclose(H,v['H']) and np.allclose(s,v['score'],atol=1e-7))
 metric=pd.read_csv(I/'chapter7_temporal_monte_carlo_type1.csv');accuracy=pd.read_csv(I/'chapter7_temporal_one_step_validation.csv');allpsi=[]
 def wi(success,total):
  z=1.959963984540054;p=success/total;d=1+z*z/total;rad=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total));return ((p+z*z/(2*total)-rad)/d,(p+z*z/(2*total)+rad)/d)
 inner=0
 for j in range(4):
  ps=[];cr=[];pv=[];se=[];refs=[];approx=[];refvalid=0
  for rep in range(150):
   tag=f'T{j}-{rep:03d}';m=read(I/'MC_replicates'/(tag+'.json'));v=dict(np.load(I/'MC_replicates'/(tag+'.npz'),allow_pickle=False));check('MC saved payload SHA',sha(I/'MC_replicates'/(tag+'.npz'))==m['SHA']);Y=v['Y'];check('Artificial count closure nonnegative integers',np.array_equal(Y[0],Y[1]+Y[2]+Y[3]) and Y.dtype.kind in 'iu' and Y.min()>=0);integer_cells['synthetic_daily_N_IOU_closure_positions']+=731*456;check('Known all-null truth',max(abs(v['truth'][:,[4,6]].ravel()))==0)
   if not m['qualified']:continue
   fit=[dict(np.load(I/'artificial_fits'/(tag+'-base'+str(k)+'.npz'),allow_pickle=False)) for k in range(3)];score=[Y[k]@X for k in range(3)];r=[s-Z@np.linalg.lstsq(Z,s,rcond=None)[0] for s in score];IF=[np.linalg.solve(fit[k]['H'],r[k].T).T for k in range(3)];ff=np.column_stack([IF[0][:,4],IF[1][:,6],IF[1][:,6]-IF[2][:,6]]);check('MC independent temporal influence',np.allclose(ff,v['influence'],atol=1e-9));rng=np.random.default_rng(m['multiplier_seed']);z=rng.normal(size=(499,744));cs=np.cumsum(np.pad(z,((0,0),(1,0))),axis=1);xi=(cs[:,14:]-cs[:,:-14])/math.sqrt(14);check('Common stationary multiplier provenance',__import__('hashlib').sha256(xi.tobytes()).hexdigest()==m['multiplier_SHA']);check('Shared MC linearized draws',np.allclose(xi@ff,v['draws'],atol=1e-9));pp=np.array([(1+sum(abs(v['draws'][:,k])>=abs(v['psi'][k])))/500 for k in range(3)]);check('Centered discrete p and resolution',np.array_equal(pp,v['p']) and pp.min()>=.002);check('MC contrast truth/method',np.allclose(v['psi'],[fit[0]['theta'][4],fit[1]['theta'][6],fit[1]['theta'][6]-fit[2]['theta'][6]]));ps.append(v['psi']);cr.append(np.quantile(abs(v['draws']),.95,axis=0));pv.append(pp);se.append(v['draws'].std(0,ddof=1));inner+=499
   if rep<10 and m['reference_qualified']:
    actual=[dict(np.load(I/'artificial_fits'/(tag+'-perturb'+str(k)+'.npz'),allow_pickle=False))['theta']-fit[k]['theta'] for k in range(3)];ref=np.array([actual[0][4],actual[1][6],actual[1][6]-actual[2][6]]);check('Compatible nonlinear reference contrast',np.allclose(ref,v['reference']));refs.append(ref);approx.append(v['draws'][0]);refvalid+=1
  psi=np.array(ps);critical=np.array(cr);pv=np.array(pv);se=np.array(se);refs=np.array(refs);err=np.array(approx)-refs;sd=refs.std(0,ddof=1)
  for k in range(3):
   rr=metric[(metric.scenario==f'DGP-T{j}')&(metric.contrast_id==f'TC{k+1:02d}')].iloc[0];failed=150-len(psi);rej=sum(pv[:,k]<=.05);cov=sum(abs(psi[:,k])<=critical[:,k]);rmse=np.sqrt(np.mean(err[:,k]**2))/sd[k];mae=np.mean(abs(err[:,k]))/sd[k];wil=wi(rej+failed,150);cw=wi(cov,150);check('Independent TypeI and coverage denominators',np.isclose(rr.type1_conservative,(rej+failed)/150) and np.isclose(rr.coverage_conservative,cov/150));check('Independent Wilson intervals',np.allclose([rr.type1_Wilson_low,rr.type1_Wilson_high],wil) and np.allclose([rr.coverage_Wilson_low,rr.coverage_Wilson_high],cw));check('Independent MC uncertainty',np.isclose(rr.type1_MCSE,math.sqrt(rr.type1_conservative*(1-rr.type1_conservative)/150)));check('Independent SD/SE/calibration',np.isclose(rr.empirical_SD,psi[:,k].std(ddof=1)) and np.isclose(rr.mean_estimated_SE,se[:,k].mean()));check('Independent one-step RMSE/MAE',np.isclose(rmse,rr.one_step_RMSE_over_reference_SD) and np.isclose(mae,rr.one_step_MAE_over_reference_SD));qualified=(rej+failed)/150<=.075 and wil[1]<=.10 and cov/150>=.925 and cw[0]>=.90 and len(psi)/150>=.99 and rmse<=.1 and mae<=.05 and refvalid==10;check('Independent every scenario gate',qualified==rr.qualified)
 check('Inner common draws bound',inner<=350000)
 # Prior payload protection is checked against start pins, never replaced with a new baseline.
 pins=read(I/'protected_starting_files.json')['files']
 for rel,r in pins.items():
  if rel=='PROJECT.md':continue
  check('Exact previous bytes/SHA',sha(ROOT/rel)==r['sha256'] and (ROOT/rel).stat().st_size==r['bytes'])
 ch6=pd.read_csv(ROOT/'finding/assets/taipei_ppml_numerical_remediation_final_qualification/chapter6_model_result_resolution_registry.csv');b1=pd.read_csv(ROOT/'finding/assets/taipei_focused_road_network_research_design/chapter7_model_result_resolution_registry.csv');b2=pd.read_csv(B2/'chapter7_batch2_model_result_resolution_registry.csv');check('Effective294 resolution',len(ch6)==174 and len(b1)==73 and len(b2)==47)
 change=read(I/'PROJECT_batch3_change_record.json');project=(ROOT/'PROJECT.md').read_bytes().decode('utf-8');check('PROJECT exact bounded append',project.endswith(change['append']));restored=project[:-len(change['append'])]
 for r in change['replacements']:restored=restored.replace(r['new'],r['old'],1)
 check('PROJECT exact historical prefix restored',restored.encode('utf-8')==(I/'PROJECT_before_batch3.bin').read_bytes());check('Official progress87',change['official_progress']==.87)
 formal=pd.read_csv(I/'chapter7_temporal_primary_contrast_results.csv');check('Fixed TC family3',formal.contrast_id.tolist()==['TC01','TC02','TC03'] and (formal.family_size==3).all());check('Unqualified formal results NA',formal[['formal_SE','CI_low','CI_high','raw_p','Holm_p']].isna().all().all());draw=read(I/'chapter7_temporal_bootstrap_draw_registry.json');check('No illegal observed draws',draw['actual_common_draws']==0 and not draw['formal_draw_file_created']);holm=pd.read_csv(I/'chapter7_temporal_holm_adjustment_audit.csv');check('Holm placeholders never observed p',not holm.placeholder_is_observed_p.any() and holm[['formal_raw_p','formal_Holm_p']].isna().all().all())
 check('No staged changes',not subprocess.check_output(['git','diff','--cached','--name-only'],cwd=ROOT,text=True).strip());check('Original HEAD unchanged',subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==read(I/'starting_git_state.json')['HEAD'])
 out={'passed':True,'independent_assertions':int(sum(groups.values())),'assertions_by_group':dict(groups),'integer_cell_comparisons_separate':dict(integer_cells),'cell_checks_are_not_statistical_theory_evidence':True,'protected_starting_files':len(pins),'real_refits':0,'verification_optimizer_calls':0,'MC_optimizer_charged':sum(p['kind']=='MC' for p in fits),'small_method_fits':sum(p['kind']=='small_method' for p in fits),'inner_common_draws':inner,'no_formal_draws_created_by_validator':True,'UTC':now()};save('chapter7_batch3_independent_verification.json',out);print(json.dumps({k:v for k,v in out.items() if k!='assertions_by_group'},ensure_ascii=False),flush=True)
if __name__=='__main__':verify()
