# Chapter 6 saved-result delivery

此資料夾保存171核心＋3拓樸模型的實際一次估計結果、16次人工嘗試歷史（原8失敗＋明示新增8）、分開的數值／實質推論資格，以及完整失敗與反證。

主要入口為`chapter6_final_student_decision_handoff.json`、`chapter6_batch_checkpoint.json`、`delivery_manifest.json`與`postseal_final_verification.json`。最終完成須同時有B27及逐檔封存核對marker；若封存中斷，不能只憑未完成的敘述檔認定交付成功。B27後STOP，不開始Chapter7或自行重估。

`models/`每個ID的NPZ保存X、response、weights、offset、theta、逐里score、完整H、prediction、residual、原量綱轉換及ID順序；JSON含實際樣本與數值資格。另檔保存完整AME Jacobian、逐里sample及效果。PPML的`own_N`歷史陣列為單位工作權重placeholder，不是binomial trials或有效事故N；實際offset原分母直接從pinned來源保存在sample CSV與明確metadata，不從四捨五入比率反推。計數不適用的分母平均AME保留NA。

`count_provenance_history/`、`gate_history/`及原8次失敗紀錄保留修正前版本。歷史partial／gate Manifest綁定當時版本，**目前成果以最終delivery_manifest為準**；不能將歷史SHA期待直接套到本輪合法修訂的交付檔。

`covariance/`保存36份實算矩陣（32數值合法、4cluster rank不足）及32份Delta算式，另外27個父模型不合格位置如實Blocked。沒有因矩陣可算就提供正式推論。`primary11_Wald_Holm.csv`的11個實測p／adjusted-p皆NA；內部placeholder1不是實測p。

正式Notebook只讀保存檔、核對SHA並展示實際結果；review fit0。完整執行程式在`finding/chapter6_batch_*.py`，原Helper在`finding/association_methods/`。擬合必須先有精確ID及預算Ledger紀錄；已完成結果核對SHA後重用，失敗或中斷嘗試不能改名免費重跑。原171＋4上限保持，未使用的拓樸1次不能轉給其他模型。

數值／來源獨立驗證程式為`chapter6_batch_verify.py`及`chapter6_batch_final_verify.py`，不呼叫optimizer或生產數值Helper自證。ModeA saved-file本機驗證；FullModeB／跨機器未驗證，原ZIP與來源權利限制保持。不得重設Ledger、修改原expected pins或用新觀測baseline取代歷史預期。

完整研究解讀見`report/taipei-chapter6-association-batch-completion.md`與三份單元報告。主要負擔與正式推論仍受阻；技術範圍已交付不等於所有方法成功或人工驗收。正式已驗收進度74%，新Finding／Chapter7／Git寫入均未授權。
