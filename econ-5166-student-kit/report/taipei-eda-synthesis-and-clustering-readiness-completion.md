# Unit 3.7 — EDA Synthesis & Clustering Readiness Completion Report

2026-11-30｜Mode A 與固定地理｜Chapter 3 本地技術完成，等待學生審查。

[正式綜整 Notebook](../finding/taipei_eda_synthesis_and_clustering_readiness.ipynb) · [RQ1 Finding 草案](../finding/taipei_village_spatial_heterogeneity_finding.ipynb) · [Chapter 4 計畫](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.md) · [準備狀態](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/readiness_validation.json) · [完整交付清單](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_delivery_inventory.json)

## A. Execution Context

### 1. 執行摘要

完成六單元證據、RQ 對應、方法登錄與 RQ1 候選 Finding。實際重建 80 組候選，核對 45 組參數與 18 組固定 2024 轉換。Chapter 4 本地技術準備通過，計畫及執行仍待兩項獨立確認。

### 2. 教師規範、skills 與模板

遵循 AGENTS.md、PROJECT.md、FINDING-RULES.md 及 README.md；使用 stat-analysis、data-preparation、maintain-project-context。依附件與統計範本，以兩份實際執行 Notebook 分別提供證據綜整及可審查 Finding，保存預覽、摘要、分析與圖。

### 3. 預定分工與實際貢獻

詹明翰（DA）主責綜整、Finding 及模型計畫；謝子詮（DE）協助版本、矩陣、角色與品質契約；曾翊涵（PM）負責規範和審查。三人為共同作者。Codex 協助實作、運算與核驗，個別學生貢獻待據實記錄。

### 4. Git 起始狀態

`main` 為 `c0c20e7aba095b3bdea2de98975541a390d242e1`，本機快取 origin/main 為 `c0c20e7aba095b3bdea2de98975541a390d242e1`；暫存區空。起始有 21 個 Unit 3.6 未追蹤檔和 PROJECT 修改。931377e 為 Chapter 2、ec8b5a1 為 3.1–3.2、c0c20e7 為 3.3–3.5。遠端即時狀態待核對。

### 5. 固定版本核對

確認 Chapter 2 五項、Unit 3.1–3.5 二十項、3.6 九項及七地理。以下列原固定 SHA。3.6 方法證據是既有排序鍵、緊湊 UTF-8 JSON 內容指紋，獨立核對凍結及診斷內同一物件。

| 檔案 | SHA-256 |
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
| data/raw/G97_A_CAVLGE_P.shp | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| data/raw/G97_A_CAVLGE_P.shx | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| data/raw/G97_A_CAVLGE_P.dbf | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| data/raw/G97_A_CAVLGE_P.prj | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| data/raw/G97_A_CAVLGE_P.cpg | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| data/processed/taipei_village_base.csv | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| data/processed/village_crosswalk.csv | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |

2024-only 方法證據 SHA-256 `b61587f74f8b4edb42d05d8ec7b8dbccf3333eb9184712060077329efeacbf70`。

## B. Chapter 3 Synthesis

### 6. 六單元研究證據

| 單元 | 目的 | 方法 | 結果 | 對後續影響 | 機器可讀 |
| --- | --- | --- | --- | --- | --- |
| 3.1 | 正式樣本與資格 | 欄位／里碼、有效分母、門檻 | S0 三期間及分母可追蹤 | T0 完整資格及 T5/T10 | [數值表](../finding/assets/taipei_analytical_dataset_audit/audit_tables.json) |
| 3.2 | 事故比例分布 | 等里與事故加權摘要、分位與極端 | 同尺度比例的變異和邊界不同 | 尺度敏感度與平滑候選 | [數值表](../finding/assets/taipei_univariate_distribution_analysis/distribution_tables.json) |
| 3.3 | 依賴及冗餘 | Pearson/Spearman、秩、VIF、距離 | 原比例無高度線性冗餘 | A1 主候選／不強制 PCA | [數值表](../finding/assets/taipei_feature_dependence_analysis/dependence_tables.json) |
| 3.4 | 空間異質性 | 區內區間分解、全域 Moran、配對敏感度 | 區內高於區間，側撞空間自相關較強 | 保留里層級與地理診斷 | [數值表](../finding/assets/taipei_spatial_heterogeneity_analysis/spatial_tables.json) |
| 3.5 | 低分母與比例估計 | Wilson/EB、同期間計數拆分、模擬 | 平滑取捨且相容候選可用 | 相容與 Raw/EB 並列 | [數值表](../finding/assets/taipei_low_count_proportion_estimation/proportion_estimation_tables.json) |
| 3.6 | 前處理候選 | Scaler、權重、距離、近鄰、PCA、年度凍結 | 80 矩陣、45 參數、18 年度應用 | M03/M04 並列、限量搜尋 | [數值表](../finding/assets/taipei_preprocessing_candidate_selection/preprocessing_diagnostics.json) |

完整證據清冊列每單元輸入、數字、限制、原始圖、固定 hash 及未決問題。 [證據清冊](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_synthesis_tables.json)

### 7. 研究問題與證據

下表保留 PROJECT.md 正式問題編號。D 原版的負擔比較及穩健性延伸另列。

| 正式問題／補充 | 內容 | 證據階段 | 對應 | 依賴 |
| --- | --- | --- | --- | --- |
| RQ1 | 臺北市各行政里的交通事故組成具有哪些空間異質性？ | direct descriptive evidence | 區內／區間變異、側撞 Moran I 及敏感度 | 3.4／3.5；3.7 候選 Finding |
| RQ2 | 能否透過非監督式學習辨識穩定且具有可解釋性的地區事故型態？ | method preparation only | 前處理候選與距離可用，群組辨識、離散性及穩定性待分析 | 3.6；Chapter 4 |
| RQ3 | 不同事故型態的地區在人口結構及都市環境特徵上有何差異？ | method preparation only | B 各來源的資料契約與品質已驗證，群組條件差異待分析 | Chapter 2；Chapter 5 |
| RQ4 | 事故型態是否具有跨年度穩定性？ | exploratory and method preparation | 已有年度樣本資格、比例描述及凍結契約，群組轉移待分析 | 3.5／3.6；Unit 4.6 |
| RQ5（有條件延伸） | 獨立建立的都市環境分群與事故分群是否具有系統性關聯？ | deferred | D 改良版依正式架構暫緩 | Chapter 6–7 |
| RQ6（選用） | 不同類型的都市環境特徵是否具有辨識事故型態的預測能力？ | deferred | 預測延伸暫緩 | Chapter 8 |
| D 原版補充（不改 RQ 編號） | 不同事故型態群組是否具有不同事故負擔？ | method preparation only | C 具固定定義及限制；群間比較待分析。 | Chapter 5 |
| RQ2／RQ4 穩健性延伸 | 比例估計、空間配對及年度差異下的群組穩健性？ | method preparation only | 候選比例與距離的敏感度已有描述。 | Units 4.3、4.5、4.6 |

### 8. 正式資料準備

456 固定里，依 S0、里碼及期間分別取用。資料合併按總分子分母，里層級與年度層級分清。

| 期間 | 里數 | 行政區 | 觀測事故 | 有事故里 |
| --- | --- | --- | --- | --- |
| Pooled | 456 | 12 | 44212 | 456 |
| 2024 | 456 | 12 | 21920 | 456 |
| 2025 | 456 | 12 | 22292 | 455 |

### 9. 事故特徵分布

原比例的變異、零與極端值依特徵不同。用前序分布表保存實際等里摘要，避免僅看比例邊界。

| 特徵 | 有效里 | 平均 | SD | IQR | 零／一 |
| --- | --- | --- | --- | --- | --- |
| 早尖峰 | 456 | 0.1494 | 0.058229 | 0.0699 | 9／0 |
| 晚尖峰 | 456 | 0.1431 | 0.053999 | 0.0648 | 9／0 |
| 深夜 | 456 | 0.0896 | 0.050695 | 0.0545 | 22／0 |
| 週末 | 456 | 0.2258 | 0.061901 | 0.0754 | 2／0 |
| 路口及附近 | 456 | 0.6113 | 0.123493 | 0.1423 | 1／1 |
| 追撞 | 456 | 0.1254 | 0.066345 | 0.0868 | 20／0 |
| 側撞 | 456 | 0.1914 | 0.084573 | 0.1088 | 7／0 |
| 人車碰撞代理 | 456 | 0.1009 | 0.058893 | 0.0677 | 13／0 |
| 多人受傷 | 456 | 0.2822 | 0.085007 | 0.1068 | 2／1 |
| 嚴格路口 | 456 | 0.4318 | 0.115646 | 0.1383 | 4／0 |

### 10. 特徵依賴及冗餘

A1/A2 秩為 8／9。A2 最大絕對 Pearson=0.397313、最大 VIF=1.286875，無高度線性冗餘。多人受傷與平均受傷 Pearson=0.833259，保留 C 共享事故來源限制。

### 11. 空間異質性

S0 合併期原九項皆區內為主。側撞區內占 58.88%，精確 Queen I=0.401904，有效 N=453。權重、分母與地理單元是解讀條件。 [區內／區間變異](../finding/assets/taipei_spatial_heterogeneity_analysis/05-district-variance.png)

### 12. 低分母及比例估計

3.5 依各欄有效分母計算 Wilson，共 50 項完整 EB、6,000 列同期間方法評分。低分母極端觀測與資料品質問題分開。以側撞同樣本比較。 [比例估計取捨](../finding/assets/taipei_low_count_proportion_estimation/14-candidate-comparison.png)

| 路線 | 比例估計 | 側撞變異保留 |
| --- | --- | --- |
| A | EB | 35.75% |
| A | 區塊相容 | 52.18% |
| B | EB | 19.26% |
| B | 區塊相容 | 33.29% |

### 13. 候選前處理

3.6 對比例、尺度、區塊、特徵組及保留樣本做受控比較。Pooled 與 2024 的 M03/M04 結果各自報告，跨期 2025 只轉換。

| 路線 | 兩矩陣 | 共同里 | 距離 Spearman | 平均 5 近鄰重疊 |
| --- | --- | --- | --- | --- |
| A | M01／M02 | 456 | 0.9109 | 64.12% |
| A | M02／M03 | 456 | 0.8869 | 80.57% |
| A | M03／M04 | 456 | 0.9132 | 72.19% |
| A | M03／M05 | 456 | 0.9975 | 93.42% |
| A | M03／M06 | 456 | 0.7667 | 62.72% |
| A | M03／M07 | 456 | 0.9436 | 61.93% |
| A | M07／M08 | 456 | 0.8822 | 62.54% |
| A | M03／M09 | 456 | 0.9629 | 65.18% |
| A | M03／M10 | 456 | 0.8735 | 64.47% |
| B | M01／M02 | 456 | 0.9476 | 68.86% |
| B | M02／M03 | 456 | 0.7591 | 70.22% |
| B | M03／M04 | 456 | 0.9099 | 71.05% |
| B | M03／M05 | 456 | 0.9991 | 96.45% |
| B | M03／M06 | 456 | 0.7489 | 59.30% |
| B | M03／M07 | 456 | 0.9477 | 63.07% |
| B | M07／M08 | 456 | 0.8792 | 63.11% |
| B | M03／M09 | 456 | 0.9522 | 61.75% |
| B | M03／M10 | 456 | 0.8967 | 66.05% |

### 14. 證據來源及限制

前序統計、圖形及固定候選直接查閱。3.7 獨立核對矩陣序列化 SHA、參數指紋、里碼、年度資格、原比例區內外 SS、側撞四權重 I 及兩路線 M03/M04 配對距離。研究限描述，既有權重、分母、暴露量與地理時效限制保留。

## C. Candidate and Method Decisions

### 15. 80 組矩陣最終稽核

全部 80 組實際由長表重建；每矩陣以固定里碼及順序讀回。14 個必要實例包括原比例、主矩陣、年度轉換、門檻、S1 固定與重擬。逐矩陣 shape 及 SHA 見正式稽核表。

| 必要實例 | 里數 | 維度 | 矩陣 SHA-256 |
| --- | --- | --- | --- |
| A:S0:Pooled:M01:fit | 456 | 8 | 9866d60c000c66adb32dd123c1830b8a8e9b5930e288b301968df04b08527a4e |
| A:S0:Pooled:M02:fit | 456 | 8 | bd2711f88defd780f53ca70014aafb85e6cce2870ab01f83fb8aba630d323ec8 |
| A:S0:Pooled:M03-T5:fit | 453 | 8 | 191f3d18f1d69d9a073e2b28d2d63d6451e67cccb62fe8f280aeec8fee4caead |
| A:S0:Pooled:M03:fit | 456 | 8 | 21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589 |
| A:S0:Pooled:M04:fit | 456 | 8 | 7163eb212012cf4e55c02a00d742ef0df7c976136544f1344eba14a9ef42e5c5 |
| A:S1:Pooled:M03:fixed_S0 | 456 | 8 | 588c7f847db39b4d7b8434310f970d7aee4d9a1c4ebc0aed1a96fa4d066b99aa |
| A:S1:Pooled:M03:refit_spec | 456 | 8 | b81da1eadb138de5ce71cbdb2f16aa8ece8dd2312388deddae19e8515744cb1f |
| B:S0:2024:M01:fit | 456 | 8 | 1e020749676c0b11414722011401fe2d6afc1e0984c2d01b41d5d075842b97b2 |
| B:S0:2024:M02:fit | 456 | 8 | b10fe2f13c24228daecb3f4e12cf1d56775dd111623fed3aabfe6d76b7cc6e8c |
| B:S0:2024:M03-T10:fit | 432 | 8 | b565262827ea4519010aec3310edb7e0548b2beb82f54134bb4ed9f37cd3faeb |
| B:S0:2024:M03:fit | 456 | 8 | 423c344c5f541e6d841d73a9d9b200ca59a944200331407f9acf253e8578b8b8 |
| B:S0:2024:M04:fit | 456 | 8 | 8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce |
| B:S0:2025:M03:frozen_2024 | 455 | 8 | 7081c4e067d10fe1766cf6057785fc3eabda62a2ec822b3e008fa7c023331aad |
| B:S0:2025:M04:frozen_2024 | 455 | 8 | b78eca41773e65a03c01d76f16b1914ff35594b5b9619f3d4ce1f2f7113344e5 |

### 16. 45 組前處理參數

核對 canonical 參數 SHA、訓練里碼、欄序、先驗、center、scale、正權重與平方根。Route B 2024 參數與凍結檔逐項一致。

### 17. 候選矩陣完整性

293,973 列，matrix_key/village_id/feature 唯一、數值有限，全部欄位來源為 Dataset A。未納 B/C、座標、地理或分母資料。

### 18. 資格骨架及 NA

36,480 列資格涵蓋每組 456 里。按正式原分母及原比例判定，與實際長表里碼吻合。公館里 2025 保留零分母旗標及空候選。

### 19. A1／A2

A1 涵蓋時間、點位及碰撞，保留主候選。A2 多人受傷資訊增加外部事故負擔的定義重疊，列必要敏感度，並保留 A1-strict／A2-strict。

### 20. 比例估計

相容平滑主候選、Raw 必要基準、EB 必要敏感度。固定 5/10/20 補充；50/100 壓力證據、Laplace/Jeffreys 留單變量。相容強度是研究者配置，來源紀錄不足以判定事前或調參。分數反映同期間驗證，潛在真值未知。

### 21. 最低分母政策

T0 要求原分母大於零以及原比例、候選有效與邏輯相容；T5/T10 檢查地理覆蓋和估計不確定性。保留 1–4、原逐欄分母、Wilson 及區塊邏輯。下表為既有固定版 S0 各期。 [門檻與涵蓋](../finding/assets/taipei_preprocessing_candidate_selection/07-thresholds.png)

| 期間 | 門檻 | 里 | 事故保留 | 面積保留 |
| --- | --- | --- | --- | --- |
| Pooled | 0 | 456 | 100.00% | 100.00% |
| Pooled | 5 | 453 | 99.98% | 96.91% |
| Pooled | 10 | 450 | 99.94% | 94.55% |
| Pooled | 20 | 434 | 99.38% | 91.07% |
| Pooled | 30 | 404 | 97.74% | 78.78% |
| Pooled | 50 | 333 | 91.30% | 51.53% |
| 2024 | 0 | 456 | 100.00% | 100.00% |
| 2024 | 5 | 445 | 99.87% | 93.97% |
| 2024 | 10 | 432 | 99.40% | 85.98% |
| 2024 | 20 | 374 | 95.58% | 59.53% |
| 2024 | 30 | 290 | 86.20% | 47.72% |
| 2024 | 50 | 160 | 63.20% | 32.75% |
| 2025 | 0 | 455 | 100.00% | 99.33% |
| 2025 | 5 | 451 | 99.96% | 94.67% |
| 2025 | 10 | 433 | 99.36% | 89.75% |
| 2025 | 20 | 373 | 95.45% | 69.22% |
| 2025 | 30 | 291 | 86.41% | 46.63% |
| 2025 | 50 | 175 | 66.07% | 34.10% |

### 22. StandardScaler／RobustScaler

Standard 為主（ddof=0），Robust 以中位數與 IQR 作補充，原尺度保留。M03/M05 在兩路線的距離排序高相關，仍應保留局部近鄰與極端里診斷。

### 23. 特徵等權／區塊等權

M03 時段／路口／碰撞為 50%／12.5%／37.5%，M04 三區塊各約 33.33%，兩者維持里等權。M03/M04 的 5 近鄰重疊 A 72.19%、B 71.05%。 [特徵與區塊貢獻](../finding/assets/taipei_preprocessing_candidate_selection/03-contributions.png)

### 24. PCA 定位

兩路線 M03 需 6／7 維才達 80%／90%。只取六維的 5 近鄰重疊下降至約 51%–56%。主要輸入維持 8–9 維，二維 PCA 可於後續作圖展示。 [PCA](../finding/assets/taipei_preprocessing_candidate_selection/09-pca.png)

### 25. Research Method Decision Register

新增決策登錄含候選、正反證據、負責人、敏感度、研究及人員狀態。

| ID | 維度 | 建議／契約 | 狀態 | 負責 | 人工 |
| --- | --- | --- | --- | --- | --- |
| D01 | 觀察單位 | 合併估計及逐年以里為觀察單位 | Established research contract | DE | 既有契約；本次人工確認待補 |
| D02 | 樣本權重 | 模型等里權；profile 同時報分母加權比例 | Established research contract | DA | 既有契約；本次人工確認待補 |
| D03 | 主要配對 | S0 主規格 | Established research contract | DE | 既有契約；本次人工確認待補 |
| D04 | 配對敏感度 | 並列固定與重擬 | Required sensitivity | DE | pending_student_approval |
| D05 | 歷史地理 | 按需要補充 | Optional sensitivity | DE | pending_student_approval |
| D06 | 特徵集合 | A1 主候選，A2 必要 | Recommended primary candidate | DA | pending_student_approval |
| D07 | 路口定義 | 寬鬆為主候選 | Required sensitivity | DA | pending_student_approval |
| D08 | 比例估計 | 相容主候選，Raw 基準，EB 必要敏感度 | Recommended primary candidate | DA | pending_student_approval |
| D09 | 固定強度 | 低 m 補充，高 m 與 0.5 診斷 | Optional sensitivity | DA | pending_student_approval |
| D10 | 最低分母 | T0 主；T5／T10 敏感 | Recommended primary candidate | DE／DA | pending_student_approval |
| D11 | 標準化 | Standard 主，Robust 補充 | Recommended primary candidate | DA | pending_student_approval |
| D12 | 特徵權重 | 兩者並列 | Recommended primary candidate | DA | pending_student_approval |
| D13 | PCA | 原 8–9 維，PCA 診斷 | Diagnostic only | DA | pending_student_approval |
| D14 | 主要演算法 | 獨立路線候選 | Recommended primary candidate | DA | pending_student_approval |
| D15 | 替代演算法 | 同年度同 K 比較 | Required sensitivity | DA | pending_student_approval |
| D16 | 候選群數 | 2–8 作事前搜尋候選 | Pending human approval | PM／DA | pending_student_approval |
| D17 | 模型選擇 | 多準則並列；書面決策 | Pending human approval | PM／DA | pending_student_approval |
| D18 | 時間隔離 | B 選擇與模型中心限 2024 | Established research contract | DE／DA | 既有契約；本次人工確認待補 |
| D19 | 排除模型輸入 | 排除於 A 主模型 | Not recommended | DA | pending_student_approval |

### 26. 五層候選計畫

第一層兩路線的 M03/M04 才完整 K 搜尋。第二 Raw 基準；第三 EB/A2/strict；第四門檻、S1 與歷史補充；第五 Robust、原尺度相容及固定 m 等補充。計畫保存 80 個鍵，每組明示固定應用、重擬或有限比較。 [候選分層完整紀錄](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.json)

## D. Chapter 4 Clustering Protocol

### 27. 建議單元架構

既有 Chapter 4 規劃保留，以下為送審的細分單元。章節尚待核准。

| 單元 | 題目／目標 | 輸入／依賴 | 方法 | 交付／驗收 | 限制 |
| --- | --- | --- | --- | --- | --- |
| 4.1 | Clustering Model Design & Baseline／固定主候選模型與基準 | 簽核 protocol、Unit 3.6 主矩陣／Chapter 3 核准；另行授權開始 | 等里權 K-means++ 及既定搜尋規劃 | 執行契約、版本、種子與基準／矩陣/權重/輸入指紋吻合 | 先處理主候選與基準 |
| 4.2 | K Selection & Cluster Validation／比較有限 K 品質與規模 | 4.1 成果；各路線自己的訓練資料／4.1 | inertia/elbow、silhouette、CH、DB、規模 | 指標與分群輪廓比較表／多標準、列出失敗及無穩定分群的可能 | B 限 2024；K1 不算多群指標 |
| 4.3 | Cluster Stability & Algorithm Comparison／檢查起點、子樣本及算法 | 4.1–4.2 的短名單／4.2 | 多起點、固定矩陣子抽樣、Ward 同 K | 穩定性、dendrogram 與共識限制／共同 ID、種子、對齊與規模核對 | Ward 同年度；不稱原生時間外指派 |
| 4.4 | Cluster Profiling & Interpretation／建立事故組成輪廓 | 有效群組、A 原/平滑比例與分母／4.2–4.3 | 等里與事故分母加權、群內及地理描述 | 群組輪廓、低分母與命名依據／可解讀、有 N 與保留缺失 | 僅 A 命名；B/C 於 Chapter 5 |
| 4.5 | Preprocessing & Spatial Specification Sensitivity／分辨估計、門檻及配對影響 | 3.6 限量矩陣、4.2–4.4 模型／4.2–4.4 | 固定應用、對應重擬、共同里比較 | S1 必要與 T5/10／特徵敏感度／拆解資料、前處理、中心變化 | 不重跑上游；S2/3 限量 |
| 4.6 | Cross-year Temporal Stability／用固定 2024 模型指派 2025 | 已凍結 2024 模型及對應年度矩陣／B 4.2–4.5 模型決策 | 最近中心、共同里轉移、四種資格 | 轉移表、覆蓋、不適用里／先前凍結記錄與 hash；相同參數 ID | 2025 只應用；公館里 NA |
| 4.7 | Final Cluster Selection & Delivery／綜合可解釋性與穩健性 | 各單元結果、人工審查／4.1–4.6 | 多準則比較並列；有條件交付 | 選擇紀錄或無穩定群組、群組資料與契約／人員審查、版本固定、外部隔離 | Chapter 5 另行核准 |

### 28. K-means 方法計畫

行政里等權，最小化群內平方歐氏距離。初始化 k-means++，n_init=50、max_iter=300，預擬種子 A 37401、B 37402。保存 inertia、群中心、labels、輸入矩陣 SHA、實際 tol／迭代／收斂及版本。設定待 Chapter 4 核准。

### 29. Ward 方法計畫

以同樣本、同候選矩陣、同 K 及歐氏距離比較。保存 dendrogram、群尺寸、指標與 K-means 的 ARI/NMI。Ward 無原生時間外 predict；若另立最近訓練中心規則，另行授權及標明。

### 30. K 候選範圍

K=2–8 限量候選，K=1 只作 inertia 與無分群基準。9 或 10 需要可解釋性、規模及人工理由。最終 K 待分析，亦保留連續型態或無穩定群組的可能。

### 31. 內部模型評估

| 指標 | 公式 | 適用 | 限制 |
| --- | --- | --- | --- |
| Inertia | W_K=Σ_g Σ_{i∈g} \|\|z_i−μ_g\|\|² | 同矩陣，同尺度；K=1 可做基準 | 全局最小值隨 K 不增；多起點有限解可能波動。跨尺度／維度不直接比較。 |
| Elbow | W_(K−1)−W_K；可並列相對下降率 | 同資料／同尺度 | 下降率與曲線僅輔助；若無明顯拐點據實報告。 |
| Silhouette | s_i=(b_i−a_i)/max(a_i,b_i)；a 同群平均距離，b 最近其他群平均距離 | 2 ≤有效群數<N；singleton 按 sklearn 為 0 | 範圍 −1 到 1；距離、尺度、樣本皆影響。 |
| Calinski–Harabasz | [B_K/(K−1)]/[W_K/(N−K)]，B_K=Σ_g n_g\|\|μ_g−μ\|\|² | 2 ≤有效群數<N；標記 W=0 退化 | 大值偏好組間分離，多個 K 不可無條件比較。 |
| Davies–Bouldin | K⁻¹ Σ_i max_(j≠i) [(s_i+s_j)/d(μ_i,μ_j)]，s 群內至中心平均距離 | 2 ≤有效群數<N 且中心距離可定義；重合中心明示 | 較小通常較集中／分離；與特徵度量綁定。 |
| Cluster size | n_g、n_g/N、min_g n_g | 有效 N 及共同樣本分母 | 小群須結合穩定與輪廓，另報失敗／空群；無任意最小群門檻。 |
| Per-cluster silhouette | 按群列 s_i 均值、中位數、分布與負值比例 | 同 silhouette；保留有效樣本 | 總平均可掩蓋小群或邊界；並列分布。 |

### 32. 初始化穩定性

同矩陣與同 K 使用固定種子列重擬，保存收斂、inertia、有效群數與共同里對照。ARI/NMI 不受標籤置換影響。

### 33. Subsampling 穩定性

建議抽 80% 行政里、不放回、50 輪，A/B 固定種子 37501/37502。保留各輪 ID，比較各輪與主樣本的共同里。固定完整前處理只考察特徵空間中的分群波動；全流程重估須另行設計與授權。

### 34. 模型選擇原則

內部品質、穩定性、規模、事故組成解釋及敏感度並列，不使用任意加權總分。對多種 K 記錄理由及退化狀態；外部資料於分群模型鎖定後才納比較。

### 35. 群組規模及解釋性

未來報群組里數、觀測事故、原比例等里均值／分母加權、平滑摘要、尺度化中心、群內變異、分布、低分母及地理。按 A 的事故組成定名，避免先驗環境或風險稱呼。

### 36. 標籤對齊

同 K 先比較不依標籤排列的 ARI/NMI，再以共同有效里列聯表及 Hungarian 最大化重疊；列一致率與群組 Jaccard。不同 K 明示未配對、拆分、合併。2025 固定模型保留 2024 原標籤。

### 37. 比例估計敏感度

主要相容估計對照 M01/M02 原比例、M06 EB；低強度 m=5/10/20 屬限量補充。用各自完整與共同比較樣本呈現差異。

### 38. 特徵集合敏感度

A2（含多人受傷）以及其區塊等權 M08 為必要；嚴格／寬鬆路口及 A2-strict 檢查定義敏感度。

### 39. 低分母敏感度

保留 T0 主候選、T5/T10 的固定 T0 與重新擬合前處理；比較覆蓋、共同里、地理與輪廓。T20/T30/T50 只留既有壓力診斷。

### 40. S0–S3 空間規格敏感度

S0 為保守，S1 幾何唯一必做，S2/S3 歷史配對補充。固定 S0 前處理與中心只改配對；替代規格重擬同時改估計／尺度及中心。必要時用同配對與固定前處理另重擬中心，分開各來源。

### 41. Route A 流程

S0 兩年合併描述性分群，T0 主矩陣為 456×8；M03/M04 並列。預定有限 K 搜尋、穩定、輪廓與敏感度；模型鎖定後交 Chapter 5。

### 42. Route B 流程

2024 先核對凍結候選，獨立決定方法與 K、保存模型、中心和決策 hash，之後才讀 2025 對應候選。固定模型指派、共同里轉移與資格變動作不同表。 [研究流程](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3-route-workflow.png)

### 43. 2024-only 模型選擇

資料驅動方法證據只取凍結 Unit 3.6 2024 紀錄與未來 2024 分群結果。兩路線共用事前 K 範圍但各自選擇，B 不取合併期排名結果。

### 44. 2025 固定模型指派

既有的 18 組 2025 轉換使用各自完全相同的 2024 參數 ID。後續只用獲准的對應候選和固定群中心，解讀為已觀測事故組成的時間外指派。研究者曾接觸 2025 描述性資訊。

### 45. 年度資格

| 門檻 | 2024 有效 | 2025 有效 | 共同 | 僅 2024 | 僅 2025 | 兩年皆不合格 |
| --- | --- | --- | --- | --- | --- | --- |
| T0 | 456 | 455 | 455 | 1 | 0 | 0 |
| T5 | 445 | 451 | 445 | 0 | 6 | 5 |
| T10 | 432 | 433 | 422 | 10 | 11 | 13 |

完整表保存四類里碼。新合格者分開描述，公館里 2025 零分母仍在骨架而不指派。

### 46. 指派可靠性

列最近與次近中心、距離差、個別適用 silhouette、原分母及 Wilson 寬、估計方法一致程度。描述性旗標不作未校準機率或自動排除，保留 T0 結果及資格。

## E. Research Findings and Limitations

### 47. 第一項 Research Finding 草案

RQ1 的候選內容為臺北市行政里事故組成具有空間異質性。主要規格及多數比例估計敏感度設定下，區內變異大於區間；側撞有相對較強的空間自相關。完整可執行 Finding 為 Pending student review。 [候選 Finding](../finding/taipei_village_spatial_heterogeneity_finding.ipynb)

### 48. 數值及圖表證據

S0 合併期九項皆以區內變異為主，側撞區內占 58.88%。精確 Queen I=0.401904（453 里），四權重範圍 0.395963–0.431100。 [區內／區間變異](../finding/assets/taipei_spatial_heterogeneity_analysis/05-district-variance.png) · [四權重 Moran I](../finding/assets/taipei_spatial_heterogeneity_analysis/12-moran-comparison.png)

| 特徵 | 區內比例 | 區間比例 |
| --- | --- | --- |
| 早尖峰 | 93.90% | 6.10% |
| 晚尖峰 | 95.68% | 4.32% |
| 深夜 | 90.43% | 9.57% |
| 週末 | 94.34% | 5.66% |
| 路口及附近 | 93.97% | 6.03% |
| 追撞 | 83.78% | 16.22% |
| 側撞 | 58.88% | 41.12% |
| 人車碰撞代理 | 90.25% | 9.75% |
| 多人受傷 | 85.99% | 14.01% |

### 49. Finding 敏感度及例外

區內高於區間在合併期 318/324，2024 為 324/324。側撞為最高 I 在合併期 144/144，2024 為 143/144。六個區間較高格皆為 Pooled、側撞、T50（52.75%–53.20%）。2024 的排名例外為 T50、EB、KNN8 的多人受傷。

各敏感度格共用資料，頻數不是研究假說成立機率。SS 未進確認性顯著性檢驗，空間排列受異質分母與可交換性限制。里層 MAUP、邊界、暴露及因果限制保留，分群仍待分析。

### 50. 方法證據與實質 Finding

區內外異質性及側撞空間相依為 RQ1 實質候選。比例預測驗證、PCA、加權、代表性損失支持方法選擇；低分母和 NA 是資料診斷。MAUP、暴露與有限觀測是研究限制。

### 51. Dataset B／C 外部比較契約

正式群組固定後依規格、字串里碼、年度一對一連接。戶籍非暴露，地點非住址，B2 為可靠辨識與不確定性，B3 記資料時效含 2026 補充，C 各類死亡、2–30 日死亡與 R20 分列。檢查相依、缺失和共享資訊。

| 用途 | Registry 內容 |
| --- | --- |
| B1 | population_density、elderly_ratio、children_ratio |
| B2 | residential_observed_share、commercial_observed_share、industrial_observed_share、educational_observed_share、park_green_observed_share、identified_zoning_coverage_share、uncertain_union_share |
| B3_primary | osm_road_density、osm_major_road_ratio |
| B3_conditional | observed_signal_location_density、crosswalk_area_ratio、median_annotated_road_width |
| B3_2026_snapshot | mrt_entrance_buffer_500m_ratio、mrt_entrance_density |
| C | observed_accident_count、injuries_observed_sum、fatalities_source_observed_sum、fatalities_2_30d_observed_sum、mean_injuries_per_accident、source_positive_fatality_ratio、observed_accidents_per_fixed_km2、mean_annual_observed_accidents_per_fixed_km2、historical_mean_annual_accidents_per_km2 |

### 52. Research Risk and Limitation Register

| 類型 | 問題 | 證據 | 現行緩解 | 剩餘風險 | 章節 | 阻礙本地技術準備 |
| --- | --- | --- | --- | --- | --- | --- |
| Data Coverage | 事故觀測不覆蓋全部交通活動 | 2.7／3.1 僅保留發布觀測 | 以觀測事故構成、固定欄位定義報告 | 未知觀測與通報機制 | 4–5 | 否 |
| Event Identification | 缺官方跨來源唯一事故 ID | 1.1／2.1 第一當事人合約 | 固定已驗證 record_id 與候選母體 | 無法單靠資料完全識別事件 | 4–5 | 否 |
| Spatial Assignment | 來源行政區與點位可能不一致 | 2.2 S0／S1 差異 | 保守主規格及固定／重擬敏感度 | 個別里不確定 | 4.5 | 否 |
| Geographic Vintage | 固定里界未必適用兩年度 | 1.2／1.7／2.2 歷史地理核對 | 固定里碼並留 S2/S3 | 歷史界線及地區效應未分辨 | 4.5–5 | 否 |
| MAUP | 空間單元與尺度會改變結果 | 3.4 里與行政區分解 | 清楚註明里層級及替代權重 | 不能外推其他界線或人員 | 4–5 | 否 |
| Low Count | 分母 1–4 的比例有高不確定性 | 3.5 Wilson；公館 2025 為零 | T0、T5/T10 與分母旗標 | 小樣本群組指派仍脆弱 | 4.2–4.6 | 否 |
| Smoothing | 收縮可能壓縮在地差異 | 3.5 側撞變異保留及模擬 | Raw、相容及 EB 並列 | 未知真值、超參數不確定性 | 4.5 | 否 |
| Feature Design | 定義、強度、標準化及權重具選擇 | 3.6 M03/M04 近鄰變化 | 凍結候選、限量配對及審查 | 限制事故組成可辨識性 | 4 | 否 |
| Clustering | 資料或為連續異質性 | 3.6 距離診斷缺群組證據 | 有限搜尋，保留無穩定群組結論 | 群數、形狀及解釋待研究 | 4 | 否 |
| Spatial Dependence | 地理近鄰可能相關 | 3.4 四種 Moran I | 分組比較另考量空間依賴、排列限制 | 有效推論樣本及變異未知 | 4–5 | 否 |
| Exposure | 缺完整交通暴露量 | 2.7 設籍人口定義及資料限制 | 只述事故組成與事故負擔 | 不能估計個人交通風險 | 4–5 | 否 |
| Temporal Validation | 研究者曾接觸 2025 的描述性結果 | 3.1／3.6 凍結證據 | 模型決策另以 2024-only 凍結 | 非完全盲測、年度資料特性可能改變 | 4.6 | 否 |
| External Data | 人口／分區／道路有時效與品質限制 | 2.4–2.7／3.1 B 資料來源契約 | B2 品質、B3 版本和快照分列 | 完整實際土地使用仍缺 | 5 | 否 |
| Causality | 描述性關聯不足建立因果 | PROJECT.md D 原版範圍 | 避免生態謬誤、暴露及跨年因果推論 | 未測混雜及機制 | 4–5 | 否 |
| Reproducibility | Mode B、來源授權、跨機器與即時遠端待驗 | Analysis-ready validator 與固定輸入 | Mode A hash、冷核心及 validator | 完整上游與人員交付待審 | 3–5 | 否 |

### 53. 尚未確定的研究政策

主 Pipeline、估計、尺度、權重、特徵與替代、分母和實際模型參數、K 與正式 Finding 採用等待學生審查，外部比較待 Chapter 5。

## F. Readiness and Delivery

### 54. Clustering Analysis Protocol

機器可讀與人類可讀版本並列，版本 1.0，`pending_student_approval`。保存 80 既有矩陣鍵、每組定位、版本、候選、假設、收斂、數值與解讀、穩定性、B/C 隔離、失敗處理及停止。 [Protocol JSON](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.json) · [人類可讀計畫](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.md)

### 55. Clustering Readiness Validator

CLI 唯讀驗證 Unit 3.1–3.6、正式資料、矩陣鍵與內容 SHA、參數、凍結、資格、計畫範圍與核准。預設回傳技術狀態；`--require-execution` 另驗學生授權門檻，兩者分離。 [驗證程式](../finding/validate_taipei_clustering_ready.py)

### 56. 驗證器實際結果

| 狀態 | 實際值 |
| --- | --- |
| technical_ready | true |
| protocol_approved | false |
| chapter4_execution_authorized | false |
| full_upstream_reproduction_verified | false |

實際 CLI 一般檢查退出碼 0，要求執行授權檢查退出碼 2。 [準備度輸出](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/readiness_validation.json)

### 57. 失敗案例測試

四種獨立隔離資料測試皆禁止進入執行。測試檔位於忽略的 `data/temp/`，正式檔未改。

| 案例 | 回報原因 | 拒絕執行 |
| --- | --- | --- |
| missing_input | Missing necessary input | 是 |
| hash_mismatch | SHA-256 mismatch | 是 |
| feature_order | Feature order | 是 |
| frozen_parameter | Frozen 2024 parameter mismatch | 是 |

### 58. Notebook 執行結果

DSSI Urban Crash 的乾淨核心分別執行綜整 6 個 code cells／8 圖、Finding 草案 2 cells／2 圖，保存實際輸出。沿用前序圖，新增流程架構一張。

### 59. 獨立數值及矩陣重現

原 29 檔與實際 80 矩陣 canonical SHA、45 參數一致。以區內／區間分解公式、邊表列標準化 Moran I、直接歐氏距離／Spearman 及年度里碼集合獨立核對。浮點驗證容差 1e−10；固定指紋逐 bytes 相符。

### 60. Chapter 3 完整成果清單

清單含 3.1–3.6 共 114 項及 3.7 的本地交付，逐檔列用途、SHA、上游、Git 追蹤、人工審查及 Chapter 4 需要程度。清單封裝前的正式成果及本報告雜湊皆已納入。清單檔本身採自述，`data/temp` 為非交付。 [完整交付清單](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_delivery_inventory.json)

### 61. 新增、修改檔與必要 SHA-256

新版統計、契約及 Notebook 保存實測 bytes 與 SHA。交付清單最後產生以記錄本報告的 bytes 與 SHA，避免循環。

| 檔案 | bytes | SHA-256 |
| --- | --- | --- |
| [taipei_eda_synthesis_and_clustering_readiness.ipynb](../finding/taipei_eda_synthesis_and_clustering_readiness.ipynb) | 1,237,887 | `60251d379e131e454fefeae60f108b59ae103892b2cb50c06c3107af283d437c` |
| [taipei_village_spatial_heterogeneity_finding.ipynb](../finding/taipei_village_spatial_heterogeneity_finding.ipynb) | 316,940 | `a31a78074aeab5ee88bebceeec45334f7ba12492911e273a7c05dd9d6d493a2a` |
| [taipei_eda_synthesis_support.py](../finding/taipei_eda_synthesis_support.py) | 53,108 | `736e37aa43533b78a29e89c7edd3908f861569fa847523b1e72eeef813d7fba3` |
| [validate_taipei_clustering_ready.py](../finding/validate_taipei_clustering_ready.py) | 7,110 | `0fd9a3f2a23cfc6b1fd13c73959b41552a917ec90acc1766f068840d3759bf78` |
| [chapter3_synthesis_tables.json](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_synthesis_tables.json) | 354,148 | `92a4d995d0cdb5c0f47fe143db21e28de6d4f89c80d19c24866e369b04a8da00` |
| [clustering_analysis_protocol.json](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.json) | 102,623 | `87be1d5f0205a21d722a9dd39ea44ee00998f3c621736fc4959830ac504abd6b` |
| [clustering_analysis_protocol.md](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.md) | 9,691 | `56710f5dd47e982f69bcf5df583c82f8b9c8b8e70cca2f38ca69d0d03b4b28d7` |
| [readiness_validation.json](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/readiness_validation.json) | 1,271 | `99488fa6be30503fac679f08b8178222a02eb265247aa0eaa215496c27e9c4b9` |
| [chapter3-route-workflow.png](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3-route-workflow.png) | 97,429 | `170dae49f47237cff63a6e9d71cbb72f6b87c9e0d1a5ab2d9ea6cdc550792ce0` |
| [PROJECT.md](../PROJECT.md) | 278,055 | `dcca3ac2662c41dbef3f35d5d231bc92d7d11f6187481f24acbe83c19b6cbcbb` |
| [chapter3_delivery_inventory.json](../finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_delivery_inventory.json) | 交付索引自述 | 封裝後獨立核對 |
| 本完成報告 | 45,474 | 見交付清單 |

### 62. PROJECT.md 更新摘要

補記 3.6 審查及 Git、3.7 數值與研究問題、方法決策、候選 Finding、Chapter 4 計畫、Route B 凍結、學生授權及停止狀態。保留前序歷史、共同作者與既有研究問題。 [PROJECT.md](../PROJECT.md)

### 63. Chapter 0–2 與 Unit 3.1–3.6 成果保護

比較了 348 個既有非 raw 工作區檔案 SHA，均一致。固定地理與必要輸入另逐檔驗證。唯一變動的既有檔為授權更新的 PROJECT.md。

### 64. Git 最終狀態

`main`、HEAD 及本機快取仍為 `c0c20e7aba095b3bdea2de98975541a390d242e1`；空暫存區。21 項原 Unit 3.6 檔及本單元 11 新檔仍於工作區，Git 操作為唯讀。課程候選提交訊息為 `完成 Unit 3.7 EDA 綜整與分群準備`。

### 65. 成員實際貢獻及人工驗收

預定角色與共同作者已保存。Codex 協助本地工作；個別學生成果、人工審查、教師驗收及提交待據實記錄。

### 66. 研究及交付限制

Mode A 與既有地理驗證不代表完整 Mode B 上游重現。歷史的 113 固定依賴有既有本機檢查紀錄；原 ZIP、來源授權、跨機器及遠端狀態仍待依既有交付契約處理。

### 67. Acceptance Criteria 逐項核對

| 項 | 驗收條件 | 本地結果 |
| --- | --- | --- |
| 1 | Chapter 2 五項版本 | 通過 |
| 2 | 3.1–3.5 固定交接 | 通過 |
| 3 | 3.6 九項固定成果 | 通過 |
| 4 | 80 組矩陣 | 通過 |
| 5 | 45 組參數 | 通過 |
| 6 | 293,973 列 | 通過 |
| 7 | 36,480 列 | 通過 |
| 8 | 必要候選重建 | 通過 |
| 9 | 特徵順序 | 通過 |
| 10 | 證據清單 | 通過 |
| 11 | 數值可回查 | 通過 |
| 12 | RQ 對應 | 通過 |
| 13 | 證據及待分析分離 | 通過 |
| 14 | 方法登錄 | 通過 |
| 15 | A1／A2 定位 | 通過 |
| 16 | 比例證據及限制 | 通過 |
| 17 | T0/T5/T10 | 通過 |
| 18 | M03／M04 並列 | 通過 |
| 19 | PCA 定位 | 通過 |
| 20 | 分層搜尋 | 通過 |
| 21 | K-means | 通過 |
| 22 | Ward 及時間限制 | 通過 |
| 23 | K 範圍 | 通過 |
| 24 | 內部評估 | 通過 |
| 25 | 群組穩定性 | 通過 |
| 26 | 輪廓與對齊 | 通過 |
| 27 | 空間敏感度 | 通過 |
| 28 | Route A | 通過 |
| 29 | Route B 隔離 | 通過 |
| 30 | 年度資格及轉換 | 通過 |
| 31 | 外部 B／C 隔離 | 通過 |
| 32 | Finding 草案 | 通過 |
| 33 | 例外完整 | 通過 |
| 34 | 限制清單 | 通過 |
| 35 | 可機讀計畫 | 通過 |
| 36 | 驗證器 | 通過 |
| 37 | 四個失敗案例 | 通過 |
| 38 | 準備與核准獨立 | 通過 |
| 39 | 交付清單 | 通過 |
| 40 | 乾淨核心 | 通過 |
| 41 | 數值及矩陣核對 | 通過 |
| 42 | PROJECT 更新 | 通過 |
| 43 | 前序保護 | 通過 |
| 44 | 停於前處理與綜整 | 通過 |
| 45 | 最終 K 待定 | 通過 |
| 46 | Git 唯讀 | 通過 |
| 47 | Chapter 4 未啟動 | 通過 |
| 48 | 學生最終審查條件 | 通過 |

### 68. Chapter 3 最終技術完成

本地技術完成，具備最終學生審查條件。人工驗收維持待確認。

### 69. Chapter 4 技術準備

Mode A 固定版本、本地環境、候選矩陣及計畫均通過技術檢查。計畫待核准、執行未授權。

### 70. 仍需學生核准的決策

審查 RQ1 草案、A1／估計／門檻及 M03/M04 並列策略、限定搜尋及穩定性設計。Chapter 4 計畫與啟動需分別確認。

## 結束狀態

| 狀態 | 結果 |
| --- | --- |
| Chapter 3 技術完成 | 是（本地 Mode A） |
| Chapter 3 人工驗收 | 待確認 |
| Clustering technical readiness | True |
| Chapter 4 protocol approval | Pending |
| Chapter 4 execution authorization | False |
| Full Mode B reproduction | 本次未驗證；依既有完整上游交付限制 |
| Git Commit | 未由 Codex 執行 |
| Git Push | 未由 Codex 執行 |
