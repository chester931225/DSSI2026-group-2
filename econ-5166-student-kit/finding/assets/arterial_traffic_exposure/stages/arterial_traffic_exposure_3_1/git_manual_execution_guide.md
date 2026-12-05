# ATER-3.1學生手動增量封存指南

本輪僅提案；Codex未複製至正式區、Stage、Commit、Push、Pull或其他Git寫入。正式87%，P21STOP。

1. 審查完成報告、非整數來源限制、指標方法、Q資格、依賴、獨立驗證及proposed_git_archive_allowlist.csv。白名單是人工審查上限，不是已授權公開。
2. 確認基準main／HEAD及遠端變動；本輪preflight曾用唯讀ls-remote確認基準提交5d2e331，但之後遠端仍可能變。不得reset、stash、清除其他成員變更或force push。
3. ChatGPT及學生審查通過後，另行授權並選擇性複製到提案stage路徑，保留原temp，先檢查目的檔不存在不同內容，不搬移或覆寫舊成果。現在沒有執行此步。
4. 沿用原增量模式，手動在VS Code逐檔Stage已接受的新副本；不要git add .，不追蹤整個data/temp，不改ignore。HOLD原格／GIS／runtime及未審證據不可一起Stage。保留來源SHA與新子集seal，換行正規化須另記，不能改舊expected。
5. 檢查Staged Changes沒有本機使用者路徑、憑證、原始影像、事故逐筆或其他研究變更。未具名完整來源的子集不是完整備份；原始來源仍需受控獨立保存。
6. 學生Commit，建議訊息：feat(ater): define traffic activity indicators and village eligibility。記錄實際提交與支持內容；不得將尚未複製或提交的提案稱為已封存。
7. 學生Push前檢查可見性、組內規範、branch protection及即時遠端狀態，有衝突交由學生決定；不用force或繞過限制。Push後核對GitHub實際提交。cached origin/main不代替即時證據。
8. 學生完成審查、另存正式副本及Commit／Push後，仍須另行授權ATER-3.2。本輪不選案例里或讀事故。
