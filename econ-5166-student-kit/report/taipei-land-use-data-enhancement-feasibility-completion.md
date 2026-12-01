# Unit 5.3A — Land Use Data Audit & Enhancement Feasibility Completion Report

2026-12-01；繁體中文；Mode A。原5.3成果保留。

## A. Executive Summary

**結果：本地可行性稽核與已授權有限GIS完成，建議目前保留方案A正式基準，Pending國土利用向量的年份、學術取得與使用權資訊；不直接採用B/C/B+C。**

原Q約93.6225km²，互斥主要來源是單一未分類47.9255、未涵蓋24.8685及敏感幾何20.8254km²。前10大Q里占63.20%，北投與士林合占67.35%；不能將全市面積改善等同等里研究資訊增加。296是五欄分類鍵數，不是296個未知類別。

兩候選圖資與Q的幾何聯集78.7673km²，但國家公園屬不同法定制度。36里主計粗研究語義相容的條件增益只有0.315029km²，未外推其他420里，沒有改正式B2。有限資訊更新後面積加權65.2551%、等里75.8718%，20組差界限仍全部含0。這不是資料改善失敗，也不能以較大群差作資料選擇目標。

國土利用提供不同於法定分區的實際利用背景，有研究潛力；免費圖台不等於免費取得向量。學術短期WFS/API須申請，詳細SHP有付費管道。未取得本研究可用向量、逐片調查年及再現/散布權利，因此**C的GIS試驗Blocked，未執行**。可行性研究完成不等於C可正式採用。

完成原資料／候選來源／36里試驗／2280里類界限及20群差／120假設情境／四權重評估、18圖與乾淨Notebook。68項驗收為67 Pass及1 Blocked（C向量GIS子項；B幾何核對已完成），沒有將未執行試驗標Pass。最終學生決策Pending，立即停止5.3A。

## B. Execution Context

學生本次接受5.3技術及限制，授權5.3A稽核、免費合法來源取得及有限GIS；5.4暫緩。Protocol1.0、權重與選樣規則先凍結再運算。正式B2、五個Chapter4模型、原labels/names、Finding01–04及候選05、GMM OptionC全部保留。無C負擔、GMM外部、模型/Scaler/先驗擬合、TrackB、5.3B/5.3C/5.4/Chapter6分析或正式下一單元計畫。

已依AGENTS、PROJECT、FINDING-RULES、README、data-preparation/stat-analysis/data-processing/maintain-project-context及教師.ipynb範本。依學生明示將可行性GIS與下載保存在隔離temp，不建立正式新版processed資料；Notebook沿原Background、套件、實際前十筆、全部使用變數摘要及24研究章節。沒有安裝套件、改環境或產生HTML。

預定DA詹明翰、DE謝子詮、PM曾翊涵；三共同作者保持。Codex實際協助程式、來源調查、GIS、圖表、數值核對與交付；個別人工工作、教授及全組驗收尚待確認，不從角色或Git作者推定。

起始main、HEAD/cached origin/main=`c0a59f45f34db5063d17086596824d15761fbcee`；PROJECT已有修改，5.2/5.3原129未追蹤檔、stage空。609必要來源expected與975前序檔hash受保護，PROJECT是唯一獲授權更新例外。不以本次觀測hash替換歷史expected；未fetch或確認即時遠端。12授權負向測試實際拒絕越界、付費/申請、錯指紋及fit。

## C. Existing Data Quality Audit

沿原105一致工作修復、38敏感包絡、1e-4m分區overlay grid及0.1m²逐里容差；不改固定里界。原R/Q重建與正式B2逐里面積最大差皆0，分割數值最大誤差0.010989m²。各類先同類聯集，跨類/已知未知/敏感扣除，不設優先類；Q包含未分類、敏感/交疊與未涵蓋聯集。共同Q不是各問題面積和。

互斥原子共16組，超過一個來源旗標另列混合原因；未分類複合字串來源0，不能把已辨識mixed_special_use當未知。未歸因約0.505m²及signed逐里殘差保留。原已辨識類別含其他公共設施、交通、農保、水域等，不將它們塞入核心五類，不改完整里面積分母、不正規化五類、不用Q中點。

原主群等里覆蓋78.2092%/74.8377%/73.6253%；面積加權78.0861%/62.5046%/57.4301%。群1/2大面積里影響不同，不以事故外部效果選字典或選樣。

## D. Option B Assessment

[臺北官方主細計資料](https://data.taipei/dataset/detail?id=3bab0a01-7936-4218-8cb5-f74dfcb43dda)的2025-01內容說明、2026-04-09資源日期與法定生效日不同；主計2,008,868bytes原已保存Unit1.4，本次重用原SHA而非新取得。3840面中136無效，工作副本比較linework/structure/buffer0並保留修復面積/敏感包絡；原候選檔及正式界線未寫入。排除範圍及無使用分區圖徵。主計無PRJ，以三個不同面圖徵和已獨立驗證細計控制的形狀差0–0.006587m支持Grade B工作3826，非官方認證。

最多36里依12區原覆蓋min/nearest-median/max、ID平手選取；最高值平手採排序最後ID，規則透明，不依群/效果。主計只在原未涵蓋區、相同code/name與原v2唯一研究類別、扣除未知/交疊/敏感後計條件增益。此為原粗分類可比的有限資訊試驗；不證明法定優先、精細管制或兩年適用。原可靠細計不覆寫。主計與Q重疊78.628656km²，不能全算已分類。

[國家公園署官方開放目錄](https://data.gov.tw/dataset/174421)明列第4次通盤檢討：2022-02-16核定、2022-04-08公告；本次取得範圍ZIP18,713bytes與分區ZIP420,933bytes，內RAR由既有Windows tar解開。1範圍與27分區皆有效，XML明列EPSG3826；幾何範圍/分區聯集差另有完整診斷。國家公園∩Q=48.105295km²；**遊憩/一般管制/保護等區不得轉成原五類**。可提供不同制度背景，原變數已確認增益0。

未分類陽明山公園按原鍵保留，候選字典296列有來源、理由、信心及待審查狀態，無新正式對照表。[地籍分區屬性](https://data.gov.tw/dataset/145623)是CSV，缺同期地籍面/母子號/多分區與權利核驗，不做全市地籍重建。兩候選Q交集47.966622km²，聯集78.767329，避免直接相加。

36里條件主計增益0.315029km²，主要新增住宅約0.247031km²，其餘原其他研究類別另列。這是conditional Tier1，需接受精度、原粗分類、時間等假設；不是正式採用。未試驗420里保持原I/Q/L/U；有限資訊全456更新不叫全市重新分類。Q_specific=Q−已辨識全部相容類別；I*=I+相應目標增益，界限合理嵌在原界限，無強迫裁切。

全部20差界限仍含0，寬度相對縮小約1.035%–1.267%。另保存10/25/50/75/90/100%排除Q、I固定的120組假設情境和方向辨識需超過之門檻；門檻不是採用或可達成改善目標。界限非CI、非sharp joint bounds，各類上界不必可同時達成，不計bounds SMD。

## E. Option C Assessment

[NLSC官方介接說明](https://www.nlsc.gov.tw/cp.aspx?n=16732)區分免費瀏覽/多數WMS與需政府或學術短期申請的WFS及國土利用API。開放CSV統計無法取代里層面積向量。本次不註冊、不申請、不購買或繞過存取；C向量資料筆數、bytes、完整涵蓋、逐片年份為NA，C的GIS不是Pass。

[114年度第2批成果公告](https://www.nlsc.gov.tw/NLSC_Content.aspx?n=11987&s=336098&sms=11699)為2026-01-13，2026-02-06供應，臺北只列部分地區；不可當456里皆2025。人口集中地區與森林更新週期不同；仍須取得每面影像／調查／製作年。實際取得範圍與資料散布/離線保存/衍生表研究發布權利待學生先確認。網站公開不代表受管制向量可公開Git。

官方分類PDF已實際取得並按八前綴建立獨立actual_use_*候選。這些是實際利用面積概念，不是法定分區、樓層使用量、活動人口、VKT或事故暴露。混合住宅不直接加純住宅、森林不當都市公園。完整互斥涵蓋方可按固定里面積算比例；未知不能填0。Land-use mix固定官方第一級J=9、0ln0=0；不完整全里H=NA，建成環境條件mix需另命名/分母/J，不在本次選定或實算。

[官方收費標準](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0060114)及[內政部FAQ](https://www.moi.gov.tw/News_toggle3.aspx?PageSize=30&_CSN=1641&n=8369&page=8&sms=9015)提供每幅計價與申請管道；首次非加值電子檔150元/幅的說明可作詢價起點。總價須先確認涵蓋全456里的1:5000幅數、適用產品與現行供應條件；學校可能減費須審查，不宣稱學生自動免費。本次支出0。

## F. Comparative Decision Assessment

四維度0–5、權重.30/.30/.25/.15及四組敏感權重在試驗前固定；高可行性分數代表低成本。A品質2/契合3/新資訊0/可行性5，B品質及新增資訊未知、契合3/可行性2，C與B+C品質及成本未知、契合4/新資訊潛力4。分數為透明研究判斷，非模型／教師標準／統計證據。NA不補3，不依不完整總分排名；圖18未知範圍只是未知取0–5的數學界，不是估計或CI。B+C的資訊/工程可重疊，不直接加總。

來源、授權、概念、可取得性、時間、不任意映射、不依效果選資料及原成果保護是不可補償前提。四權重均不改「C待取得與年份/權利資訊」的狀態。A低成本保留已完成研究但接受未知與界限；B需額外全市語義/版本/工程審查，有限增益不支持直接重建；C可能更貼近活動背景，但當前品質與取得成本未知，不能先宣布優於B；B+C待雙方條件成立才議互補。

Chapter5可增加分層環境描述，B若成立可縮小測量不確定性，不能保證增加群差；Chapter6可另議連續組成與環境的條件關聯，非暴露／因果。若取得/年份/權利或新增資訊不值得成本，退出擴充、維持A；返回5.4仍需另授權。下一步只供學生決策及必要資料，不產生正式5.3B/5.3C/5.4計畫。

## G. Delivery and Acceptance

[正式Notebook](../finding/taipei_land_use_data_enhancement_feasibility.ipynb)有24研究章節，乾淨DSSI Urban Crash kernel實際26格／18內嵌PNG／0error，無模型擬合與網路下載/GIS重做。全部使用變數、類別有效分母、實際前10筆及原Background順序保留。GIS準備在data/code；取得與工作幾何存獨立ignored temp，只交來源/幾何hash及診斷，不發布原候選。JSON/CSV/圖/Notebook重開核對；無pickle、HTML或新環境。

獨立驗證43項含原檔/原面積、互斥原子與Q聯集/重疊、來源SHA/CRS、候選聯集、固定原界36里增益面積、原與新L/U/20群差/120情境、缺值權重與未授權狀態；24人工GIS/數值及12負向案例。原始repair重建沿凍結helper，獨立驗證用另一組集合及數值式，不冒稱人工GIS認證或FullModeB。原處理895秒、候選pilot196秒約值是本機實測，正式開發工時/完整C規模未知。

建置曾因原helper方法名修正而中斷於任何新正式輸出之前；更正後接續原始重建。下載最初沙箱proxy無法連線，依授權改官方直接讀取成功，未繞過遠端存取控制；TGOS網頁外殼不作完整metadata證據，使用官方CSV及實際XML。DataFrame碎片與字型快取提示不影響數值或既有中文字型。既有Windows Jupyter ACL流程執行kernel，未安裝套件。

975前序檔與609必要expected一致；PROJECT唯一授權修改，保留既有未提交內容與歷史。main/HEAD/cache維持`c0a59f45f34db5063d17086596824d15761fbcee`、stage空；無fetch、stage、commit、push、pull/reset或分支操作，無即時遠端推送證據。個別人工貢獻及教授/全組驗收待確認。ModeA依原固定ZIP、來源授權與本地隔離候選hash；FullModeB/跨機器未驗證。

## 必要摘要表

比例以%／差以pp；幾何聯集與里加總各有明示，NA不是0。

### 表一：原資料品質核對

| Metric | Historical result | Recomputed result | Difference | Status |
| --- | --- | --- | --- | --- |
| 固定里數 | 456 | 456 | 0 | Pass |
| 固定里面積 km² | 268.550083831 | 268.550084 | <1e-9 | Pass |
| 面積加權覆蓋% | 約65.14 | 65.137772 | 歷史僅四捨五入；逐值差0 | Pass |
| 等里平均覆蓋% | 原B2逐里mean | 75.594688 | 0 | Pass |
| Q里加總 km² | 約93.62 | 93.622542 | 歷史僅兩位；逐值差0 | Pass |
| 方向可辨識 | 0/20 | 0/20 | 0 | Pass |


### 表二：不確定面積互斥來源分解

| Source | Area km² | Share of Q % | Affected villages | Evidence confidence |
| --- | --- | --- | --- | --- |
| 原圖未涵蓋（互斥部分） | 24.868475 | 26.562486 | 456 | direct reconstructed geometry |
| 單一未分類（互斥部分） | 47.925497 | 51.190126 | 11 | direct reconstructed geometry |
| 未分類複合分區 | 0 | 0 | 0 | direct reconstructed geometry |
| 跨類重疊（單獨） | 0.000871 | 0.00093 | 184 | direct reconstructed geometry |
| 已知未知重疊（單獨） | 0 | 0 | 3 | direct reconstructed geometry |
| 敏感幾何（單獨） | 20.825424 | 22.244027 | 62 | direct reconstructed geometry |
| 混合原因 | 0.002275 | 0.002429 | 51 | direct reconstructed geometry |
| 未歸因幾何 | 0.000001 | 0.000001 | 61 | explicit unassigned residual |
| 互斥加總（另signed殘差） | 93.622542 | 100 | 非各影響里數相加 | 逐里殘差另存 |


### 表三：十二行政區不確定面積

| District | Total km² | Recognized km² | Unknown km² | 面積加權覆蓋% | Main source |
| --- | --- | --- | --- | --- | --- |
| 松山區 | 8.681489 | 7.108678 | 1.572812 | 81.883158 | 原圖未涵蓋（互斥部分） |
| 信義區 | 11.242119 | 8.706807 | 2.535312 | 77.448093 | 原圖未涵蓋（互斥部分） |
| 大安區 | 11.341387 | 8.566078 | 2.775309 | 75.529369 | 原圖未涵蓋（互斥部分） |
| 中山區 | 13.918233 | 9.861519 | 4.056714 | 70.853241 | 原圖未涵蓋（互斥部分） |
| 中正區 | 7.541171 | 5.646374 | 1.894797 | 74.873974 | 原圖未涵蓋（互斥部分） |
| 大同區 | 4.768702 | 3.490508 | 1.278194 | 73.196182 | 原圖未涵蓋（互斥部分） |
| 萬華區 | 7.450214 | 6.095269 | 1.354946 | 81.813335 | 原圖未涵蓋（互斥部分） |
| 文山區 | 31.250331 | 21.264003 | 9.986328 | 68.044089 | 敏感幾何（單獨） |
| 南港區 | 21.953596 | 20.605882 | 1.347714 | 93.861076 | 原圖未涵蓋（互斥部分） |
| 內湖區 | 31.943101 | 28.178149 | 3.764951 | 88.213569 | 原圖未涵蓋（互斥部分） |
| 士林區 | 61.078025 | 33.058271 | 28.019754 | 54.124656 | 單一未分類（互斥部分） |
| 北投區 | 57.381714 | 22.346004 | 35.03571 | 38.942727 | 單一未分類（互斥部分） |


### 表四：未知分類改善優先順序

| Original code/label | Current | Q交集km²（非互斥） | Proposed | Evidence | Improvement |
| --- | --- | --- | --- | --- | --- |
| 陽明山公園 | unclassified | 47.925545 | 保持未知／另法定制度 | 原v2＋國家公園不同制度 | 已驗證字典增益0；非所有交集可改善 |
| D28 溫泉產業特定專用區 | mixed_special_use | 0.0208 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D19 休閒農業特定專用區 | mixed_special_use | 0.008994 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| R5 特定休閒旅館住宅專用區 | mixed_special_use | 0.000003 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| RR4 住商混合區 | mixed_special_use | 0.000003 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D15 露營場專用區 | mixed_special_use | 0.000003 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D16 科技產業專用區 | mixed_special_use | 0.000002 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| RD 駐華使領館辦公暨住宅專用區 | mixed_special_use | 0.000002 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| IF 產業服務區 | mixed_special_use | 0.000002 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| REC 特定專用區(一) | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| RED 特定專用區(二) | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| B5 特定觀光商業專用區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| B 商業區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D 特定專用區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D5 敦化南北路特定專用區(B區) | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D4 敦化南北路特定專用區(A區) | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| BAI 捷運開發區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| BAC 工商混合區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| D29 電信及社會福利專用區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |
| BAH 聯合開發區 | mixed_special_use | 0 | 保持mixed_special_use | 原v2；不以字串拆類 | 已驗證字典增益0；非所有交集可改善 |


### 表五：候選來源比較

| Source | Publisher | Reference date | Coverage | Format | Cost | License | Access |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 臺北市都市計畫主要及細部計畫 | 臺北市都市發展局 | 2025-01內容說明；資源2026-04-09，法定生效日未證實 | 全市主計畫3840面；原細計15518面 | SHP無PRJ | 免費 | 政府資料開放授權條款1.0 | 既有Unit1.4證據包重用，非新取得 |
| 陽明山國家公園第4次通盤檢討範圍及分區 | 內政部國家公園署／陽明山國家公園管理處 | 2022-02-16核定／2022-04-08公告；XML2022-10-14 | 完整公園範圍1面及27分區；與臺北固定界實際相交 | ZIP內RAR內SHP，XML明列3826 | 免費 | 政府資料開放授權條款1.0，官方目錄連結TGOS | 2026-12-01臺北時間實際取得 |
| 臺北市土地使用分區地號資料 | 臺北市都市發展局 | metadata2026-10-13；半年更新，個別生效時間不明 | 地段地號屬性；未取得相容同期全市地籍面 | CSV地號，非面幾何 | 屬性免費；同期地籍圖取得條件未驗證 | 屬性OGL1；地籍幾何另議 | metadata only |
| 國土利用現況調查成果數值資料／WFS | 內政部國土測繪中心 | 114年度第2批2026-01-13公告；臺北僅部分地區，2026-02-06供應 | 全國產品；456里調查年與面圖涵蓋未逐片核驗 | 詳細SHP／需申請WFS；開放CSV僅統計 | 免費圖台/WMS不等於免費向量；學術短期服務需申請；SHP首次非加值每幅150元（總幅數/最終報價待確認） | WFS/API申請條件及成果再散布限制須逐項確認；不套用一般網站OGL到受管制向量 | Blocked：未授權申請/購買；無可直接取得之本研究向量 |


### 表六：方案B實際改善證據

| Method | Geometric Q overlap km² | Verified conditional km² | Potential | Remaining uncertainty |
| --- | --- | --- | --- | --- |
| 字典 | 47.925545 | 0 | 國家公園特殊制度，不直接改五類 | 原未知保留 |
| 主計 | 78.628656 | 0.315029 | Tier2；全市語義未知 | GradeB/時間/優先及420里未試驗 |
| 國家公園 | 48.105295 | 0 | 不同制度Tier2 | 原五類不自動排除 |
| 其他地籍 | NA／未驗證 | NA／未驗證 | Tier3 metadata | 同期面與key/權利 |
| 不重複聯集 | 78.767329 | 0.315029 | 交集47.966622km²已扣 | 非將78.7673計入原R |


### 表七：原與有限資訊更新覆蓋

| Metric | Existing | Conditional pilot update | Full-city estimate | Limitation |
| --- | --- | --- | --- | --- |
| 面積加權覆蓋% | 65.137772 | 65.25508 | 未外推 | 全456有限資訊更新，420里原資訊 |
| 等里平均覆蓋% | 75.594688 | 75.871752 | 未外推 | 同上 |
| Q km² | 93.622542 | 93.307513 | 未外推 | 里加總口徑 |
| 群0等里覆蓋% | 78.209165 | 78.393295 | 未外推 | 原群固定，非新外部Finding |
| 群1等里覆蓋% | 74.837734 | 75.150645 | 未外推 | 原群固定，非新外部Finding |
| 群2等里覆蓋% | 73.625285 | 73.965112 | 未外推 | 原群固定，非新外部Finding |


### 表八：完整20組辨識界限（非CI）

| Variable/model | Comparison | Original pp | Candidate pp | Width reduction pp | Evidence |
| --- | --- | --- | --- | --- | --- |
| residential_observed_share/primary | 0-1 | [-20.979529,25.973572] | [-20.748186,25.707874] | 0.497041 | 36里條件Tier1；未試驗保持原界限 |
| residential_observed_share/primary | 0-2 | [-28.413054,19.752495] | [-28.223127,19.418466] | 0.523957 | 36里條件Tier1；未試驗保持原界限 |
| residential_observed_share/primary | 1-2 | [-32.595792,18.941189] | [-32.324295,18.559947] | 0.652739 | 36里條件Tier1；未試驗保持原界限 |
| commercial_observed_share/primary | 0-1 | [-28.451164,18.501937] | [-28.138253,18.317807] | 0.497041 | 36里條件Tier1；未試驗保持原界限 |
| commercial_observed_share/primary | 0-2 | [-31.973105,16.192445] | [-31.633278,16.008315] | 0.523957 | 36里條件Tier1；未試驗保持原界限 |
| commercial_observed_share/primary | 1-2 | [-28.684207,22.852774] | [-28.344380,22.539863] | 0.652739 | 36里條件Tier1；未試驗保持原界限 |
| industrial_observed_share/primary | 0-1 | [-23.297445,23.655656] | [-22.984533,23.471527] | 0.497041 | 36里條件Tier1；未試驗保持原界限 |
| industrial_observed_share/primary | 0-2 | [-23.931688,24.233862] | [-23.591860,24.049732] | 0.523957 | 36里條件Tier1；未試驗保持原界限 |
| industrial_observed_share/primary | 1-2 | [-25.796509,25.740472] | [-25.456682,25.427560] | 0.652739 | 36里條件Tier1；未試驗保持原界限 |
| educational_observed_share/primary | 0-1 | [-25.133476,21.819625] | [-24.820040,21.636020] | 0.497041 | 36里條件Tier1；未試驗保持原界限 |
| educational_observed_share/primary | 0-2 | [-24.551680,23.613869] | [-24.211645,23.429947] | 0.523957 | 36里條件Tier1；未試驗保持原界限 |
| educational_observed_share/primary | 1-2 | [-24.580471,26.956511] | [-24.240960,26.643282] | 0.652739 | 36里條件Tier1；未試驗保持原界限 |
| park_green_observed_share/primary | 0-1 | [-21.208994,25.744107] | [-20.896123,25.559937] | 0.497041 | 36里條件Tier1；未試驗保持原界限 |
| park_green_observed_share/primary | 0-2 | [-21.598483,26.567067] | [-21.258086,26.383507] | 0.523957 | 36里條件Tier1；未試驗保持原界限 |
| park_green_observed_share/primary | 1-2 | [-25.551755,25.985226] | [-25.211318,25.672925] | 0.652739 | 36里條件Tier1；未試驗保持原界限 |
| residential_observed_share/comparison | 1-0 | [-14.946554,34.015015] | [-14.559787,33.895042] | 0.506739 | 36里條件Tier1；未試驗保持原界限 |
| commercial_observed_share/comparison | 1-0 | [-20.351296,28.610272] | [-20.203853,28.250977] | 0.506739 | 36里條件Tier1；未試驗保持原界限 |
| industrial_observed_share/comparison | 1-0 | [-24.770761,24.190807] | [-24.623318,23.831511] | 0.506739 | 36里條件Tier1；未試驗保持原界限 |
| educational_observed_share/comparison | 1-0 | [-24.356930,24.604638] | [-24.209157,24.245672] | 0.506739 | 36里條件Tier1；未試驗保持原界限 |
| park_green_observed_share/comparison | 1-0 | [-24.983106,23.978463] | [-24.835468,23.619361] | 0.506739 | 36里條件Tier1；未試驗保持原界限 |


### 表九：方案C資料可行性

| Requirement | Actual evidence | Status | Remaining |
| --- | --- | --- | --- |
| 全市涵蓋 | 官方產品全國；本研究456里向量未取得 | Blocked | 逐片範圍與紀錄數 |
| 2024–25適切 | 114批次僅臺北部分，非全部2025 | Blocked | 每面影像/調查/製作年 |
| 向量 | SHP/WFS存在，未取得 | Blocked | 須申請/購買 |
| 分類 | 官方PDF已下載核對 | Pass | 實際資料欄位仍待檔案 |
| 免費取得 | 免費圖台/多數WMS；學術WFS/API需申請 | Conditional | 不代表自由向量下載 |
| 人工申請 | 未代送；學生需先決定 | Not executed | 校方與NLSC條件 |
| 使用/散布 | 受管制向量條件未確認 | Blocked | 保存/再現/衍生表發布權 |
| GIS處理 | 有候選格式但無向量可試 | Blocked | 實際pilot未執行，不標Pass |


### 表十：實際土地利用候選變數

| Variable | Official prefix | Feasibility | Research value | Limitation |
| --- | --- | --- | --- | --- |
| actual_use_commercial_share | 0501 | conditional; no actual vector acquired | 商業活動用地，非商業分區 | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_pure_residential_share | 0502 | conditional; no actual vector acquired | 純住宅，不將混合住宅全算純住宅 | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_mixed_residential_share | 0503 | conditional; no actual vector acquired | 住宅占50%以上之混合使用住宅，非全樓層比例 | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_manufacturing_share | 0504 | conditional; no actual vector acquired | 製造業利用，非所有法定工業 | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_transport_share | 03 | conditional; no actual vector acquired | 交通使用，非VKT | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_school_share | 0602 | conditional; no actual vector acquired | 學校用地，非學生或暴露 | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_park_green_square_share | 0702 | conditional; no actual vector acquired | 公園綠地廣場，非所有森林 | 完整互斥面/固定A；逐片年；非暴露 |
| actual_use_forest_share | 02 | conditional; no actual vector acquired | 森林另列，不能直接當都市公園 | 完整互斥面/固定A；逐片年；非暴露 |


### 表十一：成本效益比較

| Dimension | A | B | C | B+C |
| --- | --- | --- | --- | --- |
| 資料品質 | 2 | NA／未驗證 | NA／未驗證 | NA／未驗證 |
| 研究適切 | 3 | 3 | 4 | 4 |
| 新增資訊 | 0 | NA／未驗證 | 4 | 4 |
| 可行性（高=低成本） | 5 | 2 | NA／未驗證 | NA／未驗證 |
| 資料成本 | 0新支出 | 免費候選已取得／正式工程待估 | 學術申請或150元/幅起點，總價NA | 非B+C直接相加 |
| GIS工作量 | 低 | 中至高 | 未知至高 | 高、可共用部分驗證 |
| 時間適切 | 原快照限制 | 主計生效年未確認／公園另制度 | 逐片年份未核驗 | 兩套概念各保留 |
| 授權 | 既有依賴保持 | OGL候選；不發布原始 | 申請條件待確認 | C為必要前提 |
| Chapter5價值 | 保留條件描述 | 縮小測量界限潛力有限已驗證 | 實際利用獨立補充潛力 | 概念互補 |
| Chapter6價值 | 原分區條件背景 | 規劃管制背景 | 活動使用背景但非暴露 | 不混欄位及分母 |
| 主要風險 | Q大、方向未辨識 | 把Tier2當改善 | 資料/年份/權利未解 | 工程與概念複雜 |
| 整體 | 可保留正式基準 | 條件候選，不直接重建 | Pending必要資訊 | Pending雙方前提 |


### 表十二：研究建議

| Decision | Recommendation | Support | Counter | Student action |
| --- | --- | --- | --- | --- |
| A | 目前保持 | 既有可用、低額外成本 | Q大與方向限制 | 是否接受本次技術與限制 |
| B | 不直接正式建置 | 有限0.3150km²條件增益 | 主計時點/制度/範圍，未全市語義 | 共同審查條件對應 |
| C | 先補必要資訊 | 可提供不同的實際利用背景 | 向量/逐片年/權利/總價未知 | 確認學術短期取得與年份權利 |
| B+C | 待雙方必要條件 | 概念可互補 | 不能加總分數/成本或混量測 | 資料取得後再共同決策 |


### 表十三：若學生希望取得實際利用資料

| Data | Official URL | Required scope | Cost | Student action | Expected use |
| --- | --- | --- | --- | --- | --- |
| 國土利用現況數值SHP或學術短期WFS/API | https://www.nlsc.gov.tw/cp.aspx?n=16732；https://whgis-nlsc.moi.gov.tw | All original456Taipei villages; matching1:5000sheets; nearest confirmed2024/2025 observation; requesteachpolygonreferenceimage/survey/productiondate and fullclasslegend; 114batch2alone insufficient | PublishedfeeandofficialFAQ; fullTaipeisheetcount/finalquote notverified; school50%reduction requireseligibilityreview, notautomaticallyfree；首次非加值150元/幅官方說明，總價NA | Decide whethertoaskinstitution/NLSCaboutacademicserviceandcompatibleyear/scope/rights; noapplicationauthorizedbythisunit | 八候選實際使用比例／條件式mix；非本次正式建置 |


### 表十四：最終研究狀態

| Status | Result |
| --- | --- |
| 5.3技術接受 | True |
| 5.3A執行授權 | True |
| 5.3A本地可行性完成 | True；C向量pilot Blocked如實保留 |
| 原B2修改 | False |
| B可行性 | 有限條件增益；全市正式語義未核准 |
| C可行性 | 管道存在；取得/年份/權利Blocked |
| 正式B/C採用 | False |
| 購買/人工申請 | Not executed |
| Findings01–04 | 保留核准原版 |
| Finding05 | 候選保持 |
| GMM | OptionC診斷 |
| 主要/對照 | A-M03-K3 / A-M04-K2 |
| Model fits | 0 |
| 5.3B/5.3C/5.4/Chapter6授權 | False |
| FullModeB/跨機器 | 未驗證；局部原GIS重建不等於全模式 |
| Git Commit/Push | 未執行；即時遠端未核對 |
| Student final decision | Pending |


## 最後20項研究問題

| # | 研究問題 | 實際回答 |
| --- | --- | --- |
| 1 | 原本約93.62平方公里的不確定面積主要來自哪些因素？ | 主要互斥來源為未分類47.9255 km²（51.1901%）、未涵蓋24.8685（26.5625%）、敏感幾何20.8254（22.2440%）；其餘跨類／混合與微殘差另列，不能把非互斥旗標相加。 |
| 2 | 有多少不確定面積屬於圖資未涵蓋？ | 未涵蓋非互斥旗標24.870662 km²；互斥單獨來源24.868475 km²，差額主要與敏感幾何等同時成立。 |
| 3 | 有多少來自原分類字典及複合分區問題？ | 唯一未分類五欄鍵的非互斥Q交集47.925545 km²；不是296個未知類型。未分類複合字串來源0；既有mixed_special_use不能任意拆成五類。 |
| 4 | 有多少來自幾何重疊或其他技術問題？ | 敏感幾何單獨20.825424 km²（非互斥包絡20.827694）；跨類單獨0.000871 km²、多原因0.002275 km²。不能把全部技術旗標重複加總。 |
| 5 | 是否仍有無法合理歸因的不確定面積？ | 有約0.505 m²的互斥未歸因幾何，另逐里加總數值殘差合計約−0.0059 m²；全部保留，逐里殘差最大0.001553 m²，小於原0.1 m²核對容差。 |
| 6 | 不確定面積是否集中在少數大型行政里或行政區？ | 是。前5／10大Q里占47.12096%／63.19684%；北投35.0357與士林28.0198 km²合占67.35073%。面積加權改善不必等於等里研究增益。 |
| 7 | 原分類字典是否具有明確且低成本的改善空間？ | 沒有已確認可低成本重分類的大面積五類增益。原未知陽明山公園涉及不同法定制度；原其他已辨識類別保持。候選296鍵表逐項保留來源、信心與不採用狀態。 |
| 8 | 主要計畫圖資可以補充多少原不確定面積？ | 主計與Q幾何交集78.628656 km²；36里條件相容主計增益0.315029 km²。前者不是可分類量，後者不可外推。 |
| 9 | 主要計畫與細部計畫的分類語義是否相容？ | 相同代碼與名稱且原v2唯一分類者可作條件式粗研究對應；主細計細緻度、管制內容、時間與法律優先未全面認證，不能直接全部合併。 |
| 10 | 國家公園圖資能否提供可驗證的補充資訊？ | 能驗證另一制度的地理資訊：原Q∩公園48.105295 km²。XML明示3826、第四次通盤檢討27分區；對原五類的已確認增益0。 |
| 11 | 地籍層級資料是否值得投入？ | 目前不建議。免費地號屬性CSV不等於同期可用面圖；需地籍幾何、母子號及多分區規則、時點與權利，工作量高而尚無已驗證增益。 |
| 12 | 方案 B 有多少已實際驗證的改善效益？ | 36里條件主計增益0.315029 km²；字典及公園對原五類增益0。兩候選幾何聯集78.767329 km²為Tier2，不能升成已改善。 |
| 13 | 方案 B 是否可能有效縮小原分區辨識界限？ | 有限條件更新縮小20界限寬約0.497–0.653pp（相對1.035%–1.267%），仍0/20方向可辨識。另120組假設情境不代表可達成改善。 |
| 14 | 國土利用現況資料是否具有適合本研究的年份及地理涵蓋？ | 有114年度資料產品，但2026-01-13公告只說臺北部分地區；不能保證456里皆2025或事故前觀測。各面影像／調查／製作年及全市涵蓋仍未知。 |
| 15 | 國土利用現況資料是否可以免費合法取得？ | 免費瀏覽和多數WMS已確認；學術短期WFS/API有申請管道但未核准。詳細SHP有付費管道，首次非加值每幅150元之官方說明，總幅數、適用減費與最終報價待確認。沒有申請／購買。 |
| 16 | 方案 C 可以提供哪些原 Dataset B 未涵蓋的研究資訊？ | 可另描述純住宅、混合住宅、商業、製造業、交通、學校、公園綠地廣場與森林的實際利用；與法定分區概念不同，獨立actual_use_*欄位。 |
| 17 | 土地利用混合程度是否具有實際建置可行性？ | 公式及官方分類可行；實際建置待互斥完整向量與逐片年份。全里entropy固定J=9；未知面積不重新正規化冒充完整，森林／建成區條件mix須另命名、分母及J。 |
| 18 | 哪個方案對 Chapter 5 與 Chapter 6 的潛在研究價值較高？ | C對活動背景有新增資訊潛力，B補規劃管制背景；Chapter5可分層描述，Chapter6可另議連續組成與環境的條件關聯。取得、年份與權利未解，現不能宣布C優於B或正式採用。 |
| 19 | 額外資料工程及研究投入是否值得？ | 本次低成本有限稽核值得：釐清大面積缺口並避免任意改字典。直接全市重建B的效益未充分證實；C完整工程成本未知。保留A可低成本完成既有研究，但須接受辨識限制。 |
| 20 | 下一步應採用方案 A、B、C、B+C，還是繼續補充必要資訊？ | 建議Pending必要資訊，目前保留A正式基準；若學生願意先確認NLSC學術服務、2024/25逐片涵蓋與使用權，再共同決定B/C/B+C。不得自動開始5.3B／5.3C／5.4。 |


## 正式18張研究圖

- [原 B2 測量流程與固定契約](../finding/assets/taipei_land_use_data_enhancement_feasibility/01-measurement-workflow.png)
- [同一資料，面積加權與等里平均回答不同問題](../finding/assets/taipei_land_use_data_enhancement_feasibility/02-identified-uncertain-area.png)
- [不確定面積來源：互斥加總與非互斥旗標分開](../finding/assets/taipei_land_use_data_enhancement_feasibility/03-uncertainty-attribution.png)
- [十二行政區不確定面積及來源](../finding/assets/taipei_land_use_data_enhancement_feasibility/04-district-unknown-area.png)
- [原456里辨識覆蓋率：固定0–100%色階](../finding/assets/taipei_land_use_data_enhancement_feasibility/05-village-coverage-map.png)
- [不確定面積是否集中在少數大型行政里](../finding/assets/taipei_land_use_data_enhancement_feasibility/06-uncertainty-concentration.png)
- [未分類／特殊類別檢討按實際Q交集排序](../finding/assets/taipei_land_use_data_enhancement_feasibility/07-classification-area-priority.png)
- [主要計畫補充幾何不等於可相容分類](../finding/assets/taipei_land_use_data_enhancement_feasibility/08-main-detail-coverage.png)
- [國家公園第4次通盤檢討與原Q的實際重疊](../finding/assets/taipei_land_use_data_enhancement_feasibility/09-national-park-overlap.png)
- [實測語義條件增益與幾何潛力使用不同尺度](../finding/assets/taipei_land_use_data_enhancement_feasibility/10-verified-geometric-potential.png)
- [原分類字典：已辨識其他類別仍是有效資訊](../finding/assets/taipei_land_use_data_enhancement_feasibility/11-dictionary-review.png)
- [目的性樣本試驗與未試驗里原資訊保留](../finding/assets/taipei_land_use_data_enhancement_feasibility/12-baseline-pilot-coverage.png)
- [完整20組原與試驗辨識界限：非信賴區間](../finding/assets/taipei_land_use_data_enhancement_feasibility/13-conditional-bounds.png)
- [假設情境：I固定、Q減10/25/50/75/90/100%](../finding/assets/taipei_land_use_data_enhancement_feasibility/14-hypothetical-scenarios.png)
- [方案C取得及時間證據：未製作虛構全市年份地圖](../finding/assets/taipei_land_use_data_enhancement_feasibility/15-actual-use-acquisition.png)
- [八項實際利用候選變數：依官方分類，不混入原B2](../finding/assets/taipei_land_use_data_enhancement_feasibility/16-actual-use-classes.png)
- [方案A/B/C/B+C：未知項目保持NA，不作不完整排名](../finding/assets/taipei_land_use_data_enhancement_feasibility/17-option-comparison.png)
- [四組權重均不能消除來源取得與年份限制](../finding/assets/taipei_land_use_data_enhancement_feasibility/18-decision-sensitivity.png)

## Acceptance逐項

| # | 原條件 | Status | 具體證據／限制 |
| --- | --- | --- | --- |
| 1 | Unit 5.3 技術接受正確登錄 | Pass | unit53_student_review.json；接受技術及限制，非人工作業驗收 |
| 2 | Unit 5.3A 執行授權正確 | Pass | unit53a_student_approval及protocol SHA |
| 3 | Unit 5.4 暫緩狀態正確 | Pass | 5.4=False；未讀C研究值 |
| 4 | 研究架構補充紀錄完整 | Pass | research_framework_land_use_amendment |
| 5 | 前序固定成果指紋一致 | Pass | 609必要expected來源＋975前序檔hash |
| 6 | 原 Dataset B2 完整保留 | Pass | 原B2 bytes SHA未改 |
| 7 | 原正式模型保持不變 | Pass | 原五模型／labels／names前序hash保持 |
| 8 | 執行閘門及負向測試完成 | Pass | 12負向案例實際拒絕；正式fit阻擋 |
| 9 | 原土地分區測量定義完整 | Pass | original_measurement_contract_audit |
| 10 | 原全市覆蓋率核對 | Pass | 面積加權65.137772%、等里75.594688% |
| 11 | 原不確定面積核對 | Pass | Q93.622542 km²里加總與93.622541全市聯集分開 |
| 12 | 面積加權與等里平均正確區分 | Pass | 分母及估計目標各自保存 |
| 13 | 不確定面積來源分類完整 | Pass | 16互斥原子與八歸因類 |
| 14 | 非互斥問題旗標正確 | Pass | nonexclusive flags明示不可加總 |
| 15 | 互斥面積歸因正確 | Pass | atomic intersection/difference；多旗標歸mixed |
| 16 | 未歸因面積據實保留 | Pass | 未歸因約0.505m²、signed residual保留 |
| 17 | 未重複計算面積 | Pass | atom互斥／聯集獨立核對 |
| 18 | 行政區品質診斷完成 | Pass | district_uncertainty_audit，完整12區 |
| 19 | 逐里品質診斷完成 | Pass | village_uncertainty_audit，456唯一ID |
| 20 | 原20組辨識界限核對 | Pass | 原20界限逐項重算對照5.3，差<1e-12 |
| 21 | 原分類字典稽核完成 | Pass | 296鍵／15518面／原143 invalid及105/38政策 |
| 22 | 未知類別面積排序完成 | Pass | 按實際Q交集優先，不按筆數 |
| 23 | 候選分類具有來源依據 | Pass | 候選296鍵表；未知國家公園不任意映射 |
| 24 | 複合及特殊分區限制完整 | Pass | mixed_special及國家公園不同制度限制 |
| 25 | 其他已辨識類別政策合理 | Pass | 其他已辨識保持，不硬塞五類 |
| 26 | 主要計畫資料調查完成 | Pass | 既有官方主計archive重用＋實際診斷 |
| 27 | 主細計相容性評估完成 | Pass | code/name唯一粗研究對應；不得當法律優先 |
| 28 | 國家公園資料調查完成 | Pass | 官方第4次通盤檢討1範圍＋27分區已取得 |
| 29 | 地籍資料可行性評估完成 | Pass | CSV無同期面幾何，未執行地籍GIS |
| 30 | 候選來源 Registry 完整 | Pass | candidate_source_registry含來源/時間/成本/權利/存取 |
| 31 | 資料年份正確區分 | Pass | 公告/影像/調查/製作/資源時間分開 |
| 32 | 研究使用及重新分發授權區分 | Pass | metadata公開不等於受管制向量可散布 |
| 33 | 新取得候選資料具有合法依據 | Pass | 主計原OGL證據；公園官方目錄OGL1；無C向量取得 |
| 34 | 試驗資料獨立保存 | Pass | data/temp/unit53a隔離；正式B2不寫 |
| 35 | GIS pilot 範圍事前記錄 | Pass | 事前Protocol／pilot plan，36里非效果選樣 |
| 36 | CRS 及幾何診斷正確 | Blocked | B主計GradeB三對照／公園XML3826及有效幾何已核對；C無向量，GIS未執行 |
| 37 | 幾何覆蓋與語義辨識區分 | Pass | Tier1條件0.3150 vs Tier2聯集78.7673 km² |
| 38 | 多來源改善面積避免重複 | Pass | 聯集與主計/公園交集47.9666km²獨立核對 |
| 39 | 實測、潛在及未驗證改善區分 | Pass | Tier1/Tier2/Tier3及情境明確不同 |
| 40 | 類別特定不確定範圍定義合理 | Pass | verified singleton admissible sets；其他Q保守全候選 |
| 41 | 試驗辨識界限正確或說明未能估計原因 | Pass | 完整2280里類界限＋20群差；非CI/非sharp |
| 42 | 未試驗行政里維持原資訊 | Pass | 420未試驗里原L/U不變；未外推 |
| 43 | 假設情境清楚標記 | Pass | 120情境I固定、Q排除10/25/50/75/90/100% |
| 44 | 國土利用現況資料調查完成 | Pass | 官方來源/分類/年份/管道查證；實際向量試驗Blocked |
| 45 | 全市涵蓋及調查年份據實回報 | Pass | 114批次僅臺北部分；456里逐片年未核驗 |
| 46 | 方案C取得方式及成本評估完整 | Pass | 免費學術服務須申請、SHP付費；總價NA |
| 47 | 實際土地利用候選變數完整 | Pass | 八actual_use_*候選依官方PDF，未採用 |
| 48 | Land use mix 可行性評估完整 | Pass | 固定J=9、未知fullH NA、條件mix另分母 |
| 49 | 未混合法定分區與實際土地利用 | Pass | 國家公園/法定分區/實際利用不混 |
| 50 | Chapter 5 研究價值評估完成 | Pass | Chapter5分層描述價值及反證 |
| 51 | Chapter 6 研究價值評估完成 | Pass | Chapter6潛在背景關聯、非暴露／因果；未執行 |
| 52 | 方案A／B／C／B+C成本效益比較完成 | Pass | A/B/C/B+C四維度、工作量與成本限制 |
| 53 | 未將未知資訊虛構為數值 | Pass | 成本/品質NA，不填3或假年份 |
| 54 | 決策敏感度完成或說明限制 | Pass | 四權重完整；不完整總分不排名 |
| 55 | 最終建議具有支持及反對證據 | Pass | 保留A＋Pending補件，支持/反對/退出條件 |
| 56 | 未依群間效果量選擇資料 | Pass | 無事故群差選分類、來源或樣本 |
| 57 | 未修改正式分析資料 | Pass | 正式processed/raw與前序成果保持 |
| 58 | 未購買資料或提交申請 | Pass | 新增現金成本0，未購買/申請/帳號註冊 |
| 59 | 未重新擬合模型 | Pass | 模型fit0；無Scaler/先驗重估 |
| 60 | 未執行事故負擔或直接關聯分析 | Pass | 無C負擔／TrackB／Chapter6研究 |
| 61 | 正式Notebook執行完成 | Pass | 乾淨DSSI 26 code cells/18PNG/0errors |
| 62 | 獨立驗證完成 | Pass | 43獨立集合/來源/數值核對；不宣稱全域人工GIS認證 |
| 63 | 人工數值及GIS測試完成 | Pass | 24人工GIS/數值＋12授權拒絕案例 |
| 64 | 正式成果與manifest完整 | Pass | 正式Notebook/圖/JSON/CSV/helper與逐檔manifest |
| 65 | PROJECT.md正確更新 | Pass | PROJECT現行focus/責任/資料索引/歷史/待提交更新 |
| 66 | 未執行Git寫入 | Pass | main/HEAD/cache/stage不變；只Git唯讀 |
| 67 | 後續研究決策交接完整 | Pass | land_use_decision_handoff；必要資料，不是正式後續計畫 |
| 68 | Unit 5.3B／5.3C／5.4均未取得執行授權 | Pass | 5.3B/5.3C/5.4/Chapter6均False |


## 實際環境

| Package | Version |
| --- | --- |
| Python | 3.12.2 |
| numpy | 2.5.5 |
| pandas | 3.1.1 |
| scipy | 1.18.1 |
| geopandas | 1.2.0 |
| shapely | 2.2.0 |
| matplotlib | 3.11.2 |
| sklearn | 1.9.1 |
| package_installation | False |


## 學生交付與停止點

請共同審查Notebook、原Q互斥來源、Tier1/Tier2、全部20界限、來源權利/年份及PROJECT diff，決定維持A或先補C必要資訊。正式B/C採用與後續單元授權皆未取得；本次停止5.3A。學生自行VS Code stage/commit/push；建議訊息：`Complete Unit 5.3A land-use audit and bounded enhancement feasibility assessment`。Codex沒有Git寫入或代送資料申請。

## 正式成果 bytes 與 SHA-256

manifest自排除且不含本敘述報告，避免循環；原候選與WKB只列本地依賴，不公開。PROJECT是可變context，舊歷史expected未覆寫。

| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [PROJECT.md](../PROJECT.md) | 349549 | `bc0d69df682394a5952aad1f0a4dcf0d21fe3bbb9cdaba817c3ef5af5811ebcb` |
| [data/code/unit53a_land_use_audit_support.py](../data/code/unit53a_land_use_audit_support.py) | 13937 | `a592679fec872c787074105690ea17fd7bed029fa5f5629dca90d0d83592b414` |
| [data/code/unit53a_land_use_candidate_pilot.py](../data/code/unit53a_land_use_candidate_pilot.py) | 10635 | `1437290cb4f11fe5be28fe87dcf83c7ffd11f32da9424046c6403e891a55e512` |
| [finding/taipei_land_use_data_enhancement_feasibility_plots.py](../finding/taipei_land_use_data_enhancement_feasibility_plots.py) | 12383 | `51e131ff45d9fee966ae2717a0f842c294c4a6b3c8a17ca6b884361a2ef485a5` |
| [finding/taipei_land_use_data_enhancement_feasibility_support.py](../finding/taipei_land_use_data_enhancement_feasibility_support.py) | 21264 | `d92ae31d4383963eac2c20a7d54bc5ed5a399f9c76c1fad1628e5504ecda6288` |
| [finding/validate_taipei_land_use_feasibility_execution.py](../finding/validate_taipei_land_use_feasibility_execution.py) | 96053 | `e5a5ce11f909750c8e4703f5f0b8d380d99152a8d607b891d179fd1f4cc8bd78` |
| [finding/verify_taipei_land_use_data_enhancement_feasibility.py](../finding/verify_taipei_land_use_data_enhancement_feasibility.py) | 10899 | `cb0bcf7763d5dc6c60be4a54193f81d9ca2019aed90e195102fcfb02f40a41b0` |
| [finding/taipei_land_use_data_enhancement_feasibility.ipynb](../finding/taipei_land_use_data_enhancement_feasibility.ipynb) | 1886578 | `91a2af7350fb353045b81b31ec48739aa548eb31cc9c06cfef6ccd1764782123` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/01-measurement-workflow.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/01-measurement-workflow.png) | 62858 | `0a1ebe4fe0581558052478494e6a8501b9d028e1eb68000fbe4f5cdbf02f3b69` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/02-identified-uncertain-area.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/02-identified-uncertain-area.png) | 37281 | `ccd905b4a69074d27b304aabe036b623ced46a5817c1448fd4366eeda93bd46d` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/03-uncertainty-attribution.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/03-uncertainty-attribution.png) | 41892 | `8cc4f9b6ea7f30f5189855c1ff0f78878bf7aeb8e415aef0c3409da88d2e6cd2` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/04-district-unknown-area.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/04-district-unknown-area.png) | 44951 | `2d4c60072f4018523fd04af60c37207e397eec3d32808b4f60e6c7b1dd2186ef` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/05-village-coverage-map.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/05-village-coverage-map.png) | 149960 | `6644c87706585f9efe9321d45112ffcb1d23950bb12ba51fd551fdbfb7122b47` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/06-uncertainty-concentration.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/06-uncertainty-concentration.png) | 36744 | `2466845e3733626f69eb460b35ca967d5753889706433091b4320b90521d5b34` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/07-classification-area-priority.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/07-classification-area-priority.png) | 56574 | `a4b5de109c7aabb4a01df156dd5c00ea60e084a00229646db35877692bf42f91` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/08-main-detail-coverage.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/08-main-detail-coverage.png) | 30118 | `1ee9dd7c7eb6d5a2a65f01e8a55dae2ebfe1c563eabb2c4c458afe25adab37fa` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/09-national-park-overlap.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/09-national-park-overlap.png) | 89346 | `19a352429df1d8a2ef9f51b8f0db35e7c34678c503645db51737e5e1633c98bd` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/10-verified-geometric-potential.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/10-verified-geometric-potential.png) | 43305 | `672da1e05afa8199181a9937094673c2c934402b08160d024a6dd595533c661d` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/11-dictionary-review.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/11-dictionary-review.png) | 49387 | `dc798cc99ce4d6fbc1f3f9909ef83c049032e057e443f922c5fa03734f8e73c0` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/12-baseline-pilot-coverage.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/12-baseline-pilot-coverage.png) | 51534 | `cd62897f811510055c6cfe634183577566dfad3b163181e399f4db1d12d78162` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/13-conditional-bounds.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/13-conditional-bounds.png) | 71452 | `73235ecf91dd6c159d5421efa757c2ac9a08a803655fd2426aab88a92313a717` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/14-hypothetical-scenarios.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/14-hypothetical-scenarios.png) | 52206 | `ea9c9a016a0c187cc84931ac4e90b43cda320013c9153d153d2dd3e97d210edc` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/15-actual-use-acquisition.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/15-actual-use-acquisition.png) | 63967 | `24916da9a8b8672af4660c58488fc740d9689c9b73af37f8ea147b4163a627a0` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/16-actual-use-classes.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/16-actual-use-classes.png) | 75574 | `86efd643b0cecf3c70dfbea678ed71bc3209982612fb4027811f7ec63133e3d6` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/17-option-comparison.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/17-option-comparison.png) | 40914 | `4477049580ee3975d16ce8ca328ab48e89b7241d3ee0e2a00f45e042464547a8` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/18-decision-sensitivity.png](../finding/assets/taipei_land_use_data_enhancement_feasibility/18-decision-sensitivity.png) | 60986 | `abeb875d55b334af4a6fff6202fff0cc598274c1901826830923ec94af5fbc62` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/actual_land_use_acquisition_requirements.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/actual_land_use_acquisition_requirements.json) | 1135 | `1755b8b670a67c43fda7a6ee8415e9a3f5e7225c2585727066786cab57a0baed` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/actual_land_use_source_assessment.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/actual_land_use_source_assessment.json) | 1737 | `f34f7b73403055511cbd80e91b65c2ed132ebaf176c2f51778c409c1d858a025` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/analysis_variable_summary.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/analysis_variable_summary.json) | 92469 | `e7f9ac3a5b893395589aa0bce7de0dab9c08123ed273678fdbe29f988ae8b7a4` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | 74961 | `7faaa27f98909edc89adc5968586b3d4afe79b57b999ce461e69495cd2cf4852` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/baseline_coverage_reconciliation.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/baseline_coverage_reconciliation.json) | 2717 | `5cd32488e1ead50606de7bdecb80e55c68e2fd2a8909b072e33decd7b7c3d1de` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/baseline_geometry_manifest.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/baseline_geometry_manifest.json) | 4196 | `2b771176c0e12f722dbeadfe17cbdf02159b05a4605f7def5e7bd9d6331ce425` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/cadastral_zoning_feasibility.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/cadastral_zoning_feasibility.json) | 1191 | `6b00806e13c8da299f191d426903522ecc4eb4b4a5194d865754c9c95a71c9e3` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_actual_land_use_variable_registry.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_actual_land_use_variable_registry.json) | 4356 | `9293ea5287b4d2741ad30229918ff18476fb4a4b6e0b1195395d0f3a10ffddbd` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_classification_dictionary.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_classification_dictionary.csv) | 80330 | `81340ca8670bd3de85bba15a9d24f5e1abf8215fe4ef1d8afa02ab40672d5c24` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_download_manifest.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_download_manifest.json) | 11164 | `ee339591f2d1a305f1c575ccb14336120cd99f05223b302ac79070b13280c129` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_identification_bounds.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_identification_bounds.csv) | 5504 | `aa82327f78ecbd997c85c9c7730ffd7fe1638db40714024318c61ba98f9bc464` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_pilot_geometry_manifest.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_pilot_geometry_manifest.json) | 3664 | `69cd5eaf4e81e42d25b4efc1a4b363eeae9f324e5889c1fbcf19ecbc80e525be` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_source_registry.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_source_registry.json) | 3570 | `9dc940c62ef01ee5114c8f50ff6a5427a103212c39ae53ef5a0ca81d47f156d5` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/chapter5_chapter6_research_value.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/chapter5_chapter6_research_value.json) | 458 | `70b96c1b494d5deed8ce3f8d314ca190120218d7fe822f1eb516e9eba8ff3e12` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/classification_review_priorities.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/classification_review_priorities.json) | 34355 | `b85e802f589e7c5a88af0281a591d9042f43311c74dfb0bd0255c8ce4cd495ba` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/direction_identification_thresholds.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/direction_identification_thresholds.json) | 7863 | `14232cc19a4dfda23e576e7c483557c9e666fd62d4150b430b29535ef15df413` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/district_uncertainty_audit.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/district_uncertainty_audit.json) | 7981 | `3f9f5857fdaa3b50b9a9c5b743484b4d9b4cb9a260451c698a582af37b6f91ba` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/environment_versions.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/environment_versions.json) | 214 | `9d4c993b4b9253c4e6a8f544dcbbd3cc6ff730e244111740ad67edcf4d89022f` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/execution_readiness.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/execution_readiness.json) | 978 | `245065fc4801cf9067147b70cb6ca59d8c7aefcb4a78361806d60110dc457688` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/execution_summary.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/execution_summary.json) | 517 | `bcd9798e427c0c393f4fffd2b2e9401c04382a70163f3a8a1fd2b3d5dd7aac67` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/feature_specific_uncertainty_and_bounds.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/feature_specific_uncertainty_and_bounds.csv) | 421096 | `4112ab6671112ee8ed1c798f0dce5c1fa3591c4341d31c02302cc2c8302b75b1` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/feature_specific_uncertainty_contract.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/feature_specific_uncertainty_contract.json) | 830 | `2b9c0c3b0eac2c23c7509b5c0abd564390f459838d7b6193a98c06a0e785a300` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/figure_manifest.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/figure_manifest.json) | 5933 | `879f1e8a84b2db012092935049f8021dacff48e681c73367dcf0a7ce17171d36` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/final_audit.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/final_audit.json) | 1941 | `82f721c76431c0ca69e7e2bc517b71a644cd00bc67c50a088f859160791b852f` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/gis_pilot_experiment_plan.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/gis_pilot_experiment_plan.json) | 1851 | `e3058d9f570fa4c6730be1152d819c960671de9e082da99bc2d606865171f172` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/identification_improvement_scenarios.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/identification_improvement_scenarios.csv) | 19751 | `fa1e9cecf7ffa6dbc662d465907e50e18a3c4b263fa7af7a4d7b4dd079068502` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_cost_benefit_assessment.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_cost_benefit_assessment.json) | 2149 | `93b6e6e481f5f5dc2b3c0523122439a4106670099176768be4de51a380b41682` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_decision_handoff.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_decision_handoff.json) | 6880 | `a173f1305c73a0bf1341cb8828c9dabcf2995e73e8c8225d9dd0506c83f8d62d` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_decision_sensitivity.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_decision_sensitivity.json) | 7190 | `0d5d3ef4cfe129209e1a6033b296c9d4f359fd0a2730c73ccf77f6a0f2fd1546` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_final_recommendation.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_final_recommendation.json) | 1287 | `7e98d9201fe457702c0b4570bcbb56a0c628a30e28538309ecfb55c936deac7d` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_mix_feasibility.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/land_use_mix_feasibility.json) | 826 | `12d6e9f3e4ab36b487f3bf5b80e1751ab3e4a6cd895e2cd3a34a80f01beae741` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/limited_pilot_village_results.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/limited_pilot_village_results.csv) | 100466 | `4c0e2681187b0692555f6afe270f2dbfaa5d843cd0d4d6552142237c144d35e7` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/main_detailed_compatibility_matrix.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/main_detailed_compatibility_matrix.json) | 144475 | `33a093a95031eda4120e3b9438dbd3b0acf8f13f23c338afa871a1673c31fa3f` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/main_plan_geometry_diagnostics.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/main_plan_geometry_diagnostics.json) | 39100 | `08c4c5f8d46b8a1cc6354fc57885f0f298dbc81bd2d581e5befff87ade10e376` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/national_park_geometry_diagnostics.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/national_park_geometry_diagnostics.json) | 2766 | `487c60415508dccfb082fd41b842f84d5b2faa4695e0b8cc77ff5f2ced3f3516` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/notebook_execution_validation.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/notebook_execution_validation.json) | 396 | `10f6c74ab1d042a279b52a21238d58a1da9ceb92fea851ec8ca0a0fa06bdec9a` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/notebook_input_bindings.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/notebook_input_bindings.json) | 12612 | `258389f658b8bb04ef00aed39f12ebf1ea7238fb85547cd5c9cf28cf559d49b9` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/option_b_improvement_evidence.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/option_b_improvement_evidence.json) | 767 | `d0652f06c10f21658a7ba774480d83e418151cbbdac4ea50bc20ca23db296bb7` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/original_classification_inventory.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/original_classification_inventory.json) | 497758 | `8ae2040c7cd8056548efb126e73df552a71e9b13e458c42b631486c476122e00` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/original_measurement_contract_audit.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/original_measurement_contract_audit.json) | 3940 | `99f35344534be8d33f5173ce16f941ac81360730dd97e83bbcf256800e69b08d` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/original_twenty_bounds_reconciliation.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/original_twenty_bounds_reconciliation.csv) | 2635 | `ffaced74b0d2e520ab831806cb9b27199b8a60fbfdd1523248ec61ab8e0a5776` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/pilot_village_selection.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/pilot_village_selection.json) | 6288 | `ef61143ebc37f1ac3bcc0b1924f6fc78cd715f539c7fdbef51b4e041610604fd` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/research_framework_land_use_amendment.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/research_framework_land_use_amendment.json) | 1056 | `a18f7ae6e597a0f9e16ea825f998a1beb780fb6280bb8b1266e760bd2e1967c2` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/research_questions_and_answers.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/research_questions_and_answers.json) | 6017 | `83fbae0063c561dee2cce1d80d92e16bc83d2c5aa0475f0d1f384d3409d3fc0e` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/source_reuse_provenance.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/source_reuse_provenance.json) | 586 | `68eae37b46d136d40b8d6275fd880902aa6a966343750e580a72939f7ffc411e` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unit53_student_review.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unit53_student_review.json) | 300 | `5cf4d906109924d45b894f2262d048e709fd63bea1441d8fca3591ea28963b7b` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_acceptance_review.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_acceptance_review.json) | 19031 | `237089c39eb5a1a79d49472dde0484eff62900479b8802db2acf55bb8f9f313c` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_feasibility_protocol.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_feasibility_protocol.json) | 4104 | `8de6ff9d1e26cf67472310c0385edf1fb94175badbd8123398d372c8edda3624` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_reproducibility.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_reproducibility.json) | 6299 | `e6f875c92c484b4922058bc73b055cd487c47b10c7c4e8cd47d170eda30904c2` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_student_approval.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unit53a_student_approval.json) | 563 | `f6739eb3a26dbcc894bc89106d7e4196541a813e8edb415daae96ee9a9468775` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unknown_area_attribution.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unknown_area_attribution.json) | 15322 | `fe6b5d6d19df4943c114895b6ecd8a268e10a8f9cad6fedc4650d6502a5dd082` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/unknown_area_attribution_protocol.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/unknown_area_attribution_protocol.json) | 582 | `8fb6e2a0696c476deb02988cc5ef5b38b4215dfb122724b33d6e9ff499e5f1de` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/village_uncertainty_audit.csv](../finding/assets/taipei_land_use_data_enhancement_feasibility/village_uncertainty_audit.csv) | 882919 | `487a175d46b6a357de9ba410db4871999885bc8e88e736dbb295cbf329841678` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/workspace_preflight.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/workspace_preflight.json) | 159794 | `5cdcfd918056b44809919effae89a7878e569954f4c53a3e75292aef22bbf8ea` |
| [finding/assets/taipei_land_use_data_enhancement_feasibility/delivery_manifest.json](../finding/assets/taipei_land_use_data_enhancement_feasibility/delivery_manifest.json) | 18185 | `0ba9c475d1f03fac556f8a617fcfaf4f5951722da8b708cf8c1083a19c6495df` |
