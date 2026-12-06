"""Twelve decision tables, sixteen answers, saved figures and Review. No micro Findings."""
from common import *
import os,sys
os.environ['MPLCONFIGDIR']=str(D/'runtime/matplotlib')
from review_tools import finish,polygons,map_ids,summarize,notebook,execute
import matplotlib.pyplot as plt
from shapely import wkt
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3'
ORDER=['E0','W14','W28','W56','D14','D28','D56']
def md(df,cols=None):return df[cols].to_markdown(index=False,floatfmt='.5g') if cols else df.to_markdown(index=False,floatfmt='.5g')
def main():
 assert (D/'evidence/CP13.json').exists();assert not (D/'figure_registry.csv').exists();protected_check()
 comp=load('original_and_revised_plan_comparison.csv');members=load('all_plan_membership_registry.csv');app=load('revised_case_role_scope_application.csv');ps=load('applied_pair_scope_registry.csv');role=load('revised_case_research_question_matrix.csv');geo=load('revised_case_segment_geometry_registry.csv');master=input_csv(S/'village_master_456.csv');v=master.set_index('village_id')
 td=input_csv(Q/'temporal_decision_summary.csv');ss=input_csv(Q/'temporal_by_case_threshold_summary.csv');ar=input_csv(Q/'type_A_revised_direct_context_registry.csv');br=input_csv(Q/'type_B_temporal_case_registry.csv');bs=input_csv(Q/'type_B_all_scope_comparison.csv');c=input_csv(Q/'type_C1_STRICT_13_comparison.csv');d=input_csv(Q/'type_D_STRICT_8_comparison.csv');aud=input_csv(Q/'original_case_selection_audit.csv');dep=load('revised_case_source_dependency_registry.csv')
 p=input_csv(P/'all_candidate_village_pairs_6441.csv').set_index('pair_id');profiles=input_csv(Q/'native_scope_date_profiles.csv')
 figs=[];g=polygons(K,master)
 for plan in 'ABCD':
  ids=set(members.loc[members.plan.eq(plan),'village_id']);gg=geo.loc[geo.village_id.isin(ids)];fig,ax=plt.subplots(figsize=(8,9));map_ids(ax,g,ids,'Plan '+plan+' 提案，尚未接受',[wkt.loads(x) for x in gg.effective_geometry_wkt if isinstance(x,str)],True);finish(D,fig,'0'+str('ABCD'.index(plan)+1)+'_plan_'+plan+'.png','修訂Plan '+plan+'：原固定里與保存原邊','revised_plan_'+plan+'.csv；revised_case_segment_geometry_registry.csv',figs)
 def bar(name,title,labels,vals,source,ylab):
  fig,ax=plt.subplots(figsize=(11,5));ax.bar(labels,vals,color='#167ca6');ax.tick_params(axis='x',rotation=35);ax.set(ylabel=ylab);finish(D,fig,name,title,source,figs)
 bar('05_plan_villages.png','四原／討論方案與四修訂方案的唯一里數',comp.plan,comp.distinct_villages,'original_and_revised_plan_comparison.csv','唯一里，非獨立N')
 bar('06_native_sources.png','實際工程來源數；不估統計有效樣本數',comp.plan,comp.native_source_IDs_count,'original_and_revised_plan_comparison.csv','canonical原生來源ID')
 fig,ax=plt.subplots(figsize=(10,5));z=ps.loc[ps.plan.eq('A')&ps.case_type.eq('B')];ax.bar(range(len(z)),z.a_value,label='恆安');ax.bar([i+.35 for i in range(len(z))],z.b_value,width=.35,label='行仁');ax.set_xticks([i+.15 for i in range(len(z))],[m.replace('NATIVE_GENERAL_THROUGH_','')+' '+w for m,w in zip(z.metric,z.window)],rotation=15);ax.set(ylabel='指定日事件／2h，各車種分開');ax.legend();finish(D,fig,'07_actual_B_values.png','主方案B的實際原生端點平均','applied_pair_scope_registry.csv',figs)
 fig,ax=plt.subplots(figsize=(9,5));ax.scatter(ps.upstream_corresponding_gap_days,ps.four_endpoint_span_days,c=ps.case_type.map({'A':0,'B':1,'C1':2}).fillna(3),cmap='viridis',alpha=.5);ax.set(xlabel='對應上游日期差天數',ylabel='四端點總跨度天數');finish(D,fig,'08_date_span.png','對應日期差與區段自身跨度是不同限制','applied_pair_scope_registry.csv',figs)
 counts=[]
 for plan in 'ABCD':
  z=dep.loc[dep.plan.eq(plan)];counts.append(sum(bool(j(x)) for x in z.shared_source))
 bar('09_source_dependence.png','修訂方案仍有直接共享原生來源的里對',list('ABCD'),counts,'revised_case_source_dependency_registry.csv','無序里對')
 matrix=pd.crosstab(members.loc[members.plan.isin(list('ABCD')),'plan'],members.loc[members.plan.isin(list('ABCD')),'case_type']);fig,ax=plt.subplots(figsize=(8,4));ax.imshow(matrix.values,cmap='Blues');ax.set_xticks(range(len(matrix.columns)),matrix.columns);ax.set_yticks(range(len(matrix)),matrix.index);finish(D,fig,'10_role_mix.png','各角色涉及里數；角色重疊不當獨立觀測','all_plan_membership_registry.csv',figs)
 fig,ax=plt.subplots(figsize=(10,5));z=ss.loc[ss.case_scenario.eq('MAIN')&ss.case_type.isin(['B','C2'])].pivot(index='date_scenario',columns='case_type',values='qualified_pairs').reindex(ORDER);z.plot(ax=ax,marker='o');ax.set(ylabel='合格里對；C2探索性未選');finish(D,fig,'11_B_C2_opportunities.png','MAIN B與C2為不同問題，不為湊類型強納','sealed3.3R temporal_by_case_threshold_summary.csv',figs)
 fig,ax=plt.subplots(figsize=(10,5));ax.scatter(comp.native_source_IDs_count,comp.original_directed_edges_count,s=comp.distinct_villages*15)
 for r in comp.to_dict('records'):ax.annotate(r['plan'],(r['native_source_IDs_count'],r['original_directed_edges_count']),fontsize=8)
 ax.set(xlabel='實際原生來源ID數',ylabel='完整原有向邊ID數（非監測路長）');finish(D,fig,'12_engineering_tradeoff.png','方案工程負擔與問題互補；非工時／效益分數','original_and_revised_plan_comparison.csv',figs)
 out('figure_registry.csv',figs)
 # Direct decision tables, not a new ranking or new gate.
 aa=ss.loc[ss.case_scenario.eq('MAIN')&ss.case_type.eq('A')].copy();bt=ss.loc[ss.case_type.eq('B')].pivot(index='date_scenario',columns='case_scenario',values='qualified_pairs').reindex(ORDER).reset_index()
 bz=bs.loc[bs.case_scenario.eq('MAIN')&bs.date_scenario.eq('W14')].copy();bz['name_a']=bz.pair_id.map(p.name_a);bz['name_b']=bz.pair_id.map(p.name_b);bz['D_env']=bz.pair_id.map(p.D_env);bz['D_max']=bz.pair_id.map(p.D_max);bz['a_accidents']=bz.pair_id.map(p.a_observed_accident_count);bz['b_accidents']=bz.pair_id.map(p.b_observed_accident_count)
 seven=[]
 for r in aud.loc[aud.original_Plan_A_selected].to_dict('records'):
  for vid in r['unit_id'].split('|'):
   x=v.loc[vid];seven.append({'village_id':vid,'district':x.district_name,'village':x.village_name,'role':r['case_type'],'original_rank':r['original_rank'],'reason':r['actual_saved_reason'],'Y':x.observed_accident_count,'mu':x.fitted_conditional_mean,'OFR':x.observed_to_fitted_ratio})
 out('original_seven_village_selection_audit.csv',seven)
 primary=members.loc[members.plan.eq('A')];detail=[]
 for r in primary.to_dict('records'):
  use=app.loc[app.plan.eq('A')&app.role_id.eq(r['role_id'])&app.village_id.eq(r['village_id'])];qr=role.loc[role.role_id.eq(r['role_id'])].iloc[0]
  detail.append({**r,'roads':sorted(set(use.road_family)),'actual_role_rank':qr.original_or_new_rank,'question':qr.research_question,'min_actual_m':use.effective_length_m.min(),'max_actual_m':use.effective_length_m.max(),'actual_rows':len(use)})
 out('recommended_plan_A_decision_table.csv',detail)
 decisions=[{'decision':t,'proposal':x,'student_acceptance':'PENDING'} for t,x in [('Recommended7','大同光能／雙連，大安龍泉／古莊／龍門，中山恆安／行仁'),('Sameweekday W14','Accept only as comparability sensitivity; correspondinggap≤14, actualBfourspan14'),('Same-daytype D','Keep sensitivity, no additionalMAIN B beyondW14; not needed forprimary'),('C2','Do not force intoprimary; optionalpartial-sharing design with source dependence'),('RELAXED','Not in revisedA/B/C/D; old民輝／光武 remains discussed/exploratory baseline'),('Originalvsrevised','A gains trueMAIN×W14 distinct-sourceB, loses second originalC1 Chongqing question; originalA still defensible if no newdates accepted'),('Conservative','PlanB E0+STRICT5villages; do not force6'),('Geography','PlanD existing Xinglong crossyear7;4districts, more roads/sources'),('FutureATER4/5/6','Draftcontracts only; exact main spatialdistanceTBD before microOutcomes; authorize separately')]]
 out('student_decision_registry.csv',decisions)
 c2=ss.loc[ss.case_type.eq('C2')].pivot(index='date_scenario',columns='case_scenario',values='qualified_pairs').reindex(ORDER).reset_index()
 actual=app.loc[app.plan.eq('A'),['village_name','road_family','calendar_year','metric','direction','window','upstream_count','downstream_count','endpoint_average_proxy','effective_length_m','upstream_date','downstream_date']]
 out('recommended_actual_traffic_values.csv',actual)
 report=f'''# ATER-3.4R — Revised Case Selection and Micro-level Research Design

更新：{now()}。**建議修訂Plan A七里：大同區光能、雙連；大安區龍泉、古莊、龍門；中山區恆安、行仁。全部為PROPOSED_PENDING_STUDENT_ACCEPTANCE。** 不自動接受原七里或A+。封存3.3R先通過獨立驗證才進入本階段，固定SHA見Protocol／pins。

保留原114與全456、原104／新增10、22道路／104配對／62.647km及Q1–Q7。104個配對不是104個里。這是已知原結果後的Outcome-aware修訂，不是新的盲測或因果識別；不新增來源觀測／道路／事件／模型／權重。原3.3與3.4歷史、閘門、圖表、方案及seal不改。

## Table 1 — 日期相容性

{md(td)}

數量只涵蓋固定114池。原全市Q6 40範圍／88lineage與池內36範圍／8里對不改；新Q6_W/D為另列設計資格，非原Q6增加。E0不加新假日、星期衝突或自身跨度門檻。政府辦公日曆是日型代理，非需求／天氣／學校／產業完全相同的證據；活動施工天氣UNKNOWN，未收集不等於正常。

## Table 2 — MAIN A修訂（旗標可重疊）

{md(aa,['date_scenario','qualified_pairs','A_distinct_pairs','A_exact_shared_pairs','A_partial_pairs','A_context_pairs'])}

原A合格1／40／477未改；原MAIN DIRECT5／CONTEXT35也保留原欄。不同來源、精確共享與部分共享旗標非互斥，不能相加當原A總數。原35組MAIN CONTEXT不同來源轉換0，原5DIRECT另得不同來源0；D14/D28有1對新增部分共享機會，仍非不同來源DIRECT。

## Table 3 — B交叉敏感度

{md(bt)}

日期W14即有兩組MAIN B，W28／W56沒有再增MAIN B；D14／28／56亦未多於兩組。STRICT B仍全部0，RELAXED敏感度不得冒充MAIN。14／28／56天不是實證估計出的穩定期。

## Table 4 — 新MAIN B全部實際範圍

{md(bz,['name_a','name_b','road_family','year','metric','direction','window','D_env','D_max','a_value','b_value','traffic_ratio','a_effective_m','b_effective_m','a_endpoint_date_regime','b_endpoint_date_regime','upstream_corresponding_gap_days','downstream_corresponding_gap_days','a_own_span_days','b_own_span_days','four_endpoint_span_days','a_accidents','b_accidents'])}

恆安／行仁為新MAIN×W14順位1，3個車種×窗範圍；不是四個窗層皆過。中原／復華順位2，僅2025小型車晚峰1範圍。兩對都不直接共享完整同情境日期群組的logicalpair／approach／nativeID／原有向邊，但仍不代表統計獨立。事故背景是全里，沒有道路分配。來源ID／SHA／weekday／daytype逐列在applied_pair_scope_registry及date_qualification，兩端異日保存，不交換端點。

## Table 5 — 原13組STRICT C1全比較

{md(c,['original_rank','name_a','name_b','D_env','D_max','D_road_max','MAIN_row_completeness','STRICT_row_completeness','native_source_count','original_Plan_A_selected'])}

全部七變數差、通過的道路變數、實際車種／窗／方向／日期／交通原值及自身跨度見封存3.3R type_C1_STRICT_13_comparison。C1原13／49／72不變。原排序先STRICT、MAIN範圍列數、D_road_max、ID，不冒稱原排序是獨立情境數。龍泉／古莊首位且資料完整，保留；朝陽／隆和原次位仍合格，修訂A因固定規模由不同問題B替換，並非事故結果不合預期。PlanD按明示地理目的採原順位12興光／興家，前11位及最接近替代者逐項保留，不重寫原排名。

## Table 6 — C2另立探索性設計

{md(c2)}

MAIN E0的16對是**部分共享設計本身**的新增，不是日期放寬成果；W14的33對中另有日期機會，D28達43。C2保留原C道路差及實際長度，不施B比值；不能稱C1、來源獨立或控制暴露。可補充來源相依問題，但本輪主方案已有A/B/C1/D且規模有限，沒有為湊類型納入C2；完整候選及依賴仍可供另行人工選擇。

## Table 7 — 原8個STRICT D全比較

{md(d,['original_rank','district_name','village_name','observed_accident_count','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio','joint_scope_completeness','strict_200_joint_scope_completeness'])}

全部19個MAIN D、固定全456環境分位、實際原生值／共同原邊／跨年雙車種及長度在3.3R完整表。龍門172件／mu172.071／OFR0.999587／絕對差0.071仍首位，但先經來源完整性，不能只以OFR選典型。MAIN有188m背景而STRICT只取>=200m，PlanB嚴格適用範圍另存，不以全里其他道路補長度。小殘差不是安全或低風險認定。

## Table 8 — 原七里選樣審查

{md(pd.DataFrame(seven))}

原實際程式依首MAIN A（DIRECT／STRICT先）、因MAIN B缺席取首C1、再首不同道路C1及首D；全部原排名已重現，未保存人工理由標UNKNOWN。原MAIN A40／DIRECT5、原Q6八對、C1全部13／49、D全部8／19及被跳過候選均保留。A的光能／雙連共享同一承德代理，研究問題是整里落差與道路背景，不是宣稱一里活動較高。

## Table 9 — 全部原／討論／修訂方案

{md(comp,['plan','distinct_villages','roles','types','districts','roads','unique_village_observation_rows','unique_native_observation_contexts','logical_pairs_count','original_directed_edges_count','native_source_IDs_count','endpoint_approaches_count','workbooks_count','minimum_actual_scope_m','exploratory_roles','benefit'])}

原A+七里不是已接受方案，其民輝／光武仍僅原RELAXED E0，未因日期修訂取得MAIN。修訂A用恆安／行仁替換朝陽／隆和，獲不同來源MAIN×W14 B，失去第二條重慶北C1問題。B保留原E0+STRICT五里，可不滿6；C納兩組MAIN B、保留A/D但沒有C1角色，第二B窄至一個晚峰小型車範圍；D納原新增10中的興光／興家跨年情境，增加文山但來源／道路負擔較大。所有原生ID／完整原邊／approach／工作簿／日期實體清單在plan_source_identity_registry，不以計數推算統計有效N、工時或代表性。

## Table 10 — 建議主方案

{md(pd.DataFrame(detail),['case_type','district_name','village_name','roads','case_scenario','date_scenario','actual_role_rank','min_actual_m','max_actual_m','question','reason'])}

**優先建議修訂A；若不接受新的日期可比工作假設，改採B或保留原A。** 不是宣稱新A唯一正確；若研究目的更重地理跨年情境，D有明確互補。所有選定角色最接近至少三個其他合格者（若存在）及全部較高原順位者見selected_vs_alternative_candidate_registry；MAIN B只兩對，故每對只有1個同規格其他候選，不捏造三個或偷放RELAXED。B/C替代比較及排序不含事故／殘差／OFR；差異方向反例保留。

## Table 11 — 主方案實際交通活動值

{md(actual)}

本表是原生一般車道直進事件／兩小時，非全年全里流量。完整sourceID／SHA／原邊、原始0與NA、inclusive／共界、指定日期與日型見source_lineage、date_qualification及角色應用表。原2580局部加權層不混入；EI022／EI064D及unadjusted_count_proxy NA不解除。相同日期也未證同步；AM07–09對全年里級同鐘點背景仍異日／異空間，T1為06–09不乘2/3，五項車種事故背景NA不補。

## Table 12 — 待學生確認

{md(pd.DataFrame(decisions))}

## 十六項研究決策回答

1. 原E0排除140個至少存在非日期條件相容不同來源範圍的里對；148對有這種基礎，其中8原E0合格。這不是140組MAIN B。新規格恢復88對，其餘52仍無新日期資格。
2. W14／W28／W56皆74里對、318範圍，相對原E0各新增66對；沒有因28或56更寬而宣稱額外成效。
3. D14為75對／326範圍，新67對；D28／D56為96對／446範圍，新88對。自身與四端點另加14天敏感度時，D28回到75對，不把此限制偷偷套E0。
4. 88個新日期里對中3對符合原MAIN環境相似門檻，但還須原交通比與實際長度；最終MAIN B為2對。
5. 有：恆安／行仁及中原／復華，均MAIN×W14。完整4數值範圍及失敗窗保留，不當原MAIN或同步獨立流量。
6. 原35MAIN CONTEXT轉為不同來源DIRECT為0；不能因新增Q6日期機會宣稱宏觀落差已得到直接交通比較。
7. MAIN沒有A/B交集；RELAXED W14有4對、D14有5對、D28有9對，僅敏感度。研究價值相交也不是活動解釋殘差或因果證據。
8. 龍泉／古莊原首C1適合共享背景下道路差問題；朝陽／隆和原第二仍合格；興光／興家原順位12適合文山既有跨年地理互補。其他10對完整保留，不能斷言不如已選或不合格。
9. C2提供相依來源問題的探索互補，但不能作C1／B替代；目前不為增加類型納入主方案，若接受須另明示問題與依賴。
10. 龍門仍可作D；原完整性及STRICT／MAIN長度差先於OFR解讀，樣本內參考不是安全認定。
11. 光能／雙連仍保留為唯一原STRICT A；其共享代理讓可解釋範圍更受限，不作其中一里流量較高主張。
12. 龍泉／古莊保留；朝陽／隆和仍合格，但主方案以B替換問題。若重視兩種C1道路，可保留原A而非硬把兩者都加到超規模。
13. 不必為補MAIN B而納民輝／光武；它們只有原RELAXED探索角色，A+只是討論基準。所有原Q6條件與反證保存。
14. 修訂A建議光能、雙連、龍泉、古莊、龍門、恆安、行仁七里，尚待接受。
15. 原A/C1/D順位與新B固定來源／環境順位、問題互補與有限規模共同決定。不是依B/C事故方向挑選；近鄰替代、較高原順位跳過原因、取捨及成本實體清冊皆有保存。
16. 新增限制包括日期可比假設、辦公日型代理、未知天氣活動、跨日期群組來源聯集規則與C2設計差異；原異日／未測支路／非全市代表／非完整暴露限制仍在。MAIN B沒有STRICT資格，不能模糊兩維度。

## 後續契約、重現與驗證

Case Cards11份、Pair Cards5份，按實際角色／年／車種／窗／原方向／有序日期列值；卡片聯集不能替代單一角色適用範圍。ATER4空間／車種與ATER5／6僅更新設計，尚未執行。10／20／30m是搜索候選；主要距離TBD，必須依精度metadata在微觀Outcome前另行凍結，不以成功率挑；事件唯一鍵、多標籤、歧義／無目標／未知互斥統計，禁止最近路強派。第一當事人與全部涉及另核對正式兩年代碼及去重，現有五項NA不補。

重現：control→packages→cards_design→presentation→execute_review→verify→publication→closeout。只讀sealed3.3R與固定原來源，沒有重跑原producer、Notebook或交通解析。新Review只讀本包保存表／圖，乾淨kernel保存輸出。完成檔拒絕覆寫；重建用相同兄弟來源結構的獨立副本。獨立驗證及最後scope supplement逐項記錄，技術PASS不等於學生／教授／全組研究接受。

四階段聯合增量封存只是提案：原3.3／3.4及修訂3.3R／3.4R；原件、初版失敗與完整來源仍本機，HOLD不刪。沒有正式stage副本、Stage／Commit／Push／Pull／fetch／Merge或設定變更。政府來源與©OpenStreetMap contributors／ODbL署名保留，事故彙整／模型／來源陣列仍須逐檔隱私及權利審查，私人Repository不免審。

**完成後停止，等待ChatGPT及學生審查。全部PROPOSED_PENDING_STUDENT_ACCEPTANCE；不進ATER4／5／6、不選已核准最終案例、不新增道路／站點／微觀事件／模型／檢定／MC／Bootstrap／權重／AADT／VKT／全年暴露或事故率。原Yellow／B、空間時間Orange、正式87%，P21 STOP維持。**
'''
 write(D/'ATER_3_4R_Completion_Report.md',report)
 rationale='''# 修訂選擇理由
優先建議PlanA七里：光能／雙連A、恆安／行仁MAIN×W14 B、龍泉／古莊C1、龍門D。以新的不同來源問題替換原朝陽／隆和第二C1，並不判其失敗。選樣規則在packages前固定，B/C依來源與環境／日期順位，不依事故／殘差方向。原A/B/C及A+都列比較；A+的民輝／光武僅RELAXED，不能叫MAIN。保守PlanB五里可接受；交通PlanC兩B但無C1；地理PlanD保留興隆跨年與4區。C2不強納，來源相依設計仍待人工作為研究問題接受。各角色最近合格替代及所有較高原順位跳過原因在selected_vs_alternative_candidate_registry，沒有未保存的人為偏好。全部提案，非最終接受。
'''
 write(D/'revised_case_selection_rationale.md',rationale)
 write(D/'README.md','# ATER-3.4R\n先讀Completion Report十二表與十六答。全部案例待學生接受；建議A7、B5、C7、D7。revised_case_role_scope_application與applied_pair_scope_registry是角色適用範圍，不以其他MAIN背景冒充STRICT。source_input_pins固定sealed3.3R；CSV UTF-8 BOM、清單JSON、NA不補。原始事件未讀、未作GIS配對。四階段Git封存只提案，原來源另保護。正式87%，P21 STOP。\n')
 tables=['original_and_revised_plan_comparison.csv','recommended_plan_A_decision_table.csv','case_role_qualification_evidence.csv','student_decision_registry.csv','recommended_actual_traffic_values.csv']
 summarize(D,[(n,load(n)) for n in tables]);notebook(D,K,'ATER3_4R_Review.ipynb',tables,figs,'建議修訂A七里，但未接受。原A/B/C及A+與四修訂方案完整比較；MAIN×W14 B不冒充原Q6，來源共享／日期限制保持。')
 print('3.4R report12tables/16answers and',len(figs),'figures created')
if __name__=='__main__':
 if '--execute' in sys.argv:save(D/'evidence/notebook_execution.json',execute(D,'ATER3_4R_Review.ipynb'))
 else:main()
