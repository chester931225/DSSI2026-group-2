"""One-off bounded public document probes, no credentials or history downloads."""
from pathlib import Path
import sys,json,urllib.request,hashlib
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit62a_control as c
TARGETS={
 'survey_index_2025.pdf':'https://www-ws.gov.taipei/Download.ashx?icon=..pdf&n=MTE05bm05bqm5a6Y57ay5Lqk6YCa5rWB6YeP6Kq/5p%2Bl6LOH5paZKDExNTA5MzApLnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvNDU2L3JlbGZpbGUvMC8zMDMyMy9hNzRhNjM2YS1lMTg1LTRlNGQtYWMxZi01ZGRiY2M5ZGNmZDgucGRm',
 'VD_static_current.xml':'https://tcgbusfs.blob.core.windows.net/blobtisv/VD.xml',
 'VD_dynamic_single_response.xml':'https://tcgbusfs.blob.core.windows.net/blobtisv/GetVDDATA.xml'}
def main():
 folder=c.OUT/'official_evidence';folder.mkdir(exist_ok=True);logs=[]
 for name,url in TARGETS.items():
  p=folder/name
  if p.exists():logs.append({'file':p.relative_to(ROOT).as_posix(),'url':url,'bytes':p.stat().st_size,'sha256':c.sha(p),'status':'saved public one-response document; reused'});continue
  try:
   request=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (academic data feasibility; one document request)'})
   with urllib.request.urlopen(request,timeout=30) as res:
    content=res.read(3*1024*1024+1);assert len(content)<=3*1024*1024,'Document exceeds 3MB bound; not saved'
    if name.endswith('.pdf'):assert content.startswith(b'%PDF')
    else:assert b'<' in content[:200]
    p.write_bytes(content)
    logs.append({'file':p.relative_to(ROOT).as_posix(),'url':url,'bytes':len(content),'sha256':c.sha(p),'status':'saved public one-response document','content_type':res.headers.get('Content-Type'),'access_date':'2026-12-01'})
  except Exception as e:logs.append({'url':url,'status':'Access unavailable','error':str(e),'access_date':'2026-12-01'})
 c.save('bounded_public_probe_log.json',logs)
 p=folder/'survey_index_2025.pdf'
 if p.exists():
  import fitz
  doc=fitz.open(p);links=[]
  for i,page in enumerate(doc):
   for link in page.get_links():
    if link.get('uri'):links.append({'page':i+1,'rect':list(link['from']),'url':link['uri']})
  c.save('survey_index_links.json',links)
 print(json.dumps(logs,ensure_ascii=False,indent=2));print('PDF links',len(links) if p.exists() else 0)
def survey_probes():
 folder=c.OUT/'official_evidence';links=c.read('survey_index_links.json');logs=[]
 for year in [113,114]:
  target=next(x['url'] for x in links if f'/{year}%' in x['url'] and x['url'].endswith('%E8%B7%AF%E6%AE%B5.pdf'))
  name=f'survey_road_{year}.pdf';path=folder/name
  try:
   req=urllib.request.Request(target,headers={'User-Agent':'Mozilla/5.0'},method='HEAD')
   with urllib.request.urlopen(req,timeout=25) as res:
    length=res.headers.get('Content-Length');ctype=res.headers.get('Content-Type');status=res.status
   row={'year':year+1911,'url':target,'HEAD_status':status,'Content_Length':length,'Content_Type':ctype,'access_date':'2026-12-01'}
   if length and int(length)>3*1024*1024:row['status']='Official file link responds; exceeds finite document download cap; content not read'
   else:
    with urllib.request.urlopen(urllib.request.Request(target,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as res:
     data=res.read(3*1024*1024+1)
    if len(data)>3*1024*1024:row['status']='Read stopped at 3MB cap; no file saved'
    else:
     assert data.startswith(b'%PDF');path.write_bytes(data);row.update({'status':'Historical survey document accessible and saved','file':path.relative_to(ROOT).as_posix(),'bytes':len(data),'sha256':c.sha(path)})
   logs.append(row)
  except Exception as e:logs.append({'year':year+1911,'url':target,'status':'Access unavailable; historical file content not verified','error':str(e),'access_date':'2026-12-01'})
 c.save('historical_survey_probe_log.json',logs);print(json.dumps(logs,ensure_ascii=False,indent=2))
def station_probes():
 import fitz
 from urllib.parse import urljoin
 logs=[];folder=c.OUT/'official_evidence'
 for row in c.read('historical_survey_probe_log.json'):
  year=row['year'];roc=year-1911;p=folder/f'survey_road_{roc}.pdf'
  doc=fitz.open(p)
  link=next(x['file'] for x in doc[0].get_links() if x.get('file','').startswith('PDF/A001-'))
  target=urljoin(row['url'],link);result={'year':year,'source_index':p.relative_to(ROOT).as_posix(),'relative_link':link,'url':target,'sampling':'First listed road station A001 each year; fixed before reading any station results','access_date':'2026-12-01'}
  try:
   with urllib.request.urlopen(urllib.request.Request(target,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as response:data=response.read(3*1024*1024+1)
   assert len(data)<=3*1024*1024,'Exceeds document cap';assert data.startswith(b'%PDF')
   dest=folder/f'station_A001_{year}.pdf';dest.write_bytes(data);d=fitz.open(dest);text='\n'.join(p.get_text() for p in d)
   result.update({'status':'Historical station content read','file':dest.relative_to(ROOT).as_posix(),'bytes':len(data),'sha256':c.sha(dest),'pages':len(d),'text_excerpt_for_verification':text[:6500]})
   d[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(c.TEMP/f'station_{year}.png')
  except Exception as error:result.update({'status':'Station content not accessible','error':str(error)})
  logs.append(result)
 c.save('historical_station_verification.json',logs);print(json.dumps(logs,ensure_ascii=False,indent=2))
if __name__=='__main__':
 if '--station-probes' in sys.argv:station_probes()
 elif '--survey-probes' in sys.argv:survey_probes()
 else:main()
