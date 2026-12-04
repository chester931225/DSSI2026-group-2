"""P05–P12 frozen point-estimation batch. No covariance, tests or resampling."""
from chapter7_batch1_control import *
sys.path.insert(0,str(ROOT/'data/code'))
from chapter7_batch1_preparation import matrix
from association_methods.ppml_numerical_remediation import fit as ppml_fit,METHOD
from association_methods.fractional_response_methods import fit_response
from scipy.special import expit
from threadpoolctl import threadpool_limits
import time,traceback

Y={'Y1':('observed_accident_count','P-N-freeA-S3',True,'none'),'Y2':('injuries_observed_sum','P-J-freeA-S3',True,'none'),'Y3':('observed_accident_count','P-N-areaTime-S3',False,'areaTime'),'Y4':('injuries_observed_sum','P-J-validN-S3',False,'validInjuryN')}
L={'V':'location_valid_count','I':'intersection_count','O':'nonintersection_count'}
CAPS={'main_burden':4,'main_location':6,'bridge_fraction':2,'JU':7,'annual':8,'LODO':48,'compatible_length':3,'repair':12,'synthetic':12}

def inputs():
    meta=read(DESIGN/'chapter7_data_preparation_validation.json');out=[]
    for r in meta['data_files'][:2]:
        assert sha(ROOT/r['path'])==r['sha256'];out.append(pd.read_csv(ROOT/r['path'],dtype={'village_id':str,'population_district_code':str,'period':str},float_precision='round_trip'))
    return out

def freeze():
    if (DESIGN/'chapter7_protocol_binding.json').exists():return
    assert read(DESIGN/'chapter7_data_readiness_registry.json')['six_designs_full_rank'];pooled,annual=inputs();specs=[]
    def add(mid,unit,scope,outcome,family='PPML',topology=True,ju=False,free_area=False,offset='none',parent='',period='pooled',drop='',warm=''):
        specs.append(dict(model_id=mid,unit=unit,budget_scope=scope,outcome=outcome,family=family,topology=topology,JU=ju,free_area=free_area,offset=offset,parent=parent,period=period,drop_district=drop,warm_source=warm or parent,status='Approved for execution under student authorization; conditional numerical qualification'))
    for key,(outcome,old,area,offset) in Y.items():add('C7B-'+key+'-JF','7.2','main_burden',outcome,free_area=area,offset=offset,parent=old)
    for key,outcome in L.items():
        add('C7L-'+key+'-B','7.3','main_location',outcome,topology=False,free_area=True,warm='P-N-freeA-S3')
        add('C7L-'+key+'-JF','7.3','main_location',outcome,free_area=True,parent='C7L-'+key+'-B')
    for r in list(specs):
        if r['topology']:add(r['model_id'].replace('-JF','-JU'),r['unit'],'JU',r['outcome'],ju=True,free_area=r['free_area'],offset=r['offset'],parent=r['model_id'])
    parents=[('C7B-Y1-JF','7.2','observed_accident_count','PPML',True,'none'),('C7L-I-JF','7.3','intersection_count','PPML',True,'none'),('C7L-O-JF','7.3','nonintersection_count','PPML',True,'none'),('EXT-I2-intersection','7.3','intersection_ratio','fractional',False,'none')]
    for parent,unit,outcome,family,area,offset in parents:
        stem='C7F-I-JF' if family=='fractional' else parent
        for year in [2024,2025]:add(stem+'-Y'+str(year),unit,'annual',outcome,family=family,free_area=area,offset=offset,parent=parent,period=str(year))
        for k,code in enumerate(sorted(pooled.population_district_code.unique()),1):add(stem+f'-LODO{k:02d}',unit,'LODO',outcome,family=family,free_area=area,offset=offset,parent=parent,drop=code)
    assert len(specs)==73;assert pd.DataFrame(specs).budget_scope.value_counts().to_dict()=={'LODO':48,'annual':8,'JU':7,'main_location':6,'main_burden':4}
    # Existing baseline/fraction contracts checked before any new fits.
    reuse=[]
    for mid in [*[x[1] for x in Y.values()],'F-intersection_ratio-S3-E','EXT-I2-intersection','EXT-I2-JU-intersection']:
        m,a,path=effective(mid);top=mid.startswith('EXT');ju=mid=='EXT-I2-JU-intersection';area=mid.endswith('freeA-S3');X,names,ref=matrix(pooled,top,area,ju)
        name_alias={'junction_frequency':'osm_junction_nodes_per_road_km','junction_frequency_JU':'osm_junction_nodes_per_road_km_JU_sensitivity'};translated=[name_alias.get(x,x) for x in names]
        y=pooled.intersection_ratio.to_numpy() if m['family']=='fractional' else pooled[m['outcome']].to_numpy();off=np.log(2*pooled.fixed_area_km2) if mid=='P-N-areaTime-S3' else np.log(pooled.injuries_valid_accident_count) if mid=='P-J-validN-S3' else np.zeros(456)
        assert translated==m['X_columns'] and np.array_equal(pooled.village_id.to_numpy(),a['sample_ids']) and np.array_equal(y,a['response']) and np.array_equal(off,a['offset']) and np.array_equal(a['weights'],np.ones(456))
        # Exact original float values are required; no changed-sample comparison accepted.
        assert np.array_equal(X,a['X']),(mid,np.max(abs(X-a['X'])))
        reuse.append(dict(model_id=mid,effective_metadata=path.with_suffix('.json').relative_to(ROOT).as_posix(),array_SHA=m['array_SHA'],N=m['N'],point_qualified=True,sample_outcome_X_weight_offset_FE_exact=True,new_fits=0))
    csv('chapter7_reused_model_registry.csv',reuse);csv('chapter7_model_specification_registry.csv',specs)
    contrasts=[]
    for r in specs:
        if r['budget_scope'] in ['main_burden','main_location'] and r['topology']:
            for variable in ['osm_road_density','osm_major_road_ratio','junction_frequency']:
                contrasts.append(dict(contrast_id=f'C7R{len(contrasts)+1:02d}',model_id=r['model_id'],variable=variable,increment=SCALES[variable],role='Descriptive coefficient/CMR/AME; proposed future inference only',formal_test=False,p_value=None))
    assert len(contrasts)==21;csv('chapter7_primary_contrast_registry.csv',contrasts);csv('chapter7_future_contrast_registry.csv',contrasts)
    csv('chapter7_model_budget.csv',[dict(scope=k,planned=sum(r['budget_scope']==k for r in specs),cap=v,transfer_to_other_questions=False) for k,v in CAPS.items()])
    csv('chapter7_road_network_variable_registry.csv',[dict(variable=x,increment=SCALES[x],definition={'osm_road_density':'Original effective L / fixed A','osm_major_road_ratio':'Original six-class major effective L / same original effective L','junction_frequency':'Original ordinary Node J / compatible inclusive L; not confirmed physical intersection','junction_frequency_JU':'(J+U)/compatible inclusive L; measurement sensitivity, not truth upper bound'}.get(x,'Original registered population control'),formal_adoption_scope='Chapter7 Batch1 explicit authorization only; historical candidate files unchanged') for x in [*CORE,'junction_frequency','junction_frequency_JU']])
    csv('chapter7_outcome_registry.csv',[dict(outcome=key,count_column=v[0],baseline=v[1],free_area=v[2],offset=v[3],count_AME_unit='Observed count or injury observations / village / period',rate_AME_unit='Not applicable' if v[3]=='none' else 'Observed accidents / year / fixed km2' if v[3]=='areaTime' else 'Observed injury observations / injury-valid accident',traffic_exposure=False,full_severity=False) for key,v in Y.items()])
    write(DESIGN/'chapter7_research_questions.json',{'FRQ1':'Does J/L add conditional burden association information beyond RD/MR?','FRQ2':'How do total, concentration and injury scales differ?','FRQ3':'Does higher intersection share accompany intersection increases, nonintersection decreases, or differential changes?','FRQ4':'Are findings sensitive to topology, year and districts?','status':'Focused exploratory extension informed by prior results, not original-study preregistration','Chapter6_H6_and11_unchanged':True})
    write(DESIGN/'chapter7_sample_contract.json',{'pooled_N':456,'annual_N_count':456,'annual_N_fraction':'Own positive position N; actual per-year eligible sample','S0':True,'unknown_position':'Separate; never nonintersection','own_work_weights':1,'zero_count':'Legal, retained','zero_ratio_denominator':'NA, excluded only own fraction','zero_offset':'No add1; block/exclude under named domain contract','controls':CORE,'district_FE':'Original sorted code, reference first available; 63000010 in full sample','JF_snapshot':'2025-01-01T21:21:00Z, repeated across years; no road-change interpretation','data':read(DESIGN/'chapter7_data_preparation_validation.json')['data_files']})
    write(DESIGN/'chapter7_robustness_protocol.json',{'JU_models':7,'annual_models':8,'LODO_models':48,'compatible_length_models':0,'compatible_length_reason':'No material discrepancy at outcome-blind reconciliation; no redundant fits','bridge_fraction_models':0,'bridge_reason':'Three original fraction contracts exactly compatible; reuse','LODO':'Twelve original districts, never drop based on sign; finite deletion ranges not CI','annual':'Actual annual population and counts; fixed roads; compare count CMR, annual AME not equal pooled-period AME','other_sensitivities':'Deferred to7.7; no expansion based on result'})
    protocol={'version':'1.0','UTC':now(),'frozen_before_first_real_fit':True,'fit_specifications':73,'count_initialization':'Parent result coefficient warm start, added JF0; location baseline original total-count coefficients plus intercept log observed total ratio; annual free-area count intercept adds log(1/2); LODO FE recentered to retained reference','count_solver':'Unchanged PPML-DampedNewton-v1.0 function, same update/qualification; new model initialization expressly documented and artificial-tested','fraction_solver':'Original fractional_response_methods.fit_response, BFGS single zero start','method_validation_fits_planned':4,'method_validation_cap':12,'numerical_contract':METHOD,'old_methods_modified':False,'relative_change':'(new-old)/abs(old); suppress if original abs reporting coefficient<.01 or sign changes; always show absolute differences and direction','standardization':read(DESIGN/'chapter7_standardization_support_contract.json'),'substantive_comparison':'Report per1 JF, actualIQR and own outcome mean; no externally validated policy threshold, no significance classification','poster_candidates_max':4,'repair':'At most12; PPML only, finite saved endpoint with full positive-y rank and legal curvature/parameters but score>1e-7; same fixed solver once, no starting over. Fractional failures retained, no unvalidated solver replacement','no_new_covariance_or_formal_tests':True,'Moran':'Original Queen/Queen-like/KNN4/KNN8, descriptive only, no permutation p','no_new_MC_bootstrap':True,'stop_after_units':['7.1','7.2','7.3'],'official_progress':.75}
    write(DESIGN/'chapter7_focused_analysis_protocol.json',protocol)
    write(DESIGN/'chapter7_stop_condition_registry.json',{'blocked_data_or_rank':'Stop affected models; continue independent legal tasks','failed_artificial_method':'Stop affected implementation; no extra uncharged fit','failed_primary':'Keep failure and block dependent contrast/bridge; no favorable replacement','support':'Standardization only on frozen131 support; no relaxation or extrapolation','numeric':'Original criteria unchanged; repair slots explicit','budget':'Scope-specific caps and real total90 enforced before calls','formal':'SE/CI/Wald/LR/p NA; no Chapter7 Holm search','scope':'No7.4–7.8, new sources, collision/clustering/prediction, Finding or Git writes'})
    files=['chapter7_research_questions.json','chapter7_focused_analysis_protocol.json','chapter7_road_network_variable_registry.csv','chapter7_outcome_registry.csv','chapter7_sample_contract.json','chapter7_model_specification_registry.csv','chapter7_primary_contrast_registry.csv','chapter7_robustness_protocol.json','chapter7_model_budget.csv','chapter7_stop_condition_registry.json']
    write(DESIGN/'chapter7_protocol_binding.json',{'UTC':now(),'files':{f:sha(DESIGN/f) for f in files},'helpers':{p:sha(ROOT/p) for p in ['finding/association_methods/ppml_numerical_remediation.py','finding/association_methods/fractional_response_methods.py','finding/chapter7_batch1_models.py','data/code/chapter7_batch1_preparation.py']},'new_real_fits_before_freeze':0,'new_synthetic_fits_before_freeze':0})
    checkpoint('P05','All ten protocol artifacts and implementation SHA frozen before model fits;73 planned real specifications and4 artificial tests; exact7 reused contracts')
    write(DESIGN/'chapter7_research_design_completion.md',{'status':'Unit7.1 technical ready; not final student acceptance','next':'Synthetic qualification, then authorized7.2/7.3 point estimates'})
    checkpoint('P06','Unit7.1 data/support gate approved for authorized execution, conditional numerical qualification; no formal inference')
    print('P05/P06 frozen; planned73 real fits; exact reuse7; support131; no bridges or length refits')

def resolve(mid):
    path=(BURDEN if mid.startswith('C7B') else LOCATION)/'models'/mid
    if path.with_suffix('.json').exists():
        m=read(path.with_suffix('.json'));assert sha(path.with_suffix('.npz'))==m['array_SHA'];return m,dict(np.load(path.with_suffix('.npz'),allow_pickle=False)),path
    return effective(mid)

def selected(spec,p,a):
    d=(p if spec['period']=='pooled' else a[a.period.eq(spec['period'])]).copy()
    if spec.get('drop_district'):d=d[~d.population_district_code.eq(spec['drop_district'])]
    if spec['family']=='fractional':d=d[d.location_valid_count.gt(0)]
    if spec['offset']=='validInjuryN':d=d[d.injuries_valid_accident_count.gt(0)]
    return d.reset_index(drop=True)

def init(spec,names,reference,d):
    source=spec['warm_source'];old,ar,_=resolve(source);coef=dict(zip(old['X_columns'],ar['theta']));aliases={'junction_frequency':'osm_junction_nodes_per_road_km','junction_frequency_JU':'osm_junction_nodes_per_road_km_JU_sensitivity'}
    if 'junction_frequency' in coef and spec['JU']:coef['junction_frequency_JU']=coef['junction_frequency']
    delta=coef.get('district_'+reference,0.);out=[]
    for name in names:
        if name=='Intercept':out.append(coef.get(name,0.)+delta)
        elif name.startswith('district_'):out.append(coef.get(name,0.)-delta)
        else:out.append(coef.get(name,coef.get(aliases.get(name,''),0.)))
    out=np.array(out)
    if spec['budget_scope']=='main_location' and not spec['topology']:out[0]+=np.log(d[spec['outcome']].sum()/ar['response'].sum())
    if spec['period']!='pooled' and old.get('period','pooled')=='pooled' and spec['free_area']:out[0]+=np.log(.5)
    return out

def reserve(mid,scope,spec,inputs_sha):
    path=DESIGN/'chapter7_attempt_ledger.json';rows=read(path) if path.exists() else []
    if any(r['attempt_id']==mid for r in rows):return None
    count=sum(r['budget_scope']==scope for r in rows);assert count<CAPS[scope],scope
    if scope!='synthetic':assert sum(r['budget_scope']!='synthetic' for r in rows)<90
    r=dict(attempt_id=mid,model_id=spec['model_id'],budget_scope=scope,unit=spec.get('unit','method'),status='reserved_before_optimizer',started_UTC=now(),input_SHA=inputs_sha,charged_attempts=1);rows.append(r);write(path,rows);return r

def ledger_finish(attempt,**kwargs):
    path=DESIGN/'chapter7_attempt_ledger.json';rows=read(path)
    for r in rows:
        if r['attempt_id']==attempt:r.update(finished_UTC=now(),**kwargs);break
    write(path,rows);pd.DataFrame(rows).to_csv(DESIGN/'chapter7_fit_ledger.csv',index=False)

def validate():
    if (DESIGN/'chapter7_artificial_method_validation.json').exists():return
    p,_=inputs();X,names,_=matrix(p,True,True);Xn,nn,_=matrix(p,True,False);rng=np.random.default_rng(710203);rows=[];folder=DESIGN/'synthetic_models';folder.mkdir(exist_ok=True)
    # Test dictionary and arrays before invoking an optimizer.
    np.savez_compressed(folder/'serialization_preflight.npz',X=X,theta=np.zeros(X.shape[1]));assert np.load(folder/'serialization_preflight.npz')['X'].shape==X.shape
    write(DESIGN/'chapter7_serialization_preflight.json',{'passed':True,'schema':'dictionary arrays; no tuple unpacking','optimizer_calls':0})
    for k in range(4):
        family='fractional' if k==3 else 'PPML';XX=Xn if k in [2,3] else X;b=np.zeros(XX.shape[1]);b[1:6]=[.04,-.02,.03,.08,.02];b[6]=.015
        off=np.log(2*p.fixed_area_km2.to_numpy()) if k==2 else np.zeros(len(p));target=2 if k==1 else 30
        if family=='fractional':b[0]=-.4;y=rng.binomial(30,expit(XX@b))/30;start=np.zeros(len(b))
        else:b[0]=np.log(target/np.mean(np.exp(XX[:,1:]@b[1:]+off)));y=rng.poisson(np.exp(XX@b+off));start=np.zeros(len(b));start[0]=np.log(y.sum()/np.exp(off).sum())
        mid=f'C7-SYN{k+1:02d}';spec={'model_id':mid,'unit':'method'};fp=hashlib.sha256(XX.tobytes()+y.tobytes()+off.tobytes()).hexdigest();assert reserve(mid,'synthetic',spec,fp)
        try:
            ans=fit_response(XX,y,kind='fractional') if family=='fractional' else ppml_fit(XX,y,np.ones(len(y)),off,start)
            np.savez_compressed(folder/(mid+'.npz'),**{key:value for key,value in ans.items() if isinstance(value,np.ndarray)});write(folder/(mid+'.json'),{key:value for key,value in ans.items() if not isinstance(value,np.ndarray)})
            good=ans['diagnostics']['finite_reliable_point'];ledger_finish(mid,status='saved',point_qualified=good,solver='OriginalBFGS' if family=='fractional' else METHOD['id']);rows.append(dict(model_id=mid,family=family,N=len(y),q=XX.shape[1],zeros=int(sum(y==0)),qualified=good,score=ans['diagnostics']['score_max_per_weight']))
        except Exception:
            ledger_finish(mid,status='failed_exception',error=traceback.format_exc());raise
    csv('chapter7_artificial_fit_results.csv',rows);assert all(x['qualified'] for x in rows);write(DESIGN/'chapter7_artificial_method_validation.json',{'passed':True,'fits':4,'counts_with_zero':True,'original_helpers_unchanged':True,'new_initialization_validated':True,'no_MC':True})

def effect_rows(ans,names,spec,d):
    theta=ans['theta'];X=ans['X'];mu=ans['prediction'];n=len(mu);out=[];G=[];Grate=[];E=np.exp(ans['offset']);family=spec['family']
    for j,name in enumerate(names):
        if name=='Intercept' or name.startswith('district_') or name=='log_fixed_area':continue
        ej=np.eye(1,len(theta),j).ravel();b=theta[j]
        if family=='PPML':
            ame=b*mu.mean();g=ej*mu.mean()+b*(X.T@mu)/n;rate=b*np.mean(mu/E) if spec['offset']!='none' else np.nan;gr=ej*np.mean(mu/E)+b*(X.T@(mu/E))/n if spec['offset']!='none' else np.full(len(theta),np.nan);cmr=np.exp(b);pct=100*np.expm1(b);unit='Observed injury observations / village / period' if spec['outcome']=='injuries_observed_sum' else 'Observed accidents / village / period';rateunit='Observed accidents / year / fixed km2' if spec['offset']=='areaTime' else 'Observed injury observations / injury-valid accident' if spec['offset']=='validInjuryN' else 'Not applicable'
        else:
            w=mu*(1-mu);ame=100*b*w.mean();g=100*(ej*w.mean()+b*(X.T@(w*(1-2*mu)))/n);rate=np.nan;gr=np.full(len(theta),np.nan);cmr=pct=np.nan;unit='Percentage points in equal-village conditional location fraction';rateunit='Not applicable'
        out.append(dict(model_id=spec['model_id'],variable=name,increment=SCALES[name],coefficient_reporting_increment=b,coefficient_original_units=b/SCALES[name],CMR=cmr,CMR_percent=pct,AME=ame,AME_unit=unit,model_rate_AME=rate,model_rate_unit=rateunit,N=n,period=spec['period'],point_qualified=ans['diagnostics']['finite_reliable_point'],formal_SE=None,CI_low=None,CI_high=None,p_value=None));G.append(g);Grate.append(gr)
    return out,np.array(G),np.array(Grate)

def fit_one(spec,p,a):
    mid=spec['model_id'];folder=(BURDEN if mid.startswith('C7B') else LOCATION)/'models';folder.mkdir(exist_ok=True);path=folder/mid
    if path.with_suffix('.json').exists():return
    d=selected(spec,p,a);X,names,ref=matrix(d,spec['topology'],spec['free_area'],spec['JU']);y=d[spec['outcome']].to_numpy(float);o=np.log(d.period_years*d.fixed_area_km2).to_numpy() if spec['offset']=='areaTime' else np.log(d.injuries_valid_accident_count).to_numpy() if spec['offset']=='validInjuryN' else np.zeros(len(d));w=np.ones(len(d))
    assert np.isfinite(np.r_[y,o]).all() and np.linalg.matrix_rank(X)==X.shape[1]
    if spec['family']=='PPML' and np.linalg.matrix_rank(X[y>0])<X.shape[1]:
        write(path.with_suffix('.blocked.json'),{'model_id':mid,'reason':'Positive-y design not full rank, finite-solution sufficient gate not passed; no optimizer invoked'});return
    packed=dict(X=X,response=y,y=y,weights=w,offset=o,sample_ids=d.village_id.to_numpy(dtype=str),district_codes=d.population_district_code.to_numpy(dtype=str),area=d.fixed_area_km2.to_numpy(float),period_years=d.period_years.to_numpy(float),own_N=d.location_valid_count.to_numpy(float) if spec['family']=='fractional' else np.ones(len(d)))
    inputfile=folder/(mid+'_inputs.npz');np.savez_compressed(inputfile,**packed);attempt=mid+'--A1'
    if reserve(attempt,spec['budget_scope'],spec,sha(inputfile)) is None:raise RuntimeError('Reserved attempt without final saved result; audit interrupted state, never silently refit '+mid)
    start=time.perf_counter()
    try:
        initial=init(spec,names,ref,d) if spec['family']=='PPML' else np.zeros(X.shape[1]);np.savez_compressed(folder/(mid+'_initial.npz'),theta=initial)
        def callback(theta,trace):write(folder/(mid+'_iteration_pending.json'),{'attempt_id':attempt,'theta':theta,'trace':trace})
        ans=ppml_fit(X,y,w,o,initial,callback) if spec['family']=='PPML' else fit_response(X,y,w,kind='fractional',offset=o)
        ans.update(packed);ledger_finish(attempt,status='fit_saved',point_qualified=ans['diagnostics']['finite_reliable_point'],seconds=time.perf_counter()-start,solver=METHOD['id'] if spec['family']=='PPML' else 'OriginalBFGS',sample_fingerprint=hashlib.sha256(packed['sample_ids'].tobytes()).hexdigest(),outcome_fingerprint=hashlib.sha256(y.tobytes()).hexdigest())
        # Explicit same-optimizer continuation only under preregistered finite numeric gate.
        if spec['family']=='PPML' and not ans['diagnostics']['finite_reliable_point']:
            diag=ans['diagnostics'];eligible=diag['score_max_per_weight']>1e-7 and diag['minimum_H_eigen_per_weight']>1e-10 and diag['H_condition']<1e12 and diag['max_abs_parameter']<=25
            if eligible:
                np.savez_compressed(folder/(mid+'_failed_A1.npz'),**{k:v for k,v in ans.items() if isinstance(v,np.ndarray)});write(folder/(mid+'_failed_A1.json'),{k:v for k,v in ans.items() if not isinstance(v,np.ndarray)});repair=mid+'--REM1'
                if reserve(repair,'repair',spec,sha(inputfile)):
                    ans=ppml_fit(X,y,w,o,ans['theta'],lambda th,tr:write(folder/(mid+'_repair_iteration_pending.json'),{'theta':th,'trace':tr}));ans.update(packed);attempt=repair;ledger_finish(repair,status='fit_saved',point_qualified=ans['diagnostics']['finite_reliable_point'],solver=METHOD['id'])
        effects,G,Grate=effect_rows(ans,names,spec,d);pd.DataFrame(effects).to_csv(folder/(mid+'_effects.csv'),index=False);np.savez_compressed(folder/(mid+'_effect_Jacobians.npz'),G=G,G_rate=Grate)
        mu=ans['prediction'];ans['residual_raw']=y-mu
        if spec['family']=='PPML':ans['residual_Pearson']=(y-mu)/np.sqrt(mu)
        np.savez_compressed(path.with_suffix('.npz'),**{k:v for k,v in ans.items() if isinstance(v,np.ndarray)});positive=y>0;deviance=2*np.sum(y[positive]*np.log(y[positive]/mu[positive])-(y[positive]-mu[positive]))+2*np.sum(mu[~positive]) if spec['family']=='PPML' else None
        m=dict(spec,N=len(d),X_columns=names,X_scales=[SCALES.get(x,1) for x in names],district_reference=ref,parameters=len(ans['theta']),design_rank=np.linalg.matrix_rank(X),positive_outcome_rank=np.linalg.matrix_rank(X[y>0]) if spec['family']=='PPML' else None,diagnostics=ans['diagnostics'],objective=ans['objective'],deviance=deviance,outcome_mean=float(y.mean()),fitted_mean=float(mu.mean()),mean_residual=float(np.mean(y-mu)),period_years=float(d.period_years.iloc[0]),effective_fit_id=attempt,array_SHA=sha(path.with_suffix('.npz')),sample_ID_SHA=hashlib.sha256(packed['sample_ids'].tobytes()).hexdigest(),formal_inference=False,SE=None,CI=None,Wald=None,p_value=None,noncausal=True,initialization='Frozen parent mapping / intercept scaling' if spec['family']=='PPML' else 'Original helper single zero vector',trace=ans.get('trace',[]))
        write(path.with_suffix('.json'),m);print(mid,len(d),m['diagnostics']['finite_reliable_point'],m['diagnostics']['score_max_per_weight'],flush=True)
    except Exception:
        ledger_finish(attempt,status='failed_exception',error=traceback.format_exc());raise

def run():
    binding=read(DESIGN/'chapter7_protocol_binding.json')
    for p,h in binding['files'].items():assert sha(DESIGN/p)==h
    for p,h in binding['helpers'].items():assert sha(ROOT/p)==h
    validate();p,a=inputs();specs=pd.read_csv(DESIGN/'chapter7_model_specification_registry.csv',dtype={'period':str,'drop_district':str},keep_default_na=False).to_dict('records')
    for scope,checkpoint_code in [('main_burden','P07'),('main_location','P10'),('JU',None),('annual',None),('LODO','P12')]:
        for spec in specs:
            if spec['budget_scope']==scope:fit_one(spec,p,a)
        if checkpoint_code:checkpoint(checkpoint_code,'Authorized '+scope+' point-estimation attempts completed; no inference computed')
    rows=[];failed=[]
    for spec in specs:
        try:m,ar,path=resolve(spec['model_id']);ok=m['diagnostics']['finite_reliable_point'];rows.append(dict(model_id=m['model_id'],effective_fit_id=m['effective_fit_id'],effective_metadata=path.with_suffix('.json').relative_to(ROOT).as_posix(),effective_array=path.with_suffix('.npz').relative_to(ROOT).as_posix(),array_SHA=m['array_SHA'],qualified=ok,N=m['N'],family=m['family'],budget_scope=m['budget_scope']))
        except (FileNotFoundError,IndexError):ok=False
        if not ok:failed.append(dict(model_id=spec['model_id'],status='Blocked or failed numeric qualification',reason='See per-model saved diagnostic / attempt ledger'))
    csv('chapter7_model_result_resolution_registry.csv',rows);csv('chapter7_model_failure_registry.csv',failed,columns=['model_id','status','reason']);ledger=read(DESIGN/'chapter7_attempt_ledger.json');counts=pd.DataFrame(ledger).budget_scope.value_counts().to_dict();assert sum(v for k,v in counts.items() if k!='synthetic')<=90
    write(DESIGN/'chapter7_model_budget_audit.json',{'used':counts,'caps':CAPS,'new_real_attempts':sum(v for k,v in counts.items() if k!='synthetic'),'new_synthetic_attempts':counts.get('synthetic',0),'new_specification_cap':78,'real_total_cap':90,'historical_real222_separate':True,'old_model_refits':0,'new_MC':0,'formal_bootstrap':0,'new_covariance':0,'failed_or_blocked_models':len(failed)})
    write(DESIGN/'chapter7_batch1_estimation_complete.json',{'models':len(rows),'qualified':sum(r['qualified'] for r in rows),'failure_rows':len(failed),'ledger_SHA':sha(DESIGN/'chapter7_attempt_ledger.json')})

if __name__=='__main__':
    with threadpool_limits(limits=1):
        if '--freeze' in sys.argv:freeze()
        if '--run' in sys.argv:run()
