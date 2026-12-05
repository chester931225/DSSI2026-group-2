# ATER-3.1交通活動指標與行政里資格

Author：Codex（技術協助，待學生人工研究審查）
CreatedAt：2026-12-05T02:41:53.948603+08:00
LastModifiedAt：2026-12-05T02:41:53.948603+08:00

目的：Outcome-blind資料資格層，不選最終案例。先讀[完成報告](ATER_3_1_Completion_Report.md)與[方法](traffic_activity_indicator_methodology.md)。

輸入：77個原有本機來源pins及helper欄位補充；18份原9站×2年XLSX有限核對。所有原始來源仍位於原兄弟目錄，沒有搬移、修改或新增下載。

輸出：固定456及原104資格、Q1–Q7、原生來源／區段×年×車種×窗、局部加權、兩兩依賴、11圖、Notebook及驗證。CSV為UTF-8 BOM，JSON欄為JSON字串；未知純量空白，不能fillna(0)。0只可為原明示0或有限資格／幾何計數。

- [456主清冊](village_traffic_eligibility_456.csv)、[原104](village_traffic_eligibility_original_104.csv)。
- [來源長表](village_segment_traffic_activity_long.csv)、[嚴格局部加權](village_traffic_activity_proxy.csv)，不是單一里交通量。
- [跨年](cross_year_comparability_registry.csv)、[AMPM](am_pm_comparability_registry.csv)、[車種](vehicle_comparability_registry.csv)。
- [依賴](village_pair_source_dependency.csv)覆蓋全103740個不排序配對；A不等於獨立。
- [幾何](village_geometry_coverage_registry.csv)及[分範圍共邊](village_comparison_coverage_by_scope.csv)不同口徑不能互換。
- code/依完成報告順序重現；在獨立副本執行，勿覆寫此包或執行舊producer。原始sources由相對路徑與SHA恢復；本輪沒有為Git任意改來源程式。
- [Notebook](ATER3_1_Review.ipynb)只讀保存結果，包含資料描述、前10列、摘要與實際圖。
- [增量提案](proposed_git_archive_allowlist.csv)不是發布許可；runtime及evidence原生來源不直接上傳。

87%，P21STOP。未選最終案例，等待學生審查及另行ATER-3.2授權。

重要來源限制：114EI022 A機車原保存小數的未調整車輛數意義未解；8個分層unadjusted_count_proxy留NA，請先讀noninteger_native_source_review.csv及排除診斷。不得只依資格總數判為全部整數車流。
