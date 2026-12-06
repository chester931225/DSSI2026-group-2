"""New3.3 descriptive figures, Review notebook and report from saved matching only."""
from common import *
from review_tools import *
def main():
 assert not (D/'figure_registry.csv').exists()
 m=input_csv(S/'village_master_456.csv');p=load('all_candidate_village_pairs_6441.csv');v=load('village_case_input_114.csv');sc=load('pair_traffic_scope_eligibility.csv');mem=load('case_threshold_membership_registry.csv');summ=load('case_threshold_sensitivity_summary.csv');rank=load('candidate_display_priority_registry.csv');g=polygons(K,m);reg=[]
 fig,ax=plt.subplots(figsize=(8,10));map_ids(ax,g,set(v.village_id),'固定114里候選；灰色為其餘342里');finish(D,fig,'01_population.png','固定交通候選母體：不重新選里','village_case_input_114.csv; fixed456 polygons',reg)
 fig,aa=plt.subplots(1,2,figsize=(13,5));aa[0].hist(p.D_env,bins=40,color='#3d83a5');aa[0].set(xlabel='Seven-variable city-SD RMS',ylabel='Unordered pairs (N=6,441)');aa[1].hist(p.D_max,bins=40,color='#db8c45');aa[1].set(xlabel='Maximum absolute standardized difference',ylabel='Pairs');finish(D,fig,'02_distances.png','全6,441里對環境距離；各對相依','all_candidate_village_pairs_6441.csv',reg)
 fig,ax=plt.subplots(figsize=(8,5));ax.scatter(p.D_env,p.D_max,s=8,alpha=.2);ax.axvline(.5,color='red');ax.axhline(1,color='red');ax.set(xlabel='D_env',ylabel='D_max');finish(D,fig,'03_RMS_max.png','MAIN須同時通過RMS與最大差異','environment_similarity_registry.csv',reg)
 fig,ax=plt.subplots(figsize=(8,5));ax.hist(p.model_mean_ratio,bins=50);ax.axvline(1.25,c='r');ax.set(xlabel='Larger / smaller conditional mean',ylabel='Pairs');finish(D,fig,'04_model_ratio.png','既有條件平均比值分布；不重fit','model_mean_similarity_registry.csv',reg)
 fig,ax=plt.subplots(figsize=(8,5));ax.scatter(p.model_mean_ratio,p.accident_absolute_gap,s=7,alpha=.2);ax.axvline(1.25,c='r');ax.axhline(20,c='r');ax.set(xlabel='Conditional mean ratio',ylabel='Absolute village accident gap (2years)');finish(D,fig,'05_gap_model.png','A類事故與條件平均門檻；非交通效果','all_candidate_village_pairs_6441.csv',reg)
 main=mem.loc[mem.scenario.eq('MAIN')];ap=set(main.loc[main.A,'pair_id']);fig,ax=plt.subplots(figsize=(8,6));ax.scatter(p.D_env,p.accident_ratio,s=6,c='lightgrey');z=p.loc[p.pair_id.isin(ap)];ax.scatter(z.D_env,z.accident_ratio,c='#b34f20',s=20);ax.set(xlabel='D_env',ylabel='Larger / smaller accident count');finish(D,fig,'06_A_pairs.png','MAIN A類：全部合格里對，含DIRECT與CONTEXT','type_A_candidate_pairs.csv',reg)
 b=sc.loc[sc.original_Q6_scope].copy();fig,ax=plt.subplots(figsize=(12,6));names=sorted(b.pair_id.unique());xx={x:i for i,x in enumerate(names)}
 for metric,grp in b.groupby('metric'):ax.scatter(grp.pair_id.map(xx),grp.traffic_ratio,label=metric.replace('NATIVE_GENERAL_THROUGH_',''),alpha=.65)
 ax.axhline(1.25,color='red',label='MAIN ratio only (environment/length also required)');ax.set_xticks(range(8),[x[-4:] for x in names],rotation=45);ax.set(xlabel='All original8Q6 village pairs (ID suffix)',ylabel='Endpoint-mean proxy ratio');ax.legend(fontsize=8);finish(D,fig,'07_B_all_Q6.png','全部8組Q6；MAIN沒有合格B類，不刪反向範圍','type_B_exact_scope_comparison.csv',reg)
 cids=set(main.loc[main.C,'pair_id']);c=p.loc[p.pair_id.isin(cids)];fig,ax=plt.subplots(figsize=(10,8));node=sorted(set(c.village_a)|set(c.village_b));pos={x:(math.cos(i*2*math.pi/len(node)),math.sin(i*2*math.pi/len(node))) for i,x in enumerate(node)}
 for r in c.to_dict('records'):a0,b0=pos[r['village_a']],pos[r['village_b']];ax.plot([a0[0],b0[0]],[a0[1],b0[1]],alpha=.25,c='#367791')
 ax.scatter(*zip(*pos.values()),s=25);ax.set(xlabel='Schematic layout (not coordinates)',ylabel='Shared C1 scope network');finish(D,fig,'08_C_network.png','精確共享代理與道路環境差異；非獨立流量','type_C_shared_corridor_candidates.csv',reg)
 fig,ax=plt.subplots(figsize=(8,6));ax.scatter(v.observed_to_fitted_ratio,v.absolute_residual,s=20);ax.axvspan(.9,1.1,alpha=.15);ax.axhline(10,c='r');ax.set(xlabel='Observed / fitted',ylabel='Absolute residual (accidents)');finish(D,fig,'09_D_reference.png','D類仍須Q1/Q2/Q4與實際範圍長度','type_D_reference_candidates.csv',reg)
 fig,ax=plt.subplots(figsize=(9,5));pivot=summ.pivot(index='case_type',columns='scenario',values='qualified_villages');pivot[['STRICT','MAIN','RELAXED']].plot.bar(ax=ax);ax.set(xlabel='Case type (overlaps allowed)',ylabel='Distinct eligible villages');finish(D,fig,'10_sensitivity.png','固定三情境敏感度；不以最多案例取代MAIN','case_threshold_sensitivity_summary.csv',reg)
 ex=load('candidate_exclusion_reason_registry.csv');gate=collections.Counter()
 for rr in ex.loc[ex.scenario.eq('MAIN')].to_dict('records'):
  for f in j(rr['failed_conditions']):gate[rr['case_type']+':'+f]+=1
 fig,ax=plt.subplots(figsize=(12,7));kk=list(gate);ax.barh(kk,[gate[k] for k in kk]);ax.set(xlabel='Failed unit-condition counts (overlap)',ylabel='MAIN gate');finish(D,fig,'11_gates.png','完整未通過條件；一里對可有多個原因','candidate_exclusion_reason_registry.csv',reg)
 used=set()
 for ty in ['A','C']:
  zz=rank.loc[rank.case_type.eq(ty)].head(3)
  for x in zz.unit_id:used.update(x.split('|'))
 e=input_csv(C/'evidence/cumulative_original_edge_geometry.csv');eg={r['directed_edge_id']:wkt.loads(r['geometry_wkt']) for r in e.to_dict('records')};obs=load('reviewed_case_traffic_observations.csv');es={i for x in obs.loc[obs.village_id.isin(used),'original_directed_edge_ids'] for i in j(x)}
 fig,ax=plt.subplots(figsize=(9,10));map_ids(ax,g,used,'前列合格候選與既有代理原邊（不是最終案例）',[eg[i] for i in es],True);finish(D,fig,'12_candidate_geometry.png','候選地理及保存原邊；沒有事故點／新吸附','candidate_display_priority_registry.csv; saved original edges',reg)
 out('figure_registry.csv',reg)
 overlap=[]
 for ty in ['A','B','C']:
  by={s:set(mem.loc[mem.scenario.eq(s)&mem[ty],'pair_id']) for s in THRESH}
  overlap.append({'case_type':ty,'STRICT_and_MAIN':len(by['STRICT']&by['MAIN']),'RELAXED_only':len(by['RELAXED']-by['MAIN']),'MAIN_not_STRICT':len(by['MAIN']-by['STRICT'])})
 dd=load('type_D_reference_candidates.csv');by={s:set(dd.loc[dd.scenario.eq(s)&dd.D,'village_id']) for s in THRESH};overlap.append({'case_type':'D','STRICT_and_MAIN':len(by['STRICT']&by['MAIN']),'RELAXED_only':len(by['RELAXED']-by['MAIN']),'MAIN_not_STRICT':len(by['MAIN']-by['STRICT'])})
 out('scenario_overlap_registry.csv',overlap)
 sens=[]
 for col in ['D_road','D_env_log_density_area']:
  maxcol='D_road_max' if col=='D_road' else 'D_max_log_density_area'
  for s,h in THRESH.items():sens.append({'scenario':s,'distance':col,'distance_gate_pairs':int((p[col].le(h['env'])&p[maxcol].le(h['max'])).sum()),'other_A_B_C_D_gates_not_replaced':True,'not_main_redefinition':True})
 out('alternative_environment_distance_diagnostic.csv',sens)
 summarize(D,[('village_case_input_114',v),('all_pairs_6441',p),('pair_scopes',sc)])
 finding='MAIN A40里對（5DIRECT／35CONTEXT）、B0、C49里對、D19里；RELAXED僅1組B。沒有因結果改門檻或原Q6。'
 notebook(D,K,'ATER3_3_Review.ipynb',['village_case_input_114.csv','case_threshold_sensitivity_summary.csv','scenario_overlap_registry.csv','type_B_q6_candidate_pairs.csv','candidate_display_priority_registry.csv'],reg,finding)
 report=f'''# ATER-3.3 — Case Matching and Candidate Screening

更新：{now()}。Outcome-aware目的性案例篩選；技術結果待最後驗證封存，不是學生已核准案例。

**MAIN：A類40里對（5 A-DIRECT、35 A-CONTEXT），B類0，C1類49里對，D類19里。STRICT A1／B0／C13／D8；RELAXED A477／B1／C72／D30。** A/C為里對、D為里，數量不得直接相加或當獨立樣本。MAIN優先，RELAXED不升格；原8組池內Q6未擴張。

## Table A — 全部情境

{summ[['scenario','case_type','qualified_villages','qualified_pairs','qualified_comparison_scopes','A_context_pairs']].to_markdown(index=False)}

固定114／原104／新增10身分、Q、22道路／104有向來源配對不改。使用456的七項樣本SD與RMS／最大標準化差，保留每項有符號差；原道路長與Node數只作背景。log人口／面積及三道路變數距離只作預定敏感度，不取代MAIN。無檢定、模型或因果識別。

## 來源、長度及比較資格

全6,441無序里對完整唯一；pair_source_dependency_full_registry保留完整shared_logical_pairs、端點、nativeID、工作簿SHA及原邊，沒有以Git public投影取代。直接比較逐道路／方向／年／車種／窗／有序端點日期，固定用Urban版本，其他版本不重複當觀測。長度是每個單一來源配對在該里的既有有效線聯集，不拿全里其他道路長補足。D的跨年且雙車種共同原邊另核對，不從Q2和Q4旗標推定交集。讀回已保存邊幾何作去重核對，沒有重新路由或事故GIS配對。

原40個Q6範圍中36個雙方位於114，全部逐範圍對應；8組里對均呈現兩車種／兩窗／方向／日期，不只展示最大比值。MAIN B沒有合格結果是實際資料限制。A-CONTEXT只允許個別背景，不比較不相容代理大小。C1須完全同邏輯配對與相同原生端點；C2部分共用與C3同名另存，不升格共享全里暴露。原未解EI022／EI064D從直接範圍排除，但原值、NA與語意限制保留。未調整計數仍只能用原有unadjusted_count_proxy，不因整數外觀補授資格。

## 透明展示與敏感度

candidate_display_priority_registry按事前字典序，沒有加權價值總分；B/C排序不讀事故方向或差距。全部成功、失敗及逐項原因在完整A／B／C／D與candidate_exclusion_reason_registry。原門檻、單項變動與跨情境重疊分開，沒有為增加數量改名MAIN。同行政區為描述；無可用精確共界配對證據時行政邊界相鄰欄NA，不新作界線疊合。

## 後續與保護

3.3只有技術PASS及manifest完成後才能進3.4；3.4使用固定SHA成果，不能回改門檻。沒有新道路、站、原始交通解析、事故事件、道路吸附、模型fit、檢定、權重或全里交通分數。原研究與正式封存、PROJECT／AGENTS／ignore及Git保持；main的3.2A實際118blob及開始時origin/main已核對，HEAD為{HEAD}。正式87%，P21 STOP，Yellow／B及Orange保持。

12張離線圖保留固定里與原邊署名；Notebook按課程模板只讀本包保存表／圖，完整摘要與NA另存。技術驗證不代替人工研究設計接受；完整結果可支持A/C/D主設計，不能保證B類MAIN或全市代表性。
'''
 write(D/'ATER_3_3_Completion_Report.md',report)
 write(D/'README.md','''# ATER-3.3
先讀ATER_3_3_Completion_Report.md與Review Notebook。Protocol先於新配對固定；source_input_pins保留來源SHA。全部6441里對、精確交通來源、三情境及失敗均保留。程式依序control.py → match_cases.py → presentation.py → execute_review.py → verify.py → seal.py；完成階段拒絕覆寫。重建用獨立同結構副本，不呼叫舊producer。使用者指定data/temp覆蓋skills的一般data/processed／finding／PROJECT登記規則；沒有新迴歸／檢定／CI。Outcome-aware，正式87%，P21 STOP。3.4須讀本包最終seal；不進ATER4。
''')
 print('3.3 presentation prepared; Notebook needs clean execution')
if __name__=='__main__':main()

