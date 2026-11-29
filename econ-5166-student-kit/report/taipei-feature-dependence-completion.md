# Unit 3.3 — Feature Dependence & Correlation Completion Report

2026-11-30｜Mode A｜本地技術完成，等待學生審查。

[正式 Notebook](../finding/taipei_feature_dependence_analysis.ipynb) · [完整矩陣與統計表](../finding/assets/taipei_feature_dependence_analysis/dependence_tables.json) · [專案紀錄](../PROJECT.md)

## A. Execution Context

### 1. 執行摘要

完成描述性 Pearson、Spearman、共變異數、VIF、低分母／極端值、期間及配對規格、候選區塊、解析距離與有限外部依賴診斷。研究維持 D 原版，方法表供後續審查。

### 2. 教師規範及 skills

依 AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md、stat-analysis 和 maintain-project-context。沿用 template-stat-analysis 的 Background、套件、版本與資料前十列、變數摘要及分析結構。使用既有 DSSI Urban Crash 核心及中文字型，交付保存實際輸出的 Notebook。

### 3. 預定團隊分工與實際貢獻

詹明翰（DA）主責統計及冗餘，謝子詮（DE）協作核對資料契約，曾翊涵（PM）審查範圍、規範及交付。三人維持共同作者。Codex 協助編寫、執行及驗證。學生確認前兩單元已審查報告，個別人工驗收另待確認。

### 4. Git 起始狀態

工作區與 staged 均空。main 與快取 origin/main 為 `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`。該本機提交包含 Unit 3.1、3.2，Chapter 2 基準 931377e 仍在歷史。Chapter 0–2 已 Push 為學生回報。Unit 3.1、3.2 即時遠端仍待核對。

### 5. Chapter 2 與 Unit 3.1、3.2 固定版本

既有 Analysis-ready validator 通過。正式資料依 schema 及 Registry 解析 nullable 字串、整數、浮點及布林，缺失依 __MISSING__。六個交接檔案以既有 SHA 核對。

| 檔案 | SHA-256 |
| --- | --- |
| data/processed/taipei_final_analytical_annual.csv | b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6 |
| data/processed/taipei_final_analytical_pooled.csv | ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2 |
| data/processed/taipei_final_analytical_annual_schema.json | 06c3979a676d6124a4fa2db8d7e0cea8129ccec1211947d15750408ee952d8ca |
| data/processed/taipei_final_analytical_pooled_schema.json | 471c04ca171adc5d49e2a2647460b9d3e896acb1a5088ccccb86bfe5ea95227e |
| data/processed/taipei_feature_registry.json | 57c36e5572be721de86dabe992be2a0e0828893bab493c6ae104884cd062309c |
| finding/taipei_analytical_dataset_audit.ipynb | 0ae8afb2a3dc248d0b5eeea4fb417cce9033a4a99b5069e40a942ae07993aaad |
| finding/taipei_analytical_dataset_audit_support.py | bf44251d292b54dcbcf462c481b556a9b9eb7741fdf0b1e294a80eaac215a1d9 |
| finding/assets/taipei_analytical_dataset_audit/audit_tables.json | 14a5e2a99e1a6c436665c00c1095cd098da1aa98573fee6e3ff2bc74044eaedb |
| finding/taipei_univariate_distribution_analysis.ipynb | a30117809094b2e03209fe834a08b21f30d5c60edf0ddf7be9969162a635ff22 |
| finding/taipei_univariate_distribution_support.py | b4b3dfd0d8407427183f88b8d0008d02c28d60169c87c1d626138bde5f627f71 |
| finding/assets/taipei_univariate_distribution_analysis/distribution_tables.json | c31f8dd0cd57362032ca1ca0663bdcfb697dc58152339d43c8453c91a592f225 |

## B. Feature Dependence

### 6. 樣本與研究路線

每規格／期間候選 456 里，依規格與期間個別計算。Route A 以 S0 Pooled 為主，S1 為必要敏感度，S2、S3 為補充。Route B 的方法證據只使用 S0 2024。2025 僅描述與時間比較，共同樣本按里碼對齊。合併期 S0 44,212 起事故。

| cohort | 候選里 | 完整有效 |
| --- | --- | --- |
| S0/Pooled | 456 | 456 |
| S0/2024 | 456 | 456 |
| S0/2025 | 456 | 455 |
| S1/Pooled | 456 | 456 |
| S2/Pooled | 456 | 456 |
| S3/Pooled | 456 | 456 |

### 7. 四種候選及區塊

時段為早尖峰、晚尖峰、深夜與週末。位置為兩種路口之一。碰撞為追撞、側撞及人車碰撞代理。A1 為前三區塊共 8 欄，A2 加多人受傷。嚴格版本等欄數替換位置項。十項矩陣只供診斷寬嚴定義。候選區塊依定義建立。

| 規格 | 特徵 |
| --- | --- |
| A1 | 早尖峰、晚尖峰、深夜、週末、路口附近、追撞、側撞、人車代理 |
| A2 | 早尖峰、晚尖峰、深夜、週末、路口附近、追撞、側撞、人車代理、多人受傷 |
| A1-strict | 早尖峰、晚尖峰、深夜、週末、嚴格路口、追撞、側撞、人車代理 |
| A2-strict | 早尖峰、晚尖峰、深夜、週末、嚴格路口、追撞、側撞、人車代理、多人受傷 |
| ten_diagnostic | 早尖峰、晚尖峰、深夜、週末、路口附近、追撞、側撞、人車代理、多人受傷、嚴格路口 |

### 8. 變數定義、互斥、套疊及分母

早晚尖峰與深夜按發生時刻互斥，週末可與各時段重疊。三個碰撞型態依案件代碼互斥。嚴格路口位置碼 1 套疊於寬鬆 1–4。多人受傷可與上述指標同時出現。程序驗證時段及碰撞各自的互斥分子總和界線、位置兩分母相同與分子包含。共同分母可能影響關聯，但數值計數相同不足以證明有效事件集合相同。九比例可重疊且有不同分母，不能作單一總和為 1 的組成向量。查閱事故層共現仍需個案資料。完整 45 組分母比較存於 definition_pairs。

| ratio | definition | source_field | numerator | denominator | block |
| --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 07:00≤時間<09:00；符合數／各自有效數 | 事故發生時刻 | morning_peak_numerator | morning_peak_denominator | Temporal |
| evening_peak_ratio | 17:00≤時間<19:00；符合數／各自有效數 | 事故發生時刻 | evening_peak_numerator | evening_peak_denominator | Temporal |
| late_night_ratio | 時間≥22:00或<06:00；符合數／各自有效數 | 事故發生時刻 | late_night_numerator | late_night_denominator | Temporal |
| weekend_ratio | 星期六或日，非全部國定假日；符合數／各自有效數 | 事故發生星期（由發生日期取得） | weekend_numerator | weekend_denominator | Temporal |
| intersection_ratio | 位置代碼1–4，路口及附近／待轉／停等；符合數／各自有效數 | 事故位置碼 | intersection_numerator | intersection_denominator | Location |
| rear_end_ratio | 型態代碼13追撞；符合數／各自有效數 | 事故型態碼 | rear_end_numerator | rear_end_denominator | Collision |
| side_collision_ratio | 型態代碼16側撞，非擦撞；符合數／各自有效數 | 事故型態碼 | side_collision_numerator | side_collision_denominator | Collision |
| pedestrian_collision_ratio | 型態代碼1–9人與車代理，非所有行人涉入；符合數／各自有效數 | 事故型態碼 | pedestrian_collision_numerator | pedestrian_collision_denominator | Collision |
| multi_injury_ratio | 受傷人數≥2，不代表傷勢嚴重度；符合數／各自有效數 | 受傷人數 | multi_injury_numerator | multi_injury_denominator | Injury |
| strict_intersection_ratio | 位置代碼1，額外嚴格路口候選；符合數／各自有效數 | 事故位置碼 | strict_intersection_numerator | strict_intersection_denominator | Location |

### 9. Pearson 完整相關矩陣

主樣本 S0 Pooled 十項，等權完整有效 456 里。所有格有效 N=456。其他期及規格的 A1、A2 和各嚴格規格，與另存的逐對有效診斷，可由 matrices 取得。有效 N、特徵排序及口徑隨矩陣保存，常數或樣本不足係數保留 NA。

| 特徵 | 早尖峰 | 晚尖峰 | 深夜 | 週末 | 路口附近 | 追撞 | 側撞 | 人車代理 | 多人受傷 | 嚴格路口 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 早尖峰 | 1 | -0.054835 | -0.278611 | -0.10268 | -0.030056 | 0.026612 | 0.118515 | 0.109044 | -0.108351 | -0.052779 |
| 晚尖峰 | -0.054835 | 1 | -0.17552 | -0.103759 | 0.079444 | 0.107727 | 0.147942 | 0.029377 | -0.099472 | 0.051846 |
| 深夜 | -0.278611 | -0.17552 | 1 | 0.194721 | -0.042383 | 0.057704 | -0.209842 | 0.013209 | -0.03019 | -0.00285 |
| 週末 | -0.10268 | -0.103759 | 0.194721 | 1 | -0.071985 | -0.155975 | -0.142164 | 0.170766 | 0.042346 | -0.093893 |
| 路口附近 | -0.030056 | 0.079444 | -0.042383 | -0.071985 | 1 | -0.150343 | 0.270349 | 0.035079 | 0.000024 | 0.84791 |
| 追撞 | 0.026612 | 0.107727 | 0.057704 | -0.155975 | -0.150343 | 1 | -0.026858 | -0.397313 | -0.056444 | -0.197804 |
| 側撞 | 0.118515 | 0.147942 | -0.209842 | -0.142164 | 0.270349 | -0.026858 | 1 | -0.085056 | -0.023657 | 0.238936 |
| 人車代理 | 0.109044 | 0.029377 | 0.013209 | 0.170766 | 0.035079 | -0.397313 | -0.085056 | 1 | -0.035659 | 0.034245 |
| 多人受傷 | -0.108351 | -0.099472 | -0.03019 | 0.042346 | 0.000024 | -0.056444 | -0.023657 | -0.035659 | 1 | 0.035538 |
| 嚴格路口 | -0.052779 | 0.051846 | -0.00285 | -0.093893 | 0.84791 | -0.197804 | 0.238936 | 0.034245 | 0.035538 | 1 |

### 10. Spearman 完整相關矩陣

同一主樣本，等權且並列取平均秩。每次變更樣本均重新排名。兩種方法藉實際數值描述，相關強度門檻供排序。

| 特徵 | 早尖峰 | 晚尖峰 | 深夜 | 週末 | 路口附近 | 追撞 | 側撞 | 人車代理 | 多人受傷 | 嚴格路口 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 早尖峰 | 1 | -0.05608 | -0.248392 | -0.118187 | -0.055029 | 0.029975 | 0.115869 | 0.056056 | -0.073191 | -0.068244 |
| 晚尖峰 | -0.05608 | 1 | -0.129746 | -0.116397 | 0.010441 | 0.134715 | 0.137788 | -0.036074 | -0.075006 | -0.023771 |
| 深夜 | -0.248392 | -0.129746 | 1 | 0.169796 | -0.01269 | 0.107245 | -0.200288 | -0.02028 | 0.041238 | 0.007145 |
| 週末 | -0.118187 | -0.116397 | 0.169796 | 1 | -0.020626 | -0.171524 | -0.145163 | 0.118764 | 0.136708 | -0.073086 |
| 路口附近 | -0.055029 | 0.010441 | -0.01269 | -0.020626 | 1 | -0.215297 | 0.236663 | 0.033693 | 0.082353 | 0.823601 |
| 追撞 | 0.029975 | 0.134715 | 0.107245 | -0.171524 | -0.215297 | 1 | -0.005265 | -0.394433 | -0.015391 | -0.209496 |
| 側撞 | 0.115869 | 0.137788 | -0.200288 | -0.145163 | 0.236663 | -0.005265 | 1 | -0.071074 | 0.006621 | 0.222776 |
| 人車代理 | 0.056056 | -0.036074 | -0.02028 | 0.118764 | 0.033693 | -0.394433 | -0.071074 | 1 | -0.074979 | 0.084961 |
| 多人受傷 | -0.073191 | -0.075006 | 0.041238 | 0.136708 | 0.082353 | -0.015391 | 0.006621 | -0.074979 | 1 | 0.046153 |
| 嚴格路口 | -0.068244 | -0.023771 | 0.007145 | -0.073086 | 0.823601 | -0.209496 | 0.222776 | 0.084961 | 0.046153 | 1 |

### 11. 高相關及方法差配對

主樣本 A2 的最大 |r| 為 0.397。六個主樣本的 A2 中，達 0.7 的配對計數依序為 0／0／0／0／0／0（S0 Pooled、S0 2024、S0 2025、S1–S3 Pooled）。十項矩陣最大方法差為 0.094（週末／多人受傷），其中兩欄各有 192／179 里落在同值組，可與散點及邊界一起檢視。相關方向與幅度差異不足以辨認其生成機制。六個主樣本及各組的三種前十排序、方法差、符號、0.7／0.9 參考線見 ranking 與 pair_inventory。A1 有 28 組，A2 有 36 組。

**S0 Pooled A2 |Pearson| 前十**

| feature_a | feature_b | pearson | spearman | valid_N | pearson_minus_spearman | sign_differs |
| --- | --- | --- | --- | --- | --- | --- |
| rear_end_ratio | pedestrian_collision_ratio | -0.397313 | -0.394433 | 456 | -0.00288 | False |
| morning_peak_ratio | late_night_ratio | -0.278611 | -0.248392 | 456 | -0.030219 | False |
| intersection_ratio | side_collision_ratio | 0.270349 | 0.236663 | 456 | 0.033686 | False |
| late_night_ratio | side_collision_ratio | -0.209842 | -0.200288 | 456 | -0.009554 | False |
| late_night_ratio | weekend_ratio | 0.194721 | 0.169796 | 456 | 0.024926 | False |
| evening_peak_ratio | late_night_ratio | -0.17552 | -0.129746 | 456 | -0.045774 | False |
| weekend_ratio | pedestrian_collision_ratio | 0.170766 | 0.118764 | 456 | 0.052003 | False |
| weekend_ratio | rear_end_ratio | -0.155975 | -0.171524 | 456 | 0.015549 | False |
| intersection_ratio | rear_end_ratio | -0.150343 | -0.215297 | 456 | 0.064954 | False |
| evening_peak_ratio | side_collision_ratio | 0.147942 | 0.137788 | 456 | 0.010154 | False |

**S0 Pooled A2 |Spearman| 前十**

| feature_a | feature_b | pearson | spearman | valid_N | pearson_minus_spearman | sign_differs |
| --- | --- | --- | --- | --- | --- | --- |
| rear_end_ratio | pedestrian_collision_ratio | -0.397313 | -0.394433 | 456 | -0.00288 | False |
| morning_peak_ratio | late_night_ratio | -0.278611 | -0.248392 | 456 | -0.030219 | False |
| intersection_ratio | side_collision_ratio | 0.270349 | 0.236663 | 456 | 0.033686 | False |
| intersection_ratio | rear_end_ratio | -0.150343 | -0.215297 | 456 | 0.064954 | False |
| late_night_ratio | side_collision_ratio | -0.209842 | -0.200288 | 456 | -0.009554 | False |
| weekend_ratio | rear_end_ratio | -0.155975 | -0.171524 | 456 | 0.015549 | False |
| late_night_ratio | weekend_ratio | 0.194721 | 0.169796 | 456 | 0.024926 | False |
| weekend_ratio | side_collision_ratio | -0.142164 | -0.145163 | 456 | 0.002999 | False |
| evening_peak_ratio | side_collision_ratio | 0.147942 | 0.137788 | 456 | 0.010154 | False |
| weekend_ratio | multi_injury_ratio | 0.042346 | 0.136708 | 456 | -0.094362 | False |

**S0 Pooled A2 方法差前十**

| feature_a | feature_b | pearson | spearman | valid_N | pearson_minus_spearman | sign_differs |
| --- | --- | --- | --- | --- | --- | --- |
| weekend_ratio | multi_injury_ratio | 0.042346 | 0.136708 | 456 | -0.094362 | False |
| intersection_ratio | multi_injury_ratio | 0.000024 | 0.082353 | 456 | -0.082329 | False |
| late_night_ratio | multi_injury_ratio | -0.03019 | 0.041238 | 456 | -0.071429 | True |
| evening_peak_ratio | intersection_ratio | 0.079444 | 0.010441 | 456 | 0.069003 | False |
| evening_peak_ratio | pedestrian_collision_ratio | 0.029377 | -0.036074 | 456 | 0.065451 | True |
| intersection_ratio | rear_end_ratio | -0.150343 | -0.215297 | 456 | 0.064954 | False |
| morning_peak_ratio | pedestrian_collision_ratio | 0.109044 | 0.056056 | 456 | 0.052988 | False |
| weekend_ratio | pedestrian_collision_ratio | 0.170766 | 0.118764 | 456 | 0.052003 | False |
| weekend_ratio | intersection_ratio | -0.071985 | -0.020626 | 456 | -0.051359 | False |
| late_night_ratio | rear_end_ratio | 0.057704 | 0.107245 | 456 | -0.049541 | False |

### 12. 共變異數及尺度

A1、A2 按共同完整樣本計算 ddof=1。各組對角變異數與 Unit 3.2 相同。平方距離的平均貢獻取決於變異尺度，非平均值位置。完整各組共變異與相關存於 covariance_and_redundancy。

| 特徵 | 早尖峰 | 晚尖峰 | 深夜 | 週末 | 路口附近 | 追撞 | 側撞 | 人車代理 | 多人受傷 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 早尖峰 | 0.003391 | -0.000172 | -0.000822 | -0.00037 | -0.000216 | 0.000103 | 0.000584 | 0.000374 | -0.000536 |
| 晚尖峰 | -0.000172 | 0.002916 | -0.00048 | -0.000347 | 0.00053 | 0.000386 | 0.000676 | 0.000093 | -0.000457 |
| 深夜 | -0.000822 | -0.00048 | 0.00257 | 0.000611 | -0.000265 | 0.000194 | -0.0009 | 0.000039 | -0.00013 |
| 週末 | -0.00037 | -0.000347 | 0.000611 | 0.003832 | -0.00055 | -0.000641 | -0.000744 | 0.000623 | 0.000223 |
| 路口附近 | -0.000216 | 0.00053 | -0.000265 | -0.00055 | 0.015251 | -0.001232 | 0.002824 | 0.000255 | 0 |
| 追撞 | 0.000103 | 0.000386 | 0.000194 | -0.000641 | -0.001232 | 0.004402 | -0.000151 | -0.001552 | -0.000318 |
| 側撞 | 0.000584 | 0.000676 | -0.0009 | -0.000744 | 0.002824 | -0.000151 | 0.007153 | -0.000424 | -0.00017 |
| 人車代理 | 0.000374 | 0.000093 | 0.000039 | 0.000623 | 0.000255 | -0.001552 | -0.000424 | 0.003468 | -0.000179 |
| 多人受傷 | -0.000536 | -0.000457 | -0.00013 | 0.000223 | 0 | -0.000318 | -0.00017 | -0.000179 | 0.007226 |

| 規格 | N | 非零變異比 |
| --- | --- | --- |
| A1 | 456 | 5.934036 |
| A2 | 456 | 5.934036 |
| A1-strict | 456 | 5.203877 |
| A2-strict | 456 | 5.203877 |

### 13. 低有效分母門檻相關敏感度

A2 S0 Pooled ≥50 保留 333 里、40,367 起，相對門檻 0 的最大 |Δr|=0.210。以最小有效分母及事故數加有效比例比較，完整保存里碼、保留數、每一配對差、方向及高相關交集。另存純事故數資格及其差集。

| cohort | threshold | retained_N | retained_accidents | max |Δr| | max |Δρ| |
| --- | --- | --- | --- | --- | --- |
| S0/Pooled | 0 | 456 | 44212 | 0 | 0 |
| S0/Pooled | 5 | 453 | 44203 | 0.130675 | 0.020765 |
| S0/Pooled | 10 | 450 | 44185 | 0.117919 | 0.025302 |
| S0/Pooled | 20 | 434 | 43939 | 0.103529 | 0.058219 |
| S0/Pooled | 30 | 404 | 43211 | 0.123063 | 0.071435 |
| S0/Pooled | 50 | 333 | 40367 | 0.209512 | 0.136017 |
| S0/2024 | 0 | 456 | 21920 | 0 | 0 |
| S0/2024 | 5 | 445 | 21891 | 0.187947 | 0.058446 |
| S0/2024 | 10 | 432 | 21789 | 0.166073 | 0.089475 |
| S0/2024 | 20 | 374 | 20951 | 0.203723 | 0.09913 |
| S0/2024 | 30 | 290 | 18896 | 0.232493 | 0.140713 |
| S0/2024 | 50 | 160 | 13853 | 0.271117 | 0.22246 |
| S0/2025 | 0 | 455 | 22292 | 0 | 0 |
| S0/2025 | 5 | 451 | 22282 | 0.094948 | 0.023036 |
| S0/2025 | 10 | 433 | 22150 | 0.113797 | 0.048152 |
| S0/2025 | 20 | 373 | 21277 | 0.177195 | 0.071562 |
| S0/2025 | 30 | 291 | 19262 | 0.180425 | 0.123815 |
| S0/2025 | 50 | 175 | 14728 | 0.235846 | 0.170737 |
| S1/Pooled | 0 | 456 | 45083 | 0 | 0 |
| S1/Pooled | 5 | 453 | 45074 | 0.128894 | 0.020698 |
| S1/Pooled | 10 | 450 | 45056 | 0.115299 | 0.025462 |
| S1/Pooled | 20 | 434 | 44806 | 0.103203 | 0.059489 |
| S1/Pooled | 30 | 406 | 44117 | 0.13068 | 0.069771 |
| S1/Pooled | 50 | 335 | 41278 | 0.22592 | 0.142112 |

| cohort | 6 門檻中事故數加有效與分母集合相同 | 純事故數集合相同 |
| --- | --- | --- |
| S0/Pooled | 6 | 6 |
| S0/2024 | 6 | 6 |
| S0/2025 | 6 | 5 |
| S1/Pooled | 6 | 6 |

### 14. 極端值影響

S0 Pooled A2 全部 36 組逐一省略各里，最大絕對係數變動為 0.103，發生在 公館里、路口附近／多人受傷 的 pearson。保存全樣本係數、455 里係數與差值。群英里路口 4/4、公館里多人受傷 1/1 依既有交接。另保存精確零或一、分母 1–4 與 Unit 3.2 的 IQR 旗標。門檻 5 比較暫排極低分母。

| 里 | 里碼 | 最小有效分母 | max |Δr| | max |Δρ| |
| --- | --- | --- | --- | --- |
| 群英里 | 6300300037 | 4 | 0.023559 | 0.00864 |
| 公館里 | 6301100044 | 1 | 0.103101 | 0.00864 |

### 15. 年度相關結構

S0 完整有效 2024 為 456、2025 為 455，共同有效為同 455 里。差值方向 2025−2024，完整資料含符號改變與達門檻的交集。矩陣差描述跨里整體的依賴結構。

| 樣本 | 方法 | mean_abs_difference | max_abs_difference | sign_changes |
| --- | --- | --- | --- | --- |
| annual_complete | pearson | 0.075149 | 0.269257 | 11 |
| annual_complete | spearman | 0.066396 | 0.181262 | 8 |
| common_valid | pearson | 0.074779 | 0.207689 | 11 |
| common_valid | spearman | 0.065782 | 0.175589 | 7 |

### 16. S0–S3 敏感度

相同 456 里配對後，差值為 S1／S2／S3 減 S0。S0 固定界保守，S1 固定界幾何唯一，S2 歷史界保守，S3 歷史界幾何唯一。完整差值矩陣與高相關交集存於 specification_changes。

| 規格 | 方法 | mean_abs_difference | max_abs_difference | sign_changes |
| --- | --- | --- | --- | --- |
| S1 | pearson | 0.007483 | 0.020924 | 2 |
| S1 | spearman | 0.00726 | 0.02194 | 0 |
| S2 | pearson | 0.015396 | 0.040005 | 0 |
| S2 | spearman | 0.010202 | 0.041423 | 1 |
| S3 | pearson | 0.01693 | 0.051035 | 1 |
| S3 | spearman | 0.013557 | 0.042808 | 1 |

### 17. 寬嚴路口替代分析

寬／嚴 Pearson 0.848、Spearman 0.824。與其他八項的係數存於十項矩陣，各候選門檻、替代後的變動及參考線交集存於 intersection_replacements。

| 門檻 | N | 最大 |Δr| | 最大 |Δρ| |
| --- | --- | --- | --- |
| 0 | 456 | 0.047462 | 0.05246 |
| 5 | 453 | 0.056872 | 0.053461 |
| 10 | 450 | 0.050882 | 0.055134 |
| 20 | 434 | 0.06246 | 0.066885 |
| 30 | 404 | 0.044961 | 0.071345 |
| 50 | 333 | 0.046666 | 0.068838 |

### 18. 多人受傷資訊診斷

完整保存其與 A1 八項的相關、區塊及所有研究門檻，含兩年度與 S0／S1 結構。較低的線性或單調冗餘仍需另驗證能否增加分群資訊。

| feature_a | block_a | pearson | spearman | valid_N |
| --- | --- | --- | --- | --- |
| morning_peak_ratio | Temporal | -0.108351 | -0.073191 | 456 |
| evening_peak_ratio | Temporal | -0.099472 | -0.075006 | 456 |
| late_night_ratio | Temporal | -0.03019 | 0.041238 | 456 |
| weekend_ratio | Temporal | 0.042346 | 0.136708 | 456 |
| intersection_ratio | Location | 0.000024 | 0.082353 | 456 |
| rear_end_ratio | Collision | -0.056444 | -0.015391 | 456 |
| side_collision_ratio | Collision | -0.023657 | 0.006621 | 456 |
| pedestrian_collision_ratio | Collision | -0.035659 | -0.074979 | 456 |

### 19. VIF 與線性冗餘

對共同完整樣本的相關矩陣以 SVD 判斷秩，容忍為維度×機器精度×最大奇異值。條件數為極端奇異值比。VIF 用中心化欄位投影，隱含截距，殘差／總平方和 ≤1e−12 標無限。常數欄為 NA。保存逐欄 VIF 與狀態，5、10 僅參考。

| cohort | 規格 | 秩 | 條件數 | 最大 VIF |
| --- | --- | --- | --- | --- |
| S0/Pooled | A1 | 8 | 3.551619 | 1.284519 |
| S0/Pooled | A2 | 9 | 3.589297 | 1.286875 |
| S0/Pooled | A1-strict | 8 | 3.55317 | 1.3117 |
| S0/Pooled | A2-strict | 9 | 3.59308 | 1.313354 |
| S0/2024 | A1 | 8 | 2.475319 | 1.129064 |
| S0/2024 | A2 | 9 | 2.622545 | 1.134611 |
| S0/2024 | A1-strict | 8 | 2.443463 | 1.133467 |
| S0/2024 | A2-strict | 9 | 2.592194 | 1.133469 |

## C. Feature Blocks and Methodological Evidence

### 20. 區塊內與跨區塊

同一區塊排除自身及重複配對，單欄區塊無欄內配對。完整分規格與期間保存。

| block_a | block_b | method | pair_count | mean_absolute | max_absolute |
| --- | --- | --- | --- | --- | --- |
| Temporal | Temporal | pearson | 6 | 0.151688 | 0.278611 |
| Temporal | Temporal | spearman | 6 | 0.139766 | 0.248392 |
| Temporal | Location | pearson | 4 | 0.055967 | 0.079444 |
| Temporal | Location | spearman | 4 | 0.024697 | 0.055029 |
| Temporal | Collision | pearson | 12 | 0.107406 | 0.209842 |
| Temporal | Collision | spearman | 12 | 0.106145 | 0.200288 |
| Temporal | Injury | pearson | 4 | 0.07009 | 0.108351 |
| Temporal | Injury | spearman | 4 | 0.081536 | 0.136708 |
| Location | Location | pearson | 0 | — | — |
| Location | Location | spearman | 0 | — | — |
| Location | Collision | pearson | 3 | 0.151924 | 0.270349 |
| Location | Collision | spearman | 3 | 0.161884 | 0.236663 |
| Location | Injury | pearson | 1 | 0.000024 | 0.000024 |
| Location | Injury | spearman | 1 | 0.082353 | 0.082353 |
| Collision | Collision | pearson | 3 | 0.169743 | 0.397313 |
| Collision | Collision | spearman | 3 | 0.156924 | 0.394433 |
| Collision | Injury | pearson | 3 | 0.038587 | 0.056444 |
| Collision | Injury | spearman | 3 | 0.03233 | 0.074979 |
| Injury | Injury | pearson | 0 | — | — |
| Injury | Injury | spearman | 0 | — | — |

### 21. 原始比例的距離貢獻

A2 主樣本 456 里，103,740 組無自身配對。未加權平均逐欄平方差為 2×變異數，ddof=1。路口區塊占 30.4%。

### 22. 單位變異的距離貢獻

非恆定欄位的平均平方差皆為 2，時段 4 欄貢獻 44.4%。按總平均平方差規格化占比。這是概念尺度。

### 23. 等區塊權重候選

每一區塊有 q 個非恆定欄時，每欄平方距離權重為 1/q。常數欄貢獻 0；若某區塊全為常數，無距離貢獻。若未來實作應乘特徵權重的平方根。對角加權平方距離沒有相關性交叉項。

| design | block | mean_squared_distance | share |
| --- | --- | --- | --- |
| raw_equal | Temporal | 0.025417 | 0.253114 |
| raw_equal | Location | 0.030501 | 0.30375 |
| raw_equal | Collision | 0.030045 | 0.299211 |
| raw_equal | Injury | 0.014452 | 0.143924 |
| unit_variance_equal | Temporal | 8 | 0.444444 |
| unit_variance_equal | Location | 2 | 0.111111 |
| unit_variance_equal | Collision | 6 | 0.333333 |
| unit_variance_equal | Injury | 2 | 0.111111 |
| unit_variance_equal_block | Temporal | 2 | 0.25 |
| unit_variance_equal_block | Location | 2 | 0.25 |
| unit_variance_equal_block | Collision | 2 | 0.25 |
| unit_variance_equal_block | Injury | 2 | 0.25 |

### 24. 外部環境內部依賴

B1 三項、B3 優先道路、B2 五類及分開的條件／2026 補充各有逐對有效矩陣。B2 識別比例、品質與界線由定義共同決定；不宜視為獨立、完整的土地使用組成。MRT 限 2026 當期。

| 特徵 | population_density | elderly_ratio | children_ratio |
| --- | --- | --- | --- |
| population_density | 1 | 0.060684 | 0.146946 |
| elderly_ratio | 0.060684 | 1 | -0.606757 |
| children_ratio | 0.146946 | -0.606757 | 1 |

| 特徵 | osm_road_density | osm_major_road_ratio |
| --- | --- | --- |
| osm_road_density | 1 | 0.108525 |
| osm_major_road_ratio | 0.108525 | 1 |

### 25. C 事故負擔內部依賴

事故數與受傷數、密度可能共用事故量或分子。合併固定面積累計密度等於年平均密度兩倍。歷史面積年密度只列 S2、S3。原死亡來源及 2–30 日死亡分開，部分缺失不代表完整總數。完整逐對有效係數與 N 於 external_matrices。

### 26. 多人受傷與 C 的定義及統計關聯

S0 Pooled 多人受傷與每起平均受傷 r=0.833、ρ=0.929。兩者共享傷亡來源，分群後若使用 A2 解讀 C，該結果須注明定義重疊。外部指標保留作群組描述用途。

| period | feature | valid_N | pearson | spearman |
| --- | --- | --- | --- | --- |
| Pooled | injuries_observed_sum | 456 | 0.01021 | 0.044946 |
| Pooled | mean_injuries_per_accident | 456 | 0.833259 | 0.928818 |
| Pooled | observed_accident_count | 456 | -0.045727 | -0.036707 |
| Pooled | injuries_valid_accident_count | 456 | -0.045746 | -0.036753 |
| 2024 | injuries_observed_sum | 456 | -0.004105 | 0.06257 |
| 2024 | mean_injuries_per_accident | 456 | 0.84811 | 0.921491 |
| 2024 | observed_accident_count | 456 | -0.070512 | -0.043641 |
| 2024 | injuries_valid_accident_count | 456 | -0.070512 | -0.043641 |
| 2025 | injuries_observed_sum | 455 | 0.085836 | 0.116782 |
| 2025 | mean_injuries_per_accident | 455 | 0.926854 | 0.928815 |
| 2025 | observed_accident_count | 455 | 0.020238 | 0.020468 |
| 2025 | injuries_valid_accident_count | 455 | 0.020208 | 0.020367 |

### 27. 實際圖表及主要觀察

1. 十比例 Pearson、Spearman 與方法差。寬嚴路口 r=0.848，十比例圖同時呈現方法差。 [圖 1](../finding/assets/taipei_feature_dependence_analysis/01_correlation_matrices.png)

2. 相關最高與方法差最大的配對。主 A2 最高 |r| 為追撞與人車代理。 [圖 2](../finding/assets/taipei_feature_dependence_analysis/02_pair_scatter.png)

3. 低有效分母門檻敏感度。門檻改變完整有效里數及相關矩陣。 [圖 3](../finding/assets/taipei_feature_dependence_analysis/03_thresholds.png)

4. 逐次省略一里的絕對最大係數變動。省略公館里對其中一組係數的絕對變動最大。 [圖 4](../finding/assets/taipei_feature_dependence_analysis/04_influence.png)

5. 年度相關結構差。年度全部有效與共同有效矩陣差分開呈現。 [圖 5](../finding/assets/taipei_feature_dependence_analysis/05_annual_changes.png)

6. 配對規格相關結構差。替代規格以同一批里配對，S1 主敏感度與 S2、S3 補充比較。 [圖 6](../finding/assets/taipei_feature_dependence_analysis/06_specification_changes.png)

7. 寬鬆與嚴格路口比較。寬鬆比率逐里至少等於嚴格比率，替換後比較仍以相同分母資格。 [圖 7](../finding/assets/taipei_feature_dependence_analysis/07_intersection.png)

8. 多人受傷與 A1 及 C。多人受傷的 A1 與 C 係數分開。每起平均受傷人數與多人受傷比例共享傷亡來源。 [圖 8](../finding/assets/taipei_feature_dependence_analysis/08_injury_overlap.png)

9. 候選區塊內與區塊間依賴。區塊平均絕對相關不含自身配對，單欄區塊內留空。 [圖 9](../finding/assets/taipei_feature_dependence_analysis/09_block_dependence.png)

10. 三種候選尺度的平均平方距離占比。單位變異使欄數多的時段區塊占比較大，等區塊方案改變此概念距離占比。 [圖 10](../finding/assets/taipei_feature_dependence_analysis/10_distance_contribution.png)

### 28. 前處理候選方法

Route A 使用 Pooled 證據。下列為可比較候選與限制。

| method | evidence | rationale | drawback_and_limit | route | next_validation |
| --- | --- | --- | --- | --- | --- |
| A1 | 8 項，矩陣秩 8。 | 可作結構基準。 | 缺少多人受傷面向。 | Route A S0 Pooled | 比較各組合後續可解釋性。 |
| A2 | 多人受傷最大 \|r\| 0.108。 | 可評估新增面向。 | 與 C 受傷資料重疊。 | Route A S0 Pooled | 另檢查低分母、穩定性及負擔解讀。 |
| A1-strict | 最大 VIF 1.312。 | 比較更窄路口口徑。 | 丟失其他位置碼資訊。 | Route A S0 Pooled | 檢查地理涵蓋與定義解釋。 |
| A2-strict | 秩 9。 | 比較路口替換與受傷面向並存。 | 路口與受傷口徑同時影響解讀。 | Route A S0 Pooled | 對照寬鬆 A2。 |
| 原始比例 | 路口區塊距離占比 30.4%。 | 保留比例解釋。 | 離散不同使平均距離不均。 | Route A S0 Pooled | 對照備選尺度下穩定性。 |
| StandardScaler | 最大／最小非零變異 5.93 倍。 | 評估等特徵平均平方差。 | 低變異或不穩定量可能被放大。 | Route A S0 Pooled | 分年度估計及檢查極端值。 |
| RobustScaler | 最大 VIF 1.29，離散與線性冗餘為不同問題。 | 以中位數與 IQR 評估尺度。 | 小 IQR 或大量同值可使縮放敏感。 | Route A S0 Pooled | 查同一期間個別分布及零 IQR。 |
| Feature Block Weighting | 單位變異下，A2 時段占四個特徵的份額。 | 比較面向等權概念。 | 候選區塊來自研究定義。 | Route A S0 Pooled | 審查區塊設計並比較穩定性。 |
| 低分母門檻 | A2 門檻最大 \|Δr\| 0.210。 | 檢查低分母敏感度。 | 樣本涵蓋同時改變。 | Route A S0 Pooled | 比較地理保留率及統計不確定性。 |
| Empirical Bayes Smoothing | A2 門檻最大 \|Δr\| 0.210。 | 小分母離散化可另比較收縮。 | 先驗及收縮可改變相對位置。 | Route A S0 Pooled | 於 3.5 評估，Route B 僅使用 2024。 |
| PCA 候選 | A2 條件數 3.59。 | 可評估降維或保留原可解釋欄位。 | 分量可能混合概念，選維待定。 | Route A S0 Pooled | 於 3.6 評估訓練期穩定與解讀。 |
| 特徵冗餘 | 最高 \|r\| 組 追撞／人車代理，r=-0.397。 | 優先核對定義及分母。 | 相關可受樣本組成及尺度影響。 | Route A S0 Pooled | 比較秩、VIF、替換規格及圖形。 |

### 29. 獨立 2024-only Route B 診斷

下表的樣本、VIF、相關、門檻與距離資料皆由 2024 取得。團隊已有 2025 接觸，後續需記錄研究者選擇並維持 2024 的規格決策界線。

| method | evidence | rationale | drawback_and_limit | route | next_validation |
| --- | --- | --- | --- | --- | --- |
| A1 | 8 項，矩陣秩 8。 | 可作結構基準。 | 缺少多人受傷面向。 | Route B S0 2024-only | 比較各組合後續可解釋性。 |
| A2 | 多人受傷最大 \|r\| 0.132。 | 可評估新增面向。 | 與 C 受傷資料重疊。 | Route B S0 2024-only | 另檢查低分母、穩定性及負擔解讀。 |
| A1-strict | 最大 VIF 1.133。 | 比較更窄路口口徑。 | 丟失其他位置碼資訊。 | Route B S0 2024-only | 檢查地理涵蓋與定義解釋。 |
| A2-strict | 秩 9。 | 比較路口替換與受傷面向並存。 | 路口與受傷口徑同時影響解讀。 | Route B S0 2024-only | 對照寬鬆 A2。 |
| 原始比例 | 路口區塊距離占比 24.1%。 | 保留比例解釋。 | 離散不同使平均距離不均。 | Route B S0 2024-only | 對照備選尺度下穩定性。 |
| StandardScaler | 最大／最小非零變異 4.61 倍。 | 評估等特徵平均平方差。 | 低變異或不穩定量可能被放大。 | Route B S0 2024-only | 分年度估計及檢查極端值。 |
| RobustScaler | 最大 VIF 1.13，離散與線性冗餘為不同問題。 | 以中位數與 IQR 評估尺度。 | 小 IQR 或大量同值可使縮放敏感。 | Route B S0 2024-only | 查同一期間個別分布及零 IQR。 |
| Feature Block Weighting | 單位變異下，A2 時段占四個特徵的份額。 | 比較面向等權概念。 | 候選區塊來自研究定義。 | Route B S0 2024-only | 審查區塊設計並比較穩定性。 |
| 低分母門檻 | A2 門檻最大 \|Δr\| 0.271。 | 檢查低分母敏感度。 | 樣本涵蓋同時改變。 | Route B S0 2024-only | 比較地理保留率及統計不確定性。 |
| Empirical Bayes Smoothing | A2 門檻最大 \|Δr\| 0.271。 | 小分母離散化可另比較收縮。 | 先驗及收縮可改變相對位置。 | Route B S0 2024-only | 於 3.5 評估，Route B 僅使用 2024。 |
| PCA 候選 | A2 條件數 2.62。 | 可評估降維或保留原可解釋欄位。 | 分量可能混合概念，選維待定。 | Route B S0 2024-only | 於 3.6 評估訓練期穩定與解讀。 |
| 特徵冗餘 | 最高 \|r\| 組 追撞／人車代理，r=-0.232。 | 優先核對定義及分母。 | 相關可受樣本組成及尺度影響。 | Route B S0 2024-only | 比較秩、VIF、替換規格及圖形。 |

### 30. 候選 Finding 及適用性

可審查的描述觀察為 S0 Pooled 的追撞與人車代理呈 r=-0.397。兩者是互斥碰撞代碼並共用型態有效分母。這限制相關解讀，原因需個案與地區證據支持。寬嚴路口的套疊列為方法證據。正式 Finding 待更完整的實質證據與學生審查。

### 31. Unit 3.4 空間交接

優先定位低有效分母與極端里、各門檻在行政區的覆蓋差、S0/S1 配對改動集中區及歷史界口徑。以固定地理為主，另報 S2/S3 的邊界變更與分母來源。

## D. Deliverables and Acceptance

### 32. Notebook 實際執行

既有 DSSI Urban Crash 乾淨核心完成 13 個程式儲存格，保存 10 張圖與實際表格。

### 33. 獨立數值重現

獨立 CSV／NumPy／SciPy 程序通過 36 組主矩陣、192 組門檻矩陣、配對數、有效 N 與里碼資格，及 10 組年度、15 組規格差、11 組外部矩陣。另確認 24 組共變異數、秩、條件數及 VIF，以實際里配對檢查 72 個距離候選，並核對群英與公館逐次省略結果。數值表 SHA-256 `97045714928036a165ccf3bee60e6e627dafed403c6c3be746759e5f60f41dd4`。

### 34. 新增與修改檔案

| path | bytes | SHA-256 |
| --- | --- | --- |
| finding/taipei_feature_dependence_analysis.ipynb | 1908794 | 42f9cc803ef8d733070b95d7f29abe6b2524d5f19592cb777d9d186bcbda75fd |
| finding/taipei_feature_dependence_support.py | 41022 | daafeae3c46621a18dfb11661e0d244ba2225c55d8414ae4ff93c9bf72a66319 |
| finding/assets/taipei_feature_dependence_analysis/dependence_tables.json | 10158887 | 97045714928036a165ccf3bee60e6e627dafed403c6c3be746759e5f60f41dd4 |
| finding/assets/taipei_feature_dependence_analysis/01_correlation_matrices.png | 266683 | 7c7c9b4a195d7dc6128f249ed5e7d20baa9c46bd5256be67fb43ec54f6349ebe |
| finding/assets/taipei_feature_dependence_analysis/02_pair_scatter.png | 158834 | ab078973c828c3c7c661c6789563c7bdb793c53322d129274445fa136d53b1e8 |
| finding/assets/taipei_feature_dependence_analysis/03_thresholds.png | 158635 | c738c851128001cecf6baec90d49a61881537db4f4d507965b8c5d7d1dd796b4 |
| finding/assets/taipei_feature_dependence_analysis/04_influence.png | 87860 | 40dda382733c1f70b8054092bcc817d5586eb54be4e49fac7f51a1c105c73e4a |
| finding/assets/taipei_feature_dependence_analysis/05_annual_changes.png | 299642 | bf9a723eb40fca3e6bcacebb675361f99ac696bfa94ce11ed01ad51cada03b06 |
| finding/assets/taipei_feature_dependence_analysis/06_specification_changes.png | 378564 | 144ba334f76aceaf130185c06127231ec9817c06bd3a9da77f1ec3b6aac236bd |
| finding/assets/taipei_feature_dependence_analysis/07_intersection.png | 127228 | 63a5dde8cb787e0cc0d40bff10506a696162701b0ebbc80605789bc90f900302 |
| finding/assets/taipei_feature_dependence_analysis/08_injury_overlap.png | 68233 | 12ca9d43874b6557886bd12d99f289fa429cb03d9951ba23b013555bbe3cda1f |
| finding/assets/taipei_feature_dependence_analysis/09_block_dependence.png | 67323 | 9d3892b6bedcfd00aefbc4eefea4aaa12d0b598006c80ff8844424964649bbf1 |
| finding/assets/taipei_feature_dependence_analysis/10_distance_contribution.png | 85130 | 5c2050daff61d250cc3b1855e51dcb1a5f27510d5ab45a591b5298bdc02eb207 |
| PROJECT.md | 263414 | 7c9b6d6045bf2b26ce204b38ed9dc49a16ccb620b60f363745ed3f29a0b5c38a |

本報告另計一個新增檔。報告自身大小與 SHA-256 另列最終稽核紀錄。

### 35. PROJECT.md 更新

更新交付狀態、固定輸入、候選分工、核心數值、相關／冗餘、距離、Route B 時間隔離、3.4 交接及待審貢獻。

### 36. 既有成果保護

五正式輸入及六交接檔核對 SHA。起始與最終比對受保護既有非 raw 檔案，raw 無寫入。正式交付新增範圍為本單元。

### 37. Git 最終狀態

main 與快取 origin/main 保留 ec8b5a1，staged 為空。Git 操作為唯讀。建議學生自行提交訊息「完成 Unit 3.3 特徵依賴與相關分析」。

### 38. 人工驗收及個別貢獻

Codex 協助本地實作及驗證。共同作者與預定分工依指示記錄，成員實際貢獻與 Unit 3.3 人工驗收待確認。

### 39. 尚未決定的研究政策

最終 A1／A2、寬嚴路口、樣本門檻、平滑、尺度、權重、特徵、PCA、超參數與分群方法留待後續驗證。

### 40. 研究及交付限制

描述相關以里為單位，受有效分母、定義、配對規格、低樣本與地區涵蓋影響。因果、事故共現或分群穩健性需不同設計。Mode B 的原始證據、113 項固定依賴、歷史授權及跨電腦驗收依既有紀錄。

### 41. Acceptance Criteria 逐項確認

| 項次 | 驗收項目 | 本地結果 |
| --- | --- | --- |
| 1 | Chapter 2 五正式版本 | 通過 |
| 2 | Unit 3.1／3.2 六固定版本 | 通過 |
| 3 | 樣本、期間與配對規格 | 通過 |
| 4 | 定義及分母依賴 | 通過 |
| 5 | Pearson／Spearman 矩陣 | 通過 |
| 6 | 有效 N 及缺失政策 | 通過 |
| 7 | A1／A2 及嚴格替代 | 通過 |
| 8 | 配對數與係數 | 通過 |
| 9 | 共變異數對角線核對 | 通過 |
| 10 | 低分母敏感度 | 通過 |
| 11 | 極端里影響 | 通過 |
| 12 | 年度完整／共同樣本 | 通過 |
| 13 | S0–S3 敏感度 | 通過 |
| 14 | 路口依賴解讀 | 通過 |
| 15 | 多人受傷診斷 | 通過 |
| 16 | 秩、條件數及 VIF | 通過 |
| 17 | 區塊與實際配對距離 | 通過 |
| 18 | 外部環境及 C 的角色 | 通過 |
| 19 | Route B 2024-only | 通過 |
| 20 | 實際圖與表 | 通過 |
| 21 | 乾淨核心執行 | 通過 |
| 22 | 獨立數值復核 | 通過 |
| 23 | 既有成果保護 | 通過 |
| 24 | PROJECT 更新 | 通過 |
| 25 | 候選政策留待後續決定 | 通過 |
| 26 | Git 唯讀 | 通過 |
| 27 | 進入 3.4 的本地技術條件 | 通過 |

### 42. Unit 3.4 技術條件

具備本地技術條件。依本次指示停止，等待學生審查後另行開始。
