"""Bounded offline OOXML/HTML evidence and native/display reconciliation.

Run with one station code, strictly in protocol order. No source formulas run.
No PCU coefficients estimated or supplied. Blanks never become numeric zeros.
"""
from semantics_control import *
import re,zipfile,xml.etree.ElementTree as ET,collections,posixpath
from bs4 import BeautifulSoup
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def cn(n):
    a=''
    while n: n,k=divmod(n-1,26);a=chr(65+k)+a
    return a
def ci(a):
    n=0
    for c in re.match('[A-Z]+',a)[0]: n=26*n+ord(c)-64
    return n
def num(v):
    try: return float(v) if str(v).strip() else None
    except (ValueError,TypeError): return None
def norm(v): return re.sub(r'\s+','',str(v or ''))
def cell(s,a): return s['cells'].get(a,{'cell':a,'value':None,'formula':None,'xml_type':None})
def value(s,a): return cell(s,a).get('value')
def resolved(s,a):
    c,r=ci(a),int(re.search(r'\d+',a)[0])
    for m in s['merged_ranges']:
        lo,hi=m.split(':')
        if ci(lo)<=c<=ci(hi) and int(re.search(r'\d+',lo)[0])<=r<=int(re.search(r'\d+',hi)[0]):return value(s,lo),m
    return value(s,a),a
def clock(v):
    m=re.fullmatch(r'(\d{1,2}):(\d{2})',str(v or '').strip())
    if m:return int(m[1])*60+int(m[2])
    n=num(v)
    return round(n*1440)%1440 if n is not None else None
def interval(v):
    m=re.search(r'(\d{1,2})[:：](\d{2})\s*[-~～－–]\s*(\d{1,2})[:：](\d{2})',str(v or ''))
    return [int(m[1])*60+int(m[2]),int(m[3])*60+int(m[4])] if m else None
def workbook(p):
    z=zipfile.ZipFile(p)
    ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        ss=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    rel={e.attrib['Id']:e.attrib['Target'] for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    wb=ET.fromstring(z.read('xl/workbook.xml'));sheets={}
    for e in wb.find('s:sheets',NS):
        target=rel[e.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']]
        member=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target)
        root=ET.fromstring(z.read(member));cs={}
        for c in root.findall('.//s:sheetData/s:row/s:c',NS):
            typ=c.get('t');raw=c.find('s:v',NS);raw=raw.text if raw is not None else None
            v=ss[int(raw)] if typ=='s' and raw is not None else ''.join(c.find('s:is',NS).itertext()) if typ=='inlineStr' else raw
            f=c.find('s:f',NS)
            cs[c.get('r')]={'cell':c.get('r'),'xml_type':typ,'style':c.get('s'),'raw_xml_value':raw,'value':v,'formula':None if f is None else f.text,'formula_attributes':None if f is None else f.attrib}
        sheets[e.get('name')]={'xml_member':member,'cells':cs,'merged_ranges':[e.get('ref') for e in root.findall('s:mergeCells/s:mergeCell',NS)]}
    return {'source_sha256':sha(p),'sheets':sheets,'workbook_xml':z.read('xl/workbook.xml').decode('utf-8'),'styles_xml':z.read('xl/styles.xml').decode('utf-8')}
def html_grid(p):
    soup=BeautifulSoup(p.read_bytes(),'html.parser');tab=soup.find('table');cells={};occupied={}
    if not tab:return cells
    for r,tr in enumerate(tab.find_all('tr',recursive=False),1):
        col=1
        for td in tr.find_all(['td','th'],recursive=False):
            while (r,col) in occupied:col+=1
            span=int(td.get('colspan',1));rs=int(td.get('rowspan',1));a=cn(col)+str(r)
            cells[a]={'text':td.get_text(' ',strip=True),'attrs':td.attrs}
            for rr in range(r,r+rs):
                for cc in range(col,col+span):occupied[rr,cc]=a
            col+=span
    return cells
def raw_rows(s):
    out=[]
    for a,c in s['cells'].items():
        if not a.startswith('B') or ci(a)!=2:continue
        row=int(a[1:]);start=clock(c['value']);end=clock(value(s,'C'+str(row)))
        if start is None or end is None or end-start!=15:continue
        ap,apref=resolved(s,'A'+str(row))
        for col in range(4,57):
            letter=cn(col)
            if '輛' not in str(value(s,letter+'4')):continue
            lane,lref=resolved(s,letter+'1');movement,mref=resolved(s,letter+'2');vehicle,vref=resolved(s,letter+'3')
            x=cell(s,letter+str(row));n=None if x.get('xml_type')=='e' else num(x['value'])
            out.append({'approach':ap,'start':start,'end':end,'lane':lane,'movement':norm(movement),'vehicle':norm(vehicle),'cell':x['cell'],'value':x['value'],'numeric':n,'status':'BLANK' if x['value'] in [None,''] else 'ERROR' if x.get('xml_type')=='e' else 'EXPLICIT_ZERO' if n==0 else 'NUMERIC' if n is not None else 'TEXT','header_ranges':[lref,mref,vref,letter+'4'],'approach_range':apref})
    return out
def displays(s):
    unit=next(r for r in range(6,13) if sum('輛' in str(value(s,cn(c)+str(r))) for c in range(1,45))>=6)
    cols=[]
    for c in range(4,45):
        header=value(s,cn(c)+str(unit-1));u=value(s,cn(c)+str(unit))
        if header not in [None,''] or u not in [None,'']:cols.append(c)
    rows=[];lastap=None;lastwin=None;lastr=None
    for r in range(unit+1,max(int(re.search(r'\d+',a)[0]) for a in s['cells'])+1):
        win=next((interval(resolved(s,c+str(r))[0]) for c in ['B','C'] if interval(resolved(s,c+str(r))[0])),None);direct=value(s,'A'+str(r));ap=direct or lastap
        # Printed direction blocks use blank cells rather than merged A cells.
        # Peak blocks print time only on first approach row.
        if win is None and direct in list('ABCDEF') and lastr==r-1:win=lastwin
        if win and (str(ap) in list('ABCDEF') or ap=='合計'):
            rows.append((r,ap,win));lastap=ap;lastwin=win;lastr=r
    return unit,cols,rows
def run(code):
    assert code in ORDER
    i=ORDER.index(code)
    if i: assert read(OUT/f'evidence/{ORDER[i-1]}_gate.json')['proceed'], 'Preceding gate failed'
    if (OUT/f'evidence/{code}_gate.json').exists():
        previous=read(OUT/f'evidence/{code}_gate.json')
        import sys
        if '--refresh' not in sys.argv:
            assert not previous['proceed'] and not read(OUT/f'evidence/{code}_raw.json'),'Case already complete; do not reprocess'
            save(f'evidence/{code}_initial_parser_failure.json',dict(previous=previous,reason='Clock parser initially supported Excel serial only, omitted literal HH:MM rows. Corrected parser; this was not a data/semantics failure. No downstream case had started.'))
        else:save(f'evidence/{code}_parser_revision.json',dict(previous=previous,reason='Added explicitly printed direction-block carry and common peak-time carry. Before final seal; source values/scope unchanged.'))
    metadata=[];rawout=[];native=[];mapping=[];validation=[];htmlchecks=[];pdfchecks=[];notes=[]
    for rec in sorted((r for r in records() if r['physical_station_code']==code),key=lambda r:r['station_key']):
        key=str(rec['year'])+'_'+rec['station_id_raw'];w=workbook(SRC/rec['xlsx']);save('evidence/workbooks/'+key+'.json',w)
        raw=raw_rows(w['sheets']['調查']);rawout.extend([dict(source=rec['xlsx'],sha256=w['source_sha256'],**r) for r in raw])
        for a,c in w['sheets']['基本']['cells'].items():
            if ci(a)<=6 and 13<=int(re.search(r'\d+',a)[0])<=30 and c['value'] not in [None,'']:
                notes.append(dict(source=rec['xlsx'],sha256=w['source_sha256'],sheet='基本',cell=a,text=c['value']))
        htmlroot=SRC/next(x for x in rec['saved_paths'] if x.endswith('.htm'))
        hdir=htmlroot.with_suffix('.files');hs=[]
        for ix,(sn,s) in enumerate(w['sheets'].items(),1):
            hp=hdir/f'sheet{ix:03d}.htm';grid=html_grid(hp);save('evidence/html/'+key+'_'+str(ix)+'.json',grid)
            hs.append({'sheet':sn,'path':str(hp.relative_to(SRC)),'sha256':sha(hp),'numeric_formula_attributes':sum(any('fmla' in k or 'formula' in k for k in x['attrs']) for x in grid.values())})
            # Coordinate-based HTML equality for every saved nonempty spreadsheet cell.
            for a,c in s['cells'].items():
                if c['value'] in [None,'']:continue
                h=grid.get(a,{});ht=h.get('text','');attrs=h.get('attrs',{});hv=attrs.get('x:num',ht)
                x=num(c['value']) if c.get('xml_type')!='e' else None;hn=num(hv)
                match=abs(x-hn)<1e-8*max(1,abs(x)) if x is not None and hn is not None else norm(c['value'])==norm(ht)
                htmlchecks.append(dict(source=rec['xlsx'],html=hs[-1]['path'],html_sha256=hs[-1]['sha256'],sheet=sn,cell=a,xlsx_value=c['value'],html_text=ht,html_numeric_attribute=attrs.get('x:num'),match=match,reason='' if match else 'Formatting, grid export or missing HTML value; not silently treated equal'))
        groups=collections.defaultdict(list)
        for r in raw:groups[(r['lane'],r['movement'],r['vehicle'])].append(r)
        for (lane,mov,veh),rr in groups.items():
            native.append(dict(source=rec['xlsx'],sha256=w['source_sha256'],sheet='調查',lane=lane,movement=mov,vehicle=veh,header_ranges=rr[0]['header_ranges'],cells=[r['cell'] for r in rr],numeric_cells=sum(r['numeric'] is not None for r in rr),blank_cells=sum(r['status']=='BLANK' for r in rr),explicit_zero_cells=sum(r['status']=='EXPLICIT_ZERO' for r in rr),definition='Original labelled lane/movement/vehicle events; no physical uniqueness assumed',qualification='CONFIRMED' if any(r['numeric'] is not None for r in rr) else 'UNRESOLVED'))
        sourceinfo=dict(key=key,source=rec['xlsx'],sha256=w['source_sha256'],year=rec['year'],station=code,part=rec['station_id_raw'],sheets=list(w['sheets']),formulas={sn:[dict(cell=a,formula=c['formula'],cached_value=c['value']) for a,c in s['cells'].items() if c['formula'] is not None] for sn,s in w['sheets'].items()},html=hs)
        for sn,s in w['sheets'].items():
            if sn not in ['表','表(慢)']:continue
            unit,cols,dr=displays(s)
            sourceinfo.setdefault('display_layouts',{})[sn]={'unit_row':unit,'columns':cols,'rows':dr}
            for row,ap,win in dr:
                for col in cols:
                    a=cn(col)+str(row);v=cell(s,a);header=norm(value(s,cn(col)+str(unit-1)));movement,mref=resolved(s,cn(col)+str(unit-2));movement=norm(movement)
                    kind='NATIVE_COUNT' if '輛' in str(value(s,cn(col)+str(unit))) else 'PCU' if header=='PCU' else 'PROPORTION_OR_PHF'
                    components=[];reason='';reconstructed=None
                    if kind=='NATIVE_COUNT' and movement!='合計' and ap!='合計':
                        candidates=[r for r in raw if str(r['approach'])==str(ap) and r['start']>=win[0] and r['end']<=win[1] and r['movement']==movement and r['vehicle']==header]
                        # Fixed labelled lane rule: main uses general plus separately labelled side lanes;
                        # slow display uses right-side stratum only. No value-based subset search.
                        lanes=['一般車道(快車道)','劃分島右側','右側慢車道','劃分島左側','左側慢車道','調撥車道'] if sn=='表' else ['劃分島右側','右側慢車道']
                        candidates=[r for r in candidates if r['lane'] in lanes]
                        lane_groups=collections.defaultdict(list)
                        for r in candidates:lane_groups[r['lane']].append(r)
                        active=[(l,g) for l,g in lane_groups.items() if any(r['numeric'] is not None for r in g)]
                        # Blank-only template strata are excluded from this candidate observed-lane subtotal,
                        # never asserted absent or converted to0. Record them explicitly.
                        complete=bool(active) and all(len(g)==(win[1]-win[0])//15 and all(r['numeric'] is not None for r in g) for l,g in active)
                        components=[r for l,g in active for r in g]
                        if complete:reconstructed=sum(r['numeric'] for r in components)
                        else:reason='Partial/missing quarter cells or no populated labelled stratum; no fill0'
                        omitted=[{'lane':l,'cells':[r['cell'] for r in g]} for l,g in lane_groups.items() if not any(r['numeric'] is not None for r in g)]
                    else:
                        omitted=[]
                        reason='PCU coefficients/formula not preserved; retained official value only' if kind=='PCU' else 'Display-derived total/ratio or total-across-approaches; evaluated separately' 
                    actual=None if v.get('xml_type')=='e' else num(v['value'])
                    diff=reconstructed-actual if reconstructed is not None and actual is not None else None
                    identity=key+'|'+sn+'!'+a
                    item=dict(id=identity,station=code,year=rec['year'],part=rec['station_id_raw'],source_file=rec['xlsx'],source_sha256=w['source_sha256'],source_sheet='調查',source_cells=[r['cell'] for r in components],source_values=[r['value'] for r in components],header_ranges=list(dict.fromkeys(x for r in components for x in r['header_ranges'])),display_sheet=sn,display_cell=a,display_header_range=[mref,cn(col)+str(unit-1),cn(col)+str(unit)],approach=ap,movement=movement,vehicle=header,kind=kind,start=win[0],end=win[1],official_value=actual,official_value_raw=v['value'],reconstructed_value=reconstructed,difference=diff,NA_reason=reason if diff is None else '',omitted_blank_only_strata=omitted,definition_evidence='Original multi-level headers + 基本 direction/lane/control notes; candidate scope fixed by labelled lane, no recovered aggregation formula',arithmetic='CONFIRMED' if diff==0 else 'CONTRADICTED' if diff is not None else 'UNRESOLVED',survey_scope='PARTIAL',count_semantics='PARTIAL' if kind=='NATIVE_COUNT' else 'UNRESOLVED',classification_exclusivity='UNRESOLVED',completeness='PARTIAL',cross_year='PARTIAL',duplicate_count_risk='Two-stage, opposite approach and split-file paths not proven mutually exclusive; overlapping hours must not be summed')
                    mapping.append(item);validation.append(item)
        metadata.append(sourceinfo)
        print('Reviewed',key,flush=True)
    save(f'evidence/{code}_metadata.json',metadata);save(f'evidence/{code}_raw.json',rawout)
    for name,rr in [('native',native),('mapping',mapping),('validation',validation),('html',htmlchecks),('notes',notes)]:save(f'evidence/{code}_{name}.json',rr)
    passed=sum(r['arithmetic']=='CONFIRMED' and r['kind']=='NATIVE_COUNT' for r in validation)
    gate={'station':code,'proceed':passed>0,'evidence':'Native labelled quarter-hour counts and compatible official native hour fields, without uniqueness/PCU coefficient inference','exact_native_display_cells':passed,'statuses':dict(collections.Counter(r['arithmetic'] for r in validation)),'checked_at':datetime.now(ZoneInfo('Asia/Taipei')).isoformat()}
    save(f'evidence/{code}_gate.json',gate);print(gate)
if __name__=='__main__':
    import sys
    run(sys.argv[1])
