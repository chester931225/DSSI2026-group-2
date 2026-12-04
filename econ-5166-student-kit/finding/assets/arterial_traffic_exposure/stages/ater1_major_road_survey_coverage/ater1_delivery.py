"""Readable ATER-1 report, six456-row tables, and executed saved-result notebook."""
from ater1_control import *
import pandas as pd,nbformat as nbf
def main():
 summary=pd.read_csv(OUT/'city_summary.csv');v=pd.read_csv(OUT/'village_coverage_inventory.csv',dtype={'village_id':str});r=pd.read_csv(OUT/'road_inventory.csv');types=pd.read_csv(OUT/'intersection_name_type_summary.csv');classes=pd.read_csv(OUT/'road_class_summary.csv');top=pd.read_csv(OUT/'top20_major_road_names.csv')
 now=datetime.now(ZoneInfo('Asia/Taipei')).isoformat();add=[]
 for (version,period),g in v.groupby(['version','period']):
  assert len(g)==456
  g.to_csv(OUT/f'{version}_{period}_456_villages.csv',index=False,encoding='utf-8-sig')
  orig=g.loc[g.original_base218];mask=(orig.any_direct_or_incident_potential_count>0)|(orig.unlocated_road_section_name_corridor_count>0)
  add.append(dict(version=version,period=period,original218_candidate_or_unlocated_section_name_villages=int(mask.sum()),denominator=218,qualification='BROADER_NAME_AND_GEOMETRY_POTENTIAL_ONLY_NOT_CONFIRMED_COVERAGE'))
 write('original218_broader_potential_summary.csv',add)
 def md(headers,rows):
  return '| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in rows)
 citytable=md(['版本／期間','道路家族／完整名稱','總長km','目錄＋方向路名：匹配數／比例','同名候選路長km／比例'],[[f'{x.version}／{x.period}',f'{x.road_family_count}／{x.exact_road_name_count}',f'{x.total_city_union_length_m/1000:.3f}',f'{x.metadata_expanded_family_names_in_survey}／{x.metadata_expanded_family_name_fraction:.2%}',f'{x.metadata_expanded_name_associated_length_m/1000:.3f}／{x.metadata_expanded_name_associated_length_fraction:.2%}'] for x in summary.itertuples()])
 ttable=md(['版本／期間','主×主','主×其他','非主','未解','全部路口站點代理'],[[f'{version}／{period}',*[f'{int(g.loc[g.name_screen_type==label,"site_proxy_count"].sum())}（{g.loc[g.name_screen_type==label,"fraction_all_intersections"].sum():.2%}）' for label in ['MAJOR_MAJOR','MAJOR_OTHER','NON_MAJOR']],int(g.loc[g.name_screen_type.str.startswith('UNRESOLVED'),'site_proxy_count'].sum()),int(g.all_intersection_site_proxies.iloc[0])] for (version,period),g in types.groupby(['version','period'])])
 vtable=md(['版本／期間','原218里：直接候選','相鄰原邊候選','兩者聯集','另有未定位路段同名潛力','加入同名路段的更寬候選聯集'],[[f'{x.version}／{x.period}',x.original218_direct_candidate_villages,x.original218_incident_edge_potential_villages,x.original218_any_direct_or_incident_villages,x.original218_section_name_only_potential_villages,next(z['original218_candidate_or_unlocated_section_name_villages'] for z in add if z['version']==x.version and z['period']==x.period)] for x in summary.itertuples()])
 classlabels={'motorway':'高速公路','motorway_link':'高速公路連接道','trunk':'重要幹道','trunk_link':'重要幹道連接道','primary':'一級主要道路','primary_link':'一級主要道路連接道','secondary':'secondary敏感度','secondary_link':'secondary連接道敏感度'}
 c=classes.loc[(classes.version=='base6')&(classes.period=='2024_2025_union')]
 ctable=md(['OSM類別','本地描述','線長km','有調查名稱之家族／全部','同名候選路長比例'],[[x.osm_class,classlabels[x.osm_class],f'{x.length_m/1000:.3f}',f'{x.metadata_expanded_names_in_survey}／{x.road_family_count}',f'{x.metadata_expanded_name_associated_length_fraction:.2%}'] for x in c.itertuples()])
 t=top.loc[(top.version=='base6')&(top.period=='2024_2025_union')]
 toptable=md(['排名','道路家族','路口','路段站','圓環','機動車調查站點代理合計','該名稱下主要道路線長km'],[[x.rank,x.road_family,x.metadata_expanded_intersections_site_proxies,x.metadata_expanded_road_sections_site_proxies,x.metadata_expanded_roundabouts_site_proxies,x.metadata_expanded_vehicle_site_proxies,f'{x.length_m/1000:.3f}'] for x in t.itertuples()])
 report=f'''# ATER-1 — 主要道路交通量調查覆蓋盤點

更新：{now}。獨立描述性盤點完成，待人工研究審查。

**六類原主要道路共106道路家族、135個完整路名、397.056km。兩年聯集的目錄＋基本方向路名涉及31家族（29.25%），對應119.454km同名候選線（30.08%）；這不是監測路長或合格流量覆蓋率。原218里有71里具直接／相鄰原邊候選；再加未定位路段站的同名走廊，寬鬆候選範圍為78里。已確認的實際調查站數及合格覆蓋率仍無法據此計算。**

## 1. 範圍、來源與口徑

只讀既有本機OSM、固定456里界、113／114清冊與前次候選／G1定位證據。[Protocol](ater1_protocol.json)在計算前固定來源SHA、類別及分母；[名稱補充說明](metadata_name_scope_addendum.json)另列如何使用清冊內現成的basic_direction_labels，沒有再解析交通量或下載資料。

原定義嚴格為motorway、motorway_link、trunk、trunk_link、primary、primary_link（base6）；plus_secondary8只額外加入secondary、secondary_link。原B3的secondary大群另含tertiary，但**本輪敏感度沒有加入tertiary**，也沒有回寫原主要道路定義。

原OSM快照2025-01-01T21:21:00Z固定供2024、2025及聯集比較，不能視為兩套年度道路網。長度用EPSG:3826平面線聯集；分隔雙向車道保留，非實體道路中心線／車道公里。全市用city union，逐里沿用原B3排除精確共界線的effective政策；里間微重疊、洞及原幾何不修補。對原B3逐里核對456里，218里正長度完全相同；最大長度差見[B3核對](B3_218_village_reconciliation.json)。全市線聯集與逐里有效和不是必然相同，分類／名稱之間亦可能有共線，不能任意把各列長度相加。

## 2. 名稱、幾何、定位與流量分四層

1. **名稱關聯**：NFKC、空白、臺／台正規化；精確完整路名與去除數字段號的道路家族分開，保留東西南北、橋、快速道路等字，不模糊比對或自造別名。
2. **幾何候選**：原取得稽核的平面交點，以及本輪原Node共享道路名、原拓樸physical_branch_count≥3的候選。平面相交不證實體路口；高架、匝道、grade及分支不確定性均保留。
3. **既有定位證據**：只攜入TV-P1已接受技術範圍中的9組G1操作性路口複合體，保留全部原Node與相容多里；不是官方座標、單一點或地面真值。本輪沒有新增定位核准。
4. **合格流量覆蓋**：沒有因此取得。實際已監測路長、真實已定位站數與合格流量覆蓋率全部保留NA，不能補0。

道路全名或同名家族被調查名稱提到時，確實可以計算其對應道路線長；它只是**名稱關聯候選路長**。不能把整條同名道路視為已監測，也不能由調查站數換算監測距離。

## 3. 清冊單位與年度聯集

保留原525份目錄分檔記錄，年度路口原記錄為208／225；原圓環5／4、路段23／23、行人18／19。另一層「站點代理」以類別＋實體站號（僅去掉路段站的年度後綴）＋完整原站名正規化建立：兩年度全部類別為251／266，聯集346；其中路口206／221，聯集300。分檔合併只為候選位置代理數，**沒有合併任何交通量**。

站號相同但完整站名不同分開保留，防止跨年站號錯接；同址卻改名或改站號可能仍重複計入。年度聯集不是兩年度相加，也不是已經地理去重的真實站點普查。原記錄與代理鍵逐筆列於[crosswalk](catalogue_record_site_crosswalk.csv)。

全類別名稱關聯含行人調查；機動車用途另排除行人並保留圓環、路口、路段分項。不得把行人站當作車流調查站。

## 4. 全市道路名稱及長度：三期間、兩版本

{citytable}

上表名稱欄採目錄站名＋同年度基本表方向路名。另在[全市摘要](city_summary.csv)保留較窄的目錄站名口徑及完整路名精確匹配。六類兩年聯集只用目錄站名時為28／106（26.42%）、118.755km（29.91%）；完整路名精確匹配為16／135、21.822km（5.50%）。加入已保存方向路名後為31／106與119.454km，顯示段號與命名口徑會改變盤點結果。

六類無名道路線聯集64.167km；八類無名線75.944km。無名道路不在「有名稱道路數」分母，但納入總路長分母；不能把無名匝道自動分配給鄰近主線名稱。表中精確路名數也不表示實體道路條數。

## 5. 逐道路路口／路段站與前20道路

[road_inventory.csv](road_inventory.csv)按版本×期間×道路家族列全體道路；同時列原完整名稱、OSM類別、線長、目錄及方向名稱證據、路口／路段／圓環／行人代理數及來源鍵。每條路可有多種OSM類別；某名稱只在很短一段為主要道路，不能把同名調查站全部判為位於那一段。

下表為六類兩年聯集、目錄＋方向路名口徑，以機動車調查代理總數排序（同分按路口數、路名）；**是按名稱出現的站點代理數，不是已確認定位在主要道路線段上的站數**。兩年度與敏感度各自前20亦列於[top20清冊](top20_major_road_names.csv)，較窄站名排序另存[top20_catalogue_name_only.csv](top20_catalogue_name_only.csv)。

{toptable}

## 6. 路口交會分類

以下採**道路家族名稱篩查**：全部道路名已匹配且至少兩個家族時，至少兩個家族在市內有選定類別線為主×主；恰一個為主×其他；零個為非主。不足兩名或有未匹配名保留未解。三名以上含兩個主要名者歸主×主，另有其他分支不會被忽略於逐站證據。

{ttable}

比例分母包含所有路口代理及未解，不把未解當非主要，也不因NA縮小總分母。道路家族會沿線改變OSM等級，以上不是已確認的局部道路交會類型。原Node候選的當地類別／分支與候選是否一致，另列[逐站交會證據](intersection_type_evidence_registry.csv)；缺Node或候選不一致仍未解。圓環及行人調查未混入本表。

## 7. 456里與原218里：潛力是候選證據

[長表](village_coverage_inventory.csv)為456里×3期間×2版本共2,736列，另提供六份各456列的CSV。每里含原六類218旗標、選定道路effective／inclusive／共界長度、目錄同名線聯集比例、原Node與平面交點候選代理數、既有G1相容範圍、相鄰邊候選數及未定位路段站同名走廊。補充方向路名的逐里名稱長度為**按家族加總**，可能跨名共線，另標明不得拿它當聯集監測比例。

「相鄰區段潛力」僅操作化為：未確認路口候選原Node，沿相同調查路名且屬所選類別Way相接的一條原始Node–Node邊。保留兩端與way ID；不是下一個實體路口間全路段，也沒有估計或插補交通量。分別報PBF原邊線聯集及與SHP主要道路幾何精確共同部分，未用buffer擴長或吸附。

{vtable}

六類聯集的71／218=32.57%是「有候選或原邊證據的里比例」。14里有未定位路段站同名走廊，與71有重疊，寬鬆聯集78／218=35.78%；它更不能稱已監測。六類聯集原218里中9里與既有G1複合體相容，這是相容里數而非9個已確認官方站。其餘沒有候選的里不能認定真實沒有調查。

六類候選相鄰原邊全市聯集約5.196km，與SHP主要道路精確共同線約5.018km；差異列在全市表，沒有用精度網格或擴張buffer強迫相等。名稱119.454km與相鄰候選邊5.018km是完全不同證據，兩者都不是監測路長。

## 8. 高速公路、重要幹道、一級主要道路及連接道

下列中文僅對應OSM分類，不是臺灣法定道路等級或已驗證交通功能。採六類兩年聯集、目錄＋方向名稱口徑。

{ctable}

motorway_link未有同名調查證據，其名稱關聯長度0是本清冊與名稱規則的觀測結果；實際監測覆蓋仍NA。primary名稱關聯比例較高，不能推論其交通量代表性較高；同名道路的主線／連接道／非主要段必須分開。

## 9. secondary敏感度

加入secondary及secondary_link後道路聯集754.310km、202家族／297完整名稱、383里有正長度。兩年聯集的已保存調查名稱涉及102／202（50.50%）、同名候選線441.911km（58.58%）。原218里的候選／原邊範圍為138里，加入未定位路段同名範圍則149里；這些增加來自放寬分類與候選關聯，**不是新增實際監測或證明原六類定義錯誤**。

[secondary比較表](secondary_sensitivity_comparison.csv)保留原目錄口徑的差異；[city_summary.csv](city_summary.csv)同時列擴充方向路名口徑。所有原研究定義及B3資料不變。

## 10. 空間分布圖與使用界線

共12張無網路底圖地圖，索引見[figure_registry.csv](figure_registry.csv)：每個版本／期間各一張道路名稱＋原Node候選圖、一張四面板456里圖。橘色整段同名線只是名稱關聯；藍點為未確認原Node候選，不是新的調查座標。逐里無主要道路分母時比例為NA，以灰色斜線呈現，未補0。

![六類兩年聯集名稱與候選](figures/base6_2024_2025_union_road_names_and_candidates.png)

![六類456里潛在關聯](figures/base6_2024_2025_union_village_potential.png)

## 11. 品質、驗證與重現

本輪使用原取得清冊，即使下載未全成功也保留來源記錄；名稱／站點數不代表數值完整或流量可用。道路名錯字、圓環名、橋名與別名未自動更正；使用方向路名的補充證據另有來源列。平面交點、原Node、高架分層與路口複合體不能互相替代。全市927筆原Node候選及2,327筆相鄰原邊來源記錄均保留，重複來源不當不同實體車流。

曾在final表前遇GEOS混合點線結果的維度例外，按原線長政策只取交集中的線元件後繼續；不修原幾何、不改精度、不放寬門檻，工程紀錄在[processing_attempt_log.json](processing_attempt_log.json)。中斷後確認原背景程序已完成，未重跑已完成盤點。

重現程式順序：ater1_control.py（只首次建立protocol）→ater1_inventory.py→ater1_metadata_names.py→ater1_maps.py→ater1_delivery.py→ater1_verify.py。請在同樣相對結構的獨立副本重建；主盤點程式已有完成檔時拒絕覆寫。所有新檔均在本獨立暫存目錄，舊檔不改。保存結果可用[ATER1_Review.ipynb](ATER1_Review.ipynb)乾淨kernel讀回，不觸發GIS或來源重算。

獨立驗證檢查原輸入SHA、原B3的456里與218旗標、原清冊代理鍵／年度聯集、各期分母、road／class／village數值與NA界線、地圖與Notebook保存輸出，結果見[independent_verification.json](independent_verification.json)。[output_manifest.json](output_manifest.json)僅封存本輪新交付，不替換任何原研究seal。SHA與數值核對不認證地面真值或實際流量覆蓋。

**沒有新增下載、事故Outcome讀取、交通量預測／實證模型、AADT、VKT或流量估計；未更動原資料、PROJECT、正式進度或Git。正式87%，P21 STOP維持。ATER-1完成後停止，等待人工研究審查。**
'''
 (OUT/'ATER1_Major_Road_Survey_Coverage_Report.md').write_text(report,encoding='utf-8')
 # Teacher template structure, saved-result review only, explicit isolated temp scope.
 protocol=read(OUT/'ater1_protocol.json');ins='\n'.join(f"- `{p}` — SHA256 `{meta['sha256']}`" for p,meta in protocol['inputs'].items())
 nb=nbf.v4.new_notebook();nb.metadata.kernelspec={'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'}
 nb.cells=[nbf.v4.new_markdown_cell(f'''# README

- **Author**: Codex（技術協作；學生人工審查待決）
- **Created At**: 2026-12-04
- **Last Modified At**: 2026-12-04

## What does this file do?

ATER-1固定OSM／456里與113–114清冊的保存結果審閱。主計算已由相鄰明示程式完成；本Notebook不重跑GIS、模型或流量。

## What does this file take?

{ins}

## What does this file output?

本獨立暫存包CSV、GPKG、12張PNG與報告的保存讀回；不寫正式資料。CSV未知純量為空，陣列／字典為JSON。456里×3期間×2版本長表2,736列；每期每版各456列。pipeline與欄位定義見完整報告。

## How should this file be run?

Mode A，原DSSI Python乾淨kernel；只驗來源SHA及讀回保存結果，不寫來源。不從這份審閱Notebook宣稱Full rebuild。'''),
 nbf.v4.new_code_cell("from pathlib import Path\nimport json,hashlib,pandas as pd\nfrom IPython.display import display,Image\nOUT=Path.cwd()\nassert (OUT/'ater1_protocol.json').is_file()\nROOT=OUT.parents[2]\np=json.loads((OUT/'ater1_protocol.json').read_text('utf-8'))\nfor rel,meta in p['inputs'].items():\n    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==meta['sha256'],rel\nprint('Input identities verified; no producer, GIS, network or model calls.')"),
 nbf.v4.new_markdown_cell('## Processing and saved-file verification\n\n原source→明示producer→本包CSV／GPKG／圖，全部在報告和Protocol列明。以下僅讀保存檔，不把同名線當實際監測。'),
 nbf.v4.new_code_cell("s=pd.read_csv(OUT/'city_summary.csv')\nv=pd.read_csv(OUT/'village_coverage_inventory.csv',dtype={'village_id':str})\nassert len(v)==2736\nassert (v.groupby(['version','period']).size()==456).all()\nassert v.qualified_flow_coverage_fraction.isna().all()\ndisplay(s[['version','period','road_family_count','total_city_union_length_m','metadata_expanded_family_names_in_survey','metadata_expanded_name_associated_length_fraction','original218_any_direct_or_incident_villages']])\nprint('Matched-name line fraction is a candidate association, not measured flow coverage.')"),
 nbf.v4.new_code_cell("display(pd.read_csv(OUT/'intersection_name_type_summary.csv'))\ndisplay(pd.read_csv(OUT/'road_class_summary.csv'))"),
 nbf.v4.new_code_cell("top=pd.read_csv(OUT/'top20_major_road_names.csv')\ndisplay(top.loc[(top.version=='base6')&(top.period=='2024_2025_union'),['rank','road_family','metadata_expanded_intersections_site_proxies','metadata_expanded_road_sections_site_proxies','metadata_expanded_vehicle_site_proxies']])"),
 nbf.v4.new_code_cell("for version in ['base6','plus_secondary8']:\n    for kind in ['road_names_and_candidates','village_potential']:\n        display(Image(filename=str(OUT/f'figures/{version}_2024_2025_union_{kind}.png'),width=900))"),
 nbf.v4.new_markdown_cell('## Results and limitations\n\n六類218里旗標維持。名稱關聯、幾何候選、原G1複合體與合格流量覆蓋分開；未知不補0。沒有新增交通量／事故模型或推論。完整數字以CSV及報告為準，正式87%、P21 STOP保持，等待人工研究審查。')]
 nbf.write(nb,OUT/'ATER1_Review.ipynb')
 (OUT/'README.md').write_text('# ATER-1 主要道路調查盤點\n\n先讀 [完整報告](ATER1_Major_Road_Survey_Coverage_Report.md)及 [全市摘要](city_summary.csv)。[逐道路](road_inventory.csv)、[456里長表](village_coverage_inventory.csv)、[前20道路](top20_major_road_names.csv)和12張圖均屬候選／名稱關聯盤點，非實際監測覆蓋。另有六份每期每版456列CSV。\n\n本機Python程式及保存結果Notebook在此目錄；輸入SHA在Protocol。CSV UTF-8 BOM，未知空值不補0。原定義base6不變，plus_secondary8只為敏感度；正式87%、P21 STOP保持。等待人工研究審查。\n',encoding='utf-8')
 print('Report and review notebook prepared')
if __name__=='__main__':main()
