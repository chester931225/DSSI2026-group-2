# Unit 4.1 — Clustering Model Design & Baseline Completion Report

2026-11-30｜Mode A｜Unit 4.1 已授權且本地技術完成，等待成果審查。

[正式 Notebook](../finding/taipei_clustering_model_design_baseline.ipynb) · [模型索引](../finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json) · [群中心](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_centers.json) · [逐里指派](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_assignments.csv) · [Unit 4.2 交接](../finding/assets/taipei_clustering_model_design_baseline/unit42_handoff.json)

## A. Execution Context and Authorization

### 1. 執行摘要

學生核准後，S0/T0/A1 的 A、B 分開執行。八組矩陣各建立 K=1 數學基準及 K=2 基準，全部通過最近中心、Inertia、變異拆解、反轉換與固定設定重擬。

### 2. 教師規範、skills 及模板

依 AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md，沿用 stat-analysis、data-preparation 與 maintain-project-context。依 `template-stat-analysis.ipynb` 保留 Background、作者、日期、資料預覽、摘要及實際圖表。

### 3. 團隊分工及實際工作

詹明翰（DA）負責模型、統計及解讀；謝子詮（DE）協助版本、矩陣、品質；曾翊涵（PM）負責範圍、規範及審查。以上是預定分工，三人共同作者。Codex 協助編寫、執行、獨立重擬及核驗，個別成員實際成果待據實登錄。

### 4. Git 起始狀態

`main` 的 HEAD 與本機快取 origin/main 均為 `f2b78de78901aae8de8e37f413f0e34941ca179a`，工作區、暫存區及未追蹤項目皆空。唯讀核對該提交已收錄 3.6／3.7。快取為本機狀態，最新遠端需獨立核對。

### 5. 學生四項核准

2026-11-30 本次附件 §2–2.2 為明確來源。接受 Chapter 3 技術審查、正式採用 Finding 01、核准 Chapter 4 計畫及三補強、授權 Unit 4.1。沒有替其他角色登錄審查或簽名。 [學生核准紀錄](../finding/assets/taipei_clustering_model_design_baseline/chapter4_student_approval.json)

### 6. Research Finding 01 採用

學生正式採用 RQ1 空間異質性 Finding。核准紀錄與 PROJECT.md 登錄，原 Notebook 的 `Pending student review` 保存送審歷史。原資料、數字、圖、例外、MAUP 及可交換性限制皆保留；採用屬描述性研究發現。 [採用登錄](../finding/assets/taipei_clustering_model_design_baseline/finding_status_register.json)

### 7. Chapter 4 核准 Protocol

保留 3.7 Protocol 1.0 SHA `87be1d5f0205a21d722a9dd39ea44ee00998f3c621736fc4959830ac504abd6b`。新附錄版本 `1.0-4.1`、SHA `51f86e6c3d072ae3fcc1a379712ac028902ace1f9248dc7debaccc0934f818bd`，驗證原計畫的初始化、種子及 K 範圍相容。 [核准附錄](../finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.md) · [附錄 JSON](../finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.json)

### 8. 三項方法補強

起點穩定性分開 n_init=1 和 n_init=50；小群保留規模、占比、低分母及後續子樣本診斷；保留「連續異質性或缺乏穩定離散群」的研究結論。正式重抽樣及起點比較留待另行授權。

### 9. Unit 4.1 授權範圍

授權 S0/T0/A1、兩路線、M01–04、K=1 數學及 K=2 K-means。4.2–4.7、2025 指派、Ward、外部比較與完整 K 搜尋維持待另行授權。

### 10. 既有 Readiness Validator 結果

原 CLI 實際通過本地技術檢查。原 3.7 Protocol 及其歷史 pending 狀態保留；原驗證器本身無單元附錄參數。新延伸先保存核准附錄，再沿用同一技術稽核。

### 11. 執行閘門及負向測試

| 欄位 | 實際結果 |
| --- | --- |
| technical_ready | true |
| protocol_approved | true |
| chapter4_execution_authorized | true |
| authorized_unit | 4.1 |
| full_upstream_reproduction_verified | false |

| 失敗測試 | 拒絕原因 | 結果 |
| --- | --- | --- |
| missing_approval | Missing student approval record | 拒絕擬合 |
| approved_protocol_sha_mismatch | SHA-256 mismatch | 拒絕擬合 |
| unauthorized_4.2 | unauthorized Unit 4.2 | 拒絕擬合 |

正式 CLI 請求 Unit 4.2 的退出碼為 2。fixture 置於 data/temp，前序契約未改。 [閘門實際證據](../finding/assets/taipei_clustering_model_design_baseline/execution_readiness.json)

## B. Input and Candidate Matrices

### 12. Chapter 2 與 Chapter 3 固定版本

五項 Chapter 2、3.1–3.6 二十九項、3.7 八項及七地理版本逐檔相符。Route B 方法證據另依既有 canonical JSON contract 計算。

| 檔案 | 固定 SHA-256 |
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
| finding/taipei_preprocessing_candidate_selection.ipynb | `7210322d98c85277d5868321b040802fe9ce22e65ef0edf0650384d8fb5aa41a` |
| finding/taipei_preprocessing_candidate_support.py | `e8ab91313eef34c2600c0e4530de9e2a3f38c01d3d10d92588af4f66224f9e70` |
| finding/taipei_preprocessing_candidate_plots.py | `afd6b1ec2b8a700734c41e17cc25a1d1cbedb580531d8dd2a2284649f6a3273b` |
| finding/assets/taipei_preprocessing_candidate_selection/candidate_feature_matrices.csv.gz | `064c61d309f1f21fc7642017885114aa4b6ba54dadfd76b5ca5d64e7a2ec880a` |
| finding/assets/taipei_preprocessing_candidate_selection/candidate_sample_eligibility.csv | `329e0def610e077e9814877e812488ac465824e6e29d8422db0185a39a0aad56` |
| finding/assets/taipei_preprocessing_candidate_selection/candidate_preprocessing_parameters.json | `39f64a9e641522d6c5a23b7c6b62b6cb2d3f992f51b23f184b0d7947de70fb53` |
| finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json | `ce90ffe0db8c92c1795ad40dbfe37614b11849279afff7efbe1eefda2c1a0298` |
| finding/assets/taipei_preprocessing_candidate_selection/preprocessing_diagnostics.json | `cb2dec73909b563ee97f2e3fd4bcbf390c22ccca4eedd6269029d2f1fe270d07` |
| finding/assets/taipei_preprocessing_candidate_selection/route_b_2024_frozen_pipeline.json | `255776ea972b4bd1ec1285813ee4a6c196b56deaf53d4fc0ef616073237da3f5` |
| finding/taipei_eda_synthesis_and_clustering_readiness.ipynb | `60251d379e131e454fefeae60f108b59ae103892b2cb50c06c3107af283d437c` |
| finding/taipei_village_spatial_heterogeneity_finding.ipynb | `a31a78074aeab5ee88bebceeec45334f7ba12492911e273a7c05dd9d6d493a2a` |
| finding/taipei_eda_synthesis_support.py | `736e37aa43533b78a29e89c7edd3908f861569fa847523b1e72eeef813d7fba3` |
| finding/validate_taipei_clustering_ready.py | `0fd9a3f2a23cfc6b1fd13c73959b41552a917ec90acc1766f068840d3759bf78` |
| finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_synthesis_tables.json | `92a4d995d0cdb5c0f47fe143db21e28de6d4f89c80d19c24866e369b04a8da00` |
| finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.json | `87be1d5f0205a21d722a9dd39ea44ee00998f3c621736fc4959830ac504abd6b` |
| finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.md | `56710f5dd47e982f69bcf5df583c82f8b9c8b8e70cca2f38ca69d0d03b4b28d7` |
| finding/assets/taipei_eda_synthesis_and_clustering_readiness/readiness_validation.json | `99488fa6be30503fac679f08b8178222a02eb265247aa0eaa215496c27e9c4b9` |
| data/raw/G97_A_CAVLGE_P.shp | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| data/raw/G97_A_CAVLGE_P.shx | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| data/raw/G97_A_CAVLGE_P.dbf | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| data/raw/G97_A_CAVLGE_P.prj | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| data/raw/G97_A_CAVLGE_P.cpg | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| data/processed/taipei_village_base.csv | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| data/processed/village_crosswalk.csv | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |

2024-only 方法證據內容指紋 `b61587f74f8b4edb42d05d8ec7b8dbccf3333eb9184712060077329efeacbf70`。

### 13. 八組候選矩陣重建

依固定內容矩陣鍵、里碼序與特徵序從正式長表重建。45 前處理參數與 80 原矩陣結構通過原驗證器；受授權八組另重新讀回指紋。

### 14. 矩陣 SHA-256

| 矩陣鍵 | 內容 SHA-256 | 前處理 ID |
| --- | --- | --- |
| A:S0:Pooled:M01:fit | 9866d60c000c66adb32dd123c1830b8a8e9b5930e288b301968df04b08527a4e | d6bb69d348ed5a813d15bc7f771bc9584fbd658c307a414aa31d7136567e0824 |
| A:S0:Pooled:M02:fit | bd2711f88defd780f53ca70014aafb85e6cce2870ab01f83fb8aba630d323ec8 | 8dd208dc660376f583ff9afd59ea8476abe8ed2d26a29cf2dc4483408e1e1a54 |
| A:S0:Pooled:M03:fit | 21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589 | 669961ee657d6d217767825473449ebf3d1dbc7b9ed4ebd7a9e51932ba0ab7f1 |
| A:S0:Pooled:M04:fit | 7163eb212012cf4e55c02a00d742ef0df7c976136544f1344eba14a9ef42e5c5 | 21f0d54d0a88adbf52934d1df15191e7777384618e2a082f95fc9e02eb6076d3 |
| B:S0:2024:M01:fit | 1e020749676c0b11414722011401fe2d6afc1e0984c2d01b41d5d075842b97b2 | 5071d5bcd6ea1e29453b75fcba4688db774cfc05ed788d45182206f14d6f3755 |
| B:S0:2024:M02:fit | b10fe2f13c24228daecb3f4e12cf1d56775dd111623fed3aabfe6d76b7cc6e8c | 263d9e9dadd0e398fd09fc4d74673db2b6a2dfdc17c93ab9e42520a69e87d22f |
| B:S0:2024:M03:fit | 423c344c5f541e6d841d73a9d9b200ca59a944200331407f9acf253e8578b8b8 | 29d7cf0a9129e175ae23e5bcd1fd50f8fd9bdd98e3ae4e8314d9a50f35ad7f03 |
| B:S0:2024:M04:fit | 8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce | 6b59a6b16847c28187e6f8f14a938f1cc48a549926868c34d32673ee6a5dcef9 |

### 15. 資料形狀

八組均 456×8，數值 float64、全部有限、無未處理 NA、里碼唯一。固定順序與 Unit 3.6 Registry 相符。

### 16. A1 正式順序

| 順序 | 欄位 | 研究特徵 |
| --- | --- | --- |
| 1 | morning_peak_ratio | 早尖峰 |
| 2 | evening_peak_ratio | 晚尖峰 |
| 3 | late_night_ratio | 深夜 |
| 4 | weekend_ratio | 週末 |
| 5 | intersection_ratio | 路口及附近 |
| 6 | rear_end_ratio | 追撞 |
| 7 | side_collision_ratio | 側撞 |
| 8 | pedestrian_collision_ratio | 人車碰撞代理 |

### 17. M01–M04 定義

| 候選 | 比例 | 尺度 | 權重 | 角色 |
| --- | --- | --- | --- | --- |
| M01 | 原始 | 原尺度 | 特徵等權 | 必要基準 |
| M02 | 原始 | Standard | 特徵等權 | 必要基準 |
| M03 | 區塊相容 | Standard | 特徵等權 | 並列主要候選 |
| M04 | 區塊相容 | Standard | 等區塊 | 並列主要候選 |

### 18. 樣本資格及 T0

S0/T0 要求原分母大於零、原比例與候選有效、通過方法與邏輯契約。逐里處理 456 里皆符合，糖廍里正常納入。保留低有效分母及 Wilson 旗標。

### 19. Route A／B 分離

B 先使用 2024 的固定矩陣、種子 37402 及自身群中心。A 後使用合併期、種子 37401。2025 只在技術準備檢查中核對結構、版本及凍結 ID。

### 20. 模型欄位與外部排除

僅固定八項事故組成，比率之外的有效分母、事故數及 Wilson 僅用於基準理解。每里等權，不用 B/C、位置或質量作欄位，也不用樣本權重。

## C. K-means Baseline

### 21. K-means 數學定義

以等里權最小化群內平方歐氏距離 Σ_g Σ_i ||z_i−μ_g||²。群中心為本群成員特徵向量的平均；最近中心最小化個別平方距離。有限起點不保證全域最佳或自然群組。

### 22. 固定模型參數

k-means++，n_init=50，max_iter=300，tol=1e−4，lloyd，copy_x=True，sample_weight=None，seed A=37401、B=37402。tol、Lloyd 及 copy_x 為本單元可重現預設；擬合時數值執行緒限制 1。

| 運算環境 | 實測版本／設定 |
| --- | --- |
| python | 3.12.2 |
| numpy | 2.5.5 |
| scipy | 1.18.1 |
| pandas | 3.1.1 |
| scikit-learn | 1.9.1 |
| threadpoolctl | 3.8.0 |
| fit_thread_limit | 1 |

### 23. K=1 數學基準

直接以 NumPy 整體中心重算每里距離及總平方距離，保存每矩陣 center 與 456 個距離。未使用多群指標。

### 24. TSS 及中心距離

| 模型鍵 | TSS | N×Σ ddof=0 variance | 平均平方距離 | 平均普通距離 |
| --- | --- | --- | --- | --- |
| A-M01-K2 | 19.556631 | 19.556631 | 0.042887 | 0.189475 |
| A-M02-K2 | 3648.000000 | 3648.000000 | 8.000000 | 2.610999 |
| A-M03-K2 | 3648.000000 | 3648.000000 | 8.000000 | 2.696029 |
| A-M04-K2 | 3648.000000 | 3648.000000 | 8.000000 | 2.673608 |
| B-M01-K2 | 29.279482 | 29.279482 | 0.064209 | 0.229055 |
| B-M02-K2 | 3648.000000 | 3648.000000 | 8.000000 | 2.570769 |
| B-M03-K2 | 3648.000000 | 3648.000000 | 8.000000 | 2.711278 |
| B-M04-K2 | 3648.000000 | 3648.000000 | 8.000000 | 2.684384 |

### 25. 八組 K=2 模型

| 路線 | 候選 | N | p | K=1 TSS | K=2 Inertia | 相對下降 | 群組規模 0／1 | 迭代 | 驗證 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | M01 | 456 | 8 | 19.556631 | 15.117232 | 22.70% | 135/321 | 6 | verified |
| A | M02 | 456 | 8 | 3648.000000 | 3193.657454 | 12.45% | 204/252 | 20 | verified |
| A | M03 | 456 | 8 | 3648.000000 | 3164.906748 | 13.24% | 211/245 | 9 | verified |
| A | M04 | 456 | 8 | 3648.000000 | 2846.049022 | 21.98% | 177/279 | 13 | verified |
| B | M01 | 456 | 8 | 29.279482 | 23.980873 | 18.10% | 279/177 | 8 | verified |
| B | M02 | 456 | 8 | 3648.000000 | 3251.025006 | 10.88% | 254/202 | 14 | verified |
| B | M03 | 456 | 8 | 3648.000000 | 3211.155369 | 11.97% | 233/223 | 14 | verified |
| B | M04 | 456 | 8 | 3648.000000 | 2847.388061 | 21.95% | 186/270 | 6 | verified |

### 26. 各模型群中心

八模型各有兩個八維模型空間中心。固定欄序、原標籤、比例反轉換、成員平均及差值均保存。 [透明群中心 JSON](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_centers.json)

### 27. 各模型群組標籤

依 model_id 和村里碼保存 3,648 列，標籤保留原 Cluster 0/1；每模型 456 里。此體系只供基準檢視。 [原始指派 CSV](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_assignments.csv)

### 28. 實際群組數

八組有效群數均為 2。沒有空群、單里群或同中心退化。

### 29. Inertia

依各自模型特徵空間報告，跨座標尺度／權重原值不能判優。獨立兩套公式核對見下段。

### 30. 迭代及收斂

迭代次數 6 至 20，皆低於 300；成員平均與中心在預定容差內，支持近似固定點。沒有從 sklearn 讀取不存在的 converged_ 或推定全域最佳。

### 31. 模型警告及退化

八組正式基準皆無 sklearn 警告、退化與超上限。人工重複點的 ConvergenceWarning 有保存，屬程式測試。

## D. Model Diagnostics

### 32. 最近群中心指派

用每里在兩個固定中心的平方距離檢驗原始標籤，保留等距政策、最近、次近及差值。等距容差採絕對與相對 1e−10，本次無並列。

| 模型 | 驗證里 | 等距里 |
| --- | --- | --- |
| A-M01-K2 | 456 | 0 |
| A-M02-K2 | 456 | 0 |
| A-M03-K2 | 456 | 0 |
| A-M04-K2 | 456 | 0 |
| B-M01-K2 | 456 | 0 |
| B-M02-K2 | 456 | 0 |
| B-M03-K2 | 456 | 0 |
| B-M04-K2 | 456 | 0 |

### 33. 群中心獨立驗證

依最終群成員獨立取平均，保留最大絕對差及 L2。若出現停止條件後重指派造成差異，會保存實際中心與差異並標記審查。

| 模型 | 最大絕對差（0／1） | L2 差（0／1） | 近似固定點 |
| --- | --- | --- | --- |
| A-M01-K2 | 1.110e-16／2.220e-16 | 2.063e-16／2.687e-16 | 是 |
| A-M02-K2 | 2.220e-16／1.110e-16 | 4.552e-16／1.761e-16 | 是 |
| A-M03-K2 | 2.220e-16／2.220e-16 | 2.865e-16／2.709e-16 | 是 |
| A-M04-K2 | 2.220e-16／2.220e-16 | 2.321e-16／2.402e-16 | 是 |
| B-M01-K2 | 1.388e-16／1.110e-16 | 2.063e-16／1.482e-16 | 是 |
| B-M02-K2 | 1.110e-16／1.665e-16 | 1.766e-16／2.574e-16 | 是 |
| B-M03-K2 | 1.388e-16／1.665e-16 | 1.963e-16／1.799e-16 | 是 |
| B-M04-K2 | 6.661e-16／2.776e-17 | 6.866e-16／4.732e-17 | 是 |

### 34. Inertia 獨立驗證

依原標籤到實際中心的平方距離加總，與 sklearn 比對。絕對及相對容差均 1e−10。

| 模型 | sklearn | NumPy 重算 | 絕對差 | 相對差 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| A-M01-K2 | 15.117231576 | 15.117231576 | 1.776e-15 | 1.175e-16 | 通過 |
| A-M02-K2 | 3193.657453774 | 3193.657453774 | 9.095e-13 | 2.848e-16 | 通過 |
| A-M03-K2 | 3164.906747678 | 3164.906747678 | 1.364e-12 | 4.311e-16 | 通過 |
| A-M04-K2 | 2846.049022227 | 2846.049022227 | 0.000e+00 | 0.000e+00 | 通過 |
| B-M01-K2 | 23.980873286 | 23.980873286 | 3.553e-15 | 1.481e-16 | 通過 |
| B-M02-K2 | 3251.025006418 | 3251.025006418 | 4.547e-13 | 1.399e-16 | 通過 |
| B-M03-K2 | 3211.155369336 | 3211.155369336 | 1.819e-12 | 5.665e-16 | 通過 |
| B-M04-K2 | 2847.388061173 | 2847.388061173 | 4.093e-12 | 1.437e-15 | 通過 |

### 35. TSS、WSS、BSS

WSS 依最終群成員平均；BSS 依各群規模乘至整體中心平方距離。兩個基準量分別保存，TSS=WSS+BSS 的恆等式皆通過。

| 模型 | TSS | WSS | BSS | Inertia−WSS | BSS/TSS |
| --- | --- | --- | --- | --- | --- |
| A-M01-K2 | 19.556631 | 15.117232 | 4.439399 | -1.776e-15 | 22.70% |
| A-M02-K2 | 3648.000000 | 3193.657454 | 454.342546 | -4.547e-13 | 12.45% |
| A-M03-K2 | 3648.000000 | 3164.906748 | 483.093252 | -1.364e-12 | 13.24% |
| A-M04-K2 | 3648.000000 | 2846.049022 | 801.950978 | 0.000e+00 | 21.98% |
| B-M01-K2 | 29.279482 | 23.980873 | 5.298608 | 0.000e+00 | 18.10% |
| B-M02-K2 | 3648.000000 | 3251.025006 | 396.974994 | 0.000e+00 | 10.88% |
| B-M03-K2 | 3648.000000 | 3211.155369 | 436.844631 | 1.819e-12 | 11.97% |
| B-M04-K2 | 3648.000000 | 2847.388061 | 800.611939 | 4.093e-12 | 21.95% |

### 36. K=1 至 K=2 相對 Inertia 下降

1−W₂/W₁ 依各自矩陣計算，BSS/TSS 是分割在同候選空間的描述性變異份額。兩者皆不作因果解釋或單獨模型排序。 [相對下降與群組規模](../finding/assets/taipei_clustering_model_design_baseline/01-size-and-inertia.png)

### 37. 規模及小群診斷

各群規模、各群份額、最大最小比、空／singleton、同中心與退化狀態均保存。本次最小群為 135 里，各群皆完整保留；小群子樣本穩定性待後續。

| 模型 | 最小 | 最大 | 最大／最小 | Cluster 0／1 占比 |
| --- | --- | --- | --- | --- |
| A-M01-K2 | 135 | 321 | 2.38 | 29.61%／70.39% |
| A-M02-K2 | 204 | 252 | 1.24 | 44.74%／55.26% |
| A-M03-K2 | 211 | 245 | 1.16 | 46.27%／53.73% |
| A-M04-K2 | 177 | 279 | 1.58 | 38.82%／61.18% |
| B-M01-K2 | 177 | 279 | 1.58 | 61.18%／38.82% |
| B-M02-K2 | 202 | 254 | 1.26 | 55.70%／44.30% |
| B-M03-K2 | 223 | 233 | 1.04 | 51.10%／48.90% |
| B-M04-K2 | 186 | 270 | 1.45 | 40.79%／59.21% |

### 38. 低分母分布

以八欄原分母最小值，列群內 1–4、低於 5／10、原事故數與 Wilson 寬度。低分母表示估計不確定性，T0 指派保留。

| 模型 | 原標籤 | 里數 | 分母 1–4 | 低於 5 占比 | 低於 10 | 最小分母中位數 | 每里最大 Wilson 寬中位 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-M01-K2 | 0 | 135 | 2 | 1.48% | 5 | 67.0 | 23.26% |
| A-M01-K2 | 1 | 321 | 1 | 0.31% | 1 | 79.0 | 20.10% |
| A-M02-K2 | 0 | 204 | 2 | 0.98% | 4 | 60.5 | 23.05% |
| A-M02-K2 | 1 | 252 | 1 | 0.40% | 2 | 98.0 | 18.43% |
| A-M03-K2 | 0 | 211 | 2 | 0.95% | 3 | 64.0 | 22.38% |
| A-M03-K2 | 1 | 245 | 1 | 0.41% | 3 | 97.0 | 18.62% |
| A-M04-K2 | 0 | 177 | 2 | 1.13% | 5 | 85.0 | 20.63% |
| A-M04-K2 | 1 | 279 | 1 | 0.36% | 1 | 77.0 | 20.48% |
| B-M01-K2 | 0 | 279 | 4 | 1.43% | 11 | 38.0 | 28.36% |
| B-M01-K2 | 1 | 177 | 7 | 3.95% | 13 | 38.0 | 30.26% |
| B-M02-K2 | 0 | 254 | 8 | 3.15% | 13 | 43.0 | 28.19% |
| B-M02-K2 | 1 | 202 | 3 | 1.49% | 11 | 32.5 | 29.99% |
| B-M03-K2 | 0 | 233 | 7 | 3.00% | 15 | 39.0 | 28.83% |
| B-M03-K2 | 1 | 223 | 4 | 1.79% | 9 | 38.0 | 29.33% |
| B-M04-K2 | 0 | 186 | 7 | 3.76% | 13 | 40.0 | 29.38% |
| B-M04-K2 | 1 | 270 | 4 | 1.48% | 11 | 37.0 | 28.74% |

### 39. 指派距離與 margin

報近、次近及差，資料保存平方及普通歐氏距離。以下為普通歐氏尺度的中位數；跨原尺度及標準尺度的距離不能直接判優。margin 未轉成機率。 [指派距離圖](../finding/assets/taipei_clustering_model_design_baseline/04-assignment-distances.png)

| 模型 | 原標籤 | 最近中心中位距離 | margin 中位數 |
| --- | --- | --- | --- |
| A-M01-K2 | 0 | 0.1606 | 0.0803 |
| A-M01-K2 | 1 | 0.1564 | 0.1045 |
| A-M02-K2 | 0 | 2.4445 | 0.5966 |
| A-M02-K2 | 1 | 2.0903 | 0.7099 |
| A-M03-K2 | 0 | 2.5193 | 0.6601 |
| A-M03-K2 | 1 | 2.3839 | 0.6306 |
| A-M04-K2 | 0 | 2.3109 | 1.0209 |
| A-M04-K2 | 1 | 2.2802 | 1.2565 |
| B-M01-K2 | 0 | 0.1854 | 0.0965 |
| B-M01-K2 | 1 | 0.1904 | 0.0803 |
| B-M02-K2 | 0 | 2.1560 | 0.5535 |
| B-M02-K2 | 1 | 2.2463 | 0.6064 |
| B-M03-K2 | 0 | 2.4656 | 0.5788 |
| B-M03-K2 | 1 | 2.5148 | 0.5672 |
| B-M04-K2 | 0 | 2.4037 | 1.0039 |
| B-M04-K2 | 1 | 2.3048 | 1.1832 |

### 40. 原始比例輪廓

各群各特徵保存里等權平均、中位、分子合計、分母合計，事故分母加權以 Σx／Σn。資料包含 128 組群×特徵，不以人口或暴露替代。 [完整輪廓](../finding/assets/taipei_clustering_model_design_baseline/baseline_clustering_diagnostics.json)

### 41. 平滑比例輪廓

每群另列同成員的區塊相容平滑平均及實際採用的候選比例。M01/M02 採原值；M03/M04 採平滑。兩種輪廓並列，與模型尺度中心分欄。

### 42. 群中心反轉換

使用各模型的固定參數 ID，先除 sqrt(w)，再乘原 scale 並加 center。八組回到有效比例範圍，與群組候選等里平均在預期容差內。M04 先消除已存在的區塊權重。 [反轉換比例輪廓](../finding/assets/taipei_clustering_model_design_baseline/03-proportion-centers.png)

## E. Candidate Comparison

### 43. M01 vs. M02｜原比例尺度與標準化

路線分開，僅固定 K=2，雙方共有同 456 里。比較群規模變化、相對下降、ARI/NMI、實際對齊及群組輪廓。

| 路線 | 規模原值前→後 | 下降率前→後 | ARI | NMI | 對齊後一致 | 變動里 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 135／321 → 204／252 | 22.70% → 12.45% | -0.002105 | 0.000011 | 51.97% | 219 |
| B | 279／177 → 254／202 | 18.10% → 10.88% | 0.226454 | 0.219483 | 73.90% | 119 |

### 44. M02 vs. M03｜原始比例與平滑

路線分開，僅固定 K=2，雙方共有同 456 里。比較群規模變化、相對下降、ARI/NMI、實際對齊及群組輪廓。

| 路線 | 規模原值前→後 | 下降率前→後 | ARI | NMI | 對齊後一致 | 變動里 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 204／252 → 211／245 | 12.45% → 13.24% | 0.905627 | 0.842648 | 97.59% | 11 |
| B | 254／202 → 233／223 | 10.88% → 11.97% | 0.226870 | 0.177915 | 73.90% | 119 |

### 45. M03 vs. M04｜特徵與區塊等權

路線分開，僅固定 K=2，雙方共有同 456 里。比較群規模變化、相對下降、ARI/NMI、實際對齊及群組輪廓。

| 路線 | 規模原值前→後 | 下降率前→後 | ARI | NMI | 對齊後一致 | 變動里 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 211／245 → 177／279 | 13.24% → 21.98% | 0.019930 | 0.021642 | 57.46% | 194 |
| B | 233／223 → 186／270 | 11.97% → 21.95% | 0.030263 | 0.023497 | 58.99% | 187 |

### 46. Route A 觀察

A 的 M02／M03 成員差異較小，ARI=0.9056；M03／M04 區塊權重變化時，ARI=0.0199。同 K 的低重疊支持保留前處理比較。

### 47. Route B 觀察

B 的 M02／M03 ARI=0.2269，M03／M04 ARI=0.0303。僅依 2024 結果診斷，2025 不作指派或基準比較。

### 48. 標籤對齊及成員差異

二群最大重疊等價於檢查兩種排列，並列時保留原數字對應。原群標籤不覆寫，另保存對齊映射及對齊後里碼資料。圖為原標籤列聯。 [原標籤列聯表](../finding/assets/taipei_clustering_model_design_baseline/06-membership.png)

| 路線 | 比較 | 原標籤列聯 | 後→前映射 |
| --- | --- | --- | --- |
| A | A-M01-K2 → A-M02-K2 | [[60, 75], [144, 177]] | {'0': 0, '1': 1} |
| A | A-M02-K2 → A-M03-K2 | [[202, 2], [9, 243]] | {'0': 0, '1': 1} |
| A | A-M03-K2 → A-M04-K2 | [[63, 148], [114, 131]] | {'0': 1, '1': 0} |
| B | B-M01-K2 → B-M02-K2 | [[98, 181], [156, 21]] | {'0': 1, '1': 0} |
| B | B-M02-K2 → B-M03-K2 | [[75, 179], [158, 44]] | {'0': 1, '1': 0} |
| B | B-M03-K2 → B-M04-K2 | [[75, 158], [111, 112]] | {'0': 1, '1': 0} |

### 49. 三里及低分母指派差異

原標籤屬各自模型；對齊後的變動見診斷 JSON。低分母與小 margin 可提示不確定性，保留原指派。 [低分母指派圖](../finding/assets/taipei_clustering_model_design_baseline/05-low-count.png)

| 模型 | 里 | 原最小分母 | 原標籤 | 最大 Wilson 寬 | 普通 margin |
| --- | --- | --- | --- | --- | --- |
| A-M01-K2 | 群英里 | 4 | 1 | 65.38% | 0.1349 |
| A-M01-K2 | 公館里 | 1 | 0 | 79.35% | 0.1720 |
| A-M01-K2 | 平等里 | 4 | 0 | 65.38% | 0.1686 |
| A-M02-K2 | 群英里 | 4 | 0 | 65.38% | 0.8812 |
| A-M02-K2 | 公館里 | 1 | 1 | 79.35% | 0.1163 |
| A-M02-K2 | 平等里 | 4 | 0 | 65.38% | 0.1821 |
| A-M03-K2 | 群英里 | 4 | 0 | 65.38% | 0.7451 |
| A-M03-K2 | 公館里 | 1 | 1 | 79.35% | 0.7208 |
| A-M03-K2 | 平等里 | 4 | 0 | 65.38% | 0.2461 |
| A-M04-K2 | 群英里 | 4 | 1 | 65.38% | 1.9529 |
| A-M04-K2 | 公館里 | 1 | 0 | 79.35% | 1.1545 |
| A-M04-K2 | 平等里 | 4 | 0 | 65.38% | 1.7413 |
| B-M01-K2 | 群英里 | 2 | 0 | 65.76% | 0.1317 |
| B-M01-K2 | 公館里 | 1 | 1 | 79.35% | 0.1817 |
| B-M01-K2 | 平等里 | 3 | 1 | 73.08% | 0.1525 |
| B-M02-K2 | 群英里 | 2 | 1 | 65.76% | 0.3748 |
| B-M02-K2 | 公館里 | 1 | 0 | 79.35% | 0.7314 |
| B-M02-K2 | 平等里 | 3 | 0 | 73.08% | 1.1112 |
| B-M03-K2 | 群英里 | 2 | 0 | 65.76% | 0.5393 |
| B-M03-K2 | 公館里 | 1 | 0 | 79.35% | 0.1951 |
| B-M03-K2 | 平等里 | 3 | 1 | 73.08% | 0.5647 |
| B-M04-K2 | 群英里 | 2 | 1 | 65.76% | 1.6592 |
| B-M04-K2 | 公館里 | 1 | 0 | 79.35% | 1.3629 |
| B-M04-K2 | 平等里 | 3 | 0 | 73.08% | 1.4796 |

### 50. 圖表及主要觀察

右偏或尺度差異由每候選實值呈現。圖供基準診斷，權重改變成員較多，供後續比較。

- [群組規模與相對下降](../finding/assets/taipei_clustering_model_design_baseline/01-size-and-inertia.png)
- [模型空間中心](../finding/assets/taipei_clustering_model_design_baseline/02-model-centers.png)
- [反轉換比例輪廓](../finding/assets/taipei_clustering_model_design_baseline/03-proportion-centers.png)
- [最近中心距離及 margin](../finding/assets/taipei_clustering_model_design_baseline/04-assignment-distances.png)
- [低分母及 Wilson](../finding/assets/taipei_clustering_model_design_baseline/05-low-count.png)
- [M03／M04 成員](../finding/assets/taipei_clustering_model_design_baseline/06-membership.png)

### 51. 基準解釋限制

樣本份額、事故構成、配對、地理、暴露、比例精確度及定義仍限制解讀。K-means 以特徵距離區隔連續資料也能得到兩群；這些技術結果本身無法確認實質事故型態。

### 52. 最終 K 或模型

目前只擬合 K=2。要判斷合適的 K 或方法，仍需多 K、實質輪廓、穩定性、大小與敏感度，亦可保留缺乏可信離散群組的結論。

## F. Reproducibility and Delivery

### 53. Baseline Model Registry

各模型保存輸入鍵、矩陣 hash、參數、模型、擬合 IDs、警告、迭代、群中心／原始標籤的引用與核准引用。未使用不可讀的 pickle。 [模型 Registry](../finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json)

### 54. 群中心及指派

中心 JSON 依原 label 與固定序，含模型、反轉換與成員平均。CSV 的 model_id＋village_id 唯一，保留完整 456 里範圍、低分母與 Wilson。 [群中心](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_centers.json) · [逐里指派](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_assignments.csv)

### 55. 人工手算驗證

測試資料只供公式及邏輯斷言。

| 人工案例 | 預期值 | 實測 |
| --- | --- | --- |
| separated | {'centers': [1, 9], 'TSS': 68, 'WSS': 4, 'BSS': 64} | 通過 |
| null_centroid | {'center': [1, 3], 'TSS': 4} | 通過 |
| tie | {'label': 1, 'gap': 0, 'tie': True} | 通過 |
| different_scales | {'inverse': [0.4, 0.7], 'weighted_sq_distance': 17} | 通過 |
| duplicates | {'effective_K': 1, 'duplicate_centers': True, 'inertia': 0} | 通過 |

### 56. 獨立公式驗證

由長表重建 canonical hash，獨立 `math.fsum`、`math.dist` 重算整體中心、距離、指派、群平均、Inertia、WSS／BSS、權重反轉換、原比例分母及低分母旗標。全部八組通過，絕對與相對容差均 1e−10。

### 57. 固定設定重擬

重新讀入固定矩陣、相同 seed 與單執行緒，八組 ARI 皆為 1。此重擬是本地同設定技術重現；正式跨起點和子樣本穩定性仍另有設計。

| 模型 | 重擬迭代 | Inertia Δ | 中心最大差 | 原標籤全同 | ARI |
| --- | --- | --- | --- | --- | --- |
| B-M01-K2 | 8 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| B-M02-K2 | 14 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| B-M03-K2 | 14 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| B-M04-K2 | 6 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| A-M01-K2 | 6 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| A-M02-K2 | 20 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| A-M03-K2 | 9 | 0.000e+00 | 0.000e+00 | True | 1.0 |
| A-M04-K2 | 13 | 0.000e+00 | 0.000e+00 | True | 1.0 |

[獨立重現證據](../finding/assets/taipei_clustering_model_design_baseline/baseline_reproducibility.json)

### 58. Notebook 實際執行

既有 `.venv/Scripts/python.exe` 與 DSSI Urban Crash 乾淨核心執行 6 cells、6 張實際圖。保存版本、輸入預覽、真實摘要及全部主要檢查。

### 59. 新增及修改檔

新增 23 項正式交付（含本報告），既有檔僅更新 PROJECT.md。原 Protocol、Finding Notebook 與 Unit 3.7 Validator 保留版本。

### 60. 檔案大小與必要 SHA-256

下表為本次本地輸出。Notebook 的內部執行 metadata 可因重跑而變；機器可讀檔案作明確版本交接。

| 檔案 | bytes | SHA-256 |
| --- | --- | --- |
| [taipei_clustering_model_design_baseline.ipynb](../finding/taipei_clustering_model_design_baseline.ipynb) | 1,150,000 | `6a05eb7fedf37cff8a27f28db0d19c3827003236d99e4c49eef4c736cbeaae1d` |
| [taipei_clustering_model_design_support.py](../finding/taipei_clustering_model_design_support.py) | 21,359 | `f568d111be9b32c37af1cb7d383ddb22d2bac59224420a818757f6ee3c41a3e7` |
| [taipei_clustering_model_design_plots.py](../finding/taipei_clustering_model_design_plots.py) | 7,510 | `bcddcf7036654c39b7f6e961358ccef50036b462357e13d1901d84deb479621d` |
| [validate_taipei_clustering_execution.py](../finding/validate_taipei_clustering_execution.py) | 13,775 | `d1bb14fd63abf347af95aeb581b21bab40fd218dc260e4a8fc29d32b0f9e13b9` |
| [verify_taipei_clustering_baseline.py](../finding/verify_taipei_clustering_baseline.py) | 8,506 | `ccbe5de3a4749c84c2326852b8508f9c9330a3841b07bc9b0248f3edfeabce61` |
| [chapter4_student_approval.json](../finding/assets/taipei_clustering_model_design_baseline/chapter4_student_approval.json) | 2,255 | `ff970a3a6537d70165cd81fd27399c78afa95546a3f1fd154b04ff8e98db85cc` |
| [clustering_analysis_protocol_approved.json](../finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.json) | 2,823 | `51f86e6c3d072ae3fcc1a379712ac028902ace1f9248dc7debaccc0934f818bd` |
| [clustering_analysis_protocol_approved.md](../finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.md) | 1,332 | `da9f6ac617763e32ae56abcf3bac391ae647152f3bdf9a41437ad02e52e86d14` |
| [finding_status_register.json](../finding/assets/taipei_clustering_model_design_baseline/finding_status_register.json) | 728 | `a105b2a6035f6ad5a06272e56c868b9d7be2be5e555fb2ad6d75a622e48fee7a` |
| [execution_readiness.json](../finding/assets/taipei_clustering_model_design_baseline/execution_readiness.json) | 1,549 | `edce437d42a706c2344ced981478f7c2d2ab82983fafecdfbcc21a9ce9143f7d` |
| [baseline_model_registry.json](../finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json) | 100,825 | `96c6cc3409bb2dbfb11037bedd58877453940c1714d7ad6545fdd31d91096294` |
| [baseline_cluster_centers.json](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_centers.json) | 18,756 | `774a12706a79f612d7a9189cc9ae7b32b7d29ae73143c5bc1dacd028841a4686` |
| [baseline_cluster_assignments.csv](../finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_assignments.csv) | 1,167,967 | `fc93e648d5065fb685dc4e63767aa153f581cc0986122d36f988e46eb570c6b2` |
| [baseline_clustering_diagnostics.json](../finding/assets/taipei_clustering_model_design_baseline/baseline_clustering_diagnostics.json) | 764,246 | `430125c6cf8501f95f2b95216f2d9f2508f9ab7e467f3bb9c499f29fee7d71a9` |
| [baseline_reproducibility.json](../finding/assets/taipei_clustering_model_design_baseline/baseline_reproducibility.json) | 5,773 | `a93d4d112ffda5b500425cd875a8979f54ad6460f7fd549b2f9becd9e3a50ebc` |
| [unit42_handoff.json](../finding/assets/taipei_clustering_model_design_baseline/unit42_handoff.json) | 8,540 | `7fbc631a495467a2097558960a7dd97fe31ece554afe9ff0ba5d74235f2fad58` |
| [01-size-and-inertia.png](../finding/assets/taipei_clustering_model_design_baseline/01-size-and-inertia.png) | 96,810 | `e1b3b97476e79fda9cd747744267474659acf2060f9c7ae63186aca31c13f99f` |
| [02-model-centers.png](../finding/assets/taipei_clustering_model_design_baseline/02-model-centers.png) | 157,470 | `f25c62902982892ad0d37878a14d2260634f650bdc1c624c87250f1c7e899911` |
| [03-proportion-centers.png](../finding/assets/taipei_clustering_model_design_baseline/03-proportion-centers.png) | 227,446 | `775b9cd326bf25c750a212b8ce68f071e8d6b7f32bf2bdf453b49fde1729375c` |
| [04-assignment-distances.png](../finding/assets/taipei_clustering_model_design_baseline/04-assignment-distances.png) | 102,093 | `2d09b1c77ef85f85f0f7053d96213b7d7ae86faac75e6b70cf67af69fe2e33d6` |
| [05-low-count.png](../finding/assets/taipei_clustering_model_design_baseline/05-low-count.png) | 104,375 | `81fe3a898be83cf9c750c1498b6a0793a00f5a41c824e9e68005f2df31bf8018` |
| [06-membership.png](../finding/assets/taipei_clustering_model_design_baseline/06-membership.png) | 69,120 | `73076f88011d8f88b9e45c58c1b625661b8f1824650f825fef61b35aae8e2c34` |
| [PROJECT.md](../PROJECT.md) | 282,231 | `0d6b63952c7eca0095bf62b3b7677e42c72ef380af0aef3633c0e98e099b64e2` |
| 本完成報告 | 42,917 | 自述檔 |

### 61. PROJECT.md 更新

更新學生採用／授權、Finding 歷史與核准區別、Protocol、研究限制、結果、維持原 RQ 與 4.2 交接。 [PROJECT.md](../PROJECT.md)

### 62. Chapter 0–3 成果保護

逐一比對 359 個執行前非 raw 檔案 SHA 皆相符；固定地理與正式版本逐檔確認。所有固定前序 Notebook、Protocol 與教學規範保存。

### 63. Git 最終狀態

分支 main、HEAD 與快取 origin/main 維持 `f2b78de78901aae8de8e37f413f0e34941ca179a`、暫存區空。新增 23 個交付檔及 PROJECT.md 更新均在工作區。Git 僅唯讀。課程建議提交訊息為 `完成 Unit 4.1 分群基準與核准契約`。

### 64. 人工驗收及實際貢獻

學生已核准 Chapter 3、Finding、Chapter 4 計畫及 Unit 4.1 啟動。Unit 4.1 個別實際貢獻、全組／PM 審查、教師驗收依後續事實紀錄。

### 65. 研究與交付限制

C 或 B 不參與選模。缺完整交通暴露、事故觀測與空間單元限制保留。Mode A 完成本地基準，完整 Mode B、授權、即時遠端與跨機器仍依前序限制。

### 66. Acceptance Criteria 逐項核對

| 項 | 驗收 | 本地結果 |
| --- | --- | --- |
| 1 | 四項學生核准 | 通過 |
| 2 | Chapter 3 技術與審查 | 通過 |
| 3 | Finding 01 採用 | 通過 |
| 4 | 核准附錄可追蹤 | 通過 |
| 5 | 固定成果受保護 | 通過 |
| 6 | 三項補強 | 通過 |
| 7 | 4.1 授權 | 通過 |
| 8 | 4.2–4.7 另行授權 | 通過 |
| 9 | Chapter 2 五檔 | 通過 |
| 10 | Chapter 3 固定成果 | 通過 |
| 11 | 原技術驗證 | 通過 |
| 12 | 新閘門 | 通過 |
| 13 | 負向測試 | 通過 |
| 14 | 八矩陣重建 | 通過 |
| 15 | 八矩陣指紋 | 通過 |
| 16 | 里碼及欄序 | 通過 |
| 17 | 里等權 | 通過 |
| 18 | 前處理一次 | 通過 |
| 19 | 兩路線分離 | 通過 |
| 20 | K=1 | 通過 |
| 21 | TSS | 通過 |
| 22 | 模型固定設定 | 通過 |
| 23 | 八 K=2 | 通過 |
| 24 | 標籤 | 通過 |
| 25 | 最近中心 | 通過 |
| 26 | 群中心 | 通過 |
| 27 | 收斂及警告 | 通過 |
| 28 | Inertia | 通過 |
| 29 | 變異拆解 | 通過 |
| 30 | 規模 | 通過 |
| 31 | 小群及退化 | 通過 |
| 32 | 低分母 | 通過 |
| 33 | 輪廓區分 | 通過 |
| 34 | 反轉換 | 通過 |
| 35 | 受控比較 | 通過 |
| 36 | 標籤對齊 | 通過 |
| 37 | 交付可追溯 | 通過 |
| 38 | 實際圖表 | 通過 |
| 39 | 乾淨核心 | 通過 |
| 40 | 獨立運算 | 通過 |
| 41 | 固定重擬 | 通過 |
| 42 | Route B 隔離 | 通過 |
| 43 | B／C 外部比較留待後續 | 通過 |
| 44 | 限 K=1／2 | 通過 |
| 45 | 正式模型待定 | 通過 |
| 46 | PROJECT | 通過 |
| 47 | 前序保護 | 通過 |
| 48 | Git 唯讀 | 通過 |
| 49 | 4.2 完整交接 | 通過 |
| 50 | 4.2 技術與授權分離 | 通過 |

### 67. Unit 4.2 交接

保留已核准計畫、Unit 4.1 授權、八矩陣、八 K1/K2、固定參數、中心、原標籤、重擬、品質旗標及尚未核准的多 K 評估。後續主搜尋擬限 A/B 的 M03/M04 K=2–8，基準可依版本與狀態重用。 [Unit 4.2 交接 JSON](../finding/assets/taipei_clustering_model_design_baseline/unit42_handoff.json)

### 68. Unit 4.2 本地技術條件

已具本地技術準備，停在學生審查與另行授權點。

## 模型結果摘要

| 路線 | 候選 | N | p | K=1 TSS | K=2 Inertia | 相對下降 | 群組規模 0／1 | 迭代 | 驗證 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | M01 | 456 | 8 | 19.556631 | 15.117232 | 22.70% | 135/321 | 6 | verified |
| A | M02 | 456 | 8 | 3648.000000 | 3193.657454 | 12.45% | 204/252 | 20 | verified |
| A | M03 | 456 | 8 | 3648.000000 | 3164.906748 | 13.24% | 211/245 | 9 | verified |
| A | M04 | 456 | 8 | 3648.000000 | 2846.049022 | 21.98% | 177/279 | 13 | verified |
| B | M01 | 456 | 8 | 29.279482 | 23.980873 | 18.10% | 279/177 | 8 | verified |
| B | M02 | 456 | 8 | 3648.000000 | 3251.025006 | 10.88% | 254/202 | 14 | verified |
| B | M03 | 456 | 8 | 3648.000000 | 3211.155369 | 11.97% | 233/223 | 14 | verified |
| B | M04 | 456 | 8 | 3648.000000 | 2847.388061 | 21.95% | 186/270 | 6 | verified |

## 最終狀態

| 狀態 | 結果 |
| --- | --- |
| Chapter 3 學生審查 | 已接受 |
| Research Finding 01 | 已核准採用 |
| Chapter 4 Protocol | 已核准 |
| Unit 4.1 執行授權 | True |
| Unit 4.1 技術完成 | 是（本地 Mode A） |
| Unit 4.1 人工審查 | 待確認 |
| 最終群數 K | 尚未決定 |
| 最終 Pipeline | 尚未決定 |
| Unit 4.2 技術準備 | 具備 |
| Unit 4.2 執行授權 | False |
| Full Mode B reproduction | 本次未驗證 |
| 教師正式驗收 | 待確認 |
| Git Commit | 未由 Codex 執行 |
| Git Push | 未由 Codex 執行 |
