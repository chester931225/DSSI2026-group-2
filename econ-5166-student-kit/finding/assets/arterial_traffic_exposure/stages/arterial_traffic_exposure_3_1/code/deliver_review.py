"""Documentation and saved-output notebook, with no original producer execution."""
from control import *
from qualify_segments import j,yes
import collections,csv,nbformat

def write(name,text):
 p=OUT/name
 with p.open('x',encoding='utf-8') as f:f.write(text)
def markdown(rr,cols):
 return '| '+' | '.join(cols)+' |\n| '+' | '.join('---' for _ in cols)+' |\n'+'\n'.join('| '+' | '.join(str(r.get(k,'')) for k in cols)+' |' for r in rr)+'\n'
def main():
 assert not (OUT/'ATER_3_1_Completion_Report.md').exists()
 counts=rows(OUT/'eligibility_count_summary.csv');master=rows(OUT/'village_traffic_eligibility_456.csv');qcount={(r['universe'],r['Q_type']):r['qualified_villages'] for r in counts}
 protocols=load(OUT/'ATER_3_1_Eligibility_Protocol.json');obs=rows(OUT/'evidence/eligible_segment_observations.csv');supp=rows(OUT/'motorcycle_supplement_before_after.csv')
 dictionary=[]
 for key,formula,unit,scope,decision,limits in [
  ('native_directional_count','Sum exactly8 distinct non-overlapping original15-minute cells','native source vehicle/action events per2h','SHA/sheet/approach/general-lane/straight/vehicle/date/window','KEEP','Source-specific event counts; not unique trips or complete inlet'),
  ('endpoint_average_proxy','(upstream_count+downstream_count)/2','native events per2h','Same inherited road direction and accepted retained original path','KEEP_AS_LOCAL_PROXY','Different dates possible; not measured full-segment flow'),
  ('endpoint_difference','downstream_count-upstream_count','native events per2h','Same compatible source pair','KEEP_AS_DIAGNOSTIC','Not net production, conservation error or traffic truth'),
  ('relative_endpoint_difference','abs(down-up)/((up+down)/2), mean>0 only','ratio','Same two endpoints; mean0=>NA','KEEP_AS_DIAGNOSTIC','Do not remove outliers or select favorable pairs using this value'),
  ('village_stratum_proxy','Sum(unique original directed-edge effective_length*source-pair proxy)/sum(unique edge lengths)','native events per2h, length weighted','Village/version/year/vehicle/window/corridor/direction/exact ordered endpoint dates','KEEP_WITH_SCOPED_GROUPS','Multiple endpoint claims per edge or coincident distinct edges=>whole groupNA; no village global scalar'),
  ('geometry_proxy_coverage','Nonduplicated effective proxy-line union / matching road effective denominator','ratio','Base6 or Expanded8 only, year/mode/window explicit','GEOMETRY_DIAGNOSTIC','PBF/SHP differ; >100% flag; zero denominatorNA; not monitored coverage'),
  ('Urban_final_coverage','NA','NA','Final adopted Urban denominator remains unresolved','DO_NOT_CREATE','Do not substitute accepted primary/secondary core candidate length'),
  ('official_PCU','Read existing named published PCU separately; no new conversion','official PCU/hour or published window','Prior source-specific display evidence only','PARTIAL_READOUT_ONLY','No same-coefficient cross-site/year qualification; no vehicle/PCU mixing'),
  ('motorcycle_two_stage','Separate source label; never add to ordinary straight counts','source event','Existing original two-stage evidence','SEPARATE','Straight event may be first leg of later two-stage turn; no unique-trip interpretation'),
  ('vehicle_share','NA: no complete mutually exclusive all-vehicle denominator','NA','None','DO_NOT_CREATE','Two native vehicles do not form all traffic composition'),
  ('annual_exposure_AADT_VKT_accident_rate','Not estimated','NA','None','DO_NOT_CREATE','Specified-day peaks do not identify daily/yearly traffic, exposure or accident risk')]:
  dictionary.append({'indicator':key,'formula_or_definition':formula,'unit':unit,'qualified_scope':scope,'recommendation':decision,'limitations_and_NA':limits})
 table('traffic_activity_indicator_dictionary.csv',dictionary)
 issues=[
  ('SOURCE_CUTLINE','UNRESOLVED','No full inlet/outlet counting line, all-lane completeness or unique trip assurance','Keep named native action layer; no full-flow or rate claims'),
  ('DATES','PARTIAL','Endpoint dates and calendar weekdays known; same labels do not prove simultaneous surveys','Carry both date sets; compare finite observations only'),
  ('MOTORCYCLE','PARTIAL','Original straight motorcycle action can be first stage of subsequent two-stage left turn','Do not add separate two-stage or interpret as unique trips'),
  ('MODE_TOPOLOGY','PARTIAL','Retained-path motorcycle tags/nodes/available restrictions reviewed; outside counting line and complete field legality unverified','No new routing or old failed-path repair'),
  ('SHARED_SOURCE','CONFIRMED','Many villages share exact counts/endpoints/original edges; same corridor alone also limits design','Use dependency registry; no inferred effective sample size'),
  ('AGGREGATION','CONDITIONAL_RULE','Only exact date/corridor/direction/year/mode/window strata; conflicting source assignments must beNA','No single per-village comprehensive score'),
  ('GEOMETRY','PARTIAL','PBF proxy and SHP denominator differ; micro-overlaps/boundaries retained','Separate effective/inclusive/shared; no repair or clipping coverage to100%'),
  ('URBAN_DENOMINATOR','UNRESOLVED','Trunk and links not automatically qualified; final Urban denominatorNA','Do not infer final coverage from surface-core candidate'),
  ('PCU','PARTIAL','Published source-specific PCU readout does not establish comparable source conversion','No custom coefficients or cross-year conversion'),
  ('REPRESENTATIVENESS','UNRESOLVED','Purposeful finite stations/dates, shared streets and missing neighborhoods','No citywide representativeness, annual trend or causal interpretation'),
  ('GIT_LINE_ENDINGS','CONFIRMED','Prior baseline277 local files match;159 committed blobs CRLF-to-LF only due core.autocrlf','Record distinction; preserve old seals, no Git/config repair'),
  ('NO_FINAL_CASES','PENDING_STUDENT','Q categories overlap;104 original candidates not all suitable for every comparison','Await human acceptance and separate ATER3.2 authorization')]
 table('unresolved_issue_registry.csv',[{'issue_id':i,'status':s,'evidence_or_constraint':e,'handling':h,'resolved_by_more_complex_model':False} for i,s,e,h in issues])
 write('traffic_activity_indicator_methodology.md',f'''# ATER-3.1交通活動指標方法

建立：{NOW}。Author：Codex（技術整理，待學生人工審查）。所有指標以已封存Protocol為準，不因結果調整。

資料單位是原始SHA／工作表／方向／車道／動作／車種／日期／固定窗。AM07–09與PM17–19各必須有八個不重疊15分鐘原格。原空白、錯誤及未審保持NA；明示0保留。AM不代表原研究06–09完整晨峰。普通機車直進是動作事件，可能為後續二段左轉的第一階段，二段式、慢車、調撥、公車及匝道另層不相加。

端點代理為(Qup+Qdown)/2，差為Qdown−Qup，相對差為abs(Qdown−Qup)/mean，mean=0時NA。原日曆星期及印刷衝突另列；異日觀測不是同步流量，即使同日也未證同步。沒有完整出口流量，所以不強制守恆或補支路0。

只攜入既有99組邏輯有向配對的227個版本化區段、完整原邊與方向。原配對ID沿用；canonical source ID加工作表以避免只按站碼或數值連接。舊ID別名另存；相同來源值重用，來源衝突不取第一筆。普通機車限原9站18站年，原通行與可取得限制重新核對，不由小型車資格自動升格。

跨年Q2要求同一車種、方向、相同AM或PM、邏輯配對及共有原始有向邊；兩年日期皆保留。原65口徑折疊時窗，本輪嚴格口徑另外重建。AM／PM比較Q3另要求同年同車種方向及各端點日期不變。車種比較Q4另要求每端相同工作簿／日期／方向及一般直進層、相容通行原邊；不是所有車種組成。比較清冊有所有缺資料列，UNASSESSED不是0或反證。

行政里長表保持所有具名來源，核心單位是village×segment×direction×year×vehicle×window。加權只在同里、版本、年份、車種、窗、道路家族、8方位診斷及完全相同的有序兩端日期集合內，依不重複原始有向邊有效長度計算。8方位只是原保留路徑起訖方位的固定45度區間，原approach仍保留，不能當精確計數線。反向、跨路名或跨日期不硬合併。重複相同來源配對折疊並保留lineage；不同端點對同原邊重疊、即使流量相同，也使整組NA。不同原邊幾何共線超過1e-7m的數值容差，也不建立加權值。沒有建立單一行政里總交通量。

EPSG3826沿用原固定456界，不修孔洞、重疊、網格或吸附。inclusive為交集線；effective扣精確共界線；共界另列。原始有向邊長度和與非重複線幾何聯集分列。幾何覆蓋只對相同Base6／Expanded8的SHP分母計算；原PBF與SHP差異保留，超100%不截斷、分母0留NA，Urban最終分母留NA。比較長度在village_comparison_coverage_by_scope.csv按車種／年／窗保存；geometry registry的ANY比較欄明示跨所有模式與窗，不可誤當每一列的專屬資格。

所有456里與原104集合均保留。>10、>=50、>=100、>=200m只作幾何敏感度，沒有據此選最終案例。Q1–Q7依Protocol可重疊。Q5與依賴C包含共用實際原數、站點+方向、原邊或邏輯配對；原90/104只計共享區段，不與新定義101/104直接等同。Q6須另外有同版本／年／車種／窗／路名／方向／有序端點日期範圍的比較同儕，該範圍內未見直接共用；仍不是統計獨立。

全456兩兩配對103,740列：D資料不足，C直接共享，B只有共同道路名，A未見上述共享。A不等於可比或獨立；共用工作簿、日期與時窗另記。Q6範圍可比與整體依賴分類是不同判斷，不能任取兩個A類里直接比較。完整來源ID及原始邊證據供人工回查，不由共享比例推算有效樣本數。

資料範圍足以設計有限局部描述與資料限制案例。全年暴露、AADT、VKT、完整方向量、事故率、交通風險、模型殘差或因果均不在本輪。正式87%，P21STOP。
''')
 a=[{'項目':'固定里／行政區／正Base6','原基準':'456／12／218','本輪':'456／12／218，不變'},
    {'項目':'幹道／邏輯有向配對／Urban線聯集','原基準':'20／99／56.949km','本輪':'20／99／56.949km；不增加幾何'},
    {'項目':'正幾何／非微小候選里／區','原基準':'108／104／10','本輪':'108／104／10；原104身分不變'},
    {'項目':'ANY_NATIVE兩年均有／同車種兩年均有','原基準':'65／65','本輪':'兩定義恰同為65，不互相替代'},
    {'項目':'同車種＋同窗＋方向＋共有原邊跨年','原基準':'原65不明示此口徑','本輪':'另核對仍65組'},
    {'項目':'小型車／機車有向配對','原基準':'95／83','本輪':'95／95；新增12組機車資格'},
    {'項目':'完整方向總流量／真實監測長度','原基準':'合格0／NA','本輪':'合格0／NA'}]
 b=[]
 for corr in protocols['supplement']['corridors']:
  rr={r['phase']:r for r in supp if r['road_family']==corr};b.append({'道路':corr,'原有機車配對':rr['BEFORE']['qualified_logical_pairs'],'本輪站年':6,'新增配對':rr['ADDED']['qualified_logical_pairs'],'補後配對':rr['AFTER']['qualified_logical_pairs'],'新增正幾何／>10m里':rr['ADDED']['positive_villages']+'／'+rr['ADDED']['nonmicro_gt10_villages'],'新增幾何範圍':'無'})
 c=[{'資格':q,'456里':qcount['ALL456',q],'原104里':qcount['ORIGINAL104',q],'判準':protocols['eligibility_types'][q]} for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']]
 sens=[r for r in rows(OUT/'village_length_threshold_sensitivity.csv') if r['version']=='Urban_surface_candidate' and r['metric']=='ANY_NATIVE'];d=[{'門檻':r['operator']+r['threshold_m']+'m','456里合格數':r['villages_456'],'原104里':r['original_104'],'行政區':r['districts']} for r in sens]
 dd=rows(OUT/'district_eligibility_summary.csv');e=[{'行政區':r['district_name'],'固定里':r['all_fixed_villages'],'原104':r['original_104'],'Q1':r['Q1'],'Q2':r['Q2'],'Q4':r['Q4'],'Q6':r['Q6']} for r in dd]
 cc=rows(OUT/'central_area_eligibility_summary.csv');ec=[{'核心走廊':r['core_name'],'>10m里':r['nonmicro_villages'],'核心內Q2':r['Q2_within_core_villages'],'核心內Q3':r['Q3_within_core_villages'],'核心內Q4':r['Q4_within_core_villages']} for r in cc]
 pairs=rows(OUT/'village_pair_source_dependency.csv');pc=collections.Counter(r['dependency_type'] for r in pairs)
 report=f'''# ATER-3.1 — Traffic Activity Indicator Definition and Village Eligibility Assessment

更新：{NOW}。有限交通資料資格工程完成；技術驗證另見[獨立驗證](independent_verification.json)，待學生人工研究審查。

**已建立可供後續案例設計使用的交通資料資格層。原104里全部有單年度原生代理，但其中77里具嚴格跨年資格、102里具兩車種比較資格，只有11里能找到同範圍且沒有直接共用來源的比較同儕。104里不能全部視為可作相同研究。** 普通機車補審18站年，新增12組有向原生配對；道路20條、配對99組及原幾何範圍不變。沒有選6–8個最終案例或進入ATER-3.2。

## 1. 授權、基準Git及來源保護

只寫入本獨立暫存目錄。基準main實際提交`5d2e331bcd24c143f405aa98cdb4982062a93c70`，唯讀ls-remote核對origin/main為同一提交；未fetch/pull或Git寫入。277個基準白名單本機檔皆對上expected SHA。159個Git blob受既有core.autocrlf轉為LF，只有CRLF/LF差異；**本機seal與Git blob不能宣稱逐byte完全一致**。本輪記錄差異並使用未變更的本機原始來源，不修前輪seal／Git設定。見[preflight](git_preflight.json)。

[Protocol](ATER_3_1_Eligibility_Protocol.json)先於新資格封存；[來源pins](source_input_pins.json)及[實際欄位白名單補充](source_field_whitelist_addendum.json)固定來源、SHA、用途及允許欄位。原環境表只讀ID／區里、原MR、道路幾何長度與既有交通資格，不讀事故Outcome、事故數、傷亡、事故組成、預測或殘差。欄位原表較寬不代表本輪讀取全部欄位。Codex技術處理與驗證不替代學生、教授、全組接受。

## 2. Table A — 基準與口徑對帳

{markdown(a,['項目','原基準','本輪'])}

原65的程式按「邏輯配對＋車種」跨年、折疊AM／PM；本輪另要求同窗與共有原始有向邊，結果仍65，但這是本資料恰巧相等。ANY_NATIVE兩年均有可以跨車種，不能代替同車種跨年。三種口徑逐版本、補前／補後分列[對帳](baseline_reconciliation_registry.csv)。原20／99／104及所有失敗歷史保留。機車補充不增加ANY_NATIVE總道路或總幾何；只是原未審車種取得有限資格。原TV-P1Yellow、TV-P1RB保持。

## 3. Table B — 原ATER-2普通機車有限補審

{markdown(b,['道路','原有機車配對','本輪站年','新增配對','補後配對','新增正幾何／>10m里','新增幾何範圍'])}

只限承德EI018／001／065、忠孝東EI031／032／033、重慶北EI061／017／060，各兩年共18個唯一站年。先封存[ledger](motorcycle_supplement_source_ledger.csv)，再重用既有SHA解析與核對18份原XLSX；未重跑舊producer。72個方向×兩小時窗原生數均完整，8個已有機車來源ID重用、64個新增具名來源ID；不是72個獨立站年。一般車道直進機車與二段式等別欄分開，不相加。56個版本化路徑×窗通過有限機車mode／Node／既有restriction檢查，未重建新路徑，外部截面及現場完整通行仍未認證。

新增Urban機車配對12、年×窗48列；三版本共112列，不能當112條道路。既有忠孝東延伸已有12組機車，補入原西段4組後同道路16組，不能將同名道路重算新增幹道。承德／重慶原「0個已接受機車配對」是資格清冊計數，原未審機車活動量仍NA，絕非真實0。

## 4. 指標、方向與來源長表

[字典](traffic_activity_indicator_dictionary.csv)、[方法](traffic_activity_indicator_methodology.md)及[來源資格](updated_directional_proxy_qualification.csv)明列單位、原sheet／cell、八個15分鐘、原車道／動作／車種、日期、原始0與NA。固定07–09、17–19；不以滑動尖峰代替固定窗。普通機車直進可為二段左轉第一階段，只能稱動作事件；不等於去重車輛或旅次。

相鄰截面平均=(Qup+Qdown)/2，差=Qdown−Qup；相對絕對差只在平均>0時計算，平均0留NA。兩端調查日期及星期分別保留，異日及同日均不假定同步。端點差用於暴露資料限制，不作守恆檢定、選樣分數或剔除條件。官方PCU沿用具名讀取的部分資格，未建立跨站／年一致換算，亦不與原生輛數混合。

[行政里長表](village_segment_traffic_activity_long.csv)有2672列；最終[有向區段×年度×車種×窗](segment_year_vehicle_window_eligibility.csv)保留全部1816個組合及NA原因。1440個版本化合格原生觀測列共享來源，不能當獨立樣本。原生來源以SHA|工作表|方向|窗起點|車種識別，舊ID有別名，不以相同數字或站碼當同來源。

## 5. 行政里彙總與失敗規則

[局部加權表](village_traffic_activity_proxy.csv)有2580個具名分層，僅合併同里、道路版本、年度、車種、時窗、道路家族、原保留路徑8方位診斷及完全相同的有序端點日期集合。按不重複原有向邊的有效長度加權。不同端點代理覆蓋同一原邊，或不同原邊幾何重疊造成重複權重，整組保留NA；不得簡單平均、高／低值或第一筆。反向及不同幹道不直接平均，沒有單一行政里交通量綜合分數。

本資料在這個嚴格分層下**實際衝突NA為0組**；[失敗清冊](village_aggregation_failure_registry.csv)仍保留欄位與規則，驗證另外測試有衝突的人工小例，不宣稱所有跨日期／跨道路彙總可行。不同日期被拆開保留，是0組衝突的部分原因。

## 6. Table C — 456里及原104里資格

{markdown(c,['資格','456里','原104里','判準'])}

分母分別固定456與104；資格可重疊、不是由高至低排序。Q1共108里包括4個微小片段；>10m仍104里，不擴張原案例池。Q2是指定觀測跨年，不代表年度整體成長；Q3不等於全天；Q4不是全車種比例。Q6僅在已固定範圍內有比較同儕，不代表統計獨立。Q7是資料限制案例資格，不是原數為假或所有用途都不可行。完整身分見[456清冊](village_traffic_eligibility_456.csv)與[原104](village_traffic_eligibility_original_104.csv)。

全456兩兩配對103740列：A {pc['A']}、B {pc['B']}、C {pc['C']}、D {pc['D']}；[逐對依賴](village_pair_source_dependency.csv)有共用端點／原生ID／Way邊／道路名／工作簿／日期及窗。原90/104是共享同一Urban區段；本輪Q5加入共享原數／端點／原邊，為101/104，**不能把定義增加說成原90有誤或新觀測增加**。同區不代表共享、不同區也不代表獨立。整體A只代表未見直接共享；Q6還須同年、車種、方向、時窗及完全相同日期範圍。不能用來源共享比例推算有效樣本數。

## 7. Table D — 幾何長度敏感度

{markdown(d,['門檻','456里合格數','原104里','行政區'])}

各車種／年／窗及跨年共同邊另外列[敏感度](village_length_threshold_sensitivity.csv)與[比較涵蓋](village_comparison_coverage_by_scope.csv)。這些門檻是描述性警示，不挑能得到最多或最少候選的門檻。原始有向邊長度和、線聯集、effective、inclusive與精確共界分列。原界不修補；PBF與SHP測量不同，分母0為NA，比例>100%保留警示，Urban最終採用分母NA。任何幾何比例均不是實測道路交通量覆蓋率。

Base6／Expanded8／Urban的ANY_NATIVE >10m里數仍為25／104／104；小型車及機車另列[道路定義比較](road_definition_eligibility_comparison.csv)。原六類及MR不改；不因Expanded較多就替換原研究定義。沒有合格資料的里，其有限資格計數為0，但真實交通量、監測道路長度與全年覆蓋仍未知。

## 8. Table E — 行政區與既有七核心

{markdown(e,['行政區','固定里','原104','Q1','Q2','Q4','Q6'])}

{markdown(ec,['核心走廊','>10m里','核心內Q2','核心內Q3','核心內Q4'])}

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

程式順序：code/control.py（僅首次封存）→prepare_sources.py→qualify_segments.py→village_assessment.py→summarize_eligibility.py→make_figures.py→deliver_review.py→execute_notebook.py→verify_review.py→publication_plan.py→seal_package.py。既有完成檔拒絕覆寫，請在相同兄弟來源結構的獨立副本重建；不可呼叫前輪producer。來源18工作簿、既有原邊／Way／Node及restriction皆只讀；非交通環境表以欄位白名單讀取。No Outcome保護與有限原始核對範圍詳見獨立驗證，不能把驗證PASS當地面真值或正式研究接受。

[Review Notebook](ATER3_1_Review.ipynb)以乾淨kernel只讀本包保存CSV及圖，不觸發來源、GIS或研究重算。README及output_schema_registry.json記錄資料形狀、NA和欄位；原始日期、原值及微小片段均保留。工程修訂在[log](processing_attempt_log.json)，包括比較長度欄名明示全模式union；沒有調整門檻或因結果替換案例。

本輪只提出[增量白名單](proposed_git_archive_allowlist.csv)、[逐檔發布審查](incremental_publication_review.csv)及[學生操作指南](git_manual_execution_guide.md)，沒有複製到正式目錄。原始XLSX、GIS、來源格、runtime及未審證據不建議直接上傳。既有官方使用宣告、照片／第三方例外與OSM ODbL義務仍適用；本輪無新增授權認證。學生審查後另存正式副本並手動Stage／Commit／Push；不為配合Git改封存程式。

**本輪完成即停止。沒有新增道路／站點／下載、事故Outcome／殘差／模型、事故配對、MC／Bootstrap、AADT、VKT或全年暴露；未修改原資料、封存成果、PROJECT、AGENTS、ignore或Git。正式87%，P21STOP保持。等待人工研究審查及另行ATER-3.2授權。**
'''
 write('ATER_3_1_Completion_Report.md',report)
 write('README.md',f'''# ATER-3.1交通活動指標與行政里資格

Author：Codex（技術協助，待學生人工研究審查）\nCreatedAt：{NOW}\nLastModifiedAt：{NOW}

目的：Outcome-blind資料資格層，不選最終案例。先讀[完成報告](ATER_3_1_Completion_Report.md)與[方法](traffic_activity_indicator_methodology.md)。

輸入：77個原有本機來源pins及helper欄位補充；18份原9站×2年XLSX有限核對。所有原始來源仍位於原兄弟目錄，沒有搬移、修改或新增下載。

輸出：固定456及原104資格、Q1–Q7、原生來源／區段×年×車種×窗、局部加權、兩兩依賴、11圖、Notebook及驗證。CSV為UTF-8 BOM，JSON欄為JSON字串；未知純量空白，不能fillna(0)。0只可為原明示0或有限資格／幾何計數。

- [456主清冊](village_traffic_eligibility_456.csv)、[原104](village_traffic_eligibility_original_104.csv)。
- [來源長表](village_segment_traffic_activity_long.csv)、[嚴格局部加權](village_traffic_activity_proxy.csv)，不是單一里交通量。
- [跨年](cross_year_comparability_registry.csv)、[AMPM](am_pm_comparability_registry.csv)、[車種](vehicle_comparability_registry.csv)。
- [依賴](village_pair_source_dependency.csv)覆蓋全103740個不排序配對；A不等於獨立。
- [幾何](village_geometry_coverage_registry.csv)及[分範圍共邊](village_comparison_coverage_by_scope.csv)不同口徑不能互換。
- code/依完成報告順序重現；在獨立副本執行，勿覆寫此包或執行舊producer。原始sources由相對路徑與SHA恢復；本輪沒有為Git任意改來源程式。
- [Notebook](ATER3_1_Review.ipynb)只讀保存結果，包含資料描述、前10列、摘要與實際圖。
- [增量提案](proposed_git_archive_allowlist.csv)不是發布許可；runtime及evidence原生來源不直接上傳。

87%，P21STOP。未選最終案例，等待學生審查及另行ATER-3.2授權。
''')
 schemas=[]
 for p in sorted(OUT.glob('*.csv')):
  with p.open(encoding='utf-8-sig',newline='') as f:r=csv.reader(f);fields=next(r);n=sum(1 for _ in r)
  schemas.append({'file':p.name,'rows':n,'columns':fields,'encoding':'UTF-8 BOM','unknown_scalar':'empty => NA, never fill0','JSON_columns':'Lists/dicts are JSON strings; do not split on commas','role':'Traffic-only derived qualification/provenance; original scope remains'})
 save('output_schema_registry.json',{'created':NOW,'tables':schemas,'identifier_policy':'village IDs text; district_id CPTVID first5 operational; canonical source fullSHA/sheet/approach/start/mode','units_dictionary':'traffic_activity_indicator_dictionary.csv'})
 n=nbformat.v4.new_notebook();n.metadata={'kernelspec':{'display_name':'DSSI urban crash research Python','language':'python','name':'dssi-urban-crash'}}
 n.cells=[nbformat.v4.new_markdown_cell(f'''# ATER-3.1保存結果審閱

Author：Codex（技術整理）\nCreatedAt／LastModifiedAt：{NOW}

## Purpose／Source／Unit／Process／Quality／Limitations

固定456里、原104、既有99有向配對。輸入為本包已保存CSV及圖片，來源pins／Protocol另存。單位為具名原生直進動作、指定日兩小時；空白NA、明示0保留。處理順序與原始資料依賴見README及code/；這份Notebook不執行來源解析、GIS、事故或模型。資料字典、清理與JSON欄規格見output_schema_registry.json。執行後實際保存摘要、前10列及圖，不嵌入大型原生長表或原始照片。87%，P21STOP。'''),
 nbformat.v4.new_code_cell("from pathlib import Path\nimport json,pandas as pd\nfrom IPython.display import display,Image\nbase=Path.cwd()\nprotocol=json.loads((base/'ATER_3_1_Eligibility_Protocol.json').read_text(encoding='utf-8'))\nassert protocol['outcome_blind'] and protocol['formal_progress']==87 and protocol['P21']=='STOP'\nmaster=pd.read_csv(base/'village_traffic_eligibility_456.csv',dtype={'village_id':str,'district_id':str})\nassert len(master)==456 and master.village_id.nunique()==456 and master.original_104.sum()==104\nprint({'villages':len(master),'districts':master.district_id.nunique(),'original104':int(master.original_104.sum()),'Outcome_read':False})"),
 nbformat.v4.new_markdown_cell('## 資料描述、前10列及缺失\n僅顯示必要環境與交通資格欄；缺失不補0。'),
 nbformat.v4.new_code_cell("display(master[['village_id','district_id','district_name','village_name','original_MR','original_104','updated_positive_geometry_m','Q1','Q2','Q3','Q4','Q5','Q6','Q7']].head(10))\ndisplay(master[['original_MR','updated_positive_geometry_m']].describe())\ndisplay(master[['actual_monitored_length_m','annual_exposure']].isna().sum().to_frame('NA_count'))"),
 nbformat.v4.new_markdown_cell('## 基準／車種補充／Q資格／長度敏感度'),
 nbformat.v4.new_code_cell("for name in ['baseline_reconciliation_registry.csv','motorcycle_supplement_before_after.csv','eligibility_count_summary.csv']:\n    d=pd.read_csv(base/name)\n    if 'qualified_village_ids' in d:d=d.drop(columns=['qualified_village_ids'])\n    display(d)\ns=pd.read_csv(base/'village_length_threshold_sensitivity.csv')\ndisplay(s[(s.version=='Urban_surface_candidate')&(s.metric=='ANY_NATIVE')])"),
 nbformat.v4.new_markdown_cell('## 原生局部彙總讀回／來源依賴\n不用獨立性假設；不同scope不加總。'),
 nbformat.v4.new_code_cell("a=pd.read_csv(base/'village_traffic_activity_proxy.csv',dtype={'village_id':str})\ndisplay(a[['village_id','road_family','calendar_year','metric','window','direction','village_stratum_proxy','unique_directed_edge_length_m','status']].head(10))\npairs=pd.read_csv(base/'village_pair_source_dependency.csv',usecols=['dependency_type'])\nassert len(pairs)==456*455//2\ndisplay(pairs.value_counts().to_frame('pair_count'))\nprint({'aggregation_rows':len(a),'NA_proxy_rows':int(a.village_stratum_proxy.isna().sum()),'no_global_village_score':True})"),
 nbformat.v4.new_markdown_cell('## 已保存圖表\n圖面來源與未知圖例保持。'),
 nbformat.v4.new_code_cell("for name in ['01_eligibility_overview.png','04_length_sensitivity.png','06_small_vehicle_map.png','07_motorcycle_map.png','08_cross_year_map.png','09_source_dependency_matrix.png','10_base6_urban_comparison.png']:\n    display(Image(filename=str(base/'figures'/name)))"),
 nbformat.v4.new_markdown_cell('## 停止點\n未讀事故Outcome、殘差或分群，未選最終案例。資料資格不代表全年流量、風險分母、完整截面或研究驗收。等待學生審查及另行ATER-3.2授權。')]
 nbformat.write(n,OUT/'ATER3_1_Review.ipynb')
 print({'report_written':True,'notebook_unexecuted_until_next_step':True,'new_output_schemas':len(schemas)})

if __name__=='__main__':main()
