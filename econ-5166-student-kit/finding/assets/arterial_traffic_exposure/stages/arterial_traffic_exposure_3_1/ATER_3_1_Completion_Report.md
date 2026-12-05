# ATER-3.1 — Traffic Activity Indicator Definition and Village Eligibility Assessment

更新：2026-12-05T02:41:53.948603+08:00。有限交通資料資格工程完成；技術驗證另見[獨立驗證](independent_verification.json)，待學生人工研究審查。

**已建立可供後續案例設計使用的交通資料資格層。原104里全部有單年度原生代理，但其中77里具嚴格跨年資格、102里具兩車種比較資格，只有11里能找到同範圍且沒有直接共用來源的比較同儕。104里不能全部視為可作相同研究。** 普通機車補審18站年，新增12組有向原生配對；道路20條、配對99組及原幾何範圍不變。沒有選6–8個最終案例或進入ATER-3.2。

## 1. 授權、基準Git及來源保護

只寫入本獨立暫存目錄。基準main實際提交`5d2e331bcd24c143f405aa98cdb4982062a93c70`，唯讀ls-remote核對origin/main為同一提交；未fetch/pull或Git寫入。277個基準白名單本機檔皆對上expected SHA。159個Git blob受既有core.autocrlf轉為LF，只有CRLF/LF差異；**本機seal與Git blob不能宣稱逐byte完全一致**。本輪記錄差異並使用未變更的本機原始來源，不修前輪seal／Git設定。見[preflight](git_preflight.json)。

[Protocol](ATER_3_1_Eligibility_Protocol.json)先於新資格封存；[來源pins](source_input_pins.json)及[實際欄位白名單補充](source_field_whitelist_addendum.json)固定來源、SHA、用途及允許欄位。原環境表只讀ID／區里、原MR、道路幾何長度與既有交通資格，不讀事故Outcome、事故數、傷亡、事故組成、預測或殘差。欄位原表較寬不代表本輪讀取全部欄位。Codex技術處理與驗證不替代學生、教授、全組接受。

## 2. Table A — 基準與口徑對帳

| 項目 | 原基準 | 本輪 |
| --- | --- | --- |
| 固定里／行政區／正Base6 | 456／12／218 | 456／12／218，不變 |
| 幹道／邏輯有向配對／Urban線聯集 | 20／99／56.949km | 20／99／56.949km；不增加幾何 |
| 正幾何／非微小候選里／區 | 108／104／10 | 108／104／10；原104身分不變 |
| ANY_NATIVE兩年均有／同車種兩年均有 | 65／65 | 兩定義恰同為65，不互相替代 |
| 同車種＋同窗＋方向＋共有原邊跨年 | 原65不明示此口徑 | 另核對仍65組 |
| 小型車／機車有向配對 | 95／83 | 95／95；新增12組機車資格 |
| 完整方向總流量／真實監測長度 | 合格0／NA | 合格0／NA |


原65的程式按「邏輯配對＋車種」跨年、折疊AM／PM；本輪另要求同窗與共有原始有向邊，結果仍65，但這是本資料恰巧相等。ANY_NATIVE兩年均有可以跨車種，不能代替同車種跨年。三種口徑逐版本、補前／補後分列[對帳](baseline_reconciliation_registry.csv)。原20／99／104及所有失敗歷史保留。機車補充不增加ANY_NATIVE總道路或總幾何；只是原未審車種取得有限資格。原TV-P1Yellow、TV-P1RB保持。

## 3. Table B — 原ATER-2普通機車有限補審

| 道路 | 原有機車配對 | 本輪站年 | 新增配對 | 補後配對 | 新增正幾何／>10m里 | 新增幾何範圍 |
| --- | --- | --- | --- | --- | --- | --- |
| 承德路 | 0 | 6 | 4 | 4 | 6／6 | 無 |
| 忠孝東路 | 12 | 6 | 4 | 16 | 4／4 | 無 |
| 重慶北路 | 0 | 6 | 4 | 4 | 13／11 | 無 |


只限承德EI018／001／065、忠孝東EI031／032／033、重慶北EI061／017／060，各兩年共18個唯一站年。先封存[ledger](motorcycle_supplement_source_ledger.csv)，再重用既有SHA解析與核對18份原XLSX；未重跑舊producer。72個方向×兩小時窗原生數均完整，8個已有機車來源ID重用、64個新增具名來源ID；不是72個獨立站年。一般車道直進機車與二段式等別欄分開，不相加。56個版本化路徑×窗通過有限機車mode／Node／既有restriction檢查，未重建新路徑，外部截面及現場完整通行仍未認證。

新增Urban機車配對12、年×窗48列；三版本共112列，不能當112條道路。既有忠孝東延伸已有12組機車，補入原西段4組後同道路16組，不能將同名道路重算新增幹道。承德／重慶原「0個已接受機車配對」是資格清冊計數，原未審機車活動量仍NA，絕非真實0。

## 4. 指標、方向與來源長表

[字典](traffic_activity_indicator_dictionary.csv)、[方法](traffic_activity_indicator_methodology.md)及[來源資格](updated_directional_proxy_qualification.csv)明列單位、原sheet／cell、八個15分鐘、原車道／動作／車種、日期、原始0與NA。固定07–09、17–19；不以滑動尖峰代替固定窗。普通機車直進可為二段左轉第一階段，只能稱動作事件；不等於去重車輛或旅次。

相鄰截面平均=(Qup+Qdown)/2，差=Qdown−Qup；相對絕對差只在平均>0時計算，平均0留NA。兩端調查日期及星期分別保留，異日及同日均不假定同步。端點差用於暴露資料限制，不作守恆檢定、選樣分數或剔除條件。官方PCU沿用具名讀取的部分資格，未建立跨站／年一致換算，亦不與原生輛數混合。

[行政里長表](village_segment_traffic_activity_long.csv)有2672列；最終[有向區段×年度×車種×窗](segment_year_vehicle_window_eligibility.csv)保留全部1816個組合及NA原因。1440個版本化合格原生觀測列共享來源，不能當獨立樣本。原生來源以SHA|工作表|方向|窗起點|車種識別，舊ID有別名，不以相同數字或站碼當同來源。


### 原保存數值與未調整整數車輛計數的區別

獨立Decimal核對發現114EI022 A方向機車L5:L20有14個非整數原保存值，涉及AM／PM兩個來源ID、8個版本化端點觀測及8個里內分層。原表標籤為機車／輛，但現有解析的基本表註記未直接說明這些值的調整定義；不能聲稱全是未調整人工整數車輛計數，也不能推測係數或改成PCU。見[逐來源](noninteger_native_source_review.csv)。這不是本輪18站年補審的新原始來源；只審既有已解析metadata，18站年576個補審原格本身均為整數。

事前Protocol接受「原生保存數值欄」，沒有事後新增整數閘門或改寫歷史資格。原數值層與原Q計數照留，但受影響資料加明示警告，`unadjusted_count_proxy`對這8個分層留NA。另列[排除這些未解來源的診斷](village_unadjusted_count_eligibility_sensitivity.csv)：456里Q1／Q2／Q3／Q4仍為108／80／108／106，原104仍104／77／104／102，因相關里另有其他合格來源；不能因總數未變就忽略受影響的特定比較。後續若要主張未調整原始機車數，這兩個來源不得直接使用。

另有原小數字串與浮點加總相差7e-14至2.6e-13的純表示差，獨立算術採絕對1e-9容差並逐筆保存，不改任何原值；數值容差不能解除上述計數定義未解。`source_value_caveat.py`僅補來源語意警告及診斷，沒有新增資料、路徑、車種、模型或事後門檻。

## 5. 行政里彙總與失敗規則

[局部加權表](village_traffic_activity_proxy.csv)有2580個具名分層，僅合併同里、道路版本、年度、車種、時窗、道路家族、原保留路徑8方位診斷及完全相同的有序端點日期集合。按不重複原有向邊的有效長度加權。不同端點代理覆蓋同一原邊，或不同原邊幾何重疊造成重複權重，整組保留NA；不得簡單平均、高／低值或第一筆。反向及不同幹道不直接平均，沒有單一行政里交通量綜合分數。

本資料在這個嚴格分層下**實際衝突NA為0組**；[失敗清冊](village_aggregation_failure_registry.csv)仍保留欄位與規則，驗證另外測試有衝突的人工小例，不宣稱所有跨日期／跨道路彙總可行。不同日期被拆開保留，是0組衝突的部分原因。

## 6. Table C — 456里及原104里資格

| 資格 | 456里 | 原104里 | 判準 |
| --- | --- | --- | --- |
| Q1 | 108 | 104 | At least one positive-effective native stratum; >10m warning reported separately. |
| Q2 | 80 | 77 | At least one common-edge same-vehicle/same-window/same-direction logical pair in both years with known dates. |
| Q3 | 108 | 104 | At least one same-year same-vehicle/direction AM-PM common-edge pair with unchanged endpoint dates. |
| Q4 | 106 | 102 | At least one same-year/window/direction comparable two-vehicle common-edge pair as defined above. |
| Q5 | 105 | 101 | Shares eligible directed segment/source with another village; not independent flows. |
| Q6 | 12 | 11 | Has at least one other village with compatible same corridor/direction/year/vehicle/window/exact endpoint-date regime and no direct shared endpoint/count/edge/pair. Shared-name-only allowed with flag. Not statistical independence. |
| Q7 | 28 | 27 | Original candidate or qualified partial native evidence lacking at least one Q2/Q3/Q4 specific comparison, or unresolved source/geometry evidence. Overlaps allowed; no ranking. |


分母分別固定456與104；資格可重疊、不是由高至低排序。Q1共108里包括4個微小片段；>10m仍104里，不擴張原案例池。Q2是指定觀測跨年，不代表年度整體成長；Q3不等於全天；Q4不是全車種比例。Q6僅在已固定範圍內有比較同儕，不代表統計獨立。Q7是資料限制案例資格，不是原數為假或所有用途都不可行。完整身分見[456清冊](village_traffic_eligibility_456.csv)與[原104](village_traffic_eligibility_original_104.csv)。

全456兩兩配對103740列：A 5230、B 299、C 249、D 97962；[逐對依賴](village_pair_source_dependency.csv)有共用端點／原生ID／Way邊／道路名／工作簿／日期及窗。原90/104是共享同一Urban區段；本輪Q5加入共享原數／端點／原邊，為101/104，**不能把定義增加說成原90有誤或新觀測增加**。同區不代表共享、不同區也不代表獨立。整體A只代表未見直接共享；Q6還須同年、車種、方向、時窗及完全相同日期範圍。不能用來源共享比例推算有效樣本數。

## 7. Table D — 幾何長度敏感度

| 門檻 | 456里合格數 | 原104里 | 行政區 |
| --- | --- | --- | --- |
| >10m | 104 | 104 | 10 |
| >=50m | 103 | 103 | 10 |
| >=100m | 102 | 102 | 10 |
| >=200m | 95 | 95 | 10 |


各車種／年／窗及跨年共同邊另外列[敏感度](village_length_threshold_sensitivity.csv)與[比較涵蓋](village_comparison_coverage_by_scope.csv)。這些門檻是描述性警示，不挑能得到最多或最少候選的門檻。原始有向邊長度和、線聯集、effective、inclusive與精確共界分列。原界不修補；PBF與SHP測量不同，分母0為NA，比例>100%保留警示，Urban最終採用分母NA。任何幾何比例均不是實測道路交通量覆蓋率。

Base6／Expanded8／Urban的ANY_NATIVE >10m里數仍為25／104／104；小型車及機車另列[道路定義比較](road_definition_eligibility_comparison.csv)。原六類及MR不改；不因Expanded較多就替換原研究定義。沒有合格資料的里，其有限資格計數為0，但真實交通量、監測道路長度與全年覆蓋仍未知。

## 8. Table E — 行政區與既有七核心

| 行政區 | 固定里 | 原104 | Q1 | Q2 | Q4 | Q6 |
| --- | --- | --- | --- | --- | --- | --- |
| 中山區 | 42 | 18 | 18 | 12 | 18 | 6 |
| 中正區 | 31 | 5 | 5 | 3 | 4 | 0 |
| 信義區 | 41 | 11 | 11 | 7 | 11 | 0 |
| 內湖區 | 39 | 0 | 0 | 0 | 0 | 0 |
| 北投區 | 42 | 2 | 2 | 0 | 2 | 0 |
| 南港區 | 20 | 5 | 6 | 0 | 6 | 0 |
| 士林區 | 51 | 3 | 3 | 0 | 3 | 0 |
| 大同區 | 25 | 14 | 16 | 15 | 16 | 0 |
| 大安區 | 53 | 32 | 32 | 29 | 32 | 3 |
| 文山區 | 43 | 0 | 0 | 0 | 0 | 0 |
| 松山區 | 33 | 11 | 12 | 11 | 11 | 3 |
| 萬華區 | 36 | 3 | 3 | 3 | 3 | 0 |


| 核心走廊 | >10m里 | 核心內Q2 | 核心內Q3 | 核心內Q4 |
| --- | --- | --- | --- | --- |
| 信義計畫區附近 | 7 | 1 | 7 | 7 |
| 東區商圈走廊候選 | 21 | 21 | 21 | 21 |
| 南京東路金融商辦走廊候選 | 14 | 14 | 14 | 14 |
| 民生敦化北商辦走廊候選 | 4 | 1 | 4 | 0 |
| 中山松江商辦走廊候選 | 9 | 4 | 9 | 9 |
| 臺北車站西區都市核心走廊候選 | 4 | 2 | 4 | 3 |
| 大安文教住宅走廊候選 | 11 | 11 | 11 | 11 |


七核心沿原具名走廊及兩端站碼集合，不另畫商圈多邊形或用同區其他里替代。核心可重疊，不能加總。核心內Q2／3／4只用核心錨點配對；global Q計數另存，不能把核心外資格當核心內證據。[核心清冊](central_area_eligibility_summary.csv)保留站點與來源定義。大安、中山、松山等有多種資格，內湖、文山在本固定Pilot沒有合格代理；這是資料配置限制，不是該區真實無流量。部分南港、士林、北投只具單年度，需避免包裝為跨年研究。

## 9. Table F — 指標研究用途建議

| 指標 | 建議 | 適用及限制 |
| --- | --- | --- |
| 一般車道直進小型車／普通機車 | 保留 | 指定日期、原方向、原車種、固定兩小時動作事件 |
| 端點平均與差異 | 有限代理／診斷 | 具名來源、異日保留；不是全路段實測量或守恆 |
| 同年AM／PM、同車種跨年 | 逐列資格後使用 | 方向、原邊、窗及日期範圍一致；不叫全年趨勢 |
| 小型車與機車比較 | 同來源上下文下有限描述 | 不自動具備所有車種比例分母 |
| 局部行政里長度加權值 | 嚴格分層保留 | 不跨道路／日期／反向，不產生單一綜合分數 |
| 官方PCU | 來源限定讀取 | 缺一致換算資格；不能與輛數混合 |
| 完整截面、獨立旅次、AADT／VKT／全年暴露／事故率 | 不建立 | 現有觀測與口徑不支持 |

## 10. Table G — ATER-3.2研究準備程度

| 問題 | 判斷 |
| --- | --- |
| 是否已有足夠資料資格層？ | 有；固定456及原104皆具可追溯來源／比較／幾何／依賴層，但不是104里同等可比。 |
| 哪些可進入後續設計？ | 已核對的具名原生直進、固定窗端點及嚴格局部加權；以Q2／Q3／Q4及來源依賴配合具體問題。 |
| 哪些不宜？ | 完整全車種截面、唯一車輛、全年暴露、事故率；PCU一致性及未解方向不得升格。 |
| 是否要擴站？ | 本輪不建議為增加里數再擴張；先接受原生指標、異日與共享來源的研究意義。 |
| 來源共享如何處理？ | 先設計共用走廊內部案例或來源不直接共用的具體範圍；不得當獨立流量樣本。 |
| 原104哪些只能敘事？ | 27里Q7、有些可作單年度／限制敘事；其餘也須按研究問題查Q2／Q4，不能把Q7當全面不合格。 |
| 是否建議進入ATER-3.2？ | 值得提交有限案例設計審查，須學生另授權；本輪不讀事故或殘差、不比較RD/MR/JF結果、不選6–8里。 |

## 11. 圖表、重現、驗證及增量封存提案

已保存11張離線圖，[索引](figure_registry.csv)包括資格總覽、車種年度／AMPM、長度敏感度、行政區、兩車種、跨年、共享矩陣及Base6／Urban。灰色明示資料未知／有限Pilot無資格，不畫成真實交通量0；地圖標註交工處來源及©OpenStreetMap contributors／ODbL。

![資料資格](figures/01_eligibility_overview.png)

![來源依賴](figures/09_source_dependency_matrix.png)

程式順序：code/control.py（僅首次封存）→prepare_sources.py→qualify_segments.py→village_assessment.py→summarize_eligibility.py→make_figures.py→deliver_review.py→finish_presentation.py→source_value_caveat.py→final_documentation.py→execute_notebook.py final→verify_review.py→publication_plan.py→seal_package.py。既有完成檔拒絕覆寫，請在相同兄弟來源結構的獨立副本重建；不可呼叫前輪producer。來源18工作簿、既有原邊／Way／Node及restriction皆只讀；非交通環境表以欄位白名單讀取。No Outcome保護與有限原始核對範圍詳見獨立驗證，不能把驗證PASS當地面真值或正式研究接受。

[Review Notebook](ATER3_1_Review.ipynb)以乾淨kernel只讀本包保存CSV及圖，不觸發來源、GIS或研究重算。README及output_schema_registry.json記錄資料形狀、NA和欄位；原始日期、原值及微小片段均保留。工程修訂在[log](processing_attempt_log.json)，包括比較長度欄名明示全模式union；沒有調整門檻或因結果替換案例。

本輪只提出[增量白名單](proposed_git_archive_allowlist.csv)、[逐檔發布審查](incremental_publication_review.csv)及[學生操作指南](git_manual_execution_guide.md)，沒有複製到正式目錄。原始XLSX、GIS、來源格、runtime及未審證據不建議直接上傳。既有官方使用宣告、照片／第三方例外與OSM ODbL義務仍適用；本輪無新增授權認證。學生審查後另存正式副本並手動Stage／Commit／Push；不為配合Git改封存程式。

**本輪完成即停止。沒有新增道路／站點／下載、事故Outcome／殘差／模型、事故配對、MC／Bootstrap、AADT、VKT或全年暴露；未修改原資料、封存成果、PROJECT、AGENTS、ignore或Git。正式87%，P21STOP保持。等待人工研究審查及另行ATER-3.2授權。**

Notebook首次在sandbox建立標準安全connection檔遇WinError5，其後經自動審查核准以原DSSI本機kernel完成；未停用安全檢查、改ACL、套件或原kernel設定。首次完成的XML核對證據保留，最終驗證補上原小數來源語意及浮點表示差檢查。

最終追加的獨立範圍核對另見[evidence/independent_mode_peer_verification.json](evidence/independent_mode_peer_verification.json)：569項原機車路徑邊檢查、40項相關轉向檢查及40個Q6同範圍同儕比較均PASS。這些是有限原邊與可取得tags／relations，不認證現場完整計數截面。重現末段另依序執行code/final_scope_audit.py、code/closeout.py再封存；初版封存提案歷史只作草稿紀錄，最終逐檔容量以白名單及output_manifest為準。
