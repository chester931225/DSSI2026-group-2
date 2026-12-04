"""Public survey acquisition only: serial requests, immutable raw bytes, resumable journal.

No model, paid API, login, formal research writer, or Git mutation.
"""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.parse import urljoin, urlsplit, parse_qs, unquote
from urllib.robotparser import RobotFileParser
from email.message import Message
import argparse
import base64
import hashlib
import json
import re
import time
import csv
import xml.etree.ElementTree as ET
import requests
from bs4 import BeautifulSoup
import pymupdf as fitz

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
assert OUT == ROOT / 'data/temp/traffic_volume_survey_feasibility'
HOME_URL = 'https://bote.gov.taipei/cp.aspx?n=E0C93DC334AE8028'
USER_AGENT = 'TrafficSurveyFeasibilityAudit/1.0 (public academic data acquisition; serial requests)'
PAUSE = 1.5
JOURNAL = OUT / 'request_journal.jsonl'
INDEX = OUT / 'request_cache.json'

def now():
    return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def save_json(path, data):
    path = Path(path)
    assert path.resolve().is_relative_to(OUT)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + '.writepart')
    temp.write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2)+'\n', encoding='utf-8')
    for attempt in range(10):
        try:
            temp.replace(path); break
        except PermissionError:
            if attempt==9: raise
            time.sleep(min(2.,.1*(attempt+1)))

def write_csv(name, rows, fields=None):
    fields = fields or list(dict.fromkeys(k for row in rows for k in row))
    path = OUT / name
    assert path.resolve().is_relative_to(OUT)
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in row.items()})

def safe_filename(name):
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', unquote(name)).strip(' .')
    return name[:180] or 'unnamed'

def response_filename(response, url, fallback):
    header = response.headers.get('Content-Disposition','')
    msg = Message(); msg['Content-Disposition'] = header
    name = msg.get_filename()
    if not name:
        encoded = parse_qs(urlsplit(url).query).get('n', [''])[0]
        if encoded:
            try: name = base64.b64decode(encoded).decode('utf-8')
            except Exception: pass
    if not name:
        name = unquote(urlsplit(url).path.rsplit('/',1)[-1])
    if not name or '.' not in name or name.lower().endswith(('.aspx','.ashx')):
        name = fallback
    return safe_filename(name)

class Downloader:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent':USER_AGENT,'Accept-Encoding':'identity'})
        self.cache = json.loads(INDEX.read_text(encoding='utf-8')) if INDEX.exists() else {}
        self.cache_batch_size=20 if INDEX.name.startswith('html_cache') else 1
        self.cache_since_checkpoint=0
        pending=INDEX.with_suffix(INDEX.suffix+'.writepart')
        if pending.exists():
            try: recovery=json.loads(pending.read_text(encoding='utf-8'))
            except json.JSONDecodeError:
                pending.rename(pending.with_name(pending.name+'.incomplete_'+str(time.time_ns())))
                recovery={}
            for value in recovery.values():
                if value.get('status')=='success':
                    assert sha(OUT/value['local_path'])==value['sha256'], 'Unverified cache recovery'
            self.cache.update(recovery); save_json(INDEX,self.cache)
        # Successful transfer records are durably appended before batched cache
        # checkpoints. Replay only records absent from the last checkpoint.
        if self.cache_batch_size>1 and JOURNAL.exists():
            for line in JOURNAL.read_text(encoding='utf-8').splitlines():
                try: record=json.loads(line)
                except json.JSONDecodeError: continue
                if record.get('status')=='success' and record.get('url') not in self.cache:
                    assert sha(OUT/record['local_path'])==record['sha256']
                    self.cache[record['url']]={k:v for k,v in record.items() if k!='at'}
            save_json(INDEX,self.cache)
        self.last_request = 0.
        self.robot = {}

    def log(self, **record):
        with JOURNAL.open('a', encoding='utf-8') as f:
            f.write(json.dumps(dict(at=now(),**record), ensure_ascii=False)+'\n')

    def wait(self, delay=PAUSE):
        time.sleep(max(0., delay - (time.monotonic()-self.last_request)))
        self.last_request = time.monotonic()

    def check_host(self, url):
        host = (urlsplit(url).hostname or '').lower()
        assert urlsplit(url).scheme in ('https','http')
        assert host.endswith('.gov.taipei') or host in {'data.taipei'}, 'Unreviewed host: '+host

    def robots(self, url):
        base = urlsplit(url).scheme+'://'+urlsplit(url).netloc
        if base in self.robot: return self.robot[base]
        self.check_host(url)
        self.wait()
        response = self.session.get(base+'/robots.txt', timeout=(15,45))
        self.log(kind='robots',url=base+'/robots.txt',http_status=response.status_code,bytes=len(response.content))
        directory = OUT/'sources'/'policies'; directory.mkdir(parents=True,exist_ok=True)
        filename = directory/(urlsplit(url).netloc+'_robots.txt')
        filename.write_bytes(response.content)
        rp = RobotFileParser()
        if response.status_code == 200: rp.parse(response.text.splitlines())
        elif response.status_code in (404,410): rp.parse([])
        else: raise RuntimeError('robots.txt unavailable/restricted '+str(response.status_code)+' '+base)
        self.robot[base]=rp
        return rp

    def get(self, url, folder, fallback, kind='source'):
        self.check_host(url)
        existing = self.cache.get(url)
        if existing and existing.get('status')=='success':
            path = OUT/existing['local_path']
            if path.exists() and sha(path)==existing['sha256']:
                self.log(kind=kind,url=url,status='cache_verified',local_path=existing['local_path'])
                return path
        rp = self.robots(url)
        if not rp.can_fetch(USER_AGENT,url):
            self.log(kind=kind,url=url,status='robots_denied')
            raise RuntimeError('robots.txt disallows '+url)
        delay=max(PAUSE,float(rp.crawl_delay(USER_AGENT) or rp.crawl_delay('*') or 0))
        folder=OUT/folder; assert folder.resolve().is_relative_to(OUT)
        folder.mkdir(parents=True,exist_ok=True)
        key=hashlib.sha256(url.encode()).hexdigest()[:20]
        part=folder/(key+'.part')
        etagfile=folder/(key+'.part.json')
        for attempt in range(1,4):
            try:
                start=part.stat().st_size if part.exists() else 0
                headers={}
                if start:
                    headers['Range']=f'bytes={start}-'
                    if etagfile.exists():
                        meta=json.loads(etagfile.read_text())
                        if meta.get('etag') or meta.get('last_modified'):
                            headers['If-Range']=meta.get('etag') or meta['last_modified']
                self.wait(delay)
                with self.session.get(url,headers=headers,timeout=(15,90),stream=True,allow_redirects=True) as r:
                    for h in r.history: self.check_host(h.url)
                    self.check_host(r.url)
                    status=r.status_code
                    if status in (401,403,429):
                        self.log(kind=kind,url=url,http_status=status,status='access_restriction_stop',attempt=attempt)
                        raise PermissionError('Access restriction '+str(status))
                    r.raise_for_status()
                    if status==206:
                        assert r.headers.get('Content-Range','').startswith(f'bytes {start}-')
                        mode='ab'
                    else: start=0; mode='wb'
                    save_json(etagfile,dict(etag=r.headers.get('ETag'),last_modified=r.headers.get('Last-Modified')))
                    count=0
                    with part.open(mode) as f:
                        for block in r.iter_content(1024*128):
                            if block: f.write(block); count+=len(block)
                    if r.headers.get('Content-Length'):
                        assert count==int(r.headers['Content-Length']), 'Incomplete HTTP body'
                    assert part.stat().st_size < 512*1024*1024, 'Unexpected >512MB source'
                    original_name=response_filename(r,url,fallback)
                    dest=folder/original_name
                    if dest.exists() and sha(dest)!=sha(part):
                        dest=folder/(Path(original_name).stem+'__'+key+Path(original_name).suffix)
                    if dest.exists():
                        assert sha(dest)==sha(part); part.unlink()
                    else: part.replace(dest)
                    record=dict(url=url,final_url=r.url,kind=kind,status='success',downloaded_at=now(),
                        http_status=status,content_type=r.headers.get('Content-Type',''),original_filename=original_name,
                        local_path=dest.relative_to(OUT).as_posix(),bytes=dest.stat().st_size,sha256=sha(dest),
                        etag=r.headers.get('ETag'),last_modified=r.headers.get('Last-Modified'),attempt=attempt,
                        resumed_from_bytes=start)
                    self.cache[url]=record; self.log(**record)
                    self.cache_since_checkpoint+=1
                    if self.cache_since_checkpoint>=self.cache_batch_size:
                        save_json(INDEX,self.cache); self.cache_since_checkpoint=0
                    if etagfile.exists(): etagfile.unlink()
                    return dest
            except PermissionError: raise
            except Exception as error:
                self.log(kind=kind,url=url,status='failed_attempt',attempt=attempt,error=repr(error))
                http_status=getattr(getattr(error,'response',None),'status_code',None)
                if attempt==3 or http_status in (400,404,410):
                    self.cache[url]=dict(url=url,kind=kind,status='failed',error=repr(error),attempt=attempt,downloaded_at=now(),http_status=http_status)
                    save_json(INDEX,self.cache); raise
                time.sleep(min(15,2**attempt))

def bootstrap():
    dl=Downloader()
    page=dl.get(HOME_URL,'sources/pages','official_survey_home.html','official_index_page')
    soup=BeautifulSoup(page.read_bytes(),'html.parser')
    links=[dict(text=a.get_text(' ',strip=True),url=urljoin(HOME_URL,a.get('href',''))) for a in soup.select('a[href]')]
    save_json(OUT/'sources'/'official_page_links.json',links)
    pdfs=[x for x in links if 'MTE05bm05bqm' in x['url'] or '114年度官網交通流量' in x['text']]
    pdfs=list({parse_qs(urlsplit(x['url']).query).get('u',[''])[0]:x for x in pdfs}.values())
    assert len(pdfs)==1, pdfs
    pdf=dl.get(pdfs[0]['url'],'sources/index','114年度官網交通流量調查資料(1150930).pdf','survey_pdf_index')
    document=fitz.open(pdf)
    data=[]
    text=[]
    for page_no,p in enumerate(document,1):
        text.append(p.get_text())
        words=p.get_text('words')
        for link in p.get_links():
            if not link.get('uri'): continue
            box=fitz.Rect(link['from'])
            label=' '.join(w[4] for w in words if fitz.Rect(w[:4]).intersects(box))
            same_row=' '.join(w[4] for w in words if abs((w[1]+w[3])/2-(box.y0+box.y1)/2)<8)
            data.append(dict(page=page_no,label=label,row_text=same_row,url=link['uri'],rect=list(box)))
    save_json(OUT/'sources'/'index_pdf_hyperlinks.json',data)
    (OUT/'sources'/'index_pdf_text.txt').write_text('\n\n'.join(text),encoding='utf-8')
    print(json.dumps(dict(pdf=pdf.relative_to(OUT).as_posix(),pages=len(document),links=len(data),target_rows=[r for r in data if re.search(r'\b11[34]\b',r['row_text'])]),ensure_ascii=False,indent=2),flush=True)

CATEGORIES={'路口':'intersections','圓環':'roundabouts','路段':'road_sections','行人':'pedestrians'}

def catalogues():
    dl=Downloader()
    links=json.loads((OUT/'sources/index_pdf_hyperlinks.json').read_text(encoding='utf-8'))
    selected=[dict(year=int(re.search(r'\b(11[34])\b',r['row_text'])[1]),category=CATEGORIES[r['label']],category_zh=r['label'],url=r['url'])
              for r in links if re.search(r'\b11[34]\b',r['row_text']) and r['label'] in CATEGORIES]
    assert len(selected)==8 and len({(r['year'],r['category']) for r in selected})==8
    registries=[]
    for entry in sorted(selected,key=lambda x:(x['year'],x['category'])):
        path=dl.get(entry['url'],f"{entry['year']}/{entry['category']}/catalogue",'catalogue.pdf','category_catalogue')
        document=fitz.open(path); rows=[]; texts=[]
        for page_no,p in enumerate(document,1):
            texts.append(p.get_text())
            words=p.get_text('words')
            for link in p.get_links():
                target=link.get('uri') or link.get('file')
                if not target: continue
                box=fitz.Rect(link['from'])
                label=' '.join(w[4] for w in words if fitz.Rect(w[:4]).intersects(box))
                same_row=' '.join(w[4] for w in words if abs((w[1]+w[3])/2-(box.y0+box.y1)/2)<9)
                rows.append(dict(page=page_no,label=label,row_text=same_row,url=urljoin(entry['url'],target.replace('\\','/')),raw_link_target=target,link_kind=link['kind'],rect=list(box)))
        entry.update(local_path=path.relative_to(OUT).as_posix(),pages=len(document),links=len(rows),sha256=sha(path))
        registries.append(entry)
        stem=OUT/f"{entry['year']}/{entry['category']}/catalogue"
        save_json(stem/'hyperlinks.json',rows)
        (stem/'text.txt').write_text('\n\n'.join(texts),encoding='utf-8')
        print(json.dumps(dict(**entry,sample_links=rows[:4],text_start='\n'.join(texts)[:1200]),ensure_ascii=False),flush=True)
    save_json(OUT/'catalogue_registry.json',registries)

def protect():
    paths=['PROJECT.md','RESEARCH_HANDOVER.md','data/raw/G97_A_CAVLGE_P.shp','data/raw/G97_A_CAVLGE_P.dbf','data/raw/G97_A_CAVLGE_P.shx','data/raw/G97_A_CAVLGE_P.prj','data/raw/G97_A_CAVLGE_P.cpg','data/raw/taiwan-250101-free.shp.zip','data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv','finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_checkpoint.json','finding/assets/taipei_final_temporal_inference_qualification/delivery_manifest.json']
    target=OUT/'protected_inputs.json'
    current={p:sha(ROOT/p) for p in paths}
    if target.exists(): assert current==json.loads(target.read_text(encoding='utf-8'))
    else: save_json(target,current)
    print('Protected inputs verified: '+str(len(paths)),flush=True)

def plan():
    cats=json.loads((OUT/'catalogue_registry.json').read_text(encoding='utf-8'))
    rows=[]; stations={}
    for cat in cats:
        for link in json.loads((OUT/f"{cat['year']}/{cat['category']}/catalogue/hyperlinks.json").read_text(encoding='utf-8')):
            raw_row=link['row_text']
            match=re.search(r'\b[A-Z]+\d{3}(?:-\d{3}|-上下午|-離峰|\s*\([12]\))?',raw_row)
            assert match,raw_row
            sid=match[0].replace(' ','')
            station_name=raw_row[match.end():].replace('■','').strip()
            key=f"{cat['year']}/{cat['category']}/{sid}"
            stations.setdefault(key,dict(station_key=key,year=cat['year'],calendar_year=cat['year']+1911,
                category=cat['category'],category_zh=cat['category_zh'],station_id_raw=sid,
                physical_station_code=re.match(r'[A-Z]+\d{3}',sid)[0],station_name_raw=station_name,
                catalogue_url=cat['url'],catalogue_path=cat['local_path'],catalogue_page=link['page']))
            extension=Path(urlsplit(link['url']).path).suffix.lower()
            assert extension in ('.xlsx','.pdf','.htm','.html','.xls','.csv','.zip'),link
            rows.append(dict(**stations[key],url=link['url'],format=extension[1:],
                raw_link_target=link['raw_link_target'],folder=f"{cat['year']}/{cat['category']}/stations/{safe_filename(sid)}"))
    unique={}
    for row in rows:
        if row['url'] in unique: assert unique[row['url']]['station_key']==row['station_key']
        unique[row['url']]=row
    rows=list(unique.values())
    save_json(OUT/'acquisition_plan.json',rows)
    save_json(OUT/'station_catalogue_records.json',list(stations.values()))
    write_csv('survey_station_inventory.csv',list(stations.values()))
    print(json.dumps([dict(year=c['year'],category=c['category'],catalogue_rows=sum(s['year']==c['year'] and s['category']==c['category'] for s in stations.values()),links=sum(r['year']==c['year'] and r['category']==c['category'] for r in rows)) for c in cats],ensure_ascii=False,indent=2),flush=True)

def download(limit=None,samples=False):
    dl=Downloader(); plan=json.loads((OUT/'acquisition_plan.json').read_text(encoding='utf-8'))
    # Eight representative first stations first; then all remaining published links.
    plan.sort(key=lambda r:(0 if r['physical_station_code'] in ('A001','EI001','P001','R001') else 1,r['year'],r['category'],r['station_id_raw'],r['format']))
    if samples: plan=[r for r in plan if r['physical_station_code'] in ('A001','EI001','P001','R001')]
    if limit: plan=plan[:limit]
    failed=0
    for i,row in enumerate(plan,1):
        try:
            dl.get(row['url'],row['folder'],row['station_id_raw']+'.'+row['format'],'station_'+row['format'])
        except PermissionError: raise
        except Exception as error:
            failed+=1; print(json.dumps(dict(failed=row['url'],error=repr(error))),flush=True)
        if i%12==0 or i==len(plan):
            print(json.dumps(dict(processed=i,total=len(plan),failed=failed,success_cache=sum(x.get('status')=='success' for x in dl.cache.values()),at=now())),flush=True)
    refresh_manifests(dl.cache)

def refresh_manifests(cache=None):
    cache=cache or json.loads(INDEX.read_text(encoding='utf-8'))
    plan=json.loads((OUT/'acquisition_plan.json').read_text(encoding='utf-8'))
    lookup={r['url']:r for r in plan}
    rows=[]
    for url,record in cache.items():
        info=lookup.get(url,{})
        rows.append({**{k:info.get(k,'') for k in ['year','category','category_zh','station_key','station_id_raw','station_name_raw','format']},**record})
    write_csv('download_manifest.csv',rows)
    failures=[r for r in rows if r.get('status')!='success']
    write_csv('download_failures.csv',failures, list(dict.fromkeys(k for r in rows for k in r)))

def evidence():
    global INDEX,JOURNAL
    INDEX=OUT/'evidence_cache.json'; JOURNAL=OUT/'evidence_request_journal.jsonl'
    dl=Downloader()
    urls=[
      ('open_data_statement','https://bote.gov.taipei/cp.aspx?n=8FC866F8D920A808'),
      ('dataset_link_catalogue','https://data.taipei/dataset/detail?id=68767aa4-6703-4760-8a0e-74c641d66b90'),
      ('historical_restricted_107','https://data.taipei/dataset/detail?id=f1e4f064-8163-4418-809d-d59d5686b373'),
      ('historical_108','https://data.taipei/dataset/detail?id=50c245d8-79b0-4572-b19c-3deaf41a1345'),
      ('annual_link_csv','https://data.taipei/api/frontstage/tpeod/dataset/resource.download?rid=e2311fce-e104-41cd-b8c7-57ad433fc49a'),
      ('budget_reference_113','https://www-ws.gov.taipei/001/Upload/456/relfile/22426/9399562/a365331d-f314-46b3-a4de-2eb6cec37291.pdf'),
    ]
    for name,url in urls:
        try:
            path=dl.get(url,'sources/evidence',name+('.csv' if name.endswith('csv') else '.pdf' if name.startswith('budget') else '.html'),name)
            if path.suffix=='.html':
                text=BeautifulSoup(path.read_bytes(),'html.parser').get_text(' ',strip=True)
                (path.with_suffix('.text.txt')).write_text(text,encoding='utf-8')
            elif path.suffix=='.csv': print(path.read_text(encoding='utf-8-sig'),flush=True)
            print(name,path.name,path.stat().st_size,flush=True)
        except Exception as error: print(name,repr(error),flush=True)

def html_probe():
    global INDEX,JOURNAL
    INDEX=OUT/'html_cache.json'; JOURNAL=OUT/'html_request_journal.jsonl'
    dl=Downloader(); main=json.loads((OUT/'request_cache.json').read_text(encoding='utf-8'))
    selected=[(url,r) for url,r in main.items() if r.get('kind')=='station_htm' and '/A001-113/' in r.get('local_path','')]
    assert len(selected)==1
    url,record=selected[0]
    soup=BeautifulSoup((OUT/record['local_path']).read_bytes(),'html.parser')
    link=next(n['href'] for n in soup.select('link[href]') if n['href'].endswith('filelist.xml'))
    path=dl.get(urljoin(url,link),str(Path(record['local_path']).parent/Path(link).parent),'filelist.xml','html_filelist_probe')
    print(path.read_text(encoding='utf-8-sig')[:12000],flush=True)

def html_dependencies(year=None):
    global INDEX,JOURNAL,PAUSE
    suffix='_'+str(year) if year else ''
    INDEX=OUT/('html_cache'+suffix+'.json'); JOURNAL=OUT/('html_request_journal'+suffix+'.jsonl'); PAUSE=.25
    dl=Downloader(); plan=json.loads((OUT/'acquisition_plan.json').read_text(encoding='utf-8'))
    if year and (OUT/'html_cache.json').exists():
        old=json.loads((OUT/'html_cache.json').read_text(encoding='utf-8'))
        if (OUT/'html_request_journal.jsonl').exists():
            for line in (OUT/'html_request_journal.jsonl').read_text(encoding='utf-8').splitlines():
                try: record=json.loads(line)
                except json.JSONDecodeError: continue
                if record.get('status')=='success' and record.get('url') not in old:
                    old[record['url']]={k:v for k,v in record.items() if k!='at'}
        for url,record in old.items():
            if record.get('local_path','').startswith(str(year)+'/') and record.get('status')=='success':
                assert sha(OUT/record['local_path'])==record['sha256']
                dl.cache.setdefault(url,record)
        save_json(INDEX,dl.cache)
    html_sources={r['url']:r for r in plan if r['format'] in ('htm','html') and (year is None or r['year']==year)}
    jobs={}; completed=set(); seen_roots=set(); errors=[]; attempted=0; last_change=time.monotonic()
    def add(source,parent_url,reference):
        if not reference or reference.startswith(('#','javascript:','mailto:','file:','data:')): return
        url=urljoin(parent_url,reference.replace('\\','/'))
        root_url=source['url'].rsplit('/',1)[0]+'/'
        if not url.startswith(root_url): return
        rel=unquote(url[len(root_url):].split('#',1)[0])
        if '.files/' not in rel or '..' in PureParts(rel): return
        key=url.split('#',1)[0]
        jobs.setdefault(key,dict(url=key,station_key=source['station_key'],year=source['year'],category=source['category'],
            station_id_raw=source['station_id_raw'],source_primary_url=source['url'],discovered_from=parent_url,
            reference=reference,folder=str(Path(source['folder'])/Path(rel).parent),source=source))
    def discover(source,url,path):
        if path.suffix.lower() in ('.htm','.html','.xml','.vml'):
            if path.suffix.lower()=='.xml':
                try:
                    root=ET.fromstring(path.read_bytes())
                    for node in root.iter():
                        for key,val in node.attrib.items():
                            if key.lower() in ('href','src'): add(source,url,val)
                except ET.ParseError: pass
            soup=BeautifulSoup(path.read_bytes(),'html.parser')
            for node in soup.select('[src],[href]'): add(source,url,node.get('src') or node.get('href'))
        elif path.suffix.lower()=='.css':
            for match in re.finditer(r'url\([\s\"\x27]*([^\)\"\x27]+)',path.read_text(encoding='utf-8',errors='replace')):
                add(source,url,match[1].strip())
    while True:
        main=json.loads((OUT/'request_cache.json').read_text(encoding='utf-8'))
        for url,source in html_sources.items():
            if url in seen_roots: continue
            record=main.get(url,{})
            if record.get('status')=='success':
                discover(source,url,OUT/record['local_path']); seen_roots.add(url); last_change=time.monotonic()
            elif record.get('status')=='failed': seen_roots.add(url)
        pending=[item for url,item in jobs.items() if url not in completed]
        if not pending:
            if len(seen_roots)==len(html_sources): break
            if time.monotonic()-last_change>900: raise RuntimeError('Primary discovery stalled; resume after reviewing primary downloader')
            time.sleep(5); continue
        job=pending[0]; url=job['url']; completed.add(url); attempted+=1
        try:
            path=dl.get(url,job['folder'],Path(urlsplit(url).path).name,'html_dependency')
            discover(job['source'],url,path)
        except PermissionError: raise
        except Exception as error:
            errors.append(dict(url=url,station_key=job['station_key'],error=repr(error)))
        if attempted%40==0:
            save_json(OUT/('html_dependency_plan'+suffix+'.json'),[{k:v for k,v in r.items() if k!='source'} for r in jobs.values()])
            print(json.dumps(dict(html_roots_seen=len(seen_roots),total_html_roots=len(html_sources),dependencies_attempted=attempted,
                discovered_dependencies=len(jobs),failed=len(errors),at=now())),flush=True)
    save_json(OUT/('html_dependency_plan'+suffix+'.json'),[{k:v for k,v in r.items() if k!='source'} for r in jobs.values()])
    save_json(INDEX,dl.cache)
    save_json(OUT/('html_dependency_summary'+suffix+'.json'),dict(roots=len(html_sources),roots_seen=len(seen_roots),dependencies=len(jobs),attempted=attempted,failures=errors,request_pause_seconds=PAUSE,
        scope='Explicit filelist, frame, worksheet, image/style references only; no JS execution or unlisted URL guessing'))
    print('HTML dependencies complete '+str(attempted)+'; failures '+str(len(errors)),flush=True)

def PureParts(path):
    return Path(path).parts

def html_combine():
    plans={}; cache={}; summaries=[]
    for year in (113,114):
        summary=json.loads((OUT/f'html_dependency_summary_{year}.json').read_text(encoding='utf-8'))
        summaries.append(summary)
        for row in json.loads((OUT/f'html_dependency_plan_{year}.json').read_text(encoding='utf-8')): plans[row['url']]=row
        cache.update(json.loads((OUT/f'html_cache_{year}.json').read_text(encoding='utf-8')))
    assert sum(s['roots_seen'] for s in summaries)==525
    save_json(OUT/'html_dependency_plan.json',list(plans.values()))
    save_json(OUT/'html_cache.json',cache)
    save_json(OUT/'html_dependency_summary.json',dict(roots=525,roots_seen=525,dependencies=len(plans),attempted=sum(s['attempted'] for s in summaries),
        failures=[f for s in summaries for f in s['failures']],request_pause_seconds=.25,workers_max=2,
        scope='All explicit HTML filelist/frame/worksheet/image/style references; no unlisted URL guessing; no JS execution'))
    print('Combined HTML dependencies '+str(len(plans)),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('phase',choices=['bootstrap','catalogues','protect','plan','download','manifests','evidence','html-probe','html-dependencies','html-combine'])
    parser.add_argument('--limit',type=int); parser.add_argument('--samples',action='store_true')
    parser.add_argument('--year',type=int,choices=[113,114])
    args=parser.parse_args()
    if args.phase=='bootstrap': bootstrap()
    elif args.phase=='catalogues': catalogues()
    elif args.phase=='protect': protect()
    elif args.phase=='plan': plan()
    elif args.phase=='download': download(args.limit,args.samples)
    elif args.phase=='manifests': refresh_manifests()
    elif args.phase=='evidence': evidence()
    elif args.phase=='html-probe': html_probe()
    elif args.phase=='html-dependencies': html_dependencies(args.year)
    elif args.phase=='html-combine': html_combine()
