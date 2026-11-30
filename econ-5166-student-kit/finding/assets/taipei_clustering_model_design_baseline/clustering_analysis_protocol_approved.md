# Chapter 4 已核准分析計畫附錄

2026-11-30｜學生核准 Protocol 1.0 及三項方法補強，執行授權限 Unit 4.1。

原始 [Protocol 1.0](../taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.json) SHA-256 `87be1d5f0205a21d722a9dd39ea44ee00998f3c621736fc4959830ac504abd6b`。 [核准紀錄](chapter4_student_approval.json) · [附錄 JSON](clustering_analysis_protocol_approved.json)

## 核准補強

- 初始化穩定性分開評估 `n_init=1` 與 `n_init=50` 的重複擬合，安排在後續 Unit 4.3。
- 小群報規模、占比、低分母占比與子樣本穩定性。保留小群，子樣本檢查安排在後續 Unit 4.3。
- 允許結果支持連續異質性、描述性分類，或缺少穩定且具研究解釋性的離散群組。

## Unit 4.1 執行範圍

S0／T0／A1。Route A 合併期、Route B 僅 2024，分開用 M01–M04 的固定矩陣。K=1 採 NumPy 數學基準，正式 K-means 僅 K=2。k-means++，n_init=50，max_iter=300，tol=1e−4，lloyd，copy_x=True，里等權；種子 A 37401、B 37402。tol、演算法實作及 copy_x 是本單元可重現預設。

Unit 4.2–4.7 執行、完整 K 搜尋、正式起點／子樣本穩定性、Ward、2025 指派及外部比較皆在本單元授權之外。原始計畫與 Finding Notebook 保留固定版本。
