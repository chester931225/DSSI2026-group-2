"""CP12/13. Cards contain saved values and testable questions, never micro-level findings."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3'
STATUS='PROPOSED_PENDING_STUDENT_ACCEPTANCE'
QUESTIONS={'A':('都市環境與條件平均相近但整里事故負擔不同，哪些道路／路口背景可能支持或限制宏觀解釋？','若差異位於代理線外、微觀匹配歧義高或其他道路背景不同，不能說共享活動解釋殘差。'),
 'B':('原MAIN環境相近、不同來源原生活動有差異時，局部事故背景能否提供描述性互補？','若日期差／來源範圍／未測支路／車種語意不同，或微觀事故方向相反／無差，不得刪反證或稱交通因果效果。'),
 'C1':('完全共享的道路活動背景下，道路環境差異與局部事故情境如何並列？','只共享列出的原生代理；其他道路與里級背景仍不同，不能當控制全部暴露。'),
 'C2':('部分共享來源能否揭示區段相依與比較設計限制？','來源混合非C1；依賴不能靠不同站號或部分不共享消除。'),
 'D':('接近保存條件平均且資料較完整的里，能否作描述性參考？','樣本內小殘差不是低風險或安全地區，不能代表全市。')}
def md(z,cols):return z[cols].to_markdown(index=False,floatfmt='.5g')
def main():
 assert not (D/'evidence/CP12.json').exists();protected_check()
 roles=load('revised_case_role_registry.csv');app=load('revised_case_role_scope_application.csv');ps=load('applied_pair_scope_registry.csv');master=input_csv(P/'village_case_input_114.csv').set_index('village_id');p=input_csv(P/'all_candidate_village_pairs_6441.csv').set_index('pair_id')
 c=input_csv(Q/'type_C1_MAIN_49_comparison.csv');dd=input_csv(Q/'type_D_MAIN_19_comparison.csv');orig=input_csv(P/'candidate_display_priority_registry.csv');nr=input_csv(Q/'revised_case_display_priority_registry.csv');am=input_csv(P/'case_threshold_membership_registry.csv')
 dates=load('revised_case_date_qualification_registry.csv');alternative=[];questions=[];units=[];rolechecks=[]
 for r in roles.to_dict('records'):
  ty=r['case_type'];level=r['case_scenario'];dt=r['date_scenario'];unit=r['unit_id'];ids=unit.split('|');use=app.loc[app.role_id.eq(r['role_id'])];pp=ps.loc[ps.role_id.eq(r['role_id'])]
  if ty=='B':
   candidates=input_csv(Q/'type_B_temporal_case_registry.csv');candidates=candidates.loc[candidates.case_scenario.eq(level)&candidates.date_scenario.eq(dt)].copy();candidates['unit_id']=candidates.pair_id
   priorities=nr.loc[nr.case_type.eq('B')&nr.case_scenario.eq(level)&nr.date_scenario.eq(dt)].set_index('unit_id')['rank'].to_dict();feature='D_env'
  elif ty=='A':
   eligible=set(am.loc[am.scenario.eq(level)&am.A,'pair_id']);candidates=p.loc[p.index.isin(eligible)].reset_index();candidates['unit_id']=candidates.pair_id;priorities=orig.loc[orig.case_type.eq('A')].set_index('unit_id')['rank'].to_dict();feature='D_env'
  elif ty=='C1':
   candidates=c.loc[c.STRICT] if level=='STRICT' else c.copy();candidates=candidates.copy();candidates['unit_id']=candidates.pair_id;priorities=c.set_index('pair_id').original_rank.to_dict();feature='D_env'
  else:
   candidates=dd.loc[dd.STRICT] if level=='STRICT' else dd.copy();candidates=candidates.copy();candidates['unit_id']=candidates.village_id;priorities=dd.set_index('village_id').original_rank.to_dict();feature='absolute_residual'
  chosen=candidates.loc[candidates.unit_id.eq(unit)].iloc[0];other=candidates.loc[~candidates.unit_id.eq(unit)].copy();other['distance_from_selected_feature']=abs(other[feature]-chosen[feature]);other['original_or_revised_rank']=other.unit_id.map(priorities)
  nearest=other.sort_values(['distance_from_selected_feature','original_or_revised_rank','unit_id']).head(3);higher=other.loc[other.original_or_revised_rank.lt(priorities.get(unit,999))]
  for row in pd.concat([nearest,higher]).drop_duplicates('unit_id').to_dict('records'):
   alternative.append({'plan':r['plan'],'role_id':r['role_id'],'case_type':ty,'case_scenario':level,'date_scenario':dt,'selected_unit_id':unit,'selected_rank':priorities.get(unit),'alternative_unit_id':row['unit_id'],'alternative_rank':priorities.get(row['unit_id']),
    'review_feature':feature,'selected_feature_value':chosen[feature],'alternative_feature_value':row[feature],'absolute_feature_distance':row['distance_from_selected_feature'],'among_three_closest':row['unit_id'] in set(nearest.unit_id),'higher_priority_than_selected':priorities.get(row['unit_id'],999)<priorities.get(unit,999),
    'alternative_qualified_same_case_and_date':True,'not_selected_reason':'PlanD explicitly prioritizes existing Xinglong geographic/crossyear context, not global C rank' if r['plan']=='D' and ty=='C1' else 'Frozen package size/role priority; alternative remains qualified, not rejected for accident direction','B_C_outcomes_used_for_rank':False})
  if len(other)<3:alternative.append({'plan':r['plan'],'role_id':r['role_id'],'case_type':ty,'case_scenario':level,'date_scenario':dt,'selected_unit_id':unit,'selected_rank':priorities.get(unit),'alternative_unit_id':'','alternative_rank':None,'available_other_qualified':len(other),'not_selected_reason':'Fewer than3 same-threshold/date alternatives exist; no relaxed candidates invented','B_C_outcomes_used_for_rank':False})
  questions.append({**r,'research_question':QUESTIONS[ty][0],'counterevidence':QUESTIONS[ty][1],'actual_village_observation_rows':len(use),'actual_pair_scopes':len(pp),'roads':sorted(set(use.road_family)),'years':sorted(set(use.calendar_year.astype(str))),'vehicles':sorted(set(use.metric)),'windows':sorted(set(use.window)),'minimum_actual_effective_m':use.effective_length_m.min(),'maximum_actual_effective_m':use.effective_length_m.max(),'original_or_new_rank':priorities.get(unit),'future_finding':'UNTESTED_NOT_PREWRITTEN'})
  rolechecks.append({**r,'selected_qualified_case_gate':True,'actual_scope_length_min_m':use.effective_length_m.min(),'required_length_m':THRESH[level]['length'],'pair_scopes':len(pp),'same_threshold_alternatives_available':len(other),'closest_alternatives_supplied':len(nearest),'source_independence':'NOT_STATISTICAL_INDEPENDENCE'})
  for label,unitdef,denom in [('VILLAGE_BACKGROUND','Village×year or pooled2years','No road accident allocation'),('TRAFFIC_NATIVE','Original logicalpair×direction×year×vehicle×window×ordered dates','Endpoint mean events/2h; not annual exposure'),('FUTURE_MICRO','Unique stable eventID and compatible original road targets, only afterATER4','Unique events kept separate from multiple labels/candidates')]:units.append({'role_id':r['role_id'],'plan':r['plan'],'case_type':ty,'analysis_layer':label,'unit':unitdef,'denominator_limit':denom,'new_micro_results_exist':False})
 out('selected_vs_alternative_candidate_registry.csv',alternative);out('revised_case_research_question_matrix.csv',questions);out('revised_case_analysis_unit_registry.csv',units);out('case_role_qualification_evidence.csv',rolechecks)
 for vid in sorted(set(app.village_id)):
  x=master.loc[vid];use=app.loc[app.village_id.eq(vid)].drop_duplicates(['village_id','observation_id']);ro=roles.loc[roles.unit_id.map(lambda u:vid in u.split('|'))];date=dates.loc[dates.village_id.eq(vid)].drop_duplicates(['village_id','observation_id'])
  body=f'''# {x.district_name}{x.village_name} — Revised Case Card

ID {vid}；{STATUS}。原104={x.original_104_flag}；新增10={x.new_10_flag}；原114內，非新擴站。角色：{ro[['plan','case_type','case_scenario','date_scenario','reason']].to_json(orient='records',force_ascii=False)}。

## 保存環境與整里背景

{pd.DataFrame([{'feature':f,'saved_value':x[f]} for f in ENV+['observed_accident_count','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio']]).to_markdown(index=False)}

Q1–Q7：{[bool(x['updated_Q'+str(i)]) for i in range(1,8)]}。原模型C7B-Y1-JF未重擬合；正殘差不當交通造成／超額風險，樣本內擬合與殘差方向分開。事故是整里背景，不是下列道路事故。

## 實際原生範圍

{md(use,['road_family','calendar_year','metric','direction','window','upstream_count','downstream_count','endpoint_average_proxy','effective_length_m','inclusive_length_m','shared_boundary_length_m','upstream_date','downstream_date','unadjusted_count_proxy','unadjusted_count_status'])}

## 日期及可用性

{md(date,[c for c in ['date_scenario','upstream_profile','downstream_profile','own_up_down_span_days','unresolved_date_conflict'] if c in date])}

以上為同層級端點平均，普通機車為直進事件而非去重車輛；非完整截面、實際監測道路長度或全年暴露。EI022／EI064D原未解來源及unadjusted_count_proxy NA維持。各方案／角色精確範圍以revised_case_role_scope_application.csv為準，不以本卡聯集冒充所有角色都合格；STRICT200m與MAIN100m分開。

## 問題、反證及後續

{chr(10).join(QUESTIONS[t][0]+' '+QUESTIONS[t][1] for t in sorted(set(ro.case_type)))}

日期不是同步觀測，政府辦公日型不證需求、天氣或活動相同。原生ID、SHA、Way／原邊、計數層與共享來源見source_lineage；不宣稱統計獨立。不執行ATER4／5／6，事件schema、精度／grade／車種／穩定事件鍵仍需另行授權核對。正式87%，P21 STOP。
'''
  write(D/'case_cards'/f'{vid}.md',body)
 for unit in sorted(set(roles.loc[roles.case_type.ne('D'),'unit_id'])):
  pair=p.loc[unit];pp=ps.loc[ps.unit_id.eq(unit)].drop_duplicates(['case_type','case_scenario','date_scenario','scope_id']);rr=roles.loc[roles.unit_id.eq(unit)];al=pd.DataFrame(alternative);al=al.loc[al.selected_unit_id.eq(unit)]
  body=f'''# {pair.name_a}／{pair.name_b} — Revised Pair Card

{unit}；{STATUS}。角色：{rr[['plan','case_type','case_scenario','date_scenario','reason']].to_json(orient='records',force_ascii=False)}。

## 固定資格與原背景

D_env={pair.D_env:.8f}，D_max={pair.D_max:.8f}，D_road_max={pair.D_road_max:.8f}；模型均值比{pair.model_mean_ratio:.6f}，事故差{pair.accident_absolute_gap}。B/C排序沒有使用事故差或方向。

{pd.DataFrame([{'feature':f,'a_minus_b':pair[f+'_a_minus_b'],'difference_full456_SD':pair[f+'_city_SD_difference']} for f in ENV]).to_markdown(index=False)}

## 同層級實際比較

{md(pp,['case_type','case_scenario','date_scenario','road_family','year','metric','direction','window','a_value','b_value','traffic_ratio','a_effective_m','b_effective_m','a_endpoint_date_regime','b_endpoint_date_regime','upstream_corresponding_gap_days','downstream_corresponding_gap_days','a_own_span_days','b_own_span_days','four_endpoint_span_days','distinct_direct_sources','C1_exact_shared','C2_partial_shared'])}

原數、兩端上下游值、canonical來源ID、SHA與原邊完整保存在applied_pair_scope_registry及source_lineage。C1相同數值是共享同一觀測的定義，不是兩次獨立測量；B只無直接共享，不能視為統計獨立。W14是修訂敏感度，不能叫原MAIN／原Q6。相同星期及辦公日型不證交通條件完全相同。

## 原順位與替代候選

{al.to_markdown(index=False)}

固定門檻與新日期維度不得混淆。局部長度只用本原區段在各里的有效片段，不加其他路。若活動差與事故差相反仍保留；微觀結果尚不存在。問題與反證見question_matrix，所有假說未驗證；不預寫交通效果。正式87%，P21 STOP。
'''
  write(D/'pair_cards'/f'{unit.replace("|","_")}.md',body)
 checkpoint('CP12',['selected_vs_alternative_candidate_registry.csv','case_role_qualification_evidence.csv','revised_case_research_question_matrix.csv']+[p.relative_to(D).as_posix() for folder in ['case_cards','pair_cards'] for p in sorted((D/folder).glob('*.md'))],'All revised cards and qualified alternatives with actual values saved','RevisedATER4/5/6 contracts only')
 design()
def design():
 common='''所有案例均PROPOSED_PENDING_STUDENT_ACCEPTANCE，須人工作為研究接受及另授權後才執行。原114、Q、模型／原生值／NA保持；不新增道路、站點或全年暴露。不把同日型當同交通需求；不把不同來源當統計獨立。EI022與EI064D限制保留。正式87%，P21 STOP。
'''
 docs={
 'ATER_4_Revised_Spatial_Matching_Design.md':'''# ATER4修訂空間配對設計（未執行）
先在微觀Outcome讀取前核對原事件穩定ID、CRS、座標精度metadata、時間、位置／傷亡分母、事件去重及兩年代碼。現在未讀事件。10／20／30m只作搜索敏感度候選；主要距離TBD，必須依精度與圖資語意另凍結，不能按成功率或事故方向挑。20m不是已核准誤差。
只用角色實際原Node／Way及保存有效／inclusive片段，不以全里事故分派至線；grade、平行、匝道、共界、方向、計數線／路口複合體分開。禁止最近路強派、吸附或造連接。唯一區段／唯一路口、多候選、grade或共界歧義、無相容目標、無效未知互斥分類；穩定事件鍵唯一件數與多標籤／多候選行數分開。未唯一事件不能刪除或補入某路段。全期、同年、同鐘點、可能指定日分表；AM07–09不是T1 06–09，不乘2/3；方向未知不推定。
''',
 'ATER_4_Revised_Vehicle_Semantics_Audit_Design.md':'''# ATER4修訂車種語意設計（未執行）
先核對官方兩年代碼字典、原欄位角色、第一當事人與全部涉及車種來源。穩定事件鍵去重；涉及小型車、普通機車及共同涉及可重疊，不加總當事故總數。第一當事人與全部涉及各自分母，未知／無法映射保留NA／獨立類別。五項現有里級車種事故NA不得以碰撞型態或模型補出。
交通一般車道直進事件與事故涉及車種不是同一觀測單位；機車二段、特殊／調撥／公車車道不併入。源資料整數不自動授予未調整原數資格；EI022／EI064D unadjusted_count_proxy仍NA。此文件只有設計，沒有事件分類。
''',
 'ATER_5_Revised_Case_Analysis_Design.md':'''# ATER5修訂案例分析設計（未執行）
在ATER4通過後，按revised_case_role_scope_application及date_qualification固定角色與同層級端點平均；不混原2580加權層、不另算權重、不跨道路／反向／年份／車種／窗／有序日期無條件合併，不建立單一里流量分數。
A比較整里條件平均落差與局部道路背景，交通不是預設殘差原因；B比較MAIN×W14的不同來源原生事件與局部事故背景，保留反向及無差；C1精確共享道路活動但其他道路未控制；C2若另接受僅作部分來源相依探索；D作樣本內參考不等於安全典型。每角色問題及反證逐列在question_matrix。按日期情境、內部跨度、門檻及空間歧義另作描述敏感度，不能以結果好看挑規格。未取得微觀結果前不寫實證Finding。無新模型、檢定、因果效果、全年暴露事故率。
''',
 'ATER_6_Revised_Integration_Framework.md':'''# ATER6修訂整合架構（未執行）
章節依序保留：456里宏觀環境／事故與保存PPML；原114支持域與Outcome-aware選樣；原生交通指標語意；E0／W／D日期敏感度及原門檻；A/B/C1/D案例、C2可選探索；ATER4後局部道路／路口與車種背景；支持與不支持宏觀解釋的證據；日期／空間／來源／共享依賴敏感性；未取得實際交通暴露、非代表性及資料改善需求。區分殘差方向與絕對樣本內擬合，不說候選整體較差；正殘差不是超額風險或交通因果。缺B原MAIN的歷史、修訂後B與未採方案都保留。不預寫尚未完成ATER4/5的實證結論。
'''}
 for name,body in docs.items():write(D/name,body+'\n'+common)
 issues=[{'issue':i,'status':'UNRESOLVED_OR_LIMITATION','required_next_step':n,'no_current_execution':True} for i,n in [('CASE_ACCEPTANCE','Student chooses original/revised/conservative/geographic plan'),('W14_STABILITY','Accept sensitivity as design, not proven stable traffic'),('CALENDAR_PROXY','Office calendar is not all industries/schools; weather/event UNKNOWN'),('MICRO_PRECISION_DISTANCE','Before Outcomes freeze main distance using original precision metadata'),('VEHICLE_EVENT_SCHEMA','Separately authorize firstparty/allinvolved event review'),('COUNTS_AND_NA','Retain EI022/EI064D warnings and source definitions'),('C2_DEPENDENCE','Optional exploratory only; not selected to avoid mixing partial exposure'),('ORIGINAL_Q6','No rewrite of original8/40/88'),('GEOGRAPHIC_SUPPORT','Limited purposeful corridors, no representative-city claim'),('ACADEMIC_ACCEPTANCE','Technical PASS not student/professor acceptance')]]
 out('unresolved_issue_registry.csv',issues)
 checkpoint('CP13',list(docs)+['unresolved_issue_registry.csv','revised_case_analysis_unit_registry.csv'],'Future spatial/vehicle/case/integration contracts revised; not executed','Final report/figures/Review and independent verification')
if __name__=='__main__':main()
