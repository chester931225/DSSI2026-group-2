"""CP15 verifies frozen files/proposal and seals only new3.4R; no Git mutations."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3';V=K/'data/temp/arterial_traffic_exposure_3_4'
def main():
 assert not (D/'output_manifest.json').exists();assert read(D/'independent_verification.json')['status']=='PASS';assert read(D/'evidence/final_scope_verification.json')['status']=='PASS';protected_check()
 allow=rows(D/'proposed_git_archive_allowlist.csv');review=rows(D/'incremental_publication_review.csv');maps=rows(D/'proposed_archive_source_mapping.csv')
 assert len({r['proposed_archive_path'] for r in allow})==len(allow)
 for r in review:assert sha(K/r['source_project_path'])==r['original_research_sha256'],r['source_project_path']
 assert len(maps)==len(review)
 assert {r['source_project_path'] for r in allow}=={r['source_project_path'] for r in review if r['decision']=='PROPOSED_PENDING_PUBLICATION_REVIEW'}
 for r in allow:
  assert not any(j(r['risk_match_counts']).values());assert not r['expected_git_blob_oid'] and not r['actual_archive_copy_SHA256']
 for r in maps:
  if r['stage']!=D.name:assert r['full_source_seal_sha256']==sha(K/'data/temp'/r['stage']/'output_manifest.json')
 for root in [P,V,Q]:
  for r in read(root/'output_manifest.json')['files']:assert sha(root/r['relative_path'])==r['sha256']
  assert not (K/'finding/assets/arterial_traffic_exposure/stages'/root.name).exists(),'No formal incremental copies authorized this round'
 assert not (K/'finding/assets/arterial_traffic_exposure/stages'/D.name).exists()
 # All completed CP bound files remain exact, including before final report and zoom supplement.
 for root,ids in [(Q,range(10)),(D,range(10,15))]:
  for i in ids:
   cp=read(root/'evidence'/f'CP{i:02}.json')
   for f in cp['outputs']:assert sha(root/f['path'])==f['sha256'],('Checkpoint changed',i,f['path'])
 notes={'created':now(),'events':[{'step':'3_4Rcontrol','status':'CORRECTED_BEFORE_PINS_AND_PROTOCOL','issue':'Saved2025 official calendar iscp950; initial UTF8 schema read failed. Protection baseline already saved was compared byte-content-equivalent on resume, never replaced; encoding read corrected, original calendar unchanged.'},
  {'step':'Notebook','status':'PASS_ORIGINAL_CLEAN_KERNEL','issue':'Known sandbox secureconnection-file WinError5; originalDSSI local kernel used under approved escalation. No security/ACL/package/kernel changes; only new saved CSV/figures reviewed.'},
  {'step':'figure_review','status':'ADDITIONAL_ZOOMS_NOT_QUALIFICATION_EDITS','issue':'All25 core figures inspected in contact sheets; citywide labels small, so4 separate zoom maps and interpretation guide saved. Core Notebook PNG bytes unchanged.'}], 'old_research_changed':False,'producer_rerun':False}
 save(D/'evidence/final_processing_notes.json',notes)
 summary=load('four_stage_archival_proposal_summary.csv');proposed=int(summary.proposed_files.sum());pbytes=int(summary.proposed_bytes.sum());held=int(summary.HOLD_files.sum())
 text=f'''# 最終交付狀態 — ATER-3.3R＋3.4R

更新：{now()}。兩階段獨立技術驗證皆PASS，3.3R先封存才產生3.4R；CP00–15完整。技術通過不等於學生接受。主建議仍修訂A七里：光能、雙連、龍泉、古莊、龍門、恆安、行仁；其他修訂B/C/D唯一里數5／7／7。原A/B/C與A+全部保留比較。

原E0完整重現。W14不同來源資格74里對／318範圍，其中原MAIN門檻B2對；原MAIN A35 CONTEXT不同來源轉換0。C1 13／49／72、D8／19／30與原Q6及Q1–Q7保持。C2另立探索設計，未強納主方案。原生值／同層級端點平均、EI022／EI064D未解來源及NA不改。

獨立核對3.3R：731原辦公日型、3,142比較範圍、135,261新成對案例閘門、1,231原保存唯一邊長、原全部排序、20個Review code cells／13張嵌入圖。3.4R：157來源pins、220筆角色化觀測、66個角色配對範圍、183個精確保存里×原邊幾何、47筆替代審查、11Case Cards／5Pair Cards、19個Review code cells／12張嵌入圖；另4張放大圖及日期／C2新增設計與日期轉換核對PASS。沒有微觀事故、交通解析、新GIS路由／疊合、模型、檢定或權重。

四階段封存提案快照：{proposed}份候選、{pbytes:,}bytes、{held}份HOLD；這是待審提案，沒有正式副本、subset／Gitblob計算或提交。最後收尾檔另列publication_closeout_addendum，不以快照冒充自指的完整提交白名單；實際白名單須另授權封存時建立。原研究／舊seal／正式成果及控制檔未變，未修改expected SHA。

Git main／HEAD {HEAD}；tracked／staged diff空、衝突0；新data/temp包維持ignore。開始時遠端查詢證據見3.3R preflight，不能當永久最新；本輪未fetch／pull／Git寫入。學生接受後另授權四階段增量封存，再自行Stage／Commit／Push。

**正式87%，P21 STOP；原Yellow／B及空間時間Orange保持。全部案例PROPOSED_PENDING_STUDENT_ACCEPTANCE；不執行ATER4／5／6。**
'''
 write(D/'FINAL_DELIVERY_STATUS.md',text)
 # New closeout records were intentionally created after proposal snapshot, never silently alter prior SHA.
 additions=['code/closeout.py','evidence/final_processing_notes.json','FINAL_DELIVERY_STATUS.md']
 known={r['source_project_path'] for r in review};extra=[]
 for name in additions:
  p=D/name
  if p.relative_to(K).as_posix() in known:continue
  assert not __import__('re').search(r'[A-Za-z]:[\\/]Users[\\/]|-----BEGIN [^-]*PRIVATE KEY-----',p.read_text(encoding='utf-8'))
  extra.append({'source_project_path':p.relative_to(K).as_posix(),'original_research_sha256':sha(p),'bytes':p.stat().st_size,'decision':'PROPOSED_PENDING_PUBLICATION_REVIEW','proposed_archive_path':'finding/assets/arterial_traffic_exposure/stages/'+D.name+'/'+name,'reason':'Finalcloseout supplement after proposal snapshot; no raw events/traffic/photos/coordinates acquired','formal_copy_created':False})
 out('publication_closeout_addendum.csv',extra)
 save(D/'evidence/publication_proposal_verification.json',{'status':'PASS','created':now(),'four_stage_candidate_files':len(allow),'four_stage_candidate_bytes':pbytes,'four_stage_review_rows':len(review),'HOLD_files':held,'additional_finalcloseout_candidates':len(extra),'no_duplicate_destinations':True,'all_current_SHA_match_snapshot':True,'old_manifest_and_CP_outputs_unchanged':True,'all_expected_Git_blobs_blank_no_copy_yet':True,'formal_copies_created':False})
 protected_check()
 checkpoint('CP15',['FINAL_DELIVERY_STATUS.md','proposed_git_archive_allowlist.csv','incremental_publication_review.csv','proposed_archive_source_mapping.csv','publication_closeout_addendum.csv','evidence/publication_proposal_verification.json','evidence/final_scope_verification.json'],'Both revisions complete, independentPASS; fourstage archival proposal only','STOP: student research acceptance then separate archival/ATER4+5+6 authorization')
 files=[{'relative_path':p.relative_to(D).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(D.rglob('*')) if p.is_file() and p.name!='output_manifest.json' and not any(x in p.parts for x in ['runtime','__pycache__'])]
 save(D/'output_manifest.json',{'stage':'ATER3.4R','created':now(),'status':'TECHNICAL_PASS_PROPOSED_PENDING_STUDENT_ACCEPTANCE','input3_3R_manifest_sha256':sha(Q/'output_manifest.json'),'self_excluded':True,'files':files,'file_count_excluding_self':len(files),'bytes_excluding_self':sum(r['bytes'] for r in files),'Git_writes':False,'progress':87,'P21':'STOP'})
 for root in [Q,D]:
  for r in read(root/'output_manifest.json')['files']:assert sha(root/r['relative_path'])==r['sha256']
 print('FINAL_PASS sealed3.3R',len(read(Q/'output_manifest.json')['files']),'sealed3.4R',len(files),'bytes',sum(r['bytes'] for r in files),'proposal',len(allow),'HOLD',held,'closeout_extra',len(extra))
if __name__=='__main__':main()
