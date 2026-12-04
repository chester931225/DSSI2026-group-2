"""Bounded26 frozen source workbooks: native direction strata and published PCU."""
from ater2_common import *
from ater2_ooxml import workbook,raw_rows,displays,value,cell,resolved,cn,ci,num,norm as no,html_grid
import pymupdf,zipfile,io,math
from PIL import Image,ImageDraw,ImageFont
def main():
 assert not (OUT/'traffic_extract_complete.json').exists()
 proto=read(OUT/'corridor_selection_protocol.json');selected=rows(OUT/'corridor_pilot_selection.csv')
 assert sha(OUT/'corridor_pilot_selection.csv')==proto['selection_file_sha256']
 for pin in proto['sources']:assert sha(ROOT/pin['path'])==pin['sha256'],pin['path']
 survey={r['station_key']:r for r in rows(ACQ/'survey_station_inventory.csv')}
 rawall=[];meta=[];qual=[];checks=[];formulas=[];contacts=collections.defaultdict(list)
 for pick in selected:
  for record in j(pick['catalogue_records']):
   rec=survey[record];paths=j(rec['saved_paths']);src=next(x for x in paths if x.endswith('.xlsx'));pdf=next(x for x in paths if x.endswith('.pdf'));p=ACQ/src
   w=workbook(p);key=rec['year']+'_'+rec['station_id_raw'];save('evidence/workbooks/'+key+'.json',w)
   raw=raw_rows(w['sheets']['調查']);rawall.extend([dict(source=src,sha256=w['source_sha256'],**r) for r in raw])
   basic=w['sheets']['基本'];aps=[]
   notes={a:c['value'] for a,c in basic['cells'].items() if ci(a)<=8 and 13<=int(re.search(r'\d+',a)[0])<=32 and c['value'] not in [None,'']}
   for c in range(2,10):
    ap=value(basic,cn(c)+'13');road=value(basic,cn(c)+'14')
    if ap in list('ABCDEFGH') and road:
     aps.append(dict(approach=ap,road=road,road_family=family(road),lanes=value(basic,cn(c)+'15'),source_ranges=[cn(c)+'13',cn(c)+'14',cn(c)+'15']))
   doc=pymupdf.open(ACQ/pdf);texts=[page.get_text() for page in doc];pdf_tables=[]
   for pi,page in enumerate(doc):
    for ti,t in enumerate(page.find_tables().tables):pdf_tables.append(dict(page=pi+1,table=ti,rows=t.extract()))
   save('evidence/pdf/'+key+'_tables.json',pdf_tables)
   (OUT/'evidence/pdf'/ (key+'.txt')).write_text('\n'.join(texts),encoding='utf-8')
   rect=doc[0].rect;pix=doc[0].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(rect.width*.55,0,rect.width,rect.height*.25))
   pix.save(OUT/'evidence/pdf'/ (key+'_diagram.png'))
   contactimgs=[Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')]
   with zipfile.ZipFile(p) as z:
    for member in z.namelist():
     if member.startswith('xl/media/'):
      try:
       im=Image.open(io.BytesIO(z.read(member)))
       if im.width>=240 and im.height>=120:
        contactimgs.append(im.convert('RGB'))
      except Exception:pass
   contacts[rec['physical_station_code']].append((key,contactimgs[:7]))
   htmlbase=(ACQ/next(x for x in paths if x.endswith('.htm'))).with_suffix('.files')
   hgrids={sn:html_grid(htmlbase/f'sheet{ix:03d}.htm') for ix,sn in enumerate(w['sheets'],1)}
   for sn,grid in hgrids.items():save('evidence/html/'+key+'_'+str(list(w['sheets']).index(sn)+1)+'.json',grid)
   fs={sn:[dict(cell=a,formula=c['formula'],cached=c['value']) for a,c in s['cells'].items() if c['formula'] is not None] for sn,s in w['sheets'].items()};formulas.append(dict(source=src,formulas=fs))
   meta.append(dict(key=key,station_code=rec['physical_station_code'],site_proxy=pick['site_proxy'],corridor=pick['corridor'],calendar_year=rec['calendar_year'],source=src,sha256=w['source_sha256'],pdf=pdf,pdf_sha256=sha(ACQ/pdf),dates=j(rec['dates']),weekday_conflicts=j(rec['printed_weekday_conflicts']),approaches=aps,notes=notes,diagram='evidence/pdf/'+key+'_diagram.png',sheets=list(w['sheets'])))
   ds=w['sheets']['表'];unit,cols,displayrows=displays(ds)
   # A full list of native display arithmetic checks for relevant arterial approaches.
   targetaps={a['approach'] for a in aps if a['road_family']==pick['corridor']}
   for row,ap,win in displayrows:
    if ap not in targetaps:continue
    for c in cols:
     header=no(value(ds,cn(c)+str(unit-1)));mov=no(resolved(ds,cn(c)+str(unit-2))[0]);u=str(value(ds,cn(c)+str(unit)))
     if '輛' not in u or mov in ['合計','']:continue
     rr=[r for r in raw if r['approach']==ap and r['start']>=win[0] and r['end']<=win[1] and r['movement']==mov and r['vehicle']==header and r['lane'] in ['一般車道(快車道)','劃分島右側','右側慢車道','劃分島左側','左側慢車道','調撥車道']]
     by=collections.defaultdict(list)
     for r in rr:by[r['lane']].append(r)
     active={l:g for l,g in by.items() if any(r['numeric'] is not None for r in g)}
     complete=bool(active) and all(len(g)==(win[1]-win[0])//15 and all(r['numeric'] is not None for r in g) for g in active.values())
     subtotal=sum(r['numeric'] for g in active.values() for r in g) if complete else None
     actual=num(value(ds,cn(c)+str(row)));diff=subtotal-actual if subtotal is not None and actual is not None else None
     checks.append(dict(source=src,source_sha256=w['source_sha256'],approach=ap,start=win[0],end=win[1],movement=mov,vehicle=header,source_sheet='調查',source_cells=[r['cell'] for g in active.values() for r in g],source_values=[r['value'] for g in active.values() for r in g],source_header_ranges=list(dict.fromkeys(a for g in active.values() for r in g for a in r['header_ranges'])),blank_only_lanes={l:[r['cell'] for r in g] for l,g in by.items() if l not in active},display_sheet='表',display_cell=cn(c)+str(row),display_value=actual,reconstructed=subtotal,difference=diff,status='EXACT' if diff==0 else 'MISMATCH' if diff is not None else 'NA',NA_reason='' if diff is not None else 'Missing raw quarters/display; never filled0'))
   for ap in sorted(targetaps):
    for start,end in proto['windows']:
     stem=dict(id=key+'|'+ap+'|'+str(start),station_code=rec['physical_station_code'],site_proxy=pick['site_proxy'],corridor=pick['corridor'],calendar_year=rec['calendar_year'],part=rec['station_id_raw'],source_file=src,source_sha256=w['source_sha256'],dates=j(rec['dates']),weekday_conflicts=j(rec['printed_weekday_conflicts']),approach=ap,approach_road=next(a['road'] for a in aps if a['approach']==ap),basic_direction_header=next(a['source_ranges'] for a in aps if a['approach']==ap),start=start,end=end,window='07-09' if start==420 else '17-19',location_status='PENDING_VISUAL_TOPOLOGY_REVIEW',cross_year_definition='PARTIAL_SAME_LABEL_DIFFERENT_DATE_OR_LANE_CONTEXT',duplicate_risk='No EI089 merge; general straight small vehicles do not include motorcycle two-stage. Published PCU may contain separately classified lanes/bus. No unique vehicle claim.')
     rr=[r for r in raw if r['approach']==ap and r['lane']=='一般車道(快車道)' and r['movement']=='直進' and r['vehicle']=='小型車' and r['start']>=start and r['end']<=end]
     complete=len(rr)==8 and sorted(r['start'] for r in rr)==list(range(start,end,15)) and all(r['numeric'] is not None for r in rr)
     qual.append(dict(**stem,metric='NATIVE_GENERAL_THROUGH_SMALL',unit='native_small_vehicle_events_per_2h',value=sum(r['numeric'] for r in rr) if complete else None,source_sheet='調查',source_cells=[r['cell'] for r in rr],source_values=[r['value'] for r in rr],header_ranges=list(dict.fromkeys(a for r in rr for a in r['header_ranges'])),count_scope='Original general-lane through small-vehicle events only; no inlet/outlet total or unique vehicle claim',arithmetic_qualification='CONFIRMED' if complete else 'UNRESOLVED',scope_qualification='CONFIRMED_NATIVE_STRATUM' if complete else 'UNRESOLVED',NA_reason='' if complete else 'Incomplete8 original quarter cells; no blank-to0',html_match=None,pdf_match=None))
     # Official approach PCU sums two nonoverlapping fixed hours. No PCU conversion.
     pcols=[c for c in cols if no(value(ds,cn(c)+str(unit-1)))=='PCU' and no(resolved(ds,cn(c)+str(unit-2))[0])=='合計']
     cells_=[];vals=[];hmatch=[];pmatch=[]
     if len(pcols)==1:
      for a,b in [(start,start+60),(start+60,end)]:
       first_total=min(row for row,aa,win in displayrows if aa=='合計')
       matches=[row for row,aa,win in displayrows if aa==ap and win==[a,b] and row<first_total]
       if len(matches)!=1:continue
       cellref=cn(pcols[0])+str(matches[0]);v=num(value(ds,cellref));cells_.append(cellref);vals.append(v)
       hc=hgrids['表'].get(cellref,{});attrs=hc.get('attrs',{});hv=num(attrs.get('x:num',hc.get('text')))
       hmatch.append(v is not None and (hv==v or (v==0 and hc.get('text') in ['-','－','–'])))
       # Row-context numeric sequence in PDF tables; weaker than cell mapping, recorded honestly.
       orig_nums=[num(value(ds,cn(c)+str(matches[0]))) for c in cols if num(value(ds,cn(c)+str(matches[0]))) is not None]
       tokens=[[num(x) for x in re.findall(r'-?\d+(?:\.\d+)?',str(z or '').replace(',',''))] for t in pdf_tables for pr in t['rows'] for z in pr]
       pmatch.append(any(v in tt for tt in tokens) if v is not None else False)
     good=len(vals)==2 and all(x is not None for x in vals) and all(hmatch)
     qual.append(dict(**stem,metric='OFFICIAL_APPROACH_PCU',unit='published_PCU_per_2h',value=sum(vals) if good else None,source_sheet='表',source_cells=cells_,source_values=vals,header_ranges=[cn(pcols[0])+str(unit-2),cn(pcols[0])+str(unit-1)] if len(pcols)==1 else [],count_scope='Published approach PCU sum of two fixed nonoverlapping hours; not original vehicle count, coefficient recovery or calibrated cross-station exposure',arithmetic_qualification='CONFIRMED_DISPLAY_READ' if good else 'UNRESOLVED',scope_qualification='PARTIAL_OFFICIAL_DISPLAY_SCOPE',NA_reason='' if good else 'Missing fixed hours/PCU header or HTML mismatch',html_match=hmatch,pdf_match=pmatch,pdf_evidence_strength='Value presence only; source layout/diagram review required, not independent cell identification'))
   print('Extracted',key,flush=True)
 table('native_direction_cells.csv',rawall);table('native_display_reconstruction_checks.csv',checks);table('directional_traffic_qualification.csv',qual)
 save('evidence/source_metadata.json',meta);save('evidence/formula_inventory.json',formulas)
 # Source-only contacts: diagrams plus up to six large embedded images, no edit to originals.
 font=ImageFont.truetype('C:/Windows/Fonts/msjh.ttc',22)
 for code,entries in contacts.items():
  canvas=Image.new('RGB',(1800,450*len(entries)),'white');draw=ImageDraw.Draw(canvas)
  for iy,(key,ims) in enumerate(entries):
   draw.text((10,450*iy+5),key+'：原PDF簡圖＋既有內嵌圖（未套Office旋轉；不據此認定原圖錯誤）',font=font,fill='black')
   for ix,im in enumerate(ims[:4]):
    im.thumbnail((440,400));canvas.paste(im,(ix*450,450*iy+45))
  p=OUT/'evidence/contacts';p.mkdir(parents=True,exist_ok=True);canvas.save(p/(code+'.png'))
 save('traffic_extract_complete.json',dict(completed=now(),station_years=len(selected),source_workbooks=len(meta),raw_cells=len(rawall),direction_metric_rows=len(qual),native_display_exact=sum(r['status']=='EXACT' for r in checks),native_display_mismatch=sum(r['status']=='MISMATCH' for r in checks),formulas=sum(len(z) for f in formulas for z in f['formulas'].values()),source_metadata_sha256=sha(OUT/'evidence/source_metadata.json')))
if __name__=='__main__':main()
