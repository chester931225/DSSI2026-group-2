# Unit 4.7 — Final Cluster Selection & Delivery Completion Report

2026-11-30；繁體中文。Mode A。

**結果：Chapter4最終選模證據與待核准交付技術完成。建議A-M03-K3主要、A-M04-K2路口導向對照；維持原B-M04-K2年度優先。低分離、方法敏感及有限年度成員穩健性完整保留。最終模型／名稱／Finding02、03未獲人工核准。**

52項本地技術／範圍條件通過；不是自然群存在或研究假說被證實。零模型擬合、無B/C數值分析、無Git寫入，停止Chapter4 Final Review。


## A. Execution Context


### 1. 本單元執行摘要。

完成Chapter4既有證據整合及待人工核准的最終建議，主要A-M03-K3、路口對照A-M04-K2；原2024-only B-M04-K2優先與兩比較維持。交付456里Pooled、1368列年度、五模型契約、Findings02／03草案、Chapter5契約與Final Review。零fit、無外部數值分析。


### 2. 教師規範及 skills。

讀取AGENTS、PROJECT、FINDING-RULES、README、stat-analysis／data-preparation／maintain-project-context與統計Notebook範本；無另有適用GIS／clustering skill。正式.ipynb沿教師範本，JSON只作機器契約，Markdown報告不取代Notebook。既有.venv／DSSI Urban Crash／Microsoft JhengHei，未安裝或改套件，不產生HTML。


### 3. 團隊分工及實際貢獻。

預定Primary Owner詹明翰（DA）、Collaborator謝子詮（DE）、Reviewer曾翊涵（PM）；共同作者三人保留。Codex實際協助程式、證據整合、繪圖、契約及驗證；沒有新成員人工工作／審查證據，仍待確認，不用職務或Git作者推定。


### 4. Git 起始狀態。

起始main，HEAD及cached origin/main=0bf430a23c8275a091fe1660a8d941bf660045af，PROJECT既有修改、4.6原60未追蹤成果、暫存區空；不是乾淨工作區。沒有新提交或推送假設，無fetch，即時遠端未核對。


### 5. Unit 4.7 學生授權。

學生本次接受4.6有限年度成員穩健性的技術結果、維持方案C及Ward限制，授權4.7整合、建議與待核准交付。未授權任何模型fit、Chapter5–7或正式採用Finding02／03。


### 6. 執行閘門及負向測試。

Protocol1.0-4.7及unit47_student_approval保存；technical_ready／protocol_approved／chapter4_execution_authorized皆True、authorized_unit4.7。五負向測試拒絕缺授權、指紋不符、5.1、Chapter6及未最終核准模型的外部比較。技術執行授權與最終人工核准分開。


### 7. 固定輸入版本。

312項正式必要來源逐檔hash一致：沿前序296項，依4.1／4.2原完成報告明列hash補核16張既有圖，非以本次觀測hash取代expected。五項Chapter2既有validator通過；80候選矩陣原Registry及CSV未改、未重跑Chapter3。4.6明示的bytes與2024 canonical值全部保持；PROJECT可變歷史hash仍在原manifest，未覆寫。


### 8. 歷史 Ward 證據限制。

fixed歷史未映射233、全家族2853；A-M03-K3 Ward_sub697與B-M04-K3 Ward_sub348等受影響對齊後輪廓／Jaccard／一致率停用。另用相同原ID／共同樣本核驗1510個init1／init50／fixed／Ward_full原標籤ARI/NMI；不引用未核驗Ward_sub原指標，不把其限制擴大否定完整樣本Ward。


## B. Final Model Selection


### 9. Chapter 4 證據索引。

chapter4_evidence_inventory索引312來源：Unit／目的／路徑／expected SHA／實際單元模型範圍／適用性／數值引用／限制與使用資格。candidate_model_evidence含十候選實際數值；4.3／4.4舊圖可留歷史但不作本次數字選模證據，以避免混入歷史受影響摘要。


### 10. 研究定位。

Period-specific Descriptive Accident Typology：特定2024–2025觀測期間事故組成的資訊壓縮。不是自然離散類型、永久里型態、個人風險或因果；可作後續條件於此分類的環境差異描述，與TrackB連續直接關聯相容。


### 11. 全部候選模型比較。

十短名單逐模型比較見表一；七主要／必要比較與三高K歷史定位清楚。不建立任意加權總分；不跨特徵空間用最高native Silhouette絕對排名；不讀B/C數值選模。


### 12. 內部品質。

A-M03-K3 silhouette0.124116、A-M03-K2為0.125136、A-M04-K2為0.199143。主模型CH／DB／群大小／負silhouette與群內分布見機器檔。低分離是實質限制，K3不是內部最佳或唯一自然群數。


### 13. 初始化及重抽樣穩定性。

A-M03-K3 init1／init50／fixed原標籤ARI中位約0.908367／0.955602／0.890092，fixed P5=0.802778；A-M04-K2 fixed0.935024，B-M04-K2 fixed0.978126。這些是同年擾動，非母體CI或年度穩定保證。


### 14. 跨演算法比較。

完整樣本Ward ARI：A-M03-K3=0.320911、A-M04-K2=0.376098；十候選原樣本比較另在證據表，逐里一致有限。原標籤及同樣本已獨立核驗，未重建Ward；受影響Ward子樣本對齊摘要維持停用。


### 15. 群組研究解釋性。

主三群原始特徵組合見表三；時間／位置／碰撞BSS約30.03%／9.01%／60.96%。主要差異不是三區塊平均，也不是特徵因果重要性。全市等里基準、群間pp、分布重疊與原始比例完整保留。


### 16. 方法敏感度。

主模型Raw0.902524、EB0.782609、S1full0.860875、A20.852723、strict0.837947、leave-out0.727413；weight0.218116、M100.116441、M010.270046反證。20/23指定比較完整保留三組雙方向，不是規格獨立或普遍成功機率。


### 17. 跨年度證據。

三B模型年度結果見表四，M04K2 ARI0.200337、NMI0.139554、直接一致72.527%、125轉組。A路線同Pipeline/K年度均明列not_evaluated_same_pipeline_and_k，不使用不同B模型數值填補。


### 18. 最終主要模型建議。

建議A-M03-K3為主要多面向描述模型；161／132／163里、有不同時間／碰撞輪廓與一定指定方法支持。不是正式人工採用；若研究要求明確自然離散或長期成員穩定，現有證據不足，替代是連續A描述與TrackB。九項理由與反證另列。



| 問題 | 選模理由 | 反對／限制 |
| --- | --- | --- |
| 為什麼A1而非A2？ | A1保留時間／位置／碰撞八項組成；不把多人受傷當嚴重程度或與Dataset C負擔重疊。A2作既有敏感度而非結果導向選擇。 | A2可有實質訊息，並非證明A1唯一正確；主模型A2 ARI約0.853。 |
| 為什麼平滑？ | 各里有效分母不同，既有block-compatible先驗弱化小樣本極端比例；同時保留raw、weighted、smooth。 | 平滑引入假設，Raw ARI約0.903、EB約0.783，不能把全部差異只歸平滑，Scaler也不同。 |
| 為什麼StandardScaler？ | 八項比例變異不同；標準化讓低變異特徵有可辨識影響。標準化空間三區塊BSS分別約30.03%、9.01%、60.96%。 | 標準化是研究選擇；M10無標準化ARI約0.116、M01約0.270，尺度改變分類；非尺度不變的自然群。 |
| 為什麼特徵等權而非區塊等權？ | 主要研究以八組事故資訊的綜合輪廓為目標；單一位置欄不獲相當於一整區塊的權重，M04路口導向留作對照。 | 特徵等權使4時間、3碰撞欄位多於1位置欄；並非規範上優於區塊等權，M03/M04 K3 ARI約0.218。 |
| 為什麼K3而非K2？ | 161/132/163里三群保留側撞／深夜、追撞／路口及追撞／週末的不同組合，補充K2摘要；K2保留為必要比較。 | Silhouette K3約0.124116，K2約0.125136，未改善明顯分離；增加解釋細節不證明K3唯一最佳。 |
| 為什麼不選較高K？ | 主要目的為簡潔可解釋的分類；高K fixed抽樣ARI較低，且歷史映射與小群診斷限制更多，維持補充。 | 高K仍可能描述局部異質性；未宣告所有高K無用或重新搜尋K。 |
| 為什麼保留低Silhouette？ | 定位是特定期間描述性的資訊壓縮，而非離散自然群辨識；0.124與群界重疊必須揭露。 | 若研究目標要求明顯自然分離或穩定個別分類，該模型不足；以連續特徵的Track B補充。 |
| 為什麼可交接Chapter5？ | 先固定事故資訊的建構與標籤，後比較B/C，可提出條件於此分類的描述性群間差異；全456里及可靠性旗標保存。 | 需人工核准及5.1設計，不將條件群差當自然類型或因果；外部結果不得反向調模型。 |
| 向教授揭露什麼？ | 低分離、重疊、尺度權重敏感、Ward full ARI約0.321、受影響Ward_sub摘要停用、A-M03-K3缺同Pipeline/K年度驗證、資料與Mode B限制。 | 原始比例及多數指定方法方向支持有條件的描述性分類，不應只列弱點也不應省略反證。 |



### 19. 最終對照模型建議。

A-M04-K2作路口導向對照，177／279里，路口等里約49.56%／68.47%、共同未加權Location BSS約74.9%；部分S1與門檻較穩定，但A2／strict／權重／去位置敏感。較高native評分不取代多面向目的。


### 20. Route B 年度模型定位。

B-M04-K2為原2024凍結優先；B-M04-K3、B-M03-K2仍必要比較。原決策bytes487c25…及canonical cfe24b…未改。年度研究揭露同年重抽樣與跨年成員、動態與固定成員輪廓的差別，無新fit或事後改序。


### 21. 其他候選不優先採用的原因。

A-M03-K2較簡潔但合併部分K3輪廓，內部差異不足唯一裁決；A-M04-K3仍受位置／權重及方法影響；高K抽樣穩定較弱、映射／小群限制較多。保留歷史與比較，不因非優先而刪除或宣告無研究價值。


### 22. 最終模型限制。

低Silhouette、群界重疊、尺度／權重／演算法依賴、低分母及不完整事故觀測、缺官方事故ID、固定歷史幾何、戶籍非暴露、快照時點等限制保持。RouteA同模型時間未評估，RouteB年度成員敏感，不作自然型態或因果宣稱。


## C. Final Model Delivery


### 23. 凍結模型 Registry。

五個建議交付模型Registry含模型角色、period／S0／A1順序、資格／456 fit IDs、原先驗／Scaler／權重、K、center／labels／config、矩陣／參數／來源SHA與model content指紋。全部pending_student_approval。



| Model | Role | Matrix fingerprint | Parameter fingerprint | Model fingerprint |
| --- | --- | --- | --- | --- |
| A-M03-K3 | primary_descriptive | 21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589 | 669961ee657d6d217767825473449ebf3d1dbc7b9ed4ebd7a9e51932ba0ab7f1 | 7939b174034c488e651596a772f1a0fa811b8482543f0846403536cfb2a55a3d |
| A-M04-K2 | location_comparison | 7163eb212012cf4e55c02a00d742ef0df7c976136544f1344eba14a9ef42e5c5 | 21f0d54d0a88adbf52934d1df15191e7777384618e2a082f95fc9e02eb6076d3 | afd07b8b11be16ff61bed3b99cba8684946f83b80ee232e6b6bece38be5b5ed8 |
| B-M04-K2 | temporal_priority | 8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce | 6b59a6b16847c28187e6f8f14a938f1cc48a549926868c34d32673ee6a5dcef9 | f6259ef70904e66cbf46811d73768f6d664a54029d2003256f22e3d3e1f83c04 |
| B-M04-K3 | temporal_comparison | 8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce | 6b59a6b16847c28187e6f8f14a938f1cc48a549926868c34d32673ee6a5dcef9 | 9ca375d9a34f8e39d3f223cc975b77fbf1acfa591028e3fb1b0541965443c100 |
| B-M03-K2 | temporal_comparison | 423c344c5f541e6d841d73a9d9b200ca59a944200331407f9acf253e8578b8b8 | 29d7cf0a9129e175ae23e5bcd1fd50f8fd9bdd98e3ae4e8314d9a50f35ad7f03 | b49981a304c07c787c5fb73813bfce401819e00b9c4f06117d2b14514603ebc3 |



### 24. 固定模型及前處理參數。

原Unit4.2模型及Unit3.5／3.6前處理直接重用；獨立分子分母→平滑→固定Scaler→原sqrt權重→最近中心完全重現2024／Pooled原labels與inertia；五center／labels與原檔逐值核對。0 fit。


### 25. Pooled 群組資料。

final_pooled_cluster_assignments.csv為456里×185欄、一里一列，含主／對照原ID／暫名、資格、分母、silhouette／margin／fixed穩定性、逐家族方法診斷及56項A來源品質。不混入B/C數值。


### 26. 年度群組資料。

final_temporal_cluster_assignments.csv.gz共1368列，三模型×456里，原2024／2025標籤、有效資格、原ID轉移、距離／margin及品質旗標由4.6原表保留。2025有效1365、三個公館里NA，未補零。


### 27. 原始群組標籤。

原群數字／label順序未改，沒有群合併或重新命名數字；Pooled兩模型群0不表示同型態。年度label直接比原2024語意，不Hungarian對齊。


### 28. 群組命名候選。

候選名稱與原4.4契約／實際原始比例一致，中文及英文見表三；M04群0低路口、群1高路口。名稱有數字支持、重疊與方法反證，僅為proposed／pending，不含住宅／商業／高齡／風險或負擔名稱。


### 29. 三群事故輪廓。

三群原始八比例、mean／median／IQR／P5／P95、分子分母總和、weighted／smooth／inverse center在JSON完整保留；表三列命名關鍵證據，另附40列主／對照八特徵完整摘要。



| Model | Original label | N | 特徵 | 等里% | Median% | IQR pp | P5% | P95% | 事故分母加權% | 平滑% | 反轉換中心% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-M03-K3 | 0 | 161 | 早尖峰 | 17.095 | 16.216 | 6.566 | 8.974 | 27.536 | 16.515 | 16.638 | 16.638 |
| A-M03-K3 | 0 | 161 | 晚尖峰 | 16.014 | 15.854 | 5.987 | 7.576 | 25.384 | 16.598 | 15.954 | 15.954 |
| A-M03-K3 | 0 | 161 | 深夜 | 6.160 | 6.173 | 3.791 | 0.000 | 11.377 | 6.678 | 6.747 | 6.747 |
| A-M03-K3 | 0 | 161 | 週末 | 19.760 | 20.000 | 6.511 | 11.765 | 28.409 | 19.520 | 19.961 | 19.961 |
| A-M03-K3 | 0 | 161 | 路口附近 | 65.289 | 66.667 | 12.071 | 50.000 | 78.333 | 64.806 | 64.851 | 64.851 |
| A-M03-K3 | 0 | 161 | 追撞 | 11.426 | 11.940 | 7.094 | 1.923 | 20.000 | 12.869 | 12.401 | 12.401 |
| A-M03-K3 | 0 | 161 | 側撞 | 26.274 | 26.257 | 9.430 | 14.516 | 38.298 | 26.226 | 24.708 | 24.708 |
| A-M03-K3 | 0 | 161 | 人車碰撞代理 | 9.343 | 8.642 | 5.896 | 2.597 | 18.182 | 8.346 | 8.958 | 8.958 |
| A-M03-K3 | 1 | 132 | 早尖峰 | 14.150 | 14.416 | 6.305 | 4.619 | 22.984 | 14.635 | 14.402 | 14.402 |
| A-M03-K3 | 1 | 132 | 晚尖峰 | 14.740 | 14.800 | 5.930 | 6.112 | 24.000 | 15.272 | 14.966 | 14.966 |
| A-M03-K3 | 1 | 132 | 深夜 | 10.064 | 9.788 | 5.217 | 3.226 | 16.014 | 10.287 | 9.996 | 9.996 |
| A-M03-K3 | 1 | 132 | 週末 | 21.811 | 21.544 | 5.971 | 14.982 | 30.802 | 22.014 | 21.937 | 21.937 |
| A-M03-K3 | 1 | 132 | 路口附近 | 53.904 | 55.941 | 14.400 | 34.319 | 70.110 | 54.938 | 55.335 | 55.335 |
| A-M03-K3 | 1 | 132 | 追撞 | 18.949 | 18.220 | 6.865 | 11.395 | 28.543 | 19.280 | 18.202 | 18.202 |
| A-M03-K3 | 1 | 132 | 側撞 | 14.845 | 15.109 | 6.668 | 6.539 | 23.969 | 16.218 | 16.181 | 16.181 |
| A-M03-K3 | 1 | 132 | 人車碰撞代理 | 6.806 | 6.561 | 4.181 | 0.458 | 11.859 | 6.814 | 7.295 | 7.295 |
| A-M03-K3 | 2 | 163 | 早尖峰 | 13.465 | 13.115 | 7.335 | 5.026 | 22.567 | 13.308 | 13.758 | 13.758 |
| A-M03-K3 | 2 | 163 | 晚尖峰 | 12.288 | 12.258 | 6.049 | 4.092 | 19.961 | 12.709 | 12.888 | 12.888 |
| A-M03-K3 | 2 | 163 | 深夜 | 10.834 | 9.836 | 6.969 | 3.237 | 21.417 | 11.382 | 10.562 | 10.562 |
| A-M03-K3 | 2 | 163 | 週末 | 25.981 | 25.833 | 7.087 | 17.099 | 36.825 | 25.263 | 25.500 | 25.500 |
| A-M03-K3 | 2 | 163 | 路口附近 | 62.879 | 64.286 | 12.723 | 41.952 | 79.490 | 64.201 | 62.766 | 62.766 |
| A-M03-K3 | 2 | 163 | 追撞 | 8.459 | 8.929 | 5.655 | 0.000 | 14.993 | 9.519 | 10.328 | 10.328 |
| A-M03-K3 | 2 | 163 | 側撞 | 15.560 | 14.706 | 7.986 | 3.932 | 28.356 | 16.273 | 16.873 | 16.873 |
| A-M03-K3 | 2 | 163 | 人車碰撞代理 | 13.487 | 12.500 | 7.390 | 5.721 | 24.949 | 12.686 | 12.110 | 12.110 |
| A-M04-K2 | 0 | 177 | 早尖峰 | 15.602 | 15.534 | 7.237 | 7.073 | 25.505 | 15.669 | 15.567 | 15.567 |
| A-M04-K2 | 0 | 177 | 晚尖峰 | 14.166 | 14.286 | 7.461 | 3.608 | 24.120 | 15.648 | 14.647 | 14.647 |
| A-M04-K2 | 0 | 177 | 深夜 | 8.698 | 8.421 | 5.093 | 0.000 | 16.006 | 9.213 | 8.887 | 8.887 |
| A-M04-K2 | 0 | 177 | 週末 | 22.705 | 21.622 | 7.422 | 14.992 | 34.331 | 21.849 | 22.673 | 22.673 |
| A-M04-K2 | 0 | 177 | 路口附近 | 49.561 | 52.632 | 12.077 | 29.615 | 60.310 | 51.756 | 51.918 | 51.918 |
| A-M04-K2 | 0 | 177 | 追撞 | 14.923 | 14.815 | 8.546 | 0.000 | 27.799 | 17.096 | 15.295 | 15.295 |
| A-M04-K2 | 0 | 177 | 側撞 | 16.306 | 15.854 | 9.005 | 3.767 | 28.788 | 17.601 | 17.403 | 17.403 |
| A-M04-K2 | 0 | 177 | 人車碰撞代理 | 9.303 | 8.500 | 6.486 | 1.881 | 20.407 | 8.121 | 9.066 | 9.066 |
| A-M04-K2 | 1 | 279 | 早尖峰 | 14.528 | 14.433 | 6.788 | 6.667 | 24.049 | 14.392 | 14.577 | 14.577 |
| A-M04-K2 | 1 | 279 | 晚尖峰 | 14.407 | 14.474 | 6.128 | 6.812 | 21.605 | 14.612 | 14.525 | 14.525 |
| A-M04-K2 | 1 | 279 | 深夜 | 9.127 | 8.571 | 5.694 | 2.278 | 17.545 | 9.376 | 9.155 | 9.155 |
| A-M04-K2 | 1 | 279 | 週末 | 22.497 | 22.368 | 7.453 | 13.316 | 32.504 | 22.105 | 22.412 | 22.412 |
| A-M04-K2 | 1 | 279 | 路口附近 | 68.473 | 68.085 | 9.013 | 59.626 | 79.601 | 67.846 | 67.335 | 67.335 |
| A-M04-K2 | 1 | 279 | 追撞 | 11.033 | 10.606 | 7.691 | 1.909 | 21.508 | 12.407 | 12.099 | 12.099 |
| A-M04-K2 | 1 | 279 | 側撞 | 20.931 | 20.000 | 12.357 | 8.833 | 35.412 | 21.411 | 20.730 | 20.730 |
| A-M04-K2 | 1 | 279 | 人車碰撞代理 | 10.590 | 9.589 | 6.591 | 3.448 | 21.053 | 9.508 | 9.944 | 9.944 |



### 30. 對照模型事故輪廓。

對照M04K2的全部八項輪廓亦交付。位置占主要BSS，高低路口差具有描述意義；不稱完整多面向事故類型，反轉換center仍是平滑比例而非觀測或事故加權比例。


### 31. 分類可靠性。

主模型19里negative silhouette、34里fixed穩定性<0.75、53里<0.90、46里margin底十分位、3里最低分母<5、6里<10；旗標可重疊。全456保留，非錯誤分類或真實群歸屬機率。


### 32. 最終分群地圖。

六新整合圖與五固定舊圖共11組、涵蓋10要求類型。新Pooled地圖用固定原label、456里／12區／3826／原面積；原年度與轉移圖引用4.6核hash。沒GIS配對、修復、Snap／Buffer或重下載。


### 33. 跨年度流向及輪廓。

B-M04K2轉移[[122,63],[62,208]]，65.95%／77.04%保留；規模185／270→184／271仍125轉組。動態路口49.156／69.390→48.518／70.272%；固定原成員53.792／66.738%，差20.23→12.95pp。流量互抵及成員重組是描述，不是確定機制。


## D. Research Findings


### 34. Research Finding 01。

Finding01已核准原Notebook、結論、數值、來源hash及核准引用均保護；本次未重新分析或擴張主張。


### 35. Research Finding 02 修訂草案。

新版本Finding02修訂候選整合4.4／4.5／4.6，保留全部舊版本；主張路口導向輪廓有條件可重複辨識，但個別行政里年度分類敏感。pending_student_approval。


### 36. Finding 02 支持證據。

Finding02支持：B-M04K2 fixed抽樣ARI0.978126、2025動態高低差約21.75pp、raw／weighted／smooth高低方向一致，T10及S1與主年度結果接近。不是獨立外部證據，路口本為輸入。


### 37. Finding 02 反對證據。

Finding02反對：125／455轉組、年度ARI0.200337／NMI0.139554、原兩群保留65.95／77.04%、固定成員差收斂、A2／strict／weight／leave-out限制。不能稱里型態長期穩定，未以不同A模型替代年度證據。


### 38. Research Finding 03 候選。

依實際Pooled M03K3證據建立Finding03獨立候選：指定方法下多面向描述分類；不同於Finding02路口／年度主張。證據足供有條件草案，非必須採用，學生可拒絕。pending_student_approval。


### 39. Finding 03 支持證據。

Finding03支持三群規模、raw／smooth／weighted方向、三區塊、fixed抽樣、20/23與leave-out；固定Queen相鄰同群583/1221=47.75%，群規模基準33.48%，屬描述地理補充。


### 40. Finding 03 反對證據。

Finding03反對：silhouette0.124、分布重疊、weight0.218／M100.116、Ward full ARI0.321、受影響Ward_sub摘要禁用、同Pipeline/K年度未評估。不能證明自然三群、方法不變或因果。


### 41. RQ 對應。

RQ1–RQ7沿PROJECT原定義與原識別碼，逐題保存資料／已做／支持／反證／待做／狀態，見表六。RQ5／RQ6歷史非核心／暫緩，RQ7為方案C規劃，未重編或宣稱已分析。


### 42. 已回答與尚未回答的研究問題。

Chapter4主要支持事故組成異質性、描述分類、指定方法及B路線年度成員限制；RQ3的都市環境與負擔、RQ7直接統計關聯仍待Chapter5／6。沒有群環境或負擔結論。


### 43. 研究限制。

技術驗證不解決有限觀測、非自然群、分母／來源與圖資限制；方法規格不是獨立試驗，重抽樣分位數不是母體CI。缺完整ModeB與跨機器重現，原證據ZIP固定hash與來源授權依賴未省略。


### 44. 方案 C 的後續研究意義。

方案C讓TrackA描述分類與TrackB連續關聯互補，不以缺自然群／高年度ARI強行改模。Chapter5與6結果不得回頭選K／權重／center／labels；若有實質修訂須新版與額外學生授權。


## E. Chapter 5 Handoff


### 45. 主要模型外部比較契約。

Chapter5主模型規劃A-M03-K3，固定S0 pooled456里，以village_id一對一接正式Pooled；需要最終人工模型／契約核准及5.1明示後才能比較。現只交付schema與角色。


### 46. 對照模型外部比較契約。

A-M04-K2為固定位置導向對照，與主要模型同一個Pooled期／地理，不將兩模型結果視為獨立樣本。不因對照外部差異更顯著而回頭選模。


### 47. Dataset B 核心及補充欄位。

B1三核心population_density／elderly_ratio／children_ratio；B3道路osm_road_density／osm_major_road_ratio優先；B2五observed_share、號誌／行穿／路寬及MRT2026補充。每欄definition／unit／role／readiness／NA／variants與Registry原值完全相同。


### 48. Dataset C 事故負擔欄位。

C原observed_accident_count、injuries_observed_sum、fatalities_source_observed_sum、fatalities_2_30d_observed_sum、mean_injuries_per_accident及正式密度／R20敏感度契約完整。兩死亡口徑及時間窗限制分開、不相加；非暴露校正風險，不用多人受傷當嚴重度。


### 49. 樣本與品質限制。

保留456主骨架、逐變數有效N／缺失／品質／涵蓋，不全域complete-case排里、不補零，B2品質不影響B1/B3其他欄資格。糖廍正常納入；低可靠性敏感度候選規則待5.1預先決定，不能按外部結果篩選。


### 50. 統計方法規劃。

等里目標優先，組間原單位／百分點差、mean／SD／median／IQR、分布重疊及透明效應量。檢定或加權需要另定estimand；正式方法待5.1，完整里母體下不以iid p值決定實質價值。未執行檢定。


### 51. 空間相依及多重比較規劃。

先定核心五B與C結果家族、全列計畫比較。Holm或探索BH僅候選，確切家族／alpha待5.1；既有鄰接診斷、空間區塊／置換或其他穩健推論亦須核准。名目群ID不作連續Moran I，不假裝iid空間樣本。


### 52. Track A／B 研究隔離。

TrackA比較凍結分類，TrackB直接關聯仍待6.1。禁止以B/C差異或TrackB顯著性回改TrackA規格，亦禁止為顯著結果無限制搜尋模型。


### 53. Chapter 5 尚待決定事項。

仍待九項學生決策：技術成果、兩個Pooled建議、RouteB結論、名稱、Finding02／03、Chapter5契約與5.1授權；後續正式方法／涵蓋／多重比較／空間推論留待5.1，不在本次自行正式核准。


## F. Delivery and Acceptance


### 54. 正式 Notebook。

正式finding/taipei_final_cluster_selection_delivery.ipynb已乾淨DSSI Urban Crash執行8個code cells、11內嵌PNG、0 errors、0fit；模板欄位順序、實際前十筆及所有實用變數摘要保留。Windows Jupyter ACL需沙箱外既有kernel啟動；未裝win32api或其他套件。


### 55. 實際圖表。

六張新增整合圖為流程、十候選多維證據、原始／全市差輪廓、Pooled雙地圖、主模型可靠性、區塊／加權目標；五張既有圖為主模型敏感度、年度流向、動態／固定成員、年度地圖與轉移可靠性。流程示意與統計結果清楚區分。

- [01-evidence-and-handoff-workflow.png](../finding/assets/taipei_final_cluster_selection_delivery/01-evidence-and-handoff-workflow.png)
- [02-candidate-evidence-comparison.png](../finding/assets/taipei_final_cluster_selection_delivery/02-candidate-evidence-comparison.png)
- [03-original-accident-profiles.png](../finding/assets/taipei_final_cluster_selection_delivery/03-original-accident-profiles.png)
- [04-proposed-pooled-cluster-maps.png](../finding/assets/taipei_final_cluster_selection_delivery/04-proposed-pooled-cluster-maps.png)
- [05-primary-reliability-maps.png](../finding/assets/taipei_final_cluster_selection_delivery/05-primary-reliability-maps.png)
- [06-research-blocks-and-weighted-profiles.png](../finding/assets/taipei_final_cluster_selection_delivery/06-research-blocks-and-weighted-profiles.png)
- [03-membership-A-M03-K3.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/03-membership-A-M03-K3.png)
- [04-membership-flows.png](../finding/assets/taipei_cross_year_temporal_stability/04-membership-flows.png)
- [12-location-dynamic-fixed-cohort.png](../finding/assets/taipei_cross_year_temporal_stability/12-location-dynamic-fixed-cohort.png)
- [13-annual-map-B-M04-K2.png](../finding/assets/taipei_cross_year_temporal_stability/13-annual-map-B-M04-K2.png)
- [16-transition-reliability-B-M04-K2.png](../finding/assets/taipei_cross_year_temporal_stability/16-transition-reliability-B-M04-K2.png)


### 56. 機器可讀成果。

正式JSON／CSV／CSV.gz皆可重開，Registry五模型、Pooled456×185及年度1368列、資料schema、Findings／RQ／Chapter5、授權與人工審查狀態、驗證及manifest保存。優先引用前序圖及固定成果，沒有重存80矩陣或圖資。


### 57. 獨立驗證。

獨立程序核對五模型原樣本／特徵／fingerprints／center／labels／轉換／inertia，12群raw分子分母／分布／weighted／smooth／inverse，silhouette／margin／BSS，1510歷史原標籤比較、1368年度原值／轉移、56A品質與方法家族分母、地理／命名／Registry契約及680舊檔。


### 58. Model fit calls。

本單元model fit calls=0。KMeans／Ward／Scaler等fit被阻擋；群中心只讀原檔。Notebook只核對固定轉換／標籤與公式，沒有新K、2025fit、先驗估計或PCA。


### 59. 檔案大小及 SHA-256。

下方逐檔列bytes／SHA，delivery manifest自排除且不含本敘述報告，避免循環；報告列manifest自身hash。PROJECT為可變context、原歷史expected不改；所有正式檔案低於25MiB，未改LFS。



| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [finding/taipei_final_cluster_selection_delivery.ipynb](../finding/taipei_final_cluster_selection_delivery.ipynb) | 4627318 | `051a4869e2df7ca9acb6e8173f8ceb8b2c8cb35c5070068fd0750305aff9449a` |
| [finding/taipei_final_cluster_selection_delivery_support.py](../finding/taipei_final_cluster_selection_delivery_support.py) | 21840 | `cb106c1d841207b14e3a952a725e8464258bd24cffa6cc0480052a70814b1b47` |
| [finding/taipei_final_cluster_selection_contracts.py](../finding/taipei_final_cluster_selection_contracts.py) | 19733 | `feb90ce0bdaeceb8b20e328c0730d42e157a2bb24f84d673b3346e7442f222d0` |
| [finding/taipei_final_cluster_selection_delivery_plots.py](../finding/taipei_final_cluster_selection_delivery_plots.py) | 8833 | `9e764a20c393ddd88994d006a8e76b1349dfa9823aa30a81b4b3defead508783` |
| [finding/verify_taipei_final_cluster_selection.py](../finding/verify_taipei_final_cluster_selection.py) | 15596 | `04ed2b444354e0ece53a40cbd7170604906dcf200b3689ba84f6eac2aafa2fb5` |
| [finding/validate_taipei_final_cluster_execution.py](../finding/validate_taipei_final_cluster_execution.py) | 51474 | `3a6c58d7e4630204d312e532b23d3852b5f2c0e86dc66c8829c7b811af71b964` |
| [finding/assets/taipei_final_cluster_selection_delivery/01-evidence-and-handoff-workflow.png](../finding/assets/taipei_final_cluster_selection_delivery/01-evidence-and-handoff-workflow.png) | 149969 | `452a5d72408d0edf66ba6556e50bb09773507e6e3c2bbebd19ed49a0c290fea7` |
| [finding/assets/taipei_final_cluster_selection_delivery/02-candidate-evidence-comparison.png](../finding/assets/taipei_final_cluster_selection_delivery/02-candidate-evidence-comparison.png) | 169789 | `2c83b89d404c6c333a839cee61af5280c42d9b758fb8d925a84e3993ffea23ec` |
| [finding/assets/taipei_final_cluster_selection_delivery/03-original-accident-profiles.png](../finding/assets/taipei_final_cluster_selection_delivery/03-original-accident-profiles.png) | 172440 | `582777bc16919c0c09fabd31df7c58b8323c0ff9b37e6060182d8defeeabba0e` |
| [finding/assets/taipei_final_cluster_selection_delivery/04-proposed-pooled-cluster-maps.png](../finding/assets/taipei_final_cluster_selection_delivery/04-proposed-pooled-cluster-maps.png) | 614064 | `ed4ed17dba2e655e6b549c6515f1fad56bf71b5bb4235f1f7ac95747913d5da2` |
| [finding/assets/taipei_final_cluster_selection_delivery/05-primary-reliability-maps.png](../finding/assets/taipei_final_cluster_selection_delivery/05-primary-reliability-maps.png) | 603077 | `85575fc21532e59f17a0bd67e9f8eb1dbb05b82f4ec348bb6a6ea752e0b559f9` |
| [finding/assets/taipei_final_cluster_selection_delivery/06-research-blocks-and-weighted-profiles.png](../finding/assets/taipei_final_cluster_selection_delivery/06-research-blocks-and-weighted-profiles.png) | 184074 | `87c4c4b0b5c6be37e0da5daf036caefb9a5ba6e93f2b2c0f4abd9ef25ab1a6c1` |
| [finding/assets/taipei_final_cluster_selection_delivery/analysis_ready_validation.json](../finding/assets/taipei_final_cluster_selection_delivery/analysis_ready_validation.json) | 24622 | `0871a2717979cf5941a946ba6c789f7985e2a4c6cd9503afbf3e4dfc8dff96d0` |
| [finding/assets/taipei_final_cluster_selection_delivery/analysis_variable_summary.json](../finding/assets/taipei_final_cluster_selection_delivery/analysis_variable_summary.json) | 96257 | `11ce5e611138976ea856d48f76235470afe637c8cccae4bb11eeb7e54c97931d` |
| [finding/assets/taipei_final_cluster_selection_delivery/candidate_model_evidence.json](../finding/assets/taipei_final_cluster_selection_delivery/candidate_model_evidence.json) | 188157 | `7aaf9202571a4156ab261705969d72f7f694801362c07e2bf6c3432fb1828d42` |
| [finding/assets/taipei_final_cluster_selection_delivery/chapter4_evidence_inventory.json](../finding/assets/taipei_final_cluster_selection_delivery/chapter4_evidence_inventory.json) | 624804 | `d793a79b587f10f2cc3f21c07f8e48ccf0da97953b6731c1ff9863b73dc2ffb8` |
| [finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_approval_status.json](../finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_approval_status.json) | 774 | `e739a8aa5275186dfa931cbd30e0ffab53964d8be543607bfa257f812bcb5644` |
| [finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_review.md](../finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_review.md) | 18045 | `13ff2f121ecd24e06fefdfda3ecf83ac8b97c907e832d3a941d385489c939415` |
| [finding/assets/taipei_final_cluster_selection_delivery/chapter4_reproducibility.json](../finding/assets/taipei_final_cluster_selection_delivery/chapter4_reproducibility.json) | 1835 | `2fbad8e2889f2c8762fb25cbbbb5b93dc2ba4dafd4ff0ffa19e3a024db1cf437` |
| [finding/assets/taipei_final_cluster_selection_delivery/chapter5_external_comparison_contract.json](../finding/assets/taipei_final_cluster_selection_delivery/chapter5_external_comparison_contract.json) | 340074 | `607a80dfa58a9e43f8bae4222d13f2890641ab943847cf60d4473f651e312d7e` |
| [finding/assets/taipei_final_cluster_selection_delivery/chapter5_handoff.json](../finding/assets/taipei_final_cluster_selection_delivery/chapter5_handoff.json) | 3410 | `88d3e34226f84b366f4b84bf6f5b68b7e05245a2e2979182e47ce3f6590fb30a` |
| [finding/assets/taipei_final_cluster_selection_delivery/clustering_analysis_protocol_approved_v1_0_4_7.json](../finding/assets/taipei_final_cluster_selection_delivery/clustering_analysis_protocol_approved_v1_0_4_7.json) | 1069 | `e636acd3d82b07bd7037baee16fe582fe500cda0ba820faede90fbe81ef1ef62` |
| [finding/assets/taipei_final_cluster_selection_delivery/execution_readiness.json](../finding/assets/taipei_final_cluster_selection_delivery/execution_readiness.json) | 49369 | `2a5689684aec7a6bdee4a343cfd3b894c31b5c0a39c17f7c1f623570d70766b8` |
| [finding/assets/taipei_final_cluster_selection_delivery/figure_manifest.json](../finding/assets/taipei_final_cluster_selection_delivery/figure_manifest.json) | 3632 | `d674fb94aa5be22dc744d2da1e2ec291435ed8488a62124e2250a95015c93a28` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_cluster_assignment_schema.json](../finding/assets/taipei_final_cluster_selection_delivery/final_cluster_assignment_schema.json) | 15239 | `3b499995ff00478160eebeb4f8eb280d1dae0679846e5e8bb98369d2b3e95385` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json](../finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json) | 175431 | `f0630dab4cf90dcf961d0a576a7d4de0bd550e7d7f24bb95e48281f606f05432` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_cluster_naming_proposals.json](../finding/assets/taipei_final_cluster_selection_delivery/final_cluster_naming_proposals.json) | 70903 | `5987099549f30db6f9717187be50d17e2a5584426d2b6046b101ade0602fed0e` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_cluster_profiles.json](../finding/assets/taipei_final_cluster_selection_delivery/final_cluster_profiles.json) | 318641 | `b229185826071cb54a0b6209dcd03c7a699c3d9835a2cf1636e887723bb8c74f` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_cluster_selection_decision.json](../finding/assets/taipei_final_cluster_selection_delivery/final_cluster_selection_decision.json) | 257406 | `0b185c5a8d4e91e836af94b738cdbe5e8ecec4c8bf73682e022e302661888ae6` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_model_reliability.json](../finding/assets/taipei_final_cluster_selection_delivery/final_model_reliability.json) | 26651 | `3a80096a506702a20b7d933b7481de8ba7d54fc718c13ee301273260505d456e` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv](../finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv) | 478216 | `3ee2ecf2871e72f00659ccc61494fea0276e221c6a31710e6a95f8b3362184cf` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_selection_execution_summary.json](../finding/assets/taipei_final_cluster_selection_delivery/final_selection_execution_summary.json) | 362 | `ce6e570ad81dda996deef1f1a7ea278a9a80156c1d9609930e4e0e48c3dad060` |
| [finding/assets/taipei_final_cluster_selection_delivery/final_temporal_cluster_assignments.csv.gz](../finding/assets/taipei_final_cluster_selection_delivery/final_temporal_cluster_assignments.csv.gz) | 220255 | `9cefaf86286fc4b87acfad539cde3ea4020af88e4079b35abaec2172607b09d5` |
| [finding/assets/taipei_final_cluster_selection_delivery/notebook_execution_validation.json](../finding/assets/taipei_final_cluster_selection_delivery/notebook_execution_validation.json) | 252 | `5c0c86973fdbd3ec6cc2ad875dba1a777683a8e98254b02b3ae0ebead11b277e` |
| [finding/assets/taipei_final_cluster_selection_delivery/notebook_input_bindings.json](../finding/assets/taipei_final_cluster_selection_delivery/notebook_input_bindings.json) | 5512 | `e2462f078908d3a9f771d413385c1fcf9fbe8d9aa722f9bb4dca91d1a3098a84` |
| [finding/assets/taipei_final_cluster_selection_delivery/original_label_stability_verification.json](../finding/assets/taipei_final_cluster_selection_delivery/original_label_stability_verification.json) | 403661 | `a8d6bf31ee2a91b7854b0f8db56cf442139d171c5e379a68d60e8d8aba9f0cc0` |
| [finding/assets/taipei_final_cluster_selection_delivery/research_finding_02_final_candidate.json](../finding/assets/taipei_final_cluster_selection_delivery/research_finding_02_final_candidate.json) | 257836 | `5206748cae83c7f89e349f2b33c0c56004d8c85b9963118152adf71a2d5e2f40` |
| [finding/assets/taipei_final_cluster_selection_delivery/research_finding_03_candidate.json](../finding/assets/taipei_final_cluster_selection_delivery/research_finding_03_candidate.json) | 141918 | `bf9e373b8c9f3f547ab41b2cc1c11fb984420eec93fafb9d80dc05692d0b2c1c` |
| [finding/assets/taipei_final_cluster_selection_delivery/research_question_evidence_mapping.json](../finding/assets/taipei_final_cluster_selection_delivery/research_question_evidence_mapping.json) | 4260 | `a4e420e10a1806647d1c77878eedc7b1a01dfd7f3aeec22dfaf38f03b85d17bc` |
| [finding/assets/taipei_final_cluster_selection_delivery/student_final_review_decisions.json](../finding/assets/taipei_final_cluster_selection_delivery/student_final_review_decisions.json) | 1335 | `8542719edbaea363641a245ab9640efc3437c0ae12afd5bee71a24a36f7198bb` |
| [finding/assets/taipei_final_cluster_selection_delivery/unit47_acceptance_review.json](../finding/assets/taipei_final_cluster_selection_delivery/unit47_acceptance_review.json) | 15046 | `90d3b7ce1a70e4140ae04fefb364cd7a4e327457accb17985e8f2d91fcb65e28` |
| [finding/assets/taipei_final_cluster_selection_delivery/unit47_student_approval.json](../finding/assets/taipei_final_cluster_selection_delivery/unit47_student_approval.json) | 539 | `d6baeea6910b20ce9e526843924e957a5e5a2ecf42ee9c20bc13419db193fc6f` |
| [finding/assets/taipei_final_cluster_selection_delivery/delivery_manifest.json](../finding/assets/taipei_final_cluster_selection_delivery/delivery_manifest.json) | 10917 | `ae81da7e62a68f54558fdd4b1144d6a4e5bab0b7e7e68b77fcd4b929b9a28e80` |
| [PROJECT.md](../PROJECT.md) | 315271 | `6f602aa9d0be9c8277a985de88afe05b80afb1530977cae768e28b0ab6d2f2d2` |



### 60. PROJECT.md 更新。

最小更新4.6接受、4.7授權／角色／定位、候選／原2024優先、Findings／名稱待核准、資料索引、Chapter5契約及九項人工決策。保留歷史、共同作者、原題目／提案、Finding01、授權／來源／Mode A/B。


### 61. 前序成果保護。

680既有檔（PROJECT另授權修改除外）hash一致，包含尚未提交4.6的60檔；raw、Chapter0–3、4.1–4.6及old expected未改。不為修正歷史Ward而改寫舊檔。


### 62. Git 最終狀態。

最終main，HEAD／cached origin/main仍0bf430a23c8275a091fe1660a8d941bf660045af、暫存區空；PROJECT修改、4.6原60及本次44項正式成果未追蹤。Codex沒有fetch／stage／commit／push／pull／reset或切分支；即時遠端未核對。


### 63. 實際成員貢獻及人工審查。

三位共同作者與預定DA／DE／PM責任保持。Codex協助的實際技術工作已記錄；未得到本單元成員人工修改／審查或教授全組確認的新證據，不推定已完成，也不代建Git作者／history。


### 64. Acceptance Criteria 逐項核對。

52條逐項核對為本地技術／範圍通過，表列實際證據；不代表自然群、假說證實、最終模型／命名／Findings或人工工作已核准。歷史／方法／年度反證並列，不誇大研究成功。



| # | 驗收條件 | 結果 | 實際證據與限制 |
| --- | --- | --- | --- |
| 1 | Unit 4.7 學生授權完整。 | 通過（本地技術／範圍） | unit47_student_approval、Protocol1.0-4.7、5項負向拒絕；外部模型核准另存False。 |
| 2 | 執行閘門及負向測試通過。 | 通過（本地技術／範圍） | unit47_student_approval、Protocol1.0-4.7、5項負向拒絕；外部模型核准另存False。 |
| 3 | 方案 C 研究架構維持。 | 通過（本地技術／範圍） | 312固定來源逐項hash及Chapter2既有validator五項；原架構2.0、Chapter3與4.1–4.6版本保持。 |
| 4 | Chapter 2 正式資料版本一致。 | 通過（本地技術／範圍） | 312固定來源逐項hash及Chapter2既有validator五項；原架構2.0、Chapter3與4.1–4.6版本保持。 |
| 5 | Chapter 3 固定成果版本一致。 | 通過（本地技術／範圍） | 312固定來源逐項hash及Chapter2既有validator五項；原架構2.0、Chapter3與4.1–4.6版本保持。 |
| 6 | Unit 4.1–4.6 固定成果版本一致。 | 通過（本地技術／範圍） | 312固定來源逐項hash及Chapter2既有validator五項；原架構2.0、Chapter3與4.1–4.6版本保持。 |
| 7 | Chapter 4 完整研究證據索引完成。 | 通過（本地技術／範圍） | chapter4_evidence_inventory與1510原標籤比較；歷史受影響對齊摘要排除，Ward full單獨核驗。 |
| 8 | 歷史 Ward 使用限制正確。 | 通過（本地技術／範圍） | chapter4_evidence_inventory與1510原標籤比較；歷史受影響對齊摘要排除，Ward full單獨核驗。 |
| 9 | 研究定位為特定期間描述性分類。 | 通過（本地技術／範圍） | final_cluster_selection_decision明定特定期間描述目的、十候選階層及五交付模型。 |
| 10 | 最終候選模型階層完整。 | 通過（本地技術／範圍） | final_cluster_selection_decision明定特定期間描述目的、十候選階層及五交付模型。 |
| 11 | 內部品質證據完整。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 12 | 初始化及重抽樣證據完整。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 13 | 跨演算法限制完整。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 14 | 事故輪廓及解釋性完整。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 15 | 方法敏感度完整。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 16 | 年度穩健性證據完整。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 17 | 成員與輪廓穩健性明確區分。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 18 | Route A／B 研究目的正確區分。 | 通過（本地技術／範圍） | candidate_model_evidence逐模型含內部／init／fixed／Ward full／輪廓／方法／年度；RouteA時間未評估，禁止替代數值。 |
| 19 | 最終選模建議具有透明依據。 | 通過（本地技術／範圍） | 九項M03選模理由／反證、M04對照定位；原2024決策hash未改，B/C僅metadata。 |
| 20 | M03 K=3 支持及反對證據完整。 | 通過（本地技術／範圍） | 九項M03選模理由／反證、M04對照定位；原2024決策hash未改，B/C僅metadata。 |
| 21 | M04 K=2 對照研究定位正確。 | 通過（本地技術／範圍） | 九項M03選模理由／反證、M04對照定位；原2024決策hash未改，B/C僅metadata。 |
| 22 | 2024-only 優先決策未修改。 | 通過（本地技術／範圍） | 九項M03選模理由／反證、M04對照定位；原2024決策hash未改，B/C僅metadata。 |
| 23 | 未借用其他模型年度證據。 | 通過（本地技術／範圍） | 九項M03選模理由／反證、M04對照定位；原2024決策hash未改，B/C僅metadata。 |
| 24 | 未使用 B、C 數值選模。 | 通過（本地技術／範圍） | 九項M03選模理由／反證、M04對照定位；原2024決策hash未改，B/C僅metadata。 |
| 25 | 凍結模型 Registry 完整。 | 通過（本地技術／範圍） | 五模型Registry原參數／center／labels及456 Pooled、1368年度；公館里三NA由獨立程序核對。 |
| 26 | 群中心及原始標籤未修改。 | 通過（本地技術／範圍） | 五模型Registry原參數／center／labels及456 Pooled、1368年度；公館里三NA由獨立程序核對。 |
| 27 | Pooled 完整 456 里資料交付。 | 通過（本地技術／範圍） | 五模型Registry原參數／center／labels及456 Pooled、1368年度；公館里三NA由獨立程序核對。 |
| 28 | 年度群組資料交付完整。 | 通過（本地技術／範圍） | 五模型Registry原參數／center／labels及456 Pooled、1368年度；公館里三NA由獨立程序核對。 |
| 29 | 2025 公館里 NA 保留。 | 通過（本地技術／範圍） | 五模型Registry原參數／center／labels及456 Pooled、1368年度；公館里三NA由獨立程序核對。 |
| 30 | 群組命名具有數值依據。 | 通過（本地技術／範圍） | 12群raw／分子分母／weighted／smooth／inverse及名稱支持逐項核對；56來源品質、逐家族方法診斷與可靠性保留。 |
| 31 | 主要事故輪廓正確。 | 通過（本地技術／範圍） | 12群raw／分子分母／weighted／smooth／inverse及名稱支持逐項核對；56來源品質、逐家族方法診斷與可靠性保留。 |
| 32 | 等里及事故加權摘要明確區分。 | 通過（本地技術／範圍） | 12群raw／分子分母／weighted／smooth／inverse及名稱支持逐項核對；56來源品質、逐家族方法診斷與可靠性保留。 |
| 33 | 群組可靠性資訊完整。 | 通過（本地技術／範圍） | 12群raw／分子分母／weighted／smooth／inverse及名稱支持逐項核對；56來源品質、逐家族方法診斷與可靠性保留。 |
| 34 | 正式地圖使用原標籤。 | 通過（本地技術／範圍） | 六新圖及五既有圖固定hash；GIS一對一456／12區／3826，原標籤及面積核對。 |
| 35 | Research Finding 01 維持原核准版本。 | 通過（本地技術／範圍） | Finding01原hash與核准保留；Finding02新修訂及Finding03候選並列反證，RQ1–RQ7不重編號。 |
| 36 | Research Finding 02 修訂草案完整。 | 通過（本地技術／範圍） | Finding01原hash與核准保留；Finding02新修訂及Finding03候選並列反證，RQ1–RQ7不重編號。 |
| 37 | Research Finding 03 具證據，或說明不建立原因。 | 通過（本地技術／範圍） | Finding01原hash與核准保留；Finding02新修訂及Finding03候選並列反證，RQ1–RQ7不重編號。 |
| 38 | RQ 證據對照完整。 | 通過（本地技術／範圍） | Finding01原hash與核准保留；Finding02新修訂及Finding03候選並列反證，RQ1–RQ7不重編號。 |
| 39 | Chapter 5 Dataset B 契約完整。 | 通過（本地技術／範圍） | chapter5_external_comparison_contract逐欄與Registry定義／角色／單位相同；無B/C數值統計，TrackB未執行。 |
| 40 | Chapter 5 Dataset C 契約完整。 | 通過（本地技術／範圍） | chapter5_external_comparison_contract逐欄與Registry定義／角色／單位相同；無B/C數值統計，TrackB未執行。 |
| 41 | Chapter 5 統計研究規劃完整。 | 通過（本地技術／範圍） | chapter5_external_comparison_contract逐欄與Registry定義／角色／單位相同；無B/C數值統計，TrackB未執行。 |
| 42 | Track A／B 研究隔離正確。 | 通過（本地技術／範圍） | chapter5_external_comparison_contract逐欄與Registry定義／角色／單位相同；無B/C數值統計，TrackB未執行。 |
| 43 | Chapter 4 Final Review 完整。 | 通過（本地技術／範圍） | Final Review、獨立五模型／12群／1510歷史比較、乾淨kernel8格11圖零錯誤；model fit calls=0。 |
| 44 | 獨立驗證通過。 | 通過（本地技術／範圍） | Final Review、獨立五模型／12群／1510歷史比較、乾淨kernel8格11圖零錯誤；model fit calls=0。 |
| 45 | Notebook 乾淨 kernel 執行完成。 | 通過（本地技術／範圍） | Final Review、獨立五模型／12群／1510歷史比較、乾淨kernel8格11圖零錯誤；model fit calls=0。 |
| 46 | 本單元 model fit calls 為 0。 | 通過（本地技術／範圍） | Final Review、獨立五模型／12群／1510歷史比較、乾淨kernel8格11圖零錯誤；model fit calls=0。 |
| 47 | PROJECT.md 正確更新。 | 通過（本地技術／範圍） | PROJECT最小更新，680舊檔（除PROJECT）hash保持；HEAD／快取不變，暫存區空。 |
| 48 | 前序成果受保護。 | 通過（本地技術／範圍） | PROJECT最小更新，680舊檔（除PROJECT）hash保持；HEAD／快取不變，暫存區空。 |
| 49 | 未執行 Git 寫入。 | 通過（本地技術／範圍） | PROJECT最小更新，680舊檔（除PROJECT）hash保持；HEAD／快取不變，暫存區空。 |
| 50 | Chapter 4 最終人工核准仍待確認。 | 通過（本地技術／範圍） | 最終模型／命名／Finding02、03核准False；Chapter5執行False，九項決策Pending；停止Final Review。 |
| 51 | Chapter 5 執行授權為 False。 | 通過（本地技術／範圍） | 最終模型／命名／Finding02、03核准False；Chapter5執行False，九項決策Pending；停止Final Review。 |
| 52 | 本單元完成後正確停止。 | 通過（本地技術／範圍） | 最終模型／命名／Finding02、03核准False；Chapter5執行False，九項決策Pending；停止Final Review。 |



### 65. Chapter 4 Final Review。

chapter4_final_review.md為可單獨閱讀的審查包，含研究目的／資料方法／候選／九項理由／三群／對照／穩定／方法／年度／Findings／反證／限制／九決策／Chapter5條件。不必逐一讀六個前序Notebook才理解。


### 66. 待學生核准決策。

九項待核准見表九；技術接受、採用主／對照、年度結論、名稱、Finding02、Finding03、契約與5.1授權分開。全部Pending，請學生逐項明示，未從本次執行授權推定最終決策。


### 67. Chapter 5 技術準備及授權狀態。

Chapter5本地資料與版本契約／標籤／品質交接具備；人工模型／名稱／Finding與契約審查、正式方法及新單元授權仍須完成。chapter5_execution_authorized=False、TrackB=False。停止Chapter4 Final Review，未開始5.1、Chapter6或7。


## 必要摘要表


### 表一：最終候選模型比較



| Candidate | Internal quality | Resampling stability | Interpretability | Method sensitivity | Temporal evidence | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| A-M03-K2 | Silhouette 0.125136 | fixed ARI中位0.908772／P5 0.144402 | 較簡潔但合併三群的碰撞／時間差異；Silhouette相近不證明優於K3。 | raw:ARI 0.906；eb:ARI 0.426；weight:ARI 0.020；A2:ARI 0.897；strict:ARI 0.761；T10_fixed:ARI 1.000；S1_fixed_refit:ARI 0.651 | not_evaluated_same_pipeline_and_k | retained_comparison |
| A-M03-K3 | Silhouette 0.124116 | fixed ARI中位0.890092／P5 0.802778 | 三群在時間及碰撞有可解釋組合；保留161/132/163里、20/23方法輪廓方向；以特定期間分類交付。 | raw:ARI 0.903；eb:ARI 0.783；weight:ARI 0.218；A2:ARI 0.853；strict:ARI 0.838；T10_fixed:ARI 0.986；S1_fixed_refit:ARI 0.873；leave_location_out:ARI 0.727 | not_evaluated_same_pipeline_and_k | primary_descriptive |
| A-M03-K8 | Silhouette 0.112529 | fixed ARI中位0.522895／P5 0.390408 | 高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。 | 歷史補充／未新增完整方法分析 | not_evaluated_same_pipeline_and_k | historical_supplementary |
| A-M04-K2 | Silhouette 0.199143 | fixed ARI中位0.935024／P5 0.704519 | 位置面向約占共同未加權BSS四分之三；作路口導向對照，非多面向模型的普遍替代。 | raw:ARI 0.612；eb:ARI 0.991；weight:ARI 0.020；A2:ARI 0.194；strict:ARI 0.349；T10_fixed:ARI 0.991；S1_fixed_refit:ARI 0.974；leave_location_out:ARI 0.026 | not_evaluated_same_pipeline_and_k | location_comparison |
| A-M04-K3 | Silhouette 0.137610 | fixed ARI中位0.852885／P5 0.678089 | 增加第三群仍受權重／路口面向影響；研究目的不優先，保留比較。 | raw:ARI 0.803；eb:ARI 0.685；weight:ARI 0.218；A2:ARI 0.251；strict:ARI 0.361；T10_fixed:ARI 1.000；S1_fixed_refit:ARI 0.695 | not_evaluated_same_pipeline_and_k | retained_comparison |
| B-M03-K2 | Silhouette 0.111044 | fixed ARI中位0.487156／P5 0.015954 | 沿用必要年度比較；抽樣及跨年度成員一致性均較弱。 | raw:ARI 0.227；eb:ARI 0.219；weight:ARI 0.030；A2:ARI 0.672；strict:ARI 0.746；T10_fixed:ARI 0.383；S1_fixed_refit:ARI 0.275 | ARI 0.071038；exact 63.52% | temporal_comparison |
| B-M03-K6 | Silhouette 0.112687 | fixed ARI中位0.577310／P5 0.425535 | 高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。 | 歷史補充／未新增完整方法分析 | not_evaluated_same_pipeline_and_k | historical_supplementary |
| B-M03-K8 | Silhouette 0.109052 | fixed ARI中位0.578619／P5 0.440661 | 高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。 | 歷史補充／未新增完整方法分析 | not_evaluated_same_pipeline_and_k | historical_supplementary |
| B-M04-K2 | Silhouette 0.193198 | fixed ARI中位0.978126／P5 0.950560 | 沿用2024事先凍結優先；年度成員敏感仍須如實報告，未因2025改選。 | raw:ARI 0.914；eb:ARI 0.982；weight:ARI 0.030；A2:ARI 0.052；strict:ARI 0.266；T10_fixed:ARI 1.000；S1_fixed_refit:ARI 0.974；leave_location_out:ARI 0.006 | ARI 0.200337；exact 72.53% | temporal_priority |
| B-M04-K3 | Silhouette 0.126463 | fixed ARI中位0.900145／P5 0.375780 | 沿用必要年度比較；第三群保留率較低，受影響Ward子樣本對齊摘要停用。 | raw:ARI 0.313；eb:ARI 0.731；weight:ARI 0.293；A2:ARI 0.243；strict:ARI 0.366；T10_fixed:ARI 0.960；S1_fixed_refit:ARI 0.918 | ARI 0.140885；exact 58.02% | temporal_comparison |



### 表二：建議正式模型



| Model | Route | Period | K | Sample N | Role | Selection rationale | Main limitation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-M03-K3 | A | Pooled | 3 | 456 | primary_descriptive | 三群在時間及碰撞有可解釋組合；保留161/132/163里、20/23方法輪廓方向；以特定期間分類交付。 | Low native silhouette and overlap; feature/scaling/weight dependence; no natural-group or causal claim. Same Pipeline/K frozen temporal evidence unavailable. |
| A-M04-K2 | A | Pooled | 2 | 456 | location_comparison | 位置面向約占共同未加權BSS四分之三；作路口導向對照，非多面向模型的普遍替代。 | Low native silhouette and overlap; feature/scaling/weight dependence; no natural-group or causal claim. Same Pipeline/K frozen temporal evidence unavailable. |
| B-M04-K2 | B | 2024 | 2 | 456 | temporal_priority | 沿用2024事先凍結優先；年度成員敏感仍須如實報告，未因2025改選。 | Low native silhouette and overlap; feature/scaling/weight dependence; no natural-group or causal claim. Annual membership sensitivity remains. |
| B-M04-K3 | B | 2024 | 3 | 456 | temporal_comparison | 沿用必要年度比較；第三群保留率較低，受影響Ward子樣本對齊摘要停用。 | Low native silhouette and overlap; feature/scaling/weight dependence; no natural-group or causal claim. Annual membership sensitivity remains. |
| B-M03-K2 | B | 2024 | 2 | 456 | temporal_comparison | 沿用必要年度比較；抽樣及跨年度成員一致性均較弱。 | Low native silhouette and overlap; feature/scaling/weight dependence; no natural-group or causal claim. Annual membership sensitivity remains. |



### 表三：主要事故群組



| Original cluster | 里數 | 占比 | 主要事故特徵 | 數值證據 | 中文名稱候選 | 英文名稱候選 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 161 | 35.307% | 側撞偏高、深夜偏低 | side_collision_ratio=26.274%（全市差+7.138pp）；late_night_ratio=6.160%（全市差-2.800pp） | 側撞偏高、深夜偏低型 | Higher Side-collision, Lower Late-night Profile |
| 1 | 132 | 28.947% | 追撞偏高、路口比例偏低 | rear_end_ratio=18.949%（全市差+6.406pp）；intersection_ratio=53.904%（全市差-7.228pp） | 追撞偏高、路口比例偏低型 | Higher Rear-end, Lower Intersection-related Profile |
| 2 | 163 | 35.746% | 追撞偏低、週末偏高 | rear_end_ratio=8.459%（全市差-4.084pp）；weekend_ratio=25.981%（全市差+3.404pp） | 追撞偏低、週末偏高型 | Lower Rear-end, Higher Weekend Profile |



### 表四：年度研究結果



| Model | Common N | ARI | NMI | Exact agreement | Changed villages | Research interpretation |
| --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 455 | 0.200337 | 0.139554 | 72.527% | 125 | 動態輪廓與固定成員／成員一致分開；不回改2024優先次序 |
| B-M04-K3 | 455 | 0.140885 | 0.124129 | 58.022% | 191 | 動態輪廓與固定成員／成員一致分開；不回改2024優先次序 |
| B-M03-K2 | 455 | 0.071038 | 0.053178 | 63.516% | 166 | 動態輪廓與固定成員／成員一致分開；不回改2024優先次序 |



### 表五：Research Findings



| Finding | 研究主張 | 支持證據 | 反對證據 | 適用範圍 | 核准狀態 |
| --- | --- | --- | --- | --- | --- |
| 01 | 原核准空間異質性研究主張保持原版 | 原Finding01 Notebook及核准引用保持 | 本次不重做或擴張原結論 | 原已核准範圍 | 已核准 |
| 02 | 路口導向事故分類具有可重複辨識的群組輪廓，但個別行政里的分類具有年度敏感性。 | B-M04K2 fixed抽樣ARI0.978126；動態路口差2025約21.75pp；S1近似 | 125里轉組／年度ARI0.200337；固定成員差20.23→12.95pp；方法依賴 | 特定A1／區塊等權及原2024模型 | pending_student_approval |
| 03 | 臺北市行政里的事故組成可建立具有一定方法穩健性的多面向描述性分類。 | 161/132/163里；fixed抽樣ARI0.890092；20/23方向；leave-out0.727413 | Silhouette0.124116／重疊；weight0.218／M100.116；Ward full0.321；同模型年度未評估 | Pooled2024–2025、A1、固定平滑／StandardScaler／特徵等權 | pending_student_approval |



### 表六：Research Question Mapping



| RQ | 研究問題 | 已完成分析 | 目前可支持結論 | 尚待工作 |
| --- | --- | --- | --- | --- |
| RQ1 | 臺北市各行政里的交通事故組成具有哪些空間異質性？ | Chapter3 spatial heterogeneity + pooled profiles | 空間及多面向事故組成存在描述差異；Finding01原核准內容保持 | 完成Chapter5/6後再討論環境意涵 |
| RQ2 | 能否透過非監督式學習辨識穩定且具有可解釋性的地區事故型態？ | Unit4.1–4.7 evidence synthesis | 可建立有條件且可解釋的描述分類；低分離與方法敏感，不證明自然群 | 人工最終模型／命名／Findings核准 |
| RQ3 | 不同事故型態的地區在人口結構及都市環境特徵上有何差異？ | No B/C comparisons executed | 尚無都市環境群間差異結論 | Chapter5群組外部比較；Chapter6直接關聯 |
| RQ4 | 事故型態是否具有跨年度穩定性？ | Unit4.6 three original2024models | 共同455里M04K2 ARI0.2003；輪廓與成員穩健性分開；A-M03K3同模型未評估 | 如需新模型年度分析須另行授權，不能填補成已驗證 |
| RQ5 | 獨立建立的都市環境分群與事故分群是否具有系統性關聯？ | Historical non-core dual-clustering plan retained | 未執行都市環境獨立分群；方案C非核心 | 僅另行授權才執行歷史選用分析 |
| RQ6 | 不同類型的都市環境特徵是否具有辨識事故型態的預測能力？ | Prediction deferred, not executed | 尚未驗證預測能力 | Chapter8暫緩；另行定義預測時點與防洩漏 |
| RQ7 | 都市環境特徵與交通事故組成及事故負擔之間具有哪些直接統計關聯？這些關聯是否對不同年度、空間配對規格及統計模型具有穩健性？正式假說、模型及多重比較設計待 6.1。 | TrackB planning only | 沒有直接關聯數值結論 | Unit6.1假說／模型／空間年度與多重比較設計 |



### 表七：Chapter5交接



| Dataset | Analysis role | Eligible variables | Main model | Comparison model | Limitations |
| --- | --- | --- | --- | --- | --- |
| B1_core_external | 核心 | ["population_density", "elderly_ratio", "children_ratio"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B3_priority_external | 核心 | ["osm_road_density", "osm_major_road_ratio"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B2_supplementary_observed | 補充 | ["residential_observed_share", "commercial_observed_share", "industrial_observed_share", "educational_observed_share", "park_green_observed_share"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B3_conditional_supplementary | 補充 | ["observed_signal_location_density", "crosswalk_area_ratio", "median_annotated_road_width"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B3_2026_current_supplementary | 補充 | ["mrt_entrance_buffer_500m_ratio", "mrt_entrance_density"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| C_burden_and_sensitivity | 負擔及敏感度 | ["observed_accident_count", "injuries_observed_sum", "fatalities_source_observed_sum", "fatalities_2_30d_observed_sum", "mean_injuries_per_accident", "source_positive_fatality_ratio", "r20_excluded_injuries_observed_sum", "r20_excluded_fatalities_source_observed_sum", "r20_excluded_fatalities_2_30d_observed_sum", "mean_injuries_r20_difference", "observed_accidents_per_fixed_km2", "mean_annual_observed_accidents_per_fixed_km2", "historical_mean_annual_accidents_per_km2"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |



### 表八：Chapter4最終狀態



| 狀態 | 結果 |
| --- | --- |
| Unit4.6學生審查 | 已接受有限年度穩定性技術結果 |
| 方案C | 維持採用 |
| Unit4.7執行授權 | True |
| Unit4.7技術完成 | True |
| Chapter4本地技術完成 | True；附歷史／方法／年度限制 |
| 最終主要模型建議 | A-M03-K3 |
| 最終對照模型建議 | A-M04-K2 |
| RouteB優先模型 | 維持B-M04-K2，另兩必要比較 |
| 最終模型人工核准 | False |
| 群組名稱人工核准 | False |
| Finding01 | 已核准原版保持 |
| Finding02 | 修訂草案，pending_student_approval |
| Finding03 | 新候選，pending_student_approval |
| Chapter5資料交接 | 本地技術具備，人工模型／契約／方法待審查 |
| Chapter5執行授權 | False |
| Chapter6／7實際分析 | 未執行 |
| Full Mode B reproduction | 未驗證；原ZIP固定hash與來源授權仍必要 |
| 教師及全組核准 | 未取得完成證據，待確認 |
| 新增模型擬合 | 0 |
| Git Commit | 未由Codex執行 |
| Git Push | 未由Codex執行 |



### 表九：學生最終審查決策



| Decision | Recommended action | Student approval |
| --- | --- | --- |
| Chapter4技術成果 | 接受或附限制接受 | Pending |
| 主要描述性模型 | Pooled M03 K=3 | Pending |
| 路口導向對照模型 | Pooled M04 K=2 | Pending |
| RouteB年度模型 | 維持原2024-only候選決策及年度敏感性結論 | Pending |
| 群組名稱 | 依原標籤與數值提出的候選 | Pending |
| Finding02 | 修訂後有條件採用 | Pending |
| Finding03 | 有條件採用或保留候選；不強制 | Pending |
| Chapter5分析契約 | 先審查規劃，正式方法待5.1 | Pending |
| 開始Unit5.1 | 尚未授權，須另行明示 | Pending |



## 學生交付與停止點

請先檢閱[Final Review](../finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_review.md)、Notebook及PROJECT差異，再依表九逐項回覆。模型、命名、Finding與下一單元授權為不同決策。學生自行VS Code stage、commit、push；建議訊息：`Complete Unit 4.7 evidence-based cluster recommendations and pending-approval handoff`。Codex未代做Git寫入，未虛構人員貢獻。停止Chapter4 Final Review，等待明確核准，不開始5.1。
