"""Unit6.2A isolated feasibility controls; never load accident outcomes."""
from pathlib import Path
import hashlib, json, subprocess, datetime

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility'
DATA=ROOT/'data/processed/unit62a_road_candidate_pilot'
TEMP=ROOT/'data/temp/unit62a'
PINS={
 'data/processed/association/taipei_association_pooled.csv':'83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17',
 'data/processed/association/taipei_association_annual.csv':'8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a',
 'finding/assets/taipei_correlation_exploratory_association/chapter6_association_protocol_approved_v1_0.json':'0590f9630e8216cdaf31c3bbb4ee991fb4a7d3dfe9177f92eac1f1df0ef30abf',
 'finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json':'4ee7cda79ee199b2759c5cbd07c1a1ff770c2f78ee0d3c3c4a80e2d820d83ad5',
 'data/raw/taiwan-250101-free.shp.zip':'ad19e79129efc0a447db5fe5d684e732199a900251f04f2aacef821cfa9ff1ab',
 'data/processed/taipei_village_base.csv':'db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209',
 'data/raw/G97_A_CAVLGE_P.shp':'f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc'}
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def save(name,value):
 OUT.mkdir(parents=True,exist_ok=True)
 (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x)),encoding='utf8')
def read(name):return json.loads((OUT/name).read_text(encoding='utf8'))
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf8').strip()
def gitstate():return {'branch':git('branch','--show-current'),'HEAD':git('rev-parse','HEAD'),'cached_origin_main':git('rev-parse','refs/remotes/origin/main'),'status':git('status','--porcelain=v1'),'staged':git('diff','--cached','--name-only'),'remote_live_verified':False,'git_writes':0}
def verify_pins():
 for p,h in PINS.items():assert sha(ROOT/p)==h,('INPUT PIN MISMATCH',p)
def own(p):
 s=p.relative_to(ROOT).as_posix()
 return ('unit62a' in p.name or 'taipei_road_network_traffic_exposure_feasibility' in s or s.startswith('data/processed/unit62a_'))
def preflight(prompt):
 OUT.mkdir(parents=True,exist_ok=True);TEMP.mkdir(parents=True,exist_ok=True);DATA.mkdir(parents=True,exist_ok=True)
 verify_pins()
 registry=OUT/'protected_artifact_registry.json'
 if registry.exists():return read('workspace_preflight.json')
 records=[]
 for p in sorted(ROOT.rglob('*')):
  rel=p.relative_to(ROOT)
  if any(x in rel.parts for x in ['.git','.venv','__pycache__']) or rel.as_posix().startswith('data/temp/') or own(p):continue
  if p.is_file():records.append({'path':rel.as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
 save('protected_artifact_registry.json',{'files':records,'sole_authorized_exception':'PROJECT.md; preserve prefix except current-task/constraints two rows and append scoped entry','expected_pins':PINS,'baseline_git':gitstate()})
 (TEMP/'PROJECT_before.md').write_bytes((ROOT/'PROJECT.md').read_bytes())
 (OUT/'unit62a_request.txt').write_bytes(Path(prompt).read_bytes())
 save('unit62a_student_authorization.json',{'unit62a_execution_authorized':True,'intersection_candidate_features_authorized':True,'intersection_formal_feature_adoption_authorized':False,'traffic_data_source_investigation_authorized':True,'bulk_external_data_download_authorized':False,'traffic_data_application_authorized':False,'new_package_installation_authorized':False,'new_substantive_variables_added_to_formal_registry':0,'new_accident_outcome_association_analysis':0,'real_accident_outcome_model_fits':0,'primary_hypotheses_modified':False,'chapter6_model_budget_modified':False,'model_budget':171,'unit62b_execution_authorized':False,'unit63_execution_authorized':False,'unit64_execution_authorized':False,'unit65_execution_authorized':False,'new_research_finding_approved':False,'git_write_authorized':False,'unit62_final_student_approval':False,'human_review_required':True,'request_sha256':sha(prompt)})
 value={'git':gitstate(),'protected_files':len(records),'input_pins_verified':True,'date':'2026-12-01','scope':'24-village maximum geometry-only pilot if Level B; full-city only Level A; no accident outcome reads','kernel':'dssi-urban-crash','no_security_or_environment_changes':True}
 save('workspace_preflight.json',value);checkpoint(1,'Preflight',[],['Original road data audit']);return value
def protected_check():
 bad=[]
 for x in read('protected_artifact_registry.json')['files']:
  if x['path']=='PROJECT.md':continue
  p=ROOT/x['path']
  if not p.is_file() or sha(p)!=x['sha256']:bad.append(x['path'])
 assert not bad,('PROTECTED FILE CHANGED',bad)
 verify_pins();return len(read('protected_artifact_registry.json')['files'])
def checkpoint(number,label,done,pending,**extra):
 records=[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in sorted(OUT.iterdir()) if p.is_file() and not p.name.startswith('checkpoint_') and p.name not in ['unit62a_checkpoint.json','protected_artifact_registry.json','delivery_manifest.json']]
 value={'stage':number,'label':label,'status':'completed_pending_student_review' if number==14 else 'in_progress','completed':done,'remaining':pending,'input_sha256':PINS,'output_sha256':records,'original_road_data_protected':True,'candidate_fullcity_rows':0,'real_accident_outcome_model_fits':0,'new_accident_outcome_associations':0,'next_authorized_task':pending[0] if pending else 'STOP; human review; no Unit6.2B/6.3–6.5','updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),**extra}
 save(f'checkpoint_{number:02d}_{label.lower().replace(" ","_")}.json',value);save('unit62a_checkpoint.json',value)
def gate(action,*,authorized=True,level='B',outcome=False,grade_crossing=False):
 assert authorized,'Missing Unit6.2A authorization'
 forbidden={'formal_data_write','formal_variable_change','bulk_download','package_install','private_api','hypothesis_change','outcome_association','outcome_fit','model_budget_change','finding_approve','unit63','git_write','outcome_parameter_selection'}
 assert action not in forbidden and not outcome,'Outside authorized feasibility scope'
 assert not grade_crossing,'Geometric crossing is not at-grade connectivity'
 if action=='full_city':assert level=='A','Full-city construction requires Level A'
 return True
