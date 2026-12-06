"""Bounded official metadata lookup authorized by the student's CRS addendum.
No accident data download, API queries, agency contact or source overwrite.
"""
from pathlib import Path
import urllib.request, hashlib, json
from datetime import datetime, timezone

D=Path(__file__).resolve().parents[1]
SOURCES={
 'taipei_dataset.html':'https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735',
 'national_catalogue.html':'https://data.gov.tw/dataset/130110',
 'official_report_form_after_1120701.pdf':'https://www-ws.gov.taipei/001/Upload/467/relfile/32284/5040008/7ddb52e9-ebae-4834-b41a-5f41d5074279.pdf',
}
def main():
 root=D/'evidence/official_crs_lookup';root.mkdir(parents=True,exist_ok=True)
 registry=[]
 for name,url in SOURCES.items():
  p=root/name;assert not p.exists(),'Metadata capture exists; do not repeat network lookup'
  req=urllib.request.Request(url,headers={'User-Agent':'Research metadata review (read-only)'})
  with urllib.request.urlopen(req,timeout=40) as response:
   b=response.read(3000000);status=response.status;ctype=response.headers.get('Content-Type');final=response.url
  assert len(b)<3000000
  with p.open('xb') as f:f.write(b)
  registry.append(dict(file=name,url=url,final_url=final,HTTP_status=status,content_type=ctype,
                       bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),retrieved_utc=datetime.now(timezone.utc).isoformat(),
                       role='Official metadata / blank codebook only; no accident observations',publication='HOLD'))
 with (root/'capture_manifest.json').open('x',encoding='utf-8') as f:json.dump(registry,f,ensure_ascii=False,indent=2)
 print('Captured',len(registry),'bounded official metadata sources; no accident downloads')
if __name__=='__main__':main()
