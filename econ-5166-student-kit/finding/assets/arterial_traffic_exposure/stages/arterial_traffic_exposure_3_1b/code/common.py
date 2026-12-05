"""ATER3.1B exact inputs/column whitelist. No routes, Outcomes or Git mutations."""
from pathlib import Path
import csv,json,hashlib,subprocess,math
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd

O=Path(__file__).resolve().parents[1];K=O.parents[2];R=K.parent
P=K/'data/temp/arterial_traffic_exposure_3_1';A1=K/'data/temp/ater1_major_road_survey_coverage';A2=K/'data/temp/arterial_traffic_exposure_2';B=K/'data/temp/arterial_traffic_exposure_2b';C=K/'data/temp/arterial_traffic_exposure_2c';Q=K/'data/temp/traffic_volume_survey_feasibility'
NOW=datetime.now(ZoneInfo('Asia/Taipei')).isoformat();HEAD='3fd3d84cb4c2afb7786ffb44206c11bc719789f9'
SMALL='NATIVE_GENERAL_THROUGH_SMALL';MOTO='NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE'
FEATURES={'RD':('道路密度','km/km²'),'MR':('原六類主要道路比例','0–1'),'JF':('普通拓樸交會頻率','nodes/km'),
 'population_density':('登記人口密度','persons/km²'),'elderly_ratio':('高齡人口比例','0–1'),'area_km2':('固定行政里面積','km²'),
 'road_length_km':('原effective道路線長','km'),'major_road_length_km':('原Base6 effective主要道路線長','km'),
 'compatible_road_length_km':('JF相容inclusive道路長度','km'),'ordinary_junction_nodes':('普通原拓樸節點數J','nodes')}
PRIORITY=['內湖區','文山區','士林區','北投區','南港區','萬華區']
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def arr(v):return json.loads(v) if isinstance(v,str) and v else v if isinstance(v,(list,dict)) else []
def yes(x):return x is True or x=='True'
def num(x):
 try:return float(x) if x not in ['',None,'__MISSING__'] else math.nan
 except (ValueError,TypeError):return math.nan
def save(n,x):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(x,f,ensure_ascii=False,indent=2);f.write('\n')
def write(n,s):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def table(n,rr,fields=None):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(dict.fromkeys(k for r in rr for k in r)),lineterminator='\n');w.writeheader()
  for r in rr:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict,tuple)) else '' if isinstance(v,float) and not math.isfinite(v) else v for k,v in r.items()})
def localrows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def source(p):
 pp=Path(p);rel=pp.relative_to(K).as_posix();pins=load(O/'source_input_pins.json')['files'];pin=next(x for x in pins if x['relative_path']==rel)
 assert sha(pp)==pin['sha256'],'Input identity mismatch: '+rel
 return pd.read_csv(pp,usecols=pin['columns'],dtype=str,keep_default_na=False,encoding='utf-8-sig').to_dict('records') if pp.suffix=='.csv' else load(pp)
def git(*a):return subprocess.check_output(['git','--no-optional-locks',*a],cwd=R)
