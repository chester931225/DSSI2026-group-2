# 都市空間異質性與交通事故型態之關聯：臺北市行政里研究整合

ATER-6，更新：2026-12-06T14:48:23.637601+08:00。本報告整合已保存的宏觀結果、原士林四里與本輪固定七里實際描述。**有限局部交通資料增加了具名來源、日期及案例背景，但尚未證明交通活動解釋殘差，也未建立可靠同向道路事故關聯或交通暴露事故率。** 技術驗證以最終JSON為準，研究接受仍待學生／ChatGPT／教授及全組各自審查。

## 1. 研究問題與架構

本研究問：臺北市不同都市道路與人口環境，如何對應事故負擔、位置與時間型態；宏觀模型不能充分描述的里際差距，能否由有限局部交通活動資料提供補充背景？三層設計是全市456里、原Unit7.6士林四里、新接受交通七里。它們的選樣制度、單位、日期及資料支持域不同，不能合成11里交通樣本或推估平均處理效果。原四里不因後半部資料缺口而移除。

![研究架構](figures/01_research_framework.png)

## 2. 資料、母體與方法

固定2024–2025、731日、456里／12區；原觀測事故44,212、受傷觀測人次58,663、有效受傷事故44,211。未知位置15件保留總量，位置有效44,197。不修改S0、原里歸屬、固定界洞／重疊、原六類MR及218正旗標。人口是設籍存量，不是道路暴露人口。道路為固定2025-01-01快照，不是兩套歷史路網。

宏觀使用已保存的原PPML及比例模型點估計、條件平均及原推論資格，沒有重fit。核心C7B-Y1-JF的log條件平均含RD、MR、普通JF、人口密度、高齡／幼年比例、自由log面積係數及行政區固定效果（原參照63000010）；無area-time offset。其他原面積／時間或有效事故分母目標另列，不與件數或交通暴露目標混同。所有新分析只有固定來源的描述／彙整與條件式搜索，沒有新檢定、CI、Bootstrap、Monte Carlo或權重。

七里原755件可用原研究鍵逐筆對帳，但該鍵是來源年＋SHA＋原第一當事人CSV列，不是官方唯一事故ID。受傷觀測人次1,031、有效事故755；原始空白不補0。第一當事人不等於事故責任人。原當事人資料缺可靠全事件鍵，不以同時同地硬接。

## 3. 全市宏觀研究

### 3.1 事故負擔與原條件關聯

| variable             |   increment |      CMR |   CMR_percent |       AME |   N |
|:---------------------|------------:|---------:|--------------:|----------:|----:|
| population_density   |    10000    | 0.811615 |     -18.8385  | -20.2375  | 456 |
| elderly_ratio        |        0.1  | 1.09141  |       9.14135 |   8.48111 | 456 |
| children_ratio       |        0.05 | 1.1928   |      19.2798  |  17.0936  | 456 |
| osm_road_density     |        5    | 1.29948  |      29.9476  |  25.3987  | 456 |
| osm_major_road_ratio |        0.1  | 1.08028  |       8.02826 |   7.48721 | 456 |
| junction_frequency   |        1    | 1.03009  |       3.00907 |   2.87444 | 456 |

這些是原增量下的條件平均比及樣本平均邊際量，單位各異。RD+5的原CMR約1.299476，MR+10pp約1.080283，JF+1約1.030091；控制其他保存環境與行政區後的點方向不代表因果，也不是個人事故風險。設籍人口密度、高齡及幼年比例的原點方向與幅度同表完整保留，不從候選結果另選模型。原Y1–Y4各尺度及其他原規格完整見original_burden_effects.csv；不只報告方向相符的核心三係數。

| model_id   | outcome                 | family   |   N |   outcome_mean | point_qualified   |
|:-----------|:------------------------|:---------|----:|---------------:|:------------------|
| C7B-Y1-JF  | observed_accident_count | PPML     | 456 |        96.9561 | True              |
| C7B-Y2-JF  | injuries_observed_sum   | PPML     | 456 |       128.647  | True              |
| C7B-Y3-JF  | observed_accident_count | PPML     | 456 |        96.9561 | True              |
| C7B-Y4-JF  | injuries_observed_sum   | PPML     | 456 |       128.647  | True              |

空間負擔（件／km²年）、單件有效事故受傷觀測人次與原件數，是不同Outcome及分母。沒有全市一致全年交通量，不把任何面積尺度稱為交通暴露事故率。

### 3.2 位置、時段與人口情境

| variable             |   increment |   V_CMR |   I_CMR |   O_CMR |   fraction_AME_pp |
|:---------------------|------------:|--------:|--------:|--------:|------------------:|
| osm_road_density     |         5   | 1.29948 | 1.31317 | 1.28246 |         1.61516   |
| osm_major_road_ratio |         0.1 | 1.0803  | 1.07167 | 1.09031 |         0.0885505 |
| junction_frequency   |         1   | 1.03002 | 1.04239 | 1.00972 |         1.65148   |

JF的路口／非路口原CMR約1.042389／1.009717，點方向與大小不同，未取得正式跨模型顯著差異資格。最後一欄是原**直接fractional模型參照**AME，不是由I/O件數模型新推導的比例；MR的不同fractional目標亦有不同方向，不能混用。

| model_id                  | variable   |   saved_fractional_AME_percentage_points | interpretation                                                                                    | formal_p   |
|:--------------------------|:-----------|-----------------------------------------:|:--------------------------------------------------------------------------------------------------|:-----------|
| F-intersection_ratio-S3-E | MR +10pp   |                               -1.57695   | Different direct fractional model target; do not call this a count-derived composition derivative |            |
| EXT-I2-intersection       | MR +10pp   |                                0.0885505 | Different direct fractional model target; do not call this a count-derived composition derivative |            |
| EXT-I2-JU-intersection    | MR +10pp   |                               -0.0312253 | Different direct fractional model target; do not call this a count-derived composition derivative |            |

T1–T5原全市件數7,406／20,455／6,659／5,578／4,114；各窗3／8／2／3／8小時不同。原RD+5時段CMR百分比約28.29／29.03／35.13／29.78／29.51；相對係數最大不等於每時絕對增加最多。平日Mon–Fri原523日、週末208日，與辦公日曆日型不同；逐變數CMR、AME、有限差異及每日期／小時尺度保存在original_temporal_effects、original_weekday_weekend_effects。時位10格與量測／年度的全部原保存點保留於original_joint_time_location_effects，不把多格同向當多個獨立研究。

07–09另由原A1/T24確認2024的3,258、2025的3,350，合6,608；T1是06–09的7,406，不乘2/3。原空間與時間推論Orange／DIAGNOSTIC_ONLY保持，原正式SE／CI／p不恢復。既有Unit7.7方法資格表僅引用，不重跑任何模擬或模型。

## 4. 原士林四里：保留模型解釋界限與混合證據

|   village_id | village_name   | district_name   | pair   |       RD |       MR |      JF |   observed_accidents |   saved_conditional_mean |   raw_residual |   intersection_count |   nonintersection_count |   location_valid_count |   intersection_share | updated_114   | traffic_Q1   | evidence_qualification     | not_a_traffic_case   |
|-------------:|:---------------|:----------------|:-------|---------:|---------:|--------:|---------------------:|-------------------------:|---------------:|---------------------:|------------------------:|-----------------------:|---------------------:|:--------------|:-------------|:---------------------------|:---------------------|
|   6301100026 | 名山里         | 士林區          | A      | 19.4139  | 0        | 9.84502 |                  112 |                  75.3171 |        36.6829 |                   77 |                      35 |                    112 |             0.6875   | False         | False        | ILLUSTRATIVE_COMPATIBILITY | True                 |
|   6301100039 | 天和里         | 士林區          | A      | 18.4651  | 0        | 8.00914 |                   19 |                  71.0036 |       -52.0036 |                   13 |                       6 |                     19 |             0.684211 | False         | False        | ILLUSTRATIVE_COMPATIBILITY | True                 |
|   6301100045 | 新安里         | 士林區          | B      |  6.96465 | 0.119092 | 3.8137  |                   29 |                  80.0124 |       -51.0124 |                   12 |                      17 |                     29 |             0.413793 | False         | False        | MIXED_EVIDENCE             | True                 |
|   6301100050 | 翠山里         | 士林區          | B      |  5.79824 | 0        | 3.4925  |                    6 |                  62.8914 |       -56.8914 |                    2 |                       4 |                      6 |             0.333333 | False         | False        | MIXED_EVIDENCE             | True                 |

名山／天和原JF約9.845／8.009，事故112／19，比值約5.89；mu75.317／71.004僅約1.06倍。路口比例68.75%／68.42%相近，不能改寫為強烈組成差。這是Illustrative Compatibility及條件平均解釋界限，不能說JF造成93件差。

新安／翠山MR約11.91%／0%，事故29／6、mu80.012／62.891；路口比例41.38%／33.33%。原Mixed Evidence完整保留：件數與部分正向MR點方向相容，而比例比較與不同模型目標並不一致；不宣稱所有比例模型都與個案同向或反向。翠山僅6件，某時段0是觀測0，不是真實風險0。四里均不屬114且Q1=False，沒有把新七里交通代理替代它們。

原Poster-Pair-A/B含精確事故點，本輪只在受控來源保留引用，不嵌入候選發布Notebook；新圖06／07從原里級彙整重新畫成無事件點的比較圖，沒有改原海報。

## 5. 為何引入交通活動，及其資料可行性

宏觀道路／人口模型描述平均關聯，但相似環境里的事故仍可能不同。交通活動、速度、號誌、土地使用、旅次需求、天氣及活動等都是可能因素；本研究實際增加的只有具名局部原生事件代理，其他因素沒有被驗證。

TV-P1的Yellow及TV-P1R B語意審查，逐步區分車道、車種、直進／二段式、公車專用與PCU。ATER1做道路覆蓋metadata，2／2B／2C建立原Node–Way有限代理並擴至原104里；3.1審用途，3.1B指出地理與支持域缺口，3.1C最後12站年補入內湖2、文山5、士林3。延平北失敗及承德條件車道限制不刪。最後114里、22道路、104有向來源配對、62.647km為幾何代理，不是監測長或全年交通量；104配對與原104里是不同單位。

上下游端點平均(Qup+Qdown)/2只在原道路、年、方向、車種、固定窗及有序日期範圍使用。異日／未測支路不補0、不強制守恆；普通機車直進不是獨立旅次。PCU無跨站一致換算，不與輛數混合。原2580里內局部加權層不與新增端點均值混用，不加新權重。EI022 A與EI064 D語意警告、未調整計數NA保持。

114含原104及新增10，覆蓋12區仍不具全市代表性。最低RD及最大里面積尾端未突破，原中心三區64／104，補後64／114。原Q6全市40精確範圍／88 lineage及池內8里對不改，不能當獨立樣本。E0／W14等日期敏感度是已知原結果後的修訂，不能回稱整體盲選；W14不等於原Q6或同步。

## 6. 案例選擇與實際適用範圍

| scenario   |   env |   max |   mu |   acc_ratio |   acc_gap |   traffic_ratio |   road_gap |   length |   ofr_low |   ofr_high |   resid | threshold_origin                                      |
|:-----------|------:|------:|-----:|------------:|----------:|----------------:|-----------:|---------:|----------:|-----------:|--------:|:------------------------------------------------------|
| STRICT     |  0.35 |  0.75 | 1.15 |        2    |        30 |            1.5  |       1.5  |      200 |      0.95 |       1.05 |       5 | Explicit student prompt; not statistical or optimized |
| MAIN       |  0.5  |  1    | 1.25 |        1.5  |        20 |            1.25 |       1    |      100 |      0.9  |       1.1  |      10 | Explicit student prompt; not statistical or optimized |
| RELAXED    |  0.75 |  1.5  | 1.5  |        1.25 |        10 |            1.15 |       0.75 |       50 |      0.8  |       1.2  |      20 | Explicit student prompt; not statistical or optimized |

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

|   calendar_year | metric                                     | window   |   hengan_upstream |   hengan_downstream |   xingren_upstream |   xingren_downstream |   hengan_proxy |   xingren_proxy |   difference |   ratio |
|----------------:|:-------------------------------------------|:---------|------------------:|--------------------:|-------------------:|---------------------:|---------------:|----------------:|-------------:|--------:|
|            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |              7832 |               11610 |               5851 |                 6223 |         9721   |          6037   |       3684   | 1.61024 |
|            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |              1732 |                1337 |               1142 |                  833 |         1534.5 |           987.5 |        547   | 1.55392 |
|            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |              2007 |                2029 |               1604 |                 1223 |         2018   |          1413.5 |        604.5 | 1.42766 |

恆安上下游06-26／06-12、行仁06-12／06-12；同星期四差14日，W14非E0非同步。全里2025同鐘點AM4／15、PM11／5，AM背景與較高小型車代理反向；各第一當事人車種子群另列，不把全車種數當相應車種分子。

|   year | metric                                     | window   | qualification                                                                                                     |   hengan_all_same_clock |   hengan_first_party_group_true |   hengan_first_party_group_false |   hengan_first_party_group_unknown |   xingren_all_same_clock |   xingren_first_party_group_true |   xingren_first_party_group_false |   xingren_first_party_group_unknown |
|-------:|:-------------------------------------------|:---------|:------------------------------------------------------------------------------------------------------------------|------------------------:|--------------------------------:|---------------------------------:|-----------------------------------:|-------------------------:|---------------------------------:|----------------------------------:|------------------------------------:|
|   2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    | Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment |                      11 |                               8 |                                3 |                                  0 |                        5 |                                3 |                                 2 |                                   0 |
|   2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    | Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment |                       4 |                               1 |                                2 |                                  1 |                       15 |                                4 |                                11 |                                   0 |
|   2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    | Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment |                      11 |                               2 |                                9 |                                  0 |                        5 |                                2 |                                 3 |                                   0 |

10m條件式同鐘點物理候選AM1／0、PM1／1，車種第一當事人及未知另表；20／30m無排他選定分類而非無真實道路事故。來源、空間、方向、車種、年與日期分母不相容，無法確認活動較高是否伴隨同向同車種道路事故較多。反向AM只稱CONTEXT_ONLY／COUNTER_PATTERN，不稱顯著或因果反證。2024僅獨立背景，不借2025代理解釋年度流量。

### C1：龍泉／古莊

MR0／.308827、JF9.539829／6.813713，MR核心標準差差約2.894451；RD37.720／36.854，另有人口與年齡差，不主觀判「結構更複雜」。兩里共享同一原生來源，長290.466／254.220m，Y40／102。10m物理候選0／2、20m0／2、30m0／0，歧義很多，不能宣稱MR造成道路差。

2024兩端05-23同日仍未證同步；2025兩端06-25／09-09差76日。C-FULL兩年40／102；C-SAMEDAY只2024為18／47，古莊較多排序維持。排除2025也排除一個年度，不能隔離日期落差效果。完整時段／第一當事人／每個距離均在ATER5保存，不能把共享來源叫全里暴露控制。

### D：龍門

Y172、mu172.071032、Raw Residual約−.071、OFR.999587，只是全里樣本內擬合接近。24 MAIN觀測、其中16 STRICT；MAIN物理線聯集702.259m、STRICT513.837m，單一來源長188.422–258.711m。兩年／兩車種／兩窗與E/W原生方向分列，但事故方位未知，不生造東西向事故。兩套範圍對同172件背景各自分類，不相加。與C1部分來源共享，不能視為獨立控制。龍門里不是控制組，不是低風險行政里，也不是樣本外預測成功的證據。近全里擬合不證道路／路口／車種／時間機制已說明。

## 9. 跨案例證據與不能回答的問題

| case_type   | research_question                                                | evidence_qualification   | support                                                                                                        | counterevidence                                                                                                                |
|:------------|:-----------------------------------------------------------------|:-------------------------|:---------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------|
| A           | Where is the signed 78-event gap?                                | SENSITIVITY_DEPENDENT    | Full-village gap reproduced; spatial allocation unresolved                                                     | Selected shared-road conditional difference is -1 at 10m, 0 at 20/30; no reliable road difference established                  |
| B           | Does higher local traffic accompany higher compatible accidents? | CONTEXT_ONLY             | Traffic activity contrast exists in its saved source/date scope                                                | AM whole-village count has opposite direction; physical candidates tied/unstable, not a confirmed traffic-accident association |
| C1          | Shared proxy and different environment?                          | MIXED_EVIDENCE           | Environment contrast and same-source identity confirmed; whole-village ordering preserved in 2024-only context | Conditional road candidates sparse and distance-sensitive; other environmental differences remain; not causal isolation        |
| D           | What does close model fit establish?                             | OBSERVED_DESCRIPTIVE     | Useful sample-in descriptive reference and qualified saved traffic scopes                                      | Direction unknown and conditional road attribution prevent calibrated road-risk comparison                                     |

四類互補的是問題與資料限制，不是效果估計。原宏觀道路點方向與部分個案相容，也有MR不同比例目標、B AM反向、A空間差無法定位等Mixed／Counter／Unresolved。沒有新統計檢定，不平均四類案例，也不以時窗／車種／年份／來源列數推算有效N。原士林四里仍提供前半部模型界限，沒有被新七里「解釋」。

## 10. 十項Finding與完整限制

| evidence_id   | research_question              | actual_result                                                                                                                      | evidence_qualification     |
|:--------------|:-------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------|:---------------------------|
| F01           | 道路環境與事故負擔的條件關聯   | 原C7B-Y1-JF：RD+5 CMR1.299476，MR+10pp1.080283，JF+1 1.030091；不同負擔尺度另列原Y2–Y4                                             | CONDITIONAL_ASSOCIATION    |
| F02           | 事故位置、時段與尺度異質性     | JF路口CMR1.042389、非路口1.009717；RD各T5點估計約28.29/29.03/35.13/29.78/29.51%；時段長度不同，絕對與相對量不同                    | CONDITIONAL_ASSOCIATION    |
| F03           | 宏觀模型的個案解釋界限         | 名山/天和112/19、mu75.317/71.004且路口比例68.75%/68.42%接近；新安/翠山29/6、MR11.91%/0%保留Mixed Evidence                          | MIXED_EVIDENCE             |
| F04           | 為何只用有限端點代理           | 最終114里、22路104有向配對、62.647km；不是全年全里交通量。端點平均只為一般層直進原生事件                                           | CONTEXT_ONLY               |
| F05           | 相似環境下的78件事故差距在哪   | 全里75/153、差78。10m條件式調查路口差−1、非端點差0、其他候選+24、歧義+54；20/30m歧義+72/+77                                        | SENSITIVITY_DEPENDENT      |
| F06           | 不同局部活動與事故背景是否相應 | 恆安/行仁MC-PM9721/6037，小型AM1534.5/987.5、PM2018/1413.5；2025全里同鐘點AM4/15、PM11/5。AM背景方向相反                           | COUNTER_PATTERN            |
| F07           | 共享代理下的環境與事故差異     | MR0/0.308827、JF9.539829/6.813713。全里40/102；僅2024同日情境18/47，排序維持                                                       | MIXED_EVIDENCE             |
| F08           | 全里近擬合能提供何種參考       | 龍門172，mu172.071032，OFR0.999587。24 MAIN／16 STRICT；MAIN物理線702.259m、STRICT513.837m                                         | OBSERVED_DESCRIPTIVE       |
| F09           | 宏觀與微觀是否互補             | 宏觀原點估計可描述條件平均；原四里呈現模型落差，新七里提供局部來源與反向背景。原模型沒有道路層條件平均，微觀不能驗證其道路因果機制 | ILLUSTRATIVE_COMPATIBILITY |
| F10           | 哪些資料與政策需求可由結果支持 | 755事件皆有工作座標但datum/精度未認證；10/20/30選定道路／路口排他候選33/10/1、歧義610/713/738；無已認證可靠歸屬資格                | UNRESOLVED                 |

完整限制清冊包括缺全年暴露、端點代理、日期非同步、未測天氣／速度／號誌／活動／需求、datum／精度／平行立交／共界、事件鍵與全當事人、車種／方向／同鐘點尺度、114非代表、七里目的性與部分Outcome-aware、已知結果後日期修訂、來源相依、原四里無Q1、樣本內殘差、原空間／時間Orange、無個人風險與因果識別。任何未知不補0；任何0觀測或資格數不能當真實交通／風險0。

## 11. 政策及後續研究意涵

可由實際缺口支持的是：公布datum與定位誤差、可合法連結的匿名穩定事件鍵、穩定年度站點與同窗調查、方向／車種／車道／轉向定義、跨尺度資料分層及保留反向／未知。這是資料與診斷治理需求，不能按某里事故多就認定較危險，不能估某工程會降低特定比例事故，也未授權新資料或研究擴張。

## 12. 結論、重現與交付

原保存模型揭示道路與人口環境的條件平均關聯；士林案例呈現個案差距及Mixed Evidence。局部交通來源帶來具名活動差異與來源／日期限制，七里實際建構確認755操作性事件，但無法取得已認證道路歸屬、行向或完整涉及者。故本研究可提供多尺度、支持與反向兼具的描述性證據，尚不能解釋交通機制、殘差成因或個人事故風險。

來源pins、22張新／沿用圖、表索引、10 Finding導覽、20項直接回答及簡報逐頁素材均可追溯。Review Notebook只讀保存彙整及無事件點圖，不重新GIS／交通解析／事故清理／模型。精確事件、完整當事人、原GIS／PBF／照片及原士林含事故點海報本機HOLD；政府來源例外與OSM ODbL分開，沒有新增全面再散布認證。三階段只本地封存及後續發布提案，不建立正式副本或操作Git。正式87%，P21 STOP；原Yellow／B及Orange保持，等待人工接受。


## 最終技術補充：30m候選完整性

ATER6獨立對所有背景原線逐一計距，發現原ATER4索引的近似圓形buffer預篩漏了3筆距離29.978–29.997m候選；原8,336筆候選原表／seal保持，新增完整8,339筆清冊與3筆差異在evidence/spatial_candidate_completeness（事件層HOLD）。以完全候選集合及另一套連通檢核獨立核對全部2,781分類，全部不變；3筆受影響事件原本及補充後皆AMBIGUOUS。所有事故件數、A78分解、B、C1、D結論與10/20/30規格均不改。

原ATER4／5封存不覆寫；**最後完整道路候選必須連同本補充讀取**。這是技術候選完整性更正，不是新事故／道路擴樣或事後換距離。原整合報告未補充版本亦保存在本輪history。最終驗證核對原表的全部列與新3列，沒有刪觀測或改原expected。
