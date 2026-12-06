"""New revision-only helpers. Import only sealed pure helpers, never producers."""
from pathlib import Path
import sys
K0=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(K0/'data/temp/arterial_traffic_exposure_4/code'))
from common import *
O4=D;O5=T/'arterial_traffic_exposure_5';O6=T/'arterial_traffic_exposure_6'
D4=T/'arterial_traffic_exposure_4r';D5=T/'arterial_traffic_exposure_5r';D6=T/'arterial_traffic_exposure_6r'
PROX=['ROAD_ONLY','SURVEY_ONLY','BOTH','NEITHER','UNKNOWN']
def rcp(root,n,outputs,next_step):
 existing=root/f'evidence/RCP{n:02}.json'
 if existing.exists():
  for r in read(existing)['outputs']:assert sha(root/r['path'])==r['sha256']
  return
 save(root/f'evidence/RCP{n:02}.json',dict(checkpoint=f'RCP{n:02}',created=now(),status='PASS',
  Protocols={p.name:sha(p) for p in root.glob('*Protocol.json')},
  source_pins_sha256=sha(root/'source_input_pins.json'),
  outputs=[dict(path=Path(p).relative_to(root).as_posix(),sha256=sha(p),bytes=Path(p).stat().st_size) for p in outputs],
  limits=['Post-result exploratory revision','CRS/precision uncertified; PRIMARY_DISTANCE_UNRESOLVED','Proximity is not road attribution; SCI not exposure rate'],next_step=next_step,progress=87,P21='STOP'))
def prox(a,b):return 'BOTH' if a and b else 'ROAD_ONLY' if a else 'SURVEY_ONLY' if b else 'NEITHER'
def protected():
 import subprocess
 base=read(D4/'protection_baseline.json')
 for p,h in base['expected_files'].items():assert sha(R/p)==h,p
 for p,h in base['Git_metadata'].items():assert sha(R/'.git'/p)==h,p
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()==base['HEAD']
 for a in [('diff','--name-only'),('diff','--cached','--name-only'),('ls-files','--unmerged')]:
  assert not subprocess.check_output(['git','--no-optional-locks',*a],cwd=R).strip()
def sealR(root,stage):seal(root,stage)
