# ATER-3.2：已接受的Outcome-aware整合快照

本目錄是ATER-3.2A選擇性本機封存副本，尚待學生驗收及手動Stage／Commit／Push。先讀[原研究報告](ATER_3_2_Completion_Report.md)、[新接受紀錄](STUDENT_ACCEPTANCE_ATER_3_2A.json)及[原Protocol](ATER_3_2_Integration_Protocol.json)。原報告、README及程式中的Pending／歷史HEAD是當時快照，本輪不回寫；目前接受狀態由本導覽及新接受紀錄補充。

固定456、原104、新增10、更新114及非候選342不變；114里Q1–Q7為114／82／114／112／111／11／32。整合建立宏觀研究與有限交通案例的資料基礎，不等於已完成交通活動與事故關聯分析、控制真實暴露或解釋模型殘差。殘差方向與絕對擬合落差須分開；不能說候選整體擬合較差。MAE／RMSE是樣本內描述，正殘差不是交通因果或超額風險；空間負擔不是交通暴露事故率。

主要輸入為[456里主表](village_master_456.csv)及各子群、[字典](integration_data_dictionary.csv)、[AM字典補充](integration_dictionary_exact_AM_addendum.csv)、[模型規格](model_specification_registry.csv)、[原四案例](original_case_reconciliation.csv)及[比較資格](traffic_accident_comparability_registry.csv)。保留原資料NA、分母與來源日期，不把重複背景列加總成新事故。114EI022 A及113EI064 D未解機車來源仍不能主張未調整原始計數；不建立單一里綜合交通量分數。

[全部Q6精確範圍](q6_scope_level_background_registry.csv)保留40列，池內36範圍／8里對及[88版本lineage](q6_existing_versioned_lineage.csv)均為共享來源表達，不是獨立事故觀測。[共享走廊公開投影](shared_corridor_background.public.csv)保留全部6,441個無序里對、原順序、全部雙方環境／事故／模型背景及共享類型，只省略shared_logical_pairs、shared_endpoint_approaches、shared_source_ids、shared_workbook_SHA四個較長陣列；道路家族、共用原邊數、Q6及非獨立旗標保留。完整原件留本機，原SHA、衍生SHA與欄位規則在來源映射及診斷衍生清冊；不重算、不刪列、不改資格。

原3.1有2,580個局部加權分層；3.1C未取得完整新版加權數值表，新增來源維持端點平均代理。後續3.3優先相同來源層級比較，不混用不相容的端點平均與里級局部加權值。本輪沒有補算權重或選案例。

[AM修訂證據](evidence/exact_AM_source_audit.json)及[補充pins](source_input_pins_exact_AM_addendum.json)保留07–09合6,608（2024為3,258、2025為3,350），T1仍06–09共7,406。[原AM缺失診斷](history/initial_AM/unresolved_issue_registry.csv)與[原相容性表](history/initial_AM/traffic_accident_comparability_registry.csv)是已被補充的歷史，不能作目前NA判定。其餘初版表完整留本機並由audit的SHA索引追溯。五項車種事故欄仍NA，不從事件重分類；同鐘點不等於同步或全年暴露相容。

13張最終圖及Review Notebook原bytes保留；8個已保存code cells／13張嵌入PNG只作靜態核對，本輪不執行。原初版圖／提案及完整來源證據留本機，最終修訂與失敗保留於processing_attempt_log及evidence。原提案checkpoint中的98檔是初版；publication_final_checkpoint是原106檔提案，本輪實際子集以新seal及白名單為準。

發布逐檔審查依現有研究規範及本輪明示授權，不能僅因里級彙整或私人Repository就當作可公開。事故來源為臺北市政府警察局交通大隊2024／2025既有研究資料，保存的unit17來源metadata記錄[政府資料開放授權第1版](https://data.gov.tw/license)及例外；本包只保存研究者里級彙整與模型輸出，不納事件、個人或精確事故點／時刻。這不認證原網頁、ZIP、照片或所有附件可再散布，也不新增整體軟體授權或官方背書。交通量、固定里界及OSM分開適用[既有來源宣告](../../LICENSE_AND_SOURCE_NOTICES.md)；OSM衍生資料欄保留©OpenStreetMap contributors、[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)，其他內容不因此一概改授權。

[來源映射](ARCHIVAL_SOURCE_MAP.csv)及[重現路徑](REPLAY_PATH_MAPPING.md)說明必要本機依賴。本子集不是完整資料備份，也不保證單獨clone可重播；原報告有連結指向HOLD原件，不改原文、不造替代。新[subset manifest](archive_subset_manifest.json)排除自身，不取代任何舊full seal。verify_archive_subset.py只核對本子集bytes，不讀原資料、Git或執行研究。

正式87%，P21 STOP；TV-P1 Yellow、TV-P1R B及空間／時間Orange保持。完成封存即停止，不執行ATER-3.3或ATER4。
