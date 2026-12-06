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
