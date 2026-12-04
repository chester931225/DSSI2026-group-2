# Chapter7 Batch2 三分鐘摘要

本批次已完成Unit7.4–7.5完整T5、平日週末及時間×位置六項研究規格，47個獨立PPML區塊與3次小型人工方法測試皆通過原數值門檻，沒有失敗或修復。道路密度與事故負擔的正向條件關聯遍及五時段及路口／非路口；晚尖峰相對百分比較大，日間則因基準件數較多而有較大絕對負擔。J/L提供較明確的路口補充資訊，非路口晚間及深夜的主值略負，但J+U與年度比較出現轉向，不能形成穩定的保護或風險敘事。主要道路比例在深夜的相對關聯較大，仍須保留原比例研究刪區反證。計數導出比例與原fraction模型目標及自由面積規格不同；先前約0.80pp上限與1.65pp之差已據原參數解釋。建議結束主要實證模型擴充，將道路量、位置補充、相對與絕對尺度整合為有限海報主軸。固定道路快照、無交通暴露與尚未建立的可靠推論限制保持，正式SE、CI與p均NA。正式進度83%，87%待學生驗收；7.6以後僅交接未執行。

| category   |   children_ratio |   elderly_ratio |   junction_frequency |   osm_major_road_ratio |   osm_road_density |   population_density |
|:-----------|-----------------:|----------------:|---------------------:|-----------------------:|-------------------:|---------------------:|
| T1         |          1.1699  |        0.911787 |              1.03018 |                1.08925 |            1.28293 |             0.810299 |
| T2         |          1.19216 |        1.12876  |              1.03688 |                1.07139 |            1.29031 |             0.813855 |
| T3         |          1.26889 |        1.17239  |              1.03745 |                1.09536 |            1.35128 |             0.785751 |
| T4         |          1.19153 |        1.0559   |              1.01514 |                1.04557 |            1.29775 |             0.806767 |
| T5         |          1.11685 |        1.18248  |              1.00639 |                1.12724 |            1.29508 |             0.848082 |

主要限制：JF非路口四格轉向、原fraction目標及模型規格有別、正式推論NA。建議結束主要擴充，待學生選有限案例／推論工作。


## 最終實際乾淨執行與獨立驗證

| path                                                                                        | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   fit_calls |   covariance_calls |   MC_calls |   bootstrap_draws | original_environment_ACL_security_changes   | Full_Mode_B_verified   |
|:--------------------------------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------:|-------------------:|-----------:|------------------:|:--------------------------------------------|:-----------------------|
| data/code/prepare_chapter7_temporal_joint_datasets.ipynb                                    | True           | DSSI Urban Crash |            6 |     0 |        0 |   4.65275 | 6e57621649b9e8869cba03c1c2e4d8210d718cd034f70b91253704dad972ee17 | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |
| data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb | True           | DSSI Urban Crash |            4 |     0 |        0 |   4.17773 | a2f3ddaf61f591e0e564624f601d3ed6b42c1c653c965aa9073d1da76c1f98ae | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_temporal_accident_burden.ipynb                                               | True           | DSSI Urban Crash |           20 |     7 |        0 |   3.32028 | 912cbccba112c85e2104cecb576ebefaee972c1fdf2cb41d42977d349e7b7c6e | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_joint_spatiotemporal_accident_burden.ipynb                                   | True           | DSSI Urban Crash |           27 |    11 |        0 |   3.29809 | 3b8a412574f2c86adfbe43da9aca9a8e9e0bf7f7fa1ff798f0eb1832446074c8 | Mode A saved-output review |           0 |                  0 |          0 |                 0 | False                                       | False                  |

獨立核對93,509項斷言，另逐格比較原事件重建的9,000,072個日×里計數格，合計9,093,581項通過。保護5,704份起始檔及736筆Batch1歷史expected；PROJECT為唯一有紀錄例外，還原兩現行列及本輪追加後原bytes一致。47區塊score／H／CMR／AME／FD與所有組成參數梯度另以獨立式核對，沒有重叫生產求解器自證。

四份Notebook皆乾淨ModeA，18PNG、0error；review前後所有模型、人工結果及嘗試ledger的SHA完全一致，新增擬合0。19項純政策拒絕情境與5項無擬合invalid-block拒絕案例；其中score以456獨立區塊正規化，不容許用4560稀釋誤差。

資料producer初次有list括號語法錯誤，執行前即停止，修正後一次正式產出；數值模型未受影響。獨立Validator初次讀registry的`array`欄遇Pandas Series屬性同名衝突，改用明確key後通過；沒有因此重擬或改模型。Pandas round_trip／日期舊API的棄用提示保留，未升降套件。

ModeA為本機saved-output驗證，FullModeB／跨機器未完整驗證；原ZIP、資料權利與Windows kernel依賴保持。沒有新外部來源、原環境／ACL／安全變更。

|   number | criterion                         | status         | evidence                                                                                                                       | qualification                                                                             |
|---------:|:----------------------------------|:---------------|:-------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------|
|        1 | 正確接續 Batch 1 P17              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        2 | 正確記錄學生驗收                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        3 | 正式進度更新至83%                 | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        4 | 原 Chapter 6 成果完整保持         | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        5 | 原 Batch 1 成果完整保持           | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        6 | Count–Composition Bridge 完整核對 | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 原count-share AME.738713pp與fraction1.651481pp，局部界.796138pp；目標／規格不同，不重擬。 |
|        7 | 原131里共同支持區域完整保持       | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 原131里11區集合原樣；與456環境不同，不無條件外推。                                        |
|        8 | 前序模型重新擬合為0               | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|        9 | T5 分類正確                       | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       10 | Weekday／Weekend 定義正確         | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       11 | 日曆日數正確                      | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       12 | 完整事故數加總正確                | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       13 | TL10 分類正確                     | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       14 | 時間與位置邊際加總正確            | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       15 | 未知位置事故獨立保留              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       16 | T5 與 TL10 分母差異完整揭露       | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       17 | 稀疏性診斷完整                    | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | pooled／annual及J/JU完整稀疏診斷；positiveN>=2q僅操作閘門，非推論充分條件。               |
|       18 | 設計矩陣及參數規模正確            | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | T5 95／WD2 38／TL10 190參數；區塊估計47次，不當47規格或4560獨立里。                       |
|       19 | 合法零值完整保持                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       20 | 分類縮減規則事前確定              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 完整分類均通過；唯一預定三時段／六聯合fallback未啟用，沒有結果導向改分類。                |
|       21 | 六項研究規格事前凍結              | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       22 | 模型預算合法                      | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       23 | 人工方法驗證完整                  | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 3個小型人工PPML驗證，原求解器不改；無新堆疊optimizer，等價性以可分離算式核對。            |
|       24 | 各參數區塊數值資格完整            | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       25 | T5 計數模型完成或合法受阻         | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       26 | 平日週末模型完成或合法受阻        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       27 | TL10 主要模型完成或合法受阻       | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       28 | J+U 測量比較完成或合法受阻        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       29 | 2024年度反證完整                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       30 | 2025年度反證完整                  | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       31 | CMR 計算正確                      | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       32 | AME 與精確有限差分正確區分        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       33 | 日曆時間標準化正確                | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       34 | 跨類別相對關聯比較正確            | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | R=exp(θI−θO)為點估計比較，未做正式差異檢定。                                              |
|       35 | Count-derived composition 正確    | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 條件count均值之比，非直接fraction期望；四分母保持。                                       |
|       36 | 完整組成梯度加總限制正確          | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       37 | 不同模型加總差異完整保留          | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       38 | 相對及絕對事故負擔完整比較        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       39 | 原研究反證完整保留                | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 原北投／MR fraction反證保留；本次JF四非路口格定義或年度轉向，不宣稱完全穩健。             |
|       40 | 無未合格正式推論或因果宣稱        | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 正式推論仍Blocked；此項Pass指正確保留NA並限制解讀，不代表取得推論資格。                   |
|       41 | 海報候選研究價值審查完成          | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 四新增候選整合為四區塊，未核准Finding或最終海報。                                         |
|       42 | Unit 7.6、7.7 交接完成            | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 只保存X-only案例規則及有限7.7成本／校準提案；沒有執行案例或bootstrap。                    |
|       43 | Notebook 乾淨執行                 | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |
|       44 | 獨立驗證及 Manifest 完整          | Qualified pass | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | ModeA獨立來源／數值／保護與seal完成；FullModeB及跨機器未驗證。                            |
|       45 | 未提前執行後續 Unit，Git 零寫入   | Pass           | chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json | 授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。              |

45項為技術及限制處理矩陣；正式推論另為Blocked，學生／教授／全組驗收未自動核准。


正式Manifest SHA-256：`72754149f653e8a886120d7ca6ee00fe61ff79739da144f9fa250f08a24833d9`；489份逐檔bytes／SHA。Checkpoint P20，completed_pending_student_review；正式83%，STOP。
