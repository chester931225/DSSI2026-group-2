# ATER-3.1B：候選涵蓋缺口評估

先讀[完整報告](ATER_3_1B_Candidate_Coverage_Assessment.md)；本輪只有描述性診斷，未執行補強或選里。

- `assessment_protocol.json`、`source_input_pins.json`：事前規則與逐檔欄位白名單。
- `district_coverage_audit.csv`、`village_environment_*`、`environmental_coverage_gap_registry.csv`：456／104／352、共同分位與尾端缺口。
- `q6_*`：原Q6身份、9去重里對、40範圍及88既存版本表達；不是獨立樣本。
- `unreviewed_road_reinforcement_candidates.csv`、`district_specific_saved_endpoint_pairs.csv`：原metadata候選，沒有新增資格。
- `targeted_reinforcement_options.csv`、`reinforcement_decision_matrix.csv`：供人工選擇的成本與限制，不是新執行授權。
- `figure_registry.csv`、`figures/`、`ATER3_1B_Review.ipynb`：只讀保存結果審閱。
- `independent_verification.json`、`output_manifest.json`：本輪技術核對與新seal，不覆蓋歷史。

CSV UTF-8 BOM，清單／字典為JSON；未知留空。零候選是固定Pilot紀錄，非真實無流量。Q2／Q6資格與圖上分位Q1–Q5是不同概念。分位零值列重疊，結構空組NA；不可自行加總。所有原始來源不在本包；依pins恢復兄弟目錄，重建須獨立副本，不呼叫原producer。

正式87%，P21 STOP。等待學生決定，不自動補強或進入ATER-3.2。
