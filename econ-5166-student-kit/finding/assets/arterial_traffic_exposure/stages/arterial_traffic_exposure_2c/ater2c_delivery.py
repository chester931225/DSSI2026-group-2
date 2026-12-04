"""Readable bounded report, source/output dictionary and saved-output notebook."""
from ater2c_common import *
def mdtable(rr,fields):
 def fmt(x):return str(x).replace('|','／').replace('_','／').replace('\n',' ')
 return '| '+' | '.join(fmt(k) for k in fields)+' |\n| '+' | '.join(['---']*len(fields))+' |\n'+'\n'.join('| '+' | '.join(fmt(r.get(k,'')) for k in fields)+' |' for r in rr)
def main():
 V=rows(OUT/'cumulative_village_case_readiness.csv');S=rows(OUT/'expansion_before_after_comparison.csv');T=rows(OUT/'twelve_corridor_results.csv');C=rows(OUT/'core_area_coverage_before_after.csv');D=read(OUT/'delivery_statistics.json');P=read(OUT/'central_corridor_expansion_protocol.json');Q=read(OUT/'qualification_complete.json');N=read(OUT/'supplement_complete.json');urban='Urban_surface_candidate';summ={(r['version'],r['stage'],r['metric']):r for r in S};get=lambda stage,metric='ANY_NATIVE',ver=urban:summ[(ver,stage,metric)];U=get('UNION');new=get('ATER2C');before=get('BEFORE');cby={(r['core_name'],r['stage']):r for r in C};tableA=[];tableB=[];tableC=[]
 for r in T:tableA.append(dict(道路=r['corridor']+('（延伸）' if r['is_existing_road_extension']=='True' else ''),批次=r['batch'],站年=r['reviewed_station_years'],候選_已審站=f"{r['candidate_sites']}_{r['reviewed_sites']}",合格有向配對=r['qualified_directed_pairs'],原線聯集km=f"{float(r['proxy_union_m'])/1000:.3f}",年份='、'.join(j(r['years'])),小型_機車=('有' if r['small']=='True' else '未取得')+'_'+('有' if r['ordinary_motorcycle']=='True' else '未取得'),非微小里_新增=f"{len(j(r['nonmicro_villages']))}_{len(j(r['new_nonmicro_villages']))}",資格='部分原生代理' if int(r['qualified_directed_pairs']) else '未解_未通過'))
 for stage in ['ATER2','ATER2B','ATER2C','UNION']:
  r=get(stage);s=get(stage,'NATIVE_GENERAL_THROUGH_SMALL');m=get(stage,'NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE');b=get(stage,ver='Base6');tableB.append(dict(階段=stage,幹道=r['corridor_count'],有向配對=r['qualified_directed_source_pair_groups'],原線km=f"{float(r['proxy_original_line_union_m'])/1000:.3f}",正有效_非微小里=f"{r['positive_effective_villages']}_{r['nonmicro_candidate_villages']}",區數=r['candidate_district_count'],Base6非微小里=b['nonmicro_candidate_villages'],同車種雙年度配對=r['dual_year_pairs_with_same_vehicle_metric'],小型_機車配對=s['qualified_directed_source_pair_groups']+'_'+(m['qualified_directed_source_pair_groups'] or 'NA'),完整方向量=0))
 for d in read(OUT/'central_urban_definition_protocol.json')['definitions']:
  name=d['core_name'];old=cby[name,'BEFORE'];n=cby[name,'ATER2C'];u=cby[name,'UNION'];tableC.append(dict(核心走廊=name,原有配對_里=old['directed_source_pairs']+'_'+old['nonmicro_villages'],本輪配對_里=n['directed_source_pairs']+'_'+n['nonmicro_villages'],聯集配對_里=u['directed_source_pairs']+'_'+u['nonmicro_villages'],候選道路='、'.join(j(u['qualified_corridors'])),年份='、'.join(j(u['years'])),同車種與方向限制='敦北僅機車' if '敦化北' in name else '逐站_車種_方向見清冊',改善='有限增加' if int(n['directed_source_pairs']) else '未增加'))
 recommendations=[dict(問題='是否進入ATER-3',建議='可提交有限案例選擇方案，須學生另行授權；本輪不執行',依據='20幹道、104非微小幾何候選里，但共享來源與異日限制保留'),dict(問題='資料較有潛力道路',建議='南京東、忠孝東延、復興南、和平東、民權東；信義及基隆作局部核心補充',依據='多點_方向_年份具原生證據；不是依流量大小或事故挑選'),dict(問題='仍不足核心',建議='仁愛未解；民生敦北小型車未取得；信義核心有缺口且多單年度',依據='無共有連續鏈、車種通行或來源定義限制，不以其他同區道路替代'),dict(問題='是否擴展其他幹道',建議='目前不建議以增加道路數為下一步；先人工接受研究指標及來源依賴設計',依據='不足多屬計數線、車道、異日、通行與代表性，更多同型表單不能解除'),dict(問題='若未來需要補資料',建議='精確計數截面_方向車道定義、同期共同時窗、條件通行規則、仁愛平行截面身分',依據='只是資料需求建議；本輪沒有下載、聯絡或取得授權')]
 table('report_table_A.csv',tableA);table('report_table_B.csv',tableB);table('report_table_C.csv',tableC);table('report_table_D.csv',recommendations)
 coreX=cby[read(OUT/'central_urban_definition_protocol.json')['definitions'][0]['core_name'],'UNION'];metrics=[get('UNION','NATIVE_GENERAL_THROUGH_SMALL'),get('UNION','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE')];base=get('UNION',ver='Base6');expanded=get('UNION',ver='Expanded8');dates=rows(OUT/'central_proxy_observation_comparisons.csv');same=sum(j(o['upstream_dates'])==j(o['downstream_dates']) for o in dates);costs=P['budget_by_first_batch'];rawcells=sum(m['native_cells'] for m in read(OUT/'evidence/source_metadata.json'))
 report=f'''# ATER-2C — Central Urban Corridor Expansion and Spatial Coverage Enhancement

更新：{now()}。有限資料工程完成，待學生人工研究審查。

**12項指定任務全部完成審查，100個唯一站年／100份XLSX，未超過120上限。11項取得部分原生方向代理，其中忠孝東路是既有道路延伸，新增獨立道路10條；仁愛路未取得共有連續原邊資格，完整失敗紀錄保留。** 本輪Urban候選有{new['qualified_directed_source_pair_groups']}組有向來源配對、{float(new['proxy_original_line_union_m'])/1000:.3f}km原線聯集；三階段去重後為{U['corridor_count']}幹道、{U['qualified_directed_source_pair_groups']}配對、{float(U['proxy_original_line_union_m'])/1000:.3f}km。

**原40個非微小幾何候選里擴為{U['nonmicro_candidate_villages']}里，新增{D['new_nonmicro_villages']}里，行政區由9增至10，新增松山區。** 這些是指定日、一般車道原生直進動作的有限代理；完整方向總交通量合格區段仍0，實際監測道路長度、全年交通暴露及事故率均NA。原TV-P1 Yellow、TV-P1R B、ATER-2／2B歷史不回寫，正式87%，P21 STOP保持。

## 1. 授權、封存及批次成本

[原始授權](student_authorization_ATER2C.txt)、[事前Protocol](central_corridor_expansion_protocol.json)、[選樣](central_corridor_selection.csv)與[來源pins](source_input_pins.json)先於詳細讀值封存。全體12道路的候選站點、完整站名／年度、原Node、既有G1／操作性證據、當地分類、跨年站號衝突與未選原因列於[candidate inventory](central_corridor_candidate_inventory.csv)；原2,295筆前篩中相關結果保留於[topology screen](central_corridor_topology_screen.csv)。選樣不讀事故、殘差、分群或交通量大小。

先為12道路保留最低站點，再按事前具名核心錨點與固定輪流次序配置；完整proxy字串處理平手，不以後來成敗替換。首次資料審查成本Batch A39、B27、C34，共100站年；11份OOXML重用相同SHA的既有解析，仍按本輪新方向審查登錄成本。[ledger](station_year_review_ledger.json)先登錄再詳細處理。部分共用站的首次審查在後批，因此各道路最終資格在三批全部來源完成後彙整；批次閘門只檢查共通資料障礙，沒有預先宣告道路成功。道路表的站年可重複出現，**不可把各道路成本相加當唯一站年**。剩20不構成擴樣授權。

所有新程式、原生衍生格與報告只在本獨立暫存目錄。Codex完成來源圖像、程式及技術驗證，不冒充學生、教授、全組或市府接受。沒有新下載、API、安裝或外部聯絡。

## 2. 道路、方向、拓樸及核心區域定義

Base6仍嚴格是motorway、motorway_link、trunk、trunk_link、primary、primary_link；Expanded8只加secondary／secondary_link。Urban_surface_candidate只採primary／secondary平面核心，trunk及links未自動採用，最終Urban採用分母仍NA；原MR與218里正Base6不改。固定2025-01-01路網供兩年度，不能當兩套歷史網。

本輪只讀原完整PBF局部抽取26,039 highway Ways、1,189,652 bbox Nodes與682個restriction relations，保留原tags、Node次序、oneway、access、layer、bridge、tunnel及relations。[抽取證據](evidence/pbf/local_extraction_complete.json)綁定原PBF SHA。ROI是選樣原Node包絡加150m的搜尋範圍，不是核心區界或調查半徑。

有向路徑保留各相容端點的原Node–Way最短路徑候選，再取所有相容候選**共有且連續的原始有向邊**；沒有挑最近點、第一點、最合理流量或其中一條平行路徑。這是端點候選最短路徑集合的保守共有核心，不宣稱窮舉所有可能道路行程。grade不相容、明示禁行／禁轉排除；相關條件規則未解則C。698條原入射Way與19條無名Way（其中8條全Way短於100m）另存[原始診斷](original_incident_way_diagnostics.csv)；不為連通性自動加入短無名邊。計數線及端點前後的完整現場通行未認證，故仍只為操作性局部代理。

原Node全保留；圖示北箭頭、A/B/C方向與實際路名配合照片及路徑端部方位審查，[direction review](central_corridor_direction_review.csv)有239個來源方向列、227列操作性支持、12列未解。40:15只是來源表格顯示格比例、50度是唯一方位相容診斷，均不是精確測量角度或官方位置。未解圖示不強制補方向；±120m原Node包絡只作補充搜尋，最終全100來源複核未新增候選Node，A/B初期證據與final-provenance補充皆保留。NI034的2024多處候選相距約1.6km仍未解，不能接成2025松江路同號站。

[核心定義](central_urban_definition_protocol.json)沿事前規劃的七核心，進一步固定具名道路與兩端站碼集合，才計算核心比較。既有分區資料不足以界定商圈或活動強度，本輪採使用者允許的「具名道路走廊＋相容固定里」定義，**沒有任意多邊形、官方商圈或法定土地使用認定**。信義附近只用基隆／信義／忠孝與市府、莊敬、松壽、逸仙、松仁等明列端點；沒有用信義區其他任意道路替代。

## 3. Table A — 全12項指定道路結果

以下為Urban平面候選，兩車種資格聯集；不是車輛數相加。各版本、車種、年度、窗及所有A/B/C/D逐列見[feasibility](segment_reconstruction_feasibility.csv)，道路未解原因與逐里名單見[twelve corridor results](twelve_corridor_results.csv)。非微小里數按原10m警示口徑，不能跨道路相加。

{mdtable(tableA,list(tableA[0]))}

仁愛路來源可讀且有原生欄，仍因同名平行／不連續共有鏈及嚴格路徑缺口未通過，不能說成沒有調查或原數全無用。敦化南、北路僅機車代理通過：部分原邊有車種通行限制，小型車不能沿同一路徑升格；不把兩車種視為同一截面。松江兩側部分接新生北路、敦北接機場支路，原生標籤不同者保留，不改叫同路名。

## 4. 原生計數、展示核對與日期

[directional qualification](directional_vehicle_proxy_qualification.csv)與[原格長表](reviewed_native_cells.csv)保存{rawcells:,}格的原值、空白、明示0、來源SHA／sheet／cell、合併表頭、車道／車種／動作／方向及NA原因；完整OOXML、樣式、cache、HTML與PDF證據在evidence。僅相同具名一般車道直進的小型車或普通機車、各窗八個完整15分鐘格可取兩小時值。公車、慢車、調撥、匝道、二段式不加進此層；機車直進可為之後二段左轉的第一階段，不能叫去重旅次。

固定07–09、17–19，不加重疊滑動尖峰、不補缺時段。[原數至展示](native_display_arithmetic_validation.csv)共{N['native_display_checks']}格：{N['statuses']['EXACT']}相符、{N['statuses']['SCOPE_DIFFERENCE_OR_ARITHMETIC_UNRESOLVED']}範圍或算術未解、{N['statuses']['NA']}為NA。一般層小計與可能含其他車道的展示值不同，不能因此全部認定來源錯誤，也不能增加其他車道使它相等。原表未保存交通量公式，沒有聲稱恢復公式。

具名官方PCU另外保存固定小時及PDF／HTML對應，未自設係數、跨年換算、混入輛數或授予跨站一致PCU資格。113SI023的PDF仍未取得；其XLSX／HTM／北箭頭及照片足以支持部分原生A/C方向，PCU缺失證據不補造。詳細見[xinyi registry](xinyi_core_recovery_registry.csv)。既有A001／A019路段站沿用2B的位置、晚峰缺格及展示差異限制，本輪沒有新增路段站或把數字賦予整條幹道。

[比較清冊](central_proxy_observation_comparisons.csv)保留兩端原值、平均、下游減上游、日期及同幹道等權平均的唯一來源ID。{len(dates)}個版本×年×窗×車種合格列中{same}列兩端日期標籤相同；這些列共享來源，且同日也未證同步。不同日不當同步流；未測支路不補0，直進不冒充完整出口，不強制守恆。全年、AADT、VKT、事故率均未建立。

## 5. Table B — 三階段去重累計

ANY_NATIVE僅為兩個獨立車種資格的**幾何聯集**，不相加車輛值。相同來源、版本、時窗及車種不當獨立道路；有向配對與不同幾何片段亦分開。2B列的7幹道是6條新增加羅斯福替代區段；2C列的11項含忠孝東路延伸，跨階段道路數不可直接相加。2B既有檔已含2，累計只攜入一次。Base6、Expanded8及Urban完整比較見[summary](expansion_before_after_comparison.csv)。

{mdtable(tableB,list(tableB[0]))}

本輪小型車為70有向配對／36.601km，普通機車70配對／37.454km；**兩車種不是完全相同的70配對，聯集74配對／38.690km**。累計小型車95配對／54.860km／103非微小里，機車83配對／46.542km／88非微小里；原ATER-2機車未審為NA，不能填0。ANY_NATIVE的雙年度列只表示至少一個車種各年有資格；同車種跨年另存，不拼造年度一致觀測。

累計Base6為{base['qualified_directed_source_pair_groups']}有向配對／{float(base['proxy_original_line_union_m'])/1000:.3f}km／{base['nonmicro_candidate_villages']}非微小里；Expanded8為{expanded['qualified_directed_source_pair_groups']}／{float(expanded['proxy_original_line_union_m'])/1000:.3f}km／{expanded['nonmicro_candidate_villages']}里。Urban為{U['qualified_directed_source_pair_groups']}／{float(U['proxy_original_line_union_m'])/1000:.3f}km／{U['nonmicro_candidate_villages']}里。不同類別原線幾何與相容候選集合保留，不能加成獨立研究樣本。

## 6. 固定456里、依賴及候選涵蓋

[456里清冊](cumulative_village_case_readiness.csv)保留原MR、218旗標、三版本道路分母、各階段／年／車種的effective、inclusive、精確共界、幾何代理比例、來源ID、日期、共享幹道、核心候選及NA；逐路徑疊里見[length registry](cumulative_segment_village_lengths.csv)。原界微重疊及洞不修補；全市線聯集不強迫等於逐里有效和。PBF代理與SHP道路為不同測量，比例只是幾何診斷，非已監測覆蓋，分母0保留NA。

ANY_NATIVE聯集108里有正有效長，其中104里超過原10m警示、4里為微小片段警示；64新增里完整名單見清冊，沒有選最終案例。50／100／200m另為[描述敏感度](village_length_diagnostic_sensitivity.csv)，不是新選里門檻。無合格幾何的0只表示此有限工作沒有該類片段，真實流量與監測範圍仍未知。

原40里中大同13里（32.5%）；本輪聯集大同14／104（13.46%）。松山新增11里；累計大安32、中山18、信義11里，另保留原其他行政區。但不能因此宣稱各區或商圈皆有代表性。

104個非微小候選中{D['nonmicro_villages_sharing_segment']}里與其他里共享至少一個Urban有向區段。[dependency registry](shared_corridor_dependency_registry.csv)另列共享端點原生ID、工作簿SHA及跨道路來源；共有{D['source_workbooks_shared_across_corridors']}份已用工作簿跨幹道共用，分母是累計{D['distinct_source_workbooks']}份具合格來源的工作簿，不是本輪100份。來源共享比例先折疊版本與相同邏輯配對，不能用其推算統計有效樣本數。

## 7. Table C — 七核心走廊改善及九項回答

{mdtable(tableC,list(tableC[0]))}

1. **信義計畫區附近有限增加：** 具名錨點走廊從0增至9配對、3.451km、7非微小里。信義路市府／莊敬／松仁的部分2024方向、忠孝東基隆／逸仙／松仁及基隆松壽—信義的部分2025方向可用；沒有補齊整個核心、每個方向或每年。
2. **忠孝東向東延伸成功但非無縫：** 復興附近向敦化、光復、基隆、逸仙、松仁形成12組新增有向配對；2025新增逸仙站使相鄰站對與2024不同，缺口不插值。原新生／建國／復興證據不回寫。
3. **南京走廊補充明確：** 11有向配對、約6.934km，金融／商辦僅規劃標籤，不是活動強度已量測。五向端點不能直接解成普通四向總量。
4. **東區南北向部分可用：** 復興南有多段；敦化南僅限定機車；仁愛沒有共有連續鏈。沒有宣稱整套核心幹道網已完成。
5. **臺北車站西區增加：** 忠孝西8組，錨點核心加舊中華後9組、4個非微小里；未把整條中華南段算進車站核心。
6. **新增原未覆蓋行政區為松山區：** 本輪11個非微小候選；另外增加中山／大安／信義等既有區範圍，不以任意同區里替代核心。
7. **大同集中程度下降：** 候選里占比32.5%降至13.46%，但共享幹道、目的性資料及相同來源依賴仍在。
8. **不足仍包括仁愛、敦北小型車、信義部分年度／方向、精確計數線及完整截面。** 民生敦北核心本輪3配對／4里來自普通機車，不能把它說成小型車或全車種涵蓋。
9. **值得提交ATER-3有限案例選擇方案，尚不執行。** 若接受指定日尖峰原生方向事件與資料限制案例，空間範圍已提供選擇；若目的仍是全年暴露、完整路段流量或事故率，現有資料仍不足。

## 8. Table D — 後續建議與正式阻礙

{mdtable(recommendations,list(recommendations[0]))}

[unresolved issues](unresolved_issue_registry.csv)區分PARTIAL／UNRESOLVED／直接限制；不能把UNRESOLVED當0或自動當反證。來源圖示、相容方位及原生格數字對上，不證明唯一車輛、計數截面完備、地面真值、代表性或因果。40／104里不是獨立實驗、最終選里或研究完成度。

## 9. 圖表、重現、保護與停止

[21張地圖索引](figure_registry.csv)含12指定道路、三階段、信義／南京／忠孝放大、原40與新增里、Base6／Urban、年度、車種與共享依賴。全部離線、沒有網路底圖；橘同名線、未確認Node、已審操作性複合體、原生代理、未通過路徑及未知背景有不同圖例。不能由線色或無線推斷實測交通量為0。

![三階段比較](figures/three_stage_proxy_comparison.png)

![信義附近具名走廊](figures/xinyi_core_zoom.png)

程式順序：control（只首次封存）→local_bounds／pbf_local（既有隔離osmium環境只讀原PBF一次）→extract A/B/C及各批checkpoint→source_nodes／paths（每批）→來源圖像審閱與direction_audit→qualification→core_definition→supplement→integrate→statistics→maps→delivery→review_notebook→verify。實際路徑及詳細來源均在[evidence](evidence)；請於同樣相對來源結構的獨立副本重建，不覆寫本包或呼叫前輪producer。[Notebook](ATER2C_Review.ipynb)只讀保存CSV／圖片，沒有GIS、來源重算或模型。

工程修訂保存在[attempt log](processing_attempt_log.json)：封存前metadata欄名錯誤、擷取初期縮排、Batch A僅顯示cap的舊值修正（原checkpoint另存）、跨批來源provenance補充、累計排除未合格且無geometry的前輪列、ANY_NATIVE與分車種幾何分列、局部變數名稱修正、地圖標註改善。這些不是交通調查失敗，也沒有重跑已完成原始擷取或PBF抽取；來源與歷史成果不改。

[獨立驗證](independent_verification.json)直接讀原OOXML／原Node–Way、原expected SHA、凍結選樣與批次預算、456／218、原生八格、模式／grade／relations、幾何去重、微小及NA、核心錨點、地圖及Notebook保存結果。[output manifest](output_manifest.json)只封存本輪新交付，不把新actual SHA覆蓋舊expected。技術通過不代替學生／教授／全組接受。

使用權沿用已保存官方開放宣告、照片／第三方例外與OSM ODbL，不新增再散布認證。沒有新增外部取得、事故Outcome／殘差／分群、事故配對、模型、MC／Bootstrap、交通量預測、AADT、VKT、全年暴露或事故率。未更動原Dataset、成果、PROJECT、Git及正式進度。**完成有限審查後停止，正式87%，P21 STOP保持，等待學生人工研究審查；不自動進入ATER-3。**
'''
 (OUT/'ATER_2C_Completion_Report.md').write_text(report,encoding='utf-8')
 (OUT/'README.md').write_text('''# ATER-2C 獨立交付包

先讀[完成報告](ATER_2C_Completion_Report.md)、[12道路結果](twelve_corridor_results.csv)、[問題清冊](unresolved_issue_registry.csv)及[independent verification](independent_verification.json)。技術完成，待學生人工研究審查；正式87%，P21 STOP保持。

CSV為UTF-8 BOM，清單／字典欄為JSON。空白純量為NA，不可補0。ANY_NATIVE只指幾何／資格聯集，兩車種原數不相加；原ATER-2機車未審保留NA。實際監測長、完整流量與全年暴露沒有取得資格。

本包選樣100站年／100工作簿，12項道路全部評估，預算120。控制檔及來源SHA不可手改。evidence保留來源、圖像、原始拓樸、失敗及工程修訂；figures為離線資料圖，非官方調查點或全市實測流量。

既有成果不覆寫。重現須在獨立副本、相同相對來源結構中依報告順序執行；已完成階段拒絕覆寫。[ATER2C_Review.ipynb](ATER2C_Review.ipynb)僅讀保存輸出；最終驗證只更新本包verification及manifest，不重跑來源、GIS或模型。停止，等待人工決策。
''',encoding='utf-8')
 import nbformat as nb
 n=nb.v4.new_notebook();n.metadata['kernelspec']={'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'};n.cells=[nb.v4.new_markdown_cell('# README\n\nAuthor: Codex（技術協助；學生人工研究審查待決）\n\nCreated at: '+now()+'\n\nLast modified at: '+now()+'\n\n## What does this file do?\n唯讀保存成果審閱；不觸發GIS、來源擷取、模型或網路。正式87%，P21 STOP保持。\n\n## What does this file take?\n本包report_table_A/B/C/D.csv、summary及figure_registry；上游來源／SHA見source_input_pins.json與事前Protocol。\n\n## What does this file output?\n保存表格與圖片審閱輸出；不建立新研究結果。ANY_NATIVE為幾何聯集，原數不相加；NA不補0，0僅有限盤點缺少資格。\n\n路徑與欄位：twelve_corridor_results以道路家族為鍵；summary以version/stage/metric為鍵；456里以village_id為鍵。原始來源身分及cell層級見directional_vehicle_proxy_qualification。'),nb.v4.new_code_cell("from pathlib import Path\nimport pandas as pd, json\nfrom IPython.display import display, Image\np=Path('.')\nprotocol=json.loads((p/'central_corridor_expansion_protocol.json').read_text('utf-8'))\nassert protocol['station_year_cap']==120\nprint('Saved-output review only. Formal87%, P21 STOP; no ATER-3.')"),nb.v4.new_markdown_cell('## 固定12項道路及累計資格\n車種、時窗、年份、版本與來源共享不可當獨立實驗；完整方向流量0合格，未知真實流量NA。')]
 for file in ['report_table_A.csv','report_table_B.csv','report_table_C.csv','report_table_D.csv']:n.cells.append(nb.v4.new_code_cell(f"display(pd.read_csv(p/'{file}',encoding='utf-8-sig',keep_default_na=False))"))
 for file in ['three_stage_proxy_comparison.png','xinyi_core_zoom.png','zhongxiao_east_extension.png','nanjing_business_zoom.png','old40_and_new_villages.png','small_vs_motorcycle.png','shared_source_dependencies.png']:n.cells.append(nb.v4.new_code_cell(f"display(Image(filename=str(p/'figures/{file}')))"))
 n.cells.append(nb.v4.new_markdown_cell('## 停止\n有限原生代理與候選地理資料可供人工決策；不代表教授核准、地面真值或全年暴露。原Yellow／B與87%、P21 STOP保持。'))
 if not (OUT/'ATER2C_Review.ipynb').exists():nb.write(n,OUT/'ATER2C_Review.ipynb')
 save('delivery_complete.json',dict(completed=now(),report_tables=['A','B','C','D'],report='ATER_2C_Completion_Report.md',notebook='ATER2C_Review.ipynb',formal_progress=87,P21_STOP=True));print('Report written; existing executed review Notebook preserved')
if __name__=='__main__':main()
