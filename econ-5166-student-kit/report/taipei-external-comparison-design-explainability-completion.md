# Unit 5.1 — External Comparison Design & Cluster Explainability Completion Report

2026-11-30；繁體中文。Mode A。

**結果：分群形成解釋與外部比較設計本地技術完成。學生的Chapter4九項決策已登錄，Finding02／03附限制正式採用。原456里標籤由固定中心完全重現，九個代表／邊界選取位置涵蓋七個不同里；零fit、無B/C外部群差、無Git寫入。**

三群有實際事故組成差異，分界仍重疊且依方法而變。人口、都市環境與負擔是否不同仍未知；正式統計方法待學生核准，Unit5.2授權False。40項本地技術／範圍條件核對通過，不表示研究假說、理解成效或教師驗收已通過。

## A. Chapter4 Final Approval

### 1. 九項正式核准摘要

學生本次明示接受Chapter4技術及全部限制，採用主／對照、原RouteB結論、名稱、附限制Finding02與03、Chapter5框架及5.1授權。九項以新版本核准生效；不是從單一執行授權推定其餘決策。

### 2. 主模型及對照模型核准

A-M03-K3為主要描述性模型；A-M04-K2為路口導向對照；維持原2024 B-M04-K2優先與B-M04-K3／B-M03-K2必要比較。五原模型指紋一致，沒有新模型或重新選K。

### 3. 正式群組名稱

原標籤0「側撞偏高、深夜偏低型」、1「追撞偏高、路口比例偏低型」、2「追撞偏低、週末偏高型」及原英文名稱正式採用；M04仍依原ID低／高路口。名稱不改數字標籤，也不推論環境／風險。

### 4. Research Finding01–03正式狀態

Finding01原核准Notebook與hash保持。Finding02、03本次正式採用附全部研究限制，核准版JSON保留4.7候選全文與來源SHA。本課FINDING-RULES／stat-analysis要求已執行統計Notebook，未要求每個編號另一本；故在本單元正式Notebook分列02／03章節，銜接4.7已執行證據與新核准附錄，避免無必要重算。

### 5. 既有成果保護

Chapter0–4、raw、原expected hashes及舊Protocol均不改。原4.7 pending狀態是交付當時史料，與本次新核准有效狀態並存。

### 6. 新核准紀錄的版本關係

chapter4_final_student_approval版本1.0的SHA為`75fc1dd6f6b189e94bd4a250ea4db78a8a2087be9bc75a4de1015f2ef3958e29`；引用4.7模型、名稱、Findings與框架原版本。unit51_student_approval只授權5.1，方法核准另為False。

### 7. 教師及全組尚未核准事項

學生核准不等於教授／全體組員已核准；新版題目仍為proposal。本單元DA／DE／PM實際人工工作與審查未有新證據，留待確認。學生轉述教師意見作問題背景，不作教師驗收證明。

### 8. Unit5.1執行授權

technical_ready=True，Chapter4學生最終核准=True，Unit5.1=True。七個負向測試全部拒絕：缺最終核准、模型指紋不符、缺5.1核准、要求5.2、外部B/C比較、Chapter6、重新fit。詳細統計Protocol與5.2／TrackB授權False。

### 9. Git起始狀態

起始main；HEAD與cached origin/main均`14578ccccef16bb04698bb5cd3daa71128d94ed8`；working tree乾淨、stage空、untracked零。實際核對14578cc新增4.6／4.7共104成果及PROJECT，與舊4.7報告當時狀態不同。快取不證明即時遠端push，沒有fetch。

### 10. 固定版本核對

355項固定必要來源逐檔expected SHA一致；Chapter2既有analysis-ready validator五項輸出通過。五model content fingerprints與原矩陣canonical指紋一致。原證據ZIP固定SHA與來源授權依賴繼續保留；未以本次觀測值更新舊expected。

## B. Cluster Explainability

### 11. 為何使用八項事故特徵

A1八項分別提供早／晚尖峰、深夜、週末、路口、追撞、側撞、人車碰撞代理的事故組成資訊。它們不是同一互斥分類，和不必為1，也非八個相互獨立機制；不用事故總數、人口、土地或負擔建群。

### 12. 為何需要平滑與標準化

低有效分母可能產生極端比例，沿原block-compatible (T+alpha)/(N+alpha+beta)平滑；再用原均數／尺度標準化，M03每特徵權重1。Notebook逐欄列實際alpha、beta、m、Scaler及M04權重，沒有重新估計。M04時間每欄2/3、位置8/3、碰撞每欄8/9，乘sqrt(weight)。

### 13. 為何形成三群

原K-means最小化里到本群中心的八維平方距離總和，本次只解釋原結果。K3保留三種不同時間／碰撞組合，K2作較簡潔比較。Silhouette K3=0.124116、K2=0.125136，K3未更明顯分離；不是唯一真K或自然類型。若研究要求清楚自然群，現有證據不足。

### 14. 八項特徵TSS／WSS／BSS

在M03原標準化空間逐欄TSS均約456；總TSS3648、WSS2821.524480、BSS826.475520。逐欄及總量TSS=WSS+BSS成立。原中心與各組成員平均僅浮點容忍差；均值用於描述分解，不是重新fit。完整表一列八欄。

### 15. Feature-level BSS contribution

R=BSS_j/TSS_j，Q=BSS_j/sum(BSS)。例如追撞R44.50%，Q24.55%；兩者不是相同百分比，也非因果或獨立預測重要性。

### 16. 各特徵區分能力排序

Q排序為追撞24.55%、側撞22.56%、人車碰撞代理13.84%、週末10.51%、深夜9.77%、路口9.01%、晚尖峰5.49%、早尖峰4.27%。這是全模型區分的總覽，不能假設每一對群都由同一特徵主導。

### 17. 三組pairwise cluster separation

群0–1中心距離2.363668，主要側撞／追撞／路口；0–2距離2.317749，主要側撞／週末／深夜；1–2距離2.333536，主要追撞／人車代理／路口。每對保存8項平方距離貢獻、原標準中心差、原始pp差、群內SD與重疊。

### 18. 主要群組原始事故輪廓

原0群161里、1群132里、2群163里。側撞原始平均26.274%／14.845%／15.560%；追撞11.426%／18.949%／8.459%；週末19.760%／21.811%／25.981%。全8項mean／SD／median／IQR／P5P95與weighted／smooth見Notebook及cards；原始比例不以標準中心取代。

### 19. M03／M04區分重點差異

共同未加權空間中M03時間／位置／碰撞BSS占30.03%／9.01%／60.96%；M04位置約四分之三。M04另列native加權空間，不能與共同空間混同；較高native Silhouette不代表更能摘要所有面向。

### 20. 群組分布重疊

群內原始SD／IQR／P5P95及既有固定直方圖重疊逐對保留；名稱只反映相對平均特徵，不保證每里每項皆符合。主模型低Silhouette約0.124、19里負值，界線重疊需公開呈現。

### 21. 群中心距離解釋

對456里計到三個原固定中心的實際平方距離，最近中心完全重現原label。較小本群距離表示近中心；本群與次近群距離差小表示分界附近。距離平方與距離、absolute與relative margin分欄，沒有機率校準。

### 22. 逐里assignment margin decomposition

逐特徵Delta=(z-mu_second)^2-(z-mu_assigned)^2；正值支持本群、負值支持次近群。456里加總恰等於平方距離margin，所有8項正負值原樣保存；不除淨差轉為貢獻百分比或歸屬機率。

### 23. 典型行政里

依本群平方距離最小選文北里（群0）、慈祐里（群1）、朝陽里（群2），距離平手以village_id。三里既有固定子樣本一致程度1.0；只代表此實驗一致，不是真實類型機率。

### 24. 高穩定且明確性行政里

先要求既有一致程度>=0.90，再取最大相對歐氏margin，選寶湖里／慈祐里／朝陽里。慈祐與朝陽同時是典型里，按事先規則保留重複，不因已出現就另挑有故事的里。9選取位置共7不同里，沒有B/C選例。

### 25. 邊界行政里

群0北投中央里、群1大安華聲里、群2士林三玉里取最小平方margin，分別0.130727／0.143962／0.009756；既有一致程度0.525／0.625／0.459459。正負支持抵銷或中心接近，名稱不宜強套每一特徵，仍保留原標籤。

### 26. 各群實際指派案例

表三與下方實際案例細節列全部9位置。文北主要側撞、路口、深夜支持本群，但追撞等支持次近群；三玉的多個正負特徵幾乎抵銷，平方淨差僅0.009756。每例的3中心距離、8原始比例／分母、全市／本群平均、正負貢獻、silhouette與一致程度可查JSON與Notebook。

### 27. 逐里可靠性限制

完整原56項A來源品質與方法資訊保留於4.7原資料；本次逐里連接silhouette、原margin、固定抽樣一致程度、最小有效分母及Wilson寬度。主456不排除或重指派；低margin不等於錯分，穩定比例非真歸屬機率，低分母不等於事故必少或不存在。

### 28. 完整三群研究說明卡

三張研究卡各含名稱、人數／占比、全8原始比例與全市差、主要區分、與另兩群差異／重疊、三類實際案例、固定地圖引用、可靠性、禁止過度主張與未驗證外部假說。不用先讀4.1–4.7全部Notebook即可理解三群。

### 29. 如何回答老師疑問

「為何這樣分」由已凍結的八維距離規則及逐欄正負貢獻回答；「有何不同」由原始百分比及每對群不同的區分特徵回答；「是否有研究意義」目前支持有條件的事故組成摘要，尚不能保證環境或負擔也不同。已交付可由既有資料回答的部分，理解成效與教師驗收仍待審閱。

### 30. 須待外部比較才能回答的問題

人口年齡是否不同、道路／分區／設施是否不同、觀測事故負擔是否不同，以及差異是否跨涵蓋與分類規格穩健，都需後續外部比較。不能從「側撞偏高」直接推論商業區、住宅區、高齡或高風險。

## C. External Comparison Design

### 31. Chapter5研究問題

在固定事故組成分類的情況下，不同事故群組是否具有不同人口結構、都市環境及事故負擔特徵？目標是描述差異、衡量幅度、評估分類額外研究價值與方法依賴；不是估計群組的因果效果。

### 32. 研究目標與estimand

主要是固定S0 pooled、原模型標籤下的行政里等權有限母體描述：mean_g(X)-mean_h(X)。每變數缺失時只識別其有效觀測子集，非自動推廣全456。人口加權是居民脈絡、事故分母加權是事故組成、面積加權是領土涵蓋，不能用一套權重回答所有問題。

### 33. 研究假說

H5-1道路／設施、H5-2主要道路／路寬、H5-3人口密度／行穿、H5-4已識別分區、H5-5主要4C、H5-6人口年齡結構。皆non-directional；根據Chapter4輪廓、在本輪外部比較前固定，不稱接觸所有資料前事前註冊；沒有任何假說已證實。

### 34. 主要B1變數

population_density、elderly_ratio、children_ratio；定義、單位、來源／參考年、NA及readiness逐欄保留Registry原metadata。戶籍人口不是事故地點交通暴露人口，年齡比例不作肇事者年齡推論。

### 35. 主要B3變數

osm_road_density、osm_major_road_ratio；既有OSM道路長度／分類口徑與固定面積契約保持，不當作交通量或歷史暴露。

### 36. 補充B2／B3變數

B2住宅／商業／工業／文教／公園綠地observed shares；其他B3號誌、行穿、已標註路寬、500m捷運涵蓋與入口密度共10補充。已識別都市計畫分區非完整精確實際土地使用，2026快照不冒充2024–2025歷史狀態。

### 37. 主要及補充C指標

主要4項為observed_accident_count、injuries_observed_sum、mean_injuries_per_accident、mean_annual_observed_accidents_per_fixed_km2。其他9項C中倍數重表達密度不作另一主要獨立檢驗，死亡兩口徑分開不加總，R20及歷史里界密度依原契約作補充／敏感度。C同事故來源，事故量亦透過平滑及分母影響分類，非完全獨立外部驗證；不是個人風險。

### 38. 變數來源與時間限制

28項主要／補充候選逐欄與正式Registry原定義／單位／來源／年份／限制一致；品質欄僅quality/audit，不能升格主要結果。各來源快照與固定地理契約分開，ModeA不宣稱完整ModeB或跨機器重現。

### 39. 描述統計方法

逐群eligible／valid／missing N、mean／SD、median／Q1Q3／IQR、P5P95／minmax及coverage；pairwise原單位mean差／median差、比例pp、SMD與ECDF／共同bins重疊。SMD分母是樣本數加權合併群內SD；N<2或SD0為NA附原因。此為未執行的外部方法契約。

### 40. 推論目標

區分A固定有限母體描述、B有明確模型／假設的推論、C空間穩健診斷。建議主交付先描述幅度，若推論需另核准目標／相依模型／CI。完整456不是自動iid樣本；p值不是唯一研究價值，不虛構iid平均CI。

### 41. 群間比較方法提案

Welch ANOVA候選處理不等變異平均，KW候選處理秩分布，Games-Howell或預定Welch兩樣本作成對平均，rank效應量作分布描述。這些不自動解決空間相依，KW非一般只測中位數；不能全部跑後挑p最小。確切方法由學生審查後另定，無實際外部檢定。

### 42. 空間相依處理

沿固定Queen權重、三孤立里原ID不造鄰居；之後若授權才做外部變數及模型殘差空間診斷。12區leave-one-district-out描述診斷；只有12群聚的常規SE有小群數問題。若採重抽樣／置換須明定何者可交換、是否保持群大小／局部空間結構及相應虛無；不假設一般標籤置換有效。

### 43. 多重比較政策

若主描述不產生p值，就不強造多重比較結果。若另核准推論，核心B5 omnibus／15pairs、主要C4／12、補充B10／30、補充C扣倍數重表達後另有限家族，敏感度描述為先。建議alpha0.05、主要Holm，探索BH需適用相依條件，BY可候選；全列原始／校正p及效果，不挑顯著群、不回改K／權重。

### 44. 缺失及資料涵蓋政策

主456骨架保留，逐變數判有效／缺失／零，按來源年／規格／涵蓋與品質列報；不全域complete-case、不將缺值補零、不因B2涵蓋刪除其他B1/B3可用里。B2保留已識別／不確定union範圍，不重正規化100%。

### 45. 低可靠性敏感度

有限單因子提案：fixed穩定性>=0.75，0.90補充；原低margin十分位、負silhouette、T5/T10、M04、S1、必要既有歷史里界。主分析不排里；不得全排列成無限規格搜尋或由外部結果選門檻。

### 46. 主模型與對照模型比較規劃

A-M04-K2是相同資料／里上的位置導向對照，非第二獨立確認樣本。固定標籤換外部資料規格，與使用既有敏感度分類配同一外部資料，是兩個不同問題；S1計畫分別列出，不混稱同一種穩健性。

### 47. 外部結果解釋規則

情境A：幅度大且穩健，可增加條件式環境描述價值；B：部分差異且方法／來源依賴，限條件解讀；C：多數差異弱或不穩健，分類對環境區分額外價值有限。任何情境不改已核准模型，後續TrackB只在另獲授權後研究連續直接關聯。

## D. Delivery and Acceptance

### 48. 正式Notebook

正式finding/taipei_external_comparison_design_explainability.ipynb，乾淨DSSI Urban Crash kernel 8code cells、11內嵌PNG、0error；實際前十筆、全實用變數摘要與背景原欄位順序保留。Windows Jupyter連線檔ACL沙箱內失敗，經允許沙箱外啟動既有kernel完成；沒有安裝套件或改環境。

採用本地stat-analysis、data-preparation、maintain-project-context skills，已讀AGENTS、PROJECT、FINDING-RULES、README及統計Notebook範本；沒有另有適用GIS／clustering／visualization skill。此處是固定有限里與模型幾何描述，依明示範圍不補做iid t-test或虛構平均CI；以實際分布與分類可靠性呈現限制。

### 49. 實際圖表

9張新增多面板圖＋2張固定4.7原圖，涵蓋11要求類型。新圖為特徵R／Q、三對中心、實際案例raw、3中心距離、有符號貢獻、典型／邊界可靠性、三研究卡、M03／M04空間比較、形成流程；原圖補raw／全市差及固定地圖。流程是規則示意，其餘皆實際研究數值。

- [八項事故特徵的區分能力：R與Q的分母不同](../finding\assets\taipei_external_comparison_design_explainability\01-feature-separation.png)
- [不同群對以不同特徵區分：固定八維標準化空間](../finding\assets\taipei_external_comparison_design_explainability\02-pairwise-centroid-separation.png)
- [九個選取位置、七個不同里：原始事故比例比較](../finding\assets\taipei_external_comparison_design_explainability\03-representative-raw-profiles.png)
- [代表里到三個原固定中心的距離](../finding\assets\taipei_external_comparison_design_explainability\04-case-centroid-distances.png)
- [正值支持本群，負值支持次近群：保留抵銷而不轉成機率](../finding\assets\taipei_external_comparison_design_explainability\05-signed-assignment-contributions.png)
- [典型與邊界里：分類明確性和分母資訊分開呈現](../finding\assets\taipei_external_comparison_design_explainability\06-typical-boundary-reliability.png)
- [三群研究說明卡：事故特徵、實際案例與尚待驗證事項](../finding\assets\taipei_external_comparison_design_explainability\07-explainable-cluster-cards.png)
- [M03與M04目的不同：共同空間與原加權空間分開比較](../finding\assets\taipei_external_comparison_design_explainability\08-M03-M04-variation-spaces.png)
- [這三群如何形成：實際凍結模型的計算規則](../finding\assets\taipei_external_comparison_design_explainability\09-frozen-cluster-formation.png)
- [原始比例與全市百分點差](../finding\assets\taipei_final_cluster_selection_delivery\03-original-accident-profiles.png)
- [固定456里分群地圖](../finding\assets\taipei_final_cluster_selection_delivery\04-proposed-pooled-cluster-maps.png)

### 50. 機器可讀成果

JSON／CSV.gz可重開：授權、Findings、模型引用、特徵／成對／逐里解釋、選例protocol／cases、cards、metadata／假說、統計／空間／多重比較／敏感度、profile模板、roadmap、獨立驗證、schema與handoff。正式逐里表456列，village_id唯一。

### 51. 獨立驗證

獨立程序用scipy cdist、einsum變異及Python tuple排序核對距離／正負貢獻／R與Q／pp／選例，並核對五模型指紋、metadata、地理456／12／EPSG3826、724舊檔。7人工案例含不同中心距離、正／負貢獻、零margin／等距、零TSS、sqrt權重、選例排序；人工案例非研究證據。

### 52. Model fit calls

Model fit calls=0；KMeans／Ward／Scaler等fit方法被阻擋。原中心、先驗、尺度、權重未改，未重新搜尋K、重新指派正式群、PCA或2025模型fit。

### 53. 是否讀取或比較B／C研究數值

Chapter2既有完整validator可為固定版本／契約檢查讀全表；本單元研究loader以usecols嚴格限制A1／分子／分母與ID，B/C計畫只讀Registry metadata、欄存在及ID骨架。沒有B/C群mean／difference、p值、相關、迴歸或空間研究數值。

### 54. 檔案大小與SHA-256

下方逐檔列bytes及實際SHA。manifest自排除且不含本敘述報告以避免循環，報告另列manifest自身SHA；PROJECT為可變context，不覆寫任何舊expected。所有正式檔案低於25MiB，未改LFS。

### 55. PROJECT.md更新

更新現行最終核准、主／對照／名稱／Finding狀態、新5.1實際證據、老師回饋、方法待核准、Chapter5有限roadmap與5.2未授權、Data Artifacts及貢獻待登錄。4.7段標為交付當時狀態，舊pending資產不修改；原歷史／題目／共同作者／授權／ModeA/B保留。

### 56. 既有成果保護

724個前序檔案（PROJECT唯一授權更新除外）bytes SHA一致；355必要來源expected核對，舊Notebook／Helper／Protocol／模型及raw保持。原ZIP固定依賴、授權限制、Ward停用及年度證據不足未被省略。

### 57. Git最終狀態

最終main，HEAD／cached origin/main仍`14578ccccef16bb04698bb5cd3daa71128d94ed8`，stage空；只有PROJECT修改及5.1新增未追蹤成果。未fetch、stage、commit、push、pull、reset、切分支或其他Git寫入，即時遠端未核對。

### 58. 實際成員貢獻

預定DA詹明翰、DE謝子詮、PM曾翊涵，三共同作者保留。實際本次Codex協助編寫／固定計算／繪圖／方法契約／驗證；本單元成員人工工作及驗收仍待確認，不以Git作者或角色推定。學生核准Chapter4不表示本單元／教授／全組驗收。

### 59. Acceptance逐項

40條逐項本地技術／範圍核對見下表。通過表示指定材料與限制已建立，不表示任何外部假說成立、使用者已充分理解、方法正式核准或教師已驗收。

### 60. Unit5.2交接

unit52_handoff保存原主／對照指紋、來源355pins、正式核准、Findings、核心B5項、計畫與研究限制；local_technical_ready=True，execution_authorized=False。需學生先審閱此方法提案，再另明示5.2執行。

### 61. 尚待學生核准的統計方法

待決定是否維持描述為主、是否做模型推論、具體estimand／方法／CI、依賴處理、Holm／探索FDR家族與alpha、coverage及有限敏感度細則。當前只是可審查提案，不代替學生正式方法決策。

### 62. 是否具備進入Unit5.2的本地技術條件

本地固定資料、模型、原標籤、品質及計畫交接條件具備；方法人工核准及5.2執行授權尚未取得。至Unit5.1停止，未開始5.2、TrackB或Chapter6／7；FullModeB與跨機器重現未驗證。

## 必要摘要表

### 表一：八項事故特徵的區分能力

| Feature | TSS | WSS | BSS | BSS/TSS | BSS contribution | Rank |
| --- | --- | --- | --- | --- | --- | --- |
| 追撞 | 456.000000 | 253.059192 | 202.940808 | 0.445046 | 0.245550 | 1 |
| 側撞 | 456.000000 | 269.514454 | 186.485546 | 0.408960 | 0.225640 | 2 |
| 人車碰撞代理 | 456.000000 | 341.636462 | 114.363538 | 0.250797 | 0.138375 | 3 |
| 週末 | 456.000000 | 369.134325 | 86.865675 | 0.190495 | 0.105104 | 4 |
| 深夜 | 456.000000 | 375.285451 | 80.714549 | 0.177006 | 0.097661 | 5 |
| 路口附近 | 456.000000 | 381.531748 | 74.468252 | 0.163308 | 0.090103 | 6 |
| 晚尖峰 | 456.000000 | 410.636033 | 45.363967 | 0.099482 | 0.054888 | 7 |
| 早尖峰 | 456.000000 | 420.726816 | 35.273184 | 0.077353 | 0.042679 | 8 |

### 表二：三組群間區分特徵

| Comparison | Centroid distance | First distinguishing feature | Second | Third | 原始比例差異（右減左） |
| --- | --- | --- | --- | --- | --- |
| 0 vs1 | 2.363668 | 側撞 | 追撞 | 路口附近 | 側撞 -11.429pp; 追撞 +7.523pp; 路口附近 -11.385pp |
| 0 vs2 | 2.317749 | 側撞 | 週末 | 深夜 | 側撞 -10.714pp; 週末 +6.221pp; 深夜 +4.673pp |
| 1 vs2 | 2.333536 | 追撞 | 人車碰撞代理 | 路口附近 | 追撞 -10.490pp; 人車碰撞代理 +6.681pp; 路口附近 +8.975pp |

### 表三：代表性行政里

| Village | District | Cluster | Case type | 主要指派依據（正貢獻前三） | 次近群 | Margin（平方距離差） | Stability |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 文北里 | 中正區 | 0 | typical | 側撞、路口附近、深夜 | 1 | 3.179442 | 1.000000 |
| 寶湖里 | 內湖區 | 0 | clear | 側撞、週末、晚尖峰 | 2 | 7.158143 | 1.000000 |
| 中央里 | 北投區 | 0 | boundary | 側撞、深夜、早尖峰 | 2 | 0.130727 | 0.525000 |
| 慈祐里 | 松山區 | 1 | typical | 追撞、路口附近、晚尖峰 | 2 | 3.707107 | 1.000000 |
| 慈祐里 | 松山區 | 1 | clear | 追撞、路口附近、晚尖峰 | 2 | 3.707107 | 1.000000 |
| 華聲里 | 大安區 | 1 | boundary | 人車碰撞代理 | 2 | 0.143962 | 0.625000 |
| 朝陽里 | 大同區 | 2 | typical | 人車碰撞代理、追撞、週末 | 1 | 3.743284 | 1.000000 |
| 朝陽里 | 大同區 | 2 | clear | 人車碰撞代理、追撞、週末 | 1 | 3.743284 | 1.000000 |
| 三玉里 | 士林區 | 2 | boundary | 週末、側撞、晚尖峰 | 0 | 0.009756 | 0.459459 |

Margin此表採平方距離差，與原4.2／4.7的歐氏absolute margin不同；兩者完整保存。9位置／7不同里，重複不另選替代。

### 表四：三群研究意義

| Cluster | 主要事故輪廓 | 形成原因的數值解釋 | 群組限制 | 待外部驗證特徵 |
| --- | --- | --- | --- | --- |
| 0 | 側撞偏高、深夜偏低型 | 側撞 26.274%（全市差+7.138pp）; 深夜 6.160%（全市差-2.800pp） | 群界重疊、尺度權重依賴；同模型年度未驗證 | H5-1,H5-6 |
| 1 | 追撞偏高、路口比例偏低型 | 追撞 18.949%（全市差+6.406pp）; 路口附近 53.904%（全市差-7.228pp） | 群界重疊、尺度權重依賴；同模型年度未驗證 | H5-2,H5-6 |
| 2 | 追撞偏低、週末偏高型 | 追撞 8.459%（全市差-4.084pp）; 週末 25.981%（全市差+3.404pp） | 群界重疊、尺度權重依賴；同模型年度未驗證 | H5-3,H5-4,H5-6 |

### 表五：外部研究假說

| Hypothesis | Cluster comparison | Variable | Expected direction | Rationale | Priority | Limitations |
| --- | --- | --- | --- | --- | --- | --- |
| H5-1 | 0 vs1/2 | osm_road_density, osm_major_road_ratio, observed_signal_location_density, crosswalk_area_ratio | non-directional | 側撞26.274%，群1為14.845%；路口是描述之一，主模型Location BSS僅9.01%。 | core_road_supplementary_facilities | Chapter4後形成；未執行，非因果／前資料註冊 |
| H5-2 | 1 vs0/2 | osm_major_road_ratio, median_annotated_road_width | non-directional | 群1追撞18.949%，群0為11.426%、群2為8.459%。 | core_road_supplementary_width | Chapter4後形成；未執行，非因果／前資料註冊 |
| H5-3 | 2 vs0/1 | population_density, crosswalk_area_ratio | non-directional | 群2人車碰撞代理13.487%，群0為9.343%、群1為6.806%。 | core_population_supplementary_facilities | Chapter4後形成；未執行，非因果／前資料註冊 |
| H5-4 | 2 vs0/1 | residential_observed_share, commercial_observed_share, industrial_observed_share, educational_observed_share, park_green_observed_share | non-directional | 群2週末25.981%，群0為19.760%、群1為21.811%。 | supplementary | Chapter4後形成；未執行，非因果／前資料註冊 |
| H5-5 | omnibus; all3pairs | observed_accident_count, injuries_observed_sum, mean_injuries_per_accident, mean_annual_observed_accidents_per_fixed_km2 | non-directional | 事故比例不表示事故量；四項負擔以正式C契約衡量。 | primary_C | Chapter4後形成；未執行，非因果／前資料註冊 |
| H5-6 | omnibus; all3pairs | elderly_ratio, children_ratio | non-directional | 內部事故組成不足以推論人口年齡；此為外部待驗證問題。 | primary_B | Chapter4後形成；未執行，非因果／前資料註冊 |

### 表六：統計分析契約

| Analysis purpose | Estimand | Proposed method | Assumptions | Limitations | Approval status |
| --- | --- | --- | --- | --- | --- |
| 外部描述差異 | 有效觀測里等權mean_g-mean_h | 原單位／pp、SD／IQR／ECDF／SMD | 固定分類與有效涵蓋契約 | 缺失子集不自動代表456 | 方法待學生核准 |
| 平均值推論候選 | 另定模型母體平均差 | Welch ANOVA／預定Welch pairwise或Games-Howell | 獨立或有效相依模型；允許不等變異 | 未解決空間；不全部搜尋 | Pending |
| 分布推論候選 | 秩／分布差 | KW、rank effect size | 獨立或有效相依設計；同形才可只談median | 不是自動空間穩健 | Pending |
| 空間穩健 | 明定依賴下的不確定性 | LODO描述；另議block／robust uncertainty | 交換性與區塊／小群數假設先定 | 12區；孤立里；無自動有效置換 | Pending |
| 多重比較 | 預定有限B／C家族 | 主要Holm；探索BH條件式 | 基礎p值有效；家族先固定 | 主描述不強造p值；不只挑顯著 | Pending |

### 表七：Chapter5單元規劃

| Unit | Research objective | Variables | Required outputs | Authorization |
| --- | --- | --- | --- | --- |
| 5.1 | External Comparison Design & Cluster Explainability | DatasetA +B/C metadata | Explainability, hypotheses, method proposals | True |
| 5.2 | Population & Road Network Comparison | B1 core + B3 roads | Coverage, full raw-scale contrasts/effect sizes | False |
| 5.3 | Land Use & Transportation Facilities | B2 and supplementary B3 | Partial-coverage profiles and limitations | False |
| 5.4 | Accident Burden Comparison | Primary4C + bounded supplementaryC | Observed burden profiles; separate fatality windows | False |
| 5.5 | External Comparison Robustness | Fixed finite sensitivity plan | Uncertainty/spatial/measurement sensitivity | False |
| 5.6 | External Profiles & Research Findings | Verified5.2–5.5 evidence | Qualified external profiles and findings for review | False |

### 表八：最終狀態

| Status | Result |
| --- | --- |
| Chapter4 student final approval | True |
| Primary model | A-M03-K3 |
| Comparison model | A-M04-K2 |
| Final cluster naming approval | True |
| Research Finding01 | Approved原版保持 |
| Research Finding02 | Approved with qualifications |
| Research Finding03 | Approved with qualifications |
| Chapter5 framework approval | True |
| Unit5.1 execution authorization | True |
| Cluster explainability | 本地技術完成；理解成效／人工驗收待審查 |
| External comparison protocol | 提案完成；正式方法待學生核准 |
| External B/C comparison | 未執行 |
| Model fit calls | 0 |
| Unit5.2 execution authorization | False |
| TrackB execution authorization | False |
| Full ModeB reproduction | 未驗證；原ZIP與授權依賴保留 |
| Teacher and whole-team approval | 待確認 |
| Unit5.1 human review | 待確認 |
| Git Commit／Push | 未由Codex執行 |

## 實際案例補充數值

下表為原固定模型的實際案例，距離是歐氏距離；完整8個有符號貢獻及分母在JSON／Notebook。

| Village／type | Village ID | d0 | d1 | d2 | 歐氏absolute margin | relative margin | min denominator | silhouette | 反向支持特徵 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 文北里/typical | 6300500029 | 0.963732 | 2.026875 | 2.651779 | 1.063143 | 0.524523 | 72 | 0.179172 | 追撞、人車碰撞代理、早尖峰 |
| 寶湖里/clear | 6301000039 | 1.051395 | 3.221587 | 2.874643 | 1.823249 | 0.634252 | 219 | 0.319692 | 追撞 |
| 中央里/boundary | 6301200022 | 1.961945 | 3.217067 | 1.994983 | 0.033037 | 0.016560 | 78 | 0.044014 | 晚尖峰、人車碰撞代理、週末 |
| 慈祐里/typical | 6300100018 | 2.347413 | 0.948744 | 2.146444 | 1.197700 | 0.557993 | 238 | 0.222634 | 側撞、深夜、週末 |
| 慈祐里/clear | 6300100018 | 2.347413 | 0.948744 | 2.146444 | 1.197700 | 0.557993 | 238 | 0.222634 | 側撞、深夜、週末 |
| 華聲里/boundary | 6300300054 | 2.802993 | 2.412815 | 2.442465 | 0.029651 | 0.012140 | 110 | 0.023744 | 追撞、晚尖峰、週末 |
| 朝陽里/typical | 6300600006 | 2.187625 | 2.153269 | 0.945138 | 1.208132 | 0.561069 | 78 | 0.157189 | 深夜、早尖峰 |
| 朝陽里/clear | 6300600006 | 2.187625 | 2.153269 | 0.945138 | 1.208132 | 0.561069 | 78 | 0.157189 | 深夜、早尖峰 |
| 三玉里/boundary | 6301100033 | 2.604913 | 3.354165 | 2.603040 | 0.001873 | 0.000719 | 121 | -0.025428 | 人車碰撞代理、深夜、路口附近 |

| Village／type | 早尖峰 | 晚尖峰 | 深夜 | 週末 | 路口附近 | 追撞 | 側撞 | 人車碰撞代理 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 文北里/typical | 15.278% | 15.278% | 6.944% | 19.444% | 66.667% | 16.667% | 26.389% | 6.944% |
| 寶湖里/clear | 17.808% | 18.265% | 5.936% | 18.265% | 65.297% | 8.219% | 26.941% | 9.589% |
| 中央里/boundary | 16.667% | 8.974% | 6.410% | 23.077% | 69.231% | 10.256% | 25.641% | 14.103% |
| 慈祐里/typical | 14.706% | 15.546% | 11.345% | 23.950% | 51.681% | 17.647% | 19.328% | 9.244% |
| 慈祐里/clear | 14.706% | 15.546% | 11.345% | 23.950% | 51.681% | 17.647% | 19.328% | 9.244% |
| 華聲里/boundary | 9.091% | 10.909% | 12.727% | 25.455% | 59.091% | 12.727% | 24.545% | 4.545% |
| 朝陽里/typical | 14.103% | 12.821% | 8.974% | 26.923% | 58.974% | 12.821% | 19.231% | 14.103% |
| 朝陽里/clear | 14.103% | 12.821% | 8.974% | 26.923% | 58.974% | 12.821% | 19.231% | 14.103% |
| 三玉里/boundary | 17.355% | 11.570% | 4.959% | 27.273% | 78.512% | 9.091% | 16.529% | 5.785% |

## Acceptance逐項核對

| # | 驗收條件 | 狀態 | 實際證據與限制 |
| --- | --- | --- | --- |
| 1 | Chapter 4 九項最終核准正確登錄 | 通過（本地技術／範圍） | chapter4_final_student_approval：九決策True；原4.7pending檔原封保留。 |
| 2 | Research Finding 02、03 正式採用程序完成 | 通過（本地技術／範圍） | approved_finding_registry與02／03核准wrapper；本單元Notebook各列正式章節，保留全部原數值／反證。 |
| 3 | 前序固定成果及歷史紀錄完整保留 | 通過（本地技術／範圍） | 355必要來源hash、724前序檔案逐檔一致；PROJECT是唯一授權更新的舊檔。 |
| 4 | Unit 5.1 授權閘門及負向測試通過 | 通過（本地技術／範圍） | execution_readiness：7個負向案例全拒絕；5.2、B/C比較、6及fit仍拒絕。 |
| 5 | 最終主模型及對照模型指紋一致 | 通過（本地技術／範圍） | 五模型canonical核對；明列主／對照及B優先三項expected model fingerprints。 |
| 6 | 正式群組名稱維持不變 | 通過（本地技術／範圍） | 正式名稱逐字對4.7原提案；採用狀態由新核准附錄生效。 |
| 7 | 456 里原始群組標籤完整保留 | 通過（本地技術／範圍） | 456列村里唯一ID，最近原中心逐里完全重現原主標籤。 |
| 8 | 無模型重新擬合 | 通過（本地技術／範圍） | fit guard啟用；只讀原中心／先驗／Scaler／權重，model_fit_calls=0。 |
| 9 | 八項事故特徵變異拆解正確 | 通過（本地技術／範圍） | 八特徵及M04 native／共同未加權空間逐項獨立公式核對。 |
| 10 | TSS/WSS/BSS 恆等式成立 | 通過（本地技術／範圍） | TSS=WSS+BSS，原中心與成員均值差在既定容忍內；無重新擬合。 |
| 11 | BSS/TSS 與 BSS contribution 明確區分 | 通過（本地技術／範圍） | R的分母為各特徵TSS；Q為全部特徵BSS總和，圖01及數值表分列。 |
| 12 | 三組群間中心距離拆解正確 | 通過（本地技術／範圍） | 3對平方距離、逐欄貢獻及原始pp差獨立核驗。 |
| 13 | 逐里群中心距離正確 | 通過（本地技術／範圍） | 456×3原中心距離與scipy cdist逐項一致。 |
| 14 | 逐里 feature-wise margin decomposition 正確 | 通過（本地技術／範圍） | 456×8有符號貢獻及加總等於平方margin；未正規化為機率。 |
| 15 | 原始標籤可由固定中心重現 | 通過（本地技術／範圍） | 固定官方矩陣與原中心重現原labels／inertia，0fit。 |
| 16 | 代表性行政里選取規則可重現 | 通過（本地技術／範圍） | 事先固定protocol；獨立Python tuple排序重現9選取位置／7不同里。 |
| 17 | 邊界行政里解釋完整 | 通過（本地技術／範圍） | 中央／華聲／三玉完整8比例、3中心距離、正負貢獻與可靠性並列；不重指派。 |
| 18 | 三群具有直觀且具數值依據的說明 | 通過（本地技術／範圍） | 三說明卡、原始比例／全市差／成對差／分布重疊／實例／限制。 |
| 19 | M03 與 M04 研究意義明確區分 | 通過（本地技術／範圍） | M03多面向、M04位置導向；M04原加權與共同空間分開。 |
| 20 | 已回應老師對分群意義的要求中可由既有資料回答的部分 | 通過（本地技術／範圍） | 以固定幾何、原始比例及典型／邊界實例回應可回答部分；學生是否更易理解及教師驗收仍待實際審閱。 |
| 21 | 內部輪廓與外部研究價值明確區分 | 通過（本地技術／範圍） | 形成解釋／內部輪廓已做；外部差異只規劃，profile模板全部外部格not_evaluated。 |
| 22 | 外部研究假說及適用限制完整 | 通過（本地技術／範圍） | H5-1至H5-6，非方向性；Chapter4後形成、此次外部比較前固定，非接觸資料前註冊。 |
| 23 | 核心五項 B 變數契約正確 | 通過（本地技術／範圍） | 三B1＋兩道路核心逐欄與正式Registry metadata完全相同。 |
| 24 | 建議四項主要 C 指標契約完整 | 通過（本地技術／範圍） | 四主要C；累計／年均密度倍數不作兩個主要獨立檢驗，兩死亡口徑分開。 |
| 25 | 補充變數及來源品質限制完整 | 通過（本地技術／範圍） | 28候選metadata及品質／敏感度附表；B2部分識別、B3快照及戶籍非暴露限制。 |
| 26 | 行政里等權及其他加權目標明確區分 | 通過（本地技術／範圍） | 等里主要estimand，人口／事故／面積加權目標分別說明。 |
| 27 | 描述性統計及效果量契約完整 | 通過（本地技術／範圍） | 有效／缺失N、raw差、SD／IQR、ECDF／重疊；SMD分母與零SD／不足N規則。 |
| 28 | 推論目標及統計方法假設完整 | 通過（本地技術／範圍） | 有限母體／模型推論／空間穩健分開；正式方法仍pending，沒有執行外部檢定。 |
| 29 | 多重比較家族及政策提案完整 | 通過（本地技術／範圍） | 核心B5／15、主要C4／12、補充及敏感度分家族；Holm／探索BH提案，alpha待核准。 |
| 30 | 空間相依方法提案完整 | 通過（本地技術／範圍） | 原Queen圖及孤立里、12區限制、LODO及交換性／置換限制；無B/C空間診斷。 |
| 31 | 缺失及資料涵蓋政策完整 | 通過（本地技術／範圍） | 逐變數有效子集、NA≠0、部分涵蓋與來源年；無全域complete-case刪里／補零。 |
| 32 | 分類不確定性敏感度規劃完整 | 通過（本地技術／範圍） | 固定有限單因子計畫；0.75／0.90、margin／silhouette／T5T10／M04／S1分開。 |
| 33 | 三種可能外部研究結果的解讀規則完整 | 通過（本地技術／範圍） | A強且穩健、B部分條件、C弱／不穩健三情境；所有情境禁止回頭改模。 |
| 34 | 未計算實際外部群組差異 | 通過（本地技術／範圍） | 分析loader只取A與ID；B/C只metadata、欄存在、ID與既有完整契約validator，無群平均或檢定。 |
| 35 | 未執行 Track B | 通過（本地技術／範圍） | TrackB execution_authorized=False，無相關／迴歸。 |
| 36 | Notebook 乾淨 kernel 執行完成 | 通過（本地技術／範圍） | 乾淨DSSI Urban Crash：8 code cells、11內嵌PNG、0error。Windows ACL需沙箱外既有kernel啟動，無安裝。 |
| 37 | 獨立數值驗證通過 | 通過（本地技術／範圍） | 獨立cdist／variance／原始比例／排序／metadata／地理／724舊檔，7人工案例及7閘門負向案例通過。 |
| 38 | 正式成果及 manifest 完整 | 通過（本地技術／範圍） | 逐檔bytes／SHA manifest；Notebook、機器契約、圖、schema及報告齊備，無HTML要求。 |
| 39 | PROJECT.md 正確更新 | 通過（本地技術／範圍） | 現行焦點、核准附錄、Findings、5.1證據、Data Artifacts與有限計畫更新；歷史保留。 |
| 40 | Unit 5.2 交接完整且執行授權為 False | 通過（本地技術／範圍） | unit52_handoff具備本地固定資料／模型條件，正式方法待學生核准；5.2execution=False。 |

## 官方方法文件

這些是尚未執行之方法提案的官方適用條件來源；不是B/C研究結果或教師核准。

- [SciPy Welch ANOVA](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html)：不等變異平均比較仍有獨立性假設。
- [SciPy Kruskal-Wallis](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kruskal.html)：獨立樣本秩檢定；不自動處理空間相依。
- [SciPy Games-Howell](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.tukey_hsd.html)：不等變異成對平均候選。
- [Statsmodels多重比較](https://www.statsmodels.org/stable/generated/statsmodels.stats.multitest.multipletests.html)：Holm及BH／BY選項；不修復無效基礎p值。

## 正式檔案大小及SHA-256

| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [PROJECT.md](../PROJECT.md) | 322304 | `59f139dfdfc3bdf63e4ee022112db4859487c21bee1884b5bfc816ff307e8e8b` |
| [finding/assets/taipei_external_comparison_design_explainability/01-feature-separation.png](../finding/assets/taipei_external_comparison_design_explainability/01-feature-separation.png) | 110537 | `615fa5afb7f5623be242a039398224fb2dd22295ce0f08e3557067e459e05223` |
| [finding/assets/taipei_external_comparison_design_explainability/02-pairwise-centroid-separation.png](../finding/assets/taipei_external_comparison_design_explainability/02-pairwise-centroid-separation.png) | 134247 | `82dd0db21fad1016226ae1bb071f01d57de29e17227bb8f74ed2bad11db30f54` |
| [finding/assets/taipei_external_comparison_design_explainability/03-representative-raw-profiles.png](../finding/assets/taipei_external_comparison_design_explainability/03-representative-raw-profiles.png) | 736084 | `0d6073ad94e6f3b6e541752d6055aac33176fa70c10790713e85cf83074d484f` |
| [finding/assets/taipei_external_comparison_design_explainability/04-case-centroid-distances.png](../finding/assets/taipei_external_comparison_design_explainability/04-case-centroid-distances.png) | 225378 | `944ddd4b15610714e9b3a67b1dbcc909dc0272a3b745900fa23178bbdfe5592b` |
| [finding/assets/taipei_external_comparison_design_explainability/05-signed-assignment-contributions.png](../finding/assets/taipei_external_comparison_design_explainability/05-signed-assignment-contributions.png) | 342834 | `7f502cbfbb35d979102bd159628eb1d667159e7fd4d1a548d80bd2f86ac0ab91` |
| [finding/assets/taipei_external_comparison_design_explainability/06-typical-boundary-reliability.png](../finding/assets/taipei_external_comparison_design_explainability/06-typical-boundary-reliability.png) | 161290 | `d6327415a06c6fec40dfb716b64e937260b1b3da63596beddefe332b1a21a3ee` |
| [finding/assets/taipei_external_comparison_design_explainability/07-explainable-cluster-cards.png](../finding/assets/taipei_external_comparison_design_explainability/07-explainable-cluster-cards.png) | 653361 | `0ee85fa998a4660fa0acce1a097745a17699d0cf1ff21cf7cf6a60065dd48c4d` |
| [finding/assets/taipei_external_comparison_design_explainability/08-M03-M04-variation-spaces.png](../finding/assets/taipei_external_comparison_design_explainability/08-M03-M04-variation-spaces.png) | 112381 | `707a6a242aa687ea5a13abc15160eac7c8916891ebc735e1b7b78be856d529e0` |
| [finding/assets/taipei_external_comparison_design_explainability/09-frozen-cluster-formation.png](../finding/assets/taipei_external_comparison_design_explainability/09-frozen-cluster-formation.png) | 187794 | `3bf922f9fce160be77bf68b56eb3425478c87f731b8e7d70d5a3f776ddabe59c` |
| [finding/assets/taipei_external_comparison_design_explainability/analysis_ready_validation.json](../finding/assets/taipei_external_comparison_design_explainability/analysis_ready_validation.json) | 23977 | `d945ba9a1d11a98b0edc8c739cea59a26c940b4a709289c9ffa4a40aecbe6b8d` |
| [finding/assets/taipei_external_comparison_design_explainability/analysis_variable_summary.json](../finding/assets/taipei_external_comparison_design_explainability/analysis_variable_summary.json) | 42269 | `e497e34ef35a7f7df6fa5d33639661d4aecf0e708cfbba41d571baffc5dd7ea5` |
| [finding/assets/taipei_external_comparison_design_explainability/approved_cluster_model_references.json](../finding/assets/taipei_external_comparison_design_explainability/approved_cluster_model_references.json) | 2386 | `fcbcc5502625cb895c8d2cb8d9bc451e1be94047496c9eba4642669c78870e0f` |
| [finding/assets/taipei_external_comparison_design_explainability/approved_finding_registry.json](../finding/assets/taipei_external_comparison_design_explainability/approved_finding_registry.json) | 480257 | `571c8db1ded528b85d809f8009c5694bf086c1a2f7b950b052aa0b303300d6f6` |
| [finding/assets/taipei_external_comparison_design_explainability/chapter4_final_student_approval.json](../finding/assets/taipei_external_comparison_design_explainability/chapter4_final_student_approval.json) | 3819 | `75fc1dd6f6b189e94bd4a250ea4db78a8a2087be9bc75a4de1015f2ef3958e29` |
| [finding/assets/taipei_external_comparison_design_explainability/chapter5_hypothesis_registry.json](../finding/assets/taipei_external_comparison_design_explainability/chapter5_hypothesis_registry.json) | 6592 | `338f5f4a787eadf2dac31add085a34d852c7f260a576f2a5ca057e9c39e9d5ee` |
| [finding/assets/taipei_external_comparison_design_explainability/chapter5_roadmap.json](../finding/assets/taipei_external_comparison_design_explainability/chapter5_roadmap.json) | 1629 | `5f2df173328bbfb2f2adc86af9553c1b1fbe5576985e4926704550831af5b82f` |
| [finding/assets/taipei_external_comparison_design_explainability/chapter5_variable_registry.json](../finding/assets/taipei_external_comparison_design_explainability/chapter5_variable_registry.json) | 410033 | `14e235f22e7d961188f4e8ab1506cc52e3303f798415bfbb0a84b4c5ac12c3a9` |
| [finding/assets/taipei_external_comparison_design_explainability/cluster_explainability_cards.json](../finding/assets/taipei_external_comparison_design_explainability/cluster_explainability_cards.json) | 66691 | `b18eb523b479387a1287828701ce6b01b1962016e2e35a5039983f28b444a31f` |
| [finding/assets/taipei_external_comparison_design_explainability/cluster_feature_separation.json](../finding/assets/taipei_external_comparison_design_explainability/cluster_feature_separation.json) | 16611 | `068fd037d58e2a761b2a4014524c175f8a8abb99ff64dbae3e900d76767df88f` |
| [finding/assets/taipei_external_comparison_design_explainability/execution_readiness.json](../finding/assets/taipei_external_comparison_design_explainability/execution_readiness.json) | 56435 | `b3edfb280d10224ed9a4ff2b6330540e187ce4da95156acce1c5d454010d7c33` |
| [finding/assets/taipei_external_comparison_design_explainability/external_comparison_analysis_protocol.json](../finding/assets/taipei_external_comparison_design_explainability/external_comparison_analysis_protocol.json) | 5530 | `dde2c9772b00203b24e23f7a1080843b873984cd713bd4c887d9f78deea7d123` |
| [finding/assets/taipei_external_comparison_design_explainability/external_interpretation_scenarios.json](../finding/assets/taipei_external_comparison_design_explainability/external_interpretation_scenarios.json) | 981 | `58ac611eff90d2936f541cf7672781632e1d1c8d83c2151075f0b86142ed24b3` |
| [finding/assets/taipei_external_comparison_design_explainability/external_profile_template.json](../finding/assets/taipei_external_comparison_design_explainability/external_profile_template.json) | 4420 | `b12cba2520f1cf1e57d9ac9e74c0e034177f7a9cfef6bd89def450fd92f42171` |
| [finding/assets/taipei_external_comparison_design_explainability/external_sensitivity_plan.json](../finding/assets/taipei_external_comparison_design_explainability/external_sensitivity_plan.json) | 1646 | `c2f93e10ae6ff00411430de068c60b0534768e30bb3ec603044cda7e557751de` |
| [finding/assets/taipei_external_comparison_design_explainability/figure_manifest.json](../finding/assets/taipei_external_comparison_design_explainability/figure_manifest.json) | 4479 | `6526c5065fa88efc170d1fefacdce00410c808ce18bb046d09c76a32c5c66f32` |
| [finding/assets/taipei_external_comparison_design_explainability/multiple_comparison_plan.json](../finding/assets/taipei_external_comparison_design_explainability/multiple_comparison_plan.json) | 3333 | `f9a14bcadc5f40fac41a69a68b7dd026b94693aab04073272d35d7c643bfe6f5` |
| [finding/assets/taipei_external_comparison_design_explainability/notebook_execution_validation.json](../finding/assets/taipei_external_comparison_design_explainability/notebook_execution_validation.json) | 258 | `e6d7944d8e5216a78706c662cea0f94126add95c3320132bfe0da7075b7fa6d9` |
| [finding/assets/taipei_external_comparison_design_explainability/notebook_input_bindings.json](../finding/assets/taipei_external_comparison_design_explainability/notebook_input_bindings.json) | 60904 | `a657eeda7e0983ac2edff28da36a3b830de6e131a6778e3f431cb4fa4b14d15f` |
| [finding/assets/taipei_external_comparison_design_explainability/pairwise_cluster_separation.json](../finding/assets/taipei_external_comparison_design_explainability/pairwise_cluster_separation.json) | 7234 | `fc4d33d6225bd63c63555d3e9451c6d2e84248c3cd2bffed11fd08b635416678` |
| [finding/assets/taipei_external_comparison_design_explainability/representative_case_selection_protocol.json](../finding/assets/taipei_external_comparison_design_explainability/representative_case_selection_protocol.json) | 795 | `61ffa6f50b3784037e49447627450a979b2c76b83598c8ef6910b4c0685e2c5d` |
| [finding/assets/taipei_external_comparison_design_explainability/representative_village_cases.json](../finding/assets/taipei_external_comparison_design_explainability/representative_village_cases.json) | 21848 | `a94b6638dd87c01c9ee3b79edf496f54e6a1e1da7c1c70a30c3aba1cd2478648` |
| [finding/assets/taipei_external_comparison_design_explainability/research_finding_02_approved.json](../finding/assets/taipei_external_comparison_design_explainability/research_finding_02_approved.json) | 276248 | `3da2bf1e6bb3541e6f050efc70ca1e61576ee0ff1e7043a37b73384b8d0a20cc` |
| [finding/assets/taipei_external_comparison_design_explainability/research_finding_03_approved.json](../finding/assets/taipei_external_comparison_design_explainability/research_finding_03_approved.json) | 151190 | `958840611133579d1803f6637194f41598a32d02991f89e85cd412d111e174a3` |
| [finding/assets/taipei_external_comparison_design_explainability/spatial_inference_plan.json](../finding/assets/taipei_external_comparison_design_explainability/spatial_inference_plan.json) | 1782 | `d24f93180b69f3fdd0e58ace9352fefa30e1aae2b83e2ed82bc3344b3c28c029` |
| [finding/assets/taipei_external_comparison_design_explainability/unit51_acceptance_review.json](../finding/assets/taipei_external_comparison_design_explainability/unit51_acceptance_review.json) | 10995 | `cf7b5d94563ef80b59e58599b1514c2b0679973b8d35d107c8e70c5f8d84ffe8` |
| [finding/assets/taipei_external_comparison_design_explainability/unit51_delivery_scope.json](../finding/assets/taipei_external_comparison_design_explainability/unit51_delivery_scope.json) | 7483 | `7fe1764de3f3325cae8f75b9d322d89bbb77c9d8bdaed0c13fae4bfa1b8d8456` |
| [finding/assets/taipei_external_comparison_design_explainability/unit51_execution_protocol_v1.json](../finding/assets/taipei_external_comparison_design_explainability/unit51_execution_protocol_v1.json) | 906 | `d9bec18c177d82f2c00efeba5e26ba696fe844e615720306749047b12731a7e9` |
| [finding/assets/taipei_external_comparison_design_explainability/unit51_reproducibility.json](../finding/assets/taipei_external_comparison_design_explainability/unit51_reproducibility.json) | 2944 | `b4f5c7115d43da7552e4ab67b14e1b76071c723c75972199426eac99fc02fceb` |
| [finding/assets/taipei_external_comparison_design_explainability/unit51_student_approval.json](../finding/assets/taipei_external_comparison_design_explainability/unit51_student_approval.json) | 503 | `1edf5d556c1a4e1ae295bfa7b2e94b3a2a35bcd23e099dca5ae50125c6daef75` |
| [finding/assets/taipei_external_comparison_design_explainability/unit52_handoff.json](../finding/assets/taipei_external_comparison_design_explainability/unit52_handoff.json) | 57135 | `54e4bd124d1f3123c5ba4a6b6c354752ac5aa5af153a61c74c08605cd9ed249c` |
| [finding/assets/taipei_external_comparison_design_explainability/village_assignment_explanation_schema.json](../finding/assets/taipei_external_comparison_design_explainability/village_assignment_explanation_schema.json) | 8410 | `d3686c3663872680be40424bcc70653850f158706691238b5592e2f2c44fc54c` |
| [finding/assets/taipei_external_comparison_design_explainability/village_assignment_explanations.csv.gz](../finding/assets/taipei_external_comparison_design_explainability/village_assignment_explanations.csv.gz) | 186560 | `532c04278cf9fc71c00720f5f3f789aaee820141221fc4f7708771d2a2f0c27e` |
| [finding/assets/taipei_external_comparison_design_explainability/workspace_preflight.json](../finding/assets/taipei_external_comparison_design_explainability/workspace_preflight.json) | 110572 | `1366bd6be6f7e438337de2b342ba9a976dfbd12e2692031c7f0128b2d0c5810e` |
| [finding/taipei_external_comparison_design_contracts.py](../finding/taipei_external_comparison_design_contracts.py) | 25477 | `e7da22e821c76dc1e0048aef6e99a51bd839cf0238a19da0db171ceed46674e3` |
| [finding/taipei_external_comparison_design_explainability.ipynb](../finding/taipei_external_comparison_design_explainability.ipynb) | 4957139 | `dd5338698f585bc18a5d6a5cd34453bd683b2650fcd4d951cbc10342abac37d0` |
| [finding/taipei_external_comparison_design_explainability_plots.py](../finding/taipei_external_comparison_design_explainability_plots.py) | 9601 | `7e69880d82a80f68ffedd52d19412ce4325a096e19c6119289ff926589715f15` |
| [finding/taipei_external_comparison_design_explainability_support.py](../finding/taipei_external_comparison_design_explainability_support.py) | 12446 | `66a2477eed374e7ad4760b7ec3c77b97fce9eca33f7512365e750dd125e9b355` |
| [finding/validate_taipei_external_design_execution.py](../finding/validate_taipei_external_design_execution.py) | 61517 | `b122115cdcbfa0ae8ca4cf3145652f156c2809916e1935c10b23bf0f15e7014c` |
| [finding/verify_taipei_external_comparison_design.py](../finding/verify_taipei_external_comparison_design.py) | 10449 | `c47d533396a038e6afcfea84c77fcf91305c2692c650f20993c765bf8f26e54c` |
| [finding\assets\taipei_external_comparison_design_explainability\delivery_manifest.json](../finding\assets\taipei_external_comparison_design_explainability\delivery_manifest.json) | 13374 | `b8f34b670f6ffb5466da4d5c383e33ab5bbf652a3e0200fe1bdaea616ebca731` |

## 學生交付與停止點

請檢閱本報告、Notebook、三說明卡、實際案例及PROJECT diff，先審查外部統計方法，再另行明示Unit5.2授權。方法提案不代表假說成立。實際成員在VS Code自行stage、commit、push；建議訊息：`Complete Unit 5.1 cluster explainability and external comparison design`。本次無Git寫入，停止Unit5.1，不自動開始5.2或TrackB。
