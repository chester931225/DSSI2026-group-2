"""Saved-output scientific maps, bounded research report and review notebook."""
from ater2b_common import *
import geopandas as gp,shapely as sh
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':10})
def mdtable(rr,fields):
 return '| '+' | '.join(fields)+' |\n| '+' | '.join(['---']*len(fields))+' |\n'+'\n'.join('| '+' | '.join(str(r.get(k,'')) for k in fields)+' |' for r in rr)
def main():
 V=rows(OUT/'expanded_village_case_readiness.csv');S=rows(OUT/'expansion_before_after_comparison.csv');segments=rows(OUT/'expanded_arterial_segment_registry.csv');obs=rows(OUT/'expanded_proxy_observation_comparisons.csv');A=[r for r in obs if r['status']=='A_NATIVE_STRATUM_PROXY'];I=read(OUT/'integration_complete.json');bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str);G=gp.read_file(OUT/'expanded_proxy_paths.gpkg');road=gp.read_file(ROOT/'data/temp/unit62a/regional_roads.gpkg');road['family']=road['name'].fillna('').map(family);figs=[]
 def finish(fig,file,title):
  fig.savefig(OUT/'figures'/file,dpi=160,bbox_inches='tight');plt.close(fig);figs.append(dict(path='figures/'+file,title=title,evidence='Original-line proxy geometry, no monitored length or network tiles'))
 for ver in ['Base6','Expanded8','Urban_surface_candidate']:
  fig,axes=plt.subplots(1,3,figsize=(15,7),constrained_layout=True)
  for ax,stage,label in zip(axes,['ATER2','ATER2B','UNION'],['原ATER-2','本輪新增／Recovery','聯集']):
   prefix=ver+'_'+stage+'_small_effective_m';vv={r['village_id']:float(r[prefix]) for r in V};temp=bd.copy();temp['length']=temp.vid.map(vv);temp.plot(ax=ax,color='#f3f4f5',edgecolor='#c0c5c8',linewidth=.25);temp.loc[temp.length>0].plot(ax=ax,column='length',cmap='YlOrRd',vmin=0,vmax=1500,legend=True,legend_kwds={'label':'候選代理路徑有效長度(m)','shrink':.55},edgecolor='#777',linewidth=.3)
   ids={r['segment_id'] for r in A if r['version']==ver and (stage=='UNION' or r['origin']==stage) and r['metric'].endswith('SMALL')};g=G[G.segment_id.isin(ids)];g.plot(ax=ax,color='#0064a6',linewidth=1.2);ax.set_title(label);ax.set_aspect('equal');ax.axis('off')
  fig.suptitle(ver+'：固定Pilot原生直進小型車代理路徑\n色塊與藍線不是實測全路段車流；0為本Pilot無合格片段，真實覆蓋NA',fontsize=13);finish(fig,ver+'_before_after.png',ver+'前後456里空間資格')
 for fam in [c['corridor'] for c in read(OUT/'selected_corridors.json')]+['羅斯福路']:
  fig,ax=plt.subplots(figsize=(10,7),constrained_layout=True);roads=road[road.family==fam];roads.plot(ax=ax,color='#b3bbc0',linewidth=1);gg=G[(G.corridor==fam)&(G.version=='Urban_surface_candidate')];goodids={r['segment_id'] for r in A if r['corridor']==fam and r['origin']=='ATER2B'};good=gg[gg.segment_id.isin(goodids)]
  if len(good):good.plot(ax=ax,color='#087f8c',linewidth=2.8)
  batch='R' if fam=='羅斯福路' else next(c['batch'] for c in read(OUT/'selected_corridors.json') if c['corridor']==fam);ns=[r for r in read(OUT/f'source_node_sets_batch_{batch}.json') if r['corridor']==fam];points=[];info=read(OUT/f'evidence/node_candidates_batch_{batch}_source_nodes.json');position={r['node_id']:(r['x'],r['y']) for r in info if r['x'] is not None}
  for s in ns:
   xy=[position[n] for n in s['all_candidate_node_ids'] if n in position];points.extend(xy)
   if not xy:continue
   ax.scatter(*zip(*xy),s=22,color='#da7a21',zorder=4);# Label beside envelope, never store centroid as location.
   ax.annotate(s['site_proxy'].split('|')[1],(max(x[0] for x in xy),max(x[1] for x in xy)),xytext=(5,5),textcoords='offset points',fontsize=9)
  if points:
   xx,yy=zip(*points);pad=max(max(xx)-min(xx),max(yy)-min(yy))*.1+90;ax.set_xlim(min(xx)-pad,max(xx)+pad);ax.set_ylim(min(yy)-pad,max(yy)+pad)
  ax.set_aspect('equal');ax.ticklabel_format(useOffset=False,style='plain');ax.set_title(fam+'：橘點為全部原Node候選；藍綠線為相容原生代理共有路徑\n沒有藍綠線表示本輪未取得路徑代理資格，不代表沒有交通');ax.set_xlabel('EPSG:3826 東向m');ax.set_ylabel('北向m');finish(fig,fam+'_reviewed_corridor.png',fam+'有限幹道示意')
 table('figure_registry.csv',figs)
 # One issue per substantive definition/geography problem, no conversion of unknown to contradicted.
 issues=[('I01','PARTIAL','全車道截面及完整路口總量未確認','原生一般車道直進事件可用，不能當全車種暴露'),('I02','UNRESOLVED','機車二段式與旅次唯一性','普通機車直進事件可能是二段式第一階段；分欄不相加'),('I03','UNRESOLVED','跨站／跨年PCU口徑','保留官方PCU來源，未設換算係數或升格區段可比'),('I04','UNRESOLVED','EI089分檔截面重疊','每檔A/C原生層可讀；不選一檔、不相加、不作唯一端點'),('I05','CONTRADICTED','EI051無名連接邊的原進向禁左','relation18331962：229845407→23416672經244380402，不以從viaNode起算隱去限制'),('I06','UNRESOLVED','NI034多處同名候選','各相距甚遠的原Node不當作同一截面，成功路未通過'),('I07','UNRESOLVED','EI102及EI097原G2','保留木柵巷名／南港五分支未解'),('I08','PARTIAL','不同日及非同步觀測','即使同日期標籤也未證同步，端點平均不是實測路段量'),('I09','UNRESOLVED','未測支路／計數線／轉向relations','未補支路0，不強制守恆；區域快取未全面含relations'),('I10','PARTIAL','路段站固定晚峰不完整','原表17:30開始，不補17:00–17:30；主幹道與匝道分開'),('I11','CONTRADICTED','景美溪橋測試小時計數未對上展示','保留原格及差異，不認定原因或修改原值'),('I12','UNRESOLVED','路段站精確位置','箭頭及台北／淡水或新店不足以給座標或賦予整橋'),('I13','PARTIAL','同一來源／共有路徑依賴','多里、兩車種、兩窗、版本均非獨立實驗'),('I14','UNRESOLVED','Urban trunk/link最終採用','仍只primary/secondary平面核心，不改原MR'),('I15','PARTIAL','微小片段與共界','10m只空間審查警示，不是正式案例選樣門檻'),('I16','PARTIAL','來源圖片／格式證據','部分照片重複或Office旋轉；沒有現地真值、全嵌入物件檢視或官方座標認證')]
 table('unresolved_issue_registry.csv',[dict(issue_id=i,status=s,issue=t,restriction=r) for i,s,t,r in issues])
 corridors=[]
 for c in read(OUT/'selected_corridors.json')+[dict(corridor='羅斯福路',batch='R')]:
  rr=[r for r in A if r['corridor']==c['corridor'] and r['origin']=='ATER2B' and r['version']=='Urban_surface_candidate'];corridors.append(dict(幹道=c['corridor'],批次=c['batch'],有向原生代理組=len({r['segment_id'] for r in rr}),可比較年份=','.join(sorted({r['calendar_year'] for r in rr})),結果='有限原生代理' if rr else '未取得；失敗保留'))
 deps=rows(OUT/'shared_corridor_dependency_registry.csv');urban=[d for d in deps if d['version']=='Urban_surface_candidate'];sharedvids={v for d in urban if int(d['village_count'])>1 for v in j(d['compatible_village_ids'])};routine={r['village_id'] for r in V if r['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'};overlap=len(sharedvids&routine);summarysmall=[dict(版本=r['version'],階段=r['stage'],有向組=r['qualified_directed_source_pair_groups'],候選原線聯集km=f"{float(r['proxy_original_line_union_m'])/1000:.3f}",正有效長里=r['positive_effective_villages'],非微小警示候選里=r['nonmicro_candidate_villages']) for r in S if r['metric'].endswith('SMALL')];oldDistricts={r['district_name'] for r in V if r['previous_nonmicro_candidate']=='True'};unionDistricts={r['district_name'] for r in V if r['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'}
 save('delivery_statistics.json',dict(new_corridors=6,new_proxy_directed_groups=13,union_nonmicro_villages=len(routine),shared_segment_nonmicro_villages=overlap,union_districts=sorted(unionDistricts),new_districts=sorted(unionDistricts-oldDistricts),unused_station_year_budget=60-len(read(OUT/'station_year_review_ledger.json'))))
 report=f'''# ATER-2B — Corridor Expansion and Roosevelt Road Targeted Recovery

更新：{now()}。有限資料工程完成，待學生人工研究審查。

**新增6條幹道取得限定原生方向代理：中山北路、光復南路、中華路、南港路、中正路、文林北路。羅斯福路另有2024年寧波西街I005→愛國東西路EI071的北向替代區段，未依賴EI089。** Urban平面候選本輪13個有向來源配對／9.088km原線聯集；加原ATER-2後25組／18.259km。這些是一般車道直進原生事件的局部活動代理，**完整方向總流量合格區段仍0，實際監測路長、全年交通量與暴露覆蓋均NA**。

原17個非微小幾何候選里擴為40里，新增23里；行政區由2增為9，新增7區。10m只沿用前輪微小片段審查警示，並非正式研究資格或最終案例選擇門檻。原TV-P1 Yellow、TV-P1R B、ATER-2全部結果不回寫；正式87%、P21 STOP保持。

## 1. 授權、封存與成本

只用已取得本機資料。先讀既有202道路家族、2,295筆拓樸候選診斷及7,088節點註記，建立全體排序及排除原因，再封存[protocol](corridor_expansion_protocol.json)及[選樣](corridor_expansion_selection.csv)。初始僅共同兩年篩選過窄，封存前修正為同年度至少兩站；原探索快照保留。選樣未讀交通數值、事故或殘差。

固定8條新增幹道；Batch A前三條通過有限原生證據停止閘門，才處理Batch B。目的性metadata多樣性排序優先中山北、可增加行政區／里與可用截面，保留所有失敗，不替換木柵及成功。中山北的初始段號印成「-段」，僅依基本B2及兩年簡圖認定道路家族，不補段號。NI034候選分散多處，在影像／拓樸審查後撤下初步配對，早期結果保存在evidence/earlier_attempts，不冒充最終資格。

本輪實際45個唯一站年、47份XLSX：新增幹道35、路段站4、羅斯福Recovery6（含EI089重新審查2站年、4分檔）。[ledger](station_year_review_ledger.json)在詳細解析前登錄；剩15不是擴樣授權。所有程序、新衍生資料及影像只在本目錄。技術處理及圖像審閱由Codex協助，學生／教授／全組研究接受仍待決。

{mdtable(corridors,['幹道','批次','有向原生代理組','可比較年份','結果'])}

## 2. 三個道路版本及幾何資格

Base6嚴格沿用motorway、motorway_link、trunk、trunk_link、primary、primary_link；Expanded8加secondary、secondary_link。Urban_surface_candidate仍為primary／secondary平面核心；trunk及各link尚無本輪都市功能採用認證，Urban最終採用總長仍NA。原MR、218里正主要道路及固定2025-01-01快照不變。

只沿原Node–Way、有向oneway、access與固定grade的原邊，不吸附、不造路。基本表另側方向道路名稱可補充原共享Node，但±120m僅候選搜尋界限，不是調查半徑或新官方位置。每站保留全部原及補充節點。NI034多處異地同名候選不能縫成單一站，EI102／EI097原G2維持。

對同一端點／原生方向可能有數條路徑者，**只保存所有相容候選共有且連續的原始有向邊**；平行且沒有共同連續鏈則未解，不挑第一／最短／流量較合理的一條。所保留核心可能短於原候選端點距離，不表示精確計數線已定位。Expanded8新增連接道候選會增加路徑歧義，因此本輪共有核心9.046km略短於Urban9.088km；這是候選集合／共同邊政策差異，非Urban道路分母超過Expanded8，也非新增監測。

## 3. 原生車種、官方PCU與算術

[方向資格](directional_vehicle_proxy_qualification.csv)逐SHA、原檔／sheet／cell、合併表頭、日期、方向、07–09／17–19各8個15分鐘、原值、單位與NA。一般車道直進小型車及普通機車各自比較，未與二段式、調撥、慢車、匝道或公車專用道相加。普通機車可取得相容的**直進動作事件**；某車之後可能二段左轉，沒有追蹤去重資料，不能叫獨立通行車輛數。

原數至相容展示檢查見[native_display_arithmetic_validation.csv](native_display_arithmetic_validation.csv)：878個一般層小時計算對上，190個與展示不同、116個NA。展示可能含其他車道，差異保留為範圍待審，沒有全部說成資料錯誤或把一般層加至對上。直接來源分層讀回與完整展示範圍資格分開。官方PCU獨立保存固定小時／PDF表頭及HTML座標證據；未恢復缺失公式、設係數、跨年換算或與輛數混合。跨站PCU合格代理仍未建立。

同年同窗的兩端平均、下游減上游及日期在[比較清冊](expanded_proxy_observation_comparisons.csv)。指定日不同，甚至同日也未證同步；中途未測支路不補0、不強制守恆，直進事件不冒充上游完整出口。五向matrix如EI116原生A→C是另一種範圍，未暗改為一般車道直進；因此不作相容端點。

## 4. 羅斯福路三條Recovery

**A 替代區段：** 19個機動車代理（18路口＋1圓環）逐年身分核對另列[清冊](roosevelt_all_proxy_identity_screen.csv)，另有行人2代理，不當車流。2024 I005是寧波西街，不能接成2025同站號的水源市場。封存EI071／I005／EI116後審查：I005→EI071北向約402.632m原邊可作小型車及普通機車一般直進代理，兩固定窗都可讀；中間EI116被明列為已審但原生matrix口徑不同的站，沒有說成沿途無調查。其餘年度／方向未強湊配對。[替代區段](roosevelt_alternative_segment_registry.csv)保留全部結果。

**B EI089分檔：** 四份簡圖／照片、方向、車道及禁轉另核對。A／C羅斯福、一般與公車專用道、二段式均分開；每一分檔具名一般層可作來源限定讀取，但兩分檔A/C計數線是否同一、互斥或交疊仍未解。沒有選一檔作唯一端點、不相加、不覆寫前輪失敗。[分檔Recovery](roosevelt_split_file_recovery.csv)保留48個分檔／方向／窗／指標列及原值。

**C 拓樸：** 原完整歷史PBF只讀抽取EI051／EI089附近880 highway Ways、60,565 bbox Nodes、31條restriction relations，含全部原tags／Node次序，SHA保留。區域原快取不是缺口唯一成因：完整局部資料的同名嚴格規則EI051→EI089仍無路徑，反向約1.033km可達。允許短無名secondary_link會得到約1.079km的拓樸候選，但**relation18331962明示229845407經244380402往23416672禁左**。若從viaNode開始最短路徑，會漏掉原進向轉換限制。因此連接邊只改善缺口原因辨識，未取得合法幹道進向或流量修復資格。其他via-way及條件限制保留待審；access=no連接道未使用。[三規則診斷](roosevelt_topology_gap_diagnostics.csv)、[逐relation](roosevelt_turn_restriction_review.csv)與原邊完整保存，人工待審沒有升格。

## 5. 路段站補充

先列兩年46筆metadata，再依封存只詳細解析A001大度、A019景美溪橋各兩年，計入4站年。原表是主幹道／匝道及進城／出城，車種分大客、大貨、砂石、小型、大型重型機車、機車、自行車。主幹道機車與重機／自行車不合併；與路口一般直進也不同。

**A001的07–09小型車與機車原數可重現固定小時展示**；例如113進城小型車3181+3035=6216事件／2h。17–19因原觀測從17:30起，欠17:00–17:30，保留NA，不改用17:30–19:30冒充。A019晨峰原15分鐘格與發布小時值存在未解差異，例如114出城原H37:H40合670，而表(主幹道)!AJ7為306；原值、PDF／HTML及差異均留存，未判定原因或修正。精確截面座標／里程都不足，箭頭台北↔淡水／新店不指定位置，因此**未新增已定位路段、未把數值賦予整條大度路或景美溪橋**。詳見[路段資格](road_section_survey_qualification.csv)。

## 6. 456里、前後比較及共用來源

{mdtable(summarysmall,['版本','階段','有向組','候選原線聯集km','正有效長里','非微小警示候選里'])}

原里界及effective／inclusive／精確共界政策不修補。全市原線聯集與逐里有效和不強迫相等，也不把原PBF代理路徑當SHP道路分母完全同物。小型車及機車各自列前輪／新增／聯集；原ATER-2未審機車，該層是NA，不是假0。新增13有向配對中兩車種與兩窗來源共有，不能算成四倍獨立道路。

[456里清冊](expanded_village_case_readiness.csv)含原MR及三道路長度、兩車種代理effective／inclusive／共界、全部來源SHA鍵、共享幹道／區段、日期、窗及微小片段。新增非微小幾何候選23里：{'、'.join(I['new_nonmicro_villages'])}。聯集40里分布9區；相對原大同／大安，新增行政區為{'、'.join(sorted(unionDistricts-oldDistricts))}。正有效長43里包含3個微小警示，全部仍列，不因小片段刪除證據。

以至少兩里相容的同一Urban有向區段計，**40個非微小候選中{overlap}里與其他里共用至少一個區段**；逐區段及原生來源依賴在[dependency registry](shared_corridor_dependency_registry.csv)。相同來源即使跨年窗、車種或道路版本也不重複當獨立觀測；此數不是統計有效樣本數。

## 7. 是否值得進入ATER-3？

**值得提出ATER-3的有限案例選擇方案，前提是學生接受「指定日尖峰、具名原生方向動作代理」的研究用途。** 新增地理範圍足夠提供選擇，但不保證代表性、獨立性、因果或事故暴露。若後半部必須是完整路段交通量、全車種事故率或全年暴露，現有資料仍不足。40個候選不是已核准40里，也沒有依事故或殘差選6–8里；ATER-3須另行授權。

正式阻礙見[問題清冊](unresolved_issue_registry.csv)：原生／截面範圍、普通機車旅次去重、EI089、NI034及原G2、方向／restriction資訊、異日與未測支路、路段晚峰、景美溪橋展示差異、非隨機抽樣及共享來源。UNRESOLVED不當CONTRADICTED；明確禁轉與算術失配有直接證據才列CONTRADICTED。

## 8. 重現、驗證與停止

主要順序：ater2b_screen.py → ater2b_freeze.py → ater2b_extract.py A → source_nodes／paths／qualify A → 原BatchA checkpoint → B → R／S → ater2b_supplement.py → ater2b_integrate.py → ater2b_delivery.py → ater2b_verify.py。PBF局部只由ater2b_pbf_local.py在原隔離osmium環境讀取，再執行ater2b_roosevelt_topology.py；來源影像審查人工記錄在evidence/manual_source_direction_review.json。來源欄位解析錯誤修正與早期資格歷史保留，不重寫前輪成果。全部依封存選樣重建應在另存副本同相對目錄進行，不覆寫此交付包。

[ATER2B_Review.ipynb](ATER2B_Review.ipynb)只讀保存CSV／地圖；[independent_verification.json](independent_verification.json)直接讀原OOXML、原Way／Node、預算、456里與舊expected SHA，沒有以actual覆蓋expected。[output_manifest.json](output_manifest.json)只封存本輪新檔。技術驗證不代替人工研究接受或地面真值。來源官方開放宣告、照片／第三方例外及OSM ODbL沿用保存證據，沒有新增再散布認證。

沒有外部取得、API、付費、聯絡、事故Outcome／殘差／配對、模型、MC、Bootstrap、流量預測、AADT、VKT、全年暴露或事故率。未修改原資料、成果、PROJECT、Git或正式進度。**有限45站年工作完成即停止；原Yellow／B維持，正式87%、P21 STOP保持，等待學生人工研究審查。**

![Urban前後資格](figures/Urban_surface_candidate_before_after.png)
'''
 (OUT/'ATER_2B_Completion_Report.md').write_text(report,encoding='utf-8')
 (OUT/'README.md').write_text('# ATER-2B 獨立有限資料工程\n\n先讀[完成報告](ATER_2B_Completion_Report.md)、封存protocol、未解問題與獨立驗證。45站年／47XLSX，8條新增測試保留6條有限原生代理，羅斯福另保留替代區段。CSV為UTF-8 BOM，list/dict欄為JSON；未知留空，0僅有限Pilot的資格／幾何盤點。禁止將原生事件或候選路徑當全車種／全年監測。\n\n保存結果審閱Notebook不重做來源／GIS／模型。來源／原研究只讀，所有程式輸出限定本包。正式87%，P21 STOP；等待人工研究審查。\n',encoding='utf-8')
 import nbformat as nb
 n=nb.v4.new_notebook();n.metadata.kernelspec=dict(display_name='DSSI Urban Crash',language='python',name='dssi-urban-crash')
 n.cells=[nb.v4.new_markdown_cell('# ATER-2B — 資料工程與資格審閱\n\n## Research Question\n既有本機調查能增加哪些具名原生方向活動代理與行政里候選？\n\n## Authors / Research Review\nCodex協助技術整理；學生、教授及全組研究審查待決。正式87%、P21 STOP。\n\n## Data Sources / Processing\n封存45站年、47XLSX及既有OSM。此Notebook僅讀本包保存結果，不讀事故、不重跑來源、GIS或模型。實際處理程式與SHA在報告／protocol。\n\n## Findings / Limitations\n新增6幹道＋羅斯福替代北向原生層；完整方向總流量仍未取得資格。原17候選擴40，尚未選最終案例。'),nb.v4.new_code_cell("from pathlib import Path\nimport pandas as pd\nfrom IPython.display import display, Image\np=Path.cwd()\nassert (p/'corridor_expansion_protocol.json').exists()\nfor file in ['expansion_before_after_comparison.csv','unresolved_issue_registry.csv']:\n    display(pd.read_csv(p/file,encoding='utf-8-sig'))"),nb.v4.new_markdown_cell('## Maps and Interpretation\n候選原生路徑與里effective長度，非監測路長、交通暴露或代表性認證。原機車未審層保留NA。'),nb.v4.new_code_cell("display(Image(filename=str(p/'figures/Urban_surface_candidate_before_after.png')))\ndisplay(Image(filename=str(p/'figures/羅斯福路_reviewed_corridor.png')))"),nb.v4.new_markdown_cell('## Reproducibility / Human Decision\n詳見ATER_2B_Completion_Report.md及原始來源清冊。禁止在本包覆寫重建；獨立驗證不等於研究接受。下一階段須由學生另行決策，完成後停止。')];nb.write(n,OUT/'ATER2B_Review.ipynb');print('Report/maps/notebook generated',len(figs))
if __name__=='__main__':main()
