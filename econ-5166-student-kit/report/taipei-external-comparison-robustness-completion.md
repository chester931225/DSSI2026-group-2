# Unit5.5 — External Comparison Robustness Completion Report

2026-12-01；繁體中文；Mode A。

**76組基準全部重算一致，34事前規格展開118個case，完成2,652行比較，262行依資格保留NA；零模型擬合。** 核心人口／年齡／主要道路差在有限全市規格下方向多保持；區內異質、道路密度弱差及原B2測量限制仍影響研究解讀。不能把全市方向一致稱為控制空間混雜後成立。

本次由已通過Gate54自動續行，並非學生已人工驗收5.4。主M03/對照M04原labels、名稱及模型指紋維持。事前Protocol SHA `d437ddd621763e022352aa5bc16ed7c1ed47d37066a8ae79594891b148f11980`；主0−1/0−2/1−2，對照高1−低0、等里、ddof1、linear quantile、pooledSD signedSMD。無iid推論、相關、回歸、GMM外部、資料擴充或新fit。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任，Codex完成技術協助；個別人工工作、教授全組驗收待確認。

## 基準與規格覆蓋

| experiment_id | family | planned_rows | case_count | status | reason |
| --- | --- | --- | --- | --- | --- |
| stable75 | classification_reliability | 1 | 2 | completed | NA |
| stable90 | classification_reliability | 1 | 2 | completed | NA |
| silhouette_nonnegative | classification_reliability | 1 | 2 | completed | NA |
| original_margin_flag | classification_reliability | 1 | 2 | completed | NA |
| T5 | low_count | 1 | 2 | completed | NA |
| T10 | low_count | 1 | 2 | completed | NA |
| LODO_01 | district_leaveout | 1 | 2 | completed | NA |
| LODO_02 | district_leaveout | 1 | 2 | completed | NA |
| LODO_03 | district_leaveout | 1 | 2 | completed | NA |
| LODO_04 | district_leaveout | 1 | 2 | completed | NA |
| LODO_05 | district_leaveout | 1 | 2 | completed | NA |
| LODO_06 | district_leaveout | 1 | 2 | completed | NA |
| LODO_07 | district_leaveout | 1 | 2 | completed | NA |
| LODO_08 | district_leaveout | 1 | 2 | completed | NA |
| LODO_09 | district_leaveout | 1 | 2 | completed | NA |
| LODO_10 | district_leaveout | 1 | 2 | completed | NA |
| LODO_11 | district_leaveout | 1 | 2 | completed | NA |
| LODO_12 | district_leaveout | 1 | 2 | completed | NA |
| within_district | within_district | 1 | 24 | completed | NA |
| S1_measurement | spatial_matching | 1 | 2 | completed | NA |
| S1_assignment_labels | spatial_matching | 1 | 2 | completed | NA |
| S1_assignment_joint | spatial_matching | 1 | 2 | completed | NA |
| S1_fixed_refit_labels | spatial_matching | 1 | 2 | completed | NA |
| S1_fixed_refit_joint | spatial_matching | 1 | 2 | completed | NA |
| R20_exclude_true | R20 | 1 | 2 | completed | NA |
| P1_P99 | extreme_values | 1 | 38 | completed | NA |
| coverage50 | zoning_coverage | 1 | 2 | completed | NA |
| coverage70 | zoning_coverage | 1 | 2 | completed | NA |
| coverage80 | zoning_coverage | 1 | 2 | completed | NA |
| coverage90 | zoning_coverage | 1 | 2 | completed | NA |
| width_quality | road_width_quality | 1 | 0 | completed_diagnostic | original missing/sample-count audit; no approved extra threshold |
| Queen | spatial_weights | 1 | 0 | completed_diagnostic | saved graph Moran diagnostics |
| KNN4 | spatial_weights | 1 | 0 | completed_diagnostic | saved graph Moran diagnostics |
| KNN8 | spatial_weights | 1 | 0 | completed_diagnostic | saved graph Moran diagnostics |

34列是固定研究規格，不等於34次獨立實驗；within12區及逐變數極端值展開使case數118。76=主要19×3＋對照19。全部original full、matched-sample原labels/原measurement及alternative結果另存。相同S0量測使用原全市20共用等寬bins；S1/R20以其完整替代量測全市20bins，overlap變化可能同時反映量測與bins，另保留無分箱ECDF差。未依結果改bins。

| family | effect_rows | defined | max_abs_delta | substantive_reversals |
| --- | --- | --- | --- | --- |
| classification_reliability | 304 | 304 | 0.12405 | 0 |
| low_count | 152 | 152 | 0.098905 | 0 |
| district_leaveout | 912 | 912 | 0.16684 | 0 |
| within_district | 912 | 650 | 2.14345 | 127 |
| spatial_matching | 200 | 200 | 0.10736 | 0 |
| R20 | 16 | 16 | 0.001036 | 0 |
| extreme_values | 76 | 76 | 0.155885 | 0 |
| zoning_coverage | 80 | 80 | 1.076761 | 5 |

以上完成／方向數僅描述覆蓋，不當通過率。基準|SMD|<0.10近零與|ΔSMD|≥0.20僅事前透明解讀參考，無百分比變化門檻；實質反向要求兩端|SMD|均≥0.10。區內各變數每群N≥5，未達保留NA附原因。另將相同N規則套用區內分區差界限，避免對未符合資格的子組作界限比較。

## 研究主張與地理反證

| claim | model | variable | comparison | baseline_smd | status | max_global_abs_delta_smd | substantive_global_reversals | LODO_influential_district | LODO_min | LODO_max | within_support_districts | within_same_direction | within_opposite_direction | global_min_overlap | within_warning | family_evidence_file | within_defined_smd_districts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | primary | elderly_ratio | 0-1 | -0.626796 | Broadly consistent | 0.082391 | 0 | 大安區 | -0.709188 | -0.55473 | 7 | 5 | 2 | 0.688818 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| A | primary | elderly_ratio | 0-2 | -0.574216 | Broadly consistent | 0.107702 | 0 | 萬華區 | -0.654224 | -0.466514 | 8 | 5 | 3 | 0.685095 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| A | primary | children_ratio | 0-1 | 0.201374 | Broadly consistent | 0.083946 | 0 | 松山區 | 0.139913 | 0.28532 | 7 | 6 | 1 | 0.787879 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| A | primary | children_ratio | 0-2 | 0.455816 | Broadly consistent | 0.147135 | 0 | 萬華區 | 0.308681 | 0.55762 | 8 | 5 | 3 | 0.724138 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| B | primary | osm_major_road_ratio | 0-1 | -0.617357 | Broadly consistent | 0.112241 | 0 | 北投區 | -0.690843 | -0.505116 | 7 | 7 | 0 | 0.598884 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| B | primary | osm_major_road_ratio | 1-2 | 0.799289 | Broadly consistent | 0.090739 | 0 | 松山區 | 0.745582 | 0.890028 | 8 | 8 | 0 | 0.545727 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| C | primary | population_density | 0-2 | -0.560635 | Broadly consistent | 0.137082 | 0 | 士林區 | -0.697717 | -0.499318 | 8 | 6 | 2 | 0.682066 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| C | primary | population_density | 1-2 | -0.515488 | Broadly consistent | 0.089447 | 0 | 萬華區 | -0.576997 | -0.439277 | 8 | 8 | 0 | 0.712492 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| D | primary | osm_road_density | 0-1 | -0.30077 | Broadly consistent | 0.115081 | 0 | 士林區 | -0.41585 | -0.218078 | 7 | 4 | 3 | 0.772302 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| D | primary | osm_road_density | 0-2 | -0.14974 | Broadly consistent | 0.106192 | 0 | 士林區 | -0.255932 | -0.101982 | 8 | 4 | 4 | 0.692469 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| D | primary | osm_road_density | 1-2 | 0.142876 | Broadly consistent | 0.10736 | 0 | 中山區 | 0.107656 | 0.177097 | 8 | 3 | 5 | 0.729143 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| E | comparison | population_density | 1-0 | 0.576511 | Broadly consistent | 0.082244 | 0 | 中正區 | 0.527925 | 0.647848 | 12 | 11 | 1 | 0.648956 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| E | comparison | osm_road_density | 1-0 | 0.597996 | Broadly consistent | 0.123924 | 0 | 士林區 | 0.513813 | 0.647538 | 12 | 11 | 1 | 0.675395 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| E | comparison | osm_major_road_ratio | 1-0 | -0.41059 | Broadly consistent | 0.060398 | 0 | 萬華區 | -0.458551 | -0.357499 | 12 | 12 | 0 | 0.766498 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| E | comparison | observed_signal_location_density | 1-0 | 0.429942 | Broadly consistent | 0.119385 | 0 | 信義區 | 0.38527 | 0.549327 | 12 | 11 | 1 | 0.651552 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| E | comparison | crosswalk_area_ratio | 1-0 | 0.604727 | Broadly consistent | 0.12405 | 0 | 松山區 | 0.556408 | 0.689149 | 12 | 12 | 0 | 0.616445 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| G | primary | observed_accident_count | 0-1 | -0.36053 | Broadly consistent | 0.163393 | 0 | 內湖區 | -0.523923 | -0.251618 | 7 | 6 | 1 | 0.659679 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| G | primary | observed_accident_count | 0-2 | 0.372104 | Broadly consistent | 0.10197 | 0 | 文山區 | 0.27294 | 0.474074 | 8 | 5 | 3 | 0.80719 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | observed_accident_count | 1-2 | 0.830894 | Broadly consistent | 0.111593 | 0 | 大安區 | 0.748692 | 0.942487 | 8 | 8 | 0 | 0.619835 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | injuries_observed_sum | 0-1 | -0.391072 | Broadly consistent | 0.154499 | 0 | 內湖區 | -0.541326 | -0.285226 | 7 | 6 | 1 | 0.661416 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| G | primary | injuries_observed_sum | 0-2 | 0.361989 | Broadly consistent | 0.105704 | 0 | 中正區 | 0.256285 | 0.46059 | 8 | 5 | 3 | 0.834358 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | injuries_observed_sum | 1-2 | 0.841319 | Broadly consistent | 0.107823 | 0 | 大安區 | 0.765749 | 0.949143 | 8 | 8 | 0 | 0.602136 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | mean_injuries_per_accident | 0-1 | -0.198841 | Broadly consistent | 0.070107 | 0 | 士林區 | -0.254386 | -0.128734 | 7 | 5 | 2 | 0.870618 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| G | primary | mean_injuries_per_accident | 0-2 | -0.043851 | Limited baseline difference | 0.128976 | 0 | 萬華區 | -0.124935 | 0.085126 | 8 | 3 | 5 | 0.909824 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | mean_injuries_per_accident | 1-2 | 0.170505 | Broadly consistent | 0.069935 | 0 | 萬華區 | 0.146672 | 0.212711 | 8 | 6 | 2 | 0.886222 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | -0.607551 | Broadly consistent | 0.147404 | 0 | 中正區 | -0.754956 | -0.50692 | 7 | 4 | 3 | 0.689954 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 7 |
| G | primary | mean_annual_observed_accidents_per_fixed_km2 | 0-2 | -0.319725 | Broadly consistent | 0.149601 | 0 | 中正區 | -0.469326 | -0.24738 | 8 | 5 | 3 | 0.752653 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | primary | mean_annual_observed_accidents_per_fixed_km2 | 1-2 | 0.293995 | Broadly consistent | 0.083285 | 0 | 信義區 | 0.21071 | 0.363383 | 8 | 4 | 4 | 0.767346 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 8 |
| G | comparison | observed_accident_count | 1-0 | -0.241512 | Broadly consistent | 0.115671 | 0 | 中正區 | -0.357183 | -0.169969 | 12 | 9 | 3 | 0.751438 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| G | comparison | injuries_observed_sum | 1-0 | -0.239472 | Broadly consistent | 0.12083 | 0 | 中正區 | -0.360302 | -0.179325 | 12 | 9 | 3 | 0.714818 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| G | comparison | mean_injuries_per_accident | 1-0 | -0.09882 | Limited baseline difference | 0.140132 | 0 | 士林區 | -0.153672 | 0.041312 | 12 | 6 | 6 | 0.914115 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |
| G | comparison | mean_annual_observed_accidents_per_fixed_km2 | 1-0 | 0.283881 | Broadly consistent | 0.152533 | 0 | 信義區 | 0.221373 | 0.436413 | 12 | 10 | 2 | 0.714222 | District-specific heterogeneity remains; no spatial confounding adjustment | family_comparison_summary.csv | 12 |

status為全市有限規格的摘要，必須連同within_same/opposite欄解讀。例如主要道路兩個指定比較在共同支持的7與8區均同方向；人口密度2相對1在8區同方向，而2相對0有2個支持區反向。年齡亦非各區同型。道路密度0−2支持區4同/4異、1−2為3同/5異，不支持單一都市機制。事故1−2總數與受傷在8個支持區同向，但年化密度1−2為4同/4異。區內均差等區加總與全市等里是不同estimand，不是固定效果或混雜校正。

## 各家族完整結果與限制

可靠性使用各模型原穩定度≥.75/.90、原silhouette≥0及原bottom-decile margin IDs；T5/T10是八A1的原最小有效分母，saved4.5樣本IDs已核對，未重用其重擬labels。12區LODO全列min/max/median/range、最大|Δ|及影響區；非CI。全部S1_assignment／S1_fixed_refit labels及正重疊mapping沿原保存，分開B原量測＋替代label、C原label＋S1量測與聯合；無新fit或重新匹配。

R20只排除10件明確True，418件Unknown保留；原44,212→44,202。`r20_excluded_accident_count`是移除數，真正替代件數用`r20_retained_accident_count`；受傷用原saved排除政策sum/有效N，密度=retained/(2A)。全部16對比最大|ΔSMD|約0.00104，不誇稱排除全部潛在R20。

極端值逐變數原全市P1/P99 linear、保留平手及觀測0，不永久剔除、截尾或Winsorize。B2覆蓋50/70/80/90改變樣本，可令觀測效果明顯不同（本家族最大|ΔSMD|約1.077且存在反向），不等於正式資料品質已改善；原L/U、完整同樣本界限保留。95/99只品質計數。路寬原453有效，平等／湖山／湖田缺失保留，沒有原核准額外樣本數門檻，故不發明新篩選。

19×Queen/KNN4/KNN8=57原權重描述性Moran，原有效誘導圖、active mean及row-standardization；不搜權重、不做置換或p值。孤立里保留完整骨架。A/C同事故來源、四C數學依存，全部敏感度非獨立重複實驗。B2不可用5.3A試驗改正式值，MRT2026仍補充且晚於事故期。

## 完整LODO及區內摘要

| model | variable | comparison | original_smd | min | max | median | range | max_absolute_delta | influential_district | defined_n | undefined_n | same_direction_n | opposite_direction_n | substantive_reversal_n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | population_density | 0-1 | -0.024432 | -0.108199 | 0.054228 | -0.012021 | 0.162427 | 0.083767 | 士林區 | 12 | 0 | 7 | 5 | 0 |
| primary | population_density | 0-2 | -0.560635 | -0.697717 | -0.499318 | -0.5501 | 0.198399 | 0.137082 | 士林區 | 12 | 0 | 12 | 0 | 0 |
| primary | population_density | 1-2 | -0.515488 | -0.576997 | -0.439277 | -0.516525 | 0.13772 | 0.076212 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| primary | elderly_ratio | 0-1 | -0.626796 | -0.709188 | -0.55473 | -0.630815 | 0.154458 | 0.082391 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| primary | elderly_ratio | 0-2 | -0.574216 | -0.654224 | -0.466514 | -0.575288 | 0.18771 | 0.107702 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| primary | elderly_ratio | 1-2 | 0.060741 | -0.02528 | 0.15907 | 0.052738 | 0.184351 | 0.098329 | 萬華區 | 12 | 0 | 11 | 1 | 0 |
| primary | children_ratio | 0-1 | 0.201374 | 0.139913 | 0.28532 | 0.192178 | 0.145408 | 0.083946 | 松山區 | 12 | 0 | 12 | 0 | 0 |
| primary | children_ratio | 0-2 | 0.455816 | 0.308681 | 0.55762 | 0.466715 | 0.248939 | 0.147135 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| primary | children_ratio | 1-2 | 0.241848 | 0.146863 | 0.309745 | 0.236425 | 0.162881 | 0.094984 | 松山區 | 12 | 0 | 12 | 0 | 0 |
| primary | osm_road_density | 0-1 | -0.30077 | -0.41585 | -0.218078 | -0.28359 | 0.197772 | 0.115081 | 士林區 | 12 | 0 | 12 | 0 | 0 |
| primary | osm_road_density | 0-2 | -0.14974 | -0.255932 | -0.101982 | -0.143767 | 0.15395 | 0.106192 | 士林區 | 12 | 0 | 12 | 0 | 0 |
| primary | osm_road_density | 1-2 | 0.142876 | 0.107656 | 0.177097 | 0.137947 | 0.069441 | 0.03522 | 中山區 | 12 | 0 | 12 | 0 | 0 |
| primary | osm_major_road_ratio | 0-1 | -0.617357 | -0.690843 | -0.505116 | -0.625334 | 0.185726 | 0.112241 | 北投區 | 12 | 0 | 12 | 0 | 0 |
| primary | osm_major_road_ratio | 0-2 | 0.143903 | 0.06479 | 0.229863 | 0.14183 | 0.165073 | 0.08596 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| primary | osm_major_road_ratio | 1-2 | 0.799289 | 0.745582 | 0.890028 | 0.793138 | 0.144446 | 0.090739 | 松山區 | 12 | 0 | 12 | 0 | 0 |
| primary | residential_observed_share | 0-1 | 0.214102 | 0.140263 | 0.270304 | 0.21517 | 0.130042 | 0.07384 | 文山區 | 12 | 0 | 12 | 0 | 0 |
| primary | residential_observed_share | 0-2 | -0.095444 | -0.160867 | -0.040087 | -0.092376 | 0.120779 | 0.065423 | 文山區 | 12 | 0 | 12 | 0 | 0 |
| primary | residential_observed_share | 1-2 | -0.2902 | -0.319137 | -0.262549 | -0.294916 | 0.056588 | 0.028937 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| primary | commercial_observed_share | 0-1 | -0.279535 | -0.411278 | -0.15399 | -0.278202 | 0.257289 | 0.131744 | 大同區 | 12 | 0 | 12 | 0 | 0 |
| primary | commercial_observed_share | 0-2 | -0.390445 | -0.474596 | -0.328762 | -0.37169 | 0.145834 | 0.084151 | 大同區 | 12 | 0 | 12 | 0 | 0 |
| primary | commercial_observed_share | 1-2 | -0.14931 | -0.241395 | -0.071976 | -0.148058 | 0.169419 | 0.092085 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| primary | industrial_observed_share | 0-1 | 0.272656 | 0.153074 | 0.341889 | 0.276087 | 0.188815 | 0.119582 | 內湖區 | 12 | 0 | 12 | 0 | 0 |
| primary | industrial_observed_share | 0-2 | 0.412913 | 0.32372 | 0.474766 | 0.421283 | 0.151045 | 0.089193 | 南港區 | 12 | 0 | 12 | 0 | 0 |
| primary | industrial_observed_share | 1-2 | 0.185276 | 0.097763 | 0.246844 | 0.186285 | 0.149081 | 0.087513 | 中山區 | 12 | 0 | 12 | 0 | 0 |
| primary | educational_observed_share | 0-1 | 0.002823 | -0.090368 | 0.115407 | -0.003551 | 0.205775 | 0.112584 | 大安區 | 12 | 0 | 5 | 7 | 0 |
| primary | educational_observed_share | 0-2 | 0.199529 | 0.112516 | 0.249156 | 0.197933 | 0.13664 | 0.087013 | 文山區 | 12 | 0 | 12 | 0 | 0 |
| primary | educational_observed_share | 1-2 | 0.189816 | 0.070913 | 0.267495 | 0.193149 | 0.196582 | 0.118903 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| primary | park_green_observed_share | 0-1 | 0.365259 | 0.262203 | 0.452311 | 0.361575 | 0.190108 | 0.103056 | 內湖區 | 12 | 0 | 12 | 0 | 0 |
| primary | park_green_observed_share | 0-2 | 0.496467 | 0.40012 | 0.54996 | 0.49916 | 0.149839 | 0.096347 | 內湖區 | 12 | 0 | 12 | 0 | 0 |
| primary | park_green_observed_share | 1-2 | 0.101439 | 0.042943 | 0.143187 | 0.102002 | 0.100243 | 0.058495 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| primary | observed_signal_location_density | 0-1 | 0.179946 | 0.088395 | 0.294161 | 0.180356 | 0.205766 | 0.114215 | 北投區 | 12 | 0 | 12 | 0 | 0 |
| primary | observed_signal_location_density | 0-2 | -0.148045 | -0.214702 | 0.018795 | -0.157874 | 0.233498 | 0.16684 | 萬華區 | 12 | 0 | 11 | 1 | 0 |
| primary | observed_signal_location_density | 1-2 | -0.28964 | -0.392845 | -0.142826 | -0.2948 | 0.25002 | 0.146814 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| primary | crosswalk_area_ratio | 0-1 | 0.030822 | -0.086796 | 0.152259 | 0.034213 | 0.239055 | 0.121437 | 北投區 | 12 | 0 | 8 | 4 | 0 |
| primary | crosswalk_area_ratio | 0-2 | -0.137766 | -0.256593 | -0.050353 | -0.132698 | 0.206241 | 0.118827 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| primary | crosswalk_area_ratio | 1-2 | -0.164634 | -0.275505 | -0.076484 | -0.166052 | 0.199021 | 0.110871 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| primary | median_annotated_road_width | 0-1 | -0.119744 | -0.202448 | -0.016988 | -0.115988 | 0.18546 | 0.102756 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| primary | median_annotated_road_width | 0-2 | 0.035562 | -0.071259 | 0.095293 | 0.040868 | 0.166552 | 0.10682 | 南港區 | 12 | 0 | 10 | 2 | 0 |
| primary | median_annotated_road_width | 1-2 | 0.149348 | 0.032207 | 0.197466 | 0.153951 | 0.165259 | 0.117141 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| primary | mrt_entrance_buffer_500m_ratio | 0-1 | -0.197326 | -0.317787 | -0.094866 | -0.180947 | 0.222922 | 0.120461 | 士林區 | 12 | 0 | 12 | 0 | 0 |
| primary | mrt_entrance_buffer_500m_ratio | 0-2 | 0.119144 | -0.038625 | 0.194754 | 0.142027 | 0.233379 | 0.157769 | 士林區 | 12 | 0 | 11 | 1 | 0 |
| primary | mrt_entrance_buffer_500m_ratio | 1-2 | 0.302693 | 0.243418 | 0.345748 | 0.304859 | 0.10233 | 0.059275 | 中山區 | 12 | 0 | 12 | 0 | 0 |
| primary | mrt_entrance_density | 0-1 | -0.236624 | -0.295209 | -0.173839 | -0.239577 | 0.121369 | 0.062785 | 北投區 | 12 | 0 | 12 | 0 | 0 |
| primary | mrt_entrance_density | 0-2 | -0.022558 | -0.086769 | 0.056607 | -0.02815 | 0.143376 | 0.079165 | 北投區 | 12 | 0 | 9 | 3 | 0 |
| primary | mrt_entrance_density | 1-2 | 0.20478 | 0.147179 | 0.323882 | 0.198148 | 0.176702 | 0.119102 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| primary | observed_accident_count | 0-1 | -0.36053 | -0.523923 | -0.251618 | -0.351646 | 0.272305 | 0.163393 | 內湖區 | 12 | 0 | 12 | 0 | 0 |
| primary | observed_accident_count | 0-2 | 0.372104 | 0.27294 | 0.474074 | 0.376013 | 0.201134 | 0.10197 | 文山區 | 12 | 0 | 12 | 0 | 0 |
| primary | observed_accident_count | 1-2 | 0.830894 | 0.748692 | 0.942487 | 0.824544 | 0.193795 | 0.111593 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| primary | injuries_observed_sum | 0-1 | -0.391072 | -0.541326 | -0.285226 | -0.378325 | 0.256101 | 0.150254 | 內湖區 | 12 | 0 | 12 | 0 | 0 |
| primary | injuries_observed_sum | 0-2 | 0.361989 | 0.256285 | 0.46059 | 0.370337 | 0.204305 | 0.105704 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| primary | injuries_observed_sum | 1-2 | 0.841319 | 0.765749 | 0.949143 | 0.832712 | 0.183394 | 0.107823 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| primary | mean_injuries_per_accident | 0-1 | -0.198841 | -0.254386 | -0.128734 | -0.200397 | 0.125651 | 0.070107 | 士林區 | 12 | 0 | 12 | 0 | 0 |
| primary | mean_injuries_per_accident | 0-2 | -0.043851 | -0.124935 | 0.085126 | -0.060381 | 0.210061 | 0.128976 | 萬華區 | 12 | 0 | 10 | 2 | 0 |
| primary | mean_injuries_per_accident | 1-2 | 0.170505 | 0.146672 | 0.212711 | 0.165276 | 0.066039 | 0.042206 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | -0.607551 | -0.754956 | -0.50692 | -0.587116 | 0.248036 | 0.147404 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-2 | -0.319725 | -0.469326 | -0.24738 | -0.309242 | 0.221946 | 0.149601 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 1-2 | 0.293995 | 0.21071 | 0.363383 | 0.295263 | 0.152672 | 0.083285 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| comparison | population_density | 1-0 | 0.576511 | 0.527925 | 0.647848 | 0.57339 | 0.119923 | 0.071337 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| comparison | elderly_ratio | 1-0 | -0.135461 | -0.22323 | -0.065212 | -0.126166 | 0.158017 | 0.087768 | 大安區 | 12 | 0 | 12 | 0 | 0 |
| comparison | children_ratio | 1-0 | 0.147095 | 0.079548 | 0.21866 | 0.147591 | 0.139113 | 0.071565 | 松山區 | 12 | 0 | 12 | 0 | 0 |
| comparison | osm_road_density | 1-0 | 0.597996 | 0.513813 | 0.647538 | 0.60145 | 0.133726 | 0.084184 | 士林區 | 12 | 0 | 12 | 0 | 0 |
| comparison | osm_major_road_ratio | 1-0 | -0.41059 | -0.458551 | -0.357499 | -0.419356 | 0.101052 | 0.053092 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| comparison | residential_observed_share | 1-0 | 0.484316 | 0.43013 | 0.567959 | 0.481271 | 0.13783 | 0.083643 | 萬華區 | 12 | 0 | 12 | 0 | 0 |
| comparison | commercial_observed_share | 1-0 | 0.31959 | 0.242568 | 0.400311 | 0.327951 | 0.157743 | 0.080721 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| comparison | industrial_observed_share | 1-0 | 0.008425 | -0.094568 | 0.051131 | 0.015073 | 0.145699 | 0.102993 | 南港區 | 12 | 0 | 10 | 2 | 0 |
| comparison | educational_observed_share | 1-0 | 0.047965 | -0.011451 | 0.156429 | 0.041504 | 0.16788 | 0.108464 | 大安區 | 12 | 0 | 11 | 1 | 0 |
| comparison | park_green_observed_share | 1-0 | -0.016817 | -0.061318 | 0.043586 | -0.016671 | 0.104904 | 0.060403 | 大安區 | 12 | 0 | 9 | 3 | 0 |
| comparison | observed_signal_location_density | 1-0 | 0.429942 | 0.38527 | 0.549327 | 0.424234 | 0.164057 | 0.119385 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| comparison | crosswalk_area_ratio | 1-0 | 0.604727 | 0.556408 | 0.689149 | 0.59749 | 0.132741 | 0.084422 | 松山區 | 12 | 0 | 12 | 0 | 0 |
| comparison | median_annotated_road_width | 1-0 | -0.225581 | -0.298757 | -0.167455 | -0.214172 | 0.131302 | 0.073176 | 文山區 | 12 | 0 | 12 | 0 | 0 |
| comparison | mrt_entrance_buffer_500m_ratio | 1-0 | 0.379679 | 0.341885 | 0.44118 | 0.378175 | 0.099295 | 0.061501 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| comparison | mrt_entrance_density | 1-0 | 0.160764 | 0.099 | 0.22442 | 0.154425 | 0.12542 | 0.063656 | 信義區 | 12 | 0 | 12 | 0 | 0 |
| comparison | observed_accident_count | 1-0 | -0.241512 | -0.357183 | -0.169969 | -0.240099 | 0.187214 | 0.115671 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| comparison | injuries_observed_sum | 1-0 | -0.239472 | -0.360302 | -0.179325 | -0.237656 | 0.180977 | 0.12083 | 中正區 | 12 | 0 | 12 | 0 | 0 |
| comparison | mean_injuries_per_accident | 1-0 | -0.09882 | -0.153672 | 0.041312 | -0.101896 | 0.194984 | 0.140132 | 士林區 | 12 | 0 | 11 | 1 | 0 |
| comparison | mean_annual_observed_accidents_per_fixed_km2 | 1-0 | 0.283881 | 0.221373 | 0.436413 | 0.286956 | 0.21504 | 0.152533 | 信義區 | 12 | 0 | 12 | 0 | 0 |

| model | variable | comparison | original_smd | common_support_districts | ineligible_districts | same_direction_districts | opposite_direction_districts | min_smd | max_smd | equal_district_mean_difference | equal_district_median_smd | estimand | defined_smd_districts | undefined_smd_despite_N_support |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | population_density | 0-1 | -0.024432 | 7 | 5 | 3 | 4 | -0.237861 | 1.602604 | 5,100.163953 | 0.137729 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | population_density | 0-2 | -0.560635 | 8 | 4 | 6 | 2 | -1.253603 | 0.630023 | -6,738.370748 | -0.621854 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | population_density | 1-2 | -0.515488 | 8 | 4 | 8 | 0 | -1.159602 | -0.48001 | -12,882.090772 | -0.828458 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | elderly_ratio | 0-1 | -0.626796 | 7 | 5 | 5 | 2 | -1.336141 | 0.475623 | -0.007833 | -0.093222 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | elderly_ratio | 0-2 | -0.574216 | 8 | 4 | 5 | 3 | -1.037593 | 0.972132 | -0.005714 | -0.297865 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | elderly_ratio | 1-2 | 0.060741 | 8 | 4 | 4 | 4 | -0.650767 | 0.582916 | -0.001451 | 0.013036 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | children_ratio | 0-1 | 0.201374 | 7 | 5 | 6 | 1 | -0.313081 | 0.681022 | 0.009554 | 0.212123 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | children_ratio | 0-2 | 0.455816 | 8 | 4 | 5 | 3 | -0.831221 | 0.811264 | 0.008386 | 0.254431 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | children_ratio | 1-2 | 0.241848 | 8 | 4 | 5 | 3 | -0.904159 | 0.60592 | 0.004407 | 0.319162 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | osm_road_density | 0-1 | -0.30077 | 7 | 5 | 4 | 3 | -0.579433 | 1.074554 | 1.120177 | -0.15354 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | osm_road_density | 0-2 | -0.14974 | 8 | 4 | 4 | 4 | -0.838405 | 0.478092 | -0.390017 | 0.013613 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | osm_road_density | 1-2 | 0.142876 | 8 | 4 | 3 | 5 | -0.676841 | 0.515474 | -0.809936 | -0.083008 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | osm_major_road_ratio | 0-1 | -0.617357 | 7 | 5 | 7 | 0 | -1.145344 | -0.387185 | -0.072298 | -0.579251 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | osm_major_road_ratio | 0-2 | 0.143903 | 8 | 4 | 4 | 4 | -0.316356 | 0.845105 | 0.008025 | -0.054736 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | osm_major_road_ratio | 1-2 | 0.799289 | 8 | 4 | 8 | 0 | 0.517938 | 1.550963 | 0.082407 | 0.731565 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | residential_observed_share | 0-1 | 0.214102 | 7 | 5 | 6 | 1 | -0.658998 | 0.695939 | 0.047841 | 0.330051 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | residential_observed_share | 0-2 | -0.095444 | 8 | 4 | 5 | 3 | -0.749122 | 0.513846 | -0.012833 | -0.054116 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | residential_observed_share | 1-2 | -0.2902 | 8 | 4 | 7 | 1 | -0.98481 | 0.133816 | -0.071745 | -0.315543 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | commercial_observed_share | 0-1 | -0.279535 | 7 | 5 | 4 | 3 | -1.140457 | 1.488886 | 0.025201 | -0.138762 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | commercial_observed_share | 0-2 | -0.390445 | 8 | 4 | 7 | 1 | -1.692566 | 0.824544 | -0.041576 | -0.618444 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | commercial_observed_share | 1-2 | -0.14931 | 8 | 4 | 7 | 1 | -0.606435 | 0.718954 | -0.051707 | -0.4784 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | industrial_observed_share | 0-1 | 0.272656 | 7 | 5 | 1 | 2 | -0.358559 | 0.859332 | 0.004093 | -0.295302 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 3 | 4 |
| primary | industrial_observed_share | 0-2 | 0.412913 | 8 | 4 | 3 | 1 | -0.394405 | 0.856845 | 0.017169 | 0.458507 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 4 | 4 |
| primary | industrial_observed_share | 1-2 | 0.185276 | 8 | 4 | 3 | 2 | -0.434613 | 0.390349 | 0.00466 | 0.301653 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 5 | 3 |
| primary | educational_observed_share | 0-1 | 0.002823 | 7 | 5 | 2 | 5 | -0.460939 | 0.507674 | -0.014847 | -0.264628 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | educational_observed_share | 0-2 | 0.199529 | 8 | 4 | 4 | 4 | -0.369604 | 0.547757 | 0.011076 | 0.081645 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | educational_observed_share | 1-2 | 0.189816 | 8 | 4 | 7 | 1 | -0.374664 | 0.769351 | 0.021882 | 0.178135 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | park_green_observed_share | 0-1 | 0.365259 | 7 | 5 | 4 | 3 | -0.363476 | 1.090562 | 0.030474 | 0.349568 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | park_green_observed_share | 0-2 | 0.496467 | 8 | 4 | 7 | 1 | -0.910068 | 1.40844 | 0.037956 | 0.359287 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | park_green_observed_share | 1-2 | 0.101439 | 8 | 4 | 3 | 5 | -0.523242 | 0.541975 | -0.003681 | -0.263232 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | observed_signal_location_density | 0-1 | 0.179946 | 7 | 5 | 7 | 0 | 0.121871 | 1.45275 | 9.455238 | 0.788825 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | observed_signal_location_density | 0-2 | -0.148045 | 8 | 4 | 4 | 4 | -0.371515 | 0.559944 | 0.733327 | -0.010316 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | observed_signal_location_density | 1-2 | -0.28964 | 8 | 4 | 6 | 2 | -0.979399 | 0.336592 | -6.569254 | -0.457697 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | crosswalk_area_ratio | 0-1 | 0.030822 | 7 | 5 | 7 | 0 | 0.078583 | 1.4476 | 0.002412 | 1.076903 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | crosswalk_area_ratio | 0-2 | -0.137766 | 8 | 4 | 4 | 4 | -0.544148 | 0.861801 | -0.00014 | -0.080658 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | crosswalk_area_ratio | 1-2 | -0.164634 | 8 | 4 | 7 | 1 | -1.145858 | 0.544058 | -0.001742 | -0.600065 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | median_annotated_road_width | 0-1 | -0.119744 | 7 | 5 | 5 | 2 | -0.747424 | 1.060072 | -0.654554 | -0.194596 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | median_annotated_road_width | 0-2 | 0.035562 | 8 | 4 | 3 | 5 | -0.76666 | 0.283773 | -0.223355 | -0.176664 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | median_annotated_road_width | 1-2 | 0.149348 | 8 | 4 | 5 | 3 | -0.308999 | 0.790226 | 0.731683 | 0.109575 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mrt_entrance_buffer_500m_ratio | 0-1 | -0.197326 | 7 | 5 | 4 | 3 | -0.910732 | 0.864979 | 0.034272 | -0.075608 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | mrt_entrance_buffer_500m_ratio | 0-2 | 0.119144 | 8 | 4 | 3 | 5 | -0.521112 | 0.968583 | 0.021549 | -0.1645 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mrt_entrance_buffer_500m_ratio | 1-2 | 0.302693 | 8 | 4 | 5 | 3 | -0.527179 | 1.013573 | 0.027682 | 0.108046 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mrt_entrance_density | 0-1 | -0.236624 | 7 | 5 | 3 | 4 | -0.528874 | 0.313937 | -0.77932 | 0.128912 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | mrt_entrance_density | 0-2 | -0.022558 | 8 | 4 | 4 | 4 | -0.857187 | 0.175634 | -0.661429 | -0.064705 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mrt_entrance_density | 1-2 | 0.20478 | 8 | 4 | 5 | 3 | -0.496118 | 0.596814 | 0.64188 | 0.194647 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | observed_accident_count | 0-1 | -0.36053 | 7 | 5 | 6 | 1 | -2.019147 | 0.458342 | -31.789 | -0.537309 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | observed_accident_count | 0-2 | 0.372104 | 8 | 4 | 5 | 3 | -0.421526 | 0.728515 | 15.374476 | 0.283004 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | observed_accident_count | 1-2 | 0.830894 | 8 | 4 | 8 | 0 | 0.177529 | 1.413006 | 56.682523 | 0.845687 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | injuries_observed_sum | 0-1 | -0.391072 | 7 | 5 | 6 | 1 | -1.967171 | 0.467665 | -47.296055 | -0.684055 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | injuries_observed_sum | 0-2 | 0.361989 | 8 | 4 | 5 | 3 | -0.518173 | 0.734332 | 18.773678 | 0.239381 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | injuries_observed_sum | 1-2 | 0.841319 | 8 | 4 | 8 | 0 | 0.215298 | 1.437382 | 79.761612 | 0.934494 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mean_injuries_per_accident | 0-1 | -0.198841 | 7 | 5 | 5 | 2 | -1.264884 | 0.634068 | -0.055361 | -0.346955 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | mean_injuries_per_accident | 0-2 | -0.043851 | 8 | 4 | 3 | 5 | -0.465767 | 0.504084 | 0.001655 | 0.072658 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mean_injuries_per_accident | 1-2 | 0.170505 | 8 | 4 | 6 | 2 | -0.325707 | 0.908012 | 0.052798 | 0.450101 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | -0.607551 | 7 | 5 | 4 | 3 | -0.898292 | 0.680029 | -25.472219 | -0.072761 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 7 | 0 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-2 | -0.319725 | 8 | 4 | 5 | 3 | -0.955044 | 0.375809 | -27.024485 | -0.345242 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 1-2 | 0.293995 | 8 | 4 | 4 | 4 | -0.657217 | 0.951962 | 25.063876 | 0.013542 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 0 |
| comparison | population_density | 1-0 | 0.576511 | 12 | 0 | 11 | 1 | -0.441011 | 1.615419 | 11,452.821797 | 0.918122 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | elderly_ratio | 1-0 | -0.135461 | 12 | 0 | 6 | 6 | -0.726759 | 0.797894 | -0.001444 | -0.125041 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | children_ratio | 1-0 | 0.147095 | 12 | 0 | 7 | 5 | -0.429895 | 0.5891 | 0.005215 | 0.133209 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | osm_road_density | 1-0 | 0.597996 | 12 | 0 | 11 | 1 | -0.146951 | 2.741447 | 6.455979 | 0.749342 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | osm_major_road_ratio | 1-0 | -0.41059 | 12 | 0 | 12 | 0 | -1.08531 | -0.102037 | -0.052472 | -0.458435 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | residential_observed_share | 1-0 | 0.484316 | 12 | 0 | 10 | 2 | -0.199211 | 1.390627 | 0.109949 | 0.676253 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | commercial_observed_share | 1-0 | 0.31959 | 12 | 0 | 10 | 2 | -0.51743 | 1.058959 | 0.058011 | 0.456634 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | industrial_observed_share | 1-0 | 0.008425 | 12 | 0 | 3 | 5 | -0.609499 | 0.856329 | 0.003768 | -0.207083 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 8 | 4 |
| comparison | educational_observed_share | 1-0 | 0.047965 | 12 | 0 | 7 | 5 | -0.752895 | 0.844076 | 0.007151 | 0.057366 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | park_green_observed_share | 1-0 | -0.016817 | 12 | 0 | 6 | 6 | -0.602632 | 0.626037 | 0.00046 | -0.01312 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | observed_signal_location_density | 1-0 | 0.429942 | 12 | 0 | 11 | 1 | -0.425548 | 1.915924 | 8.677113 | 0.612174 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | crosswalk_area_ratio | 1-0 | 0.604727 | 12 | 0 | 12 | 0 | 0.155555 | 2.199743 | 0.002942 | 0.881634 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | median_annotated_road_width | 1-0 | -0.225581 | 12 | 0 | 8 | 4 | -0.827288 | 0.671566 | -0.465964 | -0.349618 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | mrt_entrance_buffer_500m_ratio | 1-0 | 0.379679 | 12 | 0 | 12 | 0 | 0.051007 | 1.08481 | 0.182934 | 0.52963 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | mrt_entrance_density | 1-0 | 0.160764 | 12 | 0 | 8 | 4 | -0.406273 | 0.627462 | 0.996186 | 0.397204 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | observed_accident_count | 1-0 | -0.241512 | 12 | 0 | 9 | 3 | -1.342107 | 0.687868 | -17.147301 | -0.269796 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | injuries_observed_sum | 1-0 | -0.239472 | 12 | 0 | 9 | 3 | -1.233518 | 0.677413 | -23.71681 | -0.290609 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | mean_injuries_per_accident | 1-0 | -0.09882 | 12 | 0 | 6 | 6 | -0.706835 | 0.717233 | -0.013582 | -0.015826 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |
| comparison | mean_annual_observed_accidents_per_fixed_km2 | 1-0 | 0.283881 | 12 | 0 | 10 | 2 | -0.482249 | 1.611476 | 55.982304 | 0.656246 | unweighted average of eligible district mean differences; not global village mean or fixed effects | 12 | 0 |

## 驗證、交付與Gate55

乾淨DSSI Urban Crash：40 code cells、16PNG、0error。獨立程序由原Final、原可靠性flags、savedS1與R20欄位另核對118case masks、全部2,652行、262NA資格、全部L/U、57Moran、76LODO及76區內摘要；24人工情境，授權負向測試。無新套件、環境或HTML。所有22技術閘門通過；Findings05/06仍候選。原始固定ZIP、授權及ModeA限制保持，FullModeB／跨機器未驗證。

| criterion | condition | status | evidence |
| --- | --- | --- | --- |
| G55-01 | Unit 5.4 正式成果保持不變 | Pass | Gate54已凍結，protected registry逐檔一致 |
| G55-02 | 76組基準完整核對 | Pass | baseline_reconciliation76行全部原欄一致 |
| G55-03 | 敏感度規格事前凍結 | Pass | 34列registry在5.4讀C值前固定SHA |
| G55-04 | 分類可靠性分析完成 | Pass | 各模型自己的四可靠性規格與原flags |
| G55-05 | 低事故數分析完成 | Pass | T5/T10原minvalidA1及4.5保存IDs一致 |
| G55-06 | 12區 LODO 完整 | Pass | 12區×76對比完整LODO912行 |
| G55-07 | 行政區內比較及資格完整 | Pass | 區內912行；每群N≥5，262NA附原因 |
| G55-08 | 原授權替代空間規格完成或據實限制 | Pass | S1四保存mapping/labels核對；量測/labels/joint分開 |
| G55-09 | R20 敏感度完成或據實限制 | Pass | R20保存欄位、True10與Unknown418核對 |
| G55-10 | 極端值影響診斷完成 | Pass | 19原P1/P99含平手及0；全部76對比 |
| G55-11 | B2 覆蓋率及辨識界限完成 | Pass | 原B2四覆蓋門檻與同樣本L/U，95/99只計數 |
| G55-12 | 道路寬度品質限制完整 | Pass | 453valid／三NA、原註記樣本數；無新門檻 |
| G55-13 | 空間依賴診斷完成 | Pass | 57個Queen/KNN4/KNN8描述I獨立核對 |
| G55-14 | 所有有效效果量及變化可驗證 | Pass | 2652效果／118mask／matched與delta全核對 |
| G55-15 | 未選擇性報告 | Pass | 全76與所有case保留，無效果選規格 |
| G55-16 | 核心研究主張逐項評估 | Pass | claimA-H逐對比及家族、LODO／區內反證完整 |
| G55-17 | Finding 05／06 維持候選 | Pass | 研究Finding05/06 approvedFalse |
| G55-18 | 前序成果未修改 | Pass | 前序protected hashes全一致 |
| G55-19 | Notebook 乾淨執行 | Pass | 乾淨DSSI kernel16PNG／0error receipt |
| G55-20 | 獨立驗證及人工測試完成 | Pass | independent_verification＋24人工情境 |
| G55-21 | 模型擬合次數為零 | Pass | fit guard及fit_calls0 |
| G55-22 | Unit 5.6 交接完整 | Pass | unit56_handoff＋checkpoint完成 |

[正式Notebook](../finding/taipei_external_comparison_robustness.ipynb)；[完整manifest](../finding/assets/taipei_external_comparison_robustness/delivery_manifest.json)，SHA `0a2d6cd35bdf4e8628ca9106d3e780a69ef078346b34346cda2212e317abf01e`。完整76基準、2,652effects、matched表、樣本／界限／區內／家族／主張均機器可讀，未選擇性挑報。Git main/HEAD/cache維持c0a59f45f34db5063d17086596824d15761fbcee、stage空，未執行Git寫入或即時遠端核對。

Gate55凍結成果後續行5.6；教師／全組及最終研究核准Pending，Chapter6未執行。
