from common6 import *

def main():
 assert (D/'final_figure_registry.csv').exists() and not (D/'evidence/CP23.json').exists()
 evidence=load(D/'integrated_research_evidence_registry.csv');sh=load(D/'original_shilin_case_preservation_registry.csv')
 seven=load(D/'final_seven_case_summary.csv');city=load(D/'macro_village_background_456.csv')
 effects=load(D/'original_burden_effects.csv');core=effects.loc[effects.model_id.eq('C7B-Y1-JF')]
 models=load(BUR/'chapter7_burden_model_results.csv')
 location=load(D/'original_location_count_composition_bridge.csv');frac=load(D/'original_fractional_model_reference.csv')
 gap=load(E5/'case_A_accident_gap_decomposition.csv');b=load(E5/'case_B_traffic_activity_comparison.csv');bbc=load(E5/'case_B_village_vehicle_clock_background.csv')
 c=load(E5/'case_C1_same_day_sensitivity.csv');cross=load(D/'cross_case_research_question_matrix.csv')
 thresholds=load(D/'original_case_selection_thresholds.csv');figs=load(D/'final_figure_registry.csv').to_dict('records')
 notes=[]
 for model in ['F-intersection_ratio-S3-E','EXT-I2-intersection','EXT-I2-JU-intersection']:
  x=frac.loc[frac.model_id.eq(model)&frac.variable.eq('osm_major_road_ratio')].iloc[0]
  notes.append(dict(model_id=model,variable='MR +10pp',saved_fractional_AME_percentage_points=x.AME,
   interpretation='Different direct fractional model target; do not call this a count-derived composition derivative',formal_p=None))
 table(D/'macro_target_scale_clarification.csv',notes)
 used=['village_id','district_name','village_name','RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2',
  'observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','location_valid_count','intersection_count','nonintersection_count','location_unknown_count',
  'T1','T2','T3','T4','T5','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio','updated_114_flag']
 table(D/'review_macro_village_background.csv',city[used])
 sf=['village_id','district_name','village_name','case_role','RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2',
  'observed_accident_count','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio','injuries_observed_sum','physical_geometry_union_m','actual_observations','min_actual_scope_m','max_actual_scope_m','spatial_evidence','reliable_road_attribution']
 table(D/'review_final_seven_case_summary.csv',seven[sf])
 save(D/'review_table_projection_registry.json',dict(created=now(),projections=[dict(source='macro_village_background_456.csv',source_SHA256=sha(D/'macro_village_background_456.csv'),output='review_macro_village_background.csv',columns=used,all_rows_preserved=True),dict(source='final_seven_case_summary.csv',source_SHA256=sha(D/'final_seven_case_summary.csv'),output='review_final_seven_case_summary.csv',columns=sf,all_rows_preserved=True)],new_values_computed=False))
 report=f'''# 都市空間異質性與交通事故型態之關聯：臺北市行政里研究整合

ATER-6，更新：{now()}。本報告整合已保存的宏觀結果、原士林四里與本輪固定七里實際描述。**有限局部交通資料增加了具名來源、日期及案例背景，但尚未證明交通活動解釋殘差，也未建立可靠同向道路事故關聯或交通暴露事故率。** 技術驗證以最終JSON為準，研究接受仍待學生／ChatGPT／教授及全組各自審查。

## 1. 研究問題與架構

本研究問：臺北市不同都市道路與人口環境，如何對應事故負擔、位置與時間型態；宏觀模型不能充分描述的里際差距，能否由有限局部交通活動資料提供補充背景？三層設計是全市456里、原Unit7.6士林四里、新接受交通七里。它們的選樣制度、單位、日期及資料支持域不同，不能合成11里交通樣本或推估平均處理效果。原四里不因後半部資料缺口而移除。

![研究架構](figures/01_research_framework.png)

## 2. 資料、母體與方法

固定2024–2025、731日、456里／12區；原觀測事故44,212、受傷觀測人次58,663、有效受傷事故44,211。未知位置15件保留總量，位置有效44,197。不修改S0、原里歸屬、固定界洞／重疊、原六類MR及218正旗標。人口是設籍存量，不是道路暴露人口。道路為固定2025-01-01快照，不是兩套歷史路網。

宏觀使用已保存的原PPML及比例模型點估計、條件平均及原推論資格，沒有重fit。核心C7B-Y1-JF的log條件平均含RD、MR、普通JF、人口密度、高齡／幼年比例、自由log面積係數及行政區固定效果（原參照63000010）；無area-time offset。其他原面積／時間或有效事故分母目標另列，不與件數或交通暴露目標混同。所有新分析只有固定來源的描述／彙整與條件式搜索，沒有新檢定、CI、Bootstrap、Monte Carlo或權重。

七里原755件可用原研究鍵逐筆對帳，但該鍵是來源年＋SHA＋原第一當事人CSV列，不是官方唯一事故ID。受傷觀測人次1,031、有效事故755；原始空白不補0。第一當事人不等於事故責任人。原當事人資料缺可靠全事件鍵，不以同時同地硬接。

## 3. 全市宏觀研究

### 3.1 事故負擔與原條件關聯

{core[['variable','increment','CMR','CMR_percent','AME','N']].to_markdown(index=False)}

這些是原增量下的條件平均比及樣本平均邊際量，單位各異。RD+5的原CMR約1.299476，MR+10pp約1.080283，JF+1約1.030091；控制其他保存環境與行政區後的點方向不代表因果，也不是個人事故風險。設籍人口密度、高齡及幼年比例的原點方向與幅度同表完整保留，不從候選結果另選模型。原Y1–Y4各尺度及其他原規格完整見original_burden_effects.csv；不只報告方向相符的核心三係數。

{models.loc[models.model_id.isin(['C7B-Y1-JF','C7B-Y2-JF','C7B-Y3-JF','C7B-Y4-JF']),['model_id','outcome','family','N','outcome_mean','point_qualified']].to_markdown(index=False)}

空間負擔（件／km²年）、單件有效事故受傷觀測人次與原件數，是不同Outcome及分母。沒有全市一致全年交通量，不把任何面積尺度稱為交通暴露事故率。

### 3.2 位置、時段與人口情境

{location[['variable','increment','V_CMR','I_CMR','O_CMR','fraction_AME_pp']].to_markdown(index=False)}

JF的路口／非路口原CMR約1.042389／1.009717，點方向與大小不同，未取得正式跨模型顯著差異資格。最後一欄是原**直接fractional模型參照**AME，不是由I/O件數模型新推導的比例；MR的不同fractional目標亦有不同方向，不能混用。

{pd.DataFrame(notes).to_markdown(index=False)}

T1–T5原全市件數7,406／20,455／6,659／5,578／4,114；各窗3／8／2／3／8小時不同。原RD+5時段CMR百分比約28.29／29.03／35.13／29.78／29.51；相對係數最大不等於每時絕對增加最多。平日Mon–Fri原523日、週末208日，與辦公日曆日型不同；逐變數CMR、AME、有限差異及每日期／小時尺度保存在original_temporal_effects、original_weekday_weekend_effects。時位10格與量測／年度的全部原保存點保留於original_joint_time_location_effects，不把多格同向當多個獨立研究。

07–09另由原A1/T24確認2024的3,258、2025的3,350，合6,608；T1是06–09的7,406，不乘2/3。原空間與時間推論Orange／DIAGNOSTIC_ONLY保持，原正式SE／CI／p不恢復。既有Unit7.7方法資格表僅引用，不重跑任何模擬或模型。

## 4. 原士林四里：保留模型解釋界限與混合證據

{sh.to_markdown(index=False)}

名山／天和原JF約9.845／8.009，事故112／19，比值約5.89；mu75.317／71.004僅約1.06倍。路口比例68.75%／68.42%相近，不能改寫為強烈組成差。這是Illustrative Compatibility及條件平均解釋界限，不能說JF造成93件差。

新安／翠山MR約11.91%／0%，事故29／6、mu80.012／62.891；路口比例41.38%／33.33%。原Mixed Evidence完整保留：件數與部分正向MR點方向相容，而比例比較與不同模型目標並不一致；不宣稱所有比例模型都與個案同向或反向。翠山僅6件，某時段0是觀測0，不是真實風險0。四里均不屬114且Q1=False，沒有把新七里交通代理替代它們。

原Poster-Pair-A/B含精確事故點，本輪只在受控來源保留引用，不嵌入候選發布Notebook；新圖06／07從原里級彙整重新畫成無事件點的比較圖，沒有改原海報。

## 5. 為何引入交通活動，及其資料可行性

宏觀道路／人口模型描述平均關聯，但相似環境里的事故仍可能不同。交通活動、速度、號誌、土地使用、旅次需求、天氣及活動等都是可能因素；本研究實際增加的只有具名局部原生事件代理，其他因素沒有被驗證。

TV-P1的Yellow及TV-P1R B語意審查，逐步區分車道、車種、直進／二段式、公車專用與PCU。ATER1做道路覆蓋metadata，2／2B／2C建立原Node–Way有限代理並擴至原104里；3.1審用途，3.1B指出地理與支持域缺口，3.1C最後12站年補入內湖2、文山5、士林3。延平北失敗及承德條件車道限制不刪。最後114里、22道路、104有向來源配對、62.647km為幾何代理，不是監測長或全年交通量；104配對與原104里是不同單位。

上下游端點平均(Qup+Qdown)/2只在原道路、年、方向、車種、固定窗及有序日期範圍使用。異日／未測支路不補0、不強制守恆；普通機車直進不是獨立旅次。PCU無跨站一致換算，不與輛數混合。原2580里內局部加權層不與新增端點均值混用，不加新權重。EI022 A與EI064 D語意警告、未調整計數NA保持。

114含原104及新增10，覆蓋12區仍不具全市代表性。最低RD及最大里面積尾端未突破，原中心三區64／104，補後64／114。原Q6全市40精確範圍／88 lineage及池內8里對不改，不能當獨立樣本。E0／W14等日期敏感度是已知原結果後的修訂，不能回稱整體盲選；W14不等於原Q6或同步。

## 6. 案例選擇與實際適用範圍

{thresholds.to_markdown(index=False)}

完整STRICT／MAIN／RELAXED與原日期定義另表保存，不在本輪重選或調門檻。白話說，A在環境與模型相近下看事故差，B在環境相近及不同來源下看活動差，C1以精確共享來源看核心道路環境差，D為原模型全里近擬合的參考。MAIN A的D_env≤.50、D_max≤1、mu比≤1.25、事故比≥1.5且差≥20、有效長≥100m；B同環境門檻及交通比≥1.25、長≥100m，另有W14對應端點同星期／相容日型且差≤14日；C1核心RD/MR/JF至少一項≥1SD且精確共享、長≥100m；D OFR .9–1.1、絕對差≤10、Q1/2/4及至少100m。這些是操作門檻，不是自然分界或顯著性。

接受A光能／雙連STRICT×E0，B恆安／行仁MAIN×W14，C1龍泉／古莊STRICT×E0，D龍門原STRICT參考資格。D的MAIN24筆只有16筆原STRICT且≥200m，不能全部升格。A/B/C1使用三條既有道路承德／民權東／和平東，沒有擴路或新站；四類角色與原PROPOSED歷史不回寫，現行接受由新決策記錄提供。

## 7. 事故資料建構與條件式空間限制

原來源schema明載事故datum未認證。依學生補充授權，先有限查閱[官方資料頁](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)、[中央目錄](https://data.gov.tw/dataset/130110)與其[112.7.1後空白代碼表](https://www-ws.gov.taipei/001/Upload/467/relfile/32284/5040008/7ddb52e9-ebae-4834-b41a-5f41d5074279.pdf)，仍未取得明確datum或實際定位誤差；官方PDF與原碼表bytes相同。工作坐標假設不冒充認證CRS。CP02在新微觀Outcome讀取前凍結分類／車種／方向與三距離；不依成功數挑假設。

所有755事件有原工作坐標，不等於位置可靠。10／20／30m選定道路／調查路口排他候選33／10／1，歧義610／713／738。所有情境合755；多路、分離／平行線、grade／匝道、共界及Node複合體保留，沒有最近道路強派。原SHP各類道路（含支路／服務道路）皆作競爭候選，不為增加配對數事後刪類。較大半徑可使單一候選轉歧義，非哪個距離較準的驗證。**主要距離PRIMARY_DISTANCE_UNRESOLVED；可靠道路歸屬未授予。** 本文所有道路／調查路口數都是條件式分類，不能當已認證道路事故件數。

749件第一當事人可依官方民用B01/B02/B03/B11/B12/B13、普通機車C03/C04/C05子群分類，6件原空白。這些事故車種與原生一般層直進僅PARTIAL；軍車／特種／重機等不混入。全部涉及者無可靠事件鍵，任一涉及僅第一當事人陽性下限，其餘Unknown、共同涉及Unknown，不把未見者當False。755件行向皆UNKNOWN；直行／轉彎碼不是東西南北，不稱北向承德／西向民權東道路事故。原I/O/U與新調查路口附近不是同一分類。

## 8. 四類案例實際結果

### A：光能／雙連

環境RD34.660／34.331、MR皆0、JF9.806／10.600相近；Y75／153、mu103.250／114.920。原總差78，但10m條件式共享選定道路與路口3／2，雙連−光能−1；非端點差0、其他道路候選+24、範圍外+1、歧義+54，合78。20／30m歧義差72／77。不能可靠判定差距集中哪條道路，更不能把全里殘差分派承德。共享代理及兩里有效長455.045／314.942m並不控制全里交通。見ATER5 Case A卡、圖12及原全部距離帶符號表。

### B：恆安／行仁

環境D_env約.44847、D_max約.85030，原七變數實值及差見ATER5環境表；不是完全相同環境。三個合格2025範圍如下；未加入不合格早峰機車。

{b[['calendar_year','metric','window','hengan_upstream','hengan_downstream','xingren_upstream','xingren_downstream','hengan_proxy','xingren_proxy','difference','ratio']].to_markdown(index=False)}

恆安上下游06-26／06-12、行仁06-12／06-12；同星期四差14日，W14非E0非同步。全里2025同鐘點AM4／15、PM11／5，AM背景與較高小型車代理反向；各第一當事人車種子群另列，不把全車種數當相應車種分子。

{bbc.to_markdown(index=False)}

10m條件式同鐘點物理候選AM1／0、PM1／1，車種第一當事人及未知另表；20／30m無排他選定分類而非無真實道路事故。來源、空間、方向、車種、年與日期分母不相容，無法確認活動較高是否伴隨同向同車種道路事故較多。反向AM只稱CONTEXT_ONLY／COUNTER_PATTERN，不稱顯著或因果反證。2024僅獨立背景，不借2025代理解釋年度流量。

### C1：龍泉／古莊

MR0／.308827、JF9.539829／6.813713，MR核心標準差差約2.894451；RD37.720／36.854，另有人口與年齡差，不主觀判「結構更複雜」。兩里共享同一原生來源，長290.466／254.220m，Y40／102。10m物理候選0／2、20m0／2、30m0／0，歧義很多，不能宣稱MR造成道路差。

2024兩端05-23同日仍未證同步；2025兩端06-25／09-09差76日。C-FULL兩年40／102；C-SAMEDAY只2024為18／47，古莊較多排序維持。排除2025也排除一個年度，不能隔離日期落差效果。完整時段／第一當事人／每個距離均在ATER5保存，不能把共享來源叫全里暴露控制。

### D：龍門

Y172、mu172.071032、Raw Residual約−.071、OFR.999587，只是全里樣本內擬合接近。24 MAIN觀測、其中16 STRICT；MAIN物理線聯集702.259m、STRICT513.837m，單一來源長188.422–258.711m。兩年／兩車種／兩窗與E/W原生方向分列，但事故方位未知，不生造東西向事故。兩套範圍對同172件背景各自分類，不相加。與C1部分來源共享，不能視為獨立控制。龍門里不是控制組，不是低風險行政里，也不是樣本外預測成功的證據。近全里擬合不證道路／路口／車種／時間機制已說明。

## 9. 跨案例證據與不能回答的問題

{cross[['case_type','research_question','evidence_qualification','support','counterevidence']].to_markdown(index=False)}

四類互補的是問題與資料限制，不是效果估計。原宏觀道路點方向與部分個案相容，也有MR不同比例目標、B AM反向、A空間差無法定位等Mixed／Counter／Unresolved。沒有新統計檢定，不平均四類案例，也不以時窗／車種／年份／來源列數推算有效N。原士林四里仍提供前半部模型界限，沒有被新七里「解釋」。

## 10. 十項Finding與完整限制

{evidence[['evidence_id','research_question','actual_result','evidence_qualification']].to_markdown(index=False)}

完整限制清冊包括缺全年暴露、端點代理、日期非同步、未測天氣／速度／號誌／活動／需求、datum／精度／平行立交／共界、事件鍵與全當事人、車種／方向／同鐘點尺度、114非代表、七里目的性與部分Outcome-aware、已知結果後日期修訂、來源相依、原四里無Q1、樣本內殘差、原空間／時間Orange、無個人風險與因果識別。任何未知不補0；任何0觀測或資格數不能當真實交通／風險0。

## 11. 政策及後續研究意涵

可由實際缺口支持的是：公布datum與定位誤差、可合法連結的匿名穩定事件鍵、穩定年度站點與同窗調查、方向／車種／車道／轉向定義、跨尺度資料分層及保留反向／未知。這是資料與診斷治理需求，不能按某里事故多就認定較危險，不能估某工程會降低特定比例事故，也未授權新資料或研究擴張。

## 12. 結論、重現與交付

原保存模型揭示道路與人口環境的條件平均關聯；士林案例呈現個案差距及Mixed Evidence。局部交通來源帶來具名活動差異與來源／日期限制，七里實際建構確認755操作性事件，但無法取得已認證道路歸屬、行向或完整涉及者。故本研究可提供多尺度、支持與反向兼具的描述性證據，尚不能解釋交通機制、殘差成因或個人事故風險。

來源pins、22張新／沿用圖、表索引、10 Finding導覽、20項直接回答及簡報逐頁素材均可追溯。Review Notebook只讀保存彙整及無事件點圖，不重新GIS／交通解析／事故清理／模型。精確事件、完整當事人、原GIS／PBF／照片及原士林含事故點海報本機HOLD；政府來源例外與OSM ODbL分開，沒有新增全面再散布認證。三階段只本地封存及後續發布提案，不建立正式副本或操作Git。正式87%，P21 STOP；原Yellow／B及Orange保持，等待人工接受。
'''
 write(D/'ATER_6_Integrated_Research_Report.md',report)
 index=['# ATER-6 — Finding導覽\n\n完整方法與限制先讀[整合報告](ATER_6_Integrated_Research_Report.md)。所有空間Finding均條件式，可靠道路歸屬未授予。\n']
 figmap={'F01':'04_macro_saved_point_estimates.png','F02':'05_macro_location_temporal.png','F03':'06_shilin_pair_A_aggregate.png','F04':'08_traffic_candidate_flow.png','F05':None,'F06':None,'F07':None,'F08':None,'F09':'17_integrated_evidence_matrix.png','F10':'18_limitations_and_implications.png'}
 for _,r in evidence.iterrows():
  index.append(f"## {r.evidence_id} — {r.research_question}\n\n{r.actual_result}\n\n資格：{r.evidence_qualification}。限制：{r.limitations}\n\n表：`{r.source_tables}`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。\n")
 write(D/'ATER_6_Finding_Index.md','\n'.join(index))
 slides=[
 ('研究問題與三層設計','平均關聯、模型界限與有限交通案例是不同層次','G01','456／原四里／新七里','不合成11里交通樣本'),
 ('全市資料與分母','原S0與傷亡／位置有效分母不同','G02/G03','44212／58663／44211；位置有效44197','設籍人口非暴露人口'),
 ('道路環境條件關聯','原保存RD/MR/JF點估計','G04','CMR1.299476／1.080283／1.030091','Orange；非因果或顯著性'),
 ('時位異質性與尺度','件數、比例、每時量分開','G05','JF I/O1.042389／1.009717；T1非AM','正式CI/p保持NA'),
 ('名山／天和','總量差大，路口比例接近','G06','112/19；mu75.317/71.004；68.75/68.42%','Illustrative，不是JF因果'),
 ('新安／翠山','Mixed Evidence與不同模型目標','G07','29/6；MR11.91/0%；路口41.38/33.33%','翠山6件，0非真實風險0'),
 ('為何有限交通代理','取得語意資格比道路數重要','G08','原104＋新10＝114；22路104配對','無AADT/VKT/全年暴露'),
 ('日期與來源','W14讓比較機會增加，但不是E0','G09','B14天；C1 76天','日期修訂不是完全盲選'),
 ('七里與選擇理由','A/B/C1/D問題互補','G10/G11','七里755事故','目的性，不是全市代表'),
 ('配對資格先說清楚','datum／精度與方向未知','G19/G20/G22','候選33/10/1；歧義610/713/738','可靠道路歸屬未授予，主距離未解'),
 ('A：78件差距','帶符號分解仍主要在歧義','G12','10m−1/0/+24/+1/+54＝78','不把殘差分道路'),
 ('B：三項交通差','保存原端點及W14日期','G13','9721/6037；1534.5/987.5；2018/1413.5','同層級端點平均，非全年流量'),
 ('B：反向背景','較高代理不保證較高同鐘點事故','G14','2025全里AM4/15、PM11/5','全里／道路、日期／方向不相容'),
 ('C1：共享與差異','2024-only排序維持，不能隔離日期效果','G15','40/102→18/47；MR0/.308827','共享不是暴露控制'),
 ('D：近擬合參考','總量接近不證子類機制','G16','172/mu172.071；24MAIN/16STRICT','非控制／低風險／樣本外'),
 ('宏微證據整合','支持、Mixed、反向及未解並列','G17/G21','21來源依賴里對','不計有效N或平均效果'),
 ('限制與政策需求','定位、事件鍵與調查標準化','G18','749第一當事人可判、6未知、755行向未知','不估工程降事故百分比'),
 ('結論與待審','交通資料有背景價值，沒有直接效果識別','G01/G17','三階段本地驗證及封存提案','人工接受／Git另授權；87%，P21STOP')]
 table(D/'presentation_slide_registry.csv',[dict(slide=i+1,title=a,core_message=b,figures=c,values=d,limits=e) for i,(a,b,c,d,e) in enumerate(slides)])
 write(D/'ATER_6_Presentation_Storyline.md','# ATER-6 — 大學研究報告簡報敘事\n\n下表提供逐頁實際數值、圖索引及必須同頁保留的限制，不建立正式PPT。\n\n'+load(D/'presentation_slide_registry.csv').to_markdown(index=False)+'\n')
 tables=[]
 for p in sorted(D.glob('*.csv')):tables.append(dict(table=p.name,title=p.stem,source_scope='Saved original results or sealed ATER-5 synthesis; pins / integrated report specify exact original',sha256=sha(p),rows=len(load(p)),denominator='See explicit dataset / variable definitions; overlapping groups and repeated scenarios not additive',publication='PENDING_FILE_REVIEW'))
 for root,n in [(E4,'village_accident_reconciliation.csv'),(E4,'spatial_sensitivity_city_case_totals.csv'),(E5,'case_A_accident_gap_decomposition.csv'),(E5,'case_B_compatible_accident_background.csv'),(E5,'case_C1_same_day_sensitivity.csv'),(E5,'case_D_strict_main_scope_comparison.csv')]:
  tables.append(dict(table=Path(os.path.relpath(root/n,D)).as_posix(),title=n,source_scope='Exact sealed stage dependency',sha256=sha(root/n),rows=len(load(root/n)),denominator='Original saved table definitions',publication='PENDING_FILE_REVIEW'))
 table(D/'final_table_registry.csv',tables)
 notebook(D,'ATER6_Review.ipynb',['review_macro_village_background.csv','original_burden_effects.csv','original_shilin_case_preservation_registry.csv','review_final_seven_case_summary.csv','integrated_research_evidence_registry.csv','research_question_answer_registry.csv'],figs,'原宏觀條件點關聯與士林Mixed Evidence保留；七里755事件對帳、空間僅條件式；B背景反向、C1單年情境、D範圍限制均保存，未建立直接交通效果。','ATER-6')
 cp(D,23,[D/'ATER_6_Integrated_Research_Report.md',D/'ATER_6_Finding_Index.md',D/'ATER_6_Presentation_Storyline.md',D/'final_figure_registry.csv',D/'final_table_registry.csv',D/'ATER6_Review.ipynb'],'Independent actual-result and semantic verification; core seal then CP25 proposal')
 print('CP23: complete integrated report, 10 Finding themes, 18-slide storyline, 22-figure Review prepared')
if __name__=='__main__':main()
