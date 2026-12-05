"""Seal only this new diagnostic package; never modify prior expected identities."""
from common import *
import ast

def main():
 assert not (O/'output_manifest.json').exists()
 result=load(O/'independent_verification.json');assert result['status']=='PASS'
 assert git('rev-parse','HEAD').decode().strip()==HEAD and not git('status','--porcelain=v1','--untracked-files=normal')
 log=load(O/'processing_attempt_log.json')
 log.append({'stage':'saved_results_notebook','event':'Sandbox secure Jupyter connection creation failed with WinError5 before cell execution. Automatic approval permitted unchanged existing DSSI local kernel; six saved-table/image review cells completed with no error output. No security bypass, ACL/config change, installation, source producer or network request.'})
 (O/'processing_attempt_log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 addition='\n最終技術核對：獨立標準庫重算30組摘要、30列SMD、70列分位／零值／缺值覆蓋及4560個分位指派，Q6原40範圍與88既存版本表達、6站年示例成本、33來源SHA、原3.1的108封存檔及正式71成員＋subset manifest均通過。結果PASS。Notebook在sandbox建立標準安全connection檔遇WinError5後，經自動審查核准以原DSSI本機kernel完成6個只讀保存結果cell；沒有停用安全檢查或修改ACL／kernel設定。Git main／HEAD仍為本報告所列提交，tracked／staged diff皆空；本輪新暫存包仍被既有ignore忽略，沒有Git寫入。\n'
 with (O/'ATER_3_1B_Candidate_Coverage_Assessment.md').open('a',encoding='utf-8',newline='\n') as f:f.write(addition)
 for p in (O/'code').glob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
 files=[]
 for p in sorted(O.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(O)
  if any(x in ['runtime','__pycache__'] for x in rel.parts) or rel.as_posix()=='output_manifest.json':continue
  files.append({'relative_path':rel.as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
 save('output_manifest.json',{'created':NOW,'task':'ATER-3.1B','status':'COMPLETE_PENDING_STUDENT_DECISION','files':files,'file_count_excluding_self':len(files),'logical_bytes_excluding_self':sum(r['bytes'] for r in files),'self_excluded':True,'excluded':'runtime/ and __pycache__/; not independent backups','original_seals_modified':False,'progress':87,'P21':'STOP'})
 # Independent manifest readback after serialization.
 seal=load(O/'output_manifest.json')
 for r in seal['files']:assert sha(O/r['relative_path'])==r['sha256'] and (O/r['relative_path']).stat().st_size==r['bytes']
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only')
 print(json.dumps({'sealed_members':len(files),'bytes_excluding_self':seal['logical_bytes_excluding_self'],'status':'PASS','main_HEAD':HEAD,'tracked_and_staged_diff':'EMPTY','P21':'STOP'},ensure_ascii=False))
if __name__=='__main__':main()
