"""Only the student-specified historical PBF; max400MB, two resumable attempts."""
from pathlib import Path
import sys, urllib.request, urllib.error, datetime, shutil, time, json
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from unit62b_control import *
def main():
 guard('download');assert read('unit62b_student_authorization.json')['historical_pbf_download_authorized']
 assert shutil.disk_usage(ROOT).free>2_000_000_000,'Insufficient disk'
 if PBF.exists():
  m=read('historical_pbf_source_manifest.json');assert sha(PBF)==m['sha256'];print('Verified existing PBF reused');return
 RAW.mkdir(parents=True,exist_ok=True)
 (RAW/'.gitignore').write_text('*.osm.pbf\n*.part\n',encoding='utf8')
 part=PBF.with_suffix(PBF.suffix+'.part');attempts=[]
 if '--finalize-curl' in sys.argv:
  # Windows Schannel retained TLS verification after Python's certificate failure.
  assert part.stat().st_size==289603818,'Exact official Content-Length not met'
  head=(TEMP/'pbf_http_headers.txt').read_text(encoding='utf8')
  assert '200 OK' in head and 'Content-Length: 289603818' in head
  part.rename(PBF)
  checksum_path=TEMP/'historical_checksum_response.txt'
  official_checksum=checksum_path.read_text(encoding='utf8') if checksum_path.exists() else None
  save('historical_pbf_source_manifest.json',dict(url=URL,final_url='https://download.geofabrik.de/asia/taiwan/taiwan-250101.osm.pbf',official_directory='https://download.geofabrik.de/asia/taiwan/',filename=PBF.name,path=PBF.relative_to(ROOT).as_posix(),bytes=PBF.stat().st_size,sha256=sha(PBF),http_headers=head,http_status=200,retrieved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),official_checksum_status='Unavailable: historical checksum not listed; probe response recorded separately',official_checksum=official_checksum,license='ODbL1.0; OpenStreetMap contributors; Geofabrik extract',license_url='https://www.openstreetmap.org/copyright',research_immutable=True,git_policy='Nested .gitignore excludes raw PBF/partial; manifest and reproduction code retained',transport='Windows curl Schannel; TLS verification enabled; no security changes',python_attempts=read('pbf_transfer_attempts.json'),actual_pbf_transfer_attempts=1,curl_reproduction="curl.exe --location --fail --max-time 900 --max-filesize 400000000 --proto '=https' --proto-redir '=https' --continue-at - --output data/raw/osm/2025-01-01/taiwan-250101.osm.pbf.part --dump-header data/temp/unit62b/pbf_http_headers.txt --silent --show-error "+URL))
  checkpoint(3,'Historical PBF acquired',['Specified historical PBF, exact size and local SHA'],['PBF header and snapshot']);print('PBF finalized',sha(PBF));return
 for i in range(2):
  start=part.stat().st_size if part.exists() else 0
  try:
   req=urllib.request.Request(URL,headers={'User-Agent':'DSSI-Unit62B-academic-source-verification','Range':f'bytes={start}-'} if start else {'User-Agent':'DSSI-Unit62B-academic-source-verification'})
   with urllib.request.urlopen(req,timeout=60) as response:
    status=response.status;head=dict(response.headers)
    if start and status!=206:raise RuntimeError('Server did not honor resume; refusing repeated full download')
    expected=int(response.headers.get('Content-Length','0'))+start
    assert 0<expected<=400_000_000,(expected,'400MB cap')
    with part.open('ab' if start else 'wb') as f:
     last=time.monotonic()
     while True:
      block=response.read(2**20)
      if not block:break
      f.write(block)
      if f.tell()>400_000_000:raise RuntimeError('400MB cap')
      if time.monotonic()-last>20:print('PBF bytes',f.tell(),flush=True);last=time.monotonic()
    assert part.stat().st_size==expected,'Incomplete response'
   attempts.append(dict(attempt=i+1,resumed_from=start,status=status,expected_bytes=expected));break
  except Exception as e:
   attempts.append(dict(attempt=i+1,resumed_from=start,error=repr(e)))
   save('pbf_transfer_attempts.json',attempts)
   if i==1:raise
 else:raise RuntimeError('Transfer failed')
 part.rename(PBF)
 checksum_status='unavailable';checksum=None
 try:
  with urllib.request.urlopen(URL+'.md5',timeout=30) as r:checksum=r.read(1024).decode('ascii').strip()
  import hashlib
  actual=hashlib.md5(PBF.read_bytes()).hexdigest()
  assert actual==checksum.split()[0];checksum_status='official MD5 verified'
 except urllib.error.HTTPError as e:
  assert e.code==404;checksum_status='historical MD5 URL returned404; unavailable'
 save('historical_pbf_source_manifest.json',dict(url=URL,official_directory='https://download.geofabrik.de/asia/taiwan/',filename=PBF.name,path=PBF.relative_to(ROOT).as_posix(),bytes=PBF.stat().st_size,sha256=sha(PBF),http_headers=head,http_status=status,retrieved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),attempts=attempts,official_checksum_status=checksum_status,official_checksum=checksum,license='ODbL1.0; OpenStreetMap contributors; Geofabrik extract',license_url='https://www.openstreetmap.org/copyright',research_immutable=True,git_policy='Nested raw directory .gitignore excludes PBF and partial; source manifest/code committed by students, raw reacquisition separate'))
 checkpoint(3,'Historical PBF acquired',['Specified PBF saved, SHA computed'],['Header and exact snapshot verification']);print('PBF acquired',PBF.stat().st_size,sha(PBF),flush=True)
if __name__=='__main__':main()
