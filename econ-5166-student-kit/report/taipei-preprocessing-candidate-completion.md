# Unit 3.6 — Preprocessing & Candidate Selection Completion Report

2026-11-30｜Mode A 與固定地理｜本地技術完成，待學生審查。

[正式 Notebook](../finding/taipei_preprocessing_candidate_selection.ipynb) · [候選索引](../finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json) · [診斷表](../finding/assets/taipei_preprocessing_candidate_selection/preprocessing_diagnostics.json) · [候選矩陣](../finding/assets/taipei_preprocessing_candidate_selection/candidate_feature_matrices.csv.gz) · [2024 凍結契約](../finding/assets/taipei_preprocessing_candidate_selection/route_b_2024_frozen_pipeline.json) · [PROJECT.md](../PROJECT.md)

## A. Execution Context

### 1. 執行摘要

完成兩路線各 10 核心及 8 追加候選，連同門檻固定、跨年和配對規格共 80 組矩陣。S0 合併期 M03 到 M04 的配對距離 Spearman 為 0.9132，5 近鄰平均重疊 72.19%。完成獨立重算、PCA 診斷及 D 原版候選交接。

### 2. 教師規範、skills 及模板

依 AGENTS.md、README.md、FINDING-RULES.md、PROJECT.md，套用 stat-analysis、data-preparation、maintain-project-context。使用課程 `template-stat-analysis.ipynb` 結構及前序 Notebook 慣例，保留 Background、作者、日期、版本、十列預覽、摘要及實際表圖。

### 3. 團隊分工及實際貢獻

詹明翰（DA）預定主責候選、尺度與距離；謝子詮（DE）協作資料、分母、契約；曾翊涵（PM）審查方法範圍、規範與成果。三人為共同作者。Codex 協助實作、執行與獨立技術複核。個別實際貢獻及人工驗收待確認。

### 4. Git 起始狀態

`main` 工作區及暫存區乾淨，HEAD 與快取 origin/main 為 `c0c20e7aba095b3bdea2de98975541a390d242e1`。唯讀檢查該提交含 3.3–3.5，先前 `ec8b5a1` 含 3.1／3.2，`931377e` 為 Chapter 2 基準。Chapter 0–2 Push 是學生提供的訊息，3.3–3.5 遠端即時狀況待核對。

### 5. Chapter 2 及 Unit 3.1–3.5 版本核對

Analysis-ready validator 通過。原分析資料的 schema、Registry、nullable dtype、`__MISSING__` 契約保留。下表包括五正式輸出、二十前序交接及七地理輸入。

| 固定檔案 | 已核對 SHA-256 |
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
| finding/taipei_low_count_proportion_estimation.ipynb | `c1f9ed6e8c84d4a3c03a22c11863d8b187b10ba957201eab58e98497f340c694` |
| finding/taipei_low_count_proportion_support.py | `3d63861a7dd1d353c6cdfe044c5782cc5ab94fa901663d74df4e7f7de6649cd5` |
| finding/taipei_low_count_proportion_plots.py | `444523adc146fd5924e0a863c5e447caf52a011e3888c052068defac71265f39` |
| finding/assets/taipei_low_count_proportion_estimation/candidate_proportion_estimates.csv.gz | `95d427e5ec7683eedc00e0d89f13eee288683304b4166b6e0c5d1a2aed349dcf` |
| finding/assets/taipei_low_count_proportion_estimation/candidate_prior_parameters.json | `367e046d8c5a4cf5ec7a8af76518cff73f505f8d593bf0536d396b9adb413182` |
| finding/assets/taipei_low_count_proportion_estimation/proportion_estimation_tables.json | `a821a82fd8970fd890116a4e13902c85afe9084a376a602a5b797ae513bdad76` |
| data/raw/G97_A_CAVLGE_P.shp | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| data/raw/G97_A_CAVLGE_P.shx | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| data/raw/G97_A_CAVLGE_P.dbf | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| data/raw/G97_A_CAVLGE_P.prj | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| data/raw/G97_A_CAVLGE_P.cpg | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| data/processed/taipei_village_base.csv | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| data/processed/village_crosswalk.csv | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |

## B. Candidate Data and Pipeline Design

### 6. Unit 3.5 候選比例資料稽核

固定雜湊、分子／分母、原比例、估計範圍、先驗 ID、狀態及邏輯旗標逐列校驗。糖廍里持續納入固定骨架；2025 公館里零分母維持原比例及估計 NA。各方法資料獨立組成行政里矩陣。

### 7. 273,600 列完整性

逐鍵核對 Route、規格、期間、里碼、特徵、方法唯一。每組均有 456 里、十比例、十方法。

| 路線 | 規格 | 期間 | 列數 | ok | 零分母 | 違規旗標列 |
| --- | --- | --- | --- | --- | --- | --- |
| A | S0 | Pooled | 45600 | 45600 | 0 | 0 |
| A | S1 | Pooled | 45600 | 45600 | 0 | 0 |
| A | S2 | Pooled | 45600 | 45600 | 0 | 0 |
| A | S3 | Pooled | 45600 | 45600 | 0 | 0 |
| B | S0 | 2024 | 45600 | 45600 | 0 | 6 |
| B | S0 | 2025 | 45600 | 45500 | 100 | 12 |

### 8. Route A／B

A 使用 S0 Pooled 擬合，S1 必要、S2／S3 補充。B 僅以 S0 2024 設定與擬合，保存順序、證據、參數與 hash 後才讀 2025 候選值。2025 是依該年實際觀測計數和既定先驗的時間外轉換。

### 9. A1、A2 及替代路口

A1 為八項、A2 加多人受傷。兩組嚴格版本替代寬鬆路口欄，位置與其它特徵順序各依索引。

| 特徵組 | 順序 |
| --- | --- |
| A1 | 早尖峰、晚尖峰、深夜、週末、路口及附近、追撞、側撞、人車代理 |
| A2 | 早尖峰、晚尖峰、深夜、週末、路口及附近、追撞、側撞、人車代理、多人受傷 |
| A1-strict | 早尖峰、晚尖峰、深夜、週末、嚴格路口、追撞、側撞、人車代理 |
| A2-strict | 早尖峰、晚尖峰、深夜、週末、嚴格路口、追撞、側撞、人車代理、多人受傷 |

### 10. 比例估計候選

直接使用 Unit 3.5 Raw、區塊相容、EB、固定 m=5/10/20。m=50/100 保留既有高強度證據；Laplace／Jeffreys 僅作既有單變量證據。替代地理規格的固定先驗情境按 x、n 與同一已驗證先驗用純公式應用。

### 11. 區塊相容先驗強度

時段 10、碰撞 20、路口 10、週末及多人受傷 5。採 Unit 3.5 已存在的研究者候選配置。原紀錄不足以區分事前指定或受驗證結果啟發，也欠足以證實獨立最佳強度的資訊。

### 12. T0、T5、T10 與涵蓋

原比例有效、各欄原始分母有效及最小分母達門檻；T0 要求完整。T20/30/50 只作壓力診斷。依 3.1 數量、3.4/3.5 里碼與固定面積核對。

| 路線 | 期間 | 門檻 | 有效里 | 事故 | 事故率 | 面積率 |
| --- | --- | --- | --- | --- | --- | --- |
| A | Pooled | 0 | 456 | 44212 | 100.00% | 100.00% |
| A | Pooled | 5 | 453 | 44203 | 99.98% | 96.91% |
| A | Pooled | 10 | 450 | 44185 | 99.94% | 94.55% |
| A | Pooled | 20 | 434 | 43939 | 99.38% | 91.07% |
| A | Pooled | 30 | 404 | 43211 | 97.74% | 78.78% |
| A | Pooled | 50 | 333 | 40367 | 91.30% | 51.53% |
| B | 2024 | 0 | 456 | 21920 | 100.00% | 100.00% |
| B | 2024 | 5 | 445 | 21891 | 99.87% | 93.97% |
| B | 2024 | 10 | 432 | 21789 | 99.40% | 85.98% |
| B | 2024 | 20 | 374 | 20951 | 95.58% | 59.53% |
| B | 2024 | 30 | 290 | 18896 | 86.20% | 47.72% |
| B | 2024 | 50 | 160 | 13853 | 63.20% | 32.75% |
| B | 2025 | 0 | 455 | 22292 | 100.00% | 99.33% |
| B | 2025 | 5 | 451 | 22282 | 99.96% | 94.67% |
| B | 2025 | 10 | 433 | 22150 | 99.36% | 89.75% |
| B | 2025 | 20 | 373 | 21277 | 95.45% | 69.22% |
| B | 2025 | 30 | 291 | 19262 | 86.41% | 46.63% |
| B | 2025 | 50 | 175 | 14728 | 66.07% | 34.10% |

### 13. 正式前處理 Pipeline

依序採路線與規格、原始資格、候選估計、特徵及順序、邏輯缺失、擬合適用尺度、轉換、乘上權重平方根、選擇性 PCA、輸出。各擬合保留參數指紋，資料矩陣與資格骨架分立。 [候選前處理流程與年度隔離](../finding/assets/taipei_preprocessing_candidate_selection/01-workflow.png)

### 14. 十項核心規格

兩路線各自擬合，均先採 T0。正式模型仍待決策。

| ID | 比例 | 特徵組 | 尺度 | 權重 | 門檻 | 目的 |
| --- | --- | --- | --- | --- | --- | --- |
| M01 | 原比例 | A1 | 原尺度 | 特徵等權 | 0 | 原比例原尺度基準 |
| M02 | 原比例 | A1 | StandardScaler | 特徵等權 | 0 | 原比例標準化基準 |
| M03 | 區塊相容 | A1 | StandardScaler | 特徵等權 | 0 | 主候選：相容平滑與特徵等權 |
| M04 | 區塊相容 | A1 | StandardScaler | 區塊等權 | 0 | 主候選：相容平滑與區塊等權 |
| M05 | 區塊相容 | A1 | RobustScaler | 特徵等權 | 0 | Robust／Standard 尺度敏感度 |
| M06 | EB | A1 | StandardScaler | 特徵等權 | 0 | EB 比例估計敏感度 |
| M07 | 區塊相容 | A2 | StandardScaler | 特徵等權 | 0 | 多人受傷特徵敏感度 |
| M08 | 區塊相容 | A2 | StandardScaler | 區塊等權 | 0 | A2 區塊等權敏感度 |
| M09 | 區塊相容 | A1-strict | StandardScaler | 特徵等權 | 0 | 點位較窄的路口定義 |
| M10 | 區塊相容 | A1 | 原尺度 | 特徵等權 | 0 | 平滑比例的原尺度基準 |

### 15. 額外敏感度

每路線八個限量候選。另以同 ID 加應用 variant 保存固定 T0、替代空間規格及 2025，比較角色由資料契約區分。

| ID | 比例 | 特徵組 | 尺度 | 權重 | 門檻 | 目的 |
| --- | --- | --- | --- | --- | --- | --- |
| M03-T5 | 區塊相容 | A1 | StandardScaler | 特徵等權 | 5 | 原始分母資格與對應樣本重新擬合尺度 |
| M03-T10 | 區塊相容 | A1 | StandardScaler | 特徵等權 | 10 | 原始分母資格與對應樣本重新擬合尺度 |
| M04-T5 | 區塊相容 | A1 | StandardScaler | 區塊等權 | 5 | 原始分母資格與對應樣本重新擬合尺度 |
| M04-T10 | 區塊相容 | A1 | StandardScaler | 區塊等權 | 10 | 原始分母資格與對應樣本重新擬合尺度 |
| M03-Fixed5 | m=5 | A1 | StandardScaler | 特徵等權 | 0 | 固定全市中心強度的單因素比較 |
| M03-Fixed10 | m=10 | A1 | StandardScaler | 特徵等權 | 0 | 固定全市中心強度的單因素比較 |
| M03-Fixed20 | m=20 | A1 | StandardScaler | 特徵等權 | 0 | 固定全市中心強度的單因素比較 |
| M07-Strict | 區塊相容 | A2-strict | StandardScaler | 特徵等權 | 0 | 在保留多人受傷下替代路口定義 |

## C. Scaling and Weighting

### 16. 原比例原尺度

合併期 M01 的輸入保留比例單位，平方距離貢獻用本單元實值重算。原尺度可供研究者確認自然變異及平滑後的相對尺度。 [原比例、平滑及兩種標準化](../finding/assets/taipei_preprocessing_candidate_selection/02-scale.png)

| 特徵 | 平均 | SD | IQR | 最小／最大 | 平方距離占比 |
| --- | --- | --- | --- | --- | --- |
| 早尖峰 | 0.1494 | 0.0582 | 0.0699 | 0.0000／0.4000 | 7.89% |
| 晚尖峰 | 0.1431 | 0.0540 | 0.0648 | 0.0000／0.3333 | 6.78% |
| 深夜 | 0.0896 | 0.0507 | 0.0545 | 0.0000／0.4000 | 5.98% |
| 週末 | 0.2258 | 0.0619 | 0.0754 | 0.0000／0.4333 | 8.91% |
| 路口及附近 | 0.6113 | 0.1235 | 0.1423 | 0.0000／1.0000 | 35.48% |
| 追撞 | 0.1254 | 0.0663 | 0.0868 | 0.0000／0.3621 | 10.24% |
| 側撞 | 0.1914 | 0.0846 | 0.1088 | 0.0000／0.4722 | 16.64% |
| 人車代理 | 0.1009 | 0.0589 | 0.0677 | 0.0000／0.4615 | 8.07% |

### 17. 平滑比例原尺度

合併期 M10 的輸入保留比例單位，平方距離貢獻用本單元實值重算。原尺度可供研究者確認自然變異及平滑後的相對尺度。 [原比例、平滑及兩種標準化](../finding/assets/taipei_preprocessing_candidate_selection/02-scale.png)

| 特徵 | 平均 | SD | IQR | 最小／最大 | 平方距離占比 |
| --- | --- | --- | --- | --- | --- |
| 早尖峰 | 0.1496 | 0.0455 | 0.0603 | 0.0440／0.2960 | 8.10% |
| 晚尖峰 | 0.1457 | 0.0418 | 0.0561 | 0.0327／0.2790 | 6.82% |
| 深夜 | 0.0905 | 0.0409 | 0.0488 | 0.0158／0.3318 | 6.52% |
| 週末 | 0.2251 | 0.0542 | 0.0698 | 0.0500／0.4028 | 11.48% |
| 路口及附近 | 0.6135 | 0.0976 | 0.1216 | 0.2464／0.8310 | 37.20% |
| 追撞 | 0.1334 | 0.0484 | 0.0624 | 0.0360／0.3063 | 9.15% |
| 側撞 | 0.1944 | 0.0611 | 0.0832 | 0.0660／0.3743 | 14.58% |
| 人車代理 | 0.0960 | 0.0397 | 0.0482 | 0.0142／0.2403 | 6.14% |

### 18. StandardScaler 參數及結果

主候選使用 scikit-learn ddof=0。依訓練里分別保存 mean、variance、scale、n_samples、特徵次序與軟體版本。非恆定訓練欄位均值約零、變異約一；年度轉換的均值與變異可漂移。

| 候選 | 路線 | 特徵 | mean | var（ddof=0） | scale |
| --- | --- | --- | --- | --- | --- |
| M03 | A | 早尖峰 | 0.149612 | 0.002070 | 0.045494 |
| M03 | A | 晚尖峰 | 0.145724 | 0.001742 | 0.041733 |
| M03 | A | 深夜 | 0.090512 | 0.001666 | 0.040813 |
| M03 | A | 週末 | 0.225130 | 0.002932 | 0.054147 |
| M03 | A | 路口及附近 | 0.613510 | 0.009501 | 0.097471 |
| M03 | A | 追撞 | 0.133394 | 0.002336 | 0.048334 |
| M03 | A | 側撞 | 0.194386 | 0.003724 | 0.061023 |
| M03 | A | 人車代理 | 0.096031 | 0.001569 | 0.039609 |
| M03 | B | 早尖峰 | 0.148475 | 0.002830 | 0.053196 |
| M03 | B | 晚尖峰 | 0.144905 | 0.002226 | 0.047179 |
| M03 | B | 深夜 | 0.090234 | 0.001936 | 0.043996 |
| M03 | B | 週末 | 0.228495 | 0.004466 | 0.066829 |
| M03 | B | 路口及附近 | 0.612100 | 0.008553 | 0.092482 |
| M03 | B | 追撞 | 0.132158 | 0.002065 | 0.045440 |
| M03 | B | 側撞 | 0.198960 | 0.003373 | 0.058081 |
| M03 | B | 人車代理 | 0.092245 | 0.001341 | 0.036624 |

### 19. RobustScaler 參數及結果

M05 使用線性分位數 (25,75)、with_centering=True、with_scaling=True、unit_variance=False。各自訓練的中位數、實際 IQR 與尺度皆保存，未觀察到極小 IQR 的主 Robust 候選。

| 路線 | 特徵 | 中位數 | IQR | 實際尺度 |
| --- | --- | --- | --- | --- |
| A | 早尖峰 | 0.149368 | 0.060269 | 0.060269 |
| A | 晚尖峰 | 0.145104 | 0.056144 | 0.056144 |
| A | 深夜 | 0.086079 | 0.048835 | 0.048835 |
| A | 週末 | 0.220987 | 0.069789 | 0.069789 |
| A | 路口及附近 | 0.623331 | 0.121607 | 0.121607 |
| A | 追撞 | 0.128996 | 0.062420 | 0.062420 |
| A | 側撞 | 0.182962 | 0.083245 | 0.083245 |
| A | 人車代理 | 0.090437 | 0.048176 | 0.048176 |
| B | 早尖峰 | 0.143790 | 0.071329 | 0.071329 |
| B | 晚尖峰 | 0.141203 | 0.061715 | 0.061715 |
| B | 深夜 | 0.084491 | 0.054635 | 0.054635 |
| B | 週末 | 0.223673 | 0.084053 | 0.084053 |
| B | 路口及附近 | 0.619433 | 0.121714 | 0.121714 |
| B | 追撞 | 0.125566 | 0.058602 | 0.058602 |
| B | 側撞 | 0.188242 | 0.077045 | 0.077045 |
| B | 人車代理 | 0.086642 | 0.048437 | 0.048437 |

### 20. 特徵等權距離

每欄權重為 1。以 StandardScaler（ddof=0）轉換 N=456 時，單特徵不重複配對平均平方距離為 2×456/455=2.004396，等於 2×樣本變異（ddof=1）。獨立依完整配對重算。

### 21. 等區塊實際權重

每項 w=p/(G×p_g)，實際乘 sqrt(w)，權重皆正且加總為 p。無二次標準化。

| 候選 | 區塊 | 特徵數 | 每欄 w | 乘數 sqrt(w) | 全區塊距離占比 |
| --- | --- | --- | --- | --- | --- |
| M04 | 時段 | 4 | 0.6667 | 0.8165 | 33.33% |
| M04 | 路口 | 1 | 2.6667 | 1.6330 | 33.33% |
| M04 | 碰撞 | 3 | 0.8889 | 0.9428 | 33.33% |
| M08 | 時段 | 4 | 0.5625 | 0.7500 | 25.00% |
| M08 | 路口 | 1 | 2.2500 | 1.5000 | 25.00% |
| M08 | 碰撞 | 3 | 0.7500 | 0.8660 | 25.00% |
| M08 | 受傷 | 1 | 2.2500 | 1.5000 | 25.00% |

### 22. 各候選特徵距離貢獻

完整表各矩陣存變異、特徵貢獻、平均平方距離與最大最小特徵貢獻差。讀法為不重複配對的單欄 2s²，數值依尺度與方法。 [特徵變異及區塊距離貢獻](../finding/assets/taipei_preprocessing_candidate_selection/03-contributions.png)

### 23. 各候選區塊距離貢獻

以下為同合併期樣本的等權、尺度及區塊來源差異。區塊貢獻描述幾何，每組對後續模型的解釋另待評估。

| 候選 | 時段 | 路口 | 碰撞 | 受傷 | 最大／最小區塊比 |
| --- | --- | --- | --- | --- | --- |
| M01 | 29.57% | 35.48% | 34.95% | NA | 1.20 |
| M02 | 50.00% | 12.50% | 37.50% | NA | 4.00 |
| M03 | 50.00% | 12.50% | 37.50% | NA | 4.00 |
| M04 | 33.33% | 33.33% | 33.33% | NA | 1.00 |
| M05 | 49.67% | 13.17% | 37.16% | NA | 3.77 |
| M06 | 50.00% | 12.50% | 37.50% | NA | 4.00 |
| M07 | 44.44% | 11.11% | 33.33% | 11.11% | 4.00 |
| M08 | 25.00% | 25.00% | 25.00% | 25.00% | 1.00 |
| M09 | 50.00% | 12.50% | 37.50% | NA | 4.00 |
| M10 | 32.93% | 37.20% | 29.87% | NA | 1.25 |

### 24. 相關與變異

各候選保存 Pearson、Spearman、協方差、秩及最大 VIF。正向尺度及權重保有同批估計值的 Pearson 與 Spearman，流程逐一比對。平滑後比例的異質性可能改變，StandardScaler 尺度不等同於原比例異質性。

| 路線 | 候選 | 秩 | 最大 VIF |
| --- | --- | --- | --- |
| A | M02 | 8 | 1.2845 |
| A | M03 | 8 | 1.3279 |
| A | M04 | 8 | 1.3279 |
| A | M06 | 8 | 1.3815 |
| A | M07 | 9 | 1.3303 |
| B | M02 | 8 | 1.1291 |
| B | M03 | 8 | 1.2074 |
| B | M04 | 8 | 1.2074 |
| B | M06 | 8 | 1.2520 |
| B | M07 | 9 | 1.2100 |

## D. Distance and Geometry Diagnostics

### 25. 各候選配對距離分布

歐氏及平方歐氏均取 i<j，保留平均、中位、SD、極值、P5/P25/P75/P95、不同里零距離與 CV。各候選未標準化和 RMS 正規化分布並列。 [原尺度與正規化距離分布](../finding/assets/taipei_preprocessing_candidate_selection/04-distances.png)

| 路線 | ID | 有效里 | 不重複配對 | 歐氏平均 | 歐氏中位 | 平方平均 | CV | 零距離 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | M01 | 456 | 103740 | 0.2722 | 0.2536 | 0.0860 | 0.3999 | 0 |
| A | M02 | 456 | 103740 | 3.7615 | 3.5509 | 16.0352 | 0.3652 | 0 |
| A | M03 | 456 | 103740 | 3.8369 | 3.7418 | 16.0352 | 0.2986 | 0 |
| A | M04 | 456 | 103740 | 3.8005 | 3.6448 | 16.0352 | 0.3319 | 0 |
| A | M05 | 456 | 103740 | 2.9928 | 2.9118 | 9.7777 | 0.3027 | 0 |
| A | M06 | 456 | 103740 | 3.8042 | 3.6585 | 16.0352 | 0.3287 | 0 |
| A | M07 | 456 | 103740 | 4.0895 | 3.9956 | 18.0396 | 0.2805 | 0 |
| A | M08 | 456 | 103740 | 4.0515 | 3.8939 | 18.0396 | 0.3147 | 0 |
| A | M09 | 456 | 103740 | 3.8412 | 3.7571 | 16.0352 | 0.2946 | 0 |
| A | M10 | 456 | 103740 | 0.2139 | 0.2046 | 0.0512 | 0.3442 | 0 |
| B | M01 | 456 | 103740 | 0.3312 | 0.3056 | 0.1287 | 0.4162 | 0 |
| B | M02 | 456 | 103740 | 3.7212 | 3.4641 | 16.0352 | 0.3975 | 0 |
| B | M03 | 456 | 103740 | 3.8534 | 3.7703 | 16.0352 | 0.2827 | 0 |
| B | M04 | 456 | 103740 | 3.8157 | 3.6711 | 16.0352 | 0.3183 | 0 |
| B | M05 | 456 | 103740 | 2.9654 | 2.9007 | 9.5006 | 0.2835 | 0 |
| B | M06 | 456 | 103740 | 3.7886 | 3.6462 | 16.0352 | 0.3423 | 0 |
| B | M07 | 456 | 103740 | 4.1048 | 4.0307 | 18.0396 | 0.2657 | 0 |
| B | M08 | 456 | 103740 | 4.0682 | 3.9354 | 18.0396 | 0.3000 | 0 |
| B | M09 | 456 | 103740 | 3.8552 | 3.7758 | 16.0352 | 0.2809 | 1 |
| B | M10 | 456 | 103740 | 0.2208 | 0.2125 | 0.0537 | 0.3192 | 0 |

### 26. 候選距離結構相似度

先取共同里，兩方法各自除以共同配對的 RMS。該步驟亦保留本來的距離尺度供解讀。保存 Pearson、Spearman、正規化距離差及各里平均距離改變。九個受控比較如下，另存 M03、M01 與 M02 參考比較。 [受控距離對照及近鄰變動](../finding/assets/taipei_preprocessing_candidate_selection/05-controls.png)

| 路線 | 受控比較 | 因素 | 共同 N | Pearson | Spearman | 平均／P95／最大絕對差 |
| --- | --- | --- | --- | --- | --- | --- |
| A | M01 → M02 | 標準化 | 456 | 0.9099 | 0.9109 | 0.1175/0.3091/1.0486 |
| A | M02 → M03 | 比例平滑 | 456 | 0.8260 | 0.8869 | 0.1200/0.2764/1.9275 |
| A | M03 → M04 | 區塊權重 | 456 | 0.9047 | 0.9132 | 0.1033/0.2672/0.8925 |
| A | M03 → M05 | 尺度估計 | 456 | 0.9975 | 0.9975 | 0.0160/0.0412/0.1260 |
| A | M03 → M06 | EB | 456 | 0.7680 | 0.7667 | 0.1521/0.4047/1.4396 |
| A | M03 → M07 | 加入多人受傷 | 456 | 0.9512 | 0.9436 | 0.0580/0.1723/1.0831 |
| A | M07 → M08 | A2 區塊權重 | 456 | 0.8821 | 0.8822 | 0.1129/0.2690/0.8734 |
| A | M03 → M09 | 路口定義 | 456 | 0.9686 | 0.9629 | 0.0466/0.1582/0.5142 |
| A | M03 → M10 | 平滑比例的標準化 | 456 | 0.8631 | 0.8735 | 0.1264/0.3270/1.0273 |
| B | M01 → M02 | 標準化 | 456 | 0.9559 | 0.9476 | 0.0846/0.2286/0.9420 |
| B | M02 → M03 | 比例平滑 | 456 | 0.6283 | 0.7591 | 0.1858/0.4469/3.3437 |
| B | M03 → M04 | 區塊權重 | 456 | 0.8953 | 0.9099 | 0.1040/0.2671/0.9000 |
| B | M03 → M05 | 尺度估計 | 456 | 0.9991 | 0.9991 | 0.0090/0.0233/0.0701 |
| B | M03 → M06 | EB | 456 | 0.7341 | 0.7489 | 0.1624/0.4286/1.9416 |
| B | M03 → M07 | 加入多人受傷 | 456 | 0.9543 | 0.9477 | 0.0572/0.1723/0.7037 |
| B | M07 → M08 | A2 區塊權重 | 456 | 0.8765 | 0.8792 | 0.1114/0.2671/0.7201 |
| B | M03 → M09 | 路口定義 | 456 | 0.9579 | 0.9522 | 0.0511/0.1730/0.6716 |
| B | M03 → M10 | 平滑比例的標準化 | 456 | 0.8887 | 0.8967 | 0.1068/0.2798/0.8392 |

### 27. Feature-space nearest neighbors

各矩陣以事故特徵歐氏距離求 5／10 個不同里，自身移除，固定字串里碼順序解決精確並列。近鄰表示特徵相似，地理相鄰由既有 Unit 3.4 另外描述。

### 28. 近鄰集合重疊及變動

共同樣本兩方法比較。重疊率為交集除以 k，Jaccard 分母為聯集。完整資料含中位、P5、P95、每里及重疊最小的里。

| 路線 | 受控比較 | 5 近鄰平均 | 5 Jaccard | 10 近鄰平均 |
| --- | --- | --- | --- | --- |
| A | M01 → M02 | 64.12% | 0.4980 | 66.97% |
| A | M02 → M03 | 80.57% | 0.7050 | 84.19% |
| A | M03 → M04 | 72.19% | 0.5912 | 73.11% |
| A | M03 → M05 | 93.42% | 0.8922 | 93.97% |
| A | M03 → M06 | 62.72% | 0.4914 | 65.70% |
| A | M03 → M07 | 61.93% | 0.4836 | 66.75% |
| A | M07 → M08 | 62.54% | 0.4836 | 65.00% |
| A | M03 → M09 | 65.18% | 0.5145 | 70.09% |
| A | M03 → M10 | 64.47% | 0.5026 | 66.56% |
| B | M01 → M02 | 68.86% | 0.5513 | 72.54% |
| B | M02 → M03 | 70.22% | 0.5796 | 73.79% |
| B | M03 → M04 | 71.05% | 0.5819 | 73.18% |
| B | M03 → M05 | 96.45% | 0.9408 | 96.36% |
| B | M03 → M06 | 59.30% | 0.4560 | 63.82% |
| B | M03 → M07 | 63.07% | 0.4954 | 67.08% |
| B | M07 → M08 | 63.11% | 0.4879 | 65.81% |
| B | M03 → M09 | 61.75% | 0.4794 | 67.81% |
| B | M03 → M10 | 66.05% | 0.5221 | 68.49% |

### 29. 低分母及極端里

逐候選保留群英、公館、平等、最小分母 1–4，以及離中心最遠的其他里。完整資料列原比例、平滑比例、各欄 Wilson 寬、兩階段座標、中心距離、5／10 近鄰距離及刪去一里對平均平方距離的描述性影響。下表以合併期三里為例；各候選距離經本身 RMS 轉為可描述相對量。 [低分母行政里的特徵空間位置](../finding/assets/taipei_preprocessing_candidate_selection/06-extremes.png)

| 候選 | 里 | 最小分母 | 中心距離／RMS | 平均 5 近鄰距離／RMS |
| --- | --- | --- | --- | --- |
| M01 | 群英里 | 4 | 1.8136 | 1.2461 |
| M01 | 公館里 | 1 | 2.5019 | 1.5527 |
| M01 | 平等里 | 4 | 1.7458 | 0.9666 |
| M02 | 群英里 | 4 | 1.6828 | 1.2289 |
| M02 | 公館里 | 1 | 2.0337 | 1.5500 |
| M02 | 平等里 | 4 | 1.6567 | 1.1236 |
| M03 | 群英里 | 4 | 0.5534 | 0.3437 |
| M03 | 公館里 | 1 | 0.2774 | 0.2309 |
| M03 | 平等里 | 4 | 0.5694 | 0.3726 |
| M04 | 群英里 | 4 | 0.6023 | 0.3328 |
| M04 | 公館里 | 1 | 0.3166 | 0.2147 |
| M04 | 平等里 | 4 | 0.6163 | 0.3481 |
| M05 | 群英里 | 4 | 0.5605 | 0.3468 |
| M05 | 公館里 | 1 | 0.2788 | 0.2295 |
| M05 | 平等里 | 4 | 0.5761 | 0.3715 |
| M06 | 群英里 | 4 | 0.2301 | 0.2242 |
| M06 | 公館里 | 1 | 0.0845 | 0.1930 |
| M06 | 平等里 | 4 | 0.2235 | 0.2178 |

### 30. PCA 解釋變異

兩路線各自在 M03 StandardScaler 結果擬合 full SVD、whiten=False。以下列累積變異；解釋變異 80%／90% 都需 6／7 個成分。 [PCA 解釋變異、距離及重建](../finding/assets/taipei_preprocessing_candidate_selection/09-pca.png)

| 路線 | 擬合期間 | N | PC1 | PC2 | PC3 | PC4 | PC5 | PC6 | PC7 | PC8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Pooled | 456 | 21.12% | 40.25% | 54.68% | 67.39% | 77.62% | 86.15% | 93.96% | 100.00% |
| B | 2024 | 456 | 19.40% | 36.93% | 51.22% | 64.27% | 75.19% | 84.69% | 92.87% | 100.00% |

### 31. PCA 距離保留

完整成分保持原候選歐氏距離，降至 6 或 7 維會改變局部近鄰。

| 路線 | 維度 | 距離 Spearman | 平均 5 近鄰重疊 | 最大原距離誤差 |
| --- | --- | --- | --- | --- |
| A | 6 | 0.9550 | 55.61% | 2.967111 |
| A | 7 | 0.9837 | 73.99% | 2.192305 |
| A | 8 | 1.0000 | 100.00% | 0.000000 |
| B | 6 | 0.9487 | 51.36% | 2.775865 |
| B | 7 | 0.9775 | 70.18% | 2.401801 |
| B | 8 | 1.0000 | 100.00% | 0.000000 |

### 32. PCA 重建與研究解釋性

各列為指定成分數重建 M03 的 RMSE。成分線性組合含正負係數，符號可一起反轉。列 PC1 最大三項絕對 loading 供解讀。

| 路線 | 維度 | 重建 RMSE | PC1 最大三項絕對 loading |
| --- | --- | --- | --- |
| A | 6 | 0.372124 | 週末 0.478、深夜 0.471、側撞 -0.433 |
| A | 7 | 0.245749 | 週末 0.478、深夜 0.471、側撞 -0.433 |
| A | 8 | 0.000000 | 週末 0.478、深夜 0.471、側撞 -0.433 |
| B | 6 | 0.391305 | 側撞 0.444、人車代理 -0.437、早尖峰 0.424 |
| B | 7 | 0.267030 | 側撞 0.444、人車代理 -0.437、早尖峰 0.424 |
| B | 8 | 0.000000 | 側撞 0.444、人車代理 -0.437、早尖峰 0.424 |

### 33. PCA 候選判斷

保留 8 維 M03 與 PCA 診斷資料。6／7 維的降幅有限，仍有近鄰改變，加上前序低冗餘證據，暫列補充診斷而維持原維度建模候選。

## E. Sensitivity and Temporal Separation

### 34. T0、T5、T10 敏感度

M03/M04 在各自有效樣本保存門檻覆蓋、平均距離、極端里與區塊占比。固定 T0 參數後比較共同里，距離與近鄰相同；母體比較、事故數與地理涵蓋則反映樣本移除。 [門檻、覆蓋及擬合選擇](../finding/assets/taipei_preprocessing_candidate_selection/07-thresholds.png)

| 路線 | ID | 門檻 | 原 N → 候選 N | 事故保留率 | 面積保留率 | 共同距離 Spearman |
| --- | --- | --- | --- | --- | --- | --- |
| A | M03-T5 | 5 | 456 → 453 | 99.98% | 96.91% | 1.000000 |
| A | M03-T10 | 10 | 456 → 450 | 99.94% | 94.55% | 1.000000 |
| A | M04-T5 | 5 | 456 → 453 | 99.98% | 96.91% | 1.000000 |
| A | M04-T10 | 10 | 456 → 450 | 99.94% | 94.55% | 1.000000 |
| B | M03-T5 | 5 | 456 → 445 | 99.87% | 93.97% | 1.000000 |
| B | M03-T10 | 10 | 456 → 432 | 99.40% | 85.98% | 1.000000 |
| B | M04-T5 | 5 | 456 → 445 | 99.87% | 93.97% | 1.000000 |
| B | M04-T10 | 10 | 456 → 432 | 99.40% | 85.98% | 1.000000 |

### 35. 固定 Scaler 與重新擬合

固定與重擬使用同一門檻樣本及同一比例估計，以下為尺度效應。完整表亦保存區塊、距離幅度、各里與原始有效樣本。

| 路線 | ID | 共同 N | 最大中心差 | 最大相對尺度差 | 距離 Spearman | 平均 5 近鄰重疊 |
| --- | --- | --- | --- | --- | --- | --- |
| A | M03-T5 | 453 | 0.000220 | 0.28% | 0.999999 | 99.91% |
| A | M03-T10 | 450 | 0.000864 | 0.59% | 0.999986 | 99.47% |
| A | M04-T5 | 453 | 0.000220 | 0.28% | 0.999998 | 99.91% |
| A | M04-T10 | 450 | 0.000864 | 0.59% | 0.999987 | 99.47% |
| B | M03-T5 | 445 | 0.000409 | 1.09% | 0.999959 | 99.19% |
| B | M03-T10 | 432 | 0.001030 | 3.87% | 0.999588 | 97.18% |
| B | M04-T5 | 445 | 0.000409 | 1.09% | 0.999975 | 99.33% |
| B | M04-T10 | 432 | 0.001030 | 3.87% | 0.999750 | 97.31% |

### 36. S0–S1 必要敏感度

以共同里比較 M02/M03/M04，固定 S0 比例先驗與 Scaler、替代規格 Unit 3.5 原有估計加重擬 Scaler，以及替代規格同樣本下固定對重擬。後兩規格為原有歷史配對對照。 [空間配對規格的候選敏感度](../finding/assets/taipei_preprocessing_candidate_selection/08-specification.png)

| 替代規格 | 候選 | 比較變體 | 共同 N | Spearman | 5 近鄰重疊 |
| --- | --- | --- | --- | --- | --- |
| S1 | M02 | spec_fixed | 456 | 0.9899 | 85.48% |
| S1 | M02 | spec_refit | 456 | 0.9899 | 85.53% |
| S1 | M02 | spec_fixed_vs_refit | 456 | 1.0000 | 99.47% |
| S1 | M03 | spec_fixed | 456 | 0.9853 | 85.18% |
| S1 | M03 | spec_refit | 456 | 0.9853 | 84.87% |
| S1 | M03 | spec_fixed_vs_refit | 456 | 1.0000 | 99.17% |
| S1 | M04 | spec_fixed | 456 | 0.9867 | 85.75% |
| S1 | M04 | spec_refit | 456 | 0.9867 | 85.57% |
| S1 | M04 | spec_fixed_vs_refit | 456 | 1.0000 | 99.30% |

### 37. S2、S3 補充敏感度

以共同里比較 M02/M03/M04，固定 S0 比例先驗與 Scaler、替代規格 Unit 3.5 原有估計加重擬 Scaler，以及替代規格同樣本下固定對重擬。後兩規格為原有歷史配對對照。 [空間配對規格的候選敏感度](../finding/assets/taipei_preprocessing_candidate_selection/08-specification.png)

| 替代規格 | 候選 | 比較變體 | 共同 N | Spearman | 5 近鄰重疊 |
| --- | --- | --- | --- | --- | --- |
| S2 | M02 | spec_fixed | 456 | 0.9768 | 69.96% |
| S2 | M02 | spec_refit | 456 | 0.9768 | 69.56% |
| S2 | M02 | spec_fixed_vs_refit | 456 | 0.9999 | 98.25% |
| S2 | M03 | spec_fixed | 456 | 0.9696 | 69.74% |
| S2 | M03 | spec_refit | 456 | 0.9697 | 69.65% |
| S2 | M03 | spec_fixed_vs_refit | 456 | 0.9999 | 98.95% |
| S2 | M04 | spec_fixed | 456 | 0.9743 | 69.43% |
| S2 | M04 | spec_refit | 456 | 0.9744 | 69.47% |
| S2 | M04 | spec_fixed_vs_refit | 456 | 0.9999 | 98.86% |
| S3 | M02 | spec_fixed | 456 | 0.9686 | 65.18% |
| S3 | M02 | spec_refit | 456 | 0.9686 | 65.13% |
| S3 | M02 | spec_fixed_vs_refit | 456 | 0.9999 | 98.29% |
| S3 | M03 | spec_fixed | 456 | 0.9574 | 64.91% |
| S3 | M03 | spec_refit | 456 | 0.9575 | 64.61% |
| S3 | M03 | spec_fixed_vs_refit | 456 | 1.0000 | 99.34% |
| S3 | M04 | spec_fixed | 456 | 0.9613 | 64.96% |
| S3 | M04 | spec_refit | 456 | 0.9613 | 65.00% |
| S3 | M04 | spec_fixed_vs_refit | 456 | 1.0000 | 98.99% |

### 38. Route B 2024-only 候選評估

18 個候選的先驗／尺度、順序、門檻與推薦證據只依 2024。2024 M03 到 M04 的距離 Spearman 0.9099，5 近鄰 71.05%。B 的區塊等權是獨立的研究候選。

### 39. 固定 2024 前處理參數

2024 凍結檔內含候選順序、限量敏感度、全部 fit ID、先驗 IDs、權重、PCA 診斷和候選摘要。檔案 SHA-256 為 `255776ea972b4bd1ec1285813ee4a6c196b56deaf53d4fc0ef616073237da3f5`；方法證據 SHA-256 為 `b61587f74f8b4edb42d05d8ec7b8dbccf3333eb9184712060077329efeacbf70`。流程寫檔並驗 hash 後讀取 2025 候選列，2025 依凍結檔重載參數。 [凍結契約](../finding/assets/taipei_preprocessing_candidate_selection/route_b_2024_frozen_pipeline.json)

### 40. 2025 固定參數應用

各候選使用同一組 2024 prior、Scaler、權重、次序、門檻。均值變動屬時間外描述，2025 公館里維持缺失且保留整個資格骨架。 [Route B 固定 2024 轉換](../finding/assets/taipei_preprocessing_candidate_selection/10-frozen-2025.png)

| ID | 2024 有效 | 2025 有效 | 共同里 | 維度 | 2025 範圍 |
| --- | --- | --- | --- | --- | --- |
| M01 | 456 | 455 | 455 | 8 | 0.000／1.000 |
| M02 | 456 | 455 | 455 | 8 | -4.510／14.492 |
| M03 | 456 | 455 | 455 | 8 | -3.802／4.501 |
| M04 | 456 | 455 | 455 | 8 | -6.209／4.068 |
| M05 | 456 | 455 | 455 | 8 | -2.949／3.730 |
| M06 | 456 | 455 | 455 | 8 | -4.265／5.996 |
| M07 | 456 | 455 | 455 | 9 | -3.802／4.501 |
| M08 | 456 | 455 | 455 | 9 | -5.703／6.293 |
| M09 | 456 | 455 | 455 | 8 | -2.791／4.501 |
| M10 | 456 | 455 | 455 | 8 | 0.015／0.828 |
| M03-T5 | 445 | 451 | 445 | 8 | -3.774／4.454 |
| M03-T10 | 432 | 433 | 422 | 8 | -3.769／4.483 |
| M04-T5 | 445 | 451 | 445 | 8 | -6.163／4.045 |
| M04-T10 | 432 | 433 | 422 | 8 | -6.154／4.034 |
| M03-Fixed5 | 456 | 455 | 455 | 8 | -3.965／5.135 |
| M03-Fixed10 | 456 | 455 | 455 | 8 | -3.802／4.501 |
| M03-Fixed20 | 456 | 455 | 455 | 8 | -3.497／4.536 |
| M07-Strict | 456 | 455 | 455 | 9 | -2.791／4.501 |

### 41. 年度資格及參數隔離

18 組年度轉換的參數 ID 與 2024 一致；獨立重新套公式。每候選記錄有效交集與不同年份各自資格。已保留研究者曾接觸 2025 的限制；固定方法後的 2025 觀測事故型態對照屬時間外描述。

## F. Research Method Implications

### 42. 圖表及主要觀察

各統計圖來自固定資料與已驗證候選，流程圖標示為方法架構。等區塊使單欄路口的距離占比明顯提高。PCA 全維距離保留，但降維會移動局部鄰里。

- [候選前處理流程與年度隔離](../finding/assets/taipei_preprocessing_candidate_selection/01-workflow.png)
- [原比例、平滑及兩種標準化](../finding/assets/taipei_preprocessing_candidate_selection/02-scale.png)
- [特徵變異及區塊距離貢獻](../finding/assets/taipei_preprocessing_candidate_selection/03-contributions.png)
- [原尺度與正規化距離分布](../finding/assets/taipei_preprocessing_candidate_selection/04-distances.png)
- [受控距離對照及近鄰變動](../finding/assets/taipei_preprocessing_candidate_selection/05-controls.png)
- [低分母行政里的特徵空間位置](../finding/assets/taipei_preprocessing_candidate_selection/06-extremes.png)
- [門檻、覆蓋及擬合選擇](../finding/assets/taipei_preprocessing_candidate_selection/07-thresholds.png)
- [空間配對規格的候選敏感度](../finding/assets/taipei_preprocessing_candidate_selection/08-specification.png)
- [PCA 解釋變異、距離及重建](../finding/assets/taipei_preprocessing_candidate_selection/09-pca.png)
- [Route B 固定 2024 轉換](../finding/assets/taipei_preprocessing_candidate_selection/10-frozen-2025.png)
- [兩路線的候選評估摘要](../finding/assets/taipei_preprocessing_candidate_selection/11-method-summary.png)

### 43. 原比例與平滑的取捨

原比例揭露觀測構成，平滑降低低分母邊界的影響並調整距離。本單元 M02／M03 距離 Spearman A 0.8869、B 0.7591；2024 前處理對比例估計更敏感。Unit 3.5 驗證支持保留平滑候選，仍需對照 raw。

### 44. StandardScaler 與 RobustScaler 的取捨

Robust 使用中位數及 IQR，實際距離排序與 Standard 在兩路線分別為 0.9975、0.9991，5 近鄰重疊 93.42%、96.45%。用 M05 檢查尺度敏感度，各欄尺度依 IQR，個別極端里仍需圖表診斷。

### 45. 特徵等權與區塊等權的取捨

M03 的 A1 依特徵數配置距離貢獻，時段 50%、路口 12.5%、碰撞 37.5%。M04 將三者改為各約三分之一，兼顧研究區塊平衡，也提升路口相對權重。兩者並列檢查解釋與距離。

### 46. A1 與 A2 的取捨

A1 保留主優先候選，A2 檢查多人受傷補充；加入多人受傷會改變鄰里，與 Dataset C 的傷亡量也有來源重疊。外部 B／C 一概用於後續比較。

### 47. 寬鬆與嚴格路口的取捨

M03／M09 的平均 5 近鄰重疊 A 65.18%、B 61.75%。距離排序相近時，局部集合仍有變動；保留嚴格路口與 A2-strict 替代。

### 48. Route A 候選建議

M03、M04 為主優先候選，M01、M02 為必要原比例基準，以實測幾何、保留樣本、比例驗證及定義限制作並列。每路線採自身資料。 [兩路線的候選評估摘要](../finding/assets/taipei_preprocessing_candidate_selection/11-method-summary.png)

| ID | 候選角色 | 有效里 | 面積率 | 對 M03 Spearman | 對 M03 5 近鄰 |
| --- | --- | --- | --- | --- | --- |
| M01 | 必要原比例基準 | 456 | 100.00% | 0.8132 | 59.21% |
| M02 | 必要原比例基準 | 456 | 100.00% | 0.8869 | 80.57% |
| M03 | 主優先候選 | 456 | 100.00% | 1.0000 | 100.00% |
| M04 | 主優先候選 | 456 | 100.00% | 0.9132 | 72.19% |
| M05 | 限量敏感度比較 | 456 | 100.00% | 0.9975 | 93.42% |
| M06 | 限量敏感度比較 | 456 | 100.00% | 0.7667 | 62.72% |
| M07 | 限量敏感度比較 | 456 | 100.00% | 0.9436 | 61.93% |
| M08 | 限量敏感度比較 | 456 | 100.00% | 0.7418 | 39.91% |
| M09 | 限量敏感度比較 | 456 | 100.00% | 0.9629 | 65.18% |
| M10 | 限量敏感度比較 | 456 | 100.00% | 0.8735 | 64.47% |
| M03-T5 | 限量敏感度比較 | 453 | 96.91% | 1.0000 | 99.91% |
| M03-T10 | 限量敏感度比較 | 450 | 94.55% | 1.0000 | 99.47% |
| M04-T5 | 限量敏感度比較 | 453 | 96.91% | 0.9129 | 72.10% |
| M04-T10 | 限量敏感度比較 | 450 | 94.55% | 0.9135 | 72.22% |
| M03-Fixed5 | 限量敏感度比較 | 456 | 100.00% | 0.9747 | 87.06% |
| M03-Fixed10 | 限量敏感度比較 | 456 | 100.00% | 0.9964 | 92.02% |
| M03-Fixed20 | 限量敏感度比較 | 456 | 100.00% | 0.9830 | 88.55% |
| M07-Strict | 限量敏感度比較 | 456 | 100.00% | 0.9068 | 50.13% |

### 49. Route B 候選建議

M03、M04 為主優先候選，M01、M02 為必要原比例基準，以實測幾何、保留樣本、比例驗證及定義限制作並列。每路線採自身資料。 [兩路線的候選評估摘要](../finding/assets/taipei_preprocessing_candidate_selection/11-method-summary.png)

| ID | 候選角色 | 有效里 | 面積率 | 對 M03 Spearman | 對 M03 5 近鄰 |
| --- | --- | --- | --- | --- | --- |
| M01 | 必要原比例基準 | 456 | 100.00% | 0.7243 | 57.19% |
| M02 | 必要原比例基準 | 456 | 100.00% | 0.7591 | 70.22% |
| M03 | 主優先候選 | 456 | 100.00% | 1.0000 | 100.00% |
| M04 | 主優先候選 | 456 | 100.00% | 0.9099 | 71.05% |
| M05 | 限量敏感度比較 | 456 | 100.00% | 0.9991 | 96.45% |
| M06 | 限量敏感度比較 | 456 | 100.00% | 0.7489 | 59.30% |
| M07 | 限量敏感度比較 | 456 | 100.00% | 0.9477 | 63.07% |
| M08 | 限量敏感度比較 | 456 | 100.00% | 0.7413 | 39.61% |
| M09 | 限量敏感度比較 | 456 | 100.00% | 0.9522 | 61.75% |
| M10 | 限量敏感度比較 | 456 | 100.00% | 0.8967 | 66.05% |
| M03-T5 | 限量敏感度比較 | 445 | 93.97% | 1.0000 | 99.19% |
| M03-T10 | 限量敏感度比較 | 432 | 85.98% | 0.9996 | 97.18% |
| M04-T5 | 限量敏感度比較 | 445 | 93.97% | 0.9095 | 71.64% |
| M04-T10 | 限量敏感度比較 | 432 | 85.98% | 0.9118 | 72.22% |
| M03-Fixed5 | 限量敏感度比較 | 456 | 100.00% | 0.9565 | 81.58% |
| M03-Fixed10 | 限量敏感度比較 | 456 | 100.00% | 0.9936 | 87.63% |
| M03-Fixed20 | 限量敏感度比較 | 456 | 100.00% | 0.9731 | 82.50% |
| M07-Strict | 限量敏感度比較 | 456 | 100.00% | 0.9022 | 48.51% |

### 50. 必要比較及敏感度

後續取 M01/M02 原比例、M03/M04 主候選及有限敏感度。保留 M05 尺度、M06 EB、M07/M08 受傷內容與權重、M09/M07-Strict 路口、M10 原尺度，並與低門檻及 S1 配對對照。PCA 僅診斷。

### 51. 不適用或失敗候選

本次登錄的矩陣運算失敗 0 組。原 Unit 3.5 的兩個 0.5 中心方法已有邏輯違規，各留單變量證據；強 m=50/100 為壓力證據。2025 零分母等不符合資格依狀態表追蹤。

### 52. 尚未決定的研究政策

最終 A1/A2、路口、比例估計、尺度、權重、分母及模型規格仍待學生審查。距離保留本身僅描述轉換，保留 Unit 3.4 候選 Finding 到 3.7 綜合評估。

### 53. Unit 3.7 優先審查事項

先核對 M03/M04 局部近鄰變化及研究區塊解釋；再並列 M01/M02、A2/strict 與樣本涵蓋。整理 2024 凍結及年度比較限制，供 Chapter 4 依另行授權規劃有限方法。

## G. Deliverables and Acceptance

### 54. Notebook 執行結果

既有 `.venv/Scripts/python.exe`、DSSI Urban Crash 乾淨核心完整執行 7 cells、內嵌 11 張圖與實際輸出；保存可攜式專案相對路徑與固定輸入。

### 55. 獨立數值重現

核對 12 組正式資料、273,600 上游候選比例、80 轉換矩陣、45 組參數、127 共同樣本比較、2 PCA 與 18 年度轉換。以 NumPy 母體變異、中位／IQR、廣播平方差、逐里精確並列排序、特徵權重及共變異特徵值獨立計算，另有 3 個手算案例。浮點比對 rtol=1e−10、atol=1e−11；逐矩陣 SHA 完全吻合。驗證程式留待本機 `data/temp/unit36_preprocessing/`。

### 56. 候選矩陣及參數檔位置

候選長表讀入以 matrix_key、字串里碼、特徵為鍵，依 registry 指定 feature order 寬化。參數 ID 連到 fit IDs、先驗、尺度及權重。原分母與樣本異常在資格表，零分母保持缺失。 [特徵矩陣](../finding/assets/taipei_preprocessing_candidate_selection/candidate_feature_matrices.csv.gz) · [參數](../finding/assets/taipei_preprocessing_candidate_selection/candidate_preprocessing_parameters.json) · [資格](../finding/assets/taipei_preprocessing_candidate_selection/candidate_sample_eligibility.csv) · [登錄契約](../finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json) · [2024 凍結](../finding/assets/taipei_preprocessing_candidate_selection/route_b_2024_frozen_pipeline.json)

### 57. 各矩陣大小、有效里數與維度

候選長表 293,973 列；資格 36,480 列。下表已按矩陣索引列出形狀。

| 矩陣鍵 | 有效里 | 維度 | 長表列 |
| --- | --- | --- | --- |
| A:S0:Pooled:M01:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M02:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M03:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M04:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M05:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M06:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M07:fit | 456 | 9 | 4104 |
| A:S0:Pooled:M08:fit | 456 | 9 | 4104 |
| A:S0:Pooled:M09:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M10:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M03-T5:fit | 453 | 8 | 3624 |
| A:S0:Pooled:M03-T10:fit | 450 | 8 | 3600 |
| A:S0:Pooled:M04-T5:fit | 453 | 8 | 3624 |
| A:S0:Pooled:M04-T10:fit | 450 | 8 | 3600 |
| A:S0:Pooled:M03-Fixed5:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M03-Fixed10:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M03-Fixed20:fit | 456 | 8 | 3648 |
| A:S0:Pooled:M07-Strict:fit | 456 | 9 | 4104 |
| A:S0:Pooled:M03-T5:fixed_T0 | 453 | 8 | 3624 |
| A:S0:Pooled:M03-T10:fixed_T0 | 450 | 8 | 3600 |
| A:S0:Pooled:M04-T5:fixed_T0 | 453 | 8 | 3624 |
| A:S0:Pooled:M04-T10:fixed_T0 | 450 | 8 | 3600 |
| B:S0:2024:M01:fit | 456 | 8 | 3648 |
| B:S0:2024:M02:fit | 456 | 8 | 3648 |
| B:S0:2024:M03:fit | 456 | 8 | 3648 |
| B:S0:2024:M04:fit | 456 | 8 | 3648 |
| B:S0:2024:M05:fit | 456 | 8 | 3648 |
| B:S0:2024:M06:fit | 456 | 8 | 3648 |
| B:S0:2024:M07:fit | 456 | 9 | 4104 |
| B:S0:2024:M08:fit | 456 | 9 | 4104 |
| B:S0:2024:M09:fit | 456 | 8 | 3648 |
| B:S0:2024:M10:fit | 456 | 8 | 3648 |
| B:S0:2024:M03-T5:fit | 445 | 8 | 3560 |
| B:S0:2024:M03-T10:fit | 432 | 8 | 3456 |
| B:S0:2024:M04-T5:fit | 445 | 8 | 3560 |
| B:S0:2024:M04-T10:fit | 432 | 8 | 3456 |
| B:S0:2024:M03-Fixed5:fit | 456 | 8 | 3648 |
| B:S0:2024:M03-Fixed10:fit | 456 | 8 | 3648 |
| B:S0:2024:M03-Fixed20:fit | 456 | 8 | 3648 |
| B:S0:2024:M07-Strict:fit | 456 | 9 | 4104 |
| B:S0:2024:M03-T5:fixed_T0 | 445 | 8 | 3560 |
| B:S0:2024:M03-T10:fixed_T0 | 432 | 8 | 3456 |
| B:S0:2024:M04-T5:fixed_T0 | 445 | 8 | 3560 |
| B:S0:2024:M04-T10:fixed_T0 | 432 | 8 | 3456 |
| B:S0:2025:M01:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M02:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M03:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M04:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M05:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M06:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M07:frozen_2024 | 455 | 9 | 4095 |
| B:S0:2025:M08:frozen_2024 | 455 | 9 | 4095 |
| B:S0:2025:M09:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M10:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M03-T5:frozen_2024 | 451 | 8 | 3608 |
| B:S0:2025:M03-T10:frozen_2024 | 433 | 8 | 3464 |
| B:S0:2025:M04-T5:frozen_2024 | 451 | 8 | 3608 |
| B:S0:2025:M04-T10:frozen_2024 | 433 | 8 | 3464 |
| B:S0:2025:M03-Fixed5:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M03-Fixed10:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M03-Fixed20:frozen_2024 | 455 | 8 | 3640 |
| B:S0:2025:M07-Strict:frozen_2024 | 455 | 9 | 4095 |
| A:S1:Pooled:M02:fixed_S0 | 456 | 8 | 3648 |
| A:S1:Pooled:M02:refit_spec | 456 | 8 | 3648 |
| A:S1:Pooled:M03:fixed_S0 | 456 | 8 | 3648 |
| A:S1:Pooled:M03:refit_spec | 456 | 8 | 3648 |
| A:S1:Pooled:M04:fixed_S0 | 456 | 8 | 3648 |
| A:S1:Pooled:M04:refit_spec | 456 | 8 | 3648 |
| A:S2:Pooled:M02:fixed_S0 | 456 | 8 | 3648 |
| A:S2:Pooled:M02:refit_spec | 456 | 8 | 3648 |
| A:S2:Pooled:M03:fixed_S0 | 456 | 8 | 3648 |
| A:S2:Pooled:M03:refit_spec | 456 | 8 | 3648 |
| A:S2:Pooled:M04:fixed_S0 | 456 | 8 | 3648 |
| A:S2:Pooled:M04:refit_spec | 456 | 8 | 3648 |
| A:S3:Pooled:M02:fixed_S0 | 456 | 8 | 3648 |
| A:S3:Pooled:M02:refit_spec | 456 | 8 | 3648 |
| A:S3:Pooled:M03:fixed_S0 | 456 | 8 | 3648 |
| A:S3:Pooled:M03:refit_spec | 456 | 8 | 3648 |
| A:S3:Pooled:M04:fixed_S0 | 456 | 8 | 3648 |
| A:S3:Pooled:M04:refit_spec | 456 | 8 | 3648 |

### 58. 新增修改檔、大小及 SHA-256

以下 SHA 為本次正式輸出快照。逐矩陣固定指紋可由 registry 追溯。

| 檔案 | bytes | SHA-256 |
| --- | --- | --- |
| [taipei_preprocessing_candidate_selection.ipynb](../finding/taipei_preprocessing_candidate_selection.ipynb) | 1,944,738 | `7210322d98c85277d5868321b040802fe9ce22e65ef0edf0650384d8fb5aa41a` |
| [taipei_preprocessing_candidate_support.py](../finding/taipei_preprocessing_candidate_support.py) | 39,278 | `e8ab91313eef34c2600c0e4530de9e2a3f38c01d3d10d92588af4f66224f9e70` |
| [taipei_preprocessing_candidate_plots.py](../finding/taipei_preprocessing_candidate_plots.py) | 13,547 | `afd6b1ec2b8a700734c41e17cc25a1d1cbedb580531d8dd2a2284649f6a3273b` |
| [candidate_feature_matrices.csv.gz](../finding/assets/taipei_preprocessing_candidate_selection/candidate_feature_matrices.csv.gz) | 3,864,126 | `064c61d309f1f21fc7642017885114aa4b6ba54dadfd76b5ca5d64e7a2ec880a` |
| [candidate_sample_eligibility.csv](../finding/assets/taipei_preprocessing_candidate_selection/candidate_sample_eligibility.csv) | 7,354,673 | `329e0def610e077e9814877e812488ac465824e6e29d8422db0185a39a0aad56` |
| [candidate_preprocessing_parameters.json](../finding/assets/taipei_preprocessing_candidate_selection/candidate_preprocessing_parameters.json) | 445,057 | `39f64a9e641522d6c5a23b7c6b62b6cb2d3f992f51b23f184b0d7947de70fb53` |
| [candidate_pipeline_registry.json](../finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json) | 181,275 | `ce90ffe0db8c92c1795ad40dbfe37614b11849279afff7efbe1eefda2c1a0298` |
| [preprocessing_diagnostics.json](../finding/assets/taipei_preprocessing_candidate_selection/preprocessing_diagnostics.json) | 17,990,389 | `cb2dec73909b563ee97f2e3fd4bcbf390c22ccca4eedd6269029d2f1fe270d07` |
| [route_b_2024_frozen_pipeline.json](../finding/assets/taipei_preprocessing_candidate_selection/route_b_2024_frozen_pipeline.json) | 456,097 | `255776ea972b4bd1ec1285813ee4a6c196b56deaf53d4fc0ef616073237da3f5` |
| [01-workflow.png](../finding/assets/taipei_preprocessing_candidate_selection/01-workflow.png) | 67,398 | `0a6e6584420dcc7211968f4b9a692f81c2611a48df6a6b0ae93b19b8d0c57966` |
| [02-scale.png](../finding/assets/taipei_preprocessing_candidate_selection/02-scale.png) | 151,923 | `cffda7dbf640e026bc7fbc341cbc8efae04525a476e89fa4450c78872efe1be5` |
| [03-contributions.png](../finding/assets/taipei_preprocessing_candidate_selection/03-contributions.png) | 73,240 | `81dadd2fb20d7ed11f42bf31dfa9971fb1681cf3a92558c437797f32d096f463` |
| [04-distances.png](../finding/assets/taipei_preprocessing_candidate_selection/04-distances.png) | 145,715 | `4b48c13360a1605735a094af8e9a46dfbd1e1f176784f06b4f7f8e88e53e11a1` |
| [05-controls.png](../finding/assets/taipei_preprocessing_candidate_selection/05-controls.png) | 72,479 | `ae9befa69adda713134d14114c79b3095ec3ba28f91a66860f622519b33478ec` |
| [06-extremes.png](../finding/assets/taipei_preprocessing_candidate_selection/06-extremes.png) | 121,072 | `19f20153732da06089381e36a2473d1b74786aae4b8a15c90c1350671b81ed71` |
| [07-thresholds.png](../finding/assets/taipei_preprocessing_candidate_selection/07-thresholds.png) | 128,883 | `455cf24e33380625cd53f3c779fca23268fff75a65523e436cd69026c7fc4338` |
| [08-specification.png](../finding/assets/taipei_preprocessing_candidate_selection/08-specification.png) | 108,613 | `1d0d03469187324665f4593552045a2eead11061728e157837384606eebdd539` |
| [09-pca.png](../finding/assets/taipei_preprocessing_candidate_selection/09-pca.png) | 180,045 | `a63e76b89de3c9a0aa491952414f434ea62b895b03c40991ca2fa4839c953fb4` |
| [10-frozen-2025.png](../finding/assets/taipei_preprocessing_candidate_selection/10-frozen-2025.png) | 141,831 | `338209420d77395f2c2571d16bfeb4c0de390885e5db34cfafffefc1f5aa7e82` |
| [11-method-summary.png](../finding/assets/taipei_preprocessing_candidate_selection/11-method-summary.png) | 68,111 | `417a7b4847604b9d7b5238f0f7b0987dca746e069ea522f52cac4f3b35b59796` |
| [PROJECT.md](../PROJECT.md) | 274,378 | `7a2aa6aae5567a61d571f4c8d97be68c18dcf634d67ebcfc6c95f6f825de0c8f` |
| 本完成報告 | 54,311 | 自述檔 |

### 59. PROJECT.md 更新

補記 3.5 技術審查與本機提交、3.6 範圍、資料契約、候選方法、估計權重、距離結果、PCA、年度隔離與 3.7 交接，並登錄候選矩陣及資格。保留先前歷史與團隊資訊。 [PROJECT.md](../PROJECT.md)

### 60. 前序成果保護

前後比對 327 個既有非 raw 檔案 SHA 均一致；唯一授權更新的既有檔為 PROJECT.md。正式輸入、前序交接及固定地理另單獨比對。

### 61. Git 最終狀態

`main`、HEAD 與本機快取 origin/main 仍為 `c0c20e7aba095b3bdea2de98975541a390d242e1`。暫存區空白，工作區包含 `PROJECT.md` 和 21 個本次新增交付檔。僅作 Git 唯讀操作。課程建議提交訊息為 `完成 Unit 3.6 候選前處理與時間隔離`。

### 62. 實際成員貢獻及人工驗收

三位共同作者與預定角色保留。Codex 協助本地編寫、執行及核驗。個別人工貢獻、學生審查、教師驗收及此次提交待據實登錄。

### 63. 研究及交付限制

候選矩陣依有限觀測事故而定。前處理結果受分母、比例估計、特徵定義、事故空間配對及實際事故事實限制。Mode B、來源授權、固定地理法定時效、跨機器和遠端提交驗證依前序紀錄。

### 64. Acceptance Criteria 逐項核對

| 項 | 本地驗收 | 結果 |
| --- | --- | --- |
| 1 | Chapter 2 五項正式輸入 | 通過 |
| 2 | 3.1–3.5 固定交接 | 通過 |
| 3 | 3.5 資料可追溯 | 通過 |
| 4 | 273,600 列主鍵 | 通過 |
| 5 | 分子分母一致 | 通過 |
| 6 | 零分母與缺失 | 通過 |
| 7 | Route A/B 分離 | 通過 |
| 8 | 四特徵組 | 通過 |
| 9 | 候選方法與先驗 ID | 通過 |
| 10 | 相容先驗強度限制 | 通過 |
| 11 | T0／T5／T10 | 通過 |
| 12 | 456 骨架 | 通過 |
| 13 | Pipeline 順序 | 通過 |
| 14 | StandardScaler | 通過 |
| 15 | RobustScaler | 通過 |
| 16 | 等特徵權重 | 通過 |
| 17 | 等區塊權重 | 通過 |
| 18 | sqrt(w) | 通過 |
| 19 | 十個核心候選 | 通過 |
| 20 | 控制變因比較 | 通過 |
| 21 | 敏感度限量 | 通過 |
| 22 | 配對距離與數量 | 通過 |
| 23 | 共同樣本 | 通過 |
| 24 | 近鄰及並列 | 通過 |
| 25 | 極端里 | 通過 |
| 26 | 實際區塊貢獻 | 通過 |
| 27 | PCA | 通過 |
| 28 | 低分母敏感度 | 通過 |
| 29 | S0–S3 | 通過 |
| 30 | 2024-only fit | 通過 |
| 31 | 2025 固定 transform | 通過 |
| 32 | 2025 選擇隔離 | 通過 |
| 33 | 矩陣僅含 A | 通過 |
| 34 | 資料參數可追溯 | 通過 |
| 35 | 實際資料 | 通過 |
| 36 | 乾淨核心 | 通過 |
| 37 | 獨立重現 | 通過 |
| 38 | PROJECT 更新 | 通過 |
| 39 | 前序保護 | 通過 |
| 40 | 候選階段止於前處理 | 通過 |
| 41 | Git 唯讀 | 通過 |
| 42 | 3.7 技術條件 | 通過 |

### 65. Unit 3.7 本地技術條件

候選資料、索引、參數、資格、診斷及凍結證據均可用於 3.7。具備本地技術條件，停在學生審查點。
