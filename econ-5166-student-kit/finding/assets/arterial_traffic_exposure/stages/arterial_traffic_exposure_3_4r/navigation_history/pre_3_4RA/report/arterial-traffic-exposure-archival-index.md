# 交通量研究基準封存導覽：取得階段至ATER-2C

本機精簡封存已建立，狀態為**待提交**，等候ChatGPT審查及學生驗收；尚無本輪commit／push證據。

入口：[七階段報告與核心清冊](../finding/assets/arterial_traffic_exposure/README.md)、[發布審查](../finding/assets/arterial_traffic_exposure/publication_review_registry.csv)、[省略項](../finding/assets/arterial_traffic_exposure/omitted_artifact_registry.csv)、[子集manifest](../finding/assets/arterial_traffic_exposure/archive_subset_manifest.json)、[署名地圖](../finding/assets/arterial_traffic_exposure/FIGURE_GALLERY.md)。

學生接受ATER-2C與2D.1B有限交付，決定本機main及origin/main逐研究單元管理。本輪僅選擇性複製、必要遮蔽／署名及技術檢查，不重跑研究。TV-P1 Yellow、TV-P1R B及全部歷史失敗保留；累計20幹道、99有向來源配對、56.949km原生代理、104非微小幾何候選里／10區。完整方向總流量0合格；全年暴露、實測全路段量及事故率未建立。

原資料保留data/temp與原GIS位置，未建立獨立完整備份。GitHub不是完整研究備份，單獨clone不保證重現，來源遺失可能不可還原。各stage原manifest與新subset seal不同，不修改原expected。詳細[重現限制](../finding/assets/arterial_traffic_exposure/REPLAY_AND_LIMITATIONS.md)及[來源權利](../finding/assets/arterial_traffic_exposure/LICENSE_AND_SOURCE_NOTICES.md)。

學生在VS Code按本輪白名單檢視、stage及commit；確認發布資格／分支保護／遠端狀態後由學生push。Codex不執行Git寫入，不更改AGENTS、PROJECT、.gitignore或正式進度。只有cached origin/main不代表即時遠端已核對。後續僅檢查新增成果，不要求重新全面盤點。

ATER-3及最終案例選里另行授權；本輪正式87%，P21 STOP。
