"""Versioned scientific notebooks and complete isolated candidate schema."""
from pathlib import Path
import json
import pandas as pd,numpy as np,nbformat as nb
import unit62b_city_control as c
MAIN='finding/taipei_historical_osm_topology_intersection_full_city.ipynb'
PROCESS='data/code/prepare_unit62b_city_candidates.ipynb'
DOC='data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb'
FILES=['candidate_taipei_village_junction_features.csv','candidate_taipei_village_junction_specifications.csv','candidate_topological_junction_nodes.csv','regional_node_assignment_ledger.csv','junction_node_village_allocations.csv','intersection_pilot_human_review_v3.csv']
AUTHOR='詹明翰、謝子詮、曾翊涵；Codex協助本輪程式、統計、圖與技術驗證；個別人工作業及教授／全組驗收未確認'
def md(s):return nb.v4.new_markdown_cell(s)
def code(s):return nb.v4.new_code_cell(s)
def meaning(col):
 names={'village_id':'原固定10碼行政里CPTVID，唯一字串鍵','district_name':'原固定里之行政區名','standard_village_name':'原標準里名，完整保持','fixed_area_km2':'原EPSG3826 geometry.area/1e6；km²，不修幾何','node_id':'原OSM Node ID；一個ID一筆，非物理路口ID','physical_branch_count':'不同原無向鄰接NodeID數；同pair不同Way不倍增','candidate_type':'沿原INT-S1互斥普通／uncertain／ramp／roundabout類別','candidate_valid':'原分類是否ordinary；不是實體真值認證','connected_way_ids':'原相連完整Way ID JSON陣列','neighbor_node_ids':'原鄰接Node ID JSON陣列','uncertainty_reason':'原不確定理由可多重|分隔；非U類NA表示不適用，不作觀測缺失推定','covered_village_ids':'原固定polygon covers命中里ID JSON陣列','spatial_assignment':'原exact contains/covers資格類別，未snap／buffer','weight':'合法VB-S1／S2配對權重；同Node同boundary合計1','boundary':'VB1唯一里內／VB2另含合法共界1/k；面積重疊不分配','specification':'只四個凍結規格INT-S1-J/JU-VB1/VB2','node_count':'相應規格普通J或J+U節點數；VB2是加權節點數','node_density':'node_count／原固定area km²','nodes_per_road_km':'node_count／相容inclusive PBF路長km；L0留NA','uncertainty_share':'相應boundary U/(J+U)，分母0留NA；非誤判率','compatible_road_length_km':'已驗收pbf_inclusive_m/1000，原15類完整Way聯集inclusive長度','compatible_effective_road_length_km':'已驗收pbf_effective_m/1000，扣共界線段後長度','compatible_inclusive_road_density':'相容inclusive L／固定A；只與同L的J/L有ID=IR×RD恆等式','original_effective_road_length_km':'原已核准SHP扣共界路長km；不覆寫','original_inclusive_road_length_km':'原已核准SHP inclusive路長km；不覆寫','population_density':'原平均月設籍人口／固定面積；非交通暴露','elderly_ratio':'原65歲以上person-month／全人口person-month','children_ratio':'原0–14歲person-month／全人口person-month','osm_road_density':'原已核准effective道路km／固定km²；與inclusive相容候選RD分開','osm_major_road_ratio':'原六major有效路長／原全道路有效路長；fraction','observed_signal_location_density':'原觀測號誌位置／固定km²；非路口真值','crosswalk_area_ratio':'原觀測行穿聯集面積／固定A；非行人流','formal_feature_adoption':'正式變數採用旗標，本輪False','candidate_measurement_valid':'固定快取與配對契約下已建值；不保證實體真值','uncertain_node_present':'該里U>0，非自動刪樣旗標','candidate_value_state':'已建候選真實zero／positive；無法量測NA不填0','source_snapshot':'原OSM來源觀測快照，不是本輪查核日期','source_pbf_sha256':'原歷史PBF精確SHA，不重下載／解析','method_version':'INT-S1精確命名2.1；原分類演算法不變','primary_boundary':'主要VB-S1，另保留VB-S2敏感度','in_original_city':'原polygon至少一個covers命中；市域外／孔洞False不計全市','scope_note':'區域快取與原市域範圍區分；非全市缺失里數','x_m':'原Node EPSG3826東向座標（m）','y_m':'原Node EPSG3826北向座標（m）'}
 if col in names:return names[col]
 if col in ['J','U','R','Q'] or col.startswith(('J_VB','U_VB','R_VB','Q_VB','JU_VB')):return '原分類 '+col+' 節點計數／加權計數；J普通、U不確定、R匝道、Q圓環入口，JU=J+U；VB為分配政策'
 if 'uncertainty_share' in col:return '相應boundary之U/(J+U)，分母0留NA；非已知錯誤率'
 if 'JU_density' in col:return '相應boundary (J+U)/固定A，節點/km²'
 if 'JU_per_road' in col:return '相應boundary (J+U)/相容inclusive L，節點/km'
 if col=='osm_junction_node_count_candidate':return '主要VB-S1普通J節點數，正式採用False'
 if col=='osm_junction_node_density_candidate':return '主要VB-S1 J/固定A，節點/km²，共面積分母限制'
 if col=='osm_junction_nodes_per_road_km_candidate':return '主要VB-S1 J/相容inclusive道路km'
 if col=='osm_uncertain_junction_node_count_candidate':return '主要VB-S1 U節點數，不視為錯誤數'
 if col=='osm_ramp_junction_node_count_candidate':return '主要VB-S1匝道網絡R節點數，不納J/JU'
 if col=='osm_roundabout_entry_node_count_candidate':return '主要VB-S1圓環入口Q節點數，不當獨立實體圓環數'
 if col.endswith('_m'):return '已驗收道路相容清冊之'+col+'（m）；原effective/inclusive與差異各自保持'
 if 'relative_difference' in col:return '原已驗收相容路長相對差；非本輪重算路長'
 return '原始來源或有限QA／方法／品質中繼欄 '+col+'；保持原字串／JSON／旗標，不作新增正式環境構念'
def build():
 specs=[]
 for name in FILES:
  f=pd.read_csv(c.DATA/name);cols=[]
  for col in f:
   category=not pd.api.types.is_numeric_dtype(f[col]) or pd.api.types.is_bool_dtype(f[col]) or col.endswith('_id') or col.endswith('_ids')
   cols.append(dict(name=col,definition=meaning(col),dtype=str(f[col].dtype),summary_role='categorical' if category else 'numeric',unit='m' if col.endswith('_m') else 'km2' if col=='fixed_area_km2' else 'km' if col.endswith('_km') else 'fraction' if 'share' in col or 'ratio' in col else 'ID/category' if category else 'count/diagnostic; see definition',missing_count=int(f[col].isna().sum()),NA_policy='Undefined ratios with denominator0 remainNA; qualified node count0 remains0; ordinary non-U uncertainty_reason NA is not-applicable. QA metadataNA not promoted to false evidence.',source='Pinned original topology, accepted length table, original fixed polygons and actual explicit QA acceptance'))
  keys=['village_id'] if name==FILES[0] else ['specification','village_id'] if name==FILES[1] else ['node_id'] if name in [FILES[2],FILES[3]] else ['node_id','village_id','boundary'] if name==FILES[4] else ['original_qa_case_id']
  assert not f.duplicated(keys).any();specs.append(dict(path=(c.DATA/name).relative_to(c.ROOT).as_posix(),rows=len(f),columns=len(f.columns),keys=keys,sha256=c.sha(c.DATA/name),role='Isolated candidate / topology allocation / bounded QA; formal adoptionFalse',variables=cols,producer='data/code/unit62b_city_candidates.py',processing_notebook=PROCESS,documentation=DOC))
 schema=dict(datasets=specs,formal_registry_modified=False,original_formal_data_modified=False,physical_ground_truth=False);c.save('candidate_schema.json',schema);(c.DATA/'candidate_schema.json').write_bytes((c.OUT/'candidate_schema.json').read_bytes())
 bindings={s['path']:s['sha256'] for s in specs}
 for p in c.OUT.iterdir():
  if p.suffix in ['.json','.csv','.png'] and not p.name.startswith('checkpoint') and p.name not in ['unit62b_city_checkpoint.json','notebook_execution_city.json','notebook_input_bindings_city.json','delivery_manifest_city.json','delivery_seal_city.json','unit62b_city_acceptance_review.json','PROJECT_city_update_validation.json','git_final_state_city.json','visual_review_city.json']:bindings[p.relative_to(c.ROOT).as_posix()]=c.sha(p)
 setup="""from pathlib import Path
import json,hashlib,platform
import pandas as pd,numpy as np
from IPython.display import display,Image,Markdown
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'PROJECT.md').exists())
pd.set_option('display.max_colwidth',100)
"""+'BINDINGS='+repr(bindings)+'\nASSET='+repr(c.OUT.relative_to(c.ROOT).as_posix())+"""
def checked(path):
 p=ROOT/path
 assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==BINDINGS[path],path
 return p
def saved(name):return json.loads(checked(ASSET+'/'+name).read_text(encoding='utf8'))
def results(name):return pd.read_csv(checked(ASSET+'/'+name))
print({'Python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'mode':'A; clean review of saved real results, no new calculations or fits'})
"""
 load="""frames={}
for spec in saved('candidate_schema.json')['datasets']:
 f=pd.read_csv(checked(spec['path']),dtype={v['name']:str for v in spec['variables'] if v['name'].endswith('_id')})
 assert f.shape==(spec['rows'],spec['columns']) and list(f)==[v['name'] for v in spec['variables']]
 assert not f.duplicated(spec['keys']).any()
 frames[Path(spec['path']).name]=f
 display(Markdown('**'+spec['path']+'** — '+str(f.shape)))
 display(f.head(10))
"""
 stats="""numeric=[];categorical=[]
for spec in saved('candidate_schema.json')['datasets']:
 f=frames[Path(spec['path']).name]
 for v in spec['variables']:
  s=f[v['name']];base={'dataset':Path(spec['path']).name,'variable':v['name'],'N':int(s.notna().sum()),'Missing':int(s.isna().sum())}
  if v['summary_role']=='numeric':
   q=s.quantile([.25,.5,.75],interpolation='linear')
   numeric.append(dict(base,Mean=s.mean(),Min=s.min(),P25=q.iloc[0],Median=q.iloc[1],P75=q.iloc[2],Max=s.max(),SD_ddof1=s.std(ddof=1)))
  else:
   counts=s.value_counts(dropna=True).head(10)
   if counts.empty:categorical.append(dict(base,category='(no nonmissing category)',count=0,percent_nonmissing=np.nan))
   for category,n in counts.items():categorical.append(dict(base,category=str(category),count=int(n),percent_nonmissing=float(100*n/s.notna().sum())))
display(pd.DataFrame(numeric));display(pd.DataFrame(categorical))
print('Every used saved column summarized; IDs/Boolean categorical; category top10 denominator=all nonmissing; SD ddof1; linear quantile. No iid inference.')
"""
 refs='\n'.join(f"- `{s['path']}`：{s['rows']}×{s['columns']}；keys={s['keys']}；SHA `{s['sha256']}`。" for s in specs)
 def write(path,cells):nb.write(nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'dssi-urban-crash','display_name':'DSSI Urban Crash','language':'python'},'language_info':{'name':'python'},'unit62b_city':{'gate':'A','formal_feature_adoption':False,'research_fit_calls':0}}),c.ROOT/path)
 processing=[md(f'# README\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-02\n- **Last Modified At**: 2026-12-02\n\n## What does this file do?\n\n使用已驗收原Node配對與相容路長，建立限定四規格候選。實際生產程式 `data/code/unit62b_city_candidates.py` 已執行；乾淨review只重開saved-file，不再跑原PBF／GIS／Pilot。\n\n## What does this file take?\n\n原 `data/temp/unit62b/regional_junction_diagnostics.csv`、`data/processed/unit62b_intersection_pilot/road_length_compatibility.csv`、原Association七個環境欄與區碼（不讀事故Outcome）、實際新8案接受。原拓樸來源文件 `prepare_unit62b_osm_topology_intersections.ipynb` 保持不變，精確輸入SHA見preflight。\n\n## What does this file save?\n\n{refs}\n\n共用文件：`{DOC}`。原A/B/C／Association不寫入。'),code(setup),md('## Source binding and production audit'),code("display(saved('workspace_preflight_city.json')['fixed_inputs'])\ndisplay(saved('candidate_construction_execution.json'))"),md('## Read back all actual saved outputs'),code(load),md('## Assertions'),code("assert len(frames['candidate_taipei_village_junction_features.csv'])==456\nassert len(frames['candidate_taipei_village_junction_specifications.csv'])==1824\nassert frames['intersection_pilot_human_review_v3.csv'].student_review_completed.all()\nassert not frames['candidate_taipei_village_junction_features.csv'].formal_feature_adoption.any()\nprint('All serialized keys/shapes/hashes verified; no processing repeated in this review.')"),md('## Scope and stop\n\nGateA允許候選與X-only診斷，不是正式變數採用。新8案有限QA已接受，不是實體真值。原分類、原15道路與inclusive/effective分母分開。6.3與補充事故模型未授權。')]
 write(PROCESS,processing)
 docs=[md(f'# Data Description\n\n- Author: {AUTHOR}\n- Date first created: 20261202\n- Background: GateA後隔離候選建置；先前StatusB交付原樣保存。\n- Unit of observation: 主表village、四規格village×spec、原Node、區域配對ledger、Node×village×boundary allocation及QA case，分別列keys。\n- Sample period: OSM2025-01-01T21:21:00Z；環境來源時點沿原各欄，非同時交通暴露。\n- Known issues: 原標籤／高度／通行與罕見類型未觀測限制保持；非實體路口真值、非全里VKT；不確定比例非誤判率。\n- Definition for each variable: 下方逐欄schema完整展示單位、來源、缺失／零政策；原effective與相容inclusive L分開。\n- Data path / SHA-256:\n\n{refs}\n\n- Source data: pinned原Node快取、原相容路長、固定里界、原七環境欄及QA v2；精確來源SHA見preflight。\n- Processing code: `{PROCESS}`；實際生產程式 `data/code/unit62b_city_candidates.py`。\n- Role: isolated candidate/quality audit；formal_feature_adoption=False。\n- Verification status: 六表saved-file與獨立polygon/count/ratio核對完成；不是人工最終採用。\n- Downstream analysis input: 與上列每個Data path相同，不選glob或latest版本。'),code(setup),md('## Change for Your Own Data'),code(load),md('## Summary / Definition for each variable'),code("for s in saved('candidate_schema.json')['datasets']:\n display(Markdown('### '+s['path']))\n display(pd.DataFrame(s['variables']))"),md('## Sample\n\n各表上方均展示實際前十筆；fullcity不是原極端24里Pilot。'),md('## Summary Stats'),code(stats),md('## Assertions'),code("assert set(frames['candidate_taipei_village_junction_specifications.csv'].specification)==set(['INT-S1-J-VB1','INT-S1-J-VB2','INT-S1-JU-VB1','INT-S1-JU-VB2'])\nassert len(frames['candidate_topological_junction_nodes.csv'])==27364\ndisplay(saved('road_denominator_compatibility_review.json'))\nprint('Saved-file review complete; raw sources/classification/Pilot not reprocessed.')")]
 write(DOC,docs)
 cells=[md(f'# 1. Research Background\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-02\n- **Research Motivation and Context (why are we interested in the findings?)：** 實際接受新8案後，依原Task17執行四規格候選、21環境配對及EXT設計資格。精確六個processed輸入如下，[共用文件](../{DOC})逐欄定義；不使用事故Outcome。\n\n{refs}\n\n- **Main Findings and Takeaways：** 全456里：J24448、U2046、R723、Q147；U/(J+U)=7.7225%，前10里占全U24.44%。J與JU每公里排序相關0.966449；本快取未觀測合法共界，VB1=VB2。J/A×RD r=.861256／EXT-I1 maxVIF7.7408；J/L×RD r=.471454／EXT-I2 maxVIF2.9904。優先條件式J/L，密度以有限replacement比較，J原量描述。\n- **Future Direction：** 候選及正式採用分開；新4次補充fit僅提案、授權0，原171不改。人工審閱後再決定採用及另授權原6.3，交付即STOP。'),md('## Load Packages'),code(setup),md('## Read exact processed data / first ten observations'),code(load),md('## Summary Statistics — every used saved field'),code(stats),md('The actual analysis starts below')]
 sections=[('Phase 1 Accepted Results','workspace_preflight_city.json'),('Student Authorization','unit62b_supplemental_student_acceptance.json'),('Checkpoint Recovery','candidate_construction_execution.json'),('Sixteen Accepted QA Cases',None),('Eight Supplemental QA Results Accepted',None),('Supplemental Node Location Verification',None),('Fallback Target Verification',None),('Boundary Evidence',None),('Revised INT-S1 Contract','junction_candidate_feature_registry.json'),('INT-S2 Deferral',None),('Full-city Construction Gate','unit62b_full_city_construction_gate_v3.json'),('Full-city Candidate Features',None),('Measurement Uncertainty','junction_uncertainty_concentration.json'),('Definition Sensitivity',None),('Boundary Sensitivity',None),('Environmental Correlations',None),('EXT-I1–I4 Diagnostics','junction_candidate_design_diagnostics.json'),('Candidate Adoption Assessment','junction_candidate_adoption_proposal.json'),('Independent Verification','unit62b_city_independent_verification.json'),('Research Limitations',None),('Student Decision Handoff','unit62b_final_student_decision_handoff.json')]
 figures=c.read('city_figure_registry.json');mapping={'Full-city Candidate Features':[0,1,2,13],'Measurement Uncertainty':[3,4,7,8,9],'Definition Sensitivity':[5,10],'Boundary Sensitivity':[6],'Environmental Correlations':[11],'EXT-I1–I4 Diagnostics':[12]}
 for number,(title,name) in enumerate(sections,2):
  cells.append(md(f'## {number}. {title}'))
  if name:cells.append(code(f'display(saved({name!r}))'))
  if title in ['Sixteen Accepted QA Cases','Eight Supplemental QA Results Accepted']:cells.append(code("display(frames['intersection_pilot_human_review_v3.csv'])"))
  if title=='Supplemental Node Location Verification':cells.append(md('OLD01／08／10原中心與指定Node距離9.659704／21.129741／33.657174m；不以附近Node證實原中心，分類不改。前一續篇精確圖／CSV保留不重跑。'))
  if title=='Fallback Target Verification':cells.append(md('四類固定稀有目標仍未觀測真實實例；fallback不是目標。學生已接受此限制。新area=yes及面積重疊人工測試不是實體真值，area:highway-only未獨立驗證，不擴張方法。'))
  if title=='Boundary Evidence':cells.append(md('NEW11距界0.175526424m，唯一里6300800036，VB-S1=VB-S2權重1。全市另經原polygon獨立covered_by核對，沒有近界snap。'))
  if title=='INT-S2 Deferral':cells.append(md('INT-S2-D10/D20與實體路口整合Deferred；舊Blocked證據保留。不搜尋新距離／聚類／整合規則。'))
  for item in {'Full-city Candidate Features':['junction_city_classification.csv','junction_descriptive_statistics.csv','junction_district_summary.csv','junction_spatial_assignment_diagnostics.csv'],'Measurement Uncertainty':['junction_uncertainty_top10_count.csv','junction_uncertainty_top10_share.csv','junction_uncertainty_reasons.csv'],'Definition Sensitivity':['junction_definition_sensitivity.csv'],'Boundary Sensitivity':['junction_boundary_sensitivity.csv'],'Environmental Correlations':['junction_environmental_correlations.csv'],'EXT-I1–I4 Diagnostics':['junction_candidate_vif.csv','junction_within_district_variation.csv']}.get(title,[]):cells.append(code(f'display(results({item!r}))'))
  for index in mapping.get(title,[]):cells.append(code(f"display(Image(filename=str(checked({figures[index]['path']!r}))))"))
  if title=='Candidate Adoption Assessment':cells.append(code("display(saved('junction_supplementary_model_proposal.json'))"))
  if title=='Research Limitations':cells.append(md('OSM拓樸節點非獨立實體路口；U不是錯誤數，J/JU非嚴格真值界限。全市唯一總量與典型里平均／密度不同；原24極端Pilot不外推。共面積、巢狀L、完整道路與通行／高度標籤有限，號誌／行穿不是獨立真值。VB差0是當前原座標快取結果，非邊界不重要。X滿秩、VIF合格不保證非線性估計存在或空間推論可靠。原區碼dummy reference保持；修正最初中文名參照後只重做35個X投影，實際70、最終unique35，非事故fit。原主模型／171預算不變。ModeA，FullModeB／跨機器未驗證。'))
  if title=='Student Decision Handoff':cells.append(md('**STOP。** 新24案有限QA已接受；全市最終技術與正式變數採用仍Pending。新4補充fit僅提案、授權0。6.2C／6.3–6.5／車流VKT未授權，Git寫入0，正式進度74%。'))
 write(MAIN,cells);c.save('notebook_input_bindings_city.json',dict(bindings=bindings,notebooks=[PROCESS,DOC,MAIN],no_production_recalculations_in_review=True));print('Built3 new scientific notebooks; complete6-table schema')
if __name__=='__main__':build()
