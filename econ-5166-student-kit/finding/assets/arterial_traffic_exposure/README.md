# 交通量研究基準封存：取得階段至 ATER-2C

**待提交：本機封存副本已建立，仍待學生驗收、手動Stage／Commit／Push。READY_FOR_STUDENT_APPROVAL不代表已核准遠端發布。** 本輪沿用main及本機cached origin/main，不建立feature branch、不代執行Git寫入。

累計基準為20條幹道、99組有向來源配對、56.949km原生代理線聯集、108里正有效／104里非微小幾何候選、10區、65組同車種雙年度配對、小型車95／機車83配對。**完整方向總交通量合格區段仍0，真實全路段流量、已監測路長及全年覆蓋為NA。** 原TV-P1 Yellow、TV-P1R B、正式87%及P21 STOP保持；沒有執行ATER-3或選最終案例里。

七階段精簡子集：261個來源檔（250精確副本、11個必要衍生副本），階段檔案合計57.94MiB；另有本輪導覽／清冊及subset seal。包含80份Python來源（79精確、1本機授權路徑遮蔽版）。沒有把574個候選全部匯入。逐檔身分見[原檔對照](original_to_archive_mapping.csv)、[發布審查](publication_review_registry.csv)及[新子集manifest](archive_subset_manifest.json)。

## 七階段歷史

- **ACQUISITION**：[原Completion Report](stages/traffic_volume_survey_feasibility/Traffic_Volume_Survey_Acquisition_and_Feasibility_Report.md)；取得身分、品質／日期錯誤與失敗清冊；原數／照片不散布。
- **TV_P1**：[原Completion Report](stages/traffic_volume_pilot_1/Traffic_Volume_Pilot_1_Completion_Report.md)；12組／24站年及Yellow；完整路口互斥總量未通過。
- **TV_P1R**：[原Completion Report](stages/traffic_volume_pilot_1_semantics_review/TV_P1R_Semantics_Review_Report.md)；B型語意結果；表與表(慢)重疊、二段式及PCU限制。
- **ATER1**：[原Completion Report](stages/ater1_major_road_survey_coverage/ATER1_Major_Road_Survey_Coverage_Report.md)；Base6／Expanded8名稱與幾何候選；非監測覆蓋。
- **ATER2**：[原Completion Report](stages/arterial_traffic_exposure_2/ATER_2_Completion_Report.md)；原3條有限幹道、17候選里；羅斯福方向／分檔缺口。
- **ATER2B**：[原Completion Report](stages/arterial_traffic_exposure_2b/ATER_2B_Completion_Report.md)；擴展與替代羅斯福、禁轉證據、路段晚峰缺格／展示差異。
- **ATER2C**：[原Completion Report](stages/arterial_traffic_exposure_2c/ATER_2C_Completion_Report.md)；20幹道／99配對／104非微小里；仁愛失敗、敦化車種限制、共享及異日觀測。

原Completion Report、Protocol與完整原manifest保留原bytes；它們可能仍指向本子集省略的本機資料或原PNG。這些連結未因精簡封存而回寫；請配合[圖像導覽](FIGURE_GALLERY.md)、[省略清單](omitted_artifact_registry.csv)與[還原說明](REPLAY_AND_LIMITATIONS.md)。每份原full seal涵蓋Git之外的檔案，**不能把新subset seal當成原研究full seal**。

## 核心資料與限制

- [累計456里資料資格](stages/arterial_traffic_exposure_2c/cumulative_village_case_readiness.csv)：104是非微小幾何候選，不是已核准案例或獨立樣本。
- [累計區段](stages/arterial_traffic_exposure_2c/cumulative_arterial_segment_registry.csv)、[逐路徑疊里](stages/arterial_traffic_exposure_2c/cumulative_segment_village_lengths.csv)、[方向／車種資格](stages/arterial_traffic_exposure_2c/directional_vehicle_proxy_qualification.csv)。
- [失敗清冊](stages/arterial_traffic_exposure_2c/central_corridor_failure_registry.csv)、[未解問題](stages/arterial_traffic_exposure_2c/unresolved_issue_registry.csv)、[共享來源](stages/arterial_traffic_exposure_2c/shared_corridor_dependency_registry.csv)。
- [含署名的保存結果Notebook衍生副本](stages/arterial_traffic_exposure_2c/ATER2C_Review.public.ipynb)：不曾在本輪重跑，表格沿用原保存輸出；圖片亦可看獨立SVG。Notebook及獨立圖中重用原圖只為保存審查脈絡，不能當作新增獨立證據。

Base6仍為motorway、motorway_link、trunk、trunk_link、primary、primary_link；Expanded8只加secondary／secondary_link；Urban_surface_candidate為已審primary／secondary平面核心，trunk及links未自動採用。固定同一路網供兩年度，不能假稱兩套年度道路。原MR及218里旗標不改。

## Git子集不是完整備份

原始交通量、照片、固定里界／原GIS、歷史OSM、Node–Way及大型中間資料仍在原本機位置，未搬移、刪除或另建完整獨立備份。學生明示暫緩獨立完整備份，知悉其風險。GitHub只保存已審子集；單獨clone不保證重現全部ATER研究，原始資料遺失時可能無法由GitHub完整還原。本輪不宣稱跨機器重現或OneDrive備份完成。

請先讀[來源與授權](LICENSE_AND_SOURCE_NOTICES.md)、[增量工作流程](INCREMENTAL_WORKFLOW.md)及[重播依賴](external_dependency_index.csv)。後續僅審當次新成果，不把全面歷史盤點當必要程序。學生驗收本基準並Commit／Push後，仍須另行授權ATER-3.1。
