"""Native-cell aggregation checks, temporal coverage and PDF row evidence. Offline."""
from tvp1_control import *
from tvp1_extract import ref,colname,val,get,resolved,vstatus,clock
import pymupdf
RANGE=re.compile(r'(\d{1,2})[:：](\d{2})\s*[-~～－–]\s*(\d{1,2})[:：](\d{2})')

def interval(s):
    m=RANGE.search(str(s or ''))
    return (int(m[1])*60+int(m[2]),int(m[3])*60+int(m[4])) if m else None
def integer(s):
    try: n=float(str(s).replace(',','')); return int(n) if n>=0 and n==int(n) else None
    except (TypeError,ValueError): return None
def rows():
    raw=csvread(OUT/'pilot_raw_traffic_counts.csv')
    for r in raw:
        r['count_numeric']=None if r['count_numeric']=='' else int(r['count_numeric'])
        for k in ('survey_year','start_minute','end_minute'): r[k]=int(r[k])
        r['active_approach']=r['active_approach']=='True'
    return raw

def validate():
    bind(); sources=read('evidence/source_records.json'); raw=rows(); review={r['pilot_station_id']:r for r in read('evidence/geographic_review.json')}
    grouped=collections.defaultdict(list)
    for r in raw: grouped[r['source_file']].append(r)
    validations=[]; native=[]; temporal=[]; extraction=read('evidence/extraction_summary.json'); pdfsummary=[]
    for source in sources:
        rr=grouped[source['xlsx']]; b=read(source['workbook_json']); main=b['sheets']['表']; comparisons=[]
        unitrows=[i for i in range(6,13) if sum('輛' in str(val(main,colname(c)+str(i))) for c in range(1,40))>=6]
        if not unitrows: raise ValueError('Unrecognized original main display units '+source['xlsx'])
        unitrow=unitrows[0]
        hcols=[c for c in range(1,45) if '輛' in str(val(main,colname(c)+str(unitrow)))]
        for row in range(unitrow+1,int(re.search(r'\d+$',main['dimension'])[0])+1):
            win=next((interval(val(main,colname(c)+str(row))) for c in range(1,4) if interval(val(main,colname(c)+str(row)))),None)
            if not win: continue
            ap=resolved(main,'A'+str(row))[0]['value']
            if str(ap) not in list('ABCDEFGH'): continue
            for col in hcols:
                vehicle=norm(val(main,colname(col)+str(unitrow-1)) or '')
                movement=resolved(main,colname(col)+str(unitrow-2))[0]['value']
                if vehicle not in ('大型車','公車','小型車','機車','機車二段'): continue
                if movement=='合計': continue
                relevant=[r for r in rr if r['approach_raw']==ap and r['vehicle_class_raw']==vehicle and r['movement_raw']==movement and
                    r['start_minute']>=win[0] and r['end_minute']<=win[1] and
                    (r['lane_raw']=='一般車道(快車道)' or r['lane_raw']=='DESTINATION_MATRIX')]
                coverage={t for r in relevant for t in range(r['start_minute'],r['end_minute'])}
                actual=get(main,colname(col)+str(row)); n,status=vstatus(actual)
                complete=bool(relevant) and len(coverage)==win[1]-win[0] and all(r['count_numeric'] is not None for r in relevant)
                total=sum(r['count_numeric'] for r in relevant) if complete else None
                item=dict(pilot_station_id=source['pilot_station_id'],survey_year=source['year'],source_file=source['xlsx'],source_sha256=b['source_sha256'],
                    validation_type='RAW_QUARTER_HOUR_TO_CACHED_NATIVE_HOUR',source_sheet='表',source_cell=actual['cell'],approach_raw=ap,
                    movement_raw=movement,vehicle_class_raw=vehicle,time_start=win[0],time_end=win[1],raw_cells=[r['source_cell'] for r in relevant],
                    raw_count_sum=total,displayed_value=n,difference=total-n if total is not None and n is not None else None,
                    status='PASS_EXACT' if total is not None and n==total else 'MISMATCH' if total is not None and n is not None else 'NA_INCOMPLETE_OR_UNMATCHED_RAW_CELLS',
                    validation_basis='Candidate general-lane scope only; display may include divided/reversible lane components',
                    reason=None if complete else 'Missing native count cells / unsupported matching scope; no fill0 or PCU conversion')
                if item['status']=='MISMATCH':
                    all_lanes=[r for r in rr if r['approach_raw']==ap and r['vehicle_class_raw']==vehicle and r['movement_raw']==movement and
                        r['start_minute']>=win[0] and r['end_minute']<=win[1]]
                    known=[r for r in all_lanes if r['count_numeric'] is not None]
                    known_sum=sum(r['count_numeric'] for r in known)
                    item.update(status='GENERAL_LANE_SCOPE_DIFFERS_DISPLAY',other_lane_known_cells=[r['source_cell'] for r in known if r not in relevant],
                        known_same_movement_all_lane_subtotal=known_sum,known_subtotal_matches_display=known_sum==n,
                        unresolved_blank_components=sum(r['count_numeric'] is None for r in all_lanes),
                        reason='General lane is a subset. Check explicit divided/reversible lane headers. The known-cell subtotal is arithmetic evidence only; omitted blanks are NOT set to0 or certified structural absence.')
                comparisons.append(item)
        validations.extend(comparisons)
        # Every original native header/approach/time stratum has a separate subtotal.
        groups=collections.defaultdict(list)
        for r in rr:
            if r['active_approach']: groups[(r['approach_raw'],r['lane_raw'],r['movement_raw'],r['vehicle_class_raw'])].append(r)
        for key,gg in groups.items():
            for label,start,end in [('AM_OBSERVED',420,540),('PM_OBSERVED',1020,1140)]:
                part=[r for r in gg if r['start_minute']>=start and r['end_minute']<=end]
                minutes={t for r in part if r['count_numeric'] is not None for t in range(r['start_minute'],r['end_minute'])}
                complete=len(minutes)==end-start and bool(part) and all(r['count_numeric'] is not None for r in part)
                native.append(dict(pilot_station_id=source['pilot_station_id'],survey_year=source['year'],station_id_original=source['station_id_raw'],
                    source_file=source['xlsx'],approach_raw=key[0],lane_raw=key[1],movement_raw=key[2],vehicle_class_raw=key[3],
                    window=label,start_minute=start,end_minute=end,valid_minutes=len(minutes),all_cells_present=complete,
                    native_count_sum=sum(r['count_numeric'] for r in part) if complete else None,
                    source_cells=[r['source_cell'] for r in part],unit='Native source-labelled vehicles, not PCU or unique intersection traffic',
                    status='QUALIFIED_NATIVE_STRATUM_ONLY' if complete else 'NA_BLANK_OR_PARTIAL',
                    cannot_sum_across_headers_reason='Two-stage/through overlap, structural blanks and lane/category definitions not proven'))
        # Per-approach quarter-hour matrix, retaining every blank and inactive template.
        by_time=collections.defaultdict(list)
        for r in rr: by_time[(r['approach_raw'],r['start_minute'],r['end_minute'])].append(r)
        for (ap,start,end),gg in by_time.items():
            active=any(r['active_approach'] for r in gg); valid=sum(r['count_numeric'] is not None for r in gg)
            q='T4' if not active else 'T1' if valid==len(gg) and end-start==15 else 'T2' if valid else 'T3'
            temporal.append(dict(pilot_station_id=source['pilot_station_id'],survey_year=source['year'],station_id_original=source['station_id_raw'],
                source_file=source['xlsx'],approach_raw=ap,start_minute=start,end_minute=end,time_start=f'{start//60:02d}:{start%60:02d}',time_end=f'{end//60:02d}:{end%60:02d}',
                active_approach=active,expected_header_cells=len(gg),numeric_cells=valid,blank_cells=sum(r['value_status']=='BLANK' for r in gg),
                explicit_zero_cells=sum(r['value_status']=='EXPLICIT_ZERO' for r in gg),temporal_qualification=q,
                observation_reason='All native template headers assessed; blanks remain unknown, explicit numeric0 is source evidence only; inactive approaches retained',
                T5='Morning' if 360<=start<540 else 'Daytime' if 540<=start<1020 else 'Evening Peak' if 1020<=start<1140 else 'Evening' if 1140<=start<1320 else 'Late Night'))
        # PDF table evidence is cached and bounded to printed native tables.
        pdfcache='evidence/pdf/'+str(source['year'])+'_'+source['station_id_raw']+'_tables.json'
        if not (OUT/pdfcache).exists():
            doc=pymupdf.open(SRC/source['pdf']); tabs=[]
            for page_no in range(len(doc)-1):
                for table in doc[page_no].find_tables().tables: tabs.append(dict(page=page_no+1,bbox=table.bbox,rows=table.extract()))
            save(pdfcache,tabs)
        tables=read(pdfcache); referenced=[]
        # Find first approach A 07-08 row and compare a context-bound sequence of
        # printed source-native count values. This is weaker than raw-cell QA.
        xrow=next((row for row in range(unitrow+1,50) if interval(val(main,'B'+str(row)))==(420,480)),None)
        xvals=[]
        if xrow:
            xvals=[vstatus(get(main,colname(c)+str(xrow)))[0] for c in hcols]
            xvals=[n for n in xvals if n is not None]
        for tab in tables:
            for i,row in enumerate(tab['rows']):
                if not any(interval(v)==(420,480) for v in row): continue
                values=[]
                for v in row:
                    if v and not interval(v):
                        values.extend(integer(t) for t in re.findall(r'(?<![\d.])\d[\d,]*(?![\d.])',str(v)) if integer(t) is not None)
                # Count values appear in order among other PCU / percentage cells.
                cursor=0
                for v in values:
                    if cursor<len(xvals) and v==xvals[cursor]: cursor+=1
                referenced.append(dict(page=tab['page'],table_bbox=tab['bbox'],table_row=i,row_text=row,
                    expected_native_count_vector=xvals,matched_prefix_length=cursor,full_sequence_match=bool(xvals) and cursor==len(xvals)))
        matched=next((r for r in referenced if r['full_sequence_match']),None)
        pdfsummary.append(dict(pilot_station_id=source['pilot_station_id'],survey_year=source['year'],source_file=source['pdf'],
            validation_type='PDF_FIRST_HOUR_CONTEXT_BOUND_NATIVE_SEQUENCE',xlsx_display_file=source['xlsx'],source_sheet='表',source_display_row=xrow,
            native_values=xvals,status='PASS_ORDERED_ROW_SEQUENCE' if matched else 'NA_PDF_TABLE_LAYOUT_NOT_CONFIRMED',
            pdf_evidence=matched or referenced[:1],qualification='Row-level ordered native value comparison, not proof all PDF cells agree; exact raw-to-XLSX checks are separate'))
        print('Validated',source['year'],source['station_id_raw'],'exact/mismatch',sum(v['status']=='PASS_EXACT' for v in comparisons),sum(v['status']=='MISMATCH' for v in comparisons),flush=True)
    validations.extend(pdfsummary);csvout('pilot_aggregation_validation.csv',validations)
    csvout('pilot_native_stratum_subtotals.csv',native); csvout('pilot_temporal_coverage.csv',temporal)
    save('evidence/aggregation_summary.json',dict(native_comparisons=collections.Counter(r['status'] for r in validations if r['validation_type'].startswith('RAW')),
        pdf_comparisons=collections.Counter(r['status'] for r in pdfsummary),temporal_rows=len(temporal),temporal_status=collections.Counter(r['temporal_qualification'] for r in temporal)))
    # Preserve every joint native stratum across years, not only convenient windows.
    common=[]
    for pid in sorted(review):
        sets={}
        for year in (113,114):
            rr=[r for r in raw if r['pilot_station_id']==pid and r['survey_year']==year and r['active_approach'] and r['count_numeric'] is not None]
            sets[year]={(r['station_id_original'],r['approach_raw'],r['lane_raw'],r['movement_raw'],r['vehicle_class_raw'],r['start_minute'],r['end_minute']) for r in rr}
        joint=sets[113]&sets[114]
        by_stratum=collections.defaultdict(set)
        for *key,start,end in joint: by_stratum[tuple(key)].add((start,end))
        for key,intervals in sorted(by_stratum.items()):
            for label,lo,hi in [('Morning',360,540),('Daytime',540,1020),('Evening Peak',1020,1140),('Evening',1140,1320),('Late Night',1320,1800)]:
                iv=sorted((a,b) for a,b in intervals if lo<=a and b<=hi)
                mins={m for a,b in iv for m in range(a,b)}
                common.append(dict(pilot_station_id=pid,station_id_original=key[0],approach_raw=key[1],lane_raw=key[2],movement_raw=key[3],vehicle_class_raw=key[4],
                    T5=label,common_quarter_hours=iv,common_minutes=len(mins),full_T5_window=len(mins)==hi-lo,
                    spatial_qualification=review[pid]['geographic_qualification'],count_definition_qualification='Native-cell stratum only; not mutually exclusive intersection total',
                    qualified_for_annual_change=False,qualified_for_complete_intersection_peak=False))
    csvout('pilot_common_time_windows.csv',common)
    allstation=[]
    for year in (113,114):
        stations={pid:{(r['start_minute'],r['end_minute']) for r in raw if r['pilot_station_id']==pid and r['survey_year']==year and r['active_approach'] and r['count_numeric'] is not None} for pid in review}
        allstation.append(dict(year=year,shared_numeric_clock_labels=sorted(set.intersection(*stations.values())),
            caveat='Any native cell per station; not proof of complete approaches/traffic composition'))
    save('evidence/all_station_common_clock_windows.json',allstation)

if __name__=='__main__': validate()
