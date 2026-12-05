"""Review only ledger-reserved frozen station-years; two native strata, no PCU."""
from common import *
from ooxml import workbook,raw_rows,value,cn,ci,cell,html_grid
import zipfile,io,pymupdf
from decimal import Decimal
from datetime import timedelta
from PIL import Image,ImageDraw,ImageFont
def main(batch):
 assert not (O/f'evidence/extract_{batch}_complete.json').exists()
 assert sha(O/'frozen_reinforcement_selection.csv')==load(O/'ATER_3_1C_Reinforcement_Protocol.json')['selection_sha256']
 gate=next(r for r in rows(O/'batch_topology_gates.csv') if r['batch']==batch)
 if batch=='C' and not yes(gate['raw_count_review_allowed']):save('evidence/extract_C_complete.json',{'status':'STOPPED_BEFORE_RAW','station_year_cost':0,'reason':gate['reason']});return
 cat={r['station_key']:r for r in rows(Q/'survey_station_inventory.csv')};selected=[r for r in rows(O/'frozen_reinforcement_selection.csv') if r['batch']==batch];out=[];metadata=[];rawproof=[]
 for pick in selected:
  reserve(pick['station_year_key'])
  for key in j(pick['catalogue_records']):
   rec=cat[key];paths=j(rec['saved_paths']);src=next(Q/x for x in paths if x.endswith('.xlsx'));pinned(src);w=workbook(src);name=rec['year']+'_'+rec['station_id_raw'];save('evidence/workbooks/'+name+'.json',w);basic=w['sheets'].get('基本');survey=w['sheets'].get('調查')
   assert basic and survey,'Unexpected schema remains unqualified, no alternate source replacement'
   rr=raw_rows(survey);aps=[]
   date_raw=value(basic,'B6');source_date=None
   if num(date_raw) is not None and num(date_raw)>30000:
    origin=datetime(1904,1,1) if re.search(r'date1904=["\x27](?:1|true)',w['workbook_xml']) else datetime(1899,12,30)
    source_date=(origin+timedelta(days=num(date_raw))).date().isoformat()
   else:
    dm=re.search(r'(\d{3,4})[年/.-](\d{1,2})[月/.-](\d{1,2})',str(date_raw or ''))
    if dm:
     yy,mm,dd=map(int,dm.groups());source_date=datetime(yy+1911 if yy<1911 else yy,mm,dd).date().isoformat()
   date_match=bool(source_date and source_date in j(rec['dates']))
   for col in range(2,11):
    ap=value(basic,cn(col)+'13');road=value(basic,cn(col)+'14')
    if ap in list('ABCDEFGH') and road:aps.append({'approach':ap,'road':road,'family':family(road),'lanes':value(basic,cn(col)+'15'),'header_cells':[cn(col)+str(i) for i in [13,14,15]]})
   docpath=next((Q/x for x in paths if x.endswith('.pdf') and (Q/x).exists()),None);pictures=[]
   if docpath:
    pinned(docpath)
    with pymupdf.open(docpath) as doc:
     page=doc[0];rect=page.rect;pix=page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(rect.width*.53,0,rect.width,rect.height*.27));pictures.append(Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB'))
     write('evidence/pdf/'+name+'.txt','\n'.join(p.get_text() for p in doc))
   with zipfile.ZipFile(src) as z:
    for member in z.namelist():
     if not member.startswith('xl/media/'):continue
     try:
      im=Image.open(io.BytesIO(z.read(member)))
      if im.width>=240 and im.height>=120:pictures.append(im.convert('RGB'))
     except Exception:pass
   contact=Image.new('RGB',(1600,520),'white');draw=ImageDraw.Draw(contact);font=ImageFont.truetype('C:/Windows/Fonts/msjh.ttc',20);draw.text((10,5),name+'：原簡圖與前三大圖；不認證完整計數線',font=font,fill='black')
   for i,im in enumerate(pictures[:4]):im.thumbnail((390,450));contact.paste(im,(400*i,45))
   folder=O/'evidence/contacts';folder.mkdir(parents=True,exist_ok=True);contact.save(folder/(name+'.png'))
   htmlpath=next((Q/x for x in paths if x.endswith('.htm')),None);html_ref=[]
   if htmlpath:
    for i,sn in enumerate(w['sheets'],1):
     if sn not in ['基本','調查']:continue
     hp=htmlpath.with_suffix('.files')/f'sheet{i:03d}.htm'
     if hp.exists():pinned(hp);grid=html_grid(hp);save('evidence/html/'+name+'_'+str(i)+'.json',grid);html_ref.append({'sheet':sn,'relative_path':hp.relative_to(K).as_posix(),'sha256':sha(hp)})
   metadata.append({'batch':batch,'station_year_key':pick['station_year_key'],'site_proxy':pick['site_proxy'],'calendar_year':pick['calendar_year'],'road_family':pick['road_family'],'key':name,'source_file':src.relative_to(K).as_posix(),'source_sha256':w['source_sha256'],'basic_B2_station_name':value(basic,'B2'),'basic_B6_date':date_raw,'source_date_decoded':source_date,'catalogue_source_date_match':date_match,'dates':j(rec['dates']),'weekday_conflicts':j(rec['printed_weekday_conflicts']),'approaches':aps,'notes':{a:c['value'] for a,c in basic['cells'].items() if ci(a)<=8 and 13<=int(re.search(r'\d+',a)[0])<=32 and c['value'] not in [None,'']},'contact':'evidence/contacts/'+name+'.png','PDF':docpath.relative_to(K).as_posix() if docpath else None,'HTML_refs':html_ref,'source_formula_count':sum(c['formula'] is not None for s in w['sheets'].values() for c in s['cells'].values())})
   for ap in aps:
    if ap['family']!=pick['road_family']:continue
    for start,metric in itertools.product([420,1020],[SMALL,MOTO]):
     vehicle='小型車' if metric==SMALL else '機車';sel=[r for r in rr if r['approach']==ap['approach'] and r['lane']=='一般車道(快車道)' and r['movement']=='直進' and r['vehicle']==vehicle and r['start']>=start and r['end']<=start+120];active=num(ap['lanes']) is not None and num(ap['lanes'])>0;complete=active and len(sel)==8 and sorted(r['start'] for r in sel)==list(range(start,start+120,15)) and all(r['numeric'] is not None for r in sel)
     vals=[Decimal(str(r['value'])) for r in sel if r['numeric'] is not None];fractional=any(v!=v.to_integral_value() for v in vals);canonical=w['source_sha256']+'|調查|'+ap['approach']+'|'+str(start)+'|'+metric
     out.append({'batch':batch,'station_year_key':pick['station_year_key'],'site_proxy':pick['site_proxy'],'calendar_year':pick['calendar_year'],'road_family':pick['road_family'],'source_key':name,'source_file':src.relative_to(K).as_posix(),'source_sha256':w['source_sha256'],'source_sheet':'調查','approach':ap['approach'],'source_lanes':ap['lanes'],'source_road':ap['road'],'source_header_cells':ap['header_cells'],'window':'07-09' if start==420 else '17-19','start':start,'end':start+120,'metric':metric,'vehicle':vehicle,'canonical_source_id':canonical,'source_cells':[r['cell'] for r in sel],'source_values':[r['value'] for r in sel],'source_intervals':[[r['start'],r['end']] for r in sel],'merged_header_ranges':[r['header_ranges'] for r in sel],'value':float(sum(vals)) if complete else None,'native_complete':complete,'requires_noninteger_source_review':fractional,'unadjusted_count_proxy':float(sum(vals)) if complete and not fractional else None,'unadjusted_count_NA_reason':'Fractional saved source value; adjustment semantics unresolved, no invented conversion' if fractional else '' if complete else 'Incomplete/inactive eight-cell native source','dates':j(rec['dates']),'weekday_conflicts':j(rec['printed_weekday_conflicts']),'count_scope':'Original general-lane straight action event only; no two-stage/special lanes/fullcutline/unique-trip sum','NA_reason':'' if complete else 'Unknown/inactive approach or incomplete8 quarters; blanks never0'})
     rawproof.extend({'source_sha256':w['source_sha256'],'source_key':name,'metric':metric,'window':'07-09' if start==420 else '17-19',**r} for r in sel)
  finish(pick['station_year_key'],{'workbook_count':len(j(pick['catalogue_records']))})
 table('evidence/native_'+batch+'.csv',out);table('evidence/native_cells_'+batch+'.csv',rawproof);save('evidence/source_metadata_'+batch+'.json',metadata);save('evidence/extract_'+batch+'_complete.json',{'station_year_cost':len(selected),'native_source_rows':len(out),'complete':sum(r['native_complete'] for r in out),'original_cells':len(rawproof),'no_PCUs_or_new_coefficients':True});print(batch,len(selected),len(out))
if __name__=='__main__':main(__import__('sys').argv[1])
