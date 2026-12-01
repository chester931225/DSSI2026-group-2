# Chapter 5 Overnight Final Report — Accident Burden, Robustness & External Profiles

2026-12-01；繁體中文；Mode A；**5.4→5.5→5.6技術完成，停止Final Review。**

固定456里、19項外部變數、57主＋19對照比較完成；34事前敏感度規格展開118case，2,652行含262未定義結果均保留原因。三份正式Notebook乾淨執行，62項技術閘門通過，模型／Scaler／先驗擬合0。Findings05／06僅附限制最終候選、approved=False；Chapter5最終人工驗收Pending，Chapter6所有設計／方法／推論／執行核准False。

**實質結果：群1每里事故／受傷及年化面積密度平均較高；每事故受傷差較小。人口／年齡／major的全市有限規格方向多保持，但區內異質與原分區方向未辨識必須並列。** 群總事故/(2×群總面積)則群0=99.823高於群1=93.802，與等里密度平均排序不同，不可混稱風險。原44,212件中受傷有效分母44,211；R20只移除明確True10，Unknown418保留。

## 執行範圍與前序保護

依學生Master Prompt明示依序續行，不需要單元間人工確認；各技術閘門通過後才授權下一單元。主A-M03-K3與對照A-M04-K2原K、labels／名稱、中心、Scaler／先驗／權重不變；Findings01–04原核准及歷史Pending保留，GMM OptionC僅診斷。原B2／5.3保持，5.3A技術接受、B/C正式建置／新土地來源／申請付款暫緩。未啟動5.3B/5.3C、TrackB實際分析或Chapter6–9。

689歷史expected與1,056起始前序檔逐檔保護，後續各單元新增成果再凍結；目前1191個靜態檔受保護。PROJECT是唯一獲授權修改的前序檔，只替換第一組現行focus/constraints兩列並追加本批次段落，所有歷史與既有未提交內容保留。原歷史expected未用本次觀測hash替換。

依AGENTS／PROJECT／FINDING-RULES／README及stat-analysis、data-preparation、maintain-project-context與教師.ipynb範本；固定有限母體、等里、逐變數有效N、SD ddof1、linear quantile、pooledSD signedSMD、固定方向、共同20bins／ECDF。無iid p值／CI／顯著性、回歸、相關、空間推論、因果或預測。變數篩選與規格不依效果量決定。原死亡兩口徑分開，不相加或新增比較家族。

DA詹明翰、DE謝子詮、PM曾翊涵為學生預定責任，三共同作者保持。Codex完成程式／統計／圖／驗證協助；個別人工工作、教授與全組驗收未確認，不由角色或Git作者推定。

## 四份正式報告與三份Notebook

- [Unit5.4完成報告](taipei-accident-burden-comparison-completion.md)／[Notebook](../finding/taipei_accident_burden_comparison.ipynb)
- [Unit5.5完成報告](taipei-external-comparison-robustness-completion.md)／[Notebook](../finding/taipei_external_comparison_robustness.ipynb)
- [Unit5.6完成報告](taipei-external-profiles-research-findings-completion.md)／[Notebook](../finding/taipei_external_profiles_research_findings.ipynb)
- 本總報告附14摘要表與28研究問題，完整機器表及來源／狀態／checkpoint／log在主交付目錄。

## 表1：執行總覽

| Unit | status | gate_pass | code_cells | embedded_PNG | errors | fit_calls | human_acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5.4 | completed | 15 | 30 | 12 | 0 | 0 | Pending |
| 5.5 | completed | 22 | 40 | 16 | 0 | 0 | Pending |
| 5.6 | completed | 25 | 37 | 16 | 0 | 0 | Pending |

## 表2：四項C等里mean／median

| cluster | variable | n | mean | median | sd |
| --- | --- | --- | --- | --- | --- |
| 0 | observed_accident_count | 161 | 96.732919 | 77 | 85.546388 |
| 1 | observed_accident_count | 132 | 128.431818 | 115 | 90.741659 |
| 2 | observed_accident_count | 163 | 71.687117 | 64 | 42.156018 |
| 0 | injuries_observed_sum | 161 | 126.813665 | 101 | 111.800336 |
| 1 | injuries_observed_sum | 132 | 172.621212 | 154 | 123.334246 |
| 2 | injuries_observed_sum | 163 | 94.846626 | 82 | 56.176484 |
| 0 | mean_injuries_per_accident | 161 | 1.320319 | 1.313725 | 0.095306 |
| 1 | mean_injuries_per_accident | 132 | 1.356489 | 1.339761 | 0.24982 |
| 2 | mean_injuries_per_accident | 163 | 1.324817 | 1.317308 | 0.109274 |
| 0 | mean_annual_observed_accidents_per_fixed_km2 | 161 | 169.136523 | 155.855341 | 118.362293 |
| 1 | mean_annual_observed_accidents_per_fixed_km2 | 132 | 259.268707 | 232.067306 | 178.265211 |
| 2 | mean_annual_observed_accidents_per_fixed_km2 | 163 | 211.772077 | 204.155174 | 146.658469 |

## 表3：群總量、占比與聚合比率

| model | cluster | village_n | village_share | accident_sum | accident_share | injuries_sum | injuries_share | injuries_valid_accident_sum | area_km2_sum | area_share | aggregate_injuries_per_valid_accident | aggregate_annual_accidents_per_km2 | equal_village_mean_density |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | 0 | 161 | 0.35307 | 15574 | 0.352257 | 20417 | 0.348039 | 15573 | 78.008334 | 0.29048 | 1.311051 | 99.822667 | 169.136523 |
| primary | 1 | 132 | 0.289474 | 16953 | 0.383448 | 22786 | 0.388422 | 16953 | 90.365949 | 0.336496 | 1.344069 | 93.801925 | 259.268707 |
| primary | 2 | 163 | 0.357456 | 11685 | 0.264295 | 15460 | 0.263539 | 11685 | 100.1758 | 0.373025 | 1.323064 | 58.322469 | 211.772077 |
| comparison | 0 | 177 | 0.388158 | 19191 | 0.434068 | 25459 | 0.433987 | 19191 | 188.365852 | 0.701418 | 1.326611 | 50.940762 | 184.330239 |
| comparison | 1 | 279 | 0.611842 | 25021 | 0.565932 | 33204 | 0.566013 | 25020 | 80.184232 | 0.298582 | 1.327098 | 156.021947 | 227.049627 |

## 表4：四C完整主／對照效果

| model | variable | comparison | mean_difference | median_difference | signed_smd | histogram_overlap |
| --- | --- | --- | --- | --- | --- | --- |
| primary | observed_accident_count | 0-1 | -31.698899 | -38 | -0.36053 | 0.707086 |
| primary | observed_accident_count | 0-2 | 25.045803 | 13 | 0.372104 | 0.841062 |
| primary | observed_accident_count | 1-2 | 56.744702 | 51 | 0.830894 | 0.673592 |
| primary | injuries_observed_sum | 0-1 | -45.807548 | -53 | -0.391072 | 0.717391 |
| primary | injuries_observed_sum | 0-2 | 31.967039 | 19 | 0.361989 | 0.872728 |
| primary | injuries_observed_sum | 1-2 | 77.774586 | 72 | 0.841319 | 0.652305 |
| primary | mean_injuries_per_accident | 0-1 | -0.03617 | -0.026036 | -0.198841 | 0.92476 |
| primary | mean_injuries_per_accident | 0-2 | -0.004498 | -0.003582 | -0.043851 | 0.933506 |
| primary | mean_injuries_per_accident | 1-2 | 0.031672 | 0.022453 | 0.170505 | 0.940649 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | -90.132184 | -76.211965 | -0.607551 | 0.734519 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-2 | -42.635554 | -48.299832 | -0.319725 | 0.789544 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 1-2 | 47.496631 | 27.912133 | 0.293995 | 0.795176 |
| comparison | observed_accident_count | 1-0 | -18.742725 | -8 | -0.241512 | 0.775409 |
| comparison | injuries_observed_sum | 1-0 | -24.825406 | -18 | -0.239472 | 0.747707 |
| comparison | mean_injuries_per_accident | 1-0 | -0.015827 | -0.005 | -0.09882 | 0.955653 |
| comparison | mean_annual_observed_accidents_per_fixed_km2 | 1-0 | 42.719388 | 55.684328 | 0.283881 | 0.757852 |

## 表5：敏感度家族覆蓋

| family | planned_registry_rows | completed_rows | blocked | expanded_cases | effect_rows | defined_effects | NA_effects | max_abs_delta_smd | interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| classification_reliability | 4 | 4 | 0 | 8 | 304 | 304 | 0 | 0.12405 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| low_count | 2 | 2 | 0 | 4 | 152 | 152 | 0 | 0.098905 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| district_leaveout | 12 | 12 | 0 | 24 | 912 | 912 | 0 | 0.16684 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| within_district | 1 | 1 | 0 | 24 | 912 | 650 | 262 | 2.14345 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| spatial_matching | 5 | 5 | 0 | 10 | 200 | 200 | 0 | 0.10736 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| R20 | 1 | 1 | 0 | 2 | 16 | 16 | 0 | 0.001036 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| extreme_values | 1 | 1 | 0 | 38 | 76 | 76 | 0 | 0.155885 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| zoning_coverage | 4 | 4 | 0 | 8 | 80 | 80 | 0 | 1.076761 | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| road_width_quality | 1 | 1 | 0 | 0 | 0 | 0 | 0 | NA | 相依規格／診斷覆蓋；非獨立試驗成功率 |
| spatial_weights | 3 | 3 | 0 | 0 | 0 | 0 | 0 | NA | 相依規格／診斷覆蓋；非獨立試驗成功率 |

## 表6：研究主張A–H與反證

| claim | model | variable | comparison | baseline_smd | status | max_global_abs_delta_smd | LODO_influential_district | within_support_districts | within_same_direction | within_opposite_direction | within_warning |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | primary | elderly_ratio | 0-1 | -0.626796 | Broadly consistent | 0.082391 | 大安區 | 7 | 5 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| A | primary | elderly_ratio | 0-2 | -0.574216 | Broadly consistent | 0.107702 | 萬華區 | 8 | 5 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| A | primary | children_ratio | 0-1 | 0.201374 | Broadly consistent | 0.083946 | 松山區 | 7 | 6 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| A | primary | children_ratio | 0-2 | 0.455816 | Broadly consistent | 0.147135 | 萬華區 | 8 | 5 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| B | primary | osm_major_road_ratio | 0-1 | -0.617357 | Broadly consistent | 0.112241 | 北投區 | 7 | 7 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| B | primary | osm_major_road_ratio | 1-2 | 0.799289 | Broadly consistent | 0.090739 | 松山區 | 8 | 8 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| C | primary | population_density | 0-2 | -0.560635 | Broadly consistent | 0.137082 | 士林區 | 8 | 6 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| C | primary | population_density | 1-2 | -0.515488 | Broadly consistent | 0.089447 | 萬華區 | 8 | 8 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| D | primary | osm_road_density | 0-1 | -0.30077 | Broadly consistent | 0.115081 | 士林區 | 7 | 4 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| D | primary | osm_road_density | 0-2 | -0.14974 | Broadly consistent | 0.106192 | 士林區 | 8 | 4 | 4 | District-specific heterogeneity remains; no spatial confounding adjustment |
| D | primary | osm_road_density | 1-2 | 0.142876 | Broadly consistent | 0.10736 | 中山區 | 8 | 3 | 5 | District-specific heterogeneity remains; no spatial confounding adjustment |
| E | comparison | population_density | 1-0 | 0.576511 | Broadly consistent | 0.082244 | 中正區 | 12 | 11 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| E | comparison | osm_road_density | 1-0 | 0.597996 | Broadly consistent | 0.123924 | 士林區 | 12 | 11 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| E | comparison | osm_major_road_ratio | 1-0 | -0.41059 | Broadly consistent | 0.060398 | 萬華區 | 12 | 12 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| E | comparison | observed_signal_location_density | 1-0 | 0.429942 | Broadly consistent | 0.119385 | 信義區 | 12 | 11 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| E | comparison | crosswalk_area_ratio | 1-0 | 0.604727 | Broadly consistent | 0.12405 | 松山區 | 12 | 12 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | residential_observed_share | 0-1 | 0.214102 | Data-quality-limited | 0.172225 | 文山區 | 7 | 6 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | residential_observed_share | 0-2 | -0.095444 | Data-quality-limited | 0.26704 | 文山區 | 8 | 5 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | residential_observed_share | 1-2 | -0.2902 | Data-quality-limited | 0.385612 | 大安區 | 8 | 7 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | commercial_observed_share | 0-1 | -0.279535 | Data-quality-limited | 0.665439 | 大同區 | 7 | 4 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | commercial_observed_share | 0-2 | -0.390445 | Data-quality-limited | 1.076761 | 大同區 | 8 | 7 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | commercial_observed_share | 1-2 | -0.14931 | Data-quality-limited | 0.533379 | 信義區 | 8 | 7 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | industrial_observed_share | 0-1 | 0.272656 | Data-quality-limited | 0.129885 | 內湖區 | 7 | 1 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | industrial_observed_share | 0-2 | 0.412913 | Data-quality-limited | 0.089193 | 南港區 | 8 | 3 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | industrial_observed_share | 1-2 | 0.185276 | Data-quality-limited | 0.323294 | 中山區 | 8 | 3 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | educational_observed_share | 0-1 | 0.002823 | Data-quality-limited | 0.296561 | 大安區 | 7 | 2 | 5 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | educational_observed_share | 0-2 | 0.199529 | Data-quality-limited | 0.323392 | 文山區 | 8 | 4 | 4 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | educational_observed_share | 1-2 | 0.189816 | Data-quality-limited | 0.387188 | 大安區 | 8 | 7 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | park_green_observed_share | 0-1 | 0.365259 | Data-quality-limited | 0.179807 | 內湖區 | 7 | 4 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | park_green_observed_share | 0-2 | 0.496467 | Data-quality-limited | 0.165761 | 內湖區 | 8 | 7 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| F | primary | park_green_observed_share | 1-2 | 0.101439 | Data-quality-limited | 0.202749 | 信義區 | 8 | 3 | 5 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | observed_accident_count | 0-1 | -0.36053 | Broadly consistent | 0.163393 | 內湖區 | 7 | 6 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | observed_accident_count | 0-2 | 0.372104 | Broadly consistent | 0.10197 | 文山區 | 8 | 5 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | observed_accident_count | 1-2 | 0.830894 | Broadly consistent | 0.111593 | 大安區 | 8 | 8 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | injuries_observed_sum | 0-1 | -0.391072 | Broadly consistent | 0.154499 | 內湖區 | 7 | 6 | 1 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | injuries_observed_sum | 0-2 | 0.361989 | Broadly consistent | 0.105704 | 中正區 | 8 | 5 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | injuries_observed_sum | 1-2 | 0.841319 | Broadly consistent | 0.107823 | 大安區 | 8 | 8 | 0 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | mean_injuries_per_accident | 0-1 | -0.198841 | Broadly consistent | 0.070107 | 士林區 | 7 | 5 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | mean_injuries_per_accident | 0-2 | -0.043851 | Limited baseline difference | 0.128976 | 萬華區 | 8 | 3 | 5 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | mean_injuries_per_accident | 1-2 | 0.170505 | Broadly consistent | 0.069935 | 萬華區 | 8 | 6 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | -0.607551 | Broadly consistent | 0.147404 | 中正區 | 7 | 4 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | mean_annual_observed_accidents_per_fixed_km2 | 0-2 | -0.319725 | Broadly consistent | 0.149601 | 中正區 | 8 | 5 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | primary | mean_annual_observed_accidents_per_fixed_km2 | 1-2 | 0.293995 | Broadly consistent | 0.083285 | 信義區 | 8 | 4 | 4 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | comparison | observed_accident_count | 1-0 | -0.241512 | Broadly consistent | 0.115671 | 中正區 | 12 | 9 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | comparison | injuries_observed_sum | 1-0 | -0.239472 | Broadly consistent | 0.12083 | 中正區 | 12 | 9 | 3 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | comparison | mean_injuries_per_accident | 1-0 | -0.09882 | Limited baseline difference | 0.140132 | 士林區 | 12 | 6 | 6 | District-specific heterogeneity remains; no spatial confounding adjustment |
| G | comparison | mean_annual_observed_accidents_per_fixed_km2 | 1-0 | 0.283881 | Broadly consistent | 0.152533 | 信義區 | 12 | 10 | 2 | District-specific heterogeneity remains; no spatial confounding adjustment |
| H | comparison | all19 | all fixed pairs | NA | 基準histogram overlap 0.688840–0.957536; ECDF與區內異質另表 | NA | NA | NA | NA | NA | 重疊不是posterior或分類錯誤機率 |
| H | primary | all19 | all fixed pairs | NA | 基準histogram overlap 0.596765–0.966815; ECDF與區內異質另表 | NA | NA | NA | NA | NA | 重疊不是posterior或分類錯誤機率 |

## 表7：完整19項外部矩陣

| variable | evidence_role | unit | valid_city_N | city_mean | city_median | C0_N | C0_mean | C0_median | C1_N | C1_mean | C1_median | C2_N | C2_mean | C2_median | 0-1_SMD | 0-2_SMD | 1-2_SMD | quality_limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | core_environment | 人/km² | 456 | 27,309.15864 | 26,999.959963 | 161 | 23,657.778768 | 22,140.699203 | 132 | 24,041.331293 | 22,340.982051 | 163 | 33,562.075015 | 34,652.346422 | -0.024432 | -0.560635 | -0.515488 | 來源口徑／地理相依／分布重疊 |
| elderly_ratio | core_environment | % | 456 | 23.530417 | 23.707016 | 161 | 22.24784 | 22.404511 | 132 | 24.340901 | 24.649188 | 163 | 24.140913 | 24.447459 | -0.626796 | -0.574216 | 0.060741 | 來源口徑／地理相依／分布重疊 |
| children_ratio | core_environment | % | 456 | 11.824834 | 10.919641 | 161 | 12.644558 | 11.591061 | 132 | 11.861305 | 10.893284 | 163 | 10.985634 | 10.341451 | 0.201374 | 0.455816 | 0.241848 | 來源口徑／地理相依／分布重疊 |
| osm_road_density | core_environment | km/km² | 456 | 25.908186 | 27.226714 | 161 | 24.54505 | 25.095041 | 132 | 27.45737 | 29.433352 | 163 | 26.000042 | 27.586033 | -0.30077 | -0.14974 | 0.142876 | 來源口徑／地理相依／分布重疊 |
| osm_major_road_ratio | core_environment | % | 456 | 7.64798 | 0 | 161 | 6.147309 | 0 | 132 | 12.960354 | 10.739149 | 163 | 4.828193 | 0 | -0.617357 | 0.143903 | 0.799289 | 來源口徑／地理相依／分布重疊 |
| residential_observed_share | conditional_zoning | % | 456 | 30.690098 | 30.336355 | 161 | 31.172274 | 29.513747 | 132 | 26.989536 | 26.92691 | 163 | 33.210613 | 33.557192 | 0.214102 | -0.095444 | -0.2902 | B2方向未辨識 |
| commercial_observed_share | conditional_zoning | % | 456 | 10.062075 | 4.042134 | 161 | 7.108846 | 2.76869 | 132 | 10.397744 | 5.931629 | 163 | 12.707236 | 6.449451 | -0.279535 | -0.390445 | -0.14931 | B2方向未辨識 |
| industrial_observed_share | conditional_zoning | % | 456 | 1.18621 | 0 | 161 | 2.599302 | 0 | 132 | 0.73448 | 0 | 163 | 0.156275 | 0 | 0.272656 | 0.412913 | 0.185276 | B2方向未辨識 |
| educational_observed_share | conditional_zoning | % | 456 | 5.892595 | 0.210223 | 161 | 6.552584 | 1.516011 | 132 | 6.523794 | 1.005918 | 163 | 4.72955 | 0 | 0.002823 | 0.199529 | 0.189816 | B2方向未辨識 |
| park_green_observed_share | conditional_zoning | % | 456 | 5.324125 | 1.778044 | 161 | 8.175787 | 2.969046 | 132 | 4.222515 | 1.311849 | 163 | 3.399555 | 1.274263 | 0.365259 | 0.496467 | 0.101439 | B2方向未辨識 |
| observed_signal_location_density | conditional_facility | 位置/km² | 456 | 22.441216 | 19.606408 | 161 | 22.278288 | 20.477091 | 132 | 19.558647 | 17.744708 | 163 | 24.936496 | 22.640012 | 0.179946 | -0.148045 | -0.28964 | 來源口徑／地理相依／分布重疊 |
| crosswalk_area_ratio | conditional_facility | % | 456 | 0.633439 | 0.648409 | 161 | 0.61651 | 0.624323 | 132 | 0.604346 | 0.63632 | 163 | 0.673719 | 0.684409 | 0.030822 | -0.137766 | -0.164634 | 來源口徑／地理相依／分布重疊 |
| median_annotated_road_width | conditional_facility | m | 453 | 9.282748 | 8 | 161 | 9.188043 | 8 | 130 | 9.644115 | 8 | 162 | 9.086883 | 8 | -0.119744 | 0.035562 | 0.149348 | 來源口徑／地理相依／分布重疊 |
| mrt_entrance_buffer_500m_ratio | 2026_current_supplement | % | 456 | 50.928694 | 54.68085 | 161 | 50.429189 | 50.722587 | 132 | 58.180445 | 69.339911 | 163 | 45.549488 | 39.362223 | -0.197326 | 0.119144 | 0.302693 | MRT2026非事故前 |
| mrt_entrance_density | 2026_current_supplement | 入口/km² | 456 | 2.631295 | 0 | 161 | 2.226056 | 0 | 132 | 3.484047 | 0 | 163 | 2.340988 | 0 | -0.236624 | -0.022558 | 0.20478 | MRT2026非事故前 |
| observed_accident_count | observed_burden_same_accident_source | 件 | 456 | 96.95614 | 78 | 161 | 96.732919 | 77 | 132 | 128.431818 | 115 | 163 | 71.687117 | 64 | -0.36053 | 0.372104 | 0.830894 | C非暴露風險／A同來源 |
| injuries_observed_sum | observed_burden_same_accident_source | 人次 | 456 | 128.64693 | 104.5 | 161 | 126.813665 | 101 | 132 | 172.621212 | 154 | 163 | 94.846626 | 82 | -0.391072 | 0.361989 | 0.841319 | C非暴露風險／A同來源 |
| mean_injuries_per_accident | observed_burden_same_accident_source | 人次/有效事故 | 456 | 1.332397 | 1.322581 | 161 | 1.320319 | 1.313725 | 132 | 1.356489 | 1.339761 | 163 | 1.324817 | 1.317308 | -0.198841 | -0.043851 | 0.170505 | C非暴露風險／A同來源 |
| mean_annual_observed_accidents_per_fixed_km2 | observed_burden_same_accident_source | 件/年/km² | 456 | 210.467759 | 185.362304 | 161 | 169.136523 | 155.855341 | 132 | 259.268707 | 232.067306 | 163 | 211.772077 | 204.155174 | -0.607551 | -0.319725 | 0.293995 | C非暴露風險／A同來源 |

## 表8：三群整合研究卡摘要

| cluster | name | N | A8_raw_mean_percent | A8_smoothed_mean_percent | A8_weighted_percent | median_assignment_stability | mean_reference_silhouette | external19 | burden_aggregate_accidents | burden_aggregate_injuries | counter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 側撞偏高、深夜偏低型 | 161 | [17.095, 16.014, 6.16, 19.76, 65.289, 11.426, 26.274, 9.343] | [16.638, 15.954, 6.747, 19.961, 64.851, 12.401, 24.708, 8.958] | [16.515, 16.598, 6.678, 19.52, 64.806, 12.869, 26.226, 8.346] | 1 | 0.141441 | 完整mean/median/N/SD與76比較見表7及機器卡 | 15574 | 20417 | 重疊、區內異質、B2方向未辨識、C同來源；原名稱不改 |
| 1 | 追撞偏高、路口比例偏低型 | 132 | [14.15, 14.74, 10.064, 21.811, 53.904, 18.949, 14.845, 6.806] | [14.402, 14.966, 9.996, 21.937, 55.335, 18.202, 16.181, 7.295] | [14.635, 15.272, 10.287, 22.014, 54.938, 19.28, 16.218, 6.814] | 1 | 0.136993 | 完整mean/median/N/SD與76比較見表7及機器卡 | 16953 | 22786 | 重疊、區內異質、B2方向未辨識、C同來源；原名稱不改 |
| 2 | 追撞偏低、週末偏高型 | 163 | [13.465, 12.288, 10.834, 25.981, 62.879, 8.459, 15.56, 13.487] | [13.758, 12.888, 10.562, 25.5, 62.766, 10.328, 16.873, 12.11] | [13.308, 12.709, 11.382, 25.263, 64.201, 9.519, 16.273, 12.686] | 1 | 0.096575 | 完整mean/median/N/SD與76比較見表7及機器卡 | 11685 | 15460 | 重疊、區內異質、B2方向未辨識、C同來源；原名稱不改 |

## 表9：M03／M04研究定位

| model | purpose | groups | environment | burden | limits | replacement |
| --- | --- | --- | --- | --- | --- | --- |
| A-M03-K3 | 八事故比例多面向描述壓縮 | 原0/1/2=161/132/163 | 群2人口較密；群0年齡較年輕；群1major較高 | 群1等里事故／受傷／年化密度mean較高 | 低分離／重疊／區內異質；無同模型年度驗證 | 保持主模型 |
| A-M04-K2 | 區塊等權下路口導向對照 | 低原0=177／高原1=279 | 高1人口／道路／號誌／行穿較高，major較低 | 高1等里事故較低、年化密度較高；群總量不同 | 同一456里，非獨立樣本；Pooled A-M04不等於RouteB B-M04 | 只作目的不同對照 |

## 表10：H5-1至H5-6證據

| hypothesis_id | original_research_question | original_expected_direction | support | counter_evidence | proposed_conclusion | robustness_source | follow_up |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H5-1 | 側撞與路口的相對差異是否伴隨道路網／設施差異？ | non-directional | 道路密度與號誌／行穿有部分差異；群0不是道路／號誌最高。 | 道路密度全市差較有限，0−2區內4同/4異、1−2為3同/5異；不能將側撞解釋為密路網。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-2 | 追撞偏高群是否有不同主要道路及可觀測路寬？ | non-directional | 群1major平均與中位較高，指定兩比較在7與8支持區皆同方向。 | 路寬三群中位皆8m，SMD小且來源僅已註記；不能推車速或容量。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-3 | 人車碰撞代理相對較高群是否有不同人口密度或行穿設施？ | non-directional | 群2戶籍密度較高；相對群1在8支持區同方向。 | 相對群0有2支持區反向，行穿差小；戶籍非行人暴露。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-4 | 週末偏高群是否有不同已識別分區組成？ | non-directional | 群2住宅／商業觀測平均較高，公園／工業觀測較低。 | 全部原20差界限含0，覆蓋率篩選可改觀測方向；原分區方向未辨識。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-5 | 三群觀測事故負擔是否不同？ | non-directional | 群1事故及受傷等里平均較高，四C完整比較與聚合分開。 | 每事故受傷差小；密度1−2區內4同/4異；A/C同來源，不是風險或獨立驗證。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-6 | 三群戶籍人口年齡結構是否不同？ | non-directional | 群0高齡較低／幼年較高，全市有限規格多維持。 | 群1/2高齡基準SMD僅0.061；各區年齡方向不一致，非事故當事人年齡。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |

## 表11：Findings01–06狀態

| finding_id | title | status | approved_existing_scope | new_claims_approved | source |
| --- | --- | --- | --- | --- | --- |
| 1 | 臺北市行政里事故組成的空間異質性 | previously_approved_original_preserved | True | False | approved_findings_01_04_preserved.json |
| 2 | 路口導向事故分類具有可重複辨識的群組輪廓，但個別行政里的分類具有年度敏感性。 | approved_with_qualifications | True | False | approved_findings_01_04_preserved.json |
| 3 | 臺北市行政里的事故組成可建立具有一定方法穩健性的多面向描述性分類。 | approved_with_qualifications | True | False | approved_findings_01_04_preserved.json |
| 4 | 機率式事故分類揭露群組重疊，但分類結果仍具有方法依賴性。 | approved_with_qualifications | True | False | approved_findings_01_04_preserved.json |
| 5 | 事故描述群呈現部分人口與主要道路輪廓差異，但外部區隔受地理與測量限制 | qualified_final_candidate_pending_student | False | False | research_finding_05_final_candidate.json |
| 6 | 觀測事故負擔差異依總量、典型里與面積密度而異 | qualified_final_candidate_pending_student | False | False | research_finding_06_final_candidate.json |

## 表12：十主要限制

| number | major_limit |
| --- | --- |
| 1 | 固定456里及2024–2025觀測期的有限母體描述，不能外推為自然類型或預測準確率。 |
| 2 | M03硬Silhouette低、群內重疊與方法依賴；可靠性篩選未建立真實類別。 |
| 3 | 全市單因子方向與區內方向不必相同；LODO及區內比較不控制空間混雜。 |
| 4 | 戶籍存量不是交通暴露或當事人住地；OSM線長與major類不是流量／速度／容量。 |
| 5 | 原B2約93.6225km²不確定，20個差界限含0，未辨識完整分區差方向。 |
| 6 | 5.3A僅36里主計條件試驗；0.315029km²不是全市增益上界，候選幾何重疊不能當語義改善。 |
| 7 | 路寬註記樣本非完整道路，三里NA；號誌非實體路口，行穿非行人流量；MRT2026晚於事故期。 |
| 8 | A/C同事故來源，C四指標數學相關；受傷有效分母與事故數不同，死亡口徑不可相加。 |
| 9 | Pooled M03未有同模型年度驗證；RouteB B-M04既有年度結果不可移植成M03時間穩定。 |
| 10 | ModeA受固定ZIP、來源授權與本地依賴限制；FullModeB／跨機器、個別人工貢獻及教授全組驗收未確認。 |

## 表13：Chapter6學生待核准方法決策

| decision_number | student_decision | status |
| --- | --- | --- |
| 1 | 正式outcome Registry與有效分母 | Pending; no Chapter6 execution |
| 2 | 有限描述或推論目標 | Pending; no Chapter6 execution |
| 3 | 來源年份／樣本／缺失政策 | Pending; no Chapter6 execution |
| 4 | 核心／補充變數角色與共線／組成處理 | Pending; no Chapter6 execution |
| 5 | 模型連結／分布與過度離散 | Pending; no Chapter6 execution |
| 6 | 面積offset意義與非交通暴露限制 | Pending; no Chapter6 execution |
| 7 | 空間權重／相依與年度契約 | Pending; no Chapter6 execution |
| 8 | 多重比較與正式推論策略 | Pending; no Chapter6 execution |
| 9 | 獨立驗證與停止規則 | Pending; no Chapter6 execution |

## 表14：最終執行狀態

| status | result |
| --- | --- |
| Unit54/55/56 technical completion | True/True/True |
| Gates54/55/56 | 15/22/25 Pass |
| Chapter5 final human approval | False;Pending |
| Finding01–04 | Existing approved scopes preserved |
| Finding05/06 | Qualified final candidates;approvedFalse |
| GMM | OptionC diagnostic;externalFalse |
| Formal B2/B/C enhancement | OriginalB2 retained;B/CFalse |
| Landuse new acquisition/application/payment | Not executed |
| Chapter6 design/method/inference/execution | False/False/False/False |
| TrackB Chapter6–9 actual research | Not executed |
| Model/Scaler/prior fit calls | 0 |
| Git stage/commit/push/fetch/pull/reset | Not performed |
| ModeA vs FullModeB | ModeA;FullModeB/crossmachine unverified |

## 老師問題的直接回應

> 分群的意義在於我們能夠從被分類的種類中明確認為各群間會有不同表現，但我從分群的結果似乎無法理解為何是這樣分群以及群間會有什麼差異。

本研究以固定456里、2024–2025事故八項組成的既定K-means模型作描述性資訊壓縮，並在不更動模型或標籤下，比較十五項分層都市環境與四項觀測事故負擔。完整成對效果、分布及有限單因子敏感度顯示部分人口、主要道路與負擔輪廓差異，惟群內分布重疊、區內異質、原土地分區測量方向未辨識及來源時點不一致限制解讀。事故組成與負擔共享來源且指標相依，故結果不構成自然都市類型、因果機制或獨立預測驗證。

30秒／約2分鐘及一頁海報內容候選、五層逐問回答另存[teacher_question_response.json](../finding/assets/taipei_external_profiles_research_findings/teacher_question_response.json)，非已核准海報。

## 最後28項研究問題逐項回答

| number | research_question | actual_answer |
| --- | --- | --- |
| 1 | 哪種事故型態具有較高每里平均事故數？ | 群1（追撞偏高、路口比例偏低型）最高；原0/1/2每里平均事故=96.733／128.432／71.687件，中位與完整分布見表2。 |
| 2 | 哪種事故型態具有較大觀測事故總量？ | 群1觀測事故總量16,953件；群0=15,574、群2=11,685。各群里數不同，不能只看總量解釋典型里。 |
| 3 | 哪種事故型態具有較高觀測受傷負擔？ | 群1受傷觀測總數22,786人次、每里平均172.621；群0=20,417、群2=15,460。觀測加總不是完整獨立傷者人數，來源限制保留。 |
| 4 | 不同事故型態的每件事故平均受傷人數是否具有實質差異？ | 每有效事故受傷等里mean原0/1/2=1.320／1.356／1.325；主SMD約−0.199／−0.044／+0.171，差較有限、重疊高；不是嚴重度或顯著性證明。 |
| 5 | 哪種事故型態具有較高事故空間密度？ | 等里年化面積密度mean群1最高：原0/1/2=169.137／259.269／211.772件/年/km²。若用群總事故/(2×群總面積)，群0=99.823反高於群1=93.802；兩者estimand不同，均非暴露風險。 |
| 6 | 群組總量及典型行政里負擔是否呈現不同輪廓？ | 會。群1典型里負擔較高且總量亦最高，但群面積聚合年化密度排序為0>1>2，等里密度平均為1>2>0；面積與里數異質必須揭露。 |
| 7 | 分類可靠性是否實質影響外部差異？ | 四可靠性規格全76對比最大／ΔSMD／=0.124050；未因此宣稱個別分類正確。每模型自己的原指標／flags及完整保留率見5.5。 |
| 8 | 低事故數行政里是否主導研究結果？ | T5/T10用最小A1有效分母，原固定樣本453/450已核對；全19最大／ΔSMD／=0.098905，四C最大0.098905。有限規格未顯示低分母里主導全市差，不能證明任何低事故數都無影響。 |
| 9 | 哪些行政區對外部差異具有較大影響？ | 影響依變數與比較不同；76組各自最大LODO影響區的計數為萬華區（11組）、信義區（11組）、大安區（10組）、士林區（9組）、中正區（7組）、松山區（5組）、北投區（5組）、文山區（5組）、內湖區（5組）、中山區（3組）、南港區（3組）、大同區（2組）。這是描述覆蓋，不是獨立顯著性；完整每區delta及範圍均保存。 |
| 10 | 行政區內部是否仍存在相似群間差異？ | 有部分延續與部分異質：major指定0−1/1−2在7/7與8/8支持區同方向；群2人口相對1在8/8同向，相對0有6同/2異。道路密度0−2為4同/4異、1−2為3同/5異。每群N≥5；N支持與零SD的SMD未定義分開。 |
| 11 | S0／S1 空間配對是否影響研究結論？ | 使用既有S1_assignment/S1_fixed_refit，分開原labels＋替代C、替代labels＋原量測、聯合；全家族最大／ΔSMD／=0.107360。保存labels一致比例：primary/S1_assignment=98.684%；primary/S1_fixed_refit=95.614%；comparison/S1_assignment=99.561%；comparison/S1_fixed_refit=99.342%；沒有新fit或重新對齊。 |
| 12 | R20 納入政策是否影響事故負擔差異？ | 只排除明確True10件，Unknown418保留，44,212→44,202；四C全16比較最大／ΔSMD／=0.001036。這不代表移除所有潛在R20的效果。 |
| 13 | 極端行政里是否主導平均差異？ | 19變數原P1/P99保留平手的全76比較最大／ΔSMD／=0.155885；方向與原均差／中位差各自保存。未顯示這個有限排除規格完全改變主要全市差，不能宣稱沒有極端值影響；未永久剔除或Winsorize。 |
| 14 | 土地分區覆蓋率是否影響觀測分區差異？ | 會改變觀測樣本與差異：50/70/80/90門檻最大／ΔSMD／=1.076761，有5個兩端／SMD／≥.1的反向情境。原／保留樣本L/U完整，不以篩選較大差當改善，95/99只品質計數。 |
| 15 | 哪些研究主張具有較一致的穩健性證據？ | 相對較一致者包括群1major的兩個指定對比、群2相對1人口密度，以及群1相對2事故／受傷觀測數；全市有限規格與部分區內證據相符。仍須限定原模型、來源、分母及觀測期。 |
| 16 | 哪些研究主張必須降低結論強度？ | 完整分區差方向未辨識須維持品質受限；道路密度與面積密度負擔的共同地理敘事須降低；每事故受傷及群1/2高齡基準差有限；M03時間穩定未有同模型證據。 |
| 17 | 三群事故組成究竟有何差異？ | 原0側撞較高／深夜較低；原1追撞較高／路口較低；原2追撞較低／週末較高。原八欄raw、平滑、事故分母加權及中心／距離／margin見三張完整卡，未用外部結果改名或調K。 |
| 18 | 三群是否具有不同的核心都市環境輪廓？ | 有部分核心差：群2人口較密，群0高齡較低／幼年較高，群1major較高。道路密度較弱，分布重疊且區內不完全同向；不能等同三種自然都市環境型。 |
| 19 | 三群是否具有不同事故負擔？ | 有指定期間的部分觀測負擔差；四C、全部12＋4效果及群聚合並列。A/C同來源且數學相依，既非四次獨立驗證也非風險。 |
| 20 | M03 與 M04 各自具有什麼研究價值？ | M03用既有八事故特徵多面向壓縮；M04描述路口導向差並有較清楚的部分設施輪廓。兩者目的、群數、成員不同，同456里非獨立樣本；外部較大SMD不是換主模型依據。 |
| 21 | 哪些外部差異仍受資料品質限制？ | 五B2受未知／敏感幾何與GradeB工作定位限制；路寬僅已註記、三NA；號誌位置非實體路口、行穿非人流；MRT2026非事故前；戶籍／OSM皆非交通暴露。 |
| 22 | 哪些結果與原研究解釋不一致？ | 群0側撞較高卻非道路／號誌最密；群1major較高而路寬median未升；群2人口較密但MRT2026覆蓋較低；M04高路口major反較低。另等里／聚合密度排序不同，保留反證不改原非方向性假說。 |
| 23 | 是否有足夠證據建立 Finding 05 最終候選？ | 足以提出附限制的Finding05最終候選：部分核心環境描述差，完整60環境比較、家族敏感度與反證均在；不等於學生已採用或自然類型已證實。 |
| 24 | 是否值得保留 Finding 06 為獨立研究發現？ | 建議保留Finding06獨立附限制候選，因負擔estimand不同於05環境背景；同時明示A/C同來源、區內密度異質、每事故受傷差弱。是否獨立、合併或延後留學生決定。 |
| 25 | 目前研究能在多大程度上回答老師對分群意義的問題？ | 目前可用八A特徵／中心／距離解釋為何如此分群，再以15B與4C說明哪些外部輪廓不同、哪些弱或受限；可靠性與反證完整，仍不足證明自然類型、獨立預測或機制。五層回答與30秒／2分鐘稿已交付。 |
| 26 | 為什麼仍需要 Chapter 6 直接關聯分析？ | 分群只作固定資訊壓縮，不能回答連續事故組成與環境的多變量條件關聯；Chapter6需另設計outcome／有效分母／空間與推論契約。此次未計任何相關矩陣或迴歸係數。 |
| 27 | Chapter 6 有哪些必須由學生事前核准的方法決策？ | 須核准正式outcomes、分母／樣本／缺失、核心與補充角色、描述或推論目標、連結／分布／過度離散、面積offset非暴露、空間權重／年度敏感度、多重比較與驗證／停止規則。所有Chapter6核准旗標仍False。 |
| 28 | 整份 Chapter 5 尚有哪些研究限制？ | 十主要限制見表12：有限母體、低分離／方法依賴、地理異質／空間相依、非暴露、B2方向未辨識、5.3A有限試驗、設施時點與涵蓋、A/C同源與分母、M03無同模型年度證據、ModeA／授權／人工驗收限制。 |

## 驗證、環境、恢復與停止

5.4獨立由原C年度／Pooled、labels及另式sum/sampleSD/linear quantile/pooledSMD/bin/ECDF／鄰居Moran核對；5.5逐118case重建原flags、T5/T10 IDs、S1 mapping、R20量測／有效分母、極端門檻、完整2,652效果、界限、57Moran與LODO／區內摘要；5.6逐19矩陣、76比較、原五A8群輪廓、九角色、01–04原核准與05/06未核准、Chapter6 false核對。24人工數值／GIS概念／資格情境與各單元授權負向拒絕通過。技術核對不是研究假說、教師／全組或學生人工驗收。

視覺核對時將區內N支持與零變異SMD分開，支援區內分區界限採相同N≥5資格，等區均差仍保留N足夠但SMD因零SD未定義的區；屬既定方法資格修正，未新增研究規格。已更新相關摘要／圖／Notebook並重核。沒有重新擬合或重做前序GIS。Windows既有DSSI kernel依前序ACL流程執行，未改ACL、安全或套件；先加入既有DejaVu符號字型fallback以補負號顯示。沒有HTML或新環境。

| package | version |
| --- | --- |
| Python | 3.12.2 |
| numpy | 2.5.5 |
| pandas | 3.1.1 |
| scipy | 1.18.1 |
| sklearn | 1.9.1 |
| geopandas | 1.2.0 |
| shapely | 2.2.0 |
| matplotlib | 3.11.2 |
| nbformat | 5.11.1 |
| nbclient | 0.11.0 |

三Notebook共107 code cells／44內嵌PNG／0error；本批次33張新PNG、11張原圖直接重用，原path／SHA／數值來源／用途與layout保持紀錄完整。原教師Background順序、套件、實際前十筆及全部用變數摘要均保留。正式檔皆<25MiB。ModeA與固定ZIP／來源授權依賴保持，FullModeB及跨機器未驗證。

Git起迄main／HEAD/cached origin維持`c0a59f45f34db5063d17086596824d15761fbcee`，stage空，tracked diff只有PROJECT；舊5.2/5.3/5.3A和新成果待學生自行檢閱提交。無fetch／stage／commit／push／pull／reset／clean或分支操作，cached ref不等於即時push證據。

主[delivery_manifest.json](../finding/assets/taipei_chapter5_overnight_execution/delivery_manifest.json)列全部本批次正式檔bytes/SHA，含各單元manifest與共享程式；自身與本敘述報告排除避免循環。主manifest SHA `8a304adb665d34891e34de48288524041a32aa9e3d42f6facb057a88821e0a7e`。單元manifest及三報告均已凍結，原引用檔hash逐項核對。最新[checkpoint](../finding/assets/taipei_chapter5_overnight_execution/overnight_checkpoint_manifest.json)指向final_review_complete；[學生審查交付](../finding/assets/taipei_chapter5_overnight_execution/chapter5_final_student_review_package.json)列具體待決事項。執行狀態completed_pending_student_final_review，下一步為STOP。

請先審閱三Notebook、四C等里／聚合差、完整76／19矩陣、家族敏感度／區內反證、B2界限、Findings05/06與PROJECT diff。學生可自行VS Code stage／commit／push，建議訊息：`Complete Chapter 5 accident burden, robustness and qualified external-profile synthesis`。Codex未執行Git寫入、未核准Findings05/06或Chapter5最終結論，不開始Chapter6–9。
