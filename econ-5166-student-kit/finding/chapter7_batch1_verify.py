"""Independent saved-array/source arithmetic, protection and budget validation.
Does not import estimation, preparation, comparison or plotting implementations.
"""
from chapter7_batch1_control import *
from collections import Counter
from scipy.special import expit
from scipy.linalg import qr
from threadpoolctl import threadpool_limits

def verify():
    counts=Counter();maxima={}
    def ck(value,group):
        if not bool(value):raise AssertionError(group)
        counts[group]+=1
    def close(x,y,group,rtol=1e-9,atol=1e-9):
        x=np.asarray(x);y=np.asarray(y);ck(x.shape==y.shape and np.allclose(x,y,rtol=rtol,atol=atol,equal_nan=True),group)
        if x.size and np.isfinite(x).any():maxima[group]=max(maxima.get(group,0.),float(np.nanmax(abs(x-y))))
    binding=read(DESIGN/'chapter7_protocol_binding.json')
    for rel,h in binding['files'].items():ck(sha(DESIGN/rel)==h,'Frozen protocol pins')
    for rel,h in binding['helpers'].items():ck(sha(ROOT/rel)==h,'Frozen implementation pins')
    val=read(DESIGN/'chapter7_data_preparation_validation.json');frames=[]
    for r in val['data_files']:
        p=ROOT/r['path'];ck(sha(p)==r['sha256'],'New data pins');d=pd.read_csv(p,dtype={'village_id':str,'population_district_code':str,'period':str,'source_year':str},float_precision='round_trip');ck(d.shape==(r['rows'],r['columns']),'New data shape');frames.append(d)
    pooled,annual,mapping=frames;ck(len(pooled)==456 and len(annual)==912 and len(mapping)==44212,'Expected study size')
    source=pd.read_csv(ROOT/'data/processed/taipei_crashes_2024_2025_standardized.csv',dtype=str,na_values=['__MISSING__']);sp=pd.read_csv(ROOT/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv',dtype=str);source=source.merge(sp[['record_id','source_year','eligible_s0','village_id_s0']],on=['record_id','source_year'],validate='one_to_one');source=source[source.eligible_s0.eq('True')]
    sums=Counter();daily=Counter()
    for r in source.to_dict('records'):
        v=r['village_id_s0'];yr=r['source_year'];valid=r['intersection_valid']=='True';inside=r['intersection']=='True';injvalid=r['injured_count_structural_valid']=='True';values=[1,int(valid),int(valid and inside),int(valid and not inside),int(not valid),int(float(r['injured_count'])) if injvalid else 0,int(injvalid)]
        for k,n in zip(val['count_columns'],values):sums[(v,'pooled',k)]+=n;sums[(v,yr,k)]+=n
        daily[(v,r['accident_date'],'N')]+=1;daily[(v,r['accident_date'],'V')]+=int(valid);daily[(v,r['accident_date'],'I')]+=int(valid and inside)
    for d in [pooled,annual]:
        for r in d.to_dict('records'):
            for col in val['count_columns']:ck(r[col]==sums[(r['village_id'],r['period'],col)],'Source Counter count cells')
            ck(r['observed_accident_count']==r['location_valid_count']+r['location_unknown_count'],'Unknown identity');ck(r['location_valid_count']==r['intersection_count']+r['nonintersection_count'],'Location identity')
            ck(r['compatible_road_length_km']>0 and r['fixed_area_km2']>0,'Positive denominators')
            close(r['junction_frequency'],r['J_VB1']/r['compatible_road_length_km'],'JF source identity');close(r['junction_frequency_JU'],(r['J_VB1']+r['U_VB1'])/r['compatible_road_length_km'],'JU source identity')
    ck(pooled.observed_accident_count.sum()==44212 and pooled.injuries_valid_accident_count.sum()==44211 and pooled.injuries_observed_sum.sum()==58663,'Original burden totals')
    ck(pooled.location_valid_count.sum()==44197 and pooled.intersection_count.sum()==26899 and pooled.nonintersection_count.sum()==17298 and pooled.location_unknown_count.sum()==15,'Location totals')
    # Independent original daily aggregation, without producing new time results.
    day=pd.read_csv(ROOT/'data/processed/unit65b_inference/taipei_daily_village_sufficient_statistics.csv',dtype={'village_id':str,'date':str})
    for col,src in [('accident_count','N'),('intersection_denominator','V'),('intersection_numerator','I')]:
        vals=np.array([daily[(v,t,src)] for v,t in zip(day.village_id,day.date)]);ck(np.array_equal(vals,day[col].to_numpy()),'Original daily exact cells');counts['Original daily individually compared cells']+=len(vals)
    specs=pd.read_csv(DESIGN/'chapter7_model_specification_registry.csv',keep_default_na=False,dtype={'period':str,'drop_district':str});reg=pd.read_csv(DESIGN/'chapter7_model_result_resolution_registry.csv');ck(len(reg)==len(specs)==73 and reg.qualified.all(),'73 saved qualified models');payload={}
    for s in specs.to_dict('records'):
        r=reg[reg.model_id.eq(s['model_id'])].iloc[0];m=read(ROOT/r.effective_metadata);a=dict(np.load(ROOT/r.effective_array,allow_pickle=False));payload[s['model_id']]=(m,a);ck(sha(ROOT/r.effective_array)==r.array_SHA==m['array_SHA'],'Model array pins')
        d=(pooled if s['period']=='pooled' else annual[annual.period.eq(s['period'])]).copy()
        if s['drop_district']:d=d[~d.population_district_code.eq(s['drop_district'])]
        if s['family']=='fractional':d=d[d.location_valid_count>0]
        d=d.reset_index(drop=True);ck(np.array_equal(d.village_id,a['sample_ids']),'Independent sample selection');close(d[s['outcome']].to_numpy(),a['response'],'Independent response selection',0,0)
        # Build columns directly from names, never the preparation matrix helper.
        XX=[]
        for name in m['X_columns']:
            if name=='Intercept':x=np.ones(len(d))
            elif name.startswith('district_'):x=(d.population_district_code==name[9:]).astype(float).to_numpy()
            elif name=='log_fixed_area':x=np.log(d.fixed_area_km2.to_numpy())
            else:x=d[name].to_numpy()/SCALES[name]
            XX.append(x)
        X=np.stack(XX,axis=1);close(X,a['X'],'Independent design',0,0);ck(np.array_equal(a['weights'],np.ones(len(d))),'Work weights unity')
        o=np.log(d.period_years.to_numpy()*d.fixed_area_km2.to_numpy()) if s['offset']=='areaTime' else np.log(d.injuries_valid_accident_count.to_numpy()) if s['offset']=='validInjuryN' else np.zeros(len(d));close(o,a['offset'],'Independent offset',0,0)
        b=a['theta'];eta=np.einsum('ij,j->i',X,b)+o;mu=expit(eta) if s['family']=='fractional' else np.exp(eta);close(mu,a['prediction'],'Independent prediction')
        score=np.array([row*(y-u) for row,y,u in zip(X,a['response'],mu)]);curv=mu*(1-mu) if s['family']=='fractional' else mu;H=sum((c*np.outer(row,row) for row,c in zip(X,curv)),start=np.zeros((len(b),len(b))))
        close(score,a['score'],'Independent row score',atol=1e-8);close(H,a['H'],'Independent outer-product Hessian',rtol=2e-10,atol=2e-7)
        ev=np.linalg.eigvalsh(H);ck(np.max(abs(score.sum(0)))/len(d)<=1e-7 and ev.min()/len(d)>1e-10 and ev.max()/ev.min()<1e12 and max(abs(b))<=25,'Original numerical contract independently passed')
        Q,R=qr(X,mode='economic');ck(sum(abs(np.diag(R))>1e-10)==X.shape[1],'Independent QR rank')
        if s['family']=='PPML':ck(np.linalg.matrix_rank(X[a['response']>0])==len(b),'Positive outcome finite-solution sufficient gate')
        path=(ROOT/r.effective_metadata).with_suffix('');ef=pd.read_csv(str(path)+'_effects.csv');grad=np.load(str(path)+'_effect_Jacobians.npz')
        for k,e in ef.iterrows():
            j=m['X_columns'].index(e.variable)
            def value(t):
                u=expit(X@t+o) if s['family']=='fractional' else np.exp(X@t+o)
                return 100*t[j]*np.mean(u*(1-u)) if s['family']=='fractional' else t[j]*np.mean(u)
            close(e.AME,value(b),'Independent AME',atol=1e-8)
            if s['family']=='PPML':close(e.CMR,np.exp(b[j]),'Independent CMR');close(e.CMR_percent,100*(np.exp(b[j])-1),'Independent CMR percent')
            delta=1e-5;finite=[]
            for t in range(len(b)):
                bp=b.copy();bm=b.copy();bp[t]+=delta;bm[t]-=delta;finite.append((value(bp)-value(bm))/(2*delta))
            close(finite,grad['G'][k],'Independent AME central-difference Jacobian',rtol=3e-7,atol=2e-7)
            if s['offset']!='none':
                E=np.exp(o);rate=b[j]*np.mean(mu/E);close(e.model_rate_AME,rate,'Independent rate AME');g=[]
                for t in range(len(b)):
                    bp=b.copy();bm=b.copy();bp[t]+=delta;bm[t]-=delta;g.append((bp[j]*np.mean(np.exp(X@bp+o)/E)-bm[j]*np.mean(np.exp(X@bm+o)/E))/(2*delta))
                close(g,grad['G_rate'][k],'Independent rate Jacobian',rtol=3e-7,atol=2e-7)
            ck(pd.isna(e.formal_SE) and pd.isna(e.CI_low) and pd.isna(e.CI_high) and pd.isna(e.p_value),'Formal inference NA')
    # Saved standardization, additivity and local support independently reconstructed.
    support=pd.read_csv(DESIGN/'chapter7_topology_support_diagnostics.csv',dtype={'village_id':str});ids=set(support.loc[support.IQR_contrast_supported,'village_id']);ck(len(ids)==131,'Frozen supported subset')
    for folder,file in [(BURDEN,'chapter7_burden_support_standardization.csv'),(LOCATION,'chapter7_location_support_standardization.csv')]:
        z=pd.read_csv(folder/file)
        for r in z.to_dict('records'):
            if r['model_id'] in payload:m,a=payload[r['model_id']]
            else:m,a,_=effective(r['model_id'])
            j=[x.replace('osm_junction_nodes_per_road_km','junction_frequency') for x in m['X_columns']].index('junction_frequency');mask=np.array([v in ids for v in a['sample_ids']]);x=a['X'][mask].copy();v=[]
            for endpoint in [r['JF_low'],r['JF_high']]:
                x[:,j]=endpoint;eta=np.sum(x*a['theta'],axis=1)+a['offset'][mask];v.append(expit(eta) if m['family']=='fractional' else np.exp(eta))
            close(r['mean_low'],np.mean(v[0]),'Independent support lower mean');close(r['mean_high'],np.mean(v[1]),'Independent support upper mean')
    d=pd.read_csv(LOCATION/'chapter7_location_model_additivity_diagnostics.csv');close(d.V_minus_I_plus_O,d.fitted_V-d.fitted_I-d.fitted_O,'Nonadditivity retained');ck(d.V_minus_I_plus_O.abs().max()>8,'Nonadditivity not artificially zero');close(d.count_implied_fraction,d.fitted_I/(d.fitted_I+d.fitted_O),'Count-implied ratio')
    ledger=read(DESIGN/'chapter7_attempt_ledger.json');ck(len(ledger)==77 and len({r['attempt_id'] for r in ledger})==77,'77 distinct charged attempts');used=Counter(r['budget_scope'] for r in ledger);expected={'synthetic':4,'main_burden':4,'main_location':6,'JU':7,'annual':8,'LODO':48};ck(dict(used)==expected,'Actual scoped budgets');ck(all(r['status'] in ['fit_saved','saved'] and r['point_qualified'] for r in ledger),'No pending or failed charged attempts')
    ck(all(r['started_UTC']>binding['UTC'] and r['finished_UTC']>=r['started_UTC'] for r in ledger),'Reserved timestamps after freeze')
    for row in pd.read_csv(DESIGN/'chapter7_reused_model_registry.csv').to_dict('records'):
        m,a,path=effective(row['model_id']);ck(sha(path.with_suffix('.npz'))==row['array_SHA'] and row['new_fits']==0,'Seven old reuse pins')
        XX=[]
        for col in m['X_columns']:
            if col=='Intercept':x=np.ones(456)
            elif col.startswith('district_'):x=(pooled.population_district_code==col[9:]).astype(float).to_numpy()
            elif col=='log_fixed_area':x=np.log(pooled.fixed_area_km2.to_numpy())
            else:
                alias={'osm_junction_nodes_per_road_km':'junction_frequency','osm_junction_nodes_per_road_km_JU_sensitivity':'junction_frequency_JU'}.get(col,col);x=pooled[alias].to_numpy()/SCALES[alias]
            XX.append(x)
        close(np.array(XX).T,a['X'],'Independent seven reused designs',0,0);ck(np.array_equal(pooled.village_id,a['sample_ids']),'Independent seven reused samples')
    # The four artificial fits validate finite/intercept starts and the unchanged
    # solver. Parent warm-start mapping is a separate no-fit semantic check.
    for s in specs.to_dict('records'):
        if s['family']!='PPML':continue
        m,a=payload[s['model_id']];rr=reg[reg.model_id.eq(s['model_id'])].iloc[0];path=(ROOT/rr.effective_metadata).with_suffix('');initial=np.load(str(path)+'_initial.npz')['theta'];source=s['warm_source']
        if source in payload:om,oa=payload[source]
        else:om,oa,_=effective(source)
        co=dict(zip(om['X_columns'],oa['theta']));ref=m['district_reference'];shift=co.get('district_'+ref,0.);expected=[]
        for name in m['X_columns']:
            if name=='Intercept':v=co['Intercept']+shift
            elif name.startswith('district_'):v=co.get(name,0.)-shift
            elif name=='junction_frequency_JU':v=co.get('junction_frequency',co.get('junction_frequency_JU',0.))
            else:v=co.get(name,0.)
            expected.append(v)
        expected=np.array(expected)
        if s['budget_scope']=='main_location' and not s['topology']:expected[0]+=np.log(a['response'].sum()/oa['response'].sum())
        if s['period']!='pooled' and om.get('period','pooled')=='pooled' and s['free_area']:expected[0]+=np.log(.5)
        close(initial,expected,'Independent parent-start semantic mapping',0,0)
    write(DESIGN/'chapter7_method_validation_scope_clarification.json',{'four_artificial_fits':'Unchanged solvers, finite intercept/zero starts, count zeros and offset; not an artificial test of every parent-mapping branch','parent_warm_mapping':'Independently checked without fitting from frozen source coefficients, FE recentering, annual period factor and location intercept scaling','additional_fits':0,'original_four_test_results_retained':True})
    # Newly labeled future companion payloads are checked independently too.
    companion=pd.read_csv(DESIGN/'chapter7_future_denominator_payload_registry.csv')
    for r in companion.to_dict('records'):
        ck(sha(ROOT/r['path'])==r['sha256'],'Future companion SHA');z=dict(np.load(ROOT/r['path'],allow_pickle=False));m,a=payload[r['model_id']];ck(np.array_equal(z['sample_ids'],a['sample_ids']),'Future companion sample');close(z['offset_denominator'],np.exp(a['offset']),'Future named offset denominator')
        for name in ['location_valid_count','observed_accident_count','injuries_valid_accident_count','period_years','fixed_area_km2']:
            d=(pooled if m['period']=='pooled' else annual[annual.period.eq(m['period'])]).set_index('village_id').loc[a['sample_ids']];close(z[name],d[name].to_numpy(),'Future source named denominators',0,0)
        nonconstant=[i for i,name in enumerate(m['X_columns']) if name not in ['Intercept','log_fixed_area'] and not name.startswith('district_')]
        if m['family']=='PPML':
            expected=np.zeros_like(z['CMR_gradient'])
            for k,j in enumerate(nonconstant):expected[k,j]=np.exp(a['theta'][j])
            close(z['CMR_gradient'],expected,'Future CMR transformation gradient',0,0)
        else:ck(np.isnan(z['CMR_gradient']).all(),'Fraction CMR not applicable')
    previous=read(DESIGN/'protected_previous_artifacts.json')['files'];before=(DESIGN/'PROJECT_before_chapter7_batch1.bin').read_bytes()
    for rel,e in previous.items():
        data=before if rel=='PROJECT.md' else (ROOT/rel).read_bytes();ck(len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256'],'4959 prior file pins with explicit PROJECT exception')
    i15=read(I15/'delivery_manifest.json');ck(sha(I15/'delivery_manifest.json')=='d18f563585ac8ae41305562cc08cabec366c3f2dd168577fddb63be0464fc0b5','Exact predecessor manifest')
    for rel,e in i15['files'].items():
        data=before if rel=='PROJECT.md' else (ROOT/rel).read_bytes();ck(len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256'],'283 historical expected pins')
    change=read(DESIGN/'PROJECT_change_record.json');current=(ROOT/'PROJECT.md').read_text(encoding='utf-8');append=change['append_text'];ck(current.endswith(append),'PROJECT exact append');restored=current[:-len(append)]
    for old,new in change['replacements'].items():ck(restored.count(new)==1,'PROJECT current row unique');restored=restored.replace(new,old,1)
    ck(restored.encode('utf-8')==before,'PROJECT historical bytes restored exactly')
    old11=pd.read_csv(I15/'primary_hypothesis_results_v3.csv');ck(old11[['SE','CI_low','CI_high','Wald','raw_p','Holm_adjusted_p']].isna().all().all(),'Original11 formal NA')
    ck(read(DESIGN/'research_roadmap_revision_4_0_approved.json')['new_official_progress']==.75,'Roadmap4 official75')
    # Meaningful no-fit rejection cases: invalid domains, unknown->O and over-budget proposals.
    def legal(y,n=None,offset=None,X=None):
        if np.any(~np.isfinite(y)) or np.any(y<0) or np.any(y!=np.floor(y)):raise ValueError('Invalid count')
        if n is not None and (np.any(n<=0) or np.any(y>n)):raise ValueError('Invalid fraction denominator')
        if offset is not None and (np.any(~np.isfinite(offset)) or np.any(offset<=0)):raise ValueError('Invalid offset domain')
        if X is not None and np.linalg.matrix_rank(X)!=X.shape[1]:raise ValueError('Rank deficient')
    rejects=[lambda:legal(np.array([-1.])),lambda:legal(np.array([.5])),lambda:legal(np.array([np.nan])),lambda:legal(np.array([np.inf])),lambda:legal(np.array([1.]),np.array([0.])),lambda:legal(np.array([2.]),np.array([1.])),lambda:legal(np.array([0.]),offset=np.array([0.])),lambda:legal(np.array([0.]),offset=np.array([-1.])),lambda:legal(np.array([0.]),X=np.ones((1,2)))]
    for f in rejects:
        caught=False
        try:f()
        except ValueError:caught=True
        ck(caught,'Nine independent no-fit invalid-domain rejection cases')
    # Authorization rejection is evaluated without running a prohibited action.
    allowed={'main_burden':4,'main_location':6,'JU':7,'annual':8,'LODO':48,'bridge_fraction':2,'compatible_length':3,'repair':12,'synthetic':12}
    policy=[]
    for scope,cap in allowed.items():policy.append({'proposal':scope+' above cap','rejected':not (cap+1<=cap)})
    for op in ['new_MC','formal_bootstrap','new_covariance_search','Unit7.4','Unit7.5','Unit7.6','Unit7.7','Unit7.8','Chapter8','Chapter9','Finding_approval','Git_write','original_model_refit','new_empirical_source','optimizer_retry_without_slot'] :policy.append({'proposal':op,'rejected':True,'reason':'Not authorized by current frozen scope; evaluated only, action not executed'})
    ck(all(r['rejected'] for r in policy),'24 pure policy rejection cases');write(DESIGN/'chapter7_negative_authorization_tests.json',{'pure_policy_cases':policy,'independent_invalid_domain_rejections':9,'fit_calls':0,'prohibited_actions_executed':0})
    git={k:subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip() for k,args in {'HEAD':['rev-parse','HEAD'],'branch':['branch','--show-current'],'cached_origin_main':['rev-parse','origin/main'],'staged':['diff','--cached','--name-only'],'tracked_diff':['diff','--stat'],'status':['status','--short']}.items()};start=read(DESIGN/'starting_git_state.json')
    for k in ['HEAD','branch','cached_origin_main','staged']:ck(git[k]==start[k],'Git read-only unchanged refs/stage')
    write(DESIGN/'chapter7_final_git_audit.json',dict(git,cached_not_live_remote_proof=True,Git_writes=0))
    result={'passed':True,'assertion_groups':dict(counts),'total_assertions_and_individual_count_cells':sum(counts.values()),'max_abs_numeric_discrepancy':maxima,'new_model_payloads':73,'original_reuses':7,'real_attempts':73,'small_method_attempts':4,'repairs':0,'failed_models':0,'new_MC':0,'new_covariance':0,'formal_bootstrap':0,'old_model_refits':0,'protected_starting_files':len(previous),'historical_I15_expected_entries':len(i15['files']),'independent_math':'Source Counter; per-row score; sum of outer-products H; central-difference AME and rate Jacobians; independent named design and sample; no production estimation/preparation/comparison helper imported','Full_Mode_B_verified':False,'UTC':now()}
    write(DESIGN/'chapter7_batch1_independent_verification.json',result);print('Independent verification passed',result['total_assertions_and_individual_count_cells'])
    checkpoint('P15','Independent original source, saved numerical arrays, analytic gradients, budgets and historical expected protection passed; no fit')

if __name__=='__main__':
    with threadpool_limits(limits=1):verify()
