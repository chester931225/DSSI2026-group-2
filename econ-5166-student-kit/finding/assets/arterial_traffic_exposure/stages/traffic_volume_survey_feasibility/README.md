# 年度交通流量調查：獨立取得與可行性稽核

更新：2026-12-04T05:58:45.166673+08:00；狀態：下載嘗試完成，待人工研究審查。

[完整報告](Traffic_Volume_Survey_Acquisition_and_Feasibility_Report.md)說明來源、結果、限制、執行順序與停止點。

- `113/`、`114/`：依intersections／roundabouts／road_sections／pedestrians分類；catalogue保留原目錄，stations保留原XLSX／PDF／HTM及HTML附件。
- `source_registry.csv`：逐URL來源、發現依據、角色與權利證據。
- `download_manifest.csv`：下載成功／失敗、原檔名、網址、日期、HTTP、bytes與SHA256。
- `download_failures.csv`：最終失敗或未嘗試項目，勿當作不存在的調查。
- `survey_station_inventory.csv`：525個目錄分檔記錄的日期、時段、分類、品質與定位狀態。
- `coverage_quality_summary.csv`、`file_quality_inventory.csv`：八組彙整與逐主要檔檢查。
- `cross_year_station_matching.csv`：跨年站號／站名衝突；禁止只按站號連接。
- `excel_error_inventory.csv`、`date_weekday_conflicts.csv`、`research_time_bin_coverage.csv`：原Excel錯誤值、日期星期衝突與逐站五時段填值範圍。
- `supporting_resource_inventory.csv`：全部HTML附件SHA、格式／圖片尺寸與讀回結果。
- `osm_name_match_candidates.csv`、`case_village_coverage_audit.csv`：名稱候選，不是確認定位或真實覆蓋率。
- `analysis/`：逐檔OOXML／PDF結構、來源文字及審查證據；`sources/`：索引、政策、整包取得可行性證據。
- `request_journal.jsonl`、`html_request_journal*.jsonl`及各cache：斷點接續；不要手改SHA或將失敗改成功。
- `verify_audit.py`：最終獨立讀回；結果為independent_verification.json，暫存包逐檔索引為audit_output_manifest.json。兩者不代表正式研究驗收。

CSV為UTF-8 with BOM，清單／字典欄使用JSON字串；未知或未確認的純量留空。留空座標、行政區／里或覆蓋率均不可補0。日期為原資料標籤的解析結果，下載時間另用Asia/Taipei時區ISO格式記錄。

先讀報告及失敗／Excel錯誤值，再開原始XLSX／PDF對照。HTM相對附件與原目錄結構保留，但實際離線顯示仍受瀏覽器／舊Office框架支援影響。日期、數值填入及PCU可靠性尚未取得正式研究資格。

未定位站點不可填入推測座標；OSM幾何候選與同名道路VD不能當實際同址。沒有可靠調查路段幾何，監測路長、456里實際覆蓋率與VKT均不建立。

本次沒有付費、模型、正式Dataset B更新、Git寫入或研究進度更新；P21 STOP保持。等待人工研究審查。
