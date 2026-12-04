# Chapter7 Batch2 — Unit7.4–7.5 Completion Report

2026-12-03；繁體中文；ModeA saved-output review；**技術交付待人工審查，正式83%；完成即STOP。**

## A. Executive Summary

本批次已完成Unit7.4–7.5完整T5、平日週末及時間×位置六項研究規格，47個獨立PPML區塊與3次小型人工方法測試皆通過原數值門檻，沒有失敗或修復。道路密度與事故負擔的正向條件關聯遍及五時段及路口／非路口；晚尖峰相對百分比較大，日間則因基準件數較多而有較大絕對負擔。J/L提供較明確的路口補充資訊，非路口晚間及深夜的主值略負，但J+U與年度比較出現轉向，不能形成穩定的保護或風險敘事。主要道路比例在深夜的相對關聯較大，仍須保留原比例研究刪區反證。計數導出比例與原fraction模型目標及自由面積規格不同；先前約0.80pp上限與1.65pp之差已據原參數解釋。建議結束主要實證模型擴充，將道路量、位置補充、相對與絕對尺度整合為有限海報主軸。固定道路快照、無交通暴露與尚未建立的可靠推論限制保持，正式SE、CI與p均NA。正式進度83%，87%待學生驗收；7.6以後僅交接未執行。

## B. Previous Evidence Review

# Batch1 唯讀補充核對

J/L使用原未四捨五入係數，d=0.0318455265172；局部比例絕對上限0.796138pp，實際等里count-derived AME=0.738713pp，fractional AME=1.651481pp。兩者精確+1有限差分分別0.735929／1.638352pp，不能與局部導數混用。

差異未顯示實作錯誤：兩count有自由logA，原fraction無此項；ratio of conditional means與conditional expectation of fraction、等里與預測數加權目標不同。原『相容描述』只指方向，不代表幅度相等；本補充明確收窄該措辭，不強迫一致。未重擬任何前序模型。

131里／11區支持集合、P25/P75/IQR原樣保持。與全456及排除325里之環境分布、每里排除原因、四負擔及I/O標準化見CSV。不外推至456里，不當道路工程介入。

反證保持：非路口JF刪北投反向、LODO−.09195至+.66494件；JU CMR1.048001相較J1.009717；MR fraction僅7/12同向；逐里預測不強迫加總，最大差8.468件。


| variable           |   increment | sample    |   N |   count_reporting_coefficient_difference |   local_absolute_bound_pp |   count_derived_share_AME_pp |   fractional_AME_pp |   count_exact_finite_difference_pp |   fractional_exact_finite_difference_pp |   equal_village_count_share |   aggregate_model_share |   aggregate_exact_finite_difference_pp | estimand_difference                                                                                                                                                        |   old_refits |
|:-------------------|------------:|:----------|----:|-----------------------------------------:|--------------------------:|-----------------------------:|--------------------:|-----------------------------------:|----------------------------------------:|----------------------------:|------------------------:|---------------------------------------:|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------:|
| junction_frequency |           1 | all456    | 456 |                                0.0318455 |                  0.796138 |                     0.738713 |             1.65148 |                           0.735929 |                                 1.63835 |                    0.61941  |                0.608616 |                               0.75589  | Equal-village fractional conditional mean vs ratio of separate conditional count means; count includes free logA, fraction REG-S3 excludes it; objectives/weighting differ |            0 |
| junction_frequency |           1 | frozen131 | 131 |                                0.0318455 |                  0.796138 |                     0.745363 |             1.67702 |                           0.742674 |                                 1.66447 |                    0.613416 |                0.608216 |                               0.756175 | Equal-village fractional conditional mean vs ratio of separate conditional count means; count includes free logA, fraction REG-S3 excludes it; objectives/weighting differ |            0 |

原JF P25=6.1773140722、P75=9.5802242765、IQR=3.4029102043。131里平均RD24.0051，相較456里25.9082；平均MR.046799相較.076480，JF8.075116相較7.846955。全部控制、面積與U之mean/SD/quantile另表。排除原因依原鄰里不足或端點不在局部支持分開，未另選更有利集合。

| district_name   | exclusion_reason                                               |   villages |
|:----------------|:---------------------------------------------------------------|-----------:|
| 中山區          | Fewer than8 same-district control neighbors within z-distance2 |         10 |
| 中山區          | GlobalJF endpoints outside frozen local observed interval      |         29 |
| 中山區          | Included                                                       |          3 |
| 中正區          | Fewer than8 same-district control neighbors within z-distance2 |         24 |
| 中正區          | GlobalJF endpoints outside frozen local observed interval      |          2 |
| 中正區          | Included                                                       |          5 |
| 信義區          | Fewer than8 same-district control neighbors within z-distance2 |         11 |
| 信義區          | GlobalJF endpoints outside frozen local observed interval      |         12 |
| 信義區          | Included                                                       |         18 |
| 內湖區          | Fewer than8 same-district control neighbors within z-distance2 |          8 |
| 內湖區          | GlobalJF endpoints outside frozen local observed interval      |         23 |
| 內湖區          | Included                                                       |          8 |
| 北投區          | Fewer than8 same-district control neighbors within z-distance2 |         12 |
| 北投區          | GlobalJF endpoints outside frozen local observed interval      |         21 |
| 北投區          | Included                                                       |          9 |
| 南港區          | Fewer than8 same-district control neighbors within z-distance2 |         10 |
| 南港區          | GlobalJF endpoints outside frozen local observed interval      |          3 |
| 南港區          | Included                                                       |          7 |
| 士林區          | Fewer than8 same-district control neighbors within z-distance2 |          4 |
| 士林區          | GlobalJF endpoints outside frozen local observed interval      |         21 |
| 士林區          | Included                                                       |         26 |
| 大同區          | Fewer than8 same-district control neighbors within z-distance2 |          6 |
| 大同區          | GlobalJF endpoints outside frozen local observed interval      |         19 |
| 大安區          | Fewer than8 same-district control neighbors within z-distance2 |         16 |
| 大安區          | GlobalJF endpoints outside frozen local observed interval      |         35 |
| 大安區          | Included                                                       |          2 |
| 文山區          | Fewer than8 same-district control neighbors within z-distance2 |          8 |
| 文山區          | GlobalJF endpoints outside frozen local observed interval      |         12 |
| 文山區          | Included                                                       |         23 |
| 松山區          | Fewer than8 same-district control neighbors within z-distance2 |         11 |
| 松山區          | GlobalJF endpoints outside frozen local observed interval      |          8 |
| 松山區          | Included                                                       |         14 |
| 萬華區          | Fewer than8 same-district control neighbors within z-distance2 |          7 |
| 萬華區          | GlobalJF endpoints outside frozen local observed interval      |         13 |
| 萬華區          | Included                                                       |         16 |

| model_id            |   N |   districts |   JF_P25 |   JF_P75 |   JF_IQR |   mean_low |   mean_high |   finite_difference |   rate_difference |   old_refits |
|:--------------------|----:|------------:|---------:|---------:|---------:|-----------:|------------:|--------------------:|------------------:|-------------:|
| C7B-Y1-JF           | 131 |          11 |  6.17731 |  9.58022 |  3.40291 |  85.4188   |   94.486    |           9.06721   |       nan         |            0 |
| C7B-Y2-JF           | 131 |          11 |  6.17731 |  9.58022 |  3.40291 | 112.325    |  125.589    |          13.2639    |       nan         |            0 |
| C7B-Y3-JF           | 131 |          11 |  6.17731 |  9.58022 |  3.40291 |  72.7684   |  101.647    |          28.8781    |        58.8998    |            0 |
| C7B-Y4-JF           | 131 |          11 |  6.17731 |  9.58022 |  3.40291 | 125.849    |  126.929    |           1.07988   |         0.0113088 |            0 |
| C7L-I-JF            | 131 |          11 |  6.17731 |  9.58022 |  3.40291 |  50.6378   |   58.3216   |           7.68378   |       nan         |            0 |
| C7L-O-JF            | 131 |          11 |  6.17731 |  9.58022 |  3.40291 |  34.6268   |   35.7852   |           1.1584    |       nan         |            0 |
| EXT-I2-intersection | 131 |          11 |  6.17731 |  9.58022 |  3.40291 |   0.570932 |    0.628522 |           0.0575905 |       nan         |            0 |

## C. Unit7.4 — Temporal Accident Burden

全456里，原五核心X＋JF＋自由logA＋區碼FE，參照63000010；每區塊19參數，T5共95，WD2共38。採可分離區塊估計，非增加獨立里數；每區塊單位工作權重和456獨立查score/H。全部原合法count零保留。

展示增量：RD+5 km/km²、MR+10pp、JF+1節點/km、人口密度+10000/km²、高齡比+10pp、幼年比+5pp。以下CMR為exp(展示增量係數)，不是交通風險比。

| category   |   children_ratio |   elderly_ratio |   junction_frequency |   osm_major_road_ratio |   osm_road_density |   population_density |
|:-----------|-----------------:|----------------:|---------------------:|-----------------------:|-------------------:|---------------------:|
| T1         |          1.1699  |        0.911787 |              1.03018 |                1.08925 |            1.28293 |             0.810299 |
| T2         |          1.19216 |        1.12876  |              1.03688 |                1.07139 |            1.29031 |             0.813855 |
| T3         |          1.26889 |        1.17239  |              1.03745 |                1.09536 |            1.35128 |             0.785751 |
| T4         |          1.19153 |        1.0559   |              1.01514 |                1.04557 |            1.29775 |             0.806767 |
| T5         |          1.11685 |        1.18248  |              1.00639 |                1.12724 |            1.29508 |             0.848082 |

| model_id   | specification_id   | category   | period   |   N |   q_block |   q_specification |   zero_N |   observed_total |   outcome_mean |   fitted_mean |   days |   hours |   observed_daily_mean |   observed_hourly_mean | qualified   |   score_per_456 |   H_condition |   minimum_eigen_per_456 |   max_abs_theta |   formal_SE |   CI |   Wald |   p_value |
|:-----------|:-------------------|:-----------|:---------|----:|----------:|------------------:|---------:|-----------------:|---------------:|--------------:|-------:|--------:|----------------------:|-----------------------:|:------------|----------------:|--------------:|------------------------:|----------------:|------------:|-----:|-------:|----------:|
| M74-01__T1 | M74-01             | T1         | pooled   | 456 |        19 |                95 |        7 |             7406 |       16.2412  |      16.2412  |    731 |       3 |             0.0222178 |             0.00740594 | True        |     3.47792e-14 |       46689.9 |               0.0380578 |        2.05755  |         nan |  nan |    nan |       nan |
| M74-01__T2 | M74-01             | T2         | pooled   | 456 |        19 |                95 |        0 |            20455 |       44.8575  |      44.8575  |    731 |       8 |             0.0613645 |             0.00767056 | True        |     1.41181e-09 |       47958   |               0.105922  |        2.41359  |         nan |  nan |    nan |       nan |
| M74-01__T3 | M74-01             | T3         | pooled   | 456 |        19 |                95 |        9 |             6659 |       14.6031  |      14.6031  |    731 |       2 |             0.0199768 |             0.00998842 | True        |     1.13438e-14 |       47512.5 |               0.0339881 |        0.951228 |         nan |  nan |    nan |       nan |
| M74-01__T4 | M74-01             | T4         | pooled   | 456 |        19 |                95 |       14 |             5578 |       12.2325  |      12.2325  |    731 |       3 |             0.0167339 |             0.00557796 | True        |     1.56901e-08 |       49125   |               0.0284006 |        1.33678  |         nan |  nan |    nan |       nan |
| M74-01__T5 | M74-01             | T5         | pooled   | 456 |        19 |                95 |       22 |             4114 |        9.02193 |       9.02193 |    731 |       8 |             0.0123419 |             0.00154274 | True        |     1.57771e-11 |       49827   |               0.0206761 |        0.762688 |         nan |  nan |    nan |       nan |
| M74-02__WD | M74-02             | WD         | pooled   | 456 |        19 |                38 |        0 |            34488 |       75.6316  |      75.6316  |    523 |      24 |             0.144611  |             0.00602546 | True        |     1.32944e-11 |       47771.7 |               0.177806  |        3.26867  |         nan |  nan |    nan |       nan |
| M74-02__WE | M74-02             | WE         | pooled   | 456 |        19 |                38 |        2 |             9724 |       21.3246  |      21.3246  |    208 |      24 |             0.102522  |             0.00427175 | True        |     8.26821e-08 |       48708.2 |               0.0493162 |        3.48157  |         nan |  nan |    nan |       nan |

| category   | variable             |   CMR_percent |   AME_count |   FD_count |      AME_day |     AME_hour |
|:-----------|:---------------------|--------------:|------------:|-----------:|-------------:|-------------:|
| T1         | population_density   |    -18.9701   |  -3.41637   | -3.08098   | -0.00467356  | -0.00155785  |
| T1         | elderly_ratio        |     -8.82126  |  -1.49985   | -1.43268   | -0.00205178  | -0.000683927 |
| T1         | children_ratio       |     16.9904   |   2.54861   |  2.75946   |  0.00348647  |  0.00116216  |
| T1         | osm_road_density     |     28.2925   |   4.04638   |  4.59505   |  0.00553541  |  0.00184514  |
| T1         | osm_major_road_ratio |      8.92484  |   1.38843   |  1.4495    |  0.00189936  |  0.000633118 |
| T1         | junction_frequency   |      3.01787  |   0.482889  |  0.490139  |  0.000660587 |  0.000220196 |
| T2         | population_density   |    -18.6145   |  -9.23942   | -8.34999   | -0.0126394   | -0.00157993  |
| T2         | elderly_ratio        |     12.8757   |   5.433     |  5.77571   |  0.00743229  |  0.000929036 |
| T2         | children_ratio       |     19.2156   |   7.88429   |  8.61961   |  0.0107856   |  0.0013482   |
| T2         | osm_road_density     |     29.0311   |  11.4334    | 13.0226    |  0.0156408   |  0.0019551   |
| T2         | osm_major_road_ratio |      7.1389   |   3.09319   |  3.20233   |  0.00423145  |  0.000528931 |
| T2         | junction_frequency   |      3.68752  |   1.62436   |  1.65413   |  0.0022221   |  0.000277763 |
| T3         | population_density   |    -21.4249   |  -3.52102   | -3.12869   | -0.00481672  | -0.00240836  |
| T3         | elderly_ratio        |     17.239    |   2.32254   |  2.51742   |  0.00317721  |  0.0015886   |
| T3         | children_ratio       |     26.8893   |   3.47765   |  3.92667   |  0.00475738  |  0.00237869  |
| T3         | osm_road_density     |     35.1282   |   4.39631   |  5.1298    |  0.0060141   |  0.00300705  |
| T3         | osm_major_road_ratio |      9.53619  |   1.33012   |  1.39258   |  0.00181959  |  0.000909793 |
| T3         | junction_frequency   |      3.74544  |   0.536956  |  0.54695   |  0.00073455  |  0.000367275 |
| T4         | population_density   |    -19.3233   |  -2.62655   | -2.36371   | -0.0035931   | -0.0011977   |
| T4         | elderly_ratio        |      5.58996  |   0.665361  |  0.683789  |  0.000910206 |  0.000303402 |
| T4         | children_ratio       |     19.153    |   2.14359   |  2.34288   |  0.00293241  |  0.00097747  |
| T4         | osm_road_density     |     29.7752   |   3.18819   |  3.64224   |  0.00436141  |  0.0014538   |
| T4         | osm_major_road_ratio |      4.55663  |   0.545062  |  0.557388  |  0.000745638 |  0.000248546 |
| T4         | junction_frequency   |      1.51396  |   0.183807  |  0.185195  |  0.000251446 |  8.38152e-05 |
| T5         | population_density   |    -15.1918   |  -1.48662   | -1.37059   | -0.00203367  | -0.000254209 |
| T5         | elderly_ratio        |     18.2483   |   1.51222   |  1.64635   |  0.0020687   |  0.000258588 |
| T5         | children_ratio       |     11.6848   |   0.997014  |  1.05419   |  0.0013639   |  0.000170488 |
| T5         | osm_road_density     |     29.5082   |   2.33284   |  2.66221   |  0.00319129  |  0.000398912 |
| T5         | osm_major_road_ratio |     12.7244   |   1.08061   |  1.14799   |  0.00147827  |  0.000184783 |
| T5         | junction_frequency   |      0.638661 |   0.0574363 |  0.0576195 |  7.85722e-05 |  9.82153e-06 |

完整T5：晨間06–09、日間09–17、晚峰17–19、晚間19–22、深夜22–06，左閉右開、跨午夜仍屬原事故發生日曆日；不覆寫A8的07–09。五時段時長3/8/2/3/8小時，pooled731日。T5總件數44,212；位置未知15只從TL10排除，時段差依序1/9/1/3/1件，逐里／年度差皆保存。

RD五時段CMR均正，最大晚峰1.351282；日間基準20,455件，精確FD及局部AME較大，不能只依百分比選『最重要』時段。每觀測小時另標準化，仍不是車流暴露率。JF主要T1–T3約3–3.75%、深夜僅約.64%；MR深夜約12.72%較大，卻不等於最大額外件數。

高齡比晨間count CMR.911787，其餘四時段皆正；日間1.128757支持『較高日間數量』的有限描述。原晚峰fraction AME−1.127261pp，這次count CMR1.172390、count-derived share+1.051216pp，不能說全部一致。幼年比五count皆正，但組成可含負向。原fraction未加JF及自由logA，差異同時涉及目標與規格，不能全部歸因比例／count。人口環境不等於當事人年齡或居住地。

| category   | variable             |   count_CMR |   count_AME |   old_fractional_AME_pp |   count_derived_share_AME_pp | specification_difference                                                                                              |   new_fraction_fits |   formal_p |
|:-----------|:---------------------|------------:|------------:|------------------------:|-----------------------------:|:----------------------------------------------------------------------------------------------------------------------|--------------------:|-----------:|
| T1         | population_density   |    0.810299 |   -3.41637  |             -0.35902    |                  -0.0198861  | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T2         | population_density   |    0.813855 |   -9.23942  |              0.685523   |                   0.147009   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T3         | population_density   |    0.785751 |   -3.52102  |             -0.529347   |                  -0.462434   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T4         | population_density   |    0.806767 |   -2.62655  |             -0.0464259  |                  -0.0712584  | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T5         | population_density   |    0.848082 |   -1.48662  |              0.24927    |                   0.40657    | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T1         | elderly_ratio        |    0.911787 |   -1.49985  |             -3.15763    |                  -2.99517    | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T2         | elderly_ratio        |    1.12876  |    5.433    |              4.66871    |                   1.61112    | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T3         | elderly_ratio        |    1.17239  |    2.32254  |             -1.12726    |                   1.05122    | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T4         | elderly_ratio        |    1.0559   |    0.665361 |             -0.695782   |                  -0.410093   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T5         | elderly_ratio        |    1.18248  |    1.51222  |              0.31196    |                   0.74293    | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T1         | children_ratio       |    1.1699   |    2.54861  |             -0.333859   |                  -0.313411   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T2         | children_ratio       |    1.19216  |    7.88429  |              0.0114475  |                   0.00888267 | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T3         | children_ratio       |    1.26889  |    3.47765  |              0.507905   |                   0.904891   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T4         | children_ratio       |    1.19153  |    2.14359  |              0.57226    |                  -0.00388353 | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T5         | children_ratio       |    1.11685  |    0.997014 |             -0.757753   |                  -0.596478   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T1         | osm_road_density     |    1.28293  |    4.04638  |              0.00118141 |                  -0.210417   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T2         | osm_road_density     |    1.29031  |   11.4334   |             -0.75087    |                  -0.317929   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T3         | osm_road_density     |    1.35128  |    4.39631  |              0.660612   |                   0.569838   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T4         | osm_road_density     |    1.29775  |    3.18819  |              0.301224   |                  -0.0133613  | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T5         | osm_road_density     |    1.29508  |    2.33284  |             -0.212147   |                  -0.028131   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T1         | osm_major_road_ratio |    1.08925  |    1.38843  |              0.088481   |                   0.149922   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T2         | osm_major_road_ratio |    1.07139  |    3.09319  |             -0.750657   |                  -0.353635   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T3         | osm_major_road_ratio |    1.09536  |    1.33012  |              0.209126   |                   0.21117    | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T4         | osm_major_road_ratio |    1.04557  |    0.545062 |             -0.177746   |                  -0.404934   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |
| T5         | osm_major_road_ratio |    1.12724  |    1.08061  |              0.630796   |                   0.397476   | Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ |                   0 |        nan |

平日523日34,488件、週末208日9,724件；全市平均65.9426／46.75件每日。週末僅六日，不是完整假日。WD2固定logD offset與類別截距可互換，只是數學重表達，未當額外穩健性。

| category   | variable             |      CMR |     AME_day |      FD_day |   days |   outcome_mean |   fitted_mean |
|:-----------|:---------------------|---------:|------------:|------------:|-------:|---------------:|--------------:|
| WD         | population_density   | 0.801844 | -0.031936   | -0.0286555  |    523 |        75.6316 |       75.6316 |
| WD         | elderly_ratio        | 1.08437  |  0.0117136  |  0.0122011  |    523 |        75.6316 |       75.6316 |
| WD         | children_ratio       | 1.20702  |  0.0272095  |  0.0299377  |    523 |        75.6316 |       75.6316 |
| WD         | osm_road_density     | 1.31073  |  0.0391297  |  0.0449352  |    523 |        75.6316 |       75.6316 |
| WD         | osm_major_road_ratio | 1.0793   |  0.0110351  |  0.0114671  |    523 |        75.6316 |       75.6316 |
| WD         | junction_frequency   | 1.03458  |  0.00491557 |  0.00500007 |    523 |        75.6316 |       75.6316 |
| WE         | population_density   | 0.845709 | -0.0171806  | -0.0158182  |    208 |        21.3246 |       21.3246 |
| WE         | elderly_ratio        | 1.11313  |  0.0109882  |  0.0115987  |    208 |        21.3246 |       21.3246 |
| WE         | children_ratio       | 1.1424   |  0.0136492  |  0.0145995  |    208 |        21.3246 |       21.3246 |
| WE         | osm_road_density     | 1.26139  |  0.0238071  |  0.0267982  |    208 |        21.3246 |       21.3246 |
| WE         | osm_major_road_ratio | 1.08322  |  0.00819544 |  0.00853191 |    208 |        21.3246 |       21.3246 |
| WE         | junction_frequency   | 1.01443  |  0.00146881 |  0.00147939 |    208 |        21.3246 |       21.3246 |

每日AME為等里每日觀測件數導數；不識別通勤／休閒旅次目的，未做平週末×時段×位置三重研究。

## D. Unit7.5 — Joint Spatiotemporal Accident Burden

完整十類44197件，每規格190參數，十個19參數區塊；仍為456里。所有pooled／JU／兩年度正事故數至少2q、positive-y rank19、無全零FE，保留完整分類，沒有事後合併。最小正事故里數與零比例詳稀疏表；操作閘門不替代估計曲率或推論資格。

### Matrix RD

| time_class   |       I |       O |
|:-------------|--------:|--------:|
| T1           | 1.30423 | 1.2563  |
| T2           | 1.29044 | 1.2944  |
| T3           | 1.39027 | 1.30427 |
| T4           | 1.31058 | 1.27841 |
| T5           | 1.33115 | 1.23935 |

### Matrix MR

| time_class   |       I |       O |
|:-------------|--------:|--------:|
| T1           | 1.06431 | 1.12076 |
| T2           | 1.07186 | 1.0676  |
| T3           | 1.07409 | 1.12223 |
| T4           | 1.04443 | 1.04635 |
| T5           | 1.11211 | 1.15153 |

### Matrix JF

| time_class   |       I |        O |
|:-------------|--------:|---------:|
| T1           | 1.04177 | 1.00895  |
| T2           | 1.04828 | 1.01778  |
| T3           | 1.05411 | 1.01449  |
| T4           | 1.02999 | 0.991162 |
| T5           | 1.01654 | 0.987707 |

完整CMR百分比、AME、精確FD、日／小時單位及全部人口控制另完整CSV。

| category   | variable             |      CMR |   AME_count |   FD_count |      AME_day |     AME_hour |
|:-----------|:---------------------|---------:|------------:|-----------:|-------------:|-------------:|
| T1-I       | population_density   | 0.821483 |  -1.94876   | -1.76912   | -0.00266588  | -0.000888627 |
| T1-I       | elderly_ratio        | 0.838393 |  -1.74684   | -1.60154   | -0.00238966  | -0.000796553 |
| T1-I       | children_ratio       | 1.14382  |   1.33169   |  1.42531   |  0.00182173  |  0.000607245 |
| T1-I       | osm_road_density     | 1.30423  |   2.63221   |  3.0149    |  0.00360084  |  0.00120028  |
| T1-I       | osm_major_road_ratio | 1.06431  |   0.61765   |  0.637303  |  0.000844938 |  0.000281646 |
| T1-I       | junction_frequency   | 1.04177  |   0.405508  |  0.413918  |  0.00055473  |  0.00018491  |
| T1-O       | population_density   | 0.784152 |  -1.5389    | -1.36609   | -0.0021052   | -0.000701732 |
| T1-O       | elderly_ratio        | 1.01595  |   0.10012   |  0.100917  |  0.000136964 |  4.56546e-05 |
| T1-O       | children_ratio       | 1.20045  |   1.15629   |  1.26865   |  0.00158179  |  0.000527264 |
| T1-O       | osm_road_density     | 1.2563   |   1.44408   |  1.6221    |  0.00197548  |  0.000658494 |
| T1-O       | osm_major_road_ratio | 1.12076  |   0.721528  |  0.764265  |  0.000987043 |  0.000329014 |
| T1-O       | junction_frequency   | 1.00895  |   0.0563953 |  0.0566473 |  7.71482e-05 |  2.57161e-05 |
| T2-I       | population_density   | 0.819524 |  -5.44543   | -4.93776   | -0.00744929  | -0.000931161 |
| T2-I       | elderly_ratio        | 1.06824  |   1.806     |  1.86694   |  0.00247059  |  0.000308823 |
| T2-I       | children_ratio       | 1.18317  |   4.60185   |  5.01151   |  0.00629528  |  0.00078691  |
| T2-I       | osm_road_density     | 1.29044  |   6.97615   |  7.94621   |  0.0095433   |  0.00119291  |
| T2-I       | osm_major_road_ratio | 1.07186  |   1.89852   |  1.96594   |  0.00259715  |  0.000324644 |
| T2-I       | junction_frequency   | 1.04828  |   1.29013   |  1.32103   |  0.00176488  |  0.00022061  |
| T2-O       | population_density   | 0.797135 |  -3.96283   | -3.54569   | -0.00542111  | -0.000677639 |
| T2-O       | elderly_ratio        | 1.20761  |   3.29712   |  3.62862   |  0.00451042  |  0.000563802 |
| T2-O       | children_ratio       | 1.19789  |   3.1558    |  3.45865   |  0.0043171   |  0.000539638 |
| T2-O       | osm_road_density     | 1.2944   |   4.51019   |  5.14557   |  0.00616989  |  0.000771236 |
| T2-O       | osm_major_road_ratio | 1.0676   |   1.14327   |  1.18149   |  0.00156398  |  0.000195498 |
| T2-O       | junction_frequency   | 1.01778  |   0.308081  |  0.310812  |  0.000421451 |  5.26814e-05 |
| T3-I       | population_density   | 0.768068 |  -2.23312   | -1.96278   | -0.00305488  | -0.00152744  |
| T3-I       | elderly_ratio        | 1.07248  |   0.592129  |  0.613336  |  0.000810026 |  0.000405013 |
| T3-I       | children_ratio       | 1.21342  |   1.63702   |  1.80607   |  0.00223942  |  0.00111971  |
| T3-I       | osm_road_density     | 1.39027  |   2.78846   |  3.30275   |  0.00381458  |  0.00190729  |
| T3-I       | osm_major_road_ratio | 1.07409  |   0.604832  |  0.62697   |  0.000827404 |  0.000413702 |
| T3-I       | junction_frequency   | 1.05411  |   0.445942  |  0.4579    |  0.000610043 |  0.000305022 |
| T3-O       | population_density   | 0.806672 |  -1.31871   | -1.18668   | -0.00180398  | -0.000901991 |
| T3-O       | elderly_ratio        | 1.30018  |   1.61126   |  1.84252   |  0.00220419  |  0.00110209  |
| T3-O       | children_ratio       | 1.34304  |   1.81038   |  2.10566   |  0.00247658  |  0.00123829  |
| T3-O       | osm_road_density     | 1.30427  |   1.63058   |  1.86768   |  0.00223061  |  0.00111531  |
| T3-O       | osm_major_road_ratio | 1.12223  |   0.707858  |  0.750288  |  0.000968341 |  0.000484171 |
| T3-O       | junction_frequency   | 1.01449  |   0.0883288 |  0.0889673 |  0.000120833 |  6.04164e-05 |
| T4-I       | population_density   | 0.825838 |  -1.43434   | -1.30545   | -0.00196215  | -0.000654052 |
| T4-I       | elderly_ratio        | 0.976907 |  -0.175128  | -0.173098  | -0.000239573 | -7.98578e-05 |
| T4-I       | children_ratio       | 1.20254  |   1.38247   |  1.51817   |  0.0018912   |  0.000630399 |
| T4-I       | osm_road_density     | 1.31058  |   2.02736   |  2.32802   |  0.0027734   |  0.000924468 |
| T4-I       | osm_major_road_ratio | 1.04443  |   0.325816  |  0.333001  |  0.000445713 |  0.000148571 |
| T4-I       | junction_frequency   | 1.02999  |   0.221519  |  0.224824  |  0.000303035 |  0.000101012 |
| T4-O       | population_density   | 0.773938 |  -1.21219   | -1.06933   | -0.00165827  | -0.000552756 |
| T4-O       | elderly_ratio        | 1.17608  |   0.767173  |  0.832889  |  0.00104948  |  0.000349828 |
| T4-O       | children_ratio       | 1.15718  |   0.690561  |  0.743513  |  0.00094468  |  0.000314893 |
| T4-O       | osm_road_density     | 1.27841  |   1.16184   |  1.31696   |  0.00158939  |  0.000529796 |
| T4-O       | osm_major_road_ratio | 1.04635  |   0.214325  |  0.219254  |  0.000293194 |  9.77312e-05 |
| T4-O       | junction_frequency   | 0.991162 |  -0.0419916 | -0.0418057 | -5.7444e-05  | -1.9148e-05  |
| T5-I       | population_density   | 0.82933  |  -1.07809   | -0.983221  | -0.00147481  | -0.000184351 |
| T5-I       | elderly_ratio        | 1.09384  |   0.516737  |  0.54062   |  0.00070689  |  8.83613e-05 |
| T5-I       | children_ratio       | 1.13133  |   0.710883  |  0.756605  |  0.000972481 |  0.00012156  |
| T5-I       | osm_road_density     | 1.33115  |   1.64788   |  1.90774   |  0.00225428  |  0.000281785 |
| T5-I       | osm_major_road_ratio | 1.11211  |   0.612165  |  0.645873  |  0.000837435 |  0.000104679 |
| T5-I       | junction_frequency   | 1.01654  |   0.0945273 |  0.095307  |  0.000129312 |  1.6164e-05  |
| T5-O       | population_density   | 0.863293 |  -0.479043  | -0.445497  | -0.000655325 | -8.19157e-05 |
| T5-O       | elderly_ratio        | 1.3091   |   0.877705  |  1.00727   |  0.00120069  |  0.000150086 |
| T5-O       | children_ratio       | 1.08088  |   0.253441  |  0.263557  |  0.000346704 |  4.33381e-05 |
| T5-O       | osm_road_density     | 1.23935  |   0.699285  |  0.779981  |  0.000956614 |  0.000119577 |
| T5-O       | osm_major_road_ratio | 1.15153  |   0.459783  |  0.493799  |  0.000628978 |  7.86223e-05 |
| T5-O       | junction_frequency   | 0.987707 |  -0.0403096 | -0.0400614 | -5.51431e-05 | -6.89289e-06 |

| time_class   | variable             |   I_CMR |    O_CMR |        R |     I_AME |      O_AME |     I_FD |       O_FD |
|:-------------|:---------------------|--------:|---------:|---------:|----------:|-----------:|---------:|-----------:|
| T1           | osm_road_density     | 1.30423 | 1.2563   | 1.03815  | 2.63221   |  1.44408   | 3.0149   |  1.6221    |
| T1           | osm_major_road_ratio | 1.06431 | 1.12076  | 0.949634 | 0.61765   |  0.721528  | 0.637303 |  0.764265  |
| T1           | junction_frequency   | 1.04177 | 1.00895  | 1.03253  | 0.405508  |  0.0563953 | 0.413918 |  0.0566473 |
| T2           | osm_road_density     | 1.29044 | 1.2944   | 0.996936 | 6.97615   |  4.51019   | 7.94621  |  5.14557   |
| T2           | osm_major_road_ratio | 1.07186 | 1.0676   | 1.00399  | 1.89852   |  1.14327   | 1.96594  |  1.18149   |
| T2           | junction_frequency   | 1.04828 | 1.01778  | 1.02997  | 1.29013   |  0.308081  | 1.32103  |  0.310812  |
| T3           | osm_road_density     | 1.39027 | 1.30427  | 1.06594  | 2.78846   |  1.63058   | 3.30275  |  1.86768   |
| T3           | osm_major_road_ratio | 1.07409 | 1.12223  | 0.957097 | 0.604832  |  0.707858  | 0.62697  |  0.750288  |
| T3           | junction_frequency   | 1.05411 | 1.01449  | 1.03905  | 0.445942  |  0.0883288 | 0.4579   |  0.0889673 |
| T4           | osm_road_density     | 1.31058 | 1.27841  | 1.02517  | 2.02736   |  1.16184   | 2.32802  |  1.31696   |
| T4           | osm_major_road_ratio | 1.04443 | 1.04635  | 0.99816  | 0.325816  |  0.214325  | 0.333001 |  0.219254  |
| T4           | junction_frequency   | 1.02999 | 0.991162 | 1.03918  | 0.221519  | -0.0419916 | 0.224824 | -0.0418057 |
| T5           | osm_road_density     | 1.33115 | 1.23935  | 1.07407  | 1.64788   |  0.699285  | 1.90774  |  0.779981  |
| T5           | osm_major_road_ratio | 1.11211 | 1.15153  | 0.96577  | 0.612165  |  0.459783  | 0.645873 |  0.493799  |
| T5           | junction_frequency   | 1.01654 | 0.987707 | 1.0292   | 0.0945273 | -0.0403096 | 0.095307 | -0.0400614 |

R=exp(θI−θO)，只表示相同展示增量下路口／非路口條件數量比倍率，不是正式係數差異檢定。RD晚峰I1.390271/O1.304273、深夜I1.331149/O1.239348；相對I較大不等於最大絕對負擔，日間I FD7.946207、O5.145570件較大。

JF路口五時段皆正（1.016544–1.054108），非路口晚間.991162、深夜.987707略負；絕對AME只有−.041992／−.040310件每里兩年，不能過度解讀。131支持里JF P25→P75，日間I標準化FD+4.088344件，晚間及深夜O−.132527／−.123959件；只適用原131里，沒有工程介入解釋。

模型導出四種分母：joint mu_tl/sumall、time margin、I|T、T|I均保存，完整p範圍0–1／sum1、解析梯度sum0及有限差分另獨立核對。它們是條件count均值之比，非直接估計的fraction期望。

| variable             |   increment |   equal_village_count_share |   fractional_mean |   joint_share_AME_pp |   fractional_AME_pp |   joint_share_FD_pp |   equal_village_total_finite_CMR |   aggregate_total_finite_CMR | not_average_component_CMR   | not_single_total_PPML_coefficient   |   formal_p |
|:---------------------|------------:|----------------------------:|------------------:|---------------------:|--------------------:|--------------------:|---------------------------------:|-----------------------------:|:----------------------------|:------------------------------------|-----------:|
| population_density   |    10000    |                    0.619453 |          0.611319 |             0.441924 |           0.696755  |            0.438888 |                         0.808719 |                     0.808388 | True                        | True                                |        nan |
| elderly_ratio        |        0.1  |                    0.619453 |          0.611319 |            -3.68509  |          -2.05998   |           -3.72142  |                         1.08721  |                     1.08933  | True                        | True                                |        nan |
| children_ratio       |        0.05 |                    0.619453 |          0.611319 |            -0.51203  |           0.371844  |           -0.543941 |                         1.18877  |                     1.1894   | True                        | True                                |        nan |
| osm_road_density     |        5    |                    0.619453 |          0.611319 |             0.532799 |           1.61516   |            0.535673 |                         1.30151  |                     1.3016   | True                        | True                                |        nan |
| osm_major_road_ratio |        0.1  |                    0.619453 |          0.611319 |            -0.382171 |           0.0885505 |           -0.391073 |                         1.07822  |                     1.0786   | True                        | True                                |        nan |
| junction_frequency   |        1    |                    0.619453 |          0.611319 |             0.740325 |           1.65148   |            0.737455 |                         1.03015  |                     1.02979  | True                        | True                                |        nan |

跨層級逐里差、絕對／相對差及各比較差最大的10里保存，僅作診斷，不是提前選定地理案例。

| comparison      |   joint_city_sum |   reference_city_sum |   city_difference |   city_relative_difference |   maximum_abs_village_difference |   village_difference_RMSE | not_forced_additive   |
|:----------------|-----------------:|---------------------:|------------------:|---------------------------:|---------------------------------:|--------------------------:|:----------------------|
| valid_location  |            44197 |                44197 |       6.47228e-08 |                1.46442e-12 |                         8.14943  |                  1.11332  | True                  |
| intersection    |            26899 |                26899 |      -4.07875e-08 |               -1.51632e-12 |                         1.39544  |                  0.198362 | True                  |
| nonintersection |            17298 |                17298 |       6.20022e-08 |                3.58436e-12 |                         1.19849  |                  0.162835 | True                  |
| T1              |             7405 |                 7406 |      -1           |               -0.000135026 |                         1.96176  |                  0.251926 | True                  |
| T2              |            20446 |                20455 |      -9           |               -0.00043999  |                         3.66215  |                  0.489483 | True                  |
| T3              |             6658 |                 6659 |      -1           |               -0.000150173 |                         1.41004  |                  0.200544 | True                  |
| T4              |             5575 |                 5578 |      -3           |               -0.000537827 |                         0.816944 |                  0.138304 | True                  |
| T5              |             4113 |                 4114 |      -1           |               -0.000243072 |                         1.95614  |                  0.213184 | True                  |

全市位置邊際差接近0源自截距score校準，不等於逐里閉合；聯合加總相對獨立V模型最大差8.149430件。TL10時間邊際對T5差共15件，還有不同類別投影造成的逐里差。未重分配預測以強迫相等。加總finite CMR由每里原mu加權exp(theta)，分等里平均倍率與全體預測數加權倍率，沒有直接平均類別CMR冒充單一總量係數。

## E. Robustness and Counterevidence

| variable             | category   |   pooled_J |   pooled_JU |    Y2024 |    Y2025 | all_same_direction   |   minimum_CMR |   maximum_CMR | all_numeric_qualified   | interpretation                                                          |
|:---------------------|:-----------|-----------:|------------:|---------:|---------:|:---------------------|--------------:|--------------:|:------------------------|:------------------------------------------------------------------------|
| osm_road_density     | T1-I       |   1.30423  |     1.29561 | 1.32141  | 1.28702  | True                 |      1.28702  |       1.32141 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T1-O       |   1.2563   |     1.2421  | 1.25981  | 1.25459  | True                 |      1.2421   |       1.25981 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T2-I       |   1.29044  |     1.28417 | 1.27508  | 1.30633  | True                 |      1.27508  |       1.30633 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T2-O       |   1.2944   |     1.28048 | 1.32669  | 1.26489  | True                 |      1.26489  |       1.32669 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T3-I       |   1.39027  |     1.38229 | 1.37301  | 1.40683  | True                 |      1.37301  |       1.40683 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T3-O       |   1.30427  |     1.29323 | 1.29511  | 1.31344  | True                 |      1.29323  |       1.31344 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T4-I       |   1.31058  |     1.30305 | 1.33999  | 1.28162  | True                 |      1.28162  |       1.33999 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T4-O       |   1.27841  |     1.26778 | 1.27205  | 1.28386  | True                 |      1.26778  |       1.28386 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T5-I       |   1.33115  |     1.32365 | 1.36315  | 1.3017   | True                 |      1.3017   |       1.36315 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_road_density     | T5-O       |   1.23935  |     1.22983 | 1.22787  | 1.2588   | True                 |      1.22787  |       1.2588  | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T1-I       |   1.06431  |     1.08635 | 1.06188  | 1.06733  | True                 |      1.06188  |       1.08635 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T1-O       |   1.12076  |     1.16971 | 1.08514  | 1.15709  | True                 |      1.08514  |       1.16971 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T2-I       |   1.07186  |     1.08432 | 1.08445  | 1.05921  | True                 |      1.05921  |       1.08445 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T2-O       |   1.0676   |     1.10451 | 1.06298  | 1.07146  | True                 |      1.06298  |       1.10451 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T3-I       |   1.07409  |     1.09126 | 1.09272  | 1.05666  | True                 |      1.05666  |       1.09272 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T3-O       |   1.12223  |     1.15532 | 1.15373  | 1.09194  | True                 |      1.09194  |       1.15532 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T4-I       |   1.04443  |     1.06133 | 1.02509  | 1.06442  | True                 |      1.02509  |       1.06442 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T4-O       |   1.04635  |     1.07839 | 1.02458  | 1.07105  | True                 |      1.02458  |       1.07839 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T5-I       |   1.11211  |     1.13041 | 1.10488  | 1.11844  | True                 |      1.10488  |       1.13041 | True                    | Direction agreement is not policy importance or inference qualification |
| osm_major_road_ratio | T5-O       |   1.15153  |     1.18365 | 1.13516  | 1.16453  | True                 |      1.13516  |       1.18365 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T1-I       |   1.04177  |     1.06708 | 1.04611  | 1.03767  | True                 |      1.03767  |       1.06708 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T1-O       |   1.00895  |     1.05799 | 0.97549  | 1.04323  | False                |      0.97549  |       1.05799 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T2-I       |   1.04828  |     1.06349 | 1.04352  | 1.05304  | True                 |      1.04352  |       1.06349 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T2-O       |   1.01778  |     1.05745 | 1.01866  | 1.01694  | True                 |      1.01694  |       1.05745 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T3-I       |   1.05411  |     1.07352 | 1.05108  | 1.05727  | True                 |      1.05108  |       1.07352 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T3-O       |   1.01449  |     1.04748 | 1.03024  | 0.998673 | False                |      0.998673 |       1.04748 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T4-I       |   1.02999  |     1.0496  | 1.02199  | 1.038    | True                 |      1.02199  |       1.0496  | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T4-O       |   0.991162 |     1.02412 | 0.963828 | 1.02107  | False                |      0.963828 |       1.02412 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T5-I       |   1.01654  |     1.03512 | 1.03174  | 1.00196  | True                 |      1.00196  |       1.03512 | True                    | Direction agreement is not policy importance or inference qualification |
| junction_frequency   | T5-O       |   0.987707 |     1.01832 | 0.958353 | 1.01952  | False                |      0.958353 |       1.01952 | True                    | Direction agreement is not policy importance or inference qualification |

RD及MR十格在J/JU／兩年度皆正，不代表正式穩定性或獨立驗證。JF非路口T1、T3、T4、T5至少有定義或年度方向不一致；JU下十格皆正。T1-O從2024 .975490到2025 1.043231；T3-O 1.030240→.998673；T4-O .963828→1.021068；T5-O .958353→1.019522。保留反證，不挑較有利Node定義。

原非路口刪北投反向、原MR fraction僅7/12刪區同向及J/JU幅度敏感均保留，本次未新增LODO。2024為366日、2025為365日；count模型都456里，零值保留，年度AME／FD以每日或每小時標準化後比較；原年度人口、固定道路快照不能當道路變化。沒有模型數值不合格，沒有受阻類別或額外修復；正式推論仍不合格。

## F. Research Interpretation

1. RD主要伴隨普遍較高的事故負擔，並有晚峰相對較大／日間絕對較大的描述輪廓，不能稱已證明統計異質性。
2. JF在路口有較清楚的時間與位置補充，非路口的近零、負向與定義／年度轉向限制其普遍性。
3. MR可保留功能組成描述，深夜相對值較大；原fraction／地理反證限制單向故事。
4. Count研究增加了比例的解讀深度：比例變化不能直接推出件數增減，conditional mean ratio與fraction期望也不同。
5. 核心保留RD的普遍負擔、時間尺度、JF路口補充及全部反證。
6. 年齡與平日週末為補充；近零非路口／每事故受傷、碰撞研究降優先，不擴張為個人年齡風險。
7. 建議結束主要實證模型擴充，先整合證據；7.6／7.7只提出有限方案，不無限搜尋新分類、模型或推論方法。

## G. Poster Candidates

| id   | question                       | actual                                                                | meaning                                                      | limits                                             | models                      | robustness                | figures         | future_inference                         | merge_with_Batch1   | Finding_approved   |
|:-----|:-------------------------------|:----------------------------------------------------------------------|:-------------------------------------------------------------|:---------------------------------------------------|:----------------------------|:--------------------------|:----------------|:-----------------------------------------|:--------------------|:-------------------|
| P05  | RD是否普遍伴隨事故負擔？       | 五時段CMR1.282925–1.351282；TL10皆正                                  | 道路量為核心；相對與絕對排序有別                             | 非交通風險／因果；展示增量固定                     | M74-01;M75-01               | JU/2024/2025完整十格      | F03,F07,F10,F17 | 完整RD時間負擔及有限位置對比             | P02                 | False              |
| P06  | 道路功能與時間／位置有何差異？ | MR深夜I/O CMR1.112112/1.151529                                        | 道路功能保留補充；深夜百分比不等於最大件數                   | 原MR fraction僅7/12刪區同向；非正式異質性檢定      | M74-01;M75-01               | JU與年度全列              | F04,F11,F13,F14 | 少量研究導向跨類別對比                   | P01/P03             | False              |
| P07  | JF提供哪些位置資訊與反證？     | JF路口1.016544–1.054108；晚間/深夜O為.991162/.987707                  | 重要補充，不能取代RD或單向非路口故事                         | JU使O皆正；四O年度或測量方向轉；原北投刪區反證保持 | M75-01..04;Batch1           | 全定義／年度矩陣與原LODO  | F12,F16,F17     | JF I/O與完整時空聯合限制資格             | P04                 | False              |
| P08  | 件數、組成及模型率如何區分？   | Batch1JF count-share AME.738713pp vsfraction1.651481pp，上限.796138pp | 條件數量比與fraction期望、模型規格不同；局部導數與精確FD分開 | 131支持里不能外推456；不強迫模型加總               | Batch1 I/O/fraction;M74;M75 | 解析及有限差分、原131支持 | F05,F07,F15     | 先明定estimand與有限對比，無資格仍可描述 | P03                 | False              |

|   block | title                          | candidates      | approved   |
|--------:|:-------------------------------|:----------------|:-----------|
|       1 | 道路量的普遍負擔與時間尺度     | P01/P02/P05     | False      |
|       2 | 功能與交會結構的位置補充及反證 | P03/P04/P06/P07 | False      |
|       3 | 件數與比例的不同估計目標       | P03/P08         | False      |
|       4 | 穩健性及未取得推論資格的界線   | P04/P07/P08     | False      |

八個候選合併為四個成果區塊提案；不核准Finding、不製作最終海報。

## H. Next Steps

7.6只提同區／人口控制近似、RD相近而JF／MR不同的X-only選擇規則，凍結tie-break與支持條件後才看Outcome；本次未選正式案例、未做案例地圖或敘事。7.7以全456里共同日期區塊、原731日充分統計同步重算各分母，須處理星期、季節與跨年制度；時間重抽樣不能消除永久空間異質性或OSM誤差。

| option   | benefit                                        |   method_tests_proposed |   MC_fit_budget_proposed |   bootstrap_draws_proposed | real_refit_budget                                                   | stop                                                           |
|:---------|:-----------------------------------------------|------------------------:|-------------------------:|---------------------------:|:--------------------------------------------------------------------|:---------------------------------------------------------------|
| 最小     | 核心反證審查及有限地理敏感度；無新正式推論承諾 |                       0 |                        0 |                          0 | 另議且事前凍結；不在本輪執行                                        | 資料／有限解或範圍不合格即停止受影響比較                       |
| 建議     | 前項＋少量N/T5或位置核心的時間bootstrap資格    |                       8 |                     2000 |                        499 | 先one-step對照完整重擬；若需每draw完整fit，依1/5/10區塊乘數另定預算 | 時間DGP/typeI/coverage或one-step精度未達事前門檻，正式量維持NA |
| 完整     | 多類聯合限制與更完整時間制度校準               |                      12 |                     5000 |                        999 | 須按optimizer block計算；不能把一次draw當一次模型工作               | 季節/跨年/共同衝擊及永久空間異質性適用未建立則停止推論搜尋     |

所列8/12人工方法、2000/5000 MC及499/999draw均為未授權提案，MC亦按實際optimizer區塊計費；若逐draw完整重擬，少量draw也可能乘5或10區塊，須另訂可負擔總量。先驗one-step與完整重擬精度，不能以近似抽樣冒稱完整bootstrap。若時序制度／校準／有限解不過，停止該推論，正式量維持NA；已有界描述仍可呈現。

## I. Verification

六研究規格、47獨立參數區塊與47真實optimizer；3小型人工fit、修復0、失敗0，未用額度不轉移。上限47＋6修復＝53真實calls、12人工；前序refit0、新MC0、bootstrap0、covariance搜尋0。總歷史真實嘗試由295加47至342，唯一有效模型由247加47至294；這不代表新增正式假說。原174及73模型、失敗紀錄、原11比較與Holm家族完整保護。

原DampedNewton helper及數值門檻SHA保持，每類用score infinity／456≤1e-7，不用4560稀釋；H特徵值、condition、theta及positive-y finite-solution支持另檢查。人工fit使用原X但人工整數反應，驗offset、零值及序列化；沒有新堆疊optimizer，目標可分離等價以算式核對，不用真實免費重擬除錯。

獨立Validator另以原事件Counter／Python日期與hour分類、逐列score／outer-product H、中心差分AME/FD/組成梯度、R／加總倍率及前序expected pins核對；實際斷言數、Notebook乾淨執行／圖數／SHA見最終清冊。ModeA只讀saved outputs，不為review重擬；FullModeB與跨機器未驗證。原CSV／ZIP／來源權利限制保持；無新外部來源、套件、環境／ACL／安全變更。

Git僅讀，起始main/HEAD/cached origin保持07e4c28cae14de444481a502b8728eb9a2b98352、stage空，原未提交6.5B及Batch1與本輪並存；cached ref不是即時push證據。PROJECT只更新兩現行列及本輪追加，還原後歷史bytes完全一致。三共同作者詹明翰／謝子詮／曾翊涵及DA／DE／PM預定職務保持；Codex協助實作與核對，不冒稱個別人工或教授／全組驗收。

## J. Final Student Decisions

待學生審查7.4／7.5與限制、是否驗收後將83%更新87%、四區塊海報整合、是否採有限7.6／7.7方案。正式題目不改、新Finding未核准。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Chapter 7 Batch 2 temporal and joint accident burden analysis`。

## K. STOP

**本批次保存交付即STOP。** 正式83%；87%只是驗收後建議。7.6–7.8、Chapter8／9未執行。


## 最終實際乾淨執行與獨立驗證

| path                                                                                        | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   fit_calls |   covariance_calls |   MC_calls |   bootstrap_draws | original_environment_ACL_security_changes   | Full_Mode_B_verified   |
|:--------------------------------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------:|-------------------:|-----------:|------------------:|:--------------------------------------------|:-----------------------|
| data/code/prepare_chapter7_temporal_joint_datasets.ipynb                                    | True           | DSSI Urban Crash |            6 |     0 |        0 |   4.65275 | 6e57621649b9e8869cba03c1c2e4d8210d718cd034f70b91253704dad972ee17 | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |
| data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb | True           | DSSI Urban Crash |            4 |     0 |        0 |   4.17773 | a2f3ddaf61f591e0e564624f601d3ed6b42c1c653c965aa9073d1da76c1f98ae | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_temporal_accident_burden.ipynb                                               | True           | DSSI Urban Crash |           20 |     7 |        0 |   3.32028 | 912cbccba112c85e2104cecb576ebefaee972c1fdf2cb41d42977d349e7b7c6e | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_joint_spatiotemporal_accident_burden.ipynb                                   | True           | DSSI Urban Crash |           27 |    11 |        0 |   3.29809 | 3b8a412574f2c86adfbe43da9aca9a8e9e0bf7f7fa1ff798f0eb1832446074c8 | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |

獨立核對93,509項斷言，另逐格比較原事件重建的9,000,072個日×里計數格，合計9,093,581項通過。保護5,704份起始檔及736筆Batch1歷史expected；PROJECT為唯一有紀錄例外，還原兩現行列及本輪追加後原bytes一致。47區塊score／H／CMR／AME／FD與所有組成參數梯度另以獨立式核對，沒有重叫生產求解器自證。

四份Notebook皆乾淨ModeA，18PNG、0error；review前後所有模型、人工結果及嘗試ledger的SHA完全一致，新增擬合0。19項純政策拒絕情境與5項無擬合invalid-block拒絕案例；其中score以456獨立區塊正規化，不容許用4560稀釋誤差。

資料producer初次有list括號語法錯誤，執行前即停止，修正後一次正式產出；數值模型未受影響。獨立Validator初次讀registry的`array`欄遇Pandas Series屬性同名衝突，改用明確key後通過；沒有因此重擬或改模型。Pandas round_trip／日期舊API的棄用提示保留，未升降套件。

ModeA為本機saved-output驗證，FullModeB／跨機器未完整驗證；原ZIP、資料權利與Windows kernel依賴保持。沒有新外部來源、原環境／ACL／安全變更。

|   number | criterion                         | status         | evidence                                                                                                                       | qualification                                                                             |
|---------:|:----------------------------------|:---------------|:-------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------|
|        1 | 正確接續 Batch 1 P17              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        2 | 正確記錄學生驗收                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        3 | 正式進度更新至83%                 | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        4 | 原 Chapter 6 成果完整保持         | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        5 | 原 Batch 1 成果完整保持           | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        6 | Count–Composition Bridge 完整核對 | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 原count-share AME.738713pp與fraction1.651481pp，局部界.796138pp；目標／規格不同，不重擬。 |
|        7 | 原131里共同支持區域完整保持       | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 原131里11區集合原樣；與456環境不同，不無條件外推。                                        |
|        8 | 前序模型重新擬合為0               | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        9 | T5 分類正確                       | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       10 | Weekday／Weekend 定義正確         | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       11 | 日曆日數正確                      | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       12 | 完整事故數加總正確                | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       13 | TL10 分類正確                     | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       14 | 時間與位置邊際加總正確            | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       15 | 未知位置事故獨立保留              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       16 | T5 與 TL10 分母差異完整揭露       | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       17 | 稀疏性診斷完整                    | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | pooled／annual及J/JU完整稀疏診斷；positiveN>=2q僅操作閘門，非推論充分條件。               |
|       18 | 設計矩陣及參數規模正確            | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | T5 95／WD2 38／TL10 190參數；區塊估計47次，不當47規格或4560獨立里。                       |
|       19 | 合法零值完整保持                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       20 | 分類縮減規則事前確定              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 完整分類均通過；唯一預定三時段／六聯合fallback未啟用，沒有結果導向改分類。                |
|       21 | 六項研究規格事前凍結              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       22 | 模型預算合法                      | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       23 | 人工方法驗證完整                  | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 3個小型人工PPML驗證，原求解器不改；無新堆疊optimizer，等價性以可分離算式核對。            |
|       24 | 各參數區塊數值資格完整            | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       25 | T5 計數模型完成或合法受阻         | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       26 | 平日週末模型完成或合法受阻        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       27 | TL10 主要模型完成或合法受阻       | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       28 | J+U 測量比較完成或合法受阻        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       29 | 2024年度反證完整                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       30 | 2025年度反證完整                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       31 | CMR 計算正確                      | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       32 | AME 與精確有限差分正確區分        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       33 | 日曆時間標準化正確                | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       34 | 跨類別相對關聯比較正確            | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | R=exp(θI−θO)為點估計比較，未做正式差異檢定。                                              |
|       35 | Count-derived composition 正確    | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 條件count均值之比，非直接fraction期望；四分母保持。                                       |
|       36 | 完整組成梯度加總限制正確          | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       37 | 不同模型加總差異完整保留          | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       38 | 相對及絕對事故負擔完整比較        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       39 | 原研究反證完整保留                | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 原北投／MR fraction反證保留；本次JF四非路口格定義或年度轉向，不宣稱完全穩健。             |
|       40 | 無未合格正式推論或因果宣稱        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 正式推論仍Blocked；此項Pass指正確保留NA並限制解讀，不代表取得推論資格。                   |
|       41 | 海報候選研究價值審查完成          | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 四新增候選整合為四區塊，未核准Finding或最終海報。                                         |
|       42 | Unit 7.6、7.7 交接完成            | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 只保存X-only案例規則及有限7.7成本／校準提案；沒有執行案例或bootstrap。                    |
|       43 | Notebook 乾淨執行                 | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       44 | 獨立驗證及 Manifest 完整          | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | ModeA獨立來源／數值／保護與seal完成；FullModeB及跨機器未驗證。                            |
|       45 | 未提前執行後續 Unit，Git 零寫入   | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |

45項為技術及限制處理矩陣；正式推論另為Blocked，學生／教授／全組驗收未自動核准。


正式Manifest SHA-256：`72754149f653e8a886120d7ca6ee00fe61ff79739da144f9fa250f08a24833d9`；489份逐檔bytes／SHA。Checkpoint P20，completed_pending_student_review；正式83%，STOP。
