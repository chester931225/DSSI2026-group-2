# arterial_traffic_exposure_6ra 正式增量封存

現行研究入口：[6RA最終接受指南](../arterial_traffic_exposure_6ra/CURRENT_ACCEPTED_FINAL_RESEARCH_GUIDE.md) → [6R修訂整合](../arterial_traffic_exposure_6r/ATER_6R_Final_Integrated_Research_Report.md) → 4R／5R → 原4／5／6 → 3.4R已接受七里及前期宏觀。原PROPOSED、原F06 ILLUSTRATIVE及Pending是歷史快照；現行F06為MIXED_EVIDENCE，由6RA新接受記錄決定，不回寫歷史文件。

原件、程式、報告、失敗／修訂及保存結果Notebook均維持原bytes；新支援與來源映射另列。原output_manifest是完整本機來源的歷史seal，部分成員HOLD，不能拿它冒充本公開子集。此stage真正可核對成員由archive_subset_manifest.json限定（排除自身及6RA joint）；verify_archive_subset.py只做唯讀bytes檢查。

六階段及6RA共同封存見6RA archive_joint_subset_manifest.json與verify_joint_archive_subset.py；joint包含七份subset及三份現行導航，排除自身。診斷目錄data/temp/arterial_traffic_exposure_6ra/另有最終allowlist、預期blob、獨立驗證、Completion及outer seal；它們在joint完成後產生，未假稱早期seal已包含。封存狀態以最後獨立驗證為準，不是Commit／Push證據。

[路徑與重現限制](REPLAY_PATH_MAPPING.md)、[來源及權利](LICENSE_AND_SOURCE_NOTICES.md)、[來源映射](ARCHIVAL_SOURCE_MAP.csv)。逐事故／鍵／精確時地與大型原證據HOLD；舊文連結缺檔須回到受控完整原件。研究EMPIRICAL_RESEARCH_ACCEPTED_AND_CLOSED，正式87%、P21 STOP、Yellow/B/Orange保持；學生依精確allowlist手動Stage／Commit／Push，本輪未Git寫入。
