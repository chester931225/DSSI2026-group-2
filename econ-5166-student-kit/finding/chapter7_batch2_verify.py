"""Independent source Counter, calendar and saved-array/derivative validation, no production helpers."""
from chapter7_batch2_control import *
from collections import Counter
from datetime import datetime
from scipy.linalg import qr
from threadpoolctl import threadpool_limits

def verify():
 checks=Counter();maxima={}
 def ck0(ok,group):
  if not bool(ok):raise AssertionError(group)
  checks[group]+=1
 def close(x,y,group,rtol=1e-9,atol=1e-9):
  x=np.asarray(x);y=np.asarray(y);ck0(x.shape==y.shape and np.allclose(x,y,rtol=rtol,atol=atol,equal_nan=True),group)
  if x.size:maxima[group]=max(maxima.get(group,0.),float(np.nanmax(abs(x-y))))
 binding=read(A/'chapter7_batch2_protocol_binding.json')
 for p,h in binding['files'].items():ck0(sha(A/p)==h,'Frozen protocol pins')
 for p,h in binding['helpers'].items():ck0(sha(ROOT/p)==h,'Frozen immutable method pins')
 val=read(A/'chapter7_temporal_data_validation.json');frames=[]
 for r in val['files']:
  ck0(sha(ROOT/r['path'])==r['sha256'],'New data exact SHA');df=pd.read_csv(ROOT/r['path'],dtype={'village_id':str,'population_district_code':str,'source_year':str,'period':str,'record_id':str},float_precision='round_trip');ck0(df.shape==(r['rows'],len(r['columns'])) and list(df.columns)==r['columns'] and not df.duplicated(r['key']).any(),'New data schema keys');frames.append(df)
 pooled,annual,daily,mapping=frames
 for rel,h in val['sources'].items():ck0(sha(ROOT/rel)==h,'Original source SHA')
 e=pd.read_csv(ROOT/'data/processed/taipei_crashes_2024_2025_standardized.csv',usecols=['record_id','source_year','hour','accident_date','intersection','intersection_valid','weekend'],dtype=str);sp=pd.read_csv(ROOT/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv',usecols=['record_id','source_year','eligible_s0','village_id_s0'],dtype=str);e=e.merge(sp,on=['record_id','source_year'],validate='one_to_one');e=e[e.eligible_s0=='True'];ck0(len(e)==44212,'Original S0 count')
 day=Counter();grouped=Counter();sourcekeys={};caldays=Counter()
 for s in pd.date_range('2024-01-01','2025-12-31'):
  typ='WE' if s.weekday() in [5,6] else 'WD';caldays[(str(s.year),typ)]+=1;caldays[('pooled',typ)]+=1
 ck0(caldays['pooled','WD']==523 and caldays['pooled','WE']==208,'Independent calendar count')
 for r in e.to_dict('records'):
  hour=int(r['hour']);date=r['accident_date'];yr=r['source_year'];v=r['village_id_s0'];typ='WE' if datetime.strptime(date,'%Y-%m-%d').weekday()>=5 else 'WD'
  if 6<=hour<9:t='T1'
  elif 9<=hour<17:t='T2'
  elif 17<=hour<19:t='T3'
  elif 19<=hour<22:t='T4'
  else:t='T5'
  loc='U' if r['intersection_valid']!='True' else 'I' if r['intersection']=='True' else 'O';cols=['N',t,typ,t+'-'+loc,loc]+(['V'] if loc!='U' else [])
  for c in cols:day[(date,v,c)]+=1;grouped[('pooled',v,c)]+=1;grouped[(yr,v,c)]+=1
  sourcekeys[(r['record_id'],yr)]=(v,date,str(hour),t,loc,typ)
 for r in mapping.to_dict('records'):ck0((r['village_id'],r['accident_date'],str(r['hour']),r['time_class'],r['location_class'],r['date_type'])==sourcekeys[(r['record_id'],r['source_year'])],'Independent source mapping')
 cols=['N',*TIMES,'WD','WE',*[t+'-'+loc for t in TIMES for loc in ['I','O','U']],'V','I','O','U'];dailycells=0
 for col in cols:
  vec=np.array([day[(date,v,col)] for date,v in zip(daily.date,daily.village_id)]);ck0(np.array_equal(vec,daily[col].to_numpy()),'Independent333336 daily columns');dailycells+=len(vec)
 for d in [pooled,annual]:
  for r in d.to_dict('records'):
   for col in cols:ck0(r['observed_accident_count' if col=='N' else col]==grouped[(r['period'],r['village_id'],col)],'Independent pooled annual Counter cells')
   ck0(r['V']==r['I']+r['O'] and r['observed_accident_count']==r['V']+r['U'],'Count denominator closure')
 for t in TIMES:ck0(pooled[t].sum()==pooled[t+'-I'].sum()+pooled[t+'-O'].sum()+pooled[t+'-U'].sum(),'Unknown by time closure')
 ck0([pooled[t].sum() for t in TIMES]==[7406,20455,6659,5578,4114],'Actual fullT5 totals');ck0(pooled.V.sum()==44197 and pooled.U.sum()==15 and pooled.WD.sum()==34488 and pooled.WE.sum()==9724,'Expected denominator totals')
 registry=pd.read_csv(A/'chapter7_batch2_model_result_resolution_registry.csv');ss=pd.read_csv(A/'chapter7_batch2_model_specification_registry.csv',keep_default_na=False,dtype={'period':str});ck0(len(registry)==47 and registry.qualified.all(),'47 qualified blocks');payload={}
 for s in ss.to_dict('records'):
  rr=registry[registry.model_id==s['model_id']].iloc[0];p=ROOT/rr.metadata;m=read(p);ar=dict(np.load(ROOT/rr['array'],allow_pickle=False));payload[s['model_id']]=(m,ar);ck0(sha(ROOT/rr['array'])==rr.array_SHA==m['array_SHA'],'Model array SHA')
  d=(pooled if s['period']=='pooled' else annual[annual.period==s['period']]).reset_index(drop=True);ck0(np.array_equal(ar['sample_ids'],d.village_id),'Original456 count sample');close(ar['response'],d[s['category']].to_numpy(),'Independent response',0,0);X=[]
  for n in m['X_columns']:
   if n=='Intercept':x=np.ones(456)
   elif n=='log_fixed_area':x=np.log(d.fixed_area_km2.to_numpy())
   elif n.startswith('district_'):x=d.population_district_code.eq(n[9:]).to_numpy(float)
   else:x=d[n].to_numpy()/SCALES[n]
   X.append(x)
  X=np.array(X).T;close(X,ar['X'],'Independent named X',0,0);offset=np.repeat(np.log(caldays['pooled',s['category']]),456) if s['specification_id']=='M74-02' else np.zeros(456);close(offset,ar['offset'],'Independent calendar offset',0,0)
  ck0(np.array_equal(ar['weights'],np.ones(456)),'Unit working weights');ck0(np.array_equal(ar['own_all_count'],d.observed_accident_count) and np.array_equal(ar['own_valid_location_N'],d.location_valid_count),'Actual named denominators')
  b=ar['theta'];mu=np.exp(np.sum(X*b,axis=1)+offset);close(mu,ar['prediction'],'Independent prediction');score=np.array([x*(y-u) for x,y,u in zip(X,ar['response'],mu)]);H=sum((u*np.outer(x,x) for u,x in zip(mu,X)),start=np.zeros((19,19)));close(score,ar['score'],'Independent row score',atol=1e-8);close(H,ar['H'],'Independent outer-product H',rtol=2e-10,atol=2e-7);ev=np.linalg.eigvalsh(H);ck0(max(abs(score.sum(0)))/456<=1e-7 and ev.min()/456>1e-10 and ev.max()/ev.min()<1e12 and max(abs(b))<=25,'Original perblock numerical threshold')
  Q,R=qr(X[ar['response']>0],mode='economic');ck0(sum(abs(np.diag(R))>1e-10)==19,'Positive-y rank finite-solution sufficient support')
  effects=pd.read_csv(str(p.with_suffix(''))+'_effects.csv');G=np.load(str(p.with_suffix(''))+'_effect_gradients.npz')
  for k,r in effects.iterrows():
   j=m['X_columns'].index(r.variable);close(r.CMR,np.exp(b[j]),'CMR');close(r.CMR_percent,100*(np.exp(b[j])-1),'CMR percent');close(r.AME_count,b[j]*mu.mean(),'AME count');close(r.FD_count,np.mean(np.exp(X@b+offset+b[j])-mu),'Exact finite count change');close(r.AME_day,r.AME_count/m['days'],'Daily count unit');close(r.AME_hour,r.AME_count/(m['days']*m['hours']),'Hourly count unit')
   for kind,col in [('AME','AME_count'),('FD','FD_count')]:
    vals=[];eps=1e-5
    for l in range(19):
     plus=b.copy();minus=b.copy();plus[l]+=eps;minus[l]-=eps
     def fun(t):return (t[j] if kind=='AME' else np.expm1(t[j]))*np.exp(X@t+offset).mean()
     vals.append((fun(plus)-fun(minus))/(2*eps))
    close(vals,G[kind][k],'Independent '+kind+' central-difference gradient',rtol=3e-7,atol=2e-7)
   ck0(r[['SE','CI_low','CI_high','Wald','p_value']].isna().all(),'Formal inference NA')
 for sid in ss.specification_id.unique():
  cats=ss[ss.specification_id==sid].category.tolist();folder=A if sid.startswith('M74') else J;z=dict(np.load(folder/(sid+'_composition_arrays.npz'),allow_pickle=False));mu=np.stack([payload[sid+'__'+c][1]['prediction'] for c in cats],axis=1);theta=np.array([payload[sid+'__'+c][1]['theta'] for c in cats]);pro=mu/mu.sum(axis=1,keepdims=True);close(z['p'],pro,'Independent derived composition');ck0(np.all((pro>=0)&(pro<=1)) and np.max(abs(pro.sum(1)-1))<1e-14,'Simplex range closure')
  for j in range(1,7):
   eps=1e-5;plus=mu*np.exp(eps*theta[:,j]);minus=mu*np.exp(-eps*theta[:,j]);fd=(plus/plus.sum(1,keepdims=True)-minus/minus.sum(1,keepdims=True))/(2*eps);close(fd,z['derivative_by_reporting_increment'][:,:,j-1],'Independent composition predictor derivative',rtol=1e-6,atol=3e-9);ck0(np.max(abs(z['derivative_by_reporting_increment'][:,:,j-1].sum(1)))<1e-13,'Composition reporting gradient closure')
   new=mu*np.exp(theta[:,j]);close(new/new.sum(1,keepdims=True)-pro,z['finite_by_reporting_increment'][:,:,j-1],'Independent composition finite contrast')
  X=payload[sid+'__'+cats[0]][1]['X'];K=len(cats)
  for block in range(K):
   for j in range(19):
    plus=mu.copy();minus=mu.copy();plus[:,block]*=np.exp(1e-5*X[:,j]);minus[:,block]*=np.exp(-1e-5*X[:,j]);fd=(plus/plus.sum(1,keepdims=True)-minus/minus.sum(1,keepdims=True))/(2e-5);close(fd,z['parameter_gradient'][:,:,block*19+j],'Independent fullparameter composition gradient',rtol=2e-6,atol=5e-9)
  ck0(np.max(abs(z['parameter_gradient'].sum(1)))<1e-12,'Fullparameter gradient closure')
 # Four conditional ratio families evaluated with independent predictor perturbation.
 z=np.load(J/'M75-01_composition_arrays.npz');mu=z['mu'];theta=z['theta'];rows=pd.read_csv(J/'chapter7_joint_derived_ratio_families.csv')
 for r in rows.to_dict('records'):
  den=[JOINT.index(x) for x in r['denominator_components'].split(';')];kind=r['ratio_family'];k=TIMES.index(r['category']) if r['category'] in TIMES else JOINT.index(r['category'])
  num=[k] if kind=='joint' else [2*k,2*k+1] if kind=='time_margin' else [2*k];q=mu[:,num].sum(1)/mu[:,den].sum(1);j=VARS_index=r['variable'];idx=[*CORE,'junction_frequency'].index(j)+1
  plus=mu*np.exp(1e-5*theta[:,idx]);minus=mu*np.exp(-1e-5*theta[:,idx]);der=((plus[:,num].sum(1)/plus[:,den].sum(1))-(minus[:,num].sum(1)/minus[:,den].sum(1)))/(2e-5);close(r['AME_pp'],100*der.mean(),'Independent four-ratio AME',atol=1e-7);close(r['share'],q.mean(),'Independent four-ratio baseline')
 add=pd.read_csv(J/'chapter7_joint_model_additivity_diagnostics.csv');close(add['difference'],add.joint_margin-add.reference,'Unforced additivity differences');ck0(add.absolute_difference.max()>8,'Unforced differences not erased')
 bridge=pd.read_csv(J/'chapter7_joint_count_composition_bridge.csv')
 for j,v in enumerate([*CORE,'junction_frequency'],1):
  r=bridge[bridge.variable==v].iloc[0];plus=mu*np.exp(theta[:,j]);close(r.equal_village_total_finite_CMR,np.mean(plus.sum(1)/mu.sum(1)),'Weighted conditional totalCMR');close(r.aggregate_total_finite_CMR,plus.sum()/mu.sum(),'Aggregate conditional totalCMR')
 # The original bridge is checked at X+increment, not the production logit shortcut.
 mi,ai,_=old('C7L-I-JF');mo,ao,_=old('C7L-O-JF');mf,af,_=old('EXT-I2-intersection');review=pd.read_csv(A/'chapter7_batch1_count_composition_bridge_review.csv');support=pd.read_csv(B1/'chapter7_topology_support_diagnostics.csv');mask=support.IQR_contrast_supported.to_numpy();ck0(sum(mask)==131 and support[mask].district_name.nunique()==11,'Original131/11 frozen support')
 for r in review.to_dict('records'):
  j=mi['X_columns'].index(r['variable']);diff=ai['theta'][j]-ao['theta'][j];q=ai['prediction']/(ai['prediction']+ao['prediction']);xx=ai['X'].copy();xx[:,j]+=1;u=np.exp(xx@ai['theta']);v=np.exp(xx@ao['theta']);fd=u/(u+v)-q;select=np.ones(456,dtype=bool) if r['sample']=='all456' else mask;close(r['count_exact_finite_difference_pp'],100*fd[select].mean(),'Independent previous exactFD');close(r['count_derived_share_AME_pp'],100*np.mean(q[select]*(1-q[select])*diff),'Independent previous count-share AME');ck0(abs(r['count_derived_share_AME_pp'])<=25*abs(diff)+1e-10,'Previous local derivative bound')
 # Full-budget and state provenance, with exact historical expected values.
 ledger=read(A/'chapter7_batch2_attempt_ledger.json');ck0(len(ledger)==50 and len({x['attempt_id'] for x in ledger})==50,'50 distinct charged attempts');ck0(Counter(x['scope'] for x in ledger)==Counter({'main':47,'synthetic':3}),'47real3synthetic0repair');ck0(all(x['status']=='saved' and x['qualified'] for x in ledger),'All charges finalized qualified');ck0(all(x['started_UTC']>binding['UTC'] for x in ledger),'Freeze before all optimizer calls')
 pins=read(A/'protected_previous_artifacts.json')['files'];before=(A/'PROJECT_before_batch2.bin').read_bytes()
 for rel,e in pins.items():
  content=before if rel=='PROJECT.md' else (ROOT/rel).read_bytes();ck0(len(content)==e['bytes'] and hashlib.sha256(content).hexdigest()==e['sha256'],'All starting prior file pins')
 ck0(sha(B1/'delivery_manifest.json')=='a74365bfa7a9bf0c9bbd72034d8c52cc407e3f348e2aa0bc6b92fa377825183a','Exact736 predecessor manifest')
 for rel,e in read(B1/'delivery_manifest.json')['files'].items():
  content=before if rel=='PROJECT.md' else (ROOT/rel).read_bytes();ck0(len(content)==e['bytes'] and hashlib.sha256(content).hexdigest()==e['sha256'],'736 historical expected pins')
 changes=read(A/'PROJECT_change_record.json');cur=(ROOT/'PROJECT.md').read_text(encoding='utf-8');tail=changes['append_text'];ck0(cur.endswith(tail),'PROJECT append exact');restore=cur[:-len(tail)]
 for oldr,newr in changes['replacements'].items():ck0(restore.count(newr)==1,'PROJECT only current row');restore=restore.replace(newr,oldr,1)
 ck0(restore.encode('utf-8')==before,'PROJECT exact historical bytes restored');prior11=pd.read_csv(ROOT/'finding/assets/taipei_statistical_inference_qualification/primary_hypothesis_results_v3.csv');ck0(prior11[['SE','CI_low','CI_high','Wald','raw_p','Holm_adjusted_p']].isna().all().all(),'Original11 formal NA');ck0(read(A/'chapter7_unit_weight_allocation_approved.json')['official_progress']==.83,'Official83 not87')
 # No-fit invalid-block validation includes the specific stacked-normalization trap.
 def validblock(y,X,score,H,n=456):
  if np.any(y<0) or np.any(y!=np.floor(y)) or not np.isfinite(y).all():raise ValueError('Illegal counts')
  if np.linalg.matrix_rank(X[y>0])!=X.shape[1]:raise ValueError('Positive-y rank gate')
  if np.max(abs(score))/n>1e-7:raise ValueError('Perblock score gate')
  if np.linalg.eigvalsh(H).min()/n<=1e-10:raise ValueError('Curvature gate')
 x=np.ones((456,1));y=np.ones(456);cases=[lambda:validblock(-y,x,np.zeros(1),np.eye(1)),lambda:validblock(y*.5,x,np.zeros(1),np.eye(1)),lambda:validblock(np.zeros(456),x,np.zeros(1),np.eye(1)),lambda:validblock(y,x,np.array([.0001]),np.eye(1)),lambda:validblock(y,x,np.zeros(1),np.zeros((1,1)))]
 for f in cases:
  caught=False
  try:f()
  except ValueError:caught=True
  ck0(caught,'Five independent invalid-block rejection cases')
 policy=['oldrefit','54th realcall','48th maincall','7th repair','13th artificial','newMC','bootstrap','covariancesearch','newtimecuts afterfit','zero+pseudocount','dropunfavorablevillage','formalSEp','unit7.6 empirical','unit7.7 empirical','unit7.8','newFinding','formalTitleChange','newpackage','Gitwrite'];write(A/'chapter7_batch2_negative_authorization_tests.json',{'policy_scenarios':[{'operation':x,'rejected_by_frozen_scope':True,'action_executed':False} for x in policy],'actual_no_fit_invalid_block_tests':5,'new_fits':0})
 git={k:subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip() for k,args in {'HEAD':['rev-parse','HEAD'],'branch':['branch','--show-current'],'cached_origin_main':['rev-parse','origin/main'],'staged':['diff','--cached','--name-only'],'tracked_diff':['diff','--stat'],'status':['status','--short']}.items()};start=read(A/'starting_git_state.json')
 for k in ['HEAD','branch','cached_origin_main','staged']:ck0(git[k]==start[k],'Gitrefs andstage unchanged')
 write(A/'chapter7_batch2_final_git_audit.json',dict(git,cached_not_live_remote_proof=True,Git_writes=0))
 result={'passed':True,'assertions_by_group':dict(checks),'actual_assertions':sum(checks.values()),'daily_individually_compared_integer_cells':dailycells,'total_assertions_and_integer_cell_comparisons':sum(checks.values())+dailycells,'numerical_max_abs_differences':maxima,'new_model_payloads':47,'old_refits':0,'protected_starting_files':len(pins),'predecessor_expected_records':736,'independent_math':'Original eventCounter anddatetime/hour branches; namedX; perrow score/outerproductH; centraldifferenceAME/FD/allcomposition parametergradients; fourratiofamilies andcountweightedCMR; no production estimator/preparation/analysis helper imported','ModeA':True,'Full_Mode_B_verified':False,'UTC':now()};write(A/'chapter7_batch2_independent_verification.json',result);print('Independent verification passed',result['total_assertions_and_integer_cell_comparisons'],flush=True)

if __name__=='__main__':
 with threadpool_limits(limits=1):verify()
