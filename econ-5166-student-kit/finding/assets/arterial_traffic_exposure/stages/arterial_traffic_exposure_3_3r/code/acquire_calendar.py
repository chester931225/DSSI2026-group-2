"""Only the two explicitly authorized official calendar CSV metadata resources."""
from common import *
import urllib.request
def main():
 assert not (D/'calendar_input_pins.json').exists()
 p=read(D/'ATER_3_3R_Revision_Protocol.json');records=[]
 for year,url in p['calendar_metadata_only_authorized_urls'].items():
  target=D/'evidence/calendar'/('dgpa_'+year+'.csv');target.parent.mkdir(parents=True,exist_ok=True)
  assert not target.exists(),'No automatic redownload/overwrite'
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=40) as response:
   body=response.read(300001);assert len(body)<=300000 and len(body)>5000
   assert response.status==200
   record={'year':int(year),'url':url,'final_url':response.url,'retrieved':now(),'content_type':response.headers.get('Content-Type'),'path':target.relative_to(K).as_posix()}
  with target.open('xb') as f:f.write(body)
  record.update(bytes=len(body),sha256=sha(target),purpose='Government office calendar metadata only; not newtraffic data',license='Government Open Data License1.0 per saved dataset page',metadata_page='https://data.gov.tw/dataset/14718',version='113 resource202407' if year=='2024' else '1141020update202510; use actual holiday schedule, preserve revision date')
  records.append(record)
 save(D/'calendar_input_pins.json',{'created':now(),'files':records,'scope':'Only two government calendar CSVs downloaded; no traffic/weather/event/newstation acquisition'})
 out('calendar_source_registry.csv',records)
 print('Calendar official metadata pinned',[(r['year'],r['bytes'],r['sha256']) for r in records])
if __name__=='__main__':main()
