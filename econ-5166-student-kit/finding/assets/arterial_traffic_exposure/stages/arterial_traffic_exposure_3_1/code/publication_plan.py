"""Incremental proposal only. Never copy to official archive, stage or publish."""
from control import *
import re,collections,nbformat

def write(n,text):
 with (OUT/n).open('x',encoding='utf-8') as f:f.write(text)
def main():
 assert load(OUT/'independent_verification.json')['status']=='PASS'
 assert not (OUT/'proposed_git_archive_allowlist.csv').exists()
 write('LICENSE_AND_SOURCE_NOTICES.md','''# ATER-3.1來源與使用界線

本輪只使用既有本機資料。沿用前次保存的臺北市交工處官方開放宣告及第三方、照片、個資等例外；本輪沒有取得新的再散布認證。來源身分與SHA在source_input_pins.json；舊完整聲明在已封存LICENSE_AND_SOURCE_NOTICES.md及原取得包sources/。

道路幾何、Way、Node與拓樸源自©OpenStreetMap contributors，ODbL 1.0。署名與授權說明：https://www.openstreetmap.org/copyright 。本輪地圖已有可見署名；衍生CSV／空間資料發布仍須審查適用的ODbL義務並保留來源說明，不能因Repository可能私人而略過。固定里界與交工處來源分開，不能將一種授權套用所有內容。

未建議直接發布原XLSX／PDF／HTM、照片、原GIS、PBF、完整原生cell證據或runtime。沒有重新下載、事故逐筆資料、事故模型或殘差；公開性審查是逐檔清單與啟發式，不等於法律授權或已消除所有風險。

本機子集及Git仍不是完整原始資料備份。原來源若遺失，單靠GitHub不足以重播。獨立備份狀態由學生決定，本輪不複製或建立遠端備份。
''')
 write('REPLAY_PATH_MAPPING.md','''# 原始相對路徑與增量封存的關係

本輪不建立正式副本。建議審查後保存於finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1/，保留本輪檔名與code/、figures/相對關係。程式只是原bytes的來源封存，不能假定移至正式stages後可原地執行。

重播時請在獨立研究根目錄，將本包恢復至econ-5166-student-kit/data/temp/arterial_traffic_exposure_3_1/。code/control.py依本輪原相對層級找ROOT；不為Git改寫封存程式。按source_input_pins.json恢復原兄弟ATER-2／2B／2C、取得包、unit62b及固定界，逐檔核對expected SHA；純helper額外pins與非整數metadata補充也須恢復。原始完整證據、Way／Node、18份XLSX並不在公開建議子集，缺少時應停止來源重建，只能讀取已保存表格。

新衍生資料有本輪自己的output_manifest；不能用它替換舊full seal或把實際hash覆蓋舊expected。基準Git159檔換行正規化另見git_preflight.json。若學生之後選擇清除Notebook輸出或修路徑，必須另存具名衍生副本、原SHA／衍生SHA及修改規則，不覆寫本包。

本輪只驗證本機有限來源與保存輸出，未驗證跨機器完整重現。提案CSV的restore_relative_path為原封存程式所需位置，不表示已複製。
''')
 write('git_manual_execution_guide.md','''# ATER-3.1學生手動增量封存指南

本輪僅提案；Codex未複製至正式區、Stage、Commit、Push、Pull或其他Git寫入。正式87%，P21STOP。

1. 審查完成報告、非整數來源限制、指標方法、Q資格、依賴、獨立驗證及proposed_git_archive_allowlist.csv。白名單是人工審查上限，不是已授權公開。
2. 確認基準main／HEAD及遠端變動；本輪preflight曾用唯讀ls-remote確認基準提交5d2e331，但之後遠端仍可能變。不得reset、stash、清除其他成員變更或force push。
3. ChatGPT及學生審查通過後，另行授權並選擇性複製到提案stage路徑，保留原temp，先檢查目的檔不存在不同內容，不搬移或覆寫舊成果。現在沒有執行此步。
4. 沿用原增量模式，手動在VS Code逐檔Stage已接受的新副本；不要git add .，不追蹤整個data/temp，不改ignore。HOLD原格／GIS／runtime及未審證據不可一起Stage。保留來源SHA與新子集seal，換行正規化須另記，不能改舊expected。
5. 檢查Staged Changes沒有本機使用者路徑、憑證、原始影像、事故逐筆或其他研究變更。未具名完整來源的子集不是完整備份；原始來源仍需受控獨立保存。
6. 學生Commit，建議訊息：feat(ater): define traffic activity indicators and village eligibility。記錄實際提交與支持內容；不得將尚未複製或提交的提案稱為已封存。
7. 學生Push前檢查可見性、組內規範、branch protection及即時遠端狀態，有衝突交由學生決定；不用force或繞過限制。Push後核對GitHub實際提交。cached origin/main不代替即時證據。
8. 學生完成審查、另存正式副本及Commit／Push後，仍須另行授權ATER-3.2。本輪不選案例里或讀事故。
''')
 excluded_top={'updated_directional_proxy_qualification.csv':'Contains complete saved source cell/value strata, not necessary for public incremental summary; controlled backup/manual source-rights review',
  'motorcycle_supplement_review.csv':'Contains raw cell/value readback; keep controlled evidence, summarized before/after is sufficient for initial Git review',
  'village_segment_traffic_activity_long.csv':'Large per-source lineages and repeated source values; controlled backup; publish only after explicit data review',
  'source_field_whitelist_addendum.json':'Local source-control evidence; retained in package, no automatic publication',
  'protection_baseline.json':'Local verification controls; retained locally',
  'output_manifest.json':'Local full new-package seal; future published subset requires separate subset seal, not copying this full seal as complete public coverage'}
 review=[];allow=[];destroot=Path('finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1')
 # Only currently complete incremental artifacts. Plan files and seal are not self-hashed in their own allowlist.
 files=[p for p in OUT.rglob('*') if p.is_file() and 'runtime' not in p.relative_to(OUT).parts]
 for p in sorted(files):
  rel=p.relative_to(OUT).as_posix();ext=p.suffix.lower();reason='';category='A' if ext in ['.py','.md'] or p.name in ['ATER_3_1_Eligibility_Protocol.json','source_input_pins.json','independent_verification.json','processing_attempt_log.json','git_preflight.json','output_schema_registry.json'] else 'B'
  if rel.startswith('evidence/') or p.name in excluded_top:status='HOLD_CONTROLLED_BACKUP';reason=excluded_top.get(p.name,'Original Way/Node/geometry or raw/source audit evidence; no automatic public export')
  elif rel.startswith('figures/') or ext=='.ipynb' or ext=='.csv':status='PROPOSED_MANUAL_REVIEW';reason='Derived traffic qualification or attributed figure; manual publication/licensing review required'
  else:status='PROPOSED_MANUAL_REVIEW';reason='Research method/protocol/report/code; preserve exact source bytes and provenance'
  risks=[]
  if p.stat().st_size>5*1024**2:risks.append('SINGLE_FILE_GT5MiB_REVIEW')
  text=''
  if ext in ['.py','.md','.json','.csv','.ipynb']:text=p.read_text(encoding='utf-8-sig')
  if re.search(r'[A-Za-z]:[\\/]Users[\\/]',text):risks.append('LOCAL_USER_ABSOLUTE_PATH')
  if re.search(r'(?i)(?:api_key|access_token|secret_key|password)\s*[=:]\s*[\"\x27][A-Za-z0-9_\-]{16,}',text):risks.append('POSSIBLE_CREDENTIAL_ASSIGNMENT')
  if risks and any(x!='SINGLE_FILE_GT5MiB_REVIEW' for x in risks):status='HOLD_PRIVACY_REVIEW'
  row={'source_relative_path':rel,'restore_relative_path':(Path('data/temp/arterial_traffic_exposure_3_1')/rel).as_posix(),'proposed_archive_relative_path':(destroot/rel).as_posix(),'classification':category,'publication_status':status,'bytes':p.stat().st_size,'sha256':sha(p),'reason':reason,'risks':risks,'official_copy_created':False,'git_staged':False,'raw_data_or_OSM_rights':'Existing source attribution and ODbL review; no new release authorization'}
  review.append(row)
  if status=='PROPOSED_MANUAL_REVIEW':allow.append(row)
 table('proposed_git_archive_allowlist.csv',allow);table('incremental_publication_review.csv',review)
 table('replay_path_mapping.csv',[{'archive_path':r['proposed_archive_relative_path'],'restore_path':r['restore_relative_path'],'sha256':r['sha256'],'copy_executed':False} for r in allow])
 save('evidence/publication_plan_complete.json',{'created':NOW,'proposed_files':len(allow),'proposed_bytes':sum(r['bytes'] for r in allow),'held_files':len(review)-len(allow),'official_copies_created':0,'git_mutations':0,'scan_limit':'Heuristic text/credential/path scan and manual rights gates; no guarantee of public release permission','self_reference_exclusions':['plan CSVs themselves','output_manifest.json','runtime']})
 print(load(OUT/'evidence/publication_plan_complete.json'))

if __name__=='__main__':main()
