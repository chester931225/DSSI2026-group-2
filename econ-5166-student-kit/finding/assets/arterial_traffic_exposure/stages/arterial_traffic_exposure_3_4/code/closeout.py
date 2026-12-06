"""CP12: new-stage closeout and publication proposal only; no formal copies/Git writes."""
from common import *
import re
Q=K/'data/temp/arterial_traffic_exposure_3_3'
def main():
 assert not (D/'output_manifest.json').exists();assert read(D/'independent_verification.json')['status']=='PASS'
 assert read(D/'evidence/final_scope_verification.json')['status']=='PASS';protected_check()
 assert not (A/'stages/arterial_traffic_exposure_3_3').exists() and not (A/'stages/arterial_traffic_exposure_3_4').exists()
 p=D/'processing_attempt_log.json';log=read(p);log['events'] += [
  {'time':now(),'phase':'Presentation','event':'Saved column transform conflicted with pandas method. Changed to bracket lookup; first4 completed figures retained under their exactSHA and only unfinished outputs continued. No case/gate/source change.'},
  {'time':now(),'phase':'Primary scope documentation','event':'CP08 retained MAIN source inventory for STRICT-qualified PlanB cases; explicit authoritative application table narrows PlanB primary ranges to200m. Background inventory retained; no qualification change.'},
  {'time':now(),'phase':'Review Notebook','event':'Original DSSI clean kernel execution approved after known sandbox secureconnection WinError5; saved outputs only, no ACL/kernel/security setting changes.'},
  {'time':now(),'phase':'Final cards','event':'Appended exact sealed3.3 scenario/gate proof to18cards, preserved original card drafts withSHA. No candidate or threshold revised.'}]
 p.write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
 report=D/'ATER_3_4_Completion_Report.md';v=read(D/'independent_verification.json');extra=read(D/'evidence/final_scope_verification.json')
 with report.open('a',encoding='utf-8') as f:f.write(f'''\n最終獨立技術驗證：PASS。已核對封存3.3的{v['3_3_sealed_files_unchanged']}個成員未改、Plan A/B/C唯一里數7／5／6、跨方案12里、11個角色、12份Case Card及6份Pair Card、{v['case_role_application_rows_verified']}筆角色化原生觀測、{v['matched_pair_scope_rows_verified']}筆實際配對來源範圍與{v['saved_geometry_subset_rows']}筆保存有效邊幾何。追加33個角色×情境閘門、18份卡片修訂SHA及268條原Node／Way邊metadata核對亦PASS。全部19個Review code cells／12張嵌入最終圖以乾淨kernel執行，沒有error或新微觀分析。\n\n新case_role_threshold_evidence明列每個角色MAIN／STRICT／RELAXED通過與失敗；卡片補充只附原資格與適用長度，原版本留evidence/cards_before_threshold_append，不回改3.3。selected_original_edge_node_way_registry是精確既有原邊子集，不新增路由或官方調查坐標。[圖示閱讀補充](figure_interpretation_guide.md)說明橘色里／灰色背景／藍色原邊與網絡示意，不把無圖線解作零交通量。\n\n已提出3.3及3.4各自增量封存提案，沒有建立正式stage副本；Stage／Commit／Push全部留學生。Git仍main／{HEAD}，tracked／staged diff空、原控制／成果／manifest保持；開始時origin/main查詢是當時證據，不冒稱永遠最新。本輪技術完成不等於學生接受研究設計，也不等於整份研究完成。完成後停止，正式87%，P21 STOP。\n''')
 # Record every saved output schema without interpreting or changing values.
 schema=[]
 for path in sorted(D.glob('*.csv')):
  rr=rows(path);fields=list(rr[0]) if rr else next(csv.reader(path.open(encoding='utf-8-sig')))
  schema.append({'file':path.name,'rows':len(rr),'columns':fields,'NA_policy':'Empty cell isNA, original explicit0 distinct; lists/IDs JSON','sha256':sha(path)})
 save(D/'output_schema_registry.json',{'created':now(),'files':schema})
 hold={'protection_baseline.json','selected_candidate_source_lineage.csv','selected_candidate_segment_geometry_registry.csv',
   'case_package_dependency_registry.csv','case_role_scope_application.csv','selected_candidate_traffic_scope_registry.csv',
   'selected_pair_scope_registry.csv','applied_pair_scope_registry.csv','selected_original_edge_node_way_registry.csv'}
 proposal=[];review=[]
 for path in sorted(D.rglob('*')):
  if not path.is_file() or any(x in path.parts for x in ['runtime','__pycache__']):continue
  n=path.relative_to(D).as_posix()
  if n in ['output_manifest.json','proposed_git_archive_allowlist.csv','incremental_publication_review.csv','git_manual_execution_guide.md']:continue
  text=path.read_text(encoding='utf-8-sig') if path.suffix.lower() in ['.csv','.md','.txt','.py','.json','.ipynb'] else ''
  risk=bool(re.search(r'[A-Za-z]:[\\/]Users[\\/]|-----BEGIN .*PRIVATE KEY-----|\bgithub_pat_[A-Za-z0-9_]{20,}',text))
  held=n in hold or n.startswith('evidence/cards_before_threshold_append/') or risk or path.stat().st_size>12000000
  item={'source_relative_path':n,'sha256':sha(path),'bytes':path.stat().st_size,'decision':'HOLD_LOCAL_ONLY' if held else 'PROPOSED_PENDING_STUDENT_RESEARCH_PUBLICATION_REVIEW',
    'reason':'Complete lineage/geometry arrays, local protection, superseded drafts or capacity review; retain full local original; future exact column projection only, never drop failed candidates' if held else 'Necessary new design/candidate/result/card/validation; pending per-file privacy and source rights review',
    'rights':'Village accident/model data not automatically public; government exceptions/third-party and OSM ODbL retain; no new blanket licence',
    'formal_copy_created':False,'actual_stage_commit_push':''}
  review.append(item)
  if not held:proposal.append(dict(item,proposed_archive_path='finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_4/'+n))
 out('proposed_git_archive_allowlist.csv',proposal);out('incremental_publication_review.csv',review)
 write(D/'git_manual_execution_guide.md','''# ATER-3.3／3.4學生增量Git提案
兩階段目前只在ignored data/temp，沒有正式增量副本或Git寫入。先審查固定3.3門檻、全部失敗、PlanA七里／PlanB五里／PlanC六里與B僅RELAXED、來源共享及事件／空間設計待確認。所有案例PROPOSED_PENDING_STUDENT_ACCEPTANCE；不要將本次技術完成當作最終案例核准或整份研究完成。
學生接受後另授權3.4A批次選擇性封存兩階段；使用各自proposed_git_archive_allowlist與incremental_publication_review，逐檔審查事故／模型、來源陣列、Notebook、圖、個資與權利。HOLD原件、runtime、原事件、工作簿、GIS／PBF／照片不直接stage，必要精簡只能保留全部必要觀測與原SHA的明確欄位投影。不搬移原件，不改舊full seal或expectedSHA，不追蹤整個temp、不改ignore。
3.4A建立新正式subset、來源／副本SHA與預期Gitblob後，再由學生於main逐檔Stage白名單，核對Staged Changes／實際blob／Commit及origin/main分支成員。不要git add .、force push、reset／stash強清或繞過保護；AI不得Stage／Commit／Push／Pull／Merge／切branch。cached ref不是即時Push證據。建議訊息：feat(ater): define case matching and micro-level research design。
完成Git後也不能自動執行ATER4／5／6；須接受方案、主要空間距離與車種語意規格並另行明示授權。原資料受控本機／獨立備份需保留，Git與OneDrive同步不取代完整備份。正式87%，P21 STOP，Yellow／B及Orange維持。
''')
 checkpoint('CP12',['ATER_3_4_Completion_Report.md','independent_verification.json','evidence/final_scope_verification.json','proposed_git_archive_allowlist.csv','incremental_publication_review.csv','git_manual_execution_guide.md'],
   'Both3.3/3.4 technicalPASS; proposals only, final design pending human acceptance','STOP: wait student design acceptance, separate3.4A and laterATER4/5/6 authorization')
 protected_check()
 files=[{'relative_path':p.relative_to(D).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(D.rglob('*')) if p.is_file() and not any(x in p.parts for x in ['runtime','__pycache__']) and p.name!='output_manifest.json']
 save(D/'output_manifest.json',{'stage':'ATER3.4','created':now(),'status':'TECHNICAL_COMPLETE_PROPOSED_PENDING_STUDENT_ACCEPTANCE','self_excluded':True,
  'input3_3_manifest_sha256':sha(Q/'output_manifest.json'),'files':files,'file_count_excluding_self':len(files),'bytes_excluding_self':sum(r['bytes'] for r in files),
  'no_formal_archive_copies_or_Git_write':True,'no_ATER4_5_6':True,'progress':87,'P21':'STOP'})
 print('CP12 COMPLETE;3.4 sealed',len(files),'members; STOP pending human review')
if __name__=='__main__':main()
