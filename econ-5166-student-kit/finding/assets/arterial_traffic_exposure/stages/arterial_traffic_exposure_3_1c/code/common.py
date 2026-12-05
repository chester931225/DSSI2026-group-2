"""ATER3.1C isolated outcome-blind helpers. Exclusive initial writes; no Git mutations."""
from pathlib import Path
import csv,json,hashlib,math,collections,itertools,re,unicodedata,os
from datetime import datetime
from zoneinfo import ZoneInfo
O=Path(__file__).resolve().parents[1];K=O.parents[2];R=K.parent
P=O.parent/'arterial_traffic_exposure_3_1';GAP=O.parent/'arterial_traffic_exposure_3_1b';A1=O.parent/'ater1_major_road_survey_coverage';A2=O.parent/'arterial_traffic_exposure_2';B=O.parent/'arterial_traffic_exposure_2b';C=O.parent/'arterial_traffic_exposure_2c';Q=O.parent/'traffic_volume_survey_feasibility'
BASE=['motorway','motorway_link','trunk','trunk_link','primary','primary_link'];EXP=BASE+['secondary','secondary_link'];VERS=['Base6','Expanded8','Urban_surface_candidate'];SMALL='NATIVE_GENERAL_THROUGH_SMALL';MOTO='NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE';HEAD='68f730927dfc1bd394441900c0b3941dfb77f0a9'
def now():return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def rows(p,cols=None):
 if cols:
  import pandas as pd
  return pd.read_csv(p,usecols=cols,dtype=str,keep_default_na=False,encoding='utf-8-sig').to_dict('records')
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def j(x):return json.loads(x) if isinstance(x,str) and x else x if isinstance(x,(list,dict)) else []
def yes(x):return x is True or x=='True'
def num(x):
 try:return float(x) if x not in ['',None,'__MISSING__'] else None
 except (TypeError,ValueError):return None
def save(n,v):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,indent=2,allow_nan=False);f.write('\n')
def write(n,v):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:f.write(v)
def table(n,rr,fields=None):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(dict.fromkeys(k for r in rr for k in r)),lineterminator='\n');w.writeheader()
  for r in rr:w.writerow({k:json.dumps(x,ensure_ascii=False) if isinstance(x,(dict,list,tuple)) else '' if x is None or isinstance(x,float) and not math.isfinite(x) else x for k,x in r.items()})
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
def lines(g):
 if g is None or g.is_empty:return []
 if g.geom_type in ['LineString','LinearRing']:return [g]
 return [x for z in getattr(g,'geoms',[]) for x in lines(z)]
def union(gs):
 import shapely as sh
 pp=[x for g in gs for x in lines(g)];return sh.union_all(pp) if pp else sh.LineString()
def reserve(key):
 selection=rows(O/'frozen_reinforcement_selection.csv');assert key in {r['station_year_key'] for r in selection}
 file=O/'station_year_review_ledger.json';ledger=load(file)
 assert key not in ledger['reviewed'],'Already detailed station-year; do not repeat'
 batch=next(r['batch'] for r in selection if r['station_year_key']==key)
 assert len(ledger['reviewed'])<12 and sum(x['batch']==batch for x in ledger['reviewed'].values())<{'A':2,'B':4,'C':2,'D':4}[batch]
 ledger['reviewed'][key]={'batch':batch,'reserved_before_counts':now(),'cost':1,'status':'RESERVED'}
 file.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def finish(key,detail):
 file=O/'station_year_review_ledger.json';ledger=load(file);ledger['reviewed'][key].update(status='REVIEWED',completed=now(),**detail);file.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def log(stage,event):
 p=O/'processing_attempt_log.json';v=load(p);v.append({'time':now(),'stage':stage,'event':event});p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def pinned(p):
 p=Path(p);pin=load(O/'source_input_pins.json')['files'][p.relative_to(K).as_posix()];assert sha(p)==pin['sha256'];return pin
