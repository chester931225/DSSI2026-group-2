# D. Unit7.5 — Joint Spatiotemporal Accident Burden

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
