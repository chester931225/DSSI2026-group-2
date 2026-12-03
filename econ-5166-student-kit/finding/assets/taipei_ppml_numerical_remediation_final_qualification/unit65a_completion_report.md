# Unit 6.5A — PPML Numerical Remediation & Chapter 6 Final Qualification

2026-12-03；繁體中文；Mode A saved-output review。**數值點估計恢復；整體Yellow，正式推論受阻；交付後STOP。**

48個原未合格PPML已全部在原有限BFGS端點接續一次Damped Newton更新後通過原數值契約。4次人工擬合完成；48次真實修復，累計222次真實擬合，174個唯一Model ID均有合格有效結果。原126個合格模型及B27失敗紀錄完整保持。

原失敗為原Score未過關且BFGS回報precision loss。已採展示增量尺度，不能歸因為「完全未標準化」。正計數列滿參數秩、有限offset與正權重提供有限解的充分條件；原曲率合法。穩定局部objective差可辨識大型objective相減難以顯示的改善，支持F2精度限制，但未保存原line search，不能斷言唯一停止機制。全部48次更新均完整接受步長1，沒有重啟或改門檻。

原已驗收的組成結果保持：道路密度+5 km/km²對路口比例+2.53730pp；major+10pp對路口−1.57695pp、追撞+0.741462pp；人口密度+1萬人/km²對人車代理+0.966043pp。拓樸J/L+1節點/km對路口+1.65148pp，與原RD同時納入後RD+1.61516pp；不能解釋為機制或中介。

修復後事故總量模型：道路密度+5 km/km²的CMR=1.309382，條件平均約+30.9382%，局部AME+26.1350件／里／兩年；major+10pp約+5.1049%。受傷觀測人次模型：RD約+30.9941%，major約+6.2681%，後者局部AME+7.8211觀測人次／里／兩年。這些是模型條件平均，非駕駛事故風險或獨立受傷人數。

人口密度+1萬人/km²：事故總量CMR=0.811034，約−18.8966%；面積時間offset集中模型CMR=0.981444，約−1.8556%，等里模型率局部AME約−3.9471件／年／固定km²。原未調整事故密度相關r=+0.400875，條件集中點估計略負；不能將調整前後差異視為已辨識混淆或因果。自由面積γ約0.344995（N）、0.341253（受傷），與固定offset係數1的目標有別；γ=1未正式檢定。

有效事故offset模型的major+10pp CMR約1.011248，模型率AME約+0.014830觀測受傷人次／有效事故；不與總量AME混用。Nvalid44,211與事故總數44,212分開，工作權重仍為1。

原84LODO、14年度、18GEO、3R20及8低N模型現在全部數值合格。道路密度×事故總量LODO AME為+23.5550至+27.4113件，12/12同向；major×受傷為+6.4920至+10.0348觀測人次，12/12同向。人口密度×集中模型的count AME為−4.7103至+0.1359件，11/12保持負向，不能宣稱方向完全穩健。兩年度B2/B3仍為固定快照，2025比例455里與計數456里不同。高齡完整T5深夜及晚峰的刪區反向證據保持；LODO範圍不是CI。全部修復端點與原診斷AME最大差約0.000002292，不能據此回溯把原失敗改判成功。

原受阻27個covariance已實算，24數值合法、3個12區cluster秩不足；加上原36，累計63次實算、56數值合法、7cluster秩不足。原受阻12個Pearson殘差Moran均完成，加上原32共44個描述位置；無置換p。單一固定城市、有限鄰域、未知依賴範圍與未支持的空間漸近仍未解決，11比較的正式Wald、SE、CI、raw p與Holm p均為NA。placeholder1不是實測p。

建議在接受上述推論限制下，有條件審查Unit6.4／6.5並結束本次數值方法搜尋。可另行決定Chapter7的證據整合；本次沒有授權或執行Chapter7。正式進度保持79%，83%／88%須對應單元由學生驗收，不新增Finding08。

## Table 1 — Historical and Remediation Budget

| scope             |   historical |   new |   total |   ceiling |
|:------------------|-------------:|------:|--------:|----------:|
| Original core     |          171 |     0 |     171 |       171 |
| Topology          |            3 |     0 |       3 |         4 |
| Remediation       |            0 |    48 |      48 |        48 |
| All real attempts |          174 |    48 |     222 |       223 |
| Synthetic         |           16 |     4 |      20 |        20 |

## Table 2 — Original Failure Classification

| class       |   models_or_audited | evidence                                                                                         |   eligible |
|:------------|--------------------:|:-------------------------------------------------------------------------------------------------|-----------:|
| F1          |                  48 | Confirmed precision-loss stop; original score failed                                             |         48 |
| F2          |                  48 | Objective ULP vs local decrement supports cancellation; original line-search history unavailable |         48 |
| F3          |                  48 | Already scaled; condition audited; not established sole cause                                    |         48 |
| F4/F5/F6/F7 |                   0 | No indication in audited data/curvature; positive-y rank certifies finite solution               |          0 |

## Table 3 — Synthetic Method Validation

| model_id   | passed   |   initial_score |   final_score |   iterations |
|:-----------|:---------|----------------:|--------------:|-------------:|
| R01        | True     |        1.819513 |  5.966174e-10 |            3 |
| R02        | True     |        3.923272 |  1.456301e-09 |            3 |
| R03        | True     |        2.26504  |  1.542836e-08 |            3 |
| R04        | True     |        3.781062 |  4.449099e-10 |            3 |

## Table 4 — Priority Four-model Remediation

| model_id        |   original_score |   final_score |   score_reduction_factor |   iterations | qualified   |
|:----------------|-----------------:|--------------:|-------------------------:|-------------:|:------------|
| P-N-freeA-S3    |     7.078674e-07 |  1.2796e-13   |       5531942            |            1 | True        |
| P-J-freeA-S3    |     3.147518e-07 |  1.426539e-13 |       2206401            |            1 | True        |
| P-N-areaTime-S3 |     2.101026e-07 |  9.522597e-15 |             2.206358e+07 |            1 | True        |
| P-J-validN-S3   |     2.405873e-07 |  2.668285e-14 |       9016551            |            1 | True        |

## Table 5 — All48 Remediation Results

| model_id                       |   original_score |   final_score |   iterations | qualified   |
|:-------------------------------|-----------------:|--------------:|-------------:|:------------|
| P-N-freeA-S3                   |     7.078674e-07 |  1.2796e-13   |            1 | True        |
| P-J-freeA-S3                   |     3.147518e-07 |  1.426539e-13 |            1 | True        |
| P-N-areaTime-S3                |     2.101026e-07 |  9.522597e-15 |            1 | True        |
| P-J-validN-S3                  |     2.405873e-07 |  2.668285e-14 |            1 | True        |
| P-noarea-injuries_observed_sum |     2.241786e-07 |  8.858411e-15 |            1 | True        |
| R3-observed_accident_count     |     3.472195e-07 |  3.069669e-14 |            1 | True        |
| R3-injuries_observed_sum       |     1.840451e-07 |  1.61555e-13  |            1 | True        |
| P-N-freeA-S3-Y2025             |     6.943538e-07 |  4.626319e-14 |            1 | True        |
| P-N-freeA-S3-LODO01            |     3.896652e-07 |  1.176175e-13 |            1 | True        |
| P-N-freeA-S3-LODO02            |     1.017067e-07 |  3.328422e-14 |            1 | True        |
| P-N-freeA-S3-LODO03            |     1.039854e-07 |  7.144547e-15 |            1 | True        |
| P-N-freeA-S3-LODO05            |     1.492601e-07 |  6.986725e-14 |            1 | True        |
| P-N-freeA-S3-LODO06            |     1.223292e-07 |  5.470025e-14 |            1 | True        |
| P-N-freeA-S3-LODO07            |     1.486127e-07 |  4.566083e-14 |            1 | True        |
| P-N-freeA-S3-LODO08            |     1.863431e-07 |  3.821103e-14 |            1 | True        |
| P-J-freeA-S3-Y2025             |     4.447694e-07 |  5.987413e-14 |            1 | True        |
| P-J-freeA-S3-LODO03            |     3.091805e-07 |  6.803932e-14 |            1 | True        |
| P-J-freeA-S3-LODO04            |     5.228423e-07 |  2.658528e-14 |            1 | True        |
| P-J-freeA-S3-LODO05            |     5.790918e-07 |  2.843174e-13 |            1 | True        |
| P-J-freeA-S3-LODO06            |     1.147959e-07 |  7.883562e-14 |            1 | True        |
| P-J-freeA-S3-LODO08            |     4.571738e-07 |  1.376354e-14 |            1 | True        |
| P-J-freeA-S3-LODO09            |     1.566235e-07 |  2.07296e-14  |            1 | True        |
| P-J-freeA-S3-LODO10            |     2.273144e-07 |  1.24558e-14  |            1 | True        |
| P-J-freeA-S3-LODO11            |     1.145218e-06 |  1.036537e-14 |            1 | True        |
| P-J-freeA-S3-LODO12            |     2.219049e-07 |  1.00746e-13  |            1 | True        |
| P-N-areaTime-S3-Y2024          |     2.212123e-07 |  4.444009e-14 |            1 | True        |
| P-N-areaTime-S3-Y2025          |     2.075603e-07 |  1.196704e-14 |            1 | True        |
| P-N-areaTime-S3-LODO01         |     6.198706e-07 |  8.667614e-14 |            1 | True        |
| P-N-areaTime-S3-LODO02         |     1.971709e-07 |  5.20494e-14  |            1 | True        |
| P-N-areaTime-S3-LODO03         |     2.034404e-07 |  3.808368e-14 |            1 | True        |
| P-N-areaTime-S3-LODO05         |     6.556742e-07 |  1.627509e-14 |            1 | True        |
| P-N-areaTime-S3-LODO06         |     2.911644e-07 |  3.132323e-14 |            1 | True        |
| P-N-areaTime-S3-LODO07         |     4.934133e-07 |  5.887354e-14 |            1 | True        |
| P-N-areaTime-S3-LODO08         |     1.224011e-06 |  4.411214e-14 |            1 | True        |
| P-N-areaTime-S3-LODO09         |     2.665331e-06 |  7.046351e-15 |            1 | True        |
| P-N-areaTime-S3-LODO10         |     1.057647e-06 |  2.290095e-14 |            1 | True        |
| P-N-freeA-S3-GEOS1             |     5.47837e-07  |  1.21696e-14  |            1 | True        |
| P-N-freeA-S3-GEOS2             |     3.18337e-07  |  1.053972e-13 |            1 | True        |
| P-N-freeA-S3-GEOS3             |     2.401844e-07 |  1.735376e-13 |            1 | True        |
| P-J-freeA-S3-GEOS1             |     2.344989e-07 |  2.623399e-13 |            1 | True        |
| P-J-freeA-S3-GEOS2             |     5.426909e-07 |  5.636037e-14 |            1 | True        |
| P-J-freeA-S3-GEOS3             |     2.763454e-07 |  6.943374e-14 |            1 | True        |
| P-N-areaTime-S3-GEOS1          |     3.781482e-07 |  4.200928e-14 |            1 | True        |
| P-N-areaTime-S3-GEOS2          |     1.8776e-06   |  1.045869e-13 |            1 | True        |
| P-N-areaTime-S3-GEOS3          |     1.309141e-07 |  9.097012e-15 |            1 | True        |
| P-N-freeA-S3-R20               |     1.16221e-07  |  2.700374e-14 |            1 | True        |
| P-J-freeA-S3-R20               |     7.149292e-07 |  1.195301e-13 |            1 | True        |
| P-N-areaTime-S3-R20            |     1.478578e-07 |  9.247963e-15 |            1 | True        |

## Table 6 — Unique Model Qualification Reconciliation

|   unit |   original_unique |   original_qualified |   final_qualified |   recovered |   remaining_unqualified |
|-------:|------------------:|---------------------:|------------------:|------------:|------------------------:|
|    6.3 |                35 |                   35 |                35 |           0 |                       0 |
|    6.4 |                12 |                    5 |                12 |           7 |                       0 |
|    6.5 |               127 |                   86 |               127 |          41 |                       0 |

## Table 7 — Qualified PPML Effects and Explicit Rate Units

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

## Table 8 — Area and Offset Contracts

| model_id        |   N |   outcome_mean |   free_area_gamma | offset                             | qualified   | gamma_equals1_test                                        |
|:----------------|----:|---------------:|------------------:|:-----------------------------------|:------------|:----------------------------------------------------------|
| P-N-freeA-S3    | 456 |       96.95614 |         0.3449948 | none                               | True        | NA; no new hypothesis family and no substantive inference |
| P-J-freeA-S3    | 456 |      128.6469  |         0.3412528 | none                               | True        | NA; no new hypothesis family and no substantive inference |
| P-N-areaTime-S3 | 456 |       96.95614 |       NA         | log(period_years * fixed area)     | True        | NA; no new hypothesis family and no substantive inference |
| P-J-validN-S3   | 456 |      128.6469  |       NA         | log(injuries_valid_accident_count) | True        | NA; no new hypothesis family and no substantive inference |
| P-N-freeA-S2    | 456 |       96.95614 |         0.2697583 | none                               | True        | NA; no new hypothesis family and no substantive inference |
| P-J-freeA-S2    | 456 |      128.6469  |         0.26638   | none                               | True        | NA; no new hypothesis family and no substantive inference |

## Table 9 — Revised LODO — finite ranges, not CI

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

## Table 10 — Revised Annual — count AME period differs; CMR comparable scale

| model_id                                | parent                            | variable             |   N |    parent_AME |          AME |         CMR | qualified   | recovered   |
|:----------------------------------------|:----------------------------------|:---------------------|----:|--------------:|-------------:|------------:|:------------|:------------|
| F-intersection_ratio-S3-E-Y2024         | F-intersection_ratio-S3-E         | population_density   | 456 |   1.113407    |   1.384202   | NA         | True        | False       |
| F-intersection_ratio-S3-E-Y2024         | F-intersection_ratio-S3-E         | osm_road_density     | 456 |   2.537301    |   2.147803   | NA         | True        | False       |
| F-intersection_ratio-S3-E-Y2024         | F-intersection_ratio-S3-E         | osm_major_road_ratio | 456 |  -1.576948    |  -1.53358    | NA         | True        | False       |
| F-intersection_ratio-S3-E-Y2025         | F-intersection_ratio-S3-E         | population_density   | 455 |   1.113407    |   0.9012902  | NA         | True        | False       |
| F-intersection_ratio-S3-E-Y2025         | F-intersection_ratio-S3-E         | osm_road_density     | 455 |   2.537301    |   2.781487   | NA         | True        | False       |
| F-intersection_ratio-S3-E-Y2025         | F-intersection_ratio-S3-E         | osm_major_road_ratio | 455 |  -1.576948    |  -1.550641   | NA         | True        | False       |
| F-rear_end_ratio-S3-E-Y2024             | F-rear_end_ratio-S3-E             | population_density   | 456 |  -1.297052    |  -1.111945   | NA         | True        | False       |
| F-rear_end_ratio-S3-E-Y2024             | F-rear_end_ratio-S3-E             | osm_road_density     | 456 |   0.6652616   |   0.7153139  | NA         | True        | False       |
| F-rear_end_ratio-S3-E-Y2024             | F-rear_end_ratio-S3-E             | osm_major_road_ratio | 456 |   0.7414621   |   0.6599138  | NA         | True        | False       |
| F-rear_end_ratio-S3-E-Y2025             | F-rear_end_ratio-S3-E             | population_density   | 455 |  -1.297052    |  -1.337735   | NA         | True        | False       |
| F-rear_end_ratio-S3-E-Y2025             | F-rear_end_ratio-S3-E             | osm_road_density     | 455 |   0.6652616   |   0.5822021  | NA         | True        | False       |
| F-rear_end_ratio-S3-E-Y2025             | F-rear_end_ratio-S3-E             | osm_major_road_ratio | 455 |   0.7414621   |   0.925009   | NA         | True        | False       |
| F-pedestrian_collision_ratio-S3-E-Y2024 | F-pedestrian_collision_ratio-S3-E | population_density   | 456 |   0.9660426   |   1.105157   | NA         | True        | False       |
| F-pedestrian_collision_ratio-S3-E-Y2024 | F-pedestrian_collision_ratio-S3-E | osm_road_density     | 456 |  -0.3958396   |  -0.407392   | NA         | True        | False       |
| F-pedestrian_collision_ratio-S3-E-Y2024 | F-pedestrian_collision_ratio-S3-E | osm_major_road_ratio | 456 |  -0.620017    |  -0.2384911  | NA         | True        | False       |
| F-pedestrian_collision_ratio-S3-E-Y2025 | F-pedestrian_collision_ratio-S3-E | population_density   | 455 |   0.9660426   |   0.892223   | NA         | True        | False       |
| F-pedestrian_collision_ratio-S3-E-Y2025 | F-pedestrian_collision_ratio-S3-E | osm_road_density     | 455 |  -0.3958396   |  -0.5699853  | NA         | True        | False       |
| F-pedestrian_collision_ratio-S3-E-Y2025 | F-pedestrian_collision_ratio-S3-E | osm_major_road_ratio | 455 |  -0.620017    |  -1.052834   | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | population_density   | 456 |  -0.3590201   |  -0.4378564  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | population_density   | 456 |   0.6855231   |   0.4467571  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | population_density   | 456 |  -0.5293467   |  -0.106184   | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | population_density   | 456 |  -0.04642587  |   0.1393865  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | population_density   | 456 |   0.2492696   |  -0.04210313 | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_road_density     | 456 |   0.001181411 |   0.3356716  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_road_density     | 456 |  -0.7508703   |  -1.193477   | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_road_density     | 456 |   0.6606116   |   0.5273789  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_road_density     | 456 |   0.3012244   |   0.1945676  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_road_density     | 456 |  -0.2121471   |   0.1358593  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_major_road_ratio | 456 |   0.08848096  |  -0.08351262 | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_major_road_ratio | 456 |  -0.7506566   |  -0.946942   | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_major_road_ratio | 456 |   0.2091256   |   0.6507005  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_major_road_ratio | 456 |  -0.1777463   |  -0.1933504  | NA         | True        | False       |
| M-T5-S3-E-Y2024                         | M-T5-S3-E                         | osm_major_road_ratio | 456 |   0.6307964   |   0.5731045  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | population_density   | 455 |  -0.3590201   |  -0.4196123  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | population_density   | 455 |   0.6855231   |   0.8875729  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | population_density   | 455 |  -0.5293467   |  -0.9424935  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | population_density   | 455 |  -0.04642587  |  -0.1330505  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | population_density   | 455 |   0.2492696   |   0.6075834  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_road_density     | 455 |   0.001181411 |  -0.06635868 | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_road_density     | 455 |  -0.7508703   |  -0.1978343  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_road_density     | 455 |   0.6606116   |   0.6845283  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_road_density     | 455 |   0.3012244   |   0.2944755  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_road_density     | 455 |  -0.2121471   |  -0.7148107  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_major_road_ratio | 455 |   0.08848096  |   0.1419705  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_major_road_ratio | 455 |  -0.7506566   |  -0.6122902  | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_major_road_ratio | 455 |   0.2091256   |  -0.05299073 | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_major_road_ratio | 455 |  -0.1777463   |  -0.09708384 | NA         | True        | False       |
| M-T5-S3-E-Y2025                         | M-T5-S3-E                         | osm_major_road_ratio | 455 |   0.6307964   |   0.6203943  | NA         | True        | False       |
| P-N-freeA-S3-Y2024                      | P-N-freeA-S3                      | population_density   | 456 | -20.30706     |  -9.90888    |   0.8137243 | True        | False       |
| P-N-freeA-S3-Y2024                      | P-N-freeA-S3                      | osm_road_density     | 456 |  26.13505     |  13.04447    |   1.311751  | True        | False       |
| P-N-freeA-S3-Y2024                      | P-N-freeA-S3                      | osm_major_road_ratio | 456 |   4.827346    |   2.587595   |   1.055305  | True        | False       |
| P-N-freeA-S3-Y2025                      | P-N-freeA-S3                      | population_density   | 456 | -20.30706     | -10.39692    |   0.8084172 | True        | True        |
| P-N-freeA-S3-Y2025                      | P-N-freeA-S3                      | osm_road_density     | 456 |  26.13505     |  13.09858    |   1.307271  | True        | True        |
| P-N-freeA-S3-Y2025                      | P-N-freeA-S3                      | osm_major_road_ratio | 456 |   4.827346    |   2.235284   |   1.046786  | True        | True        |
| P-J-freeA-S3-Y2024                      | P-J-freeA-S3                      | population_density   | 456 | -26.74744     | -12.97271    |   0.8163484 | True        | False       |
| P-J-freeA-S3-Y2024                      | P-J-freeA-S3                      | osm_road_density     | 456 |  34.73234     |  17.33703    |   1.31151   | True        | False       |
| P-J-freeA-S3-Y2024                      | P-J-freeA-S3                      | osm_major_road_ratio | 456 |   7.821099    |   4.199628   |   1.067895  | True        | False       |
| P-J-freeA-S3-Y2025                      | P-J-freeA-S3                      | population_density   | 456 | -26.74744     | -13.78078    |   0.8081999 | True        | True        |
| P-J-freeA-S3-Y2025                      | P-J-freeA-S3                      | osm_road_density     | 456 |  34.73234     |  17.40754    |   1.30864   | True        | True        |
| P-J-freeA-S3-Y2025                      | P-J-freeA-S3                      | osm_major_road_ratio | 456 |   7.821099    |   3.618478   |   1.057507  | True        | True        |
| P-N-areaTime-S3-Y2024                   | P-N-areaTime-S3                   | population_density   | 456 |  -1.816009    |  -0.8893537  |   0.9816689 | True        | True        |
| P-N-areaTime-S3-Y2024                   | P-N-areaTime-S3                   | osm_road_density     | 456 |  43.07822     |  21.32086    |   1.558208  | True        | True        |
| P-N-areaTime-S3-Y2024                   | P-N-areaTime-S3                   | osm_major_road_ratio | 456 |  -2.462334    |  -0.9389306  |   0.980657  | True        | True        |
| P-N-areaTime-S3-Y2025                   | P-N-areaTime-S3                   | population_density   | 456 |  -1.816009    |  -0.9356814  |   0.9810419 | True        | True        |
| P-N-areaTime-S3-Y2025                   | P-N-areaTime-S3                   | osm_road_density     | 456 |  43.07822     |  21.76639    |   1.560878  | True        | True        |
| P-N-areaTime-S3-Y2025                   | P-N-areaTime-S3                   | osm_major_road_ratio | 456 |  -2.462334    |  -1.535175   |   0.9690848 | True        | True        |

## Table 11 — Original GEO and R20

| model_id                                | type   | variable             |   N |   parent_AME |   parent_CMR |         AME |         CMR | qualified   |
|:----------------------------------------|:-------|:---------------------|----:|-------------:|-------------:|------------:|------------:|:------------|
| F-intersection_ratio-S3-E-GEOS1         | GEO    | population_density   | 456 |    1.113407  |  NA         |   1.077897  | NA         | True        |
| F-intersection_ratio-S3-E-GEOS1         | GEO    | osm_road_density     | 456 |    2.537301  |  NA         |   2.527539  | NA         | True        |
| F-intersection_ratio-S3-E-GEOS1         | GEO    | osm_major_road_ratio | 456 |   -1.576948  |  NA         |  -1.685299  | NA         | True        |
| F-intersection_ratio-S3-E-GEOS2         | GEO    | population_density   | 456 |    1.113407  |  NA         |   0.8604634 | NA         | True        |
| F-intersection_ratio-S3-E-GEOS2         | GEO    | osm_road_density     | 456 |    2.537301  |  NA         |   2.766335  | NA         | True        |
| F-intersection_ratio-S3-E-GEOS2         | GEO    | osm_major_road_ratio | 456 |   -1.576948  |  NA         |  -1.702941  | NA         | True        |
| F-intersection_ratio-S3-E-GEOS3         | GEO    | population_density   | 456 |    1.113407  |  NA         |   0.8171204 | NA         | True        |
| F-intersection_ratio-S3-E-GEOS3         | GEO    | osm_road_density     | 456 |    2.537301  |  NA         |   2.824137  | NA         | True        |
| F-intersection_ratio-S3-E-GEOS3         | GEO    | osm_major_road_ratio | 456 |   -1.576948  |  NA         |  -1.866743  | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS1             | GEO    | population_density   | 456 |   -1.297052  |  NA         |  -1.329535  | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS1             | GEO    | osm_road_density     | 456 |    0.6652616 |  NA         |   0.6713665 | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS1             | GEO    | osm_major_road_ratio | 456 |    0.7414621 |  NA         |   0.7601157 | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS2             | GEO    | population_density   | 456 |   -1.297052  |  NA         |  -1.249608  | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS2             | GEO    | osm_road_density     | 456 |    0.6652616 |  NA         |   0.5812757 | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS2             | GEO    | osm_major_road_ratio | 456 |    0.7414621 |  NA         |   0.769141  | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS3             | GEO    | population_density   | 456 |   -1.297052  |  NA         |  -1.254669  | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS3             | GEO    | osm_road_density     | 456 |    0.6652616 |  NA         |   0.6157518 | NA         | True        |
| F-rear_end_ratio-S3-E-GEOS3             | GEO    | osm_major_road_ratio | 456 |    0.7414621 |  NA         |   0.7664918 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS1 | GEO    | population_density   | 456 |    0.9660426 |  NA         |   0.9729425 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS1 | GEO    | osm_road_density     | 456 |   -0.3958396 |  NA         |  -0.3772519 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS1 | GEO    | osm_major_road_ratio | 456 |   -0.620017  |  NA         |  -0.6978704 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS2 | GEO    | population_density   | 456 |    0.9660426 |  NA         |   1.229031  | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS2 | GEO    | osm_road_density     | 456 |   -0.3958396 |  NA         |  -0.5481562 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS2 | GEO    | osm_major_road_ratio | 456 |   -0.620017  |  NA         |  -0.4657307 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS3 | GEO    | population_density   | 456 |    0.9660426 |  NA         |   1.228415  | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS3 | GEO    | osm_road_density     | 456 |   -0.3958396 |  NA         |  -0.5424196 | NA         | True        |
| F-pedestrian_collision_ratio-S3-E-GEOS3 | GEO    | osm_major_road_ratio | 456 |   -0.620017  |  NA         |  -0.5189196 | NA         | True        |
| P-N-freeA-S3-GEOS1                      | GEO    | population_density   | 456 |  -20.30706   |    0.8110336 | -21.1597    |   0.8073294 | True        |
| P-N-freeA-S3-GEOS1                      | GEO    | osm_road_density     | 456 |   26.13505   |    1.309382  |  27.18651   |   1.316508  | True        |
| P-N-freeA-S3-GEOS1                      | GEO    | osm_major_road_ratio | 456 |    4.827346  |    1.051049  |   5.731089  |   1.059681  | True        |
| P-N-freeA-S3-GEOS2                      | GEO    | population_density   | 456 |  -20.30706   |    0.8110336 | -19.97086   |   0.8139303 | True        |
| P-N-freeA-S3-GEOS2                      | GEO    | osm_road_density     | 456 |   26.13505   |    1.309382  |  25.8007    |   1.30471   | True        |
| P-N-freeA-S3-GEOS2                      | GEO    | osm_major_road_ratio | 456 |    4.827346  |    1.051049  |   4.664458  |   1.049261  | True        |
| P-N-freeA-S3-GEOS3                      | GEO    | population_density   | 456 |  -20.30706   |    0.8110336 | -20.86224   |   0.8097507 | True        |
| P-N-freeA-S3-GEOS3                      | GEO    | osm_road_density     | 456 |   26.13505   |    1.309382  |  26.68694   |   1.309896  | True        |
| P-N-freeA-S3-GEOS3                      | GEO    | osm_major_road_ratio | 456 |    4.827346  |    1.051049  |   5.368295  |   1.055804  | True        |
| P-J-freeA-S3-GEOS1                      | GEO    | population_density   | 456 |  -26.74744   |    0.8122772 | -27.93681   |   0.8084108 | True        |
| P-J-freeA-S3-GEOS1                      | GEO    | osm_road_density     | 456 |   34.73234   |    1.309941  |  36.20653   |   1.317377  | True        |
| P-J-freeA-S3-GEOS1                      | GEO    | osm_major_road_ratio | 456 |    7.821099  |    1.062681  |   9.100024  |   1.071735  | True        |
| P-J-freeA-S3-GEOS2                      | GEO    | population_density   | 456 |  -26.74744   |    0.8122772 | -26.34726   |   0.8149387 | True        |
| P-J-freeA-S3-GEOS2                      | GEO    | osm_road_density     | 456 |   34.73234   |    1.309941  |  34.16544   |   1.30391   | True        |
| P-J-freeA-S3-GEOS2                      | GEO    | osm_major_road_ratio | 456 |    7.821099  |    1.062681  |   7.593639  |   1.060755  | True        |
| P-J-freeA-S3-GEOS3                      | GEO    | population_density   | 456 |  -26.74744   |    0.8122772 | -27.60199   |   0.8104741 | True        |
| P-J-freeA-S3-GEOS3                      | GEO    | osm_road_density     | 456 |   34.73234   |    1.309941  |  35.50453   |   1.310355  | True        |
| P-J-freeA-S3-GEOS3                      | GEO    | osm_major_road_ratio | 456 |    7.821099  |    1.062681  |   8.590232  |   1.067584  | True        |
| P-N-areaTime-S3-GEOS1                   | GEO    | population_density   | 456 |   -1.816009  |    0.9814441 |  -2.284113  |   0.9771618 | True        |
| P-N-areaTime-S3-GEOS1                   | GEO    | osm_road_density     | 456 |   43.07822   |    1.559408  |  44.42192   |   1.567236  | True        |
| P-N-areaTime-S3-GEOS1                   | GEO    | osm_major_road_ratio | 456 |   -2.462334  |    0.9749234 |  -1.658847  |   0.9833613 | True        |
| P-N-areaTime-S3-GEOS2                   | GEO    | population_density   | 456 |   -1.816009  |    0.9814441 |  -1.508885  |   0.9845652 | True        |
| P-N-areaTime-S3-GEOS2                   | GEO    | osm_road_density     | 456 |   43.07822   |    1.559408  |  42.72393   |   1.553395  | True        |
| P-N-areaTime-S3-GEOS2                   | GEO    | osm_major_road_ratio | 456 |   -2.462334  |    0.9749234 |  -2.615152  |   0.9734004 | True        |
| P-N-areaTime-S3-GEOS3                   | GEO    | population_density   | 456 |   -1.816009  |    0.9814441 |  -1.965573  |   0.9803139 | True        |
| P-N-areaTime-S3-GEOS3                   | GEO    | osm_road_density     | 456 |   43.07822   |    1.559408  |  43.9146    |   1.55926   | True        |
| P-N-areaTime-S3-GEOS3                   | GEO    | osm_major_road_ratio | 456 |   -2.462334  |    0.9749234 |  -2.026384  |   0.9797111 | True        |
| P-N-freeA-S3-R20                        | R20    | population_density   | 456 |  -20.30706   |    0.8110336 | -20.30153   |   0.8110414 | True        |
| P-N-freeA-S3-R20                        | R20    | osm_road_density     | 456 |   26.13505   |    1.309382  |  26.117     |   1.309218  | True        |
| P-N-freeA-S3-R20                        | R20    | osm_major_road_ratio | 456 |    4.827346  |    1.051049  |   4.826778  |   1.051055  | True        |
| P-J-freeA-S3-R20                        | R20    | population_density   | 456 |  -26.74744   |    0.8122772 | -26.74347   |   0.8122562 | True        |
| P-J-freeA-S3-R20                        | R20    | osm_road_density     | 456 |   34.73234   |    1.309941  |  34.70191   |   1.309727  | True        |
| P-J-freeA-S3-R20                        | R20    | osm_major_road_ratio | 456 |    7.821099  |    1.062681  |   7.818365  |   1.062676  | True        |
| P-N-areaTime-S3-R20                     | R20    | population_density   | 456 |   -1.816009  |    0.9814441 |  -1.810218  |   0.9814986 | True        |
| P-N-areaTime-S3-R20                     | R20    | osm_road_density     | 456 |   43.07822   |    1.559408  |  43.05778   |   1.559236  | True        |
| P-N-areaTime-S3-R20                     | R20    | osm_major_road_ratio | 456 |   -2.462334  |    0.9749234 |  -2.462159  |   0.9749196 | True        |

## Table 12 — Covariance Recovery

| parent          |   original_blocked |   evaluated |   numerical_qualified |   inference_qualified |
|:----------------|-------------------:|------------:|----------------------:|----------------------:|
| P-N-freeA-S3    |                  9 |           9 |                     8 |                     0 |
| P-J-freeA-S3    |                  9 |           9 |                     8 |                     0 |
| P-N-areaTime-S3 |                  9 |           9 |                     8 |                     0 |

## Table 13 — Moran Recovery — no permutation p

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

## Table 14 — Fixed11 Primary Comparisons — all formal p NA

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

## Table 15 — Candidate Evidence — no Finding approval

| candidate   | updated_evidence                                              | counterevidence                                               | recommendation           | Finding_approved   |
|:------------|:--------------------------------------------------------------|:--------------------------------------------------------------|:-------------------------|:-------------------|
| E62-A       | 原四項比例條件關聯及拓樸完整保持                              | 拓樸加入後major/RD改變不是中介證明；無正式推論                | 保留有界描述候選         | False              |
| E62-B       | 人口密度×人車代理+0.9660pp；N總量CMR0.811034；集中CMR0.981444 | 原探索事故密度r=+0.400875，條件集中方向略負；共同面積、非因果 | 修訂為尺度及條件目標有別 | False              |
| E62-C       | 完整T5及兩年齡AME保持                                         | 高齡深夜LODO含正負，晚峰一次反向；時間不等於通勤              | 保留完整組成與反證       | False              |
| E62-D       | RD×N CMR1.309382；major×J CMR1.062681，原敏感度均數值合格     | LODO部分方向變動；條件點估計不等於顯著性或交通風險            | 可提有界負擔條件描述候選 | False              |

## Table 16 — Final Status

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

## 方法、資格與來源限制

最終資格回到原展示增量設計的infinity Score／總單位權重≤1e-7，原Hessian條件數<1e12、最小特徵值／W>1e-10、參數絕對值≤25及樣本／有限預測規則不改。Newton以H/W及s/W作Cholesky求解，沒有反矩陣、pinv、penalty、clipping或重選最佳化器；Armijo常數1e-4、初步長1、回退0.5、最多50更新／每次25回退事前凍結。IRLS僅作同一更新的人工等價核對，沒有第二次真實optimizer。

每個修復Fit ID與原Model ID分開；有效結果Registry指向REM版本，原失敗payload、原126個合格模型、16次人工歷史、36個covariance與32個Moran原樣保護。48個正計數列設計均滿參數秩，可排除符合現設計的非零recession direction，不能僅以全設計滿秩宣稱有限解存在。

第一人工案例端點的固定步長有限差分梯度接近零且受截斷／相減精度影響。初次測量保存；以相同預定步長及容許值核對保存的固定非平穩初始點，端點score另以逐列公式核對。沒有重擬該案例或改新Helper。一次Ledger原子替換被檔案鎖中斷，traceback證明發生在下一optimizer呼叫前；只加入IO重試並保存pending紀錄，已發生擬合沒有重新執行。

CMR使用展示增量後的係數exp(theta)，為固定其餘變數及FE的條件平均乘數。局部AME為導數乘增量，與完整有限變化分開。count AME保留每里每觀測期間的期望觀測計數；offset另存模型率AME（年／km²或有效事故），不將AME圖混用單位。自由logA係數只作點估計描述，沒有新增γ=1檢定。

原A/B/C／829欄、原W、代表點、幾何、S0–S3／R20保持。B1登記人口不是流動暴露，B3道路與面積不是VKT；受傷和不等於獨立人數；來源時點、B2未知與閉合限制均在。沒有新增來源、套件、分群、GIS重算或NB2。Full Mode B及跨機器未驗證，原fixedZIP及來源權利依賴保持。

## 正式交付與停止

正式Notebook為 [taipei_ppml_numerical_remediation_final_qualification.ipynb](../../../finding/taipei_ppml_numerical_remediation_final_qualification.ipynb)。完整表、迭代、原端點診斷、有效結果mapping、27矩陣與Delta、12殘差診斷及逐檔SHA見 [交付清冊](../../../finding/assets/taipei_ppml_numerical_remediation_final_qualification/delivery_manifest.json)。原B27報告與Notebook沒有覆寫。三共同作者為詹明翰、謝子詮、曾翊涵；DA／DE／PM為原預定職責，Codex協助程式／數值／文件，不冒充個別人工工作或教授／全組驗收。

學生審閱診斷、方法、人工驗證、修復主模型、全敏感度、推論NA與有條件驗收建議，再決定Unit6.4／6.5／6.5A、進度與Chapter7。新Finding及Chapter7／9均未授權。Git僅讀；學生自行VS Code檢閱、stage、commit、push。建議訊息：`Complete Unit 6.5A PPML numerical remediation and final qualification`。

**保存交付即STOP，等待人工研究決策。**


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
