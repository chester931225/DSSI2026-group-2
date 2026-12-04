"""Offline OOXML cell preservation and explicit, auditable raw count reshape."""
from tvp1_control import *
import zipfile,xml.etree.ElementTree as ET,posixpath,math
import pymupdf
NS={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'

def colnum(s):
    n=0
    for c in s: n=n*26+ord(c)-64
    return n
def colname(n):
    s=''
    while n: n,k=divmod(n-1,26); s=chr(65+k)+s
    return s
def ref(s):
    m=re.fullmatch(r'([A-Z]+)(\d+)',s); return int(m[2]),colnum(m[1])
def workbook(path):
    sheets={}
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        ss=[]
        if 'xl/sharedStrings.xml' in z.namelist():
            ss=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',NS)]
        rel={x.get('Id'):x.get('Target') for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        book=ET.fromstring(z.read('xl/workbook.xml'))
        for s in book.findall('m:sheets/m:sheet',NS):
            target=rel[s.get('{'+REL+'}id')]
            member=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target)
            sheet=ET.fromstring(z.read(member)); cells={}
            for c in sheet.findall('m:sheetData/m:row/m:c',NS):
                v=c.find('m:v',NS); f=c.find('m:f',NS); raw=v.text if v is not None else None; typ=c.get('t','n')
                value=ss[int(raw)] if typ=='s' and raw is not None else ''.join(c.find('m:is',NS).itertext()) if typ=='inlineStr' and c.find('m:is',NS) is not None else raw
                cells[c.get('r')]=dict(cell=c.get('r'),xml_type=typ,style=c.get('s'),raw_xml_value=raw,value=value,
                    formula=f.text if f is not None else None,formula_attributes=f.attrib if f is not None else None)
            sheets[s.get('name')]=dict(xml_member=member,dimension=sheet.find('m:dimension',NS).get('ref'),
                merged_ranges=[x.get('ref') for x in sheet.findall('m:mergeCells/m:mergeCell',NS)],cells=cells)
        media=[n for n in z.namelist() if n.startswith('xl/media/')]
    return dict(source_sha256=sha(path),sheets=sheets,media_members=media)

def get(sheet,address):
    return sheet['cells'].get(address,dict(cell=address,xml_type=None,style=None,raw_xml_value=None,value=None,formula=None,formula_attributes=None))
def resolved(sheet,address):
    row,col=ref(address)
    for span in sheet['merged_ranges']:
        a,b=map(ref,span.split(':'))
        if a[0]<=row<=b[0] and a[1]<=col<=b[1]: return get(sheet,span.split(':')[0]),span
    return get(sheet,address),address
def val(sheet,address): return get(sheet,address)['value']
def clock(v):
    if v is None: return None
    m=re.fullmatch(r'\s*(\d{1,2})[:：](\d{2})\s*',str(v))
    if m and 0<=int(m[1])<=24 and 0<=int(m[2])<60: return int(m[1])*60+int(m[2])
    return None
def vstatus(cell):
    v=cell['value']; f=cell['formula'] is not None
    if cell['xml_type']=='e': return None,'EXCEL_ERROR'
    if v is None or str(v).strip()=='': return None,'FORMULA_NO_CACHED_VALUE' if f else 'BLANK'
    try: n=float(v)
    except (ValueError,TypeError): return None,'TEXT_NONNUMERIC'
    if not math.isfinite(n) or n<0 or n!=int(n): return None,'INVALID_COUNT'
    return int(n),('FORMULA_CACHED_ZERO' if n==0 else 'FORMULA_CACHED_COUNT') if f else ('EXPLICIT_ZERO' if n==0 else 'NUMERIC_COUNT')

def prepare():
    selected=bind(); items=[]
    for r in selected:
        source=next(p for p in r['saved_paths'] if p.endswith('.xlsx'))
        b=workbook(SRC/source); code=r['station_id_raw']; key=str(r['year'])+'_'+code
        save('evidence/workbooks/'+key+'.json',b)
        bs=b['sheets']['基本']
        grid=[]
        for row in range(1,27):
            text=[a+'='+str(c['value']) for a,c in bs['cells'].items() if ref(a)[0]==row and c['value'] is not None]
            if text: grid.append(' | '.join(text))
        (OUT/'evidence/workbooks'/ (key+'_basic.txt')).write_text('\n'.join(grid),encoding='utf-8')
        pdf=next(p for p in r['saved_paths'] if p.endswith('.pdf')); d=pymupdf.open(SRC/pdf)
        text='\n\n'.join(p.get_text() for p in d)
        target=OUT/'evidence/pdf'; target.mkdir(parents=True,exist_ok=True)
        (target/(key+'.txt')).write_text(text,encoding='utf-8')
        # Diagram at top right of the first page, retain full-page context too.
        d[0].get_pixmap(matrix=pymupdf.Matrix(1.7,1.7)).save(target/(key+'_page1.png'))
        rect=d[0].rect; crop=pymupdf.Rect(rect.width*.55,0,rect.width,rect.height*.25)
        d[0].get_pixmap(matrix=pymupdf.Matrix(2.8,2.8),clip=crop).save(target/(key+'_diagram.png'))
        items.append(dict(**r,xlsx=source,workbook_json='evidence/workbooks/'+key+'.json',pdf=pdf,pdf_text='evidence/pdf/'+key+'.txt',
            pdf_page1='evidence/pdf/'+key+'_page1.png',diagram='evidence/pdf/'+key+'_diagram.png',pdf_pages=len(d)))
    save('evidence/source_records.json',items)
    print('Prepared source records',len(items),'station-years',len({(r['pilot_station_id'],r['year']) for r in items}))

def reshape():
    from datetime import timedelta,date
    records=read('evidence/source_records.json'); identities=read('evidence/identities.json')
    ident={r['source_xlsx']:r for r in identities}; raw=[]; dictionary=[]; summary=[]; orphan=[]
    for r in records:
        b=read(r['workbook_json']); s=b['sheets']['調查']; basic=b['sheets']['基本']; ir=ident[r['xlsx']]
        active={a['approach']:a for a in ir['approaches'] if a['lanes'] not in (None,'','-','0')}
        date_raw=val(basic,'B6')
        try: parsed=(date(1899,12,30)+timedelta(days=float(date_raw))).isoformat()
        except (ValueError,TypeError): parsed=None
        assert parsed in r['dates'],(r['station_key'],date_raw,parsed)
        headers=[]
        for cell in s['cells'].values():
            row,col=ref(cell['cell'])
            if row!=4 or '輛' not in str(cell['value']): continue
            a,span1=resolved(s,colname(col)+'1'); m,span2=resolved(s,colname(col)+'2'); v,span3=resolved(s,colname(col)+'3')
            lane=a['value']; movement=m['value']; vehicle=v['value']; destination=None
            if str(lane).startswith('→'): destination=str(lane)[1:]; movement=str(lane); lane='DESTINATION_MATRIX'
            elif '自行車' in str(lane): movement=vehicle or m['value']; vehicle='自行車'; lane=m['value'] or a['value']
            if vehicle is None and '自行車' in str(a['value']): vehicle='自行車'; movement='通過路口'
            category={'大型車':'large_vehicle_native','公車':'bus_native','小型車':'small_vehicle_native','機車':'motorcycle_direct_native','機車二段':'motorcycle_two_stage_native','自行車':'bicycle_native'}.get(vehicle,'UNRESOLVED')
            movement_std={'左轉':'left','右轉':'right','直進':'through','直行':'through','直走':'through','迴轉':'u_turn','上匝道':'ramp_up','下匝道':'ramp_down'}.get(str(movement),'destination_only' if destination else 'UNRESOLVED')
            headers.append(dict(col=col,header_range=span1+';'+span2+';'+span3+';'+cell['cell'],lane_raw=lane,movement_raw=movement,
                vehicle_class_raw=vehicle,vehicle_class_candidate=category,movement_candidate=movement_std,destination_raw=destination))
        time_rows=[]
        for cell in s['cells'].values():
            row,col=ref(cell['cell'])
            if col!=2: continue
            start=clock(cell['value']); end=clock(val(s,'C'+str(row)))
            if start is None or end is None: continue
            approach,aspan=resolved(s,'A'+str(row)); ap=approach['value']
            if not re.fullmatch('[A-H]',str(ap)): continue
            if end<=start: end+=1440
            time_rows.append((row,ap,start,end,aspan))
            for h in headers:
                c=get(s,colname(h['col'])+str(row)); numeric,status=vstatus(c)
                raw.append(dict(survey_year=r['year'],station_id_original=r['station_id_raw'],station_name_original=r['station_name_raw'],pilot_station_id=r['pilot_station_id'],
                    source_file=r['xlsx'],source_file_sha256=b['source_sha256'],source_sheet='調查',source_cell=c['cell'],source_xml_member=s['xml_member'],
                    survey_date_raw=date_raw,survey_date_parsed=parsed,printed_weekday_raw=val(basic,'C6'),time_start=f'{start//60:02d}:{start%60:02d}',time_end=f'{end//60:02d}:{end%60:02d}',
                    start_minute=start,end_minute=end,approach_raw=ap,approach_road_raw=active.get(ap,{}).get('road'),active_approach=ap in active,
                    lane_raw=h['lane_raw'],movement_raw=h['movement_raw'],destination_raw=h['destination_raw'],vehicle_class_raw=h['vehicle_class_raw'],
                    count_raw=c['value'],count_numeric=numeric,value_status=status,xml_type=c['xml_type'],raw_xml_value=c['raw_xml_value'],style_id=c['style'],
                    source_formula=c['formula'],source_formula_attributes=c['formula_attributes'],header_source_range=h['header_range'],
                    approach_source_range=aspan,time_source_range='B'+str(row)+':C'+str(row),vehicle_class_candidate=h['vehicle_class_candidate'],movement_candidate=h['movement_candidate'],
                    spatial_qualification='PENDING_GEO_REVIEW',temporal_qualification='T3' if end-start!=15 else 'T1_CELL_ONLY' if numeric is not None else 'T3',
                    observation_qualification='Explicit source cell only; zero is preserved, not independently verified as a field observation'))
            # Preserve nonempty numeric cells outside declared count-unit columns.
            maxcol=max(h['col'] for h in headers)
            for col in range(4,colnum(s['dimension'].split(':')[-1].rstrip('0123456789'))+1):
                if col in {h['col'] for h in headers}: continue
                c=get(s,colname(col)+str(row)); n,status=vstatus(c)
                if n is not None:
                    orphan.append(dict(pilot_station_id=r['pilot_station_id'],survey_year=r['year'],source_file=r['xlsx'],source_cell=c['cell'],value=c['value'],
                        reason='Numeric cell outside count-unit header; preserved but not silently classified as traffic count'))
        for h in headers:
            cells=[x for x in raw if x['source_file']==r['xlsx'] and ref(x['source_cell'])[1]==h['col'] and x['active_approach']]
            dictionary.append(dict(pilot_station_id=r['pilot_station_id'],survey_year=r['year'],source_file=r['xlsx'],source_file_sha256=b['source_sha256'],**h,
                units='vehicles (original 輛)',nonblank_active_cells=sum(x['count_numeric'] is not None for x in cells),blank_active_cells=sum(x['value_status']=='BLANK' for x in cells),
                mutual_exclusivity='NOT_PROVEN_ACROSS_LANES_OR_TWO_STAGE' if h['vehicle_class_candidate']!='bicycle_native' else 'Separate bicycle measure; excluded from motor-vehicle totals',
                addability='Only same original header/approach, disjoint quarter-hours with complete cells; no cross-header total authorized by names alone',
                passenger_vehicle_definition='Small vehicle label is not proof of passenger vehicles only',
                special_case='Two-stage left is separate; overlap with direct/through motorcycle counts unverified' if h['vehicle_class_candidate']=='motorcycle_two_stage_native' else None))
        rr=[x for x in raw if x['source_file']==r['xlsx']]
        summary.append(dict(pilot_station_id=r['pilot_station_id'],survey_year=r['year'],station_id_original=r['station_id_raw'],source_file=r['xlsx'],
            source_sha256=b['source_sha256'],xlsx_readable=True,raw_row_count=len(rr),headers=len(headers),active_approaches=list(active),
            numeric_active_cells=sum(x['count_numeric'] is not None and x['active_approach'] for x in rr),
            blank_active_cells=sum(x['value_status']=='BLANK' and x['active_approach'] for x in rr),
            error_active_cells=sum(x['value_status']=='EXCEL_ERROR' and x['active_approach'] for x in rr),
            non15_intervals=[(s,e) for _,_,s,e,_ in time_rows if e-s!=15],raw_extraction_traceable=all(h['vehicle_class_candidate']!='UNRESOLVED' for h in headers),
            structural_blank_semantics='Unresolved all-blank lane/class columns retained; no fill0',
            printed_weekday_conflicts=r['printed_weekday_conflicts'],source_sheet_names=list(b['sheets'])))
    csvout('pilot_raw_traffic_counts.csv',raw)
    csvout('pilot_standardized_traffic_counts.csv',[dict(x,source_row_key=x['source_file']+'|調查|'+x['source_cell'],
        normalization='Native labels mapped only; no imputation/PCU/annualization; inactive template rows retained',pcu=None,
        total_motor_vehicle_count=None,motorcycle_count=None,passenger_vehicle_count=None,heavy_vehicle_count=None,bicycle_count=None,
        left_turn_count=None,right_turn_count=None,through_count=None,motorcycle_share=None,heavy_vehicle_share=None,left_turn_share=None,right_turn_share=None,
        aggregate_NA_reason='This table is one raw cell, not an intersection aggregate; see qualified native subtotals and unresolved counting definitions') for x in raw])
    csvout('pilot_vehicle_movement_dictionary.csv',dictionary); csvout('evidence/unclassified_numeric_cells.csv',orphan,
        ['pilot_station_id','survey_year','source_file','source_cell','value','reason'])
    save('evidence/extraction_summary.json',summary)
    print('Long rows',len(raw),'header dictionary',len(dictionary),'unclassified numeric cells',len(orphan))

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(); parser.add_argument('phase',choices=['prepare','reshape'],nargs='?',default='prepare'); args=parser.parse_args()
    prepare() if args.phase=='prepare' else reshape()
