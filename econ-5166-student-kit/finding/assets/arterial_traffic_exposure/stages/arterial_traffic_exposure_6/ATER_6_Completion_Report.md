# ATER-6 — Completion of ATER-4／5／6

更新：2026-12-06T15:16:40.738165+08:00。**三階段研究實作及獨立核心驗證PASS；本文件及封存提案由CP25最後核對與output_manifest封存。待ChatGPT及學生人工研究審查。** 本輪沒有正式增量副本或Git寫入。

**755件原七里事故完成操作性事件、第一當事人車種、時段及條件式空間診斷；可靠道路歸屬與同向交通事故比較仍未取得資格。** CRS／Datum及實際定位精度未認證，按學生明示授權沿Unit2.2工作假設作10／20／30m探索，PRIMARY_DISTANCE_UNRESOLVED。不能以最多配對選距離。原456里、士林四里與新七里分屬不同設計，不合成11里交通樣本；研究結果有支持、反向及未解證據，未證明交通活動解釋模型殘差。

## Table 1 — Git及來源保護

| 項目 | 核對結果 |
|---|---|
| 學生實際支持Commit | 0af02e5c164d46e58818705a32e98cdcd7134dda |
| 支持內容 | 448新增＋3導航修改；451實際blob及本機SHA相符 |
| 遠端 | 開始時唯讀ls-remote確認origin/main同提交；不是永久最新證據 |
| 舊正式集合 | 1084檔／246,072,546 bytes，原expected不變 |
| 原來源／控制保護 | 2148身分、7個Git metadata hash均相符；原模型不重fit |
| 本輪寫入 | 只新4／5／6 temp；未改PROJECT、AGENTS、ignore、Git、原里歸屬或舊seal |

## Table 2 — 七里事故建構

| village_name   | case_role   |   original_accidents |   constructed_operational_events |   usable_saved_working_coordinates |   conditional_selected_10m |   conditional_selected_20m |   conditional_selected_30m |
|:---------------|:------------|---------------------:|---------------------------------:|-----------------------------------:|---------------------------:|---------------------------:|---------------------------:|
| 龍泉里         | C1          |                   40 |                               40 |                                 40 |                          0 |                          0 |                          0 |
| 古莊里         | C1          |                  102 |                              102 |                                102 |                          2 |                          2 |                          0 |
| 龍門里         | D           |                  172 |                              172 |                                172 |                         12 |                          5 |                          0 |
| 恆安里         | B           |                  115 |                              115 |                                115 |                         10 |                          0 |                          1 |
| 行仁里         | B           |                   98 |                               98 |                                 98 |                          4 |                          3 |                          0 |
| 光能里         | A           |                   75 |                               75 |                                 75 |                          3 |                          0 |                          0 |
| 雙連里         | A           |                  153 |                              153 |                                153 |                          2 |                          0 |                          0 |

原事故755、受傷觀測人次1031、有效受傷事故755，逐里與既有S0背景對帳。研究事件鍵是來源年＋原SHA＋第一當事人來源列，**不是官方唯一事故ID**；不以同時同地硬接或重編原事故。上表selected數是本情境可唯一分類的條件式物理候選，全部未授予可靠道路歸屬；不是已認證道路事故。其他道路候選、歧義、未配對完整保存在逐里表，未知不補0。

## Table 3 — 距離敏感度（MAIN七里，每情境755）

|   radius_m |   SELECTED_SURVEY_INTERSECTION |   SELECTED_SEGMENT_NON_ENDPOINT |   OTHER_ROAD_CANDIDATE |   OUTSIDE_SELECTED_SCOPE |   AMBIGUOUS |   UNMATCHED |   INVALID_OR_MISSING_COORDINATE |
|-----------:|-------------------------------:|--------------------------------:|-----------------------:|-------------------------:|------------:|------------:|--------------------------------:|
|         10 |                             17 |                              16 |                     85 |                       11 |         610 |          16 |                               0 |
|         20 |                             10 |                               0 |                     27 |                        1 |         713 |           4 |                               0 |
|         30 |                              0 |                               1 |                     15 |                        1 |         738 |           0 |                               0 |

各列互斥且合755。SELECTED_SURVEY_INTERSECTION是已選調查端點複合體，並非沿路任意路口；SELECTED_SEGMENT_NON_ENDPOINT是排除該端點後的代理線候選。OTHER_ROAD_CANDIDATE沒有被稱為已認證其他道路。10／20／30m已選候選合33／10／1，歧義610／713／738，可靠道路資格計數全0但真實道路事故量仍NA。全部755方位未知，確認同向事故數NA；一般直進動作不能轉成羅盤方位。

**完整性補充必須併讀：** ATER-6全背景線距離獨立驗證發現原空間索引內接buffer預篩漏了3筆約29.98–30.00m的道路候選。原4／5 seal及8336列原表不動；6的[evidence/spatial_candidate_completeness](evidence/spatial_candidate_completeness)保存全部原列加3列，共8339列。927事件×範圍候選集合及2781互斥分類另核對PASS，0分類改變、0研究數值改變；受影響事件原已屬AMBIGUOUS。完整候選讀取以此補充表為準，不只讀舊表。逐事件補充為HOLD，不公開事故鍵或點。

## Table 4 — 車種語意與未知

| indicator                          |   True_count |   False_count |   Unknown_count |   all_event_denominator |
|:-----------------------------------|-------------:|--------------:|----------------:|------------------------:|
| first_party_civilian_small         |          276 |           473 |               6 |                     755 |
| first_party_ordinary_motorcycle    |          407 |           342 |               6 |                     755 |
| any_civilian_small                 |          276 |             0 |             479 |                     755 |
| any_ordinary_motorcycle            |          407 |             0 |             348 |                     755 |
| both_small_and_ordinary_motorcycle |            0 |             0 |             755 |                     755 |

第一當事人已知749、原空白6；小型車276、普通機車407。官方小型B01–03／B11–13及普通機車C03–05保留，軍用／特殊車、重機、慢車不硬混。全部涉及僅能以第一當事人推得True下界，其他Unknown，不設False；共同涉及兩車種755皆Unknown。2024多當事人與2025第一當事人來源缺可靠全事件鍵，不強派連結。第一當事人不是肇責。事故車種與原一般車道直進事件的lane/action等價仍PARTIAL，不能當完全相容車種暴露事故。

## Table 5 — Case A：78件差額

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

光能75、雙連153，相差78。兩里共享承德N原生代理，不能稱一里實測交通較高。10m差額主要在歧義+54及其他道路候選+24；20／30m歧義+72／+77。這是全里事故差的條件式分類帳，不是模型殘差的道路分解，尚未定位差額主要來自哪條道路或機制。

## Table 6 — Case B：具名交通活動與事故背景

|   calendar_year | metric                                     | window   |   hengan_proxy |   xingren_proxy |   ratio | date_qualification              |
|----------------:|:-------------------------------------------|:---------|---------------:|----------------:|--------:|:--------------------------------|
|            2025 | NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE | 17-19    |         9721   |          6037   | 1.61024 | MAIN_W14_NOT_E0_NOT_SYNCHRONOUS |
|            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 07-09    |         1534.5 |           987.5 | 1.55392 | MAIN_W14_NOT_E0_NOT_SYNCHRONOUS |
|            2025 | NATIVE_GENERAL_THROUGH_SMALL               | 17-19    |         2018   |          1413.5 | 1.42766 | MAIN_W14_NOT_E0_NOT_SYNCHRONOUS |

恆安／行仁均民權東W，2025 MAIN×W14，恆安端點6/26–6/12、行仁6/12–6/12，非E0或同步。全里2025同鐘點全部車種AM4／15、PM11／5；10m條件式物理候選AM1／0、PM1／1，20及30m皆無唯一已選分類，不能讀成真實道路事故0。10m機車PM第一當事人機車1／1，小型AM與PM第一當事人小型皆0／0；完整里級車種×窗背景另保存，未混成全部涉及。

三項原生代理較高均在恆安，但AM全里事故方向相反；空間候選稀少、尺度與方向不相容。保留COUNTER_PATTERN背景及CONTEXT_ONLY判斷，不宣稱「交通越多、事故越多」或正式直接關聯。數值為單一來源配對端點平均，非去重旅次或全年交通量。

## Table 7 — Case C1：共享代理、環境與日期

| village_name   |      RD |       MR |      JF |   observed_accident_count |
|:---------------|--------:|---------:|--------:|--------------------------:|
| 龍泉里         | 37.7202 | 0        | 9.53983 |                        40 |
| 古莊里         | 36.8544 | 0.308827 | 6.81371 |                       102 |

| analysis_regime   | years        |   longquan_events |   guzhuang_events | traffic_dates                                | exclusion_interpretation                                                    |
|:------------------|:-------------|------------------:|------------------:|:---------------------------------------------|:----------------------------------------------------------------------------|
| C-FULL            | [2024, 2025] |                40 |               102 | 2024 05-23/05-23; 2025 06-25/09-09 (76 days) | Year/sample composition changes too; not isolated causal effect of date lag |
| C-SAMEDAY         | [2024]       |                18 |                47 | 2024 both 05-23                              | Year/sample composition changes too; not isolated causal effect of date lag |

龍泉／古莊共享和平東E同一原生來源；MR差約0.308827（2.894451全市SD）、JF及人口等也不同，不能將共享代理視為全里暴露控制。2024兩端同5/23，2025端點6/25–9/9相隔76天。排除2025後18／47仍同排序，但年份、事件母體也改變，不是隔離日期落差的因果效果。10m條件式已選0／2、20m0／2、30m0／0；支持域及歧義限制保留，為MIXED_EVIDENCE。

## Table 8 — Case D：參考及MAIN／STRICT

| village_name   | geometry_scope   |   actual_observations |   logical_pairs |   physical_geometry_union_m |   min_actual_scope_m |   max_actual_scope_m |
|:---------------|:-----------------|----------------------:|----------------:|----------------------------:|---------------------:|---------------------:|
| 龍門里         | MAIN             |                    24 |               3 |                     702.259 |              188.422 |              258.711 |
| 龍門里         | STRICT_D         |                    16 |               2 |                     513.837 |              255.126 |              258.711 |

龍門Y172、原mu172.071032、Raw Residual約−0.071、OFR0.999587。MAIN24列與原STRICT>=200m的16列分開，同172件事故在兩種幾何情境描述，不相加。龍門里不是控制組，不是低風險行政里，也不是樣本外預測成功證據；總量貼近模型不保證位置、時段或車種擬合。與C1仍有來源依賴。

## Table 9 — 跨案例研究矩陣

| case_type   | research_question                                                | evidence_qualification   | support                                                                                                        | counterevidence                                                                                                                |
|:------------|:-----------------------------------------------------------------|:-------------------------|:---------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------|
| A           | Where is the signed 78-event gap?                                | SENSITIVITY_DEPENDENT    | Full-village gap reproduced; spatial allocation unresolved                                                     | Selected shared-road conditional difference is -1 at 10m, 0 at 20/30; no reliable road difference established                  |
| B           | Does higher local traffic accompany higher compatible accidents? | CONTEXT_ONLY             | Traffic activity contrast exists in its saved source/date scope                                                | AM whole-village count has opposite direction; physical candidates tied/unstable, not a confirmed traffic-accident association |
| C1          | Shared proxy and different environment?                          | MIXED_EVIDENCE           | Environment contrast and same-source identity confirmed; whole-village ordering preserved in 2024-only context | Conditional road candidates sparse and distance-sensitive; other environmental differences remain; not causal isolation        |
| D           | What does close model fit establish?                             | OBSERVED_DESCRIPTIVE     | Useful sample-in descriptive reference and qualified saved traffic scopes                                      | Direction unknown and conditional road attribution prevent calibrated road-risk comparison                                     |

固定同層級端點平均，不與原2580個里級局部加權層混比，不新增權重或單一行政里交通量分數。保留EI022及EI064 D未解機車來源與unadjusted_count_proxy NA。Q5／Q6、相同日期、不同站號均不保證統計獨立或同步；未推算有效樣本N。

## Table 10 — 宏觀與士林原案例

| 層級 | 實際結果 | 與七里之關係 |
|---|---|---|
| 全市456里／12區／731日 | 44,212事故／58,663受傷觀測人次／44,211有效受傷事故 | 原條件平均與制度背景，不是道路暴露分母 |
| C7B-Y1-JF | RD+5 CMR1.299476；MR+10pp1.080283；JF+1 1.030091 | 保存條件關聯，不重fit／不給新SE、CI或p |
| 位置／時間 | 原JF路口CMR1.042389／非路口1.009717；原五時段結果另表 | 不同目標分開；T1 06–09=7406與精確07–09=6608不混 |
| 原比例模型 | MR主分數模型AME−1.576948pp，擴充模型+.088551／−.031225pp | 不將所有比例模型說成同方向；不是新計算的count導數 |

|   village_id | village_name   | district_name   | pair   |       RD |       MR |      JF |   observed_accidents |   saved_conditional_mean |   raw_residual |   intersection_count |   nonintersection_count |   location_valid_count |   intersection_share | updated_114   | traffic_Q1   | evidence_qualification     | not_a_traffic_case   |
|-------------:|:---------------|:----------------|:-------|---------:|---------:|--------:|---------------------:|-------------------------:|---------------:|---------------------:|------------------------:|-----------------------:|---------------------:|:--------------|:-------------|:---------------------------|:---------------------|
|   6301100026 | 名山里         | 士林區          | A      | 19.4139  | 0        | 9.84502 |                  112 |                  75.3171 |        36.6829 |                   77 |                      35 |                    112 |             0.6875   | False         | False        | ILLUSTRATIVE_COMPATIBILITY | True                 |
|   6301100039 | 天和里         | 士林區          | A      | 18.4651  | 0        | 8.00914 |                   19 |                  71.0036 |       -52.0036 |                   13 |                       6 |                     19 |             0.684211 | False         | False        | ILLUSTRATIVE_COMPATIBILITY | True                 |
|   6301100045 | 新安里         | 士林區          | B      |  6.96465 | 0.119092 | 3.8137  |                   29 |                  80.0124 |       -51.0124 |                   12 |                      17 |                     29 |             0.413793 | False         | False        | MIXED_EVIDENCE             | True                 |
|   6301100050 | 翠山里         | 士林區          | B      |  5.79824 | 0        | 3.4925  |                    6 |                  62.8914 |       -56.8914 |                    2 |                       4 |                      6 |             0.333333 | False         | False        | MIXED_EVIDENCE             | True                 |

名山／天和JF約9.845／8.009、路口占比77/112與13/19接近，作示意兼容，非因果證明。新安／翠山MR約11.91%／0、路口占比12/29與2/6，保留Mixed Evidence，不因方向不合刪去。四里皆不在114且Q1=False，沒有補造交通量。舊士林精確事故點Poster未納新Notebook；改用已保存里級數的彙整圖，原圖保留受控來源。

## Table 11 — 十項Finding與證據資格

| evidence_id   | research_level   | research_question              | numeric_statement                                                                                                                  | evidence_qualification     | source_tables                                                                                                                                   |
|:--------------|:-----------------|:-------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------|:---------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------|
| F01           | MACRO456         | 道路環境與事故負擔的條件關聯   | 原C7B-Y1-JF：RD+5 CMR1.299476，MR+10pp1.080283，JF+1 1.030091；不同負擔尺度另列原Y2–Y4                                             | CONDITIONAL_ASSOCIATION    | original_burden_effects.csv                                                                                                                     |
| F02           | MACRO456         | 事故位置、時段與尺度異質性     | JF路口CMR1.042389、非路口1.009717；RD各T5點估計約28.29/29.03/35.13/29.78/29.51%；時段長度不同，絕對與相對量不同                    | CONDITIONAL_ASSOCIATION    | original_location_effects.csv; original_temporal_effects.csv                                                                                    |
| F03           | SHILIN4          | 宏觀模型的個案解釋界限         | 名山/天和112/19、mu75.317/71.004且路口比例68.75%/68.42%接近；新安/翠山29/6、MR11.91%/0%保留Mixed Evidence                          | MIXED_EVIDENCE             | original_shilin_case_preservation_registry.csv; original_shilin_evidence_qualification.csv                                                      |
| F04           | TRAFFIC114       | 為何只用有限端點代理           | 最終114里、22路104有向配對、62.647km；不是全年全里交通量。端點平均只為一般層直進原生事件                                           | CONTEXT_ONLY               | traffic_data_research_history.csv; original_case_selection_thresholds.csv                                                                       |
| F05           | CASE_A           | 相似環境下的78件事故差距在哪   | 全里75/153、差78。10m條件式調查路口差−1、非端點差0、其他候選+24、歧義+54；20/30m歧義+72/+77                                        | SENSITIVITY_DEPENDENT      | ../arterial_traffic_exposure_5/case_A_accident_gap_decomposition.csv                                                                            |
| F06           | CASE_B           | 不同局部活動與事故背景是否相應 | 恆安/行仁MC-PM9721/6037，小型AM1534.5/987.5、PM2018/1413.5；2025全里同鐘點AM4/15、PM11/5。AM背景方向相反                           | COUNTER_PATTERN            | ../arterial_traffic_exposure_5/case_B_traffic_activity_comparison.csv; ../arterial_traffic_exposure_5/case_B_compatible_accident_background.csv |
| F07           | CASE_C1          | 共享代理下的環境與事故差異     | MR0/0.308827、JF9.539829/6.813713。全里40/102；僅2024同日情境18/47，排序維持                                                       | MIXED_EVIDENCE             | ../arterial_traffic_exposure_5/case_environment_actual_differences.csv; ../arterial_traffic_exposure_5/case_C1_same_day_sensitivity.csv         |
| F08           | CASE_D           | 全里近擬合能提供何種參考       | 龍門172，mu172.071032，OFR0.999587。24 MAIN／16 STRICT；MAIN物理線702.259m、STRICT513.837m                                         | OBSERVED_DESCRIPTIVE       | ../arterial_traffic_exposure_5/case_D_reference_analysis.csv; ../arterial_traffic_exposure_5/case_D_actual_traffic_scopes.csv                   |
| F09           | INTEGRATED       | 宏觀與微觀是否互補             | 宏觀原點估計可描述條件平均；原四里呈現模型落差，新七里提供局部來源與反向背景。原模型沒有道路層條件平均，微觀不能驗證其道路因果機制 | ILLUSTRATIVE_COMPATIBILITY | cross_case_research_question_matrix.csv; macro_micro_evidence_comparison.csv                                                                    |
| F10           | METHOD_LIMITS    | 哪些資料與政策需求可由結果支持 | 755事件皆有工作座標但datum/精度未認證；10/20/30選定道路／路口排他候選33/10/1、歧義610/713/738；無已認證可靠歸屬資格                | UNRESOLVED                 | ../arterial_traffic_exposure_4/spatial_sensitivity_city_case_totals.csv; final_research_limitation_registry.csv                                 |

Finding完整單位、分母、年、方向、車種、時窗、來源依賴及敏感度見integrated_research_evidence_registry.csv。原空間／時間Orange及DIAGNOSTIC_ONLY保持。描述、條件關聯、兼容、反向、混合、敏感度及未解分開，不能升格因果或風險。

## Table 12 — 原有及新增研究限制

| limit_id   | category    | code                     | limitation                                                                                       |
|:-----------|:------------|:-------------------------|:-------------------------------------------------------------------------------------------------|
| L01        | DATA        | CRS_DATUM                | Original working4326-to3826 datum is not certified; student authorized conditional fallback      |
| L02        | DATA        | POSITION_PRECISION       | No reliable accuracy bound; no primary distance                                                  |
| L03        | DATA        | PARALLEL_GRADE           | Competing mapped roads, ramps, layer, parallel carriages and boundary candidates retained        |
| L04        | DATA        | SURVEY_CUTLINE           | OSM Nodes are operational candidates, not precise official survey positions                      |
| L05        | DATA        | EVENT_ID                 | Source hash plus first-party row is operational ID, not official unique accident ID              |
| L06        | DATA        | ALL_PARTIES              | No certified all-party linkage, lower-bound known positives only                                 |
| L07        | DATA        | VEHICLE_SCOPE            | Official B/C groups are not certified equal to general-lane native through counts                |
| L08        | DATA        | DIRECTION                | All755 compass travel directions unknown                                                         |
| L09        | DATA        | TIME_SCALE               | Annual same-clock background not single survey date                                              |
| L10        | DATA        | W14                      | Same weekday / compatible office daytype within14 days is not synchronization                    |
| L11        | DATA        | C1_76_DAYS               | 2025 endpoints76 days apart; 2024-only changes year/sample too                                   |
| L12        | DATA        | ENVIRONMENT_SNAPSHOT     | Fixed2025-01-01 road and original fixed boundary snapshots, not two historical networks          |
| L13        | DATA        | UNMEASURED_CONDITIONS    | Weather, construction, signals, speed, activities and trip demand not measured here              |
| L14        | DATA        | NATIVE_SOURCE_CAVEATS    | EI022 noninteger / EI064D special lane and unadjusted_count_proxy NA maintained                  |
| L15        | DATA        | INJURIES                 | Observed injured person instances not unique people; valid denominator44,211                     |
| L16        | DESIGN      | SUPPORT_DOMAIN           | 114 selected finite arterial-data villages not representative of456                              |
| L17        | DESIGN      | PURPOSIVE_OUTCOME_AWARE  | Seven selected by mixed environmental and outcome-aware design, not randomized                   |
| L18        | DESIGN      | POST_RESULT_DATE_REVIEW  | Date sensitivity revision after known original outcomes; not fully pre-outcome study             |
| L19        | DESIGN      | SHARED_SOURCES           | Same or different direct sources do not imply independence; repeated rows not effectiveN         |
| L20        | DESIGN      | SHILIN_SEPARATE          | Old Shilin4 outside114 / Q1False; no new traffic data imputed                                    |
| L21        | DESIGN      | WITHIN_SAMPLE_RESIDUAL   | Original residual/OFR and MAE/RMSE are in-sample descriptions, not traffic-caused risk           |
| L22        | INFERENCE   | ORANGE                   | Original spatial and temporal inference Orange / DIAGNOSTIC_ONLY; formalSE/CI/p stayNA           |
| L23        | INFERENCE   | NO_EXPOSURE_RATE         | No full annual exposure; no accidents divided by two-hour proxy                                  |
| L24        | INFERENCE   | NO_CAUSAL_IDENTIFICATION | No new model/tests, no causal effect or policy reduction percentage                              |
| L25        | INFERENCE   | NO_GENERALIZATION        | No expansion to all roads / villages / unique-trip risks                                         |
| L26        | PUBLICATION | CONTROLLED_MICRO         | Event keys, dates/coordinates, party records and unreviewed original GIS/photos remain localHOLD |

來源有限、固定路網、一般車道動作事件、指定調查日、異日、非同步、車種與方位、CRS／精度、平行／grade／共界、目的性Outcome-aware七里選擇、原114支持域、來源依賴及樣本內模型全部保留。沒有AADT、VKT、全年暴露、事故率、交通因果效果、新模型或檢定。政策建議限改善定義與精度、保留歧義／多源道路情境，不據此排序危險道路或推算工程避免事故。

## Table 13 — 實際交付與封存提案快照

| stage                       |   snapshot_files |   snapshot_bytes |   final_figures |   executed_Review_cells | independent_verification   | seal                                                  |
|:----------------------------|-----------------:|-----------------:|----------------:|------------------------:|:---------------------------|:------------------------------------------------------|
| arterial_traffic_exposure_4 |               85 |         13126123 |              10 |                      18 | PASS                       | output_manifest.json                                  |
| arterial_traffic_exposure_5 |               72 |          4704682 |              15 |                      25 | PASS                       | output_manifest.json                                  |
| arterial_traffic_exposure_6 |               88 |          6825547 |              22 |                      31 | PASS                       | research_core_manifest.json; final outer seal at CP25 |

此容量／檔數是CP25提案前實際非runtime快照，排除之後本Completion、closeout驗證、CP25及outer manifest；不是Git容量或自指完整白名單。最終檔案集合及逐件bytes／SHA以各output_manifest為準，seal皆排除自身。三份保存Notebook均用原DSSI乾淨kernel執行、無error；4／5／6 Review嵌入圖10／15／22。6有22最終圖（10新、12精確重用），沒有事故點影像。Jupyter標準安全connection曾在sandbox遇WinError5，經核准使用原本機kernel完成；未停用安全、改ACL／kernel或安裝套件。

共同提案快照共239檔，候選201檔／9,822,205 bytes；HOLD 35檔，runtime／bytecode排除3檔。這是逐檔待審建議，**不是公開許可、實際正式副本、subset或Git blob**。兩份既有Review CSV是保留全部列與具名欄位投影，來源與衍生SHA及完整規則另表；未為減容量改觀測／資格。重要修訂、3筆補充與HOLD原件仍在本機，不刪除。

發布入口：[候選白名單](proposed_git_archive_allowlist.csv)、[逐件審查](proposed_publication_review.csv)、[HOLD](publication_hold_registry.csv)、[重現依賴](reproduction_dependency_registry.csv)、[收尾補充](publication_closeout_addendum.csv)。原始事故／當事人、事件鍵／精確點／日期、完整來源、Node／Way／GIS／PBF、照片、受控證據及runtime不直接Git。里級小計數、Notebook內嵌輸出及模型背景仍待逐件規範審查，私人repo不免除。官方OGDL及例外、照片／第三方及©OpenStreetMap contributors／ODbL分開沿用，沒有新增全面再散布權認證。同步不是完整備份，須另保留受控原bytes與SHA。

## 二十項研究問題及閱讀入口

|   question_number | question            | answer                                                                                                                            | evidence_ids        | answered_from_saved_results   |
|------------------:|:--------------------|:----------------------------------------------------------------------------------------------------------------------------------|:--------------------|:------------------------------|
|                 1 | 可靠匹配件數        | 尚無事件取得已認證可靠道路／調查路口歸屬（資格數0，實際可靠件數未解）；33/10/1僅條件式排他候選。                                  | F10                 | True                          |
|                 2 | 主要空間距離        | 官方來源未確認datum及定位精度；依學生補充採工作座標，PRIMARY_DISTANCE_UNRESOLVED，不選20m或匹配最多規格。                         | F10                 | True                          |
|                 3 | 距離結果差異        | 10/20/30m選定候選33/10/1、歧義610/713/738；每情境合755，擴半徑增加競爭候選。                                                      | F10                 | True                          |
|                 4 | 車種可否分類        | 749/755第一當事人可按官方民用小型／普通機車子群判定，6未知；與原生層僅PARTIAL。任一涉及僅第一當事人陽性下限，完整及共同涉及未知。 | F10                 | True                          |
|                 5 | 行向確認件數        | 已確認行向資格0；755均方向未知，不能把物理道路候選當北／西／東向事故。                                                            | F10                 | True                          |
|                 6 | A78差距空間         | 10m歧義差54、其他道路候選24、端點−1、非端點0、範圍外1；20/30歧義差72/77；不能可靠歸因某道路。                                     | F05                 | True                          |
|                 7 | A共享路是否有明顯差 | 10m條件式道路／調查路口3對2（雙連−光能−1），20/30皆無排他選定分類；無可靠道路差或風險比較資格。                                   | F05                 | True                          |
|                 8 | B交通是否相應事故差 | 三代理恆安較高；2025全里AM4/15、PM11/5；10m候選AM1/0、PM1/1。方向未知、空間未認證，無法直接回答同向同車種道路關聯。               | F06                 | True                          |
|                 9 | B反向結果           | AM全里背景4/15與小型車代理1534.5/987.5方向相反；非相容暴露分子，僅描述性counter-pattern，不是顯著或因果反證。                     | F06                 | True                          |
|                10 | C1空間差            | 全里40/102，10m龍泉選定候選0、古莊2，20m0/2、30m0/0，歧義占多數；不能說MR造成道路事故差。                                         | F07                 | True                          |
|                11 | C1排除2025          | 2024同日代理情境全里18/47，較多排序維持；從兩年改單年，不能隔離76天落差效果。                                                     | F07                 | True                          |
|                12 | D參考限制           | 172接近mu172.071，24 MAIN/16 STRICT有資料完整性參考；不是控制、低風險、樣本外或道路機制驗證。                                     | F08                 | True                          |
|                13 | 四類互補            | A模型落差、B來源活動對比、C1共享來源環境差、D近擬合參考互補；來源可交疊，不能平均成處理效果。                                     | F09                 | True                          |
|                14 | 宏微相容與不相容    | 原道路變數條件點估計與部分個案方向相容，MR比例／件數目標與B AM背景保留混合反向；微觀不驗證宏觀因果或解釋殘差。                    | F01/F03/F06/F09     | True                          |
|                15 | 士林四里保留        | 名山／天和Illustrative、路口比例接近；新安／翠山Mixed。四里不在114、Q1False，與七里是兩套選樣，不合11里交通樣本。                 | F03                 | True                          |
|                16 | 目前可解釋現象      | 可描述全市條件平均關聯、里間總量與時位組成、局部交通來源差異及可比較性限制；不是機制因果解釋。                                    | F01/F02/F09         | True                          |
|                17 | 仍不能解釋          | 完整同向同車種道路事故、全涉及者、全年暴露及個人風險、流量造成的殘差與工程效果仍未解。                                            | F10                 | True                          |
|                18 | 局部交通補充價值    | 有：具名方向／車種／窗／日期的來源對比、共享／不共享和反向背景透明化；未建立直接交通活動效果。                                    | F04/F06/F09         | True                          |
|                19 | 品質日期限制        | 所有空間結果條件式；B W14、C1 76天、D MAIN/STRICT、全涉及者及方向限制保留，來源相依不是獨立N。                                    | F05/F06/F07/F08/F10 | True                          |
|                20 | 報告簡報核心        | 依三層設計：原宏觀點估計與Orange→士林解釋界限→有限交通取得→七里各自結果→反向／未知與資料治理需求。                                | F01-F10             | True                          |

完整敘事：[Integrated Research Report](ATER_6_Integrated_Research_Report.md)；論文／簡報定位：[Finding Index](ATER_6_Finding_Index.md)、[18頁Storyline](ATER_6_Presentation_Storyline.md)；原表與圖由registries逐一連結，Notebook只讀保存結果。4／5已先驗證seal後才執行下一階段；6先核心seal，再僅交CP25提案與完成說明，最後outer seal包含全部收尾。本輪沒有重跑舊producer、交通來源解析或模型來收尾。

**完成後停止，等待ChatGPT及學生人工研究審查及另行正式增量封存授權。無正式副本、Stage／Commit／Push／Pull／fetch或其他Git寫入；不再新增道路、站點、案例或分析。正式87%，P21 STOP，原TV-P1 Yellow、TV-P1R B及空間／時間Orange維持。** 技術完成不等於教授／全組接受或研究限制已解除。
