# 研究架構修訂 2.0 — 方案 C

2026-11-30｜學生已採用，整組及教授確認待完成

學生決策原文「好，改採方案C」。保留現有描述性分群及群組外部比較，新增不依賴群組標籤的直接關聯分析。歷史 D 改良版的都市環境獨立分群與雙重分群移為非核心選用研究。

## 研究題目

- 原題目：都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群分析為例。英文為 Urban Spatial Heterogeneity and Traffic Accident Patterns: A Clustering-Based Analysis of Taipei City。
- 新題目提案：都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群與關聯分析為例。英文為 Urban Spatial Heterogeneity and Traffic Accident Patterns: A Clustering and Association Analysis of Taipei City。
- 原題目及已發表研究檔案維持，待全體組員與教授確認題目提案。

## 研究設計及章節

- Track A 執行資料驅動的描述性分型及外部比較。Route A 是 2024–2025 合併；Route B 以 2024 擬合並於獲授權後凍結指派 2025。
- Track B 探索都市環境與里級事故組成及負擔的直接統計關聯，不依賴群組標籤。
- Track B 暫定 RQ7。都市環境特徵與交通事故組成及事故負擔之間具有哪些直接統計關聯？這些關聯是否對不同年度、空間配對規格及統計模型具有穩健性？
- 計畫於 Unit 4.7 凍結 Track A 方法。不同研究版本的調整須另經學生授權；直接關聯結果不回饋分群選模。

| Chapter | 規劃 |
| --- | --- |
| 0 | Project Setup |
| 1 | Data Validation |
| 2 | Data Engineering |
| 3 | Exploratory Data Analysis |
| 4 | Accident Pattern Clustering |
| 5 | Cluster-based External Comparison |
| 6 | Direct Association Analysis |
| 7 | Integrated Research Findings |
| 8 | Prediction（暫緩） |
| 9 | Research Delivery |

### Chapter 6 初步單元

- 6.1 Association Research Design
- 6.2 Correlation & Exploratory Association
- 6.3 Accident Composition Modeling
- 6.4 Accident Burden Modeling
- 6.5 Spatial & Temporal Robustness

### Chapter 7 初步單元

- 7.1 Cross-track Evidence Integration
- 7.2 Integrated Findings & Implications

## 研究證據、限制與後續確認

| 固定候選 | Silhouette | K-means 固定子樣本 ARI 中位數 | Ward 自身 ARI 中位數 | 位置 BSS 中位數占比 |
| --- | --- | --- | --- | --- |
| B-M04-K2 | 0.193 | 0.978 | 0.378 | 75.4% |
| A-M04-K2 | 0.199 | 0.935 | 0.385 | 73.8% |
| A-M03-K3 | 0.124 | 0.890 | 0.214 | 此規格未估子樣本區塊比例 |

穩定的切分仍可能由個別特徵主導，並呈現尺度或演算法敏感性。直接關聯分析可檢查分群分類未能完整保留的變異。研究保留連續異質性的可能性，採關聯而非因果解讀。

保留正式資料、原模型及標籤、固定舊 Notebook、原 RQ1–RQ6、原歷史章節與已核准 Finding 01。正式假說、模型與多重比較待 6.1 另行核准。現階段假說是在已接觸資料後提出。

本次執行限 Unit 4.4。[研究架構 JSON](research_framework_revision_v2.json) · [Track B 規劃](track_b_research_plan.json)
