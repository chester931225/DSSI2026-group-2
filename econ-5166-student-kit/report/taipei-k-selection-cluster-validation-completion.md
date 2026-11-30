# Unit 4.2 — 群數搜尋與分群內部驗證完成報告

2026-11-30｜Mode A 本地技術完成｜等待學生審查

[正式 Notebook](../finding/taipei_k_selection_cluster_validation.ipynb) · [模型索引](../finding/assets/taipei_k_selection_cluster_validation/k_search_model_registry.json) · [完整診斷](../finding/assets/taipei_k_selection_cluster_validation/k_selection_metrics.json) · [候選短名單](../finding/assets/taipei_k_selection_cluster_validation/candidate_k_shortlist.json) · [Unit 4.3 交接](../finding/assets/taipei_k_selection_cluster_validation/unit43_handoff.json)

## A. 執行背景

### 1. 執行摘要

Unit 4.2 於 2026-11-30 以 Mode A 本地完成。四個 Pipeline 各比較 K=2–8，保留次階段短名單。

### 2. 教師規範與技能

使用 AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md、stat-analysis、data-preparation、maintain-project-context 及 template-stat-analysis.ipynb。正式交付為附執行輸出的 Notebook。

### 3. 預定分工及實際工作

詹明翰（DA）負責群數搜尋與統計診斷，謝子詮（DE）協助版本與資料契約，曾翊涵（PM）審查範圍與成果。共同作者三人。Codex 實際協助編寫、擬合、分析、重現、Notebook 與圖表；各成員人工工作待據實登錄。

### 4. Git 起始狀態

`main` 的 HEAD 與本機快取 origin/main 為 `f2b78de78901aae8de8e37f413f0e34941ca179a`，含 3.6／3.7。起始狀態為 PROJECT.md 已修改、23 個 Unit 4.1 未追蹤檔、暫存區為空。

### 5. 學生執行授權

本次學生接受 Unit 4.1 技術審查報告，授權執行 Unit 4.2 的搜尋及內部診斷。[授權紀錄](../finding/assets/taipei_k_selection_cluster_validation/unit42_student_approval.json)

### 6. Protocol 與運算閘門

原 Protocol 1.0 與 4.1 核准附錄原樣保存。1.0-4.2 的 SHA-256 為 `09df401c3306f76c9f001513fe5a981db1304dc364ddebfc06bb746f58fce76e`。實際閘門 technical_ready、protocol_approved、chapter4_execution_authorized 均為 true，authorized_unit=4.2。[版本化附錄](../finding/assets/taipei_k_selection_cluster_validation/clustering_analysis_protocol_approved_v1_0_4_2.json)

### 7. 負向測試

缺少本次授權、內容受竄改造成 Protocol SHA-256 不符、嘗試執行 4.3，三項均拒絕。[驗證明細](../finding/assets/taipei_k_selection_cluster_validation/execution_readiness.json)

### 8. 固定上游版本

獨立執行 Chapter 2 分析就緒驗證器，五項輸出固定 SHA-256 全數符合。閘門核對 Chapter 3 的 29＋8 項成果、7 項 GIS 輸入及 Unit 4.1 的 16 項固定交接，共 65 項已列 SHA-256 的輸入。原 Finding 01 核准採用記錄、原 Notebook 及 B 的 2024-only 已凍結前處理皆延用。

## B. 模型搜尋

### 9. 矩陣驗證

八組 S0／T0／A1 矩陣各為 456×8，canonical SHA-256、欄位順序、里序、T0 資格、參數 ID、有效分母、比例方法及權重均核對。技術驗證器讀取 80 組矩陣結構；正式模型只取得八組指定資料。

### 10. Route A／B 分離

B 僅使用 S0/T0 2024 的 456 里及 21,920 件事故。B 的模型、指標和短名單凍結後，再擬合 A 的 456 里及 44,212 件合併事故。年度 2025 僅核對版本與結構。

### 11. 固定 K-means 設定

k-means++、n_init=50、max_iter=300、tol=0.0001、Lloyd、copy_x=True、sample_weight=None，一個擬合執行緒，A seed 37401，B seed 37402。實際環境 Python 3.12.2、numpy 2.5.5、scipy 1.18.1、pandas 3.1.1、scikit-learn 1.9.1、threadpoolctl 3.8.0、matplotlib 3.11.2、nbformat 5.11.1、nbclient 0.11.0。

### 12. 重用 K=2

八組原始群中心及標籤與原成果核對一致。重用條件包括指紋、參數 ID、里序、配置及 verified。

### 13. 新增 K=3–8

M03/M04 兩路線各六組，共 24 組依固定配置擬合。

### 14. 主要候選完整性

兩路線 × 兩種權重 × 七種 K，共 28 組及 12,768 里×模型列。

### 15. 原比例基準

補充 A/B 的 M01、M02 K=2 共四組。完整逐里輸出包含 14,592 列。

### 16. 收斂與退化

32 組均為 verified，6–37 次迭代，模型警告、重複中心、空群、singleton、最近中心並列均為 0。群中心與成員平均的最大絕對差約 1.78×10⁻¹⁵。

## C. 內部驗證

### 17. K=1 數學基準

沿用八組檔存全體均值中心與 TSS。兩條路線的 M02–M04 均為 3,648，M01 A 為 19.556631，B 為 29.279482。以母體變異乘里數獨立核對。

### 18. Inertia

四條主曲線均隨 K 單調下降。平方距離單位跟隨自身 Pipeline；解讀採同尺度內比較。有限初始化可能使實際曲線非單調。

### 19. 肘部診斷

正規化的 K=1–8 曲線最大弦距提示 A-M03 K=3、B-M03 K=4、兩條 M04 K=3。M03 是逐步下滑，肘點偏弱。M04 的最大改善出現在 K=2，K=3 的弦距提示用作對照。

### 20. 邊際改善

相對 K=1 的累積下降、與前一個 K 的絕對差、前一 K 與 K=1 為分母的比例均保存。M04 K=1→2，B/A 改善 21.95%/21.98%，K=2→3 為 7.30%/8.04%。A 的兩條曲線 K=7→8 邊際改善比前一步略大。

### 21. Silhouette

用普通歐氏里間距離。32 組均保存均值、中位、標準差、P5/P25/P75/P95、極值、負值里數／比例及 N。Singleton 取零，非法有效 K 或重複中心保留缺值及原因。

### 22. 逐群 Silhouette

原標籤逐群分布涵蓋 Silhouette 最佳、鄰近 K、肘距提示和短名單。A-M03 K=8 整體約 0.113，最弱群平均約 0.021，說明整體均值會掩蓋個別分離度。

### 23. 負 Silhouette

主要模型比例 0.88%–13.16%，高端為 B-M03 K=8（60/456）。保留所有原指派。

### 24. Calinski–Harabasz

以成員平均計算 WSS／BSS 並調整自由度；四條 Pipeline 的 CH 最高均為 K=2。

### 25. Davies–Bouldin

使用成員平均，逐群記錄群內平均距離、群中心距離、最不利群及比值。兩條 M03 的最低 DB 均在 K=8，兩條 M04 均在 K=2。

### 26. TSS／WSS／BSS

32 組滿足 TSS=WSS+BSS。Inertia 使用 fitted 中心，WSS 使用成員均值，兩者最大差約 4.09×10⁻¹²。

### 27. 群間變異占比

主要模型在自身空間下 BSS/TSS 由 11.97% 到 48.32%。累積變異改善可反映群數細化，作描述性統計。

### 28. 群組規模與平衡

原標籤規模、占比、大小比及正規化熵均可讀。所有主要模型最小群為 10 里。

### 29. 小群診斷

唯一少於 20 里的群組是 A-M04 K=8 的群 7，人數 10 里，沒有分母 <10 的里，負 Silhouette 占 40%。<5、<10、<20 旗標供診斷。

### 30. 低分母集中

逐群保存最低有效分母中位數/IQR、1–4、<5、<10、觀測事故數及 Wilson 最大寬度的摘要。主要模型最高 <10 集中比例是 B-M03 K=7 群 5 的 8/55（14.55%）。小群主要由低分母構成的情形未出現。

### 31. 指派 margin

保存最近、次近、普通歐氏距離及差值，除以次近距離取得相對 margin，零分母單獨標記。本次無並列。相對 margin 與 Silhouette 的 Pearson 為 0.736–0.922，Spearman 為 0.726–0.936，兩種距離診斷仍無法換算為機率。

## D. 模型結構與比較

### 32. 初步事故輪廓

逐群保存八欄原比的等里均值、中位數、分子和分母總和、Σx/Σn、相容平滑均值及群間差。M04 K=2 的路口附近原比例群均值 B 約 48.9%/69.4%，A 約 49.6%/68.5%。

### 33. 群中心反轉換

按固化權重平方根、尺度和偏移反轉換。反轉換後的成員中心核對至相應原比／平滑平均，擬合中心在比例合法範圍。

### 34. 相鄰 K 變動

24 組相鄰 K 的 ARI 範圍 0.406–0.737，列聯與列／欄占比均保存。

### 35. Split／merge

20% 描述旗標在 24 組全數發現多向分流，20 組發現多向匯入。相鄰 K 各自擬合，保留多對多的原始重疊。

### 36. 同 K ARI

B 的 K=2 為 0.030，K=3 最高為 0.293。A 的 K=2 為 0.020，K=6 最高為 0.327。其他 K 一致性高於 K=2，但方法差異仍明顯。

### 37. 同 K NMI

B 的 NMI 從 K=2 的 0.023 到 K=8 的 0.401；A 從 K=2 的 0.022 到 K=6 的 0.401。兩種指標對較一致的 K 並非完全相同。

### 38. 標籤對齊

同 K Hungarian 最大重疊，保留原標籤、映射、Jaccard、差異里數及群規模差。對齊後原比例輪廓在兩路線每個 K 的平均絕對差均以位置區塊最大。兩套權重均值得帶入 4.3。

### 39. 共同空間

56 組固定標籤評估。兩路線每個 K，Silhouette、CH、DB 在 M03 評估空間均以 M03 標籤較佳，在 M04 空間均以 M04 標籤較佳。B 的 M04 K=2 Silhouette 由自身尺度 0.193 降至共同 M03 的 0.100，低於 M03 的 0.111。A 相應值為 0.199、0.104、0.125。

### 40. 區塊診斷

84 組未加權 M03 空間的區塊拆解都可加總回完整 TSS／WSS／BSS。M04 K=2 的路口附近比例約占共同空間總 BSS 的 75.3%（B）與 74.9%（A），位置區塊自身 BSS/TSS 約 59.5% 與 59.4%。較高原生表現與路口區隔及尺度權重相符；其他區塊隨 K 增加分攤更多群間變異。

### 41. 原比例基準比較

M01 在 B/A 的 Silhouette 為 0.178/0.236，M02 為 0.109/0.129。各 Pipeline 使用自身距離，未橫比原始 Inertia，也未對 M01／M02 搜尋更大 K。

### 42. 指定低分母里

2024 群英里、公館里、平等里最低分母為 2、1、3，合併期為 4、1、4。兩期與全部模型原始指派和品質均可追溯；例 2024 公館里最大 Wilson 寬度約 0.793，M03／M04 K=2 的 Silhouette 分別 0.062／0.205。

## E. 候選群數建議

### 43. A-M03

保留 K=2、3、8。K=2 由 Silhouette／CH 支持；K=3 為弦距提示且邊際改善約 9.41 個百分點；K=8 的 DB 最低，但最小群降至 28 里且負 Silhouette 為 10.3%。

### 44. A-M04

保留 K=2、3。K=2 三項原生評估一致；K=3 用來檢驗增加的分辨率，群組 Silhouette 整體由 0.199 降到 0.138。

### 45. B-M03

保留 K=2、6、8，分別代表 CH、Silhouette、DB。K=4 的弦距提示位在平緩區間，七組平均 Silhouette 僅約 0.109–0.113。K=8 有最高負 Silhouette 占比。

### 46. B-M04

保留 K=2、3。K=2 的三項原生最佳值一致，K=3 有約 7.3 個百分點額外變異改善且可檢查群組重組，但三項內部指標轉弱。

### 47. 評估指標最佳群數

完整比較如下表二。三項指標依原生空間的最高 Silhouette、最高 CH、最低 DB。

### 48. 指標衝突

兩條 M03 的 CH 均偏好較簡潔的 K=2，DB 偏好 K=8。B-M03 Silhouette 在 K=6 略高。共同空間三指標顯示尺度選擇會改變 Pipeline 相對表現。

### 49. 肘部是否清楚

M03 的弦距最大點是描述性訊號，曲線缺少尖銳轉折。M04 清楚呈現第一次分割的收益，其後轉為較小改善，弦距訊號在 K=3。

### 50. 短名單

每條保留 2–3 個，兼顧不同指標支持、邊際改善及較簡潔結構。未使用加權綜合分數。各模型診斷見表四及候選 K JSON。

### 51. 支持及反對證據

原生評分較佳、適當的比較對照與分離度、規模及低分母風險同列。較高 K 可取得更低 DB，但出現部分群組分離弱及成員重組。

### 52. 弱或連續結構

主要模型 Silhouette 約 0.109–0.199，部分里為負、相鄰群數成員重組、同 K 權重敏感。路口等原始輪廓可描述事故組成差，現有結果仍相容於連續異質性。

### 53. 最終群數決策

目前欠缺初始化、子樣本及不同方法的穩定性證據，最終 K、Pipeline 和正式群組命名均待研究。方法比較與初步輪廓屬模型證據，保留原 Research Finding 01。

### 54. Route B 2024-only 紀錄

先完成並固定 B 的 2024 指標、曲線、短名單，再擬合 A。檔案 SHA-256 為 `b60c0e4b26c042b56ffdc6f388ef488e34769c63f5cf6a2b0df631dbcee1d016`，決策 canonical SHA-256 為 `6d250a001e19cc6a7162b6fd921c165cdbc4b8859fbcd3cd6974b1ae1bd9e9f1`。交叉驗證核對 B 檔案與最終報表一致。[凍結紀錄](../finding/assets/taipei_k_selection_cluster_validation/route_b_2024_k_selection_record.json)

## F. 交付與驗收

### 55. 正式圖表

10 張 PNG 涵蓋 17 種要求，附於 Notebook；均以實際模型輸出生成。重要對照是共同空間排序逆轉、M04 的位置分割、M03 的多指標分歧，以及 A-M04 K=8 最小群。

### 56. 模型契約

Registry 內有模型來源、指紋、參數、實際有效 K、軟體、里 ID 與順序、警告、群中心及原指派連結。壓縮 CSV 延用 UTF-8、LF、空 gzip 名稱與 mtime=0。

### 57. 人工案例

兩群 0、2 與 8、10 的 Silhouette 為 7/9、5/7、5/7、7/9；CH=32，DB=0.25。Singleton 案例為 3/4、2/3、0；重複中心保留未定義，標籤置換 ARI=1。

### 58. 獨立公式驗證

重算 32 組、14,592 筆原指派及資料品質、24 組相鄰 K、14 組同 K 對齊、56 組共同空間與 84 組區塊。逐里普通歐氏距離、CH/DB、離散列聯表、全排列核對 Hungarian 最大重疊等通過。rtol=1e-8，atol=5e-10。[重現驗證](../finding/assets/taipei_k_selection_cluster_validation/k_selection_reproducibility.json)

### 59. 固定設定重現

24 個新模型同機同設定重擬，原標籤與中心順序相同，ARI 均為 1，Inertia 與迭代數核對通過。八個重用模型另核對固定的 Unit 4.1 資產與該單元重擬紀錄。

### 60. Notebook 執行

使用專案 .venv 與乾淨 DSSI Urban Crash kernel 完整執行六個程式區塊，保留 10 張圖、表格與驗證輸出。

### 61. 檔案範圍

新增 27 個正式檔案，另更新既有 PROJECT.md。產物清單列於後段。

### 62. 檔案大小與 SHA-256

下表逐項記錄 bytes 與 SHA-256，包含正式 Notebook 及主要數值成果。完成報告本身大小另列於清單尾端。

### 63. PROJECT.md

更新授權、現在進度、分工、資料資產、短名單、技術限制、Git 快取及待人工驗收事項。保留 RQ、原作者、歷史與模式／授權資料。

### 64. 前序成果保護

逐一比對起始時 383 個既有非 raw 檔案指紋，PROJECT.md 為授權修改。正式五檔、Chapter 3 與 Unit 4.1 固定交接指紋均相同。

### 65. Git 最終狀態

`main` HEAD 與快取 origin/main 保持 `f2b78de78901aae8de8e37f413f0e34941ca179a`，暫存區為空。工作區保留 PROJECT.md 及 50 個未追蹤檔（4.1 為 23、4.2 為 27）。Git 只讀，最新遠端及跨機器狀態待人工核對。

### 66. 成員及人工驗收

本次請求接受 4.1 技術報告。4.2 的個別人工貢獻、組內/PM 成果審查與教師驗收仍待登錄。預定分工與共同作者資訊按學生原指令維護。

### 67. 研究及交付限制

D 原版、Mode A。里級事故組成反映事故樣本，無法視為居民風險或交通暴露。完整 Mode B、原始證據授權/取得、跨機器重現沿用既有限制。年度 2025 無正式模型評估、指派或選模。Dataset B/C、Ward、正式重抽樣及因果推論均未執行。

### 68. 驗收條件

下列 50 項驗收表記錄實際證據。學生及教師人工驗收仍待完成。

### 69. Unit 4.3 交接

固定模型與矩陣、原標籤、候選 K、衝突、低分母、以及 n_init=1／50、多種子、80% 無放回 ×50、固定前處理與完整重擬、Ward 同矩陣比較均已登錄為待執行計畫。[交接](../finding/assets/taipei_k_selection_cluster_validation/unit43_handoff.json)

### 70. 下一單元條件

本地技術條件具備。待學生審查 Unit 4.2 成果及另行授權 Unit 4.3。

## 摘要表

### 表一　28 組主要模型內部評估

| Route | Pipeline | K | Inertia | Silhouette | CH | DB | 負 Silhouette | 最小群 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 3211.155369 | 0.111044 | 61.7620 | 2.602799 | 4.39% | 223 |
| B | M03 | 3 | 2898.465046 | 0.109142 | 58.5723 | 2.191054 | 3.73% | 133 |
| B | M03 | 4 | 2680.287125 | 0.111056 | 54.3979 | 2.056738 | 1.97% | 103 |
| B | M03 | 5 | 2511.196848 | 0.111162 | 51.0412 | 1.934150 | 5.48% | 66 |
| B | M03 | 6 | 2379.151200 | 0.112687 | 47.9988 | 1.888598 | 6.58% | 62 |
| B | M03 | 7 | 2261.786980 | 0.109446 | 45.8642 | 1.860544 | 11.84% | 52 |
| B | M03 | 8 | 2174.367301 | 0.109052 | 43.3747 | 1.774445 | 13.16% | 36 |
| B | M04 | 2 | 2847.388061 | 0.193198 | 127.6531 | 1.779999 | 0.88% | 186 |
| B | M04 | 3 | 2581.195449 | 0.126463 | 93.6121 | 2.057195 | 6.14% | 135 |
| B | M04 | 4 | 2368.200786 | 0.125721 | 81.4218 | 1.969639 | 3.29% | 66 |
| B | M04 | 5 | 2229.813217 | 0.119384 | 71.7103 | 1.970460 | 5.70% | 63 |
| B | M04 | 6 | 2133.673323 | 0.115328 | 63.8755 | 1.910022 | 9.21% | 56 |
| B | M04 | 7 | 2051.403723 | 0.117036 | 58.2424 | 1.876242 | 4.82% | 25 |
| B | M04 | 8 | 1975.582123 | 0.111251 | 54.1788 | 1.899165 | 7.24% | 23 |
| A | M03 | 2 | 3164.906748 | 0.125136 | 69.2988 | 2.441416 | 3.73% | 211 |
| A | M03 | 3 | 2821.524480 | 0.124116 | 66.3459 | 2.060114 | 4.17% | 132 |
| A | M03 | 4 | 2620.361285 | 0.119063 | 59.0876 | 1.997707 | 3.29% | 90 |
| A | M03 | 5 | 2457.772235 | 0.115775 | 54.6016 | 1.971338 | 9.21% | 61 |
| A | M03 | 6 | 2325.441631 | 0.114957 | 51.1861 | 1.867535 | 8.55% | 55 |
| A | M03 | 7 | 2229.837793 | 0.110458 | 47.5935 | 1.850480 | 12.72% | 48 |
| A | M03 | 8 | 2131.214546 | 0.112529 | 45.5488 | 1.811141 | 10.31% | 28 |
| A | M04 | 2 | 2846.049022 | 0.199143 | 127.9267 | 1.762545 | 2.41% | 177 |
| A | M04 | 3 | 2552.886619 | 0.137610 | 97.1618 | 2.008981 | 5.04% | 99 |
| A | M04 | 4 | 2319.491092 | 0.137108 | 86.2957 | 1.884238 | 7.89% | 62 |
| A | M04 | 5 | 2162.166643 | 0.133792 | 77.4814 | 1.823597 | 7.02% | 45 |
| A | M04 | 6 | 2042.882033 | 0.126497 | 70.7141 | 1.831444 | 8.33% | 45 |
| A | M04 | 7 | 1965.497138 | 0.123129 | 64.0588 | 1.802439 | 8.99% | 42 |
| A | M04 | 8 | 1885.281518 | 0.126199 | 59.8393 | 1.805677 | 8.11% | 10 |

### 表二　指標支持的 K 與短名單

| Route | Pipeline | 弦距提示 | Silhouette | CH | DB | 候選 K |
| --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 4 | 6 | 2 | 8 | 2、6、8 |
| B | M04 | 3 | 2 | 2 | 2 | 2、3 |
| A | M03 | 3 | 2 | 2 | 8 | 2、3、8 |
| A | M04 | 3 | 2 | 2 | 2 | 2、3 |

### 表三　等 K 的 M03／M04

| Route | K | ARI | NMI | 對齊一致率 | 改變群組里數 |
| --- | --- | --- | --- | --- | --- |
| B | 2 | 0.030263 | 0.023497 | 58.99% | 187 |
| B | 3 | 0.293369 | 0.263437 | 69.08% | 141 |
| B | 4 | 0.165833 | 0.209997 | 45.18% | 250 |
| B | 5 | 0.225143 | 0.312894 | 48.25% | 236 |
| B | 6 | 0.221411 | 0.314701 | 45.39% | 249 |
| B | 7 | 0.196315 | 0.325287 | 42.32% | 263 |
| B | 8 | 0.271135 | 0.401367 | 49.56% | 230 |
| A | 2 | 0.019930 | 0.021642 | 57.46% | 194 |
| A | 3 | 0.218116 | 0.241819 | 55.26% | 204 |
| A | 4 | 0.216555 | 0.277870 | 47.81% | 238 |
| A | 5 | 0.306207 | 0.388249 | 55.92% | 201 |
| A | 6 | 0.327057 | 0.401412 | 57.46% | 194 |
| A | 7 | 0.294813 | 0.376437 | 51.97% | 219 |
| A | 8 | 0.215957 | 0.355330 | 42.98% | 260 |

### 表四　Unit 4.3 候選驗證清單

| Route | Pipeline | K | 保留理由 | 主要風險 | 必要穩定性驗證 |
| --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 最高 CH、兩群規模接近 | 最小群 223；負 Silhouette 4.39%；群內最高低分母（<10）6.44% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| B | M03 | 6 | 最高 Silhouette、保留中等解析度 | 最小群 62；負 Silhouette 6.58%；群內最高低分母（<10）7.77% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| B | M03 | 8 | 最低 DB、檢驗細化 | 最小群 36；負 Silhouette 13.16%；群內最高低分母（<10）13.89% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| B | M04 | 2 | 最高 Silhouette／CH、最低 DB | 最小群 186；負 Silhouette 0.88%；群內最高低分母（<10）6.99% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| B | M04 | 3 | 弦距提示、檢驗新增群 | 最小群 135；負 Silhouette 6.14%；群內最高低分母（<10）7.41% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| A | M03 | 2 | 最高 Silhouette／CH、保留簡潔分割 | 最小群 211；負 Silhouette 3.73%；群內最高低分母（<10）1.42% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| A | M03 | 3 | 弦距提示與前一步相對改善 | 最小群 132；負 Silhouette 4.17%；群內最高低分母（<10）1.52% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| A | M03 | 8 | 最低 DB、檢驗細化 | 最小群 28；負 Silhouette 10.31%；群內最高低分母（<10）3.57% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| A | M04 | 2 | 最高 Silhouette／CH、最低 DB | 最小群 177；負 Silhouette 2.41%；群內最高低分母（<10）2.82% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |
| A | M04 | 3 | 弦距提示、作為 K=2 對照 | 最小群 99；負 Silhouette 5.04%；群內最高低分母（<10）3.03% | 初始化、80% 子抽樣與同矩陣 Ward；檢查低分母及小群 |

### 表五　最終狀態

| 狀態 | 結果 |
| --- | --- |
| Unit 4.1 學生審查 | 已接受技術完成報告 |
| Unit 4.2 執行授權 | True |
| Unit 4.2 技術完成 | 是（本地 Mode A） |
| Unit 4.2 人工審查 | 待確認 |
| 候選 K 短名單 | B-M03 2/6/8；B-M04 2/3；A-M03 2/3/8；A-M04 2/3 |
| 最終 K | 尚未決定 |
| 最終 Pipeline | 尚未決定 |
| Unit 4.3 技術準備 | 具備 |
| Unit 4.3 執行授權 | False |
| Full Mode B reproduction | 本次未驗證 |
| 教師驗收 | 待確認 |
| Git Commit | 未由 Codex 執行 |
| Git Push | 未由 Codex 執行 |

### 四組補充 K=2 基準

| 模型 | Silhouette | CH | DB | 負 Silhouette | 最小群 | 最高群內分母 <10 占比 |
| --- | --- | --- | --- | --- | --- | --- |
| B-M01-K2 | 0.178336 | 100.3120 | 1.900539 | 4.61% | 177 | 7.34% |
| B-M02-K2 | 0.108823 | 55.4369 | 2.572017 | 3.51% | 202 | 5.45% |
| A-M01-K2 | 0.235901 | 133.3238 | 1.613163 | 4.61% | 135 | 3.70% |
| A-M02-K2 | 0.128517 | 64.5879 | 2.451511 | 14.69% | 204 | 1.96% |

## 驗收逐項核對

| # | 條件 | 本地檢核 | 證據段落 |
| --- | --- | --- | --- |
| 1 | Unit 4.2 學生授權完整登錄。 | 通過 | §5 |
| 2 | 原核准 Protocol 及歷史狀態受保護。 | 通過 | §6 |
| 3 | 新執行閘門實際通過。 | 通過 | §6 |
| 4 | 未授權單元負向測試正確。 | 通過 | §7 |
| 5 | Chapter 2–3 固定版本一致。 | 通過 | §8 |
| 6 | Unit 4.1 固定成果版本一致。 | 通過 | §8 |
| 7 | 八組候選矩陣可正確重建。 | 通過 | §9 |
| 8 | 模型特徵順序及資料契約一致。 | 通過 | §9 |
| 9 | Route A／B 獨立。 | 通過 | §10 |
| 10 | K-means 固定參數正確。 | 通過 | §11 |
| 11 | 既有 K=2 模型重用條件正確。 | 通過 | §12 |
| 12 | 24 組新增模型完成或明確回報失敗。 | 通過 | §13 |
| 13 | 28 組主要模型完整登錄。 | 通過 | §14 |
| 14 | 四組補充 K=2 基準完成評估。 | 通過 | §15 |
| 15 | K=1 數學基準正確。 | 通過 | §17 |
| 16 | Inertia 正確。 | 通過 | §58 |
| 17 | Elbow 及邊際改善計算正確。 | 通過 | §20 |
| 18 | Silhouette 正確。 | 通過 | §58 |
| 19 | Per-cluster Silhouette 正確。 | 通過 | §22 |
| 20 | 負 silhouette 比例正確。 | 通過 | §23 |
| 21 | CH 正確。 | 通過 | §24 |
| 22 | DB 正確。 | 通過 | §25 |
| 23 | TSS／WSS／BSS 正確。 | 通過 | §26 |
| 24 | 群組規模及退化檢查完整。 | 通過 | §28 |
| 25 | 小群組及低分母診斷完整。 | 通過 | §30 |
| 26 | Assignment margin 正確。 | 通過 | §31 |
| 27 | 原始及平滑事故比例輪廓明確區分。 | 通過 | §32 |
| 28 | 相鄰 K 比較正確。 | 通過 | §34 |
| 29 | M03／M04 同 K 比較正確。 | 通過 | §36 |
| 30 | 標籤對齊未修改原始標籤。 | 通過 | §38 |
| 31 | Cross-space evaluation 正確。 | 通過 | §39 |
| 32 | Feature block partition diagnostics 正確。 | 通過 | §40 |
| 33 | 多指標評估及衝突完整呈現。 | 通過 | §48 |
| 34 | 候選 K 短名單具實際證據。 | 通過 | §51 |
| 35 | 未強制選定自然群組。 | 通過 | §52 |
| 36 | Route B 短名單只依 2024。 | 通過 | §54 |
| 37 | Route B 決策紀錄在 Route A 解讀前固定。 | 通過 | §54 |
| 38 | 未執行 2025 正式分群或指派。 | 通過 | §10 |
| 39 | 正式圖表由實際資料產生。 | 通過 | §55 |
| 40 | Notebook 乾淨 kernel 執行完成。 | 通過 | §60 |
| 41 | 獨立統計公式驗證通過。 | 通過 | §58 |
| 42 | 固定設定重現通過或明確回報限制。 | 通過 | §59 |
| 43 | 模型及評估成果可機器讀取。 | 通過 | §56 |
| 44 | PROJECT.md 正確更新。 | 通過 | §63 |
| 45 | 既有正式成果未修改。 | 通過 | §64 |
| 46 | 未執行 Ward 或正式穩定性研究。 | 通過 | §67 |
| 47 | 未選定最終 K 或 Pipeline。 | 通過 | §53 |
| 48 | 未使用 Dataset B／C 選模。 | 通過 | §67 |
| 49 | 未執行 Git 寫入。 | 通過 | §65 |
| 50 | Unit 4.3 交接完整，等待學生授權。 | 通過 | §69 |

## 交付檔案及校驗值

| 路徑 | 位元組 | SHA-256 |
| --- | --- | --- |
| [01-inertia-marginal.png](../finding/assets/taipei_k_selection_cluster_validation/01-inertia-marginal.png) | 313,698 | `4449a14bf9062ec96712b969df3829de2abf69e1ebdaa5d627947fc4b83813e1` |
| [02-native-internal-validation.png](../finding/assets/taipei_k_selection_cluster_validation/02-native-internal-validation.png) | 217,300 | `6f9f91ed5080f4fee965792817bd7f33139eb13030ced43d98a0d9711845431a` |
| [03-a-per-cluster-silhouette.png](../finding/assets/taipei_k_selection_cluster_validation/03-a-per-cluster-silhouette.png) | 133,507 | `5a713f0d2c2de0321dad81aac0a57d06f816c314dc01731bf47c5408750c56e5` |
| [03-b-per-cluster-silhouette.png](../finding/assets/taipei_k_selection_cluster_validation/03-b-per-cluster-silhouette.png) | 155,765 | `ae507c9165d7975cbfe62d984741c9f2117487bccd36c298687bc67f4bf3d0f5` |
| [04-size-denominator-margin.png](../finding/assets/taipei_k_selection_cluster_validation/04-size-denominator-margin.png) | 237,876 | `2da4b26faeff0ea162153b5b9148d797a29b4a79baef319512e980f5f939bb1e` |
| [05-partition-agreement.png](../finding/assets/taipei_k_selection_cluster_validation/05-partition-agreement.png) | 164,883 | `7c0453430692a1be17a9f56b10e5269ac79f96a407e4d8a946109b819f07de83` |
| [06-raw-profile-contrasts.png](../finding/assets/taipei_k_selection_cluster_validation/06-raw-profile-contrasts.png) | 211,046 | `4e80af90746be070491b66d82a85dd152d3c4cf284a0040115bcb399f584bee9` |
| [07-common-space.png](../finding/assets/taipei_k_selection_cluster_validation/07-common-space.png) | 250,082 | `4f492d28c39044fa09fb93d7f2294c673b50ca04a3a7e884519de9d001c87ec5` |
| [08-block-diagnostics.png](../finding/assets/taipei_k_selection_cluster_validation/08-block-diagnostics.png) | 231,049 | `dd01303714e9b786ec7215850daeb801452ae04871ee2a227ab316f35369994a` |
| [09-shortlist.png](../finding/assets/taipei_k_selection_cluster_validation/09-shortlist.png) | 94,835 | `a6cfcc1eac616cd4de6cd777251cb64f9f0f1a105ba2edab293b4344029e7258` |
| [candidate_k_shortlist.json](../finding/assets/taipei_k_selection_cluster_validation/candidate_k_shortlist.json) | 16,060 | `9b6747ab9e5c70e4c056026d7aaec25e9b34f3995f193507c537f91cabbc5b70` |
| [clustering_analysis_protocol_approved_v1_0_4_2.json](../finding/assets/taipei_k_selection_cluster_validation/clustering_analysis_protocol_approved_v1_0_4_2.json) | 2,881 | `09df401c3306f76c9f001513fe5a981db1304dc364ddebfc06bb746f58fce76e` |
| [execution_readiness.json](../finding/assets/taipei_k_selection_cluster_validation/execution_readiness.json) | 9,812 | `efada0fe111cf9c3ec82b26096aea9b1a6285f114f463c327c28ddeef8a3183d` |
| [k_search_cluster_assignments.csv.gz](../finding/assets/taipei_k_selection_cluster_validation/k_search_cluster_assignments.csv.gz) | 1,105,037 | `af3f762cf634f1bac3846394fc2debbf56e3572e277426a7e14535837748b21c` |
| [k_search_cluster_centers.json](../finding/assets/taipei_k_selection_cluster_validation/k_search_cluster_centers.json) | 128,081 | `1328f49102097139c3c2b5ed8abc60f22b5c1dd4a05b8826e98d858891e8e8c5` |
| [k_search_model_registry.json](../finding/assets/taipei_k_selection_cluster_validation/k_search_model_registry.json) | 383,756 | `bb334560fa890bce05e6e242e5b97975d846ffae09dad9003d4b1e11cbec5104` |
| [k_selection_metrics.json](../finding/assets/taipei_k_selection_cluster_validation/k_selection_metrics.json) | 1,797,648 | `4aa4b6d17e9f0e74fa1df7c088854f8de9403c9ac91604506bfbcf5ac496875f` |
| [k_selection_reproducibility.json](../finding/assets/taipei_k_selection_cluster_validation/k_selection_reproducibility.json) | 16,273 | `50afeadece3c474cb6b9f0ecb0be2ea40439664fd40384bab817391ae3a88e49` |
| [route_b_2024_k_selection_record.json](../finding/assets/taipei_k_selection_cluster_validation/route_b_2024_k_selection_record.json) | 27,517 | `b60c0e4b26c042b56ffdc6f388ef488e34769c63f5cf6a2b0df631dbcee1d016` |
| [unit42_student_approval.json](../finding/assets/taipei_k_selection_cluster_validation/unit42_student_approval.json) | 958 | `7cf0d60d898bf58964c3f78095952fcb5b90c527a43e28b839a4c15d1bb0b8e0` |
| [unit43_handoff.json](../finding/assets/taipei_k_selection_cluster_validation/unit43_handoff.json) | 230,345 | `6eb16043333268e8c678451a715a8719f7734261f318e32a500d73b277f93284` |
| [taipei_k_selection_cluster_validation.ipynb](../finding/taipei_k_selection_cluster_validation.ipynb) | 2,881,909 | `588d9988b3ab49c5e8dfd7c9e5ce37df98c6ffa9fa681b19b6d9509d727c062d` |
| [taipei_k_selection_cluster_validation_plots.py](../finding/taipei_k_selection_cluster_validation_plots.py) | 12,319 | `51d5fc8e87f6e2271b058e1f50048c084716ed40fe1a616f559709bbd25a4588` |
| [taipei_k_selection_cluster_validation_support.py](../finding/taipei_k_selection_cluster_validation_support.py) | 29,322 | `437ac3c86327b6e6e58424873a2e2e9e466b51b2da04d299b4da26361613a972` |
| [validate_taipei_k_selection_execution.py](../finding/validate_taipei_k_selection_execution.py) | 9,763 | `bc4ee90a36c0a6970152616406db6db957b8b377686ee6f9cb9b2d4a886d7a86` |
| [verify_taipei_k_selection_cluster_validation.py](../finding/verify_taipei_k_selection_cluster_validation.py) | 24,620 | `d0f88622818f99c49ef42a1fd934ef1a9bc9f429a48267daa7480f88fcbdaf80` |

PROJECT.md 為唯一修改的既有檔。建議學生審閱後使用提交訊息 `Validate Taipei clustering candidates for Unit 4.2`。
本報告大小 30759 bytes。
