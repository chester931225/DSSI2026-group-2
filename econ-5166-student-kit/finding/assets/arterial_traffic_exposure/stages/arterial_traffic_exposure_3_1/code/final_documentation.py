"""Reconcile final source caveat into documentation and saved-result review."""
from control import *
import nbformat

def main():
 assert not (OUT/'evidence/documentation_final.json').exists()
 caveat='''
### 原保存數值與未調整整數車輛計數的區別

獨立Decimal核對發現114EI022 A方向機車L5:L20有14個非整數原保存值，涉及AM／PM兩個來源ID、8個版本化端點觀測及8個里內分層。原表標籤為機車／輛，但現有解析的基本表註記未直接說明這些值的調整定義；不能聲稱全是未調整人工整數車輛計數，也不能推測係數或改成PCU。見[逐來源](noninteger_native_source_review.csv)。這不是本輪18站年補審的新原始來源；只審既有已解析metadata，18站年576個補審原格本身均為整數。

事前Protocol接受「原生保存數值欄」，沒有事後新增整數閘門或改寫歷史資格。原數值層與原Q計數照留，但受影響資料加明示警告，`unadjusted_count_proxy`對這8個分層留NA。另列[排除這些未解來源的診斷](village_unadjusted_count_eligibility_sensitivity.csv)：456里Q1／Q2／Q3／Q4仍為108／80／108／106，原104仍104／77／104／102，因相關里另有其他合格來源；不能因總數未變就忽略受影響的特定比較。後續若要主張未調整原始機車數，這兩個來源不得直接使用。

另有原小數字串與浮點加總相差7e-14至2.6e-13的純表示差，獨立算術採絕對1e-9容差並逐筆保存，不改任何原值；數值容差不能解除上述計數定義未解。`source_value_caveat.py`僅補來源語意警告及診斷，沒有新增資料、路徑、車種、模型或事後門檻。
'''
 p=OUT/'ATER_3_1_Completion_Report.md';text=p.read_text(encoding='utf-8');text=text.replace('## 5. 行政里彙總與失敗規則',caveat+'\n## 5. 行政里彙總與失敗規則');text=text.replace('→deliver_review.py→execute_notebook.py→verify_review.py','→deliver_review.py→finish_presentation.py→source_value_caveat.py→final_documentation.py→execute_notebook.py final→verify_review.py');text+='\nNotebook首次在sandbox建立標準安全connection檔遇WinError5，其後經自動審查核准以原DSSI本機kernel完成；未停用安全檢查、改ACL、套件或原kernel設定。首次完成的XML核對證據保留，最終驗證補上原小數來源語意及浮點表示差檢查。\n';p.write_text(text,encoding='utf-8')
 p=OUT/'traffic_activity_indicator_methodology.md';p.write_text(p.read_text(encoding='utf-8')+'\n'+caveat,encoding='utf-8')
 p=OUT/'README.md';p.write_text(p.read_text(encoding='utf-8')+'\n重要來源限制：114EI022 A機車原保存小數的未調整車輛數意義未解；8個分層unadjusted_count_proxy留NA，請先讀noninteger_native_source_review.csv及排除診斷。不得只依資格總數判為全部整數車流。\n',encoding='utf-8')
 n=nbformat.read(OUT/'ATER3_1_Review.ipynb',as_version=4);n.cells.insert(-1,nbformat.v4.new_markdown_cell('## 重要來源語意限制\n114EI022 A機車原保存值為非整數，未調整原始車輛數意義未解；事前原生數值資格不因此改寫。8個分層的unadjusted_count_proxy保持NA，不能四捨五入或推測係數。'))
 n.cells.insert(-1,nbformat.v4.new_code_cell("c=pd.read_csv(base/'noninteger_native_source_review.csv')\ndisplay(c[['source_file','window','original_values','status']])\na=pd.read_csv(base/'village_traffic_activity_proxy.csv')\nflag=a.requires_noninteger_source_review\nassert flag.sum()==8 and a.loc[flag,'unadjusted_count_proxy'].isna().all()\nprint({'requires_source_semantics_review':int(flag.sum()),'no_rounding_or_rescaling':True})"));nbformat.write(n,OUT/'ATER3_1_Review.ipynb')
 save('evidence/documentation_final.json',{'created':NOW,'noninteger_warning_in_report_method_notebook':True,'native_frozen_rule_unchanged':True,'prior_notebook_execution_preserved':True})

if __name__=='__main__':main()
