# Traffic Volume Survey Acquisition and Feasibility Report

建立／更新：2026-12-04T05:58:45.152123+08:00。Codex協助取得與初步品質審查；人工研究審查Pending。所有路徑相對本暫存目錄。

**執行狀態：所有主要連結與已發現HTML附件均已完成嘗試；失敗另列。P21 STOP保持，正式研究完成度未變。**

## 1. 範圍、來源與取得方式

只取得113／114年度路口、圓環、路段與行人八類調查。官方頁面及指定「114年度官網交通流量調查資料(1150930)」兩頁PDF均保存原bytes；PyMuPDF解析42個超連結，再依年度列及類型選出八個目錄。類別目錄的相對檔案超連結在PyMuPDF為kind=3/file，不能只取uri而誤認沒有連結。

[官方資料頁](https://bote.gov.taipei/cp.aspx?n=E0C93DC334AE8028)；[原索引PDF](sources/index/114年度官網交通流量調查資料(1150930).pdf)；[八目錄清冊](catalogue_registry.json)。

先查年度整包：本次檢查官方頁、目錄PDF、相關公開資料大平臺目錄及公開搜尋，未找到可直接取得113／114完整年度數據的官方ZIP／單一CSV／整份報告。374-byte的資料大平臺CSV為cp950編碼，只有一筆指向舊113索引的網址，不是交通量表。107年委託報告頁明示限閱，未嘗試取得受限報告；108年目錄未列下載檔，不把舊年度報告當本次資料。這是本次所查入口的結果，不證明任何其他官方管道都不存在。

主資料均由目錄實際連結取得XLSX、PDF、HTM。HTM為Excel框架頁，另沿公開filelist、frame、worksheet、圖像與樣式引用補抓附件；沒有猜測未列URL、繞過權限、使用付費API或執行JavaScript，因此不需Playwright。

程式：[acquire_surveys.py](acquire_surveys.py)、[audit_surveys.py](audit_surveys.py)、[spatial_feasibility.py](spatial_feasibility.py)、[deliver_audit.py](deliver_audit.py)、[verify_audit.py](verify_audit.py)。最多兩條下載連線；主要檔每次至少1.5秒，HTML附件初期0.75秒、後期0.25秒，另遵守可讀robots的crawl-delay。401／403／429即停，不以改IP／憑證或驗證繞過；404／410視明確失效連結，其他暫時錯誤最多三次退避重試。

已驗證快取按URL及本機SHA跳過；partial檔支援HTTP Range／If-Range，伺服器回200則重新寫partial而非錯誤append。原始檔名保留，Windows不合法字元才有明示替換／同名不同內容加URLhash區別。逐筆journal與分批cache checkpoint支援中斷接續；OneDrive曾暫時鎖住HTML cache原子替換，僅重試本機IO並核對已保存SHA，沒有改ACL／安全設定。腳本執行中斷及重啟不等於新增模型或來源下載失敗。

## 2. 完整清冊與下載完整性

| 年度 | 類別 | 目錄列／分檔記錄 | 類型內主站號 | 主要檔連結 | 成功 | 失敗 | 未嘗試 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 113 | 路口 | 208 | 206 | 624 | 622 | 2 | 0 |
| 113 | 圓環 | 5 | 5 | 15 | 15 | 0 | 0 |
| 113 | 路段 | 23 | 23 | 69 | 69 | 0 | 0 |
| 113 | 行人 | 18 | 17 | 54 | 54 | 0 | 0 |
| 114 | 路口 | 225 | 221 | 675 | 675 | 0 | 0 |
| 114 | 圓環 | 4 | 4 | 12 | 12 | 0 | 0 |
| 114 | 路段 | 23 | 23 | 69 | 69 | 0 | 0 |
| 114 | 行人 | 19 | 18 | 57 | 57 | 0 | 0 |

主要檔成功1573／1575；已取得HTML附件18240份。全清冊成功19829份、失敗2筆；成功來源合計5,464,281,393 bytes（按實體來源檔，含證據／附件，不代表獨立觀測）。

113年依類型內主站號得到206／5／23／17，與決算參考相符；這是下載目錄實數核對，不是假設網站一定完整。路口EI089、NI035各有(1)/(2)分檔，行人P014有上下午／離峰，故目錄列數較多。114年路口另有EI089、NI015、SI013、SI014分檔。跨類型可能同址，不能把各類主站號加總當全市獨立地理位置數。

[source_registry.csv](source_registry.csv)逐URL來源／角色；[download_manifest.csv](download_manifest.csv)列原名、網址、日期、HTTP、大小、SHA、快取／續傳與結果；[download_failures.csv](download_failures.csv)保留失敗；[duplicate_content_groups.csv](duplicate_content_groups.csv)以SHA辨識同bytes來源，不因檔名相似刪掉年度或站點。

兩個失效PDF為113年度路口SI023與SI026；兩站的XLSX及HTM均已取得，沒有將PDF失效誤記成整站資料缺失。

| 年度 | 類型／站點 | HTTP | 來源 | 錯誤 |
| --- | --- | --- | --- | --- |
| 113 | 113/intersections/SI023 | 404 | https://online.bote.gov.taipei/botedata/%E4%BA%A4%E9%80%9A%E6%B5%81%E9%87%8F/113%E5%B9%B4%E5%BA%A6/PDF/SI023.pdf | HTTPError('404 Client Error: Not Found for url: https://online.bote.gov.taipei/botedata/%E4%BA%A4%E9%80%9A%E6%B5%81%E9%87%8F/113%E5%B9%B4%E5%BA%A6/PDF/SI023.pdf') |
| 113 | 113/intersections/SI026 | 404 | https://online.bote.gov.taipei/botedata/%E4%BA%A4%E9%80%9A%E6%B5%81%E9%87%8F/113%E5%B9%B4%E5%BA%A6/PDF/SI026.pdf | HTTPError('404 Client Error: Not Found for url: https://online.bote.gov.taipei/botedata/%E4%BA%A4%E9%80%9A%E6%B5%81%E9%87%8F/113%E5%B9%B4%E5%BA%A6/PDF/SI026.pdf') |

## 3. 資料結構與全部檔案品質

XLSX使用標準OOXML ZIP/XML逐工作表讀取，不安裝或更改既有環境套件；不啟動Excel、不執行macro／公式／外部連結。保存工作表名稱、儲存格型態、合併欄、cached公式值／錯誤、原始時間列、車種／轉向標籤及圖像成員數。PDF逐頁抽文字並核對日期、星期與時段；HTM盤點frame及附件引用。原值／零／空白／錯誤皆保留，沒有數據清理或交通量預測。

[全部主要檔案結構與可讀性](file_quality_inventory.csv)、[每站完整初審](survey_station_inventory.csv)、[每檔JSON證據](analysis/file_audits/)、[各組日期與品質](coverage_quality_summary.csv)。

HTML附件另逐檔核對bytes與SHA；圖片以Pillow讀取尺寸、格式及verify，XML依原格式解析，Office樣式／二進位只檢查非空而不執行。附檔內容讀取未通過0件、圖像EXIF帶GPS欄位0件；照片metadata即使有GPS也不自動當調查站點。詳[supporting_resource_inventory.csv](supporting_resource_inventory.csv)。

內容解析失敗0件；XLSX含原始Excel錯誤值（t=e）的站點分檔記錄182筆；日期／星期／目錄年度待核對記錄10筆。錯誤值不代表所有原始車輛數都錯，也不可以把錯誤PCU／比例欄當有效。t=e不證明本檔仍保留計算公式，實際formula_cells與缺cached值另列；逐格位置在相應file_audits JSON。

逐格原始錯誤值共10595格，其中原始「調查」工作表0格；空白範本或零分母等來源成因尚未逐格確認，不能把全部錯誤都等同有效觀測受損。詳[Excel錯誤值](excel_error_inventory.csv)、[日期星期衝突](date_weekday_conflicts.csv)。保留原標籤與日曆推算兩者，不自動更正。

| 代表檔 | 日期 | 原始時間列間隔min | 標示時間聯集min | 有一般數值列時間聯集min | PCU標籤 | cached錯誤格 |
| --- | --- | --- | --- | --- | --- | --- |
| 113/intersections/EI001 | ["2024-09-03"] | [15] | 240 | 240 | True | 0 |
| 114/intersections/EI001 | ["2025-06-11"] | [15] | 240 | 240 | True | 0 |
| 113/roundabouts/R001 | ["2024-05-08"] | [15] | 240 | 240 | True | 44 |
| 114/roundabouts/R001 | ["2025-09-11"] | [15] | 240 | 240 | True | 44 |
| 113/road_sections/A001-113 | ["2024-09-10"] | [15] | 480 | 360 | True | 49 |
| 114/road_sections/A001-114 | ["2025-09-03"] | [15] | 480 | 390 | True | 49 |
| 113/pedestrians/P001 | ["2024-05-15"] | [15] | 240 | 240 | False | 0 |
| 114/pedestrians/P001 | ["2025-06-24"] | [15] | 240 | 240 | False | 0 |

代表路口含「基本／調查／表／圖」；路段含「基本／調查／表(主幹道)／表(匝道)」；行人含行人與干擾車流資料。原始車輛數（輛）和PCU為不同欄／目標，不能互相替代，車種當量不得從另一類表或另一年直接套用。行人數（人）與干擾車流（輛）也分開。

| 年度／類別 | 實讀車種標籤 | 轉向／動作標籤 | 基本表方向標籤 | 時間格式尚待人工判讀記錄 |
| --- | --- | --- | --- | --- |
| 113/路口 | ["公車", "大型車", "小型車", "機車", "機車二段", "自行車"] | ["上匝道", "下匝道", "右轉", "左轉", "直行", "直走", "直進", "迴轉", "逆向"] | ["A", "B", "C", "D", "E", "F"] | 0 |
| 113/圓環 | ["公車", "大型車", "小型車", "機車", "機車二段", "自行車"] | ["上匝道", "下匝道", "右轉", "左轉", "直行", "直走", "直進", "逆向"] | ["A", "B", "C", "D", "E", "F"] | 0 |
| 113/路段 | ["大型車", "大型重型機車", "大客車", "大貨車", "小型車", "機車", "砂石車", "自行車"] | ["上匝道", "下匝道"] | ["←出城", "←進城", "出城", "出城→", "基隆路高架道路(新店永和匯流交織進城)", "基隆路高架道路（新店永和匯流交織出城）", "進城", "進城→"] | 0 |
| 113/行人 | ["大", "大型車", "小", "小型車", "機", "機車"] | ["右轉", "左轉", "直進", "紅燈右轉", "綠燈右轉", "綠燈左轉", "迴轉"] | ["A", "B", "C", "D", "E", "F"] | 0 |
| 114/路口 | ["公車", "大型車", "小型車", "機車", "機車二段", "自行車"] | ["上匝道", "下匝道", "右轉", "左轉", "直行", "直走", "直進", "迴轉", "逆向"] | ["A", "B", "C", "D", "E", "F"] | 0 |
| 114/圓環 | ["公車", "大型車", "小型車", "機車", "機車二段", "自行車"] | ["上匝道", "下匝道", "右轉", "左轉", "直走", "直進", "逆向"] | ["A", "B", "C", "D", "E", "F"] | 0 |
| 114/路段 | ["大型車", "大型重型機車", "大客車", "大貨車", "小型車", "機車", "砂石車", "自行車"] | ["上匝道", "下匝道"] | ["←出城", "←進城", "出城", "出城→", "基隆路高架道路(新店永和匯流交織進城)", "基隆路高架道路（新店永和匯流交織出城）", "進城", "進城→"] | 0 |
| 114/行人 | ["大", "大型車", "小", "小型車", "機", "機車"] | ["右轉", "左轉", "直進", "紅燈右轉", "綠燈右轉", "綠燈左轉", "迴轉"] | ["A", "B", "C", "D", "E", "F"] | 0 |

車種／轉向欄按原標籤記錄；「機車二段」不擅改為獨立車種。路段表可用進城／出城或目的地描述方向，沒有A–H代碼不表示缺少方向資料。另存的raw_direction_codes可能包含範本未實際使用的方向，不能直接當有效approach數。PCU／輛欄存在與數值可讀不等於所有彙總公式都合格。

代表PDF已另渲染並目視核對：[路口](analysis/representative_previews/intersection_113.png)、[路段](analysis/representative_previews/road_113.png)、[行人](analysis/representative_previews/pedestrian_114.png)、[圓環](analysis/representative_previews/roundabout_114.png)。這四頁檢視不表示全部圖像已人工定位或全表數值均已獨立重算。

代表性跨格式／表內差異：113 A001的17:30–18:30進城，XLSX「基本」G15/H15列交通量3532；「表(主幹道)」A10/Y10為同一時段、PCU值3531.3799999999997；PDF第一頁展示3531。保留原值並列為待核對的彙整／四捨五入口徑，不擅改為同值，也不斷言唯一成因。詳[代表性目視與儲存格核對證據（Codex協助）](analysis/representative_manual_review.json)。

時間欄位為本次原表的標示／填值證據，非已核准完整觀測制度。多數原始列為15分鐘，展示表有固定或滑動的一小時；重疊尖峰窗不得重複加總。保留數值填入與全零列狀態，不把全零自動判為未調查，也不把空白當0。原始XLSX時間範圍可能較PDF展示範圍長，不能只看PDF或只看標籤就推成年均暴露。

| 年度／類別 | 實際日期數 | 日期起迄 | 星期 | 原始列間隔min | PCU標籤分檔 | 含車輛單位分檔 |
| --- | --- | --- | --- | --- | --- | --- |
| 113/路口 | 15 | 2024-04-23 ～ 2024-09-11 | ["Thu", "Tue", "Wed"] | [15] | 208 | 208 |
| 113/圓環 | 5 | 2024-04-23 ～ 2024-09-11 | ["Thu", "Tue", "Wed"] | [15] | 5 | 5 |
| 113/路段 | 2 | 2024-09-10 ～ 2024-09-26 | ["Thu", "Tue"] | [15] | 23 | 23 |
| 113/行人 | 9 | 2024-04-23 ～ 2024-09-14 | ["Sat", "Thu", "Tue", "Wed"] | [15] | 0 | 18 |
| 114/路口 | 14 | 2025-06-11 ～ 2025-11-18 | ["Mon", "Thu", "Tue", "Wed"] | [15] | 225 | 225 |
| 114/圓環 | 3 | 2025-06-25 ～ 2025-09-11 | ["Thu", "Tue", "Wed"] | [15] | 4 | 4 |
| 114/路段 | 1 | 2025-09-03 ～ 2025-09-03 | ["Wed"] | [15] | 23 | 23 |
| 114/行人 | 8 | 2025-06-17 ～ 2025-09-09 | ["Sun", "Thu", "Tue", "Wed"] | [15] | 0 | 19 |

單站多為指定日、指定晨昏／特定時段的調查，目錄年更新不等於每天或全年連續量測。日期必須從實際表讀回；不能用目錄113／114當成每站都同日或整年觀測。未建立全年、季節、週末／平日與深夜外推所需抽樣權重或代表性。

| 年度／類別 | 主站號：不同日期標籤數之分布 | 分檔：有數值列涵蓋分鐘數之分布 |
| --- | --- | --- |
| 113/路口 | {"1": 206} | {"240": 208} |
| 113/圓環 | {"1": 5} | {"240": 5} |
| 113/路段 | {"1": 23} | {"360": 14, "450": 1, "390": 3, "480": 4, "435": 1} |
| 113/行人 | {"1": 17} | {"240": 14, "120": 4} |
| 114/路口 | {"1": 221} | {"240": 225} |
| 114/圓環 | {"1": 4} | {"240": 4} |
| 114/路段 | {"1": 23} | {"390": 9, "450": 1, "360": 10, "420": 1, "480": 2} |
| 114/行人 | {"1": 18} | {"240": 18, "120": 1} |

上述分鐘數是原始表有一般數值填入的時間列聯集；可能含合法全零列，不把全零或時間範本自行判為真實觀測／缺失。詳細[調查頻率清冊](survey_frequency_inventory.csv)保留站號、日期與分檔對應。

| 年度／類別 | 分檔數 | 06–09有填值列 | 09–17有填值列 | 17–19有填值列 | 19–22有填值列 | 22–06有填值列 |
| --- | --- | --- | --- | --- | --- | --- |
| 113/路口 | 208 | 208 | 0 | 208 | 0 | 0 |
| 113/圓環 | 5 | 5 | 0 | 5 | 0 | 0 |
| 113/路段 | 23 | 23 | 8 | 23 | 23 | 6 |
| 113/行人 | 18 | 14 | 1 | 17 | 0 | 0 |
| 114/路口 | 225 | 225 | 0 | 225 | 0 | 0 |
| 114/圓環 | 4 | 4 | 0 | 4 | 0 | 0 |
| 114/路段 | 23 | 23 | 13 | 23 | 23 | 3 |
| 114/行人 | 19 | 18 | 1 | 18 | 0 | 0 |

此表只問原始表在各研究時段是否有任何可讀一般數值列，不能當整段時數、各方向或全年均已涵蓋。[逐站時段盤點](research_time_bin_coverage.csv)另列分鐘數與整個時段是否填滿；未把日期移位或將部分時段補成完整五時段。

## 4. 跨年共同站點與地理涵蓋

| 類別 | 共同主站號 | 共同正規化站名 | 主站號＋站名均同 | 座標確認同址 |
| --- | --- | --- | --- | --- |
| 路口 | 198 | 130 | 127 | NA |
| 圓環 | 4 | 4 | 4 | NA |
| 路段 | 23 | 23 | 23 | NA |
| 行人 | 17 | 17 | 17 | NA |

站名正規化只用NFKC、去空白及臺→台；不把相似路名或附近地點硬併。站號可能重編或重用，站名也可能只是標點、道路順序或文字改變。以上是目錄共同性，不是座標確認的固定panel；[cross_year_station_matching.csv](cross_year_station_matching.csv)完整列兩年原名與衝突。

全部已讀主要資料中，明示座標標籤待審記錄0筆；沒有自行指定調查經緯度。照片、簡圖、道路名稱、OSM幾何交點、目前VD座標都不自動成為調查站座標。沒有可靠站點／調查路段幾何時，真實行政區／里覆蓋數、監測道路長度及與VD同址比例均NA，不是0。

為評估後續匹配成本，另對原15類OSM道路做名稱候選審查：NFKC／臺台／去空白，再去道路段號形成**放寬的道路家族候選**。相交線可能是高架／地面、分隔車道或不同交點；沒有選第一點、吸附、取centroid或把候選寫入正式資料。

| 年度 | 完整放寬路名匹配分檔 | 有幾何交點候選分檔 | 候選可能涉及里數 | 候選涉及區數 | 已確認實際涵蓋里數 |
| --- | --- | --- | --- | --- | --- |
| 113 | 222 | 196 | 226 | 12 | NA |
| 114 | 231 | 205 | 220 | 12 | NA |

**候選里數／區數不是調查覆蓋率**，亦不是可靠上下界；未匹配路名不證明沒有調查。有單一道路名稱的路段／橋梁站尤其缺少調查截面／端點，不能把整條同名路長當監測路長。

[osm_name_match_candidates.csv](osm_name_match_candidates.csv)包含原名、候選OSM way ID與限制；[unconfirmed_geometric_crossings.csv](unconfirmed_geometric_crossings.csv)僅為待審幾何候選，禁止當已確認survey坐標使用。

## 5. VD與四個案例里的覆蓋問題

VD比對只使用既有726筆位置表（來源UpdateTime：['2026-11-11T00:00:00.000+08:00']），未呼叫新VD或付費API。它是既有較晚的設備快照，不能證明2024／2025實際運作或服務路段。

| 年度 | 站點分檔有同名道路VD | 同名道路的不同VD設備 | 真正空間同址／有效暴露重疊 |
| --- | --- | --- | --- |
| 113 | 220 | 484 | NA |
| 114 | 240 | 498 | NA |

以上僅為道路名稱層級的候選重疊，沒有計算或假稱站點距離／同址比例，也不能由目前設備位置回推歷史流量。

| 年度 | 里 | 固定里碼 | 幾何候選站點 | 同名道路均存在候選 | 確認涵蓋 |
| --- | --- | --- | --- | --- | --- |
| 113 | 名山里 | 6301100026 | ["113/intersections/EI121", "113/intersections/NI020"] | ["113/intersections/EI121", "113/intersections/NI020"] | UNCONFIRMED |
| 114 | 名山里 | 6301100026 | ["114/intersections/EI121"] | ["114/intersections/EI121"] | UNCONFIRMED |
| 113 | 天和里 | 6301100039 | [] | [] | UNCONFIRMED |
| 114 | 天和里 | 6301100039 | [] | [] | UNCONFIRMED |
| 113 | 新安里 | 6301100045 | [] | [] | UNCONFIRMED |
| 114 | 新安里 | 6301100045 | [] | [] | UNCONFIRMED |
| 113 | 翠山里 | 6301100050 | [] | [] | UNCONFIRMED |
| 114 | 翠山里 | 6301100050 | [] | [] | UNCONFIRMED |

名山有候選不等於調查截面已確認位於里內；其他三里沒有候選也不證明未受調查。四里皆需官方定位或人工逐圖審查後才能確定。保留原固定里界，不重做事故歸里、不改案例、不新增事故—站點配對。

## 6. 使用、再散布與適用性

[官方資料開放宣告](https://bote.gov.taipei/cp.aspx?n=8FC866F8D920A808)採政府資料開放授權條款第1版並要求註明出處；其範圍與第三方著作、個資及特別聲明例外需一併保留。頁尾較保守文字仍存在，不以頁尾或private repo單獨推論整包再散布資格。原來源與權利證據留在sources/evidence；未取得限閱報告、不購買資料。OSM候選參照另依OSM contributors／Geofabrik ODbL1.0標示，不把不同來源權利混在一起。

適用性：可作已定位特定調查日／時間、方向／轉向與車種的道路使用描述及未來局部研究可行性證據；原始15分鐘表較單看PDF有更多可審資訊。但地點選擇、日期／時段代表性、分方向分母、主幹道／匝道、行人與干擾車流、PCU與輛的目標差異，以及未確認定位，都使它目前不適合作456里2024–2025全年事故模型的完整交通暴露offset。沒有正式VKT、AADT／ADT、季節補值或交通量預測。

下一步建議僅供人工審查：先檢視失效連結與原Excel錯誤值，再對有限站點逐圖確認位置、調查截面、方向及原始有效時間列；確認同址跨年身份和道路／事故空間分母相容。若需要重算PCU、整併交通量、配對事故或建立新模型，須另外授權。本輪沒有進行上述工作。

## 7. 重現、保護與停止點

在研究工作包根使用原.venv，不更新套件。依序執行以下階段；已有快取會按SHA讀回，沒有必要重新取得固定來源。首次取得日期與此次下載時間均保留在清冊，不把重讀時間冒充調查日期。

```powershell
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py bootstrap
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py catalogues
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py plan
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py evidence
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py download
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py html-dependencies --year 113
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py html-dependencies --year 114
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py html-combine
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/audit_surveys.py
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/audit_surveys.py supporting
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/spatial_feasibility.py
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/deliver_audit.py
& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/verify_audit.py
```

最後的verify_audit.py獨立重讀來源PDF連結、清冊、全部成功來源的bytes／SHA、定位空值與11個保護pins，產出independent_verification.json及本暫存包的audit_output_manifest.json；不呼叫下載或生產解析helper。此驗證不取代人工研究審查、完整數值重算或定位確認。

資料已保存在113／114及四類子目錄，沒有正式納入Dataset B。PROJECT、RESEARCH_HANDOVER、原里界、原道路、既有VD、P21 checkpoint與封存manifest共11個具名來源／控制pins前後一致，見[protected_inputs.json](protected_inputs.json)。未改其他研究檔、未做Git寫入或環境／ACL變動。

**本次僅取得、清冊、初步品質與候選涵蓋審查；新增模型0、付費API0、購買0、正式VKT0。P21 STOP保持，正式完成度未更新。完成後停止，等待人工研究審查。**
