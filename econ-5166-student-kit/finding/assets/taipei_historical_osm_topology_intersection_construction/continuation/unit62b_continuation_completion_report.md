# Unit 6.2B Continuation — Final QA Completion Report

2026-12-02；繁體中文；Mode A；**8案補充技術交付完成，Status B，等待新結果實際學生審查；全市建置前STOP。**

## A. Executive Summary

**第一階段與指定16案有限QA已正式登錄接受；剩餘8案已完成補查、逐案證據及8張新圖，但未把新結果自行標為學生Approved。** 本附件Task17明文要求新結果實際接受後再判全市資格。目前沒有456里候選資料、全市普通／不確定節點總數、21組環境相關或EXT-I1–I4診斷。原檔完整保留，不製造全市NA／0空殼。

1. OLD-01／08／10的問題是原GEO中心與指定附近Node的對應／呈現澄清：距離分別9.659704、21.129741、33.657174m，原中心均無degree≥3原拓樸交會Node。指定Node仍保留原匝道／普通／普通分類，僅作另一位置網絡證據；沒有證明須改INT-S1演算法。

2. OLD-03共界、OLD-04非唯一面積重疊、NEW-09同座標不同ID、NEW-12 area物件，四個固定快取查詢均未觀測真實目標。原fallback不是目標，不宣稱真實驗證成功。原共界／異ID人工測試結果只引用不重跑；新增2個有限fixture確認原重疊不分配與area=yes→uncertain政策。area:highway-only仍未獨立驗證，不以Not applicable解除限制。

3. NEW-11 Node314697918至原里界0.175526423915m，contains／covers都只命中6300800036，無重疊，VB-S1／S2均權重1；靠近邊界不等於共界，不buffer／snap。

4. INT-S2-D10／D20及實體路口整合正式Deferred；凍結INT-S1 v2.1的「OSM道路拓樸交會節點」命名。普通J為主，J+U及VB-S2敏感度保持；U/(J+U)在分母0留NA，非錯誤率或實體路口上下界。原分類不改。

5. 全市不確定性集中、J/J+U或VB差異、增量環境資訊與共線性目前均未評估；不能由道路密度極端選樣24里推出全456里結論。三候選採用建議為Blocked pending review/diagnostics，無實證支持正式採用任一項。建議停止擴張來源／方法，先審查8案，再依原條件判Gate；6.3仍需另授權。

6. 獨立117項核對、15個拒絕案例、3份新Notebook乾淨執行（8內嵌PNG、0error）。原2452前序檔受保護，PROJECT為唯一授權例外；原Manifest109筆核對（歷史PROJECT對起始bytes）。原PBF／道路長度／Pilot重算0；網路／套件／環境／ACL／安全變更0。原6H／11比較／7主模型、171預算、Findings01–07／E62與正式進度74%保持；事故Outcome相關／fit、正式變數採用及Git寫入0。

## B. Required Numerical Tables

### Table 1 — Final QA Review（全24案；★本次補充8案）

| Case | Original_problem | Supplemental_evidence | Technical_status | Student_status | Blocking |
| --- | --- | --- | --- | --- | --- |
| ★ OLD-01 | bridge conflict | 9.659704m; no degree>=3 Node at original center; target 2490691766 is separate ramp_network_junction evidence | location_correspondence_clarified | Pending new result | True |
| OLD-02 | tunnel conflict | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| ★ OLD-03 | boundary | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Pending new result | True |
| ★ OLD-04 | overlap nonunique | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Pending new result | True |
| OLD-05 | three geometric branches | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| OLD-06 | four geometric branches | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| OLD-07 | many geometric branches | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| ★ OLD-08 | ramp links | 21.129741m; no degree>=3 Node at original center; target 385078561 is separate ordinary_topological_junction evidence | location_correspondence_clarified | Pending new result | True |
| OLD-09 | no endpoint identity | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| ★ OLD-10 | tunnel present uncertain | 33.657174m; no degree>=3 Node at original center; target 4449312417 is separate ordinary_topological_junction evidence | location_correspondence_clarified | Pending new result | True |
| OLD-11 | multi-line complex candidate | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| OLD-12 | nearby distinct candidates <=20m | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-01 | shared_node_T3 | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-02 | shared_node_cross4 | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-03 | five_plus | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-04 | roundabout | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-05 | ramp | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-06 | bridge_end_connection | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-07 | height_conflict | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| NEW-08 | access_restriction | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| ★ NEW-09 | coincident_distinct_node_branch | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Pending new result | True |
| NEW-10 | nearby_independent_candidate | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted limited QA | False |
| ★ NEW-11 | boundary_near_candidate | 0.175526424m to nearest boundary; ["6300800036"]; VB1=VB2, no snap | unique_interior_boundary_proximity_clarified | Pending new result | True |
| ★ NEW-12 | area_highway | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Pending new result | True |

### Table 2 — Original Center versus Actual Node

| case_id | original_point_id | target_node_id | center_node_distance_m | original_method_classification | original_location_result | any_strictly_closer_candidate |
| --- | --- | --- | --- | --- | --- | --- |
| OLD-01 | GP000016 | 2490691766 | 9.659703888827197 | ramp_network_junction | no_topological_junction_at_original_location | False |
| OLD-08 | GP000696 | 385078561 | 21.12974068212351 | ordinary_topological_junction | no_topological_junction_at_original_location | False |
| OLD-10 | GP000764 | 4449312417 | 33.65717416129256 | ordinary_topological_junction | no_topological_junction_at_original_location | False |

三指定Node均在原90m圖框內，且沒有更近的degree≥3候選；這不使其成為原幾何中心的確認。完整座標、相鄰原Node／Way、分支與高度／通行tags保存於CSV及local_way_node_evidence.json。

### Table 3 — Fallback Target Audit

| case_id | target_category | matching_real_case_count | technical_status | fallback_actual_classification | synthetic_support |
| --- | --- | --- | --- | --- | --- |
| OLD-03 | exact_shared_boundary_ordinary_candidate | 0 | real_case_not_observed | ordinary_topological_junction | Phase1 shared_boundary_fraction passed; historical result reused |
| OLD-04 | nonunique_area_overlap_candidate | 0 | real_case_not_observed | ordinary_topological_junction | New focused original exact-assignment overlap fixture; see focused tests |
| NEW-09 | same_exact_original_coordinate_distinct_Node_ID | 0 | real_case_not_observed | ordinary_topological_junction | Phase1 geometry_same_xy_distinct_ids passed; historical result reused |
| NEW-12 | area_yes_or_area_highway_tag_in_original_eligible_regional_ways | 0 | real_case_not_observed | ordinary_topological_junction | New focused original area=yes classification fixture; area:highway-only not claimed validated |

查詢僅既有完整Way區域快取及已保存原Node：不再解析全臺PBF、不擴張地區或道路資格、不下載。未觀測不等於類型不存在；近界不能冒充真正共界，原fallback仍保留其本身分類。全13個全臺area標籤的原概況不是本研究區可用真實實例，本輪不回頭解析搜尋。

### Table 4 — Full-city Construction Gate

| requirement | status | evidence | blocking |
| --- | --- | --- | --- |
| historical_PBF | Pass | Phase1 accepted, exact SHA preserved | False |
| snapshot_road_compatibility_network | Pass | Explicit phase1 acceptance; saved compatibility reused | False |
| original_synthetic24_and_pilot24 | Pass | Accepted outputs retained; no repetition | False |
| accepted_QA16 | Pass | Exact authorized IDs registered | False |
| supplemental_QA8_technical | Pass with qualifications | Three centers distinct; four target types unobserved; NEW11 unique interior | False |
| INT_S2 | Deferred | Explicit directive; not required forINT-S1 | False |
| INT_S1_VB_JU_contract | Frozen | intersection_definition_registry_v2_1.json | False |
| unresolved_demonstrated_systemic_error | None demonstrated in audited cached cases | No classification changes; area:highway-only applicability unvalidated and disclosed | False |
| new_supplemental_human_acceptance | Pending human review | Task17: unseen8 not accepted by prompt | True |

**Status B：Task17必要學生審查未完成。** 沒有已證明的快取內系統性分類錯誤，但稀有型態真實效度及area:highway-only未驗證限制保持；不能以缺少真實案例的Not applicable自動解除。

### Table 5 — Citywide Junction Classification

| Classification | Unique_node_count | Share | Main_J_inclusion |
| --- | --- | --- | --- |
| ordinary_topological_junction | Not executed | NA | Yes |
| uncertain | Not executed | NA | No; JU sensitivity only |
| ramp_network_junction | Not executed | NA | No |
| roundabout_entry_node | Not executed | NA | No |

全市數值尚未產生，NA不是0。原Pilot1369普通／188不確定／28匝道／4圓環入口只保留為已驗收歷史，不當作全市計數。

### Table 6 — Village-level Candidate Descriptive Statistics

| Variable | Valid_N | Mean | SD | Median | P25 | P75 | Zero | Missing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| osm_junction_node_count_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |
| osm_junction_node_density_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |
| osm_junction_nodes_per_road_km_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |
| osm_uncertain_junction_node_count_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |
| osm_uncertain_junction_node_share_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |
| osm_ramp_junction_node_count_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |
| osm_roundabout_entry_node_count_candidate | Not executed | NA | NA | NA | NA | NA | NA | NA |

未建立456里候選，沒有全市分布或行政區統計；不將未建置稱為456筆缺失。

### Table 7 — Uncertainty Diagnostics

| Scope | J | U | Uncertainty_share | Reason |
| --- | --- | --- | --- | --- |
| 456 villages / districts | Not executed | Not executed | NA | StatusB; no new citywide diagnostic |

原24里188不確定中劍潭99為歷史極端Pilot證據，不能推論全市地理集中程度。

### Table 8 — Definition Sensitivity

| Variable | J_result | JU_result | Median_difference | P95_difference | Spearman |
| --- | --- | --- | --- | --- | --- |
| count | Not executed | Not executed | NA | NA | NA |
| density per km2 | Not executed | Not executed | NA | NA | NA |
| nodes per compatible road km | Not executed | Not executed | NA | NA | NA |

### Table 9 — Boundary Sensitivity

| Variable | VB_S1 | VB_S2 | Affected_villages | Maximum_difference |
| --- | --- | --- | --- | --- |
| count | Not executed | Not executed | NA | NA |
| density | Not executed | Not executed | NA | NA |
| per road km | Not executed | Not executed | NA | NA |

僅NEW-11逐案核對兩規格同里且權重1，不宣稱全市VB差異為0。

### Table 10 — Environmental Associations（21配對均未執行）

| Candidate | Existing_X | Pearson | Spearman | Valid_N | Limitation |
| --- | --- | --- | --- | --- | --- |
| J | population_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J | elderly_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J | children_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J | osm_road_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J | osm_major_road_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J | observed_signal_location_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J | crosswalk_area_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | population_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | elderly_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | children_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | osm_road_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | osm_major_road_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | observed_signal_location_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/A | crosswalk_area_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | population_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | elderly_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | children_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | osm_road_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | osm_major_road_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | observed_signal_location_density | NA | NA | Not executed | Task17B; no fullcity candidate |
| J/L | crosswalk_area_ratio | NA | NA | Not executed | Task17B; no fullcity candidate |

### Table 11 — EXT-I1–I4 Design Diagnostics

| Design | Eligible_N | Columns | Rank | Maximum_VIF | Scaled_condition | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| REG-S3 matched reference | Not executed | NA | NA | NA | NA | Pending fullcity QA gate |
| EXT-I1 + J/A | Not executed | NA | NA | NA | NA | Pending fullcity QA gate |
| EXT-I2 + J/L | Not executed | NA | NA | NA | NA | Pending fullcity QA gate |
| EXT-I3 replace RD with J/A | Not executed | NA | NA | NA | NA | Pending fullcity QA gate |
| EXT-I4 + J, free logA audit | Not executed | NA | NA | NA | NA | Pending fullcity QA gate |

全市設計未建立，X-only投影0。不得把U62原REG-S3 VIF移植為本輪候選診斷。

### Table 12 — Candidate Adoption Recommendation

| Candidate | Incremental_information | Measurement_quality | Collinearity | Recommended_role |
| --- | --- | --- | --- | --- |
| ordinary J | Not evaluated | Limited QA; new8 humanPending | Not evaluated | Blocked pending QA / fullcity diagnostics |
| J/A | Not evaluated | Limited QA; new8 humanPending | Not evaluated | Blocked pending QA / fullcity diagnostics |
| J/L | Not evaluated | Limited QA; new8 humanPending | Not evaluated | Blocked pending QA / fullcity diagnostics |

### Table 13 — Proposed Supplementary Research

| Question | Candidate | Model | Additional_budget | Limitation | Approval |
| --- | --- | --- | --- | --- | --- |
| 納入道路拓樸資訊後，RD與路口附近事故比例的條件關聯是否改變？ | J/A or J/L; one-for-one replacement; limited JU sensitivity | Original REG-S3 matched sample vs frozen EXT-I1/I2/I3; I4 remains design audit | Current0; future provisional maximum5 incl1 common-sample reference+3 extensions+1 optional sensitivity | Post-U62 exploratory; no causal mediation/risk claim; need fullcity evidence before selection | Not approved / not executed; original171 unchanged |

### Table 14 — Final Status

| Item | Actual_result |
| --- | --- |
| unit62b_phase1_student_approval | True |
| accepted_original_qa_cases | 16 |
| supplemental_qa_completion | 8 completed with explicit limitations |
| supplemental_qa_student_approval | False |
| int_s2_d10_status | deferred |
| int_s2_d20_status | deferred |
| primary_boundary_specification | VB-S1 |
| primary_node_definition | J |
| full_city_construction_gate | B |
| full_city_candidate_constructed | False |
| formal_new_feature_adoption_authorized | False |
| new_accident_outcome_association_analysis | 0 |
| real_accident_outcome_model_fits | 0 |
| primary_hypotheses_modified | False |
| chapter6_model_budget | 171 |
| official_research_progress | 0.74 |
| unit63_execution_authorized | False |
| git_write_authorized | False |

## C. Research Interpretation and Limits

本次完成的是原拓樸研究對象與稀有案例資格的澄清，尚無增量環境資訊或事故模型證據。OSM共享原Node的多分支交會與實體獨立路口不同；同一Node的多Way不倍增，橋隧端點不全面刪除，衝突高度／通行／面積表示／重訪或重合分支依原政策保留uncertain。特殊匝道與圓環入口不加入J或J+U。沒有實體路口清冊，不報精確率、召回率或錯誤率。

相容每公里分母為原15類完整PBF Way的inclusive聯集線長，來自已驗收road_length_compatibility.csv；原扣共界effective L另保留，不混用。同口徑ID=IR×RD，正值才有log恆等式，不能把三個對數同放一模型。固定里界、孔洞與微量重疊不修復；真正共界可作VB-S2 1/k，正面積重疊不可直接套共界分配。

四類稀有目標未觀測的風險與原標籤缺漏仍須人工接受，新增area=yes人工fixture不等於area:highway-only或真實面物件已驗證。這項未驗證沒有以N/A解除，也未偷偷修改分類方法。當前停止主因是必要新8案學生接受缺失；若審閱揭露實質方法問題，應保留舊結果、界定最小修訂並重判StatusC，不直接跨入全市。

目前不推薦正式採用任何新欄位，也沒有理由因本次有限QA擴大來源或再搜尋整合參數。8案接受後可重新判定原已授權的條件性建置；候選資料／21配對／EXT診斷完成後才有條件採用論據。原主線6.3需另授權，不被車流／VKT研究綁住。

## D. Technical Delivery and Validation

| path | clean_kernel | code_cells | embedded_PNG | errors | seconds | sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| data/code/prepare_unit62b_continuation_qa.ipynb | True | 4 | 0 | 0 | 3.5761305000633 | a759f0b32d72feda4a37ea2d8cdccf07c0913bced6ecc9d94ab3ff4d0dce3dde |
| data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb | True | 5 | 0 | 0 | 2.9886090999934822 | 468465fe375311d191d1b5d2f757c5ee48a566326838608ea91f4b326518f57e |
| finding/taipei_historical_osm_topology_intersection_continuation.ipynb | True | 27 | 8 | 0 | 3.279338499996811 | b406c98a5841c8b2087cdc467cbe82d22dd7f456de3c79f9c40bb8c9ff16f769 |

獨立117項saved-file／原始ref／座標與配對核對，另15個guard拒絕案例；40個要求驗證領域中條件性10項明列Not executed，不冒稱數值通過。新增2項人工fixture，原24項不重跑。原2452檔保持，PROJECT只首組現行兩列與追加本輪；還原兩列後歷史前綴逐bytes一致。原Manifest109筆除PROJECT現行例外外保持，歷史PROJECT對起始bytes核對。原expected pins未以新baseline替換。

原.venv／安全／ACL不變，沿既有Windows DSSI kernel與既有connection流程；三次review只讀saved QA，網路／PBF／GIS重算0。首次新程式的Node ID索引與欄同名排序歧義修正為索引排序後完成，未改原輸入或分類。ModeA本地；FullModeB／跨機器未驗證。正式Notebook含教師Background欄位順序、套件、五表實際前十筆、全部使用欄位數值／類別摘要、The actual analysis starts below及22研究章節；8內嵌PNG。

Git沿學生合法新main／HEAD／cached origin/main=f137dc0d23cc041bd026a39de98f250d0c2e7350，stage空；本輪tracked diff僅PROJECT，其餘續篇新檔待學生檢閱。cached ref不證明即時push，未fetch／stage／commit／push／pull／reset／clean／換分支。三共同作者與DA詹明翰／DE謝子詮／PM曾翊涵為預定責任；Codex協助本輪實作，個別人工作業與教授／全組驗收不推定。

### 45項技術驗收

| number | criterion | status | qualification |
| --- | --- | --- | --- |
| 1 | 原Checkpoint正確恢復 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 2 | 未重做已驗收工作 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 3 | 原歷史成果保持 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 4 | 第一階段學生驗收登錄 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 5 | 16案QA核准登錄 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 6 | 8案補充範圍保持 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 7 | OLD01中心Node核對 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 8 | OLD08中心Node核對 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 9 | OLD10中心Node核對 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 10 | OLD03真實共界查詢 | Pass | 固定快取查詢完成但真實目標未觀測；不把fallback／人工fixture當真實通過。 |
| 11 | OLD04非唯一配對查詢 | Pass | 固定快取查詢完成但真實目標未觀測；不把fallback／人工fixture當真實通過。 |
| 12 | NEW09同座標不同Node查詢 | Pass | 固定快取查詢完成但真實目標未觀測；不把fallback／人工fixture當真實通過。 |
| 13 | NEW12 Area highway查詢 | Pass | 固定快取查詢完成但真實目標未觀測；不把fallback／人工fixture當真實通過。 |
| 14 | NEW11邊界證據 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 15 | Fallback政策正確 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 16 | INTS2正式暫緩 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 17 | INTS1精確變數命名 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 18 | J與U定義明確 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 19 | J+U敏感度契約 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 20 | VB-S1/S2契約 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 21 | 全市建置閘門正確 | Pass | 依Task17合法停於StatusB；8案新結果實際學生接受仍Pending human review。 |
| 22 | 必要人工核准未被略過 | Pass | 依Task17合法停於StatusB；8案新結果實際學生接受仍Pending human review。 |
| 23 | 456里候選資料或合法停止 | Pass | 依Task17合法停於StatusB；8案新結果實際學生接受仍Pending human review。 |
| 24 | 相容道路分母 | Pass | 引用已驗收road_length_compatibility.csv與相容inclusive分母；不重算456里道路。 |
| 25 | 不確定性診斷 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 26 | 定義敏感度 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 27 | 邊界敏感度 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 28 | 全市敘述統計 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 29 | 全市候選地圖 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 30 | 21組環境相關 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 31 | EXT-I1-I4共線性診斷 | Not applicable | StatusB條件尚未達成，Not executed；不宣稱全市數值驗證通過。 |
| 32 | 候選變數採用建議 | Pass | 無全市實證，採用Blocked待審；模型僅有限條件提案，不擬合、不增加171。 |
| 33 | 有限補充模型提案 | Pass | 無全市實證，採用Blocked待審；模型僅有限條件提案，不擬合、不增加171。 |
| 34 | Notebook乾淨執行 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 35 | 獨立驗證 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 36 | 負向授權測試 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 37 | 原正式研究契約保持 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 38 | 正式模型預算171 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 39 | 研究進度74% | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 40 | 新事故Outcome分析為零 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 41 | 正式事故模型擬合為零 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 42 | 正式新增變數為零 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 43 | Git寫入為零 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 44 | 最終Checkpoint及Manifest | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |
| 45 | 最終學生研究交接 | Pass | 本輪授權範圍之有限技術交付；不是實體真值、正式變數採用或教師／全組驗收。 |

計數：{'Pass': 38, 'Not applicable': 7}；新8案實際接受及最終人工驗收Pending。Pass表示已授權的查核／合法停止完成，不是所有原目標真實效度通過。

### Formal Artifacts

- [研究續篇Notebook](../../../../finding/taipei_historical_osm_topology_intersection_continuation.ipynb)

- [處理續篇Notebook](../../../../data/code/prepare_unit62b_continuation_qa.ipynb)

- [五表共用資料文件](../../../../data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb)

- [QA圖文審閱包](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/supplemental_qa_student_review.md)

- [完整新8案證據](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/unit62b_supplemental_qa_evidence.json)

- [版本化INT-S1契約](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/intersection_definition_registry_v2_1.json)

- [全市Gate v2](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/unit62b_full_city_construction_gate_v2.json)

- [最終交接](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/unit62b_final_student_decision_handoff.json)

- [Checkpoint](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/unit62b_continuation_checkpoint.json)

- [續篇Manifest](../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/delivery_manifest_continuation.json)

逐檔bytes／SHA見續篇Manifest，原第一階段Manifest不覆寫。Manifest自身及兩份敘述報告排除以免循環，正式sealed後另逐檔核對。五表保留cases3／4／1／8／24各自樣本／schema，不是456里環境資料。

**保存交付即STOP。** 下一個合法工作為學生接受或指出新8案與限制的問題，再判Gate；本次沒有事先接受新結果的授權。原正式變數／核心契約與171模型上限不改，6.2C／6.3–6.5未授權。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2B continuation supplemental QA and gate handoff`。
