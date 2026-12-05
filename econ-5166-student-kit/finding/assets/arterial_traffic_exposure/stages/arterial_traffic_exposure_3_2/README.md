# ATER-3.2：都市環境、事故、原模型與交通活動背景整合

先讀[Completion Report](ATER_3_2_Completion_Report.md)及[已執行Review Notebook](ATER3_2_Review.ipynb)。本輪是已授權Outcome-aware背景整合，未選最終案例、未進入3.3。正式87%，P21 STOP。

| 功能 | 檔案／單位 |
| --- | --- |
| 事前規格及來源 | ATER_3_2_Integration_Protocol.json、source_input_pins.json（46）、source_input_pins_exact_AM_addendum.json（6）、source_data_inventory.csv |
| 每里一列主表 | village_master_456.csv、updated_114／original_104／new_10／non_candidate_342各子表；不可由交通長表加總事故 |
| 年度／時段位置 | village_year_accident_background.csv（912）、village_time_location_accident_background.csv（13680，含未知）、village_exact_AM_accident_background.csv（1368） |
| 車種／模型 | village_vehicle_accident_background.csv（五車種欄NA）、village_model_fitted_residual_registry.csv、model_specification_registry.csv、original_case_reconciliation.csv |
| 原生與局部加權 | village_traffic_activity_integrated_long.csv（2808）、village_traffic_activity_local_weighted_registry.csv（2580原分層）、updated_aggregation_scope_audit.csv；沒有單一里交通分數 |
| 比較／共同分位 | candidate_population_comparison、accident_burden_group_comparison、accident_composition_group_comparison、environment_distribution_comparison、model_fit_gap_group_comparison、standardized_mean_difference_registry、common_quantile_cutpoints／coverage、candidate_accident_burden_share、district_research_background_summary等CSV |
| Q6與依賴 | q6_village_pair_background_comparison.csv（8池內對）、q6_scope_level_background_registry.csv（40全市範圍，其中36池內）、q6_existing_versioned_lineage.csv（88）、shared_corridor_background_registry.csv（6441池內無序里對） |
| 案例輸入及限制 | traffic_accident_comparability_registry、traffic_eligibility_outcome_crosswalk、case_type_feasibility_registry、ater_3_3_input_readiness_registry、unresolved_issue_registry等CSV |
| 字典／摘要／基準 | integration_data_dictionary、numeric_variable_summary、categorical_variable_summary、baseline_reconciliation_registry、traffic_baseline_reconciliation_registry、source_village_label_discrepancies等CSV |
| 圖與驗證 | figures/13圖、figure_registry.csv、evidence/獨立核對與初版歷史、independent_verification.json、output_manifest.json |

CSV是UTF-8 BOM，空欄代表NA；來源明示0仍是0，不將未知填0。全里事故與局部指定日動作是不同單位，不相除作事故率。T1為06–09，原A1精確AM為07–09，兩者分開；後者經原T24hour7+8核對，初版NA歷史在evidence/pre_AM_audit/。糖廍／糖蔀同ID兩標籤保留。原104／新增10／114／342，以及119正幾何／5微小警示不得混淆。

本輪使用者指定只在data/temp獨立目錄輸出，覆蓋skills一般data/processed／finding與PROJECT登記位置。Notebook依template順序只讀本包已準備並SHA綁定表／圖；實際整合程式在code/，不呼叫原producer。正式封存／Git由學生於研究驗收後另授權。不要重新執行完成程式以覆寫本包；重現請在相同相對來源結構的獨立受控副本。

圖表保留政府既有來源及©OpenStreetMap contributors／ODbL；照片與原GIS/PBF不包含於普通Git提案。本機可讀及里級彙整均不等於全面再散布權。來源／本包SHA不代替資料語意與研究接受。
