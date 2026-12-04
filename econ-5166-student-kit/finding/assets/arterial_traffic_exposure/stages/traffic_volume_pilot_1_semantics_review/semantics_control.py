"""TV-P1R local-only immutable-source control. Never imports Pilot producers."""
import csv, hashlib, json
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
SRC=OUT.parent/'traffic_volume_survey_feasibility'
PILOT=OUT.parent/'traffic_volume_pilot_1'
ORDER=['EI127','EI017','EI089']
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def read(p): return json.loads(Path(p).read_text('utf-8-sig'))
def save(name,obj):
    p=OUT/name; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def table(name,rows,fields=None):
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    fields=fields or list(dict.fromkeys(k for r in rows for k in r))
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r in rows: w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in r.items()})
def records(): return [r for r in read(PILOT/'evidence/source_records.json') if r['physical_station_code'] in ORDER]
def initialize():
    p=OUT/'semantics_review_protocol.json'
    if p.exists(): raise RuntimeError('Protocol exists; use immutable saved protocol')
    source=[]
    for r in records():
        for rel in r['saved_paths']:
            source.append({'path':rel,'sha256':sha(SRC/rel),'bytes':(SRC/rel).stat().st_size})
    save(p.name,{'task':'TV-P1R','created':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),
      'authorization':'Student accepts TV-P1 technical delivery and Yellow. Only bounded local semantics review of EI127, EI017, EI089; original results immutable.',
      'sequence':ORDER,'gate':'Proceed only after preceding case has traceable usable official or native indicator; preserve partial scope. Stop if EI127 has no meaningful traceable rule.',
      'scope':{'station_pairs':3,'station_years':6,'workbooks':8},
      'metrics':{'A':'Official displayed traffic activity','B':'Explicit inbound cross section','C':'Lane and movement counts','D':'Unique nonduplicated vehicles','E':'Native strata','F':'Official PCU'},
      'qualification':['CONFIRMED','PARTIAL','UNRESOLVED','CONTRADICTED'],
      'rules':['No blank imputation','No invented PCU coefficients','Do not infer uniqueness from display arithmetic','No EI089 merged total without exclusivity evidence','Separate arithmetic/scope/semantics/exclusivity/completeness/cross-year qualification'],
      'forbidden':['network','new sources or stations','original Pilot rerun or edits','accident Outcome reads','models','AADT','VKT','annual exposure','Git mutations','formal progress changes'],
      'formal_progress_percent':87,'P21_STOP':True,'sources':source,
      'protected_manifests':{str(p.relative_to(ROOT)):sha(p) for p in [PILOT/'pilot_output_manifest.json',SRC/'audit_output_manifest.json']},
      'research_pins':read(PILOT/'pilot_input_pins.json')})
if __name__=='__main__': initialize()
