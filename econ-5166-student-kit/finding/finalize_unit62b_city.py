"""Final StatusA candidate delivery; preserve the complete earlier StatusB record."""
from pathlib import Path
import sys,json,re,collections
from urllib.parse import unquote
import pandas as pd,nbformat
import unit62b_city_control as c
from unit62b_city_delivery import MAIN,PROCESS,DOC,FILES
from unit62b_continuation_delivery import table
REPORT='report/taipei-historical-osm-topology-intersection-full-city-completion.md'
PREFIX=c.OUT.relative_to(c.ROOT).as_posix()+'/'

def update_project():
 old=(c.TEMP/'PROJECT_before_city.md').read_bytes();text=old.decode('utf8');lines=text.splitlines(keepends=True);replacements=[]
 for i,line in enumerate(lines):
  if line.startswith('| Current task / target variables |') and not replacements:
   new='| Current task / target variables | Unit6.2B新8案已實際接受，Gate A完成全456里隔離候選（J24448／U2046／R723／Q147）、四規格1824列、全21環境配對及EXT-I1–I4設計診斷。J/L優先條件補充、J/A有限replacement、J原量描述。正式採用False，原171與進度74%保持；C16A交付即STOP，待最終採用與6.3另授權。 |';replacements.append(dict(old=line,new=new+('\r\n' if line.endswith('\r\n') else '\n')));lines[i]=replacements[-1]['new']
  elif line.startswith('| Assignment constraints |') and len(replacements)==1:
   new='| Assignment constraints | 原A/B/C、Association、正式Registry、6H／11比較／7主模型／REG-S3、171預算／84LODO／63cov-only及Findings01–07／E62保持。INT-S2 Deferred；只四規格候選及21環境配對、EXT X-only；本批無下載／安裝／PBF或原Pilot重算。事故Outcome相關／fit、正式變數採用、Git寫入0。候選及最多4補充fit僅待採決，6.2C／6.3–6.5與車流／VKT未授權。 |';replacements.append(dict(old=line,new=new+('\r\n' if line.endswith('\r\n') else '\n')));lines[i]=replacements[-1]['new']
 assert len(replacements)==2;prefix=''.join(lines);restored=prefix
 for r in replacements:restored=restored.replace(r['new'],r['old'],1)
 assert restored.encode('utf8')==old
 appendix='''

### Unit 6.2B Full-city — Actual QA Acceptance and Conditional Construction（2026-12-02）

學生明示「接受 8 案結果及限制，續判全市建置資格」，因此本輪將新8案有限圖資／方法查核接受登錄；原16＋新8共24案，非實體真值。原StatusB／C16交付72份成果、QA圖／Notebook／report／manifest全部保留，不覆寫歷史。Gate v3=A：固定區域未觀測四稀有目標及area:highway-only未驗證限制已揭露並接受，原分類政策未改；INT-S2-D10/D20維持Deferred。

直接用已保存原Node配對與相容道路長度，建隔離456×60主表、四規格1824×16明細、27364原市域節點、55285區域配對ledger與兩boundary分配表。全市J24448／U2046／R723／Q147；另27921區域節點在原市域外或孔洞，不當作全市缺失里。當前市域均唯一內部配對，未觀測合法共界／非唯一重疊節點，VB-S1=VB-S2各里差0；不代表邊界政策普遍無影響。相容inclusive L與原effective L分開，固定原里界不snap／buffer／repair，原路長、道路密度與major不改。

U/(J+U)=7.7225%，等里平均6.0267%；306里有U，前10里U500占全U24.4379%。劍潭U99／(J+U202)=49.0099%，非誤判率。J與JU每公里Spearman0.966449，差的典型0.266563／P951.637351／最大3.457789節點/km。原24里Pilot為極端選樣，現在全市結果獨立列出，未重跑Pilot。

全21環境相關保留：J/A×RD r0.861256／rho0.863760，有共同A；J/L×RD r0.471454／rho0.421067。EXT-I1最大VIF7.7408；EXT-I2 2.9904；EXT-I3 2.9816；EXT-I4自由logA8.3347，所有456里滿秩。保留原區碼dummy基準，最初中文名參照修正後只重做X投影：實際70、最終unique35，另獨立逆相關矩陣檢查；非事故fit，不計入171。J/L為優先有條件補充、J/A建議有限replacement對照、J原量描述；無事故解釋力／因果中介證據。最多4額外fit僅提案、授權0，原171不增加。

新3Notebook原DSSI kernel乾淨review（14PNG／0error），203獨立斷言群、原55285點covers集合及5472比值／計數格核對、18負向guard案例通過。原PBF／GIS分類／路長／Pilot重算0，網路、套件／原環境／ACL／安全變更0。原2452前序檔及上一72份交付保護，PROJECT為唯一例外：只首組現行兩列＋本附錄，還原兩列後前綴逐bytes一致。ModeA；FullModeB／跨機器未驗證。原6H／11比較／7模型／REG-S3、Findings01–07／E62、正式進度74%與Roadmap保持；正式A/B/C／Association／Registry合併0、事故Outcome相關／fit0、Git寫入0。

[全市研究Notebook](finding/taipei_historical_osm_topology_intersection_full_city.ipynb)、[全市完成報告](report/taipei-historical-osm-topology-intersection-full-city-completion.md)、[Gate A登錄](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/unit62b_full_city_construction_gate_v3.json)、[候選採用建議](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/junction_candidate_adoption_proposal.json)、[最終交接](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/unit62b_final_student_decision_handoff.json)、[全市Manifest](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/delivery_manifest_city.json)。C16A技術交付完成即STOP；全市最終技術接受／各候選正式採用／最多4fit／Unit6.3另待學生採決，不自動新增6.2C、進入6.3–6.5或啟動車流／VKT。

#### Unit 6.2B Full-city Data Artifacts

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''
 for s in c.read('candidate_schema.json')['datasets']:
  p=s['path'];appendix+=f"| {Path(p).name} | 隔離候選／品質；{s['rows']}×{s['columns']}；非正式採用 | [{Path(p).name}]({p}) | [共用資料文件]({DOC}) | [處理Notebook]({PROCESS}) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | {s['sha256']} |\n"
 path='data/processed/unit62b_intersection_candidates/candidate_schema.json';appendix+=f'| 六表schema | 全欄單位／定義／NA／來源 | [schema]({path}) | [共用文件]({DOC}) | [實際文件程式](finding/unit62b_city_delivery.py) | 完整逐欄清冊 | {c.sha(c.ROOT/path)} |\n'
 appendix+='''
#### Unit 6.2B Full-city Key Contributions

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA預定主責） | 網絡候選／增量資訊與補充研究採決預定責任；Codex協助本輪實作、統計與圖，個別人工完成未確認 | 待提交，由學生VSCode操作 |
| 謝子詮（DE預定協作） | 原快取／候選資料及重現性預定責任；個別人工完成未確認 | 待提交；不以Git作者推定人工作業 |
| 曾翊涵（PM預定審查） | 範圍／品質／正式採用及模型預算預定審查；全市最終技術審查Pending | 待提交；教授／全組驗收未確認 |
'''
 (c.ROOT/'PROJECT.md').write_bytes(prefix.encode('utf8')+appendix.encode('utf8'));c.save('PROJECT_city_update_validation.json',dict(original_sha256=c.sha(c.TEMP/'PROJECT_before_city.md'),original_bytes=len(old),replacements=replacements,restored_prefix_byte_identical=True,artifact_rows_added=7,official_progress=.74,model_budget=171));print('PROJECT scoped update saved; prior StatusB appendix retained')

def report():
 f=pd.read_csv(c.DATA/FILES[0],dtype={'village_id':str});review=pd.read_csv(c.DATA/FILES[-1]);centers=pd.read_csv(c.prior.DATA/'qa_center_node_location_audit.csv');fallback=pd.read_csv(c.prior.DATA/'qa_fallback_target_verification.csv');concentration=c.read('junction_uncertainty_concentration.json');verification=c.read('unit62b_city_independent_verification.json');executions=pd.DataFrame(c.read('notebook_execution_city.json'));diagnostics=c.read('junction_candidate_design_diagnostics.json')['designs']
 out=['# Unit 6.2B — Full-city Junction Candidate Completion Report','2026-12-02；繁體中文；Mode A；**新8案實際接受後Gate A授權範圍已完成；候選正式採用及6.3未授權，技術交付後STOP。**','## A. Executive Summary',
 '**已完成全456里隔離式道路拓樸交會節點候選、四規格敏感度、21組完整環境配對與EXT-I1–I4設計診斷。** 新8案的有限查核結果與限制已由學生實際接受；原16案及第一階段接受不變。原Status B／C16及72份交付完整保留，本輪另立full_city子目錄。',
 '1. 三個原GEO中心與指定Node不同位置，屬圖資對應／呈現澄清；沒有修改原INT-S1分類。四類稀有真實目標仍未觀測，不將fallback當驗證成功。NEW11距里界0.175526424m、唯一里6300800036且VB-S1=VB-S2權重1。學生接受的是這些具體結果與限制，不是獨立實體路口真值。',
 '2. Gate A後直接重用已保存分類、配對與路長：原市域內27364個原Node，包括普通J24448、不確定U2046、匝道R723、圓環入口Q147。主表456×60、四規格明細1824×16；另保留區域55285點ledger與分配明細。區域另外27921點在原市域外或孔洞，不能當作全市漏配里數。',
 '3. 主J典型里中位48、範圍4–322；每公里J中位7.983551節點/km。U/(J+U)城市合計比7.7225%，等里均值6.0267%；306里有U、前十里500個占全U24.4379%。劍潭里U99／202=49.0099%，不是誤判率。保留全部高不確定里。',
 '4. J與J+U之數量、密度、每公里排序相關分別約0.982113、0.990945、0.966449。每公里差中位0.266563、P951.637351、最大3.457789。當前原市域Node全為唯一里內，未觀測合法共界／非唯一重疊節點，VB-S1/S2全里差0；不推論邊界政策一般無影響。',
 '5. J/A與原RD r=.861256／rho=.863760，共用面積；EXT-I1最大VIF7.740838。J/L與原RD r=.471454／rho=.421067，EXT-I2最大VIF2.990379，較有不同網絡資訊。EXT-I3 replacement最大2.981609；EXT-I4自由logA最大8.334656。全部456里滿秩，不能因此保證事故模型收斂或空間推論可靠。',
 '6. 建議J/L優先有條件補充、J/A保留描述及有限replacement比較、J原量維持描述用途。沒有事故Outcome解釋力／因果／風險實證。最多4次新補充fit只提案、授權0，原6H／11比較／7主模型／REG-S3與171上限不改；正式新增／合併研究變數0，候選正式採用False。建議結束當前來源／方法擴張，審查成果後另決定原6.3，不以車流/VKT作前提。',
 '7. 三份新Notebook乾淨執行、14PNG、0error；203個獨立斷言群、55285原點covers集合、5472計數／比值格及18負向授權案例通過。X-only最終35投影；為恢復原區碼dummy參照修正初次中文名基準，實際共70投影，事故Outcome fit0、不計171。原PBF／GIS分類／路長／Pilot重算、網路／套件／原環境／ACL／安全變更與Git寫入均0。正式進度74%保持，6.2C／6.3–6.5及車流/VKT均未授權。',
 '## B. Required Numerical Tables','### Table 1 — Final QA Review（24案皆有限接受；★本次8案）']
 rows=[]
 for r in review.itertuples():rows.append(dict(Case=('★ ' if r.original_qa_case_id in c.prior.PENDING else '')+r.original_qa_case_id,Original_problem=r.original_target,Supplemental_evidence=r.supplemental_evidence,Technical_status=r.supplemental_review_status,Student_status='Accepted actual supplemental result/limits' if r.original_qa_case_id in c.prior.PENDING else 'Accepted original limitedQA',Blocking=False))
 out.append(table(pd.DataFrame(rows)));out.extend(['### Table 2 — Original Center versus Actual Node',table(centers[['case_id','original_point_id','target_node_id','center_node_distance_m','original_method_classification','original_location_result']]),'原中心沒有degree≥3節點，指定Node均在原圖框內但位置不同；未把附近Node當原位置確認，也未因此改分類。精確原座標／完整Way refs及tags見前一續篇保存證據。','### Table 3 — Fallback Target Audit',table(fallback[['case_id','target_category','real_case_found','matching_real_case_count','technical_status','synthetic_support']]),'四類真實目標均未觀測，原fallback只保留自己的分類。原共界／異ID人工測試不重跑；本續篇已補原面積重疊及area=yes有限fixture。area:highway-only未獨立驗證，限制由學生明示接受；不以Not applicable解除，不擴張道路資格或改分類。','### Table 4 — Full-city Construction Gate',table(pd.DataFrame(c.read('unit62b_full_city_construction_gate_v3.json')['requirements'])),'新8案實際回覆為「接受 8 案結果及限制，續判全市建置資格」；Gate v3=A。Gate保存建置前凍結狀態，實際完成結果另見execution及最終handoff。','### Table 5 — Citywide Junction Classification',table(pd.read_csv(c.OUT/'junction_city_classification.csv')),'所有27364市域點皆唯一嚴格里內；真正共界、city-boundary及面積重疊當前0。55285區域快取另27921點為市域外／孔洞語義，不計入城市合計，也不當作27921個全市漏配。J/U/R/Q各為互斥Node分類；圓環入口不是獨立圓環普查。','### Table 6 — Village-level Candidate Descriptive Statistics（完整四規格）',table(pd.read_csv(c.OUT/'junction_descriptive_statistics.csv')),'所有count/density/perkm都有456里有效，真實零與NA分開；主J沒有零里，U有150零里。城市U/(J+U)=7.7225%與等里U-share均值6.0267%不同。完整SD ddof1、P5/25/50/75/95與IQR均列，不混城市節點總量與典型里平均。','### Table 7 — Uncertainty Diagnostics'])
 district=pd.read_csv(c.OUT/'junction_district_summary.csv');out.append(table(district.loc[district.specification.eq('INT-S1-J-VB1'),['district_name','villages','J_sum','U_sum','uncertainty_share_aggregate','equal_village_uncertainty_mean']]))
 out.extend(['**U最多10里（附J+U分母與主原因）**',table(pd.read_csv(c.OUT/'junction_uncertainty_top10_count.csv')),'**U比例最高10里（保留分母，不當方法錯誤率）**',table(pd.read_csv(c.OUT/'junction_uncertainty_top10_share.csv')),'**原因計數可重疊，不能直接相加作互斥節點數**',table(pd.read_csv(c.OUT/'junction_uncertainty_reasons.csv')),'U集中於少數地區，前10里占500/2046=24.4379%；主要明示通行限制1437個、一般高度衝突169、橋隧端點高度衝突235、Way重訪285，理由有重疊。未刪高U里或把原24里極端Pilot當全市。','### Table 8 — Definition Sensitivity',table(pd.read_csv(c.OUT/'junction_definition_sensitivity.csv')),'每里絕對差與相對差完整另存junction_definition_sensitivity_by_village.csv；原J0時相對差保留NA，本資料主J0里數0。J+U不是實體路口上界，差不等於漏計錯誤。','### Table 9 — Boundary Sensitivity',table(pd.read_csv(c.OUT/'junction_boundary_sensitivity.csv')),'四規格VB-S1/S2數值目前一致，不另展開21相關或增加VB事故模型。原精確座標未命中共界不代表真實道路不在行政邊界附近。','### Table 10 — Environmental Associations（全部21組）',table(pd.read_csv(c.OUT/'junction_environmental_correlations.csv')),'每組N456、無事故Outcome、無一般iid p/CI或正式檢定。J/A與人口密度.677368、號誌密度.487353、行穿面積比.667040皆涉及共同A；設施不是真值。J/L與major比−.448431，與人口密度.558154，呈不同描述輪廓；低相關不證明事故解釋力較佳。J原量與密度的研究對象不同，原尺度圖僅描述，未另外新增J×A/L相關。','### Table 11 — EXT-I1–I4 Design Diagnostics'])
 out.append(table(pd.DataFrame(diagnostics)[['design','eligible_N','design_columns','rank','maximum_VIF','condition_original','condition_reporting_increment','condition_continuous_zscore']]))
 out.extend(['完整奇異值、欄名、sample ID SHA、原樣本matched reference與每區變異另JSON／CSV。全部N456、缺失0，沒有零變異連續X；固定效果沿原population_district_code排序基準，原REG-S3 condition_z=18.824711與U62相同。最初中文名參照僅影響參數化條件數，已改回原區碼；只重做35 X投影，實際70、最終unique35。VIF不用來自動刪原核心變數，沒有EXT-I5/I6或三個恆等對數同模。','### Table 12 — Candidate Adoption Recommendation'])
 proposals=c.read('junction_candidate_adoption_proposal.json')['candidates'];out.append(table(pd.DataFrame([dict(Candidate=p['candidate'],Classification=p['classification'],Priority=p['priority'],Evidence=p['evidence'],Recommended_role=p['role'],Limitation='；'.join(p['limitations'])) for p in proposals])))
 out.extend(['### Table 13 — Proposed Supplementary Research',table(pd.DataFrame([dict(Question='RD與路口附近事故比例的條件關聯在加入拓樸資訊後是否改變？',Candidate='J/L first; J/A replacement; one JU/L sensitivity',Models='Common-sample REG-S3 reference + EXT-I2 + EXT-I3 + one JU definition sensitivity',Additional_budget='Proposed maximum4; current authorized0; reuse identical original reference if available',Limitations='Post-U62 exploratory; no mediation/causal/risk claim; core original model preserved',Approval='Not approved / not executed; original171 unchanged')])),'EXT-I1高重疊及EXT-I4自由面積較高VIF保留設計證據，不優先增加模型；同樣本比較不可因變更樣本誤判係數差異。','### Table 14 — Final Status',table(pd.DataFrame([dict(Item=k,Actual_result=v) for k,v in c.read('unit62b_final_student_decision_handoff.json').items()])),'## C. Research Interpretation and Limits',
 '道路拓樸交會節點頻率和道路總量在概念上不同。J/A與RD高相關，含相同面積分母及城市密集路網共同分布，不是兩變數完全重複的證明；EXT-I1 maxVIF7.74增加解釋成本。J/L與RD相關較低且EXT-I2 maxVIF2.99，較適合一個有限補充問題；仍與網絡表示、原inclusive路長及通行標籤相依，沒有事故解釋能力的證據。J的原量圖可描述里域與路長尺度，但未證明面積主要造成J，亦不將原量自動當控制暴露。',
 '相容分母L取已驗收PBF原15道路類別inclusive線聯集km，原effective／inclusive與major線長各欄完整保持；L正值456。ID=IR×RD僅對同L與A成立，不任意套用原effective RD。原固定geometry.area為A，不取AREA、不重投影修界、不改洞／微重疊。VB-S2只對合法精確共界1/k，正面積重疊／孔洞不硬分配；權重和1不代表實體真實性。',
 'U包含通行／高度／重訪表示等原政策疑義，地理集中不能當作誤判率。J/JU一致性高但局部差異仍可能重要；U最多及比例最高都保存分母，不自動刪里。未觀測稀有類型不等於不存在，已接受的有限QA不能冒充地面真值，area:highway-only沒有新的獨立驗證。全市結果沿固定快取有效，不能外推任何新的道路來源／快照／整合方法。',
 '本輪是隔離候選與環境設計可行性研究，沒有事故Outcome相關、模型、空間推論或新Finding。新原量／比例候選不能改善缺交通暴露、同期actual-use、來源年份與生態因果辨識等既有限制。候選正式採用與補充模型授權分開；建議結束本次資料擴張，先共同審閱新候選，再另決定原6.3，不自動新增6.2C或大規模暴露研究。','## D. Technical Delivery and Validation',table(executions[['path','clean_kernel','code_cells','embedded_PNG','errors','seconds','sha256']]),
 '獨立203斷言群通過，原55285點covers集合完整核對、5472計數／密度／每公里值另以Counter與原polygon重建；Pearson/Spearman用pandas獨立式、VIF用逆相關矩陣對照投影，rank用QR及scipy奇異值核對。不重叫生產Helper自證，不重新解析PBF或跑原道路／Pilot。另18個guard拒絕案例，沒有真的執行被禁止操作。原2452前序檔、第一階段109 manifest與前一續篇72輸出保持；PROJECT唯一例外以各起始bytes還原前綴核對，原expected pins未被新觀測baseline替換。',
 '正式Notebook遵教師Background原欄位順序、套件、六表實際前十筆、全使用欄位numeric／categorical摘要（ID與Boolean按類別、SD ddof1、linear quantile、top10百分比分母全非缺失），22研究章節與14圖；沒有HTML。三次review只讀saved-file，新增相關／X投影／GIS／PBF／fit0；無套件／原環境／ACL／安全變更，沿既有Windows DSSI kernel連線。ModeA本機，FullModeB／跨機器未驗證，原ZIP／來源權利依賴保持。',
 'Git維持學生合法新main／HEAD／cached origin/main=f137dc0d23cc041bd026a39de98f250d0c2e7350，stage空；tracked diff僅PROJECT，其餘本批次新檔待學生檢閱。cached ref非即時push證據，未fetch／stage／commit／push／pull／reset／clean／換分支。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任與三共同作者，Codex協助本輪實作與核對；個別人工作業、教授／全組與全市最終技術驗收未確認。','### Technical Acceptance'])
 criteria=['原Checkpoint正確恢復','未重做已驗收工作','原歷史成果保持','第一階段學生驗收登錄','16案QA核准登錄','8案補充範圍保持','OLD01中心Node核對','OLD08中心Node核對','OLD10中心Node核對','OLD03真實共界查詢','OLD04非唯一配對查詢','NEW09同座標不同Node查詢','NEW12 Area highway查詢','NEW11邊界證據','Fallback政策正確','INTS2正式暫緩','INTS1精確變數命名','J與U定義明確','J+U敏感度契約','VB-S1/S2契約','全市建置閘門正確','必要人工核准未被略過','456里候選資料或合法停止','相容道路分母','不確定性診斷','定義敏感度','邊界敏感度','全市敘述統計','全市候選地圖','21組環境相關','EXT-I1-I4共線性診斷','候選變數採用建議','有限補充模型提案','Notebook乾淨執行','獨立驗證','負向授權測試','原正式研究契約保持','正式模型預算171','研究進度74%','新事故Outcome分析為零','正式事故模型擬合為零','正式新增變數為零','Git寫入為零','最終Checkpoint及Manifest','最終學生研究交接']
 acceptance=[]
 for i,title in enumerate(criteria,1):
  q='授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。'
  if i in [10,11,12,13]:q='固定查詢完成但真實目標未觀測；限制已由學生實際接受，不宣稱fallback真實驗證通過。'
  if i==2:q='原已驗收PBF／分類／路長／Pilot與QA不重做；原區碼參照修正只重做X投影，實際70已記錄。'
  if i in [32,33]:q='採用為有條件建議；補充fit最多4僅提案、當前授權0，原171不變。'
  acceptance.append(dict(number=i,criterion=title,status='Pass',qualification=q))
 c.save('unit62b_city_acceptance_review.json',dict(criteria=acceptance,technical_pass=len(acceptance),final_fullcity_student_acceptance=False,formal_feature_adoption=False,necessary_supplemental8_actual_student_acceptance=True,postseal_verification_required=True));out.extend([table(pd.DataFrame(acceptance)),'45項指授權範圍技術與誠實限制／交接完成；全市最終學生技術接受及候選正式採用仍Pending，不由這份技術表自動核准。','### Formal Artifacts'])
 for label,path in [('研究Notebook',MAIN),('處理Notebook',PROCESS),('共用資料文件',DOC),('456里候選主表','data/processed/unit62b_intersection_candidates/'+FILES[0]),('四規格明細','data/processed/unit62b_intersection_candidates/'+FILES[1]),('候選採用建議',PREFIX+'junction_candidate_adoption_proposal.json'),('有限補充模型提案',PREFIX+'junction_supplementary_model_proposal.json'),('最終交接',PREFIX+'unit62b_final_student_decision_handoff.json'),('Checkpoint',PREFIX+'unit62b_city_checkpoint.json'),('本批次Manifest',PREFIX+'delivery_manifest_city.json')]:out.append(f'- [{label}](../{path})')
 for fig in c.read('city_figure_registry.json'):out.append(f"- [{fig['title']}](../{fig['path']})")
 out.extend(['逐檔bytes／SHA以本批次Manifest封存後核對；Manifest自身、post-seal結果及兩份敘述報告排除避免循環。前一StatusB的manifest及報告原樣保持，PROJECT是有版本化紀錄的唯一前序更新例外。', '**保存交付即STOP。** 全市候選建置與已授權診斷完成，下一個合法工作為學生審查全市技術成果、各候選正式採用與有限補充模型範圍；Unit6.3需另行授權。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2B full-city junction candidate construction and diagnostics`。Codex未做Git寫入。'])
 text='\n\n'.join(out)+'\n';(c.ROOT/REPORT).write_text(text,encoding='utf8');(c.OUT/'unit62b_city_completion_report.md').write_text(text.replace('](../','](../../../../../'),encoding='utf8');print('Saved full report,14 required tables and45 scoped technical criteria')

def seal():
 c.save('git_final_state_city.json',c.prior.gitstate());c.checkpoint('C16A',['Fullcity456 candidates/four1824 specifications completed under actual8 QA acceptance','All21 environmental pairs, EXT diagnostics,14 figures and3 clean notebooks saved','Independent verification, scoped PROJECT, report and handoff complete'],['STOP; student final technical acceptance / individual feature adoption / supplementary model scope / Unit6.3 decision'],status='completed_pending_final_student_review',full_city_constructed=True)
 excluded={'delivery_manifest_city.json','unit62b_city_completion_report.md','delivery_seal_city.json'};outputs=[p for p in c.OUT.rglob('*') if p.is_file() and p.name not in excluded];outputs.extend(p for p in c.DATA.rglob('*') if p.is_file());outputs.extend([c.ROOT/MAIN,c.ROOT/PROCESS,c.ROOT/'PROJECT.md'])
 for folder in ['finding','data/code']:outputs.extend(p for p in (c.ROOT/folder).glob('*.py') if 'unit62b_city' in p.name)
 outputs=sorted(set(outputs));manifest=dict(version='full-city-post-actual-QA-acceptance-1',source_previous_manifest_sha256=c.sha(c.PARENT/'delivery_manifest_continuation.json'),source_phase1_manifest_sha256=c.sha(c.prior.BASE/'delivery_manifest.json'),status='GateA completed; final student adoption pending',files=[dict(path=p.relative_to(c.ROOT).as_posix(),bytes=p.stat().st_size,sha256=c.sha(p)) for p in outputs],exclusions=['Self','Two narrative reports','Post-seal verification JSON','Raw PBF and original caches protected inputs; not new outputs'],formal_feature_adoption=False,accident_outcome_fits=0,original_budget=171,official_progress=.74)
 c.save('delivery_manifest_city.json',manifest);bad=[]
 for row in manifest['files']:
  p=c.ROOT/row['path']
  if p.stat().st_size!=row['bytes'] or c.sha(p)!=row['sha256']:bad.append(row['path'])
 assert not bad,bad
 for p,h in c.read('notebook_input_bindings_city.json')['bindings'].items():assert c.sha(c.ROOT/p)==h,p
 for r in c.read('notebook_execution_city.json'):
  p=c.ROOT/r['path'];assert c.sha(p)==r['sha256'];n=nbformat.read(p,4);assert all(o.output_type!='error' for cell in n.cells for o in cell.get('outputs',[]))
 missing=[]
 for p in [c.ROOT/REPORT,c.OUT/'unit62b_city_completion_report.md']:
  for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
   if link.startswith(('http:','https:','#')):continue
   if not (p.parent/unquote(link.split('#')[0])).resolve().exists():missing.append(dict(document=p.relative_to(c.ROOT).as_posix(),link=link))
 assert not missing,missing
 pr=c.read('PROJECT_city_update_validation.json');raw=(c.ROOT/'PROJECT.md').read_bytes();old=(c.TEMP/'PROJECT_before_city.md').read_bytes();delta=sum(len(r['new'].encode())-len(r['old'].encode()) for r in pr['replacements']);prefix=raw[:len(old)+delta].decode('utf8')
 for r in pr['replacements']:prefix=prefix.replace(r['new'],r['old'],1)
 assert prefix.encode('utf8')==old
 c.protected_check()
 c.save('delivery_seal_city.json',dict(manifest_sha256=c.sha(c.OUT/'delivery_manifest_city.json'),outputs_verified=len(manifest['files']),mismatches=bad,notebook_input_bindings_verified=True,three_notebook_saved_outputs_verified=True,local_report_links_missing=missing,PROJECT_prefix_restoration_verified=True,previous72_delivery_protected=True,phase1_and_prior_artifacts_protected=True,checkpoint='C16A',status='completed_pending_final_student_review',fullcity_constructed=True,formal_feature_adoption=False,original_budget=171,official_progress=.74,report_sha256=c.sha(c.ROOT/REPORT),asset_report_sha256=c.sha(c.OUT/'unit62b_city_completion_report.md')))
 print('Sealed',len(manifest['files']),'files; SHA',c.sha(c.OUT/'delivery_manifest_city.json'))
if __name__=='__main__':
 if sys.argv[1]=='project':update_project()
 elif sys.argv[1]=='report':report()
 elif sys.argv[1]=='seal':seal()
