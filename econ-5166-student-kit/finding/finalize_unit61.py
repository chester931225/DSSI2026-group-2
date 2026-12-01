"""Final Unit6.1 integrity / scope audit, minimal PROJECT amendment and STOP handoff.
No true associations, synthetic estimators, Git writes, network or GIS operations.
"""
from pathlib import Path
import ast,json,re,sys,platform,importlib.metadata as metadata
from collections import Counter
import numpy as np,pandas as pd,nbformat
from unit61_control import ROOT,OUT,PREV,PROMPT,PINS,read,save,sha,checkpoint,verify_history,gitstate,BUDGET
from unit61_delivery import REPORT,NB,report

def project():
    p=ROOT/'PROJECT.md';backup=ROOT/'data/temp/unit61/PROJECT_before_unit61.bin';backup.parent.mkdir(parents=True,exist_ok=True)
    if not backup.exists():backup.write_bytes(p.read_bytes())
    original=backup.read_bytes().decode('utf-8-sig');lines=original.splitlines(keepends=True)
    replacements={
    '| Current task / target variables |':'| Current task / target variables | Unit6.1本地技術完成：Revision3.0／六RQ／新題目及Chapter5學生驗收登錄，Finding07限定採用；等里／加權／完整組成／PPML與SpatialHAC人工方法驗證、11比較與175模型提案完成。正式統計協定與Unit6.2–6.5未核准；交付即STOP。 |\n',
    '| Assignment constraints |':'| Assignment constraints | 原資料／1357來源欄位、B2/C4、原M03/M04與名稱及01–06範圍保持；研究變數新增/刪除0，真實相關/模型/殘差0，原模型重fit0，無新GIS／分群／套件／Git寫入。具體H6／方程／樣本／完整組成／空間核與頻寬／推論／Holm／預算仍人工Pending；教授／全組核准未確認。 |\n'}
    positions={}
    for key,new in replacements.items():
        i=next(i for i,line in enumerate(lines) if line.startswith(key));positions[i]=lines[i];lines[i]=new
    base=''.join(lines)
    # Restoring only the two permitted rows recovers the entire old textual prefix.
    check=base.splitlines(keepends=True)
    for i,old in positions.items():check[i]=old
    assert ''.join(check)==original
    prefix='finding/assets/taipei_association_research_design_method_validation/'
    addition='''

## Unit 6.1 — Association Research Design & Statistical Method Validation（2026-12-01）

本次學生明示接受Unit5.8技術、Chapter5最終學生驗收，正式採Revision3.0 F+、六RQ（含修訂RQ5）與中文題目「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」。教授／全組驗收仍未確認；完整統計方程／H6檢定／樣本／推論及6.2–6.5執行仍False。原歷史題目、核准及Pending保持，不覆寫舊文件。

Finding07限定原U57固定456里、2024–2025、M03/M04及全12候選實驗：概念一致性、資訊保留與村里子樣本／事件擾動／年度／平滑可靠性各自解讀，保留K2穩定反證；無讀者實驗、不推廣為所有分群失敗或把年度弱單歸有限N／真實改變。Findings01–06保持原範圍；新Finding08未建立。U58四勘誤正確值：M03 residual0.276797746%、TC20K3 residual1.254306451%、T5K3collisionloss24.940075580pp、locationloss14.638940762pp。

主目標等里比例／完整組成；分母加權僅補充，count每里一列不另加事故權重。5核心X尺度固定為人口10000人/km²、高齡10pp、幼年5pp、道路5km/km²、major10pp；保留原15X全部探索與B2／設施／MRT時點限制，未選入所有條件模型。完整原1357來源欄位條目、833欄union／兩表829欄及分子分母保持；新增／刪除實質與技術研究欄0。TL10原時間與地點共同有效、與碰撞有效子集本次恰同；直接原旗標核對44212／44197，不改定義。

已完成139項獨立人工數值核對（中心差分、closed form、獨立套件及雙迴圈）與93項資料／授權核對（含21負向授權案例）。完整T5/C4等里與加權softmax、Fractional／Grouped／OLS／PPML以及8種相容score covariance／AME算式通過列明案例。數值通過不證明單市456里之模型式空間漸近推論成立。NB2自然alpha導數核對通過，但人工估計未收斂，NB2 SpatialHAC／AME推論保持Blocked；固定alpha GLM不能代替。未搜索新優化器、未放寬容許值。

人工ledger計34保守嘗試＝32實際估計（含解析OLS1、statsmodels NB2內部Poisson初始化1）＋2估計前拒絕，數值優化31；額外Spatialfit0，真實相關／VIF／散點／regression／composition／residual0，原fit0。NB內部呼叫事後由原始碼與保存呼叫確認補登，未假稱另有事前instrument。保存case／warnings／score／H／參數／NPZ，後續恢復重用，未重做已完成擬合。

研究提案含6家族11主限制（7共享主模型）、180探索配對／360係數摘要、REG-S1–4與地理S0–3分開、S4 matched baseline、ownN≥10/20、完整offset／共同分母／FE／失敗停止政策。Wendland1000m與500/2000m對照、Bartlett合法性比較、95%漸近CI／完整Delta／Wald／Holm11固定NA位置均仍待人工採決；不clip eigen／負variance歸0／pinv。有限12區cluster不自動當可靠替代。

未來模型有界提案175：6.3=32（4主28補）、6.4=16（3主13補）、6.5≤127（年度14、LODO84、低N8、S1–S3條件式18、R20現有C3）；含4需再驗證NB2，未來起始值必須重用matched PPML避免隱藏初始化fit。covariance-only≤63，殘差Moran≤44；皆未執行，不作全排列。核准Chapter0–9權重5/12/15/12/9/15/20/5/0/7；原0–5規劃68%，71%只在另採6.1內部3%權重後，非工時／評分／人工比例。

正式[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb)保留教師Background、套件、實際前十筆及全部用變數摘要；乾淨DSSI kernel30 code cells／20PNG／0error／reviewfit0，28研究章節。新20PNG均直接來自已保存人工／設計結果，明示非臺北實證；無HTML。既有Windows kernel連線流程，未改ACL／套件／安全／環境。ModeA；FullModeB／跨機器未驗證，原固定ZIP／權利依賴保持。

1937前序觀測檔、689歷史expected、U58manifest121筆及來源pins不變；PROJECT唯一例外，只替換首組兩列與追加此段，原歷史完整。原Validator不改，3033資料斷言通過後僅歷史HEADguard因學生U58新提交觸發；以本次合法main/HEAD/cachedorigin `f5ccbd666e4e8da9cc443bef6c3414f291f7c277`另核對，無reset/fetch/stage/commit/push，cachedref非即時push證據。本單元均待學生檢閱提交。

### Unit6.1 Data Artifacts（方法與規格資料；不是新增實質研究變數）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''
    entries=[('Primary contrasts','11planned restrictions','primary_contrast_registry.csv','association_hypothesis_registry.json','11rows; no true tests'),('Future model budget','175fit ceiling, not executed','chapter6_model_budget.csv','association_model_specification_registry.json','3unit rows;175unique modelIDs;63cov-only'),('District design readiness','outcome-blind within-X constant flags','district_design_readiness.csv','association_sample_contract.json','12district×5coreX=60rows; no VIF'),('Composition artificial reference','independent numerical comparison','composition_reference_comparison.csv','multivariate_fractional_method_validation.json','1artificial grouped/expanded comparison; no real events published')]
    for name,role,data,doc,verified in entries:
        addition+=f'| {name} | {role} | [{data}]({prefix+data}) | [{doc}]({prefix+doc}) | [處理／驗證程式](finding/unit61_design.py)；[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb) | {verified}；本地技術，方法與實證待核准 | `{sha(OUT/data)}` |\n'
    addition+='''
完整人工NPZ及相應JSON逐筆列於[delivery_manifest](finding/assets/taipei_association_research_design_method_validation/delivery_manifest.json)與synthetic_experiment_registry，皆為人工fixtures，不冒稱新的臺北資料；原兩份association資料bytes／SHA保持，既有Data Artifacts行不改。

### Unit6.1預定分工與實際協助

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA，預定主責） | 研究假說／估計目標／規格／效果量之預定責任；個別人工完成待確認。Codex本輪完成程式／統計／圖／驗證協助，非推定DA人工完成。 | 本單元待學生自行檢閱提交；U58本機提交f5ccbd6已唯讀核對，不據此推定個人工作或即時遠端。 |
| 謝子詮（DE，預定協作） | 資料契約／方法實作／測試與重現之預定責任；個別人工完成待確認。 | 本單元待提交；不由Git作者推定。 |
| 曾翊涵（PM，預定審查） | 研究定位／目的／範圍／報告之預定審查；人工審查未確認。 | 本單元待提交；不推定已審查。 |

正式協定僅[proposed_v1_0](finding/assets/taipei_association_research_design_method_validation/chapter6_association_protocol_proposed_v1_0.json)，無approved統計協定；[完成報告](report/taipei-association-research-design-method-validation-completion.md)、[unit62_handoff](finding/assets/taipei_association_research_design_method_validation/unit62_handoff.json)列人工待決事項。**本單元完成即STOP，不自行開始Unit6.2。**
'''
    bom=b'\xef\xbb\xbf' if backup.read_bytes().startswith(b'\xef\xbb\xbf') else b''
    assert bom+''.join(check).encode('utf8')==backup.read_bytes()
    # Write exact bytes: Windows text newline conversion would double existing CRLF.
    p.write_bytes(bom+(base+addition).encode('utf8'))
    save('PROJECT_update_validation.json',{'only_first_current_focus_constraints_and_append':True,'restoring_two_rows_recovers_entire_old_prefix':True,'restored_old_prefix_bytes_exactly_equal':True,'original_bytes':backup.stat().st_size,'original_sha256':sha(backup),'current_sha256':sha(p),'all_historical_content_retained':True,'contributions_pending_not_inferred':True})

def audit():
    checks=[]
    def ck(name,condition,evidence):
        assert bool(condition),name;checks.append({'check':name,'status':'Pass','evidence':evidence})
    history=verify_history();ck('1937historical observed /689expected preserved',history['previous_observed_files']==1937 and history['historical_expected']==689,'protected_artifact_registry.json')
    for path,h in PINS.items():ck('pinned '+path,sha(ROOT/path)==h,'original expected SHA')
    ledger=read(OUT/'synthetic_experiment_registry.json');calls=ledger['calls'];ck('durable unique34 attempts',len(calls)==len({r['id'] for r in calls})==34,'synthetic_experiment_registry.json');ck('family caps',all(sum(r['family']==f for r in calls)<=cap for f,cap in BUDGET.items()),'frozen40/80/40/40 total200');ck('no unfinished calls',not any(r['status']=='started' for r in calls),'durable status');ck('32 actual estimator calls and2prechecks',sum(r['status'] in ['completed','completed_internal'] for r in calls)==32,'ledger');ck('hidden NB initialization charged',any(r['id']=='P06_NB2_internal_Poisson' for r in calls),'installed source, cached parent call')
    for meta in (OUT/'synthetic_models').glob('*.json'):
        r=read(meta)
        if r['status']=='completed':ck('cached '+meta.stem,sha(meta.with_suffix('.npz'))==r['array_sha256'],meta.name)
    nb=nbformat.read(ROOT/NB,4);receipt=read(OUT/'notebook_execution_analysis.json');ck('clean Notebook receipt',sha(ROOT/NB)==receipt['sha256'] and receipt['clean_kernel'] and receipt['errors']==0,'notebook_execution_analysis.json');ck('30code /20PNG',receipt['code_cells']==30 and receipt['embedded_PNG']==20,NB)
    code='\n'.join(c.source for c in nb.cells if c.cell_type=='code');tree=ast.parse(code);ck('Notebook contains no estimator / association calls',not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'fit','fit_predict','fit_transform','corr','corrcoef','pearsonr','spearmanr'} for n in ast.walk(tree)),NB)
    for f in (ROOT/'finding/association_methods').glob('*.py'):
        tr=ast.parse(f.read_text(encoding='utf8'));ck('pure helper '+f.name,all(isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.Expr)) for n in tr.body),'No import-time file I/O, optimizer, data load or fit')
    runner=ast.parse((ROOT/'finding/validate_association_methods.py').read_text(encoding='utf8'));consts=[n.value for n in ast.walk(runner) if isinstance(n,ast.Constant) and isinstance(n.value,str)];ck('synthetic runner no real analytical path',not any('/data/processed' in s or 'taipei_association_pooled.csv' in s or 'taipei_crashes_' in s for s in consts),'AST literal / dataflow boundary review; not sandbox security proof')
    num=read(OUT/'unit61_independent_numerical_verification.json');ck('139 independent numeric checks',num['test_count']==139 and all(r['status']=='Pass' for r in num['tests']),'includes expected failure recognition; not all estimators converged');ck('NB failure kept',not read(OUT/'synthetic_models/P06_NB2.json')['metadata']['diagnostics']['optimizer_success'],'NB2 spatial/AME inference deferred');ck('NB not claimed spatial validated',next(r for r in read(OUT/'spatial_hac_synthetic_validation.json')['models'] if r['model']=='NB2')['status']=='Requires further validation','spatial_hac_synthetic_validation.json')
    m=read(OUT/'association_model_specification_registry.json')['models'];ck('175 unique futureIDs',len(m)==len({r['model_id'] for r in m})==175,'association_model_specification_registry.json');ck('7 primary /11 contrasts',sum(r['role']=='primary' for r in m)==7 and len(pd.read_csv(OUT/'primary_contrast_registry.csv'))==11,'no per-contrast refits');ck('all future fits unauthorized',all(not r['execution_authorized'] for r in m),'model registry');ck('15 retained X',len(read(OUT/'association_explanatory_registry.json')['variables'])==15,'explanatory registry');ck('original variables preserved',read(PREV/'variable_preservation_summary.json').get('deleted',0)==0,'unchanged inventory+source checks')
    proposal=read(OUT/'chapter6_association_protocol_proposed_v1_0.json');ck('proposal not approved',proposal['approved'] is False and not (OUT/'chapter6_association_protocol_approved_v1_0.json').exists(),'proposed_v1_0 only');ck('all proposal registry hashes current',all(sha(OUT/p)==h for p,h in proposal['core_contracts'].items()),'core_contracts');ck('no6.2–6.5',not any(proposal['execution_authorized'].values()),'proposal')
    geom=read(OUT/'spatial_geometry_readiness.json');ck('456 coordinates / no GIS mutation',geom['coordinate_shape']==[456,2] and not geom['boundary_geometry_modified'],'spatial_geometry_readiness.json');tl=read(OUT/'TL10_denominator_audit.json');ck('TL10 directsource44197',tl['independent_direct_source_flag_recheck']['TL_common']==44197 and tl['independent_direct_source_flag_recheck']['location_collision_validity_mismatches']==0,'original time & location valid flags; coincident collision subset')
    flags=read(OUT/'unit61_negative_authorization_tests.json');ck('21 negativeauth tests',flags['count']==21 and all(r['rejected'] for r in flags['tests']),'local guards, no actual forbidden action')
    for r in read(OUT/'figure_manifest.json')['figures']:ck('figure '+str(r['number']),sha(ROOT/r['path'])==r['sha256'],'20PNG actual outputs and visual contact review')
    gs=gitstate();start=read(OUT/'workspace_preflight.json')['git'];ck('Git HEAD/cache/branch preserved',all(gs[k]==start[k] for k in ['HEAD','cached_origin_main','branch']),'read-only current Git');ck('stage empty',not gs['stage'],'Git diff --cached');ck('only PROJECT tracked diff',all(x.endswith('PROJECT.md') for x in gs['tracked_diff'].splitlines()),'Git diff --name-only')
    save('unit61_final_independent_audit.json',{'checks':checks,'count':len(checks),'data_and_numerical_checks_separate':True,'true_data_correlations_fits':0,'prior_integrity':history,'git':gs,'proof_limits':'Static execution-boundary review and hashes, not proof arbitrary programs cannot bypass local authorization. Model arithmetic tests do not prove empirical inference assumptions.'})
    save('git_final_state.json',gs);return checks

def acceptance():
    txt=PROMPT.read_text(encoding='utf-8-sig');block=txt.split('22. Acceptance Criteria',1)[1].split('各項據實使用',1)[0]
    rows=[(int(m.group(1)),m.group(2).strip()) for line in block.splitlines() if (m:=re.match(r'^(\d+)\s+(.+)$',line))];assert len(rows)==78
    evidence={1:'unit58_final_student_review.json',2:'unit58_final_student_review.json',3:'research_framework_revision_3_0_approved.json',4:'research_framework_revision_3_0_approved.json',5:'research_framework_revision_3_0_approved.json',6:'unit58_final_student_review.json',7:'research_finding_07_approved.json',8:'research_finding_07_approved.json',9:'protected_artifact_registry.json',10:'unit61_final_independent_audit.json',11:'unit61_independent_data_verification.json',12:'association_outcome_registry.json',13:'association_explanatory_registry.json',14:'unit61_independent_data_verification.json',15:'TL10_denominator_audit.json',16:'association_estimand_registry.json',17:'association_estimand_registry.json',18:'statistical_inference_protocol.json',19:'association_hypothesis_registry.json',20:'primary_contrast_registry.csv',21:'exploratory_association_protocol.json',22:'association_model_specification_registry.json',23:'association_sample_contract.json',24:'association_sample_contract.json',25:'association_sample_contract.json',26:'association_sample_contract.json',27:'fractional_response_method_validation.json',28:'fractional_response_method_validation.json',29:'fractional_response_method_validation.json',30:'fractional_response_method_validation.json',31:'multivariate_fractional_method_validation.json',32:'multivariate_fractional_method_validation.json',33:'composition_gradient_hessian_validation.json',34:'multivariate_fractional_method_validation.json',35:'association_marginal_effect_validation.json',36:'model_failure_policy.json',37:'count_model_method_validation.json',38:'count_model_method_validation.json',39:'count_model_method_validation.json',40:'common_denominator_model_protocol.json',41:'common_denominator_model_protocol.json',42:'common_denominator_model_protocol.json',43:'common_denominator_model_protocol.json',44:'common_denominator_model_protocol.json',45:'association_marginal_effect_contract.json',46:'spatial_geometry_readiness.json',47:'spatial_hac_synthetic_validation.json',48:'spatial_hac_synthetic_validation.json',49:'spatial_hac_synthetic_validation.json',50:'spatial_hac_synthetic_validation.json',51:'method_validation_decision_matrix.json',52:'statistical_inference_protocol.json',53:'association_marginal_effect_validation.json',54:'multiple_testing_synthetic_validation.json',55:'multiple_testing_protocol.json',56:'association_robustness_protocol.json',57:'association_robustness_protocol.json',58:'association_robustness_protocol.json',59:'association_robustness_protocol.json',60:'association_robustness_protocol.json',61:'model_failure_policy.json',62:'chapter6_model_budget.csv',63:'synthetic_experiment_registry.json',64:'unit61_final_independent_audit.json',65:'chapter6_association_protocol_proposed_v1_0.json',66:'unit62_handoff.json',67:'research_roadmap_revision_3_0_approved.json',68:'notebook_execution_analysis.json',69:'unit61_independent_numerical_verification.json',70:'unit61_negative_authorization_tests.json',71:'unit61_checkpoint.json',72:'unit61_final_independent_audit.json',73:'unit61_final_independent_audit.json',74:'unit61_final_independent_audit.json',75:'unit61_final_independent_audit.json',76:'git_final_state.json',77:'unit62_handoff.json',78:'unit62_handoff.json'}
    rr=[]
    for i,criterion in rows:
        e=evidence[i];assert (OUT/e).exists(),e
        q='本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。'
        if i in [27,28,29,31,32,33,34,35,37,47,48,53,54]:q='列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。'
        if i in [38,39,49]:q='稽核完成：NB2自然alpha導數Pass，但人工估計未收斂，NB2空間／AME推論Blocked；其他列明模型分別核對。'
        if i in [56,57,58,59,60,62]:q='僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。'
        if i in [1,2,3,4,5,6,7]:q='本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。'
        rr.append({'number':i,'criterion':criterion,'status':'Pass','evidence':e,'qualification':q})
    save('unit61_acceptance_review.json',{'criteria':rr,'technical_design_delivery_pass':78,'meaning':'Pass means criterion completed / honestly audited, including explicit failed-method identification. Does not mean every estimator converged or inference established.','method_specific_blocked':['NB2 reliable convergence and spatial/AME uncertainty'],'human_final_method_acceptance':False,'unit62_execution':False})

def handoff():
    save('unit62_handoff.json',{'unit58_technical_acceptance':True,'chapter5_final_student_approval':True,'framework_revision_3_0_direction_approved':True,'revision_3_0_research_questions_approved':True,'research_title_student_approved':True,'finding07_student_approved':True,'finding07_approval_scope':'qualified_original_experiment_scope','all_existing_research_variables_preserved':True,'unit61_execution_authorized':True,'unit61_technical_completion':True,'chapter6_final_statistical_protocol_approved':False,'unit62_execution_authorized':False,'unit63_execution_authorized':False,'unit64_execution_authorized':False,'unit65_execution_authorized':False,'real_data_correlation_authorized':False,'real_data_model_fitting_authorized':False,'new_substantive_variables_authorized':False,'additional_clustering_authorized':False,'git_write_authorized':False,'human_review_required':True,'teacher_and_whole_team_acceptance':'Unconfirmed','fixed_inputs':PINS,'framework':'research_framework_revision_3_0_approved.json','finding_scopes':'01–06 preserved;07qualified originalU57 experiment only','Outcome_registry':'association_outcome_registry.json','X_registry':'association_explanatory_registry.json','primaryH_proposal':'association_hypothesis_registry.json + primary_contrast_registry.csv','validation':'method_validation_decision_matrix.json','spatial_validation':'spatial_hac_synthetic_validation.json','composition_validation':'multivariate_fractional_method_validation.json','exploration':'15X×12outcome=180pairs,360Pearson/Spearman coefficient summaries; descriptive, not executed','model_budget':'175ceiling;18source-conditional,4NBmethod-conditional;63cov-only; all unauthorized','pending':read(OUT/'method_validation_decision_matrix.json')['pending'],'blocking_for_actual_models':['Final statistical protocol and actual execution not authorized','NB2 artificial nonconvergence blocks NB2 inference; does not block6.2 design/exploration if separately authorized'],'nonblocking_limits':['Single finite city456 and12districts: spatial process assumptions require substantive judgment','B2unknown / fixed snapshot timing / missing traffic exposure / source licensing and fixedZIP / FullModeB unverified'],'next_authorized_task':'STOP; present concrete proposal for human review. Do not run6.2 on automatic continuation.','final_state':'completed_pending_human_method_review'})

def reproducibility():
    packages=['numpy','pandas','scipy','statsmodels','matplotlib','scikit-learn','geopandas','shapely','libpysal','esda','nbformat','nbclient'];versions={x:metadata.version(x) for x in packages}
    save('unit61_reproducibility.json',{'Python':platform.python_version(),'platform':platform.platform(),'packages':versions,'kernel':'dssi-urban-crash / DSSI Urban Crash','Mode':'ModeA saved-file + existing local environment','FullModeB_cross_machine':'Unverified; fixedZIP / licensing / local dependencies retained','package_installations':0,'ACL_security_changes':0,'new_research_data':0,'new_real_data_processing':0,'seeds':read(OUT/'synthetic_data_generation_contract.json'),'fixed_tolerances':read(OUT/'unit61_validation_protocol.json'),'review':'Notebook read-only saved results. Independent numerical runner reuses cached JSON/NPZ; no repeat fit. Do not run builders over completed handoff without checking stage.','scripts':['unit61_control.py','unit61_design.py','validate_association_methods.py','unit61_delivery.py','finalize_unit61.py'],'NB_internal_initialization':'One preliminary package Poisson estimator counted retrospectively from exact savedcall and installed source; no extra rerun','synthetic_estimator_calls':32,'synthetic_charged_attempts':34,'real_data_fits_correlations':0})
    save('visual_review.json',{'figures_inspected':20,'inspection':'Actual generated20-panel contact sheet and actual clean Notebook outputs','checks':['No clipped visible titles or axes','Explicit artificial labels on every model / coefficient plot','Design/proposal label on framework/H/budget diagrams','No true Taipei B-A/C scatter or regression graph','Legends/category labels and pp/fraction/count distinctions retained','T5/C4 complete compositions, AME closure and NB withheld clearly disclosed'],'Notebook20PNG':True,'reviewer':'Codex technical review; not teacher/student comprehension experiment','font':'Existing Microsoft JhengHei + DejaVu Sans; initial font-cache permission warning did not affect output; no permission changes'})

def freeze():
    proposed=read(OUT/'chapter6_association_protocol_proposed_v1_0.json')
    proposed['implementation_SHA']={p.relative_to(ROOT).as_posix():sha(p) for p in sorted((ROOT/'finding/association_methods').glob('*.py'))}
    proposed['validation_tolerance_SHA']=sha(OUT/'unit61_validation_protocol.json');proposed['validation_evidence_SHA']={n:sha(OUT/n) for n in ['unit61_independent_numerical_verification.json','spatial_hac_synthetic_validation.json','multivariate_fractional_method_validation.json','count_model_method_validation.json','synthetic_experiment_registry.json']}
    save('chapter6_association_protocol_proposed_v1_0.json',proposed);save('protocol_proposal_SHA.json',{'path':'chapter6_association_protocol_proposed_v1_0.json','sha256':sha(OUT/'chapter6_association_protocol_proposed_v1_0.json'),'approved_file_created':False})

def manifest():
    paths=list(OUT.rglob('*'))+list((ROOT/'finding/association_methods').glob('*.py'))+[ROOT/f'finding/{n}' for n in ['unit61_control.py','unit61_design.py','validate_association_methods.py','unit61_delivery.py','finalize_unit61.py']]+[ROOT/NB,ROOT/'PROJECT.md']
    rows=[]
    for p in sorted(set(paths)):
        if not p.is_file() or p.name in ['delivery_manifest.json','unit61_completion_report.md'] or '__pycache__' in p.parts:continue
        assert p.stat().st_size<25*1024**2,p
        rows.append({'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
    save('delivery_manifest.json',{'version':'Unit6.1 final saved-file delivery','files':rows,'excluded':['delivery_manifest.json self','report narrative and identical unit61_completion_report.md to avoid circular prose hash'],'original_inputs_not_copied':PINS,'all_data_sources_remain_original':True,'true_model_fits':0,'new_research_fields':0})

def main():
    freeze();reproducibility();handoff();project();checkpoint('16_PROJECT_and_handoff_prepared',['final independent audit','78acceptance/report','manifest and STOP'])
    audit();acceptance();report();checkpoint('17_final_review_complete',['freeze delivery manifest and STOP'])
    save('final_delivery_audit.json',{'status':'completed_pending_human_method_review','technical_acceptance':78,'point_and_matrix_fixtures_qualified':True,'NB2_convergence_and_inference':'Blocked; failure retained, no fallback substitution','final_statistical_contract_approved':False,'next_task':'STOP','research_correlations_fits':0,'Git_writes':0,'all_previous_files_verified':True})
    checkpoint('18_unit61_complete',[]);manifest()
    h=sha(OUT/'delivery_manifest.json');footer=f'\n\n主manifest SHA-256：`{h}`；方法提案SHA-256：`{sha(OUT/"chapter6_association_protocol_proposed_v1_0.json")}`。最新checkpoint為`18_unit61_complete`，狀態`completed_pending_human_method_review`，下一步STOP。\n'
    for path in [ROOT/REPORT,OUT/'unit61_completion_report.md']:path.write_text(path.read_text(encoding='utf8')+footer,encoding='utf8')
    # Final verification is read-only; no mutation after the manifest.
    for r in read(OUT/'delivery_manifest.json')['files']:assert sha(ROOT/r['path'])==r['sha256'] and (ROOT/r['path']).stat().st_size==r['bytes'],r['path']
    verify_history();print({'technical_design_acceptance':78,'synthetic_estimator_calls':32,'charged_attempts':34,'real_fits':0,'manifest_files':len(read(OUT/'delivery_manifest.json')['files']),'manifest_sha256':h,'next':'STOP'})

if __name__=='__main__':main()
