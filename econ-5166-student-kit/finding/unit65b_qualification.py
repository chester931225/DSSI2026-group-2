"""Aggregate saved MC attempts and apply frozen gates. Never fit or draw."""
from unit65b_control import *
from unit65b_diagnostics import contrasts,restrictions
from association_methods.unit65b_synthetic_inference import wilson
import sqlite3

def aggregate():
    assert read(A/'monte_carlo_complete.json')['attempted']==14000
    protocol=read(A/'unit65b_inference_validation_protocol.json');allrows=[];fail=[];checks=0
    for f in sorted((A/'MC_cells').glob('*.jsonl')):
        seal=read(f.with_suffix('.complete.json'));assert sha(f)==seal['SHA']
        seen=set()
        for line in f.read_text(encoding='utf-8').splitlines():
            row=json.loads(line);assert row['fit_id'] not in seen;seen.add(row['fit_id']);checks+=1
            if not row.get('qualified') or not row['results']:fail.append({k:row.get(k) for k in ['fit_id','model_id','scenario','truth','rep','status','score','error']})
            for result in row['results']:allrows.append({k:row[k] for k in ['fit_id','model_id','scenario','truth','rep']}|result)
        assert len(seen)==250
    assert checks==14000
    df=pd.DataFrame(allrows);type1=[];coverage=[];perf=[];gate_rows=[];attempts=250
    for (pc,method,s,truth),d in df.groupby(['contrast_id','method','scenario','truth'],sort=True):
        nvalid=int(d.cov_valid.sum());reject=int((d.reject&d.cov_valid).sum());covered=int((d.covered&d.cov_valid).sum());invalid=attempts-nvalid
        p=reject/attempts;cov=covered/attempts;lo,hi=wilson(reject,attempts);wlo,whi=wilson(reject+invalid,attempts);clo,chi=wilson(covered,attempts)
        common=dict(contrast_id=pc,model_id=d.model_id.iloc[0],method=method,scenario=s,truth=truth,attempts=attempts,valid=nvalid,invalid=invalid,valid_fraction=nvalid/attempts)
        type1.append(common|dict(reject_N=reject,rejection_rate=p,conditional_valid_rejection=reject/nvalid if nvalid else None,worst_case_invalid_as_reject=(reject+invalid)/attempts,MCSE=np.sqrt(p*(1-p)/attempts),Wilson_low=lo,Wilson_high=hi,worst_case_Wilson_high=whi,metric='TypeI' if truth=='null' else 'Power'))
        coverage.append(common|dict(covered_N=covered,coverage=cov,conditional_valid_coverage=covered/nvalid if nvalid else None,MCSE=np.sqrt(cov*(1-cov)/attempts),Wilson_low=clo,Wilson_high=chi,region='Pointwise scalar coefficient95' if d.df.iloc[0]==1 else 'Joint df4 coefficient95 ellipsoid',failures_are_uncovered=True))
        passes_cov=cov>=.925 and clo>=.90;passes_type=truth!='null' or ((reject+invalid)/attempts<=.075 and whi<=.10);valid_gate=nvalid/attempts>=.99
        gate_rows.append(common|dict(type1_pass=passes_type,coverage_pass=passes_cov,valid_fraction_pass=valid_gate,all_pass=passes_type and passes_cov and valid_gate))
        for quantity,ecol,tcol,vcol in [('coefficient','estimate','true','coefficient_variance'),('AME','AME','true_AME','AME_variance')]:
            estimates=np.array(d[ecol].tolist());truevalues=np.array(d[tcol].tolist());variances=np.array(d[vcol].tolist());assert estimates.shape==truevalues.shape==variances.shape
            for j in range(estimates.shape[1]):
                values=estimates[:,j];true=truevalues[:,j];var=variances[:,j];ok=np.isfinite(values)&np.isfinite(var)&(var>0);se=np.sqrt(var[ok]);emp=float(np.std(values,ddof=1));meanse=float(se.mean()) if len(se) else np.nan;rmse=float(np.sqrt(np.mean((values-true)**2)));component_coverage=int(np.sum(ok&(np.abs(values-true)<=1.95996398454*np.sqrt(np.where(ok,var,np.nan)))))/attempts
                pl,ph=wilson(round(component_coverage*attempts),attempts)
                perf.append(common|dict(quantity=quantity,component=j,valid_quantity_N=int(ok.sum()),empirical_SD=emp,empirical_SD_approx_MCSE=emp/np.sqrt(2*(len(values)-1)),mean_estimated_SE=meanse,mean_SE_MCSE=float(np.std(se,ddof=1)/np.sqrt(len(se))) if len(se)>1 else None,SE_bias=meanse-emp,SE_ratio=meanse/emp if emp else None,bias=float(np.mean(values-true)),RMSE=rmse,average_CI_width=2*1.95996398454*meanse,component_coverage=component_coverage,coverage_Wilson_low=pl,coverage_Wilson_high=ph,CI_scope='componentwise, not simultaneous; joint4 primary coverage separately',failed_quantity_fraction=1-len(se)/attempts))
        if d.CMR.notna().any():
            vals=d.CMR.to_numpy(float);true=d.CMR_true.to_numpy(float);perf.append(common|dict(quantity='CMR',component=0,valid_quantity_N=nvalid,empirical_SD=float(vals.std(ddof=1)),RMSE=float(np.sqrt(np.mean((vals-true)**2))),average_CI_width=float(d.CMR_CI_width.mean()),component_coverage=cov,coverage_Wilson_low=clo,coverage_Wilson_high=chi,CI_scope='Exp of original scalar coefficient interval; same coverage, not delta CMR Wald'))
    csv('monte_carlo_type1_error.csv',type1);csv('monte_carlo_coverage.csv',coverage);csv('monte_carlo_se_performance.csv',perf);csv('monte_carlo_failure_registry.csv',fail,columns=['fit_id','model_id','scenario','truth','rep','status','score','error']);csv('monte_carlo_cell_gate_results.csv',gate_rows)
    G=pd.DataFrame(gate_rows);qual=[]
    for (pc,method),d in G.groupby(['contrast_id','method'],sort=True):
        passed=bool(d.all_pass.all());assert len(d)==8
        qual.append(dict(contrast_id=pc,method=method,target='B',G1='Conditional theory: weak dependence and credible fixed-design array embedding required',G2=True,G3=passed,G3_passed_cells=int(d.all_pass.sum()),G3_total_cells=8,G4=False,status='DIAGNOSTIC_ONLY',reason='Finite-sample gate failed in at least one prespecified important scenario' if not passed else 'MC cells passed, but actual spatial process compatibility/sequence embedding not certified; simulated scenarios are not a proof',formal=False))
    for method,target,reason in [('Temporal_DWB_or_blocks','C','No separate temporal DGP validation including calendar and numerator–denominator dependence; not qualified by spatial MC'),('Spatial_gaussian_score_multiplier','B','No direct nonlinear deterministic-design bootstrap justification; fixed-bread Gaussian law reproduces selected HAC approximation'),('Wild_cluster_bootstrap','B','Independent clusters and nonlinear few-G/joint4 calibration not validated'),('SCPC','B','Linear/scalar framework not extended and validated for original nonlinear/joint4 restrictions')]:
        for pc in contrasts().contrast_id:qual.append(dict(contrast_id=pc,method=method,target=target,G1='Incomplete applicability',G2=None,G3=None,G4=False,status='DEFERRED',reason=reason,formal=False))
    csv('inference_method_qualification_registry.csv',qual);write(A/'inference_method_eligibility_registry.json',{'gates':['G1 theory','G2 numerical','G3 finite sample','G4 actual design and target'],'qualified_formal':0,'entries':qual,'no_p_value_selection':True})
    ck('I10','Frozen finite-sample and target gates applied; no universal or automatic qualification',MC_attempts=14000,coefficient_cell_gates=len(G),formal_qualified_comparisons=0)
    return df

def formal():
    rows=[];R=restrictions()
    for c in contrasts().to_dict('records'):
        m,a,p=effective(c['model_id']);value=R[c['contrast_id']]@a['theta'];c.update(coefficient_point=value.tolist(),SE=None,CI_low=None,CI_high=None,Wald=None,raw_p=None,Holm_adjusted_p=None,substantive_inference_qualified=False,inference_target='A observed conditional description; B formal inference not qualified; C deferred',inference_method='None qualified for current actual design',status='DIAGNOSTIC_ONLY',reason='No method passed all required G1–G4; fixed-design inference is possible in principle, not established here',formal_execution_authorized=True,formal_execution_performed=False,assumptions='Mean-model correctness and spatial process restrictions unverified; permanent heterogeneity not sampled by time blocks',family_size=11,Holm_internal_input=1.0,placeholder_is_not_empirical_p=True)
        rows.append(c)
    csv('primary_hypothesis_results_v3.csv',rows);ck('I11','All original eleven restrictions preserved; actual formal statistics remain NA under unmet gates',formal_tests_executed=0)
    audit=[dict(contrast_id=r['contrast_id'],raw_p=None,internal_placeholder=1.,internal_adjusted=1.,reported_adjusted_p=None,family_size=11,alpha=.05,empirical=False,reason='Unavailable actual p retained as NA; placeholder is accounting only') for r in rows]
    csv('holm_adjustment_audit_v3.csv',audit);ck('I12','Holm fixed family11 retained; no fabricated p or family shrinkage')
    reuse=[]
    for model,task,requirements in [
      ('Future PPML count','道路交會節點數與事故負擔','New positive-y existence/rank, own offset, score/H, score/IF spatial dependence and finite-sample calibration'),
      ('Future fractional response','路口附近／平假日事故比例','Own numerator/denominator, boundary/zero-N domain, complete own score covariance and target-specific MC'),
      ('Future composition','事故型態或空間組成','Mutually exclusive complete classes, own closure/reference, joint restrictions and all-component AME'),
      ('Future rare outcome','稀有事故或稀疏夜間事件','Finite solution/separation, low denominator, effective information, count mean and dependence calibration'),
      ('Future support contrast','群組差異或不典型里比較','Define contrasts before results, common support/leverage, dependence-aware joint family'),
      ('Road-source changed model','新路口／道路規格','Definition, compatible length/area, isolated source provenance, new specification and budget authorization')]:
        reuse.append(dict(future_model=model,possible_task=task,reusable='Target A/B/C distinction; exact input/fit/result IDs; projected RVR/GVG gates; fixed family/NA rules; charged artificial validation and finite-sample reporting',must_revalidate=requirements,automatic_transfer=False,current_method_status='No formally qualified universal method',execution_authorized=False))
    csv('chapter7_inference_reuse_matrix.csv',reuse);write(A/'chapter7_inference_readiness_protocol.json',{'Chapter7_execution_authorized':False,'reusable_framework_only':True,'matrix':reuse,'minimum_gates':['Define target','Verify own data/denominators and point solution','Derive own scores/IF and restrictions','Audit dependence and support','Validate theory and finite sample for that design','Freeze family and method before actual inference','Retain failures and uncertainty not covered'],'permanent_spatial_uncertainty':'Not covered by temporal resampling conditional on place effects'})
    text='''# Chapter 7 推論準備契約（僅框架，未授權執行）

先區分有限觀測描述、固定設計空間過程與固定城市時間過程。不得將任何方法直接跨模型移用，亦不將時間重抽樣解釋為永久空間異質性的抽樣。

每個新模型需自行確認資料／分母／完整類別、有限點解、score與Hessian、RVR或GVG、空間或時間相依及有效資訊，再凍結相容DGP、方法、原限制與多重比較家族。未通過理論、數值、有限樣本、實際設計四閘門時，正式SE／CI／p保持NA。

可重用本輪精確SHA、結果版本mapping、原始限制、閉合與失敗處理及預算追蹤方式。不能重用一個共同頻寬或臨界值當作未來稀有事件、夜間、路口、群組或新拓樸模型的已驗證推論。現有有界條件點估計可作證據整合；本次未進行Chapter7估計、Finding核准或Roadmap改寫。
'''
    (A/'chapter7_inference_requirements.md').write_text(text,encoding='utf-8');ck('I13','Future-model inference requirements saved; no Chapter7 substantive work')

def budget():
    db=sqlite3.connect(A/'simulation_accounting.sqlite');ledger=pd.read_sql_query('SELECT * FROM attempts',db);ledger.to_csv(A/'unit65b_simulation_ledger.csv',index=False);counts=ledger.scope.value_counts();ops=read(A/'extra_covariance_ledger.json')
    rows=[('Historical real attempts',222,222,'Preserved; no new real fits'),('New real refits',0,0,'No observed optimizer calls'),('New substantive real models',0,0,'No new equations'),('Artificial method fits',int(counts.get('method',0)),28,'Every base/perturb full artificial fit charged'),('Monte Carlo artificial fits',int(counts.get('MC',0)),28000,'Includes failures and reservations; no retry'),('Extra real full HAC covariance evaluations',len(ops),14,'Seven models x two added bandwidths'),('Formal bootstrap families',0,2,'Deferred by frozen method selection'),('Formal bootstrap draws per method/model',0,1999,'No actual draws'),('Real bootstrap complete refits',0,0,'Prohibited')]
    csv('unit65b_computational_budget.csv',[dict(scope=s,used=u,cap=c,qualification=q) for s,u,c,q in rows]);assert all(u<=c for _,u,c,_ in rows)

if __name__=='__main__':aggregate();formal();budget()
