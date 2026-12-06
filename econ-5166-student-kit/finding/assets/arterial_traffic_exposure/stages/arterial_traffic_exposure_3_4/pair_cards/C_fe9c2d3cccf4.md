# Type C Pair Card — 大安區龍泉里／大安區古莊里

狀態：PROPOSED_PENDING_STUDENT_ACCEPTANCE。方案／角色：[{'plan': 'A', 'role_id': 'A_C_2', 'scenario': 'MAIN', 'strict_qualified': True}, {'plan': 'B', 'role_id': 'B_C_2', 'scenario': 'MAIN', 'strict_qualified': True}]。MAIN／STRICT或RELAXED身份依封存3.3，不是學生已核准。

## 環境與整里模型背景

D_env=1.335486，D_max=2.894451，模型條件平均比=2.055445；整里事故差=-62，絕對差=62，OFR差=-0.143339。殘差方向不是絕對擬合表現或交通因果。

| variable           |             a |            b |     a_minus_b |   city_SD_difference |
|:-------------------|--------------:|-------------:|--------------:|---------------------:|
| RD                 |    37.7202    |    36.8544   |     0.865838  |            0.0873534 |
| MR                 |     0         |     0.308827 |    -0.308827  |           -2.89445   |
| JF                 |     9.53983   |     6.81371  |     2.72612   |            1.1432    |
| population_density | 53274.9       | 33912.9      | 19362.1       |            1.08086   |
| elderly_ratio      |     0.20212   |     0.229105 |    -0.0269858 |           -0.78531   |
| children_ratio     |     0.198059  |     0.160353 |     0.0377061 |            0.99934   |
| area_km2           |     0.0972643 |     0.223005 |    -0.125741  |           -0.093021  |

## 交通及幾何範圍

| road_family   |   year | metric                                     | window   | direction   | ordered_endpoint_dates          |   a_value |   b_value |   a_minus_b |   traffic_ratio |   a_effective_m |   b_effective_m | shared_type           |
|:--------------|-------:|:-------------------------------------------|:---------|:------------|:--------------------------------|----------:|----------:|------------:|----------------:|----------------:|----------------:|:----------------------|
| 和平東路      |   2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 07-09    | E           | [["2024-05-23"],["2024-05-23"]] |    4081.5 |    4081.5 |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2024 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    | E           | [["2024-05-23"],["2024-05-23"]] |    1838   |    1838   |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2024 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    | E           | [["2024-05-23"],["2024-05-23"]] |    1261.5 |    1261.5 |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2024 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    | E           | [["2024-05-23"],["2024-05-23"]] |     876   |     876   |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 07-09    | E           | [["2025-06-25"],["2025-09-09"]] |    4328   |    4328   |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    | E           | [["2025-06-25"],["2025-09-09"]] |    1909   |    1909   |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    | E           | [["2025-06-25"],["2025-09-09"]] |    1227   |    1227   |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |
| 和平東路      |   2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    | E           | [["2025-06-25"],["2025-09-09"]] |     784   |     784   |           0 |               1 |         290.466 |          254.22 | C1_EXACT_SHARED_PROXY |

此表保留原合格背景；PlanB主要適用範圍另以applied_pair_scope_registry的STRICT200m為準，不能把額外MAIN範圍當STRICT。所有端點、原生ID、工作簿SHA與原邊在selected_candidate_source_lineage、case_role_scope_application及已保存有效／inclusive WKT。C1只共享列出的原生事件代理，不代表兩里全部道路活動相同；C2只部分共享不必然等值。直接比較為同道路／年／方向／車種／窗／有序日期regime；不跨層比較局部加權值。未取得新道路事故結果。

## 待驗證描述性問題

同一局部原生代理沿線、不同RD／MR／JF環境，未來事故在共享道路及其他道路如何分布？

可能相容情境：不同路口／非路口或其他道路負擔可能補充宏觀空間異質性。

必須保留的反證：若共享道路事故類似或差異主要在其他道路，保留反向情境；不能說已控制全部暴露。

替代解釋包括支路／車道範圍、異日、未測人口活動及道路設計、整里與局部道路不同尺度、目的性來源與共同觀測。指定日活動不等於全年暴露；未調整計數只用原有nonmissing unadjusted_count_proxy，EI022／EI064D限制不解除。

研究卡沒有作事故道路吸附、車種分類、風險或因果分析。後續須學生接受空間／車種設計並另授權ATER4／5／6。

## 封存3.3逐門檻證據補充

| role_id   | scenario   | qualified_in_sealed3_3   | failed_conditions   |   actual_length_requirement_m | actual_primary_application   |   minimum_primary_range_m |
|:----------|:-----------|:-------------------------|:--------------------|------------------------------:|:-----------------------------|--------------------------:|
| A_C_2     | STRICT     | True                     | []                  |                           200 | MAIN                         |                    254.22 |
| A_C_2     | MAIN       | True                     | []                  |                           100 | MAIN                         |                    254.22 |
| A_C_2     | RELAXED    | True                     | []                  |                            50 | MAIN                         |                    254.22 |
| B_C_2     | STRICT     | True                     | []                  |                           200 | STRICT                       |                    254.22 |
| B_C_2     | MAIN       | True                     | []                  |                           100 | STRICT                       |                    254.22 |
| B_C_2     | RELAXED    | True                     | []                  |                            50 | STRICT                       |                    254.22 |

所有數字直接來自已seal資格與實際主要範圍；完整RMS／最大差／模型比／事故差／活動比及D門檻見case_role_threshold_evidence.csv與原Protocol。未通過較嚴格情境不改MAIN；PlanC B僅RELAXED，PlanB實際主範圍採STRICT200m。這不是新資格或新分析。
