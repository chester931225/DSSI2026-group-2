# Unit 4.3 — 分群穩定性與演算法比較完成報告

2026-11-30｜Mode A 本地技術完成｜等待學生審查

[已執行 Notebook](../finding/taipei_cluster_stability_algorithm_comparison.ipynb) · [完整統計](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_summary_tables.json) · [候選建議](../finding/assets/taipei_cluster_stability_algorithm_comparison/candidate_stability_recommendations.json) · [重現驗證](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_reproducibility.json) · [Unit 4.4 交接](../finding/assets/taipei_cluster_stability_algorithm_comparison/unit44_handoff.json)

## A. 執行背景

### 1. 執行摘要

Unit 4.3 在 Mode A 完成本地分析。十組固定候選進行 2,210 次實驗；逐里、群組、分離程度與演算法差異各自保留。研究進度停在學生審查。

### 2. 教師規範及技能

沿用 AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md、stat-analysis、data-preparation、maintain-project-context 與 template-stat-analysis.ipynb。正式 Notebook 保留實際輸出。

### 3. 團隊分工及實際貢獻

詹明翰（DA）規劃穩定性、演算法比較與研究解讀，謝子詮（DE）協作版本、先驗及子樣本契約，曾翊涵（PM）協調與審查。三人為共同作者，分工屬預定。Codex 已協助設計登錄、編寫、擬合、數值驗證與圖表，個別人工工作待登錄。

### 4. Git 起始狀態

`main` 與快取 `origin/main` 同為 `9f8f8c902151f38da7e4339b92883a395bb7cc61`，提交已收錄 Unit 4.1–4.2，起始工作區及暫存區乾淨。此為本機快取核對。

### 5. Unit 4.3 學生授權

學生本次接受 Unit 4.2 技術報告並授權 Unit 4.3。[學生授權](../finding/assets/taipei_cluster_stability_algorithm_comparison/unit43_student_approval.json)

### 6. Protocol 版本及執行閘門

1.0-4.3 綁定原 Protocol 1.0 與 4.1／4.2 附錄，SHA-256 `92c94ca2059b9305f79c91cac304fa7bb4c7cd3d5691e308b788fd862af39e13`。就緒、計畫核准、執行授權均為 true，授權單元為 4.3。[執行閘門](../finding/assets/taipei_cluster_stability_algorithm_comparison/execution_readiness.json)

### 7. 授權負向測試

缺少本次授權、附錄指紋不符、試圖執行 4.4 均拒絕。保留原 4.1／4.2 驗證器與歷史狀態。

### 8. 固定輸入版本核對

比較 81 項固定資料及程式指紋。Chapter 2 五份資料另經既有分析就緒驗證器核對。Chapter 3 二十九項＋八項交接、七項地理輸入、Unit 4.1 與 4.2 各十六項固定交接，都通過。

### 9. 十組 Reference Models

唯讀重建 B-M03 K=2/6/8、B-M04 K=2/3、A-M03 K=2/3/8、A-M04 K=2/3。核對模型 ID、樣本、矩陣/前處理 ID、原標籤、中心、Inertia 與三個內部指標。十組各 456 里、八欄且狀態 verified。

### 10. Route A／B 時間隔離

全部 2024 實驗、診斷及候選建議先完成並固定。B 檔 SHA-256 `a6e1d1667e0c00092b3ea85462bfc342ea8df9cf42fa1dfd0244faffc96a0bea`，決策 canonical SHA-256 `5d4518c961902675a7e94300699cf823e26b7928fa5ba07778799d4723687a64`。之後才擬合合併期 Route A。年度 2025 僅核對版本及結構。[2024 固定紀錄](../finding/assets/taipei_cluster_stability_algorithm_comparison/route_b_2024_stability_record.json)

## B. 初始化穩定性

### 11. 實驗設計及 seed 清單

每模型與起點設計 50 次，兩起點設計共用種子。B 初始化 43001–43050，A 43101–43150。固定配置為 k-means++、Lloyd、max_iter=300、tol=0.0001、copy_x=True、里等權、一個擬合執行緒。[事前計畫](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_experiment_plan.json)

### 12. n_init=1 擬合結果

單起點 500 次有效。對固定基準 ARI 中位數約 0.417–1.000。三次取得低於原基準的 Inertia，基準原樣保存。

### 13. n_init=50 擬合結果

多起點 500 次有效。對固定基準 ARI 中位數約 0.577–1.000。180 次取得低於原基準的 Inertia，基準原樣保存。

### 14. Inertia 分布

逐候選保存 Inertia 全分布、相對差、迭代及警告。A-M03 K=3 的標準差約由 23.04 降至 0.06。B-M04 K=2 兩設定的標準差都只有約 0.004，屬目標值很接近但成員稍異的情形。

### 15. 與 Reference Model 的 ARI

例如 A-M03 K=2 的對基準 ARI 中位數由 0.461 升至 0.991。B-M04 K=2 的兩設定分別為 1.000、0.991。目標函數較低時仍可能離原分區稍遠。

### 16. 重複初始化間 pairwise ARI

每候選每初始化設定計算 1,225 組不重複配對。共 24,500 組，配對共享模型，數值作描述使用。

### 17. NMI

採 sklearn 相同定義的算術平均 NMI，按兩群分類熵的算術平均標準化。公式與 sklearn 代表性抽查一致。[scikit-learn NMI](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.normalized_mutual_info_score.html)

### 18. 個別群組 Jaccard

每次對齊後逐群保存 Jaccard、precision、recall 與規模。它們補足全域 ARI 可能無法顯示的弱群狀況。

### 19. 群組規模與退化情況

沒有空群、有效 K 喪失、未對齊或模型警告。兩個 B-M03 K=2 單起點解的 fitted 中心與最終成員平均分別差約 0.0113、0.00568；原中心、最近中心指派及 Inertia 核對通過。分析保存兩個中心差異，模型結果及有效群數維持原判定。

### 20. n_init=1／50 比較

多起點通常大幅減少 Inertia 波動，且在九個候選對固定基準的 ARI 中位數較高。B-M04 K=2 已有很強的單起點一致性，多起點中位數稍低。保留核准 n_init=50。

### 21. 初始化穩定性研究含義

多起點緩解局部解差異，但高 ARI 仍可能搭配低樣本穩定性。例如 B-M03 K=2 多起點中位數約 0.974，樣本中位數約 0.487。這兩種敏感度需各自解讀。

## C. 子樣本穩定性

### 22. 80% 子樣本設計

每次不放回等機率選 365/456 里，排除 91 里。無事故數、人口、面積或群組分層權重。行政里可能空間相依。

### 23. 50 組固定子樣本

每路線固定 50 組。抽樣種子 B 44001–44050、A 44101–44150；固定/重擬 K-means 配對種子 B 45001–45050、A 45101–45150。每個樣本保存完整內外里碼、順序與 SHA-256。[抽樣登錄](../finding/assets/taipei_cluster_stability_algorithm_comparison/subsampling_registry.json)

### 24. 固定前處理子樣本分群

500 次固定前處理的 K-means 子樣本，直接取正式矩陣列。每路線所有 Pipeline、K、演算法、重擬皆共用該路線名單。

### 25. Reference label alignment

Hungarian 最大化重疊。只將有交集的對應列為匹配，保留列聯、原標籤與轉換標籤。比較基準限制在同次抽入的里。實際無缺席群；人工案例包含缺席群與不同 K。

### 26. 子樣本 ARI

固定子樣本 ARI 中位數為 0.487–0.978。A-M03 K=2 中位數 0.909，但 P5 約 0.144；B-M04 K=2 的中位數／P5 約 0.978／0.951。

### 27. 子樣本 NMI

固定、重擬及 Ward 均保存每次 ARI、NMI 與對齊一致率。表二呈固定前處理的 NMI 中位數。

### 28. Pairwise subsampling stability

固定、重擬及 Ward 子樣本配對只使用共同村里 ID，以 281–306 里為實際極值，中位數 292 里。連同初始化共核對 53,900 組配對。

### 29. 個別群組 Jaccard

固定子樣本最弱群 Jaccard 中位數為 0.461–0.987。群級機器檔另保存分位數、低分母比例、precision、recall 與無法對齊狀態。

### 30. 群組規模變化

每群在子樣本的原成員數、匹配規模及其分位數並列。規模與 Jaccard 要一起看，群組規模波動或不同群之間的成員轉移各有可能。

### 31. Village-level assignment stability

逐里以「抽入且與基準同群的次數／抽入次數」為主，另存有效對齊分母。B 的抽入次數 31–47，A 為 30–48；中位數均 40。未抽中不列為錯分。

### 32. Co-assignment matrix

10 組等里 co-assignment 矩陣按基準標籤與里碼排序。獨立重算分子／分母、對角與對稱性。例 B-M04 K=2 的基準同群對平均 0.989、跨群對 0.012；B-M03 K=2 為 0.768、0.241。

### 33. 低分母行政里穩定性

用 A1 最小有效分母分成 1–4、5–9、10–19、20–49、50–99、100+。三個指定低分母里在兩路線 M04 K=2 的固定與重擬都完全對齊。B-M03 K=2 的公館里為 0.775/0.800，表示低分母影響需按模型解讀。

### 34. 小群組穩定性

兩路線 M03 K=8 的固定子樣本最弱群 Jaccard 中位數為 0.522（B）、0.461（A）。在較細分區檢視群組重組，保留所有里與群組。

### 35. Silhouette／margin 與穩定性

保存最小分母、Wilson 寬度、Silhouette 與 margin 的 Pearson、Spearman。固定前處理各候選的 margin Spearman 約 0.381–0.766，分母的關聯方向依模型變化。逐里一致率是設計下的經驗頻率。

## D. 完整前處理重擬

### 36. 完整前處理重擬範圍

只執行兩路線 M03／M04 的 K=2，各 50 次，共 200 次。同一子樣本共用未加權重擬，Pipeline 權重與模型獨立套用。

### 37. 子樣本先驗參考比例估計

以該 365 里的分子與有效分母計算 p0=Σx/Σn，使用 Unit 3.5 固定的 m 再算 (x+m·p0)/(n+m)。m 依 A1 順序為 10、10、10、5、10、20、20、20。全樣本公式與正式平滑值核對。

### 38. 子樣本 Scaler

只以本次 365 里的相容平滑比例擬合 StandardScaler。獨立驗證子樣本中心、母體標準差、樣本數和參數來源。

### 39. 原始權重契約

M03 特徵等權、M04 使用既有區塊等權，矩陣按原權重平方根縮放。正式參數與原估計均保持固定版本。

### 40. 完整前處理重擬結果

200 次重擬有效。M04 K=2 的固定與重擬對基準的 ARI 中位數相同。B-M03 K=2 由 0.487 到 0.622，配對差中位數僅 0.006。

### 41. 固定與重擬前處理 ARI 比較

表三分開呈現兩組中位數與同次差值的中位數。B-M03 K=2 的配對差 P5–P95 約 −0.343 到 0.630，改善及變差都存在。M04 K=2 兩路線配對中位差皆為零。

### 42. 參數及群中心變動

逐次保存 p0、Scaler 中心、尺度、和相對正式參數的差。比較不同尺度的擬合中心前，使用原公式反轉換到事故比例。固定前處理另保存同模型空間中心差。

### 43. 完整 Pipeline 估計不確定性

固定/重擬共用樣本及 seed，差異顯示所涵蓋前處理估計不確定性，證據無法進一步歸因於單一參數。

### 44. 實驗限制

未另行搜尋 m、估計 EB、改權重或擴大高 K 的完整重擬。樣本描述分位數無母體信賴區間含義。

## E. Ward 演算法比較

### 45. Ward 方法及數學定義

Ward 合併增量為 nA·nB/(nA+nB) 乘兩中心平方歐氏距離。逐合併以成員均值獨立核對 SciPy 高度 h 的 h²/2 等於增量。里等權、無空間鄰接約束。[SciPy linkage 正式文件](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html)

### 46. 完整樣本 Ward 模型

四棵完整樹依已核准十組 K 取切割。依固定里碼輸入順序及前 N−K 次合併取得 K 群，並列高度仍按合併順序處理。人工案例實際驗證重複點。

### 47. Ward dendrogram

四圖保留樹形、截短端點的里數和候選 K 的群規模，完整 linkage 存入 NPZ。視覺切割僅供理解階層結構。[Ward dendrogram](../finding/assets/taipei_cluster_stability_algorithm_comparison/06-ward-dendrogram.png)

### 48. Ward 群組規模

Ward 原始標籤、群中心與規模存檔。A-M04 K=2 Ward 為 93／363，原 K-means 為 177／279；分類規模和邊界差異值得一併解讀。

### 49. Ward Silhouette、CH、DB

十組 Ward 的整體與逐群 Silhouette、負值比例、CH、DB、最低有效分母與 Wilson 寬度皆保存。A-M04 K=2 的 Ward Silhouette 約 0.211，高於同尺度 K-means 0.199。

### 50. Ward TSS／WSS／BSS

十組 Ward 均核對 TSS=WSS+BSS。這一批 Ward 的 WSS 都高於各自 K-means 基準；該結果出自實測。兩種演算法均用相同尺度和里集合。

### 51. K-means／Ward ARI

完整樣本演算法 ARI 範圍 0.249–0.567。B-M04 K=2 達到約 0.567；A-M04 K=2 約 0.376。

### 52. K-means／Ward NMI

按同一矩陣、K 及完整樣本計算 NMI，見表四。ARI／NMI 各按原標籤計算；對齊另外呈現群重疊。

### 53. 個別群組 Jaccard

保留每個配對樣本的群組 Jaccard、比率與規模。用完整樣本的對應映射整理兩演算法相應群的自身 Jaccard 差。

### 54. Ward 子樣本穩定性

同矩陣同樣本建樹 200 次，取十候選的 500 個切割，對自身完整 Ward 模型比較。自身中位數範圍約 0.155–0.385。

### 55. 配對演算法穩定性

同抽樣下另比較兩演算法直接成員一致及對自身基準 ARI/NMI 差，方向是 Ward 減 K-means。十組中位差均為負。配對結果未作顯著性檢定。

### 56. 群組輪廓及演算法差異

路口附近比例的原始群差，在兩路線 M04 K=2 的 Ward 子樣本也達約 19.4、17.9 個百分點的中位數；K-means 固定前處理為 20.6、18.9。相似輪廓可以伴隨不同里級邊界。

## F. 研究含義

### 57. 十組候選模型整合比較

表一至表六同列初始化、抽樣、演算法、弱群、會合成員比例及研究區塊。指標各自解讀，未使用加權綜合分數。

### 58. M03 穩定性

M03 在低 K 保留時間與碰撞差異；Route B K=2 受抽樣較大，Route A K=2 的中位數較高但尾端偏弱。A-M03 K=3 的固定子樣本 P5 約 0.803，提供比較。

### 59. M04 穩定性

兩路線 M04 K=2 的固定子樣本 ARI 中位數 0.978（B）及 0.935（A）；自身 Ward 的樣本 ARI 較低。兩路線 M04 K=3 亦有較高的多起點一致性，B 的抽樣下尾較寬。

### 60. 不同 K 的穩定性

K=2 的部分方案最穩定，K=3 提供不同面向或額外解析度；B-M03 K=6、8 與 A-M03 K=8 的樣本 ARI 中位數落在 0.523–0.579，主要供壓力測試。

### 61. 研究區塊變異貢獻

以共同未加權空間拆解時間、位置、碰撞三區塊。固定使用同次 M03 子集，重擬使用其共用未加權矩陣。逐區塊 TSS/WSS/BSS 及占比通過加總驗證。

### 62. 路口事故比例主導情況

M04 K=2 固定前處理位置占 BSS 的中位數為 75.4%（B）／73.8%（A），重擬為 75.2%／74.6%。Ward 子樣本也約七成，支持路口差異可重現，但分類邊界受演算法影響。

### 63. 事故特徵輪廓穩定性

各群原比例等里平均、分母加權比例、平滑平均、反轉換中心及特徵排序都有分位數。M03 K=2 的路口高低方向會隨子樣本變動；M04 K=2 路口方向在 P5–P95 保持一致。

### 64. 高穩定性與低分離品質的取捨

較強的初始化及樣本穩定性可支援描述性解讀，但本次候選最高 K-means Silhouette 約 0.199。高穩定／低分離、單一區塊主導及固定尺度下演算法差異需一起呈現。

### 65. 是否可能缺乏自然離散群組

高初始化但低樣本穩定可見於 B-M03 K=2；本批 Ward 自身穩定性偏低，未出現兩演算法各自都很穩定但彼此不一致的強證據。即使兩方法都穩定，結果仍可能是連續資料的不同切分。對高 K 目前缺乏足夠穩定支持。

### 66. Route A 候選建議

A 的 M04 K=2 與 M03 K=2 優先解讀，分別檢查路口主導和較廣組成；M03 K=3 與 M04 K=3 為必要對照，A-M03 K=8 供壓力測試。

### 67. Route B 候選建議

B 只依 2024，優先看 M04 K=2，M03 K=2 與 M04 K=3 為比較候選。B-M03 K=6/8 保留高解析度壓力測試。低分離及 Ward 分組差異仍在。

### 68. 仍需後續驗證的問題

下一單元需核對原始與平滑比例的解釋，評估單一位置特徵主導及低分母邊界。較高 K 是否增加可解讀差異仍待查。

### 69. Unit 4.4 建議詳細解讀的模型

Unit 4.4 建議先詳細看兩條路線 M04 K=2，以及 A-M03 K=2／3 與 B-M03 K=2 作多面向對照。後續學生可審查調整工作排序。

## G. 交付與驗收

### 70. 正式圖表及主要觀察

共 11 張 PNG 涵蓋 20 項圖表要求。顯著的對比是 M04 K=2 的高 K-means 自身一致性、路口主導及 Ward 分類差異。代表圖見 Notebook。

### 71. 實驗完成次數

2,210 個登錄皆完成，未觀測到退化、迭代上限或模型警告。含全樣本 Ward 10 個切割、500 個 Ward 子樣本切割，總樹數 204。

### 72. 人工案例驗證

11 項人工案例涵蓋 ARI／NMI、Jaccard、Hungarian 最大重疊、共同 ID、缺席群、不同 K 對齊、共分群分子分母、Ward WSS 增量、重複點及樣本 Scaler。

### 73. 獨立統計公式驗證

全部 2,210 個模型、898,560 筆重複指派、53,900 組樣本／起點配對及 700 組配對演算法或前處理實驗通過。核對模型中心、最近點、分群指標、變異拆解、兩個逐里分母、10 個 co-assignment 矩陣及 204 棵樹。兩次微差詳見 §19。

### 74. 代表性模型重現

事前固定每候選各家族第 1 與 50 次，另核對所有完整 Ward 切割，共 98 個代表模型。兩路線各 49 次，原始標籤、中心、目標值通過同機重現。

### 75. Notebook 實際執行結果

專案 DSSI Urban Crash kernel 乾淨執行七個程式區塊，完整顯示 11 張圖。Notebook 在正式批次成果可用時執行讀回、獨立重算與事前登錄抽查；批次程式提供完整實驗重建。實際套件 Python 3.12.2、numpy 2.5.5、scipy 1.18.1、pandas 3.1.1、scikit-learn 1.9.1、threadpoolctl 3.8.0、matplotlib 3.11.2、nbformat 5.11.1、nbclient 0.11.0。

### 76. 新增及修改檔案

新增 57 檔，包含分路線的可重現壓縮 CSV、NPZ、正式 Notebook、程式與本報告。PROJECT.md 為唯一修改的既有檔。

### 77. 檔案大小及必要 SHA-256

各檔大小與 SHA-256 詳見尾段。最大單檔 `experiment_diagnostics.json` 為 9.13 MiB，各檔低於 25 MiB。NPZ 額外記錄每陣列 shape、dtype 與內容 SHA-256。

### 78. PROJECT.md 更新摘要

更新現行任務、團隊分工、實驗與決策重點、資料資產、Git 快取、貢獻待登錄及下一單元交接。歷史紀錄、正式 RQ、Finding 01 與資料限制保留。

### 79. 既有成果保護

逐一核對 410 個既有非 raw 檔完整指紋，包含所有已提交的 Unit 4.1–4.2 固定成果與報告。Git 檢查僅 PROJECT.md 有修改及本次新增檔。

### 80. Git 最終狀態

`main` HEAD 與快取 `origin/main` 維持在 `9f8f8c902151f38da7e4339b92883a395bb7cc61`。起始乾淨，最終 1 檔修改、57 新檔、無暫存檔。Git 全程唯讀，即時遠端狀態未查核。

### 81. 實際成員貢獻及人工驗收

實際分析由 Codex 協助。Unit 4.2 已由此次學生授權接受技術報告；Unit 4.3 各成員實際貢獻、PM 審查與教師驗收待據實登錄。

### 82. 研究及交付限制

本次為 Mode A。完整 Mode B、授權證據取得及跨機器重現均沿用既有範圍。年度 2025 無正式模型/評估/指派，Dataset B／C 未用於選模。所有穩定性結果為描述性，既有 Finding 01 內容保留。

### 83. Acceptance Criteria 逐項核對

下列 60 項列出本地檢核與實際證據段落。

### 84. Unit 4.4 Handoff

保留十組固定模型、群中心、原里指派、全部穩定性、Ward、群組及逐里一致、低分母與研究面向。規劃事故輪廓、空間分布和解讀。[Unit 4.4 交接](../finding/assets/taipei_cluster_stability_algorithm_comparison/unit44_handoff.json)

### 85. 是否具備下一單元技術條件

技術交接已完成，Unit 4.4 尚未獲授權。最終 K／Pipeline、群名與自然群組結論仍待研究。

## 摘要表

### 表一　初始化穩定性

ARI 是各次與固定 Unit 4.2 基準的比較。Pairwise 欄使用同模型同起點設定內的 1,225 組配對。

| Route | Pipeline | K | n_init | 有效次數 | ARI 中位數 | ARI P5 | Pairwise ARI 中位數 | Inertia 範圍 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 1 | 50 | 0.429 | 0.019 | 0.314 | 3211.14459–3226.71003 |
| B | M03 | 2 | 50 | 50 | 0.974 | 0.621 | 0.965 | 3211.14459–3211.81550 |
| B | M03 | 6 | 1 | 50 | 0.476 | 0.297 | 0.384 | 2377.81425–2480.88210 |
| B | M03 | 6 | 50 | 50 | 0.636 | 0.518 | 0.674 | 2376.68880–2381.72897 |
| B | M03 | 8 | 1 | 50 | 0.466 | 0.321 | 0.368 | 2176.43931–2299.62832 |
| B | M03 | 8 | 50 | 50 | 0.751 | 0.632 | 0.722 | 2172.85037–2190.66881 |
| B | M04 | 2 | 1 | 50 | 1.000 | 0.982 | 0.982 | 2847.38806–2847.39642 |
| B | M04 | 2 | 50 | 50 | 0.991 | 0.991 | 1.000 | 2847.37858–2847.38806 |
| B | M04 | 3 | 1 | 50 | 0.794 | 0.248 | 0.384 | 2581.19821–2649.63560 |
| B | M04 | 3 | 50 | 50 | 0.993 | 0.987 | 1.000 | 2581.18383–2581.22609 |
| A | M03 | 2 | 1 | 50 | 0.461 | 0.038 | 0.324 | 3164.93826–3207.38047 |
| A | M03 | 2 | 50 | 50 | 0.991 | 0.991 | 0.991 | 3164.90675–3165.09006 |
| A | M03 | 3 | 1 | 50 | 0.908 | 0.273 | 0.844 | 2821.59809–2953.83575 |
| A | M03 | 3 | 50 | 50 | 0.956 | 0.930 | 0.937 | 2821.42937–2821.63153 |
| A | M03 | 8 | 1 | 50 | 0.417 | 0.300 | 0.367 | 2130.55327–2228.24989 |
| A | M03 | 8 | 50 | 50 | 0.577 | 0.426 | 0.637 | 2124.76998–2139.03537 |
| A | M04 | 2 | 1 | 50 | 0.956 | 0.931 | 0.948 | 2846.04902–2846.37394 |
| A | M04 | 2 | 50 | 50 | 1.000 | 1.000 | 1.000 | 2846.04902–2846.04902 |
| A | M04 | 3 | 1 | 50 | 0.738 | 0.230 | 0.471 | 2552.88662–2601.61445 |
| A | M04 | 3 | 50 | 50 | 1.000 | 0.982 | 0.993 | 2552.85355–2552.88662 |

### 表二　固定前處理子樣本穩定性

逐里穩定性欄是 456 里各自以總抽入次數為分母計算後的中位數。

| Route | Pipeline | K | ARI 中位數 | ARI P5 | NMI 中位數 | 最弱群 Jaccard 中位數 | 逐里穩定性 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 0.487 | 0.016 | 0.389 | 0.738 | 88.2% |
| B | M03 | 6 | 0.577 | 0.426 | 0.636 | 0.610 | 84.8% |
| B | M03 | 8 | 0.579 | 0.441 | 0.657 | 0.522 | 80.0% |
| B | M04 | 2 | 0.978 | 0.951 | 0.956 | 0.987 | 100.0% |
| B | M04 | 3 | 0.900 | 0.376 | 0.862 | 0.914 | 100.0% |
| A | M03 | 2 | 0.909 | 0.144 | 0.843 | 0.950 | 97.4% |
| A | M03 | 3 | 0.890 | 0.803 | 0.854 | 0.910 | 100.0% |
| A | M03 | 8 | 0.523 | 0.390 | 0.617 | 0.461 | 78.6% |
| A | M04 | 2 | 0.935 | 0.705 | 0.886 | 0.959 | 100.0% |
| A | M04 | 3 | 0.853 | 0.678 | 0.815 | 0.880 | 97.7% |

### 表三　固定前處理與重擬比較

兩欄 ARI 是各自對基準的 50 次中位數。配對差是對同 Sample ID 的重擬 ARI 減固定 ARI後取中位數。

| Route | Pipeline | K | 固定前處理 ARI | 重擬前處理 ARI | 配對差中位數 | 研究含義 |
| --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 0.487 | 0.622 | 0.006 | 樣本增減可使配對差往兩方向變動 |
| B | M04 | 2 | 0.978 | 0.978 | 0.000 | 直接成員比較的中位 ARI 1.000 |
| A | M03 | 2 | 0.909 | 0.930 | 0.000 | 中位配對差為零，正向尾端較大 |
| A | M04 | 2 | 0.935 | 0.935 | 0.000 | 中位配對差為零，仍有個別負向波動 |

### 表四　完整樣本 K-means／Ward 比較

| Route | Pipeline | K | K-means Silhouette | Ward Silhouette | ARI | NMI | 最小群 K-means／Ward |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 0.111 | 0.077 | 0.392 | 0.310 | 223／216 |
| B | M03 | 6 | 0.113 | 0.067 | 0.249 | 0.357 | 62／32 |
| B | M03 | 8 | 0.109 | 0.062 | 0.292 | 0.433 | 36／32 |
| B | M04 | 2 | 0.193 | 0.168 | 0.567 | 0.460 | 186／162 |
| B | M04 | 3 | 0.126 | 0.084 | 0.347 | 0.327 | 135／129 |
| A | M03 | 2 | 0.125 | 0.096 | 0.339 | 0.268 | 211／220 |
| A | M03 | 3 | 0.124 | 0.078 | 0.321 | 0.327 | 132／85 |
| A | M03 | 8 | 0.113 | 0.079 | 0.315 | 0.444 | 28／28 |
| A | M04 | 2 | 0.199 | 0.211 | 0.376 | 0.379 | 177／93 |
| A | M04 | 3 | 0.138 | 0.121 | 0.504 | 0.454 | 99／93 |

### 表五　演算法自身穩定性

兩款演算法各對自己的完整樣本基準評分，配對差以 Ward 減 K-means。

| Route | Pipeline | K | K-means 子樣本 ARI 中位數 | Ward 子樣本 ARI 中位數 | 配對差中位數 |
| --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 0.487 | 0.155 | -0.377 |
| B | M03 | 6 | 0.577 | 0.253 | -0.311 |
| B | M03 | 8 | 0.579 | 0.278 | -0.291 |
| B | M04 | 2 | 0.978 | 0.378 | -0.583 |
| B | M04 | 3 | 0.900 | 0.249 | -0.636 |
| A | M03 | 2 | 0.909 | 0.169 | -0.577 |
| A | M03 | 3 | 0.890 | 0.214 | -0.666 |
| A | M03 | 8 | 0.523 | 0.293 | -0.215 |
| A | M04 | 2 | 0.935 | 0.385 | -0.454 |
| A | M04 | 3 | 0.853 | 0.277 | -0.543 |

### 表六　候選研究建議

分開比較分離品質、重抽樣與演算法一致性。後續工作分類的簡單描述旗標包括固定子樣本中位 ARI 0.80／0.65、最弱群 Jaccard 0.70、跨演算法 ARI 0.50 及位置占 BSS 0.50。旗標僅協助安排詳細解讀。

| Route | Pipeline | K | 內部品質 Silhouette | 樣本 ARI 中位數 | 跨演算法 ARI | 主要限制 | 後續定位 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 0.111 | 0.487 | 0.392 | 尾端很低，位置貢獻少，保留時間與碰撞輪廓比較 | 必要比較候選、穩定性不足候選、演算法敏感候選 |
| B | M03 | 6 | 0.113 | 0.577 | 0.249 | 演算法重疊偏低，檢查群組重組與規模變動 | 高解析度壓力測試、穩定性不足候選、演算法敏感候選 |
| B | M03 | 8 | 0.109 | 0.579 | 0.292 | 高 K 的弱群及低分母指派需要檢查 | 高解析度壓力測試、穩定性不足候選、演算法敏感候選 |
| B | M04 | 2 | 0.193 | 0.978 | 0.567 | 位置區塊約占四分之三，Ward 邊界不同 | 優先進入群組解讀、研究面向偏重候選 |
| B | M04 | 3 | 0.126 | 0.900 | 0.347 | 尋找額外組成差異，抽樣尾端偏低 | 必要比較候選、演算法敏感候選 |
| A | M03 | 2 | 0.125 | 0.909 | 0.339 | 中位數較高、尾端弱，檢查低分母里與較廣組成 | 優先進入群組解讀、演算法敏感候選 |
| A | M03 | 3 | 0.124 | 0.890 | 0.321 | 固定抽樣尾端較穩，仍有明顯演算法差異 | 必要比較候選、演算法敏感候選 |
| A | M03 | 8 | 0.113 | 0.523 | 0.315 | 最弱群約 0.461，僅供高解析度壓力測試 | 高解析度壓力測試、穩定性不足候選、演算法敏感候選 |
| A | M04 | 2 | 0.199 | 0.935 | 0.376 | 位置主導，Ward 群規模不平衡 | 優先進入群組解讀、演算法敏感候選、研究面向偏重候選 |
| A | M04 | 3 | 0.138 | 0.853 | 0.504 | 分群較細仍受演算法影響，對照路口主導 | 必要比較候選 |

### 表七　實驗完成狀態

| 實驗 | 預期 | 成功 | 失敗 | 備註 |
| --- | --- | --- | --- | --- |
| 單起點 K-means | 500 | 500 | 0 | 兩次 fitted 中心與成員均值微差，已核對指派及 Inertia |
| 50 起點 K-means | 500 | 500 | 0 | 皆有效 |
| 固定前處理 K-means 子樣本 | 500 | 500 | 0 | 皆有效 |
| 完整前處理重擬 K=2 | 200 | 200 | 0 | 皆有效 |
| Ward 完整樣本切割 | 10 | 10 | 0 | 四棵完整樹 |
| Ward 子樣本切割 | 500 | 500 | 0 | 200 棵子樣本樹 |

### 表八　最終狀態

| 狀態 | 結果 |
| --- | --- |
| Unit 4.2 學生審查 | 已接受技術完成報告 |
| Unit 4.3 執行授權 | True |
| Unit 4.3 技術完成 | 是，Mode A 本地 |
| Unit 4.3 人工審查 | 待確認 |
| Initialization Stability | 1,000／1,000 |
| Subsampling Stability | 固定 500／500，重擬 200／200，Ward 500／500 |
| Ward Comparison | 10／10 完整樣本切割 |
| 最終 K | 尚未決定 |
| 最終 Pipeline | 尚未決定 |
| Unit 4.4 技術準備 | 具備 |
| Unit 4.4 執行授權 | False |
| Full Mode B reproduction | 本次未驗證 |
| 教師正式驗收 | 待確認 |
| Git Commit | 未由 Codex 執行 |
| Git Push | 未由 Codex 執行 |

## 驗收逐項核對

| # | 條件 | 本地檢核 | 證據 |
| --- | --- | --- | --- |
| 1 | Unit 4.3 學生授權完整登錄。 | 通過 | §5 |
| 2 | 原 Protocol 及既有核准紀錄受保護。 | 通過 | §8 |
| 3 | 新執行閘門通過。 | 通過 | §6 |
| 4 | 負向授權測試正確。 | 通過 | §7 |
| 5 | Chapter 2–3 固定版本一致。 | 通過 | §8 |
| 6 | Unit 4.1–4.2 固定成果一致。 | 通過 | §8 |
| 7 | 十組 Reference Models 正確核對。 | 通過 | §9 |
| 8 | Route A／B 獨立。 | 通過 | §10 |
| 9 | 所有實驗 seed 於運算前固定。 | 通過 | §11 |
| 10 | Experiment Registry 完整。 | 通過 | §11 |
| 11 | n_init=1 實驗完成或有明確失敗紀錄。 | 通過 | §12 |
| 12 | n_init=50 實驗完成或有明確失敗紀錄。 | 通過 | §13 |
| 13 | 初始化 Inertia 比較正確。 | 通過 | §14 |
| 14 | 初始化 ARI／NMI 正確。 | 通過 | §15 |
| 15 | Pairwise initialization stability 正確。 | 通過 | §16 |
| 16 | 365 里子樣本規則正確。 | 通過 | §22 |
| 17 | 50 組子樣本指紋完整。 | 通過 | §23 |
| 18 | 相同研究路線候選使用共同子樣本。 | 通過 | §24 |
| 19 | 固定前處理子樣本實驗完成。 | 通過 | §24 |
| 20 | 完整前處理重擬範圍正確。 | 通過 | §36 |
| 21 | 子樣本先驗估計來源正確。 | 通過 | §37 |
| 22 | 子樣本 Scaler 擬合範圍正確。 | 通過 | §38 |
| 23 | 固定與重擬前處理明確區分。 | 通過 | §41 |
| 24 | 正式前處理參數未被修改。 | 通過 | §79 |
| 25 | Reference label comparison 使用共同樣本。 | 通過 | §25 |
| 26 | Hungarian alignment 正確。 | 通過 | §73 |
| 27 | 退化及缺席群組處理正確。 | 通過 | §25 |
| 28 | Pairwise subsampling stability 正確。 | 通過 | §28 |
| 29 | Cluster-level Jaccard 正確。 | 通過 | §29 |
| 30 | Village-level stability 分母正確。 | 通過 | §31 |
| 31 | Co-assignment matrix 計算正確。 | 通過 | §32 |
| 32 | 低分母穩定性診斷完整。 | 通過 | §33 |
| 33 | 小群組穩定性診斷完整。 | 通過 | §34 |
| 34 | Ward linkage 方法正確。 | 通過 | §45 |
| 35 | 十組 Ward 完整樣本候選完成。 | 通過 | §46 |
| 36 | Ward dendrogram 正確。 | 通過 | §47 |
| 37 | Ward 內部評估正確。 | 通過 | §49 |
| 38 | K-means／Ward 比較使用共同特徵空間。 | 通過 | §50 |
| 39 | Ward 子樣本穩定性完成。 | 通過 | §54 |
| 40 | 配對演算法比較正確。 | 通過 | §55 |
| 41 | 群中心反轉換及輪廓比較正確。 | 通過 | §42 |
| 42 | 研究區塊穩定性計算正確。 | 通過 | §61 |
| 43 | 候選證據及衝突完整呈現。 | 通過 | §57 |
| 44 | 保留缺乏自然離散群組的可能性。 | 通過 | §65 |
| 45 | 未選定最終 K 或 Pipeline。 | 通過 | §85 |
| 46 | Route B 決策僅使用 2024。 | 通過 | §10 |
| 47 | Route B 決策在 Route A 解讀前固定。 | 通過 | §10 |
| 48 | 未執行 2025 模型指派。 | 通過 | §82 |
| 49 | 未使用 Dataset B／C 選模。 | 通過 | §82 |
| 50 | 實際圖表由正式資料產生。 | 通過 | §70 |
| 51 | Notebook 乾淨 kernel 執行。 | 通過 | §75 |
| 52 | 獨立公式驗證通過。 | 通過 | §73 |
| 53 | 代表性固定實驗重現通過。 | 通過 | §74 |
| 54 | 正式成果可機器讀取。 | 通過 | §77 |
| 55 | PROJECT.md 正確更新。 | 通過 | §78 |
| 56 | 既有成果未被修改。 | 通過 | §79 |
| 57 | 未執行 Git 寫入。 | 通過 | §80 |
| 58 | Unit 4.4 交接完整。 | 通過 | §84 |
| 59 | 未提前執行後續單元。 | 通過 | §85 |
| 60 | 具備 Unit 4.4 本地技術條件，等待學生授權。 | 通過 | §85 |

## 交付檔案及校驗值

| 檔案 | 位元組 | SHA-256 |
| --- | --- | --- |
| [01-initialization.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/01-initialization.png) | 184,169 | `b536a177fae203cac6cb670a1cb3151987a64bbc2e1df089c1bd508f0def28ee` |
| [02-subsample-and-refit.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/02-subsample-and-refit.png) | 207,963 | `07db8dc78535efcc76b0d96d970126ab5ea7c1957e4a0b1f463e72d60055f25c` |
| [03-group-and-village.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/03-group-and-village.png) | 260,657 | `3ef3e5a22489047eb5675797596ec6d9f23822636469eb3545169bb28e0d70b7` |
| [04-village-distance-quality.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/04-village-distance-quality.png) | 345,973 | `18507de54d16c351d318408f99c5535b8702ab793cf2fb46a6cc5f3d0cc43f31` |
| [05-coassignment.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/05-coassignment.png) | 2,170,872 | `2d63a53125168a40a0199a12c6c16034be57ac42e63a554e8b803911d2a2bf85` |
| [06-ward-dendrogram.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/06-ward-dendrogram.png) | 183,910 | `a3ad0803c24c0d737f4f381dc53f841170f96b0065d8b49d4720cc3b6224839f` |
| [07-algorithm-overlap.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/07-algorithm-overlap.png) | 100,186 | `f05da31754c6512c0f13f38020546a432836e4b44dd3c37f9269ac3385db2f6b` |
| [08-algorithm-quality-and-stability.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/08-algorithm-quality-and-stability.png) | 348,733 | `c381deb0161dbeab5ef5628747b09405d18b243260410290adf624921591b791` |
| [09-accident-profiles.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/09-accident-profiles.png) | 185,833 | `9f7fbf08e619d525e5cf02124db576c9a2a13641ec32cc4f9752a4b8e7311b56` |
| [10-research-blocks.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/10-research-blocks.png) | 119,623 | `91bc631f1291d9a716a7e63d5b0a380be1a96b0ffa8f8ceb720001fac84c915d` |
| [11-candidate-evidence.png](../finding/assets/taipei_cluster_stability_algorithm_comparison/11-candidate-evidence.png) | 147,836 | `fadc26ba53ada470a63d188812258de9217862785706b641cdbcf44f3e0cbaca` |
| [A_pooled/algorithm_comparison_metrics.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/algorithm_comparison_metrics.json) | 1,209,658 | `c79399db8f7c33838b4f1fb1da37688b278209537ba5714f0076586766056944` |
| [A_pooled/array_manifest.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/array_manifest.json) | 24,979 | `5503cd5b42d630a15d68667d8c09c9d99d122c8389b7955921ef2722db7fd8e3` |
| [A_pooled/cluster_level_stability.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/cluster_level_stability.json) | 176,526 | `da4ff51508e48f38f23d37b26a48182196c7cc14ad172fe6eb04dfbdeca4f8f8` |
| [A_pooled/coassignment_matrices.npz](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/coassignment_matrices.npz) | 2,123,141 | `2f2e1ad290ee5028e5f625c0519b2b7ea0d15c6f43f1dc7948892ab59eecc409` |
| [A_pooled/experiment_diagnostics.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/experiment_diagnostics.json) | 8,435,911 | `3f414dbedb38ef9844b45030d61d2c82c2d043c40f564a33f63975dcab2621e0` |
| [A_pooled/experiment_states.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/experiment_states.json) | 210,973 | `6e7b08ab571faa26a81a8b81c35e0c1cf4673f8e343bd2b8f328af900dac67c8` |
| [A_pooled/initialization_stability_results.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/initialization_stability_results.csv.gz) | 15,606 | `f86c381d85c2979014bfda39b9e1fd549182c6159ddad3a460c9e46417e2f553` |
| [A_pooled/pairwise_stability.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/pairwise_stability.csv.gz) | 489,678 | `fb0b64dbe87747d373a7e17c20bdae8122153b089c7dcc63a0acfefa21497799` |
| [A_pooled/refitted_preprocessing.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/refitted_preprocessing.json) | 308,231 | `3b43dfedd017a7f9df789ccd58b0304b659a3c44237a7c50a9b88a870fd5caa0` |
| [A_pooled/stability_cluster_assignments.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/stability_cluster_assignments.csv.gz) | 6,544,693 | `870577170dd03aa97b577be852a611f1f2a8e6be05732202cec4b97511f608d4` |
| [A_pooled/subsampling_stability_results.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/subsampling_stability_results.csv.gz) | 30,338 | `3dde53e1457bcaf3549b6eca5ed960860f730f455e6e9b9a26d13bab64dba839` |
| [A_pooled/village_level_stability.csv](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/village_level_stability.csv) | 928,096 | `bee7e1215c9ca6272d036c0305ac9c6a5abd5ccfa8cd15c42ea7f32f6a9062c7` |
| [A_pooled/ward_linkage_matrices.npz](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/ward_linkage_matrices.npz) | 538,915 | `8c49e4228cb63b47875135d04d6719192aa4547b8d2cb8294c80e1810f4f76bb` |
| [A_pooled/ward_model_registry.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/ward_model_registry.json) | 221,519 | `b92734d0f7991ebd9e32a393faf3b8628d2a96a6094bea901350a40704909ef6` |
| [B_2024/algorithm_comparison_metrics.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/algorithm_comparison_metrics.json) | 1,300,985 | `eea188b551a38cb16c793872e88893731f678bde442b3a18ee7bdc7948e1b9a7` |
| [B_2024/array_manifest.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/array_manifest.json) | 24,979 | `cc91ddbddc80e76f1584e1bb4af877473f486916a2dd33603dac62afbfeaf451` |
| [B_2024/cluster_level_stability.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/cluster_level_stability.json) | 206,141 | `211f5647e362e04118c3ba6b029b19eded8052f3374d6a8bc4b0bec8bb620c6b` |
| [B_2024/coassignment_matrices.npz](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/coassignment_matrices.npz) | 2,168,413 | `c79a117b23be911ff19cddb5a6e551e0d73f7091578c9a0d46c2438299d00eca` |
| [B_2024/experiment_diagnostics.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/experiment_diagnostics.json) | 9,573,641 | `e0090e3fc6a9e213ee8ad8c41b5927d8ad1ed9a208a6f5701e4c417a93e82b09` |
| [B_2024/experiment_states.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/experiment_states.json) | 210,973 | `d36b27d20ebe48884cb9548d22b9e5659109ec93ebc7ee96d03ed4138f45d18d` |
| [B_2024/initialization_stability_results.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/initialization_stability_results.csv.gz) | 18,356 | `33b430eda08834725d5a80069f328c13ae4403491796bc7c371e2025d6dfc855` |
| [B_2024/pairwise_stability.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/pairwise_stability.csv.gz) | 522,546 | `1cb82081ecd8eb9d3921acd3e5a9fde0de3c2c4cd7f09f63fad48d3f62788505` |
| [B_2024/refitted_preprocessing.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/refitted_preprocessing.json) | 308,187 | `6ee6f9227e8c2444a5f2fc27b6146f62e241c03c1f4e776aed48b369ca721b6f` |
| [B_2024/stability_cluster_assignments.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/stability_cluster_assignments.csv.gz) | 5,603,585 | `1add1cc11bf621c88014f0c48355ecd67b8658b99cb3efc557fa29d4e35c6c48` |
| [B_2024/subsampling_stability_results.csv.gz](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/subsampling_stability_results.csv.gz) | 30,361 | `29a9d652f501ed982f7d40ffe1983c16b6c4ff44565783317b750c86483e48d2` |
| [B_2024/village_level_stability.csv](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/village_level_stability.csv) | 918,846 | `eca3361b12fd2077700fb2dfe83adcac5c739a17f6b900a0babf82fffac73e08` |
| [B_2024/ward_linkage_matrices.npz](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/ward_linkage_matrices.npz) | 538,235 | `6d4692cd48dbc28ad5e40b086db4590c8d81d4315666a3b7303ff7e55948473f` |
| [B_2024/ward_model_registry.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/ward_model_registry.json) | 229,234 | `1a8f61f29e24b81b76ef4707fd7864b8419cfe84065062d3f08c67b70456be49` |
| [candidate_stability_recommendations.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/candidate_stability_recommendations.json) | 47,208 | `1755007a2b2ad1062aba51fcd46cd081edb1435f95a8e21036667ca775428e19` |
| [clustering_analysis_protocol_approved_v1_0_4_3.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/clustering_analysis_protocol_approved_v1_0_4_3.json) | 3,571 | `92c94ca2059b9305f79c91cac304fa7bb4c7cd3d5691e308b788fd862af39e13` |
| [execution_readiness.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/execution_readiness.json) | 12,205 | `df24330ed3c34c73619fe8bdc56f789a39546ac0718e6cdde956b0e12aa0336a` |
| [route_b_2024_stability_record.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/route_b_2024_stability_record.json) | 2,420,843 | `a6e1d1667e0c00092b3ea85462bfc342ea8df9cf42fa1dfd0244faffc96a0bea` |
| [stability_experiment_plan.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_experiment_plan.json) | 2,680,946 | `8c62ae0c13c4c67129d71946049328b836fecc11a5436c133d25325a3f40c93f` |
| [stability_experiment_registry.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_experiment_registry.json) | 2,931,944 | `75a70834b5ab1ee85751a1d811bde6ca88fe7e9a93551a7fb53e48a28b34707e` |
| [stability_reproducibility.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_reproducibility.json) | 31,060 | `8d92d8406ce1c7b70446ff3b17d9e74520034d01c1944b9c617b613d28816b4e` |
| [stability_summary_tables.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/stability_summary_tables.json) | 4,762,744 | `c9bbec2fdd1ef5bca2a0ccd29bd1af86452e7e12a15140ab2b120048f0ffa980` |
| [subsampling_registry.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/subsampling_registry.json) | 1,664,626 | `ea433ea329edec453934a3a99bd5e58099d27cab5c96a70f806b19537414168a` |
| [unit43_student_approval.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/unit43_student_approval.json) | 888 | `b5e05e3c15e5df91ae1478e4916b6d4ce653aaf921aaad91bf457f8aa01e1921` |
| [unit44_handoff.json](../finding/assets/taipei_cluster_stability_algorithm_comparison/unit44_handoff.json) | 175,188 | `01916e8b69b8c91a6eddfdd617ee30d9fb3f3ac10a5755434f9a04a6a9a99d2f` |
| [taipei_cluster_stability_algorithm_comparison.ipynb](../finding/taipei_cluster_stability_algorithm_comparison.ipynb) | 5,836,449 | `1e431c8b8598080e58c074e760be3dd2d76ecfcae931e4cd943d32b6ee632c8b` |
| [taipei_cluster_stability_algorithm_comparison_plots.py](../finding/taipei_cluster_stability_algorithm_comparison_plots.py) | 14,382 | `dd386ae2619951eef93594a49c6b16fd5e88b004401e4afb4d4b64e4aca3dcd1` |
| [taipei_cluster_stability_algorithm_comparison_summary.py](../finding/taipei_cluster_stability_algorithm_comparison_summary.py) | 24,119 | `7a6d2f3767edf628cb096a17bc02083debf323e8a40327125f218eca38f07303` |
| [taipei_cluster_stability_algorithm_comparison_support.py](../finding/taipei_cluster_stability_algorithm_comparison_support.py) | 25,724 | `e880ac6de5b059042556dc3dda7c538c8e7e3ebdeb6271170fdffb3f6a381da8` |
| [validate_taipei_stability_execution.py](../finding/validate_taipei_stability_execution.py) | 10,295 | `2401da0e49b3b002a8a1cd44a77f6261e8f2d75f4911636472b503a7cef464e7` |
| [verify_taipei_cluster_stability.py](../finding/verify_taipei_cluster_stability.py) | 24,428 | `f33a93ff5a14a01bfa6521f20c7bdff5916510e04ebb3ede5e490e847c14e4b2` |

建議學生審查後使用提交訊息 `Verify Taipei clustering stability and Ward comparison for Unit 4.3`。
