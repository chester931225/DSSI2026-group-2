# ATER-3.1C：已接受的有限補強封存子集

本目錄是ATER-3.1C-A選擇性本機副本，待學生手動Stage／Commit／Push。原[研究報告](ATER_3_1C_Completion_Report.md)為當時快照；新的[接受紀錄](STUDENT_ACCEPTANCE_ATER_3_1C_A.json)採用更新114里，同時保留原104及歷史資格。不推定教授或全組已接受。正式87%，P21 STOP，原Yellow／B保持。

優先閱讀[Protocol](ATER_3_1C_Reinforcement_Protocol.json)、[更新456里](updated_village_eligibility_456.csv)、[新增10里](new_candidate_village_registry.csv)、[前後資格](eligibility_types_before_after.csv)及[最終驗證](independent_verification.json)。456／原104／新增10／更新114／其餘342分開；104個來源配對不是104個行政里。長度及道路採updated_effective_m、updated_inclusive_m、updated_road_families；繼承的updated_positive_geometry_m等是舊3.1快照。

只有指定日、一般車道原生直進事件的有限代理。EI022與EI064 D機車未解來源、NA、日期、方向、時窗、非同步及共享依賴保留；不能用於未調整機車數主張，不建單一里分數。114里涉及12區，不具全市代表性。完整方向總流量合格數仍0，真實監測長與全年暴露未知。

共享來源的發布檔為[完整里對精簡欄位表](updated_shared_source_dependency.public.csv)：全部103740列與原順序不變，只保留village_a、village_b、dependency_type、shared_original_directed_edge_count、Q6_compatible_scope_exists、A_or_Q6_statistically_independent。來源ID／道路／工作簿陣列仍在本機原完整表，原SHA與投影規則見[映射](ARCHIVAL_SOURCE_MAP.csv)。這不是新依賴計算；Q5／Q6不是統計獨立。[Q6精確範圍](updated_q6_comparable_peer_registry.csv)及[去重里對](updated_q6_unique_village_pairs.csv)另保存。

history/pre_conditional/下所選資料均為**已被修正的初步證據**，不得當作最終資格。因Windows路徑限制，此處精確副本對應原evidence/earlier_attempts/before_conditional_direction_review/，逐檔映射保留原SHA。條件標籤修正將新增6配對降為5；[歷史索引](evidence/preliminary_conditional_review_history.json)、[初步資格摘要](history/pre_conditional/evidence/qualification_complete.json)、[處理紀錄](processing_attempt_log.json)、[修正後路徑診斷](evidence/original_path_candidates.csv)及最終驗證共同保存原因。其他完整歷史仍留本機並由原full seal綁定，沒有刪除失敗。初版publication review的README容量是較早快照，本輪依最終提案與實際SHA審查，不修改原表。

[重現路徑說明](REPLAY_PATH_MAPPING.md)與[來源映射](ARCHIVAL_SOURCE_MAP.csv)區別原件、精簡副本及新support。原報告部分連結指向HOLD檔，維持原文；完整OOXML、照片、交通工作簿、PBF、大型Node／Way／格長表、初始native證據與完整seal留受控本機。source_metadata、visual_review及path診斷只有有限文字／拓樸證據，沒有來源照片。code只靜態檢查及原bytes複製；Notebook與9圖是原保存輸出，本輪未執行。

[新subset seal](archive_subset_manifest.json)排除自身，不替換原full seal或前輪seal。verify_archive_subset.py只核對本子集bytes，不重播研究、不讀原資料或Git。Git blob身分只是現有規則的預期值，不是提交／Push證據。這個子集不是完整資料備份。

使用權沿用[既有來源與授權說明](../../LICENSE_AND_SOURCE_NOTICES.md)、政府開放例外及第三方／照片限制；OSM資料保留©OpenStreetMap contributors／ODbL。圖表與Notebook保留原署名，不新增全面再散布許可。私人Repository同樣需審查。不再擴展道路、不進入ATER-3.2、不選最終案例或讀事故Outcome。
