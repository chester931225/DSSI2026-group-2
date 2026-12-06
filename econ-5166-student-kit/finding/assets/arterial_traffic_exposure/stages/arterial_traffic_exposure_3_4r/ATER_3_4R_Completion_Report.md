# ATER-3.4R — Revised Case Selection and Micro-level Research Design

更新：2026-12-06T10:37:25.431013+08:00。**建議修訂Plan A七里：大同區光能、雙連；大安區龍泉、古莊、龍門；中山區恆安、行仁。全部為PROPOSED_PENDING_STUDENT_ACCEPTANCE。** 不自動接受原七里或A+。封存3.3R先通過獨立驗證才進入本階段，固定SHA見Protocol／pins。

保留原114與全456、原104／新增10、22道路／104配對／62.647km及Q1–Q7。104個配對不是104個里。這是已知原結果後的Outcome-aware修訂，不是新的盲測或因果識別；不新增來源觀測／道路／事件／模型／權重。原3.3與3.4歷史、閘門、圖表、方案及seal不改。

## Table 1 — 日期相容性

| 日期   |   里數 |   里對 |   範圍 |   新里對 |   E0未保留 |
|:-------|-------:|-------:|-------:|---------:|-----------:|
| E0     |     11 |      8 |     36 |        0 |          0 |
| W14    |     39 |     74 |    318 |       66 |          0 |
| W28    |     39 |     74 |    318 |       66 |          0 |
| W56    |     39 |     74 |    318 |       66 |          0 |
| D14    |     40 |     75 |    326 |       67 |          0 |
| D28    |     51 |     96 |    446 |       88 |          0 |
| D56    |     51 |     96 |    446 |       88 |          0 |

數量只涵蓋固定114池。原全市Q6 40範圍／88lineage與池內36範圍／8里對不改；新Q6_W/D為另列設計資格，非原Q6增加。E0不加新假日、星期衝突或自身跨度門檻。政府辦公日曆是日型代理，非需求／天氣／學校／產業完全相同的證據；活動施工天氣UNKNOWN，未收集不等於正常。

## Table 2 — MAIN A修訂（旗標可重疊）

| date_scenario   |   qualified_pairs |   A_distinct_pairs |   A_exact_shared_pairs |   A_partial_pairs |   A_context_pairs |
|:----------------|------------------:|-------------------:|-----------------------:|------------------:|------------------:|
| E0              |                40 |                  0 |                      4 |                 1 |                35 |
| W14             |                40 |                  0 |                      4 |                 1 |                35 |
| W28             |                40 |                  0 |                      4 |                 1 |                35 |
| W56             |                40 |                  0 |                      4 |                 1 |                35 |
| D14             |                40 |                  0 |                      4 |                 2 |                34 |
| D28             |                40 |                  0 |                      4 |                 2 |                34 |
| D56             |                40 |                  0 |                      4 |                 2 |                34 |

原A合格1／40／477未改；原MAIN DIRECT5／CONTEXT35也保留原欄。不同來源、精確共享與部分共享旗標非互斥，不能相加當原A總數。原35組MAIN CONTEXT不同來源轉換0，原5DIRECT另得不同來源0；D14/D28有1對新增部分共享機會，仍非不同來源DIRECT。

## Table 3 — B交叉敏感度

| date_scenario   |   MAIN |   RELAXED |   STRICT |
|:----------------|-------:|----------:|---------:|
| E0              |      0 |         1 |        0 |
| W14             |      2 |        18 |        0 |
| W28             |      2 |        18 |        0 |
| W56             |      2 |        18 |        0 |
| D14             |      2 |        19 |        0 |
| D28             |      2 |        23 |        0 |
| D56             |      2 |        23 |        0 |

日期W14即有兩組MAIN B，W28／W56沒有再增MAIN B；D14／28／56亦未多於兩組。STRICT B仍全部0，RELAXED敏感度不得冒充MAIN。14／28／56天不是實證估計出的穩定期。

## Table 4 — 新MAIN B全部實際範圍

| name_a   | name_b   | road_family   |   year | metric                                     | direction   | window   |   D_env |   D_max |   a_value |   b_value |   traffic_ratio |   a_effective_m |   b_effective_m | a_endpoint_date_regime           | b_endpoint_date_regime           |   upstream_corresponding_gap_days |   downstream_corresponding_gap_days |   a_own_span_days |   b_own_span_days |   four_endpoint_span_days |   a_accidents |   b_accidents |
|:---------|:---------|:--------------|-------:|:-------------------------------------------|:------------|:---------|--------:|--------:|----------:|----------:|----------------:|----------------:|----------------:|:---------------------------------|:---------------------------------|----------------------------------:|------------------------------------:|------------------:|------------------:|--------------------------:|--------------:|--------------:|
| 中原里   | 復華里   | 南京東路      |   2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 17-19    | 0.4964  | 0.97505 |    1790   |    1371.5 |          1.3051 |          223.12 |          700.97 | [["2025-06-19"], ["2025-06-26"]] | [["2025-06-26"], ["2025-06-26"]] |                                 7 |                                   0 |                 7 |                 0 |                         7 |            85 |           149 |
| 恆安里   | 行仁里   | 民權東路      |   2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 17-19    | 0.44847 | 0.8503  |    9721   |    6037   |          1.6102 |          503.96 |          365.36 | [["2025-06-26"], ["2025-06-12"]] | [["2025-06-12"], ["2025-06-12"]] |                                14 |                                   0 |                14 |                 0 |                        14 |           115 |            98 |
| 恆安里   | 行仁里   | 民權東路      |   2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 07-09    | 0.44847 | 0.8503  |    1534.5 |     987.5 |          1.5539 |          503.96 |          365.36 | [["2025-06-26"], ["2025-06-12"]] | [["2025-06-12"], ["2025-06-12"]] |                                14 |                                   0 |                14 |                 0 |                        14 |           115 |            98 |
| 恆安里   | 行仁里   | 民權東路      |   2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 17-19    | 0.44847 | 0.8503  |    2018   |    1413.5 |          1.4277 |          503.96 |          365.36 | [["2025-06-26"], ["2025-06-12"]] | [["2025-06-12"], ["2025-06-12"]] |                                14 |                                   0 |                14 |                 0 |                        14 |           115 |            98 |

恆安／行仁為新MAIN×W14順位1，3個車種×窗範圍；不是四個窗層皆過。中原／復華順位2，僅2025小型車晚峰1範圍。兩對都不直接共享完整同情境日期群組的logicalpair／approach／nativeID／原有向邊，但仍不代表統計獨立。事故背景是全里，沒有道路分配。來源ID／SHA／weekday／daytype逐列在applied_pair_scope_registry及date_qualification，兩端異日保存，不交換端點。

## Table 5 — 原13組STRICT C1全比較

|   original_rank | name_a   | name_b   |   D_env |   D_max |   D_road_max |   MAIN_row_completeness |   STRICT_row_completeness |   native_source_count | original_Plan_A_selected   |
|----------------:|:---------|:---------|--------:|--------:|-------------:|------------------------:|--------------------------:|----------------------:|:---------------------------|
|               1 | 龍泉里   | 古莊里   | 1.3355  |  2.8945 |       2.8945 |                       8 |                         8 |                    16 | True                       |
|               2 | 朝陽里   | 隆和里   | 1.4227  |  2.8226 |       2.8226 |                       8 |                         8 |                    16 | True                       |
|               3 | 延平里   | 隆和里   | 1.4363  |  2.8226 |       2.8226 |                       8 |                         8 |                    16 | False                      |
|               4 | 三重里   | 東新里   | 1.3698  |  2.4008 |       2.4008 |                       8 |                         4 |                    16 | False                      |
|               5 | 三重里   | 東明里   | 1.1338  |  2.4008 |       2.4008 |                       8 |                         8 |                    16 | False                      |
|               6 | 南芳里   | 隆和里   | 0.93263 |  1.997  |       1.997  |                       8 |                         8 |                    16 | False                      |
|               7 | 朝陽里   | 南芳里   | 1.2102  |  1.7839 |       1.7839 |                       8 |                         8 |                    16 | False                      |
|               8 | 昌隆里   | 誠安里   | 1.0211  |  1.6756 |       1.6756 |                       8 |                         8 |                    16 | False                      |
|               9 | 建安里   | 華聲里   | 0.88078 |  1.6565 |       1.6565 |                       8 |                         8 |                    16 | False                      |
|              10 | 南港里   | 三重里   | 0.91069 |  1.6507 |       1.6507 |                       8 |                         8 |                    16 | False                      |
|              11 | 中吉里   | 中原里   | 0.94266 |  1.6499 |       1.6499 |                       8 |                         8 |                    16 | False                      |
|              12 | 興光里   | 興家里   | 1.0342  |  1.8913 |       1.5546 |                       8 |                         8 |                    16 | False                      |
|              13 | 新富里   | 東明里   | 0.76981 |  1.9011 |       1.9011 |                       4 |                         4 |                     8 | False                      |

全部七變數差、通過的道路變數、實際車種／窗／方向／日期／交通原值及自身跨度見封存3.3R type_C1_STRICT_13_comparison。C1原13／49／72不變。原排序先STRICT、MAIN範圍列數、D_road_max、ID，不冒稱原排序是獨立情境數。龍泉／古莊首位且資料完整，保留；朝陽／隆和原次位仍合格，修訂A因固定規模由不同問題B替換，並非事故結果不合預期。PlanD按明示地理目的採原順位12興光／興家，前11位及最接近替代者逐項保留，不重寫原排名。

## Table 6 — C2另立探索性設計

| date_scenario   |   MAIN |   RELAXED |   STRICT |
|:----------------|-------:|----------:|---------:|
| E0              |     16 |        19 |        5 |
| W14             |     33 |        45 |       12 |
| W28             |     33 |        45 |       12 |
| W56             |     33 |        45 |       12 |
| D14             |     38 |        51 |       14 |
| D28             |     43 |        56 |       18 |
| D56             |     43 |        56 |       18 |

MAIN E0的16對是**部分共享設計本身**的新增，不是日期放寬成果；W14的33對中另有日期機會，D28達43。C2保留原C道路差及實際長度，不施B比值；不能稱C1、來源獨立或控制暴露。可補充來源相依問題，但本輪主方案已有A/B/C1/D且規模有限，沒有為湊類型納入C2；完整候選及依賴仍可供另行人工選擇。

## Table 7 — 原8個STRICT D全比較

|   original_rank | district_name   | village_name   |   observed_accident_count |   fitted_conditional_mean |   raw_residual |   absolute_residual |   observed_to_fitted_ratio |   joint_scope_completeness |   strict_200_joint_scope_completeness |
|----------------:|:----------------|:---------------|--------------------------:|--------------------------:|---------------:|--------------------:|---------------------------:|---------------------------:|--------------------------------------:|
|               1 | 大安區          | 龍門里         |                       172 |                   172.07  |      -0.071032 |            0.071032 |                    0.99959 |                          6 |                                     4 |
|               2 | 大安區          | 龍雲里         |                        67 |                    67.167 |      -0.16662  |            0.16662  |                    0.99752 |                          2 |                                     2 |
|               3 | 松山區          | 美仁里         |                       105 |                   104.13  |       0.87407  |            0.87407  |                    1.0084  |                          2 |                                     2 |
|               4 | 大安區          | 錦安里         |                        77 |                    76.289 |       0.71116  |            0.71116  |                    1.0093  |                          2 |                                     2 |
|               5 | 文山區          | 明興里         |                        44 |                    45.028 |      -1.0281   |            1.0281   |                    0.97717 |                          2 |                                     2 |
|               6 | 信義區          | 敦厚里         |                        86 |                    88.048 |      -2.0479   |            2.0479   |                    0.97674 |                          2 |                                     2 |
|               7 | 大安區          | 建倫里         |                        83 |                    86.148 |      -3.1482   |            3.1482   |                    0.96346 |                          2 |                                     2 |
|               8 | 大同區          | 朝陽里         |                        78 |                    81.148 |      -3.1478   |            3.1478   |                    0.96121 |                          2 |                                     2 |

全部19個MAIN D、固定全456環境分位、實際原生值／共同原邊／跨年雙車種及長度在3.3R完整表。龍門172件／mu172.071／OFR0.999587／絕對差0.071仍首位，但先經來源完整性，不能只以OFR選典型。MAIN有188m背景而STRICT只取>=200m，PlanB嚴格適用範圍另存，不以全里其他道路補長度。小殘差不是安全或低風險認定。

## Table 8 — 原七里選樣審查

|   village_id | district   | village   | role   |   original_rank | reason                                                                                                    |   Y |      mu |     OFR |
|-------------:|:-----------|:----------|:-------|----------------:|:----------------------------------------------------------------------------------------------------------|----:|--------:|--------:|
|   6300600008 | 大同區     | 光能里    | A      |               1 | Frozen display priority                                                                                   |  75 | 103.25  | 0.72639 |
|   6300600011 | 大同區     | 雙連里    | A      |               1 | Frozen display priority                                                                                   | 153 | 114.92  | 1.3314  |
|   6300300012 | 大安區     | 龍泉里    | C      |               1 | MAIN B absent -> C1 complementary question                                                                |  40 |  67.143 | 0.59574 |
|   6300300014 | 大安區     | 古莊里    | C      |               1 | MAIN B absent -> C1 complementary question                                                                | 102 | 138.01  | 0.73908 |
|   6300600006 | 大同區     | 朝陽里    | C      |               2 | Complementary MAIN case with a new road                                                                   |  78 |  81.148 | 0.96121 |
|   6300600015 | 大同區     | 隆和里    | C      |               2 | Complementary MAIN case with a new road                                                                   | 124 | 136.24  | 0.91018 |
|   6300300041 | 大安區     | 龍門里    | D      |               1 | First original STRICT/MAIN reference after MAIN>=100m joint completeness, then OFR proximity, residual,ID | 172 | 172.07  | 0.99959 |

原實際程式依首MAIN A（DIRECT／STRICT先）、因MAIN B缺席取首C1、再首不同道路C1及首D；全部原排名已重現，未保存人工理由標UNKNOWN。原MAIN A40／DIRECT5、原Q6八對、C1全部13／49、D全部8／19及被跳過候選均保留。A的光能／雙連共享同一承德代理，研究問題是整里落差與道路背景，不是宣稱一里活動較高。

## Table 9 — 全部原／討論／修訂方案

| plan            |   distinct_villages |   roles | types                 | districts                                | roads                                          |   unique_village_observation_rows |   unique_native_observation_contexts |   logical_pairs_count |   original_directed_edges_count |   native_source_IDs_count |   endpoint_approaches_count |   workbooks_count |   minimum_actual_scope_m |   exploratory_roles | benefit                                                        |
|:----------------|--------------------:|--------:|:----------------------|:-----------------------------------------|:-----------------------------------------------|----------------------------------:|-------------------------------------:|----------------------:|--------------------------------:|--------------------------:|----------------------------:|------------------:|-------------------------:|--------------------:|:---------------------------------------------------------------|
| ORIGINAL_A      |                   7 |       4 | ["A", "C1", "D"]      | ["大同區", "大安區"]                     | ["和平東路", "承德路", "重慶北路"]             |                                72 |                                   48 |                     6 |                             147 |                        80 |                          10 |                16 |                   188.42 |                   0 | Original/discussed baseline retained; not acceptance           |
| ORIGINAL_B      |                   5 |       3 | ["A", "C1", "D"]      | ["大同區", "大安區"]                     | ["和平東路", "承德路"]                         |                                48 |                                   32 |                     4 |                              73 |                        56 |                           7 |                10 |                   254.22 |                   0 | Original/discussed baseline retained; not acceptance           |
| ORIGINAL_C      |                   6 |       4 | ["A", "B", "C1", "D"] | ["大安區", "文山區"]                     | ["和平東路", "忠孝東路", "興隆路"]             |                                56 |                                   48 |                     7 |                             150 |                        84 |                          12 |                17 |                   188.42 |                   1 | Original/discussed baseline retained; not acceptance           |
| ORIGINAL_A_PLUS |                   7 |       4 | ["A", "B", "C1", "D"] | ["大同區", "大安區"]                     | ["和平東路", "忠孝東路", "承德路"]             |                                64 |                                   48 |                     7 |                             108 |                        80 |                          12 |                16 |                   188.42 |                   1 | Original/discussed baseline retained; not acceptance           |
| A               |                   7 |       4 | ["A", "B", "C1", "D"] | ["中山區", "大同區", "大安區"]           | ["和平東路", "承德路", "民權東路"]             |                                62 |                                   46 |                     7 |                             133 |                        76 |                          12 |                16 |                   188.42 |                   0 | A+B+C1+D; newW14B replaces second C1 road                      |
| B               |                   5 |       3 | ["A", "C1", "D"]      | ["大同區", "大安區"]                     | ["和平東路", "承德路"]                         |                                48 |                                   32 |                     4 |                              73 |                        56 |                           7 |                10 |                   254.22 |                   0 | E0 STRICT;5villages accepted as conservative alternative       |
| C               |                   7 |       4 | ["A", "B", "D"]       | ["中山區", "大同區", "大安區"]           | ["南京東路", "和平東路", "承德路", "民權東路"] |                                48 |                                   40 |                     8 |                             143 |                        72 |                          15 |                18 |                   188.42 |                   0 | Two MAIN W14 B; no C1 role, second B has only1context          |
| D               |                   7 |       4 | ["A", "B", "C1", "D"] | ["中山區", "大同區", "大安區", "文山區"] | ["和平東路", "承德路", "民權東路", "興隆路"]   |                                62 |                                   46 |                     7 |                             189 |                        84 |                          13 |                18 |                   188.42 |                   0 | Existing Xinglong crossyear context;4districts, no new sources |

原A+七里不是已接受方案，其民輝／光武仍僅原RELAXED E0，未因日期修訂取得MAIN。修訂A用恆安／行仁替換朝陽／隆和，獲不同來源MAIN×W14 B，失去第二條重慶北C1問題。B保留原E0+STRICT五里，可不滿6；C納兩組MAIN B、保留A/D但沒有C1角色，第二B窄至一個晚峰小型車範圍；D納原新增10中的興光／興家跨年情境，增加文山但來源／道路負擔較大。所有原生ID／完整原邊／approach／工作簿／日期實體清單在plan_source_identity_registry，不以計數推算統計有效N、工時或代表性。

## Table 10 — 建議主方案

| case_type   | district_name   | village_name   | roads        | case_scenario   | date_scenario   |   actual_role_rank |   min_actual_m |   max_actual_m | question                                                                             | reason                                                                                              |
|:------------|:----------------|:---------------|:-------------|:----------------|:----------------|-------------------:|---------------:|---------------:|:-------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------|
| A           | 大同區          | 光能里         | ['承德路']   | MAIN            | E0              |                  1 |         455.04 |         455.04 | 都市環境與條件平均相近但整里事故負擔不同，哪些道路／路口背景可能支持或限制宏觀解釋？ | Preserve original first STRICT A model-gap question; shared traffic proxy is not the proposed cause |
| A           | 大同區          | 雙連里         | ['承德路']   | MAIN            | E0              |                  1 |         314.94 |         314.94 | 都市環境與條件平均相近但整里事故負擔不同，哪些道路／路口背景可能支持或限制宏觀解釋？ | Preserve original first STRICT A model-gap question; shared traffic proxy is not the proposed cause |
| B           | 中山區          | 恆安里         | ['民權東路'] | MAIN            | W14             |                  1 |         503.96 |         503.96 | 原MAIN環境相近、不同來源原生活動有差異時，局部事故背景能否提供描述性互補？           | Earliest narrow-date MAIN B; fixed new source/environment displayrank1, not accident direction      |
| B           | 中山區          | 行仁里         | ['民權東路'] | MAIN            | W14             |                  1 |         365.36 |         365.36 | 原MAIN環境相近、不同來源原生活動有差異時，局部事故背景能否提供描述性互補？           | Earliest narrow-date MAIN B; fixed new source/environment displayrank1, not accident direction      |
| C1          | 大安區          | 龍泉里         | ['和平東路'] | MAIN            | E0              |                  1 |         290.47 |         290.47 | 完全共享的道路活動背景下，道路環境差異與局部事故情境如何並列？                       | Original first STRICT C1 complementary road-environment question                                    |
| C1          | 大安區          | 古莊里         | ['和平東路'] | MAIN            | E0              |                  1 |         254.22 |         254.22 | 完全共享的道路活動背景下，道路環境差異與局部事故情境如何並列？                       | Original first STRICT C1 complementary road-environment question                                    |
| D           | 大安區          | 龍門里         | ['和平東路'] | MAIN            | E0              |                  1 |         188.42 |         258.71 | 接近保存條件平均且資料較完整的里，能否作描述性參考？                                 | Original first reference after source completeness; retain actual MAIN ranges                       |

**優先建議修訂A；若不接受新的日期可比工作假設，改採B或保留原A。** 不是宣稱新A唯一正確；若研究目的更重地理跨年情境，D有明確互補。所有選定角色最接近至少三個其他合格者（若存在）及全部較高原順位者見selected_vs_alternative_candidate_registry；MAIN B只兩對，故每對只有1個同規格其他候選，不捏造三個或偷放RELAXED。B/C替代比較及排序不含事故／殘差／OFR；差異方向反例保留。

## Table 11 — 主方案實際交通活動值

| village_name   | road_family   |   calendar_year | metric                                     | direction   | window   |   upstream_count |   downstream_count |   endpoint_average_proxy |   effective_length_m | upstream_date   | downstream_date   |
|:---------------|:--------------|----------------:|:-------------------------------------------|:------------|:---------|-----------------:|-------------------:|-------------------------:|---------------------:|:----------------|:------------------|
| 光能里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 07-09    |             2125 |               2464 |                   2294.5 |               455.04 | ["2024-09-03"]  | ["2024-09-03"]    |
| 雙連里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 07-09    |             2125 |               2464 |                   2294.5 |               314.94 | ["2024-09-03"]  | ["2024-09-03"]    |
| 光能里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 17-19    |             2324 |               3344 |                   2834   |               455.04 | ["2024-09-03"]  | ["2024-09-03"]    |
| 雙連里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 17-19    |             2324 |               3344 |                   2834   |               314.94 | ["2024-09-03"]  | ["2024-09-03"]    |
| 光能里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 07-09    |              714 |                610 |                    662   |               455.04 | ["2024-09-03"]  | ["2024-09-03"]    |
| 雙連里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 07-09    |              714 |                610 |                    662   |               314.94 | ["2024-09-03"]  | ["2024-09-03"]    |
| 光能里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 17-19    |              860 |                985 |                    922.5 |               455.04 | ["2024-09-03"]  | ["2024-09-03"]    |
| 雙連里         | 承德路        |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 17-19    |              860 |                985 |                    922.5 |               314.94 | ["2024-09-03"]  | ["2024-09-03"]    |
| 光能里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 07-09    |             1572 |               2289 |                   1930.5 |               455.04 | ["2025-06-11"]  | ["2025-06-11"]    |
| 雙連里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 07-09    |             1572 |               2289 |                   1930.5 |               314.94 | ["2025-06-11"]  | ["2025-06-11"]    |
| 光能里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 17-19    |             1718 |               3524 |                   2621   |               455.04 | ["2025-06-11"]  | ["2025-06-11"]    |
| 雙連里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | N           | 17-19    |             1718 |               3524 |                   2621   |               314.94 | ["2025-06-11"]  | ["2025-06-11"]    |
| 光能里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 07-09    |              699 |                584 |                    641.5 |               455.04 | ["2025-06-11"]  | ["2025-06-11"]    |
| 雙連里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 07-09    |              699 |                584 |                    641.5 |               314.94 | ["2025-06-11"]  | ["2025-06-11"]    |
| 光能里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 17-19    |              912 |                939 |                    925.5 |               455.04 | ["2025-06-11"]  | ["2025-06-11"]    |
| 雙連里         | 承德路        |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | N           | 17-19    |              912 |                939 |                    925.5 |               314.94 | ["2025-06-11"]  | ["2025-06-11"]    |
| 恆安里         | 民權東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 17-19    |             7832 |              11610 |                   9721   |               503.96 | ["2025-06-26"]  | ["2025-06-12"]    |
| 行仁里         | 民權東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 17-19    |             5851 |               6223 |                   6037   |               365.36 | ["2025-06-12"]  | ["2025-06-12"]    |
| 恆安里         | 民權東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 07-09    |             1732 |               1337 |                   1534.5 |               503.96 | ["2025-06-26"]  | ["2025-06-12"]    |
| 行仁里         | 民權東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 07-09    |             1142 |                833 |                    987.5 |               365.36 | ["2025-06-12"]  | ["2025-06-12"]    |
| 恆安里         | 民權東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 17-19    |             2007 |               2029 |                   2018   |               503.96 | ["2025-06-26"]  | ["2025-06-12"]    |
| 行仁里         | 民權東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 17-19    |             1604 |               1223 |                   1413.5 |               365.36 | ["2025-06-12"]  | ["2025-06-12"]    |
| 龍泉里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             3679 |               4484 |                   4081.5 |               290.47 | ["2024-05-23"]  | ["2024-05-23"]    |
| 古莊里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             3679 |               4484 |                   4081.5 |               254.22 | ["2024-05-23"]  | ["2024-05-23"]    |
| 龍泉里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             1542 |               2134 |                   1838   |               290.47 | ["2024-05-23"]  | ["2024-05-23"]    |
| 古莊里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             1542 |               2134 |                   1838   |               254.22 | ["2024-05-23"]  | ["2024-05-23"]    |
| 龍泉里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1255 |               1268 |                   1261.5 |               290.47 | ["2024-05-23"]  | ["2024-05-23"]    |
| 古莊里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1255 |               1268 |                   1261.5 |               254.22 | ["2024-05-23"]  | ["2024-05-23"]    |
| 龍泉里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |              738 |               1014 |                    876   |               290.47 | ["2024-05-23"]  | ["2024-05-23"]    |
| 古莊里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |              738 |               1014 |                    876   |               254.22 | ["2024-05-23"]  | ["2024-05-23"]    |
| 龍泉里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             4131 |               4525 |                   4328   |               290.47 | ["2025-06-25"]  | ["2025-09-09"]    |
| 古莊里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             4131 |               4525 |                   4328   |               254.22 | ["2025-06-25"]  | ["2025-09-09"]    |
| 龍泉里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             1621 |               2197 |                   1909   |               290.47 | ["2025-06-25"]  | ["2025-09-09"]    |
| 古莊里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             1621 |               2197 |                   1909   |               254.22 | ["2025-06-25"]  | ["2025-09-09"]    |
| 龍泉里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1170 |               1284 |                   1227   |               290.47 | ["2025-06-25"]  | ["2025-09-09"]    |
| 古莊里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1170 |               1284 |                   1227   |               254.22 | ["2025-06-25"]  | ["2025-09-09"]    |
| 龍泉里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |              640 |                928 |                    784   |               290.47 | ["2025-06-25"]  | ["2025-09-09"]    |
| 古莊里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |              640 |                928 |                    784   |               254.22 | ["2025-06-25"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1268 |               1451 |                   1359.5 |               258.71 | ["2024-05-23"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             4484 |               4419 |                   4451.5 |               258.71 | ["2024-05-23"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |             1014 |               1083 |                   1048.5 |               258.71 | ["2024-05-23"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             2134 |               2449 |                   2291.5 |               258.71 | ["2024-05-23"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1284 |               1580 |                   1432   |               258.71 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             4525 |               5110 |                   4817.5 |               258.71 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |              928 |               1088 |                   1008   |               258.71 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             2197 |               2478 |                   2337.5 |               258.71 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 07-09    |             1469 |               1435 |                   1452   |               255.13 | ["2024-05-08"]  | ["2024-05-23"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 07-09    |             1970 |               2204 |                   2087   |               255.13 | ["2024-05-08"]  | ["2024-05-23"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 17-19    |             1456 |               1580 |                   1518   |               255.13 | ["2024-05-08"]  | ["2024-05-23"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 17-19    |             3644 |               4376 |                   4010   |               255.13 | ["2024-05-08"]  | ["2024-05-23"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 07-09    |             1458 |               1297 |                   1377.5 |               255.13 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 07-09    |             1933 |               2232 |                   2082.5 |               255.13 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | W           | 17-19    |             1459 |               1475 |                   1467   |               255.13 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | W           | 17-19    |             3537 |               4528 |                   4032.5 |               255.13 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1451 |               1739 |                   1595   |               188.42 | ["2024-05-08"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             4419 |               3971 |                   4195   |               188.42 | ["2024-05-08"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |             1083 |               1474 |                   1278.5 |               188.42 | ["2024-05-08"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             2449 |               2765 |                   2607   |               188.42 | ["2024-05-08"]  | ["2024-05-08"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 07-09    |             1580 |               1631 |                   1605.5 |               188.42 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 07-09    |             5110 |               4179 |                   4644.5 |               188.42 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_SMALL               | E           | 17-19    |             1088 |               1545 |                   1316.5 |               188.42 | ["2025-09-09"]  | ["2025-09-09"]    |
| 龍門里         | 和平東路      |            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | E           | 17-19    |             2478 |               2760 |                   2619   |               188.42 | ["2025-09-09"]  | ["2025-09-09"]    |

本表是原生一般車道直進事件／兩小時，非全年全里流量。完整sourceID／SHA／原邊、原始0與NA、inclusive／共界、指定日期與日型見source_lineage、date_qualification及角色應用表。原2580局部加權層不混入；EI022／EI064D及unadjusted_count_proxy NA不解除。相同日期也未證同步；AM07–09對全年里級同鐘點背景仍異日／異空間，T1為06–09不乘2/3，五項車種事故背景NA不補。

## Table 12 — 待學生確認

| decision          | proposal                                                                                                                              | student_acceptance   |
|:------------------|:--------------------------------------------------------------------------------------------------------------------------------------|:---------------------|
| Recommended7      | 大同光能／雙連，大安龍泉／古莊／龍門，中山恆安／行仁                                                                                  | PENDING              |
| Sameweekday W14   | Accept only as comparability sensitivity; correspondinggap≤14, actualBfourspan14                                                      | PENDING              |
| Same-daytype D    | Keep sensitivity, no additionalMAIN B beyondW14; not needed forprimary                                                                | PENDING              |
| C2                | Do not force intoprimary; optionalpartial-sharing design with source dependence                                                       | PENDING              |
| RELAXED           | Not in revisedA/B/C/D; old民輝／光武 remains discussed/exploratory baseline                                                           | PENDING              |
| Originalvsrevised | A gains trueMAIN×W14 distinct-sourceB, loses second originalC1 Chongqing question; originalA still defensible if no newdates accepted | PENDING              |
| Conservative      | PlanB E0+STRICT5villages; do not force6                                                                                               | PENDING              |
| Geography         | PlanD existing Xinglong crossyear7;4districts, more roads/sources                                                                     | PENDING              |
| FutureATER4/5/6   | Draftcontracts only; exact main spatialdistanceTBD before microOutcomes; authorize separately                                         | PENDING              |

## 十六項研究決策回答

1. 原E0排除140個至少存在非日期條件相容不同來源範圍的里對；148對有這種基礎，其中8原E0合格。這不是140組MAIN B。新規格恢復88對，其餘52仍無新日期資格。
2. W14／W28／W56皆74里對、318範圍，相對原E0各新增66對；沒有因28或56更寬而宣稱額外成效。
3. D14為75對／326範圍，新67對；D28／D56為96對／446範圍，新88對。自身與四端點另加14天敏感度時，D28回到75對，不把此限制偷偷套E0。
4. 88個新日期里對中3對符合原MAIN環境相似門檻，但還須原交通比與實際長度；最終MAIN B為2對。
5. 有：恆安／行仁及中原／復華，均MAIN×W14。完整4數值範圍及失敗窗保留，不當原MAIN或同步獨立流量。
6. 原35MAIN CONTEXT轉為不同來源DIRECT為0；不能因新增Q6日期機會宣稱宏觀落差已得到直接交通比較。
7. MAIN沒有A/B交集；RELAXED W14有4對、D14有5對、D28有9對，僅敏感度。研究價值相交也不是活動解釋殘差或因果證據。
8. 龍泉／古莊原首C1適合共享背景下道路差問題；朝陽／隆和原第二仍合格；興光／興家原順位12適合文山既有跨年地理互補。其他10對完整保留，不能斷言不如已選或不合格。
9. C2提供相依來源問題的探索互補，但不能作C1／B替代；目前不為增加類型納入主方案，若接受須另明示問題與依賴。
10. 龍門仍可作D；原完整性及STRICT／MAIN長度差先於OFR解讀，樣本內參考不是安全認定。
11. 光能／雙連仍保留為唯一原STRICT A；其共享代理讓可解釋範圍更受限，不作其中一里流量較高主張。
12. 龍泉／古莊保留；朝陽／隆和仍合格，但主方案以B替換問題。若重視兩種C1道路，可保留原A而非硬把兩者都加到超規模。
13. 不必為補MAIN B而納民輝／光武；它們只有原RELAXED探索角色，A+只是討論基準。所有原Q6條件與反證保存。
14. 修訂A建議光能、雙連、龍泉、古莊、龍門、恆安、行仁七里，尚待接受。
15. 原A/C1/D順位與新B固定來源／環境順位、問題互補與有限規模共同決定。不是依B/C事故方向挑選；近鄰替代、較高原順位跳過原因、取捨及成本實體清冊皆有保存。
16. 新增限制包括日期可比假設、辦公日型代理、未知天氣活動、跨日期群組來源聯集規則與C2設計差異；原異日／未測支路／非全市代表／非完整暴露限制仍在。MAIN B沒有STRICT資格，不能模糊兩維度。

## 後續契約、重現與驗證

Case Cards11份、Pair Cards5份，按實際角色／年／車種／窗／原方向／有序日期列值；卡片聯集不能替代單一角色適用範圍。ATER4空間／車種與ATER5／6僅更新設計，尚未執行。10／20／30m是搜索候選；主要距離TBD，必須依精度metadata在微觀Outcome前另行凍結，不以成功率挑；事件唯一鍵、多標籤、歧義／無目標／未知互斥統計，禁止最近路強派。第一當事人與全部涉及另核對正式兩年代碼及去重，現有五項NA不補。

重現：control→packages→cards_design→presentation→execute_review→verify→publication→closeout。只讀sealed3.3R與固定原來源，沒有重跑原producer、Notebook或交通解析。新Review只讀本包保存表／圖，乾淨kernel保存輸出。完成檔拒絕覆寫；重建用相同兄弟來源結構的獨立副本。獨立驗證及最後scope supplement逐項記錄，技術PASS不等於學生／教授／全組研究接受。

四階段聯合增量封存只是提案：原3.3／3.4及修訂3.3R／3.4R；原件、初版失敗與完整來源仍本機，HOLD不刪。沒有正式stage副本、Stage／Commit／Push／Pull／fetch／Merge或設定變更。政府來源與©OpenStreetMap contributors／ODbL署名保留，事故彙整／模型／來源陣列仍須逐檔隱私及權利審查，私人Repository不免審。

**完成後停止，等待ChatGPT及學生審查。全部PROPOSED_PENDING_STUDENT_ACCEPTANCE；不進ATER4／5／6、不選已核准最終案例、不新增道路／站點／微觀事件／模型／檢定／MC／Bootstrap／權重／AADT／VKT／全年暴露或事故率。原Yellow／B、空間時間Orange、正式87%，P21 STOP維持。**
