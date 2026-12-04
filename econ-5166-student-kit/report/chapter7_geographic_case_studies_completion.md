# chapter7 geographic case studies completion.md

本批次完成兩組、四個士林區行政里的描述性地理案例。名山／天和道路密度相近而J/L不同，事故112／19件；新安／翠山以主要道路比例11.91%／0%形成比較，事故29／6件。案例先以X資料封存後才讀事故，地圖沿原歷史路網、固定界及S0事故，不新增事故—節點配對。兩組具有有限描述性相容，翠山事故僅六件且全在日間，不能當全市代表或因果匹配。最終時間推論選定14日相依Gaussian multiplier one-step，固定原三模型，保留共同日期與路口／非路口covariance。四個必要時間情境及非線性人工參照均依凍結契約核對；數值可用仍未取得全部理論、有限樣本與實際時間制度的共同資格，最終Orange。原點估計不需更改，三項正式SE、CI與p維持NA，原11比較保持。道路密度、時間尺度與結構補充仍為海報核心，但須保留北投、JU、年度及相對差異反證。建議結束全部統計方法搜尋，正式進度87%，88%／89.5%待學生驗收。

## B. Geographic Case Selection

原嚴格候選PairA 74組、PairB 63組；fallback合格含嚴格者329／259。兩組均直接使用嚴格門檻，沒有啟用放寬。全456樣本SD ddof1；同區、RD差≤.25SD、五控制各≤.75、RMS≤.50，目標差≥.75SD。先目標特定支持、再控制與RD距離、目標差、固定ID排序；不得重複里，優先A。A優先原131集合，B另依MR局部支持，不沿用131當必要充分條件。

| pair   |   village1 |   village2 | district   |   RD_sd_difference |   control_max |   control_RMS |   target_sd_difference | strict   | fallback   | target_support   |   rank_distance | exclusion_reason   |   rank |
|:-------|-----------:|-----------:|:-----------|-------------------:|--------------:|--------------:|-----------------------:|:---------|:-----------|:-----------------|----------------:|:-------------------|-------:|
| A      | 6301100026 | 6301100039 | 士林區     |          0.0957163 |      0.333127 |      0.167399 |               0.769876 | True     | True       | True             |        0.157731 | eligible_strict    |      1 |
| B      | 6301100045 | 6301100050 | 士林區     |          0.117679  |      0.178808 |      0.105437 |               1.11618  | True     | True       | True             |        0.107574 | eligible_strict    |      1 |

選樣程式僅白名單讀取X欄位，沒有事故、殘差或預測排序。團隊已看過全市成果，因此只稱本次演算法Outcome-blind，非整份研究雙盲。全部不合格對的caliper／目標差原因、全排序、規則及凍結SHA另存。選定後未換案。

## C. Geographic Case Results

| pair   | district_name   | standard_village_name   |   fixed_area_km2 |   population_density |   elderly_ratio |   children_ratio |   osm_road_density |   osm_major_road_ratio |   osm_road_length_km |   compatible_road_length_km |   J_VB1 |   U_VB1 |   junction_frequency |   junction_frequency_JU |   uncertainty_share |   observed_accident_count |   I |   O |   U |
|:-------|:----------------|:------------------------|-----------------:|---------------------:|----------------:|-----------------:|-------------------:|-----------------------:|---------------------:|----------------------------:|--------:|--------:|---------------------:|------------------------:|--------------------:|--------------------------:|----:|----:|----:|
| A      | 士林區          | 名山里                  |         0.392403 |            17703.8   |        0.25124  |        0.121107  |           19.4139  |               0        |              7.61806 |                     7.61806 |      75 |       0 |              9.84502 |                 9.84502 |            0        |                       112 |  77 |  35 |   0 |
| A      | 士林區          | 天和里                  |         0.405707 |            18027.1   |        0.245515 |        0.133676  |           18.4651  |               0        |              7.49144 |                     7.49144 |      60 |       0 |              8.00914 |                 8.00914 |            0        |                        19 |  13 |   6 |   0 |
| B      | 士林區          | 新安里                  |         1.95775  |              937.299 |        0.301294 |        0.0640327 |            6.96465 |               0.119092 |             13.6351  |                    13.6351  |      52 |       7 |              3.8137  |                 4.32708 |            0.118644 |                        29 |  12 |  17 |   0 |
| B      | 士林區          | 翠山里                  |         1.6296   |             1567.38  |        0.29962  |        0.0656596 |            5.79824 |               0        |              9.44881 |                     9.44881 |      33 |       0 |              3.4925  |                 3.4925  |            0        |                         6 |   2 |   4 |   0 |

RD為原effective道路km／固定km²；MR為原六類major／同effective L；JF用原相容inclusive L。未改原變數。Pair A道路密度19.41／18.47相近，名山的街廓支路及普通Node較多；天和呈不同彎曲、袋狀路段表示。Pair B新安包含原主要道路走廊，翠山較多曲折局部道路。這些是固定快照形態描述，非完整實際通行或交通量認證。

名山77I＋35O、天和13I＋6O；新安12I＋17O、翠山2I＋4O。四里未知位置皆0；仍保留U欄及圖例，不製造未知點。翠山只有6件，全在日間；相鄰零時段不解讀為沒有潛在事故風險。

| pair   |   village_id | outcome                      |      value | denominator                   |
|:-------|-------------:|:-----------------------------|-----------:|:------------------------------|
| A      |   6301100026 | N2024                        |  51        | year original S0              |
| A      |   6301100026 | N2025                        |  61        | year original S0              |
| A      |   6301100026 | observed_accident_count      | 112        | pooled two years original S0  |
| A      |   6301100026 | location_valid_count         | 112        | pooled two years original S0  |
| A      |   6301100026 | intersection_count           |  77        | pooled two years original S0  |
| A      |   6301100026 | nonintersection_count        |  35        | pooled two years original S0  |
| A      |   6301100026 | location_unknown_count       |   0        | pooled two years original S0  |
| A      |   6301100026 | injuries_observed_sum        | 139        | pooled two years original S0  |
| A      |   6301100026 | accidents_per_year_fixed_km2 | 142.71     | 2 years * original fixed area |
| A      |   6301100026 | intersection_ratio           |   0.6875   | own location-valid count      |
| A      |   6301100039 | N2024                        |   8        | year original S0              |
| A      |   6301100039 | N2025                        |  11        | year original S0              |
| A      |   6301100039 | observed_accident_count      |  19        | pooled two years original S0  |
| A      |   6301100039 | location_valid_count         |  19        | pooled two years original S0  |
| A      |   6301100039 | intersection_count           |  13        | pooled two years original S0  |
| A      |   6301100039 | nonintersection_count        |   6        | pooled two years original S0  |
| A      |   6301100039 | location_unknown_count       |   0        | pooled two years original S0  |
| A      |   6301100039 | injuries_observed_sum        |  21        | pooled two years original S0  |
| A      |   6301100039 | accidents_per_year_fixed_km2 |  23.4159   | 2 years * original fixed area |
| A      |   6301100039 | intersection_ratio           |   0.684211 | own location-valid count      |
| B      |   6301100045 | N2024                        |  16        | year original S0              |
| B      |   6301100045 | N2025                        |  13        | year original S0              |
| B      |   6301100045 | observed_accident_count      |  29        | pooled two years original S0  |
| B      |   6301100045 | location_valid_count         |  29        | pooled two years original S0  |
| B      |   6301100045 | intersection_count           |  12        | pooled two years original S0  |
| B      |   6301100045 | nonintersection_count        |  17        | pooled two years original S0  |
| B      |   6301100045 | location_unknown_count       |   0        | pooled two years original S0  |
| B      |   6301100045 | injuries_observed_sum        |  40        | pooled two years original S0  |
| B      |   6301100045 | accidents_per_year_fixed_km2 |   7.40645  | 2 years * original fixed area |
| B      |   6301100045 | intersection_ratio           |   0.413793 | own location-valid count      |
| B      |   6301100050 | N2024                        |   3        | year original S0              |
| B      |   6301100050 | N2025                        |   3        | year original S0              |
| B      |   6301100050 | observed_accident_count      |   6        | pooled two years original S0  |
| B      |   6301100050 | location_valid_count         |   6        | pooled two years original S0  |
| B      |   6301100050 | intersection_count           |   2        | pooled two years original S0  |
| B      |   6301100050 | nonintersection_count        |   4        | pooled two years original S0  |
| B      |   6301100050 | location_unknown_count       |   0        | pooled two years original S0  |
| B      |   6301100050 | injuries_observed_sum        |   8        | pooled two years original S0  |
| B      |   6301100050 | accidents_per_year_fixed_km2 |   1.84094  | 2 years * original fixed area |
| B      |   6301100050 | intersection_ratio           |   0.333333 | own location-valid count      |

完整T5及日曆小時標準化：

| pair   |   village_id | time   |   count |     share |   per_observation_hour |   day_count |   hours_per_day |
|:-------|-------------:|:-------|--------:|----------:|-----------------------:|------------:|----------------:|
| A      |   6301100026 | T1     |      14 | 0.125     |            0.00638395  |         731 |               3 |
| A      |   6301100026 | T2     |      61 | 0.544643  |            0.0104309   |         731 |               8 |
| A      |   6301100026 | T3     |      17 | 0.151786  |            0.0116279   |         731 |               2 |
| A      |   6301100026 | T4     |      15 | 0.133929  |            0.00683995  |         731 |               3 |
| A      |   6301100026 | T5     |       5 | 0.0446429 |            0.000854993 |         731 |               8 |
| A      |   6301100026 | WD     |      93 | 0.830357  |          NA           |         523 |              24 |
| A      |   6301100026 | WE     |      19 | 0.169643  |          NA           |         208 |              24 |
| A      |   6301100039 | T1     |       4 | 0.210526  |            0.00182399  |         731 |               3 |
| A      |   6301100039 | T2     |      11 | 0.578947  |            0.00188098  |         731 |               8 |
| A      |   6301100039 | T3     |       1 | 0.0526316 |            0.000683995 |         731 |               2 |
| A      |   6301100039 | T4     |       2 | 0.105263  |            0.000911993 |         731 |               3 |
| A      |   6301100039 | T5     |       1 | 0.0526316 |            0.000170999 |         731 |               8 |
| A      |   6301100039 | WD     |      13 | 0.684211  |          NA           |         523 |              24 |
| A      |   6301100039 | WE     |       6 | 0.315789  |          NA           |         208 |              24 |
| B      |   6301100045 | T1     |       6 | 0.206897  |            0.00273598  |         731 |               3 |
| B      |   6301100045 | T2     |      14 | 0.482759  |            0.00239398  |         731 |               8 |
| B      |   6301100045 | T3     |       3 | 0.103448  |            0.00205198  |         731 |               2 |
| B      |   6301100045 | T4     |       4 | 0.137931  |            0.00182399  |         731 |               3 |
| B      |   6301100045 | T5     |       2 | 0.0689655 |            0.000341997 |         731 |               8 |
| B      |   6301100045 | WD     |      20 | 0.689655  |          NA           |         523 |              24 |
| B      |   6301100045 | WE     |       9 | 0.310345  |          NA           |         208 |              24 |
| B      |   6301100050 | T1     |       0 | 0         |            0           |         731 |               3 |
| B      |   6301100050 | T2     |       6 | 1         |            0.00102599  |         731 |               8 |
| B      |   6301100050 | T3     |       0 | 0         |            0           |         731 |               2 |
| B      |   6301100050 | T4     |       0 | 0         |            0           |         731 |               3 |
| B      |   6301100050 | T5     |       0 | 0         |            0           |         731 |               8 |
| B      |   6301100050 | WD     |       4 | 0.666667  |          NA           |         523 |              24 |
| B      |   6301100050 | WE     |       2 | 0.333333  |          NA           |         208 |              24 |

完整T5×I/O/U：

| pair   |   village_id | time   | location   |   count |
|:-------|-------------:|:-------|:-----------|--------:|
| A      |   6301100026 | T1     | I          |      11 |
| A      |   6301100026 | T1     | O          |       3 |
| A      |   6301100026 | T1     | U          |       0 |
| A      |   6301100026 | T2     | I          |      39 |
| A      |   6301100026 | T2     | O          |      22 |
| A      |   6301100026 | T2     | U          |       0 |
| A      |   6301100026 | T3     | I          |      10 |
| A      |   6301100026 | T3     | O          |       7 |
| A      |   6301100026 | T3     | U          |       0 |
| A      |   6301100026 | T4     | I          |      12 |
| A      |   6301100026 | T4     | O          |       3 |
| A      |   6301100026 | T4     | U          |       0 |
| A      |   6301100026 | T5     | I          |       5 |
| A      |   6301100026 | T5     | O          |       0 |
| A      |   6301100026 | T5     | U          |       0 |
| A      |   6301100039 | T1     | I          |       2 |
| A      |   6301100039 | T1     | O          |       2 |
| A      |   6301100039 | T1     | U          |       0 |
| A      |   6301100039 | T2     | I          |       8 |
| A      |   6301100039 | T2     | O          |       3 |
| A      |   6301100039 | T2     | U          |       0 |
| A      |   6301100039 | T3     | I          |       1 |
| A      |   6301100039 | T3     | O          |       0 |
| A      |   6301100039 | T3     | U          |       0 |
| A      |   6301100039 | T4     | I          |       2 |
| A      |   6301100039 | T4     | O          |       0 |
| A      |   6301100039 | T4     | U          |       0 |
| A      |   6301100039 | T5     | I          |       0 |
| A      |   6301100039 | T5     | O          |       1 |
| A      |   6301100039 | T5     | U          |       0 |
| B      |   6301100045 | T1     | I          |       2 |
| B      |   6301100045 | T1     | O          |       4 |
| B      |   6301100045 | T1     | U          |       0 |
| B      |   6301100045 | T2     | I          |       8 |
| B      |   6301100045 | T2     | O          |       6 |
| B      |   6301100045 | T2     | U          |       0 |
| B      |   6301100045 | T3     | I          |       1 |
| B      |   6301100045 | T3     | O          |       2 |
| B      |   6301100045 | T3     | U          |       0 |
| B      |   6301100045 | T4     | I          |       0 |
| B      |   6301100045 | T4     | O          |       4 |
| B      |   6301100045 | T4     | U          |       0 |
| B      |   6301100045 | T5     | I          |       1 |
| B      |   6301100045 | T5     | O          |       1 |
| B      |   6301100045 | T5     | U          |       0 |
| B      |   6301100050 | T1     | I          |       0 |
| B      |   6301100050 | T1     | O          |       0 |
| B      |   6301100050 | T1     | U          |       0 |
| B      |   6301100050 | T2     | I          |       2 |
| B      |   6301100050 | T2     | O          |       4 |
| B      |   6301100050 | T2     | U          |       0 |
| B      |   6301100050 | T3     | I          |       0 |
| B      |   6301100050 | T3     | O          |       0 |
| B      |   6301100050 | T3     | U          |       0 |
| B      |   6301100050 | T4     | I          |       0 |
| B      |   6301100050 | T4     | O          |       0 |
| B      |   6301100050 | T4     | U          |       0 |
| B      |   6301100050 | T5     | I          |       0 |
| B      |   6301100050 | T5     | O          |       0 |
| B      |   6301100050 | T5     | U          |       0 |

原三模型fitted mean與實際數，皆用原X／FE／θ，不作新預測驗證：

|   village_id | model_id   |   observed |   fitted_mean |   observed_minus_fitted |   refits |
|-------------:|:-----------|-----------:|--------------:|------------------------:|---------:|
|   6301100026 | C7B-Y1-JF  |        112 |       75.3171 |                36.6829  |        0 |
|   6301100039 | C7B-Y1-JF  |         19 |       71.0036 |               -52.0036  |        0 |
|   6301100045 | C7B-Y1-JF  |         29 |       80.0124 |               -51.0124  |        0 |
|   6301100050 | C7B-Y1-JF  |          6 |       62.8914 |               -56.8914  |        0 |
|   6301100026 | C7L-I-JF   |         77 |       49.9024 |                27.0976  |        0 |
|   6301100039 | C7L-I-JF   |         13 |       45.9195 |               -32.9195  |        0 |
|   6301100045 | C7L-I-JF   |         12 |       43.1495 |               -31.1495  |        0 |
|   6301100050 | C7L-I-JF   |          2 |       34.3401 |               -32.3401  |        0 |
|   6301100026 | C7L-O-JF   |         35 |       25.1826 |                 9.81739 |        0 |
|   6301100039 | C7L-O-JF   |          6 |       24.6614 |               -18.6614  |        0 |
|   6301100045 | C7L-O-JF   |         17 |       36.2344 |               -19.2344  |        0 |
|   6301100050 | C7L-O-JF   |          4 |       28.1138 |               -24.1138  |        0 |

| pair   | target               | status                     |   high_target_minus_low_N |   high_target_minus_low_I |   high_target_minus_low_O |   high_target_minus_low_intersection_share | interpretation                                                                                                                                                                                                                                           | small_count_note                                                        |
|:-------|:---------------------|:---------------------------|--------------------------:|--------------------------:|--------------------------:|-------------------------------------------:|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------|
| A      | junction_frequency   | Illustrative compatibility |                        93 |                        64 |                        29 |                                 0.00328947 | Unadjusted paired observed descriptions; scales/other controls differ; never causal matching or citywide representative                                                                                                                                  | Inspect actual denominators; one realization per village, no case tests |
| B      | osm_major_road_ratio | Mixed evidence             |                        23 |                        10 |                        13 |                                 0.0804598  | Observed total/I/O count direction compatible with positiveMR count coefficients; intersection share .413793 vs.333333 higher at highMR, opposite to whole-period count-derived MR share direction. Original fractional target differs. Cases unchanged. | Inspect actual denominators; one realization per village, no case tests |

![Poster-Pair-A](../finding/assets/taipei_road_network_geographic_case_studies/Poster-Pair-A.png)
![Poster-Pair-B](../finding/assets/taipei_road_network_geographic_case_studies/Poster-Pair-B.png)

同組地圖寬高、符號、道路線寬與比例尺一致；視窗中心依各里bounding box，原邊界全顯示。來源OSM contributors／Geofabrik快照2025-01-01T21:21:00Z，原固定行政界，事故2024–2025S0；無外部底圖。I是來源路口／附近分類，未配最近OSM Node。原點重疊以透明度顯示、不抖動，原件數及分類另表完整。



正式87%；技術交付待學生審查；STOP。


## ?????????????

| scenario   | model   |   artificial_reference_cases |   mean_max_abs_parameter_error |   maximum_abs_parameter_error |   JF_RMSE_over_reference_SD |   JF_MAE_over_reference_SD |   mean_relative_H_change |   numeric_failures | status                                                                    |
|:-----------|:--------|-----------------------------:|-------------------------------:|------------------------------:|----------------------------:|---------------------------:|-------------------------:|-------------------:|:--------------------------------------------------------------------------|
| DGP-T0     | N       |                           10 |                    0.000597471 |                    0.00131465 |                  0.00694692 |                 0.00547309 |               0.00643135 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T0     | I       |                           10 |                    0.00124099  |                    0.00360047 |                  0.00663775 |                 0.00514171 |               0.00808972 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T0     | O       |                           10 |                    0.00163055  |                    0.00403595 |                  0.0126536  |                 0.00892935 |               0.00938475 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T1     | N       |                           10 |                    0.000670073 |                    0.00161234 |                  0.010098   |                 0.00543826 |               0.00616053 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T1     | I       |                           10 |                    0.00110021  |                    0.0022783  |                  0.0105449  |                 0.00795994 |               0.00650976 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T1     | O       |                           10 |                    0.00130085  |                    0.00242033 |                  0.0117678  |                 0.0079618  |               0.00716361 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T2     | N       |                           10 |                    0.00101396  |                    0.00213967 |                  0.0100351  |                 0.00776666 |               0.0078422  |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T2     | I       |                           10 |                    0.00170071  |                    0.00483076 |                  0.0111058  |                 0.0102499  |               0.00995803 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T2     | O       |                           10 |                    0.0020841   |                    0.00482139 |                  0.0084466  |                 0.00596003 |               0.00923716 |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T3     | N       |                           10 |                    0.00297036  |                    0.0101988  |                  0.0510766  |                 0.0314876  |               0.0341175  |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T3     | I       |                           10 |                    0.00482177  |                    0.0174812  |                  0.0589328  |                 0.0378943  |               0.0394201  |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |
| DGP-T3     | O       |                           10 |                    0.00273553  |                    0.00500886 |                  0.0358996  |                 0.0239463  |               0.0279177  |                  0 | Descriptive parameter-wide supplement; original frozen TC gates unchanged |

Pair B??MR??????12/29=.413793?????2/6=.333333??????count???MR??????CMR ratio??1?????????????????Mixed evidence??fraction??????????????????????????


??kernel?????sandbox??Jupyter???????WinError5?Notebook?????????????DSSI???????????????????ACL??????????????????????????????????????????MC????????


## 最終實際驗證與技術交付

| path                                                                                                 | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   optimizer_calls |   MC_calls |   formal_draws |   new_covariance_search | Full_Mode_B_verified   |
|:-----------------------------------------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------------:|-----------:|---------------:|------------------------:|:-----------------------|
| data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb                                    | True           | DSSI Urban Crash |            4 |     0 |        0 |   3.44023 | 77a58e5a39f62bbf174c607e2f684fee8c3e26175626f15580f56c2bab64fd5a | Mode A saved-output review |                 0 |          0 |              0 |                       0 | False                  |
| data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb | True           | DSSI Urban Crash |            5 |     0 |        0 |   2.8244  | e6c15eb9354a772a183ebbe6dedd29f162cb67fc82554c82f50eec4e9ae310a0 | Mode A saved-output review |                 0 |          0 |              0 |                       0 | False                  |
| finding/taipei_road_network_geographic_case_studies.ipynb                                            | True           | DSSI Urban Crash |           20 |    10 |        0 |   3.39104 | a5c8ba62c48b4ffb0432cd7c6db6cd9015946859a5ffcde1474e0b2061faa940 | Mode A saved-output review |                 0 |          0 |              0 |                       0 | False                  |
| finding/taipei_final_temporal_inference_qualification.ipynb                                          | True           | DSSI Urban Crash |           27 |    12 |        0 |   3.0501  | 07e8426bdfd24e79b8ac58bcf4bc2ce7787c1bfb0d17a52f9e7e14d0ab08ad39 | Mode A saved-output review |                 0 |          0 |              0 |                       0 | False                  |

獨立方法／選樣／來源／保護斷言共56,682項通過；大型整數格比較另計：{'observed_daily_count_positions': 1333344, 'synthetic_daily_N_IOU_closure_positions': 200001600}。這些格數是資料恆等核對，不是相同數量的統計理論證據。保護起始6,200份檔案；PROJECT僅首組現行兩列及本輪追加，反向還原原bytes一致。Review前後人工模型及MC逐次結果SHA不變；無任何review optimizer／MC／正式draw。

G1–G4正式推論未共同合格：三項比較DIAGNOSTIC_ONLY、整體Orange。50項是技術／數值與誠實限制處理，不把未執行正式Bootstrap當成功；學生／教授／全組驗收未自動核准。

|   number | criterion                          | status         | evidence                                                                                                               | qualification                                                                              |
|---------:|:-----------------------------------|:---------------|:-----------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------|
|        1 | 正確接續 Batch 2 P20               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        2 | 正確記錄學生驗收                   | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        3 | 正式進度更新至87%                  | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        4 | 原294個有效模型完整保護            | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        5 | 原11項主要比較完整保護             | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        6 | 案例選擇規則在 Outcome 前凍結      | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        7 | 案例候選資料隔離合法               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        8 | 案例排序及 tie-breaking 正確       | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|        9 | 案例符合道路環境比較資格           | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       10 | 最多兩組、四個行政里               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       11 | 無 Outcome 導向案例替換            | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       12 | 原地理資料及道路定義保持           | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       13 | 案例事故數及分母正確               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       14 | 案例時間分類正確                   | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       15 | 地圖比例及符號具有可比較性         | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       16 | 不將案例解釋為因果匹配             | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       17 | 地理案例反證完整保留               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       18 | 時間推論目標明確                   | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | TargetB固定地理、X、場所條件及日曆時間過程，非空間超母體                                   |
|       19 | 時間方法文獻適用性完成審查         | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 作者全文sections2–3已讀；stationary smooth-vector定理不是本calendar/PPML設計的直接完整證明 |
|       20 | 只選擇一個主要推論方法家族         | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       21 | 三個核心模型正確重用               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       22 | 三項核心比較明確凍結               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       23 | 每日事故數完整核對                 | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       24 | 路口與非路口加總正確               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       25 | 日 Score 與原模型 Score 相容       | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       26 | Hessian 及 normalization 正確      | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       27 | Calendar adjustment 理論及實作合法 | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 固定calendar10，score-mean span與弱相依為明示條件；數值投影核對，實質適用未完全確立        |
|       28 | 共同時間相依結構正確保留           | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       29 | 跨模型 covariance 正確處理         | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       30 | One-step 方法資格明確              | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 人工相容擾動方程one-step誤差門檻通過；不宣稱完整count bootstrap或高階修正                  |
|       31 | 人工方法驗證合法                   | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 6小型fit，另120人工非線性參照root計入1920MC，不是真實refit                                 |
|       32 | 人工時間 DGP 具有明確真實目標      | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 共用log-linear三類期望、正規化lognormal衝擊，三Null真值0；未聲稱partial-null/power完整校準 |
|       33 | 模擬契約事前凍結                   | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       34 | Monte Carlo 擬合不超過2,000        | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       35 | Bootstrap 內層抽樣預算合法         | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       36 | 模擬失敗紀錄完整                   | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       37 | Type I Error 計算正確              | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | TypeI及失敗分母核對正確，但多情境TypeI／Wilson未取得方法資格                               |
|       38 | Coverage 與 MC uncertainty 正確    | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | Coverage與MCSE/Wilson核對正確，不代表coverage門檻通過；150次有明顯不確定性                 |
|       39 | 四層推論資格閘門完整               | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 四層資格逐項據實保存；整體Orange，無正式推論通過                                           |
|       40 | 正式 Bootstrap 僅於取得資格後執行  | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 正確遵循閘門、正式Bootstrap未執行，不將未執行方法當Pass                                    |
|       41 | 正式共同 draws 不超過499           | Not Applicable | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 正式共同draw0，未執行；499只是授權上限                                                     |
|       42 | TC03 共同估計不確定性處理正確      | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | TC03共同擾動與I/Ocovariance數值核對，正式推論資格仍受阻                                    |
|       43 | Holm 家族固定3                     | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       44 | 未取得資格比較維持 NA              | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 三TC及原11正式NA保持；placeholder1不是實測p                                                |
|       45 | 不依顯著性選擇方法                 | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       46 | 核心研究反證完整整合               | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       47 | 海報候選及7.8交接完成              | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 四區塊僅候選，Unit7.8／Chapter8只是未執行handoff                                           |
|       48 | Notebook 乾淨執行                  | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |
|       49 | 獨立驗證、Manifest 及預算合法      | Qualified pass | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 獨立方法斷言與整數格核對分計；FullModeB／跨機器未驗證                                      |
|       50 | 未提前進入後續單元，Git 零寫入     | Pass           | Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest | 授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。         |


本批次Manifest SHA-256：`1198c096a19b984211eccbc4776827036f0526b34b3c7ca252c2c4695dc4d2f7`；5197份逐檔bytes／SHA；Checkpoint=P21，completed_pending_student_review；正式87%，STOP。
