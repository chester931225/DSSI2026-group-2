# Chapter7 Batch3 — Unit7.6–7.7 Completion Report

2026-12-03；繁體中文；ModeA saved-output review；**最終Orange；正式87%；技術交付待人工審查，交付即STOP。**

## A. Executive Summary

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

## D. Temporal Inference Target and Method

Target A為原觀測期描述；Target B固定456里X、地理、FE與永久場所條件，研究可比較731日時間路徑平均對應的PPML projection；Target C空間超母體不在本輪。原三模型C7B-Y1-JF、C7L-I-JF、C7L-O-JF均19參數、N456，無原模型refit。

依[Shao2010作者全文](https://publish.illinois.edu/xshao/files/2012/11/JASA-DWB.pdf)已檢視sections2–3、Assumptions2.1/2.2/3.1/3.2、Theorem3.1。其stationary smooth-vector與mixing／moment條件提供有條件路徑；非直接證明本資料calendar residualization後非線性根的適用。原文提及block方法僅作理論比較，未實作第二家族。

原Score日分解s_t=Σ_i x_i(Y_it−μ_i/731)，Σ_t s_t回到原總Score；H=Σ_i μ_i x_i x_i′。不重複除456／731。先固定Z為截距、六weekday、year2025及一組年度sin/cos共10欄，以QR投影日h_t=Σx_iY_it取得M_Z h，僅作變異nuisance，原θ不變。場所固定殘差的常數部分不被當時間隨機變動；若E h不在此低維span，或殘差制度變動，推論可能失效。兩個年度與較小ACF均不是平穩性證明。

選14日Gaussian moving-average multiplier，含13個presample常態創新，理論均值0、變異1、Bartlett covariance max(1−|lag|/14,0)。同一序列用於全部里及三模型；Δθ=H線性求解Σξ_t r_t，TC03保留I/O共同covariance。這是線性Gaussian variance approximation，不是完整非線性count bootstrap或自動高階修正。7／28日只保留已凍結lag診斷，不執行第二正式校準。

| model_id   |   daily_count_total |   score_sum_max_difference |   original_score_per456 |   H_max_difference | daily_count_recovery   | normalization                                                                              | source_meta                                                                             | source_meta_SHA                                                  |
|:-----------|--------------------:|---------------------------:|------------------------:|-------------------:|:-----------------------|:-------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------|:-----------------------------------------------------------------|
| C7B-Y1-JF  |               44212 |                9.89644e-11 |             1.14124e-10 |                  0 | True                   | H is pooled full456 total, daily scores sum to pooled total; no additional T or456 divisor | finding/assets/taipei_road_network_structure_accident_burden/models/C7B-Y1-JF.json      | 9217c8ceff772a56faad707130bda7b70c64dbcb1e3ab1f1786b6671c168c4e4 |
| C7L-I-JF   |               26899 |                1.11385e-10 |             9.96278e-10 |                  0 | True                   | H is pooled full456 total, daily scores sum to pooled total; no additional T or456 divisor | finding/assets/taipei_intersection_nonintersection_accident_burden/models/C7L-I-JF.json | 26a0d7cef73d861e68d93ff616d6c884d821d9c86b7affb2b8874354995035f4 |
| C7L-O-JF   |               17298 |                2.58353e-11 |             2.63025e-14 |                  0 | True                   | H is pooled full456 total, daily scores sum to pooled total; no additional T or456 divisor | finding/assets/taipei_intersection_nonintersection_accident_burden/models/C7L-O-JF.json | a8e493aefef3f5d67be2427b351ef854ba1f9d2e194698eec67e0cac31f425ae |

## E. Monte Carlo Results

四DGP各150人工樣本，固定原456X與731日；先Poisson生成I/O/U再N加總，合法零保留。三位置共同平均結構的RD與JF真值為0；latent Gaussian shocks以exp(aZ−a²/2)作期望正規化，故全期N／I／O log-linear真目標已知，不把不同位置係數之sum誤當單一真值。各rep seed770000＋10000×情境＋rep，multiplier seed另加500000。

| scenario   |   phi |   sigma |   regional_phi |   regional_sigma |   calendar_amplitude | regime_variance   | role                                                                                                                                    |   replicates |   full_PPML_fits_per_replicate |   seed_base |   one_step_reference_replicates |
|:-----------|------:|--------:|---------------:|-----------------:|---------------------:|:------------------|:----------------------------------------------------------------------------------------------------------------------------------------|-------------:|-------------------------------:|------------:|--------------------------------:|
| DGP-T0     |  0    |    0    |           0    |             0    |                 0.12 | False             | Required baseline, within conditional centered-error path                                                                               |          150 |                              3 |      770000 |                              10 |
| DGP-T1     |  0    |    0.2  |           0    |             0.12 |                 0.22 | False             | Required calendar/heteroskedastic independent shocks, extension beyond literal stationary theorem                                       |          150 |                              3 |      780000 |                              10 |
| DGP-T2     |  0.45 |    0.22 |           0.25 |             0.12 |                 0.22 | False             | Required short-medium dependence/common shocks                                                                                          |          150 |                              3 |      790000 |                              10 |
| DGP-T3     |  0.85 |    0.35 |           0.6  |             0.2  |                 0.22 | True              | Required adverse but plausible unknown dependence/regime sensitivity; outside literal stationary theorem, not optional discarded stress |          150 |                              3 |      800000 |                              10 |

| scenario   | contrast_id   |   planned |   valid |   failed |   type1_conservative |   type1_Wilson_low |   type1_Wilson_high |   type1_MCSE |   coverage_conservative |   coverage_Wilson_low |   coverage_Wilson_high |   empirical_SD |   mean_estimated_SE |   relative_SE_bias |   average_CI_width | qualified   |
|:-----------|:--------------|----------:|--------:|---------:|---------------------:|-------------------:|--------------------:|-------------:|------------------------:|----------------------:|-----------------------:|---------------:|--------------------:|-------------------:|-------------------:|:------------|
| DGP-T0     | TC01          |       150 |     150 |        0 |            0.0466667 |          0.0227865 |           0.0931865 |    0.0172219 |                0.953333 |              0.906814 |               0.977213 |     0.00485894 |          0.0047539  |         -0.0216181 |          0.0185382 | True        |
| DGP-T0     | TC02          |       150 |     150 |        0 |            0.0333333 |          0.0143204 |           0.0756518 |    0.0146566 |                0.966667 |              0.924348 |               0.98568  |     0.00414842 |          0.00433163 |          0.044164  |          0.0169075 | True        |
| DGP-T0     | TC03          |       150 |     150 |        0 |            0.06      |          0.031884  |           0.11009   |    0.0193907 |                0.94     |              0.88991  |               0.968116 |     0.00656087 |          0.00692603 |          0.0556566 |          0.0270146 | False       |
| DGP-T1     | TC01          |       150 |     150 |        0 |            0.08      |          0.0463536 |           0.134621  |    0.022151  |                0.92     |              0.865379 |               0.953646 |     0.00516218 |          0.00483316 |         -0.0637373 |          0.0188553 | False       |
| DGP-T1     | TC02          |       150 |     150 |        0 |            0.0533333 |          0.0272695 |           0.101704  |    0.0183465 |                0.946667 |              0.898296 |               0.97273  |     0.00475249 |          0.00438078 |         -0.0782144 |          0.0171357 | False       |
| DGP-T1     | TC03          |       150 |     150 |        0 |            0.06      |          0.031884  |           0.11009   |    0.0193907 |                0.94     |              0.88991  |               0.968116 |     0.00773694 |          0.00700232 |         -0.0949491 |          0.0273168 | False       |
| DGP-T2     | TC01          |       150 |     150 |        0 |            0.08      |          0.0463536 |           0.134621  |    0.022151  |                0.92     |              0.865379 |               0.953646 |     0.00546035 |          0.00494157 |         -0.0950075 |          0.0192589 | False       |
| DGP-T2     | TC02          |       150 |     150 |        0 |            0.0666667 |          0.0366119 |           0.118362  |    0.020367  |                0.926667 |              0.873464 |               0.958561 |     0.00477355 |          0.00448365 |         -0.0607301 |          0.0175064 | False       |
| DGP-T2     | TC03          |       150 |     150 |        0 |            0.0666667 |          0.0366119 |           0.118362  |    0.020367  |                0.933333 |              0.881638 |               0.963388 |     0.0074854  |          0.00701342 |         -0.0630534 |          0.0274672 | False       |
| DGP-T3     | TC01          |       150 |     150 |        0 |            0.1       |          0.0615414 |           0.158435  |    0.0244949 |                0.9      |              0.841565 |               0.938459 |     0.00815413 |          0.00681893 |         -0.163746  |          0.0265562 | False       |
| DGP-T3     | TC02          |       150 |     150 |        0 |            0.133333  |          0.087998  |           0.19698   |    0.0277555 |                0.86     |              0.795448 |               0.906574 |     0.00716255 |          0.00620835 |         -0.13322   |          0.0242965 | False       |
| DGP-T3     | TC03          |       150 |     150 |        0 |            0.0933333 |          0.0564119 |           0.150564  |    0.0237518 |                0.906667 |              0.849436 |               0.943588 |     0.00752229 |          0.00717534 |         -0.046123  |          0.0280692 | False       |

TypeI／coverage在Null下近乎反演互補，離散p／quantile邊界亦保留；不是兩套獨立支持。每情境150次仍有明顯MC不確定性，無Alternative／partial-null／power的完整資格。每rep499共同內層draw，各比較共用，不能當三倍獨立draw。

| scenario   | contrast_id   |   reference_cases |   reference_valid |   reference_SD |   mean_abs_error |        RMSE |   maximum_abs_error |   RMSE_over_SD |   MAE_over_SD |   mean_relative_H_change | qualified   |
|:-----------|:--------------|------------------:|------------------:|---------------:|-----------------:|------------:|--------------------:|---------------:|--------------:|-------------------------:|:------------|
| DGP-T0     | TC01          |                10 |                10 |     0.00555889 |      3.40303e-05 | 5.04652e-05 |         0.000136839 |     0.00907829 |    0.00612179 |               0.00796861 | True        |
| DGP-T0     | TC02          |                10 |                10 |     0.00512316 |      2.63418e-05 | 3.40063e-05 |         7.02397e-05 |     0.00663775 |    0.00514171 |               0.00796861 | True        |
| DGP-T0     | TC03          |                10 |                10 |     0.00519018 |      5.8107e-05  | 7.53086e-05 |         0.0001711   |     0.0145098  |    0.0111956  |               0.00796861 | True        |
| DGP-T1     | TC01          |                10 |                10 |     0.00406197 |      1.80934e-05 | 2.24876e-05 |         4.22106e-05 |     0.00553612 |    0.00445435 |               0.0066113  | True        |
| DGP-T1     | TC02          |                10 |                10 |     0.0038156  |      3.0372e-05  | 4.0235e-05  |         0.000101779 |     0.0105449  |    0.00795994 |               0.0066113  | True        |
| DGP-T1     | TC03          |                10 |                10 |     0.00346611 |      3.0077e-05  | 4.33338e-05 |         0.000100234 |     0.0125021  |    0.00867743 |               0.0066113  | True        |
| DGP-T2     | TC01          |                10 |                10 |     0.00535137 |      2.8254e-05  | 3.50729e-05 |         7.06145e-05 |     0.00655401 |    0.00527977 |               0.00901246 | True        |
| DGP-T2     | TC02          |                10 |                10 |     0.0050195  |      5.14493e-05 | 5.57455e-05 |         8.22646e-05 |     0.0111058  |    0.0102499  |               0.00901246 | True        |
| DGP-T2     | TC03          |                10 |                10 |     0.005716   |      5.73942e-05 | 7.29507e-05 |         0.000152863 |     0.0127625  |    0.010041   |               0.00901246 | True        |
| DGP-T3     | TC01          |                10 |                10 |     0.00663847 |      0.00020349  | 0.000331089 |         0.000897713 |     0.0498743  |    0.0306532  |               0.0338185  | True        |
| DGP-T3     | TC02          |                10 |                10 |     0.00877238 |      0.000332423 | 0.000516981 |         0.00122232  |     0.0589328  |    0.0378943  |               0.0338185  | True        |
| DGP-T3     | TC03          |                10 |                10 |     0.00535229 |      0.000256708 | 0.000350336 |         0.000781952 |     0.0654554  |    0.0479623  |               0.0338185  | True        |

人工對照為同一Gaussian score擾動之非線性estimating-equation根，不把有正負擾動硬clip成count資料；每情境前10rep、三模型各1次，共120次optimizer計入MC。另6次小型人工擬合：三baseline＋三相容擾動根；首次誤差／人工參照分布SD約.001692／.013840／.014665，初步通過，不能替代四情境資格。

## F. Final Formal Inference Results

| contrast_id   | comparison                                      |   log_scale_point |   CMR_or_ratio_CMR |   percent |   formal_SE |   CI_low |   CI_high |   raw_p |   Holm_p |   family_size | qualification   | formal_qualified   | inference_target                                                            | not_spatial_or_causal   |
|:--------------|:------------------------------------------------|------------------:|-------------------:|----------:|------------:|---------:|----------:|--------:|---------:|--------------:|:----------------|:-------------------|:----------------------------------------------------------------------------|:------------------------|
| TC01          | RD+5 → total count                              |        0.2619608  |           1.299476 | 29.94757  |         NA |      NA |       NA |     NA |      NA |             3 | DIAGNOSTIC_ONLY | False              | Fixed spatial design temporal process, contingent assumptions not qualified | True                    |
| TC02          | JF+1 → intersection count                       |        0.04151563 |           1.042389 |  4.238945 |         NA |      NA |       NA |     NA |      NA |             3 | DIAGNOSTIC_ONLY | False              | Fixed spatial design temporal process, contingent assumptions not qualified | True                    |
| TC03          | JF+1 intersection minus nonintersection log CMR |        0.03184553 |           1.032358 |  3.235802 |         NA |      NA |       NA |     NA |      NA |             3 | DIAGNOSTIC_ONLY | False              | Fixed spatial design temporal process, contingent assumptions not qualified | True                    |

| contrast_id   | G1                                                                                      | G2   | G3                                              |   passed_required_DGPs |   required_DGPs | G4                                                                                                                                        | qualification   | formal_qualified   | reason                                                                               | remaining_MC_uncertainty                                                |
|:--------------|:----------------------------------------------------------------------------------------|:-----|:------------------------------------------------|-----------------------:|----------------:|:------------------------------------------------------------------------------------------------------------------------------------------|:----------------|:-------------------|:-------------------------------------------------------------------------------------|:------------------------------------------------------------------------|
| TC01          | Conditional smooth-root route; calendar extension not fully proved for observed process | Pass | Fail / insufficient finite-sample qualification |                      1 |               4 | Not established: comparable centered residual process/calendar mean and variance assumptions remain substantive; ACF alone not sufficient | DIAGNOSTIC_ONLY | False              | No joint G1–G4 qualification; retain descriptive points and stop final method search | 150/scenario; finite calibration only, no partial-null/power validation |
| TC02          | Conditional smooth-root route; calendar extension not fully proved for observed process | Pass | Fail / insufficient finite-sample qualification |                      1 |               4 | Not established: comparable centered residual process/calendar mean and variance assumptions remain substantive; ACF alone not sufficient | DIAGNOSTIC_ONLY | False              | No joint G1–G4 qualification; retain descriptive points and stop final method search | 150/scenario; finite calibration only, no partial-null/power validation |
| TC03          | Conditional smooth-root route; calendar extension not fully proved for observed process | Pass | Fail / insufficient finite-sample qualification |                      0 |               4 | Not established: comparable centered residual process/calendar mean and variance assumptions remain substantive; ACF alone not sufficient | DIAGNOSTIC_ONLY | False              | No joint G1–G4 qualification; retain descriptive points and stop final method search | 150/scenario; finite calibration only, no partial-null/power validation |

正式共同draw0、真實Bootstrap refit0；不生成假的draw檔。各比較SE／CI／rawp／Holmp均NA；內部placeholder1只維持固定3家族、不是實測p。原Chapter6的11家族正式NA保持，時間目標不回填空間推論。若將來另有合格程序，499draw最小p=.002、不可報0；本輪不執行。

## G. Robustness and Counterevidence

| scope          | variable             |   paired_contrasts |   I_larger_N |   minimum |   maximum |
|:---------------|:---------------------|-------------------:|-------------:|----------:|----------:|
| TL10           | junction_frequency   |                 20 |           18 |  0.982775 |  1.07658  |
| TL10           | osm_major_road_ratio |                 20 |            3 |  0.922428 |  1.0202   |
| TL10           | osm_road_density     |                 20 |           17 |  0.961093 |  1.11018  |
| whole_location | junction_frequency   |                 16 |           16 |  1.01209  |  1.04033  |
| whole_location | osm_major_road_ratio |                 16 |            0 |  0.964524 |  0.994732 |
| whole_location | osm_road_density     |                 16 |           16 |  1.01153  |  1.03195  |

完整60項時間×位置paired R與48項全期／年度／匹配刪區衍生比較另CSV。I/O的LODO只在相同剔除區、相同sample／X／offset／weights才計算差；沒有把兩個獨立極值相減。JF全期配對16/16 I較大，但時空20項只有18項，2025晨間／深夜反向；RD17/20、MR3/20。個別正係數不證明相對大小穩健。

| topic                   | evidence                                                                                                | interpretation                                                              |
|:------------------------|:--------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------|
| JF nonintersection LODO | Excluding Beitou reverses sign; AME range-.091953 to+.664936,11/12 original direction                   | No universal nonintersection effect                                         |
| JF measurement          | Whole nonintersection CMRJ1.009717 vsJU1.048001; JU not ground-truth bound                              | Measurement sensitivity                                                     |
| JF time-location        | Four of fiveO cells change sign acrossJ/JU/year; positiveI coefficients do not imply robustI/O contrast | Use paired cross-location contrast table, not independent coefficient signs |
| MR fraction             | Only7/12LODO same original direction; all40time-location count coefficients positive                    | Different estimands; retain both                                            |
| Common support          | Original131villages11districts only forJFglobalIQR endpoints                                            | No whole456 intervention claim                                              |
| Bridge                  | Count-share.738713pp vsfraction1.651481pp, localbound.796138pp                                          | Targets and free-area specification differ                                  |
| Small cases             | Namshan/Tianhe112/19, Xinan/Cuishan29/6; fourCuishanT5categories zero                                   | Single realization, selectionblind not causal matching                      |
| Spatial inference       | Unit65B14000MC and original11 formalNA retained                                                         | New temporal family cannot backfill original11                              |
| Injury per accident     | JF valid-accident injury CMR1.00251, small scale                                                        | Lower poster priority                                                       |

## H. Research Interpretation

1. 地理案例增加道路量與結構差異的具體解釋；同區近似X未控制所有未觀測環境。兩組觀測方向相容，不提升全市模型資格。

2. 道路密度維持核心：原負擔、完整五時段及40時空點方向一致，仍為有限條件描述。

3. JF保留位置補充，MR保留道路功能補充；不優先主張非路口保護、事故轉移或每事故嚴重度。

4. 沒有取得本次三比較的完整有限時間過程推論資格。原平穩理論、人工校準及實際制度必須同時成立；不因固定城市本身宣稱推論永遠不可能。

5. 海報可使用道路量、相對／絕對／日曆時間尺度、有限結構及兩組案例，均附真實分母與反證。

6. 原點估計、規格／年度／LODO方向及地理案例仍為描述；有限範圍不畫成CI、NA不代表無關聯。

7. 正式結束全部統計方法研究，不新增7.7A/B、不擴MC、不換頻寬追求通過；下一步只可由學生另授權綜整。

## I. Poster Candidates and Research Handoff

| block   |   proposed_layout_percent | question                 | actual_evidence                                                                    | figures                                             | required_limit                                             | qualification            | approved   | source                                                              | robustness_and_counterevidence                                       |
|:--------|--------------------------:|:-------------------------|:-----------------------------------------------------------------------------------|:----------------------------------------------------|:-----------------------------------------------------------|:-------------------------|:-----------|:--------------------------------------------------------------------|:---------------------------------------------------------------------|
| P-A     |                        35 | 道路密度與普遍事故負擔   | RD+5：原N CMR1.309382；含JF1.299476；原受傷CMR1.309941；五時段及40時間位置規格正向 | Batch1 burden tables; Batch2 F03/F10                | 方向與尺度描述，正式推論NA                                 | Descriptive; TC formalNA | False      | Chapter6 and Chapter7 accepted data/results plus this bounded batch | See chapter7_final_counterevidence_registry.csv and paired contrasts |
| P-B     |                        25 | 相對、絕對及觀測時間尺度 | 晚峰RD約+35.13%；日間原20455件，RD精確FD約13.02件／里／兩年；日曆時間非交通暴露    | Batch2 F02/F07/F13                                  | 最大相對與最大絕對不同；非因果介入                         | Descriptive; TC formalNA | False      | Chapter6 and Chapter7 accepted data/results plus this bounded batch | See chapter7_final_counterevidence_registry.csv and paired contrasts |
| P-C     |                        25 | 道路功能、交會結構及反證 | JF全期I+4.2389%、O+.9717%；TC03 CMR ratio約1.03236；20聯合配對18個I較大，MR只有3個 | Batch2F12/F16/F17; Batch3F19                        | 北投、JU、年度反證不省略；不稱顯著差異                     | Descriptive; TC formalNA | False      | Chapter6 and Chapter7 accepted data/results plus this bounded batch | See chapter7_final_counterevidence_registry.csv and paired contrasts |
| P-D     |                        15 | 實際行政里案例           | 名山／天和RD19.41/18.47、JF9.85/8.01、N112/19；新安／翠山MR11.91%/0、N29/6         | Poster-Pair-A/B，最多兩張整合候選，最終版選擇待學生 | X-only選樣而非因果matching；少數事件及地形差異，非全市代表 | Descriptive; TC formalNA | False      | Chapter6 and Chapter7 accepted data/results plus this bounded batch | See chapter7_final_counterevidence_registry.csv and paired contrasts |

四區塊35／25／25／15為交接建議，非最終海報製作授權；個別案例圖可擇一，避免把六件事故放大為全市典型。Unit7.8與Chapter8只保存readiness／handoff，未執行，無新Finding或題目修改。

## J. Verification

|   small_method_optimizer |   MC_optimizer |   MC_perturbed_equation_optimizer |   MC_common_inner_draws |   real_model_refits |   new_substantive_models |   real_formal_draws |   failures |   repairs |   historical_real_fits_unchanged |   historical_effective_models_unchanged |   historical_MC_fits_unchanged |
|-------------------------:|---------------:|----------------------------------:|------------------------:|--------------------:|-------------------------:|--------------------:|-----------:|----------:|---------------------------------:|----------------------------------------:|-------------------------------:|
|                        6 |           1920 |                               120 |                  299400 |                   0 |                        0 |                   0 |          0 |         0 |                              342 |                                     294 |                          14000 |

各人工optimizer於呼叫前reserved、結果逐次保存後才下一次；失敗不免費重跑。獨立Validator以原事件Counter、另式OLS／outer-product H／線性方程／共同draw及Wilson式核對，沒有重叫生產求解器。大批日×里count格比較另計，不當作統計理論證據。最終Notebook、保護與SHA結果見封存附錄。

作業紀錄：simulation入口初次缺sys匯入，在任何optimizer呼叫前停止；修正後才封存simulation helper SHA及執行6人工fit。地圖首次視覺核對後只調整bounding-box視窗中心與頁腳間隔，沒有改選樣、原資料、數值模型或方法。地理圖表與方法前置核對曾獨立交錯完成，checkpoint保留實際時間；任何正式擬合均在其方法契約凍結後，正式真實抽樣閘門未越過。Microsoft JhengHei字型快取置工作區；無原環境、套件、ACL／安全變更。

ModeA saved-output本機核對；FullModeB／跨機器未完整驗證。原ZIP、PBF、政府GIS／OSM權利及Windows DSSI kernel依賴保留。三共同作者詹明翰／謝子詮／曾翊涵；DA／DE／PM是原預定職責，Codex協助程式與核對，個別人工作業、教授／全組驗收未確認。Git只讀，學生自行VSCode stage／commit／push；cachedorigin非即時push證據。

## K. Final Student Decisions

請學生決定：驗收7.6案例及限制、驗收7.7Orange資格與描述性定位、正式結束全部方法搜尋、是否在驗收後登錄89.5%、是否另授權7.8及採用四區塊候選。正式進度87%保持，未自行登錄88%／89.5%。

## L. STOP

完成技術交付即停止；7.8／Chapter8／9及任何新主要研究、統計方法、新Finding或題目修改均未執行。建議commit訊息：`Complete Chapter 7 Batch 3 geographic cases and final temporal inference qualification`。Codex沒有Git寫入。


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
