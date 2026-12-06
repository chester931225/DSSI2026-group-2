# 學生手動Git指引 — ATER-6RA

本次完整白名單預期549檔：546新增、3份授權導航修改、0刪除。最終權威清冊在econ-5166-student-kit/data/temp/arterial_traffic_exposure_6ra/final_git_archive_allowlist.csv，Git預期身分另見archive_git_blob_expectations.csv及git_stage_allowlist.txt。只有所有獨立驗證PASS才具手動提交資格；封存不等於已Commit或Push。

1. 先閱讀同診斷目錄ATER_6RA_Completion_Report.md、archive_verification.json及正式CURRENT_ACCEPTED_FINAL_RESEARCH_GUIDE.md。確認branch main、HEAD及其他同學變更，使用VS Code Source Control展開新七stage與3份導航。不得Stage整個data/temp、HOLD、其他組員或白名單以外檔案，不使用全Repo全部暫存。
2. 對照git_stage_allowlist.txt逐檔或只對已確認完全等同白名單的七個新stage資料夾按「+」，另暫存3份列出的導航；Source Control資料夾折疊不代表只有一檔。所有Git寫入由學生手動。若有未知變更不reset、stash、強清或切分支。
3. 審查Staged Changes：精確549路徑、546新增、3修改、0刪除、無衝突，逐份導航只追加，無其他資料。使用唯讀git diff --cached --name-status及git diff --cached --stat輔助，任何缺少／多出先停。
4. 在Repo根使用原Python環境執行下列唯讀驗證器，核對staged paths與實際index blob；不能只看工作檔SHA，也不能忽略CRLF→LF。沒有PASS不提交。

```powershell
& 'econ-5166-student-kit/.venv/Scripts/python.exe' -B 'econ-5166-student-kit/finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_6ra/verify_student_git_identity.py' --allowlist 'econ-5166-student-kit/data/temp/arterial_traffic_exposure_6ra/final_git_archive_allowlist.csv' --mode staged
```

5. VS Code手動Commit，建議訊息：feat(ater): finalize research acceptance and archive micro-level analyses。不要修改Git設定、ignore或attributes。Commit後以同一唯讀驗證器改--mode commit --commit HEAD核實實際commit完整paths與blob，另用git log -1及git show --stat確認SHA、訊息及變更數。
6. 確認本機commit無誤且沒有未知遠端差異後，由學生手動Push origin/main；若拒絕或遠端有組員合法提交，先保留差異並釐清，不force push、pull／merge或改歷史。
7. Push完成後可唯讀git rev-parse HEAD、git ls-remote origin refs/heads/main核對當時實際遠端，並git status --short核對工作區。cached origin/main不能替代即時查詢。若HEAD不是剛才commit須確認祖先／blob，不捏造新commit。可再要求限定提交後唯讀驗證，這不是新實證研究。

本輪未執行Git寫入、Stage／Commit／Push、fetch／pull／merge；實際commit／remote欄保持空。共同seal只驗新bytes與舊正式baseline；Git行尾預期與實際提交分開。完整事件／時地／GIS／工作簿／照片留本機，clone非完整重播或獨立備份。正式87%、P21 STOP、Yellow/B/Orange不改；不開始正式報告或簡報。


v2補充：現行共同驗證入口為CURRENT_ARCHIVAL_STATUS_V2.md及verify_joint_archive_subset_v2.py。原544檔指南與v1 seals保留歷史，不改原expected；本指南使用549檔現行白名單。
