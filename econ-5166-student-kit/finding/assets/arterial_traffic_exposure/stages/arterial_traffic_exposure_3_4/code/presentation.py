"""Case design displays and reports only; all roles from fixed3.3/3.4 protocols."""
from common import *
import os
os.environ['MPLCONFIGDIR']=str(D/'runtime/matplotlib')
from review_tools import *
Q=K/'data/temp/arterial_traffic_exposure_3_3'
original_finish=finish
def finish(root,fig,name,title,sources,registry):
 p=root/'figures'/name
 if p.exists():
  history=read(root/'evidence/presentation_first_interruption.json');expected=next(r['sha256'] for r in history['existing_figures'] if r['path']=='figures/'+name)
  assert sha(p)==expected;plt.close(fig)
  registry.append({'figure':'figures/'+name,'title':title,'source_tables':sources,'attribution':FOOT,'accident_event_points':False,'new_spatial_matching':False})
 else:original_finish(root,fig,name,title,sources,registry)
def main():
 assert not (D/'figure_registry.csv').exists();protected_check()
 master=input_csv(S/'village_master_456.csv');v=input_csv(Q/'village_case_input_114.csv').set_index('village_id');g=polygons(K,master)
 roles=load('case_role_registry.csv');app=load('case_role_scope_application.csv');sc=load('applied_pair_scope_registry.csv');cases=load('proposed_final_case_registry.csv');cmp=load('case_package_comparison.csv');inv=load('case_package_applied_source_inventory.csv');reg=[]
 plans={p:set(load('proposed_case_package_'+p+'.csv').village_id) for p in 'ABC'}
 geometry=load('selected_candidate_segment_geometry_registry.csv');gg={vid:[wkt.loads(x) for x in rr.effective_geometry_wkt] for vid,rr in geometry.groupby('village_id')}
 def pname(vid):return str(v.loc[vid,'district_name'])+str(v.loc[vid,'village_name'])
 def role_geos(role):
  oo=app.loc[app.application_role_id.eq(role)];keys={(r['village_id'],e) for r in oo.to_dict('records') for e in j(r['original_directed_edge_ids'])}
  return [wkt.loads(r['effective_geometry_wkt']) for r in geometry.to_dict('records') if (r['village_id'],r['directed_edge_id']) in keys]
 fig,aa=plt.subplots(1,3,figsize=(15,9))
 for ax,p in zip(aa,'ABC'):map_ids(ax,g,plans[p],f'Plan {p}: {len(plans[p])} distinct villages')
 finish(D,fig,'01_all_plans.png','固定114里中三方案；不是已核准案例','proposed_case_package_A/B/C + original456 boundaries',reg)
 for i,p in enumerate('ABC',2):
  fig,ax=plt.subplots(figsize=(8,10));rs=[geo for vid in plans[p] for geo in gg.get(vid,[])];map_ids(ax,g,plans[p],f'Plan {p} proposed; {len(plans[p])} villages',rs,True)
  finish(D,fig,f'{i:02d}_plan_{p}.png',f'Plan {p}：'+('主要MAIN設計' if p=='A' else ('保守STRICT主要範圍' if p=='B' else '替代／RELAXED B僅探索性')),'case packages; saved qualified edge WKT',reg)
 std=input_csv(Q/'full_city_standardization_registry.csv');st=std.loc[std['transform'].eq('original')].set_index('feature')
 fig,ax=plt.subplots(figsize=(13,7))
 for r in cases.to_dict('records'):
  vv=v.loc[r['village_id']];z=[(vv[e]-st.loc[e,'mean'])/st.loc[e,'sample_SD'] for e in ENV];ax.plot(range(7),z,alpha=.65,label=vv.village_name)
 ax.set_xticks(range(7),ENV,rotation=20);ax.set(xlabel='Predeclared7 environment variables',ylabel='Full456 standardized level (description only)');ax.legend(ncol=3,fontsize=8);finish(D,fig,'05_environment_profiles.png','各建議里環境平行座標；不是單一價值分數','selected_candidate_environment_profiles; fullcity standardization',reg)
 ids=cases.village_id.tolist();vv=v.loc[ids];x=np.arange(len(ids));fig,ax=plt.subplots(figsize=(13,6));ax.bar(x-.2,vv.observed_accident_count,.4,label='Observed village accidents');ax.bar(x+.2,vv.fitted_conditional_mean,.4,label='Saved conditional mean');ax.set_xticks(x,vv.village_name,rotation=35);ax.set(ylabel='Accidents /2024-2025',xlabel='Proposed villages across all plans');ax.legend();finish(D,fig,'06_observed_fitted.png','整里觀測與保存模型均值；尚無道路事故結果','selected_candidate_model_background; accident_background',reg)
 fig,aa=plt.subplots(1,2,figsize=(13,5));aa[0].bar(x,vv.raw_residual,color=['#b34e37' if z>0 else '#3f85a2' for z in vv.raw_residual]);aa[0].set(ylabel='Raw residual (accidents)',xlabel='Cases');aa[1].bar(x,vv.observed_to_fitted_ratio);aa[1].axhline(1,c='red');aa[1].set(ylabel='Observed / fitted',xlabel='Cases')
 for ax in aa:ax.set_xticks(x,vv.village_name,rotation=70)
 finish(D,fig,'07_model_gaps.png','殘差方向與OFR是不同尺度；非交通效果','selected_candidate_model_background',reg)
 fig,aa=plt.subplots(3,4,figsize=(17,14))
 for ax,vid in zip(aa.flat,ids):
  map_ids(ax,g,{vid},pname(vid),gg.get(vid,[]));poly=g.loc[g.village_id.eq(vid)].geometry.iloc[0];b=poly.bounds;ax.set_xlim(b[0]-100,b[2]+100);ax.set_ylim(b[1]-100,b[3]+100)
  ax.tick_params(labelsize=6);ax.set_xlabel('Easting (m)',fontsize=7);ax.set_ylabel('Northing (m)',fontsize=7)
 finish(D,fig,'08_each_case_scope.png','12個方案建議里之保存有效原邊；無事故點','selected_candidate_segment_geometry_registry; fixed456 boundaries',reg)
 pairs=roles.loc[roles.case_type.ne('D')].drop_duplicates(['case_type','unit_id']);fig,aa=plt.subplots(2,3,figsize=(17,12))
 for ax,r in zip(aa.flat,pairs.to_dict('records')):
  ids0=set(r['unit_id'].split('|'));map_ids(ax,g,ids0,r['case_type']+': '+' / '.join(v.loc[i,'village_name'] for i in sorted(ids0)),role_geos(r['role_id']),True)
  b=g.loc[g.village_id.isin(ids0)].total_bounds;ax.set_xlim(b[0]-180,b[2]+180);ax.set_ylim(b[1]-180,b[3]+180);ax.tick_params(labelsize=7)
 finish(D,fig,'09_pair_geometry.png','每組建議配對的既有代理幾何；原Node並非官方計數線','applied_pair_scope_registry; saved effective edge WKT',reg)
 sharing=[]
 for plan,oo in app.groupby('application_plan'):
  source={vid:{e for z in rr.source_pair for e in j(z)} for vid,rr in oo.groupby('village_id')};edge={vid:{e for z in rr.original_directed_edge_ids for e in j(z)} for vid,rr in oo.groupby('village_id')}
  endpoint={vid:{e for z in rr.endpoint_identity for e in j(z)} for vid,rr in oo.groupby('village_id')}
  workbook={vid:set(rr.upstream_source_SHA)|set(rr.downstream_source_SHA) for vid,rr in oo.groupby('village_id')}
  for a,b in itertools.combinations(sorted(source),2):sharing.append({'plan':plan,'village_a':a,'village_b':b,'shared_native_IDs':sorted(source[a]&source[b]),'shared_directed_edges':sorted(edge[a]&edge[b]),'shared_endpoint_approaches':sorted(endpoint[a]&endpoint[b]),'shared_workbook_SHA':sorted(workbook[a]&workbook[b]),'not_statistical_independence':True})
 out('applied_case_source_sharing_registry.csv',sharing)
 fig,aa=plt.subplots(1,3,figsize=(16,6))
 for ax,p in zip(aa,'ABC'):
  vs=sorted(plans[p]);pos={vid:(math.cos(i*2*math.pi/len(vs)),math.sin(i*2*math.pi/len(vs))) for i,vid in enumerate(vs)}
  for r in sharing:
   if r['plan']==p and (r['shared_native_IDs'] or r['shared_directed_edges']):a,b=pos[r['village_a']],pos[r['village_b']];ax.plot([a[0],b[0]],[a[1],b[1]],c='#5b7f94',alpha=.65)
  for vid,(a,b) in pos.items():ax.scatter(a,b,c='#d59140');ax.text(a,b,v.loc[vid,'village_name'],fontsize=8)
  ax.set(title='Plan '+p,xlabel='Schematic positions, not coordinates',ylabel='Actual applied native/edge sharing')
 finish(D,fig,'10_source_network.png','實際使用來源依賴；同工作簿另存，不推有效N','applied_case_source_sharing_registry',reg)
 fig,ax=plt.subplots(figsize=(13,7));matrix=[];labels=[]
 for r in roles.to_dict('records'):
  oo=app.loc[app.application_role_id.eq(r['role_id'])];matrix.append([r['case_type']=='A',r['case_type']=='B',r['case_type']=='C',r['case_type']=='D',r['strict_qualified'],len(set(oo.calendar_year))==2,oo.metric.nunique()==2,r['scenario']=='RELAXED']);labels.append(r['role_id'])
 ax.imshow(matrix,aspect='auto',cmap='YlGnBu',vmin=0,vmax=1);ax.set_yticks(range(len(labels)),labels);ax.set_xticks(range(8),['A','B','C','D','STRICT case','Two years','Two vehicles','RELAXED'],rotation=25);finish(D,fig,'11_question_qualification.png','角色與資料資格矩陣；不同列與車種不獨立','case_role_registry; case_role_scope_application',reg)
 fig,ax=plt.subplots(figsize=(14,5));ax.axis('off');texts=['456宏觀環境／事故\n原PPML保存結果','114固定交通母體\n3.3事前門檻篩選','3.4提出Plan A/B/C\n學生審查（本輪停止）','ATER4另授權\n事件語意／歧義空間配對','ATER5/6另授權\n案例描述／宏微觀整合']
 for i,text in enumerate(texts):
  ax.text(.09+i*.2,.5,text,ha='center',va='center',bbox=dict(boxstyle='round',fc='#d7e9ed' if i<3 else '#eeeeee'),fontsize=10,transform=ax.transAxes)
  if i<4:ax.annotate('',xy=(.18+i*.2,.5),xytext=(.15+i*.2,.5),xycoords='axes fraction',arrowprops=dict(arrowstyle='->'))
 finish(D,fig,'12_research_flow.png','設計完成不是整份研究完成；不提前寫交通實證Finding','Frozen protocols and future design contracts',reg)
 out('figure_registry.csv',reg)
 b=input_csv(Q/'type_B_q6_candidate_pairs.csv');excluded=[]
 for r in b.loc[b.scenario.eq('MAIN')].to_dict('records'):excluded.append({'case_type':'B','unit_id':r['pair_id'],'MAIN_qualified':r['B'],'reason':r['B_failed'],'alternative_status':'Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade'})
 rank=input_csv(Q/'candidate_display_priority_registry.csv');main_units=set(roles.loc[roles.plan.eq('A'),'unit_id'])
 for r in rank.loc[~rank.unit_id.isin(main_units)].to_dict('records'):excluded.append({'case_type':r['case_type'],'unit_id':r['unit_id'],'MAIN_qualified':True,'reason':'Qualified but not primary: fixed display, scope complementarity and size cap; not a threshold rejection','alternative_status':'All original candidates retained in sealed3.3'})
 out('important_excluded_candidate_registry.csv',excluded)
 summarize(D,[('proposed_cases',cases),('role_scopes',app),('pair_scopes',sc),('plan_comparison',cmp),('actual_applied_source_inventory',inv)])
 finding='PlanA建議7里：光能／雙連、龍泉／古莊、朝陽／隆和與龍門；PlanB5里；PlanC6里含興隆跨年情境及僅RELAXED的B類。全部待學生接受，未執行微觀事故研究。'
 notebook(D,K,'ATER3_4_Review.ipynb',['proposed_final_case_registry.csv','case_package_comparison.csv','case_package_applied_source_inventory.csv','case_role_registry.csv','important_excluded_candidate_registry.csv'],reg,finding)
 summ=input_csv(Q/'case_threshold_sensitivity_summary.csv')
 mainlist=cases.loc[cases.village_id.isin(plans['A'])].copy();mainlist['paired_roles']=mainlist.village_id.map(lambda i:'; '.join(r['role_id']+':'+r['unit_id'] for r in roles.loc[roles.plan.eq('A')].to_dict('records') if i in r['unit_id'].split('|')))
 mainlist['used_roads']=mainlist.village_id.map(lambda i:'、'.join(sorted(set(app.loc[app.application_plan.eq('A')&app.village_id.eq(i),'road_family']))))
 lengths=[]
 for vid in sorted(plans['A']):
  oo=app.loc[app.application_plan.eq('A')&app.village_id.eq(vid)];lengths.append({'village':pname(vid),'years':sorted(set(oo.calendar_year)),'vehicles':sorted(set(oo.metric)),'directions':sorted(set(oo.direction)),'windows':sorted(set(oo.window)),
    'ordered_dates':sorted(set(oo.endpoint_date_regime)),'minimum_actual_scope_m':oo.effective_length_m.min(),'maximum_actual_scope_m':oo.effective_length_m.max(),'comparison_use':sorted(set(oo.application_use))})
 out('main_case_comparison_qualification_summary.csv',lengths)
 write(D/'ATER_3_4_Completion_Report.md',f'''# ATER-3.4 — Proposed Final Case Selection and Micro-level Research Design

更新：{now()}。案例與研究設計已提出；技術驗證另見最後文件。**全部案例均{ 'PROPOSED_PENDING_STUDENT_ACCEPTANCE' }，不是學生已核准名單。**

**建議Plan A七里：大同區光能里、雙連里、朝陽里、隆和里；大安區龍泉里、古莊里、龍門里。** 光能／雙連作A模型解釋落差，龍泉／古莊與朝陽／隆和作兩組C1共享走廊環境比較，龍門作D參考。使用承德、和平東、重慶北3條既有道路。這是Outcome-aware目的性案例，集中兩區，不代表全市、不新增道路，也不宣稱控制真實交通暴露或活動已解釋殘差。

## Table A — 四類篩選結果

{summ[['scenario','case_type','qualified_villages','qualified_pairs','qualified_comparison_scopes']].to_markdown(index=False)}

MAIN A40對，其中5DIRECT、35CONTEXT；B0、C49對、D19里。STRICT A1／B0／C13／D8；RELAXED A477／B1／C72／D30。D是單里參考，其他是里對；來源範圍與版本不當獨立觀測。3.3先封存SHA，3.4不回改門檻；原114、Q6八里對、40全市精確範圍與88版本lineage未擴張。MAIN B缺席保留，未為湊四類降低Q6或升格RELAXED。

## Table B — Plan A主要建議

{mainlist[['district_name','village_name','paired_roles','used_roads','observed_accident_count','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio']].to_markdown(index=False)}

A與C均按MAIN合格，且Plan A所採角色也通過STRICT。A的兩里共享同一承德原生代理，因此研究重點不是宣稱其中一里交通較高，而是整里模型落差與共享道路／其他道路背景的待驗證關係。C1只共享列出的道路事件，其他道路仍可不同；D只為樣本內小落差參考。每項七變數差、D_env／D_max、模型比、事故差與STRICT未過條件在Pair／Case Cards及3.3完整type表。選擇依事前優先序及不同道路互補，沒有用B／C事故方向決定方案。

## Table C — 實際比較資格

{pd.DataFrame(lengths).to_markdown(index=False)}

完整日期、原方向、車種、窗、單一來源配對、上下游原數／端點平均、nativeID／SHA／原邊及有效／inclusive／共界長在case_role_scope_application、applied_pair_scope_registry與source_lineage。**這兩份application表是主要適用範圍；Plan B使用STRICT200m。** CP08的選定來源大清冊另外保留MAIN背景，不可拿額外MAIN範圍冒充STRICT；evidence/strict_application_clarification明示此區分，不改任何原資格。每個門檻用該來源配對在該里的長度，沒有加全里其他道路。

固定使用同層級端點平均；原2580個局部加權層與新來源不混比，未新增權重。普通機車直進事件不是去重車輛／旅次。EI022及EI064D限制與unadjusted_count_proxy NA沿用，不能因原值整數授予未調整計數資格。AM07–09與全年同鐘點背景仍異日／異空間，T1是06–09，不乘2/3；PM17–19對T3也不代表同步。五項車種事故背景NA，沒有事件車種分類。

## Table D — 主方案及替代方案

{cmp[['plan','distinct_villages','case_groups','types','districts','roads','exploratory_RELAXED_roles','benefit','cost']].to_markdown(index=False)}

實際主要範圍來源數（與CP08較廣背景清冊分開）：

{inv.to_markdown(index=False)}

Plan B取光能／雙連、龍泉／古莊、龍門共5里，保留STRICT長度，不強湊6里。Plan C為文山興光／興家、大安光武／建安、龍門及民輝共6里；興隆是既有新增10中的跨年情境，光武／建安為不同MAIN A，民輝／光武B僅RELAXED探索性，沒有MAIN資格。光武有A／B雙角色只算一里。Plan C改善情境互補但不能說比Plan A更正確或更代表全市。主要取捨：A三道路／七里及問題互補，B較少來源工程，C增加文山及不同條件，接受較寬環境差的B需學生另決定。

所有12個跨方案不重複里各有Case Card，6組不重複類型配對有Pair Card。整體各方案不能相加作18里獨立樣本。case_role_overlap、applied_case_source_sharing、完整case_package_dependency逐分同里、原邊、站點／approach、nativeID、工作簿與相同道路。不同版本／車種／時窗不是獨立道路；不推算有效統計N。

## Table E — 未入選的重要候選與原因

{pd.DataFrame(excluded[:8]).to_markdown(index=False)}

全部B原8對都保留環境／交通／長度失敗原因與36個池內來源範圍；RELAXED成功不改MAIN。其他MAIN合格者未納Plan A是固定規模、展示及互補選擇，不是假稱全部不合格；important_excluded_candidate_registry保留清單，原3.3完整58,311閘門及所有反證不刪。原名山／天和／新安／翠山不在114且Q1=False，不為沿用舊案例擴站。

## Table F — 後續可行性與必要契約

| 項目 | 現有資格 | 下一步尚需正式接受／核對 |
| --- | --- | --- |
| 事件母體 | 既有里級44,212事故等背景可用 | 原事件ID／座標CRS／時間／位置／傷亡分母schema；本輪未開事件 |
| 車種 | 五項里級欄NA | 第一當事人與全部涉及分別核對、穩定事件鍵去重、兩年正式代碼映射 |
| 道路／路口 | 既有合格原邊WKT與操作性Node／站點身分 | 計數線、grade／平行／匝道／共界及事件方向；不當官方精確截面 |
| 空間匹配 | 本輪只有設計 | 10／20／30m搜索敏感度，主要距離須根據精度metadata且在微觀Outcome前正式凍結；不以成功率挑距離 |
| 歧義 | 類別與互斥統計已提出 | 唯一區段／路口、多候選、grade／共界、無相容目標、無效未知；不以最近路強派 |
| 時間／來源 | 同年／方向／車種／窗／日期regime逐列保存 | 全期／同年／同鐘點／可能指定日分表；不當全年暴露／同步 |
| 分析 | 具體A/B/C/D問題、反證與單位矩陣 | 完成ATER4後才做局部事故背景；不能預寫交通實證Finding |

20m只是中間候選尺度，不因圖資以公尺表示便宣稱已核准定位誤差；原事故精度／方向語意尚須核對。未取得唯一配對的事件不能刪除或補入某路段。全里事故不得直接分派至代理線。事件表與個資預設HOLD，發布另審。

## Table G — 待學生人工決策

- 是否接受Plan A七里，或採Plan B五里保守規模。
- 是否以Plan C的興隆跨年情境替換，並是否接受僅RELAXED的B探索性角色。
- 是否接受B MAIN缺席、共享代理／異日與城市支持域限制，不能保證四類皆能直接對比。
- 是否接受空間／歧義／互斥統計草案及車種語意審查範圍；主要距離尚待精度依據後正式凍結。
- 是否在驗收、另授權3.4A增量封存及學生Git提交後，正式授權ATER4＋5＋6。此輪不執行。

## 保護、重現與停止

來源只讀已seal的3.3與其綁定的原幾何／全市背景，選樣不回頭更改。code依序control → packages → design_cards → presentation → execute_review → verify → closeout，完成checkpoint拒絕覆寫；獨立副本同兄弟路徑重播。source_input_pins固定SHA、欄位、角色與限制；CP07–12保留進度／next step。Notebook只讀新保存表／圖，按Background、套件、綁定讀檔前10筆、全部變數摘要及實際審閱順序；圖與表沒有微觀事故結果。

本輪只提兩階段增量Git白名單／發布審查／學生操作指南，不建立正式stage副本、不操作Git。里級事故／模型／來源陣列逐檔待發布審查，不能因私人Repository或彙整就自動公開；原事件／照片／PBF／GIS／工作簿／runtime不直接Git。ODbL與政府來源署名保留，未新增全面再散布認證。

**完成3.3與3.4設計即停止，等待ChatGPT及學生研究審查。沒有ATER4／5／6實際研究、最終核准案例、新道路／站點／交通解析、事故事件／道路配對／車種重分類、新模型／檢定／分群／MC／Bootstrap、權重或全里流量、AADT／VKT、全年暴露或事故率。正式87%，P21 STOP；原Yellow／B、空間／時間Orange保持。**
''')
 write(D/'README.md','''# ATER-3.4：建議案例與微觀研究設計
先讀ATER_3_4_Completion_Report.md、case_package_selection_rationale.md、Case／Pair Cards及Review Notebook。PlanA7里、PlanB5里、PlanC6里皆PROPOSED_PENDING_STUDENT_ACCEPTANCE。主要適用來源讀case_role_scope_application及applied_pair_scope_registry；PlanB為STRICT200m，CP08較廣MAIN來源是額外背景。source_input_pins綁定已seal3.3與原幾何，不改3.3。研究future contracts只是草案，不執行ATER4／5／6。程式依序control.py→packages.py→design_cards.py→presentation.py→execute_review.py→verify.py→closeout.py；完成階段不覆寫。重播用獨立副本，不讀原事故事件／執行舊producer。使用者明示data/temp與PROJECT保護覆蓋skills一般輸出／登記位置。正式87%，P21 STOP；待人工接受、另授權3.4A及學生Git提交。
''')
 print('3.4 report/12figures/Notebook prepared')
if __name__=='__main__':main()
