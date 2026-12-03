# Chapter 6 Batch Execution — 中途狀態與預算確認

2026-12-03；繁體中文；Mode A。**尚未完成 Unit6.3–6.5，不是最終完成報告。**

本次附件已明示接受前序及Unit6.2B全市成果、正式採用獨立道路拓樸補充層，並授權連續執行6.3–6.5。新模型結果尚未產生，未自行登錄學生或教授／全組驗收。

## 已保存的成果

- 本輪起點保護2,546個前序檔、原PROJECT bytes及原Git狀態；原核准Protocol與既有Helper SHA已核對。
- 獨立Dataset B拓樸補充表456里，保留J、J/A、J/L及JU/L敏感度。原候選與Association Pooled／Annual兩份829欄檔未改寫。
- 171個原核准模型加3個拓樸補充模型共174項，已完成不擬合的樣本／設計資格檢查，全數滿秩。此結果不能保證非線性估計存在或收斂。
- 18個原替代空間模型逐項核對相同固定面積、環境欄位與原替代分子分母；不重跑GIS。
- 補充層處理及資料文件兩份Notebook均以既有DSSI kernel乾淨執行，0error、研究fit0。

## 實際中斷原因

新增的人工驗證呼叫端把既有`sandwich()`回傳字典誤當成兩值結果，在每次擬合後發生`ValueError: too many values to unpack`。錯誤在本輪新增程式，原Helper沒有錯誤或修改。

8次人工擬合嘗試均已發生且計費；後續驗證與完整估計狀態未成功封存，不能宣稱通過高維方法驗證。已保留全部8次原始錯誤及嘗試紀錄，不把後處理錯誤視為免費重跑。真實事故Outcome擬合仍為0。

呼叫端已改為以`result['covariance']`讀取，並改成在任何後續驗證前先封存擬合狀態；另以**不擬合**的有限矩陣／序列化fixture核對。未改原數值容許值、演算法、正則化、類別或原Helper。

本次附件明訂「本次新增高維人工測試上限為8次模型估計嘗試」。因此若要重新執行完整人工測試，須明示增加最多8次人工擬合預算；不能擅自把上限改成16。確認問題已提出，回覆前不執行新增擬合或依賴其閘門的真實模型。

| 項目 | 實際狀態 |
| --- | --- |
| 原8次人工擬合 | 已耗用8；封存／驗證失敗；歷史不重設 |
| 額外人工預算 | 尚未授權 |
| 核心真實模型 | 0 / 171 |
| 拓樸真實補充模型 | 0 / 最多4；原規劃重用baseline後需3次 |
| 共變異數操作／Moran／Wald／Holm | 尚未執行 |
| Unit6.3–6.5 | 待方法閘門；未完成 |
| 正式已驗收研究進度 | 保持74% |
| Git寫入／套件／環境／ACL／安全變更 | 0 |

## 可恢復位置

[Checkpoint](../finding/assets/taipei_chapter6_association_execution/chapter6_batch_checkpoint.json)；[擬合Ledger](../finding/assets/taipei_chapter6_association_execution/fit_attempt_ledger.json)；[錯誤稽核](../finding/assets/taipei_chapter6_association_execution/synthetic_reporting_error_audit.json)；[獨立補充層文件](../data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb)。

最新狀態為`B05_PAUSED`。若收到額外人工預算核准，保留原8次計費與錯誤，以另立attempt IDs記錄新增嘗試；先完成高維驗證，再依原技術閘門續行。未收到核准前保持停止擬合，不擅自擴張175次真實模型上限。

三共同作者及原DA／DE／PM預定職責保持；Codex協助本輪程式與檢查，個別人工工作未代認定。成果待學生於VS Code檢閱、stage、commit、push，Codex未執行Git寫入。
