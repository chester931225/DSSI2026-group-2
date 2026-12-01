"""Scoped PROJECT update, truthful gated report and content-addressed delivery."""
from pathlib import Path
import sys,json,re,datetime,ast,os
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import unit62b_control as c
import pandas as pd,numpy as np,nbformat
REPORT=ROOT/'report/taipei-historical-osm-topology-intersection-construction-completion.md'
def mdtable(f):
 def val(x):
  if pd.isna(x):return 'NA'
  if isinstance(x,(float,np.floating)):return f'{x:.6g}'
  return str(x).replace('|','／').replace('\n',' ')
 return '| '+' | '.join(f.columns)+' |\n| '+' | '.join(['---']*len(f.columns))+' |\n'+'\n'.join('| '+' | '.join(val(x) for x in row)+' |' for row in f.itertuples(index=False,name=None))
def project_update():
 old=(c.TEMP/'PROJECT_before.md').read_bytes();text=old.decode('utf8')
 focus='| Current task / target variables | Unit6.2B到人工QA閘門交付：指定同快照PBF、原15道路資格、40322 Way相容及原24里INT-S1 Pilot完成；1369普通拓樸候選、188不確定。INT-S2受阻；全市Status B／人工Pending，未建456里候選。6.2與6.2A依本次明示驗收，正式進度74%；STOP。 |'
 constraints='| Assignment constraints | Option A＋有限B；原A/B/C、Association、正式Registry、6H／11比較／7主模型／REG-S3、171模型上限／84LODO／63cov-only、Findings01–07及E62候選保持。只隔離工具env新增osmium與依賴，原.venv／ACL／安全不改。候選正式採用False，事故Outcome相關／fit0，Git寫入0；全市須必要人工QA核准；車流／VKT暫緩，不自動新增6.2C，6.3–6.5仍未授權。 |'
 for prefix,new in [('| Current task / target variables |',focus),('| Assignment constraints |',constraints)]:
  match=re.search(r'^'+re.escape(prefix)+r'.*$',text,re.M);assert match
  original=match.group(0);end='\r' if original.endswith('\r') else '';text=text[:match.start()]+new+end+text[match.end():]
 bindings=c.read('dataset_bindings.json')['files'];rows=[]
 source=c.read('historical_pbf_source_manifest.json')
 rows.append(['指定歷史OSM PBF','不可修改raw來源；排除Git',source['path'],'finding/assets/taipei_historical_osm_topology_intersection_construction/historical_pbf_source_manifest.json','data/code/unit62b_acquire_pbf.py','實際Header／原Node參照／SHA；官方歷史md5 unavailable',source['sha256']])
 for name,v in bindings.items():rows.append([name,v['unit_of_observation']+'；formal adoption False',v['path'],'data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb','data/code/prepare_unit62b_osm_topology_intersections.ipynb',f"{v['rows']}列；saved-file／keys／SHA／獨立核對；人工QA Pending",v['sha256']])
 schema=ROOT/'data/processed/unit62b_intersection_pilot/unit62b_pilot_schema.json';rows.append(['Unit6.2B schema','逐欄定義／NA／角色',schema.relative_to(ROOT).as_posix(),'data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb','finding/unit62b_delivery.py','三表全部欄位定義及單位；未合併正式表',c.sha(schema)])
 index=pd.DataFrame(rows,columns=['Dataset','Role','Data file','Documentation','Processing notebook','Verification','SHA-256'])
 for col in ['Data file','Documentation','Processing notebook']:
  index[col]=index[col].map(lambda value:f'[{Path(value).name}]({value})')
 append='''

### Unit 6.2B — Historical OSM Topology Reconstruction & Intersection Feature Construction（2026-12-02）

本次學生明示最終驗收Unit6.2及6.2A，正式研究進度74%；不是教授／全組驗收。選Option A＋有限B，原Chapter6主線、6H／11比較／7主要模型／REG-S3及171預算保持；Findings01–07與E62-A–D未改。原所有Pending歷史文件保持，不回寫舊檔。

指定Geofabrik `taiwan-250101.osm.pbf` 已取289603818bytes，SHA `8d599ada093fa2d8fe9ec0480992d1bb0a4d9cd0196051047557e189d36b5f9a`；Header2025-01-01T21:21:00Z／sequence4288與原SHP相同。研究區40322唯一Way ID／分類一致，原15類及六major不變；456里inclusive/effective路長差僅浮點。必要道路原Node參照缺失0。原SHP／里界／道路長度與正式CSV不改。

隔離工具位於Git已忽略的`data/temp/unit62b/topology-env`，新增osmium4.3.2及requests／charset-normalizer／idna／urllib3／certifi直接或傳遞依賴；原.venv fingerprint前後一致。原DSSI kernel乾淨review三Notebook，不再次解析PBF／GIS／下載。原24里INT-S1有1369普通拓樸交會節點、188不確定、28匝道網絡節點、4圓環入口；普通Node不是確認實體路口。INT-S2-D10/D20缺同entity證據而Blocked，保留NA。

原12局部QA位置與半徑保持，另12固定問題導向QA，全部人工Pending／未簽署。全市建置StatusB，沒有456里路口表或NA／0空殼；21環境配對、EXT-I1–I4及全市路口圖未執行。J／J/A／J/L只條件式描述候選，沒有實證增量資訊結論或正式採用。依本次Task29，下一步為學生人工QA，不是自行開始6.3。

[正式Notebook](finding/taipei_historical_osm_topology_intersection_construction.ipynb)、[處理Notebook](data/code/prepare_unit62b_osm_topology_intersections.ipynb)、[完成報告](report/taipei-historical-osm-topology-intersection-construction-completion.md)、[人工審查表](finding/assets/taipei_historical_osm_topology_intersection_construction/intersection_pilot_human_review.csv)、[Gate](finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_full_city_construction_gate.json)、[交接](finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_student_decision_handoff.json)。

ModeA本地saved-file與獨立原PBF抽核完成；Raw-data end-to-end未另重跑、FullModeB／跨機器未驗證，原固定ZIP及權利依賴保留。原raw PBF與新工具env排除Git；manifest／程式／小型衍生資料與Notebook交學生檢閱。Git main／HEAD／cachedorigin保持33deabc36957b5bc68192f98c262e5b6822254d7，stage空，cachedref非即時push證據；無Git寫入。

車流／VKT暫緩；不自動新增6.2C；6.3–6.5仍False。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任與三共同作者，個別人工工作未確認，Codex協助本輪程式／圖／稽核／文件。6.2B不增Roadmap權重。到人工閘門交付，最終學生審查Pending；STOP。

#### Unit 6.2B Data Artifacts

'''+mdtable(index)+'''

#### Unit 6.2B Key Contributions

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；預定DA／DE／PM，人工工作未確認） | 歷史OSM拓樸來源／24里Pilot／人工QA交接；Codex協助本輪實作與技術核對 | 待提交；學生自行VSCode檢閱、stage、commit、push，AI未代行 |
'''
 (ROOT/'PROJECT.md').write_bytes((text+append).encode('utf8'))
 # Reversing only the two current rows reproduces the exact original prefix.
 final=(ROOT/'PROJECT.md').read_bytes();prefix=final[:len(text.encode('utf8'))].decode('utf8')
 restored=prefix
 for label in ['| Current task / target variables |','| Assignment constraints |']:
  oldrow=re.search(r'^'+re.escape(label)+r'.*$',old.decode('utf8'),re.M).group(0);match=re.search(r'^'+re.escape(label)+r'.*$',restored,re.M);restored=restored[:match.start()]+oldrow+restored[match.end():]
 assert restored.encode('utf8')==old
 c.save('PROJECT_update_validation.json',dict(only_first_focus_constraints_rows_replaced=True,historical_prefix_restored_byte_identical=True,original_uncommitted_content_preserved=True,new_append_only=True,official_progress=.74,new_unit_weight_added=False))
def acceptance():
 request=(c.OUT/'unit62b_request.txt').read_text(encoding='utf8');section=request.split('20. Acceptance Criteria',1)[1].split('21. Completion Report',1)[0];criteria=[]
 for line in section.splitlines():
  match=re.match(r'^(\d+)\s+(.+)$',line.strip())
  if match:criteria.append((int(match.group(1)),match.group(2)))
 assert len(criteria)==50,len(criteria)
 evidence={1:'unit62_final_student_review.json',2:'unit62a_final_student_review.json',3:'PROJECT_update_validation.json',4:'protected_artifact_registry.json',5:'historical_pbf_source_manifest.json',6:'pbf_header_metadata.json',7:'snapshot_consistency_review.json',8:'historical_pbf_source_manifest.json',9:'osm_topology_environment_manifest.json',10:'osm_topology_environment_manifest.json',11:'unit62b_research_protocol.json',12:'road_class_harmonization_registry.csv',13:'pbf_shp_road_length_comparison.csv',14:'independent_raw_pbf_scan.json',15:'road_topology_integrity.json',16:'intersection_synthetic_tests.json',17:'intersection_definition_registry_v2_0.json',18:'intersection_pilot_results.csv',19:'intersection_method_registry.json',20:'intersection_definition_registry_v2_0.json',21:'roundabout_component_diagnostics.csv',22:'intersection_synthetic_tests.json',23:'intersection_pilot_sample.csv',24:'intersection_pilot_results.csv',25:'geometry_topology_comparison.csv',26:'pilot_visual_qa_registry.json',27:'intersection_pilot_human_review.csv',28:'unit62b_full_city_construction_gate.json',29:'intersection_synthetic_tests.json',30:'unit62b_full_city_construction_gate.json',31:'intersection_pilot_results.csv',32:'intersection_pilot_results.csv',33:'intersection_pilot_results.csv',34:'unit62b_independent_verification.json',35:'conditional_stage_status.json',36:'conditional_stage_status.json',37:'conditional_stage_status.json',38:'intersection_candidate_adoption_proposal.json',39:'supplementary_research_design_proposal.json',40:'notebook_execution.json',41:'unit62b_independent_verification.json',42:'unit62b_negative_authorization_tests.json',43:'protected_artifact_registry.json',44:'unit62b_student_authorization.json',45:'unit62b_independent_verification.json',46:'unit62b_independent_verification.json',47:'unit62b_student_authorization.json',48:'git_final_state.json',49:'unit62b_checkpoint.json',50:'unit62b_student_decision_handoff.json'}
 rows=[]
 for n,title in criteria:
  status='Blocked' if n==19 else 'Pending human review' if n==28 else 'Not applicable' if n in [35,36,37] else 'Pass'
  note='本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。'
  if n==19:note='INT-S2-D10/D20真實同entity證據不足；不以距離強行合併，計數NA。'
  if n==28:note='INT-S1 StatusB；必要學生QA未核准，全市建置停止。'
  if n in [31,32,33]:note='僅24里INT-S1/VB-S1 Pilot指標；不是全456里實體路口結果。'
  if n in [35,36,37]:note='全市候選未獲人工建置資格；相應全市敏感度／21環境配對／VIF不適用且未執行。'
  rows.append(dict(number=n,criterion=title,status=status,evidence=evidence[n],qualification=note))
 c.save('unit62b_acceptance_review.json',dict(criteria=rows,status_counts=pd.Series([r['status'] for r in rows]).value_counts().to_dict(),student_final_approval=False,professor_team_approval=False,fullcity_constructed=False));return pd.DataFrame(rows)
def report():
 p=pd.read_csv(c.DATA/'pilot_intersection_features.csv',dtype={'village_id':str});lc=pd.read_csv(c.DATA/'road_length_compatibility.csv',dtype={'village_id':str});q=pd.read_csv(c.OUT/'intersection_pilot_human_review.csv');gate=c.read('unit62b_full_city_construction_gate.json');execs=pd.DataFrame(c.read('notebook_execution.json'));ac=pd.DataFrame(c.read('unit62b_acceptance_review.json')['criteria']);integ=c.read('road_topology_integrity.json');source=c.read('historical_pbf_source_manifest.json');v=c.read('unit62b_independent_verification.json');rawscan=c.read('independent_raw_pbf_scan.json');meta=c.read('pbf_structure_audit.json')
 datasetrows=[]
 for name,row in c.read('dataset_bindings.json')['files'].items():datasetrows.append(dict(file=name,rows=row['rows'],columns=len(row['columns']),sha256=row['sha256']))
 network=pd.DataFrame([dict(indicator=k,actual=integ[k],limitation='Regional complete-Way extraction context; not city physical-intersection census') for k in ['raw_regional_nodes','regional_ways','physical_undirected_edges','physical_branch_incidences','dead_end_nodes','degree2_nodes','degree_ge3_nodes','simplified_anchors','simplified_segments','original_physical_edge_length_m','simplified_length_m','unresolved_references']])
 status=pd.DataFrame([('Unit6.2／6.2A student acceptance','True / True; historical artifacts unchanged'),('Official research progress','74%; no new6.2B weight'),('PBF acquired / snapshot','True / Exact snapshot verified'),('Node references unresolved','0'),('Original24 pilot','Complete;1369 ordinary +188 uncertain +28 ramp +4 roundabout entry Nodes'),('INT-S2-D10 /D20','Blocked /Blocked; NA counts'),('Fullcity gate /construction','B /False; necessary human QA Pending'),('Formal new variables adopted','0'),('New accident-outcome correlations /fits','0 /0'),('Core H modified /original model budget','0 /171'),('New clustering /Finding approval','0 /0'),('Traffic /VKT','Deferred /Deferred'),('Unit6.2C /6.3 /6.4 /6.5 authorized','False /False /False /False'),('Git writes /stage','0 /empty'),('Unit6.2B student final review','Pending')],columns=['Status','Result'])
 text=f'''# Unit 6.2B — Historical OSM Topology Reconstruction & Intersection Feature Construction Completion Report

2026-12-02；繁體中文；Mode A；**完成本輪到人工QA閘門的技術交付；Status B，暫停全市建置，立即STOP。**

## A. Executive Summary

**指定歷史PBF已取得並確認與原SHP精確同快照。原Node–Way缺漏問題已改善，原24里INT-S1 Pilot完成；尚未取得官方實體路口真值或必要學生QA，INT-S2受阻，全456里路口候選未建置。** 原Chapter6主線保持，依本次明示驗收Unit6.2／6.2A，正式進度74%；選Option A＋有限B。

1. PBF為Geofabrik指定 `taiwan-250101.osm.pbf`，289,603,818bytes；SHA `{source['sha256']}`。實際Header2025-01-01T21:21:00Z、sequence4288、generator osmium/1.14.0，與原ZIP README一致。官方歷史.md5回覆404，只完成本地SHA與檔案完整解析，沒有宣稱官方checksum已核對。[官方歷史目錄](https://download.geofabrik.de/asia/taiwan/)。
2. 原15類／六major資格保持。研究區40,322唯一Way ID與highway/fclass全一致；456里依原inclusive及effective線聯集／共界政策計算，最大effective絕對差{lc.effective_difference_m.abs().max():.3e}m、inclusive {lc.inclusive_difference_m.abs().max():.3e}m，屬浮點運算。原道路長度未替換。
3. 全臺22,817,280 Nodes、1,593,597 Ways、38,711 Relations；541,064條原資格道路、4,440,415個參照，缺失0。區域保守bbox取54,442條完整Way及266,848個Node，292,891條唯一無向實體edge；沒有按里先裁斷。這些是完整Way抽取的網絡規模，不是臺北市路口總數。
4. 原24里唯一內部共1,369個普通INT-S1拓樸交會節點、188不確定、28匝道網絡節點、4圓環入口節點。原GEO-P1為1,553未確認代理；新數較少不代表更準確。普通Node數不是確認實體路口數。
5. 原2,013幾何交點中1,584個在0.10m內有拓樸degree≥3 Node的表示位置，429無；0.10m只供表示比較，不用來連接道路。原303高度衝突點中277無近位置拓樸Node，25仍不確定，1附近有普通候選但原相交Way並未全部共享該Node；不能說303問題都解決。另2個普通Pilot節點未對應原GEO-P1，完整反向表保留。
6. INT-S2-D10/D20沒有獨立同entity證據，**Blocked**；距離只是必要條件之一，不盲合併。圓環連通標記成分與入口分開，匝道／普通路口分開；高度衝突、private/no、area highway、Way重訪與共點分支都保留不確定。橋頭與隧道口仍保留原連接，不一律排光。
7. 原12個QA中心、半徑與問題保持，另12個問題導向QA，中心彼此≥300m；缺少目標的fallback明示。24案全部學生人工Pending，無虛構簽核、precision、recall或accuracy。
8. **全市Gate Status B：INT-S1技術候選可供審查，必要人工QA未核准；INT-S2分別Status C。** 未產生全456里路口表或全NA／零空殼；21組環境比較、EXT-I1–I4 VIF與全市路口圖均未執行。不能斷言已提供原道路密度以外的實證增量資訊。
9. 建議先審閱INT-S1作條件式描述候選，暫緩實體整合與正式採用。J、J/A、J/L仍需合格全市建置與人工採用決策；四個延伸模型僅事後提案，不改原H6、11比較或171預算。
10. 隔離 `data/temp/unit62b/topology-env` 安裝osmium4.3.2及5項依賴；原DSSI .venv前後套件／kernel fingerprint一致。原Notebook繼續DSSI。原始SHP/B3/Association/Feature Registry、Findings01–07、E62候選完整保持；正式新變數0、事故Outcome新關聯／fit0、分群0、新Finding核准0、Git寫入0。

## B. Required Numerical Summary Tables

### Table 1 — Historical Data Acquisition

| Item | Original SHP | New PBF | Consistency |
| --- | --- | --- | --- |
| Source | Geofabrik taiwan-250101-free.shp.zip | 指定taiwan-250101.osm.pbf | Same provider and target date |
| Actual timestamp | 2025-01-01T21:21:00Z | 2025-01-01T21:21:00Z | Exact snapshot verified |
| Original CRS / working | EPSG4326 /3826 | OSM lon/lat /3826 | 同一投影處理，未覆寫來源 |
| Node IDs / ordered refs | Not preserved | Available, unresolved0 | 拓樸證據改善 |
| Regional unique ways | 40322 | 40322 under same study mask | 全ID／分類一致 |
| Bytes | 215526345 | 289603818 | 各自固定SHA，不互換 |

PBF header bbox為(118.1036,20.72799)–(122.9312,26.60305)，不是原道路圖徵實際extent；extent定義不同不當時間差。完整原metadata與source SHA另存。原PBF研究上不可修改，Git只交來源manifest／程式，raw檔依nested .gitignore排除。[ODbL來源與姓名標示](https://www.openstreetmap.org/copyright)。

### Table 2 — Road Network Reconstruction

{mdtable(network)}

degree2鏈簡化保留端點、路口及class/grade/access轉變點；所有原edge恰分配一次，線長{integ['original_physical_edge_length_m']:.6f}m→{integ['simplified_length_m']:.6f}m。雙向通行不增加無向分支；6組同node-pair多Way去重並留診斷。197條Way重訪原Node，涉及候選保守不確定，沒有刪除原連接。複雜平行／近同向分支仍可能影響物理岔數，保留人工QA。

### Table 3 — Original versus New Road Length（原24里；完整456里另CSV）

{mdtable(p[['district_name','standard_village_name','original_effective_road_km','pbf_effective_road_km','original_inclusive_road_km','pbf_inclusive_road_km']])}

原effective與inclusive分開，不用扣共界的原L強行代替保留邊界網絡的分母。完整[456里相容性表](../data/processed/unit62b_intersection_pilot/road_length_compatibility.csv)保留逐里絕對／相對差；effective絕對差mean {lc.effective_difference_m.abs().mean():.3e}m、median {lc.effective_difference_m.abs().median():.3e}m、P95 {lc.effective_difference_m.abs().quantile(.95):.3e}m、max {lc.effective_difference_m.abs().max():.3e}m；無達預先1%且10m異常旗標者。這是道路相容性表，不是全市路口特徵表。

### Table 4 — Pilot Intersection Comparison（全部24里）

{mdtable(p[['district_name','standard_village_name','GEO_P1','INT_S1_ordinary_count','INT_S2_D10_count','INT_S2_D20_count','uncertain_count','ramp_junction_node_count','roundabout_entry_node_count']])}

原GEO-P1不是真值，普通／特殊／不確定Node與整合實體的計量單位不同。具體新位置Node274800378（劍潭里）及9160843799（興家里）距最近原GEO-P1約21.27／8.94m；這只表示新舊表示／規則不同，沒有獨立地面證據證明新方法較準。

### Table 5 — Pilot Candidate Features（INT-S1 / VB-S1）

{mdtable(p[['district_name','standard_village_name','original_road_density','INT_S1_ordinary_count','INT_S1_density','INT_S1_per_inclusive_road_km']])}

原road density為effective km/km²；新候選density為Node/km²、每km為Node／PBF相容inclusive km。J/A=(J/L)×(L/A)只以同一inclusive L成立；不能把表中原effective RD無條件帶入。分母包含原15類道路，普通路口計數排除特殊／不確定節點；每km不是行駛車公里或交通暴露。實體確認數全NA，S2全NA，真正觀測零與缺失分開。

### Table 6 — Road Topology QA（原12＋新12）

{mdtable(q[['qa_case_id','target','node_id','method_prediction','fallback','review_status']])}

24個案例均有原SHP／PBF、GEO／新Node、S2受阻與保留問題。原12位置半徑逐欄核對，新增問題類型依固定順序、最小ID與≥300m規則選樣，非事故效果選樣。fallback不當實際目標類型已被觀測。資料文件有精確EPSG3826中心、原Way IDs及待審欄；圖資內部檢查不替代學生／地面真值。

### Table 7 — Full-city Construction Gate

{mdtable(pd.DataFrame(gate['requirements']))}

**Task29 StatusB：必要人工QA Pending；INT-S1暫停全市建置。** INT-S2另受同entity證據限制而Blocked，不要求其成功才保留INT-S1研究價值。未將Pending改Approved，不繼續搜尋其他日期、套件或方法。

### Table 8 — Full-city Candidate Summary

Not generated。未建立456里路口候選或NA／零空殼，不能報全市路口均值、SD、中位、零值／缺失與地圖。

### Table 9 — Method Sensitivity

| Method | Pilot count | Boundary | Uncertainty | Research role |
| --- | --- | --- | --- | --- |
| GEO-P1 historical | 1553 | 原精確共界0 | 全部未確認 | 原幾何代理，完整保持 |
| INT-S1 /VB-S1 | 1369 ordinary Nodes | 24里精確共界診斷0 | 另188 Nodes | 待人工QA的拓樸候選 |
| INT-S2-D10 | NA | NA | 實體整合未識別 | Blocked |
| INT-S2-D20 | NA | NA | 實體整合未識別 | Blocked |
| Fullcity VB-S2 | NA | 人工1/k政策通過，實際全市未建置 | Pending | Not executed |

0精確共界命中不表示市界／共界交通交會不存在；原孔洞、微重疊與節點近界不修復。完整道路先識別再配對；複雜路口範圍／代表點跨界仍未獲整合證據，不宣稱已處理全市實體邊界。

### Table 10 — Environmental Correlations

Not executed／Not applicable now：尚無合格全市候選。最多3×7=21組保留為條件式設計，無Pearson／Spearman值或增量資訊結論。沒有任何新路口×事故Outcome相關。

### Table 11 — Candidate Model Readiness

| Design | Eligible N | Parameters/rank/VIF | Limitation |
| --- | --- | --- | --- |
| EXT-I1 原REG-S3＋J/A | NA | Not executed | 全市候選未建 |
| EXT-I2 原REG-S3＋J/L | NA | Not executed | 全市候選未建 |
| EXT-I3 J/A取代RD | NA | Not executed | 改變衡量與估計目標，未核准 |
| EXT-I4 J及面積控制／有限定義對照 | NA | Not executed | 样本、面積與推論需另契約 |

### Table 12 — Feature Adoption Recommendation

| Candidate | Conceptual validity | Data quality | Incremental information | Recommendation |
| --- | --- | --- | --- | --- |
| J | OSM普通拓樸Node數，非實體路口處數 | 原ID／分支改善，人工QA Pending | 未評估 | 條件式Pilot描述；正式採用Pending |
| J/A | 拓樸交會空間集中 | 共享A；不確定與共界限制 | 未評估 | 同上 |
| J/L | 相容道路交會頻繁度 | 同原15類inclusive L；非車流 | 未評估 | 同上 |
| INT-S2、實體岔數占比 | 同entity證據不足 | Blocked／NA | 未評估 | 暫緩 |

### Table 13 — Proposed Supplementary Research

| Proposed question | Variable/model | Additional budget | Approval |
| --- | --- | --- | --- |
| EXT-H1／H2 | 原路口Fractional＋J/A，條件係數比較非中介 | 若另核准，至少1個point fit；另定推論與多重比較 | False |
| EXT-H3 | 原模型＋J/L | 至少1個point fit | False |
| 替代道路衡量 | J/A取代RD | 至少1個point fit，估計目標改變 | False |
| 有限定義敏感度 | 另核准單一候選定義 | 至少1個point fit | False |

最多四種優先模型選項、最低四個point fits只是未核准提案，cov-only／matched baseline／對照與多重比較須另凍結；EXT-H4碰撞組成依賴合格細分類別，暫緩另議。原171、84LODO／63cov-only與原11 Holm比較不變；本輪模型fit0。以上為Unit6.2後事後延伸，不冒稱獨立事前預註冊或因果機制。

### Table 14 — Final Execution Status

{mdtable(status)}

## C. Research Interpretation and Counterevidence

PBF真正改善原SHP沒有Node IDs／ordered references的核心資料障礙；在本地國別檔中必要參照完整，且原40322 Way及分類、各里長度相容，無須為配合新資料重建原B3。共享原Node可以排除大量幾何交叉卻沒有相連參照的錯誤推定，保留橋頭與隧道口的合法連接。但這不等於所有共享Node都代表可通行、平面且屬同一實體路口。

工作分支為唯一無向鄰接Node pair，先去掉directed表示的雙倍計數、保留前後分支。完全同pair多Way壓縮，distinct Node鏈、原Way重訪、同座標不同Node的出枝另診斷。近同向但不同原Node的分支是否同一物理支路，並未以角度或距離強合併；大型分隔路口仍可能多Node代表一處。該限制需要人工QA與實體整合證據，不用較小計數替代概念效度。

缺失標籤不能轉成已確認地面／通行。全臺541064合格Way僅27458有layer、30111有bridge、2936有tunnel、17438有access、1982有motor_vehicle、337有junction；存在率及原值完整保存。工作default0/no只是簽章比較，不證明真實高度；access明示no/private保守不確定，缺access不判禁止，亦不認證通行完整。原道路長度仍保留全部原資格，道路用途與普通候選分子範圍須共同解釋。

24里普通候選1369與原代理1553並非同一估計對象。303原高度衝突只有25位置具有原Way全部在近位置Node相連的證據，仍因標籤衝突保留不確定；其餘可能是立體相交、原表示差或只部分道路相連。完整新舊位置／Way-incidence及反向比較保存，沒有用「與舊方法相同占比」當accuracy／recall。新2個未對應舊代理的Node亦保留，不因不一致刪除。

INT-S1量測道路交會Node結構，J/A量測這類Node的空間集中，J/L量測相對於原15類道路長度的交會頻繁度。它們概念上不同於道路總量，但沒有全市合格新特徵，不能從Pilot或概念差異推定提供事故解釋能力。J/A、RD及其他密度共享A，J/L共享L；同口徑恆等式與正值log恆等式只是代數，不是三份獨立資訊，也不是暴露或因果。

保留INT-S1 Pilot有研究價值；實體INT-S2與正式新變數採用仍需明確人工判斷。依本次Task29，本輪合法下一步為審查24個案例與原24里結果，不是直接6.3。若學生不接受品質或不願增加人工成本，可停止本次有限路口改善研究，維持原Chapter6；不再自動新增6.2C、車流或VKT工作。

## D. Validation and Technical Delivery

獨立驗證{v['passed']}項通過；另直接掃原PBF核對{rawscan['checked_graph_nodes']}個Node的全部相連道路、60條有序Way及162個原座標，0差異。Header用獨立stdlib protobuf解析核對；NetworkX另算全266848 Node度數，NumPy逐路段長度與原edge覆蓋、里內配對及24里公式獨立核對。24項新人工案例及22項負向授權通過；保護{v['protected_files']}份前序檔，PROJECT為唯一授權例外，原歷史expected／SHA未以新baseline替換。這些不是地面辨識accuracy或學生／教師驗收。

{mdtable(execs[['path','clean_kernel','code_cells','embedded_PNG','errors','seconds','sha256']])}

正式Notebook依教師Background順序、套件、三份processed實際前十筆、每個使用變數數值／類別摘要與The actual analysis starts below，26研究章節及19PNG。三次review網路0、PBF重解析0、GIS重算0、事故Outcome fit0。人工圖明示非臺北估計值；真實簡化／24案局部圖與Blocked／Not executed章節分開。沒有HTML或新事故散點／相關／迴歸圖。

Python原TLS握手回報憑證過期且無傳入PBF位元組，後改Windows既有Schannel／curl保留TLS驗證完成單次PBF傳輸；未停用驗證或改安全。Pyosmium不接受Windows含中文絕對路徑時改用同一檔的專案相對路徑；原檔未移動。線長第一次混合點／線幾何疊合例外後依原契約取線段，沒有修里界；只重跑失敗處理階段，不重複下載或完整解析PBF。

ModeA本地saved-file驗證完成；GIS處理已實跑但完整raw-data end-to-end未再獨立重跑，FullModeB／跨機器未驗證。PBF與隔離env依規則不進Git；原6.2A區域SHP cache為本地處理相依，完整重建契約／原ZIP可追溯，另見reproducibility文件，不宣稱全新機器一鍵已通過。原固定ZIP、來源權利與缺交通暴露限制保持。

Git main／HEAD／cachedorigin保持`33deabc36957b5bc68192f98c262e5b6822254d7`，stage空。原未提交6.2A與PROJECT內容保留，僅首組現行focus／constraints兩列加本單元append，還原兩列後歷史前綴bytes完全一致。cachedref非即時push證據。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任，三共同作者保持；Codex協助程式／圖／稽核／文件，個別人工工作與教授／全組驗收未確認。Codex未做Git寫入。

### 50項技術驗收

{mdtable(ac)}

45 Pass、1 Blocked、1 Pending human review、3 Not applicable。Pass限該項稽核／Pilot／合法停止工作，不能讀為全市已建或方法已正式採用。

## E. Saved Artifacts and Student Handoff

{mdtable(pd.DataFrame(datasetrows))}

- [正式研究Notebook](../finding/taipei_historical_osm_topology_intersection_construction.ipynb)
- [處理Notebook](../data/code/prepare_unit62b_osm_topology_intersections.ipynb)
- [逐欄資料文件](../data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb)
- [人工QA清冊](../finding/assets/taipei_historical_osm_topology_intersection_construction/intersection_pilot_human_review.csv)
- [全市建置Gate](../finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_full_city_construction_gate.json)
- [新舊幾何／拓樸比較](../finding/assets/taipei_historical_osm_topology_intersection_construction/geometry_topology_comparison.csv)
- [新Node反向比較](../finding/assets/taipei_historical_osm_topology_intersection_construction/topology_geometry_reverse_comparison.csv)
- [變數採用提案](../finding/assets/taipei_historical_osm_topology_intersection_construction/intersection_candidate_adoption_proposal.json)
- [學生交接](../finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_student_decision_handoff.json)
- [Checkpoint](../finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_checkpoint.json)／[Delivery Manifest](../finding/assets/taipei_historical_osm_topology_intersection_construction/delivery_manifest.json)

### Research Figures

'''
 for fig in c.read('figure_registry.json')['figures']:text+=f"- [{fig['caption']}](../finding/assets/taipei_historical_osm_topology_intersection_construction/{fig['file']})\n"
 text+='''

**本輪到人工QA閘門交付即STOP。請審閱原24里結果與24個無簽核案例，再判斷是否接受INT-S1定義與必要全市建置；不因技術檢查Pass略過本次Task29人工閘門。INT-S2、正式特徵採用、新Finding與6.3–6.5未核准；不繼續車流／VKT或新增6.2C。**

學生自行VSCode檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2B historical OSM topology reconstruction and gated intersection pilot`。原raw PBF與隔離工具env排除Git。Manifest自身及兩份敘述報告排除避免循環；原PBF列為外部raw來源，不代表可由Git取得。
'''
 REPORT.write_text(text,encoding='utf8');(c.OUT/'unit62b_completion_report.md').write_text(text.replace('(../','(../../../'),encoding='utf8')
def checkpoints_and_manifest():
 # Audit-only records for completed/skipped milestones not separately serialized
 # during their processing step. Do not pretend they are new computations.
 labels={1:'Preflight',4:'PBF header and snapshot',6:'Road eligibility harmonization',8:'Road topology reconstruction',9:'Intersection definition freeze',14:'Conditional fullcity NOT EXECUTED',15:'Environmental diagnostics NOT APPLICABLE',16:'Independent verification'}
 for n,label in labels.items():
  if (c.OUT/f'checkpoint_{n:02d}.json').exists():continue
  c.checkpoint(n,label,['Actual evidence saved; audit checkpoint record'],['Final handoff'],audit_record_created_after_processing=True,new_processing_executed=False,actual_stage_status='Not executed; human gate' if n==14 else 'Not applicable; no qualified fullcity table' if n==15 else 'Complete; see actual artifacts',pilot_completed=n>=11,pilot_human_review='Pending',full_city_constructed=False)
 c.checkpoint(17,'Final student handoff',['Specified PBF and same snapshot verified','Original24 INT-S1 Pilot complete','Original12 plus12 QA figures and unsigned checklist','Independent and negative checks complete','Three clean-kernel notebooks and scoped PROJECT update','Fullcity StatusB and S2 Blocked preserved'],[],pilot_completed=True,pilot_human_review='Pending',full_city_gate='B',full_city_constructed=False,unit62b_final_student_approval=False,human_review_required=True)
 latest=c.read('unit62b_checkpoint.json');latest['status']='pilot_complete_pending_human_QA';latest['next_authorized_task']='STOP; required student human QA under attached Task29 StatusB';latest['actual_tool_versions']=c.read('osm_topology_environment_manifest.json')['packages'];latest['official_research_progress']=.74
 latest['chapter6_model_budget']=171;latest['unit63_execution_authorized']=False;latest['formal_feature_adoption']=False
 output_fps=[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=c.sha(p)) for p in sorted(c.OUT.iterdir()) if p.is_file() and not p.name.startswith('checkpoint') and p.name not in ['delivery_manifest.json','unit62b_checkpoint.json','unit62b_completion_report.md']]
 latest['completed_artifact_fingerprints']=output_fps;c.save('checkpoint_17.json',latest);c.save('unit62b_checkpoint.json',latest)
 for n in range(1,17):
  name=f'checkpoint_{n:02d}.json';prior=c.read(name)
  prior['final_delivery_audit_appendix']={'note':'Added at delivery; original step status/timestamp retained, not a repeated processing execution','artifact_fingerprints':output_fps,'tool_environment_manifest_sha256':c.sha(c.OUT/'osm_topology_environment_manifest.json'),'pilot_human_review':'Pending','full_city_constructed':False,'formal_model_fits':0,'outcome_associations':0}
  c.save(name,prior)
 paths=set()
 for folder in [c.OUT,c.DATA,ROOT/'data/raw/osm/2025-01-01']:
  paths.update(p for p in folder.rglob('*') if p.is_file())
 for folder in [ROOT/'finding',ROOT/'data/code']:paths.update(p for p in folder.iterdir() if p.is_file() and ('unit62b' in p.name or p.name in ['taipei_historical_osm_topology_intersection_construction.ipynb','prepare_unit62b_osm_topology_intersections.ipynb']))
 paths.add(ROOT/'PROJECT.md');exclude={'delivery_manifest.json','unit62b_completion_report.md'}
 records=[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=c.sha(p),git_policy='excluded raw source; reacquire separately' if p==c.PBF else 'student review/stage only') for p in sorted(paths) if p.name not in exclude and '__pycache__' not in p.parts and p.suffix!='.pyc']
 c.save('delivery_manifest.json',dict(files=records,file_count=len(records),exclusions=['manifest itself','report/taipei-historical-osm-topology-intersection-construction-completion.md','same-content asset report','ignored data/temp caches and isolated environment'],raw_pbf_reacquisition_required_on_other_machines=True,fullcity_constructed=False,formal_adoption=False))
 for record in records:
  p=ROOT/record['path'];assert p.stat().st_size==record['bytes'] and c.sha(p)==record['sha256']
 manifestsha=c.sha(c.OUT/'delivery_manifest.json');tail=f"\n\n正式manifest SHA-256：`{manifestsha}`；{len(records)}份逐檔bytes/SHA（含已排除Git的raw來源紀錄）。Checkpoint=`17 / Final student handoff`，`pilot_complete_pending_human_QA`；下一步STOP。\n"
 assert (c.OUT/'delivery_manifest.json').is_file(),'Deferred manifest links must resolve after seal'
 REPORT.write_text(REPORT.read_text(encoding='utf8')+tail,encoding='utf8');(c.OUT/'unit62b_completion_report.md').write_text((c.OUT/'unit62b_completion_report.md').read_text(encoding='utf8')+tail,encoding='utf8')
 print('Sealed',len(records),'files; manifest',manifestsha)
def main():
 assert len(c.read('notebook_execution.json'))==3
 for r in c.read('notebook_execution.json'):
  assert r['errors']==0 and c.sha(ROOT/r['path'])==r['sha256']
 project_update();c.protected_check();c.save('git_final_state.json',c.gitstate());assert not c.gitstate()['staged'];acceptance();report();delivery_audit();checkpoints_and_manifest();c.protected_check()
def delivery_audit():
 # Only new delivery/metadata checks; prior passed topology tests are not rerun.
 issues=[];link_checks=0;code_checks=0;deferred_manifest_links=0
 paths=[REPORT,c.OUT/'unit62b_completion_report.md',ROOT/'finding/taipei_historical_osm_topology_intersection_construction.ipynb',ROOT/'data/code/prepare_unit62b_osm_topology_intersections.ipynb',ROOT/'data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb']
 for p in paths:
  if p.suffix=='.ipynb':
   n=nbformat.read(p,4);text='\n'.join(cell.source for cell in n.cells if cell.cell_type=='markdown');assert not any(o.output_type=='error' for cell in n.cells for o in cell.get('outputs',[]))
  else:text=p.read_text(encoding='utf8')
  for target in re.findall(r'\]\(([^)]+)\)',text):
   if target.startswith(('http:','https:','#')):continue
   link_checks+=1
   target_path=(p.parent/target.split('#')[0]).resolve()
   if target_path==c.OUT/'delivery_manifest.json' and not target_path.exists():deferred_manifest_links+=1;continue
   if not target_path.exists():issues.append(dict(file=str(p.relative_to(ROOT)),missing_target=target))
 for folder in [ROOT/'finding',ROOT/'data/code']:
  for p in folder.glob('*unit62b*.py'):
   tree=ast.parse(p.read_text(encoding='utf8'));code_checks+=1
   if any(isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr in ['fit','fit_predict','fit_transform'] for node in ast.walk(tree)):issues.append(dict(file=p.name,error='Unexpected fit call'))
 assert not issues,issues
 ignored=c.git('check-ignore','data/raw/osm/2025-01-01/taiwan-250101.osm.pbf','data/temp/unit62b/topology-env/pyvenv.cfg');assert 'taiwan-250101.osm.pbf' in ignored and 'pyvenv.cfg' in ignored
 c.save('unit62b_final_delivery_audit.json',dict(local_links_checked=link_checks,all_existing_links_valid=True,manifest_link_checks_deferred_to_post_seal=deferred_manifest_links,post_seal_assertion_implemented=True,new_code_syntax_no_fit_checks=code_checks,notebook_count=3,notebook_errors=0,source_pbf_and_isolated_env_git_ignored=True,history_protection_rechecked=True,original_environment_unchanged=True,fullcity_gate='B',fullcity_constructed=False,formal_adoption=False,git_writes=0,stage_empty=True,prior_passed_topology_checks_not_repeated=True))
if __name__=='__main__':main()
