# Unit 6.4 — taipei_accident_burden_conditional_association Completion Report

2026-12-03；繁體中文；Mode A。**技術範圍交付，研究資格逐項揭露；最終B27後STOP。**

12次中5次合格、7次未達門檻，三個主要PPML均未合格。原量、area/time／valid-N offset及自由γ契約保持；端點CMR只供診斷，不能當主要研究結果。S2等補充合格不替代原REG-S3。NB2暫緩，沒有重跑。

實際12次估計，5數值合格、7未合格；未將已完成嘗試冒充方法成功。原數值容許值、一次BFGS／解析OLS、分母與無免費重跑政策保持。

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


[正式Notebook](../../taipei_accident_burden_conditional_association.ipynb)／[整合報告](../../../report/taipei-chapter6-association-batch-completion.md)。全參數、完整分子分母／sample順序、score、Hessian、原量綱轉換、AME Jacobian、有限變化支持旗標與失敗紀錄見`finding/assets/taipei_chapter6_association_execution/`。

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
