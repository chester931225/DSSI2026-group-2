"""Saved-output maps, source-aware report and clean-review notebook generation."""
from ater2_common import *
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import geopandas as gp,pandas as pd,numpy as np,shapely as sh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':10})
def mdtable(rr,keys):
 return '| '+' | '.join(keys)+' |\n| '+' | '.join('---' for _ in keys)+' |\n'+'\n'.join('| '+' | '.join(str(r.get(k,'')) for k in keys)+' |' for r in rr)
def main():
 if (OUT/'delivery_complete.json').exists():
  assert '--presentation-refresh' in __import__('sys').argv
  save('evidence/presentation_refresh_log.json',dict(previous_delivery=read(OUT/'delivery_complete.json'),reason='Increase profile x margins for full date labels; Chinese direction labels; synchronize generated city-name denominator metadata from city-only refinement. No source, selection, flow, route or qualification changes.'))
 citymeta=read(OUT/'city_metadata_complete.json');vv=rows(OUT/'village_case_readiness.csv');cs=rows(OUT/'city_feasibility_summary.csv');reg=rows(OUT/'arterial_segment_registry.csv');ff=rows(OUT/'segment_reconstruction_feasibility.csv');picks=rows(OUT/'corridor_pilot_selection.csv');visual=read(OUT/'evidence/visual_direction_review.json')
 for r in cs:r['city_named_families']=citymeta['city_families'][r['version']]
 table('city_feasibility_summary.csv',cs)
 cm=rows(OUT/'corridor_candidate_inventory.csv')
 table('city_scope_metadata_refinement.csv',[{k:r.get(k) for k in ['version','road_family','in_city_selected_SHP_network','city_full_names','city_local_OSM_classes','city_name_line_union_length_m','full_names','local_OSM_classes','screen_graph_scope','graph_identity_status']} for r in cm])
 checkpoint=read(OUT/'village_complete.json')
 if not (OUT/'evidence/village_initial_stage_checkpoint.json').exists():save('evidence/village_initial_stage_checkpoint.json',checkpoint)
 checkpoint.update(summary=cs,positive_native_path_villages_inclusive=19,routine_limited_native_case_candidates=17,micro_span_warning_villages=2,city_denominator_authority='city_metadata_complete.json and city_feasibility_summary.csv; initial stage checkpoint preserved')
 save('village_complete.json',checkpoint)
 # Preserve minimal-length slivers with explicit warning, no final case selection or invented ground truth.
 for r in vv:
  span=float(r['Urban_native_proxy_span_inclusive_m']);r['micro_span_under_10m_review_warning']=0<span<10
  r['warning_is_selection_threshold']=False
  if 0<span<10:r['case_readiness']='MICRO_SPAN_MANUAL_REVIEW_REQUIRED'
 table('village_case_readiness.csv',vv)
 bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str)
 paths=gp.read_file(OUT/'pilot_candidate_paths.gpkg');roads=gp.read_file(A1/'selected_road_lines.gpkg');geom={r.segment_id:r.geometry for _,r in paths.iterrows()}
 for r in reg:
  if r['segment_id'] not in geom:continue
  gr=[x for x in rows(OUT/'segment_village_length_registry.csv') if x['segment_id']==r['segment_id']]
  r['positive_length_village_ids']=sorted({x['village_id'] for x in gr});r['village_inclusive_length_sum_m']=sum(float(x['inclusive_length_m']) for x in gr);r['village_effective_length_sum_m']=sum(float(x['effective_length_m']) for x in gr);r['shared_boundary_length_sum_m']=sum(float(x['shared_boundary_length_m']) for x in gr);r['operational_direction_review']='SUPPORTED_NAMED_SURFACE_PATH; exact field cutline not confirmed';r['full_directional_flow_qualified']=False
 table('arterial_segment_registry.csv',reg)
 # Original city scope and finite Pilot spans; no online basemap and no flow imputation.
 figs=[];folder=OUT/'figures';folder.mkdir(exist_ok=True)
 for ver in ['Base6','Expanded8','Urban_surface_candidate']:
  fig,axs=plt.subplots(1,2,figsize=(14,9),constrained_layout=True)
  wanted=[r for r in ff if r['version']==ver and r['category']=='A'];ids={r['segment_id'] for r in wanted}
  for ax in axs:bd.plot(ax=ax,facecolor='#f4f5f6',edgecolor='#aeb4ba',linewidth=.25);ax.set_aspect('equal');ax.set_axis_off()
  rr=roads.loc[roads.fclass.isin(BASE)] if ver=='Base6' else roads if ver=='Expanded8' else roads.loc[roads.fclass.isin(['primary','secondary'])&(roads.layer.astype(float)==0)&roads.bridge.eq('F')&roads.tunnel.eq('F')]
  rr.plot(ax=axs[0],color='#a7aeb6',linewidth=.55)
  paths.loc[paths.version==ver].plot(ax=axs[0],color='#dc963d',linewidth=1.5)
  if ids:paths.loc[paths.segment_id.isin(ids)].plot(ax=axs[0],color='#006e91',linewidth=2.1)
  vl=bd.merge(pd.DataFrame(vv)[['village_id','case_readiness','Urban_native_proxy_span_inclusive_m']],left_on='vid',right_on='village_id',validate='one_to_one')
  vl.loc[vl.case_readiness=='LIMITED_NATIVE_PROXY_CASE_CANDIDATE'].plot(ax=axs[1],color='#74b8cb',edgecolor='#4c6972',linewidth=.4)
  vl.loc[vl.case_readiness=='MICRO_SPAN_MANUAL_REVIEW_REQUIRED'].plot(ax=axs[1],facecolor='#f1d4a7',edgecolor='#995f19',hatch='///',linewidth=.6)
  axs[0].set_title(ver+'：道路定義與Pilot原Node路徑\n橘=拓樸候選，藍=有限原生分層代理；非監測路長')
  axs[1].set_title('456里資料資格（Urban原生代理範圍）\n藍=17里有限描述候選；斜線=2里微小幾何待審；灰=未取得本輪原生代理資格')
  axs[0].legend(handles=[Line2D([0],[0],color='#a7aeb6',label='該版本道路'),Line2D([0],[0],color='#dc963d',label='Pilot拓樸候選'),Line2D([0],[0],color='#006e91',label='兩端原生計數相容')],loc='lower left')
  fig.suptitle('ATER-2｜固定2025-01-01道路快照；2024／2025觀測日期分開保存\n沒有全路段實測流量、全年暴露或最終行政里選擇',fontsize=14)
  file='figures/'+ver+'_city_readiness.png';fig.savefig(OUT/file,dpi=160);plt.close(fig);figs.append(dict(file=file,purpose='City network definition and finite native-proxy village evidence; not actual flow coverage'))
 # Per-corridor map and native activity profile. Equal aspect in map, explicit corridor distance for profile.
 comparisons=rows(OUT/'corridor_observation_proxy_comparison.csv');qual=rows(OUT/'directional_traffic_qualification.csv');node=read(OUT/'evidence/selected_node_topology.json')
 for fam in dict.fromkeys(p['corridor'] for p in picks):
  fig,axs=plt.subplots(1,2,figsize=(14,7),constrained_layout=True)
  ax=axs[0];bd.boundary.plot(ax=ax,color='#c3c8cc',linewidth=.4)
  road=roads.loc[roads.family==fam];road.plot(ax=ax,color='#c1c6ca',linewidth=.7)
  sub=paths.loc[(paths.version=='Urban_surface_candidate')&(paths.corridor==fam)]
  ok={r['segment_id'] for r in ff if r['category']=='A' and r['version']=='Urban_surface_candidate' and r['corridor']==fam}
  for _,p in sub.iterrows():
   x,y=p.geometry.xy;ax.plot(x,y,color='#007595' if p.segment_id in ok else '#c78b32',lw=2)
  points=[r for r in node if r['corridor']==fam]
  for c in dict.fromkeys(r['station_code'] for r in points):
   nn=[r for r in points if r['station_code']==c];ax.scatter([r['x'] for r in nn],[r['y'] for r in nn],s=25,c='#ad3e3e')
   # Text offset only; no invented geographic survey centroid.
   n=nn[0];ax.annotate(c,(n['x'],n['y']),xytext=(12,10),textcoords='offset points',fontsize=11,bbox=dict(facecolor='white',alpha=.85,edgecolor='none'))
  xx=[r['x'] for r in points];yy=[r['y'] for r in points];pad=max(max(xx)-min(xx),max(yy)-min(yy))*.12+70
  ax.set_xlim(min(xx)-pad,max(xx)+pad);ax.set_ylim(min(yy)-pad,max(yy)+pad);ax.set_aspect('equal');ax.ticklabel_format(useOffset=False,style='plain');ax.tick_params(labelsize=7);ax.set_title(fam+'：原Node集合與相鄰已審站點路徑\n藍=有限原生代理；橘=未解；非官方調查點');ax.set_xlabel('EPSG:3826 東向公尺');ax.set_ylabel('北向公尺')
  codes=[p['station_code'] for p in picks if p['corridor']==fam and p['calendar_year']=='2024'];xpos=np.arange(len(codes))
  aq=[r for r in qual if r['corridor']==fam and r['metric']=='NATIVE_GENERAL_THROUGH_SMALL' and r['calendar_year']=='2024' and r['window']=='07-09']
  for direction in dict.fromkeys(r['travel_direction'] for r in aq):
   vals=[]
   for c in codes:
    rr=[r for r in aq if r['station_code']==c and r['travel_direction']==direction]
    vals.append(float(rr[0]['value']) if len(rr)==1 and c!='EI089' else np.nan)
   label={'northbound':'北行','southbound':'南行','eastbound':'東行','westbound':'西行','northwestbound':'西北行','southeastbound':'東南行'}[direction]
   axs[1].plot(xpos,vals,marker='o',label=label)
  axs[1].set_xticks(xpos,codes);axs[1].set_ylabel('一般車道直進小型車原生事件／07–09兩小時');axs[1].set_xlabel('已封存站點順序（橫軸不是距離）');axs[1].set_title('2024指定日晨峰原生觀測\n調查日期可能不同；不畫成同步全路段流量')
  axs[1].set_xlim(-.32,len(codes)-.68)
  for i,c in enumerate(codes):
   dates=sorted({d for r in aq if r['station_code']==c for d in j(r['dates'])});axs[1].text(i,.02,'\n'.join(dates),ha='center',va='bottom',transform=axs[1].get_xaxis_transform(),fontsize=8)
  axs[1].legend(loc='upper left');axs[1].grid(axis='y',alpha=.2)
  if fam=='羅斯福路':axs[1].text(.5,.55,'EI089兩分檔未解：不選第一檔、不合併\n中間缺口不插補',ha='center',transform=axs[1].transAxes,color='#9d5b17')
  file='figures/'+fam+'_bounded_pilot.png';fig.savefig(OUT/file,dpi=160);plt.close(fig);figs.append(dict(file=file,purpose='Bounded original-node path and source-labelled native small-vehicle activity; nonsynchronous dates kept'))
 for fam in dict.fromkeys(p['corridor'] for p in picks):
  figs.append(dict(file='figures/'+fam+'_candidate_topology.png',purpose='Pre-review original-node candidate evidence map; dense IDs retained for technical tracing, not a certified survey location'))
 table('figure_registry.csv',figs)
 issues=[
 ('COUNTING_LINE','UNRESOLVED','所有路口只有原圖／照片與OSM複合體，缺官方計數線／座標。','已審幹道身分及方向只支持操作性路徑，不把Node集合當精確截面。'),
 ('EI089_SPLITS','UNRESOLVED','兩分檔有不同單行／禁轉及不相同數值，無互斥或互補定義。','保留兩檔，各自原生值可讀；不選第一檔、不合併、不給區段唯一端點量。'),
 ('ROOSEVELT_SOUTH_GAP','UNRESOLVED','EI051→EI089在選定同名、合法方向及平面Way限制下無路徑。','不吸附、不造邊、不用另一方向代替；缺路徑與真實道路不連通不同。'),
 ('NATIVE_NOT_INLET_TOTAL','PARTIAL','A只指一般車道直進小型車的同標籤原生事件，未包含所有轉向／車種／車道。','有限均值可以示範；不稱完整進口／出口、獨立車輛或全路段流量。'),
 ('PCU_CONVERSION','UNRESOLVED','官方PCU可逐格讀回，但113／114當量及公車／車道範圍未全面一致認證。','來源PCU與原始輛分欄，沒有新係數；PCU區段比較不自動給A。'),
 ('SPECIAL_LANES','PARTIAL','EI065 D晨峰調撥、EI017寧夏分隔車道、EI051／077／060公車道、EI032 D匝道。','一般直進小型車原生層另報；表／慢表不互加，匝道／高架不混入A/C平面路徑。'),
 ('OUTLET_INLET','UNRESOLVED','部分原生轉向小計可算，但一般車道出口分配及下游進口的相同覆蓋範圍未證明。','不以直進量冒充出口，不把空白禁轉當0，上下游出口—入口差保留NA。'),
 ('DIRECTION_RESTRICTIONS','PARTIAL','只使用原Way oneway、grade、access；保存cache缺完整Node標籤與轉向限制relations。','所有路徑稱原Way條件下操作性候選；未認證全車種所有法定通行關係。'),
 ('INTERMEDIATE_BRANCHES','UNRESOLVED','兩個已審點之間有未審調查候選與其他交會。','逐原Node保存，不補支路0，不強制守恆，不稱一站代表整段。'),
 ('DATES','PARTIAL','同年度調查日期不一定一致；同日也不證同步調查。','每端日期、星期衝突及共同窗保留；不稱年度趨勢或同步網路流。'),
 ('CROSS_YEAR','PARTIAL','固定同一2025-01-01路網，不是兩套歷史年度路網；日期及道路管制可能變。','兩年數值分開，沒有全年交通暴露、年化或長期變化推論。'),
 ('URBAN_TRUNK_LINK','UNRESOLVED','全市trunk都市平面功能與links實際連接功能未逐條確認。','Urban只列primary/secondary平面核心候選及待審trunk；最終採用長度NA，原MR不改。'),
 ('REGIONAL_SCREEN','PARTIAL','全市前篩使用原區域拓樸快取；部分同名候選路徑可能在市外。','city_scope欄位用固定市界SHP分母；Pilot另列原路徑與市界交集，無snap。'),
 ('SHP_PBF_NAME','UNRESOLVED','公館圓環、羅斯福路公車專用道在SHP有名稱，但未有精確同家族PBF路由圖。','保留道路分母及未解，不把不同名或公車道自動併回主線。'),
 ('MICRO_VILLAGE','PARTIAL','19里正長度中兩里只有小於2m幾何片段。','另標微小長度待人工空間審查；10m僅診斷提醒，非正式選樣門檻或可用性保證。'),
 ('REPRESENTATIVENESS','UNRESOLVED','只有4幹道12站代理的技術Pilot；原生代理候選集中大同／大安兩區。','不能推全市代表性；沒有依事故或殘差選6–8里。'),
 ('NO_FULL_FLOW','UNRESOLVED','沒有取得完整方向截面／同步連續全路段流量資格。','合格全方向總流量區段數為0是資格盤點結果；真實流量與實測監測路長仍NA，不是0。')]
 table('unresolved_issue_registry.csv',[dict(issue_id=a,status=b,evidence=c,handling=d) for a,b,c,d in issues])
 limited=[r for r in vv if r['case_readiness']=='LIMITED_NATIVE_PROXY_CASE_CANDIDATE'];micro=[r for r in vv if r['case_readiness']=='MICRO_SPAN_MANUAL_REVIEW_REQUIRED']
 names='、'.join(r['district_name']+r['village_name'] for r in limited)
 clip=rows(OUT/'pilot_path_fixed_city_clipping_audit.csv');maxoutside=max(float(r['outside_fixed_city_line_length_m']) for r in clip)
 stats=read(OUT/'traffic_extract_complete.json');ctx=read(OUT/'display_refinement_complete.json');qualstats=read(OUT/'qualification_complete.json')
 example=next(r for r in comparisons if r['version']=='Urban_surface_candidate' and r['corridor']=='忠孝東路' and r['calendar_year']=='2024' and r['window']=='07-09' and r['direction']=='eastbound')
 report=f'''# ATER-2 — Urban Arterial Corridor Reconstruction Feasibility

更新：{now()}。有限資料工程與可行性Pilot完成，待學生人工研究審查。

**現有資料支持有限、特定日尖峰的原生方向分層活動比較，尚不能支持完整方向截面或連續全路段流量重建。** 承德路、忠孝東路及重慶北路各有3個已審調查複合體，可建立6組相鄰已審站點、12條有向平面路徑的「一般車道直進小型車」觀測代理。原六類只支持其中忠孝東路的2組／4有向路徑。羅斯福路受EI089分檔截面未解及一個方向拓樸缺口阻礙，不建立合併端點量。

**這裡的A限原生分層，不代表完整進口／出口交通量取得資格。完整方向總流量合格區段數為0；實際全路段流量、已監測路長及全年覆蓋率仍為NA。** 原TV-P1 Yellow、TV-P1R B、正式87%及P21 STOP保持；沒有選最終6–8里。

## 1. 授權、來源與順序

只使用既有本機ATER-1清冊、固定456里界、原OSM快取／Node–Way及既有XLSX／PDF／HTM。先做全市metadata／拓樸前篩，再封存[選樣Protocol](corridor_selection_protocol.json)與[24站年](corridor_pilot_selection.csv)，才詳細讀交通量。4幹道×3站點代理×2年，EI089兩分檔使來源為26份XLSX；分檔未增加站年數，也沒有合併交通量或失敗替換。

Python／Jupyter沿用原環境；新檔只在本獨立暫存目錄。Codex完成程式、來源影像與技術檢查，不代表學生、教授、全組或市府接受本輪定位／研究結論。沒有新增下載、API、付費、聯絡、事故Outcome讀取、模型或Git寫入。

## 2. 三個道路版本

- **Base6**：motorway、motorway_link、trunk、trunk_link、primary、primary_link，原定義及MR不改。
- **Expanded8**：Base6加secondary、secondary_link，獨立敏感度。
- **Urban候選**：primary／secondary平面核心，加上未來逐案確認屬都市平面幹道的trunk；links另審。本輪未自動認定任何trunk或link符合都市功能。全市核心候選線聯集434.640km，另18.847km平面標籤trunk待審；Urban最終採用總長保留NA。

固定2025-01-01路網供兩年度使用，不假裝兩套歷史路網。OSM中文類別不是臺灣法定等級。SHP市界線聯集作道路分母，原PBF相鄰Node邊作路徑；分隔道路各保留。全市道路名稱分母為Base6 106／Expanded8 202家族；[主候選清冊](corridor_candidate_inventory.csv)保留完整名稱、當地SHP類別及區域原PBF類別，另標是否在市內選定道路。

初期前篩使用原區域快取，graph名字與SHP市內分母不完全相同；補充[city metadata](city_scope_metadata_refinement.csv)及[名稱精確身分](city_metadata_complete.json)，未偷偷造別名。公館圓環、羅斯福路公車專用道在市內SHP有名稱，但未有精確同家族PBF路由圖，仍留未解。市民大道多數地面調查候選為tertiary，不能沿同名高架trunk／link當合格都市地面幹道；中山北路因24站年預算與結構重複延後，不是判定失敗。

## 3. 全市輕量篩查與固定Pilot

[全市拓樸連續性表](citywide_topology_continuity_screen.csv)保留2,295筆版本×站點配對的原Node最短路徑候選診斷：共同年份、端點配對距離範圍、中途交會數、未有清冊候選的交會數、其他未審站候選及市外路徑部分。這是所有可達端點配對的最短路徑前篩，不是所有可能路徑或已定位截面。沒有全面解析全市交通量數值；詳細資料僅限封存的24站年。

| 幹道 | 固定站點（由一端至另一端） | 測試用途 |
| --- | --- | --- |
| 羅斯福路 | EI051和平東西路、EI089辛亥路、EI077新生南路 | primary斜向分隔幹道、專用道、多分檔及方向缺口 |
| 承德路 | EI018南京西路、EI001民權西路、EI065民族西路 | secondary與原Base6差異、調撥車道 |
| 忠孝東路 | EI031新生南路、EI032建國南路、EI033復興南路 | 連續primary、平面穿越高架下、道路與捷運分離 |
| 重慶北路 | EI061長安西路、EI017南京西路／寧夏路、EI060民族西路 | 五方向／分隔車道、secondary至primary轉換與未審中途交會 |

選樣是metadata技術覆蓋的目的性測試，沒有使用流量大小、事故、模型殘差或後來驗證成敗。全市其他候選列待審，不自動擴充。

## 4. 定位、方向與路徑資格

[影像方向審閱](evidence/visual_direction_review.json)逐站保存原Node集合、兩年簡圖／照片與判斷。查看每檔簡圖與前三張大尺寸內嵌圖及4張候選拓樸圖；不宣稱查過全部物件或做現場查核。僅EI017／EI089沿用既有G1，其餘為本輪有限的操作性身分支持，不是官方坐標或正式研究定位核准。沒有挑最近Node、第一點或計算調查點中心。

承德／重慶B為北行、D為南行；忠孝東C為東行、A為西行。羅斯福EI051的B／D，對應EI089／EI077的A／C之西北／東南方向，不能只按A、B標籤跨站合併。

使用原Node連續邊、原Way oneway與access、相同家族及grade狀態；不新造連接、跨不明高架／平面、吸附或加入匝道。路徑中其他支路access警告保留，實際使用Way另檢查；沒有把其他限制支路當作幹道全段禁行。現有快取缺完整轉向限制relations／Node標籤，故不認證全車種所有法定通行關係。

EI032只取A／C忠孝東平面路徑；D原表含下匝道，明確排除於本路徑量。EI033上方捷運及EI001人行天橋不當汽車高架流量。羅斯福EI051→EI089的合法同名平面圖無路徑，保留缺口，不推論真實道路必然中斷。兩個相鄰「已審」截面間仍可有其他未審調查與未有清冊候選交會，逐Node保存，不視為沒有支路或沒有其他調查。

## 5. 方向性數值與口徑

26份原OOXML保留{stats['raw_cells']:,}個原格、表頭、合併範圍、原值／空白／明示0與公式cache；來源沒有保存交通量公式。相容原生動作至官方小時／原印尖峰格{stats['native_display_exact']:,}格完全相等，沒有數值失配；這不是所有完整截面均通過。來源原生格見[native_direction_cells](native_direction_cells.csv)，算術見[逐格核對](native_display_reconstruction_checks.csv)。

兩個候選窗為07–09及17–19，各8個不重疊15分鐘。一般車道直進小型車104個來源分檔×方向×窗皆有完整8格。明示0照留，空白／禁轉說明不補0；不把機車二段或公車併進此小型車原生層。EI065調撥層不包含於一般層，這是明確受限分層，不是完整道路交通量。

官方進口PCU另讀兩個固定整小時，不加滑動尖峰。208個PCU小時格以PDF方向／時間列／總PCU表頭欄位及HTML同座標核對，全部相符；104個兩小時PCU可讀。沒有由PCU反推車輛數、設係數或跨年套當量。原113／114及不同站的當量、車種及特殊車道仍未全面一致認證，**PCU讀取成功與區段可比資格分開**。

初版把原印尖峰恰好等於固定小時的重複標籤視為歧義，已以固定小計表前區塊明確選取；114EI032的PDF把前頁表頭併進同一表格，補上表頭列定位後核對。修訂紀錄在evidence，沒有改來源、改窗或擇數值。

EI089兩分檔的原生值及PCU各自讀取，仍不選一檔作唯一端點，也不相加。原113星期衝突保留。機車二段、公車專用道、表與表(慢)、上下匝道不因此取得互斥總量資格。

## 6. 區段A／B／C／D與有限算術

每筆[可行性列](segment_reconstruction_feasibility.csv)按版本×有向候選×年×窗×指標判斷。**A只限兩端相容原生一般車道直進小型車事件＋操作性有向平面路徑**；官方PCU雖可讀，口徑尚未統一者仍C。B為只有一端合格、C為有調查但位置／計數未解、D為證據不足。本固定樣本全部有調查記錄，故沒有硬造B或D。

{mdtable([{'版本':r['version'],'有向路徑候選':r['original_directed_path_candidates'],'缺路徑配對':r['missing_path_combinations'],'A原生有向路徑':r['native_A_directional_paths'],'相鄰站點對':r['native_A_undirected_station_pairs'],'原生代理線聯集km':f"{float(r['native_proxy_span_line_union_m'])/1000:.3f}"} for r in cs],['版本','有向路徑候選','缺路徑配對','A原生有向路徑','相鄰站點對','原生代理線聯集km'])}

各版本預定16個站對方向組合。Expanded8／Urban平面核心有15條原路徑，12條可用於本原生分層；Base6有7條原路徑，其中4條相容。三版本重複描述相同來源，不可加成37個獨立研究區段；全Pilot去掉版本重複後為15條拓樸候選／12條有限原生代理，6組雙向相鄰站對。**完整方向總流量沒有合格區段**，其數量0是資格計數，未知真實流量不是0。

可做的有限算術見[比較表](corridor_observation_proxy_comparison.csv)：同幹道同年同窗同方向的已審原生觀測等權平均、相鄰兩端平均及端點差。例：{example['segment_id']}，2024晨峰兩端原生事件{example['upstream_value']}與{example['downstream_value']}，相鄰平均{float(example['adjacent_endpoint_observation_mean']):.2f}，三站平均{float(example['corridor_compatible_native_observation_mean']):.2f}。單位是原生小型車事件／兩小時，不是全路段PCU或實測通過總量。

原生出口動作小計有66列能在受限三動作定義下算出，38列因空白、五向、分檔或匝道分支未解留NA。即使小計可算，與下游進口的相同車道覆蓋範圍仍未證明；[出口嘗試](exit_reconstruction_attempts.csv)沒有把它升為完整出口。因此上游出口—下游進口比較仍NA，沒有用直進值冒充出口、強制守恆或補支路0。

日期逐端保留；Urban原生A的48筆年×窗列中32筆日期標籤相同，其餘不同；同日也沒有同步觀測證據。2024忠孝東EI031／032同6月13日，但EI033為9月3日。這些均值只屬指定日尖峰活動代理，不是同步車流、年度趨勢、每日／全年暴露。

## 7. 456里資格與有效／含共界長度

[village_case_readiness.csv](village_case_readiness.csv)逐456里保留原MR、Base6／Expanded8有效／inclusive／共界長度、Urban平面核心及待審trunk、名稱／Node／操作性站點／原生代理各層。原218里正Base6旗標核對不變。原里界不修補，精確共界線不任意分給一里；逐路徑各里長度另列[segment_village_length_registry](segment_village_length_registry.csv)。

原生代理路徑聯集9.170km涉及19里，其中13里屬原218里。兩里只涉及微小片段：建明約1.59m、至聖約0.54m，標成待人工空間審查，不能靠正長度就宣稱有實質案例。其餘17個有限局部描述候選為：**{names}**。這些是資料候選，不是最終6–8里，也不是17個獨立交通量實驗；集中於大同及大安兩區，且共享3條幹道與12條有向路徑。

Base6原生代理只涉及忠孝東4里；新增secondary使承德及重慶的局部候選可連續，但不代表原MR錯誤。沒有獲准流量的里不能填成真實無交通量；表中0只表示這次固定Pilot沒有正的該類路徑片段，真實監測長度／全年覆蓋仍NA。Urban最終長度也因trunk／link待審保留NA。

原PBF線與固定市界精確疊合出現最大約{maxoutside:.3g}m的線運算殘留，逐筆保存在[市界裁切稽核](pilot_path_fixed_city_clipping_audit.csv)；不snap、不改網格、不補分到里。全市線聯集與逐里有效長度和不強迫相等；PBF代理路徑與SHP原道路分母也不當作完全相同測量。

## 8. 是否足夠支援後半部研究？

**若目的改為特定日、共同尖峰的原生方向活動及資料限制案例，現有本機資料值得有限保留，具備3條可串聯的幹道與17個非微小幾何候選里。若目的仍要求連續路段完整交通量、全車種暴露校正或事故率，現有資料尚不足。** 不能把足夠候選地名當成已具備足夠識別、代表性或完整流量。

後續是否接受原生分層代理的研究意義、是否需要完整進出口、如何處理調查日期、計數線、PCU當量、未測支路及Urban trunk/link，須由學生決定。只在另行授權後，才可結合前半部事故研究結果選6–8里；本輪沒有讀事故、殘差或替研究者做最終案例選擇。

## 9. 正式研究阻礙與重現

[問題清冊](unresolved_issue_registry.csv)將未解、部分支持與明確限制分開。主要阻礙為精確計數線／方向截面範圍、EI089分檔、全車道／轉向完整性、跨站跨年PCU一致性、原路網方向／關係資訊、未測支路與不同日期、非全市代表性。無法從工程恢復未測日期、未測車流或抽樣機率。沒有提出可自動擴站的承諾。

程式：ater2_screen.py → ater2_freeze.py → ater2_extract.py → ater2_refine_display.py → ater2_paths.py → ater2_city_metadata.py → ater2_topology_annotations.py → ater2_qualify.py → ater2_villages.py → ater2_proxy_comparisons.py → ater2_delivery.py → ater2_review_notebook.py → ater2_verify.py。ater2_common.py及ater2_ooxml.py為純輔助；OOXML輔助來自原TV-P1R，未呼叫舊producer。已完成階段拒絕覆寫；請在同樣相對來源結構的獨立副本重建。來源及舊seal expected SHA不會更新為新actual SHA。

全市候選路徑上的7,088個原Node另列[拓樸節點註記](citywide_topology_node_annotations.csv)，可與端點配對表連接辨識交會、其他調查候選及相容里；沒有清冊候選不等於確定未調查。本輪獨立來源算術與原有向邊重建核對聚焦固定Pilot，沒有宣稱逐一現場驗證全部全市候選。

保存結果Notebook在sandbox第一次建立標準Jupyter安全connection檔時遇WinError5；後以獲准的原DSSI本機kernel完成乾淨審閱，未停用安全檢查、改ACL、套件或原kernel設定。Notebook僅讀本包CSV與圖片，沒有來源重算、GIS、模型或外部取得。

[ATER2_Review.ipynb](ATER2_Review.ipynb)只讀保存輸出，不觸發GIS、來源解析或模型；保留乾淨kernel的輸出。[獨立驗證](independent_verification.json)重讀來源格、原Node邊、方向／grade／單位與456里，並檢查選樣範圍、NA和舊seal；[output_manifest](output_manifest.json)只封存本輪新交付。技術驗證不等於學生／教授接受或地面真值。

來源權利沿用已保存官方宣告及照片、第三方等例外；OSM為獨立ODbL來源，本機可讀不等於所有影像可無條件再散布。

**有限Pilot與行政里資格清冊完成即停止。沒有新增外部取得、事故Outcome、模型、流量預測、AADT、VKT、全天／全年估計或原資料／正式成果／PROJECT／進度／Git修改；正式87%，P21 STOP維持，等待學生人工研究審查。**
'''
 (OUT/'ATER_2_Completion_Report.md').write_text(report,encoding='utf-8')
 (OUT/'README.md').write_text('''# ATER-2 本機幹道重建可行性

先讀[完整報告](ATER_2_Completion_Report.md)。四幹道、12站點代理、24站年（26個分檔XLSX）固定；所有舊成果保持。

- corridor_candidate_inventory.csv、citywide_topology_continuity_screen.csv：全市metadata／原拓樸候選，非已確認截面。
- corridor_selection_protocol.json、corridor_pilot_selection.csv：先於詳細交通量核對封存的範圍與SHA。
- directional_traffic_qualification.csv：原生一般車道直進小型車與官方PCU分開。
- arterial_segment_registry.csv、segment_reconstruction_feasibility.csv：原有向路徑與指標資格；A限原生分層代理，不是完整方向流量。
- village_case_readiness.csv：456里，17有限描述候選、2微小幾何待審；未選最終6–8里。
- evidence/：完整原OOXML解析、HTML格、PDF及來源影像審閱。來源原檔仍在原取得包。
- figures/：3張全市圖、4張幹道圖與4張原Node候選圖；橘或藍線均不是監測路長。
- ATER2_Review.ipynb：保存結果審閱。重建只在獨立副本進行，不覆寫來源或已封存輸出。
- independent_verification.json、output_manifest.json：技術檢查與本包檔案索引，不替代人工研究接受。

CSV UTF-8 BOM；清單／字典欄為JSON。空白純量表示NA，不能補0。固定Pilot沒有證據與真實無交通量不同。原TV-P1 Yellow、TV-P1R B、正式87%、P21 STOP保持。完成後停止，等待學生人工審查。
''',encoding='utf-8')
 # Template-ordered saved-result review, intentionally no producer/GIS calls.
 import nbformat as nb
 n=nb.v4.new_notebook();n.metadata['kernelspec']={'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'}
 n.cells=[nb.v4.new_markdown_cell('''# README

- **Author**: Codex協助資料工程與技術審閱；學生個人貢獻及研究接受另行確認。
- **Created At**: 2026-12-04
- **Last Modified At**: 2026-12-04

## What does this file do?

只讀ATER-2保存結果。完整來源至輸出重建程式與順序見ATER_2_Completion_Report.md；本Notebook不重做GIS或交通量解析。A只限原生分層代理，不是完整截面或全路段流量。

## What does this file take?

Source Data Sets：corridor_selection_protocol.json綁定原始本機檔案與SHA；本Notebook直接讀city_feasibility_summary.csv、village_case_readiness.csv、segment_reconstruction_feasibility.csv及figure_registry.csv。各檔保存bytes的SHA於下格直接核對審閱綁定；來源定義與schema見完整報告。

## What does this file output?

本身保留保存輸出審閱；沒有寫入研究資料。456里、24站年上限、三道路版本、NA與有限原生資格分開。正式87%，P21 STOP保持。
'''),nb.v4.new_code_cell("from pathlib import Path\nimport json,hashlib,pandas as pd\nfrom IPython.display import display,Image\np=Path.cwd()\nexpected="+repr({f:sha(OUT/f) for f in ['city_feasibility_summary.csv','village_case_readiness.csv','segment_reconstruction_feasibility.csv','figure_registry.csv']})+"\nfor name,h in expected.items():\n    assert hashlib.sha256((p/name).read_bytes()).hexdigest()==h,name\nsummary=pd.read_csv(p/'city_feasibility_summary.csv')\nvillage=pd.read_csv(p/'village_case_readiness.csv',dtype={'village_id':str})\nassert len(village)==456\ndisplay(summary)\ndisplay(village.groupby('case_readiness').size().to_frame('villages'))"),nb.v4.new_markdown_cell('## 資料資格結果\n\nA僅為一般車道直進小型車原生事件。官方PCU讀取與完整方向流量資格分開；零個完整流量合格區段不表示流量為0。下圖為固定原生代理的有限空間證據。'),nb.v4.new_code_cell("display(Image(filename=str(p/'figures/Urban_surface_candidate_city_readiness.png')))\ndisplay(Image(filename=str(p/'figures/忠孝東路_bounded_pilot.png')))"),nb.v4.new_markdown_cell('## 使用界線與停止\n\n17里有限描述候選與2里微小幾何待審不是最終6–8里。未讀事故Outcome、未建模型、未更新PROJECT或正式進度。完整原生層、PCU、日期及計數線問題見報告和問題清冊。完成後等待人工研究審查。')]
 nb.write(n,OUT/'ATER2_Review.ipynb')
 save('delivery_complete.json',dict(completed=now(),figures=len(figs),routine_limited_native_case_candidates=len(limited),micro_span_manual_review=len(micro),limited_case_villages=[dict(village_id=r['village_id'],district=r['district_name'],village=r['village_name']) for r in limited],formal_progress_percent=87,P21_STOP=True,stop=True,status='completed_pending_student_review'))
 print(read(OUT/'delivery_complete.json'))
if __name__=='__main__':main()
