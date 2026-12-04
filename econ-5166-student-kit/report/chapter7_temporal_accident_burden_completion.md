# C. Unit7.4 — Temporal Accident Burden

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



完整反證、解讀與交接見`report/chapter7_batch2_completion_report.md`；正式推論NA，技術學生驗收Pending，83%保持。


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
