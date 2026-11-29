# Unit 3.1 — Analytical Dataset Audit Completion Report

2026-11-29｜繁體中文｜僅Mode A；完成停止，等待學生審查。

[正式Notebook](../finding/taipei_analytical_dataset_audit.ipynb) · [完整24份診斷表](../finding/assets/taipei_analytical_dataset_audit/audit_tables.json) · [PROJECT](../PROJECT.md)

所有表列數字取自已執行Notebook保存的audit_tables.json，不以先驗推測補數。0門檻＝無額外計數門檻；A_valid與B仍要求比例全部有效。百分比分母明示於各節。

## A. Execution and Project Context


### 1. 本單元執行摘要


完成五輸出版本與契約、完整里骨架、十比例、低樣本／代表性／跨年資格、外部環境與C角色稽核。沒有永久排除、最終A1/A2／門檻、填補、平滑、轉換、檢定、相關、模型或上游工程。

### 2. 教師規範、skills與Notebook範本


已讀AGENTS、PROJECT、FINDING-RULES、README、stat-analysis及maintain-project-context；本地沒有另外的EDA／visualization skill，圖表依stat-analysis與共用圖表規則。採templates/finding/template-stat-analysis.ipynb，保留Background原欄位順序→packages→正式讀入／前10列→使用變數摘要→The actual analysis starts below。正式Notebook在finding/；未產HTML。使用本輪明示描述性範圍，不啟用不適用的檢定／迴歸段。圖為實際有限資料的count／ratio／quantile診斷，沒有平均或係數估計圖，P5–P95不是95% CI。

### 3. 預定分工與實際執行


Primary Owner詹明翰（DA）、Collaborator謝子詮（DE）、Reviewer曾翊涵（PM）；共同作者三人。Codex協助本次編寫／執行／本地驗證；成員實際修改、DE交付、DA驗收及PM審查待完成，不因職務或Git作者推定。

### 4. Git起始狀態及Chapter2基準


Branch `main`；HEAD及快取origin/main均`931377e4ee25503cc298d90557baeb622bc161c6`，與931377e基準相同；起始working tree及staged均空。Commit message為「完成 Chapter 2 資料工程與正式分析資料交付」。Push完成為學生回報；未fetch或獨立查即時遠端，不當教師／團隊驗收、歷史證據授權或跨電腦重現的證據。

### 5. 五項正式輸入與SHA-256


| 正式輸入 | SHA256 | 結果 |
| --- | --- | --- |
| data/processed/taipei_feature_registry.json | 57c36e5572be721de86dabe992be2a0e0828893bab493c6ae104884cd062309c | 通過 |
| data/processed/taipei_final_analytical_annual.csv | b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6 | 通過 |
| data/processed/taipei_final_analytical_annual_schema.json | 06c3979a676d6124a4fa2db8d7e0cea8129ccec1211947d15750408ee952d8ca | 通過 |
| data/processed/taipei_final_analytical_pooled.csv | ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2 | 通過 |
| data/processed/taipei_final_analytical_pooled_schema.json | 471c04ca171adc5d49e2a2647460b9d3e896acb1a5088ccccb86bfe5ea95227e | 通過 |


執行既有Analysis-ready validator後才開始診斷；缺值契約__MISSING__與nullable string／Int64／Float64／boolean依實際schema讀取，不依賴pandas預設猜測。原證據ZIP非Mode A依賴；未驗全部113項。

## B. Analytical Sample and Feature Audit


### 6. 樣本規模及主鍵


Annual 3648×490，主鍵specification＋village_id＋year；Pooled 1824×490，主鍵specification＋village_id。12組specification×period各456里、12區，里集合相同，鍵唯一非空。S0 Annual是912里年度，非912個獨立里；四規格不作獨立樣本，也不堆疊Annual和Pooled建模。

| accidents | districts | nonzero_accident_villages | period | specification | villages |
| --- | --- | --- | --- | --- | --- |
| 44212 | 12 | 456 | Pooled | S0 | 456 |
| 21920 | 12 | 456 | 2024 | S0 | 456 |
| 22292 | 12 | 455 | 2025 | S0 | 456 |
| 45083 | 12 | 456 | Pooled | S1 | 456 |
| 22351 | 12 | 456 | 2024 | S1 | 456 |
| 22732 | 12 | 455 | 2025 | S1 | 456 |
| 44233 | 12 | 456 | Pooled | S2 | 456 |
| 21931 | 12 | 456 | 2024 | S2 | 456 |
| 22302 | 12 | 455 | 2025 | S2 | 456 |
| 45080 | 12 | 456 | Pooled | S3 | 456 |
| 22350 | 12 | 456 | 2024 | S3 | 456 |
| 22730 | 12 | 455 | 2025 | S3 | 456 |


### 7. 事故總數


| specification | 2024 | 2025 | Pooled |
| --- | --- | --- | --- |
| S0 | 21920 | 22292 | 44212 |
| S1 | 22351 | 22732 | 45083 |
| S2 | 21931 | 22302 | 44233 |
| S3 | 22350 | 22730 | 45080 |


45,130候選事故為已固定Registry.chapter2_inventory中的上游metadata核對，本次未重驗事故層CSV／raw；S0保守配對44,212，456里只是候選骨架，非已選最終分群樣本。不跨規格加總。

### 8. 研究變數角色


| role | union_fields |
| --- | --- |
| identifier | 13 |
| numerator_denominator | 195 |
| metadata | 40 |
| burden_outcome | 9 |
| quality_indicator | 174 |
| clustering_candidate | 9 |
| sensitivity | 39 |
| core_external | 3 |
| supplementary_external | 10 |
| priority_external | 2 |


Registry為兩表494欄聯集，各表490；完整variants、dtype、角色及來源欄核對通過。B／C／品質／分母不可自動入A。主要34變數完整對照見Notebook與feature_dictionary表，含中文名稱、家族、定義、單位、角色、分子分母、缺失、時間、readiness及解釋限制。

### 9. A1／A2定義


| feature | 中文名稱 | definition | unit | numerator | denominator |
| --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 早尖峰：比例 | 07:00≤時間<09:00；符合數／各自有效數 | fraction | morning_peak_numerator | morning_peak_denominator |
| evening_peak_ratio | 晚尖峰：比例 | 17:00≤時間<19:00；符合數／各自有效數 | fraction | evening_peak_numerator | evening_peak_denominator |
| late_night_ratio | 深夜：比例 | 時間≥22:00或<06:00；符合數／各自有效數 | fraction | late_night_numerator | late_night_denominator |
| weekend_ratio | 週末：比例 | 星期六或日，非全部國定假日；符合數／各自有效數 | fraction | weekend_numerator | weekend_denominator |
| intersection_ratio | 路口及附近：比例 | 位置代碼1–4，路口及附近／待轉／停等；符合數／各自有效數 | fraction | intersection_numerator | intersection_denominator |
| rear_end_ratio | 追撞：比例 | 型態代碼13追撞；符合數／各自有效數 | fraction | rear_end_numerator | rear_end_denominator |
| side_collision_ratio | 側撞：比例 | 型態代碼16側撞，非擦撞；符合數／各自有效數 | fraction | side_collision_numerator | side_collision_denominator |
| pedestrian_collision_ratio | 人與車碰撞代理：比例 | 型態代碼1–9人與車代理，非所有行人涉入；符合數／各自有效數 | fraction | pedestrian_collision_numerator | pedestrian_collision_denominator |
| multi_injury_ratio | 多人受傷：比例 | 受傷人數≥2，不代表傷勢嚴重度；符合數／各自有效數 | fraction | multi_injury_numerator | multi_injury_denominator |
| strict_intersection_ratio | 嚴格路口：比例 | 位置代碼1，額外嚴格路口候選；符合數／各自有效數 | fraction | strict_intersection_numerator | strict_intersection_denominator |


A1為前八項（排除multi_injury）；A2另加受傷≥2比例。strict_intersection僅替代intersection定義，不自動當第十主項。A2與C受傷負擔有定義關聯，不當完全獨立驗證，不認定A2優於A1。

| any_missing_N | any_zero_denominator_N | candidate_N | complete_N | feature_set | period | specification |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 456 | 456 | A1 | Pooled | S0 |
| 0 | 0 | 456 | 456 | A2 | Pooled | S0 |
| 0 | 0 | 456 | 456 | A1 | 2024 | S0 |
| 0 | 0 | 456 | 456 | A2 | 2024 | S0 |
| 1 | 1 | 456 | 455 | A1 | 2025 | S0 |
| 1 | 1 | 456 | 455 | A2 | 2025 | S0 |


### 10. 分子／分母／False／missing／coverage／ratio契約


十比例跨兩Final的54,720列契約全通過：num+false=den；den+missing=observed_N；非負、num≤den；den>0則ratio=num/den；den0則NA；coverage=den/observed_N且observed_N0則NA。rtol=1e-12、atol=1e-14。Pooled四計數在每規格逐里等於兩年加總，共40項feature/spec核對；不是平均年度比例。

| both_years_valid_N | correct_rule | differs_from_unweighted_mean_N | feature | max_abs_difference | specification |
| --- | --- | --- | --- | --- | --- |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 431 | morning_peak_ratio | 0.15 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 433 | evening_peak_ratio | 0.132353 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 419 | late_night_ratio | 0.25 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 434 | weekend_ratio | 0.089286 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 435 | intersection_ratio | 0.083333 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 420 | rear_end_ratio | 0.083333 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 433 | side_collision_ratio | 0.089286 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 426 | pedestrian_collision_ratio | 0.3 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 435 | multi_injury_ratio | 0.3 | S0 |
| 455 | sum numerator / sum valid denominator; not mean annual ratios | 435 | strict_intersection_ratio | 0.107143 | S0 |


### 11. 有效分母統計：S0十比例三期間


各表候選456里；分布包含零分母，ratio_valid_villages另列比例有效里數。分位數採linear interpolation；各分母不等同observed_accident_count，分母不同代表估計精度可能不同，本次不選平滑法。其他規格90列分母／門檻比較完整保存在effective_denominators。

**Pooled：分母分布（起事故）**


| feature | denominator_total | min | P5 | P25 | median | mean | P75 | P95 | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 44212 | 1 | 20 | 47 | 78 | 96.95614 | 120.25 | 238.25 | 717 |
| evening_peak_ratio | 44212 | 1 | 20 | 47 | 78 | 96.95614 | 120.25 | 238.25 | 717 |
| late_night_ratio | 44212 | 1 | 20 | 47 | 78 | 96.95614 | 120.25 | 238.25 | 717 |
| weekend_ratio | 44212 | 1 | 20 | 47 | 78 | 96.95614 | 120.25 | 238.25 | 717 |
| intersection_ratio | 44197 | 1 | 20 | 47 | 78 | 96.923246 | 120.25 | 238.25 | 717 |
| rear_end_ratio | 44197 | 1 | 20 | 47 | 78 | 96.923246 | 120.25 | 238.25 | 717 |
| side_collision_ratio | 44197 | 1 | 20 | 47 | 78 | 96.923246 | 120.25 | 238.25 | 717 |
| pedestrian_collision_ratio | 44197 | 1 | 20 | 47 | 78 | 96.923246 | 120.25 | 238.25 | 717 |
| multi_injury_ratio | 44211 | 1 | 20 | 47 | 78 | 96.953947 | 120.25 | 238.25 | 717 |
| strict_intersection_ratio | 44197 | 1 | 20 | 47 | 78 | 96.923246 | 120.25 | 238.25 | 717 |


**Pooled：比例有效、零分母及各門檻里數**


| feature | ratio_valid_villages | zero_denominator_N | denominator_lt_5 | denominator_lt_10 | denominator_lt_20 | denominator_lt_30 | denominator_lt_50 | denominator_below_observed_N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 0 |
| evening_peak_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 0 |
| late_night_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 0 |
| weekend_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 0 |
| intersection_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 15 |
| rear_end_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 15 |
| side_collision_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 15 |
| pedestrian_collision_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 15 |
| multi_injury_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 1 |
| strict_intersection_ratio | 456 | 0 | 3 | 6 | 22 | 52 | 123 | 15 |


**2024：分母分布（起事故）**


| feature | denominator_total | min | P5 | P25 | median | mean | P75 | P95 | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 21920 | 1 | 9 | 23 | 38 | 48.070175 | 60.25 | 119.25 | 377 |
| evening_peak_ratio | 21920 | 1 | 9 | 23 | 38 | 48.070175 | 60.25 | 119.25 | 377 |
| late_night_ratio | 21920 | 1 | 9 | 23 | 38 | 48.070175 | 60.25 | 119.25 | 377 |
| weekend_ratio | 21920 | 1 | 9 | 23 | 38 | 48.070175 | 60.25 | 119.25 | 377 |
| intersection_ratio | 21914 | 1 | 9 | 23 | 38 | 48.057018 | 60.25 | 119.25 | 377 |
| rear_end_ratio | 21914 | 1 | 9 | 23 | 38 | 48.057018 | 60.25 | 119.25 | 377 |
| side_collision_ratio | 21914 | 1 | 9 | 23 | 38 | 48.057018 | 60.25 | 119.25 | 377 |
| pedestrian_collision_ratio | 21914 | 1 | 9 | 23 | 38 | 48.057018 | 60.25 | 119.25 | 377 |
| multi_injury_ratio | 21920 | 1 | 9 | 23 | 38 | 48.070175 | 60.25 | 119.25 | 377 |
| strict_intersection_ratio | 21914 | 1 | 9 | 23 | 38 | 48.057018 | 60.25 | 119.25 | 377 |


**2024：比例有效、零分母及各門檻里數**


| feature | ratio_valid_villages | zero_denominator_N | denominator_lt_5 | denominator_lt_10 | denominator_lt_20 | denominator_lt_30 | denominator_lt_50 | denominator_below_observed_N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 0 |
| evening_peak_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 0 |
| late_night_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 0 |
| weekend_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 0 |
| intersection_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 6 |
| rear_end_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 6 |
| side_collision_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 6 |
| pedestrian_collision_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 6 |
| multi_injury_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 0 |
| strict_intersection_ratio | 456 | 0 | 11 | 24 | 82 | 166 | 296 | 6 |


**2025：分母分布（起事故）**


| feature | denominator_total | min | P5 | P25 | median | mean | P75 | P95 | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 22292 | 0 | 9.75 | 23 | 39 | 48.885965 | 62 | 116.25 | 340 |
| evening_peak_ratio | 22292 | 0 | 9.75 | 23 | 39 | 48.885965 | 62 | 116.25 | 340 |
| late_night_ratio | 22292 | 0 | 9.75 | 23 | 39 | 48.885965 | 62 | 116.25 | 340 |
| weekend_ratio | 22292 | 0 | 9.75 | 23 | 39 | 48.885965 | 62 | 116.25 | 340 |
| intersection_ratio | 22283 | 0 | 9.75 | 23 | 39 | 48.866228 | 62 | 116.25 | 340 |
| rear_end_ratio | 22283 | 0 | 9.75 | 23 | 39 | 48.866228 | 62 | 116.25 | 340 |
| side_collision_ratio | 22283 | 0 | 9.75 | 23 | 39 | 48.866228 | 62 | 116.25 | 340 |
| pedestrian_collision_ratio | 22283 | 0 | 9.75 | 23 | 39 | 48.866228 | 62 | 116.25 | 340 |
| multi_injury_ratio | 22291 | 0 | 9.75 | 23 | 39 | 48.883772 | 62 | 116.25 | 340 |
| strict_intersection_ratio | 22283 | 0 | 9.75 | 23 | 39 | 48.866228 | 62 | 116.25 | 340 |


**2025：比例有效、零分母及各門檻里數**


| feature | ratio_valid_villages | zero_denominator_N | denominator_lt_5 | denominator_lt_10 | denominator_lt_20 | denominator_lt_30 | denominator_lt_50 | denominator_below_observed_N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| morning_peak_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 0 |
| evening_peak_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 0 |
| late_night_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 0 |
| weekend_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 0 |
| intersection_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 9 |
| rear_end_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 9 |
| side_collision_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 9 |
| pedestrian_collision_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 9 |
| multi_injury_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 1 |
| strict_intersection_ratio | 455 | 1 | 5 | 23 | 83 | 165 | 281 | 9 |


### 12. 缺失與觀測零


| period | feature | valid_N | NA_N | observed_zero_N | zero_denominator_N | source_missing_accidents | villages_with_source_missing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pooled | morning_peak_ratio | 456 | 0 | 9 | 0 | 0 | 0 |
| Pooled | evening_peak_ratio | 456 | 0 | 9 | 0 | 0 | 0 |
| Pooled | late_night_ratio | 456 | 0 | 22 | 0 | 0 | 0 |
| Pooled | weekend_ratio | 456 | 0 | 2 | 0 | 0 | 0 |
| Pooled | intersection_ratio | 456 | 0 | 1 | 0 | 15 | 15 |
| Pooled | rear_end_ratio | 456 | 0 | 20 | 0 | 15 | 15 |
| Pooled | side_collision_ratio | 456 | 0 | 7 | 0 | 15 | 15 |
| Pooled | pedestrian_collision_ratio | 456 | 0 | 13 | 0 | 15 | 15 |
| Pooled | multi_injury_ratio | 456 | 0 | 2 | 0 | 1 | 1 |
| Pooled | strict_intersection_ratio | 456 | 0 | 4 | 0 | 15 | 15 |
| 2024 | morning_peak_ratio | 456 | 0 | 23 | 0 | 0 | 0 |
| 2024 | evening_peak_ratio | 456 | 0 | 30 | 0 | 0 | 0 |
| 2024 | late_night_ratio | 456 | 0 | 65 | 0 | 0 | 0 |
| 2024 | weekend_ratio | 456 | 0 | 10 | 0 | 0 | 0 |
| 2024 | intersection_ratio | 456 | 0 | 2 | 0 | 6 | 6 |
| 2024 | rear_end_ratio | 456 | 0 | 43 | 0 | 6 | 6 |
| 2024 | side_collision_ratio | 456 | 0 | 21 | 0 | 6 | 6 |
| 2024 | pedestrian_collision_ratio | 456 | 0 | 38 | 0 | 6 | 6 |
| 2024 | multi_injury_ratio | 456 | 0 | 5 | 0 | 0 | 0 |
| 2024 | strict_intersection_ratio | 456 | 0 | 4 | 0 | 6 | 6 |
| 2025 | morning_peak_ratio | 455 | 1 | 14 | 1 | 0 | 0 |
| 2025 | evening_peak_ratio | 455 | 1 | 24 | 1 | 0 | 0 |
| 2025 | late_night_ratio | 455 | 1 | 45 | 1 | 0 | 0 |
| 2025 | weekend_ratio | 455 | 1 | 9 | 1 | 0 | 0 |
| 2025 | intersection_ratio | 455 | 1 | 1 | 1 | 9 | 9 |
| 2025 | rear_end_ratio | 455 | 1 | 51 | 1 | 9 | 9 |
| 2025 | side_collision_ratio | 455 | 1 | 20 | 1 | 9 | 9 |
| 2025 | pedestrian_collision_ratio | 455 | 1 | 33 | 1 | 9 | 9 |
| 2025 | multi_injury_ratio | 455 | 1 | 6 | 1 | 1 | 1 |
| 2025 | strict_intersection_ratio | 455 | 1 | 4 | 1 | 9 | 9 |


有效分母>0且num0是觀測零；den0是比例不可定義；missing_count是原欄未可判定而非False。路寬無標註、歷史地理不適用、B2不完整辨識及Blocked另分，不把490欄整體缺失率當分群品質。

### 13. 特殊行政里保留


| period | district | village | observed_accident_count | verification_status | population_density | population_geographic_comparability_flag | identified_zoning_coverage_share | uncertain_union_share | annotated_road_width_sample_count | median_annotated_road_width | A2_missing_N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pooled | 士林區 | 公館里 | 1 | verified_exact_match | 716.094716 | 否 | 0.965554 | 0.034446 | 38 | 10 | 0 |
| Pooled | 萬華區 | 糖廍里 | 55 | provisional_match | 32947.59624 | 否 | 0.728568 | 0.271432 | 65 | 6 | 0 |
| Pooled | 中正區 | 龍福里 | 219 | verified_exact_match | 25332.780462 | 是 | 0.6978 | 0.3022 | 74 | 10.865 | 0 |
| Pooled | 中正區 | 幸福里 | 222 | verified_exact_match | 18389.631597 | 是 | 0.734369 | 0.265631 | 69 | 10 | 0 |
| Pooled | 北投區 | 湖田里 | 35 | verified_exact_match | 52.127893 | 否 | 0 | 1 | 0 | — | 0 |
| Pooled | 士林區 | 平等里 | 4 | verified_exact_match | 220.681227 | 否 | 0.348809 | 0.651191 | 0 | — | 0 |
| Pooled | 北投區 | 湖山里 | 32 | verified_exact_match | 376.796309 | 否 | 0.00806 | 0.99194 | 0 | — | 0 |
| 2024 | 士林區 | 公館里 | 1 | verified_exact_match | 727.257949 | 否 | 0.965554 | 0.034446 | 38 | 10 | 0 |
| 2024 | 萬華區 | 糖廍里 | 33 | provisional_match | 33436.682753 | 否 | 0.728568 | 0.271432 | 65 | 6 | 0 |
| 2024 | 中正區 | 龍福里 | 109 | verified_exact_match | 24334.842163 | 是 | 0.6978 | 0.3022 | 74 | 10.865 | 0 |
| 2024 | 中正區 | 幸福里 | 108 | verified_exact_match | 19662.619763 | 是 | 0.734369 | 0.265631 | 69 | 10 | 0 |
| 2024 | 北投區 | 湖田里 | 14 | verified_exact_match | 52.600089 | 否 | 0 | 1 | 0 | — | 0 |
| 2024 | 士林區 | 平等里 | 3 | verified_exact_match | 224.641058 | 否 | 0.348809 | 0.651191 | 0 | — | 0 |
| 2024 | 北投區 | 湖山里 | 14 | verified_exact_match | 385.081208 | 否 | 0.00806 | 0.99194 | 0 | — | 0 |
| 2025 | 士林區 | 公館里 | 0 | verified_exact_match | 704.931482 | 否 | 0.965554 | 0.034446 | 38 | 10 | 9 |
| 2025 | 萬華區 | 糖廍里 | 22 | provisional_match | 32458.509728 | 否 | 0.728568 | 0.271432 | 65 | 6 | 0 |
| 2025 | 中正區 | 龍福里 | 110 | verified_exact_match | 26330.71876 | 是 | 0.6978 | 0.3022 | 74 | 10.865 | 0 |
| 2025 | 中正區 | 幸福里 | 114 | verified_exact_match | 17116.64343 | 是 | 0.734369 | 0.265631 | 69 | 10 | 0 |
| 2025 | 北投區 | 湖田里 | 21 | verified_exact_match | 51.655697 | 否 | 0 | 1 | 0 | — | 0 |
| 2025 | 士林區 | 平等里 | 1 | verified_exact_match | 216.721395 | 否 | 0.348809 | 0.651191 | 0 | — | 0 |
| 2025 | 北投區 | 湖山里 | 18 | verified_exact_match | 368.511411 | 否 | 0.00806 | 0.99194 | 0 | — | 0 |


公館2025零觀測、比例NA保留；糖廍provisional僅證據狀態，正常納入，不另查證或排除敏感度。龍福／幸福只保留人口變動旗標，未推論原因。湖田I=0；平等／湖山／湖田無路寬樣本只限制外部比較，不刪A骨架。

## C. Sample Eligibility Diagnostics


### 14. 事故總數門檻樣本保留


各格為保留行政里數；分母均456。0為無額外計數門檻。A_count_only不看候選比例是否有效，因此2025的零觀測里可通過0；A_count_valid另要求所用特徵全部有效。兩表均為診斷，未永久排除。

**僅事故數（A1／A2不影響此定義）**


| specification | period | feature_set | 0 | 5 | 10 | 20 | 30 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S0 | 2024 | A1 | 456 | 445 | 432 | 374 | 290 | 160 |
| S0 | 2025 | A1 | 456 | 451 | 433 | 373 | 291 | 175 |
| S0 | Pooled | A1 | 456 | 453 | 450 | 434 | 404 | 333 |
| S1 | 2024 | A1 | 456 | 446 | 433 | 374 | 294 | 164 |
| S1 | 2025 | A1 | 456 | 451 | 433 | 376 | 294 | 180 |
| S1 | Pooled | A1 | 456 | 453 | 450 | 434 | 406 | 335 |
| S2 | 2024 | A1 | 456 | 445 | 430 | 372 | 285 | 165 |
| S2 | 2025 | A1 | 456 | 451 | 432 | 375 | 294 | 178 |
| S2 | Pooled | A1 | 456 | 454 | 450 | 431 | 402 | 331 |
| S3 | 2024 | A1 | 456 | 445 | 430 | 374 | 291 | 169 |
| S3 | 2025 | A1 | 456 | 451 | 433 | 377 | 298 | 184 |
| S3 | Pooled | A1 | 456 | 454 | 450 | 431 | 404 | 334 |


**事故數加全部特徵有效**


| specification | period | feature_set | 0 | 5 | 10 | 20 | 30 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S0 | 2024 | A1 | 456 | 445 | 432 | 374 | 290 | 160 |
| S0 | 2024 | A2 | 456 | 445 | 432 | 374 | 290 | 160 |
| S0 | 2025 | A1 | 455 | 451 | 433 | 373 | 291 | 175 |
| S0 | 2025 | A2 | 455 | 451 | 433 | 373 | 291 | 175 |
| S0 | Pooled | A1 | 456 | 453 | 450 | 434 | 404 | 333 |
| S0 | Pooled | A2 | 456 | 453 | 450 | 434 | 404 | 333 |
| S1 | 2024 | A1 | 456 | 446 | 433 | 374 | 294 | 164 |
| S1 | 2024 | A2 | 456 | 446 | 433 | 374 | 294 | 164 |
| S1 | 2025 | A1 | 455 | 451 | 433 | 376 | 294 | 180 |
| S1 | 2025 | A2 | 455 | 451 | 433 | 376 | 294 | 180 |
| S1 | Pooled | A1 | 456 | 453 | 450 | 434 | 406 | 335 |
| S1 | Pooled | A2 | 456 | 453 | 450 | 434 | 406 | 335 |
| S2 | 2024 | A1 | 456 | 445 | 430 | 372 | 285 | 165 |
| S2 | 2024 | A2 | 456 | 445 | 430 | 372 | 285 | 165 |
| S2 | 2025 | A1 | 455 | 451 | 432 | 375 | 294 | 178 |
| S2 | 2025 | A2 | 455 | 451 | 432 | 375 | 294 | 178 |
| S2 | Pooled | A1 | 456 | 454 | 450 | 431 | 402 | 331 |
| S2 | Pooled | A2 | 456 | 454 | 450 | 431 | 402 | 331 |
| S3 | 2024 | A1 | 456 | 445 | 430 | 374 | 291 | 169 |
| S3 | 2024 | A2 | 456 | 445 | 430 | 374 | 291 | 169 |
| S3 | 2025 | A1 | 455 | 451 | 433 | 377 | 298 | 184 |
| S3 | 2025 | A2 | 455 | 451 | 433 | 377 | 298 | 184 |
| S3 | Pooled | A1 | 456 | 454 | 450 | 431 | 404 | 334 |
| S3 | Pooled | A2 | 456 | 454 | 450 | 431 | 404 | 334 |


### 15. A1／A2最小有效分母門檻


全部所用比例有效，且每項分母均非缺失；以skipna=False求最小值，不忽略NA。各格保留里數／456；最終政策未定。

| specification | period | feature_set | 0 | 5 | 10 | 20 | 30 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S0 | 2024 | A1 | 456 | 445 | 432 | 374 | 290 | 160 |
| S0 | 2024 | A2 | 456 | 445 | 432 | 374 | 290 | 160 |
| S0 | 2025 | A1 | 455 | 451 | 433 | 373 | 291 | 175 |
| S0 | 2025 | A2 | 455 | 451 | 433 | 373 | 291 | 175 |
| S0 | Pooled | A1 | 456 | 453 | 450 | 434 | 404 | 333 |
| S0 | Pooled | A2 | 456 | 453 | 450 | 434 | 404 | 333 |
| S1 | 2024 | A1 | 456 | 446 | 433 | 374 | 294 | 164 |
| S1 | 2024 | A2 | 456 | 446 | 433 | 374 | 294 | 164 |
| S1 | 2025 | A1 | 455 | 451 | 433 | 376 | 294 | 180 |
| S1 | 2025 | A2 | 455 | 451 | 433 | 376 | 294 | 180 |
| S1 | Pooled | A1 | 456 | 453 | 450 | 434 | 406 | 335 |
| S1 | Pooled | A2 | 456 | 453 | 450 | 434 | 406 | 335 |
| S2 | 2024 | A1 | 456 | 445 | 430 | 372 | 285 | 165 |
| S2 | 2024 | A2 | 456 | 445 | 430 | 372 | 285 | 165 |
| S2 | 2025 | A1 | 455 | 451 | 432 | 375 | 294 | 178 |
| S2 | 2025 | A2 | 455 | 451 | 432 | 375 | 294 | 178 |
| S2 | Pooled | A1 | 456 | 454 | 450 | 431 | 402 | 331 |
| S2 | Pooled | A2 | 456 | 454 | 450 | 431 | 402 | 331 |
| S3 | 2024 | A1 | 456 | 445 | 430 | 374 | 291 | 169 |
| S3 | 2024 | A2 | 456 | 445 | 430 | 374 | 291 | 169 |
| S3 | 2025 | A1 | 455 | 451 | 433 | 377 | 298 | 184 |
| S3 | 2025 | A2 | 455 | 451 | 433 | 377 | 298 | 184 |
| S3 | Pooled | A1 | 456 | 454 | 450 | 431 | 404 | 334 |
| S3 | Pooled | A2 | 456 | 454 | 450 | 431 | 404 | 334 |


### 16. 保留事故數與比例


| period | definition | threshold | retained_N | excluded_N | 行政里保留率% | retained_accidents | candidate_accidents | 事故保留率% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pooled | A_count_only | 0 | 456 | 0 | 100 | 44212 | 44212 | 100 |
| Pooled | A_count_only | 5 | 453 | 3 | 99.342105 | 44203 | 44212 | 99.979644 |
| Pooled | A_count_only | 10 | 450 | 6 | 98.684211 | 44185 | 44212 | 99.938931 |
| Pooled | A_count_only | 20 | 434 | 22 | 95.175439 | 43939 | 44212 | 99.382521 |
| Pooled | A_count_only | 30 | 404 | 52 | 88.596491 | 43211 | 44212 | 97.735909 |
| Pooled | A_count_only | 50 | 333 | 123 | 73.026316 | 40367 | 44212 | 91.303266 |
| Pooled | A_count_valid | 0 | 456 | 0 | 100 | 44212 | 44212 | 100 |
| Pooled | A_count_valid | 5 | 453 | 3 | 99.342105 | 44203 | 44212 | 99.979644 |
| Pooled | A_count_valid | 10 | 450 | 6 | 98.684211 | 44185 | 44212 | 99.938931 |
| Pooled | A_count_valid | 20 | 434 | 22 | 95.175439 | 43939 | 44212 | 99.382521 |
| Pooled | A_count_valid | 30 | 404 | 52 | 88.596491 | 43211 | 44212 | 97.735909 |
| Pooled | A_count_valid | 50 | 333 | 123 | 73.026316 | 40367 | 44212 | 91.303266 |
| Pooled | B_min_denominator | 0 | 456 | 0 | 100 | 44212 | 44212 | 100 |
| Pooled | B_min_denominator | 5 | 453 | 3 | 99.342105 | 44203 | 44212 | 99.979644 |
| Pooled | B_min_denominator | 10 | 450 | 6 | 98.684211 | 44185 | 44212 | 99.938931 |
| Pooled | B_min_denominator | 20 | 434 | 22 | 95.175439 | 43939 | 44212 | 99.382521 |
| Pooled | B_min_denominator | 30 | 404 | 52 | 88.596491 | 43211 | 44212 | 97.735909 |
| Pooled | B_min_denominator | 50 | 333 | 123 | 73.026316 | 40367 | 44212 | 91.303266 |
| 2024 | A_count_only | 0 | 456 | 0 | 100 | 21920 | 21920 | 100 |
| 2024 | A_count_only | 5 | 445 | 11 | 97.587719 | 21891 | 21920 | 99.867701 |
| 2024 | A_count_only | 10 | 432 | 24 | 94.736842 | 21789 | 21920 | 99.402372 |
| 2024 | A_count_only | 20 | 374 | 82 | 82.017544 | 20951 | 21920 | 95.57938 |
| 2024 | A_count_only | 30 | 290 | 166 | 63.596491 | 18896 | 21920 | 86.20438 |
| 2024 | A_count_only | 50 | 160 | 296 | 35.087719 | 13853 | 21920 | 63.197993 |
| 2024 | A_count_valid | 0 | 456 | 0 | 100 | 21920 | 21920 | 100 |
| 2024 | A_count_valid | 5 | 445 | 11 | 97.587719 | 21891 | 21920 | 99.867701 |
| 2024 | A_count_valid | 10 | 432 | 24 | 94.736842 | 21789 | 21920 | 99.402372 |
| 2024 | A_count_valid | 20 | 374 | 82 | 82.017544 | 20951 | 21920 | 95.57938 |
| 2024 | A_count_valid | 30 | 290 | 166 | 63.596491 | 18896 | 21920 | 86.20438 |
| 2024 | A_count_valid | 50 | 160 | 296 | 35.087719 | 13853 | 21920 | 63.197993 |
| 2024 | B_min_denominator | 0 | 456 | 0 | 100 | 21920 | 21920 | 100 |
| 2024 | B_min_denominator | 5 | 445 | 11 | 97.587719 | 21891 | 21920 | 99.867701 |
| 2024 | B_min_denominator | 10 | 432 | 24 | 94.736842 | 21789 | 21920 | 99.402372 |
| 2024 | B_min_denominator | 20 | 374 | 82 | 82.017544 | 20951 | 21920 | 95.57938 |
| 2024 | B_min_denominator | 30 | 290 | 166 | 63.596491 | 18896 | 21920 | 86.20438 |
| 2024 | B_min_denominator | 50 | 160 | 296 | 35.087719 | 13853 | 21920 | 63.197993 |
| 2025 | A_count_only | 0 | 456 | 0 | 100 | 22292 | 22292 | 100 |
| 2025 | A_count_only | 5 | 451 | 5 | 98.903509 | 22282 | 22292 | 99.955141 |
| 2025 | A_count_only | 10 | 433 | 23 | 94.95614 | 22150 | 22292 | 99.363 |
| 2025 | A_count_only | 20 | 373 | 83 | 81.798246 | 21277 | 22292 | 95.446797 |
| 2025 | A_count_only | 30 | 291 | 165 | 63.815789 | 19262 | 22292 | 86.40768 |
| 2025 | A_count_only | 50 | 175 | 281 | 38.377193 | 14728 | 22292 | 66.068545 |
| 2025 | A_count_valid | 0 | 455 | 1 | 99.780702 | 22292 | 22292 | 100 |
| 2025 | A_count_valid | 5 | 451 | 5 | 98.903509 | 22282 | 22292 | 99.955141 |
| 2025 | A_count_valid | 10 | 433 | 23 | 94.95614 | 22150 | 22292 | 99.363 |
| 2025 | A_count_valid | 20 | 373 | 83 | 81.798246 | 21277 | 22292 | 95.446797 |
| 2025 | A_count_valid | 30 | 291 | 165 | 63.815789 | 19262 | 22292 | 86.40768 |
| 2025 | A_count_valid | 50 | 175 | 281 | 38.377193 | 14728 | 22292 | 66.068545 |
| 2025 | B_min_denominator | 0 | 455 | 1 | 99.780702 | 22292 | 22292 | 100 |
| 2025 | B_min_denominator | 5 | 451 | 5 | 98.903509 | 22282 | 22292 | 99.955141 |
| 2025 | B_min_denominator | 10 | 433 | 23 | 94.95614 | 22150 | 22292 | 99.363 |
| 2025 | B_min_denominator | 20 | 373 | 83 | 81.798246 | 21277 | 22292 | 95.446797 |
| 2025 | B_min_denominator | 30 | 291 | 165 | 63.815789 | 19262 | 22292 | 86.40768 |
| 2025 | B_min_denominator | 50 | 175 | 281 | 38.377193 | 14728 | 22292 | 66.068545 |


完整A1／A2、S0–S3各432組列於eligibility。S0 Pooled的事故門檻低於5／10／20／30／50分別3／6／22／52／123里，與既有基準相符。門檻50里保留73.03%、事故91.30%，並非可忽略的里層級涵蓋損失。

### 17. 各行政區保留差異


| district | candidate_N | 0 | 5 | 10 | 20 | 30 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 中山區 | 42 | 42 | 42 | 42 | 42 | 42 | 40 |
| 中正區 | 31 | 31 | 31 | 31 | 31 | 30 | 28 |
| 信義區 | 41 | 41 | 41 | 41 | 41 | 38 | 30 |
| 內湖區 | 39 | 39 | 39 | 39 | 36 | 34 | 26 |
| 北投區 | 42 | 42 | 42 | 41 | 37 | 32 | 24 |
| 南港區 | 20 | 20 | 20 | 19 | 18 | 17 | 16 |
| 士林區 | 51 | 51 | 49 | 48 | 46 | 42 | 30 |
| 大同區 | 25 | 25 | 25 | 25 | 25 | 24 | 23 |
| 大安區 | 53 | 53 | 52 | 52 | 51 | 50 | 45 |
| 文山區 | 43 | 43 | 43 | 43 | 43 | 37 | 26 |
| 松山區 | 33 | 33 | 33 | 33 | 31 | 29 | 19 |
| 萬華區 | 36 | 36 | 36 | 36 | 33 | 29 | 26 |


| district | candidate_N | retained_N | excluded_N | retention |
| --- | --- | --- | --- | --- |
| 中山區 | 42 | 40 | 2 | 0.952381 |
| 中正區 | 31 | 28 | 3 | 0.903226 |
| 信義區 | 41 | 30 | 11 | 0.731707 |
| 內湖區 | 39 | 26 | 13 | 0.666667 |
| 北投區 | 42 | 24 | 18 | 0.571429 |
| 南港區 | 20 | 16 | 4 | 0.8 |
| 士林區 | 51 | 30 | 21 | 0.588235 |
| 大同區 | 25 | 23 | 2 | 0.92 |
| 大安區 | 53 | 45 | 8 | 0.849057 |
| 文山區 | 43 | 26 | 17 | 0.604651 |
| 松山區 | 33 | 19 | 14 | 0.575758 |
| 萬華區 | 36 | 26 | 10 | 0.722222 |


retention分母為同一行政區的候選里數；全5184列包含所有期間／規格／A1-A2／定義／門檻，見district_eligibility。中山與北投等區保留比例不同，提示地理涵蓋改變；不作區間檢定或因果解讀。詳細空間分析留3.4。

### 18. 保留／排除組描述性比較


| threshold | group | group_N | feature | valid_N | NA_N | mean | sd | median | P25 | P75 | IQR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | retained | 456 | fixed_village_area_km2 | 456 | 0 | 0.588926 | 1.351749 | 0.207946 | 0.134541 | 0.424798 | 0.290257 |
| 0 | excluded | 0 | fixed_village_area_km2 | 0 | 0 | — | — | — | — | — | — |
| 0 | retained | 456 | observed_accident_count | 456 | 0 | 96.95614 | 78.057842 | 78 | 47 | 120.25 | 73.25 |
| 0 | excluded | 0 | observed_accident_count | 0 | 0 | — | — | — | — | — | — |
| 0 | retained | 456 | population_density | 456 | 0 | 27309.15864 | 17913.649602 | 26999.959963 | 13319.359046 | 38638.83099 | 25319.471944 |
| 0 | excluded | 0 | population_density | 0 | 0 | — | — | — | — | — | — |
| 5 | retained | 453 | fixed_village_area_km2 | 453 | 0 | 0.574518 | 1.3266 | 0.207423 | 0.134542 | 0.423202 | 0.28866 |
| 5 | excluded | 3 | fixed_village_area_km2 | 3 | 0 | 2.764436 | 3.289038 | 1.795328 | 0.932081 | 4.112237 | 3.180156 |
| 5 | retained | 453 | observed_accident_count | 453 | 0 | 97.578366 | 77.938915 | 78 | 47 | 121 | 74 |
| 5 | excluded | 3 | observed_accident_count | 3 | 0 | 3 | 1.732051 | 4 | 2.5 | 4 | 1.5 |
| 5 | retained | 453 | population_density | 453 | 0 | 27274.13862 | 17582.350424 | 27190.826339 | 13432.116404 | 38620.725179 | 25188.608774 |
| 5 | excluded | 3 | population_density | 3 | 0 | 32597.181665 | 55649.254364 | 716.094716 | 468.387971 | 48785.431884 | 48317.043913 |
| 10 | retained | 450 | fixed_village_area_km2 | 450 | 0 | 0.564235 | 1.317801 | 0.206187 | 0.134538 | 0.411576 | 0.277038 |
| 10 | excluded | 6 | fixed_village_area_km2 | 6 | 0 | 2.440749 | 2.482154 | 1.712465 | 0.660765 | 3.736658 | 3.075892 |
| 10 | retained | 450 | observed_accident_count | 450 | 0 | 98.188889 | 77.837317 | 78.5 | 49 | 121.75 | 72.75 |
| 10 | excluded | 6 | observed_accident_count | 6 | 0 | 4.5 | 2.073644 | 4.5 | 4 | 5.75 | 1.75 |
| 10 | retained | 450 | population_density | 450 | 0 | 27416.67461 | 17544.145925 | 27527.862379 | 13821.591033 | 38675.042611 | 24853.451578 |
| 10 | excluded | 6 | population_density | 6 | 0 | 19245.460915 | 38503.90552 | 1141.738654 | 378.737726 | 12277.510027 | 11898.772301 |
| 20 | retained | 434 | fixed_village_area_km2 | 434 | 0 | 0.563498 | 1.330063 | 0.20721 | 0.136315 | 0.411576 | 0.275261 |
| 20 | excluded | 22 | fixed_village_area_km2 | 22 | 0 | 1.090543 | 1.684176 | 0.269211 | 0.09315 | 1.422135 | 1.328985 |
| 20 | retained | 434 | observed_accident_count | 434 | 0 | 101.241935 | 77.585081 | 81 | 52 | 125.75 | 73.75 |
| 20 | excluded | 22 | observed_accident_count | 22 | 0 | 12.409091 | 5.670803 | 13 | 8 | 17.75 | 9.75 |
| 20 | retained | 434 | population_density | 434 | 0 | 27008.848041 | 16713.639112 | 27351.904393 | 13821.591033 | 38313.303556 | 24491.712523 |
| 20 | excluded | 22 | population_density | 22 | 0 | 33233.46772 | 33975.471865 | 21514.012731 | 2129.230539 | 52746.335325 | 50617.104786 |
| 30 | retained | 404 | fixed_village_area_km2 | 404 | 0 | 0.523649 | 1.213935 | 0.208782 | 0.139256 | 0.407431 | 0.268175 |
| 30 | excluded | 52 | fixed_village_area_km2 | 52 | 0 | 1.096078 | 2.088321 | 0.196516 | 0.094426 | 1.191875 | 1.097449 |
| 30 | retained | 404 | observed_accident_count | 404 | 0 | 106.957921 | 77.415451 | 85 | 56 | 129.25 | 73.25 |
| 30 | excluded | 52 | observed_accident_count | 52 | 0 | 19.25 | 7.25414 | 21 | 14 | 25 | 11 |
| 30 | retained | 404 | population_density | 404 | 0 | 26828.045717 | 16215.60579 | 27351.904393 | 14158.280764 | 38252.047437 | 24093.766673 |
| 30 | excluded | 52 | population_density | 52 | 0 | 31047.035966 | 27731.819173 | 26035.862254 | 2749.111484 | 45991.651517 | 43242.540033 |
| 50 | retained | 333 | fixed_village_area_km2 | 333 | 0 | 0.415545 | 0.611784 | 0.211928 | 0.143891 | 0.403098 | 0.259207 |
| 50 | excluded | 123 | fixed_village_area_km2 | 123 | 0 | 1.058323 | 2.343487 | 0.188043 | 0.109284 | 0.611442 | 0.502159 |
| 50 | retained | 333 | observed_accident_count | 333 | 0 | 121.222222 | 78.146093 | 99 | 72 | 140 | 68 |
| 50 | excluded | 123 | observed_accident_count | 123 | 0 | 31.260163 | 12.118836 | 32 | 23 | 42 | 19 |
| 50 | retained | 333 | population_density | 333 | 0 | 26186.859517 | 14986.127642 | 25689.905579 | 14699.766136 | 37247.061527 | 22547.295391 |
| 50 | excluded | 123 | population_density | 123 | 0 | 30347.578216 | 23935.0403 | 31054.298409 | 7162.515869 | 45751.469489 | 38588.95362 |


10項有效分母及9項事故比例亦逐政策保存完整N／mean／SD／median／IQR等，共1584列selection_consequences；保留−排除均數差另792列。0門檻無排除組，統計不適用以—呈現。門檻50排除組面積mean較大但median較小；人口密度median反而較高，不能把少事故一概當低密度郊區或低交通暴露。沒有p值、假設檢定，未以外部差異選門檻。

### 19. 跨年度樣本資格


各列四類合計456；changed_fraction=(僅2024＋僅2025)/456。所有結果依共同village_id對齊，未建立正式train/test。以下完整72組；2024可用、2025可用與共同樣本須分開。

| both | changed_fraction | definition | eligible_2024 | eligible_2025 | feature_set | neither | only_2024 | only_2025 | specification | threshold |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 456 | 0 | A_count_only | 456 | 456 | A1 | 0 | 0 | 0 | S0 | 0 |
| 445 | 0.013158 | A_count_only | 445 | 451 | A1 | 5 | 0 | 6 | S0 | 5 |
| 422 | 0.046053 | A_count_only | 432 | 433 | A1 | 13 | 10 | 11 | S0 | 10 |
| 356 | 0.076754 | A_count_only | 374 | 373 | A1 | 65 | 18 | 17 | S0 | 20 |
| 268 | 0.098684 | A_count_only | 290 | 291 | A1 | 143 | 22 | 23 | S0 | 30 |
| 147 | 0.089912 | A_count_only | 160 | 175 | A1 | 268 | 13 | 28 | S0 | 50 |
| 455 | 0.002193 | A_count_valid | 456 | 455 | A1 | 0 | 1 | 0 | S0 | 0 |
| 445 | 0.013158 | A_count_valid | 445 | 451 | A1 | 5 | 0 | 6 | S0 | 5 |
| 422 | 0.046053 | A_count_valid | 432 | 433 | A1 | 13 | 10 | 11 | S0 | 10 |
| 356 | 0.076754 | A_count_valid | 374 | 373 | A1 | 65 | 18 | 17 | S0 | 20 |
| 268 | 0.098684 | A_count_valid | 290 | 291 | A1 | 143 | 22 | 23 | S0 | 30 |
| 147 | 0.089912 | A_count_valid | 160 | 175 | A1 | 268 | 13 | 28 | S0 | 50 |
| 455 | 0.002193 | B_min_denominator | 456 | 455 | A1 | 0 | 1 | 0 | S0 | 0 |
| 445 | 0.013158 | B_min_denominator | 445 | 451 | A1 | 5 | 0 | 6 | S0 | 5 |
| 422 | 0.046053 | B_min_denominator | 432 | 433 | A1 | 13 | 10 | 11 | S0 | 10 |
| 356 | 0.076754 | B_min_denominator | 374 | 373 | A1 | 65 | 18 | 17 | S0 | 20 |
| 268 | 0.098684 | B_min_denominator | 290 | 291 | A1 | 143 | 22 | 23 | S0 | 30 |
| 147 | 0.089912 | B_min_denominator | 160 | 175 | A1 | 268 | 13 | 28 | S0 | 50 |
| 456 | 0 | A_count_only | 456 | 456 | A2 | 0 | 0 | 0 | S0 | 0 |
| 445 | 0.013158 | A_count_only | 445 | 451 | A2 | 5 | 0 | 6 | S0 | 5 |
| 422 | 0.046053 | A_count_only | 432 | 433 | A2 | 13 | 10 | 11 | S0 | 10 |
| 356 | 0.076754 | A_count_only | 374 | 373 | A2 | 65 | 18 | 17 | S0 | 20 |
| 268 | 0.098684 | A_count_only | 290 | 291 | A2 | 143 | 22 | 23 | S0 | 30 |
| 147 | 0.089912 | A_count_only | 160 | 175 | A2 | 268 | 13 | 28 | S0 | 50 |
| 455 | 0.002193 | A_count_valid | 456 | 455 | A2 | 0 | 1 | 0 | S0 | 0 |
| 445 | 0.013158 | A_count_valid | 445 | 451 | A2 | 5 | 0 | 6 | S0 | 5 |
| 422 | 0.046053 | A_count_valid | 432 | 433 | A2 | 13 | 10 | 11 | S0 | 10 |
| 356 | 0.076754 | A_count_valid | 374 | 373 | A2 | 65 | 18 | 17 | S0 | 20 |
| 268 | 0.098684 | A_count_valid | 290 | 291 | A2 | 143 | 22 | 23 | S0 | 30 |
| 147 | 0.089912 | A_count_valid | 160 | 175 | A2 | 268 | 13 | 28 | S0 | 50 |
| 455 | 0.002193 | B_min_denominator | 456 | 455 | A2 | 0 | 1 | 0 | S0 | 0 |
| 445 | 0.013158 | B_min_denominator | 445 | 451 | A2 | 5 | 0 | 6 | S0 | 5 |
| 422 | 0.046053 | B_min_denominator | 432 | 433 | A2 | 13 | 10 | 11 | S0 | 10 |
| 356 | 0.076754 | B_min_denominator | 374 | 373 | A2 | 65 | 18 | 17 | S0 | 20 |
| 268 | 0.098684 | B_min_denominator | 290 | 291 | A2 | 143 | 22 | 23 | S0 | 30 |
| 147 | 0.089912 | B_min_denominator | 160 | 175 | A2 | 268 | 13 | 28 | S0 | 50 |
| 456 | 0 | A_count_only | 456 | 456 | A1 | 0 | 0 | 0 | S1 | 0 |
| 446 | 0.010965 | A_count_only | 446 | 451 | A1 | 5 | 0 | 5 | S1 | 5 |
| 423 | 0.04386 | A_count_only | 433 | 433 | A1 | 13 | 10 | 10 | S1 | 10 |
| 358 | 0.074561 | A_count_only | 374 | 376 | A1 | 64 | 16 | 18 | S1 | 20 |
| 272 | 0.096491 | A_count_only | 294 | 294 | A1 | 140 | 22 | 22 | S1 | 30 |
| 152 | 0.087719 | A_count_only | 164 | 180 | A1 | 264 | 12 | 28 | S1 | 50 |
| 455 | 0.002193 | A_count_valid | 456 | 455 | A1 | 0 | 1 | 0 | S1 | 0 |
| 446 | 0.010965 | A_count_valid | 446 | 451 | A1 | 5 | 0 | 5 | S1 | 5 |
| 423 | 0.04386 | A_count_valid | 433 | 433 | A1 | 13 | 10 | 10 | S1 | 10 |
| 358 | 0.074561 | A_count_valid | 374 | 376 | A1 | 64 | 16 | 18 | S1 | 20 |
| 272 | 0.096491 | A_count_valid | 294 | 294 | A1 | 140 | 22 | 22 | S1 | 30 |
| 152 | 0.087719 | A_count_valid | 164 | 180 | A1 | 264 | 12 | 28 | S1 | 50 |
| 455 | 0.002193 | B_min_denominator | 456 | 455 | A1 | 0 | 1 | 0 | S1 | 0 |
| 446 | 0.010965 | B_min_denominator | 446 | 451 | A1 | 5 | 0 | 5 | S1 | 5 |
| 423 | 0.04386 | B_min_denominator | 433 | 433 | A1 | 13 | 10 | 10 | S1 | 10 |
| 358 | 0.074561 | B_min_denominator | 374 | 376 | A1 | 64 | 16 | 18 | S1 | 20 |
| 272 | 0.096491 | B_min_denominator | 294 | 294 | A1 | 140 | 22 | 22 | S1 | 30 |
| 152 | 0.087719 | B_min_denominator | 164 | 180 | A1 | 264 | 12 | 28 | S1 | 50 |
| 456 | 0 | A_count_only | 456 | 456 | A2 | 0 | 0 | 0 | S1 | 0 |
| 446 | 0.010965 | A_count_only | 446 | 451 | A2 | 5 | 0 | 5 | S1 | 5 |
| 423 | 0.04386 | A_count_only | 433 | 433 | A2 | 13 | 10 | 10 | S1 | 10 |
| 358 | 0.074561 | A_count_only | 374 | 376 | A2 | 64 | 16 | 18 | S1 | 20 |
| 272 | 0.096491 | A_count_only | 294 | 294 | A2 | 140 | 22 | 22 | S1 | 30 |
| 152 | 0.087719 | A_count_only | 164 | 180 | A2 | 264 | 12 | 28 | S1 | 50 |
| 455 | 0.002193 | A_count_valid | 456 | 455 | A2 | 0 | 1 | 0 | S1 | 0 |
| 446 | 0.010965 | A_count_valid | 446 | 451 | A2 | 5 | 0 | 5 | S1 | 5 |
| 423 | 0.04386 | A_count_valid | 433 | 433 | A2 | 13 | 10 | 10 | S1 | 10 |
| 358 | 0.074561 | A_count_valid | 374 | 376 | A2 | 64 | 16 | 18 | S1 | 20 |
| 272 | 0.096491 | A_count_valid | 294 | 294 | A2 | 140 | 22 | 22 | S1 | 30 |
| 152 | 0.087719 | A_count_valid | 164 | 180 | A2 | 264 | 12 | 28 | S1 | 50 |
| 455 | 0.002193 | B_min_denominator | 456 | 455 | A2 | 0 | 1 | 0 | S1 | 0 |
| 446 | 0.010965 | B_min_denominator | 446 | 451 | A2 | 5 | 0 | 5 | S1 | 5 |
| 423 | 0.04386 | B_min_denominator | 433 | 433 | A2 | 13 | 10 | 10 | S1 | 10 |
| 358 | 0.074561 | B_min_denominator | 374 | 376 | A2 | 64 | 16 | 18 | S1 | 20 |
| 272 | 0.096491 | B_min_denominator | 294 | 294 | A2 | 140 | 22 | 22 | S1 | 30 |
| 152 | 0.087719 | B_min_denominator | 164 | 180 | A2 | 264 | 12 | 28 | S1 | 50 |


## D. External Data and Sensitivity


### 20. B1核心人口特徵


| period | feature | valid_N | NA_N | observed_zero_N | readiness |
| --- | --- | --- | --- | --- | --- |
| Pooled | population_density | 456 | 0 | 0 | Ready with explicit assumptions |
| Pooled | elderly_ratio | 456 | 0 | 0 | Ready with explicit assumptions |
| Pooled | children_ratio | 456 | 0 | 0 | Ready with explicit assumptions |
| 2024 | population_density | 456 | 0 | 0 | Ready with explicit assumptions |
| 2024 | elderly_ratio | 456 | 0 | 0 | Ready with explicit assumptions |
| 2024 | children_ratio | 456 | 0 | 0 | Ready with explicit assumptions |
| 2025 | population_density | 456 | 0 | 0 | Ready with explicit assumptions |
| 2025 | elderly_ratio | 456 | 0 | 0 | Ready with explicit assumptions |
| 2025 | children_ratio | 456 | 0 | 0 | Ready with explicit assumptions |


設籍人口／年齡結構不是實住人口、事故當事人住地或交通暴露；龍福／幸福旗標保留。B1不投入主要A分群。

### 21. B2辨識品質及限制


| period | feature | valid_N | NA_N | observed_zero_N | readiness |
| --- | --- | --- | --- | --- | --- |
| Pooled | residential_observed_share | 456 | 0 | 41 | Partially ready |
| Pooled | commercial_observed_share | 456 | 0 | 137 | Partially ready |
| Pooled | industrial_observed_share | 456 | 0 | 424 | Partially ready |
| Pooled | educational_observed_share | 456 | 0 | 219 | Partially ready |
| Pooled | park_green_observed_share | 456 | 0 | 82 | Partially ready |
| 2024 | residential_observed_share | 456 | 0 | 41 | Partially ready |
| 2024 | commercial_observed_share | 456 | 0 | 137 | Partially ready |
| 2024 | industrial_observed_share | 456 | 0 | 424 | Partially ready |
| 2024 | educational_observed_share | 456 | 0 | 219 | Partially ready |
| 2024 | park_green_observed_share | 456 | 0 | 82 | Partially ready |
| 2025 | residential_observed_share | 456 | 0 | 41 | Partially ready |
| 2025 | commercial_observed_share | 456 | 0 | 137 | Partially ready |
| 2025 | industrial_observed_share | 456 | 0 | 424 | Partially ready |
| 2025 | educational_observed_share | 456 | 0 | 219 | Partially ready |
| 2025 | park_green_observed_share | 456 | 0 | 82 | Partially ready |


| feature | valid_N | NA_N | zero_N | min | P25 | median | mean | P75 | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| identified_zoning_coverage_share | 456 | 0 | 1 | 0 | 0.693985 | 0.762294 | 0.755947 | 0.843513 | 0.993972 |
| uncertain_union_share | 456 | 0 | 0 | 0.006028 | 0.156487 | 0.237706 | 0.244053 | 0.306015 | 1 |
| residential_conditional_lower_bound | 456 | 0 | 41 | 0 | 0.130775 | 0.303364 | 0.306901 | 0.460769 | 0.92807 |
| residential_conditional_upper_bound | 456 | 0 | 0 | 0.019869 | 0.337115 | 0.566404 | 0.550954 | 0.741079 | 1 |
| commercial_conditional_lower_bound | 456 | 0 | 137 | 0 | 0 | 0.040421 | 0.100621 | 0.142792 | 0.693845 |
| commercial_conditional_upper_bound | 456 | 0 | 0 | 0.006028 | 0.179902 | 0.319617 | 0.344674 | 0.466936 | 1 |
| industrial_conditional_lower_bound | 456 | 0 | 424 | 0 | 0 | 0 | 0.011862 | 0 | 0.447537 |
| industrial_conditional_upper_bound | 456 | 0 | 0 | 0.006028 | 0.165791 | 0.247037 | 0.255915 | 0.313792 | 1 |
| educational_conditional_lower_bound | 456 | 0 | 219 | 0 | 0 | 0.002102 | 0.058926 | 0.090437 | 0.584436 |
| educational_conditional_upper_bound | 456 | 0 | 0 | 0.006028 | 0.19965 | 0.283825 | 0.302979 | 0.384393 | 1 |
| park_green_conditional_lower_bound | 456 | 0 | 82 | 0 | 0.003238 | 0.01778 | 0.053241 | 0.049708 | 0.618745 |
| park_green_conditional_upper_bound | 456 | 0 | 0 | 0.009554 | 0.214629 | 0.289237 | 0.297294 | 0.346713 | 1 |


I/A可靠辨識、Q/A不確定，固定快照非年度獨立觀測；湖田I=0，observed0不能當完整分區不存在。上下界為工作分類與未知面積下的條件式範圍，不是統計信賴區間；不補中點、不正規化、不設正式品質排除門檻，補充外部比較須同報I/A與Q/A。

### 22. B3七項候選與時點


| period | feature | valid_N | NA_N | observed_zero_N | role | readiness | temporal_reference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pooled | osm_road_density | 456 | 0 | 0 | priority_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| Pooled | osm_major_road_ratio | 456 | 0 | 238 | priority_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| Pooled | observed_signal_location_density | 456 | 0 | 27 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| Pooled | crosswalk_area_ratio | 456 | 0 | 0 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| Pooled | median_annotated_road_width | 453 | 3 | 0 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| Pooled | mrt_entrance_buffer_500m_ratio | 456 | 0 | 108 | supplementary_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| Pooled | mrt_entrance_density | 456 | 0 | 318 | supplementary_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | osm_road_density | 456 | 0 | 0 | priority_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | osm_major_road_ratio | 456 | 0 | 238 | priority_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | observed_signal_location_density | 456 | 0 | 27 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | crosswalk_area_ratio | 456 | 0 | 0 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | median_annotated_road_width | 453 | 3 | 0 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | mrt_entrance_buffer_500m_ratio | 456 | 0 | 108 | supplementary_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2024 | mrt_entrance_density | 456 | 0 | 318 | supplementary_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | osm_road_density | 456 | 0 | 0 | priority_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | osm_major_road_ratio | 456 | 0 | 238 | priority_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | observed_signal_location_density | 456 | 0 | 27 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | crosswalk_area_ratio | 456 | 0 | 0 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | median_annotated_road_width | 453 | 3 | 0 | supplementary_external | Partially ready | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | mrt_entrance_buffer_500m_ratio | 456 | 0 | 108 | supplementary_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |
| 2025 | mrt_entrance_density | 456 | 0 | 318 | supplementary_external | Ready with explicit assumptions | {"b3": "mixed static transport snapshots: OSM2025, signal filename2023/date uncertified, crossings2024 packaging, planned width2023 resource, MRT2026"} |


共同固定里面積／里框架；道路線表示不是VKT／流量，號誌位置非完整實體路口、行穿圖非完整設施普查、路寬為計畫標註。MRT2026只能作當期補充，不能作2024–2025事故前環境；完整定義、空間口徑與限制見external_readiness及feature_dictionary。

### 23. C九項負擔與輔助／敏感度


| feature | definition | unit | numerator | denominator | missing_policy |
| --- | --- | --- | --- | --- | --- |
| observed_accident_count | 成功歸里之觀測事故數，非完整真實事故總數 | accident | observed_accident_count | not applicable: count | 無觀測配對事故為0; preserve exact nullable source values, no imputation |
| injuries_observed_sum | 主要原有效值口徑；受傷人數；已知有效值加總，部分缺失非完整總數 | person | injuries_observed_sum | not a fraction; valid N: injuries_valid_accident_count | 無觀測事故=0（空集合）；有事故但全缺失=NA; preserve exact nullable source values, no imputation |
| fatalities_source_observed_sum | 主要原有效值口徑；原死亡欄人數，時間窗未認證，不稱24h；已知有效值加總，部分缺失非完整總數 | person | fatalities_source_observed_sum | not a fraction; valid N: fatalities_source_valid_accident_count | 無觀測事故=0（空集合）；有事故但全缺失=NA; preserve exact nullable source values, no imputation |
| fatalities_2_30d_observed_sum | 主要原有效值口徑；2–30日死亡欄，獨立保存、不與原死亡相加；已知有效值加總，部分缺失非完整總數 | person | fatalities_2_30d_observed_sum | not a fraction; valid N: fatalities_2_30d_valid_accident_count | 無觀測事故=0（空集合）；有事故但全缺失=NA; preserve exact nullable source values, no imputation |
| mean_injuries_per_accident | 有效受傷人數和／受傷欄有效事故數 | person / valid accident | injuries_observed_sum | injuries_valid_accident_count | 受傷欄有效分母0則NA; preserve exact nullable source values, no imputation |
| source_positive_fatality_ratio | 原死亡欄有效且>0事故數／原死亡欄有效事故數，非已認證死亡事故率 | fraction | fatalities_source_positive_accident_count | fatalities_source_valid_accident_count | 原死亡欄有效分母0則NA; preserve exact nullable source values, no imputation |
| observed_accidents_per_fixed_km2 | 觀測事故數／固定面積；年度為當年、pooled為兩年累計 | accident / km² / observation period | observed_accident_count | fixed_village_area_km2 | 不補值；依欄定義保留NA; preserve exact nullable source values, no imputation |
| mean_annual_observed_accidents_per_fixed_km2 | 觀測事故數／（固定面積×期間年數），pooled平均每年 | accident / km² / year | observed_accident_count | fixed_village_area_km2 × period_years | 不補值；依欄定義保留NA; preserve exact nullable source values, no imputation |
| historical_mean_annual_accidents_per_km2 | 觀測事故數／歷史面積年總和；pooled為面積年加權平均年度密度，不是累計密度 | accident / km² / year | observed_accident_count | historical_area_time_km2_year | S0/S1不適用為NA; preserve exact nullable source values, no imputation |


| specification | feature | valid_N | NA_N | observed_zero_N | structurally_not_applicable |
| --- | --- | --- | --- | --- | --- |
| S0 | observed_accident_count | 456 | 0 | 0 | 否 |
| S0 | injuries_observed_sum | 456 | 0 | 0 | 否 |
| S0 | fatalities_source_observed_sum | 456 | 0 | 362 | 否 |
| S0 | fatalities_2_30d_observed_sum | 456 | 0 | 449 | 否 |
| S0 | mean_injuries_per_accident | 456 | 0 | 0 | 否 |
| S0 | source_positive_fatality_ratio | 456 | 0 | 362 | 否 |
| S0 | observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S0 | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S0 | historical_mean_annual_accidents_per_km2 | 0 | 456 | 0 | 是 |
| S1 | observed_accident_count | 456 | 0 | 0 | 否 |
| S1 | injuries_observed_sum | 456 | 0 | 0 | 否 |
| S1 | fatalities_source_observed_sum | 456 | 0 | 361 | 否 |
| S1 | fatalities_2_30d_observed_sum | 456 | 0 | 449 | 否 |
| S1 | mean_injuries_per_accident | 456 | 0 | 0 | 否 |
| S1 | source_positive_fatality_ratio | 456 | 0 | 361 | 否 |
| S1 | observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S1 | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S1 | historical_mean_annual_accidents_per_km2 | 0 | 456 | 0 | 是 |
| S2 | observed_accident_count | 456 | 0 | 0 | 否 |
| S2 | injuries_observed_sum | 456 | 0 | 0 | 否 |
| S2 | fatalities_source_observed_sum | 456 | 0 | 359 | 否 |
| S2 | fatalities_2_30d_observed_sum | 456 | 0 | 449 | 否 |
| S2 | mean_injuries_per_accident | 456 | 0 | 0 | 否 |
| S2 | source_positive_fatality_ratio | 456 | 0 | 359 | 否 |
| S2 | observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S2 | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S2 | historical_mean_annual_accidents_per_km2 | 456 | 0 | 0 | 否 |
| S3 | observed_accident_count | 456 | 0 | 0 | 否 |
| S3 | injuries_observed_sum | 456 | 0 | 0 | 否 |
| S3 | fatalities_source_observed_sum | 456 | 0 | 358 | 否 |
| S3 | fatalities_2_30d_observed_sum | 456 | 0 | 449 | 否 |
| S3 | mean_injuries_per_accident | 456 | 0 | 0 | 否 |
| S3 | source_positive_fatality_ratio | 456 | 0 | 358 | 否 |
| S3 | observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S3 | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0 | 0 | 否 |
| S3 | historical_mean_annual_accidents_per_km2 | 456 | 0 | 0 | 否 |


傷亡有效分母／missing／coverage、all_missing／partial_missing及R20全部648列見C_denominators_quality_R20；它們不是新增主要負擔變數。固定累計密度與平均年度密度分開，歷史用面積年；S0/S1歷史密度NA為不適用。原死亡欄不認證24小時口徑，兩死亡數不合計。R20維持上游政策：主口徑保留、另存排除明確True且保留未知的敏感度。C不入A分群。

### 24. S0–S3差異


| any_missing_N | any_zero_denominator_N | candidate_N | complete_N | feature_set | period | specification |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 456 | 456 | A1 | Pooled | S0 |
| 0 | 0 | 456 | 456 | A2 | Pooled | S0 |
| 0 | 0 | 456 | 456 | A1 | 2024 | S0 |
| 0 | 0 | 456 | 456 | A2 | 2024 | S0 |
| 1 | 1 | 456 | 455 | A1 | 2025 | S0 |
| 1 | 1 | 456 | 455 | A2 | 2025 | S0 |
| 0 | 0 | 456 | 456 | A1 | Pooled | S1 |
| 0 | 0 | 456 | 456 | A2 | Pooled | S1 |
| 0 | 0 | 456 | 456 | A1 | 2024 | S1 |
| 0 | 0 | 456 | 456 | A2 | 2024 | S1 |
| 1 | 1 | 456 | 455 | A1 | 2025 | S1 |
| 1 | 1 | 456 | 455 | A2 | 2025 | S1 |
| 0 | 0 | 456 | 456 | A1 | Pooled | S2 |
| 0 | 0 | 456 | 456 | A2 | Pooled | S2 |
| 0 | 0 | 456 | 456 | A1 | 2024 | S2 |
| 0 | 0 | 456 | 456 | A2 | 2024 | S2 |
| 1 | 1 | 456 | 455 | A1 | 2025 | S2 |
| 1 | 1 | 456 | 455 | A2 | 2025 | S2 |
| 0 | 0 | 456 | 456 | A1 | Pooled | S3 |
| 0 | 0 | 456 | 456 | A2 | Pooled | S3 |
| 0 | 0 | 456 | 456 | A1 | 2024 | S3 |
| 0 | 0 | 456 | 456 | A2 | 2024 | S3 |
| 1 | 1 | 456 | 455 | A1 | 2025 | S3 |
| 1 | 1 | 456 | 455 | A2 | 2025 | S3 |


| S0_only | alternative_only | both | changed_N | comparison | definition | feature_set | neither | period | threshold |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 456 | 0 | S0 vs S1 | B_min_denominator | A1 | 0 | Pooled | 0 |
| 0 | 0 | 453 | 0 | S0 vs S1 | B_min_denominator | A1 | 3 | Pooled | 5 |
| 0 | 0 | 450 | 0 | S0 vs S1 | B_min_denominator | A1 | 6 | Pooled | 10 |
| 0 | 0 | 434 | 0 | S0 vs S1 | B_min_denominator | A1 | 22 | Pooled | 20 |
| 0 | 2 | 404 | 2 | S0 vs S1 | B_min_denominator | A1 | 50 | Pooled | 30 |
| 0 | 2 | 333 | 2 | S0 vs S1 | B_min_denominator | A1 | 121 | Pooled | 50 |
| 0 | 0 | 456 | 0 | S0 vs S2 | B_min_denominator | A1 | 0 | Pooled | 0 |
| 0 | 1 | 453 | 1 | S0 vs S2 | B_min_denominator | A1 | 2 | Pooled | 5 |
| 0 | 0 | 450 | 0 | S0 vs S2 | B_min_denominator | A1 | 6 | Pooled | 10 |
| 3 | 0 | 431 | 3 | S0 vs S2 | B_min_denominator | A1 | 22 | Pooled | 20 |
| 2 | 0 | 402 | 2 | S0 vs S2 | B_min_denominator | A1 | 52 | Pooled | 30 |
| 6 | 4 | 327 | 10 | S0 vs S2 | B_min_denominator | A1 | 119 | Pooled | 50 |
| 0 | 0 | 456 | 0 | S0 vs S3 | B_min_denominator | A1 | 0 | Pooled | 0 |
| 0 | 1 | 453 | 1 | S0 vs S3 | B_min_denominator | A1 | 2 | Pooled | 5 |
| 0 | 0 | 450 | 0 | S0 vs S3 | B_min_denominator | A1 | 6 | Pooled | 10 |
| 3 | 0 | 431 | 3 | S0 vs S3 | B_min_denominator | A1 | 22 | Pooled | 20 |
| 2 | 2 | 402 | 4 | S0 vs S3 | B_min_denominator | A1 | 50 | Pooled | 30 |
| 4 | 5 | 329 | 9 | S0 vs S3 | B_min_denominator | A1 | 118 | Pooled | 50 |


事故數與非零里見第6–7節，完整分母及門檻表覆蓋四規格；S0/S1固定地理主／必要敏感度，S2/S3歷史配對補充敏感度。B仍固定456里，歷史配對不等於取得歷史環境；沒有分群穩健性模型。

## E. Analytical Design and Research Implications


### 25. Pooled與跨年兩條路線


Route A：2024–2025 S0 Pooled描述性分群，可依pooled EDA規劃候選與前處理，但非樣本外預測。Route B：2024選規格／擬合、2025固定套用作時間外穩定性。外部B及負擔C不入主要事故分群。本次兩者都未擬合。

### 26. 時間隔離與防洩漏


Route B的資料驅動特徵、低樣本／平滑政策、缺失參數、Scaler、PCA、群數／超參數及中心只可用2024；2025可做完整性與資格診斷，不能把本次2025或pooled觀察回饋規格選擇再宣稱完全時間外驗證。前期與本次已看兩年，2025不是從未接觸的測試集；後續須揭露接觸與研究者決策，Route A選擇不能自動當Route B預先指定規則。

### 27. 實際圖表及主要觀察


![完整有效候選：合併／2024均456、2025為455，未刪零事故里。](../finding/assets/taipei_analytical_dataset_audit/01_complete_samples.png)

完整有效候選：合併／2024均456、2025為455，未刪零事故里。


![有效分母分布：各特徵分母雖近似但來源缺失不同；P5–P95為分布範圍。](../finding/assets/taipei_analytical_dataset_audit/02_denominator_distribution.png)

有效分母分布：各特徵分母雖近似但來源缺失不同；P5–P95為分布範圍。


![事故門檻與里涵蓋下降；事故數與有效比例資格分開。](../finding/assets/taipei_analytical_dataset_audit/03_count_retention.png)

事故門檻與里涵蓋下降；事故數與有效比例資格分開。


![事故數與最小分母資格比較；重疊不表示特徵組研究意義相同。](../finding/assets/taipei_analytical_dataset_audit/04_count_vs_denominator.png)

事故數與最小分母資格比較；重疊不表示特徵組研究意義相同。


![門檻提高對各行政區影響不同；區內候選里為分母。](../finding/assets/taipei_analytical_dataset_audit/05_district_retention.png)

門檻提高對各行政區影響不同；區內候選里為分母。


![年度資格變動，四類合計456，不預設同一分析樣本。](../finding/assets/taipei_analytical_dataset_audit/06_year_eligibility.png)

年度資格變動，四類合計456，不預設同一分析樣本。


![有效且零值與NA分開；零值不等於現實不存在。](../finding/assets/taipei_analytical_dataset_audit/07_missingness_zeros.png)

有效且零值與NA分開；零值不等於現實不存在。


圖採既有Microsoft JhengHei字型，已檢閱七圖並將圖例移到圖外，避免遮住數值／資料。未製作相關矩陣、PCA、地圖或正式分群圖。

### 28. 候選Finding判斷


沒有新增正式Research Finding。版本、鍵、契約屬data validation；里／事故涵蓋與年度變動屬sample diagnostic；分母／pooled／時間隔離屬methodological evidence。可供學生審查的候選方法觀察：低樣本政策可能改變地理／環境涵蓋，里層級保留損失高於事故保留損失；證據見第16–19節。這不是都市環境造成事故型態的正式發現。

### 29. 未決政策


最終A1或A2、嚴格路口是否替代、正式分群樣本、低分母門檻／平滑、缺失處理、變數權重、尺度轉換、PCA、演算法及群數皆未定。不能因門檻能得到理想外部差異而選擇；B2補充定位與低樣本處理分別按後續Unit審查。

### 30. Unit3.2優先問題


看A1/A2主要候選的單變量分布、觀測零／邊界／低分母；連同有效分母與資料定義，避免把比例表面差異當精確度一致。詳細空間留3.4、正式低樣本政策留3.5。本次不執行3.2。

## F. Deliverables and Acceptance


### 31. Notebook執行


| run | status | fresh_kernel | kernel | code_cells | PNG_outputs | completed_at_utc |
| --- | --- | --- | --- | --- | --- | --- |
| primary | passed | 是 | dssi-urban-crash | 19 | 7 | 2026-11-29T15:17:26.251519+00:00 |
| independent_verification | passed | 是 | dssi-urban-crash | 20 | 7 | 2026-11-29T15:18:05.796920+00:00 |


正式Notebook19 code cells順序完整執行、7個PNG輸出、無error；第二副本多一個獨立oracle儲存格，因此20 cells。最終圖例修訂後重新完成上述兩次執行，輸出與最終程式一致。

### 32. 獨立乾淨kernel重現


24份完整診斷表逐值重現一致，JSON數值結果SHA `14a5e2a99e1a6c436665c00c1095cd098da1aa98573fee6e3ff2bc74044eaedb`。另用獨立NumPy布林計算核對12骨架及全部432種資格／事故保留數；未共用前一kernel記憶體。Notebook bytes不要求相同。驗證副本／執行與復核紀錄留ignored temp。

### 33. 新增及修改檔案


| 檔案 | 狀態 | bytes | SHA256 |
| --- | --- | --- | --- |
| finding/taipei_analytical_dataset_audit.ipynb | 新增 | 1132826 | 0ae8afb2a3dc248d0b5eeea4fb417cce9033a4a99b5069e40a942ae07993aaad |
| finding/taipei_analytical_dataset_audit_support.py | 新增 | 36709 | bf44251d292b54dcbcf462c481b556a9b9eb7741fdf0b1e294a80eaac215a1d9 |
| finding/assets/taipei_analytical_dataset_audit/audit_tables.json | 新增 | 5694738 | 14a5e2a99e1a6c436665c00c1095cd098da1aa98573fee6e3ff2bc74044eaedb |
| finding/assets/taipei_analytical_dataset_audit/01_complete_samples.png | 新增 | 48315 | 030a91e81ac355ea79a03cd7639b393f86c1d70d0b99f1a54544e20458803e34 |
| finding/assets/taipei_analytical_dataset_audit/02_denominator_distribution.png | 新增 | 93116 | 42279260e9873552c36b0d010e67de763d08f5582c22ce52614663a5f723f7b9 |
| finding/assets/taipei_analytical_dataset_audit/03_count_retention.png | 新增 | 107699 | a5dee892f250d19ec7155e2d3c0f812c06ede270b38fcc5497276905480b26b1 |
| finding/assets/taipei_analytical_dataset_audit/04_count_vs_denominator.png | 新增 | 113539 | d353202b23617ab29cd72f6e5455a0b81d92cc5cf0aba6795c6754347c23e0c4 |
| finding/assets/taipei_analytical_dataset_audit/05_district_retention.png | 新增 | 169855 | c7427d51a5be92cd6ac8b80d7bfebd71bdffda25c8ba1dd5269f0584c7b4e7c1 |
| finding/assets/taipei_analytical_dataset_audit/06_year_eligibility.png | 新增 | 61619 | 230ed1b31c03c2821594c6fb5a17392cae747b96ab7c9785b5a8432f5e60aa98 |
| finding/assets/taipei_analytical_dataset_audit/07_missingness_zeros.png | 新增 | 85792 | 7ebd5a78c2866d6292a416a1866feb1852c2a1a035d0bc2775cad94d4a8c12cd |
| PROJECT.md | 修改 | 257332 | cf65e84a521c533137ecb8ea0c8a002aea81626b900e8f476df69e0baee0ffb9 |


另新增本Completion Report；本文自身大小／SHA另由ignored temp final_audit.json記錄，避免自我hash循環。共11個新增正式檔案＋PROJECT修改；沒有新Final CSV／標籤／模型。

### 34. PROJECT更新


更新學生回報Chapter2 Push、實際本機基準、Chapter3／3.1狀態與分工、Mode A五輸入、主要診斷及Route A/B；保留歷史與共同作者，新增本次待提交貢獻列，保留教師／團隊／跨機器與歷史證據授權待辦。

### 35. Chapter0–2保護


所有寫入限新Notebook／helper／診斷資產／本報告、ignored temp及授權PROJECT更新。原始資料未寫入；未執行舊Notebook／GIS。原有非raw檔案以前後SHA核對（PROJECT除外），tracked差異僅PROJECT；未聲稱本次重新驗證全部原始資料或113項來源。五正式輸出在Notebook結尾再次核對原SHA。

### 36. Git最終狀態


main／HEAD維持931377e；tracked修改僅PROJECT，新增本Unit11正式檔案，staged空。未fetch／pull／stage／commit／push／reset或修改Git／LFS／ignore／attributes。PROJECT起始本機CRLF、HEAD為LF，僅該授權更新文件存回HEAD既有LF，避免整份行尾差異；其他固定檔案未正規化。完整唯讀最終稽核另存ignored temp/final_audit.json。建議學生審查後自行提交訊息：「完成 Unit 3.1 分析資料與研究樣本稽核」。

### 37. 未解研究／交付限制


事故候選唯一ID／datum／死亡時間窗與R20、固定地理／歷史適用、B1人口存量跳動、B2不完整工作分類與CRS假設、B3混合時點／非流量／非完整普查、低分母、同里跨年相依及研究者已接觸2025等限制保留。歷史Unit1.3–1.5證據包散布權、教師對交付模式的要求、Mode B原件存取及跨機器／LFS重現仍待處理，Push不解除。

### 38. 實際貢獻與人工驗收


本次Codex協助編寫、執行與技術核對。三位共同作者與預定職務保留，沒有將任何成員的審查、授權或交付標記完成。本次工作尚未commit，Key Contributions標記待提交；由實際成員執行／修改／驗收後據實補錄。

### 39. Acceptance Criteria逐項確認


| 項次 | 驗收條件 | 本地結果 | 界線 |
| --- | --- | --- | --- |
| 1 | 已閱讀並遵循適用教師規範 | 通過 | 見上述實際輸出／保護紀錄 |
| 2 | Git起始狀態及基準已核對 | 通過 | 見上述實際輸出／保護紀錄 |
| 3 | 五正式輸入SHA一致 | 通過 | 見上述實際輸出／保護紀錄 |
| 4 | Annual／Pooled骨架正確 | 通過 | 見上述實際輸出／保護紀錄 |
| 5 | S0–S3分開 | 通過 | 見上述實際輸出／保護紀錄 |
| 6 | A1／A2定義完整 | 通過 | 見上述實際輸出／保護紀錄 |
| 7 | 計數／missing／coverage／ratio契約通過 | 通過 | 見上述實際輸出／保護紀錄 |
| 8 | 觀測事故與有效分母分開 | 通過 | 見上述實際輸出／保護紀錄 |
| 9 | 有效分母統計完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 10 | 缺失與觀測零診斷完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 11 | 特殊里正常保留 | 通過 | 見上述實際輸出／保護紀錄 |
| 12 | 全部候選門檻比較完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 13 | 行政區與事故保留比較完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 14 | 樣本選擇後果診斷完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 15 | 跨年度資格完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 16 | B1／B2／B3／C角色辨識完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 17 | 時間隔離及接觸揭露完成 | 通過 | 見上述實際輸出／保護紀錄 |
| 18 | 表圖由實際資料產生 | 通過 | 見上述實際輸出／保護紀錄 |
| 19 | Notebook完整執行且主要數值重現 | 通過 | 不是人工／教師驗收 |
| 20 | PROJECT更新完成 | 通過 | 不是人工／教師驗收 |
| 21 | 既有Chapter0–2未修改（PROJECT授權更新除外） | 通過 | 見上述實際輸出／保護紀錄 |
| 22 | 未選正式分群規格或門檻 | 通過 | 見上述實際輸出／保護紀錄 |
| 23 | 未訓練模型 | 通過 | 見上述實際輸出／保護紀錄 |
| 24 | 未作Git寫入 | 通過 | 見上述實際輸出／保護紀錄 |
| 25 | 具進入3.2本地技術條件 | 通過 | 不是人工／教師驗收 |


### 40. Unit3.2條件與停止點


具備進入Unit3.2的本地技術條件；仍等待學生審閱本Report及DA／DE／PM人工確認。沒有選正式樣本或政策，也未開始Unit3.2。
