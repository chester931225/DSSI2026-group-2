"""TV-P1 saved-evidence qualification, limitations, README and A-L report."""
from tvp1_control import *

def table(cols,rows):
    def v(x):
        if x is None:return 'NA'
        if isinstance(x,(dict,list,tuple)): x=json.dumps(x,ensure_ascii=False)
        return str(x).replace('|','／').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(cols)+' |','| '+' | '.join(['---']*len(cols))+' |']+['| '+' | '.join(v(x) for x in r)+' |' for r in rows])

def deliver():
    bind(); sources=read('evidence/source_records.json'); extract=read('evidence/extraction_summary.json')
    geo=read('evidence/geographic_review.json'); g={r['pilot_station_id']:r for r in geo}
    raw=csvread(OUT/'pilot_raw_traffic_counts.csv'); standards=csvread(OUT/'pilot_standardized_traffic_counts.csv')
    times=csvread(OUT/'pilot_temporal_coverage.csv'); bytime={(r['source_file'],r['approach_raw'],r['start_minute'],r['end_minute']):r['temporal_qualification'] for r in times}
    for data,name in [(raw,'pilot_raw_traffic_counts.csv'),(standards,'pilot_standardized_traffic_counts.csv')]:
        for r in data:
            if r['vehicle_class_raw']=='公車':r['vehicle_class_candidate']='bus_native'
            r['spatial_qualification']=g[r['pilot_station_id']]['geographic_qualification']
            r['temporal_qualification']=bytime[(r['source_file'],r['approach_raw'],r['start_minute'],r['end_minute'])]
        csvout(name,data)
    dictionary=csvread(OUT/'pilot_vehicle_movement_dictionary.csv')
    for r in dictionary:
        if r['vehicle_class_raw']=='公車':r['vehicle_class_candidate']='bus_native'
    csvout('pilot_vehicle_movement_dictionary.csv',dictionary)
    validation=csvread(OUT/'pilot_aggregation_validation.csv'); common=csvread(OUT/'pilot_common_time_windows.csv')
    orphan=csvread(OUT/'evidence/unclassified_numeric_cells.csv'); natives=csvread(OUT/'pilot_native_stratum_subtotals.csv')
    qualified_native_pairs={r['pilot_station_id'] for r in common if r['T5']=='Evening Peak' and r['full_T5_window']=='True' and r['spatial_qualification']=='G1'}
    for r in common:
        r['qualified_for_native_stratum_comparison']=r['full_T5_window']=='True' and r['spatial_qualification']=='G1'
    csvout('pilot_common_time_windows.csv',common)
    orphanfiles={r['source_file'] for r in orphan}; stationyears=[]; aggregates=[]
    metrics=['total_motor_vehicle_count','motorcycle_count','passenger_vehicle_count','heavy_vehicle_count','bicycle_count',
        'left_turn_count','right_turn_count','through_count','motorcycle_share','heavy_vehicle_share','left_turn_share','right_turn_share']
    for pid in sorted(g):
        for year in (113,114):
            rr=[r for r in sources if r['pilot_station_id']==pid and r['year']==year]; files={r['xlsx'] for r in rr}
            ex=[r for r in extract if r['source_file'] in files]; counts=[r for r in raw if r['source_file'] in files]
            vv=[r for r in validation if r['source_file'] in files]
            status=dict(pilot_station_id=pid,survey_year=year,station_ids=[r['station_id_raw'] for r in rr],station_name=rr[0]['station_name_raw'],
                dates=sorted({d for r in rr for d in r['dates']}),source_files=sorted(files),xlsx_readable=all(r['xlsx_readable'] for r in ex),
                source_file_count=len(rr),geographic_qualification=g[pid]['geographic_qualification'],high_confidence_same_site=g[pid]['high_confidence_same_site'],
                raw_count_rows=len(counts),numeric_cells=sum(r['count_numeric']!='' for r in counts),blank_cells=sum(r['value_status']=='BLANK' for r in counts),
                explicit_zero_cells=sum(r['value_status']=='EXPLICIT_ZERO' for r in counts),raw_excel_error_cells=sum(r['value_status']=='EXCEL_ERROR' for r in counts),
                unclassified_numeric_cells=sum(r['source_file'] in files for r in orphan),
                reliable_raw_extraction=all(r['raw_extraction_traceable'] and not r['non15_intervals'] and r['source_file'] not in orphanfiles for r in ex),
                full_mutually_exclusive_aggregation_qualified=False,
                aggregation_reason='Native cells are readable; cross-lane scope, two-stage motorcycle uniqueness, structural blanks, and split-file overlap are not jointly certified',
                native_exact_comparisons=sum(r['status']=='PASS_EXACT' for r in vv),scope_difference_comparisons=sum(r['status']=='GENERAL_LANE_SCOPE_DIFFERS_DISPLAY' for r in vv),
                scope_differences_reconciled_by_known_cells=sum(r.get('known_subtotal_matches_display')=='True' for r in vv),
                date_weekday_conflicts=[x for r in rr for x in r['printed_weekday_conflicts']],
                full_T5_coverage=False,
                calendar_numeric_AM_minutes=len({m for r in counts if r['count_numeric']!='' and r['active_approach']=='True' for m in range(int(r['start_minute']),int(r['end_minute'])) if 420<=m<540}),
                calendar_numeric_PM_minutes=len({m for r in counts if r['count_numeric']!='' and r['active_approach']=='True' for m in range(int(r['start_minute']),int(r['end_minute'])) if 1020<=m<1140}),
                temporal_qualification='T2',qualified_native_common_peak=pid in qualified_native_pairs,
                complete_intersection_common_peak=False,formal_model_eligibility=False)
            stationyears.append(status)
            aggregates.append(dict(pilot_station_id=pid,survey_year=year,source_files=sorted(files),**{k:None for k in metrics},
                NA_reason='No validated mutually exclusive complete intersection vehicle/turn denominator. Small vehicles are not certified passenger vehicles. See separate native stratum subtotals; no fill0/PCU/annualization.',
                native_valid_subtotals=sum(r['pilot_station_id']==pid and int(r['survey_year'])==year and r['status']=='QUALIFIED_NATIVE_STRATUM_ONLY' for r in natives)))
    csvout('pilot_station_year_qualification.csv',stationyears); csvout('pilot_candidate_intersection_aggregates.csv',aggregates)
    nraw=sum(r['reliable_raw_extraction'] for r in stationyears); nsame=sum(r['high_confidence_same_site'] for r in geo)
    gates=[('fixed_sample',12,12,True,'12 selected IDs remain, no replacement'),('station_years',24,24,True,'26 split source workbooks represent24 station-years'),
        ('xlsx_readable',24,sum(r['xlsx_readable'] for r in stationyears),True,'All26 archives/XML readable'),
        ('high_confidence_same_site_pairs',10,nsame,nsame>=10,'G1 operational same-complex; G2 retained'),
        ('reliable_raw_extraction_station_years',22,nraw,nraw>=22,'EI097 two station-years retain20 unclassified numeric cells outside unit headers'),
        ('confirmed_full_aggregation_station_years',22,0,False,'Full mutually exclusive intersection totals are not certified; native stratum arithmetic is separate'),
        ('comparable_common_peak_pairs',10,len(qualified_native_pairs),len(qualified_native_pairs)>=10,'9 G1 pairs have complete shared17-19 same-native-stratum windows. All12 pairs have clock overlap; complete intersection totals remain unqualified separately.'),
        ('complete_traceability',True,True,True,'Raw XML, cells, merged headers, source SHA and exclusions retained; final verifier separately checks'),
        ('all_failures_and_NA_recorded',True,True,True,'Every12 pair and24 station-year retained; no zero imputation or sample substitution')]
    matrix=[dict(gate=k,required=req,observed=obs,passed=ok,evidence=why,protocol_sha256=sha(OUT/'pilot_protocol.json')) for k,req,obs,ok,why in gates]
    csvout('pilot_qualification_matrix.csv',matrix)
    # Fifteen required limitations, with source evidence and design implications.
    topics=[
      ('空間涵蓋不足','12個工程樣本、9組G1，並非456里地理樣本','B1/B2/B3','部分：定位可改善','限定於已確認路口','全市交通暴露仍需額外資料','誤稱全市覆蓋或把未匹配地區視為無車流','阻礙全市推論'),
      ('非隨機調查地點選擇','原調查地點選擇機制／抽樣機率未保存；Pilot按既有metadata目的選樣','B1/B2/B3','否，不能創造抽樣機率','限定調查地點的描述','代表性所需設計資料缺乏','將目的樣本外推全市','阻礙代表性推論'),
      ('幹道與住宅道路代表性','命名幹道與複雜路口偏多；候選OSM類別不等於交通量抽樣分層','B1/B3','部分：可描述既有道路','不得補造住宅路段交通量','未觀測道路需額外觀測','把幹道關係套用住宅街道','阻礙全市推廣'),
      ('單日時間代表性','每個主站號每年一個日期標籤；同日4小時為主','B1/B2/B3','否，不能補出未測日期','研究目標限該調查日／窗','日間、季節及年內變動需其他觀測','單日值當全年平均','阻礙全年暴露'),
      ('原五時段不足','原始數值時間主要07–09、17–19；Morning缺06–07，其餘時段未觀測','B1/B2','只能盤點，不能外推','使用原15分鐘共同窗','未測時段需額外資料','把四小時填成完整T5','阻礙原五時段完整暴露'),
      ('平日與週末差異','本Pilot日期標籤為平日；錯誤星期標籤另存','B1/B2','可更正解析錯誤，不能生成週末量','限定實際日期','週末變化需另觀測','平日流量套用週末','阻礙週末外推'),
      ('季節天候及活動','基本表天候文字可讀，沒有重複日／活動衝擊／全年權重','B1/B2/B3','只可保留原天候標籤','不將兩次調查差當年度趨勢','必要制度與重複測量缺乏','把天候或偶發日當結構變化','阻礙長期代表性'),
      ('跨年站點身分','9組G1、3組G2；EI089兩分檔不同單行／禁轉與相近數值','B1/B2/B3','部分：逐圖、分支及分檔身分可再審','同址與計數範圍分開','若本機證據不足需官方方法文件，現階段禁止新取得','相同站號直接作panel','阻礙未確認同址配對'),
      ('車種方向轉向重複','二段左轉與直進機車的物理計數關係未證；表已可能含分隔／調撥車道','B1/B2','可修欄位映射；無法憑數值證明唯一車輛','保留原車道×動作×車種，不合成未證分母','若無本機定義證據，唯一車輛口徑仍需方法資料','雙重計數、把小型車當純乘用車','阻礙完整路口總量／組成'),
      ('Excel錯誤與缺失','原raw空白保留；20個無單位表頭numeric cell；衍生錯誤不改原檔','B1/B2/B3','部分：解析與對照可改善，缺失觀測不可造','僅使用可追溯有效原生欄','若原值本來未觀測則需其他觀測','空白補0或把衍生錯誤當全部原值錯','阻礙部分欄位資格'),
      ('定位與事故配對誤差','節點集合跨分隔車道及里界；25/50/100m候選含其他節點／高架投影','B1/B2','部分：可查原拓樸，不能恢復事故真實車道','未來另定層級／位置精度與多候選政策','現場真值或精度資料可能仍缺乏','最近點或圓buffer自動歸屬','阻礙未經授權事故配對'),
      ('交通量代理測量誤差','特定調查日的原生計數與長期活動非同一目標','B1/B3','否，複雜模型不能補制度資訊','如未來研究，僅明示有限代理與敏感度','測量誤差制度需額外資料','將代理當無誤差交通暴露','阻礙風險／因果主張'),
      ('事故與暴露分母不相容','原研究為兩年全天里級事故，Pilot為單日局部進口／車道窗','B1/B2','可制定未來schema規格；本輪不讀事故','只有另授權且相同空間／日期窗才可能比較','同期完整暴露未取得','以四小時流量作兩年事故offset','阻礙正式暴露校正'),
      ('全市推廣及選擇偏誤','12樣本非隨機，甚至全公開路口亦非全道路抽樣','B1/B2/B3','否，擴解析不等於解除選擇','結論限已調查地點／窗','外推所需抽樣與未測道路資料不足','把資料工程Green當統計推論Green','阻礙全市代表性'),
      ('使用與再散布權利','沿用既有開放宣告／例外證據；OSM為另ODbL來源','B1/B2/B3','可保留出處／來源身分','本機暫存審查，散布前保留條款與第三方例外','若有個別特別聲明仍需權利釐清，非本輪聯絡','把private repo或資料可下載當無條件再散布許可','對外散布需個別確認')]
    limits=[dict(id='L'+str(i).zfill(2),limitation=a,evidence=b,research_questions=c,engineering_improvement=d,design_mitigation=e,additional_data_needed=f,misinterpretation_if_ignored=h,formal_research_barrier=j) for i,(a,b,c,d,e,f,h,j) in enumerate(topics,1)]
    csvout('pilot_data_limitation_registry.csv',limits)
    research=[dict(id='TV-B1',question='交通量與路口事故負擔',qualification='NOT_QUALIFIED_NOW; future limited proxy design only',
        current_support='特定日／窗的原生車道計數描述；可討論長期代理的測量限制',partial_support='若另授權且先解決同址、計數定義與事故同窗，才可能有限描述性補充',
        unsupported='事故風險、交通暴露校正、全年事故offset、因果或年度交通趨勢',outcome_read=False),
      dict(id='TV-B2',question='車種轉向交通組成對應事故組成',qualification='PARTIAL_NATIVE_DESCRIPTION; accident comparison not executed',
        current_support='同一明確原生車道／動作／車種、共同15分鐘窗的可讀數值；原始輛與PCU分開',partial_support='完整互斥分母／二段式去重與進出口定義確認後才有組成比較可能',
        unsupported='將未確認欄直接正規化成路口組成、用空白補0、同里兩年全天事故的暴露推論',outcome_read=False),
      dict(id='TV-B3',question='道路結構與交通活動',qualification='PARTIAL_GEOGRAPHIC_DESIGN; no association estimated',
        current_support='9組操作性G1的原節點集合、道路身分與候選空間設計；明示局部日期交通資料',partial_support='未來可在定義一致的局部單位作描述研究；仍需解決計數範圍及選樣限制',
        unsupported='全市道路代表性、因果效果、以OSM功能類別預測未觀測交通量',outcome_read=False)]
    csvout('pilot_research_question_feasibility.csv',research)
    stats=dict(status='completed_pending_student_review',qualification='Yellow',formal_progress=87,P21_STOP=True,
        selected_pairs=12,station_years=24,source_workbooks=26,raw_long_rows=len(raw),dictionary_rows=len(csvread(OUT/'pilot_vehicle_movement_dictionary.csv')),
        high_confidence_same_site_pairs=nsame,reliable_raw_extraction_station_years=nraw,confirmed_full_aggregation_station_years=0,
        qualified_native_common_peak_pairs=len(qualified_native_pairs),complete_intersection_common_peak_pairs=0,
        models_fit=0,accident_outcome_reads=0,network_requests=0,PCU_reconstruction=0,AADT=0,VKT=0,
        no_replacement=True,no_threshold_change=True,reason='Partial gates fail; bounded local parsing/geographic/scope issues can be reviewed, with no promise of Green. Structural annual exposure/representation limits remain.',
        stop='Do not expand all intersections, seek new external data or run empirical models; student review next')
    save('pilot_stop_decision.json',stats)
    lines=['# Traffic Volume Pilot 1 — Completion Report','',f'更新：{now()}。TV-P1獨立資料工程與可行性審查，技術完成、待學生人工研究審查。',
      '', '**結論：Yellow；固定12組／24站年保留，9組高可信同址、22／24可靠原始擷取、9組有同址原生欄位共同尖峰窗；完整互斥路口彙整未取得資格。不得擴展。正式87%，P21 STOP保持。**',
      '', '## A. 人工授權與研究範圍','', '[學生原始授權](student_authorization_TV_P1.txt)明示接受前次取得稽核，授權本機12路口Pilot。前次檔案內Pending為歷史快照，本輪不回寫。沒有取得新外部資料、API、下載、事故Outcome讀取、模型、MC或Bootstrap。',
      '', '本次沿用Python環境。依明示要求，所有程式、資料與報告只在本獨立暫存目錄，沒有更動PROJECT／Dataset A/B/C或正式封存成果。Codex協助解析／圖像審閱不代表學生、教授或全組已接受本Pilot。',
      '', '## B. 原始資料與來源保護','', '[protocol](pilot_protocol.json)先於詳細處理建立；[選樣封存](pilot_selection_manifest.json)綁定候選框、排序、來源檔SHA及時間。[輸入pins](pilot_input_pins.json)另綁定原研究控制、地理、號誌、VD與事故schema。最終獨立驗證重讀前次完整暫存包的22,351檔原expected SHA，並檢查本次輸出；不把新的實際hash覆蓋舊expected。',
      '', '來源為26份XLSX、26份PDF、26份HTM及已取得附件，代表24站年；多出的兩份XLSX是EI089兩年各一個額外分檔。原始OOXML字串、cell type、formula、cached value、合併範圍全部保留於evidence/workbooks，不啟動Excel、不執行公式或巨集。',
      '', '## C. 12路口選樣規則','', '樣本框為127個共同站號＋完整正規化站名候選。先納唯一多分檔EI089，再依新增候選行政區數、新增metadata strata、既有區域重複數依序貪婪排序，seed42只處理平手。strata包括表單工作表組合、方向標籤數、Excel錯誤、幾何候選數、OSM道路類別及星期衝突。沒有使用事故或交通量大小選樣。行政區／道路等級皆為候選特徵。',
      '', '[完整選中／未選中127筆清冊](pilot_sample_selection.csv)與[候選框](pilot_candidate_registry.csv)保留排序與理由。沒有失敗後替換。',
      '',table(['Pilot','站號','站名','候選行政區','表格／困難特徵'],[[r['pilot_station_id'],r['physical_station_code'],r['normalized_station_name'],json.loads(r['candidate_districts']),r['selection_reason']] for r in csvread(OUT/'pilot_sample_selection.csv') if r['selected']=='True']),
      '', '## D. 路口地理定位結果','', 'G1為操作性高可信路口複合體，不是官方座標／現場真值。多節點路口保留完整原Node集合，不挑第一點、最近點或中心。僅瑞湖／陽光的唯一Node可列單一原OSM座標；其他G1使用明示節點集合。所有候選節點及被排除候選仍在證據表。',
      '', table(['Pilot','資格','原節點集合','相容行政里','限制／圖像審閱'],[[r['pilot_station_id'],r['geographic_qualification'],r['selected_original_node_ids'],r['compatible_village_ids'],r['review_note']] for r in geo]),
      '', '[逐站年定位清冊](pilot_geographic_station_year_registry.csv)、[證據清冊](pilot_geographic_evidence_registry.csv)、[Codex圖像審閱紀錄](evidence/visual_review.json)。12組兩年簡圖／原照片及12張原節點候選地圖均已查看；contact只含各來源前六張大尺寸內嵌圖，沒有宣稱逐張核對全部嵌入物件或做現場查核。',
      '', '## E. 跨年度同址確認','', '[跨年清冊](pilot_cross_year_matching.csv)另以道路段號、方向配置、簡圖與照片交叉判斷，非只按站號／站名／距離。G1有9組，G2為EI059、EI102、EI097，原門檻至少10組未通過。EI089兩分檔雖同一複合體，但禁轉／單行與計數位置不同，不因此合成唯一車流。',
      '', '## F. 原始交通量擷取成果','', f'共{len(raw):,}個long-format原單位表頭對應儲存格；保留空白、明示0、錯誤、cached值、inactive範本及完整cell/header/time/approach來源。兩年所有24站年的26份XLSX均可讀。22站年取得限定原生欄位擷取資格；EI097兩站年有20個位於單位表頭外的數值，仍列未分類，不擅當作車種或補0。',
      '', '[原始long表](pilot_raw_traffic_counts.csv)、[標準化候選層](pilot_standardized_traffic_counts.csv)、[無表頭數值](evidence/unclassified_numeric_cells.csv)、[24站年資格](pilot_station_year_qualification.csv)。標準化只映射原生標籤，不將小型車直接叫乘用車，也不建立正式PCU。',
      '', table(['Pilot','年','來源分檔','G','可追溯原生擷取','raw列','數值／空白／明示0','未分類格','加總資格'],[[r['pilot_station_id'],r['survey_year'],r['station_ids'],r['geographic_qualification'],r['reliable_raw_extraction'],r['raw_count_rows'],[r['numeric_cells'],r['blank_cells'],r['explicit_zero_cells']],r['unclassified_numeric_cells'],r['full_mutually_exclusive_aggregation_qualified']] for r in stationyears]),
      '', '## G. 車種及轉向加總驗證','', '[逐站字典](pilot_vehicle_movement_dictionary.csv)分開一般、劃分島右／左、調撥、匝道、自行車等原表頭。公車欄在部分原表明示為專用道流量；不能與一般大型車類別語意混為同一分組。機車二段另列，其與直進第一階段／相鄰進口的唯一車輛關係尚未由本機方法文件證明。進口、出口、滑動小時及多分檔均不互加。',
      '', '主表相容原生車種／動作的小時核對共1,960格：1,265格在明示一般車道候選映射下逐格相等、631格因空白或範圍不明保留NA；64格一般車道小計與展示值不同。後者全部可由同方向同動作其他車道的已知數值補入後算術對上，表示車道範圍差異，不能把它們直接稱為來源資料錯誤。這個已知值小計沒有把空白改0，也沒有證明缺少欄都屬結構性不適用。',
      '', '例：113 EI059 A方向07–08大型車直進，一般欄I5:I8合0，右側欄U5:U8合48，展示表K10為48；EI017原註記已說明往寧夏路的分隔車道流量。這些情況不可把「表」與「表(慢)」再無條件相加。',
      '', '26份PDF均完成第一小時原生數字的列內有序序列核對；這是具時間列情境的展示一致性，弱於逐原始cell核對，並非所有PDF儲存格都獨立驗算。原生exact核對、車道範圍差異、PDF序列及NA分開列於[pilot_aggregation_validation.csv](pilot_aggregation_validation.csv)。',
      '', '[原生分層小計](pilot_native_stratum_subtotals.csv)僅在同一來源、方向、車道、動作、車種與互不重疊時間且所有cell完整時輸出；不是唯一進口車輛總量。[候選路口彙總](pilot_candidate_intersection_aggregates.csv)對未證互斥的12項總量／比例全部保留NA及原因，沒有以既有PCU反推車輛數或設定當量係數。',
      '', '## H. 時間涵蓋及共同時段','', '原始有效數值標籤以07–09及17–19的15分鐘格為主。原Morning06–09缺06–07；Daytime、Evening、Late Night不能補成已觀測。明示0保留為來源0，未把空白、全零範本或禁止轉向文字直接轉為真實0。',
      '',table(['Pilot','年','實際日期／日曆星期','印刷星期衝突數','有值時標AM／PM分鐘','方向資料資格','同址原生共同尖峰'],
        [[r['pilot_station_id'],r['survey_year'],[d+' '+datetime.fromisoformat(d).strftime('%a') for d in r['dates']],len(r['date_weekday_conflicts']),
          [r['calendar_numeric_AM_minutes'],r['calendar_numeric_PM_minutes']],r['temporal_qualification'],r['qualified_native_common_peak']] for r in stationyears]),
      '', '[方向×15分鐘覆蓋矩陣](pilot_temporal_coverage.csv)共1,696列：1,600個active方向時間列為T2（部分原生欄有值、未證完整路口欄位），96列為inactive範本T4。T1門檻沒有放寬為「只要一格有值」。',
      '', '[共同窗完整清冊](pilot_common_time_windows.csv)保留每一相同分檔×方向×車道×動作×車種的跨年共同15分鐘格，另存[同年12站共同時標](evidence/all_station_common_clock_windows.json)。12組都有共同晨／晚尖峰原生cell的時標證據，其中9組G1有完整17–19同一原生欄位共同窗，故時間比較門檻為9／至少10組。這是原生分層計數的有限時間比較資格，不等於完整路口總量；後者另由互斥彙整閘門判斷，仍0組。沒有依流量大小挑窗，也沒有額外要求時間閘門先具完整路口分母。',
      '', '指定日、天候、調查時點及道路管制可能不同，兩次原始觀測不能稱作年度趨勢。未乘6、365，未作週末套用、AADT、VKT或全年暴露。',
      '', '## I. 與既有研究資料整合可行性','', '9組G1以原Node集合建立25／50／100m聯集緩衝示意（EPSG3826），保留所有相容固定里、其他原Node、既有號誌及VD候選。這是原節點集合的候選範圍，不是單一官方調查點的事故歸屬圓。原Node類型為uncertain／ramp的情況、高架投影與分隔車道限制均保留。',
      '', '[空間設計清冊](pilot_spatial_integration_feasibility.csv)及evidence/geography/*_buffer_design.png可讀回。號誌CP950／TAB原位置只作輔助；VD來源為2026-11-11設備快照，不證明2024／25運作或調查同址。沒有最近點吸附或事故紀錄查詢。',
      '', '只讀事故標準化及歸里schema：原研究經緯度為工作假設、S0為保守唯一里內等政策，不自動轉成路口配對政策。[未來整合規格](pilot_future_accident_integration_specification.json)列實際欄位及來源SHA；坐標小數位數不等於定位精度。未來需另定道路層級、位置類別、同日／窗、節點集合與25/50/100m多候選處理，並先授權Outcome讀取；現階段不得按事故數選半徑。',
      '', '## J. 僅使用現有交通量資料的限制','', '[15項Data Limitation Registry](pilot_data_limitation_registry.csv)逐項列證據、B1/B2/B3影響、工程／設計可改善程度、額外資料需求、誤解與正式阻礙。',
      '', '若未來都不再取得其他交通量資料，研究上限是：對已定位、已確認原生計數範圍的特定調查日與共同時間窗，描述所調查路口的局部交通活動／原生車種或動作。可以保留跨年兩次「觀測差異」，須同時列日期、時段與定義差異，不能稱長期年度變化。未解互斥分母仍不能產生完整路口組成。',
      '', '無法靠資料工程恢復未測道路／時段／日期、抽樣機率、交通活動代表性、同期全年暴露或因果識別。再複雜的模型、插補或交通量預測也不解除這些限制。本輪未實作事故比較。',
      '', '## K. TV-B1／B2／B3比較與最終回答','', table(['方向','目前支持','只能部分支持','不能支持'],[[r['id'],r['current_support'],r['partial_support'],r['unsupported']] for r in research]),
      '', '現有資料可建立完整追溯的「原生觀測cell資料集」，尚不能可靠建立統一、互斥、完整的路口交通量資料集。暫不值得直接擴展至全部路口；擴解析只增加數量，不解除本輪門檻與結構性限制。',
      '', '交通量補充並非原456里事故研究的必要條件。可考慮在最終報告的方法／資料限制附錄中，有限說明取得與本Pilot的工程可行性及停止理由；不建議包裝成已驗證暴露校正、正式Finding或新增實證主線。是否納入仍由學生決定。',
      '', '## L. 資格矩陣、失敗與停止決策','', table(['閘門','門檻','實得','通過','證據'],[[r['gate'],r['required'],r['observed'],r['passed'],r['evidence']] for r in matrix]),
      '', '**最終Yellow，停止擴展。** 本輪完成固定樣本測試，不因未達門檻就替換站點或調低定義。Yellow表示仍有可界定的本機解析／位置／車道範圍問題可待審，不承諾修正後必達Green。若唯一車輛計數口徑無本機證據可解，該用途應停止，不以人工猜測補齊。',
      '', '限定待授權修正方案及工作量：只針對EI097兩站年20個無表頭格逐格核對；EI059／EI102／EI097三組定位衝突逐分支審查；26個表單的有效車道／機車二段／分檔交疊建立明確定義清冊。成本以這些固定檔案／儲存格／路口數界定，未虛構工時。此為下一輪建議，本輪不自行擴站、取新資料或重做未知計數。',
      '', '可重現程式：tvp1_control.py（僅首次選樣，重跑會拒絕）、tvp1_extract.py prepare/reshape、tvp1_geography.py、tvp1_review.py、tvp1_validate_counts.py、tvp1_delivery.py、tvp1_verify.py。相依順序依本句，驗證最後執行；原選樣manifest固定，程式不含任何網路請求。',
      '', '使用及再散布沿用前次保存的官方開放宣告及第三方／個資／特別聲明例外；OSM為獨立ODbL來源。原照片及資料來源身份保留，本機可讀不等於所有內容無條件再散布。',
      '', '[停止決策](pilot_stop_decision.json)、[最終獨立驗證程式](tvp1_verify.py)；驗證結果存pilot_independent_verification.json，暫存包逐檔索引存pilot_output_manifest.json。這些檔案不替代學生研究接受。正式進度87%，P21 STOP保持，等待人工審查。','']
    (OUT/'Traffic_Volume_Pilot_1_Completion_Report.md').write_text('\n'.join(lines),encoding='utf-8')
    (OUT/'README.md').write_text('\n'.join(['# TV-P1：12路口資料工程與可行性Pilot','',
      '技術完成、待學生審查；最終Yellow。正式87%，P21 STOP保持。',
      '', '[完整A–L報告](Traffic_Volume_Pilot_1_Completion_Report.md)列全部12路口／24站年結果與未通過閘門。',
      '', '- pilot_protocol.json、pilot_selection_manifest.json：事前規則、127候選框、12選樣及來源SHA。',
      '- pilot_sample_selection.csv：選中／未選中皆保留，不得換站。',
      '- pilot_raw_traffic_counts.csv：原生cell層；pilot_standardized_traffic_counts.csv為獨立標籤映射候選層。',
      '- pilot_vehicle_movement_dictionary.csv、pilot_native_stratum_subtotals.csv：逐表頭字典及限定完整原生小計。',
      '- pilot_aggregation_validation.csv：逐格算術、車道範圍與PDF列內序列證據；不等於唯一車輛總量。',
      '- pilot_candidate_intersection_aggregates.csv：未取得互斥分母的總量／比例保留NA及原因。',
      '- pilot_station_identity_registry.csv、pilot_geographic_evidence_registry.csv、pilot_cross_year_matching.csv：來源身分、原Node與圖像證據；G1仍非官方座標。',
      '- pilot_temporal_coverage.csv、pilot_common_time_windows.csv：方向×15分鐘及完整共同原生窗，不能年化。',
      '- pilot_spatial_integration_feasibility.csv：25/50/100m候選設計，不是事故配對政策。',
      '- pilot_data_limitation_registry.csv、pilot_research_question_feasibility.csv：15項限制及B1/B2/B3研究上限。',
      '- pilot_station_year_qualification.csv、pilot_qualification_matrix.csv、pilot_stop_decision.json：全部24站年與固定閘門。',
      '- evidence/：原OOXML保存、PDF抽文／表格、圖像contact、原Node地圖、緩衝示意、衝突。',
      '- tvp1_*.py：原Python環境的離線重現與獨立核對；禁止重做選樣或把fail改pass。',
      '', 'CSV為UTF-8 BOM；陣列／字典為JSON字串，未知純量留空（不可補0）。source_file相對前次traffic_volume_survey_feasibility根，程式及證據路徑相對本目錄；原資料與新候選層分開。',
      '', '沒有新下載／API、事故Outcome讀取、模型、PCU重建、AADT／VKT、正式Dataset A/B/C或研究進度更新。完成後停止，等待人工研究審查。','']),encoding='utf-8')
    print(json.dumps(stats,ensure_ascii=False,indent=2))

if __name__=='__main__':deliver()
