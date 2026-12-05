# 原相對路徑、精確副本與獨立重播

本封存的`code/`、CSV、Notebook及圖均未改研究bytes。原來源根為`econ-5166-student-kit/data/temp/arterial_traffic_exposure_3_1b/`，正式副本根為`finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1b/`。ARCHIVAL_SOURCE_MAP逐檔映射兩者與SHA；不要從stage位置直接跑code/common.py所使用的parents推導。

若需讀保存成果，可在本目錄開Notebook檢視原輸出（本輪未執行）。若另獲授權重建診斷，必須在獨立研究根恢復原`data/temp/arterial_traffic_exposure_3_1b/`層級及source_input_pins.json列出的33個來源檔，包括B1 pooled、B3、既有拓樸補充、ATER1/2/2B/2C/3.1、取得目錄與原456里界。各來源只恢復指定SHA，不能以近似檔替換；不需要取得任何新外部資料。這份Git子集未攜入全部原始依賴，不能保證單獨clone完整重播。

原完整seal、protection_baseline.json及evidence/draft_metadata/三草稿仍在受控來源目錄；其expected SHA與本輪來源manifest身分留存。它們不納入subset，不可用新seal假冒原full seal。歷史報告保留其當時狀態，本輪接受狀態由STUDENT_ACCEPTANCE_ATER_3_1B_A.json補充。

完整診斷程式含「首次封存／已有完成檔則拒絕」及固定歷史Git HEAD前檢。這些原樣保留；後續Commit會自然不同，不為使程式在新HEAD通過而改封存程式、原expected或Git歷史。須以獨立副本及適當歷史上下文做研究重播；這不授權AI建立／切分支或重跑研究。已保存CSV／Notebook及本輪subset verifier的讀回不依賴研究producer。

獨立驗證PASS僅是有限算術／來源保護核對，不保證座標真值、統計獨立或新道路資格。所有原NA、零值／重複分位切點、EI022與敦北澄清均保留。若需更正研究結果或處理新資料，須另行授權，不能覆寫本封存。
