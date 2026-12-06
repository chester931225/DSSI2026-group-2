# ATER-4R — Spatial Proximity and Candidate-set Analysis

更新：2026-12-06T16:58:07.444384+08:00。已知原結果後的探索性修訂，技術結果見independent_verification.json；待人工研究接受。原唯一道路歸屬資格不提高。

## 原分類與新接近性

|   village_id | village_name   | geometry_scope   |   radius_m |   N |   ROAD_ONLY |   SURVEY_ONLY |   BOTH |   NEITHER |   UNKNOWN |   NEAR_SELECTED_SCOPE |   original_unique_selected |   original_ambiguous_near |
|-------------:|:---------------|:-----------------|-----------:|----:|------------:|--------------:|-------:|----------:|----------:|----------------------:|---------------------------:|--------------------------:|
|   6300300012 | 龍泉里         | MAIN             |         10 |  40 |           7 |             0 |      0 |        33 |         0 |                     7 |                          0 |                         7 |
|   6300300012 | 龍泉里         | MAIN             |         20 |  40 |           8 |             0 |      0 |        32 |         0 |                     8 |                          0 |                         8 |
|   6300300012 | 龍泉里         | MAIN             |         30 |  40 |          10 |             0 |      0 |        30 |         0 |                    10 |                          0 |                        10 |
|   6300300014 | 古莊里         | MAIN             |         10 | 102 |          13 |             1 |      1 |        87 |         0 |                    15 |                          2 |                        13 |
|   6300300014 | 古莊里         | MAIN             |         20 | 102 |          11 |             1 |      4 |        86 |         0 |                    16 |                          2 |                        14 |
|   6300300014 | 古莊里         | MAIN             |         30 | 102 |          10 |             1 |      5 |        86 |         0 |                    16 |                          0 |                        16 |
|   6300300041 | 龍門里         | MAIN             |         10 | 172 |          28 |             0 |     13 |       131 |         0 |                    41 |                         12 |                        29 |
|   6300300041 | 龍門里         | MAIN             |         20 | 172 |          21 |             0 |     29 |       122 |         0 |                    50 |                          5 |                        45 |
|   6300300041 | 龍門里         | MAIN             |         30 | 172 |          20 |             0 |     36 |       116 |         0 |                    56 |                          0 |                        56 |
|   6300300041 | 龍門里         | STRICT_D         |         10 | 172 |          22 |             1 |     12 |       137 |         0 |                    35 |                         11 |                        24 |
|   6300300041 | 龍門里         | STRICT_D         |         20 | 172 |          16 |             5 |     24 |       127 |         0 |                    45 |                          5 |                        40 |
|   6300300041 | 龍門里         | STRICT_D         |         30 | 172 |          15 |             5 |     31 |       121 |         0 |                    51 |                          0 |                        51 |
|   6300400010 | 恆安里         | MAIN             |         10 | 115 |          44 |             0 |      7 |        64 |         0 |                    51 |                         10 |                        41 |
|   6300400010 | 恆安里         | MAIN             |         20 | 115 |          50 |             0 |     10 |        55 |         0 |                    60 |                          0 |                        60 |
|   6300400010 | 恆安里         | MAIN             |         30 | 115 |          52 |             1 |     14 |        48 |         0 |                    67 |                          1 |                        66 |
|   6300400025 | 行仁里         | MAIN             |         10 |  98 |          20 |             0 |      4 |        74 |         0 |                    24 |                          4 |                        20 |
|   6300400025 | 行仁里         | MAIN             |         20 |  98 |          18 |             1 |     11 |        68 |         0 |                    30 |                          3 |                        27 |
|   6300400025 | 行仁里         | MAIN             |         30 |  98 |          17 |             0 |     15 |        66 |         0 |                    32 |                          0 |                        32 |
|   6300600008 | 光能里         | MAIN             |         10 |  75 |          14 |             0 |      2 |        59 |         0 |                    16 |                          3 |                        13 |
|   6300600008 | 光能里         | MAIN             |         20 |  75 |          17 |             0 |      4 |        54 |         0 |                    21 |                          0 |                        21 |
|   6300600008 | 光能里         | MAIN             |         30 |  75 |          18 |             0 |      5 |        52 |         0 |                    23 |                          0 |                        23 |
|   6300600011 | 雙連里         | MAIN             |         10 | 153 |           9 |             0 |      0 |       144 |         0 |                     9 |                          2 |                         7 |
|   6300600011 | 雙連里         | MAIN             |         20 | 153 |          23 |             0 |      0 |       130 |         0 |                    23 |                          0 |                        23 |
|   6300600011 | 雙連里         | MAIN             |         30 | 153 |          28 |             0 |      0 |       125 |         0 |                    28 |                          0 |                        28 |

ROAD_ONLY／SURVEY_ONLY／BOTH／NEITHER互斥，UNKNOWN另列；NEAR為前三類聯集，BOTH不重算。原AMBIGUOUS可有接近性但仍不可靠歸屬。MAIN755及龍門STRICT_D172分開；三半徑巢狀不是獨立樣本。PRIMARY_DISTANCE_UNRESOLVED，工作Datum及精度未認證，事故方向全UNKNOWN。

## 觀測範圍與MAIN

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

觀測鍵為village＋role＋原observation_id的SHA，已驗唯一；完整來源邊與里內有效片段取原ID交集，使用該觀測兩端全部原Node，無新中心或路由。判定不同列不等於不重複事故，完整不同事件及觀測數另列。D原MAIN24、STRICT16及各來源範圍不混用。

## 面積與SCI

EPSG:3826固定有效原邊／原Node與未修復里界建立buffer聯集，再裁里。road-only、survey-only、overlap及聯集保存；精度quad_segs256對512獨立面積收斂，容差事前固定1e-4。點接近性用原ID或精確距離，不以內接buffer裁掉近邊界點。原S0歸里不改；不在原面內的事件保留原分析且分開標記，SCI只用面域相容事件分子及同子群全里分母。

SCI=(N_near/N)/(A_near/A)。N=0或面積無資格為NA，原near=0且分母有效時可為觀測0；不是個人風險、交通暴露事故率或統計顯著性。逐觀測N限同年、同窗、相應第一當事人；未知車種另列，不以755取代子群分母，不平均SCI成里分數。

## 候選集合、語意及核對

完整8,339候選依原family定義：無名Way不是已驗物理街道，同名不強併、無名不排除。L非空全目標、U有目標只是候選集合資格，不是真實事故上下界。多家族／平行／grade等原因非互斥。原事故位置I/O/U與新接近性不同；第一當事人非責任人、全部涉及僅True下界，其餘Unknown，方向不補值。

| item                                                  |   village_id |   radius_m |   external_reference |   actual |   difference |
|:------------------------------------------------------|-------------:|-----------:|---------------------:|---------:|-------------:|
| village_near                                          |   6.3006e+09 |         10 |                   16 |       16 |            0 |
| village_near                                          |   6.3006e+09 |         20 |                   21 |       21 |            0 |
| village_near                                          |   6.3006e+09 |         30 |                   23 |       23 |            0 |
| village_near                                          |   6.3006e+09 |         10 |                    9 |        9 |            0 |
| village_near                                          |   6.3006e+09 |         20 |                   23 |       23 |            0 |
| village_near                                          |   6.3006e+09 |         30 |                   28 |       28 |            0 |
| village_near                                          |   6.3004e+09 |         10 |                   51 |       51 |            0 |
| village_near                                          |   6.3004e+09 |         20 |                   60 |       60 |            0 |
| village_near                                          |   6.3004e+09 |         30 |                   67 |       67 |            0 |
| village_near                                          |   6.3004e+09 |         10 |                   24 |       24 |            0 |
| village_near                                          |   6.3004e+09 |         20 |                   30 |       30 |            0 |
| village_near                                          |   6.3004e+09 |         30 |                   32 |       32 |            0 |
| village_near                                          |   6.3003e+09 |         10 |                    7 |        7 |            0 |
| village_near                                          |   6.3003e+09 |         20 |                    8 |        8 |            0 |
| village_near                                          |   6.3003e+09 |         30 |                   10 |       10 |            0 |
| village_near                                          |   6.3003e+09 |         10 |                   15 |       15 |            0 |
| village_near                                          |   6.3003e+09 |         20 |                   16 |       16 |            0 |
| village_near                                          |   6.3003e+09 |         30 |                   16 |       16 |            0 |
| village_near                                          |   6.3003e+09 |         10 |                   41 |       41 |            0 |
| village_near                                          |   6.3003e+09 |         20 |                   50 |       50 |            0 |
| village_near                                          |   6.3003e+09 |         30 |                   56 |       56 |            0 |
| multiple_family                                       | nan          |         10 |                  568 |      568 |            0 |
| multiple_family                                       | nan          |         20 |                  643 |      643 |            0 |
| multiple_family                                       | nan          |         30 |                  656 |      656 |            0 |
| parallel                                              | nan          |         10 |                  104 |      104 |            0 |
| parallel                                              | nan          |         20 |                  364 |      364 |            0 |
| parallel                                              | nan          |         30 |                  464 |      464 |            0 |
| grade                                                 | nan          |         10 |                   69 |       69 |            0 |
| grade                                                 | nan          |         20 |                  124 |      124 |            0 |
| grade                                                 | nan          |         30 |                  170 |      170 |            0 |
| D_difference_event_observation_radius_same_year_clock |   6.3003e+09 |        nan |                   98 |       98 |            0 |

外部數字只在完成本機計算後比較，不作強制預期。若有差異保留來源粒度與原因。地址欄只用ID／年度／地點欄白名單核非缺失比例，未保存地址內容；schema沒有可靠道路名稱身分定義，不做模糊文字歸路或擴查。官方來源及©OpenStreetMap contributors／ODbL義務保持。

原資料、4/5/6 seal、PROJECT、AGENTS、ignore及Git均不改。保存Review只讀彙整表／無事故點圖；原始事件、精確時地及事件×觀測資料HOLD。獨立驗證及本機seal後依授權進5R。正式87%，P21 STOP。
