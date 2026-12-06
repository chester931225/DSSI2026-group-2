# ATER-3.4 — Proposed Final Case Selection and Micro-level Research Design

更新：2026-12-06T02:08:07.710727+08:00。案例與研究設計已提出；技術驗證另見最後文件。**全部案例均PROPOSED_PENDING_STUDENT_ACCEPTANCE，不是學生已核准名單。**

**建議Plan A七里：大同區光能里、雙連里、朝陽里、隆和里；大安區龍泉里、古莊里、龍門里。** 光能／雙連作A模型解釋落差，龍泉／古莊與朝陽／隆和作兩組C1共享走廊環境比較，龍門作D參考。使用承德、和平東、重慶北3條既有道路。這是Outcome-aware目的性案例，集中兩區，不代表全市、不新增道路，也不宣稱控制真實交通暴露或活動已解釋殘差。

## Table A — 四類篩選結果

| scenario   | case_type   |   qualified_villages |   qualified_pairs |   qualified_comparison_scopes |
|:-----------|:------------|---------------------:|------------------:|------------------------------:|
| STRICT     | A           |                    2 |                 1 |                             8 |
| STRICT     | B           |                    0 |                 0 |                             0 |
| STRICT     | C           |                   19 |                13 |                            96 |
| STRICT     | D           |                    8 |                 0 |                            72 |
| MAIN       | A           |                   47 |                40 |                            52 |
| MAIN       | B           |                    0 |                 0 |                             0 |
| MAIN       | C           |                   50 |                49 |                           366 |
| MAIN       | D           |                   19 |                 0 |                           205 |
| RELAXED    | A           |                  105 |               477 |                           268 |
| RELAXED    | B           |                    2 |                 1 |                             4 |
| RELAXED    | C           |                   69 |                72 |                           522 |
| RELAXED    | D           |                   30 |                 0 |                           311 |

MAIN A40對，其中5DIRECT、35CONTEXT；B0、C49對、D19里。STRICT A1／B0／C13／D8；RELAXED A477／B1／C72／D30。D是單里參考，其他是里對；來源範圍與版本不當獨立觀測。3.3先封存SHA，3.4不回改門檻；原114、Q6八里對、40全市精確範圍與88版本lineage未擴張。MAIN B缺席保留，未為湊四類降低Q6或升格RELAXED。

## Table B — Plan A主要建議

| district_name   | village_name   | paired_roles                | used_roads   |   observed_accident_count |   fitted_conditional_mean |   raw_residual |   absolute_residual |   observed_to_fitted_ratio |
|:----------------|:---------------|:----------------------------|:-------------|--------------------------:|--------------------------:|---------------:|--------------------:|---------------------------:|
| 大安區          | 龍泉里         | A_C_2:6300300012|6300300014 | 和平東路     |                        40 |                   67.1433 |    -27.1433    |          27.1433    |                   0.59574  |
| 大安區          | 古莊里         | A_C_2:6300300012|6300300014 | 和平東路     |                       102 |                  138.009  |    -36.0095    |          36.0095    |                   0.73908  |
| 大安區          | 龍門里         | A_D_4:6300300041            | 和平東路     |                       172 |                  172.071  |     -0.0710321 |           0.0710321 |                   0.999587 |
| 大同區          | 朝陽里         | A_C_3:6300600006|6300600015 | 重慶北路     |                        78 |                   81.1478 |     -3.14776   |           3.14776   |                   0.96121  |
| 大同區          | 光能里         | A_A_1:6300600008|6300600011 | 承德路       |                        75 |                  103.25   |    -28.2498    |          28.2498    |                   0.726393 |
| 大同區          | 雙連里         | A_A_1:6300600008|6300600011 | 承德路       |                       153 |                  114.92   |     38.0798    |          38.0798    |                   1.33136  |
| 大同區          | 隆和里         | A_C_3:6300600006|6300600015 | 重慶北路     |                       124 |                  136.237  |    -12.2367    |          12.2367    |                   0.910181 |

A與C均按MAIN合格，且Plan A所採角色也通過STRICT。A的兩里共享同一承德原生代理，因此研究重點不是宣稱其中一里交通較高，而是整里模型落差與共享道路／其他道路背景的待驗證關係。C1只共享列出的道路事件，其他道路仍可不同；D只為樣本內小落差參考。每項七變數差、D_env／D_max、模型比、事故差與STRICT未過條件在Pair／Case Cards及3.3完整type表。選擇依事前優先序及不同道路互補，沒有用B／C事故方向決定方案。

## Table C — 實際比較資格

| village      | years        | vehicles                                                                       | directions   | windows            | ordered_dates                                                                                                                                    |   minimum_actual_scope_m |   maximum_actual_scope_m | comparison_use          |
|:-------------|:-------------|:-------------------------------------------------------------------------------|:-------------|:-------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------:|-------------------------:|:------------------------|
| 大安區龍泉里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['E']        | ['07-09', '17-19'] | ['[["2024-05-23"], ["2024-05-23"]]', '[["2025-06-25"], ["2025-09-09"]]']                                                                         |                  290.466 |                  290.466 | ['DIRECT_SHARED_C1']    |
| 大安區古莊里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['E']        | ['07-09', '17-19'] | ['[["2024-05-23"], ["2024-05-23"]]', '[["2025-06-25"], ["2025-09-09"]]']                                                                         |                  254.22  |                  254.22  | ['DIRECT_SHARED_C1']    |
| 大安區龍門里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['E', 'W']   | ['07-09', '17-19'] | ['[["2024-05-08"], ["2024-05-08"]]', '[["2024-05-08"], ["2024-05-23"]]', '[["2024-05-23"], ["2024-05-08"]]', '[["2025-09-09"], ["2025-09-09"]]'] |                  188.422 |                  258.711 | ['AUXILIARY_REFERENCE'] |
| 大同區朝陽里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['S']        | ['07-09', '17-19'] | ['[["2024-09-03"], ["2024-09-10"]]', '[["2025-06-19"], ["2025-06-11"]]']                                                                         |                  325.917 |                  325.917 | ['DIRECT_SHARED_C1']    |
| 大同區光能里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['N']        | ['07-09', '17-19'] | ['[["2024-09-03"], ["2024-09-03"]]', '[["2025-06-11"], ["2025-06-11"]]']                                                                         |                  455.045 |                  455.045 | ['DIRECT_SHARED_C1']    |
| 大同區雙連里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['N']        | ['07-09', '17-19'] | ['[["2024-09-03"], ["2024-09-03"]]', '[["2025-06-11"], ["2025-06-11"]]']                                                                         |                  314.942 |                  314.942 | ['DIRECT_SHARED_C1']    |
| 大同區隆和里 | [2024, 2025] | ['NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE', 'NATIVE_GENERAL_THROUGH_SMALL'] | ['S']        | ['07-09', '17-19'] | ['[["2024-09-03"], ["2024-09-10"]]', '[["2025-06-19"], ["2025-06-11"]]']                                                                         |                  330.449 |                  330.449 | ['DIRECT_SHARED_C1']    |

完整日期、原方向、車種、窗、單一來源配對、上下游原數／端點平均、nativeID／SHA／原邊及有效／inclusive／共界長在case_role_scope_application、applied_pair_scope_registry與source_lineage。**這兩份application表是主要適用範圍；Plan B使用STRICT200m。** CP08的選定來源大清冊另外保留MAIN背景，不可拿額外MAIN範圍冒充STRICT；evidence/strict_application_clarification明示此區分，不改任何原資格。每個門檻用該來源配對在該里的長度，沒有加全里其他道路。

固定使用同層級端點平均；原2580個局部加權層與新來源不混比，未新增權重。普通機車直進事件不是去重車輛／旅次。EI022及EI064D限制與unadjusted_count_proxy NA沿用，不能因原值整數授予未調整計數資格。AM07–09與全年同鐘點背景仍異日／異空間，T1是06–09，不乘2/3；PM17–19對T3也不代表同步。五項車種事故背景NA，沒有事件車種分類。

## Table D — 主方案及替代方案

| plan   |   distinct_villages |   case_groups | types                | districts            | roads                              |   exploratory_RELAXED_roles | benefit                                                            | cost                                                                                                                                                      |
|:-------|--------------------:|--------------:|:---------------------|:---------------------|:-----------------------------------|----------------------------:|:-------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------|
| A      |                   7 |             4 | ["A", "C", "D"]      | ["大同區", "大安區"] | ["和平東路", "承德路", "重慶北路"] |                           0 | A/C/D MAIN complementary; B MAIN unavailable                       | Counts of actual saved scopes/edges/sources only; future event-schema audit, ambiguity spatial matching and sensitivity still required; no invented hours |
| B      |                   5 |             3 | ["A", "C", "D"]      | ["大同區", "大安區"] | ["和平東路", "承德路"]             |                           0 | STRICT conservative fewer cases                                    | Counts of actual saved scopes/edges/sources only; future event-schema audit, ambiguity spatial matching and sensitivity still required; no invented hours |
| C      |                   6 |             4 | ["A", "B", "C", "D"] | ["大安區", "文山區"] | ["和平東路", "忠孝東路", "興隆路"] |                           1 | Different saved road/crossyear context; RELAXED B only exploratory | Counts of actual saved scopes/edges/sources only; future event-schema audit, ambiguity spatial matching and sensitivity still required; no invented hours |

實際主要範圍來源數（與CP08較廣背景清冊分開）：

| plan   |   unique_villages |   unique_village_observation_rows |   unique_native_observation_contexts |   logical_pairs | roads                              |   road_count |   original_directed_edges |   native_source_IDs |   endpoint_approaches |   workbooks | years        | dates                                                                                                            | status                              |   statistical_effective_N |
|:-------|------------------:|----------------------------------:|-------------------------------------:|----------------:|:-----------------------------------|-------------:|--------------------------:|--------------------:|----------------------:|------------:|:-------------|:-----------------------------------------------------------------------------------------------------------------|:------------------------------------|--------------------------:|
| A      |                 7 |                                72 |                                   48 |               6 | ["和平東路", "承德路", "重慶北路"] |            3 |                       147 |                  80 |                    10 |          16 | [2024, 2025] | ["2024-05-08", "2024-05-23", "2024-09-03", "2024-09-10", "2025-06-11", "2025-06-19", "2025-06-25", "2025-09-09"] | PROPOSED_PENDING_STUDENT_ACCEPTANCE |                       nan |
| B      |                 5 |                                48 |                                   32 |               4 | ["和平東路", "承德路"]             |            2 |                        73 |                  56 |                     7 |          10 | [2024, 2025] | ["2024-05-08", "2024-05-23", "2024-09-03", "2025-06-11", "2025-06-25", "2025-09-09"]                             | PROPOSED_PENDING_STUDENT_ACCEPTANCE |                       nan |
| C      |                 6 |                                56 |                                   48 |               7 | ["和平東路", "忠孝東路", "興隆路"] |            3 |                       150 |                  84 |                    12 |          17 | [2024, 2025] | ["2024-05-07", "2024-05-08", "2024-05-23", "2024-09-03", "2025-06-17", "2025-06-26", "2025-09-09"]               | PROPOSED_PENDING_STUDENT_ACCEPTANCE |                       nan |

Plan B取光能／雙連、龍泉／古莊、龍門共5里，保留STRICT長度，不強湊6里。Plan C為文山興光／興家、大安光武／建安、龍門及民輝共6里；興隆是既有新增10中的跨年情境，光武／建安為不同MAIN A，民輝／光武B僅RELAXED探索性，沒有MAIN資格。光武有A／B雙角色只算一里。Plan C改善情境互補但不能說比Plan A更正確或更代表全市。主要取捨：A三道路／七里及問題互補，B較少來源工程，C增加文山及不同條件，接受較寬環境差的B需學生另決定。

所有12個跨方案不重複里各有Case Card，6組不重複類型配對有Pair Card。整體各方案不能相加作18里獨立樣本。case_role_overlap、applied_case_source_sharing、完整case_package_dependency逐分同里、原邊、站點／approach、nativeID、工作簿與相同道路。不同版本／車種／時窗不是獨立道路；不推算有效統計N。

## Table E — 未入選的重要候選與原因

| case_type   | unit_id               | MAIN_qualified   | reason                                 | alternative_status                                                 |
|:------------|:----------------------|:-----------------|:---------------------------------------|:-------------------------------------------------------------------|
| B           | 6300100010|6300400025 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300100010|6300400027 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300100010|6300400028 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300100026|6300400030 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300100026|6300400031 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300100026|6300400032 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300300005|6300300007 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |
| B           | 6300300007|6300300010 | False            | ["environment_RMS", "environment_max"] | Original8Q6 retained; at most explicitly RELAXED PlanC, no upgrade |

全部B原8對都保留環境／交通／長度失敗原因與36個池內來源範圍；RELAXED成功不改MAIN。其他MAIN合格者未納Plan A是固定規模、展示及互補選擇，不是假稱全部不合格；important_excluded_candidate_registry保留清單，原3.3完整58,311閘門及所有反證不刪。原名山／天和／新安／翠山不在114且Q1=False，不為沿用舊案例擴站。

## Table F — 後續可行性與必要契約

| 項目 | 現有資格 | 下一步尚需正式接受／核對 |
| --- | --- | --- |
| 事件母體 | 既有里級44,212事故等背景可用 | 原事件ID／座標CRS／時間／位置／傷亡分母schema；本輪未開事件 |
| 車種 | 五項里級欄NA | 第一當事人與全部涉及分別核對、穩定事件鍵去重、兩年正式代碼映射 |
| 道路／路口 | 既有合格原邊WKT與操作性Node／站點身分 | 計數線、grade／平行／匝道／共界及事件方向；不當官方精確截面 |
| 空間匹配 | 本輪只有設計 | 10／20／30m搜索敏感度，主要距離須根據精度metadata且在微觀Outcome前正式凍結；不以成功率挑距離 |
| 歧義 | 類別與互斥統計已提出 | 唯一區段／路口、多候選、grade／共界、無相容目標、無效未知；不以最近路強派 |
| 時間／來源 | 同年／方向／車種／窗／日期regime逐列保存 | 全期／同年／同鐘點／可能指定日分表；不當全年暴露／同步 |
| 分析 | 具體A/B/C/D問題、反證與單位矩陣 | 完成ATER4後才做局部事故背景；不能預寫交通實證Finding |

20m只是中間候選尺度，不因圖資以公尺表示便宣稱已核准定位誤差；原事故精度／方向語意尚須核對。未取得唯一配對的事件不能刪除或補入某路段。全里事故不得直接分派至代理線。事件表與個資預設HOLD，發布另審。

## Table G — 待學生人工決策

- 是否接受Plan A七里，或採Plan B五里保守規模。
- 是否以Plan C的興隆跨年情境替換，並是否接受僅RELAXED的B探索性角色。
- 是否接受B MAIN缺席、共享代理／異日與城市支持域限制，不能保證四類皆能直接對比。
- 是否接受空間／歧義／互斥統計草案及車種語意審查範圍；主要距離尚待精度依據後正式凍結。
- 是否在驗收、另授權3.4A增量封存及學生Git提交後，正式授權ATER4＋5＋6。此輪不執行。

## 保護、重現與停止

來源只讀已seal的3.3與其綁定的原幾何／全市背景，選樣不回頭更改。code依序control → packages → design_cards → presentation → execute_review → verify → closeout，完成checkpoint拒絕覆寫；獨立副本同兄弟路徑重播。source_input_pins固定SHA、欄位、角色與限制；CP07–12保留進度／next step。Notebook只讀新保存表／圖，按Background、套件、綁定讀檔前10筆、全部變數摘要及實際審閱順序；圖與表沒有微觀事故結果。

本輪只提兩階段增量Git白名單／發布審查／學生操作指南，不建立正式stage副本、不操作Git。里級事故／模型／來源陣列逐檔待發布審查，不能因私人Repository或彙整就自動公開；原事件／照片／PBF／GIS／工作簿／runtime不直接Git。ODbL與政府來源署名保留，未新增全面再散布認證。

**完成3.3與3.4設計即停止，等待ChatGPT及學生研究審查。沒有ATER4／5／6實際研究、最終核准案例、新道路／站點／交通解析、事故事件／道路配對／車種重分類、新模型／檢定／分群／MC／Bootstrap、權重或全里流量、AADT／VKT、全年暴露或事故率。正式87%，P21 STOP；原Yellow／B、空間／時間Orange保持。**

最終獨立技術驗證：PASS。已核對封存3.3的74個成員未改、Plan A/B/C唯一里數7／5／6、跨方案12里、11個角色、12份Case Card及6份Pair Card、176筆角色化原生觀測、56筆實際配對來源範圍與192筆保存有效邊幾何。追加33個角色×情境閘門、18份卡片修訂SHA及268條原Node／Way邊metadata核對亦PASS。全部19個Review code cells／12張嵌入最終圖以乾淨kernel執行，沒有error或新微觀分析。

新case_role_threshold_evidence明列每個角色MAIN／STRICT／RELAXED通過與失敗；卡片補充只附原資格與適用長度，原版本留evidence/cards_before_threshold_append，不回改3.3。selected_original_edge_node_way_registry是精確既有原邊子集，不新增路由或官方調查坐標。[圖示閱讀補充](figure_interpretation_guide.md)說明橘色里／灰色背景／藍色原邊與網絡示意，不把無圖線解作零交通量。

已提出3.3及3.4各自增量封存提案，沒有建立正式stage副本；Stage／Commit／Push全部留學生。Git仍main／11767c6079473d77de0bef853946c70ac9278623，tracked／staged diff空、原控制／成果／manifest保持；開始時origin/main查詢是當時證據，不冒稱永遠最新。本輪技術完成不等於學生接受研究設計，也不等於整份研究完成。完成後停止，正式87%，P21 STOP。
