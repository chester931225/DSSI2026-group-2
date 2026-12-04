# ATER-2C 獨立交付包

先讀[完成報告](ATER_2C_Completion_Report.md)、[12道路結果](twelve_corridor_results.csv)、[問題清冊](unresolved_issue_registry.csv)及[independent verification](independent_verification.json)。技術完成，待學生人工研究審查；正式87%，P21 STOP保持。

CSV為UTF-8 BOM，清單／字典欄為JSON。空白純量為NA，不可補0。ANY_NATIVE只指幾何／資格聯集，兩車種原數不相加；原ATER-2機車未審保留NA。實際監測長、完整流量與全年暴露沒有取得資格。

本包選樣100站年／100工作簿，12項道路全部評估，預算120。控制檔及來源SHA不可手改。evidence保留來源、圖像、原始拓樸、失敗及工程修訂；figures為離線資料圖，非官方調查點或全市實測流量。

既有成果不覆寫。重現須在獨立副本、相同相對來源結構中依報告順序執行；已完成階段拒絕覆寫。[ATER2C_Review.ipynb](ATER2C_Review.ipynb)僅讀保存輸出。主驗證ater2c_verify.py後，執行[原始日期與時格補核](ater2c_time_date_verify.py)，最後用[新包封存](ater2c_seal.py)檢查交付檔／連結／語法並更新本包Manifest；不重跑來源處理、GIS或模型。停止，等待人工決策。
