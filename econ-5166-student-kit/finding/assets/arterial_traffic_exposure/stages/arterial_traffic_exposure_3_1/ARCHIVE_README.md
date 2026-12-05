# ATER-3.1已接受有限資料資格成果：增量封存子集

依ATER-3.1A明示研究決策接受原有限成果；本輪已建立本機選擇性副本，**尚未Stage、Commit或Push**。main／origin/main沿用，正式87%，P21STOP。歷史Completion Report內「待研究審查／未複製正式副本」是ATER-3.1當時快照，本輪接受及本機封存狀態另見STUDENT_ACCEPTANCE_ATER_3_1A.json，不回寫舊報告。

先讀[原Completion Report](ATER_3_1_Completion_Report.md)、[方法](traffic_activity_indicator_methodology.md)、[非整數來源](noninteger_native_source_review.csv)、[456里](village_traffic_eligibility_456.csv)、[原104里](village_traffic_eligibility_original_104.csv)及[獨立技術驗證](independent_verification.json)。原104身分、Q1–Q7與所有NA不改；Q5與Q6不表示統計獨立。未調整計數優先使用unadjusted_count_proxy，114EI022A兩個機車來源仍未解，相關8個分層此欄為NA；原生保存值不是一律未調整整數車流。

## 精簡依賴表

[village_pair_source_dependency.public.csv](village_pair_source_dependency.public.csv)保留全部103740配對及7個原有欄，沒有新增分析或改判定。分類是全版本／年／車種／窗的OVERALL來源關係：D任一里缺具名合格來源；C共用邏輯有向配對、原有向邊、站點＋方向或原生ID；B僅共同道路家族；A未見上述共享。A不是可比或統計獨立；Q6另要求同版本／年度／車種／窗／路名／方向及完全相同的有序端點日期範圍。原完整ID、日期、工作簿與道路清單仍在本機完整原表。精簡表的SHA與原件不同，見ARCHIVAL_SOURCE_MAP.csv；不能以精簡版冒充完整原件。

## 子集與重播

archive_subset_manifest.json是本輪新subset seal，排除自身，不替換ATER-2D.2基準seal或原ATER-3.1完整seal。研究程式是原bytes封存，沒有執行。還原請在獨立研究根目錄恢復原data/temp/arterial_traffic_exposure_3_1/及source_input_pins.json指定的兄弟來源；不在本stages位置直接執行producer或為Git改寫程式。詳細見REPLAY_PATH_MAPPING.md。

原始XLSX/PDF/HTM、照片、完整來源格、GIS、PBF、Way/Node大證據、runtime及HOLD均未納入。本子集不足以重播完整研究或取代獨立備份。原報告中的部分相對連結會指向省略的本機檔，屬保留的歷史脈絡；缺少時不得以近似檔替換。原完整source dependency連結請對照本精簡版，其他缺檔按source pins從受控本機備份恢復。

Notebook只複製保存輸出，7張嵌入圖均與有署名PNG相同；本輪不啟動kernel。原圖已標明交工處與©OpenStreetMap contributors／ODbL。來源、照片／第三方例外與ODbL義務見LICENSE_AND_SOURCE_NOTICES.md；未宣稱取得新的全面再散布許可。

以本輪verify_archive_subset.py僅檢查本子集本機bytes；Git預期blob見manifest，不等於實際Stage／Commit結果。學生之後另核對Git內容與遠端發布，不得修改原expected SHA來掩蓋換行差異。等待學生驗收與手動Git操作，不進入ATER-3.2。
