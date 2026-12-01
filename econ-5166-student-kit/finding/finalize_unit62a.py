"""Finalize authorized Unit6.2A local handoff, no analysis reruns or Git writes."""
from pathlib import Path
import json,math,re,ast
import pandas as pd
import nbformat
import unit62a_control as c
import unit62a_delivery as d

CRITERIA=['原研究成果完整保護','原道路資料版本確認','原拓樸資料完整性核對','原道路變數定義保持','路口拓樸資格判定','候選路口定義建立','平面及立體交叉辨識政策','複雜路口整合政策','圓環及匝道處理政策','行政里邊界處理政策','人工拓樸測試','Pilot選樣契約','Pilot結果或明確阻礙','Pilot圖資品質診斷','候選路口方法比較','全市候選建置閘門','全市候選資料或合理不建置決策','路口數量定義','路口密度定義','每公里道路路口數定義','指標數學依賴核對','候選環境診斷或不適用說明','官方車流資料來源清冊','2024年歷史資料可取得性','2025年歷史資料可取得性','車流時間涵蓋評估','車流空間涵蓋評估','車流資料權利及成本','車流資料品質限制','VKT建置可行性','四種研究方案比較','後續研究設計候選','正式Notebook','獨立驗證','負向授權測試','正式研究變數新增為零','新事故Outcome相關分析為零','正式事故Outcome模型擬合為零','原核心假說及模型預算不變','Checkpoint Manifest及人工交接']
def acceptance():
 execution=c.read('notebook_execution.json')
 assert len(execution)==3 and all(x['clean_kernel'] and x['errors']==0 for x in execution)
 assert sum(x['embedded_PNG'] for x in execution)==13
 for x in execution:
  assert c.sha(c.ROOT/x['path'])==x['sha256']
  nb=nbformat.read(c.ROOT/x['path'],4)
  assert all(cell.execution_count is not None for cell in nb.cells if cell.cell_type=='code')
 evidence={1:'protected_artifact_registry.json',2:'road_archive_audit.json',3:'road_topology_readiness.json',4:'road_variable_contract.json',5:'road_topology_readiness.json',6:'intersection_definition_registry.json',7:'unit62a_research_protocol.json',8:'intersection_method_registry.json',9:'intersection_definition_registry.json',10:'intersection_boundary_diagnostics.csv',11:'intersection_synthetic_tests.json',12:'intersection_pilot_sample.csv',13:'intersection_pilot_results.csv',14:'pilot_visual_QA_registry.json',15:'intersection_method_comparison.csv',16:'full_city_candidate_construction_gate.json',17:'full_city_candidate_construction_gate.json',18:'intersection_definition_registry.json',19:'road_variable_contract.json',20:'road_variable_contract.json',21:'unit62a_independent_verification.json',22:'intersection_candidate_design_diagnostics.json',23:'traffic_data_source_registry.csv',24:'historical_station_verification.json',25:'historical_station_verification.json',26:'traffic_temporal_coverage_assessment.csv',27:'traffic_spatial_coverage_assessment.csv',28:'traffic_data_access_requirements.json',29:'traffic_source_verification.json',30:'traffic_vkt_feasibility.json',31:'research_option_comparison.csv',32:'supplementary_research_design_proposal.json',33:'notebook_execution.json',34:'unit62a_independent_verification.json',35:'unit62a_negative_authorization_tests.json',36:'unit62a_student_authorization.json',37:'unit62a_independent_verification.json',38:'unit62a_independent_verification.json',39:'unit62a_student_authorization.json',40:'unit62a_checkpoint.json'}
 rows=[]
 for i,title in enumerate(CRITERIA,1):
  status='Not applicable' if i==22 else 'Pass'
  qualification='本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。'
  if i in [3,5,7,8,9,13,15,16,17,18,19,20]:qualification='LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。'
  if i==22:qualification='沒有合格全市候選，不計21環境配對、全市分布或EXT-I1–I4 X-only VIF。'
  if i in [24,25,26,27,28,29,30]:qualification='只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。'
  if i==14:qualification='12局部中心彼此>=300m，缺少目標類型有fallback；僅內部圖資QA，人工／地面真值未完成。'
  rows.append({'number':i,'criterion':title,'status':status,'evidence':evidence[i],'qualification':qualification})
 result={'criteria':rows,'summary':{'Pass':39,'Not applicable':1,'Fail':0},'technical_feasibility_delivery_complete':True,'data_capabilities':{'original_OSM_topology':'LevelB','real_INT_S1_S2':'Blocked','fullcity_candidate':'Not generated','historical_traffic':'T2 limited station observations','village_VKT':'Blocked'},'student_final_approval':False,'professor_team_approval':'Unconfirmed'}
 c.save('unit62a_acceptance_review.json',result)
 return pd.DataFrame(rows)

def update_project():
 p=c.ROOT/'PROJECT.md';original=(c.TEMP/'PROJECT_before.md').read_bytes()
 now=p.read_bytes()
 marker='\n\n## Unit 6.2A — Road Network & Traffic Exposure Enhancement Feasibility（2026-12-01）\n'
 if marker.encode() in now:return c.read('PROJECT_update_validation.json')
 assert now==original,'PROJECT changed independently; preserve and inspect before editing'
 focus='| Current task / target variables | Unit6.2A有限可行性本地技術完成：OSM LevelB、24里未確認幾何代理Pilot與12局部QA；全456里拓樸路口未建置。2024/2025 A001單日站表可取得；完整里級VKT受阻。建議A維持原主線、C局部研究可另議。6.2最終學生驗收仍Pending；正式71%、74%待6.2驗收；STOP。 |'
 constraints='| Assignment constraints | 僅Unit6.2A隔離候選及官方來源調查本次獲授權；原A/B/C、Association、正式Registry、6H／11比較／REG-S3、171模型上限／84LODO／63cov-only及Findings01–07／E62保持。新正式變數0、事故Outcome新相關／fit0、分群0、套件／環境／ACL／安全變更0、Git寫入0；6.2B／6.3–6.5與候選採用未授權。 |'
 oldlines={}
 text=original.decode('utf8')
 for key,replacement in [('Current task / target variables',focus),('Assignment constraints',constraints)]:
  matches=[line for line in text.splitlines() if line.startswith('| '+key+' |')]
  assert matches;oldlines[key]=matches[0];text=text.replace(matches[0],replacement,1)
 entries=c.read('isolated_data_bindings.json')['files'];rows=[]
 roles={'pilot_environment.csv':'24里事前環境選樣；無事故／labels','pilot_village_results.csv':'24里不確定GEO-P1結果；確認路口全NA','pilot_geometry_crossings.csv':'2013幾何交點及來源／歸里QA；非OSMnode','current_vd_equipment_locations.csv':'726當期設備點；非2024/25有效車流'}
 for item in entries:
  name=Path(item['path']).name
  rows.append(f"| {name} | {roles[name]} | [{name}]({item['path']}) | [共用四表文件]({d.DOC}) | [處理Notebook]({d.PRODUCER})；unit62a_road_pilot／traffic_assessment | {item['rows']}列，key唯一，saved-file SHA與公式／NA核對；正式採用False | `{item['sha256']}` |")
 appended=marker+'''
學生在Unit6.2後提出道路交會與交通暴露資料增強的有限可行性研究；不是原始事前核心變數。前序研究與本次新增候選分開。原Geofabrik2025-01-01T21:21:00Z ZIP與全部前序檔保持；原ZIP CRS實為EPSG4326，既有工作CRS3826。SHP有way標籤與bridge/tunnel/layer，缺原node identity、junction與access，研究用PBF未找到，判LevelB。

24里依各行政區原道路密度最低／最高各1里、ID平手規則先凍結，不用事故、分群或相關選樣。2013幾何交點紀錄中1553為未確認GEO-P1代理，303點有高度標籤衝突而排除；全部確認路口數NA，不宣稱實體路口普查。12局部QA中心相隔至少300m，含失敗、類型缺口及不確定情況。INT-S1／S2真實拓樸及全456里候選門檻不通過；不建空白CSV，不計候選與事故關聯，亦不對不合格全市候選做21環境配對或EXT-I1–I4 VIF。原線先辨識後歸里、唯一內部主規格／邊界1/k補充及原孔洞重疊限制均保存；10／20m複雜整合僅人工有前提試驗。

官方113／114年度各有23路段站索引；只抽核每年第一站A001大度路實際兩頁表，日期2024-09-10（二）／2025-09-03（三），07–09與17:30–21:30及額外滾動尖峰列。分車種輛數、PCU總計及主線／匝道分開，不能當全天ADT／AADT／完整T5、不能重複加總。現況VD XML UpdateTime2026-11-11，有726設備，725唯一里內、247里54.1667%；只有設備點涵蓋，不是歷史有效流量或道路長度涵蓋，後兩者NA。舊VD回應時間戳2024-11-14，未硬接2026位置；原格式單位／區間仍未完整認證。TDX官方摘要提歷史服務，但臺北2024/25具體端點完整性及金額未驗證；未用帳號／憑證／申請／付費。166031為已下架目錄，107年限閱報告不當新年度資料。

T2局部歷史站點資料可議；T3/T4與里級VKT受阻：缺完整日期、合格路段與方向長度／服務範圍、歷史OSM對照、未監測道路及權利契約。VKT年日數2024=366、2025=365，逐日實量不再乘天數；不以少量道路VKT作全里事故分母，車公里不能替代行人暴露。本次實際事故率0。

建議OptionA維持原主線供學生採決，OptionC可另授權站點局部研究，OptionB需另取同時點node-way拓樸與人工QA，D另立完整暴露研究。全部為待確認方案；原H6-1–6、11Holm比較、REG-S3、171模型上限、84LODO／63cov-only與Finding01–07／E62候選不改。不自行更動Roadmap；Unit6.2人工最終驗收仍Pending，正式71%、其驗收後74%，6.2A不自行加權。6.2B／6.3–6.5與新候選正式採用False。

正式[Notebook](finding/taipei_road_network_traffic_exposure_feasibility.ipynb)47code cells／13PNG／0error，處理4格與共用資料文件5格亦乾淨DSSI kernel通過；review未重算GIS／網路擷取。獨立363項核對及16負向授權案例，21人工拓樸情境；人工規則不等於地面精確率。原2245前序檔逐檔保護，PROJECT唯一授權例外；原固定pins與歷史版本未以本次觀測取代。無套件／環境／ACL／安全變更、Outcome關聯／fit／分群／正式新變數／Git寫入皆0。跨機器FullModeB未驗證，原固定ZIP／權利依賴保持。

Git合法新baseline main／HEAD／cachedorigin=`33deabc36957b5bc68192f98c262e5b6822254d7`，不恢復歷史07a7a92；stage空，cachedref不是即時push證明。新檔與本PROJECT更新待學生VSCode檢閱提交。Codex協助本輪實作／統計與GIS稽核／圖／文件；預定DA詹明翰、DE謝子詮、PM曾翊涵，個別人工工作、學生人工QA、教授／全組驗收未確認。

### Unit6.2A Data Artifacts（隔離候選；非正式Association／Feature Registry）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''+ '\n'.join(rows)+'''

### Unit6.2A Key Contributions（預定分工與實際協助分開）

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA，預定主責） | 道路與交通暴露研究問題／可行性採決之預定責任，個別人工完成未確認；Codex協助本輪程式、GIS／數值稽核與圖文。 | 待提交，由學生VSCode操作；不以Git作者推定個人工作。 |
| 謝子詮（DE，預定協作） | 原來源／拓樸／隔離資料及重現性之預定責任；個別人工完成未確認。 | 待提交。 |
| 曾翊涵（PM，預定審查） | 範圍／資料品質／方案成本之預定審查；人工驗收未確認。 | 待提交。 |

[完整完成報告](report/taipei-road-network-traffic-exposure-feasibility-completion.md)、[來源與結果manifest](finding/assets/taipei_road_network_traffic_exposure_feasibility/delivery_manifest.json)、[學生決策交接](finding/assets/taipei_road_network_traffic_exposure_feasibility/unit62a_student_decision_handoff.json)。**有限可行性交付後STOP；不自行建立全市路口、VKT、新正式模型或開始後續單元。**
'''
  # Preserve original line endings in prefix; appended content uses UTF8/LF.
 prefix=text.encode('utf8')
 restored=text.replace(focus,oldlines['Current task / target variables'],1).replace(constraints,oldlines['Assignment constraints'],1).encode('utf8')
 assert restored==original,'Historical prefix changed outside two authorized rows'
 p.write_bytes(prefix+appended.encode('utf8'))
 result={'original_bytes':len(original),'original_sha256':c.sha(c.TEMP/'PROJECT_before.md'),'restored_prefix_matches_original_bytes':True,'replaced_rows':['Current task / target variables','Assignment constraints'],'old_rows':oldlines,'append_marker':marker,'existing_data_rows_changed':0,'roadmap_weights_changed':False,'unit62_approval_changed':False}
 c.save('PROJECT_update_validation.json',result);return result

def final_audit():
 # Guard all frozen inputs and already completed work after authorized documentation update.
 protected=c.protected_check();git=c.gitstate();initial=c.read('workspace_preflight.json')['git']
 assert git['HEAD']==initial['HEAD'] and git['branch']==initial['branch'] and git['cached_origin_main']==initial['cached_origin_main'] and git['staged']==initial['staged']==''
 c.save('git_final_state.json',git)
 qa=c.read('pilot_visual_QA_registry.json')['locations']
 assert min(math.dist((a['x_m'],a['y_m']),(b['x_m'],b['y_m'])) for i,a in enumerate(qa) for b in qa[i+1:])>=300
 frozen=c.read('checkpoint_04_intersection_definition_freeze.json')['output_sha256']
 for name in ['unit62a_research_protocol.json','intersection_pilot_sample.csv','intersection_definition_registry.json']:
  rec=next(x for x in frozen if x['path'].endswith('/'+name));assert c.sha(c.OUT/name)==rec['sha256'],name
 # Paths and notebook-output hashes, no repeat calculations.
 for rec in c.read('notebook_execution.json'):assert c.sha(c.ROOT/rec['path'])==rec['sha256']
 for rec in c.read('isolated_data_bindings.json')['files']:assert c.sha(c.ROOT/rec['path'])==rec['sha256']
 baseline=c.read('protected_artifact_registry.json')['files'];old_project=next(x for x in baseline if x['path']=='PROJECT.md')
 assert old_project['sha256']==c.sha(c.TEMP/'PROJECT_before.md')
 figures=sorted(c.OUT.glob('*.png'));assert len(figures)==13
 evidence=list((c.OUT/'official_evidence').glob('*'));assert len(evidence)==7 and all(p.stat().st_size<3*1024*1024 for p in evidence)
 c.save('visual_review.json',{'figures':[p.name for p in figures],'images_inspected':'13 research figures; 12 distinct local QA panels checked with original line/point/grade/boundary key; no ground-truth accuracy claim','source_PDF_tables_inspected':['station_A001_2024 pages1–2','station_A001_2025 pages1–2','road station indices2024/25','annual index page2'],'status':'Readable after separating QA centres by>=300m; conditional figures not fabricated','human_student_acceptance':False})
 result={'unit62a_technical_completion':True,'student_approval':False,'protected_previous_files':protected,'original_data_pins_verified':True,'frozen_method_and_pilot_sample_unchanged':True,'isolated_pilot_rows':24,'geometry_crossing_records':2013,'unconfirmed_geometry_proxy_points':1553,'grade_conflict_excluded_points':303,'fullcity_candidate_rows':0,'official_bounded_documents':len(evidence),'official_bounded_document_bytes':sum(p.stat().st_size for p in evidence),'historical_station_documents_verified':2,'equipment_point_coverage_not_historical_traffic':True,'real_accident_outcome_model_fits':0,'new_outcome_associations':0,'X_only_projections':0,'new_formal_research_variables':0,'additional_clustering':0,'new_package_environment_ACL_security_changes':False,'git_writes':0,'unit62b_executed':False,'unit63_65_executed':False,'formal_progress':71,'unit62_final_acceptance':'Pending','next':'STOP; human review'}
 c.save('unit62a_final_delivery_audit.json',result);return result

def main():
 review=acceptance();update_project();audit=final_audit()
 # Regenerate only narrative report (never rebuild executed notebooks).
 d.report()
 reportpath=c.ROOT/d.REPORT
 text=reportpath.read_text(encoding='utf8')
 executions=pd.DataFrame(c.read('notebook_execution.json'))
 detail='\n\n## E. Actual Clean-kernel Execution and Acceptance\n\n'+d.table(executions[['path','clean_kernel','code_cells','embedded_PNG','errors','seconds','sha256']])+'\n\n三次review均GIS重算0、網路擷取0、事故Outcome fit0；無套件、環境、ACL或安全變更。\n\n### 40項技術驗收\n\n'+d.table(review)+'\n\nPass指可行性審查與明確停止決策，不把LevelB、全市路口未生成或VKT受阻改寫為已可用。39項稽核Pass，環境候選診斷Not applicable；學生最終驗收False。\n\n### Data Artifacts and Figures\n\n'
 for item in c.read('isolated_data_bindings.json')['files']:
  detail+=f"- [{Path(item['path']).name}](../{item['path']})：{item['rows']}列×{item['columns']}欄；SHA `{item['sha256']}`。\n"
 detail+='\n'+ '\n'.join(f'- [{p.name}](../finding/assets/taipei_road_network_traffic_exposure_feasibility/{p.name})' for p in sorted(c.OUT.glob('*.png')))
 detail+=f"\n\n本次7份官方小文件合計{audit['official_bounded_document_bytes']:,} bytes；下載與查詢日期不是資料觀測日期。來源／單位／權利未解事項保留。\n\n中斷恢復：三份Notebook第一次乾淨執行請求因自動核准審查額度中斷而未執行；學生明示續跑後相同動作通過。沒有重做Pilot或再次連網。恢復時修正驗證metadata被迴圈變數誤寫的受保護檔數5為實際2245；原逐檔保護檢查未失效，獨立驗證已重新通過。\n\n建議學生自行VSCode檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2A road network and traffic exposure feasibility assessment`。Codex未做Git寫入。\n"
 text+=detail
 text+='\n最後視覺核對已統一Pilot選樣地圖與散點圖的高／低道路密度配色；只重繪該圖及更新研究Notebook內嵌輸出，既有Pilot資料未重算。\n'
 d.write_reports(text)
 c.checkpoint(14,'Final Student Handoff',['Original roads audited; LevelB gate;21synthetic cases;24pilot;12QA;historical survey andVD evidence;VKTlimitations;options;363independent checks;16negative cases;3clean notebooks;PROJECT minimal update;40item review'],[],topology_qualification='LevelB',pilot_rows=24,fullcity_candidate_rows=0,external_investigation='7bounded documents;2024/25 A001 verified;TDX histories not retrieved',technical_completion=True,student_approval=False)
 # Manifest excludes itself and both narrative reports to avoid self-reference.
 paths=set(p for p in c.OUT.rglob('*') if p.is_file() and p.name not in ['delivery_manifest.json','unit62a_completion_report.md'])
 paths.update(p for p in c.DATA.rglob('*') if p.is_file())
 paths.update(c.ROOT/name for name in [d.NOTEBOOK,d.PRODUCER,'data/code/unit62a_road_pilot.py','data/code/unit62a_traffic_assessment.py','data/code/unit62a_fetch_public_evidence.py','finding/unit62a_control.py','finding/unit62a_plots.py','finding/unit62a_delivery.py','finding/verify_unit62a.py','finding/finalize_unit62a.py','PROJECT.md'])
 records=[{'path':p.relative_to(c.ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':c.sha(p)} for p in sorted(paths)]
 manifest={'version':'Unit6.2A completed local feasibility, pending human review','files':records,'not_generated':[{'path':'candidate_village_intersection_features.csv','reason':'LevelB, fullcity gate false'},{'path':'intersection_environmental_correlations.csv','reason':'No qualified fullcity candidate;21pair study not applicable'},{'path':'fullcity_intersection_maps_or_EXT_VIF','reason':'Conditional gate unmet'},{'path':'village_traffic_exposure_or_VKT.csv','reason':'T3/T4notmet; no compatible complete-year road exposure'}],'exclusions':['delivery_manifest.json','report/taipei-road-network-traffic-exposure-feasibility-completion.md','unit62a_completion_report.md'],'source_inputs_preserved':True,'technical_completion':True,'student_approval':False,'STOP':True}
 c.save('delivery_manifest.json',manifest)
 for x in records:assert c.sha(c.ROOT/x['path'])==x['sha256']
 digest=c.sha(c.OUT/'delivery_manifest.json')
 footer=f"\n\n正式manifest SHA-256：`{digest}`；{len(records)}份逐檔bytes/SHA紀錄。Checkpoint=`14 / Final Student Handoff`，completed_pending_student_review，下一步STOP。\n"
 for p in [reportpath,c.OUT/'unit62a_completion_report.md']:
  with p.open('a',encoding='utf8') as f:f.write(footer)
 print('Finalized',len(records),'manifest records; SHA',digest,'; STOP')
if __name__=='__main__':main()
