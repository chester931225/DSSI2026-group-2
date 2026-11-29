# Unit 3.5 — Low-Count & Proportion Estimation Completion Report

2026-11-30｜Mode A 加 Unit 3.4 固定地理｜本地技術完成，等待學生審查。

[正式 Notebook](../finding/taipei_low_count_proportion_estimation.ipynb) · [統計表](../finding/assets/taipei_low_count_proportion_estimation/proportion_estimation_tables.json) · [候選比例](../finding/assets/taipei_low_count_proportion_estimation/candidate_proportion_estimates.csv.gz) · [先驗參數](../finding/assets/taipei_low_count_proportion_estimation/candidate_prior_parameters.json) · [專案紀錄](../PROJECT.md)

## A. Execution Context

### 1. 執行摘要

臺北市固定 456 里、S0 合併期 44,212 起。完成十項比例 Wilson、固定平滑、EB、邏輯、計數拆分、模擬、地理與凍結年度比較。區塊相容方案的里等權 Brier 較原比例低，A 有 10/10 特徵，B 有 10/10 特徵。資料及方法候選供 D 原版後續分析。

### 2. 教師規範、skills 與模板

依 AGENTS.md、README.md、FINDING-RULES.md 及 PROJECT.md，沿用 stat-analysis 與 maintain-project-context，依 prediction-model 的訓練隔離及 simulation-runner 的 DGP 規範。採學生指定單一正式統計 Notebook，保留 Background、作者、日期、套件、正式資料前十列、數值摘要及實際輸出，驗證與模擬分段。

### 3. 團隊分工及實際貢獻

預定 DA 詹明翰負責估計、模型、驗證與解讀，DE 謝子詮協助契約，PM 曾翊涵負責規範與審查。三人為共同作者。Codex 協助編寫、運算及獨立技術驗證。學生個別實際貢獻待確認。

### 4. Git 起始狀態

分支 `main`，HEAD 與快取 origin/main 為 `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`。Chapter 2 `931377e` 在歷史，3.1／3.2 包含於目前 HEAD。3.3／3.4 已通過報告層級技術審查，本機工作區留待提交；初始為 1 個已追蹤改動、43 個既有未追蹤檔與空暫存區。Chapter 0–2 已 Push 為學生提供，無即時遠端驗證。

### 5. 固定版本核對

Analysis-ready validator、既有 SHA-256 與 schema／Registry／nullable／`__MISSING__` 契約全部核對通過。以下包括地理來源輸入及固定邊的版本。

| 輸入 | 固定 SHA-256 |
| --- | --- |
| data/processed/taipei_final_analytical_annual.csv | `b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6` |
| data/processed/taipei_final_analytical_pooled.csv | `ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2` |
| data/processed/taipei_final_analytical_annual_schema.json | `06c3979a676d6124a4fa2db8d7e0cea8129ccec1211947d15750408ee952d8ca` |
| data/processed/taipei_final_analytical_pooled_schema.json | `471c04ca171adc5d49e2a2647460b9d3e896acb1a5088ccccb86bfe5ea95227e` |
| data/processed/taipei_feature_registry.json | `57c36e5572be721de86dabe992be2a0e0828893bab493c6ae104884cd062309c` |
| finding/taipei_analytical_dataset_audit.ipynb | `0ae8afb2a3dc248d0b5eeea4fb417cce9033a4a99b5069e40a942ae07993aaad` |
| finding/taipei_analytical_dataset_audit_support.py | `bf44251d292b54dcbcf462c481b556a9b9eb7741fdf0b1e294a80eaac215a1d9` |
| finding/assets/taipei_analytical_dataset_audit/audit_tables.json | `14a5e2a99e1a6c436665c00c1095cd098da1aa98573fee6e3ff2bc74044eaedb` |
| finding/taipei_univariate_distribution_analysis.ipynb | `a30117809094b2e03209fe834a08b21f30d5c60edf0ddf7be9969162a635ff22` |
| finding/taipei_univariate_distribution_support.py | `b4b3dfd0d8407427183f88b8d0008d02c28d60169c87c1d626138bde5f627f71` |
| finding/assets/taipei_univariate_distribution_analysis/distribution_tables.json | `c31f8dd0cd57362032ca1ca0663bdcfb697dc58152339d43c8453c91a592f225` |
| finding/taipei_feature_dependence_analysis.ipynb | `42f9cc803ef8d733070b95d7f29abe6b2524d5f19592cb777d9d186bcbda75fd` |
| finding/taipei_feature_dependence_support.py | `daafeae3c46621a18dfb11661e0d244ba2225c55d8414ae4ff93c9bf72a66319` |
| finding/assets/taipei_feature_dependence_analysis/dependence_tables.json | `97045714928036a165ccf3bee60e6e627dafed403c6c3be746759e5f60f41dd4` |
| finding/taipei_spatial_heterogeneity_analysis.ipynb | `18cee91349a2a956f235368030f04266be1d106139b9d14d385cb9cd04c3bdda` |
| finding/taipei_spatial_heterogeneity_support.py | `1158f77290f3306043a5fdac017ee4e16746462779789b537f3d95f830383141` |
| finding/taipei_spatial_heterogeneity_plots.py | `d00358caadbce2b62cee5baf36e8329f15d48e48131e928a6bb394615a96c312` |
| finding/assets/taipei_spatial_heterogeneity_analysis/spatial_tables.json | `1823bddf9ef96e38cd98bd5461434750a6b63622ccbbaa5cd87de1fa602a8825` |
| finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json | `67423c50a985ab476ae11331f46ffe21a7c468ee7788c0d6c55fef9dacbbf927` |
| data/raw/G97_A_CAVLGE_P.shp | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| data/raw/G97_A_CAVLGE_P.shx | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| data/raw/G97_A_CAVLGE_P.dbf | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| data/raw/G97_A_CAVLGE_P.prj | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| data/raw/G97_A_CAVLGE_P.cpg | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| data/processed/taipei_village_base.csv | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| data/processed/village_crosswalk.csv | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |

## B. Raw Proportion and Uncertainty

### 6. 分析樣本及 Route A／B

A 以 S0 Pooled 主診斷，S1 必要、S2/S3 補充，各 Pooled 規格保留自身擬合。B 的方法和先驗僅用 2024，2025 的觀測計數供固定先驗應用。

| 規格 | 期間 | 骨架里數 | 觀測起 | 十特徵最少有效里 |
| --- | --- | --- | --- | --- |
| S0 | Pooled | 456 | 44212 | 456 |
| S1 | Pooled | 456 | 45083 | 456 |
| S2 | Pooled | 456 | 44233 | 456 |
| S3 | Pooled | 456 | 45080 | 456 |
| S0 | 2024 | 456 | 21920 | 456 |
| S0 | 2025 | 456 | 22292 | 455 |

### 7. 十項事故比例契約

確認非負整數、分子不超過有效分母、有效分母加缺失等於觀測事故數、分子加不符合數等於分母。原比例逐值驗證，零分母維持 NA。

| 特徵 | 分子 | 有效分母 |
| --- | --- | --- |
| morning_peak_ratio | morning_peak_numerator | morning_peak_denominator |
| evening_peak_ratio | evening_peak_numerator | evening_peak_denominator |
| late_night_ratio | late_night_numerator | late_night_denominator |
| weekend_ratio | weekend_numerator | weekend_denominator |
| intersection_ratio | intersection_numerator | intersection_denominator |
| rear_end_ratio | rear_end_numerator | rear_end_denominator |
| side_collision_ratio | side_collision_numerator | side_collision_denominator |
| pedestrian_collision_ratio | pedestrian_collision_numerator | pedestrian_collision_denominator |
| multi_injury_ratio | multi_injury_numerator | multi_injury_denominator |
| strict_intersection_ratio | strict_intersection_numerator | strict_intersection_denominator |

### 8. Raw proportion 不確定性

x/n 描述已觀測事故的有限期間構成。二項假設下 sqrt(p(1−p)/n) 為 plug-in 標準誤。0 或 1 可能令 plug-in 值為 0，Wilson 在這些邊界會保留寬度。潛在生成比例屬條件式模型；觀測完整性、時間與地理相依、缺失和配對誤差另有各自限制。

### 9. Wilson Score Interval 完整摘要

以標準常態 97.5% 分位數計算，逐列保證 0–1、端點順序及零分母缺失。下表為 S0 合併期。 [十項 Wilson 寬度及有效分母](../finding/assets/taipei_low_count_proportion_estimation/01-wilson.png)

| 特徵 | 有效里 | 平均寬（百分點） | 中位寬 | P95 寬 | 0 或 1 |
| --- | --- | --- | --- | --- | --- |
| 早尖峰 | 456 | 17.14 | 15.51 | 32.38 | 9 |
| 晚尖峰 | 456 | 16.81 | 15.56 | 31.43 | 9 |
| 深夜 | 456 | 14.08 | 12.21 | 27.38 | 22 |
| 週末 | 456 | 19.89 | 17.99 | 35.26 | 2 |
| 路口及附近 | 456 | 22.30 | 20.31 | 38.71 | 2 |
| 追撞 | 456 | 15.53 | 14.06 | 26.71 | 20 |
| 側撞 | 456 | 18.35 | 16.58 | 34.83 | 7 |
| 人車碰撞代理 | 456 | 14.95 | 13.25 | 29.81 | 13 |
| 多人受傷 | 456 | 21.04 | 19.28 | 36.64 | 3 |
| 嚴格路口 | 456 | 22.67 | 21.23 | 38.98 | 4 |

### 10. 各分母組區間寬度

完整表保存六樣本、十特徵、各分母組的平均、中位、P25／P75／P95 寬度及超過 10、20、30、50 個百分點的里數。同樣分母下不同觀測比例的寬度仍不同。下表為合併期路口。

| 有效分母 | 里數 | 中位寬（百分點） | P95 寬 | 寬 >20 百分點 |
| --- | --- | --- | --- | --- |
| 0 | 0 | NA | NA | 0 |
| 1–4 | 3 | 65.38 | 77.95 | 3 |
| 5–9 | 3 | 59.13 | 60.20 | 3 |
| 10–19 | 16 | 41.72 | 49.22 | 16 |
| 20–29 | 30 | 34.80 | 39.74 | 30 |
| 30–49 | 71 | 27.73 | 32.56 | 71 |
| 50–99 | 167 | 21.04 | 24.72 | 120 |
| 100+ | 166 | 15.52 | 18.44 | 0 |

### 11. 低分母行政里及極端比例

合併期三里及兩特徵如下。其他年度與規格可依候選檔的分母及里碼篩選，2025 公館里十項仍為零分母。 [低分母行政里的 Wilson 區間](../finding/assets/taipei_low_count_proportion_estimation/02-low-count.png)

| 里 | 特徵 | 分子／分母 | 95% Wilson |
| --- | --- | --- | --- |
| 群英里 | 路口及附近 | 4/4 | 51.01%–100.00% |
| 公館里 | 路口及附近 | 0/1 | 0.00%–79.35% |
| 平等里 | 路口及附近 | 1/4 | 4.56%–69.94% |
| 群英里 | 多人受傷 | 0/4 | 0.00%–48.99% |
| 公館里 | 多人受傷 | 1/1 | 20.65%–100.00% |
| 平等里 | 多人受傷 | 1/4 | 4.56%–69.94% |

### 12. 門檻精確度及地理代表性

A 依事故數與完整有效比例，B 依 A1／A2 最小有效分母，C 為單特徵分母診斷。比對 Unit 3.1 保留里數與事故數，以及 Unit 3.4 各 S0 口徑的實際行政里與面積。六樣本各門檻的 A1／A2 里碼集合相同。狀態表含 504 組候選、逐區、人口密度與 Wilson 寬度。 [地理涵蓋與 Wilson 區間寬度](../finding/assets/taipei_low_count_proportion_estimation/12-representation.png)

| 期間 | 門檻 | 里數 | 事故率 | 面積率 | 路口中位寬（百分點） |
| --- | --- | --- | --- | --- | --- |
| Pooled | 0 | 456 | 100.00% | 100.00% | 20.31 |
| Pooled | 5 | 453 | 99.98% | 96.91% | 20.27 |
| Pooled | 10 | 450 | 99.94% | 94.55% | 20.26 |
| Pooled | 20 | 434 | 99.38% | 91.07% | 20.07 |
| Pooled | 30 | 404 | 97.74% | 78.78% | 19.53 |
| Pooled | 50 | 333 | 91.30% | 51.53% | 18.20 |
| 2024 | 0 | 456 | 100.00% | 100.00% | 28.30 |
| 2024 | 5 | 445 | 99.87% | 93.97% | 28.25 |
| 2024 | 10 | 432 | 99.40% | 85.98% | 27.90 |
| 2024 | 20 | 374 | 95.58% | 59.53% | 26.52 |
| 2024 | 30 | 290 | 86.20% | 47.72% | 24.67 |
| 2024 | 50 | 160 | 63.20% | 32.75% | 21.26 |
| 2025 | 0 | 455 | 100.00% | 99.33% | 27.52 |
| 2025 | 5 | 451 | 99.96% | 94.67% | 27.42 |
| 2025 | 10 | 433 | 99.36% | 89.75% | 26.95 |
| 2025 | 20 | 373 | 95.45% | 69.22% | 25.65 |
| 2025 | 30 | 291 | 86.41% | 46.63% | 23.86 |
| 2025 | 50 | 175 | 66.07% | 34.10% | 21.71 |

## C. Smoothing and Empirical Bayes

### 13. Laplace 平滑

Beta(1,1) 後驗平均 (x+1)/(n+2)，向 0.5 收縮。合併期側撞平均絕對調整 1.19 個百分點。零分母維持 NA。 [固定先驗及各固定強度比較](../finding/assets/taipei_low_count_proportion_estimation/03-fixed-priors.png)

### 14. Jeffreys 平滑

Beta(0.5,0.5) 後驗平均 (x+0.5)/(n+1)。合併期側撞平均絕對調整 0.64 個百分點。兩種 0.5 中心先驗對罕見比例與互斥組合須另行評估。

### 15. Fixed-strength Shrinkage

研究候選 m=0、5、10、20、50、100，中心為各特徵事故分母加權 Σx/Σn。候選權重 n/(n+m) 與 m/(n+m)。m=0 為原比例，固定 m 是參考強度，行政里等權平均另存。

| 特徵 | A Pooled p₀ | B 2024 p₀ | A m=20 平均調整（百分點） |
| --- | --- | --- | --- |
| 早尖峰 | 14.95% | 14.86% | 1.29 |
| 晚尖峰 | 15.06% | 14.90% | 1.23 |
| 深夜 | 9.31% | 9.36% | 1.06 |
| 週末 | 21.99% | 22.21% | 1.32 |
| 路口及附近 | 60.86% | 60.75% | 2.59 |
| 追撞 | 14.44% | 13.89% | 1.50 |
| 側撞 | 19.76% | 20.14% | 1.82 |
| 人車碰撞代理 | 8.91% | 8.81% | 1.22 |
| 多人受傷 | 27.91% | 27.86% | 1.81 |
| 嚴格路口 | 42.47% | 42.25% | 2.54 |

### 16. Beta-Binomial 模型定義

X|p,n 服從 Binomial，p 服從 Beta(α,β)。邊際 log likelihood 含 log 組合數、betaln(x+α,n−x+β) 減 betaln(α,β)。最佳化 logit(μ)、log(κ)，α=μκ、β=(1−μ)κ。限制 logit(μ) 在 −18 至 18，κ 在 0.05 至 100,000。

### 17. 各特徵先驗估計

主要兩路線的 20 項列下。另有三套 Pooled 規格的完整參數與診斷。 [合併期與 2024 的 EB 先驗](../finding/assets/taipei_low_count_proportion_estimation/04-eb-priors.png)

| 路線 | 特徵 | α | β | μ | κ | 擬合里 | 擬合事故 | 狀態 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 早尖峰 | 22.2515 | 126.5730 | 14.95% | 148.82 | 456 | 44212 | ok |
| A | 晚尖峰 | 31.6077 | 181.8538 | 14.81% | 213.46 | 456 | 44212 | ok |
| A | 深夜 | 8.3516 | 82.6896 | 9.17% | 91.04 | 456 | 44212 | ok |
| A | 週末 | 45.8223 | 160.5962 | 22.20% | 206.42 | 456 | 44212 | ok |
| A | 路口及附近 | 15.9770 | 10.0253 | 61.44% | 26.00 | 456 | 44197 | ok |
| A | 追撞 | 6.1007 | 39.8690 | 13.27% | 45.97 | 456 | 44197 | ok |
| A | 側撞 | 7.5874 | 31.5246 | 19.40% | 39.11 | 456 | 44197 | ok |
| A | 人車碰撞代理 | 6.0698 | 57.3457 | 9.57% | 63.42 | 456 | 44197 | ok |
| A | 多人受傷 | 26.3877 | 68.0045 | 27.96% | 94.39 | 456 | 44211 | ok |
| A | 嚴格路口 | 15.4953 | 20.2470 | 43.35% | 35.74 | 456 | 44197 | ok |
| B | 早尖峰 | 16.3767 | 93.8993 | 14.85% | 110.28 | 456 | 21920 | ok |
| B | 晚尖峰 | 28.5413 | 165.3562 | 14.72% | 193.90 | 456 | 21920 | ok |
| B | 深夜 | 7.4232 | 73.2438 | 9.20% | 80.67 | 456 | 21920 | ok |
| B | 週末 | 53.6530 | 186.0602 | 22.38% | 239.71 | 456 | 21920 | ok |
| B | 路口及附近 | 17.4607 | 11.0046 | 61.34% | 28.47 | 456 | 21914 | ok |
| B | 追撞 | 6.3361 | 42.0037 | 13.11% | 48.34 | 456 | 21914 | ok |
| B | 側撞 | 7.7788 | 31.4715 | 19.82% | 39.25 | 456 | 21914 | ok |
| B | 人車碰撞代理 | 6.9681 | 68.8279 | 9.19% | 75.80 | 456 | 21914 | ok |
| B | 多人受傷 | 26.6819 | 68.6083 | 28.00% | 95.29 | 456 | 21920 | ok |
| B | 嚴格路口 | 16.4702 | 21.8108 | 43.02% | 38.28 | 456 | 21914 | ok |

### 18. 收斂及參數診斷

50 項完整擬合狀態為 {'ok': 50}。四起點 L-BFGS-B 與解析梯度；保留每起點收斂、LL、梯度範數、邊界、倍／半 κ 重新擬合 μ 的剖面下降、樣本及殘差離散度。κ 接近界限、剖面下降低於 0.25、起點最終 LL 差大於 0.1 或極端 κ 標記弱辨識，留原估計參數供診斷，主要候選輸出保留缺失。事故加權、行政里等權及 EB 先驗平均皆另存。

### 19. 後驗均值及可信區間

保留 Beta(x+α,n−x+β) 均值、標準差、95% 等尾可信區間、寬度、先驗權重及原比例減估計。Wilson 是信賴區間；Beta 區間是以先驗與模型為條件的可信區間。EB 當作固定超參數，欠超參數估計不確定性。 [原比例、後驗均值及收縮權重](../finding/assets/taipei_low_count_proportion_estimation/05-posterior-weight.png)

### 20. 低分母收縮程度

合併期側撞 EB 的分母 1–4 平均調整 18.04 個百分點，100+ 為 1.12。幅度由有效分母與該里比例到先驗中心的差距共同決定。完整表含極端值逐里紀錄。

### 21. 特徵邏輯一致性

共享有效集合依上游時刻、碰撞碼、位置碼相同定義，逐里另驗證分母與分子限制。時段、碰撞各自互斥，寬鬆含嚴格路口。週末和多人受傷可交疊。違規里碼及超額保存；原數值與候選各自保留。

| 期間 | 方法 | 區塊 | 違規里數 |
| --- | --- | --- | --- |
| 2024 | Laplace | collision | 1 |
| 2024 | Jeffreys | collision | 1 |
| 2025 | Laplace | time | 2 |
| 2025 | Jeffreys | time | 2 |

### 22. 區塊相容平滑

時段共同 m=10、碰撞 m=20、路口 m=10；週末與多人受傷為 m=5。以共同集合的分母加權中心與同區塊相同 m 自然保留互斥或包含。這是候選強度配置，單特徵分割與對應 m 同一估計，仍須與原比例共同檢視。

### 23. 平滑前後分布與變異

完整表保存均值、SD、IQR、極值、零／一值、調整方向及各分母組的收縮。下表列合併期側撞的共同無門檻比較。 [分布、變異及行政里排序](../finding/assets/taipei_low_count_proportion_estimation/06-distributions-ranks.png)

| 方法 | SD | IQR | 零／一 | 平均／P95 調整（百分點） |
| --- | --- | --- | --- | --- |
| 原比例 | 0.0846 | 0.1088 | 7/0 | 0.00/0.00 |
| Laplace | 0.0800 | 0.1049 | 0/0 | 1.19/2.97 |
| Jeffreys | 0.0815 | 0.1094 | 0/0 | 0.64/1.54 |
| EB | 0.0506 | 0.0676 | 0/0 | 2.68/8.98 |
| 區塊相容 | 0.0611 | 0.0832 | 0/0 | 1.82/6.39 |
| m=5 | 0.0756 | 0.1004 | 0/0 | 0.66/2.19 |
| m=10 | 0.0696 | 0.0945 | 0/0 | 1.13/3.86 |
| m=20 | 0.0611 | 0.0832 | 0/0 | 1.82/6.39 |
| m=50 | 0.0463 | 0.0621 | 0/0 | 3.05/9.80 |
| m=100 | 0.0341 | 0.0466 | 0/0 | 4.08/12.22 |

### 24. 行政里排序變動

名次採平均並列名次，前後 10% 以數值加里碼排序取 ceil(0.1N)。大小、P95、最大及重疊另存。

| 合併期側撞方法 | Spearman | 名次變動中位／P95／最大 | 前端重疊 | 後端重疊 |
| --- | --- | --- | --- | --- |
| 原比例 | 1.0000 | 0.0/0.0/0.0 | 100.00% | 100.00% |
| Laplace | 0.9768 | 7.0/28.5/423.0 | 91.30% | 84.78% |
| Jeffreys | 0.9899 | 4.0/16.2/341.5 | 95.65% | 93.48% |
| m=5 | 0.9967 | 3.0/10.6/177.0 | 97.83% | 89.13% |
| m=10 | 0.9924 | 5.0/19.6/221.0 | 95.65% | 84.78% |
| m=20 | 0.9845 | 8.0/33.0/235.0 | 84.78% | 73.91% |
| m=50 | 0.9674 | 13.8/56.2/244.0 | 76.09% | 60.87% |
| m=100 | 0.9489 | 19.0/76.2/250.0 | 71.74% | 47.83% |
| EB | 0.9749 | 12.5/47.2/236.0 | 78.26% | 67.39% |
| 區塊相容 | 0.9845 | 8.0/33.0/235.0 | 84.78% | 73.91% |

### 25. 特徵依賴及相關矩陣

A1/A2 每種方法在共同比例有效里內與原比例比較，保存 Pearson、Spearman、最大 VIF、變異比、最大及平均差與反號數。 [方法間 A2 Pearson 矩陣差](../finding/assets/taipei_low_count_proportion_estimation/07-dependence.png)

| 期間 | 方法 | 有效里 | Pearson 平均絕對差 | 最大絕對差 | 最大 VIF |
| --- | --- | --- | --- | --- | --- |
| Pooled | 原比例 | 456 | 0.0000 | 0.0000 | 1.2869 |
| Pooled | EB | 456 | 0.0534 | 0.1572 | 1.3904 |
| Pooled | 區塊相容 | 456 | 0.0317 | 0.1105 | 1.3303 |
| 2024 | 原比例 | 456 | 0.0000 | 0.0000 | 1.1346 |
| 2024 | EB | 456 | 0.0725 | 0.2162 | 1.2606 |
| 2024 | 區塊相容 | 456 | 0.0494 | 0.1932 | 1.2100 |

## D. Estimator Validation

### 26. 計數拆分設計

逐特徵與可拆分里，n_train 為 round-half-up(0.7n) 限於 1 到 n−1，從 (x,n−x) 依 hypergeometric 取成功計數。兩部分分子、分母加回原計數，各分子在範圍內。每路線每特徵 30 次。種子 A 35031、B 35032，依 Registry 的特徵順序及固定里碼順序計算；每輪保存拆分 SHA-256。n=1 無法拆分，各特徵排除里碼另列。驗證比例本身有抽樣變異。

### 27. 驗證資料與先驗擬合隔離

全市參考率及 EB 只使用當輪訓練分子與分母，全部方法共用同一拆分。相容候選的單特徵驗證等同該特徵對應固定強度。逐特徵邊際拆分只評估同期間比例預測，缺共同個案資料。2025 僅時間外描述。

### 28. 各方法行政里等權預測指標

側撞示例為 30 次里等權指標平均。完整資料逐方法、逐特徵保留 MAE、RMSE、Brier、Log loss、每輪分布與相對 Raw 的配對差值。RMSE 先取各輪（加權）平方誤差平均的根。Log loss 用共同 1e−12 裁切，無裁切的無限次數另報。 [計數拆分驗證與分母組結果](../finding/assets/taipei_low_count_proportion_estimation/08-validation.png)

| 路線 | 方法 | MAE | RMSE | Brier | Log loss |
| --- | --- | --- | --- | --- | --- |
| A | 原比例 | 0.083225 | 0.115339 | 0.154861 | 0.556887 |
| A | Laplace | 0.084793 | 0.114762 | 0.154717 | 0.487006 |
| A | Jeffreys | 0.083920 | 0.114425 | 0.154643 | 0.487934 |
| A | EB | 0.079621 | 0.105721 | 0.152726 | 0.481572 |
| A | 區塊相容 | 0.079684 | 0.106055 | 0.152798 | 0.481806 |
| A | m=5 | 0.081480 | 0.109988 | 0.153651 | 0.485005 |
| A | m=10 | 0.080525 | 0.107771 | 0.153166 | 0.483093 |
| A | m=20 | 0.079684 | 0.106055 | 0.152798 | 0.481806 |
| A | m=50 | 0.080016 | 0.106017 | 0.152788 | 0.481775 |
| A | m=100 | 0.081676 | 0.107846 | 0.153178 | 0.483001 |
| B | 原比例 | 0.116827 | 0.163067 | 0.160526 | 0.709438 |
| B | Laplace | 0.121562 | 0.161794 | 0.160084 | 0.500481 |
| B | Jeffreys | 0.119409 | 0.161065 | 0.159858 | 0.502379 |
| B | EB | 0.111300 | 0.145579 | 0.155118 | 0.487717 |
| B | 區塊相容 | 0.111343 | 0.145910 | 0.155216 | 0.488081 |
| B | m=5 | 0.113718 | 0.151494 | 0.156879 | 0.494188 |
| B | m=10 | 0.112319 | 0.148069 | 0.155852 | 0.490279 |
| B | m=20 | 0.111343 | 0.145910 | 0.155216 | 0.488081 |
| B | m=50 | 0.111726 | 0.145882 | 0.155205 | 0.487980 |
| B | m=100 | 0.113153 | 0.147310 | 0.155622 | 0.489235 |

### 29. 各方法事故加權預測指標

側撞示例為 30 次驗證事故加權指標平均。完整資料逐方法、逐特徵保留 MAE、RMSE、Brier、Log loss、每輪分布與相對 Raw 的配對差值。RMSE 先取各輪（加權）平方誤差平均的根。Log loss 用共同 1e−12 裁切，無裁切的無限次數另報。 [計數拆分驗證與分母組結果](../finding/assets/taipei_low_count_proportion_estimation/08-validation.png)

| 路線 | 方法 | MAE | RMSE | Brier | Log loss |
| --- | --- | --- | --- | --- | --- |
| A | 原比例 | 0.064243 | 0.086486 | 0.157227 | 0.504984 |
| A | Laplace | 0.064375 | 0.086035 | 0.157149 | 0.492517 |
| A | Jeffreys | 0.064200 | 0.086049 | 0.157151 | 0.492977 |
| A | EB | 0.061370 | 0.081130 | 0.156330 | 0.490022 |
| A | 區塊相容 | 0.061610 | 0.081539 | 0.156396 | 0.490295 |
| A | m=5 | 0.063061 | 0.084106 | 0.156821 | 0.491977 |
| A | m=10 | 0.062349 | 0.082793 | 0.156602 | 0.491076 |
| A | m=20 | 0.061610 | 0.081539 | 0.156396 | 0.490295 |
| A | m=50 | 0.061559 | 0.081279 | 0.156354 | 0.490086 |
| A | m=100 | 0.062875 | 0.082897 | 0.156620 | 0.490886 |
| B | 原比例 | 0.090956 | 0.122108 | 0.161075 | 0.557734 |
| B | Laplace | 0.091473 | 0.121131 | 0.160835 | 0.502123 |
| B | Jeffreys | 0.090935 | 0.121078 | 0.160823 | 0.503388 |
| B | EB | 0.085418 | 0.111795 | 0.158663 | 0.495853 |
| B | 區塊相容 | 0.085717 | 0.112278 | 0.158771 | 0.496313 |
| B | m=5 | 0.088212 | 0.116567 | 0.159753 | 0.500176 |
| B | m=10 | 0.086881 | 0.114171 | 0.159200 | 0.497923 |
| B | m=20 | 0.085717 | 0.112278 | 0.158771 | 0.496313 |
| B | m=50 | 0.085650 | 0.111995 | 0.158708 | 0.495966 |
| B | m=100 | 0.086942 | 0.113531 | 0.159053 | 0.496974 |

### 30. 各有效分母組的驗證結果

按完整計數的有效分母分層，同一輪沿用相同樣本比較。以下是 2024 側撞區塊相容相對 Raw。完整表亦保存每組各指標及配對差分布。

| 分母組 | 有效里 | 輪次 | 等權 Brier 差 | 加權 Brier 差 |
| --- | --- | --- | --- | --- |
| 1–4 | 9 | 30 | -0.047199 | -0.047199 |
| 5–9 | 13 | 30 | -0.029966 | -0.027481 |
| 10–19 | 58 | 30 | -0.010359 | -0.010207 |
| 20–29 | 84 | 30 | -0.004830 | -0.004885 |
| 30–49 | 130 | 30 | -0.003183 | -0.003111 |
| 50–99 | 122 | 30 | -0.001327 | -0.001252 |
| 100+ | 38 | 30 | -0.000382 | -0.000334 |

### 31. 估計失敗及不可比較情況

驗證估計失敗/弱辨識狀態 0 次，模擬候選未出估計共 0 次（方法乘資料集）。分母 1 的里乘特徵乘路線共 30 組而無法拆分。Raw 未裁切 log loss 有 5,358 筆里乘特徵乘重複的無限案例；裁切僅用於評分。重複拆分資料重疊，分布與配對差供描述。

### 32. 模擬設計

按路線使用側撞有效分母分布、各自事故加權比例中心。固定每情境里層真值，Beta 強度 100（集中）、12（異質）、70 加上 6% 獨立高比例 Beta(24,8) 里（混合）。每情境重複 40 次二項觀測，獨立重估各資料集先驗；種子 A 35731、B 35732。混合的極端組為已知偏離里，其他情境為真值上下各 5%（含端點）。

### 33. Bias–Variance Trade-off 模擬結果

同一情境各里固定真值。偏差為平均帶符號誤差，變異從里內重複方差再跨里平均，MSE 等於變異加逐里偏差平方平均。集中情境的較強平滑降低方差，混合情境的極端真值承受較大偏差。 [模擬偏差平方與變異取捨](../finding/assets/taipei_low_count_proportion_estimation/09-simulation.png)

| A 模擬情境 | 方法 | 偏差 | 變異 | MSE | RMSE |
| --- | --- | --- | --- | --- | --- |
| concentrated | 原比例 | -0.000103 | 0.003247 | 0.003333 | 0.057730 |
| concentrated | m=50 | -0.000891 | 0.000660 | 0.000998 | 0.031597 |
| concentrated | EB | -0.000963 | 0.000366 | 0.000912 | 0.030197 |
| concentrated | 區塊相容 | -0.000583 | 0.001242 | 0.001399 | 0.037403 |
| heterogeneous | 原比例 | 0.000118 | 0.003132 | 0.003212 | 0.056676 |
| heterogeneous | m=50 | -0.001441 | 0.000625 | 0.003017 | 0.054924 |
| heterogeneous | EB | -0.000491 | 0.001511 | 0.002017 | 0.044906 |
| heterogeneous | 區塊相容 | -0.000978 | 0.001176 | 0.002096 | 0.045781 |
| mixture | 原比例 | -0.000909 | 0.003332 | 0.003404 | 0.058346 |
| mixture | m=50 | 0.000216 | 0.000646 | 0.004601 | 0.067827 |
| mixture | EB | 0.000809 | 0.001676 | 0.002445 | 0.049449 |
| mixture | 區塊相容 | -0.000178 | 0.001211 | 0.002774 | 0.052668 |

### 34. 模擬與實際資料的解釋限制

真值、混合比例及生成分布為設計條件。模擬示範何時可能過度收縮。實際臺北市的未知潛在比例及空間生成機制需由額外證據支持。

## E. Spatial and Temporal Sensitivity

### 35. 平滑前後 Global Moran’s I

重用 Unit 3.4 四種空間原邊；依共同有效 ID 誘導、移除孤立里並列標準化。下表為側撞、無額外門檻。另有全候選門檻的誘導子圖、有效 N、孤立與連通分量。 [Moran I 及行政區間變異占比](../finding/assets/taipei_low_count_proportion_estimation/10-spatial.png) · [側撞原比例及候選估計地圖](../finding/assets/taipei_low_count_proportion_estimation/11-side-collision-map.png)

| 路線 | 方法 | Queen n | Queen | Queen-like | KNN4 | KNN8 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 原比例 | 453 | 0.401904 | 0.417623 | 0.431100 | 0.395963 |
| A | m=10 | 453 | 0.410628 | 0.424004 | 0.430078 | 0.397504 |
| A | m=20 | 453 | 0.415460 | 0.427083 | 0.431954 | 0.398122 |
| A | m=50 | 453 | 0.421469 | 0.429994 | 0.432415 | 0.395731 |
| A | EB | 453 | 0.419359 | 0.428988 | 0.432431 | 0.396547 |
| A | 區塊相容 | 453 | 0.415460 | 0.427083 | 0.431954 | 0.398122 |
| B | 原比例 | 453 | 0.270197 | 0.269234 | 0.290643 | 0.262010 |
| B | m=10 | 453 | 0.314919 | 0.308537 | 0.329986 | 0.297856 |
| B | m=20 | 453 | 0.325392 | 0.316347 | 0.339148 | 0.304957 |
| B | m=50 | 453 | 0.335658 | 0.323213 | 0.345878 | 0.308814 |
| B | EB | 453 | 0.333338 | 0.321761 | 0.344867 | 0.308619 |
| B | 區塊相容 | 453 | 0.325392 | 0.316347 | 0.339148 | 0.304957 |

### 36. 平滑前後區內／區間變異

側撞無額外門檻示例。以里為等權，區間 SS 依區內有資料里數計算。方法與門檻效果分列。

| 路線 | 方法 | 有效里 | 區內 SS | 區間 SS | 區間占比 | 里間變異 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 原比例 | 456 | 1.9162 | 1.3382 | 41.12% | 0.007153 |
| A | m=10 | 456 | 1.2723 | 0.9346 | 42.35% | 0.004850 |
| A | m=20 | 456 | 0.9736 | 0.7245 | 42.67% | 0.003732 |
| A | m=50 | 456 | 0.5598 | 0.4152 | 42.58% | 0.002143 |
| A | EB | 456 | 0.6686 | 0.4947 | 42.53% | 0.002557 |
| A | 區塊相容 | 456 | 0.9736 | 0.7245 | 42.67% | 0.003732 |
| B | 原比例 | 456 | 3.2932 | 1.3279 | 28.74% | 0.010156 |
| B | m=10 | 456 | 1.5322 | 0.7765 | 33.63% | 0.005074 |
| B | m=20 | 456 | 1.0074 | 0.5309 | 34.51% | 0.003381 |
| B | m=50 | 456 | 0.4578 | 0.2437 | 34.74% | 0.001542 |
| B | EB | 456 | 0.5811 | 0.3088 | 34.70% | 0.001956 |
| B | 區塊相容 | 456 | 1.0074 | 0.5309 | 34.51% | 0.003381 |

### 37. 精確度與空間代表性取捨

完整比較表依 A1/A2、路線、方法與門檻，涵蓋留里、事故、地理、區承載、Wilson、條件式區間、驗證、調整、排序、變異、Moran、邏輯與擬合狀態。不同門檻的性能變化受驗證樣本組成影響。

| 路線 | 方案 | 最低分母 | 里數 | 面積率 | 側撞 Wilson 中位寬（百分點） | 側撞候選區間寬中位 | 側撞變異保留 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 原比例 | 0 | 456 | 100.00% | 16.58 | NA | 100.00% |
| A | EB | 0 | 456 | 100.00% | 16.58 | 13.93 | 35.75% |
| A | 區塊相容 | 0 | 456 | 100.00% | 16.58 | 15.03 | 52.18% |
| A | 原比例 | 5 | 453 | 96.91% | 16.52 | NA | 100.00% |
| A | EB | 5 | 453 | 96.91% | 16.52 | 13.91 | 36.98% |
| A | 區塊相容 | 5 | 453 | 96.91% | 16.52 | 14.97 | 53.95% |
| A | 原比例 | 20 | 434 | 91.07% | 16.11 | NA | 100.00% |
| A | EB | 20 | 434 | 91.07% | 16.11 | 13.78 | 38.49% |
| A | 區塊相容 | 20 | 434 | 91.07% | 16.11 | 14.76 | 55.84% |
| A | 原比例 | 50 | 333 | 51.53% | 14.71 | NA | 100.00% |
| A | EB | 50 | 333 | 51.53% | 14.71 | 12.73 | 48.13% |
| A | 區塊相容 | 50 | 333 | 51.53% | 14.71 | 13.58 | 65.69% |
| B | 原比例 | 0 | 456 | 100.00% | 23.16 | NA | 100.00% |
| B | EB | 0 | 456 | 100.00% | 23.16 | 17.24 | 19.26% |
| B | 區塊相容 | 0 | 456 | 100.00% | 23.16 | 19.55 | 33.29% |
| B | 原比例 | 5 | 445 | 93.97% | 22.81 | NA | 100.00% |
| B | EB | 5 | 445 | 93.97% | 22.81 | 17.06 | 20.78% |
| B | 區塊相容 | 5 | 445 | 93.97% | 22.81 | 19.44 | 35.89% |
| B | 原比例 | 20 | 374 | 59.53% | 21.64 | NA | 100.00% |
| B | EB | 20 | 374 | 59.53% | 21.64 | 16.55 | 26.30% |
| B | 區塊相容 | 20 | 374 | 59.53% | 21.64 | 18.56 | 43.66% |
| B | 原比例 | 50 | 160 | 32.75% | 17.42 | NA | 100.00% |
| B | EB | 50 | 160 | 32.75% | 17.42 | 14.37 | 43.45% |
| B | 區塊相容 | 50 | 160 | 32.75% | 17.42 | 15.59 | 62.05% |

### 38. S0–S1 固定先驗及重估敏感度

對共同里碼分別用 S0 先驗套到替代規格及替代規格自身重估。平均／P95／最大差與參數另存。數值示例為路口，單位為百分點。歷史規格的地理口徑沿用固定交接。

| 規格 | 方法 | 固定較 S0 平均差 | P95 | 最大 | 重估較 S0 平均差 | 重估較固定平均差 |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | 原比例 | 0.37 | 1.91 | 8.14 | 0.37 | 0.00 |
| S1 | m=20 | 0.28 | 1.43 | 6.36 | 0.30 | 0.02 |
| S1 | EB | 0.27 | 1.36 | 5.99 | 0.29 | 0.04 |
| S1 | 區塊相容 | 0.32 | 1.64 | 7.15 | 0.33 | 0.01 |

### 39. S2、S3 補充敏感度

對共同里碼分別用 S0 先驗套到替代規格及替代規格自身重估。平均／P95／最大差與參數另存。數值示例為路口，單位為百分點。歷史規格的地理口徑沿用固定交接。

| 規格 | 方法 | 固定較 S0 平均差 | P95 | 最大 | 重估較 S0 平均差 | 重估較固定平均差 |
| --- | --- | --- | --- | --- | --- | --- |
| S2 | 原比例 | 0.96 | 3.18 | 16.67 | 0.96 | 0.00 |
| S2 | m=20 | 0.68 | 2.25 | 8.69 | 0.68 | 0.00 |
| S2 | EB | 0.64 | 2.06 | 9.18 | 0.66 | 0.05 |
| S2 | 區塊相容 | 0.78 | 2.60 | 7.85 | 0.78 | 0.00 |
| S3 | 原比例 | 1.18 | 3.77 | 20.81 | 1.18 | 0.00 |
| S3 | m=20 | 0.86 | 2.66 | 17.24 | 0.87 | 0.03 |
| S3 | EB | 0.81 | 2.46 | 16.45 | 0.82 | 0.05 |
| S3 | 區塊相容 | 0.98 | 3.11 | 18.98 | 0.99 | 0.02 |

### 40. Route B 2024-only 方法評估

獨立 2024 先驗及驗證，區塊相容等權及事故加權 Brier 均有 10/10、10/10 項較 Raw 低。A2 門檻 20 與 50 分別保留 374 與 160 里、59.53% 與 32.75% 面積。方法與資格在單年尺度另行審查。

### 41. 2024 固定先驗應用於 2025

所有 B 先驗參照 `B/S0/2024/feature/method`，用 2025 的分子、分母及完全相同參數算候選後驗平均。公館里零分母留 NA。獨立驗證確認兩年候選 prior_id 一致及重新套公式的結果。 [2024 先驗固定應用至 2025](../finding/assets/taipei_low_count_proportion_estimation/13-frozen-years.png)

### 42. 跨年度描述及限制

下表為側撞。兩年差值受分母、觀察不確定性與收縮約束；年度差縮小證據本身不足以評估真實比例或品質。研究者曾接觸 2025，時間外應用需在該前提下解讀。

| 方法 | 2024 n | 2025 n | 共同 n | 平均絕對差（百分點） | 排名差 P95 | 前端重疊 |
| --- | --- | --- | --- | --- | --- | --- |
| 原比例 | 456 | 455 | 455 | 7.92 | 301.1 | 28.26% |
| Laplace | 456 | 455 | 455 | 7.18 | 285.4 | 26.09% |
| Jeffreys | 456 | 455 | 455 | 7.50 | 294.4 | 26.09% |
| EB | 456 | 455 | 455 | 3.46 | 257.8 | 41.30% |
| 區塊相容 | 456 | 455 | 455 | 4.62 | 264.1 | 36.96% |
| m=5 | 456 | 455 | 455 | 6.53 | 280.9 | 32.61% |
| m=10 | 456 | 455 | 455 | 5.69 | 275.9 | 36.96% |
| m=20 | 456 | 455 | 455 | 4.62 | 264.1 | 36.96% |
| m=50 | 456 | 455 | 455 | 3.05 | 255.4 | 41.30% |
| m=100 | 456 | 455 | 455 | 1.99 | 253.6 | 41.30% |

## F. Research Implications

### 43. 實際圖表清單及主要觀察

低分母與區間較寬相伴；共同樣本的收縮會改變排名與變異；提高門檻會同時損失空間覆蓋。模擬圖另有明示。

- [十項 Wilson 寬度及有效分母](../finding/assets/taipei_low_count_proportion_estimation/01-wilson.png)
- [低分母行政里的 Wilson 區間](../finding/assets/taipei_low_count_proportion_estimation/02-low-count.png)
- [固定先驗及各固定強度比較](../finding/assets/taipei_low_count_proportion_estimation/03-fixed-priors.png)
- [合併期與 2024 的 EB 先驗](../finding/assets/taipei_low_count_proportion_estimation/04-eb-priors.png)
- [原比例、後驗均值及收縮權重](../finding/assets/taipei_low_count_proportion_estimation/05-posterior-weight.png)
- [分布、變異及行政里排序](../finding/assets/taipei_low_count_proportion_estimation/06-distributions-ranks.png)
- [方法間 A2 Pearson 矩陣差](../finding/assets/taipei_low_count_proportion_estimation/07-dependence.png)
- [計數拆分驗證與分母組結果](../finding/assets/taipei_low_count_proportion_estimation/08-validation.png)
- [模擬偏差平方與變異取捨](../finding/assets/taipei_low_count_proportion_estimation/09-simulation.png)
- [Moran I 及行政區間變異占比](../finding/assets/taipei_low_count_proportion_estimation/10-spatial.png)
- [側撞原比例及候選估計地圖](../finding/assets/taipei_low_count_proportion_estimation/11-side-collision-map.png)
- [地理涵蓋與 Wilson 區間寬度](../finding/assets/taipei_low_count_proportion_estimation/12-representation.png)
- [2024 先驗固定應用至 2025](../finding/assets/taipei_low_count_proportion_estimation/13-frozen-years.png)
- [候選方法證據綜合比較](../finding/assets/taipei_low_count_proportion_estimation/14-candidate-comparison.png)

### 44. Raw proportion 優缺點

保留觀測構成、定義與可回查計數，作為主比較基準。低分母的邊界值、寬 Wilson 及驗證 log loss 揭露有限期間估計不穩定。加門檻的代表性代價在單年尤其明顯。

### 45. 固定強度平滑優缺點

先驗中心、m 和里自身權重可解釋，區塊共同強度可保留事故邏輯。固定 0.5 可能扭曲低流行比例；較大型 m 會把部分極端里推回平均，混合情境可比 Raw 更偏。

### 46. Empirical Bayes 優缺點

可依特徵估計不同收縮程度，完整先驗分布與 EB 可信區間可追溯。先驗把里視為一個共同 Beta 系列，會受混合地區與分母分布影響，區間未納入先驗估計額外變異，逐特徵 EB 須保留邏輯診斷。

### 47. 邏輯一致性與地理異質性取捨

預定相容設計跨區塊保留事故定義；EB 的完整主樣本合併期和 2024 均觀察到 0、0 項違規。個別固定先驗違規已記錄。側撞的空間統計變動同時反映 n、q 與地理鄰接，比較關注變異保留及有效 N。

### 48. Route A 優先估計方法建議

優先保留 Raw 與區塊相容並列，將 EB 作資料驅動補充及固定 m=10/20/50 作透明強度敏感度。驗證顯示相容與城市中心候選有優勢；高強度仍須確認極端里、跨規格及原本異質性。 [候選方法證據綜合比較](../finding/assets/taipei_low_count_proportion_estimation/14-candidate-comparison.png)

| 方法 | 等權／加權 Brier 改善特徵 | 等權／加權 Log loss 改善特徵 | 驗證失敗 | 邏輯違規 | 候選用途 |
| --- | --- | --- | --- | --- | --- |
| 原比例 | 0／0 | 0／0 | 0 | 0 | 基準 |
| Laplace | 6／6 | 10／10 | 0 | 0 | 補充比較 |
| Jeffreys | 9／9 | 10／10 | 0 | 0 | 補充比較 |
| m=5 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=10 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=20 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=50 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=100 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| EB | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| 區塊相容 | 10／10 | 10／10 | 0 | 0 | 保留相容候選 |

### 49. Route B 優先估計方法建議

僅依 2024 證據保留 Raw 與區塊相容，EB 和較低固定 m 作補充。Laplace／Jeffreys 的邏輯違規使其限於單變量比較。固定 2024 先驗可重用於 2025 描述。

| 方法 | 等權／加權 Brier 改善特徵 | 等權／加權 Log loss 改善特徵 | 驗證失敗 | 邏輯違規 | 候選用途 |
| --- | --- | --- | --- | --- | --- |
| 原比例 | 0／0 | 0／0 | 0 | 0 | 基準 |
| Laplace | 6／6 | 10／10 | 0 | 1 | 僅單變量比較 |
| Jeffreys | 7／9 | 10／10 | 0 | 1 | 僅單變量比較 |
| m=5 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=10 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=20 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=50 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| m=100 | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| EB | 10／10 | 10／10 | 0 | 0 | 補充比較 |
| 區塊相容 | 10／10 | 10／10 | 0 | 0 | 保留相容候選 |

### 50. 候選低分母政策

建議比較無額外門檻與 5／10 的候選敏感度，完整保留門檻 20–50 的代表性診斷。先保留低分母旗標、Wilson 與候選估計，正式剔除與後續模型留待學生審查。

### 51. Unit 3.4 候選 Finding 敏感度

合併期區內 SS 高於區間的特徵／方法／門檻比較有 318/324，2024 有 324/324。側撞為九特徵最高 I 的權重／方法／門檻比較有 A 144/144、B 143/144。主共同樣本側撞從 Raw I=0.402 到相容 I=0.415，區間占比分別 41.12%、42.67%。

區間高於區內的 6 個例外皆為合併期側撞、最低分母 50；區間占比介於 52.75% 至 53.20%。最高 I 的例外為B 路線、最低分母 50、EB、KNN8 以多人受傷最高。結果支持在多數口徑描述側撞較強的相鄰相似性，候選 Finding 等待學生審查。

### 52. 研究政策待定

正式比例方法、低分母門檻、寬嚴路口、A1/A2、區塊權重、尺度、降維及分群均待後續審查。固定 2024 候選參數是時間隔離契約，與正式採用的政策有別。

### 53. Unit 3.6 交接

可唯讀解壓候選表，以 route/specification/period/village_id/feature/method 識別，依 `__MISSING__` 還原缺失並核對先驗 ID、零分母、方法狀態和區塊標記。多特徵使用正式 A1/A2 共同資格而維持同一個里集合。以固定參數 JSON、各特徵驗證／地理取捨及正式比例基準進行後續比較。

## G. Deliverables and Acceptance

### 54. Notebook 實際執行

從既有 DSSI Urban Crash 乾淨核心執行 7 個 code cells，保存 14 張圖及實際表格。運算使用 `.venv/Scripts/python.exe`，必要路徑由專案相對位置取得。

### 55. 獨立數值重現

獨立程序重算 273,600 列比例估計與 Wilson／後驗公式、50 項 marginal LL 與獨立 Nelder–Mead、600 次計數拆分、6,000 組評分、180 組邏輯及 2,880 個權重結果。另有 4 項手算案例、100 筆零分母候選及模擬分解。核驗腳本留本機 `data/temp/unit35_proportion/`。

### 56. 候選資料及參數

交付 273,600 列 gzip CSV（六樣本、十特徵、十方法、456 里），有原始有效分母、估計、區間、先驗、收縮、單特徵效力與邏輯旗標。聯合資格及完整診斷見統計表。固定參數另存且只應用至指定來源。 [候選比例](../finding/assets/taipei_low_count_proportion_estimation/candidate_proportion_estimates.csv.gz) · [先驗](../finding/assets/taipei_low_count_proportion_estimation/candidate_prior_parameters.json) · [完整統計表](../finding/assets/taipei_low_count_proportion_estimation/proportion_estimation_tables.json)

### 57. 檔案大小與 SHA-256

主要數值資料的 hash 可供交接驗證，Notebook 與圖的 hash 為本次快照。

| 檔案 | bytes | SHA-256 |
| --- | --- | --- |
| [taipei_low_count_proportion_estimation.ipynb](../finding/taipei_low_count_proportion_estimation.ipynb) | 2,989,054 | `c1f9ed6e8c84d4a3c03a22c11863d8b187b10ba957201eab58e98497f340c694` |
| [taipei_low_count_proportion_support.py](../finding/taipei_low_count_proportion_support.py) | 38,693 | `3d63861a7dd1d353c6cdfe044c5782cc5ab94fa901663d74df4e7f7de6649cd5` |
| [taipei_low_count_proportion_plots.py](../finding/taipei_low_count_proportion_plots.py) | 15,010 | `444523adc146fd5924e0a863c5e447caf52a011e3888c052068defac71265f39` |
| [candidate_proportion_estimates.csv.gz](../finding/assets/taipei_low_count_proportion_estimation/candidate_proportion_estimates.csv.gz) | 28,301,798 | `95d427e5ec7683eedc00e0d89f13eee288683304b4166b6e0c5d1a2aed349dcf` |
| [candidate_prior_parameters.json](../finding/assets/taipei_low_count_proportion_estimation/candidate_prior_parameters.json) | 128,209 | `367e046d8c5a4cf5ec7a8af76518cff73f505f8d593bf0536d396b9adb413182` |
| [proportion_estimation_tables.json](../finding/assets/taipei_low_count_proportion_estimation/proportion_estimation_tables.json) | 34,749,003 | `a821a82fd8970fd890116a4e13902c85afe9084a376a602a5b797ae513bdad76` |
| [01-wilson.png](../finding/assets/taipei_low_count_proportion_estimation/01-wilson.png) | 127,882 | `2c27e4aef407b2f04653b8ce807f9f43763ff36e18b3f384ddbe64f19b13378d` |
| [02-low-count.png](../finding/assets/taipei_low_count_proportion_estimation/02-low-count.png) | 68,156 | `9dbaf05600e016f48c33a0d5e66e51e07ef69629de1f20c5242c6572e2ef31b4` |
| [03-fixed-priors.png](../finding/assets/taipei_low_count_proportion_estimation/03-fixed-priors.png) | 113,353 | `02df23f05ae9336456a12e67fea1652ee47e7e3ba9c71cb705b4818834cff60c` |
| [04-eb-priors.png](../finding/assets/taipei_low_count_proportion_estimation/04-eb-priors.png) | 264,542 | `fe89995d04dbb4d032b5b3349ee49188a72ba519febe5fa803ba04bb82e144ba` |
| [05-posterior-weight.png](../finding/assets/taipei_low_count_proportion_estimation/05-posterior-weight.png) | 176,960 | `9f8a6ab93361811e19cfe6a5540ed9d777e3ce8c24fb8247dfbd5c5575239a19` |
| [06-distributions-ranks.png](../finding/assets/taipei_low_count_proportion_estimation/06-distributions-ranks.png) | 110,778 | `4f279737c2fc9fd81d6db88964175cfb40d9e36547f3ce48cfbc4fbdc1bdfa5f` |
| [07-dependence.png](../finding/assets/taipei_low_count_proportion_estimation/07-dependence.png) | 123,402 | `3e4ab1dbf9409f958dcd93aa3246e49b3d2fb45d477cda0069ad0226e5b2fc5a` |
| [08-validation.png](../finding/assets/taipei_low_count_proportion_estimation/08-validation.png) | 145,645 | `02a9783062d54e9ddde1d26f4f6c8865ece7faf2305cb245731d41db847ddbf5` |
| [09-simulation.png](../finding/assets/taipei_low_count_proportion_estimation/09-simulation.png) | 84,636 | `588096ae8edbb8572f8f6b38d63a7ed31786e615afd97bbf65f0de98ecc82809` |
| [10-spatial.png](../finding/assets/taipei_low_count_proportion_estimation/10-spatial.png) | 94,027 | `302c880c85d9950323935bcbab915ce4d14ae7a7fd5b9cde11c0f9d4c3506bda` |
| [11-side-collision-map.png](../finding/assets/taipei_low_count_proportion_estimation/11-side-collision-map.png) | 363,122 | `eec71ccbff74da1cc42adf06bf45b9ba3f3ec0cd9e601e1534c3d6945fe394a8` |
| [12-representation.png](../finding/assets/taipei_low_count_proportion_estimation/12-representation.png) | 129,877 | `d5d2a3b8ea8d2c48b2551493ad2075461ccd9ee819abcc2accf04f35f3f42bc6` |
| [13-frozen-years.png](../finding/assets/taipei_low_count_proportion_estimation/13-frozen-years.png) | 172,865 | `527331c5fd52371b4465500c03108098a95f75da7c09706893efae43fcf1f572` |
| [14-candidate-comparison.png](../finding/assets/taipei_low_count_proportion_estimation/14-candidate-comparison.png) | 66,069 | `f64ead09d0000b2c18862a894933b9fe3d9b54aa111126357f1b71179bb6af40` |
| [PROJECT.md](../PROJECT.md) | 269,939 | `f8209a944a48e5780e22f20cfea3fcb96f3094bd287bfc2b71501b23c74e01da` |
| 本報告 | 48,007 | 自述 |

### 58. PROJECT.md 更新

更新 3.4 報告審查與 Git 狀態、3.5 團隊分工、技術證據、候選交接、限制與待審查事項。保留歷史及原團隊共同作者。 [PROJECT.md](../PROJECT.md)

### 59. 前序正式成果保護

前後比對 305 個既有非 raw 追蹤及未追蹤檔雜湊，全部吻合。唯一更新的既有文件為 PROJECT.md。另逐檔核對七地理、十四前序、五正式分析。原始檔按固定來源唯讀。

### 60. Git 最終狀態

`main`、HEAD 與快取 origin/main 仍為 `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`，暫存區空，3.3、3.4 的既有成果及本次 21 個新增交付檔留工作區。僅執行 Git 唯讀檢查。課程建議提交訊息為 `完成 Unit 3.5 低分母與比例估計診斷`。

### 61. 實際成員貢獻與人工驗收

三位共同作者及預定角色已記錄。Codex 協助本地編寫、執行及技術核驗；成員個別人工工作、教師驗收、組內審查與提交依後續實際證據紀錄。

### 62. 研究及交付限制

二項模型條件、時空依賴、空間配對、缺失與超參數、道路及外部來源時效限制均保留。本單元用 Mode A 加固定地理，Mode B 原件、113 項依賴、授權、跨機器、遠端及人工驗收沿用既有狀態。

### 63. Acceptance Criteria 逐項核對

| 項 | 本地驗收 | 結果 |
| --- | --- | --- |
| 1 | Chapter 2 固定輸入 | 通過 |
| 2 | 3.1–3.4 固定交接 | 通過 |
| 3 | 十項分子分母契約 | 通過 |
| 4 | 有效零及零分母 | 通過 |
| 5 | Wilson 區間 | 通過 |
| 6 | 低分母與寬度 | 通過 |
| 7 | 門檻基準 | 通過 |
| 8 | Laplace／Jeffreys | 通過 |
| 9 | 固定強度 | 通過 |
| 10 | Beta-Binomial likelihood | 通過 |
| 11 | EB 診斷 | 通過 |
| 12 | 後驗及區間 | 通過 |
| 13 | 超參數限制 | 通過 |
| 14 | 原比例與候選分離 | 通過 |
| 15 | 邏輯檢查 | 通過 |
| 16 | 分布／極端值／排名 | 通過 |
| 17 | 計數拆分恆等式 | 通過 |
| 18 | 訓練隔離 | 通過 |
| 19 | 共用驗證計數 | 通過 |
| 20 | 等權與加權指標 | 通過 |
| 21 | 模擬標示 | 通過 |
| 22 | 空間代表性及 I | 通過 |
| 23 | S0–S3 敏感度 | 通過 |
| 24 | Route B 2024 先驗 | 通過 |
| 25 | 2025 時間隔離 | 通過 |
| 26 | 候選 Finding | 通過 |
| 27 | 候選資料 | 通過 |
| 28 | 實際圖 | 通過 |
| 29 | 乾淨核心 | 通過 |
| 30 | 獨立重算 | 通過 |
| 31 | PROJECT.md | 通過 |
| 32 | 前序成果保護 | 通過 |
| 33 | 正式規格待審查 | 通過 |
| 34 | Git 唯讀 | 通過 |
| 35 | 3.6 本地技術條件 | 通過 |

### 64. 是否具備進入 Unit 3.6 的技術條件

已具備本地技術條件，停在學生審查點。
