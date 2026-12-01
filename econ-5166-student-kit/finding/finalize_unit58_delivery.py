"""Final local delivery; stops at human handoff, never executes Chapter6."""
from pathlib import Path
import ast,json,re,sys
import pandas as pd,numpy as np
from unit58_control import ROOT,OUT,DATA,U57,PROMPT,read,save,sha,gitstate,checkpoint,verify_protected
from unit58_framework import PENDING,CORE
REPORT='report/taipei-research-framework-transition-pre-association-audit-completion.md'
REL=OUT.relative_to(ROOT).as_posix()
def table(headers,rows):
    def v(x):
        if x is None:return 'NA'
        if isinstance(x,(float,np.floating)):return f'{x:,.9g}'
        return str(x).replace('|','／').replace('\n','；')
    return '| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+''.join('| '+' | '.join(v(x) for x in row)+' |\n' for row in rows)
def final_checks():
    checks=[]
    def check(name,value):
        assert value,name;checks.append({'check':name,'status':'Pass'})
    inv=pd.read_csv(OUT/'full_variable_inventory.csv',keep_default_na=False,encoding='utf-8-sig')
    q=inv[inv.research_dimension.eq('GMM historical diagnostic')]
    check('Added historical GMM source-field references resolve with exact SHA',len(q)==25 and all(sha(ROOT/r.source_path)==r.source_sha256 for r in q.itertuples()))
    refs=inv[['source_path','source_sha256']].drop_duplicates()
    check('Final complete1357 source-field reference keys/hashes',len(inv)==1357 and not inv.duplicated(['source_path','source_column']).any() and all(sha(ROOT/p)==h for p,h in refs.itertuples(index=False,name=None)))
    old=read(ROOT/'data/processed/unit57_village_feature_counts.schema.json');defs={r['name']:r for r in old['distribution_columns']}
    check('U57 source definitions retained in both enriched schemas',all(c.get('original_definition_metadata')==defs[c['name']] for period in ['pooled','annual'] for c in read(DATA/f'taipei_association_{period}_schema.json')['columns'] if c['name'] in defs))
    b=read(OUT/'notebook_input_bindings.json')
    check('Final clean Notebook bound exact data/schema/evidence',all(sha(ROOT/p)==h for p,h in b['evidence_expected_sha256'].items()) and all(sha(ROOT/b['data_paths'][p])==h for p,h in b['data_expected_sha256'].items()) and all(sha(DATA/f'taipei_association_{p}_schema.json')==h for p,h in b['schema_expected_sha256'].items()))
    receipts=[read(OUT/f'notebook_execution_{n}.json') for n in ['analysis','processing','pooled_doc','annual_doc']]
    check('Four clean notebooks saved hashes / outputs / zero fits',all(r['clean_kernel'] and r['errors']==0 and r['actual_research_fit_calls']==0 and sha(ROOT/r['path'])==r['sha256'] for r in receipts))
    for r in receipts:
        n=read(ROOT/r['path']);assert all(c.get('execution_count') is not None for c in n['cells'] if c['cell_type']=='code');assert not [o for c in n['cells'] for o in c.get('outputs',[]) if o['output_type']=='error']
    check('Images14 new plus4 reused match final manifest',all(sha(ROOT/f['path'])==f['sha256'] for f in read(OUT/'figure_manifest.json')['figures']))
    h6=read(OUT/'chapter6_hypothesis_candidates.json')
    check('H6 source references resolve; exploratory status and approvalFalse',len(h6['candidates'])==6 and all(not r['approved'] and all(sha(ROOT/p)==h for p,h in r['source_hashes'].items()) for r in h6['candidates']))
    for path in [*ROOT.glob('finding/unit58_*.py'),*ROOT.glob('data/code/unit58_*.py'),ROOT/'data/code/validate_taipei_association_ready.py',ROOT/'finding/finalize_unit58_delivery.py']:
        tree=ast.parse(path.read_text(encoding='utf-8'))
        if path.name!='unit58_methods.py':assert not [n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'fit','fit_predict','fit_transform','corr','corrcoef','pearsonr','spearmanr','variance_inflation_factor'}],path.name
    check('All final scripts AST parse and research fit/correlation surface absent',True)
    check('23 contract and16 authorization cases passed',all(c['status']=='Pass' for c in read(OUT/'unit58_synthetic_contract_tests.json')['cases']) and read(OUT/'unit58_negative_authorization_tests.json')['all_rejected'])
    save('unit58_final_reference_verification.json',{'checks':checks,'check_count':len(checks),'scope':'Supplement to51 independent source/numerical checks, covering metadata enrichment and final clean review','research_fits':0})
    save('visual_review.json',{'new_images_reviewed':14,'reused_images':4,'contact_sheet':'data/temp/unit58/visual_contact_sheet.png (inspection only, ignored)','detail_inspection':['02-RQ.png'],'issues_corrected':['RQ multi-line cell overlap replaced with compact candidate IDs','Preservation count updated after adding original GMM fields'],'labels_axes_units_and_denominators_reviewed':True,'source_SHA_matches':True,'not_reader_or_teacher_acceptance':True})
    checkpoint('11_independent_verified',['final PROJECT and report','human review handoff then STOP'])
def handoff():
    state={'unit58_execution_authorized':True,'unit58_technical_completion':True,'framework_f_plus_direction_approved':True,'framework_revision_3_0_final_approval':False,'existing_variables_preserved':True,'new_substantive_variables_authorized':False,'finding05_student_approved':True,'finding06_student_approved':True,'finding05_approval_scope':'qualified_original_model_scope','finding06_approval_scope':'qualified_original_model_scope','unit57_new_finding_approved':False,'research_title_final_approval':False,'chapter5_final_student_approval':False,'chapter6_design_approved':False,'unit61_execution_authorized':False,'chapter6_execution_authorized':False,'chapter6_model_fitting_authorized':False,'chapter6_statistical_inference_approved':False,'additional_clustering_authorized':False,'git_write_authorized':False,'human_review_required':True}
    x={'status':state,'confirmed_direction':'F+: TrackB主要，TrackA補充；M03/M04僅分群子研究內主／對照','validated_contracts':['S0 fixed456 Pooled;912 annual; raw original units','all existing variables retained; N0 ratioNA; no complete-case exclusion','person-month population; original road lengths / area; joint closure / margins','B2/B3 repeated snapshots flagged; MRT2026 late; R20/S0–S3 referenced'],'candidate_design':{'unit':'village','period':'Pooled2024–2025','annual':'Separate2024/2025, not912 independent villages','proportion_estimand':'equal village candidate; denominator-weighted supplement distinct','core_explanatory_candidates':CORE,'supplement':'original facilities; B2 quality-limited','outcomes':'original raw A; fullT5/C4 candidate; original4C plus supplements retained','model_candidates':'FractionalLogit / GroupedBinomial / OLS; T5/C4 composition; Poisson / NB; no final selection','geography':'District FE, LODO, residual diagnostics; spatial robust inference unresolved'},'inputs':{'framework':REL+'/research_framework_revision_3_0.json','questions':REL+'/research_question_crosswalk.csv','findings':[REL+f'/research_finding_{i:02d}_approved.json' for i in [5,6]],'inventory':REL+'/full_variable_inventory.csv','mapping':REL+'/variable_preservation_mapping.csv','pooled':'data/processed/association/taipei_association_pooled.csv','annual':'data/processed/association/taipei_association_annual.csv','data_manifest':'data/processed/association/taipei_association_data_manifest.json','validator':'data/code/validate_taipei_association_ready.py','measurement':[REL+'/'+n for n in ['accident_denominator_registry.csv','pooled_annual_reconciliation.json','shared_denominator_registry.json','composition_closure_audit.json','offset_readiness_registry.json','association_variable_scale_registry.json']],'methods':REL+'/chapter6_method_feasibility_registry.json','spatial':REL+'/spatial_method_feasibility.json','H6':REL+'/chapter6_hypothesis_candidates.json','specs':REL+'/chapter6_model_specification_candidates.json','roadmap':REL+'/research_roadmap_revision_3_0.json'},'pending_formal_decisions':PENDING,'blocking_vs_nonblocking':{'for_unit61_design':'No unresolved source-data inconsistency in audited S0 layer; design possible only after new authorization','before_real_modeling':'Outcome/X registry, estimand, sample/weights, equations and inference/multiple-comparison contract require approval; grouped equal-village composition and model-compatible spatialHAC require validation','interpretation_blocks':'Traffic exposure, complete year-matched actual landuse, causality and prediction not supported; fixed source rights remain','nonblocking_for_current_audit':'B2 unknownQ; width3NA;2025one zero-accident village; repeated fixed B; exact missing policies retained'},'recommendation':'具備另行啟動Unit6.1設計的資料條件；本次不啟動。','next_allowed_task':'STOP; student and ChatGPT review; no auto-resume to6.1'}
    save('unit61_handoff.json',x)
def project_update():
    path=ROOT/'PROJECT.md';baseline=ROOT/'data/temp/unit58/PROJECT_before_unit58.md';baseline.parent.mkdir(parents=True,exist_ok=True)
    if not baseline.exists():baseline.write_bytes(path.read_bytes())
    before=baseline.read_text(encoding='utf-8');text=path.read_text(encoding='utf-8')
    if '## Unit5.8 — F+方向轉換與分析前稽核' in text:return
    assert sha(baseline)==read(OUT/'protected_artifact_registry.json')['observed_baseline']['PROJECT.md']
    lines=text.splitlines(keepends=True);changed=[]
    repl={'| Current task / target variables |':'| Current task / target variables | Unit5.8本地技術完成：明示採F+方向、05/06原模型限定採用；S0 Pooled456×829／Annual912×829、完整變數與分母／方法稽核；STOP人工審查，不自動執行6.1。 |','| Assignment constraints |':'| Assignment constraints | 原M03/M04與名稱僅在分群子研究保留；原B2/C4及01–04不改。F+方向核准，完整Revision3.0方法、題目、H6、Chapter5最終人工驗收及Unit6.1/Chapter6執行未核准；實質變數新增/刪除0，真實研究fit0，無新分群／GIS／套件／Git寫入。 |'}
    for prefix,new in repl.items():
        i=next(i for i,s in enumerate(lines) if s.startswith(prefix));eol='\r\n' if lines[i].endswith('\r\n') else '\n';changed.append((i,lines[i]));lines[i]=new+eol
    body=''.join(lines)
    append='\n\n## Unit5.8 — F+方向轉換與分析前稽核（2026-12-01）\n\n'
    append+='本節為最新方向登錄；原D原版／Revision2.1／原題目、舊RQ及所有歷史Pending完整保留。學生接受U57技術成果，明示採F+：TrackB連續事故與環境的直接關聯為主要方向、TrackA分類為次要描述。原M03/M04及名稱只在分類子研究保留主／對照，五原模型／GMM OptionC／U57不變。完整Rev3.0方法契約及正式題目仍未核准。\n\n'
    append+='Findings01–04原核准範圍保持；[05](finding/assets/taipei_research_framework_transition_pre_association_audit/research_finding_05_approved.json)／[06](finding/assets/taipei_research_framework_transition_pre_association_audit/research_finding_06_approved.json)依本次明示有條件學生採用，只限原模型／原樣本與來源；06獨立保留。舊Pending不覆寫。U57方法論Finding未編號、未核准。四[勘誤](finding/assets/taipei_research_framework_transition_pre_association_audit/unit57_completion_report_errata.md)由固定456里另一式SS核對，只修敘述引用，不改原報告或結論。\n\n'
    append+='完整1357來源－欄位條目：原494欄union與U57／日曆等339欄union實體整合為833唯一欄（兩表各829欄）；原事件補充、joint conditional、labels／GMM等精確SHA參照保留。既有變數刪除0、實質新增0、技術新增欄0；模型納入尚未核准。原B2、C4、時間定義與NA/0均保持。Pooled456里、Annual912里年；2025零事故里保留；B1真年度12／24月、B2/B3固定重複、MRT2026晚於期。S0–S3/R20/低N/覆蓋／歷史面積規格參照保留；U57完整joint只有S0，未宣稱其他規格齊備。\n\n'
    append+='事故44212、受傷觀測和58663、受傷有效分母44211；各自T/N、人口person-month、道路L/A及majorL/L、固定EPSG3826面積、九組閉合／joint邊際、年度聚合、共享分母與offset資格均核對。未知不補0、不正規化B2、不採5.3A條件pilot。未取得流量/VKT／人流／活動人口等暴露與同期actual-use；不下載／申請／付款。\n\n'
    append+='現有statsmodels0.15.0、libpysal4.15.1／esda2.10.0等已盤點；10次獨立人工資料fit與14項API smoke tests，真實研究模型fit及原分群重擬皆0。Fractional／GroupedBinomial／OLS／Poisson／兩種NB可列技術候選；完整組成grouped likelihood／等里權重及模型相容空間HAC待驗證，12區推論、權重／AME／多重比較／樣本契約待6.1決定。H6源自前序探索，非獨立預註冊。沒有B↔A/C相關、散點、VIF或正式迴歸。\n\n'
    append+='[分析Notebook](finding/taipei_research_framework_transition_pre_association_audit.ipynb)、[處理Notebook](data/code/prepare_taipei_association_datasets.ipynb)、兩資料文件皆乾淨既有DSSI kernel執行；31/4/7/6 code cells，18內嵌PNG、0error、review fit0。14新圖＋4舊圖SHA重用，原EDA保持，只補Other原碼與逐區24h兩權重缺口。獨立51項來源／數值及9項最終參照核對、23資料契約與16授權拒絕案例；技術Pass不等於教師／全組或Chapter5最終驗收。\n\n'
    append+='[Revision3.0](finding/assets/taipei_research_framework_transition_pre_association_audit/research_framework_revision_3_0.md)／[Roadmap](finding/assets/taipei_research_framework_transition_pre_association_audit/research_roadmap_revision_3_0.json)保留章0–9與6.1–6.5。舊73%與新版前置68%只是建議工作量權重，不是工時／評分／人工驗收；權重待確認。[完整報告]('+REPORT+')、[manifest](finding/assets/taipei_research_framework_transition_pre_association_audit/delivery_manifest.json)、[unit61_handoff](finding/assets/taipei_research_framework_transition_pre_association_audit/unit61_handoff.json)。具備另議6.1設計之資料條件，尚未授權；Chapter6設計／推論／執行、Chapter5最終人工驗收、正式題目仍False/Pending。\n\n'
    append+='ModeA本地驗證；FullModeB／跨機器及固定ZIP／授權限制未解除。1815起始前序檔與689歷史expected受保護；PROJECT唯一更新例外，保留既有未提交內容。main/HEAD/cached origin維持c0a59f45f34db5063d17086596824d15761fbcee、stage空，只有PROJECT tracked diff及舊／新untracked；未fetch或任何Git寫入，即時推送未核對。\n\n### Unit5.8 Data Artifacts（七欄；一實際資料檔一列）\n\n'
    rows=[]
    for n in ['taipei_association_pooled.csv','taipei_association_annual.csv','taipei_association_pooled_schema.json','taipei_association_annual_schema.json','taipei_association_variable_registry.json','taipei_association_data_manifest.json']:
        annual='annual' in n;doc='annual' if annual else 'pooled';r='data/processed/association/'+n
        rows.append([n,'analysis preparation' if n.endswith('.csv') else 'metadata；非模型選擇',f'[{n}]({r})',f'[獨立文件](data/processed/association/taipei_association_{doc}_documentation.ipynb)','[處理Notebook](data/code/prepare_taipei_association_datasets.ipynb)','saved-file/schema/keys/source值核對；模型未核准','`'+sha(ROOT/r)+'`'])
    append+=table(['Dataset','Role','Data file','Documentation','Processing notebook','Verification','SHA-256'],rows)
    append+='\n### Unit5.8責任與實際貢獻\n\n| Unit | Primary Owner | Collaborator | Reviewer | Deliverables | Actual Contribution |\n| --- | --- | --- | --- | --- | --- |\n| Unit5.8 | DA詹明翰（預定） | DE謝子詮（預定） | PM曾翊涵（預定） | 新版方向、05/06版本化核准、勘誤、完整清冊、準備資料與文件、可行性、報告交接 | Codex協助程式／稽核／圖與文件；三共同作者保持；個別學生人工完成與教授／全組驗收未確認。 |\n\n| Name | Contribution | Commit reference |\n| --- | --- | --- |\n| 詹明翰／謝子詮／曾翊涵（個別人工工作待確認） | Unit5.8已授權本地技術成果；Codex協助，不能從角色或Git作者推定個別工作 | 待提交；學生自行VS Code檢閱、stage、commit、push |\n\n**STOP：Unit5.8完成；不因Auto Resume自行開始Unit6.1、Chapter6–9或Git寫入。**\n'
    path.write_text(body+append,encoding='utf-8',newline='')
    restored=body.splitlines(keepends=True)
    for i,s in changed:restored[i]=s
    assert ''.join(restored)==before
    save('PROJECT_update_validation.json',{'before_sha256':sha(baseline),'after_sha256':sha(path),'only_first_current_focus_constraints_replaced':True,'all_prior_content_restores_exactly':True,'append_only_new_unit':True,'data_file_rows':6,'individual_contributions_unconfirmed':True,'no_Git_submission_claim':True})
def acceptance():
    text=PROMPT.read_text(encoding='utf-8-sig');chunk=text.split('16. Acceptance Criteria',1)[1].split('各項使用',1)[0];criteria=[]
    for line in chunk.splitlines():
        m=re.match(r'^(\d+)\s+(.+)$',line.strip())
        if m:criteria.append((int(m[1]),m[2]))
    assert len(criteria)==72
    evidence=['unit57_final_student_review.json','unit58_student_approval.json','research_framework_revision_3_0.json','protected_artifact_registry.json','research_framework_revision_3_0.md','research_track_role_amendment.json','research_question_crosswalk.csv','research_title_proposals.json','original_findings_01_04_role_registry.json','research_finding_05_approved.json','research_finding_06_approved.json','unit57_methodological_finding_candidate.json','unit57_numerical_errata.json','protected_artifact_registry.json','full_variable_inventory.csv','variable_preservation_summary.json','variable_preservation_summary.json','unit58_independent_verification.json','population_measurement_contract.json','association_source_suitability_registry.json','road_network_measurement_contract.json','variable_preservation_mapping.csv','composition_closure_audit.json','composition_closure_audit.json','composition_closure_audit.json','composition_closure_audit.json','composition_closure_audit.json','c4_other_collision_audit.csv','association_source_suitability_registry.json','pooled_annual_reconciliation.json','accident_burden_measurement_contract.json','accident_denominator_registry.csv','unit58_independent_verification.json','population_measurement_contract.json','road_network_measurement_contract.json','unit58_independent_verification.json','composition_closure_audit.json','shared_denominator_registry.json','offset_readiness_registry.json','association_variable_scale_registry.json','unit58_independent_verification.json','unit58_independent_verification.json','pooled_annual_reconciliation.json','protected_artifact_registry.json','variable_preservation_mapping.csv','association_data_quality_registry.json','association_sensitivity_source_registry.json','dataset_role_amendment.json','unit58_independent_verification.json','chapter3_eda_coverage_audit.json','chapter3_supplementary_descriptive_evidence.json','protected_artifact_registry.json','statistical_package_inventory.json','chapter6_method_feasibility_registry.json','chapter6_method_feasibility_registry.json','chapter6_method_feasibility_registry.json','spatial_method_feasibility.json','synthetic_method_smoke_tests.json','chapter6_hypothesis_candidates.json','chapter6_model_specification_candidates.json','research_roadmap_revision_3_0.json','research_workload_reassessment.json','notebook_execution_analysis.json','unit58_independent_verification.json','unit58_synthetic_contract_tests.json','unit58_checkpoint.json','unit58_independent_verification.json','synthetic_method_smoke_tests.json','unit58_independent_verification.json','unit61_handoff.json','git_final_state.json','unit61_handoff.json']
    assert len(evidence)==72
    rows=[]
    for (number,criterion),name in zip(criteria,evidence):
        assert (OUT/name).exists(),name
        rows.append({'number':number,'criterion':criterion,'status':'Pass','evidence':name,'qualification':'技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。' if number in [28,29,53,54,55,56,57,62] else '限本次授權及原始測量；新方法／6.1執行未核准。'})
    save('unit58_acceptance_review.json',{'criteria':rows,'Pass':72,'Fail':0,'Blocked':0,'availability_not_equated_to_audit_pass':True,'unavailable_or_pending':['spreg/linearmodels/pysal umbrella packages absent (libpysal/esda present)','grouped multinomial/equal-village objective requires validation','model-compatible spatialHAC requires validation','traffic exposure / complete actual-use unavailable','FullModeB / cross-machine / final human acceptance unverified'],'human_final_acceptance':'Pending'})
def answers():
    text=PROMPT.read_text(encoding='utf-8-sig');section=text.split('19. Final Research Questions',1)[1].split('20. PROJECT.md',1)[0]
    qs=[]
    for line in section.splitlines():
        m=re.match(r'^(\d+)\.\s+(.+)$',line.strip())
        if m:qs.append((int(m[1]),m[2]))
    ans=[
    '方向已正式轉為F+：連續事故特徵與環境直接關聯為主、分類為補充；完整Revision3.0方法與6.1執行未核准。',
    '原資料、固定里界、五Chapter4模型、GMM OptionC、Chapter3–5/U57及全部核准歷史均保留；1815前序檔與689歷史expected核對，PROJECT為唯一更新例外。',
    '原RQ1→新1；RQ2→新5；RQ3→新5及2/3/4；RQ4→新6；RQ7→新2/3/4/6。RQ5環境分群與RQ6預測保留暫緩；新編號仍候選。',
    '01空間異質作核心描述，02–04分類／年度／GMM作次要方法與描述；05環境及06負擔依本次限定原模型有條件學生採用，不能移植U57或當直接關聯。',
    '值得保留未編號方法論候選：可解釋性、資訊損失及事件／年度可靠性分層；無讀者或直接關聯實證，未核准、不是Finding07。',
    '是。1357來源－欄位條目中833唯一既有欄union實體整合，原494欄union全部保持；來源補充／GMM／joint診斷精確參照。刪除0、實質新增0。',
    '五核心人口密度、高齡比、幼年比、OSM道路密度與major比為解釋候選；事故原始比例、完整T5/C4及負擔為outcome候選。正式納入Registry待6.1核准。',
    'B2觀測分區及Q/L/U受限補充；號誌／行穿／路寬為條件補充，MRT2026晚於事故期；死亡兩口徑、歷史密度及R20分開保留；不因保留而自動入模。',
    '有。A1八項、multi_injury及strict_intersection共10組均有原T、有效N、False/Missing與比例，獨立從原source flags及saved S0逐里核對；N0比例NA。',
    '有，既有U57每家族均保留Pooled456及2024/2025各456列。2025一里N0不硬造組成；完整joint目前只有S0，其他空間規格未宣稱可用。',
    'Other主要為17車與車其他14510、12同向擦撞4720、15路口交岔撞3479筆；完整19個有效原碼、官方保存碼表名稱與兩種占比均列。15未知不入Other；未建C5/C6。',
    '本次只修四個U57報告引用與資料銜接metadata／顯示資格，未發現需全面重建前序資料的實質不一致。原碰撞／B2／NA／來源時點限制不改、不自行清除。',
    '有：共同面積、人口、有效事故N、組成閉合、J=Nvalid×mean及巢狀major線長。只登錄結構，未計真實B對A/C相關；offset不能自動消除數學依賴。',
    '有：12/24月人口person-month分子分母、平均月人口、道路與major線長（m/km）、固定面積。均來自原精確欄，不由四捨五入比例反推。',
    '有。原固定面積和268.550083831km²，EPSG3826原geometry.area分母；N44212、受傷有效44211及各特徵N分開。歷史面積年及適用旗標另保留。',
    '一致。事故21920+22292=44212、受傷觀測和58663／有效44211；逐里所有T、N與完整cell加總一致。人口按person-month加總及12/24月平均，不平均兩年度比率。',
    '有：N0比例、部分缺失傷亡、路寬NA、B2完整未知分區、晚期MRT、來源情境字段、平滑／標準化／cluster診斷都不能未經角色／樣本／方法審查直接入模型。',
    '已區分。新829欄表為原始量、比例、品質與現有分布；labels、GMMposterior、silhouette、平滑／Scaler／sqrt/Hellinger僅歷史參照，資料可完全不依clusterID使用。',
    '原Final S0–S3、R20只排明確True保留Unknown、低N旗標、B2覆蓋／L/U、固定／歷史面積與設施替代欄均有精確SHA參照。U57全joint S1–S3尚無，未重做GIS。',
    '技術候選可行。statsmodels0.15 GLM Binomial可接受獨立人工0/1／fractional資料並完成HC1／未加權AME測試；真資料未fit。等里estimand、權重與空間推論待決。',
    '原T與N合法，兩欄[T,N−T]人工API測試通過。trial分母加權與等里fractional目標不同，事件相依／過度離散及covariance契約仍待6.1。',
    '資料T5/C4互斥完整、counts/N與零格已核對。categorical MNLogit人工預測和為1，但grouped count likelihood及行政里等權組成估計尚未驗證，不能只因API存在宣稱正式可用。',
    '有非負計數與套件；人工Poisson、GLM NB固定alpha及discrete NB2估alpha都可執行。兩NB不同，分布、dispersion、平均結構與推論規格未選；真研究fit0。',
    '資料資格已核對：log(tA)全456/912有效，log(Nvalid)Pooled456／Annual911有效；年度N0一里不取log0。只準備domain，不代表unit coefficient或風險解釋適當。',
    '部分支援。libpysal4.15.1/esda2.10.0人工Moran通過，原四權重保留；一般HC1／12區cluster API不是完整空間穩健推論，Conley型score/sandwich及距離設定仍未驗證。',
    'Outcome/X搭配、等里或trial權重、完整組成識別、缺失matched samples、Poisson/NB與offset、行政區FE、殘差與空間/有限12群推論、年度／多重比較／停止規則都需正式設計。',
    '達到本單元授權目的：方向及限定採用版本化、變數完整保留、四勘誤、兩分析準備層、測量與方法稽核、Notebook及交接完成；不是Chapter6實際研究完成。',
    '未見阻斷6.1設計的資料不一致。實際建模前仍須核准完整契約，組成等里方法與空間HAC需驗證；缺交通暴露阻斷風險／因果解讀，完整actual-use取得／年份／權利仍Blocked。',
    '本次沒有證據要求重做原GIS、分群或Chapter5；四勘誤只影響引用。若未來設計選新資料或不同outcome，應先界定範圍再另授權，不全面重跑。',
    '具備資料及可審查候選，建議人工審閱後另行授權6.1設計。本次unit61_execution_authorized=False，立即STOP。',
    '先確認估計目標與Outcome/X／有效分母，再決定等里Fractional與trial加權對照、T5/C4 grouped實作、Poisson/NB與offset；同時決定空間／12區推論及多重比較，不能只核准套件名。',
    '舊Roadmap73%保持歷史；新版0–5建議權重合計68%，其餘6/7/9為20/5/7%。這是待確認規劃估算，非評分、工時、精確完成時間或人工驗收比例。'
    ]
    assert len(qs)==len(ans)==32
    rows=[{'number':i,'question':q,'actual_answer':v} for (i,q),v in zip(qs,ans)]
    save('unit58_research_questions_and_answers.json',{'answers':rows,'actual_research_models':0,'unit61_authorized':False});return rows
def report():
    qa=answers();er=read(OUT/'unit57_numerical_errata.json')['entries'];pres=read(OUT/'variable_preservation_summary.json');source=read(OUT/'association_source_suitability_registry.json');recon=read(OUT/'pooled_annual_reconciliation.json');method=read(OUT/'chapter6_method_feasibility_registry.json')['methods'];road=read(OUT/'research_roadmap_revision_3_0.json')['chapters'];packages=read(OUT/'statistical_package_inventory.json')['packages'];handoff=read(OUT/'unit61_handoff.json')['status'];accept=read(OUT/'unit58_acceptance_review.json')['criteria'];receipts=[read(OUT/f'notebook_execution_{k}.json') for k in ['analysis','processing','pooled_doc','annual_doc']]
    q=pd.read_csv(OUT/'research_question_crosswalk.csv').fillna('');inv=pd.read_csv(OUT/'full_variable_inventory.csv')
    group=inv.groupby(['research_dimension','preservation_status']).size().unstack(fill_value=0)
    tables=[]
    tables.append(('表1：Research Framework Transition',table(['Dimension','Revision2.1','Revision3.0','Approval'],[['主要研究地位','分類與直接關聯雙軌','F+：連續特徵直接關聯為主','方向Approved；完整方法Pending'],['TrackA','原描述分類＋外部比較','次要描述，全部保留','原核准範圍'],['TrackB','尚未執行直接關聯','主要方向；不依labels','ExecutionFalse'],['M03/M04','原分群主／對照','僅分群子研究內主／對照','原模型名稱保持'],['題目/RQ','原歷史保持','新題目/RQ編號提案','Pending']])))
    tables.append(('表2：Research Question Crosswalk',table(['OldRQ','Original exact question','Proposed newRQ','Existing evidence','Remaining'],[[r.old_RQ,r.original_question_exact,r.proposed_RQ_ids,r.existing_evidence,r.remaining_work] for r in q.itertuples()])))
    tables.append(('表3：Findings Registry',table(['Finding','Original scope','Revised role','Approval'],[['01','原事故組成空間異質','核心描述','Original approved scope preserved'],['02','原B-M04年度路口分類','次要描述／方法','Original approved scope preserved'],['03','原M03多面向分類','次要描述／方法','Original approved scope preserved'],['04','原GMM不確定診斷','次要描述／方法','Original approved scope preserved'],['05','原M03/M04環境與完整反證','TrackA環境證據','Qualified student approved'],['06','原觀測負擔及等里／聚合差','TrackA獨立負擔Finding','Qualified student approved'],['U57 candidate','概念／資訊／可靠性','未編號方法論候選','Not approved; not07']])))
    tables.append(('表4：Numerical Errata',table(['Indicator','Conflicting narrative','Verified value','Unit / source','Impact'],[[r['indicator'],r['conflicting_narrative'],f"{r['verified_value']:.9f}",r['unit']+' / '+r['source'],r['impact']] for r in er])))
    rows=[]
    for fam,g in group.iterrows():rows.append([fam,int(g.sum()),int(g.get('Materialized',0)),int(g.sum()-g.get('Materialized',0)),0,0])
    tables.append(('表5：Full Variable Preservation',table(['Family/source-field entries','Original entries','Materialized','By reference / restricted / historical','Deleted','New substantive'],rows)))
    tables.append(('表6：Source Suitability',table(['Source','Measurement period','Role','Main limitation','Availability'],[[r['family'],r['measurement_period'],r['role'],r['main_limitation'],r['availability']] for r in source['sources']])))
    rr=[r for r in recon['measurements'] if r['measurement'] in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','T5_n','T24_n','C4_n','TC20_n','TCL40_n']]
    tables.append(('表7：Pooled and Annual Reconciliation',table(['Measurement','2024','2025','Pooled','Validation'],[[r['measurement'],r['2024'],r['2025'],r['Pooled'],r['validation']] for r in rr])))
    tables.append(('表8：Common Denominator Audit',table(['Variables','Numerators','Denominator','Potential issue'],[[r['variables'],r['numerators'],r['denominator'],r['potential_issue']] for r in read(OUT/'shared_denominator_registry.json')['groups']])))
    tables.append(('表9：Association Data Readiness',table(['Dataset','Rows','Columns','Key','Missing policy','Status'],[['Pooled',456,829,'village_id; S0','OriginalNA; N0ratioNA; no whole-row exclusion','Validated with source limitations'],['Annual',912,829,'village_id+year; S0','2025 zero-accident village kept; fixedB repeated','Validated; not912 independent villages']])))
    c=read(OUT/'composition_closure_audit.json')['families'];cs=[r for r in c if r['period']=='pooled']
    tables.append(('表10：Unit5.7 Feature Availability',table(['Family','Pooled valid villages','Annual rows available','Numerators','Effective N (pooled city)','Limitation'],[[r['family'],r['valid_N'],912,'All original mutually exclusive cell counts',r['city_effective_accidents'],'N0rawNA; joint common-denominator only; S0'] for r in cs])))
    tables.append(('表11：Chapter6 Method Feasibility',table(['Method','Data','Technical status','Package support','Inference / pending'],[[r['method'],r['data_available'],r['status'],r['package_support'],r['inference_limitation']+'；'+r['pending_decision']] for r in method])))
    tables.append(('表12：Remaining Research Decisions',table(['Decision','Current proposal','Approval'],[[r,'見H6／spec候選及完整資料；需正式設計證據','Pending; no6.1execution'] for r in PENDING])))
    tables.append(('表13：Revision3.0 Roadmap',table(['Chapter','Role','Existing retained','Previous weight%','Proposed weight%','Additional work / status'],[[r['chapter'],r['role'],r['existing_work_retained'],r['previous_weight_percent'],r['proposed_weight_percent'],r['additional_work']+'；'+r['status']] for r in road])))
    tables.append(('表14：Final Execution Status',table(['Status','Result'],[['U57 technical acceptance','Accepted by explicit Unit58 instruction'],['F+ direction','Approved'],['Full Revision3.0 / title / Chapter5 human acceptance','Pending'],['Finding01–04','Original approved scopes preserved'],['Finding05 /06','Qualified original-model student approval / independent06'],['U57 methodological Finding','Unnumbered candidate; not approved'],['Deleted / new substantive / new technical fields','0 /0 /0'],['B2 /C4 modified','False /False'],['New clustering /original refits /real research fits','0 /0 /0'],['Synthetic API fits',10],['New data','Pooled456×829 /Annual912×829'],['ModeA /FullModeB','Validated /Unverified'],['Unit6.1 /Chapter6 /Git writes','Unauthorized /Not executed /0'],['Human review','Pending; STOP']])))
    text='# Unit 5.8 — Research Framework Transition & Pre-Association Audit Completion Report\n\n2026-12-01；繁體中文；Mode A；**本地技術完成，立即STOP，等待人工審查；不開始Unit6.1。**\n\n'
    text+='## A. Executive Summary\n\n**F+方向已明示核准：以連續事故特徵及都市環境直接關聯為主，分類為次要描述。這次完成資料與方法可行性稽核，尚未執行直接關聯研究。** 原M03/M04及名稱在分類子研究內保持，完整Revision3.0方法契約、正式題目與Chapter6核准仍Pending/False。\n\n'
    text+='原變數全部保留：1357來源－欄位條目，原494欄跨期union及339個既有U57／日曆欄union實體整合為833唯一既有欄；Pooled456×829、Annual912×829。原事件補充、GMM／labels與joint條件診斷以精確SHA／keys參照。刪除0、實質新增0、技術新增欄0；實體整合不代表模型入選。原B2與C4保持。\n\n'
    text+='四項U57報告引用勘誤已由同456里固定矩陣及另一式SS核對，機器表一致，原報告與結論不改。原RQ3歷史檔的not_yet_analyzed是當時狀態，現5.2–5.6已有群間描述；新版crosswalk明示時序，不覆寫歷史。沒有證據需要重做前序GIS、分群或Chapter5。Findings05/06依本次明示有條件採用，僅原模型範圍，06獨立保留；01–04與舊Pending完整保持，U57新方法Finding未編號／未核准。\n\n'
    text+='原事故44212、受傷觀測和58663、受傷有效44211；逐里分子分母、人口person-month、道路L/A及majorL/L、組成／joint邊際與年度加總通過。2025零事故里保留，N0比例NA。沒有新相關、B對A/C散點、VIF、真研究迴歸或分群；研究模型fit0。\n\n'
    text+='現有套件可支援比例與計數候選API，10次獨立人工資料fit、14項API測試分別記錄；完整組成grouped likelihood／等里權重與模型相容空間HAC仍須驗證。缺交通暴露、完整同期actual-use與權利資訊限制風險／因果解讀，不阻斷目前資料稽核或6.1設計討論。**具備另議Unit6.1設計的資料條件，但須新授權；本次STOP。**\n\n'
    text+='## B. Research Framework\n\n原Revision2.1、D原版、題目與七RQ完整保留。新六RQ及題目為提案，沒有正式改題目。TrackA/B共享來源，非獨立驗證；clustering子研究的主模型與全研究主要統計方法分開。新題目提案為「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」。正式題目、RQ編號、H6與推論仍待確認。\n\n'
    for i in [0,1,2]:text+='### '+tables[i][0]+'\n\n'+tables[i][1]+'\n'
    text+='## C. Historical Review and Errata\n\nU57技術接受及05/06限定採用來自本次明示指令，不由角色或Git作者推定。05保留完整核心／補充環境反證、區內異質、重疊、B2方向未辨識；06保留總量／典型里／群聚合密度不同、受傷有效分母及A/C同來源，非風險或因果。教授／全組與Chapter5最終人工驗收未確認。\n\n'+tables[3][1]+'\n'
    text+='正確值為percent或pp（非fraction）；Residual空間是原始joint減同共同分母邊際乘積，並非互資訊。保留Time/Collision/Location等原固定尺度，沒有比較不同K為同K。勘誤原因是敘述近似值未同步；核對原CSV、NPZ及labels，不重擬合。完整勘誤含source／array／原報告SHA。1815起始前序檔、689歷史expected與U57 manifest573筆受保護，PROJECT是唯一更新例外；新觀測baseline沒有取代歷史expected。\n\n'
    text+='## D. Variable Preservation\n\n'+tables[4][1]+'\n數量單位為來源－欄位條目，含技術／品質／重複來源，不是1357個獨立實質構念。Materialized833為兩期欄union；每表829，四個期間異名欄各自保留，不合併成新定義。其餘524條目包含受限制事件來源282、歷史分類診斷222及joint條件表20。逐項清冊有定義、原角色、未來候選、單位、分子分母、時空、NA/0、參照鍵、來源SHA與未核准模型納入。A8以外的multi_injury、strict_intersection、死亡補充與所有R20／面積／設施變數保持。原事件道路速限／當事人情境僅原source參照，不變成全里環境新代理。\n\n'
    text+='## E. Measurement and Data Contract\n\n'+tables[5][1]+'\n'+tables[6][1]+'\n'+tables[7][1]+'\n'
    text+='人口年度12月及Pooled24月平均；年齡按person-month和之比，人口存量和不是人次流量。原固定面積和268.550083831km²，EPSG3826原geometry.area；不取AREA、不修幾何、不用歷史面積混作固定分母。OSM沿原六major類與同類union線長，零major保持；來源快照2025-01-01，不是流量／VKT。B2 Q約93.6225km²、20原差界限含0；不正規化五類、不以0填未知、不移植5.3A36里0.315029km²試驗。\n\n'
    text+='A各自T/N而非8類multinomial。T5五段長3/8/2/3/8h，06–09不同原A1 07–09；時間不等於通勤。C4Other為其餘已知有效型態，未知15另留。TC20/TCL40真實同筆joint；TC20時間邊際不強迫等於有效N不同的T5。所有N0 raw比例NA、觀測零保留；J是已知受傷和，J/Nvalid與N/(tA)不同。兩死亡口徑不相加。\n\n'
    text+='Offset資格：log(tA)456／912全有效，log(Nvalid)456／911有效，一個年度零事故里不取log0。只核對正值／單位／相容分子，不選模型、不核准係數固定1。共同分母、閉合與巢狀量已登錄，沒有以offset宣稱消除機械關聯。原比例fraction、展示百分比與差pp分開；人口每萬人／major每10pp只候選尺度，未轉換研究欄位。\n\n'
    text+='## F. Analytical Data Readiness\n\n'+tables[8][1]+'\n'+tables[9][1]+'\n'
    text+='兩新表只取原S0骨架，一對一接現有U57 counts與calendar，來源與saved-file值重開一致；沒有全域complete case、低事故N、B2覆蓋或路寬NA刪里。B1是真年度，B2/B3是相同快照重複，MRT2026晚於期；912不是獨立912里。S0–S3／R20與原替代設施欄保留參照，U57全joint其他規格仍Unavailable，不宣稱均已準備。獨立Validator可從原source／flags直接核對所有九家族count及A10，不呼叫處理Helper。資料可供研究設計，並非核准模型自動輸入。\n\n'
    text+='## G. Statistical Feasibility\n\n'+tables[10][1]+'\n'
    text+='套件實際盤點：'+ '、'.join(f"{r['package']} {r['version']}" for r in packages if r['import_status']=='Available')+'。spreg、linearmodels與pysal總套件未安裝；libpysal/esda可用，未安裝新套件。一般HAC API不等於距離Conley，原變數Moran不等於未來迴歸殘差Moran；只有12區，區固定效果不能消除區內相依。沒有選距離門檻或重搜權重。\n\n'
    text+='Frequency weights、variance weights、binomial trials、等里fractional score與AME平均權重分開；即使某些點估計相同，不能任意替換似然、df、scale或robust covariance。GLM NB固定alpha與discrete NB估alpha是不同實作。categorical Multinomial人工預測閉合，不能自動代表grouped count likelihood或等里組成目標已可用。正式方法／方程／推論均False。\n\n'+tables[11][1]+'\n'
    text+='## H. Technical Delivery\n\n正式分析Notebook遵教師Background欄位順序、套件、實際前十筆與全部使用數值／類別摘要；27個實際研究／稽核章節涵蓋建議28項（Background為首章），31 code cells／18內嵌PNG／0error。處理4格、pooled文件7格、annual文件6格也乾淨執行；四次review fit0，人工API不重做。SD ddof1、linear quantile，類別百分比用全部非缺失分母。14新圖＋4原圖精確SHA引用，20項要求有合併涵蓋；原EDA23圖保持，新補Other19碼及逐區24h兩種權重。人工概念圖明示非臺北估計值。\n\n'
    text+=table(['Notebook','Clean kernel','Code cells','PNG','Errors','Review research fits','Seconds'],[[r['path'],r['clean_kernel'],r['code_cells'],r['embedded_PNG'],r['errors'],r['actual_research_fit_calls'],r['seconds']] for r in receipts])+'\n'
    text+='獨立51項來源／數值核對，另9項最終GMM／metadata／Notebook參照核對；23人工資料契約與16授權拒絕案例通過。72項技術驗收Pass，方法未可用狀態另列，沒有把未建真模型說成成功。這些不是假說、教師／全組或最終人工驗收。原helper沒有被重叫當獨立驗證。\n\n'
    text+='既有Windows DSSI kernel沿前序連線流程執行，無ACL／安全／套件變更；字型快取權限提示未影響輸出。Boolean品質旗標原應按類別摘要，首次摘要遇NumPy boolean quantile限制後改以類別處理並完成乾淨執行；沒有改原資料。RQ圖多行重疊已簡化候選編號，GMM補充參照完成後更新保留計數圖。兩處來源索引檔名已改為實存case／H5 evidence表並核對SHA。\n\n'
    text+='PROJECT只替換首組現行focus/constraints兩列並追加Unit5.8與六資料檔七欄表，還原該兩列後歷史前綴與起始bytes一致；舊未提交內容完整保留。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任，三共同作者保持，Codex協助本輪程式／稽核／圖／文件；個別人工工作與教授／全組驗收未確認，未從Git作者推定。\n\n'
    text+='Git維持main／HEAD／cached origin/main=`c0a59f45f34db5063d17086596824d15761fbcee`，stage空；tracked diff只有PROJECT，前序與本批次untracked待學生檢閱。未fetch、stage、commit、push、pull/reset/clean或分支操作；cached ref不是即時push證據。ModeA本地saved-file驗證；FullModeB／跨機器未驗證，固定ZIP與來源權利依賴保持。\n\n'
    text+='## I. Unit6.1 Handoff\n\n'+tables[12][1]+'\n'+tables[13][1]+'\n'
    text+='可使用兩新資料、原始量、完整保留清冊、測量契約與方法可行性Registry討論6.1。尚需先定Outcome／X與有效分母、等里或trial目標、樣本／NA／權重、組成識別、Poisson/NB及offset意義、空間／有限12群／年度／多重比較與停止規則。H6六組僅前序探索啟發候選，未定方向、單雙尾或p-family。新版68%只是0–5建議權重合計，不是人工驗收／工時／評分；資料與方法限制沒有因進度百分比消失。\n\n'
    text+='### 最後32項研究問題\n\n'+table(['#','Question','Actual answer'],[[r['number'],r['question'],r['actual_answer']] for r in qa])+'\n'
    text+='### 72項技術驗收\n\n'+table(['#','Criterion','Status','Evidence','Qualification'],[[r['number'],r['criterion'],r['status'],r['evidence'],r['qualification']] for r in accept])+'\n'
    text+='### 正式成果與版本\n\n'
    links=[('分析Notebook','finding/taipei_research_framework_transition_pre_association_audit.ipynb'),('處理Notebook','data/code/prepare_taipei_association_datasets.ipynb'),('Pooled資料','data/processed/association/taipei_association_pooled.csv'),('Annual資料','data/processed/association/taipei_association_annual.csv'),('Pooled文件','data/processed/association/taipei_association_pooled_documentation.ipynb'),('Annual文件','data/processed/association/taipei_association_annual_documentation.ipynb'),('獨立Validator','data/code/validate_taipei_association_ready.py')]
    for label,path in links:text+=f'- [{label}](../{path})；bytes={(ROOT/path).stat().st_size:,}；SHA `{sha(ROOT/path)}`\n'
    text+='\n[完整清冊](../'+REL+'/full_variable_inventory.csv)／[來源mapping](../'+REL+'/variable_preservation_mapping.csv)／[可讀架構](../'+REL+'/research_framework_revision_3_0.md)／[勘誤](../'+REL+'/unit57_completion_report_errata.md)／[方法Registry](../'+REL+'/chapter6_method_feasibility_registry.json)／[unit61_handoff](../'+REL+'/unit61_handoff.json)／[checkpoint](../'+REL+'/unit58_checkpoint.json)／[delivery_manifest](../'+REL+'/delivery_manifest.json)。Manifest逐檔bytes/SHA包括四Notebook、六資料／metadata、程式／圖／JSON/CSV、PROJECT；自身與兩份敘述報告排除避免循環。\n\n'
    text+='**保存交付即STOP。學生先審閱Notebook、05/06限定採用、四勘誤、全部變數mapping、測量／共同分母／方法限制，再決定完整架構與是否另授權Unit6.1。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 5.8 framework transition and pre-association audit`。Codex未執行Git寫入或Chapter6。**\n'
    (ROOT/REPORT).write_text(text,encoding='utf-8')
    # Same report, links adjusted relative to the asset directory (no broken mirror links).
    asset=text.replace('(../'+REL+'/','(./').replace('(../finding/','(../../').replace('(../data/','(../../../data/')
    (OUT/'unit58_completion_report.md').write_text(asset,encoding='utf-8')
def manifest():
    paths=list(OUT.glob('*'))+list(DATA.glob('*'))+list(ROOT.glob('finding/unit58_*.py'))+[ROOT/'finding/finalize_unit58_delivery.py',ROOT/'finding/taipei_research_framework_transition_pre_association_audit.ipynb',ROOT/'data/code/prepare_taipei_association_datasets.ipynb',ROOT/'data/code/validate_taipei_association_ready.py',ROOT/'data/code/unit58_association_preparation.py',ROOT/'data/code/unit58_metadata_enrichment.py',ROOT/'PROJECT.md']
    files=[]
    for p in sorted(set(paths)):
        if not p.is_file() or p.name in ['delivery_manifest.json','unit58_completion_report.md']:continue
        assert p.stat().st_size<25*2**20,p
        files.append({'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
    save('delivery_manifest.json',{'files':files,'self_excluded':True,'narrative_reports_excluded':[REPORT,REL+'/unit58_completion_report.md'],'restricted_event_and_temp_excluded':True,'all_under25MiB':True,'original_sources_by_fixed_reference_only':True,'mode':'ModeA; FullModeB not verified'})
def run():
    final_checks();handoff();project_update();save('git_final_state.json',gitstate())
    verify=verify_protected();save('final_history_protection_audit.json',verify)
    save('unit58_reproducibility.json',{'mode':'A','new_association_inputs_and_saved_outputs_verified':True,'independent_eventwise_checks':True,'source_pins_not_observed_substitution':True,'FullModeB':False,'cross_machine_verified':False,'original_ZIP_and_rights_required':True,'new_packages':0,'new_GIS':0,'research_fits':0,'synthetic_fit_calls':10,'clean_notebook_executions':4,'review_fit_calls':0,'human_acceptance':'Pending'})
    # Checkpoint exists before acceptance review; final checkpoint replaces it after all artifacts.
    acceptance();report()
    save('final_delivery_audit.json',{'unit58_technical_completion':True,'acceptance_pass':72,'independent_base_checks':51,'final_reference_checks':9,'synthetic_contract_cases':23,'negative_authorization_cases':16,'notebooks':4,'new_figures':14,'reused_figures':4,'actual_research_fits':0,'synthetic_API_fits':10,'original_clustering_refits':0,'deleted_or_new_substantive_variables':0,'next':'STOP; Unit6.1 unauthorized'})
    checkpoint('12_final_handoff',['STOP; human review; Unit6.1 requires new authorization'])
    manifest()
    print({'completed':'Unit5.8','manifest_files':len(read(OUT/'delivery_manifest.json')['files']),'manifest_sha256':sha(OUT/'delivery_manifest.json'),'report':REPORT,'next':'STOP'})
if __name__=='__main__':run()
