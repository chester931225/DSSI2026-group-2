# ATER已審基準資料索引

本目錄不再重複存放同一CSV。資料以七階段快照保存在 finding/assets，來源／衍生SHA與發布審查狀態見[封存索引](../../../finding/assets/arterial_traffic_exposure/README.md)。

- [456里累計資格](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_2c/cumulative_village_case_readiness.csv)
- [累計區段](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_2c/cumulative_arterial_segment_registry.csv)
- [方向及車種](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_2c/directional_vehicle_proxy_qualification.csv)
- [共享來源](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_2c/shared_corridor_dependency_registry.csv)

數值沿既有驗證成果：20幹道、99有向配對、104非微小幾何候選里。資料資格不是最終案例選擇；同路徑、車種、年份及時窗會共享來源。Base6/Expanded8/Urban版本分開，未知留NA，不轉0。
原研究Dataset A/B/C不變；事故Outcome未讀取。完整方向總量合格區段0，真實全路段交通量及全年暴露未知。本輪不執行ATER-3。正式87%，P21 STOP。


## ATER-3.4RA現行資格與封存

[四階段與接受七里導覽](../../../finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4r/CURRENT_ACCEPTED_RESEARCH_GUIDE.md)保留原3.3閘門、原3.4方案、修訂3.3R日期資格與3.4R各方案。上方20／99／104及Outcome未讀是舊基準階段快照；目前沿已固定114候選、22道路／104配對及原Q1–Q7，接受七里不等於重訂資格或新增交通資料。原宏觀與士林四里研究仍保持。

完整各候選／失敗表按原stage保存；必要public.csv只作具名欄位投影，全部列與NA不改，完整向量仍本機。原始來源、事故事件、照片、PBF／GIS／runtime不直接納Git。不同車種／窗／版本／背景重複列不當獨立觀測，端點平均不混原局部加權，不建單一里流量分數、全年暴露或事故率。正式87%，P21 STOP；下一階段尚未執行。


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
