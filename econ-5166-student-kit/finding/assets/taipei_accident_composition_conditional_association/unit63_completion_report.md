# Unit 6.3 — taipei_accident_composition_conditional_association Completion Report

2026-12-03；繁體中文；Mode A。**技術範圍交付，研究資格逐項揭露；最終B27後STOP。**

32核心＋3拓樸均數值合格；RD對路口AME+2.5373pp、major對追撞+0.7415pp、人口密度對人車代理+0.9660pp。完整T5高齡／幼年各五類保持；拓樸IR AME+1.6515pp。SE／CI／p因Unit6.5實質推論資格不足保留NA。

實際35次估計，35數值合格、0未合格；未將已完成嘗試冒充方法成功。原數值容許值、一次BFGS／解析OLS、分母與無免費重跑政策保持。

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


[正式Notebook](../../taipei_accident_composition_conditional_association.ipynb)／[整合報告](../../../report/taipei-chapter6-association-batch-completion.md)。全參數、完整分子分母／sample順序、score、Hessian、原量綱轉換、AME Jacobian、有限變化支持旗標與失敗紀錄見`finding/assets/taipei_chapter6_association_execution/`。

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
