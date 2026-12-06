# 交通量研究基準封存導覽：取得階段至ATER-2C

本機精簡封存已建立，狀態為**待提交**，等候ChatGPT審查及學生驗收；尚無本輪commit／push證據。

入口：[七階段報告與核心清冊](../finding/assets/arterial_traffic_exposure/README.md)、[發布審查](../finding/assets/arterial_traffic_exposure/publication_review_registry.csv)、[省略項](../finding/assets/arterial_traffic_exposure/omitted_artifact_registry.csv)、[子集manifest](../finding/assets/arterial_traffic_exposure/archive_subset_manifest.json)、[署名地圖](../finding/assets/arterial_traffic_exposure/FIGURE_GALLERY.md)。

學生接受ATER-2C與2D.1B有限交付，決定本機main及origin/main逐研究單元管理。本輪僅選擇性複製、必要遮蔽／署名及技術檢查，不重跑研究。TV-P1 Yellow、TV-P1R B及全部歷史失敗保留；累計20幹道、99有向來源配對、56.949km原生代理、104非微小幾何候選里／10區。完整方向總流量0合格；全年暴露、實測全路段量及事故率未建立。

原資料保留data/temp與原GIS位置，未建立獨立完整備份。GitHub不是完整研究備份，單獨clone不保證重現，來源遺失可能不可還原。各stage原manifest與新subset seal不同，不修改原expected。詳細[重現限制](../finding/assets/arterial_traffic_exposure/REPLAY_AND_LIMITATIONS.md)及[來源權利](../finding/assets/arterial_traffic_exposure/LICENSE_AND_SOURCE_NOTICES.md)。

學生在VS Code按本輪白名單檢視、stage及commit；確認發布資格／分支保護／遠端狀態後由學生push。Codex不執行Git寫入，不更改AGENTS、PROJECT、.gitignore或正式進度。只有cached origin/main不代表即時遠端已核對。後續僅檢查新增成果，不要求重新全面盤點。

ATER-3及最終案例選里另行授權；本輪正式87%，P21 STOP。


## ATER-3.4RA — 四階段共同增量封存與現行接受決策

上方是原基準封存的歷史敘述，不代表目前所有階段都尚未接受或未讀Outcome。本輪已核對原3.2A的11767c6實際提交；四個新stage目前僅本機副本、待學生Stage／Commit／Push，未宣稱本輪Push。

- [arterial_traffic_exposure_3_3](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_3/ARCHIVE_README.md)
- [arterial_traffic_exposure_3_4](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4/ARCHIVE_README.md)
- [arterial_traffic_exposure_3_3r](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_3r/ARCHIVE_README.md)
- [arterial_traffic_exposure_3_4r](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/ARCHIVE_README.md)

[學生已接受七里](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/accepted_case_selection.md)、[現行研究導覽](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/CURRENT_ACCEPTED_RESEARCH_GUIDE.md)、[原士林四里與七里銜接](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/macro_micro_research_continuity.md)、[完整重現依賴](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/reproduction_dependency_registry.csv)。

固定456宏觀、原Unit7.6士林四里、後半部接受七里分層保留；11個不重複個案不是11里交通樣本。新日期修訂與C2另列，原閘門、Q及所有失敗／替代保留。原PROPOSED狀態不回改，學生接受不代表教授／全組最終驗收；W14不代表同步／相同需求或統計獨立，未完成ATER4/5/6。

這三份導覽本來也是舊seal成員；本次獲准追加，舊SHA／前版bytes另存navigation_history及historical_navigation_seal_transition，舊seal未改。舊基準驗證器對現在三份導覽會有已知差異，須用新joint驗證及前版快照區分，不能說原研究遭改。Git不等於完整備份，HOLD／原事件／工作簿／PBF／GIS仍受控本機。正式87%，P21 STOP；不自動進下一階段。


## ATER-6RA 最終研究接受與共同封存（2026-12-06追加）

[現行接受研究指南](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6ra/CURRENT_ACCEPTED_FINAL_RESEARCH_GUIDE.md)。研究EMPIRICAL_RESEARCH_ACCEPTED_AND_CLOSED；現行Finding由6RA補充與逐項限制矩陣確定，F06為MIXED_EVIDENCE，原版本保留歷史。宏觀456里為核心，士林四里與交通七里分屬不同設計；A/B核心、C1補充、D參考。SCI非風險／暴露事故率，定位／方向／可靠道路歸屬與來源依賴等限制不提高資格。

- [arterial_traffic_exposure_4](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_4/ARCHIVE_README.md)
- [arterial_traffic_exposure_5](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_5/ARCHIVE_README.md)
- [arterial_traffic_exposure_6](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6/ARCHIVE_README.md)
- [arterial_traffic_exposure_4r](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_4r/ARCHIVE_README.md)
- [arterial_traffic_exposure_5r](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_5r/ARCHIVE_README.md)
- [arterial_traffic_exposure_6r](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6r/ARCHIVE_README.md)
- [arterial_traffic_exposure_6ra](../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6ra/ARCHIVE_README.md)

來源HOLD及重現依賴見各stage導覽。Git副本不是完整原資料備份，clone不保證全重播；原full/core seal及expected不變。三導航追加前bytes在6RA navigation_history，新joint verifier核舊1084身分與現行導航；舊root／joint verifier可能對三導航報已知追加差異，不能以新actual覆寫舊expected。

封存以6RA最後獨立驗證、共同seal及診斷Completion為準，Git待學生依data/temp/arterial_traffic_exposure_6ra/final_git_archive_allowlist.csv及git_manual_execution_guide.md手動Stage／Commit／Push。無已提交／Push主張；正式87%、P21 STOP、原Yellow/B/Orange保持，正式報告／簡報另待學生啟動。
