# Unit 6.5 — taipei_spatial_inference_robustness_analysis Completion Report

2026-12-03；繁體中文；Mode A。**技術範圍交付，研究資格逐項揭露；最終B27後STOP。**

127敏感度均依原ID嘗試，86合格、41未合格。63cov位置、44Moran位置及固定11限制完整保留。32cov數值合法、4cluster秩不足、27父模型受阻；實質推論皆未有足夠支持。全部正式檢定NA，不解讀為無關聯。

實際127次估計，86數值合格、41未合格；未將已完成嘗試冒充方法成功。原數值容許值、一次BFGS／解析OLS、分母與無免費重跑政策保持。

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


[正式Notebook](../../taipei_spatial_inference_robustness_analysis.ipynb)／[整合報告](../../../report/taipei-chapter6-association-batch-completion.md)。全參數、完整分子分母／sample順序、score、Hessian、原量綱轉換、AME Jacobian、有限變化支持旗標與失敗紀錄見`finding/assets/taipei_chapter6_association_execution/`。

正式進度74%保持，新Finding與學生／教授／全組驗收Pending；Codex無Git寫入，學生自行VS Code提交。ModeA本機，FullModeB未驗證；來源時點、共同分母、缺交通暴露及生態解讀限制不解除。

## 最終乾淨執行與獨立驗證

| path | clean_kernel | code_cells | PNG | errors | review_fit_calls | sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| data/code/prepare_chapter6_topology_supplementary_layer.ipynb | True | 4 | 0 | 0 | 0 | 69c6f9aacde5eb385321b8d9e0c4c59cdfca0dca13cfa25ae615dd27300035ed |
| data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb | True | 4 | 0 | 0 | 0 | 4e9e535dcbb8ea7cf4dfd984e6fec0cd32b66a5fc38546090ab9d3a7e3ff4643 |
| finding/taipei_accident_composition_conditional_association.ipynb | True | 21 | 13 | 0 | 0 | 410c970878891583037af6b886481a61b6a07714845f38ef60faad1c0974cb57 |
| finding/taipei_accident_burden_conditional_association.ipynb | True | 16 | 10 | 0 | 0 | 8ed6025a8936dcb314dc1fbb0e888a1f54eb61e03067e52a0552bb8b461cb7c2 |
| finding/taipei_spatial_inference_robustness_analysis.ipynb | True | 37 | 17 | 0 | 0 | 8926c514458be84d14f90b6b5fd4b3a0262b9bacc869931bea6a772f42b296c4 |

模型來源／數值獨立核對7,885項通過，另397項獨立推論算式／預算／保護核對通過；18個授權拒絕案例未執行禁止操作。前序2,546檔保持，PROJECT僅兩現行列及本輪追加，還原原列後前綴bytes一致。計數模型單位工作權重與offset原分母已分開登錄，參數／score／H／預測payload逐位未變。
