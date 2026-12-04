# 逐研究單元增量工作流程

學生本輪決策沿用main及origin/main；不建立feature branch。不修改AGENTS、PROJECT或.gitignore。

學生授權子單元 → 獨立temp目錄有限處理 → 研究成果／Completion Report → 技術驗證 → ChatGPT與學生審查 → 只審新增檔案的發布資格 → 建立選擇性正式封存副本與新subset身分 → 學生驗收 → 學生手動Stage／Commit → 確認發布／遠端限制後由學生Push → 另授權下一單元。

不得把全歷史資產盤點當每單元必跑程序。原始資料、先前seal及失敗不改；程序／封存若需遮蔽，以新SHA衍生版追溯。對來源、程式、資料、Notebook、圖像僅做當次必要檢查，HOLD項不必阻塞其他已審成果。

Git寫入由學生在VS Code操作。Codex可產製與驗證本機新成果、列白名單及建議訊息，不能代stage、commit、push、pull、切分支、merge、reset、stash、clean或繞過保護。沒有遠端證據時只記「待提交」，不能把cached origin/main當已push。

建議本基準提交訊息：`feat(ater): archive traffic exposure baseline through ATER-2C`。只stage白名單，不使用git add .或force push；不得stage data/temp、原始來源、照片、runtime、未審檔案或其他研究變更。

ATER-3.1、3.2、3.3、3.4及後續事故配對／分析仍須分次學生授權。此次沒有選案例里，正式87%、P21 STOP不變。
