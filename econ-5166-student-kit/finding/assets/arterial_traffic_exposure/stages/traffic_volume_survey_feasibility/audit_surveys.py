"""Read-only source inspection and temporary feasibility inventories. Never fit models.

OOXML is inspected with zipfile/XML; Excel formulas/macros/links are not executed.
All geographic name matches are candidates, never invented survey coordinates.
"""
from pathlib import Path, PurePosixPath
from datetime import datetime,timedelta
import collections
import csv
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from PIL import Image
from urllib.parse import urlsplit
import pymupdf
from bs4 import BeautifulSoup
from acquire_surveys import OUT,ROOT,sha,save_json,write_csv,now,protect

NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
RELNS='{http://schemas.openxmlformats.org/package/2006/relationships}'
RID='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
VEHICLE_WORDS=['大型車','大客車','大貨車','砂石車','聯結車','公車','小型車','小客車','小貨車','大型重型機車','重型機車','機車','機車二段','自行車','腳踏車','大','小','機']
TURN_WORDS=['左轉','直進','直行','直走','右轉','迴轉','上匝道','下匝道','紅燈右轉','綠燈右轉','綠燈左轉','逆向']
COORD_WORDS=['經度','緯度','座標','longitude','latitude','WGS84','TWD97','TWD67']
DATE=re.compile(r'(?<!\d)((?:19|20)\d{2}|11[34])[./年-](\d{1,2})[./月-](\d{1,2})(?:日)?\s*(?:[（(](Mon|Tue|Wed|Thu|Fri|Sat|Sun)[）)])?',re.I)
CLOCK=re.compile(r'^(\d{1,2})[:：](\d{2})(?::00)?$')
RANGE=re.compile(r'(\d{1,2}[:：]\d{2})\s*[~～\-–至]\s*(\d{1,2}[:：]\d{2})')

def dates(text):
    result=[]
    for match in DATE.finditer(text):
        year,month,day=map(int,match.group(1,2,3)); year=year+1911 if year<1911 else year
        try: dayobj=datetime(year,month,day)
        except ValueError: continue
        printed=match[4]
        result.append(dict(raw=match[0],date=dayobj.date().isoformat(),weekday=dayobj.strftime('%a'),
            printed_weekday=printed,weekday_matches=None if not printed else printed.lower()==dayobj.strftime('%a').lower()))
    return list({(x['date'],x['printed_weekday']):x for x in result}.values())

def clock(value):
    m=CLOCK.fullmatch(str(value).strip())
    if not m: return None
    h,minute=map(int,m.groups())
    return h*60+minute if h<=24 and minute<60 and (h<24 or minute==0) else None

def norm(text):
    return re.sub(r'\s+','',str(text)).replace('臺','台').replace('～','~').replace('－','-')

def xlsx_inspect(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        shared=[]
        if 'xl/sharedStrings.xml' in z.namelist():
            for item in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',NS):
                shared.append(''.join(t.text or '' for t in item.iter('{'+NS['s']+'}t')))
        rels={n.get('Id'):n.get('Target') for n in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        workbook=ET.fromstring(z.read('xl/workbook.xml'))
        sheets=[]; allstrings=[]; formula_errors=[]; external=[]; raw_intervals=[]; raw_interval_rows=[]; raw_directions=set(); basic_directions=set(); label_date_values=[]
        for sheet in workbook.findall('s:sheets/s:sheet',NS):
            target=rels[sheet.get(RID)]
            filename=target.lstrip('/') if target.startswith('/') else 'xl/'+target
            xml=ET.fromstring(z.read(filename)); cells=[]; cellmap={}; numbers=0; formula_count=0; missing_cache=0
            for cell in xml.findall('.//s:c',NS):
                raw=cell.findtext('s:v',None,NS); kind=cell.get('t','n')
                if kind=='s': value=shared[int(raw)] if raw is not None else ''
                elif kind=='inlineStr': value=''.join(t.text or '' for t in cell.findall('.//s:t',NS))
                else: value=raw or ''
                formula=cell.findtext('s:f',None,NS)
                if formula is not None:
                    formula_count+=1; missing_cache+=int(raw is None)
                    if '[' in formula: external.append(dict(sheet=sheet.get('name'),cell=cell.get('r'),formula=formula))
                if kind=='e': formula_errors.append(dict(sheet=sheet.get('name'),cell=cell.get('r'),value=value))
                if value!='':
                    item=dict(cell=cell.get('r'),value=value,type=kind,formula=formula)
                    cells.append(item); cellmap[cell.get('r')]=item
                    if kind in ('s','inlineStr','str'): allstrings.append(str(value))
                    elif kind=='n':
                        try: float(value); numbers+=1
                        except ValueError: pass
            # A labelled numeric Excel date is decoded only next to a date label.
            for cell in cells:
                if '基本' in sheet.get('name','') and norm(cell['value']).rstrip(':：')=='方向':
                    address=re.match(r'([A-Z]+)(\d+)',cell['cell'])
                    for other in cells:
                        target=re.match(r'([A-Z]+)(\d+)',other['cell'])
                        if int(address[2])<=20 and target[2]==address[2] and re.fullmatch('[A-H]',str(other['value']).strip()):
                            road=cellmap.get(target[1]+str(int(target[2])+1),{}).get('value','')
                            if norm(road) not in ('','-','0','__MISSING__'):
                                basic_directions.add(str(other['value']).strip()+'='+str(road).strip())
                if '基本' in sheet.get('name','') and int(re.search(r'\d+',cell['cell'])[0])<=12 and re.search('進城|出城',str(cell['value'])):
                    basic_directions.add(str(cell['value']).strip())
                if norm(cell['value']) in ('日期：','日期:','調查日期：','調查日期:'):
                    m=re.match(r'([A-Z]+)(\d+)',cell['cell']); col=m[1]; row=m[2]
                    number=0
                    for ch in col: number=number*26+ord(ch)-64
                    for step in (1,2):
                        n=number+step; letters=''
                        while n: n,r=divmod(n-1,26); letters=chr(65+r)+letters
                        other=cellmap.get(letters+row)
                        if other and other['type']=='n':
                            try:
                                value=float(other['value'])
                                if 40000<value<50000: label_date_values.append(dict(sheet=sheet.get('name'),cell=other['cell'],excel_serial=value,date=(datetime(1899,12,30)+timedelta(days=value)).date().isoformat()))
                            except ValueError: pass
            raw_sheet='調查' in sheet.get('name','')
            if raw_sheet:
                rowmap=collections.defaultdict(list); rowcells=collections.defaultdict(list)
                for cell in cells:
                    m=re.match(r'([A-Z]+)(\d+)',cell['cell']); minute=clock(cell['value'])
                    rowcells[int(m[2])].append(cell)
                    if minute is not None: rowmap[int(m[2])].append((m[1],minute))
                    if m[1]=='A' and re.fullmatch(r'[A-H]',str(cell['value']).strip()): raw_directions.add(str(cell['value']).strip())
                for row,items in rowmap.items():
                    items.sort(key=lambda v:(len(v[0]),v[0]))
                    if len(items)>=2:
                        start,end=items[0][1],items[1][1]
                        if 0<end-start<=120:
                            raw_intervals.append((start,end))
                            measurement=[]
                            for c in rowcells[row]:
                                address=re.match(r'([A-Z]+)(\d+)',c['cell'])
                                if int(address[2])==row and c['type']=='n' and c['formula'] is None and (len(address[1]),address[1])>(len(items[1][0]),items[1][0]):
                                    try: measurement.append(float(c['value']))
                                    except ValueError: pass
                            raw_interval_rows.append(dict(sheet=sheet.get('name'),row=row,start=start,end=end,
                                plain_numeric_measurement_cells=len(measurement),positive_plain_numeric_cells=sum(v>0 for v in measurement),
                                zero_plain_numeric_cells=sum(v==0 for v in measurement)))
            strings=[str(c['value']) for c in cells if c['type'] in ('s','inlineStr','str')]
            sheets.append(dict(name=sheet.get('name'),state=sheet.get('state','visible'),xml_member=filename,
                nonempty_cells=len(cells),numeric_cells=numbers,formula_cells=formula_count,formula_missing_cache=missing_cache,
                dimension=xml.find('s:dimension',NS).get('ref') if xml.find('s:dimension',NS) is not None else None,
                sample_cells=cells[:40],time_labels=sorted({str(c['value']) for c in cells if clock(c['value']) is not None}),
                merged_ranges=[n.get('ref') for n in xml.findall('s:mergeCells/s:mergeCell',NS)]))
        text='\n'.join(allstrings)
        date_values=dates(text)
        for d in label_date_values:
            if d['date'] not in {x['date'] for x in date_values}:
                day=datetime.fromisoformat(d['date']); date_values.append(dict(raw='labelled Excel serial '+str(d['excel_serial']),date=d['date'],weekday=day.strftime('%a'),printed_weekday=None,weekday_matches=None))
        return dict(sheets=sheets,sheet_names=[s['name'] for s in sheets],dates=date_values,labelled_date_cells=label_date_values,
            raw_time_intervals_minutes=[list(v) for v in sorted(set(raw_intervals))],raw_interval_lengths_minutes=sorted({b-a for a,b in raw_intervals}),
            raw_time_interval_rows=raw_interval_rows,
            raw_directions=sorted(raw_directions),basic_direction_labels=sorted(basic_directions),vehicle_labels=[s for s in VEHICLE_WORDS if s in allstrings],
            turn_labels=[s for s in TURN_WORDS if any(s in v for v in allstrings)],
            pcu_label_present=bool(re.search(r'PCU|P[.]C[.]U',text,re.I)),raw_vehicle_unit_present='輛' in text,
            pedestrian_label_present='行人' in text,coordinate_label_evidence=[v for v in allstrings if any(s.lower() in v.lower() for s in COORD_WORDS)],
            excel_error_cells=formula_errors,external_formula_references=external,
            embedded_media_count=sum(n.startswith('xl/media/') for n in z.namelist()),
            workbook_external_link_members=[n for n in z.namelist() if n.startswith('xl/externalLinks/')],
            vba_members=[n for n in z.namelist() if 'vba' in n.lower()],
            _strings=allstrings)

def inspect_file(record):
    p=OUT/record['local_path']; digest=sha(p); assert digest==record['sha256']
    saved=OUT/'analysis/file_audits'/(digest+'.json')
    if saved.exists():
        prior=json.loads(saved.read_text(encoding='utf-8'))
        if prior.get('parser_version')==4: return prior
    result=dict(parser_version=4,sha256=digest,bytes=p.stat().st_size,format=p.suffix.lower(),read_status='success')
    try:
        if p.suffix.lower()=='.xlsx':
            result.update(xlsx_inspect(p)); strings=result.pop('_strings')
            target=OUT/'analysis/extracted_text'/(digest+'.txt'); target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text('\n'.join(strings),encoding='utf-8')
            result['extracted_text_path']=target.relative_to(OUT).as_posix()
        elif p.suffix.lower()=='.pdf':
            doc=pymupdf.open(p); texts=[page.get_text() for page in doc]
            result.update(pages=len(doc),text_characters=sum(map(len,texts)),empty_text_pages=sum(not t.strip() for t in texts))
            text='\n\n'.join(texts)
            result.update(dates=dates(text),time_ranges=sorted(set(m[0] for m in RANGE.finditer(text))),
                pcu_label_present=bool(re.search(r'PCU|P[.]C[.]U',text,re.I)),raw_vehicle_unit_present='輛' in text,
                pedestrian_label_present='行人' in text,coordinate_label_evidence=[line for line in text.splitlines() if any(s.lower() in line.lower() for s in COORD_WORDS)])
            target=OUT/'analysis/extracted_text'/(digest+'.txt'); target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(text,encoding='utf-8'); result['extracted_text_path']=target.relative_to(OUT).as_posix()
        elif p.suffix.lower() in ('.htm','.html'):
            soup=BeautifulSoup(p.read_bytes(),'html.parser')
            refs=[dict(tag=n.name,attribute='src' if n.get('src') else 'href',value=n.get('src') or n.get('href')) for n in soup.select('[src],link[href],a[href]')]
            result.update(frames=len(soup.select('frame,iframe')),references=refs,text_characters=len(soup.get_text(' ',strip=True)),tables=len(soup.select('table')))
        else: result.update(read_status='unsupported_format')
    except Exception as error: result.update(read_status='failed',error=repr(error))
    save_json(saved,result)
    return result

def union_minutes(intervals):
    covered=set()
    for start,end in intervals: covered.update(range(start,end))
    return covered

def supporting_resources():
    if not (OUT/'html_dependency_summary.json').exists(): return None
    jobs=json.loads((OUT/'html_dependency_plan.json').read_text(encoding='utf-8'))
    cache=json.loads((OUT/'html_cache.json').read_text(encoding='utf-8'))
    results=[]; checked={}
    for index,job in enumerate(jobs,1):
        record=cache.get(job['url'],{}); item=dict(station_key=job['station_key'],source_url=job['url'],download_status=record.get('status','not_attempted'))
        if record.get('status')=='success':
            path=OUT/record['local_path']; digest=sha(path); assert digest==record['sha256']
            if digest not in checked:
                check=dict(read_status='success',file_type=path.suffix.lower(),width=None,height=None,exif_gps_present=None)
                try:
                    if path.suffix.lower() in ('.png','.jpg','.jpeg','.gif','.bmp','.tif','.tiff'):
                        with Image.open(path) as im:
                            check.update(image_format=im.format,width=im.width,height=im.height,
                                exif_gps_present=34853 in im.getexif())
                        # EXIF access can load image data and invalidate Pillow's
                        # verify precondition. Verify a freshly opened stream.
                        with Image.open(path) as im:
                            im.verify()
                    elif path.suffix.lower() in ('.htm','.html'):
                        raw=path.read_bytes(); assert raw.strip()
                        check.update(table_tags=raw.lower().count(b'<table'),frame_tags=raw.lower().count(b'<frame'))
                    elif path.suffix.lower()=='.xml': ET.fromstring(path.read_bytes())
                    else:
                        assert path.stat().st_size>0
                        check['read_status']='nonempty_binary_or_style_not_executed'
                except Exception as error: check.update(read_status='failed',error=repr(error))
                checked[digest]=check
            item.update(local_path=record['local_path'],bytes=record['bytes'],sha256=digest,**checked[digest])
        results.append(item)
        if index%2000==0: print('Supporting resources read-back '+str(index),flush=True)
    write_csv('supporting_resource_inventory.csv',results)
    summary=dict(expected=len(jobs),successful_downloads=sum(r['download_status']=='success' for r in results),
        failed_downloads=sum(r['download_status']=='failed' for r in results),
        content_read_failures=[r for r in results if r.get('read_status')=='failed'],
        image_files=sum(r.get('width') is not None for r in results),
        image_EXIF_GPS_field_files=sum(r.get('exif_gps_present') is True for r in results),
        image_EXIF_GPS_qualification='Photo metadata, if present, is not automatically a verified survey station coordinate',
        unique_content_objects_checked=len(checked))
    save_json(OUT/'analysis/supporting_resource_summary.json',summary)
    return summary

def run():
    protect()
    plan=json.loads((OUT/'acquisition_plan.json').read_text(encoding='utf-8'))
    stations=json.loads((OUT/'station_catalogue_records.json').read_text(encoding='utf-8'))
    cache=json.loads((OUT/'request_cache.json').read_text(encoding='utf-8'))
    grouped=collections.defaultdict(list)
    for row in plan: grouped[row['station_key']].append(row)
    file_rows=[]; inventory=[]; errors=[]
    for i,station in enumerate(stations,1):
        files=grouped[station['station_key']]; successful=[]; audits={}; state_counts=collections.Counter()
        for source in files:
            record=cache.get(source['url'],{})
            state=record.get('status','not_attempted'); state_counts[state]+=1
            if state=='success':
                audit=inspect_file(record); audits[source['format']]=audit; successful.append(record['local_path'])
                file_rows.append(dict(station_key=station['station_key'],year=station['year'],category=station['category'],
                    source_url=source['url'],local_path=record['local_path'],format=source['format'],sha256=record['sha256'],
                    bytes=record['bytes'],read_status=audit['read_status'],audit_path='analysis/file_audits/'+record['sha256']+'.json',
                    pages=audit.get('pages'),sheet_names=audit.get('sheet_names'),empty_text_pages=audit.get('empty_text_pages'),
                    dates=audit.get('dates'),coordinate_label_count=len(audit.get('coordinate_label_evidence',[])),
                    excel_error_count=len(audit.get('excel_error_cells',[])),formula_missing_cache=sum(s['formula_missing_cache'] for s in audit.get('sheets',[]))))
                if audit['read_status']!='success': errors.append(dict(station_key=station['station_key'],local_path=record['local_path'],error=audit.get('error',audit['read_status'])))
        xlsx=audits.get('xlsx',{}); pdf=audits.get('pdf',{})
        x_dates={v['date'] for v in xlsx.get('dates',[])}; p_dates={v['date'] for v in pdf.get('dates',[])}
        intervals=xlsx.get('raw_time_intervals_minutes',[]); minutes=union_minutes(intervals)
        coords=xlsx.get('coordinate_label_evidence',[])+pdf.get('coordinate_label_evidence',[])
        record=dict(**station,expected_primary_files=len(files),downloaded_primary_files=state_counts['success'],failed_primary_files=state_counts['failed'],
            unattempted_primary_files=state_counts['not_attempted'],saved_paths=successful,formats_read=sorted(audits),
            dates=sorted(x_dates|p_dates),weekdays=sorted({v['weekday'] for a in (xlsx,pdf) for v in a.get('dates',[])}),
            printed_weekday_conflicts=[v for a in (xlsx,pdf) for v in a.get('dates',[]) if v['weekday_matches'] is False],
            survey_dates_outside_directory_year=[v for v in sorted(x_dates|p_dates) if int(v[:4])!=station['calendar_year']],
            pdf_xlsx_date_agreement=None if not x_dates or not p_dates else x_dates==p_dates,
            survey_sheet_names=xlsx.get('sheet_names',[]),raw_interval_lengths_minutes=xlsx.get('raw_interval_lengths_minutes',[]),
            labelled_clock_minutes_from_raw_sheet=len(minutes) if intervals else None,raw_intervals_minutes=intervals,
            raw_rows_without_plain_numeric_measurements=sum(r['plain_numeric_measurement_cells']==0 for r in xlsx.get('raw_time_interval_rows',[])),
            raw_rows_with_all_zero_plain_numeric_measurements=sum(r['plain_numeric_measurement_cells']>0 and r['positive_plain_numeric_cells']==0 for r in xlsx.get('raw_time_interval_rows',[])),
            clock_minutes_with_plain_numeric_measurements=len(union_minutes([(r['start'],r['end']) for r in xlsx.get('raw_time_interval_rows',[]) if r['plain_numeric_measurement_cells']>0])) if intervals else None,
            clock_minutes_with_positive_plain_numeric_measurements=len(union_minutes([(r['start'],r['end']) for r in xlsx.get('raw_time_interval_rows',[]) if r['positive_plain_numeric_cells']>0])) if intervals else None,
            displayed_pdf_time_ranges=pdf.get('time_ranges',[]),vehicle_labels=xlsx.get('vehicle_labels',[]),turn_labels=xlsx.get('turn_labels',[]),
            raw_direction_codes=xlsx.get('raw_directions',[]),basic_direction_labels=xlsx.get('basic_direction_labels',[]),pcu_available=xlsx.get('pcu_label_present',pdf.get('pcu_label_present')),
            raw_vehicle_counts_available=xlsx.get('raw_vehicle_unit_present',pdf.get('raw_vehicle_unit_present')),
            pedestrian_fields=xlsx.get('pedestrian_label_present',pdf.get('pedestrian_label_present')),
            coordinate_label_evidence=coords,survey_coordinates_status='NO_VERIFIED_COORDINATES' if not coords else 'LABEL_DETECTED_REQUIRES_REVIEW',
            longitude=None,latitude=None,confirmed_district=None,confirmed_village_id=None,
            excel_error_count=len(xlsx.get('excel_error_cells',[])),formula_missing_cache=sum(s['formula_missing_cache'] for s in xlsx.get('sheets',[])),
            html_frames=audits.get('htm',{}).get('frames'),geographic_assignment='UNASSIGNED_NO_VERIFIED_SURVEY_LOCATION',
            full_calendar_year_exposure_available=False)
        inventory.append(record)
        if i%75==0: print('Inspected station records '+str(i),flush=True)
    write_csv('file_quality_inventory.csv',file_rows)
    write_csv('survey_station_inventory.csv',inventory)
    write_csv('content_quality_errors.csv',errors,['station_key','local_path','error'])
    save_json(OUT/'analysis/station_audit.json',inventory)
    summary=[]
    for year in (113,114):
        for category in ('intersections','roundabouts','road_sections','pedestrians'):
            rows=[r for r in inventory if r['year']==year and r['category']==category]
            summary.append(dict(year=year,calendar_year=year+1911,category=category,catalogue_record_count=len(rows),
                physical_station_code_count=len({r['physical_station_code'] for r in rows}),
                expected_primary_files=sum(r['expected_primary_files'] for r in rows),successful_primary_files=sum(r['downloaded_primary_files'] for r in rows),
                failed_primary_files=sum(r['failed_primary_files'] for r in rows),not_attempted_primary_files=sum(r['unattempted_primary_files'] for r in rows),
                dates=sorted({v for r in rows for v in r['dates']}),weekdays=sorted({v for r in rows for v in r['weekdays']}),
                raw_interval_lengths_minutes=sorted({v for r in rows for v in r['raw_interval_lengths_minutes']}),
                raw_time_parser_unresolved_records=sum(not r['raw_interval_lengths_minutes'] for r in rows),
                vehicle_labels=sorted({v for r in rows for v in r['vehicle_labels']}),
                turn_labels=sorted({v for r in rows for v in r['turn_labels']}),
                direction_codes=sorted({v for r in rows for v in r['raw_direction_codes']}),
                basic_direction_labels=sorted({v for r in rows for v in r['basic_direction_labels']}),
                coordinate_label_station_records=sum(bool(r['coordinate_label_evidence']) for r in rows),
                verified_coordinate_station_records=sum(r['longitude'] is not None for r in rows),
                pcu_station_records=sum(r['pcu_available'] is True for r in rows),raw_vehicle_count_station_records=sum(r['raw_vehicle_counts_available'] is True for r in rows),
                excel_error_station_records=sum(r['excel_error_count']>0 for r in rows),
                date_disagreement_station_records=sum(r['pdf_xlsx_date_agreement'] is False for r in rows)))
    write_csv('coverage_quality_summary.csv',summary)
    save_json(OUT/'analysis/quality_summary.json',dict(created_at=now(),primary_expected=len(plan),
        primary_downloaded=sum(r['downloaded_primary_files'] for r in inventory),primary_failed=sum(r['failed_primary_files'] for r in inventory),
        primary_not_attempted=sum(r['unattempted_primary_files'] for r in inventory),content_parse_failures=errors,groups=summary,
        source_raw_coordinates_invented=False,models_fit=0,formal_VKT_estimates=0,P21_STOP=True))
    supporting_resources()
    print(json.dumps(dict(primary_expected=len(plan),primary_downloaded=sum(r['downloaded_primary_files'] for r in inventory),
        parse_failures=len(errors),coordinate_label_records=sum(bool(r['coordinate_label_evidence']) for r in inventory)),ensure_ascii=False),flush=True)
    protect()

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(); parser.add_argument('phase',nargs='?',default='all',choices=['all','supporting'])
    args=parser.parse_args()
    if args.phase=='supporting': protect(); supporting_resources(); protect()
    else: run()
