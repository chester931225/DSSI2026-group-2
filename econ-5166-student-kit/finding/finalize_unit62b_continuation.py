"""Minimal project update, actual technical acceptance and sealed continuation delivery."""
import json,sys,re,collections
from pathlib import Path
from urllib.parse import unquote
import pandas as pd,nbformat
import unit62b_continuation_control as c
from unit62b_continuation_delivery import table,FILES,DOC,PROCESS,MAIN
REPORT='report/taipei-historical-osm-topology-intersection-continuation-completion.md'
PREFIX='finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/'

def project():
 start=(c.TEMP/'PROJECT_before.md').read_bytes();text=start.decode('utf8');lines=text.splitlines(keepends=True);replacements=[]
 for i,line in enumerate(lines):
  if line.startswith('| Current task / target variables |') and not any(x['field']=='focus' for x in replacements):
   new='| Current task / target variables | Unit6.2B續篇：第一階段與指定16案有限QA已驗收；8案補查完成、新結果學生接受Pending。三中心與指定Node非同位置，四稀有目標未觀測，NEW11唯一里內。INT-S1 v2.1／J與J+U／VB-S1及S2契約凍結；INT-S2 Deferred。Status B，未建全市候選；正式進度74%；C16交付後STOP。 |';replacements.append(dict(field='focus',old=line,new=new+('\r\n' if line.endswith('\r\n') else '\n')));lines[i]=replacements[-1]['new']
  elif line.startswith('| Assignment constraints |') and not any(x['field']=='constraints' for x in replacements):
   new='| Assignment constraints | 原A/B/C、Association、正式Registry、6H／11比較／7主模型／REG-S3及171預算保持。只允許已指定8案補查；本輪無下載／安裝／原PBF或Pilot重算。全市候選、21環境配對與EXT須新8案實際接受後再判Gate。正式採用／事故Outcome關聯及fit／Git寫入0；車流與VKT暫緩，6.2C／6.3–6.5未授權。 |';replacements.append(dict(field='constraints',old=line,new=new+('\r\n' if line.endswith('\r\n') else '\n')));lines[i]=replacements[-1]['new']
 assert len(replacements)==2
 appendix='''

### Unit 6.2B Continuation — Final QA（2026-12-02）

本次明示接受第一階段及16指定案的有限圖資／方法QA（非實體真值），Ch0–5與U61／U62／U62A學生驗收保持。僅完成8案補充：OLD01／08／10原中心至指定Node距離9.659704／21.129741／33.657174m，中心沒有degree≥3原Node，附近Node僅另一位置證據；沒有因此修改原分類。OLD03共界、OLD04面積重疊、NEW09同座標異ID、NEW12 area物件在既有區域快取均未觀測，原fallback不得當目標驗證。NEW11至界0.175526424m、嚴格唯一里6300800036，VB-S1=VB-S2權重1、不吸附。

新2項有限人工fixture補足面積重疊不配對及area=yes分類為uncertain；原24人工測試不重跑。area:highway-only未獨立驗證，不以Not applicable解除限制。原15道路及普通／不確定／匝道／圓環互斥規則不改；INT-S1 v2.1統一OSM道路拓樸交會節點命名，J／J+U及U/(J+U)零分母NA、相容inclusive L與原effective L分開。INT-S2-D10/D20正式Deferred，歷史Blocked原檔保持。

Task17要求新8案實際學生接受，當前StatusB／Pending。全456候選、全市不確定／定義／邊界圖表、21環境配對及EXT-I1–I4未執行，沒有空白456列表。候選三變數採用Blocked pending QA與全市診斷；額外模型僅條件性提案，未增加171上限。6H／11比較／7主模型、Findings01–07／E62、原A/B/C／Association／Registry保持；正式進度74%，不改Roadmap權重。車流／VKT暫緩，6.2C／6.3–6.5未授權，事故Outcome關聯／fit、正式變數採用及Git寫入0。

沿合法學生新本地main／HEAD／cached origin/main=f137dc0d23cc041bd026a39de98f250d0c2e7350，stage空；cached ref非即時push證據，不回復舊33de基準。本次前序2452檔保護，PROJECT唯一例外；原manifest109筆保持，原PROJECT版本以起始bytes核對，其餘歷史預期不替換。新三Notebook乾淨review，原PBF／GIS／Pilot重算0、網路與套件／環境／ACL／安全變更0；ModeA，FullModeB／跨機器未驗證。

最新Checkpoint C16，supplemental_qa_complete_pending_student_review；下一個合法工作是審查新8案結果及限制，再判全市資格，不自動跨人工閘門。[QA圖文包](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/supplemental_qa_student_review.md)、[續篇Notebook](finding/taipei_historical_osm_topology_intersection_continuation.ipynb)、[完成報告](report/taipei-historical-osm-topology-intersection-continuation-completion.md)、[Gate v2](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/unit62b_full_city_construction_gate_v2.json)、[續篇Manifest](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/delivery_manifest_continuation.json)。原第一階段Notebook／清冊／圖與manifest皆不改。

#### Unit 6.2B Continuation Data Artifacts

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''
 for spec in c.read('continuation_qa_schema.json')['datasets']:
  p=spec['path'];appendix+=f"| {Path(p).name} | 隔離QA；{spec['rows']}列×{spec['columns']}欄；非456里特徵 | [{Path(p).name}]({p}) | [共用資料文件]({DOC}) | [處理續篇]({PROCESS}) | 精確saved-file／key／SHA；新8案學生Pending | {spec['sha256']} |\n"
 p='data/processed/unit62b_continuation_qa/continuation_qa_schema.json';appendix+=f'| 逐欄schema | 全五表定義／單位／NA／來源 | [schema]({p}) | [共用資料文件]({DOC}) | [實際建置程式](finding/unit62b_continuation_delivery.py) | 完整逐欄清冊 | {c.sha(c.ROOT/p)} |\n'
 appendix+='''
#### Unit 6.2B Continuation Key Contributions

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA預定主責） | QA解讀與候選變數研究定位之預定責任；Codex協助本輪程式／圖／技術核對；個別人工完成未確認 | 待提交，學生自行VSCode操作 |
| 謝子詮（DE預定協作） | 原快取／來源／隔離表與重現性預定責任；個別人工完成未確認 | 待提交；不以Git作者推定工作 |
| 曾翊涵（PM預定審查） | 8案結果／全市資格／範圍預定審查；最終人工接受Pending | 待提交；教授／全組驗收未確認 |
'''
 updated=''.join(lines).encode('utf8');result=updated+appendix.encode('utf8');(c.ROOT/'PROJECT.md').write_bytes(result)
 restored=updated.decode('utf8')
 for r in replacements:restored=restored.replace(r['new'],r['old'],1)
 assert restored.encode('utf8')==start
 c.save('PROJECT_continuation_update_validation.json',dict(original_bytes=len(start),original_sha256=c.sha(c.TEMP/'PROJECT_before.md'),historical_prefix_restored_byte_identical=True,first_current_rows_changed=2,append_only_after_prior_prefix=True,replacements=replacements,data_artifact_rows_added=6,official_progress=.74,model_budget=171))
 print('PROJECT scoped two rows and continuation appendix saved')

def acceptance():
 criteria=['原Checkpoint正確恢復','未重做已驗收工作','原歷史成果保持','第一階段學生驗收登錄','16案QA核准登錄','8案補充範圍保持','OLD01中心Node核對','OLD08中心Node核對','OLD10中心Node核對','OLD03真實共界查詢','OLD04非唯一配對查詢','NEW09同座標不同Node查詢','NEW12 Area highway查詢','NEW11邊界證據','Fallback政策正確','INTS2正式暫緩','INTS1精確變數命名','J與U定義明確','J+U敏感度契約','VB-S1/S2契約','全市建置閘門正確','必要人工核准未被略過','456里候選資料或合法停止','相容道路分母','不確定性診斷','定義敏感度','邊界敏感度','全市敘述統計','全市候選地圖','21組環境相關','EXT-I1-I4共線性診斷','候選變數採用建議','有限補充模型提案','Notebook乾淨執行','獨立驗證','負向授權測試','原正式研究契約保持','正式模型預算171','研究進度74%','新事故Outcome分析為零','正式事故模型擬合為零','正式新增變數為零','Git寫入為零','最終Checkpoint及Manifest','最終學生研究交接']
 rows=[]
 for i,title in enumerate(criteria,1):
  status='Not applicable' if 25<=i<=31 else 'Pass'
  qualification='StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。' if status=='Not applicable' else '本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。'
  if i in [10,11,12,13]:qualification='固定快取查詢完成但真實目標未觀測；不把fallback／人工fixture當真實通過。'
  if i in [21,22,23]:qualification='依Task17合法停於StatusB；8案新結果實際學生接受仍Pending human review。'
  if i==24:qualification='引用已驗收road_length_compatibility.csv與相容inclusive分母；不重算456里道路。'
  if i in [32,33]:qualification='無全市實證，採用Blocked待審；模型僅有限條件提案，不擬合、不增加171。'
  rows.append(dict(number=i,criterion=title,status=status,qualification=qualification))
 c.save('unit62b_continuation_acceptance_review.json',dict(criteria=rows,counts=dict(collections.Counter(r['status'] for r in rows)),human_supplemental_acceptance='Pending human review',final_student_acceptance=False,manifest_final_verification='See delivery_manifest_continuation.json and delivery_seal_verification.json',no_unexecuted_numeric_success_claim=True))
 return rows

def report():
 rows=acceptance();review=pd.read_csv(c.DATA/FILES[-1]);centers=pd.read_csv(c.DATA/FILES[0]);fallback=pd.read_csv(c.DATA/FILES[1]);verification=c.read('unit62b_continuation_final_verification.json');executions=pd.DataFrame(c.read('notebook_execution_continuation.json'))
 out=['# Unit 6.2B Continuation — Final QA Completion Report','2026-12-02；繁體中文；Mode A；**8案補充技術交付完成，Status B，等待新結果實際學生審查；全市建置前STOP。**',
 '## A. Executive Summary',
 '**第一階段與指定16案有限QA已正式登錄接受；剩餘8案已完成補查、逐案證據及8張新圖，但未把新結果自行標為學生Approved。** 本附件Task17明文要求新結果實際接受後再判全市資格。目前沒有456里候選資料、全市普通／不確定節點總數、21組環境相關或EXT-I1–I4診斷。原檔完整保留，不製造全市NA／0空殼。',
 '1. OLD-01／08／10的問題是原GEO中心與指定附近Node的對應／呈現澄清：距離分別9.659704、21.129741、33.657174m，原中心均無degree≥3原拓樸交會Node。指定Node仍保留原匝道／普通／普通分類，僅作另一位置網絡證據；沒有證明須改INT-S1演算法。',
 '2. OLD-03共界、OLD-04非唯一面積重疊、NEW-09同座標不同ID、NEW-12 area物件，四個固定快取查詢均未觀測真實目標。原fallback不是目標，不宣稱真實驗證成功。原共界／異ID人工測試結果只引用不重跑；新增2個有限fixture確認原重疊不分配與area=yes→uncertain政策。area:highway-only仍未獨立驗證，不以Not applicable解除限制。',
 '3. NEW-11 Node314697918至原里界0.175526423915m，contains／covers都只命中6300800036，無重疊，VB-S1／S2均權重1；靠近邊界不等於共界，不buffer／snap。',
 '4. INT-S2-D10／D20及實體路口整合正式Deferred；凍結INT-S1 v2.1的「OSM道路拓樸交會節點」命名。普通J為主，J+U及VB-S2敏感度保持；U/(J+U)在分母0留NA，非錯誤率或實體路口上下界。原分類不改。',
 '5. 全市不確定性集中、J/J+U或VB差異、增量環境資訊與共線性目前均未評估；不能由道路密度極端選樣24里推出全456里結論。三候選採用建議為Blocked pending review/diagnostics，無實證支持正式採用任一項。建議停止擴張來源／方法，先審查8案，再依原條件判Gate；6.3仍需另授權。',
 f"6. 獨立{verification['checks_passed']}項核對、15個拒絕案例、3份新Notebook乾淨執行（8內嵌PNG、0error）。原2452前序檔受保護，PROJECT為唯一授權例外；原Manifest109筆核對（歷史PROJECT對起始bytes）。原PBF／道路長度／Pilot重算0；網路／套件／環境／ACL／安全變更0。原6H／11比較／7主模型、171預算、Findings01–07／E62與正式進度74%保持；事故Outcome相關／fit、正式變數採用及Git寫入0。",
 '## B. Required Numerical Tables', '### Table 1 — Final QA Review（全24案；★本次補充8案）']
 data=[]
 for r in review.itertuples():
  pending=r.original_qa_case_id in c.PENDING;data.append(dict(Case=('★ ' if pending else '')+r.original_qa_case_id,Original_problem=r.original_target,Supplemental_evidence=r.supplemental_evidence,Technical_status=r.supplemental_review_status,Student_status='Pending new result' if pending else 'Accepted limited QA',Blocking=pending))
 out.append(table(pd.DataFrame(data)));out.extend(['### Table 2 — Original Center versus Actual Node',table(centers[['case_id','original_point_id','target_node_id','center_node_distance_m','original_method_classification','original_location_result','any_strictly_closer_candidate']]),'三指定Node均在原90m圖框內，且沒有更近的degree≥3候選；這不使其成為原幾何中心的確認。完整座標、相鄰原Node／Way、分支與高度／通行tags保存於CSV及local_way_node_evidence.json。', '### Table 3 — Fallback Target Audit',table(fallback[['case_id','target_category','matching_real_case_count','technical_status','fallback_actual_classification','synthetic_support']]),'查詢僅既有完整Way區域快取及已保存原Node：不再解析全臺PBF、不擴張地區或道路資格、不下載。未觀測不等於類型不存在；近界不能冒充真正共界，原fallback仍保留其本身分類。全13個全臺area標籤的原概況不是本研究區可用真實實例，本輪不回頭解析搜尋。', '### Table 4 — Full-city Construction Gate',table(pd.DataFrame(c.read('unit62b_full_city_construction_gate_v2.json')['requirements'])),'**Status B：Task17必要學生審查未完成。** 沒有已證明的快取內系統性分類錯誤，但稀有型態真實效度及area:highway-only未驗證限制保持；不能以缺少真實案例的Not applicable自動解除。', '### Table 5 — Citywide Junction Classification',table(pd.DataFrame([dict(Classification=k,Unique_node_count='Not executed',Share='NA',Main_J_inclusion=v) for k,v in [('ordinary_topological_junction','Yes'),('uncertain','No; JU sensitivity only'),('ramp_network_junction','No'),('roundabout_entry_node','No')]])),'全市數值尚未產生，NA不是0。原Pilot1369普通／188不確定／28匝道／4圓環入口只保留為已驗收歷史，不當作全市計數。','### Table 6 — Village-level Candidate Descriptive Statistics',table(pd.DataFrame([dict(Variable=r['candidate_field'],Valid_N='Not executed',Mean='NA',SD='NA',Median='NA',P25='NA',P75='NA',Zero='NA',Missing='NA') for r in c.read('intersection_definition_registry_v2_1.json')['candidate_fields']])),'未建立456里候選，沒有全市分布或行政區統計；不將未建置稱為456筆缺失。','### Table 7 — Uncertainty Diagnostics',table(pd.DataFrame([dict(Scope='456 villages / districts',J='Not executed',U='Not executed',Uncertainty_share='NA',Reason='StatusB; no new citywide diagnostic')])),'原24里188不確定中劍潭99為歷史極端Pilot證據，不能推論全市地理集中程度。','### Table 8 — Definition Sensitivity',table(pd.DataFrame([dict(Variable=v,J_result='Not executed',JU_result='Not executed',Median_difference='NA',P95_difference='NA',Spearman='NA') for v in ['count','density per km2','nodes per compatible road km']])),'### Table 9 — Boundary Sensitivity',table(pd.DataFrame([dict(Variable=v,VB_S1='Not executed',VB_S2='Not executed',Affected_villages='NA',Maximum_difference='NA') for v in ['count','density','per road km']])),'僅NEW-11逐案核對兩規格同里且權重1，不宣稱全市VB差異為0。','### Table 10 — Environmental Associations（21配對均未執行）'])
 xs=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio','observed_signal_location_density','crosswalk_area_ratio'];out.append(table(pd.DataFrame([dict(Candidate=j,Existing_X=x,Pearson='NA',Spearman='NA',Valid_N='Not executed',Limitation='Task17B; no fullcity candidate') for j in ['J','J/A','J/L'] for x in xs])))
 out.extend(['### Table 11 — EXT-I1–I4 Design Diagnostics',table(pd.DataFrame([dict(Design=d,Eligible_N='Not executed',Columns='NA',Rank='NA',Maximum_VIF='NA',Scaled_condition='NA',Recommendation='Pending fullcity QA gate') for d in ['REG-S3 matched reference','EXT-I1 + J/A','EXT-I2 + J/L','EXT-I3 replace RD with J/A','EXT-I4 + J, free logA audit']])), '全市設計未建立，X-only投影0。不得把U62原REG-S3 VIF移植為本輪候選診斷。','### Table 12 — Candidate Adoption Recommendation',table(pd.DataFrame([dict(Candidate=j,Incremental_information='Not evaluated',Measurement_quality='Limited QA; new8 humanPending',Collinearity='Not evaluated',Recommended_role='Blocked pending QA / fullcity diagnostics') for j in ['ordinary J','J/A','J/L']])),'### Table 13 — Proposed Supplementary Research',table(pd.DataFrame([dict(Question='納入道路拓樸資訊後，RD與路口附近事故比例的條件關聯是否改變？',Candidate='J/A or J/L; one-for-one replacement; limited JU sensitivity',Model='Original REG-S3 matched sample vs frozen EXT-I1/I2/I3; I4 remains design audit',Additional_budget='Current0; future provisional maximum5 incl1 common-sample reference+3 extensions+1 optional sensitivity',Limitation='Post-U62 exploratory; no causal mediation/risk claim; need fullcity evidence before selection',Approval='Not approved / not executed; original171 unchanged')])),'### Table 14 — Final Status'])
 handoff=c.read('unit62b_final_student_decision_handoff.json');fields=['unit62b_phase1_student_approval','accepted_original_qa_cases','supplemental_qa_completion','supplemental_qa_student_approval','int_s2_d10_status','int_s2_d20_status','primary_boundary_specification','primary_node_definition','full_city_construction_gate','full_city_candidate_constructed','formal_new_feature_adoption_authorized','new_accident_outcome_association_analysis','real_accident_outcome_model_fits','primary_hypotheses_modified','chapter6_model_budget','official_research_progress','unit63_execution_authorized','git_write_authorized'];out.append(table(pd.DataFrame([dict(Item=k,Actual_result=handoff[k]) for k in fields])))
 out.extend(['## C. Research Interpretation and Limits',
 '本次完成的是原拓樸研究對象與稀有案例資格的澄清，尚無增量環境資訊或事故模型證據。OSM共享原Node的多分支交會與實體獨立路口不同；同一Node的多Way不倍增，橋隧端點不全面刪除，衝突高度／通行／面積表示／重訪或重合分支依原政策保留uncertain。特殊匝道與圓環入口不加入J或J+U。沒有實體路口清冊，不報精確率、召回率或錯誤率。',
 '相容每公里分母為原15類完整PBF Way的inclusive聯集線長，來自已驗收road_length_compatibility.csv；原扣共界effective L另保留，不混用。同口徑ID=IR×RD，正值才有log恆等式，不能把三個對數同放一模型。固定里界、孔洞與微量重疊不修復；真正共界可作VB-S2 1/k，正面積重疊不可直接套共界分配。',
 '四類稀有目標未觀測的風險與原標籤缺漏仍須人工接受，新增area=yes人工fixture不等於area:highway-only或真實面物件已驗證。這項未驗證沒有以N/A解除，也未偷偷修改分類方法。當前停止主因是必要新8案學生接受缺失；若審閱揭露實質方法問題，應保留舊結果、界定最小修訂並重判StatusC，不直接跨入全市。',
 '目前不推薦正式採用任何新欄位，也沒有理由因本次有限QA擴大來源或再搜尋整合參數。8案接受後可重新判定原已授權的條件性建置；候選資料／21配對／EXT診斷完成後才有條件採用論據。原主線6.3需另授權，不被車流／VKT研究綁住。',
 '## D. Technical Delivery and Validation',table(executions[['path','clean_kernel','code_cells','embedded_PNG','errors','seconds','sha256']]),
 f"獨立{verification['checks_passed']}項saved-file／原始ref／座標與配對核對，另15個guard拒絕案例；40個要求驗證領域中條件性10項明列Not executed，不冒稱數值通過。新增2項人工fixture，原24項不重跑。原2452檔保持，PROJECT只首組現行兩列與追加本輪；還原兩列後歷史前綴逐bytes一致。原Manifest109筆除PROJECT現行例外外保持，歷史PROJECT對起始bytes核對。原expected pins未以新baseline替換。",
 '原.venv／安全／ACL不變，沿既有Windows DSSI kernel與既有connection流程；三次review只讀saved QA，網路／PBF／GIS重算0。首次新程式的Node ID索引與欄同名排序歧義修正為索引排序後完成，未改原輸入或分類。ModeA本地；FullModeB／跨機器未驗證。正式Notebook含教師Background欄位順序、套件、五表實際前十筆、全部使用欄位數值／類別摘要、The actual analysis starts below及22研究章節；8內嵌PNG。',
 'Git沿學生合法新main／HEAD／cached origin/main=f137dc0d23cc041bd026a39de98f250d0c2e7350，stage空；本輪tracked diff僅PROJECT，其餘續篇新檔待學生檢閱。cached ref不證明即時push，未fetch／stage／commit／push／pull／reset／clean／換分支。三共同作者與DA詹明翰／DE謝子詮／PM曾翊涵為預定責任；Codex協助本輪實作，個別人工作業與教授／全組驗收不推定。',
 '### 45項技術驗收',table(pd.DataFrame(rows)),f"計數：{dict(collections.Counter(r['status'] for r in rows))}；新8案實際接受及最終人工驗收Pending。Pass表示已授權的查核／合法停止完成，不是所有原目標真實效度通過。",'### Formal Artifacts'])
 for label,path in [('研究續篇Notebook',MAIN),('處理續篇Notebook',PROCESS),('五表共用資料文件',DOC),('QA圖文審閱包',PREFIX+'supplemental_qa_student_review.md'),('完整新8案證據',PREFIX+'unit62b_supplemental_qa_evidence.json'),('版本化INT-S1契約',PREFIX+'intersection_definition_registry_v2_1.json'),('全市Gate v2',PREFIX+'unit62b_full_city_construction_gate_v2.json'),('最終交接',PREFIX+'unit62b_final_student_decision_handoff.json'),('Checkpoint',PREFIX+'unit62b_continuation_checkpoint.json'),('續篇Manifest',PREFIX+'delivery_manifest_continuation.json')]:out.append(f'- [{label}](../{path})')
 out.append('逐檔bytes／SHA見續篇Manifest，原第一階段Manifest不覆寫。Manifest自身及兩份敘述報告排除以免循環，正式sealed後另逐檔核對。五表保留cases3／4／1／8／24各自樣本／schema，不是456里環境資料。')
 out.append('**保存交付即STOP。** 下一個合法工作為學生接受或指出新8案與限制的問題，再判Gate；本次沒有事先接受新結果的授權。原正式變數／核心契約與171模型上限不改，6.2C／6.3–6.5未授權。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2B continuation supplemental QA and gate handoff`。')
 text='\n\n'.join(out)+'\n';(c.ROOT/REPORT).write_text(text,encoding='utf8');(c.OUT/'unit62b_continuation_completion_report.md').write_text(text.replace('](../','](../../../../'),encoding='utf8')
 print('Saved full report with14 tables and45 honest acceptance statuses')

def seal():
 c.save('git_final_state_continuation.json',c.gitstate());c.save('visual_review_continuation.json',dict(figures=[dict(case_id=r['case_id'],sha256=r['sha256'],review='Rendered review completed; original center/fallback/Node distinct, no physical truth claim') for r in c.read('supplemental_visual_qa_registry.json')],student_review=False))
 # Record actual chronological chain, including stage C03 captured after location audits.
 records=[]
 for p in c.OUT.glob('checkpoint_C*.json'):
  if p.name=='checkpoint_C16.json':continue
  d=json.loads(p.read_text(encoding='utf8'));records.append((d['updated_at_utc'],p,d))
 previous='phase1 checkpoint17'
 for _,p,d in sorted(records):
  d['previous_continuation_checkpoint']=previous;p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8');previous=d['stage']
 c.checkpoint('C16',['All8 finite supplemental QA and8 figures saved','Three new notebooks clean; original phase1 unchanged','Independent checks, bounded proposals, report and PROJECT scoped update complete'],['Student reviews8 concrete supplemental results; STOP before conditional fullcity'],status='supplemental_qa_complete_pending_student_review',technical_review_status='Complete within authorized finite QA scope',necessary_human_reviews_pending=c.PENDING,previous_continuation_checkpoint=previous)
 # Explicit own outputs plus project; never add raw PBF/cache/runtime/old files as new outputs.
 outputs=[p for p in c.OUT.rglob('*') if p.is_file() and p.name not in ['delivery_manifest_continuation.json','unit62b_continuation_completion_report.md','delivery_seal_verification.json']]
 outputs.extend(p for p in c.DATA.rglob('*') if p.is_file())
 outputs.extend([c.ROOT/MAIN,c.ROOT/PROCESS,c.ROOT/'PROJECT.md'])
 for folder in ['finding','data/code']:
  outputs.extend(p for p in (c.ROOT/folder).glob('*.py') if 'unit62b_continuation' in p.name)
 outputs=sorted(set(outputs));manifest=dict(version='continuation-1',status='StatusB human review pending',original_phase1_manifest_sha256=c.sha(c.BASE/'delivery_manifest.json'),files=[dict(path=p.relative_to(c.ROOT).as_posix(),bytes=p.stat().st_size,sha256=c.sha(p)) for p in outputs],exclusions=['Manifest itself','Two narrative completion reports','Post-seal verification JSON to avoid cycle','Raw PBF, original caches and runtime are protected inputs, not new outputs'],formal_feature_adoption=False,fullcity_constructed=False)
 c.save('delivery_manifest_continuation.json',manifest)
 bad=[]
 for r in manifest['files']:
  p=c.ROOT/r['path']
  if p.stat().st_size!=r['bytes'] or c.sha(p)!=r['sha256']:bad.append(r['path'])
 assert not bad,bad
 # Verify local links only after manifest/checkpoint actually exist.
 missing=[];documents=[c.ROOT/REPORT,c.OUT/'unit62b_continuation_completion_report.md',c.OUT/'supplemental_qa_student_review.md']
 for p in documents:
  for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
   if link.startswith(('http:','https:','#')):continue
   target=(p.parent/unquote(link.split('#')[0])).resolve()
   if not target.exists():missing.append(dict(document=p.relative_to(c.ROOT).as_posix(),target=link))
 assert not missing,missing
 for record in c.read('notebook_execution_continuation.json'):
  p=c.ROOT/record['path'];n=nbformat.read(p,4);assert c.sha(p)==record['sha256'];assert all(o.output_type!='error' for cell in n.cells for o in cell.get('outputs',[]))
 checkpoint=c.read('unit62b_continuation_checkpoint.json')
 for r in checkpoint['completed_output_sha256']:assert c.sha(c.ROOT/r['path'])==r['sha256'],r['path']
 for p,h in c.read('notebook_input_bindings_continuation.json')['bindings'].items():assert c.sha(c.ROOT/p)==h,p
 project_record=c.read('PROJECT_continuation_update_validation.json');raw=(c.ROOT/'PROJECT.md').read_bytes()[:len((c.ROOT/'PROJECT.md').read_bytes())]
 restored=raw.decode('utf8').split('\n\n### Unit 6.2B Continuation — Final QA（2026-12-02）',1)[0]
 for r in project_record['replacements']:restored=restored.replace(r['new'],r['old'],1)
 # Exact historical prefix restoration was checked at write time; verify saved prefix by length of old-plus-two-row changes.
 old=(c.TEMP/'PROJECT_before.md').read_bytes();delta=sum(len(r['new'].encode('utf8'))-len(r['old'].encode('utf8')) for r in project_record['replacements']);prefix=raw[:len(old)+delta].decode('utf8')
 for r in project_record['replacements']:prefix=prefix.replace(r['new'],r['old'],1)
 assert prefix.encode('utf8')==old
 c.save('delivery_seal_verification.json',dict(manifest_sha256=c.sha(c.OUT/'delivery_manifest_continuation.json'),files_verified=len(manifest['files']),mismatches=bad,local_report_links_missing=missing,notebook_saved_sha_outputs_verified=True,all_notebook_input_bindings_verified=True,checkpoint_output_hashes_verified=True,PROJECT_historical_prefix_restored_byte_identical=True,checkpoint='C16',final_gate='B',human_review_required=True,report_sha256=c.sha(c.ROOT/REPORT),asset_report_sha256=c.sha(c.OUT/'unit62b_continuation_completion_report.md')))
 print('Sealed',len(manifest['files']),'outputs; manifest SHA',c.sha(c.OUT/'delivery_manifest_continuation.json'))
if __name__=='__main__':
 action=sys.argv[1]
 if action=='project':project()
 elif action=='report':report()
 elif action=='seal':seal()
