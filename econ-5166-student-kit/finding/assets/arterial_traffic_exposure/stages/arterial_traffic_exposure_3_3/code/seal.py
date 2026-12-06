"""Seal new stage only, after verification and saved Review; no old artifact write."""
from common import *
import re
def publication(root):
 hold={'protection_baseline.json','pair_source_dependency_full_registry.csv','pair_traffic_scope_eligibility.csv','reviewed_case_traffic_observations.csv',
  'all_candidate_village_pairs_6441.csv','type_A_candidate_pairs.csv','type_C_shared_corridor_candidates.csv','type_D_reference_candidates.csv',
  'selected_candidate_source_lineage.csv','selected_candidate_segment_geometry_registry.csv','case_package_dependency_registry.csv'}
 proposal=[];review=[]
 for p in sorted(root.rglob('*')):
  if not p.is_file() or any(x in p.parts for x in ['runtime','__pycache__']):continue
  n=p.relative_to(root).as_posix()
  if n in ['output_manifest.json','proposed_git_archive_allowlist.csv','incremental_publication_review.csv','git_manual_execution_guide.md']:continue
  txt=p.read_text(encoding='utf-8-sig') if p.suffix in ['.py','.json','.md','.csv','.txt','.ipynb'] else ''
  risky=bool(re.search(r'[A-Za-z]:[\\/]Users[\\/]|-----BEGIN .*PRIVATE KEY-----|\bgithub_pat_[A-Za-z0-9_]{20,}',txt))
  ishold=n in hold or risky or p.stat().st_size>12000000
  reason='HOLD full source arrays/large diagnostic/local paths; future exact column projection may be reviewed, retain all rows and originalSHA' if ishold else 'Proposed necessary new research artifact; village aggregates and models still require per-file publication review'
  item={'source_relative_path':n,'sha256':sha(p),'bytes':p.stat().st_size,'decision':'HOLD_LOCAL_ONLY' if ishold else 'PROPOSED_PENDING_STUDENT_ACCEPTANCE',
    'reason':reason,'rights':'Retain government/third-party exceptions,OSM ODbL/attribution; aggregate/private repo not automatic clearance','formal_copy_created':False,'actual_stage_commit_push':''}
  review.append(item)
  if not ishold:proposal.append(dict(item,proposed_archive_path='finding/assets/arterial_traffic_exposure/stages/'+root.name+'/'+n))
 out('proposed_git_archive_allowlist.csv',proposal,root=root);out('incremental_publication_review.csv',review,root=root)
 write(root/'git_manual_execution_guide.md','''# 後續增量Git提案
本輪只在ignored data/temp新研究目錄，不建立正式副本或Git寫入。先審查Protocol／結果／原始來源／NA／案例待核准狀態、白名單與發布風險；HOLD完整陣列與原件留本機。學生接受3.3／3.4後另授權3.4A批次選擇性封存，建立新subset及原／副本SHA、預期blob身分。不得追蹤整個temp或改ignore。正式副本完成後只由學生Stage／Commit／Push，禁止git add .、force push、繞過保護或混入原始事故／GIS／工作簿／runtime。建議訊息：feat(ater): define case matching and micro-level research design。未核對實際commit／遠端成員前不宣稱已提交／Push。正式87%，P21 STOP；不自動進ATER4／5／6。
''')
def main():
 assert not (D/'output_manifest.json').exists();assert read(D/'independent_verification.json')['status']=='PASS';protected_check()
 assert (D/'scope_threshold_qualification.csv').exists() and read(D/'evidence/scope_gate_verification.json')['status']=='PASS'
 report=D/'ATER_3_3_Completion_Report.md'
 with report.open('a',encoding='utf-8') as f:f.write('\n最終技術驗證：獨立重算全部6,441對環境／比值與58,311個案例閘門，並由唯一原邊保存幾何核對全部適用範圍長度；結果PASS。scope_threshold_qualification.csv補列每個範圍三情境閘門、有符號差及日期／車種／窗，沒有改任何既存資格。Review Notebook以原DSSI乾淨kernel保存輸出；標準安全connection檔於sandbox遇WinError5後經核准重試，未停用安全檢查或改ACL／kernel。只有技術通過，不是人工接受。\n')
 publication(D)
 checkpoint('CP06',['independent_verification.json','ATER_3_3_Completion_Report.md','scope_threshold_qualification.csv','proposed_git_archive_allowlist.csv'],'3.3技术PASS; final files frozen by manifest immediately after this checkpoint','CP07 fixedSHA3.4 design; never change3.3 gates')
 files=[{'relative_path':p.relative_to(D).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(D.rglob('*')) if p.is_file() and not any(x in p.parts for x in ['runtime','__pycache__']) and p.name!='output_manifest.json']
 save(D/'output_manifest.json',{'stage':'ATER3.3','created':now(),'status':'TECHNICAL_PASS_FROZEN_FOR_3_4','self_excluded':True,'files':files,'file_count_excluding_self':len(files),'bytes_excluding_self':sum(r['bytes'] for r in files),'progress':87,'P21':'STOP'})
 print('3.3 sealed',len(files))
if __name__=='__main__':main()
