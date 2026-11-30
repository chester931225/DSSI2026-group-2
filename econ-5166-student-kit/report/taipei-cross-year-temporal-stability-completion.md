# Unit 4.6 — Cross-year Temporal Stability Completion Report

2026-11-30；繁體中文。Mode A。

**結果：三組2024固定模型的年度指派及本地技術驗證完成，零模型擬合。M04 K2在455共同里年度ARI=0.200337、直接標籤一致率72.53%，125里轉組；動態路口高低輪廓仍可辨識，但同一批里成員對年度敏感。**

50項本地技術條件通過，不代表研究假說、高度時間穩定性、全組或教授已核准。Finding02與最終模型仍待審查，未開始4.7。


## A. Execution Context


### 1. 本次執行摘要

三組S0固定2024模型共1368列完整里×模型骨架，2025有效1365列、無效3列，皆為公館里。M04 K2／K3及M03 K2年度直接一致率分別72.53%／58.02%／63.52%，共同455里。另完成限定M04 K2 S1與9項門檻比較、19圖及乾淨kernel。全程沒有fit。


### 2. 教師規範及skills

沿用AGENTS.md、PROJECT.md、FINDING-RULES.md、README.md、stat-analysis、data-preparation、maintain-project-context與統計Notebook範本；沒有額外適用GIS／clustering skill。使用既有.venv、DSSI Urban Crash與Microsoft JhengHei，不安裝套件或改環境，不匯出HTML。此為有限事故觀測下的完整行政里描述，圖示實際分布，未虛構獨立樣本信賴區間。


### 3. 團隊分工及實際貢獻

Primary Owner詹明翰（DA）、Collaborator謝子詮（DE）、Reviewer曾翊涵（PM）；共同作者三人保留。以上為預定責任，實際Codex協助程式、固定指派、統計、繪圖與驗證；個別成員人工修改及本單元審查仍待據實登錄，不由角色或Git作者推定。


### 4. Git起始狀態

起始branch=main，HEAD與cached origin/main=0bf430a23c8275a091fe1660a8d941bf660045af，工作區乾淨、暫存區空、無未追蹤檔案。唯讀核對該本機提交新增4.4／4.5共102成果與PROJECT，與前報告當時102 untracked不同；沒有假設學生未提交或已遠端推送。快取不證明即時remote狀態。


### 5. Unit4.6學生授權

學生本次明示接受4.5附限制結果、歷史標籤對齊更正及受影響Ward子樣本摘要停用，維持方案C，授權三2024固定模型指派2025及本指令限定比較。沒有Finding02採用、最終K／Pipeline、4.7或Chapter5–7授權。


### 6. Protocol及執行閘門

新增Protocol 1.0-4.6與unit46_student_approval；引用固定4.5 Protocol及獨立2024決策hash。technical_ready／protocol_approved／chapter4_execution_authorized皆True，authorized_unit=4.6。沒有修改舊驗證器或舊授權。


### 7. 負向測試

實測五項拒絕案例：缺4.6核准、Protocol指紋不符、4.7、Chapter5、Chapter6。全部正確拒絕。正式指派由本單元閘門控制，未以4.5授權越級執行。


### 8. 歷史Ward限制

維持fixed K-means 233列、全部家族2853列、A-M03-K3 Ward_sub 697／B-M04-K3 Ward_sub 348列的原補充與停用限制。本次不引用受影響Ward子樣本Jaccard／對齊輪廓，不做Ward predict／2025建樹。引用的B三候選init1／init50／fixed共450次歷史ARI/NMI已用共同樣本原始標籤獨立重算，且這些家族未映射0列。


### 9. 固定輸入版本

237項前序固定來源逐檔hash一致；既有Chapter2 validator實際執行通過五項固定輸出。4.5 delivery manifest的58項於起始全部核對；本次之後PROJECT依授權更新，其原hash仍保留於歷史manifest，不拿現在hash取代舊expected。分析讀者持續驗證所有必要固定資產，PROJECT屬可變研究脈絡而非模型輸入。


### 10. 三組Reference Models

只取Unit4.2 B-M04-K2、B-M04-K3、B-M03-K2正式模型。原matrix key／SHA、parameter ID、八特徵順序、456 fit IDs、K／effective K、labels、centers、inertia及原configuration完整保存；未選4.3抽樣或4.5敏感度模型替代。



| Model | Matrix key | Matrix SHA | Parameter ID | K | 原配置 |
| --- | --- | --- | --- | --- | --- |
| B-M04-K2 | B:S0:2024:M04:fit | `8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce` | `6b59a6b16847c28187e6f8f14a938f1cc48a549926868c34d32673ee6a5dcef9` | 2 | {'init': 'k-means++', 'n_init': 50, 'max_iter': 300, 'tol': 0.0001, 'algorithm': 'lloyd', 'copy_x': True, 'sample_weight': None, 'n_clusters': 2, 'random_state': 37402} |
| B-M04-K3 | B:S0:2024:M04:fit | `8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce` | `6b59a6b16847c28187e6f8f14a938f1cc48a549926868c34d32673ee6a5dcef9` | 3 | {'init': 'k-means++', 'n_init': 50, 'max_iter': 300, 'tol': 0.0001, 'algorithm': 'lloyd', 'copy_x': True, 'sample_weight': None, 'n_clusters': 3, 'random_state': 37402} |
| B-M03-K2 | B:S0:2024:M03:fit | `423c344c5f541e6d841d73a9d9b200ca59a944200331407f9acf253e8578b8b8` | `29d7cf0a9129e175ae23e5bcd1fd50f8fd9bdd98e3ae4e8314d9a50f35ad7f03` | 2 | {'init': 'k-means++', 'n_init': 50, 'max_iter': 300, 'tol': 0.0001, 'algorithm': 'lloyd', 'copy_x': True, 'sample_weight': None, 'n_clusters': 2, 'random_state': 37402} |



### 11. 2024-only決策凍結

讀取2025研究數值前封存B-M04-K2優先、B-M04-K3與B-M03-K2必要比較。canonical `cfe24b4399e4679af22edc52d71db70196a326acd4a47921fc40aa4c86074328`；檔案SHA `487c25a2ef14a039666fde8e57b23965c3fe3275bcc95db181935f9d6c84ada6`。內含2024內部品質、初始化／固定子樣本、解讀、方法敏感度、反證及距離P90/P95、margin P10。凍結後未改次序或參數；2025非全未見盲測。


## B. Frozen Assignment


### 12. 年度完整樣本

每年保留456里。S0兩年各456列，另限定S1兩年各456列；annual_sample_eligibility共1824列（2年×2規格×456）。三主模型指派表1368列，每列同時保留2024與2025欄位。


### 13. 2024有效資格

2024 S0 A1八項各分母皆正且比例有效，456里。觀測事故總數21,920，僅作有效組成背景，不作人口風險或K-means權重。


### 14. 2025有效資格

2025 S0有效455里，觀測事故總數22,292；公館里原始有效分母均0，比例無法計算。未將無效里填零比例。


### 15. 共同有效行政里

每個S0模型共同455里；2024 full保留456、2024 common455、2025 full／common455分開保存。S1及四種年度×規格共同455。門檻T5／T10各有自己的共同子集合。


### 16. 無法指派行政里

公館里6301100044於2025不可指派；三模型label、最近／次近距離及margin為NA，保存zero_or_missing_feature_denominator原因。保留2024原標籤與地理，不把NA當新群、錯誤分類或真實事故必為零。


### 17. 固定比例先驗

Block-compatible使用原2024共同參考比例與各特徵固定m。alpha／beta與prior IDs直接取Unit3.5已凍結記錄；以正式分子分母獨立驗算，零分母即保留NA，不估計2025先驗。


### 18. 固定Scaler

沿用2024 StandardScaler中心／尺度與parameter ID，依原順序先平滑再標準化，不在2025重新fit或重新中心化。2025群成員平均只作描述，從未取代Scaler或凍結中心。


### 19. 固定權重

M03特徵等權；M04原A1三區塊等權，Temporal每欄2/3、Location欄8/3、Collision每欄8/9，實際矩陣乘sqrt(weight)。沒有重新標準化已加權矩陣或重新設計權重。


### 20. Frozen matrix驗證

S0正式指派使用Unit3.6原2024 fit與2025 frozen_2024矩陣；官方矩陣bytes依賴與canonical fingerprint精確核對。原始分子分母獨立重算與官方矩陣最大差約1.6–1.8e-15，符合rtol1e-8／atol5e-10。重算canonical因浮點運算順序不同而不相同，兩個實際指紋均保存，未替換expected hash。


### 21. 2024標籤重現

三模型固定中心在2024官方矩陣上逐里完全重現原labels；原inertia亦核對。若有差異即阻擋指派，本次未見無法解釋差異。


### 22. 2025固定指派

三個正式2024固定中心對2025最近指派：1365個有效、3個NA。保留原ID語意，沒有fit／fit_predict／partial_fit，沒有新K搜尋、2025 Scaler或先驗估計。


### 23. 最近中心及margin

最近／次近中心依實際平方距離排序；exact ties選原ID較小者，另存依固定容忍的near-tie旗標。absolute margin=d2−d1；relative=(d2−d1)/d2（d2=0時0）。門檻來自原2024分布，沒有依2025調整或轉換成機率。


### 24. 無效與例外處理

無效資格先遮罩，NaN特徵不進入最近中心運算；序列化標籤保留nullable NA。模型群若缺席時品質公式可保留NA，本次三模型及S1的有效K均足夠，無需重擬救援。


## C. Cross-year Stability


### 25. 年度ARI

年度ARI：M04 K2=0.200337、M04 K3=0.140885、M03 K2=0.071038；均以共同455里計算。高2024抽樣穩定性不等於跨年成員穩定。


### 26. 年度NMI

年度NMI（arithmetic normalization）：B-M04-K2=0.139554；B-M04-K3=0.124129；B-M03-K2=0.053178。與ARI為標籤不變的結構指標，不能取代具固定語意的原ID轉移。


### 27. Exact label agreement

原標籤直接一致率依序72.5275%、58.0220%、63.5165%，轉組125／191／166里。沒有Hungarian事後選有利排列。人工全交換案例保留ARI=1、exact agreement=0的概念差異。


### 28. 群組轉移矩陣

原始、row-normalized、column-normalized及全樣本占比矩陣均保存；列為2024，欄為2025，不把行政里轉移稱居民或事故事件移動。三組原始及列標準化矩陣完整列於表三後。


### 29. 群組保留率

M04 K2原群0保留122/185=65.95%，原群1為208/270=77.04%；M04 K3第三群僅71/143=49.65%。見表三。不同群規模影響保留率，不能用全體一致率遮蔽群差。


### 30. Cluster Jaccard

M04 K2原群0／1的Jaccard約0.493927／0.624625，其他模型逐群交集／聯集見表三。固定ID下計算，不拿其他群對齊改善。


### 31. 流入流出

M04 K2原低群流出63、流入62，原高群流出62、流入63；淨變−1／+1但125里轉組。群總量接近不表示成員不變。全部流量及來源占比保存於transition matrices。


### 32. 年度群規模

2024共同樣本M04 K2為185／270，2025為184／271；M04 K3為178／134／143→176／144／135；M03 K2為232／223→240／215。2024 full另含公館里，不能混用456與455的群規模。


### 33. 年度事故輪廓

動態各年實際成員：保存八項原始mean／median／IQR／P5／P95、各分子／有效分母總和、事故分母加權、固定2024先驗平滑與模型空間成員平均。主要年度輪廓見表四，全部八欄與統計在JSON可讀。


### 34. 固定2024成員輪廓

固定2024原群、同455里比較兩年。M04 K2路口原群0／1由49.16%／69.39%變53.79%／66.74%，差由20.23縮至12.95pp；動態2025卻為48.52%／70.27%。固定成員與動態重組兩種目標分開，非因果機制分解。


### 35. 逐里年度變動

每村里／特徵保存兩年的原分子分母、raw、smooth、weighted model及delta_raw／delta_model，另有八維距離。M04 K2低→高63里平均路口+14.99pp，高→低62里−13.60pp；該欄本為分群輸入，非獨立驗證或因果，比例升不必然代表絕對事件增加。


### 36. 年度分布差異

固定2024模型空間逐特徵均數、SD、中位數、分位數、min／max、超出2024範圍數、20共同bins重疊、KS最大CDF差與一維Wasserstein距離。只作描述，不引用假設兩年獨立的p值；行政里配對且空間相依。


### 37. 固定中心距離

逐年最近／次近距離與分布、各群摘要及超過2024 P90／P95旗標保存。超界代表離原中心較遠，不必是資料錯誤或分類無效。沒有變更群中心。


### 38. 年度margin

absolute／relative margin各年及逐群分布與低margin占比保存，P10由2024全456里固定。負silhouette、原fixed子樣本穩定性、Wilson幅寬與margin共同保留，不當成未校準歸屬機率。


### 39. 固定模型平方距離

W frozen＝對原2024中心平方距離總和，另有per-village mean、RMS。W member由實際成員平均計算；核對W frozen=W member+Σng||member mean−fixed center||²，不稱為重新最佳化K-means inertia。


### 40. 2025內部品質

固定前處理下2025 descriptive silhouette、逐群與負值占比、CH、DB及BSS/TSS均保存，CH／DB依當年成員平均。M04 K2的2025 silhouette約0.211高於2024約0.193，但年度ARI僅0.200；內部分離與年度成員一致性不同。未因此重擬。


## D. Robustness and Spatial Analysis


### 41. 低分母年度穩定性

按兩年較小最低分母分1–4、5–9、10–19、20–49、50–99、100+。M04 K2的1–4組N10一致90%，5–9組N23約52.17%，100+組N35約88.57%；沒有單調分母關係。公館里NA；群英里兩年最低2／2、原群1維持；平等里3／1、原群0維持，其他低分母里列表可查。


### 42. T0／T5／T10

共同T0／T5／T10=455／445／422；2024各456／445／432，2025各455／451／433。三模型只改比較集合，不重新估計先驗、Scaler或中心。M04 K2一致72.53%／72.13%／73.22%，不能把年度轉組僅歸低分母；表五列三模型全部9比較與面積涵蓋。


### 43. S1限定敏感度

限定M04 K2，2024S1與2025S1都用原2024S0先驗／Scaler／權重／中心。四種年度×規格共同455里；S1年度ARI=0.200503、一致率72.53%，矩陣[[124, 62], [63, 206]]。兩年S0/S1各3里不同，沒有把重新擬合S1中心混用；無S2/S3年度分析。


### 44. 年度樣本涵蓋

2024 full固定地理268.550083831km²；共同／門檻覆蓋另依實際里碼計算，事故涵蓋只是組成背景而非暴露或權重。T10共同422里，面積涵蓋與各區構成均保存，不把共同樣本排除當作模型錯誤。


### 45. 群組地圖

三模型各一幅2024／2025雙面板圖，完整456里、12區、EPSG3826、同模型跨年同色、原ID不變，2025公館里灰色／斜線。不同模型同色不代表天然對應，暫名未正式核准。


### 46. 轉移地圖

每模型另繪維持／轉移／NA與2025低margin／大距離的地圖，直接源自序列化指派。未修復幾何、重跑spatial join或下載資料，保留邊界微小重疊／孔洞。地理位置不作環境或交通量因果推論。


### 47. 行政區年度分布

temporal_geographic_diagnostics逐模型／年度保存12區×群計數、區內占比、群固定面積、無效里名單；群分布隨轉移而變，與人口／土地使用／負擔未作比較。


### 48. 無效與低可靠性里

公館里每模型保留invalid reason。其餘有效里保存2024／2025低margin、距離超界、Wilson寬度、silhouette及2024 fixed穩定性；低可靠性是描述性旗標，不強制排除或重新指派。


## E. Research Interpretation


### 49. M04 K2年度解讀

2024優先候選M04 K2的動態路口高低輪廓維持，但年度125/455轉組、ARI0.200337、保留率65.95%／77.04%，不得宣稱高度時間成員穩定。T10及S1結果接近，不足消除此限制。


### 50. M04 K3年度解讀

M04 K3三群動態路口平均2025約72.71%／46.99%／62.28%，但191里轉移、原第三群保留49.65%，年度ARI0.140885。第三群實質特徵須連同八特徵輪廓及時間限制解讀；歷史Ward_sub對齊後摘要仍停用。


### 51. M03 K2年度解讀

M03 K2年度ARI0.071038、直接一致63.52%、166里轉組。原2024 fixed抽樣ARI中位約0.487、Raw/EB與S1敏感性並列，不能因保留相對側撞／深夜方向就稱成員年度穩健。未更換2024凍結比較地位。


### 52. 路口高低輪廓

M04 K2動態原始低／高路口差2024共同約20.23pp、2025約21.75pp；有效事故分母加權與固定先驗平滑亦保留高低方向。2025共同未加權位置BSS占比約81.75%，主要仍位置導向，非完整多面向自然型態。固定成員差縮小須同時回報。


### 53. 成員與輪廓區別

動態輪廓回答當年被固定規則分到某群的事故組成；固定成員回答原群所在地相同里集合如何變化；exact agreement／Jaccard回答成員是否留下。三者不同，不以一種替代另一種。


### 54. Finding02支持

Finding02的年度支持限B-M04 K2固定分類：2025仍有路口導向動態差異，S1及T10與主結果接近，原始／加權／平滑方向一致。不是由獨立外部資料驗證，路口本身是輸入。


### 55. Finding02反對

125里轉組、ARI0.2003、固定2024成員差收斂及4.5權重／strict／A2／leave-out限制均為反證。Finding02輪廓評為Supported with qualification，成員Temporally sensitive；仍Pending student review。


### 56. Route A／B主張

RouteA Pooled M03 K3支持有明定前處理條件的多面向描述分類，方法證據來自4.4／4.5。RouteB支持2024固定模型對2025的分類／轉移與輪廓描述；M04 K2僅位置導向比較，年度成員有限一致，不能跨Pipeline／K替代A的驗證。


### 57. 未獲同模型年度驗證限制

本次未建立2024 M03 K3候選，故A-M03 K3沒有同模型的年度凍結指派證據；Pooled中心本已含2025，不能拿來稱2024-only驗證。此限制交由4.7明列，沒有臨時擴大分析。


### 58. Unit4.7候選建議

條件式建議保留Pooled M03 K3作多面向描述主模型候選、M04 K2為位置導向對照；仍須4.7正式比較與凍結。RouteB保留原2024 M04 K2優先與兩比較候選，不因2025結果改史。Chapter5只於後續授權後使用最終凍結標籤及品質旗標，未在本次作外部比較。


## F. Delivery and Acceptance


### 59. 實際指派及比較數

主S0三模型1368列（1365有效2025、3 NA）；每模型一個T0年度比較、9個T0/T5/T10比較（含與主T0相同的三個），一項S1年度比較與兩項S0/S1同年比較；S1另有456里骨架。不以重複T0宣稱更多獨立驗證。


### 60. 模型重新擬合

0個重新擬合。程式中的KMeans、Agglomerative及Scaler fit方法被阻擋；所有中心與參數來自原檔，2025群平均只作描述。曾修正正式CSV的__MISSING__讀取及明確改以官方序列化矩陣指派，重算本單元尚在建置的指派結果，沒有任何模型fit或事後調參。


### 61. 實際圖表

19組實際資料圖，覆蓋流程／資格、ARI/NMI／exact、轉移／流向／保留、動態與固定成員、逐里變動、距離／margin／分母、門檻／S1、年度／轉移可靠性地圖及整合。圖軸／圖例、原標籤及同模型配色一致；原始、加權和平滑亦有專圖。

- [01-freeze-and-eligibility.png](../finding/assets/taipei_cross_year_temporal_stability/01-freeze-and-eligibility.png)
- [02-membership-and-retention.png](../finding/assets/taipei_cross_year_temporal_stability/02-membership-and-retention.png)
- [03-transition-matrices.png](../finding/assets/taipei_cross_year_temporal_stability/03-transition-matrices.png)
- [04-membership-flows.png](../finding/assets/taipei_cross_year_temporal_stability/04-membership-flows.png)
- [05-dynamic-annual-profiles.png](../finding/assets/taipei_cross_year_temporal_stability/05-dynamic-annual-profiles.png)
- [06-fixed-cohort-changes.png](../finding/assets/taipei_cross_year_temporal_stability/06-fixed-cohort-changes.png)
- [07-individual-feature-change.png](../finding/assets/taipei_cross_year_temporal_stability/07-individual-feature-change.png)
- [08-frozen-distance-margin.png](../finding/assets/taipei_cross_year_temporal_stability/08-frozen-distance-margin.png)
- [09-low-denominator-agreement.png](../finding/assets/taipei_cross_year_temporal_stability/09-low-denominator-agreement.png)
- [10-threshold-temporal-sensitivity.png](../finding/assets/taipei_cross_year_temporal_stability/10-threshold-temporal-sensitivity.png)
- [11-S1-temporal-sensitivity.png](../finding/assets/taipei_cross_year_temporal_stability/11-S1-temporal-sensitivity.png)
- [12-location-dynamic-fixed-cohort.png](../finding/assets/taipei_cross_year_temporal_stability/12-location-dynamic-fixed-cohort.png)
- [13-annual-map-B-M04-K2.png](../finding/assets/taipei_cross_year_temporal_stability/13-annual-map-B-M04-K2.png)
- [14-annual-map-B-M04-K3.png](../finding/assets/taipei_cross_year_temporal_stability/14-annual-map-B-M04-K3.png)
- [15-annual-map-B-M03-K2.png](../finding/assets/taipei_cross_year_temporal_stability/15-annual-map-B-M03-K2.png)
- [16-transition-reliability-B-M04-K2.png](../finding/assets/taipei_cross_year_temporal_stability/16-transition-reliability-B-M04-K2.png)
- [17-transition-reliability-B-M04-K3.png](../finding/assets/taipei_cross_year_temporal_stability/17-transition-reliability-B-M04-K3.png)
- [18-transition-reliability-B-M03-K2.png](../finding/assets/taipei_cross_year_temporal_stability/18-transition-reliability-B-M03-K2.png)
- [19-integrated-temporal-evidence.png](../finding/assets/taipei_cross_year_temporal_stability/19-integrated-temporal-evidence.png)


### 62. 獨立驗證

獨立程序核對三模型S0與限定S1、固定轉換／matrix來源、2024重現、2025最近／次近、tie、主轉移及9門檻、群Jaccard、50個群輪廓、分子分母／加權／固定成員、WSS分解、品質及區塊、地理與450項歷史原標籤ARI/NMI。620舊檔案hash一致。


### 63. 人工案例

8項必要人工案例均通過：相同群、完全交換、部分缺失、零分母、等距、固定Scaler、列／欄轉移分母、固定／成員WSS分解。完全交換確認ARI1但exact0；案例不是臺北市實質證據。


### 64. Notebook執行

乾淨DSSI Urban Crash kernel完整8個code cells，19內嵌PNG、0 error、0 fit；包含實際前十筆、所有實際用變數摘要、圖表與獨立驗證輸出。Windows Jupyter ACL依既有流程以沙箱外kernel啟動，未裝任何套件。



| 套件／環境 | 實際版本 |
| --- | --- |
| Python | 3.12.2 |
| numpy | 2.5.5 |
| pandas | 3.1.1 |
| scipy | 1.18.1 |
| scikit-learn | 1.9.1 |
| geopandas | 1.2.0 |
| shapely | 2.2.0 |
| pyproj | 3.8.0 |
| matplotlib | 3.11.2 |
| nbclient | 0.11.0 |



### 65. 新增及修改檔案

新增60項正式檔案（含本報告）、最小更新PROJECT；原4.4／4.5成果均保持。內含來源pins、授權、凍結決策、各CSV/JSON、19PNG、Notebook、必要Helper／驗證與交接。忽略的data/temp僅存建置與查核腳本。


### 66. 檔案大小及SHA

下方逐檔列bytes及SHA。delivery manifest不含自己與本敘述報告以避免循環；報告列manifest自身hash。PROJECT標為mutable project context，其歷史expected未改。正式檔案均未超25MiB，未改LFS。



| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [finding/taipei_cross_year_temporal_stability.ipynb](../finding/taipei_cross_year_temporal_stability.ipynb) | 6203270 | `685de00107c219377ab5a481c5c48b1c417b4332f3fa6d6a96420f528c5ade48` |
| [finding/taipei_cross_year_temporal_stability_support.py](../finding/taipei_cross_year_temporal_stability_support.py) | 37248 | `cf37e665289402e6f4087fa051fe91dbf5ffc77ac1a7278b7aae4655890b67bd` |
| [finding/taipei_cross_year_temporal_stability_plots.py](../finding/taipei_cross_year_temporal_stability_plots.py) | 15480 | `f4763980bd16f24457d7698ddb6e64ca1455ea1d3dca47e51ca87285d1ec0141` |
| [finding/verify_taipei_cross_year_temporal_stability.py](../finding/verify_taipei_cross_year_temporal_stability.py) | 19908 | `ccd57b62f5c0dd1b8a77ae63e183a6c21800a174055e63612894f9bf4274ed31` |
| [finding/validate_taipei_temporal_execution.py](../finding/validate_taipei_temporal_execution.py) | 39882 | `1a83057b2a961c9a6007857e5e6a521795d9999abdd74871ce854350c903ea6d` |
| [finding/assets/taipei_cross_year_temporal_stability/01-freeze-and-eligibility.png](../finding/assets/taipei_cross_year_temporal_stability/01-freeze-and-eligibility.png) | 117266 | `c7f5195dd2e75ef1e553f112f493973c0252bb4ee1d8891bc37417c6ac427af2` |
| [finding/assets/taipei_cross_year_temporal_stability/02-membership-and-retention.png](../finding/assets/taipei_cross_year_temporal_stability/02-membership-and-retention.png) | 74845 | `ad46e386fae67425d0eaeba980b55e755163eb8baebc3d2ba85afc45b26ad1fa` |
| [finding/assets/taipei_cross_year_temporal_stability/03-transition-matrices.png](../finding/assets/taipei_cross_year_temporal_stability/03-transition-matrices.png) | 144756 | `1ed3514308e7141076497569c7901e81c6c3fb88360528cd5691834576ae925c` |
| [finding/assets/taipei_cross_year_temporal_stability/04-membership-flows.png](../finding/assets/taipei_cross_year_temporal_stability/04-membership-flows.png) | 133983 | `d942f4d451d1a6c787bb9dbdb286d5abd353031f5670305fbc41e05109b00fe8` |
| [finding/assets/taipei_cross_year_temporal_stability/05-dynamic-annual-profiles.png](../finding/assets/taipei_cross_year_temporal_stability/05-dynamic-annual-profiles.png) | 217557 | `62277c2e690b5228b0a9ac271f2b03c1f7152f1baf2ce5cbd8408ce69eddd7c8` |
| [finding/assets/taipei_cross_year_temporal_stability/06-fixed-cohort-changes.png](../finding/assets/taipei_cross_year_temporal_stability/06-fixed-cohort-changes.png) | 158736 | `737d27068f65f59ca9a90fb96e08301324fc89ce2fff7be9ef32820673b25504` |
| [finding/assets/taipei_cross_year_temporal_stability/07-individual-feature-change.png](../finding/assets/taipei_cross_year_temporal_stability/07-individual-feature-change.png) | 143797 | `8bda32079709b31e0e2a129ca611a21bbe0586fc17a7852b4145a11addb49b88` |
| [finding/assets/taipei_cross_year_temporal_stability/08-frozen-distance-margin.png](../finding/assets/taipei_cross_year_temporal_stability/08-frozen-distance-margin.png) | 155752 | `0939cefe90f5d473f2af0384e3dced91f8a383834bbba6dbeee8f5a1d131f9ab` |
| [finding/assets/taipei_cross_year_temporal_stability/09-low-denominator-agreement.png](../finding/assets/taipei_cross_year_temporal_stability/09-low-denominator-agreement.png) | 111613 | `5ef98f2d951793573608c879a39299cf2f8e8308f0c75fd5da9ea3c682b329b8` |
| [finding/assets/taipei_cross_year_temporal_stability/10-threshold-temporal-sensitivity.png](../finding/assets/taipei_cross_year_temporal_stability/10-threshold-temporal-sensitivity.png) | 89058 | `3a9502758917c8aa6bd99bc9a73173c3fa678ba4741332c3153c3f955c71257b` |
| [finding/assets/taipei_cross_year_temporal_stability/11-S1-temporal-sensitivity.png](../finding/assets/taipei_cross_year_temporal_stability/11-S1-temporal-sensitivity.png) | 72195 | `13b5db9f6923360b3ab38ae9cde6e33af1a3330e28ca5a86709b7d3b082cb98c` |
| [finding/assets/taipei_cross_year_temporal_stability/12-location-dynamic-fixed-cohort.png](../finding/assets/taipei_cross_year_temporal_stability/12-location-dynamic-fixed-cohort.png) | 127736 | `946ce9e7bc9711c829bc9377cac96644324ce2a0c525eacf0e21e716c909bd71` |
| [finding/assets/taipei_cross_year_temporal_stability/13-annual-map-B-M04-K2.png](../finding/assets/taipei_cross_year_temporal_stability/13-annual-map-B-M04-K2.png) | 468476 | `604928602eca37d1c5f7d0c604db0d14569a1ee120c961d848e29b824acea20f` |
| [finding/assets/taipei_cross_year_temporal_stability/14-annual-map-B-M04-K3.png](../finding/assets/taipei_cross_year_temporal_stability/14-annual-map-B-M04-K3.png) | 478447 | `3f5b1713c972141064fc21ab6e0511b4cabbb5232070096b2235d4eeb40f5c9b` |
| [finding/assets/taipei_cross_year_temporal_stability/15-annual-map-B-M03-K2.png](../finding/assets/taipei_cross_year_temporal_stability/15-annual-map-B-M03-K2.png) | 469962 | `c4fd32a78204e0ed850d1f74535e000f3fd383de8f8746f3cec963973a9eb8ce` |
| [finding/assets/taipei_cross_year_temporal_stability/16-transition-reliability-B-M04-K2.png](../finding/assets/taipei_cross_year_temporal_stability/16-transition-reliability-B-M04-K2.png) | 429232 | `f58528d2f9561e264cb54f7f6ece2089f2dc3e2c21b79574d51ba445e225e713` |
| [finding/assets/taipei_cross_year_temporal_stability/17-transition-reliability-B-M04-K3.png](../finding/assets/taipei_cross_year_temporal_stability/17-transition-reliability-B-M04-K3.png) | 443192 | `82341cf92b9ceb597e7e0ecd406682ee5eeaee5cb711415d369910d7dd64c1a9` |
| [finding/assets/taipei_cross_year_temporal_stability/18-transition-reliability-B-M03-K2.png](../finding/assets/taipei_cross_year_temporal_stability/18-transition-reliability-B-M03-K2.png) | 435863 | `0dd03faa7012da7c60b2f724d62ed637561092a00d245020bd323b4e7763535c` |
| [finding/assets/taipei_cross_year_temporal_stability/19-integrated-temporal-evidence.png](../finding/assets/taipei_cross_year_temporal_stability/19-integrated-temporal-evidence.png) | 104482 | `36b244a01ca04c9d249832be6f90452d194c39bb921390937ae713479a37236f` |
| [finding/assets/taipei_cross_year_temporal_stability/analysis_ready_validation.json](../finding/assets/taipei_cross_year_temporal_stability/analysis_ready_validation.json) | 23977 | `d945ba9a1d11a98b0edc8c739cea59a26c940b4a709289c9ffa4a40aecbe6b8d` |
| [finding/assets/taipei_cross_year_temporal_stability/analysis_variable_summary.json](../finding/assets/taipei_cross_year_temporal_stability/analysis_variable_summary.json) | 93049 | `81df63b3f05e4935269528a7282a70085abd776c7b247924c9010f4fc4757eec` |
| [finding/assets/taipei_cross_year_temporal_stability/annual_cluster_profiles.json](../finding/assets/taipei_cross_year_temporal_stability/annual_cluster_profiles.json) | 179926 | `c6beb8ce02870be3b06ea888cf6b04d97c84ed841a9d605f16cf63772a876f75` |
| [finding/assets/taipei_cross_year_temporal_stability/annual_sample_eligibility.csv](../finding/assets/taipei_cross_year_temporal_stability/annual_sample_eligibility.csv) | 284267 | `f515333c2f7b6a4a248773c4a7767f24e11acaf5881f53f18108d23d71615640` |
| [finding/assets/taipei_cross_year_temporal_stability/cluster_transition_matrices.json](../finding/assets/taipei_cross_year_temporal_stability/cluster_transition_matrices.json) | 4814 | `3929560d0eab419393f6269795d7aab3d34b6600621d34ccf22cb58da08fe36a` |
| [finding/assets/taipei_cross_year_temporal_stability/clustering_analysis_protocol_approved_v1_0_4_6.json](../finding/assets/taipei_cross_year_temporal_stability/clustering_analysis_protocol_approved_v1_0_4_6.json) | 1253 | `8a88c53d108eac336496aa82ca62624d369bfaf270da9139702a9e88e1f99752` |
| [finding/assets/taipei_cross_year_temporal_stability/execution_readiness.json](../finding/assets/taipei_cross_year_temporal_stability/execution_readiness.json) | 37597 | `141e951637febb9b063de50ff8cf7770b245af33606d655c10831df221793ebb` |
| [finding/assets/taipei_cross_year_temporal_stability/figure_manifest.json](../finding/assets/taipei_cross_year_temporal_stability/figure_manifest.json) | 3490 | `b327127c26e243d44c8c619d0ed7f5a0d9a8e9d0519498a22fef8070ef21d567` |
| [finding/assets/taipei_cross_year_temporal_stability/fixed_cohort_profiles.json](../finding/assets/taipei_cross_year_temporal_stability/fixed_cohort_profiles.json) | 90086 | `5c8c225844432c330d46743b9733fa8ee22fe37b1afbe34e3072ca947dd3f824` |
| [finding/assets/taipei_cross_year_temporal_stability/frozen_preprocessing_verification.json](../finding/assets/taipei_cross_year_temporal_stability/frozen_preprocessing_verification.json) | 1659 | `0b5442707edc1aeadd6c3df4f6459d328d19853084f342be3bab8bb394b14ede` |
| [finding/assets/taipei_cross_year_temporal_stability/historical_label_invariant_verification.json](../finding/assets/taipei_cross_year_temporal_stability/historical_label_invariant_verification.json) | 81803 | `fb5dd45336c6ddc2e23f9fd39c0724f97d611094e3f9a1a064b80b2edb15332e` |
| [finding/assets/taipei_cross_year_temporal_stability/notebook_execution_validation.json](../finding/assets/taipei_cross_year_temporal_stability/notebook_execution_validation.json) | 252 | `1c5c5ca3e002e8d914215da7c64c45d839a88dbeaa227f6785146e9f8a48dee2` |
| [finding/assets/taipei_cross_year_temporal_stability/notebook_input_bindings.json](../finding/assets/taipei_cross_year_temporal_stability/notebook_input_bindings.json) | 4580 | `e6ddf8b7ee0472d433693222cf5eef2a4d8799ee64243d3d125e411be99018b3` |
| [finding/assets/taipei_cross_year_temporal_stability/research_finding_02_temporal_addendum.json](../finding/assets/taipei_cross_year_temporal_stability/research_finding_02_temporal_addendum.json) | 64745 | `0aaedb5074a01e92357ab3986a3b8a0b231813ab3ddef7966c6074d15690f446` |
| [finding/assets/taipei_cross_year_temporal_stability/route_b_2024_frozen_model_decision.json](../finding/assets/taipei_cross_year_temporal_stability/route_b_2024_frozen_model_decision.json) | 168327 | `487c25a2ef14a039666fde8e57b23965c3fe3275bcc95db181935f9d6c84ada6` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_cluster_assignments.csv.gz](../finding/assets/taipei_cross_year_temporal_stability/temporal_cluster_assignments.csv.gz) | 218384 | `10a99f79d4a27384c84bb3e3d71920028d89b247c79352f379197c1760c87a35` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_distance_diagnostics.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_distance_diagnostics.json) | 58729 | `32b5e5d08851df00183e0e60ece68734dd1fa5b32befb7dac4f4a5c2fc077a2c` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_evidence_summary.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_evidence_summary.json) | 328503 | `2b0f1ed2aae731a2a3282504dc1fb467158cdf4f4123fd7be609a63764199845` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_execution_summary.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_execution_summary.json) | 1032 | `81cd1bfa0e689813e95bf53e65b3efcb82d47fdc4d8a531ebf5ab18c3bcb028b` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_feature_distribution_shift.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_feature_distribution_shift.json) | 33636 | `31fc4f4a7c509a7aa5c4870762b3cd9f6ba0ea6c4d150bac07dc7ec5904e8363` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_geographic_diagnostics.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_geographic_diagnostics.json) | 12876 | `86562a0c2e81bd49fc4268876a1c55ebf08fa48613659e4df870a1c68fa5ba27` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_low_denominator_diagnostics.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_low_denominator_diagnostics.json) | 21698 | `d8c7a17e6920665c001a1abea3cc9edbacf348ce09f4c0e3ce8fe7d519bd93e3` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_membership_metrics.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_membership_metrics.json) | 32918 | `ed142d7df3f45ddccf3fb40093be49f51142b9600fc530ee7fecb5cabed34e6e` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_model_registry.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_model_registry.json) | 131077 | `0b32706da35cc0f63ce27fbe2cf909dbd6b4dbb9456ae700e9a89daeda484549` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_reproducibility.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_reproducibility.json) | 1505 | `33f6286d5defb512b4a5a7f5c1adb879a3573fad8a56a6c2c7d37a494b2995eb` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_S1_assignments.csv.gz](../finding/assets/taipei_cross_year_temporal_stability/temporal_S1_assignments.csv.gz) | 72389 | `48f44a5f5268ac8cae84bf5fddfe3e31e39ff64e28045369df6efb6ec6a5f0b0` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_S1_feature_changes.csv.gz](../finding/assets/taipei_cross_year_temporal_stability/temporal_S1_feature_changes.csv.gz) | 238651 | `b50ccfb2c291e5fac71c35a6b13cd826b6ca575745c00bb455fb8933bc615476` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_spatial_sensitivity.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_spatial_sensitivity.json) | 94886 | `2f935f8390a00bbc2a3d050296b389f93a24013f35e8c45f94072314b7dbf751` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_threshold_sensitivity.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_threshold_sensitivity.json) | 111439 | `9088f2a39730ebbb03a33bf39e1209fe7ce25f088bfe590e313ac98c185bb6b4` |
| [finding/assets/taipei_cross_year_temporal_stability/temporal_transition_feature_changes.json](../finding/assets/taipei_cross_year_temporal_stability/temporal_transition_feature_changes.json) | 57805 | `c6465bad88524ac9f14b60f5c1f9e2c7e58e92fba95d85291ea612b15c8acbd5` |
| [finding/assets/taipei_cross_year_temporal_stability/unit46_acceptance_review.json](../finding/assets/taipei_cross_year_temporal_stability/unit46_acceptance_review.json) | 12510 | `48e74f03db6fb91d24bea23044aa45870d28bc5a9275d6f7f684a681fcb0feb6` |
| [finding/assets/taipei_cross_year_temporal_stability/unit46_student_approval.json](../finding/assets/taipei_cross_year_temporal_stability/unit46_student_approval.json) | 676 | `7030b6e13ee1f603aac81bba718324a5f443aa8803a351be6a8c6006d1169d45` |
| [finding/assets/taipei_cross_year_temporal_stability/unit47_handoff.json](../finding/assets/taipei_cross_year_temporal_stability/unit47_handoff.json) | 9056 | `dfaaf73bef0c720703067ffb6633f3c1f58d79c0c084904931d693b9ca4203b6` |
| [finding/assets/taipei_cross_year_temporal_stability/village_temporal_feature_changes.csv.gz](../finding/assets/taipei_cross_year_temporal_stability/village_temporal_feature_changes.csv.gz) | 710916 | `93f9d65feffe32be6cc199431fc2bb28425aef158ae089ffdc66c384fe2f62cc` |
| [finding/assets/taipei_cross_year_temporal_stability/delivery_manifest.json](../finding/assets/taipei_cross_year_temporal_stability/delivery_manifest.json) | 14711 | `5fa599f3760ffc71d8d7f9da17008d59c57452a6b383f43fb93f5d97c83a663a` |
| [PROJECT.md](../PROJECT.md) | 308604 | `62704f0247cd64350da3427915e5a03497eb24a30dc004587767f442f6fb7d52` |



### 67. PROJECT更新

更新4.5學生接受／Ward限制、現行4.6焦點／分工、2024決策、年度數值與研究限制、三個Data Artifact索引、4.7交接及待審查／待提交。只將已核對的4.4／4.5本機提交加回相符貢獻列，不推定人員實際工作或遠端狀態。


### 68. 前序成果保護

620既有檔案（授權更新PROJECT除外）bytes hash受保護；raw、Chapter0–3、4.1–4.5、舊expected／Protocol／模型未改。原Finding01、Finding02各版、舊架構、共同作者、授權及ModeA/B固定ZIP依賴保留，無完整ModeB或跨機器重現宣稱。


### 69. Git最終狀態

最終branch=main；HEAD與cached origin/main仍0bf430a23c8275a091fe1660a8d941bf660045af；暫存區空、PROJECT修改、60項4.6未追蹤成果。Codex未fetch、stage、commit、push、pull、reset、切分支或其他Git寫入；即時遠端未核對。


### 70. 人工貢獻及審查

Codex協助本地執行與驗證；DA／DE／PM是預定責任。學生明示接受4.5技術結果，但本單元人工驗收、各成員實際工作、教授及全組確認尚待紀錄。共同作者保留，不虛構Git身分或貢獻。


### 71. Acceptance逐項

50項皆核對本地技術條件與明示範圍，下表各列具體證據。這不表示假說被證實、成員高度時間穩定、Finding02正式採用或人工作業已審查；研究反證保留。



| # | 驗收條件 | 狀態 | 實際證據與限制 |
| --- | --- | --- | --- |
| 1 | Unit 4.6 學生授權完整。 | 通過（本地技術） | unit46_student_approval.json：明示接受4.5附限制結果及本次三候選固定指派。 |
| 2 | 授權閘門及負向測試通過。 | 通過（本地技術） | execution_readiness：5項拒絕測試；缺授權／篡改Protocol／4.7／Chapter5／Chapter6。 |
| 3 | 方案 C 研究架構維持。 | 通過（本地技術） | 237固定來源含研究架構2.0；原檔雜湊一致。 |
| 4 | 歷史 Ward 證據限制正確執行。 | 通過（本地技術） | Ward scope notice沿用；450次歷史ARI/NMI只核對原標籤init1/init50/fixed，不用受限制Ward摘要。 |
| 5 | 前序固定資料及成果版本一致。 | 通過（本地技術） | 237項前序檔案及五項Chapter2輸出；舊4.5 manifest的全部必要資產一致。PROJECT初始雜湊另在preflight核對。 |
| 6 | 三組 2024 Reference Models 正確。 | 通過（本地技術） | temporal_model_registry：固定三個Unit4.2模型／center／parameter ID／fit IDs。 |
| 7 | 2024-only 候選決策於 2025 分析前凍結。 | 通過（本地技術） | 獨立2024 decision canonical及bytes SHA已在2025實際研究分析前保存，原檔未改。 |
| 8 | 2024 與 2025 樣本資格正確。 | 通過（本地技術） | annual_sample_eligibility及原始分子分母：S0 456／455、共同455。 |
| 9 | 完整 456 里骨架保留。 | 通過（本地技術） | 三主模型1368列，另S1 456列；無刪除行政里。 |
| 10 | 零分母及無法指派狀態正確。 | 通過（本地技術） | 公館里最低分母2025=0；3個主模型label及距離NA，invalid reason保存。 |
| 11 | 2024 比例先驗正確凍結。 | 通過（本地技術） | 正式2024 alpha/beta、prior IDs逐項與Unit3.5原檔相同。 |
| 12 | 2024 Scaler 正確凍結。 | 通過（本地技術） | 2024 center/scale及parameter canonical一致；沒有fit。 |
| 13 | Feature weights 正確。 | 通過（本地技術） | M03特徵等權；M04原三區塊權重及平方根，無改權。 |
| 14 | 2025 frozen matrix 驗證通過。 | 通過（本地技術） | frozen_preprocessing_verification：官方矩陣SHA精確一致，獨立重算最大差1.8e-15在既定容忍內；未取代expected hash。 |
| 15 | 2024 固定中心可重現原標籤。 | 通過（本地技術） | 三模型2024標籤逐里完全重現，官方矩陣來源與fit IDs核對。 |
| 16 | 三組 2025 固定指派完成。 | 通過（本地技術） | 主模型1365有效2025指派／3 NA。 |
| 17 | 最近及次近群中心距離正確。 | 通過（本地技術） | 獨立cdist及原中心，逐里最近／次近label與距離核對。 |
| 18 | Margin 與 tie 處理正確。 | 通過（本地技術） | absolute及relative margin與exact/near tie逐列核對；人工距離並列取原ID較小者。 |
| 19 | 年度比較使用共同有效行政里。 | 通過（本地技術） | S0共同455里，S1及四種年度×規格共同455，門檻另定子集合。 |
| 20 | ARI／NMI 正確。 | 通過（本地技術） | 獨立sklearn ARI/NMI核對S0三模型、9門檻及S1／跨規格。 |
| 21 | Exact label agreement 正確。 | 通過（本地技術） | 直接比較原2024群ID，非對齊後最佳一致率。 |
| 22 | 未以事後標籤對齊提高一致率。 | 通過（本地技術） | 未呼叫年度Hungarian；人工全交換ARI1但exact agreement0。 |
| 23 | 群組轉移矩陣正確。 | 通過（本地技術） | 原始計數、列／欄及全樣本比例矩陣逐項核對。 |
| 24 | 群組保留率及流入流出正確。 | 通過（本地技術） | 每群對角線／row保留、column來源、淨流量及流入流出獨立公式。 |
| 25 | Cluster-level Jaccard 正確。 | 通過（本地技術） | 以交集／聯集計算各群Jaccard，非對齊其他群。 |
| 26 | 年度原始事故輪廓正確。 | 通過（本地技術） | 動態2024 full／common及2025 full／common原始均數、中位數、分位數與有效N。 |
| 27 | 等里及事故加權比例明確區分。 | 通過（本地技術） | 逐特徵分子／有效分母總和核對；等里、分母加權與固定先驗平滑分開。 |
| 28 | 固定 2024 成員輪廓正確。 | 通過（本地技術） | 固定2024原群在共同里上，兩年同成員集合逐項核對。 |
| 29 | 逐里年度特徵差異正確。 | 通過（本地技術） | delta_raw、delta_model及八維變動距離獨立計算。 |
| 30 | 年度特徵分布診斷正確。 | 通過（本地技術） | 各特徵分位數、20共用bins重疊、KS/Wasserstein描述性距離與超界名單／旗標；不採獨立樣本p值。 |
| 31 | 固定群中心平方距離正確。 | 通過（本地技術） | W frozen及逐里mean squared/RMS由原中心獨立核對。 |
| 32 | 成員平均 WSS／BSS 及代數分解正確。 | 通過（本地技術） | TSS=WSS+BSS；W frozen=W member+center offset；群平均僅描述。 |
| 33 | 2025 描述性內部評估正確。 | 通過（本地技術） | 獨立silhouette、CH、DB及逐群負silhouette、共同空間區塊BSS，無重擬。 |
| 34 | 低分母診斷完整。 | 通過（本地技術） | 六分母組、Wilson width、原silhouette／margin與特殊里逐列診斷。 |
| 35 | T0／T5／T10 共同樣本正確。 | 通過（本地技術） | T0 456／455／455，T5 445／451／445，T10 432／433／422，僅限制比較集合。 |
| 36 | S1 敏感度使用相同凍結模型。 | 通過（本地技術） | S1限定M04 K2；兩年均用原2024 S0先驗／Scaler／權重／中心。 |
| 37 | 未重新擬合 2025 模型。 | 通過（本地技術） | fit_calls=0；程序內KMeans／Scaler等fit、fit_predict、partial_fit均被阻擋。 |
| 38 | 年度地理資料連接正確。 | 通過（本地技術） | village_id一對一；456里、12區、EPSG3826及固定面積逐群核對。 |
| 39 | 年度群組地圖與原標籤一致。 | 通過（本地技術） | 六幅主要年度／轉移可靠性地圖直接用原ID欄；同模型跨年配色一致，NA保留。 |
| 40 | 主要候選及比較候選定位正確。 | 通過（本地技術） | B-M04 K2優先及兩比較候選由2024封存；沒有2025事後改選。 |
| 41 | Route A／B 結論限制清楚。 | 通過（本地技術） | RouteA Pooled M03 K3同模型年度證據仍不足，不借用不同B Pipeline／K結果。 |
| 42 | Finding 02 年度支持及反對證據完整。 | 通過（本地技術） | Finding02 temporal addendum同列動態輪廓、固定成員差縮小、125轉組及方法／分母反證。 |
| 43 | 未使用外部變數選模。 | 通過（本地技術） | 僅DatasetA及識別／資格／品質／必要固定地理；B/C僅整表結構驗證，無研究比較或選模。 |
| 44 | 未依 2025 結果修改 2024-only 決策。 | 通過（本地技術） | 2024 decision bytes與canonical保持原值，2025結果不回寫其優先次序。 |
| 45 | Notebook 從乾淨 kernel 完整執行。 | 通過（本地技術） | DSSI Urban Crash乾淨kernel 8個code cells、19圖、0 error。 |
| 46 | 獨立驗證及人工案例通過。 | 通過（本地技術） | 獨立程序50個群輪廓／4模型規格、450歷史原標籤比較及8人工案例通過，零fit。 |
| 47 | 正式資料及模型成果受保護。 | 通過（本地技術） | 620個既有檔案（PROJECT授權更新除外）bytes SHA保持一致。 |
| 48 | PROJECT.md 正確更新。 | 通過（本地技術） | 更新現行焦點／責任／4.5接受／4.6結果／資料索引／交接與待審查。 |
| 49 | 未執行 Git 寫入。 | 通過（本地技術） | main及快取origin/main起迄0bf430a不變，暫存區空，僅Git讀取。 |
| 50 | Unit 4.7 交接完整，等待學生授權。 | 通過（本地技術） | unit47_handoff完整保存候選／hash／暫稱／證據限制；execution_authorized=False。 |



### 72. Unit4.7 Handoff

unit47_handoff保存RouteA候選、RouteB原優先、所有必要模型指紋、前序證據、暫稱、Ward與年度限制、Finding02各版引用及Chapter5候選建議。local_technical_ready=True，execution_authorized=False，最終選擇仍待學生另行授權。


### 73. 最終選模技術條件

具備Chapter4最終選模的本地技術條件與透明反證；RouteA同模型時間證據不足、RouteB成員年度敏感等是4.7須正面處理的研究判斷，不可修改模型掩蓋。完成後停止，未開始4.7、Chapter5–7或TrackB實際分析。


## 必要摘要表

### 表一：年度資料資格



| Model | 2024有效里 | 2025有效里 | 共同有效里 | 無法指派原因 |
| --- | --- | --- | --- | --- |
| B-M04-K2 | 456 | 455 | 455 | 2025公館里零有效分母，保留NA |
| B-M04-K3 | 456 | 455 | 455 | 2025公館里零有效分母，保留NA |
| B-M03-K2 | 456 | 455 | 455 | 2025公館里零有效分母，保留NA |



### 表二：主要年度穩定性



| Model | K | Common N | ARI | NMI | 直接標籤一致率 | 改變群組里 |
| --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 2 | 455 | 0.200337 | 0.139554 | 72.527% | 125 |
| B-M04-K3 | 3 | 455 | 0.140885 | 0.124129 | 58.022% | 191 |
| B-M03-K2 | 2 | 455 | 0.071038 | 0.053178 | 63.516% | 166 |



### 表三：群組成員保留



| Model | Cluster | 2024共同規模 | 2025規模 | 維持里數 | 保留率 | Jaccard | 流出 | 流入 | 淨變 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 0 | 185 | 184 | 122 | 65.946% | 0.493927 | 63 | 62 | -1 |
| B-M04-K2 | 1 | 270 | 271 | 208 | 77.037% | 0.624625 | 62 | 63 | 1 |
| B-M04-K3 | 0 | 178 | 176 | 107 | 60.112% | 0.433198 | 71 | 69 | -2 |
| B-M04-K3 | 1 | 134 | 144 | 86 | 64.179% | 0.447917 | 48 | 58 | 10 |
| B-M04-K3 | 2 | 143 | 135 | 71 | 49.650% | 0.342995 | 72 | 64 | -8 |
| B-M03-K2 | 0 | 232 | 240 | 153 | 65.948% | 0.479624 | 79 | 87 | 8 |
| B-M03-K2 | 1 | 223 | 215 | 136 | 60.987% | 0.450331 | 87 | 79 | -8 |



**B-M04-K2原始轉移（里數）：列2024、欄2025**



| 2024／2025 | 群0 | 群1 |
| --- | --- | --- |
| 群0 | 122 | 63 |
| 群1 | 62 | 208 |


**B-M04-K2 row-normalized（%）**



| 2024／2025 | 群0 | 群1 |
| --- | --- | --- |
| 群0 | 65.946 | 34.054 |
| 群1 | 22.963 | 77.037 |



**B-M04-K3原始轉移（里數）：列2024、欄2025**



| 2024／2025 | 群0 | 群1 | 群2 |
| --- | --- | --- | --- |
| 群0 | 107 | 27 | 44 |
| 群1 | 28 | 86 | 20 |
| 群2 | 41 | 31 | 71 |


**B-M04-K3 row-normalized（%）**



| 2024／2025 | 群0 | 群1 | 群2 |
| --- | --- | --- | --- |
| 群0 | 60.112 | 15.169 | 24.719 |
| 群1 | 20.896 | 64.179 | 14.925 |
| 群2 | 28.671 | 21.678 | 49.650 |



**B-M03-K2原始轉移（里數）：列2024、欄2025**



| 2024／2025 | 群0 | 群1 |
| --- | --- | --- |
| 群0 | 153 | 79 |
| 群1 | 87 | 136 |


**B-M03-K2 row-normalized（%）**



| 2024／2025 | 群0 | 群1 |
| --- | --- | --- |
| 群0 | 65.948 | 34.052 |
| 群1 | 39.013 | 60.987 |



### 表四：年度事故輪廓

各比例如下皆以2024／2025共同有效455里為基礎；兩種成員政策分開。完整八特徵及mean／median／IQR／P5／P95、分子分母另見JSON。符號方向採原群ID，不再對齊或重新命名。



| Model | 成員政策 | Cluster | 事故特徵 | 2024原始% | 2025原始% | 差異pp | 解讀 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 動態實際成員 | 0 | 早尖峰 | 14.365 | 15.252 | 0.887 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 晚尖峰 | 14.470 | 15.196 | 0.726 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 深夜 | 9.478 | 9.290 | -0.188 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 週末 | 22.274 | 22.472 | 0.198 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 路口附近 | 49.156 | 48.518 | -0.638 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 追撞 | 15.071 | 14.879 | -0.193 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 側撞 | 16.144 | 15.529 | -0.615 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 0 | 人車碰撞代理 | 10.338 | 10.271 | -0.067 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 早尖峰 | 15.096 | 14.919 | -0.177 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 晚尖峰 | 13.746 | 14.210 | 0.464 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 深夜 | 8.140 | 9.380 | 1.240 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 週末 | 23.549 | 21.678 | -1.870 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 路口附近 | 69.390 | 70.272 | 0.882 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 追撞 | 10.419 | 11.449 | 1.029 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 側撞 | 21.712 | 20.840 | -0.873 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 動態實際成員 | 1 | 人車碰撞代理 | 9.717 | 10.349 | 0.632 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 早尖峰 | 14.365 | 15.679 | 1.314 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 晚尖峰 | 14.470 | 14.458 | -0.012 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 深夜 | 9.478 | 9.592 | 0.114 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 週末 | 22.274 | 21.789 | -0.486 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 路口附近 | 49.156 | 53.792 | 4.636 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 追撞 | 15.071 | 14.002 | -1.069 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 側撞 | 16.144 | 16.620 | 0.477 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 0 | 人車碰撞代理 | 10.338 | 9.459 | -0.879 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 早尖峰 | 15.096 | 14.625 | -0.471 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 晚尖峰 | 13.746 | 14.712 | 0.966 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 深夜 | 8.140 | 9.173 | 1.033 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 週末 | 23.549 | 22.144 | -1.405 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 路口附近 | 69.390 | 66.738 | -2.652 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 追撞 | 10.419 | 12.036 | 1.617 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 側撞 | 21.712 | 20.112 | -1.601 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K2 | 固定2024成員 | 1 | 人車碰撞代理 | 9.717 | 10.906 | 1.189 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 早尖峰 | 16.279 | 15.716 | -0.563 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 晚尖峰 | 13.545 | 14.713 | 1.169 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 深夜 | 7.674 | 8.187 | 0.513 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 週末 | 22.905 | 20.598 | -2.307 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 路口附近 | 71.857 | 72.711 | 0.854 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 追撞 | 11.852 | 12.544 | 0.692 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 側撞 | 23.655 | 22.538 | -1.117 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 0 | 人車碰撞代理 | 6.963 | 7.758 | 0.796 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 早尖峰 | 15.546 | 15.572 | 0.026 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 晚尖峰 | 14.512 | 15.334 | 0.822 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 深夜 | 9.324 | 9.389 | 0.065 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 週末 | 21.754 | 21.973 | 0.218 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 路口附近 | 47.326 | 46.989 | -0.337 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 追撞 | 17.095 | 16.718 | -0.376 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 側撞 | 17.518 | 16.175 | -1.343 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 1 | 人車碰撞代理 | 7.773 | 7.738 | -0.035 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 早尖峰 | 12.256 | 13.636 | 1.380 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 晚尖峰 | 14.216 | 13.698 | -0.517 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 深夜 | 9.342 | 10.804 | 1.461 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 週末 | 24.383 | 23.854 | -0.529 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 路口附近 | 60.817 | 62.276 | 1.459 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 追撞 | 8.399 | 9.074 | 0.675 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 側撞 | 16.021 | 16.364 | 0.343 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 動態實際成員 | 2 | 人車碰撞代理 | 15.771 | 16.406 | 0.635 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 早尖峰 | 16.279 | 14.886 | -1.394 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 晚尖峰 | 13.545 | 14.738 | 1.194 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 深夜 | 7.674 | 9.101 | 1.427 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 週末 | 22.905 | 21.272 | -1.633 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 路口附近 | 71.857 | 67.568 | -4.290 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 追撞 | 11.852 | 13.026 | 1.173 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 側撞 | 23.655 | 20.742 | -2.913 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 0 | 人車碰撞代理 | 6.963 | 9.167 | 2.205 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 早尖峰 | 15.546 | 15.751 | 0.204 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 晚尖峰 | 14.512 | 14.985 | 0.472 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 深夜 | 9.324 | 9.573 | 0.249 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 週末 | 21.754 | 21.617 | -0.138 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 路口附近 | 47.326 | 53.039 | 5.713 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 追撞 | 17.095 | 15.048 | -2.047 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 側撞 | 17.518 | 17.199 | -0.319 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 1 | 人車碰撞代理 | 7.773 | 8.283 | 0.510 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 早尖峰 | 12.256 | 14.609 | 2.354 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 晚尖峰 | 14.216 | 14.095 | -0.120 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 深夜 | 9.342 | 9.431 | 0.088 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 週末 | 24.383 | 23.263 | -1.120 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 路口附近 | 60.817 | 61.795 | 0.977 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 追撞 | 8.399 | 10.526 | 2.127 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 側撞 | 16.021 | 17.540 | 1.519 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M04-K3 | 固定2024成員 | 2 | 人車碰撞代理 | 15.771 | 13.656 | -2.115 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 早尖峰 | 17.549 | 17.190 | -0.360 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 晚尖峰 | 14.794 | 16.116 | 1.321 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 深夜 | 6.021 | 6.382 | 0.362 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 週末 | 19.186 | 18.552 | -0.634 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 路口附近 | 63.875 | 64.528 | 0.653 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 追撞 | 12.743 | 13.122 | 0.379 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 側撞 | 23.990 | 23.090 | -0.900 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 0 | 人車碰撞代理 | 8.084 | 8.403 | 0.320 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 早尖峰 | 11.937 | 12.669 | 0.732 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 晚尖峰 | 13.256 | 12.926 | -0.330 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 深夜 | 11.455 | 12.649 | 1.194 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 週末 | 27.031 | 25.848 | -1.183 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 路口附近 | 58.341 | 58.066 | -0.276 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 追撞 | 11.861 | 12.516 | 0.655 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 側撞 | 14.723 | 13.783 | -0.940 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 動態實際成員 | 1 | 人車碰撞代理 | 11.931 | 12.454 | 0.523 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 早尖峰 | 17.549 | 15.805 | -1.744 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 晚尖峰 | 14.794 | 15.184 | 0.389 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 深夜 | 6.021 | 8.154 | 2.133 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 週末 | 19.186 | 21.643 | 2.458 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 路口附近 | 63.875 | 63.024 | -0.851 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 追撞 | 12.743 | 13.493 | 0.751 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 側撞 | 23.990 | 21.342 | -2.648 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 0 | 人車碰撞代理 | 8.084 | 9.911 | 1.827 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 早尖峰 | 11.937 | 14.272 | 2.334 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 晚尖峰 | 13.256 | 14.011 | 0.754 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 深夜 | 11.455 | 10.581 | -0.874 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 週末 | 27.031 | 22.369 | -4.661 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 路口附近 | 58.341 | 59.863 | 1.521 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 追撞 | 11.861 | 12.151 | 0.290 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 側撞 | 14.723 | 15.935 | 1.212 | 原群ID輪廓；差距及重組需整體解讀 |
| B-M03-K2 | 固定2024成員 | 1 | 人車碰撞代理 | 11.931 | 10.740 | -1.191 | 原群ID輪廓；差距及重組需整體解讀 |



**M04 K2路口：三種摘要**



| 成員政策 | Cluster | 年度 | 等里原始% | 事故分母加權% | 固定先驗平滑% |
| --- | --- | --- | --- | --- | --- |
| 動態實際成員 | 0 | 2024 | 49.156 | 50.804 | 52.601 |
| 動態實際成員 | 1 | 2024 | 69.390 | 68.475 | 67.131 |
| 動態實際成員 | 0 | 2025 | 48.518 | 50.928 | 52.088 |
| 動態實際成員 | 1 | 2025 | 70.272 | 69.181 | 67.827 |
| 固定2024成員 | 0 | 2024 | 49.156 | 50.804 | 52.601 |
| 固定2024成員 | 1 | 2024 | 69.390 | 68.475 | 67.131 |
| 固定2024成員 | 0 | 2025 | 53.792 | 54.339 | 55.852 |
| 固定2024成員 | 1 | 2025 | 66.738 | 66.125 | 65.306 |



### 表五：年度敏感度



| Model | Specification | Threshold | Common N | ARI | 直接一致率 | 固定面積涵蓋 |
| --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | S0 | T0 | 455 | 0.200337 | 72.527% | 99.331% |
| B-M04-K2 | S0 | T5 | 445 | 0.193015 | 72.135% | 93.969% |
| B-M04-K2 | S0 | T10 | 422 | 0.212705 | 73.223% | 82.308% |
| B-M04-K3 | S0 | T0 | 455 | 0.140885 | 58.022% | 99.331% |
| B-M04-K3 | S0 | T5 | 445 | 0.140027 | 57.978% | 93.969% |
| B-M04-K3 | S0 | T10 | 422 | 0.143361 | 58.294% | 82.308% |
| B-M03-K2 | S0 | T0 | 455 | 0.071038 | 63.516% | 99.331% |
| B-M03-K2 | S0 | T5 | 445 | 0.069422 | 63.371% | 93.969% |
| B-M03-K2 | S0 | T10 | 422 | 0.076005 | 63.981% | 82.308% |
| B-M04-K2 | S1 | T0四種規格共同 | 455 | 0.200503 | 72.527% | 四種年度×規格共同455里；固定地理同主T0 |



### 表六：固定模型品質

Mean squared distance以固定2024中心計算；CH／DB及Silhouette按該年被指派成員。2024 common另列，避免少一里造成混淆。



| Model | Period | N | Mean squared distance | Median margin | Silhouette | CH | DB | W frozen | W member | center offset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 2024_full | 456 | 6.244272 | 1.070418 | 0.193198 | 127.653 | 1.779999 | 2847.388 | 2847.388 | 0.000 |
| B-M04-K2 | 2025_full | 455 | 6.477532 | 1.175114 | 0.211199 | 141.306 | 1.698143 | 2947.277 | 2910.618 | 36.659 |
| B-M04-K2 | 2024_common | 455 | 6.256298 | 1.068948 | 0.193296 | 127.285 | 1.781241 | 2846.615 | 2846.611 | 0.004 |
| B-M04-K3 | 2024_full | 456 | 5.660516 | 0.646381 | 0.126463 | 93.612 | 2.057195 | 2581.195 | 2581.195 | 0.000 |
| B-M04-K3 | 2025_full | 455 | 5.942194 | 0.652010 | 0.132076 | 98.832 | 2.065935 | 2703.698 | 2656.720 | 46.978 |
| B-M04-K3 | 2024_common | 455 | 5.670144 | 0.647771 | 0.126392 | 93.430 | 2.056884 | 2579.916 | 2579.906 | 0.010 |
| B-M03-K2 | 2024_full | 456 | 7.042007 | 0.573686 | 0.111044 | 61.762 | 2.602799 | 3211.155 | 3211.155 | 0.000 |
| B-M03-K2 | 2025_full | 455 | 7.289640 | 0.626313 | 0.114670 | 61.315 | 2.600869 | 3316.786 | 3282.902 | 33.884 |
| B-M03-K2 | 2024_common | 455 | 7.053718 | 0.577153 | 0.111259 | 61.757 | 2.600649 | 3209.442 | 3209.434 | 0.007 |



### 表七：整合研究證據



| Candidate | 2024穩定性 | 方法敏感度 | 年度成員穩健性 | 年度輪廓 | 研究限制 | 後續定位 |
| --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | fixed抽樣ARI中位 0.978126 | 詳4.5：權重、A2、strict等限制保留 | ARI 0.200337；exact 72.53%；轉組125里 | 路口高低仍分離；固定原成員差收斂 | 非自然群／風險／因果；Ward子樣本受限；不能驗證Pooled M03 K3 | 2024-only priority；最終模型待4.7 |
| B-M04-K3 | fixed抽樣ARI中位 0.900145 | 詳4.5：權重、A2、strict等限制保留 | ARI 0.140885；exact 58.02%；轉組191里 | 原始多特徵方向與第三群／成員變動須分開看 | 非自然群／風險／因果；Ward子樣本受限；不能驗證Pooled M03 K3 | necessary comparison；最終模型待4.7 |
| B-M03-K2 | fixed抽樣ARI中位 0.487156 | 詳4.5：權重、A2、strict等限制保留 | ARI 0.071038；exact 63.52%；轉組166里 | 原始多特徵方向與第三群／成員變動須分開看 | 非自然群／風險／因果；Ward子樣本受限；不能驗證Pooled M03 K3 | necessary comparison；最終模型待4.7 |



### 表八：研究發現



| Finding | 主要支持 | 反對證據 | 年度驗證範圍 | 建議狀態 |
| --- | --- | --- | --- | --- |
| 01 | 原已核准內容未改 | 本單元不重分析 | 不新增宣稱 | 維持已核准 |
| 02輪廓 | M04 K2動態路口差2025約21.75pp，原始／加權／平滑高低一致，S1近似 | 固定2024成員差20.23→12.95pp；4.5方法限制 | 僅B-M04 K2固定2024模型 | Supported with qualification；待學生核准 |
| 02成員 | 原群0／1保留65.95%／77.04%，有可辨識保留部分 | 125/455轉組、ARI0.2003；T10與S1未明顯改善 | 同455里固定原ID | Temporally sensitive，不稱高度時間穩定 |
| RouteA多面向候選 | 沿用4.4／4.5描述與方法證據 | 未有同模型時間驗證；不能借B不同Pipeline/K | 本次未新增2024 M03 K3 | 保留候選與限制，待4.7 |



### 表九：最終狀態



| 狀態 | 結果 |
| --- | --- |
| Unit4.5學生審查 | 已接受附限制技術結果 |
| 歷史Ward使用限制 | 維持 |
| 方案C | 維持採用 |
| Unit4.6執行授權 | True |
| Unit4.6技術完成 | 完成；年度成員敏感的研究結果如實保留 |
| Unit4.6人工審查 | 待確認 |
| 2024-only候選決策 | 已凍結且未改 |
| 2025固定指派 | 3模型1365有效／3NA；S1限定比較完成 |
| 2025重新擬合 | 未執行；所有fit=0 |
| Finding01 | 維持已核准 |
| Finding02 | 待學生核准 |
| 最終Pipeline | 尚未決定 |
| 最終K | 尚未決定 |
| Unit4.7技術準備 | 本地條件具備；研究限制及人工判斷待審查 |
| Unit4.7執行授權 | False |
| Chapter5–7 | 未執行 |
| Full Mode B reproduction | 未驗證；原固定ZIP及授權依賴仍保留 |
| 教師及全組核准 | 待確認 |
| Git Commit | 未由Codex執行 |
| Git Push | 未由Codex執行 |



## 學生交付與停止點

先審閱Notebook、年度成員與輪廓反證、PROJECT差異、資料／hash及4.7交接。由實際負責成員在VS Code自行stage、commit及push；建議訊息：`Complete Unit 4.6 frozen-model temporal stability analysis`。Codex未代做Git寫入或虛構個人貢獻。本次停止於4.6，等待學生審查與另行授權。
