"""Close unsealed documentation/proposal drafts; never alter original research seals."""
from control import *
import csv

def overwrite_csv(path,rr):
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
def main():
 assert not (OUT/'evidence/draft_proposal_closeout.json').exists()
 allow=rows(OUT/'proposed_git_archive_allowlist.csv');review=rows(OUT/'incremental_publication_review.csv');before={r['source_relative_path']:r['sha256'] for r in allow}
 for r in allow:assert sha(OUT/r['source_relative_path'])==r['sha256'],'Unapproved draft file changed'
 p=OUT/'ATER_3_1_Completion_Report.md';text=p.read_text(encoding='utf-8');text+='\n最終追加的獨立範圍核對另見[evidence/independent_mode_peer_verification.json](evidence/independent_mode_peer_verification.json)：569項原機車路徑邊檢查、40項相關轉向檢查及40個Q6同範圍同儕比較均PASS。這些是有限原邊與可取得tags／relations，不認證現場完整計數截面。重現末段另依序執行code/final_scope_audit.py、code/closeout.py再封存；初版封存提案歷史只作草稿紀錄，最終逐檔容量以白名單及output_manifest為準。\n';p.write_text(text,encoding='utf-8')
 schemas=[]
 for p in sorted(OUT.glob('*.csv')):
  with p.open(encoding='utf-8-sig',newline='') as f:reader=csv.reader(f);fields=next(reader);n=sum(1 for _ in reader)
  schemas.append({'file':p.name,'rows':n,'columns':fields,'encoding':'UTF-8 BOM','unknown_scalar':'empty=>NA, never fill0','JSON_columns':'Lists/dicts JSON strings; do not split on commas','role':'Traffic-only derived qualification/provenance; original scope retained'})
 p=OUT/'output_schema_registry.json';data=load(p);data['tables']=schemas;data['final_schema_updated']=NOW;p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 # Only the explicitly revised new report/schema hashes are updated in the unsealed proposal.
 changed=['ATER_3_1_Completion_Report.md','output_schema_registry.json'];changes=[]
 for name in changed:changes.append({'relative_path':name,'unsealed_draft_previous_sha256':before[name],'final_sha256':sha(OUT/name),'reason':'Final independent mode/peer evidence and complete output schemas; original research hashes unchanged'})
 for rr in [allow,review]:
  for r in rr:
   if r['source_relative_path'] in changed:r['sha256']=sha(OUT/r['source_relative_path']);r['bytes']=(OUT/r['source_relative_path']).stat().st_size
  p=Path(__file__);rel=p.relative_to(OUT).as_posix()
  rr.append({'source_relative_path':rel,'restore_relative_path':'data/temp/arterial_traffic_exposure_3_1/'+rel,'proposed_archive_relative_path':'finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1/'+rel,'classification':'A','publication_status':'PROPOSED_MANUAL_REVIEW','bytes':p.stat().st_size,'sha256':sha(p),'reason':'Finite documentation/proposal closeout program, no official copy or Git write','risks':'[]','official_copy_created':False,'git_staged':False,'raw_data_or_OSM_rights':'Original research/source attribution notices retained'})
 overwrite_csv(OUT/'proposed_git_archive_allowlist.csv',allow);overwrite_csv(OUT/'incremental_publication_review.csv',review)
 overwrite_csv(OUT/'replay_path_mapping.csv',[{'archive_path':r['proposed_archive_relative_path'],'restore_path':r['restore_relative_path'],'sha256':r['sha256'],'copy_executed':False} for r in allow])
 save('evidence/draft_proposal_closeout.json',{'created':NOW,'status':'PROPOSAL_ONLY_READY_FOR_STUDENT_REVIEW','explicit_new_draft_revisions':changes,'proposed_files':len(allow),'proposed_bytes':sum(int(r['bytes']) for r in allow),'original_or_final_expected_SHA_overwritten':False,'official_copies_created':0,'Git_mutations':0,'P21':'STOP','formal_progress':87})
 print(load(OUT/'evidence/draft_proposal_closeout.json'))

if __name__=='__main__':main()
