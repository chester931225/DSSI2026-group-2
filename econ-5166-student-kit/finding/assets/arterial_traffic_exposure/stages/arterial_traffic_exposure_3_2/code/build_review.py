"""Create template-ordered Review notebook from verified saved outputs only."""
from common import *
import nbformat as nb

def main():
 assert not (D/'ATER3_2_Review.ipynb').exists()
 figures=pd.read_csv(D/'figure_registry.csv').figure.tolist()
 names=['village_master_456.csv','numeric_variable_summary.csv','categorical_variable_summary.csv','accident_burden_group_comparison.csv',
  'model_fit_gap_group_comparison.csv','model_specification_registry.csv','q6_village_pair_background_comparison.csv','case_type_feasibility_registry.csv',
  'traffic_accident_comparability_registry.csv','exact_AM_group_comparison.csv','common_quantile_coverage.csv','unresolved_issue_registry.csv']+figures
 save(D/'review_input_pins.json',{'created':now(),'files':[{'path':n,'sha256':sha(D/n),'bytes':(D/n).stat().st_size} for n in names],
  'scope':'New prepared output tables/figures only; no upstream source,GIS,workbook,modelfit or network execution'})
 cells=[nb.v4.new_markdown_cell('''# Background

- **Author**: 研究者署名與個別貢獻待學生確認；Codex協助有限資料工程及技術檢核，不推定原研究作者。
- **Created At**: 2026-12-06
- **Research Motivation and Context (why are we interested in the findings?)：** 連接固定456里都市環境／既有事故與PPML條件平均，以及已封存114里交通活動資格。只讀本單元已準備並雜湊綁定的`data/temp/arterial_traffic_exposure_3_2/village_master_456.csv`及表／圖；[資料文件](README.md)、[字典](integration_data_dictionary.csv)、[來源](source_input_pins.json)及[AM補充來源](source_input_pins_exact_AM_addendum.json)。本輪使用者明示覆蓋一般finding/data/processed位置規則，所有新產物只在獨立temp；不改PROJECT或既有正式成果。
- **Main Findings and Takeaways：** 全456完整，114候選占里數25%，涵蓋15,014／44,212件事故、19,931／58,663受傷觀測人次；候選每里事故平均131.70、其餘342里85.37。候選68里高於、46里低於既有條件平均，不代表交通因果效果。原8組池內Q6里對保留；共享來源不是獨立或真實暴露控制。原A1的07–09事故6,608件已有獨立T24對帳，與T1的06–09事故7,406件分開。車種事故彙整仍NA。
- **Future Direction：** 只供ATER-3.3事前配對設計審查，尚未選6–8里。道路事故空間配對留待ATER4，不能由全里事故除以指定日局部原生動作建立事故率。正式87%，P21 STOP，原Yellow／B及空間／時間Orange保留。

本Notebook從乾淨kernel只讀保存輸出，沒有模型重估、檢定、原始交通解析、GIS疊合或新事故分類。群體是固定母體描述，不估計95%CI或p值。''')]
 cells.append(nb.v4.new_code_cell('''# Load packages
from pathlib import Path
import json, hashlib
import pandas as pd
from IPython.display import display, Image, Markdown
pd.set_option('display.max_columns', 16)
pd.set_option('display.max_rows', 150)
pd.set_option('display.precision', 5)
'''))
 cells.append(nb.v4.new_code_cell('''# Read prepared outputs only; exact path/SHA bindings, no fallback.
project = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'templates').exists())
root = project/'data/temp/arterial_traffic_exposure_3_2'
pins = json.loads((root/'review_input_pins.json').read_text(encoding='utf-8'))
for r in pins['files']:
    data = (root/r['path']).read_bytes()
    assert len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['sha256']
master = pd.read_csv(root/'village_master_456.csv', dtype={'village_id':str, 'district_id':str})
assert len(master)==456 and master.village_id.is_unique and master.updated_114_flag.sum()==114
display(Markdown('**表1：固定456里，前十筆背景觀測（未排名、未篩選案例）**'))
display(master[['village_id','district_name','village_name','RD','MR','JF','observed_accident_count','fitted_conditional_mean','raw_residual','updated_114_flag']].head(10))
'''))
 cells.append(nb.v4.new_code_cell('''# Summary statistics for every numeric variable and categorical top-ten categories.
display(Markdown('**表2：所有數值欄摘要；有效／缺失N、樣本SD、四分位與範圍**'))
display(pd.read_csv(root/'numeric_variable_summary.csv'))
display(Markdown('**表3：類別欄前十類；比例分母是所有非缺失列，非top10小計**'))
categories = pd.read_csv(root/'categorical_variable_summary.csv')
display(categories)
print('完整類別摘要列數：', len(categories), '；完整保存表連結見README。')
'''))
 cells.append(nb.v4.new_markdown_cell('''### The actual analysis starts below

以下只呈現固定群體與原模型的保存結果。原104與更新114重疊，Q資格也重疊，不是獨立樣本。事故、受傷人次、面積比率與等里權重平均分開；受傷人次不等於去重人數，空間負擔不是交通暴露事故率。'''))
 cells.append(nb.v4.new_code_cell('''display(Markdown('**表4：群體合計與等里權重背景，N=456／104／10／114／342**'))
display(pd.read_csv(root/'accident_burden_group_comparison.csv'))
display(Markdown('**表5：原核心C7B-Y1-JF，沒有新增fit**'))
display(pd.read_csv(root/'model_specification_registry.csv')[['model_id','sample','period','area','RD_plus5_percent','MR_plus10pp_percent','JF_plus1_percent','refits']])
display(Markdown('**表6：樣本內描述性差異，不是異常顯著性或預測能力**'))
display(pd.read_csv(root/'model_fit_gap_group_comparison.csv'))
display(Markdown('**表7：既有07–09事故來源，不能與T1=06–09混用**'))
display(pd.read_csv(root/'exact_AM_group_comparison.csv'))
'''))
 cells.append(nb.v4.new_code_cell('''display(Markdown('**表8：全部8組池內Q6里對，原順序，未排名**'))
peers=pd.read_csv(root/'q6_village_pair_background_comparison.csv')
display(peers[['name_a','name_b','a_RD','b_RD','a_observed_accident_count','b_observed_accident_count','a_fitted_conditional_mean','b_fitted_conditional_mean','a_observed_to_fitted_ratio','b_observed_to_fitted_ratio']])
display(Markdown('**表9：事故與交通代理比較資格；全里／全年與局部／指定日尺度不同**'))
display(pd.read_csv(root/'traffic_accident_comparability_registry.csv')[['traffic_year','native_vehicle_metric','traffic_time_window','temporal_status','space_status','accident_rate_qualified']])
display(Markdown('**表10：四類案例輸入準備，沒有最終配對規則或案例選擇**'))
display(pd.read_csv(root/'case_type_feasibility_registry.csv'))
'''))
 for block in [figures[:5],figures[5:10],figures[10:]]:
  cells.append(nb.v4.new_code_cell('\n'.join(f"display(Image(filename=str(root/{name!r})))" for name in block)))
 cells.append(nb.v4.new_markdown_cell('''**解讀與停止界線：** 114里仍偏向較高道路密度環境，模型差異及事故組成只是背景。全里事故與指定日某車道直進事件不能構成風險分母。Q6只在原精確道路／方向／年度／車種／窗／有序日期範圍比較，40範圍與88lineage不是獨立樣本；Q5共享代理不代表已控制真實暴露。原四個Unit7.6案例均不在114，不能補造交通資格。EI022與EI064D未解機車來源維持警告及unadjusted NA。3.1C沒有保存新的局部加權scalar來源，僅沿用既有2580分層及新端點代理，不增造單一里分數。完整字典、全部表、13圖、處理歷史及驗證見[Completion Report](ATER_3_2_Completion_Report.md)。本輪完成後停止，待研究驗收與另行3.2A封存，不執行3.3。'''))
 doc=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python (DSSI urban crash)','language':'python','name':'dssi-urban-crash'},
    'language_info':{'name':'python'},'task':'ATER-3.2','execution_scope':'Saved prepared output review only'})
 nb.write(doc,D/'ATER3_2_Review.ipynb')
 print('Built Review notebook; not yet executed')

if __name__=='__main__':main()
