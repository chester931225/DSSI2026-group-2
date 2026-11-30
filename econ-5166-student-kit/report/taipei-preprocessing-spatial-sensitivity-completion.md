# Unit 4.5 — Preprocessing & Spatial Specification Sensitivity Completion Report

2026-11-30；繁體中文。Mode A。

**結果：本次81組敏感度比較及Notebook技術完成；歷史主要候選Ward子樣本解讀附停止使用限制，人工審查待確認。52項驗收中50項通過、1項附限制、1項條件具備，不宣稱全部無條件通過。**

Unit4.5 的81組比較通過；另發現主要候選歷史 Ward_sub 未映射，受影響的 Ward 子樣本解讀停止使用並待學生審查。


## A. Execution Context


### 1. 執行摘要

事先固定81組比較、57矩陣（12衍生）、65個新增模型、9個既有模型重用、7組固定中心指派。含43次匯出失敗恢復及3次獨立重擬，實際111次K-means呼叫，未超過120。最終Notebook 9個code cells／17內嵌圖，零錯誤。


### 2. 教師規範及skills

閱讀AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md與stat-analysis、maintain-project-context、data-preparation skills及統計Notebook範本。專案未另有適用的GIS／clustering／visualization skill，沿用既有Helper與中文字型。使用既有.venv與DSSI Urban Crash，未安裝或改套件；未產生HTML。


### 3. 團隊分工及實際貢獻

Primary Owner 詹明翰（DA）；Collaborator 謝子詮（DE）；Reviewer 曾翊涵（PM）；共同作者三人保留。以上為預定分工，實際Codex協助編寫、擬合、統計、繪圖及核驗。未收到本單元成員人工工作／審查新證據，故保留待確認，不依職務推定完成。


### 4. Git起始狀態

起始branch=main；HEAD與cached origin/main=3052a3fa8248b0b6eafb90469dc3efd4207f19c7。1個PROJECT修改及43個4.4未追蹤成果，暫存區空。remote為既有本組GitHub；快取分支不證明即時push，未fetch。


### 5. 學生授權及Protocol

學生送出本次指令即接受4.4技術報告並維持方案C；建立unit45_student_approval.json及Protocol 1.0-4.5，固定81組Plan及父Protocol／研究架構SHA。教授及全組核准仍待確認。


### 6. 執行閘門與負向測試

technical_ready、protocol_approved、chapter4_execution_authorized皆True，authorized_unit=4.5。缺核准、Protocol SHA不符、要求4.6、要求Chapter6四項負向案例均拒絕。未沿用4.4授權越級擬合。


### 7. 固定輸入版本核對

執行既有Chapter2 analysis-ready驗證器，五項SHA通過；Chapter3 29+8項、七項地理與4.1–4.4契約均逐檔核對。本次execution_readiness共保存179項前序固定來源。4.4交付42個報告hash一致；561個既有檔案（PROJECT除外）在獨立驗證及結束檢查皆未變。


### 8. 歷史高K未映射及補充

固定K-means子樣本233列（B-M03-K6=58、B-M03-K8=104、A-M03-K8=71）已逐列核對。另擴查init1=658、Ward_sub=1,962，合計2,853列。主要候選A-M03-K3 Ward_sub=697、B-M04-K3 Ward_sub=348，依停止規則不再使用其受影響的Ward子樣本輪廓／Jaccard摘要作新穩健性解讀；原檔保留、另存scope notice及逐列CSV。七主要候選fixed K-means與本次81組均0未映射，繼續不受影響的分析。



| Model／family | 未映射列 | 受影響Experiment ID | 各群正重疊可匹配次數／50 |
| --- | --- | --- | --- |
| B-M03-K6/init1 | 153 | B-M03-K6-init1-06, B-M03-K6-init1-15, B-M03-K6-init1-30, B-M03-K6-init1-48 | {'0': 50, '1': 50, '2': 47, '3': 49, '4': 50, '5': 50} |
| B-M03-K6/fixed | 58 | B-M03-K6-fixed-25 | {'0': 50, '1': 50, '2': 49, '3': 50, '4': 50, '5': 50} |
| B-M03-K6/ward_sub | 170 | B-M03-K6-ward_sub-02, B-M03-K6-ward_sub-12, B-M03-K6-ward_sub-14, B-M03-K6-ward_sub-18, B-M03-K6-ward_sub-40, B-M03-K6-ward_sub-43 | {'0': 50, '1': 50, '2': 49, '3': 50, '4': 47, '5': 48} |
| B-M03-K8/init1 | 173 | B-M03-K8-init1-06, B-M03-K8-init1-20, B-M03-K8-init1-23, B-M03-K8-init1-34 | {'0': 49, '1': 50, '2': 50, '3': 50, '4': 50, '5': 50, '6': 48, '7': 49} |
| B-M03-K8/fixed | 104 | B-M03-K8-fixed-07, B-M03-K8-fixed-09, B-M03-K8-fixed-31 | {'0': 49, '1': 50, '2': 50, '3': 50, '4': 50, '5': 50, '6': 49, '7': 49} |
| B-M03-K8/ward_sub | 411 | B-M03-K8-ward_sub-04, B-M03-K8-ward_sub-05, B-M03-K8-ward_sub-07, B-M03-K8-ward_sub-08, B-M03-K8-ward_sub-09, B-M03-K8-ward_sub-14, B-M03-K8-ward_sub-16, B-M03-K8-ward_sub-18, B-M03-K8-ward_sub-20, B-M03-K8-ward_sub-22, B-M03-K8-ward_sub-23, B-M03-K8-ward_sub-26, B-M03-K8-ward_sub-28, B-M03-K8-ward_sub-34, B-M03-K8-ward_sub-44, B-M03-K8-ward_sub-45, B-M03-K8-ward_sub-47, B-M03-K8-ward_sub-49 | {'0': 43, '1': 47, '2': 50, '3': 50, '4': 50, '5': 46, '6': 46, '7': 50} |
| B-M04-K3/ward_sub | 348 | B-M04-K3-ward_sub-01, B-M04-K3-ward_sub-02, B-M04-K3-ward_sub-08, B-M04-K3-ward_sub-15, B-M04-K3-ward_sub-18, B-M04-K3-ward_sub-21, B-M04-K3-ward_sub-24, B-M04-K3-ward_sub-38, B-M04-K3-ward_sub-39, B-M04-K3-ward_sub-40, B-M04-K3-ward_sub-46, B-M04-K3-ward_sub-47 | {'0': 50, '1': 50, '2': 38} |
| A-M03-K3/ward_sub | 697 | A-M03-K3-ward_sub-03, A-M03-K3-ward_sub-05, A-M03-K3-ward_sub-08, A-M03-K3-ward_sub-22, A-M03-K3-ward_sub-25, A-M03-K3-ward_sub-26, A-M03-K3-ward_sub-39, A-M03-K3-ward_sub-40, A-M03-K3-ward_sub-43, A-M03-K3-ward_sub-45, A-M03-K3-ward_sub-47, A-M03-K3-ward_sub-48, A-M03-K3-ward_sub-49 | {'0': 50, '1': 37, '2': 50} |
| A-M03-K8/init1 | 332 | A-M03-K8-init1-04, A-M03-K8-init1-08, A-M03-K8-init1-16, A-M03-K8-init1-25, A-M03-K8-init1-27, A-M03-K8-init1-36, A-M03-K8-init1-45 | {'0': 50, '1': 49, '2': 50, '3': 50, '4': 50, '5': 50, '6': 49, '7': 45} |
| A-M03-K8/fixed | 71 | A-M03-K8-fixed-20, A-M03-K8-fixed-37 | {'0': 50, '1': 50, '2': 50, '3': 50, '4': 50, '5': 50, '6': 49, '7': 49} |
| A-M03-K8/ward_sub | 336 | A-M03-K8-ward_sub-01, A-M03-K8-ward_sub-02, A-M03-K8-ward_sub-04, A-M03-K8-ward_sub-06, A-M03-K8-ward_sub-09, A-M03-K8-ward_sub-11, A-M03-K8-ward_sub-13, A-M03-K8-ward_sub-15, A-M03-K8-ward_sub-16, A-M03-K8-ward_sub-21, A-M03-K8-ward_sub-22, A-M03-K8-ward_sub-24, A-M03-K8-ward_sub-25, A-M03-K8-ward_sub-26, A-M03-K8-ward_sub-27, A-M03-K8-ward_sub-29, A-M03-K8-ward_sub-30, A-M03-K8-ward_sub-36, A-M03-K8-ward_sub-37 | {'0': 49, '1': 39, '2': 50, '3': 48, '4': 50, '5': 47, '6': 49, '7': 49} |



### 9. 主要候選及實驗設計

Tier1完整：A-M03-K3、A-M04-K2、B-M04-K2。Tier2：A-M03-K2、A-M04-K3、B-M03-K2、B-M04-K3，核心比較均做。Tier3只保留既有結果與歷史補充，不新增高K模型。全部Reference取Unit4.2，不取較佳重抽樣模型。


### 10. Route A／B時間隔離

先完成B，使用期僅2024；B record canonical=dbc84fe83afadb08190ca298170bfa553964835a701e29a1764ccfe2345afc4d，檔案SHA=eb8bcb6b932eeebc7c4419a3b51f3bfb8a6d6b5141a023bedada0d1a9507bc4e；A擬合前檢查B檔案未改。B恢復亦只取已封存2024中心及輪廓，未用A或2025數值改其判讀。2025曾於Chapter3檢視，不宣稱盲測。


## B. Preprocessing Sensitivity


### 11. Raw／Compatible／EB

七候選皆有Raw／Compatible／EB對照，M03使用M02／M03／M06，M04使用M02／M06未加權標準矩陣加原M04權重。各方法自己的Scaler亦不同，不能把全部差異只歸因於平滑。主要數值見表一。


### 12. Fixed smoothing補充

限既有Pooled M03 K3 Fixed m=5／10／20；ARI依序0.885659／0.955569／0.974048。未搜尋最佳m。


### 13. 特徵尺度敏感度

Pooled M03 K3相對M01／M10／M05的ARI為0.270046／0.116441／0.864963。另保存Raw原尺度M01與Raw Standard M02的直接比較。不同native空間不直接比較Inertia；共同未加權A1另存評估與BSS。


### 14. 特徵權重敏感度

同Route／K比較M03與M04，優先重用4.2。A K2、A K3、B K2、B K3的ARI為0.019930／0.218116／0.030263／0.293369。兩套權重形成不同成員，不能因native Silhouette較高認定M04較適合多面向分類。


### 15. A1／A2

M03→M07、M04→M08皆固定K，保存共同八欄與multi_injury原始、加權及分布。M08同時改變維度與四區塊等權，非純單變因。A／B M04 K2對A2 ARI=0.194445／0.052018，成員敏感；多人受傷不等於嚴重程度，不用與C的定義重疊選模。


### 16. 寬鬆／嚴格路口

廣義事故地點碼1–4，strict為碼1且替換位置欄，不額外加一欄。M03用M09，M04套原區塊權重。Pooled／2024 M04 K2嚴格定義ARI=0.348883／0.265833；原始路口比例差仍可觀察但成員改變，見表四。


### 17. T0／T5／T10

T0保留456里；Pooled T5／T10=453／450，2024=445／432。主候選比較fixed-preprocessing及refit，Tier2有T10 fixed。排除只屬診斷，不永久刪里，糖廍里正常納入。


### 18. 固定／重擬前處理

門檻fixed版保留T0平滑先驗、Scaler、權重，只重擬群中心；refit版重用Unit3.6已保存矩陣，**保留T0先驗、在保留樣本重擬Scaler**，亦重擬群中心。此非完整先驗重估。S1 full則使用該規格自己的先驗及Scaler，清楚區分。


### 19. 樣本資格及涵蓋率

涵蓋逐里資格、事故觀測背景、固定面積及行政區，見後附門檻表；面積與事故數沒有作K-means樣本權重。T10在2024僅保留約85.98%固定面積，不能因事故涵蓋約99.40%就忽略地理選擇性。



| Model | 門檻 | 保留里 | 排除里 | 事故涵蓋 | 固定面積涵蓋 | 原群排除數 | 行政區代碼排除數 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-M03-K3 | T5_fixed | 453 | 3 | 0.999796 | 0.969118 | {'1': 2, '2': 1} | {'6300300': 1, '6301100': 2} |
| A-M03-K3 | T10_fixed | 450 | 6 | 0.999389 | 0.945468 | {'0': 2, '1': 2, '2': 2} | {'6300300': 1, '6300900': 1, '6301100': 3, '6301200': 1} |
| B-M04-K2 | T5_fixed | 445 | 11 | 0.998677 | 0.939693 | {'0': 7, '1': 4} | {'6300100': 1, '6300300': 1, '6300700': 1, '6300900': 1, '6301100': 4, '6301200': 3} |
| B-M04-K2 | T10_fixed | 432 | 24 | 0.994024 | 0.859801 | {'0': 13, '1': 11} | {'6300100': 2, '6300200': 1, '6300300': 1, '6300700': 3, '6300900': 3, '6301000': 1, '6301100': 6, '6301200': 7} |



### 20. 低分母影響

保存低分母旗標、各Reference群排除程度、各行政區排除名單及穩定性／silhouette／margin。Pooled T10六里在M03 K3三群各排除2里；2024 M04 K2排除13／11里。未將門檻排除作錯誤指派。


## C. Spatial Sensitivity


### 21. S0／S1

直接讀Chapter2 S1各特徵分子分母，無GIS重跑。S0與S1是事故歸屬政策不同，非隨機抽樣誤差。原始及平滑變化、各群輪廓、共同S0輪廓及個別指派保存。


### 22. S1固定群中心指派

S1 assignment固定S0先驗、Scaler、權重及群中心，用同期間最近中心指派，非跨年預測。三Tier1的ARI及改變里數見表二；逐里距離與margin均保存。


### 23. S1固定前處理重擬

S1固定前處理重擬群中心為必要比較，七詳細候選皆執行。B-M03-K2的ARI=0.275422，顯示其既有較弱穩定性需保留反證。


### 24. S1完整規格重擬

三Tier1做S1 full：S1自己的先驗與尺度再擬合K-means，結果見表二。不宣稱三政策差異能完全以加法拆解資料、尺度及群中心影響。


### 25. Route B 2024 S1矩陣

RouteB新增M03 S1 fixed、M04 S1 fixed及M04 S1 full三個年規格矩陣，只由正式2024 S1分子分母、2024 S0凍結參數或2024 S1估計參數建立。保存參數canonical ID、fit IDs及矩陣SHA，未借Pooled S1參數。


### 26. S2／S3補充

RouteA兩個Tier1各做S2／S3固定指派及完整規格重擬，共8比較。RouteB缺凍結年度歷史矩陣，按補充定位不執行；未擴大GIS工程。相同里碼不代表相同歷史地理面積，固定面積只供共同地圖背景。


### 27. 空間配對群組變化

S1固定指派與重擬的改變里數分別保存；原事故配對內容改變與群中心重新估計分開展示。Pooled M03 K3 S1 full改變22里，M04 K2為3里。


### 28. 地理及行政區分布

以固定village_id、EPSG3826、456里／12區一對一連接。每實驗保存區×群列聯表／占比、群組面積、連通成分及最大成分。地圖未修復幾何、無Snap／Buffer／最近鄰，保留舊邊界孔洞及微小重疊限制。


### 29. 逐里方法敏感度

36,936列實驗×里骨架；每家族分別保存有效／可對齊次數、與Reference一致次數、分母旗標、margin、silhouette與4.3固定子樣本一致程度。主摘要分母為全部有效資格比較，未映射作未一致，另存valid-alignment條件分母；本次81組均完整映射，兩者相同。規格非獨立隨機抽樣，一致程度不是歸屬機率。


## D. Feature Dependence and Research Robustness


### 30. Leave-location-out設計

限定三Tier1、原K及原T0行政里集合，移除intersection且不保留strict。從共同未加權StandardScaler空間移除欄位，不擬合新先驗／Scaler；不使用八維中心直接指派七維。


### 31. 七維特徵與權重

七欄為早尖峰、晚尖峰、深夜、週末、追撞、側撞、人車代理。M03特徵等權，M04兩區塊權重Temporal各7/8、Collision各7/6，再乘平方根。新M04七維權重是原剩餘權重的全域21/16倍；作限定診斷，非新增正式主要Pipeline。


### 32. 移除路口後分群

成員ARI及原始輪廓見表五，另在共同七維未加權空間保存Reference／替代標籤的內部評估。原始路口分布為被移除特徵事後診斷，不是獨立外部驗證。


### 33. M03 K3成員穩健性

Pooled M03 K3對多種標準化設定的ARI較高：Raw=0.902524，EB=0.782609，S1 full=0.860875。原尺度M10及區塊權重的反證並列，不作唯一自然三群結論。


### 34. M03 K3輪廓穩健性

三種雙特徵相對方向在20/23個比較中全部保留；M01只保留前兩組、M10三組皆不保留、weight僅第一組完整保留。完整逐規格／逐特徵差距及群Jaccard見表三與機器檔；不強制替代群沿用原暫稱。


### 35. M04 K2成員穩健性

M04 K2對S1及分母門檻成員較一致；Raw、A2、strict、特徵等權或移除位置的影響不同，不以單一「穩健」概括。七詳細模型完整指標均保留。


### 36. M04 K2路口差異

路口差異要區分廣義／嚴格、等里／特徵分母加權、同規格／共同S0及原標籤對齊方向。表四保存原Reference對齊群0與1，不按結果事後重新排序以掩飾方向反轉；common A1位置BSS與native未加權BSS分開。


### 37. M04 K3補充比較

M04 K3相對M03 K3、A2、strict及S1均有成員敏感性；額外第三群是否增加碰撞訊息，應以原始輪廓及區塊表條件解讀。B-M04-K3歷史Ward_sub有348未映射列，該家族不作支持證據。


### 38. 個別群Jaccard

每項共同里Hungarian列聯表、映射、各群Jaccard／precision／recall、缺席群與未匹配狀態全部保存。主要摘要見表一。對齊只作比較，不覆寫原模型或替代模型標籤。


### 39. Feature-block變異

native未加權、共同S0未加權A1、leave-out共同七維各自保存TSS/WSS/BSS、BSS/TSS及BSS占比，A2額外保存Injury。不同維度總BSS不直接排名。M04在A2或去位置後的共同位置BSS改變，與原三面向詮釋分開。


### 40. 研究解釋性

成員穩健性與事故輪廓穩健性分開。M03 K3的多面向方向受尺度／權重條件限制；M04 K2的路口導向在保留位置並使用特定權重時有意義。透明家族描述不合成任意加權總分，詳見表六。


## E. Research Implications


### 41. Finding02支持

M04 K2 S1三政策、門檻及EB下仍可辨識路口比例差，嚴格定義下仍有原始廣義及嚴格路口差異。既有fixed子樣本證據與本次比較均列入，但受影響Ward_sub不作支持。


### 42. Finding02反對證據

A2、特徵等權、strict及移除位置可顯著改變成員；移除位置後Pooled／2024廣義路口對齊差僅約2.24／−0.03pp。分群輸入本身產生組間差異，不是獨立確認性證據；2025未驗證。


### 43. Finding02建議狀態

Finding02建議Supported with qualification，成員method-dependent，Pending student review。4.4原草案與Finding01均保持原檔。建議文字見表七及evidence addendum，沒有宣布正式採用。


### 44. 多面向候選發現

M03 K3的條件性時間／碰撞三組方向可作另一候選素材，但原尺度／權重反證與低silhouette需並陳。本次不為滿足數量建立新正式Finding或強制建立Finding03。


### 45. 成員與輪廓的區別

低ARI可伴隨某些事故特徵方向仍一致，例如strict M04；反之方向保留也不代表個別行政里分類可靠。保留逐里不確定性，未將低穩定里視為錯誤分類或剔除。


### 46. Route A建議

RouteA保留M03 K3作主要多面向候選、M04 K2作路口導向候選，M03 K2／M04 K3作必要比較。高K維持補充與對齊限制，不在本次新增完整擬合。不選最終K或Pipeline。


### 47. Route B 2024-only建議

RouteB封存建議只依2024證據：M04 K2為後續跨年優先候選，M04 K3及M03 K2作必要比較；各有A2、strict或樣本／配對敏感性，B-M04-K3歷史Ward_sub限制另列。未以Pooled K3決定B的K／中心。


### 48. Unit4.6必要模型

Unit4.6應先核對2024凍結參數與2025資格／覆蓋，再於另行授權下比較B的M04 K2、M04 K3、M03 K2。保留A候選供研究整合，但不將A中心套到B。尚未擬合2025、指派2025或建立轉移矩陣。


### 49. 未解決限制

仍有限定規格集合、低分母、重疊群界、演算法與權重依賴、歷史圖資差異、被動事故觀測、設籍非暴露人口及非因果限制。歷史Ward_sub受影響部分停止解讀；教授與全組、成員實際工作與人工驗收未確認。


## F. Delivery and Acceptance


### 50. 實際模型數量

81組比較，65個不同新增K-means模型。首次65次擬合後匯出函式參數順序錯誤；B從封存恢復而未重擬，A同設定43次重做。另3次預定獨立驗證，合計111次實際K-means呼叫。無其他K搜尋或結果導向新增實驗。


### 51. 模型重用數量

9組直接重用Unit4.2，核對矩陣SHA、參數ID、fit ids、K、seed及設定；7組固定中心同期間指派不算擬合。沒有以重抽樣較佳模型替換Reference。


### 52. 新增矩陣數量

使用57矩陣，45個既有、12個限定衍生（Raw／EB／Strict block控制、2024 S1、leave-location-out）；未覆寫Unit3.6 Registry。新增矩陣只在獨立sensitivity registry保存，未重複另存全部80矩陣。


### 53. 實際圖表

17組多面板圖，涵蓋設計、ARI/NMI／一致率／Jaccard、比例估計、尺度、權重、A2、strict、門檻、S1三政策、S2/S3、leave-out、輪廓、區塊、逐里方法與三候選地圖及整合。來源皆實際資料；中文字型沿用Microsoft JhengHei。圖11已修正深淺色底文字對比。

- [01-experiment-design.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/01-experiment-design.png)
- [02-membership-B-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/02-membership-B-M04-K2.png)
- [03-membership-A-M03-K3.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/03-membership-A-M03-K3.png)
- [04-membership-A-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/04-membership-A-M04-K2.png)
- [05-core-method-families.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/05-core-method-families.png)
- [06-scaling-and-fixed-smoothing.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/06-scaling-and-fixed-smoothing.png)
- [07-threshold-refits.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/07-threshold-refits.png)
- [08-S1-three-policies.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/08-S1-three-policies.png)
- [09-historical-boundary.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/09-historical-boundary.png)
- [10-leave-location-out.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/10-leave-location-out.png)
- [11-M03-profile-robustness.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/11-M03-profile-robustness.png)
- [12-M04-location-robustness.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/12-M04-location-robustness.png)
- [13-block-robustness.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/13-block-robustness.png)
- [14-village-sensitivity-B-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/14-village-sensitivity-B-M04-K2.png)
- [15-village-sensitivity-A-M03-K3.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/15-village-sensitivity-A-M03-K3.png)
- [16-village-sensitivity-A-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/16-village-sensitivity-A-M04-K2.png)
- [17-integrated-evidence.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/17-integrated-evidence.png)


### 54. 獨立驗證

獨立程序核對81組主要公式、57矩陣／Scaler、資格、分子分母、中心／距離／Inertia、ARI/NMI／Hungarian／Jaccard、群輪廓／加權比例、BSS、地理、逐里分母與歷史列。人工案例7項含標籤置換、不同樣本、缺席群、未映射、凍結轉換、七維權重、分母加權；案例不作研究證據。


### 55. 固定參數重現

事先在Plan列B-M04-K2 S1_full、A-M03-K3 raw、A-M04-K2 leave_location_out三代表模型，獨立程序固定參數重擬標籤完全相同、中心／Inertia在明定容忍內一致。未依結果挑易過模型。後續Notebook只重驗公式，未額外重擬。


### 56. Notebook執行

最終DSSI Urban Crash乾淨kernel完整跑9 code cells，17PNG內嵌，0 errors；所有使用變數完整摘要另存analysis_variable_summary。曾遇Windows連線檔ACL沙箱限制，以已核准沙箱外既有kernel啟動；初版矩陣檔名修正後完成，未裝win32api或其他套件。


### 57. 新增及修改檔案

本單元新增59項正式檔案（含本報告），並最小更新PROJECT.md；另保留Unit4.4原43項未追蹤成果。完整位置與hash見下方清單，報告產生與中間驗證腳本在忽略的data/temp中，不列正式成果。


### 58. 檔案大小及SHA

下列逐檔列實際bytes與SHA-256。delivery_manifest自我排除並排除本敘述報告以避免循環hash；報告列該manifest自身hash。沒有任何正式檔案超過25MiB，未改LFS。



| 正式檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [finding/taipei_preprocessing_spatial_sensitivity.ipynb](../finding/taipei_preprocessing_spatial_sensitivity.ipynb) | 5218399 | `eec8b4b05679483d26fdef2d0cddbf2dd22e107b63ffa56df0d08e6baef76be0` |
| [finding/taipei_preprocessing_spatial_sensitivity_support.py](../finding/taipei_preprocessing_spatial_sensitivity_support.py) | 38958 | `e5cbb3b021b906222841a1347b7772b6ca7dd71d31aef2ed7bac9dcc2079f950` |
| [finding/taipei_preprocessing_spatial_sensitivity_evidence.py](../finding/taipei_preprocessing_spatial_sensitivity_evidence.py) | 6724 | `794851086a16d9681f84ffa976d4f93f158bff91b3a0e38aa762fa260b5b54ef` |
| [finding/taipei_preprocessing_spatial_sensitivity_plots.py](../finding/taipei_preprocessing_spatial_sensitivity_plots.py) | 13060 | `7cbfc48ad48436cd35120805a1df087e48dc6beb3a3711e8b41923363bc2044a` |
| [finding/verify_taipei_preprocessing_spatial_sensitivity.py](../finding/verify_taipei_preprocessing_spatial_sensitivity.py) | 17496 | `cc4cdcc05dcbdfaaa2dc7ef350a78677db4f4bf6942de504b3490375b739c48f` |
| [finding/validate_taipei_sensitivity_execution.py](../finding/validate_taipei_sensitivity_execution.py) | 10240 | `8a932c58e18e975ca1537d9db7c454fe525b1b455d587452d9e62aee9b31a137` |
| [finding/taipei_historical_ward_alignment_notice.py](../finding/taipei_historical_ward_alignment_notice.py) | 4451 | `75affc5e3284a39a225693d02d16b660636c7981ac26c41251ca94eea5df5d23` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/01-experiment-design.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/01-experiment-design.png) | 102494 | `819298c6a65f7fb039ba5f8c03e45d550580f6af2e753449c28233a296f90c4a` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/02-membership-B-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/02-membership-B-M04-K2.png) | 101336 | `ecf597bb20173e86db4b089ea92ebb4698a168c53f392449b6d85727abb68471` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/03-membership-A-M03-K3.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/03-membership-A-M03-K3.png) | 164971 | `caedf7f11cc946e1082504d293b39c8c67e019ad8c9db223f133d5adeefe14f8` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/04-membership-A-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/04-membership-A-M04-K2.png) | 125009 | `42de5d7e14c20a65cf44ba0e5184171668bcf839c5962057250e0bf91c5e2801` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/05-core-method-families.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/05-core-method-families.png) | 169295 | `83d32246c67163273f2327cd4b4ff7381411964c6d4c8350b216cc3dfab76f74` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/06-scaling-and-fixed-smoothing.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/06-scaling-and-fixed-smoothing.png) | 73820 | `5bd6d172b28c8f9771f19b46a9fdbc8fe136ab2ed6c33ff2cd7925cb4f961221` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/07-threshold-refits.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/07-threshold-refits.png) | 93749 | `d45c87157e8c4b60a3b83300b9c1f46c68f75982f0907e1ec4a787eed4c2d6ef` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/08-S1-three-policies.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/08-S1-three-policies.png) | 109001 | `a93a319fc6d211075862abf4a7ed4fdba5df1e824e0424e2257eda7851d06f23` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/09-historical-boundary.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/09-historical-boundary.png) | 70164 | `d01ed1d60da4e7d2b741989152e0aebe8300345ed11c2a5c9c6b51aeff8f982c` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/10-leave-location-out.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/10-leave-location-out.png) | 86136 | `f98f080db6c25e9730d59f63ec4f2f1fe8a0cfebab95c8844e19500f1111c07b` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/11-M03-profile-robustness.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/11-M03-profile-robustness.png) | 277127 | `cb429db92fa360dfd9a8487a13cc4199bda9f3938acbd36ea8b73352dbd76d5b` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/12-M04-location-robustness.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/12-M04-location-robustness.png) | 103482 | `a9425576e11f5f131fdc60d1757dc50b66a4ab379b26aae68b2d872e6c519865` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/13-block-robustness.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/13-block-robustness.png) | 112588 | `1e3f065039dffeac1dafdc442da1b0b4deaeabf6a6dbb8a24cc659081ca060a8` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/14-village-sensitivity-B-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/14-village-sensitivity-B-M04-K2.png) | 583882 | `4be1d35efd4f84193e9d9eb778f88306dc80b4b46d1be9306cfe2a730802ce3a` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/15-village-sensitivity-A-M03-K3.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/15-village-sensitivity-A-M03-K3.png) | 564516 | `0ef26be09f61020f8e9f80d143c8cd30facdbda1fd0c1b71d9cc6f9716093503` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/16-village-sensitivity-A-M04-K2.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/16-village-sensitivity-A-M04-K2.png) | 578508 | `514b77d277f0086376d77973827ff0b26d24538e04ffe6fea0e5db275df2e2c5` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/17-integrated-evidence.png](../finding/assets/taipei_preprocessing_spatial_sensitivity/17-integrated-evidence.png) | 111497 | `1f7d1dba58f469b69b214f32b5def06af1f4332cb6f603c573672fb254bea749` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/analysis_variable_summary.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/analysis_variable_summary.json) | 220865 | `d829ec0c967c518dcce0ee357b44cc21f314e32fd78fe31c191c29cb407fb55d` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/candidate_sensitivity_recommendations.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/candidate_sensitivity_recommendations.json) | 15271 | `cb7d55e87ae0497525a6d113308ff4052141f09d0c16cec9f584a6109d25e025` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/clustering_analysis_protocol_approved_v1_0_4_5.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/clustering_analysis_protocol_approved_v1_0_4_5.json) | 1330 | `e34b6c303b62a8958c420476c3eff26ceef1f2c4fb3aefd080fc1bb00be6e2e0` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/execution_attempt_history.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/execution_attempt_history.json) | 995 | `25ae2a8428f9190442211739c673cf4051afaddb6ef92413cc816c4060faa6a0` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/execution_readiness.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/execution_readiness.json) | 28253 | `86f5b07e7d1e76cd9c413996ef4321f2f7b4ef013bdd6959df01ed9a8444de5d` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/figure_manifest.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/figure_manifest.json) | 3151 | `644081e11f71f9abf46ea0e6d6ab863d6e67f201419de42fc6418bf0eeeeaab2` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/historical_all_family_unmapped_rows.csv.gz](../finding/assets/taipei_preprocessing_spatial_sensitivity/historical_all_family_unmapped_rows.csv.gz) | 11764 | `747225e0d52eb14e2cb8fe5c29bb9756a416abda4a9021ee394088c5fb2b2240` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/notebook_execution_validation.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/notebook_execution_validation.json) | 347 | `4d8d3a2c491ea40b031aaff073aa2284e2b0e655377756b09d13d6bb2e18e6f8` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/notebook_input_bindings.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/notebook_input_bindings.json) | 3684 | `7e5d2a96b81e4a9395bdd9c741dfba35302cb656c38c7ae49c2ff9b84a849cd1` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/research_finding_02_evidence_addendum.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/research_finding_02_evidence_addendum.json) | 32886 | `c5c31d16c743c5f83601ba121e7c3c440af6dbb1372444688e29b124f2c03dae` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/route_a_assignments.csv.gz](../finding/assets/taipei_preprocessing_spatial_sensitivity/route_a_assignments.csv.gz) | 848366 | `f2b16f8d22548d1df4b2bb3d49deb10dd8bac565f8334bf93bd2e5e92c160e1f` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/route_a_sensitivity_record.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/route_a_sensitivity_record.json) | 2352632 | `f48c5d2e9c997d7eb577c1c4f16447637e345a05b6260cbca6cb501a72d44b81` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/route_b_2024_sensitivity_record.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/route_b_2024_sensitivity_record.json) | 1093745 | `eb8bcb6b932eeebc7c4419a3b51f3bfb8a6d6b5141a023bedada0d1a9507bc4e` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_assignments.csv.gz](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_assignments.csv.gz) | 1260374 | `9d4451e89aadf0620fcc3fc43c3b6e9010c9133fa26cc32838ab44a9e0896f27` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_block_diagnostics.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_block_diagnostics.json) | 227454 | `84081122bfefb49877a13bff2fe51cfce034e401dde0ea045d0c45e9cc8409c3` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_cluster_centers.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_cluster_centers.json) | 179378 | `64d7ffac2c60ffc11bcb6579f062ab32f6d75a81e1fdbc1b0818a2be3d1dd220` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_cluster_profiles.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_cluster_profiles.json) | 1625519 | `25784d330c2601518bec069985a9e0704a5b3bd16d4efed3b6d69ae61e843c45` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_comparison_metrics.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_comparison_metrics.json) | 868922 | `1b56bd4a744009e2e94e9e69a040a9ef5f09c143a4f62e081627ca4b06de01ee` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_execution_summary.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_execution_summary.json) | 670 | `9d4160344bc041da6fdedb0ac32a00375300abd116b62743d430a4290769172e` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_plan.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_plan.json) | 74149 | `c15577c2963054b48005fb9fec14003719c390f2f4b221388c6fab4602fab697` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_registry.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_registry.json) | 929540 | `3ce87be9da0329fc29fbc55e123a8b6093be7ac9e0b31ac741e4ffb1404fa63b` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_geographic_diagnostics.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_geographic_diagnostics.json) | 244867 | `c6ebce3310985d821fd558d0cd2901960f41fdf276f1bcf0124bec7f62af6af9` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_matrix_registry.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_matrix_registry.json) | 2889657 | `2ef4074d33db4a9ec4cbff12f25d06955fe56e49dd410c79e5593f14f5b065f5` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_model_registry.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_model_registry.json) | 212209 | `d3e069445006bd2ce455b7cfad9e0b61f65443c3efc5802fb9feda8a1f5f1cf2` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_profile_robustness.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_profile_robustness.json) | 125758 | `06e6a5b62da8579722e2515f2f03c0a128814c77337c1601cc5b4c736475a18d` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_reproducibility.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_reproducibility.json) | 34799 | `d5255e348adb1baab6014bbf346e5ee89b5fd73b36b5955cb8f2249af989877a` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/supplementary_notebook_input_bindings.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/supplementary_notebook_input_bindings.json) | 232 | `be7341c5bd269a9be83fe69044d059f191c2a063abebb63f5becf75084fa1aeb` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/unit43_historical_alignment_addendum.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/unit43_historical_alignment_addendum.json) | 110097 | `5a4127963b939148512fd1b1ac7b53e83a43312bbbf4146901d8d4568dc4f114` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/unit43_ward_alignment_scope_notice.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/unit43_ward_alignment_scope_notice.json) | 142670 | `14e9b673707d46682d79e9835aa2cff2134ec16e70b1b4f0fea7f8de281237e6` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/unit45_acceptance_review.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/unit45_acceptance_review.json) | 11818 | `2fc19b160437ef18c6e9752edb24b8db9f5f5dee690bd5708199f615f0ea432c` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/unit45_student_approval.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/unit45_student_approval.json) | 598 | `497b2581d32d2224f3b5e02f23c2fc7f4d2c56c9959e12ebccd068c721b8e62b` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/unit46_handoff.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/unit46_handoff.json) | 17324 | `7f45b5438499dd9e1a00db0dcc7781ab5b7379571fb61d7dbbe26d25366a6787` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/village_method_sensitivity.csv.gz](../finding/assets/taipei_preprocessing_spatial_sensitivity/village_method_sensitivity.csv.gz) | 618645 | `4bda5bd30e727431738891e1c8458a47bdd1506e285bdd47f427fdc99fce68e0` |
| [finding/assets/taipei_preprocessing_spatial_sensitivity/delivery_manifest.json](../finding/assets/taipei_preprocessing_spatial_sensitivity/delivery_manifest.json) | 12296 | `3781fa880c84ab098cd2f16e41a00442e02130633dee3b1868994094a686aea1` |
| [PROJECT.md](../PROJECT.md) | 302148 | `fad377ff4ba3ee26089c1cb5b03ba6a60de12fa71b492e9df206513c6ea968cf` |



### 59. PROJECT更新

更新Current Focus、4.4接受狀態、4.5授權／責任／研究紀錄、三個Data Artifact索引、待提交貢獻及4.6交接。保留架構歷史、共同作者、Finding01、來源授權、固定證據ZIP、ModeA／ModeB及人工審查限制。


### 60. 既有成果保護

前序561檔案SHA一致，PROJECT為唯一授權變更的既有檔案；4.4及之前Notebook／Helper／Protocol／模型／原始資料未變。未變更任何前序expected hash。新增歷史更正與Ward scope notice皆另存本單元目錄。


### 61. Git最終狀態

最終branch=main，HEAD／快取origin/main仍3052a3fa8248b0b6eafb90469dc3efd4207f19c7；暫存區空。工作區1個PROJECT修改，102個未追蹤檔案（4.4+4.5）。未執行fetch、stage、commit、push、pull、reset、branch或其他Git寫入；即時遠端未核對。


### 62. 人工貢獻及審查

預定職務及三位共同作者與實際已完成貢獻分開。Codex協助運算與文件完成；成員實際修改、交付、DA/PM審查及Git證據待確認。學生接受4.4不等於本單元、教授或全組已驗收。


### 63. Acceptance逐項

以下逐項列52條。50項通過；第8項附歷史Ward限制，第52項條件具備。這不是全部研究問題或人工驗收通過。



| # | 驗收條件 | 結果 | 證據與限制 |
| --- | --- | --- | --- |
| 1 | Unit 4.5 核准完整。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 2 | 執行閘門及負向測試通過。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 3 | 方案 C 研究架構受保護。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 4 | 正式資料固定版本一致。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 5 | 前序正式成果固定版本一致。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 6 | Reference Models 正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 7 | 歷史 233 筆未映射紀錄核對及補充完成。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 8 | 主要候選未受歷史問題影響，或已據實回報。 | 附限制 | 七個詳細候選 fixed K-means 0列未映射；擴大檢查兩候選 Ward_sub 有697／348列，停止受影響解讀，未影響本次81組。 |
| 9 | 實驗 Registry 於正式運算前建立。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 10 | Tier 1／2／3 範圍正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 11 | Route A／B 時間隔離。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 12 | K-means 固定參數正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 13 | Raw／Compatible／EB 比較完成。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 14 | 尺度敏感度正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 15 | 權重敏感度正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 16 | A1／A2 比較正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 17 | 寬鬆／嚴格路口比較正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 18 | T0／T5／T10 樣本資格正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 19 | 固定及重擬前處理明確區分。 | 通過 | T5/T10 refit是既有T0先驗加門檻子樣本Scaler重擬，S1 full才重新估計S1先驗與Scaler。 |
| 20 | S1 必要比較完成。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 21 | S1 三種模型處理政策正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 22 | Route B S1 矩陣未使用其他期間資料。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 23 | S2／S3 補充分析完成或明確說明限制。 | 通過 | RouteA S2/S3已做；RouteB缺凍結年度矩陣，依允許範圍明列未執行，沒有重跑GIS。 |
| 24 | Leave-location-out 特徵集合正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 25 | 七維權重正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 26 | 未重新搜尋 K。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 27 | 共同有效行政里比較正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 28 | ARI／NMI 正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 29 | 標籤對齊及缺席群組處理正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 30 | 個別群組 Jaccard 正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 31 | 模型指標及變異拆解正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 32 | 原始及平滑事故輪廓正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 33 | 等里及事故加權比例區分清楚。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 34 | M03 K=3 多面向穩健性完整。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 35 | M04 K=2 路口主導穩健性完整。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 36 | 逐里方法敏感度分母正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 37 | 地理資料連接正確。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 38 | Finding 02 支持及反對證據完整。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 39 | 未強制產生正式研究發現。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 40 | 未以外部變數選擇模型。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 41 | 未執行 2025 指派。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 42 | 未選定最終 K 或 Pipeline。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 43 | Route B 決策在 Route A 解讀前固定。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 44 | 正式圖表使用實際研究資料。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 45 | Notebook 乾淨 kernel 執行完成。 | 通過 | 最終9 code cells／17圖，零錯誤；Windows ACL需沙箱外啟動既有kernel，無環境安裝。 |
| 46 | 獨立驗證完成。 | 通過 | 81組公式、57矩陣及Scaler公式核對；3項事先指定固定參數重擬通過；Notebook重驗未再擬合。 |
| 47 | 正式成果可機器讀取。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 48 | PROJECT.md 正確更新。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 49 | 既有正式成果受保護。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 50 | 未執行 Git 寫入。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 51 | Unit 4.6 交接完整。 | 通過 | 以實際資產、獨立公式驗證、Notebook輸出及範圍檢查核對。 |
| 52 | 具備下一單元本地技術條件，等待授權。 | 條件具備 | 本地固定資料及模型可交接，先審查歷史Ward限制及本單元；4.6執行授權仍為False。 |



### 64. Unit4.6交接

unit46_handoff.json保存候選、指紋、事故輪廓／敏感度、B封存、Finding02、停止使用的Ward證據範圍、後續必要比較及資格。local_technical_ready=True但execution_authorized=False，須學生先審閱並另行授權。


### 65. 下一單元條件

下一單元的本地固定資料、參數與中心條件具備；歷史主要候選Ward子樣本限制須先審查，人工驗收及4.6授權仍待完成。本次至此停止，未開始4.6／4.7、Chapter5–7或TrackB實際分析。完整ModeB與跨機器重現仍未驗證。


## 必要摘要表

### 表一：主要敏感度比較（完整81組，避免選擇性省略）



| Route | Reference Model | Alternative | Common N | ARI | NMI | 一致率 | 最弱群Jaccard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | B-M03-K2 | A2 | 456 | 0.671980 | 0.593976 | 0.910088 | 0.820961 |
| B | B-M03-K2 | S1_fixed_refit | 456 | 0.275422 | 0.213497 | 0.763158 | 0.610108 |
| B | B-M03-K2 | T10_fixed | 432 | 0.383431 | 0.300236 | 0.810185 | 0.677165 |
| B | B-M03-K2 | eb | 456 | 0.218715 | 0.224767 | 0.734649 | 0.512097 |
| B | B-M03-K2 | raw | 456 | 0.226870 | 0.177915 | 0.739035 | 0.570397 |
| B | B-M03-K2 | strict | 456 | 0.746000 | 0.659690 | 0.932018 | 0.870293 |
| B | B-M03-K2 | weight | 456 | 0.030263 | 0.023497 | 0.589912 | 0.372483 |
| B | B-M04-K2 | A2 | 456 | 0.052018 | 0.040408 | 0.616228 | 0.402730 |
| B | B-M04-K2 | S1_assignment | 456 | 0.973775 | 0.942161 | 0.993421 | 0.984043 |
| B | B-M04-K2 | S1_fixed_refit | 456 | 0.973775 | 0.942161 | 0.993421 | 0.984043 |
| B | B-M04-K2 | S1_full | 456 | 0.973775 | 0.942161 | 0.993421 | 0.984043 |
| B | B-M04-K2 | T10_fixed | 432 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| B | B-M04-K2 | T10_refit | 432 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| B | B-M04-K2 | T5_fixed | 445 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| B | B-M04-K2 | T5_refit | 445 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| B | B-M04-K2 | eb | 456 | 0.982477 | 0.958418 | 0.995614 | 0.989305 |
| B | B-M04-K2 | leave_location_out | 456 | 0.005544 | 0.005003 | 0.543860 | 0.322476 |
| B | B-M04-K2 | raw | 456 | 0.913879 | 0.865940 | 0.978070 | 0.946237 |
| B | B-M04-K2 | strict | 456 | 0.265833 | 0.255608 | 0.758772 | 0.604317 |
| B | B-M04-K2 | weight | 456 | 0.030263 | 0.023497 | 0.589912 | 0.372483 |
| B | B-M04-K3 | A2 | 456 | 0.243316 | 0.280535 | 0.563596 | 0.233333 |
| B | B-M04-K3 | S1_fixed_refit | 456 | 0.918114 | 0.870753 | 0.971491 | 0.927536 |
| B | B-M04-K3 | T10_fixed | 432 | 0.960162 | 0.934267 | 0.986111 | 0.960000 |
| B | B-M04-K3 | eb | 456 | 0.731072 | 0.728785 | 0.896930 | 0.733333 |
| B | B-M04-K3 | raw | 456 | 0.313074 | 0.348050 | 0.600877 | 0.248227 |
| B | B-M04-K3 | strict | 456 | 0.366038 | 0.337557 | 0.739035 | 0.557692 |
| B | B-M04-K3 | weight | 456 | 0.293369 | 0.263437 | 0.690789 | 0.482759 |
| A | A-M03-K2 | A2 | 456 | 0.897282 | 0.833057 | 0.973684 | 0.945701 |
| A | A-M03-K2 | S1_fixed_refit | 456 | 0.650503 | 0.540956 | 0.903509 | 0.809524 |
| A | A-M03-K2 | T10_fixed | 450 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| A | A-M03-K2 | eb | 456 | 0.425710 | 0.428592 | 0.826754 | 0.682731 |
| A | A-M03-K2 | raw | 456 | 0.905627 | 0.842648 | 0.975877 | 0.948357 |
| A | A-M03-K2 | strict | 456 | 0.761269 | 0.660224 | 0.936404 | 0.873362 |
| A | A-M03-K2 | weight | 456 | 0.019930 | 0.021642 | 0.574561 | 0.370130 |
| A | A-M03-K3 | A2 | 456 | 0.852723 | 0.807169 | 0.949561 | 0.897143 |
| A | A-M03-K3 | M01 | 456 | 0.270046 | 0.248115 | 0.664474 | 0.397790 |
| A | A-M03-K3 | M05 | 456 | 0.864963 | 0.821090 | 0.953947 | 0.890909 |
| A | A-M03-K3 | M10 | 456 | 0.116441 | 0.139899 | 0.473684 | 0.269461 |
| A | A-M03-K3 | S1_assignment | 456 | 0.960863 | 0.937052 | 0.986842 | 0.969697 |
| A | A-M03-K3 | S1_fixed_refit | 456 | 0.872580 | 0.826024 | 0.956140 | 0.904192 |
| A | A-M03-K3 | S1_full | 456 | 0.860875 | 0.813482 | 0.951754 | 0.898204 |
| A | A-M03-K3 | S2_assignment | 456 | 0.896487 | 0.840977 | 0.964912 | 0.928571 |
| A | A-M03-K3 | S2_full | 456 | 0.872470 | 0.817198 | 0.956140 | 0.904192 |
| A | A-M03-K3 | S3_assignment | 456 | 0.870959 | 0.814458 | 0.956140 | 0.905882 |
| A | A-M03-K3 | S3_full | 456 | 0.819103 | 0.759596 | 0.936404 | 0.865497 |
| A | A-M03-K3 | T10_fixed | 450 | 0.985867 | 0.978136 | 0.995556 | 0.987578 |
| A | A-M03-K3 | T10_refit | 450 | 0.894928 | 0.862618 | 0.964444 | 0.921212 |
| A | A-M03-K3 | T5_fixed | 453 | 0.891478 | 0.853894 | 0.962472 | 0.918519 |
| A | A-M03-K3 | T5_refit | 453 | 0.885633 | 0.847674 | 0.960265 | 0.911111 |
| A | A-M03-K3 | eb | 456 | 0.782609 | 0.753650 | 0.925439 | 0.838542 |
| A | A-M03-K3 | fixed10 | 456 | 0.955569 | 0.925344 | 0.984649 | 0.955556 |
| A | A-M03-K3 | fixed20 | 456 | 0.974048 | 0.954565 | 0.991228 | 0.977273 |
| A | A-M03-K3 | fixed5 | 456 | 0.885659 | 0.849135 | 0.960526 | 0.916667 |
| A | A-M03-K3 | leave_location_out | 456 | 0.727413 | 0.676536 | 0.899123 | 0.743902 |
| A | A-M03-K3 | raw | 456 | 0.902524 | 0.868303 | 0.967105 | 0.914634 |
| A | A-M03-K3 | strict | 456 | 0.837947 | 0.788701 | 0.942982 | 0.855263 |
| A | A-M03-K3 | weight | 456 | 0.218116 | 0.241819 | 0.552632 | 0.290503 |
| A | A-M04-K2 | A2 | 456 | 0.194445 | 0.170490 | 0.721491 | 0.533088 |
| A | A-M04-K2 | S1_assignment | 456 | 0.982454 | 0.957965 | 0.995614 | 0.988764 |
| A | A-M04-K2 | S1_fixed_refit | 456 | 0.973737 | 0.941467 | 0.993421 | 0.983146 |
| A | A-M04-K2 | S1_full | 456 | 0.973737 | 0.941467 | 0.993421 | 0.983146 |
| A | A-M04-K2 | S2_assignment | 456 | 0.839573 | 0.742591 | 0.958333 | 0.898396 |
| A | A-M04-K2 | S2_full | 456 | 0.839602 | 0.743556 | 0.958333 | 0.898936 |
| A | A-M04-K2 | S3_assignment | 456 | 0.839602 | 0.743556 | 0.958333 | 0.898936 |
| A | A-M04-K2 | S3_full | 456 | 0.799855 | 0.705038 | 0.947368 | 0.876923 |
| A | A-M04-K2 | T10_fixed | 450 | 0.991087 | 0.978674 | 0.997778 | 0.994220 |
| A | A-M04-K2 | T10_refit | 450 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| A | A-M04-K2 | T5_fixed | 453 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| A | A-M04-K2 | T5_refit | 453 | 0.982332 | 0.962202 | 0.995585 | 0.988571 |
| A | A-M04-K2 | eb | 456 | 0.991209 | 0.978989 | 0.997807 | 0.994382 |
| A | A-M04-K2 | leave_location_out | 456 | 0.025671 | 0.024086 | 0.583333 | 0.370861 |
| A | A-M04-K2 | raw | 456 | 0.612257 | 0.552928 | 0.892544 | 0.726257 |
| A | A-M04-K2 | strict | 456 | 0.348883 | 0.269085 | 0.796053 | 0.607595 |
| A | A-M04-K2 | weight | 456 | 0.019930 | 0.021642 | 0.574561 | 0.370130 |
| A | A-M04-K3 | A2 | 456 | 0.250884 | 0.321378 | 0.605263 | 0.325670 |
| A | A-M04-K3 | S1_fixed_refit | 456 | 0.695068 | 0.661331 | 0.885965 | 0.724868 |
| A | A-M04-K3 | T10_fixed | 450 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |
| A | A-M04-K3 | eb | 456 | 0.685055 | 0.631591 | 0.879386 | 0.716578 |
| A | A-M04-K3 | raw | 456 | 0.802693 | 0.739534 | 0.923246 | 0.762376 |
| A | A-M04-K3 | strict | 456 | 0.361278 | 0.348909 | 0.734649 | 0.530864 |
| A | A-M04-K3 | weight | 456 | 0.218116 | 0.241819 | 0.552632 | 0.290503 |



### 表二：空間配對敏感度



| Route | Model | Spatial Specification | 前處理政策 | 群中心政策 | ARI | 改變里數 |
| --- | --- | --- | --- | --- | --- | --- |
| B | B-M03-K2 | S1 | frozen_S0 | refitted | 0.275422 | 108 |
| B | B-M04-K2 | S1 | frozen_S0 | frozen_S0 | 0.973775 | 3 |
| B | B-M04-K2 | S1 | frozen_S0 | refitted | 0.973775 | 3 |
| B | B-M04-K2 | S1 | specification_refitted | refitted | 0.973775 | 3 |
| B | B-M04-K3 | S1 | frozen_S0 | refitted | 0.918114 | 13 |
| A | A-M03-K2 | S1 | frozen_S0 | refitted | 0.650503 | 44 |
| A | A-M03-K3 | S1 | frozen_S0 | frozen_S0 | 0.960863 | 6 |
| A | A-M03-K3 | S1 | frozen_S0 | refitted | 0.872580 | 20 |
| A | A-M03-K3 | S1 | specification_refitted | refitted | 0.860875 | 22 |
| A | A-M03-K3 | S2 | frozen_S0 | frozen_S0 | 0.896487 | 16 |
| A | A-M03-K3 | S2 | specification_refitted | refitted | 0.872470 | 20 |
| A | A-M03-K3 | S3 | frozen_S0 | frozen_S0 | 0.870959 | 20 |
| A | A-M03-K3 | S3 | specification_refitted | refitted | 0.819103 | 29 |
| A | A-M04-K2 | S1 | frozen_S0 | frozen_S0 | 0.982454 | 2 |
| A | A-M04-K2 | S1 | frozen_S0 | refitted | 0.973737 | 3 |
| A | A-M04-K2 | S1 | specification_refitted | refitted | 0.973737 | 3 |
| A | A-M04-K2 | S2 | frozen_S0 | frozen_S0 | 0.839573 | 19 |
| A | A-M04-K2 | S2 | specification_refitted | refitted | 0.839602 | 19 |
| A | A-M04-K2 | S3 | frozen_S0 | frozen_S0 | 0.839602 | 19 |
| A | A-M04-K2 | S3 | specification_refitted | refitted | 0.799855 | 24 |
| A | A-M04-K3 | S1 | frozen_S0 | refitted | 0.695068 | 52 |



### 表三：M03 K3事故輪廓穩健性



| Specification | 側撞偏高／深夜偏低 | 追撞偏高／路口偏低 | 追撞偏低／週末偏高 | 群組一致性ARI | 解讀 |
| --- | --- | --- | --- | --- | --- |
| A2 | 保留（10.52pp, -3.28pp） | 保留（7.79pp, -8.00pp） | 保留（-2.46pp, 4.31pp） | 0.852723 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| M01 | 保留（13.61pp, -1.92pp） | 保留（1.99pp, -20.68pp） | 不完整保留（-0.56pp, -0.58pp） | 0.270046 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| M05 | 保留（10.04pp, -4.02pp） | 保留（7.32pp, -10.43pp） | 保留（-2.43pp, 3.95pp） | 0.864963 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| M10 | 不完整保留（-0.46pp, -1.34pp） | 不完整保留（-1.93pp, -16.45pp） | 不完整保留（-3.43pp, -1.92pp） | 0.116441 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S1_assignment | 保留（10.46pp, -3.99pp） | 保留（7.56pp, -9.15pp） | 保留（-2.99pp, 4.11pp） | 0.960863 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S1_fixed_refit | 保留（10.01pp, -4.14pp） | 保留（6.92pp, -11.28pp） | 保留（-2.94pp, 3.74pp） | 0.872580 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S1_full | 保留（9.89pp, -4.18pp） | 保留（6.87pp, -11.23pp） | 保留（-2.97pp, 3.77pp） | 0.860875 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S2_assignment | 保留（10.74pp, -3.82pp） | 保留（7.53pp, -9.11pp） | 保留（-2.82pp, 3.77pp） | 0.896487 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S2_full | 保留（10.71pp, -3.97pp） | 保留（7.01pp, -10.07pp） | 保留（-2.74pp, 3.40pp） | 0.872470 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S3_assignment | 保留（10.46pp, -3.93pp） | 保留（7.43pp, -9.31pp） | 保留（-2.80pp, 3.77pp） | 0.870959 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| S3_full | 保留（10.09pp, -4.06pp） | 保留（6.54pp, -11.06pp） | 保留（-3.06pp, 3.45pp） | 0.819103 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| T10_fixed | 保留（10.57pp, -3.79pp） | 保留（7.58pp, -8.11pp） | 保留（-3.04pp, 3.96pp） | 0.985867 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| T10_refit | 保留（10.40pp, -3.44pp） | 保留（8.12pp, -7.40pp） | 保留（-2.43pp, 4.27pp） | 0.894928 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| T5_fixed | 保留（10.45pp, -3.49pp） | 保留（8.22pp, -7.50pp） | 保留（-2.31pp, 4.28pp） | 0.891478 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| T5_refit | 保留（10.45pp, -3.46pp） | 保留（8.27pp, -7.63pp） | 保留（-2.29pp, 4.30pp） | 0.885633 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| eb | 保留（11.13pp, -3.62pp） | 保留（7.10pp, -10.71pp） | 保留（-3.41pp, 2.88pp） | 0.782609 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| fixed10 | 保留（10.63pp, -3.83pp） | 保留（7.68pp, -9.37pp） | 保留（-2.86pp, 4.15pp） | 0.955569 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| fixed20 | 保留（10.62pp, -3.90pp） | 保留（7.56pp, -9.37pp） | 保留（-2.98pp, 4.10pp） | 0.974048 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| fixed5 | 保留（10.73pp, -3.53pp） | 保留（7.96pp, -8.35pp） | 保留（-2.46pp, 4.58pp） | 0.885659 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| leave_location_out | 保留（10.52pp, -3.76pp） | 保留（7.36pp, -4.03pp） | 保留（-2.34pp, 5.16pp） | 0.727413 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| raw | 保留（10.66pp, -3.80pp） | 保留（7.31pp, -8.91pp） | 保留（-3.09pp, 4.62pp） | 0.902524 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| strict | 保留（11.34pp, -3.72pp） | 保留（7.00pp, -6.71pp） | 保留（-2.76pp, 4.29pp） | 0.837947 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |
| weight | 保留（3.38pp, -1.04pp） | 不完整保留（-4.03pp, -16.64pp） | 不完整保留（-4.34pp, -0.97pp） | 0.218116 | 同規格其他群為比較基準；差值是該群減最接近的其他群。 |



### 表四：M04 K2路口差異穩健性

群0／1依Reference對齊。若符號反轉亦保留，未按結果重新命名高低群。下表列原始廣義路口，另有嚴格與分母加權差。



| Route | Specification | 對齊0（原低群）% | 對齊1（原高群）% | 差異pp | 位置BSS占比（共同A1） | ARI | 嚴格差pp | 事故加權廣義差pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | A2 | 57.423 | 64.541 | 7.118 | 0.406915 | 0.052018 | 5.906 | 6.223 |
| B | S1_assignment | 48.895 | 69.294 | 20.399 | 0.752272 | 0.973775 | 14.800 | 17.387 |
| B | S1_fixed_refit | 48.895 | 69.294 | 20.399 | 0.752272 | 0.973775 | 14.800 | 17.387 |
| B | S1_full | 48.895 | 69.294 | 20.399 | 0.752272 | 0.973775 | 14.800 | 17.387 |
| B | T10_fixed | 49.811 | 69.008 | 19.198 | 0.745691 | 1.000000 | 14.036 | 17.574 |
| B | T10_refit | 49.811 | 69.008 | 19.198 | 0.745691 | 1.000000 | 14.036 | 17.574 |
| B | T5_fixed | 49.593 | 69.149 | 19.556 | 0.751639 | 1.000000 | 14.099 | 17.642 |
| B | T5_refit | 49.593 | 69.149 | 19.556 | 0.751639 | 1.000000 | 14.099 | 17.642 |
| B | eb | 48.937 | 69.359 | 20.422 | 0.755342 | 0.982477 | 14.708 | 17.676 |
| B | leave_location_out | 61.040 | 61.018 | -0.022 | 0.000046 | 0.005544 | -1.167 | 0.849 |
| B | raw | 48.246 | 69.064 | 20.818 | 0.777237 | 0.913879 | 14.528 | 18.000 |
| B | strict | 54.661 | 69.476 | 14.816 | 0.663436 | 0.265833 | 19.181 | 13.320 |
| B | weight | 58.341 | 63.601 | 5.259 | 0.037111 | 0.030263 | 4.430 | 3.085 |
| A | A2 | 55.449 | 67.446 | 11.997 | 0.727134 | 0.194445 | 8.867 | 11.222 |
| A | S1_assignment | 49.473 | 68.365 | 18.892 | 0.748980 | 0.982454 | 14.195 | 15.888 |
| A | S1_fixed_refit | 49.430 | 68.324 | 18.894 | 0.743675 | 0.973737 | 14.247 | 15.876 |
| A | S1_full | 49.430 | 68.324 | 18.894 | 0.743675 | 0.973737 | 14.247 | 15.876 |
| A | S2_assignment | 49.515 | 68.531 | 19.015 | 0.758879 | 0.839573 | 14.657 | 16.231 |
| A | S2_full | 49.620 | 68.600 | 18.979 | 0.762146 | 0.839602 | 14.572 | 16.223 |
| A | S3_assignment | 49.505 | 68.486 | 18.981 | 0.755078 | 0.839602 | 14.704 | 16.031 |
| A | S3_full | 49.988 | 68.783 | 18.794 | 0.748901 | 0.799855 | 14.563 | 15.979 |
| A | T10_fixed | 50.348 | 68.393 | 18.045 | 0.743771 | 0.991087 | 13.345 | 16.055 |
| A | T10_refit | 50.297 | 68.359 | 18.062 | 0.742786 | 1.000000 | 13.338 | 16.059 |
| A | T5_fixed | 49.984 | 68.359 | 18.375 | 0.747265 | 1.000000 | 13.861 | 16.076 |
| A | T5_refit | 49.839 | 68.318 | 18.479 | 0.759716 | 0.982332 | 13.882 | 16.126 |
| A | eb | 49.614 | 68.506 | 18.892 | 0.750017 | 0.991209 | 14.352 | 16.085 |
| A | leave_location_out | 60.055 | 62.297 | 2.241 | 0.008521 | 0.025671 | 3.058 | 3.607 |
| A | raw | 46.474 | 67.104 | 20.630 | 0.790939 | 0.612257 | 15.650 | 17.598 |
| A | strict | 52.537 | 68.089 | 15.552 | 0.750559 | 0.348883 | 17.445 | 13.170 |
| A | weight | 60.482 | 61.886 | 1.404 | 0.003144 | 0.019930 | 1.919 | 2.661 |



### 表五：Leave-location-out



| Route | Model | 原特徵 | 診斷特徵 | ARI | 原始輪廓變化 | 研究含義 |
| --- | --- | --- | --- | --- | --- | --- |
| B | B-M04-K2 | 8 | 7 | 0.005544 | 對齊廣義路口差 -0.022pp | 原分類高度依賴位置面向；非全事故自然類型 |
| A | A-M03-K3 | 8 | 7 | 0.727413 | 三組雙方向均保留 | 保留多面向組合但逐里仍有變動 |
| A | A-M04-K2 | 8 | 7 | 0.025671 | 對齊廣義路口差 2.241pp | 原分類高度依賴位置面向；非全事故自然類型 |



### 表六：整合候選評估



| Candidate | 內部Silhouette | 初始化／固定抽樣ARI中位數（原4.3） | 研究解釋性 | 方法敏感度（各家族） | 後續定位 |
| --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 0.193198 | n_init=1: 1.000000；n_init=50: 0.991220；fixed抽樣: 0.978126 | 位置面向主導、第三群需另看碰撞表 | feature_set: ARI 0.052–0.052; spatial: ARI 0.974–0.974; threshold: ARI 1.000–1.000; proportion: ARI 0.914–0.982; leave_location_out: ARI 0.006–0.006; intersection_definition: ARI 0.266–0.266; weighting: ARI 0.030–0.030 | 保留候選與必要比較、未最終選模 |
| A-M03-K3 | 0.124116 | n_init=1: 0.908367；n_init=50: 0.955602；fixed抽樣: 0.890092 | 條件式多面向輪廓 | feature_set: ARI 0.853–0.853; scaling: ARI 0.116–0.865; spatial: ARI 0.861–0.961; historical_boundary: ARI 0.819–0.896; threshold: ARI 0.886–0.986; proportion: ARI 0.783–0.903; fixed_smoothing: ARI 0.886–0.974; leave_location_out: ARI 0.727–0.727; intersection_definition: ARI 0.838–0.838; weighting: ARI 0.218–0.218 | 保留候選、待4.6／4.7；Ward_sub受影響摘要停用 |
| A-M04-K2 | 0.199143 | n_init=1: 0.956445；n_init=50: 1.000000；fixed抽樣: 0.935024 | 位置面向主導、第三群需另看碰撞表 | feature_set: ARI 0.194–0.194; spatial: ARI 0.974–0.982; historical_boundary: ARI 0.800–0.840; threshold: ARI 0.982–1.000; proportion: ARI 0.612–0.991; leave_location_out: ARI 0.026–0.026; intersection_definition: ARI 0.349–0.349; weighting: ARI 0.020–0.020 | 保留候選與必要比較、未最終選模 |
| B-M03-K2 | 0.111044 | n_init=1: 0.428813；n_init=50: 0.973800；fixed抽樣: 0.487156 | 條件式多面向輪廓 | feature_set: ARI 0.672–0.672; spatial: ARI 0.275–0.275; threshold: ARI 0.383–0.383; proportion: ARI 0.219–0.227; intersection_definition: ARI 0.746–0.746; weighting: ARI 0.030–0.030 | 保留候選與必要比較、未最終選模 |
| B-M04-K3 | 0.126463 | n_init=1: 0.794093；n_init=50: 0.993267；fixed抽樣: 0.900145 | 位置面向主導、第三群需另看碰撞表 | feature_set: ARI 0.243–0.243; spatial: ARI 0.918–0.918; threshold: ARI 0.960–0.960; proportion: ARI 0.313–0.731; intersection_definition: ARI 0.366–0.366; weighting: ARI 0.293–0.293 | 保留候選、待4.6／4.7；Ward_sub受影響摘要停用 |
| A-M03-K2 | 0.125136 | n_init=1: 0.460982；n_init=50: 0.991228；fixed抽樣: 0.908772 | 條件式多面向輪廓 | feature_set: ARI 0.897–0.897; spatial: ARI 0.651–0.651; threshold: ARI 1.000–1.000; proportion: ARI 0.426–0.906; intersection_definition: ARI 0.761–0.761; weighting: ARI 0.020–0.020 | 保留候選與必要比較、未最終選模 |
| A-M04-K3 | 0.137610 | n_init=1: 0.738246；n_init=50: 1.000000；fixed抽樣: 0.852885 | 位置面向主導、第三群需另看碰撞表 | feature_set: ARI 0.251–0.251; spatial: ARI 0.695–0.695; threshold: ARI 1.000–1.000; proportion: ARI 0.685–0.803; intersection_definition: ARI 0.361–0.361; weighting: ARI 0.218–0.218 | 保留候選與必要比較、未最終選模 |



### 表七：研究發現



| Finding | 主要支持證據 | 反對證據 | 適用條件 | 建議狀態 |
| --- | --- | --- | --- | --- |
| 01 | 既有核准成果保持原樣 | 本次不重分析 | 原已核准範圍 | 維持已核准 |
| 02 | A/B M04 K2 S1 full ARI 0.973737／0.973775；strict仍有廣義及嚴格比例差 | A2／權重／移除位置造成低ARI；非獨立驗證，2025未做 | 明示特徵及權重的路口導向分類 | Supported with qualification；成員method-dependent；待學生核准 |
| 多面向候選素材 | M03 K3有20/23規格保留三組雙方向 | M10、M01及weight限制；原Silhouette約0.124；歷史Ward_sub摘要停止引用 | 指定尺度與特徵等權，非自然三群證明 | 保留候選素材，未強制新增正式Finding |



### 表八：最終狀態



| 狀態 | 結果 |
| --- | --- |
| Unit4.4學生審查 | 已接受技術報告 |
| 方案C | 維持採用 |
| Unit4.5執行授權 | True |
| Unit4.5技術完成 | 81組完成；歷史Ward子樣本解讀附停止使用限制 |
| Unit4.5人工審查 | 待確認 |
| Unit4.3歷史補充 | fixed233與全部家族2853逐列保存；受影響主要Ward_sub不作新解讀 |
| Finding01 | 維持已核准 |
| Finding02 | 待學生核准 |
| 最終K | 尚未決定 |
| 最終Pipeline | 尚未決定 |
| Unit4.6技術準備 | 本地條件具備，須先審查歷史Ward範圍限制及本單元 |
| Unit4.6執行授權 | False |
| TrackB實際分析 | 尚未執行 |
| Full Mode B reproduction | 未驗證；固定hash依賴及來源授權限制仍保留 |
| 教師及全組核准 | 待確認 |
| Git Commit | 未由Codex執行 |
| Git Push | 未由Codex執行 |



## 學生交付

請先檢閱本報告的歷史Ward限制、Notebook、PROJECT diff與獨立驗證；再由實際成員於VS Code自行stage、commit、push。建議訊息：`Complete Unit 4.5 fixed-K sensitivity and document historical alignment limits`。本次未替任何成員建立Git作者或提交。停止於Unit4.5，等待審查與下一單元授權。
