"""Final artifact readback, proposed publication list and new-task-only seal."""
from common import *
import ast,subprocess,base64
from urllib.parse import unquote
def main():
 assert not (O/'output_manifest.json').exists() and not (O/'independent_verification.json').exists()
 core=load(O/'evidence/core_independent_verification.json');assert core['status']=='PASS';scope=load(O/'evidence/final_node_conditional_city_scope_review.json');assert not scope['relevant_Node_conditional_flags'] and scope['max_outside_city_m']<1e-6
 freeze=load(O/'freeze_checkpoint.json');assert sha(O/'ATER_3_1C_Reinforcement_Protocol.json')==freeze['Protocol_sha256'] and sha(O/'frozen_reinforcement_selection.csv')==freeze['selection_sha256']
 nb=load(O/'ATER3_1C_Review.ipynb');cells=[c for c in nb['cells'] if c['cell_type']=='code'];images=[]
 for c in cells:
  assert c.get('execution_count') is not None
  for z in c.get('outputs',[]):
   assert z['output_type']!='error'
   if 'image/png' in z.get('data',{}):images.append(base64.b64decode(z['data']['image/png']))
 figures=rows(O/'figure_registry.csv');permitted={(O/r['figure']).read_bytes() for r in figures};assert len(images)==4 and len(figures)==9 and all(b in permitted for b in images)
 from PIL import Image
 for r in figures:
  assert 'OpenStreetMap' in r['attribution'] and 'ODbL' in r['attribution']
  with Image.open(O/r['figure']) as im:im.verify()
 protected=load(O/'protection_baseline.json')
 for p,h in protected['files'].items():assert sha(R/p)==h
 for p,h in protected['Git_metadata'].items():assert sha(R/'.git'/p)==h
 def git(*a):return subprocess.check_output(['git','--no-optional-locks',*a],cwd=R)
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main' and not git('status','--porcelain=v1','--untracked-files=normal')
 for p in (O/'code').glob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
 log('closeout','Final independent Node review checked219 used original Nodes:0 relevant conditional flags; new retained cores have0 outside-fixed-city length without snap/grid. Saved-results notebook executed in unchanged existing DSSI local kernel after automatic approval based on previously observed sandbox secure-connection WinError5; no security bypass/config/ACL or raw-data reads in notebook. Eligibility summary writer consolidated for fresh replay; all source evidence and frozen Protocol/selection unchanged.')
 save('independent_verification.json',{'created':now(),'status':'PASS','core_evidence':'evidence/core_independent_verification.json','core_sha256':sha(O/'evidence/core_independent_verification.json'),'checks':core['checks'],'final_original_Node_checks':scope['new_unique_original_nodes_checked'],'relevant_Node_conditional_flags':0,'new_accepted_outside_fixed_city_m':scope['max_outside_city_m'],'saved_Notebook_executed_cells':len(cells),'embedded_reviewed_attributed_PNGs':4,'final_figures':9,'Notebook_scope':'Only new saved CSV/image readback, no raw/GIS/research/network execution','Protocol_selection_unchanged':True,'Git_HEAD':HEAD,'branch':'main','tracked_diff_empty':True,'staged_diff_empty':True,'Git_metadata_unchanged':True,'old_results_unchanged':True,'formal_archive_copies_created':False,'new_downloads_Outcome_models_MC_Bootstrap':False,'final_case_selection':False,'progress':87,'P21':'STOP','limits':'Technical finite checks only; not official position/counting-line truth, all legal movements, unique trips, representativeness, statistical independence, annual exposure or student acceptance'})
 with (O/'ATER_3_1C_Completion_Report.md').open('a',encoding='utf-8',newline='\n') as f:f.write('\n最終追加核對：219個新使用原Node無相關條件式通行旗標，合格新核心在固定市界外長度0；全程不snap或改精度。Review Notebook以原DSSI乾淨kernel完成6個保存結果cell，4張嵌入PNG與9張最終圖中的原圖bytes相符。相同環境先前sandbox安全connection檔WinError5已確認，本輪經自動審查核准使用原本機kernel，沒有停用安全檢查或修改ACL／設定。最終independent_verification為PASS。新code/final_scope_review.py在closeout.py前執行；它只核對原Node條件與市界殘留。Git仍main／68f7309，tracked／staged diff空；僅提出proposed_git_archive_allowlist.csv及incremental_publication_review.csv，尚未建立正式副本或提交。\n')
 # Publication proposal only: no copies to finding/, no new subset pretending to be accepted.
 names={'ATER_3_1C_Completion_Report.md','README.md','ATER_3_1C_Reinforcement_Protocol.json','station_year_review_ledger.json','source_input_pins.json','targeted_metadata_screen.csv','frozen_reinforcement_selection.csv','reinforcement_segment_registry.csv','reinforcement_failure_registry.csv','reinforcement_proxy_qualification.csv','updated_cumulative_segment_registry.csv','updated_village_eligibility_456.csv','original_104_preservation_registry.csv','new_candidate_village_registry.csv','reinforcement_before_after_comparison.csv','district_coverage_before_after.csv','environmental_support_before_after.csv','quantile_coverage_before_after.csv','updated_q6_comparable_peer_registry.csv','updated_q6_unique_village_pairs.csv','updated_q6_versioned_lineage.csv','updated_q6_environment_similarity.csv','unresolved_issue_registry.csv','eligibility_types_before_after.csv','batch_reinforcement_results.csv','D_exact_scope_stop_audit.csv','native_source_semantic_caveats.csv','reviewed_native_sources.csv','source_direction_review.csv','batch_topology_gates.csv','updated_village_geometry_coverage.csv','environment_zero_missing_coverage.csv','updated_village_aggregation_conflict_registry.csv','output_schema_registry.json','ATER3_1C_Review.ipynb','independent_verification.json','processing_attempt_log.json','figure_registry.csv','freeze_checkpoint.json','git_preflight.json','student_authorization_ATER3_1C.txt',
 'evidence/helper_provenance.json','evidence/preliminary_conditional_review_history.json','evidence/source_validation_complete.json','evidence/core_independent_verification.json','evidence/final_node_conditional_city_scope_review.json','evidence/unresolved_source_exclusion_registry.json','evidence/evaluation_complete.json','evidence/integration_complete.json','evidence/scope_consistency_complete.json','evidence/qualification_complete.json','evidence/notebook_execution.json','evidence/visual_review.json','evidence/pbf/complete.json'}
 names|={p.relative_to(O).as_posix() for p in (O/'code').glob('*.py')};names|={r['figure'] for r in figures};names|={'evidence/source_metadata_'+b+'.json' for b in 'ABCD'}
 allow=[];review=[]
 for name in sorted(names):
  p=O/name;assert p.is_file();risk={}
  if p.suffix.lower() in ['.py','.md','.json','.csv','.txt','.ipynb']:
   text=p.read_text(encoding='utf-8-sig')
   patterns={'private_key':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----','token':r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})','private_user_absolute_path':r'[A-Za-z]:[\\/]Users[\\/]','credential_literal':r'''(?i)(?:api_key|access_token|secret_key|password)\s*[=:]\s*["'][A-Za-z0-9_-]{16,}'''}
   risk={k:len(re.findall(v,text)) for k,v in patterns.items() if re.search(v,text)}
  assert not risk,('Hold publication proposal risk',name,risk)
  assert p.stat().st_size<5*1024**2,'Do not automatically propose large files'
  classification='A' if p.suffix in ['.py','.md','.json','.txt'] and not name.startswith('evidence/source_metadata') else 'B'
  allow.append({'source_relative_path':name,'sha256':sha(p),'bytes':p.stat().st_size,'proposed_archive_path':'finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1c/'+name,'classification':classification,'publication_status':'PROPOSED_PENDING_STUDENT_AND_PUBLICATION_REVIEW','copy_created':False,'reason':'Necessary new finite study code/decisions/results/diagnostics; no raw photos/PBF/XLSX/complete grids; existing official exceptions and ODbL still apply'})
 for p in sorted(O.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(O).as_posix()
  if 'runtime' in p.relative_to(O).parts or '__pycache__' in p.relative_to(O).parts:continue
  selected=rel in names
  review.append({'source_relative_path':rel,'bytes':p.stat().st_size,'decision':'PROPOSED_REVIEW_REQUIRED_NO_COPY' if selected else 'HOLD_LOCAL_ONLY','reason':'Precise incremental candidate; human rights/content acceptance pending' if selected else 'Raw/repeated cell,Way/Node/geometry/source-photo or preliminary evidence/full local control; not necessary to directly publish. Preserve locally, do not delete','raw_photo_or_source_evidence':'YES_LOCAL_EVIDENCE' if any(x in rel for x in ['contacts/','workbooks/','evidence/pdf/','evidence/html/','evidence/pbf/nodes','evidence/pbf/ways']) else 'Role review required; no blanket release','ODbL_and_source_notice':'Keep existing source/ODbL/third-party exceptions; no new rights certification','copy_created':False})
 table('proposed_git_archive_allowlist.csv',allow);table('incremental_publication_review.csv',review)
 write('git_manual_execution_guide.md','''# ATER-3.1C：後續增量封存提案

本輪只有研究技術交付及proposed_git_archive_allowlist，沒有建立正式副本、Stage、Commit或Push。不要直接Stage data/temp或忽略規則以外資料，也不要直接把提案當已核准發布。

1. 先人工審Completion Report、Protocol、114里用途資格、失敗／條件修正、Q6未改善、研究限制及獨立驗證。
2. 接受後須另行授權建立精簡正式副本與新subset seal；只審本輪增量，不重封全部歷史。proposed allowlist只是上限，原照片、PBF、完整OOXML/格/大型source dependency及中間幾何保留本機。
3. 後續封存輪需重新檢查來源／副本SHA、發布資格、路徑與容量、預期Git blob換行及HOLD，不修改舊seal或為Git改研究程式。原相對目錄及歷史HEAD需在獨立重播根恢復，不在正式stage直接跑producer。
4. 由學生在VS Code核對main及當時HEAD／remote，再親自Stage精確新白名單、Commit並Push origin/main。不要git add .、force push、清除他人變更或繞過保護。實際Stage／Commit／Push須另有證據；本輪開始Push檢查不等於未來提交。

正式87%，P21 STOP；研究接受、Git封存與ATER-3.2是不同授權，不自動選里或繼續補強。
''')
 with (O/'README.md').open('a',encoding='utf-8') as f:f.write('\n最終技術驗證PASS；proposed_git_archive_allowlist只列候選，未複製正式副本。逐檔發布審查保留HOLD；原runtime不封入研究manifest。最終表格schema另見final_output_schema_registry.json。\n')
 # README changed only before the new seal; refresh its proposed byte identity, no research changes.
 for r in allow:
  if r['source_relative_path']=='README.md':r['sha256']=sha(O/'README.md');r['bytes']=(O/'README.md').stat().st_size
 # Proposal written once above; retain the update as an explicit correction to this live proposal.
 p=O/'proposed_git_archive_allowlist.csv'
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(allow[0]),lineterminator='\n');w.writeheader();w.writerows(allow)
 schemas=[]
 for p in sorted(O.glob('*.csv')):
  with p.open(encoding='utf-8-sig',newline='') as f:r=csv.DictReader(f);fields=r.fieldnames;n=sum(1 for _ in r)
  schemas.append({'file':p.name,'rows':n,'columns':fields,'missing_policy':'Unknown scalar blank; JSON arrays preserve explicit empty evidence; source0 notNA'})
 save('final_output_schema_registry.json',{'created':now(),'tables':schemas,'source_schema_snapshot':'output_schema_registry.json remains earlier pre-publication documentation','scope':'No raw-source re-inventory'})
 for p in O.glob('*.md'):
  for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
   if target.startswith(('http:','https:','#')):continue
   target=unquote(target.strip('<>').split('#')[0])
   if target=='output_manifest.json':continue
   assert (p.parent/target).exists(),(p.name,target)
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only') and git('rev-parse','HEAD').decode().strip()==HEAD
 files=[]
 for p in sorted(O.rglob('*')):
  if not p.is_file() or 'runtime' in p.relative_to(O).parts or '__pycache__' in p.relative_to(O).parts or p.relative_to(O).as_posix()=='output_manifest.json':continue
  files.append({'relative_path':p.relative_to(O).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
 save('output_manifest.json',{'task':'ATER-3.1C','created':now(),'status':'COMPLETE_PENDING_STUDENT_RESEARCH_REVIEW','files':files,'file_count_excluding_self':len(files),'bytes_excluding_self':sum(r['bytes'] for r in files),'self_excluded':True,'runtime_excluded':True,'original_seals_unchanged':True,'formal_archive_copies_created':False,'Git_mutations':0,'progress':87,'P21':'STOP'})
 for r in load(O/'output_manifest.json')['files']:assert sha(O/r['relative_path'])==r['sha256']
 print(json.dumps({'status':'PASS','new_package_members':len(files),'package_bytes_excluding_manifest':sum(r['bytes'] for r in files),'proposed_Git_files':len(allow),'proposed_Git_bytes':sum(r['bytes'] for r in allow),'formal_copies':0,'HEAD':HEAD,'P21':'STOP'},ensure_ascii=False))
if __name__=='__main__':main()
