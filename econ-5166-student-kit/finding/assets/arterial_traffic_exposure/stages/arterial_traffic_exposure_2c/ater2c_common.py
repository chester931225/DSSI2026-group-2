"""ATER-2C isolated offline helpers; no accident/value-derived source selection."""
from pathlib import Path
import csv,json,hashlib,re,unicodedata,collections,itertools,os
from datetime import datetime
from zoneinfo import ZoneInfo
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
A1=OUT.parent/'ater1_major_road_survey_coverage';A2=OUT.parent/'arterial_traffic_exposure_2';B=OUT.parent/'arterial_traffic_exposure_2b'
ACQ=OUT.parent/'traffic_volume_survey_feasibility';P1=OUT.parent/'traffic_volume_pilot_1';SEM=OUT.parent/'traffic_volume_pilot_1_semantics_review'
BASE=['motorway','motorway_link','trunk','trunk_link','primary','primary_link'];EXP=BASE+['secondary','secondary_link']
TASKS=[('A','信義路'),('A','南京東路'),('A','忠孝東路'),('A','基隆路'),('B','敦化南路'),('B','復興南路'),('B','敦化北路'),('B','松江路'),('C','仁愛路'),('C','和平東路'),('C','忠孝西路'),('C','民權東路')]
CORES={'信義計畫區附近':['信義路','基隆路','忠孝東路','松仁路','市府路','松壽路','逸仙路','莊敬路'],'東區商圈候選':['忠孝東路','敦化南路','復興南路','光復南路'],'南京金融商辦走廊候選':['南京東路'],'民生敦北商辦候選':['敦化北路','民生東路'],'中山松江商辦走廊候選':['中山北路','松江路'],'臺北車站西區核心候選':['忠孝西路','中華路'],'大安文教住宅走廊候選':['和平東路','仁愛路','敦化南路']}
def now():return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def save(name,obj):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def rows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def table(name,rr,fields=None):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);fields=fields or list(dict.fromkeys(k for r in rr for k in r))
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for r in rr:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list,tuple,set)) else v for k,v in r.items()})
def j(v):return json.loads(v) if isinstance(v,str) and v else [] if not v else v
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',str(s or '')).replace('臺','台'))
def family(s):return re.sub(r'[一二三四五六七八九十百0-9]+段','',norm(s))
def surface(t):return str(t.get('layer','0'))=='0' and t.get('bridge','no') in ['no','false','0'] and t.get('tunnel','no') in ['no','false','0']
def allowed(t):return not any(t.get(k) in ['no','private'] for k in ['access','vehicle','motor_vehicle']) and t.get('area')!='yes'
def directions(t):
 x=t.get('oneway','').lower()
 if x in ['yes','1','true']:return [1]
 if x in ['-1','reverse']:return [-1]
 if x in ['no','false','0'] or not x and t.get('highway') not in ['motorway','motorway_link'] and t.get('junction') not in ['roundabout','circular']:return [1,-1]
 return []
def lineparts(g):
 if g is None or g.is_empty:return []
 if g.geom_type in ['LineString','LinearRing']:return [g]
 return [x for z in getattr(g,'geoms',[]) for x in lineparts(z)]
def union(gs):
 import shapely as sh
 pp=[x for g in gs for x in lineparts(g)];return sh.union_all(pp) if pp else sh.LineString()
def reserve(key):
 expected={r['station_year_key'] for r in rows(OUT/'central_corridor_selection.csv')};assert key in expected
 file=OUT/'station_year_review_ledger.json';ledger=read(file) if file.exists() else {}
 if key not in ledger:
  assert len(ledger)<120;ledger[key]=dict(reserved=now(),status='RESERVED_BEFORE_DETAIL',cost_station_year=1);save(file.name,ledger)
 return ledger[key]
def finish(key,**details):
 p=OUT/'station_year_review_ledger.json';w=read(p);assert key in w;w[key].update(status='DETAIL_REVIEW_SAVED',completed=now(),**details);save(p.name,w)
def log(stage,status,detail):
 p=OUT/'processing_attempt_log.json';rr=read(p) if p.exists() else [];rr.append(dict(time=now(),stage=stage,status=status,detail=detail));save(p.name,rr)
