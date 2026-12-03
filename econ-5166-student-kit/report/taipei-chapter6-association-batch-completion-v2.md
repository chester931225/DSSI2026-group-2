# Chapter 6 — 修訂版最終資格與研究交接（v2）

48個原未合格PPML已全部在原有限BFGS端點接續一次Damped Newton更新後通過原數值契約。4次人工擬合完成；48次真實修復，累計222次真實擬合，174個唯一Model ID均有合格有效結果。原126個合格模型及B27失敗紀錄完整保持。

原失敗為原Score未過關且BFGS回報precision loss。已採展示增量尺度，不能歸因為「完全未標準化」。正計數列滿參數秩、有限offset與正權重提供有限解的充分條件；原曲率合法。穩定局部objective差可辨識大型objective相減難以顯示的改善，支持F2精度限制，但未保存原line search，不能斷言唯一停止機制。全部48次更新均完整接受步長1，沒有重啟或改門檻。

原已驗收的組成結果保持：道路密度+5 km/km²對路口比例+2.53730pp；major+10pp對路口−1.57695pp、追撞+0.741462pp；人口密度+1萬人/km²對人車代理+0.966043pp。拓樸J/L+1節點/km對路口+1.65148pp，與原RD同時納入後RD+1.61516pp；不能解釋為機制或中介。

修復後事故總量模型：道路密度+5 km/km²的CMR=1.309382，條件平均約+30.9382%，局部AME+26.1350件／里／兩年；major+10pp約+5.1049%。受傷觀測人次模型：RD約+30.9941%，major約+6.2681%，後者局部AME+7.8211觀測人次／里／兩年。這些是模型條件平均，非駕駛事故風險或獨立受傷人數。

人口密度+1萬人/km²：事故總量CMR=0.811034，約−18.8966%；面積時間offset集中模型CMR=0.981444，約−1.8556%，等里模型率局部AME約−3.9471件／年／固定km²。原未調整事故密度相關r=+0.400875，條件集中點估計略負；不能將調整前後差異視為已辨識混淆或因果。自由面積γ約0.344995（N）、0.341253（受傷），與固定offset係數1的目標有別；γ=1未正式檢定。

有效事故offset模型的major+10pp CMR約1.011248，模型率AME約+0.014830觀測受傷人次／有效事故；不與總量AME混用。Nvalid44,211與事故總數44,212分開，工作權重仍為1。

原84LODO、14年度、18GEO、3R20及8低N模型現在全部數值合格。道路密度×事故總量LODO AME為+23.5550至+27.4113件，12/12同向；major×受傷為+6.4920至+10.0348觀測人次，12/12同向。人口密度×集中模型的count AME為−4.7103至+0.1359件，11/12保持負向，不能宣稱方向完全穩健。兩年度B2/B3仍為固定快照，2025比例455里與計數456里不同。高齡完整T5深夜及晚峰的刪區反向證據保持；LODO範圍不是CI。全部修復端點與原診斷AME最大差約0.000002292，不能據此回溯把原失敗改判成功。

原受阻27個covariance已實算，24數值合法、3個12區cluster秩不足；加上原36，累計63次實算、56數值合法、7cluster秩不足。原受阻12個Pearson殘差Moran均完成，加上原32共44個描述位置；無置換p。單一固定城市、有限鄰域、未知依賴範圍與未支持的空間漸近仍未解決，11比較的正式Wald、SE、CI、raw p與Holm p均為NA。placeholder1不是實測p。

建議在接受上述推論限制下，有條件審查Unit6.4／6.5並結束本次數值方法搜尋。可另行決定Chapter7的證據整合；本次沒有授權或執行Chapter7。正式進度保持79%，83%／88%須對應單元由學生驗收，不新增Finding08。

原B27維持其當時失敗／推論受阻判定，本版有效結果另立。詳細48案與完整表見 [Unit6.5A報告](taipei-ppml-numerical-remediation-final-qualification-completion.md)。

## 表1 — Historical and Remediation Budget

| scope             |   historical |   new |   total |   ceiling |
|:------------------|-------------:|------:|--------:|----------:|
| Original core     |          171 |     0 |     171 |       171 |
| Topology          |            3 |     0 |       3 |         4 |
| Remediation       |            0 |    48 |      48 |        48 |
| All real attempts |          174 |    48 |     222 |       223 |
| Synthetic         |           16 |     4 |      20 |        20 |

## 表6 — Unique Model Qualification Reconciliation

|   unit |   original_unique |   original_qualified |   final_qualified |   recovered |   remaining_unqualified |
|-------:|------------------:|---------------------:|------------------:|------------:|------------------------:|
|    6.3 |                35 |                   35 |                35 |           0 |                       0 |
|    6.4 |                12 |                    5 |                12 |           7 |                       0 |
|    6.5 |               127 |                   86 |               127 |          41 |                       0 |

## 表7 — Qualified PPML Effects and Explicit Rate Units

| model_id        | variable             |   increment |   N |       CMR |   CMR_percent |         AME |   model_implied_rate_AME |
|:----------------|:---------------------|------------:|----:|----------:|--------------:|------------:|-------------------------:|
| P-N-freeA-S3    | population_density   |    10000    | 456 | 0.8110336 |   -18.89664   | -20.30706   |            NA           |
| P-N-freeA-S3    | elderly_ratio        |        0.1  | 456 | 1.110191  |    11.01905   |  10.13498   |            NA           |
| P-N-freeA-S3    | children_ratio       |        0.05 | 456 | 1.200366  |    20.03661   |  17.70677   |            NA           |
| P-N-freeA-S3    | osm_road_density     |        5    | 456 | 1.309382  |    30.93821   |  26.13505   |            NA           |
| P-N-freeA-S3    | osm_major_road_ratio |        0.1  | 456 | 1.051049  |     5.104927  |   4.827346  |            NA           |
| P-J-freeA-S3    | population_density   |    10000    | 456 | 0.8122772 |   -18.77228   | -26.74744   |            NA           |
| P-J-freeA-S3    | elderly_ratio        |        0.1  | 456 | 1.08257   |     8.257003  |  10.20657   |            NA           |
| P-J-freeA-S3    | children_ratio       |        0.05 | 456 | 1.187179  |    18.71793   |  22.07326   |            NA           |
| P-J-freeA-S3    | osm_road_density     |        5    | 456 | 1.309941  |    30.99407   |  34.73234   |            NA           |
| P-J-freeA-S3    | osm_major_road_ratio |        0.1  | 456 | 1.062681  |     6.268111  |   7.821099  |            NA           |
| P-N-areaTime-S3 | population_density   |    10000    | 456 | 0.9814441 |    -1.855589  |  -1.816009  |             -3.947065    |
| P-N-areaTime-S3 | elderly_ratio        |        0.1  | 456 | 1.151472  |    15.14717   |  13.67478   |             29.7219      |
| P-N-areaTime-S3 | children_ratio       |        0.05 | 456 | 1.231312  |    23.13123   |  20.17468   |             43.84933     |
| P-N-areaTime-S3 | osm_road_density     |        5    | 456 | 1.559408  |    55.9408    |  43.07822   |             93.62978     |
| P-N-areaTime-S3 | osm_major_road_ratio |        0.1  | 456 | 0.9749234 |    -2.50766   |  -2.462334  |             -5.351841    |
| P-J-validN-S3   | population_density   |    10000    | 456 | 1.002519  |     0.251916  |   0.3236747 |              0.003335727 |
| P-J-validN-S3   | elderly_ratio        |        0.1  | 456 | 0.9798837 |    -2.01163   |  -2.614284  |             -0.02694229  |
| P-J-validN-S3   | children_ratio       |        0.05 | 456 | 0.9902806 |    -0.9719396 |  -1.256487  |             -0.0129491   |
| P-J-validN-S3   | osm_road_density     |        5    | 456 | 1.001914  |     0.1913987 |   0.2459931 |              0.002535156 |
| P-J-validN-S3   | osm_major_road_ratio |        0.1  | 456 | 1.011248  |     1.124826  |   1.438976  |              0.0148298   |

## 表8 — Area and Offset Contracts

| model_id        |   N |   outcome_mean |   free_area_gamma | offset                             | qualified   | gamma_equals1_test                                        |
|:----------------|----:|---------------:|------------------:|:-----------------------------------|:------------|:----------------------------------------------------------|
| P-N-freeA-S3    | 456 |       96.95614 |         0.3449948 | none                               | True        | NA; no new hypothesis family and no substantive inference |
| P-J-freeA-S3    | 456 |      128.6469  |         0.3412528 | none                               | True        | NA; no new hypothesis family and no substantive inference |
| P-N-areaTime-S3 | 456 |       96.95614 |       NA         | log(period_years * fixed area)     | True        | NA; no new hypothesis family and no substantive inference |
| P-J-validN-S3   | 456 |      128.6469  |       NA         | log(injuries_valid_accident_count) | True        | NA; no new hypothesis family and no substantive inference |
| P-N-freeA-S2    | 456 |       96.95614 |         0.2697583 | none                               | True        | NA; no new hypothesis family and no substantive inference |
| P-J-freeA-S2    | 456 |      128.6469  |         0.26638   | none                               | True        | NA; no new hypothesis family and no substantive inference |

## 表9 — Revised LODO — finite ranges, not CI

| parent          | variable             |   full_AME |   qualified_drops |     minimum |     maximum |     median |   direction_preserved_N | largest_influence_model   | largest_influence_district   |
|:----------------|:---------------------|-----------:|------------------:|------------:|------------:|-----------:|------------------------:|:--------------------------|:-----------------------------|
| P-J-freeA-S3    | children_ratio       |  22.07326  |                12 |  14.61226   |  26.76176   |  22.69801  |                      12 | P-J-freeA-S3-LODO02       | 信義區                       |
| P-J-freeA-S3    | elderly_ratio        |  10.20657  |                12 |  -6.137238  |  20.40184   |  11.79861  |                      11 | P-J-freeA-S3-LODO02       | 信義區                       |
| P-J-freeA-S3    | osm_major_road_ratio |   7.821099 |                12 |   6.492003  |  10.03479   |   7.010442 |                      12 | P-J-freeA-S3-LODO08       | 文山區                       |
| P-J-freeA-S3    | osm_road_density     |  34.73234  |                12 |  31.84472   |  36.40556   |  34.78919  |                      12 | P-J-freeA-S3-LODO10       | 內湖區                       |
| P-J-freeA-S3    | population_density   | -26.74744  |                12 | -29.44409   | -22.99134   | -27.05604  |                      12 | P-J-freeA-S3-LODO11       | 士林區                       |
| P-N-areaTime-S3 | children_ratio       |  20.17468  |                12 |  14.43785   |  25.13013   |  20.39399  |                      12 | P-N-areaTime-S3-LODO02    | 信義區                       |
| P-N-areaTime-S3 | elderly_ratio        |  13.67478  |                12 |   0.5287068 |  24.69099   |  13.38629  |                      12 | P-N-areaTime-S3-LODO02    | 信義區                       |
| P-N-areaTime-S3 | osm_major_road_ratio |  -2.462334 |                12 |  -4.250037  |  -0.6240171 |  -2.485487 |                      12 | P-N-areaTime-S3-LODO08    | 文山區                       |
| P-N-areaTime-S3 | osm_road_density     |  43.07822  |                12 |  40.16011   |  45.47248   |  43.4648   |                      12 | P-N-areaTime-S3-LODO11    | 士林區                       |
| P-N-areaTime-S3 | population_density   |  -1.816009 |                12 |  -4.710264  |   0.1358872 |  -1.369608 |                      11 | P-N-areaTime-S3-LODO04    | 中山區                       |
| P-N-freeA-S3    | children_ratio       |  17.70677  |                12 |  11.39291   |  21.44739   |  18.17903  |                      12 | P-N-freeA-S3-LODO02       | 信義區                       |
| P-N-freeA-S3    | elderly_ratio        |  10.13498  |                12 |  -3.656074  |  16.67526   |  11.32682  |                      11 | P-N-freeA-S3-LODO02       | 信義區                       |
| P-N-freeA-S3    | osm_major_road_ratio |   4.827346 |                12 |   3.648303  |   6.498226  |   4.300986 |                      12 | P-N-freeA-S3-LODO08       | 文山區                       |
| P-N-freeA-S3    | osm_road_density     |  26.13505  |                12 |  23.555     |  27.41131   |  26.11456  |                      12 | P-N-freeA-S3-LODO10       | 內湖區                       |
| P-N-freeA-S3    | population_density   | -20.30706  |                12 | -22.216     | -17.60511   | -20.52874  |                      12 | P-N-freeA-S3-LODO11       | 士林區                       |

## 表12 — Covariance Recovery

| parent          |   original_blocked |   evaluated |   numerical_qualified |   inference_qualified |
|:----------------|-------------------:|------------:|----------------------:|----------------------:|
| P-N-freeA-S3    |                  9 |           9 |                     8 |                     0 |
| P-J-freeA-S3    |                  9 |           9 |                     8 |                     0 |
| P-N-areaTime-S3 |                  9 |           9 |                     8 |                     0 |

## 表13 — Moran Recovery — no permutation p

| model_id        | W          |   N |         I |   isolates |   components | residual_type   | status           |
|:----------------|:-----------|----:|----------:|-----------:|-------------:|:----------------|:-----------------|
| P-N-freeA-S3    | Queen      | 456 | 0.235376  |          3 |            4 | Pearson         | descriptive only |
| P-N-freeA-S3    | Queen-like | 456 | 0.2319693 |          0 |            1 | Pearson         | descriptive only |
| P-N-freeA-S3    | KNN4       | 456 | 0.2121258 |          0 |            1 | Pearson         | descriptive only |
| P-N-freeA-S3    | KNN8       | 456 | 0.1904483 |          0 |            1 | Pearson         | descriptive only |
| P-J-freeA-S3    | Queen      | 456 | 0.2378046 |          3 |            4 | Pearson         | descriptive only |
| P-J-freeA-S3    | Queen-like | 456 | 0.2319758 |          0 |            1 | Pearson         | descriptive only |
| P-J-freeA-S3    | KNN4       | 456 | 0.2137136 |          0 |            1 | Pearson         | descriptive only |
| P-J-freeA-S3    | KNN8       | 456 | 0.1898675 |          0 |            1 | Pearson         | descriptive only |
| P-N-areaTime-S3 | Queen      | 456 | 0.2888187 |          3 |            4 | Pearson         | descriptive only |
| P-N-areaTime-S3 | Queen-like | 456 | 0.2762175 |          0 |            1 | Pearson         | descriptive only |
| P-N-areaTime-S3 | KNN4       | 456 | 0.264486  |          0 |            1 | Pearson         | descriptive only |
| P-N-areaTime-S3 | KNN8       | 456 | 0.2143079 |          0 |            1 | Pearson         | descriptive only |

## 表14 — Fixed11 Primary Comparisons — all formal p NA

| contrast_id   | hypothesis   | model_id                          | X                    |   df |   effect_AME | complete_composition_AME_pp                                                                             |         CMR | point_qualified   | numerical_covariance_valid   |   raw_p |   Holm_adjusted_p |   family_size |
|:--------------|:-------------|:----------------------------------|:---------------------|-----:|-------------:|:--------------------------------------------------------------------------------------------------------|------------:|:------------------|:-----------------------------|--------:|------------------:|--------------:|
| PC01          | H6-1         | F-rear_end_ratio-S3-E             | osm_major_road_ratio |    1 |    0.7414621 | NA                                                                                                     | NA         | True              | True                         |     NA |               NA |            11 |
| PC02          | H6-1         | F-intersection_ratio-S3-E         | osm_major_road_ratio |    1 |   -1.576948  | NA                                                                                                     | NA         | True              | True                         |     NA |               NA |            11 |
| PC03          | H6-2         | F-intersection_ratio-S3-E         | osm_road_density     |    1 |    2.537301  | NA                                                                                                     | NA         | True              | True                         |     NA |               NA |            11 |
| PC04          | H6-3         | F-pedestrian_collision_ratio-S3-E | population_density   |    1 |    0.9660426 | NA                                                                                                     | NA         | True              | True                         |     NA |               NA |            11 |
| PC05          | H6-4         | M-T5-S3-E                         | elderly_ratio        |    4 |  NA         | [-3.157625893978095, 4.668708981648101, -1.127260902148311, -0.695782214521647, 0.31196002899995395]    | NA         | True              | True                         |     NA |               NA |            11 |
| PC06          | H6-4         | M-T5-S3-E                         | children_ratio       |    4 |  NA         | [-0.3338591559375313, 0.01144746068639551, 0.5079048548518172, 0.5722598018136147, -0.7577529614142969] | NA         | True              | True                         |     NA |               NA |            11 |
| PC07          | H6-5         | P-N-freeA-S3                      | osm_road_density     |    1 |   26.13505   | NA                                                                                                     |   1.309382  | True              | True                         |     NA |               NA |            11 |
| PC08          | H6-5         | P-N-freeA-S3                      | osm_major_road_ratio |    1 |    4.827346  | NA                                                                                                     |   1.051049  | True              | True                         |     NA |               NA |            11 |
| PC09          | H6-5         | P-J-freeA-S3                      | osm_road_density     |    1 |   34.73234   | NA                                                                                                     |   1.309941  | True              | True                         |     NA |               NA |            11 |
| PC10          | H6-5         | P-J-freeA-S3                      | osm_major_road_ratio |    1 |    7.821099  | NA                                                                                                     |   1.062681  | True              | True                         |     NA |               NA |            11 |
| PC11          | H6-6         | P-N-areaTime-S3                   | population_density   |    1 |   -1.816009  | NA                                                                                                     |   0.9814441 | True              | True                         |     NA |               NA |            11 |

## 表15 — Candidate Evidence — no Finding approval

| candidate   | updated_evidence                                              | counterevidence                                               | recommendation           | Finding_approved   |
|:------------|:--------------------------------------------------------------|:--------------------------------------------------------------|:-------------------------|:-------------------|
| E62-A       | 原四項比例條件關聯及拓樸完整保持                              | 拓樸加入後major/RD改變不是中介證明；無正式推論                | 保留有界描述候選         | False              |
| E62-B       | 人口密度×人車代理+0.9660pp；N總量CMR0.811034；集中CMR0.981444 | 原探索事故密度r=+0.400875，條件集中方向略負；共同面積、非因果 | 修訂為尺度及條件目標有別 | False              |
| E62-C       | 完整T5及兩年齡AME保持                                         | 高齡深夜LODO含正負，晚峰一次反向；時間不等於通勤              | 保留完整組成與反證       | False              |
| E62-D       | RD×N CMR1.309382；major×J CMR1.062681，原敏感度均數值合格     | LODO部分方向變動；條件點估計不等於顯著性或交通風險            | 可提有界負擔條件描述候選 | False              |

## 表16 — Final Status

| item                                   | actual_result   |
|:---------------------------------------|:----------------|
| Unit63_student_approval                | True            |
| Unit64_final_student_approval          | Pending         |
| Unit65_final_student_approval          | Pending         |
| Unit65A_final_student_approval         | Pending         |
| historical_qualified_protected         | 126             |
| new_synthetic_attempts                 | 4               |
| new_real_attempts                      | 48              |
| historical_real_attempts               | 174             |
| total_real_attempts                    | 222             |
| qualified_unique_models                | 174             |
| remaining_unqualified                  | 0               |
| primary_PPML_recovered                 | 3               |
| priority_models_recovered              | 4               |
| new_covariance_evaluations             | 27              |
| new_covariance_numerically_valid       | 24              |
| new_Moran_evaluations                  | 12              |
| formal_inference_qualified_comparisons | 0               |
| new_substantive_specifications         | 0               |
| new_sources                            | 0               |
| NB2                                    | Deferred        |
| Findings_approved                      | 0               |
| official_progress                      | 0.79            |
| Chapter7_authorized                    | False           |
| Git_writes                             | 0               |



## 最終實際驗證與50項資格

| path                                                                | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   fit_calls |   new_covariance_evaluations |   new_Moran_evaluations | original_packages_environment_ACL_security_changes   | Full_Mode_B_verified   |
|:--------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------:|-----------------------------:|------------------------:|:-----------------------------------------------------|:-----------------------|
| finding/taipei_ppml_numerical_remediation_final_qualification.ipynb | True           | DSSI Urban Crash |           47 |    16 |        0 |  7.570425 | b1065bc6f0c758c131f1139446aa3a6fc349e758f496aff2ecf4075f29b4a303 | Mode A saved-output review |           0 |                            0 |                       0 | False                                                | False                  |

獨立原來源／數值／保護核對7544項通過；25個純政策拒絕案例及7個無擬合資料拒絕案例通過。4,134起始檔保護，原B27 manifest1,587筆歷史expected逐項一致。PROJECT只更新首組兩現行列並追加，還原後前綴bytes一致。

|   number | criterion                                    | status         | evidence                                                                                               | qualification                                                  |
|---------:|:---------------------------------------------|:---------------|:-------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------|
|        1 | B27 Checkpoint 正確恢復                      | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        2 | 原資料完整保護                               | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        3 | 原126個合格模型保持                          | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        4 | 原48個失敗模型保持                           | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        5 | 原16次人工擬合紀錄保持                       | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        6 | Unit 6.3 正式驗收登錄                        | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        7 | 正式研究進度79%                              | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        8 | 原失敗 Model ID 完整核對                     | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|        9 | 原 optimizer 訊息                            | Qualified pass | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       10 | 原 objective 獨立重算                        | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       11 | 原 Score 獨立重算                            | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       12 | 原 Hessian 獨立重算                          | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       13 | 參數尺度診斷                                 | Qualified pass | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       14 | 有限解及 separation 診斷                     | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       15 | 原方法 Helper 保持                           | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       16 | 新方法版本化                                 | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       17 | 原 PPML 估計目標保持                         | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       18 | 原 Score 門檻保持                            | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       19 | 無擬合封存測試                               | Pass           | unit65a_serialization_preflight.json / unit65a_synthetic_method_validation.json / immutable method SHA | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       20 | 新人工測試不超過4次                          | Pass           | unit65a_serialization_preflight.json / unit65a_synthetic_method_validation.json / immutable method SHA | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       21 | 人工方法資格                                 | Qualified pass | unit65a_serialization_preflight.json / unit65a_synthetic_method_validation.json / immutable method SHA | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       22 | 原參數尺度映射                               | Pass           | unit65a_serialization_preflight.json / unit65a_synthetic_method_validation.json / immutable method SHA | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       23 | Stable objective evaluation                  | Pass           | unit65a_serialization_preflight.json / unit65a_synthetic_method_validation.json / immutable method SHA | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       24 | 優先事故總量修復                             | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       25 | 優先受傷負擔修復                             | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       26 | 優先事故集中修復                             | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       27 | 有效事故 Offset 修復                         | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       28 | 優先修復方法閘門                             | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       29 | 其餘修復範圍合法                             | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       30 | 真實修復不超過48次                           | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       31 | 每個失敗模型最多一次修復                     | Pass           | unit65a_remediation_fit_ledger.csv / models / priority gate                                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       32 | 原樣本及設計保持                             | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       33 | 原權重及 Offset 保持                         | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       34 | 合格負擔效果量                               | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       35 | 自由面積及共同分母                           | Qualified pass | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       36 | LODO 修訂證據                                | Pass           | all_sensitivity_comparisons_v2.csv / table09–11                                                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       37 | 年度修訂證據                                 | Pass           | all_sensitivity_comparisons_v2.csv / table09–11                                                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       38 | GEO 修訂證據                                 | Pass           | all_sensitivity_comparisons_v2.csv / table09–11                                                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       39 | R20 修訂證據                                 | Pass           | all_sensitivity_comparisons_v2.csv / table09–11                                                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       40 | 原受阻 covariance recovery                   | Pass           | covariance_operation_ledger.json / recovered Moran / independent arithmetic                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       41 | 原受阻 Moran recovery                        | Pass           | covariance_operation_ledger.json / recovered Moran / independent arithmetic                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       42 | Covariance 資格                              | Qualified pass | covariance_operation_ledger.json / recovered Moran / independent arithmetic                            | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       43 | 原11項主要比較保持                           | Pass           | primary_hypothesis_results_v2.csv / substantive_inference_qualification_v2.json                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       44 | Holm 固定11項                                | Pass           | primary_hypothesis_results_v2.csv / substantive_inference_qualification_v2.json                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       45 | 實質推論資格                                 | Blocked        | primary_hypothesis_results_v2.csv / substantive_inference_qualification_v2.json                        | 原空間過程／有限城市推論依據未解除；正式11項Wald/SE/CI/p均NA。 |
|       46 | 不可靠推論保留 NA                            | Pass           | primary_hypothesis_results_v2.csv / substantive_inference_qualification_v2.json                        | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       47 | 獨立數值驗證                                 | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       48 | Notebook 乾淨 kernel 執行                    | Pass           | notebook_execution.json; clean kernel,47 code cells,16PNG,0error,fit0                                  | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       49 | Final report／Manifest／Checkpoint           | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |
|       50 | 未核准 Finding、未進入 Chapter 7、Git 零寫入 | Pass           | unit65a_independent_verification.json / saved arrays and exact original pins                           | 技術／數值交付，不等於人工驗收、可靠coverage或因果。           |

50項為技術與據實資格矩陣；實質推論Blocked，沒有自動人工驗收或新Finding。
