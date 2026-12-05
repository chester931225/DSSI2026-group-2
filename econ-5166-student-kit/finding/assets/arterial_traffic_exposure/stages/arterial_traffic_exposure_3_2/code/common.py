"""ATER-3.2 shared I/O; no old producer imported or executed."""
from pathlib import Path
import csv,json,hashlib,subprocess
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd
import numpy as np
D=Path(__file__).resolve().parents[1]
K=D.parents[2]
R=K.parent
C=K/'data/temp/arterial_traffic_exposure_3_1c'
E=K/'data/temp/arterial_traffic_exposure_3_1b'
V=K/'data/temp/arterial_traffic_exposure_3_1'
F=K/'finding/assets'
J=K/'data/processed/chapter7_temporal_joint_analysis'
HEAD='4ec0ec3d682dde72b4f6e8c6bc5717913e357628'
MODEL='C7B-Y1-JF'
M=F/'taipei_road_network_structure_accident_burden/models'/MODEL
def now():return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(o,f,ensure_ascii=False,indent=2,default=lambda x:x.item() if isinstance(x,np.generic) else str(x));f.write('\n')
def write(p,s):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def out(name,x):
 p=D/name;assert not p.exists(),('No overwrite',name)
 if not isinstance(x,pd.DataFrame):x=pd.DataFrame(x)
 for col in x:
  if x[col].map(lambda v:isinstance(v,(list,dict,set,tuple))).any():x[col]=x[col].map(lambda v:json.dumps(list(v) if isinstance(v,set) else v,ensure_ascii=False) if isinstance(v,(list,dict,set,tuple)) else v)
 x.to_csv(p,index=False,encoding='utf-8-sig',lineterminator='\n')
 return x
def git(*a):return subprocess.check_output(['git','--no-optional-locks',*a],cwd=R)
def input_csv(path,columns=None):
 p=Path(path);pins=read(D/'source_input_pins.json')['files'];rel=p.relative_to(K).as_posix();r=next(x for x in pins if x['path']==rel)
 assert sha(p)==r['sha256'],'Source identity mismatch'
 cols=columns or r['columns'];assert set(cols)<=set(r['columns'])
 return pd.read_csv(p,usecols=cols or None,dtype={c:str for c in ['village_id','village_a','village_b','district_id','population_district_code'] if c in cols},float_precision='round_trip')
def group_masks(m):return {'ALL_456':pd.Series(True,index=m.index),'ORIGINAL_104':m.original_104_flag,'NEW_10':m.new_10_flag,'UPDATED_114':m.updated_114_flag,'NON_CANDIDATE_342':m.non_candidate_342_flag}
def load_master():return pd.read_csv(D/'village_master_456.csv',dtype={'village_id':str,'district_id':str},float_precision='round_trip')
def log(event,detail):
 p=D/'processing_attempt_log.json';o=read(p) if p.exists() else {'events':[]};o['events'].append({'time':now(),'event':event,'detail':detail})
 # Only this new diagnostic log is append-updated; research inputs are immutable.
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2),encoding='utf-8')
