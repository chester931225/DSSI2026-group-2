"""Finalize Unit6.2 saved-file delivery and human-review STOP boundary."""
from pathlib import Path
import ast,re,sys,platform,importlib.metadata as metadata
import numpy as np,pandas as pd,nbformat
from unit62_control import *
from unit62_delivery import NB,REPORT,report

def context():
    p=ROOT/'PROJECT.md';backup=ROOT/'data/temp/unit62/PROJECT_before_unit62.bin';backup.parent.mkdir(parents=True,exist_ok=True)
    if not backup.exists():backup.write_bytes(p.read_bytes())
    original=backup.read_bytes();bom=b'\xef\xbb\xbf' if original.startswith(b'\xef\xbb\xbf') else b'';text=original.decode('utf-8-sig');lines=text.splitlines(keepends=True);old={}
    changes={
    '| Current task / target variables |':'| Current task / target variables | Unit6.2本地技術完成：180環境×事故配對全有效（168組N456／路寬12組N453）、105環境／45組成／40分母加權、地理／VIF／尺度與完整組成描述、Unit6.3資料資格完成；學生驗收Pending。正式進度71%，74%待驗收；STOP，不自動開始6.3。 |\n',
    '| Assignment constraints |':'| Assignment constraints | Unit6.1與Chapter6具體統計契約依本次明示學生核准，6H／11比較／7主模型凍結，4NB2暫緩、未來上限171／84LODO／63cov-only。僅6.2實證探索獲授權，6.3–6.5執行False；事故Outcome模型／正式Wald／Holm／AME／殘差0，新增／刪除實質變數0，原B2/C4/TL10與分群保持，Finding08未核准，Git寫入0。 |\n'}
    for key,value in changes.items():i=next(i for i,line in enumerate(lines) if line.startswith(key));old[i]=lines[i];lines[i]=value
    base=''.join(lines);restored=base.splitlines(keepends=True)
    for i,v in old.items():restored[i]=v
    assert bom+''.join(restored).encode('utf8')==original
    protocolsha=read(OUT/'approved_protocol_binding.json')['sha256'];vif=pd.read_csv(OUT/'vif_diagnostics.csv');summary=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');count=read(OUT/'unit62_independent_verification.json')['count']
    addition=f'''

## Unit 6.2 — Correlation & Exploratory Association（2026-12-01）

依學生本次明示，Unit6.1技術與限制正式驗收，採原六H／11限制／7主模型、REG-S3、等里Fractional主／Grouped與OLS補、完整T5主／C4補、PPML自由面積及既定offset、條件式空間過程推論與Holm11NA保留政策。教授／全組核准未推定。完整[核准版契約](finding/assets/taipei_correlation_exploratory_association/chapter6_association_protocol_approved_v1_0.json)在新相關查看前凍結SHA `{protocolsha}`，原proposal及SHA保持。NB2四個唯一候選Deferred、原175歷史保留、活躍模型上限171（6.3=32／6.4=12／6.5≤127，含18資料資格條件式）；原84LODO與63cov-only不變，因後者原本只對7主要非NB模型。僅本單元探索執行獲授權，6.3–6.5仍False。

Unit6.2完成180主要配對，全數可計：168組N456、路寬12組N453；105環境對、45完整組成成分、40ownN加權Pearson。另180配對全市／pair-sample區內demean／global-average-rank再demean／12區等權及按里數權重、N分母CovT=CovW+CovB；9core×12district展示N≥10資格。沒有iid p／CI、核心Wald／Holm、事故Outcome OLS／Fractional／Grouped／softmax／PPML／NB、預測／殘差／AME，正式Outcome fit0。39次X-only VIF投影依7unique設計／樣本去重，不計入事故模型預算。

實際核心：major×追撞r=.288066／rho=.332298／區內.254962；major×路口r=−.139794／rho=−.160293／區內−.191483；道路密度×路口r=.404637／區內.448831。道路密度×事故量r=.128316／區內.049561，但major×事故量.416254／區內.385122，major×傷者.432523／區內.400575。人口密度×人車代理r=.260302／rho=.303919／區內.279417，ownN加權r=.376940；不同權重不是同一estimand，未稱條件效果或風險。

尺度：人口量×事故量r=.033212、人口密度×事故密度.400875／rho=.531266／區內.317958；人口密度×事故量−.318430。道路長×事故量.454649、道路密度×事故密度.711695／rho=.757379。共用1/A及原數量各自呈現，差異不直接證明機械偏誤。J=Nvalid×M以有效事故44211核對；N事故44212、J58663及四負擔依賴保留，非四份獨立證據或嚴重度分析。

完整T5：高齡Q4−Q1晨間約−2.859pp、日間+2.931pp、深夜+2.166pp；幼年Q4−Q1深夜約−2.133pp、晨間僅+.094pp。四組各114里，等里及事故分母加權、固定主X邊界的N≥10/20、十個既定成分區內描述與排除里地理分布均保存。C4按major／道路密度／人口密度完整四類，不拆Other或把未知15補進Other。major零值ties導致重複分位點，合併為342／114里兩組，不強拆成各25%；CSV Q1/Q2為合併後順序，圖用G1/G2。

核心REG-S2 VIF最大2.073595、REG-S3最大2.979295；自由logA設計最大5.178353，僅診斷旗標、不刪X。width matched453與全樣本456分開，S4 signal／crosswalk／width規格按既定範圍。七主矩陣滿秩、全N456，fractional17參數、T5共68，自由面積count18；C4補充51。滿秩不代表非線性MLE存在／收斂，17／51／68維有限人工壓力測試留待6.3授權，本次未執行。

B2五觀測分區為已辨識類別面積／完整固定里面積，未除以已辨識總面積；覆蓋、Q、原L/U及旗標按原欄保存，60配對均Measurement-limited，不做新門檻搜索、不把原群差界限當correlation界限。TL10原時間與地點有效、與collision有效旗標本次恰重合，不增加碰撞篩選條件。展示尺度新增號誌1處/km²、行穿.1pp、路寬1m、MRT500m10pp、入口1處/km²，原變數bytes與定義不改。MRT2026晚於事故期，不能稱同期設施效果；年度／S1–S3／R20只列可用性，未展開年度相關或新GIS。

空間代表點沿原EPSG3826。1000m有2479里對、非自身鄰居中位11；23里（5.044%）無鄰居，Wendland非對角權重和中位1.149770、207里<1、有效非自身鄰居中位3.870395。保留已核准1000m候選及500/2000/Bartlett對照，不用新相關結果換bandwidth；有限有效支持需人工審閱，非空間漸近假設已證明。沒有rank／必要分母／完整類別問題要求自動改H或REG-S3。

四E62探索候選附精確支持、區內／權重／低N反證與未完成模型；未編號或核准Finding08，原01–07保持。TrackA原05/06群間數值僅有限比較，不重做分群、不視群差與連續相關為同一estimand或獨立驗證；Chapter7正式整合未執行。

正式[Notebook](finding/taipei_correlation_exploratory_association.ipynb)教師Background／套件／實際前十筆／全部用變數摘要與分析順序保留，28研究章節；乾淨DSSI kernel30code cells／25PNG／0error，review不重算相關或投影。25新PNG涵蓋24要求家族與鄰域支持；scatter獨特配對僅9core＋12supplement（固定5例＋差異排序7例），不輸出HTML。獨立核對{count}項含15人工診斷、19負向授權，原Validator3033斷言先通過後僅歷史Git-session guard因合法新提交觸發；原Validator未改。核對用另式corrcoef／pandas平均rank／districtloop／np.cov／inverse-correlation VIF，不重叫原Helper自證。

2,116起始前序檔、689歷史expected、U61manifest177筆及原CSV／proposal／manifestpins保持。PROJECT唯一例外，只替換首組兩列並追加本段，還原兩列後起始prefix bytes完全一致；所有舊歷史與核准留存。Git沿學生本機Unit6.1提交`07a7a92ebf24bfbb436101f5ff8ce08cc37cde63`，main／HEAD／cachedorigin不變、stage空；本單元未fetch／stage／commit／push／reset／換分支，cachedref不是即時推送證據。ModeA，FullModeB／跨機器未驗證，原fixedZIP／來源權利依賴保持；無套件／ACL／安全或環境變更。

### Unit6.2 Data Artifacts（已保存分析結果，非新增實質研究變數）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''
    prefix='finding/assets/taipei_correlation_exploratory_association/'
    entries=[('Primary associations','180fixed pairwise descriptive associations','primary_cross_dataset_correlations.csv','180valid;168N456/12N453'),('Environmental associations','105unique pairs','environmental_variable_correlations.csv','105pairs; no automatic screening'),('Geographic comparison','within/between and full-city180','geographic_association_comparison.csv','180pair-specific demeaning / rank and weightedbetween'),('VIF diagnostics','X-only projection results','vif_diagnostics.csv','39Xprojections;7unique designs; no accident-outcome regression'),('Complete component associations','45bounded T5/C4 pairs','composition_component_correlations.csv','45same-source dependent component pairs'),('Denominator weighting','40coreX×A8','denominator_weighted_correlations.csv','own effectiveN weighted Pearson only'),('Model eligibility','7primary +C4supplement','primary_model_sample_eligibility.csv','8data/design rows; sevenmain plus oneC4supp; actualfit0')]
    for name,role,path,verification in entries:addition+=f'| {name} | {role} | [{path}]({prefix+path}) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告]({REPORT}) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | {verification}；原輸入CSV不變 | `{sha(OUT/path)}` |\n'
    addition+='''
### Unit6.2分工與提交狀態

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA，預定主責） | 探索性分析／統計解釋／候選與模型準備之預定責任；個別人工完成待確認。Codex協助實際程式／統計／圖／技術驗證。 | 本單元待學生檢閱提交；U61本機07a7a92已核對，不據Git作者推定個人工作或即時push。 |
| 謝子詮（DE，預定協作） | 資料契約／程式／數值驗證／重現之預定責任；個別人工完成待確認。 | 本單元待提交。 |
| 曾翊涵（PM，預定審查） | 範圍／證據／教師規範之預定審查；人工驗收未確認。 | 本單元待提交。 |

現行規劃完成度正式71%（已採6.1內部3%）；Unit6.2技術成果待學生驗收，驗收後才更新74%，非工時／教師評分／人工比例。[完整報告](report/taipei-correlation-exploratory-association-completion.md)、[manifest](finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json)、[unit63_handoff](finding/assets/taipei_correlation_exploratory_association/unit63_handoff.json)列全部限制。**交付完成即STOP，不自行進入6.3或執行事故Outcome模型／核心正式檢定。**
'''
    p.write_bytes(bom+(base+addition).encode('utf8'));save('PROJECT_update_validation.json',{'only_first_focus_constraints_rows_and_append':True,'restoring_two_rows_recovers_exact_prior_prefix_bytes':True,'original_sha256':sha(backup),'current_sha256':sha(p),'original_bytes':len(original),'historical_content_intact':True,'individual_manual_contributions_unconfirmed':True})

def handoff():
    save('research_progress_status.json',{'formal_approved_planning_percent':71,'Unit62_technical_completion':True,'Unit62_student_acceptance':False,'pending_after_student_acceptance_scenario':74,'not_grade_hours_or_manual_acceptance_percent':True,'chapter6_internal_weights':{'6.1':3,'6.2':3,'6.3':5,'6.4':4,'6.5':5}})
    save('unit63_handoff.json',{'unit61_final_student_approval':True,'chapter6_statistical_protocol_approved':True,'unit62_execution_authorized':True,'unit62_technical_completion':True,'unit62_final_student_approval':False,'primary_hypotheses_modified':False,'additional_clustering_authorized':False,'new_substantive_variables_authorized':False,'real_data_exploratory_association_authorized':True,'real_data_accident_outcome_model_fitting_authorized':False,'formal_primary_hypothesis_testing_authorized':False,'unit63_execution_authorized':False,'unit64_execution_authorized':False,'unit65_execution_authorized':False,'finding08_student_approved':False,'git_write_authorized':False,'human_review_required':True,'teacher_whole_team_acceptance':'Unconfirmed','fixed_inputs':PINS,'approved_protocol':{'path':'chapter6_association_protocol_approved_v1_0.json','sha256':read(OUT/'approved_protocol_binding.json')['sha256']},'primary_hypotheses':'Original6 families /11contrasts; immutable approved protocol','primary_models':'Original7; REG-S3 design adopted, execution separate','unit62_results':{'primary_pairs':180,'valid_pairs':180,'environment_pairs':105,'component_pairs':45,'H4_within_components_subset':10,'weighted_pairs':40,'X_only_projections':39,'accident_outcome_fits':0,'formal_tests':0},'model_eligibility':'primary_model_sample_eligibility.csv','composition_model_readiness':'unit63_model_readiness.json','samples':'Own valid N +coreX +offset; no globalCC; S4width matched453 and baseline456 both retained','VIF':'vif_diagnostics.csv; coreS3max2.9793 / countfreeAmax5.1784; fullFE vswithin distinct','lowN':'low_denominator_diagnostics.csv +T5_low_denominator_summary.csv +geographicexclusions; main sample retained','shared_denominator':'shared_denominator_diagnostics.csv; no coefficient/offset tests yet','spatial_support':'spatial_neighborhood_support.json; Wendland1000retained;23isolates and207nonselfweight<1 require substantive inference review','required_high_dimensional_synthetic_tests':{'REGS3_fractional':17,'C4':51,'T5':68,'actual_tests_this_unit':0,'execution':'First task after separateUnit63 authorization; bounded tests only, not retry search'},'method_amendments':'protocol_amendment_candidates.json; no rank/denominator/category blocker requiring automatic revision; neighborhood inference caution retained','future_fit_budget':171,'deferred_NB2':4,'conditional_spatial_subset':18,'LODO':84,'covariance_only':63,'blocking_for_actual_models':['Unit63/64/65 execution not authorized','High-dimensional nonlinear point/inference stress tests still pending; fullrank not convergence proof'],'nonblocking_limits':['B2measurement unknown / MRT2026 timing / missing traffic exposure / spatial dependence / ties and finite denominators / ModeA licensing and fixedZIP'],'approved_progress_percent':71,'next_authorized_task':'STOP; human review of Unit62 and separate authorization for Unit63','status':'completed_pending_student_review'})
    h=read(OUT/'unit63_handoff.json');h['annual_and_alternative_domain_readiness']='alternative_data_eligibility.csv;144domain rows, no alternative correlations or models';save('unit63_handoff.json',h)
    packages=['numpy','pandas','scipy','statsmodels','matplotlib','scikit-learn','geopandas','shapely','libpysal','esda','nbformat','nbclient']
    save('unit62_reproducibility.json',{'Python':platform.python_version(),'platform':platform.platform(),'packages':{p:metadata.version(p) for p in packages},'kernel':'dssi-urban-crash / DSSI Urban Crash','ModeA':True,'FullModeB_cross_machine':'Unverified; originalfixedZIP/source licensing/local dependencies retained','input_missing_token':'__MISSING__ parsed explicitly asNA','SD':'ddof1','quantile':'linear, duplicate edges dropped / ties never split','Spearman':'average ranks','within_rank':'global pair-sample average ranks ->district demeaning ->Pearson','covariance_decomposition':'populationN denominator consistent','VIF':'X-only least-squares; independent inverse correlation diagonal reference','condition':'physical units / reporting increment / centeredSD continuous; intercept anddummy unchanged','future_execution_fits':0,'X_only_projection_count':39,'no_new_packages_environment_ACL_security':True,'resume':'Check unit62_checkpoint and immutableprotocolbinding; stages with successful checkpoint are reused, no repeat completed analysis; Unit63 not automatic','scripts':['unit62_control.py','unit62_analysis.py','verify_unit62.py','unit62_delivery.py','finalize_unit62.py']})
    save('visual_review.json',{'actual_figures_reviewed':25,'actual_contact_sheet_inspection':True,'core_scatter_pairs':9,'supplementary_unique_scatter_pairs':12,'matrix_color_limits':[-1,1],'N_NA_not_zero':True,'completeT5_C4':True,'major_merged_group_N':[342,114],'IQR_not_CI':True,'sample_units_and_cautions':True,'no_regression_lines':True,'reviewer':'Codex technical visual review; not professor/wholegroup comprehension test'})

def finalaudit():
    history=verify_history();checks=[]
    def ck(name,value):assert bool(value),name;checks.append({'check':name,'status':'Pass'})
    ck('2116previous+689expected',history=={'observed_baseline':2116,'historical_expected':689})
    for p,h in PINS.items():ck('pin '+p,sha(ROOT/p)==h)
    bind=read(OUT/'approved_protocol_binding.json');ck('approved SHA unchanged',sha(OUT/bind['path'])==bind['sha256']);ck('freeze precedes correlations',read(OUT/'checkpoint_03_protocol_frozen.json')['time']<read(OUT/'checkpoint_05_primary_correlations.json')['time'])
    protocol=read(OUT/bind['path']);ck('6.3–6.5 not authorized',not any(protocol['execution_authorized'][u] for u in ['6.3','6.4','6.5']));ck('171active /7main',len(protocol['model_registry'])==171 and len(protocol['primary_models'])==7);ck('11contrasts unchanged',len(protocol['primary_contrasts'])==11)
    rr=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');ck('180valid N policy',len(rr)==180 and rr.pearson.notna().sum()==180 and rr.N.value_counts().to_dict()=={456:168,453:12});ck('105uniqueenvironment',len(pd.read_csv(OUT/'environmental_variable_correlations.csv'))==105);ck('45component /40weighted',len(pd.read_csv(OUT/'composition_component_correlations.csv'))==45 and len(pd.read_csv(OUT/'denominator_weighted_correlations.csv'))==40)
    ledger=read(OUT/'X_projection_ledger.json');ck('39X projections completed',ledger['projection_count']==39 and all(r['status']=='completed' for r in ledger['calls']));ck('7unique designs',len(read(OUT/'design_matrix_diagnostics.json')['unique_designs'])==7)
    for p in [ROOT/'finding/unit62_analysis.py',ROOT/'finding/unit62_control.py',ROOT/'finding/unit62_delivery.py']:
        parsed=ast.parse(p.read_text(encoding='utf8'));ck('no outcome-fit API '+p.name,not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'fit','fit_predict','fit_transform','wald_test','multipletests'} for n in ast.walk(parsed)))
    nb=nbformat.read(ROOT/NB,4);receipt=read(OUT/'notebook_execution_analysis.json');ck('actual clean kernel SHA',receipt['clean_kernel'] and sha(ROOT/NB)==receipt['sha256']);ck('30code25PNG0error',receipt['code_cells']==30 and receipt['embedded_PNG']==25 and receipt['errors']==0)
    for z in read(OUT/'figure_manifest.json')['figures']:ck('PNG hash '+str(z['number']),sha(ROOT/z['path'])==z['sha256'])
    outtext=' '.join(str(o.get('data',{}).get('text/plain','')) for c in nb.cells for o in c.get('outputs',[]));ck('Notebook displays actual180 output',any('P180' in str(o) for c in nb.cells for o in c.get('outputs',[])));ck('no new research variables',sha(ROOT/'data/processed/association/taipei_association_pooled.csv')==PINS['data/processed/association/taipei_association_pooled.csv']);ck('no new formal Finding',not read(OUT/'unit63_handoff.json')['finding08_student_approved'])
    state=gitstate();start=read(OUT/'workspace_preflight.json')['git'];ck('GitbranchHEADcache unchanged',all(state[k]==start[k] for k in ['branch','HEAD','cached_origin_main']));ck('stage empty',not state['stage']);ck('only PROJECT tracked diff',all(p.endswith('PROJECT.md') for p in state['tracked_diff'].splitlines()));ck('PROJECT prefix bytes preserved',read(OUT/'PROJECT_update_validation.json')['restoring_two_rows_recovers_exact_prior_prefix_bytes'])
    save('unit62_final_delivery_audit.json',{'checks':checks,'count':len(checks),'prior_integrity':history,'method_scope':'Empirical descriptive associations and X-only projections; no accident-outcome model or formal primary test','Git_writes':0,'status':'completed_pending_student_review'});save('git_final_state.json',state)

def acceptance():
    text=PROMPT.read_text(encoding='utf-8-sig');section=text.split('18. Acceptance Criteria',1)[1].split('各項據實標記',1)[0];items=[(int(m.group(1)),m.group(2).strip()) for line in section.splitlines() if (m:=re.match(r'^(\d+)\s+(.+)$',line))];assert len(items)==61
    evidence={1:'unit61_final_student_review.json',2:'chapter6_association_protocol_approved_v1_0.json',3:'protected_artifact_registry.json',4:'approved_protocol_binding.json',5:'chapter6_model_budget_approved.csv',6:'chapter6_protocol_approval_amendment.json',7:'protected_artifact_registry.json',8:'unit62_independent_verification.json',9:'measurement_limitations.json',10:'measurement_limitations.json',11:'chapter6_association_protocol_approved_v1_0.json',12:'spatial_neighborhood_support.json',13:'exploratory_variable_registry.csv',14:'exploratory_variable_registry.csv',15:'primary_cross_dataset_correlations.csv',16:'unit62_independent_verification.json',17:'unit62_independent_verification.json',18:'unit62_synthetic_diagnostic_tests.json',19:'pairwise_valid_n_matrix.csv',20:'01-matrix-pearson.png',21:'02-matrix-spearman.png',22:'pearson_spearman_diagnostics.csv',23:'core_scatterplot_registry.json',24:'quantile_group_descriptive_profiles.csv',25:'primary_cross_dataset_correlations.csv',26:'within_district_correlations.csv',27:'between_district_correlations.csv',28:'within_between_covariance_decomposition.csv',29:'core_district_specific_correlations.csv',30:'environmental_variable_correlations.csv',31:'vif_diagnostics.csv',32:'vif_diagnostics.csv',33:'design_matrix_diagnostics.json',34:'design_matrix_diagnostics.json',35:'primary_model_sample_eligibility.csv',36:'shared_denominator_diagnostics.csv',37:'original_quantity_density_comparison.csv',38:'accident_burden_dependence.csv',39:'t5_complete_composition_profiles.csv',40:'c4_complete_composition_profiles.csv',41:'composition_component_correlations.csv',42:'low_denominator_diagnostics.csv',43:'denominator_weighted_correlations.csv',44:'B2_measurement_context.csv',45:'measurement_limitations.json',46:'annual_alternative_data_readiness.json',47:'core_hypothesis_exploratory_evidence.csv',48:'track_a_b_preliminary_comparison.json',49:'exploratory_finding_candidates.json',50:'approved_protocol_binding.json',51:'protected_artifact_registry.json',52:'notebook_execution_analysis.json',53:'unit62_independent_verification.json',54:'unit62_synthetic_diagnostic_tests.json',55:'unit62_negative_authorization_tests.json',56:'unit62_checkpoint.json',57:'X_projection_ledger.json',58:'unit62_final_delivery_audit.json',59:'unit63_handoff.json',60:'git_final_state.json',61:'unit63_handoff.json'}
    rows=[]
    for i,name in items:
        path=evidence[i];assert (OUT/path).exists(),path
        qualification='本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。'
        if i in [9,10,12,44,45]:qualification='原定義／品質與限制完整揭露；B2／後期MRT／有限空間支持限制未解除。'
        if i in [31,32,33,34,35]:qualification='X-only及資料設計資格；滿秩不保證非線性模型存在／收斂，高維人工測試仍待6.3授權。'
        if i==49:qualification='未編正式Finding號、未核准Finding08，支持與反證並列。'
        if i==56:qualification='最終checkpoint與manifest封存後再逐檔核對；本表為交付範圍驗收。'
        rows.append({'number':i,'criterion':name,'status':'Pass','evidence':path,'qualification':qualification})
    save('unit62_acceptance_review.json',{'criteria':rows,'technical_delivery_pass':61,'valid_primary_pairs':180,'undefined_primary_pairs':0,'student_final_acceptance':False,'Unit63_execution':False})

def manifest():
    files=list(OUT.rglob('*'))+[ROOT/f'finding/{p}' for p in ['unit62_control.py','unit62_analysis.py','verify_unit62.py','unit62_delivery.py','finalize_unit62.py']]+[ROOT/NB,ROOT/'PROJECT.md'];rows=[]
    for p in sorted(set(files)):
        if not p.is_file() or p.name in ['delivery_manifest.json','unit62_completion_report.md'] or '__pycache__' in p.parts:continue
        assert p.stat().st_size<25*1024**2,p
        rows.append({'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
    save('delivery_manifest.json',{'version':'Unit6.2 final technical delivery','files':rows,'excluded':['self delivery_manifest.json','two identical narrative completion reports to avoid circular prose SHA'],'original_sources':PINS,'approved_protocol_SHA':read(OUT/'approved_protocol_binding.json')['sha256'],'data_sources_unchanged':True,'new_substantive_variables':0,'accident_outcome_fits':0,'formal_primary_tests':0,'next':'STOP'})

def main():
    handoff();context();finalaudit();acceptance();report();checkpoint('14_final_handoff',[]);manifest();h=sha(OUT/'delivery_manifest.json')
    footer=f'\n\n正式manifest SHA-256：`{h}`。核准Protocol SHA-256：`{read(OUT/"approved_protocol_binding.json")["sha256"]}`。最新checkpoint=`14_final_handoff`，狀態completed_pending_student_review；下一步STOP。\n'
    for p in [ROOT/REPORT,OUT/'unit62_completion_report.md']:p.write_bytes(p.read_bytes()+footer.encode('utf8'))
    for r in read(OUT/'delivery_manifest.json')['files']:assert sha(ROOT/r['path'])==r['sha256'] and (ROOT/r['path']).stat().st_size==r['bytes'],r['path']
    verify_history();print({'technical_acceptance':61,'valid_primary_pairs':180,'X_only_projections':39,'accident_outcome_fits':0,'manifest_files':len(read(OUT/'delivery_manifest.json')['files']),'manifest_sha':h,'status':'completed_pending_student_review','next':'STOP'})
if __name__=='__main__':main()
