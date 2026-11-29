# Unit 3.4 — Spatial Heterogeneity Diagnostics Completion Report

2026-11-30｜Mode A 加固定臺北市行政里界｜本地技術完成，等待學生審查。

[正式 Notebook](../finding/taipei_spatial_heterogeneity_analysis.ipynb) · [統計表](../finding/assets/taipei_spatial_heterogeneity_analysis/spatial_tables.json) · [空間權重與邊清單](../finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json) · [專案紀錄](../PROJECT.md)

## A. Execution Context

### 1. 執行摘要

完成 456 里、12 區的固定地理連接、4 套權重、行政區分解、候選門檻診斷、全域 Moran I、逐里年度及配對差值。S0 合併期有 44,212 起觀測事故。側撞的主 Queen I 為 0.402，為九項主要比例最高。A2 最低分母 50 時保留 333 里，事故 91.30%，固定里面積 51.53%。研究維持 D 原版。

### 2. 教師規範、skills 及模板

依 AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md，沿用 `stat-analysis`、`maintain-project-context` 與 `template-stat-analysis.ipynb`。Notebook 依序展示 Background、日期、共同作者、套件版本、正式資料前十列、欄位摘要和實際地圖與分析。

### 3. 團隊分工及實際貢獻

詹明翰（DA）預定主責統計、地圖及研究解讀；謝子詮（DE）預定協作確認地理、資料及配對契約；曾翊涵（PM）預定審查研究、規範及文件。三人是共同作者。Codex 協助編寫、執行及獨立核驗，個別成員人工貢獻與本單元驗收待確認。

### 4. Git 起始狀態

起始分支 `main`，HEAD 與本機快取 `origin/main` 均為 `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`。此提交包含 3.1／3.2，Chapter 2 基準 `931377e` 位於歷史。開始時已有 Unit 3.3 的 1 個已追蹤改動與 14 個未追蹤檔，暫存區為空。依學生提供的紀錄，Chapter 0–2 已 Push，3.1–3.3 的 Completion Report 已完成報告層級技術審查。3.3 本地成果等待 Git 提交，遠端即時狀態未核驗。

### 5. Chapter 2 與 Unit 3.1–3.3 固定版本

既有 Analysis-ready validator 通過。下列五個正式檔案和九個交接檔案皆符合期望 SHA-256。正式資料依 schema 與 Registry 以 nullable dtype 及 `__MISSING__` 讀取。

| 路徑 | 已驗證 SHA-256 |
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

### 6. 地理輸入版本、SHA-256、CRS 及來源

固定圖資為臺北市行政里界，TWD97 / TM2 zone 121（EPSG:3826，公尺）。七檔與現有版本契約比對。來源版本意義沿用 Unit 1.2 里界及 Unit 2.2 空間配對文件；固定版本發布日及兩年度法定效力未獲完整認證。 [里界來源紀錄](https://data.taipei/dataset/detail?id=6b17b31d-4e16-495e-95b1-9fd1f47c80d8) · [Unit 1.2](../data/code/taipei_village_boundary_validation.ipynb) · [Unit 2.2](../data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb)

| 路徑 | 已驗證 SHA-256 |
| --- | --- |
| data/raw/G97_A_CAVLGE_P.shp | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| data/raw/G97_A_CAVLGE_P.shx | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| data/raw/G97_A_CAVLGE_P.dbf | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| data/raw/G97_A_CAVLGE_P.prj | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| data/raw/G97_A_CAVLGE_P.cpg | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| data/processed/taipei_village_base.csv | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| data/processed/village_crosswalk.csv | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |

## B. Spatial Data and Weights

### 7. 456 里地理連接

原始 `CPTVID` 與正式 `village_id` 均為 10 字元字串。`CPTVID`、base、crosswalk 及四規格乘三期間的 ID 集合相同，行政區與正式顯示名一致。萬華區糖廍里照常納入。

### 8. 行政里界品質及地理限制

456 個有效 Polygon、0 空幾何、1 個單里內部孔洞、城市聯集 1 個地理分量／335 個孔洞。偵測共同邊界 1,032 對、點接觸 189 對、正面積重疊 157 對、`intersects` 成立但 `touches` 未成立且交集面積為零 2 對、距離 ≤1 m 且分離 19 對。原面積和比聯集大 1.161745 m²，最大重疊 1.150362 m²。

共同邊界採 GEOS 精確 `touches` 下的線交集。Unit 1.2 的 1,034 線接觸對涵蓋本次獨立列出的 2 個零面積數值交集。孔洞、重疊與原始邊界保留，鄰近但分離的邊只供診斷。共同固定圖資缺兩年度法定快照認證。

### 9. 各種空間權重矩陣定義

Queen 取 `touches` 的線與點接觸；intersection-based Queen-like 取 `intersects`，涵蓋另列的重疊及零面積數值交集。KNN4／8 以保證位於多邊形內的代表點計算歐式公尺距離，依距離與里碼排序，取定向邊的聯集對稱化。本次兩種 KNN 均無跨第 k 個距離的並列。

保存原始無向邊、KNN 原定向邊、依字串遞增的里碼序、代表點座標與接觸分類。原二元矩陣對稱且對角為 0。列標準化令每個非孤立里權重和為 1，標準化後矩陣可非對稱。

### 10. 鄰居數、孤立里、連通分量及距離摘要

| 權重 | 非零有向／無向邊 | 鄰居數 最小／中位／均值／最大 | 孤立里 | 分量大小 | S_W | 代表點距離 m 最小／中位／均值／P95／最大 |
| --- | --- | --- | --- | --- | --- | --- |
| Queen | 2,442／1,221 | 0／5／5.36／14 | 6300300008、6301100034、6301100037 | 453、1、1、1 | 453 | 140.6／596.5／760.3／1802.3／5092.7 |
| Queen-like | 2,760／1,380 | 2／6／6.05／14 | — | 456 | 456 | 140.6／595.2／753.3／1782.2／5092.7 |
| KNN4 | 2,296／1,148 | 4／5／5.04／8 | — | 456 | 456 | 140.6／526.3／664.3／1643.3／4627.3 |
| KNN8 | 4,416／2,208 | 8／9／9.68／17 | — | 456 | 456 | 140.6／682.6／845.5／1967.5／5809.9 |

主 Queen 孤立里為 大安區昌隆里（6300300008）、士林區蘭雅里（6301100034）、士林區天祿里（6301100037）。這是接觸規則定義下的斷開。 [空間鄰居數與 Queen 孤立里](../finding/assets/taipei_spatial_heterogeneity_analysis/11-weights.png)

### 11. 主要空間權重及敏感度權重

主權重固定為精確接觸 Queen，以 Queen-like、KNN4、KNN8 並列敏感度。每個樣本保留原始圖的誘導子圖，對 Moran 排除孤立里再列標準化。離群與缺失的影響透過樣本與連結數揭露。

## C. Spatial Heterogeneity

### 12. 九項主要事故比例及嚴格路口地圖觀察

十項同用 0–1 色階，顏色下端對應有效零值。圖例區分零有效分母、缺失與地理不適用，本框架每里都適用。路口圖的高值較廣泛，側撞與路口在 Queen 的鄰里相似度高於兩種尖峰。比例呈現第一當事人觀測事故的組成。 [十項合併期比例](../finding/assets/taipei_spatial_heterogeneity_analysis/02-pooled-ratios.png)

| 特徵 | 合併期有效里 | 有效比例 0 | 全市里等權平均 | 全市事故分母加權 |
| --- | --- | --- | --- | --- |
| 早尖峰 | 456 | 9 | 14.94% | 14.95% |
| 晚尖峰 | 456 | 9 | 14.31% | 15.06% |
| 深夜 | 456 | 22 | 8.96% | 9.31% |
| 週末 | 456 | 2 | 22.58% | 21.99% |
| 路口附近 | 456 | 1 | 61.13% | 60.86% |
| 追撞 | 456 | 20 | 12.54% | 14.44% |
| 側撞 | 456 | 7 | 19.14% | 19.76% |
| 人車代理 | 456 | 13 | 10.09% | 8.91% |
| 多人受傷 | 456 | 2 | 28.22% | 27.91% |
| 嚴格路口 | 456 | 4 | 43.18% | 42.47% |

### 13. 十二行政區事故特徵比較

下表為 S0 合併期路口及附近比例示例。完整表含三期間、10 特徵各區共 360 列，含有效里、事故數、分子、分母、等權均值、中位數、IQR 與分母加權比例。 [行政區等權及分母加權比例](../finding/assets/taipei_spatial_heterogeneity_analysis/04-district-profiles.png)

| 行政區 | 有效里／總里 | 觀測起 | 符合／分母 | 等權 | 中位數 | IQR | 分母加權 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 中山區 | 42/42 | 5741 | 3352/5741 | 59.54% | 60.42% | 7.02% | 58.39% |
| 中正區 | 31/31 | 4308 | 2861/4306 | 65.84% | 68.12% | 13.87% | 66.44% |
| 信義區 | 41/41 | 4192 | 2151/4192 | 53.87% | 55.00% | 14.42% | 51.31% |
| 內湖區 | 39/39 | 4052 | 2503/4051 | 62.54% | 64.52% | 15.10% | 61.79% |
| 北投區 | 42/42 | 2964 | 1781/2961 | 59.84% | 62.11% | 16.94% | 60.15% |
| 南港區 | 20/20 | 1884 | 1189/1883 | 62.26% | 61.47% | 10.46% | 63.14% |
| 士林區 | 51/51 | 4088 | 2589/4087 | 59.24% | 63.33% | 17.11% | 63.35% |
| 大同區 | 25/25 | 3089 | 1970/3088 | 64.15% | 65.38% | 9.62% | 63.80% |
| 大安區 | 53/53 | 4809 | 3041/4808 | 64.40% | 65.48% | 12.17% | 63.25% |
| 文山區 | 43/43 | 3102 | 1808/3098 | 62.15% | 65.38% | 15.67% | 58.36% |
| 松山區 | 33/33 | 2709 | 1613/2708 | 60.35% | 59.55% | 10.67% | 59.56% |
| 萬華區 | 36/36 | 3274 | 2041/3274 | 61.84% | 64.14% | 18.61% | 62.34% |

### 14. 行政區內及區間變異拆解

九項皆為完整有效 456 里。每里等權，區間平方和用各區有效里數加權。區間占比為 4.32% 至 41.12%，側撞最高，九項均以區內變異為多。以容差 1e−12 驗證總和恆等式，未作 ANOVA 推論。 [區內及區間描述性變異](../finding/assets/taipei_spatial_heterogeneity_analysis/05-district-variance.png)

| 特徵 | 總 SS | 區內 SS | 區間 SS | 區間比例 |
| --- | --- | --- | --- | --- |
| 早尖峰 | 1.542710 | 1.448579 | 0.094132 | 6.10% |
| 晚尖峰 | 1.326748 | 1.269395 | 0.057352 | 4.32% |
| 深夜 | 1.169360 | 1.057457 | 0.111904 | 9.57% |
| 週末 | 1.743455 | 1.644858 | 0.098597 | 5.66% |
| 路口附近 | 6.939027 | 6.520276 | 0.418751 | 6.03% |
| 追撞 | 2.002757 | 1.677871 | 0.324885 | 16.22% |
| 側撞 | 3.254438 | 1.916202 | 1.338237 | 41.12% |
| 人車代理 | 1.578135 | 1.424227 | 0.153908 | 9.75% |
| 多人受傷 | 3.287883 | 2.827219 | 0.460663 | 14.01% |

### 15. 低有效分母的地理分布

S0 合併期 A2 最小分母 1–4 有 3 里：大安區群英里（6300300037）、士林區公館里（6301100044）、士林區平等里（6301100048）。該二元指標的 Queen I=0.175，2024 獨立有 11 里、I=0.115。標記稀少，集中度對定義和個別里敏感。

各期間、各特徵的分母最小值、中位數、平均、P95、最大、零值及 1–4 里碼已存表。2025 公館里 0 起，十項分母均 0。 [事故數、分母及極小分母里](../finding/assets/taipei_spatial_heterogeneity_analysis/06-denominators.png) · [主要事故比例年度對照](../finding/assets/taipei_spatial_heterogeneity_analysis/18-year-levels.png)

### 16. 極端比例行政里地理診斷

大安區群英里合併期寬鬆路口 4/4，士林區公館里多人受傷 1/1，士林區平等里寬鬆路口 1/4。三里地圖定位與分子、分母可回查。分母小時單起事件可大幅改變估計。

### 17. 各候選門檻樣本及事故保留率

下表列 A2。A1 在這三期間六門檻的實際保留里碼均與 A2 相同。加完整有效條件的事故數門檻對照皆一致。單用事故數在 2025 門檻 0 另保留零有效分母的公館里。36 組皆與 Unit 3.1 保留里數、事故數一致。

| 期間 | 門檻 | 里數 | 事故數 | 里數率 | 事故率 | 保留／排除 km² | 面積率 | Queen 組件／孤立 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pooled | 0 | 456 | 44,212 | 100.00% | 100.00% | 268.55／0.00 | 100.00% | 4／3 |
| Pooled | 5 | 453 | 44,203 | 99.34% | 99.98% | 260.26／8.29 | 96.91% | 4／3 |
| Pooled | 10 | 450 | 44,185 | 98.68% | 99.94% | 253.91／14.64 | 94.55% | 4／3 |
| Pooled | 20 | 434 | 43,939 | 95.18% | 99.38% | 244.56／23.99 | 91.07% | 5／3 |
| Pooled | 30 | 404 | 43,211 | 88.60% | 97.74% | 211.55／57.00 | 78.78% | 5／3 |
| Pooled | 50 | 333 | 40,367 | 73.03% | 91.30% | 138.38／130.17 | 51.53% | 7／5 |
| 2024 | 0 | 456 | 21,920 | 100.00% | 100.00% | 268.55／0.00 | 100.00% | 4／3 |
| 2024 | 5 | 445 | 21,891 | 97.59% | 99.87% | 252.35／16.20 | 93.97% | 4／3 |
| 2024 | 10 | 432 | 21,789 | 94.74% | 99.40% | 230.90／37.65 | 85.98% | 5／3 |
| 2024 | 20 | 374 | 20,951 | 82.02% | 95.58% | 159.88／108.67 | 59.53% | 5／4 |
| 2024 | 30 | 290 | 18,896 | 63.60% | 86.20% | 128.16／140.39 | 47.72% | 10／9 |
| 2024 | 50 | 160 | 13,853 | 35.09% | 63.20% | 87.94／180.61 | 32.75% | 12／5 |
| 2025 | 0 | 455 | 22,292 | 99.78% | 100.00% | 266.75／1.80 | 99.33% | 4／3 |
| 2025 | 5 | 451 | 22,282 | 98.90% | 99.96% | 254.24／14.31 | 94.67% | 4／3 |
| 2025 | 10 | 433 | 22,150 | 94.96% | 99.36% | 241.04／27.51 | 89.75% | 4／3 |
| 2025 | 20 | 373 | 21,277 | 81.80% | 95.45% | 185.89／82.66 | 69.22% | 5／4 |
| 2025 | 30 | 291 | 19,262 | 63.82% | 86.41% | 125.22／143.33 | 46.63% | 8／5 |
| 2025 | 50 | 175 | 14,728 | 38.38% | 66.07% | 91.58／176.97 | 34.10% | 8／3 |

### 18. 各門檻面積及行政區涵蓋

合併期 A2 ≥50 時，北投區里數保留率最低（24/42，57.14%），士林區面積占比最低（28.00%）。保留與排除組的設籍密度中位數分別為 25,690 與 31,054 人/km²。面積以未改動固定里層級面積加總。各期間逐區的里、事故及面積涵蓋可查完整表。 [各區與全市面積、事故保留率](../finding/assets/taipei_spatial_heterogeneity_analysis/10-selection-coverage.png)

### 19. 各門檻空間連通性

合併期 Queen 從 4 分量及 3 孤立里，到 ≥50 成為 7 分量及 5 孤立里。保留圖的孤立里與分量隨門檻變化，各權重完整診斷包括實際里碼。 [合併期門檻地圖](../finding/assets/taipei_spatial_heterogeneity_analysis/07-selection-pooled.png) · [2024 獨立門檻地圖](../finding/assets/taipei_spatial_heterogeneity_analysis/08-selection-2024.png) · [2025 描述性門檻地圖](../finding/assets/taipei_spatial_heterogeneity_analysis/09-selection-2025.png)

## D. Spatial Autocorrelation

### 20. 各事故特徵 Global Moran’s I

S0 合併期主 Queen 各項有效 n=453、S_W=453，先排除同一組 3 個孤立里。理論排列期望為 −1/452。I 由中心化比例與列標準化權重按公式計算。

| 特徵 | I | 期望 | 排列平均 | 排列 SD | 雙尾 p | BH q | n |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 早尖峰 | 0.091320 | -0.002212 | -0.000608 | 0.030537 | 0.004 | 0.00450 | 453 |
| 晚尖峰 | 0.062387 | -0.002212 | -0.001710 | 0.030124 | 0.040 | 0.04000 | 453 |
| 深夜 | 0.192943 | -0.002212 | -0.001757 | 0.029237 | 0.001 | 0.00129 | 453 |
| 週末 | 0.108809 | -0.002212 | -0.002292 | 0.029667 | 0.001 | 0.00129 | 453 |
| 路口附近 | 0.278143 | -0.002212 | -0.000960 | 0.029779 | 0.001 | 0.00129 | 453 |
| 追撞 | 0.213956 | -0.002212 | -0.002606 | 0.030169 | 0.001 | 0.00129 | 453 |
| 側撞 | 0.401904 | -0.002212 | -0.001816 | 0.031027 | 0.001 | 0.00129 | 453 |
| 人車代理 | 0.182036 | -0.002212 | -0.002207 | 0.028469 | 0.001 | 0.00129 | 453 |
| 多人受傷 | 0.180104 | -0.002212 | -0.002838 | 0.028956 | 0.001 | 0.00129 | 453 |
| 嚴格路口 | 0.271274 | -0.002212 | -0.001897 | 0.030089 | 0.001 | 另報 | 453 |

### 21. 探索性排列結果

每特徵 NumPy `default_rng(34034)`，999 次全樣本排列。以理論 −1/(n−1) 為中心，雙尾依 |I−期望|，Monte Carlo p=(1+同等或更極端次數)/1,000。輸出另含排列分位數，只反映參考排列分布。

### 22. 多重比較校正及推論限制

Benjamini–Hochberg 家族限合併期主 Queen 九項 A2；嚴格路口單列探索性 p。年、配對規格、權重與門檻報描述性統計。異質有效分母、相依結構及生成機制使交換性未必成立。p 值供探索，正式政策不以這些 p 值篩選。

### 23. 空間權重敏感度

側撞在四套權重的 I 從 0.396 到 0.431。比較涵蓋權重連結及孤立里樣本改變。 [權重、年度及配對規格的 Moran I](../finding/assets/taipei_spatial_heterogeneity_analysis/12-moran-comparison.png)

| 特徵 | Queen | Queen-like | KNN4 | KNN8 |
| --- | --- | --- | --- | --- |
| 早尖峰 | 0.091320 | 0.088107 | 0.104410 | 0.096804 |
| 晚尖峰 | 0.062387 | 0.080611 | 0.092062 | 0.074583 |
| 深夜 | 0.192943 | 0.193739 | 0.258377 | 0.204661 |
| 週末 | 0.108809 | 0.127868 | 0.096694 | 0.062182 |
| 路口附近 | 0.278143 | 0.276246 | 0.260215 | 0.209137 |
| 追撞 | 0.213956 | 0.220838 | 0.180208 | 0.170288 |
| 側撞 | 0.401904 | 0.417623 | 0.431100 | 0.395963 |
| 人車代理 | 0.182036 | 0.210451 | 0.250914 | 0.175190 |
| 多人受傷 | 0.180104 | 0.183257 | 0.177466 | 0.160256 |
| 嚴格路口 | 0.271274 | 0.276841 | 0.267985 | 0.212131 |

### 24. 低分母門檻敏感度

合併期 A2／Queen 相對門檻 0 最大 |ΔI| 為 0.143，出現在最低有效分母 50 的深夜。兩期間、A1／A2、6 門檻及 4 權重共 960 列，列明每特徵有效 N、邊、孤立、分量和 ΔI。這些變化可同時反映樣本組成、接觸圖、比例估計不穩定及地區差異。 [低分母門檻與 Moran I](../finding/assets/taipei_spatial_heterogeneity_analysis/14-threshold-moran.png)

### 25. Spatial lag 與 Moran 散點圖

路口、追撞、人車碰撞代理、深夜與多人受傷使用同一方法計算 WX。圖的兩軸以同一均值中心化，保留逐里 x、WX 與斜率。S_W=n 時直線斜率與 I 的恆等式已逐項核對。 [五項 Moran 散點圖](../finding/assets/taipei_spatial_heterogeneity_analysis/13-lags.png)

## E. Spatial and Temporal Sensitivity

### 26. S0–S1 逐里差異

S1−S0 十比例的最大逐里絕對差為 12.59 個百分點（早尖峰，松山區復源里（6300100031））。逐里表含剖面座標、分母、事故數和絕對差。地圖差異供定位，原因須另有事故紀錄支持。 [S1−S0 逐里差值](../finding/assets/taipei_spatial_heterogeneity_analysis/15-s1-minus-s0.png)

| 比較 | 特徵 | 單位 | 平均絕對差 | P95 | 最大 | 最大里 | 事故數前→後 | 有效分母前→後 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1-S0 | 觀測事故（起） | 起 | 1.91 | 8.00 | 70.00 | 信義區新仁里（6300200005） | 325→395 | 325→395 |
| S1-S0 | 路口附近 | 百分點 | 0.37 | 1.91 | 8.14 | 中正區愛國里（6300500016） | 93→143 | 93→143 |
| S1-S0 | 多人受傷 | 百分點 | 0.30 | 1.63 | 10.19 | 松山區福成里（6300100034） | 23→29 | 23→29 |
| S1-S0 | A1 最小有效分母（起） | 起 | 1.90 | 8.00 | 70.00 | 信義區新仁里（6300200005） | 325→395 | 325→395 |
| S1-S0 | A2 最小有效分母（起） | 起 | 1.90 | 8.00 | 70.00 | 信義區新仁里（6300200005） | 325→395 | 325→395 |

### 27. S2、S3 補充敏感度

S2／S3 以共同里碼呈現在固定地理；原歷史規格仍使用既有配對。圖表用各特徵相同對稱差值色階比較 S1／S2／S3。 [S2−S0 歷史規格固定地理展示](../finding/assets/taipei_spatial_heterogeneity_analysis/16-s2-minus-s0.png) · [S3−S0 歷史規格固定地理展示](../finding/assets/taipei_spatial_heterogeneity_analysis/17-s3-minus-s0.png)

| 比較 | 特徵 | 單位 | 平均絕對差 | P95 | 最大 | 最大里 | 事故數前→後 | 有效分母前→後 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S2-S0 | 觀測事故（起） | 起 | 2.65 | 10.00 | 31.00 | 中正區黎明里（6300500024） | 455→424 | 455→424 |
| S2-S0 | 路口附近 | 百分點 | 0.96 | 3.18 | 16.67 | 大安區群英里（6300300037） | 4→6 | 4→6 |
| S2-S0 | 多人受傷 | 百分點 | 0.84 | 2.96 | 16.67 | 大安區群英里（6300300037） | 4→6 | 4→6 |
| S2-S0 | A1 最小有效分母（起） | 起 | 2.64 | 10.00 | 31.00 | 中正區黎明里（6300500024） | 455→424 | 455→424 |
| S2-S0 | A2 最小有效分母（起） | 起 | 2.64 | 10.00 | 31.00 | 中正區黎明里（6300500024） | 455→424 | 455→424 |
| S3-S0 | 觀測事故（起） | 起 | 4.03 | 16.25 | 91.00 | 大同區建明里（6300600002） | 131→222 | 131→222 |
| S3-S0 | 路口附近 | 百分點 | 1.18 | 3.77 | 20.81 | 大安區黎和里（6300300048） | 23→70 | 23→70 |
| S3-S0 | 多人受傷 | 百分點 | 1.02 | 3.43 | 16.67 | 大安區群英里（6300300037） | 4→6 | 4→6 |
| S3-S0 | A1 最小有效分母（起） | 起 | 4.03 | 16.25 | 91.00 | 大同區建明里（6300600002） | 131→222 | 131→222 |
| S3-S0 | A2 最小有效分母（起） | 起 | 4.03 | 16.25 | 91.00 | 大同區建明里（6300600002） | 131→222 | 131→222 |

### 28. 2024 與 2025 空間分布差異

年差十大比例共同有效皆為 455 里，公館里 2025 保留 NA。寬鬆路口平均絕對差為 9.40 個百分點，最大 41.15 在士林區東山里（6301100032）。多人受傷最大差 100.00 個百分點，北投區大屯里（6301200041）。逐里表保留兩年事故數及有效分母，差值可受事故觀測組成和估計不確定性影響。 [主要事故比例年度對照](../finding/assets/taipei_spatial_heterogeneity_analysis/18-year-levels.png) · [年度逐里差值](../finding/assets/taipei_spatial_heterogeneity_analysis/19-year-deltas.png) · [年度門檻資格轉移](../finding/assets/taipei_spatial_heterogeneity_analysis/20-year-eligibility.png)

### 29. 寬鬆及嚴格路口地理分布

同分母及包含關係驗證通過。寬鬆減嚴格的逐里中位數為 17.80 個百分點，最大 40.00 在南港區聯成里（6300900015）。Queen I 分別 0.278 及 0.271。完整表列逐行政區及逐里差值。 [寬鬆及嚴格路口](../finding/assets/taipei_spatial_heterogeneity_analysis/03-intersection.png)

### 30. B1／B2／B3 外部都市環境空間分布

B1 有設籍密度、65 歲以上及 0–14 歲比例，B3 有既有版本 OSM 道路密度與主要道路長度比例。B2 五項為可靠辨識分區占固定里總面積，另呈現 Registry 的 `identified_zoning_coverage_share` 和 `uncertain_union_share`。I=0 只表示辨識面積為零。計畫分區與實際土地使用的定義有別。2026 MRT 為補充快照。 [B1 人口及 B3 道路環境](../finding/assets/taipei_spatial_heterogeneity_analysis/21-external.png) · [B2 辨識分區及品質指標](../finding/assets/taipei_spatial_heterogeneity_analysis/22-zoning.png)

| 特徵 | 有效里 | 有效零值 | 中位數 | 最大 |
| --- | --- | --- | --- | --- |
| 設籍人口密度（人/km²） | 456 | 0 | 26999.959963 | 105636.972429 |
| 65 歲以上比例 | 456 | 0 | 0.237070 | 0.341135 |
| 0–14 歲比例 | 456 | 0 | 0.109196 | 0.267821 |
| 道路密度（km/km²） | 456 | 0 | 27.226714 | 48.868213 |
| 主要道路長度比例 | 456 | 238 | 0.000000 | 0.488236 |
| 辨識住宅區 / A | 456 | 41 | 0.303364 | 0.928070 |
| 辨識商業區 / A | 456 | 137 | 0.040421 | 0.693845 |
| 辨識工業區 / A | 456 | 424 | 0.000000 | 0.447537 |
| 辨識文教區 / A | 456 | 219 | 0.002102 | 0.584436 |
| 辨識公園綠地 / A | 456 | 82 | 0.017780 | 0.618745 |
| 可靠辨識 I/A | 456 | 1 | 0.762294 | 0.993972 |
| 不確定 Q/A | 456 | 0 | 0.237706 | 1.000000 |

### 31. C 事故負擔空間分布

有觀測事故數、受傷人數、每起平均受傷人數、年均固定地理密度、原死亡欄及 2–30 日死亡欄。受傷、原死亡及 2–30 日死亡部分缺失分別有 1、12、15 里。R20 判斷不明有 418 起。完整表保留各欄有效事故數與 R20 敏感度和。原死亡欄及 2–30 日死亡欄個別解讀。事故數與面積密度呈現觀測負擔，個人風險需交通暴露。 [C 觀測負擔及分立死亡欄](../finding/assets/taipei_spatial_heterogeneity_analysis/23-burden.png)

## F. Research Implications

### 32. 實際圖表與索引

Notebook 內嵌 23 張正式資料圖。所有地圖使用相同固定框架，保存各比例、差值與診斷色階。

- 01 [固定行政里、行政區及兩種接觸判定](../finding/assets/taipei_spatial_heterogeneity_analysis/01-framework.png)
- 02 [十項合併期比例](../finding/assets/taipei_spatial_heterogeneity_analysis/02-pooled-ratios.png)
- 03 [寬鬆及嚴格路口](../finding/assets/taipei_spatial_heterogeneity_analysis/03-intersection.png)
- 04 [行政區等權及分母加權比例](../finding/assets/taipei_spatial_heterogeneity_analysis/04-district-profiles.png)
- 05 [區內及區間描述性變異](../finding/assets/taipei_spatial_heterogeneity_analysis/05-district-variance.png)
- 06 [事故數、分母及極小分母里](../finding/assets/taipei_spatial_heterogeneity_analysis/06-denominators.png)
- 07 [合併期門檻地圖](../finding/assets/taipei_spatial_heterogeneity_analysis/07-selection-pooled.png)
- 08 [2024 獨立門檻地圖](../finding/assets/taipei_spatial_heterogeneity_analysis/08-selection-2024.png)
- 09 [2025 描述性門檻地圖](../finding/assets/taipei_spatial_heterogeneity_analysis/09-selection-2025.png)
- 10 [各區與全市面積、事故保留率](../finding/assets/taipei_spatial_heterogeneity_analysis/10-selection-coverage.png)
- 11 [空間鄰居數與 Queen 孤立里](../finding/assets/taipei_spatial_heterogeneity_analysis/11-weights.png)
- 12 [權重、年度及配對規格的 Moran I](../finding/assets/taipei_spatial_heterogeneity_analysis/12-moran-comparison.png)
- 13 [五項 Moran 散點圖](../finding/assets/taipei_spatial_heterogeneity_analysis/13-lags.png)
- 14 [低分母門檻與 Moran I](../finding/assets/taipei_spatial_heterogeneity_analysis/14-threshold-moran.png)
- 15 [S1−S0 逐里差值](../finding/assets/taipei_spatial_heterogeneity_analysis/15-s1-minus-s0.png)
- 16 [S2−S0 歷史規格固定地理展示](../finding/assets/taipei_spatial_heterogeneity_analysis/16-s2-minus-s0.png)
- 17 [S3−S0 歷史規格固定地理展示](../finding/assets/taipei_spatial_heterogeneity_analysis/17-s3-minus-s0.png)
- 18 [主要事故比例年度對照](../finding/assets/taipei_spatial_heterogeneity_analysis/18-year-levels.png)
- 19 [年度逐里差值](../finding/assets/taipei_spatial_heterogeneity_analysis/19-year-deltas.png)
- 20 [年度門檻資格轉移](../finding/assets/taipei_spatial_heterogeneity_analysis/20-year-eligibility.png)
- 21 [B1 人口及 B3 道路環境](../finding/assets/taipei_spatial_heterogeneity_analysis/21-external.png)
- 22 [B2 辨識分區及品質指標](../finding/assets/taipei_spatial_heterogeneity_analysis/22-zoning.png)
- 23 [C 觀測負擔及分立死亡欄](../finding/assets/taipei_spatial_heterogeneity_analysis/23-burden.png)

### 33. 三種空間證據的意義

異質性描述行政里間與區間的分布差；自相關描述明定鄰接下的相似度；樣本選擇描述門檻改變地理表示的程度。三者合讀能說明研究樣本限制，分群可辨識性、空間因果及鄰里都市環境相同仍需各自證據。

### 34. 後續方法候選決策

| 問題 | 本單元證據 | 候選處理 |
| --- | --- | --- |
| 事故空間異質性 | 最大區間 SS 占比 41.1%（side_collision_ratio） | 保留行政里層級，並列區內與區間描述。 |
| 各特徵空間自相關 | 主要比例最大 Queen I=0.402（side_collision_ratio） | 解讀逐特徵強度；探索性 p 值與效應量分列。 |
| 權重定義敏感性 | 該特徵四權重 I 範圍 0.396 至 0.431 | 並列接觸與 KNN 診斷，保留取樣變動與權重原始定義。 |
| 低分母空間分布 | A2 分母 1–4 有 3 里，Queen 指標 I=0.175 | 以地圖和二值描述互補，注意罕見標記。 |
| 排除後地理代表性 | A2 ≥50 保留 333 里，面積 51.5%、觀測 91.3% | 將區域、面積、人口密度及連通性代價並列評估。 |
| 比例估計 | 有效分母 1–4 的極端比例與門檻誘導圖有明示診斷。 | Unit 3.5 比較原比例與候選平滑及可靠度口徑。 |
| 逐里配對風險 | S1−S0 比例最大絕對差 12.6%，松山區復源里 | 按里碼、分子分母與原事故數查閱逐里表。 |
| 未來群組地圖 | 連接關係依權重改變，行政區內外異質性並存。 | 保留非空間限制 K-means；地圖供解讀，座標、空間滯後、環境及負擔置於模型輸入之外。 |
| 群間比較與空間相依 | 異質分母和鄰接關係會影響交換性。 | 保留空間相依限制；A1 主候選、A2 補充、PCA 較低優先；各項政策待審查。 |

### 35. Route B 獨立 2024-only 結果

2024 S0 為 456 里、21,920 起，Queen 主樣本有效 453 里。側撞 I=0.270。A2 ≥5 保留 445 里；≥50 保留 160 里、63.20% 事故及 32.75% 面積，Queen 有 12 分量。保留候選比較及該年度分母／權重證據。2025 和合併期供描述與時間外比較，既有 2025 接觸已揭露。固定地理缺可證實的事前快照身分。

| 2024 特徵 | Queen I | KNN4 I | KNN8 I |
| --- | --- | --- | --- |
| 早尖峰 | 0.030325 | 0.006743 | 0.042748 |
| 晚尖峰 | 0.050314 | 0.070630 | 0.048896 |
| 深夜 | 0.158153 | 0.176717 | 0.123635 |
| 週末 | 0.036298 | 0.021145 | 0.019744 |
| 路口附近 | 0.235129 | 0.213225 | 0.155274 |
| 追撞 | 0.154407 | 0.113281 | 0.110275 |
| 側撞 | 0.270197 | 0.290643 | 0.262010 |
| 人車代理 | 0.094740 | 0.117788 | 0.075231 |
| 多人受傷 | 0.095354 | 0.104888 | 0.122243 |
| 嚴格路口 | 0.216866 | 0.224265 | 0.151344 |

### 36. 候選 Research Finding

研究問題為事故組成地理異質性是否足以支援後續群組地理解讀。臺北市 S0 合併期側撞比例的行政區間占總變異 41.12%，區內占 58.88%（456 里）。鄰接 Queen I=0.402（453 里），較兩尖峰高。支持在後續群組圖保留行政區內差異與空間相依；受事故觀測、不同分母、地理版本與權重定義限制。依 FINDING-RULES.md 保留候選，等待學生審查。 [區內及區間描述性變異](../finding/assets/taipei_spatial_heterogeneity_analysis/05-district-variance.png) · [權重、年度及配對規格的 Moran I](../finding/assets/taipei_spatial_heterogeneity_analysis/12-moran-comparison.png)

### 37. Unit 3.5 比例估計交接

優先分開有效零及零分母，評估小分母比例的抽樣不確定性、原比例／平滑方案與低分母旗標。合併期與 2024 獨立比較樣本代表性及配對敏感性。評估 A1、A2 增列多人受傷及窄寬路口的依賴，保留 C 來源重疊限制。正式估計與方法選擇待學生同意。

## G. Deliverables and Acceptance

### 38. Notebook 完整執行結果

既有 `.venv/Scripts/python.exe`／DSSI Urban Crash 乾淨核心完整執行 8 個 code cells，內嵌 23 張 PNG、保存表格和實際執行序。Notebook 僅以相對路徑解析正式研究檔。

### 39. 獨立數值重現

使用 CSV `DictReader`、Shapely 純量比對、`math.dist`、原邊直接加總及獨立排列。核對 12 里碼集合、4 套原圖、8 個可手算幾何或矩陣案例、240 個 I、10 項 999 次排列、9 項 SS、36 資格樣本、144 門檻子圖及 24,168 筆逐里差值。核對 row-standardization、自身鄰接、缺失與孤立里。獨立核驗程式與執行紀錄置於本機暫存 `data/temp/unit34_spatial/`。

### 40. 新增及修改檔案、大小及必要 SHA-256

主要數值成果 hash 列於下表，Notebook 及圖檔 hash 為本次輸出快照。每次執行的 Notebook 輸出 bytes 可因執行 metadata 變化。

| 檔案 | bytes | 本次 SHA-256 |
| --- | --- | --- |
| [taipei_spatial_heterogeneity_analysis.ipynb](../finding/taipei_spatial_heterogeneity_analysis.ipynb) | 14,072,841 | `18cee91349a2a956f235368030f04266be1d106139b9d14d385cb9cd04c3bdda` |
| [taipei_spatial_heterogeneity_support.py](../finding/taipei_spatial_heterogeneity_support.py) | 32,297 | `1158f77290f3306043a5fdac017ee4e16746462779789b537f3d95f830383141` |
| [taipei_spatial_heterogeneity_plots.py](../finding/taipei_spatial_heterogeneity_plots.py) | 21,909 | `d00358caadbce2b62cee5baf36e8329f15d48e48131e928a6bb394615a96c312` |
| [spatial_tables.json](../finding/assets/taipei_spatial_heterogeneity_analysis/spatial_tables.json) | 16,072,989 | `1823bddf9ef96e38cd98bd5461434750a6b63622ccbbaa5cd87de1fa602a8825` |
| [spatial_weights.json](../finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json) | 868,495 | `67423c50a985ab476ae11331f46ffe21a7c468ee7788c0d6c55fef9dacbbf927` |
| [01-framework.png](../finding/assets/taipei_spatial_heterogeneity_analysis/01-framework.png) | 280,990 | `21c7b03c587fbafd14119bec7e62e9c1aeb35acc7f9df0eb43cd40a12d72665d` |
| [02-pooled-ratios.png](../finding/assets/taipei_spatial_heterogeneity_analysis/02-pooled-ratios.png) | 808,764 | `1a947266413d2ad424e9aab6eb5a752dc474e22b5a5458dcf3b50ba28a3ce1ea` |
| [03-intersection.png](../finding/assets/taipei_spatial_heterogeneity_analysis/03-intersection.png) | 362,312 | `622b03eb8ba17297c34628d6cef240aa3e5f10181f37f82b14df9a704573643f` |
| [04-district-profiles.png](../finding/assets/taipei_spatial_heterogeneity_analysis/04-district-profiles.png) | 244,643 | `b76cb49c8e42400ec84d8dbf4254c6b154eb8ed24ec5b3f3387755d844c6f470` |
| [05-district-variance.png](../finding/assets/taipei_spatial_heterogeneity_analysis/05-district-variance.png) | 47,266 | `fb7687ac671b625179b4c5112f3352d3a6d6d80af9981a326a2a633f1b3aad31` |
| [06-denominators.png](../finding/assets/taipei_spatial_heterogeneity_analysis/06-denominators.png) | 363,378 | `5a7e2c140cb4f94602890b9e5a3f1262d64a38fe6d4f2e851a92e18a143e4622` |
| [07-selection-pooled.png](../finding/assets/taipei_spatial_heterogeneity_analysis/07-selection-pooled.png) | 455,431 | `1de38869a5764d7102842c6960fa5ce3d061a753d7ae4eafb59db6a9e0f4b31b` |
| [08-selection-2024.png](../finding/assets/taipei_spatial_heterogeneity_analysis/08-selection-2024.png) | 462,102 | `2a6e2f724086929495748146130057c83e53df0df41d3842087d6b1fc34019db` |
| [09-selection-2025.png](../finding/assets/taipei_spatial_heterogeneity_analysis/09-selection-2025.png) | 461,682 | `4e2625df0e3c2de873832020ad84e5a0642732e9cb8148b125a8a16c997b3a9f` |
| [10-selection-coverage.png](../finding/assets/taipei_spatial_heterogeneity_analysis/10-selection-coverage.png) | 215,128 | `4e800f35497e4370bf760a15174402fc8afad99c532a10012adc72c692f7cdf3` |
| [11-weights.png](../finding/assets/taipei_spatial_heterogeneity_analysis/11-weights.png) | 414,542 | `e03a0f9d4ff133ec285cfb0bf40691e58b68ddbeb379bc385e82c9d3c7b217eb` |
| [12-moran-comparison.png](../finding/assets/taipei_spatial_heterogeneity_analysis/12-moran-comparison.png) | 161,158 | `560e91cbc646de4751547fc70fe55b9d83fe2b199a9a067a2a38438d73a95d99` |
| [13-lags.png](../finding/assets/taipei_spatial_heterogeneity_analysis/13-lags.png) | 231,711 | `e2bdd2c0a7d8d2312e0dd0e69ce8bc1fcc9c5519216c89344a7d3bd0ad1c9a2d` |
| [14-threshold-moran.png](../finding/assets/taipei_spatial_heterogeneity_analysis/14-threshold-moran.png) | 138,204 | `e2302ff784b09e6fe2c4ff0865e1daf6c57121b582cd8c618da46b0f0e2b428f` |
| [15-s1-minus-s0.png](../finding/assets/taipei_spatial_heterogeneity_analysis/15-s1-minus-s0.png) | 669,079 | `aaf97d87a096a0692463f8f471f8a623cbc4e613f79163475a07d96c73ef9048` |
| [16-s2-minus-s0.png](../finding/assets/taipei_spatial_heterogeneity_analysis/16-s2-minus-s0.png) | 736,995 | `b9d592f69d6bce00021c1f217cd162a387f75e8d333fdd83165a932d1852c5da` |
| [17-s3-minus-s0.png](../finding/assets/taipei_spatial_heterogeneity_analysis/17-s3-minus-s0.png) | 750,116 | `177ed88e92323338a8c0ae5986a9240ff9348c46017cff1bebe94cd413e3185c` |
| [18-year-levels.png](../finding/assets/taipei_spatial_heterogeneity_analysis/18-year-levels.png) | 837,009 | `5a5997d1bdb385b0be756ebb8244828dc40728d42ba749384cd44d68056ac588` |
| [19-year-deltas.png](../finding/assets/taipei_spatial_heterogeneity_analysis/19-year-deltas.png) | 852,923 | `b85bd193fb4916ba4c13b59a1c5ae191770ae05253f3feb57ef30b73087a8b38` |
| [20-year-eligibility.png](../finding/assets/taipei_spatial_heterogeneity_analysis/20-year-eligibility.png) | 450,652 | `8d73486fe4b1d7dee3ffea4fc343b3170772e8b925425264d002e27c671129f2` |
| [21-external.png](../finding/assets/taipei_spatial_heterogeneity_analysis/21-external.png) | 428,940 | `fe3358e1275762a748472c42f43d49db95a0b6df9a5f4307412f36cb201aa1c4` |
| [22-zoning.png](../finding/assets/taipei_spatial_heterogeneity_analysis/22-zoning.png) | 560,530 | `e0d6f8ca36f3305c568ad891051373ca7fb3435d8d5e13efbf303b664e984061` |
| [23-burden.png](../finding/assets/taipei_spatial_heterogeneity_analysis/23-burden.png) | 479,728 | `abbab70ea5724f64b69f9b42a23fbb426a2291cf6e6e68e5d2b5f08e8abee5b8` |
| [PROJECT.md](../PROJECT.md) | 266,923 | `cc3ad94ba8d4adeaaac674b379f2dce37f520ef0160db9dba0899b474b892a1e` |
| 本完成報告 | 41,281 | 自述檔案 |

### 41. PROJECT.md 更新摘要

更新現行進度、分工、限制及 3.3 報告層級審查。新增 3.4 地理、權重、樣本、方法證據與 3.5 交接。既有研究紀錄保留。 [PROJECT.md](../PROJECT.md)

### 42. Chapter 0–2 及 Unit 3.1–3.3 成果保護

比對執行前 277 個原有追蹤及未追蹤非 raw 檔案 hash 均相同，`PROJECT.md` 是唯一獲授權的既有檔修改。固定地理五件原始配套、兩個地理 CSV、正式資料與前序固定交接版本另逐件核對。

### 43. Git 最終狀態

分支為 `main`，HEAD 和本機快取 `origin/main` 仍為 `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`，暫存區為空。工作區有既存 3.3 未追蹤成果及其 PROJECT 改動，加上本次新增 29 個交付檔與 PROJECT 紀錄。Git 操作均為本地唯讀。

### 44. 實際成員貢獻及人工驗收

三位學生保留共同作者及預定 DA／DE／PM 角色。本地由 Codex 協助實作、運算與驗證。成員個別成果、人工驗收、PM 審查與 Git 提交仍待據實登錄。

### 45. 尚未確定的研究政策

保留比例平滑、正式低分母政策、A1/A2、寬嚴路口、尺度／區塊權重、降維和分群規格待研究。座標、滯後、B 與 C 的用途按 D 原版限制。

### 46. 研究及交付限制

固定地理的跨年法定適用性、不同分母的交換性、交通暴露缺失、碰撞類型代理、外部資料年份與品質、R20 傷亡語義及源資料發布限制均保留。Mode B 原件及 113 項依賴、來源授權與跨機器條件以既有交付紀錄為準。

### 47. Acceptance Criteria 逐項核對

| 項 | 驗收項目 | 本地結果 |
| --- | --- | --- |
| 1 | Chapter 2 五項固定輸出 | 通過 |
| 2 | Unit 3.1–3.3 九項固定交接 | 通過 |
| 3 | 地理版本與 CRS | 通過 |
| 4 | 456 里連接 | 通過 |
| 5 | 地理品質限制 | 通過 |
| 6 | 權重可重現 | 通過 |
| 7 | 鄰接／孤立／對稱／列權重 | 通過 |
| 8 | 十項比例圖 | 通過 |
| 9 | 行政區統計 | 通過 |
| 10 | 總平方和分解 | 通過 |
| 11 | 低分母空間位置 | 通過 |
| 12 | 門檻一致性 | 通過 |
| 13 | 地理代表性與連通性 | 通過 |
| 14 | Global Moran I | 通過 |
| 15 | 權重敏感度 | 通過 |
| 16 | 排列與交換性 | 通過 |
| 17 | 空間滯後 | 通過 |
| 18 | S0–S3 差值 | 通過 |
| 19 | 年度差值 | 通過 |
| 20 | B1／B2／B3／C | 通過 |
| 21 | Route A／B 隔離 | 通過 |
| 22 | 實際資料圖表 | 通過 |
| 23 | 乾淨核心 | 通過 |
| 24 | 獨立數值重現 | 通過 |
| 25 | PROJECT.md | 通過 |
| 26 | 正式成果保護 | 通過 |
| 27 | 正式方法候選狀態 | 通過 |
| 28 | Git 唯讀 | 通過 |
| 29 | Unit 3.5 技術條件 | 通過 |

### 48. 是否具備進入 Unit 3.5 的技術條件

具備本地技術條件。Unit 3.4 交付後等待學生審查，下一單元尚未開始。
