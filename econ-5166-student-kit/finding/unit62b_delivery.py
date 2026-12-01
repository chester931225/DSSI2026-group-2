"""Template-based, cached-output review notebooks and decision documents."""
from pathlib import Path
import sys,json,datetime,importlib.metadata
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import unit62b_control as c
import pandas as pd,numpy as np,nbformat as nb
AUTHORS='詹明翰、謝子詮、曾翊涵（共同作者；Codex協助程式／稽核；個別人工工作未確認）'
DOC='data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb'
PROCESS='data/code/prepare_unit62b_osm_topology_intersections.ipynb'
MAIN='finding/taipei_historical_osm_topology_intersection_construction.ipynb'
DATAFILES=['pilot_intersection_features.csv','pilot_topological_junction_nodes.csv','road_length_compatibility.csv']
META={
'village_id':('原固定10碼CPTVID，字串鍵','ID'), 'district_name':('原固定里界行政區名','category'),'standard_village_name':('原已接受crosswalk里名','category'),
'fixed_area_km2':('原EPSG3826固定里界geometry.area /1e6；不修界','km2'),
'original_effective_road_km':('原15類道路線聯集扣共界後長度','km'),'original_inclusive_road_km':('原15類道路線聯集含共界長度','km'),
'original_road_density':('原effective road km /固定km2，保持原值','km/km2'),'pbf_inclusive_road_km':('同快照同15類PBF線聯集含共界長度','km'),
'pbf_effective_road_km':('PBF相同線聯集扣原共界線段長度','km'),'GEO_P1':('原6.2A未確認幾何代理數；不是真值','points'),
'INT_S1_ordinary_count':('VB-S1唯一內部、≥3實體分支、排除匝道/圓環及明示不確定標籤的OSM拓樸節點數','nodes'),
'INT_S2_D10_count':('10m最大群內距離的實體整合尚受阻；NA不是0','NA; blocked'),
'INT_S2_D20_count':('20m最大群內距離的實體整合尚受阻；NA不是0','NA; blocked'),
'uncertain_count':('原Node共享但高度/access/area/重訪等問題的≥3分支節點數','nodes'),
'ramp_junction_node_count':('無其他不確定旗標且連至motorway或*_link的特殊網絡交會節點；不當普通實體路口','nodes'),
'roundabout_entry_node_count':('無其他不確定旗標且連至junction=roundabout/circular的入口節點；不是圓環處數','nodes'),
'boundary_count':('符合精確共界且涵蓋該Pilot里的原degree≥3節點診斷，不以容差吸附','nodes'),
'INT_S1_density':('INT_S1_ordinary_count / fixed_area_km2','nodes/km2'),
'INT_S1_per_inclusive_road_km':('INT_S1_ordinary_count / pbf_inclusive_road_km；分母仍含原15類道路','nodes/km'),
'pbf_inclusive_road_density':('pbf_inclusive_road_km / fixed_area_km2；僅相容性恆等式診斷','km/km2'),
'method_id':('明示INT-S1/VB-S1，未完成實體整合','category'),
'physical_intersection_confirmed_count':('沒有獨立地面真值或人工確認，全部NA','NA; not measured'),
'formal_feature_adoption':('全部False；不修改正式Registry或Association','boolean'),
'quality':('原始OSM／人工QA／整合限制文字','category'),
'node_id':('原始OSM Node ID，按識別類別處理，不計均值','ID'),
'x_m':('原OSM座標轉EPSG3826東向，不吸附','m'),'y_m':('原OSM座標轉EPSG3826北向，不吸附','m'),
'physical_branch_count':('該Node的唯一無向鄰接Node數，同一unordered pair多Way只計一次；不是directed degree','branches'),
'connected_way_ids':('連接該Node的原Way IDs有序JSON清單','JSON IDs'),
'neighbor_node_ids':('唯一實體分支另一端的原Node IDs JSON清單','JSON IDs'),
'road_classes':('相連Way的原highway類別集合','category'),
'grade_signatures':('相連Way的[layer,bridge,tunnel]組合；缺值工作0/no不證明地面','JSON categories'),
'roundabout':('任一相連Way帶junction=roundabout/circular；原標籤不保證完整','boolean'),
'ramp':('任一相連Way屬motorway或*_link；保守廣義網絡分流旗標','boolean'),
'bridge_end_connection_preserved':('任一bridge/tunnel Way以此Node作端點；保留連接且衝突另列不確定','boolean'),
'explicit_access_restriction':('access、vehicle或motor_vehicle任一明示no/private；缺值不自行判禁止','boolean'),
'coincident_branch_geometry':('不同鄰接Node ID卻具完全相同第一段端座標；不盲合併','boolean'),
'candidate_valid':('符合普通INT-S1工作契約，不代表官方實體路口真值','boolean'),
'candidate_type':('ordinary／uncertain／ramp／roundabout入口互斥工作分層','category'),
'uncertainty_reason':('高度衝突、access、area、分支共點或Way重訪；空值表示無已登錄旗標，非已地面驗證','category'),
'spatial_assignment':('原固定里幾何contains/covers分類，Pilot輸出僅唯一內部','category'),
'covered_village_ids':('原幾何covers的全部CPTVID JSON清單','JSON IDs'),
'vb_s2_weight':('精確合格共界的1/k政策；Pilot唯一內部為1，非已建立全市VB-S2','weight'),
}
for prefix,meaning in [('original','原SHP'),('pbf','PBF')]:
 for kind,desc in [('effective','扣除原精確共界線段'),('inclusive','包含共界'),('major_effective','六major類扣除共界'),('major_inclusive','六major類包含共界')]:META[f'{prefix}_{kind}_m']=(f'{meaning}原15道路資格中{desc}的里內線聯集長度','m')
for typ in ['effective','inclusive']:
 META[f'{typ}_difference_m']=(f'PBF {typ}−原SHP {typ}里內長度','m')
 META[f'{typ}_relative_difference']=(f'(PBF {typ}−原SHP {typ}) /原SHP {typ}；非百分比','fraction')
BOOT="""from pathlib import Path
import sys,json,hashlib
import pandas as pd,numpy as np
from IPython.display import display,Image,Markdown
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').is_file() and (p/'templates').is_dir())
OUT=ROOT/'finding/assets/taipei_historical_osm_topology_intersection_construction'
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for block in iter(lambda:f.read(2**20),b''):h.update(block)
 return h.hexdigest()
def read(name):return json.loads((OUT/name).read_text(encoding='utf8'))
def table(name):return pd.read_csv(OUT/name,dtype={'village_id':str})
bindings=read('dataset_bindings.json');frames={}
for name,v in bindings['files'].items():
 p=ROOT/v['path'];assert sha(p)==v['sha256'],str(p)
 f=pd.read_csv(p,dtype={'village_id':str,'node_id':str});assert list(f.columns)==v['columns'] and len(f)==v['rows'];frames[name]=f
def summarize(f):
 numeric=[col for col in f if pd.api.types.is_numeric_dtype(f[col]) and not pd.api.types.is_bool_dtype(f[col]) and col not in ['node_id','village_id']]
 rows=[]
 for col in numeric:
  z=f[col].dropna();rows.append(dict(variable=col,N=len(z),missing=f[col].isna().sum(),mean=z.mean(),min=z.min(),P25=z.quantile(.25),median=z.median(),P75=z.quantile(.75),max=z.max(),SD_ddof1=z.std(ddof=1)))
 if rows:display(pd.DataFrame(rows))
 cats=[]
 for col in f:
  if col in numeric:continue
  z=f[col].dropna();vc=z.astype(str).value_counts().head(10)
  for value,n in vc.items():cats.append(dict(variable=col,N_nonmissing=len(z),missing=f[col].isna().sum(),value=value,count=n,percent=100*n/len(z)))
 if cats:display(pd.DataFrame(cats))
"""
def write(path,cells):
 out=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'dssi-urban-crash','display_name':'DSSI Urban Crash','language':'python'},'language_info':{'name':'python','version':'3.12.2'}});nb.write(out,ROOT/path)
def md(s):return nb.v4.new_markdown_cell(s)
def code(s):return nb.v4.new_code_cell(s)
def prep_records():
 records={};schema={}
 for name in DATAFILES:
  p=c.DATA/name;f=pd.read_csv(p,dtype={'village_id':str,'node_id':str});cols={}
  for col in f:
   assert col in META,('missing definition',col)
   desc,unit=META[col];cols[col]=dict(definition=desc,unit=unit,dtype=str(f[col].dtype),missing_policy='Blocked/unmeasured=>NA; observed complete count0 retained. Empty uncertainty text means no registered flag, not verified truth.',role='isolated diagnostic/pilot; formal_adoption=False')
  records[name]=dict(path=p.relative_to(ROOT).as_posix(),sha256=c.sha(p),rows=len(f),columns=list(f.columns),unit_of_observation='fixed village road-length audit' if name.startswith('road_length') else 'original OSM junction Node in24 pilot' if 'nodes' in name else 'frozen24 pilot village',key=['node_id'] if 'nodes' in name else ['village_id'])
  schema[name]=cols
 c.save('dataset_bindings.json',dict(files=records,processed_documentation=DOC,processing_notebook=PROCESS,original_formal_data_modified=False))
 (c.DATA/'unit62b_pilot_schema.json').write_text(json.dumps(dict(files=schema,source_pbf_sha256=c.sha(c.PBF),snapshot='2025-01-01T21:21:00Z',candidate_456_table_constructed=False),ensure_ascii=False,indent=2),encoding='utf8')
 c.save('intersection_method_registry.json',dict(methods=[dict(method_id='INT-S1',status='Pilot complete; human QA Pending',quantity='Ordinary OSM topology junction nodes, not physical entities',physical_branch_rule='Unique unordered original node pair; no directed duplication',scope='Original24 pilot only'),dict(method_id='INT-S2-D10',status='Blocked',quantity=None,reason='Same-entity evidence missing; diameter10m alone insufficient'),dict(method_id='INT-S2-D20',status='Blocked',quantity=None,reason='Same-entity evidence missing; diameter20m alone insufficient')],formal_adoption=False))
 c.save('conditional_stage_status.json',dict(stage14='Not executed: Task29 StatusB human review Pending',stage15='Not applicable now: no qualified fullcity candidate; no21 environmental correlations, no EXT-I VIF, no fullcity maps',candidate456_generated=False,zero_shell=False,real_outcome_models=0))
 v=c.read('osm_topology_environment_manifest.json');v['original_tool_inventory']={pkg:importlib.metadata.version(pkg) for pkg in ['networkx','shapely','geopandas','pandas','numpy','pyogrio','nbformat','nbclient']};v['osmium_tool_commandline']='not installed; not required';v['osmnx']='not installed; custom traceable graph semantics used';v['original_environment_fingerprint_after']=c.env_fingerprint();assert v['original_environment_fingerprint_before']==v['original_environment_fingerprint_after'];c.save('osm_topology_environment_manifest.json',v)
 c.save('reproducibility.json',dict(cached_output_review='Validated from exact processed SHA and source/pilot metadata; no PBF download, stream, GIS or tests repeated by notebooks',GIS_processing_reproduction='Processing Python scripts plus existing raw PBF/ZIP/fixed boundaries; local run completed. Ignored regional PBF caches can be rederived by isolated parser. Original SHP comparison currently binds Unit6.2A regional_roads.gpkg cache; regenerate only in fresh isolated research copy using same original source contract before raw-end-to-end reproduction.',raw_end_to_end='Not independently repeated; source download and isolated package restoration need network, sufficient disk and original raw inputs; do not claim FullModeB',cross_machine_fullmodeB='Unverified',kernel='dssi-urban-crash',isolated_parser_command='data/temp/unit62b/topology-env/Scripts/python.exe -X utf8 data/code/unit62b_parse_pbf.py',GIS_command='.venv/Scripts/python.exe -X utf8 data/code/unit62b_topology.py',review_does_not_rerun_processing=True,original_source_rights='ODbL1.0 attribution; other original fixed ZIP/right limits retained',raw_pbf_excluded_from_git=True,original_tool_environment_unchanged=True))
 proposals=[]
 for q,variable,model in [('EXT-H1','INT-S1 density','Original intersection Fractional Logit + candidate density'),('EXT-H2','INT-S1 density','Same added-density model; paired coefficient comparison descriptive, no causal mediation'),('EXT-H3','INT-S1 per-road-km','Original intersection Fractional Logit + candidate per-km'),('EXT-H4','Qualified intersection structure','Deferred composition supplement; requires classification and new separate budget')]:
  proposals.append(dict(question=q,variable=variable,model=model,post_Unit62_extension=True,approved=False,executed=False,not_original_Holm_family=True))
 c.save('supplementary_research_design_proposal.json',dict(questions=proposals,max_priority_model_options=4,options=[dict(id='SUP-M1',model='REG-S3 + density',minimum_new_point_fits_if_later_approved=1),dict(id='SUP-M2',model='REG-S3 + per-km',minimum_new_point_fits_if_later_approved=1),dict(id='SUP-M3',model='Replace road density with junction density',minimum_new_point_fits_if_later_approved=1,estimand_changed=True),dict(id='SUP-M4',model='One prereviewed junction-definition sensitivity',minimum_new_point_fits_if_later_approved=1)],priority='After qualified fullcity candidate adoption only; currently no execution',additional_budget_proposal='At most4 single point fits for4 options; covariance-only variants, matched baseline reuse and restrictions/multiplicity must be separately frozen before execution; no automatic sensitivity expansion',new_fits_this_unit=0,original_budget=171,original_H6_families=6,original_primary_comparisons=11,new_Holm_family='Undecided; do not pool into original11',student_approval=False))
 c.save('intersection_candidate_adoption_proposal.json',dict(formal_adoption=False,candidates=[dict(candidate=x,conceptual_validity='Topology-node structure conditional, not physical entity census',topological_validity='Original shared Node and full references available',measurement_quality='Ordinary/special/uncertain separated; tagging/duplicate branch/nearby entity limitations remain',spatial_coverage='24 pilot; fullcity not built',temporal_compatibility='Exact original snapshot',method_sensitivity='S2 blocked; boundary tested with exact original polygons',incremental_information='Not assessed: no qualified456 table',collinearity='Not assessed; J/A and L/A shareA; J/L sharesL',interpretability=meaning,reproducibility='ModeA saved output validated; FullModeB unverified',cost_benefit='No further source/method search; review24 QA first',recommendation='Conditional adoption of INT-S1 descriptive pilot only; formal fullcity adoption Pending') for x,meaning in [('J','Ordinary topology junction Node count'),('J/A','Node concentration per fixed km2; shared area'),('J/L','Node frequency per compatible inclusive road km; not vehicle exposure')]],INT_S2='Blocked; no actual same-entity map; counts NA',supplementary_types='Roundabout connected components/ramp nodes diagnostic only; physical type shares/mean real physical-intersection segment length deferred',main_study='Preserve original Chapter6; Unit6.3 remains unauthorized'))
 c.save('unit62b_student_decision_handoff.json',dict(status='pilot_complete_pending_human_QA',unit62_final_student_approval=True,unit62a_final_student_approval=True,official_progress=.74,option='A + limited B',PBF_snapshot='Exact snapshot verified',pilot_INT_S1_count=1369,pilot_uncertain=188,INT_S2='Blocked',fullcity_gate='B',fullcity_constructed=False,formal_adoption=False,necessary_review='Review unsigned24-case checklist and actual old/new maps; accept/uncertain/reject decisions need human evidence. No automatic approval.',decisions=[dict(item=x,status='Pending') for x in ['Snapshot/road compatibility acceptance','Original24 pilot quality','INT-S1 descriptive-node definition','INT-S2 defer or reject pending same-entity evidence','VB-S1/VB-S2 policy','Fullcity candidate construction approval after required QA','J/J-A/J-L adoption','Supplementary model separate budget']],original171_budget='Unchanged',Findings01_07='Unchanged',E62_A_D='Candidates only',traffic='Deferred',VKT='Deferred',unit62c_authorized=False,unit63_authorized=False,unit64_authorized=False,unit65_authorized=False,new_finding_approved=False,Git_writes=0,professor_team_review='Unconfirmed',unit62b_final_student_approval=False,next_legal_action='Student human QA; STOP; no next unit automatically'))
 c.save('technical_issue_log.json',dict(issues=[dict(issue='Python urllib TLS certificate expired',resolution='No bytes transferred; Windows curl Schannel with TLS verification succeeded; no disable/ACL/security changes'),dict(issue='Pyosmium C++ Windows Unicode absolute path open error',resolution='Same raw file read through ASCII project-relative path; no source move'),dict(issue='GEOS mixed empty/point/line overlay exception during length stage',resolution='Apply original contract dimension extraction: line parts only; no geometry repair; failed stage rerun, successful PBF stream not repeated')],original_environment_unchanged=True,bulk_traffic_downloads=0))
 return records
def notebooks():
 records=prep_records();summary="for name,f in frames.items():\n display(Markdown('### '+name));summarize(f)"
 heads="for name,f in frames.items():\n display(Markdown('### '+name));display(f.head(10))"
 doccells=[md(f"# Data Description\n- Author: {AUTHORS}\n- Date first created: 20261202\n- Background: 指定歷史OSM拓樸重建的隔離Pilot與道路相容性稽核；不是核准的456里新特徵。\n- Unit of observation: 24凍結里、其中1589個原Node、456里道路長度稽核，各表鍵分開。\n- Sample period: 2025-01-01T21:21:00Z原OSM快照；原固定行政里。\n- Known issues: OSM非官方實體路口真值、缺失標籤、S2受阻、人工Pending；N/A不是0；原資料不改。\n- Definition for each variable: 見下一格完整逐欄schema。\n- Data path: 三個明示CSV與SHA見dataset_bindings；不使用glob選版本。\n- Source data: 指定PBF、原SHP ZIP／里界、B3與原6.2A凍結Pilot/GEO-P1。\n- Processing code: [{PROCESS}](../../code/prepare_unit62b_osm_topology_intersections.ipynb)\n- Role: isolated topology/pilot audit; formal_feature_adoption=False\n- Verification status: source references、original IDs、saved-file checks通過；人工審查Pending。"),code(BOOT),md('## Change for Your Own Data\n使用精確三個路徑與原SHA；改資料需新契約，不能替換成其他日期。'),code("schema=json.loads((ROOT/'data/processed/unit62b_intersection_pilot/unit62b_pilot_schema.json').read_text(encoding='utf8'))\nfor name,cols in schema['files'].items():\n display(Markdown('### '+name));display(pd.DataFrame(cols).T)"),md('## Summary'),code("display(pd.DataFrame(bindings['files']).T[['path','rows','sha256','unit_of_observation','key']])"),md('## Sample'),code(heads),md('## Summary Stats\nSD為ddof1，linear quantile；ID與Boolean按類別，分母用全部非缺失觀測。'),code(summary),md('## Assertions'),code("assert len(frames['pilot_intersection_features.csv'])==24\nassert frames['pilot_intersection_features.csv'].village_id.is_unique\nassert frames['pilot_topological_junction_nodes.csv'].node_id.is_unique\nassert len(frames['road_length_compatibility.csv'])==456\nassert frames['pilot_intersection_features.csv'][['INT_S2_D10_count','INT_S2_D20_count','physical_intersection_confirmed_count']].isna().all().all()\nassert all(not f.formal_feature_adoption.any() for f in frames.values() if 'formal_feature_adoption' in f)\nprint('Saved-file assertions passed; human QA remains Pending')")]
 write(DOC,doccells)
 pcells=[md(f"# README\n- **Author**: {AUTHORS}\n- **Created At**: 2026-12-02\n- **Last Modified At**: 2026-12-02\n\n## What does this file do?\n保存歷史PBF→原Node/Way→相容道路→拓樸圖→24里Pilot的處理契約。此Notebook預設只review已核對輸出，不重新下載／解析／GIS。\n\n## What does this file take?\n- data/raw/osm/2025-01-01/taiwan-250101.osm.pbf，SHA `{c.sha(c.PBF)}`。\n- 原taiwan-250101-free.shp.zip、G97_A_CAVLGE_P配套、taipei_dataset_b3.csv與凍結6.2A Pilot／GEO-P1。\n- 精確來源與工具版本見資產manifest。\n\n## What does this file produce?\n三份明示隔離CSV（24／1589／456道路相容性列）與逐欄schema、資料文件；不產生全市路口候選表。"),code(BOOT),code("source=read('historical_pbf_source_manifest.json')\nassert sha(ROOT/source['path'])==source['sha256']\ndisplay(source)"),md('## Actual processing implementation and commands\n\n先由獨立環境Pyosmium串流一次PBF，原環境再以完整有序參照建圖，原道路資格15類及major6類保持；以無向node pair辨識分支、追蹤degree2鏈、標籤衝突及特殊交會分開，最後配對原里界。\n\n```text\ndata/temp/unit62b/topology-env/Scripts/python.exe -X utf8 data/code/unit62b_parse_pbf.py\n.venv/Scripts/python.exe -X utf8 data/code/unit62b_topology.py\n.venv/Scripts/python.exe -X utf8 finding/unit62b_qa.py\ndata/temp/unit62b/topology-env/Scripts/python.exe -X utf8 data/code/unit62b_raw_verify.py\n```\n\n已有通過的輸出不重做。Raw-data end-to-end須另用新的隔離研究副本、原始檔與相容工具；完整跨機器未驗證，舊SHP區域cache相依另見reproducibility.json。'),code("display(read('pbf_parse_execution.json'))\ndisplay(read('topology_processing_execution.json'))\ndisplay(read('reproducibility.json'))"),md('## Saved outputs reopened / schema / first ten observations'),code(heads),code("for name,v in bindings['files'].items():\n assert frames[name].columns.is_unique\n assert not frames[name].duplicated(v['key']).any()\nprint('All exact saved outputs reopened with keys/schema/hash verified')"),md('## Qualification gate\nTask29 StatusB：人工QA前不建立全市候選；S2的實體識別受阻不是成功合併。'),code("display(read('unit62b_full_city_construction_gate.json'))\nassert not read('unit62b_full_city_construction_gate.json')['full_city_constructed']")]
 write(PROCESS,pcells)
 cells=[md(f"# Background\n- **Author**: {AUTHORS}\n- **Created At**: 2026-12-02\n- **Research Motivation and Context (why are we interested in the findings?)：** 原6.2A僅有幾何代理，本次取得同快照PBF檢查Node–Way能否支持路口候選。精確資料為 `data/processed/unit62b_intersection_pilot/` 三份CSV；[資料文件](../{DOC})／[處理Notebook](../{PROCESS})。原Chapter6主線保持。\n- **Main Findings and Takeaways：** 同快照、40322 Way與道路口徑一致；24里1369普通拓樸候選、188不確定。INT-S2受阻；StatusB需要人工QA，未建全市候選。\n- **Future Direction：** 審閱24個無簽核QA案例；不自動進6.3，不核准新Finding。"),md('# Load packages here'),code(BOOT),md('# Load input data here and please finish all the data manipulation here.'),code(heads),md('# Summary statistics for all used variables\n包括三表全部使用數值／類別；原ID及Boolean不取均值，類別top10百分比採全部非缺失分母。缺失計數與blocked NA分開。'),code(summary),md('### The actual analysis starts below')]
 sections=[
 ('Student Authorization',"display(read('unit62b_student_authorization.json'))",'本次明示驗收6.2／6.2A，正式進度74%；教授／全組未確認。','01-source-structure.png'),
 ('Unit6.2A Findings and Limitations',"display(frames['pilot_intersection_features.csv'][['village_id','GEO_P1','physical_intersection_confirmed_count']])",'原1553幾何代理與303高度衝突保留；原Pending是歷史狀態，不覆寫。',None),
 ('Historical PBF Acquisition',"display(read('historical_pbf_source_manifest.json'))",'289603818bytes；官方歷史md5回覆404；本地SHA非官方checksum。',None),
 ('Snapshot Consistency',"display(read('snapshot_consistency_review.json'))",'Header與SHP README精確同時，40322 Way及類別一致；長度差僅浮點尺度。','02-road-length.png'),
 ('Isolated Execution Environment',"env=read('osm_topology_environment_manifest.json');display({k:v for k,v in env.items() if not k.startswith('original_environment_fingerprint')})",'只在隔離env安裝osmium及5項直接／傳遞依賴；原DSSI環境未改。',None),
 ('PBF–SHP Road Harmonization',"display(table('road_class_harmonization_registry.csv'))",'原15類資格及六major保持；沒有為路口計數改道路分類。',None),
 ('Historical Road Network Reconstruction',"display(read('pbf_structure_audit.json')['counts']);display(read('road_topology_integrity.json'))",'區域為完整Way的保守bbox抽取，節點／路段數不是臺北全市路口普查；簡化所有原edge恰保留一次。','14-real-simplification.png'),
 ('Topological Intersection Definition',"display(read('intersection_definition_registry_v2_0.json'))",'同一無向原Node pair只計一次；普通形狀／degree2不是路口，重複與平行分支限制保留。','04-node-branch.png'),
 ('Grade Separation',"display(read('geometry_topology_comparison_summary.json'))",'缺標籤不證明地面，橋頭連接保留；303衝突中277無近位置拓樸節點、25不確定、1普通附近節點不證明原全部Way連通。','05-grade-policy.png'),
 ('Complex Intersection Consolidation',"display(read('intersection_method_registry.json'))",'INT-S2-D10與D20均Blocked；距離不等於同一實體路口。','09-consolidation-gate.png'),
 ('Roundabout and Ramp Treatment',"display(table('roundabout_component_diagnostics.csv').head(10))",'標記環狀連通成分只供診斷，不將多入口當多個普通路口；廣義匝道網絡節點與普通分開。',None),
 ('Synthetic Validation',"display(pd.DataFrame(read('intersection_synthetic_tests.json')['cases']))",'24項新人工案例，不沿用舊21項替新方法背書，不是實際accuracy。','03-simplification-concept.png'),
 ('Frozen24-village Pilot',"display(frames['pilot_intersection_features.csv'])",'原ID／選樣完全保持；全部24里，NA與0分開。','06-frozen-pilot.png'),
 ('GEO-P1 versus INT-S1 / INT-S2',"display(table('topology_geometry_reverse_comparison.csv').query('candidate_valid and not GEO_P1_representation_match_0_10m'))",'兩個普通拓樸候選未對應原GEO-P1；原方法不是真值，不能將差異當成辨識準確率。','07-pilot-comparison.png'),
 ('Pilot Visual QA',"display(table('intersection_pilot_human_review.csv'))",'原12個位置／半徑保持，另12個固定問題導向案例；fallback明示，全部人工Pending。','08-geometry-topology.png'),
 ('Full-city Construction Gate',"display(read('unit62b_full_city_construction_gate.json'))",'StatusB：必要學生QA未完成。INT-S1與INT-S2分開判定，不降低門檻。',None),
 ('Village-level Candidate Features',"display(frames['pilot_intersection_features.csv'][['village_id','INT_S1_ordinary_count','INT_S1_density','INT_S1_per_inclusive_road_km','INT_S2_D10_count','INT_S2_D20_count']])",'只有Pilot指標；每km分母為相容inclusive15類道路，不是交通暴露，不是確認實體路口。','11-pilot-types.png'),
 ('Spatial Distribution',"display(read('conditional_stage_status.json'))",'全市路口地圖Not executed，沒有456里NA／0空殼表。',None),
 ('Method Sensitivity',"display(read('intersection_method_registry.json'))",'Pilot普通／特殊／不確定完整；實體整合及全市VB-S2敏感度尚未可執行。','12-boundary-policy.png'),
 ('Environmental Correlations',"print(read('conditional_stage_status.json')['stage15'])",'未建合格全市候選，21配對未執行。沒有事故Outcome相關。',None),
 ('Candidate Design Diagnostics',"print('EXT-I1–I4 rank/VIF/condition: Not executed; original REG-S3 and171 budget unchanged')",'不以Pilot直接推估全市增量資訊或共線性。',None),
 ('Research Adoption Assessment',"display(read('intersection_candidate_adoption_proposal.json'));display(read('supplementary_research_design_proposal.json'))",'J、J/A、J/L只條件式描述候選，未正式採用；延伸問題為事後提案，不併原Holm家族。','13-adoption.png'),
 ('Independent Verification',"v=read('unit62b_independent_verification.json');display({k:v[k] for k in ['passed','failed','protected_files','method','additional_full_raw_scan']})",'獨立原PBF掃描／原生Header解析／NetworkX度數／NumPy路長／配對與公式，未重叫處理Helper自證。',None),
 ('Research Limitations',"display(read('reproducibility.json'));display(read('technical_issue_log.json'))",'尚無地面真值、人工QA與實體整合；相同來源不等於獨立驗證。共享面積、線長分母與來源年份限制保持。',None),
 ('Student Decision Handoff',"display(read('unit62b_student_decision_handoff.json'))",'本輪到人工閘門交付；STOP，6.3仍False，不自動新增6.2C。',None)]
 used=set()
 for i,(title,body,explain,fig) in enumerate(sections,2):
  cells.extend([md(f'## {i}. {title}\n\n{explain}'),code(body)])
  if fig:cells.append(code(f"display(Image(filename=str(OUT/{fig!r})))"));used.add(fig)
  if title=='Pilot Visual QA':
   for k in range(1,7):
    figqa=f'10-qa-{k:02d}.png';cells.append(code(f"display(Image(filename=str(OUT/{figqa!r})))"));used.add(figqa)
 for f in c.read('figure_registry.json')['figures']:
  if f['file'] not in used:cells.extend([md('### 補充視覺核對\n'+f['caption']),code(f"display(Image(filename=str(OUT/{f['file']!r})))")])
 write(MAIN,cells)
 print('Notebooks generated',PROCESS,DOC,MAIN)
if __name__=='__main__':notebooks()
