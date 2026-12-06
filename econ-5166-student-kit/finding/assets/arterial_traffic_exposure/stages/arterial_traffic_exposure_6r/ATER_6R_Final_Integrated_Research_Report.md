# ATER-6R — 都市空間異質性與交通事故型態之關聯：臺北市行政里最終整合

更新：2026-12-06T17:10:02.409631+08:00。本輪是已知原ATER-4／5／6結果後的最後有限探索修訂，**不是完全事前、盲選或確認性分析**。宏觀模型仍為研究核心；新接近性與SCI增加描述資訊，未提高可靠道路歸屬或因果資格。技術驗證及seal另見最終JSON，研究接受待ChatGPT及學生審查。

## 1. 研究問題

道路、人口環境如何對應事故負擔、位置與時段？原平均條件關聯以外的里際差距，有限局部交通活動及空間分布能補充什麼？問題從「事故確定歸哪條路」分開延伸為「既有工作座標與搜索情境下，是否接近固定代理道路或調查端點」。不得以新問題冒充已修復原道路匹配。

## 2. 研究架構

![修訂研究架構](figures/01_revised_framework.png)

456里宏觀→原士林四里環境案例→模型解釋界限→有限交通資料與114候選→原七里四類→原唯一配對限制→接近性、觀測範圍與SCI補充。三層母體不合併，七里不是更高等級的因果驗證。

## 3. 資料與方法

原2024–25、731日、456里／12區、44,212事故、58,663受傷觀測人次、44,211有效受傷事故、44,197有效位置不變。宏觀原C7B-Y1-JF等保存模型不重fit，原Orange／DIAGNOSTIC_ONLY與SE／CI／p NA保持。新七里原755操作性事件、1031受傷觀測人次、755有效受傷分母不變；原事件鍵非官方唯一事故ID，第一當事人非責任人，原歸里不重新指派。新SCI不除交通代理，不建全年暴露／AADT／VKT、權重、檢定或新模型。

## 4. 全市宏觀研究（原封存數值及定位保留）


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



## 5. 士林四里環境案例（原結果保留）


|   village_id | village_name   | district_name   | pair   |       RD |       MR |      JF |   observed_accidents |   saved_conditional_mean |   raw_residual |   intersection_count |   nonintersection_count |   location_valid_count |   intersection_share | updated_114   | traffic_Q1   | evidence_qualification     | not_a_traffic_case   |
|-------------:|:---------------|:----------------|:-------|---------:|---------:|--------:|---------------------:|-------------------------:|---------------:|---------------------:|------------------------:|-----------------------:|---------------------:|:--------------|:-------------|:---------------------------|:---------------------|
|   6301100026 | 名山里         | 士林區          | A      | 19.4139  | 0        | 9.84502 |                  112 |                  75.3171 |        36.6829 |                   77 |                      35 |                    112 |             0.6875   | False         | False        | ILLUSTRATIVE_COMPATIBILITY | True                 |
|   6301100039 | 天和里         | 士林區          | A      | 18.4651  | 0        | 8.00914 |                   19 |                  71.0036 |       -52.0036 |                   13 |                       6 |                     19 |             0.684211 | False         | False        | ILLUSTRATIVE_COMPATIBILITY | True                 |
|   6301100045 | 新安里         | 士林區          | B      |  6.96465 | 0.119092 | 3.8137  |                   29 |                  80.0124 |       -51.0124 |                   12 |                      17 |                     29 |             0.413793 | False         | False        | MIXED_EVIDENCE             | True                 |
|   6301100050 | 翠山里         | 士林區          | B      |  5.79824 | 0        | 3.4925  |                    6 |                  62.8914 |       -56.8914 |                    2 |                       4 |                      6 |             0.333333 | False         | False        | MIXED_EVIDENCE             | True                 |

名山／天和原JF約9.845／8.009，事故112／19，比值約5.89；mu75.317／71.004僅約1.06倍。路口比例68.75%／68.42%相近，不能改寫為強烈組成差。這是Illustrative Compatibility及條件平均解釋界限，不能說JF造成93件差。

新安／翠山MR約11.91%／0%，事故29／6、mu80.012／62.891；路口比例41.38%／33.33%。原Mixed Evidence完整保留：件數與部分正向MR點方向相容，而比例比較與不同模型目標並不一致；不宣稱所有比例模型都與個案同向或反向。翠山僅6件，某時段0是觀測0，不是真實風險0。四里均不屬114且Q1=False，沒有把新七里交通代理替代它們。

原Poster-Pair-A/B含精確事故點，本輪只在受控來源保留引用，不嵌入候選發布Notebook；新圖06／07從原里級彙整重新畫成無事件點的比較圖，沒有改原海報。



## 6. 交通資料取得與支持域


宏觀道路／人口模型描述平均關聯，但相似環境里的事故仍可能不同。交通活動、速度、號誌、土地使用、旅次需求、天氣及活動等都是可能因素；本研究實際增加的只有具名局部原生事件代理，其他因素沒有被驗證。

TV-P1的Yellow及TV-P1R B語意審查，逐步區分車道、車種、直進／二段式、公車專用與PCU。ATER1做道路覆蓋metadata，2／2B／2C建立原Node–Way有限代理並擴至原104里；3.1審用途，3.1B指出地理與支持域缺口，3.1C最後12站年補入內湖2、文山5、士林3。延平北失敗及承德條件車道限制不刪。最後114里、22道路、104有向來源配對、62.647km為幾何代理，不是監測長或全年交通量；104配對與原104里是不同單位。

上下游端點平均(Qup+Qdown)/2只在原道路、年、方向、車種、固定窗及有序日期範圍使用。異日／未測支路不補0、不強制守恆；普通機車直進不是獨立旅次。PCU無跨站一致換算，不與輛數混合。原2580里內局部加權層不與新增端點均值混用，不加新權重。EI022 A與EI064 D語意警告、未調整計數NA保持。

114含原104及新增10，覆蓋12區仍不具全市代表性。最低RD及最大里面積尾端未突破，原中心三區64／104，補後64／114。原Q6全市40精確範圍／88 lineage及池內8里對不改，不能當獨立樣本。E0／W14等日期敏感度是已知原結果後的修訂，不能回稱整體盲選；W14不等於原Q6或同步。



## 7. 七里選樣標準及適用資格


| scenario   |   env |   max |   mu |   acc_ratio |   acc_gap |   traffic_ratio |   road_gap |   length |   ofr_low |   ofr_high |   resid | threshold_origin                                      |
|:-----------|------:|------:|-----:|------------:|----------:|----------------:|-----------:|---------:|----------:|-----------:|--------:|:------------------------------------------------------|
| STRICT     |  0.35 |  0.75 | 1.15 |        2    |        30 |            1.5  |       1.5  |      200 |      0.95 |       1.05 |       5 | Explicit student prompt; not statistical or optimized |
| MAIN       |  0.5  |  1    | 1.25 |        1.5  |        20 |            1.25 |       1    |      100 |      0.9  |       1.1  |      10 | Explicit student prompt; not statistical or optimized |
| RELAXED    |  0.75 |  1.5  | 1.5  |        1.25 |        10 |            1.15 |       0.75 |       50 |      0.8  |       1.2  |      20 | Explicit student prompt; not statistical or optimized |

完整STRICT／MAIN／RELAXED與原日期定義另表保存，不在本輪重選或調門檻。白話說，A在環境與模型相近下看事故差，B在環境相近及不同來源下看活動差，C1以精確共享來源看核心道路環境差，D為原模型全里近擬合的參考。MAIN A的D_env≤.50、D_max≤1、mu比≤1.25、事故比≥1.5且差≥20、有效長≥100m；B同環境門檻及交通比≥1.25、長≥100m，另有W14對應端點同星期／相容日型且差≤14日；C1核心RD/MR/JF至少一項≥1SD且精確共享、長≥100m；D OFR .9–1.1、絕對差≤10、Q1/2/4及至少100m。這些是操作門檻，不是自然分界或顯著性。

接受A光能／雙連STRICT×E0，B恆安／行仁MAIN×W14，C1龍泉／古莊STRICT×E0，D龍門原STRICT參考資格。D的MAIN24筆只有16筆原STRICT且≥200m，不能全部升格。A/B/C1使用三條既有道路承德／民權東／和平東，沒有擴路或新站；四類角色與原PROPOSED歷史不回寫，現行接受由新決策記錄提供。



原七里A光能／雙連、B恆安／行仁、C1龍泉／古莊、D龍門不重選。事後日期修訂及本次接近性延伸均明示探索性；不將不同交通觀測、版本、車種、年度或巢狀半徑當獨立觀測。

## 8. 原唯一道路分類與競爭候選

原唯一選定33／10／1，歧義610／713／738保持，可靠歸屬資格0、真實道路事故歸屬未解。完整8339候選含原8336加3筆近30m補正，原2781分類均不變。原family去路段部分字串、無名依Way識別，不等於已驗物理街道；同名不硬併、無名不排除。

|   radius_m | candidate_composition   |   events |   external_10m_reference |   difference_from_external |
|-----------:|:------------------------|---------:|-------------------------:|---------------------------:|
|         10 | ONE_NAMED_AND_UNNAMED   |      245 |                      245 |                          0 |
|         10 | ONE_NAMED_ONLY          |       28 |                       28 |                          0 |
|         10 | TWO_OR_MORE_NAMED       |      328 |                      328 |                          0 |
|         10 | UNNAMED_ONLY            |        9 |                        9 |                          0 |
|         20 | ONE_NAMED_AND_UNNAMED   |      193 |                      nan |                        nan |
|         20 | ONE_NAMED_ONLY          |       20 |                      nan |                        nan |
|         20 | TWO_OR_MORE_NAMED       |      499 |                      nan |                        nan |
|         20 | UNNAMED_ONLY            |        1 |                      nan |                        nan |
|         30 | ONE_NAMED_AND_UNNAMED   |      128 |                      nan |                        nan |
|         30 | ONE_NAMED_ONLY          |        5 |                      nan |                        nan |
|         30 | TWO_OR_MORE_NAMED       |      605 |                      nan |                        nan |

多家族568／643／656、平行104／364／464、grade／結構69／124／170是可重疊原因，不加總為事故。原歧義仍接近選定範圍130／198／231件，這是新增維度而非解除歧義。全部755方位UNKNOWN，全涉及未取得，工作Datum與精度未認證。

## 9. 四類空間接近性及候選集合

|   village_id | village_name   | geometry_scope   |   radius_m |   N |   ROAD_ONLY |   SURVEY_ONLY |   BOTH |   NEITHER |   UNKNOWN |   NEAR_SELECTED_SCOPE |   original_unique_selected |   original_ambiguous_near |    P_near |
|-------------:|:---------------|:-----------------|-----------:|----:|------------:|--------------:|-------:|----------:|----------:|----------------------:|---------------------------:|--------------------------:|----------:|
|   6300300012 | 龍泉里         | MAIN             |         10 |  40 |           7 |             0 |      0 |        33 |         0 |                     7 |                          0 |                         7 | 0.175     |
|   6300300012 | 龍泉里         | MAIN             |         20 |  40 |           8 |             0 |      0 |        32 |         0 |                     8 |                          0 |                         8 | 0.2       |
|   6300300012 | 龍泉里         | MAIN             |         30 |  40 |          10 |             0 |      0 |        30 |         0 |                    10 |                          0 |                        10 | 0.25      |
|   6300300014 | 古莊里         | MAIN             |         10 | 102 |          13 |             1 |      1 |        87 |         0 |                    15 |                          2 |                        13 | 0.147059  |
|   6300300014 | 古莊里         | MAIN             |         20 | 102 |          11 |             1 |      4 |        86 |         0 |                    16 |                          2 |                        14 | 0.156863  |
|   6300300014 | 古莊里         | MAIN             |         30 | 102 |          10 |             1 |      5 |        86 |         0 |                    16 |                          0 |                        16 | 0.156863  |
|   6300300041 | 龍門里         | MAIN             |         10 | 172 |          28 |             0 |     13 |       131 |         0 |                    41 |                         12 |                        29 | 0.238372  |
|   6300300041 | 龍門里         | MAIN             |         20 | 172 |          21 |             0 |     29 |       122 |         0 |                    50 |                          5 |                        45 | 0.290698  |
|   6300300041 | 龍門里         | MAIN             |         30 | 172 |          20 |             0 |     36 |       116 |         0 |                    56 |                          0 |                        56 | 0.325581  |
|   6300300041 | 龍門里         | STRICT_D         |         10 | 172 |          22 |             1 |     12 |       137 |         0 |                    35 |                         11 |                        24 | 0.203488  |
|   6300300041 | 龍門里         | STRICT_D         |         20 | 172 |          16 |             5 |     24 |       127 |         0 |                    45 |                          5 |                        40 | 0.261628  |
|   6300300041 | 龍門里         | STRICT_D         |         30 | 172 |          15 |             5 |     31 |       121 |         0 |                    51 |                          0 |                        51 | 0.296512  |
|   6300400010 | 恆安里         | MAIN             |         10 | 115 |          44 |             0 |      7 |        64 |         0 |                    51 |                         10 |                        41 | 0.443478  |
|   6300400010 | 恆安里         | MAIN             |         20 | 115 |          50 |             0 |     10 |        55 |         0 |                    60 |                          0 |                        60 | 0.521739  |
|   6300400010 | 恆安里         | MAIN             |         30 | 115 |          52 |             1 |     14 |        48 |         0 |                    67 |                          1 |                        66 | 0.582609  |
|   6300400025 | 行仁里         | MAIN             |         10 |  98 |          20 |             0 |      4 |        74 |         0 |                    24 |                          4 |                        20 | 0.244898  |
|   6300400025 | 行仁里         | MAIN             |         20 |  98 |          18 |             1 |     11 |        68 |         0 |                    30 |                          3 |                        27 | 0.306122  |
|   6300400025 | 行仁里         | MAIN             |         30 |  98 |          17 |             0 |     15 |        66 |         0 |                    32 |                          0 |                        32 | 0.326531  |
|   6300600008 | 光能里         | MAIN             |         10 |  75 |          14 |             0 |      2 |        59 |         0 |                    16 |                          3 |                        13 | 0.213333  |
|   6300600008 | 光能里         | MAIN             |         20 |  75 |          17 |             0 |      4 |        54 |         0 |                    21 |                          0 |                        21 | 0.28      |
|   6300600008 | 光能里         | MAIN             |         30 |  75 |          18 |             0 |      5 |        52 |         0 |                    23 |                          0 |                        23 | 0.306667  |
|   6300600011 | 雙連里         | MAIN             |         10 | 153 |           9 |             0 |      0 |       144 |         0 |                     9 |                          2 |                         7 | 0.0588235 |
|   6300600011 | 雙連里         | MAIN             |         20 | 153 |          23 |             0 |      0 |       130 |         0 |                    23 |                          0 |                        23 | 0.150327  |
|   6300600011 | 雙連里         | MAIN             |         30 | 153 |          28 |             0 |      0 |       125 |         0 |                    28 |                          0 |                        28 | 0.183007  |

ROAD_ONLY／SURVEY_ONLY／BOTH／NEITHER互斥，UNKNOWN另列。NEAR是前三類聯集，BOTH不重複；MAIN755與D STRICT172另表不相加。163／208／232是接近性而非新增可靠匹配，原歧義可以同時有接近資訊。L非空且全候選目標、U至少一目標，只為候選集合資格計數，不是真實事故界限、置信區間或因果部分識別。原道路家族與選定區段尺度不同，同家族非原邊亦單列。

## 10. 搜索面積、逐觀測與SCI

固定3826有效原邊及所有原端點Node，去重方向／邊／Node後在10／20／30m buffer聯集、裁固定里界，保留道路專屬、端點專屬、重疊、界外及總面。210面積規格以quad_segs256與512收斂核對，最大相對差約1.10e-6，不用2*r*L。接近性仍用原候選ID與精確距離，不以內接buffer截掉邊界事件。755件皆在原里固定面域內，未改歸里；本次點／buffer判定差異0。

SCI=(N_near/N)/(A_near/A)，是相對里面積均勻參照的描述，並非假設事故應均勻。每觀測N限同年、同窗、相應第一當事人；N0／A0或未合格分母NA，N_near0且分母有效可為觀測0但非風險0。**SCI不是交通暴露事故率、個人風險或交通控制效果。** 不平均成里分數。62觀測鍵已驗village＋role＋observation_id唯一，原邊及兩端sites交集界定實際範圍，不拿MAIN代替。

| case_role   | regime                              |   rows |   consistent_rows |   different_rows |   MAIN_only_rows |   reverse_rows |   affected_distinct_events |   affected_observations | reason                                                                     |
|:------------|:------------------------------------|-------:|------------------:|-----------------:|-----------------:|---------------:|---------------------------:|------------------------:|:---------------------------------------------------------------------------|
| A           | ALL_EVENT_OBSERVATION_CONTEXTS      |   5472 |              5472 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| A           | SAME_YEAR_AND_CLOCK                 |    426 |               426 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| A           | SAME_YEAR_CLOCK_FIRST_PARTY_VEHICLE |    183 |               183 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| B           | ALL_EVENT_OBSERVATION_CONTEXTS      |   1917 |              1917 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| B           | SAME_YEAR_AND_CLOCK                 |    153 |               153 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| B           | SAME_YEAR_CLOCK_FIRST_PARTY_VEHICLE |     60 |                60 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| C1          | ALL_EVENT_OBSERVATION_CONTEXTS      |   3408 |              3408 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| C1          | SAME_YEAR_AND_CLOCK                 |    216 |               216 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| C1          | SAME_YEAR_CLOCK_FIRST_PARTY_VEHICLE |     99 |                99 |                0 |                0 |              0 |                          0 |                       0 | MAIN uses union; per-observation uses its own original edges and endpoints |
| D           | ALL_EVENT_OBSERVATION_CONTEXTS      |  12384 |             11224 |             1160 |             1160 |              0 |                         41 |                      24 | MAIN uses union; per-observation uses its own original edges and endpoints |
| D           | SAME_YEAR_AND_CLOCK                 |    972 |               874 |               98 |               98 |              0 |                         15 |                      18 | MAIN uses union; per-observation uses its own original edges and endpoints |
| D           | SAME_YEAR_CLOCK_FIRST_PARTY_VEHICLE |    369 |               334 |               35 |               35 |              0 |                         12 |                      12 | MAIN uses union; per-observation uses its own original edges and endpoints |

三距離原幾何搜索圖皆不含事故點，完整面積、SCI與稀疏N另表。

![10m幾何情境](figures/map_10m_fixed_search.png)

## 11. Case A：78件差額在哪

|   radius_m | proximity_class     |   guangneng |   shuanglian |   signed_shuanglian_minus_guangneng |   full_village_difference |
|-----------:|:--------------------|------------:|-------------:|------------------------------------:|--------------------------:|
|         10 | ROAD_ONLY           |          14 |            9 |                                  -5 |                        78 |
|         10 | SURVEY_ONLY         |           0 |            0 |                                   0 |                        78 |
|         10 | BOTH                |           2 |            0 |                                  -2 |                        78 |
|         10 | NEITHER             |          59 |          144 |                                  85 |                        78 |
|         10 | UNKNOWN             |           0 |            0 |                                   0 |                        78 |
|         10 | NEAR_SELECTED_SCOPE |          16 |            9 |                                  -7 |                        78 |
|         20 | ROAD_ONLY           |          17 |           23 |                                   6 |                        78 |
|         20 | SURVEY_ONLY         |           0 |            0 |                                   0 |                        78 |
|         20 | BOTH                |           4 |            0 |                                  -4 |                        78 |
|         20 | NEITHER             |          54 |          130 |                                  76 |                        78 |
|         20 | UNKNOWN             |           0 |            0 |                                   0 |                        78 |
|         20 | NEAR_SELECTED_SCOPE |          21 |           23 |                                   2 |                        78 |
|         30 | ROAD_ONLY           |          18 |           28 |                                  10 |                        78 |
|         30 | SURVEY_ONLY         |           0 |            0 |                                   0 |                        78 |
|         30 | BOTH                |           5 |            0 |                                  -5 |                        78 |
|         30 | NEITHER             |          52 |          125 |                                  73 |                        78 |
|         30 | UNKNOWN             |           0 |            0 |                                   0 |                        78 |
|         30 | NEAR_SELECTED_SCOPE |          23 |           28 |                                   5 |                        78 |

附近差−7/+2/+5，NEITHER+85/+76/+73，均合78；三距離原差主要不位於本固定代理道路／端點附近，NEITHER不能叫已認證其他道路。共享承德N只為指定日代理，不能控制全里暴露或定位殘差因果來源。

|   radius_m | scope   | variable   | category   |   guangneng |   shuanglian |   signed_shuanglian_minus_guangneng |   calendar_observation_hours |   difference_per_1000_calendar_hours | not_vehicle_hours_or_exposure_rate   |
|-----------:|:--------|:-----------|:-----------|------------:|-------------:|------------------------------------:|-----------------------------:|-------------------------------------:|:-------------------------------------|
|         10 | ALL     | time_class | T1         |          12 |           17 |                                   5 |                         2193 |                             2.27998  | True                                 |
|         10 | ALL     | time_class | T2         |          28 |           65 |                                  37 |                         5848 |                             6.32695  | True                                 |
|         10 | ALL     | time_class | T3         |          13 |           30 |                                  17 |                         1462 |                            11.6279   | True                                 |
|         10 | ALL     | time_class | T4         |           7 |           22 |                                  15 |                         2193 |                             6.83995  | True                                 |
|         10 | ALL     | time_class | T5         |          15 |           19 |                                   4 |                         5848 |                             0.683995 | True                                 |
|         10 | NEAR    | time_class | T1         |           2 |            3 |                                   1 |                         2193 |                             0.455996 | True                                 |
|         10 | NEAR    | time_class | T2         |           7 |            2 |                                  -5 |                         5848 |                            -0.854993 | True                                 |
|         10 | NEAR    | time_class | T3         |           2 |            1 |                                  -1 |                         1462 |                            -0.683995 | True                                 |
|         10 | NEAR    | time_class | T4         |           3 |            2 |                                  -1 |                         2193 |                            -0.455996 | True                                 |
|         10 | NEAR    | time_class | T5         |           2 |            1 |                                  -1 |                         5848 |                            -0.170999 | True                                 |
|         10 | NEITHER | time_class | T1         |          10 |           14 |                                   4 |                         2193 |                             1.82399  | True                                 |
|         10 | NEITHER | time_class | T2         |          21 |           63 |                                  42 |                         5848 |                             7.18194  | True                                 |
|         10 | NEITHER | time_class | T3         |          11 |           29 |                                  18 |                         1462 |                            12.3119   | True                                 |
|         10 | NEITHER | time_class | T4         |           4 |           20 |                                  16 |                         2193 |                             7.29594  | True                                 |
|         10 | NEITHER | time_class | T5         |          13 |           18 |                                   5 |                         5848 |                             0.854993 | True                                 |
|         10 | UNKNOWN | time_class | T1         |           0 |            0 |                                   0 |                         2193 |                             0        | True                                 |
|         10 | UNKNOWN | time_class | T2         |           0 |            0 |                                   0 |                         5848 |                             0        | True                                 |
|         10 | UNKNOWN | time_class | T3         |           0 |            0 |                                   0 |                         1462 |                             0        | True                                 |
|         10 | UNKNOWN | time_class | T4         |           0 |            0 |                                   0 |                         2193 |                             0        | True                                 |
|         10 | UNKNOWN | time_class | T5         |           0 |            0 |                                   0 |                         5848 |                             0        | True                                 |
|         20 | ALL     | time_class | T1         |          12 |           17 |                                   5 |                         2193 |                             2.27998  | True                                 |
|         20 | ALL     | time_class | T2         |          28 |           65 |                                  37 |                         5848 |                             6.32695  | True                                 |
|         20 | ALL     | time_class | T3         |          13 |           30 |                                  17 |                         1462 |                            11.6279   | True                                 |
|         20 | ALL     | time_class | T4         |           7 |           22 |                                  15 |                         2193 |                             6.83995  | True                                 |
|         20 | ALL     | time_class | T5         |          15 |           19 |                                   4 |                         5848 |                             0.683995 | True                                 |
|         20 | NEAR    | time_class | T1         |           3 |            3 |                                   0 |                         2193 |                             0        | True                                 |
|         20 | NEAR    | time_class | T2         |           8 |            9 |                                   1 |                         5848 |                             0.170999 | True                                 |
|         20 | NEAR    | time_class | T3         |           4 |            5 |                                   1 |                         1462 |                             0.683995 | True                                 |
|         20 | NEAR    | time_class | T4         |           3 |            4 |                                   1 |                         2193 |                             0.455996 | True                                 |
|         20 | NEAR    | time_class | T5         |           3 |            2 |                                  -1 |                         5848 |                            -0.170999 | True                                 |
|         20 | NEITHER | time_class | T1         |           9 |           14 |                                   5 |                         2193 |                             2.27998  | True                                 |
|         20 | NEITHER | time_class | T2         |          20 |           56 |                                  36 |                         5848 |                             6.15595  | True                                 |
|         20 | NEITHER | time_class | T3         |           9 |           25 |                                  16 |                         1462 |                            10.9439   | True                                 |
|         20 | NEITHER | time_class | T4         |           4 |           18 |                                  14 |                         2193 |                             6.38395  | True                                 |
|         20 | NEITHER | time_class | T5         |          12 |           17 |                                   5 |                         5848 |                             0.854993 | True                                 |
|         20 | UNKNOWN | time_class | T1         |           0 |            0 |                                   0 |                         2193 |                             0        | True                                 |
|         20 | UNKNOWN | time_class | T2         |           0 |            0 |                                   0 |                         5848 |                             0        | True                                 |
|         20 | UNKNOWN | time_class | T3         |           0 |            0 |                                   0 |                         1462 |                             0        | True                                 |
|         20 | UNKNOWN | time_class | T4         |           0 |            0 |                                   0 |                         2193 |                             0        | True                                 |
|         20 | UNKNOWN | time_class | T5         |           0 |            0 |                                   0 |                         5848 |                             0        | True                                 |
|         30 | ALL     | time_class | T1         |          12 |           17 |                                   5 |                         2193 |                             2.27998  | True                                 |
|         30 | ALL     | time_class | T2         |          28 |           65 |                                  37 |                         5848 |                             6.32695  | True                                 |
|         30 | ALL     | time_class | T3         |          13 |           30 |                                  17 |                         1462 |                            11.6279   | True                                 |
|         30 | ALL     | time_class | T4         |           7 |           22 |                                  15 |                         2193 |                             6.83995  | True                                 |
|         30 | ALL     | time_class | T5         |          15 |           19 |                                   4 |                         5848 |                             0.683995 | True                                 |
|         30 | NEAR    | time_class | T1         |           3 |            4 |                                   1 |                         2193 |                             0.455996 | True                                 |
|         30 | NEAR    | time_class | T2         |           8 |           12 |                                   4 |                         5848 |                             0.683995 | True                                 |
|         30 | NEAR    | time_class | T3         |           6 |            6 |                                   0 |                         1462 |                             0        | True                                 |
|         30 | NEAR    | time_class | T4         |           3 |            4 |                                   1 |                         2193 |                             0.455996 | True                                 |
|         30 | NEAR    | time_class | T5         |           3 |            2 |                                  -1 |                         5848 |                            -0.170999 | True                                 |
|         30 | NEITHER | time_class | T1         |           9 |           13 |                                   4 |                         2193 |                             1.82399  | True                                 |
|         30 | NEITHER | time_class | T2         |          20 |           53 |                                  33 |                         5848 |                             5.64295  | True                                 |
|         30 | NEITHER | time_class | T3         |           7 |           24 |                                  17 |                         1462 |                            11.6279   | True                                 |
|         30 | NEITHER | time_class | T4         |           4 |           18 |                                  14 |                         2193 |                             6.38395  | True                                 |
|         30 | NEITHER | time_class | T5         |          12 |           17 |                                   5 |                         5848 |                             0.854993 | True                                 |
|         30 | UNKNOWN | time_class | T1         |           0 |            0 |                                   0 |                         2193 |                             0        | True                                 |
|         30 | UNKNOWN | time_class | T2         |           0 |            0 |                                   0 |                         5848 |                             0        | True                                 |
|         30 | UNKNOWN | time_class | T3         |           0 |            0 |                                   0 |                         1462 |                             0        | True                                 |
|         30 | UNKNOWN | time_class | T4         |           0 |            0 |                                   0 |                         2193 |                             0        | True                                 |
|         30 | UNKNOWN | time_class | T5         |           0 |            0 |                                   0 |                         5848 |                             0        | True                                 |

非附近T2差42/36/33最多；每千日曆觀測小時用731×T5窗長，非每千車輛小時。非附近小型+44/+38/+34、普通機車+41/+37/+38、其他+1/+1/+1、未知−1/0/0；原I+57/+51/+50、O+28/+25/+23。完整互斥車種與原位置表不與調查端點重算。

## 12. Case B：原生代理、相應子群與面積尺度

| village_name   | metric                                     | window   |   radius_m | regime                         |   endpoint_average_proxy |   N |   N_near |      P_near |    P_area |        SCI |
|:---------------|:-------------------------------------------|:---------|-----------:|:-------------------------------|-------------------------:|----:|---------:|------------:|----------:|-----------:|
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   9721   |  11 |        6 |   0.545455  | 0.0785598 |   6.94318  |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   9721   |   8 |        5 |   0.625     | 0.0785598 |   7.95572  |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   9721   |   0 |        0 | nan         | 0.0785598 | nan        |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   9721   |  11 |        7 |   0.636364  | 0.124929  |   5.09378  |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   9721   |   8 |        5 |   0.625     | 0.124929  |   5.00282  |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   9721   |   0 |        0 | nan         | 0.124929  | nan        |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   9721   |  11 |        8 |   0.727273  | 0.164749  |   4.41443  |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   9721   |   8 |        5 |   0.625     | 0.164749  |   3.79365  |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   9721   |   0 |        0 | nan         | 0.164749  | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   6037   |   5 |        2 |   0.4       | 0.0381386 |  10.4881   |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   6037   |   3 |        2 |   0.666667  | 0.0381386 |  17.4801   |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   6037   |   0 |        0 | nan         | 0.0381386 | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   6037   |   5 |        2 |   0.4       | 0.0612643 |   6.52909  |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   6037   |   3 |        2 |   0.666667  | 0.0612643 |  10.8818   |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   6037   |   0 |        0 | nan         | 0.0612643 | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   6037   |   5 |        2 |   0.4       | 0.082126  |   4.87057  |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   6037   |   3 |        2 |   0.666667  | 0.082126  |   8.11761  |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   6037   |   0 |        0 | nan         | 0.082126  | nan        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   1534.5 |   4 |        2 |   0.5       | 0.0785598 |   6.36458  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   1534.5 |   1 |        0 |   0         | 0.0785598 |   0        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   1534.5 |   1 |        0 |   0         | 0.0785598 |   0        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   1534.5 |   4 |        4 |   1         | 0.124929  |   8.00452  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   1534.5 |   1 |        1 |   1         | 0.124929  |   8.00452  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   1534.5 |   1 |        1 |   1         | 0.124929  |   8.00452  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   1534.5 |   4 |        4 |   1         | 0.164749  |   6.06984  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   1534.5 |   1 |        1 |   1         | 0.164749  |   6.06984  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   1534.5 |   1 |        1 |   1         | 0.164749  |   6.06984  |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                    987.5 |  15 |        1 |   0.0666667 | 0.0381386 |   1.74801  |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 | OBS_YEAR_CLOCK_FIRST_PARTY     |                    987.5 |   4 |        0 |   0         | 0.0381386 |   0        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                    987.5 |   0 |        0 | nan         | 0.0381386 | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                    987.5 |  15 |        1 |   0.0666667 | 0.0612643 |   1.08818  |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 | OBS_YEAR_CLOCK_FIRST_PARTY     |                    987.5 |   4 |        0 |   0         | 0.0612643 |   0        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                    987.5 |   0 |        0 | nan         | 0.0612643 | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                    987.5 |  15 |        1 |   0.0666667 | 0.082126  |   0.811761 |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 | OBS_YEAR_CLOCK_FIRST_PARTY     |                    987.5 |   4 |        0 |   0         | 0.082126  |   0        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                    987.5 |   0 |        0 | nan         | 0.082126  | nan        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   2018   |  11 |        6 |   0.545455  | 0.0785598 |   6.94318  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   2018   |   2 |        0 |   0         | 0.0785598 |   0        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   2018   |   0 |        0 | nan         | 0.0785598 | nan        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   2018   |  11 |        7 |   0.636364  | 0.124929  |   5.09378  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   2018   |   2 |        1 |   0.5       | 0.124929  |   4.00226  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   2018   |   0 |        0 | nan         | 0.124929  | nan        |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   2018   |  11 |        8 |   0.727273  | 0.164749  |   4.41443  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   2018   |   2 |        2 |   1         | 0.164749  |   6.06984  |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   2018   |   0 |        0 | nan         | 0.164749  | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   1413.5 |   5 |        2 |   0.4       | 0.0381386 |  10.4881   |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   1413.5 |   2 |        0 |   0         | 0.0381386 |   0        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   1413.5 |   0 |        0 | nan         | 0.0381386 | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   1413.5 |   5 |        2 |   0.4       | 0.0612643 |   6.52909  |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   1413.5 |   2 |        0 |   0         | 0.0612643 |   0        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   1413.5 |   0 |        0 | nan         | 0.0612643 | nan        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 | OBS_YEAR_CLOCK_ALL_VEHICLES    |                   1413.5 |   5 |        2 |   0.4       | 0.082126  |   4.87057  |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 | OBS_YEAR_CLOCK_FIRST_PARTY     |                   1413.5 |   2 |        0 |   0         | 0.082126  |   0        |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE |                   1413.5 |   0 |        0 | nan         | 0.082126  | nan        |

三項2025原合格來源保持9721/6037、1534.5/987.5、2018/1413.5；不加早峰機車。MC-PM第一當事人附近5/2三距離一致，是與較高代理件數方向相容的局部描述；但分母8/3，附近占比62.5%/66.7%，SCI恆安約7.956/5.003/3.794低於行仁17.480/10.882/8.118。件數與尺度方向不一致要同報。小型AM附近0/0→1/0→1/0，PM0/0→1/0→2/0，N1/4與2/2極稀疏，零不強推論。

| observation_key                                                  |   village_id | village_name   |   calendar_year | metric                                     | window   |   traffic_proxy |   all_vehicle_clock_events |   first_party_clock_events |   unknown_clock_events |   all_involvement_events | not_direct_traffic_effect   |
|:-----------------------------------------------------------------|-------------:|:---------------|----------------:|:-------------------------------------------|:---------|----------------:|---------------------------:|---------------------------:|-----------------------:|-------------------------:|:----------------------------|
| 2123dcc9dcead661c606c77f23d53633dddd903fc37955a9a84781456b92f4e9 |   6300400010 | 恆安里         |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |          9721   |                         11 |                          8 |                      0 |                      nan | True                        |
| 5b29b243a9d3c46d65c0bb8a70a3c6a23aa1ceed6177eee69c2f3bd262b02345 |   6300400025 | 行仁里         |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |          6037   |                          5 |                          3 |                      0 |                      nan | True                        |
| 91008d7deff062daf05b983d1d6bcd026e2e0806ea7e0f43d949b6bf7084001c |   6300400010 | 恆安里         |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |          1534.5 |                          4 |                          1 |                      1 |                      nan | True                        |
| e64b9ffc26bb5c4961435a309c8245441194a67808e15435a85dab25b82b4238 |   6300400025 | 行仁里         |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |           987.5 |                         15 |                          4 |                      0 |                      nan | True                        |
| 4c7cd8bdc032b07eaf0fa900dbe16fd45e671a2ec62fa577eedbc63346062687 |   6300400010 | 恆安里         |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |          2018   |                         11 |                          2 |                      0 |                      nan | True                        |
| a8710a4d9d2ff1f3fc7f63d126738e26ce63d361e884ed564d2bff8a2660db76 |   6300400025 | 行仁里         |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |          1413.5 |                          5 |                          2 |                      0 |                      nan | True                        |

原全里AM4/15反向與PM11/5、第一當事人MC-PM8/3、小型AM1/4及PM2/2完整保留，恆安AM未知另表。2025全里60/59；原兩年115/98不混。W14非E0非同步，恆安端點6/26及6/12，行仁6/12；物理附近不是西向事故，車種僅PARTIAL，代理不是全年暴露。主資格ILLUSTRATIVE_COMPATIBILITY，加全里COUNTER_PATTERN／METRIC_SENSITIVE／SPARSE_CONTEXT，不稱直接效果。

## 13. Case C1：共享來源下件數、占比及年度

|   village_id | scope_key   |   radius_m | regime        |   original_subgroup_events |   incompatible_events |   N |   N_near |     A_m2 |   A_near_m2 |    P_near |    P_area |      SCI | qualification            | sparse_N_lt10   |   missing_reason | not_exposure_accident_rate   | date_caveat                                                             |
|-------------:|:------------|-----------:|:--------------|---------------------------:|----------------------:|----:|---------:|---------:|------------:|----------:|----------:|---------:|:-------------------------|:----------------|-----------------:|:-----------------------------|:------------------------------------------------------------------------|
|   6300300012 | MAIN        |         10 | ALL_2024_2025 |                         40 |                     0 |  40 |        7 |  97264.3 |     3474.11 | 0.175     | 0.0357183 | 4.89945  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         10 | YEAR_2024     |                         18 |                     0 |  18 |        1 |  97264.3 |     3474.11 | 0.0555556 | 0.0357183 | 1.55538  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         10 | YEAR_2025     |                         22 |                     0 |  22 |        6 |  97264.3 |     3474.11 | 0.272727  | 0.0357183 | 7.63551  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         20 | ALL_2024_2025 |                         40 |                     0 |  40 |        8 |  97264.3 |     6614.38 | 0.2       | 0.0680042 | 2.941    | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         20 | YEAR_2024     |                         18 |                     0 |  18 |        1 |  97264.3 |     6614.38 | 0.0555556 | 0.0680042 | 0.816943 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         20 | YEAR_2025     |                         22 |                     0 |  22 |        7 |  97264.3 |     6614.38 | 0.318182  | 0.0680042 | 4.67886  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         30 | ALL_2024_2025 |                         40 |                     0 |  40 |       10 |  97264.3 |     9779.93 | 0.25      | 0.10055   | 2.48632  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         30 | YEAR_2024     |                         18 |                     0 |  18 |        2 |  97264.3 |     9779.93 | 0.111111  | 0.10055   | 1.10503  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         30 | YEAR_2025     |                         22 |                     0 |  22 |        8 |  97264.3 |     9779.93 | 0.363636  | 0.10055   | 3.61647  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         10 | ALL_2024_2025 |                        102 |                     0 | 102 |       15 | 223005   |     3795.73 | 0.147059  | 0.0170208 | 8.63995  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         10 | YEAR_2024     |                         47 |                     0 |  47 |        7 | 223005   |     3795.73 | 0.148936  | 0.0170208 | 8.75025  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         10 | YEAR_2025     |                         55 |                     0 |  55 |        8 | 223005   |     3795.73 | 0.145455  | 0.0170208 | 8.5457   | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         20 | ALL_2024_2025 |                        102 |                     0 | 102 |       16 | 223005   |     6728.11 | 0.156863  | 0.0301702 | 5.19927  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         20 | YEAR_2024     |                         47 |                     0 |  47 |        8 | 223005   |     6728.11 | 0.170213  | 0.0301702 | 5.64176  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         20 | YEAR_2025     |                         55 |                     0 |  55 |        8 | 223005   |     6728.11 | 0.145455  | 0.0301702 | 4.82114  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         30 | ALL_2024_2025 |                        102 |                     0 | 102 |       16 | 223005   |     9812.47 | 0.156863  | 0.044001  | 3.56498  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         30 | YEAR_2024     |                         47 |                     0 |  47 |        8 | 223005   |     9812.47 | 0.170213  | 0.044001  | 3.86838  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         30 | YEAR_2025     |                         55 |                     0 |  55 |        8 | 223005   |     9812.47 | 0.145455  | 0.044001  | 3.30571  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |

古莊兩年附近件數15/16/16高於龍泉7/8/10，但龍泉兩年占比17.5/20/25%較高；古莊搜索面積占比小，兩年SCI反較高。2024同日代理情境全里18/47，near1/7、1/8、2/8；2025全里22/55，near6/8、7/8、8/8。30m占比2024龍泉11.1%低於古莊17.0%，2025龍泉36.4%高於古莊14.5%；2025SCI10/20m古莊較高、30m龍泉較高。MR0/.308827、JF9.53983/6.81371並有人口差，不歸因單一MR。2025端點76天，排除年也改事件母體，不能隔離日期效果。Shared source不等於全里暴露相等；Mixed Evidence保持，原I/O/U、車種、T5及傷人次完整另表。

## 14. Case D：MAIN／STRICT／逐觀測

|   village_id | scope_key   |   radius_m | regime        |   original_subgroup_events |   incompatible_events |   N |   N_near |   A_m2 |   A_near_m2 |   P_near |    P_area |      SCI | qualification            | sparse_N_lt10   |   missing_reason | not_exposure_accident_rate   |
|-------------:|:------------|-----------:|:--------------|---------------------------:|----------------------:|----:|---------:|-------:|------------:|---------:|----------:|---------:|:-------------------------|:----------------|-----------------:|:-----------------------------|
|   6300300041 | MAIN        |         10 | ALL_2024_2025 |                        172 |                     0 | 172 |       41 | 511169 |     13657.8 | 0.238372 | 0.0267187 |  8.92155 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         10 | YEAR_2024     |                         87 |                     0 |  87 |       21 | 511169 |     13657.8 | 0.241379 | 0.0267187 |  9.0341  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         10 | YEAR_2025     |                         85 |                     0 |  85 |       20 | 511169 |     13657.8 | 0.235294 | 0.0267187 |  8.80635 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         20 | ALL_2024_2025 |                        172 |                     0 | 172 |       50 | 511169 |     21862.3 | 0.290698 | 0.0427692 |  6.79689 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         20 | YEAR_2024     |                         87 |                     0 |  87 |       23 | 511169 |     21862.3 | 0.264368 | 0.0427692 |  6.18126 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         20 | YEAR_2025     |                         85 |                     0 |  85 |       27 | 511169 |     21862.3 | 0.317647 | 0.0427692 |  7.427   | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         30 | ALL_2024_2025 |                        172 |                     0 | 172 |       56 | 511169 |     29987.6 | 0.325581 | 0.0586646 |  5.54988 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         30 | YEAR_2024     |                         87 |                     0 |  87 |       27 | 511169 |     29987.6 | 0.310345 | 0.0586646 |  5.29015 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         30 | YEAR_2025     |                         85 |                     0 |  85 |       29 | 511169 |     29987.6 | 0.341176 | 0.0586646 |  5.81571 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         10 | ALL_2024_2025 |                        172 |                     0 | 172 |       35 | 511169 |     10262.1 | 0.203488 | 0.0200758 | 10.136   | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         10 | YEAR_2024     |                         87 |                     0 |  87 |       16 | 511169 |     10262.1 | 0.183908 | 0.0200758 |  9.16067 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         10 | YEAR_2025     |                         85 |                     0 |  85 |       19 | 511169 |     10262.1 | 0.223529 | 0.0200758 | 11.1343  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         20 | ALL_2024_2025 |                        172 |                     0 | 172 |       45 | 511169 |     16908.8 | 0.261628 | 0.0330787 |  7.90925 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         20 | YEAR_2024     |                         87 |                     0 |  87 |       18 | 511169 |     16908.8 | 0.206897 | 0.0330787 |  6.25467 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         20 | YEAR_2025     |                         85 |                     0 |  85 |       27 | 511169 |     16908.8 | 0.317647 | 0.0330787 |  9.60276 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         30 | ALL_2024_2025 |                        172 |                     0 | 172 |       51 | 511169 |     23628.3 | 0.296512 | 0.046224  |  6.41466 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         30 | YEAR_2024     |                         87 |                     0 |  87 |       22 | 511169 |     23628.3 | 0.252874 | 0.046224  |  5.47061 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         30 | YEAR_2025     |                         85 |                     0 |  85 |       29 | 511169 |     23628.3 | 0.341176 | 0.046224  |  7.38093 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |

同172件MAIN41/50/56、STRICT35/45/51，不相加。24 MAIN三配對、16 STRICT兩配對、物理線702.259/513.837m；同年同窗98不同列涉15事故18觀測，全部情境1160列涉41事故24觀測，相應第一當事人子群35列涉12事故12觀測。實際逐觀測事件數、面積及SCI見case_D_observation_specific_analysis，不用MAIN聯集冒充該來源。Y172、mu172.071032、OFR.999587，非控制組、低風險或樣本外驗證；與C1仍有來源依賴。

## 15. 跨案例及敏感度

| case_type   | comparison                                       | regime                         | metric   |     value10 |     value20 |     value30 | radius_qualification              | year_caution                                             | source_independence   |
|:------------|:-------------------------------------------------|:-------------------------------|:---------|------------:|------------:|------------:|:----------------------------------|:---------------------------------------------------------|:----------------------|
| A           | 6300600011 minus 6300600008                      | ALL_2024_2025                  | N_near   |  -7         |   2         |   5         | RADIUS_SENSITIVE                  | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | ALL_2024_2025                  | P_near   |  -0.15451   |  -0.129673  |  -0.12366   | DIRECTION_CONSISTENT_ACROSS_RADII | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | ALL_2024_2025                  | SCI      |  -1.50162   |  -0.329232  |  -0.228574  | DIRECTION_CONSISTENT_ACROSS_RADII | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | YEAR_2024                      | N_near   |  -4         |   4         |   5         | RADIUS_SENSITIVE                  | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | YEAR_2024                      | P_near   |  -0.153765  |  -0.0848356 |  -0.0917285 | DIRECTION_CONSISTENT_ACROSS_RADII | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | YEAR_2024                      | SCI      |  -1.01356   |   0.608533  |   0.297472  | RADIUS_SENSITIVE                  | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | YEAR_2025                      | N_near   |  -3         |  -2         |   0         | RADIUS_SENSITIVE                  | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | YEAR_2025                      | P_near   |  -0.144245  |  -0.170957  |  -0.142788  | DIRECTION_CONSISTENT_ACROSS_RADII | Specified years; no annual exposure                      | False                 |
| A           | 6300600011 minus 6300600008                      | YEAR_2025                      | SCI      |  -1.88125   |  -1.30285   |  -0.701365  | DIRECTION_CONSISTENT_ACROSS_RADII | Specified years; no annual exposure                      | False                 |
| C1          | 6300300014 minus 6300300012                      | ALL_2024_2025                  | N_near   |   8         |   8         |   6         | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | ALL_2024_2025                  | P_near   |  -0.0279412 |  -0.0431373 |  -0.0931373 | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | ALL_2024_2025                  | SCI      |   3.7405    |   2.25827   |   1.07865   | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | YEAR_2024                      | N_near   |   6         |   7         |   6         | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | YEAR_2024                      | P_near   |   0.0933806 |   0.114657  |   0.0591017 | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | YEAR_2024                      | SCI      |   7.19487   |   4.82481   |   2.76335   | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | YEAR_2025                      | N_near   |   2         |   1         |   0         | RADIUS_SENSITIVE                  | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | YEAR_2025                      | P_near   |  -0.127273  |  -0.172727  |  -0.218182  | DIRECTION_CONSISTENT_ACROSS_RADII | C1 year subset changes accidents and traffic-date regime | False                 |
| C1          | 6300300014 minus 6300300012                      | YEAR_2025                      | SCI      |   0.910186  |   0.14228   |  -0.310765  | RADIUS_SENSITIVE                  | C1 year subset changes accidents and traffic-date regime | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_ALL_VEHICLES    | N_near   |   4         |   5         |   6         | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_ALL_VEHICLES    | P_near   |   0.145455  |   0.236364  |   0.327273  | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_ALL_VEHICLES    | SCI      |  -3.54489   |  -1.43531   |  -0.456135  | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_FIRST_PARTY     | N_near   |   3         |   3         |   3         | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_FIRST_PARTY     | P_near   |  -0.0416667 |  -0.0416667 |  -0.0416667 | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_FIRST_PARTY     | SCI      |  -9.52438   |  -5.879     |  -4.32396   | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | N_near   |   0         |   0         |   0         | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | P_near   | nan         | nan         | nan         | UNRESOLVED                        | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE 17-19 | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | SCI      | nan         | nan         | nan         | UNRESOLVED                        | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_ALL_VEHICLES    | N_near   |   1         |   3         |   3         | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_ALL_VEHICLES    | P_near   |   0.433333  |   0.933333  |   0.933333  | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_ALL_VEHICLES    | SCI      |   4.61657   |   6.91633   |   5.25808   | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_FIRST_PARTY     | N_near   |   0         |   1         |   1         | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_FIRST_PARTY     | P_near   |   0         |   1         |   1         | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_FIRST_PARTY     | SCI      |   0         |   8.00452   |   6.06984   | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | N_near   |   0         |   1         |   1         | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | P_near   | nan         | nan         | nan         | UNRESOLVED                        | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 07-09               | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | SCI      | nan         | nan         | nan         | UNRESOLVED                        | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_ALL_VEHICLES    | N_near   |   4         |   5         |   6         | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_ALL_VEHICLES    | P_near   |   0.145455  |   0.236364  |   0.327273  | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_ALL_VEHICLES    | SCI      |  -3.54489   |  -1.43531   |  -0.456135  | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_FIRST_PARTY     | N_near   |   0         |   1         |   2         | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_FIRST_PARTY     | P_near   |   0         |   0.5       |   1         | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_FIRST_PARTY     | SCI      |   0         |   4.00226   |   6.06984   | RADIUS_SENSITIVE                  | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | N_near   |   0         |   0         |   0         | DIRECTION_CONSISTENT_ACROSS_RADII | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | P_near   | nan         | nan         | nan         | UNRESOLVED                        | 2025 only; W14 dates not synchronized; sparse events     | False                 |
| B           | NATIVE_GENERAL_THROUGH_SMALL 17-19               | OBS_YEAR_CLOCK_UNKNOWN_VEHICLE | SCI      | nan         | nan         | nan         | UNRESOLVED                        | 2025 only; W14 dates not synchronized; sparse events     | False                 |

A附近差變號但差額主要NEITHER；B機車件數相容但SCI反向、小型車零稀疏；C1件數／占比／SCI／年度不一致；D觀測範圍差異。不同度量不可任挑有利方向。DIRECTION_CONSISTENT_ACROSS_RADII不代表三獨立研究；RADIUS／METRIC／YEAR_SENSITIVE及SPARSE_CONTEXT、UNRESOLVED分開。

## 16. 宏觀及微觀整合與Finding

| evidence_id   | research_question            | actual_result                                                                                                          | evidence_qualification     |
|:--------------|:-----------------------------|:-----------------------------------------------------------------------------------------------------------------------|:---------------------------|
| F01           | 原道路環境與事故負擔條件關聯 | 原C7B-Y1-JF RD+5 CMR1.299476、MR+10pp1.080283、JF+1 1.030091；各人口及Y1-Y4另表完整保留                                | CONDITIONAL_ASSOCIATION    |
| F02           | 原位置、時間及不同目標異質性 | 原JF路口／非路口CMR1.042389／1.009717；T5窗長不同；MR不同fractional目標−1.576948／+.088551／−.031225pp不混             | CONDITIONAL_ASSOCIATION    |
| F03           | 士林四里模型解釋界限         | 名山／天和112／19而mu75.317／71.004；新安／翠山29／6，保留Mixed Evidence，皆不屬114且Q1=False                          | MIXED_EVIDENCE             |
| F04           | 局部交通資料可行性           | 114候選、22道路、104有向配對、62.647km，只是指定日原生端點代理，不是全年暴露                                           | CONTEXT_ONLY               |
| F05           | A事故差額的空間、時間及車種  | 78差額：三半徑附近−7／+2／+5、非附近+85／+76／+73；非附近T2差42／36／33最多；NEITHER不是已確認其他道路                 | OBSERVED_DESCRIPTIVE       |
| F06           | B代理與相應局部背景          | MC-PM原代理9721／6037，附近第一當事人機車5／2跨半徑一致；N8／3，SCI三距離皆恆安較低；小型車稀疏及全里AM反向保持        | ILLUSTRATIVE_COMPATIBILITY |
| F07           | C1件數、占比及年度異質性     | 兩年附近7／15、8／16、10／16，龍泉占比反較高但兩年SCI古莊較高；30m年度占比反轉，2025端點76天                           | MIXED_EVIDENCE             |
| F08           | D逐觀測範圍參考              | Y172 mu172.071032；MAIN附近41／50／56、STRICT35／45／51；同年同窗98不同列涉及15事故18觀測，不是控制組                  | OBSERVED_DESCRIPTIVE       |
| F09           | 不同尺度下互補證據           | 宏觀為核心條件關聯，原四里呈模型界限，新七里提供局部接近性／尺度／反向背景，沒有驗證道路因果機制或解釋殘差             | ILLUSTRATIVE_COMPATIBILITY |
| F10           | 接近性與資料品質限制         | 原唯一候選33／10／1及歧義610／713／738保持；接近聯集163／208／232是不同問題，可靠道路及行向資格不提高；SCI非暴露事故率 | UNRESOLVED                 |

宏觀是環境條件平均的研究核心，原士林案例揭露解釋界限，後半部有限空間描述提供補充而非驗證更高層機制。原四里不補交通、不合11里樣本；交通未解釋殘差。原Finding與現行版本逐項對照表保留原結果、改動理由及新維度，不回寫舊報告。

## 17. 研究限制

| limit_id   | category    | code                      | limitation                                                                                       |
|:-----------|:------------|:--------------------------|:-------------------------------------------------------------------------------------------------|
| L01        | DATA        | CRS_DATUM                 | Original working4326-to3826 datum is not certified; student authorized conditional fallback      |
| L02        | DATA        | POSITION_PRECISION        | No reliable accuracy bound; no primary distance                                                  |
| L03        | DATA        | PARALLEL_GRADE            | Competing mapped roads, ramps, layer, parallel carriages and boundary candidates retained        |
| L04        | DATA        | SURVEY_CUTLINE            | OSM Nodes are operational candidates, not precise official survey positions                      |
| L05        | DATA        | EVENT_ID                  | Source hash plus first-party row is operational ID, not official unique accident ID              |
| L06        | DATA        | ALL_PARTIES               | No certified all-party linkage, lower-bound known positives only                                 |
| L07        | DATA        | VEHICLE_SCOPE             | Official B/C groups are not certified equal to general-lane native through counts                |
| L08        | DATA        | DIRECTION                 | All755 compass travel directions unknown                                                         |
| L09        | DATA        | TIME_SCALE                | Annual same-clock background not single survey date                                              |
| L10        | DATA        | W14                       | Same weekday / compatible office daytype within14 days is not synchronization                    |
| L11        | DATA        | C1_76_DAYS                | 2025 endpoints76 days apart; 2024-only changes year/sample too                                   |
| L12        | DATA        | ENVIRONMENT_SNAPSHOT      | Fixed2025-01-01 road and original fixed boundary snapshots, not two historical networks          |
| L13        | DATA        | UNMEASURED_CONDITIONS     | Weather, construction, signals, speed, activities and trip demand not measured here              |
| L14        | DATA        | NATIVE_SOURCE_CAVEATS     | EI022 noninteger / EI064D special lane and unadjusted_count_proxy NA maintained                  |
| L15        | DATA        | INJURIES                  | Observed injured person instances not unique people; valid denominator44,211                     |
| L16        | DESIGN      | SUPPORT_DOMAIN            | 114 selected finite arterial-data villages not representative of456                              |
| L17        | DESIGN      | PURPOSIVE_OUTCOME_AWARE   | Seven selected by mixed environmental and outcome-aware design, not randomized                   |
| L18        | DESIGN      | POST_RESULT_DATE_REVIEW   | Date sensitivity revision after known original outcomes; not fully pre-outcome study             |
| L19        | DESIGN      | SHARED_SOURCES            | Same or different direct sources do not imply independence; repeated rows not effectiveN         |
| L20        | DESIGN      | SHILIN_SEPARATE           | Old Shilin4 outside114 / Q1False; no new traffic data imputed                                    |
| L21        | DESIGN      | WITHIN_SAMPLE_RESIDUAL    | Original residual/OFR and MAE/RMSE are in-sample descriptions, not traffic-caused risk           |
| L22        | INFERENCE   | ORANGE                    | Original spatial and temporal inference Orange / DIAGNOSTIC_ONLY; formalSE/CI/p stayNA           |
| L23        | INFERENCE   | NO_EXPOSURE_RATE          | No full annual exposure; no accidents divided by two-hour proxy                                  |
| L24        | INFERENCE   | NO_CAUSAL_IDENTIFICATION  | No new model/tests, no causal effect or policy reduction percentage                              |
| L25        | INFERENCE   | NO_GENERALIZATION         | No expansion to all roads / villages / unique-trip risks                                         |
| L26        | PUBLICATION | CONTROLLED_MICRO          | Event keys, dates/coordinates, party records and unreviewed original GIS/photos remain localHOLD |
| R01        | REVISION    | POST_RESULT               | Revision after original results; not blinded/confirmatory                                        |
| R02        | REVISION    | PROXIMITY_NOT_ATTRIBUTION | Spatial proximity may coexist with original ambiguity                                            |
| R03        | REVISION    | FAMILY_NOT_PHYSICAL       | Named family and unnamedWay are not validated physical streets; L/U not true bounds              |
| R04        | REVISION    | OBS_SCOPE                 | MAIN union not each observation; D98contexts/15events/18obs                                      |
| R05        | REVISION    | BUFFER_APPROXIMATION      | High-resolution area approximation converges; exact distance decides proximity                   |
| R06        | REVISION    | SCI_UNIFORM_REFERENCE     | SCI relative to area shares, not actual uniform accident assumption/risk                         |
| R07        | REVISION    | SPARSE_SUBGROUP           | B first-party subgroups N1/4,2/2,8/3; largeSCI sparse                                            |
| R08        | REVISION    | METRIC_YEAR_REVERSAL      | Counts, shares, SCI and yearly directions may differ                                             |
| R09        | REVISION    | SUBGROUP_DENOMINATOR      | Each SCI denominator must match same-year/time/first-party subgroup                              |
| R10        | REVISION    | TEXT_UNCERTIFIED          | Location text nonempty755 but reliable road-name identity not established                        |

限制保留主文：工作Datum／精度未認證、PRIMARY_DISTANCE_UNRESOLVED、755方向未知、全涉及不合格、第一當事人非肇責、同年同鐘點非同日同步、原生機車動作非去重旅次、EI022/EI064D及NA、固定路網與支持域、Outcome-aware目的性、已知結果後修訂、面積基準非真暴露、稀疏與共享來源、原Orange推論。地點文字755皆非空，但schema僅事故地點、轉錄細節未知，未有可靠道路名身分規格，不模糊文字歸路或額外下載查核。

## 18. 政策、發布及後續研究意涵

結果支持改善匿名事件鍵、datum及實際精度、同窗與穩定站點、車種／方向定義、保留歧義及尺度分層。不能按事故數或SCI排序個人風險、估工程減量或建立交通因果主張。原始逐事件／逐觀測、精確時地與Node／GIS證據HOLD；彙整小計數、Notebook及圖亦待權利與隱私審查。政府開放授權及例外、照片／第三方與OSM ODbL分開，不因私人repo免審。重建須精確pins／原兄弟來源及環境，單獨clone子集不保證重播。

## 19. 最終結論與合理研究範圍

已能描述原道路環境與事故負擔的條件關聯、原位置時段異質性、案例差距、局部代理、選定範圍內外件數組成與面積集中，以及尺度改變的方向差異。仍不能確認真實事故道路、同向事故、完整涉及、全年暴露、個人風險、交通因果／殘差因果或工程減量效果。新分析改善資訊，沒有提高道路可靠歸屬資格。

30項問題在final_research_question_answers及clarification逐項作答。完成本次最後有限修訂後停止，未知接受為最終限制，不為完整敘事再擴資料／改資格。RCP是獨立技術檢核，不解鎖P21。本輪只提六階段封存，不建立正式副本或Git寫入。正式87%，P21 STOP，原TV-P1 Yellow、TV-P1R B及空間／時間Orange保持，等待ChatGPT及學生最終研究驗收。
