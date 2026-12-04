"""Bounded offline OOXML/HTML evidence and native/display reconciliation.

Run with one station code, strictly in protocol order. No source formulas run.
No PCU coefficients estimated or supplied. Blanks never become numeric zeros.
"""
from ater2b_common import *
# Pure helper reuse from sealed TV-P1R; producer/run function intentionally omitted.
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
