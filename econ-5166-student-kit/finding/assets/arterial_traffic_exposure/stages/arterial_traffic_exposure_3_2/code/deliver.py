"""Write evidence-based report/documentation; no new analysis or original-file edits."""
from common import *

def md(df,cols):
 z=df[cols].copy()
 def show(v):
  if pd.isna(v):return 'NA'
  if isinstance(v,(float,np.floating)):return f'{v:.3f}'
  return str(v).replace('|','/')
 return '| '+' | '.join(cols)+' |\n| '+' | '.join(['---']*len(cols))+' |\n'+'\n'.join('| '+' | '.join(show(v) for v in row)+' |' for row in z.itertuples(index=False,name=None))

def main():
 assert not (D/'ATER_3_2_Completion_Report.md').exists()
 assert read(D/'evidence/notebook_execution.json')['status']=='PASS' and read(D/'evidence/independent_final_scope_audit.json')['status']=='PASS'
 m=load_master();burden=pd.read_csv(D/'accident_burden_group_comparison.csv');gaps=pd.read_csv(D/'model_fit_gap_group_comparison.csv');shares=pd.read_csv(D/'candidate_accident_burden_share.csv')
 share=shares.loc[shares.group.eq('UPDATED_114')].set_index('quantity').share_of_city_quantity
 stats=pd.read_csv(D/'environment_distribution_comparison.csv');env=[]
 for x in ['RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2']:
  a=stats.loc[stats.variable.eq(x)&stats.group.eq('UPDATED_114')].iloc[0];b=stats.loc[stats.variable.eq(x)&stats.group.eq('NON_CANDIDATE_342')].iloc[0]
  env.append({'變數':x,'114均值':a.Mean,'342均值':b.Mean,'SMD114對342':a.SMD_vs_named_complement})
 qual=pd.read_csv(D/'traffic_quality_group_background.csv');qr=[]
 for q in [2,4,5,6,7]:
  a=qual.loc[qual.Q_type.eq('Q'+str(q))&qual.qualified];row={'資格':'Q'+str(q),'候選N':int(a.iloc[0].N_valid)}
  for var,label in [('observed_accident_count','事故均值'),('raw_residual','差值均值'),('observed_to_fitted_ratio','OFR均值')]:row[label]=a.loc[a.variable.eq(var)].iloc[0].Mean
  qr.append(row)
 pairs=pd.read_csv(D/'q6_village_pair_background_comparison.csv');pt=pairs[['name_a','name_b','a_observed_accident_count','b_observed_accident_count','a_fitted_conditional_mean','b_fitted_conditional_mean','a_observed_to_fitted_ratio','b_observed_to_fitted_ratio']].copy()
 pt.columns=['里A','里B','A事故','B事故','A條件平均','B條件平均','A_OFR','B_OFR']
 cases=pd.read_csv(D/'original_case_reconciliation.csv');cc=cases[['village_name','observed','fitted_conditional_mean','updated_114_flag','updated_Q1']].copy();cc.columns=['原案例','觀測','條件平均','屬114','交通Q1']
 comp=pd.read_csv(D/'accident_composition_group_comparison.csv');ct=[]
 for c in ['T1','T2','T3','T4','T5','intersection_count','nonintersection_count','location_unknown_count']:
  a=comp.loc[comp.component.eq(c)&comp.group.eq('UPDATED_114')].iloc[0];b=comp.loc[comp.component.eq(c)&comp.group.eq('NON_CANDIDATE_342')].iloc[0]
  ct.append({'組成':c,'114件數':int(a.numerator_sum),'114比例%':100*a.group_ratio_of_sums,'342比例%':100*b.group_ratio_of_sums,'分母':a.denominator_definition})
 ar=pd.read_csv(D/'village_year_accident_background.csv').groupby('year')[['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','location_unknown_count','exact_AM_07_09_accidents']].sum().reset_index()
 br=burden[['group','N','accidents_sum','accidents_per_village_mean','accidents_per_village_median','injury_person_instances_sum','annual_accidents_per_km2_equal_village_mean']]
 gr=gaps[['group','N','above_conditional_mean','below_conditional_mean','raw_residual_mean','raw_residual_median','MAE_in_sample','RMSE_in_sample','OFR_median']]
 text=f'''# ATER-3.2 — Integration of Urban Environment, Traffic Accidents and Traffic Activity Evidence

更新：{now()}。固定母體整合、描述性比較、保存模型差異與案例輸入資格完成，待ChatGPT及學生人工研究審查。

**已建立連接前半部456里宏觀研究與後半部有限交通案例的資料基礎；尚未選最終案例，不能認定交通量解釋殘差或已控制真實暴露。** 更新114里占全市里數25%，涵蓋15,014／44,212件事故（{share['observed_accident_count']*100:.2f}%）及19,931／58,663受傷觀測人次（{share['injuries_observed_sum']*100:.2f}%）。每里事故平均131.70／其餘342里85.37，年均每km²的等里權重平均314.33／175.85；尺度改變後差異仍存在，但皆不是交通暴露事故率。

**既有核心模型C7B-Y1-JF的114候選中68里高於、46里低於條件平均。** Raw Residual與OFR只是不同尺度的樣本內描述。全部8組池內Q6里對及111里Q5背景已連結，尚需3.3事前比較規格。普通車種事故彙整仍未取得來源資格；07–09則已由原A1另行確認6,608件，與T1的06–09事故7,406件嚴格分開。正式87%，P21 STOP，原Yellow／B及空間／時間Orange限制保持。

## 1. 授權、Git與研究順序

[原授權](student_authorization_ATER3_2.txt)本輪首次允許讀取既有事故Outcome、條件平均及殘差。這是Outcome-aware整合，不冒稱整體研究或本輪結果完全盲；候選114與Q資格已在此前固定，讀事故後不改。前輪實際Commit為`{HEAD}`，訊息`feat(ater): finalize targeted reinforcement and 114-village candidate pool`；103個增量blob及本機SHA均相符，唯讀ls-remote確認開始時origin/main同一提交。[Git前檢](git_preflight.json)保留證據；沒有fetch／Pull或Git寫入，不把開始時遠端狀態當永久最新。

[Protocol](ATER_3_2_Integration_Protocol.json)先固定群體、主要S0事故件數、次要負擔／組成、原模型選擇、分位與缺失規則，才讀新Outcome及模型值。[原46來源pins](source_input_pins.json)及[6份AM補充pins](source_input_pins_exact_AM_addendum.json)綁定本機完整來源、大小、SHA及實際白名單。原temporal joint pooled／annual已合格，可直接使用；B1／B3環境逐欄對帳，沒有重新清理事故、解析工作簿、重擬合模型或GIS配對。所有新程式／表／圖／Notebook只在本獨立目錄，PROJECT／AGENTS／ignore及原正式成果不改。技術協助不代替學生、教授或全組接受。

## 2. Table A — 整合與基準對帳

| 項目 | 本輪讀回 |
| --- | --- |
| 固定行政里／行政區／Base6正旗標 | 456／12／218；ID唯一，無遺失Join |
| 原104／新增10／更新114／非候選342 | 身分及原／更新Q欄逐里不變；119正幾何另分5個微小警示 |
| 兩年事故／受傷觀測人次／有效受傷事故 | 44,212／58,663／44,211 |
| 普通／不確定拓樸Node | 24,448／2,046 |
| T1–T5 | 7,406／20,455／6,659／5,578／4,114，合44,212 |
| 未知位置／TL10有效事故 | 15／44,197；未知留總量，不分配路口或非路口 |
| 日曆日／平日／週末 | 731／523／208；原Mon–Fri與Sat–Sun，不重編假日 |
| 道路／有向來源配對／Urban物理線 | 22／104／62.647km；小型與普通機車100／100，嚴格跨年67 |
| 完整方向流量合格／實際監測路長 | 0／NA；不把幾何線長升格 |
| 原104 Q1–Q7 | 104／77／104／102／101／11／27 |
| 更新114 Q1–Q7 | 114／82／114／112／111／11／32 |

{md(ar,ar.columns.tolist())}

年度912列、里×年×5時段×3位置13,680列由既有儲存格reshape，沒有事件層重新分類。事故計數只在每里一列master或明確里年單位加總；2,808列交通長表**不附加事故總數**，Q6／共享背景的重複引用另標記，不當道路區段事故件數。[基準表](baseline_reconciliation_registry.csv)、[交通對帳](traffic_baseline_reconciliation_registry.csv)及[字典](integration_data_dictionary.csv)列完整範圍。

同一固定ID6300700015在正式來源為糖廍里、交通來源為糖蔀里；[標籤差異](source_village_label_discrepancies.csv)保留兩者，按ID合併，不回寫原拼字。原里界版本及有效／inclusive／共界政策不變。採updated_effective_m、updated_inclusive_m、updated_road_families，不混用繼承的3.1快照。

## 3. Table B — 都市環境差異與支持域

{md(pd.DataFrame(env),['變數','114均值','342均值','SMD114對342'])}

候選仍偏高RD；114均值約31.684、342均值23.983，SMD約0.913。MR是原Base6，JF使用原普通Node／相容inclusive道路長，人口為登記人口，不等於道路使用人口。新增10里讓12區均有固定Pilot候選，但原最低RD與大里面積尾端未突破；不具全市代表性。原104、新114的SMD各對自己的352／342補集，重疊群體與ALL456對照只是描述。

全456共同環境切點沿3.1B，幼年比例依已凍結的全市規則首次建立；事故與模型差異依全市有效值線性20／40／60／80分位，P10／P90另列。同值歸低組，重複0切點及結構空組保留NA配置率，不強迫等量或用候選結果重選切點。[完整分布](environment_distribution_comparison.csv)、[SMD](standardized_mean_difference_registry.csv)、[切點](common_quantile_cutpoints.csv)、[五分位配置](common_quantile_coverage.csv)另列有效N、缺值及Q2／4／5／6。不作檢定、迴歸、顯著性、置信區間或配對分數。

## 4. Table C — 事故負擔與型態

{md(br,br.columns.tolist())}

114里占全市路口事故{share['intersection_count']*100:.2f}%、非路口事故{share['nonintersection_count']*100:.2f}%；逐時段占比見[candidate_accident_burden_share.csv](candidate_accident_burden_share.csv)。下表路口／非路口比例用有效位置分母，未知比例用全部事故；比例分母不可混用。

{md(pd.DataFrame(ct),['組成','114件數','114比例%','342比例%','分母'])}

新增10里有1,005件事故、1,306受傷觀測人次，每里事故100.5、年均每km²等里平均150.77；其原生代理含文山跨年、內湖單年度異日及承德限制情境，但不因事故結果追加新選樣。114的群體事故合計／合計面積／2=270.15件每km²年，與各里空間負擔等權平均314.33不同；342對應60.64／175.85。不能把這些量當交通暴露事故率。

114合計受傷人次／有效事故為1.327494，各里比值等權平均1.327854；全市分母44,211，不能用44,212取代。受傷是觀測人次，不是去重人數或完整事故嚴重程度。死亡欄只保留原C表來源定義、有效事故分母及警告，不新造死亡認定。

**07–09已有合格既有彙整：** 初版只檢查T5來源而將AM留NA；擴查原A1 schema後確認07≤時間<09分子，並以已保存T24的07、08時格對1,368里期全部核對，合6,608件。這是讀既有彙整與算術對帳，不讀原事件或重跑事故清理。原NA表及SHA保留在evidence/pre_AM_audit，[修訂證據](evidence/exact_AM_source_audit.json)與補充pins不改原Protocol條件規則。T1仍是06–09的7,406件；沒有乘2/3，也不能把同鐘點解作同日同步或全里與道路尺度相同。

所選原正式合格資料沒有可確認的第一當事人／全部涉及小型車、普通機車及共同涉及的里級彙整，五欄逐456留NA與原因；沒有從事件重新分類、把碰撞型態當車種或推定所有涉及車種。[車種背景](village_vehicle_accident_background.csv)及[精確AM背景](village_exact_AM_accident_background.csv)分開保存。

## 5. Table D — 既有模型條件平均與解釋落差

原Unit7.2核心及Unit7.6病例來源均指定C7B-Y1-JF，已由規格及effective-result清冊確認，不是因係數相近或114擬合較好而挑選。保存的PPML log條件平均含RD、MR、普通JF、人口密度、高齡／幼年比例、自由log里面積係數及行政區固定效果（參照63000010），無area-time offset。本輪重建完整設計只作獨立代入核對；逐里使用原prediction與sample_ids。19係數、尺度、FE及原點估計均保留，沒有新fit／SE／CI／p值，空間／時間Orange不解除。

{md(gr,gr.columns.tolist())}

Raw Residual=Y−mu，OFR=Y/mu及相對差只在mu>0定義，絕對差=abs(Y−mu)，不加任意常數。114平均差約+18.34件、342約−6.11件，不能說成交通量造成的差異或超額風險。全456的MAE／RMSE是樣本內擬合差異，不是樣本外預測能力。Raw Residual有件數尺度，OFR是相對尺度；均值／中位／分位及圖並列，不依其中一項排名案例，也未制定典型或顯著異常門檻。

{md(cc,cc.columns.tolist())}

四個Unit7.6案例與保存原值在1e-9內對帳，差異僅浮點表示；皆不屬114且未有合格交通Q1。本輪不為銜接它們而擴站。原環境優先案例與ATER固定交通候選是不同選樣制度，不能互換。

## 6. Table E — 交通資格與事故／模型背景

{md(pd.DataFrame(qr),['資格','候選N','事故均值','差值均值','OFR均值'])}

Q資格可重疊，不能加總或視為高低分數。共同分位表顯示各資格在事故與差值範圍中的配置，只供情境準備，沒有殘差最大／最小案例名單。Q7是限制情境，非全面不合格。原104、新增10、114及5個微小正幾何里都保留；其餘342不能全部叫沒有任何交通資料。

交通長表最細沿Village×Segment×Direction×Year×Vehicle×Window×有序端點日期，保留原邊ID、來源ID／SHA、兩端原數、平均及差、effective／inclusive。原生小型車／機車與PCU不混合，不跨年、車種、窗、反向或異日無條件平均。原3.1保存的2,580個嚴格局部加權分層直接保留；3.1C保存2,716個歧義範圍稽核，但未找到新的局部加權數值表，新增來源維持端點代理，未另計權重或單一里分數。此項部分缺口明列，而不是捏造一個新全里交通量。

原114EI022 A兩個非整數機車來源及113EI064 D兩個特殊車道範圍來源照留警告，相關unadjusted_count_proxy維持NA；未四捨五入或PCU反推。交通長表原本NA亦照留，不因看似整數就自行授予未調整原始計數資格。完整來源使用見[native_proxy_semantic_use_registry.csv](native_proxy_semantic_use_registry.csv)。

[比較資格清冊](traffic_accident_comparability_registry.csv)逐年／車種／窗列限制：AM與已核對07–09事故同鐘點、PM與T3同17–19，但均仍是全年里級背景對指定日局部道路事件；方向、車種涉及定義、空間、日期與來源依賴未對齊。只適合背景並列，不能估正式交通效果或事故率。事故道路吸附／段落配對須另授權ATER4，不能從目前長表推得。

## 7. Table F — 全部Q6與共享走廊背景

{md(pt,pt.columns.tolist())}

全部8組池內無序里對涉及11里，原40個全市精確範圍及88既存版本lineage不變；其中36個範圍雙方在114，另4個涉及池外微小片段東榮里，不因此加入114。只來自2025民權東、南京東及忠孝東。道路／方向／車種／窗／完全相同有序端點日期逐列匹配，對應原生端點值與可用既有局部加權值均保存。排除EI022／EI064 D未解來源不改原同儕範圍，不代表這些未解來源已解決。

同儕不保證環境相近；[逐環境共同分位](q6_pair_environment_common_quantiles.csv)與原差／全市SD分開，不合成相似分數、不增加門檻，也沒有挑最佳里對。表內事故與mu皆為整里背景，不是Q6區段事故。原40／88共享來源，不是40或88個獨立樣本。

[共享走廊背景](shared_corridor_background_registry.csv)保留114里所有6,441個無序里對的既有依賴、共同來源配對、原邊、端點、原生ID、工作簿與同名道路，另連接環境／事故／模型背景。僅同名與實際共用分開；一項共享不代表兩里所有交通代理相同。Q5的111里可支援設計共享走廊問題，但不能聲稱控制真實暴露、統計獨立或以共享數推算有效N。背景欄重複引用不可再加總事故量。

## 8. Table G — ATER-3.3準備程度

| 類型 | 現有輸入 | 仍需事前制定／限制 | 判斷 |
| --- | --- | --- | --- |
| A 模型解釋落差 | 114全部Y／mu／差值／OFR、環境與原生長表 | 環境與條件平均相似範圍、資料可解讀性；不把殘差當交通因果效果 | 可提交設計審查，未配對 |
| B 交通活動差異 | 8池內Q6里對、11里；原精確範圍與來源 | 同方向／年／車種／窗／日期regime，環境相似規則；不保證8對有適合案例 | 可審查有限範圍，不保證成功 |
| C 共享走廊 | Q5及全6,441里對來源層級背景 | 明定共用部分、道路環境差異及依賴設計；共享不等於同暴露 | 有部分背景，不是獨立流量實驗 |
| D 典型參考 | 全456與114的完整模型差異分布及交通資格 | 何謂接近條件平均及參考用途，須3.3事前確認 | 輸入可得，未設典型門檻 |

**值得進入有限的3.3配對設計審查，尚未執行3.3。** 不建立最終綜合分數、事後權重或以事故／殘差直接排名，不指定6–8里，不強迫四類都能找到案例。若問題要求道路事故、全車種暴露或事故率，現有里級背景仍不足；也不為資料不足而再啟動擴站。[準備清冊](ater_3_3_input_readiness_registry.csv)與[未解問題](unresolved_issue_registry.csv)保留PARTIAL／UNRESOLVED／NOT_COMPARABLE，未知不當0。

## 9. 圖表、重現、驗證與封存準備

[13張離線圖索引](figure_registry.csv)映射附件18項圖要求，合併候選／原新里、負擔／人次、T5／位置／車種缺失、Raw Residual全市／候選地圖與資格比較；缺合格車種事故資料的圖保留明示NA說明。無網路底圖，只畫原456多邊形與已保存合格道路WKT，不做事故配對或新GIS疊合。原政府資料與©OpenStreetMap contributors／ODbL署名保留。初版減號字型／色條版面保留於figure_drafts，3張修圖只改字型及版面，沒有資料或色階門檻改動。

![候選母體](figures/01_candidate_populations.png)

![觀測與保存條件平均](figures/06_observed_fitted.png)

![全部Q6背景](figures/11_Q6_pair_backgrounds.png)

[Review Notebook](ATER3_2_Review.ipynb)依課程Background／packages／綁定讀檔／前十筆／完整變數摘要／實際分析順序，原DSSI乾淨kernel完成8個code cells，保留13張嵌入原圖及表。只讀本輪保存輸出，不重跑來源、GIS或模型。sandbox安全connection檔WinError5後經自動審查核准使用原本機kernel；未停用安全檢查、改ACL／原kernel或安裝套件。Notebook實際執行狀態與獨立核對另存evidence。

重現順序：code/control.py（首次Protocol與保護）→pin_sources.py→integrate.py→describe.py→traffic_context.py→supplement.py→make_figures.py→refine_figures.py→verify_core.py→exact_AM_audit.py→final_scope_audit.py→build_review.py→execute_review.py→deliver.py→verify_review.py→publication_plan.py→seal_package.py。先置入本機原授權文字，使用原兄弟來源結構及exact pins；已完成階段拒絕覆寫，AM補充只改本輪未封存表且完整保存初版。需重建請用獨立副本，不呼叫舊producer。README及字典列完整檔案對照，所有既有來源權利／第三方例外及OSM義務沿用，沒有新增再散布認證。

獨立標準庫核對210組摘要、8,664分位指派、全部456個scalar exp(X theta+offset)，保存值差最大約3.41e-13；另對1,368個AM里期、九列日曆日／週末契約及最終交通基準獨立對帳。原46＋6來源pins、405個原研究sealed成員、522個既有正式／控制檔及7個Git metadata身分保持。最終狀態見[independent_verification.json](independent_verification.json)，技術PASS不等於代表性、識別、現場真值或研究者接受。

[處理紀錄](processing_attempt_log.json)保存標籤差異、僅stdout的numpy int JSON錯誤、CSV浮點計數讀法、字型／色條、AM來源擴查與Notebook權限；原Protocol、114／Q、主要Outcome、模型選擇未改。沒有為迎合基準覆寫來源值或expected SHA。

本輪只提出proposed_git_archive_allowlist.csv、incremental_publication_review.csv及git_manual_execution_guide.md；沒有建立正式3.2副本。里級事故／模型資料仍逐檔待權利及隱私審查，不能因彙整就自動公開；事件原件、交通工作簿、照片、GIS／PBF、runtime、未審證據與初版大表不直接列普通Git。原研究SHA／未來本機副本SHA／預期blob／payload仍分開；本輪尚未計算或冒充新正式副本／提交身分。

**完成即停止，待ChatGPT及學生研究審查、另行3.2A增量封存與學生手動Commit／Push；不進入3.3。沒有新增道路／站點／來源下載、交通量解析、事故清理／道路配對、模型重估、檢定、MC／Bootstrap、AADT／VKT、完整流量、全年暴露或事故率。Git main／HEAD仍{HEAD[:7]}，tracked／staged diff空；正式87%，P21 STOP。**
'''
 write(D/'ATER_3_2_Completion_Report.md',text)
 write(D/'README.md','''# ATER-3.2：都市環境、事故、原模型與交通活動背景整合

先讀[Completion Report](ATER_3_2_Completion_Report.md)及[已執行Review Notebook](ATER3_2_Review.ipynb)。本輪是已授權Outcome-aware背景整合，未選最終案例、未進入3.3。正式87%，P21 STOP。

| 功能 | 檔案／單位 |
| --- | --- |
| 事前規格及來源 | ATER_3_2_Integration_Protocol.json、source_input_pins.json（46）、source_input_pins_exact_AM_addendum.json（6）、source_data_inventory.csv |
| 每里一列主表 | village_master_456.csv、updated_114／original_104／new_10／non_candidate_342各子表；不可由交通長表加總事故 |
| 年度／時段位置 | village_year_accident_background.csv（912）、village_time_location_accident_background.csv（13680，含未知）、village_exact_AM_accident_background.csv（1368） |
| 車種／模型 | village_vehicle_accident_background.csv（五車種欄NA）、village_model_fitted_residual_registry.csv、model_specification_registry.csv、original_case_reconciliation.csv |
| 原生與局部加權 | village_traffic_activity_integrated_long.csv（2808）、village_traffic_activity_local_weighted_registry.csv（2580原分層）、updated_aggregation_scope_audit.csv；沒有單一里交通分數 |
| 比較／共同分位 | candidate_population_comparison、accident_burden_group_comparison、accident_composition_group_comparison、environment_distribution_comparison、model_fit_gap_group_comparison、standardized_mean_difference_registry、common_quantile_cutpoints／coverage、candidate_accident_burden_share、district_research_background_summary等CSV |
| Q6與依賴 | q6_village_pair_background_comparison.csv（8池內對）、q6_scope_level_background_registry.csv（40全市範圍，其中36池內）、q6_existing_versioned_lineage.csv（88）、shared_corridor_background_registry.csv（6441池內無序里對） |
| 案例輸入及限制 | traffic_accident_comparability_registry、traffic_eligibility_outcome_crosswalk、case_type_feasibility_registry、ater_3_3_input_readiness_registry、unresolved_issue_registry等CSV |
| 字典／摘要／基準 | integration_data_dictionary、numeric_variable_summary、categorical_variable_summary、baseline_reconciliation_registry、traffic_baseline_reconciliation_registry、source_village_label_discrepancies等CSV |
| 圖與驗證 | figures/13圖、figure_registry.csv、evidence/獨立核對與初版歷史、independent_verification.json、output_manifest.json |

CSV是UTF-8 BOM，空欄代表NA；來源明示0仍是0，不將未知填0。全里事故與局部指定日動作是不同單位，不相除作事故率。T1為06–09，原A1精確AM為07–09，兩者分開；後者經原T24hour7+8核對，初版NA歷史在evidence/pre_AM_audit/。糖廍／糖蔀同ID兩標籤保留。原104／新增10／114／342，以及119正幾何／5微小警示不得混淆。

本輪使用者指定只在data/temp獨立目錄輸出，覆蓋skills一般data/processed／finding與PROJECT登記位置。Notebook依template順序只讀本包已準備並SHA綁定表／圖；實際整合程式在code/，不呼叫原producer。正式封存／Git由學生於研究驗收後另授權。不要重新執行完成程式以覆寫本包；重現請在相同相對來源結構的獨立受控副本。

圖表保留政府既有來源及©OpenStreetMap contributors／ODbL；照片與原GIS/PBF不包含於普通Git提案。本機可讀及里級彙整均不等於全面再散布權。來源／本包SHA不代替資料語意與研究接受。
''')
 log('Engineering history closeout',{'events':['SameID sugar-village source label difference retained, no upstream correction','describe stage finished all saved outputs, then stdout np.int64 JSON failed; print fixed without repeating completed processing','Independent readback adapted float-formatted integer counts2.0, no data change','Three new figure glyph/layout repairs preserve first render','OriginalA1 exact07-09 metadata discovered after initial T5-only NA; conditional source addendum, oldNA tables and full audit retained; no new primaryOutcome/model/Q','Notebook sandbox secure_write WinError5; authorized original DSSI kernel completed8saved-output cells, no security bypass']})
 print('Completion Report and README saved')

if __name__=='__main__':main()
