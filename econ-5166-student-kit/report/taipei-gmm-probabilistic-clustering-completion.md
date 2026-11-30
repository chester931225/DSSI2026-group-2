# Unit 5.1A — Probabilistic Clustering & Soft Membership Analysis Completion Report

2026-11-30；繁體中文。Mode A。

**結果：20組GMM基準與Hard／Soft分析本地技術完成；168次GMM擬合、1600個EM起點，正式K-means重擬0。Diagonal K3為主要比較候選，Raw／EB及擬合擾動有實質敏感，建議OptionC僅作不確定性診斷。**

三玉里後驗0.389／0.475／0.136、H約0.903。GMM採用、Finding04、詳細外部方法與Unit5.2仍待學生決策；無B/C外部數值比較、GMM跨年度、TrackB或Git寫入。65項本地技術／範圍條件核對通過，不代表研究假說、方法優越性或教師人工驗收通過。

## A. Execution Context

### 1. 本次執行摘要

完成GMM機率式分群、Soft membership、Hard／Soft事故輪廓、既有及新增案例、初始化／50子樣本／限定方法敏感度、地圖、獨立驗證與待核准交接。全部依DatasetA實際運算；推薦OptionC僅不確定性診斷，非自動採用GMM主模型。

### 2. Research Framework Revision 2.1

新增Framework2.1、引用原2.0及其SHA，不覆寫歷史。TrackA加入5.1A，Chapter6仍是獨立直接關聯，Chapter7未來整合Hard／Soft／Direct；8暫緩、9交付。RQ1–7不重編，GMM延伸RQ2。原題目保留，新題目proposal及教授／全組確認待定。

### 3. 教師規範及 skills

已閱讀AGENTS、PROJECT、FINDING-RULES、README、stat-analysis／data-preparation／maintain-project-context與統計Notebook範本；無另外實際適用的clustering／GIS skill。教師.ipynb背景原欄位／順序、實際前10筆及變數摘要保留，不產生HTML，不安裝或改套件。

### 4. 團隊分工及實際貢獻

預定DA詹明翰、DE謝子詮、PM曾翊涵，三共同作者保留。Codex實際協助本次編寫／擬合／統計／繪圖／驗證；個別人工工作與本單元驗收尚待確認，不以職務或Git作者推定。

### 5. Git 起始狀態

起始main，HEAD及cached origin/main=`14578ccccef16bb04698bb5cd3daa71128d94ed8`；已有PROJECT修改與5.1的51個未追蹤成果，stage空。5.1在本機尚未提交；唯讀ls-remote連線GitHub失敗，不能確認即時Push，不把快取當新遠端證據。

### 6. Unit 5.1A 執行授權

學生送出本指令即接受5.1技術結果、維持已核准KM／Findings01–03，授權Framework2.1、有限GMM／EM／重抽樣／敏感度與地圖／建議。沒有GMM最終採用、Finding04、詳細外部方法、5.2、跨年GMM、Chapter6–7或Git寫入授權。

### 7. 執行閘門

正式擬合前已保存gmm_analysis_protocol、unit51a_student_approval、execution_readiness。Chapter4最終核准／5.1技術／架構2.1／5.1A執行True；GMM採用／5.2／TrackB／GMM年度False。

### 8. 負向測試

八負向測試全部拒絕：缺5.1A核准、M03矩陣不符、KM指紋不符、正式KM refit、B/C選模、5.2、Chapter6、GMM年度。實際fit保護允許GMM內部KMeans初始計算，禁止正式KM／Ward／Scaler擬合。

### 9. 前序固定資料版本

406必要來源逐檔expected SHA核對；Chapter2既有validator五項輸出通過。舊expected／原ZIP固定hash依賴與授權限制保留，未以本次觀測hash替換。ModeA未宣稱FullModeB或跨機器重現。

### 10. 原正式 K-means 模型保護

A-M03-K3、A-M04-K2及三個原RouteB模型全部保持原content fingerprint、中心／labels／先驗／Scaler／權重。正式KMeans refit=0；1600內部KMeans初始化另外計，不是重做Chapter4 Reference Models。

## B. GMM Design and Model Selection

### 11. GMM 研究原理

GMM以sum_k pi_k Normal(x|mu_k,Sigma_k)近似分布。E-step按混合權重×Gaussian密度正規化成responsibilities；M-step以posterior質量更新pi、mu及受結構限制的covariance。EM局部最佳與reg_covar會影響結果，模型後驗不是已辨識真實生成機制。Notebook列完整公式。

### 12. K-means 與 GMM 的差異

KM以歐氏平方距離硬分割；GMM同時依mu、covariance尺度／形狀及pi決定密度，MAP為posterior最大成分。低density BIC不代表較高硬Silhouette；不能拿BIC和KM inertia直接排名。Gaussian components不必然是真實自然事故類型。

### 13. 八項正式特徵

A1固定八欄：早尖峰、晚尖峰、深夜、週末、路口附近、追撞、側撞、人車碰撞代理，順序與正式Registry一致。主GMM不加多人受傷、人口／道路、座標或行政區，不用事故數／人口／面積作sample weights。

### 14. 固定 M03 資料矩陣

原`A:S0:Pooled:M03:fit`；canonical=`21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589`，S0 Pooled／T0／456里／原block-compatible／StandardScaler／特徵等權。直接讀正式序列化矩陣；未二次標準化、重估先驗／Scaler或PCA。

### 15. 四種 covariance type

Spherical每成分一個尺度；Diagonal每特徵自己的變異、成分內零covariance限制；Tied所有成分共享完整covariance；Full每成分完整矩陣。四結構各比較K1–5，教學橢圓圖與研究估計圖明確分開。

### 16. 自由參數數量

p=8時q分別(K−1)+Kp+K、(K−1)+2Kp、(K−1)+Kp+p(p+1)/2、(K−1)+Kp+Kp(p+1)/2。K3為29／50／62／134。456里不等於456個獨立樣本；參數較多不必較適合研究，full的彈性需和BIC／穩定／解讀並評。

### 17. 模型候選 Registry

20基準規格、最多2深入候選、各20單起點／50子樣本、主K3六敏感度＋一S1固定參數評估、兩事前重擬均先登錄。計畫上限168fits／1600EM，絕對限制200／1800；實際恰168／1600，包含所有擬合與重現。

### 18. K=1 基準

K1四covariance都保留；Full／Tied相同估計契約及LL已核對，本次實際分別fit，未假稱重用。K1不是多群分類，Silhouette、群間ARI／NMI、Normalized entropy等為NA附原因，未強行排除較佳K1比較。

### 19. EM convergence

20基準全部converged=True；166研究fit加2獨立refit共168全部完成。每EM起點iter／converged／lower bound與警告完整保存；已觀察1600起點均收斂，未重做失敗實驗以挑較佳結果。

### 20. 數值警告及退化模型

沒有實際fit失敗或ConvergenceWarning。共變異數正定、weights／posterior合法；各規模與近奇異警示依固定門檻保存，不因小群宣告數學無效。前置讀取曾因M09的strict原欄名不同而被驗證器擋下，改依Registry原特徵順序後再開始擬合；該次沒有任何GMM fit。

### 21. Log-likelihood

score_samples逐里log density加總、平均與score核對；另以SciPy multivariate_normal＋logsumexp由保存參數獨立重算。lower_bound為EM收斂記錄，和最終E-step後平均score分開保存，沒有強迫逐位相同。

### 22. AIC

AIC=2q−2LL，依實際自由參數與原樣本核對；僅在同M03／456里比較，所有20值見表一。

### 23. BIC

BIC=q log456−2LL；含K1完整排名。Diagonal K3=10269.212906最低、Diagonal K4=10278.380105，差9.167199；K1 Full／Tied=10316.522503。混合識別／邊界及行政里空間相依限制下屬工作似然診斷，不證明真群數。

### 24. Mixing weights

逐模型pi向量全部>0且sum=1，詳所有參數與表二。mixing weight、posterior soft mass/n及MAP share不同，最後E/M步與容忍誤差可能令前兩者微差，不把三者強設相同。

### 25. Covariance diagnostics

各成分完整eigenvalues、min/max、condition、正定性、no MAP、small weight／mass／hard及最近成分mean距離均保存。模型covariance與實際MAP／後驗權重描述covariance分開。Diagonal零相關是假設限制，不表示觀測資料沒有關聯。

### 26. 最低 BIC 候選

本有限搜尋最低BIC為GMM-diag-K3，保留原component IDs與model fingerprint；這是候選排序，非正式人工採用。

### 27. K=3 主要比較候選

K3公平比較候選GMM-diag-K3，和原KM同456里／相同M03。其他三種K3結構、K1及其他K都未省略；Spherical／Full K3另為事前固定seed獨立重擬規格。

### 28. 深入分析候選選擇理由

依事前規則先取技術有效最低BIC K3，再取其他有效K>=2不同規格最低BIC候選diagK4。決策在20baseline後、穩定性前保存，不由B/C或事後seed最佳解選定，不改原KM3。

## C. Soft Membership and Cluster Profiles

### 29. Posterior probability

所有20技術有效baseline逐里保存完整posterior向量，0≤gamma≤1且row sum1。序列化後由獨立Gaussian公式重算，最大絕對差約7.8e-15；不由KM距離造機率。

### 30. MAP assignment

MAP取原component最大posterior；精確平手取原ID較小者並留tie旗標。原KM labels完整保留，GMM另存，不覆寫或跨模型把同ID當相同事故型態。

### 31. Maximum posterior probability

主diagK3 median maximum posterior=0.864729；>=0.90為200里、>=0.75為300里、>=0.60為389里、<0.60為67里。只是模型條件明確程度，非正確率。

### 32. Probability margin

Probability margin=最大posterior−次大posterior，與原KM Euclidean absolute／relative margin不同；每里保存前二機率與分布，不轉為實際事故比例。

### 33. Normalized entropy

主diagK3平均normalized H=0.387061，median=0.386626；0log0定0，K1為NA。完整分位與0.25／0.50／0.75區間保存。不同K相同normalized H不必相同意義；低H也非研究較佳。

### 34. Hard group sizes

主diagK3三原成分MAP為227／134／95里；diagK4為139／116／18／183里。所有456保留，無MAP成分的Hard Profile規則為NA（本次深入候選皆有成員），不丟soft模型。

### 35. Soft membership mass

主diagK3 soft masses約215.239808／140.162071／100.598121，加總456；它是posterior權重質量，不是整數人數、事故量或獨立樣本數。

### 36. Effective weight-based size

Kish size=(sum gamma)^2/sum gamma²，反映權重集中，不自動處理空間相依或參數估計誤差；各模型／成分實際值見表二。

### 37. GMM Hard Profile

兩深入候選按原MAP逐成分回報raw8 mean／median／SD／IQR／P5P95、分子／有效分母加總、事故分母加權、smooth／model平均與全市pp差，完整資料在gmm_cluster_profiles。Gaussian mean不能直接替代MAP平均。

### 38. GMM Soft Profile

raw soft=Σ_valid gamma*p／Σ_valid gamma；每特徵有效集合與權重分母保留。原0 soft側撞23.078%、深夜7.073%；原1週末25.459%、人車代理14.315%；原2追撞17.508%、路口52.686%。和KM平均及MAP平均不同。

### 39. 事故加權 Soft Profile

soft accident=Σ_valid gamma*T／Σ_valid gamma*N，用各特徵有效分母，不用整體事故數取代；完整weighted numerator／denominator都保存。等里加權典型地方與事故分母加權事故組成是不同目標。

### 40. Gaussian component mean

Gaussian mu是M03模型密度參數；依原Scaler反轉換為平滑比例，不是raw或事故加權比例。模型mean、posterior加權model平均及MAP平均分開，M02／EB／Strict／S1反轉換各用原規格參數。

### 41. 各成分主要事故輪廓

diagK3可見側撞／深夜、週末／人車代理、追撞／路口三種相對輪廓，但成員與KM不同。diagK4新增18MAP小成分，可能亦近似分布尺度或尾部；現有證據不足直接命名第四自然型態，須連同variance及raw分布判斷。

### 42. 暫定成分名稱

diagK3暫名原0「側撞較高、深夜較低成分」、原1「週末及人車碰撞代理較高成分」、原2「追撞較高、路口較低成分」，皆provisional。依實際GMM raw soft數值制定，不因K3直接套原KM數字名稱；K4維持Component ID。

### 43. 成分重疊及分類限制

gamma可分散於多成分，主H分布從接近0至接近1；不是所有里高度重疊。成分posterior有高值也不代表分類正確或參數穩健，特別是分母誤差、Gaussian形狀與Diagonal獨立限制未解。

## D. K-means vs. GMM

### 44. Hard assignment ARI

主要GMM MAP對KM的ARI=0.464871；其他K可算同樣本ARI，但不能強制一對一語意對應。

### 45. NMI

主要NMI=0.472307；不同ID置換不改ARI／NMI，不能用它取代原ID及正式對應契約。

### 46. Contingency table

KM列0／1／2、GMM欄0／1／2的原重疊矩陣為[[153,8,0],[48,2,82],[26,124,13]]。完整計數及列比例圖保留，可看出KM群1有相當成員轉至GMM0，並非模型完全同型。

### 47. Component alignment

Hungarian最大正重疊對應KM0→GMM0、KM1→GMM2、KM2→GMM1，positive overlap153／82／124。原標籤未改。重抽樣另用posterior成本對齊，原／共同MAP缺席、歧義與未對齊規則明列，歷史Ward錯誤不再套用。

### 48. Silhouette

相同M03上主要GMM硬Silhouette=0.107713，原KM約0.124116；GMM負值占11.623%。硬分割品質比原KM弱，不因密度BIC較佳省略此反證。

### 49. CH／DB

主要GMM CH=54.885193、DB=2.272487，同一M03／456里；只評硬標籤，不當完整density fitting效能。

### 50. Hard Profile comparison

KM hard與GMM MAP的raw8平均、成員數及群內分布在對齊後並列；原ID保留。差異反映成員重組與不同密度假設，不能把名字相近當數字一致。

### 51. Soft Profile comparison

同一GMM之MAP／soft對比主要是硬指派與後驗權重方式差異；KM hard與GMM soft同時改算法與estimand，需分開解釋。Gaussian mean及反轉換比例亦另列，不混稱真實群均值。

### 52. Covariance structure interpretation

主要Diagonal估計每特徵自己的variance、成分內covariance為0；研究圖另列MAP樣本與posterior加權correlation，並不為0。Full／Tied有交叉項，不作獨立8欄因果分解；完整eigenvalue與pi都有保存。

### 53. K-means margin 與 GMM entropy

KM margin與GMM H的描述Spearman=-0.479665；有scatter／cross-tab，無iid p值。兩種距離／密度模糊度並非完全對應。

### 54. K-means stability 與 GMM posterior

KM固定抽樣一致程度與GMM maxP的Spearman=0.255260；一個是擬合擾動頻率、一個條件於一次GMM參數，不能叫相同機率。

### 55. 代表性行政里

完整保留文北／慈祐／朝陽／寶湖／中央／華聲／三玉全部7歷史里及9角色；另依最大自身posterior、最近posterior加權中心及最高H三里選例，village_id平手，不用B/C或地名故事挑例。

### 56. 邊界行政里

原三個邊界里均列KM群／三距離／margin／抽樣一致與GMM完整posterior／H；不預設一定對應低maxP，不合預期也未移除。每里有全部K3四種covariance posterior向量供條件比較。

### 57. 三玉里完整案例

三玉里6301100033最低分母121；KM距離2.604913／3.354165／2.603040，原群2、margin約0.001873、抽樣一致0.459459；GMM posterior=0.388883,0.475362,0.135754，原MAP1、H=0.902863。Mahalanobis平方9.217／6.803／8.859，與pi及logdet共同形成相近score，非由KM距離轉機率。

### 58. 兩種模型實質研究差異

KM用固定歐氏分割作特定期間資訊壓縮，GMM補充對重疊與尺度的條件描述。相近raw輪廓不表示同批里、同一生成機制或高時間穩定；目前GMM無同模型年度或獨立外部證據。

## E. Stability and Sensitivity

### 59. Initialization stability

兩候選各20單起點：主init ARI中位0.755835，補充0.570209。保留所有LL／BIC／pi／cov／posterior差，不用單起點偶然較佳解取代Reference。

### 60. Initialization failure cases

20＋20獨立單起點全部技術有效，沒有失敗被默默丟棄；全部起點診斷在模型參數及ledger。局部最佳的不同解仍保留，較低似然不是數學失敗。

### 61. Subsampling design

重用4.3原Pooled A-S01至50，每次不放回365里、n_init10；兩模型同子集，fit seed53001至53050。平滑／Scaler用完整Pooled凍結，未抽91里仍受共享前處理與空間相依，不是完全獨立訓練／測試。

### 62. MAP label stability

主50子樣本common365 ARI中位0.621394、P5=0.378935。另列NMI、aligned agreement／各群Jaccard及全456里逐里一致程度；共同fit與全域指標分開。

### 63. Posterior probability stability

逐里posterior p5／p25／p50／p75／p95、平均絕對變動、maxP／H／mass變動及有效實驗數保存；不能只用平均H代表soft穩定，亦不叫母體CI。

### 64. Component alignment failure cases

兩候選init各20／20、sub各50／50技術有效且形式完整映射；K3 sub有2次、K4 sub有5次歧義旗標，init則0／2。成本／原MAP及common MAP缺席／soft mass保留；沒有虛構未對齊失敗，也不把完整映射當語意證明。

### 65. Soft TV distance

主sub平均experiment mean TV=0.132673，補充=0.178509；L1=2TV，分別回報common-fit對齊與全456變動。相同entropy可能換成分，不能省略TV。

### 66. Out-of-subsample density diagnostics

每次未抽91里按該次參數計mean log density與Reference差，保留實際分布。這是固定前處理下密度擬合診斷，無無洩漏、未來事故預測或跨年度驗證宣稱。

### 67. Raw sensitivity

Raw M02：ARI=0.208194、meanTV=0.395897；同K／covariance但前處理變更有大幅成員差，不能據M03單一好BIC宣稱普遍穩健。

### 68. EB sensitivity

EB M06：ARI=0.200063、meanTV=0.393966。保存原EB矩陣的反轉換及native raw／smooth／commonS0輪廓，非重估先驗。

### 69. Strict intersection sensitivity

Strict M09：ARI=0.618692、meanTV=0.135886；第五欄只換strict，native輪廓與common S0廣義路口另存，不雙加位置欄或改主M03。

### 70. S1 sensitivity

S1凍結S0 GMM後驗ARI=0.958302／TV=0.015219；原S1 refit_spec矩陣擬合相同K／covariance ARI=0.830079／TV=0.040226。不同政策分開；沒有新增S1固定前處理再fit。

### 71. Regularization sensitivity

僅reg1e-5與1e-4，各MAP ARI=1；meanTV=0.00000781／0.00008587，不是機率逐位完全相同。原reg1e-6不改，沒有繼續搜尋強度。

### 72. GMM 整體穩健性

數值收斂及有限正則化／S1診斷良好，但初始化／子樣本與Raw／EB都有實質敏感。分類不確定性不只一次posterior；應保留多層方法依賴，不用單一「穩健」形容。

### 73. 與 K-means 穩定性比較

原KM A-M03-K3 fixed抽樣ARI中位約0.890，高於本GMM約0.621；使用相同子樣本及固定前處理，但KM每次50起點、GMM每次10起點，目標與最佳化配置不同，不能當作純演算法優劣比較。GMM提供soft並不等於更穩定或更適合外部研究；不借RouteB年度穩健當GMM證據。

## F. Geographic and Research Interpretation

### 74. MAP assignment 地圖

原component MAP地圖使用完整456里／12區／EPSG3826及固定原邊界；未覆寫KM地圖／labels。不同模型同色不具天然語意對應。

### 75. 各成分機率地圖

主K3三成分posterior地圖共用0–1色階，沒有各成分min-max重縮放；後驗是模型條件權重，不是事故發生比例或風險。

### 76. Maximum posterior 地圖

maxPosterior地圖保留完整456里與固定0–1色階，顯示模型當下分類明確程度，不能當正確率或參數擾動穩定性。

### 77. Entropy 地圖

Normalized H地圖0–1，另有probability margin地圖；不同形式的不確定性完整呈現，不把低H宣稱研究品質優良。

### 78. 地理分類模糊區域

高H行政里名單及12區內meanH／highH數、各成分機率minmax／soft mass保存。只描述分布，不以地理位置推斷人口／土地／事故原因；無新空間限制GMM。

### 79. K-means／GMM 不一致地區

KM對齊GMM後不一致共97里；逐里ID與各區計數／地圖保存。這是兩算法分類差，不是錯誤行政里或必須排除名單。

### 80. 是否存在相似事故輪廓

三群均能對應部分相近的側撞／深夜、追撞／路口、週末／人車代理raw方向；但GMM component1對應KM2、2對應KM1，成員與平均幅度不同。相近輪廓不證明自然類型存在。

### 81. GMM 是否具有額外研究資訊

額外資訊是完整後驗向量、條件成分重疊、pi／variance對分類的作用與方法擾動下posterior變化，KM單一距離不能直接提供。代價是分布假設、低MAP分離及前處理敏感，不能單憑有機率就說較好。

### 82. 是否適合進入外部比較

建議目前不預設GMM進入Soft外部比較：OptionC作診斷，保留可審查的Optional MAP／Soft契約。若學生明確接受限制並選OptionA，仍須正式統計方法與5.2額外授權；B/C數值目前未知。

### 83. Research Finding 04 候選

Finding04候選為「機率式事故分類提供不同於硬分類距離的條件歸屬資訊，且對模型設定及擬合擾動敏感」。依實際H分布與三玉／擾動證據形成，Pending student review，原Finding01–03不修改。

### 84. Finding 04 支持及反對證據

支持平均H約0.387、三玉H約0.903及posterior／距離差異、全里分布具有從極清晰至模糊範圍。反對／限定是部分里非常清晰、Raw／EB與seed/sub敏感，Posterior條件於Gaussian模型且非外部校準；不能強制形成「所有事故型態高度重疊」的主張。

### 85. GMM 模型採用建議

推薦OptionC Uncertainty Diagnostic Only；支持有額外條件分類資訊，反證是低硬分離／中度擾動穩定／RawEB大差。OptionA為學生接受方法依賴後可選的補充Soft比較；B平行主模型現證據不足；D可不納後續。四方案與指紋／Chapter5影響都有保存，沒有自行核准。

### 86. 尚未解決的研究限制

有限候選集合、局部最佳、Gaussian／Diagonal限制、不同分母誤差未建模、空間依賴、固定完整Pooled前處理、缺官方事故ID及歷史圖資限制維持。GMM沒有跨年度／外部區分驗證；FullModeB／跨機器未驗證，來源ZIP固定與授權依賴保持。

## G. Delivery and Acceptance

### 87. 實際 GMM 模型規格數量

20名目基準規格、2深入候選；6敏感度fit與1S1固定參數後驗比較。K1 Full與Tied確實各fit，資訊準則等價而非假稱重用。沒有其他GMM K／covariance／正則化搜尋。

### 88. GMM fit calls

實際168次GMM fit：20baseline＋40single-init＋100subsample＋6sensitivity＋2事前驗證。所有fit在ledger有開始／結束、參數、警告及起點紀錄，沒有失敗重做隱匿。

### 89. EM initialization attempts

實際1600個EM初始化＝400baseline＋40single-init＋1000sub＋120sensitivity＋40verification。每次GMM init_params=kmeans引發一個內部KMeans初始化，共1600；單執行緒限制套於fit。

### 90. 正式 K-means refit calls

正式Chapter4 Reference KMeans refit calls=0；內部GMM初始化不改舊中心／labels／模型ID，Ward與Scaler也未fit。

### 91. Notebook 執行

乾淨DSSI Urban Crash kernel完成10 code cells／20內嵌PNG／0error。Notebook用已保存參數重算／驗證，新增fit0，整單元仍為168／1600。沿已確認Windows Jupyter ACL流程沙箱外啟動既有kernel，無套件安裝。

實際環境版本：Python 3.12.2, numpy 2.5.5, scipy 1.18.1, pandas 3.1.1, sklearn 1.9.1, threadpoolctl 3.8.0；fit thread limit=1，未安裝或改環境。

### 92. 正式圖表

20張多面板圖涵蓋24要求類型：理論covariance示意與實際圖分開；AICBIC、LL複雜度、收斂／cov、規模、H／posterior、HardSoft／KM輪廓、重疊／corr、案例／三玉、init／sub／敏感度、MAP／機率／H／margin／不一致地圖與整合證據均有。

- [Unit5.1A研究設計與實際執行範圍](../finding/assets/taipei_gmm_probabilistic_clustering/01-GMM-workflow.png)
- [共變異數限制：理論形狀示意，非研究估計](../finding/assets/taipei_gmm_probabilistic_clustering/02-covariance-teaching.png)
- [工作似然資訊準則：保留K1，最低BIC不證明自然群數](../finding/assets/taipei_gmm_probabilistic_clustering/03-information-criteria.png)
- [模型複雜度、收斂與共變異數診斷](../finding/assets/taipei_gmm_probabilistic_clustering/04-density-and-diagnostics.png)
- [MAP成員數、加總後驗權重與權重集中度](../finding/assets/taipei_gmm_probabilistic_clustering/05-hard-soft-sizes.png)
- [分類明確程度具有分布差異，低entropy不等於研究品質較佳](../finding/assets/taipei_gmm_probabilistic_clustering/06-posterior-and-entropy-distributions.png)
- [原始事故輪廓：MAP平均與後驗加權平均分開](../finding/assets/taipei_gmm_probabilistic_clustering/07-hard-soft-accident-profiles.png)
- [對齊僅供輪廓比較，原標籤與成分ID不變](../finding/assets/taipei_gmm_probabilistic_clustering/08-KMeans-GMM-profile-comparison.png)
- [K-means與GMM MAP成員重疊](../finding/assets/taipei_gmm_probabilistic_clustering/09-overlap-contingency.png)
- [Diagonal模型限制與實際MAP／後驗加權描述不同](../finding/assets/taipei_gmm_probabilistic_clustering/10-covariance-and-correlations.png)
- [逐里不確定性指標比較：無iid顯著性檢定](../finding/assets/taipei_gmm_probabilistic_clustering/11-uncertainty-model-comparison.png)
- [實際行政里的完整後驗向量](../finding/assets/taipei_gmm_probabilistic_clustering/12-representative-posteriors.png)
- [三玉里完整案例：後驗來自實際高斯密度而非KM距離](../finding/assets/taipei_gmm_probabilistic_clustering/13-SanYu-complete-comparison.png)
- [20次單起點完整保留，未替換Reference](../finding/assets/taipei_gmm_probabilistic_clustering/14-initialization-stability.png)
- [50次固定前處理子樣本：非無洩漏未來預測驗證](../finding/assets/taipei_gmm_probabilistic_clustering/15-subsampling-hard-soft-stability.png)
- [Raw／EB變更成員及後驗，正則化／S1影響較小](../finding/assets/taipei_gmm_probabilistic_clustering/16-method-sensitivity.png)
- [原GMM硬分類、模型不一致與代表案例位置](../finding/assets/taipei_gmm_probabilistic_clustering/17-MAP-and-disagreement-maps.png)
- [三張成分後驗地圖使用相同0–1色階](../finding/assets/taipei_gmm_probabilistic_clustering/18-component-probability-maps.png)
- [GMM條件分類不確定性：完整固定456里](../finding/assets/taipei_gmm_probabilistic_clustering/19-classification-uncertainty-maps.png)
- [研究價值與反證並列：尚不預設Soft外部比較](../finding/assets/taipei_gmm_probabilistic_clustering/20-integrated-GMM-evidence.png)

### 93. 獨立數值驗證

SciPy獨立Gaussian密度、logsumexp、AICBIC、MAP／H／margin、HardSoft／分子分母、precisions、canonical記錄指紋、140穩定比較的cost／TV／ARI／Jaccard／分母、敏感度原始比例、案例與地理核對通過。兩事前Spherical K3／Full K3固定seed重擬的LL與對齊posterior差0；記錄hash含experiment ID而不同，不混稱參數不一致。

### 94. 人工案例

14人工案例全通過：K1、分離、重疊、均等posterior、無MAP、label permutation、部分對齊、近奇異、normalization、H端點、soft mass、缺失加權、TV、同H不同向量。僅公式／程式驗證，不作實質臺北市研究證據。

### 95. 機器可讀成果

保存可重現posterior的weight／mean／covariance／precision／feature order／matrix fingerprint／config／收斂；原始ID不覆寫。所有JSON／CSV／CSV.gz可讀，參數／posterior／uncertainty／profiles／stability／method／geography／recommendations／contracts／handoff及驗證齊備，不必pickle。

### 96. 檔案大小及 SHA-256

下方逐檔列bytes與實際SHA。manifest自排除且不含本敘述報告避免循環，報告另列manifest自身hash。PROJECT屬可變context，舊expected不改；最大檔為約21.44MiB的完整穩定結果，未超25MiB、未改LFS。

### 97. PROJECT.md 更新

最小更新5.1接受、現行5.1A／架構2.1、資料／模型／實際證據與反證、角色建議／Finding04 Pending、外部契約／5.2 False、Data Artifacts與待提交貢獻；保留歷史／共同作者／來源授權／Ward與年度／ModeA/B限制。

### 98. 前序成果保護

775前序檔案（PROJECT唯一授權更新除外）逐檔hash一致，包含5.1未提交51成果；406必要來源expected精確一致。raw、Chapter0–5.1、舊Protocol、KM／Ward／名稱／Finding01–03全部受保護。

### 99. Git 最終狀態

最終main，HEAD與cached origin/main仍`14578ccccef16bb04698bb5cd3daa71128d94ed8`、stage空；PROJECT修改及5.1／5.1A未追蹤成果待學生自行提交。唯讀ls-remote因代理連線失敗未確認即時遠端，無fetch／stage／commit／push／pull／reset／分支變更或其他Git寫入。

### 100. Acceptance Criteria 逐項核對

65項逐項核對為本地技術／範圍通過；不是GMM已較有研究價值、假說成立、老師／全組／本單元人工已驗收。研究反證與待決策狀態分開。

### 101. Chapter 5 更新後分析契約

新增後GMM Optional Soft契約：原KM Hard、GMM MAP及有效X里gamma加權平均；有效權重和／NA／weighted median／variance／Kish／原單位差明列。共享里及估計權重不當普通iid樣本，不直接Welch／KW；正式推論另議模型、空間與權重不確定性。原B5／C4不變。

### 102. Unit 5.2 Handoff

unit52_handoff_after_gmm另存、引用舊handoff SHA，不覆寫5.1版本。原KM主／對照保持；列GMM角色建議、HardSoft契約、指紋、穩定／方法限制、待審查事項與5.2 False。

### 103. 待學生核准事項

待學生決定接受5.1A技術／OptionC或其他GMM定位、Finding04是否採用、是否啟用Optional Soft外部比較、5.1詳細統計方法及未來5.2授權。教授及全組核准不推定。至Unit5.1A Final Review停止，不開始5.2、GMM跨年、TrackB或Chapter6–7。

## 必要摘要表

### 表一：GMM模型比較

| Model | K | Covariance | Parameters | Log-likelihood | AIC | BIC | Converged | Warning |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GMM-diag-K3 | 3 | diag | 50 | -4981.544133 | 10063.088266 | 10269.212906 | True | 無 |
| GMM-diag-K4 | 4 | diag | 67 | -4934.086544 | 10002.173087 | 10278.380105 | True | 無 |
| GMM-tied-K4 | 4 | tied | 71 | -4927.180309 | 9996.360619 | 10289.057608 | True | 無 |
| GMM-tied-K3 | 3 | tied | 62 | -4955.084973 | 10034.169945 | 10289.764500 | True | 無 |
| GMM-spherical-K4 | 4 | spherical | 39 | -5025.906467 | 10129.812934 | 10290.590154 | True | 無 |
| GMM-tied-K2 | 2 | tied | 53 | -4983.114404 | 10072.228807 | 10290.720926 | True | 無 |
| GMM-tied-K5 | 5 | tied | 80 | -4905.756989 | 9971.513978 | 10301.313403 | True | 無 |
| GMM-spherical-K5 | 5 | spherical | 49 | -5001.217059 | 10100.434118 | 10302.436265 | True | 無 |
| GMM-diag-K5 | 5 | diag | 84 | -4898.835225 | 9965.670449 | 10311.959845 | True | 無 |
| GMM-spherical-K3 | 3 | spherical | 29 | -5068.084298 | 10194.168596 | 10313.720888 | True | 無 |
| GMM-tied-K1 | 1 | tied | 44 | -5023.566410 | 10135.132819 | 10316.522503 | True | 無 |
| GMM-full-K1 | 1 | full | 44 | -5023.566410 | 10135.132819 | 10316.522503 | True | 無 |
| GMM-diag-K2 | 2 | diag | 33 | -5065.683028 | 10197.366057 | 10333.408319 | True | 無 |
| GMM-spherical-K2 | 2 | spherical | 19 | -5113.036057 | 10264.072115 | 10342.399478 | True | 無 |
| GMM-full-K2 | 2 | full | 89 | -4920.982954 | 10019.965909 | 10386.867769 | True | 無 |
| GMM-spherical-K1 | 1 | spherical | 9 | -5176.287769 | 10370.575538 | 10407.677974 | True | 無 |
| GMM-diag-K1 | 1 | diag | 16 | -5176.287769 | 10384.575538 | 10450.535423 | True | 無 |
| GMM-full-K3 | 3 | full | 134 | -4846.641295 | 9961.282590 | 10513.696627 | True | 無 |
| GMM-full-K4 | 4 | full | 179 | -4776.490756 | 9910.981511 | 10648.907724 | True | 無 |
| GMM-full-K5 | 5 | full | 224 | -4708.126121 | 9864.252242 | 10787.690631 | True | 無 |

### 表二：GMM成分規模

| Model | Component | Mixing weight | Hard count | Soft mass | Effective size | Diagnostic |
| --- | --- | --- | --- | --- | --- | --- |
| GMM-spherical-K1 | 0 | 1.000000 | 456 | 456.000000 | 456.000000 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K2 | 0 | 0.173252 | 59 | 78.714534 | 127.250371 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K2 | 1 | 0.826748 | 397 | 377.285466 | 409.904492 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K3 | 0 | 0.164160 | 64 | 74.640390 | 117.857448 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K3 | 1 | 0.672396 | 333 | 306.978096 | 360.330146 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K3 | 2 | 0.163445 | 59 | 74.381514 | 111.918754 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K4 | 0 | 0.154663 | 63 | 70.664735 | 102.699382 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K4 | 1 | 0.281566 | 121 | 128.458219 | 185.219501 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K4 | 2 | 0.168494 | 76 | 76.635947 | 113.490341 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K4 | 3 | 0.395276 | 196 | 180.241099 | 257.126589 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K5 | 0 | 0.166316 | 76 | 75.795112 | 112.566744 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K5 | 1 | 0.302278 | 134 | 138.070669 | 195.877708 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K5 | 2 | 0.042899 | 15 | 19.549742 | 27.212335 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K5 | 3 | 0.393814 | 197 | 179.565779 | 254.359558 | 見完整covariance／weight診斷；非獨立N |
| GMM-spherical-K5 | 4 | 0.094693 | 34 | 43.018698 | 66.110674 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K1 | 0 | 1.000000 | 456 | 456.000000 | 456.000000 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K2 | 0 | 0.353603 | 140 | 160.992888 | 221.399073 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K2 | 1 | 0.646397 | 316 | 295.007112 | 346.616547 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K3 | 0 | 0.471622 | 227 | 215.239808 | 276.931863 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K3 | 1 | 0.307283 | 134 | 140.162071 | 194.210876 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K3 | 2 | 0.221094 | 95 | 100.598121 | 140.197269 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K4 | 0 | 0.293786 | 139 | 133.991522 | 184.104840 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K4 | 1 | 0.262828 | 116 | 119.632958 | 168.372832 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K4 | 2 | 0.043070 | 18 | 19.631634 | 25.319781 | 小MAP成分（18里）；研究脆弱性需審查 |
| GMM-diag-K4 | 3 | 0.400316 | 183 | 182.743886 | 242.021720 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K5 | 0 | 0.255799 | 114 | 116.557367 | 157.697108 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K5 | 1 | 0.202040 | 90 | 92.039092 | 134.987657 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K5 | 2 | 0.425776 | 203 | 194.461175 | 252.529691 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K5 | 3 | 0.096076 | 40 | 43.682921 | 61.357944 | 見完整covariance／weight診斷；非獨立N |
| GMM-diag-K5 | 4 | 0.020309 | 9 | 9.259445 | 9.798451 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K1 | 0 | 1.000000 | 456 | 456.000000 | 456.000000 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K2 | 0 | 0.035478 | 15 | 16.117677 | 19.523474 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K2 | 1 | 0.964522 | 441 | 439.882323 | 442.712079 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K3 | 0 | 0.712017 | 337 | 324.742679 | 351.557011 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K3 | 1 | 0.034571 | 14 | 15.710875 | 18.854135 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K3 | 2 | 0.253413 | 105 | 115.546446 | 143.672269 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K4 | 0 | 0.060189 | 26 | 27.429657 | 36.016702 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K4 | 1 | 0.666475 | 317 | 303.995964 | 332.776109 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K4 | 2 | 0.238396 | 99 | 108.700575 | 135.402979 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K4 | 3 | 0.034941 | 14 | 15.873804 | 19.048142 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K5 | 0 | 0.030389 | 12 | 13.824782 | 15.948615 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K5 | 1 | 0.239405 | 108 | 109.165200 | 136.634404 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K5 | 2 | 0.127800 | 56 | 58.154097 | 84.024136 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K5 | 3 | 0.539623 | 252 | 246.232954 | 287.851092 | 見完整covariance／weight診斷；非獨立N |
| GMM-tied-K5 | 4 | 0.062783 | 28 | 28.622967 | 37.486505 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K1 | 0 | 1.000000 | 456 | 456.000000 | 456.000000 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K2 | 0 | 0.275888 | 111 | 125.541706 | 176.368585 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K2 | 1 | 0.724112 | 345 | 330.458294 | 371.085564 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K3 | 0 | 0.534963 | 265 | 244.125278 | 294.818070 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K3 | 1 | 0.260424 | 113 | 118.617915 | 161.795809 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K3 | 2 | 0.204613 | 78 | 93.256807 | 129.348342 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K4 | 0 | 0.256365 | 127 | 117.018324 | 157.061596 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K4 | 1 | 0.203930 | 82 | 92.996365 | 119.889427 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K4 | 2 | 0.410082 | 193 | 186.949590 | 232.168030 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K4 | 3 | 0.129623 | 54 | 59.035722 | 78.830996 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K5 | 0 | 0.309923 | 142 | 141.216990 | 171.797227 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K5 | 1 | 0.307857 | 135 | 140.621979 | 182.179521 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K5 | 2 | 0.074378 | 34 | 33.918470 | 37.768532 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K5 | 3 | 0.233380 | 110 | 106.307382 | 134.309609 | 見完整covariance／weight診斷；非獨立N |
| GMM-full-K5 | 4 | 0.074462 | 35 | 33.935179 | 40.370256 | 見完整covariance／weight診斷；非獨立N |

### 表三：分類不確定性

| Model | K | Mean entropy | Median max posterior | Max posterior ≥0.90 | ≥0.75 |
| --- | --- | --- | --- | --- | --- |
| GMM-spherical-K1 | 1 | NA | 1.000000 | 456/456 | 456/456 |
| GMM-spherical-K2 | 2 | 0.326126 | 0.966619 | 330/456 | 407/456 |
| GMM-spherical-K3 | 3 | 0.337726 | 0.911123 | 238/456 | 352/456 |
| GMM-spherical-K4 | 4 | 0.399012 | 0.816426 | 155/456 | 287/456 |
| GMM-spherical-K5 | 5 | 0.342341 | 0.825062 | 158/456 | 281/456 |
| GMM-diag-K1 | 1 | NA | 1.000000 | 456/456 | 456/456 |
| GMM-diag-K2 | 2 | 0.440042 | 0.919838 | 259/456 | 347/456 |
| GMM-diag-K3 | 3 | 0.387061 | 0.864729 | 200/456 | 300/456 |
| GMM-diag-K4 | 4 | 0.325983 | 0.866861 | 201/456 | 295/456 |
| GMM-diag-K5 | 5 | 0.281902 | 0.869246 | 209/456 | 303/456 |
| GMM-tied-K1 | 1 | NA | 1.000000 | 456/456 | 456/456 |
| GMM-tied-K2 | 2 | 0.031465 | 0.999988 | 444/456 | 451/456 |
| GMM-tied-K3 | 3 | 0.168467 | 0.987625 | 352/456 | 403/456 |
| GMM-tied-K4 | 4 | 0.158444 | 0.980894 | 337/456 | 402/456 |
| GMM-tied-K5 | 5 | 0.205803 | 0.948626 | 277/456 | 369/456 |
| GMM-full-K1 | 1 | NA | 1.000000 | 456/456 | 456/456 |
| GMM-full-K2 | 2 | 0.368063 | 0.948594 | 288/456 | 379/456 |
| GMM-full-K3 | 3 | 0.341461 | 0.906939 | 234/456 | 339/456 |
| GMM-full-K4 | 4 | 0.283727 | 0.915360 | 245/456 | 331/456 |
| GMM-full-K5 | 5 | 0.209265 | 0.935901 | 264/456 | 353/456 |

## 補充完整研究表

### 深入候選八項Hard／Soft／事故加權輪廓

| Model | C | N_MAP | Feature | MAP mean% | MAP SD pp | MAP median% | MAP IQR pp | MAP P5% | MAP P95% | Soft raw% | Soft accident% | Soft smoothed% | Gaussian mu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GMM-diag-K3 | 0 | 227 | 早尖峰 | 16.390 | 5.647 | 15.833 | 6.691 | 8.869 | 26.087 | 16.290 | 16.024 | 16.071 | 0.244 |
| GMM-diag-K3 | 0 | 227 | 晚尖峰 | 15.432 | 5.259 | 15.385 | 6.017 | 6.543 | 24.408 | 15.417 | 15.890 | 15.489 | 0.220 |
| GMM-diag-K3 | 0 | 227 | 深夜 | 7.019 | 2.920 | 7.263 | 3.980 | 1.994 | 11.373 | 7.073 | 7.532 | 7.487 | -0.384 |
| GMM-diag-K3 | 0 | 227 | 週末 | 20.062 | 5.162 | 20.126 | 6.109 | 12.101 | 28.571 | 20.272 | 20.212 | 20.471 | -0.377 |
| GMM-diag-K3 | 0 | 227 | 路口附近 | 63.719 | 9.985 | 64.516 | 11.750 | 49.364 | 77.727 | 63.408 | 62.824 | 63.354 | 0.206 |
| GMM-diag-K3 | 0 | 227 | 追撞 | 12.850 | 5.564 | 13.115 | 7.028 | 3.305 | 21.945 | 13.060 | 14.463 | 13.618 | 0.057 |
| GMM-diag-K3 | 0 | 227 | 側撞 | 23.191 | 8.345 | 22.892 | 11.659 | 10.051 | 36.209 | 23.078 | 23.254 | 22.374 | 0.482 |
| GMM-diag-K3 | 0 | 227 | 人車碰撞代理 | 8.870 | 4.206 | 8.537 | 5.303 | 2.572 | 15.668 | 8.951 | 8.167 | 8.790 | -0.205 |
| GMM-diag-K3 | 1 | 134 | 早尖峰 | 14.011 | 5.959 | 13.724 | 8.282 | 5.171 | 24.220 | 14.112 | 13.650 | 14.195 | -0.169 |
| GMM-diag-K3 | 1 | 134 | 晚尖峰 | 12.611 | 5.114 | 12.463 | 5.857 | 3.946 | 20.583 | 12.873 | 13.061 | 13.315 | -0.302 |
| GMM-diag-K3 | 1 | 134 | 深夜 | 10.483 | 6.000 | 9.933 | 8.117 | 0.000 | 20.878 | 10.296 | 11.180 | 10.173 | 0.275 |
| GMM-diag-K3 | 1 | 134 | 週末 | 26.102 | 6.522 | 26.120 | 8.587 | 16.593 | 36.842 | 25.459 | 24.767 | 25.043 | 0.467 |
| GMM-diag-K3 | 1 | 134 | 路口附近 | 63.925 | 10.506 | 65.109 | 11.996 | 46.071 | 79.409 | 63.699 | 64.581 | 63.427 | 0.213 |
| GMM-diag-K3 | 1 | 134 | 追撞 | 7.925 | 4.119 | 8.136 | 5.272 | 0.000 | 13.907 | 8.186 | 9.330 | 10.176 | -0.654 |
| GMM-diag-K3 | 1 | 134 | 側撞 | 16.203 | 7.247 | 15.544 | 8.613 | 4.405 | 28.899 | 16.980 | 17.391 | 17.869 | -0.258 |
| GMM-diag-K3 | 1 | 134 | 人車碰撞代理 | 14.705 | 6.969 | 13.550 | 8.253 | 5.602 | 25.643 | 14.315 | 13.126 | 12.567 | 0.748 |
| GMM-diag-K3 | 2 | 95 | 早尖峰 | 12.807 | 5.129 | 12.698 | 6.974 | 5.945 | 20.224 | 13.226 | 13.954 | 13.656 | -0.287 |
| GMM-diag-K3 | 2 | 95 | 晚尖峰 | 14.041 | 5.515 | 13.913 | 6.438 | 5.957 | 22.965 | 13.959 | 15.146 | 14.364 | -0.050 |
| GMM-diag-K3 | 2 | 95 | 深夜 | 11.455 | 5.854 | 11.250 | 5.181 | 3.226 | 23.052 | 11.141 | 11.155 | 10.834 | 0.436 |
| GMM-diag-K3 | 2 | 95 | 週末 | 23.617 | 5.210 | 23.308 | 5.638 | 15.701 | 33.333 | 23.496 | 23.103 | 23.359 | 0.155 |
| GMM-diag-K3 | 2 | 95 | 路口附近 | 51.009 | 14.542 | 52.593 | 18.816 | 22.946 | 74.603 | 52.686 | 53.926 | 54.174 | -0.735 |
| GMM-diag-K3 | 2 | 95 | 追撞 | 18.323 | 7.087 | 18.056 | 8.478 | 6.460 | 29.628 | 17.508 | 18.716 | 17.151 | 0.788 |
| GMM-diag-K3 | 2 | 95 | 側撞 | 13.584 | 4.620 | 13.907 | 5.464 | 4.929 | 20.877 | 13.705 | 14.988 | 15.344 | -0.671 |
| GMM-diag-K3 | 2 | 95 | 人車碰撞代理 | 6.497 | 3.101 | 6.452 | 3.874 | 0.583 | 11.086 | 6.641 | 6.774 | 7.213 | -0.603 |
| GMM-diag-K4 | 0 | 139 | 早尖峰 | 13.556 | 5.570 | 13.333 | 8.183 | 5.000 | 22.686 | 13.684 | 13.411 | 13.882 | -0.237 |
| GMM-diag-K4 | 0 | 139 | 晚尖峰 | 12.220 | 4.395 | 12.258 | 5.784 | 5.107 | 19.058 | 12.549 | 12.865 | 13.078 | -0.358 |
| GMM-diag-K4 | 0 | 139 | 深夜 | 11.007 | 5.873 | 11.111 | 7.348 | 1.581 | 21.429 | 10.829 | 11.571 | 10.585 | 0.376 |
| GMM-diag-K4 | 0 | 139 | 週末 | 25.786 | 5.984 | 25.833 | 7.542 | 16.646 | 36.684 | 25.374 | 24.748 | 24.972 | 0.454 |
| GMM-diag-K4 | 0 | 139 | 路口附近 | 63.977 | 10.576 | 65.000 | 12.456 | 46.264 | 79.693 | 63.996 | 64.770 | 63.665 | 0.237 |
| GMM-diag-K4 | 0 | 139 | 追撞 | 8.150 | 4.199 | 8.475 | 5.036 | 0.000 | 14.483 | 8.351 | 9.481 | 10.261 | -0.637 |
| GMM-diag-K4 | 0 | 139 | 側撞 | 16.073 | 6.906 | 15.385 | 8.314 | 4.756 | 28.406 | 16.483 | 16.954 | 17.488 | -0.320 |
| GMM-diag-K4 | 0 | 139 | 人車碰撞代理 | 14.197 | 6.680 | 13.178 | 7.446 | 5.838 | 25.049 | 13.977 | 12.859 | 12.380 | 0.701 |
| GMM-diag-K4 | 1 | 116 | 早尖峰 | 13.925 | 4.560 | 14.203 | 5.613 | 7.385 | 21.112 | 13.672 | 14.316 | 14.011 | -0.208 |
| GMM-diag-K4 | 1 | 116 | 晚尖峰 | 14.559 | 4.863 | 14.800 | 5.811 | 6.131 | 21.614 | 14.689 | 15.348 | 14.973 | 0.096 |
| GMM-diag-K4 | 1 | 116 | 深夜 | 9.994 | 3.570 | 10.000 | 3.604 | 5.254 | 15.775 | 9.891 | 10.082 | 9.820 | 0.188 |
| GMM-diag-K4 | 1 | 116 | 週末 | 21.258 | 4.148 | 21.304 | 5.290 | 15.258 | 27.400 | 21.356 | 21.734 | 21.497 | -0.188 |
| GMM-diag-K4 | 1 | 116 | 路口附近 | 55.538 | 11.802 | 56.410 | 11.956 | 37.131 | 73.172 | 56.933 | 56.752 | 57.838 | -0.360 |
| GMM-diag-K4 | 1 | 116 | 追撞 | 18.230 | 5.316 | 18.044 | 7.042 | 10.980 | 27.743 | 17.508 | 18.343 | 17.122 | 0.782 |
| GMM-diag-K4 | 1 | 116 | 側撞 | 15.301 | 4.817 | 15.628 | 5.817 | 8.460 | 23.271 | 15.514 | 16.511 | 16.652 | -0.456 |
| GMM-diag-K4 | 1 | 116 | 人車碰撞代理 | 6.729 | 3.051 | 6.654 | 4.012 | 1.815 | 11.539 | 7.169 | 7.012 | 7.552 | -0.517 |
| GMM-diag-K4 | 2 | 18 | 早尖峰 | 15.006 | 8.342 | 13.307 | 9.321 | 4.476 | 28.106 | 15.096 | 15.100 | 15.121 | 0.035 |
| GMM-diag-K4 | 2 | 18 | 晚尖峰 | 11.124 | 6.900 | 10.345 | 7.640 | 3.698 | 21.643 | 11.014 | 13.110 | 11.915 | -0.636 |
| GMM-diag-K4 | 2 | 18 | 深夜 | 12.831 | 9.821 | 9.765 | 6.939 | 2.742 | 28.885 | 12.746 | 13.896 | 12.262 | 0.787 |
| GMM-diag-K4 | 2 | 18 | 週末 | 31.037 | 5.798 | 30.783 | 9.197 | 22.369 | 40.346 | 30.346 | 28.752 | 29.382 | 1.268 |
| GMM-diag-K4 | 2 | 18 | 路口附近 | 35.944 | 14.897 | 36.853 | 20.838 | 17.143 | 61.498 | 37.545 | 42.098 | 42.005 | -1.985 |
| GMM-diag-K4 | 2 | 18 | 追撞 | 15.671 | 11.757 | 13.439 | 15.882 | 2.024 | 35.592 | 15.204 | 18.109 | 15.593 | 0.467 |
| GMM-diag-K4 | 2 | 18 | 側撞 | 9.100 | 4.517 | 9.490 | 7.158 | 2.701 | 15.704 | 9.354 | 10.999 | 12.509 | -1.136 |
| GMM-diag-K4 | 2 | 18 | 人車碰撞代理 | 6.783 | 3.090 | 6.842 | 3.327 | 2.429 | 11.593 | 6.898 | 7.376 | 7.546 | -0.520 |
| GMM-diag-K4 | 3 | 183 | 早尖峰 | 16.639 | 6.048 | 15.873 | 7.466 | 7.702 | 27.177 | 16.686 | 16.321 | 16.357 | 0.307 |
| GMM-diag-K4 | 3 | 183 | 晚尖峰 | 16.061 | 5.603 | 16.000 | 6.162 | 6.779 | 25.779 | 15.715 | 16.181 | 15.692 | 0.268 |
| GMM-diag-K4 | 3 | 183 | 深夜 | 6.371 | 2.989 | 6.452 | 3.804 | 0.000 | 10.745 | 6.575 | 7.011 | 7.078 | -0.484 |
| GMM-diag-K4 | 3 | 183 | 週末 | 20.145 | 5.713 | 20.112 | 7.076 | 11.836 | 30.435 | 20.492 | 20.149 | 20.637 | -0.346 |
| GMM-diag-K4 | 3 | 183 | 路口附近 | 64.994 | 9.156 | 65.979 | 11.117 | 50.000 | 77.992 | 64.315 | 63.816 | 64.032 | 0.276 |
| GMM-diag-K4 | 3 | 183 | 追撞 | 11.968 | 5.409 | 12.389 | 7.319 | 2.518 | 20.918 | 12.081 | 13.492 | 12.878 | -0.097 |
| GMM-diag-K4 | 3 | 183 | 側撞 | 24.880 | 8.150 | 24.561 | 10.559 | 11.100 | 37.627 | 24.503 | 24.825 | 23.438 | 0.656 |
| GMM-diag-K4 | 3 | 183 | 人車碰撞代理 | 9.427 | 4.950 | 8.682 | 6.270 | 2.744 | 18.030 | 9.496 | 8.497 | 9.131 | -0.119 |

### 深入候選模型指紋

| Model | Model record canonical fingerprint | Matrix fingerprint | Final adoption |
| --- | --- | --- | --- |
| GMM-diag-K3 | 4b2b3756b1a6455b2e09f1f80dc06d8308f24a15ab7bcb1da5832e0c1b727556 | 21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589 | False |
| GMM-diag-K4 | 6e650fab2dcc3e0c4a1dbc0df7237d40051c9b974dd837fe20af0592a3dc6792 | 21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589 | False |

模型記錄指紋包括experiment ID及實驗參數／收斂等內容；檔案bytes SHA另外列在交付表。不同seed或verification ID的記錄hash可不同，即使數值密度完全一致。

### K-means／GMM硬分類與密度目標

| Model | ARI vsKM | NMI vsKM | Silhouette | CH | DB | Negative silhouette share |
| --- | --- | --- | --- | --- | --- | --- |
| GMM-spherical-K1 | NA | NA | NA | NA | NA | NA |
| GMM-spherical-K2 | 0.029780 | 0.107323 | 0.227069 | 45.532882 | 2.237091 | 0.037281 |
| GMM-spherical-K3 | 0.157813 | 0.297342 | 0.115610 | 48.453389 | 2.032124 | 0.182018 |
| GMM-spherical-K4 | 0.386371 | 0.480161 | 0.109184 | 53.343740 | 2.189307 | 0.168860 |
| GMM-spherical-K5 | 0.401400 | 0.472593 | 0.118661 | 46.837928 | 1.951075 | 0.116228 |
| GMM-diag-K1 | NA | NA | NA | NA | NA | NA |
| GMM-diag-K2 | 0.270786 | 0.312890 | 0.139002 | 56.639649 | 2.568347 | 0.083333 |
| GMM-diag-K3 | 0.464871 | 0.472307 | 0.107713 | 54.885193 | 2.272487 | 0.116228 |
| GMM-diag-K4 | 0.653980 | 0.587299 | 0.094704 | 46.535095 | 2.182264 | 0.179825 |
| GMM-diag-K5 | 0.492107 | 0.480144 | 0.098720 | 42.136724 | 1.982681 | 0.190789 |
| GMM-tied-K1 | NA | NA | NA | NA | NA | NA |
| GMM-tied-K2 | 0.001482 | 0.025129 | 0.268059 | 23.283178 | 1.555663 | 0.028509 |
| GMM-tied-K3 | 0.124523 | 0.201344 | 0.117364 | 36.727984 | 2.130457 | 0.094298 |
| GMM-tied-K4 | 0.108466 | 0.214745 | 0.116915 | 35.979716 | 1.962091 | 0.118421 |
| GMM-tied-K5 | 0.182221 | 0.286092 | 0.103956 | 37.930998 | 1.962101 | 0.155702 |
| GMM-full-K1 | NA | NA | NA | NA | NA | NA |
| GMM-full-K2 | 0.199234 | 0.248548 | 0.122583 | 47.262559 | 2.563375 | 0.109649 |
| GMM-full-K3 | 0.211335 | 0.227224 | 0.078931 | 36.373325 | 2.800475 | 0.219298 |
| GMM-full-K4 | 0.184887 | 0.182303 | 0.046574 | 28.539797 | 3.261695 | 0.296053 |
| GMM-full-K5 | 0.206350 | 0.226497 | 0.049670 | 28.739274 | 2.807092 | 0.307018 |

### 初始化與子樣本有效分母

| Model | Family | Planned | Valid | Complete mapping | Ambiguous | ARI median | ARI P5 | Mean TV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GMM-diag-K3 | init | 20 | 20 | 20 | 0 | 0.755835 | 0.544424 | 0.076449 |
| GMM-diag-K3 | sub | 50 | 50 | 50 | 2 | 0.621394 | 0.378935 | 0.132673 |
| GMM-diag-K4 | init | 20 | 20 | 20 | 2 | 0.570209 | 0.355759 | 0.180298 |
| GMM-diag-K4 | sub | 50 | 50 | 50 | 5 | 0.562631 | 0.403167 | 0.178509 |

### 限定方法敏感度

| Specification | ARI | NMI | Mean TV | Alignment | Profile interpretation |
| --- | --- | --- | --- | --- | --- |
| M02 | 0.208194 | 0.257135 | 0.395897 | complete | M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately. |
| M06 | 0.200063 | 0.276891 | 0.393966 | complete | M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately. |
| M09 | 0.618692 | 0.570545 | 0.135886 | complete | M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately. |
| S1_refit_spec | 0.830079 | 0.783861 | 0.040226 | complete | M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately. |
| reg_1e-5 | 1.000000 | 1.000000 | 0.000008 | complete | M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately. |
| reg_1e-4 | 1.000000 | 1.000000 | 0.000086 | complete | M02 model-input proportion is raw; M06 is EB; M09 fifth feature is strict intersection; S1 uses its own saved preprocessing. Native profiles and common S0 profiles are stored separately. |
| S1_frozen_assignment | 0.958302 | 0.918121 | 0.015219 | complete | 同S0固定GMM，S1資料／前處理契約下的後驗 |

### 代表行政里（保留全部角色與重複）

| Role | Village | District | KM label | KM margin | KM stability | GMM component | Posterior vector | H | Minimum denominator |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Unit5.1 typical | 文北里 | 中正區 | 0 | 1.063143 | 1.000000 | 0 | 0.993929,0.003412,0.002659 | 0.037503 | 72.0 |
| Unit5.1 clear | 寶湖里 | 內湖區 | 0 | 1.823249 | 1.000000 | 0 | 0.971018,0.028861,0.000122 | 0.120127 | 219.0 |
| Unit5.1 boundary | 中央里 | 北投區 | 0 | 0.033037 | 0.525000 | 0 | 0.607014,0.392816,0.000170 | 0.611274 | 78.0 |
| Unit5.1 typical | 慈祐里 | 松山區 | 1 | 1.197700 | 1.000000 | 2 | 0.312552,0.015848,0.671600 | 0.634015 | 238.0 |
| Unit5.1 clear | 慈祐里 | 松山區 | 1 | 1.197700 | 1.000000 | 2 | 0.312552,0.015848,0.671600 | 0.634015 | 238.0 |
| Unit5.1 boundary | 華聲里 | 大安區 | 1 | 0.029651 | 0.625000 | 1 | 0.332295,0.526196,0.141509 | 0.892641 | 110.0 |
| Unit5.1 typical | 朝陽里 | 大同區 | 2 | 1.208132 | 1.000000 | 1 | 0.344980,0.645769,0.009251 | 0.630685 | 78.0 |
| Unit5.1 clear | 朝陽里 | 大同區 | 2 | 1.208132 | 1.000000 | 1 | 0.344980,0.645769,0.009251 | 0.630685 | 78.0 |
| Unit5.1 boundary | 三玉里 | 士林區 | 2 | 0.001873 | 0.459459 | 1 | 0.388883,0.475362,0.135754 | 0.902863 | 121.0 |
| maximum_component_posterior | 建民里 | 北投區 | 0 | 0.677630 | 1.000000 | 0 | 0.999948,0.000003,0.000049 | 0.000520 | 181.0 |
| nearest_posterior_weighted_center | 文北里 | 中正區 | 0 | 1.063143 | 1.000000 | 0 | 0.993929,0.003412,0.002659 | 0.037503 | 72.0 |
| maximum_component_posterior | 富民里 | 萬華區 | 2 | 1.561651 | 1.000000 | 1 | 0.000000,1.000000,0.000000 | 0.000000 | 112.0 |
| nearest_posterior_weighted_center | 至聖里 | 大同區 | 2 | 0.739971 | 1.000000 | 1 | 0.449340,0.519044,0.031616 | 0.736417 | 140.0 |
| maximum_component_posterior | 華中里 | 萬華區 | 1 | 0.909875 | 1.000000 | 2 | 0.000000,0.000000,1.000000 | 0.000000 | 104.0 |
| nearest_posterior_weighted_center | 慈祐里 | 松山區 | 1 | 1.197700 | 1.000000 | 2 | 0.312552,0.015848,0.671600 | 0.634015 | 238.0 |
| top3_entropy | 翠山里 | 士林區 | 2 | 0.208002 | 0.810811 | 2 | 0.294297,0.331433,0.374270 | 0.995628 | 6.0 |
| top3_entropy | 義信里 | 士林區 | 2 | 0.531797 | 1.000000 | 0 | 0.384649,0.358754,0.256597 | 0.986976 | 90.0 |
| top3_entropy | 永倫里 | 士林區 | 0 | 0.334609 | 1.000000 | 1 | 0.346572,0.414070,0.239357 | 0.978122 | 77.0 |

### 三玉里各covariance的K3 posterior（原ID，彼此不天然對應）

| Model | Posterior vector |
| --- | --- |
| GMM-spherical-K3 | 0.001370,0.981824,0.016806 |
| GMM-diag-K3 | 0.388883,0.475362,0.135754 |
| GMM-tied-K3 | 0.992198,0.000011,0.007791 |
| GMM-full-K3 | 0.550832,0.358942,0.090226 |

### 三玉里Gaussian分類證據

| Component | log(pi) | log／Sigma／ | Mahalanobis squared | Unnormalized log score |
| --- | --- | --- | --- | --- |
| 0 | -0.751577 | -2.669584 | 9.217287 | -11.376937 |
| 1 | -1.179985 | -1.513908 | 6.803198 | -11.176138 |
| 2 | -1.509166 | -1.721353 | 8.858744 | -12.429370 |

### 採用方案比較

| Option | 建議 | 支持／限制 | 人工核准 |
| --- | --- | --- | --- |
| A | 條件替代：KM主＋GMM soft補充 | 需學生明示接受Raw／EB敏感並另核准統計契約；不預設執行 | False |
| B | 本次不建議平行主模型 | 低BIC不足，硬分離及穩定性／方法敏感反證 | False |
| C | 本次推薦：不確定性診斷 | 額外posterior資訊有用，現階段不預設soft外部比較 | False |
| D | 可選不採用 | 保留既有KM外部契約與全部GMM研究史 | False |

### Unit5.2與後續狀態

| Status | Result |
| --- | --- |
| KMeans primary | A-M03-K3 unchanged |
| KMeans comparison | A-M04-K2 unchanged |
| Framework2.1 | 學生授權；教師及全組待確認 |
| GMM role recommendation | OptionC, pending review |
| GMM final model approval | False |
| Finding01–03 | Approved original preserved |
| Finding04 | Candidate, pending student review |
| Detailed external methods | Pending |
| B/C external comparison | Not executed |
| GMM temporal analysis | Not executed |
| TrackB | Not executed |
| Unit5.2 authorization | False |
| Unit5.1A human review | Pending |
| FullModeB / cross-machine | Not verified; original fixed ZIP/licensing dependency retained |
| Git Commit／Push | Not performed by Codex; remote network check failed |

## Acceptance逐項

| # | 原驗收條件 | 結果 | 證據與限制 |
| --- | --- | --- | --- |
| 1 | Unit 5.1A 學生授權完整 | 通過（本地技術／範圍） | 學生明示接受5.1及本次有限GMM擬合；unit51a_student_approval保存，非GMM最終採用。 |
| 2 | Research Framework Revision 2.1 正確 | 通過（本地技術／範圍） | 新增Framework2.1，引用未改2.0 SHA；RQ1–7、方案C、既有模型／Finding保留。 |
| 3 | 前序固定資料版本一致 | 通過（本地技術／範圍） | 406必要來源逐檔expected SHA一致，Chapter2五輸出validator通過。 |
| 4 | 原 Chapter 4 正式模型受保護 | 通過（本地技術／範圍） | 原五模型指紋與固定參數保持，formal KMeans refit=0。 |
| 5 | Unit 5.1 成果受保護 | 通過（本地技術／範圍） | 含未提交5.1在內775前序檔案逐檔hash一致；PROJECT唯一授權更新。 |
| 6 | 正式核准狀態正確 | 通過（本地技術／範圍） | Chapter4／Finding01–03已核准；GMM／Finding04／詳細方法／5.2仍False或Pending。 |
| 7 | 授權閘門及負向測試通過 | 通過（本地技術／範圍） | 八負向案例拒絕缺核准、矩陣／模型不符、KM refit、B/C選模、5.2、6、GMM年度。 |
| 8 | M03 原始特徵矩陣正確 | 通過（本地技術／範圍） | 原A:S0:Pooled:M03:fit canonical與固定CSV bytes來源核對。 |
| 9 | 456 里完整樣本保留 | 通過（本地技術／範圍） | 456固定里完整、糖廍正常；不加權、不排里。 |
| 10 | 八項特徵順序正確 | 通過（本地技術／範圍） | A1八欄／排序與Registry一致；strict敏感度只替換原第五欄並列明。 |
| 11 | 主要前處理契約未變更 | 通過（本地技術／範圍） | 不fit先驗／Scaler／PCA，不二次標準化，不改原M03。 |
| 12 | 四種 covariance type 比較完成 | 通過（本地技術／範圍） | Spherical／Diagonal／Tied／Full各K1–5完整20規格。 |
| 13 | K=1–5 候選範圍正確 | 通過（本地技術／範圍） | 僅K1–5；K3公平比較，K2／4／5診斷，不改原KMeansK。 |
| 14 | K=1 基準及不適用指標正確 | 通過（本地技術／範圍） | K1四結構均保留；Tied／Full等價核對；entropy／群間ARI等NA。 |
| 15 | GMM 參數及 seed 可重現 | 通過（本地技術／範圍） | 基準seed51001／20起點，獨立種子清單；單執行緒，兩事前指定固定seed重擬一致。 |
| 16 | 模型自由參數計算正確 | 通過（本地技術／範圍） | q公式與AIC／BIC獨立核對；K3 q=29／50／62／134。 |
| 17 | EM convergence 診斷完整 | 通過（本地技術／範圍） | 每fit與每起點收斂／迭代／lower bound／warnings保存。 |
| 18 | 失敗及退化模型保留 | 通過（本地技術／範圍） | 含20基準的166研究fit實際無失敗；未刪任何結果，全部1600起點含兩重擬可追溯。 |
| 19 | Covariance 診斷完整 | 通過（本地技術／範圍） | eigenvalues／condition／正定／小權重／hard absent／近重複距離皆保存；規模門檻只警告。 |
| 20 | Log-likelihood 正確 | 通過（本地技術／範圍） | SciPy multivariate_normal獨立重算Gaussian scores與total／mean LL。 |
| 21 | AIC／BIC 正確 | 通過（本地技術／範圍） | 相同矩陣下AIC=2q-2LL、BIC=qlogn-2LL核對。 |
| 22 | 候選模型篩選具有透明依據 | 通過（本地技術／範圍） | 先固定技術／規模／BIC／解釋／穩定性原則；穩定性前選diagK3與diagK4，無B/C。 |
| 23 | Posterior probability 正確 | 通過（本地技術／範圍） | 獨立SciPy posterior與序列化表最大差約7.8e-15，row sums=1。 |
| 24 | MAP assignment 正確 | 通過（本地技術／範圍） | 原component最大posterior與tie政策正確。 |
| 25 | Normalized entropy 正確 | 通過（本地技術／範圍） | 0log0及K1 NA、H範圍／各分位數核對。 |
| 26 | Probability margin 正確 | 通過（本地技術／範圍） | 最大減次大posterior，與KM距離margin分開。 |
| 27 | Hard count 與 Soft membership mass 正確 | 通過（本地技術／範圍） | 全部有效基準Hard count／soft mass／pi各自保留，深入兩候選逐成分彙整。 |
| 28 | Effective weight-based size 定義正確 | 通過（本地技術／範圍） | Kish (sumw)^2/sumw²只作集中度，不當獨立N。 |
| 29 | GMM Hard Profile 正確 | 通過（本地技術／範圍） | 逐成分raw mean／median／SD／分位／分子／有效分母／smooth／model保存，原始及加權獨立驗算。 |
| 30 | GMM Soft Profile 正確 | 通過（本地技術／範圍） | sum_valid gamma*ratio/sum_valid gamma，另列gamma*分子／gamma*有效分母；獨立核對。 |
| 31 | 原始與平滑事故比例清楚區分 | 通過（本地技術／範圍） | 原始／平滑／模型平均及正確Scaler反轉換分開；M02 raw、M09 strict另標明。 |
| 32 | 等里及事故分母加權清楚區分 | 通過（本地技術／範圍） | 等里／後驗加權與事故分母共同加權分開，未用總事故數取代各特徵分母。 |
| 33 | K-means／GMM 比較使用共同矩陣 | 通過（本地技術／範圍） | KM與主要GMM同456／S0／M03／A1，不跨尺度評比。 |
| 34 | ARI／NMI 正確 | 通過（本地技術／範圍） | 全20規格中K>=2的ARI／NMI獨立核對，K1不適用。 |
| 35 | 成分對齊及缺席狀態正確 | 通過（本地技術／範圍） | 原ID、cost、positive overlap、mapping／缺席／歧義／有效分母完整；不覆寫原labels。 |
| 36 | GMM 成分名稱具有數值依據或合理保留未命名 | 通過（本地技術／範圍） | diagK3暫稱依實際GMM raw soft輪廓支持；K4保留中性Component ID。 |
| 37 | 既有代表性行政里完整保留 | 通過（本地技術／範圍） | 5.1九歷史角色／七不同里全部保留，另固定規則GMM代表案例。 |
| 38 | 三玉里案例完整 | 通過（本地技術／範圍） | 三玉里raw／KM3距離／margin／121分母／posterior／H／score三因素及各covariance向量。 |
| 39 | GMM 分類解釋正確 | 通過（本地技術／範圍） | log pi、logdet、Mahalanobis quadratic及logsumexp；不以KM距離造posterior，不誤拆full交叉項。 |
| 40 | 初始化穩定性完整 | 通過（本地技術／範圍） | 兩候選各20單起點，全部成功／警告／似然／ARI／posterior保留；無替換Reference。 |
| 41 | 50 次子樣本分析完成或據實回報限制 | 通過（本地技術／範圍） | 每候選50次365里，重用4.3相同A樣本，n_init10，全部完成。 |
| 42 | Hard stability 指標正確 | 通過（本地技術／範圍） | 共365里ARI／NMI／aligned agreement／Jaccard，逐里全456一致程度分開。 |
| 43 | Soft stability 指標正確 | 通過（本地技術／範圍） | L1／TV／maxP／entropy／mass變動、posterior分位與實驗分母保留。 |
| 44 | 後驗機率對齊後比較正確 | 通過（本地技術／範圍） | 共同fit里posterior成本對齊；K3兩次／K4五次子樣本映射歧義另標，非偷偷省略。 |
| 45 | 限定方法敏感度完成 | 通過（本地技術／範圍） | 主要diagK3完成Raw／EB／Strict／S1凍結指派與規格重擬。 |
| 46 | 正則化敏感度符合契約 | 通過（本地技術／範圍） | 僅1e-5／1e-4補充強度，原1e-6不改。 |
| 47 | 未超出授權搜尋範圍 | 通過（本地技術／範圍） | 20baseline＋40init＋100sub＋6sensitivity＋2verify=168fits，1600EM起點，未擴張搜尋。 |
| 48 | 機率式地圖使用真實結果 | 通過（本地技術／範圍） | 20圖涵蓋24類型；實際MAP／3posterior／maxP／H／margin／不一致／案例地圖，機率統一0–1。 |
| 49 | 空間解讀限制完整 | 通過（本地技術／範圍） | 固定地理／Queen孤立里，無新GIS配對／修復，名目ID不算連續Moran；posterior非風險。 |
| 50 | Soft External Comparison 契約完整 | 通過（本地技術／範圍） | Hard／MAP／Soft三estimand、NA／加權mean／median／variance／集中度與共享觀測限制；尚未執行。 |
| 51 | 未使用 B／C 數值 | 通過（本地技術／範圍） | GMM研究只讀A；B/C僅既有validator全契約／schema與metadata，不讀其值選模／命名／比較。 |
| 52 | 未執行跨年度 GMM | 通過（本地技術／範圍） | 無GMM年度模型／指派，不借RouteB年度證據。 |
| 53 | 原正式 K-means refit calls 為 0 | 通過（本地技術／範圍） | 正式Chapter4 KM refit=0；1600內部KMeans初始計算另計。 |
| 54 | 模型採用建議包含反對證據 | 通過（本地技術／範圍） | 推薦OptionC，列Raw／EB低ARI／TV、seed／sub擾動與低硬分離；A／B／D替代決策列明。 |
| 55 | Finding 04 依證據建立或不建立 | 通過（本地技術／範圍） | Finding04按實際H分布、三玉與方法擾動建立Pending草案，沒有預設全里高度重疊／自然群。 |
| 56 | Notebook 乾淨 kernel 完整執行 | 通過（本地技術／範圍） | 乾淨DSSI Urban Crash 10格／20圖／0error；Notebook只參數重算，未新增fit。 |
| 57 | 獨立數值驗證完成 | 通過（本地技術／範圍） | 獨立SciPy密度／AICBIC／posterior／profiles／140對齊／敏感度／地理與前序保護通過。 |
| 58 | 人工驗證案例完成 | 通過（本地技術／範圍） | 14人工案例全過，僅公式／程式驗證，不作臺北市研究證據。 |
| 59 | 正式模型參數可重現 | 通過（本地技術／範圍） | Gaussian權重／means／cov／precisions與matrix/order/config完整；兩事前指定refit密度／對齊posterior差0。 |
| 60 | 機器可讀成果及 manifest 完整 | 通過（本地技術／範圍） | JSON／CSV／CSV.gz、正式Notebook／helpers／圖／schema與逐檔bytes SHA manifest。 |
| 61 | PROJECT.md 正確更新 | 通過（本地技術／範圍） | 最小更新現行5.1A／架構／證據／反證／待審查／新Data Artifact與貢獻，舊史保留。 |
| 62 | 未執行 Git 寫入 | 通過（本地技術／範圍） | 只用Git讀取；stage空、HEAD／快取不變；ls-remote因連線失敗無法核對即時遠端。 |
| 63 | Unit 5.2 更新交接完整 | 通過（本地技術／範圍） | unit52_handoff_after_gmm另存，舊5.1handoff未改；原核心B5／C4與方法待審查保持。 |
| 64 | GMM 最終人工核准仍為 False | 通過（本地技術／範圍） | GMM_final_approval=False，推薦不等於正式採用。 |
| 65 | Unit 5.2 執行授權為 False | 通過（本地技術／範圍） | Unit5.2=False，停止5.1A Final Review。 |

## 官方方法來源

[scikit-learn Gaussian mixture說明](https://scikit-learn.org/stable/modules/mixture.html)說明混合密度、EM及四種covariance限制；[GaussianMixture API](https://scikit-learn.org/stable/modules/generated/sklearn.mixture.GaussianMixture.html)支持本單元配置、參數保存、score／AIC／BIC介面。另核對本機1.9.1實作：Nk加微小epsilon、依covariance type更新並加reg_covar、20起點取最大lower bound。這些是模型計算契約，不是分布假設已被證實。

## 正式成果大小與SHA-256

| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [PROJECT.md](../PROJECT.md) | 329931 | `7a143cbbac94ca9beb7f203f7c9ef2d6486e1849595ac7b55acaeee47a0c6ba2` |
| [finding/assets/taipei_gmm_probabilistic_clustering/01-GMM-workflow.png](../finding/assets/taipei_gmm_probabilistic_clustering/01-GMM-workflow.png) | 183663 | `bd22f5b90cd78a6d38d19de7bb83e336ed1edbf880142f332be9026eed475b35` |
| [finding/assets/taipei_gmm_probabilistic_clustering/02-covariance-teaching.png](../finding/assets/taipei_gmm_probabilistic_clustering/02-covariance-teaching.png) | 117724 | `25b983f555aa59b2d72df89d6295dbd40db8fd42d950534103af1e201825ae14` |
| [finding/assets/taipei_gmm_probabilistic_clustering/03-information-criteria.png](../finding/assets/taipei_gmm_probabilistic_clustering/03-information-criteria.png) | 159806 | `df279d01c71dbea6a4285130333b7a7f7c46b5cf50fba3c9222d94fcb0bab78f` |
| [finding/assets/taipei_gmm_probabilistic_clustering/04-density-and-diagnostics.png](../finding/assets/taipei_gmm_probabilistic_clustering/04-density-and-diagnostics.png) | 207944 | `0c6137cfb2ab1b2634d3aea4fcdc377ade8c5bc5474165716ae78024e44af745` |
| [finding/assets/taipei_gmm_probabilistic_clustering/05-hard-soft-sizes.png](../finding/assets/taipei_gmm_probabilistic_clustering/05-hard-soft-sizes.png) | 89336 | `47e367d58d2ac1dca8dbc69a7fb0d616effb41dcb15e21abd1ec1b05459607d2` |
| [finding/assets/taipei_gmm_probabilistic_clustering/06-posterior-and-entropy-distributions.png](../finding/assets/taipei_gmm_probabilistic_clustering/06-posterior-and-entropy-distributions.png) | 121395 | `9de9780baf7a99c32f3dadee77bf4227e0f0a01b7c3e158f731f040f0e184772` |
| [finding/assets/taipei_gmm_probabilistic_clustering/07-hard-soft-accident-profiles.png](../finding/assets/taipei_gmm_probabilistic_clustering/07-hard-soft-accident-profiles.png) | 263302 | `809b908e174013b264a374f928f635eb8b6b3dfeb7fc48366766a50d8d778bda` |
| [finding/assets/taipei_gmm_probabilistic_clustering/08-KMeans-GMM-profile-comparison.png](../finding/assets/taipei_gmm_probabilistic_clustering/08-KMeans-GMM-profile-comparison.png) | 234187 | `acfeabd325b6413a19b46f6e26fc8ff7c141fc89c6ede1c88e99ad4398898f74` |
| [finding/assets/taipei_gmm_probabilistic_clustering/09-overlap-contingency.png](../finding/assets/taipei_gmm_probabilistic_clustering/09-overlap-contingency.png) | 70986 | `a640e1b9693b0d870b41fd3ec0ef77ebb57a3c1013e5a664dd01a4187320c38c` |
| [finding/assets/taipei_gmm_probabilistic_clustering/10-covariance-and-correlations.png](../finding/assets/taipei_gmm_probabilistic_clustering/10-covariance-and-correlations.png) | 768182 | `c2ab060c8e932fdca1c3a607e4c88926668654c3e418fd8164e4069e71fca089` |
| [finding/assets/taipei_gmm_probabilistic_clustering/11-uncertainty-model-comparison.png](../finding/assets/taipei_gmm_probabilistic_clustering/11-uncertainty-model-comparison.png) | 133636 | `ed5ba0e898922a644ecae1fbe3086a32decf6c147c134c40d88b1726b1757909` |
| [finding/assets/taipei_gmm_probabilistic_clustering/12-representative-posteriors.png](../finding/assets/taipei_gmm_probabilistic_clustering/12-representative-posteriors.png) | 86532 | `c66fa38b846f4eb7e377251d10019ab5ab46d6b369a52b7c70e0efc0043b4ad5` |
| [finding/assets/taipei_gmm_probabilistic_clustering/13-SanYu-complete-comparison.png](../finding/assets/taipei_gmm_probabilistic_clustering/13-SanYu-complete-comparison.png) | 122738 | `7856ceb8c5086d10f99d8b15c3a8a820c8424f9bf9a34dd30ec290718c6acc20` |
| [finding/assets/taipei_gmm_probabilistic_clustering/14-initialization-stability.png](../finding/assets/taipei_gmm_probabilistic_clustering/14-initialization-stability.png) | 244231 | `0dad2e83dd419e9e70a4393cf40cb99c8e4e6fc252caa2bf64bb0d7f0414921d` |
| [finding/assets/taipei_gmm_probabilistic_clustering/15-subsampling-hard-soft-stability.png](../finding/assets/taipei_gmm_probabilistic_clustering/15-subsampling-hard-soft-stability.png) | 341410 | `5a920d6e3eae231e2c5bd2f7274b2c1b10bc9194d2697b0da6f8797c1e5f96bf` |
| [finding/assets/taipei_gmm_probabilistic_clustering/16-method-sensitivity.png](../finding/assets/taipei_gmm_probabilistic_clustering/16-method-sensitivity.png) | 86187 | `30b03351dae86bf682f1f327058fcb6500234b7eee0d6ebcea1dc9513ac960ae` |
| [finding/assets/taipei_gmm_probabilistic_clustering/17-MAP-and-disagreement-maps.png](../finding/assets/taipei_gmm_probabilistic_clustering/17-MAP-and-disagreement-maps.png) | 632987 | `659676438f775b6a42f671874472537f10fd7ad36ed3e7cda8dd3a73e8695a4b` |
| [finding/assets/taipei_gmm_probabilistic_clustering/18-component-probability-maps.png](../finding/assets/taipei_gmm_probabilistic_clustering/18-component-probability-maps.png) | 561537 | `65a3fff7d49e3ecd5996b5d30933454bf07a25fa839b2f9fa10446bf96a90e90` |
| [finding/assets/taipei_gmm_probabilistic_clustering/19-classification-uncertainty-maps.png](../finding/assets/taipei_gmm_probabilistic_clustering/19-classification-uncertainty-maps.png) | 562758 | `7fa048005bef24854a0741315de2a28a9a375b64f613b886fc098a28116a2d25` |
| [finding/assets/taipei_gmm_probabilistic_clustering/20-integrated-GMM-evidence.png](../finding/assets/taipei_gmm_probabilistic_clustering/20-integrated-GMM-evidence.png) | 166909 | `a2d9fb706be6b4143902826b9ea88a6ae1b6010afb473929a4859974a3894dee` |
| [finding/assets/taipei_gmm_probabilistic_clustering/analysis_ready_validation.json](../finding/assets/taipei_gmm_probabilistic_clustering/analysis_ready_validation.json) | 23977 | `d945ba9a1d11a98b0edc8c739cea59a26c940b4a709289c9ffa4a40aecbe6b8d` |
| [finding/assets/taipei_gmm_probabilistic_clustering/analysis_variable_summary.json](../finding/assets/taipei_gmm_probabilistic_clustering/analysis_variable_summary.json) | 71222 | `7dffcb5f085daee8049b529fd6642c65dfb37663d7422254f899ec944b42429c` |
| [finding/assets/taipei_gmm_probabilistic_clustering/chapter5_soft_comparison_contract.json](../finding/assets/taipei_gmm_probabilistic_clustering/chapter5_soft_comparison_contract.json) | 2695 | `a44cf0d9e2dac56e4567f13fd43a0ac183cd3ac6573ea553f0c5c77dde5bf652` |
| [finding/assets/taipei_gmm_probabilistic_clustering/environment_versions.json](../finding/assets/taipei_gmm_probabilistic_clustering/environment_versions.json) | 293 | `05e7a1ac007d34ac9d34d83ab2116dc70becc4d6c4a47a67f7b9619c29a87550` |
| [finding/assets/taipei_gmm_probabilistic_clustering/execution_readiness.json](../finding/assets/taipei_gmm_probabilistic_clustering/execution_readiness.json) | 1453 | `7429f26565b030cddcc4b8800693878b269841bc517acda7ea79b0ce042e67d8` |
| [finding/assets/taipei_gmm_probabilistic_clustering/figure_manifest.json](../finding/assets/taipei_gmm_probabilistic_clustering/figure_manifest.json) | 7050 | `3579d9f68da55216d72102d4ff47adf3ef53c2c4cfc0bd5d751b2e5188f4edea` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_all_fitted_parameters.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_all_fitted_parameters.json) | 3050593 | `58ba4e32491866e2a5de6c8898be4fdf80374937e48cc6fec5cb117675a9e16a` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_analysis_protocol.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_analysis_protocol.json) | 3980 | `737dfc83973bca67cfaab69992b8eb45413da80f0d3b94ff83abdb1ff8fa260f` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_candidate_screening.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_candidate_screening.json) | 445 | `c7bd7c2f655430dcca2742c05773136a2bbbff389c253c0eb080dc29c8daae46` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_classification_uncertainty.csv](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_classification_uncertainty.csv) | 932407 | `a26a9c379e154704865fb75b93c9b9f9631ffbcd76eaf6166f513554347733a8` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_cluster_profiles.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_cluster_profiles.json) | 94955 | `2b4be8c753c7fa7f4852f17b8906b9f7c567578fa94681091afa50d7234e4106` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_component_alignment.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_component_alignment.json) | 542 | `4ccdf895fadc6213ad4f7f3864c9dfee00bd52cf8a9fb3efee21c5343bcb3218` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_component_naming_proposals.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_component_naming_proposals.json) | 31646 | `a1deab399e96498d2498c3de08deb45286e29215b5903e6eb03343d175fe07aa` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_execution_ledger.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_execution_ledger.json) | 40205 | `000383d27d5f2862226b908587165e4c9e68cd0962bc197dfaad77155fe70c73` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_experiment_registry.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_experiment_registry.json) | 756166 | `caf83d9f8e2a97f4fbbbb72d7c18fd5a6caf07d4963351ecfd940e06cb78b8f4` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_geographic_diagnostics.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_geographic_diagnostics.json) | 9091 | `ef1a435c26e8f541048f2508b1e48d2af8167993bcfc85027d9f1d5a12def7c8` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_independent_refit_verification.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_independent_refit_verification.json) | 947 | `38cd85d899c64a1fb2b814f667bcc9be73d9f2b72288fae1848c58471510a724` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_kmeans_village_comparison.csv](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_kmeans_village_comparison.csv) | 54462 | `444b5d10b4c1c003c6ef5ceb693bf3cd12e9ddc81844da4b7a116b3ee63c7c60` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_membership_schema.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_membership_schema.json) | 1364 | `b69bd9a8a873e2e08c60cb1ec0964bab1823cfd52ce65ce1b56974746d6a01ae` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_method_sensitivity.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_method_sensitivity.json) | 1381132 | `4229f7661419d561f41ae7d2038361d9ffb05f5e4e218ab502dd2fe43b919b92` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_parameters.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_parameters.json) | 500309 | `549b413a01ee877368583c887431a5896c6936f8ee9e0ed30f926a94e97659ad` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_recommendation.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_recommendation.json) | 715315 | `a08d23c9090939f45ea49d5e7f7b9fba1cc01d759453824ab0f40adcb632657d` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_registry.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_registry.json) | 4719 | `16c265a07f3671fdea12dc64f9125280326e6a55ed32f7c8025d18936e84f210` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_selection_metrics.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_selection_metrics.json) | 43266 | `c01bdd251b34e3344349cf9c1a5aacfe0831e1d6f94374944da4d3d8adbca239` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_posterior_memberships.csv.gz](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_posterior_memberships.csv.gz) | 333785 | `20accff4248ef1e1bb91c39ccc2ec707607a2e04d933f232521124e8a3dd899f` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_representative_village_cases.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_representative_village_cases.json) | 54372 | `0f5ddf807cb5a4fc860092ed6de46e5426f2d5d0dd4528a4f57f6814b76a6324` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_stability_results.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_stability_results.json) | 22480120 | `d50ffe78a7c0ba475b2c2885967b8828ecd297f7f980429314b34d08729b1aa6` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_stability_summary.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_stability_summary.json) | 1612475 | `056b28158edebca99b57c28e11f5fd54485372bfd865c41f8dfe90707a25b43a` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_subsample_memberships.csv.gz](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_subsample_memberships.csv.gz) | 1765740 | `be79576e42a38450ccbac6b16ac33794d2c68d9ecf68768d8760d951e59f5893` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_uncertainty_comparison.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_uncertainty_comparison.json) | 2186 | `4555928ba557f7997cdbccf6fb2ebaec3bf2af359bcad520e060c38ce3d065e7` |
| [finding/assets/taipei_gmm_probabilistic_clustering/gmm_uncertainty_summary.json](../finding/assets/taipei_gmm_probabilistic_clustering/gmm_uncertainty_summary.json) | 21926 | `5f5a96219c214e50b7e1bb9233c63de309032134d927e8df0c1266c70928520d` |
| [finding/assets/taipei_gmm_probabilistic_clustering/kmeans_gmm_comparison.json](../finding/assets/taipei_gmm_probabilistic_clustering/kmeans_gmm_comparison.json) | 8770 | `7accb9ab531b178c8028f6958765f5a25b16b1b25df5b214a4c73cf1db85990a` |
| [finding/assets/taipei_gmm_probabilistic_clustering/notebook_execution_validation.json](../finding/assets/taipei_gmm_probabilistic_clustering/notebook_execution_validation.json) | 333 | `e78c6dc217cd55f0fbddc6cf0791667281cf09d395d7c197e98a6fbba5c1fa14` |
| [finding/assets/taipei_gmm_probabilistic_clustering/notebook_input_bindings.json](../finding/assets/taipei_gmm_probabilistic_clustering/notebook_input_bindings.json) | 70171 | `964d904ae2bf9d14e9eec402fc5b36ee9c3730026d35a921c33c60efb057af0a` |
| [finding/assets/taipei_gmm_probabilistic_clustering/research_finding_04_candidate.json](../finding/assets/taipei_gmm_probabilistic_clustering/research_finding_04_candidate.json) | 7739 | `a04e74a6b494f2a7b152a9d45cf24b3cb9339aaeb05117c336275bfcd09b83a6` |
| [finding/assets/taipei_gmm_probabilistic_clustering/research_framework_revision_v2_1.json](../finding/assets/taipei_gmm_probabilistic_clustering/research_framework_revision_v2_1.json) | 1189 | `96e9d49f774213a0522473b9bc37a3ada6088e36f982e7ee9c81f8396b59ed68` |
| [finding/assets/taipei_gmm_probabilistic_clustering/san_yu_complete_case.json](../finding/assets/taipei_gmm_probabilistic_clustering/san_yu_complete_case.json) | 3006 | `3a94e1e6b9586c3d95c2fe4b4b2023f6771d458fbdcb7ced4847e703413aff34` |
| [finding/assets/taipei_gmm_probabilistic_clustering/unit51a_acceptance_review.json](../finding/assets/taipei_gmm_probabilistic_clustering/unit51a_acceptance_review.json) | 16771 | `93fe767d554e0d4d80993de13c7de3f8cc821b518fb8b27dcd30e779765d2a13` |
| [finding/assets/taipei_gmm_probabilistic_clustering/unit51a_delivery_scope.json](../finding/assets/taipei_gmm_probabilistic_clustering/unit51a_delivery_scope.json) | 15225 | `37a853b86e0c130a7e497ce530a19e6017d07f5dfeed2a20afe41dc7c641888c` |
| [finding/assets/taipei_gmm_probabilistic_clustering/unit51a_reproducibility.json](../finding/assets/taipei_gmm_probabilistic_clustering/unit51a_reproducibility.json) | 5068 | `3d024cab3b886335318810989e8d9371b9dd7e91070979f2369d038e642f4929` |
| [finding/assets/taipei_gmm_probabilistic_clustering/unit51a_student_approval.json](../finding/assets/taipei_gmm_probabilistic_clustering/unit51a_student_approval.json) | 655 | `9ef150c00d4bc1be0cbf75eb705eeb90f0be244ae405c45e2071829607460c67` |
| [finding/assets/taipei_gmm_probabilistic_clustering/unit52_handoff_after_gmm.json](../finding/assets/taipei_gmm_probabilistic_clustering/unit52_handoff_after_gmm.json) | 1146 | `5573c4e4110bc2d3ab2229d09817b5062ed1156ffc28c09d9b13fcc225b8ebab` |
| [finding/assets/taipei_gmm_probabilistic_clustering/workspace_preflight.json](../finding/assets/taipei_gmm_probabilistic_clustering/workspace_preflight.json) | 117399 | `f4a1c2b73f7a08d22e0db7ace5328c69c9f56c83e60a6df697f0129ce84058e2` |
| [finding/taipei_gmm_probabilistic_clustering.ipynb](../finding/taipei_gmm_probabilistic_clustering.ipynb) | 7299135 | `9a22c3b7b996cbabc18c99afb3b3b657c53f9ae7d7e3b64348dda0938dc3f73c` |
| [finding/taipei_gmm_probabilistic_clustering_evidence.py](../finding/taipei_gmm_probabilistic_clustering_evidence.py) | 18205 | `2780d7091e3c5d1a6907cae5bf48402e01f4807a0a6ba331b74644132649c587` |
| [finding/taipei_gmm_probabilistic_clustering_plots.py](../finding/taipei_gmm_probabilistic_clustering_plots.py) | 15937 | `d6828715dd51de07835af8da9e29b35b5385a93fda4ea955ac46c2b37ee72344` |
| [finding/taipei_gmm_probabilistic_clustering_support.py](../finding/taipei_gmm_probabilistic_clustering_support.py) | 26456 | `d30c6125f0067c679d7f7f4234b94f61535eebb998cf2efc048cb77555510899` |
| [finding/validate_taipei_gmm_execution.py](../finding/validate_taipei_gmm_execution.py) | 67237 | `10a074cc93d7dc553632710733598a3d72988ddb54f12addc69a8435dd82e75e` |
| [finding/verify_taipei_gmm_probabilistic_clustering.py](../finding/verify_taipei_gmm_probabilistic_clustering.py) | 16051 | `223bda0cb55aec503f07b09aec6afd99b042b25259d8d8b5277d75e3287894ff` |
| [finding/assets/taipei_gmm_probabilistic_clustering/delivery_manifest.json](../finding/assets/taipei_gmm_probabilistic_clustering/delivery_manifest.json) | 17295 | `03ec73f3ea2ef51bd160ee1d4d88b9016afd2724bb97b072ea046da07b588e2a` |

## 學生交付與停止點

請先審查Notebook、密度／硬分類／Soft差異、Raw／EB與子樣本反證、三玉案例及OptionC定位，再決定GMM、Finding04及正式外部方法。Unit5.2仍須另行明示，不由本次GMM授權推定。實際成員自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 5.1A probabilistic clustering and qualified soft-membership diagnostics`。本次停止Unit5.1A Final Review，不自動開始5.2或Chapter6–7。
