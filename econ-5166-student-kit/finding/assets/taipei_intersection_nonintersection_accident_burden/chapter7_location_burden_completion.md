# Unit7.3 — Intersection & Nonintersection

2026-12-03；Mode A；技術完成待學生審查；正式進度75%。

以下前三欄為條件平均乘數CMR，最後一欄為等里fraction AME（pp）；各增量見變數欄。六個baseline／topology count均數值合格，完整五X比較另CSV。

| Variable       |   位置有效V CMR |   路口I CMR |   非路口O CMR |   路口比例 AME pp |
|:---------------|----------------:|------------:|--------------:|------------------:|
| RD +5 km/km²   |         1.29948 |     1.31317 |       1.28246 |         1.61516   |
| MR +10pp       |         1.0803  |     1.07167 |       1.09031 |         0.0885505 |
| J/L +1 節點/km |         1.03002 |     1.04239 |       1.00972 |         1.65148   |

JF的路口點估計相對較大；兩類件數皆為正，不能把比例上升說成非路口件數必然下降。RD的兩類件數皆正；MR在計數條件平均為正，但等里路口fraction僅+0.088551pp且刪區不穩，不應寫成穩定提高路口比例。跨模型係數大小不同不是正式異質性檢定；計數含自由面積、fraction遵原REG-S3無自由A，估計權重／目標亦不同。

城市觀測事故加權I/V=0.608616；觀測等里比例=0.611319；等里fraction預測=0.611319；等里平均μI/(μI+μO)=0.619410；總預測計數之比=0.608616。均值相近源自不同校準與加權，不能互換估計目標。獨立模型μV−(μI+μO)最大絕對差8.468022件、RMSE1.113862；全市平均差接近零不等於逐里加總成立。本輪沒有強迫獨立模型預測閉合。

J+U替代定義7個規格皆合格：JF與JU對N的CMR為1.030091／1.056263，I為1.042389／1.060675，O為1.009717／1.048001。方向相同但O幅度明顯改變；U與通行標籤／地理集中有關，不能把寬鬆定義當真值或成功確認。每有效事故受傷模型RD在JU後由微正轉微負，對近零效果不作方向強敘事。

8個年度規格與48個LODO均合格。2024／2025 N的JF CMR1.025514／1.034646；I1.041027／1.043745；O1.000674／1.018742；fraction AME1.700355／1.549071pp。原B2/B3快照重複、人口用真年度，不能說道路變化造成年度差異。比例2025為455里，計數456；一年AME與兩年AME不直接當穩定性差值，CMR較可比但仍不同投影。

JF LODO：N AME2.080768–3.578801件、I2.021860–2.989706件、fraction1.374461–1.829040pp，皆12/12同向；O−0.091953–0.664936件，刪北投反向、11/12同向。MR的fraction−0.479447–0.456337pp、僅7/12同向。這些為有限刪區範圍，不是CI，不是預測交叉驗證，不刪不利行政區。七個新主count的原四W Pearson殘差Moran共28描述位置保存，無置換p；殘差相依不因數值合格消失。

本輪73新模型、4小型人工方法測試、失敗0、修復0；全部原數值門檻保持。數值滿秩與正曲率不等於可靠coverage；正式SE／CI／Wald／LR／raw p／Holm p全部NA，無新顯著性家族、MC或bootstrap。完整反證、樣本、逐列score／H與解析AME Jacobian均封存。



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
