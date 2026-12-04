"""Write bounded TV-P1R qualifications and report from saved local evidence."""
from semantics_control import *
import collections
def rows(name):return list(csv.DictReader((OUT/name).open(encoding='utf-8-sig')))
def run():
    import json,re
    from semantics_review import resolved,cn
    s=read(OUT/'evidence/summary.json');d=read(OUT/'evidence/deep_summary.json')
    # Clarify early draft wording after direct113 footer evidence was discovered.
    for name in ['official_aggregation_mapping.csv','aggregation_reconstruction_validation.csv']:
        a=rows(name)
        raw_index={(r['source'],r['cell']):r for code in ['EI127','EI017','EI089'] for r in read(OUT/f'evidence/{code}_raw.json')}
        supplemental=rows('source_PCU_reconstruction_validation.csv')+rows('raw_to_official_class_total_validation.csv')
        metacache={m['source']:m for code in ['EI127','EI017','EI089'] for m in read(OUT/f'evidence/{code}_metadata.json')}
        workcache={k:read(OUT/'evidence/workbooks'/str(m['key']+'.json')) for k,m in metacache.items()}
        for r in a:
            if r.get('NA_reason','').startswith('PCU coefficients/formula not preserved'):
                r['NA_reason']='No saved aggregation formula. Same-file113 coefficient/adjustment checks are in source_PCU_reconstruction_validation.csv;114 and positive-bus conversion remain unresolved where no explicit coefficient is saved.'
            if r.get('source_sheet')=='調查':
                rawcells=json.loads(r.get('source_cells') or '[]')
                r['header_ranges']=list(dict.fromkeys(h for c in rawcells for h in raw_index.get((r['source_file'],c),{}).get('header_ranges',[])))
                if r.get('coefficient_evidence'):r['header_ranges']+=['D140:L142','N140:N142','B135:S138']
            else:
                rawcells=json.loads(r.get('source_cells') or '[]');sn=r['source_sheet'];sh=workcache[r['source_file']]['sheets'][sn];u=metacache[r['source_file']]['display_layouts'][sn]['unit_row']
                r['header_ranges']=list(dict.fromkeys(h for c in rawcells for h in [resolved(sh,re.match('[A-Z]+',c)[0]+str(u-2))[1],re.match('[A-Z]+',c)[0]+str(u-1),re.match('[A-Z]+',c)[0]+str(u)]))
            r['counting_scope']={k:r.get(k) for k in ['source_sheet','display_sheet','approach','movement','vehicle','start','end','kind']}
            if not r.get('definition_evidence'):r['definition_evidence']=r.get('coefficient_evidence') or 'Direct saved native multi-level header + named official class total; no universal vehicle taxonomy inferred'
            if name=='official_aggregation_mapping.csv':r['additional_validation_ids']=[q['id'] for q in supplemental if q['id'].startswith(r['id']+'|')]
        table(name,a)
    qualifications=[]
    items=[
      ('A','官方展示交通活動／完整取用','PARTIAL','具名表格、時窗及原生車種欄可追溯；部分原生欄可完全重現。全部車道／分類及計算公式尚非完整認證。','official_aggregation_mapping.csv'),
      ('A.native','已逐格重現的官方原生車種欄','CONFIRMED','僅限 validation arithmetic=CONFIRMED 的特定檔案、欄、方向及窗；不擴張成完整路口總量。','aggregation_reconstruction_validation.csv'),
      ('B','明確進口截面交通量','PARTIAL','簡圖箭線及方向欄支持入口動作；沒有完整標示調查員截面／分流點與所有車道互斥計數線。不得稱已認證唯一入口總量。','lane_scope_registry.csv'),
      ('C','原生車道及轉向動作','CONFIRMED','有原生多層表頭、15分鐘原始數字及相容小時核對；僅來源標籤定義的事件計數，空白另列。','native_field_semantics_registry.csv'),
      ('D','不重複獨立通行車輛','UNRESOLVED','沒有車輛ID、二段式跨進口追蹤或截面去重規則；不由算術或兩表同名推定。','motorcycle_two_stage_review.csv'),
      ('E','原生分層計數','CONFIRMED','保留同檔、原方向、車道、動作、車種與非重疊15分鐘的完整有值層；不合併未證互斥的層。','native_cells.csv'),
      ('F.read','官方PCU展示值讀取','CONFIRMED','原PCU欄、圖上PCU/HR單位及HTML／PDF展示可對照；這是取得官方數字，不認證當量模型。','pdf_display_validation.csv'),
      ('F.convert','由原始車輛重建官方PCU','PARTIAL','113同檔保存當量表及調整數值，僅適用可讀完整層；114相同證據缺漏，公車正量缺明示係數者不換算。','source_PCU_reconstruction_validation.csv'),
      ('PROPORTION','特定車種比例與合法分母','PARTIAL','可界定官方大型／小型／機車列示分類的數值分母；大型合計可含另列公車，機車二段另列。不是所有獨立車輛的互斥構成。','official_percentage_closure_review.csv'),
      ('FULL','完整路口互斥總量','UNRESOLVED','未證所有車道、二段式、出入口及分檔互斥與完備；不產製新路口合併總量。','unresolved_definition_registry.csv'),
      ('YEAR','兩年度一致定義','PARTIAL','同原生標籤、分檔及共同15分鐘可定位；日期、表單空白／0、PCU保存及實體截面不同層次，不能稱年度趨勢。','cross_year_definition_review.csv'),
      ('TRANSFER','推廣其他同類型表單','UNRESOLVED','8表單已見一般／特殊車道、隱含公車彙入、缺失當量註記及多分檔差異；不能自動推及其他站。','lane_scope_registry.csv')]
    for station in ['EI127','EI017','EI089']:
        for metric,target,status,why,evidence in items:qualifications.append(dict(station=station,metric=metric,target=target,qualification=status,scope=why,evidence=evidence,annual_exposure=False,unique_vehicle_claim=False))
    qualifications.extend([
        dict(station='EI017',metric='SLOW_ADD',target='主表與表(慢)互斥可相加',qualification='CONTRADICTED',scope='36個配對中主表=一般+右側展示值；原註記明示A包含寧夏路。相加會重複納入右側。',evidence='EI017_main_slow_overlap_validation.csv'),
        dict(station='EI089',metric='SPLIT_IDENTICAL',target='兩分檔同一口徑可互換',qualification='CONTRADICTED',scope='B/D有效入口及禁轉／單行註記不同，且共同數值格並非全部相同。',evidence='split_file_overlap_review.csv'),
        dict(station='EI089',metric='SPLIT_DISJOINT',target='兩分檔互斥或可去重合併',qualification='UNRESOLVED',scope='A/C有同標籤同窗數值，沒有觀測截面及車輛追蹤規則，既不能相加也不能按相似值去重。',evidence='split_file_overlap_review.csv')])
    table('traffic_metric_qualification.csv',qualifications)
    issues=[
      ('U01','UNRESOLVED','公式未保存','8份XLSX與34個HTML工作表未見交通量計算公式；VML圖形公式不是交通計算。','evidence/*_metadata.json','可保留已核對欄；不可宣稱完整恢復原計算程式'),
      ('U02','PARTIAL','PCU年度證據不對稱','113調查!D142:L142、N140:N142及Q135:S138有原表當量／調整；114同處無保存。','source_PCU_coefficient_registry.csv','不得把113係數直接移植114'),
      ('U03','UNRESOLVED','公車當量','公車為獨立原生欄；沒有明示公車專屬PCU係數。','bus_large_vehicle_review.csv','正公車量的換算保留NA，不自設等同大型車'),
      ('U04','UNRESOLVED','機車二段與直進交疊','圖註指機車二段式左轉；沒有ID或兩階段跨方向追蹤規則。','motorcycle_two_stage_review.csv','另欄列示，不附加到獨立車輛數'),
      ('U05','UNRESOLVED','實體入口截面','照片／箭線不能完整指定調查員計數線、滑流道與分隔交會的唯一歸屬。','lane_scope_registry.csv','可描述原方向動作，不稱已認證完整截面總量'),
      ('U06','PARTIAL','空白與原始0','HTML常把XLSX明示0格式化為短橫；原始空白不等於0。基本表部分入口顯示0而主表留空。','html_worksheet_validation.csv','以OOXML原始值區分；禁止用HTML短橫一律設NA或0'),
      ('U07','CONTRADICTED','EI017主慢表互斥假設','原註記及36個相容窗支持右側為主表子範圍。','EI017_main_slow_overlap_validation.csv','不得再次加入表(慢)'),
      ('U08','UNRESOLVED','EI089分檔交疊','同名同日A/C同窗有值，兩分檔B/D入口與禁轉規則不同。','split_file_overlap_review.csv','不產生分檔合併總量'),
      ('U09','CONTRADICTED','獨立四捨五入百分比假設','部分機車比例與各類獨立round差1pp；194個有值比例列都加總1。','official_percentage_closure_review.csv','閉合殘差算式相容，但未恢復官方公式；不稱來源錯誤'),
      ('U10','CONTRADICTED','先合車道再四捨五入PCU假設','113 EI017 A右轉兩格差1 PCU；按各車道相同來源當量分開round再加相容。','PCU_rounding_scope_review.csv','只證算術次序差異，原單次round失配保留，不調係數'),
      ('U11','UNRESOLVED','尖峰選取演算法','原表有尖峰標籤，未保存完整選窗公式。滑動小時會共享15分鐘。','official_aggregation_mapping.csv','重現原標籤窗，不重選最大值，不把重疊小時相加'),
      ('U12','PARTIAL','PDF PHF文字擷取','54列PHF文字小數位置擷取受版面影響，其他列示數字仍可順序核對。','pdf_display_validation.csv','不把版面擷取問題當成PCU／車輛原值錯誤'),
      ('U13','PARTIAL','日期星期衝突','113 EI089(1)日期為2024-05-23週四，印刷星期Wed；(2)為Thu。','source_inventory.csv','保留原標籤與日曆星期，不修原檔'),
      ('U14','UNRESOLVED','跨年度代表性','兩個指定日與四小時尖峰，不是年度交通抽樣。','cross_year_definition_review.csv','只能觀測日差異，不作全年暴露或年度趨勢'),
      ('U15','UNRESOLVED','其他表單推廣','未檢查其餘18份Pilot表單，本輪不授權擴張。','semantics_review_protocol.json','不得自動修復原Pilot或擴站')]
    table('unresolved_definition_registry.csv',[dict(id=i,status=st,issue=issue,evidence_description=desc,evidence=ev,consequence=con) for i,st,issue,desc,ev,con in issues])
    inventory=[]
    for r in records():
        for rel in r['saved_paths']:
            inventory.append(dict(station=r['physical_station_code'],year=r['year'],part=r['station_id_raw'],path=rel,sha256=sha(SRC/rel),bytes=(SRC/rel).stat().st_size,original_dates=r['dates'],weekday_conflicts=r['printed_weekday_conflicts'],local_only=True))
    table('source_inventory.csv',inventory)
    save('evidence/visual_review.json',{'reviewer':'Codex assisted visual review; not student or field validation','source_contacts':['../traffic_volume_pilot_1/evidence/geography/TVP1-05_source_contact.png','../traffic_volume_pilot_1/evidence/geography/TVP1-04_source_contact.png','../traffic_volume_pilot_1/evidence/geography/TVP1-01_source_contact.png'],'new_full_graph_views':['113_EI127_graph.png','113_EI017_graph.png','113_EI089(1)_graph.png','113_EI089(2)_graph.png'],'scope':'Contacts include both years diagrams and selected embedded photos; no claim every embedded object independently field-validated. Numeric34 worksheet HTML exports and selected PDF tables read separately.','findings':['EI127 has separate inbound turn boxes and outbound sums; B evening restriction in source','EI017 right-side Ningxia traffic is a subset stated in notes','EI089 B/D active inbound branches reverse between parts, A/C repeat source-labelled observations; no observer cross-section rule establishes union']})
    save('review_stop_decision.json',{'decision':'B_BOUNDED_LOCAL_DESCRIPTION_WITH_OFFICIAL_DISPLAY_READBACK','worth_further_research_without_new_data':'Yes only for fixed-file, native lane/movement strata and qualified official display activity on original observed dates/windows. No full intersection expansion or accident/exposure branch qualification.','C_qualified':False,'reason':'PCU annual definition gap, unspecified bus coefficient, physical cross-sections, two-stage and split overlap unresolved','original_TV_P1':'Yellow unchanged; student accepted historical technical delivery','automatic_original_Pilot_repair':False,'formal_progress_percent':87,'P21_STOP':True,'stop':True,'human_review':'pending for TV-P1R'})
    pcu=rows('source_PCU_reconstruction_validation.csv');rn=rows('PCU_rounding_scope_review.csv')
    rmatch=sum(float(r['difference'])==0 for r in rn if r['difference'])
    counts=[]
    for c in ['EI127','EI017','EI089']:
        v=[r for r in rows('official_aggregation_mapping.csv') if r['station']==c]
        counts.append('| '+c+' | '+str(sum(r['arithmetic']=='CONFIRMED' for r in v))+' | '+str(sum(r['arithmetic']=='UNRESOLVED' for r in v))+' |')
    report=f'''# TV-P1R — Bounded Traffic Count Semantics Review

更新：{datetime.now(ZoneInfo('Asia/Taipei')).isoformat()}。技術完成，待學生人工決策。

**建議採 B 型有限保留：這批本機資料仍值得做特定調查日、原生車道／轉向及已核對官方展示的局部描述；尚不值得擴展為完整路口交通量研究。沒有達到 C 的完整口徑條件，不自動修復原 Pilot。** 獨立車輛未知不會使全部官方數字或原生事件失效。原 TV-P1 Yellow、12組／24站年、失敗與門檻完全保留；正式87%，P21 STOP保持。

## 1. 授權、順序及來源

學生接受原 TV-P1 技術與 Yellow，本輪只用 EI127、EI017、EI089，113／114共6站年、8份XLSX與原PDF／HTM附件。[Protocol](semantics_review_protocol.json)先綁定24個主檔與原兩包Manifest，才詳細處理。三個案例順序封存於 evidence/*_gate.json；EI127有可追溯的原生及相容展示證據才進EI017，再進EI089。沒有重選樣、失敗替換或擴至26表單。

[來源清冊](source_inventory.csv)保留原路徑、SHA及日期。原檔仍在前次取得目錄；本包保存8份完整OOXML解析、34份HTML工作表格、PDF表格及必要圖像證據，不修改來源。來源權利沿用已保存的官方宣告及照片／第三方等例外；本輪無新增取得或再散布認證。

## 2. 六個指標分開判斷

| 指標 | 結論 | 可用範圍與限制 |
| --- | --- | --- |
| A 官方展示交通量 | PARTIAL；已核對具名原生欄可CONFIRMED | 可讀回相容來源欄；不能把所有展示都叫同一個原始車輛總量 |
| B 明確進口截面量 | PARTIAL | 箭線與方向支持入口動作；實際計數線、所有車道完備性未完全標定 |
| C 車道／轉向計數 | CONFIRMED於完整原生層 | 原方向、原車道、原動作及原車種，不附加唯一車輛意義 |
| D 獨立通行車輛 | UNRESOLVED | 二段式、出入口及EI089分檔未有車輛追蹤與去重定義 |
| E 原生分層計數 | CONFIRMED於有值欄與完整窗 | 空白保留；不同層不因可讀就可互加 |
| F 官方PCU | 展示讀取CONFIRMED；原數換算PARTIAL | 113有部分直接當量證據；114缺同檔證據，正公車量缺明示係數者不換算 |

逐站、逐用途資格列在[traffic_metric_qualification.csv](traffic_metric_qualification.csv)。CONFIRMED範圍限各列所寫定義與數值證據，不涵蓋完整路口、年度暴露或因果。UNRESOLVED不是0，也不是CONTRADICTED。

## 3. Step A：EI127基本案例

原表方向A/C為陽光街兩側，B/D為瑞湖街兩側。基本!B24明寫**B方向**17:00–19:30往南時段性單行（假日除外）。這個原文方向優先於舊Pilot敘述；本輪不回寫舊報告。傍晚B方向主表留空，基本摘要K22卻印0，不能拿這個摘要0填補原始空白。照片與圖示可供道路布局審閱，不證明完整調查截面。

兩年共378個原生展示格由完整15分鐘原數完全重現。例如113 A07–08一般左轉小型車51、機車45及大型車0都有相應原格。這建立有研究意義的原生轉向活動指標，通過繼續審查的門檻。

**基本表的「交通量」不能直接當作原始輛數。** 113 A晨峰08–09的表!W35/Y35/AA35為8／202／407，三個列示類別合617；表!AC35及基本!K15均為403，圖上單位明寫PCU/HR。這是官方PCU摘要連接，不是403輛獨立車輛。

## 4. Step B：EI017特殊車道

基本!B26說「A方向包含往寧夏路的車流量」，B27說A劃分島外側右轉為往寧夏路車流。表(慢)!B1題名也明示往寧夏路。這是站點特定範圍證據，不是通用表名規則。

113 A07–08小型車右轉：一般O5:O8為30，右側Y5:Y8為37，表!R10為67；表(慢)!S11為37。**36個相容配對全部主表=一般+右側，因此表與表(慢)不能再相加。** 不依流量大小挑案例或時窗。

大型車「合計」另有分類問題。113 D07–08表!D25/K25/Q25為2／5／10，合17；表!W25卻為86。原調查另列公車69，17+69=86。這類正公車彙入的候選原數核對共60格相符（涵蓋本輪適用表單）。所以大型車動作欄與大型車合計不能只靠相同中文標籤視為完全同口徑；EI089有公車專用道明文，EI017 D的實際車道歸屬不能沿用該站的聲明。

## 5. Step C：EI089多分檔

兩分檔都可各自讀回相容的官方原生數字，仍不產生合併量。(1)B為有效入口、D往北單行；(2)D為有效入口、B往南單行，A/C的禁轉註記也不同。圖上的進口動作盒與對側出口彙流盒不能當獨立車流相加。照片／同名簡圖不提供觀測截面去重規則。

兩年度同標籤同窗共有1,776組兩邊都有數字，783組相等、其餘不同。這是數值比較，**不是783輛或783個重複事件**；相近數值不能證明同車，差異也不能證明互斥。兩分檔互換假設CONTRADICTED；互斥、互補與實際交疊關係UNRESOLVED。[逐格分檔清冊](split_file_overlap_review.csv)合併總量全留空。

113 (1)日期為2024-05-23，日曆為週四而原印Wed；(2)印Thu。保留原標籤及衝突，不修來源，也不把兩個格式的同一衝突當成兩次調查。

## 6. PCU、機車二段與比例

8份XLSX及34份HTML工作表未保存交通量計算公式。OOXML公式、cache型別、合併範圍與樣式均留存；HTML的VML圖形公式不當作交通量公式。不能因此說完全沒有定義證據：**113調查!D142:L142直接保存左／直／右的大型、小型、機車當量；N140:N142保存機車比例調整文字，Q135:S138有原保存調整值。** 114相同位置沒有這些資料；不跨年套係數。

只用同檔原保存當量及調整值，候選單次round換算有161格一致、2格不一致、449格NA。NA包括114缺明示係數、原數不完整或公車正量無明示係數，沒有自設任何公車係數。兩個失配都是113 EI017 A右轉（表!T10、T40），各差1 PCU；分車道用相同來源當量先round再加則相容，屬彙總／四捨五入次序的算術證據。所有可算的分車道順序檢查中{rmatch}格相符；原單次round兩個失配照留，不宣稱恢復了缺失公式。[當量來源](source_PCU_coefficient_registry.csv)、[換算](source_PCU_reconstruction_validation.csv)、[次序比較](PCU_rounding_scope_review.csv)。

機車二段有直接圖註，與普通機車另欄。例113 EI127 B08–09普通左／直／右230+401+40=671，官方機車合計671，二段另列1；不能再把1加成672個獨立車輛。這只確認官方列示方式，仍不知道二段事件對應哪個先前直進或相鄰進口。

官方大型／小型／機車比例194個有值列都加總1；部分機車比例與三類各自獨立round差1pp。閉合殘差算式相容，卻不是已恢復官方公式。可保留原百分比及其列示分類分母；不得把它稱為含所有車種的唯一車輛互斥組成，也不把PCU轉向比當輛數比例。

## 7. 數值核對、完整性與NA

| 案例 | 原數→原生小時／尖峰格完全一致 | 其餘映射格NA／待另核對 |
| --- | ---: | ---: |
{chr(10).join(counts)}

此表含每個來源展示欄（含空白、PCU、比例與合計），NA不是下載或擷取失敗率。共424個原生表頭、27,136原格，數字7,374格（明示0為3,757）、空白19,762；沒有把空白變0。原數至原生展示1,668格一致、無數值失配；另有原數至候選官方類別合計504格一致、108格NA。各結果共享來源，不能相加成獨立驗證次數。

每項保存source SHA、工作表、原格與數值、表頭範圍、窗、候選範圍、展示／重現／差、NA及六個分開資格。部分彙總另用已發布展示數字核對，不冒充全部由raw獨立重建。比值、PCU與公式缺漏都分開記錄。

HTML共{sum(s['html'].values()):,}個非空保存格全部在相同座標下對上原值或有來源樣式支持的日期、百分比、短橫等格式。3,361個原始0在HTML印短橫，有原樣式零值段直接支持；這不適用於原空白。PDF244個展示列中190列全部數字順序相符，54列排除PHF版面擷取後相符；PDF合併欄的順序核對不等於獨立辨認每個來源格。圖中212個入口／動作PCU位置完成明示對應，其餘582個數字（出口、比例、車道等）保留原值及未完整映射原因，不以數值相同硬配。

兩年同標籤且兩邊有值的共同15分鐘原格：EI127為569、EI017為752、EI089為1,776。只能在同檔／分檔、同方向／車道／動作／車種及共同窗比較原生觀測。滑動一小時與固定小時共用原15分鐘，不互加。只沿用原印尖峰窗，沒有另選更有利的尖峰、乘6／365或補缺時段。

## 8. 若不再取得其他資料，是否值得投入？

**值得有限局部描述，不值得繼續追求完整路口、全年或事故暴露用途。** 有直接原生定義的車道／轉向計數和相容官方展示是真實可用的資料層；D未知不否定C/E或已核對的A/F讀取。相反地，數字對上也不能補出計數線、獨立車輛、分檔互斥或年度代表性。

未來若學生另授權，最多可先在這8份固定表單整理具名原生層、官方展示、113當量證據與未解項，作資料限制或局部描述；每張表必須保留公車／車道／二段式／日期差異。這是建議，**本輪沒有修復或重跑原Pilot**，也沒有推廣程式至其他表單。不具C要求的一致完整計數定義，不提出直接擴至全路口的承諾。若研究目的必須是完整互斥入口或唯一車輛，現有資料下應停止該用途。

15項問題列於[unresolved_definition_registry.csv](unresolved_definition_registry.csv)，其中明確反例與資料不足分開；不把UNRESOLVED當CONTRADICTED。工程能改善來源對應與格式解析，不能恢復未測日期、車流軌跡或抽樣代表性。

## 9. 重現、保護及停止

程式依序為 semantics_control.py → semantics_review.py EI127 → EI017 → EI089 → semantics_supplement.py → semantics_deep_checks.py → semantics_delivery.py → semantics_verify.py。原環境Python、zip/XML、BeautifulSoup、PyMuPDF；無Excel啟動／公式或巨集執行，無新安裝與網路。重建應在另存副本、同樣兄弟來源目錄結構中進行；不要覆寫此交付包或呼叫原TV-P1的producer。既有輸出可只執行最終只讀驗證（它只更新本包驗證與Manifest）。

初期解析器漏讀字串HH:MM，已在任何下個案例之前修正；另補上表格方向區塊及尖峰共用時間的讀法。初期閘門／修訂原因留在evidence，不當資料語意失敗。跨格式檢查曾在純讀取階段中止並加入記憶體cache後重續；第一次獨立讀回也因未允許來源明示0的二段式附帶格而停止，後來補上「只允許0、正量仍拒絕」的檢查，沒有新增PCU係數。這些工程修正沒有來源寫入或新增研究模型。

最終獨立驗證重新從8份原始OOXML讀值核對原格／算術、並按既有expected SHA檢查前次取得包、原Pilot及20個研究pins；不以現在hash覆蓋舊expected。結果見[independent_verification.json](independent_verification.json)，本包逐檔索引見[output_manifest.json](output_manifest.json)。這是技術／資料保護驗證，不是學生、教授或全組接受。

沒有外部取得、事故Outcome、地理修復、模型、AADT、VKT、正式Dataset或PROJECT更新，也無Git寫入。**有限審查完成即停止；正式87%、P21 STOP維持，等待學生人工決策。**
'''
    (OUT/'TV_P1R_Semantics_Review_Report.md').write_text(report,encoding='utf-8')
    (OUT/'README.md').write_text('# TV-P1R 本機有限計數語意審查\n\n先讀 [完整報告](TV_P1R_Semantics_Review_Report.md)及 [用途資格](traffic_metric_qualification.csv)。建議B型有限局部描述，未達C；原TV-P1 Yellow不變。\n\n所有CSV為UTF-8 BOM，陣列／字典為JSON；空白純量為NA，不是0。來源原檔在兄弟traffic_volume_survey_feasibility，原Pilot唯讀。evidence保存原格、表頭、HTML、PDF及順序閘門。驗證只寫本目錄。\n\n不自動修復Pilot，不擴站、不讀事故Outcome。正式87%、P21 STOP保持；等待人工研究決策。\n',encoding='utf-8')
    print('Delivery written; independent verification still required.')
if __name__=='__main__':run()
