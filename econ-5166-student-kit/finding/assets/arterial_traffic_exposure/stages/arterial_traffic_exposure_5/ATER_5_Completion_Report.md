# ATER-5 — Case-based Traffic Activity and Accident Analysis

更新：2026-12-06T14:34:07.992058+08:00。四類固定案例的描述性分析完成。驗證見最後independent_verification.json；所有空間結果依ATER4的工作datum，未認證道路歸屬、主要距離未解。

## Table A — 七里全里背景

| village_name   | case_role   |      RD |        MR |       JF |   observed_accident_count |   fitted_conditional_mean |   raw_residual |   observed_to_fitted_ratio |
|:---------------|:------------|--------:|----------:|---------:|--------------------------:|--------------------------:|---------------:|---------------------------:|
| 龍泉里         | C1          | 37.7202 | 0         |  9.53983 |                        40 |                   67.1433 |    -27.1433    |                   0.59574  |
| 古莊里         | C1          | 36.8544 | 0.308827  |  6.81371 |                       102 |                  138.009  |    -36.0095    |                   0.73908  |
| 龍門里         | D           | 23.0722 | 0.295126  |  6.35926 |                       172 |                  172.071  |     -0.0710321 |                   0.999587 |
| 恆安里         | B           | 30.0154 | 0.1371    |  5.35728 |                       115 |                   63.8994 |     51.1006    |                   1.7997   |
| 行仁里         | B           | 23.3373 | 0.0463756 |  4.80424 |                        98 |                   49.769  |     48.231     |                   1.9691   |
| 光能里         | A           | 34.6601 | 0         |  9.80596 |                        75 |                  103.25   |    -28.2498    |                   0.726393 |
| 雙連里         | A           | 34.3307 | 0         | 10.5996  |                       153 |                  114.92   |     38.0798    |                   1.33136  |

755件、1031受傷觀測人次、755有效受傷事故分母保持；原模型只引用保存值，不重fit、不將整里殘差分派道路。七里為Outcome-aware目的性案例，無全市代表性或統計獨立。

## Table B — 空間互斥分類及全部距離

見case_spatial_sensitivity_analysis及圖13；每個MAIN情境755件，D的STRICT另以同172件重作既存範圍分類，不能加進755。選定道路／調查路口條件式分類33／10／1，歧義610／713／738。所有可靠歸屬資格未授予，並非真實道路事故為0。

## Table C — Case A：78件帶符號差距

|   radius_m | spatial_class                 |   guangneng_count |   shuanglian_count |   signed_shuanglian_minus_guangneng |
|-----------:|:------------------------------|------------------:|-------------------:|------------------------------------:|
|         10 | SELECTED_SURVEY_INTERSECTION  |                 1 |                  0 |                                  -1 |
|         10 | SELECTED_SEGMENT_NON_ENDPOINT |                 2 |                  2 |                                   0 |
|         10 | OTHER_ROAD_CANDIDATE          |                 3 |                 27 |                                  24 |
|         10 | OUTSIDE_SELECTED_SCOPE        |                 1 |                  2 |                                   1 |
|         10 | AMBIGUOUS                     |                66 |                120 |                                  54 |
|         10 | UNMATCHED                     |                 2 |                  2 |                                   0 |
|         10 | INVALID_OR_MISSING_COORDINATE |                 0 |                  0 |                                   0 |
|         20 | SELECTED_SURVEY_INTERSECTION  |                 0 |                  0 |                                   0 |
|         20 | SELECTED_SEGMENT_NON_ENDPOINT |                 0 |                  0 |                                   0 |
|         20 | OTHER_ROAD_CANDIDATE          |                 0 |                  5 |                                   5 |
|         20 | OUTSIDE_SELECTED_SCOPE        |                 0 |                  0 |                                   0 |
|         20 | AMBIGUOUS                     |                75 |                147 |                                  72 |
|         20 | UNMATCHED                     |                 0 |                  1 |                                   1 |
|         20 | INVALID_OR_MISSING_COORDINATE |                 0 |                  0 |                                   0 |
|         30 | SELECTED_SURVEY_INTERSECTION  |                 0 |                  0 |                                   0 |
|         30 | SELECTED_SEGMENT_NON_ENDPOINT |                 0 |                  0 |                                   0 |
|         30 | OTHER_ROAD_CANDIDATE          |                 0 |                  0 |                                   0 |
|         30 | OUTSIDE_SELECTED_SCOPE        |                 0 |                  1 |                                   1 |
|         30 | AMBIGUOUS                     |                75 |                152 |                                  77 |
|         30 | UNMATCHED                     |                 0 |                  0 |                                   0 |
|         30 | INVALID_OR_MISSING_COORDINATE |                 0 |                  0 |                                   0 |

10m共享選定物理道路／調查路口僅3對2、差−1；其他道路候選差24，歧義差54。20／30m的歧義差72／77。**差距主要仍無法可靠分派到具名道路**，不能說已證實其他道路造成78件差。兩里共享同承德代理，不代表全里交通相同；有效長455.045／314.942m亦不同。

## Table D — Case B三項實際代理

|   calendar_year | metric                                     | window   |   hengan_upstream |   hengan_downstream |   xingren_upstream |   xingren_downstream |   hengan_proxy |   xingren_proxy |   difference |   ratio |   hengan_effective_m |   xingren_effective_m | hengan_ordered_dates             | xingren_ordered_dates            | date_qualification              | traffic_level                              | first_party_accident_group   |
|----------------:|:-------------------------------------------|:---------|------------------:|--------------------:|-------------------:|---------------------:|---------------:|----------------:|-------------:|--------:|---------------------:|----------------------:|:---------------------------------|:---------------------------------|:--------------------------------|:-------------------------------------------|:-----------------------------|
|            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |              7832 |               11610 |               5851 |                 6223 |         9721   |          6037   |       3684   | 1.61024 |              503.959 |               365.364 | [["2025-06-26"], ["2025-06-12"]] | [["2025-06-12"], ["2025-06-12"]] | MAIN_W14_NOT_E0_NOT_SYNCHRONOUS | Same original single-pair endpoint average | ordinary_motorcycle          |
|            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |              1732 |                1337 |               1142 |                  833 |         1534.5 |           987.5 |        547   | 1.55392 |              503.959 |               365.364 | [["2025-06-26"], ["2025-06-12"]] | [["2025-06-12"], ["2025-06-12"]] | MAIN_W14_NOT_E0_NOT_SYNCHRONOUS | Same original single-pair endpoint average | civilian_small               |
|            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |              2007 |                2029 |               1604 |                 1223 |         2018   |          1413.5 |        604.5 | 1.42766 |              503.959 |               365.364 | [["2025-06-26"], ["2025-06-12"]] | [["2025-06-12"], ["2025-06-12"]] | MAIN_W14_NOT_E0_NOT_SYNCHRONOUS | Same original single-pair endpoint average | civilian_small               |

|   year | metric                                     | window   | qualification                                                                                                     |   hengan_all_same_clock |   hengan_first_party_group_true |   hengan_first_party_group_false |   hengan_first_party_group_unknown |   xingren_all_same_clock |   xingren_first_party_group_true |   xingren_first_party_group_false |   xingren_first_party_group_unknown |
|-------:|:-------------------------------------------|:---------|:------------------------------------------------------------------------------------------------------------------|------------------------:|--------------------------------:|---------------------------------:|-----------------------------------:|-------------------------:|---------------------------------:|----------------------------------:|------------------------------------:|
|   2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    | Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment |                      11 |                               8 |                                3 |                                  0 |                        5 |                                3 |                                 2 |                                   0 |
|   2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    | Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment |                       4 |                               1 |                                2 |                                  1 |                       15 |                                4 |                                11 |                                   0 |
|   2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    | Full-village first-party accident code subgroup; PARTIAL native equivalence, no direction or survey-day alignment |                      11 |                               2 |                                9 |                                  0 |                        5 |                                2 |                                 3 |                                   0 |

三代理恆安均較高；2025全里同鐘點AM4／15、PM11／5，AM背景與交通代理方向相反。事故第一當事人子群另表；不把全車種同鐘點數直接當小型車／機車相容數。10m物理候選AM1／0、PM1／1，其相應第一當事人及未知另列compatible_accident_background；20／30m皆轉入其他／歧義，不能稱兩里真實道路事故為0。行向未知、車種僅PARTIAL、年度事故與指定日W14非同步，**不能判定交通較多是否有較多同向同車種道路事故**。2024只保留獨立事故背景，不用2025代理解釋其交通變化。

## Table E — Case C1實際道路環境與共享來源

| case_type   |   village_a |   village_b | variable           |       value_a |      value_b |     a_minus_b |   whole_city_SD |   standardized_difference | scale                                            |
|:------------|------------:|------------:|:-------------------|--------------:|-------------:|--------------:|----------------:|--------------------------:|:-------------------------------------------------|
| C1          |  6300300012 |  6300300014 | RD                 |    37.7202    |    36.8544   |     0.865838  |       9.9119    |                 0.0873534 | Original 456-village sample SD, descriptive only |
| C1          |  6300300012 |  6300300014 | MR                 |     0         |     0.308827 |    -0.308827  |       0.106696  |                -2.89445   | Original 456-village sample SD, descriptive only |
| C1          |  6300300012 |  6300300014 | JF                 |     9.53983   |     6.81371  |     2.72612   |       2.38465   |                 1.1432    | Original 456-village sample SD, descriptive only |
| C1          |  6300300012 |  6300300014 | population_density | 53274.9       | 33912.9      | 19362.1       |   17913.6       |                 1.08086   | Original 456-village sample SD, descriptive only |
| C1          |  6300300012 |  6300300014 | elderly_ratio      |     0.20212   |     0.229105 |    -0.0269858 |       0.0343632 |                -0.78531   | Original 456-village sample SD, descriptive only |
| C1          |  6300300012 |  6300300014 | children_ratio     |     0.198059  |     0.160353 |     0.0377061 |       0.037731  |                 0.99934   | Original 456-village sample SD, descriptive only |
| C1          |  6300300012 |  6300300014 | area_km2           |     0.0972643 |     0.223005 |    -0.125741  |       1.35175   |                -0.093021  | Original 456-village sample SD, descriptive only |

龍泉／古莊原MR0／0.308827、JF9.539829／6.813713，MR標準差差2.894451；不主觀稱哪裡「較複雜」。兩里同年度／車種／窗共享完全相同原端點代理，但里內有效長290.466／254.220m及其他環境不同，不是相同全里暴露控制。

## Table F — C-FULL與C-SAMEDAY

|   radius_m | analysis_regime   | years        | spatial_class   |   longquan_events |   guzhuang_events |   signed_guzhuang_minus_longquan | traffic_dates                                | exclusion_interpretation                                                    | qualification           |
|-----------:|:------------------|:-------------|:----------------|------------------:|------------------:|---------------------------------:|:---------------------------------------------|:----------------------------------------------------------------------------|:------------------------|
|         10 | C-FULL            | [2024, 2025] | ALL_VILLAGE     |                40 |               102 |                               62 | 2024 05-23/05-23; 2025 06-25/09-09 (76 days) | Year/sample composition changes too; not isolated causal effect of date lag | CONDITIONAL_EXPLORATORY |
|         10 | C-SAMEDAY         | [2024]       | ALL_VILLAGE     |                18 |                47 |                               29 | 2024 both 05-23                              | Year/sample composition changes too; not isolated causal effect of date lag | CONDITIONAL_EXPLORATORY |

兩年全里40／102、僅2024的18／47；古莊較多的方向維持，但數量及年度組成改變。2024兩端05-23同日仍未證同步；2025端點06-25／09-09差76日。排除2025不等於估計日期差距的獨立效果。全部路口／非端點／歧義分解在same_day_sensitivity，不刪除不一致情境。

## Table G — D MAIN與STRICT

MAIN24筆、STRICT16筆；物理線聯集702.259／513.837m，實際單一來源有效長188.422–258.711m，STRICT兩範圍255.126–258.711m。原172件、mu172.071032、Raw Residual約−0.071、OFR0.999587，只是全里樣本內參考。不是控制組、低風險或樣本外成功。全MAIN與STRICT原觀測及空間分類分表，不將其餘8列標STRICT；兩向來源保存，但事故方向全部未知，不能製造東西向事故數。

## Tables H–L — 時間、車種、方向、敏感度與來源依賴

case_time_window_analysis逐里／年／情境／空間層列ALL_DAY、原T1–T5、精確AM／PM。AM包含於T1、PM同T3，不相加；全里背景在不同半徑重複引用，不能重加總事故。車種表含True／False／Unknown及每層分母；第一當事人不是責任人，任一涉及只有已知陽性下限，共同涉及未知。direction表的0是沒有已確認資格，compatible_direction_accident_count為NA，不能解讀為無同向事故。

21個不重複里對的logical pair／endpoint／native ID／原邊／workbook／道路依賴全部保留。A及C1共享來源，龍門與C1亦有部分lineage共用；B不同直接來源不等於獨立。同年／車種／窗／方向／有序日期分層，不混原2580加權層，不計新權重或有效統計N。道路事故空間密度因歸屬／相容非端點分母未認證留NA；不計事故數除兩小時proxy。

## Table M — 支持、反向與無法判定

| case_type   | question                                                         | evidence_class        | support                                                                                                        | counterevidence                                                                                                                |
|:------------|:-----------------------------------------------------------------|:----------------------|:---------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------|
| A           | Where is the signed 78-event gap?                                | SENSITIVITY_DEPENDENT | Full-village gap reproduced; spatial allocation unresolved                                                     | Selected shared-road conditional difference is -1 at 10m, 0 at 20/30; no reliable road difference established                  |
| B           | Does higher local traffic accompany higher compatible accidents? | CONTEXT_ONLY          | Traffic activity contrast exists in its saved source/date scope                                                | AM whole-village count has opposite direction; physical candidates tied/unstable, not a confirmed traffic-accident association |
| C1          | Shared proxy and different environment?                          | MIXED_EVIDENCE        | Environment contrast and same-source identity confirmed; whole-village ordering preserved in 2024-only context | Conditional road candidates sparse and distance-sensitive; other environmental differences remain; not causal isolation        |
| D           | What does close model fit establish?                             | OBSERVED_DESCRIPTIVE  | Useful sample-in descriptive reference and qualified saved traffic scopes                                      | Direction unknown and conditional road attribution prevent calibrated road-risk comparison                                     |
| ALL         | Reliable spatial attribution?                                    | UNRESOLVED            | Conservative candidate inventory and complete accounting are available                                         | No certified primary distance or direct directional road accident comparison                                                   |
| ALL         | Can vehicle and direction be directly aligned?                   | UNRESOLVED            | First-party subgroup counts and known-positive lower bounds retained                                           | Unknown all-party records are not false; physical proximity is not travel direction                                            |
| ALL         | Are repeated scopes independent?                                 | CONTEXT_ONLY          | Complementary questions use explicit actual scopes                                                             | Rows/year/window/mode are not new independent events or exposures                                                              |

## 重現、保護與銜接

只讀sealed ATER4及固定原來源；Protocol先於本輪A/B/C1/D解讀。analyze → present → 原DSSI乾淨kernel只讀彙整Notebook → independent verify → local seal。15圖與四份interpretation cards均來源可追，無事故點或原始當事人。精確事件／來源證據本機HOLD；發布尚待逐檔審查。獨立PASS後依授權進ATER6，保留PRIMARY_DISTANCE_UNRESOLVED、EI022／EI064D、NA、W14、76天、共享來源及全部原Orange。正式87%，P21 STOP，無Git寫入／新模型／檢定／事故率。
