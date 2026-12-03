"""Continuation controls: immutable phase1, explicit16 approvals, pending8 gate."""
from pathlib import Path
import sys,os,json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'finding'))
import unit62b_control as prior
BASE=prior.OUT;OUT=BASE/'continuation';TEMP=ROOT/'data/temp/unit62b_continuation';DATA=ROOT/'data/processed/unit62b_continuation_qa'
PENDING=['OLD-01','OLD-03','OLD-04','OLD-08','OLD-10','NEW-09','NEW-11','NEW-12']
ACCEPTED={'OLD-02':'uncertain','OLD-05':'ordinary_topological_junction','OLD-06':'ordinary_topological_junction','OLD-07':'ordinary_topological_junction','OLD-09':'ordinary_topological_junction','OLD-11':'ordinary_topological_junction','OLD-12':'ordinary_topological_junction','NEW-01':'ordinary_topological_junction','NEW-02':'ordinary_topological_junction','NEW-03':'ordinary_topological_junction','NEW-04':'roundabout_entry_node','NEW-05':'uncertain','NEW-06':'uncertain','NEW-07':'uncertain','NEW-08':'uncertain','NEW-10':'ordinary_topological_junction'}
sha=prior.sha
def save(name,value):
 OUT.mkdir(parents=True,exist_ok=True);(OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=lambda v:v.item() if hasattr(v,'item') else str(v)),encoding='utf8')
def read(name):return json.loads((OUT/name).read_text(encoding='utf8'))
def old(name):return json.loads((BASE/name).read_text(encoding='utf8'))
def gitstate():return prior.gitstate()
def own(rel):
 path=rel.as_posix()
 return 'unit62b_continuation' in rel.name or 'historical_osm_topology_intersection_continuation' in rel.name or path.startswith('finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/') or path.startswith('data/processed/unit62b_continuation_qa/')
def verify_old_manifest():
 m=old('delivery_manifest.json');bad=[]
 for r in m['files']:
  p=ROOT/r['path']
  if r['path']=='PROJECT.md' and (TEMP/'PROJECT_before.md').exists():p=TEMP/'PROJECT_before.md'
  if not p.is_file() or p.stat().st_size!=r['bytes'] or sha(p)!=r['sha256']:bad.append(r['path'])
 assert not bad,bad
 return dict(files_verified=len(m['files']),mismatches=bad,manifest_sha256=sha(BASE/'delivery_manifest.json'),original_checkpoint=old('unit62b_checkpoint.json')['status'],PROJECT_authorized_exception='Historical manifest PROJECT verified against unchanged starting bytes; current scoped update verified separately')
def checkpoint(stage,done,pending,**kw):
 value=dict(stage=stage,previous_phase1_checkpoint=17,previous_phase1_checkpoint_sha256=sha(BASE/'unit62b_checkpoint.json'),updated_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),completed=done,remaining=pending,next_legal_action=pending[0] if pending else 'STOP; student decision on8 supplemental QA',phase1_student_approved=True,accepted_original_qa_cases=16,supplemental_qa_student_approval=False,full_city_constructed=False,formal_feature_adoption=False,chapter6_model_budget=171,official_research_progress=.74,accident_outcome_associations=0,accident_outcome_fits=0,git_writes=0,**kw)
 if (OUT/'workspace_preflight_continuation.json').exists():value['historical_fixed_inputs']=read('workspace_preflight_continuation.json')['fixed_inputs']
 value['completed_output_sha256']=[dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p)) for p in sorted(OUT.iterdir()) if p.is_file() and not p.name.startswith('checkpoint_') and p.name not in ['unit62b_continuation_checkpoint.json','delivery_manifest_continuation.json','unit62b_continuation_completion_report.md','delivery_seal_verification.json']]
 save(f'checkpoint_{stage}.json',value);save('unit62b_continuation_checkpoint.json',value)
def guard(action,*,student_approved=False,stage_gate='B',case=None,ground_truth=False):
 assert not ground_truth,'Limited map QA does not certify independent ground truth'
 assert action not in {'download','install','original_environment','repeat_accepted_work','INT-S2','outcome_correlation','outcome_fit','formal_registry','formal_data','budget_change','hypothesis_change','unit62c','unit63','unit64','unit65','traffic','VKT','git_write','fallback_as_target'},action
 if action=='mark_student_approved' and case in PENDING:assert student_approved,'No new supplemental student approval'
 if action in {'fullcity','environment21','EXT-I1-I4'}:assert student_approved and stage_gate=='A','Task17 new8 results require actual student review'
 return True
def preflight(prompt):
 for folder in [OUT,TEMP,DATA]:folder.mkdir(parents=True,exist_ok=True)
 if (OUT/'workspace_preflight_continuation.json').exists():return read('workspace_preflight_continuation.json')
 manifest=verify_old_manifest();assert manifest['manifest_sha256']=='8143c5420f75d82aa0ec859b52a36f91cf756ae1435ad9feb88f04d4fa551fd3'
 records=[]
 for base,dirs,files in os.walk(ROOT):
  relbase=Path(base).relative_to(ROOT)
  dirs[:]=[d for d in dirs if d not in ['.git','.venv','__pycache__','.claude'] and not (relbase/d).as_posix().startswith('data/temp') and not own(relbase/d)]
  for name in sorted(files):
   rel=relbase/name
   if own(rel):continue
   p=ROOT/rel;records.append(dict(path=rel.as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
 save('protected_artifact_registry_continuation.json',dict(files=records,sole_authorized_exception='PROJECT.md: first current focus/constraints and append; all prior phase1 outputs immutable',original_manifest_sha256=manifest['manifest_sha256'],historical_expected_pins_preserved=prior.PINS))
 (TEMP/'PROJECT_before.md').write_bytes((ROOT/'PROJECT.md').read_bytes());(OUT/'unit62b_continuation_request.txt').write_bytes(Path(prompt).read_bytes())
 paths=['data/temp/unit62b/regional_junction_diagnostics.csv','data/temp/unit62b/regional_graph_node_diagnostics.csv','data/temp/unit62b/regional_ways.jsonl','data/temp/unit62b/regional_pbf_roads.gpkg','data/processed/unit62b_intersection_pilot/pilot_topological_junction_nodes.csv','data/processed/unit62b_intersection_pilot/road_length_compatibility.csv','data/processed/unit62b_intersection_pilot/pilot_intersection_features.csv']
 fixed={p:sha(ROOT/p) for p in paths};fixed.update(prior.PINS)
 assert fixed['data/temp/unit62b/regional_ways.jsonl']==old('pbf_parse_execution.json')['regional_ways_sha256']
 assert fixed['data/temp/unit62b/regional_pbf_roads.gpkg']==old('topology_processing_execution.json')['regional_roads_cache_sha256']
 value=dict(git=gitstate(),phase1_manifest_verification=manifest,protected_files=len(records),fixed_inputs=fixed,unmanifested_cache_pin_status='New observed cache fingerprints; do not replace historical expected. Original PBF extracted Way and GPKG caches match saved phase1 hashes; node cache pilot rows cross-checked separately.',original_environment_fingerprint=prior.env_fingerprint(),original_kernel='dssi-urban-crash',no_network_no_install_no_full_PBF_parse=True,date='2026-12-02')
 save('workspace_preflight_continuation.json',value)
 authorization=dict(phase1_student_approved=True,accepted_original_qa_cases=ACCEPTED,pending_supplemental_qa_cases=PENDING,review_scope='limited map-based and methodological QA; not independent physical junction truth',independent_ground_truth_verified=False,accepted_sixteen_not_reexamined=True,supplemental_student_approval=False,INT_S1_method_approved=True,INT_S2_D10='Deferred',INT_S2_D20='Deferred',primary_boundary='VB-S1',boundary_sensitivity='VB-S2',primary_definition='J',expanded_definition='J+U',conditional_fullcity_authorization='Only after actual necessary review of newly produced8 results; Task17 explicitly excludes prior acceptance',environment21_and_EXT_designs='Conditional on StatusA fullcity completion',formal_feature_adoption=False,formal_outcome_analysis_authorized=False,formal_outcome_fit_authorized=False,core_H6=6,primary_comparisons=11,primary_models=7,model_budget=171,official_progress=.74,unit63_authorized=False,unit62c_authorized=False,traffic_VKT_authorized=False,git_write_authorized=False,request_sha256=sha(prompt),teacher_team_acceptance='Not inferred')
 save('unit62b_continuation_student_authorization.json',authorization);save('unit62b_phase1_student_review.json',dict(approved_by_student=True,source='Explicit continuation attached request',manifest_sha256=manifest['manifest_sha256'],phase1_status_at_handoff=manifest['original_checkpoint'],chapter0_to5_U61_U62_U62A_student_acceptance='Explicitly confirmed in current request; history retained',professor_team_acceptance=False))
 checkpoint('C01',['Verified phase1 checkpoint17 and109 manifest files','Accepted legal new Git baseline; no writes'],['Register16 approvals and audit only8 pending cases']);checkpoint('C02',['Phase1 review and12 explicit decisions registered'],['Bounded8 supplemental QA']);return value
def protected_check():
 failures=[]
 for r in read('protected_artifact_registry_continuation.json')['files']:
  if r['path']=='PROJECT.md':continue
  p=ROOT/r['path']
  if not p.is_file() or sha(p)!=r['sha256']:failures.append(r['path'])
 assert not failures,failures
 assert prior.env_fingerprint()==read('workspace_preflight_continuation.json')['original_environment_fingerprint']
 for p,h in read('workspace_preflight_continuation.json')['fixed_inputs'].items():assert sha(ROOT/p)==h,p
 return len(read('protected_artifact_registry_continuation.json')['files'])
if __name__=='__main__':print(json.dumps(preflight(sys.argv[1]),ensure_ascii=False,default=str)[:500])
