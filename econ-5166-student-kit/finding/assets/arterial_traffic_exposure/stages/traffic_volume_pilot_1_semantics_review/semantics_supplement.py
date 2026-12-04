"""Cross-format display evidence and target-specific arithmetic, offline only."""
from semantics_review import *
import pymupdf, decimal
def rounded(v,n=2):
    return float(decimal.Decimal(str(v)).quantize(decimal.Decimal(10)**(-n),rounding=decimal.ROUND_HALF_UP))
def comparable(x,text):
    t=norm(text).replace(',','')
    if x is None:return t in ['','#####']
    if t.endswith('%'):return abs(rounded(x*100,0)-num(t[:-1]))<1e-7 if num(t[:-1]) is not None else False
    h=num(t)
    return h is not None and (abs(x-h)<1e-8*max(1,abs(x)) or ('.' in t and abs(rounded(x,len(t.split('.')[1]))-h)<1e-8))
def run():
    native=[];mapping=[];valid=[];notes=[];metadata=[];raw=[];html=[];pdf=[];derived=[];basic=[];graph=[];lanes=[];moto=[];splits=[];cross=[]
    cache={};formatcache={}
    for code in ORDER:
        assert read(OUT/f'evidence/{code}_gate.json')['proceed']
        for key,arr in [('native',native),('mapping',mapping),('validation',valid),('notes',notes),('metadata',metadata),('raw',raw)]:arr.extend(read(OUT/f'evidence/{code}_{key}.json'))
        for r in read(OUT/f'evidence/{code}_html.json'):
            if r['source'] not in cache:
                cache[r['source']]=read(OUT/'evidence/workbooks'/next(m['key']+'.json' for m in metadata if m['source']==r['source']))
                st=ET.fromstring(cache[r['source']]['styles_xml']);fm={e.get('numFmtId'):e.get('formatCode') for e in st.find('s:numFmts',NS)}
                formatcache[r['source']]=[fm.get(xf.get('numFmtId'),'builtin:'+xf.get('numFmtId','0')) for xf in st.find('s:cellXfs',NS)]
            w=cache[r['source']]
            c=cell(w['sheets'][r['sheet']],r['cell']);x=None if c.get('xml_type')=='e' else num(c['value']);fmt=''
            if c.get('style') is not None:
                fmt=formatcache[r['source']][int(c['style'])]
            status='EXACT_VALUE' if r['match'] else 'DISPLAY_FORMAT_MATCH' if comparable(x,r['html_text']) else 'UNRESOLVED_FORMAT_OR_CONTENT'
            if x is not None and 'e/mm/dd' in fmt:
                from datetime import timedelta
                dt=datetime(1899,12,30)+timedelta(days=x)
                if norm(r['html_text'])==f'{dt.year-1911}/{dt.month:02d}/{dt.day:02d}':status='ROC_DATE_FORMAT_MATCH'
            if norm(c['value']).replace('～','∼')==norm(r['html_text']).replace('～','∼'):status='EXACT_TEXT_OR_TILDE_GLYPH_MATCH' if not r['match'] else status
            if x==0 and norm(r['html_text'])=='-' and len(fmt.split(';'))>=3 and '-' in fmt.split(';')[2]:status='ZERO_RENDERED_DASH_CONFIRMED_BY_FORMAT'
            r.update(format_code=fmt,format_review=status);html.append(r)
    # Only the8 selected workbooks, preserving direct original source identities.
    for m in metadata:
        w=read(OUT/'evidence/workbooks'/str(m['key']+'.json'));s=w['sheets'];prefix=m['key'];src=m['source']
        rec=next(r for r in records() if r['xlsx']==src)
        rs=[r for r in raw if r['source']==src]
        basicnotes=[r for r in notes if r['source']==src]
        for lane in sorted({r['lane'] for r in rs if r['lane']}):
            for ap in sorted({str(r['approach']) for r in rs}):
                rr=[r for r in rs if r['lane']==lane and str(r['approach'])==ap]
                if not rr:continue
                lanes.append(dict(station=m['station'],year=m['year'],part=m['part'],source_file=src,sha256=m['sha256'],approach=ap,lane=lane,header_ranges=sorted({h for r in rr for h in r['header_ranges']}),numeric_cells=sum(r['numeric'] is not None for r in rr),blank_cells=sum(r['status']=='BLANK' for r in rr),zero_cells=sum(r['status']=='EXPLICIT_ZERO' for r in rr),basic_notes=basicnotes,physical_count_line='UNRESOLVED: no marked observer line/vehicle-identity record',scope_qualification='PARTIAL' if any(r['numeric'] is not None for r in rr) else 'UNRESOLVED',rule='Keep lane stratum; blank-only template is not asserted absent; bus columns separate from native large; side subtable is not an additional independent total'))
        # Original workbook formulas are absent: values are saved literals, not executable recovered formulas.
        for sn,layout in m['display_layouts'].items():
            sheet=s[sn];u=layout['unit_row'];cols=layout['columns']
            for row,ap,win in layout['rows']:
                entries=[r for r in mapping if r['source_file']==src and r['display_sheet']==sn and r['display_cell'].endswith(str(row)) and int(re.search(r'\d+',r['display_cell'])[0])==row]
                def drow(a,components,operation,reason,weight=None):
                    actual=num(value(sheet,a));vs=[num(value(sheet,c)) for c in components];answer=None
                    if vs and all(x is not None for x in vs):
                        if operation=='SUM':answer=sum(vs)
                        elif operation=='RATIO_ROUND_2' and sum(vs[1:])>0:answer=rounded(vs[0]/sum(vs[1:]))
                    diff=None if actual is None or answer is None else answer-actual
                    result=dict(id=prefix+'|'+sn+'!'+a+'|'+operation,station=m['station'],year=m['year'],part=m['part'],source_file=src,source_sha256=m['sha256'],source_sheet=sn,source_cells=components,source_values=vs,display_sheet=sn,display_cell=a,approach=ap,start=win[0],end=win[1],kind='DISPLAY_DERIVED_'+operation,official_value=actual,reconstructed_value=answer,difference=diff,NA_reason='' if diff is not None else 'Blank/error component or undefined denominator; no fill0',definition_evidence=reason,arithmetic='CONFIRMED' if diff is not None and abs(diff)<1e-8 else 'CONTRADICTED' if diff is not None else 'UNRESOLVED',survey_scope='PARTIAL',count_semantics='PARTIAL',classification_exclusivity='UNRESOLVED',completeness='PARTIAL',cross_year='PARTIAL',duplicate_count_risk='Display arithmetic only; no unique-vehicle claim')
                    derived.append(result)
                # Per-row class totals. In bus form, official large total includes the separate bus column.
                for e in entries:
                    if e['movement']!='合計' or e['kind']!='NATIVE_COUNT' or ap=='合計':continue
                    vehicles=[e['vehicle']]+(['公車'] if e['vehicle']=='大型車' and any(x['vehicle']=='公車' for x in entries) else [])
                    comp=[x['display_cell'] for x in entries if x['movement'] in ['左轉','直進','右轉'] and x['vehicle'] in vehicles and x['kind']=='NATIVE_COUNT']
                    drow(e['display_cell'],comp,'SUM','Original 合計 class columns and named turn columns. Bus belongs to dedicated-lane native field; arithmetic grouping is specific to this official display, not universal large/bus taxonomy.')
                for e in entries:
                    if e['kind']=='PCU' and e['movement']=='合計' and ap!='合計':
                        drow(e['display_cell'],[x['display_cell'] for x in entries if x['kind']=='PCU' and x['movement'] in ['左轉','直進','右轉']],'SUM','Sum of already-published PCU turn cells only; not a raw-count-to-PCU conversion. Source rounding may differ.')
                totals=[e for e in entries if e['movement']=='合計' and e['kind']=='NATIVE_COUNT']
                for col in cols:
                    a=cn(col)+str(row);header=norm(value(sheet,cn(col)+str(u-1)));low=norm(value(sheet,cn(col)+str(u)))
                    if low!='比例' or ap=='合計':continue
                    # Percentage immediately follows its displayed class total.
                    prior=cn(col-1)+str(row)
                    if any(t['display_cell']==prior for t in totals):drow(a,[prior]+[t['display_cell'] for t in totals],'RATIO_ROUND_2','Official class-count denominator as enumerated by published total columns; legal only for this displayed classification, not independent vehicles; two-stage column excluded from displayed total.')
                if ap in ['A','B','C','D'] and sn=='表':
                    stages=[e for e in entries if e['vehicle']=='機車二段']
                    direct=[e for e in entries if e['vehicle']=='機車' and e['movement'] in ['左轉','直進','右轉']]
                    total=next((e for e in entries if e['vehicle']=='機車' and e['movement']=='合計'),None)
                    if stages and total:
                        dv=[e['official_value'] for e in direct];stv=stages[0]['official_value'];tt=total['official_value']
                        sm=sum(dv) if len(dv)==3 and all(v is not None for v in dv) else None
                        moto.append(dict(station=m['station'],year=m['year'],part=m['part'],source=src,sha256=m['sha256'],sheet=sn,approach=ap,start=win[0],end=win[1],direct_cells=[e['display_cell'] for e in direct],direct_values=dv,two_stage_cell=stages[0]['display_cell'],two_stage_value=stv,displayed_total_cell=total['display_cell'],displayed_total=tt,sum_direct_turns=sm,excludes_extra_stage_arithmetic=sm==tt if sm is not None and tt is not None else None,definition='圖 notes identify parenthesized two-stage LEFT TURN event count; no vehicle IDs or pairing rule',separate_reporting='CONFIRMED',physical_overlap='UNRESOLVED',should_add_two_stage_to_total=False,reason='Separate event field is not an additional certified unique vehicle; numerical exclusion from displayed total does not identify which direct movement/approach it overlaps'))
            # All native and PCU printed cells cross-checked in actual PDF table order.
            doc=pymupdf.open(SRC/rec['pdf']);page=0 if sn=='表' else 1
            tabs=[]
            for t in doc[page].find_tables().tables:tabs.append({'bbox':t.bbox,'rows':t.extract()})
            save('evidence/pdf/'+prefix+'_'+str(page+1)+'.json',tabs)
            tab=next((t for t in tabs if len(t['rows'])==len(layout['rows'])+3),None)
            for ix,(row,ap,win) in enumerate(layout['rows']):
                expected=[]
                for col in cols:
                    a=cn(col)+str(row);c=cell(sheet,a)
                    if c['value'] not in [None,'']:expected.append((a,c['value']))
                texts=tab['rows'][ix+3][2:] if tab else []
                tokens=[token for text in texts for token in re.findall(r'#+(?:[A-Z/0-9!?]+)?|[-+]?\d[\d,]*(?:\.\d+)?%?|#(?:NUM!|DIV/0!)',str(text or ''))]
                numericexpected=[(a,v) for a,v in expected if num(v) is not None]
                numerictokens=[t for t in tokens if not t.startswith('#')]
                ok=len(numericexpected)==len(numerictokens) and all(comparable(num(v),t) for (a,v),t in zip(numericexpected,numerictokens))
                phf=bool(cols and norm(value(sheet,cn(cols[-1])+str(u)))=='PHF' and numericexpected and numericexpected[-1][0]==cn(cols[-1])+str(row))
                without_phf=phf and len(numericexpected)==len(numerictokens) and all(comparable(num(v),t) for (a,v),t in zip(numericexpected[:-1],numerictokens[:-1]))
                pdf.append(dict(source_file=src,source_pdf=rec['pdf'],pdf_sha256=sha(SRC/rec['pdf']),sheet=sn,row=row,approach=ap,start=win[0],end=win[1],page=page+1,table_bbox=tab['bbox'] if tab else None,table_row=ix+3,raw_pdf_cells=texts,xlsx_cells=[a for a,v in numericexpected],xlsx_values=[v for a,v in numericexpected],pdf_numeric_tokens=numerictokens,status='CONFIRMED_ROW_ORDER_AND_VALUES' if ok else 'PARTIAL_MATCH_EXCLUDING_PHF_EXTRACTION' if without_phf else 'UNRESOLVED_LAYOUT_OR_FORMAT',limitation='Full ordered nonblank numeric row comparison; PDF merged columns are not independently source-cell identities. Blank/error/##### separately retained; PHF layout failure never rewrites source.'))
        # Cross-sheet peak summary: fixed time and direction order from original display layout.
        main=s['表'];u,cols,dr=displays(main);totalcol=next(c for c in cols if norm(value(main,cn(c)+str(u-1)))=='PCU' and norm(resolved(main,cn(c)+str(u-2))[0])=='合計')
        peakrows=dr[-8:]
        for j,(row,ap,win) in enumerate(peakrows):
            br=15+j if j<4 else 21+j-4
            bcell='K'+str(br);pcell=cn(totalcol)+str(row);bv=num(value(s['基本'],bcell));pv=num(value(main,pcell));zero_inactive=bv==0 and pv is None
            basic.append(dict(source_file=src,sha256=m['sha256'],basic_cell=bcell,basic_label='交通量 (unit not printed in summary cell)',basic_value=bv,display_sheet='表',display_cell=pcell,display_PCU_value=pv,approach=ap,start=win[0],end=win[1],difference=bv-pv if bv is not None and pv is not None else None,status='CONFIRMED_PCU_LINK' if bv is not None and bv==pv else 'OFFICIAL_ZERO_VS_BLANK_UNRESOLVED' if zero_inactive else 'UNRESOLVED',evidence='Graph explicitly labels PCU/HR; same period/direction summary matches main PCU, not sum of vehicle counts. No coefficient inference.'))
            propcols=[c for c in cols if norm(value(main,cn(c)+str(u)))=='比例']
            for bc,pc in zip(['L','M','N'],propcols):
                a=bc+str(br);bval=num(value(s['基本'],a));target=cn(pc)+str(row);pval=num(value(main,target))
                basic.append(dict(source_file=src,sha256=m['sha256'],basic_cell=a,basic_label='車種百分比',basic_value=bval,display_sheet='表',display_cell=target,display_PCU_value=None,display_proportion_value=pval,approach=ap,start=win[0],end=win[1],difference=bval-pval if bval is not None and pval is not None else None,status='CONFIRMED_CLASS_PROPORTION_LINK' if bval is not None and bval==pval else 'UNRESOLVED',evidence='Same fixed peak row and original class order. Error/blank preserved; not evidence of unique-vehicle composition.'))
        # Every graph numeric cell retained, with inbound total and movement mapping where diagram positions define it.
        small=m['station']=='EI127'
        totals={'A':'P12','B':'K21','C':'B16','D':'G7'} if small else {'A':'Q13','B':'L22','C':'C17','D':'H8'}
        movement={'A':['N13','N12','N11'],'B':['J19','K19','L19'],'C':['D15','D16','D17'],'D':['H9','G9','F9']} if small else {'A':['O14','O13','O12'],'B':['K20','L20','M20'],'C':['E16','E17','E18'],'D':['I10','H10','G10']}
        gmap={}
        for ix,(row,ap,win) in enumerate(peakrows):
            offset=(18 if small else 20) if ix>=4 else 0
            def shift(a):return re.match('[A-Z]+',a)[0]+str(int(re.search(r'\d+',a)[0])+offset)
            if ap not in totals:continue
            gmap[shift(totals[ap])]=dict(target=cn(totalcol)+str(row),scope='INBOUND_DISPLAY_PCU',ap=ap)
            for mov,gc in zip(['左轉','直進','右轉'],movement[ap]):
                tc=next(c for c in cols if norm(value(main,cn(c)+str(u-1)))=='PCU' and norm(resolved(main,cn(c)+str(u-2))[0])==mov)
                gmap[shift(gc)]=dict(target=cn(tc)+str(row),scope='MOVEMENT_DISPLAY_PCU',ap=ap)
        for a,c in s['圖']['cells'].items():
            gv=num(c['value'])
            if gv is None:continue
            target=gmap.get(a);tv=num(value(main,target['target'])) if target else None
            graph.append(dict(source_file=src,sha256=m['sha256'],graph_cell=a,graph_value=gv,target_sheet='表' if target else None,target_cell=target['target'] if target else None,target_value=tv,scope=target['scope'] if target else 'OTHER_GRAPH_FIELD_NOT_ASSIGNED_BY_VALUE',status='CONFIRMED' if target and gv==tv else 'UNRESOLVED',reason='Direction arrow geometry separates inbound turn box from outbound sum box; bicycle underline and dedicated bus fields remain separate; no value-based nearest match'))
    # EI017 overlap test, fixed scope: main general/right native counts vs the right-side subtable.
    slow=[]
    for e in mapping:
        if e['station']!='EI017' or e['display_sheet']!='表(慢)' or e['approach']!='A' or e['movement']!='右轉' or e['kind']!='NATIVE_COUNT':continue
        other=next((x for x in mapping if x['source_file']==e['source_file'] and x['display_sheet']=='表' and x['approach']=='A' and x['movement']==e['movement'] and x['vehicle']==e['vehicle'] and x['start']==e['start'] and x['end']==e['end']),None)
        components=[r for r in raw if r['source']==e['source_file'] and r['approach']=='A' and r['start']>=e['start'] and r['end']<=e['end'] and r['lane']=='一般車道(快車道)' and r['movement']=='右轉' and r['vehicle']==e['vehicle']]
        gs=sum(r['numeric'] for r in components) if len(components)==4 and all(r['numeric'] is not None for r in components) else None
        value_slow=e['official_value'];value_main=other['official_value'] if other else None;diff=value_main-gs-value_slow if all(x is not None for x in [value_main,gs,value_slow]) else None
        slow.append(dict(source=e['source_file'],sha256=e['source_sha256'],start=e['start'],end=e['end'],vehicle=e['vehicle'],general_cells=[r['cell'] for r in components],general_values=[r['numeric'] for r in components],general_sum=gs,slow_cell=e['display_cell'],slow=value_slow,main_cell=other['display_cell'] if other else None,main=value_main,difference=diff,overlap='CONFIRMED' if diff==0 and value_slow is not None else 'PARTIAL',evidence='基本!B26:B27 + 表(慢)!B1 explicitly identify A right-side flow toward Ningxia; main includes that flow; do not add subtable twice.'))
    # Split-file comparable keys retained with original values; no merged count calculated.
    for y in [113,114]:
        one=[r for r in raw if r['source'].startswith(str(y)+'/') and 'EI089(1)/' in r['source']]
        two={(r['approach'],r['lane'],r['movement'],r['vehicle'],r['start'],r['end']):r for r in raw if r['source'].startswith(str(y)+'/') and 'EI089(2)/' in r['source']}
        for r in one:
            k=(r['approach'],r['lane'],r['movement'],r['vehicle'],r['start'],r['end']);t=two.get(k)
            if not t:continue
            splits.append(dict(year=y,approach=k[0],lane=k[1],movement=k[2],vehicle=k[3],start=k[4],end=k[5],part1_source=r['source'],part1_sha256=r['sha256'],part1_cell=r['cell'],part1_raw=r['value'],part1_numeric=r['numeric'],part2_source=t['source'],part2_sha256=t['sha256'],part2_cell=t['cell'],part2_raw=t['value'],part2_numeric=t['numeric'],both_numeric=r['numeric'] is not None and t['numeric'] is not None,identical_numeric=r['numeric']==t['numeric'] if r['numeric'] is not None and t['numeric'] is not None else None,mutual_exclusivity='UNRESOLVED',complementarity='UNRESOLVED',exchangeable_identical_scope='CONTRADICTED',merged_total=None,NA_reason='Different one-way/turn controls and active B/D approaches; A/C both populated. No observer cross-section or vehicle tracing proves disjoint or duplicate vehicles. Same name or similar value is insufficient.'))
    # Cross-year identity at native-cell definition, never annual trend qualification.
    for code in ORDER:
        a={(r['source'].split('/stations/')[1].split('/')[0],r['approach'],r['lane'],r['movement'],r['vehicle'],r['start'],r['end']):r for r in raw if r['source'].startswith('113/') and code in r['source']}
        b={(r['source'].split('/stations/')[1].split('/')[0],r['approach'],r['lane'],r['movement'],r['vehicle'],r['start'],r['end']):r for r in raw if r['source'].startswith('114/') and code in r['source']}
        for k in sorted(a.keys()|b.keys(),key=str):
            x=a.get(k);z=b.get(k)
            cross.append(dict(station=code,native_key=k,source113=x['source'] if x else None,source114=z['source'] if z else None,cell113=x['cell'] if x else None,cell114=z['cell'] if z else None,numeric113=x['numeric'] if x else None,numeric114=z['numeric'] if z else None,status='CONFIRMED_LABEL_AND_SHARED_QUARTER' if x and z and x['numeric'] is not None and z['numeric'] is not None else 'PARTIAL_OR_MISSING',physical_scope='PARTIAL',annual_trend='UNRESOLVED: two distinct survey dates and no annual sampling design'))
    table('native_field_semantics_registry.csv',native);table('official_aggregation_mapping.csv',mapping)
    table('aggregation_reconstruction_validation.csv',valid+derived)
    table('lane_scope_registry.csv',lanes);table('motorcycle_two_stage_review.csv',moto);table('split_file_overlap_review.csv',splits)
    table('html_worksheet_validation.csv',html);table('pdf_display_validation.csv',pdf);table('display_internal_arithmetic_validation.csv',derived)
    table('official_summary_unit_review.csv',basic);table('graph_field_mapping.csv',graph);table('EI017_main_slow_overlap_validation.csv',slow);table('cross_year_definition_review.csv',cross)
    table('source_definition_notes.csv',notes);table('native_cells.csv',raw)
    save('evidence/summary.json',dict(workbooks=len(metadata),native_fields=len(native),raw_cells=len(raw),raw_status=dict(collections.Counter(r['status'] for r in raw)),quarter_to_display=dict(collections.Counter(r['arithmetic'] for r in valid)),derived_arithmetic=dict(collections.Counter(r['arithmetic'] for r in derived)),pdf_rows=dict(collections.Counter(r['status'] for r in pdf)),html=dict(collections.Counter(r['format_review'] for r in html)),summary_links=dict(collections.Counter(r['status'] for r in basic)),graph=dict(collections.Counter(r['status'] for r in graph)),slow_checks=len(slow),slow_exact=sum(r['difference']==0 for r in slow),split_both_numeric=sum(r['both_numeric'] for r in splits),split_equal=sum(r['identical_numeric'] is True for r in splits),common_quarter_counts=dict(collections.Counter(r['station'] for r in cross if r['status']=='CONFIRMED_LABEL_AND_SHARED_QUARTER'))))
    print(read(OUT/'evidence/summary.json'))
if __name__=='__main__':run()
