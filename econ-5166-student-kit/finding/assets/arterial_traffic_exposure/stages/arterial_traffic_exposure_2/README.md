# ATER-2 本機幹道重建可行性

先讀[完整報告](ATER_2_Completion_Report.md)。四幹道、12站點代理、24站年（26個分檔XLSX）固定；所有舊成果保持。

- corridor_candidate_inventory.csv、citywide_topology_continuity_screen.csv：全市metadata／原拓樸候選，非已確認截面。
- corridor_selection_protocol.json、corridor_pilot_selection.csv：先於詳細交通量核對封存的範圍與SHA。
- directional_traffic_qualification.csv：原生一般車道直進小型車與官方PCU分開。
- arterial_segment_registry.csv、segment_reconstruction_feasibility.csv：原有向路徑與指標資格；A限原生分層代理，不是完整方向流量。
- village_case_readiness.csv：456里，17有限描述候選、2微小幾何待審；未選最終6–8里。
- evidence/：完整原OOXML解析、HTML格、PDF及來源影像審閱。來源原檔仍在原取得包。
- figures/：3張全市圖、4張幹道圖與4張原Node候選圖；橘或藍線均不是監測路長。
- ATER2_Review.ipynb：保存結果審閱。重建只在獨立副本進行，不覆寫來源或已封存輸出。
- independent_verification.json、output_manifest.json：技術檢查與本包檔案索引，不替代人工研究接受。

CSV UTF-8 BOM；清單／字典欄為JSON。空白純量表示NA，不能補0。固定Pilot沒有證據與真實無交通量不同。原TV-P1 Yellow、TV-P1R B、正式87%、P21 STOP保持。完成後停止，等待學生人工審查。
