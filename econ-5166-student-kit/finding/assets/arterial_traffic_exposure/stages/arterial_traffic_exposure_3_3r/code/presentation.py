"""Saved-result figures/report/Review only; no producers or additional matching."""
from common import *
import os,sys
os.environ['MPLCONFIGDIR']=str(D/'runtime/matplotlib')
from review_tools import finish,polygons,map_ids,summarize,notebook,execute
import matplotlib.pyplot as plt
P=K/'data/temp/arterial_traffic_exposure_3_3'
ORDER=['E0','W14','W28','W56','D14','D28','D56']
def md(z,cols=None):return z[cols].to_markdown(index=False,floatfmt='.4g') if cols else z.to_markdown(index=False,floatfmt='.4g')
def main():
 assert (D/'evidence/CP07.json').exists();assert not (D/'figure_registry.csv').exists()
 sums=load('temporal_by_case_threshold_summary.csv');qp=load('q6_temporal_pair_registry.csv');sc=load('scope_pair_date_compatibility_registry.csv');ar=load('type_A_revised_direct_context_registry.csv')
 cc=load('type_C1_STRICT_13_comparison.csv');dd=load('type_D_STRICT_8_comparison.csv');rank=load('revised_case_display_priority_registry.csv');bs=load('type_B_all_scope_comparison.csv');atr=load('temporal_gate_attrition_summary.csv');sp=load('temporal_scope_span_sensitivity.csv');ex=load('q6_date_only_exclusion_registry.csv');main=sums.loc[sums.case_scenario.eq('MAIN')]
 figs=[]
 def bar(name,title,labels,values,sources,ylabel):
  fig,ax=plt.subplots(figsize=(10,5));ax.bar(labels,values,color='#167ca6');ax.set(ylabel=ylabel);ax.tick_params(axis='x',rotation=35);finish(D,fig,name,title,sources,figs)
 def line(name,title,pivot,sources):
  fig,ax=plt.subplots(figsize=(10,5));pivot.plot(ax=ax,marker='o');ax.set(ylabel='資格計數，非獨立樣本');finish(D,fig,name,title,sources,figs)
 bar('01_date_flow.png','日期核對：原生觀測與已保存星期衝突',['原觀測','星期衝突','無衝突'],[1231,60,1171],'native_scope_date_profiles.csv','觀測範圍列')
 bar('02_temporal_pairs.png','114池內不同來源日期資格（不是新增原Q6）',ORDER,[qp.loc[qp.date_scenario.eq(x)].pair_id.nunique() for x in ORDER],'q6_temporal_pair_registry.csv','不重複里對')
 line('03_date_case_grid.png','日期與原三種案例門檻交叉：B',sums.loc[sums.case_type.eq('B')].pivot(index='date_scenario',columns='case_scenario',values='qualified_pairs').reindex(ORDER),'temporal_by_case_threshold_summary.csv')
 line('04_attrition.png','不同來源資格逐層耗損',atr.pivot(index='layer',columns='date_scenario',values='eligible_pairs').reindex(['SAME_CONTEXT','SEMANTIC','NO_DIRECT_SHARED','POSITIVE_GEOMETRY','DATE_COMPATIBLE']),'temporal_gate_attrition_summary.csv')
 aa=ar.loc[ar.case_scenario.eq('MAIN')];bar('05_A_context_conversion.png','原35組MAIN CONTEXT：新增不同來源機會',ORDER,[int(aa.loc[aa.date_scenario.eq(x),'original_CONTEXT_converted'].sum()) for x in ORDER],'type_A_context_conversion_registry.csv','里對；原A資格不變')
 fig,ax=plt.subplots(figsize=(9,5));z=load('type_B_temporal_case_registry.csv');z=z.loc[z.case_scenario.eq('MAIN')];ax.scatter(z.D_env,z.minimum_actual_scope_m,c=z.date_scenario.map({x:i for i,x in enumerate(ORDER)}),cmap='viridis');ax.set(xlabel='固定D_env',ylabel='實際範圍最小有效長m');finish(D,fig,'06_B_environment_scope.png','MAIN B環境與實際範圍；重複日期情境另列','type_B_temporal_case_registry.csv',figs)
 fig,ax=plt.subplots(figsize=(9,5));zz=bs.loc[bs.case_scenario.eq('MAIN')];ax.scatter(zz.a_value,zz.b_value,alpha=.4);ax.set(xlabel='A端點平均事件／2h',ylabel='B端點平均事件／2h');finish(D,fig,'07_B_actual_proxy.png','不同來源B原生數值；車種／窗逐列分開','type_B_all_scope_comparison.csv',figs)
 line('08_span_sensitivity.png','另加自身與四端點跨度限制（不施於E0）',sp.pivot(index='additional_own_and_four_span_limit',columns='date_scenario',values='qualified_pairs'),'temporal_scope_span_sensitivity.csv')
 bar('09_STRICT_C1_13.png','完整13組STRICT C1：原MAIN列數完整性',cc.original_rank.astype(str).tolist(),cc.MAIN_row_completeness.tolist(),'type_C1_STRICT_13_comparison.csv','MAIN範圍列，非獨立N')
 line('10_C1_C2.png','C1原資格不變；C2為另立探索性設計',main.loc[main.case_type.isin(['C1','C2'])].pivot(index='date_scenario',columns='case_type',values='qualified_pairs').reindex(ORDER),'temporal_by_case_threshold_summary.csv')
 bar('11_STRICT_D_8.png','完整8個STRICT D：MAIN100m與STRICT200m須分開',dd.village_name.tolist(),dd.joint_scope_completeness.tolist(),'type_D_STRICT_8_comparison.csv','原MAIN100m共同邊範圍數')
 master=input_csv(S/'village_master_456.csv');g=polygons(K,master);ids=set(qp.loc[qp.date_scenario.eq('W14'),'village_a'])|set(qp.loc[qp.date_scenario.eq('W14'),'village_b']);fig,ax=plt.subplots(figsize=(8,9));map_ids(ax,g,ids,'W14不同來源候選；非全市代表');finish(D,fig,'12_geographic_opportunity.png','固定114池中的新日期機會','q6_temporal_pair_registry.csv；固定里界',figs)
 counts=[int(sc.C1_exact_shared.sum()),int(sc.C2_partial_shared.sum()),int(sc.distinct_direct_sources.sum()),int((sc.row_only_distinct_sources&~sc.distinct_direct_sources).sum())];bar('13_source_overlap.png','來源依賴：單一區段不共享仍可能整組共享',['精確共享','部分共享','整組不直接共享','單筆不共享但整組共享'],counts,'scope_pair_date_compatibility_registry.csv','全部同情境數值範圍，類別可重疊')
 out('figure_registry.csv',figs)
 temporal=[];e0=set(qp.loc[qp.date_scenario.eq('E0'),'pair_id'])
 for dt in ORDER:
  q=qp.loc[qp.date_scenario.eq(dt)];ids=set(q.village_a)|set(q.village_b);temporal.append({'日期':dt,'里數':len(ids),'里對':len(q),'範圍':int(q.scopes.sum()),'新里對':len(set(q.pair_id)-e0),'E0未保留':len(e0-set(q.pair_id))})
 out('temporal_decision_summary.csv',temporal)
 report=f'''# ATER-3.3R — Traffic Comparability Sensitivity Review

更新：{now()}。有限修訂工程；原114與Q1–Q7不改。Outcome-aware目的性設計，非新盲測。原3.3／3.4完整保留；本輪日期資格不得冒充原Q6。

## 日期資格與耗損

{md(pd.DataFrame(temporal))}

E0先完整重現原8池內里對／36範圍、全市40／88沿用；再比較W與D。政府辦公日型只作代理，未認證所有產業／學校需求。原星期標籤衝突仍保存，新W/D不自動解決；特殊假日／補班另列探索性。天氣、施工、活動未蒐集，標UNKNOWN，不視為正常。

原日期確實排除了{int(ex.date_only_exclusion_at_least_one_scope.sum())}個至少有非日期條件合格範圍的池內里對；其中{int(ex.restored_by_new_dates.sum())}個在新情境取得日期資格。這是來源／幾何層，不等於B環境與交通差異已過。

原Q6判定單位為同里、同道路／年／方向／車種／窗／有序日期群組的全部來源聯集。第一次只判單一數值列產生12個假新增E0範圍，已保存失敗證據；修正後36／8完全重現。數值仍逐原區段比較，不把整組原數平均或挑一筆避開來源共享。

## 固定案例門檻×日期

{md(sums.loc[sums.case_type.eq('B')].pivot(index='date_scenario',columns='case_scenario',values='qualified_pairs').reindex(ORDER).reset_index())}

原A 1／40／477、C1 13／49／72、D 8／19／30皆不變；E0 B 0／0／1。各自環境、模型比、事故差、交通比與每里實際範圍長度沿原門檻。C2另立部分共享設計，不施B交通比，不叫C1或新增原Q6。

{md(main,['date_scenario','case_type','qualified_pairs','qualified_villages','qualified_scopes','A_exact_shared_pairs','A_distinct_pairs','A_partial_pairs','A_context_pairs'])}

A旗標非互斥；同一對可共享也可另有不同來源範圍。CONTEXT本身不能做交通數值差推論。A/B重疊及活動／事故反向結果完整保存，不因不支持直覺刪除。

## 原選樣審查

原全部MAIN A40、C1 49、D19的實際排序均重現。C1先STRICT，再MAIN範圍列數、道路標準化最大差、ID；不是去重情境數。D先STRICT，再MAIN>=100m同車種／跨年共同原邊範圍數，再OFR接近1、絕對殘差、ID；不能只用龍門的OFR合理化，亦不能把188m的MAIN背景說成STRICT200m。

完整13組STRICT C1：

{md(cc,['original_rank','name_a','name_b','D_env','D_max','D_road_max','MAIN_row_completeness','STRICT_row_completeness','original_Plan_A_selected'])}

完整8個STRICT D：

{md(dd,['original_rank','district_name','village_name','observed_accident_count','fitted_conditional_mean','observed_to_fitted_ratio','absolute_residual','joint_scope_completeness','strict_200_joint_scope_completeness'])}

全部實際交通值、7變數差、通過道路變數、日期跨度與未選理由在逐項CSV，不以事故方向排B/C。原Plan A係先光能／雙連、首C1龍泉／古莊，再首不同道路C1朝陽／隆和，再首D龍門；未保存的人工判斷不臆測。

## 使用與限制

端點平均單位為原一般車道直進車種事件／兩小時，不是全里或全年流量；機車不是去重旅次。EI022與EI064D的unadjusted_count_proxy NA維持。原2580個里級局部加權層不與本次端點平均混比。新W/D僅工作規格敏感度，14／28／56天不是已估計交通穩定期；四端點總跨度與各自上下游跨度另外保存。E0不加新日型或跨度規則。

來源：[人事行政總處辦公日曆metadata](https://data.gov.tw/dataset/14718)，2024／2025各一CSV，原bytes及SHA留存；2025使用已公告修訂版。未取其他新研究來源。

圖與Notebook只審閱本包已保存輸出。重現：control→acquire_calendar→calendar_dates→temporal_scopes→revise_cases→selection_audit→presentation→execute_review→verify→seal。完成節點禁止覆寫；獨立副本恢復pins及原兄弟結構。不得重跑前輪producer。技術PASS另見independent_verification，不代表人工作為研究接受。

**3.3R須技術驗證並本地封存後，才由3.4R讀取固定SHA。正式87%，P21 STOP；不做ATER4／5／6、微觀事故、模型、道路擴展或Git寫入。**
'''
 write(D/'ATER_3_3R_Completion_Report.md',report)
 write(D/'README.md','# ATER-3.3R\n先讀Completion Report。日期資格與案例門檻分開；原Q6／Q1–Q7不改。CSV為UTF-8 BOM，JSON清單保留原ID、日期與NA。全部來源pins及原seal綁定；新W/D不是同步／獨立／全年暴露。Review只讀保存結果；重建在獨立副本。正式87%，P21 STOP。\n')
 tables=['temporal_decision_summary.csv','temporal_by_case_threshold_summary.csv','type_C1_STRICT_13_comparison.csv','type_D_STRICT_8_comparison.csv','revised_case_display_priority_registry.csv']
 summarize(D,[(n,load(n)) for n in tables]);notebook(D,K,'ATER3_3R_Review.ipynb',tables,figs,'E0原結果重現；日期與來源資格敏感度另列，不改原案例門檻。全部13C1／8D及原排序保留。')
 print('3.3R presentation created',len(figs))
if __name__=='__main__':
 if '--execute' in sys.argv:save(D/'evidence/notebook_execution.json',execute(D,'ATER3_3R_Review.ipynb'))
 else:main()
