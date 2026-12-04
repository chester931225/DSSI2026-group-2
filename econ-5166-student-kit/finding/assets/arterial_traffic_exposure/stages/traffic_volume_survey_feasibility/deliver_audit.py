"""Generate the temporary acquisition report from actual saved inventories only."""
from pathlib import Path
import collections
import csv
import json
import re
import unicodedata
from acquire_surveys import OUT,ROOT,sha,save_json,write_csv,now,protect

def md_table(columns,rows):
    def value(v):
        if v is None: return 'NA'
        if isinstance(v,(dict,list)): v=json.dumps(v,ensure_ascii=False)
        return str(v).replace('|','／').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(columns)+' |','| '+' | '.join(['---']*len(columns))+' |']+
        ['| '+' | '.join(value(v) for v in row)+' |' for row in rows])

def canonical_name(value):
    value=unicodedata.normalize('NFKC',value).replace('臺','台')
    return re.sub(r'\s+','',value)

def cross_year(stations):
    detail=[]; summary=[]
    for category in ['intersections','roundabouts','road_sections','pedestrians']:
        groups={y:[r for r in stations if r['year']==y and r['category']==category] for y in [113,114]}
        codes={y:{r['physical_station_code'] for r in rows} for y,rows in groups.items()}
        names={y:{canonical_name(r['station_name_raw']) for r in rows} for y,rows in groups.items()}
        pairs={y:{(r['physical_station_code'],canonical_name(r['station_name_raw'])) for r in rows} for y,rows in groups.items()}
        summary.append(dict(category=category,common_physical_station_codes=len(codes[113]&codes[114]),
            common_exact_normalized_names=len(names[113]&names[114]),common_code_and_name_pairs=len(pairs[113]&pairs[114]),
            coordinate_verified_common_locations=None,qualification='Catalogue identity comparison only; coordinates unverified'))
        for code in sorted(codes[113]|codes[114]):
            before=sorted({r['station_name_raw'] for r in groups[113] if r['physical_station_code']==code})
            after=sorted({r['station_name_raw'] for r in groups[114] if r['physical_station_code']==code})
            detail.append(dict(category=category,physical_station_code=code,names_113=before,names_114=after,
                both_years=bool(before and after),normalized_name_sets_equal=bool(before and after) and {canonical_name(v) for v in before}=={canonical_name(v) for v in after},
                verified_same_geographic_site=None))
    write_csv('cross_year_station_matching.csv',detail)
    save_json(OUT/'analysis/cross_year_summary.json',summary)
    return summary,detail

def registries():
    primary=json.loads((OUT/'acquisition_plan.json').read_text(encoding='utf-8'))
    deps=json.loads((OUT/'html_dependency_plan.json').read_text(encoding='utf-8')) if (OUT/'html_dependency_plan.json').exists() else []
    primary_lookup={r['url']:r for r in primary}; dep_lookup={r['url']:r for r in deps}
    all_records={}
    for name in ['request_cache.json','evidence_cache.json','html_cache.json']:
        if (OUT/name).exists(): all_records.update(json.loads((OUT/name).read_text(encoding='utf-8')))
    sha_groups=collections.defaultdict(list)
    for url,r in all_records.items():
        if r.get('status')=='success': sha_groups[r['sha256']].append(url)
    manifest=[]; sources=[]
    for url in dict.fromkeys([*primary_lookup,*dep_lookup,*all_records]):
        meta=primary_lookup.get(url,dep_lookup.get(url,{})); record=all_records.get(url,{})
        role='primary_station_data' if url in primary_lookup else 'html_supporting_resource' if url in dep_lookup else 'catalogue_or_source_evidence'
        item=dict(source_url=url,year=meta.get('year'),category=meta.get('category'),station_key=meta.get('station_key'),
            station_id_raw=meta.get('station_id_raw'),station_name_raw=meta.get('station_name_raw'),
            source_role=role,format=meta.get('format',Path(url.split('?',1)[0]).suffix.lstrip('.')),
            discovered_from=meta.get('discovered_from',meta.get('catalogue_url','Official published link')),
            download_status=record.get('status','not_attempted'),http_status=record.get('http_status'),
            original_filename=record.get('original_filename'),local_path=record.get('local_path'),
            downloaded_at=record.get('downloaded_at'),bytes=record.get('bytes'),sha256=record.get('sha256'),
            final_url=record.get('final_url'),content_type=record.get('content_type'),etag=record.get('etag'),
            last_modified=record.get('last_modified'),attempt=record.get('attempt'),resumed_from_bytes=record.get('resumed_from_bytes'),
            error=record.get('error'),same_sha_url_count=len(sha_groups.get(record.get('sha256'),[])))
        manifest.append(item)
        sources.append({k:item[k] for k in ['source_url','year','category','station_key','station_id_raw','station_name_raw','source_role','format','discovered_from','download_status','local_path','sha256']}
            |dict(publisher='臺北市交通管制工程處／臺北市資料大平臺',source_access='Public GET; no login/payment',
                  rights_basis='Official open-data statement; attribution and stated exceptions apply',
                  rights_evidence='sources/evidence/open_data_statement.html',research_adoption='Not adopted into Dataset B; temporary feasibility audit only'))
    write_csv('download_manifest.csv',manifest)
    write_csv('download_failures.csv',[r for r in manifest if r['download_status']!='success'],list(manifest[0]))
    write_csv('source_registry.csv',sources)
    duplicates=[dict(sha256=k,url_count=len(v),source_urls=v) for k,v in sha_groups.items() if len(v)>1]
    write_csv('duplicate_content_groups.csv',duplicates,['sha256','url_count','source_urls'])
    return manifest

def issue_inventories():
    with (OUT/'file_quality_inventory.csv').open(encoding='utf-8-sig',newline='') as f:
        files=list(csv.DictReader(f))
    errors=[]; weekdays=[]; time_bins=[]
    bins={'T1_06_09':set(range(360,540)),'T2_09_17':set(range(540,1020)),
          'T3_17_19':set(range(1020,1140)),'T4_19_22':set(range(1140,1320)),
          'T5_22_06':set(range(1320,1440))|set(range(0,360))}
    for file in files:
        if file['format']=='xlsx':
            audit=json.loads((OUT/file['audit_path']).read_text(encoding='utf-8'))
            labelled=set(); filled=set()
            for interval in audit.get('raw_time_interval_rows',[]):
                labelled.update(range(interval['start'],interval['end']))
                if interval['plain_numeric_measurement_cells']>0: filled.update(range(interval['start'],interval['end']))
            time_bins.append(dict(station_key=file['station_key'],year=file['year'],category=file['category'],local_path=file['local_path'],
                **{name+'_labelled_minutes':len(labelled&minutes) for name,minutes in bins.items()},
                **{name+'_filled_minutes':len(filled&minutes) for name,minutes in bins.items()},
                **{name+'_whole_bin_filled':minutes.issubset(filled) for name,minutes in bins.items()},
                qualification='Clock labels and nonempty numeric row content only, not validated full approach coverage or annual exposure'))
            by_sheet={s['name']:s for s in audit['sheets']}
            for error in audit.get('excel_error_cells',[]):
                errors.append(dict(station_key=file['station_key'],year=file['year'],category=file['category'],
                    local_path=file['local_path'],sha256=file['sha256'],**error,
                    sheet_formula_cells=by_sheet[error['sheet']]['formula_cells'],
                    in_raw_survey_sheet='調查' in error['sheet']))
        if file['dates']:
            for date in json.loads(file['dates']):
                if date['weekday_matches'] is False:
                    weekdays.append(dict(station_key=file['station_key'],local_path=file['local_path'],format=file['format'],
                        original_date_label=date['raw'],date=date['date'],calendar_weekday=date['weekday'],printed_weekday=date['printed_weekday']))
    write_csv('excel_error_inventory.csv',errors,['station_key','year','category','local_path','sha256','sheet','cell','value','sheet_formula_cells','in_raw_survey_sheet'])
    write_csv('date_weekday_conflicts.csv',weekdays,['station_key','local_path','format','original_date_label','date','calendar_weekday','printed_weekday'])
    write_csv('research_time_bin_coverage.csv',time_bins)
    summary=[]
    for year in ('113','114'):
        for category in ('intersections','roundabouts','road_sections','pedestrians'):
            rows=[r for r in time_bins if r['year']==year and r['category']==category]
            summary.append(dict(year=year,category=category,records=len(rows),
                **{name+'_records_with_filled_rows':sum(r[name+'_filled_minutes']>0 for r in rows) for name in bins},
                **{name+'_records_with_whole_bin_filled':sum(r[name+'_whole_bin_filled'] for r in rows) for name in bins}))
    save_json(OUT/'analysis/research_time_bin_summary.json',summary)
    save_json(OUT/'analysis/quality_issue_summary.json',dict(excel_error_cells=len(errors),
        error_values=dict(collections.Counter(r['value'] for r in errors)),error_sheets=dict(collections.Counter(r['sheet'] for r in errors)),
        raw_survey_sheet_error_cells=sum(r['in_raw_survey_sheet'] for r in errors),weekday_conflict_source_records=len(weekdays),
        weekday_conflict_station_records=len({r['station_key'] for r in weekdays})))
    return errors,weekdays

def frequencies(stations):
    groups=collections.defaultdict(list)
    for row in stations: groups[(row['year'],row['category'],row['physical_station_code'])].append(row)
    records=[]
    for (year,category,code),rows in sorted(groups.items()):
        dates=sorted({v for row in rows for v in row['dates']})
        records.append(dict(year=year,category=category,physical_station_code=code,
            catalogue_record_keys=[r['station_key'] for r in rows],date_labels=dates,distinct_date_labels=len(dates),
            filled_clock_minutes_per_record={r['station_key']:r['clock_minutes_with_plain_numeric_measurements'] for r in rows},
            inference='Dates/filled rows visible in files; not a verified annual sampling frequency or expansion weight'))
    write_csv('survey_frequency_inventory.csv',records)
    return records

def deliver():
    protect()
    quality=json.loads((OUT/'analysis/quality_summary.json').read_text(encoding='utf-8'))
    stations=json.loads((OUT/'analysis/station_audit.json').read_text(encoding='utf-8'))
    spatial=json.loads((OUT/'analysis/spatial_summary.json').read_text(encoding='utf-8'))
    cross,detail=cross_year(stations); manifest=registries()
    excel_errors,weekday_errors=issue_inventories()
    bin_summary=json.loads((OUT/'analysis/research_time_bin_summary.json').read_text(encoding='utf-8'))
    frequency=frequencies(stations)
    deps=json.loads((OUT/'html_dependency_summary.json').read_text(encoding='utf-8')) if (OUT/'html_dependency_summary.json').exists() else None
    supporting=json.loads((OUT/'analysis/supporting_resource_summary.json').read_text(encoding='utf-8')) if (OUT/'analysis/supporting_resource_summary.json').exists() else None
    complete=quality['primary_not_attempted']==0 and deps is not None and supporting is not None
    success=[r for r in manifest if r['download_status']=='success']; failures=[r for r in manifest if r['download_status']=='failed']
    data_success=[r for r in success if r['source_role']=='primary_station_data']
    if complete:
        assert len(data_success)==quality['primary_downloaded'], 'Rerun the source audit after downloads finish'
        assert sum(r['source_role']=='primary_station_data' for r in failures)==quality['primary_failed']
    render_success=[r for r in success if r['source_role']=='html_supporting_resource']
    bad_formula=[r for r in stations if r['excel_error_count']>0]
    mismatch_dates=[r for r in stations if r['pdf_xlsx_date_agreement'] is False or r['survey_dates_outside_directory_year'] or r['printed_weekday_conflicts']]
    coord_labels=[r for r in stations if r['coordinate_label_evidence']]
    groups=quality['groups']; catzh={'intersections':'路口','roundabouts':'圓環','road_sections':'路段','pedestrians':'行人'}
    samplekeys=['113/intersections/EI001','114/intersections/EI001','113/roundabouts/R001','114/roundabouts/R001',
        '113/road_sections/A001-113','114/road_sections/A001-114','113/pedestrians/P001','114/pedestrians/P001']
    samples=[next(r for r in stations if r['station_key']==key) for key in samplekeys]
    rows=[]
    for r in samples:
        rows.append([r['station_key'],r['dates'],r['raw_interval_lengths_minutes'],r['labelled_clock_minutes_from_raw_sheet'],
            r['clock_minutes_with_plain_numeric_measurements'],r['pcu_available'],r['excel_error_count']])
    lines=['# Traffic Volume Survey Acquisition and Feasibility Report','',
      f'建立／更新：{now()}。Codex協助取得與初步品質審查；人工研究審查Pending。所有路徑相對本暫存目錄。',
      '',f"**執行狀態：{'所有主要連結與已發現HTML附件均已完成嘗試；失敗另列' if complete else '下載／附件盤點仍進行中，非最終完成版'}。P21 STOP保持，正式研究完成度未變。**",'',
      '## 1. 範圍、來源與取得方式','',
      '只取得113／114年度路口、圓環、路段與行人八類調查。官方頁面及指定「114年度官網交通流量調查資料(1150930)」兩頁PDF均保存原bytes；PyMuPDF解析42個超連結，再依年度列及類型選出八個目錄。類別目錄的相對檔案超連結在PyMuPDF為kind=3/file，不能只取uri而誤認沒有連結。',
      '', '[官方資料頁](https://bote.gov.taipei/cp.aspx?n=E0C93DC334AE8028)；[原索引PDF](sources/index/114年度官網交通流量調查資料(1150930).pdf)；[八目錄清冊](catalogue_registry.json)。',
      '', '先查年度整包：本次檢查官方頁、目錄PDF、相關公開資料大平臺目錄及公開搜尋，未找到可直接取得113／114完整年度數據的官方ZIP／單一CSV／整份報告。374-byte的資料大平臺CSV為cp950編碼，只有一筆指向舊113索引的網址，不是交通量表。107年委託報告頁明示限閱，未嘗試取得受限報告；108年目錄未列下載檔，不把舊年度報告當本次資料。這是本次所查入口的結果，不證明任何其他官方管道都不存在。',
      '', '主資料均由目錄實際連結取得XLSX、PDF、HTM。HTM為Excel框架頁，另沿公開filelist、frame、worksheet、圖像與樣式引用補抓附件；沒有猜測未列URL、繞過權限、使用付費API或執行JavaScript，因此不需Playwright。',
      '', '程式：[acquire_surveys.py](acquire_surveys.py)、[audit_surveys.py](audit_surveys.py)、[spatial_feasibility.py](spatial_feasibility.py)、[deliver_audit.py](deliver_audit.py)、[verify_audit.py](verify_audit.py)。最多兩條下載連線；主要檔每次至少1.5秒，HTML附件初期0.75秒、後期0.25秒，另遵守可讀robots的crawl-delay。401／403／429即停，不以改IP／憑證或驗證繞過；404／410視明確失效連結，其他暫時錯誤最多三次退避重試。',
      '', '已驗證快取按URL及本機SHA跳過；partial檔支援HTTP Range／If-Range，伺服器回200則重新寫partial而非錯誤append。原始檔名保留，Windows不合法字元才有明示替換／同名不同內容加URLhash區別。逐筆journal與分批cache checkpoint支援中斷接續；OneDrive曾暫時鎖住HTML cache原子替換，僅重試本機IO並核對已保存SHA，沒有改ACL／安全設定。腳本執行中斷及重啟不等於新增模型或來源下載失敗。',
      '', '## 2. 完整清冊與下載完整性','',
      md_table(['年度','類別','目錄列／分檔記錄','類型內主站號','主要檔連結','成功','失敗','未嘗試'],
        [[g['year'],catzh[g['category']],g['catalogue_record_count'],g['physical_station_code_count'],g['expected_primary_files'],g['successful_primary_files'],g['failed_primary_files'],g['not_attempted_primary_files']] for g in groups]),
      '',f"主要檔成功{len(data_success)}／{quality['primary_expected']}；已取得HTML附件{len(render_success)}份。全清冊成功{len(success)}份、失敗{len(failures)}筆；成功來源合計{sum(r['bytes'] for r in success):,} bytes（按實體來源檔，含證據／附件，不代表獨立觀測）。",'',
      '113年依類型內主站號得到206／5／23／17，與決算參考相符；這是下載目錄實數核對，不是假設網站一定完整。路口EI089、NI035各有(1)/(2)分檔，行人P014有上下午／離峰，故目錄列數較多。114年路口另有EI089、NI015、SI013、SI014分檔。跨類型可能同址，不能把各類主站號加總當全市獨立地理位置數。',
      '', '[source_registry.csv](source_registry.csv)逐URL來源／角色；[download_manifest.csv](download_manifest.csv)列原名、網址、日期、HTTP、大小、SHA、快取／續傳與結果；[download_failures.csv](download_failures.csv)保留失敗；[duplicate_content_groups.csv](duplicate_content_groups.csv)以SHA辨識同bytes來源，不因檔名相似刪掉年度或站點。',
      '', '兩個失效PDF為113年度路口SI023與SI026；兩站的XLSX及HTM均已取得，沒有將PDF失效誤記成整站資料缺失。',
      '', md_table(['年度','類型／站點','HTTP','來源','錯誤'],[[r['year'],r['station_key'],r['http_status'],r['source_url'],r['error']] for r in failures]) if failures else '本次清冊沒有最終下載失敗。',
      '', '## 3. 資料結構與全部檔案品質','',
      'XLSX使用標準OOXML ZIP/XML逐工作表讀取，不安裝或更改既有環境套件；不啟動Excel、不執行macro／公式／外部連結。保存工作表名稱、儲存格型態、合併欄、cached公式值／錯誤、原始時間列、車種／轉向標籤及圖像成員數。PDF逐頁抽文字並核對日期、星期與時段；HTM盤點frame及附件引用。原值／零／空白／錯誤皆保留，沒有數據清理或交通量預測。',
      '', '[全部主要檔案結構與可讀性](file_quality_inventory.csv)、[每站完整初審](survey_station_inventory.csv)、[每檔JSON證據](analysis/file_audits/)、[各組日期與品質](coverage_quality_summary.csv)。',
      '', ('HTML附件另逐檔核對bytes與SHA；圖片以Pillow讀取尺寸、格式及verify，XML依原格式解析，Office樣式／二進位只檢查非空而不執行。附檔內容讀取未通過'+str(len(supporting['content_read_failures']))+'件、圖像EXIF帶GPS欄位'+str(supporting['image_EXIF_GPS_field_files'])+'件；照片metadata即使有GPS也不自動當調查站點。詳[supporting_resource_inventory.csv](supporting_resource_inventory.csv)。' if supporting else 'HTML附件讀回仍在進行中。'),
      '', f"內容解析失敗{len(quality['content_parse_failures'])}件；XLSX含原始Excel錯誤值（t=e）的站點分檔記錄{len(bad_formula)}筆；日期／星期／目錄年度待核對記錄{len(mismatch_dates)}筆。錯誤值不代表所有原始車輛數都錯，也不可以把錯誤PCU／比例欄當有效。t=e不證明本檔仍保留計算公式，實際formula_cells與缺cached值另列；逐格位置在相應file_audits JSON。",'',
      f"逐格原始錯誤值共{len(excel_errors)}格，其中原始「調查」工作表{sum(r['in_raw_survey_sheet'] for r in excel_errors)}格；空白範本或零分母等來源成因尚未逐格確認，不能把全部錯誤都等同有效觀測受損。詳[Excel錯誤值](excel_error_inventory.csv)、[日期星期衝突](date_weekday_conflicts.csv)。保留原標籤與日曆推算兩者，不自動更正。",'',
      md_table(['代表檔','日期','原始時間列間隔min','標示時間聯集min','有一般數值列時間聯集min','PCU標籤','cached錯誤格'],rows),
      '', '代表路口含「基本／調查／表／圖」；路段含「基本／調查／表(主幹道)／表(匝道)」；行人含行人與干擾車流資料。原始車輛數（輛）和PCU為不同欄／目標，不能互相替代，車種當量不得從另一類表或另一年直接套用。行人數（人）與干擾車流（輛）也分開。',
      '', md_table(['年度／類別','實讀車種標籤','轉向／動作標籤','基本表方向標籤','時間格式尚待人工判讀記錄'],
        [[str(g['year'])+'/'+catzh[g['category']],g.get('vehicle_labels',[]),g.get('turn_labels',[]),sorted({v.split('=')[0] if '=' in v else v for v in g.get('basic_direction_labels',[])}),g.get('raw_time_parser_unresolved_records')] for g in groups]),
      '', '車種／轉向欄按原標籤記錄；「機車二段」不擅改為獨立車種。路段表可用進城／出城或目的地描述方向，沒有A–H代碼不表示缺少方向資料。另存的raw_direction_codes可能包含範本未實際使用的方向，不能直接當有效approach數。PCU／輛欄存在與數值可讀不等於所有彙總公式都合格。',
      '', '代表PDF已另渲染並目視核對：[路口](analysis/representative_previews/intersection_113.png)、[路段](analysis/representative_previews/road_113.png)、[行人](analysis/representative_previews/pedestrian_114.png)、[圓環](analysis/representative_previews/roundabout_114.png)。這四頁檢視不表示全部圖像已人工定位或全表數值均已獨立重算。',
      '', '代表性跨格式／表內差異：113 A001的17:30–18:30進城，XLSX「基本」G15/H15列交通量3532；「表(主幹道)」A10/Y10為同一時段、PCU值3531.3799999999997；PDF第一頁展示3531。保留原值並列為待核對的彙整／四捨五入口徑，不擅改為同值，也不斷言唯一成因。詳[代表性目視與儲存格核對證據（Codex協助）](analysis/representative_manual_review.json)。',
      '', '時間欄位為本次原表的標示／填值證據，非已核准完整觀測制度。多數原始列為15分鐘，展示表有固定或滑動的一小時；重疊尖峰窗不得重複加總。保留數值填入與全零列狀態，不把全零自動判為未調查，也不把空白當0。原始XLSX時間範圍可能較PDF展示範圍長，不能只看PDF或只看標籤就推成年均暴露。',
      '', md_table(['年度／類別','實際日期數','日期起迄','星期','原始列間隔min','PCU標籤分檔','含車輛單位分檔'],
        [[str(g['year'])+'/'+catzh[g['category']],len(g['dates']),(' ～ '.join([min(g['dates']),max(g['dates'])]) if g['dates'] else '未確認'),g['weekdays'],g['raw_interval_lengths_minutes'],g['pcu_station_records'],g['raw_vehicle_count_station_records']] for g in groups]),
      '', '單站多為指定日、指定晨昏／特定時段的調查，目錄年更新不等於每天或全年連續量測。日期必須從實際表讀回；不能用目錄113／114當成每站都同日或整年觀測。未建立全年、季節、週末／平日與深夜外推所需抽樣權重或代表性。',
      '', md_table(['年度／類別','主站號：不同日期標籤數之分布','分檔：有數值列涵蓋分鐘數之分布'],
        [[str(g['year'])+'/'+catzh[g['category']],dict(collections.Counter(r['distinct_date_labels'] for r in frequency if r['year']==g['year'] and r['category']==g['category'])),
          dict(collections.Counter(str(r['clock_minutes_with_plain_numeric_measurements']) for r in stations if r['year']==g['year'] and r['category']==g['category']))] for g in groups]),
      '', '上述分鐘數是原始表有一般數值填入的時間列聯集；可能含合法全零列，不把全零或時間範本自行判為真實觀測／缺失。詳細[調查頻率清冊](survey_frequency_inventory.csv)保留站號、日期與分檔對應。',
      '', md_table(['年度／類別','分檔數','06–09有填值列','09–17有填值列','17–19有填值列','19–22有填值列','22–06有填值列'],
        [[g['year']+'/'+catzh[g['category']],g['records']]+[g[t+'_records_with_filled_rows'] for t in ['T1_06_09','T2_09_17','T3_17_19','T4_19_22','T5_22_06']] for g in bin_summary]),
      '', '此表只問原始表在各研究時段是否有任何可讀一般數值列，不能當整段時數、各方向或全年均已涵蓋。[逐站時段盤點](research_time_bin_coverage.csv)另列分鐘數與整個時段是否填滿；未把日期移位或將部分時段補成完整五時段。',
      '', '## 4. 跨年共同站點與地理涵蓋','',
      md_table(['類別','共同主站號','共同正規化站名','主站號＋站名均同','座標確認同址'],
        [[catzh[r['category']],r['common_physical_station_codes'],r['common_exact_normalized_names'],r['common_code_and_name_pairs'],r['coordinate_verified_common_locations']] for r in cross]),
      '', '站名正規化只用NFKC、去空白及臺→台；不把相似路名或附近地點硬併。站號可能重編或重用，站名也可能只是標點、道路順序或文字改變。以上是目錄共同性，不是座標確認的固定panel；[cross_year_station_matching.csv](cross_year_station_matching.csv)完整列兩年原名與衝突。',
      '', f"全部已讀主要資料中，明示座標標籤待審記錄{len(coord_labels)}筆；沒有自行指定調查經緯度。照片、簡圖、道路名稱、OSM幾何交點、目前VD座標都不自動成為調查站座標。沒有可靠站點／調查路段幾何時，真實行政區／里覆蓋數、監測道路長度及與VD同址比例均NA，不是0。",'',
      '為評估後續匹配成本，另對原15類OSM道路做名稱候選審查：NFKC／臺台／去空白，再去道路段號形成**放寬的道路家族候選**。相交線可能是高架／地面、分隔車道或不同交點；沒有選第一點、吸附、取centroid或把候選寫入正式資料。',
      '', md_table(['年度','完整放寬路名匹配分檔','有幾何交點候選分檔','候選可能涉及里數','候選涉及區數','已確認實際涵蓋里數'],
        [[r['year'],r['complete_relaxed_name_match_records'],r['records_with_geometric_crossing_candidates'],r['potential_candidate_village_count'],len(r['potential_candidate_districts']),r['actual_covered_village_count']] for r in spatial['groups']]),
      '', '**候選里數／區數不是調查覆蓋率**，亦不是可靠上下界；未匹配路名不證明沒有調查。有單一道路名稱的路段／橋梁站尤其缺少調查截面／端點，不能把整條同名路長當監測路長。',
      '', '[osm_name_match_candidates.csv](osm_name_match_candidates.csv)包含原名、候選OSM way ID與限制；[unconfirmed_geometric_crossings.csv](unconfirmed_geometric_crossings.csv)僅為待審幾何候選，禁止當已確認survey坐標使用。',
      '', '## 5. VD與四個案例里的覆蓋問題','',
      f"VD比對只使用既有726筆位置表（來源UpdateTime：{spatial['VD_source_UpdateTime']}），未呼叫新VD或付費API。它是既有較晚的設備快照，不能證明2024／2025實際運作或服務路段。",'',
      md_table(['年度','站點分檔有同名道路VD','同名道路的不同VD設備','真正空間同址／有效暴露重疊'],
        [[r['year'],r['same_road_name_vd_station_records'],r['same_road_name_unique_vd_devices'],r['actual_survey_vd_colocation']] for r in spatial['groups']]),
      '', '以上僅為道路名稱層級的候選重疊，沒有計算或假稱站點距離／同址比例，也不能由目前設備位置回推歷史流量。',
      '', md_table(['年度','里','固定里碼','幾何候選站點','同名道路均存在候選','確認涵蓋'],
        [[r['year'],r['village'],r['village_id'],r['crossing_candidate_station_keys'],r['all_road_families_present_station_keys'],r['confirmed_survey_coverage']] for r in spatial['case_villages']]),
      '', '名山有候選不等於調查截面已確認位於里內；其他三里沒有候選也不證明未受調查。四里皆需官方定位或人工逐圖審查後才能確定。保留原固定里界，不重做事故歸里、不改案例、不新增事故—站點配對。',
      '', '## 6. 使用、再散布與適用性','',
      '[官方資料開放宣告](https://bote.gov.taipei/cp.aspx?n=8FC866F8D920A808)採政府資料開放授權條款第1版並要求註明出處；其範圍與第三方著作、個資及特別聲明例外需一併保留。頁尾較保守文字仍存在，不以頁尾或private repo單獨推論整包再散布資格。原來源與權利證據留在sources/evidence；未取得限閱報告、不購買資料。OSM候選參照另依OSM contributors／Geofabrik ODbL1.0標示，不把不同來源權利混在一起。',
      '', '適用性：可作已定位特定調查日／時間、方向／轉向與車種的道路使用描述及未來局部研究可行性證據；原始15分鐘表較單看PDF有更多可審資訊。但地點選擇、日期／時段代表性、分方向分母、主幹道／匝道、行人與干擾車流、PCU與輛的目標差異，以及未確認定位，都使它目前不適合作456里2024–2025全年事故模型的完整交通暴露offset。沒有正式VKT、AADT／ADT、季節補值或交通量預測。',
      '', '下一步建議僅供人工審查：先檢視失效連結與原Excel錯誤值，再對有限站點逐圖確認位置、調查截面、方向及原始有效時間列；確認同址跨年身份和道路／事故空間分母相容。若需要重算PCU、整併交通量、配對事故或建立新模型，須另外授權。本輪沒有進行上述工作。',
      '', '## 7. 重現、保護與停止點','',
      '在研究工作包根使用原.venv，不更新套件。依序執行以下階段；已有快取會按SHA讀回，沒有必要重新取得固定來源。首次取得日期與此次下載時間均保留在清冊，不把重讀時間冒充調查日期。',
      '', '```powershell',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py bootstrap',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py catalogues',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py plan',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py evidence',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py download',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py html-dependencies --year 113',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py html-dependencies --year 114',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/acquire_surveys.py html-combine',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/audit_surveys.py',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/audit_surveys.py supporting',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/spatial_feasibility.py',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/deliver_audit.py',
      r'& .\.venv\Scripts\python.exe -B -X utf8 data/temp/traffic_volume_survey_feasibility/verify_audit.py','```',
      '', '最後的verify_audit.py獨立重讀來源PDF連結、清冊、全部成功來源的bytes／SHA、定位空值與11個保護pins，產出independent_verification.json及本暫存包的audit_output_manifest.json；不呼叫下載或生產解析helper。此驗證不取代人工研究審查、完整數值重算或定位確認。',
      '', '資料已保存在113／114及四類子目錄，沒有正式納入Dataset B。PROJECT、RESEARCH_HANDOVER、原里界、原道路、既有VD、P21 checkpoint與封存manifest共11個具名來源／控制pins前後一致，見[protected_inputs.json](protected_inputs.json)。未改其他研究檔、未做Git寫入或環境／ACL變動。',
      '', '**本次僅取得、清冊、初步品質與候選涵蓋審查；新增模型0、付費API0、購買0、正式VKT0。P21 STOP保持，正式完成度未更新。完成後停止，等待人工研究審查。**','']
    (OUT/'Traffic_Volume_Survey_Acquisition_and_Feasibility_Report.md').write_text('\n'.join(lines),encoding='utf-8',newline='\n')
    readme=['# 年度交通流量調查：獨立取得與可行性稽核','',f'更新：{now()}；狀態：'+('下載嘗試完成，待人工研究審查。' if complete else '下載中；目前報告不是最終版。'),'',
      '[完整報告](Traffic_Volume_Survey_Acquisition_and_Feasibility_Report.md)說明來源、結果、限制、執行順序與停止點。',
      '', '- `113/`、`114/`：依intersections／roundabouts／road_sections／pedestrians分類；catalogue保留原目錄，stations保留原XLSX／PDF／HTM及HTML附件。',
      '- `source_registry.csv`：逐URL來源、發現依據、角色與權利證據。',
      '- `download_manifest.csv`：下載成功／失敗、原檔名、網址、日期、HTTP、bytes與SHA256。',
      '- `download_failures.csv`：最終失敗或未嘗試項目，勿當作不存在的調查。',
      '- `survey_station_inventory.csv`：525個目錄分檔記錄的日期、時段、分類、品質與定位狀態。',
      '- `coverage_quality_summary.csv`、`file_quality_inventory.csv`：八組彙整與逐主要檔檢查。',
      '- `cross_year_station_matching.csv`：跨年站號／站名衝突；禁止只按站號連接。',
      '- `excel_error_inventory.csv`、`date_weekday_conflicts.csv`、`research_time_bin_coverage.csv`：原Excel錯誤值、日期星期衝突與逐站五時段填值範圍。',
      '- `supporting_resource_inventory.csv`：全部HTML附件SHA、格式／圖片尺寸與讀回結果。',
      '- `osm_name_match_candidates.csv`、`case_village_coverage_audit.csv`：名稱候選，不是確認定位或真實覆蓋率。',
      '- `analysis/`：逐檔OOXML／PDF結構、來源文字及審查證據；`sources/`：索引、政策、整包取得可行性證據。',
      '- `request_journal.jsonl`、`html_request_journal*.jsonl`及各cache：斷點接續；不要手改SHA或將失敗改成功。',
      '- `verify_audit.py`：最終獨立讀回；結果為independent_verification.json，暫存包逐檔索引為audit_output_manifest.json。兩者不代表正式研究驗收。',
      '', 'CSV為UTF-8 with BOM，清單／字典欄使用JSON字串；未知或未確認的純量留空。留空座標、行政區／里或覆蓋率均不可補0。日期為原資料標籤的解析結果，下載時間另用Asia/Taipei時區ISO格式記錄。',
      '', '先讀報告及失敗／Excel錯誤值，再開原始XLSX／PDF對照。HTM相對附件與原目錄結構保留，但實際離線顯示仍受瀏覽器／舊Office框架支援影響。日期、數值填入及PCU可靠性尚未取得正式研究資格。',
      '', '未定位站點不可填入推測座標；OSM幾何候選與同名道路VD不能當實際同址。沒有可靠調查路段幾何，監測路長、456里實際覆蓋率與VKT均不建立。',
      '', '本次沒有付費、模型、正式Dataset B更新、Git寫入或研究進度更新；P21 STOP保持。等待人工研究審查。','']
    (OUT/'README.md').write_text('\n'.join(readme),encoding='utf-8',newline='\n')
    save_json(OUT/'audit_status.json',dict(created_at=now(),status='completed_pending_human_research_review' if complete else 'acquisition_in_progress',
        primary_expected=quality['primary_expected'],primary_success=len(data_success),primary_failures=quality['primary_failed'],
        html_supporting_success=len(render_success),all_download_success=len(success),all_download_failures=len(failures),
        source_bytes=sum(r['bytes'] for r in success),models_fit=0,paid_API_calls=0,formal_VKT=0,
        formal_progress_updated=False,P21_STOP=True,Dataset_B_updated=False,Git_writes=0,human_review='Pending'))
    protect()
    print(json.dumps(json.loads((OUT/'audit_status.json').read_text(encoding='utf-8')),ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__': deliver()
