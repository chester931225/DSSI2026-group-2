"""Four-stage proposal only. No copies into formal area, Git objects/index/refs untouched."""
from common import *
import re
STAGES=['arterial_traffic_exposure_3_3','arterial_traffic_exposure_3_4','arterial_traffic_exposure_3_3r','arterial_traffic_exposure_3_4r']
def main():
 assert not (D/'proposed_git_archive_allowlist.csv').exists();assert read(D/'independent_verification.json')['status']=='PASS';protected_check()
 allow=[];review=[];mapping=[]
 exclude={'proposed_git_archive_allowlist.csv','incremental_publication_review.csv','git_manual_execution_guide.md','proposed_archive_source_mapping.csv'}
 for stage in STAGES:
  root=K/'data/temp'/stage
  # Old stage membership comes from exact original seals, not a re-inventory of preceding research stages.
  if root!=D:
   seal=read(root/'output_manifest.json');members=[root/r['relative_path'] for r in seal['files']]+[root/'output_manifest.json']
   for r in seal['files']:assert sha(root/r['relative_path'])==r['sha256']
  else:members=[p for p in sorted(root.rglob('*')) if p.is_file() and not any(x in p.parts for x in ['runtime','__pycache__'])]
  for path in members:
   n=path.relative_to(root).as_posix()
   if n in exclude:continue
   content=path.read_text(encoding='utf-8-sig') if path.suffix in ['.md','.json','.py','.csv','.ipynb','.txt'] and path.name!='dgpa_2025.csv' else ''
   if path.suffix=='.ipynb':
    nb=json.loads(content)
    for c in nb.get('cells',[]):
     for o in c.get('outputs',[]):o.get('data',{}).pop('image/png',None)
    content=json.dumps(nb,ensure_ascii=False)
   content_for_privacy=re.sub(r'\b[a-fA-F0-9]{40,64}\b','<SHA_ID>',content)
   patterns={'local_user_path':r'[A-Za-z]:[\\/]Users[\\/]','private_key':r'-----BEGIN [^-]*PRIVATE KEY-----','credential_literal':r'\b(?:github_pat_|ghp_|sk-proj-)[A-Za-z0-9_\-]{20,}','email':r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b','phone':r'(?<!\d)09\d{8}(?!\d)','personal_identity':r'\b[A-Z][12]\d{8}\b'}
   hits={key:len(re.findall(pattern,content_for_privacy)) for key,pattern in patterns.items()}
   risky=any(hits.values());full_evidence=('earlier_attempts' in n or 'cards_before_' in n or 'pre_scope_group' in n or 'protection_baseline' in n or n.startswith('evidence/calendar/') or 'original_edge' in n or 'segment_geometry' in n)
   arrays=any(x in n for x in ['all_candidate_village_pairs_6441','pair_source_dependency_full','reviewed_case_traffic_observations','type_A_candidate_pairs','type_C_shared_corridor_candidates','scope_pair_date_compatibility','revised_pair_gate','revised_case_exclusion_reason','type_B_all_scope_comparison','type_C2_temporal_comparison','comparison_baseline_scope_application'])
   hold=risky or full_evidence or arrays or path.stat().st_size>8000000
   decision='HOLD_LOCAL_ONLY' if hold else 'PROPOSED_PENDING_PUBLICATION_REVIEW'
   cols=[];nr=None
   if path.suffix=='.csv' and path.name not in ['dgpa_2025.csv']:
    with path.open(encoding='utf-8-sig',newline='') as f:
     reader=csv.reader(f);cols=next(reader,[]);nr=sum(1 for _ in reader)
   accident_or_model=any(re.search('accident|residual|fitted|injur|OFR|observed_to',c,re.I) for c in cols)
   item={'stage':stage,'source_relative_path':n,'source_project_path':path.relative_to(K).as_posix(),'original_research_sha256':sha(path),'bytes':path.stat().st_size,'decision':decision,'risk_match_counts':hits,'CSV_rows':nr,'CSV_columns':cols,
    'accident_model_aggregate_fields':accident_or_model,'review_basis':'HOLD original full evidence/source arrays/local-path matches/large table; retain original seal, no deletion' if hold else 'Necessary program/decision/report/review or aggregate; publish only after per-file source-rights/privacy acceptance',
    'rights':'Government/third-party/photo exceptions and OSM ODbL attribution remain; village aggregate/private repository not automatic redistribution approval','actual_archive_copy_SHA256':'','expected_git_blob_oid':'','expected_git_payload_SHA256':'','actual_stage_commit_push':''}
   review.append(item)
   target='finding/assets/arterial_traffic_exposure/stages/'+stage+'/'+n
   mapping.append({'stage':stage,'original_project_path':path.relative_to(K).as_posix(),'original_sha256':sha(path),'proposed_archive_path':target if not hold else '', 'restore_relative_path':path.relative_to(K).as_posix(),'decision':decision,'program_rewritten_for_archive':False,'full_source_seal_sha256':sha(root/'output_manifest.json') if root!=D else 'PENDING_CURRENT_FINAL_SEAL'})
   if not hold:allow.append({**item,'proposed_archive_path':target})
 out('proposed_git_archive_allowlist.csv',allow);out('incremental_publication_review.csv',review);out('proposed_archive_source_mapping.csv',mapping)
 summary=[]
 for stage in STAGES:
  a=[r for r in allow if r['stage']==stage];h=[r for r in review if r['stage']==stage and r['decision']=='HOLD_LOCAL_ONLY'];summary.append({'stage':stage,'proposed_files':len(a),'proposed_bytes':sum(r['bytes'] for r in a),'HOLD_files':len(h),'HOLD_bytes':sum(r['bytes'] for r in h),'formal_copy_created':False})
 out('four_stage_archival_proposal_summary.csv',summary)
 write(D/'git_manual_execution_guide.md','''# 四階段增量封存提案 — 尚未建立正式副本
1. 學生先接受日期工作假設、案例方案與ATER4/5/6設計。本輪全部案例待接受，沒有正式封存副本或Git寫入。
2. 審查原3.3／3.4及修訂3.3R／3.4R四階段白名單與逐檔發布審查。HOLD完整原件／失敗歷史／來源陣列／calendar原件保留受控本機；重要決策與澄清不能因HOLD而刪除。需要精簡時另授權欄位投影，不刪觀測、不重算資格，記原SHA及衍生SHA。
3. 另行授權選擇性複製至正式stages，各自保留原seal及研究SHA，建立新subset，來源／副本SHA與不帶-w的預期Gitblob／payload身分分開。不要直接從新stage跑producer；依source mapping恢復原data/temp兄弟結構及pins，在獨立副本重播。現有Git換行規則不改，預期blob不是已提交。
4. 維持main及origin/main。唯讀核對實際HEAD及他人變更，不reset／stash／force清除。不要git add .或追蹤整個temp；只由學生逐檔Stage已正式接受的subset，核對Staged Changes／實際blob／Commit後再Push。AI不Stage／Commit／Push／Pull／fetch／Merge／切分支。
5. 建議訊息：feat(ater): review temporal comparability and revise case selection design。只有實際commit及遠端分支成員證據才記完成，cachedorigin/main不是永久Push證據。
6. 不混原事件／工作簿／照片／PBF／GIS／runtime／未審來源。事故及模型彙整仍逐檔權利、schema與個資審查，保留政府條款例外及©OpenStreetMap contributors／ODbL，私人Repository不免審。
完成提案後停止，不自動進ATER4／5／6。正式87%，P21 STOP。
''')
 write(D/'publication_plan_scope_note.md','''# 封存提案範圍
本清冊是當時四stage已保存成員的發布候選快照，含各stage原seal自身並明示HOLD。原3.3／3.4的既有提案不改。當前3.4R最後manifest與CP15尚須在本清冊後產生，故此處不冒充已含自指seal；最後提交白名單需另授權封存時建立，不用現在actual覆蓋歷史expected。原full seal、失敗與完整來源保持受控本機。原件不搬移或刪除，未建立任何正式副本。原研究程式保持bytes與相對路徑，mapping明列恢復位置及缺少來源限制。
''')
 print(pd.DataFrame(summary).to_string(index=False))
if __name__=='__main__':main()
