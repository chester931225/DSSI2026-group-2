# Unit 6.2A — Road Network & Traffic Exposure Enhancement Feasibility Completion Report

2026-12-01；繁體中文；Mode A；**本地可行性技術交付；人工審查Pending；完成即STOP。**

## A. Executive Summary

**現有OSM屬Level B，只足以做受限幾何代理Pilot；不具全456里拓樸路口建置資格。2024／2025局部歷史車流表確實可取得，但目前不能建立全里交通暴露或VKT。建議Option A維持原主要研究；Option C可另作局部站點研究。**

1. 原Geofabrik固定快照2025-01-01T21:21:00Z，ZIP SHA保持；全臺737,817線。實際原PRJ為EPSG:4326，前序工作投影EPSG:3826；本次不沿用Prompt將原圖資也寫3826的近似描述。有osm_id、fclass、oneway、layer、bridge、tunnel；沒有原node ID、ordered way-node清單、junction或access。研究用PBF未找到，套件測試fixture不算來源。
2. 無法可靠確認所有平面可通行路口。普通shape／degree2、重複雙向edge、立體交叉、複雜分隔道路、圓環／匝道均有不同失效途徑；相同高度標籤也不證明共享OSM節點。
3. 已完成24里Pilot，各行政區原道路密度最低／最高各1里，先凍結且不用事故、分群或相關選樣。保留2013個幾何交點紀錄，1553個GEO-P1未確認代理；303個點有高度signature衝突，不計為確認路口。12個局部QA中心至少相隔300m；學生人工與地面查核未完成。
4. 全456候選建置Gate不通過，未產生全市候選資料或空白替代表；INT-S1/S2真實路口數皆Blocked。所有Pilot確認路口數NA；不能報真正路口密度或增量環境資訊。10／20m僅人工同entity、同高度、連通且完整diameter限制的試驗，沒有盲合併現場路口。
5. [官方總索引](https://bote.gov.taipei/cp.aspx?n=E0C93DC334AE8028)列113／114年度，各路段索引有23站。本次每年只抽第一站A001大度路的實際兩頁調查表，日期2024-09-10（二）及2025-09-03（三），包含分車種輛數、兩方向、主幹道／匝道及PCU；不是目錄存在便假設全份到手。[2024實際站表](https://online.bote.gov.taipei/botedata/%E4%BA%A4%E9%80%9A%E6%B5%81%E9%87%8F/113%E5%B9%B4%E5%BA%A6/PDF/A001-113.pdf)、[2025實際站表](https://online.bote.gov.taipei/botedata/%E4%BA%A4%E9%80%9A%E6%B5%81%E9%87%8F/114%E5%B9%B4%E5%BA%A6/PDF/A001-114.pdf)均已保存核對。
6. 兩表主觀測07–09與17:30–21:30，另列滾動尖峰小時，不能重複加總。沒有全天、假日、季節或完整T5；PCU不是車輛數，六小時不等於ADT／AADT。
7. [VD靜態官方來源](https://data.gov.tw/dataset/135705)實際XML UpdateTime=2026-11-11T00:00:00.000+08:00，共726設備，725可唯一歸247里（54.1667%），1點在原市域外或孔洞。這只表示2026現況設備點涵蓋，歷史合格流量VillageCoverage與RoadLengthCoverage都未知NA；726筆RoadSection起訖文字皆空，雖有DetectionLinkID仍沒有長度／歷史OSM對照。
8. [舊版VD資料目錄](https://data.taipei/dataset/detail?id=e57afe7f-3c9e-4f31-9208-eed859a92600)當次回應ExchangeTime=2024/11/14T16:46:02，724設備，與2026靜態ID重疊594。未將不同時點硬接為歷史暴露；TimeInterval原值5及Volume／Speed／Occupancy欄位尚缺此舊格式的完整單位、聚合語義，不直接套新版定義。
9. [TDX歷史服務規格](https://tdx.transportdata.tw/api-service/swagger/historical/4b4708cc-ab49-4037-a896-e24544d51609)官方搜尋可見說明提2021-07以後、10次／點或20MB／點及會員key；本次live頁只得JS殼，沒有帳號、key、付費或實際歷史API。臺北2024/25特定端點完整性與費用方案仍未驗證。[166031目錄](https://data.gov.tw/dataset/166031)已下架，不誤列為可用現行服務。
10. 有限站點資料為T2；現況設備另為T1；T3/T4未通過。道路配對、方向／車道、完整日期與未監測巷弄缺口仍阻斷VKT，不能以少數道路VKT作全里事故分母。
11. 建議A供目前研究採決，C可另授權局部站點研究；B要同時點原node-way拓樸與人工QA，D另立完整暴露研究。工時、總歷史容量、金額未知，不虛構精確成本。原Chapter6不應因尚未合格的候選資料被迫改規格或等待。
12. 原A/B/C、Association、Feature Registry、6H／11比較／REG-S3／171預算、Findings01–07及E62候選保持。新正式變數0、事故Outcome關聯0、真實事故Outcome fit0、分群0、套件／環境／ACL／安全變更0、Git寫入0。Unit6.2最終學生驗收仍Pending，正式進度71%，74%只在其驗收後；6.2A不自行增加權重。6.2B／6.3–6.5仍未授權。

## B. Numerical Summary Tables

### Table 1 — OSM Topology Readiness

| source | format | node_connectivity | height_tags | readiness |
| --- | --- | --- | --- | --- |
| 原GeofabrikZIP | SHP線，737817全臺 | 缺node ID及連接清單 | bridge/tunnel/layer有 | LevelB；有限代理Pilot |
| 原B3道路長度 | CSV聯集長度 | 無 | 聯集已壓縮 | 保持原變數；不能還原拓樸 |
| 原始研究PBF | 未找到 | Unavailable | Unavailable | Not available |

### Table 2 — Intersection Method Comparison

| method | pilot_N | count | status | unique_interior_count | uncertain | grade_conflict_points | boundary_points |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INT-S1 | 24 | NA | Blocked; original node IDs missing | NA | NA | NA | NA |
| INT-S2 | 24 | NA | Blocked; no verifiable consolidation graph | NA | NA | NA | NA |
| GEO-P1 | 24 | 1553 | Unconfirmed geometry proxy only, not physical intersections | 1553 | 1553 | 303 | 0 |

count對GEO-P1只指唯一計算座標，不是全市唯一實體路口。全部1553代理皆未確認。高度衝突303為點數，不是互斥路口分型的普查。

### Table 3 — Pilot Village Results（24里；代理，不是確認路口）

| district_name | standard_village_name | village_area_km2 | osm_road_length_km | osm_road_density | confirmed_intersection_count | geometry_proxy_unique_count | geometry_proxy_density | geometry_proxy_per_inclusive_road_km |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 中山區 | 劍潭里 | 2.50947 | 30.0578 | 11.9777 | NA | 197 | 78.5025 | 6.55403 |
| 中山區 | 正守里 | 0.112269 | 5.2223 | 46.5162 | NA | 37 | 329.567 | 7.08499 |
| 中正區 | 林興里 | 0.463615 | 9.15514 | 19.7473 | NA | 80 | 172.557 | 8.73826 |
| 中正區 | 廈安里 | 0.0824302 | 3.58233 | 43.459 | NA | 43 | 521.653 | 12.0034 |
| 信義區 | 泰和里 | 0.702924 | 5.36717 | 7.63549 | NA | 55 | 78.2445 | 10.2475 |
| 信義區 | 四維里 | 0.0570311 | 2.30877 | 40.4826 | NA | 37 | 648.769 | 16.0259 |
| 內湖區 | 大湖里 | 2.92176 | 11.4295 | 3.91186 | NA | 53 | 18.1397 | 4.63711 |
| 內湖區 | 瑞陽里 | 0.194936 | 6.64385 | 34.0822 | NA | 77 | 395.001 | 11.5897 |
| 北投區 | 大屯里 | 4.38377 | 10.8274 | 2.4699 | NA | 47 | 10.7214 | 4.34082 |
| 北投區 | 尊賢里 | 0.0777101 | 3.08053 | 39.6414 | NA | 38 | 488.997 | 12.3355 |
| 南港區 | 九如里 | 7.23148 | 34.1029 | 4.7159 | NA | 115 | 15.9027 | 3.37214 |
| 南港區 | 聯成里 | 0.124093 | 4.3012 | 34.6611 | NA | 45 | 362.631 | 10.4622 |
| 士林區 | 平等里 | 6.42915 | 15.9135 | 2.47521 | NA | 57 | 8.86588 | 3.58187 |
| 士林區 | 舊佳里 | 0.168248 | 6.28527 | 37.3571 | NA | 67 | 398.221 | 10.6598 |
| 大同區 | 大有里 | 0.207423 | 3.86559 | 18.6362 | NA | 36 | 173.558 | 9.31293 |
| 大同區 | 建明里 | 0.147133 | 6.62903 | 45.0546 | NA | 63 | 428.183 | 9.50366 |
| 大安區 | 群英里 | 0.0688333 | 0.635487 | 9.23225 | NA | 5 | 72.6393 | 7.86799 |
| 大安區 | 誠安里 | 0.10763 | 5.25969 | 48.8682 | NA | 53 | 492.428 | 10.0766 |
| 文山區 | 指南里 | 6.50807 | 28.801 | 4.42543 | NA | 76 | 11.6778 | 2.63879 |
| 文山區 | 興家里 | 0.159484 | 5.92345 | 37.1414 | NA | 53 | 332.322 | 8.94748 |
| 松山區 | 精忠里 | 2.30851 | 27.2408 | 11.8002 | NA | 180 | 77.9723 | 6.60774 |
| 松山區 | 新聚里 | 0.14936 | 6.61635 | 44.2979 | NA | 51 | 341.456 | 7.70818 |
| 萬華區 | 騰雲里 | 0.490564 | 5.37698 | 10.9608 | NA | 21 | 42.8079 | 3.90554 |
| 萬華區 | 和平里 | 0.141943 | 6.00481 | 42.3045 | NA | 67 | 472.022 | 11.1577 |

面積km²、道路km、原道路密度km/km²；proxy density為點/km²。最後一欄使用原inclusive線聯集長度，非原扣共界effective L；原分母另欄保存。不因代理可算就核准候選J／ID／IR。

### Table 4 — Full-city Candidate Summary

**Not generated：LevelA Gate未通過。** 不建立456里NA／0空殼CSV，不報全市路口均值、SD、中位、零值、行政區總量或地圖。Pilot資料與現況設備資料獨立保存，不能移植為全市路口結果。

### Table 5 — Incremental Environmental Information

| candidate | existing_X | Pearson | Spearman | valid_N | interpretation |
| --- | --- | --- | --- | --- | --- |
| J／J/A／J/L | 原五核心＋號誌／行穿，共最多21對 | NA | NA | NA | 未具全市候選資格，不執行相關或VIF；沒有實證增量資訊結論 |

相容口徑恆等式ID=IR×RD，正值才可取log。Pilot確認路口NA；普通GEO數與inclusive L的代數核對只驗證公式，不能替代概念效度。ID與事故密度仍共用面積。

### Table 6 — Official Traffic Data Sources

| source_id | agency | dataset_name | data_period | historical_availability | spatial_unit | temporal_resolution | access_requirements | cost | verification_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BOTE-index | 臺北市交工處 | 交通流量調查資料年度總索引 | 113/114 linked | Both annual indices verified; each23 road stations listed | station catalogue | annual directory | Public PDF | Free public reading; reuse terms separately | Official documentation verified |
| SURVEY-2024 | 臺北市交工處 | 2024 A001 大度路聯外路段交通量統計表 | 2024-09-10 Tue | One actual station document verified for this year | A001 road / mainline and ramps / two directions | 07–09 and17:30–21:30 sampled hours; peak rolling hour rows overlap | Public PDF relative link from official index | Free public reading; extraction and rights review needed | Historical data confirmed accessible |
| SURVEY-2025 | 臺北市交工處 | 2025 A001 大度路聯外路段交通量統計表 | 2025-09-03 Wed | One actual station document verified for this year | A001 road / mainline and ramps / two directions | 07–09 and17:30–21:30 sampled hours; peak rolling hour rows overlap | Public PDF relative link from official index | Free public reading; extraction and rights review needed | Historical data confirmed accessible |
| VD-static | 臺北市交工處 | 臺北市車輛偵測器(VD)靜態資料 | 2026-11-11T00:00:00.000+08:00 | 2024/2025 static editions not verified | device point and DetectionLinkID | Static stock; XML UpdateInterval header60 does not mean historical stock | Public XML, one response saved | Free | Official documentation verified |
| VD-legacy | 臺北市交工處 | 臺北市車輛偵測器(VD)資料 / GetVDDATA.xml | 2024/11/14T16:46:02 | Single response carries2024 timestamp; complete historical retrieval not verified | device/lane observations; incompatible current static IDs/time | One ExchangeTime; raw TimeInterval5 unit unverified | Public XML one response; no credentials | Free public endpoint per catalogue | Historical data mentioned but not verified |
| TDX-history | 交通部 TDX | 路況資訊 v2 歷史服務 | Official summary mentions service after2021-07 | Taipei2024/2025 specific histories not authenticated/downloaded | VD / city road equipment APIs | Historical service; exact endpoint interval pending OAS/authorization | Member API key and plan; no account/key/API invocation here | Official summary10 calls/point or20MB/point; monetary plan cost unverified | Historical data mentioned but not verified |
| TDX-current | 政府資料開放平臺歷史目錄（列示提供機關地政司；轉介TDX） | 縣市即時路況(VD)已下架目錄 | Catalogue metadata2024-09-11; removed | 2024/2025 archived data not provided by this catalogue alone | VD / lane / road link metadata | Catalogue describes five-minute statistics; not an archive | Archived catalogue redirects users toTDX; current service access per endpoint/plan | Catalogue states free; TDX service plan separate | Access unavailable |
| Road-speed | 臺北市交工處 | 臺北市道路速率 | Realtime metadata | 2024/2025 history not verified | road section | Depends on actual feed timestamp | Public catalogue / interface specification | Free | Current feed only |
| Travel-time | 臺北市交工處 | 臺北市交通資訊服務說明：國道旅行時間 | Current display documentation | No complete2024/2025 travel-time dataset verified | Selected national-road corridors, not all village roads | Current display | Public official help page only | Unknown data API cost | Official documentation verified |
| Restricted-107 | 臺北市交工處 | 臺北市交通流量及特性調查（一般路口、圓環、路段） | 107/2018 | Not2024/2025; avoid mistaking title for year | historical commissioned report | Historical research report | Official entry explicitly restricted; contact/application not submitted | Unknown | Application required |

完整清冊另保留官方URL、查詢日期、格式、位置／道路／方向／車種／量／速／occupancy、權利及限制。107年限閱報告不是2024/25；道路速率／旅行時間不等於流量，較新即時資料不能代替歷史。

### Table 7 — Traffic Coverage Readiness

| source | qualified_historical_village_coverage | qualified_road_length_coverage | verified_status |
| --- | --- | --- | --- |
| BOTE-index | NA | NA | Official documentation verified |
| SURVEY-2024 | NA | NA | Historical data confirmed accessible |
| SURVEY-2025 | NA | NA | Historical data confirmed accessible |
| VD-static | NA | NA | Official documentation verified |
| VD-legacy | NA | NA | Historical data mentioned but not verified |
| TDX-history | NA | NA | Historical data mentioned but not verified |
| TDX-current | NA | NA | Access unavailable |
| Road-speed | NA | NA | Current feed only |
| Travel-time | NA | NA | Official documentation verified |
| Restricted-107 | NA | NA | Application required |

唯一可計算的現況設備點涵蓋247/456=54.1667%，另表明示不是上表合格交通涵蓋。未監測道路不填0，設備不自行代表整條路，同車多設備經過不能當獨立車輛加總。

### Table 8 — VKT Feasibility

| requirement | available | missing | blocking |
| --- | --- | --- | --- |
| Two-year observed traffic data | A001 one weekday per year;23station directories each | Full days, seasonal/day type histories | True |
| Traffic units | Survey class vehicle counts separate fromPCU | Legacy XML interval/units certified; never PCU=vehicles | True |
| Road-direction and length mapping | OSM fixed selected line lengths; currentVD link IDs | Compatible historical link geometry, detector service ranges and OSM crosswalk | True |
| Whole village road coverage | 456fixed polygons | Qualified monitored-length fractions including local roads; unknown not0 | True |
| Days | 2024=366;2025=365 | AADT qualification first | False |
| Pedestrian exposure | None | VKT measures vehicles, cannot replace pedestrian exposure | True |

日均車公里=ΣAADT×有效km；年度=該年日數×日均，2024用366、2025用365。逐日實量直接相加，不再乘天數，pooled兩年度相加。方向流量與長度匹配，雙向總量不能再套兩條分離車道。所有實際事故率計算0；車輛VKT不替代行人暴露。

### Table 9 — Research Option Evaluation

| option | research_value | quality | cost | risk | schedule_impact | recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| A | Preserve approved continuous association study | Original measurement limitations explicit | Lowest additional data cost | No intersection/flow control; no causal/exposure claim | No additional data prerequisite to original study;6.3still unauthorized | Recommended now; subject to student decision |
| B | Potentially distinguishes physical junction frequency from road quantity | Current SHP LevelB not sufficient; same-period PBF/shared-node topology and QA needed | Medium; new source retrieval / topology engineering / manual review, exact hours unknown | Complex junction and access/grade errors; not solved by geometric proxy | Do not make current main study wait for unqualified network counts | Defer formal variables; consider small authorized topology pilot later |
| C | Actual traffic use at selected historical survey stations | 2024/2025 A001 sample verified; full23station content/rights/selection not all checked | Medium-high; PDF/XLSX harmonization, map matching, compatible accident scope | Main-road selected-day bias; cannot generalize to456villages | Separate optional follow-up; new question and budget | Best concrete optional traffic follow-up, not required for main study |
| D | Compatible full-year traffic exposure / VKT | T3/T4 requirements unmet | High/unknown; histories, possible plan fees, matching and missingness models | Partial road denominator with all-village accident numerator invalid | Largest uncertain impact; no credible exact timeline | Do not pursue in current unit/course path without separate study |

### Table 10 — Proposed Next Research Step

| action | resources | deliverable | new_authorization |
| --- | --- | --- | --- |
| 保持原Chapter6主要規格；另決定6.2驗收／6.3 | 既有資料與核准契約 | 原主線研究 | 6.3執行需另授權 |
| 可選C：固定局部歷史站點、時段與道路範圍 | 合法站表、單位與時段核對、人工站點定位；新的相容研究樣本 | 局部觀測流量與品質研究，不外推456里 | 是；不自行執行 |
| 可選B：同快照PBF/node-way路口試驗 | 另授權來源／容量／工具及人工QA，不一定要新套件 | 可追溯INT-S1及有前提INT-S2試驗 | 是 |
| D完整VKT | 完整歷史流量、服務路段、方向、缺失處理及權利 | 另立暴露研究契約 | 是；目前暫緩 |

## C. Interpretation, Counterevidence and Limits

路口交會程度與道路總量在概念上不同，但本次沒有確認路口，因此不能斷言新指標已提供原RD以外的可靠資訊。原SHP幾何相交、相同layer或共享export端點都不等於原OSMnode連接；匝道、分隔車道、橋梁起訖、鄰近路口、未標圓環及出入限制缺漏可能過計或漏計。保守高度排除不是完美的立體辨識，可能排掉真實橋頭交會。沒有獨立實體路口清冊，不報precision／recall／accuracy。

Pilot先在原線表示與原市域2km bbox周邊取得道路，再在24里及100m外圍計算交點；原線不先按里切斷，不按道路共界扣除政策丟掉路口。原共同邊界、孔洞、微量重疊不修復；本次精確共界點及overlap點未觀測到，不把「沒有精確命中」解讀為不存在邊界交會。人工兩里共界案例顯示1/k補充政策，全市唯一點與逐里加權和語義分開。道路來源雖含市外緩衝，節點缺失及道路完整性仍未認證，不能聲稱所有市界分支完整。

真實QA涵蓋高度衝突、匝道、多分支、非端點交會及近鄰代理等，缺少的目標類型逐一記錄fallback；每個中心至少相隔300m，避免把同一路口多點當12獨立位置。圖只供人工審查，不等於人工驗收；真實複雜整合前後圖沒有偽造，改以人工有前提示意與實際Blocked並列。

官方資料有實際可取得的小規模歷史站表，值得局部道路研究，而不足以支持全里風險。A001調查只涵蓋固定平日部分小時，未校正全年／季節／假日；重複尖峰列不可累加，07–09不同T5的06–09，17:30小時跨T5界線不能任意按時長拆分。車種輛數與PCU總計分開；設備數不等於車流、速率不等於流量、部分路段交通量不代表全部里域暴露。原缺交通暴露限制仍在，新增道路代理不能解決生態謬誤或因果辨識。

## D. Validation and Technical Delivery

獨立核對363項（含24里各公式、96個分支／歸里抽核、XML及實際PDF內容、原檔保護），16負向授權案例，原公式／helper未被重叫當獨立驗證。人工拓樸21案例只確認設定規則；全市建置與VKT受阻狀態另列，不因測試Pass改為成功。原2245前序檔受保護，PROJECT唯一授權例外；原預期pins不由新baseline替換。Unit6.2 manifest原SHA保持，原01–07／E62／模型契約不變。

初次受限shell無外網，三份小文件讀取也曾因自動審查誤將任務視為熱力圖而拒絕。核對本次附件38／47／69行明示授權後，相同有限讀取獲准；沒有繞過限制或改安全設定。實際7份官方小文件，各<3MB，合計另見紀錄；無批次歷史下載、帳號、申請或付費。TDX live殼與官方搜尋摘要的驗證差異明示，完整歷史API未實作。PyMuPDF相容入口有deprecated提示，不影響實際讀取；不安裝套件。

正式研究Notebook含教師Background欄位／順序、套件、四份processed實際前十筆、全部使用變數數值／類別摘要、The actual analysis starts below及22實際研究章節；13研究圖包含12局部QA位置。另有處理Notebook及四表共用資料文件，乾淨kernel執行紀錄於交付清冊。人工圖與真實圖明確區隔；無HTML、事故散點／相關／迴歸或新分群。

[正式Notebook](../finding/taipei_road_network_traffic_exposure_feasibility.ipynb)／[處理Notebook](../data/code/prepare_unit62a_road_candidate_pilot.ipynb)／[隔離資料文件](../data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb)／[學生決策](../finding/assets/taipei_road_network_traffic_exposure_feasibility/unit62a_student_decision_handoff.json)／[checkpoint](../finding/assets/taipei_road_network_traffic_exposure_feasibility/unit62a_checkpoint.json)／[manifest](../finding/assets/taipei_road_network_traffic_exposure_feasibility/delivery_manifest.json)。

Git沿合法新baseline main／HEAD／cachedorigin=`33deabc36957b5bc68192f98c262e5b6822254d7`，不回復歷史07a7a92；stage保持空。cachedref不是即時push證據。新成果待學生VSCode檢閱／stage／commit／push，Codex不做Git寫入。ModeA本機saved-file可核對，跨機器FullModeB未驗證，原固定ZIP與權利依賴保留。三共同作者及預定DA／DE／PM沿指令，Codex協助不冒充個別人工工作或教授／全組驗收。

**本次有限可行性技術交付完成即STOP；全市路口與完整VKT未建置，候選正式採用False。學生先審查LevelB及24里QA、2024/25實際歷史證據／時間不足、現況設備與歷史車流差別及OptionA–D，再決定任何新增資料或研究。Unit6.2學生最終驗收仍Pending；6.2B／6.3–6.5未授權。**


## E. Actual Clean-kernel Execution and Acceptance

| path | clean_kernel | code_cells | embedded_PNG | errors | seconds | sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| data/code/prepare_unit62a_road_candidate_pilot.ipynb | True | 4 | 0 | 0 | 4.61237 | 4514c88043c782468af7ce34f48c67e0c869589b1f9cd0eeea625582d3b2523d |
| data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb | True | 5 | 0 | 0 | 3.07824 | a15eeb374a7e610da5c7fc31a3bb9d5aa44373237d3411542d56a6b9b9b2cab8 |
| finding/taipei_road_network_traffic_exposure_feasibility.ipynb | True | 47 | 13 | 0 | 3.70586 | 1ac27e0ab8a48c9d41678585e6d1a55718afd9a091d8a5f9dce799f048d4b6e3 |

三次review均GIS重算0、網路擷取0、事故Outcome fit0；無套件、環境、ACL或安全變更。

### 40項技術驗收

| number | criterion | status | evidence | qualification |
| --- | --- | --- | --- | --- |
| 1 | 原研究成果完整保護 | Pass | protected_artifact_registry.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 2 | 原道路資料版本確認 | Pass | road_archive_audit.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 3 | 原拓樸資料完整性核對 | Pass | road_topology_readiness.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 4 | 原道路變數定義保持 | Pass | road_variable_contract.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 5 | 路口拓樸資格判定 | Pass | road_topology_readiness.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 6 | 候選路口定義建立 | Pass | intersection_definition_registry.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 7 | 平面及立體交叉辨識政策 | Pass | unit62a_research_protocol.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 8 | 複雜路口整合政策 | Pass | intersection_method_registry.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 9 | 圓環及匝道處理政策 | Pass | intersection_definition_registry.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 10 | 行政里邊界處理政策 | Pass | intersection_boundary_diagnostics.csv | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 11 | 人工拓樸測試 | Pass | intersection_synthetic_tests.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 12 | Pilot選樣契約 | Pass | intersection_pilot_sample.csv | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 13 | Pilot結果或明確阻礙 | Pass | intersection_pilot_results.csv | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 14 | Pilot圖資品質診斷 | Pass | pilot_visual_QA_registry.json | 12局部中心彼此>=300m，缺少目標類型有fallback；僅內部圖資QA，人工／地面真值未完成。 |
| 15 | 候選路口方法比較 | Pass | intersection_method_comparison.csv | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 16 | 全市候選建置閘門 | Pass | full_city_candidate_construction_gate.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 17 | 全市候選資料或合理不建置決策 | Pass | full_city_candidate_construction_gate.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 18 | 路口數量定義 | Pass | intersection_definition_registry.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 19 | 路口密度定義 | Pass | road_variable_contract.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 20 | 每公里道路路口數定義 | Pass | road_variable_contract.json | LevelB；僅24里未確認幾何代理。INT-S1／S2及全市實體路口資料Blocked，合理停止，不當成功建置。 |
| 21 | 指標數學依賴核對 | Pass | unit62a_independent_verification.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 22 | 候選環境診斷或不適用說明 | Not applicable | intersection_candidate_design_diagnostics.json | 沒有合格全市候選，不計21環境配對、全市分布或EXT-I1–I4 X-only VIF。 |
| 23 | 官方車流資料來源清冊 | Pass | traffic_data_source_registry.csv | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 24 | 2024年歷史資料可取得性 | Pass | historical_station_verification.json | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 25 | 2025年歷史資料可取得性 | Pass | historical_station_verification.json | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 26 | 車流時間涵蓋評估 | Pass | traffic_temporal_coverage_assessment.csv | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 27 | 車流空間涵蓋評估 | Pass | traffic_spatial_coverage_assessment.csv | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 28 | 車流資料權利及成本 | Pass | traffic_data_access_requirements.json | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 29 | 車流資料品質限制 | Pass | traffic_source_verification.json | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 30 | VKT建置可行性 | Pass | traffic_vkt_feasibility.json | 只確認A001兩單日局部時段；現況設備726／247里不是歷史有效涵蓋。T2局部站點可議，T3/T4／里級VKTBlocked。 |
| 31 | 四種研究方案比較 | Pass | research_option_comparison.csv | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 32 | 後續研究設計候選 | Pass | supplementary_research_design_proposal.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 33 | 正式Notebook | Pass | notebook_execution.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 34 | 獨立驗證 | Pass | unit62a_independent_verification.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 35 | 負向授權測試 | Pass | unit62a_negative_authorization_tests.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 36 | 正式研究變數新增為零 | Pass | unit62a_student_authorization.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 37 | 新事故Outcome相關分析為零 | Pass | unit62a_independent_verification.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 38 | 正式事故Outcome模型擬合為零 | Pass | unit62a_independent_verification.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 39 | 原核心假說及模型預算不變 | Pass | unit62a_student_authorization.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |
| 40 | Checkpoint Manifest及人工交接 | Pass | unit62a_checkpoint.json | 本項表示可行性稽核與據實決策完成，不代表拓樸或暴露資料已合格、人工或教師驗收。 |

Pass指可行性審查與明確停止決策，不把LevelB、全市路口未生成或VKT受阻改寫為已可用。39項稽核Pass，環境候選診斷Not applicable；學生最終驗收False。

### Data Artifacts and Figures

- [pilot_environment.csv](../data/processed/unit62a_road_candidate_pilot/pilot_environment.csv)：24列×10欄；SHA `7846cda8f50b79cde2f08e28989d15e0b71481debe5b5a8e0c383b1585750712`。
- [pilot_village_results.csv](../data/processed/unit62a_road_candidate_pilot/pilot_village_results.csv)：24列×24欄；SHA `72da14898f36ae7323c9dee2d9db0424bf7b1a307d91cdeafb1b741576fae532`。
- [pilot_geometry_crossings.csv](../data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv)：2013列×26欄；SHA `c2c4058c566b9219b60862e955944702ef0926acfb25200976166dd51c368b99`。
- [current_vd_equipment_locations.csv](../data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv)：726列×18欄；SHA `88a20e20a206ef0d76eda129add06825ee866e108bdf34dce8de28e1a76d069c`。

- [01-concepts.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/01-concepts.png)
- [02-source-gate.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/02-source-gate.png)
- [03-synthetic-topology.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/03-synthetic-topology.png)
- [04-pilot-sample.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/04-pilot-sample.png)
- [05-pilot-networks.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/05-pilot-networks.png)
- [06a-local-QA.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/06a-local-QA.png)
- [06b-local-QA.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/06b-local-QA.png)
- [06c-local-QA.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/06c-local-QA.png)
- [07-method-comparison.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/07-method-comparison.png)
- [08-current-equipment.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/08-current-equipment.png)
- [09-historical-availability.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/09-historical-availability.png)
- [10-vkt-pipeline.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/10-vkt-pipeline.png)
- [11-options.png](../finding/assets/taipei_road_network_traffic_exposure_feasibility/11-options.png)

本次7份官方小文件合計1,731,457 bytes；下載與查詢日期不是資料觀測日期。來源／單位／權利未解事項保留。

中斷恢復：三份Notebook第一次乾淨執行請求因自動核准審查額度中斷而未執行；學生明示續跑後相同動作通過。沒有重做Pilot或再次連網。恢復時修正驗證metadata被迴圈變數誤寫的受保護檔數5為實際2245；原逐檔保護檢查未失效，獨立驗證已重新通過。

建議學生自行VSCode檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2A road network and traffic exposure feasibility assessment`。Codex未做Git寫入。

最後視覺核對已統一Pilot選樣地圖與散點圖的高／低道路密度配色；只重繪該圖及更新研究Notebook內嵌輸出，既有Pilot資料未重算。


正式manifest SHA-256：`4c83ee79e86fca03d031e56b15b9e2468e8bcd59504d140c88ec7c5433cf8a62`；110份逐檔bytes/SHA紀錄。Checkpoint=`14 / Final Student Handoff`，completed_pending_student_review，下一步STOP。
