"""Prepare report and saved-result review; do not execute research or publish copies."""
from common import *
import nbformat
def md(headers,rr):return '| '+' | '.join(headers)+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rr)
def main():
 assert not (O/'ATER_3_1C_Completion_Report.md').exists();assert load(O/'evidence/core_independent_verification.json')['status']=='PASS'
 master=rows(O/'updated_village_eligibility_456.csv');batch=rows(O/'batch_reinforcement_results.csv');summary=rows(O/'reinforcement_before_after_comparison.csv');new=rows(O/'new_candidate_village_registry.csv');qs=rows(O/'eligibility_types_before_after.csv');env=rows(O/'environmental_support_before_after.csv')
 tableA=md(['工作包','來源站年成本','Urban有向配對','新增非微小里','年份','結論'],[[r['batch']+' '+r['family'],r['station_year_cost'],r['Urban_qualified_logical_pairs'],r['NEW_ELIGIBLE_villages'],'、'.join(j(r['qualified_years'])) or 'NA','有限原生代理' if int(r['Urban_qualified_logical_pairs']) else '未取得；失敗保留'] for r in batch])
 tableB=md(['版本','階段','幹道','有向配對','小型／機車','物理線聯集km','正有效／>10m里'],[[r['version'],r['phase'],r['roads'],r['logical_directed_pairs'],r['small_pairs']+'／'+r['motorcycle_pairs'],f"{float(r['physical_line_union_m'])/1000:.3f}",r['positive_effective_villages']+'／'+r['gt10_villages']] for r in summary])
 qtable=md(['資格','原104：原資格','原104：更新資格','新增10','新聯集114','全456：更新資格'],[[q,next(r['original_qualification_n'] for r in qs if r['group']=='ORIGINAL104' and r['Q_type']==q),next(r['updated_qualification_n'] for r in qs if r['group']=='ORIGINAL104' and r['Q_type']==q),next(r['updated_qualification_n'] for r in qs if r['group']=='NEW_ELIGIBLE' and r['Q_type']==q),next(r['updated_qualification_n'] for r in qs if r['group']=='UPDATED_UNION' and r['Q_type']==q),next(r['updated_qualification_n'] for r in qs if r['group']=='ALL456' and r['Q_type']==q)] for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']])
 ntable=md(['行政區','新增候選里','RD km/km²','里面積km²','有效代理長m'],[[r['district_name'],r['village_name'],f"{float(r['RD']):.3f}",f"{float(r['area_km2']):.3f}",f"{float(r['updated_effective_m']):.2f}"] for r in new])
 features=list(load(GAP/'full456_quantile_cutpoints.json')['cuts']);labels={'RD':'RD','MR':'原MR','JF':'JF','population_density':'人口密度','elderly_ratio':'高齡比例','area_km2':'里面積','road_length_km':'原道路長km','major_road_length_km':'原主要道路長km','compatible_road_length_km':'JF相容道路長km','ordinary_junction_nodes':'普通Node數'}
 etable=md(['環境欄','原104均值','新增10均值','新114均值','原SMD','新SMD'],[[labels[f],*[f"{float(next(r['Mean'] for r in env if r['feature']==f and r['group']==g)):.4g}" for g in ['ORIGINAL_104','NEW_ELIGIBLE','UPDATED_UNION']],*[f"{float(next(r['SMD_vs_complement'] for r in env if r['feature']==f and r['group']==g)):+.3f}" for g in ['ORIGINAL_104','UPDATED_UNION']]] for f in features])
 write('ATER_3_1C_Completion_Report.md',f'''# ATER-3.1C — Targeted Geographic and Environmental Coverage Reinforcement

更新：{now()}。最後一次有限補強的資料工程與資格審查完成，待學生人工研究審查。

**建議後續案例設計採「更新114里候選聯集」，並強制保留原104旗標及逐用途資格。** 本輪12個唯一站年，新增10個非微小候選里（內湖2、文山5、士林3），填補內湖／文山的固定Pilot地理空白，原104不變。Urban聯集22幹道、104個邏輯有向來源配對、62.647km原生代理物理線；小型車／普通機車各100配對，嚴格跨年67配對。

**補強只部分達成目的：沒有新增低於原最低RD或大於原最大里面積的候選；最低RD五分位由1里增至2里；Q6原104池內8里對不變，沒有新增同儕里對。** 延平北路未取得資格，承德路部分方向受原條件標籤／範圍限制。不是因候選總數增加便判定所有目標成功。完整方向總交通量合格區段仍0，實際監測長、全年交通暴露及事故率均NA。

## 1. 授權、Git及不變基準

[學生原始授權](student_authorization_ATER3_1C.txt)僅允許A內湖路2、B興隆路4、C延平北路2、有條件D最多4站年，全球12上限，不能移用剩額或更換失敗站。開始前核對main實際Commit`{HEAD}`，訊息`feat(ater): assess village coverage gaps and targeted reinforcement options`，前輪66個正式檔的實際blob均對上預期；唯讀`ls-remote`確認origin/main同一提交。這是開始時的實際Push證據，不只cached ref；本輪無Git寫入／fetch／Pull，結束時只核對本機保護。詳[Git前檢](git_preflight.json)。

原456里／12區、218里Base6旗標、20幹道／99有向來源配對、56.949km、95／95車種、65嚴格跨年及原104的Q1–Q7=104／77／104／102／101／11／27全部保留。新結果只在本獨立暫存目錄，原3.1、3.1B、原始來源、正式封存、PROJECT、AGENTS、ignore與舊expected SHA皆未改。沒有事故Outcome、事故數、傷亡、型態、預測、殘差或分群讀取。

[Protocol](ATER_3_1C_Reinforcement_Protocol.json)、[封存選樣](frozen_reinforcement_selection.csv)、[來源pins](source_input_pins.json)在讀新交通量前建立，原SHA持續核對。環境只用3.1B既有456里欄位與固定全市切點，沒有載入寬版事故整合表。Codex做技術實作、圖像與有限驗證，不代表學生、教授、全組或市府已接受新資格。

## 2. 選樣、12站年及四工作包

A與B、C按使用者指定完整站點及年度封存。D先重用41個同日≥4站metadata群組、既有可達診斷及原Node相容里環境；排除明示不處理道路。四站相同日期只是搜尋形式，沒有變更Q6。優先不同來源的兩個既存可達且Node聯集不重疊候選跨度，再按稀少地理情境數、新Q6道路、新年度、六環境欄均值差／全市SD的RMS及完整站名排序；這只是metadata排序，不是行政里交通量分數或最終案例配對。原104之外的最終合格里並非事前已知。

D封存承德路2024：EI064承德／中正、NI013承德／基河、NI016承德／劍潭、NI017承德四段／通河。它們可能提供不同於既有2025三條Q6道路的情境，但後來未滿足精確同方向範圍。沒有因結果不利改挑下一組。[完整metadata排序](targeted_metadata_screen.csv)保留其他候選及排除理由。

{tableA}

[ledger](station_year_review_ledger.json)逐站年在詳細處理前保留成本，2＋4＋2＋4=12，包含原來源重審新方向，沒有把既有工作簿重用當免費。方向、車種、窗及重複版本不重複計站年，也不使四方向算成四倍來源。PBF／資格技術修正沒有再次新增成本或站點，完整失敗與草稿皆保存。

## 3. 原Node／Way、道路版本及條件限制

Base6嚴格沿原六類；Expanded8只加secondary／secondary_link；Urban_surface_candidate只用primary／secondary平面核心，沒有採用新的trunk或link、升格tertiary或改MR。Protocol的Urban描述性字串與實際程式分類均以本節明列的兩個OSM標籤為準。固定2025-01-01歷史路網供兩年，不是假設兩套年度道路。

只讀原PBF局部擷取207條所需道路／原端點入射Way、31條restriction relations，保留原Node次序、tags、oneway、access、layer、bridge與tunnel。搜尋包絡是封存Node範圍加150m，僅讀取邊界，非調查半徑、實體計數線或新Node位置；較大的原bbox Node證據留本機。Way完整序列保留，沒有新下載或寫入原PBF／舊快取。

有向路徑按同家族、原類別、原方向及固定平面grade枚舉端點最短路徑候選；同一來源方向相容的合法候選只取**所有候選共有、且連續的原始有向邊**。不是窮舉全部可能行程，也不取第一／最近Node、任意平行車道或新連接線。原方向簡圖40:15顯示比例及唯一50度方位相容診斷沿用，不認證精確方位或官方座標。完整Node集合跨度>300m保留複合體歧義，不能縮成單點。

逐Way覆核發現承德路Way311860243／348383598的調撥車道與`oneway:conditional`未被重用的一般mode helper完整捕捉。依事前「未解條件不得升格」規格，補上相關oneway／lane conditional旗標，相關方向留C；未假設一般計數層與調撥範圍已一一對齊。初步6個新增有向配對下修為5個，原生代理物理線亦下修，新增里仍10；初步結果完整存於[evidence/earlier_attempts](evidence/earlier_attempts)。沒有改Protocol、門檻或換站，亦沒有重讀PBF或重做12站年原數解析。最終新合格原邊未含上述未解條件標籤。

## 4. 原生車道計數及四包的實際限制

只處理一般車道原生直進小型車、普通機車兩層，固定07–09／17–19八個完整15分鐘。96個來源方向／車種／窗列，88列完整、8列未解；獨立原XML與HTML核對704個原格，完整格無不匹配。空白、未使用、原錯誤及明示0分開，沒有用PCU反推原輛數、設定係數或補時段。詳[最終具名來源](reviewed_native_sources.csv)、[原格驗證](native_source_validation.csv)。PDF簡圖、原照片及HTM只作既有來源證據，未認證所有官方展示的完整加總。

- **A內湖路：** NI001→EI098一個方向、2025兩窗與兩車種取得有限代理；NI001實際日期09-11、EI098為06-24，保留異日。EI098 C是內湖一段來向、D是北側內湖二段來向；反向路徑與原生直進方向不符合唯一方位對應，不改成轉向或放寬角度。高架捷運與地面車流分開，沒有混入高架交通。
- **B興隆路：** EI101／EI110兩年完整身分、簡圖與照片支持相同操作性地面複合體，雙方向原生層可用。2024兩端05-07、2025兩端06-17；同年同日不表示同步，跨年只是指定兩次觀測。EI101原基本站名次序興隆／木柵與目錄木柵／興隆、EI110的二／三段及禁轉註記皆保存。114EI110在未套Office／EXIF的contact中倒置，不修改來源或宣稱原展示錯誤。
- **C延平北路：** 原PBF確有兩個平面有向候選，故在未確定來源計數範圍前進行封存2站年來源審查；它不是在已知無合法路徑後仍解析原數。後來NI013多處原Node／橋頭分支集合歧義未解除，且來源不符合已接受一般層直進表頭／八格讀法，目標B／D格無可確認原生層，不能把矩陣或PCU換叫輛數。EI129有值或明示0不補NI013未知，因此沒有合格區段。這不等於NI013完全沒有調查或任何可用數值。
- **D承德路：** EI064→NI013及NI017→NI016兩個有向來源配對可作部分原生代理；其餘方向原缺口、條件式規則或來源對應未過。EI064 D原注明包含機車專用道，該方向機車不跨站比較，兩個來源窗的最終`unadjusted_count_proxy`亦留NA；原數保存在初始來源證據。調撥、橋下、匝道、機車二段與一般層不相加。詳[語意限制](native_source_semantic_caveats.csv)。

全部新有效保存值皆為整數，這不代表獨立旅次、所有車種或完整車道。原114EI022 A機車兩個非整數來源及相關警告維持；更新清冊不把它們變成未調整機車數。本輪最終來源表才是含語意警告的讀取層，`evidence/native_*.csv`為初始解析證據，不能跳過後續caveat直接使用。

端點平均與差僅是具名兩端原生事件的有限代理，不強制守恆、不補支路0、不把直進當完整出口。新10個版本化核心／56個版本化年×車種×窗觀測不等於56個獨立區段。沒有新PCU比較、全年、AADT、VKT、事故率或完整截面量。

## 5. 三道路版本與新舊去重結果

{tableB}

Urban新增5配對分屬3條道路；其中承德原已存在，故幹道淨增2為22。原99加5為104個**配對**，與原104個**里**是不同單位。兩車種各95→100，嚴格同車種／同窗／同方向／共同原邊跨年65→67，僅興隆提供新跨年配對。原20／99／56.949及歷史失敗完全保留，沒有回寫原文。

Expanded8與Urban新代理幾何相同，兩者原累計42m左右差異沿舊候選集合政策保存；不能強迫相等或把版本相加。Base6沒有新合格原生代理，原29配對／25非微小里範圍不變；這不改原218里正主要道路旗標，也不是說新增行政里沒有Base6道路。真實已監測路長與合格全年暴露仍NA，0完整流量區段是資格計數，非真實流量0。

## 6. 原104、新增10及456里資格

[原104保護清冊](original_104_preservation_registry.csv)保存原資格與幾何，更新版本在[456里清冊](updated_village_eligibility_456.csv)另列`original_Q*`與新`Q*`。`ORIGINAL_104`、`NEW_ELIGIBLE`、`updated_union`及無資格狀態分開；非微小池採原>10m警示口徑，沒有另選門檻。全456有119里正有效長，其中114入候選池、5個微小片段只保留警示，不能當實質新增案例。`NO_ELIGIBLE_PROXY`指本固定資料未取得資格，不是零交通量。

{ntable}

內湖西湖／港墘2里，文山興光／興家／興得／明義／明興5里，士林承德／福華／明勝3里均有實際通過的原生代理有效片段，並非只按端點名稱或同名走廊推定。地理候選區由10增至12；大安／中山／大同仍64里，比例61.54%→56.14%，不是把都市走廊資料變成全市代表性樣本。

{qtable}

Q資格可重疊、不是排名；原104原欄位與更新結果並列。全456與114池的分母不同。原104 Q值在本次仍恰相同，不能把這種結果當保證將來新增來源不影響共享資格。局部整合保持道路、方向、年、車種、窗及有序端點日期分層；2716個分層檢查未出現不同來源對同原邊或共線幾何的權重衝突，失敗表仍保存空表頭與規則。沒有跨道路／日期／反向平均或單一行政里交通量綜合分數。

effective／inclusive／共界長分開；原里界洞及微重疊不修補，逐里有效和不強迫等於全市線聯集。原PBF代理與SHP道路分母不同；MR不變，Urban最終採用分母仍未認證。清冊中`updated_positive_geometry_m`、`qualified_road_families`等繼承欄是原3.1快照；本輪長度用`updated_effective_m`／`updated_inclusive_m`，道路用`updated_road_families`，不要混讀兩代欄位。

![新舊候選](figures/01_candidate_union_map.png)

## 7. 地理／環境補強是否達成

環境五組為原104、新增10、新聯集114、全456及更新非候選342。等里權重，Mean／Median／SD／範圍／P10等與SMD見[完整支持域表](environmental_support_before_after.csv)。每個候選組對其自身補集計SMD：原104對352、新114對342；新增10對其餘446，不能把不同參照混為同一估計量。全456對自身的SMD為NA，不作檢定、回歸或因果推論。

{etable}

1. **內湖實際地理缺口有改善：** 新增2個有有效合格片段的非微小里，但只有2025、單方向且端點異日，不自動具跨年資格。
2. **文山取得5個實際候選：** 興隆兩年雙向／兩車種／兩窗提供可追溯有限比較，仍不是全區代表。
3. **低於原最低RD 11.800150…的新增候選0。** 新增最小RD約17.231，不能用前篩Node相容里曾有10.667就聲稱新路徑涵蓋該低端。
4. **大於原最大面積2.308512…km²的新增候選0。** 新增最大面積約0.670km²，原大里面積尾端沒有補齊；比較用原精確值，不拿四捨五入11.800／2.309作新門檻。
5. **最低RD五分位由1→2：** 採原456固定17.583421…第一切點，新增興得里在此區間。更新RD均值32.242→31.684，補集23.983，SMD0.990→0.913；配置有有限改善，仍不均衡，原支持域最低點未延伸。
6. **Q6沒有增加里對：** 原池內8對保留、更新池也8對，並未創造新的來源不直接共用同儕。
7. **沒有新Q6道路／年度或更接近環境的已合格同儕：** metadata有潛力不等於最終資格；舊配對的逐特徵環境差照留。
8. **失敗實質保留：** 延平北位置／原生表頭未解，內湖反向不符限定直進方向，承德條件式／特殊車道與不同方向範圍阻礙；不靠新增里數掩蓋未達成目標。

固定全市分位切點沒有重估；同值不拆組，等於切點歸低組。MR及主要道路長的重複0切點保留全市結構空組，配置率NA，不補0或強迫等量。詳[固定分位表](quantile_coverage_before_after.csv)，零／缺值另列於資料文件；目前允許環境欄均完整，來源0與未知概念仍分開。

![環境SMD](figures/03_environment_SMD_before_after.png)

## 8. Q6及共享來源的獨立核對

[精確同儕範圍](updated_q6_comparable_peer_registry.csv)仍40列；[版本lineage](updated_q6_versioned_lineage.csv)仍88列；[全市去重里對](updated_q6_unique_village_pairs.csv)仍9對、12里。原104內8對，原104—新增0對、新增—新增0對，更新114池內合計8對；另1對涉及原池外微小片段東榮里，不因更新而納入候選池。40／88不是獨立樣本。

承德北側EI064→NI013的整體原邊方位約337.324度，按原8方位定義為NW；南側NI017→NI016約18.382度為N。相同道路、2024-04-23及不同端點仍不足以組成**相同方向**精確範圍；不能把N／NW合併來增加Q6，亦不能以不同站號替代來源／原邊無共用條件。其餘方向有原條件規則或原生範圍阻礙，4站年到此停止，不找替代組。

原2個EI022未解機車來源及新EI064 D的2個範圍未解機車來源排除後，40範圍均保留、里對不變，因合格Q6本來未使用它們。原生保存值、NA與語意警告照留，不能因排除無影響就說它們已解決。[共享來源表](updated_shared_source_dependency.csv)列全部103740個里對，Q5及Q6均不代表統計獨立。原Q6只在2025三條道路，沒有被此輪目的性資料配置轉為跨年或全市可比。

## 9. 建議、資料保護、重現及停止

**建議將114作為後續有限案例設計的候選母體，同時固定原104旗標作前後可比基準。** 它改善兩個行政區空白，興隆新增同車種／同窗跨年機會，內湖與承德則提供單年度或資料限制情境。若研究問題要求Q6來源不共用同儕，仍只能使用舊精確範圍；若要求低RD／大面積尾端、全市代表、完整交通量或事故率，這次補強仍不足。不能把114里看成同等可比較的獨立實驗，也不以再擴站作下一步承諾。此輪不選6–8里、不讀事故、不執行ATER-3.2。

[9張最終圖](figure_registry.csv)及4張原Node審閱圖均離線；圖分原104、新增、原候選／未通過路徑與未知背景。點是原Node候選，不是新增官方座標；紅虛線是原始候選線，不是假造缺口連接。保存Notebook只讀新CSV／圖，不重跑GIS／來源。來源照片、完整OOXML、PBF Node及限制資料屬本機證據，不建議直接公開；政府資料既有開放例外、第三方／照片限制及OSM ODbL／署名仍適用，沒有新增再散布認證。

重現主順序：先置入原授權文字→code/freeze.py（首次）→prepare_helpers.py→pbf_local.py（既有隔離osmium環境）→paths.py→extract.py A／B／C／D→source_maps.py→實際來源視覺審閱／record_visual_review.py→qualify.py→integrate.py→evaluate.py→source_validation.py→scope_consistency.py→make_figures.py→verify_core.py→deliver.py→execute_review.py→closeout.py。原始程式／研究producer未呼叫；兩個純helper複製與import改動有provenance。已有完成檔拒絕覆寫，重建請在同樣兄弟來源結構的獨立副本。保存視覺紀錄重播的是本次已完成原圖審閱，不等於自動新現場查核。

本輪[處理紀錄](processing_attempt_log.json)保存Unicode PBF開檔初失敗、提前讀checkpoint未產生輸出、條件標籤修正及新程式可攜性整理。只為執行程式改路徑，不改原資料／SHA；條件修正草稿留完整history，不作最後資格。核心獨立驗證PASS：120來源pins、12站年、原704格XML／HTML與日期、428項新原Way邊檢查、全部456長度、Q6逐範圍、固定分位及原來源／Git保護。最終驗證見[independent_verification.json](independent_verification.json)，SHA封存見[output_manifest.json](output_manifest.json)。技術PASS不代替人工研究接受或地面真值。

本輪只提出精簡Git白名單及逐檔發布審查，沒有建立正式增量副本。須待人工驗收，再另授權正式封存，Stage／Commit／Push全部由學生操作。**12站年硬預算用畢並完成三指定道路及有條件Q6補強後停止：不新增下載／付費／外部聯絡、模型、分群、MC／Bootstrap、事故配對、AADT、VKT、全年暴露或事故率。原Yellow／B、正式87%，P21 STOP維持。**
''')
 write('README.md','''# ATER-3.1C：最後一次有限地理／環境補強

先讀[Completion Report](ATER_3_1C_Completion_Report.md)。12唯一站年；原104不變，新增10，更新114。新增Urban5有向來源配對，聯集22道路／104配對／62.647km代理線。Base6沒有新合格代理。

- Protocol、selection、ledger、source pins：事前規則／完整站名／12站年硬上限與來源SHA。
- reinforcement_proxy_qualification.csv的A列才是有限原生代理；reinforcement_segment_registry包含候選共有核心，未必每列取得資格，正式累計只收有A觀測者。
- reviewed_native_sources.csv是最終原生來源層；native_source_semantic_caveats保存EI064D機車NA。evidence/native_*.csv是初始解析，不可跳過後續語意限制。
- updated_village_eligibility_456.csv：原Q與新Q並列；original104／neweligible／updatedunion不是統計獨立；微小片段不加入114。
- `updated_positive_geometry_m`等繼承欄屬原3.1快照；本輪用updated_effective_m、updated_inclusive_m、updated_road_families。原MR與218旗標不變。
- Q6仍全市9里對／12里、候選池8對／11里；原40範圍與88版本lineage不是獨立樣本。
- 環境使用原456固定切點；MR／主要道路長重複0切點保留結構空組NA，0不當未知，無資格不當真實無流量。
- figures、Review Notebook只讀保存結果；evidence/earlier_attempts保留被條件標籤修正取代的草稿，不作當前資格。
- 原照片、完整工作簿解析、PBF／Node／Way證據留受控本機；本包不是新公開授權或獨立完整備份。

CSV UTF-8 BOM；清單欄JSON，未知純量空白。可重現主順序見報告；所有來源依pins恢復，獨立副本重建，不覆寫本包或舊stage，不呼叫原producer。

本輪僅提出Git候選清冊，不複製正式副本；Git寫入由學生執行。正式87%，P21 STOP，等待人工審查；不自動補強或進入ATER-3.2。
''')
 # Data documentation of all serialized tables, before any later publication proposal.
 schema=[]
 for p in sorted(O.glob('*.csv')):
  with p.open(encoding='utf-8-sig',newline='') as f:r=csv.DictReader(f);fields=r.fieldnames;count=sum(1 for _ in r)
  schema.append({'file':p.name,'rows':count,'columns':fields,'missing_policy':'Blank unknown scalar, JSON list for known empty set; no blank-to0','interpretation':'Read Protocol/report and explicit units; counts are accepted qualifications/metadata, not true zero traffic or statistical independence'})
 save('output_schema_registry.json',{'created':now(),'tables':schema,'legacy_column_note':'updated_positive_geometry_m and qualified_road_families inherited from3.1; current updated_effective_m/updated_inclusive_m/updated_road_families are3.1C'})
 zeros=[]
 for f in features:
  for g,rr in [('ORIGINAL_104',[r for r in master if yes(r['original_104'])]),('NEW_ELIGIBLE',new),('UPDATED_UNION',[r for r in master if yes(r['updated_union'])]),('ALL_456',master),('UPDATED_NONCANDIDATE',[r for r in master if not yes(r['updated_union'])])]:zeros.append({'feature':f,'group':g,'N':len(rr),'explicit_environment_zero_n':sum(float(r[f])==0 for r in rr),'missing_n':sum(r[f]=='' for r in rr),'zero_row_overlaps_fixed_quintile_bins':True})
 table('environment_zero_missing_coverage.csv',zeros)
 nb=nbformat.v4.new_notebook();nb.metadata={'kernelspec':{'display_name':'DSSI Urban Crash','name':'dssi-urban-crash','language':'python'},'language_info':{'name':'python'}}
 nb.cells=[nbformat.v4.new_markdown_cell('# ATER3.1C — Saved Results Review\n\n## README\n\n**Author:** 研究團隊；Codex協助技術實作與有限來源審閱。\n\n**Created At:** '+now()+'\n\n**Last Modified At:** '+now()+'\n\n**Purpose / Motivation:** Outcome-blind檢查最後12站年補強是否改善地理／環境及Q6。\n\n**Inputs:** 本包保存CSV／圖與Protocol／pins，不讀原始來源、事故或網路。\n\n**Outputs / MainFindings:** 114候選／12區，5新增有向配對；沒有新低RD／大面積尾端或Q6同儕。\n\n**FutureDirection:** 待人工接受後可用更新候選池設計有限案例，本輪不選里／不進3.2。正式87%，P21 STOP。'),
 nbformat.v4.new_code_cell("from pathlib import Path\nimport json,pandas as pd\nfrom IPython.display import display,Image\nROOT=Path.cwd()\nassert (ROOT/'ATER_3_1C_Reinforcement_Protocol.json').exists()\ndef read(n):return pd.read_csv(ROOT/n,dtype=str,keep_default_na=False,encoding='utf-8-sig')\nprint('Saved result readback only; pandas',pd.__version__)"),
 nbformat.v4.new_markdown_cell('## 來源綁定與資料文件\n\n先展示原Protocol、12封存來源及十列純環境／資格資料；所有十個環境變數五組摘要均來自實際保存結果。沒有重執行GIS或來源producer。'),
 nbformat.v4.new_code_cell("protocol=json.loads((ROOT/'ATER_3_1C_Reinforcement_Protocol.json').read_text(encoding='utf-8'))\nprint('Frozen budget',protocol['global_unique_station_year_cap'],'; P21',protocol['P21'])\ndisplay(read('frozen_reinforcement_selection.csv'))\ndisplay(read('updated_village_eligibility_456.csv').head(10))\ndisplay(read('environmental_support_before_after.csv'))")]
 for title,tables,fig in [('工作包與道路版本',['batch_reinforcement_results.csv','reinforcement_before_after_comparison.csv'],'05_road_definition_before_after.png'),('地理候選與用途資格',['new_candidate_village_registry.csv','eligibility_types_before_after.csv'],'01_candidate_union_map.png'),('原固定分位及支持域',['district_coverage_before_after.csv'],'04_fixed_quantile_before_after.png'),('Q6與未解',['updated_q6_unique_village_pairs.csv','D_exact_scope_stop_audit.csv','unresolved_issue_registry.csv'],'03_environment_SMD_before_after.png')]:
  nb.cells.append(nbformat.v4.new_markdown_cell('## '+title+'\n\n欄位NA、固定切點、原104、來源共享與非同步限制保留。不能以候選里數判定所有目標成功。'))
  nb.cells.append(nbformat.v4.new_code_cell('\n'.join("display(read('"+n+"'))" for n in tables)+"\ndisplay(Image(filename=str(ROOT/'figures'/"+repr(fig)+")))"))
 nb.cells.append(nbformat.v4.new_markdown_cell('## 停止\n\n12唯一站年用畢。原104不變，建議更新114僅作有限案例母體；沒有選最終案例。沒有事故、模型、AADT、VKT或全年暴露。87%，P21 STOP，等待學生人工研究審查及另行Git封存授權。'))
 with (O/'ATER3_1C_Review.ipynb').open('x',encoding='utf-8') as f:nbformat.write(nb,f)
 print('Report, README, schema,50 zero/missing records and saved-review notebook prepared')
if __name__=='__main__':main()
