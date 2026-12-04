# 交通安全研究完整交接文件

**建立日期：2026-12-04（Asia/Taipei）｜用途：交接給沒有原始 Codex 對話紀錄的研究接手者。**

本文件只整理既有證據，不是新分析、研究驗收、方法授權或新 Finding。所有相對路徑以本文件所在的 `econ-5166-student-kit/` 為根；Git 根目錄則在上一層 `DSSI2026-group-2/`。本次未更動既有研究程式、資料、Notebook、報告或 PROJECT，未執行模型、Monte Carlo、GIS 重建、Notebook kernel 或 Git 寫入。

## 0. 接手者先讀：目前真正的停止點

### 0.1 現行狀態與不可自動延續的事項

| 項目 | 目前可確認狀態 | 優先證據 |
| --- | --- | --- |
| 研究主線 | F+：以都市環境與連續事故組成／負擔的條件關聯為主，分群為次要描述 | [Unit6.1報告](report/taipei-association-research-design-method-validation-completion.md)、[Unit5.8報告](report/taipei-research-framework-transition-pre-association-audit-completion.md) |
| 學生已採用題目 | **都市空間異質性與交通事故型態之關聯：以臺北市行政里為例** | Unit6.1 §B明示題目、Revision3.0與六RQ已由學生採用；教授／全組核准未確認 |
| 最新技術交付 | Chapter7 Batch3，Unit7.6地理案例與7.7最後有限時間推論資格研究；P21，`completed_pending_student_review`、`stop=true` | [最新Checkpoint](finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_checkpoint.json) |
| 正式進度 | **87%**；Unit7.4／7.5已接受。7.6接受後88%、7.7接受後89.5%僅待決情境 | [Batch2接受紀錄](finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch2_student_acceptance.json)、[決策交接](finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_student_decision_handoff.json) |
| 真實資料模型 | 歷史累計342次真實擬合、294個有效模型／區塊；Batch3新增真實擬合0 | 同上；次數不包含人工合成／MC試驗 |
| 正式推論 | Chapter6原11比較及Batch3新3比較的正式SE、CI、Wald／p／Holm p仍為NA；最終 **Orange／DIAGNOSTIC_ONLY** | [時間推論資格表](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_inference_qualification_registry.csv) |
| 最後方法搜尋 | 已到停止決策；不因尚有未用預算就可調頻寬、加MC、換估計器或另設7.7A | [最後停止決策](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_final_stop_decision.json) |
| 後續 | Unit7.8、Chapter8／9、最終海報、新Finding尚未授權或執行 | [7.8 readiness](finding/assets/taipei_final_temporal_inference_qualification/chapter7_unit78_readiness.json) |
| Git | 本機main／HEAD／cached origin/main=`07e4c28cae14de444481a502b8728eb9a2b98352`；本任務開始前PROJECT已有115行diff，stage空、工作包有6,729個未追蹤檔 | 本次只讀Git核對；cached ref不能證明目前遠端push |

`PROJECT.md` 頂部題目、早期Research Question與Repository Context部分停留在歷史階段；末端Batch3部分又有實際亂碼。**不可只讀PROJECT第一頁、檔案修改時間或Git commit標題，就決定目前研究狀態。** 本文件依可追溯的新核准紀錄辨識「當時Pending」與「後來已接受」，不覆寫舊檔。

### 0.2 證據強度與本文件標記

- **已確認事實**：本機可讀資料、保存結果、程式方程、具體授權／接受JSON及Git內容支持的敘述。歷史報告所稱的驗證數／乾淨執行是「保存紀錄」，除本文件明示的只讀盤點外，未於本次重做。
- **研究者假設／操作定義**：事故第一當事人代表候選事件、事故座標工作CRS、固定快照可作環境描述、統計條件平均形式等；可執行不等於真值或因果已認證。
- **本次交接建議**：文件整理及接手優先序，不取代學生新授權。
- **無法確認**：缺少原對話、官方版本聲明、現場真值、實際個人人工作業或即時遠端證據之處。不能用推測補齊。

本次實際讀取根規則／PROJECT、各期報告、資料schema與文件Notebook、主要處理／估計／控制程式、結果與授權清冊、Git歷史／差異；逐表計數主要processed CSV與原始CSV，讀取ZIP目錄／DBF紀錄數，解析127份根層研究／處理／資料文件Notebook的保存輸出（654個嵌入PNG，未見保存error output），靜態解析224份Python檔案（未見SyntaxError）。這不表示逐筆人工審查所有事故、逐張重審654圖、重新證明所有統計公式或重做所有歷史檢核。大量逐模型、逐MC結果由原Ledger／Manifest／Validator追溯，完整索引列於附錄。

## 1. 研究背景、問題與範圍

### 1.1 動機與觀測對象

研究原先關注夜間照明異常、道路情境與死傷事故，後來發現事故案件內的差異不能回答全道路的風險或照明改善效果，且單年案件分群受到編碼／權重／群數影響。2026-11-25起改以臺北市行政里的空間異質性為對象，研究不同地方的事故組成、都市環境與觀測負擔，再逐步將連續條件關聯置於主線。

現行範圍為2024–2025年、全天、臺北市固定456行政里／12行政區。基礎統計單位為village-year，合併期主要分析每里一列；後期日資料為456里×731日。這是警政死傷事故的已觀測紀錄，不含所有未報案事故、非事故道路／旅次或實際交通暴露。事故地居民、登記人口與事故當事人不是同一群人的必然集合。

### 1.2 問題演變與名稱

| 時期 | 問題／研究定位 | 調整依據 |
| --- | --- | --- |
| 2026-09–11月上旬 | 路燈／夜間無照明；後改為夜間事故情境PCA＋分群，照明／死亡只作分群後比較 | 原提案與Git歷史；事故樣本無暴露／對照道路，不能估照明因果效果 |
| 2026-11-25 D原版 | 里級事故組成分群，再比較人口、都市環境與負擔；題目含「分群分析」 | [PROJECT歷史](PROJECT.md)、Chapter0–2資料工程 |
| 2026-11-30 方案C／Revision2.0 | Track A保留描述性分群，Track B增加不依賴標籤的直接關聯 | [架構2.0](finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md)：學生原文「好，改採方案C」 |
| Revision2.1 | 有限GMM／soft membership補充，不取代原K-means | [GMM報告](report/taipei-gmm-probabilistic-clustering-completion.md) |
| Unit5.7→5.8 | 所有替代分類有年度／平滑／事件可靠性限制，改採F+，連續分布與關聯為主 | [U57方案比較](finding/assets/taipei_clustering_design_reassessment/research_architecture_options.json)、[U58報告](report/taipei-research-framework-transition-pre-association-audit-completion.md) |
| Unit6.1 Revision3.0 | 學生採用不含分群副標的新題目與六RQ；具體統計Protocol另核准 | [U61 §B](report/taipei-association-research-design-method-validation-completion.md) |
| Chapter7 | 聚焦道路量／主要道路功能／拓樸交會頻率，延伸時間與路口位置，再以有限案例、最後推論資格研究整合 | 三批Chapter7報告；未再次改正式題目 |

**現行六RQ（Unit6.1學生核准版）**：

1. 臺北市行政里的交通事故組成具有何種空間異質性？
2. 都市環境與事故發生時間分布具有何種關聯？
3. 都市環境與事故地點及碰撞方式具有何種關聯？
4. 都市環境與事故數量、受傷負擔及空間集中程度具有何種關聯？
5. 行政里事故特徵能否建立具有研究意義的描述性事故型態？不同型態具有何種都市環境及事故負擔差異，其分類可靠性又受到哪些限制？
6. 上述研究結果對空間差異、年度變化及資料處理規格是否具有穩健性？

早期七RQ仍是歷史索引：空間異質、可解釋分類、外部差異、跨年穩定、環境獨立分群、預測事故類型，以及新增直接關聯。原RQ5雙重分群與RQ6 Prediction保留暫緩，沒有偷偷轉成已完成研究。新舊對照見[U58表2](report/taipei-research-framework-transition-pre-association-audit-completion.md)。

學生核准英文題目為 **Urban Spatial Heterogeneity and Traffic Accident Patterns: A Village-Level Analysis of Taipei City**，見[Revision3.0正式核准JSON](finding/assets/taipei_association_research_design_method_validation/research_framework_revision_3_0_approved.json)。舊題目 **A Clustering-Based Analysis of Taipei City** 是早期版本，兩者不可當同時現行的正式英文題目。

### 1.3 團隊、歸屬與研究者／AI的區別

三共同作者為詹明翰、謝子詮、曾翊涵。PROJECT記錄2026-11-26學生確認持續職務：詹明翰DA負責問題／方法／統計分析／圖表／Finding與海報；謝子詮DE負責蒐集／品質／GIS／清理整合／資料工程；曾翊涵PM負責協調／進度／規範／紀錄與交付審查。這些是已確認的**角色與預定責任**，不證每項工作已由該人親自完成或審查。

各期紀錄明示Codex協助實作、統計、繪圖及技術驗證；個別成員實際人工作業、PM／DA／DE具體驗收及教授／全組最終接受，依單項紀錄判斷，不能從作者欄、Git帳號或角色推定。本交接沒有新增個人貢獻歸屬，也不冒充研究者提出新假說。

## 2. 研究方案與重要決策歷程

### 2.1 字母不是同一套方案編號

本專案多次重用A/B/C/D；必須帶上單元名稱。**Dataset A/B/C、Route A/B、Track A/B、預處理M01–M10、GMM Option C、架構方案C及U57 Option C互不等同。**

| 方案家族 | 目的、方法與限制 | 採用狀態／理由 |
| --- | --- | --- |
| 最早D原版 | 事故組成獨立分群，再描述各群環境／負擔，避免B／C進入A建群造成循環 | 曾為主案；原結果保留，現降為分類子研究 |
| D改良版 | 事故與都市環境各自獨立分群，再比關聯／典型與非典型地區 | 歷史有條件延伸，B2品質及分類可靠性不足，非核心／未正式實作 |
| 最早移轉前A／B／C方案 | 現存最初里級PROJECT已從D原版開始；未找到可完整還原其三個原始方案的專屬目的／方法／否決原文 | **無法確認**。不得把Dataset A/B/C或後來Option A–F倒填成早期方案 |
| 2026-11-30架構方案C | 保留Track A（分群＋外部比較），增加Track B直接關聯，後續整合 | 學生明示採用；原環境雙分群／預測改非核心 |
| B2重疊處理方案A | 依類別優先序扣重疊 | 無足夠官方逐案優先序，未擅採 |
| B2重疊處理方案B | 同類union，跨類及與未知交集從可靠分子扣除，不確定範圍另存，固定里面積分母 | 已採用；不把總和正規化100% |
| B2重疊處理方案C | 非互斥覆蓋，總和可能超100% | 保留比較理念，非正式核心比例政策 |
| GMM Options A/B/C/D | A可選補充；B不能因低BIC就當主模型；C限重疊／不確定性診斷；D可不納後續 | **Option C已採用**，diag K3主診斷、diag K4補充；不作主／共同主模型、不用posterior篩B樣本 |
| Unit5.3A土地方案A | 維持既有B2觀測／界限，成本低但未知面積大 | 原資料保持 |
| Unit5.3A方案B | 字典／主計／國家公園圖補強現有細計 | 只有限pilot；0.315029km²條件性辨識不等於全市補強，未正式建置 |
| Unit5.3A方案C／B+C | 取得國土利用調查實際利用向量，再評估互補 | 向量、逐片年份、價格／取得與再散布權未知；未代申請、付款或正式取得 |
| Unit5.7 A | 保留M03/M04，壓縮跨面向資訊 | 歷史正式基準保留；不意味自然類型或最佳方案 |
| Unit5.7 B | T5/T24時間分類為主，sqrt組成／Hellinger K-means | 時間輪廓清楚，但流失碰撞／位置資訊、年度弱；不直接替換 |
| Unit5.7 C | C4互斥碰撞分類為主 | 較容易命名，但年度／平滑敏感；只候選補充 |
| Unit5.7 D | TC20時間×碰撞聯合分類 | 真joint可量化，卻稀疏／低分離／命名成本高；不直接替換 |
| Unit5.7 E | 時間／碰撞分開兩套分類 | 互補但交叉標籤增加成本、年度問題未解；未採為主架構 |
| Unit5.7 F→F+ | 分群降為次要，保留連續曲線與直接關聯 | U58學生採F+方向；U61正式採Revision3.0，原因是跨年、事件、平滑可靠性與資訊損失的共同證據 |
| Unit6.2A A | 維持既有道路主線 | 已採主線 |
| Unit6.2A B | 取得原Node–Way拓樸並做有限QA | 後來授權有限B，發展成6.2B；不能把早期SHP幾何proxy當路口真值 |
| Unit6.2A C | 歷史23站局部車流調查的獨立站點研究 | 2024／25各首站A001抽查可得；不代表全部23站已查，未執行新站點研究 |
| Unit6.2A D | 全年全路網交通暴露／VKT | 對齊路段、車種、日／時涵蓋與權重不足；暫緩，非目前研究前提 |
| Unit6.5B各推論選項 | HC0/HC1、district cluster、Wendland/Bartlett、空間bootstrap／時間方案的理論與MC資格 | 實際測試與僅文獻候選分開；沒有合格空間正式推論；時間方案後於7.7有限檢驗 |

U57完整六方案的支持、反證與成本見[決策JSON](finding/assets/taipei_clustering_design_reassessment/research_architecture_options.json)；土地／車流方案詳各[土地報告](report/taipei-land-use-data-enhancement-feasibility-completion.md)及[道路車流可行性報告](report/taipei-road-network-traffic-exposure-feasibility-completion.md)。

### 2.2 按時間的工作與轉折

| 日期／階段 | 完成內容 | 決策、失敗與後續影響 |
| --- | --- | --- |
| 2026-09-29起 | 原照明提案、代碼表、2025描述統計 | 原始細部討論未全保存；Git仍有早期提案修訂 |
| 10-10～11-09 | 夜間PCA／K-means、五群profile、去月份期中分析 | 五群可解釋但跨權重ARI低；照明／死亡不入建群；探索檢定不轉成後來正式推論 |
| 11-25 Chapter0 | 盤點、研究轉向、環境建立、raw文件 | 改456里兩年全天；資料可讀≠analysis-ready |
| 11-25～26 Chapter1 | 跨年事故、固定／歷史里界、人口crosswalk、細計CRS／分類／幾何及整合可行性 | 糖廍例外正式接受；B2工作CRS維持B級；143無效面、分類／覆蓋問題不隱匿 |
| 11-26～27 Chapter2 | 標準化→歸里→A/C→B1/B2/B3→Final整合 | S0保守主樣本、S1–S3敏感；零／NA分開；保留全部候選事故與原始資料 |
| 11-29～30 Chapter3 | EDA、依賴、空間Moran、低N／比例估計、80候選矩陣 | 平滑與權重確實影響距離；以Route B隔離2025；不把門檻固定為永久刪里 |
| 11-30 Unit4.1～4.3 | K-means基準／K2–8、初始化／80%抽樣／Ward比較 | 高穩定≠高分離；有新解較低inertia也未替換原reference |
| 11-30 Unit4.4～4.5 | 方案C、群組解釋、81敏感度規格 | 發現歷史標籤對齊未映射；受影響Ward_sub輪廓停止引用，未刪失敗史料 |
| 11-30 Unit4.6～4.7 | 固定2024中心指派2025、最終分類交付 | 年度成員不穩定；A-M03-K3主、A-M04-K2對照；後在5.1正式接受 |
| 11-30 Unit5.1／5.1A | 解釋分類、GMM／EM與soft membership | Findings02／03採用；GMM後採Option C及Finding04，無外部資料調K |
| 11-30～12-01 Unit5.2～5.6 | 19外部變數、76群差、34規格118case／2,652行穩健性 | 土地觀測覆蓋界限；群1負擔較高但聚合密度排序相反；05／06在U58有條件採用 |
| 12-01 Unit5.7／5.8 | 396替代分類fit、事件擾動、跨年、共同資訊損失；829欄直接關聯資料 | F+轉向；四敘述引用勘誤另外保存，舊報告不回寫 |
| 12-01 Unit6.1／6.2 | 統計契約人工驗證；180主要探索相關、105環境對、45組成及40加權對 | NB2人工不合格而暫緩；核心6H／11比較／7主模型保持 |
| 12-01～02 Unit6.2A／6.2B | 24里幾何pilot→歷史PBF拓樸→QA補件→456里候選／四規格／21環境對與X-only設計診斷 | 初期Gate B、8案待接受；接受具體限制後Gate A。四種稀有真實案例未觀測，不以fallback假充成功 |
| 12-03 Chapter6 Batch | 核心171＋拓樸3，共174真實擬合；126合格、48 PPML score失敗 | 最早8人工封存錯誤計費保留，學生另授權8；不免費重跑 |
| 12-03 Unit6.5A | 4人工＋48次從原BFGS端點接續Damped Newton，48全通原門檻 | 222次真實fit／174有效唯一模型；原48失敗payload仍在；未放寬門檻 |
| 12-03 Unit6.5B | 14方法人工＋14,000 MCfit；空間／時間診斷與文獻審查 | 原11正式推論仍NA，Orange；固定城市不是推論不可能定理 |
| 12-03 Chapter7 Batch1 | 7.1–7.3：73真實＋4人工；道路／拓樸負擔、I/O、JU／年度／48 LODO | 接受Chapter6有限結果、進度權重改版；總295次真實／247有效模型 |
| 12-03 Batch2 | 7.4–7.5：六規格47 PPML區塊＋3人工，T5／WD2／TL10與年度 | 全部數值合格，342次真實／294有效；Batch3接受後正式87% |
| 12-03 Batch3 | 7.6兩組四里案例；7.7一個時間方法、6人工／1,920 MC optimizer | 無真實refit／正式draw；四必要DGP共同資格不過，Orange、P21 STOP，待學生接受 |
| 12-04 本交接 | 只讀盤點、核對與建立本文件 | 不代表7.6／7.7驗收、89.5%登錄或7.8授權 |

## 3. 資料清單、處理與品質

### 3.1 原始資料與來源

以下筆數是實體資料單位，不可直接相加成事故樣本。原始下載日期若無證據，一律未知；檔名／頁面更新／封裝日期不代替觀測時點。來源網址是專案保存紀錄，本次沒有重新上網認證當前頁面或重下載資料。

| 原始資料／路徑（`data/raw/`） | 本機筆數／粒度與期間 | 來源、用途及限制 |
| --- | --- | --- |
| [113年事故CSV](data/raw/113年-臺北市死傷交通事故明細.csv) | 51,810當事人列，2024年；第一當事人22,368候選事故 | [臺北市警察局交通大隊](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)；重複傷亡欄不能按全當事人列加總 |
| [114年事故CSV](data/raw/114年-臺北市死傷交通事故明細.csv) | 22,762列，2025年，本機全為第一當事人 | 同上；兩年發布口徑／欄位有異，無官方唯一事件ID |
| [事故對照表](data/raw/事故對照表.pdf) | 4頁；112.07.01後表單／代碼，非微觀觀測 | 本機PDF與官方線上版本bytes關係未完整認證；不能從傷者數推重傷 |
| [人口CSV](data/raw/112迄今各里人口數按年齡分.csv) | 64,722列，市／區／里×性別×月份，2023-01～2026-10；研究用2024–25共24月 | [臺北市民政局](https://data.taipei/dataset/detail?id=a6394e3f-3514-4542-87bd-de4310a40db3)；只取里「計」，男／女作驗證，不重複加總 |
| [固定里界SHP](data/raw/G97_A_CAVLGE_P.shp)及`.shx/.dbf/.prj/.cpg` | 456里、12區，10碼CPTVID，EPSG:3826 | [固定界來源](https://data.taipei/dataset/detail?id=6b17b31d-4e16-495e-95b1-9fd1f47c80d8)；採固定研究地理，不宣稱2024–25每日法定界 |
| [113歷史界ZIP](data/raw/113村里界.zip)、[114歷史界ZIP](data/raw/114村里界.zip) | 主層全國7,953／7,956列，各臺北456；另各有1列Sanhe層，不併主層 | 國土測繪中心歷史村里界；原EPSG:3824，工作3826；原成員`VILLAGE_NLSC_1131128`／`11401031`保留字串，不擅解後者日期 |
| [細計-面SHP](data/raw/細計-面.shp)及DBF／SHX | 15,518分區圖徵；另[細計-文](data/raw/細計-文.shp)3點註記 | [臺北市都發局分區圖](https://data.taipei/dataset/detail?id=3bab0a01-7936-4218-8cb5-f74dfcb43dda)；原無PRJ，細計面工作3826為B級支持，註記層不因此升級；2026-04-09封存同名官方bytes一致不證生效日 |
| [113斑點CSV](data/raw/113年臺北市道路交通事故斑點圖%20.csv)、[114斑點CSV](data/raw/114年臺北市道路交通事故斑點圖.csv) | 22,368／22,762候選點 | [臺北市斑點資料](https://data.taipei/dataset/detail?id=0554bac7-cbc2-4ef3-a55e-0aad3dd4ee1d)；獨立來源交叉驗證，不追加成另一批事故 |
| [113全國A1/A2 ZIP](data/raw/113年傷亡道路交通事故資料.zip)、[114全國ZIP](data/raw/114年傷亡道路交通事故資料.zip) | 各13份A1/A2事故當事人CSV，含其他manifest／schema成員；全國逐人資料，驗證時按臺北地址／機關及第一當事人分開 | 警政署全國傷亡道路事故開放資料；僅補充驗證、不是主事故表替換。全國各成員與篩選筆數見[原始文件保存輸出](data/raw/unit17_national_accidents_raw_documentation.ipynb)，不可將ZIP列數、臺北與全國混為一體 |
| [號誌CSV](data/raw/號誌路口經緯度一覽20230706.csv) | 2,710列，實際tab分隔；2,699可建點 | [交工處號誌位置](https://data.taipei/dataset/detail?id=4a599738-6550-448a-9a78-03b26c67e249)；位置紀錄不是燈頭數或完整歷史存量 |
| [行穿線ZIP](data/raw/(交工處)行人穿越線圖資_202407121519.zip) | 六面層364／393／1,659／1,451／7,354／8,422，共19,643構件 | [交工處](https://data.taipei/dataset/detail?id=4d6bd0c6-9f56-408b-bb96-ac41134a95d5)；面積聯集，不按構件數當路口數；RDDATE1899占位另處理 |
| [路寬ZIP](data/raw/路寬檔_提供.zip) | `roadsize2`22,676尺寸線 | [都發局計畫路寬](https://data.taipei/dataset/detail?id=068be2c7-eea1-4303-91f8-fbf50c9b2aec)；2023封裝、XML2021，計畫／地籍參考寬度，不是車行道實測；尺寸線長不能作路長權重 |
| [標線人行道ZIP](data/raw/(交工處)標線型人行道圖資_202610300914.zip) | 43,016 Polygon／MultiPolygon構件，2026封裝 | [交工處](https://data.taipei/dataset/detail?id=d647b3af-4bbd-4e8f-b420-8f6c1bc1b597)；混合標線語義，未當合格全市人行道覆蓋 |
| [MRT入口CSV](data/raw/臺北捷運車站出入口座標_1150804.csv) | 390入口紀錄，2026-08-04標記 | [臺北捷運公司](https://data.taipei/dataset/detail?id=cfa4778c-62c1-497b-b704-756231de348b)；入口不是車站數／人流，晚於事故期，只補充 |
| [Geofabrik SHP ZIP](data/raw/taiwan-250101-free.shp.zip) | 全臺道路737,817線；其他OSM層也在包內，但並非全用 | OSM contributors／Geofabrik；README快照2025-01-01T21:21:00Z，原道路EPSG:4326；Level B缺原Node連通資訊 |
| [歷史PBF](data/raw/osm/2025-01-01/taiwan-250101.osm.pbf) | 289,603,818 bytes；原Node／Way／tags，不以PBF檔大小當觀測數 | 同歷史快照；ODbL1.0。SHA `8d599ada093fa2d8fe9ec0480992d1bb0a4d9cd0196051047557e189d36b5f9a`；後續限定拓樸來源 |
| [unit13證據ZIP](data/raw/unit13_official_code_evidence.zip) | 官方區里碼／名稱證據容器 | crosswalk追溯，不是新觀測樣本 |
| [unit14證據ZIP](data/raw/unit14_urban_planning_evidence.zip) | 主／細計、服務metadata、官方回應12項保存 | 身分／CRS調查，部分網站內容權利仍需區分 |
| [unit15證據ZIP](data/raw/unit15_zoning_classification_evidence.zip) | 分類規則／官方圖例資料 | 296複合鍵crosswalk依據，非actual-use調查 |
| [unit17證據ZIP](data/raw/unit17_supplementary_source_evidence.zip)及[manifest](data/raw/unit17_supplementary_source_evidence_manifest.json) | 14成員、44,635,308 bytes；Allowed3／Conditional2／Unclear9 | 固定本機容器；原紀錄明示不因private repo就可散布完整HTML／PDF／包。不是整包可公開上傳 |

補充取得但不在`data/raw/`的來源：6.2A有限官方車流PDF／設備XML／下載證據在[finding/assets/taipei_road_network_traffic_exposure_feasibility/](finding/assets/taipei_road_network_traffic_exposure_feasibility/)，當前VD位置表726列在[data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv](data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv)。它不是2024／25每站每日歷史量。Unit5.3A官方國土利用分類／可取得性及國家公園資料僅有限可行性證據；未取得完整同期全市actual-use向量。詳[原始來源文件](data/raw/unit17_supplementary_source_evidence_documentation.ipynb)及各單元source registry。

全國A1/A2的保存驗證表共26個成員：2024原CSV資料列合888,551，其中888,525當事人列、26個footer／非觀測列；2025為910,283／910,257／26。這是本次讀回原始文件保存表後加總的容器盤點，未重新清理全國原資料；不能拿全國當事人總數當臺北事故總數。

### 3.2 正式資料層與資料集名稱

| 產物 | 形狀／鍵與用途 | 產製入口 |
| --- | --- | --- |
| `taipei_crashes_2024_2025_standardized.csv` | 45,130×191；record_id唯一，保留所有候選事件與品質 | [事故標準化Notebook](data/code/prepare_taipei_crashes_2024_2025.ipynb) |
| `taipei_village_base.csv`／`taipei_crash_spatial_assignment_2024_2025.csv` | 456固定里／45,130候選事故，保留S0–S3資格、幾何與衝突狀態 | [歸里Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb) |
| **Dataset A** annual／pooled | 3,648／1,824列＝四規格×912／456；事故特徵原分子、各自有效分母及比例；不是環境資料 | [A/C Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) |
| **B1** annual／pooled | 912×46／456×46；人口與年齡，只連相應年／合併期，不作S0–S3重複 | [人口Notebook](data/code/prepare_taipei_dataset_b1.ipynb) |
| **B2** | 456×127，五核心觀測分區占比、11可靠工作類、L/U與品質 | [分區Notebook](data/code/prepare_taipei_dataset_b2.ipynb) |
| **B3** | 456×113，七交通候選及品質、原量／分母 | [交通設施Notebook](data/code/prepare_taipei_dataset_b3.ipynb) |
| **Dataset C** annual／pooled | 3,648／1,824列；事故數、受傷和、有效事故平均受傷、年化固定面積密度 | 同A/C Notebook；與A同事故來源，不是獨立驗證 |
| Final analytical annual／pooled | 3,648×490／1,824×490；四spec骨架一對一整合A/B/C | [整合Notebook](data/code/prepare_taipei_final_analytical_datasets.ipynb)、[Feature Registry](data/processed/taipei_feature_registry.json) |
| U57 feature／calendar | 各1,368列＝456×2024／2025／Pooled；T5/T24/C4/TC20分子分母與日曆 | [U57處理](data/code/prepare_unit57_candidate_features.ipynb) |
| Association pooled／annual | 456×829／912×829，S0，既有欄位整合；跨期union833欄不等於每表833欄 | [Association處理](data/code/prepare_taipei_association_datasets.ipynb)、[欄位／測量稽核](report/taipei-research-framework-transition-pre-association-audit-completion.md) |
| U62B候選主表／四spec | 456×60／1,824×16；正式採用之前隔離；Node27,364、區域ledger55,285，兩邊界分配54,728行 | [全市處理](data/code/prepare_unit62b_city_candidates.ipynb)、[候選文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) |
| Chapter6拓樸補充層 | 456列、獨立layer，不回寫原829欄或舊A/B/C | [處理](data/code/prepare_chapter6_topology_supplementary_layer.ipynb) |
| U65B daily sufficient stats | city731列；village333,336列；不是333,336獨立城市 | [每日處理](data/code/prepare_unit65b_daily_sufficient_statistics.ipynb) |
| Chapter7 focused | pooled456／annual912，含J/JU、原量／offset；location mapping44,212 | [Batch1處理](data/code/prepare_chapter7_focused_analysis.ipynb) |
| Chapter7 temporal joint | pooled456／annual912；每日壓縮CSV333,336×31；event mapping44,212×8 | [Batch2處理](data/code/prepare_chapter7_temporal_joint_datasets.ipynb) |
| Batch3案例／時間score | X-only456、選中profile4、S0事故點166、J/U原Node227、日推論731；固定界／道路GPKG與score NPZ | [Batch3處理](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb)、[資料文件](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) |

各CSV的精確路徑／筆數／欄數／SHA與文件索引另列附錄。所有原欄位定義以相鄰schema為準；不得依glob第一個檔、最新mtime或欄名近似自動替換。

### 3.3 清理、連接與空間處理順序

1. **事故標準化**：2024只選第一當事人，2025沿原第一當事人；保留raw來源列、原碼、日期時分、工作CRS及品質。`record_id`為研究ID，候選鍵的檔內唯一不證現實事件絕對唯一。不依地址近似或任意去重補事件。
2. **固定地理**：原里界EPSG:3826有效面，原geometry不修、不填洞、不扣里間重疊；157對正面積微重疊、單一原polygon內環1，city union洞335是不同口徑。面積用geometry而非AREA屬性。
3. **歸里**：事故經緯度以EPSG:4326工作假設轉3826；`within`與`covered_by`集合核對，唯一嚴格里內才可候選。邊界／多重／外部／孔洞保留原因，不選第一筆、不最近里吸附、不geocode更正。
4. **S0–S3**：S0固定界＋原區名一致＋無明確地址衝突；S1固定界幾何唯一但保留區名／地址衝突；S2相應年歷史界＋保守條件；S3歷史界幾何唯一。不是同一樣本的四份獨立資料。歷史密度須用對應歷史面積；另有明示固定共同分母的比較，不得混算。
5. **人口crosswalk**：固定10碼CPTVID與11碼人口／歷史界碼透過[village_crosswalk](data/processed/village_crosswalk.csv)一對一；455 verified＋糖廍provisional證據狀態保留，但學生明示糖廍同規則納入，不能再照舊文件排除或只設NA。
6. **A/C彙總**：完整spec×里×年骨架，事件指標各用自己有效分母；未知15不補成Other，零事件保留count0、ratio NA，pool用分子分母相加後除而非年度ratio平均。
7. **B1**：只取里層級「計」，12／24月平均存量；65+含100+、children0–14。年齡比例為期間人數和／人口和；缺月不以少月冒充全年，不補人口、不將person-month和當獨立人數。
8. **B2**：原有效面保留；無效143中105算法一致修復候選、38方法敏感另外保守扣範圍；296複合鍵crosswalk，v2僅指定IF／B兩鍵三圖徵修訂。11可靠類同類union、扣跨類／未知／敏感交集，三種規劃範圍排除；陽明山公園未知保留，特專混合不強拆。衍生疊合網格0.0001m、面積核對0.1m²、殘留交集0.01m²是數值政策，不是測量精度。原固定界不放網格。
9. **B3**：道路按15指定fclass、投影、裁切／聯集，effective／inclusive分開；major六類。號誌保守位置去重與幾何敏感版分開；行穿面聯集／固定面積；路寬尺寸線中點歸里後取有效標註中位數；MRT入口buffer union，500m主、300／800m補充，不作歷史交通可達效果。
10. **整合**：驗證鍵與schema的一對一／many-to-one連接，不因B2／路寬不足刪A／C里；B2/B3重複到兩年不增加獨立環境觀測。U58將原既有欄位完整保留，新增統計投影只在隔離分析層。

實作依據：[unit22](data/code/unit22_spatial_support.py)、[unit23](data/code/unit23_feature_support.py)、[unit24](data/code/unit24_population_support.py)、[unit25](data/code/unit25_zoning_support.py)、[unit26](data/code/unit26_transportation_support.py)、[unit27](data/code/unit27_integration_support.py)。

### 3.4 變數字典與不得混淆的分母

| 變數／記號 | 定義／公式 | 角色、單位與限制 |
| --- | --- | --- |
| `observed_accident_count`，N | 該spec／里／期間符合資格的第一當事人候選事件數 | 觀測count；S0兩年44,212，不是人口風險 |
| `injuries_observed_sum`，以下記B | 有效事故受傷觀測數相加 | 58,663觀測人次，非獨立受傷人；舊PPML ID的P-J中J指此負擔，**不是OSM普通Node J** |
| `injuries_valid_accident_count` | 受傷欄有效之事故分母 | 44,211；與總事故44,212相差1，不能混用 |
| `mean_injuries_per_accident` | B／有效受傷事故N | count-derived相依比；不是傷勢嚴重程度 |
| 年化事故面積密度 | N／(期間年數×固定A) | pooled為N/(2A)；沒有車流校正 |
| `morning_peak_ratio`／`evening_peak_ratio`／`late_night_ratio` | 06–09／17–19／22–06各事件數／有效時間N | A1三項；時段長度不同，非通勤目的 |
| `weekend_ratio` | 星期六／日事件數／有效日期N | 不等於國定假日／休假日流量 |
| `intersection_ratio` | 原事故位置操作分類之I／(I+O) | 不是將事故配到OSMNode；原碼與strict替代見schema |
| `rear_end_ratio`／`side_collision_ratio` | 碰撞碼13追撞／16側撞，各自有效碰撞N | 未知另列；不是因無傷者而自動補0 |
| `pedestrian_collision_ratio` | 碰撞碼1–9的人車碰撞代理／有效碰撞N | **proxy**，不保證行人身分或步行暴露 |
| `multi_injury_ratio` | 有效受傷事故中多人受傷比例 | A2額外候選，最終A1不納，不以負擔建群 |
| `population_density` | 期間月平均登記人口／固定A | 人/km²；展示增量10,000，非流動人口 |
| `elderly_ratio`／`children_ratio` | 65+／0–14期間人數和除人口和 | 0–1；展示增量0.10／0.05，模型局部導數不代表真實介入 |
| `osm_road_density`，RD | 原15類effective線聯集km／固定A | km/km²，展示+5；不是路口密度或VKT |
| `osm_major_road_ratio`，MR | 六major effective km／同原effective總km | 展示+0.10；major不是車流量分類 |
| `junction_frequency`，JF | 普通拓樸Node **J／相容inclusive道路km** | 節點/km，展示+1；與RD道路分母政策不同 |
| J/A候選 | 普通Node／固定km² | 與RD共用1/A；不能因高相關就當完全重複 |
| U／(J+U) | 原不確定Node所占比例 | 不確定性，不是錯誤率或真值區間 |
| B2 `*_observed_share` | 各可靠辨識類面積／完整原A | residential/commercial/industrial/educational/park_green；不是補滿100%的actual-use |
| B2 L/U | 可靠觀測面積為L；把尚未知範圍允許給指定類所得條件U | 每類分別界，不意味所有類U可同時實現 |
| `observed_signal_location_density` | 本檔可確認號誌位置數／A | 未觀測0≠真實沒有號誌 |
| `crosswalk_area_ratio` | 有效行穿標線面聯集／A | 幾何覆蓋，不是穿越人數 |
| `median_annotated_road_width` | 歸里有效計畫路寬中位數 | 453有效里；平等、湖山、湖田NA，不補0 |
| MRT兩變數 | 入口數／A；入口500m buffer union與里交集／A | 2026快照，補充；不是2024–25乘客暴露 |

道路15類及所有碰撞／位置映射精確集合以B3 schema、A schema與生產helper為準，不依中文直覺再定碼。六major確切為 `motorway, motorway_link, trunk, trunk_link, primary, primary_link`。

15道路資格完整集合為上述六類，加`secondary, secondary_link, tertiary, tertiary_link, unclassified, residential, living_street, service, busway`。walking／cycling／track等未因幾何相交而自動加入。`U`在OSM指不確定Node，在位置表可指unknown accident location；兩個命名空間不得混算。

### 3.5 已知缺失、異常與選擇性

- 原45,130候選有3筆缺座標；S0納44,212、未納918筆保留追溯，未納不是「確定非事故」。區名／地址／幾何衝突可能造成選擇性，S1保留比較。
- 2025公館里S0觀測0事故：計數模型保留，自己的比例N0為NA；年度比例455里、計數456里。不能把沒歸入案件等同真實無事故。
- 受傷1筆缺失；兩種死亡口徑（24h／2–30日）分開，不能直接相加或從受傷總數判重傷。
- B1龍福／幸福2025-06原始人口跳動保留，未擅平滑；糖廍名稱編碼例外有明示接受政策。
- B2全市可靠辨識約65.1378%，逐里中位76.2294%；50／70／80／90／95／99%候選門檻保留441／331／162／49／16／2里，沒有自動採為全案刪里規則。國家公園未知、未覆蓋、混合類與方法敏感幾何不能補零。
- R20政策只移除明確True10件，Unknown418仍保留；替代事故44,202。移除數`r20_excluded_accident_count`與保留數不可看錯。
- `__MISSING__`是正式CSV缺失sentinel；nullable string／Int64／Float64／boolean依schema讀。`[]`是查詢沒有候選，NA可能未查，空字串是原值；不能全用pandas預設NA或fillna(0)。

## 4. 研究方法、公式、假設與執行設定

### 4.1 方法總覽與研究問題對應

| 方法家族 | 已實作內容 | 對應問題／資格 |
| --- | --- | --- |
| 描述統計與EDA | 缺失／分母、分位數、分布、年度／空間差、Pearson／Spearman、共變異／VIF | RQ1與設計稽核；後期不附iid p／CI |
| 歷史夜間分析 | Astral日出日落、週期編碼、one-hot、PCA、K-means、子樣本Ward、交叉表／探索性卡方、Kruskal／Wilson | 舊案，不能當現行全日里級正式成果 |
| 低N比例估計 | 原比例、Wilson區間、固定先驗／block-compatible、EB、計數拆分／Brier與模擬 | 穩定輸入／測量診斷，平滑不是新資訊或誤差真值 |
| 里級分群 | M01–M10及追加、K-means／Ward、Silhouette／CH／DB、ARI／NMI／Jaccard、Hungarian、co-assignment | RQ5及RQ6可靠性；period-specific descriptive typology |
| GMM／EM | 五種K×四covariance結構、posterior／entropy、hard／soft profiles、抽樣與raw／EB敏感度 | 分類重疊診斷，不作外部主比較或真實類別機率 |
| 完整組成替代分類 | T5、T24、C4、TC20，Dirichlet型平滑＋sqrt／Hellinger、K2/3/4，事件擾動／年度 | 概念可解釋性與資訊損失；導致F+轉向 |
| 外部群差 | 原群固定、signed SMD、原量／pp差、ECDF／共同分箱重疊、區內／刪區／品質敏感度 | 舊RQ3／現RQ5；沒有群間因果或獨立驗證 |
| 比例直接關聯 | OLS基準、等里fractional logit、trial加權grouped working score；完整T5／C4 multivariate fractional softmax | RQ2／3；合格點估計，正式推論受限 |
| 事故／負擔 | PPML，free logA、log(tA)或log(Nvalid) offset；局部AME、CMR、有限變化 | RQ4；Poisson variance不必為真，但mean與推論條件仍是實質假設 |
| 模型可靠性 | LODO、年度、lowN、S1–S3、R20、JU、拓樸replacement與共同支持 | RQ6；不等於預測CV或新的獨立試驗 |
| 空間描述／推論資格 | Queen／Queen-like／KNN4／8 Moran；score sandwich HC／cluster／Spatial HAC、Delta、Wald限制／Holm | Moran描述已做；正式比較資格未建立 |
| 地理案例 | X-only選樣後讀Outcome，歷史路網／固定里界／S0點，兩組四里 | 描述性illustration，非因果matching、無case p檢定 |
| 最終時間推論資格 | 14日Gaussian dependent multiplier one-step，四DGP的有限MC、非線性參照 | 固定空間設計時間過程；未通共同資格，真實正式draw0 |

未實作為正式真實資料研究的項目包括：因果推論、環境雙重分群、Prediction／交通風險預測、全路網VKT、NB2真實模型、空間強制分群、道路事故最近Node配對。NB2在人工／API驗證中有實際嘗試與失敗，不能說「完全沒跑過」；存在helper也不代表已對真實資料執行。

### 4.2 比例估計、預處理與分群

對里i特徵j，原比例為 (p_{ij}=T_{ij}/N_{ij})，僅在自己的有效分母 (N_{ij}>0) 定義。固定先驗比例估計：

\[
\widetilde p_{ij}=\frac{T_{ij}+m_jp_{0j}}{N_{ij}+m_j}.
\]

主要block-compatible方案保持互斥組成邊際相容；Route B的p0、Scaler及中心只用2024訓練，2025不得回流。A1順序的固定m為10、10、10、5、10、20、20、20；p0計算口徑及alpha／beta以保存prior JSON為準。U57另用訓練里**等里平均完整composition**作pi，與前者按事件分母加權的p0不同。

主要A1八特徵依序為晨峰、晚峰、深夜、週末、路口、追撞、側撞、人車代理。A2增加多人受傷，不是正式主輸入。這八項橫跨不同邊際，總和不必等於1，也不代表八個獨立機制。

M01原比例無尺度；M02原比例StandardScaler；M03相容平滑＋StandardScaler＋特徵等權；M04同平滑／尺度但區塊等權；M05 RobustScaler；M06 EB；M07／M08加入多人受傷／相應區塊權重；M09 strict路口；M10平滑無Scaler。另固定強度、門檻與配對地理候選，兩路線各10核心＋8追加，共80矩陣。M04八項權重為時間每欄2/3、位置8/3、碰撞每欄8/9，矩陣乘權重平方根。Scaler母體SD與描述統計ddof1不可混為一個設定。

K-means目標：

\[
\min_{g,c}\sum_i\|z_i-c_{g_i}\|^2,\qquad
z_{ij}=\sqrt{w_j}\frac{\widetilde p_{ij}-\bar p_j}{s_j}.
\]

各里等權，不按事故數、人口或面積加權；K-means++、Lloyd、原基準seed及n_init以model registry為準（後期主要配置n_init50、max_iter300、tol1e-4）。Route A為Pooled，Route B為2024-only年度檢查，**不是Track A分類／Track B直接關聯**。路線B先凍結決策再做路線A，不能用Pooled／2025倒改訓練選模。

Ward合併成本 (\Delta WSS=n_An_B/(n_A+n_B)\|\bar z_A-\bar z_B\|^2)，歐氏尺度、不加空間鄰接約束。Silhouette (s_i=(b_i-a_i)/\max(a_i,b_i)) 衡量該尺度分離，CH／DB亦為內部指標；不跨不同特徵空間直接取最高值宣稱最佳。ARI／NMI比較共同ID原標籤；Hungarian只為輪廓對齊，零交集不能硬配。子樣本未抽中不能當錯分；co-assignment分子／共同抽入分母各自保存。

GMM：(f(z)=\sum_k\pi_k\phi(z;\mu_k,\Sigma_k))，E步posterior與M步加權更新；full／tied／diag／spherical covariance、K1–5共20基準。BIC／AIC不能單獨證明自然類群；Gaussian／尺度／reg_covar／局部EM與初始值皆影響posterior。使用Option C診斷，保留原K-means標籤。

U57完整組成：

\[
q_{ic}=\frac{n_{ic}+\alpha\pi_c}{N_i+\alpha},\quad z_{ic}=\sqrt{q_{ic}},\quad
\|\sqrt p-\sqrt q\|=\sqrt2 H(p,q).
\]

主alpha10、raw替代0、K2/3/4、n_init20／seed42，沒有再做逐格Scaler／PCA／DTW；Hellinger距離不編入時間循環先後。四家族12主＋12raw＋360次80%子樣本＋12個2024模型，共396fit／7,920初始化；事件擾動20次只對固定中心指派，不是另fit。所有結果保留，不能用外部B差較大再選模型。

### 4.3 群差與探索相關

固定原群成對方向0−1、0−2、1−2，對照M04高1−低0。signed SMD：

\[
d_{ab}=\frac{\bar x_a-\bar x_b}{\sqrt{[(n_a-1)s_a^2+(n_b-1)s_b^2]/(n_a+n_b-2)}}.
\]

逐變數有效N、SD ddof1、linear quantile、20共同bins的重疊、ECDF最大差保存；零SD或不足資料有NA原因。不把SMD當顯著性、不對固定456里直接套iid檢定。Pearson／Spearman／區內去平均、原量／比例／分母加權對回答不同問題；共用A的高相關不等於因果，也不證明完全數學重複。

### 4.4 條件關聯模型與效果量

核心五X：人口密度、elderly_ratio、children_ratio、RD、MR；展示增量依序10,000、0.10、0.05、5、0.10。使用展示增量尺度 (x_j/\Delta_j)，所以係數theta對應一個展示增量。REG-S3含intercept、五X、11個district dummy，共17欄，dummy參照按原population_district_code順序。區碼參照不能擅換中文排序。自由面積另加log(A)變18欄；Chapter7加入JF後六X，連free logA與11FE共19參數／區塊。

**Fractional logit／grouped working score**：

\[
\mu_i=\Lambda(x_i'\theta),\quad
Q(\theta)=-\sum_iw_i[y_i\log\mu_i+(1-y_i)\log(1-\mu_i)],
\quad s_i=w_ix_i(y_i-\mu_i).
\]

主等里 (w_i=1)，0與1合法；trial加權用自己的有效N，目標改變，不保證事件binomial獨立；OLS只是線性基準，不保證預測在[0,1]。主要AME仍等里平均，另存分母平均，不能混作同一效果。

**完整T5／C4 multivariate fractional softmax**：

\[
\mu_{ic}=\frac{e^{x_i'\beta_c}}{1+\sum_{r=1}^{C-1}e^{x_i'\beta_r}},\quad
Q=-\sum_iw_i\sum_{c=1}^{C}y_{ic}\log\mu_{ic}.
\]

參照類係數固定0只為識別，所有類的預測／AME仍報出；T5四組自由係數，17×4=68參數，C4三組。Hessian含跨類別非零項。T5年齡全域限制各df4，不能把五個閉合AME當五個獨立檢定。時間與碰撞unknown不補Other，不將獨立邊際相乘造joint。

**PPML**：

\[
\mu_i=\exp(x_i'\theta+o_i),\quad
Q=\sum_iw_i[\mu_i-y_i(x_i'\theta+o_i)],\quad
s_i=w_ix_i(y_i-\mu_i),\quad H=\sum_iw_i\mu_ix_ix_i'.
\]

主count模型工作權重1；N／受傷B均非負整數、合法0保留。自由面積 (\log\mu=\alpha+X\beta+FE+\gamma\log A)；集中offset (o=\log(tA))，固定面積係數1；有效事故受傷offset (o=\log N_{valid})。offset是條件均值限制，不是WLS權重或交通暴露。Poisson QMLE不要求variance=mean，仍需要合適mean／依賴條件才可作過程推論。

對原量變數展示增量Δ：CMR=exp(theta)，精確百分比 (100[\exp(\theta)-1])；局部count AME為 (\theta\overline\mu)，完整有限變化為 (\overline\mu[\exp(\theta)-1])。兩者不能同稱一次介入的實際改變。比例AME (100\overline{\mu(1-\mu)}\theta) 單位pp；組成為 (100\overline{\mu_c(\theta_c-\sum_r\mu_r\theta_r)})，各類加總0。

Offset率另為 (r_i=\mu_i/\exp(o_i))，rate AME=\(\theta\bar r\)；與count AME不同單位。count-derived位置share (q_i=\mu_{Ii}/(\mu_{Ii}+\mu_{Oi})) 導數為 (q_i(1-q_i)(\theta_I-\theta_O))，不是直接fractional模型 (E[I/(I+O)\mid X]) 的必然同值。

實作：[fractional/OLS/PPML](finding/association_methods/fractional_response_methods.py)、[組成](finding/association_methods/multivariate_fractional_methods.py)、[marginal effects](finding/association_methods/association_marginal_effects.py)、[count/NB2人工](finding/association_methods/count_association_methods.py)。

### 4.5 數值資格與PPML修復

原合格契約：finite資料／參數／預測、有效滿秩X、\(\|\sum_i s_i\|_\infty/W\le10^{-7}\)、H最小特徵值/W>1e-10、condition<1e12、最大|theta|≤25。optimizer_success旗標單獨不定Pass；相反地，端點接近門檻也不能自動過關。原BFGS一個零初始、gtol1e-9、max_iter1000；沒有失敗後暗換多個初值挑結果。

48個PPML原本使用展示增量尺度，不能誤寫「完全未標準化」。原score超標且precision loss，穩定局部objective差支持大型objective相減的精度限制；沒有原line-search歷史，不斷言唯一失敗機制。正count列設計滿參數秩提供有限解充分條件，單看全X滿秩不夠。

U65A只由原有限端點續接Damped Newton：以H/W、s/W作Cholesky solve、穩定局部objective、Armijo1e-4、初步長1、回退0.5、最多50更新／每次25回退；無pinv、penalty、clipping、重啟。48個皆一次完整步長1通原門檻。REM Fit ID與原Model ID分開，原失敗不回改成功。有效結果由[resolution registry](finding/assets/taipei_ppml_numerical_remediation_final_qualification/chapter6_model_result_resolution_registry.csv)選取，不能直接讀B27舊失敗payload當現在模型。

### 4.6 空間描述、共變異與多重比較

原代表點與固定ID順序，EPSG3826歐氏距離；Queen有3孤立里、4components，Queen-like／KNN4／KNN8各自保存。Moran描述：

\[
I=\frac{n}{S_0}\frac{z'Wz}{z'z}.
\]

缺失時使用原政策的有效誘導圖／active mean／row-standardization；非任意刪孤立。原Moran無置換p，不是LISA顯著熱點圖。

Sum-score sandwich與Delta：

\[
\widehat V=H^{-1}\left[\sum_{i,j}K(d_{ij}/b)s_is_j'\right]H^{-T},\qquad
V_g=G\widehat V G'.
\]

不另錯乘／除樣本數；HC0是K=I，HC1含原有限樣本係數，12區cluster用區內score總和。Spatial HAC固定Wendland (K(r)=(1-r)_+^4(1+4r)) 與Bartlett ((1-r)_+)，500／1000／2000m，主候選Wendland1000。二維Bartlett不保證所有設計PSD，逐V核對，不clip特徵值或偽逆。

完整V秩不足不必然表示某個低維 (RVR') 也奇異；T5全部五AME閉合的預期秩不足不代表參數V壞掉，也不應強制反轉。FE不保證區間獨立，小G12的有限樣本問題未解。1000m有23無非對角鄰居里，但K對角仍為1，並非「這些里沒有任何variance」；Wendland非對角和中位約1.150、207里<1，只是支持診斷，不是有效樣本數。

原固定11比較：PC01 MR→追撞；PC02 MR→路口；PC03 RD→路口；PC04人口→人車proxy；PC05/06兩年齡→完整T5各df4；PC07/08 RD／MR→N；PC09/10 RD／MR→受傷；PC11人口→集中。Holm家族固定11，不因NA縮小；內部placeholder1不是實測p。若有合法推論，Wald應用原R矩陣；目前正式Wald／SE／CI／p仍NA，不能解讀為p>0.05或「無關聯」。

### 4.7 敏感度與反證設計

- Chapter6原171核心：6.3共32、6.4共12、6.5共127；後者包含84 LODO（七主模型×12區）、14年度、8低分母、18 GEO及3 R20。原6.1的175提案含4個條件式NB2，後正式核心移除未合格NB2成171；另拓樸最多4、實跑3，不混成同一預算。
- LODO刪一區重估的是保留樣本投影；其min/max不是CI，不以刪區成功替代失敗主模型。年度真實Outcome改用相應年份，B2／B3固定，不能說是完整獨立外部驗證。
- 低分母用事前N≥10／20等有限規格，保留所有主樣本；GEO讀已保存S1–S3資料不重做GIS；R20只移除True10。
- 拓樸J／J+U、VB-S1／S2分開；VB-S2只合法精確共界1/k，正面積重疊／孔洞不硬分配，當前所有cityNode唯一嚴格里內，所以兩邊界差0，不推一般政策無影響。
- Chapter7原131里11區可同時容納JF P25=6.177314與P75=9.580224；IQR=3.402910。這是操作支持，不是joint positivity證明。JF+1支持257里，不能所有456里都當觀測內介入。

### 4.8 最終14日時間dependent multiplier：已試而未取得正式資格

只固定原三模型 `C7B-Y1-JF`（N）、`C7L-I-JF`、`C7L-O-JF`（各19參數），不重fit真實資料。TC01為N模型RD展示係數；TC02為I模型JF；TC03為JF的I−O log CMR。

\[
s_{kt}=\sum_i x_i(Y_{kit}-\widehat\mu_{ki}/731),\quad
\delta\theta_k^*=H_k^{-1}\sum_t\xi_t\widetilde s_{kt}.
\]

同一731日序列的Gaussian MA14 multiplier跨全部里與N/I/O共用，13個presample innovations，均值0、variance1、Cov為Bartlett lag14。不得分開抽I／O後漏掉TC03 cross-model covariance，也不額外除456或731。

原日score另以10欄calendar Z（intercept、六weekday、2025 indicator、年週期365.25的sin/cos）QR殘差化；保持原theta，不是重新估研究模型。理論假設為calendar可表達均值、中心化殘差弱相依及合適variance制度；calendar延伸沒有由stationary Shao定理自動保證。ACF不足以證明平穩，7／28日只診斷、不挑最好頻寬。

推論目標A是本期有限觀測；B是固定X、固定地理、固定永久地方特徵及calendar條件下的時間過程pseudo-true PPML projection；不是空間超母體C、不是因果／風險。文獻核對範圍見[literature registry](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_inference_literature_registry.csv)與Unit65B的[14份讀書紀錄](references/unit65b_inference/)，Shao(2010)特定平穩假設不能當本案理論Pass。

只選一個方法家族，四個必要DGP各150rep，每rep三個basefit；前10rep各三個非線性perturbed-score參照，1800＋120=1920 MC optimizer，另6small。每rep499 common draws，共299,400**人工內部draw**，不是實際資料正式bootstrap。四DGP由弱／獨立、同日共同shock、中度AR至強AR＋第二年variance×1.7；T3為事前必要不利情境，不能事後說它不合假設就丟掉。

資格門檻：Type I≤.075且Wilson upper≤.10，coverage≥.925且Wilson lower≥.90，有效比例≥.99，one-step RMSE／reference SD≤.10、MAE／SD≤.05，無失敗替補。只校準global null，沒有partial-null、power或uniform有效性證明。對稱絕對擾動CI與離散p是幾乎互補的同一程序，不是兩個獨立證據。

## 5. 已完成實證：支持、反證與原始結果位置

本節列出各階段主要數字及完整結果入口。全部逐係數、逐模型、分母、ID、score、H、Jacobian、失敗、圖表與MC replicate由各單元Registry／CSV／NPZ／JSON保存；不以此處四捨五入數字替代機器讀入。所有新條件效果為描述性model projection，沒有獲准的顯著性或因果主張。

### 5.1 原夜間研究：早期結果仍須保留

2025全年22,762，Astral夜間6,795；夜間照明可判者6,332開啟、363未開／故障、97無照明，另3未知。分群再排3筆道路關鍵缺失與91筆速限0，N=6,701；這些篩選只屬舊案，不得移植到現在全天里級資料。

含月份模型49維、去月份47維；去月份一般矩陣6 PCs解釋83.97%變異。K3跨種子／矩陣ARI=1；展示K5可細分情境，但跨權重ARI=.459、初始化最小pairwise ARI=.706，不能稱最優／穩健五群。凌晨型571件，lighting issue12.96%，24h死亡事故11件、1.93%；整體照明Cramér V=.061、區V=.089，受傷Kruskal–Wallis p=.300。這些是**未做多重比較、未處理時空群聚、固定已選標籤的探索檢定**，不是Chapter6正式p。2–30日死亡2人未併24h。

來源：[期中報告](report/taipei-nighttime-crash-midterm.md)、[去月份Notebook](finding/nighttime_no_month_midterm.ipynb)、[原PCA／分群](finding/夜間事故PCA與分群比較.ipynb)、[原五群profile](finding/夜間事故五群profile與照明比較.ipynb)、[原資料準備](data/code/prepare_nighttime_clustering_data.ipynb)。舊未完成的移除天候、PCA70／90%、不降維、速限0及固定夜間敏感度，不能因後來做了新案就標完成。

### 5.2 Chapter3空間／分母與Chapter4分類

- S0兩年44,212；側撞Queen Moran I=.401904（當項有效n453），九主要比例中較高；側撞區內變異約58.88%。沒有Moran p／顯著熱點認定。
- 最小有效分母50的A2候選只剩333里，涵蓋事故91.30%但固定里面積51.53%，說明低N篩選有代表性成本，不能只看保留事故占比。
- 區塊相容平滑在保存計數拆分中，A／B兩路線各10/10特徵的等里Brier較raw低；這是該分割診斷，非任何平滑普遍優越或新增交通資訊。
- M03→M04 Pooled距離Spearman .9132、5NN平均重疊72.19%，證明權重非純標籤文字改動。

最終核准主模型A-M03-K3，群0／1／2為161／132／163里；名稱分別「側撞偏高、深夜偏低型」、「追撞偏高、路口比例偏低型」、「追撞偏低、週末偏高型」。主Silhouette=.124116；對照A-M04-K2低路口177／高路口279，Silhouette=.199143。弱分離、重疊與方法依賴均保留，不能命名為高風險／富裕／住宅機制。

4.3共2,210登錄實驗（內含Ward切割，不全是獨立optimizer），500單起點＋500多起點、500固定抽樣K-means、200完整預處理抽樣、500 Ward子樣本切割與完整切割等。80%樣本365/456，共用ID，50rep；多起點降低inertia波動，不保證樣本穩定。K-means／Ward全樣本ARI約.249–.567，Ward自身抽樣穩定較弱。4.5另81組固定K敏感度，沒有重新選最終K。

**歷史失敗修正不能遺漏**：固定K-means高K對齊未映射233列；擴至init1與Ward_sub等家族合2,853列。A-M03-K3 Ward_sub697、B-M04-K3 Ward_sub348等受影響的對齊後Jaccard／profiles停止當新證據；原檔保留。共同ID原始標籤ARI／NMI另核驗，不能因此否定全部完整樣本Ward或所有分群結果。

Route B三原2024模型指派2025，不再fit：B-M04-K2／K3／M03-K2在455共同里的標籤一致率72.53%／58.02%／63.52%；主年度B-M04-K2 ARI=.200337，125里轉組。動態高低路口輪廓可見，但不是同一批里永久型態。公館2025無有效比例保留NA。

完整表：[EDA綜整](report/taipei-eda-synthesis-and-clustering-readiness-completion.md)、[K選擇](report/taipei-k-selection-cluster-validation-completion.md)、[4.3穩定性](report/taipei-cluster-stability-algorithm-comparison-completion.md)、[4.5限制](report/taipei-preprocessing-spatial-sensitivity-completion.md)、[跨年](report/taipei-cross-year-temporal-stability-completion.md)、[最終逐模型證據](finding/assets/taipei_final_cluster_selection_delivery/candidate_model_evidence.json)、[原標籤核對](finding/assets/taipei_final_cluster_selection_delivery/original_label_stability_verification.json)。

### 5.3 GMM、外部群差與替代分類反證

GMM20基準，合168次GMM fit／1,600個EM起點，原正式K-means refit0。diagK3是主要診斷；三玉里posterior約.389/.475/.136、標準化entropy約.903，說明邊界重疊。raw／EB、抽樣／擾動敏感，不因BIC低而換主模型。完整[Notebook](finding/taipei_gmm_probabilistic_clustering.ipynb)與[報告](report/taipei-gmm-probabilistic-clustering-completion.md)。

19外部變數＝5人口／道路核心＋B2／交通補充＋4負擔；主三群每變數三對，對照一對，共76。主要群差例如：

| 比較／變數 | 原單位差與signed SMD | 解讀 |
| --- | --- | --- |
| C0−C2人口密度 | −9,904.296人/km²；d=−.560635 | 群2登記人口密度較高，不是事故者居住證據 |
| C1−C2人口密度 | −9,520.744；d=−.515488 | 有群均值差但重疊／區內異質仍在 |
| C0−C1高齡比 | −2.093pp；d=−.626796 | 居民年齡差，不是駕駛年齡機制 |
| C1−C2主要道路比 | +8.132pp；d=.799289 | 對外部道路功能有描述資訊，不證道路造成群型 |
| C0−C1 RD | −2.912km/km²；d=−.300770 | RD群差較弱，不能全部道路指標一概而論 |

原主群觀測負擔：

| 群 | 里數 | 事故總數 | 每里事故mean | 受傷和 | 每里受傷mean | 每有效事故受傷mean | 等里年化密度mean | 聚合事故/(2×群面積) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 161 | 15,574 | 96.733 | 20,417 | 126.814 | 1.3203 | 169.137 | 99.823 |
| 1 | 132 | 16,953 | 128.432 | 22,786 | 172.621 | 1.3565 | 259.269 | 93.802 |
| 2 | 163 | 11,685 | 71.687 | 15,460 | 94.847 | 1.3248 | 211.772 | 58.322 |

群1等里負擔較高，但聚合密度群0>群1；這不是數值矛盾，是權重／estimand不同。四C同事故來源衍生相依，不能互當獨立驗證。34事前規格展118case／2,652行，262行不足資格NA；全市方向多保持，不等於控制地理混雜後成立。B2逐類L/U可跨正負，原觀測群差不能推完整分區差；B2覆蓋門檻敏感度存在反向，不因篩選就認定品質被改善。

U57替代分類12主全部保存。T5K3相對原M03的共同碰撞資訊loss正確值**24.940075580pp**、位置loss**14.638940762pp**；M03 joint residual保留**.276797746%**、TC20K3 **1.254306451%**。原U57報告四處引用另於[勘誤](finding/assets/taipei_research_framework_transition_pre_association_audit/unit57_completion_report_errata.md)更正，原報告未覆寫。全部候選2024→25固定模型ARI約.014–.160、alpha0/10 ARI約.019–.536；K2抽樣較穩是反證的一部分，不可以只宣稱「所有分群失敗」。原C0側撞與深夜里級r約−.210，但事件P(側撞且深夜)=1.7475%、邊際乘積1.7523%，不支持群名隱含單一共同機制。

完整外部證據：[5.2](report/taipei-population-road-network-comparison-completion.md)、[5.3](report/taipei-land-use-transportation-facilities-comparison-completion.md)、[5.4–5.6整合](report/taipei-chapter5-overnight-completion.md)、[U57完整報告](report/taipei-clustering-design-reassessment-completion.md)與各同名assets CSV。

### 5.4 Unit6.2探索相關與拓樸建置

180主環境×事故對皆有效（168對N456、路寬12對N453）、105環境對、45完整組成成分、40分母加權對全部留存，非只列支持H的配對。

| 探索配對 | Pearson r／補充 | 限制 |
| --- | --- | --- |
| RD×路口比例 | .404637；Spearman .332971；區內r .448831 | 未控制其他核心X |
| RD×事故N | .128316；區內 .049561 | 道路量與組成不同問題 |
| MR×事故N／受傷B | .416254／.432523 | 不等於曝險校正效果 |
| 人口密度×事故密度 | .400875；Spearman .531266 | 共同面積分母 |
| 人口密度×事故N | −.318430；原人口數×N .033212 | 原量與密度不同，不是自動辨識混淆 |
| RD×事故密度 | .711695 | 強共用1/A |
| MR×追撞／路口 | .288066／−.139794 | 保留反向結果 |
| 人口密度×人車proxy | .260302 | 不作個人或步行風險 |

6.2A先以道路密度每區最低／最高選24里（不讀事故選樣），保留2,013幾何交點紀錄／1,553未確認GEO-P1；303高度signature衝突，確認路口數NA。缺原Node的SHP不具全市拓樸資格，Gate不過。後取得歷史PBF才另建6.2B，不將舊代理升格為真值。

最終6.2B全市原Node：J24,448、U2,046、ramp723、roundabout entry147，共27,364；區域ledger55,285另27,921在市域外／洞，不能稱全市漏配里。J典型里median48、min4／max322；J/L median7.983551節點/km。城市U/(J+U)=7.7225%，等里mean6.0267%；劍潭U99／202=49.0099%，不是誤判率。全部高U里保留。

三個舊幾何中心與指定Node距9.659704／21.129741／33.657174m；原中心沒有degree≥3Node，附近Node不能假充原中心確認。四類稀有真實目標均查無，fallback不作驗證成功；area:highway-only未獨立驗證。NEW11距邊界.175526424m仍唯一里內，不snap。16原QA與8新補充結果／限制分別實際接受後Gate A；不是24個地面真值。

J與J+U count／density／perkm排序相關.982113／.990945／.966449；現有合法共界／非唯一重疊Node0，所以VB1/2全里差0。J/A×原RD r=.861256、EXT-I1 maxVIF7.740838；J/L×RD r=.471454、EXT-I2 maxVIF2.990379；replacement EXT-I3 max2.981609，rawcount＋free logA max8.334656。最終35unique X-only投影、因恢復原區碼參照實際70投影，不是事故模型fit。建議優先J/L，J/A有限replacement、原J量描述；後來獨立補充3個Outcome fit不反推6.2B已做事故模型。

來源：[探索報告](report/taipei-correlation-exploratory-association-completion.md)、[6.2A](report/taipei-road-network-traffic-exposure-feasibility-completion.md)、[6.2B原試驗](report/taipei-historical-osm-topology-intersection-construction-completion.md)、[補件](report/taipei-historical-osm-topology-intersection-continuation-completion.md)、[全市報告](report/taipei-historical-osm-topology-intersection-full-city-completion.md)。

### 5.5 Chapter6有效條件點估計與PPML修復

三個主要單一比例合格，N456；以下AME為等里局部pp，控制其餘五X架構及行政區：

| X展示增量 | 路口比例 | 追撞比例 | 人車proxy比例 |
| --- | --- | --- | --- |
| 人口密度+10,000 | +1.113407 | −1.297052 | +.966043 |
| 高齡比+.10 | −1.2991 | −.028340 | +.581093 |
| 幼年比+.05 | +.747059 | +.798066 | +.146440 |
| RD+5 | +2.537301 | +.665262 | −.395840 |
| MR+.10 | −1.576948 | +.741462 | −.620017 |

完整T5順序06–09／09–17／17–19／19–22／22–06：高齡+.10 AME=[−3.157626,+4.668709,−1.127261,−.695782,+.311960]pp；幼年+.05=[−.333859,+.011447,+.507905,+.572260,−.757753]pp。每組加總0；不把局部導數當整個人口結構真實移轉或通勤目的。

EXT-I2 J/L+1→路口+1.651481pp，同模型RD+5為+1.61516pp、MR+.10為+.08855pp；JU/L為+1.6068pp。EXT-I3 J/A+100→+4.29235pp。與原主模型參數變化不能識別中介、機制或新增獨立驗證。

48 PPML修復後主要有效結果：

| 模型／X | CMR | 精確相對% | 局部AME與單位 |
| --- | --- | --- | --- |
| N freeA，人口+10,000 | .8110336 | −18.89664% | −20.30706件／里／兩年 |
| N freeA，RD+5 | 1.309382 | +30.93821% | +26.13505件／里／兩年 |
| N freeA，MR+.10 | 1.051049 | +5.104927% | +4.827346件／里／兩年 |
| 受傷freeA，人口+10,000 | .8122772 | −18.77228% | −26.74744觀測人次／里／兩年 |
| 受傷freeA，RD+5 | 1.309941 | +30.99407% | +34.73234觀測人次／里／兩年 |
| 受傷freeA，MR+.10 | 1.062681 | +6.268111% | +7.821099觀測人次／里／兩年 |
| N areaTime，人口+10,000 | .9814441 | −1.855589% | count −1.816009件；rate −3.947065件／年／固定km² |
| N areaTime，RD+5 | 1.559408 | +55.9408% | count +43.07822；rate +93.62978件／年／固定km² |
| 受傷validN，MR+.10 | 1.011248 | +1.124826% | rate +.0148298觀測受傷人次／有效事故 |

自由面積gamma N=.3449948、受傷=.3412528，不是固定offset1；未正式檢定gamma=1。人口×集中由探索r正轉條件點略負，不能就此斷言已辨識某種混淆／因果。

修復使84 LODO、14年度、18 GEO、3 R20與8低N全部數值合格；RD×N LODO AME+23.5550～+27.4113、12/12同向；MR×受傷+6.4920～+10.0348、12/12同向；人口×集中count AME−4.7103～+.135887，只有11/12負向。高齡深夜原比例AME刪區−.5621～+1.1940、9/12同向；晚峰也一次反向。不能稱完整T5每成分都穩定。

48原／修復診斷AME最大差約.000002292，數字近似不允許回溯把原score失敗改Pass。主要原score約7.078674e-7／3.147518e-7／2.101026e-7，修復到1.2796e-13／1.426539e-13／9.522597e-15。原失敗歷史與REM版本均須保留。

完整效果、C4所有成分、年度與逐區反證見[原Batch報告](report/taipei-chapter6-association-batch-completion.md)、[v2整合](report/taipei-chapter6-association-batch-completion-v2.md)、[U65A](report/taipei-ppml-numerical-remediation-final-qualification-completion.md)與三份正式Notebook。後期有效模型由resolution registry優先，v1主PPML失敗表只作歷史端點診斷。

### 5.6 空間推論與Unit6.5B的失敗資格

原63個covariance位置在修復後全部實算，56數值合法、7個12區cluster fullV秩不足；44個殘差Moran描述位置全部完成，沒有置換p。B27先有36實算／27受阻，U65A補27，不能把「63位置」與「63當時實算」混讀。

U65B以七模型×四空間DGP×null／alternative的56 cells、每cell250rep，共14,000 MCfit；另14個方法人工，全部有Ledger。共用fit比較八covariance估計器，不是每估計器另14,000fit。88個contrast×method組合沒有取得完整資格；Gaussian multiplier若只複製選定HAC variance，不會自動修正錯誤kernel／依賴假設。wild cluster、空間／時間bootstrap某些僅理論候選，不得全部寫成實際執行。

最後Orange表示有限描述／點估計可用、正式過程推論不足；不是研究完全失敗，也不是「固定城市故理論上不可能推論」。完整理論、eligibility、MC Type I／coverage／SE表與文獻見[U65B報告](report/taipei-statistical-inference-qualification-completion.md)、[Chapter6最終推論資格](report/chapter6-final-inference-qualification-report.md)、[Notebook](finding/taipei_statistical_inference_qualification.ipynb)及[assets](finding/assets/taipei_statistical_inference_qualification/)。

### 5.7 Chapter7 Batch1：道路與位置補充

73新真實fit、4small人工，全數數值合格，0修復。主要4負擔、6位置、7 JU、8年度、48 LODO保留原Outcome與六X設計，分母／同樣本比較明示。

| 條件效果 | JF+1 CMR | RD+5 CMR／補充 |
| --- | --- | --- |
| 事故N | 1.030091 | 1.299476 |
| 受傷觀測B | 1.033344 | 約1.29904 |
| 面積時間集中 | 約1.1032 | 約1.46851 |
| 有效事故受傷率 | 約1.00251 | 約1.00063 |
| 路口I | 1.042389 | I/O相對差另保存 |
| 非路口O | 約1.009717 | JU替代JF的O CMR約1.048001 |

JF×非路口LODO AME−.091953～+.664936，11/12方向，刪北投反向；MR原fraction刪區只有7/12保方向。不能宣稱JF普遍增加所有事故，或非路口保護。JF IQR在131里凍結共同支持上N精確有限變化9.06721件／里／兩年，不當所有456里效果。

**Count–composition bridge**：原whole I−O JF展示係數差.0318455265，所以count-derived share局部AME最多25×|差|=.796138pp；實際.738713pp，與原fraction1.651481pp不同。+1精確FD分別.735929／1.638352pp。這不是算式矛盾：比的是conditional means之比 vs fraction conditional mean；free logA、其他參數與平均權重也不同。不為逼一致而重fit。

位置兩模型擬合均值逐里相加不必等於單獨N模型投影，最大差8.468022件；觀測I+O=44,197與N44,212另有未知15。來源：[Batch1總報告](report/chapter7_batch1_completion_report.md)、[burden Notebook](finding/taipei_road_network_structure_accident_burden.ipynb)、[位置Notebook](finding/taipei_intersection_nonintersection_accident_burden.ipynb)。

### 5.8 Chapter7 Batch2：完整時間與時間×位置

T5時段06–09／09–17／17–19／19–22／22–06，時長3／8／2／3／8小時；深夜沿事故原日期，不把00–06移前日。兩年731天，weekday523天34,488件、weekend208天9,724件，日曆時間非交通量。

| T5 | 觀測事故 | RD+5 CMR | MR+.10 CMR | JF+1 CMR |
| --- | --- | --- | --- | --- |
| 06–09 | 7,406 | 1.282925 | 1.089248 | 1.030179 |
| 09–17 | 20,455 | 1.290311 | 1.071389 | 1.036875 |
| 17–19 | 6,659 | 1.351282 | 1.095362 | 1.037454 |
| 19–22 | 5,578 | 1.297752 | 1.045566 | 1.015140 |
| 22–06 | 4,114 | 1.295082 | 1.127244 | 1.006387 |

六spec：M74-01 T5五區塊、M74-02 WD2兩區塊、M75-01 pooled J TL10、M75-02 pooled JU TL10、M75-03 2024 J TL10、M75-04 2025 J TL10，各10區塊，共47次PPMLblock，非47個互不相關研究問題；T5／WD2／TL10共95／38／190參數，獨立空間單位456，score不能用4,560稀釋。

RD晚峰相對+35.13%最大，日間因baseline較高精確FD約+13.02件／里／兩年最大；每小時標準化又以晚峰較大。相對％、絕對件數及日曆時數回答不同問題。RD／MR40個時間位置規格係數正向，但共享資料，非40次獨立驗證。JF五I格正向；非路口晚間／深夜主CMR約.991162／.987707，JU／年度四O格轉向，不可形成穩定保護敘事。

TL10有效時間邊際7,405／20,446／6,658／5,575／4,113，與T5差1／9／1／3／1共未知位置15，不能用T5分母假裝完整位置。TL10模型邊際與其他投影不強制相等，最大逐里valid margin差8.14943保存。所有完整組成梯度／FD與加總限制有獨立式核對。

來源：[Batch2報告](report/chapter7_batch2_completion_report.md)、[時間Notebook](finding/taipei_temporal_accident_burden.ipynb)、[joint Notebook](finding/taipei_joint_spatiotemporal_accident_burden.ipynb)、[47模型registry](finding/assets/taipei_temporal_accident_burden/chapter7_batch2_model_result_resolution_registry.csv)。

### 5.9 Chapter7 Batch3：案例及最後時間推論

案例先凍結X-only排名、SHA與選樣規則，才首次讀案例Outcome；團隊此前已看過全市研究，不能宣稱整個研究從未看Outcome。相同district、RD gap≤.25SD、五control最大gap≤.75SD、RMS≤.50、target gap≥.75SD；樣本SD使用完整456里ddof1，A優先、不重複選里。strict候選A74／B63，唯一預定fallback未啟用。

Pair A的target為JF，控制人口密度／高齡／幼年／MR／logA；Pair B的target為MR，改控制人口密度／高齡／幼年／JF／logA。A優先原131支持集合，B採自己的MR局部支持條件，不能把131里當B的必要或充分條件。

| Pair／里 | RD | JF | MR | N | I／O | T5觀測分布 |
| --- | --- | --- | --- | --- | --- | --- |
| A 名山 | 19.413878 | 9.845023 | 0 | 112 | 77／35 | 14,61,17,15,5 |
| A 天和 | 18.465147 | 8.009142 | 0 | 19 | 13／6 | 4,11,1,2,1 |
| B 新安 | 6.964654 | 3.813695 | .119092 | 29 | 12／17 | 6,14,3,4,2 |
| B 翠山 | 5.798235 | 3.492503 | 0 | 6 | 2／4 | 0,6,0,0,0 |

全在士林；最多兩組四里、166事故，非全市代表。A為Illustrative compatibility，I share .6875對.68421幾乎相近。**B最終應讀Mixed evidence**：高MR的N/I/O count方向相容，但I share12/29=.413793高於2/6=.333333，與whole-period count-derived MR share方向相反；不能只說兩組完全相容，也不能與原fraction target直接同一比較。翠山6件全日間，不能說其他時段風險為零。選樣／原資料未因反證替換。

原固定界、歷史道路、J/U與S0點只作展示，沒有新增事故—Node配對。pair maps及count圖採共同尺度；兩張整合圖為候選，不是最終海報。見[案例證據資格](finding/assets/taipei_road_network_geographic_case_studies/chapter7_case_evidence_qualification.csv)、[修訂紀錄](finding/assets/taipei_final_temporal_inference_qualification/chapter7_case_interpretation_refinement.json)、[案例Notebook](finding/taipei_road_network_geographic_case_studies.ipynb)。

保存參數另導出的I/O相對CMR：T5×四spec共20配對，RD17/20、JF18/20為I較大，MR3/20；whole-period J/JU／兩年度／12 matched LODO共16配對，RD16/16、JF16/16、MR0/16。JF2025晨間／深夜相對方向反轉。只比同樣本／X／權重／offset配對，不能各取兩個獨立min/max相減。

時間方法結果：

| 比較 | log點估計 | CMR／ratio CMR | 正式SE／CI／p |
| --- | --- | --- | --- |
| TC01 RD+5→N | .2619608423 | 1.299475657 | NA |
| TC02 JF+1→I | .0415156281 | 1.042389452 | NA |
| TC03 JF I−O | .0318455265 | 1.032358021 | NA |

| 必要DGP | TC01／02／03 Type I | coverage | 共同判定 |
| --- | --- | --- | --- |
| T0較弱／獨立 | .046667／.033333／.060000 | .953333／.966667／.940000 | 前2過，TC03 Wilson界未過 |
| T1同日共同shock | .080000／.053333／.060000 | .920000／.946667／.940000 | 三項合併門檻皆未過 |
| T2中度AR | .080000／.066667／.066667 | .920000／.926667／.933333 | 三項合併門檻皆未過 |
| T3強AR＋variance改變 | .100000／.133333／.093333 | .900000／.860000／.906667 | 三項皆未過，不可事後捨棄 |

1,920 MC optimizer／6人工無數值失敗、非線性one-step誤差閘門全過（最大RMSE/SD .065455、MAE/SD .047962），仍不等於Type I／coverage資格成立。G1理論／calendar延伸及G4實際均值／variance制度亦未充分支持；因此三項DIAGNOSTIC_ONLY、實際正式common draw0／真實refit0。原11 family與新3 family分開。內部placeholder1、摘要CSV `nan`都不是「p=1」或不顯著。

完整：[Batch3 A–L報告](report/chapter7_batch3_completion_report.md)、[時間Notebook](finding/taipei_final_temporal_inference_qualification.ipynb)、[MC Type I](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_monte_carlo_type1.csv)、[正式結果NA](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_primary_contrast_results.csv)、[draw未執行紀錄](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_bootstrap_draw_registry.json)。

### 5.10 Finding與海報候選的正式邊界

| 編號／候選 | 最新可確認狀態 | 必須保留的限定 |
| --- | --- | --- |
| Finding01 | 原學生核准，空間異質性 | 有限觀測地理描述；不附未授權顯著性 |
| Finding02 | 5.1有條件採用 | 路口輪廓可重複，但里成員年度敏感 |
| Finding03 | 5.1有條件採用 | 多面向描述性分類，弱分離／方法依賴 |
| Finding04 | 5.2紀錄有條件採用 | GMM只診斷重疊／不確定性，不取代主模型 |
| Finding05／06 | U58明示有條件採用 | 限原M03/M04環境／負擔群差，不移植U57新分類或當直接關聯／獨立驗證 |
| Finding07 | U61明示有條件採用 | 原U57固定456里、12候選的可解釋性／資訊／可靠性取捨；不是所有分群都失效 |
| E62-A–D | 探索／條件描述候選，不是Finding08 | A道路／比例、B人口proxy與集中、C完整時間、D負擔；主PPML修復後更新但無正式p |
| Chapter7四海報區塊 | 待學生選擇，無最終Finding／海報核准 | 道路密度、相對／絕對／時間尺度、結構補充與反證、兩組地理案例 |

教授／全組驗收不由學生接受JSON、技術矩陣Pass、commit或Codex敘述自動成立。歷史報告Pending可保留，只需依後來明示接受紀錄辨識現在狀態。

## 6. 技術架構、程式輸入／輸出與重現

### 6.1 工作包結構

```text
DSSI2026-group-2/                         Git root；main
└─ econ-5166-student-kit/                 研究工作包／所有本文相對路徑
   ├─ RESEARCH_HANDOVER.md               本文件；唯一此次新增交付
   ├─ PROJECT.md                        多階段脈絡、資料／貢獻索引；部分歷史與亂碼
   ├─ AGENTS.md / FINDING-RULES.md       教師規範；Git由學生操作
   ├─ README.md / CLAUDE.md / .claude/  工作包與工具入口
   ├─ .gitignore / .venv/               忽略環境／temp；Python套件環境不屬研究輸出
   ├─ data/
   │  ├─ raw/                          原始CSV／SHP配套／ZIP／PBF與原始文件Notebook
   │  │  └─ osm/2025-01-01/             歷史PBF，另有子層忽略規則
   │  ├─ code/                         處理Notebook、unitXX helper、schema/config、環境文件
   │  ├─ processed/                    原夜間資料、crosswalk、A/B/C、Final/schema／文件
   │  │  ├─ association/               829欄資料
   │  │  ├─ unit62a_road_candidate_pilot/  受限幾何與VD位置
   │  │  ├─ unit62b_intersection_pilot/   拓樸Pilot與相容路長
   │  │  ├─ unit62b_continuation_qa/      8案補件
   │  │  ├─ unit62b_intersection_candidates/ 全市Node／里表／ledger
   │  │  ├─ chapter6_association/         獨立正式拓樸補充層
   │  │  ├─ unit65b_inference/            每日充分統計
   │  │  ├─ chapter7_focused_analysis/    道路／位置資料
   │  │  ├─ chapter7_temporal_joint_analysis/ T5／WD2／TL10與日表
   │  │  └─ chapter7_case_temporal_inference/ 案例／日score／NPZ
   │  └─ temp/                         解壓／中介／快取／歷史隔離副本；Git忽略
   ├─ finding/
   │  ├─ *.ipynb                       正式統計Notebook及舊夜間成果
   │  ├─ *_support.py / *_plots.py      早期研究運算／繪圖
   │  ├─ unit57* / unit58* / unit61* / unit62* / unit65*  階段控制與交付
   │  ├─ chapter6_batch_*.py            B27估計／推論／驗證／交付
   │  ├─ chapter7_batch[1-3]_*.py       三批控制、估計／模擬／結果／交付
   │  ├─ association_methods/          純方程、AME、covariance、Holm、PPML修復
   │  └─ assets/<研究名稱>/             逐分析CSV／JSON／NPZ／圖／Protocol／Manifest
   ├─ report/                          各期完成報告、三分鐘摘要、原提案／期中報告
   ├─ references/unit65b_inference/     14份理論／來源閱讀紀錄
   ├─ deliverable/
   │  ├─ slides/                       舊夜間3分鐘tex／script與提案PDF
   │  ├─ paper/                        目前只有.gitkeep，無現行正式論文稿
   │  └─ app/                          只有.gitkeep，無研究應用部署
   ├─ attachments/                     工作包附件，非完整原對話
   ├─ templates/                       教師資料／finding／報告範本，非實證資料
   └─ skills/                          教師技能規則，非已執行研究結果
```

下方附錄進一步逐檔列raw／processed、全部正式Notebook、全部Python程式、全部report、每個assets根目錄實際檔數及Git歷史。逐MC的數千個payload不在本文展開成數千個無解讀路徑；其**完整逐檔樹與bytes／SHA由原Manifest**提供，逐fit用Ledger與array registry定位。這樣可同時定位全部成果與辨識版本。

### 6.2 Pipeline輸入、輸出與先後次序

表中是重建依賴順序，不是本次已執行命令。部分`finalize`、`verify`、`validate`也會寫檢核／Checkpoint或觸發saved-output review；**檔名含verify不保證純讀**，應先讀source。不要把所有Python檔一次循環執行。

| 順序／入口 | 主要輸入 | 主要輸出／注意 |
| --- | --- | --- |
| 0 原始文件／1.x驗證Notebook | raw固定bytes、官方證據ZIP | schema／crosswalk／品質；原始文件中的Pending是當時狀態 |
| 1 `prepare_taipei_crashes_2024_2025.ipynb` | 兩年事故＋代碼／規則 | 45130 standardized CSV／schema／doc |
| 2 `prepare_taipei_village_base_and_crash_spatial_assignment.ipynb` | standardized、固定界、crosswalk、歷史界 | village base／S0–S3 assignment與品質表；不用最近里 |
| 3 `prepare_taipei_dataset_a_and_c.ipynb` | standardized／assignment／base | 四spec A/C annual／pooled及分母 |
| 4 `prepare_taipei_dataset_b1.ipynb` | 原人口／crosswalk／固定A | B1兩表；單元24 helper |
| 5 `prepare_taipei_dataset_b2.ipynb` | 細計面／crosswalk v1/2／核准幾何規則 | B2與不確定L/U；保留原有效面 |
| 6 `prepare_taipei_dataset_b3.ipynb` | OSM SHP／號誌／行穿／路寬／MRT | B3七候選與quality；不生成真實路口 |
| 7 `prepare_taipei_final_analytical_datasets.ipynb` | A/B1/B2/B3/C、schema | Final兩表490欄、feature registry |
| 8 Chapter3各support→plot→Notebook | Final五固定資產、地理 | EDA、平滑候選、matrix registry、clustering protocol |
| 9 Chapter4 baseline→K selection→stability→profile→sensitivity→annual→final | 固定候選矩陣／Protocol | 原labels／centers／diagnostics／final cluster registry；2025最後才指派 |
| 10 Chapter5 design→GMM→population/road→land/facility→burden→robustness→profiles | 固定A labels、B/C | 外部描述、GMM診斷、76對比、敏感度；不調K |
| 11 `unit57_feature_preparation.py`／`unit57_models.py`等 | 保存S0原event、固定原模型 | 完整T/C/joint counts、396fit候選與共同資訊，原模型不動 |
| 12 `unit58_association_preparation.py`與U58控制／測量 | 原既有表、U57／calendar | 829欄association、full preservation及測量契約 |
| 13 `unit61_design.py`／方法驗證；`unit62_analysis.py` | association／固定方法 | Protocol／人工資格／探索相關；不是自動真實fit |
| 14 U62A acquisition/evidence→road pilot→traffic assessment | 原道路與官方有限車流證據 | 24里幾何代理／Gate結果，不合格不生空白全市表 |
| 15 U62B acquire→raw verify→parse→topology→synthetic→pilot／QA→continuation→city | 歷史PBF、固定界／路長、明示QA接受 | 原Node cache／24pilot／456候選／full_city診斷；INT-S2仍deferred |
| 16 `chapter6_batch_control/data/models/inference/integrate/...` | 正式Protocol、association、拓樸獨立層 | 174fit、B27 payload／Ledger／covariance／AME／報告 |
| 17 `unit65a_diagnostics/guards/estimation/results/...` | 精確48失敗ID與原端點 | 48 REM、resolution registry與27cov／12Moran恢復；不能重跑已發生fit |
| 18 `unit65b_design/simulation/diagnostics/qualification/...` | 有效174模型、日充分統計、理論規則 | 14000MC／14small、方法資格、Orange；不擴張真實模型 |
| 19 Batch1 `control→preparation→models→analysis→delivery/notebooks→verify→finalize` | 有效Chapter6、原event、JF／道路／A | 73模型、focused資料、support／位置／反證；見各腳本函式 |
| 20 Batch2同順序 | 原event＋focused＋calendar | T5/WD2/TL10資料、47block、J/JU／年度結果 |
| 21 Batch3 `control`先X-only freeze，`chapter7_batch3_cases.py`才讀Outcome | X-only表、原地理／路網／event | 四里案例／來源圖／資格；無新事故配Node |
| 22 Batch3 `temporal→simulation→parameter_review→evidence→qualification→delivery→verify→finalize` | 原三模型X／theta／H、731日、固定Protocol | 6small／1920MC與299400人工draw，正式draw stage受阻；P21／Manifest |

所有寫入或fit入口都受單元授權／SHA／ledger保護。現有腳本通常為當次特定workspace設計，而不是可任意覆寫的通用make pipeline；`if __name__=='__main__'`可能直接估計、產圖或seal。

### 6.3 環境與可重現性

本機Python3.12.2 64bit／Windows11 AMD64，專案`.venv/Scripts/python.exe`；kernel `dssi-urban-crash`，display **DSSI Urban Crash**，kernel位於`.venv/share/jupyter/kernels/`。本次以distribution metadata確認核心版本與保存鎖檔一致：

| 套件 | 版本 | 套件 | 版本 |
| --- | --- | --- | --- |
| pandas | 3.1.1 | numpy | 2.5.5 |
| scipy | 1.18.1 | statsmodels | 0.15.0 |
| geopandas | 1.2.0 | shapely | 2.2.0 |
| pyproj | 3.8.0 | pyogrio | 0.13.0 |
| scikit-learn | 1.9.1 | matplotlib | 3.11.2 |
| libpysal | 4.15.1 | esda | 2.10.0 |
| nbclient | .11.0 | astral（原鎖檔） | 3.2 |

完整127 distributions含pip見[urban_crash_requirements.txt](data/code/urban_crash_requirements.txt)，環境建立、底層GIS與Windows kernel權限紀錄見[environment.md](data/code/urban_crash_environment.md)及[validation JSON](data/code/urban_crash_environment_validation.json)。舊[descriptive_requirements.txt](data/code/descriptive_requirements.txt)是不完整的早期依賴，不能代替現行鎖檔。中文字型Microsoft JhengHei／DejaVu fallback；圖表可以在暫存工作區調整字型cache，不改原套件／ACL／安全規則。

**Mode A**是讀回已保存、版本綁定結果的乾淨Notebook審閱，通常fit_calls0；不等於重新完整訓練。**Full Mode B**（從raw／原環境重建所有成果）與跨機器未完整驗證。部分Notebook在沒有saved outputs時可能切到計算或失敗，因此接手先讀其code／config，不按Run All碰碰運氣。

### 6.4 完整重現程序：先安全讀回，再決定是否獨立重建

1. **取得完整資料副本**：Git clone本身可能缺PBF、ignored temp cache、未追蹤Chapter7成果與不允許散布的證據ZIP。先與學生確認合法交付管道，按Manifest確認存在與SHA；缺檔即標Missing，不抓最新版頂替固定歷史版。
2. **確認根與現況**：在工作包根讀AGENTS、FINDING-RULES、本文件，`git status --short`、`git rev-parse HEAD`、`git diff --cached --stat`皆可只讀；不要fetch／reset／clean／stage。確認正式87%、P21 STOP與最新授權邊界。
3. **只讀保存結果**：VS Code直接開Notebook看保存表／PNG；或Python `json.loads(Path(...).read_text(encoding='utf-8-sig'))`查看cells／outputs；CSV按schema與`__MISSING__`，NPZ以`allow_pickle=False`讀。此路徑不用Jupyter啟動、不新fit。
4. **身分校驗**：逐Manifest的精確path／bytes／SHA、model registry的array SHA／shape／dtype／ID／參數順序；JSON若是舊Pending只作歷史，不覆寫expected。報告／Manifest的排除範圍與post-seal獨立pins要一起讀。
5. **讀取有效模型**：Chapter6先resolution registry再metadata／npz；Batch1的`chapter7_batch1_control.effective`遵同一registry，Batch2的`old`再從Batch1模型或原有效模型解析。不要按目錄字母序選第一個npz。未執行本次module import，因部分import有全域讀寫副作用。
6. **核對樣本與效果**：模型自己的sample ID／N／spec／Outcome分母、X順序、單位、w、offset、point qualification都對上；再讀CMR／AME／FD。年度count期間不同、率與count不同、ratio與ratio-of-means不同；原NA不能轉0或p=1。
7. **若另外明示授權Mode A clean review**：先確認Notebook的review guard、Mode A旗標、pre/post模型／ledger SHA與fit_calls guard，再用原DSSI kernel；過程應不新增fit／covariance／MC／bootstrap。Windows若啟動受阻，保留錯誤，不能關Jupyter權限檢查或改安全設定。
8. **若另授權在新副本建環境**：沿`urban_crash_environment.md`的Python3.12.2、127項鎖版及獨立kernelspec，不覆寫既有`.venv`；不同OS／wheel／Python版本需要獨立驗證。環境validator會寫JSON／暫存測試，故不是本次只讀任務的必跑步驟。
9. **若另授權Full Mode B重建**：在獨立副本按§6.2依賴順序重做；先定新輸出位置、不可變歷史pins、擬合／MC預算、一次失敗規則、IO恢復與ledger，確認原ZIP／PBF／GIS快取均可合法取得。原歷史預算已耗用，不會因「重現」自動免費新增。
10. **交付與驗收**：新輸出比對舊reference但不覆寫，區分同機數值一致、完整Mode B、跨機器、人工研究驗收、教授／全組接受；由學生自行VS Code stage／commit／push。原子IO恢復不得重複已發生optimizer。

本次可用的純只讀命令例（在工作包根）：

```powershell
git status --short
git log --all --date=short --format="%h %ad %s"
git diff -- PROJECT.md
Get-FileHash -Algorithm SHA256 -LiteralPath finding/assets/taipei_final_temporal_inference_qualification/delivery_manifest.json
& .\.venv\Scripts\python.exe -B -X utf8 -c "import json; from pathlib import Path; p=Path('finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_checkpoint.json'); print(json.loads(p.read_text(encoding='utf-8-sig')))"
```

### 6.5 重要Manifest與證據版本

| 交付 | 路徑 | 保存SHA-256／範圍 |
| --- | --- | --- |
| Chapter6原B27 | [原Manifest](finding/assets/taipei_chapter6_association_execution/delivery_manifest.json) | 原封存與失敗payload保留；U65A驗證歷史1,587筆expected，不以後觀測hash取代 |
| U65A | [修復Manifest](finding/assets/taipei_ppml_numerical_remediation_final_qualification/delivery_manifest.json) | 48 REM與有效mapping，原126合格保護 |
| U65B | [資格Manifest](finding/assets/taipei_statistical_inference_qualification/delivery_manifest.json) | 模擬／資格／文獻，獨立於真實fit預算 |
| Batch1 | [Manifest](finding/assets/taipei_focused_road_network_research_design/delivery_manifest.json) | `a74365bfa7a9bf0c9bbd72034d8c52cc407e3f348e2aa0bc6b92fa377825183a`；736項 |
| Batch2 | [Manifest](finding/assets/taipei_temporal_accident_burden/delivery_manifest.json) | `72754149f653e8a886120d7ca6ee00fe61ff79739da144f9fa250f08a24833d9`；489項，P20 |
| Batch3 | [Manifest](finding/assets/taipei_final_temporal_inference_qualification/delivery_manifest.json) | `1198c096a19b984211eccbc4776827036f0526b34b3c7ca252c2c4695dc4d2f7`；5,197項，P21 |
| Batch3 post-seal | [核對紀錄](finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_post_seal_verification.json) | Manifest本身／四根層敘述報告等避免循環，另有pins；不是整個workspace都列同一manifest |

Manifest與本文件SHA只識別bytes，不認證語義正確、資料真值、權利或理論；含亂碼的檔案也可能「完全符合當時封存SHA」。

## 7. Git歷史與研究紀錄保存

Remote設定為`https://github.com/chester931225/DSSI2026-group-2.git`，本機main追蹤origin/main。此次只讀完整`git log --all`、重要commit的實際變更清單／PROJECT歷史版本、working diff與stage；未fetch、未連線確認目前遠端branch。提交者欄位不證實個人人工作業、唯一作者、品質或驗收。

| Commit／日期 | 實際研究里程碑 | 讀取注意 |
| --- | --- | --- |
| `6697451` 09-29 | 原Taipei streetlight proposal | 舊案問題，不是現行全天研究 |
| `03a4ff2` 10-10、`f339b18` 11-05 | 提案定義／修訂 | 題目與設計有演變，不用現在敘事倒寫歷史 |
| 11-09多個Agent checkpoint、`2f52b2b`11-10 | 期中夜間分析／展示 | checkpoint message不是最終研究驗收 |
| `56920e4`11-25 | 里級研究與獨立Python環境 | 最早現存移轉版已從D開始，早期A/B/C定義缺證據 |
| `27b9db7`11-25、`33bc78a`11-26 | raw文件／資料驗證 | 原文件Pending是當時狀態 |
| `13b7713`11-26 | Unit1.7補充來源 | ZIP權利／來源與研究ready分開 |
| `931377e`11-27 | Chapter2正式資料交付 | Final490欄基準 |
| `ec8b5a1`／`c0c20e7`／`f2b78de`11-30 | Chapter3稽核／EDA／候選準備 | 非後期association正式模型 |
| `9f8f8c9`／`3052a3f`／`0bf430a`／`14578cc`11-30 | Chapter4基準、穩定性、架構／敏感度、年度／最終交付 | 後來的未映射補充優先於早期「全部對齊成功」敘述 |
| `c0a59f4`11-30 | 5.1／GMM／外部比較設計 | 不因標題廣泛就推定含後來全部結果 |
| `f5ccbd6`12-01 | 5.8架構轉向／資料稽核 | 仍有當時未授權6.1等歷史狀態 |
| `07a7a92`／`33deabc`12-01 | 6.1／6.2 | 核心Protocol／探索相關 |
| `f137dc0`12-02 | 6.2B | 初期建置與QA階段，後續另有補件／全市 |
| `07e4c28`12-03 | message「6.5」，實際含補件／全市、Chapter6批次、U65A與大量成果 | 需看tree，不能把message當完整內容；此為目前HEAD |

所有commit清單另列附錄。本文建立前，`git diff --stat`只見tracked PROJECT變更115行（111 insertions／4 deletions），stage空；工作包未追蹤6,729檔。U65B與Chapter7許多本機成果尚未由Git追蹤；PBF子目錄／data/temp等可能忽略，不能靠別人clone就認定可接手全部證據。Git記錄既有raw刪除／重新上傳也保留，不由本次清理history。

## 8. 目前工作狀態、已知問題與下一步

### 8.1 已完成、待接受、未開始

| 狀態 | 工作 |
| --- | --- |
| 已完成並有後續學生接受紀錄 | Chapter0–5原限定成果、F+／Revision3.0與Findings01–07；Chapter6受限數值／推論結果；Chapter7 Batch1與Batch2的限定技術成果 |
| 最新技術交付但待學生接受 | Unit7.6兩組案例、Unit7.7 Orange時間推論資格、是否登錄88／89.5% |
| 無正在背景運行的研究批次之證據 | P21 STOP；本次只讀與文件建立，不是新研究工作恢復 |
| 未開始／未授權 | 7.8整合、Chapter8、Chapter9、最終海報、Finding08、重新開統計方法搜尋 |
| 暫緩／非核心 | 環境雙重分群、Prediction、因果、NB2真實研究、全市traffic/VKT、全市actual-use補強、INT-S2複雜路口實體整合 |
| 未完成驗證 | Full Mode B、跨機器、現場路口真值、教授／全組最終驗收、即時遠端push、個別成員實際人工作業 |

進度百分比是各版Roadmap權重下的管理紀錄，不是統計可信度、工時或評分。Chapter6舊79／83／88與新版Chapter7的75起點／83／87屬不同權重與接受節點；不直接加總、不回溯把舊建議變正式。

### 8.2 尚存文件／技術問題（本次不修原檔）

1. **實際問號亂碼**：只讀掃描PROJECT、report與assets Markdown發現30條含連續4個以上`?`或replacement字元的可疑行；包括PROJECT現行兩列、Batch3追加資料／貢獻列、主報告補充段、三分鐘摘要Pair B行及部分unit副本。不是單純終端字型顯示問題；原bytes已有問號。具體位置見附錄問題索引。
2. **Pair B解讀不一致**：三分鐘摘要前段仍說兩組相容，其補充行又亂碼。應以保存CSV與interpretation refinement JSON判為B Mixed evidence，並列12/29對2/6反證；不要直接信摘要。
3. **題目／RQ／Git摘要歷史殘留**：PROJECT頂端仍列D原版及舊題目、舊remote核對日期；U61已學生採新版題目六RQ，P21才是最新停止點。新題目學生核准不等於教授全組同意。
4. **U57敘述勘誤**：四個引用值見獨立errata；原報告／舊Pending有意保留，不當成後來推翻數值的證據。
5. **Ward對齊史料**：早期4.3較廣「無未對齊」表述已被後續2,853列補充限制；受影響摘要停用，不刪原資料。只使用後續核驗允許的scope。
6. **Windows kernel／字型cache**：歷次有WinError5在連線檔建立、非Notebook運算本身；另有字型cache提示。成功review沿既有DSSI流程，未關安全／ACL；新機不可假設免權限問題。
7. **原人工封存錯誤**：Chapter6先8次Helper回傳格式誤讀，真實fit未開始但人工次數已耗用；額外8有明示授權。修正呼叫端／無fit封存預檢後才續，不把歷史失敗免費化。
8. **PPML與IO歷史**：BFGS48精度停止由一次REM恢復；ledger原子替換曾被鎖，traceback證明在下一optimizer前，只IO重試，沒有重做已計fit。U65A第一人工端點FD取消誤差另以固定非平穩點及逐列score核對，未改步長／門檻重擬。
9. **其他已修正歷史錯誤**：Batch2 producer list括號語法錯誤在執行前停止；Validator誤用Series `.array`同名屬性改明確key；Batch3初期`sys`缺import在optimizer前修正。這些與實際fit失敗分開，不擅宣稱新增模型／研究數值改變。
10. **Review的能力邊界**：127 Notebook保存error0與224 Python AST0，只證保存／語法，不證所有entrypoint安全可重跑、環境永遠相同或方法可靠。

### 8.3 接手建議優先序（建議，不是新授權）

1. 先交學生審閱7.6案例反證與7.7 Orange／正式NA，明確決定接受範圍及是否登錄88／89.5%。本交接不代簽。
2. 若學生另要求文書修復，按CSV／JSON／原可讀code重建亂碼文字，另版本化更正紀錄並處理受影響Manifest／pins；不要直接補字後保留舊SHA聲稱原seal仍成立。本次只標問題。
3. 若另授權7.8，優先整合已完成的四海報區塊：RD與負擔、相對／絕對時間尺度、JF／MR結構補充與反證、最多兩組地理案例。完整保留北投／JU／年度／低N／Pair B與推論NA，避免新題材或新fit。
4. 在正式最後交付前，學生逐項檢查Git未追蹤／ignored的必要成果與來源權利；依課程自行VS Code提交。需要跨機器重現時，先解決合法資料取得與cache依賴，不以新下載最新版代替。
5. 不建議再搜尋統計方法、擴MC或加車流／actual-use為本輪先決條件；如未來做獨立暴露或因果研究，須新問題、樣本與設計，不能把未用預算視為既有授權。

## 9. 研究限制與文字禁區

- **Association≠causation**：控制五／六X＋district FE不等於消除混淆、反向因果、選擇或測量誤差。加入JF使RD／MR改變不識別中介或機制；年度相似也不識別因果。
- **居住地≠事故發生地**：登記居民的人口密度／年齡是里背景，不代表事故者年齡、居住地、交通行為或通勤目的；ecological fallacy保持。
- **沒有交通暴露**：人口、固定面積、道路km、入口／號誌與日曆時數都不是VKT、車流、行人通行量或旅次。CMR是條件觀測均值比，不稱駕駛／行人風險、道路危險機率或政策效果。
- **來源／時間不一致**：固定OSM2025-01快照、細計未知生效日、2026 MRT、計畫路寬／存續設施不保證2024–25同期actual-use；年度B2／B3重複不創造獨立觀測。
- **案件與真值**：第一當事人無官方ID、未歸里／未報案／邊界衝突、受傷缺值與位置unknown均有限制；觀測0不證真實0。受傷和不是獨立人數或傷勢程度。
- **空間與地理單位**：固定界有洞／微重疊／歷史錯配；里級聚合受MAUP與尺度影響。代表點距離非交通網距離；Queen／KNN是描述設計，不是實際依賴範圍證據。
- **分群與名稱**：K-means／GMM為所選特徵與尺度的資訊壓縮，低Silhouette、年度不穩、平滑／抽樣／算法依賴限制自然類別主張；posterior不是分錯機率或因果屬性。分類與直接關聯共享資料，不是獨立驗證。
- **分母與組成**：J/A與RD、人口／事故密度共享A；B/N與N/B衍生相依。T5／C4閉合，各成分非獨立；時間時長不同，參照只是識別。ratio of conditional means不等於conditional mean of ratio。
- **點估計／不確定性**：數值滿秩、score過門檻、PSD、finite預測、MC無optimizer失敗，都不證CI coverage。NA不是不顯著、p=1、零效果或「已證無關聯」。有限LODO／年度範圍不是95%CI。
- **有限校準**：U65B／7.7人工DGP不是真實過程，MC 150或250rep有MC誤差，必要不利DGP失敗不能事後忽略；fixed city不構成絕對不可能定理。calendar去均值不能自行建立平穩／穩定variance制度。
- **案例**：X-only抽樣控制事後挑Outcome，仍不是隨機樣本／實體因果matching；同區四里不代表全市，未控制地形／實際活動／道路使用。不得由兩個6／29件小樣本比例做普遍結論。
- **權利與可重現性**：OGDL資料、ODbL衍生、官方HTML／PDF、來源ZIP權利範圍不同；private repo不是散布許可。ModeA／SHA一致不等於FullModeB／跨機器／語義真值。不要因發現sealed文字錯誤就靜默覆寫。

## 10. 重要決策—證據—狀態索引

以下為最短接手導航；各報告末尾的人工接受／Protocol／Manifest連結可再下鑽。沒有原對話的決策，以專案封存的授權原文／JSON為可確認依據，不自行擴張。

| ID | 決策／研究事實 | 證據／路徑 | 現行狀態 |
| --- | --- | --- | --- |
| D01 | 夜間→2024–25全日456里 | [PROJECT](PROJECT.md)、Git`56920e4` | 已採；舊夜間結果獨立保存 |
| D02 | 第一當事人候選，不按全列加傷亡 | [raw文件](data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb)、[標準化schema](data/processed/taipei_crashes_2024_2025_standardized_schema.json) | 已採操作定義，非官方ID認證 |
| D03 | 固定geometry／面積、S0主／S1–3敏感 | [assignment schema](data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json)、[unit22](data/code/unit22_spatial_support.py) | 已採，不修界／snap |
| D04 | 糖廍同規則納入 | [crosswalk](data/processed/village_crosswalk.csv)、PROJECT Unit1.4 Revision | 已接受，原provisional證據狀態保留 |
| D05 | B1月平均存量與年齡和比 | [B1文件](data/processed/taipei_dataset_b1_pooled_documentation.ipynb) | 已採，非交通暴露 |
| D06 | B2工作CRS B級與方案B | [B2文件](data/processed/taipei_dataset_b2_documentation.ipynb)、[unit25](data/code/unit25_zoning_support.py) | 限定可用，actual-use／全覆蓋不成立 |
| D07 | 土地補強不正式建置 | [5.3A](report/taipei-land-use-data-enhancement-feasibility-completion.md) | 暫緩B／C，原資料保留 |
| D08 | Route B隔離2025、主要M03/M04 | [前處理](report/taipei-preprocessing-candidate-completion.md)、[Final registry](finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json) | 已採，不用B/C選模 |
| D09 | Ward_sub未映射摘要停用 | [4.5](report/taipei-preprocessing-spatial-sensitivity-completion.md)、[原標籤核對](finding/assets/taipei_final_cluster_selection_delivery/original_label_stability_verification.json) | 必須保留限制 |
| D10 | A-M03-K3／A-M04-K2及Findings02/03接受 | [Chapter4接受JSON](finding/assets/taipei_external_comparison_design_explainability/chapter4_final_student_approval.json) | 學生限定採用，非自然類型 |
| D11 | GMM只Option C、Finding04 | [5.2報告](report/taipei-population-road-network-comparison-completion.md) | 診斷用途，未作主模型 |
| D12 | 19外部變數76比較／05與06 | [5.6](report/taipei-external-profiles-research-findings-completion.md)、[U58接受](report/taipei-research-framework-transition-pre-association-audit-completion.md) | 原模型有條件學生採用 |
| D13 | U57 A–F全部比較、396fit | [方案JSON](finding/assets/taipei_clustering_design_reassessment/research_architecture_options.json)、[報告](report/taipei-clustering-design-reassessment-completion.md) | 原候選保存，未替換正式分類 |
| D14 | F+／Revision3.0、六RQ、新題目／Finding07 | [U61 §B](report/taipei-association-research-design-method-validation-completion.md) | 學生採用；教授全組未確認 |
| D15 | 原6H／11限制／七主模型 | [U61](report/taipei-association-research-design-method-validation-completion.md)、[B27](report/taipei-chapter6-association-batch-completion.md) | 保持固定，不因探索改H |
| D16 | NB2人工未資格，171核心 | [U61 NB失敗](report/taipei-association-research-design-method-validation-completion.md) | 真實NB2 deferred |
| D17 | SHP proxy不得真實路口；車流/VKT暫緩 | [6.2A](report/taipei-road-network-traffic-exposure-feasibility-completion.md) | A＋有限B主線；C／D另案 |
| D18 | PBF原Node QA補件→Gate A | [原建置](report/taipei-historical-osm-topology-intersection-construction-completion.md)、[續篇](report/taipei-historical-osm-topology-intersection-continuation-completion.md)、[全市](report/taipei-historical-osm-topology-intersection-full-city-completion.md) | 已接受有限結果，不是ground truth |
| D19 | JF優先補充、JU／VB敏感 | [全市候選建議](report/taipei-historical-osm-topology-intersection-full-city-completion.md)、[Chapter6補充層](data/processed/chapter6_association/taipei_topology_supplementary_layer.csv) | 已限定採作獨立layer，不覆寫原829欄 |
| D20 | 8人工封存失敗另授權8 | [B27 checkpoint報告](report/taipei-chapter6-batch-execution-checkpoint.md)、[B27總報告](report/taipei-chapter6-association-batch-completion.md) | 歷史失敗計費保留 |
| D21 | 48 PPML單次端點修復 | [U65A報告](report/taipei-ppml-numerical-remediation-final-qualification-completion.md)、[resolution](finding/assets/taipei_ppml_numerical_remediation_final_qualification/chapter6_model_result_resolution_registry.csv) | 48 REM有效，原失敗不回改 |
| D22 | 空間推論不合格 | [U65B](report/taipei-statistical-inference-qualification-completion.md)、[最終資格](report/chapter6-final-inference-qualification-report.md) | Orange，11正式NA |
| D23 | 聚焦道路／位置73fit | [Batch1](report/chapter7_batch1_completion_report.md)、[模型registry](finding/assets/taipei_focused_road_network_research_design/chapter7_model_result_resolution_registry.csv) | 技術／限定結果已接受 |
| D24 | count/share bridge非同目標 | [Batch2](report/chapter7_batch2_completion_report.md) | .738713pp與1.651481pp差異保留，不強配 |
| D25 | 六spec47block、完整T5／TL10 | [Batch2結果](report/chapter7_batch2_completion_report.md)、[接受紀錄](finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch2_student_acceptance.json) | 學生接受，正式87% |
| D26 | X-only兩組四里，不看Outcome換case | [選樣Protocol](finding/assets/taipei_road_network_geographic_case_studies/chapter7_case_selection_protocol.json)、[freeze](finding/assets/taipei_road_network_geographic_case_studies/chapter7_case_selection_frozen.json) | 7.6技術完成待接受 |
| D27 | Pair B Mixed evidence | [qualification CSV](finding/assets/taipei_road_network_geographic_case_studies/chapter7_case_evidence_qualification.csv)、[修訂JSON](finding/assets/taipei_final_temporal_inference_qualification/chapter7_case_interpretation_refinement.json) | 優先於舊摘要／亂碼文字 |
| D28 | 14日唯一時間方法／必要四DGP | [凍結Protocol](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_inference_frozen_protocol.json)、[MC表](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_monte_carlo_type1.csv) | 數值可用但正式共同資格不過 |
| D29 | 無真實正式draw／結束方法搜尋 | [draw registry](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_bootstrap_draw_registry.json)、[stop](finding/assets/taipei_final_temporal_inference_qualification/chapter7_temporal_final_stop_decision.json) | 不自行補跑或更換方法 |
| D30 | 87%／P21／7.8另授權 | [handoff](finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_student_decision_handoff.json) | Batch3人工待決，未自動89.5% |
| D31 | 原則零Git mutation／角色與實際貢獻分開 | [AGENTS](AGENTS.md)、PROJECT Team、各期git state | 學生自行操作Git；不由commit推個人貢獻 |

## 11. 新ChatGPT接手指令範本

> 先讀RESEARCH_HANDOVER.md §0、§8、§10與最新P21／student handoff，再查相應原始CSV／schema／code／Notebook保存輸出。現行正式進度87%，7.6／7.7待學生接受；所有正式11＋3比較SE／CI／p NA，最後Orange，方法搜尋停止。只在新使用者明示範圍內工作。不要重fit、增加MC、run all scripts、改既有成果、替舊失敗改Pass、拿NA當不顯著或把舊PROJECT第一頁當現行狀態。Pair B採Mixed evidence；PROJECT與Batch3部分文字有實際亂碼，需另授權修復並更新seal。保持原版本／來源／分母／支持樣本／ID／限制；不作因果、個人風險或暴露主張。Git由學生操作，教授／全組／個別人工作業未知。若缺資料或歷史原文，標明無法確認並繼續不受影響的工作。





## 附錄A：所有report索引（保留早期與失敗歷史）

| 檔案 | 原文標題 |
| --- | --- |
| [chapter6-final-inference-qualification-report.md](<report/chapter6-final-inference-qualification-report.md>) | Unit 6.5B — Statistical Inference Qualification & Finite-Sample Validation |
| [chapter7_batch1_completion_report.md](<report/chapter7_batch1_completion_report.md>) | Chapter 7 Batch 1 — Units 7.1–7.3 Completion Report |
| [chapter7_batch1_three_minute_research_summary.md](<report/chapter7_batch1_three_minute_research_summary.md>) | Chapter7 Batch1 — 三分鐘研究摘要 |
| [chapter7_batch2_completion_report.md](<report/chapter7_batch2_completion_report.md>) | Chapter7 Batch2 — Unit7.4–7.5 Completion Report |
| [chapter7_batch2_three_minute_research_summary.md](<report/chapter7_batch2_three_minute_research_summary.md>) | Chapter7 Batch2 三分鐘摘要 |
| [chapter7_batch3_completion_report.md](<report/chapter7_batch3_completion_report.md>) | Chapter7 Batch3 — Unit7.6–7.7 Completion Report |
| [chapter7_batch3_three_minute_research_summary.md](<report/chapter7_batch3_three_minute_research_summary.md>) | Chapter7 Batch3 三分鐘摘要 |
| [chapter7_final_temporal_inference_completion.md](<report/chapter7_final_temporal_inference_completion.md>) | chapter7 final temporal inference completion.md |
| [chapter7_geographic_case_studies_completion.md](<report/chapter7_geographic_case_studies_completion.md>) | chapter7 geographic case studies completion.md |
| [chapter7_joint_spatiotemporal_accident_burden_completion.md](<report/chapter7_joint_spatiotemporal_accident_burden_completion.md>) | D. Unit7.5 — Joint Spatiotemporal Accident Burden |
| [chapter7_location_burden_completion.md](<report/chapter7_location_burden_completion.md>) | Unit7.3 — Intersection & Nonintersection |
| [chapter7_research_design_completion.md](<report/chapter7_research_design_completion.md>) | Unit7.1 — Research Design |
| [chapter7_road_network_burden_completion.md](<report/chapter7_road_network_burden_completion.md>) | Unit7.2 — Road Network & Accident Burden |
| [chapter7_temporal_accident_burden_completion.md](<report/chapter7_temporal_accident_burden_completion.md>) | C. Unit7.4 — Temporal Accident Burden |
| [taipei-accident-burden-comparison-completion.md](<report/taipei-accident-burden-comparison-completion.md>) | Unit5.4 — Accident Burden Comparison Completion Report |
| [taipei-accident-burden-conditional-association-completion.md](<report/taipei-accident-burden-conditional-association-completion.md>) | Unit 6.4 — taipei_accident_burden_conditional_association Completion Report |
| [taipei-accident-composition-conditional-association-completion.md](<report/taipei-accident-composition-conditional-association-completion.md>) | Unit 6.3 — taipei_accident_composition_conditional_association Completion Report |
| [taipei-analytical-dataset-audit-completion.md](<report/taipei-analytical-dataset-audit-completion.md>) | Unit 3.1 — Analytical Dataset Audit Completion Report |
| [taipei-association-research-design-method-validation-completion.md](<report/taipei-association-research-design-method-validation-completion.md>) | Unit 6.1 — Association Research Design & Statistical Method Validation Completion Report |
| [taipei-chapter5-overnight-completion.md](<report/taipei-chapter5-overnight-completion.md>) | Chapter 5 Overnight Final Report — Accident Burden, Robustness & External Profiles |
| [taipei-chapter6-association-batch-completion-v2.md](<report/taipei-chapter6-association-batch-completion-v2.md>) | Chapter 6 — 修訂版最終資格與研究交接（v2） |
| [taipei-chapter6-association-batch-completion.md](<report/taipei-chapter6-association-batch-completion.md>) | Chapter 6 — Conditional Association, Spatial Inference & Robustness Batch Completion Report |
| [taipei-chapter6-batch-execution-checkpoint.md](<report/taipei-chapter6-batch-execution-checkpoint.md>) | Chapter 6 Batch Execution — 中途狀態與預算確認 |
| [taipei-chapter6-three-minute-summary-v2.md](<report/taipei-chapter6-three-minute-summary-v2.md>) | Chapter 6 — 三分鐘研究摘要 v2 |
| [taipei-chapter6-three-minute-summary.md](<report/taipei-chapter6-three-minute-summary.md>) | Chapter 6 — 3分鐘研究摘要 |
| [taipei-cluster-profiling-interpretation-completion.md](<report/taipei-cluster-profiling-interpretation-completion.md>) | Unit 4.4 — 事故群組輪廓與研究解讀完成報告 |
| [taipei-cluster-stability-algorithm-comparison-completion.md](<report/taipei-cluster-stability-algorithm-comparison-completion.md>) | Unit 4.3 — 分群穩定性與演算法比較完成報告 |
| [taipei-clustering-design-reassessment-completion.md](<report/taipei-clustering-design-reassessment-completion.md>) | Unit 5.7 — Clustering Design Reassessment & Alternative Typologies Completion Report |
| [taipei-clustering-model-design-baseline-completion.md](<report/taipei-clustering-model-design-baseline-completion.md>) | Unit 4.1 — Clustering Model Design & Baseline Completion Report |
| [taipei-correlation-exploratory-association-completion.md](<report/taipei-correlation-exploratory-association-completion.md>) | Unit 6.2 — Correlation & Exploratory Association Completion Report |
| [taipei-cross-year-temporal-stability-completion.md](<report/taipei-cross-year-temporal-stability-completion.md>) | Unit 4.6 — Cross-year Temporal Stability Completion Report |
| [taipei-eda-synthesis-and-clustering-readiness-completion.md](<report/taipei-eda-synthesis-and-clustering-readiness-completion.md>) | Unit 3.7 — EDA Synthesis & Clustering Readiness Completion Report |
| [taipei-external-comparison-design-explainability-completion.md](<report/taipei-external-comparison-design-explainability-completion.md>) | Unit 5.1 — External Comparison Design & Cluster Explainability Completion Report |
| [taipei-external-comparison-robustness-completion.md](<report/taipei-external-comparison-robustness-completion.md>) | Unit5.5 — External Comparison Robustness Completion Report |
| [taipei-external-profiles-research-findings-completion.md](<report/taipei-external-profiles-research-findings-completion.md>) | Unit5.6 — External Profiles & Research Findings Completion Report |
| [taipei-feature-dependence-completion.md](<report/taipei-feature-dependence-completion.md>) | Unit 3.3 — Feature Dependence & Correlation Completion Report |
| [taipei-final-cluster-selection-delivery-completion.md](<report/taipei-final-cluster-selection-delivery-completion.md>) | Unit 4.7 — Final Cluster Selection & Delivery Completion Report |
| [taipei-gmm-probabilistic-clustering-completion.md](<report/taipei-gmm-probabilistic-clustering-completion.md>) | Unit 5.1A — Probabilistic Clustering & Soft Membership Analysis Completion Report |
| [taipei-historical-osm-topology-intersection-construction-completion.md](<report/taipei-historical-osm-topology-intersection-construction-completion.md>) | Unit 6.2B — Historical OSM Topology Reconstruction & Intersection Feature Construction Completion Report |
| [taipei-historical-osm-topology-intersection-continuation-completion.md](<report/taipei-historical-osm-topology-intersection-continuation-completion.md>) | Unit 6.2B Continuation — Final QA Completion Report |
| [taipei-historical-osm-topology-intersection-full-city-completion.md](<report/taipei-historical-osm-topology-intersection-full-city-completion.md>) | Unit 6.2B — Full-city Junction Candidate Completion Report |
| [taipei-k-selection-cluster-validation-completion.md](<report/taipei-k-selection-cluster-validation-completion.md>) | Unit 4.2 — 群數搜尋與分群內部驗證完成報告 |
| [taipei-land-use-data-enhancement-feasibility-completion.md](<report/taipei-land-use-data-enhancement-feasibility-completion.md>) | Unit 5.3A — Land Use Data Audit & Enhancement Feasibility Completion Report |
| [taipei-land-use-transportation-facilities-comparison-completion.md](<report/taipei-land-use-transportation-facilities-comparison-completion.md>) | Unit 5.3 — Land Use & Transportation Facilities Comparison Completion Report |
| [taipei-low-count-proportion-completion.md](<report/taipei-low-count-proportion-completion.md>) | Unit 3.5 — Low-Count & Proportion Estimation Completion Report |
| [taipei-nighttime-crash-midterm.md](<report/taipei-nighttime-crash-midterm.md>) | 臺北市夜間交通事故情境分群：期中報告 |
| [taipei-nighttime-unlit-crash-proposal.md](<report/taipei-nighttime-unlit-crash-proposal.md>) | 臺北市夜間交通事故類型分析：道路環境分群、照明狀況與事故嚴重程度 |
| [taipei-population-road-network-comparison-completion.md](<report/taipei-population-road-network-comparison-completion.md>) | Unit 5.2 — Population & Road Network Comparison Completion Report |
| [taipei-ppml-numerical-remediation-final-qualification-completion.md](<report/taipei-ppml-numerical-remediation-final-qualification-completion.md>) | Unit 6.5A — PPML Numerical Remediation & Chapter 6 Final Qualification |
| [taipei-preprocessing-candidate-completion.md](<report/taipei-preprocessing-candidate-completion.md>) | Unit 3.6 — Preprocessing & Candidate Selection Completion Report |
| [taipei-preprocessing-spatial-sensitivity-completion.md](<report/taipei-preprocessing-spatial-sensitivity-completion.md>) | Unit 4.5 — Preprocessing & Spatial Specification Sensitivity Completion Report |
| [taipei-research-framework-transition-pre-association-audit-completion.md](<report/taipei-research-framework-transition-pre-association-audit-completion.md>) | Unit 5.8 — Research Framework Transition & Pre-Association Audit Completion Report |
| [taipei-road-network-traffic-exposure-feasibility-completion.md](<report/taipei-road-network-traffic-exposure-feasibility-completion.md>) | Unit 6.2A — Road Network & Traffic Exposure Enhancement Feasibility Completion Report |
| [taipei-spatial-heterogeneity-completion.md](<report/taipei-spatial-heterogeneity-completion.md>) | Unit 3.4 — Spatial Heterogeneity Diagnostics Completion Report |
| [taipei-spatial-inference-robustness-analysis-completion.md](<report/taipei-spatial-inference-robustness-analysis-completion.md>) | Unit 6.5 — taipei_spatial_inference_robustness_analysis Completion Report |
| [taipei-statistical-inference-qualification-completion.md](<report/taipei-statistical-inference-qualification-completion.md>) | Unit 6.5B — Statistical Inference Qualification & Finite-Sample Validation |
| [taipei-unit65b-three-minute-summary.md](<report/taipei-unit65b-three-minute-summary.md>) | Unit6.5B 三分鐘摘要 |
| [taipei-univariate-distribution-completion.md](<report/taipei-univariate-distribution-completion.md>) | Unit 3.2 — Univariate Distribution Analysis Completion Report |

## 附錄B：原始實體檔案身分清單

原始Notebook文件另列附錄D。證據ZIP是容器，不是額外研究觀測。

| 檔案 | bytes | 本次讀取SHA-256 |
| --- | ---: | --- |
| [(交工處)標線型人行道圖資_202610300914.zip](<data/raw/(交工處)標線型人行道圖資_202610300914.zip>) | 4487594 | `c17a853905ee242f88a9cbdefd4cf59130c08ab0eae40495365b6d36857a70a9` |
| [(交工處)行人穿越線圖資_202407121519.zip](<data/raw/(交工處)行人穿越線圖資_202407121519.zip>) | 2005308 | `a7f4241ea1ecccfb09050fb38f4d8537a7f5ec1d4134eb7b8929217601ba0493` |
| [112迄今各里人口數按年齡分.csv](<data/raw/112迄今各里人口數按年齡分.csv>) | 21284860 | `a663a4f0329b18bb0514da7fd9f6845312d08fadef71e566faf1930c03541641` |
| [113年-臺北市死傷交通事故明細.csv](<data/raw/113年-臺北市死傷交通事故明細.csv>) | 9398043 | `b6ad23f05658531998f34ba4995a190d03872940ea48013115da89bb2a4e92c5` |
| [113年傷亡道路交通事故資料.zip](<data/raw/113年傷亡道路交通事故資料.zip>) | 40598237 | `f5a8802333ebbd5ba6573e3d7d14e3d8fb1e57be238272140e39d07c66a89e63` |
| [113年臺北市道路交通事故斑點圖 .csv](<data/raw/113年臺北市道路交通事故斑點圖 .csv>) | 1580764 | `63dbff7974735ab16ed000f344b72d5a7b9ffc6106e1dfb8030b666e99ddd45c` |
| [113村里界.zip](<data/raw/113村里界.zip>) | 22267184 | `32d7f1d611f91b1c63bea7290dd4db93b919bf380cce92b634fca992c974dd94` |
| [114年-臺北市死傷交通事故明細.csv](<data/raw/114年-臺北市死傷交通事故明細.csv>) | 4082763 | `61f0bdb52a49176746ab8b66926224b294498c9e26b2dec6eefe44906fdffa0c` |
| [114年傷亡道路交通事故資料.zip](<data/raw/114年傷亡道路交通事故資料.zip>) | 43253520 | `2a8e32266708fba9bd9764cefc07717ded978f65bae834c3b6795a992d04fbc7` |
| [114年臺北市道路交通事故斑點圖.csv](<data/raw/114年臺北市道路交通事故斑點圖.csv>) | 1606943 | `30851896b0df6000c5bca3032ecf5ad05baae04fa6973bd563ee77341cb958eb` |
| [114村里界.zip](<data/raw/114村里界.zip>) | 22200490 | `08d2feeced98473215703defdbe9da8f8d551f2fb221029557b813e1a3dd8845` |
| [G97_A_CAVLGE_P.cpg](<data/raw/G97_A_CAVLGE_P.cpg>) | 5 | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| [G97_A_CAVLGE_P.dbf](<data/raw/G97_A_CAVLGE_P.dbf>) | 272706 | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| [G97_A_CAVLGE_P.prj](<data/raw/G97_A_CAVLGE_P.prj>) | 399 | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| [G97_A_CAVLGE_P.shp](<data/raw/G97_A_CAVLGE_P.shp>) | 765784 | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| [G97_A_CAVLGE_P.shx](<data/raw/G97_A_CAVLGE_P.shx>) | 3748 | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| [taiwan-250101.osm.pbf](<data/raw/osm/2025-01-01/taiwan-250101.osm.pbf>) | 289603818 | `8d599ada093fa2d8fe9ec0480992d1bb0a4d9cd0196051047557e189d36b5f9a` |
| [taiwan-250101-free.shp.zip](<data/raw/taiwan-250101-free.shp.zip>) | 215526345 | `ad19e79129efc0a447db5fe5d684e732199a900251f04f2aacef821cfa9ff1ab` |
| [unit13_official_code_evidence.zip](<data/raw/unit13_official_code_evidence.zip>) | 300990 | `9f27bd2f9211f4c21253876529efec1414b82f0b7014f6d4028b70f66b58cc40` |
| [unit14_urban_planning_evidence.zip](<data/raw/unit14_urban_planning_evidence.zip>) | 6177243 | `695e15f7230c076b2b827f72b4337273ff795f6fc7e9c52680641c972dd72730` |
| [unit15_zoning_classification_evidence.zip](<data/raw/unit15_zoning_classification_evidence.zip>) | 285427 | `82effe1535fc7577d73accf81ee0663daa78944a11517b9e50c7bc2e197ba9b9` |
| [unit17_supplementary_source_evidence.zip](<data/raw/unit17_supplementary_source_evidence.zip>) | 44635308 | `f5394c215f0db5a0124ea831d0552fe9aa26ea1c5901797a5a8fcce042f6b3bf` |
| [unit17_supplementary_source_evidence_manifest.json](<data/raw/unit17_supplementary_source_evidence_manifest.json>) | 22503 | `e82a1eeafa2594b30bc8121f566dd9564e6c4291bd23d1e8685c637077649146` |
| [事故對照表.pdf](<data/raw/事故對照表.pdf>) | 487979 | `f40ded1ded1c816a38f421bc972cdc1320bbd280e647792207ec037d05fd3670` |
| [細計-文.dbf](<data/raw/細計-文.dbf>) | 3121 | `eba92881fc11e574f24024380c946d73cf213e86040663c4070d15b1d552a7be` |
| [細計-文.shp](<data/raw/細計-文.shp>) | 184 | `fa1767fc78c69b7683ec53e0fab8937bac6c33868bedee3c3dcc2ed38dcab731` |
| [細計-文.shx](<data/raw/細計-文.shx>) | 124 | `32d642964d494f49d08830f9c12857f9f4995b56eebf09ef2be994034b864760` |
| [細計-面.dbf](<data/raw/細計-面.dbf>) | 13982136 | `29b0484feef66c6c8417821ada8a28ed1edc0efcdffb492476fe7ada8739e1d4` |
| [細計-面.shp](<data/raw/細計-面.shp>) | 7556848 | `67d2ecc469383459e43f2609cf384a4129e09b27c590cbbb82dfa750eba758ee` |
| [細計-面.shx](<data/raw/細計-面.shx>) | 124244 | `277e5f623c5c81865aa7288fac979a279b340899a4b3bc4335638f797fc5fd69` |
| [臺北捷運車站出入口座標_1150804.csv](<data/raw/臺北捷運車站出入口座標_1150804.csv>) | 17633 | `134d8488c240fb23e04535db6a94da73006f890c83617eeedaa9b26c9f120015` |
| [號誌路口經緯度一覽20230706.csv](<data/raw/號誌路口經緯度一覽20230706.csv>) | 150844 | `4de42a369f6b6ba38df29ff2d357f8ad5aec7a237b8709edc431d77c3cfb29a7` |
| [路寬檔_提供.zip](<data/raw/路寬檔_提供.zip>) | 1062574 | `a92d7b7225509489181606158d1d9cbe3b1a4c83b120ee12d577460109852d70` |

## 附錄C：processed資料索引與實讀尺寸

以csv.reader計算資料列，不含header；無執行資料清理或模型。原位元組雜湊不等於內容結構hash。

| 檔案 | rows | columns | SHA-256 |
| --- | ---: | ---: | --- |
| [taipei_association_annual.csv](<data/processed/association/taipei_association_annual.csv>) | 912 | 829 | `8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a` |
| [taipei_association_pooled.csv](<data/processed/association/taipei_association_pooled.csv>) | 456 | 829 | `83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17` |
| [taipei_topology_supplementary_layer.csv](<data/processed/chapter6_association/taipei_topology_supplementary_layer.csv>) | 456 | 11 | `7dfb13e8fcdf03d5383b79c1782602d8c907bfb46805b014cfcef1054b9f77b2` |
| [case_original_J_U_nodes.csv](<data/processed/chapter7_case_temporal_inference/case_original_J_U_nodes.csv>) | 227 | 6 | `e053bc0172da79b10b27b0db8befac83a5f0c21e2ee015da2d3d25a4d38b629f` |
| [case_S0_accident_points.csv](<data/processed/chapter7_case_temporal_inference/case_S0_accident_points.csv>) | 166 | 11 | `708cf61732c3748ee13ada9b0d03eb2e66b10e2bd3f92e6091974ef615695cdb` |
| [chapter7_case_selected_village_profiles.csv](<data/processed/chapter7_case_temporal_inference/chapter7_case_selected_village_profiles.csv>) | 4 | 59 | `1f28a104a4c80bcbcdcd7a792dbf5438fb50120003a1b0f27a123154971708e5` |
| [chapter7_case_selection_X_only.csv](<data/processed/chapter7_case_temporal_inference/chapter7_case_selection_X_only.csv>) | 456 | 21 | `0f3d29a55d894cbe223d966ed9eb6be54c3576924158812f43b8eabc2047833b` |
| [chapter7_daily_temporal_inference.csv](<data/processed/chapter7_case_temporal_inference/chapter7_daily_temporal_inference.csv>) | 731 | 10 | `2ea69a16715ab0e94c4e485d7e7dafb19d13442c05507382b469114bd3a3b78d` |
| [chapter7_focused_annual.csv](<data/processed/chapter7_focused_analysis/chapter7_focused_annual.csv>) | 912 | 33 | `36bc4328b8f74ed6b04bd37cefc10d7dd75bbfb7eea54966b2ed1bc08d07c171` |
| [chapter7_focused_pooled.csv](<data/processed/chapter7_focused_analysis/chapter7_focused_pooled.csv>) | 456 | 32 | `6332945a97c2e531233f82118343b02ba97d66b13c1c797c03613763f8f5e283` |
| [chapter7_location_source_mapping.csv](<data/processed/chapter7_focused_analysis/chapter7_location_source_mapping.csv>) | 44212 | 15 | `444d6daceb3bd0530ad8b10480dcf3cf782151b33525e1a37b679c2e78ac991a` |
| [chapter7_daily_temporal_joint.csv.gz](<data/processed/chapter7_temporal_joint_analysis/chapter7_daily_temporal_joint.csv.gz>) | 333336 | 31 | `86f65b33213e4d9dd0d6abb56aea2d6158cd4571678a0db39d47f32f1cb3f693` |
| [chapter7_event_temporal_joint_mapping.csv](<data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv>) | 44212 | 8 | `df8c718687557acb3ed65b9e3f50cfc0cb16c8142f7d3d5c17d4900a3e870985` |
| [chapter7_temporal_joint_annual.csv](<data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_annual.csv>) | 912 | 59 | `07b10a833abcbe2fc7dac0de1e3a2ccef80a715d39674aaa32616d66fa765ce0` |
| [chapter7_temporal_joint_pooled.csv](<data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_pooled.csv>) | 456 | 58 | `f2248b2b2cd2ea0a76e161be8b6f451664f1518e672cb97a09671d984745b293` |
| [taipei_2025_descriptive.csv](<data/processed/taipei_2025_descriptive.csv>) | 22762 | 58 | `09c8bae171a8307414aa787ce36f9d5d1f2f1c455dd619e250ac3fae41f15a60` |
| [taipei_2025_nighttime_clustering_input.csv](<data/processed/taipei_2025_nighttime_clustering_input.csv>) | 6701 | 11 | `d409e9df103ff952214cf977dc0e0e8f3695cbd4e28879d143e312f4f2c5fc39` |
| [taipei_2025_nighttime_clustering_matrix_block_weighted.csv](<data/processed/taipei_2025_nighttime_clustering_matrix_block_weighted.csv>) | 6701 | 50 | `ba8178fdad20a67a80706a68fb9bb2f7013ae7c7b3a945904788635fecd4b6ed` |
| [taipei_2025_nighttime_clustering_matrix_unweighted.csv](<data/processed/taipei_2025_nighttime_clustering_matrix_unweighted.csv>) | 6701 | 50 | `179dd12b746fdd27513b70bdea0b07ac082edfc0ed331bf9f9977cf3973db98f` |
| [taipei_crash_spatial_assignment_2024_2025.csv](<data/processed/taipei_crash_spatial_assignment_2024_2025.csv>) | 45130 | 91 | `2abcb5a69c8998c2f8b40c975404b93d629fd725899f74afc991f349d9201ba5` |
| [taipei_crashes_2024_2025_standardized.csv](<data/processed/taipei_crashes_2024_2025_standardized.csv>) | 45130 | 191 | `b2ac0704068319b74f9aef2a28ad810d0cef473894a2a5cd23976f3fa7d2c252` |
| [taipei_dataset_a_annual.csv](<data/processed/taipei_dataset_a_annual.csv>) | 3648 | 128 | `4e264176c970263777eb4c564f427e1f839a45b31552a37bc4bdbfbed6b09422` |
| [taipei_dataset_a_pooled.csv](<data/processed/taipei_dataset_a_pooled.csv>) | 1824 | 127 | `081c7dd42c94e16a5684f27edaebd310a9c556bae7460783dd87fde8d26ea46a` |
| [taipei_dataset_b1_annual.csv](<data/processed/taipei_dataset_b1_annual.csv>) | 912 | 46 | `d4ad76e82ad6f00d5b146c00c0e065d2095cd9fd36fe6bbbad5feb40705ae795` |
| [taipei_dataset_b1_pooled.csv](<data/processed/taipei_dataset_b1_pooled.csv>) | 456 | 46 | `3b02fb7b338b59f2552972ccb98efa0d723e525826b301cdda021efa9ddd4e50` |
| [taipei_dataset_b2.csv](<data/processed/taipei_dataset_b2.csv>) | 456 | 127 | `1af7ce133e62a1188e8755a1e4e7bc55db8b89d639f089f1c75319c8a9ee0269` |
| [taipei_dataset_b3.csv](<data/processed/taipei_dataset_b3.csv>) | 456 | 113 | `36d6f42a86a54ba39552c611332c5185c89a3740e14f5e9e0268158ec8d9debe` |
| [taipei_dataset_c_annual.csv](<data/processed/taipei_dataset_c_annual.csv>) | 3648 | 80 | `9ab1970ed0f790ebdf31e1726094493305da00ac4efaf84b8a554f7debfa560e` |
| [taipei_dataset_c_pooled.csv](<data/processed/taipei_dataset_c_pooled.csv>) | 1824 | 79 | `caceea61ff906b3e2f0b4796a31af3373a929307a0c7f7094fb9373794f76bc6` |
| [taipei_final_analytical_annual.csv](<data/processed/taipei_final_analytical_annual.csv>) | 3648 | 490 | `b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6` |
| [taipei_final_analytical_pooled.csv](<data/processed/taipei_final_analytical_pooled.csv>) | 1824 | 490 | `ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2` |
| [taipei_village_base.csv](<data/processed/taipei_village_base.csv>) | 456 | 41 | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| [unit57_calendar_observation_summary.csv](<data/processed/unit57_calendar_observation_summary.csv>) | 1368 | 14 | `5e87045f049212f0394a76674ac3d098f6299bfbf2973765f26bb4091c79d95f` |
| [unit57_village_feature_counts.csv](<data/processed/unit57_village_feature_counts.csv>) | 1368 | 332 | `f6d03c19cd1379e81eb6365d003c50fa5ec875c44d251137b5a727480e6b538a` |
| [current_vd_equipment_locations.csv](<data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv>) | 726 | 18 | `88a20e20a206ef0d76eda129add06825ee866e108bdf34dce8de28e1a76d069c` |
| [pilot_environment.csv](<data/processed/unit62a_road_candidate_pilot/pilot_environment.csv>) | 24 | 10 | `7846cda8f50b79cde2f08e28989d15e0b71481debe5b5a8e0c383b1585750712` |
| [pilot_geometry_crossings.csv](<data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv>) | 2013 | 26 | `c2c4058c566b9219b60862e955944702ef0926acfb25200976166dd51c368b99` |
| [pilot_village_results.csv](<data/processed/unit62a_road_candidate_pilot/pilot_village_results.csv>) | 24 | 24 | `72da14898f36ae7323c9dee2d9db0424bf7b1a307d91cdeafb1b741576fae532` |
| [intersection_pilot_human_review_v2.csv](<data/processed/unit62b_continuation_qa/intersection_pilot_human_review_v2.csv>) | 24 | 15 | `49ae383e1a12b966ccb55ffb4ad0df3f6848075076015f50adeded6babefe861` |
| [qa_boundary_assignment_review.csv](<data/processed/unit62b_continuation_qa/qa_boundary_assignment_review.csv>) | 1 | 19 | `46560a300ae720e85599e3a324f76d163b6b260834274117fcb668c4f4941668` |
| [qa_center_node_location_audit.csv](<data/processed/unit62b_continuation_qa/qa_center_node_location_audit.csv>) | 3 | 25 | `38dd8c73e2027f5401a32fa3f80c62e64e749593d17b35c4a6710f188efe766c` |
| [qa_fallback_target_verification.csv](<data/processed/unit62b_continuation_qa/qa_fallback_target_verification.csv>) | 4 | 21 | `e72b1f02c500cc0802bb2678960989ae09d2c7fd5b55f57c20eba75fdcb9f71f` |
| [unit62b_supplemental_qa_results.csv](<data/processed/unit62b_continuation_qa/unit62b_supplemental_qa_results.csv>) | 8 | 11 | `e26e51d8a0021683dd3d4480b415a735f159dfe51d8202ff87455d557f2ff331` |
| [candidate_taipei_village_junction_features.csv](<data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv>) | 456 | 60 | `f8caba98f7fa11aac4b4ec921e2ac5cac4237238b5a9dbedd3021aebc9e36b4b` |
| [candidate_taipei_village_junction_specifications.csv](<data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_specifications.csv>) | 1824 | 16 | `ef49221af88f09693ba33a9ce53fd53781170fd8d10ceb48a316f8b79a72ec4f` |
| [candidate_topological_junction_nodes.csv](<data/processed/unit62b_intersection_candidates/candidate_topological_junction_nodes.csv>) | 27364 | 25 | `86dd9992f6458c040b8ad63afcbb5ac3ebc6f6523b0578acdc9ad68d10705a81` |
| [intersection_pilot_human_review_v3.csv](<data/processed/unit62b_intersection_candidates/intersection_pilot_human_review_v3.csv>) | 24 | 15 | `a9c7cb34b8385eaf3a770672db2a778bc6e167f51be72bd5ec085d4f9bfbc7f4` |
| [junction_node_village_allocations.csv](<data/processed/unit62b_intersection_candidates/junction_node_village_allocations.csv>) | 54728 | 5 | `69c66976a2fd2b9b2362764fe4a24ff21e1c21c09f87ed312bfde91576d0378d` |
| [regional_node_assignment_ledger.csv](<data/processed/unit62b_intersection_candidates/regional_node_assignment_ledger.csv>) | 55285 | 6 | `80260da6dd12770ed406f81f4f3f31c911102c6b5c4a117737a15c2acdf6706b` |
| [pilot_intersection_features.csv](<data/processed/unit62b_intersection_pilot/pilot_intersection_features.csv>) | 24 | 24 | `5d58199ef1912859f395ace5cd932fbae1ce243fadc5de8de8c5e68c4a96383f` |
| [pilot_topological_junction_nodes.csv](<data/processed/unit62b_intersection_pilot/pilot_topological_junction_nodes.csv>) | 1589 | 21 | `4668b530eccd860588e313eea666291933a2942373e2ca7740d409d1ea855ae2` |
| [road_length_compatibility.csv](<data/processed/unit62b_intersection_pilot/road_length_compatibility.csv>) | 456 | 16 | `70dbf91270ac462ec399f6f6e336f2dda86a90ea3c326c0781473e72ce78cb17` |
| [taipei_daily_city_sufficient_statistics.csv](<data/processed/unit65b_inference/taipei_daily_city_sufficient_statistics.csv>) | 731 | 19 | `7b98c0907c4d457c45e6866ccfdd9057b07aad799be7a4fa51365cb9018bd6e6` |
| [taipei_daily_village_sufficient_statistics.csv](<data/processed/unit65b_inference/taipei_daily_village_sufficient_statistics.csv>) | 333336 | 18 | `c975716c6c291993e614d4e4c8023b5520d726d3d33431fa7d639fa44e0e9ee0` |
| [urban_zoning_crosswalk.csv](<data/processed/urban_zoning_crosswalk.csv>) | 296 | 12 | `4326d92d1567167ca67c13dc1c083426bf6d4d789b88ed5da1feec422306383f` |
| [urban_zoning_crosswalk_v2.csv](<data/processed/urban_zoning_crosswalk_v2.csv>) | 296 | 21 | `3af29de364a10cd135252b9851ce6bbb74586ab47d5c5d68ade036e4a2960583` |
| [village_crosswalk.csv](<data/processed/village_crosswalk.csv>) | 456 | 11 | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |

### 非CSV分析資料

| 檔案 | 實讀結構或角色 |
| --- | --- |
| [temporal_score_inputs.npz](<data/processed/chapter7_case_temporal_inference/temporal_score_inputs.npz>) | X:(456, 19); ids:(456,); counts:(4, 731, 456); theta:(3, 19); mu:(3, 456); H:(3, 19, 19); h:(3, 731, 19); score:(3, 731, 19); adjusted_score:(3, 731, 19); calendar:(731, 10); calendar_Q:(731, 10); inf |
| [case_fixed_boundaries.gpkg](<data/processed/chapter7_case_temporal_inference/case_fixed_boundaries.gpkg>) | case_fixed_boundaries:4 |
| [case_historical_roads.gpkg](<data/processed/chapter7_case_temporal_inference/case_historical_roads.gpkg>) | case_historical_roads:276 |

## 附錄D：127份Notebook索引與保存輸出

本次只解析JSON、未啟動kernel。PNG是輸出區塊計數，不表示不重複圖數；error0不證實全部內容正確。

| Notebook | code cells | PNG | saved errors |
| --- | ---: | ---: | ---: |
| [prepare_chapter6_topology_supplementary_layer.ipynb](<data/code/prepare_chapter6_topology_supplementary_layer.ipynb>) | 4 | 0 | 0 |
| [prepare_chapter7_case_temporal_inference_datasets.ipynb](<data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb>) | 4 | 0 | 0 |
| [prepare_chapter7_focused_analysis.ipynb](<data/code/prepare_chapter7_focused_analysis.ipynb>) | 6 | 0 | 0 |
| [prepare_chapter7_temporal_joint_datasets.ipynb](<data/code/prepare_chapter7_temporal_joint_datasets.ipynb>) | 6 | 0 | 0 |
| [prepare_descriptive_statistics.ipynb](<data/code/prepare_descriptive_statistics.ipynb>) | 6 | 0 | 0 |
| [prepare_nighttime_clustering_data.ipynb](<data/code/prepare_nighttime_clustering_data.ipynb>) | 9 | 0 | 0 |
| [prepare_taipei_association_datasets.ipynb](<data/code/prepare_taipei_association_datasets.ipynb>) | 4 | 0 | 0 |
| [prepare_taipei_crashes_2024_2025.ipynb](<data/code/prepare_taipei_crashes_2024_2025.ipynb>) | 8 | 0 | 0 |
| [prepare_taipei_dataset_a_and_c.ipynb](<data/code/prepare_taipei_dataset_a_and_c.ipynb>) | 10 | 4 | 0 |
| [prepare_taipei_dataset_b1.ipynb](<data/code/prepare_taipei_dataset_b1.ipynb>) | 10 | 3 | 0 |
| [prepare_taipei_dataset_b2.ipynb](<data/code/prepare_taipei_dataset_b2.ipynb>) | 12 | 5 | 0 |
| [prepare_taipei_dataset_b3.ipynb](<data/code/prepare_taipei_dataset_b3.ipynb>) | 14 | 6 | 0 |
| [prepare_taipei_final_analytical_datasets.ipynb](<data/code/prepare_taipei_final_analytical_datasets.ipynb>) | 12 | 1 | 0 |
| [prepare_taipei_village_base_and_crash_spatial_assignment.ipynb](<data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb>) | 10 | 4 | 0 |
| [prepare_unit57_candidate_features.ipynb](<data/code/prepare_unit57_candidate_features.ipynb>) | 6 | 0 | 0 |
| [prepare_unit62a_road_candidate_pilot.ipynb](<data/code/prepare_unit62a_road_candidate_pilot.ipynb>) | 4 | 0 | 0 |
| [prepare_unit62b_city_candidates.ipynb](<data/code/prepare_unit62b_city_candidates.ipynb>) | 4 | 0 | 0 |
| [prepare_unit62b_continuation_qa.ipynb](<data/code/prepare_unit62b_continuation_qa.ipynb>) | 4 | 0 | 0 |
| [prepare_unit62b_osm_topology_intersections.ipynb](<data/code/prepare_unit62b_osm_topology_intersections.ipynb>) | 6 | 0 | 0 |
| [prepare_unit65b_daily_sufficient_statistics.ipynb](<data/code/prepare_unit65b_daily_sufficient_statistics.ipynb>) | 3 | 0 | 0 |
| [taipei_2024_2025_crash_validation.ipynb](<data/code/taipei_2024_2025_crash_validation.ipynb>) | 11 | 0 | 0 |
| [taipei_data_integration_readiness.ipynb](<data/code/taipei_data_integration_readiness.ipynb>) | 15 | 6 | 0 |
| [taipei_population_validation.ipynb](<data/code/taipei_population_validation.ipynb>) | 8 | 0 | 0 |
| [taipei_supplementary_accident_boundary_validation.ipynb](<data/code/taipei_supplementary_accident_boundary_validation.ipynb>) | 11 | 2 | 0 |
| [taipei_transportation_infrastructure_validation.ipynb](<data/code/taipei_transportation_infrastructure_validation.ipynb>) | 8 | 3 | 0 |
| [taipei_urban_planning_crs_validation.ipynb](<data/code/taipei_urban_planning_crs_validation.ipynb>) | 11 | 4 | 0 |
| [taipei_urban_planning_geometry_validation.ipynb](<data/code/taipei_urban_planning_geometry_validation.ipynb>) | 12 | 6 | 0 |
| [taipei_village_boundary_validation.ipynb](<data/code/taipei_village_boundary_validation.ipynb>) | 11 | 7 | 0 |
| [taipei_association_annual_documentation.ipynb](<data/processed/association/taipei_association_annual_documentation.ipynb>) | 6 | 0 | 0 |
| [taipei_association_pooled_documentation.ipynb](<data/processed/association/taipei_association_pooled_documentation.ipynb>) | 7 | 0 | 0 |
| [taipei_topology_supplementary_layer_documentation.ipynb](<data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb>) | 4 | 0 | 0 |
| [chapter7_case_temporal_inference_documentation.ipynb](<data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb>) | 5 | 0 | 0 |
| [chapter7_focused_analysis_documentation.ipynb](<data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb>) | 4 | 0 | 0 |
| [chapter7_temporal_joint_documentation.ipynb](<data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb>) | 4 | 0 | 0 |
| [taipei_2025_descriptive_documentation.ipynb](<data/processed/taipei_2025_descriptive_documentation.ipynb>) | 15 | 0 | 0 |
| [taipei_2025_nighttime_clustering_documentation.ipynb](<data/processed/taipei_2025_nighttime_clustering_documentation.ipynb>) | 6 | 0 | 0 |
| [taipei_crash_spatial_assignment_2024_2025_documentation.ipynb](<data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_crashes_2024_2025_standardized_documentation.ipynb](<data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb>) | 7 | 0 | 0 |
| [taipei_dataset_a_annual_documentation.ipynb](<data/processed/taipei_dataset_a_annual_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_a_pooled_documentation.ipynb](<data/processed/taipei_dataset_a_pooled_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_b1_annual_documentation.ipynb](<data/processed/taipei_dataset_b1_annual_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_b1_pooled_documentation.ipynb](<data/processed/taipei_dataset_b1_pooled_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_b2_documentation.ipynb](<data/processed/taipei_dataset_b2_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_b3_documentation.ipynb](<data/processed/taipei_dataset_b3_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_c_annual_documentation.ipynb](<data/processed/taipei_dataset_c_annual_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_dataset_c_pooled_documentation.ipynb](<data/processed/taipei_dataset_c_pooled_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_feature_registry_documentation.ipynb](<data/processed/taipei_feature_registry_documentation.ipynb>) | 6 | 0 | 0 |
| [taipei_final_analytical_annual_documentation.ipynb](<data/processed/taipei_final_analytical_annual_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_final_analytical_pooled_documentation.ipynb](<data/processed/taipei_final_analytical_pooled_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_village_base_documentation.ipynb](<data/processed/taipei_village_base_documentation.ipynb>) | 8 | 0 | 0 |
| [unit57_calendar_observation_summary_documentation.ipynb](<data/processed/unit57_calendar_observation_summary_documentation.ipynb>) | 6 | 0 | 0 |
| [unit57_village_feature_counts_documentation.ipynb](<data/processed/unit57_village_feature_counts_documentation.ipynb>) | 6 | 0 | 0 |
| [unit62a_candidate_pilot_documentation.ipynb](<data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb>) | 5 | 0 | 0 |
| [unit62b_continuation_qa_documentation.ipynb](<data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb>) | 5 | 0 | 0 |
| [candidate_taipei_village_junction_documentation.ipynb](<data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb>) | 5 | 0 | 0 |
| [unit62b_intersection_pilot_documentation.ipynb](<data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb>) | 6 | 0 | 0 |
| [taipei_daily_sufficient_statistics_documentation.ipynb](<data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb>) | 3 | 0 | 0 |
| [urban_zoning_crosswalk_documentation.ipynb](<data/processed/urban_zoning_crosswalk_documentation.ipynb>) | 5 | 0 | 0 |
| [urban_zoning_crosswalk_v2_documentation.ipynb](<data/processed/urban_zoning_crosswalk_v2_documentation.ipynb>) | 8 | 0 | 0 |
| [village_crosswalk_documentation.ipynb](<data/processed/village_crosswalk_documentation.ipynb>) | 5 | 0 | 0 |
| [taipei_2024_2025_crashes_raw_documentation.ipynb](<data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb>) | 9 | 0 | 0 |
| [taipei_population_age_raw_documentation.ipynb](<data/raw/taipei_population_age_raw_documentation.ipynb>) | 8 | 0 | 0 |
| [taipei_urban_planning_raw_documentation.ipynb](<data/raw/taipei_urban_planning_raw_documentation.ipynb>) | 7 | 0 | 0 |
| [taipei_village_boundaries_raw_documentation.ipynb](<data/raw/taipei_village_boundaries_raw_documentation.ipynb>) | 7 | 0 | 0 |
| [unit13_official_code_evidence_documentation.ipynb](<data/raw/unit13_official_code_evidence_documentation.ipynb>) | 4 | 0 | 0 |
| [unit14_urban_planning_evidence_documentation.ipynb](<data/raw/unit14_urban_planning_evidence_documentation.ipynb>) | 4 | 0 | 0 |
| [unit15_zoning_classification_evidence_documentation.ipynb](<data/raw/unit15_zoning_classification_evidence_documentation.ipynb>) | 4 | 0 | 0 |
| [unit17_accident_points_raw_documentation.ipynb](<data/raw/unit17_accident_points_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_crossings_raw_documentation.ipynb](<data/raw/unit17_crossings_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_historical_boundaries_raw_documentation.ipynb](<data/raw/unit17_historical_boundaries_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_mrt_raw_documentation.ipynb](<data/raw/unit17_mrt_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_national_accidents_raw_documentation.ipynb](<data/raw/unit17_national_accidents_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_osm_raw_documentation.ipynb](<data/raw/unit17_osm_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_road_width_raw_documentation.ipynb](<data/raw/unit17_road_width_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_sidewalk_raw_documentation.ipynb](<data/raw/unit17_sidewalk_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_signals_raw_documentation.ipynb](<data/raw/unit17_signals_raw_documentation.ipynb>) | 6 | 0 | 0 |
| [unit17_supplementary_source_evidence_documentation.ipynb](<data/raw/unit17_supplementary_source_evidence_documentation.ipynb>) | 5 | 0 | 0 |
| [unit17_supplementary_source_evidence_manifest_documentation.ipynb](<data/raw/unit17_supplementary_source_evidence_manifest_documentation.ipynb>) | 5 | 0 | 0 |
| [敘述性統計.ipynb](<data/raw/敘述性統計.ipynb>) | 4 | 0 | 0 |
| [nighttime_no_month_midterm.ipynb](<finding/nighttime_no_month_midterm.ipynb>) | 9 | 17 | 0 |
| [taipei_accident_burden_comparison.ipynb](<finding/taipei_accident_burden_comparison.ipynb>) | 30 | 12 | 0 |
| [taipei_accident_burden_conditional_association.ipynb](<finding/taipei_accident_burden_conditional_association.ipynb>) | 16 | 10 | 0 |
| [taipei_accident_composition_conditional_association.ipynb](<finding/taipei_accident_composition_conditional_association.ipynb>) | 21 | 13 | 0 |
| [taipei_analytical_dataset_audit.ipynb](<finding/taipei_analytical_dataset_audit.ipynb>) | 19 | 7 | 0 |
| [taipei_association_research_design_method_validation.ipynb](<finding/taipei_association_research_design_method_validation.ipynb>) | 30 | 20 | 0 |
| [taipei_cluster_profiling_interpretation.ipynb](<finding/taipei_cluster_profiling_interpretation.ipynb>) | 6 | 14 | 0 |
| [taipei_cluster_stability_algorithm_comparison.ipynb](<finding/taipei_cluster_stability_algorithm_comparison.ipynb>) | 7 | 11 | 0 |
| [taipei_clustering_design_reassessment.ipynb](<finding/taipei_clustering_design_reassessment.ipynb>) | 36 | 24 | 0 |
| [taipei_clustering_model_design_baseline.ipynb](<finding/taipei_clustering_model_design_baseline.ipynb>) | 6 | 6 | 0 |
| [taipei_correlation_exploratory_association.ipynb](<finding/taipei_correlation_exploratory_association.ipynb>) | 30 | 25 | 0 |
| [taipei_cross_year_temporal_stability.ipynb](<finding/taipei_cross_year_temporal_stability.ipynb>) | 8 | 19 | 0 |
| [taipei_eda_synthesis_and_clustering_readiness.ipynb](<finding/taipei_eda_synthesis_and_clustering_readiness.ipynb>) | 6 | 8 | 0 |
| [taipei_external_comparison_design_explainability.ipynb](<finding/taipei_external_comparison_design_explainability.ipynb>) | 8 | 11 | 0 |
| [taipei_external_comparison_robustness.ipynb](<finding/taipei_external_comparison_robustness.ipynb>) | 40 | 16 | 0 |
| [taipei_external_profiles_research_findings.ipynb](<finding/taipei_external_profiles_research_findings.ipynb>) | 37 | 16 | 0 |
| [taipei_feature_dependence_analysis.ipynb](<finding/taipei_feature_dependence_analysis.ipynb>) | 13 | 10 | 0 |
| [taipei_final_cluster_selection_delivery.ipynb](<finding/taipei_final_cluster_selection_delivery.ipynb>) | 8 | 11 | 0 |
| [taipei_final_temporal_inference_qualification.ipynb](<finding/taipei_final_temporal_inference_qualification.ipynb>) | 27 | 12 | 0 |
| [taipei_focused_road_network_research_design.ipynb](<finding/taipei_focused_road_network_research_design.ipynb>) | 19 | 7 | 0 |
| [taipei_gmm_probabilistic_clustering.ipynb](<finding/taipei_gmm_probabilistic_clustering.ipynb>) | 10 | 20 | 0 |
| [taipei_historical_osm_topology_intersection_construction.ipynb](<finding/taipei_historical_osm_topology_intersection_construction.ipynb>) | 47 | 19 | 0 |
| [taipei_historical_osm_topology_intersection_continuation.ipynb](<finding/taipei_historical_osm_topology_intersection_continuation.ipynb>) | 27 | 8 | 0 |
| [taipei_historical_osm_topology_intersection_full_city.ipynb](<finding/taipei_historical_osm_topology_intersection_full_city.ipynb>) | 42 | 14 | 0 |
| [taipei_intersection_nonintersection_accident_burden.ipynb](<finding/taipei_intersection_nonintersection_accident_burden.ipynb>) | 23 | 9 | 0 |
| [taipei_joint_spatiotemporal_accident_burden.ipynb](<finding/taipei_joint_spatiotemporal_accident_burden.ipynb>) | 27 | 11 | 0 |
| [taipei_k_selection_cluster_validation.ipynb](<finding/taipei_k_selection_cluster_validation.ipynb>) | 6 | 10 | 0 |
| [taipei_land_use_data_enhancement_feasibility.ipynb](<finding/taipei_land_use_data_enhancement_feasibility.ipynb>) | 26 | 18 | 0 |
| [taipei_land_use_transportation_facilities_comparison.ipynb](<finding/taipei_land_use_transportation_facilities_comparison.ipynb>) | 10 | 18 | 0 |
| [taipei_low_count_proportion_estimation.ipynb](<finding/taipei_low_count_proportion_estimation.ipynb>) | 7 | 14 | 0 |
| [taipei_population_road_network_comparison.ipynb](<finding/taipei_population_road_network_comparison.ipynb>) | 9 | 16 | 0 |
| [taipei_ppml_numerical_remediation_final_qualification.ipynb](<finding/taipei_ppml_numerical_remediation_final_qualification.ipynb>) | 47 | 16 | 0 |
| [taipei_preprocessing_candidate_selection.ipynb](<finding/taipei_preprocessing_candidate_selection.ipynb>) | 7 | 11 | 0 |
| [taipei_preprocessing_spatial_sensitivity.ipynb](<finding/taipei_preprocessing_spatial_sensitivity.ipynb>) | 9 | 17 | 0 |
| [taipei_research_framework_transition_pre_association_audit.ipynb](<finding/taipei_research_framework_transition_pre_association_audit.ipynb>) | 31 | 18 | 0 |
| [taipei_road_network_geographic_case_studies.ipynb](<finding/taipei_road_network_geographic_case_studies.ipynb>) | 20 | 10 | 0 |
| [taipei_road_network_structure_accident_burden.ipynb](<finding/taipei_road_network_structure_accident_burden.ipynb>) | 17 | 6 | 0 |
| [taipei_road_network_traffic_exposure_feasibility.ipynb](<finding/taipei_road_network_traffic_exposure_feasibility.ipynb>) | 47 | 13 | 0 |
| [taipei_spatial_heterogeneity_analysis.ipynb](<finding/taipei_spatial_heterogeneity_analysis.ipynb>) | 8 | 23 | 0 |
| [taipei_spatial_inference_robustness_analysis.ipynb](<finding/taipei_spatial_inference_robustness_analysis.ipynb>) | 37 | 17 | 0 |
| [taipei_statistical_inference_qualification.ipynb](<finding/taipei_statistical_inference_qualification.ipynb>) | 32 | 16 | 0 |
| [taipei_temporal_accident_burden.ipynb](<finding/taipei_temporal_accident_burden.ipynb>) | 20 | 7 | 0 |
| [taipei_univariate_distribution_analysis.ipynb](<finding/taipei_univariate_distribution_analysis.ipynb>) | 12 | 14 | 0 |
| [taipei_village_accident_count_heatmap.ipynb](<finding/taipei_village_accident_count_heatmap.ipynb>) | 7 | 1 | 0 |
| [taipei_village_spatial_heterogeneity_finding.ipynb](<finding/taipei_village_spatial_heterogeneity_finding.ipynb>) | 2 | 2 | 0 |
| [夜間事故PCA與分群比較.ipynb](<finding/夜間事故PCA與分群比較.ipynb>) | 7 | 3 | 0 |
| [夜間事故五群profile與照明比較.ipynb](<finding/夜間事故五群profile與照明比較.ipynb>) | 9 | 3 | 0 |
| [敘述性統計.ipynb](<finding/敘述性統計.ipynb>) | 22 | 0 | 0 |

## 附錄E：全部Python程式索引

以AST靜態讀取模組docstring與前八個頂層函式／class名，未import生產module。完整呼叫結構以連結source為準；沒有docstring的程式保留「未提供」，不据名稱假造內容。

| 程式 | 模組自述（節錄） | 主要入口／class（前8） |
| --- | --- | --- |
| [chapter7_batch1_preparation.py](<data/code/chapter7_batch1_preparation.py>) | P02–P04: isolated fixed-road and original S0 location-count preparation. | load, save_data, matrix, prepare, support |
| [chapter7_batch2_preparation.py](<data/code/chapter7_batch2_preparation.py>) | Exact original calendar/T5/location sufficient statistics, isolated new version. | load, matrix, save, prepare, diagnostics |
| [chapter7_batch3_cases.py](<data/code/chapter7_batch3_cases.py>) | After X-only freeze, extract existing legal geography and case outcomes; never fit. | run |
| [generate_pca_no_month_figure.py](<data/code/generate_pca_no_month_figure.py>) | Generate the slide-ready PCA figure for the no-month clustering specification. | find_root |
| [unit17_validation_support.py](<data/code/unit17_validation_support.py>) | Unit 1.7 reproducible, memory-only diagnostics. No formal dataset writers. | sha, safe_text, show, Context |
| [unit22_spatial_support.py](<data/code/unit22_spatial_support.py>) | Unit 2.2: version-bound GIS processing and independent saved-file checks. | sha, show, load_csv, same_optional, kind_of_change, typed_frame, Context, validate_saved_pair |
| [unit23_feature_support.py](<data/code/unit23_feature_support.py>) | Unit 2.3 feature engineering from version-bound Unit 2.1/2.2 tables only. | sha, show, read_csv, divide, count_true, common_keys, input_tables, membership |
| [unit24_population_support.py](<data/code/unit24_population_support.py>) | Unit 2.4: registered-population processing, with no accident engineering/GIS. | sha, show, read_csv, verify, source_data, reconcile, aggregate_counts, derive_features |
| [unit25_zoning_support.py](<data/code/unit25_zoning_support.py>) | Unit2.5 B2: fixed-snapshot zoning, Scheme B, explicit uncertainty. | sha, show, verify, read_csv, parts, poly, Context, sha_bytes |
| [unit26_transportation_support.py](<data/code/unit26_transportation_support.py>) | Unit2.6: fixed-village transportation snapshots; no exposure/causal claims. | verify, geometry_digest, components, union_parts, clipped_measure, point_assign, Context, build_dataset |
| [unit27_integration_support.py](<data/code/unit27_integration_support.py>) | Unit2.7: version-bound saved-table integration; no raw processing/GIS/model. | verify, path, key, same, encoded, jbytes, details, Context |
| [unit53a_land_use_audit_support.py](<data/code/unit53a_land_use_audit_support.py>) | Unit5.3A isolated original-B2 geometry audit, not a replacement dataset. | save, read, geom_save, geom_read, attributes, atomic_attribution, reconstruct |
| [unit53a_land_use_candidate_pilot.py](<data/code/unit53a_land_use_candidate_pilot.py>) | Isolated, bounded candidate pilot. Never writes formal B2 or source geometry. | candidate_geometries, run |
| [unit57_calendar_summary.py](<data/code/unit57_calendar_summary.py>) | Aggregate calendar vs observed-date metadata; event intermediate stays local. | run |
| [unit57_feature_preparation.py](<data/code/unit57_feature_preparation.py>) | Independent new U57 features from saved first-party S0 assignments; no GIS. | rc, csv, flag, timebin, subset_counts, aggregate, run, freeze_candidates |
| [unit58_association_preparation.py](<data/code/unit58_association_preparation.py>) | Identity joins of frozen, existing S0 measurements; never modifies a source. | csv, metadata_family, prepare, inventory |
| [unit58_metadata_enrichment.py](<data/code/unit58_metadata_enrichment.py>) | Complete field-level provenance; changes metadata only, never data values. | run |
| [unit62a_fetch_public_evidence.py](<data/code/unit62a_fetch_public_evidence.py>) | One-off bounded public document probes, no credentials or history downloads. | main, survey_probes, station_probes |
| [unit62a_road_pilot.py](<data/code/unit62a_road_pilot.py>) | Limited geometry-only pilot. Never claim OSM node connectivity from SHP. | csv, environment, boundaries, audit, freeze, physical_graph, consolidate, synthetic |
| [unit62a_traffic_assessment.py](<data/code/unit62a_traffic_assessment.py>) | Official evidence assessment and isolated current equipment coverage, no rates. | parse_evidence, assessment |
| [unit62b_acquire_pbf.py](<data/code/unit62b_acquire_pbf.py>) | Only the student-specified historical PBF; max400MB, two resumable attempts. | main |
| [unit62b_city_candidates.py](<data/code/unit62b_city_candidates.py>) | Construct only four frozen candidate specs from accepted immutable topology cache. | run |
| [unit62b_continuation_qa.py](<data/code/unit62b_continuation_qa.py>) | Only8 supplemental QA cases, reusing verified phase1 PBF-extracted caches. | csv, run |
| [unit62b_parse_pbf.py](<data/code/unit62b_parse_pbf.py>) | Run ONLY with isolated Pyosmium. Stream complete ways into explicit cached JSONL. | main |
| [unit62b_raw_verify.py](<data/code/unit62b_raw_verify.py>) | Independent Pyosmium scan: no production graph helper or cached parser called. | main |
| [unit62b_synthetic.py](<data/code/unit62b_synthetic.py>) | Independent artificial fixtures for new original-ID topology rules. | fixture, qualified_groups, run |
| [unit62b_topology.py](<data/code/unit62b_topology.py>) | Historical OSM topology/pilot processing. Never reads accident outcomes. | csv, line_union, load, signature, graph, simplify, assignment, lengths |
| [unit65b_temporal_independent.py](<data/code/unit65b_temporal_independent.py>) | Independent source-record Counter audit of saved daily cells. No preparation replay. | main |
| [unit65b_temporal_preparation.py](<data/code/unit65b_temporal_preparation.py>) | Existing source S0 events -> isolated date-village sufficient statistics. | prepare |
| [validate_taipei_analysis_ready.py](<data/code/validate_taipei_analysis_ready.py>) | Analysis-only validation of five frozen Final artifacts; no upstream processing. | require, sha, project_root, read_csv, check_fraction, validate |
| [validate_taipei_association_ready.py](<data/code/validate_taipei_association_ready.py>) | Independent Unit5.8 Mode A validation. Does not call preparation/analysis helpers. | j, h, readcsv, num, eq, require, ratio, keys |
| [validate_urban_crash_environment.py](<data/code/validate_urban_crash_environment.py>) | Unit 0.4 environment checks; synthetic tests and read-only raw smoke reads. | import_libpysal_with_local_example_cache, sha256, check, package_check, data_check, synthetic_gis_check, machine_learning_check, statistics_check |
| [__init__.py](<finding/association_methods/__init__.py>) | Pure numerical method helpers. Import never reads data or fits any model. |  |
| [association_marginal_effects.py](<finding/association_methods/association_marginal_effects.py>) | Explicit AME averaging weights and analytical Delta-method derivatives. | averaging, response_ame, composition_ame, delta, wald |
| [association_multiple_testing.py](<finding/association_methods/association_multiple_testing.py>) | Holm fixed-family correction, retaining unavailable test positions. | holm |
| [count_association_methods.py](<finding/association_methods/count_association_methods.py>) | Count model adapters; NB2 keeps alpha in full score/Hessian parameter vector. | fit_ppml, fit_nb2 |
| [fractional_response_methods.py](<finding/association_methods/fractional_response_methods.py>) | OLS, fractional logit and PPML sum-score estimating equations. | design, positive_log, valid_y_w, components, diagnostics, fit_response, grouped_input |
| [multivariate_fractional_methods.py](<finding/association_methods/multivariate_fractional_methods.py>) | Equal-row or denominator-weighted multivariate fractional logit QMLE. | inputs, coefficients, predict, components, fit_composition, grouped_composition |
| [ppml_numerical_remediation.py](<finding/association_methods/ppml_numerical_remediation.py>) | Version 1.0: fixed analytical damped Newton for the unchanged PPML objective. | evaluate, stable_improvement, fit |
| [spatial_score_covariance.py](<finding/association_methods/spatial_score_covariance.py>) | Sum-score sandwich; coordinates in explicit units. No outcome loading. | kernel, covariance_diagnostics, sandwich, require_inference |
| [unit65b_synthetic_inference.py](<finding/association_methods/unit65b_synthetic_inference.py>) | Synthetic-only fixed-design estimator and projected sandwich, version1. | components, local_loss_difference, fit_synthetic, generate, effects, wilson |
| [chapter6_batch_control.py](<finding/chapter6_batch_control.py>) | Unit 6.3–6.5: fixed registry, append-only attempts, immutable input bindings. | sha, clean, write, read, now, git, protocol, primary_ids |
| [chapter6_batch_count_provenance.py](<finding/chapter6_batch_count_provenance.py>) | Clarify count working-weight placeholders versus actual offset denominators. | run |
| [chapter6_batch_data.py](<finding/chapter6_batch_data.py>) | Exact existing-data readers and model-specific eligibility; no GIS/source work. | csv, prepare, inputs, specs, model_data |
| [chapter6_batch_data_documents.py](<finding/chapter6_batch_data_documents.py>) | Generate documentation of the independent, already saved topology layer. Fit0. | build |
| [chapter6_batch_delivery.py](<finding/chapter6_batch_delivery.py>) | Tables, figures and review notebooks from saved fits only; no optimizer calls. | asset, savefig, heat, dot, stage_tables, profiles, figures63, figures64 |
| [chapter6_batch_final_verify.py](<finding/chapter6_batch_final_verify.py>) | Independent inference arithmetic, ledger/source invariants and refusal fixtures. | error, audit |
| [chapter6_batch_finalize.py](<finding/chapter6_batch_finalize.py>) | Final honest acceptance, minimal PROJECT update, B27 seal and STOP. | acceptance, project_update, finalize |
| [chapter6_batch_inference.py](<finding/chapter6_batch_inference.py>) | Exactly63 covariance operations,44 residual diagnostics,fixed11 Holm family. | spatial_source, covariance, moran, tests, propagate_saved_AME_covariances |
| [chapter6_batch_integrate.py](<finding/chapter6_batch_integrate.py>) | Versioned final interpretation and required sixteen tables; no estimation. | fmt, md, effects, val, collect, stage_history, required_tables, report_and_notebook_text |
| [chapter6_batch_models.py](<finding/chapter6_batch_models.py>) | Single-attempt fixed-registry estimation and fully saved score/Hessian states. | normalized, model_path, load_model, save_fit, synthetic, effects, run_model, run_unit |
| [chapter6_batch_pause_audit.py](<finding/chapter6_batch_pause_audit.py>) | Seal a truthful recoverable pause. No fitting and no Git mutation. | audit |
| [chapter6_batch_precision_audit.py](<finding/chapter6_batch_precision_audit.py>) | Nonfit audit of cancellation in finite differences of a large weighted objective. | audit |
| [chapter6_batch_review_notebooks.py](<finding/chapter6_batch_review_notebooks.py>) | Clean-kernel review of explicitly named saved-result notebooks. No model calls. |  |
| [chapter6_batch_robustness_delivery.py](<finding/chapter6_batch_robustness_delivery.py>) | Sensitivity comparisons and Unit65 figures. Saved models only, no fits. | classify, tables, figures, run |
| [chapter6_batch_verify.py](<finding/chapter6_batch_verify.py>) | Independent saved-state/source numerical validation. Never calls fit/helpers. | err, verify |
| [chapter6_batch_visual_finish.py](<finding/chapter6_batch_visual_finish.py>) | Final typography refresh and contact-sheet visual QA, saved results only. | run |
| [chapter7_batch1_analysis.py](<finding/chapter7_batch1_analysis.py>) | Saved-array descriptive comparisons; no model fitting or inferential covariance. | effects, summary, compare, supported_standardization, residuals, burden_main, location_main, robustness |
| [chapter7_batch1_control.py](<finding/chapter7_batch1_control.py>) | Isolated Chapter7 Batch1 control; no implicit model fitting or old-state writes. | csv, checkpoint, effective, preflight |
| [chapter7_batch1_delivery.py](<finding/chapter7_batch1_delivery.py>) | Chapter7 Batch1 scientific figures, documented saved-output notebooks and reports. | table, figure_folder, save, figures, compact_tables, decisions, future, md_table |
| [chapter7_batch1_finalize.py](<finding/chapter7_batch1_finalize.py>) | Read-only notebook review and explicit current-batch delivery seal. | future_payloads, review, criteria, finalize |
| [chapter7_batch1_models.py](<finding/chapter7_batch1_models.py>) | P05–P12 frozen point-estimation batch. No covariance, tests or resampling. | inputs, freeze, resolve, selected, init, reserve, ledger_finish, validate |
| [chapter7_batch1_notebooks.py](<finding/chapter7_batch1_notebooks.py>) | Template-conforming five notebooks. All are saved-output review, never fit. | code, md, emit, data_cells, result_cell, main_notebooks, documentation, project |
| [chapter7_batch1_verify.py](<finding/chapter7_batch1_verify.py>) | Independent saved-array/source arithmetic, protection and budget validation. | verify |
| [chapter7_batch2_analysis.py](<finding/chapter7_batch2_analysis.py>) | Saved-block effects, full composition derivatives and cross-level bridges; no fitting. | blocks, summary, effects, composition, temporal, relative, support, crosslevels |
| [chapter7_batch2_control.py](<finding/chapter7_batch2_control.py>) | Isolated Batch2 authorization, exact predecessor protection and no-fit review. | csv, ck, old, preflight, previous_review |
| [chapter7_batch2_delivery.py](<finding/chapter7_batch2_delivery.py>) | Scientific plots and research interpretation from saved Batch2 outputs only. | folder, save, heat, figures, evidence_and_handoff, project, mdtable, reports |
| [chapter7_batch2_finalize.py](<finding/chapter7_batch2_finalize.py>) | Clean saved-output review, truthful45 criteria and final delivery seal. | review, criteria, seal |
| [chapter7_batch2_models.py](<finding/chapter7_batch2_models.py>) | Six frozen fully interacted PPML specifications, estimated as47 independent blocks. | data, freeze, binding, reserve, finish, path, resolve, validate |
| [chapter7_batch2_notebooks.py](<finding/chapter7_batch2_notebooks.py>) | Four template-conforming ModeA notebooks; actual model construction lives in frozen scripts. | md, code, emit, datasets, table, build, docs |
| [chapter7_batch2_verify.py](<finding/chapter7_batch2_verify.py>) | Independent source Counter, calendar and saved-array/derivative validation, no production helpers. | verify |
| [chapter7_batch3_case_figures.py](<finding/chapter7_batch3_case_figures.py>) | Saved-case geographic visualizations; common scales, no new accident-node matching. | run |
| [chapter7_batch3_control.py](<finding/chapter7_batch3_control.py>) | Batch3 authorization, immutable predecessor audit and outcome-blind selection. | save, csv, ck, preflight, select |
| [chapter7_batch3_delivery.py](<finding/chapter7_batch3_delivery.py>) | Observed/synthetic figures, A–L report and four saved-output notebooks. | table, figures, reports, notebooks |
| [chapter7_batch3_evidence.py](<finding/chapter7_batch3_evidence.py>) | Paired saved-model contrasts and bounded final evidence handoff, no refits. | existing |
| [chapter7_batch3_finalize.py](<finding/chapter7_batch3_finalize.py>) | Four clean saved-output notebook reviews; honest50-matrix and final immutable seal. | asset_copy, review, criteria, seal |
| [chapter7_batch3_parameter_review.py](<finding/chapter7_batch3_parameter_review.py>) | Parameter-wide descriptive supplement from saved120 artificial roots; no refitting. | review |
| [chapter7_batch3_qualification.py](<finding/chapter7_batch3_qualification.py>) | Qualification and final limited research interpretation, never computes real draws without gates. | qualify, handoff |
| [chapter7_batch3_simulation.py](<finding/chapter7_batch3_simulation.py>) | Single frozen temporal multiplier qualification; all artificial optimizers charged. | resources, charged, ar, generate, examine, small, montecarlo, summarize |
| [chapter7_batch3_temporal.py](<finding/chapter7_batch3_temporal.py>) | Fixed-design temporal score preparation and pre-simulation method contract. | calendar, residualize, multipliers, contrasts, influences, prepare |
| [chapter7_batch3_verify.py](<finding/chapter7_batch3_verify.py>) | Independent saved-array/count/selection/method verification. No optimizer imports or calls. | check, verify |
| [finalize_unit57_delivery.py](<finding/finalize_unit57_delivery.py>) | Preserve previous work, update authorized context and freeze U57 delivery. | context, audit, manifest |
| [finalize_unit58_delivery.py](<finding/finalize_unit58_delivery.py>) | Final local delivery; stops at human handoff, never executes Chapter6. | table, final_checks, handoff, project_update, acceptance, answers, report, manifest |
| [finalize_unit61.py](<finding/finalize_unit61.py>) | Final Unit6.1 integrity / scope audit, minimal PROJECT amendment and STOP handoff. | project, audit, acceptance, handoff, reproducibility, freeze, manifest, main |
| [finalize_unit62.py](<finding/finalize_unit62.py>) | Finalize Unit6.2 saved-file delivery and human-review STOP boundary. | context, handoff, finalaudit, acceptance, manifest, main |
| [finalize_unit62a.py](<finding/finalize_unit62a.py>) | Finalize authorized Unit6.2A local handoff, no analysis reruns or Git writes. | acceptance, update_project, final_audit, main |
| [finalize_unit62b.py](<finding/finalize_unit62b.py>) | Scoped PROJECT update, truthful gated report and content-addressed delivery. | mdtable, project_update, acceptance, report, checkpoints_and_manifest, main, delivery_audit |
| [finalize_unit62b_city.py](<finding/finalize_unit62b_city.py>) | Final StatusA candidate delivery; preserve the complete earlier StatusB record. | update_project, report, seal |
| [finalize_unit62b_continuation.py](<finding/finalize_unit62b_continuation.py>) | Minimal project update, actual technical acceptance and sealed continuation delivery. | project, acceptance, report, seal |
| [run_unit62b_city_notebooks.py](<finding/run_unit62b_city_notebooks.py>) | Clean three new candidate notebooks using the unchanged original DSSI kernel. |  |
| [run_unit62b_continuation_notebooks.py](<finding/run_unit62b_continuation_notebooks.py>) | Clean existing DSSI kernel execution for three NEW review notebooks only. |  |
| [run_unit62b_notebooks.py](<finding/run_unit62b_notebooks.py>) | Clean original DSSI kernel reviews; no raw source/GIS recomputation. |  |
| [taipei_analytical_dataset_audit_support.py](<finding/taipei_analytical_dataset_audit_support.py>) | Unit 3.1 descriptive audit support; no upstream processing or fitted models. | require, sha, load, samples, ratio_contracts, feature_dictionary, quantiles, used_columns |
| [taipei_chapter5_batch_support.py](<finding/taipei_chapter5_batch_support.py>) | Frozen descriptive Chapter5 calculations. Never fits or downloads anything. | readcsv, csv, begin, labels, join, finite, desc, effect |
| [taipei_chapter5_delivery.py](<finding/taipei_chapter5_delivery.py>) | Reviewable Chapter5 figures, notebooks, gates and reports; no model fitting. | scale, readcsv, figsave, heat, plot54, mdtable, notebook, notebook54 |
| [taipei_chapter5_execution_control.py](<finding/taipei_chapter5_execution_control.py>) | Sequential, recoverable Chapter5 batch control. No statistical fitting. | sha, read, clean, atomic, save, log, git, checkpoint |
| [taipei_chapter5_final_review.py](<finding/taipei_chapter5_final_review.py>) | Concrete final review package after all three technical gates. STOP afterward. | tables_and_answers, update_project, build |
| [taipei_chapter5_integration.py](<finding/taipei_chapter5_integration.py>) | Unit5.6 evidence integration. Existing model profiles only; no new analyses. | unit56 |
| [taipei_chapter5_robustness.py](<finding/taipei_chapter5_robustness.py>) | Unit5.5 finite, predeclared one-factor diagnostics. No fitting or searches. | load, previous_baseline, baseline, alternatives, hypothesis_review, qualify_within_summary, unit55 |
| [taipei_cluster_profiling_interpretation_plots.py](<finding/taipei_cluster_profiling_interpretation_plots.py>) | Visualize frozen accident profiles, labels and EPSG:3826 geography in Unit 4.4. | percent, read_files, map_base, map_clusters, labels, draw |
| [taipei_cluster_profiling_interpretation_support.py](<finding/taipei_cluster_profiling_interpretation_support.py>) | Profile the ten frozen Taipei partitions and their existing Ward alternatives. | geo_contract, distribution, source_records, refs_for_route, group_stats, village_profiles, feature_contrasts, block_stats |
| [taipei_cluster_profiling_research_revision.py](<finding/taipei_cluster_profiling_research_revision.py>) | Write the readable counterpart to the versioned scheme C decision. | render |
| [taipei_cluster_stability_algorithm_comparison_plots.py](<finding/taipei_cluster_stability_algorithm_comparison_plots.py>) | Plot Unit 4.3 diagnostics from the recorded experiments. | box, ids, draw |
| [taipei_cluster_stability_algorithm_comparison_summary.py](<finding/taipei_cluster_stability_algorithm_comparison_summary.py>) | Summarize paired Unit 4.3 experiments and write portable evidence. | dist, rho, label_data, comparison_results, group_summary, village_summary, coassign, summarize_profiles |
| [taipei_cluster_stability_algorithm_comparison_support.py](<finding/taipei_cluster_stability_algorithm_comparison_support.py>) | Unit 4.3: run the authorized paired stability and Ward experiments. | fingerprints, array_hash, gz_csv, refs, validate_prior_contract, make_design, table_for, score_table |
| [taipei_clustering_model_design_plots.py](<finding/taipei_clustering_model_design_plots.py>) | Unit 4.1 baseline figures. Labels remain in their original model order. | plots |
| [taipei_clustering_model_design_support.py](<finding/taipei_clustering_model_design_support.py>) | Chapter 4.1 K=1 analytic and K=2 fitted baselines on approved matrices. | distribution, model_settings, quality_inputs, null, assignment, inverse, inspect_fit, fit |
| [taipei_cross_year_temporal_stability_plots.py](<finding/taipei_cross_year_temporal_stability_plots.py>) | Plot actual Unit4.6 paired temporal evidence and fixed village maps. | heat, draw |
| [taipei_cross_year_temporal_stability_support.py](<finding/taipei_cross_year_temporal_stability_support.py>) | Unit 4.6: frozen-center temporal assignment and descriptive evidence, without fitting. | clean, save, no_fit_guard, distribution, geography, annual, observed, transform |
| [taipei_eda_synthesis_support.py](<finding/taipei_eda_synthesis_support.py>) | Unit 3.7 frozen evidence, matrix audit and prospective plan. No model fitting. | require, sha, verify_file, read, write, digest, verify_order, verify_frozen |
| [taipei_external_comparison_design_contracts.py](<finding/taipei_external_comparison_design_contracts.py>) | Approved findings and proposed future comparison contracts; metadata only for B/C. | planning, findings, cards, variables, hypotheses, plans, build |
| [taipei_external_comparison_design_explainability_plots.py](<finding/taipei_external_comparison_design_explainability_plots.py>) | Static research figures from the Unit5.1 actual saved outputs. | build |
| [taipei_external_comparison_design_explainability_support.py](<finding/taipei_external_comparison_design_explainability_support.py>) | Unit5.1: immutable Dataset A geometry explanations; no fitting or external comparisons. | save, load, variance, selection_protocol, select_cases, build |
| [taipei_feature_dependence_support.py](<finding/taipei_feature_dependence_support.py>) | Descriptive Feature Dependence and Correlation, Unit 3.3. | load, block_of, relationship, definitions, matrix, band, sign, pairs |
| [taipei_final_cluster_selection_contracts.py](<finding/taipei_final_cluster_selection_contracts.py>) | Versioned interpretation and future-analysis plans; no external-value analysis. | justification, chapter5, deliver |
| [taipei_final_cluster_selection_delivery_plots.py](<finding/taipei_final_cluster_selection_delivery_plots.py>) | Compact final figures from immutable model labels and observed accident features. | draw |
| [taipei_final_cluster_selection_delivery_support.py](<finding/taipei_final_cluster_selection_delivery_support.py>) | Synthesize fixed Chapter 4 evidence. This module never fits a model. | write, read, initial_status, raw_history, names, model_registry, candidate_evidence, assignment_delivery |
| [taipei_gmm_probabilistic_clustering_evidence.py](<finding/taipei_gmm_probabilistic_clustering_evidence.py>) | Actual case explanations, stability summaries and pending GMM recommendations. | stats, build |
| [taipei_gmm_probabilistic_clustering_plots.py](<finding/taipei_gmm_probabilistic_clustering_plots.py>) | GMM scientific figures and maps; theoretical covariance illustrations labeled separately. | heat, build |
| [taipei_gmm_probabilistic_clustering_support.py](<finding/taipei_gmm_probabilistic_clustering_support.py>) | Finite GMM experiments on the immutable M03 matrix. B/C values are never loaded. | save, guard, AuditedGMM, parameters_number, covariance_matrices, posterior, uncertainty, load |
| [taipei_historical_ward_alignment_notice.py](<finding/taipei_historical_ward_alignment_notice.py>) | Read-only scope audit of additional historical alignment omissions; no Ward refits. | inspect |
| [taipei_k_selection_cluster_validation_plots.py](<finding/taipei_k_selection_cluster_validation_plots.py>) | Render the Unit 4.2 model diagnostics from the machine-readable artifacts. | config, begin, mark_k, series, finish, draw |
| [taipei_k_selection_cluster_validation_support.py](<finding/taipei_k_selection_cluster_validation_support.py>) | Run the authorized Unit 4.2 candidate search on frozen Taipei accident features. | distribution, silhouette_summary, settings, get_inputs, partition, metrics, original_profiles, baseline_inputs |
| [taipei_land_use_data_enhancement_feasibility_plots.py](<finding/taipei_land_use_data_enhancement_feasibility_plots.py>) | Actual Unit5.3A audit figures; unperformed/vector-pending stages labeled. | make |
| [taipei_land_use_data_enhancement_feasibility_support.py](<finding/taipei_land_use_data_enhancement_feasibility_support.py>) | Local parameter-free audit, partial-identification and feasibility evidence. | bounds, build_bounds, build_sources, decision, summaries, run |
| [taipei_land_use_transportation_facilities_comparison_plots.py](<finding/taipei_land_use_transportation_facilities_comparison_plots.py>) | Actual Unit5.3 descriptive figures from fixed data; no inference or fitting. | make |
| [taipei_land_use_transportation_facilities_comparison_support.py](<finding/taipei_land_use_transportation_facilities_comparison_support.py>) | Unit 5.3: frozen-classification descriptive supplementary comparison. | save, read, check_bounds, load, bounds, source_verify, execute, finish |
| [taipei_low_count_proportion_plots.py](<finding/taipei_low_count_proportion_plots.py>) | Figures from the actual Unit 3.5 tables and a separately labeled simulation. | plots |
| [taipei_low_count_proportion_support.py](<finding/taipei_low_count_proportion_support.py>) | Candidate probability estimators for Unit 3.5, entirely on frozen handoffs. | load, ratio, wilson, counts, log_likelihood, fit_eb, parameters, estimate |
| [taipei_population_road_network_comparison_plots.py](<finding/taipei_population_road_network_comparison_plots.py>) | Actual fixed-village figures; no iid intervals or hypothesis tests. | heat, build |
| [taipei_population_road_network_comparison_support.py](<finding/taipei_population_road_network_comparison_support.py>) | Unit5.2 finite-population descriptive comparisons of five frozen B variables. | clean, save, read, block_fitting, geography, eligible, load, describe |
| [taipei_preprocessing_candidate_plots.py](<finding/taipei_preprocessing_candidate_plots.py>) | Publication assets from the Unit 3.6 candidate diagnostics. | render |
| [taipei_preprocessing_candidate_support.py](<finding/taipei_preprocessing_candidate_support.py>) | Frozen-input candidate preprocessing and descriptive geometry for Unit 3.6. | write_json, fingerprint, load, feature_sets, catalog, read_candidates, audit_candidates, profile |
| [taipei_preprocessing_spatial_sensitivity_evidence.py](<finding/taipei_preprocessing_spatial_sensitivity_evidence.py>) | Summarize existing Unit 4.5 labels; no additional fitting. | enrich |
| [taipei_preprocessing_spatial_sensitivity_plots.py](<finding/taipei_preprocessing_spatial_sensitivity_plots.py>) | Scientific figures from saved Unit 4.5 outputs; no model fitting. | heat, draw |
| [taipei_preprocessing_spatial_sensitivity_support.py](<finding/taipei_preprocessing_spatial_sensitivity_support.py>) | Finite fixed-K sensitivity experiments for Unit 4.5, with B frozen before A. | clean, save, design, inputs, counts, existing_matrix, matrix_for, finalize_matrix |
| [taipei_spatial_heterogeneity_plots.py](<finding/taipei_spatial_heterogeneity_plots.py>) | Static, offline maps and charts for Unit 3.4. | Figures, plots |
| [taipei_spatial_heterogeneity_support.py](<finding/taipei_spatial_heterogeneity_support.py>) | Unit 3.4. Spatial diagnostics on the frozen analytical and village frameworks. | array, load, topology, adjacency, graph_summary, graphs, row_standardized, moran |
| [taipei_univariate_distribution_support.py](<finding/taipei_univariate_distribution_support.py>) | Unit 3.2, descriptive distributions of frozen Mode A inputs. | distribution, flag_count, load, feature_summary, compare_specs, summarize_external, compute, asset_dir |
| [unit57_comparison.py](<finding/unit57_comparison.py>) | Post-shortlist descriptive comparisons. No fitting, GIS or inference. | readcsv, csv, entropy, cross, describe, effect, run |
| [unit57_control.py](<finding/unit57_control.py>) | Two-stage authorization, immutable inputs and finite candidate-fit accounting. | sha, read, clean, write, save, log, git, verify_previous |
| [unit57_delivery.py](<finding/unit57_delivery.py>) | Unit5.7 research synthesis, formal notebook construction and delivery control. | rc, csv, mdtable, summary, prepare, code, markdown, notebook |
| [unit57_models.py](<finding/unit57_models.py>) | Registered U57 fits and finite diagnostics. Historical models never fit. | csv, rc, load, counts, composition, predict, variance, align |
| [unit57_plots.py](<finding/unit57_plots.py>) | Actual-data figures, fixed color identities, no model fitting. | read, heat, box, run, refresh_joint_only |
| [unit57_report.py](<finding/unit57_report.py>) | Traditional Chinese research report, exact user questions and acceptance. | answers, report, acceptance |
| [unit58_control.py](<finding/unit58_control.py>) | Unit 5.8 controls. No network, GIS, Git mutation or research estimator. | sha, read, normal, write, save, git, gitstate, authorize |
| [unit58_delivery.py](<finding/unit58_delivery.py>) | Build review notebooks without fitting or repeating completed research. | md, code, notebook, init, summarycode, build |
| [unit58_descriptive.py](<finding/unit58_descriptive.py>) | Descriptive gap coverage and export figures. No B-to-A/C scatter or association. | tablefig, run, finish_summaries, refresh_changed_figures |
| [unit58_framework.py](<finding/unit58_framework.py>) | Versioned research direction, approvals and independently computed U57 errata. | run, errata |
| [unit58_measurement.py](<finding/unit58_measurement.py>) | Finite-population measurement/denominator checks; no cross-dataset association. | load, close, run, other_audit |
| [unit58_methods.py](<finding/unit58_methods.py>) | Installed code inspection and independent artificial API smoke tests ONLY. | run |
| [unit58_tests.py](<finding/unit58_tests.py>) | Synthetic contract and authorization cases. No research data mutation. | run |
| [unit61_control.py](<finding/unit61_control.py>) | Unit6.1 authorization, fixed inputs, durable synthetic budget and checkpoints. | sha, read, default, save, git, gitstate, gate, ledger_start |
| [unit61_delivery.py](<finding/unit61_delivery.py>) | Build Unit6.1 scientific figures, review Notebook and narrative from saved evidence. | references, figures, notebook, mdtable, report, build |
| [unit61_design.py](<finding/unit61_design.py>) | Versioned Unit6.1 design and outcome-blind readiness. No empirical fitting. | reference, tablecsv, build, mathematical_contracts, geometry, independent_data, decisions |
| [unit62_analysis.py](<finding/unit62_analysis.py>) | Unit6.2 finite, descriptive association analysis. No accident-outcome models. | pair, quantiles, denom, sample, quality, correlation, registries, primary |
| [unit62_control.py](<finding/unit62_control.py>) | Unit6.2 authorization, pre-outcome protocol freeze and prior integrity. | sha, read, clean, save, csv, git, gitstate, gate |
| [unit62_delivery.py](<finding/unit62_delivery.py>) | Research figures, teacher-format Notebook and numerical Unit6.2 report. | label, display_value, unit, figures, table, notebook, report, build |
| [unit62a_control.py](<finding/unit62a_control.py>) | Unit6.2A isolated feasibility controls; never load accident outcomes. | sha, save, read, git, gitstate, verify_pins, own, preflight |
| [unit62a_delivery.py](<finding/unit62a_delivery.py>) | Unit6.2A formal notebooks and review report, saved-evidence only. | frame, table, write_reports, summaries, schema, newnb, md, code |
| [unit62a_plots.py](<finding/unit62a_plots.py>) | Feasibility research figures; all real proxy points visibly unconfirmed. | save, textpanel, build |
| [unit62b_city_assessment.py](<finding/unit62b_city_assessment.py>) | Evidence-based conditional adoption proposal; no formal adoption or models. | run |
| [unit62b_city_control.py](<finding/unit62b_city_control.py>) | Post-QA-approval continuation: preserve both completed prior deliveries. | save, read, csv, guard, checkpoint, preflight, protected_check |
| [unit62b_city_delivery.py](<finding/unit62b_city_delivery.py>) | Versioned scientific notebooks and complete isolated candidate schema. | md, code, meaning, build |
| [unit62b_city_diagnostics.py](<finding/unit62b_city_diagnostics.py>) | Bounded candidate diagnostics: no accident outcomes, p values or model fits. | corr, stats, run, run_designs |
| [unit62b_city_plots.py](<finding/unit62b_city_plots.py>) | Scientific geographic figures from saved candidate data only. | run |
| [unit62b_continuation_control.py](<finding/unit62b_continuation_control.py>) | Continuation controls: immutable phase1, explicit16 approvals, pending8 gate. | save, read, old, gitstate, own, verify_old_manifest, checkpoint, guard |
| [unit62b_continuation_delivery.py](<finding/unit62b_continuation_delivery.py>) | Build review notebooks and schemas from actual saved continuation evidence. | md, code, table, definition, build |
| [unit62b_continuation_governance.py](<finding/unit62b_continuation_governance.py>) | Versioned candidate definitions and honest Status B handoff, without new city data. | run |
| [unit62b_continuation_plots.py](<finding/unit62b_continuation_plots.py>) | Eight new review figures; immutable original QA figures remain untouched. | run |
| [unit62b_control.py](<finding/unit62b_control.py>) | Unit 6.2B controls: versioned approvals, bounded sources, immutable history. | sha, save, read, git, gitstate, own, env_fingerprint, check_pins |
| [unit62b_delivery.py](<finding/unit62b_delivery.py>) | Template-based, cached-output review notebooks and decision documents. | write, md, code, prep_records, notebooks |
| [unit62b_plots.py](<finding/unit62b_plots.py>) | Actual historic topology figures; artificial concepts explicitly labelled. | save, textfig, run, actual_simplification, conflict_figure |
| [unit62b_qa.py](<finding/unit62b_qa.py>) | Bounded internal QA and full-city gate; never signs student review. | run, gate |
| [unit65a_control.py](<finding/unit65a_control.py>) | Independent Unit 6.5A governance; never mutate the sealed B27 tree. | sha, arrsha, read, clean, write, csv, now, oldmodel |
| [unit65a_delivery.py](<finding/unit65a_delivery.py>) | Saved-result research tables, scientific figures, reports and notebook. | load, md, title, save, select, tables, plots, summary_text |
| [unit65a_diagnostics.py](<finding/unit65a_diagnostics.py>) | Read-only endpoint audit. No parameter updates, search, or optimizers. | main |
| [unit65a_estimation.py](<finding/unit65a_estimation.py>) | Frozen synthetic validation and once-only charged PPML continuation. | relerr, freeze, checkfrozen, save_result, serialization, verify_synthetic, synthetic, remediate |
| [unit65a_finalize.py](<finding/unit65a_finalize.py>) | Final versioned handoff and byte/SHA seal; no estimation or new diagnostics. | main |
| [unit65a_guards.py](<finding/unit65a_guards.py>) | Pure fail-closed request checks. Fixtures never perform forbidden actions. | authorize, fixtures |
| [unit65a_results.py](<finding/unit65a_results.py>) | Resolve versioned effective fits and recover only the previously blocked slots. | effective, reconcile, covariance, moran, hypotheses |
| [unit65a_review_notebook.py](<finding/unit65a_review_notebook.py>) | Execute just the new saved-result review notebook; never fit or re-estimate. |  |
| [unit65a_verify.py](<finding/unit65a_verify.py>) | Independent audit: direct source reconstruction, long-double sums, edge loops. | verify |
| [unit65a_visual_finish.py](<finding/unit65a_visual_finish.py>) | Two presentation-only repairs after actual visual review; no fits/diagnostics. |  |
| [unit65b_control.py](<finding/unit65b_control.py>) | Isolated Unit65B checkpoints and accounting. Never mutate prior unit assets. | sha, read, clean, write, csv, now, effective, primary_ids |
| [unit65b_delivery.py](<finding/unit65b_delivery.py>) | Saved-output figures, notebooks and reports. Does not fit or simulate. | frame, savefig, figures, summaries, notebooks, report |
| [unit65b_design.py](<finding/unit65b_design.py>) | Finite, preregistered inference audit. Does not fit any model. | design |
| [unit65b_diagnostics.py](<finding/unit65b_diagnostics.py>) | Observed-data score/IF and time diagnostics. No model fits or formal p values. | contrasts, restrictions, focal, existing_covariances, moran_integrated, spatial, temporal |
| [unit65b_finalize.py](<finding/unit65b_finalize.py>) | Independent saved-output audit, clean notebook review, and final seal. | loadcsv, project, criteria, audit, review, seal |
| [unit65b_qualification.py](<finding/unit65b_qualification.py>) | Aggregate saved MC attempts and apply frozen gates. Never fit or draw. | aggregate, formal, budget |
| [unit65b_simulation.py](<finding/unit65b_simulation.py>) | Charged artificial validation and MC. SQLite reservations prevent free refits. | resources, latent_cov, openledger, reserve, finish, validate, kernel_matrices, evaluate |
| [validate_association_methods.py](<finding/validate_association_methods.py>) | Unit6.1 bounded, durable SYNTHETIC-only numerical validation. | scalar_error, derivative, run_call, package_glm, validation |
| [validate_taipei_clustering_execution.py](<finding/validate_taipei_clustering_execution.py>) | Versioned, unit-scoped extension to the preserved Chapter 3 readiness gate. | fixed37, original_reference, create_approval, approval_check, execute_gate, failure_cases, main |
| [validate_taipei_clustering_ready.py](<finding/validate_taipei_clustering_ready.py>) | Read-only Chapter 4 readiness and separate student-authorization gates. | gated, validate_protocol, validate, failure_cases, main |
| [validate_taipei_external_design_execution.py](<finding/validate_taipei_external_design_execution.py>) | Effective Chapter4 approval overlay and strictly scoped Unit5.1 authorization. | verify_sources, final_record, execution_protocol, unit_record, write_once, initialize, verify_model_fingerprints, authorize |
| [validate_taipei_final_cluster_execution.py](<finding/validate_taipei_final_cluster_execution.py>) | Unit 4.7 execution permission, separate from pending model approval. | verify_sources, protocol, approval, initialize, authorize, negative |
| [validate_taipei_gmm_execution.py](<finding/validate_taipei_gmm_execution.py>) | Unit5.1A execution boundary; preserves all previous expected fingerprints. | verify_sources, protocol, approval, authorize, negative |
| [validate_taipei_k_selection_execution.py](<finding/validate_taipei_k_selection_execution.py>) | Validate the separate Unit 4.2 authorization and the frozen model contract. | expected_addendum, expected_approval, create_records, authorize, validate, negative_tests, main |
| [validate_taipei_land_facilities_execution.py](<finding/validate_taipei_land_facilities_execution.py>) | Unit5.3 exact-source and scope gate; no model fitting or DatasetC values. | read, sha, require, verify_sources, authorize, negative_tests |
| [validate_taipei_land_use_feasibility_execution.py](<finding/validate_taipei_land_use_feasibility_execution.py>) | Unit5.3A authorization, immutable-source bindings and negative tests. | read, sha, require_hash, verify_sources, authorize, negative_tests |
| [validate_taipei_population_road_execution.py](<finding/validate_taipei_population_road_execution.py>) | Unit 5.2 fixed-source authorization; no model fitting or GMM external use. | read, sha, require, verify_sources, authorize, negative_tests |
| [validate_taipei_profiling_execution.py](<finding/validate_taipei_profiling_execution.py>) | Bind Unit 4.4 profiling to the approved research revision and frozen inputs. | bind, verify43, track_plan, amendment, protocol, approval, record, authorize |
| [validate_taipei_sensitivity_execution.py](<finding/validate_taipei_sensitivity_execution.py>) | Unit 4.5 scope gate. Prior fixed versions remain immutable. | verify44, protocol, approval, record, authorize, negative |
| [validate_taipei_stability_execution.py](<finding/validate_taipei_stability_execution.py>) | Authorize and verify the exact Unit 4.3 model and stability scope. | addendum, approval, fixed, write_once, record, authorize, validate, negative |
| [validate_taipei_temporal_execution.py](<finding/validate_taipei_temporal_execution.py>) | Versioned Unit 4.6 authorization, independent of prior unit scopes. | verify_sources, protocol, approval, record, authorize, negative |
| [verify_taipei_chapter5_batch.py](<finding/verify_taipei_chapter5_batch.py>) | Independent arithmetic verifier: direct sources, separate quantiles/effects/graphs. | csv, eq, q, stats, contrast, independent_overlap, verify_effects, independent_moran |
| [verify_taipei_cluster_profiling.py](<finding/verify_taipei_cluster_profiling.py>) | Independently evaluate the saved Unit 4.4 proportions, joins and partitions. | close, proportion, components, synthetic, compare_distribution, variance, geo_check, stability_check |
| [verify_taipei_cluster_stability.py](<finding/verify_taipei_cluster_stability.py>) | Reconstruct Unit 4.3 numeric outputs independently and rerun prespecified fits. | close, integers, table, max_overlap, check_comparison, check_tree, deterministic_plan, synthetic |
| [verify_taipei_clustering_baseline.py](<finding/verify_taipei_clustering_baseline.py>) | Independent read-back and fixed-setting refits of the eight authorized Unit 4.1 baselines. | close, verify, main |
| [verify_taipei_cross_year_temporal_stability.py](<finding/verify_taipei_cross_year_temporal_stability.py>) | Independent frozen transformations, temporal formulas and synthetic edge cases. No fits. | check, manual, metrics_independent, verify |
| [verify_taipei_external_comparison_design.py](<finding/verify_taipei_external_comparison_design.py>) | Independent numeric/contract checks for Unit5.1; never fit any estimator. | manual_checks, verify |
| [verify_taipei_final_cluster_selection.py](<finding/verify_taipei_final_cluster_selection.py>) | Independent checks of existing models and final recommendation delivery; no fitting. | same, verify |
| [verify_taipei_gmm_probabilistic_clustering.py](<finding/verify_taipei_gmm_probabilistic_clustering.py>) | Independent scipy-density and arithmetic checks; two prespecified refits only on request. | independent_posterior, synthetic, refits, verify |
| [verify_taipei_k_selection_cluster_validation.py](<finding/verify_taipei_k_selection_cluster_validation.py>) | Independently verify the saved Unit 4.2 model and metric outputs. | close, formula, agreement, synthetic, verify_metrics, check_distribution, check_labels, compare_tables |
| [verify_taipei_land_use_data_enhancement_feasibility.py](<finding/verify_taipei_land_use_data_enhancement_feasibility.py>) | Independent formulas/geometry invariants and meaningful synthetic GIS tests. | read, save, geom, synthetic, verify |
| [verify_taipei_land_use_transportation_facilities_comparison.py](<finding/verify_taipei_land_use_transportation_facilities_comparison.py>) | Independent Unit5.3 arithmetic audit; no analysis helper recomputation. | near, quantile, stats, interval, spatial, synthetic, verify |
| [verify_taipei_population_road_network_comparison.py](<finding/verify_taipei_population_road_network_comparison.py>) | Independent scalar/statistical and sparse-matrix verification; never fit models. | close, linear_quantile, independent_stats, verify, synthetic |
| [verify_taipei_preprocessing_spatial_sensitivity.py](<finding/verify_taipei_preprocessing_spatial_sensitivity.py>) | Independent formulas, saved-output checks and three prespecified fixed-seed refits. | check, align, manual, verify |
| [verify_unit57_clustering_design.py](<finding/verify_unit57_clustering_design.py>) | Independent formulas and source reconstruction; never fits any model. | rc, b, eq, ssd, ari, info, smd, linear |
| [verify_unit62.py](<finding/verify_unit62.py>) | Independent saved-result verifier: alternate rank/covariance/matrix formulas. | verify, verify_supplemental, synthetic_tests |
| [verify_unit62a.py](<finding/verify_unit62a.py>) | Independent saved-source checks. Does not call pilot/audit/traffic helpers. | run |
| [verify_unit62b.py](<finding/verify_unit62b.py>) | Independent saved-file, raw-header, graph-library and authorization checks. | fields, independent_header, refine_comparisons, run |
| [verify_unit62b_city.py](<finding/verify_unit62b_city.py>) | Independent original-polygon, count, ratio, rank-correlation and VIF checks. | run |
| [verify_unit62b_continuation.py](<finding/verify_unit62b_continuation.py>) | Independent checks of saved new QA, never calls supplemental production helpers. | run |

## 附錄F：assets目錄完整家族結構

檔數包含子目錄之逐fit、MC、Protocol、圖表等；不是模型或獨立證據次數。完整leaf路徑由各家族Manifest／Ledger定位。

| assets家族 | 實體檔數 | 副檔名分布 |
| --- | ---: | --- |
| [descriptive_statistics](<finding/assets/descriptive_statistics>) | 8 | .csv:8 |
| [nighttime_cluster_profiles](<finding/assets/nighttime_cluster_profiles>) | 8 | .csv:5, .png:3 |
| [nighttime_clustering](<finding/assets/nighttime_clustering>) | 9 | .csv:6, .png:3 |
| [nighttime_midterm](<finding/assets/nighttime_midterm>) | 31 | .csv:13, .png:18 |
| [taipei_accident_burden_comparison](<finding/assets/taipei_accident_burden_comparison>) | 36 | .csv:7, .json:17, .png:12 |
| [taipei_accident_burden_conditional_association](<finding/assets/taipei_accident_burden_conditional_association>) | 22 | .csv:5, .json:6, .md:1, .png:10 |
| [taipei_accident_composition_conditional_association](<finding/assets/taipei_accident_composition_conditional_association>) | 27 | .csv:7, .json:6, .md:1, .png:13 |
| [taipei_analytical_dataset_audit](<finding/assets/taipei_analytical_dataset_audit>) | 8 | .json:1, .png:7 |
| [taipei_association_research_design_method_validation](<finding/assets/taipei_association_research_design_method_validation>) | 165 | .csv:4, .json:109, .md:1, .npz:31, .png:20 |
| [taipei_chapter5_overnight_execution](<finding/assets/taipei_chapter5_overnight_execution>) | 48 | .csv:15, .json:32, .jsonl:1 |
| [taipei_chapter6_association_execution](<finding/assets/taipei_chapter6_association_execution>) | 1469 | .bin:1, .csv:503, .ipynb:2, .json:518, .md:2, .npz:442, .txt:1 |
| [taipei_cluster_profiling_interpretation](<finding/assets/taipei_cluster_profiling_interpretation>) | 36 | .gz:1, .json:20, .md:1, .png:14 |
| [taipei_cluster_stability_algorithm_comparison](<finding/assets/taipei_cluster_stability_algorithm_comparison>) | 50 | .csv:2, .gz:8, .json:25, .npz:4, .png:11 |
| [taipei_clustering_design_reassessment](<finding/assets/taipei_clustering_design_reassessment>) | 555 | .csv:42, .gz:2, .json:481, .jsonl:1, .npz:5, .png:24 |
| [taipei_clustering_model_design_baseline](<finding/assets/taipei_clustering_model_design_baseline>) | 17 | .csv:1, .json:9, .md:1, .png:6 |
| [taipei_correlation_exploratory_association](<finding/assets/taipei_correlation_exploratory_association>) | 115 | .csv:35, .json:54, .md:1, .png:25 |
| [taipei_cross_year_temporal_stability](<finding/assets/taipei_cross_year_temporal_stability>) | 54 | .csv:1, .gz:4, .json:30, .png:19 |
| [taipei_eda_synthesis_and_clustering_readiness](<finding/assets/taipei_eda_synthesis_and_clustering_readiness>) | 6 | .json:4, .md:1, .png:1 |
| [taipei_external_comparison_design_explainability](<finding/assets/taipei_external_comparison_design_explainability>) | 44 | .gz:1, .json:34, .png:9 |
| [taipei_external_comparison_robustness](<finding/assets/taipei_external_comparison_robustness>) | 53 | .csv:19, .json:18, .png:16 |
| [taipei_external_profiles_research_findings](<finding/assets/taipei_external_profiles_research_findings>) | 33 | .csv:5, .json:23, .png:5 |
| [taipei_feature_dependence_analysis](<finding/assets/taipei_feature_dependence_analysis>) | 11 | .json:1, .png:10 |
| [taipei_final_cluster_selection_delivery](<finding/assets/taipei_final_cluster_selection_delivery>) | 37 | .csv:1, .gz:1, .json:28, .md:1, .png:6 |
| [taipei_final_temporal_inference_qualification](<finding/assets/taipei_final_temporal_inference_qualification>) | 5150 | .bin:1, .csv:27, .json:2581, .md:1, .npz:2527, .png:12, .txt:1 |
| [taipei_focused_road_network_research_design](<finding/assets/taipei_focused_road_network_research_design>) | 109 | .bin:1, .csv:33, .json:61, .md:1, .npz:5, .png:7, .txt:1 |
| [taipei_gmm_probabilistic_clustering](<finding/assets/taipei_gmm_probabilistic_clustering>) | 64 | .csv:2, .gz:2, .json:40, .png:20 |
| [taipei_historical_osm_topology_intersection_construction](<finding/assets/taipei_historical_osm_topology_intersection_construction>) | 212 | .csv:25, .json:140, .md:4, .png:41, .txt:2 |
| [taipei_intersection_nonintersection_accident_burden](<finding/assets/taipei_intersection_nonintersection_accident_burden>) | 419 | .csv:64, .json:90, .md:1, .npz:255, .png:9 |
| [taipei_joint_spatiotemporal_accident_burden](<finding/assets/taipei_joint_spatiotemporal_accident_burden>) | 318 | .csv:60, .json:80, .md:1, .npz:166, .png:11 |
| [taipei_k_selection_cluster_validation](<finding/assets/taipei_k_selection_cluster_validation>) | 21 | .gz:1, .json:10, .png:10 |
| [taipei_land_use_data_enhancement_feasibility](<finding/assets/taipei_land_use_data_enhancement_feasibility>) | 73 | .csv:7, .json:48, .png:18 |
| [taipei_land_use_transportation_facilities_comparison](<finding/assets/taipei_land_use_transportation_facilities_comparison>) | 59 | .csv:7, .json:34, .png:18 |
| [taipei_low_count_proportion_estimation](<finding/assets/taipei_low_count_proportion_estimation>) | 17 | .gz:1, .json:2, .png:14 |
| [taipei_population_road_network_comparison](<finding/assets/taipei_population_road_network_comparison>) | 58 | .csv:5, .json:37, .png:16 |
| [taipei_ppml_numerical_remediation_final_qualification](<finding/assets/taipei_ppml_numerical_remediation_final_qualification>) | 520 | .bin:1, .csv:89, .json:224, .md:4, .npz:185, .png:16, .txt:1 |
| [taipei_preprocessing_candidate_selection](<finding/assets/taipei_preprocessing_candidate_selection>) | 17 | .csv:1, .gz:1, .json:4, .png:11 |
| [taipei_preprocessing_spatial_sensitivity](<finding/assets/taipei_preprocessing_spatial_sensitivity>) | 51 | .gz:4, .json:30, .png:17 |
| [taipei_research_framework_transition_pre_association_audit](<finding/assets/taipei_research_framework_transition_pre_association_audit>) | 101 | .csv:6, .json:78, .md:3, .png:14 |
| [taipei_road_network_geographic_case_studies](<finding/assets/taipei_road_network_geographic_case_studies>) | 27 | .csv:12, .json:4, .md:1, .png:10 |
| [taipei_road_network_structure_accident_burden](<finding/assets/taipei_road_network_structure_accident_burden>) | 193 | .csv:32, .json:44, .md:1, .npz:110, .png:6 |
| [taipei_road_network_traffic_exposure_feasibility](<finding/assets/taipei_road_network_traffic_exposure_feasibility>) | 95 | .csv:20, .json:53, .md:1, .pdf:5, .png:13, .txt:1, .xml:2 |
| [taipei_spatial_heterogeneity_analysis](<finding/assets/taipei_spatial_heterogeneity_analysis>) | 25 | .json:2, .png:23 |
| [taipei_spatial_inference_robustness_analysis](<finding/assets/taipei_spatial_inference_robustness_analysis>) | 42 | .csv:19, .json:5, .md:1, .png:17 |
| [taipei_statistical_inference_qualification](<finding/assets/taipei_statistical_inference_qualification>) | 252 | .bin:1, .csv:39, .json:103, .jsonl:56, .md:3, .npz:32, .png:16, .sqlite:1, .txt:1 |
| [taipei_temporal_accident_burden](<finding/assets/taipei_temporal_accident_burden>) | 154 | .bin:1, .csv:40, .json:67, .md:2, .npz:36, .png:7, .txt:1 |
| [taipei_univariate_distribution_analysis](<finding/assets/taipei_univariate_distribution_analysis>) | 15 | .json:1, .png:14 |
| [taipei_village_accident_count_heatmap](<finding/assets/taipei_village_accident_count_heatmap>) | 5 | .csv:1, .json:3, .png:1 |

## 附錄G：本機Git全部可見commit時序

以git log --all讀取；主旨是原commit訊息，不是本文對實質驗收的認定。

| commit | 日期 | 原主旨 |
| --- | --- | --- |
| `e8cd6fd` | 2026-09-29 | name changed |
| `a62da2c` | 2026-09-29 | changed name |
| `36d8f49` | 2026-09-29 | Role and Name changed(PJM Account TBD) |
| `6697451` | 2026-09-29 | Initialize Taipei streetlight accident proposal |
| `ebd63a7` | 2026-09-29 | part proposal |
| `c33ba91` | 2026-09-29 | delete wrong proposal |
| `76d25fc` | 2026-09-29 | 加入事故對照表 |
| `03a4ff2` | 2026-10-10 | 更新proposal，重新定義清楚問題 |
| `eedb923` | 2026-10-12 | 組別名稱修改 |
| `0bffa29` | 2026-10-13 | 新增敘述性統計 |
| `d87eb8b` | 2026-10-13 | 創建敘述性統計並匯入檔案 |
| `3331c2f` | 2026-10-16 | 完成敘述性統計 |
| `75ecb15` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - baseline checkpoint |
| `dbd074e` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - turn 1 start |
| `b29a370` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - turn 1 |
| `55a22ae` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - turn 2 start |
| `97e73dd` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - turn 2 |
| `d7cc7b6` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - turn 3 start |
| `c224823` | 2026-10-18 | Agent host session eca7eb4c-46c0-4424-a0ad-aa3d6949b144 - turn 3 |
| `3d6a1c6` | 2026-10-19 | Big change!!!!!!!!!!!!!!!!!! |
| `2a96c27` | 2026-10-19 | fix ** part |
| `a9b8dfd` | 2026-10-20 | Add files via upload |
| `f339b18` | 2026-11-05 | 修正porposal |
| `8aa8fbd` | 2026-11-06 | 只剩最後的解讀，我沒token了 |
| `2c2cb0e` | 2026-11-09 | 初步期中change |
| `8a2c578` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - baseline checkpoint |
| `288e60f` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 1 start |
| `0f17b59` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 1 |
| `d945ff3` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 2 start |
| `84e78a8` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 2 |
| `d8f0029` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 3 start |
| `da25f13` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 3 |
| `e5459a8` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 4 start |
| `2e5f2f9` | 2026-11-09 | Agent host session c440f23a-d132-41be-8dbb-5a7da3d31f75 - turn 4 |
| `2f52b2b` | 2026-11-10 | 昨天更新的 |
| `800d8fc` | 2026-11-25 | Add files via upload |
| `879a6ad` | 2026-11-25 | Add files via upload |
| `ef5c31a` | 2026-11-25 | Add files via upload |
| `5d1b21e` | 2026-11-25 | Add files via upload |
| `ddc6d38` | 2026-11-25 | Add files via upload |
| `6fcc0b0` | 2026-11-25 | Add files via upload |
| `19e424c` | 2026-11-25 | Delete econ-5166-student-kit/data/113年-臺北市死傷交通事故明細.csv |
| `24a1841` | 2026-11-25 | Delete 113年-臺北市死傷交通事故明細.csv |
| `56920e4` | 2026-11-25 | chore: initialize village-level crash research and reproducible Python environment |
| `27b9db7` | 2026-11-25 | 0.5 |
| `33bc78a` | 2026-11-26 | data validation |
| `67c9802` | 2026-11-26 | Add files via upload |
| `13b7713` | 2026-11-26 | data: add supplementary datasets for Unit 1.7 |
| `931377e` | 2026-11-27 | 完成 Chapter 2 資料工程與正式分析資料交付 |
| `ec8b5a1` | 2026-11-30 | 完成 Unit 3.1–3.2 分析資料稽核與單變量分布分析 |
| `c0c20e7` | 2026-11-30 | 完成 Unit 3.3–3.5 |
| `f2b78de` | 2026-11-30 | 完成 Chapter 3 探索性資料分析與分群模型準備 |
| `9f8f8c9` | 2026-11-30 | 完成 Unit 4.1–4.2 分群基準模型與群數評估 |
| `3052a3f` | 2026-11-30 | Unit4.3 |
| `0bf430a` | 2026-11-30 | 完成 Unit 4.4–4.5 群組輪廓、研究架構修訂及方法敏感度分析 |
| `14578cc` | 2026-11-30 | 完成 Chapter 4 交通事故型態分群、跨年度驗證及最終模型交付 |
| `c0a59f4` | 2026-11-30 | 完成分群可解釋性、GMM 機率式分類及外部比較研究設計 |
| `f5ccbd6` | 2026-12-01 | Complete Unit 5.8 framework transition and pre-association audit |
| `07a7a92` | 2026-12-01 | 完成6.1 |
| `33deabc` | 2026-12-01 | 完成6.2 |
| `f137dc0` | 2026-12-02 | 6.2B |
| `07e4c28` | 2026-12-03 | 6.5 |

## 附錄H：亂碼／可疑文字位置

只列位置與節錄，不修原檔。連續問號掃描不能還原原本中文；翻寫需有上游證據。

| 檔案 | line | 保存文字節錄 |
| --- | ---: | --- |
| [PROJECT.md](<PROJECT.md>) | 177 | \| Current task / target variables \| Chapter7 Batch3??????7.4?7.5?????87%?7.6????X-only???7.7?????????????????? |
| [PROJECT.md](<PROJECT.md>) | 178 | \| Assignment constraints \| ?294?????342??????14000MC?11???????6?????1920MC??120?????????refit0???draw0???????? |
| [PROJECT.md](<PROJECT.md>) | 1588 | ??????7.4?7.5????????87%?7.6?????X-only?????Outcome?7.7?14?Gaussian dependent-multiplier one-step???????6????f |
| [PROJECT.md](<PROJECT.md>) | 1590 | [????](report/chapter7_batch3_completion_report.md)?[?????](report/chapter7_batch3_three_minute_research_summa |
| [PROJECT.md](<PROJECT.md>) | 1596 | \| case_fixed_boundaries.gpkg \| ??????????.gpkg \| [case_fixed_boundaries.gpkg](data/processed/chapter7_case_tem |
| [PROJECT.md](<PROJECT.md>) | 1597 | \| case_historical_roads.gpkg \| ??????????.gpkg \| [case_historical_roads.gpkg](data/processed/chapter7_case_tem |
| [PROJECT.md](<PROJECT.md>) | 1598 | \| case_original_J_U_nodes.csv \| ??????????.csv \| [case_original_J_U_nodes.csv](data/processed/chapter7_case_te |
| [PROJECT.md](<PROJECT.md>) | 1599 | \| case_S0_accident_points.csv \| ??????????.csv \| [case_S0_accident_points.csv](data/processed/chapter7_case_te |
| [PROJECT.md](<PROJECT.md>) | 1600 | \| chapter7_case_selected_village_profiles.csv \| ??????????.csv \| [chapter7_case_selected_village_profiles.csv] |
| [PROJECT.md](<PROJECT.md>) | 1601 | \| chapter7_case_selection_X_only.csv \| ??????????.csv \| [chapter7_case_selection_X_only.csv](data/processed/ch |
| [PROJECT.md](<PROJECT.md>) | 1602 | \| chapter7_daily_temporal_inference.csv \| ??????????.csv \| [chapter7_daily_temporal_inference.csv](data/proces |
| [PROJECT.md](<PROJECT.md>) | 1603 | \| temporal_score_inputs.npz \| ??????????.npz \| [temporal_score_inputs.npz](data/processed/chapter7_case_tempor |
| [PROJECT.md](<PROJECT.md>) | 1609 | \| ??????????????????????????? \| ???????????????????Codex??????????????DA/DE/PM??????? \| ????????VSCode???stage |
| [PROJECT.md](<PROJECT.md>) | 1611 | ??????????Finding??????????????????Pending?ModeA??saved-output?FullModeB???????????????????Git????cachedorigin |
| [chapter7_batch3_completion_report.md](<report/chapter7_batch3_completion_report.md>) | 351 | ## ????????????? |
| [chapter7_batch3_completion_report.md](<report/chapter7_batch3_completion_report.md>) | 368 | Pair B??MR??????12/29=.413793?????2/6=.333333??????count???MR??????CMR ratio??1?????????????????Mixed evidence |
| [chapter7_batch3_completion_report.md](<report/chapter7_batch3_completion_report.md>) | 371 | ??kernel?????sandbox??Jupyter???????WinError5?Notebook?????????????DSSI???????????????????ACL????????????????? |
| [chapter7_batch3_three_minute_research_summary.md](<report/chapter7_batch3_three_minute_research_summary.md>) | 21 | Pair B????????????12/29????2/6????count-derived MR??????????? |
| [chapter7_final_temporal_inference_completion.md](<report/chapter7_final_temporal_inference_completion.md>) | 151 | ## ????????????? |
| [chapter7_final_temporal_inference_completion.md](<report/chapter7_final_temporal_inference_completion.md>) | 168 | Pair B??MR??????12/29=.413793?????2/6=.333333??????count???MR??????CMR ratio??1?????????????????Mixed evidence |
| [chapter7_final_temporal_inference_completion.md](<report/chapter7_final_temporal_inference_completion.md>) | 171 | ??kernel?????sandbox??Jupyter???????WinError5?Notebook?????????????DSSI???????????????????ACL????????????????? |
| [chapter7_geographic_case_studies_completion.md](<report/chapter7_geographic_case_studies_completion.md>) | 202 | ## ????????????? |
| [chapter7_geographic_case_studies_completion.md](<report/chapter7_geographic_case_studies_completion.md>) | 219 | Pair B??MR??????12/29=.413793?????2/6=.333333??????count???MR??????CMR ratio??1?????????????????Mixed evidence |
| [chapter7_geographic_case_studies_completion.md](<report/chapter7_geographic_case_studies_completion.md>) | 222 | ??kernel?????sandbox??Jupyter???????WinError5?Notebook?????????????DSSI???????????????????ACL????????????????? |
| [chapter7_final_temporal_inference_completion.md](<finding/assets/taipei_final_temporal_inference_qualification/chapter7_final_temporal_inference_completion.md>) | 151 | ## ????????????? |
| [chapter7_final_temporal_inference_completion.md](<finding/assets/taipei_final_temporal_inference_qualification/chapter7_final_temporal_inference_completion.md>) | 168 | Pair B??MR??????12/29=.413793?????2/6=.333333??????count???MR??????CMR ratio??1?????????????????Mixed evidence |
| [chapter7_final_temporal_inference_completion.md](<finding/assets/taipei_final_temporal_inference_qualification/chapter7_final_temporal_inference_completion.md>) | 171 | ??kernel?????sandbox??Jupyter???????WinError5?Notebook?????????????DSSI???????????????????ACL????????????????? |
| [chapter7_geographic_case_studies_completion.md](<finding/assets/taipei_road_network_geographic_case_studies/chapter7_geographic_case_studies_completion.md>) | 202 | ## ????????????? |
| [chapter7_geographic_case_studies_completion.md](<finding/assets/taipei_road_network_geographic_case_studies/chapter7_geographic_case_studies_completion.md>) | 219 | Pair B??MR??????12/29=.413793?????2/6=.333333??????count???MR??????CMR ratio??1?????????????????Mixed evidence |
| [chapter7_geographic_case_studies_completion.md](<finding/assets/taipei_road_network_geographic_case_studies/chapter7_geographic_case_studies_completion.md>) | 222 | ??kernel?????sandbox??Jupyter???????WinError5?Notebook?????????????DSSI???????????????????ACL????????????????? |

## 附錄I：後期關鍵圖表及解讀索引

圖名取自保存的figure registry，不代表本次重繪或全部重新目視審查。前期圖以附錄D的已執行Notebook與附錄F對應assets圖清單下鑽。沒有經核准的真實資料CI或顯著性星號。

| 圖檔 | 原登錄圖名／解讀主題 |
| --- | --- |
| [F01.png](<finding/assets/taipei_temporal_accident_burden/F01.png>) | 完整T5事故件數與組成：不同持續小時 |
| [F02.png](<finding/assets/taipei_temporal_accident_burden/F02.png>) | 每觀測小時事故件數：日曆標準化，非交通風險 |
| [F03.png](<finding/assets/taipei_temporal_accident_burden/F03.png>) | 道路密度與五時段事故負擔：全時段正向點估計 |
| [F04.png](<finding/assets/taipei_temporal_accident_burden/F04.png>) | 主要道路比例與交會頻率的時間輪廓 |
| [F05.png](<finding/assets/taipei_temporal_accident_burden/F05.png>) | 高齡比：計數與組成的目標及規格均不同 |
| [F06.png](<finding/assets/taipei_temporal_accident_burden/F06.png>) | 平日與週末：依523／208日標準化 |
| [F07.png](<finding/assets/taipei_temporal_accident_burden/F07.png>) | 相對關聯與絕對負擔排序：較大百分比不等於較多件數 |
| [F08.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F08.png>) | 原始時間×位置事故數：未知15件另列 |
| [F09.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F09.png>) | 時間×位置每觀測小時事故件數 |
| [F10.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F10.png>) | 道路密度的時空條件平均百分比 |
| [F11.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F11.png>) | 主要道路比例的時空條件平均百分比 |
| [F12.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F12.png>) | 普通交會頻率的時空條件平均百分比 |
| [F13.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F13.png>) | 路口與非路口的絕對事故負擔 |
| [F14.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F14.png>) | 路口／非路口條件數量比的倍率變化 |
| [F15.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F15.png>) | Count-derived share與原fractional AME：不同目標 |
| [F16.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F16.png>) | J與J+U測量敏感度：完整十類保留 |
| [F17.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F17.png>) | 年度反證：固定道路快照，真年度人口及事故 |
| [F18.png](<finding/assets/taipei_joint_spatiotemporal_accident_burden/F18.png>) | 整合證據與限制：停止主要模型擴充的建議 |
| [F01.png](<finding/assets/taipei_road_network_geographic_case_studies/F01.png>) | 74與63組嚴格候選；先封存四里，之後才讀事故結果 |
| [F02.png](<finding/assets/taipei_road_network_geographic_case_studies/F02.png>) | Pair A：道路環境與原拓樸節點（非實體真值） |
| [F03.png](<finding/assets/taipei_road_network_geographic_case_studies/F03.png>) | Pair A：原S0事故空間分布（同組共同地圖尺度） |
| [F04.png](<finding/assets/taipei_road_network_geographic_case_studies/F04.png>) | Pair A：完整時間件數與組成（小分母不作正式推論） |
| [Poster-Pair-A.png](<finding/assets/taipei_road_network_geographic_case_studies/Poster-Pair-A.png>) | Pair A 整合候選：道路結構、地理與有限觀測（待學生審查） |
| [F05.png](<finding/assets/taipei_road_network_geographic_case_studies/F05.png>) | Pair B：道路環境與原拓樸節點（非實體真值） |
| [F06.png](<finding/assets/taipei_road_network_geographic_case_studies/F06.png>) | Pair B：原S0事故空間分布（同組共同地圖尺度） |
| [F07.png](<finding/assets/taipei_road_network_geographic_case_studies/F07.png>) | Pair B：完整時間件數與組成（小分母不作正式推論） |
| [Poster-Pair-B.png](<finding/assets/taipei_road_network_geographic_case_studies/Poster-Pair-B.png>) | Pair B 整合候選：道路結構、地理與有限觀測（待學生審查） |
| [F08.png](<finding/assets/taipei_road_network_geographic_case_studies/F08.png>) | 案例件數方向相容；Pair B位置比例為混合證據 |
| [F09.png](<finding/assets/taipei_final_temporal_inference_qualification/F09.png>) | Observed Data：全市共同日事故變動（非暴露風險） |
| [F10.png](<finding/assets/taipei_final_temporal_inference_qualification/F10.png>) | Observed Data：原日Score與日曆調整 |
| [F11.png](<finding/assets/taipei_final_temporal_inference_qualification/F11.png>) | Observed Data：三比較影響量的時間相依（無平穩性p值） |
| [F12.png](<finding/assets/taipei_final_temporal_inference_qualification/F12.png>) | Method：共同日期、跨模型covariance與方法名稱 |
| [F13.png](<finding/assets/taipei_final_temporal_inference_qualification/F13.png>) | Synthetic DGP：均值含lognormal期望正規化，三Null目標皆已知0 |
| [F14.png](<finding/assets/taipei_final_temporal_inference_qualification/F14.png>) | Synthetic：Type I Error有限樣本校準 |
| [F15.png](<finding/assets/taipei_final_temporal_inference_qualification/F15.png>) | Synthetic：95%區間Coverage校準；與Null拒絕率近互補 |
| [F16.png](<finding/assets/taipei_final_temporal_inference_qualification/F16.png>) | Synthetic：One-step近似精度，120次非線性參照求解計費 |
| [F17.png](<finding/assets/taipei_final_temporal_inference_qualification/F17.png>) | 四層資格矩陣：數值成功與正式推論資格分開 |
| [F18.png](<finding/assets/taipei_final_temporal_inference_qualification/F18.png>) | Observed原點估計：DIAGNOSTIC_ONLY；不畫假的CI |
| [F19.png](<finding/assets/taipei_final_temporal_inference_qualification/F19.png>) | Observed敏感度：個別正係數不等於路口／非路口相對差異一致 |
| [F20.png](<finding/assets/taipei_final_temporal_inference_qualification/F20.png>) | 全研究有限證據與限制：四海報候選區塊，未核准Finding或最終海報 |
| [Poster-Pair-A.png](<finding/assets/taipei_road_network_geographic_case_studies/Poster-Pair-A.png>) | 最多兩張整合海報候選，並非最終海報；Pair B保留Mixed evidence。 |
| [Poster-Pair-B.png](<finding/assets/taipei_road_network_geographic_case_studies/Poster-Pair-B.png>) | 最多兩張整合海報候選，並非最終海報；Pair B保留Mixed evidence。 |

## 附錄J：文獻與理論讀書紀錄

原文獻的全文可得性、已讀範圍與本案延伸資格以各篇紀錄為準，不將只讀abstract或二手引用描述為定理已完整驗證。本次未重新上網校驗。

| 本機讀書紀錄 | 原標題 |
| --- | --- |
| [unit65b-01-1999.md](<references/unit65b_inference/unit65b-01-1999.md>) | GMM estimation with cross sectional dependence |
| [unit65b-02-2007.md](<references/unit65b_inference/unit65b-02-2007.md>) | HAC estimation in a spatial framework |
| [unit65b-03-2011.md](<references/unit65b_inference/unit65b-03-2011.md>) | Spatial Heteroskedasticity and Autocorrelation Consistent Estimation of Covariance Matrix |
| [unit65b-04-2009.md](<references/unit65b_inference/unit65b-04-2009.md>) | Central limit theorems and uniform laws of large numbers for arrays of random fields |
| [unit65b-05-2006.md](<references/unit65b_inference/unit65b-05-2006.md>) | Resampling methods for spatial regression models under a class of stochastic designs |
| [unit65b-06-2023.md](<references/unit65b_inference/unit65b-06-2023.md>) | Spatial Correlation Robust Inference in Linear Regression and Panel Models |
| [unit65b-07-2022.md](<references/unit65b_inference/unit65b-07-2022.md>) | Spatial Correlation Robust Inference |
| [unit65b-08-2010.md](<references/unit65b_inference/unit65b-08-2010.md>) | The Dependent Wild Bootstrap |
| [unit65b-09-2024.md](<references/unit65b_inference/unit65b-09-2024.md>) | Gaussian Approximation and Spatially Dependent Wild Bootstrap for High-Dimensional Spatial Data |
| [unit65b-10-2023.md](<references/unit65b_inference/unit65b-10-2023.md>) | Bootstrap inference under cross-sectional dependence |
| [unit65b-11-1996.md](<references/unit65b_inference/unit65b-11-1996.md>) | Econometric Methods for Fractional Response Variables With an Application to 401(k) Plan Participation Rates |
| [unit65b-12-2015.md](<references/unit65b_inference/unit65b-12-2015.md>) | Multivariate Fractional Regression Estimation of Econometric Share Models |
| [unit65b-13-2006.md](<references/unit65b_inference/unit65b-13-2006.md>) | The Log of Gravity |
| [unit65b-14-2008.md](<references/unit65b_inference/unit65b-14-2008.md>) | Bootstrap-Based Improvements for Inference with Clustered Errors |

## 附錄K：本次交接文件任務的實際驗證

- 原有PROJECT、report、finding、data/code、data/processed、data/raw、references、deliverable內共**11,406檔**（排除__pycache__）任務前後內容雜湊索引完全一致。
- 比對演算法：按路徑排序，每檔取SHA-256，將`path + space + sha + LF`的UTF-8序列再取SHA-256。前後結果均為`560bab8f193eee48bf01665660e79010ff4c2558f78500817445c71a06f9473d`。
- 新增交付僅本文件；沒有建立新研究結果、另存稽核副檔、修改PROJECT、重執行Notebook或生產helper。
- 主要資料實讀列數／尺寸、核心套件metadata、三批Manifest實際SHA、所有本文本機連結均以只讀方式檢查。
- 未重執行大型分析、模型擬合、MC、GIS、安裝套件或Git寫入。保存結果審查不能代替尚未完成的FullModeB／跨機器／人工研究驗收。
