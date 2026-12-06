"""Independent CP25 closeout verification and outer seal; no analysis producer.
Original source identities, sealed core, proposal snapshot and saved notebook
outputs are reread. No archive copy, Git write or research recomputation.
"""
from pathlib import Path
import json,hashlib,csv,subprocess,base64
from decimal import Decimal,InvalidOperation
from datetime import datetime

D=Path(__file__).resolve().parents[1];K=D.parents[2];R=K.parent
ROOTS=[K/'data/temp'/f'arterial_traffic_exposure_{x}' for x in [4,5,6]]
HEAD='0af02e5c164d46e58818705a32e98cdcd7134dda'

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def rows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,obj):
 with Path(p).open('x',encoding='utf-8',newline='\n') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
def now():return datetime.now().astimezone().isoformat()
def files(root):return [p for p in sorted(root.rglob('*')) if p.is_file() and 'runtime' not in p.relative_to(root).parts and '__pycache__' not in p.parts]
def git(*args):return subprocess.check_output(['git','--no-optional-locks',*args],cwd=R).decode('utf-8').strip()

def main():
 assert not (D/'output_manifest.json').exists()
 counts={};sealed=0
 for root in ROOTS:
  assert read(root/'independent_verification.json')['status']=='PASS'
  manifest=root/('research_core_manifest.json' if root==D else 'output_manifest.json')
  for r in read(manifest)['files']:
   p=root/r['relative_path'];assert p.is_relative_to(root)
   assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],p.relative_to(K)
   sealed+=1
  counts[root.name]=len(read(manifest)['files'])
 # Only candidate and review inventory bytes are inspected; no source data are reclassified.
 review=rows(D/'proposed_publication_review.csv');allow=rows(D/'proposed_git_archive_allowlist.csv')
 snap=read(D/'publication_proposal_snapshot.json')
 assert len(review)==snap['snapshot_rows'] and len(allow)==snap['candidate_files']
 assert sum(int(x['bytes']) for x in allow)==snap['candidate_bytes']
 targets=set();classes={'EXACT_COPY','PUBLIC_DERIVATIVE','GENERATED_SUPPORT','HOLD','EXCLUDE_WITH_REASON'}
 for r in review:
  assert r['classification'] in classes
  p=K/r['source_path'];assert any(p.is_relative_to(root) for root in ROOTS)
  assert p.stat().st_size==int(r['bytes'])
  if r['original_research_sha256']:assert sha(p)==r['original_research_sha256']
 for r in allow:
  assert r['classification'] in {'EXACT_COPY','PUBLIC_DERIVATIVE'}
  assert r['proposed_target_path'] and r['proposed_target_path'] not in targets
  targets.add(r['proposed_target_path'])
  assert r['privacy_and_rights_status']=='PENDING_STUDENT_REVIEW'
  assert json.loads(r['heuristic_flags'])==[]
  assert not r['actual_archive_copy_sha256'] and not r['expected_git_blob_oid']
  assert not (K/r['proposed_target_path']).exists(),'No formal copy authorized'
  assert 'runtime' not in Path(r['source_path']).parts
  columns=set(json.loads(r['columns']))
  assert not columns&{'event_key','record_id','point_easting_3826_m','point_northing_3826_m','longitude','latitude','event_date','event_datetime'}
 hold=rows(D/'publication_hold_registry.csv');assert len(hold)==snap['HOLD_files']
 assert {x['source_path'] for x in hold}=={x['source_path'] for x in review if x['classification']=='HOLD'}
 assert any(x['relative_path']=='evidence/spatial_candidate_completeness/accident_road_candidate_registry.complete.csv' for x in hold)
 assert any(x['relative_path']=='micro_accident_event_registry.csv' for x in hold)
 # Existing review projections retain all original rows in order and explicit fields.
 projection_checks=[]
 for rule in read(D/'review_table_projection_registry.json')['projections']:
  source=D/rule['source'];out=D/rule['output'];assert sha(source)==rule['source_SHA256']
  a=rows(source);b=rows(out);cols=rule['columns'];assert len(a)==len(b)
  assert list(b[0])==cols
  representation_differences=0;maximum_difference=Decimal(0)
  for x,y in zip(a,b):
   for col in cols:
    if x[col]==y[col]:continue
    try:
     delta=abs(Decimal(x[col])-Decimal(y[col]));assert delta<=Decimal('1e-9')
    except InvalidOperation:raise AssertionError(('Non-projection cell difference',col))
    representation_differences+=1;maximum_difference=max(maximum_difference,delta)
  projection_checks.append(dict(source=rule['source'],output=rule['output'],rows=len(a),columns=len(cols),
   all_rows_order_preserved=True,non_numeric_difference_count=0,
   numeric_serialization_difference_cells=representation_differences,max_numeric_difference=str(maximum_difference)))
  assert representation_differences==0,'Current public projection must preserve every saved cell verbatim'
 # Review execution and PNG bytes already saved, never rerun the kernels here.
 notebooks=[]
 for root in ROOTS:
  n=root/f'ATER{root.name.rsplit("_",1)[-1]}_Review.ipynb';nb=read(n)
  code=[x for x in nb['cells'] if x['cell_type']=='code']
  assert all(x.get('execution_count') is not None for x in code)
  assert not any(o['output_type']=='error' for x in code for o in x.get('outputs',[]))
  png=[hashlib.sha256(base64.b64decode(''.join(o['data']['image/png']))).hexdigest() for x in code for o in x.get('outputs',[]) if 'image/png' in o.get('data',{})]
  registry=rows(root/'figure_registry.csv');image_hashes={sha(root/x['figure']) for x in registry}
  assert set(png)==image_hashes
  assert all(x['exact_event_points']=='False' for x in registry)
  for x in code:
   for o in x.get('outputs',[]):
    text=''.join(o.get('text',[]))+''.join(o.get('data',{}).get('text/plain',[]))+''.join(o.get('data',{}).get('text/html',[]))
    assert not any(t in text for t in ['point_easting_3826_m','point_northing_3826_m','event_key','record_id'])
  notebooks.append(dict(stage=root.name,code_cells=len(code),embedded_PNGs=len(png),all_final_image_bytes_match=True))
 # Exact source pins and protections, not a fresh inventory of historical stages.
 pins=0
 for root in ROOTS:
  for r in read(root/'source_input_pins.json')['files']:
   assert sha(K/r['path'])==r['sha256'],r['path'];pins+=1
 for r in read(D/'evidence/figure_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 base=read(ROOTS[0]/'protection_baseline.json')
 for path,h in base['expected_files'].items():assert sha(R/path)==h,path
 for path,h in base['Git_metadata'].items():assert sha(R/'.git'/path)==h,path
 assert git('rev-parse','HEAD')==HEAD and git('branch','--show-current')=='main'
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only') and not git('ls-files','--unmerged')
 assert not git('status','--porcelain=v1')
 assert read(D/'evidence/spatial_candidate_completeness/verification.json')['changed_exclusive_classes']==0
 report=(D/'ATER_6_Completion_Report.md').read_text('utf-8')
 assert all(f'## Table {n} ' in report for n in range(1,14))
 for term in ['PRIMARY_DISTANCE_UNRESOLVED','8339','755','Mixed Evidence','不是控制組','87%','P21 STOP','76天','COUNTER_PATTERN','Unknown']:
  assert term in report,term
 assert len(rows(D/'research_question_answer_registry.csv'))==20
 assert len(rows(D/'integrated_research_evidence_registry.csv'))==10
 result=dict(status='PASS',created=now(),scope='Independent closeout only; no producer, kernel, fitting, source parsing or spatial rematching',
  core_sealed_members_verified=counts,total_core_members_verified=sealed,source_pin_references_verified=pins,
  original_protected_identities_verified=len(base['expected_files']),Git_metadata_unchanged=len(base['Git_metadata']),
  proposal_snapshot_files=len(review),proposal_candidate_files=len(allow),proposal_candidate_bytes=snap['candidate_bytes'],
  HOLD_files=len(hold),new_formal_archive_copies=0,new_subset_or_git_blob_claims=0,
  review_projections=projection_checks,notebooks=notebooks,Completion_required_tables=13,explicit_answers=20,
  spatial_candidate_rows=8339,late_completeness_supplement=3,exclusive_classifications_changed=0,
  primary_distance='PRIMARY_DISTANCE_UNRESOLVED',reliable_road_attribution=False,
  tracked_diff=[],staged_diff=[],conflicts=0,HEAD=HEAD,branch='main',Git_writes=False,
  publication_permission='PENDING_STUDENT_PRIVACY_AND_RIGHTS_REVIEW',research_acceptance='PENDING_HUMAN_REVIEW',progress=87,P21='STOP')
 verification=D/'evidence/final_closeout_verification.json';write(verification,result)
 # CP25 binds completed support. Future outer seal adds no data or altered core.
 names=['ATER_6_Completion_Report.md','FINAL_DELIVERY_STATUS.md','proposed_git_archive_allowlist.csv',
  'proposed_publication_review.csv','proposed_archive_source_mapping.csv','reproduction_dependency_registry.csv',
  'proposed_public_derivative_registry.csv','publication_hold_registry.csv','publication_proposal_snapshot.json',
  'publication_closeout_addendum.csv','git_manual_execution_guide.md','evidence/final_closeout_verification.json']
 write(D/'evidence/CP25.json',dict(checkpoint='CP25',created=now(),status='PASS',
  Protocols={p.name:sha(p) for p in D.glob('*Protocol.json')},source_pins_sha256=sha(D/'source_input_pins.json'),
  input_core_manifest_sha256=sha(D/'research_core_manifest.json'),
  outputs=[dict(path=n,sha256=sha(D/n),bytes=(D/n).stat().st_size) for n in names],
  next_step='STOP; ChatGPT/student research review, then separately authorized incremental archival; all Git writes by student',
  limits=['Conditional exploratory spatial results; datum/precision uncertified','No reliable road/direction/exposure qualification','Proposal only; no publication permission'],progress=87,P21='STOP'))
 members=[dict(relative_path=p.relative_to(D).as_posix(),sha256=sha(p),bytes=p.stat().st_size) for p in files(D)]
 write(D/'output_manifest.json',dict(stage='ATER-6 final outer seal including CP25',created=now(),
  status='TECHNICALLY_VALID_WITH_RESEARCH_LIMITATIONS',files=members,self_excluded=True,
  research_core_manifest_sha256=sha(D/'research_core_manifest.json'),
  independent_verification_sha256=sha(D/'independent_verification.json'),
  final_closeout_verification_sha256=sha(verification),Git_writes=False,progress=87,P21='STOP'))
 for r in read(D/'output_manifest.json')['files']:assert sha(D/r['relative_path'])==r['sha256']
 assert {p.relative_to(D).as_posix() for p in files(D)}=={r['relative_path'] for r in members}|{'output_manifest.json'}
 print(json.dumps(dict(status='PASS',stage6_sealed_members=len(members),stage6_member_bytes=sum(r['bytes'] for r in members),
  outer_manifest_sha256=sha(D/'output_manifest.json'),proposal_candidate_files=len(allow),HOLD=len(hold),
  core_verified=sealed,progress=87,P21='STOP',Git_writes=False),ensure_ascii=False))

if __name__=='__main__':main()
