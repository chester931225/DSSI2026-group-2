"""Propose this unit only. No copy to formal archives or Git mutation."""
from common import *
import re,sys,shutil

def main():
 final='--final' in sys.argv
 assert read(D/'independent_verification.json')['status']=='PASS'
 if final:
  history=D/'evidence/proposal_drafts';assert not history.exists();history.mkdir()
  for n in ['proposed_git_archive_allowlist.csv','incremental_publication_review.csv','evidence/publication_proposal_checkpoint.json']:
   shutil.copyfile(D/n,history/Path(n).name)
 else:assert not (D/'proposed_git_archive_allowlist.csv').exists()
 target='finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_2/'
 candidate=[];review=[]
 hold={'protection_baseline.json':'Prior formal/control identities only; retain locally, not a new official subset seal',
       'village_traffic_activity_integrated_long.csv':'Complete local source/native/edge lineage kept local; future limited projection if approved, never change qualification',
       'shared_corridor_background_registry.csv':'Full6441-pair arrays kept local; propose named column projection at3.2A, all rows retained',
       'village_traffic_activity_local_weighted_registry.csv':'Full local native/edge/source strata kept local; future projection if useful',
       'q6_scope_level_background_registry.csv':'Full source arrays kept local; Q6 pair summary is proposed; future scope projection subject review'}
 for p in sorted(D.rglob('*')):
  if not p.is_file() or any(x in p.parts for x in ['runtime','__pycache__']):continue
  n=p.relative_to(D).as_posix()
  if n in ['proposed_git_archive_allowlist.csv','incremental_publication_review.csv','output_manifest.json']:continue
  reason=hold.get(n,'')
  if n.startswith(('evidence/pre_AM_audit/','evidence/figure_drafts/','evidence/proposal_drafts/')) or n=='evidence/report_before_final_documentation.md':reason='Initial superseded3.2 outputs remain local withSHA/history evidence; final tables and audit index proposed instead'
  text=p.read_text(encoding='utf-8-sig') if p.suffix.lower() in ['.py','.md','.csv','.json','.ipynb','.txt'] else ''
  patterns={'private_user_path':r'[A-Za-z]:[\\/]Users[\\/]','private_key':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
   'literal_token':r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})',
   'literal_credential':r'''(?i)(?:api_key|access_token|secret_key|password)\s*[=:]\s*["'][A-Za-z0-9_\-]{16,}'''}
  risks={k:len(re.findall(v,text)) for k,v in patterns.items() if re.search(v,text)}
  if risks:reason='Literal privacy/credential pattern needs manual resolution; match values not disclosed'
  cls='A' if p.suffix in ['.py','.md','.json','.txt'] and not n.startswith('evidence/') else 'B'
  proposed=not reason
  review.append({'source_relative_path':n,'sha256':sha(p),'bytes':p.stat().st_size,'classification':cls if proposed else 'HOLD',
   'decision':'PROPOSED_PENDING_STUDENT_RESEARCH_AND_PUBLICATION_REVIEW' if proposed else 'HOLD_LOCAL_ONLY',
   'reason':reason or 'Necessary new unit evidence/program/report/aggregate/figure; publication not yet approved',
   'heuristic_match_counts_only':risks,'rights_review':'Village-level accident/model aggregates still require original research release/privacy review; official exceptions/third-party and OSMODbL retained',
   'native_and_accident_scope':'No accident event records/rawworkbooks/photos/GIS/PBF; aggregate does not imply automatically public',
   'copy_created':False,'actual_stage_commit_push':'','source_research_SHA256':sha(p),'local_archive_SHA256':'','expected_blob_oid':'','expected_payload_SHA256':''})
  if proposed:candidate.append({'source_relative_path':n,'sha256':sha(p),'bytes':p.stat().st_size,'proposed_archive_path':target+n,
    'classification':cls,'publication_status':'PROPOSED_PENDING_STUDENT_RESEARCH_AND_PUBLICATION_REVIEW','copy_created':False,
    'note':'Original research SHA only. No formal local copy or expected Git payload/OID calculated in this unit.'})
 if final:
  frame=pd.DataFrame(review);frame['heuristic_match_counts_only']=frame.heuristic_match_counts_only.map(lambda v:json.dumps(v,ensure_ascii=False));frame.to_csv(D/'incremental_publication_review.csv',index=False,encoding='utf-8-sig',lineterminator='\n')
  pd.DataFrame(candidate).to_csv(D/'proposed_git_archive_allowlist.csv',index=False,encoding='utf-8-sig',lineterminator='\n')
 else:
  out('incremental_publication_review.csv',review);out('proposed_git_archive_allowlist.csv',candidate)
 if not (D/'git_manual_execution_guide.md').exists():write(D/'git_manual_execution_guide.md','''# 後續學生增量Git指南 — ATER-3.2提案，尚未正式封存

本輪成果只在ignored data/temp/arterial_traffic_exposure_3_2/，沒有正式副本、Stage、Commit或Push；不要直接git add temp或修改ignore。

1. 先由ChatGPT與學生審查Completion Report、Review Notebook、最終驗證、原A1精確AM補充、全部限制及proposed_git_archive_allowlist.csv／incremental_publication_review.csv。欄位包含事故／模型彙整不代表可自動公開，私人Repository亦需審查。
2. 研究接受後，另授權ATER-3.2A選擇性複製至finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_2/。HOLD完整長表／source arrays／原件／初版留本機；若需精簡，逐欄投影保存全部觀測、原SHA及完整規則，不重判資格。
3. 3.2A另建subset manifest、來源SHA／副本SHA／預期Git blobOID／payload及新白名單。不得以本輪提案當作已建立副本、提交或Push的證據，亦不得覆寫原full seal。
4. 學生在VS Code核對main、目前HEAD與遠端／組內規範，只手動Stage3.2A實際白名單，檢查Staged Changes與實際blob。不要git add .，不加入事故個體、工作簿、照片、GIS/PBF、runtime、原始來源、HOLD、PROJECT或其他研究變更。
5. 由學生Commit並Push origin/main；若有別人正常提交／衝突／保護規則，先查明，不reset、stash、force push或繞過保護。AI不Stage／Commit／Push／Pull／Merge或改branch。
6. 提交後核對實際commit支持的檔案；Push後核對GitHub分支成員關係。cached origin/main、本機乾淨或預期OID都不是即時Push證據。

建議Commit Message：feat(ater): integrate village environment accident and traffic activity evidence

本輪開始已確認4ec0ec3在origin/main；本輪新3.2成果仍待研究審查與3.2A授權，不宣稱已Git封存。不自動進入3.3、選6–8里或執行ATER4。正式87%，P21 STOP。
''')
 save(D/('evidence/publication_final_checkpoint.json' if final else 'evidence/publication_proposal_checkpoint.json'),{'created':now(),'candidate_files':len(candidate),'candidate_bytes':sum(r['bytes'] for r in candidate),
   'HOLD_files':sum(r['decision']=='HOLD_LOCAL_ONLY' for r in review),'formal_copies':0,'Git_writes':0,
   'scope':'Proposed subset before final seal; final output manifest binds proposal itself. Actual3.2A review required, not unconditional publication approval.'})
 print('Proposed',len(candidate),'files; no formal copies/Git writes')

if __name__=='__main__':main()
