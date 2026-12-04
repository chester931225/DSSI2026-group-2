# 原始相對路徑與重現限制

封存快照放在 finding/assets，原程式往往以 OUT=檔案父目錄、ROOT=OUT.parents[2]及兄弟stage資料夾找輸入。因此不要在封存位置直接執行；不為遷就Git改寫原封存程式。

若未來獲准重現，先在另一個scratch根目錄還原：

```text
econ-5166-student-kit/
  data/temp/<原七階段資料夾>/...         # 依original_to_archive_mapping還原；非完整資料包
  data/raw/G97_A_CAVLGE_P.{shp,shx,dbf,prj,cpg}
  data/raw/osm/2025-01-01/taiwan-250101.osm.pbf
  data/raw/taiwan-250101-free.shp.zip
  data/temp/unit62a|unit62b/...           # 原區域道路／Node–Way快取
  data/processed/...                    # B3、village base、VD、拓樸候選及schema
  data/raw/...                          # 原號誌資料等
  data/code/...                         # requirements、原環境記錄、必要helpers
  finding/assets/...                    # 原protection-only seal／checkpoint參照
```

來源SHA見原各stage manifest及external_dependency_index。外部expected沿用先前pins，本輪沒有重新雜湊完整PBF/GIS或讀事故Outcome。schema-only及保護控制檔不是事故資料使用授權；不要複製整批事故／模型結果來填補依賴。

精確副本可按mapping還原原路徑並核對原SHA。衍生副本只能核對衍生SHA，不能替代原預期bytes：ater2c_control.public.py遮蔽本機授權附件位置，需要原精確檔或另行授權的輸入綁定；`.attributed.svg`不冒充原`.png`；Notebook衍生版為另行標記的保存結果展示，非新執行。

原producer可能拒絕覆寫完成檔，原verifier可能寫回驗證與manifest；僅在獲准的獨立重建副本中使用，不對本機原交付或Git歷史快照執行。取得程式有網路功能，不得把它當本輪或離線重播入口。venv/runtime不在封存，需按原requirements及隔離osmium／Windows字型環境重建。

本輪只可使用新 `data/code/arterial_traffic_exposure/verify_archive_subset.py --repo-root <repository>`核對已複製子集；它不執行研究程式，不驗證完整來源可重建性，也不核准授權／遠端發布。

原完整manifest與本Git子集manifest分開。原資料仍依賴本機且未另建獨立完整備份；clone不是完整研究備份。原始來源遺失可能不可復原。
