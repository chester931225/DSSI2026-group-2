"""CP09/10: readable proposed cards and future-only contracts. No micro Outcomes."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3'
STATUS='PROPOSED_PENDING_STUDENT_ACCEPTANCE'
QUESTIONS={
 'A':('相近都市環境與保存模型條件平均下，整里事故落差是否集中於有代理的道路或來自其他道路？','若差異集中於目標道路，可描述為原宏觀模型未涵蓋的局部情境；只有相容且不同來源代理才比較數值。','若差異主要在其他道路，或共享同代理仍有整里差異，交通代理不足以提供單一解釋。'),
 'B':('相近環境下，具精確Q6範圍的端點活動差異是否伴隨不同事故型態？','未來局部背景差異可能與活動方向相容，但只作指定尺度描述。','交通代理較高而事故不較高／方向在車種或時窗間相反，均須保留；不求符合原假說。'),
 'C':('同一局部原生代理沿線、不同RD／MR／JF環境，未來事故在共享道路及其他道路如何分布？','不同路口／非路口或其他道路負擔可能補充宏觀空間異質性。','若共享道路事故類似或差異主要在其他道路，保留反向情境；不能說已控制全部暴露。'),
 'D':('樣本內觀測接近條件平均的參考里，其局部道路背景與解釋落差案例有何不同？','可提供小擬合落差的描述性參考。','接近模型不證明因果正確、低風險或較強樣本外預測。')}

def main():
 assert not (D/'case_analysis_unit_registry.csv').exists();protected_check()
 v=input_csv(Q/'village_case_input_114.csv').set_index('village_id');pair=input_csv(Q/'all_candidate_village_pairs_6441.csv').set_index('pair_id')
 roles=load('case_role_registry.csv');obs=load('selected_candidate_traffic_scope_registry.csv');ps=load('selected_pair_scope_registry.csv');cases=load('proposed_final_case_registry.csv')
 applications=[];actual_pair_scopes=[]
 for r in roles.to_dict('records'):
  application='STRICT' if r['plan']=='B' and r['strict_qualified'] else r['scenario'];h=THRESH[application]
  ss=ps.loc[ps.role_id.eq(r['role_id'])&ps.minimum_effective_m.ge(h['length'])]
  if r['case_type'] in ['A','B','C'] and len(ss):
   for z in ss.to_dict('records'):
    actual_pair_scopes.append(dict(z,application_scenario=application))
    for side in ['a','b']:
     o=obs.loc[obs.village_id.eq(z['village_'+side])&obs.observation_id.eq(z[side+'_observation_id'])].iloc[0].to_dict()
     applications.append(dict(o,application_role_id=r['role_id'],application_plan=r['plan'],application_scenario=application,application_case_type=r['case_type'],application_use='DIRECT_SHARED_C1' if z['shared_type']=='C1_EXACT_SHARED_PROXY' else 'DIRECT_COMPATIBLE_NOT_INDEPENDENCE'))
  else:
   for o in obs.loc[obs.village_id.isin(r['unit_id'].split('|'))&obs.effective_length_m.ge(h['length'])].to_dict('records'):
    if r['role_id'] not in j(o['roles']):continue
    applications.append(dict(o,application_role_id=r['role_id'],application_plan=r['plan'],application_scenario=application,application_case_type=r['case_type'],application_use='AUXILIARY_REFERENCE' if r['case_type']=='D' else 'CONTEXT_ONLY_NO_NUMERIC_CONTRAST'))
 app=pd.DataFrame(applications).drop_duplicates(['application_role_id','village_id','observation_id'])
 out('case_role_scope_application.csv',app);out('applied_pair_scope_registry.csv',actual_pair_scopes)
 save(D/'evidence/strict_application_clarification.json',{'created':now(),'rule':'PlanB selects STRICT-qualified cases; authoritative primary scope application uses STRICT200m. CP08 inventory also retains MAIN-qualified background ranges. No case qualification, threshold or3.3 file changed.','authoritative':'case_role_scope_application.csv and applied_pair_scope_registry.csv','historical_CP08_retained':True})
 inv=[]
 for plan,oo in app.groupby('application_plan'):
  rr=oo.to_dict('records');inv.append({'plan':plan,'unique_villages':oo.village_id.nunique(),'unique_village_observation_rows':len(oo[['village_id','observation_id']].drop_duplicates()),'unique_native_observation_contexts':oo.observation_id.nunique(),
   'logical_pairs':oo.logical_pair_id.nunique(),'roads':sorted(set(oo.road_family)),'road_count':oo.road_family.nunique(),'original_directed_edges':len({e for r in rr for e in j(r['original_directed_edge_ids'])}),
   'native_source_IDs':len({e for r in rr for e in j(r['source_pair'])}),'endpoint_approaches':len({e for r in rr for e in j(r['endpoint_identity'])}),'workbooks':len({r[c] for r in rr for c in ['upstream_source_SHA','downstream_source_SHA']}),
   'years':sorted(set(oo.calendar_year)),'dates':sorted({dt for r in rr for c in ['upstream_date','downstream_date'] for dt in j(r[c])}),'status':STATUS,'statistical_effective_N':None})
 out('case_package_applied_source_inventory.csv',inv)
 cut=input_csv(S/'common_quantile_cutpoints.csv');qc={r['variable']:j(r['cutpoints']) for r in cut.to_dict('records')};quant=[]
 for vid in cases.village_id:
  for e in ENV:
   val=float(v.loc[vid,e]);quant.append({'village_id':vid,'feature':e,'value':val,'city_quintile':sum(val>x for x in qc[e])+1,'cutpoints':qc[e],'ties':'<=cut assigned lower; repeated cutpoints keep structural empty bins'})
 out('selected_candidate_environment_quantiles.csv',quant)
 question=[];units=[];comp=[];issues=[]
 for role in roles.to_dict('records'):
  ty=role['case_type'];ids=role['unit_id'].split('|');ap=app.loc[app.application_role_id.eq(role['role_id'])];ss=pd.DataFrame([r for r in actual_pair_scopes if r['role_id']==role['role_id']])
  question.append({'role_id':role['role_id'],'plan':role['plan'],'case_type':ty,'village_ids':ids,'question':QUESTIONS[ty][0],'compatible_support_scenario':QUESTIONS[ty][1],'counterevidence_to_preserve':QUESTIONS[ty][2],
   'alternative_explanations':['Unmeasured branches/lane composition','Different dates and non-synchronous endpoints','Village-vs-road scale mismatch','Pedestrians/landuse/road design not fully measured','Purposeful source selection and shared data'],'analysis_not_executed':True,'status':STATUS})
  for scale in ['WHOLE_VILLAGE','QUALIFIED_PROXY_ROAD','LOGICAL_SOURCE_SEGMENT','UPSTREAM_DOWNSTREAM_INTERSECTION','OTHER_ROADS','UNRESOLVED_OR_BOUNDARY']:
   units.append({'role_id':role['role_id'],'village_ids':ids,'analysis_unit':scale,'geometry_input':'Saved original effective/inclusive edge WKT, original polygon and endpointNode candidate set as available','Outcome':'Only existing whole-village background now; segment/intersection events awaitATER4','mutually_exclusive_count_contract':'One event counts once in primary segment/intersection hierarchy; secondary labels never summed','actual_match_performed':False,'status':STATUS})
  for rr in ap.to_dict('records'):
   comp.append({'role_id':role['role_id'],'plan':role['plan'],'village_id':rr['village_id'],'observation_id':rr['observation_id'],'road':rr['road_family'],'year':rr['calendar_year'],'vehicle':rr['metric'],'direction':rr['direction'],'window':rr['window'],
    'endpoint_dates':rr['endpoint_date_regime'],'effective_m':rr['effective_length_m'],'inclusive_m':rr['inclusive_length_m'],'shared_boundary_m':rr['shared_boundary_length_m'],'source_pair':rr['source_pair'],'use':rr['application_use'],'application_scenario':rr['application_scenario'],
    'same_clock_background':'AM exact07-09 / PM T3=17-19','temporal_qualification':'Annual village background vs specified survey dates; same date not proven synchronous','vehicle_qualification':'Five accident-vehicle columns remainNA; native through events not same involvement denominator','spatial_qualification':'No segment accident match yet; cutlines operational not official','not_accident_rate_or_effect':True})
  if ty!='D':
   pp=pair.loc[role['unit_id']];name=lambda i:str(v.loc[i,'district_name'])+str(v.loc[i,'village_name'])
   title=name(ids[0])+'／'+name(ids[1]);short=hashlib.sha256((ty+role['unit_id']).encode()).hexdigest()[:12];path=D/'pair_cards'/f'{ty}_{short}.md'
   if not path.exists():
    related=roles.loc[roles.unit_id.eq(role['unit_id'])&roles.case_type.eq(ty)]
    raw=ps.loc[ps.pair_id.eq(role['unit_id'])&ps.case_type.eq(ty)].drop_duplicates('scope_id')
    raw=raw[['road_family','year','metric','window','direction','ordered_endpoint_dates','a_value','b_value','a_minus_b','traffic_ratio','a_effective_m','b_effective_m','shared_type']]
    envtable=pd.DataFrame([{'variable':e,'a':v.loc[ids[0],e],'b':v.loc[ids[1],e],'a_minus_b':pp[e+'_a_minus_b'],'city_SD_difference':pp[e+'_city_SD_difference']} for e in ENV])
    write(path,f'''# Type {ty} Pair Card — {title}

狀態：{STATUS}。方案／角色：{related[['plan','role_id','scenario','strict_qualified']].to_dict('records')}。MAIN／STRICT或RELAXED身份依封存3.3，不是學生已核准。

## 環境與整里模型背景

D_env={pp.D_env:.6f}，D_max={pp.D_max:.6f}，模型條件平均比={pp.model_mean_ratio:.6f}；整里事故差={pp.observed_accident_count_a_minus_b:.0f}，絕對差={pp.accident_absolute_gap:.0f}，OFR差={pp.observed_to_fitted_ratio_a_minus_b:.6f}。殘差方向不是絕對擬合表現或交通因果。

{envtable.to_markdown(index=False)}

## 交通及幾何範圍

{raw.to_markdown(index=False)}

此表保留原合格背景；PlanB主要適用範圍另以applied_pair_scope_registry的STRICT200m為準，不能把額外MAIN範圍當STRICT。所有端點、原生ID、工作簿SHA與原邊在selected_candidate_source_lineage、case_role_scope_application及已保存有效／inclusive WKT。C1只共享列出的原生事件代理，不代表兩里全部道路活動相同；C2只部分共享不必然等值。直接比較為同道路／年／方向／車種／窗／有序日期regime；不跨層比較局部加權值。未取得新道路事故結果。

## 待驗證描述性問題

{QUESTIONS[ty][0]}

可能相容情境：{QUESTIONS[ty][1]}

必須保留的反證：{QUESTIONS[ty][2]}

替代解釋包括支路／車道範圍、異日、未測人口活動及道路設計、整里與局部道路不同尺度、目的性來源與共同觀測。指定日活動不等於全年暴露；未調整計數只用原有nonmissing unadjusted_count_proxy，EI022／EI064D限制不解除。

研究卡沒有作事故道路吸附、車種分類、風險或因果分析。後續須學生接受空間／車種設計並另授權ATER4／5／6。
''')
 for cc in cases.to_dict('records'):
  vid=cc['village_id'];vv=v.loc[vid];oo=app.loc[app.village_id.eq(vid)].drop_duplicates('observation_id');mr=roles.loc[roles.unit_id.map(lambda s:vid in s.split('|'))]
  envtable=pd.DataFrame([r for r in quant if r['village_id']==vid]);acc=vv[['accidents_2024','accidents_2025','observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','injuries_per_valid_accident','intersection_count','nonintersection_count','location_unknown_count','T1','T2','T3','T4','T5','exact_AM_07_09_accidents']]
  traffic=oo[['road_family','logical_pair_id','calendar_year','metric','window','direction','endpoint_date_regime','upstream_count','downstream_count','endpoint_average_proxy','effective_length_m','inclusive_length_m','shared_boundary_length_m','unadjusted_count_status']]
  pairenv=[]
  for rr in mr.loc[mr.case_type.ne('D')].to_dict('records'):
   p=pair.loc[rr['unit_id']];other=next(x for x in rr['unit_id'].split('|') if x!=vid)
   for e in ENV:pairenv.append({'partner':str(v.loc[other,'district_name'])+str(v.loc[other,'village_name']),'feature':e,'this_minus_partner':float(vv[e])-float(v.loc[other,e]),'original_pair_a_minus_b_city_SD':p[e+'_city_SD_difference'],'role':rr['role_id']})
  write(D/'case_cards'/f'{vid}.md',f'''# Case Card — {vv.district_name}{vv.village_name}

village_id：{vid}。{STATUS}。原104={bool(vv.original_104_flag)}；新增10={bool(vv.new_10_flag)}。方案={cc['plans']}，角色={cc['case_roles']}，配對={cc['partners']}。同里多重角色只算一里，不是獨立重複樣本。

## 都市環境與全市固定分位

{envtable.to_markdown(index=False)}

原道路長={vv.road_length_km}km，原主要道路長={vv.major_road_length_km}km，普通Node數={vv.ordinary_junction_nodes}。不重複加入七項距離。

與配對里的逐變數差：

{pd.DataFrame(pairenv).to_markdown(index=False) if pairenv else 'D為單里參考，不強迫配對。'}

## 既有整里事故（尚非道路事故）

{acc.to_frame('value').to_markdown()}

T1=06–09，T2=09–17，T3=17–19，T4=19–22，T5=22–06；精確AM07–09與T1分開，17–19用T3。受傷觀測人次不是去重人數，有效受傷事故分母不能替換為全部事故。五項車種背景仍NA，不推定車種事件。分時／位置比例沿原分母與未知政策。

## 保存模型

C7B-Y1-JF條件平均={vv.fitted_conditional_mean:.6f}，Raw Residual={vv.raw_residual:.6f}，Absolute Residual={vv.absolute_residual:.6f}，OFR={vv.observed_to_fitted_ratio:.6f}。正／負差是樣本內描述，不解作交通量造成事故、超額風險、低風險或因果；不重fit。

## 可用指定日交通活動

{traffic.to_markdown(index=False)}

完整上下游站碼、日期、來源ID／SHA及原邊見selected_candidate_source_lineage；主要使用範圍見case_role_scope_application，PlanB按STRICT200m，其他依原role的MAIN／RELAXED。每筆有效／inclusive／共界長分開，不用不相干道路總長通過門檻；不跨年／方向／車種／日期平均。未調整原始計數只能使用原nonmissing unadjusted_count_proxy；EI022／EI064D未解來源保留排除限制。普通機車直進不是去重旅次。

## 選擇理由與不能回答的問題

{mr[['role_id','plan','case_type','scenario','strict_qualified','reason']].to_markdown(index=False)}

逐門檻與較嚴格未過項見封存3.3 candidate_exclusion_reason_registry及type表；本卡附既有背景，不新增門檻。具名問題／反證與替代解釋見case_research_question_matrix及Pair Card。D的Q2/Q4不保證同範圍，交集另在3.3 D_joint_crossyear_vehicle_scope_audit核對。

可研究局部與全里背景是否一致，不能直接用全年整里事故除指定日直進事件，不建單一里流量、不算事故率，不宣稱活動已解釋殘差。未來道路／路口／其他道路及歧義事故結果尚未取得；此卡不是已完成微觀分析。
''')
 out('case_research_question_matrix.csv',question);out('case_analysis_unit_registry.csv',units);out('case_traffic_accident_comparability_matrix.csv',comp)
 issues=[('B_MAIN','UNRESOLVED','原8組Q6沒有MAIN B，PlanC B僅RELAXED探索性，不升格'),('CAUSAL','NOT_COMPARABLE','Outcome-aware目的性，Q5/Q6不保證獨立／代表或控制暴露'),('SOURCE_LEVEL','PARTIAL','原2580局部加權層與新端點平均不混比，沒有新版權重'),('COORDINATE_PRECISION','UNRESOLVED','微觀事故座標精度／方向／grade語意未在本輪核准，主要空間距離待ATER4前凍結'),('VEHICLE','UNRESOLVED','五項車種背景NA；第一當事人和全部涉及須另審'),('SURVEY_SCOPE','PARTIAL','精確計數線未認證，異日與一般直進不等於完整截面'),('NATIVE_UNRESOLVED','UNRESOLVED','EI022／EI064D保留原值與unadjustedNA／排除'),('PLAN_GEOGRAPHY','PARTIAL','PlanA只有大同／大安，不追求全部12區代表性；PlanC文山是不同情境'),('BOUNDARY','UNRESOLVED','共界／平行／grade歧義未強派，原里界不修補'),('ACCEPTANCE','PENDING','所有方案PROPOSED，待學生接受並另授權ATER4／5／6')]
 out('unresolved_issue_registry.csv',[{'issue':a,'status':b,'limitation':c,'resolved_by_this_stage':False} for a,b,c in issues])
 checkpoint('CP09',['case_research_question_matrix.csv','case_role_scope_application.csv','selected_candidate_environment_quantiles.csv'],'All12villagecards and unique paircards prepared; strict primary application explicit','Future-only designs')
 write(D/'ATER_4_Spatial_Matching_Design.md',SPATIAL)
 write(D/'ATER_4_Vehicle_Semantics_Audit_Design.md',VEHICLE)
 write(D/'ATER_5_Case_Analysis_Design.md',ANALYSIS)
 write(D/'ATER_6_Research_Integration_Framework.md',INTEGRATION)
 checkpoint('CP10',['ATER_4_Spatial_Matching_Design.md','ATER_4_Vehicle_Semantics_Audit_Design.md','ATER_5_Case_Analysis_Design.md','ATER_6_Research_Integration_Framework.md','case_analysis_unit_registry.csv'],'Future research contracts only; no events or matching executed','Figures/Notebook/independent verification')
 print('Case Cards',len(cases),'Pair Cards',len(list((D/'pair_cards').glob('*.md'))))

SPATIAL='''# ATER-4事故空間配對設計草案

狀態PROPOSED_PENDING_STUDENT_ACCEPTANCE。本輪不載入原事故事件、不作道路吸附／配對。學生接受案例與本草案並另授權後才執行。

## 輸入與完整母體契約

原正式S0事件母體須與已接受44,212及兩年度21,920／22,292對帳；事件唯一ID、年、原日期／時間、原始座標與CRS、正式里ID、位置類型、受傷分母／原死亡定義由原schema審查，不能重定義清理樣本或以匹配成功者取代原母體。第一當事人／多當事人資料分表另查；本輪沒有開啟它們。不可將來源精度／事件ID未確認冒稱已通過。

來源、schema、SHA、實際欄位白名單、去重規則、無效座標、里ID及年契約先封存；讀取微觀Outcome前鎖定後續Protocol。對每次任何改規格保留草稿、原因及新驗證，不以某案例成功率或事故差異決定距離。

## 地理層級與候選產生

固定456原界、原OSM歷史線／原Node–Way、相容原有向邊、保存effective／inclusive及共界WKT；分開全里、代理道路、單一邏輯來源區段、上下游路口、其他道路及未知／歧義。依case_role_scope_application的限定範圍，不把全里事故分派至代理線。原Node集合為操作性路口複合體，不是官方精確調查坐標。分隔、平行、高架、橋梁、匝道、bridge/tunnel/layer與方向不得合併；無事故方向資格時不能硬配有向交通代理。

10／20／30m為**預定搜索敏感度候選**；20m僅可討論的中間尺度，尚不是已採主要門檻。固定圖資EPSG:3826支持公尺距離，但目前沒有核准微觀事故坐標量測精度及平行道路誤差，不能捏造20m已被實證認證。ATER4先以既有坐標字典／精度／原位置定義與幾何誤差審查提出理由，在查看匹配成功率或區段事故Outcome前由學生正式凍結主要距離；若精度不足，保留多候選／NA，不以最近道路解決。

路口可使用事前具名Node集合及入射原邊的操作性範圍，須另定搜索長度／grade／跨路段界線；不能自造計數線或為增加事件擴張多邊形。距離內只代表候選，還須道路名稱／grade／位置類型與方向語意相容；不同坐標版本與市界外保留稽核。

## 唯一、歧義與互斥統計

每事件保留全部候選、距離、原Way／Node、範圍ID、語意檢查與排除理由，至少以下類別：

- UNIQUE_QUALIFIED_SEGMENT
- UNIQUE_QUALIFIED_INTERSECTION
- MULTIPLE_COMPATIBLE_CANDIDATES
- GRADE_OR_PARALLEL_AMBIGUITY
- BOUNDARY_AMBIGUITY
- NO_COMPATIBLE_TARGET
- INVALID_OR_UNKNOWN_LOCATION

原里界共界／微重疊／洞不修補。主要互斥表：先處理原位置語意支持且唯一的路口；其餘唯一合格區段；其他道路；歧義／未知。即使某事件有路口與路段多重標籤，主表只能一事件一類；次要多重標籤另表，不跨表加總。若原位置分類與幾何不符，列衝突而非以優先序強制唯一。

## 時間、單位與輸出契約

逐角色／里／無向物理範圍／有向代理／年／車種／窗／有序端點日期保留來源。全研究期間、同年、同鐘點及資料若支持的指定日分開，AM07–09不可用T1乘2/3；PM17–19對應T3，同日也不證同步。指定日事件少不能換日期假裝同步。輸出event-target候選長表、唯一互斥主表、歧義表、病例背景彙整、10/20/30m敏感度與原總數對帳；事件表預設HOLD不公開。所有來源ID／範圍重用不得重複計件，不建立每車事故率或因果效果。
'''
VEHICLE='''# ATER-4車種事故語意審查草案

PROPOSED_PENDING_STUDENT_ACCEPTANCE；本輪五項車種里級背景仍NA，未讀事件／當事人表。

先核對原S0事件ID、當事人ID、第一當事人／所有當事人資料可得性、2024／2025字典、車種正式代碼與跨表鍵。用實際來源文義定義小型車、普通機車及大型重型／其他，缺失／未知／其他不補0，不用碰撞型態推定車種。每個來源及映射建立SHA／版本／原欄位白名單與測試例，先凍結再彙整；本輪不預設未見的代碼。

若實際資格支持，分開產出：第一當事人小型車事件數、第一當事人普通機車事件數、至少涉及一小型車事件數、至少涉及一普通機車事件數、同時涉及兩者事件數，以及當事人／車輛紀錄數。事件數按穩定事件ID去重；不同當事人不能算多件事故，兩車種共同涉及不可把兩分子相加為互斥構成。只有第一當事人資料時，其餘全部涉及量留NA；無穩定連結或兩年映射不相容則限制研究範圍，不能宣稱完整。

保留缺失分母、資料完整性及事件／當事人／車輛三種單位。事故涉及車種與一般車道直進小型車／普通機車活動事件不同，不能直接相除為車種流量事故風險。EI022／EI064D來源及unadjusted_count_proxy限制沿用；機車二段旅次不去重。原事件與個資HOLD、發布僅另審彙整，不因私人Repository免除限制。
'''
ANALYSIS='''# ATER-5案例分析設計（尚未執行）

只有學生接受3.4案例及另授權ATER4／5後才執行。遵守case_research_question_matrix、case_analysis_unit_registry及case_traffic_accident_comparability_matrix；保留反證、零事件與NA，不以結果替換案例。

Type A：比較全里與合格道路／路口／其他道路的事故分布，判斷保存模型解釋落差的空間背景是否一致。若只有A-CONTEXT，不直接比較異範圍活動大小。光能／雙連等精確共享代理不能解釋為兩份不同交通暴露；相同代理下整里差異可能來自其他道路或設計情境。Raw Residual方向與Absolute Residual分開，MAE／RMSE僅原樣本內診斷；不以正殘差聲稱交通造成事故。

Type B：只用原8組Q6精確範圍。MAIN目前沒有合格案例；PlanC民輝／光武僅RELAXED探索性。按各車種／AMPM／方向／有序日期分別呈現全部原範圍的端點原數、平均、差及比值；不挑最大比值、不要求交通較高者事故必較高。未調整計數敘述只用原nonmissing unadjusted_count_proxy；不同層級不混比。

Type C：同一C1邏輯來源配對沿線，以RD／MR／JF及其他人口／面積背景差異比較未來道路事故、路口／非路口、其他道路與歧義分布。共享只限列出的原生觀測，不能叫控制真實全年暴露。相近或反向事故型態同樣是可保留研究結果；C2補充與C3同名不能替代C1。

Type D：龍門等樣本內OFR接近1的輔助參考，描述道路背景與其他案例的不同，不當低風險對照或因果正確性認證。Q2／Q4同範圍交集依原邊／方向／窗／日期逐列核對，不從旗標推定。

四時間尺度分表：全2024–25、同年度、同鐘點AM07–09／PM17–19、若原事件資料支持的指定調查日。異日端點保持各自日期，不拼成同步車流；全年里級背景不能當指定日道路分母。所有個體／事件重複引用不加總；計數之分母、缺失、唯一／歧義與所有距离敏感度明示。

優先端點平均Q=(Qup+Qdown)/2，同時保留上下游與差。原3.1的2580局部加權層僅在精確同層級可用，3.1C無新版完整加權表；如未來要新增案例加權，須另行事前授權、限定案例、沿原分層與唯一原邊規則，不建全里流量或改Q。現在不算新權重、不新增迴歸／檢定／Bootstrap／MC，沒有AADT、VKT、完整方向流量、去重旅次、年度暴露、單位車流事故率或交通因果效果。
'''
INTEGRATION='''# ATER-6宏觀—微觀—都市空間異質性整合框架

本文件是待接受的框架，不是交通活動實證Finding。不得在ATER4／5未執行前宣稱道路事故已被定位、活動解釋殘差或風險被控制。

1. 引用全456原都市道路結構、人口環境與事故負擔的已接受關聯，沿原MR及模型，不重估或替換定義。
2. 分開時間、位置、受傷分母、等里與面積尺度；原空間／時間Orange及非因果限制不解除。
3. 以保存C7B-Y1-JF的條件平均、Raw／Absolute Residual及OFR說明個別里解釋界限；不稱候選整體擬合較差。
4. 交代原104＋新增10＝114固定交通候選與Q資格，目的性來源、20→22幹道及局部代理的限制，不冒充全市代表。
5. 在學生接受且未來完成配對後，逐A/C/D及可接受的探索性B比較全里與道路／路口情境，保留共享來源／非同步及未調整語意限制。
6. 將微觀結果分成支持、補充、限制與反證，不刪不符合原預期者；共享代理下不同事故、活動較高而事故較低等都可報告，但不是因果識別。
7. 明示未知車種、精確計數線、未測支路、原事故定位精度／grade歧義、抽樣代表性及年度暴露不可回答的問題。
8. 政策含意只能對具體局部情境謹慎提出，未測風險或流量不推全市；資料改善建議須與已取得證據分開。

最終研究須分開研究者解釋、Codex技術實作及學生／教授接受。此輪只完成3.3／3.4設計，不代表整份研究完成；正式87%，P21 STOP，Yellow／B與Orange保持。另經3.4A封存、學生Git提交及正式新授權後才考慮ATER4／5／6。
'''
if __name__=='__main__':main()
