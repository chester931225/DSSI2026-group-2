"""Fixed-budget per-station-year OOXML/native-count and cross-format evidence."""
from ater2c_common import *
from ater2c_ooxml import workbook,raw_rows,displays,value,cell,resolved,cn,ci,num,norm as no,html_grid,interval
import pymupdf,zipfile,io
from PIL import Image,ImageDraw,ImageFont
def pdf_pcu(tables):
 out={}
 for t in tables:
  rr=t['rows'];ur=[i for i,row in enumerate(rr) if any('PHF' in str(v) for v in row)]
  if not ur or ur[0]<1:continue
  u=ur[0];phf=next(i for i,c in enumerate(rr[u]) if 'PHF' in str(c));cols=[i for i,c in enumerate(rr[u-1]) if i<phf and 'PCU' in str(c)]
  if not cols:continue
  col=max(cols);ap=None
  for ri,row in enumerate(rr[u+1:],u+1):
   lead=str(row[0] or '').strip()
   if lead.startswith('合計'):break
   m=re.match(r'^([ABCDEFGH])(?:\s|$)',lead)
   if m:ap=m[1]
   win=interval(' '.join(str(x or '') for x in row[:2]))
   if ap and win:out[(ap,*win)]=dict(page=t['page'],table=t['table'],row=ri,column=col,value=num(str(row[col]).replace(',','')),raw=row[col])
 return out
def review(pick,source_family_refresh=False):
 reserve(pick['station_year_key'])
 digest=hashlib.sha256(pick['station_year_key'].encode()).hexdigest()[:16]
 target='evidence/reviews/'+digest+'.json'
 if (OUT/target).exists():
  if not source_family_refresh:return read(OUT/target)
  assert source_family_refresh
  prior=OUT/('evidence/earlier_attempts/'+digest+'_before_family_resolution.json');assert not prior.exists()
  prior.parent.mkdir(parents=True,exist_ok=True);prior.write_bytes((OUT/target).read_bytes())
 source={r['station_key']:r for r in rows(ACQ/'survey_station_inventory.csv')};result=dict(station_year_key=pick['station_year_key'],site_proxy=pick['site_proxy'],category=pick['category'],calendar_year=pick['calendar_year'],corridors=j(pick['corridors']),first_batch=pick['first_batch'],metadata=[],native=[],metrics=[],status='REVIEWED')
 for recid in j(pick['catalogue_records']):
  rec=source[recid];paths=j(rec['saved_paths']);src=next(x for x in paths if x.endswith('.xlsx'));pdf=next((x for x in paths if x.endswith('.pdf') and (ACQ/x).is_file()),None);key=rec['year']+'_'+rec['station_id_raw'];w=None;cache_origin=None
  for old in [B,A2,SEM]:
   cached=old/'evidence/workbooks'/(key+'.json')
   if cached.exists():
    candidate=read(cached)
    if candidate.get('source_sha256')==sha(ACQ/src):w=candidate;cache_origin=str(cached.relative_to(ROOT));break
  if w is None:w=workbook(ACQ/src)
  save('evidence/workbooks/'+key+'.json',w)
  doc=pymupdf.open(ACQ/pdf) if pdf else None;tt=[];images=[];(OUT/'evidence/pdf').mkdir(parents=True,exist_ok=True)
  if doc:
   oldtable=next((old/'evidence/pdf'/(key+'_tables.json') for old in [B,A2,SEM] if (old/'evidence/pdf'/(key+'_tables.json')).exists()),None)
   if oldtable:tt=read(oldtable)
   else:
    for pi,page in enumerate(doc):
     for ti,t in enumerate(page.find_tables().tables):tt.append(dict(page=pi+1,table=ti,rows=t.extract()))
   (OUT/'evidence/pdf'/ (key+'.txt')).write_text('\n'.join(p.get_text() for p in doc),encoding='utf-8')
   rect=doc[0].rect;pix=doc[0].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(rect.width*.53,0,rect.width,rect.height*.25));pix.save(OUT/'evidence/pdf'/ (key+'_diagram.png'));images=[Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')]
  else:
   placeholder=Image.new('RGB',(390,300),'white');ImageDraw.Draw(placeholder).text((5,20),'PDF NOT ACQUIRED\nUse original XLSX/HTM evidence',fill='black');images=[placeholder]
  save('evidence/pdf/'+key+'_tables.json',tt)
  with zipfile.ZipFile(ACQ/src) as z:
   for member in z.namelist():
    if not member.startswith('xl/media/'):continue
    try:
     im=Image.open(io.BytesIO(z.read(member)))
     if im.width>=240 and im.height>=120:images.append(im.convert('RGB'))
    except Exception:pass
  contact=Image.new('RGB',(1600,500),'white');draw=ImageDraw.Draw(contact);font=ImageFont.truetype('C:/Windows/Fonts/msjh.ttc',20);draw.text((10,5),key+' 原簡圖與前三大圖；未套Office旋轉，不據此認定原圖錯誤',font=font,fill='black')
  for ix,im in enumerate(images[:4]):im.thumbnail((390,440));contact.paste(im,(ix*400,50))
  folder=OUT/'evidence/contacts';folder.mkdir(parents=True,exist_ok=True);contact.save(folder/(key+'.png'))
  hb=(ACQ/next(x for x in paths if x.endswith('.htm'))).with_suffix('.files');html={}
  for i,sn in enumerate(w['sheets'],1):
   hp=hb/f'sheet{i:03d}.htm'
   if hp.exists():html[sn]=html_grid(hp);save('evidence/html/'+key+'_'+str(i)+'.json',html[sn])
  metadata=dict(key=key,station_key=recid,station_id_raw=rec['station_id_raw'],source=src,source_sha256=w['source_sha256'],parsed_OOXML_reuse=cache_origin,pdf=pdf,pdf_status='EXISTING_LOCAL_PDF' if pdf else 'NOT_ACQUIRED_OR_LOCAL_ABSENT_NEVER_FABRICATED',pdf_sha256=sha(ACQ/pdf) if pdf else None,dates=j(rec['dates']),weekday_conflicts=j(rec['printed_weekday_conflicts']),source_sheets=list(w['sheets']),contact='evidence/contacts/'+key+'.png',formula_count=sum(c['formula'] is not None for s in w['sheets'].values() for c in s['cells'].values()))
  if '調查' not in w['sheets'] or '基本' not in w['sheets']:
   metadata['intersection_schema_status']='DIFFERENT_SCHEMA_REQUIRES_SECTION_OR_MANUAL_REVIEW';result['metadata'].append(metadata);continue
  basic=w['sheets']['基本'];raw=raw_rows(w['sheets']['調查']);result['native'].extend([dict(source_file=src,source_sha256=w['source_sha256'],**r) for r in raw])
  aps=[]
  for col in range(2,11):
   ap=value(basic,cn(col)+'13');road=value(basic,cn(col)+'14')
   if ap in list('ABCDEFGH') and road:
    fam=family(road);resolution=None
    if rec['station_id_raw']=='EI070' and norm(road)=='中山北路-段' and ap in ['B','D']:
     assert value(basic,'B2')=='中山北路~市民大道'
     fam='中山北路';resolution='Source B2 catalogue identity + both-year diagram B/D labels explicitly中山北路 with unknown printed section. Resolve family only; preserve -段 and never fill section number. Reviewed contacts113/114_EI070 and original Nodes; not fuzzy aliasing.'
    aps.append(dict(approach=ap,road=road,road_family=fam,lanes=value(basic,cn(col)+'15'),header_cells=[cn(col)+'13',cn(col)+'14',cn(col)+'15'],family_resolution_evidence=resolution))
  metadata.update(approaches=aps,notes={a:c['value'] for a,c in basic['cells'].items() if ci(a)<=8 and 13<=int(re.search(r'\d+',a)[0])<=32 and c['value'] not in [None,'']},native_cells=len(raw))
  try:unit,cols,dr=displays(w['sheets']['表']);bound=min(row for row,ap,win in dr if ap=='合計')
  except Exception as ex:unit=0;cols=[];dr=[];bound=0;metadata['display_parser_NA']=str(ex)
  pdfmap=pdf_pcu(tt)
  for apinfo in aps:
   roads=[c for c in j(pick['corridors']) if isinstance(c,str) and apinfo['road_family']==c]
   if not roads:continue
   ap=apinfo['approach']
   for start,end in [[420,540],[1020,1140]]:
    stem=dict(station_year_key=pick['station_year_key'],site_proxy=pick['site_proxy'],calendar_year=pick['calendar_year'],part=rec['station_id_raw'],source_file=src,source_sha256=w['source_sha256'],dates=j(rec['dates']),weekday_conflicts=j(rec['printed_weekday_conflicts']),approach=ap,approach_road=apinfo['road'],header_cells=apinfo['header_cells'],source_lanes=apinfo['lanes'],start=start,end=end,window='07-09' if start==420 else '17-19',corridors=roads)
    for vehicle,metric in [('小型車','NATIVE_GENERAL_THROUGH_SMALL'),('機車','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE')]:
     rr=[r for r in raw if r['approach']==ap and r['lane']=='一般車道(快車道)' and r['movement']=='直進' and r['vehicle']==vehicle and r['start']>=start and r['end']<=end]
     active=num(apinfo['lanes']) is not None and num(apinfo['lanes'])>0
     complete=active and len(rr)==8 and sorted(r['start'] for r in rr)==list(range(start,end,15)) and all(r['numeric'] is not None for r in rr)
     sid=w['source_sha256']+'|'+ap+'|'+str(start)+'|'+metric
     stage=[r for r in raw if r['approach']==ap and '二段' in r['vehicle'] and r['start']>=start and r['end']<=end]
     special=[r for r in raw if r['approach']==ap and r['vehicle']==vehicle and r['movement']=='直進' and r['lane']!='一般車道(快車道)' and r['start']>=start and r['end']<=end and r['numeric'] is not None]
     result['metrics'].append(dict(**stem,source_metric_id=sid,metric=metric,unit='native_small_vehicle_events_per_2h' if vehicle=='小型車' else 'native_ordinary_motorcycle_straight_events_per_2h',source_sheet='調查',source_cells=[r['cell'] for r in rr],source_values=[r['value'] for r in rr],header_ranges=list(dict.fromkeys(v for r in rr for v in r['header_ranges'])),value=sum(r['numeric'] for r in rr) if complete else None,native_qualification='CONFIRMED_SOURCE_STRATUM' if complete else 'UNRESOLVED',NA_reason='' if complete else 'Inactive/unknown approach or incomplete8 quarter cells; never blank->0',count_scope='Original general-lane straight action under exact vehicle header only; excludes all other lanes and separately labelled two-stage cells',motorcycle_two_stage_evidence=[dict(cell=r['cell'],value=r['value'],lane=r['lane'],movement=r['movement']) for r in stage],special_lane_same_vehicle_cells=[r['cell'] for r in special],independent_vehicle_qualification='UNRESOLVED',physical_first_leg_vs_second_stage_overlap='UNRESOLVED_NOT_SUMMED' if vehicle=='機車' else 'NOT_APPLICABLE'))
    pc=[c for c in cols if no(value(w['sheets']['表'],cn(c)+str(unit-1)))=='PCU' and no(resolved(w['sheets']['表'],cn(c)+str(unit-2))[0])=='合計'];cc=[];vv=[];hh=[];pp=[]
    if len(pc)==1:
     for a,b in [(start,start+60),(start+60,end)]:
      matches=[row for row,aa,win in dr if aa==ap and win==[a,b] and row<bound]
      if len(matches)!=1:continue
      address=cn(pc[0])+str(matches[0]);v=num(value(w['sheets']['表'],address));cc.append(address);vv.append(v);h=html.get('表',{}).get(address,{});hv=num(h.get('attrs',{}).get('x:num',h.get('text')));hh.append(v is not None and (hv==v or (v==0 and h.get('text') in ['-','－','–'])));proof=pdfmap.get((ap,a,b));pp.append(proof)
    good=len(vv)==2 and all(v is not None for v in vv) and all(hh) and all(p is not None and p['value']==v for p,v in zip(pp,vv))
    result['metrics'].append(dict(**stem,source_metric_id=w['source_sha256']+'|'+ap+'|'+str(start)+'|OFFICIAL_APPROACH_PCU',metric='OFFICIAL_APPROACH_PCU',unit='published_PCU_per_2h',source_sheet='表',source_cells=cc,source_values=vv,value=sum(vv) if good else None,native_qualification='CONFIRMED_DISPLAY_READ' if good else 'UNRESOLVED',NA_reason='' if good else 'Missing explicit fixed-hour PCU or contextual PDF/HTML map unresolved; raw vehicle strata may still be usable',count_scope='Published approach PCU only; no coefficients supplied, no full cross-section or cross-station PCU calibration claim',html_matches=hh,pdf_references=pp,independent_vehicle_qualification='NOT_APPLICABLE'))
  result['metadata'].append(metadata)
 save(target,result);finish(pick['station_year_key'],review_file=target,workbooks=len(result['metadata']),native_cells=len(result['native']),metric_rows=len(result['metrics']))
 print('Saved',pick['station_year_key'],'workbooks',len(result['metadata']),'metrics',len(result['metrics']),flush=True);return result
def aggregate():
 allreviews=[read(p) for p in sorted((OUT/'evidence/reviews').glob('*.json'))]
 table('directional_vehicle_proxy_qualification.csv',[r for w in allreviews for r in w['metrics']]);table('reviewed_native_cells.csv',[r for w in allreviews for r in w['native']]);save('evidence/source_metadata.json',[dict(station_year_key=w['station_year_key'],site_proxy=w['site_proxy'],**r) for w in allreviews for r in w['metadata']])
def main(batch):
 assert batch in ['A','B','C']
 if batch in ['B','C']:assert read(OUT/('batch_'+('A' if batch=='B' else 'B')+'_checkpoint.json'))['proceed_to_next'],'Common obstacle stop'
 selected=rows(OUT/'central_corridor_selection.csv');assert sha(OUT/'central_corridor_selection.csv')==read(OUT/'central_corridor_expansion_protocol.json')['selection_sha256']
 if (OUT/f'extract_batch_{batch}_complete.json').exists():raise RuntimeError('Batch already complete; do not repeat')
 for pick in selected:
  if pick['first_batch']==batch:review(pick)
 aggregate();save(f'extract_batch_{batch}_complete.json',dict(completed=now(),batch=batch,detail_station_years=sum(r['first_batch']==batch for r in selected),cost_total=len(read(OUT/'station_year_review_ledger.json')),cap=120))
if __name__=='__main__':main(__import__('sys').argv[1])
