# Unit 5.2 — Population & Road Network Comparison Completion Report

2026-11-30；繁體中文。Mode A。

**結果：五項核心人口／道路變數、固定456里、M03完整15組及M04五組描述性比較完成，零模型擬合。群2人口較密、群0年齡結構不同、群1主要道路比例較高；分布重疊與空間組成限制完整保留。**

學生本次明示採用GMM OptionC／附限制Finding04及正式方法；GMM外部未啟用。Finding05僅候選。62項本地技術／範圍核對通過，不代表假說被證實、iid顯著性或教授全組人工驗收。

## A. Execution Context

### 1. Unit 5.1A 最終核准登錄

學生本次明示接受5.1A技術成果及限制；新增unit51a_final_student_approval版本，使現行決策生效。舊Pending／False檔與舊manifest保持，不將學生核准當教師及全組已驗收。

### 2. GMM Option C 生效

Option C已採用：diagK3僅作分類不確定性／事故輪廓／方法敏感度診斷，diagK4補充。GMM未採為主／共同主模型，MAP／posterior不進入任何本單元B比較或樣本篩選；歷史Soft契約未啟用。

### 3. Finding 04 正式採用

Finding04附限制正式採用，新approved紀錄引用原候選及已執行GMM Notebook，不重做GMM。核對97里分類不同、67里maxP<0.60、meanH0.387、三玉H0.903、subARI0.621及Raw／EB0.208／0.200；不是所有里高度重疊或自然群證明。Finding01–03原版保護。

### 4. Chapter 5 統計方法核准

正式Protocol1.0凍結於外部數值讀取前：固定有限里母體、等里、逐變數有效N、SD ddof1、quantile linear、固定比較方向及pooled SD之SMD。全列15＋5比較；分布以箱形／ECDF／20共同bins。無iid p值、CI、星號或Holm/BH實際調整。原多重比較／有限單因子敏感度方案核准供適用後續單元，5.5本次不執行。

### 5. Unit 5.2 授權

unit52_student_approval及新版effective核准：Unit5.2=True、5.3=False、TrackB=False。僅五項核心B人口／道路、兩已核准KM及基礎地理。未獲B2／補充B3／C、年度外部、相關／迴歸、GMM外部或模型重擬授權。

### 6. 教師規範及 skills

閱讀AGENTS／PROJECT／FINDING-RULES／README、stat-analysis／data-preparation／maintain-project-context與教師統計Notebook模板；沒有另有適用GIS／clustering skill。使用既有.venv／DSSI Urban Crash／Microsoft JhengHei，未裝套件／產生HTML。

### 7. 團隊分工與實際貢獻

DA詹明翰、DE謝子詮、PM曾翊涵為學生預定責任，三共同作者保留。Codex協助程式／統計／圖表／驗證；個別本單元人工工作及驗收尚待據實紀錄，不依Git作者推定。

### 8. Git 起始狀態

實際起始main、HEAD與cached origin/main=c0a59f45f34db5063d17086596824d15761fbcee；工作區乾淨、stage空、untracked0。唯讀核對該提交123個檔案含前5.1／5.1A及PROJECT，與先前報告當時待提交狀態不同。cached分支不證明即時push，未fetch。

### 9. 固定研究資料及模型核對

480必要固定來源expected SHA核對，846前序檔案受保護；Chapter2既有validator五輸出實際通過。原A-M03-K3與A-M04-K2內容指紋、fit IDs、每里labels及命名核對；舊PROJECT expected屬歷史manifest保留，不改寫。

### 10. 執行閘門及負向測試

正式讀B數值前保存授權、Protocol SHA、五變數與兩模型指紋及原labels SHA。12負向測試全部拒絕缺5.1A／方法／5.2核准、錯指紋／標籤、GMM／B2／補充B3／C、5.3／6及fit。執行時所有分群／Scaler fit方法被阻擋。

## B. Analytical Dataset

### 11. 主要模型

A-M03-K3：Pooled2024–2025、S0、A1八比例、block-compatible／StandardScaler／特徵等權、K3；原群0／1／2=161／132／163，正式中文／英文名稱不變。模型content fingerprint7939b174…55a3d，不是檔案bytes SHA。

### 12. 對照模型

A-M04-K2：同期間／地理與A1、既有區塊等權；原0低路口177里、原1高路口279里。對照差固定高1−低0，經原Registry名稱及事故路口輪廓核對。指紋afd07b8b…b5ed8，未因外部效果重選模型。

### 13. 456 里樣本骨架

456里全部保留，以10碼字串village_id一對一合併Pooled S0與固定labels；外部資料及兩模型各唯一，禁止many-to-many。糖廍里6300700015正常納入；並非全域complete-case排里。

### 14. 五項變數定義

核心只含population_density（人/km²）、elderly_ratio／children_ratio（保存fraction、展示%）、osm_road_density（km/km²）、osm_major_road_ratio（fraction／%）。每欄定義／NA／來源完整複製原Registry；只另讀核對分子分母、來源品質及必要識別／分類可靠性metadata。

### 15. 人口資料來源

Pooled人口是2024–2025完整24個月戶籍存量：平均月人口=總人口月和/24，密度再除固定面積；高齡65+與幼年0–14各人口月和除總人口月和，不平均月比率／年度比率、不將兩年人數直接加總當人口。戶籍非暴露／活動人口或事故當事人住地。

### 16. 道路資料來源

OSM原Geofabrik固定快照2025-01-01T21:21:00Z。指定機動候選線聯集扣共同里界線段，km／固定km²；major六類motorway／motorway_link／trunk／trunk_link／primary／primary_link，同口徑長度除總道路長。非官方道路等級、VKT、車流、車速、容量或路口密度，非兩年道路重建。

### 17. 有效樣本

五項各有效N456；各群有效N等於原群規模。逐變數資格、原始缺失／有限值及正分母獨立核對；保留所有可靠性旗標，不作樣本權重或以GMM選樣。

### 18. 缺失值

五項實際Missing N皆0、非有限值0，無需插補。仍保存eligible旗標、無效原因政策及有效分母；未把缺失改0。其他未授權欄位的NA不影響本單元樣本。

### 19. 零值

人口密度、兩年齡比例與道路密度無觀測零；主要道路比例238/456為0，原群0／1／2=100／38／100。皆總道路分母>0的正式零值，保留於平均、中位及ECDF。

### 20. 極端值

1.5IQR診斷極端值數：人口密度6、高齡6、幼年14、道路密度0、主要道路15；僅描述旗標、不剔除／截尾／Winsorize。人口密度min52.128、max105,636.972人/km²，仍在完整統計與地圖中。

### 21. 資料品質限制

人口時點與固定邊界對照限制、糖廍原碼對照、原固定幾何孔洞／微重疊、OSM快照／線表示與完整性未認證保留；觀測值有限不代表測量無誤差。面積不當主權重。

## C. Population Structure Results

### 22. 人口密度描述性統計

群0 N=161，mean=23,657.779、median=22,140.699、SD=15,027.528；群1 N=132，mean=24,041.331、median=22,340.982、SD=16,481.574；群2 N=163，mean=33,562.075、median=34,652.346、SD=19,932.342（人／km²）。

### 23. 人口密度群間差異

0-1：mean差-383.553、median差-200.283、SMD=-0.024432；0-2：mean差-9,904.296、median差-12,511.647、SMD=-0.560635；1-2：mean差-9,520.744、median差-12,311.364、SMD=-0.515488。比例差為pp，其餘用原單位。

### 24. 人口密度 SMD

三組固定方向SMD依0−1／0−2／1−2為-0.024432／-0.560635／-0.515488；非顯著性或硬性實質門檻。

### 25. 人口密度分布

共用全市min–max之20個等寬bins重疊：0.842／0.716／0.748；另呈現ECDF最大CDF差與完整箱形圖。重疊數值依賴分箱，不是自然群歸屬機率。群2平均與中位均最高，非少數極端值即可完全解釋；未作去極端敏感度，不能排除其影響。

### 26. 高齡人口比例描述統計

群0 N=161，mean=22.248、median=22.405、SD=3.339；群1 N=132，mean=24.341、median=24.649、SD=3.339；群2 N=163，mean=24.141、median=24.447、SD=3.254（%）。

### 27. 高齡人口比例群間差異

0-1：mean差-2.093、median差-2.245、SMD=-0.626796；0-2：mean差-1.893、median差-2.043、SMD=-0.574216；1-2：mean差0.200、median差0.202、SMD=+0.060741。比例差為pp，其餘用原單位。

### 28. 高齡人口比例 SMD

三組固定方向SMD依0−1／0−2／1−2為-0.626796／-0.574216／+0.060741；非顯著性或硬性實質門檻。群1與2非常接近，不能概括三群年齡全部清楚分開。

### 29. 幼年人口比例描述統計

群0 N=161，mean=12.645、median=11.591、SD=3.884；群1 N=132，mean=11.861、median=10.893、SD=3.897；群2 N=163，mean=10.986、median=10.341、SD=3.381（%）。

### 30. 幼年人口比例群間差異

0-1：mean差0.783、median差0.698、SMD=+0.201374；0-2：mean差1.659、median差1.250、SMD=+0.455816；1-2：mean差0.876、median差0.552、SMD=+0.241848。比例差為pp，其餘用原單位。

### 31. 幼年人口比例 SMD

三組固定方向SMD依0−1／0−2／1−2為+0.201374／+0.455816／+0.241848；非顯著性或硬性實質門檻。

### 32. 三群人口結構比較

群2人口較密；群0高齡比例較低、幼年較高；群1與2高齡接近。平均與中位主要排序一致，但大量群內變異及分布重疊。不能以人口結果改名住宅型／商業型／高齡型。

### 33. H5-3 證據

H5-3只評群2與0／1的人口密度差，保留原非方向性文字；群2平均與中位較高，但戶籍與人車代理非獨立交通流量機制。行穿設施部分留5.3。假說形成於Chapter4後、外部差異分析前，非完整資料接觸前預註冊。

### 34. H5-6 證據

H5-6有群0相對低高齡／高幼年的部分描述證據；群1／2高齡差0.200pp、SMD0.061是反對清楚三分輪廓的證據。無居民年齡與事故當事人年齡等同、無兩年齡直接相關分析。

## D. Road Network Results

### 35. OSM 道路密度描述統計

群0 N=161，mean=24.545、median=25.095、SD=9.220；群1 N=132，mean=27.457、median=29.433、SD=10.220；群2 N=163，mean=26.000、median=27.586、SD=10.184（km／km²）。

### 36. 道路密度群間差異

0-1：mean差-2.912、median差-4.338、SMD=-0.300770；0-2：mean差-1.455、median差-2.491、SMD=-0.149740；1-2：mean差1.457、median差1.847、SMD=+0.142876。比例差為pp，其餘用原單位。

### 37. 道路密度 SMD

三組固定方向SMD依0−1／0−2／1−2為-0.300770／-0.149740／+0.142876；非顯著性或硬性實質門檻。相對其他變數較弱，群0側撞較高未伴隨最高道路密度。

### 38. 主要道路比例描述統計

群0 N=161，mean=6.147、median=0.000、SD=10.026；群1 N=132，mean=12.960、median=10.739、SD=12.156；群2 N=163，mean=4.828、median=0.000、SD=8.230（%）。

### 39. 主要道路比例零值分布

主要道路觀測零占比：群0=100/161=62.112%、群1=38/132=28.788%、群2=100/163=61.350%。群0／2中位皆0，群1中位10.739%；不只分析正值里。

### 40. 主要道路比例群間差異

0-1：mean差-6.813、median差-10.739、SMD=-0.617357；0-2：mean差1.319、median差0.000、SMD=+0.143903；1-2：mean差8.132、median差10.739、SMD=+0.799289。比例差為pp，其餘用原單位。群0−2平均為正但中位差為0，這是摘要差異，不是中位方向反轉。

### 41. 主要道路比例 SMD

三組固定方向SMD依0−1／0−2／1−2為-0.617357／+0.143903／+0.799289；非顯著性或硬性實質門檻。

### 42. 三群道路網絡比較

群1道路密度平均及中位最高、主要道路比例亦最高；群0道路密度最低、主要道路平均高於群2但兩者中位皆0。兩道路指標描述不同面向，不能當交通量／速度。

### 43. H5-1 證據

H5-1指定群0道路網：本次完整兩道路×0−1／0−2；道路密度差僅約−2.912／−1.455 km/km²、SMD−0.301／−0.150。保留差異較有限及與「側撞高就應更密」故事不一致之結果。設施未評。

### 44. H5-2 證據

H5-2指定群1主要道路：平均12.960%高於群0／2，+6.813／+8.132pp；固定表格0−1為負、1−2為正。群1零值仍28.788%、原始分布重疊；路寬未分析，不作車速／道路致事故機制。

## E. Integrated Comparison

### 45. 主要模型 15 組成對比較

主要模型三組固定比較×五變數=15，全部有定義的SMD，含所有小差異。各群n／mean／SD／median、pooledSD、原單位與pp差、signed／absoluteSMD、20bins overlap／ECDF差／NA原因全保存，詳表四／五。

### 46. 對照模型五項外部變數比較

M04高1−低0五變數：人口密度+9,951.809人/km²（SMD+0.577）、高齡−0.465pp（−0.135）、幼年+0.554pp（+0.147）、道路密度+5.696km/km²（+0.598）、主要道路−4.300pp（−0.411）。不是與M03同一estimand。

### 47. M03／M04 共同及不同研究證據

M03群2較密而M04高路口群亦較密；M03群1主要道路比例高而M04高路口群主要道路比例反較低，顯示分類目的不同。不能將三群硬對兩群，也不能以M04較大道路SMD替換已核准M03。

### 48. 行政區組成

12區×3群計數、區內群占比、各群的區構成及各區五變數摘要保存。例如群2在萬華28里／該區36里，群0在南港17／20、北投28／42；地理構成可同時反映外部差異，本次沒有控制行政區或迴歸。

### 49. 五項外部變數地圖

固定456里、12區及EPSG3826，一對一join原地理；主群沿既有配色，五張變數圖用原始線性色階／各自單位。人口24月、道路快照日期標明；零用最低連續色，NA另灰斜線（本次五欄均無NA）。非風險圖。

### 50. 描述性 Moran's I

沿Chapter3原Queen graph 1221無向邊，逐變數有效456；三孤立里6300300008／6301100034／6301100037保留資料，但Moran僅active453、以active mean中心化及row-standardization。五I依人口／高齡／幼年／道路／major為0.396233／0.509873／0.574672／0.577536／0.354987。無置換／p值，不對名目群ID計連續Moran。

### 51. 代表性行政里實際外部輪廓

沿5.1九角色／七不同既定里：文北、慈祐、朝陽、寶湖、中央、華聲、三玉，完整展示五外部變數。未按結果重挑案例，案例可與群平均不同；不是以單里替代全群分布或因果證據。

### 52. 三群完整人口及道路環境輪廓

更新三張研究卡，保留原事故raw／平滑／加權輪廓、區隔因素／分類品質，加入五外部mean／median、相對全市差與全部成對比較。土地使用、交通設施、事故負擔皆not_evaluated，名稱不改。

### 53. 最具研究價值的外部差異

相對本五變數與指定群內SD尺度，較大差包括群1−2主要道路SMD0.799、群0−1高齡−0.627、群0−2人口−0.561；幼年最大0.456。這是完整15比較中的描述，不能以單項最大值當新Finding已核准、顯著性或因果。

### 54. 差異有限的外部變數

群0／1人口SMD−0.024、群1／2高齡0.061及道路密度各對|SMD|0.143–0.301較有限。群0／2主要道路中位同0。有限差異是有效研究結果，非分析失敗或沒有任何關聯的證明。

### 55. 與原研究解釋不同的結果

群0側撞較高但道路密度不是最高；路口導向M04高群的主要道路比例反較低。保留這些不支持簡化交通機制的結果；未將原非方向性假說改成與結果一致的方向性假說。

### 56. 分布重疊及群內異質性

全部15組histogram overlap約0.597–0.848；每欄三群IQR均有交集。即使主要道路群1−2 SMD較大，仍存在群內異質及重疊。分箱依賴及ECDF／均數中位目標不同都揭露。

### 57. 尚未完成的空間穩健性

Moran與行政區構成是基礎診斷，不代表已做空間穩健推論。Leave-one-district-out、原分類可靠性門檻、其他有限單因子分析留5.5；不在看到效果後添加任意規格或檢定。

### 58. 對老師分群研究意義問題的直接回應

老師問題分兩層回答：內部以八事故比例作指定期間資訊壓縮，外部可見群2人口較密、群0年齡結構不同、群1major較高等部分差異；仍不足將三群當清楚都市環境自然類型。道路密度較弱／重疊／空間組成限制並列；土地／設施／負擔待後續，連續多變量問題更適合Chapter6。

### 59. Finding 05 候選及限制

依多項實際證據建立Finding05候選「不同事故描述群具有部分人口及主要道路輪廓差異，但群內分布仍明顯重疊」。含完整15比較及反證、M04定位、空間／5.5未完成限制；未自行核准，不以最大SMD單項升級正式發現。

## F. Delivery and Acceptance

### 60. 正式 Notebook

正式.ipynb沿教師Background原欄位與順序、實際前十筆、全部使用變數摘要及The actual analysis starts below；20個研究章節。乾淨kernel實際執行狀態見下方receipt，與Markdown報告分開。

實際乾淨kernel：9 code cells、16內嵌PNG、0errors；kernel=DSSI Urban Crash。初次沙箱啟動受Windows連線檔ACL拒絕，沿前序流程沙箱外完成；建置期曾因新版核准Registry尚未重新輸出而KeyError，重新輸出後乾淨執行完成。未安裝win32api或其他套件，沒有任何模型fit。

### 61. 實際研究圖表

16張多面板實際研究圖涵蓋18要求類型；箱形圖保留極端值、均數／中位不同、主要道路零值與ECDF、signed對稱SMD、全15absSMD、全市SD單位換算、M04、區構成、五原始地圖、固定案例與假說均有。圖不假造iidCI。

- [Unit5.2：已核准分類的外部描述比較](../finding/assets/taipei_population_road_network_comparison/01-fixed-external-workflow.png)
- [五項核心B：完整資格與主要道路觀測零值](../finding/assets/taipei_population_road_network_comparison/02-data-quality.png)
- [群2人口密度較高，群0／1接近且分布重疊](../finding/assets/taipei_population_road_network_comparison/03-population-density.png)
- [居民年齡結構：群0高齡較低、幼年較高](../finding/assets/taipei_population_road_network_comparison/04-age-structure.png)
- [道路密度差異較有限，群1主要道路比例較高](../finding/assets/taipei_population_road_network_comparison/05-road-network-distributions.png)
- [主要道路比例：群0／2中位皆0，平均差不等於典型里分離](../finding/assets/taipei_population_road_network_comparison/06-major-road-zero-and-ECDF.png)
- [五項外部特徵完整分布：保留全部有效里與觀測零值](../finding/assets/taipei_population_road_network_comparison/07-five-variable-ECDF.png)
- [15組成對效果量：正負方向全部保留](../finding/assets/taipei_population_road_network_comparison/08-signed-SMD.png)
- [主要道路、年齡與人口集中有部分差異；道路密度較弱](../finding/assets/taipei_population_road_network_comparison/09-absolute-SMD.png)
- [五項外部輪廓：同色階使用全市SD單位](../finding/assets/taipei_population_road_network_comparison/10-city-relative-profiles.png)
- [路口導向對照：高路口群人口／道路較密，主要道路比例反而較低](../finding/assets/taipei_population_road_network_comparison/11-M04-external-comparison.png)
- [群組地理組成不同：本圖未控制混雜或取代5.5](../finding/assets/taipei_population_road_network_comparison/12-district-composition.png)
- [固定地理與人口：2024–2025完整24個月戶籍資料，非交通暴露](../finding/assets/taipei_population_road_network_comparison/13-population-maps.png)
- [道路快照2025-01-01：原始線性色階，零值與缺失不同](../finding/assets/taipei_population_road_network_comparison/14-road-network-maps.png)
- [既定代表／邊界里可不符合群平均，完整保留](../finding/assets/taipei_population_road_network_comparison/15-fixed-village-cases.png)
- [非方向性假說的描述證據與反證：不拒絕或接受H0](../finding/assets/taipei_population_road_network_comparison/16-hypothesis-evidence.png)

### 62. 機器可讀成果

456里專用CSV／schema、25組摘要、15＋5效果量、分布／來源／品質／假說／卡／Findings／新核准／交接與manifest全部可讀；無pickle或GMM後驗。必要helper僅授權閘門、分析、圖與獨立驗證，不重存圖資或矩陣。

### 63. 獨立數值驗證

獨立程序直接讀Final與原B1／B3五欄，重算24月／比例／道路分母、labels、樣本與零、mean／median／ddof1／自寫linear quantile／pooledSD／20成對SMD／overlap／ECDF、12區、獨立sparse matrix Moran／孤立里、地理／九案例／假說對應；非只重叫原Helper。

### 64. 人工測試

12個人工計算案例：正負均差、不同N、missing、真零、零分母、零變異、SMD未定義、pp換算、ID標籤、孤立點、非法join均通過。另12授權負向案例拒絕。人工資料不是臺北研究證據。

### 65. 前序成果保護

846前序正式檔案bytes SHA逐檔保護，PROJECT唯一授權更新除外。包含所有已提交5.1／5.1A、原模型／labels／名稱／Finding01–03及歷史Pending；raw及Chapter2–4不修改。原Ward／年度與固定ZIP／來源授權限制保持。

### 66. 檔案大小及 SHA-256

下方完整列新成果bytes與SHA，manifest自排除且不含敘述報告避免循環，報告列manifest自身SHA。PROJECT為可變context，舊歷史expected未改；所有正式檔低於25MiB，未改LFS。

### 67. PROJECT.md 更新

最小更新5.1A接受／OptionC／Finding04／正式方法與H5假說、5.2範圍／結果／反證、資料索引／分工／交接／Git待提交。保留舊研究與共同作者、模式／授權及來源限制。

### 68. 模型擬合次數

全部model fit calls=0，KMeans／Ward／GMM／Scaler及先驗未fit。只讀已凍結labels與描述統計。全市SD換算只為跨單位展示，不重擬前處理或更改模型。

### 69. Git 最終狀態

最終main、HEAD及cached origin/main仍c0a59f45f34db5063d17086596824d15761fbcee，stage空；PROJECT修改與本單元新成果待學生自行提交。未fetch／stage／commit／push／pull／reset／換分支，無即時遠端推送證據。

### 70. Acceptance Criteria 逐項核對

62條逐項依實際技術／範圍及明示學生核准核對；本單元人工作業與教師／全組驗收待確認。技術通過不代表假說被證實、顯著、自然群或因果。

### 71. Unit 5.3 Handoff

unit53_handoff保存原主／對照指紋、方法SHA、五變數、完整15＋5、人口道路卡／假說、B2及補充B3原schema契約／來源年份／品質、5.5待做及Finding05候選。只讀未來欄位metadata，未計算其值，Unit5.3 execution_authorized=False。

### 72. 後續尚待完成研究

本次停止Unit5.2，等待學生審查Notebook／報告／PROJECT差異。5.3土地使用設施、5.4負擔、5.5有限穩健與5.6整合均待授權；TrackB／Chapter6–9未執行。FullModeB及跨機器未驗證，原固定ZIP授權依賴仍必要。

## 必要摘要表

### 表一：資料品質

| Variable | Unit | Total N | Eligible N | Missing N | Zero N | Source | Limitation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | registered person / km² | 456 | 456 | 0 | 0 | B1 24月 | 戶籍非暴露 |
| elderly_ratio | fraction | 456 | 456 | 0 | 0 | B1 24月 | 戶籍非暴露 |
| children_ratio | fraction | 456 | 456 | 0 | 0 | B1 24月 | 戶籍非暴露 |
| osm_road_density | km/km² | 456 | 456 | 0 | 0 | OSM2025-01-01 | 線表示非交通量；快照非年度重建 |
| osm_major_road_ratio | fraction | 456 | 456 | 0 | 238 | OSM2025-01-01 | 線表示非交通量；快照非年度重建 |

### 表二：主要三群描述統計

| Cluster | Variable | N | Mean | Median | SD | Q1 | Q3 | P5 | P95 | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | population_density | 161 | 23,657.779 | 22,140.699 | 15,027.528 | 10,621.444 | 34,726.350 | 3,050.040 | 48,476.807 | 266.285 | 80,302.250 |
| 1 | population_density | 132 | 24,041.331 | 22,340.982 | 16,481.574 | 9,591.265 | 34,280.400 | 956.332 | 52,092.349 | 52.128 | 72,669.582 |
| 2 | population_density | 163 | 33,562.075 | 34,652.346 | 19,932.342 | 19,785.303 | 44,432.935 | 1,420.613 | 64,438.750 | 125.415 | 105,636.972 |
| 0 | elderly_ratio | 161 | 22.248 | 22.405 | 3.339 | 20.301 | 24.434 | 16.291 | 28.671 | 13.890 | 30.277 |
| 1 | elderly_ratio | 132 | 24.341 | 24.649 | 3.339 | 22.050 | 26.592 | 18.853 | 29.156 | 16.413 | 34.113 |
| 2 | elderly_ratio | 163 | 24.141 | 24.447 | 3.254 | 22.421 | 26.272 | 17.826 | 29.005 | 13.661 | 31.797 |
| 0 | children_ratio | 161 | 12.645 | 11.591 | 3.884 | 9.788 | 15.170 | 8.190 | 20.187 | 5.905 | 26.782 |
| 1 | children_ratio | 132 | 11.861 | 10.893 | 3.897 | 9.165 | 13.600 | 7.145 | 19.782 | 6.194 | 24.237 |
| 2 | children_ratio | 163 | 10.986 | 10.341 | 3.381 | 8.267 | 12.876 | 6.886 | 17.135 | 5.627 | 23.922 |
| 0 | osm_road_density | 161 | 24.545 | 25.095 | 9.220 | 18.424 | 31.771 | 9.470 | 38.679 | 2.470 | 42.831 |
| 1 | osm_road_density | 132 | 27.457 | 29.433 | 10.220 | 20.717 | 34.940 | 9.075 | 42.831 | 2.475 | 48.868 |
| 2 | osm_road_density | 163 | 26.000 | 27.586 | 10.184 | 20.730 | 34.218 | 5.915 | 39.724 | 3.056 | 43.459 |
| 0 | osm_major_road_ratio | 161 | 6.147 | 0.000 | 10.026 | 0.000 | 8.909 | 0.000 | 27.754 | 0.000 | 48.824 |
| 1 | osm_major_road_ratio | 132 | 12.960 | 10.739 | 12.156 | 0.000 | 21.305 | 0.000 | 35.385 | 0.000 | 42.259 |
| 2 | osm_major_road_ratio | 163 | 4.828 | 0.000 | 8.230 | 0.000 | 7.256 | 0.000 | 22.246 | 0.000 | 39.882 |

比例以%；密度原單位；SD ddof1，quantile linear。

### 表三：三群核心外部平均輪廓

| Variable | 全市 | Cluster0 | Cluster1 | Cluster2 | 單位 |
| --- | --- | --- | --- | --- | --- |
| population_density | 27,309.159 | 23,657.779 | 24,041.331 | 33,562.075 | 人／km² |
| elderly_ratio | 23.530 | 22.248 | 24.341 | 24.141 | % |
| children_ratio | 11.825 | 12.645 | 11.861 | 10.986 | % |
| osm_road_density | 25.908 | 24.545 | 27.457 | 26.000 | km／km² |
| osm_major_road_ratio | 7.648 | 6.147 | 12.960 | 4.828 | % |

### 表三補充：同資格中位數輪廓

| Variable | 全市 | Cluster0 | Cluster1 | Cluster2 | 單位 |
| --- | --- | --- | --- | --- | --- |
| population_density | 26,999.960 | 22,140.699 | 22,340.982 | 34,652.346 | 人／km² |
| elderly_ratio | 23.707 | 22.405 | 24.649 | 24.447 | % |
| children_ratio | 10.920 | 11.591 | 10.893 | 10.341 | % |
| osm_road_density | 27.227 | 25.095 | 29.433 | 27.586 | km／km² |
| osm_major_road_ratio | 0.000 | 0.000 | 10.739 | 0.000 | % |

### 表四：主要模型完整15組群間效果量

| Variable | Comparison | N1 | N2 | Mean difference | Median difference | SMD | Absolute SMD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | 0-1 | 161 | 132 | -383.553 | -200.283 | -0.024432 | 0.024432 |
| population_density | 0-2 | 161 | 163 | -9,904.296 | -12,511.647 | -0.560635 | 0.560635 |
| population_density | 1-2 | 132 | 163 | -9,520.744 | -12,311.364 | -0.515488 | 0.515488 |
| elderly_ratio | 0-1 | 161 | 132 | -2.093 | -2.245 | -0.626796 | 0.626796 |
| elderly_ratio | 0-2 | 161 | 163 | -1.893 | -2.043 | -0.574216 | 0.574216 |
| elderly_ratio | 1-2 | 132 | 163 | 0.200 | 0.202 | 0.060741 | 0.060741 |
| children_ratio | 0-1 | 161 | 132 | 0.783 | 0.698 | 0.201374 | 0.201374 |
| children_ratio | 0-2 | 161 | 163 | 1.659 | 1.250 | 0.455816 | 0.455816 |
| children_ratio | 1-2 | 132 | 163 | 0.876 | 0.552 | 0.241848 | 0.241848 |
| osm_road_density | 0-1 | 161 | 132 | -2.912 | -4.338 | -0.300770 | 0.300770 |
| osm_road_density | 0-2 | 161 | 163 | -1.455 | -2.491 | -0.149740 | 0.149740 |
| osm_road_density | 1-2 | 132 | 163 | 1.457 | 1.847 | 0.142876 | 0.142876 |
| osm_major_road_ratio | 0-1 | 161 | 132 | -6.813 | -10.739 | -0.617357 | 0.617357 |
| osm_major_road_ratio | 0-2 | 161 | 163 | 1.319 | 0.000 | 0.143903 | 0.143903 |
| osm_major_road_ratio | 1-2 | 132 | 163 | 8.132 | 10.739 | 0.799289 | 0.799289 |

方向為前群減後群；比例差為pp。各組mean／SD、pooledSD與NA reason另完整列於CSV，沒有p值。

### 表五：效果量整合矩陣

| Variable | C0−C1 SMD | C0−C2 SMD | C1−C2 SMD | Max absolute SMD | Distribution overlap |
| --- | --- | --- | --- | --- | --- |
| population_density | -0.024432 | -0.560635 | -0.515488 | 0.560635 | 0.842／0.716／0.748 |
| elderly_ratio | -0.626796 | -0.574216 | 0.060741 | 0.626796 | 0.715／0.711／0.800 |
| children_ratio | 0.201374 | 0.455816 | 0.241848 | 0.455816 | 0.848／0.751／0.775 |
| osm_road_density | -0.300770 | -0.149740 | 0.142876 | 0.300770 | 0.798／0.740／0.773 |
| osm_major_road_ratio | -0.617357 | 0.143903 | 0.799289 | 0.799289 | 0.650／0.844／0.597 |

Overlap與三組比較同順序，20共用全市等寬bins之sum min frequencies；另ECDF，非唯一定義。

### 表六：M04 K2對照（高原1−低原0）

| Variable | 低原0 Mean | 高原1 Mean | Mean difference | Median difference | SMD |
| --- | --- | --- | --- | --- | --- |
| population_density | 21,220.223 | 31,172.032 | 9,951.809 | 11,012.899 | 0.576511 |
| elderly_ratio | 23.815 | 23.350 | -0.465 | -0.399 | -0.135461 |
| children_ratio | 11.486 | 12.040 | 0.554 | 0.747 | 0.147095 |
| osm_road_density | 22.423 | 28.119 | 5.696 | 5.863 | 0.597996 |
| osm_major_road_ratio | 10.279 | 5.979 | -4.300 | -7.151 | -0.410590 |

### 表七：主要道路比例零值

| Cluster | Eligible N | Zero N | Zero share | Median% | Mean% |
| --- | --- | --- | --- | --- | --- |
| 0 | 161 | 100 | 62.112% | 0.000 | 6.147 |
| 1 | 132 | 38 | 28.788% | 10.739 | 12.960 |
| 2 | 163 | 100 | 61.350% | 0.000 | 4.828 |

### 表八：外部變數描述性空間診斷

| Variable | Eligible N | Spatial N | Isolates | Weight | Moran I | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| population_density | 456 | 453 | 6300300008,6301100034,6301100037 | Queen row-standardized active453 | 0.396233 | 描述；無p值／未控制地理 |
| elderly_ratio | 456 | 453 | 6300300008,6301100034,6301100037 | Queen row-standardized active453 | 0.509873 | 描述；無p值／未控制地理 |
| children_ratio | 456 | 453 | 6300300008,6301100034,6301100037 | Queen row-standardized active453 | 0.574672 | 描述；無p值／未控制地理 |
| osm_road_density | 456 | 453 | 6300300008,6301100034,6301100037 | Queen row-standardized active453 | 0.577536 | 描述；無p值／未控制地理 |
| osm_major_road_ratio | 456 | 453 | 6300300008,6301100034,6301100037 | Queen row-standardized active453 | 0.354987 | 描述；無p值／未控制地理 |

### 表九：研究假說證據

| Hypothesis | Variable | Comparison | Observed difference | Effect size | Evidence interpretation | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| H5-1 | osm_road_density,osm_major_road_ratio | 0 vs1/2 | 群0道路密度平均24.545，低於群1的27.457及群2的26.000 km/km²；SMD為−0.301／−0.150。群0主要道路比例高於群2但低於群1。 | osm_road_density:0-1=-0.301；osm_road_density:0-2=-0.150；osm_major_road_ratio:0-1=-0.617；osm_major_road_ratio:0-2=0.144 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 道路密度差異相對較有限；側撞或路口組成不必對應較密道路網，不能將道路密度當路口數。 號誌與行穿設施留待5.3；地理及有限敏感度留待5.5。 |
| H5-2 | osm_major_road_ratio | 1 vs0/2 | 群1主要道路比例平均12.960%，高於群0的6.147%及群2的4.828%，差6.813／8.132pp；對應反向固定比較SMD為−0.617／+0.799。 | osm_major_road_ratio:0-1=-0.617；osm_major_road_ratio:1-2=0.799 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 群1仍有38/132里主要道路比例為0；分布重疊，OSM主要道路非速度或交通量。 路寬待5.3，空間組成與分類可靠性敏感度待5.5。 |
| H5-3 | population_density | 2 vs0/1 | 群2人口密度平均33,562.075、中位34,652.346人/km²，均高於群0／1；固定比較SMD約−0.561／−0.515。 | population_density:0-2=-0.561；population_density:1-2=-0.515 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 群內SD與分布重疊仍大；戶籍非行人流量或交通暴露，人車代理較高不等於人口密度造成事故。 行穿設施待5.3，地理敏感度待5.5。 |
| H5-4 | not_evaluated | 2 vs0/1 | 本單元未執行。 |  | 尚待指定後續單元。 | 尚無本單元該範圍外部數值證據。 土地使用5.3／事故負擔5.4另行授權。 |
| H5-5 | not_evaluated | omnibus; all3pairs | 本單元未執行。 |  | 尚待指定後續單元。 | 尚無本單元該範圍外部數值證據。 土地使用5.3／事故負擔5.4另行授權。 |
| H5-6 | elderly_ratio,children_ratio | omnibus; all3pairs | 群0高齡比例平均22.248%，群1／2為24.341%／24.141%，SMD約−0.627／−0.574；群0幼年比例12.645%亦高於群1／2的11.861%／10.986%。 | elderly_ratio:0-1=-0.627；elderly_ratio:0-2=-0.574；elderly_ratio:1-2=0.061；children_ratio:0-1=0.201；children_ratio:0-2=0.456；children_ratio:1-2=0.242 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 群1與2高齡比例僅差0.200pp、SMD0.061；幼年最大SMD0.456且分布重疊。年齡結構不是事故當事人年齡。 來源及地理／分類敏感度待5.5，直接多變量關聯另待6.1授權。 |

### 表十：三群整合研究輪廓

| Dimension | Cluster0 | Cluster1 | Cluster2 |
| --- | --- | --- | --- |
| 主要事故組成 | 側撞偏高、深夜偏低型 | 追撞偏高、路口比例偏低型 | 追撞偏低、週末偏高型 |
| 主要區隔特徵 | 側撞較高／深夜較低 | 追撞較高／路口較低 | 追撞較低／週末較高 |
| 人口密度 | mean 23,657.779；median 22,140.699 人／km² | mean 24,041.331；median 22,340.982 人／km² | mean 33,562.075；median 34,652.346 人／km² |
| 高齡人口比例 | mean 22.248；median 22.405 % | mean 24.341；median 24.649 % | mean 24.141；median 24.447 % |
| 幼年人口比例 | mean 12.645；median 11.591 % | mean 11.861；median 10.893 % | mean 10.986；median 10.341 % |
| OSM道路密度 | mean 24.545；median 25.095 km／km² | mean 27.457；median 29.433 km／km² | mean 26.000；median 27.586 km／km² |
| OSM主要道路比例 | mean 6.147；median 0.000 % | mean 12.960；median 10.739 % | mean 4.828；median 0.000 % |
| 外部輪廓解讀 | 平均人口密度近群1，高齡比例較低、幼年比例較高；道路密度略低。事故命名保持原樣。 | 人口密度近群0；主要道路比例平均與中位最高，高齡比例近群2；仍有大量群內異質性。 | 平均與中位人口密度最高、幼年比例較低，主要道路比例平均最低；不能命名住宅型或風險型。 |
| 群內異質性 | 五項完整SD／IQR／ECDF；與其他群分布重疊 | 五項完整SD／IQR／ECDF；與其他群分布重疊 | 五項完整SD／IQR／ECDF；與其他群分布重疊 |
| 研究限制 | 原分類低分離／方法依賴，地理未控制、非因果 | 原分類低分離／方法依賴，地理未控制、非因果 | 原分類低分離／方法依賴，地理未控制、非因果 |
| 土地使用 | 尚待分析 | 尚待分析 | 尚待分析 |
| 交通設施 | 尚待分析 | 尚待分析 | 尚待分析 |
| 事故負擔 | 尚待分析 | 尚待分析 | 尚待分析 |

### 表十一：研究證據強弱

| Research question | Supporting evidence | Counter-evidence | Current conclusion | Required follow-up |
| --- | --- | --- | --- | --- |
| H5-1 側撞與路口的相對差異是否伴隨道路網／設施差異？ | 群0道路密度平均24.545，低於群1的27.457及群2的26.000 km/km²；SMD為−0.301／−0.150。群0主要道路比例高於群2但低於群1。 | 道路密度差異相對較有限；側撞或路口組成不必對應較密道路網，不能將道路密度當路口數。 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 號誌與行穿設施留待5.3；地理及有限敏感度留待5.5。 |
| H5-2 追撞偏高群是否有不同主要道路及可觀測路寬？ | 群1主要道路比例平均12.960%，高於群0的6.147%及群2的4.828%，差6.813／8.132pp；對應反向固定比較SMD為−0.617／+0.799。 | 群1仍有38/132里主要道路比例為0；分布重疊，OSM主要道路非速度或交通量。 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 路寬待5.3，空間組成與分類可靠性敏感度待5.5。 |
| H5-3 人車碰撞代理相對較高群是否有不同人口密度或行穿設施？ | 群2人口密度平均33,562.075、中位34,652.346人/km²，均高於群0／1；固定比較SMD約−0.561／−0.515。 | 群內SD與分布重疊仍大；戶籍非行人流量或交通暴露，人車代理較高不等於人口密度造成事故。 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 行穿設施待5.3，地理敏感度待5.5。 |
| H5-6 三群戶籍人口年齡結構是否不同？ | 群0高齡比例平均22.248%，群1／2為24.341%／24.141%，SMD約−0.627／−0.574；群0幼年比例12.645%亦高於群1／2的11.861%／10.986%。 | 群1與2高齡比例僅差0.200pp、SMD0.061；幼年最大SMD0.456且分布重疊。年齡結構不是事故當事人年齡。 | 觀察到部分外部差異；不進行假說拒絕或接受。 | 來源及地理／分類敏感度待5.5，直接多變量關聯另待6.1授權。 |
| 老師的外部分群意義 | 五項非分群輸入顯示部分人口與主要道路輪廓：群2人口較密、群0年齡結構不同、群1主要道路比例較高。 | 道路密度較弱，分布重疊與地理組成限制，不能把三群充分對應三種都市環境或證明分群自然／因果／預測價值。 | 部分額外描述價值，未證明完整外部分離 | 土地使用、設施、事故負擔與完整穩健性須5.3–5.6；連續與多變量直接關聯較適合Chapter6。 |

### 表十二：最終研究狀態

| Status | Result |
| --- | --- |
| Chapter4 final approval | True |
| Unit5.1A final student approval | True |
| GMM role | Option C |
| GMM external comparison | Not executed |
| Research Finding01–04 | Approved existing qualified scopes |
| Chapter5 statistical protocol | Approved1.0 |
| Unit5.2 authorization | True |
| Unit5.2 technical completion | True |
| Unit5.2 human review | Pending |
| Primary model | A-M03-K3 |
| Comparison model | A-M04-K2 |
| Core variables | 5 |
| Primary comparisons | 15 |
| Comparison comparisons | 5 |
| Formal iid inference | Not executed |
| Full external robustness | 5.5 pending |
| Finding05 | Candidate, not approved |
| Unit5.3 authorization | False |
| DatasetC comparison | Not executed |
| TrackB | Not executed |
| Model fit calls | 0 |
| FullModeB reproduction | Unverified; original fixedZIP/licensing dependencies retained |
| Teacher／whole-team acceptance | No completed evidence; unconfirmed |
| Git Commit／Push | Not performed by Codex; remote unverified |

### 補充：固定代表／邊界里五項實際外部值（原九角色全部保留）

| Role | Village | District | Original cluster | 人口密度 人/km² | 高齡% | 幼年% | 道路 km/km² | 主要道路% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| typical | 文北里 | 中正區 | 0 | 33,993.238 | 24.431 | 17.832 | 38.086 | 0.000 |
| clear | 寶湖里 | 內湖區 | 0 | 9,474.996 | 16.762 | 14.709 | 18.679 | 0.364 |
| boundary | 中央里 | 北投區 | 0 | 28,379.793 | 23.089 | 10.075 | 25.372 | 0.000 |
| typical | 慈祐里 | 松山區 | 1 | 26,365.858 | 23.799 | 7.256 | 29.600 | 8.397 |
| clear | 慈祐里 | 松山區 | 1 | 26,365.858 | 23.799 | 7.256 | 29.600 | 8.397 |
| boundary | 華聲里 | 大安區 | 1 | 30,487.364 | 26.806 | 13.538 | 38.603 | 6.359 |
| typical | 朝陽里 | 大同區 | 2 | 41,026.694 | 24.447 | 9.007 | 35.533 | 0.000 |
| clear | 朝陽里 | 大同區 | 2 | 41,026.694 | 24.447 | 9.007 | 35.533 | 0.000 |
| boundary | 三玉里 | 士林區 | 2 | 10,685.289 | 25.348 | 12.714 | 18.698 | 0.000 |

案例沿Unit5.1既定選取，未依外部值重選，不以單里代替全群。

### 補充：M04完整描述統計（比例以%，密度原單位）

| Original cluster | Variable | N | Mean | Median | SD | Q1 | Q3 | P5 | P95 | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | population_density | 177 | 21,220.223 | 19,554.236 | 18,411.712 | 5,618.709 | 33,352.287 | 638.537 | 53,987.709 | 52.128 | 105,636.972 |
| 1 | population_density | 279 | 31,172.032 | 30,567.135 | 16,492.974 | 18,489.771 | 41,053.218 | 6,278.706 | 56,599.977 | 1,340.230 | 96,854.769 |
| 0 | elderly_ratio | 177 | 23.815 | 23.945 | 3.547 | 21.798 | 26.210 | 17.707 | 29.198 | 13.661 | 34.113 |
| 1 | elderly_ratio | 279 | 23.350 | 23.546 | 3.358 | 21.147 | 25.469 | 17.528 | 28.860 | 13.890 | 31.797 |
| 0 | children_ratio | 177 | 11.486 | 10.550 | 3.691 | 8.900 | 13.045 | 6.956 | 19.042 | 5.627 | 24.237 |
| 1 | children_ratio | 279 | 12.040 | 11.297 | 3.816 | 9.137 | 14.378 | 7.384 | 19.224 | 5.905 | 26.782 |
| 0 | osm_road_density | 177 | 22.423 | 23.321 | 10.618 | 12.274 | 30.592 | 4.676 | 37.779 | 2.470 | 46.037 |
| 1 | osm_road_density | 279 | 28.119 | 29.184 | 8.762 | 22.559 | 34.931 | 11.494 | 39.877 | 4.854 | 48.868 |
| 0 | osm_major_road_ratio | 177 | 10.279 | 7.151 | 11.878 | 0.000 | 17.604 | 0.000 | 33.600 | 0.000 | 48.824 |
| 1 | osm_major_road_ratio | 279 | 5.979 | 0.000 | 9.476 | 0.000 | 8.575 | 0.000 | 27.646 | 0.000 | 40.470 |

### 補充：行政區與原群里數

| District | Original0 | Original1 | Original2 | Total |
| --- | --- | --- | --- | --- |
| 松山區 | 7 | 18 | 8 | 33 |
| 信義區 | 4 | 17 | 20 | 41 |
| 大安區 | 16 | 19 | 18 | 53 |
| 中山區 | 8 | 21 | 13 | 42 |
| 中正區 | 15 | 12 | 4 | 31 |
| 大同區 | 6 | 9 | 10 | 25 |
| 萬華區 | 1 | 7 | 28 | 36 |
| 文山區 | 27 | 6 | 10 | 43 |
| 南港區 | 17 | 1 | 2 | 20 |
| 內湖區 | 23 | 4 | 12 | 39 |
| 士林區 | 9 | 14 | 28 | 51 |
| 北投區 | 28 | 4 | 10 | 42 |

區內比例、各群的區構成及各區五外部摘要另完整保存於district_composition_diagnostics.json；這是描述，沒有控制行政區。

## 最後15項研究問題逐項回答

| # | 研究問題 | 實際回答 |
| --- | --- | --- |
| 1 | 哪一種事故型態具有較高人口密度？ | 群2（追撞偏低、週末偏高型）平均33,562.075人/km²最高；中位也最高。 |
| 2 | 三群人口密度是否具有不同分布？ | 群0／1分布接近（SMD−0.024），群2向較高密度移動但ECDF仍重疊；不作顯著性檢定。 |
| 3 | 三群高齡人口比例是否具有實質差異？ | 群0高齡平均22.248%，比群1／2低約2.093／1.893pp；群1與2差僅0.200pp，不能說三群皆有清楚差距。 |
| 4 | 三群幼年人口比例是否具有實質差異？ | 群0幼年比例12.645%高於群1／2的11.861%／10.986%；最大SMD約0.456，實質解讀須連同pp與重疊。 |
| 5 | 側撞偏高型是否具有不同道路密度？ | 群0道路密度24.545低於群1／2，差−2.912／−1.455km/km²；未出現「側撞高必然道路最密」結果。 |
| 6 | 追撞偏高型是否具有不同主要道路比例？ | 群1主要道路比例平均12.960%、中位10.739%，高於其他兩群；仍38/132里為0，非交通量或速度。 |
| 7 | 哪些核心都市環境變數具有較大的群間效果量？ | 本集合最大／SMD／排序：主要道路0.799、高齡0.627、人口密度0.561、幼年0.456、道路密度0.301；所有15比較同時回報。 |
| 8 | 哪些都市環境變數的群間差異有限？ | 道路密度整體較有限；群0／1人口密度、群1／2高齡、群0／2主要道路中位差尤其有限。 |
| 9 | 三群是否在平均值不同的同時仍有大量分布重疊？ | 是。20共同bin重疊約0.597–0.848，且全部比較IQR有交集；依bin而變，非唯一重疊量。 |
| 10 | 路口導向對照模型是否呈現不同外部輪廓？ | M04高路口群人口／道路較密，major反而較低；年齡差較弱。與M03不同分類目的，不硬對齊或換主模型。 |
| 11 | 地理空間組成可能如何影響目前研究解讀？ | 群組在萬華、南港、北投等區分布不同，五變數I為正；可能共同反映地理組成，未控制地理混雜。 |
| 12 | 目前證據是否支持分群具有額外都市環境區隔價值？ | 支持部分額外外部描述資訊；不足稱完整都市環境分離、自然群、獨立預測或因果驗證。 |
| 13 | 老師所提出的分群意義問題，目前可以回答到什麼程度？ | 目前可同列事故組成為何分群，以及五項非輸入變數在哪些群有較大／較小差異；不能給完整都市機制。 |
| 14 | 哪些問題需要留待 Unit 5.3–5.6？ | 土地、設施5.3；負擔5.4；地理／可靠性等有限敏感度5.5；整合5.6。 |
| 15 | 哪些研究問題更適合 Chapter 6 直接關聯分析？ | 多變量條件關聯、連續事故組成與環境或負擔的直接關聯、年度／空間模型穩健性較適合Chapter6，須另行設計授權。 |

## Acceptance逐項

| # | 原驗收條件 | 結果 | 具體證據及限制 |
| --- | --- | --- | --- |
| 1 | Unit 5.1A 最終核准正確登錄 | 通過（本地技術／範圍） | 新版unit51a_final_student_approval，明示學生接受技術及限制；歷史Pending不改。 |
| 2 | GMM Option C 正式生效 | 通過（本地技術／範圍） | GMM_role=Option C、uncertainty adopted=True；未誤列主要模型。 |
| 3 | GMM 外部比較未啟用 | 通過（本地技術／範圍） | GMM_external=False，舊soft契約保留但未啟用；分析CSV無MAP/posterior。 |
| 4 | Research Finding 04 正式採用 | 通過（本地技術／範圍） | research_finding_04_approved引用原候選及已執行Notebook／hash，附六限制。 |
| 5 | 原 Finding 01–03 受保護 | 通過（本地技術／範圍） | 846前序檔案hash一致，原01–03核准Registry完整沿用。 |
| 6 | Chapter 5 正式統計方法凍結 | 通過（本地技術／範圍） | Protocol1.0含等里、逐變數資格、linear quantile、ddof1、pooledSD、Moran及無iid推論，讀外部數值前固定SHA。 |
| 7 | Unit 5.2 執行授權正確 | 通過（本地技術／範圍） | unit52_student_approval=True，下一單元False。 |
| 8 | 執行閘門及負向測試通過 | 通過（本地技術／範圍） | 12拒絕案例，缺核准／錯hash與labels／未授權變數／GMM／越級／fit。 |
| 9 | 前序固定資料版本一致 | 通過（本地技術／範圍） | 480固定來源expected精確核對；Chapter2既有validator五項通過。 |
| 10 | 主要模型指紋一致 | 通過（本地技術／範圍） | 原A-M03-K3內容指紋7939b…，每里原labels及N161/132/163。 |
| 11 | 對照模型指紋一致 | 通過（本地技術／範圍） | 原A-M04-K2指紋afd07…，原0低177／原1高279。 |
| 12 | 全部正式標籤保持不變 | 通過（本地技術／範圍） | 獨立lookup原fit IDs與labels／正式names逐里一致，不重新對齊或命名。 |
| 13 | 完整 456 里分析骨架 | 通過（本地技術／範圍） | 完整456，10碼字串ID唯一、糖廍正常。 |
| 14 | 五項外部變數正確 | 通過（本地技術／範圍） | 嚴格usecols五變數與允許metadata，單位與Registry原值一致。 |
| 15 | 資料連接契約正確 | 通過（本地技術／範圍） | 三來源唯一、outer one_to_one且全both；人工many-to-many拒絕。 |
| 16 | 有效樣本及缺失政策正確 | 通過（本地技術／範圍） | 逐變數資格與分母旗標，五欄實際各456，未全域complete-case。 |
| 17 | 零值與缺失值明確區分 | 通過（本地技術／範圍） | major238觀測0全部保留，Missing0；原分母正，零分母NA人工案例。 |
| 18 | 人口變數定義正確 | 通過（本地技術／範圍） | 獨立原B1重算24月平均人口／固定面積與月和比例，非年度或月比例平均。 |
| 19 | OSM 道路變數定義正確 | 通過（本地技術／範圍） | 原B3道路線長／major六類／快照2025-01-01與正式分母核對。 |
| 20 | 行政里等權估計正確 | 通過（本地技術／範圍） | 每里同權，未使用人口／面積／事故權重。 |
| 21 | 全市參考值正確 | 通過（本地技術／範圍） | 相同資格全456之mean／median／SD／quantile獨立核對。 |
| 22 | 人口密度分析完成 | 通過（本地技術／範圍） | 三群人口密度25組摘要之一，全部分布／15比較對應保存。 |
| 23 | 高齡人口比例分析完成 | 通過（本地技術／範圍） | 三群高齡比例raw fraction／%／pp分開。 |
| 24 | 幼年人口比例分析完成 | 通過（本地技術／範圍） | 三群幼年比例raw fraction／%／pp分開。 |
| 25 | 道路密度分析完成 | 通過（本地技術／範圍） | 道路密度原km/km²，不當路口密度。 |
| 26 | 主要道路比例分析完成 | 通過（本地技術／範圍） | major比例含所有觀測0，非車流占比。 |
| 27 | 主要模型 15 組成對比較完整 | 通過（本地技術／範圍） | 15原方向比較均有定義，未選擇性省略。 |
| 28 | 對照模型 5 組成對比較完整 | 通過（本地技術／範圍） | 5對照高1−低0比較均有定義。 |
| 29 | Mean difference 正確 | 通過（本地技術／範圍） | 獨立sum/n均差逐項核對。 |
| 30 | Median difference 正確 | 通過（本地技術／範圍） | 獨立median差逐項核對；major0−2平均不同但中位同0明示。 |
| 31 | Signed SMD 正確 | 通過（本地技術／範圍） | 獨立ddof1 pooledSD及signed SMD20項核對。 |
| 32 | Absolute SMD 正確 | 通過（本地技術／範圍） | absolute SMD=abs signed，全列20。 |
| 33 | 零變異及未定義 SMD 正確處理 | 通過（本地技術／範圍） | 人工N不足／零pooledSD都NA附reason，不填0。 |
| 34 | 百分比及百分點區分正確 | 通過（本地技術／範圍） | 保存fraction，展示%與差異pp，SMD不受乘100影響。 |
| 35 | 分布重疊完整呈現 | 通過（本地技術／範圍） | 箱形／ECDF、20全市共用bins overlap及IQR交集，全群內資料保留。 |
| 36 | 不依效果量選擇性回報 | 通過（本地技術／範圍） | 全部15＋5及弱差異列報，不按最大值選模。 |
| 37 | 主模型及對照模型研究定位正確 | 通過（本地技術／範圍） | 兩模型目的不同、N／群不硬對齊，原主模型保持。 |
| 38 | 行政區組成診斷完成 | 通過（本地技術／範圍） | 12區counts、區內shares、群內區shares、五外部摘要。 |
| 39 | 描述性空間診斷完成 | 通過（本地技術／範圍） | 五原尺度I無置換／p值，獨立sparse矩陣核對。 |
| 40 | 孤立行政里處理正確 | 通過（本地技術／範圍） | 沿Chapter3 active453／三isolates，完整456未刪。 |
| 41 | 人口及道路地圖使用真實資料 | 通過（本地技術／範圍） | 16圖真實資料，固定456／12／EPSG3826、原配色、單位及來源年。 |
| 42 | 既有代表性行政里保留 | 通過（本地技術／範圍） | 原七里／九角色ID順序完全保留，未外部挑例。 |
| 43 | 三群外部研究輪廓完整 | 通過（本地技術／範圍） | 三原事故研究卡加入五Bmean／median／全市差／全部對比，尚未分析維度not_evaluated。 |
| 44 | H5-1 本次證據完整 | 通過（本地技術／範圍） | H5-1兩道路、群0vs1/2，設施待5.3，部分弱差保留。 |
| 45 | H5-2 本次證據完整 | 通過（本地技術／範圍） | H5-2 major群1vs0/2，路寬待5.3，38/132major0反證。 |
| 46 | H5-3 本次證據完整 | 通過（本地技術／範圍） | H5-3群2人口密度較高、仍重疊，行穿部分待5.3。 |
| 47 | H5-6 本次證據完整 | 通過（本地技術／範圍） | H5-6年齡全3pairs；群1/2高齡SMD僅0.061並列。 |
| 48 | 支持及反對證據均完整 | 通過（本地技術／範圍） | 各假說均支持／反對／缺漏／後續，不寫H0拒絕或接受。 |
| 49 | 明確回應老師的外部差異問題 | 通過（本地技術／範圍） | teacher_question_response分內部與外部，明示部分差異與有限／地理限制。 |
| 50 | 未執行未授權統計檢定 | 通過（本地技術／範圍） | 無Welch/KW/普通CI/p值/星號／HolmBH實際計算。 |
| 51 | 未進行因果推論 | 通過（本地技術／範圍） | 資料導出分類、地理與來源限制，不作道路／人口致事故機制。 |
| 52 | 未使用 GMM 進行外部比較 | 通過（本地技術／範圍） | usecols／CSV／執行摘要均無GMM外部，OptionC確實限制。 |
| 53 | 未提前分析 B2／補充 B3／C | 通過（本地技術／範圍） | 僅必要schema供未來交接，未計算B2／設施／C。 |
| 54 | 模型擬合次數為零 | 通過（本地技術／範圍） | 各model/scaler fit方法阻擋、fit_calls0、未新估先驗。 |
| 55 | Finding 05 依實際證據建立或延後 | 通過（本地技術／範圍） | Finding05候選依完整15比較與地理／重疊／5.5未完成反證；approved=False。 |
| 56 | 正式 Notebook 乾淨 kernel 執行 | 通過（本地技術／範圍） | 乾淨DSSI Urban Crash 9 code cells／16圖／0error。 |
| 57 | 獨立數值驗證通過 | 通過（本地技術／範圍） | 獨立Final與原B1/B3、25群摘要／20效果／Moran／地理／假說及846舊檔核對。 |
| 58 | 人工測試通過 | 通過（本地技術／範圍） | 12人工數值／缺失／零／SMD／ID／isolates／join案例全過；非實質研究證據。 |
| 59 | 正式成果及 manifest 完整 | 通過（本地技術／範圍） | 正式Notebook、CSV／JSON／16PNG／必要helpers與逐檔bytesSHA；重開核對。 |
| 60 | PROJECT.md 正確更新 | 通過（本地技術／範圍） | PROJECT current focus／責任／結果／資料索引／待提交更新，歷史保留。 |
| 61 | 未執行 Git 寫入 | 通過（本地技術／範圍） | main／HEAD／cache未改、stage空；無Git寫入，遠端未即時核對。 |
| 62 | Unit 5.3 交接完整且未授權 | 通過（本地技術／範圍） | unit53_handoff complete、execution_authorized=False；未進5.3／Chapter6–9。 |

## 實際環境

| Package | Version |
| --- | --- |
| Python | 3.12.2 |
| numpy | 2.5.5 |
| pandas | 3.1.1 |
| scipy | 1.18.1 |
| sklearn | 1.9.1 |
| geopandas | 1.2.0 |
| matplotlib | 3.11.2 |
| package_installation | False |

## 方法來源與適用範圍

[PySAL官方Moran文件](https://pysal.org/esda/v2.9.0/generated/esda.Moran.html)說明全域Moran及row-standardization；本單元依已凍結Chapter3孤立點／誘導圖政策，以NumPy／SciPy獨立計算，沒有安裝PySAL或使用其預設推論。人口與道路定義採本專案正式Registry／schema及已固定來源，不以目前網頁版本替換資料快照。

## 正式成果bytes及SHA-256

| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [PROJECT.md](../PROJECT.md) | 334917 | `4ee93ac53393ba9a3ac9335735982f917427860d0ea3f7f87b2e2cc182f3841f` |
| [finding/assets/taipei_population_road_network_comparison/01-fixed-external-workflow.png](../finding/assets/taipei_population_road_network_comparison/01-fixed-external-workflow.png) | 89932 | `bda6e874c2f738134bd0bf8eaf69062d063ab19fe4942b4c77903b62d9abea01` |
| [finding/assets/taipei_population_road_network_comparison/02-data-quality.png](../finding/assets/taipei_population_road_network_comparison/02-data-quality.png) | 87963 | `dd8381eb32eb5684c032438ae57fe7e30052e1f0aff4f6f5c1eb4eafb91a4083` |
| [finding/assets/taipei_population_road_network_comparison/03-population-density.png](../finding/assets/taipei_population_road_network_comparison/03-population-density.png) | 102342 | `e4f136b514c793efdc8e623abb77c0c09a0057a31d4f658c1fa71ef484048b72` |
| [finding/assets/taipei_population_road_network_comparison/04-age-structure.png](../finding/assets/taipei_population_road_network_comparison/04-age-structure.png) | 90409 | `8eb65e2cb48367df603da52422970cf15cf50e0be8d4101f1965634b3f1eb5b2` |
| [finding/assets/taipei_population_road_network_comparison/05-road-network-distributions.png](../finding/assets/taipei_population_road_network_comparison/05-road-network-distributions.png) | 91744 | `2fd326654484530cc6a22f596b4ab6734542faa57d59aa8891ac7e71b5c09daa` |
| [finding/assets/taipei_population_road_network_comparison/06-major-road-zero-and-ECDF.png](../finding/assets/taipei_population_road_network_comparison/06-major-road-zero-and-ECDF.png) | 98573 | `bc90e5fc8624aeeb13058e41b3940f74ac41020c5bb5f76bcd85c91bc7edcd0c` |
| [finding/assets/taipei_population_road_network_comparison/07-five-variable-ECDF.png](../finding/assets/taipei_population_road_network_comparison/07-five-variable-ECDF.png) | 235338 | `6d25030df551b543d9a38ca4ef9a36847d85d59da5784bc3a22e4d8730fa236e` |
| [finding/assets/taipei_population_road_network_comparison/08-signed-SMD.png](../finding/assets/taipei_population_road_network_comparison/08-signed-SMD.png) | 96019 | `144ffb292ac9bee9b2f74d36ee51dcce1c532028c9eb071d34f67ea69618384f` |
| [finding/assets/taipei_population_road_network_comparison/09-absolute-SMD.png](../finding/assets/taipei_population_road_network_comparison/09-absolute-SMD.png) | 72273 | `752a239566d9a727918f2f63b64baa35564ac65801734aa959914e147d786cc3` |
| [finding/assets/taipei_population_road_network_comparison/10-city-relative-profiles.png](../finding/assets/taipei_population_road_network_comparison/10-city-relative-profiles.png) | 95562 | `cbef0e40792f27888bf7901005fd58a7435b74daaf6e3c772ecde85c135a7a66` |
| [finding/assets/taipei_population_road_network_comparison/11-M04-external-comparison.png](../finding/assets/taipei_population_road_network_comparison/11-M04-external-comparison.png) | 227639 | `1580be74f6dc4914758c7b1cbb2a5f8be4c74856e42dc88d9b3e4e0536a9592f` |
| [finding/assets/taipei_population_road_network_comparison/12-district-composition.png](../finding/assets/taipei_population_road_network_comparison/12-district-composition.png) | 121728 | `011bdca53dd165521e23d480ae14819744f8ddb971c50e799b235c15f96cc3a2` |
| [finding/assets/taipei_population_road_network_comparison/13-population-maps.png](../finding/assets/taipei_population_road_network_comparison/13-population-maps.png) | 677860 | `c37bbc7d23ab5285d44d051affbdf9396f50f3db224c61548fbcb58d311b8e4d` |
| [finding/assets/taipei_population_road_network_comparison/14-road-network-maps.png](../finding/assets/taipei_population_road_network_comparison/14-road-network-maps.png) | 420977 | `647d5fdc47cb8c29b911f84a4b0680518a0a10e9d2fc4787ed3d1bac2f202a65` |
| [finding/assets/taipei_population_road_network_comparison/15-fixed-village-cases.png](../finding/assets/taipei_population_road_network_comparison/15-fixed-village-cases.png) | 151075 | `0694dcc475569ec917f84a82d7ac25af52b2bf14e970f134c19bbbbe1809dcd8` |
| [finding/assets/taipei_population_road_network_comparison/16-hypothesis-evidence.png](../finding/assets/taipei_population_road_network_comparison/16-hypothesis-evidence.png) | 117420 | `28786b4473d47c66b8d826997de749e2cf18ab88f796ad67af5aeb8895b8f228` |
| [finding/assets/taipei_population_road_network_comparison/analysis_ready_validation.json](../finding/assets/taipei_population_road_network_comparison/analysis_ready_validation.json) | 23977 | `d945ba9a1d11a98b0edc8c739cea59a26c940b4a709289c9ffa4a40aecbe6b8d` |
| [finding/assets/taipei_population_road_network_comparison/analysis_variable_summary.json](../finding/assets/taipei_population_road_network_comparison/analysis_variable_summary.json) | 27888 | `8788211d75032eae1614adb4331b6ab50d05a8deaf63d63e53cef5c84f9e3057` |
| [finding/assets/taipei_population_road_network_comparison/approved_finding_registry.json](../finding/assets/taipei_population_road_network_comparison/approved_finding_registry.json) | 490734 | `437e4159daab01e06dd13c0fa4776f0803b11fb57e5a5a2f87739c1def31455c` |
| [finding/assets/taipei_population_road_network_comparison/chapter5_external_comparison_protocol_approved_v1_0.json](../finding/assets/taipei_population_road_network_comparison/chapter5_external_comparison_protocol_approved_v1_0.json) | 2128 | `d8e38b240ca3316179a535fd5827e7c836da171c92b2da79e12dc131d44d0041` |
| [finding/assets/taipei_population_road_network_comparison/city_reference_statistics.json](../finding/assets/taipei_population_road_network_comparison/city_reference_statistics.json) | 2003 | `9f05cd1655c4239a95529127f430094b542329b9479cfb749ddb1a8c0b5801ff` |
| [finding/assets/taipei_population_road_network_comparison/comparison_model_descriptive_statistics.csv](../finding/assets/taipei_population_road_network_comparison/comparison_model_descriptive_statistics.csv) | 2458 | `928b01d332e26ba864845006495e3a885367777071ae53d8f8893f4bb3fc9b28` |
| [finding/assets/taipei_population_road_network_comparison/comparison_model_pairwise_effect_sizes.csv](../finding/assets/taipei_population_road_network_comparison/comparison_model_pairwise_effect_sizes.csv) | 2640 | `617329b2b141c1268095d7808c5a901a0f34ca8ec331246a01ee0fd37dddfc2c` |
| [finding/assets/taipei_population_road_network_comparison/cross_model_external_comparison.json](../finding/assets/taipei_population_road_network_comparison/cross_model_external_comparison.json) | 24545 | `e9d26dc66949951aef74e73fc6f8c7c5f24a9797d8cf85809eae4c620b956552` |
| [finding/assets/taipei_population_road_network_comparison/district_composition_diagnostics.json](../finding/assets/taipei_population_road_network_comparison/district_composition_diagnostics.json) | 32199 | `5c000f16500c88bd4d43cda70f56b75bbdb8683534ccaeb9921d24166ad9f30d` |
| [finding/assets/taipei_population_road_network_comparison/environment_versions.json](../finding/assets/taipei_population_road_network_comparison/environment_versions.json) | 192 | `fe1ad072fe6267757c2e360c770e48c88045ea852df20f7d563069f3f60a03ba` |
| [finding/assets/taipei_population_road_network_comparison/execution_readiness.json](../finding/assets/taipei_population_road_network_comparison/execution_readiness.json) | 1668 | `5a6257d28a780de65feb1894ae239a32ed06035e304e9c5d5f89f6ee859c1e67` |
| [finding/assets/taipei_population_road_network_comparison/execution_summary.json](../finding/assets/taipei_population_road_network_comparison/execution_summary.json) | 2342 | `1488806e53b7a38f74552bad5a1ca87a53de1b4e0d5351dcbbf2bdeb3d375092` |
| [finding/assets/taipei_population_road_network_comparison/external_cluster_profiles.json](../finding/assets/taipei_population_road_network_comparison/external_cluster_profiles.json) | 114986 | `f18ed11f0bb84b24f78e000ae5cf4f18ad9a0295904042859de229e9f738ded5` |
| [finding/assets/taipei_population_road_network_comparison/external_data_quality.json](../finding/assets/taipei_population_road_network_comparison/external_data_quality.json) | 12201 | `f56d5f02619d488320329a42fcb5d74a218734c39cf56c4cd74a2a635b8c867a` |
| [finding/assets/taipei_population_road_network_comparison/external_distribution_summary.json](../finding/assets/taipei_population_road_network_comparison/external_distribution_summary.json) | 21885 | `0a6baf928c21385b93a01d1d04cf7a883c29108519de16149fe62664512eddcc` |
| [finding/assets/taipei_population_road_network_comparison/external_spatial_diagnostics.json](../finding/assets/taipei_population_road_network_comparison/external_spatial_diagnostics.json) | 3096 | `b1ccfe922452ddb6ebe47831d9b16d38e03d15a7cfa832b6f8d7fdf16c8af44f` |
| [finding/assets/taipei_population_road_network_comparison/figure_manifest.json](../finding/assets/taipei_population_road_network_comparison/figure_manifest.json) | 6043 | `89081c9f7282067a3c5636f0c68307a15b20d837392ecefe96bb3815abef536f` |
| [finding/assets/taipei_population_road_network_comparison/geographic_join_verification.json](../finding/assets/taipei_population_road_network_comparison/geographic_join_verification.json) | 144 | `32d77810d2bcbaae81ceabaf699d34ed521249b47a8e2de87690dfc0f920e140` |
| [finding/assets/taipei_population_road_network_comparison/hypothesis_evidence_registry.json](../finding/assets/taipei_population_road_network_comparison/hypothesis_evidence_registry.json) | 35037 | `704d3d3dcb74cfd8ea5bf8912fd745a688a1b8e149492a540daafcb1d47ca7ac` |
| [finding/assets/taipei_population_road_network_comparison/notebook_execution_validation.json](../finding/assets/taipei_population_road_network_comparison/notebook_execution_validation.json) | 258 | `d44a011d35fac7617d00bc6a1d924639a5df91f7a4d74ba1b7404cfbc1acc0be` |
| [finding/assets/taipei_population_road_network_comparison/notebook_input_bindings.json](../finding/assets/taipei_population_road_network_comparison/notebook_input_bindings.json) | 84094 | `a6d218449eac57cca91567ff7f8e4095a3d89aa375d0bb7cd2994c1900f181cf` |
| [finding/assets/taipei_population_road_network_comparison/population_structure_profiles.json](../finding/assets/taipei_population_road_network_comparison/population_structure_profiles.json) | 9495 | `b3c3d057268efcb6c6961aa5015f2cb6e0ffcc042d269db69bdd734941416b44` |
| [finding/assets/taipei_population_road_network_comparison/primary_model_descriptive_statistics.csv](../finding/assets/taipei_population_road_network_comparison/primary_model_descriptive_statistics.csv) | 3581 | `71177a2522a7b17064f1bfdabe1afa9986e987f9c6158db42a6d6dd07d8c8513` |
| [finding/assets/taipei_population_road_network_comparison/primary_model_pairwise_effect_sizes.csv](../finding/assets/taipei_population_road_network_comparison/primary_model_pairwise_effect_sizes.csv) | 7147 | `c06ae3993289e6e5ac2d1a71d84f3f6071c291beeefa78361aedaff322829acb` |
| [finding/assets/taipei_population_road_network_comparison/representative_village_external_profiles.json](../finding/assets/taipei_population_road_network_comparison/representative_village_external_profiles.json) | 3985 | `75ba7842c23e1e6e2ddad011b98b401746b1eb9dad665c164b284d42fe29ba16` |
| [finding/assets/taipei_population_road_network_comparison/research_finding_04_approved.json](../finding/assets/taipei_population_road_network_comparison/research_finding_04_approved.json) | 9317 | `a3b53adf3150060bb4a10fa81c7e421ae7501caae94edde04e21c9e805719b55` |
| [finding/assets/taipei_population_road_network_comparison/research_finding_05_candidate.json](../finding/assets/taipei_population_road_network_comparison/research_finding_05_candidate.json) | 18838 | `6b23356d68c987bae0957e12b476d83f2f611ec257b4c3a3ddf86cee7db9f7b6` |
| [finding/assets/taipei_population_road_network_comparison/research_interpretation.json](../finding/assets/taipei_population_road_network_comparison/research_interpretation.json) | 25540 | `a4e6fec3ffb0332de327cd032b8f5d45c6e97b4086f192322ca904a879212a27` |
| [finding/assets/taipei_population_road_network_comparison/road_network_profiles.json](../finding/assets/taipei_population_road_network_comparison/road_network_profiles.json) | 5959 | `4332ca1a2396181c2dfe7b2928086ebdbb03999b88bf4e70f19560127a2c5f11` |
| [finding/assets/taipei_population_road_network_comparison/source_definition_verification.json](../finding/assets/taipei_population_road_network_comparison/source_definition_verification.json) | 17793 | `8666179ceae59c264c169d0ed881bf55d386c20ea0a856c7751f196463a38c3b` |
| [finding/assets/taipei_population_road_network_comparison/teacher_question_response.json](../finding/assets/taipei_population_road_network_comparison/teacher_question_response.json) | 618 | `bee3e8bb93ddf4a4240f84a6ab197db0450e5b1200d03f296635a40a4f082f3d` |
| [finding/assets/taipei_population_road_network_comparison/unit51a_final_student_approval.json](../finding/assets/taipei_population_road_network_comparison/unit51a_final_student_approval.json) | 1106 | `423d87efbccaffd977d61125a79d047e604b562b207497c4decbdfcfbcfc7ec5` |
| [finding/assets/taipei_population_road_network_comparison/unit52_acceptance_review.json](../finding/assets/taipei_population_road_network_comparison/unit52_acceptance_review.json) | 14097 | `1a9ee303f81eec2c2a57fe78fca18ca34d593bcab14c395de856ef691f12f3a1` |
| [finding/assets/taipei_population_road_network_comparison/unit52_analytical_dataset.csv](../finding/assets/taipei_population_road_network_comparison/unit52_analytical_dataset.csv) | 375268 | `d4415c276a62b91a6ae3dfd9a10deeb485d95e05221295d00ef2b641382d6cac` |
| [finding/assets/taipei_population_road_network_comparison/unit52_analytical_dataset_schema.json](../finding/assets/taipei_population_road_network_comparison/unit52_analytical_dataset_schema.json) | 3070 | `2610728c4db68043d6f00af101c26165b5b3b37297371a1616b0da330c421bc6` |
| [finding/assets/taipei_population_road_network_comparison/unit52_delivery_scope.json](../finding/assets/taipei_population_road_network_comparison/unit52_delivery_scope.json) | 8802 | `e0203d65042a4d0fd97a6e8879e9791f9fb165a13f55e2ec82f893d2d4949f48` |
| [finding/assets/taipei_population_road_network_comparison/unit52_reproducibility.json](../finding/assets/taipei_population_road_network_comparison/unit52_reproducibility.json) | 3016 | `dc7d2c776b737d439163aeac7c6e969c515ca80aeec6fa31e91e6f97c22746e7` |
| [finding/assets/taipei_population_road_network_comparison/unit52_student_approval.json](../finding/assets/taipei_population_road_network_comparison/unit52_student_approval.json) | 410 | `6cf4048853cab7ded6d9814e80a42ce12b42969a5fa25a47efc17cd7c87bb5a1` |
| [finding/assets/taipei_population_road_network_comparison/unit52_variable_registry.json](../finding/assets/taipei_population_road_network_comparison/unit52_variable_registry.json) | 31359 | `2a444faeff3c74a1265c5493be72067a5a8cd6abdbfd29489ff1bed4651daa83` |
| [finding/assets/taipei_population_road_network_comparison/unit53_handoff.json](../finding/assets/taipei_population_road_network_comparison/unit53_handoff.json) | 405612 | `1e25577c10a9c96c7d84a5ed19feff4d484d38ab6884bfb175087ad8d31abd31` |
| [finding/assets/taipei_population_road_network_comparison/workspace_preflight.json](../finding/assets/taipei_population_road_network_comparison/workspace_preflight.json) | 123382 | `5c5866851729b74d162ff83e2c7054436957ad233c3864c745942a9f588d1c48` |
| [finding/taipei_population_road_network_comparison.ipynb](../finding/taipei_population_road_network_comparison.ipynb) | 3978521 | `eea838af99c3a907ec6a8dad2f52f120f1f3a1777ae1976eee1465c0e3a0c293` |
| [finding/taipei_population_road_network_comparison_plots.py](../finding/taipei_population_road_network_comparison_plots.py) | 11874 | `283759a86d88befc53172734270374249af7eac1028fc5523ed40fe03aaf2bff` |
| [finding/taipei_population_road_network_comparison_support.py](../finding/taipei_population_road_network_comparison_support.py) | 28585 | `ec8b106830af73f4533f2a29585f7de955ef40ab5498f63c644aabc01fcd6064` |
| [finding/validate_taipei_population_road_execution.py](../finding/validate_taipei_population_road_execution.py) | 76214 | `10cf7b0ee9e1378126fa08f5ce2cc548b43613ac417983172ee6372398d10c55` |
| [finding/verify_taipei_population_road_network_comparison.py](../finding/verify_taipei_population_road_network_comparison.py) | 13378 | `a6c7c3a7d6f39129627c508cf236602e1c568129224eac02408b59018b0e2221` |
| [finding/assets/taipei_population_road_network_comparison/delivery_manifest.json](../finding/assets/taipei_population_road_network_comparison/delivery_manifest.json) | 15919 | `6678bd6cb8953978afc513f8c8ae23359623f0c1fc028eff368709d4631292da` |

## 學生交付與停止點

請先審閱Notebook、完整15＋5差異、重疊／零值／地理反證、Finding05候選與PROJECT diff。學生自行在VS Code stage、commit及push；建議訊息：`Complete Unit 5.2 fixed-cluster population and road network comparisons`。Codex未代做Git寫入，未推定成員人工貢獻。停止Unit5.2，等待審查與下一單元明示授權，不開始5.3或Chapter6–9。
