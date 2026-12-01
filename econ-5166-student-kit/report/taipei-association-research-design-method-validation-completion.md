# Unit 6.1 — Association Research Design & Statistical Method Validation Completion Report

2026-12-01；繁體中文；Mode A；**本單元交付完成即STOP。Unit6.2–6.5及真實直接關聯仍未授權。**

## A. Executive Summary

**Unit6.1研究契約提案與人工方法驗證完成；具備討論及另行授權6.2的技術條件，但正式Chapter6統計契約尚未核准。** Revision3.0 F+、六個RQ、新題目及Chapter5最終學生驗收依本次明示採用；教授／全組最終核准未確認。Finding07附原實驗範圍採用，原01–06與所有舊Pending保留。

建議以等里Fractional Logit描述原單一比例，以完整T5 softmax處理年齡之聯合時間輪廓、C4作完整補充，負擔採PPML；總量自由估log(A)係數、面積集中固定log(tA)、每有效事故受傷固定log(Nvalid)三者不可混稱風險。等里與分母加權目標各自定義，後者僅補充。

完整組成之點估計、score／Hessian、零格、參照不變、閉合、AME與跨類別Delta核對通過人工案例；相容SpatialHAC arithmetic通過八種人工模型／目標。建議Wendland1000m為待核准候選、500／2000m有限敏感度，Bartlett僅保存合法性比較。**數值驗證不等於有限臺北市之模型式空間推論假設成立。** 95%CI、Wald與Holm11都須合法矩陣及另行核准。

NB2完整自然alpha導數核對通過，但人工模型未收斂，未提供NB2空間／AME不確定性，保持降級，不搜索新優化器。GLM固定alpha不代替估alpha。OLS只作有界比例之線性基準；12區cluster及HC1不能直接充作可靠空間推論。若實際fit或covariance失敗，只有合法點估計與有限期間描述可保留，CI／p留NA。

未來提案175個不重複研究模型：6.3為32、6.4為16、6.5最多127，含18資料資格條件式空間替代及4需再驗證NB2；另63covariance-only運算，皆未執行。核心7模型共享11限制，不為每個限制重fit。主要成本為84LODO、年度與來源／樣本審核、獨立驗證及敘事，不虛構工時。原核准規劃68%保持；71%只是6.1內部3%權重獲採用後的情境。

計入套件內部Poisson初始化：34次保守計費嘗試＝32次實際估計（含解析OLS與內部初始化）＋2次估計前拒絕；31次數值優化。沒有額外空間fit，真實相關／VIF／B對A,C散點／模型／殘差計算均0。具體Outcome／X／11H、FE／樣本／權重、完整組成、PPML／NB／offset、核函數／頻寬、推論／多重比較、預算與正式協定仍須學生人工核准；此次不開始6.2。

## B. Research Framework and Findings

正式題目為「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」，核准限學生本次指令。F+以連續事故特徵與環境直接關聯為主；原M03/M04在分類子研究內保持主／對照及名稱。TrackA/B共用資料，不是獨立驗證。

1. 臺北市行政里的交通事故組成具有何種空間異質性？
2. 都市環境與事故發生時間分布具有何種關聯？
3. 都市環境與事故地點及碰撞方式具有何種關聯？
4. 都市環境與事故數量、受傷負擔及空間集中程度具有何種關聯？
5. 行政里事故特徵能否建立具有研究意義的描述性事故型態？不同型態具有何種都市環境及事故負擔差異，其分類可靠性又受到哪些限制？
6. 上述研究結果對空間差異、年度變化及資料處理規格是否具有穩健性？

### 表1 — Research Approval Status

| item | previous | current | scope |
| --- | --- | --- | --- |
| U58／Chapter5學生驗收 | Pending | Approved | 本次明示；教授／全組未確認 |
| Revision3.0／六RQ／題目 | direction / proposals | Student approved | 方向、問題、題目；非全部方法 |
| Finding01–06 | respective approvals | Preserved | 原樣本／模型／方法及限制 |
| Finding07 | unnumbered candidate | Qualified student approved | 原U57固定456里／期間／12候選 |
| 具體Chapter6統計協定／6.2執行 | False | False | 待人工審查；STOP |

Finding07保留概念一致性與跨面向資訊保留取捨、子樣本／事件／年度／平滑可靠性差別及K2穩定反證，不能推廣為所有分群失敗或把年度弱單歸有限N／真實改變。四勘誤正確值：M03 residual **0.276797746%**、TC20K3 **1.254306451%**、T5K3 collision loss **24.940075580pp**、location loss **14.638940762pp**。原報告不覆寫。

1,937起始前序檔、689歷史expected逐檔保持；U58manifest121筆及原U57manifest亦核對。PROJECT為唯一獲授權的前序更新例外；觀測baseline沒有取代歷史expected。所有原1,357來源－欄位條目完整參照，833既有欄union／兩表各829欄不變；新增／刪除研究變數0。

## C. Estimands and Research Hypotheses

### 表2 — Estimand Comparison

| id | unit | weight | outcome | target | interpretation | limitation |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | fixed village | 1 per eligible village | raw fraction / full composition | finite observed-period distribution and model projection with equal village objective | Typical administrative village, not typical accident | Observed records / denominators / finite count; 456 fixed villages are not an iid random sample |
| E2 | village with valid accident trials | own effective N in objective | same raw fraction / composition | denominator-weighted process mean / working grouped likelihood | More recorded trials contribute more to score | Different target from E1; event independence not implied; dependence and dispersion remain |
| E3 | village count | one row; no additional accident weights | N or J | conditional expected observed burden | PPML mean with optional area/time/valid-N offset; score magnitude naturally varies with mean | Offset is a coefficient constraint, not observation weight or traffic exposure |
| I1 | fixed finite observations | as above | descriptive summaries | Observed period only | No sampling-design SE required | Not population sampling inference |
| I2 | model-based spatial process | specified estimating equation | conditional association | Process association subject to correct mean and spatial/asymptotic conditions | 95% asymptotic CI / Wald / adjusted p are candidates only after validation and approval | One finite city, 456 locations,12 districts; numerical tests do not prove inferential assumptions |
| I3 | causal intervention | not defined | causal effect / risk | Not identified or executed | No causal or personal exposure interpretation | Missing traffic exposure and identification |

### 表3 — Outcome Registry

| outcome | numerator | denominator | validity | model_family | role |
| --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | morning_peak_numerator | morning_peak_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| evening_peak_ratio | evening_peak_numerator | evening_peak_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| late_night_ratio | late_night_numerator | late_night_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| weekend_ratio | weekend_numerator | weekend_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| intersection_ratio | intersection_numerator | intersection_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | core contrast candidate |
| rear_end_ratio | rear_end_numerator | rear_end_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | core contrast candidate |
| side_collision_ratio | side_collision_numerator | side_collision_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| pedestrian_collision_ratio | pedestrian_collision_numerator | pedestrian_collision_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | core contrast candidate |
| multi_injury_ratio | multi_injury_numerator | multi_injury_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| strict_intersection_ratio | strict_intersection_numerator | strict_intersection_denominator | own N>0; original missing retained; 0 and1 legal | equal-village fractional logit; grouped supplement; OLS baseline | supplementary |
| T5 | ["T5_0_count", "T5_1_count", "T5_2_count", "T5_3_count", "T5_4_count"] | T5_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | multivariate fractional softmax | primary global age contrasts |
| T24 | ["T24_0_count", "T24_1_count", "T24_2_count", "T24_3_count", "T24_4_count", "T24_5_count", "T24_6_count", "T24_7_count", "T24_8_count", "T24_9_count", "T24_10_count", "T24_11_count", "T24_12_count", "T24_13_count", "T24_14_count", "T24_15_count", "T24_16_count", "T24_17_count", "T24_18_count", "T24_19_count", "T24_20_count", "T24_21_count", "T24_22_count", "T24_23_count"] | T24_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| C4 | ["C4_0_count", "C4_1_count", "C4_2_count", "C4_3_count"] | C4_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | multivariate fractional softmax | supplementary |
| TC20 | ["TC20_0_count", "TC20_1_count", "TC20_2_count", "TC20_3_count", "TC20_4_count", "TC20_5_count", "TC20_6_count", "TC20_7_count", "TC20_8_count", "TC20_9_count", "TC20_10_count", "TC20_11_count", "TC20_12_count", "TC20_13_count", "TC20_14_count", "TC20_15_count", "TC20_16_count", "TC20_17_count", "TC20_18_count", "TC20_19_count"] | TC20_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| TL10 | ["TL10_0_count", "TL10_1_count", "TL10_2_count", "TL10_3_count", "TL10_4_count", "TL10_5_count", "TL10_6_count", "TL10_7_count", "TL10_8_count", "TL10_9_count"] | TL10_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| CL8 | ["CL8_0_count", "CL8_1_count", "CL8_2_count", "CL8_3_count", "CL8_4_count", "CL8_5_count", "CL8_6_count", "CL8_7_count"] | CL8_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| TCL40 | ["TCL40_0_count", "TCL40_1_count", "TCL40_2_count", "TCL40_3_count", "TCL40_4_count", "TCL40_5_count", "TCL40_6_count", "TCL40_7_count", "TCL40_8_count", "TCL40_9_count", "TCL40_10_count", "TCL40_11_count", "TCL40_12_count", "TCL40_13_count", "TCL40_14_count", "TCL40_15_count", "TCL40_16_count", "TCL40_17_count", "TCL40_18_count", "TCL40_19_count", "TCL40_20_count", "TCL40_21_count", "TCL40_22_count", "TCL40_23_count", "TCL40_24_count", "TCL40_25_count", "TCL40_26_count", "TCL40_27_count", "TCL40_28_count", "TCL40_29_count", "TCL40_30_count", "TCL40_31_count", "TCL40_32_count", "TCL40_33_count", "TCL40_34_count", "TCL40_35_count", "TCL40_36_count", "TCL40_37_count", "TCL40_38_count", "TCL40_39_count"] | TCL40_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| WD24 | ["WD24_0_count", "WD24_1_count", "WD24_2_count", "WD24_3_count", "WD24_4_count", "WD24_5_count", "WD24_6_count", "WD24_7_count", "WD24_8_count", "WD24_9_count", "WD24_10_count", "WD24_11_count", "WD24_12_count", "WD24_13_count", "WD24_14_count", "WD24_15_count", "WD24_16_count", "WD24_17_count", "WD24_18_count", "WD24_19_count", "WD24_20_count", "WD24_21_count", "WD24_22_count", "WD24_23_count"] | WD24_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| WE24 | ["WE24_0_count", "WE24_1_count", "WE24_2_count", "WE24_3_count", "WE24_4_count", "WE24_5_count", "WE24_6_count", "WE24_7_count", "WE24_8_count", "WE24_9_count", "WE24_10_count", "WE24_11_count", "WE24_12_count", "WE24_13_count", "WE24_14_count", "WE24_15_count", "WE24_16_count", "WE24_17_count", "WE24_18_count", "WE24_19_count", "WE24_20_count", "WE24_21_count", "WE24_22_count", "WE24_23_count"] | WE24_n | N>0; empirical cell zero retained; all-zero row unassigned NA; absent full category / rank / separation blocks estimation | supplementary full profiles only | supplementary |
| observed_accident_count | observed_accident_count | none | nonnegative count including0; offset input positive; injury source NA not imputed | PPML free log(area) coefficient | core |
| injuries_observed_sum | injuries_observed_sum | none | nonnegative count including0; offset input positive; injury source NA not imputed | PPML free log(area) coefficient | core |
| mean_injuries_per_accident | injuries_observed_sum | injuries_valid_accident_count | nonnegative count including0; offset input positive; injury source NA not imputed | PPML valid-accident offset | supplementary dependent burden |
| mean_annual_observed_accidents_per_fixed_km2 | observed_accident_count | period_years * canonical fixed area | nonnegative count including0; offset input positive; injury source NA not imputed | PPML area-time offset | core |

### 表4 — Explanatory Variable Registry

| variable | unit | reporting_increment | role | limitation |
| --- | --- | --- | --- | --- |
| population_density | persons/km² | 10000 | core candidate | registered monthly population, not people flow |
| elderly_ratio | fraction | 0.1 | core candidate | person-month age stock; omitted middle-age composition |
| children_ratio | fraction | 0.05 | core candidate | person-month age stock; shared denominator |
| osm_road_density | km/km² | 5 | core candidate | OSM2025-01-01 network length, not VKT |
| osm_major_road_ratio | fraction | 0.1 | core candidate | nested Lmajor/L, six original major classes; not speed |
| observed_signal_location_density | locations/km² | 1 original unit; finite changes within observed support only | conditional supplementary; MRT2026 descriptive only | metadata/acquisition dates not observation dates; source coverage incomplete; width3NA; MRT after accident period |
| crosswalk_area_ratio | fraction | 1 original unit; finite changes within observed support only | conditional supplementary; MRT2026 descriptive only | metadata/acquisition dates not observation dates; source coverage incomplete; width3NA; MRT after accident period |
| median_annotated_road_width | m | 1 original unit; finite changes within observed support only | conditional supplementary; MRT2026 descriptive only | metadata/acquisition dates not observation dates; source coverage incomplete; width3NA; MRT after accident period |
| mrt_entrance_buffer_500m_ratio | fraction | 1 original unit; finite changes within observed support only | conditional supplementary; MRT2026 descriptive only | metadata/acquisition dates not observation dates; source coverage incomplete; width3NA; MRT after accident period |
| mrt_entrance_density | locations/km² | 1 original unit; finite changes within observed support only | conditional supplementary; MRT2026 descriptive only | metadata/acquisition dates not observation dates; source coverage incomplete; width3NA; MRT after accident period |
| residential_observed_share | observed fraction of known zoning partition | 0.1 | restricted descriptive / bounds; excluded primary conditional regressions | GradeB / unknown Q /20 bounds include0; not full actual-use composition, no renormalizing five shares or NA-to0; group bounds not regression bounds |
| commercial_observed_share | observed fraction of known zoning partition | 0.1 | restricted descriptive / bounds; excluded primary conditional regressions | GradeB / unknown Q /20 bounds include0; not full actual-use composition, no renormalizing five shares or NA-to0; group bounds not regression bounds |
| industrial_observed_share | observed fraction of known zoning partition | 0.1 | restricted descriptive / bounds; excluded primary conditional regressions | GradeB / unknown Q /20 bounds include0; not full actual-use composition, no renormalizing five shares or NA-to0; group bounds not regression bounds |
| educational_observed_share | observed fraction of known zoning partition | 0.1 | restricted descriptive / bounds; excluded primary conditional regressions | GradeB / unknown Q /20 bounds include0; not full actual-use composition, no renormalizing five shares or NA-to0; group bounds not regression bounds |
| park_green_observed_share | observed fraction of known zoning partition | 0.1 | restricted descriptive / bounds; excluded primary conditional regressions | GradeB / unknown Q /20 bounds include0; not full actual-use composition, no renormalizing five shares or NA-to0; group bounds not regression bounds |

### 表5 — Primary Hypothesis Registry

| contrast_id | hypothesis | outcome | X | model_id | null_restriction | df |
| --- | --- | --- | --- | --- | --- | --- |
| PC01 | H6-1 | rear_end_ratio | osm_major_road_ratio | F-rear_end_ratio-S3-E | beta_major=0 | 1 |
| PC02 | H6-1 | intersection_ratio | osm_major_road_ratio | F-intersection_ratio-S3-E | beta_major=0 | 1 |
| PC03 | H6-2 | intersection_ratio | osm_road_density | F-intersection_ratio-S3-E | beta_road=0 | 1 |
| PC04 | H6-3 | pedestrian_collision_ratio | population_density | F-pedestrian_collision_ratio-S3-E | beta_population=0 | 1 |
| PC05 | H6-4 | T5 | elderly_ratio | M-T5-S3-E | all4 nonreference time coefficients for this X=0 | 4 |
| PC06 | H6-4 | T5 | children_ratio | M-T5-S3-E | all4 nonreference time coefficients for this X=0 | 4 |
| PC07 | H6-5 | observed_accident_count | osm_road_density | P-N-freeA-S3 | beta_osm_road_density=0 | 1 |
| PC08 | H6-5 | observed_accident_count | osm_major_road_ratio | P-N-freeA-S3 | beta_osm_major_road_ratio=0 | 1 |
| PC09 | H6-5 | injuries_observed_sum | osm_road_density | P-J-freeA-S3 | beta_osm_road_density=0 | 1 |
| PC10 | H6-5 | injuries_observed_sum | osm_major_road_ratio | P-J-freeA-S3 | beta_osm_major_road_ratio=0 | 1 |
| PC11 | H6-6 | mean_annual_observed_accidents_per_fixed_km2 | population_density | P-N-areaTime-S3 | beta_population=0 | 1 |

固定6家族／11比較為非方向性候選，由前序探索啟發，非獨立事前確認。T5每個年齡用完整4係數限制，不改為挑單一時段。6.2提案15X×(8A＋4C)＝180問題，Pearson／Spearman共360係數摘要，不當360獨立假說；另105組X共線描述、共享分母與區間／區內檢查、完整T5/C4輪廓，最多19個指定核心散點panel。此次全部未計。

## D. Model Design

### 表6 — Model Specification（主要7模型；完整175列見JSON）

| model_id | outcome | X | objective_weight | offset | free_area_term | district_FE | covariance | role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | intersection_ratio | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | none | none | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |
| F-rear_end_ratio-S3-E | rear_end_ratio | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | none | none | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |
| F-pedestrian_collision_ratio-S3-E | pedestrian_collision_ratio | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | none | none | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |
| M-T5-S3-E | T5 | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | none | none | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |
| P-N-freeA-S3 | observed_accident_count | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | none | gamma log(fixed area), free coefficient | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |
| P-J-freeA-S3 | injuries_observed_sum | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | none | gamma log(fixed area), free coefficient | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |
| P-N-areaTime-S3 | observed_accident_count | ["population_density", "elderly_ratio", "children_ratio", "osm_road_density", "osm_major_road_ratio"] | equal village | log(period_years * fixed area) | none | True | model-compatible score SpatialHAC candidate; HC0/HC1 diagnostics only; final pending | primary |

REG-S1為單X、S2為核心5、S3為核心5＋行政區FE、S4為有限設施；REG與地理S0–S3不同。原碼排序首區作reference，截距加11虛擬變數；LODO重建缺席區dummy。rank或區內常數先登錄，不任意刪X；FE不等於去除所有空間相依或因果混淆。

原比例以各自T/N、N>0，原A8不是八類multinomial；T5五時段長3/8/2/3/8h，06–09不同原早尖峰07–09，非通勤。完整C4保留Other所有已知類、未知15不納Other。T24／TC20／TCL40等留補充完整描述，不擴大正式高維模型。

主樣本保留全部合法正分母里，不全域complete case，不補缺失、不把0改NA或傷者NA填0。2025零事故里仍保留在計數樣本，比例與valid-N offset各自排除；Annual912不是獨立912里。S4保存全樣本baseline與相同有效樣本的baseline／加設施版。N≥10／20只作各outcome分母之敏感度。

Fractional：μ=logistic(Xβ＋區FE)；完整組成π_j=softmax(Xβ_j)，referenceβ=0；PPML總量logμ=Xβ＋γlogA＋區FE；集中logμ=log(tA)＋Xβ＋區FE；受傷比logμ_J=logNvalid＋Xβ＋區FE。所有具體方程仍提案。

## E. Composition Model Validation

### 表7 — Composition Method Validation

| test | family | status | details |
| --- | --- | --- | --- |
| Intercept equal mean composition | composition | Pass | {"absolute_max": 8.057443601217074e-13, "standardized_max": 8.057443601217074e-13} |
| Intercept weighted aggregate composition | composition | Pass | {"absolute_max": 2.3614998845289392e-11, "standardized_max": 2.3614998845289392e-11} |
| Unequal denominators distinct estimands | composition | Pass | None |
| J2 equal finite stationary | composition | Pass | {"optimizer_success": true, "score_max_per_weight": 1.8294981270668606e-12, "minimum_H_eigen_per_weight": 0.12847624066235588, "H_condition": 1.8445416850895864, "max_abs_parameter": 0.5275495479667293, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Optimization terminated successfully.", "iterations": 10} |
| J2 equal prediction closure | composition | Pass | None |
| J2 weighted finite stationary | composition | Pass | {"optimizer_success": false, "score_max_per_weight": 1.5017085682671845e-12, "minimum_H_eigen_per_weight": 0.12293783581045654, "H_condition": 1.9245291106355502, "max_abs_parameter": 0.5812200290508351, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Desired error not necessarily achieved due to precision loss.", "iterations": 10} |
| J2 weighted prediction closure | composition | Pass | None |
| Binary composition / fractional | composition | Pass | {"absolute_max": 2.220446049250313e-16, "standardized_max": 2.220446049250313e-16} |
| Binary weighted / grouped | composition | Pass | {"absolute_max": 6.007194741641797e-12, "standardized_max": 6.007194741641797e-12} |
| J3 equal finite stationary | composition | Pass | {"optimizer_success": true, "score_max_per_weight": 7.961254340956477e-12, "minimum_H_eigen_per_weight": 0.05112913202625237, "H_condition": 7.10581842314964, "max_abs_parameter": 0.4647766168020924, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Optimization terminated successfully.", "iterations": 12} |
| J3 equal prediction closure | composition | Pass | None |
| J3 weighted finite stationary | composition | Pass | {"optimizer_success": false, "score_max_per_weight": 2.6999147362261054e-12, "minimum_H_eigen_per_weight": 0.05112913202666887, "H_condition": 7.105818423048642, "max_abs_parameter": 0.4647766168175002, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Desired error not necessarily achieved due to precision loss.", "iterations": 13} |
| J3 weighted prediction closure | composition | Pass | None |
| Equal denominators equivalent predictions | composition | Pass | {"absolute_max": 1.6631140908884845e-11, "standardized_max": 1.6631140908884845e-11} |
| J4 equal finite stationary | composition | Pass | {"optimizer_success": true, "score_max_per_weight": 2.832084104268754e-13, "minimum_H_eigen_per_weight": 0.03266103440480858, "H_condition": 8.592677962729493, "max_abs_parameter": 0.6469232979907938, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Optimization terminated successfully.", "iterations": 17} |
| J4 equal prediction closure | composition | Pass | None |
| J4 weighted finite stationary | composition | Pass | {"optimizer_success": false, "score_max_per_weight": 4.1535885730469036e-11, "minimum_H_eigen_per_weight": 0.029682146077777263, "H_condition": 9.335510890667049, "max_abs_parameter": 0.6608353380492974, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Desired error not necessarily achieved due to precision loss.", "iterations": 16} |
| J4 weighted prediction closure | composition | Pass | None |
| Reference prediction invariance | composition | Pass | {"absolute_max": 4.2656472798441314e-10, "standardized_max": 4.2656472798441314e-10} |
| Category permutation invariance | composition | Pass | {"absolute_max": 1.6653345369377348e-16, "standardized_max": 1.6653345369377348e-16} |
| Single alternate optimizer | composition | Pass | {"absolute_max": 3.235153811509406e-10, "standardized_max": 3.235153811509406e-10} |
| Grouped multinomial vs expanded events | composition | Pass | {"absolute_max": 2.4051637348421195e-09, "standardized_max": 2.4051637348421195e-09} |
| Composition objective gradient | composition | Pass | {"absolute_max": 1.6354629872594728e-09, "standardized_max": 1.5397518370505953e-10} |
| Composition Hessian cross-category blocks | composition | Pass | {"absolute_max": 3.1460878346933896e-10, "standardized_max": 1.2777729871181956e-11} |
| Observed zero cells retained | composition | Pass | None |
| J5 equal finite stationary | composition | Pass | {"optimizer_success": true, "score_max_per_weight": 1.9359134665701086e-12, "minimum_H_eigen_per_weight": 0.021306583409505628, "H_condition": 11.418677175501168, "max_abs_parameter": 0.547292349521419, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Optimization terminated successfully.", "iterations": 18} |
| J5 equal prediction closure | composition | Pass | None |
| J5 weighted finite stationary | composition | Pass | {"optimizer_success": false, "score_max_per_weight": 1.9413696524123144e-12, "minimum_H_eigen_per_weight": 0.021529384967708624, "H_condition": 10.96255906563566, "max_abs_parameter": 0.5210829920409096, "stationary": true, "finite_reliable_point": true, "inference_eligible_curvature": true, "failure_reason": null, "message": "Desired error not necessarily achieved due to precision loss.", "iterations": 22} |
| J5 weighted prediction closure | composition | Pass | None |
| Absent category rejected | composition | Pass | {"rejected": true, "reason": "Entirely absent category; no finite identified estimate"} |
| Rank deficiency rejected | composition | Pass | {"rejected": true, "reason": "Rank-deficient / invalid design"} |
| Known separation not marked reliable finite estimate | composition | Pass | {"optimizer_success": true, "score_max_per_weight": 2.3384031793812387e-11, "minimum_H_eigen_per_weight": 2.3383961433864897e-11, "H_condition": 1.0000060177719912, "max_abs_parameter": 24.478964719572787, "stationary": true, "finite_reliable_point": false, "inference_eligible_curvature": false, "failure_reason": "nonstationarity / separation candidate / weak curvature / rank or parameter growth; retain failure, no silent remedy", "message": "Optimization terminated successfully.", "iterations": 34} |

等里目標為Σ_iΣ_j p_ijlogπ_ij；trial加權為乘N_i。非reference score為w_iX_i(p_ij−π_ij)，H_jk=Σ_iw_iπ_ij(δ_jk−π_ik)X_iX_i′；使用category-major順序。T5 reference為日間09–17，C4為Other。穩定logsumexp，不向零格加epsilon，不合併類別。沒有全樣本類別、rank或separation失敗均保留原因。

人工案例涵蓋intercept closed form、相等／不等N、二類與fractional比較、J3/4/5、零格、reference／類別順序、有限差分、closure、事件展開點估計參考與失敗案例。加權C4與3,986筆人工事件展開預測最大差約2.4052e−9；不能因此把事件加權當等里目標。

### 表8 — Marginal Effect Validation（人工，非臺北效果）

| model | analytical_effect | numeric_error | closure | Delta_variance | status |
| --- | --- | --- | --- | --- | --- |
| fractional | [0.1099146530511758] | {"absolute_max": 2.980227176152539e-12, "standardized_max": 2.980227176152539e-12} | nan | [0.00012057110536144485] | Pass within synthetic fixture |
| grouped | [0.11542728623262963] | {"absolute_max": 1.971450780402506e-12, "standardized_max": 1.971450780402506e-12} | nan | [0.00010574395832223937] | Pass within synthetic fixture |
| OLS | [0.11099079871763019] | {"absolute_max": 3.878009025015672e-13, "standardized_max": 3.878009025015672e-13} | nan | [0.00012686833853609643] | Pass within synthetic fixture |
| composition4 | [0.00889447875433395, -0.1466681935804051, 0.14156408901485135, -0.003790374188780239] | {"absolute_max": 4.799771691210708e-13, "standardized_max": 4.799771691210708e-13} | -3.9898639947466563e-17 | [0.0001346283485908152, 0.00015398442282964935, 0.00010890438490965811, 7.804777472852025e-05] | Pass within synthetic fixture |
| composition4_weighted | [0.017536282286480905, -0.15335654877473848, 0.14298368230765302, -0.007163415819395438] | {"absolute_max": 1.3308798507694064e-13, "standardized_max": 1.3308798507694064e-13} | 8.673617379884035e-18 | [7.72375920971229e-05, 9.439936865259253e-05, 8.311838241874423e-05, 6.212742678102145e-05] | Pass within synthetic fixture |
| composition5 | [-0.037364272099734884, 0.03734193866660213, 0.030743320610238652, -0.07715506526865476, 0.046434078091548835] | {"absolute_max": 2.6334490144108713e-13, "standardized_max": 2.6334490144108713e-13} | -2.0816681711721685e-17 | [8.286572622403426e-05, 6.210725531156591e-05, 0.00010088816032240345, 0.00011984728091802069, 5.7483117156152955e-05] | Pass within synthetic fixture |
| PPML | [1.6241242136010243] | {"absolute_max": 8.72573124865994e-11, "standardized_max": 1.586907578840757e-11} | nan | [0.06882745695804918] | Pass within synthetic fixture |
| composition5_weighted | [-0.042738538744330805, 0.03877308012456537, 0.02940547600552547, -0.06790479704633405, 0.04246477966057401] | {"absolute_max": 3.101997825272207e-13, "standardized_max": 3.101997825272207e-13} | 0.0 | [9.235000198035103e-05, 4.341747891988108e-05, 7.163371376680222e-05, 5.70033945451328e-05, 5.0467653317296986e-05] | Pass within synthetic fixture |

Fractional導數μ(1−μ)β；composition導數π_j(β_j−Σπ_lβ_l)；count導數μβ。組成全類AME和0，Delta使用完整參數Jacobian與跨類V。平均權重與目標函數權重分開；報告增量的局部pp導數不等同非線性有限改變。count報exp(βΔ)及條件期望計數百分差，非個人風險。

## F. Count Model Validation

| test | family | status | details |
| --- | --- | --- | --- |
| Poisson intercept equals sample mean | count | Pass | {"absolute_max": 1.5987211554602254e-14, "standardized_max": 3.0707729276546947e-15} |
| PPML independent package prediction | count | Pass | {"absolute_max": 7.785020628148231e-09, "standardized_max": 6.160056929218939e-10} |
| Offset units preserve fitted expected counts | count | Pass | {"absolute_max": 7.840968763161982e-09, "standardized_max": 6.204327036291257e-10} |
| Offset intercept shifts correctly | count | Pass | {"absolute_max": 3.34802408019641e-10, "standardized_max": 2.4233806388475187e-11} |
| Valid accident offset legal | count | Pass | None |
| PPML objective score | count | Pass | {"absolute_max": 8.485216085318825e-09, "standardized_max": 3.4193429573068656e-11} |
| PPML Hessian | count | Pass | {"absolute_max": 7.879378927100333e-09, "standardized_max": 1.3472556798607982e-11} |
| Offset zero rejected | count | Pass | None |
| Negative count rejected | count | Pass | None |
| Rank deficiency rejected | count | Pass | None |
| NB2 alpha part of parameter vector | count | Pass | {"optimizer_success": false, "alpha_positive": true, "H_condition": 3.394483197885742, "inference_eligible_curvature": false} |
| NB2 full score incl alpha | count | Pass | {"absolute_max": 5.064997097386609e-09, "standardized_max": 5.064997097386609e-09} |
| NB2 full Hessian incl mean-dispersion cross-block | count | Pass | {"absolute_max": 1.5917279938548745e-08, "standardized_max": 1.0912435034745503e-10} |
| NB2 per-row score sum | count | Pass | {"absolute_max": 6.950893705189183e-14, "standardized_max": 6.950893705189183e-14} |
| Nonfinite / nonconvergence handling | count | Pass | {"optimizer_success": false, "score_max_per_weight": 0.0, "minimum_H_eigen_per_weight": 1.0, "H_condition": null, "max_abs_parameter": null, "stationary": true, "finite_reliable_point": false, "inference_eligible_curvature": false, "failure_reason": "nonstationarity / separation candidate / weak curvature / rank or parameter growth; retain failure, no silent remedy"} |
| Count conditional mean ratio | count | Pass | {"absolute_max": 6.661338147750939e-16, "standardized_max": 5.699292655521342e-16} |

PPML score=X(Y−μ)、H=ΣμXX，固定offset不加觀測事故權重。人工截距均數、零計數、合法非負、offset單位／截距等價、有效事故offset與導數皆核對。完整NB2 score／H包含alpha；最初獨立物件在logalpha座標、保存結果在alpha，改用同一自然alpha座標後通過；未放寬原1e−6／1e−5容許值，也未重fit。

**NB2人工擬合有未收斂警告，故本單元不推薦其正式空間推論，亦不以固定alpha GLM冒充估alpha成功。** 保存alpha約0.83233只屬未通過收斂資格的人工輸出。未來4個NB候選須再驗證，且需明確使用保存的matched PPML起始beta＋固定正alpha起點，避免預算外隱藏Poisson refit。

R1以密度X與自由logA描述總量，R2以面積時間offset描述集中，R3原P／L／Lmajor與自由A為有限函數形式對照。共同1/A、人口分母、J=Nvalid×mean與巢狀Lmajor/L均保留；offset不能消除所有機械關聯。logP−logA等代數等價改寫不算獨立穩健。自由gamma vs1只補充診斷，不依結果切換研究目標。

## G. Spatial Inference Validation

### 表9 — Spatial Covariance Validation（人工）

| model | status | score_dimension | H_dimension | kernel | minimum_eigenvalue | H_condition | HC0_diag | SHAC_diag | sum_score_no_extra_n | wald_artificial | inference_limitation | reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fractional | Validated with limitations | [120, 3] | [3, 3] | Wendland; artificial cutoff1000m | 0.0013097827221451315 | 1.776153418329879 | [0.0018467916386837129, 0.0023301205289369843, 0.003076791293511572] | [0.0021026512896402906, 0.002357948275644445, 0.0025279507670811613] | True | None | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| grouped | Validated with limitations | [120, 3] | [3, 3] | Wendland; artificial cutoff1000m | 0.0008379944374127373 | 1.8174798806724228 | [0.0013161120227775224, 0.0017132956835762335, 0.002025328233490967] | [0.0012496308849769657, 0.0021246632530881704, 0.0017354084109464476] | True | None | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| OLS | Validated with limitations | [120, 3] | [3, 3] | Wendland; artificial cutoff1000m | 7.547789507225717e-05 | 1.7772301123597245 | [0.0001065524591742662, 0.0001256702318671402, 0.00017652316107332914] | [0.00012106404614165219, 0.00012686833853609643, 0.00014686922227149645] | True | None | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| composition4 | Validated with limitations | [120, 9] | [9, 9] | Wendland; artificial cutoff1000m | 0.0008910294547808674 | 8.592677962729493 | [0.0034432602471653473, 0.006979942659421366, 0.0033104930474772854, 0.003815300900395852, 0.007931102374203592, 0.005663800232199962, 0.0033164832646851374, 0.005376736593191911, 0.005276751394803582] | [0.002873475663085714, 0.007645302742750483, 0.0022177354753722023, 0.005048254074362002, 0.006994775944237518, 0.00434450004857891, 0.004749417343703286, 0.003924890014195585, 0.005594728279271087] | True | {"W": 145.36740029608444, "df": 3, "p_value": 2.6302740830681153e-31, "inference": "asymptotic model-based, subject to covariance assumptions"} | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| composition4_weighted | Validated with limitations | [120, 9] | [9, 9] | Wendland; artificial cutoff1000m | 0.0004290387099991835 | 9.335510890667049 | [0.0029488724775193426, 0.006142850129210219, 0.0036819571057865384, 0.002552328710040527, 0.004684713352131848, 0.003919246356194377, 0.0026059434601127993, 0.004463717634301601, 0.0034812894650594482] | [0.002219496317691297, 0.005739196733531957, 0.002503978600194741, 0.0032957223960390367, 0.004305481449317532, 0.002761605979592337, 0.0034723748264820268, 0.004230344656282025, 0.002886109159638555] | True | {"W": 180.1775937210394, "df": 3, "p_value": 8.074464160472841e-39, "inference": "asymptotic model-based, subject to covariance assumptions"} | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| composition5 | Validated with limitations | [120, 12] | [12, 12] | Wendland; artificial cutoff1000m | 0.0005032486460952563 | 11.418677175501168 | [0.003713803896351142, 0.005506307019965832, 0.005568589958201723, 0.003935861659425184, 0.006876875422928708, 0.0054362864475999435, 0.004120896909897464, 0.007023922563569524, 0.006851097779701011, 0.003820616654825369, 0.007081041962398589, 0.004442861643427711] | [0.00411346219865046, 0.0046840646663888295, 0.006598956912388559, 0.005862389580500972, 0.005857311196119813, 0.005446454109241098, 0.0025882355430823403, 0.006244420648457243, 0.008457346459190771, 0.002730538317992206, 0.004164321636159746, 0.004001957721613653] | True | {"W": 114.98591273120854, "df": 4, "p_value": 6.2839088125406936e-24, "inference": "asymptotic model-based, subject to covariance assumptions"} | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| PPML | Validated with limitations | [160, 3] | [3, 3] | Wendland; artificial cutoff1000m | 0.0009104039634675558 | 3.6076959972174234 | [0.0010771717753905643, 0.0034231541981577475, 0.002634582167485337] | [0.001073529233204304, 0.0024753631997757, 0.002824569496869765] | True | None | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |
| NB2 | Requires further validation | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | NB2 curvature/convergence failure |
| composition5_weighted | Validated with limitations | [120, 12] | [12, 12] | Wendland; artificial cutoff1000m | 0.0004019142336558724 | 10.96255906563566 | [0.0025400366641641497, 0.0037392021640488405, 0.004054477091038275, 0.0026443144199929697, 0.0045458358323816565, 0.003695487981284317, 0.0021021042677508233, 0.0036767202120296183, 0.003058688771928746, 0.002405937212267129, 0.004280041087011198, 0.0032707672672308277] | [0.0020596995585865497, 0.0038525703495514815, 0.0038097931850281106, 0.003775140181860716, 0.004485531886297684, 0.003776894484590783, 0.0015462286496537988, 0.0039267133787760835, 0.0033993937169469776, 0.001963997023154181, 0.003096259494837776, 0.002624700633483266] | True | {"W": 150.13080228063387, "df": 4, "p_value": 1.9085241633818073e-31, "inference": "asymptotic model-based, subject to covariance assumptions"} | Matrix and propagation validation only; finite city asymptotic assumptions not established | nan |

### 表10 — Spatial Method Options

| method | benefit | assumptions | technical_status | cost | recommendation |
| --- | --- | --- | --- | --- | --- |
| Wendland1000m | compact PSD kernel candidate | valid score and weak spatial process / asymptotic approximation | 8 compatible synthetic model/objective fixtures; NB2 withheld | covariance only | primary proposal; pending |
| Bartlett500/1000/2000m | bounded conventional comparison | radial2D PSD not guaranteed; check every V | kernel boundary / same-point tested; invalid V blocks p | covariance only | bounded comparison; no clipping |
| HC0/HC1 | independent-row benchmark | does not handle spatial cross-products | artificial HC0 equivalence / HC1 design only | 14runs proposal | not labeled spatial robust |
| 12district cluster | within-district score aggregation | few independent clusters questionable | no validated small-cluster production inference here | 7runs conditional | limited sensitivity only |
| descriptive point only | preserves valid observed-period projection | legal finite point estimate | fallback after inference failure | no extra fit | no SE/CI/p if invalid |

沿用原EPSG3826代表點、456個ID與Queen／Queen-like／KNN4／KNN8，不修幾何、不重估座標。僅按500／1000／2000m計outcome-blind鄰居資格。距離是代表點歐氏距離，非邊界或交通網距離；原Queen有3孤立里與4連通成分。

使用未正規化sum-score：V=H⁻¹[Σ_ijK_ij s_i s_j′]H⁻ᵀ，不額外乘除N。檢查shape、finite、對稱、非負variance、PSD、rank及condition；不pinv、clip eigen或負variance歸0。完整參數V需可逆；組成AME全J閉合造成的已知rank不足，不拿來逆出全J獨立檢定。T5 Wald用非reference4限制的滿rank矩陣。

驗證包含對角K=HC0、獨立雙迴圈outer products、相同點／cutoff／遠點、排列／單位不變、各score、fullH、負特徵值／奇異／病態／不對稱拒絕與AME Delta。這些是算式資格，無法建立有限456里／單市／12區之coverage或一致性。核函數與頻寬不依真實效果、p或SE選擇。

## H. Multiple Testing and Robustness

### 表11 — Robustness Matrix

| dimension | spec | models | refits | sample_change | estimand_change | interpretation |
| --- | --- | --- | --- | --- | --- | --- |
| Annual | 2024 and2025 separate | 7 | 14 | True | different period; B1 annual, B2/B3 repeated fixed sources | Not panel912 independent; compare effect values and intervals, not difference of significance |
| LODO | 12 fixed districts once each | 7 | 84 | True | retained-city projection | fixed core spec, rebuild dummies; influence, not predictive CV or12 independent CI |
| low denominator | own N>=10 /20 | 4 | 8 | True | restricted supported villages | No outcome-effect-selected threshold |
| spatial source | S1/S2/S3 available3A+3counts only | 6 | 18 | True | assignment/measurement population; canonical vs historical area qualified | Conditional18 ceiling; full T5/C4 alternatives unavailable, no newGIS |
| R20 | only explicitTrue10 excluded,Unknown418 kept | 3 | 3 | True | record inclusion policy | Existing C counts only; no allpotentialR20 claim |
| covariance only | 2kernels×3bands×7primary=42; HC0/HC1×7=14; districtcluster×7=7 | 7 | 0 | False | False | 63covariance runs ceiling includes base; no beta changes. Invalid matrices retained without inferred p |
| matched facilities / weighting / form | bounded6.3/6.4 supplementary registries | 41supplementary base fits | included base48; not extra | S4 matched sample; weighted objective distinct target | explicit per spec | No Cartesian combinations or all-pairs models |

Holm提案固定11比較、FWER .05，條件是原模型式p值有效；可以相依，不能修復無效空間p。NA檢定原位置保留，校正內用明示保守1作placeholder，actual／adjusted仍NA；不縮小家族或替換T5全域假說。補充／探索分開，180組探索不自動變正式p家族；FDR需另定家族與相依條件。

未來殘差Moran：Queen主、其餘三W對照；按實際模型樣本取誘導子圖並重row-standardize，孤立0權重與成分、ID對應完整保存。不造鄰居、不自動做iid殘差置換推論。3scalar＋T5全5closure殘差＋3counts共11向量×4W＝44診斷提案，不把5組成殘差當獨立證據。

LODO對7主模型逐12區共84次，重建dummy、固定研究概念，非預測CV或12個獨立CI。Annual各年度真B1、固定B2/B3與晚期MRT限制並列；不能以一個p<.05另一個>.05推差異。S1–S3只用既有相容分子／分母／面積／環境；完整T5/C4只有S0。R20只用現成C、排明確True10留Unknown418。不做全排列／結果挑規格。

### 表12 — Model Failure Policy

| failure | detection | authorized_response | human_approval |
| --- | --- | --- | --- |
| missing or0 own N | record ownT/N/sample eligibility | exclude only outcome/spec-specific invalid row; keep dataset row | new imputation/threshold requires approval |
| nonpositive offset | positive finite domain before log | do not log0; retain count-zero where offsetpositive | new offset or adding pseudocount requires approval |
| rank / within constant / absent category | design rank and grouped category support | return blocked; record full proposed design, no automatic variable/category deletion | revision required |
| separation / nonconvergence / parameter growth | optimizer flags, stationary score, curvature, parameter limit | preserve failure and diagnostic; no result-based restarts | new optimizer/regularization requires new plan |
| ill-conditioned H | min eigen and condition limit | no inverse/pinv or inference; qualified points only if legal | method revision |
| invalid covariance | finite/symmetric/diag/eigen/rank checks | block CI/p/AME uncertainty; no clipping/SE0 | kernel/bandwidth change beyond frozen comparison requires approval |
| singular restriction | RVR rank / positive eigen | NA Wald and family slot retained | do not replace hypothesis |
| invalid predictions / closure | range/finite/simplex tolerance | block model; retain outputs and error | implementation fix versioned, no tolerance relaxation |
| unauthorized model/spec/budget | scope gate and exact modelID + fit ledger | reject before fit; checkpoint and stop dependent action | explicit authorization |
| source/hash mismatch | fixedpins and expected hashes | stop dependent processing; preserve old expected | investigate before revision |
| actual fit/result-dependent change | version/history/seen-data record | no new models without revised protocol | required |

## I. Workload and Final Method Recommendation

### 表13 — Future Model Budget

| unit | main_fits | supplementary_fits | sensitivity_fits | conditional_subset | total_fit_ceiling | covariance_only_runs | execution_authorized |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6.3 | 4 | 28 | 0 | 0 | 32 | 0 | False |
| 6.4 | 3 | 13 | 0 | 0 | 16 | 0 | False |
| 6.5 | 0 | 0 | 127 | 18 | 127 | 63 | False |

### 表14 — Method Recommendation

| method | point_estimation | numerical_inference | substantive_inference | role | limitation | student_specific_method_approved | recommendation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OLS | Validated on synthetic fixtures | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | bounded baseline only | linear fractions may predict outside[0,1] | False | candidate within qualified scope |
| Fractional Logit | Validated on synthetic fixtures | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | primary original scalar fractions | equal-village QMLE; original ratio not event Bernoulli iid | False | candidate within qualified scope |
| Grouped Binomial | Validated on synthetic fixtures | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | denominator-weighted supplement | different estimand; trials not proof independence | False | candidate within qualified scope |
| Quasi-Binomial | Not separate point estimator | Scale API only; not independent spatial estimator | Conditional and pending; not established by synthetic tests | dispersion diagnostic only | Pearson scale is not a distinct true likelihood / spatial correction | False | candidate within qualified scope |
| Multivariate fractional softmax | Validated on synthetic fixtures | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | primary T5 age globals; supplementaryC4 | fullscore/H/AME validated on artificial cases, not finite-city coverage | False | candidate within qualified scope |
| PPML | Validated on synthetic fixtures | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | primary burden and concentration | mean conditions; variance need not equal mean; area not exposure | False | candidate within qualified scope |
| NB2 estimated alpha | Not reliably converged; deferred | Blocked by optimizer nonconvergence; no NB2 spatial/AME claim | Conditional and pending; not established by synthetic tests | deferred sensitivity candidate; no reliable inference in current fixture | joint natural-alpha score/H derivatives passed, but saved optimizer did NOT converge; spatial/AME validation withheld, no extra optimizer search | False | candidate within qualified scope |
| GLM NB fixed alpha | Validated on synthetic fixtures | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | artificial reference only | fixed assumption not estimated dispersion | False | candidate within qualified scope |
| SpatialHAC Wendland | Not separate point estimator | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | proposed covariance primary | matrix arithmetic valid on fixtures, model/process asymptotic conditions unproven | False | candidate within qualified scope |
| SpatialHAC Bartlett | Not separate point estimator | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | bounded covariance comparison | radial matrix may fail PSD; block affected inference | False | candidate within qualified scope |
| District cluster12 | Not separate point estimator | Score sandwich / Delta / Wald fixtures validated where covariance admissible | Conditional and pending; not established by synthetic tests | limited covariance sensitivity | few clusters; no validated small-cluster correction | False | candidate within qualified scope |

### 表15 — Pending Human Decisions

| decision | suggested_choice | supporting_evidence | limitation | approval_required |
| --- | --- | --- | --- | --- |
| specific outcome/X and primary11 tests | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| REG-S3 FE and matched sample | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| full T5/C4 method adoption and references | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| PPML/NB and offset/free area roles | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| SpatialHAC kernel and bandwidths / covariance fallback | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| process inference assumptions and CI/Wald | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| Holm fixed11 and NA policy | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| 175futurefit ceiling /63covruns | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| final protocol proposed_v1_0 | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |
| explicit Unit6.2 execution authorization | 審閱proposed_v1_0與具體Registry後採決 | 人工方法／原資料資格／反證完整保存 | 無真實直接關聯；不代表模型假設或有限空間推論成立 | True |

合計175fit為有界上限，含18來源資格條件式及4NB方法條件式，非全部已可進入正式研究。63covariance-only已含7個主模型×2kernels×3bands共42、HC0／HC1共14、12districtcluster共7；點估計不隨covariance改變。未來實作每fit需唯一modelID、精確樣本／X／offset／weights與輸入SHA，停止／失敗也留記錄；不為每個hypothesis、AME或頻寬重fit。

本次34保守計費嘗試的明細：fractional9、composition17、count8（含原NB內部Poisson1）、額外Spatialfit0。2次composition在類別／rank檢查即拒絕，32次實際估計含解析OLS1；其餘31數值優化。NB內部初始化事後由保存呼叫與已安裝原始碼確認並補登，未假稱事前個別instrument。未重做已保存模型。技術驗證不以成功收斂次數當研究成功率。

## J. Technical Delivery and Human Review

### 表16 — Final Execution Status

| status | result |
| --- | --- |
| Chapter5學生驗收／F+／01–07 | Approved within respective scopes; teacher/team unconfirmed |
| Existing variables deleted / new substantive | 0 /0 |
| New clustering / original refits | 0 /0 |
| Synthetic estimator calls / charged attempts | 32 /34 (2precheck rejections;31optimizer invocations) |
| Real correlations / models / residuals | 0 /0 /0 |
| Numerical checks / data+authorization checks | 139 /93 (including21 authorization negatives) |
| Composition method / SpatialHAC | Numerical fixtures qualified; model-based substantive inference and adoption pending; NB2 spatial withheld |
| Final statistical protocol approved /6.2 execution | False /False |
| Git writes / live remote | 0 /Unverified; no fetch |
| Human review / next action | Pending /STOP |

### 正式Notebook乾淨執行

| path | clean_kernel | kernel | code_cells | embedded_PNG | errors | actual_research_fit_calls | synthetic_fit_calls_this_review | seconds | sha256 | no_packages_or_security_changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| finding/taipei_association_research_design_method_validation.ipynb | True | DSSI Urban Crash | 30 | 20 | 0 | 0 | 0 | 8.464653730392456 | 1e613bc4765b04631bb48f54d9890b143e7bb17a087d9137df4f782f2cea0266 | True |


正式[Notebook](../finding/taipei_association_research_design_method_validation.ipynb)保留教師Background順序、套件、原處理層實際前十筆、所有使用變數摘要及The actual analysis starts below。28研究章節／20新PNG；乾淨review只讀輸出，fit0；不產生HTML或安裝環境。原資料以既有`__MISSING__`token讀為NA；首次一般讀法未識別此token導致資格斷言失敗，修正讀法後重核，資料bytes不變。類別摘要分母為全部非缺失，SD ddof1、linear quantile。

獨立數值以closed form、中心差分、獨立套件與巢狀雙迴圈核對，不以重叫同helper自證。另直接讀CSV逐里核對T/N、九組成closure／年度加總、NA、樣本與21授權拒絕。原Validator不改、3,033斷言通過後僅舊Git-session guard觸發；因學生已提交U58至新HEAD，該歷史guard不等於資料失敗，另用本次Git baseline核對。舊expected未換成新觀測hash。

Method Helpers在`finding/association_methods/`，不含import-time資料讀取或fit；人工runner不讀真實事故／環境資料。NPZ明示人工且不可pickle載入；保存完整score、H、參數、預測、case、warnings及ledger。固定數值容許誤差不放寬，NB參數座標錯配與其未收斂分別記錄。

PROJECT只更新首組focus／constraints與追加Unit6.1歷史／資料索引／貢獻待確認；保留原題目歷史、所有舊內容與三共同作者。DA詹明翰、DE謝子詮、PM曾翊涵為預定工作責任，不推定個別人工完成。Git維持`main`與本次起始`f5ccbd666e4e8da9cc443bef6c3414f291f7c277`，stage空；學生本機已提交U58不代表已驗證即時遠端推送。本次不fetch或stage／commit／push／reset／換分支。

ModeA既有Windows DSSI kernel，無套件／環境／ACL／安全變更；FullModeB／跨機器未驗證，原固定ZIP及授權依賴保持。完整[方法提案](../finding/assets/taipei_association_research_design_method_validation/chapter6_association_protocol_proposed_v1_0.json)、[交接](../finding/assets/taipei_association_research_design_method_validation/unit62_handoff.json)、[manifest](../finding/assets/taipei_association_research_design_method_validation/delivery_manifest.json)列精確SHA。manifest自身與兩份同內容敘述報告排除以免循環；其餘正式程式／Notebook／JSON／CSV／NPZ／PNG及PROJECT逐檔bytes／SHA。

### 78項驗收


| number | criterion | status | evidence | qualification |
| --- | --- | --- | --- | --- |
| 1 | Unit 5.8 最終學生審查正確登錄 | Pass | unit58_final_student_review.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 2 | Chapter 5 最終學生驗收登錄 | Pass | unit58_final_student_review.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 3 | Revision 3.0 正式採用 | Pass | research_framework_revision_3_0_approved.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 4 | 新 RQ 及修訂 RQ5 正確 | Pass | research_framework_revision_3_0_approved.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 5 | 新研究題目核准範圍正確 | Pass | research_framework_revision_3_0_approved.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 6 | Finding 01–06 原範圍保持 | Pass | unit58_final_student_review.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 7 | Finding 07 有條件採用 | Pass | research_finding_07_approved.json | 本次明示學生核准及原範圍；教授／全組與具體Chapter6統計契約未推定。 |
| 8 | Unit 5.8 勘誤正確引用 | Pass | research_finding_07_approved.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 9 | 原資料 SHA 核對 | Pass | protected_artifact_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 10 | 原正式研究成果保持 | Pass | unit61_final_independent_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 11 | 所有既有研究變數保持 | Pass | unit61_independent_data_verification.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 12 | Outcome Registry 完成 | Pass | association_outcome_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 13 | Explanatory Variable Registry 完成 | Pass | association_explanatory_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 14 | 原分子分母契約核對 | Pass | unit61_independent_data_verification.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 15 | TL10 分母契約核對 | Pass | TL10_denominator_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 16 | 等里估計目標明確 | Pass | association_estimand_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 17 | 事故加權估計目標明確 | Pass | association_estimand_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 18 | 有限資料描述與模型式推論區分 | Pass | statistical_inference_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 19 | 六組核心假說具體化 | Pass | association_hypothesis_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 20 | 主要檢定項目明確 | Pass | primary_contrast_registry.csv | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 21 | 探索性分析範圍固定 | Pass | exploratory_association_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 22 | 模型規格具研究意義 | Pass | association_model_specification_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 23 | 行政區固定效果契約 | Pass | association_sample_contract.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 24 | 有效樣本及缺失政策 | Pass | association_sample_contract.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 25 | Matched-sample comparison | Pass | association_sample_contract.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 26 | 低事故分母政策 | Pass | association_sample_contract.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 27 | Fractional Logit 方法驗證 | Pass | fractional_response_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 28 | Grouped Binomial 方法驗證 | Pass | fractional_response_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 29 | OLS 基準方法驗證 | Pass | fractional_response_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 30 | Quasi-Binomial 限制明確 | Pass | fractional_response_method_validation.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 31 | 等里組成模型驗證 | Pass | multivariate_fractional_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 32 | 加權組成模型驗證 | Pass | multivariate_fractional_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 33 | 組成 score 及 Hessian 驗證 | Pass | composition_gradient_hessian_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 34 | 組成預測合法 | Pass | multivariate_fractional_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 35 | 組成 AME 正確 | Pass | association_marginal_effect_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 36 | 組成模型失敗規則 | Pass | model_failure_policy.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 37 | PPML 方法驗證 | Pass | count_model_method_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 38 | NB2 方法驗證 | Pass | count_model_method_validation.json | 稽核完成：NB2自然alpha導數Pass，但人工估計未收斂，NB2空間／AME推論Blocked；其他列明模型分別核對。 |
| 39 | Count score 及 Hessian 驗證 | Pass | count_model_method_validation.json | 稽核完成：NB2自然alpha導數Pass，但人工估計未收斂，NB2空間／AME推論Blocked；其他列明模型分別核對。 |
| 40 | Area Offset 契約 | Pass | common_denominator_model_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 41 | Valid-accident Offset 契約 | Pass | common_denominator_model_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 42 | 面積比例假設診斷設計 | Pass | common_denominator_model_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 43 | 共同分母問題規格 | Pass | common_denominator_model_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 44 | 無代數等價模型誤用 | Pass | common_denominator_model_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 45 | 效果量及 AME 契約 | Pass | association_marginal_effect_contract.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 46 | 地理座標及距離契約 | Pass | spatial_geometry_readiness.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 47 | 空間 kernel 驗證 | Pass | spatial_hac_synthetic_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 48 | 空間 sandwich 驗證 | Pass | spatial_hac_synthetic_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 49 | 各模型 score 相容性 | Pass | spatial_hac_synthetic_validation.json | 稽核完成：NB2自然alpha導數Pass，但人工估計未收斂，NB2空間／AME推論Blocked；其他列明模型分別核對。 |
| 50 | Covariance 合法性檢查 | Pass | spatial_hac_synthetic_validation.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 51 | 空間推論降級方案 | Pass | method_validation_decision_matrix.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 52 | Wald test 契約 | Pass | statistical_inference_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 53 | Delta Method 驗證 | Pass | association_marginal_effect_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 54 | Holm adjustment 驗證 | Pass | multiple_testing_synthetic_validation.json | 列明人工數值案例通過；不等於真實資料可推論、有限樣本coverage或方法採用已核准。 |
| 55 | 核心與探索性推論區分 | Pass | multiple_testing_protocol.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 56 | 空間殘差診斷契約 | Pass | association_robustness_protocol.json | 僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。 |
| 57 | LODO 設計 | Pass | association_robustness_protocol.json | 僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。 |
| 58 | 年度穩健性設計 | Pass | association_robustness_protocol.json | 僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。 |
| 59 | 替代空間規格契約 | Pass | association_robustness_protocol.json | 僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。 |
| 60 | 有限敏感度矩陣 | Pass | association_robustness_protocol.json | 僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。 |
| 61 | 模型停止及失敗規則 | Pass | model_failure_policy.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 62 | 未來模型數量預算 | Pass | chapter6_model_budget.csv | 僅有限計畫；18空間替代資料資格與4NB方法資格有條件，真實運算0。 |
| 63 | 人工實驗次數完整 | Pass | synthetic_experiment_registry.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 64 | 人工資料與真實資料隔離 | Pass | unit61_final_independent_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 65 | Chapter 6 完整契約提案 | Pass | chapter6_association_protocol_proposed_v1_0.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 66 | 具體方法仍待人工核准 | Pass | unit62_handoff.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 67 | Revision 3.0 Roadmap | Pass | research_roadmap_revision_3_0_approved.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 68 | Notebook 乾淨執行 | Pass | notebook_execution_analysis.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 69 | 獨立數值驗證 | Pass | unit61_independent_numerical_verification.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 70 | 負向授權測試 | Pass | unit61_negative_authorization_tests.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 71 | Checkpoint 及 Manifest | Pass | unit61_checkpoint.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 72 | 真實資料相關分析為零 | Pass | unit61_final_independent_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 73 | 真實資料模型擬合為零 | Pass | unit61_final_independent_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 74 | 原模型重新擬合為零 | Pass | unit61_final_independent_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 75 | 未新增實質研究變數 | Pass | unit61_final_independent_audit.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 76 | 未執行 Git 寫入 | Pass | git_final_state.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 77 | Unit 6.2 未執行 | Pass | unit62_handoff.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |
| 78 | 最終人工方法審查交接 | Pass | unit62_handoff.json | 本單元稽核／設計交付完成；具體統計方法、推論與後續執行未核准。 |


### 方法來源與查閱範圍

[Papke & Wooldridge (1993 working paper;1996 journal article distinction retained)](https://www.nber.org/system/files/working_papers/t0147/t0147.pdf)：Fractional conditional mean with observed0/1; no ad hoc boundary transformation。實際查閱：Primary abstract/search-indexed PDF; landing403, not claimed full paper read。

[Mullahy (2015)](https://pubmed.ncbi.nlm.nih.gov/30079291/)：Conditional means for complete share vectors with boundaries; implementation independently numerically verified。實際查閱：Primary bibliographic abstract; PMC recaptcha, not full text read。

[Conley (1999)](https://www.sciencedirect.com/science/article/pii/S0304407698000840)：Spatial distance / model-based asymptotic moment inference; not proof of finite-city validity or arbitrary kernel PSD。實際查閱：Primary publisher metadata and abstract。

[Holm (1979)](https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf)：Sequential FWER adjustment given valid marginal p-values; no independence requirement。實際查閱：Original paper search-indexed text; direct403, not full paper read。

[Wendland (1995)](https://eref.uni-bayreuth.de/id/eprint/55365/)：Compact radial kernel provenance; chosen explicit function and arithmetic tested, no claim all kernels PSD。實際查閱：Author institution bibliographic record。


**保存交付即STOP。學生先審閱Notebook、Finding07、11比較、目標／樣本／方程／完整組成、NB失敗、空間推論、Holm與模型預算，再核准正式協定及是否另授權6.2。** 學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.1 association design and statistical method validation`。Codex未執行Git寫入、真實關聯或後續研究。


主manifest SHA-256：`300db7309999e56fdb3dd58e267b4dda531381c8760bc88b142953511079ca85`；方法提案SHA-256：`ac7b783cd695163b1c3dbea80921b5f713c432ecae6767173558b435dc313941`。最新checkpoint為`18_unit61_complete`，狀態`completed_pending_human_method_review`，下一步STOP。
