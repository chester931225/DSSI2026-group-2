# ATER基準程式與保存身分

80份原研究Python來源按七階段保存在[封存stages](../../../finding/assets/arterial_traffic_exposure/stages/)，不是另一套重新改寫的處理程式。79精確副本，ater2c_control.public.py為本機授權附件路徑遮蔽版；原檔及原SHA仍留本機。

可直接執行此目錄的新子集核對器（從Repository根）：

```text
python -B econ-5166-student-kit/data/code/arterial_traffic_exposure/verify_archive_subset.py --repo-root .
```

核對器僅驗證subset manifest中已發布副本的大小與SHA，不讀原始研究資料、不作GIS／交通量處理、不執行Notebook、不使用網路或Git寫入。通過不表示完整重現、法律審查、學生驗收或push。

原研究程式不能在新archive位置直接執行；相對路徑、原始流量/GIS、OSM及環境依賴見[REPLAY_AND_LIMITATIONS](../../../finding/assets/arterial_traffic_exposure/REPLAY_AND_LIMITATIONS.md)。單獨clone不保證重現；未另建完整備份。


## ATER-3.4RA新增程式索引

原3.3／3.4及修訂3.3R／3.4R的程式隨各自[stage快照](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/CURRENT_ACCEPTED_RESEARCH_GUIDE.md)保存；原控制程式兩個本機授權附件字串另有control.public.py遮蔽版，原code/control.py與原SHA留本機，不將public版冒充精確原程式或直接執行它。

各stage新verify_archive_subset.py僅核對選定bytes，不呼叫producer／Notebook／GIS／模型／Git；新joint verifier另核對四階段及獲准導航。原基準verifier仍對舊導航SHA，現在三份導覽追加差異由navigation_history保留，不修改舊verifier或seal。

需要完整本機原相對目錄、兄弟來源、固定SHA及原環境才能重播；不能單獨clone就完全重現，不為封存改原producer。原研究、歷史閘門與PROPOSED狀態均保留，現行七里另存接受紀錄；正式87%，P21 STOP，未執行ATER4/5/6。


## ATER-6RA 最終研究接受與共同封存（2026-12-06追加）

[現行接受研究指南](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6ra/CURRENT_ACCEPTED_FINAL_RESEARCH_GUIDE.md)。研究EMPIRICAL_RESEARCH_ACCEPTED_AND_CLOSED；現行Finding由6RA補充與逐項限制矩陣確定，F06為MIXED_EVIDENCE，原版本保留歷史。宏觀456里為核心，士林四里與交通七里分屬不同設計；A/B核心、C1補充、D參考。SCI非風險／暴露事故率，定位／方向／可靠道路歸屬與來源依賴等限制不提高資格。

- [arterial_traffic_exposure_4](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_4/ARCHIVE_README.md)
- [arterial_traffic_exposure_5](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_5/ARCHIVE_README.md)
- [arterial_traffic_exposure_6](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6/ARCHIVE_README.md)
- [arterial_traffic_exposure_4r](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_4r/ARCHIVE_README.md)
- [arterial_traffic_exposure_5r](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_5r/ARCHIVE_README.md)
- [arterial_traffic_exposure_6r](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6r/ARCHIVE_README.md)
- [arterial_traffic_exposure_6ra](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6ra/ARCHIVE_README.md)

來源HOLD及重現依賴見各stage導覽。Git副本不是完整原資料備份，clone不保證全重播；原full/core seal及expected不變。三導航追加前bytes在6RA navigation_history，新joint verifier核舊1084身分與現行導航；舊root／joint verifier可能對三導航報已知追加差異，不能以新actual覆寫舊expected。

封存以6RA最後獨立驗證、共同seal及診斷Completion為準，Git待學生依data/temp/arterial_traffic_exposure_6ra/final_git_archive_allowlist.csv及git_manual_execution_guide.md手動Stage／Commit／Push。無已提交／Push主張；正式87%、P21 STOP、原Yellow/B/Orange保持，正式報告／簡報另待學生啟動。
