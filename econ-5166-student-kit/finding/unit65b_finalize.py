"""Independent saved-output audit, clean notebook review, and final seal."""
from unit65b_control import *
import sqlite3,nbformat,re,math
from collections import Counter,defaultdict
from scipy.special import expit,softmax
from scipy.linalg import qr
from scipy.stats import norm

def loadcsv(name):return pd.read_csv(A/name,keep_default_na=False,na_values=[''])

def project():
    old=(A/'PROJECT_before_unit65b.bin').read_bytes();text=old.decode('utf-8');original=text
    current=next(x for x in text.splitlines() if x.startswith('| Current task / target variables |'))
    constraint=next(x for x in text.splitlines() if x.startswith('| Assignment constraints |'))
    newcurrent='| Current task / target variables | Unit6.5B：14人工方法fit與14000 MC完成；原11比較未取得正式推論共同資格，SE／CI／Wald／p皆NA。固定城市與contrast-specific數值閘門已重審，時間bootstrap暫緩。正式進度79%，本次技術交付待人工審查，STOP。 |'
    newconstraint='| Assignment constraints | 原174有效模型／222歷史真實嘗試、6H／11比較與829欄保持；本輪真實refit0、新substantive模型0，額外HAC14／14，人工方法14／28、MC14000／28000。正式bootstrap draws0；Finding、Chapter7/8/9與Git寫入0，進度79%不自動增加。 |'
    text=text.replace(current,newcurrent,1).replace(constraint,newconstraint,1)
    layer=read(A/'temporal_layer_validation.json');rows=[]
    for path,h,role in [(layer['date_village_path'],layer['date_village_SHA'],'原11比較日×里充分統計333336×18'),(layer['city_path'],layer['city_SHA'],'同一充分統計城市731日彙總')]:
        rows.append(f'| [{Path(path).name}]({path}) | [共用資料文件](data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb) | [處理Notebook](data/code/prepare_unit65b_daily_sufficient_statistics.ipynb)／[實際producer](data/code/unit65b_temporal_preparation.py) | {role} | 原S0既有來源之隔離重表達；非新研究變數 | 731日來源存在；keys／T5閉合／15計數pooled及annual恢復；不宣稱現實通報完整 | `{h}` |')
    tail='''

## Unit 6.5B — 推論資格與有限樣本驗證（2026-12-03）

學生明示授權本輪獨立預算與方法設計。原174有效模型及所有歷史端點完整保持；固定城市不是推論不可能，kernel自身對角與低維RVR／GVG應單獨檢查。原11個cluster低維限制數值均合法，不等於12群或跨區相依已解決。

14人工方法fit、14000 MC人工估計完成，7模型×4空間DGP×null／alternative×250；全部數值合格，但88組比較×方法沒有任何組通過全部8個預定cell。原Wendland1km TypeI範圍3.6%–22.8%，最低coverage77.2%；未按p或SE挑方法。原11正式SE／CI／Wald／p及Holm仍NA，不當無關聯。時間共同block缺獨立時間DGP驗證而Deferred。新增14真實HAC covariance位置，無真實fit或正式bootstrap。

來源731日均有紀錄，建立兩份隔離充分統計並恢復原15計數欄pooled／annual；不變更原來源、分母、T5／碰撞定義或研究問題。16圖、正式分析Notebook及兩份資料Notebook均以ModeA saved-output乾淨review；FullModeB／跨機器未驗證。原資料品質、交通暴露及因果限制保持。

[正式Notebook](finding/taipei_statistical_inference_qualification.ipynb)／[完成報告](report/taipei-statistical-inference-qualification-completion.md)／[Chapter6資格報告](report/chapter6-final-inference-qualification-report.md)／[3分鐘摘要](report/taipei-unit65b-three-minute-summary.md)／[學生交接](finding/assets/taipei_statistical_inference_qualification/chapter6_final_student_decision_handoff_v3.json)。

### Data Artifacts — Unit 6.5B

| Data file | Documentation | Producing notebook / code | Role | Definition | Validation | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''+ '\n'.join(rows)+'''

### Key Contributions — Unit 6.5B（Pending）

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定職責，個別人工工作未確認）；Codex協助 | 本輪方法閱讀、閘門重審、日充分統計、人工／MC驗證、圖表、Notebook、獨立核對與交接 | 待提交；學生VS Code自行檢閱／stage／commit／push；Codex無Git寫入，cached origin非即時push證據 |

整體Orange是技術研究資格，不是人工驗收。Unit6.4／6.5／6.5A／6.5B與教授／全組審查Pending，正式進度79%；83%／88%須對應人工驗收。僅交付Chapter7可重用框架，未執行Chapter7／8／9、新Finding或方法擴張。I15完成後STOP。
'''
    text+=tail;(ROOT/'PROJECT.md').write_bytes(text.encode('utf-8'));write(A/'PROJECT_change_record.json',{'starting_SHA':hashlib.sha256(old).hexdigest(),'replacements':{current:newcurrent,constraint:newconstraint},'append_bytes':len(tail.encode('utf-8')),'only_two_current_rows_and_append':True})

def criteria():
    request=(A/'authorized_request.txt').read_text(encoding='utf-8').splitlines();start=next(i for i,s in enumerate(request) if s.startswith('1\t') and 'Unit 6.5A Checkpoint' in s);criteria=[]
    for line in request[start:]:
        m=re.match(r'^(\d+)\t(.+)$',line)
        if m and int(m[1])<=50:criteria.append((int(m[1]),m[2]))
        if len(criteria)==50:break
    assert [n for n,_ in criteria]==list(range(1,51))
    statuses={9:'Qualified pass',10:'Qualified pass',21:'Qualified pass',24:'Qualified pass',27:'Qualified pass',33:'Not Applicable',34:'Qualified pass',35:'Blocked',36:'Pass',37:'Fail',38:'Qualified pass',44:'Qualified pass'}
    qualifications={9:'有條件理論路徑與部分原文取得限制明列；非所有定理已完整核對',10:'時間DWB平穩／smooth mean條件明列，季節／跨年適用未驗證',21:'候選比較完成；bootstrap／SCPC有限理由Deferred',24:'14人工fit數值／導數通過；不等於相依bootstrap校準',27:'14000次固定計畫完成；事前250次/cell而非建議500，Wilson揭露精度',33:'正式bootstrap Deferred，未產生draw，不能宣稱已驗證其重抽樣涵蓋率',34:'14人工fit含7對1%小擾動one-step對照；僅局部數值資格',35:'理論與實際固定設計／相依範圍尚不足以核准原11比較',36:'點解／Hessian／contrast-specific variance等數值核對通過，非coverage資格',37:'全部88比較×方法至少一個重要cell未達原門檻；如實Fail',38:'原11完整更新；正式SE／CI／Wald／p依資格NA，未真的做正式檢定',44:'只交接可重用框架；未來模型須自己重驗，Chapter7未執行'}
    rows=[dict(number=n,criterion=c,status=statuses.get(n,'Pass'),evidence='unit65b_independent_verification.json; exact saved outputs and frozen protocol',qualification=qualifications.get(n,'本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。')) for n,c in criteria]
    csv('unit65b_technical_acceptance_50.csv',rows)

def audit():
    checks=Counter();details=[]
    def check(ok,group,what):
        if not bool(ok):raise AssertionError((group,what))
        checks[group]+=1
    protected=read(A/'protected_artifact_registry.json')['files']
    for rel,v in protected.items():check((ROOT/rel).stat().st_size==v['bytes'] and sha(ROOT/rel)==v['sha256'],'protected_prior_files',rel)
    check(sha(R25/'delivery_manifest.json')=='152e7017b9ae55f0d51db4dc59dad41ae25d3d31fb47dadbf795f70aa7d63cec','historical_pins','R25 exact manifest')
    for rel,v in read(R25/'delivery_manifest.json')['files'].items():
        source=A/'PROJECT_before_unit65b.bin' if rel=='PROJECT.md' else ROOT/rel
        check(sha(source)==v['sha256'],'historical_R25_expected',rel)
    changes=read(A/'PROJECT_change_record.json');cur=(ROOT/'PROJECT.md').read_text(encoding='utf-8');prefix=cur[:len(cur)-changes['append_bytes']] # Chinese chars != bytes: reconstruct bytes below.
    b=(ROOT/'PROJECT.md').read_bytes();b=b[:-changes['append_bytes']];s=b.decode('utf-8')
    for old,new in changes['replacements'].items():check(s.count(new)==1,'PROJECT','single current row');s=s.replace(new,old,1)
    check(s.encode('utf-8')==(A/'PROJECT_before_unit65b.bin').read_bytes(),'PROJECT','historical prefix restored exactly')
    binding=read(A/'inference_protocol_binding.json');check(sha(A/'unit65b_inference_validation_protocol.json')==binding['protocol_SHA'],'protocol','unchanged frozen protocol')
    for p,h in read(A/'simulation_implementation_binding.json')['files'].items():check(sha(ROOT/p)==h,'immutable_simulation_code',p)
    layer=read(A/'temporal_layer_validation.json');daily=pd.read_csv(ROOT/layer['date_village_path'],dtype={'village_id':str});city=pd.read_csv(ROOT/layer['city_path']);counts=[r['column'] for r in layer['checks']]
    for p,h in layer['sources'].items():check(sha(ROOT/p)==h,'source_SHA',p)
    check(sha(ROOT/layer['date_village_path'])==layer['date_village_SHA'],'source_SHA','daily saved bytes');check(sha(ROOT/layer['city_path'])==layer['city_SHA'],'source_SHA','city saved bytes')
    check(len(daily)==333336 and not daily.duplicated(['date','village_id']).any(),'daily_domain','key');check(daily[counts].ge(0).all().all(),'daily_domain','nonnegative');check((daily[counts].to_numpy()==np.floor(daily[counts].to_numpy())).all(),'daily_domain','integer')
    check(daily[[f'T5_{k}_count' for k in range(5)]].sum(axis=1).eq(daily.T5_n).all(),'daily_domain','simplex counts closure')
    # Independent accumulation with dictionaries, rather than producer groupby/reindex.
    pooled=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',dtype={'village_id':str});annual=pd.read_csv(ROOT/'data/processed/association/taipei_association_annual.csv',dtype={'village_id':str});sums=defaultdict(lambda:np.zeros(15,dtype=np.int64));years=defaultdict(lambda:np.zeros(15,dtype=np.int64));dates=defaultdict(lambda:np.zeros(15,dtype=np.int64))
    for date,vid,*values in daily[['date','village_id',*counts]].itertuples(index=False,name=None):
        z=np.array(values,dtype=np.int64);sums[vid]+=z;years[(int(date[:4]),vid)]+=z;dates[date]+=z
    for r in pooled.to_dict('records'):
        for j,c in enumerate(counts):check(sums[r['village_id']][j]==r['observed_accident_count' if c=='accident_count' else c],'pooled_recovery',f'{r["village_id"]}/{c}')
    for r in annual.to_dict('records'):
        for j,c in enumerate(counts):check(years[(r['year'],r['village_id'])][j]==r['observed_accident_count' if c=='accident_count' else c],'annual_recovery',f'{r["village_id"]}/{c}')
    for r in city.to_dict('records'):check(np.array_equal(dates[r['date']],np.array([r[c] for c in counts])),'city_recovery',r['date'])
    # Independent rowwise nonlinear score/curvature checks, no producer estimator/helper.
    primary=loadcsv('primary_hypothesis_results_v3.csv');R=dict(np.load(B27/'primary11_restriction_matrices.npz'));reg=pd.read_csv(R25/'chapter6_model_result_resolution_registry.csv')
    check(len(reg)==174 and reg.effective_qualified.all(),'effective_registry','174 effective qualified, no ID replacement')
    for mid in primary.model_id.unique():
        rr=reg[reg.model_id.eq(mid)].iloc[0];m=read(ROOT/rr.effective_metadata);a=dict(np.load(ROOT/rr.effective_array,allow_pickle=False));X=a['X'];q=X.shape[1];t=a['theta'];y=a['response'];n=len(X)
        if m['family']=='composition':
            eta=np.zeros((n,5));eta[:,[0,2,3,4]]=X@t.reshape(4,q).T;p=softmax(eta,axis=1);S=np.concatenate([X*(y[:,k]-p[:,k])[:,None] for k in [0,2,3,4]],axis=1);H=np.zeros((4*q,4*q))
            for xi,pi in zip(X,p[:,[0,2,3,4]]):H+=np.kron(np.diag(pi)-np.outer(pi,pi),np.outer(xi,xi))
        else:
            mu=np.exp(X@t+a['offset']) if m['family']=='PPML' else 1/(1+np.exp(-(X@t+a['offset'])));S=X*(y-mu)[:,None];w=mu if m['family']=='PPML' else mu*(1-mu);H=sum((wi*np.outer(xi,xi) for wi,xi in zip(w,X)),start=np.zeros((q,q)))
        check(np.allclose(S,a['score'],rtol=2e-10,atol=2e-10),'observed_score',mid);check(np.allclose(H,a['H'],rtol=1e-10,atol=1e-7),'observed_curvature',mid);check(np.max(np.abs(S.sum(0)))/n<=1e-7,'observed_point_threshold',mid)
        check(np.linalg.matrix_rank(X)==q,'observed_design',mid)
        for row in primary[primary.model_id.eq(mid)].to_dict('records'):check(np.allclose(R[row['contrast_id']]@t,json.loads(row['coefficient_point'])),'original_R_and_points',row['contrast_id'])
    band=loadcsv('spatial_bandwidth_diagnostics.csv');cluster=band[band.family.eq('district_cluster')];check(len(cluster)==11 and cluster.contrast_numeric_qualified.all(),'contrast_gate','11 lowdim cluster contrasts positive')
    check((cluster.full_covariance_rank<cluster.full_parameters).all(),'contrast_gate','full covariance singular distinct')
    check(len(read(A/'extra_covariance_ledger.json'))==14,'budget','14 extra real positions')
    # Independent HC sandwich/contrast arithmetic on saved synthetic validation payloads.
    protocol=read(A/'unit65b_inference_validation_protocol.json');D=dict(np.load(A/'simulation_fixed_design.npz',allow_pickle=False))
    for mi,m in enumerate(protocol['models']):
        mid=m['model_id'];X=D[mid+'__X'];theta=D[mid+'__null'];q=X.shape[1]
        check(np.isfinite(X).all() and np.isfinite(D[mid+'__offset']).all(),'synthetic_design',mid);check(np.linalg.matrix_rank(X)==q,'synthetic_design',mid+'rank')
        for truth in ['null','alternative']:
            b=D[mid+'__'+truth];check(np.max(np.abs(b))<=25,'synthetic_design','fixed finite parameters')
        for pc in primary[primary.model_id.eq(mid)].contrast_id:check(np.max(np.abs(R[pc]@theta))==0,'synthetic_null',pc)
        b=dict(np.load(A/'synthetic_validation'/f'm{mi}_base.npz'));p=b['prediction'];t=b['theta'];y=b['y']
        S=np.concatenate([X*(y[:,k]-p[:,k])[:,None] for k in [0,2,3,4]],axis=1) if m['family']=='composition' else X*(y-p)[:,None]
        check(np.allclose(S,b['score'],atol=1e-12),'synthetic_score',mid)
        meat=sum((np.outer(x,x) for x in S),start=np.zeros((len(t),len(t))))*len(X)/(len(X)-len(t));bread=np.linalg.solve(b['H'],np.eye(len(t)));V=bread@meat@bread.T
        for pc in primary[primary.model_id.eq(mid)].contrast_id:
            u=np.linalg.solve(b['H'],R[pc].T);projected=S@u;direct=sum((np.outer(v,v) for v in projected),start=np.zeros((len(R[pc]),len(R[pc]))))*len(X)/(len(X)-len(t))
            check(np.allclose(direct,R[pc]@V@R[pc].T,rtol=1e-9,atol=1e-11),'synthetic_sandwich_identity',pc);check(np.linalg.eigvalsh(direct)[0]>0,'synthetic_joint_positive',pc)
        if m['family']=='composition':check(np.allclose(p.sum(axis=1),1) and np.allclose(y.sum(axis=1),1),'synthetic_simplex','T5')
    # Every MC reservation is charged; independently recount scalar tests and all indicators.
    db=sqlite3.connect(A/'simulation_accounting.sqlite');ledger=pd.read_sql_query('SELECT * FROM attempts',db);check(len(ledger[ledger.scope.eq('MC')])==14000,'budget','MC exact');check(len(ledger[ledger.scope.eq('method')])==14,'budget','method exact');check(ledger.fit_id.is_unique and ledger.status.eq('score_met').all() and ledger.error.isna().all(),'ledger','no missing, duplicates or failed fits')
    counters=defaultdict(Counter);values=defaultdict(list);fitseen=set();scalar_tests=0
    for path in sorted((A/'MC_cells').glob('*.jsonl')):
        check(sha(path)==read(path.with_suffix('.complete.json'))['SHA'],'MC_cell_seals',path.name)
        for line in path.read_text(encoding='utf-8').splitlines():
            row=json.loads(line);check(row['fit_id'] not in fitseen,'MC_unique_fit',row['fit_id']);fitseen.add(row['fit_id'])
            check(row['qualified'] and row['score']<=1e-7 and row['results'],'MC_result_numerical',row['fit_id'])
            for z in row['results']:
                key=(z['contrast_id'],z['method'],row['scenario'],row['truth']);counter=counters[key];counter['attempt']+=1;counter['valid']+=int(z['cov_valid']);counter['reject']+=int(z['reject'] and z['cov_valid']);counter['covered']+=int(z['covered'] and z['cov_valid']);values[key].append((z['estimate'],z['true'],z['coefficient_variance']))
                if z['df']==1:
                    var=z['coefficient_variance'][0];reject=abs(z['estimate'][0])/math.sqrt(var)>1.959963984540054;covered=abs(z['estimate'][0]-z['true'][0])/math.sqrt(var)<=1.959963984540054
                    check(reject==z['reject'] and covered==z['covered'],'MC_scalar_decision',row['fit_id']+'/'+z['contrast_id']);scalar_tests+=1
    T=loadcsv('monte_carlo_type1_error.csv');C=loadcsv('monte_carlo_coverage.csv');G=loadcsv('monte_carlo_cell_gate_results.csv')
    for r in T.to_dict('records'):
        v=counters[(r['contrast_id'],r['method'],r['scenario'],r['truth'])];check(v['attempt']==r['attempts']==250 and v['valid']==r['valid'] and v['reject']==r['reject_N'],'MC_rate_counts',str(r));ph=v['reject']/250;check(abs(ph-r['rejection_rate'])<1e-12,'MC_rate_counts','rate')
        # Wilson inversion of score-test formula implemented independently.
        z=norm.ppf(.975);d=1+z*z/250;mid=(ph+z*z/500)/d;hw=z*math.sqrt(ph*(1-ph)/250+z*z/(4*250**2))/d;check(abs(mid-hw-r['Wilson_low'])<1e-12 and abs(mid+hw-r['Wilson_high'])<1e-12,'MC_Wilson','TypeI/Power')
    for r in C.to_dict('records'):
        v=counters[(r['contrast_id'],r['method'],r['scenario'],r['truth'])];check(v['covered']==r['covered_N'] and abs(v['covered']/250-r['coverage'])<1e-12,'MC_coverage_counts',str(r))
    check(not G.groupby(['contrast_id','method']).all_pass.all().any(),'MC_gate','No complete8-cell passes')
    for r in primary.to_dict('records'):check(all(pd.isna(r[k]) for k in ['SE','CI_low','CI_high','Wald','raw_p','Holm_adjusted_p']) and r['family_size']==11 and r['Holm_internal_input']==1,'formal_NA_Holm',r['contrast_id'])
    # Executable negative validators: no forbidden action is attempted.
    def require_budget(used,cap):
        if used>=cap:raise ValueError('budget exhausted')
    def require_variance(V):
        if np.linalg.eigvalsh(V)[0]<=0:raise ValueError('nonpositive restriction variance')
    def require_p(p):
        if p is None or not np.isfinite(p) or not 0<=p<=1:raise ValueError('unavailable empirical p')
    neg=[('method_cap',lambda:require_budget(28,28)),('MC_cap',lambda:require_budget(28000,28000)),('real_cov_cap',lambda:require_budget(14,14)),('negative_variance',lambda:require_variance(np.array([[-1.]]))),('singular_full5',lambda:require_variance(np.ones((5,5)))),('missing_p',lambda:require_p(None)),('invalid_p',lambda:require_p(1.1))]
    for name,fn in neg:
        rejected=False
        try:fn()
        except ValueError:rejected=True
        check(rejected,'executed_negative_guard',name)
    git={k:subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip() for k,args in {'HEAD':['rev-parse','HEAD'],'branch':['branch','--show-current'],'cached_origin_main':['rev-parse','origin/main'],'staged':['diff','--cached','--name-only'],'tracked_diff':['diff','--name-only'],'status':['status','--short']}.items()};check(git['HEAD']=='07e4c28cae14de444481a502b8728eb9a2b98352' and not git['staged'],'Git','HEAD preserved; stage empty');check(git['tracked_diff'] in ['econ-5166-student-kit/PROJECT.md','PROJECT.md'],'Git','only PROJECT tracked change');write(A/'git_final_state.json',git)
    write(A/'unit65b_independent_verification.json',{'passed':True,'checks_by_group':dict(checks),'total_assertions':sum(checks.values()),'protected_files':len(protected),'MC_scalar_test_decisions_independently_recounted':scalar_tests,'all_MC_joint_coverage_indicators_recounted':True,'all_MC_joint_Wald_not_reconstructed':'Per-replicate off-diagonal contrast covariance and full theta not archived; joint sandwich arithmetic independently validated on saved artificial T5 cases; no uncharged refitting to recreate MC states','policy_scenarios':21,'executed_negative_guards':len(neg),'no_producer_fit_helper_recalled':True,'real_refits':0,'new_covariance_positions_in_this_audit':0,'UTC':now()})
    print('Independent assertions',sum(checks.values()),'protected',len(protected),flush=True)

def review():
    import os,sys,asyncio,time
    TMPROOT=ROOT/'data/temp/unit65b_review'
    for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
        p=TMPROOT/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
    os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1'
    if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    from nbclient import NotebookClient
    before={p:sha(A/p) for p in ['simulation_accounting.sqlite','extra_covariance_ledger.json','monte_carlo_complete.json']};records=[]
    for rel in ['data/code/prepare_unit65b_daily_sufficient_statistics.ipynb','data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb','finding/taipei_statistical_inference_qualification.ipynb']:
        p=ROOT/rel;n=nbformat.read(p,4);start=time.perf_counter();NotebookClient(n,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute();nbformat.write(n,p)
        errors=[o for c in n.cells if c.cell_type=='code' for o in c.get('outputs',[]) if o.output_type=='error'];assert not errors
        records.append({'path':rel,'clean_kernel':True,'kernel':'DSSI Urban Crash','code_cells':sum(c.cell_type=='code' for c in n.cells),'PNG':sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),'errors':len(errors),'seconds':time.perf_counter()-start,'SHA':sha(p),'mode':'Mode A saved-output review','fit_calls':0,'MC_calls':0,'bootstrap_draws':0,'new_covariance_positions':0,'new_Moran':0,'original_environment_ACL_security_changes':False,'Full_Mode_B_verified':False});print(records[-1],flush=True)
    assert all(sha(A/p)==h for p,h in before.items());write(A/'notebook_execution.json',records)

def seal():
    assert read(A/'unit65b_independent_verification.json')['passed'];execution=read(A/'notebook_execution.json');assert len(execution)==3 and all(r['errors']==0 for r in execution)
    criteria();reviewtext='\n\n## 最終實際乾淨執行與獨立驗證\n\n'+pd.DataFrame(execution).to_markdown(index=False)+'\n\n'
    verification=read(A/'unit65b_independent_verification.json');sourcecheck=read(A/'temporal_source_independent_verification.json');assert sourcecheck['passed']
    reviewtext+=f"獨立核對{verification['total_assertions']:,}項通過，保護{verification['protected_files']:,}前序檔與534筆R25歷史expected。另以原事件CSV逐紀錄、不同Counter式與直接hour區間，核對333336日×里列的5,000,040個計數格完全一致。21個政策拒絕情境另列、7個純guard實際拒絕案例。MC scalar決策逐筆重算；joint4的逐次off-diagonal未另存，因此沒有宣稱逐次重建全部joint Wald；獨立T5人工案例確認矩陣與joint算式，MC joint涵蓋指標逐筆計數。所有限制保留，不以未存狀態重擬。\n\n"
    reviewtext+='人工方法測試的1% convex擾動是兩份人工criterion的加權混合；PPML混合反應可為非整數，只核對局部數值近似，不冒充真實計數資料或bootstrap校準。14,000次Monte Carlo的計數及組成計數均由合法整數DGP生成。\n\n乾淨review初次於kernel啟動前遇受限shell的Jupyter暫存連線檔WinError5，尚無cell執行；同一已授權review以既有DSSI kernel通過。只有本輪runtime檔的標準建立，未改既有環境、ACL或安全設定。字型快取提示以本輪process暫存目錄處理；無套件變更。\n\n'
    reviewtext+='### 實際相依範圍與海報使用界線\n\n原係數IF的標準化交叉乘積並無共通的單一截斷距離。PC07／PC09在250m內為.19142／.18937、500–1000m為.03040／.03093、2–4km仍為.01697／.01476；PC11在250m內為.42899，而PC01同區間為−.11644、500–1000m轉為+.01732。完整score各成分分箱值介於−2.86352與2.17575；分箱相對全市二階矩的尺度可超出±1，絕不可當Pearson r或獨立配對相關。遠距離每對的平均較小仍可能有大量配對貢獻；這些描述不能證明1km以外獨立，也不據此重選最佳頻寬。\n\n最終海報可在人工審查後呈現原觀測分布、完整T5、已合格的有界條件點估計、尺度／分母及LODO反證，並明列正式SE／CI／p未取得資格。不能加顯著性星號、把NA寫不顯著，或用本輪人工模擬當真實事故的新Finding。建議在接受此界線後結束本輪Chapter6的方法搜尋；是否正式驗收單元、增加規劃進度或另授權Chapter7由學生決定，不以等待未限定方法搜尋作前提。\n\n'
    reviewtext+=loadcsv('unit65b_technical_acceptance_50.csv').to_markdown(index=False)+'\n\n50項是據實技術／方法資格矩陣。理論／實際相依適用Blocked、有限樣本資格Fail，不以完成數量當正式推論或人工驗收。\n'
    for p in [A/'unit65b_completion_report.md',A/'chapter6_final_inference_qualification_report.md',ROOT/'report/taipei-statistical-inference-qualification-completion.md',ROOT/'report/chapter6-final-inference-qualification-report.md']:
        s=p.read_text(encoding='utf-8');s=s.split('\n\n## 最終實際乾淨執行與獨立驗證')[0];p.write_text(s+reviewtext,encoding='utf-8')
    ck('I15','Final independent verification and clean saved-output reviews complete; STOP',status='completed_pending_student_review',overall='Orange',formal_qualified_comparisons=0,official_progress=.79,method_fits=14,MC_fits=14000,new_real_fits=0,extra_real_covariance=14,formal_bootstrap_draws=0,stop=True)
    # Exact explicit current-unit scope, no inclusion of historical files or temp/runtime caches.
    files=set()
    for p in A.rglob('*'):
        if p.is_file() and p.name not in ['delivery_manifest.json','post_seal_verification.json'] and not p.name.endswith('.pending'):files.add(p)
    for directory in [ROOT/'data/processed/unit65b_inference',ROOT/'references/unit65b_inference']:
        files.update(p for p in directory.rglob('*') if p.is_file())
    for folder in ['finding','data/code','finding/association_methods']:
        files.update(p for p in (ROOT/folder).glob('unit65b_*.py'))
    files.update(ROOT/p for p in ['finding/taipei_statistical_inference_qualification.ipynb','data/code/prepare_unit65b_daily_sufficient_statistics.ipynb','data/code/unit65b_temporal_preparation.py','report/taipei-statistical-inference-qualification-completion.md','report/chapter6-final-inference-qualification-report.md','report/taipei-unit65b-three-minute-summary.md','PROJECT.md'])
    manifest={'unit':'6.5B','UTC':now(),'files':{p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(files)},'excluded':['manifest itself','post_seal_verification.json','runtime caches'],'review_mode':'A','Full_Mode_B_verified':False,'formal_progress':.79,'stop':True};write(A/'delivery_manifest.json',manifest)
    for rel,v in manifest['files'].items():assert (ROOT/rel).stat().st_size==v['bytes'] and sha(ROOT/rel)==v['sha256']
    write(A/'post_seal_verification.json',{'passed':True,'manifest_SHA':sha(A/'delivery_manifest.json'),'entries':len(manifest['files']),'checkpoint':'I15','status':'completed_pending_student_review','next':'STOP','UTC':now()});print('SEALED',len(manifest['files']),sha(A/'delivery_manifest.json'))

if __name__=='__main__':
    if '--project' in os.sys.argv:project()
    if '--audit' in os.sys.argv:audit()
    if '--review' in os.sys.argv:review()
    if '--seal' in os.sys.argv:seal()
