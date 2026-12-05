# ATER-3.1B：已接受的候選涵蓋缺口診斷子集

依使用者ATER-3.1B-A接受決策建立本機增量副本；**尚未Stage、Commit或Push**。歷史[原報告](ATER_3_1B_Candidate_Coverage_Assessment.md)內「待學生決定／審查」是當時快照，本輪接受見[學生接受紀錄](STUDENT_ACCEPTANCE_ATER_3_1B_A.json)，不回寫舊報告。正式87%，P21 STOP；不執行補強或ATER-3.2。

原104身份不變。64／104在大安、中山、大同；低RD及大面積尾端缺口與非空五分位不均保留。Q6全市12里、9去重里對，其中11里、8里對位於原104；40範圍及88版本lineage不能當獨立樣本。排除EI022未解機車來源後範圍不變，不能因此解除其原語意限制。道路／站年均僅metadata候選。B1＋B2的6站年是供人工選擇的示例成本，沒有執行或新增資格。

先讀[Protocol](assessment_protocol.json)、[分布表](village_environment_distribution_comparison.csv)、[SMD](village_environment_SMD.csv)、[分位](village_environment_quantile_coverage.csv)、[Q6核對](q6_comparable_peer_audit.csv)、[決策矩陣](reinforcement_decision_matrix.csv)、[原技術驗證](independent_verification.json)與[處理紀錄](processing_attempt_log.json)。敦化北小型車128個保存mode列未標禁行／未解，原失敗另含口徑及平行路徑；澄清見[evidence/metadata_clarification.json](evidence/metadata_clarification.json)。不能把舊敘述或metadata可達當修復成功。

60份研究檔皆為原bytes精確副本，無刪列、改值、改圖、重執行Notebook或producer。Notebook保留6個已執行cell、4張嵌入圖；7張PNG具交工處／©OpenStreetMap contributors／ODbL署名。只有公開行政里層環境、既有交通來源metadata及診斷，沒有原照片、XLSX、事故個體、完整原生格、GIS或PBF。

原完整output_manifest與保護快照、三份已更正草稿留本機；失敗／澄清歷史由原報告、processing log及最終metadata證據保存。HOLD不代表可刪除。新archive_subset_manifest只封存本子集，排除自身；來源／副本SHA分列於[ARCHIVAL_SOURCE_MAP.csv](ARCHIVAL_SOURCE_MAP.csv)，不可替換原full seal或先前subset。Git blob身分按既有規則預估，未寫Git物件，也不是已提交證據。

詳[路徑及重播說明](REPLAY_PATH_MAPPING.md)。本子集不是完整來源備份；程式原相對目錄／固定歷史HEAD保留，不在正式stage目錄直接執行。部分歷史連結指向HOLD原檔，按來源位置恢復，不造替代證據。此包只可用verify_archive_subset.py核對自身bytes，不執行研究。

來源權利沿用[既有來源及授權說明](../../LICENSE_AND_SOURCE_NOTICES.md)，官方開放宣告的照片／第三方例外及OSM ODbL義務仍適用；沒有新增無條件再散布認證。學生發布前另核對Repository可見性與組內規範。等待學生驗收及手動Git操作。
