from common5 import *

def main():
 assert (D/'evidence/CP15.json').exists() and not (D/'evidence/CP16.json').exists()
 back=load(D/'final_seven_village_background.csv');gap=load(D/'case_A_accident_gap_decomposition.csv')
 b=load(D/'case_B_traffic_activity_comparison.csv');bb=load(D/'case_B_compatible_accident_background.csv')
 c=load(D/'case_C1_same_day_sensitivity.csv');env=load(D/'case_environment_actual_differences.csv')
 ds=load(D/'case_D_strict_main_scope_comparison.csv');sens=load(D/'case_spatial_sensitivity_analysis.csv')
 dep=load(D/'case_source_dependency_matrix.csv');time=load(D/'case_time_window_analysis.csv')
 obs=load(E4/'accepted_role_traffic_scope_registry.csv');main=load(E4/'accident_spatial_match_registry.csv')
 ti=load(E4/'accident_exact_time_window_registry.csv');veh=load(E4/'accident_event_vehicle_registry.csv')
 eb=ti.merge(veh.drop(columns='source_year'),on=['event_key','village_id'],validate='one_to_one')
 bclock=[]
 for _,r in b.iterrows():
  col='first_party_ordinary_motorcycle' if 'MOTORCYCLE' in r.metric else 'first_party_civilian_small'
  row=dict(year=2025,metric=r.metric,window=r.window,qualification='Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment')
  for label,vid in [('hengan',IDS[2]),('xingren',IDS[3])]:
   z=eb.loc[eb.village_id.eq(vid)&eb.source_year.eq(2025)]
   z=z.loc[z.exact_AM_07_09.eq(True) if r.window=='07-09' else z.exact_PM_17_19.eq(True)]
   row[label+'_all_same_clock']=len(z);row[label+'_first_party_group_true']=int(z[col].eq(True).sum())
   row[label+'_first_party_group_false']=int(z[col].eq(False).sum());row[label+'_first_party_group_unknown']=int(z[col].isna().sum())
  bclock.append(row)
 table(D/'case_B_village_vehicle_clock_background.csv',bclock)
 # Evidence classifications express what actual tables support, not tests or causal conclusions.
 evidence=[
 dict(case_type='A',question='Where is the signed 78-event gap?',observed_result='10m: survey -1, non-endpoint 0, other-road candidates +24, outside +1, ambiguous +54; 20m ambiguous +72, 30m +77. All scenarios sum +78.',evidence_class='SENSITIVITY_DEPENDENT',support='Full-village gap reproduced; spatial allocation unresolved',counterevidence='Selected shared-road conditional difference is -1 at 10m, 0 at 20/30; no reliable road difference established',source='case_A_accident_gap_decomposition.csv',limit='Datum/precision uncertified; unknown direction; shared proxy is not equal all-village traffic'),
 dict(case_type='B',question='Does higher local traffic accompany higher compatible accidents?',observed_result='Three accepted proxies all higher in Hengan. Full-village 2025 AM all-vehicle events 4 vs 15; PM 11 vs 5. 10m same-clock physical candidates: AM 1 vs 0, PM 1 vs 1; at 20/30 all 0 under ambiguous classification.',evidence_class='CONTEXT_ONLY',support='Traffic activity contrast exists in its saved source/date scope',counterevidence='AM whole-village count has opposite direction; physical candidates tied/unstable, not a confirmed traffic-accident association',source='case_B_traffic_activity_comparison.csv; case_B_compatible_accident_background.csv; case_B_village_vehicle_clock_background.csv',limit='W14, only 2025, direction unknown, vehicle PARTIAL, annual vs survey-day'),
 dict(case_type='C1',question='Shared proxy and different environment?',observed_result='Longquan/Guzhuang Y40/102; 2024 only18/47. MR0/0.308827, JF9.539829/6.813713; core MR standardized difference2.894451. Same source does not give equal whole-village exposure.',evidence_class='MIXED_EVIDENCE',support='Environment contrast and same-source identity confirmed; whole-village ordering preserved in 2024-only context',counterevidence='Conditional road candidates sparse and distance-sensitive; other environmental differences remain; not causal isolation',source='case_C1_shared_activity_analysis.csv; case_C1_same_day_sensitivity.csv; case_environment_actual_differences.csv',limit='2025 endpoint lag76 days; 2024-only changes year/sample composition too'),
 dict(case_type='D',question='What does close model fit establish?',observed_result='Y172; saved mu172.071032; MAIN24 traffic observations, STRICT16; physical line unions702.259/513.837m. Total fit is not spatial/vehicle/time fit.',evidence_class='OBSERVED_DESCRIPTIVE',support='Useful sample-in descriptive reference and qualified saved traffic scopes',counterevidence='Direction unknown and conditional road attribution prevent calibrated road-risk comparison',source='case_D_reference_analysis.csv; case_D_actual_traffic_scopes.csv; case_geometric_length_comparison.csv',limit='Not control, not low risk, not out-of-sample validation'),
 dict(case_type='ALL',question='Reliable spatial attribution?',observed_result='755 original operational events; 10/20/30 selected road-or-survey conditional classes33/10/1; ambiguous610/713/738; certified attribution not granted.',evidence_class='UNRESOLVED',support='Conservative candidate inventory and complete accounting are available',counterevidence='No certified primary distance or direct directional road accident comparison',source='case_spatial_sensitivity_analysis.csv',limit='CRS/positional accuracy uncertified; raw SHP service/parallel/grade candidates retained'),
 dict(case_type='ALL',question='Can vehicle and direction be directly aligned?',observed_result='First party official groups interpretable749/755; full involvement incomplete; 755 directions unknown.',evidence_class='UNRESOLVED',support='First-party subgroup counts and known-positive lower bounds retained',counterevidence='Unknown all-party records are not false; physical proximity is not travel direction',source='case_vehicle_accident_analysis.csv; case_direction_qualification_analysis.csv',limit='No fault-party or native lane/action equivalence claim'),
 dict(case_type='ALL',question='Are repeated scopes independent?',observed_result='7 villages, 21 unordered dependency pairs; A and C1 share endpoint proxies; D shares some Peace-East lineage; B different direct sources still share road context.',evidence_class='CONTEXT_ONLY',support='Complementary questions use explicit actual scopes',counterevidence='Rows/year/window/mode are not new independent events or exposures',source='case_source_dependency_matrix.csv',limit='No statistical effective N or independence claim')]
 table(D/'case_evidence_qualification_registry.csv',evidence)
 table(D/'hypothesis_support_and_counterevidence_registry.csv',evidence)
 plt=plots(D);figs=[]
 def figdone(fig,name,title,src):finish(D,fig,name,title,src,figs)
 bnames=back.set_index('village_id').village_name.to_dict()
 fig,axes=plt.subplots(1,3,figsize=(13,4))
 for ax,col in zip(axes,['RD','MR','JF']):back.set_index('village_name')[col].plot.barh(ax=ax);ax.set(xlabel=col,ylabel='行政里')
 figdone(fig,'01_environment_background.png','七里原道路環境：定義及尺度分開','final_seven_village_background.csv')
 fig,ax=plt.subplots(figsize=(10,4));back.set_index('village_name')[['observed_accident_count','fitted_conditional_mean']].plot.bar(ax=ax);ax.set(ylabel='兩年件數／保存條件平均',xlabel='行政里');ax.legend(['觀測事故','原C7B-Y1-JF條件平均'])
 figdone(fig,'02_observed_model_background.png','全里擬合背景不等於道路／時間型態已解釋','final_seven_village_background.csv')
 fig,ax=plt.subplots(figsize=(12,5));gap.pivot(index='spatial_class',columns='radius_m',values='signed_shuanglian_minus_guangneng').plot.barh(ax=ax);ax.axvline(0,color='black',lw=.7);ax.set(xlabel='雙連−光能：帶符號件數；各情境合78',ylabel='條件式互斥分類')
 figdone(fig,'03_A_signed_gap_decomposition.png','A：78件全里差距主要仍在歧義分類','case_A_accident_gap_decomposition.csv')
 fig,axes=plt.subplots(1,3,figsize=(13,4))
 for rad,ax in zip([10,20,30],axes):
  z=gap.loc[gap.radius_m.eq(rad)].set_index('spatial_class')[['guangneng_count','shuanglian_count']]
  z.T.plot.bar(stacked=True,ax=ax,legend=False);ax.set(title=f'{rad}m',ylabel='原事件件數',xlabel='光能／雙連')
 axes[-1].legend(CLASSES,fontsize=6,loc='upper left',bbox_to_anchor=(1,1))
 figdone(fig,'04_A_road_other_ambiguity.png','A：候選共享路段與其他／未知背景分開','case_A_accident_gap_decomposition.csv')
 fig,axes=plt.subplots(1,3,figsize=(12,4))
 for ax,(_,r) in zip(axes,b.iterrows()):
  ax.bar(['恆安','行仁'],[r.hengan_proxy,r.xingren_proxy],color=['#d48c3d','#337a9b']);ax.set(title=('普通機車' if 'MOTORCYCLE' in r.metric else '小型車')+' '+r.window,ylabel='原生端點平均事件／2h')
 figdone(fig,'05_B_three_native_proxies.png','B：只有三個MAIN×W14合格比較範圍','case_B_traffic_activity_comparison.csv')
 bc=pd.DataFrame(bclock)
 fig,axes=plt.subplots(1,3,figsize=(12,4))
 for ax,(_,r) in zip(axes,bc.iterrows()):
  ax.bar(['恆安','行仁'],[r.hengan_first_party_group_true,r.xingren_first_party_group_true]);ax.set(title=('普通機車' if 'MOTORCYCLE' in r.metric else '民用小型')+' '+r.window,ylabel='2025全里同鐘點第一當事人子群件數')
 figdone(fig,'06_B_vehicle_clock_background.png','B：事故官方車種子群背景；非原生直進事件相同分母','case_B_village_vehicle_clock_background.csv')
 fig,ax=plt.subplots(1,2,figsize=(9,4));br=b.loc[b.window.eq('07-09')].iloc[0]
 ax[0].bar(['恆安','行仁'],[br.hengan_proxy,br.xingren_proxy]);ax[0].set(title='指定日小型車代理',ylabel='原生事件／2h')
 ax[1].bar(['恆安','行仁'],[4,15],color='#a95e53');ax[1].set(title='2025全里07–09背景',ylabel='全年同鐘點事故件數')
 figdone(fig,'07_B_background_counterpattern.png','B：全里AM背景與交通代理方向相反；不同尺度不作效果推論','case_B_traffic_activity_comparison.csv; case_B_compatible_accident_background.csv')
 fig,ax=plt.subplots(1,2,figsize=(10,4));cv=env.loc[env.case_type.eq('C1')&env.variable.isin(['RD','MR','JF'])]
 ax[0].barh(cv.variable,cv.standardized_difference);ax[0].set(xlabel='龍泉−古莊／全市SD',ylabel='核心道路變數')
 ax[1].axis('off');ax[1].text(.03,.65,'相同上下游原生來源\n↙　　　　　↘\n龍泉290.466m　古莊254.220m\n\n共享局部事件 ≠ 全里同暴露',fontsize=13)
 figdone(fig,'08_C1_shared_sources_environment.png','C1：原MR差最大；來源共享不構成暴露控制','case_environment_actual_differences.csv; case_C1_shared_activity_analysis.csv')
 fig,axes=plt.subplots(1,3,figsize=(13,4))
 for rad,ax in zip([10,20,30],axes):
  q=c.loc[c.radius_m.eq(rad)&c.analysis_regime.eq('C-FULL')&c.spatial_class.ne('ALL_VILLAGE')].set_index('spatial_class')[['longquan_events','guzhuang_events']]
  q.T.plot.bar(stacked=True,ax=ax,legend=False);ax.set(title=f'{rad}m',ylabel='條件式事件分類',xlabel='龍泉／古莊')
 axes[-1].legend(CLASSES,fontsize=6,loc='upper left',bbox_to_anchor=(1,1))
 figdone(fig,'09_C1_spatial_background.png','C1：古莊全里較多，但空間歧義不能忽略','case_C1_same_day_sensitivity.csv')
 fig,ax=plt.subplots(figsize=(8,4));q=c.loc[c.radius_m.eq(10)&c.spatial_class.eq('ALL_VILLAGE')].set_index('analysis_regime')[['longquan_events','guzhuang_events']];q.plot.bar(ax=ax);ax.set(xlabel='FULL兩年／SAMEDAY僅2024',ylabel='全里事故件數');ax.legend(['龍泉','古莊'])
 figdone(fig,'10_C1_2024_same_day_sensitivity.png','C1：40／102 → 18／47；年度組成同時改變，非日期落差獨立效果','case_C1_same_day_sensitivity.csv')
 dd=load(D/'case_D_actual_traffic_scopes.csv')
 fig,ax=plt.subplots(1,2,figsize=(10,4));ax[0].bar(['MAIN全範圍','其中STRICT'],[len(dd),int(dd.actual_STRICT_at_least_200m.sum())]);ax[0].set(ylabel='保存角色觀測列（非獨立樣本）')
 dd.groupby(['calendar_year','metric','window']).size().unstack().plot.bar(ax=ax[1]);ax[1].set(ylabel='保存來源範圍列',xlabel='年／車種')
 figdone(fig,'11_D_traffic_completeness.png','D：24筆MAIN，僅16筆原STRICT且有效長≥200m','case_D_actual_traffic_scopes.csv')
 fig,axes=plt.subplots(1,2,figsize=(12,4))
 for sc,ax in zip(['MAIN','STRICT_D'],axes):
  ds.loc[ds.geometry_scope.eq(sc)].pivot(index='radius_m',columns='spatial_class',values='event_count').reindex(columns=CLASSES).plot.bar(stacked=True,ax=ax,legend=False)
  ax.set(title=sc+'；方向未知172件',xlabel='條件式半徑m',ylabel='172事件互斥分類')
 axes[-1].legend(CLASSES,fontsize=6,loc='upper left',bbox_to_anchor=(1,1))
 figdone(fig,'12_D_main_strict_spatial.png','D：總量擬合良好不代表各道路／方向已擬合','case_D_strict_main_scope_comparison.csv')
 fig,ax=plt.subplots(figsize=(10,4));q=sens.loc[sens.geometry_scope.eq('MAIN')&sens.spatial_class.isin(CLASSES[:2])].groupby(['village_name','radius_m']).event_count.sum().unstack();q.plot.bar(ax=ax);ax.set(xlabel='行政里',ylabel='選定道路／調查路口條件式分類件數')
 figdone(fig,'13_case_spatial_sensitivity.png','所有距離保留；0為未取得該分類，非真實道路事故0','case_spatial_sensitivity_analysis.csv')
 mat=np.zeros((7,7))
 for _,r in dep.iterrows():i=IDS.index(r.village_a);j=IDS.index(r.village_b);mat[i,j]=mat[j,i]=r.shared_native_ids_count
 fig,ax=plt.subplots(figsize=(7,6));im=ax.imshow(mat,cmap='Blues');ax.set_xticks(range(7),[bnames[x] for x in IDS],rotation=45);ax.set_yticks(range(7),[bnames[x] for x in IDS]);fig.colorbar(im,ax=ax,label='共享原生來源ID數；非有效N')
 figdone(fig,'14_shared_source_dependency.png','七里原生來源依賴；0只指未直接共用此ID層','case_source_dependency_matrix.csv')
 fig,ax=plt.subplots(figsize=(12,5));ax.axis('off')
 rows=[[r['case_type'],r['evidence_class'],r['support'],r['counterevidence']] for r in evidence[:4]]
 tab=ax.table(cellText=rows,colLabels=['案例','證據資格','可支持','反證／限制'],loc='center',cellLoc='left',colWidths=[.06,.19,.36,.39]);tab.auto_set_font_size(False);tab.set_fontsize(7);tab.scale(1,5)
 figdone(fig,'15_case_evidence_matrix.png','四類案例互補，但未建立交通活動與事故的直接關聯','case_evidence_qualification_registry.csv')
 table(D/'figure_registry.csv',figs)
 for row in evidence[:4]:
  write(D/'case_interpretation_cards'/('Case_'+row['case_type']+'.md'),'# Case '+row['case_type']+'\n\n研究問題：'+row['question']+'\n\n實際結果：'+row['observed_result']+'\n\n可支持：'+row['support']+'\n\n反向／不足：'+row['counterevidence']+'\n\n證據：'+row['evidence_class']+'。來源：'+row['source']+'。\n\n限制：'+row['limit']+'。全部空間結果條件式、方向未知；不計事故／兩小時代理，不將缺失補0。\n')
 report=f'''# ATER-5 — Case-based Traffic Activity and Accident Analysis

更新：{now()}。四類固定案例的描述性分析完成。驗證見最後independent_verification.json；所有空間結果依ATER4的工作datum，未認證道路歸屬、主要距離未解。

## Table A — 七里全里背景

{back[['village_name','case_role','RD','MR','JF','observed_accident_count','fitted_conditional_mean','raw_residual','observed_to_fitted_ratio']].to_markdown(index=False)}

755件、1031受傷觀測人次、755有效受傷事故分母保持；原模型只引用保存值，不重fit、不將整里殘差分派道路。七里為Outcome-aware目的性案例，無全市代表性或統計獨立。

## Table B — 空間互斥分類及全部距離

見case_spatial_sensitivity_analysis及圖13；每個MAIN情境755件，D的STRICT另以同172件重作既存範圍分類，不能加進755。選定道路／調查路口條件式分類33／10／1，歧義610／713／738。所有可靠歸屬資格未授予，並非真實道路事故為0。

## Table C — Case A：78件帶符號差距

{gap[['radius_m','spatial_class','guangneng_count','shuanglian_count','signed_shuanglian_minus_guangneng']].to_markdown(index=False)}

10m共享選定物理道路／調查路口僅3對2、差−1；其他道路候選差24，歧義差54。20／30m的歧義差72／77。**差距主要仍無法可靠分派到具名道路**，不能說已證實其他道路造成78件差。兩里共享同承德代理，不代表全里交通相同；有效長455.045／314.942m亦不同。

## Table D — Case B三項實際代理

{b.to_markdown(index=False)}

{pd.DataFrame(bclock).to_markdown(index=False)}

三代理恆安均較高；2025全里同鐘點AM4／15、PM11／5，AM背景與交通代理方向相反。事故第一當事人子群另表；不把全車種同鐘點數直接當小型車／機車相容數。10m物理候選AM1／0、PM1／1，其相應第一當事人及未知另列compatible_accident_background；20／30m皆轉入其他／歧義，不能稱兩里真實道路事故為0。行向未知、車種僅PARTIAL、年度事故與指定日W14非同步，**不能判定交通較多是否有較多同向同車種道路事故**。2024只保留獨立事故背景，不用2025代理解釋其交通變化。

## Table E — Case C1實際道路環境與共享來源

{env.loc[env.case_type.eq('C1')].to_markdown(index=False)}

龍泉／古莊原MR0／0.308827、JF9.539829／6.813713，MR標準差差2.894451；不主觀稱哪裡「較複雜」。兩里同年度／車種／窗共享完全相同原端點代理，但里內有效長290.466／254.220m及其他環境不同，不是相同全里暴露控制。

## Table F — C-FULL與C-SAMEDAY

{c.loc[c.radius_m.eq(10)&c.spatial_class.eq('ALL_VILLAGE')].to_markdown(index=False)}

兩年全里40／102、僅2024的18／47；古莊較多的方向維持，但數量及年度組成改變。2024兩端05-23同日仍未證同步；2025端點06-25／09-09差76日。排除2025不等於估計日期差距的獨立效果。全部路口／非端點／歧義分解在same_day_sensitivity，不刪除不一致情境。

## Table G — D MAIN與STRICT

MAIN24筆、STRICT16筆；物理線聯集702.259／513.837m，實際單一來源有效長188.422–258.711m，STRICT兩範圍255.126–258.711m。原172件、mu172.071032、Raw Residual約−0.071、OFR0.999587，只是全里樣本內參考。不是控制組、低風險或樣本外成功。全MAIN與STRICT原觀測及空間分類分表，不將其餘8列標STRICT；兩向來源保存，但事故方向全部未知，不能製造東西向事故數。

## Tables H–L — 時間、車種、方向、敏感度與來源依賴

case_time_window_analysis逐里／年／情境／空間層列ALL_DAY、原T1–T5、精確AM／PM。AM包含於T1、PM同T3，不相加；全里背景在不同半徑重複引用，不能重加總事故。車種表含True／False／Unknown及每層分母；第一當事人不是責任人，任一涉及只有已知陽性下限，共同涉及未知。direction表的0是沒有已確認資格，compatible_direction_accident_count為NA，不能解讀為無同向事故。

21個不重複里對的logical pair／endpoint／native ID／原邊／workbook／道路依賴全部保留。A及C1共享來源，龍門與C1亦有部分lineage共用；B不同直接來源不等於獨立。同年／車種／窗／方向／有序日期分層，不混原2580加權層，不計新權重或有效統計N。道路事故空間密度因歸屬／相容非端點分母未認證留NA；不計事故數除兩小時proxy。

## Table M — 支持、反向與無法判定

{pd.DataFrame(evidence)[['case_type','question','evidence_class','support','counterevidence']].to_markdown(index=False)}

## 重現、保護與銜接

只讀sealed ATER4及固定原來源；Protocol先於本輪A/B/C1/D解讀。analyze → present → 原DSSI乾淨kernel只讀彙整Notebook → independent verify → local seal。15圖與四份interpretation cards均來源可追，無事故點或原始當事人。精確事件／來源證據本機HOLD；發布尚待逐檔審查。獨立PASS後依授權進ATER6，保留PRIMARY_DISTANCE_UNRESOLVED、EI022／EI064D、NA、W14、76天、共享來源及全部原Orange。正式87%，P21 STOP，無Git寫入／新模型／檢定／事故率。
'''
 write(D/'ATER_5_Completion_Report.md',report)
 notebook(D,'ATER5_Review.ipynb',['final_seven_village_background.csv','case_A_accident_gap_decomposition.csv','case_B_traffic_activity_comparison.csv','case_B_village_vehicle_clock_background.csv','case_C1_same_day_sensitivity.csv','case_D_strict_main_scope_comparison.csv','case_evidence_qualification_registry.csv'],figs,'A差78仍主要在歧義；B三代理對全年背景不能直接作效果；C1兩年及2024同日情境方向相同但非因果；D近擬合不等於道路機制已解釋。','ATER-5')
 cp(D,16,[D/'ATER_5_Completion_Report.md',D/'figure_registry.csv',D/'ATER5_Review.ipynb',D/'case_evidence_qualification_registry.csv'],'Clean Review, independent verification, local seal before ATER-6')
 print('CP16 complete: 15 figures / 4 interpretation cards / saved-result Notebook')
if __name__=='__main__':main()
