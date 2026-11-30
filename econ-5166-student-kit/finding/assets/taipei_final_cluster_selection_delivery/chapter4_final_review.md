# Chapter 4 Final Review — 待學生最終核准

2026-11-30；Mode A。本文件是建議與人工審查包，不是已核准決策。

## 研究目的與方法

維持方案C。Track A以事故A1描述分類、後續Chapter5比較環境與負擔；Track B之Chapter6直接關聯仍未執行。定位為 **Period-specific Descriptive Accident Typology**，非自然離散類型、永久事故型態、個人風險或因果。使用正式S0 Pooled2024–2025、456里及原始事故分子／有效分母；重用固定平滑、StandardScaler及原模型標籤，全程零fit。原題目保留，新題目仍為提案、教授與全組待確認。

## 候選、選模建議與反對證據



| Candidate | Internal quality | Resampling stability | Interpretability | Method sensitivity | Temporal evidence | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| A-M03-K2 | Silhouette 0.125136 | fixed ARI中位0.908772／P5 0.144402 | 較簡潔但合併三群的碰撞／時間差異；Silhouette相近不證明優於K3。 | raw:ARI 0.906；eb:ARI 0.426；weight:ARI 0.020；A2:ARI 0.897；strict:ARI 0.761；T10_fixed:ARI 1.000；S1_fixed_refit:ARI 0.651 | not_evaluated_same_pipeline_and_k | retained_comparison |
| A-M03-K3 | Silhouette 0.124116 | fixed ARI中位0.890092／P5 0.802778 | 三群在時間及碰撞有可解釋組合；保留161/132/163里、20/23方法輪廓方向；以特定期間分類交付。 | raw:ARI 0.903；eb:ARI 0.783；weight:ARI 0.218；A2:ARI 0.853；strict:ARI 0.838；T10_fixed:ARI 0.986；S1_fixed_refit:ARI 0.873；leave_location_out:ARI 0.727 | not_evaluated_same_pipeline_and_k | primary_descriptive |
| A-M03-K8 | Silhouette 0.112529 | fixed ARI中位0.522895／P5 0.390408 | 高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。 | 歷史補充／未新增完整方法分析 | not_evaluated_same_pipeline_and_k | historical_supplementary |
| A-M04-K2 | Silhouette 0.199143 | fixed ARI中位0.935024／P5 0.704519 | 位置面向約占共同未加權BSS四分之三；作路口導向對照，非多面向模型的普遍替代。 | raw:ARI 0.612；eb:ARI 0.991；weight:ARI 0.020；A2:ARI 0.194；strict:ARI 0.349；T10_fixed:ARI 0.991；S1_fixed_refit:ARI 0.974；leave_location_out:ARI 0.026 | not_evaluated_same_pipeline_and_k | location_comparison |
| A-M04-K3 | Silhouette 0.137610 | fixed ARI中位0.852885／P5 0.678089 | 增加第三群仍受權重／路口面向影響；研究目的不優先，保留比較。 | raw:ARI 0.803；eb:ARI 0.685；weight:ARI 0.218；A2:ARI 0.251；strict:ARI 0.361；T10_fixed:ARI 1.000；S1_fixed_refit:ARI 0.695 | not_evaluated_same_pipeline_and_k | retained_comparison |
| B-M03-K2 | Silhouette 0.111044 | fixed ARI中位0.487156／P5 0.015954 | 沿用必要年度比較；抽樣及跨年度成員一致性均較弱。 | raw:ARI 0.227；eb:ARI 0.219；weight:ARI 0.030；A2:ARI 0.672；strict:ARI 0.746；T10_fixed:ARI 0.383；S1_fixed_refit:ARI 0.275 | ARI 0.071038；exact 63.52% | temporal_comparison |
| B-M03-K6 | Silhouette 0.112687 | fixed ARI中位0.577310／P5 0.425535 | 高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。 | 歷史補充／未新增完整方法分析 | not_evaluated_same_pipeline_and_k | historical_supplementary |
| B-M03-K8 | Silhouette 0.109052 | fixed ARI中位0.578619／P5 0.440661 | 高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。 | 歷史補充／未新增完整方法分析 | not_evaluated_same_pipeline_and_k | historical_supplementary |
| B-M04-K2 | Silhouette 0.193198 | fixed ARI中位0.978126／P5 0.950560 | 沿用2024事先凍結優先；年度成員敏感仍須如實報告，未因2025改選。 | raw:ARI 0.914；eb:ARI 0.982；weight:ARI 0.030；A2:ARI 0.052；strict:ARI 0.266；T10_fixed:ARI 1.000；S1_fixed_refit:ARI 0.974；leave_location_out:ARI 0.006 | ARI 0.200337；exact 72.53% | temporal_priority |
| B-M04-K3 | Silhouette 0.126463 | fixed ARI中位0.900145／P5 0.375780 | 沿用必要年度比較；第三群保留率較低，受影響Ward子樣本對齊摘要停用。 | raw:ARI 0.313；eb:ARI 0.731；weight:ARI 0.293；A2:ARI 0.243；strict:ARI 0.366；T10_fixed:ARI 0.960；S1_fixed_refit:ARI 0.918 | ARI 0.140885；exact 58.02% | temporal_comparison |


建議A-M03-K3以三群資訊壓縮支援多面向研究；A-M04-K2作位置導向對照。沒有任意加權總分、最高Silhouette選模或B/C數值回饋。A-M03-K2／A-M04-K3保留比較，高K保留歷史。若研究需要明確自然群或方法不變分類，可不採主模型並改連續特徵描述。

## 主要模型九項理由



| 研究判斷 | 支持理由 | 反對／限制 |
| --- | --- | --- |
| 為什麼A1而非A2？ | A1保留時間／位置／碰撞八項組成；不把多人受傷當嚴重程度或與Dataset C負擔重疊。A2作既有敏感度而非結果導向選擇。 | A2可有實質訊息，並非證明A1唯一正確；主模型A2 ARI約0.853。 |
| 為什麼平滑？ | 各里有效分母不同，既有block-compatible先驗弱化小樣本極端比例；同時保留raw、weighted、smooth。 | 平滑引入假設，Raw ARI約0.903、EB約0.783，不能把全部差異只歸平滑，Scaler也不同。 |
| 為什麼StandardScaler？ | 八項比例變異不同；標準化讓低變異特徵有可辨識影響。標準化空間三區塊BSS分別約30.03%、9.01%、60.96%。 | 標準化是研究選擇；M10無標準化ARI約0.116、M01約0.270，尺度改變分類；非尺度不變的自然群。 |
| 為什麼特徵等權而非區塊等權？ | 主要研究以八組事故資訊的綜合輪廓為目標；單一位置欄不獲相當於一整區塊的權重，M04路口導向留作對照。 | 特徵等權使4時間、3碰撞欄位多於1位置欄；並非規範上優於區塊等權，M03/M04 K3 ARI約0.218。 |
| 為什麼K3而非K2？ | 161/132/163里三群保留側撞／深夜、追撞／路口及追撞／週末的不同組合，補充K2摘要；K2保留為必要比較。 | Silhouette K3約0.124116，K2約0.125136，未改善明顯分離；增加解釋細節不證明K3唯一最佳。 |
| 為什麼不選較高K？ | 主要目的為簡潔可解釋的分類；高K fixed抽樣ARI較低，且歷史映射與小群診斷限制更多，維持補充。 | 高K仍可能描述局部異質性；未宣告所有高K無用或重新搜尋K。 |
| 為什麼保留低Silhouette？ | 定位是特定期間描述性的資訊壓縮，而非離散自然群辨識；0.124與群界重疊必須揭露。 | 若研究目標要求明顯自然分離或穩定個別分類，該模型不足；以連續特徵的Track B補充。 |
| 為什麼可交接Chapter5？ | 先固定事故資訊的建構與標籤，後比較B/C，可提出條件於此分類的描述性群間差異；全456里及可靠性旗標保存。 | 需人工核准及5.1設計，不將條件群差當自然類型或因果；外部結果不得反向調模型。 |
| 向教授揭露什麼？ | 低分離、重疊、尺度權重敏感、Ward full ARI約0.321、受影響Ward_sub摘要停用、A-M03-K3缺同Pipeline/K年度驗證、資料與Mode B限制。 | 原始比例及多數指定方法方向支持有條件的描述性分類，不應只列弱點也不應省略反證。 |


## 三群事故型態與命名候選



| Original cluster | 里數 | 占比 | 主要事故特徵 | 數值支持 | 中文名稱候選 | 英文名稱候選 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 161 | 35.307% | 側撞偏高、深夜偏低 | side_collision_ratio=26.274%（全市差+7.138pp）；late_night_ratio=6.160%（全市差-2.800pp） | 側撞偏高、深夜偏低型 | Higher Side-collision, Lower Late-night Profile |
| 1 | 132 | 28.947% | 追撞偏高、路口比例偏低 | rear_end_ratio=18.949%（全市差+6.406pp）；intersection_ratio=53.904%（全市差-7.228pp） | 追撞偏高、路口比例偏低型 | Higher Rear-end, Lower Intersection-related Profile |
| 2 | 163 | 35.746% | 追撞偏低、週末偏高 | rear_end_ratio=8.459%（全市差-4.084pp）；weekend_ratio=25.981%（全市差+3.404pp） | 追撞偏低、週末偏高型 | Lower Rear-end, Higher Weekend Profile |


完整八項raw mean／median／IQR／P5／P95、分母加權、平滑與反轉換中心保存在final_cluster_profiles.json。等里與事故分母加權目標不同；差異是分群輸入輪廓，不作獨立驗證。M03區塊BSS占比為時間30.03%、位置9.01%、碰撞60.96%，並非三面向同等重要。

## 路口導向對照與分類可靠性

A-M04-K2為177／279里，原路口均數49.56%／68.47%、位置未加權BSS約74.9%。依原標籤群0低、群1高，非全事故多面向分類。A-M03-K3負Silhouette19里、子樣本一致<0.75為34里、<0.90為53里、最低分母<10為6里；全456里保留，不稱錯誤或機率。固定Queen同群邊583/1221=47.75%，群規模基準33.48%，僅描述空間結構，不推環境原因。

## 同年度穩定性、方法與演算法限制

主模型fixed抽樣ARI中位0.890092、P5=0.802778，M04K2為0.935024；20/23指定規格完整保留三組雙方向。Raw0.902524、EB0.782609、S1full0.860875、A20.852723、strict0.837947、leave-out0.727413支持部分規格；weight0.218116、M100.116441、M010.270046反駁規格不變主張。A-M03-K3完整樣本Ward ARI0.320911，不能宣稱跨方法標籤一致。fixed歷史未映射233／全家族2853列；A-M03-K3與B-M04-K3 Ward_sub對齊摘要停用。完整樣本Ward與1,510個原標籤ARI/NMI另經核驗，可保留相應範圍證據。

## 年度成員、輪廓與模型範圍



| Model | Common N | ARI | NMI | Exact agreement | Changed villages | Research interpretation |
| --- | --- | --- | --- | --- | --- | --- |
| B-M04-K2 | 455 | 0.200337 | 0.139554 | 72.527% | 125 | 動態輪廓與固定成員／成員一致分開；不回改2024優先次序 |
| B-M04-K3 | 455 | 0.140885 | 0.124129 | 58.022% | 191 | 動態輪廓與固定成員／成員一致分開；不回改2024優先次序 |
| B-M03-K2 | 455 | 0.071038 | 0.053178 | 63.516% | 166 | 動態輪廓與固定成員／成員一致分開；不回改2024優先次序 |


B-M04-K2轉移[[122,63],[62,208]]，原群0/1保留65.95%／77.04%；規模185/270→184/271仍有125里轉移，流入流出互抵。動態路口49.156/69.390%→48.518/70.272%，固定2024成員變53.792/66.738%，差20.23→12.95pp。T10一致73.22%、S1約72.53%，未消除限制。沒有因年度結果回改2024次序或參數，沒有辨識確切因果機制。Route A所有同Pipeline／K年度欄標not_evaluated_same_pipeline_and_k，不借不同B模型。

## Findings、RQ與仍未完成的研究



| Finding | 研究主張 | 支持 | 反對 | 範圍 | 核准 |
| --- | --- | --- | --- | --- | --- |
| 01 | 原核准空間異質性研究主張保持原版 | 原Finding01 Notebook及核准引用保持 | 本次不重做或擴張原結論 | 原已核准範圍 | 已核准 |
| 02 | 路口導向事故分類具有可重複辨識的群組輪廓，但個別行政里的分類具有年度敏感性。 | B-M04K2 fixed抽樣ARI0.978126；動態路口差2025約21.75pp；S1近似 | 125里轉組／年度ARI0.200337；固定成員差20.23→12.95pp；方法依賴 | 特定A1／區塊等權及原2024模型 | pending_student_approval |
| 03 | 臺北市行政里的事故組成可建立具有一定方法穩健性的多面向描述性分類。 | 161/132/163里；fixed抽樣ARI0.890092；20/23方向；leave-out0.727413 | Silhouette0.124116／重疊；weight0.218／M100.116；Ward full0.321；同模型年度未評估 | Pooled2024–2025、A1、固定平滑／StandardScaler／特徵等權 | pending_student_approval |




| RQ | 原研究問題 | 已做 | 目前支持 | 尚待 |
| --- | --- | --- | --- | --- |
| RQ1 | 臺北市各行政里的交通事故組成具有哪些空間異質性？ | Chapter3 spatial heterogeneity + pooled profiles | 空間及多面向事故組成存在描述差異；Finding01原核准內容保持 | 完成Chapter5/6後再討論環境意涵 |
| RQ2 | 能否透過非監督式學習辨識穩定且具有可解釋性的地區事故型態？ | Unit4.1–4.7 evidence synthesis | 可建立有條件且可解釋的描述分類；低分離與方法敏感，不證明自然群 | 人工最終模型／命名／Findings核准 |
| RQ3 | 不同事故型態的地區在人口結構及都市環境特徵上有何差異？ | No B/C comparisons executed | 尚無都市環境群間差異結論 | Chapter5群組外部比較；Chapter6直接關聯 |
| RQ4 | 事故型態是否具有跨年度穩定性？ | Unit4.6 three original2024models | 共同455里M04K2 ARI0.2003；輪廓與成員穩健性分開；A-M03K3同模型未評估 | 如需新模型年度分析須另行授權，不能填補成已驗證 |
| RQ5 | 獨立建立的都市環境分群與事故分群是否具有系統性關聯？ | Historical non-core dual-clustering plan retained | 未執行都市環境獨立分群；方案C非核心 | 僅另行授權才執行歷史選用分析 |
| RQ6 | 不同類型的都市環境特徵是否具有辨識事故型態的預測能力？ | Prediction deferred, not executed | 尚未驗證預測能力 | Chapter8暫緩；另行定義預測時點與防洩漏 |
| RQ7 | 都市環境特徵與交通事故組成及事故負擔之間具有哪些直接統計關聯？這些關聯是否對不同年度、空間配對規格及統計模型具有穩健性？正式假說、模型及多重比較設計待 6.1。 | TrackB planning only | 沒有直接關聯數值結論 | Unit6.1假說／模型／空間年度與多重比較設計 |


## Chapter5交接條件與研究限制



| Dataset | Analysis role | Eligible variables | Main model | Comparison model | Limitations |
| --- | --- | --- | --- | --- | --- |
| B1_core_external | 核心 | ["population_density", "elderly_ratio", "children_ratio"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B3_priority_external | 核心 | ["osm_road_density", "osm_major_road_ratio"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B2_supplementary_observed | 補充 | ["residential_observed_share", "commercial_observed_share", "industrial_observed_share", "educational_observed_share", "park_green_observed_share"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B3_conditional_supplementary | 補充 | ["observed_signal_location_density", "crosswalk_area_ratio", "median_annotated_road_width"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| B3_2026_current_supplementary | 補充 | ["mrt_entrance_buffer_500m_ratio", "mrt_entrance_density"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |
| C_burden_and_sensitivity | 負擔及敏感度 | ["observed_accident_count", "injuries_observed_sum", "fatalities_source_observed_sum", "fatalities_2_30d_observed_sum", "mean_injuries_per_accident", "source_positive_fatality_ratio", "r20_excluded_injuries_observed_sum", "r20_excluded_fatalities_source_observed_sum", "r20_excluded_fatalities_2_30d_observed_sum", "mean_injuries_r20_difference", "observed_accidents_per_fixed_km2", "mean_annual_observed_accidents_per_fixed_km2", "historical_mean_annual_accidents_per_km2"] | A-M03-K3 | A-M04-K2 | 依Registry原定義／單位／涵蓋；B/C數值尚未分析 |


主要等里描述，差異幅度與分布重疊優先；有效N、NA、品質與來源時點分開。B2不補成完整土地使用，B3快照不是年度獨立暴露。C兩死亡口徑分開，戶籍非交通暴露、密度非個人風險。檢定、空間相依、多重比較、B2涵蓋與敏感度子樣本正式政策待5.1。不得因外部差異而回改K／特徵／權重；TrackB另待6.1。

正式assignment及schema、五模型Registry、312固定來源與獨立驗證已交付；680舊檔保持（PROJECT另授權更新），ModeB／跨機器未驗證及原固定ZIP依賴保留。

## 待學生逐項決策



| Decision | Recommended action | Student approval |
| --- | --- | --- |
| Chapter4技術成果 | 接受或附限制接受 | Pending |
| 主要描述性模型 | Pooled M03 K=3 | Pending |
| 路口導向對照模型 | Pooled M04 K=2 | Pending |
| RouteB年度模型 | 維持原2024-only候選決策及年度敏感性結論 | Pending |
| 群組名稱 | 依原標籤與數值提出的候選 | Pending |
| Finding02 | 修訂後有條件採用 | Pending |
| Finding03 | 有條件採用或保留候選；不強制 | Pending |
| Chapter5分析契約 | 先審查規劃，正式方法待5.1 | Pending |
| 開始Unit5.1 | 尚未授權，須另行明示 | Pending |


## 最終狀態與停止點



| 狀態 | 結果 |
| --- | --- |
| Unit4.6學生審查 | 已接受有限年度穩定性技術結果 |
| 方案C | 維持採用 |
| Unit4.7執行授權 | True |
| Unit4.7技術完成 | True |
| Chapter4本地技術完成 | True；附歷史／方法／年度限制 |
| 最終主要模型建議 | A-M03-K3 |
| 最終對照模型建議 | A-M04-K2 |
| RouteB優先模型 | 維持B-M04-K2，另兩必要比較 |
| 最終模型人工核准 | False |
| 群組名稱人工核准 | False |
| Finding01 | 已核准原版保持 |
| Finding02 | 修訂草案，pending_student_approval |
| Finding03 | 新候選，pending_student_approval |
| Chapter5資料交接 | 本地技術具備，人工模型／契約／方法待審查 |
| Chapter5執行授權 | False |
| Chapter6／7實際分析 | 未執行 |
| Full Mode B reproduction | 未驗證；原ZIP固定hash與來源授權仍必要 |
| 教師及全組核准 | 未取得完成證據，待確認 |
| 新增模型擬合 | 0 |
| Git Commit | 未由Codex執行 |
| Git Push | 未由Codex執行 |


人工模型、命名、Finding及Chapter5契約需各自明示。資料具備本地技術交接條件，但Chapter5／TrackB執行授權False。停止Chapter4 Final Review，未開始5.1。學生自行VS Code檢閱並提交，Codex無Git寫入。
