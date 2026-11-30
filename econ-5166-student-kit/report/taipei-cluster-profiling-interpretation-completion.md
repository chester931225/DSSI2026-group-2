# Unit 4.4 — 事故群組輪廓與研究解讀完成報告

2026-11-30｜Mode A 本地技術完成｜等待學生審查

[已執行 Notebook](../finding/taipei_cluster_profiling_interpretation.ipynb) · [研究架構修訂](../finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md) · [完整輪廓](../finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_tables.json) · [重現驗證](../finding/assets/taipei_cluster_profiling_interpretation/cluster_profiling_reproducibility.json) · [Unit 4.5 交接](../finding/assets/taipei_cluster_profiling_interpretation/unit45_handoff.json)

## A. 執行背景與研究架構修訂

### 1. 本單元執行摘要

Unit 4.4 已完成十組固定候選、39 群基本輪廓與七組深入解讀。Mode A 本地技術完成，待學生審查。

### 2. 教師規範及 skills

沿用 AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md、stat-analysis、data-preparation、maintain-project-context 及 template-stat-analysis.ipynb。正式交付為保存圖表與實際運算輸出的 Notebook。

### 3. 團隊分工及實際貢獻

DA 詹明翰負責事故輪廓與解讀，DE 謝子詮協作資料契約與 GIS，PM 曾翊涵負責協調與審查。三人為共同作者。以上為預定分工，Codex 實際協助編寫、資料摘要、製圖與獨立驗證。人工貢獻、全組／PM 審查及教師驗收待據實登錄。

### 4. Git 起始狀態

起始 main 的 HEAD 與本機快取 origin/main 均為 `3052a3fa8248b0b6eafb90469dc3efd4207f19c7`，本機提交已收錄 Unit 4.3，工作區及暫存區乾淨。快取不能證明即時遠端狀態。

### 5. 方案 C 學生決策

本次學生接受 Unit 4.3 技術報告，明確採用「好，改採方案C」，並授權版本化研究架構修訂及 Unit 4.4。全組與教授對改版的確認仍待完成。

### 6. 新版研究架構

新版 Track A 為 Chapter 4 事故分群與 Chapter 5 群組外部比較；Track B 為 Chapter 6 直接關聯；Chapter 7 整合兩軌，Chapter 8 Prediction 暫緩，Chapter 9 保留研究交付定位。Track A 內既有 Route A 合併期與 Route B 2024-only 擬合的契約延用。[研究架構修訂 2.0](../finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md)

### 7. 原版研究架構保留

原 D 原版分群及外部比較流程保留，歷史 D 改良版、RQ5 與 RQ6 保留原意。原 Chapter 6 都市環境獨立分群、Chapter 7 雙重分群改列歷史非核心選用。新增直接關聯問題暫編 RQ7。

### 8. Chapter 6–7 規劃

Chapter 6 初步單元為 6.1 設計、6.2 探索關聯、6.3 事故比例模型、6.4 事故負擔模型、6.5 空間及年度穩健性；Chapter 7 為 7.1 跨軌整合與 7.2 整合發現。執行仍待另行授權。

### 9. 研究題目及核准狀態

原題目保留「都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群分析為例」。新版「都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群與關聯分析為例」標為 revised title proposal，英文提案一併保留在修訂文件。全組及教授核准待確認。

### 10. Unit 4.4 執行授權

新授權紀錄及 Protocol 1.0-4.4 綁定研究修訂與 Track B 規劃。technical_ready、protocol_approved、chapter4_execution_authorized 皆為 true，authorized_unit=4.4。附錄 SHA-256 為 `2ea38f4de144627f6db4c80b0a00621d97ecff89d0ff046161f474fe92867942`。缺授權、指紋不符、4.5 及 Chapter 6 共四項拒絕測試皆通過。[授權閘門](../finding/assets/taipei_cluster_profiling_interpretation/execution_readiness.json)

### 11. 固定輸入版本核對

Chapter 2 五檔通過既有驗證器。版本閘門沿前序 expected SHA-256 核對 Chapter 3 二十九項＋八項成果、七項地理輸入、Unit 4.1–4.2 交接，及 Unit 4.3 報告所列 56 檔。共 137 項固定輸入。未以新計算的指紋替換舊 expected hash。

## B. 群組輪廓

### 12. 十組 Reference Models

Reference Models 固定取 Unit 4.2。B-M03 K=2/6/8、B-M04 K=2/3、A-M03 K=2/3/8、A-M04 K=2/3，各 456 里。核對矩陣、前處理 ID、原標籤、中心、內部評估、既有穩定性及 Ward 比較。正式模型數維持十組。

### 13. 各模型群組規模

共 39 個原始標籤群組。A-M03 K=3 為 161／132／163 里，A-M04 K=2 為 177／279，B-M04 K=2 為 186／270。每群另保存里數占比、面積占比、各行政區分布、事故觀測背景及有效特徵分母。

### 14. 原始事故特徵輪廓

八項原始事故比例逐群完整保存均值、中位數、標準差、Q1/Q3、IQR、P5/P95、最小／最大與 N。全市等里平均依各路線自身 456 里計算，完整表涵蓋十組、39 群。

### 15. 原始事故比例分布

原始分布以里為單位，箱形圖顯示群內仍有重疊。A-M03 K=3 的側撞群 0／1 重疊係數約 0.361；追撞群 1／2 約 0.299，皆為 20 個等寬比例區間的直方圖共同質量。

### 16. 等里平均及事故加權比例

等里平均是里比例的平均；事故加權是該特徵 Σ分子／Σ有效分母。例 A-M04 K=2 路口低／高群的等里平均 49.56%／68.47%，加權比例 51.76%／67.85%。兩者差距反映不同的摘要目標。

### 17. 平滑後群組輪廓

相容平滑的平均及原始差值逐特徵保存。A-M04 K=2 的路口平滑平均 51.92%／67.34%，B-M04 為 52.62%／67.13%，差距比原始比例縮小。原始差異仍可觀察。

### 18. 群中心反轉換

以 frozen StandardScaler 中心、尺度與權重平方根反轉換群中心，十組皆吻合平滑比例群均值。反轉換結果代表平滑比例尺度。模型不重新估計先驗、Scaler、PCA 或權重。

### 19. 群組百分點差異

逐群相對全市及所有群對的百分點差均已保存，另有相對全市 SD 和 pooled 群內 SD 的描述性標準化差。A-M03 K=3 側撞最大差約 11.4、追撞約 10.5、週末約 6.2 個百分點。

### 20. 群組內分布重疊

每群每欄有完整分布。重疊係數以 [0,1] 分成 20 個等寬區間，兩群各區間相對頻率取較小值加總。A/B-M04 K=2 路口重疊約 0.150／0.119，其他七欄多有較大重疊。邊界比率用固定浮點資料與相同明列區間核驗。

### 21. 研究區塊變異拆解

在各路線共用未加權 StandardScaler 空間拆解時間四欄、位置一欄及碰撞三欄。A-M03 K=3 的 BSS 分攤約為時間 30.0%、位置 9.0%、碰撞 61.0%。A-M04 K=2 的位置占 74.9%，B 為 75.3%。每組區塊加總吻合完整空間。

### 22. Pooled M03 K=3 詳細解讀

A-M03 K=3 群 0 側撞 26.3%、深夜 6.2%；群 1 追撞 18.9%、路口 53.9%；群 2 週末 26.0%、人車碰撞代理 13.5%、追撞 8.5%。原始與平滑都保留主要排序，三群有時間和碰撞組合差異。原始追撞為 11.4／18.9／8.5%，平滑為 12.4／18.2／10.3%。三群最低群 Jaccard 中位數約 0.910；整體 Silhouette 約 0.124 及 Ward ARI 約 0.321，離散性仍待後續評估。

### 23. Pooled M04 K=2 詳細解讀

A-M04 K=2 的路口差 18.91 個百分點。追撞 14.9%／11.0%、側撞 16.3%／20.9%，時間四欄差距都約 1.1 個百分點以內。群組可解讀為主要路口高低差，原生較佳 Silhouette 不能解除單一區塊主導限制。

### 24. Pooled M03 K=2 比較

A-M03 K=2 追撞約 8.8%／15.7%、週末 25.6%／20.0%。K=3 將原先較簡潔的差異展開為側撞與追撞等不同碰撞組合，資訊增加同時伴隨新的邊界。群數間模型獨立，拆分語意僅作描述。

### 25. Pooled M04 K=3 比較

A-M04 K=3 的路口為 69.5%／60.9%／44.3%，追撞 8.8%／17.2%／13.1%。碰撞與時間占共同 BSS 約 40.8%、13.7%，較 K=2 多出可描述的碰撞差異。固定子樣本 ARI 中位數 0.853、P5 約 0.678，並保留較高群數的可靠性限制。

### 26. 2024 M04 K=2 詳細解讀

B-M04 K=2 路口原比例 48.89%／69.39%，差 20.50 個百分點；追撞 15.0%／10.4%、側撞 16.1%／21.7%。固定子樣本 ARI 中位數 0.978，低／高群 Jaccard 中位數約 0.987／0.991。這是 2024 的路口導向描述。

### 27. 2024 M03 K=2 比較

B-M03 K=2 在群 0 較高早尖峰與側撞、群 1 較高深夜與週末。原側撞約 23.9%／14.7%，深夜 6.0%／11.5%。固定子樣本 ARI 中位數 0.487、P5 約 0.016，保留多面向對照但需審慎解讀個別里。

### 28. 2024 M04 K=3 比較

B-M04 K=3 有一群人車碰撞代理 15.8%，較另兩群 7.0%／7.7% 高；追撞最大差約 8.6 個百分點。共同 BSS 約位置 45.3%、碰撞 47.7%、時間 7.0%，增加第三群提供額外碰撞組成資訊。

### 29. 高 K 候選診斷

A-M03 K=8 最小群 28 里，B-M03 K=6／8 為 62／36。三者原比例跨度增加，但群內與抽樣成員也較易重組。A-M03 K=8 的 28 里群占約 31.2% 固定地理面積，里數少不等於空間面積小。其名稱維持中性標籤。

## C. 穩定性與空間解讀

### 30. 群組輪廓穩定性

以既有固定前處理重抽樣標籤重新彙整 182,500 筆納入紀錄，核對原比、事故加權和平滑輪廓。A-M03 K=3 主要側撞及追撞方向維持，三個群的特徵排名 Spearman 中位數皆為 1。原始比例群間方向及每特徵 P5/P25/P75/P95 保留。

### 31. 群組指派可靠性

逐里一致率以抽入次數作主要分母，另存有效對齊分母。A-M03 K=3 有 34 里 <0.75，其中 33 里同時落在 margin 最低十分位，12 里 Silhouette 為負。三者描述不同的可靠性面向。

### 32. 低分母行政里

兩路線最低有效分母 <10 的里數為 B 24／A 6。主要模型三個指定里保留原標籤與品質。A-M03 K=3 的低穩定 34 里與這六個低分母里無交集，顯示分類邊界的可靠性問題也會出現在較充足樣本的里。

### 33. 地理資料連接

使用固定 456 里、12 區 EPSG:3826，按 CPTVID／village_id 一對一連接，無重複或漏接。糖廍里正常納入。原幾何面積合計 268.550083831 km²，保留原重疊、孔洞、歷史版本限制。行政區界由固定里界彙整供展示。

### 34. 各模型分群地圖

七組主要／必要比較模型各有完整 456 里分類圖，分在 A、B 兩張多面板圖。圖例以原標籤加暫稱，同模型固定群色。跨模型相同色彩只作展示，不代表群組天然對應。

### 35. 行政區群組分布

十組各保存 12 區×K 群列聯、區內占比、群組所屬區分布、面積與熵。七組主要候選在每一行政區都包含全部候選群，A-M03 K=3 的區內正規化熵約 0.472–0.998，行政區不足以單獨替代事故組成分類。

### 36. 群組空間連通性

沿用 Unit 3.4 的 exact-touch Queen 共 1,221 條無向邊，按名目類別計算同群比例及各群連通成分。圖中三個無鄰居里依原圖保留。A-M03 K=3 群 0／1／2 的成分數為 27／25／34，最大成分 40／67／30 里。

### 37. 群組地理集中程度

A-M03 K=3 的相鄰同群占 47.7%，依現有群規模的參考值約 33.5%。A-M04 K=2 為 59.9% 對 52.4%，B 為 56.0% 對 51.6%。這些值描述地理集中，未作新增確認性空間檢定。

### 38. 逐里可靠性地圖

對 A-M03 K=3、A-M04 K=2、B-M04 K=2 分別繪一致率、Silhouette 與最低有效分母 <10 三種地圖，所有里均保留。旗標展示分類可靠性在地理上的分布。

### 39. Ward 事故輪廓比較

沿用原 Ward 完整切割。B-M04 K=2 路口低／高均值約 48.5%／67.9%，A 約 44.5%／65.4%，仍辨識路口高低。對齊後輪廓、群規模與地圖均有比較，跨演算法 ARI 約 0.567／0.376，支持事故面向相似而成員邊界敏感。

## D. 研究解讀

### 40. 各群組暫定中文及英文名稱

39 群都有中英文暫稱與原標籤。17 個詳細候選群採有數據支持的描述名稱，22 個高 K 群保留中性 ID。全部標為 provisional_pending_student_review，名稱不覆寫任何原標籤。

### 41. 命名支持及反對證據

每個暫稱保存全市對比、原始／加權／平滑比例、重抽樣 P5/P95 及反例。名稱輔助規則在報告後段公開，群名只涵蓋事故組成，仍需由學生依研究重點審查。

### 42. M03 多面向事故型態辨識能力

M03 K=3 的碰撞與時間共同提供差異，路口不是唯一可描述面向。三群輪廓比兩群可呈現不同碰撞組合，原始及平滑數值均支持，但較低 Silhouette 與 Ward 差異限制類型邊界的確定性。

### 43. M04 路口比例主導現象

M04 K=2 的路口區塊占比約四分之三，其他七欄多有重疊。它可作穩定路口導向的描述性分型；M04 K=3 會納入額外碰撞組成。

### 44. 兩群與三群分類的實質差異

在相同權重內，兩群與三群的具體輪廓不同。M03 第三群增加追撞與側撞的分辨，M04 第三群減少單一位置面向的支配並增加碰撞資訊。增加解析度同時需檢查抽樣尾端、個別群與逐里可靠性。

### 45. 研究解釋性及群組可靠性

候選解釋性依事故比例、三區塊、輪廓穩定、地理、規模、逐里可靠及 Ward 敏感性逐項列出。七組各有書面解讀及對照；未將指標加總選出單一最優模型。

### 46. 是否具有連續異質性的特徵

原始群內分布仍重疊，群數、權重和演算法產生不同切割。穩定輪廓容許資料是連續異質性的可能性，無法由本次分群特徵差異或既有穩定性證明自然群組存在。

### 47. Research Finding 02 候選

建立 Finding 02 待審草案，主張固定 M04 區塊等權下路口附近比例是可重現的事故組成區隔。原始／平滑／加權輪廓、50 次方向、Ward 及空間分布提供支持。反證與限制包括權重主導、一般分離度、演算法邊界、兩路線期間重疊。草案嵌於正式 Notebook 並附機器可讀證據，採用狀態為 Pending student review。[Finding 02 草案](../finding/assets/taipei_cluster_profiling_interpretation/research_finding_02_candidate.json)

### 48. 尚待驗證的研究限制

仍需 Unit 4.5 的比例估計、A1/A2、路口定義、低分母、空間配對與權重敏感度，及後續跨年度及外部對照。固定里界與事故識別、樣本代表性及缺交通暴露分母等原限制保留。

### 49. Route A 候選解讀

Route A 優先詳細看 M03 K=3 的多面向組合及 M04 K=2 的路口高低，M03 K=2、M04 K=3 提供簡潔與解析度對照，高 K 保存基本診斷。

### 50. Route B 2024-only 候選解讀

Route B 的 2024 輪廓、命名與方法限制在 A 解讀前固定，檔案 SHA-256 `c0c01dfd2fd34bd2c4f938a7e7d095c717ad8c35da2834046e265cab580fc6cc`，canonical `53417ee8a998aea965c330f54f2151ce9d86a6ee4d58d43d5a852b6d4e5a47b0`。B-M04 K=2 作主要路口對照，M03 K=2 與 M04 K=3 保留比較，未依合併期結果回改。[2024 固定解讀](../finding/assets/taipei_cluster_profiling_interpretation/route_b_2024_interpretation_record.json)

## E. Track B 規劃

### 51. 新增研究問題候選

新增直接關聯問題暫編 RQ7，保留原 RQ5、RQ6。研究都市環境與事故組成／負擔的里級直接統計關聯，正式編號及假說設計留待後續審查。

### 52. 主要解釋變數規劃

核心候選為 population_density、elderly_ratio、children_ratio、osm_road_density、osm_major_road_ratio。此階段只記錄欄位及方法用途。

### 53. 主要結果變數規劃

結果候選為 Dataset A 事故組成的逐特徵分子／有效分母，以及 Dataset C 觀測事故數、負擔計數與有明確定義的描述密度。資料涵蓋與缺值政策需於 6.1 明確指定。

### 54. 研究假說候選

候選假說包括道路密度／主要道路比例和位置／碰撞組成的關聯、人口年齡結構和事故組成的關聯，以及年度或規格下的關聯差異。這些是接觸資料後提出的候選，無事前註冊宣稱。

### 55. 比例及計數模型規劃

規劃評估等里 fractional logit、分子分母的 grouped binomial／quasibinomial 或 beta-binomial，以及 Poisson／negative binomial 計數模型。以研究問題界定權重、過度離散及適用 offset，戶籍人口不當交通暴露量。

### 56. 空間及年度穩健性規劃

未來評估村里跨年重複資料與空間相依、殘差診斷及適當空間穩健推論；比較年度、合併估計目標與 S0/S1 等授權規格。正式多重比較族及控制方式留待 6.1。

### 57. 主要與補充變數定位

B1 三個人口特徵及兩項道路結構為主要候選；B2 已辨識分區與其他 B3 設施為補充，B2 不完整覆蓋不作主模型必要輸入。事故面積密度維持地區描述意義。

### 58. 尚待 Unit 6.1 決定的方法

正式結果變數族、假說、模型、樣本資格、權重、空間／年度結構、多重比較與估計目標由 6.1 決定。Track A 模型預計於 4.7 獨立凍結，Track B 結果不回饋分群選模。

## F. 交付與驗收

### 59. 實際分析圖表

14 張正式 PNG 涵蓋 16 種要求，包括七個分類地圖、三模型×三種可靠性地圖、Ward 地理與輪廓、原始／加權／平滑、規模、重疊與區塊證據。全部取自實際資料與原模型。

### 60. 正式成果檔案及位置

正式 Notebook、五個 Helper／驗證器、資產與本報告共 43 個新增正式檔，另修改 PROJECT.md。完整檔案、位元組和 SHA-256 列於尾段。

### 61. 檔案大小與必要 SHA-256

每個主要數值成果都有 SHA-256，交接綁定圖表與數值版本。單檔大小均在報告表內。Notebook 不要求執行 metadata 位元完全一致。

### 62. 獨立公式驗證

獨立程序核對十組 4,560 里×模型列、39 群的原比統計、分子分母、加權、平滑、反轉換、效果量、百分點、區塊、可靠性、Ward 原輪廓及 182,500 筆既有抽樣。五項人工案例涵蓋摘要目標、標籤群統計、不平衡列聯、連通成分與缺值／零分母。

### 63. 地理連接驗證

獨立讀回 raw SHP 與 base，核對 456 個 ID、12 區、CPTID、EPSG:3826 與原幾何面積，再以逐邊遍歷重算 Queen 連通成分及行政區列聯與面積。全部一對一，漏接為 0。

### 64. Notebook 實際執行

正式 Notebook 使用既有 DSSI Urban Crash 乾淨 kernel 完整執行六個程式區塊，保留 14 張圖與實際摘要。運算只重讀與彙整已保存模型，無重新擬合。

### 65. PROJECT.md 更新摘要

PROJECT.md 更新方案 C、原架構歷史定位、題目提案、RQ7 候選、Track／Route、章節、授權、十候選輪廓、地理／可靠性、暫稱與 Finding 02 待審、Unit 4.5 交接及 Git 近況。

### 66. 既有成果保護

逐一比對起始紀錄中 467 個既有非 raw 檔，PROJECT.md 為本次授權修改。Unit 4.3 的 56 個交付指紋及所有前序固定版本核對一致。

### 67. Git 最終狀態

最終 main 的 HEAD 與快取 origin/main 保持 `3052a3fa8248b0b6eafb90469dc3efd4207f19c7`。暫存區空，工作區為 PROJECT.md 一檔修改及 43 新檔。本次 Git 操作皆唯讀。

### 68. 實際成員貢獻及人工審查

DA 詹明翰負責事故輪廓與解讀，DE 謝子詮協作資料契約與 GIS，PM 曾翊涵負責協調與審查。三人為共同作者。以上為預定分工，Codex 實際協助編寫、資料摘要、製圖與獨立驗證。人工貢獻、全組／PM 審查及教師驗收待據實登錄。

### 69. 研究及交付限制

Mode A 本地交付。Full Mode B、跨機器重現、歷史幾何與來源授權限制沿用原紀錄。核對中觀察高 K 歷史固定抽樣有 233 筆未映射列（B-M03 K6=58、K8=104，A-M03 K8=71），故輪廓各群與群對使用實際可匹配的次數，逐里主分母仍是抽入次數。原 Unit 4.3 報告的無未對齊摘要不能取代原始逐列證據。七個主要候選無此未映射情況。

### 70. Acceptance Criteria 逐項核對

下列 50 項逐項列出實際本地檢核及證據。人工審查、題目與研究改版的全組／教師確認另保留待辦。

### 71. Unit 4.5 Handoff

交接提供十組原模型、39 群輪廓、暫稱、七組地圖、三模型可靠性、Finding 02 草案及授權待辦。待驗證 Raw／Compatible／EB、A1/A2、寬鬆／嚴格路口、T0/T5/T10、S0/S1 與必要 S2/S3、M03/M04。移除路口或新增 Pipeline 需後續額外授權。

### 72. 是否具備下一單元技術條件

Unit 4.5 的本地技術交接已具備，等待學生審查與另行授權。最終 K、Pipeline、群組名稱與 Finding 02 採用仍待研究決策。Chapter 5–7 實際分析未執行。

## 摘要表

### 表一　主要群組事故輪廓

原始比例差為各群等里平均相對該路線全市的百分點差，群名與原始整數標籤並列。

| Route | Pipeline | K | Cluster | 里數 | 主要事故特徵 | 與全市差（百分點） | 暫定名稱 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | M04 | 2 | 0 | 186 | 路口附近 48.9% | -12.14 | 路口附近比例偏低型 |
| B | M04 | 2 | 1 | 270 | 路口附近 69.4% | +8.36 | 路口附近比例偏高型 |
| B | M03 | 2 | 0 | 233 | 側撞 23.9%、深夜 6.0% | +4.48、-2.67 | 側撞比例偏高、深夜比例偏低型 |
| B | M03 | 2 | 1 | 223 | 側撞 14.7%、深夜 11.5% | -4.68、+2.79 | 側撞比例偏低、深夜比例偏高型 |
| B | M04 | 3 | 0 | 178 | 路口附近 71.9%、側撞 23.7% | +10.83、+4.25 | 路口附近比例偏高、側撞比例偏高型 |
| B | M04 | 3 | 1 | 135 | 路口附近 47.0%、追撞 17.0% | -14.05、+4.68 | 路口附近比例偏低、追撞比例偏高型 |
| B | M04 | 3 | 2 | 143 | 人車代理 15.8% | +5.82 | 人車碰撞代理比例偏高型 |
| A | M03 | 3 | 0 | 161 | 側撞 26.3%、深夜 6.2% | +7.14、-2.80 | 側撞比例偏高、深夜比例偏低型 |
| A | M03 | 3 | 1 | 132 | 追撞 18.9%、路口附近 53.9% | +6.41、-7.23 | 追撞比例偏高、路口附近比例偏低型 |
| A | M03 | 3 | 2 | 163 | 追撞 8.5%、週末 26.0% | -4.08、+3.40 | 追撞比例偏低、週末比例偏高型 |
| A | M04 | 2 | 0 | 177 | 路口附近 49.6% | -11.57 | 路口附近比例偏低型 |
| A | M04 | 2 | 1 | 279 | 路口附近 68.5% | +7.34 | 路口附近比例偏高型 |
| A | M03 | 2 | 0 | 211 | 追撞 8.8%、週末 25.6% | -3.70、+3.04 | 追撞比例偏低、週末比例偏高型 |
| A | M03 | 2 | 1 | 245 | 追撞 15.7%、週末 20.0% | +3.18、-2.61 | 追撞比例偏高、週末比例偏低型 |
| A | M04 | 3 | 0 | 204 | 路口附近 69.5%、追撞 8.8% | +8.34、-3.75 | 路口附近比例偏高、追撞比例偏低型 |
| A | M04 | 3 | 1 | 153 | 追撞 17.2%、週末 19.4% | +4.62、-3.16 | 追撞比例偏高、週末比例偏低型 |
| A | M04 | 3 | 2 | 99 | 路口附近 44.3%、側撞 14.2% | -16.85、-4.89 | 路口附近比例偏低、側撞比例偏低型 |

### 表二　候選研究解釋性

| Route | Pipeline | K | 多面向差異 | 主要區隔特徵 | 輪廓穩定性 | 主要限制 |
| --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 時間與碰撞 | 側撞、深夜及週末 | ARI 中位 0.487，最弱群 Jaccard 0.738 | 樣本 ARI 中位數約 0.487 |
| B | M03 | 6 | 多欄跨度增大 | 較細事故組合 | ARI 中位 0.577，最弱群 Jaccard 0.610 | 低穩定邊界及小群，補充用途 |
| B | M03 | 8 | 多欄跨度增大 | 較細事故組合 | ARI 中位 0.579，最弱群 Jaccard 0.522 | 低穩定邊界及小群，補充用途 |
| B | M04 | 2 | 位置主導 | 路口高低 | ARI 中位 0.978，最弱群 Jaccard 0.987 | 位置 BSS 約 75.3% |
| B | M04 | 3 | 位置與碰撞 | 路口與人車代理 | ARI 中位 0.900，最弱群 Jaccard 0.914 | 樣本 ARI P5 約 0.376 |
| A | M03 | 2 | 時間與碰撞 | 追撞、週末、人車代理 | ARI 中位 0.909，最弱群 Jaccard 0.950 | 樣本 ARI P5 約 0.144 |
| A | M03 | 3 | 時間與碰撞 | 側撞、追撞、週末及深夜組合 | ARI 中位 0.890，最弱群 Jaccard 0.910 | 群內重疊、Ward ARI 0.321 |
| A | M03 | 8 | 多欄跨度增大 | 較細事故組合 | ARI 中位 0.523，最弱群 Jaccard 0.461 | 低穩定邊界及小群，補充用途 |
| A | M04 | 2 | 位置主導 | 路口高低與較小碰撞差 | ARI 中位 0.935，最弱群 Jaccard 0.959 | 位置 BSS 約 74.9% |
| A | M04 | 3 | 位置與碰撞 | 路口及追撞高低 | ARI 中位 0.853，最弱群 Jaccard 0.880 | 高群數及位置權重限制 |

### 表三　群組空間分布

主要行政區依群組里數排序，同數時按區碼排序。

| Route | Pipeline | K | Cluster | 里數 | 主要行政區（里數） | 連通成分 | 地理分布 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | M03 | 2 | 0 | 233 | 文山區 32、大安區 29、內湖區 25 | 23 | 最大同群成分 111 里；面積 119.59 km² |
| B | M03 | 2 | 1 | 223 | 士林區 32、信義區 29、萬華區 28 | 24 | 最大同群成分 67 里；面積 148.96 km² |
| B | M03 | 6 | 0 | 85 | 信義區 12、中山區 12、松山區 11 | 34 | 最大同群成分 15 里；面積 64.10 km² |
| B | M03 | 6 | 1 | 63 | 中山區 10、萬華區 10、信義區 8 | 26 | 最大同群成分 11 里；面積 65.08 km² |
| B | M03 | 6 | 2 | 63 | 文山區 14、內湖區 13、北投區 10 | 23 | 最大同群成分 21 里；面積 28.27 km² |
| B | M03 | 6 | 3 | 103 | 士林區 22、大安區 12、北投區 11 | 45 | 最大同群成分 10 里；面積 47.97 km² |
| B | M03 | 6 | 4 | 62 | 內湖區 8、中正區 6、萬華區 6 | 35 | 最大同群成分 6 里；面積 31.06 km² |
| B | M03 | 6 | 5 | 80 | 信義區 13、大安區 13、士林區 12 | 53 | 最大同群成分 7 里；面積 32.07 km² |
| B | M03 | 8 | 0 | 36 | 萬華區 7、士林區 6、信義區 5 | 24 | 最大同群成分 4 里；面積 45.14 km² |
| B | M03 | 8 | 1 | 87 | 士林區 19、大安區 17、大同區 8 | 37 | 最大同群成分 11 里；面積 34.00 km² |
| B | M03 | 8 | 2 | 55 | 中山區 11、信義區 8、士林區 7 | 29 | 最大同群成分 8 里；面積 48.22 km² |
| B | M03 | 8 | 3 | 61 | 內湖區 8、中正區 7、文山區 7 | 38 | 最大同群成分 6 里；面積 25.45 km² |
| B | M03 | 8 | 4 | 44 | 內湖區 11、文山區 10、南港區 7 | 21 | 最大同群成分 6 里；面積 20.46 km² |
| B | M03 | 8 | 5 | 71 | 中山區 13、松山區 11、信義區 9 | 30 | 最大同群成分 15 里；面積 53.60 km² |
| B | M03 | 8 | 6 | 50 | 大安區 9、士林區 9、內湖區 6 | 34 | 最大同群成分 5 里；面積 24.18 km² |
| B | M03 | 8 | 7 | 52 | 信義區 10、萬華區 10、大安區 6 | 36 | 最大同群成分 5 里；面積 17.51 km² |
| B | M04 | 2 | 0 | 186 | 信義區 29、中山區 19、士林區 19 | 32 | 最大同群成分 58 里；面積 178.28 km² |
| B | M04 | 2 | 1 | 270 | 大安區 36、士林區 32、文山區 29 | 14 | 最大同群成分 100 里；面積 90.27 km² |
| B | M04 | 3 | 0 | 178 | 大安區 25、內湖區 21、文山區 19 | 40 | 最大同群成分 27 里；面積 55.57 km² |
| B | M04 | 3 | 1 | 135 | 信義區 19、中山區 14、士林區 14 | 39 | 最大同群成分 43 里；面積 149.85 km² |
| B | M04 | 3 | 2 | 143 | 士林區 19、萬華區 18、信義區 17 | 44 | 最大同群成分 29 里；面積 63.13 km² |
| A | M03 | 2 | 0 | 211 | 萬華區 33、士林區 33、信義區 25 | 31 | 最大同群成分 38 里；面積 138.93 km² |
| A | M03 | 2 | 1 | 245 | 大安區 32、中山區 28、內湖區 26 | 15 | 最大同群成分 224 里；面積 129.62 km² |
| A | M03 | 3 | 0 | 161 | 北投區 28、文山區 27、內湖區 23 | 27 | 最大同群成分 40 里；面積 78.01 km² |
| A | M03 | 3 | 1 | 132 | 中山區 21、大安區 19、松山區 18 | 25 | 最大同群成分 67 里；面積 90.37 km² |
| A | M03 | 3 | 2 | 163 | 萬華區 28、士林區 28、信義區 20 | 34 | 最大同群成分 30 里；面積 100.18 km² |
| A | M03 | 8 | 0 | 62 | 大安區 12、士林區 10、松山區 8 | 36 | 最大同群成分 5 里；面積 24.35 km² |
| A | M03 | 8 | 1 | 36 | 萬華區 10、信義區 9、北投區 4 | 21 | 最大同群成分 6 里；面積 19.45 km² |
| A | M03 | 8 | 2 | 63 | 中山區 15、大安區 11、大同區 10 | 33 | 最大同群成分 18 里；面積 22.96 km² |
| A | M03 | 8 | 3 | 56 | 北投區 11、南港區 8、內湖區 8 | 28 | 最大同群成分 7 里；面積 41.01 km² |
| A | M03 | 8 | 4 | 86 | 士林區 18、萬華區 15、大安區 10 | 36 | 最大同群成分 13 里；面積 18.31 km² |
| A | M03 | 8 | 5 | 69 | 中山區 15、大安區 12、松山區 11 | 27 | 最大同群成分 19 里；面積 37.70 km² |
| A | M03 | 8 | 6 | 56 | 文山區 18、內湖區 11、北投區 11 | 23 | 最大同群成分 13 里；面積 21.04 km² |
| A | M03 | 8 | 7 | 28 | 士林區 7、信義區 5、萬華區 5 | 16 | 最大同群成分 10 里；面積 83.73 km² |
| A | M04 | 2 | 0 | 177 | 信義區 24、中山區 21、士林區 20 | 19 | 最大同群成分 85 里；面積 188.37 km² |
| A | M04 | 2 | 1 | 279 | 大安區 35、士林區 31、文山區 30 | 20 | 最大同群成分 169 里；面積 80.18 km² |
| A | M04 | 3 | 0 | 204 | 士林區 30、大安區 28、萬華區 21 | 33 | 最大同群成分 43 里；面積 48.63 km² |
| A | M04 | 3 | 1 | 153 | 中山區 25、大安區 18、北投區 16 | 28 | 最大同群成分 40 里；面積 75.95 km² |
| A | M04 | 3 | 2 | 99 | 信義區 21、士林區 13、萬華區 12 | 30 | 最大同群成分 18 里；面積 143.96 km² |

### 表四　候選 Research Finding

| Finding | 實際數值證據 | 反對證據 | 研究限制 | 是否建議採用 |
| --- | --- | --- | --- | --- |
| 02 待審草案 | M04 K=2 路口差 B 20.50／A 18.91 百分點；50 次同方向 | 跨演算法 ARI B 0.567／A 0.376，兩路線皆跨 12 區 | 位置權重主導、一般 Silhouette、期間重疊、尚待敏感度 | 保留草案供審查，採用決策待後續敏感度與學生確認 |

### 表五　Unit 4.5 待驗證事項

| Candidate | 研究價值 | 方法風險 | 必要敏感度 |
| --- | --- | --- | --- |
| A-M03 K=3 | 多面向輪廓 | 碰撞組成及低分母影響 | Raw/Compatible/EB，A1/A2，T0/T5/T10，S0/S1 |
| A/B-M04 K=2 | 穩定路口方向 | 單欄位置區塊主導 | 寬鬆/嚴格路口、M03/M04、比例處理與空間配對 |
| A-M03 K=2 | 較簡潔組成對照 | 抽樣尾端較弱 | 相同比例、資格、空間配對敏感度 |
| A/B-M04 K=3 | 位置及碰撞差 | 第三群穩定性與尺度 | 相同敏感度，保留三群原標籤比較 |
| M03 高 K | 高解析度壓力測試 | 小群及 233 筆歷史未映射 | 群級、逐里及實際可匹配分母檢查 |
| 必要額外診斷 | 評估路口主導 | 新增特徵／Pipeline 超出本次範圍 | 待 Unit 4.5 額外明確授權 |

### 表六　最終狀態

| 狀態 | 結果 |
| --- | --- |
| Unit 4.3 學生審查 | 已接受技術報告 |
| 方案 C 學生決策 | 已採用 |
| 新版研究架構 | 版本 2.0 已交付，RQ7 暫定 |
| 教授及全體組員核准 | 尚待確認 |
| Unit 4.4 執行授權 | True |
| Unit 4.4 技術完成 | 是，Mode A 本地 |
| Unit 4.4 人工審查 | 待確認 |
| Research Finding 01 | 維持既有已核准內容 |
| Research Finding 02 | 草案，Pending student review |
| 群組命名 | 暫定 |
| 最終 K | 尚未決定 |
| 最終 Pipeline | 尚未決定 |
| Track B 規劃 | 已交付 |
| Track B 實際分析 | 未執行 |
| Unit 4.5 技術準備 | 具備 |
| Unit 4.5 執行授權 | False |
| Full Mode B reproduction | 本次未驗證 |
| Git Commit | 未由 Codex 執行 |
| Git Push | 未由 Codex 執行 |

## 描述規則與歷史對齊限制

群名為本次研究輔助提案。若位置區塊占共同 BSS 至少 60% 且路口偏離全市至少 5 個百分點，使用路口方向。其餘主要候選在不同區塊內選最多兩項原始偏離至少 2 個百分點、至少 0.35 個全市 SD、且原重抽樣 P5–P95 與全市方向一致的特徵。規則協助提出可審查名稱，不作最終模型選擇門檻。高 K 候選使用中性 ID。

高 K 原抽樣的未映射列全部保留在本次驗證計數。單群輪廓僅用該群可映射的次數，群對方向僅用兩群同時有可映射成員的次數。所有 456 里正式原標籤及逐里主分母維持完整。

| 模型 | 既有固定抽樣未映射列 | 本次處理 |
| --- | --- | --- |
| B-M03-K6 | 58 | 保留原紀錄，群對採共同可比較抽樣，逐里以納入次數為主分母 |
| B-M03-K8 | 104 | 保留原紀錄，群對採共同可比較抽樣，逐里以納入次數為主分母 |
| A-M03-K8 | 71 | 保留原紀錄，群對採共同可比較抽樣，逐里以納入次數為主分母 |

## 驗收逐項核對

| # | 條件 | 本地檢核 | 證據 |
| --- | --- | --- | --- |
| 1 | 方案 C 學生決策正確登錄。 | 通過 | §5 |
| 2 | 新版研究架構及章節安排完整。 | 通過 | §6 |
| 3 | 原研究架構歷史保留。 | 通過 | §7 |
| 4 | Track 與 Route 定義未混淆。 | 通過 | §6 |
| 5 | 研究題目建議及核准限制正確。 | 通過 | §9 |
| 6 | Unit 4.4 授權驗證通過。 | 通過 | §10 |
| 7 | 未授權單元負向測試正確。 | 通過 | §10 |
| 8 | Chapter 2–3 固定版本一致。 | 通過 | §11 |
| 9 | Unit 4.1–4.3 固定成果一致。 | 通過 | §11 |
| 10 | 十組 Reference Model 正確核對。 | 通過 | §12 |
| 11 | 十組候選基本輪廓完成。 | 通過 | §13 |
| 12 | 七組主要及必要比較候選深入分析完成。 | 通過 | §22 |
| 13 | 原始比例摘要正確。 | 通過 | §14 |
| 14 | 事故分子分母加總正確。 | 通過 | §16 |
| 15 | 等里與事故加權比例區分清楚。 | 通過 | §16 |
| 16 | 平滑比例及群中心反轉換正確。 | 通過 | §18 |
| 17 | 群組差異及百分點計算正確。 | 通過 | §19 |
| 18 | 群組內部分布完整。 | 通過 | §20 |
| 19 | 研究區塊變異拆解正確。 | 通過 | §21 |
| 20 | M03 K=3 多面向解讀完整。 | 通過 | §22 |
| 21 | M04 K=2 路口主導問題完整呈現。 | 通過 | §23 |
| 22 | 群組輪廓穩定性正確。 | 通過 | §30 |
| 23 | 逐里可靠性資料正確。 | 通過 | §31 |
| 24 | 低分母及小群組診斷完整。 | 通過 | §32 |
| 25 | 固定地理圖資連接完整。 | 通過 | §33 |
| 26 | 七組主要地圖完成。 | 通過 | §34 |
| 27 | 行政區群組分布正確。 | 通過 | §35 |
| 28 | 群組空間結構描述正確。 | 通過 | §36 |
| 29 | 名目群組未被當成連續數值。 | 通過 | §36 |
| 30 | Ward 輪廓比較正確。 | 通過 | §39 |
| 31 | 暫定群組命名具實際證據。 | 通過 | §40 |
| 32 | 命名未使用尚未分析的都市環境或事故負擔。 | 通過 | §41 |
| 33 | 候選模型研究解釋性完整。 | 通過 | §45 |
| 34 | Research Finding 02 草案具有足夠證據，或明確說明不宜建立的原因。 | 通過 | §47 |
| 35 | Track B 研究規劃完成。 | 通過 | §51 |
| 36 | Track B 尚未執行。 | 通過 | §58 |
| 37 | 2024-only 解讀與決策隔離正確。 | 通過 | §50 |
| 38 | Route B 決策在 Route A 解讀前固定。 | 通過 | §50 |
| 39 | 未執行 2025 群組指派。 | 通過 | §69 |
| 40 | 未重新擬合正式模型。 | 通過 | §64 |
| 41 | 未提前選定最終 K 或 Pipeline。 | 通過 | §72 |
| 42 | 所有統計圖及地圖使用實際資料。 | 通過 | §59 |
| 43 | Notebook 從乾淨 kernel 完整執行。 | 通過 | §64 |
| 44 | 獨立數值及地理連接驗證通過。 | 通過 | §62 |
| 45 | 正式成果可機器讀取。 | 通過 | §60 |
| 46 | PROJECT.md 正確更新。 | 通過 | §65 |
| 47 | 既有正式成果受保護。 | 通過 | §66 |
| 48 | 未執行 Git 寫入。 | 通過 | §67 |
| 49 | Unit 4.5 Handoff 完整。 | 通過 | §71 |
| 50 | 具備進入下一單元的技術條件，等待學生授權。 | 通過 | §72 |

## 交付檔案、大小與 SHA-256

| 檔案 | 位元組 | SHA-256 |
| --- | --- | --- |
| [01-cluster-size-and-low-denominator.png](../finding/assets/taipei_cluster_profiling_interpretation/01-cluster-size-and-low-denominator.png) | 158,791 | `b8ac0e7adea5529834337fff7611bed7ce853b25ad8c4c604a364d47814b0db5` |
| [02-raw-profiles-and-city-contrasts.png](../finding/assets/taipei_cluster_profiling_interpretation/02-raw-profiles-and-city-contrasts.png) | 313,085 | `67dd8416a4595e9e4512e019342e83939152027528c4edea70d15cd47281d6b0` |
| [03-a-m03-k3-feature-distributions.png](../finding/assets/taipei_cluster_profiling_interpretation/03-a-m03-k3-feature-distributions.png) | 169,738 | `6ffdc6e9a5c3826acaab46835e36128fb48e054462798e5bde9e7c5176843af7` |
| [03-a-m04-k2-feature-distributions.png](../finding/assets/taipei_cluster_profiling_interpretation/03-a-m04-k2-feature-distributions.png) | 159,327 | `cb8842a89e66d4bc87570464be5810b37e0483d8b814ba3bacf856ae55847cab` |
| [03-b-m04-k2-feature-distributions.png](../finding/assets/taipei_cluster_profiling_interpretation/03-b-m04-k2-feature-distributions.png) | 169,811 | `8d2c2d2b7f617c820c41e6ca19db8aab0ef498521ac31e844f74342c19ea5868` |
| [04-feature-blocks.png](../finding/assets/taipei_cluster_profiling_interpretation/04-feature-blocks.png) | 113,221 | `77d314a7d33ba5cb4cda79f8bf6cfd9483691065476d8c3d4d4c1477216d9b73` |
| [05-profile-resampling.png](../finding/assets/taipei_cluster_profiling_interpretation/05-profile-resampling.png) | 206,365 | `8b221ed5ee113d15b3c9affb31745f5b051e44e4321a918330f3806d582ea7cd` |
| [06-route-a-cluster-maps.png](../finding/assets/taipei_cluster_profiling_interpretation/06-route-a-cluster-maps.png) | 673,286 | `04204da11f5a04a95b25cd9bb4a91a031a9ea85c8bd7ab49a6d4d995946b7b4c` |
| [06-route-b-cluster-maps.png](../finding/assets/taipei_cluster_profiling_interpretation/06-route-b-cluster-maps.png) | 517,884 | `c6091cf67b3f204c9e18491a0abe259317762e6e293d4b594ebd47276299ed79` |
| [07-district-cluster-distribution.png](../finding/assets/taipei_cluster_profiling_interpretation/07-district-cluster-distribution.png) | 265,099 | `3c1c4dff9223ba2e6a59d0a14cbcdd5676c4ecac945ee3b86fd2ab6b235aa35b` |
| [08-village-reliability-maps.png](../finding/assets/taipei_cluster_profiling_interpretation/08-village-reliability-maps.png) | 974,974 | `af1d29e5149059a87baa451a69dd6738153b7352b5bc84eaa9cdd2c835c615fd` |
| [09-aligned-ward-profiles.png](../finding/assets/taipei_cluster_profiling_interpretation/09-aligned-ward-profiles.png) | 313,268 | `02f50f2a7b945613048e75f671c0e9e97c89a927bac58bcf736c8b53acbbc131` |
| [10-ward-comparison-maps.png](../finding/assets/taipei_cluster_profiling_interpretation/10-ward-comparison-maps.png) | 561,442 | `53f639e8d6c7495bb0e395a9dcd2d864115256a4541348107fff601630fc7e23` |
| [11-interpretability-diagnostics.png](../finding/assets/taipei_cluster_profiling_interpretation/11-interpretability-diagnostics.png) | 220,973 | `0b0595bdd795b7400d53994b4862c68556463eb3caf4ee9f51618dba55425fc7` |
| [candidate_interpretation_summary.json](../finding/assets/taipei_cluster_profiling_interpretation/candidate_interpretation_summary.json) | 20,641 | `9bfb71a85941f2b6ceefe3db59b4c7c9d57874296bf86022af37b98aa42d4a07` |
| [cluster_block_diagnostics.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_block_diagnostics.json) | 9,528 | `c648cf373da1a85d0cd571ba2e6bc56d6708e850ee72cd1be726ccc5ba4cbc38` |
| [cluster_feature_contrasts.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_feature_contrasts.json) | 143,358 | `043362114251dbc35789bbee0a59f1db47d9a1e215d6b040d848681946f8361e` |
| [cluster_geographic_distribution.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_geographic_distribution.json) | 449,344 | `bd3754d1ca05ff8fd79dde8b9aeaaa67632ae17095c5b7d2c4ec4b9e67c750b7` |
| [cluster_naming_proposals.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_naming_proposals.json) | 47,977 | `948689d646dbb2164771e91973fe9e0bf4d99fea1a83b6218e77e35031fdfa8b` |
| [cluster_profile_registry.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_registry.json) | 98,003 | `35bfc11e86a5723618a75d20ad4554fa0f25d5ffab473501e0f370c26816f8cd` |
| [cluster_profile_stability.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_stability.json) | 1,019,281 | `ee4f12a2c0685a6465c4e98d4cfe04b846ab9de4e6d2ae895457dc665aa66c88` |
| [cluster_profile_tables.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_tables.json) | 259,055 | `0fe181933160c47a8ca86c6ba7741d04fbe3397a107b0e2c98d53d0df6dc2e3e` |
| [cluster_profiling_reproducibility.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_profiling_reproducibility.json) | 25,883 | `5e52aa5f15afc5004e71e4a0bc789360327275abe7dda699f00c3fcd921acd08` |
| [cluster_village_profiles.csv.gz](../finding/assets/taipei_cluster_profiling_interpretation/cluster_village_profiles.csv.gz) | 1,611,274 | `a9bafa389ec1802ca9442a2659e8a05bb52aac15ed15c038c0783bb0438900f2` |
| [cluster_village_reliability.json](../finding/assets/taipei_cluster_profiling_interpretation/cluster_village_reliability.json) | 200,311 | `5db5a4733df3019883ac004f6e1bbe34e76c55f28ed6e9381577ac28e57e3489` |
| [clustering_analysis_protocol_approved_v1_0_4_4.json](../finding/assets/taipei_cluster_profiling_interpretation/clustering_analysis_protocol_approved_v1_0_4_4.json) | 2,619 | `2ea38f4de144627f6db4c80b0a00621d97ecff89d0ff046161f474fe92867942` |
| [execution_readiness.json](../finding/assets/taipei_cluster_profiling_interpretation/execution_readiness.json) | 21,608 | `efb8b25d29d837922b5789c1347dab3b9afc7570f0bfefb49243e0fab66533a3` |
| [profile_run_summary.json](../finding/assets/taipei_cluster_profiling_interpretation/profile_run_summary.json) | 1,312 | `79a6a74231f479dae86254ca44080c8fba6659c62f2f94210f30500891727751` |
| [research_finding_02_candidate.json](../finding/assets/taipei_cluster_profiling_interpretation/research_finding_02_candidate.json) | 3,897 | `ca740f6d2d94f5f1ba9b0b2e41877baaee8ecbed503d232934d32063f89eb3b9` |
| [research_framework_revision_v2.json](../finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.json) | 4,124 | `dab3d2b69b5c65f7e8492773e2a727eb22cca017d5a22fdaffe285eff6938d0d` |
| [research_framework_revision_v2.md](../finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md) | 3,193 | `135bf1c28da6f9353294535181ea9a0849e9fe07fa386b450b51d0cdc18c0528` |
| [route_b_2024_interpretation_record.json](../finding/assets/taipei_cluster_profiling_interpretation/route_b_2024_interpretation_record.json) | 186,766 | `c0c01dfd2fd34bd2c4f938a7e7d095c717ad8c35da2834046e265cab580fc6cc` |
| [track_b_research_plan.json](../finding/assets/taipei_cluster_profiling_interpretation/track_b_research_plan.json) | 3,003 | `057075519c877779d0c3da7a4bc24358a28d55a8d9a5b0909cb4b388e647e58b` |
| [unit44_student_approval.json](../finding/assets/taipei_cluster_profiling_interpretation/unit44_student_approval.json) | 932 | `b08848be2f67234ac738cbf15c2416a44b802ea313ab9e15dc180d4719928591` |
| [unit45_handoff.json](../finding/assets/taipei_cluster_profiling_interpretation/unit45_handoff.json) | 28,557 | `2165fd992a2be1b5f38e830c1b3de1b54b20d8fc37161100298dde2396022c06` |
| [ward_profile_comparison.json](../finding/assets/taipei_cluster_profiling_interpretation/ward_profile_comparison.json) | 571,864 | `0ed42f8289f9141b5ff42f2afed9b57a85818f505dbe5a3d70101265e628f5d6` |
| [taipei_cluster_profiling_interpretation.ipynb](../finding/taipei_cluster_profiling_interpretation.ipynb) | 6,622,018 | `5e2ecdd37e8403c6e39e1d919dea355e342b95be4acb41ec7b0a9452a7189af2` |
| [taipei_cluster_profiling_interpretation_plots.py](../finding/taipei_cluster_profiling_interpretation_plots.py) | 14,102 | `489a4c918cefaca18ef80a4150ef5da8ea089e52fde46f5890afaf4e6ab4f4b3` |
| [taipei_cluster_profiling_interpretation_support.py](../finding/taipei_cluster_profiling_interpretation_support.py) | 29,257 | `87ed8fd81ca0feb62839ee17df0569413b3db3f4e207cb669988650f59c4e128` |
| [taipei_cluster_profiling_research_revision.py](../finding/taipei_cluster_profiling_research_revision.py) | 3,372 | `5330648dc175966d315f09af0ff6a1ba6429959c7faca7d7e45b7eba25efbb3a` |
| [validate_taipei_profiling_execution.py](../finding/validate_taipei_profiling_execution.py) | 23,200 | `67adb895057846ab42f51eaac915f0be60e76380890d5063b3a38e3b54890d5b` |
| [verify_taipei_cluster_profiling.py](../finding/verify_taipei_cluster_profiling.py) | 21,024 | `d5890ac478910c81e094fdc728416e504498d5d3fe808961d3802d98641fa2b5` |

學生審閱後可使用提交訊息 `Profile Taipei accident clusters and document scheme C for Unit 4.4`。
