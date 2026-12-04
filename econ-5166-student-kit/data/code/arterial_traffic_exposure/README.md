# ATER基準程式與保存身分

80份原研究Python來源按七階段保存在[封存stages](../../../finding/assets/arterial_traffic_exposure/stages/)，不是另一套重新改寫的處理程式。79精確副本，ater2c_control.public.py為本機授權附件路徑遮蔽版；原檔及原SHA仍留本機。

可直接執行此目錄的新子集核對器（從Repository根）：

```text
python -B econ-5166-student-kit/data/code/arterial_traffic_exposure/verify_archive_subset.py --repo-root .
```

核對器僅驗證subset manifest中已發布副本的大小與SHA，不讀原始研究資料、不作GIS／交通量處理、不執行Notebook、不使用網路或Git寫入。通過不表示完整重現、法律審查、學生驗收或push。

原研究程式不能在新archive位置直接執行；相對路徑、原始流量/GIS、OSM及環境依賴見[REPLAY_AND_LIMITATIONS](../../../finding/assets/arterial_traffic_exposure/REPLAY_AND_LIMITATIONS.md)。單獨clone不保證重現；未另建完整備份。
