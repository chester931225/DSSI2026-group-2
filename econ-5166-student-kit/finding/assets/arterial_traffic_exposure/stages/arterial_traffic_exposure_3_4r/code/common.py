"""ATER3.3/3.4 isolated research helpers; never import old producers."""
from pathlib import Path
import csv,json,hashlib,subprocess,math,itertools,collections
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd
import numpy as np
D=Path(__file__).resolve().parents[1]
K=D.parents[2];R=K.parent
S=K/'data/temp/arterial_traffic_exposure_3_2'
C=K/'data/temp/arterial_traffic_exposure_3_1c'
E=K/'data/temp/arterial_traffic_exposure_3_1b'
A=K/'finding/assets/arterial_traffic_exposure'
HEAD='11767c6079473d77de0bef853946c70ac9278623'
ENV=['RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2']
THRESH={
 'STRICT':dict(env=.35,max=.75,mu=1.15,acc_ratio=2.,acc_gap=30,traffic_ratio=1.5,road_gap=1.5,length=200,ofr_low=.95,ofr_high=1.05,resid=5),
 'MAIN':dict(env=.5,max=1.,mu=1.25,acc_ratio=1.5,acc_gap=20,traffic_ratio=1.25,road_gap=1.,length=100,ofr_low=.9,ofr_high=1.1,resid=10),
 'RELAXED':dict(env=.75,max=1.5,mu=1.5,acc_ratio=1.25,acc_gap=10,traffic_ratio=1.15,road_gap=.75,length=50,ofr_low=.8,ofr_high=1.2,resid=20)}
def now():return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def j(s):
 if not isinstance(s,str):return s
 try:return json.loads(s)
 except json.JSONDecodeError:return json.loads(s.replace('\\"','"'))
def canon(s):return json.dumps(j(s),ensure_ascii=False,separators=(',',':'))
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(x,f,ensure_ascii=False,indent=2,default=lambda v:v.item() if isinstance(v,np.generic) else str(v));f.write('\n')
def write(p,s):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def rows(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def out(name,x,fields=None,root=None):
 p=(root or D)/name;p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists(),('No overwrite',name)
 if isinstance(x,pd.DataFrame):df=x.copy()
 else:df=pd.DataFrame(x,columns=fields) if fields is not None else pd.DataFrame(x)
 for c in df:
  if df[c].map(lambda v:isinstance(v,(list,dict,set,tuple))).any():df[c]=df[c].map(lambda v:json.dumps(sorted(v) if isinstance(v,set) else v,ensure_ascii=False) if isinstance(v,(list,dict,set,tuple)) else v)
 df.to_csv(p,index=False,encoding='utf-8-sig',lineterminator='\n');return df
def git(*a):return subprocess.check_output(['git','--no-optional-locks',*a],cwd=R)
def load(name,root=None):return pd.read_csv((root or D)/name,dtype={c:str for c in ['village_id','village_a','village_b','pair_id']},float_precision='round_trip')
def pinned(p,root=None):
 pp=Path(p);r=next(r for r in read((root or D)/'source_input_pins.json')['files'] if r['path']==pp.relative_to(K).as_posix())
 assert sha(pp)==r['sha256'];return r
def input_csv(p,columns=None):
 r=pinned(p);cols=columns or r['columns'];assert set(cols)<=set(r['columns'])
 return pd.read_csv(p,usecols=cols,dtype={c:str for c in ['village_id','village_a','village_b']},float_precision='round_trip')
def checkpoint(cp,outputs,completed,next_step,root=None):
 root=root or D;protocol=next(root.glob('*Protocol.json'))
 save(root/'evidence'/f'{cp}.json',{'completed_at':now(),'checkpoint':cp,'Protocol_sha256':sha(protocol),
   'input_pins_sha256':sha(root/'source_input_pins.json'),'outputs':[{'path':n,'sha256':sha(root/n),'bytes':(root/n).stat().st_size} for n in outputs],
   'technical_status':'PASS','completed':completed,'remaining_next_step':next_step,'limits':['Outcome-aware purposeful cases; not causal/independent/representative','No event data loaded; no new roads/models/weights'],'progress':87,'P21':'STOP'})
def protected_check():
 b=read(D/'protection_baseline.json')
 for n,h in b['files'].items():assert sha(K/n)==h,('Protected research/formal/control',n)
 for n,h in b['Git_metadata'].items():assert sha(R/'.git'/n)==h,('Git metadata changed',n)
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main'
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only') and not git('ls-files','--unmerged')
 return b
def ratio(a,b):return max(a,b)/min(a,b) if math.isfinite(a) and math.isfinite(b) and min(a,b)>0 else np.nan
def pid(a,b):return '|'.join(sorted([a,b]))
def context(r):return (str(r['road_family']),str(r['calendar_year']),str(r['metric']),str(r['window']),str(r['direction']),canon(r['endpoint_date_regime']))
def good(r):return r['eligibility_status']=='A_NATIVE_STRATUM_PROXY' and not r['unresolved_native_source_flag'] and np.isfinite(r['endpoint_average_proxy']) and r['effective_length_m']>0 and r['dates_known']

