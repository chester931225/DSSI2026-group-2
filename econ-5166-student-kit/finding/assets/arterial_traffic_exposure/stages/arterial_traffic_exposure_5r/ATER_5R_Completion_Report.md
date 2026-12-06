# ATER-5R — Refined Case-based Traffic Activity and Accident Analysis

更新：2026-12-06T17:02:59.883828+08:00。只讀4R保存成果，獨立驗證另見JSON。事後探索，不新增模型／檢定或可靠歸屬。全里755件原母體不變。

## Case A：差額主要非附近，但不是已確認其他道路

|   radius_m | proximity_class     |   guangneng |   shuanglian |   signed_shuanglian_minus_guangneng |   full_village_difference |
|-----------:|:--------------------|------------:|-------------:|------------------------------------:|--------------------------:|
|         10 | ROAD_ONLY           |          14 |            9 |                                  -5 |                        78 |
|         10 | SURVEY_ONLY         |           0 |            0 |                                   0 |                        78 |
|         10 | BOTH                |           2 |            0 |                                  -2 |                        78 |
|         10 | NEITHER             |          59 |          144 |                                  85 |                        78 |
|         10 | UNKNOWN             |           0 |            0 |                                   0 |                        78 |
|         10 | NEAR_SELECTED_SCOPE |          16 |            9 |                                  -7 |                        78 |
|         20 | ROAD_ONLY           |          17 |           23 |                                   6 |                        78 |
|         20 | SURVEY_ONLY         |           0 |            0 |                                   0 |                        78 |
|         20 | BOTH                |           4 |            0 |                                  -4 |                        78 |
|         20 | NEITHER             |          54 |          130 |                                  76 |                        78 |
|         20 | UNKNOWN             |           0 |            0 |                                   0 |                        78 |
|         20 | NEAR_SELECTED_SCOPE |          21 |           23 |                                   2 |                        78 |
|         30 | ROAD_ONLY           |          18 |           28 |                                  10 |                        78 |
|         30 | SURVEY_ONLY         |           0 |            0 |                                   0 |                        78 |
|         30 | BOTH                |           5 |            0 |                                  -5 |                        78 |
|         30 | NEITHER             |          52 |          125 |                                  73 |                        78 |
|         30 | UNKNOWN             |           0 |            0 |                                   0 |                        78 |
|         30 | NEAR_SELECTED_SCOPE |          23 |           28 |                                   5 |                        78 |

三距離NEAR差為−7／+2／+5，NEITHER+85／+76／+73，各合78。範圍外09–17差42／36／33最大，完整帶符號T5及每千日曆觀測小時（731日乘原窗長）另表，不稱每千車輛小時率。第一當事人小型／機車／其他已知／未知及原I/O/U各自互斥分解，原位置路口不混調查端點。共享承德代理不控制全里交通，不解釋殘差因果。

## Case B：件數與尺度不同

| village_name   | metric                                     | window   |   radius_m |   endpoint_average_proxy |   N |   N_near |   P_near |    P_area |      SCI |
|:---------------|:-------------------------------------------|:---------|-----------:|-------------------------:|----:|---------:|---------:|----------:|---------:|
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 |                   9721   |   8 |        5 | 0.625    | 0.0785598 |  7.95572 |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 |                   9721   |   8 |        5 | 0.625    | 0.124929  |  5.00282 |
| 恆安里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 |                   9721   |   8 |        5 | 0.625    | 0.164749  |  3.79365 |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         10 |                   6037   |   3 |        2 | 0.666667 | 0.0381386 | 17.4801  |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         20 |                   6037   |   3 |        2 | 0.666667 | 0.0612643 | 10.8818  |
| 行仁里         | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         30 |                   6037   |   3 |        2 | 0.666667 | 0.082126  |  8.11761 |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 |                   1534.5 |   1 |        0 | 0        | 0.0785598 |  0       |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 |                   1534.5 |   1 |        1 | 1        | 0.124929  |  8.00452 |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 |                   1534.5 |   1 |        1 | 1        | 0.164749  |  6.06984 |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         10 |                    987.5 |   4 |        0 | 0        | 0.0381386 |  0       |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         20 |                    987.5 |   4 |        0 | 0        | 0.0612643 |  0       |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         30 |                    987.5 |   4 |        0 | 0        | 0.082126  |  0       |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 |                   2018   |   2 |        0 | 0        | 0.0785598 |  0       |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 |                   2018   |   2 |        1 | 0.5      | 0.124929  |  4.00226 |
| 恆安里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 |                   2018   |   2 |        2 | 1        | 0.164749  |  6.06984 |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         10 |                   1413.5 |   2 |        0 | 0        | 0.0381386 |  0       |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         20 |                   1413.5 |   2 |        0 | 0        | 0.0612643 |  0       |
| 行仁里         | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         30 |                   1413.5 |   2 |        0 | 0        | 0.082126  |  0       |

只限原三2025比較。晚峰機車附近5／2跨半徑一致，但N8／3、占比62.5%／66.7%，恆安搜索面積占比較大，SCI約7.956／17.480、5.003／10.882、3.794／8.118，方向與交通代理及原件數不同。早峰小型附近0/0→1/0→1/0，晚峰小型0/0→1/0→2/0，分母僅1/4及2/2，稀疏零不能強結論。恆安早峰另有未知車種事件，表內保留。全里全部車種AM4/15及PM11/5；相應第一當事人MC-PM8/3、SMALL-AM1/4、PM2/2，原反向背景不刪。W14非E0，6/26–6/12對6/12–6/12、方位未知、車種PARTIAL，非全年暴露。

## Case C1：件數、占比、SCI及年度不能互換

|   village_id | scope_key   |   radius_m | regime        |   original_subgroup_events |   incompatible_events |   N |   N_near |     A_m2 |   A_near_m2 |    P_near |    P_area |      SCI | qualification            | sparse_N_lt10   |   missing_reason | not_exposure_accident_rate   | date_caveat                                                             |
|-------------:|:------------|-----------:|:--------------|---------------------------:|----------------------:|----:|---------:|---------:|------------:|----------:|----------:|---------:|:-------------------------|:----------------|-----------------:|:-----------------------------|:------------------------------------------------------------------------|
|   6300300012 | MAIN        |         10 | ALL_2024_2025 |                         40 |                     0 |  40 |        7 |  97264.3 |     3474.11 | 0.175     | 0.0357183 | 4.89945  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         10 | YEAR_2024     |                         18 |                     0 |  18 |        1 |  97264.3 |     3474.11 | 0.0555556 | 0.0357183 | 1.55538  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         10 | YEAR_2025     |                         22 |                     0 |  22 |        6 |  97264.3 |     3474.11 | 0.272727  | 0.0357183 | 7.63551  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         20 | ALL_2024_2025 |                         40 |                     0 |  40 |        8 |  97264.3 |     6614.38 | 0.2       | 0.0680042 | 2.941    | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         20 | YEAR_2024     |                         18 |                     0 |  18 |        1 |  97264.3 |     6614.38 | 0.0555556 | 0.0680042 | 0.816943 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         20 | YEAR_2025     |                         22 |                     0 |  22 |        7 |  97264.3 |     6614.38 | 0.318182  | 0.0680042 | 4.67886  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         30 | ALL_2024_2025 |                         40 |                     0 |  40 |       10 |  97264.3 |     9779.93 | 0.25      | 0.10055   | 2.48632  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         30 | YEAR_2024     |                         18 |                     0 |  18 |        2 |  97264.3 |     9779.93 | 0.111111  | 0.10055   | 1.10503  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300012 | MAIN        |         30 | YEAR_2025     |                         22 |                     0 |  22 |        8 |  97264.3 |     9779.93 | 0.363636  | 0.10055   | 3.61647  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         10 | ALL_2024_2025 |                        102 |                     0 | 102 |       15 | 223005   |     3795.73 | 0.147059  | 0.0170208 | 8.63995  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         10 | YEAR_2024     |                         47 |                     0 |  47 |        7 | 223005   |     3795.73 | 0.148936  | 0.0170208 | 8.75025  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         10 | YEAR_2025     |                         55 |                     0 |  55 |        8 | 223005   |     3795.73 | 0.145455  | 0.0170208 | 8.5457   | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         20 | ALL_2024_2025 |                        102 |                     0 | 102 |       16 | 223005   |     6728.11 | 0.156863  | 0.0301702 | 5.19927  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         20 | YEAR_2024     |                         47 |                     0 |  47 |        8 | 223005   |     6728.11 | 0.170213  | 0.0301702 | 5.64176  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         20 | YEAR_2025     |                         55 |                     0 |  55 |        8 | 223005   |     6728.11 | 0.145455  | 0.0301702 | 4.82114  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         30 | ALL_2024_2025 |                        102 |                     0 | 102 |       16 | 223005   |     9812.47 | 0.156863  | 0.044001  | 3.56498  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         30 | YEAR_2024     |                         47 |                     0 |  47 |        8 | 223005   |     9812.47 | 0.170213  | 0.044001  | 3.86838  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |
|   6300300014 | MAIN        |         30 | YEAR_2025     |                         55 |                     0 |  55 |        8 | 223005   |     9812.47 | 0.145455  | 0.044001  | 3.30571  | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         | 2024 05-23 same-day unconfirmed synchronization;2025 06-25/09-09 76days |

兩年附近7/15、8/16、10/16，古莊件數較高；龍泉占比17.5%/20%/25%，高於古莊14.706%/15.686%/15.686%。但古莊面積占比小，兩年SCI較高。2024同日代理情境18/47、附近1/7、1/8、2/8；2025為22/55、6/8、7/8、8/8。30m占比2024龍泉11.1%低於古莊17.0%，2025則36.4%高於14.5%；2025 SCI亦隨半徑改方向。保留MR0/.308827、JF9.53983/6.81371等差與其他人口環境，不能歸因MR。2025端點相差76天，排除2025也改年度事故母體，不隔離日期效果。Mixed Evidence保留。

## Case D：全里近擬合不是完整局部解釋

|   village_id | scope_key   |   radius_m | regime        |   original_subgroup_events |   incompatible_events |   N |   N_near |   A_m2 |   A_near_m2 |   P_near |    P_area |      SCI | qualification            | sparse_N_lt10   |   missing_reason | not_exposure_accident_rate   |
|-------------:|:------------|-----------:|:--------------|---------------------------:|----------------------:|----:|---------:|-------:|------------:|---------:|----------:|---------:|:-------------------------|:----------------|-----------------:|:-----------------------------|
|   6300300041 | MAIN        |         10 | ALL_2024_2025 |                        172 |                     0 | 172 |       41 | 511169 |     13657.8 | 0.238372 | 0.0267187 |  8.92155 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         20 | ALL_2024_2025 |                        172 |                     0 | 172 |       50 | 511169 |     21862.3 | 0.290698 | 0.0427692 |  6.79689 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | MAIN        |         30 | ALL_2024_2025 |                        172 |                     0 | 172 |       56 | 511169 |     29987.6 | 0.325581 | 0.0586646 |  5.54988 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         10 | ALL_2024_2025 |                        172 |                     0 | 172 |       35 | 511169 |     10262.1 | 0.203488 | 0.0200758 | 10.136   | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         20 | ALL_2024_2025 |                        172 |                     0 | 172 |       45 | 511169 |     16908.8 | 0.261628 | 0.0330787 |  7.90925 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |
|   6300300041 | STRICT_D    |         30 | ALL_2024_2025 |                        172 |                     0 | 172 |       51 | 511169 |     23628.3 | 0.296512 | 0.046224  |  6.41466 | CONDITIONAL_AREA_ALIGNED | False           |              nan | True                         |

MAIN附近41/50/56，STRICT_D35/45/51，同172件不相加。原MAIN24觀測三配對、STRICT16兩配對，物理線702.259/513.837m；逐觀測同年同窗98不同判定列涉及15事故及18觀測，不能拿MAIN代替。Y172、mu172.071032、OFR.999587，龍門不是控制組、低風險里或樣本外驗證，與C1來源仍共享。

## 跨案例支持、反向與限制

| case_type   | qualification              | support                                                                                                      | counterevidence                                                                                                                              |
|:------------|:---------------------------|:-------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------|
| A           | OBSERVED_DESCRIPTIVE       | All-radius signed78 gap reproduced; NEITHER difference dominates under saved working coordinate scenarios    | Near gap changes sign across radii; NEITHER not certified other roads; does not explain causal residual                                      |
| B           | ILLUSTRATIVE_COMPATIBILITY | Actual three proxies and corresponding local first-party/year/clock counts preserved; inspect SCI separately | Whole-village AM counterpattern, sparse small-car events, unknown direction, PARTIAL vehicle and W14 dates; SCI can reverse count comparison |
| C1          | MIXED_EVIDENCE             | Different environment with exact shared traffic source; counts and shares/year regimes explicit              | Count/share/SCI and yearly directions differ; 76days and other environments unresolved; no full exposure control                             |
| D           | OBSERVED_DESCRIPTIVE       | Near whole-village fit and actual MAIN/STRICT/observation-specific contexts                                  | Not control/low-risk/out-of-sample; MAIN union overstates some observation backgrounds; source sharing withC1                                |

支持的是已保存原生來源、有限空間／時段／車種的描述補充；件數、占比、SCI、年度、距離有不同方向。SCI是相對面積均勻基準的描述，不是假設事故應均勻，更非交通暴露事故率／個人風險。零、未知與NA分開，無新檢定、交通加權、模型或有效樣本N。原唯一配對及來源依賴不改，EI022/EI064D警告保留。所有表與18張圖、4張研究卡及保存Review併讀；獨立PASS及seal後依授權進6R。正式87%，P21 STOP。
