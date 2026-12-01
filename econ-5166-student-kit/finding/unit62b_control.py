"""Unit 6.2B controls: versioned approvals, bounded sources, immutable history."""
from pathlib import Path
import datetime, hashlib, json, os, subprocess, shutil
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'finding/assets/taipei_historical_osm_topology_intersection_construction'
DATA=ROOT/'data/processed/unit62b_intersection_pilot'
TEMP=ROOT/'data/temp/unit62b'
RAW=ROOT/'data/raw/osm/2025-01-01'
PBF=RAW/'taiwan-250101.osm.pbf'
PINS={
 'data/processed/association/taipei_association_pooled.csv':'83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17',
 'data/processed/association/taipei_association_annual.csv':'8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a',
 'finding/assets/taipei_correlation_exploratory_association/chapter6_association_protocol_approved_v1_0.json':'0590f9630e8216cdaf31c3bbb4ee991fb4a7d3dfe9177f92eac1f1df0ef30abf',
 'finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json':'4ee7cda79ee199b2759c5cbd07c1a1ff770c2f78ee0d3c3c4a80e2d820d83ad5',
 'finding/assets/taipei_road_network_traffic_exposure_feasibility/delivery_manifest.json':'4c83ee79e86fca03d031e56b15b9e2468e8bcd59504d140c88ec7c5433cf8a62',
 'data/raw/taiwan-250101-free.shp.zip':'ad19e79129efc0a447db5fe5d684e732199a900251f04f2aacef821cfa9ff1ab',
 'data/raw/G97_A_CAVLGE_P.shp':'f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc',
 'data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv':'c2c4058c566b9219b60862e955944702ef0926acfb25200976166dd51c368b99',
 'data/processed/unit62a_road_candidate_pilot/pilot_environment.csv':'7846cda8f50b79cde2f08e28989d15e0b71481debe5b5a8e0c383b1585750712'}
URL='https://download.geofabrik.de/asia/taiwan-250101.osm.pbf'
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def save(name,v):
 OUT.mkdir(parents=True,exist_ok=True)
 (OUT/name).write_text(json.dumps(v,ensure_ascii=False,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x)),encoding='utf8')
def read(name):return json.loads((OUT/name).read_text(encoding='utf8'))
def git(*a):return subprocess.check_output(['git',*a],cwd=ROOT,text=True,encoding='utf8').strip()
def gitstate():return dict(branch=git('branch','--show-current'),HEAD=git('rev-parse','HEAD'),cached_origin_main=git('rev-parse','refs/remotes/origin/main'),staged=git('diff','--cached','--name-only'),status=git('status','--porcelain=v1'),git_writes=0,live_push_verified=False)
def own(rel):return 'unit62b' in rel.name or 'taipei_historical_osm_topology_intersection_construction' in rel.as_posix() or rel.as_posix().startswith('data/raw/osm/2025-01-01/')
def env_fingerprint():
 paths=[]
 for base,dirs,files in os.walk(ROOT/'.venv'):
  dirs[:]=[x for x in dirs if x not in ['__pycache__']]
  for f in files:
   p=Path(base)/f
   if f=='METADATA' or f in ['pyvenv.cfg','kernel.json','python.exe']:
    paths.append(dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
 return paths
def check_pins():
 for p,h in PINS.items():assert sha(ROOT/p)==h,p
def protected_check():
 bad=[]
 for x in read('protected_artifact_registry.json')['files']:
  if x['path']=='PROJECT.md':continue
  p=ROOT/x['path']
  if not p.is_file() or sha(p)!=x['sha256']:bad.append(x['path'])
 assert not bad,bad
 assert env_fingerprint()==read('workspace_preflight.json')['original_environment_fingerprint']
 check_pins();return len(read('protected_artifact_registry.json')['files'])
def checkpoint(n,label,done,pending,**extra):
 v=dict(stage=n,label=label,updated_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='in_progress',completed=done,remaining=pending,next_authorized_task=pending[0] if pending else 'STOP; student human QA',input_pins=PINS,pbf_sha256=sha(PBF) if PBF.exists() else None,protocol_sha256=sha(OUT/'unit62b_research_protocol.json') if (OUT/'unit62b_research_protocol.json').exists() else None,new_accident_outcome_associations=0,real_accident_outcome_model_fits=0,git_writes=0,**extra)
 save(f'checkpoint_{n:02d}.json',v);save('unit62b_checkpoint.json',v)
def guard(action,*,authorized=True,url=URL,pilot_unchanged=True,human_approved=False,status='B',outcome=False):
 assert authorized,'Unit6.2B authorization missing'
 assert not outcome and pilot_unchanged,'Outcome selection or changed pilot prohibited'
 assert action not in {'original_env','original_shp','original_road_length','formal_registry','association_csv','outcome_correlation','outcome_fit','hypothesis_change','budget_change','traffic','vkt','finding_approval','unit63','git_write','proxy_promotion','latest_osm'},action
 if action=='download':assert url==URL,'Only specified historical PBF authorized'
 if action in {'full_city','human_approval'}:assert human_approved and status=='A','Necessary human QA is pending'
 return True
def preflight(prompt):
 for p in [OUT,DATA,TEMP,RAW]:p.mkdir(parents=True,exist_ok=True)
 if (OUT/'workspace_preflight.json').exists():return read('workspace_preflight.json')
 check_pins();records=[]
 for base,dirs,files in os.walk(ROOT):
  relbase=Path(base).relative_to(ROOT)
  dirs[:]=[d for d in dirs if d not in ['.git','.venv','__pycache__','.claude'] and not (relbase/d).as_posix().startswith('data/temp') and not own(relbase/d)]
  for f in sorted(files):
   rel=relbase/f
   if own(rel):continue
   p=ROOT/rel
   records.append(dict(path=rel.as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
 save('protected_artifact_registry.json',dict(files=records,sole_authorized_exception='PROJECT.md: first current-focus/constraints rows and scoped append',historical_expected_pins=PINS))
 (TEMP/'PROJECT_before.md').write_bytes((ROOT/'PROJECT.md').read_bytes())
 (OUT/'unit62b_request.txt').write_bytes(Path(prompt).read_bytes())
 v=dict(git=gitstate(),protected_files=len(records),disk_usage=shutil.disk_usage(ROOT)._asdict(),original_environment_fingerprint=env_fingerprint(),original_venv_modification_authorized=False,kernel='dssi-urban-crash',date='2026-12-02')
 save('workspace_preflight.json',v)
 for unit in ['unit62','unit62a']:save(unit+'_final_student_review.json',dict(student_approved=True,source='Explicit Unit6.2B attached request',request_sha256=sha(prompt),professor_team_approval_unconfirmed=True,historical_pending_artifacts_preserved=True))
 save('unit62b_student_authorization.json',dict(unit62b_execution_authorized=True,historical_pbf_download_authorized=True,specified_url=URL,max_source_bytes=400_000_000,isolated_topology_tools_authorized=True,original_environment_modification_authorized=False,unit62_final_student_approval=True,unit62a_final_student_approval=True,official_research_progress=.74,option='A + limited B',formal_feature_adoption=False,new_accident_outcome_associations=0,real_accident_outcome_model_fits=0,chapter6_model_budget=171,traffic_volume_study_authorized=False,vkt_study_authorized=False,unit62c_execution_authorized=False,unit63_execution_authorized=False,unit64_execution_authorized=False,unit65_execution_authorized=False,git_write_authorized=False,new_finding_approved=False,request_sha256=sha(prompt)))
 save('unit62b_research_protocol.json',dict(version='1.0',frozen_before_pbf_processing=True,source_url=URL,source_cap_bytes=400_000_000,max_transfer_attempts=2,existing_verified_source_reuse=True,region='Original fixed456 polygons total_bounds +2000m bbox, complete ways/references, no village clipping before graph',road_classes=['motorway','motorway_link','trunk','trunk_link','primary','primary_link','secondary','secondary_link','tertiary','tertiary_link','unclassified','residential','living_street','service','busway'],major_classes=['motorway','motorway_link','trunk','trunk_link','primary','primary_link'],pilot='Exact original24 IDs, unaltered',branch='Unique undirected adjacent node pair; exact duplicate pair collapsed, distinct parallel node chains retained and diagnosed',grade='Shared node required; conflicting nondefault layer/bridge/tunnel signatures uncertain except explicitly continuous bridge-end transition; no node geometry crossing is not connectivity',access='Keep original eligible classes; explicitly motor_vehicle/vehicle/access=no or private separately flagged uncertain, not silently removed',S1='Non-ramp non-roundabout, >=3 physical branches with no unresolved reference or grade/access conflict; OSM candidate not ground truth',S2='D10/D20 only; distance alone insufficient. Block real consolidation absent independently verified same-entity evidence; no proximity-only merges',simplification='Trace degree2 chains, retain ends, junctions and tag/class changes; full edge lineage, loops retained',length_compatibility='Separate inclusive/effective union; same city shared boundary subtraction as original. Relative >1% and absolute >10m flagged; not automatic error, unexplained systematic mismatch blocks fullcity',geometry_comparison='Exact source points within0.10m representation match only; no accuracy/recall',QA='Original12 unchanged; up to12 new deterministic issue-based locations >=300m where available, no outcome selection',boundary='VB-S1 unique interior; VB-S2 exact covers k boundary neighbors weight1/k; overlaps/holes separately unresolved; no repairs',fullcity='StatusB if necessary student QA pending, do not create456 NA shell',environment_pairs_cap=21,proposed_designs=['EXT-I1','EXT-I2','EXT-I3','EXT-I4'],no_outcome_reads=True,new_outcome_models=0,formal_adoption=False))
 checkpoint(2,'Preflight and student approvals',['Historical pins and Git checked','Unit6.2 and6.2A accepted, progress74%','Protocol frozen'],['Bounded historical PBF acquisition']);return v
if __name__=='__main__':
 import sys
 print(json.dumps(preflight(sys.argv[1]),ensure_ascii=False,default=str)[:600])
