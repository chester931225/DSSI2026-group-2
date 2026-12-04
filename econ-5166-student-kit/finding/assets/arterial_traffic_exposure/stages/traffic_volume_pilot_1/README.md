# TV-P1：12路口資料工程與可行性Pilot

技術完成、待學生審查；最終Yellow。正式87%，P21 STOP保持。

[完整A–L報告](Traffic_Volume_Pilot_1_Completion_Report.md)列全部12路口／24站年結果與未通過閘門。

- pilot_protocol.json、pilot_selection_manifest.json：事前規則、127候選框、12選樣及來源SHA。
- pilot_sample_selection.csv：選中／未選中皆保留，不得換站。
- pilot_raw_traffic_counts.csv：原生cell層；pilot_standardized_traffic_counts.csv為獨立標籤映射候選層。
- pilot_vehicle_movement_dictionary.csv、pilot_native_stratum_subtotals.csv：逐表頭字典及限定完整原生小計。
- pilot_aggregation_validation.csv：逐格算術、車道範圍與PDF列內序列證據；不等於唯一車輛總量。
- pilot_candidate_intersection_aggregates.csv：未取得互斥分母的總量／比例保留NA及原因。
- pilot_station_identity_registry.csv、pilot_geographic_evidence_registry.csv、pilot_cross_year_matching.csv：來源身分、原Node與圖像證據；G1仍非官方座標。
- pilot_temporal_coverage.csv、pilot_common_time_windows.csv：方向×15分鐘及完整共同原生窗，不能年化。
- pilot_spatial_integration_feasibility.csv：25/50/100m候選設計，不是事故配對政策。
- pilot_data_limitation_registry.csv、pilot_research_question_feasibility.csv：15項限制及B1/B2/B3研究上限。
- pilot_station_year_qualification.csv、pilot_qualification_matrix.csv、pilot_stop_decision.json：全部24站年與固定閘門。
- evidence/：原OOXML保存、PDF抽文／表格、圖像contact、原Node地圖、緩衝示意、衝突。
- tvp1_*.py：原Python環境的離線重現與獨立核對；禁止重做選樣或把fail改pass。

CSV為UTF-8 BOM；陣列／字典為JSON字串，未知純量留空（不可補0）。source_file相對前次traffic_volume_survey_feasibility根，程式及證據路徑相對本目錄；原資料與新候選層分開。

沒有新下載／API、事故Outcome讀取、模型、PCU重建、AADT／VKT、正式Dataset A/B/C或研究進度更新。完成後停止，等待人工研究審查。
