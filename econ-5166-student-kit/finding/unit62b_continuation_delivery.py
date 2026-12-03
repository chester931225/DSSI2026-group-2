"""Build review notebooks and schemas from actual saved continuation evidence."""
import json,sys
from pathlib import Path
import pandas as pd,nbformat as nb
import unit62b_continuation_control as c
AUTHOR='詹明翰、謝子詮、曾翊涵；Codex 協助本輪程式、圖資查核與文件，個別人工作業及教授／全組驗收未確認'
FILES=['qa_center_node_location_audit.csv','qa_fallback_target_verification.csv','qa_boundary_assignment_review.csv','unit62b_supplemental_qa_results.csv','intersection_pilot_human_review_v2.csv']
DOC='data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb'
PROCESS='data/code/prepare_unit62b_continuation_qa.ipynb'
MAIN='finding/taipei_historical_osm_topology_intersection_continuation.ipynb'
def md(s):return nb.v4.new_markdown_cell(s)
def code(s):return nb.v4.new_code_cell(s)
def table(frame):
 def esc(x):return str(x).replace('|','／').replace('\n',' ')
 return '| '+' | '.join(map(esc,frame.columns))+' |\n| '+' | '.join(['---']*len(frame.columns))+' |\n'+'\n'.join('| '+' | '.join(map(esc,row))+' |' for row in frame.itertuples(index=False,name=None))
def definition(col):
 exact={'case_id':'本次有限 QA 案號，與歷史 case_id 精確銜接','original_qa_case_id':'原24案 QA 唯一案號；新版本不覆寫原清冊','center_node_distance_m':'原幾何 QA 中心至指定原 Node 的 EPSG3826 直線距離，不代表同一實體','nearest_village_boundary_distance_m':'指定原 Node 至全部原固定里界之最短距離；不加buffer','same_original_location_numeric_precision':'距離≤1e-7m 的數值精度對應旗標，不是另選的空間容許距離','original_location_result':'原幾何中心是否存在 degree≥3 拓樸節點；不以附近 Node 替代','physical_branch_count':'不同原鄰接 Node ID 之無向分支數；同 pair 多Way不重複','matching_real_case_count':'固定原區域快取內符合原稀有目標的實例數，不是全臺普查','strict_interior_village_ids':'contains 命中里ID的JSON陣列','intersecting_village_ids':'covers／intersects 命中里ID的JSON陣列','VB_S1_assignment':'唯一嚴格里內ID:權重JSON；未配對空字典','VB_S2_assignment':'合法唯一里內或共同邊界1/k之ID:權重JSON；面積重疊不分配','VB_S2_weight_sum':'本節點VB-S2合法分配權重和，無合法配對0','student_supplemental_approval':'新補充結果實際學生接受旗標；本輪全False','student_review_completed':'僅本次明示接受的16個原案True','formal_feature_adoption':'候選正式採用旗標；本次False'}
 if col in exact:return exact[col]
 if col.endswith('_x_m') or col.endswith('_y_m') or col in ['x_m','y_m','node_x_m','node_y_m']:return '原始EPSG3826平面座標（m），保持來源位置；不吸附或修幾何'
 if col.endswith('_id') or col.endswith('_ids'):return '原Node／Way／里或幾何點識別鍵（依欄名）；多值以JSON或分隔字串保存，不作連續量'
 if col.endswith('_count') or col.endswith('_N'):return '指定快取／配對範圍內的記錄或條件計數；不等於全市實體路口數'
 if 'distance' in col:return '原固定座標之距離（m）；查核用，不修改方法或分類'
 if 'approval' in col or 'student' in col or 'review' in col:return '學生核准或有限審查狀態的逐案溯源欄；技術查核不代替學生接受'
 return '逐案 '+col+' 技術／方法／品質中繼資料；精確原值見對應補充JSON與生產程式，不作實質環境變數'
def build():
 schemas=[]
 for name in FILES:
  f=pd.read_csv(c.DATA/name);cols=[]
  for col in f:
   categorical=not pd.api.types.is_numeric_dtype(f[col]) or pd.api.types.is_bool_dtype(f[col]) or 'id' in col.lower() or col.endswith('_N')
   unit='m' if col.endswith('_m') else 'weight' if col=='VB_S2_weight_sum' else 'identifier/category' if categorical else 'count/diagnostic'
   cols.append(dict(name=col,definition=definition(col),unit=unit,dtype=str(f[col].dtype),summary_role='categorical' if categorical else 'numeric',missing_count=int(f[col].isna().sum()),NA_policy='NA = absent/not applicable/unapproved classification or unspecified source metadata; never coerce to0. Empty JSON containers are observed empty sets. See column definition.',source='Saved continuation QA; unchanged phase1 original full-Way cache / exact original polygons / explicit authorization'))
  key='original_qa_case_id' if name.startswith('intersection_pilot') else 'case_id';assert f[key].is_unique
  schemas.append(dict(path=(c.DATA/name).relative_to(c.ROOT).as_posix(),sha256=c.sha(c.DATA/name),rows=len(f),columns=len(f.columns),key=key,role='Isolated finite QA review, not456-village feature data',producer='data/code/unit62b_continuation_qa.py',processing_notebook=PROCESS,documentation=DOC,variables=cols))
 c.save('continuation_qa_schema.json',dict(datasets=schemas,substantive_new_features=0,original_formal_data_modified=False))
 (c.DATA/'continuation_qa_schema.json').write_bytes((c.OUT/'continuation_qa_schema.json').read_bytes())
 # Explicit named bindings for every dataset and every saved JSON/PNG used below.
 inputs={r['path']:r['sha256'] for r in schemas}
 jsonnames=['unit62b_phase1_student_review.json','unit62b_continuation_student_authorization.json','workspace_preflight_continuation.json','intersection_definition_registry_v2_1.json','intersection_method_deferral.json','unit62b_full_city_construction_gate_v2.json','conditional_stage_status.json','junction_candidate_adoption_proposal.json','junction_supplementary_model_proposal.json','unit62b_continuation_independent_verification.json','unit62b_continuation_negative_tests.json','unit62b_final_student_decision_handoff.json','supplemental_focused_policy_tests.json','supplemental_qa_execution.json','continuation_qa_schema.json']
 for name in jsonnames:inputs[(c.OUT/name).relative_to(c.ROOT).as_posix()]=c.sha(c.OUT/name)
 for r in c.read('supplemental_visual_qa_registry.json'):inputs[r['path']]=r['sha256']
 setup="""from pathlib import Path
import json,hashlib,platform
import pandas as pd,numpy as np
from IPython.display import display,Image,Markdown
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'PROJECT.md').exists())
pd.set_option('display.max_colwidth',110)
"""+'BINDINGS='+repr(inputs)+'\nASSET='+repr(c.OUT.relative_to(c.ROOT).as_posix())+"""
def checked(path):
 p=ROOT/path
 assert p.is_file(),path
 assert hashlib.sha256(p.read_bytes()).hexdigest()==BINDINGS[path],path
 return p
def saved(name):return json.loads(checked(ASSET+'/'+name).read_text(encoding='utf8'))
print({'Python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'mode':'A; read saved evidence only'})
"""
 load="frames={}\nfor spec in saved('continuation_qa_schema.json')['datasets']:\n frame=pd.read_csv(checked(spec['path']),dtype={v['name']:str for v in spec['variables'] if v['summary_role']=='categorical' and ('id' in v['name'].lower())})\n assert len(frame)==spec['rows'] and list(frame)==[v['name'] for v in spec['variables']]\n assert frame[spec['key']].is_unique\n frames[Path(spec['path']).name]=frame\n display(Markdown('**'+spec['path']+'** — '+str(frame.shape)))\n display(frame.head(10))"
 stats="""numeric=[];categorical=[]
for spec in saved('continuation_qa_schema.json')['datasets']:
 f=frames[Path(spec['path']).name]
 for v in spec['variables']:
  s=f[v['name']];base={'dataset':Path(spec['path']).name,'variable':v['name'],'N':int(s.notna().sum()),'Missing':int(s.isna().sum())}
  if v['summary_role']=='numeric':
   q=s.quantile([.25,.5,.75],interpolation='linear')
   numeric.append(dict(base,Mean=s.mean(),Min=s.min(),P25=q.iloc[0],Median=q.iloc[1],P75=q.iloc[2],Max=s.max(),SD_ddof1=s.std(ddof=1)))
  else:
   counts=s.value_counts(dropna=True).head(10)
   if counts.empty:categorical.append(dict(base,category='(no nonmissing category)',count=0,percent_nonmissing=np.nan))
   for value,n in counts.items():categorical.append(dict(base,category=str(value),count=int(n),percent_nonmissing=float(100*n/s.notna().sum())))
display(pd.DataFrame(numeric));display(pd.DataFrame(categorical))
print('All saved columns summarized; ID and Boolean fields categorical; top10 percentages use all nonmissing denominator; no hypothesis test.')
"""
 def docwrite(path,cells):
  n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'dssi-urban-crash','display_name':'DSSI Urban Crash','language':'python'},'language_info':{'name':'python'},'unit62b_continuation':{'status':'StatusB pending new8 human review','source_recomputation_this_review':False}});nb.write(n,c.ROOT/path)
 datarefs='\n'.join(f"- `{r['path']}`：{r['rows']}列×{r['columns']}欄；key=`{r['key']}`；SHA `{r['sha256']}`。" for r in schemas)
 processing=[md(f'# README\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-02\n- **Last Modified At**: 2026-12-02\n\n## What does this file do?\n\n僅8案續作、版本化24案學生清冊；實際生產程式 `data/code/unit62b_continuation_qa.py` 已執行一次。這份乾淨review重開已保存資料，不重跑原已驗收24里Pilot、PBF或GIS。新程式的失敗初次排序階段修正後完成，不是重做原研究。\n\n## What does this file take?\n\n原 `data/temp/unit62b/regional_ways.jsonl`、graph/junction快取與原固定里界；精確SHA見下面preflight。原始快取來源／文件見未改的 `prepare_unit62b_osm_topology_intersections.ipynb`。\n\n## What does this file save?\n\n{datarefs}\n\n共用文件：`{DOC}`。本review不再次寫資料。'),code(setup),md('## Verified Inputs and Processing Evidence'),code("display(saved('workspace_preflight_continuation.json')['fixed_inputs'])\ndisplay(saved('supplemental_qa_execution.json'))"),md('## Read back actual saved outputs'),code(load),md('## Output Assertions / QA'),code("for name,f in frames.items():\n print(name,len(f),len(f.columns))\nassert not frames['unit62b_supplemental_qa_results.csv'].student_supplemental_approval.any()\nassert frames['intersection_pilot_human_review_v2.csv'].student_review_completed.sum()==16\ndisplay(saved('supplemental_focused_policy_tests.json'))"),md('## Scope and Stop\n\n全市建置未授權執行，無456列空殼。原GIS／PBF不重算，正式資料與變數不改。精確生產程式與saved-file輸出共同構成可重現紀錄；跨機器FullModeB未驗證。')]
 docwrite(PROCESS,processing)
 documentation=[md(f'# Data Description\n\n- Author: {AUTHOR}\n- Date first created: 20261202\n- Background: 第一階段驗收後8案有限QA與24案版本化決策清冊。\n- Unit of observation: 每筆QA案件或固定目標查詢；不是行政里。\n- Sample period: 原OSM快照2025-01-01T21:21:00Z；查核日期2026-12-02，兩者不同。\n- Known issues: 四稀有目標未觀測、有限圖資非實體真值、三原中心與指定Node不同位置、8案實際學生接受Pending。\n- Definition for each variable: 下列逐檔schema展示每欄定義、單位、缺失／零與來源；ID／Boolean按類別摘要。\n- Data path / SHA-256:\n\n{datarefs}\n\n- Source data: 未改的原PBF-extracted完整Way快取、graph／junction快取、`data/raw/G97_A_CAVLGE_P.shp`、原24案清冊與本次明示核准。\n- Processing code: `{PROCESS}`；實際生產程式 `data/code/unit62b_continuation_qa.py`。\n- Role: isolated QA review；非主要統計模型輸入。\n- Verification status: saved bytes、schema、keys已核對；條件性全市／環境／模型數值未執行。\n- Downstream analysis input: 與上列Data path完全相同；僅本次續篇。'),code(setup),md('## Change for Your Own Data\n\n此處已改為五個明確輸出與SHA，不自動選glob或較新資料。'),code(load),md('## Summary / Definition for each variable'),code("for spec in saved('continuation_qa_schema.json')['datasets']:\n display(Markdown('### '+spec['path']))\n display(pd.DataFrame(spec['variables']))"),md('## Sample\n\n上方各檔展示實際前十筆，少於十筆全列。'),md('## Summary Stats'),code(stats),md('## Assertions'),code("assert set(frames['unit62b_supplemental_qa_results.csv'].case_id)==set(['OLD-01','OLD-03','OLD-04','OLD-08','OLD-10','NEW-09','NEW-11','NEW-12'])\nassert frames['intersection_pilot_human_review_v2.csv'].student_review_completed.sum()==16\nassert len(frames['qa_center_node_location_audit.csv'])==3\nassert (frames['qa_fallback_target_verification.csv'].matching_real_case_count==0).all()\nprint('Saved data checks passed; human review remains Pending.')")]
 docwrite(DOC,documentation)
 sections=[('Phase 1 Accepted Results','unit62b_phase1_student_review.json'),('Student Authorization','unit62b_continuation_student_authorization.json'),('Checkpoint Recovery','workspace_preflight_continuation.json'),('Sixteen Accepted QA Cases',None),('Eight Pending QA Cases',None),('Supplemental Node Location Verification',None),('Fallback Target Verification',None),('Boundary Evidence',None),('Revised INT-S1 Contract','intersection_definition_registry_v2_1.json'),('INT-S2 Deferral','intersection_method_deferral.json'),('Full-city Construction Gate','unit62b_full_city_construction_gate_v2.json'),('Full-city Candidate Features','conditional_stage_status.json'),('Measurement Uncertainty',None),('Definition Sensitivity',None),('Boundary Sensitivity',None),('Environmental Correlations',None),('EXT-I1–I4 Diagnostics',None),('Candidate Adoption Assessment','junction_candidate_adoption_proposal.json'),('Independent Verification','unit62b_continuation_independent_verification.json'),('Research Limitations',None),('Student Decision Handoff','unit62b_final_student_decision_handoff.json')]
 cells=[md(f'# 1. Research Background\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-02\n- **Research Motivation and Context (why are we interested in the findings?)：** 接續原Checkpoint17，補足8案圖資／方法證據；精確輸入是下列五份隔離QA表，[資料文件](../{DOC})列全欄定義，禁止把查核輸出直接當環境變數。\n\n{datarefs}\n\n- **Main Findings and Takeaways：** 原16案有限學生QA已核准；8案補查完成但學生接受Pending。三中心／Node距離9.659704／21.129741／33.657174m；四稀有目標未觀測。NEW11距界0.175526424m、唯一里6300800036、VB1=VB2權重1。StatusB，全市候選及相關／EXT未執行。\n- **Future Direction：** 學生審閱8案後再判全市資格；不自動開始6.3，不正式採用新變數。'),md('## Load Packages'),code(setup),md('## Exact processed input binding and first ten observations'),code(load),md('## Summary Statistics — all used saved fields'),code(stats),md('The actual analysis starts below')]
 for i,(title,j) in enumerate(sections,2):
  cells.append(md(f'## {i}. {title}'))
  if j:cells.append(code(f'display(saved({j!r}))'))
  if title=='Sixteen Accepted QA Cases':cells.append(code("display(frames['intersection_pilot_human_review_v2.csv'].loc[frames['intersection_pilot_human_review_v2.csv'].student_review_completed])"))
  if title=='Eight Pending QA Cases':cells.append(code("display(frames['unit62b_supplemental_qa_results.csv'])"))
  cases={'Supplemental Node Location Verification':['OLD-01','OLD-08','OLD-10'],'Fallback Target Verification':['OLD-03','OLD-04','NEW-09','NEW-12'],'Boundary Evidence':['NEW-11']}.get(title,[])
  if cases:
   filename={'Supplemental Node Location Verification':FILES[0],'Fallback Target Verification':FILES[1],'Boundary Evidence':FILES[2]}[title];cells.append(code(f'display(frames[{filename!r}])'))
   for case in cases:cells.append(code(f"display(Image(filename=str(checked(ASSET+'/QA-{case}.png'))))"))
  if title in ['Measurement Uncertainty','Definition Sensitivity','Boundary Sensitivity','Environmental Correlations','EXT-I1–I4 Diagnostics']:
   cells.append(md('**Not executed — Task17 Status B。** 新8案尚未實際學生接受，無全456里候選資料，不產生全市數值／地圖／21相關或X-only投影。原24里極端選樣不能替代全市結論。'))
  if title=='Candidate Adoption Assessment':cells.append(code("display(saved('junction_supplementary_model_proposal.json'))"))
  if title=='Research Limitations':cells.append(md('OSM 道路拓樸交會節點不是獨立實體路口。既有node/way tags缺漏、通行、高度／匝道／圓環表示仍有限制。四稀有目標未觀測；新2項人工規則測試不能當真實驗證，area:highway-only處理不宣稱已驗證。幾何中心與附近Node不等位。原相容inclusive道路L與原effective L分開；ID=IR×RD須同口徑，不得同放三個對數。J+U不是物理路口嚴格上界，U/(J+U)不是錯誤率。ModeA本機，FullModeB／跨機器未驗證。'))
  if title=='Student Decision Handoff':cells.append(md('**STOP。** 原研究契約6H／11比較／7主模型及171預算、正式進度74%保持。無事故Outcome關聯、擬合、分群、正式變數採用或Git寫入。學生先審閱8案，再決定是否具備條件建置資格；教授／全組驗收不推定。'))
 docwrite(MAIN,cells);c.save('notebook_input_bindings_continuation.json',dict(bindings=inputs,notebooks=[PROCESS,DOC,MAIN],raw_reprocessing_this_review=False))
 print('Built3 continuation notebooks and5-dataset schema')
if __name__=='__main__':build()
