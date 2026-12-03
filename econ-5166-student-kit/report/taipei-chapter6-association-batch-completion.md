# Chapter 6 — Conditional Association, Spatial Inference & Robustness Batch Completion Report

2026-12-03；繁體中文；Mode A。**已完成授權範圍的估計嘗試、資格審查與交付，整體Yellow；主要負擔效果與正式空間推論仍受阻。保存交付即STOP，不開始Chapter7。**

核心171次、獨立拓樸3次，共174次真實模型估計，126個符合原數值資格、48個未達原門檻。原8次人工封存錯誤計費保留，依新增授權另8次驗證完成；沒有把失敗當免費重跑。原6H／11比較／7主模型／REG-S3／171＋4上限及原829欄資料保持。

三個主要比例與完整T5數值合格。等里局部AME：RD+5 km/km²對路口比例為+2.5373pp；major+10pp對追撞為+0.7415pp；人口密度+1萬人/km²對人車代理為+0.9660pp。這是控制原五X與行政區後的有限期間條件描述，不是因果或個人風險。

高齡比+10pp的完整T5 AME依06–09／09–17／17–19／19–22／22–06為[-3.1576, 4.6687, -1.1273, -0.6958, 0.312]pp；幼年比+5pp為[-0.3339, 0.0114, 0.5079, 0.5723, -0.7578]pp。均為局部導數乘展示增量，不能當整個分組的實際移轉或通勤目的。

拓樸EXT-I2的J/L+1節點/km對路口比例AME為+1.6515pp，RD為+1.6152pp、major為+0.0886pp；JU/L敏感度為+1.6068pp。原RD主模型不變；不同點估計不能識別機制、中介或新增獨立驗證。

道路密度對路口AME在2024為+2.1478pp、2025為+2.7815pp；刪一區範圍+2.0859至+3.1948pp。major對追撞刪區範圍+0.5271至+0.8961pp。相對地，高齡比的深夜AME刪區範圍-0.5621至+1.1940pp，12次中只有9次保持主值方向；晚峰也有一次方向改變。不能宣稱完整時間輪廓每個成分均穩定。這些有限範圍不是信賴區間。

三個主要PPML均未通過原score／總權重≤1e-7門檻，未重擬、未換最佳化器、未放寬容許值。其端點只保存診斷，不能當合格CMR、負擔或集中效果；合格S2／年度／刪區規格不替代主模型。數值近似接近門檻也不自動改判Pass。

63個共變異數位置：36實際算式評估、32矩陣數值合法、4個12區cluster秩不足；27個位置因主要PPML不合格受阻。另32份完整Delta算式保存，組成AME閉合的預期秩不足不當成參數矩陣失效、不強制反轉。44個Moran位置中32可作描述、12因父模型不合格為NA；無置換p。未建立足以支持單一固定城市可靠空間漸近推論的實質依據，全部11個正式Wald／SE／CI／p保持NA。Holm仍固定11，內部placeholder1不是實測p或「無關聯」。

正式已驗收進度維持74%。6.3技術成果可對應79%規劃節點；主要負擔與實質推論受阻，**不將83%／88%登錄為無保留研究完成或人工驗收**。新結果學生／教授／全組審查Pending；不核准Finding08或Chapter7/9。

## Table 1 — Budget reconciliation

| scope | cap | attempts | qualified | failed_or_blocked |
| --- | --- | --- | --- | --- |
| Core 6.3 | 32 | 32 | 32 | 0 |
| Core 6.4 | 12 | 12 | 5 | 7 |
| Core 6.5 | 127 | 127 | 86 | 41 |
| Topology separate | 4 | 3 | 3 | 0 |
| Synthetic original | 8 | 8 | 0 | 8 |
| Synthetic extra explicitly authorized | 8 | 8 | 8 | 0 |
| Covariance positions | 63 | 63 | 32 | 31 |
| Moran positions | 44 | 44 | 32 | 12 |

## Table 2 — Seven primary models and actual samples

| model_id | N | q | rank_X | outcome_mean | point_qualified | score_per_weight | formal_inference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | 456 | 17 | 17 | 0.611319 | True | 2.32705e-12 | False |
| F-rear_end_ratio-S3-E | 456 | 17 | 17 | 0.125431 | True | 6.75415e-11 | False |
| F-pedestrian_collision_ratio-S3-E | 456 | 17 | 17 | 0.100901 | True | 1.86099e-11 | False |
| M-T5-S3-E | 456 | 68 | 17 | [0.16758099178933983, 0.47442734334743614, 0.14313234294511992, 0.12525090578663206, 0.08960841613147275] | True | 2.73095e-10 | False |
| P-N-freeA-S3 | 456 | 18 | 18 | 96.9561 | False | 7.07867e-07 | False |
| P-J-freeA-S3 | 456 | 18 | 18 | 128.647 | False | 3.14752e-07 | False |
| P-N-areaTime-S3 | 456 | 17 | 17 | 96.9561 | False | 2.10103e-07 | False |

## Table 3 — Primary proportion AMEs (pp, equal village)

| model_id | variable | increment | component | N | AME | finite_reliable_point |
| --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | population_density | 10000 | NA | 456 | 1.11341 | True |
| F-intersection_ratio-S3-E | elderly_ratio | 0.1 | NA | 456 | -1.2991 | True |
| F-intersection_ratio-S3-E | children_ratio | 0.05 | NA | 456 | 0.747059 | True |
| F-intersection_ratio-S3-E | osm_road_density | 5 | NA | 456 | 2.5373 | True |
| F-intersection_ratio-S3-E | osm_major_road_ratio | 0.1 | NA | 456 | -1.57695 | True |
| F-rear_end_ratio-S3-E | population_density | 10000 | NA | 456 | -1.29705 | True |
| F-rear_end_ratio-S3-E | elderly_ratio | 0.1 | NA | 456 | -0.0283402 | True |
| F-rear_end_ratio-S3-E | children_ratio | 0.05 | NA | 456 | 0.798066 | True |
| F-rear_end_ratio-S3-E | osm_road_density | 5 | NA | 456 | 0.665262 | True |
| F-rear_end_ratio-S3-E | osm_major_road_ratio | 0.1 | NA | 456 | 0.741462 | True |
| F-pedestrian_collision_ratio-S3-E | population_density | 10000 | NA | 456 | 0.966043 | True |
| F-pedestrian_collision_ratio-S3-E | elderly_ratio | 0.1 | NA | 456 | 0.581093 | True |
| F-pedestrian_collision_ratio-S3-E | children_ratio | 0.05 | NA | 456 | 0.14644 | True |
| F-pedestrian_collision_ratio-S3-E | osm_road_density | 5 | NA | 456 | -0.39584 | True |
| F-pedestrian_collision_ratio-S3-E | osm_major_road_ratio | 0.1 | NA | 456 | -0.620017 | True |

## Table 4 — Complete T5 age AMEs (five components, pp)

| model_id | variable | increment | component | N | AME | finite_reliable_point |
| --- | --- | --- | --- | --- | --- | --- |
| M-T5-S3-E | elderly_ratio | 0.1 | 0 | 456 | -3.15763 | True |
| M-T5-S3-E | elderly_ratio | 0.1 | 1 | 456 | 4.66871 | True |
| M-T5-S3-E | elderly_ratio | 0.1 | 2 | 456 | -1.12726 | True |
| M-T5-S3-E | elderly_ratio | 0.1 | 3 | 456 | -0.695782 | True |
| M-T5-S3-E | elderly_ratio | 0.1 | 4 | 456 | 0.31196 | True |
| M-T5-S3-E | children_ratio | 0.05 | 0 | 456 | -0.333859 | True |
| M-T5-S3-E | children_ratio | 0.05 | 1 | 456 | 0.0114475 | True |
| M-T5-S3-E | children_ratio | 0.05 | 2 | 456 | 0.507905 | True |
| M-T5-S3-E | children_ratio | 0.05 | 3 | 456 | 0.57226 | True |
| M-T5-S3-E | children_ratio | 0.05 | 4 | 456 | -0.757753 | True |

## Table 5 — Complete C4 supplementary AMEs (all components, pp)

Component依序0追撞、1側撞、2人車代理、3Other valid；參照3只供識別。

| model_id | variable | increment | component | N | AME | finite_reliable_point |
| --- | --- | --- | --- | --- | --- | --- |
| M-C4-S3-E | population_density | 10000 | 0 | 456 | -1.26325 | True |
| M-C4-S3-E | population_density | 10000 | 1 | 456 | -1.05404 | True |
| M-C4-S3-E | population_density | 10000 | 2 | 456 | 1.01415 | True |
| M-C4-S3-E | population_density | 10000 | 3 | 456 | 1.30315 | True |
| M-C4-S3-E | elderly_ratio | 0.1 | 0 | 456 | 0.0140878 | True |
| M-C4-S3-E | elderly_ratio | 0.1 | 1 | 456 | 0.37389 | True |
| M-C4-S3-E | elderly_ratio | 0.1 | 2 | 456 | 0.639202 | True |
| M-C4-S3-E | elderly_ratio | 0.1 | 3 | 456 | -1.02718 | True |
| M-C4-S3-E | children_ratio | 0.05 | 0 | 456 | 0.800057 | True |
| M-C4-S3-E | children_ratio | 0.05 | 1 | 456 | 0.151151 | True |
| M-C4-S3-E | children_ratio | 0.05 | 2 | 456 | 0.153636 | True |
| M-C4-S3-E | children_ratio | 0.05 | 3 | 456 | -1.10484 | True |
| M-C4-S3-E | osm_road_density | 5 | 0 | 456 | 0.647854 | True |
| M-C4-S3-E | osm_road_density | 5 | 1 | 456 | 1.21392 | True |
| M-C4-S3-E | osm_road_density | 5 | 2 | 456 | -0.424824 | True |
| M-C4-S3-E | osm_road_density | 5 | 3 | 456 | -1.43695 | True |
| M-C4-S3-E | osm_major_road_ratio | 0.1 | 0 | 456 | 0.762866 | True |
| M-C4-S3-E | osm_major_road_ratio | 0.1 | 1 | 456 | -0.697741 | True |
| M-C4-S3-E | osm_major_road_ratio | 0.1 | 2 | 456 | -0.590716 | True |
| M-C4-S3-E | osm_major_road_ratio | 0.1 | 3 | 456 | 0.525591 | True |

## Table 6 — Topology same456 comparison; point only

| model_id | variable | increment | component | N | AME | finite_reliable_point |
| --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | osm_road_density | 5 | NA | 456 | 2.5373 | True |
| F-intersection_ratio-S3-E | osm_major_road_ratio | 0.1 | NA | 456 | -1.57695 | True |
| EXT-I2-intersection | osm_road_density | 5 | NA | 456 | 1.61516 | True |
| EXT-I2-intersection | osm_major_road_ratio | 0.1 | NA | 456 | 0.0885505 | True |
| EXT-I2-intersection | osm_junction_nodes_per_road_km | 1 | NA | 456 | 1.65148 | True |
| EXT-I3-intersection | osm_major_road_ratio | 0.1 | NA | 456 | -0.249476 | True |
| EXT-I3-intersection | osm_junction_node_density | 100 | NA | 456 | 4.29235 | True |
| EXT-I2-JU-intersection | osm_road_density | 5 | NA | 456 | 1.63695 | True |
| EXT-I2-JU-intersection | osm_major_road_ratio | 0.1 | NA | 456 | -0.0312253 | True |
| EXT-I2-JU-intersection | osm_junction_nodes_per_road_km_JU_sensitivity | 1 | NA | 456 | 1.6068 | True |

## Table 7 — Primary burden endpoints failed qualification; no accepted CMR

| model_id | variable | N | finite_reliable_point | accepted_CMR | optimizer_endpoint_CMR_DIAGNOSTIC_ONLY | optimizer_endpoint_AME_DIAGNOSTIC_ONLY |
| --- | --- | --- | --- | --- | --- | --- |
| P-J-freeA-S3 | population_density | 456 | False | NA | 0.812277 | -26.7474 |
| P-J-freeA-S3 | elderly_ratio | 456 | False | NA | 1.08257 | 10.2066 |
| P-J-freeA-S3 | children_ratio | 456 | False | NA | 1.18718 | 22.0733 |
| P-J-freeA-S3 | osm_road_density | 456 | False | NA | 1.30994 | 34.7323 |
| P-J-freeA-S3 | osm_major_road_ratio | 456 | False | NA | 1.06268 | 7.8211 |
| P-N-areaTime-S3 | population_density | 456 | False | NA | 0.981444 | -1.81601 |
| P-N-areaTime-S3 | elderly_ratio | 456 | False | NA | 1.15147 | 13.6748 |
| P-N-areaTime-S3 | children_ratio | 456 | False | NA | 1.23131 | 20.1747 |
| P-N-areaTime-S3 | osm_road_density | 456 | False | NA | 1.55941 | 43.0782 |
| P-N-areaTime-S3 | osm_major_road_ratio | 456 | False | NA | 0.974923 | -2.46233 |
| P-N-freeA-S3 | population_density | 456 | False | NA | 0.811034 | -20.3071 |
| P-N-freeA-S3 | elderly_ratio | 456 | False | NA | 1.11019 | 10.135 |
| P-N-freeA-S3 | children_ratio | 456 | False | NA | 1.20037 | 17.7068 |
| P-N-freeA-S3 | osm_road_density | 456 | False | NA | 1.30938 | 26.135 |
| P-N-freeA-S3 | osm_major_road_ratio | 456 | False | NA | 1.05105 | 4.82735 |

## Table 8 — Area and valid-N offset contracts; free-area qualifications

| model_id | N | outcome_mean | offset | free_area | point_qualified | gamma_endpoint | gamma_equals1_test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-N-freeA-S3 | 456 | 96.9561 | none | gamma log(fixed area), free coefficient | False | 0.344995 | NA; primary failed / no admissible covariance |
| P-J-freeA-S3 | 456 | 128.647 | none | gamma log(fixed area), free coefficient | False | 0.341253 | NA; primary failed / no admissible covariance |
| P-N-areaTime-S3 | 456 | 96.9561 | log(period_years * fixed area) | none | False | NA | NA; primary failed / no admissible covariance |
| P-J-validN-S3 | 456 | 128.647 | log(injuries_valid_accident_count) | none | False | NA | NA; primary failed / no admissible covariance |
| P-N-freeA-S2 | 456 | 96.9561 | none | gamma log(area) | True | 0.269758 | NA; primary failed / no admissible covariance |
| P-J-freeA-S2 | 456 | 128.647 | none | gamma log(area) | True | 0.26638 | NA; primary failed / no admissible covariance |

## Table 9 — Numerical versus substantive covariance qualifications

| model_id | N | point_qualified | numerical_covariance_qualified | substantive_inference_qualified | formal_SE_CI_p |
| --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | 456 | True | True | False | NA |
| F-rear_end_ratio-S3-E | 456 | True | True | False | NA |
| F-pedestrian_collision_ratio-S3-E | 456 | True | True | False | NA |
| M-T5-S3-E | 456 | True | True | False | NA |
| P-N-freeA-S3 | 456 | False | False | False | NA |
| P-J-freeA-S3 | 456 | False | False | False | NA |
| P-N-areaTime-S3 | 456 | False | False | False | NA |

## Table 10 — Fixed eleven restrictions and Holm family (NA retained)

| contrast_id | hypothesis | model_id | X | df | numerical_covariance_valid | substantive_inference_qualified | Wald | raw_p | Holm_adjusted_p | family_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PC01 | H6-1 | F-rear_end_ratio-S3-E | osm_major_road_ratio | 1 | True | False | NA | NA | NA | 11 |
| PC02 | H6-1 | F-intersection_ratio-S3-E | osm_major_road_ratio | 1 | True | False | NA | NA | NA | 11 |
| PC03 | H6-2 | F-intersection_ratio-S3-E | osm_road_density | 1 | True | False | NA | NA | NA | 11 |
| PC04 | H6-3 | F-pedestrian_collision_ratio-S3-E | population_density | 1 | True | False | NA | NA | NA | 11 |
| PC05 | H6-4 | M-T5-S3-E | elderly_ratio | 4 | True | False | NA | NA | NA | 11 |
| PC06 | H6-4 | M-T5-S3-E | children_ratio | 4 | True | False | NA | NA | NA | 11 |
| PC07 | H6-5 | P-N-freeA-S3 | osm_road_density | 1 | False | False | NA | NA | NA | 11 |
| PC08 | H6-5 | P-N-freeA-S3 | osm_major_road_ratio | 1 | False | False | NA | NA | NA | 11 |
| PC09 | H6-5 | P-J-freeA-S3 | osm_road_density | 1 | False | False | NA | NA | NA | 11 |
| PC10 | H6-5 | P-J-freeA-S3 | osm_major_road_ratio | 1 | False | False | NA | NA | NA | 11 |
| PC11 | H6-6 | P-N-areaTime-S3 | population_density | 1 | False | False | NA | NA | NA | 11 |

## Table 11 — LODO finite deletion ranges, not confidence intervals

| parent | variable | component | eligible_drops | minimum | maximum | maximum_abs_difference | direction_preserved_N |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | osm_major_road_ratio | NA | 12 | -1.88013 | -1.24638 | 0.330565 | 12 |
| F-intersection_ratio-S3-E | osm_road_density | NA | 12 | 2.08586 | 3.19478 | 0.657482 | 12 |
| F-pedestrian_collision_ratio-S3-E | population_density | NA | 12 | 0.852538 | 1.12251 | 0.156472 | 12 |
| F-rear_end_ratio-S3-E | osm_major_road_ratio | NA | 12 | 0.527088 | 0.896107 | 0.214374 | 12 |
| M-T5-S3-E | children_ratio | 0 | 12 | -0.606436 | -0.167798 | 0.272577 | 12 |
| M-T5-S3-E | children_ratio | 1 | 12 | -0.849963 | 0.328333 | 0.861411 | 9 |
| M-T5-S3-E | children_ratio | 2 | 12 | 0.27683 | 0.78648 | 0.278575 | 12 |
| M-T5-S3-E | children_ratio | 3 | 12 | 0.354065 | 0.97013 | 0.39787 | 12 |
| M-T5-S3-E | children_ratio | 4 | 12 | -1.02462 | -0.245629 | 0.512124 | 12 |
| M-T5-S3-E | elderly_ratio | 0 | 12 | -3.67125 | -1.97349 | 1.18413 | 12 |
| M-T5-S3-E | elderly_ratio | 1 | 12 | 2.59822 | 5.4053 | 2.07049 | 12 |
| M-T5-S3-E | elderly_ratio | 2 | 12 | -2.02916 | 0.00899601 | 1.13626 | 11 |
| M-T5-S3-E | elderly_ratio | 3 | 12 | -1.09366 | -0.25496 | 0.440823 | 12 |
| M-T5-S3-E | elderly_ratio | 4 | 12 | -0.562108 | 1.19401 | 0.88205 | 9 |

## Table 12 — Annual actual models; failed baselines not replaced

比例AME單位為pp，計數AME為每里期望觀測數改變，不能混同比較。finite_reliable_point=False列僅最佳化端點診斷，不是合格AME；完整effect_unit與分母見CSV Registry。

| model_id | variable | N | AME | finite_reliable_point | parent_point_qualified | AME_difference |
| --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E-Y2024 | population_density | 456 | 1.3842 | True | True | 0.270795 |
| F-intersection_ratio-S3-E-Y2024 | osm_road_density | 456 | 2.1478 | True | True | -0.389498 |
| F-intersection_ratio-S3-E-Y2024 | osm_major_road_ratio | 456 | -1.53358 | True | True | 0.0433683 |
| F-intersection_ratio-S3-E-Y2025 | population_density | 455 | 0.90129 | True | True | -0.212117 |
| F-intersection_ratio-S3-E-Y2025 | osm_road_density | 455 | 2.78149 | True | True | 0.244186 |
| F-intersection_ratio-S3-E-Y2025 | osm_major_road_ratio | 455 | -1.55064 | True | True | 0.0263063 |
| F-pedestrian_collision_ratio-S3-E-Y2024 | population_density | 456 | 1.10516 | True | True | 0.139115 |
| F-pedestrian_collision_ratio-S3-E-Y2024 | osm_road_density | 456 | -0.407392 | True | True | -0.0115524 |
| F-pedestrian_collision_ratio-S3-E-Y2024 | osm_major_road_ratio | 456 | -0.238491 | True | True | 0.381526 |
| F-pedestrian_collision_ratio-S3-E-Y2025 | population_density | 455 | 0.892223 | True | True | -0.0738195 |
| F-pedestrian_collision_ratio-S3-E-Y2025 | osm_road_density | 455 | -0.569985 | True | True | -0.174146 |
| F-pedestrian_collision_ratio-S3-E-Y2025 | osm_major_road_ratio | 455 | -1.05283 | True | True | -0.432817 |
| F-rear_end_ratio-S3-E-Y2024 | population_density | 456 | -1.11194 | True | True | 0.185107 |
| F-rear_end_ratio-S3-E-Y2024 | osm_road_density | 456 | 0.715314 | True | True | 0.0500523 |
| F-rear_end_ratio-S3-E-Y2024 | osm_major_road_ratio | 456 | 0.659914 | True | True | -0.0815483 |
| F-rear_end_ratio-S3-E-Y2025 | population_density | 455 | -1.33774 | True | True | -0.0406838 |
| F-rear_end_ratio-S3-E-Y2025 | osm_road_density | 455 | 0.582202 | True | True | -0.0830594 |
| F-rear_end_ratio-S3-E-Y2025 | osm_major_road_ratio | 455 | 0.925009 | True | True | 0.183547 |
| P-J-freeA-S3-Y2024 | population_density | 456 | -12.9727 | True | False | NA |
| P-J-freeA-S3-Y2024 | osm_road_density | 456 | 17.337 | True | False | NA |
| P-J-freeA-S3-Y2024 | osm_major_road_ratio | 456 | 4.19963 | True | False | NA |
| P-J-freeA-S3-Y2025 | population_density | 456 | -13.7808 | False | False | NA |
| P-J-freeA-S3-Y2025 | osm_road_density | 456 | 17.4075 | False | False | NA |
| P-J-freeA-S3-Y2025 | osm_major_road_ratio | 456 | 3.61848 | False | False | NA |
| P-N-areaTime-S3-Y2024 | population_density | 456 | -0.889354 | False | False | NA |
| P-N-areaTime-S3-Y2024 | osm_road_density | 456 | 21.3209 | False | False | NA |
| P-N-areaTime-S3-Y2024 | osm_major_road_ratio | 456 | -0.938931 | False | False | NA |
| P-N-areaTime-S3-Y2025 | population_density | 456 | -0.935681 | False | False | NA |
| P-N-areaTime-S3-Y2025 | osm_road_density | 456 | 21.7664 | False | False | NA |
| P-N-areaTime-S3-Y2025 | osm_major_road_ratio | 456 | -1.53517 | False | False | NA |
| P-N-freeA-S3-Y2024 | population_density | 456 | -9.90888 | True | False | NA |
| P-N-freeA-S3-Y2024 | osm_road_density | 456 | 13.0445 | True | False | NA |
| P-N-freeA-S3-Y2024 | osm_major_road_ratio | 456 | 2.5876 | True | False | NA |
| P-N-freeA-S3-Y2025 | population_density | 456 | -10.3969 | False | False | NA |
| P-N-freeA-S3-Y2025 | osm_road_density | 456 | 13.0986 | False | False | NA |
| P-N-freeA-S3-Y2025 | osm_major_road_ratio | 456 | 2.23528 | False | False | NA |

## Table 13 — Sensitivity budgets and qualification (not success confirmations)

| sensitivity | registered_models | attempted | qualified_points | unqualified_points |
| --- | --- | --- | --- | --- |
| LODO | 84 | 84 | 59 | 25 |
| Annual | 14 | 14 | 10 | 4 |
| LowN | 8 | 8 | 8 | 0 |
| GEO | 18 | 18 | 9 | 9 |
| R20 | 3 | 3 | 0 | 3 |

## Table 14 — Research question evidence and counterevidence

| H | question | actual_answer | status | causal_claim | formal_p |
| --- | --- | --- | --- | --- | --- |
| H6-1 | major→rear/intersection | 追撞AME 0.7415pp；路口 -1.5769pp／major+10pp | Qualified descriptive association; no formal inference | False | NA |
| H6-2 | RD→intersection | AME 2.5373pp／RD+5 | Qualified descriptive association; no formal inference | False | NA |
| H6-3 | population density→pedestrian proxy | AME 0.9660pp／+10000 | Qualified descriptive association; no formal inference | False | NA |
| H6-4 | two ages→complete T5 | 完整五類局部AME見表4；各自全4係數限制保持 | Full composition point estimates; no global inference | False | NA |
| H6-5 | roads→N/J total | 三個主要PPML均未達原分數門檻，不以S2或LODO替代主模型 | Blocked main burden conclusion | False | NA |
| H6-6 | population density→concentration | P-N-areaTime-S3未達原分數門檻，沒有合格主要集中效果 | Blocked main concentration conclusion | False | NA |

## Table 15 — E62-A–D reassessment, no new Finding number

| candidate | assessment | support | counterevidence | Finding_approved |
| --- | --- | --- | --- | --- |
| E62-A | 保留有界條件描述候選 | major與追撞正、與路口負；RD與路口正，完整反向結果保留 | 拓樸加入後major／RD係數改變，不能解釋為機制或中介；正式推論NA | False |
| E62-B | 保留有界條件描述候選 | 人口密度與人車代理條件AME為正 | 集中主要PPML不合格；同源／共同面積與生態限制保持 | False |
| E62-C | 保留完整時間輪廓候選 | 兩年齡的完整T5 AME與有限年度／刪區／低N反證保存 | 局部條件AME不是原四分位端點差；全域推論NA，時間不等於通勤 | False |
| E62-D | 主要負擔條件研究仍受阻 | 原未調整探索保存，部分補充點合格 | 主要PPML與多數敏感度未合格，不能宣稱調整後負擔關聯成立 | False |

## Table 16 — Research and reproducibility limitations

| dimension | actual_limit |
| --- | --- |
| Numerical estimation | 原BFGS與門檻不改；48個真實估計未達資格，不重跑或自動補救 |
| Inference | 數值PSD不是可靠coverage證明；正式SE／CI／p皆NA |
| Spatial support | 1000m有23無鄰居里，Wendland非對角和中位約1.150；207里小於1 |
| Fixed city | 456固定里不是隨機抽樣；未建立可靠increasing-domain／依賴範圍依據 |
| Twelve districts | FE不消除區內相依；cluster矩陣rank不足，不用小G未驗證修正 |
| Exposure | 人口／面積／道路不是車流、VKT或行人暴露，不作個人風險 |
| Composition | T5/C4閉合、未知15不入Other、時段長度不同，參照不是刪類別 |
| Burden | J為已知受傷和，Nvalid44211；N／J／J除N衍生相依，主模型不合格 |
| Sources | B2受限觀測分區、B3固定快照、MRT2026後期；未新增資料 |
| Topology | 原Node非實體路口真值；J/L為inclusive道路分母，JU不是上界 |
| Robustness | 年度／LODO／低N／GEO改變投影或樣本，不是獨立確認或預測CV |
| Reproducibility | ModeA；原固定ZIP／權利依賴與Windows kernel流程保持，FullModeB未驗證 |

## 技術與研究解讀

全部模型一個初始值、一次原BFGS或核准OLS解析估計；失敗保留，無結果導向重跑。等里與分母加權目標不同，所有模型的主要AME平均仍等里，另存分母平均。有限變化與全市／區內支持超出數亦已保存；展示增量不代表觀測範圍內的因果介入。

LODO只比較保留樣本的投影；主模型不合格時，不用刪區模型改名補成主研究。年度模型使用真年度B1、重複固定B2/B3，2025零事故里在計數中保留，在自己N0比例中排除；不是912獨立里。原S1–S3的18個資料資格通過，估計資格另列；沒有重跑GIS或補造joint組成。R20只移除明確True10、保留Unknown418。

本輪既有Helper保持原SHA。最初人工封存呼叫端錯誤、加權T5浮點差分取消誤差、Ledger寫入前暫時鎖定及主要模型圖表ID型別修正均留版本紀錄；這些修正未新增真實擬合、未替換數值門檻或研究問題。繪圖曾有字型快取權限提示，使用工作區暫存字型設定；無套件／原環境／ACL／安全變更。

獨立Validator從原source數值、逐列score、跨類別Hessian及covariance／Delta／Moran不同算式核對，未重叫生產Helper當獨立證據。實際驗證總數、Notebook clean kernel／PNG／error與逐檔SHA以最終清冊為準。ModeA本機可核對，FullModeB／跨機器未驗證，原ZIP與來源權利限制保持。

## 交付與人工決策

三份正式Notebook、三份單元報告、本整合報告、3分鐘摘要、50項資格矩陣、全部模型與分母／sample／score／H／完整AME Jacobian、失敗Ledger、原11限制與NA原因、Checkpoint及Manifest一併交付。

下一步是審閱合格比例／組成的實質意義、拓樸有限補充與全部反證，及主要PPML／空間推論的受阻原因。如需修改數值實作或重估，另定方法驗證、停止規則與新預算；本輪不自行補跑。新Finding、Chapter7整合與Chapter9最終交付均未授權。

三共同作者與DA詹明翰／DE謝子詮／PM曾翊涵預定職責保持；Codex協助實作、統計、圖表與核對，不冒充各人實際人工工作。Git只讀，HEAD與stage狀態見最終稽核，cached origin不是即時push證據。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Chapter 6 association batch with numerical and inference qualifications`。

**最終B27交付即STOP；不是已核准研究結論或全面模型成功。**

## 最終乾淨執行與獨立驗證

| path | clean_kernel | code_cells | PNG | errors | review_fit_calls | sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| data/code/prepare_chapter6_topology_supplementary_layer.ipynb | True | 4 | 0 | 0 | 0 | 69c6f9aacde5eb385321b8d9e0c4c59cdfca0dca13cfa25ae615dd27300035ed |
| data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb | True | 4 | 0 | 0 | 0 | 4e9e535dcbb8ea7cf4dfd984e6fec0cd32b66a5fc38546090ab9d3a7e3ff4643 |
| finding/taipei_accident_composition_conditional_association.ipynb | True | 21 | 13 | 0 | 0 | 410c970878891583037af6b886481a61b6a07714845f38ef60faad1c0974cb57 |
| finding/taipei_accident_burden_conditional_association.ipynb | True | 16 | 10 | 0 | 0 | 8ed6025a8936dcb314dc1fbb0e888a1f54eb61e03067e52a0552bb8b461cb7c2 |
| finding/taipei_spatial_inference_robustness_analysis.ipynb | True | 37 | 17 | 0 | 0 | 8926c514458be84d14f90b6b5fd4b3a0262b9bacc869931bea6a772f42b296c4 |

模型來源／數值獨立核對7,885項通過，另397項獨立推論算式／預算／保護核對通過；18個授權拒絕案例未執行禁止操作。前序2,546檔保持，PROJECT僅兩現行列及本輪追加，還原原列後前綴bytes一致。計數模型單位工作權重與offset原分母已分開登錄，參數／score／H／預測payload逐位未變。

## 50項實際技術／方法驗收

| number | criterion | status | evidence |
| --- | --- | --- | --- |
| 1 | 原資料完整保護 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 2 | 原核准 Protocol 正確讀取 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 3 | Unit 6.2B 最終學生驗收登錄 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 4 | 獨立道路拓樸補充資料層登錄 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 5 | 原171核心模型預算保持 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 6 | 道路拓樸補充預算不超過4 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 7 | 真實模型合計不超過175 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 8 | 高維人工方法資格 | Qualified pass | 原8次封存失敗保留，新授權8次數值驗證通過；穩定score/曲率而optimizer旗標False；一個同固定步長Decimal覆核 |
| 9 | 原五項核心變數保持 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 10 | 原 REG-S3 保持 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 11 | 原11項主要限制保持 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 12 | 事故比例分母資格 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 13 | Fractional Logit 主要模型 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 14 | Grouped Binomial 補充模型 | Qualified pass | 原W模型3個trial加權fractional/grouped score合格；不宣稱事件獨立或正式binomial分布成立 |
| 15 | OLS 基準 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 16 | T5 完整組成 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 17 | C4 完整組成 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 18 | 完整組成閉合 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 19 | 比例及組成 AME | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 20 | 道路拓樸 EXT-I2 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 21 | 道路拓樸 EXT-I3 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 22 | J＋U 敏感度 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 23 | 補充模型同樣本比較 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 24 | PPML 事故總量 | Fail | 主要P-N-freeA-S3未達score門檻；端點保存、不重跑，不以補充模型替代 |
| 25 | PPML 受傷負擔 | Fail | 主要P-J-freeA-S3未達score門檻，無合格主要受傷負擔效果 |
| 26 | 面積時間 Offset | Fail | 資料offset domain合法；主要P-N-areaTime-S3估計未達門檻，不能當方法成功 |
| 27 | 有效事故 Offset | Fail | 正值Nvalid44211使用正確，但P-J-validN-S3未達score門檻 |
| 28 | 自由面積係數 | Qualified pass | S2兩個自由面積估計合格；主要REG-S3自由面積未合格；gamma=1正式判定NA |
| 29 | 共同分母研究 | Qualified pass | 原量／密度／自由面積／offset契約與有限補充完成；主要負擔效果受阻 |
| 30 | NB2 保持暫緩 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 31 | Spatial HAC 核函數 | Qualified pass | 原Wendland/Bartlett固定6規格；數值算式與實質推論資格分開 |
| 32 | 空間鄰域支持 | Qualified pass | 原1000m有限支持如實保留；不聲稱鄰域數足以保證推論 |
| 33 | Covariance 合法性 | Qualified pass | 63位置中36實算、32數值合法、4cluster rank不足；27父模型受阻 |
| 34 | 合法 AME covariance | Qualified pass | 32份完整Delta GVG保存，T5閉合秩不足不反轉；沒有正式AME SE/CI資格 |
| 35 | 殘差 Moran 診斷 | Qualified pass | 44位置中32描述Moran、12父模型不合格NA；原W/孤立/ID保持；無置換p |
| 36 | 84項 LODO 資格 | Qualified pass | 84次LODO中59合格25未合格；原主負擔未合格，不以刪區值替換；有限範圍非CI |
| 37 | 14項年度模型資格 | Qualified pass | 14次年度中10合格4未合格；2025比例455、count456，固定B2/B3非獨立驗證 |
| 38 | 低分母敏感度 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 39 | S1–S3 條件式研究 | Qualified pass | 18資料資格均通過；9比例估計合格、9負擔未合格；未重做GIS |
| 40 | R20 敏感度 | Fail | 原3次R20敏感度已嘗試但均未達分數門檻；只移除True10保留Unknown418，不能宣稱模型穩健 |
| 41 | 原11項 Wald 限制 | Blocked | 11限制R完整保留，PC05/06各df4；因實質推論資格不足不執行正式Wald |
| 42 | 固定11項 Holm 家族 | Qualified pass | 固定11 family及NA處理通過；11個實測p與adjusted-p均NA，placeholder1不當結果 |
| 43 | 模型失敗正確保存 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 44 | 推論不可靠時保留 NA | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 45 | 三份正式 Notebook | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 46 | 獨立數值及資料驗證 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 47 | Completion Reports | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 48 | Checkpoints 及 Manifests | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 49 | 未自行核准新 Finding | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
| 50 | 未執行 Chapter 7 及 Git 寫入 | Pass | 授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論 |
