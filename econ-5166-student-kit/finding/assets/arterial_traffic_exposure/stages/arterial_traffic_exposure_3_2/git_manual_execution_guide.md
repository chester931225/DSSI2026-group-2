# 後續學生增量Git指南 — ATER-3.2提案，尚未正式封存

本輪成果只在ignored data/temp/arterial_traffic_exposure_3_2/，沒有正式副本、Stage、Commit或Push；不要直接git add temp或修改ignore。

1. 先由ChatGPT與學生審查Completion Report、Review Notebook、最終驗證、原A1精確AM補充、全部限制及proposed_git_archive_allowlist.csv／incremental_publication_review.csv。欄位包含事故／模型彙整不代表可自動公開，私人Repository亦需審查。
2. 研究接受後，另授權ATER-3.2A選擇性複製至finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_2/。HOLD完整長表／source arrays／原件／初版留本機；若需精簡，逐欄投影保存全部觀測、原SHA及完整規則，不重判資格。
3. 3.2A另建subset manifest、來源SHA／副本SHA／預期Git blobOID／payload及新白名單。不得以本輪提案當作已建立副本、提交或Push的證據，亦不得覆寫原full seal。
4. 學生在VS Code核對main、目前HEAD與遠端／組內規範，只手動Stage3.2A實際白名單，檢查Staged Changes與實際blob。不要git add .，不加入事故個體、工作簿、照片、GIS/PBF、runtime、原始來源、HOLD、PROJECT或其他研究變更。
5. 由學生Commit並Push origin/main；若有別人正常提交／衝突／保護規則，先查明，不reset、stash、force push或繞過保護。AI不Stage／Commit／Push／Pull／Merge或改branch。
6. 提交後核對實際commit支持的檔案；Push後核對GitHub分支成員關係。cached origin/main、本機乾淨或預期OID都不是即時Push證據。

建議Commit Message：feat(ater): integrate village environment accident and traffic activity evidence

本輪開始已確認4ec0ec3在origin/main；本輪新3.2成果仍待研究審查與3.2A授權，不宣稱已Git封存。不自動進入3.3、選6–8里或執行ATER4。正式87%，P21 STOP。
