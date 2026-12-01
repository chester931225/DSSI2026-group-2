"""Unit6.2A formal notebooks and review report, saved-evidence only."""
from pathlib import Path
import json,sys,hashlib,textwrap,ast,re,os
import pandas as pd
import numpy as np
import nbformat as nbf
import unit62a_control as c

NOTEBOOK='finding/taipei_road_network_traffic_exposure_feasibility.ipynb'
PRODUCER='data/code/prepare_unit62a_road_candidate_pilot.ipynb'
DOC='data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb'
REPORT='report/taipei-road-network-traffic-exposure-feasibility-completion.md'
DATA_FILES=['pilot_environment.csv','pilot_village_results.csv','pilot_geometry_crossings.csv','current_vd_equipment_locations.csv']
def frame(name,processed=False):
 p=(c.DATA if processed else c.OUT)/name
 return pd.read_csv(p,dtype={k:str for k in ['village_id','unique_village_id']},keep_default_na=False,na_values=['__MISSING__'])
def table(df):
 # Avoid optional tabulate dependency.
 def val(v):
  if pd.isna(v):return 'NA'
  return (f'{v:.6g}' if isinstance(v,float) else str(v)).replace('|','／').replace('\n',' ')
 rows=[[val(v) for v in row] for row in df.itertuples(index=False,name=None)]
 return '| '+' | '.join(map(str,df.columns))+' |\n| '+' | '.join(['---']*len(df.columns))+' |\n'+'\n'.join('| '+' | '.join(row)+' |' for row in rows)
def write_reports(text):
 formal=c.ROOT/REPORT;formal.parent.mkdir(exist_ok=True,parents=True);formal.write_text(text,encoding='utf8')
 asset=c.OUT/'unit62a_completion_report.md'
 def rebase(match):
  link=match.group(1)
  if '://' in link or link.startswith('#'):return match.group(0)
  target=(formal.parent/link).resolve()
  return ']('+os.path.relpath(target,asset.parent).replace('\\','/')+')'
 asset.write_text(re.sub(r'\]\(([^)]+)\)',rebase,text),encoding='utf8')
def summaries(df):
 numeric=[];cats=[]
 for col in df:
  s=df[col]
  if pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s):
   v=s.dropna();numeric.append({'variable':col,'valid_N':len(v),'missing_N':int(s.isna().sum()),'zero_N':int(v.eq(0).sum()),'mean':v.mean(),'SD_ddof1':v.std(ddof=1),'min':v.min(),'P5':v.quantile(.05),'P25':v.quantile(.25),'median':v.median(),'P75':v.quantile(.75),'P95':v.quantile(.95),'max':v.max()})
  else:
   n=int(s.notna().sum())
   for k,v in s.value_counts().head(10).items():cats.append({'variable':col,'valid_N':n,'missing_N':int(s.isna().sum()),'category':str(k),'count':int(v),'percent_of_all_nonmissing':100*v/n if n else None})
 return pd.DataFrame(numeric),pd.DataFrame(cats)
def schema():
 definitions={
 'village_id':'Fixed CPTVID10digit string; original IDs unchanged','district_name':'Original standard district name','standard_village_name':'Original processed village name',
 'village_area_km2':'Original geometry.area/1e6; fixed polygon, no repair','osm_road_length_km':'Original selected planar union length excluding shared-boundary lines, km','osm_inclusive_road_length_m':'Original selected planar union inclusive length, m; compatible proxy diagnostic denominator','osm_road_density':'Original effective selected road km / fixed km2','osm_major_road_ratio':'Original six-class major selected union length / total selected length',
 'selection_role':'Each district environmental RD min or max, fixed before proxy results','selection_fallback':'Predefined deterministic tie fallback; none used','method_id':'GEO-P1 only, uncertain geometry crossing proxy',
 'confirmed_intersection_count':'All NA: shared original OSM nodes and physical junction entities unavailable','geometry_proxy_unique_count':'Number of unconfirmed GEO-P1 points with unique interior match to this pilot village; not physical intersections','geometry_proxy_density':'Unconfirmed unique geometry count / fixed area km2','geometry_proxy_per_inclusive_road_km':'Unconfirmed unique count / original inclusive selected union road km; planar grade caveat','geometry_proxy_per_original_road_km':'Diagnostic only: proxy count / original effective road km; boundary road denominator differs','boundary_proxy_count':'GEO-P1 boundary-only points covered by this village; not a mutually exclusive city sum','boundary_fractional_weight':'Supplement: sum1/k over k actual covering polygons of each boundary-only proxy','geometry_proxy_weighted_count':'Unique interior proxy count + supplemental boundary fractions','grade_conflict_point_count':'Covered source crossing points where any layer/bridge/tunnel pair signature differs; conservative exclusion may omit bridge transitions','all_proxy_unconfirmed_count':'Every unique interior proxy remains unconfirmed, equals geometry_proxy_unique_count','valid_for_formal_intersection_features':'False for all pilot rows; no LevelA','source_snapshot':'2025-01-01T21:21:00Z Geofabrik README date','road_denominator_note':'Definition limitation text',
 'point_id':'Deterministic GP integer-order key; only a computational point, not OSM node ID','x_m':'Unchanged computed intersection x, EPSG3826 metres','y_m':'Unchanged computed intersection y, EPSG3826 metres','max_signature_geometric_branches':'Maximum distinct outgoing geometric rays within identical(layer,bridge,tunnel) signature; no original-node claim','all_geometric_branches':'All signatures outgoing rays count, diagnostic only','proxy_candidate':'True only>=3 geometric rays with compatible pair and no conflicting height pair; still uncertain','grade_conflict_excluded':'Some source-line pair has distinct height signature; not counted as confirmed intersection','topology_confirmed':'False; original node connectivity not verified','quality':'Explicit unconfirmed geometry / excluded quality status','accepted_pairs':'Same height-signature geometry pair count, not confirmation','excluded_pairs':'Conflicting signature pair count','endpoint_pair_N':'Pairs with at least one exact exported line endpoint at crossing; not shared OSM node identity','source_rows':'Pipe-separated original nationalSHP row references (FID+1)','osm_way_ids':'Pipe-separated retained osm_id way labels, not original node IDs','source_line_indices':'Indices in reproducible temporary regional source selection, use source_rows for stable archive lookup','fclasses':'Original selected road class labels at point','layers':'Original height layer values at point','bridge_present':'At least one intersecting source line bridge=T','tunnel_present':'At least one intersecting source line tunnel=T','assignment':'unique_interior / boundary / overlap_nonunique / unmatched under original polygons','unique_village_id':'Only when within and covers each yield same sole village; elseNA','covered_village_ids':'All actual original polygons covering point; no nearest matching','pilot_covered_village_ids':'Subset of covering polygons in frozen24pilot','city_boundary':'Point distance<=1e-7m to original city union boundary, numerical diagnostic only','boundary_weight':'1/k for boundary-only k covering polygons, otherwiseNA','point_wkt':'EPSG3826 computational point WKT',
 'device_id':'Static XML VDID, unique in this response','longitude':'XML WGS84 longitude, degrees','latitude':'XML WGS84 latitude, degrees','road_name':'Static XML road label','road_id':'Static XML RoadID; not OSM way ID','detection_link_ids':'Static DetectionLink LinkID labels; no historic OSM correspondence','bearings':'Static link Bearings','directions':'Static link RoadDirection codes','link_N':'Number of static detection-link records, not length coverage','start_text':'Static road-section start text, empty retained','end_text':'Static road-section end text, empty retained','source_UpdateTime':'Actual2026-11-11 static XML header; not2024/2025','historical_2024_2025_eligible':'False; current equipment is not historical eligible volume'}
 entries=[]
 for name in DATA_FILES:
  d=frame(name,True);num,cat=summaries(d)
  num.to_csv(c.OUT/(name[:-4]+'_numeric_summary.csv'),index=False,encoding='utf-8-sig',na_rep='__MISSING__')
  cat.to_csv(c.OUT/(name[:-4]+'_categorical_summary.csv'),index=False,encoding='utf-8-sig',na_rep='__MISSING__')
  entries.append({'path':(c.DATA/name).relative_to(c.ROOT).as_posix(),'sha256':c.sha(c.DATA/name),'rows':len(d),'columns':len(d.columns),'key':'point_id' if name.startswith('pilot_geometry') else 'device_id' if name.startswith('current_vd') else 'village_id','fields':[{'name':col,'dtype_read':str(d[col].dtype),'definition':definitions[col]} for col in d]})
 c.save('isolated_data_bindings.json',{'files':entries,'producer':PRODUCER,'documentation':DOC,'role':'Isolated feasibility pilot and current equipment QA only; not formal DatasetB / Association inputs','csv':'UTF8 BOM, LF; __MISSING__ isNA; empty text retained by source semantics; current doc reads keep_default_na=False except sentinel','rights':'OSM-derived geometry/attributes underODbL1.0; OpenStreetMap contributors andGeofabrik attribution. Official currentVD source open license1.0. Report PDFs reused for finite verification; no blanket report redistribution rights inferred.'})
 # Machine-readable schema alongside actual saved outputs.
 (c.DATA/'candidate_data_schema.json').write_text(json.dumps(c.read('isolated_data_bindings.json'),ensure_ascii=False,indent=2),encoding='utf8')
 return entries
def newnb():
 nb=nbf.v4.new_notebook();nb.metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python','version':'3.12.2'}};return nb
def md(nb,s):nb.cells.append(nbf.v4.new_markdown_cell(s))
def code(nb,s):ast.parse(s);nb.cells.append(nbf.v4.new_code_cell(s))
INIT="""from pathlib import Path
import json,hashlib,sys
import pandas as pd
import numpy as np
from IPython.display import display,Image
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'data/processed').exists())
OUT=ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility'
DATA=ROOT/'data/processed/unit62a_road_candidate_pilot'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
read=lambda n:json.loads((OUT/n).read_text(encoding='utf8'))
pd.set_option('display.max_columns',None)
pd.set_option('display.max_colwidth',85)
"""
def dataset_read(nb):
 code(nb,"""bindings=read('isolated_data_bindings.json')
frames={}
for item in bindings['files']:
    p=ROOT/item['path']
    assert p.is_file() and sha(p)==item['sha256'],item['path']
    df=pd.read_csv(p,dtype={'village_id':str,'unique_village_id':str},keep_default_na=False,na_values=['__MISSING__'])
    assert len(df)==item['rows'] and df[item['key']].is_unique
    frames[p.name]=df
    print('表：實際前十筆',item['path'],'N=',len(df))
    display(df.head(10))
pilot=frames['pilot_village_results.csv']
points=frames['pilot_geometry_crossings.csv']
devices=frames['current_vd_equipment_locations.csv']
""")
def dataset_stats(nb):
 code(nb,"""for filename,df in frames.items():
    print('完整變數摘要：',filename,'；SD ddof1，linear quantile；bool與ID為類別')
    numeric=[];categorical=[]
    for col in df:
        value=df[col];valid=value.dropna();n=len(valid);missing=len(df)-n
        if pd.api.types.is_numeric_dtype(value) and not pd.api.types.is_bool_dtype(value):
            numeric.append({'variable':col,'N':n,'missing':missing,'mean':valid.mean(),'SD_ddof1':valid.std(ddof=1),'min':valid.min(),'P25':valid.quantile(.25),'median':valid.median(),'P75':valid.quantile(.75),'max':valid.max()})
        else:
            for category,count in valid.value_counts().head(10).items():
                categorical.append({'variable':col,'N':n,'missing':missing,'category':str(category),'count':count,'percent_all_valid':100*count/n if n else np.nan})
    if numeric:display(pd.DataFrame(numeric))
    if categorical:display(pd.DataFrame(categorical))
""")
def section(nb,title,text,tables=None,images=None):
 md(nb,'## '+title+'\n\n'+text)
 for name in tables or []:
  if name.endswith('.csv'):code(nb,f"print('表：{name}')\ndisplay(pd.read_csv(OUT/'{name}',keep_default_na=False,na_values=['__MISSING__']))")
  else:code(nb,f"display(read('{name}'))")
 for name in images or []:code(nb,f"display(Image(filename=str(OUT/'{name}'))) ")
def notebooks():
 entries=schema();rec=c.read('pilot_processing_receipt.json');nb=newnb()
 md(nb,f'''# Background

- **Author**: 詹明翰、謝子詮、曾翊涵；預定 DA／DE／PM 如本次指令。Codex 協助程式、稽核、圖及文件，個別人工貢獻與教授／全組審查未確認。
- **Created At**: 2026-12-01
- **Research Motivation and Context (why are we interested in the findings?)：** Unit6.2 後新增的道路網絡與交通暴露可行性研究。原 F+／H6-1–6／11比較／REG-S3／171模型上限保持。本 Notebook 使用隔離的 `data/processed/unit62a_road_candidate_pilot/` 四份資料：pilot_environment.csv、pilot_village_results.csv、pilot_geometry_crossings.csv、current_vd_equipment_locations.csv，逐檔 SHA 見下方及[共用資料文件](../{DOC})；[處理Notebook](../{PRODUCER})、原B3及[原資料文件](../data/processed/taipei_dataset_b3_documentation.ipynb)提供測量來源。不讀事故Outcome，不修改原資料。官方調查文件與XML只作可取得性證據。
- **Main Findings and Takeaways：** OSM SHP屬 LevelB，沒有原node連接。24里產生{rec['proxy_candidates']}個未確認幾何代理及{rec['grade_conflict_points']}高度衝突點；原拓樸路口INT-S1/S2及全456里候選停止。2024/2025 A001兩實際歷史表已核對，只有單日局部時段；2026靜態726設備在247里，非歷史暴露。舊VD回應2024單一時間戳，不硬接2026位置。完整里級VKT受阻。
- **Future Direction：** 建議目前採OptionA供學生決定；可另議OptionC站點局部研究。OptionB需另授權同時點node-way資料及QA；D需另立完整暴露研究。原6.2學生驗收仍Pending、進度71%，本次完成即STOP，不自動進6.2B或6.3–6.5。
''')
 md(nb,'## Packages');code(nb,INIT)
 md(nb,'## Verified processed input and actual first ten rows\n\n四份新資料僅供隔離可行性審查；欄位保留不代表正式模型入選。原事故44,212筆只為既有研究背景，本次不讀其Outcome。')
 dataset_read(nb)
 md(nb,'## Summary statistics\n\n所有使用欄位完整列有效N、缺失N、數值摘要或類別前十類。類別分母為各欄全部非缺失N，不使用前十subtotal；NA與真零不混同。')
 dataset_stats(nb);md(nb,'# The actual analysis starts below')
 section(nb,'1. Research scope and student authorization','本次附件明示授權，僅可行性。原6.2驗收不由此自動成立；正式候選採用、事故關聯、模型、Git均禁止。',['unit62a_student_authorization.json'])
 section(nb,'2. Original road data inventory','研究用PBF未找到；軟體sample.osm.pbf不是研究資料。原SHP全臺737,817線，原ZIP4326，原研究工作座標3826。',['existing_road_data_inventory.csv','existing_software_capability.json'],['02-source-gate.png'])
 section(nb,'3. Road variable definitions','原六major不含secondary／tertiary；全部機動候選依原15類。原線聯集及共界線扣除保持，路口不先切里。',['road_variable_contract.json'],['01-concepts.png'])
 section(nb,'4. Topological data readiness','LevelB：有way標籤及部分高度資訊，缺node identity、junction及access。未將幾何相交視為已確認平面可通行交會。',['road_topology_readiness.json'])
 section(nb,'5. Intersection definitions','普通形狀、degree2、dead-end、拓樸連接、平面／立體、複雜實體、圓環及匝道分開。',['intersection_definition_registry.json'])
 section(nb,'6. Intersection method validation','GEO-P1不snap原座標；>=3幾何分支只供不確定代理。高度signature不同保守排除；相同標籤不保證相連，transition亦可能被漏除。',['intersection_method_registry.json'])
 section(nb,'7. Synthetic test cases','人工圖論與10/20m同entity且連通、同高度、完整diameter限制測試；不能證明真實實體路口精確率。',['intersection_synthetic_tests.json'],['03-synthetic-topology.png'])
 section(nb,'8. Pilot sample and results','各區道路密度最低／最高各1里，ID平手規則先凍結；無事故、分群或相關選樣。24里只是錯誤類型檢視，非全市精確率樣本。',['intersection_pilot_sample.csv'],['04-pilot-sample.png','05-pilot-networks.png'])
 code(nb,"display(pilot[['district_name','standard_village_name','village_area_km2','osm_road_length_km','osm_road_density','confirmed_intersection_count','geometry_proxy_unique_count','geometry_proxy_density','geometry_proxy_per_inclusive_road_km']])")
 section(nb,'9. Complex intersection comparison','真實INT-S2 blocked，沒有距離盲合併；分隔道路、匝道、鄰近路口可能多計，缺junction tag不能普查圓環。人工合併有前提，不套回現場。',['intersection_method_comparison.csv'],['07-method-comparison.png'])
 section(nb,'10. Local visual QA','12局部中心彼此至少300m；固定特徵類別選首個合格點，沒有類型則據實替代，包含失敗及不確定情況。這是內部圖資QA，學生人工／獨立地面真值未完成。',['pilot_visual_QA_registry.json'],['06a-local-QA.png','06b-local-QA.png','06c-local-QA.png'])
 section(nb,'11. Spatial boundary policy','在原完整線表示上找點再歸456里；唯一within與covers同一ID才主計。邊界補充1/k、重疊不強配、不重複全額加總。此pilot實際未觀測精確共界點，人工案例保留政策；原孔洞／重疊不修復。',['intersection_boundary_diagnostics.csv'])
 section(nb,'12. Full-city construction gate','LevelA必要條件未滿足；全456里資料、地圖、路口環境21配對及X-only EXT-I1–I4全部不執行；不以空白CSV冒稱交付。',['full_city_candidate_construction_gate.json'])
 section(nb,'13. Candidate intersection features','僅24里幾何代理；confirmed_intersection_count全NA。幾何零只表示此方法無代理，不認定無實體路口。每公里分母優先用原inclusive長度；與原扣共界道路長度另列差別。',['isolated_data_bindings.json'])
 section(nb,'14. Environmental diagnostics and model implications','路口密度與每公里路口頻繁度有精確乘法依賴；共用面積仍可能產生機械關聯。未以不合格Pilot代理計算全市21配對或VIF；無資料證明增量資訊，不能把概念差異當實證增益。',['intersection_candidate_design_diagnostics.json'])
 section(nb,'15. Official traffic inventory','優先查官方目錄／PDF／XML及TDX規格。七份有限小型文件讀取不含大批歷史資料；107年限閱報告不是2024/25。166031為已下架歷史目錄，不當可用現行服務。',['traffic_data_source_registry.csv'])
 section(nb,'16. Historical traffic availability','2024/2025年度路段索引各23站；各只抽首站A001實際兩頁表。日期2024-09-10及2025-09-03，原車種輛數與PCU不同；不能把單日當全年。舊VD ExchangeTime2024/11/14T16:46:02，不是2026即時或完整歷史。',['traffic_historical_availability.csv','traffic_source_verification.json'],['09-historical-availability.png'])
 section(nb,'17. Spatial and temporal coverage','726現況設備725唯一里內、247/456里54.17%；只能證明設備點涵蓋。所有歷史合格VillageCoverage／RoadLengthCoverage保留未知NA，不填0或100%。2026位置不硬接2024回應；沒有可靠歷史link→OSM服務長度。',['traffic_temporal_coverage_assessment.csv','traffic_spatial_coverage_assessment.csv','traffic_xml_evidence_audit.json'],['08-current-equipment.png'])
 section(nb,'18. VKT feasibility','T2局部歷史站點可考慮；T3/T4尚未具備。年份天數366／365、方向及範圍需相容；逐日實量不再乘天數。少數道路VKT不能作全里所有事故分母，車公里不能取代行人暴露。',['traffic_vkt_feasibility.json','traffic_candidate_variable_registry.json'],['10-vkt-pipeline.png'])
 section(nb,'19. Research alternatives','A供目前主線決策，C為具體可選後續，B需原始拓樸及QA，D另立高成本研究。沒有精確工時或金額證據，不虛構。',['research_option_comparison.csv'],['11-options.png'])
 section(nb,'20. Cost-benefit and future design','新增問題屬6.2之後探索，不改原六H／11Holm家族／171預算。EXT-I1–I4只有方法候選，需另核准資料與獨立補充預算；不能用係數變化宣稱中介或因果。',['candidate_feature_adoption_proposal.json','supplementary_research_design_proposal.json'])
 section(nb,'21. Independent verification','使用直接來源、另式向量投影、逐多邊形謂詞、XML/PDF核對，未重叫同處理Helper自證。測試通過不解除LevelB／VKT限制。',['unit62a_independent_verification.json','unit62a_negative_authorization_tests.json'])
 section(nb,'22. Student decision handoff','本地技術可行性交付不等於新資料正式採用；學生人工QA與最終採決仍Pending，6.2驗收仍Pending，進度71%，STOP。',['unit62a_student_decision_handoff.json'])
 code(nb,"assert not pilot.valid_for_formal_intersection_features.any()\nassert pilot.confirmed_intersection_count.isna().all()\nassert read('full_city_candidate_construction_gate.json')['passed'] is False\nassert read('unit62a_student_authorization.json')['real_accident_outcome_model_fits']==0\nprint('完成有限可行性審查；不開始後續單元。')")
 nbf.write(nb,c.ROOT/NOTEBOOK)
 # Processing notebook: saved-file replay does not rerun completed candidate construction.
 proc=newnb();md(proc,f'''# README

- **Author**: 詹明翰、謝子詮、曾翊涵；Codex協助，人工分工未推定。
- **Created At**: 2026-12-01
- **Last Modified At**: 2026-12-01

## What does this file do?

隔離24里GEO-P1幾何代理與2026現況VD設備點；不建正式路口、不改B3／Association。候選方法、先凍結樣本及完整實作見 `data/code/unit62a_road_pilot.py`，官方欄位與設備點配對見 `data/code/unit62a_traffic_assessment.py`。

## What does this file take?

原B3 `data/processed/taipei_dataset_b3.csv` 與[資料文件](../processed/taipei_dataset_b3_documentation.ipynb)、原base、固定里界及 `data/raw/taiwan-250101-free.shp.zip`；來源版本逐項見 `isolated_data_bindings.json`、原輸入pins、原ZIP README。原來源OSM4326轉既有工作3826，不改來源。有限官方文件精確路徑與SHA見 `bounded_public_probe_log.json`／`historical_station_verification.json`，不自動連網。

## What does this file output?

`data/processed/unit62a_road_candidate_pilot/` 四CSV與schema，逐檔路徑及SHA如下。原欄位和固定里界不修復；事件Outcome讀取／關聯／fit0。

## Processing and recovery

原始方法於本單元腳本實際執行；review沿保存checkpoint核對saved files。若從零重現，先以control建立保護，再依序audit→freeze→synthetic→pilot→city_gate；官方檔案已在本地證據資料夾，traffic assessment只讀saved evidence。不得因乾淨kernel重複大量下載或重跑已完成GIS。''')
 code(proc,INIT);code(proc,"sys.path[:0]=[str(ROOT/'data/code'),str(ROOT/'finding')]\nimport unit62a_control as control\ncontrol.verify_pins()\nimport unit62a_road_pilot as road\nfrom unit62a_traffic_assessment import assessment\nrequired=['pilot_environment.csv','pilot_village_results.csv','pilot_geometry_crossings.csv','current_vd_equipment_locations.csv']\nif not all((DATA/p).exists() for p in required):\n    assert (OUT/'unit62a_student_authorization.json').exists()\n    road.audit()\n    if not (OUT/'intersection_pilot_sample.csv').exists():road.freeze()\n    if not (OUT/'intersection_synthetic_tests.json').exists():road.synthetic()\n    road.pilot();road.city_gate();assessment()\nelse:\n    print('Recovery: saved outputs exist; no repeated GIS / network requests')")
 dataset_read(proc);code(proc,"display(read('pilot_processing_receipt.json'))\ndisplay(read('traffic_xml_evidence_audit.json'))\nassert len(pilot)==24 and pilot.confirmed_intersection_count.isna().all()\nassert points.topology_confirmed.eq(False).all()\nprint('Saved outputs verified; formal variables0, accidentOutcome fits0.')")
 md(proc,'## Code and output traceability\n\n[研究Notebook](../../'+NOTEBOOK+')；[共用四表資料文件](../../'+DOC+')。ODbL1.0／OpenStreetMap contributors、Geofabrik attribution；現況VD沿政府資料開放授權條款第1版。PDF只為可行性核對，整體再利用權利仍待確認。')
 nbf.write(proc,c.ROOT/PRODUCER)
 doc=newnb();paths='\n'.join(f"  - `{x['path']}`：{x['rows']}列×{x['columns']}欄，SHA `{x['sha256']}`" for x in entries)
 md(doc,f'''# Data Description
- Author: 詹明翰、謝子詮、曾翊涵；Codex協助；個別人工工作未推定。
- Date first created: 20261201
- Background: Unit6.2A隔離可行性，非正式DatasetB及Feature Registry。
- Unit of observation: 四表分別是24里環境選樣、24里代理結果、2013幾何交點、726當期VD設備。
- Sample period: 道路2025-01-01T21:21:00Z；設備XML2026-11-11。不是年度面板。
- Known issues: 全部幾何代理未確認；立體標籤不完整；confirmed路口全部NA。現況設備不證明2024/25合格車流，里界孔洞／重疊保持，無nearest歸里。
- Definition for each variable: 下方逐表完整schema；原長度與inclusive長度分開、NA sentinel與觀測零分開。metadata列不當成實質獨立變數。
- Data path / SHA-256:
{paths}
- Source data: 原B3／base／固定里界、原GeofabrikZIP、當次官方VD靜態XML，逐項來源SHA與細欄位在schema。
- Processing code: [{PRODUCER}](../../code/prepare_unit62a_road_candidate_pilot.ipynb)；road_pilot／traffic_assessment helpers。
- Role: feasibility pilot／quality diagnostics only；不作事故關聯輸入。
- Verification status: saved files reopened, keys/formulas/NA and original source checked；非地面真值。
- Downstream analysis input: 同上四精確路徑；正式研究採用False。
''')
 code(doc,INIT);md(doc,'## Change for Your Own Data\n\n本文件只讀指定四份saved files，不重新辨識路口或擷取外部資料。')
 dataset_read(doc);md(doc,'## Summary\n\n24／24／2013／726列；沒有全456里候選路口表。')
 code(doc,"for item in bindings['files']:\n    print(item['path'])\n    display(pd.DataFrame(item['fields']))")
 md(doc,'## Sample\n\n原24里凍結樣本與全部資料前十筆如上；不按候選結果刪樣。')
 md(doc,'## Summary Stats');dataset_stats(doc)
 md(doc,'## Assertions')
 code(doc,"assert len(pilot)==24 and len(points)==2013 and len(devices)==726\nassert pilot.confirmed_intersection_count.isna().all()\nassert not points.topology_confirmed.any()\nassert not (points.proxy_candidate & points.grade_conflict_excluded).any()\nassert devices.source_UpdateTime.nunique()==1\nassert not devices.historical_2024_2025_eligible.any()\nfor item in bindings['files']:assert sha(ROOT/item['path'])==item['sha256']\nprint('四saved files、keys、NA／grade／來源資格核對通過。')")
 nbf.write(doc,c.ROOT/DOC)
 print('Formal notebooks prepared',NOTEBOOK,PRODUCER,DOC)

def report():
 p=frame('pilot_village_results.csv',True);rec=c.read('pilot_processing_receipt.json');xml=c.read('traffic_xml_evidence_audit.json');checks=c.read('unit62a_independent_verification.json');sources=frame('traffic_data_source_registry.csv')
 pilotcols=['district_name','standard_village_name','village_area_km2','osm_road_length_km','osm_road_density','confirmed_intersection_count','geometry_proxy_unique_count','geometry_proxy_density','geometry_proxy_per_inclusive_road_km']
 coverage=frame('traffic_spatial_coverage_assessment.csv');methods=frame('intersection_method_comparison.csv');options=frame('research_option_comparison.csv')
 text=f'''# Unit 6.2A — Road Network & Traffic Exposure Enhancement Feasibility Completion Report

2026-12-01；繁體中文；Mode A；**本地可行性技術交付；人工審查Pending；完成即STOP。**

## A. Executive Summary

**現有OSM屬Level B，只足以做受限幾何代理Pilot；不具全456里拓樸路口建置資格。2024／2025局部歷史車流表確實可取得，但目前不能建立全里交通暴露或VKT。建議Option A維持原主要研究；Option C可另作局部站點研究。**

1. 原Geofabrik固定快照2025-01-01T21:21:00Z，ZIP SHA保持；全臺737,817線。實際原PRJ為EPSG:4326，前序工作投影EPSG:3826；本次不沿用Prompt將原圖資也寫3826的近似描述。有osm_id、fclass、oneway、layer、bridge、tunnel；沒有原node ID、ordered way-node清單、junction或access。研究用PBF未找到，套件測試fixture不算來源。
2. 無法可靠確認所有平面可通行路口。普通shape／degree2、重複雙向edge、立體交叉、複雜分隔道路、圓環／匝道均有不同失效途徑；相同高度標籤也不證明共享OSM節點。
3. 已完成24里Pilot，各行政區原道路密度最低／最高各1里，先凍結且不用事故、分群或相關選樣。保留{rec['candidate_point_records']}個幾何交點紀錄，{rec['proxy_candidates']}個GEO-P1未確認代理；{rec['grade_conflict_points']}個點有高度signature衝突，不計為確認路口。12個局部QA中心至少相隔300m；學生人工與地面查核未完成。
4. 全456候選建置Gate不通過，未產生全市候選資料或空白替代表；INT-S1/S2真實路口數皆Blocked。所有Pilot確認路口數NA；不能報真正路口密度或增量環境資訊。10／20m僅人工同entity、同高度、連通且完整diameter限制的試驗，沒有盲合併現場路口。
5. [官方總索引](https://bote.gov.taipei/cp.aspx?n=E0C93DC334AE8028)列113／114年度，各路段索引有23站。本次每年只抽第一站A001大度路的實際兩頁調查表，日期2024-09-10（二）及2025-09-03（三），包含分車種輛數、兩方向、主幹道／匝道及PCU；不是目錄存在便假設全份到手。[2024實際站表]({c.read('historical_station_verification.json')[0]['url']})、[2025實際站表]({c.read('historical_station_verification.json')[1]['url']})均已保存核對。
6. 兩表主觀測07–09與17:30–21:30，另列滾動尖峰小時，不能重複加總。沒有全天、假日、季節或完整T5；PCU不是車輛數，六小時不等於ADT／AADT。
7. [VD靜態官方來源](https://data.gov.tw/dataset/135705)實際XML UpdateTime={xml['source_UpdateTime']}，共726設備，725可唯一歸247里（54.1667%），1點在原市域外或孔洞。這只表示2026現況設備點涵蓋，歷史合格流量VillageCoverage與RoadLengthCoverage都未知NA；726筆RoadSection起訖文字皆空，雖有DetectionLinkID仍沒有長度／歷史OSM對照。
8. [舊版VD資料目錄](https://data.taipei/dataset/detail?id=e57afe7f-3c9e-4f31-9208-eed859a92600)當次回應ExchangeTime={xml['dynamic_ExchangeTime_literal']}，724設備，與2026靜態ID重疊594。未將不同時點硬接為歷史暴露；TimeInterval原值5及Volume／Speed／Occupancy欄位尚缺此舊格式的完整單位、聚合語義，不直接套新版定義。
9. [TDX歷史服務規格](https://tdx.transportdata.tw/api-service/swagger/historical/4b4708cc-ab49-4037-a896-e24544d51609)官方搜尋可見說明提2021-07以後、10次／點或20MB／點及會員key；本次live頁只得JS殼，沒有帳號、key、付費或實際歷史API。臺北2024/25特定端點完整性與費用方案仍未驗證。[166031目錄](https://data.gov.tw/dataset/166031)已下架，不誤列為可用現行服務。
10. 有限站點資料為T2；現況設備另為T1；T3/T4未通過。道路配對、方向／車道、完整日期與未監測巷弄缺口仍阻斷VKT，不能以少數道路VKT作全里事故分母。
11. 建議A供目前研究採決，C可另授權局部站點研究；B要同時點原node-way拓樸與人工QA，D另立完整暴露研究。工時、總歷史容量、金額未知，不虛構精確成本。原Chapter6不應因尚未合格的候選資料被迫改規格或等待。
12. 原A/B/C、Association、Feature Registry、6H／11比較／REG-S3／171預算、Findings01–07及E62候選保持。新正式變數0、事故Outcome關聯0、真實事故Outcome fit0、分群0、套件／環境／ACL／安全變更0、Git寫入0。Unit6.2最終學生驗收仍Pending，正式進度71%，74%只在其驗收後；6.2A不自行增加權重。6.2B／6.3–6.5仍未授權。

## B. Numerical Summary Tables

### Table 1 — OSM Topology Readiness

{table(pd.DataFrame([{'source':'原GeofabrikZIP','format':'SHP線，737817全臺','node_connectivity':'缺node ID及連接清單','height_tags':'bridge/tunnel/layer有','readiness':'LevelB；有限代理Pilot'}, {'source':'原B3道路長度','format':'CSV聯集長度','node_connectivity':'無','height_tags':'聯集已壓縮','readiness':'保持原變數；不能還原拓樸'}, {'source':'原始研究PBF','format':'未找到','node_connectivity':'Unavailable','height_tags':'Unavailable','readiness':'Not available'}]))}

### Table 2 — Intersection Method Comparison

{table(methods)}

count對GEO-P1只指唯一計算座標，不是全市唯一實體路口。全部1553代理皆未確認。高度衝突303為點數，不是互斥路口分型的普查。

### Table 3 — Pilot Village Results（24里；代理，不是確認路口）

{table(p[pilotcols])}

面積km²、道路km、原道路密度km/km²；proxy density為點/km²。最後一欄使用原inclusive線聯集長度，非原扣共界effective L；原分母另欄保存。不因代理可算就核准候選J／ID／IR。

### Table 4 — Full-city Candidate Summary

**Not generated：LevelA Gate未通過。** 不建立456里NA／0空殼CSV，不報全市路口均值、SD、中位、零值、行政區總量或地圖。Pilot資料與現況設備資料獨立保存，不能移植為全市路口結果。

### Table 5 — Incremental Environmental Information

{table(pd.DataFrame([{'candidate':'J／J/A／J/L','existing_X':'原五核心＋號誌／行穿，共最多21對','Pearson':'NA','Spearman':'NA','valid_N':'NA','interpretation':'未具全市候選資格，不執行相關或VIF；沒有實證增量資訊結論'}]))}

相容口徑恆等式ID=IR×RD，正值才可取log。Pilot確認路口NA；普通GEO數與inclusive L的代數核對只驗證公式，不能替代概念效度。ID與事故密度仍共用面積。

### Table 6 — Official Traffic Data Sources

{table(sources[['source_id','agency','dataset_name','data_period','historical_availability','spatial_unit','temporal_resolution','access_requirements','cost','verification_status']])}

完整清冊另保留官方URL、查詢日期、格式、位置／道路／方向／車種／量／速／occupancy、權利及限制。107年限閱報告不是2024/25；道路速率／旅行時間不等於流量，較新即時資料不能代替歷史。

### Table 7 — Traffic Coverage Readiness

{table(coverage[['source','qualified_historical_village_coverage','qualified_road_length_coverage','verified_status']])}

唯一可計算的現況設備點涵蓋247/456=54.1667%，另表明示不是上表合格交通涵蓋。未監測道路不填0，設備不自行代表整條路，同車多設備經過不能當獨立車輛加總。

### Table 8 — VKT Feasibility

{table(frame('vkt_requirements.csv'))}

日均車公里=ΣAADT×有效km；年度=該年日數×日均，2024用366、2025用365。逐日實量直接相加，不再乘天數，pooled兩年度相加。方向流量與長度匹配，雙向總量不能再套兩條分離車道。所有實際事故率計算0；車輛VKT不替代行人暴露。

### Table 9 — Research Option Evaluation

{table(options)}

### Table 10 — Proposed Next Research Step

{table(pd.DataFrame([{'action':'保持原Chapter6主要規格；另決定6.2驗收／6.3','resources':'既有資料與核准契約','deliverable':'原主線研究','new_authorization':'6.3執行需另授權'}, {'action':'可選C：固定局部歷史站點、時段與道路範圍','resources':'合法站表、單位與時段核對、人工站點定位；新的相容研究樣本','deliverable':'局部觀測流量與品質研究，不外推456里','new_authorization':'是；不自行執行'}, {'action':'可選B：同快照PBF/node-way路口試驗','resources':'另授權來源／容量／工具及人工QA，不一定要新套件','deliverable':'可追溯INT-S1及有前提INT-S2試驗','new_authorization':'是'}, {'action':'D完整VKT','resources':'完整歷史流量、服務路段、方向、缺失處理及權利','deliverable':'另立暴露研究契約','new_authorization':'是；目前暫緩'}]))}

## C. Interpretation, Counterevidence and Limits

路口交會程度與道路總量在概念上不同，但本次沒有確認路口，因此不能斷言新指標已提供原RD以外的可靠資訊。原SHP幾何相交、相同layer或共享export端點都不等於原OSMnode連接；匝道、分隔車道、橋梁起訖、鄰近路口、未標圓環及出入限制缺漏可能過計或漏計。保守高度排除不是完美的立體辨識，可能排掉真實橋頭交會。沒有獨立實體路口清冊，不報precision／recall／accuracy。

Pilot先在原線表示與原市域2km bbox周邊取得道路，再在24里及100m外圍計算交點；原線不先按里切斷，不按道路共界扣除政策丟掉路口。原共同邊界、孔洞、微量重疊不修復；本次精確共界點及overlap點未觀測到，不把「沒有精確命中」解讀為不存在邊界交會。人工兩里共界案例顯示1/k補充政策，全市唯一點與逐里加權和語義分開。道路來源雖含市外緩衝，節點缺失及道路完整性仍未認證，不能聲稱所有市界分支完整。

真實QA涵蓋高度衝突、匝道、多分支、非端點交會及近鄰代理等，缺少的目標類型逐一記錄fallback；每個中心至少相隔300m，避免把同一路口多點當12獨立位置。圖只供人工審查，不等於人工驗收；真實複雜整合前後圖沒有偽造，改以人工有前提示意與實際Blocked並列。

官方資料有實際可取得的小規模歷史站表，值得局部道路研究，而不足以支持全里風險。A001調查只涵蓋固定平日部分小時，未校正全年／季節／假日；重複尖峰列不可累加，07–09不同T5的06–09，17:30小時跨T5界線不能任意按時長拆分。車種輛數與PCU總計分開；設備數不等於車流、速率不等於流量、部分路段交通量不代表全部里域暴露。原缺交通暴露限制仍在，新增道路代理不能解決生態謬誤或因果辨識。

## D. Validation and Technical Delivery

獨立核對{checks['check_count']}項（含24里各公式、96個分支／歸里抽核、XML及實際PDF內容、原檔保護），16負向授權案例，原公式／helper未被重叫當獨立驗證。人工拓樸21案例只確認設定規則；全市建置與VKT受阻狀態另列，不因測試Pass改為成功。原2245前序檔受保護，PROJECT唯一授權例外；原預期pins不由新baseline替換。Unit6.2 manifest原SHA保持，原01–07／E62／模型契約不變。

初次受限shell無外網，三份小文件讀取也曾因自動審查誤將任務視為熱力圖而拒絕。核對本次附件38／47／69行明示授權後，相同有限讀取獲准；沒有繞過限制或改安全設定。實際7份官方小文件，各<3MB，合計另見紀錄；無批次歷史下載、帳號、申請或付費。TDX live殼與官方搜尋摘要的驗證差異明示，完整歷史API未實作。PyMuPDF相容入口有deprecated提示，不影響實際讀取；不安裝套件。

正式研究Notebook含教師Background欄位／順序、套件、四份processed實際前十筆、全部使用變數數值／類別摘要、The actual analysis starts below及22實際研究章節；13研究圖包含12局部QA位置。另有處理Notebook及四表共用資料文件，乾淨kernel執行紀錄於交付清冊。人工圖與真實圖明確區隔；無HTML、事故散點／相關／迴歸或新分群。

[正式Notebook](../{NOTEBOOK})／[處理Notebook](../{PRODUCER})／[隔離資料文件](../{DOC})／[學生決策](../finding/assets/taipei_road_network_traffic_exposure_feasibility/unit62a_student_decision_handoff.json)／[checkpoint](../finding/assets/taipei_road_network_traffic_exposure_feasibility/unit62a_checkpoint.json)／[manifest](../finding/assets/taipei_road_network_traffic_exposure_feasibility/delivery_manifest.json)。

Git沿合法新baseline main／HEAD／cachedorigin=`33deabc36957b5bc68192f98c262e5b6822254d7`，不回復歷史07a7a92；stage保持空。cachedref不是即時push證據。新成果待學生VSCode檢閱／stage／commit／push，Codex不做Git寫入。ModeA本機saved-file可核對，跨機器FullModeB未驗證，原固定ZIP與權利依賴保留。三共同作者及預定DA／DE／PM沿指令，Codex協助不冒充個別人工工作或教授／全組驗收。

**本次有限可行性技術交付完成即STOP；全市路口與完整VKT未建置，候選正式採用False。學生先審查LevelB及24里QA、2024/25實際歷史證據／時間不足、現況設備與歷史車流差別及OptionA–D，再決定任何新增資料或研究。Unit6.2學生最終驗收仍Pending；6.2B／6.3–6.5未授權。**
'''
 write_reports(text)
 return text
if __name__=='__main__':notebooks();report()
