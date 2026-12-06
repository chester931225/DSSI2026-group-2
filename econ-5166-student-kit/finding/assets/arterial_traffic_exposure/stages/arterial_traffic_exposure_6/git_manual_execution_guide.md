# 學生手動Git與後續封存指南 — ATER-4／5／6

本輪只交研究及封存提案，沒有正式副本、subset、預期blob、Stage、Commit或Push。不可直接Stage整個data/temp。

1. 先驗收三份Completion、ATER-6整合報告、20問答、反向證據、CRS／方向／全部涉及限制及6的空間完整性補充。技術PASS不等於研究接受。
2. 按proposed_publication_review逐檔審查；小計數里級表、Notebook內嵌表／圖亦待隱私及既有權利規範審查。HOLD事件鍵、事故點／日期、逐事件分類、Node／Way證據、歷史草稿、來源捕捉及runtime。私人repo不豁免。
3. 接受後另行授權精簡增量封存。依來源SHA選擇性複製，不搬移／刪除原件、不改程式或舊seal。保留原4／5seal、6 core／outer seal、3筆近30m補充及全8339候選的本機依賴。正式subset須新建，不冒充原full seal。
4. 未來正式副本須另列original_research_sha256、local_archive_sha256、expected_git_blob_oid及expected_blob_payload_sha256。現在的提案不冒充這些尚不存在的副本／提交。保持main及現有ignore／attributes／autocrlf。
5. 學生檢查main／HEAD及其他組員變更，只Stage未來實際驗證白名單，檢視diff與blob後自行Commit及Push origin/main。不git add .，不force push、不reset／stash清除別人工作。即時遠端變動由學生檢查，不以cached ref當Push證據。
6. 完整原始資料另做受控獨立備份並核SHA；OneDrive同步不等於獨立備份，不能保證刪除／覆寫後可復原。研究程式需精確兄弟來源結構與原環境，單獨clone公開子集無法保證重播。

正式87%，P21 STOP。等待ChatGPT及學生完整研究審查；不自動正式封存或新增研究。
