"""Post-QA-approval continuation: preserve both completed prior deliveries."""
import json,datetime,sys
from pathlib import Path
import unit62b_continuation_control as prior
ROOT=prior.ROOT;PARENT=prior.OUT;OUT=PARENT/'full_city';DATA=ROOT/'data/processed/unit62b_intersection_candidates';TEMP=ROOT/'data/temp/unit62b_full_city'
sha=prior.sha
CLASSES={'J':'ordinary_topological_junction','U':'uncertain','R':'ramp_network_junction','Q':'roundabout_entry_node'}
CORE=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
EXTRA=['observed_signal_location_density','crosswalk_area_ratio']
SPECS=['INT-S1-J-VB1','INT-S1-J-VB2','INT-S1-JU-VB1','INT-S1-JU-VB2']
def save(name,value):
 OUT.mkdir(parents=True,exist_ok=True);(OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x)),encoding='utf8')
def read(name):return json.loads((OUT/name).read_text(encoding='utf8'))
def csv(name,df,processed=False):df.to_csv((DATA if processed else OUT)/name,index=False,encoding='utf8')
def guard(action):
 assert action in {'candidate_construction','environment21','EXT-I1-I4','documentation','verification'},action
 assert read('unit62b_supplemental_student_acceptance.json')['supplemental_qa_student_approval']
 assert read('unit62b_full_city_construction_gate_v3.json')['status']=='A'
def checkpoint(stage,done,pending,**kw):
 current=read('unit62b_city_checkpoint.json') if (OUT/'unit62b_city_checkpoint.json').exists() else None
 previous=current['stage'] if current else 'continuation C16 / StatusB'
 if previous==stage:previous=current['previous_checkpoint']
 d=dict(stage=stage,previous_checkpoint=previous,updated_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),completed=done,remaining=pending,next_legal_action=pending[0] if pending else 'STOP; final technical review / feature adoption / supplementary models / Unit6.3 separate decision',supplemental_qa_student_approval=True,accepted_original_QA=16,accepted_supplemental_QA=8,formal_feature_adoption=False,official_research_progress=.74,chapter6_model_budget=171,accident_outcome_correlations=0,accident_outcome_fits=0,git_writes=0,**kw)
 d['fixed_inputs']=read('workspace_preflight_city.json')['fixed_inputs']
 d['completed_output_sha256']={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(OUT.iterdir()) if p.is_file() and not p.name.startswith('checkpoint_') and p.name not in ['unit62b_city_checkpoint.json','delivery_manifest_city.json','unit62b_city_completion_report.md','delivery_seal_city.json']}
 d['processed_output_sha256']={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(DATA.iterdir()) if p.is_file()}
 save('checkpoint_'+stage+'.json',d);save('unit62b_city_checkpoint.json',d)
def preflight():
 for p in [OUT,DATA,TEMP]:p.mkdir(parents=True,exist_ok=True)
 if (OUT/'workspace_preflight_city.json').exists():return
 verified=[]
 for r in prior.read('delivery_manifest_continuation.json')['files']:
  p=ROOT/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],r['path'];verified.append(r)
 for name in ['report_sha256','asset_report_sha256']:
  p=ROOT/'report/taipei-historical-osm-topology-intersection-continuation-completion.md' if name=='report_sha256' else PARENT/'unit62b_continuation_completion_report.md';assert sha(p)==prior.read('delivery_seal_verification.json')[name];verified.append(dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
 (TEMP/'PROJECT_before_city.md').write_bytes((ROOT/'PROJECT.md').read_bytes())
 save('protected_continuation_delivery.json',dict(files=verified,PROJECT_only_exception=True,manifest_sha256=sha(PARENT/'delivery_manifest_continuation.json')))
 save('workspace_preflight_city.json',dict(date='2026-12-02',previous_manifest_verified=len(verified)-2,previous_manifest_sha256=sha(PARENT/'delivery_manifest_continuation.json'),phase1_manifest_sha256=sha(prior.BASE/'delivery_manifest.json'),git=prior.gitstate(),fixed_inputs=prior.read('workspace_preflight_continuation.json')['fixed_inputs'],environment_fingerprint=prior.prior.env_fingerprint(),previous_STATUS_B_preserved=True))
 save('unit62b_supplemental_student_acceptance.json',dict(source='Actual user reply to request_user_input_async, current conversation',exact_reply='接受 8 案結果及限制，續判全市建置資格',supplemental_qa_student_approval=True,accepted_case_ids=prior.PENDING,accepted_scope='Limited map-based / methodological results and explicit limits: three centers distinct; four rare real types unobserved; NEW11 unique interior. Not physical ground truth.',review_package_sha256=sha(PARENT/'supplemental_qa_student_review.md'),evidence_sha256=sha(PARENT/'unit62b_supplemental_qa_evidence.json'),independent_physical_ground_truth=False,feature_adoption_approved=False,unit63_approved=False))
 gate=prior.read('unit62b_full_city_construction_gate_v2.json');gate.update(version='3.0',status='A',label='Full-city candidate construction authorized',supplemental_qa_student_approval=True,necessary_human_approval_missing=False,pending_supplemental_cases=[],source='Actual new8 acceptance, following original Task17 conditional authorization',full_city_constructed=False,formal_feature_adoption=False,next_legal_action='Reuse frozen node and road-length caches; construct only four fixed candidate specifications')
 for r in gate['requirements']:
  if r['requirement']=='new_supplemental_human_acceptance':r.update(status='Approved with explicit limits',evidence='Exact current reply in unit62b_supplemental_student_acceptance.json',blocking=False)
 gate['area_highway_only_applicability']='No eligible fixed-region area=yes/area:highway objects observed; original rule unchanged; user accepted disclosed lack of real validation. No general claim beyond frozen cache, no Not-applicable waiver of unseen types.'
 save('unit62b_full_city_construction_gate_v3.json',gate);checkpoint('C09A',['Actual new8 acceptance registered; both prior deliveries verified','GateA within frozen snapshot; no new method/parameter/source'],['Build bounded456-village candidates from saved cache'])
def protected_check():
 prior.protected_check()
 for r in read('protected_continuation_delivery.json')['files']:
  p=TEMP/'PROJECT_before_city.md' if r['path']=='PROJECT.md' else ROOT/r['path'];assert sha(p)==r['sha256'],r['path']
 assert sha(PARENT/'delivery_manifest_continuation.json')==read('workspace_preflight_city.json')['previous_manifest_sha256']
 assert prior.prior.env_fingerprint()==read('workspace_preflight_city.json')['environment_fingerprint']
 return True
if __name__=='__main__':preflight();print('Prior72 outputs verified; actual8 acceptance registered; GateA')
