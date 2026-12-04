# Unit7.1 — Research Design

2026-12-03；Mode A；技術完成待學生審查；正式進度75%。

學生已接受Chapter6的Orange限制並有條件驗收，結束空間推論方法搜尋；原174個有效Model ID、222次真實嘗試、14,000 MC及11項正式NA保持。Roadmap4.0將0–6章配置75%、第7章15%、第8／9章各5%；舊88%為歷史配置，不是撤回成果。本輪完成不自動分配7.1–7.3權重或人工驗收。正式中英文題目保持，新聚焦題目只供Chapter8審查。

新研究是受前序結果啟發的聚焦探索延伸，並非原研究預註冊。FRQ1–4依序問JF額外資訊、四負擔尺度、位置件數與比例、定義／年度／區域反證。RD為原effective L/A；MR為原六類major effective L/同一L；JF為原普通Node J/相容inclusive L。原15道路類別及motorway、motorway_link、primary、primary_link、trunk、trunk_link六類保持。原／相容路長最大相對差約1.01e-13，僅儲存精度，無須新增重複長度模型；不能外推成一般邊界政策恆等。J+U不是路口真值上界；相容分母恆等式只在相同L與A成立。

456里、12區、兩年912列；44,212筆原S0事故中，位置有效44,197=路口26,899+非路口17,298，未知15獨立保留。受傷觀測和58,663、受傷有效事故44,211分開。2024位置有效21,914、未知6；2025有效22,283、未知9。原A8、TL10、日×里與source key逐列核對；當次時間皆有效，不能推論所有來源永遠相同。未因碰撞類型篩位置分母。合法count零值保留；2025的零位置分母只在fraction排除，count仍456里。原分類包含路口附近，沒有把事故配對到OSM Node。

六個X設計均滿秩；JF加自由logA最大連續VIF5.867998，無自由A為2.990379。原五X、行政區與高leverage里保留。JF與RD r=.471454、rho=.421067，不代表獨立測量。事前以同區、五控制z距離≤2的最多10鄰里、至少8鄰里及兩JF端點皆在局部區間定義支持；131里、11區支持P25=6.177314至P75=9.580224（IQR3.402910），只在這131里標準化。JF+1局部區間支持257/456；全樣本AME為局部導數，不能當全市可行介入。此操作性區間不證明joint positivity。

十份研究契約、73規格、數值門檻、支持、預算與停止條件均在首個模型前封存。原7個基準／fraction精確比對sample、X、response、FE、weights及offset後重用；bridge0、長度敏感度0有明確不適用理由。模型控制原人口三項、RD、MR及原區碼FE；full sample參照63000010，LODO依保留區碼重定參照但不改投影。Count工作權重為1，own denominator與offset分開。PPML先查正計數列滿參數秩的有限解充分條件；原score/W≤1e-7、H最小值/W>1e-10、condition<1e12、|θ|≤25等門檻不變。



完整整合報告：`report/chapter7_batch1_completion_report.md`。正式推論NA；本批次交付後STOP，不自動進入7.4。


## 最終實際執行與獨立核對

| path                                                                                   | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   fit_calls |   new_covariance |   MC_calls |   bootstrap_draws | original_environment_ACL_security_changes   | Full_Mode_B_verified   |
|:---------------------------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------:|-----------------:|-----------:|------------------:|:--------------------------------------------|:-----------------------|
| data/code/prepare_chapter7_focused_analysis.ipynb                                      | True           | DSSI Urban Crash |            6 |     0 |        0 |   4.31751 | a465536a8ae7d61927c7687fc004c0d7d41f8423be6e0d198667058d78d59a20 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb | True           | DSSI Urban Crash |            4 |     0 |        0 |   3.50498 | 45b8c39060fb38b907a8761480af9675f3f639d77d452db28e504360a0bc46b5 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_focused_road_network_research_design.ipynb                              | True           | DSSI Urban Crash |           19 |     7 |        0 |   4.27338 | 169215ce1097694cbc380075772fc9da97bd7a0281945396c66147275349801b | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_road_network_structure_accident_burden.ipynb                            | True           | DSSI Urban Crash |           17 |     6 |        0 |   3.41739 | 1db3f2e235ec1b31bc71d4db378a9feda61a357e4b508c1a7639483ee9f52e24 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_intersection_nonintersection_accident_burden.ipynb                      | True           | DSSI Urban Crash |           23 |     9 |        0 |   3.5014  | 10711a29cbb62fb05c19ba45c82376c7c0804d0aea3622fcb882281a69610e09 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |

獨立核對合計1,025,392項斷言與逐格計數比較（含原333,336日×里×3欄的1,000,008個計數格），73組新模型保存值與7個原結果精確重用核對通過；4,959前序檔及283個I15歷史expected逐項核對。24個純政策拒絕情境、9個獨立無擬合資料domain拒絕案例；未執行禁止操作。5份Notebook皆乾淨review，0error、22PNG、fit0，原模型／嘗試ledger逐檔未變。

原擬合payload的count own_N為單位工作placeholder，不能當觀測分母或暴露；每模型另封存具名位置／受傷有效分母、觀測期間、面積與CMR解析轉換梯度的companion，詳`chapter7_future_denominator_payload_registry.csv`。新model npz與原Ledger未因此改寫。

先前圖形字型快取權限提示未造成圖或模型失敗；最終繪圖以本輪process暫存字型快取及Microsoft JhengHei／DejaVu Sans fallback完成。原套件、環境、ACL與安全設定變更0。ModeA本機saved-output可核對，FullModeB未驗證。

|   number | criterion                           | status         | evidence                                                                                                                    | qualification                                                                    |
|---------:|:------------------------------------|:---------------|:----------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------|
|        1 | 正確接續 Unit 6.5B                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        2 | 正確記錄學生 Chapter 6 驗收         | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        3 | 新版 Roadmap 正確生效               | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        4 | 正式研究進度為75%                   | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        5 | 原研究架構及歷史紀錄保留            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        6 | 原174模型完整保護                   | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        7 | 原11項正式推論保持 NA               | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        8 | 新研究問題明確定義                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        9 | 道路環境變數來源正確                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       10 | 道路長度口徑完整核對                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       11 | J/L 定義正確                        | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 原普通OSM Node／inclusive道路km，非實體路口真值；沒有新增地面驗證。              |
|       12 | J+U/L 定義正確                      | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | J+U為替代測量，非真值上界；七模型敏感度如實保留。                                |
|       13 | 道路變數共同支持度審查              | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 只有131里11區支持凍結兩端點，操作區間不證明joint positivity；JF+1支持257里。     |
|       14 | 共線性及有效設計審查                | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 六X設計滿秩及VIF已核對，不代表模型／推論資格自動成立。                           |
|       15 | 原事故總數完整核對                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       16 | 原有效受傷分母完整核對              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       17 | 位置有效事故分母正確                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       18 | 路口與非路口分類互斥                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       19 | 位置有效事故數加總正確              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       20 | 未知位置未任意歸類                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       21 | 合法零值處理                        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       22 | 新模型研究契約事前凍結              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       23 | 模型預算事前凍結                    | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       24 | 原基準模型優先重用                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       25 | 四項事故負擔模型完成或具明確阻礙    | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       26 | 三項位置 Count 模型完成或具明確阻礙 | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       27 | 新模型數值資格完整                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       28 | CMR 計算正確                        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       29 | AME 計算及單位正確                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       30 | 基準與拓樸模型比較口徑一致          | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       31 | Count–Composition Bridge 正確       | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 不同count與fraction投影／自由面積及權重目標不同；跨模型差異未正式檢定。          |
|       32 | 不強迫獨立模型滿足加總恆等式        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       33 | J+U 敏感度完成或合理暫緩            | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 七JU通過數值但O幅度明顯敏感，不宣稱完全穩健；長度模型因僅浮點差而NotApplicable。 |
|       34 | 年度比較完成或具明確阻礙            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       35 | LODO 完成或具明確阻礙               | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       36 | 研究反證完整保留                    | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | O刪北投反向、JU幅度增大；MR fraction僅7/12同向，全部保留。                       |
|       37 | 未合格推論不當作正式結果            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 正式推論仍Blocked；本項Pass只表示NA處理與禁止顯著性敘事正確，沒有正式檢定成功。  |
|       38 | 未進行因果或暴露風險宣稱            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       39 | 時間推論交接完成                    | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 只交接完整score／H／梯度／分母；7.7未驗證、bootstrap0。                          |
|       40 | 海報候選成果完成                    | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 最多四候選，不是正式Finding或最終海報。                                          |
|       41 | 正式 Notebook 乾淨執行              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       42 | 新模型擬合預算合法                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       43 | 獨立驗證及 Manifest 完整            | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | ModeA獨立數值／來源／保護及manifest；FullModeB／跨機器未驗證。                   |
|       44 | 未提前執行7.4–7.8                   | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       45 | 未核准新 Finding，Git 零寫入        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |

45項為技術與限制處理矩陣；正式推論另為Blocked，人工驗收Pending。


本批次Manifest SHA-256：`a74365bfa7a9bf0c9bbd72034d8c52cc407e3f348e2aa0bc6b92fa377825183a`；736份逐檔bytes／SHA。Checkpoint P17，completed_pending_student_review；正式75%，STOP。
