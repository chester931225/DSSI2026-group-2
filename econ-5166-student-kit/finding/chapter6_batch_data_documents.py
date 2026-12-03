"""Generate documentation of the independent, already saved topology layer. Fit0."""
import nbformat as nb
from chapter6_batch_control import *
from chapter6_batch_data import SUPP,CAND

def build():
    b=read(OUT/'analysis_input_bindings.json')
    init="""from pathlib import Path
import hashlib, json
import pandas as pd
from IPython.display import display
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'templates').is_dir())
def load_bound(rel,expected):
    p=ROOT/rel
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected, rel
    return pd.read_csv(p,dtype={'village_id':str})
"""
    summary="""display(layer.head(10))
numeric=layer.select_dtypes('number')
stats=numeric.describe(percentiles=[.25,.5,.75]).T.rename(columns={'std':'SD_ddof1','count':'N'})
stats['missing']=numeric.isna().sum();display(stats)
for col in ['village_id','district_name','standard_village_name']:
    counts=layer[col].value_counts(dropna=True);den=int(layer[col].notna().sum())
    print(col,'nonmissing N=',den,'missing=',int(layer[col].isna().sum()))
    display(pd.DataFrame({'count':counts.head(10),'percent_all_nonmissing':100*counts.head(10)/den}))
"""
    assertions="""assert len(layer)==456 and layer.village_id.is_unique
assert (layer.compatible_road_length_km>0).all() and (layer.fixed_area_km2>0).all()
import numpy as np
np.testing.assert_allclose(layer.osm_junction_node_density,layer.J_VB1/layer.fixed_area_km2,rtol=1e-12)
np.testing.assert_allclose(layer.osm_junction_nodes_per_road_km,layer.J_VB1/layer.compatible_road_length_km,rtol=1e-12)
np.testing.assert_allclose(layer.osm_junction_nodes_per_road_km_JU_sensitivity,(layer.J_VB1+layer.U_VB1)/layer.compatible_road_length_km,rtol=1e-12)
assert layer.J_VB1.sum()==24448 and layer.U_VB1.sum()==2046
print('456 keyed rows; numerator/area/inclusive-L identities passed. Research fits=0.')
"""
    mapping=read(OUT/'topology_formal_adoption_registry.json')['mapping']
    processing=[nb.v4.new_markdown_cell(f"""# README
- Author: 詹明翰、謝子詮、曾翊涵；Codex 協助實作；個別人工工作待確認。
- Created At: 2026-12-03
- Last Modified At: 2026-12-03
- Purpose: 依本次明示採用，將既有候選欄精確改名為獨立 Dataset B 補充層，不改原829欄。
- Input: `{CAND}`；SHA `{b[CAND]}`。
- Output: `{SUPP}`；SHA `{b[SUPP]}`。
- Documentation: [補充層文件](../processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb)。
原INT-S1分類、VB-S1、原inclusive道路線長及固定面積保持。沒有PBF解析、GIS建置或模型擬合。
"""),nb.v4.new_code_cell(init),nb.v4.new_code_cell(f"""source=load_bound({CAND!r},{b[CAND]!r})
mapping={mapping!r}
columns=['village_id','district_name','standard_village_name','fixed_area_km2','compatible_road_length_km','J_VB1','U_VB1',*mapping]
expected=source[columns].rename(columns=mapping)
target=ROOT/{SUPP!r}
if not target.exists():
    target.parent.mkdir(parents=True,exist_ok=True)
    expected.to_csv(target,index=False)
layer=load_bound({SUPP!r},{b[SUPP]!r})
pd.testing.assert_frame_equal(expected,layer,check_dtype=False,rtol=1e-13)
print('Saved file reopened and compared to exact source columns; original candidate preserved.')
"""),nb.v4.new_code_cell(summary),nb.v4.new_code_cell(assertions),
    nb.v4.new_markdown_cell('## Handoff\n此獨立層已正式採用為有限補充用途；不代表實體路口真值、交通暴露或因果控制。真實 Outcome 模型須先通過本輪高維人工測試閘門。')]
    docs=[nb.v4.new_markdown_cell(f"""# Data Description
- Author: 詹明翰、謝子詮、曾翊涵；Codex 協助；人工分工未代認定。
- Date first created: 2026-12-03
- Background: 原6.2B候選依本輪指示正式採用，獨立 Dataset B 補充層。
- Unit of observation: 固定臺北市456行政里，village_id唯一。
- Sample period: 原2025-01-01歷史OSM快照；不是兩年不同路網或交通流量。
- Known issues: 拓樸Node不是實體路口；J排除U/R/Q；U集中、來源標籤及有限QA限制保持；L為inclusive，與原effective道路分母不同。
- Definition for each variable: village_id／區里名為鍵及名稱；fixed_area_km2固定幾何面積；compatible_road_length_km原相容inclusive線聯集km；J_VB1普通節點、U_VB1不確定節點；count=J，density=J/A，perkm=J/L，JU sensitivity=(J+U)/L。
- Data path: `{SUPP}`
- Source data: `{CAND}`，原檔完整保持。
- Processing code: [處理Notebook](../../code/prepare_chapter6_topology_supplementary_layer.ipynb)
- Role: 有限補充，J/L優先；J/A描述與replacement；J原量僅描述。
- Verification status: 逐欄read-back、唯一鍵、456里與公式核對；非模型或人工驗收。
- SHA-256: `{b[SUPP]}`
- Downstream analysis input: `{SUPP}`
"""),nb.v4.new_code_cell(init),nb.v4.new_markdown_cell('## Change for Your Own Data\n本文件只讀精確保存檔，SHA不符即停止，不選最新檔或備用路徑。'),nb.v4.new_code_cell(f"layer=load_bound({SUPP!r},{b[SUPP]!r})"),nb.v4.new_markdown_cell('## Summary / Sample / Summary Stats\n數值SD為ddof1；類別top10百分比分母為全部非缺失。'),nb.v4.new_code_cell(summary),nb.v4.new_markdown_cell('## Assertions'),nb.v4.new_code_cell(assertions)]
    for rel,cells in [('data/code/prepare_chapter6_topology_supplementary_layer.ipynb',processing),('data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb',docs)]:
        notebook=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'}})
        nb.write(notebook,ROOT/rel)
    print('Two data documents generated, no fits')
if __name__=='__main__':build()
