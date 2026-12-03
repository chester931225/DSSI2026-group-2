# Unit 6.2B — Full-city Junction Candidate Completion Report

2026-12-02；繁體中文；Mode A；**新8案實際接受後Gate A授權範圍已完成；候選正式採用及6.3未授權，技術交付後STOP。**

## A. Executive Summary

**已完成全456里隔離式道路拓樸交會節點候選、四規格敏感度、21組完整環境配對與EXT-I1–I4設計診斷。** 新8案的有限查核結果與限制已由學生實際接受；原16案及第一階段接受不變。原Status B／C16及72份交付完整保留，本輪另立full_city子目錄。

1. 三個原GEO中心與指定Node不同位置，屬圖資對應／呈現澄清；沒有修改原INT-S1分類。四類稀有真實目標仍未觀測，不將fallback當驗證成功。NEW11距里界0.175526424m、唯一里6300800036且VB-S1=VB-S2權重1。學生接受的是這些具體結果與限制，不是獨立實體路口真值。

2. Gate A後直接重用已保存分類、配對與路長：原市域內27364個原Node，包括普通J24448、不確定U2046、匝道R723、圓環入口Q147。主表456×60、四規格明細1824×16；另保留區域55285點ledger與分配明細。區域另外27921點在原市域外或孔洞，不能當作全市漏配里數。

3. 主J典型里中位48、範圍4–322；每公里J中位7.983551節點/km。U/(J+U)城市合計比7.7225%，等里均值6.0267%；306里有U、前十里500個占全U24.4379%。劍潭里U99／202=49.0099%，不是誤判率。保留全部高不確定里。

4. J與J+U之數量、密度、每公里排序相關分別約0.982113、0.990945、0.966449。每公里差中位0.266563、P951.637351、最大3.457789。當前原市域Node全為唯一里內，未觀測合法共界／非唯一重疊節點，VB-S1/S2全里差0；不推論邊界政策一般無影響。

5. J/A與原RD r=.861256／rho=.863760，共用面積；EXT-I1最大VIF7.740838。J/L與原RD r=.471454／rho=.421067，EXT-I2最大VIF2.990379，較有不同網絡資訊。EXT-I3 replacement最大2.981609；EXT-I4自由logA最大8.334656。全部456里滿秩，不能因此保證事故模型收斂或空間推論可靠。

6. 建議J/L優先有條件補充、J/A保留描述及有限replacement比較、J原量維持描述用途。沒有事故Outcome解釋力／因果／風險實證。最多4次新補充fit只提案、授權0，原6H／11比較／7主模型／REG-S3與171上限不改；正式新增／合併研究變數0，候選正式採用False。建議結束當前來源／方法擴張，審查成果後另決定原6.3，不以車流/VKT作前提。

7. 三份新Notebook乾淨執行、14PNG、0error；203個獨立斷言群、55285原點covers集合、5472計數／比值格及18負向授權案例通過。X-only最終35投影；為恢復原區碼dummy參照修正初次中文名基準，實際共70投影，事故Outcome fit0、不計171。原PBF／GIS分類／路長／Pilot重算、網路／套件／原環境／ACL／安全變更與Git寫入均0。正式進度74%保持，6.2C／6.3–6.5及車流/VKT均未授權。

## B. Required Numerical Tables

### Table 1 — Final QA Review（24案皆有限接受；★本次8案）

| Case | Original_problem | Supplemental_evidence | Technical_status | Student_status | Blocking |
| --- | --- | --- | --- | --- | --- |
| ★ OLD-01 | bridge conflict | 9.659704m; no degree>=3 Node at original center; target 2490691766 is separate ramp_network_junction evidence | location_correspondence_clarified | Accepted actual supplemental result/limits | False |
| OLD-02 | tunnel conflict | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| ★ OLD-03 | boundary | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Accepted actual supplemental result/limits | False |
| ★ OLD-04 | overlap nonunique | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Accepted actual supplemental result/limits | False |
| OLD-05 | three geometric branches | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| OLD-06 | four geometric branches | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| OLD-07 | many geometric branches | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| ★ OLD-08 | ramp links | 21.129741m; no degree>=3 Node at original center; target 385078561 is separate ordinary_topological_junction evidence | location_correspondence_clarified | Accepted actual supplemental result/limits | False |
| OLD-09 | no endpoint identity | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| ★ OLD-10 | tunnel present uncertain | 33.657174m; no degree>=3 Node at original center; target 4449312417 is separate ordinary_topological_junction evidence | location_correspondence_clarified | Accepted actual supplemental result/limits | False |
| OLD-11 | multi-line complex candidate | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| OLD-12 | nearby distinct candidates <=20m | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-01 | shared_node_T3 | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-02 | shared_node_cross4 | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-03 | five_plus | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-04 | roundabout | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-05 | ramp | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-06 | bridge_end_connection | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-07 | height_conflict | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| NEW-08 | access_restriction | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| ★ NEW-09 | coincident_distinct_node_branch | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Accepted actual supplemental result/limits | False |
| NEW-10 | nearby_independent_candidate | Accepted original evidence reused; not re-reviewed | Not required:16 explicitly accepted | Accepted original limitedQA | False |
| ★ NEW-11 | boundary_near_candidate | 0.175526424m to nearest boundary; ["6300800036"]; VB1=VB2, no snap | unique_interior_boundary_proximity_clarified | Accepted actual supplemental result/limits | False |
| ★ NEW-12 | area_highway | real_case_not_observed; exact finite cache query0; fallback not target; explicit synthetic support and limits | real_case_not_observed | Accepted actual supplemental result/limits | False |

### Table 2 — Original Center versus Actual Node

| case_id | original_point_id | target_node_id | center_node_distance_m | original_method_classification | original_location_result |
| --- | --- | --- | --- | --- | --- |
| OLD-01 | GP000016 | 2490691766 | 9.659703888827197 | ramp_network_junction | no_topological_junction_at_original_location |
| OLD-08 | GP000696 | 385078561 | 21.12974068212351 | ordinary_topological_junction | no_topological_junction_at_original_location |
| OLD-10 | GP000764 | 4449312417 | 33.65717416129256 | ordinary_topological_junction | no_topological_junction_at_original_location |

原中心沒有degree≥3節點，指定Node均在原圖框內但位置不同；未把附近Node當原位置確認，也未因此改分類。精確原座標／完整Way refs及tags見前一續篇保存證據。

### Table 3 — Fallback Target Audit

| case_id | target_category | real_case_found | matching_real_case_count | technical_status | synthetic_support |
| --- | --- | --- | --- | --- | --- |
| OLD-03 | exact_shared_boundary_ordinary_candidate | False | 0 | real_case_not_observed | Phase1 shared_boundary_fraction passed; historical result reused |
| OLD-04 | nonunique_area_overlap_candidate | False | 0 | real_case_not_observed | New focused original exact-assignment overlap fixture; see focused tests |
| NEW-09 | same_exact_original_coordinate_distinct_Node_ID | False | 0 | real_case_not_observed | Phase1 geometry_same_xy_distinct_ids passed; historical result reused |
| NEW-12 | area_yes_or_area_highway_tag_in_original_eligible_regional_ways | False | 0 | real_case_not_observed | New focused original area=yes classification fixture; area:highway-only not claimed validated |

四類真實目標均未觀測，原fallback只保留自己的分類。原共界／異ID人工測試不重跑；本續篇已補原面積重疊及area=yes有限fixture。area:highway-only未獨立驗證，限制由學生明示接受；不以Not applicable解除，不擴張道路資格或改分類。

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
| new_supplemental_human_acceptance | Approved with explicit limits | Exact current reply in unit62b_supplemental_student_acceptance.json | False |

新8案實際回覆為「接受 8 案結果及限制，續判全市建置資格」；Gate v3=A。Gate保存建置前凍結狀態，實際完成結果另見execution及最終handoff。

### Table 5 — Citywide Junction Classification

| classification | symbol | unique_city_nodes | share | primary_J_inclusion | definition_scope |
| --- | --- | --- | --- | --- | --- |
| ordinary_topological_junction | J | 24448 | 0.8934366320713346 | True | Original city covered Node; not physical junction truth |
| uncertain | U | 2046 | 0.07476977050138868 | False | Original city covered Node; not physical junction truth |
| ramp_network_junction | R | 723 | 0.026421575793012717 | False | Original city covered Node; not physical junction truth |
| roundabout_entry_node | Q | 147 | 0.005372021634263997 | False | Original city covered Node; not physical junction truth |

所有27364市域點皆唯一嚴格里內；真正共界、city-boundary及面積重疊當前0。55285區域快取另27921點為市域外／孔洞語義，不計入城市合計，也不當作27921個全市漏配。J/U/R/Q各為互斥Node分類；圓環入口不是獨立圓環普查。

### Table 6 — Village-level Candidate Descriptive Statistics（完整四規格）

| specification | variable | valid_N | missing_N | zero_count | mean | sd_ddof1 | minimum | P5 | P25 | P50 | P75 | P95 | maximum | IQR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INT-S1-J-VB1 | node_count | 456 | 0 | 0 | 53.6140350877193 | 31.46608396267351 | 4.0 | 20.0 | 35.0 | 48.0 | 63.25 | 107.25 | 322.0 | 28.25 |
| INT-S1-J-VB1 | node_density | 456 | 0 | 0 | 214.41937894124442 | 113.74205311813587 | 5.685452075557044 | 37.18973579207233 | 133.08230061701846 | 211.7430003102119 | 292.46088581954024 | 403.6077580908974 | 648.7692629965475 | 159.37858520252178 |
| INT-S1-J-VB1 | nodes_per_road_km | 456 | 0 | 0 | 7.846954512423028 | 2.3846456174985553 | 1.8606990721314396 | 3.5381918763013216 | 6.177314072223648 | 7.983551164737919 | 9.580224276538095 | 11.445256036614184 | 16.02587265527954 | 3.4029102043144466 |
| INT-S1-J-VB1 | J | 456 | 0 | 0 | 53.6140350877193 | 31.46608396267351 | 4.0 | 20.0 | 35.0 | 48.0 | 63.25 | 107.25 | 322.0 | 28.25 |
| INT-S1-J-VB1 | U | 456 | 0 | 150 | 4.4868421052631575 | 8.98593786071064 | 0.0 | 0.0 | 0.0 | 2.0 | 5.0 | 18.0 | 99.0 | 5.0 |
| INT-S1-J-VB1 | R | 456 | 0 | 278 | 1.5855263157894737 | 3.4757130578982527 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 8.0 | 29.0 | 2.0 |
| INT-S1-J-VB1 | Q | 456 | 0 | 422 | 0.3223684210526316 | 1.3600354246398525 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 10.0 | 0.0 |
| INT-S1-J-VB1 | uncertainty_share | 456 | 0 | 150 | 0.060266971306522185 | 0.07690697190041279 | 0.0 | 0.0 | 0.0 | 0.03625410733844468 | 0.09090909090909091 | 0.20078125000000002 | 0.4900990099009901 | 0.09090909090909091 |
| INT-S1-J-VB2 | node_count | 456 | 0 | 0 | 53.6140350877193 | 31.46608396267351 | 4.0 | 20.0 | 35.0 | 48.0 | 63.25 | 107.25 | 322.0 | 28.25 |
| INT-S1-J-VB2 | node_density | 456 | 0 | 0 | 214.41937894124442 | 113.74205311813587 | 5.685452075557044 | 37.18973579207233 | 133.08230061701846 | 211.7430003102119 | 292.46088581954024 | 403.6077580908974 | 648.7692629965475 | 159.37858520252178 |
| INT-S1-J-VB2 | nodes_per_road_km | 456 | 0 | 0 | 7.846954512423028 | 2.3846456174985553 | 1.8606990721314396 | 3.5381918763013216 | 6.177314072223648 | 7.983551164737919 | 9.580224276538095 | 11.445256036614184 | 16.02587265527954 | 3.4029102043144466 |
| INT-S1-J-VB2 | J | 456 | 0 | 0 | 53.6140350877193 | 31.46608396267351 | 4.0 | 20.0 | 35.0 | 48.0 | 63.25 | 107.25 | 322.0 | 28.25 |
| INT-S1-J-VB2 | U | 456 | 0 | 150 | 4.4868421052631575 | 8.98593786071064 | 0.0 | 0.0 | 0.0 | 2.0 | 5.0 | 18.0 | 99.0 | 5.0 |
| INT-S1-J-VB2 | R | 456 | 0 | 278 | 1.5855263157894737 | 3.4757130578982527 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 8.0 | 29.0 | 2.0 |
| INT-S1-J-VB2 | Q | 456 | 0 | 422 | 0.3223684210526316 | 1.3600354246398525 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 10.0 | 0.0 |
| INT-S1-J-VB2 | uncertainty_share | 456 | 0 | 150 | 0.060266971306522185 | 0.07690697190041279 | 0.0 | 0.0 | 0.0 | 0.03625410733844468 | 0.09090909090909091 | 0.20078125000000002 | 0.4900990099009901 | 0.09090909090909091 |
| INT-S1-JU-VB1 | node_count | 456 | 0 | 0 | 58.10087719298246 | 36.74310459790486 | 4.0 | 21.0 | 37.0 | 50.0 | 69.0 | 124.5 | 395.0 | 32.0 |
| INT-S1-JU-VB1 | node_density | 456 | 0 | 0 | 226.03818250165006 | 115.9830471145491 | 6.077552218698909 | 40.30139838373802 | 145.27583395931163 | 223.2494645830209 | 305.2649274883979 | 427.0679528325778 | 648.7692629965475 | 159.9890935290863 |
| INT-S1-JU-VB1 | nodes_per_road_km | 456 | 0 | 0 | 8.308482699083775 | 2.323164015025497 | 1.9890231460715389 | 4.262092929154937 | 6.7334347338798075 | 8.573090725797263 | 9.985793231145749 | 11.76239001051 | 16.02587265527954 | 3.2523584972659414 |
| INT-S1-JU-VB1 | J | 456 | 0 | 0 | 53.6140350877193 | 31.46608396267351 | 4.0 | 20.0 | 35.0 | 48.0 | 63.25 | 107.25 | 322.0 | 28.25 |
| INT-S1-JU-VB1 | U | 456 | 0 | 150 | 4.4868421052631575 | 8.98593786071064 | 0.0 | 0.0 | 0.0 | 2.0 | 5.0 | 18.0 | 99.0 | 5.0 |
| INT-S1-JU-VB1 | R | 456 | 0 | 278 | 1.5855263157894737 | 3.4757130578982527 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 8.0 | 29.0 | 2.0 |
| INT-S1-JU-VB1 | Q | 456 | 0 | 422 | 0.3223684210526316 | 1.3600354246398525 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 10.0 | 0.0 |
| INT-S1-JU-VB1 | uncertainty_share | 456 | 0 | 150 | 0.060266971306522185 | 0.07690697190041279 | 0.0 | 0.0 | 0.0 | 0.03625410733844468 | 0.09090909090909091 | 0.20078125000000002 | 0.4900990099009901 | 0.09090909090909091 |
| INT-S1-JU-VB2 | node_count | 456 | 0 | 0 | 58.10087719298246 | 36.74310459790486 | 4.0 | 21.0 | 37.0 | 50.0 | 69.0 | 124.5 | 395.0 | 32.0 |
| INT-S1-JU-VB2 | node_density | 456 | 0 | 0 | 226.03818250165006 | 115.9830471145491 | 6.077552218698909 | 40.30139838373802 | 145.27583395931163 | 223.2494645830209 | 305.2649274883979 | 427.0679528325778 | 648.7692629965475 | 159.9890935290863 |
| INT-S1-JU-VB2 | nodes_per_road_km | 456 | 0 | 0 | 8.308482699083775 | 2.323164015025497 | 1.9890231460715389 | 4.262092929154937 | 6.7334347338798075 | 8.573090725797263 | 9.985793231145749 | 11.76239001051 | 16.02587265527954 | 3.2523584972659414 |
| INT-S1-JU-VB2 | J | 456 | 0 | 0 | 53.6140350877193 | 31.46608396267351 | 4.0 | 20.0 | 35.0 | 48.0 | 63.25 | 107.25 | 322.0 | 28.25 |
| INT-S1-JU-VB2 | U | 456 | 0 | 150 | 4.4868421052631575 | 8.98593786071064 | 0.0 | 0.0 | 0.0 | 2.0 | 5.0 | 18.0 | 99.0 | 5.0 |
| INT-S1-JU-VB2 | R | 456 | 0 | 278 | 1.5855263157894737 | 3.4757130578982527 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 8.0 | 29.0 | 2.0 |
| INT-S1-JU-VB2 | Q | 456 | 0 | 422 | 0.3223684210526316 | 1.3600354246398525 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 10.0 | 0.0 |
| INT-S1-JU-VB2 | uncertainty_share | 456 | 0 | 150 | 0.060266971306522185 | 0.07690697190041279 | 0.0 | 0.0 | 0.0 | 0.03625410733844468 | 0.09090909090909091 | 0.20078125000000002 | 0.4900990099009901 | 0.09090909090909091 |

所有count/density/perkm都有456里有效，真實零與NA分開；主J沒有零里，U有150零里。城市U/(J+U)=7.7225%與等里U-share均值6.0267%不同。完整SD ddof1、P5/25/50/75/95與IQR均列，不混城市節點總量與典型里平均。

### Table 7 — Uncertainty Diagnostics

| district_name | villages | J_sum | U_sum | uncertainty_share_aggregate | equal_village_uncertainty_mean |
| --- | --- | --- | --- | --- | --- |
| 中山區 | 42 | 2106.0 | 264.0 | 0.11139240506329114 | 0.07757052836970038 |
| 中正區 | 31 | 1853.0 | 192.0 | 0.0938875305623472 | 0.0790141715284765 |
| 信義區 | 41 | 1613.0 | 107.0 | 0.062209302325581396 | 0.0432499540437883 |
| 內湖區 | 39 | 2439.0 | 126.0 | 0.04912280701754386 | 0.052097316375559186 |
| 北投區 | 42 | 2941.0 | 170.0 | 0.0546448087431694 | 0.049870395876098005 |
| 南港區 | 20 | 1350.0 | 115.0 | 0.07849829351535836 | 0.055814236919533 |
| 士林區 | 51 | 3182.0 | 300.0 | 0.0861573808156232 | 0.07054523450231481 |
| 大同區 | 25 | 1125.0 | 101.0 | 0.08238172920065252 | 0.0763716486286713 |
| 大安區 | 53 | 2575.0 | 177.0 | 0.06431686046511628 | 0.04311369694867724 |
| 文山區 | 43 | 2462.0 | 367.0 | 0.1297278190173206 | 0.09859321772691043 |
| 松山區 | 33 | 1377.0 | 65.0 | 0.04507628294036061 | 0.03658456074336909 |
| 萬華區 | 36 | 1425.0 | 62.0 | 0.04169468728984533 | 0.04220915574533227 |

**U最多10里（附J+U分母與主原因）**

| village_id | district_name | standard_village_name | J_VB1 | U_VB1 | JU_VB1 | uncertainty_share_VB1 | fixed_area_km2 | main_uncertainty_reason | uncertain_count_rank | uncertain_share_rank |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6300400013 | 中山區 | 劍潭里 | 103.0 | 99.0 | 202.0 | 0.4900990099009901 | 2.5094741363201587 | explicit_access_restriction | 1.0 | 1.0 |
| 6300300057 | 大安區 | 學府里 | 322.0 | 73.0 | 395.0 | 0.1848101265822785 | 2.285205831270931 | explicit_access_restriction | 2.0 | 32.0 |
| 6300800034 | 文山區 | 博嘉里 | 102.0 | 64.0 | 166.0 | 0.3855421686746988 | 4.193587768083345 | explicit_access_restriction | 3.0 | 4.0 |
| 6300800035 | 文山區 | 萬興里 | 147.0 | 53.0 | 200.0 | 0.265 | 2.9510733192732053 | explicit_access_restriction | 4.0 | 14.0 |
| 6301100008 | 士林區 | 後港里 | 81.0 | 48.0 | 129.0 | 0.37209302325581395 | 0.5826019176095143 | explicit_access_restriction | 5.0 | 6.0 |
| 6300900006 | 南港區 | 新光里 | 71.0 | 47.0 | 118.0 | 0.3983050847457627 | 1.4934239448149662 | explicit_access_restriction | 6.0 | 3.0 |
| 6301100025 | 士林區 | 岩山里 | 58.0 | 30.0 | 88.0 | 0.3409090909090909 | 0.4910428893509019 | explicit_access_restriction | 7.0 | 9.0 |
| 6301100051 | 士林區 | 臨溪里 | 109.0 | 30.0 | 139.0 | 0.2158273381294964 | 2.25795469111231 | way_revisits_node | 7.0 | 20.0 |
| 6300500028 | 中正區 | 東門里 | 124.0 | 29.0 | 153.0 | 0.1895424836601307 | 0.7463106566837601 | explicit_access_restriction | 9.0 | 28.0 |
| 6300800014 | 文山區 | 興光里 | 50.0 | 27.0 | 77.0 | 0.35064935064935066 | 0.3593045622880631 | explicit_access_restriction | 10.0 | 7.0 |

**U比例最高10里（保留分母，不當方法錯誤率）**

| village_id | district_name | standard_village_name | J_VB1 | U_VB1 | JU_VB1 | uncertainty_share_VB1 | fixed_area_km2 | main_uncertainty_reason | uncertain_count_rank | uncertain_share_rank |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6300400013 | 中山區 | 劍潭里 | 103.0 | 99.0 | 202.0 | 0.4900990099009901 | 2.5094741363201587 | explicit_access_restriction | 1.0 | 1.0 |
| 6300800033 | 文山區 | 萬芳里 | 33.0 | 22.0 | 55.0 | 0.4 | 0.3742748640417536 | way_revisits_node | 15.0 | 2.0 |
| 6300900006 | 南港區 | 新光里 | 71.0 | 47.0 | 118.0 | 0.3983050847457627 | 1.4934239448149662 | explicit_access_restriction | 6.0 | 3.0 |
| 6300800034 | 文山區 | 博嘉里 | 102.0 | 64.0 | 166.0 | 0.3855421686746988 | 4.193587768083345 | explicit_access_restriction | 3.0 | 4.0 |
| 6301200034 | 北投區 | 豐年里 | 28.0 | 17.0 | 45.0 | 0.37777777777777777 | 0.7565111571514158 | grade_signature_conflict_bridge_end_review | 26.0 | 5.0 |
| 6301100008 | 士林區 | 後港里 | 81.0 | 48.0 | 129.0 | 0.37209302325581395 | 0.5826019176095143 | explicit_access_restriction | 5.0 | 6.0 |
| 6300800014 | 文山區 | 興光里 | 50.0 | 27.0 | 77.0 | 0.35064935064935066 | 0.3593045622880631 | explicit_access_restriction | 10.0 | 7.0 |
| 6300500002 | 中正區 | 富水里 | 34.0 | 18.0 | 52.0 | 0.34615384615384615 | 0.30666415453381607 | explicit_access_restriction | 23.0 | 8.0 |
| 6301100025 | 士林區 | 岩山里 | 58.0 | 30.0 | 88.0 | 0.3409090909090909 | 0.4910428893509019 | explicit_access_restriction | 7.0 | 9.0 |
| 6300500004 | 中正區 | 林興里 | 53.0 | 26.0 | 79.0 | 0.3291139240506329 | 0.46361510502996944 | explicit_access_restriction | 11.0 | 10.0 |

**原因計數可重疊，不能直接相加作互斥節點數**

| reason | unique_uncertain_nodes |
| --- | --- |
| explicit_access_restriction | 1437 |
| grade_signature_conflict | 169 |
| grade_signature_conflict_bridge_end_review | 235 |
| way_revisits_node | 285 |

U集中於少數地區，前10里占500/2046=24.4379%；主要明示通行限制1437個、一般高度衝突169、橋隧端點高度衝突235、Way重訪285，理由有重疊。未刪高U里或把原24里極端Pilot當全市。

### Table 8 — Definition Sensitivity

| boundary | variable | J_total_or_mean | JU_total_or_mean | median_difference | P95_difference | maximum_difference | Pearson | Spearman | valid_N | relative_difference_N | zero_J_N | limitation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| VB1 | count | 24448.0 | 26494.0 | 2.0 | 18.0 | 99.0 | 0.9771225182550755 | 0.9821131221706351 | 456 | 456 | 0 | Definition sensitivity, not physical truth bounds |
| VB1 | density | 214.41937894124442 | 226.03818250165006 | 5.6580232328809394 | 46.60497009843014 | 82.64393800691971 | 0.9908904812260564 | 0.9909454244937375 | 456 | 456 | 0 | Definition sensitivity, not physical truth bounds |
| VB1 | per_road_km | 7.846954512423028 | 8.308482699083775 | 0.26656269209038297 | 1.637350655777156 | 3.457788590350815 | 0.9678758139935238 | 0.9664491560495245 | 456 | 456 | 0 | Definition sensitivity, not physical truth bounds |
| VB2 | count | 24448.0 | 26494.0 | 2.0 | 18.0 | 99.0 | 0.9771225182550755 | 0.9821131221706351 | 456 | 456 | 0 | Definition sensitivity, not physical truth bounds |
| VB2 | density | 214.41937894124442 | 226.03818250165006 | 5.6580232328809394 | 46.60497009843014 | 82.64393800691971 | 0.9908904812260564 | 0.9909454244937375 | 456 | 456 | 0 | Definition sensitivity, not physical truth bounds |
| VB2 | per_road_km | 7.846954512423028 | 8.308482699083775 | 0.26656269209038297 | 1.637350655777156 | 3.457788590350815 | 0.9678758139935238 | 0.9664491560495245 | 456 | 456 | 0 | Definition sensitivity, not physical truth bounds |

每里絕對差與相對差完整另存junction_definition_sensitivity_by_village.csv；原J0時相對差保留NA，本資料主J0里數0。J+U不是實體路口上界，差不等於漏計錯誤。

### Table 9 — Boundary Sensitivity

| definition | variable | VB_S1_total_or_mean | VB_S2_total_or_mean | affected_villages | maximum_abs_difference | median_difference | Pearson | Spearman | valid_N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J | count | 24448.0 | 24448.0 | 0 | 0.0 | 0.0 | 1.0 | 1.0 | 456 |
| J | density | 214.41937894124442 | 214.41937894124442 | 0 | 0.0 | 0.0 | 1.0 | 1.0 | 456 |
| J | per_road_km | 7.846954512423028 | 7.846954512423028 | 0 | 0.0 | 0.0 | 1.0 | 1.0 | 456 |
| JU | count | 26494.0 | 26494.0 | 0 | 0.0 | 0.0 | 1.0 | 1.0 | 456 |
| JU | density | 226.03818250165006 | 226.03818250165006 | 0 | 0.0 | 0.0 | 1.0 | 1.0 | 456 |
| JU | per_road_km | 8.308482699083775 | 8.308482699083775 | 0 | 0.0 | 0.0 | 1.0 | 1.0 | 456 |

四規格VB-S1/S2數值目前一致，不另展開21相關或增加VB事故模型。原精確座標未命中共界不代表真實道路不在行政邊界附近。

### Table 10 — Environmental Associations（全部21組）

| candidate | existing_X | Pearson | Spearman | valid_N | missing_pair_N | candidate_zero_N | X_zero_N | shared_area_denominator | road_length_nested_inverse_structure | mathematical_dependency_flag | undefined_reason | measurement_limitation | role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| osm_junction_node_count_candidate | population_density | -0.5321958429906399 | -0.5859833129698181 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_count_candidate | elderly_ratio | -0.08646353046643795 | -0.09957491538902981 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_count_candidate | children_ratio | 0.03856933422115103 | 0.08811816591690191 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_count_candidate | osm_road_density | -0.24868976594937336 | -0.20323601193252328 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_count_candidate | osm_major_road_ratio | 0.1325140180852552 | 0.1385249750291072 | 456 | 0 | 0 | 238 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_count_candidate | observed_signal_location_density | -0.19970312632205375 | -0.17971528786918375 | 456 | 0 | 0 | 27 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_count_candidate | crosswalk_area_ratio | -0.2529381249096264 | -0.2663504705107069 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | population_density | 0.6773677737654654 | 0.7346560729377728 | 456 | 0 | 0 | 0 | True | False | True | nan | Same-area ratios share1/A; inverse/nested roadL requires inclusive/effective distinction | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | elderly_ratio | 0.15583376603582927 | 0.1617662655207283 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | children_ratio | 0.11658814592649618 | 0.06832119855268538 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | osm_road_density | 0.861256471759926 | 0.8637595503655622 | 456 | 0 | 0 | 0 | True | False | True | nan | Same-area ratios share1/A; inverse/nested roadL requires inclusive/effective distinction | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | osm_major_road_ratio | -0.18595322622325536 | -0.14216869953753117 | 456 | 0 | 0 | 238 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | observed_signal_location_density | 0.48735319753527223 | 0.5222598348641813 | 456 | 0 | 0 | 27 | True | False | True | nan | Same-area ratios share1/A; inverse/nested roadL requires inclusive/effective distinction | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_node_density_candidate | crosswalk_area_ratio | 0.6670398191753641 | 0.6928653058331741 | 456 | 0 | 0 | 0 | True | False | True | nan | Same-area ratios share1/A; inverse/nested roadL requires inclusive/effective distinction | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | population_density | 0.5581539230498103 | 0.5693132848954571 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | elderly_ratio | 0.03520864500932215 | 0.0065418975818607285 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | children_ratio | 0.09742665209729204 | 0.04986768385363342 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | osm_road_density | 0.471454049023707 | 0.4210671857222589 | 456 | 0 | 0 | 0 | False | True | True | nan | Same-area ratios share1/A; inverse/nested roadL requires inclusive/effective distinction | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | osm_major_road_ratio | -0.44843066544491944 | -0.40956765899347153 | 456 | 0 | 0 | 238 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | observed_signal_location_density | 0.31015944052046485 | 0.3190844486711317 | 456 | 0 | 0 | 27 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |
| osm_junction_nodes_per_road_km_candidate | crosswalk_area_ratio | 0.4128436721162651 | 0.40325025659587443 | 456 | 0 | 0 | 0 | False | False | False | nan | OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth | Fixed21 descriptive environmental pairs, no iid p or CI |

每組N456、無事故Outcome、無一般iid p/CI或正式檢定。J/A與人口密度.677368、號誌密度.487353、行穿面積比.667040皆涉及共同A；設施不是真值。J/L與major比−.448431，與人口密度.558154，呈不同描述輪廓；低相關不證明事故解釋力較佳。J原量與密度的研究對象不同，原尺度圖僅描述，未另外新增J×A/L相關。

### Table 11 — EXT-I1–I4 Design Diagnostics

| design | eligible_N | design_columns | rank | maximum_VIF | condition_original | condition_reporting_increment | condition_continuous_zscore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| REG-S3 | 456 | 17 | 17 | 2.979294873242518 | 2111454.11833455 | 101.68796779370486 | 18.824711240977127 |
| EXT-I1 | 456 | 18 | 18 | 7.7408378499200055 | 2114623.646080991 | 115.11278222332054 | 24.017910585173805 |
| EXT-I2 | 456 | 18 | 18 | 2.9903786923443176 | 2115555.7615953265 | 103.147723133543 | 22.51588161218117 |
| EXT-I3 | 456 | 17 | 17 | 2.981608867482959 | 2113175.479496845 | 98.64015849086469 | 19.880072529765272 |
| EXT-I4 | 456 | 18 | 18 | 2.9835924409990526 | 2114376.211846207 | 102.21834865064227 | 20.527008296933836 |
| EXT-I4-free-logA | 456 | 19 | 19 | 8.334655888172529 | 2118109.01849025 | 107.04953294154777 | 24.7455011310496 |

完整奇異值、欄名、sample ID SHA、原樣本matched reference與每區變異另JSON／CSV。全部N456、缺失0，沒有零變異連續X；固定效果沿原population_district_code排序基準，原REG-S3 condition_z=18.824711與U62相同。最初中文名參照僅影響參數化條件數，已改回原區碼；只重做35 X投影，實際70、最終unique35。VIF不用來自動刪原核心變數，沒有EXT-I5/I6或三個恆等對數同模。

### Table 12 — Candidate Adoption Recommendation

| Candidate | Classification | Priority | Evidence | Recommended_role | Limitation |
| --- | --- | --- | --- | --- | --- |
| osm_junction_nodes_per_road_km_candidate | Conditional adoption | 1 | {'road_density_Pearson': 0.471454049023707, 'road_density_Spearman': 0.4210671857222589, 'EXT_I2_max_VIF': 2.9903786923443176, 'eligible_N': 456} | Preferred limited supplementary network-configuration candidate, subject to final student adoption | Topology per inclusive road km, not physical intersection density；Different road denominator from original effective road length retained；J/JU perkm rank agreement0.966449, U concentrated; retain one bounded definition sensitivity；No accident predictive/causal evidence |
| osm_junction_node_density_candidate | Conditional adoption | 2 | {'road_density_Pearson': 0.861256471759926, 'road_density_Spearman': 0.8637595503655622, 'EXT_I1_max_VIF': 7.7408378499200055, 'EXT_I3_max_VIF': 2.981608867482959} | Descriptive density map and limited EXT-I3 replacement comparison; simultaneous EXT-I1 lower priority | Shared1/A；High overlap with road density; not exact duplicate；No automatic deletion of original road density or other core X；Replacement is separate exploratory matched-sample comparison, original main model unchanged |
| osm_junction_node_count_candidate | Descriptive-only | 3 | {'EXT_I4_max_VIF': 2.9835924409990526, 'EXT_I4_free_logA_max_VIF': 8.334655888172529} | Retain scale description and design audit; do not prioritize another accident model now | Raw amount depends on geographic scale and network representation；Area adjustment changes estimand and raises joint collinearity；No proof that counts mainly reflect area or offer accident explanatory benefit |

### Table 13 — Proposed Supplementary Research

| Question | Candidate | Models | Additional_budget | Limitations | Approval |
| --- | --- | --- | --- | --- | --- |
| RD與路口附近事故比例的條件關聯在加入拓樸資訊後是否改變？ | J/L first; J/A replacement; one JU/L sensitivity | Common-sample REG-S3 reference + EXT-I2 + EXT-I3 + one JU definition sensitivity | Proposed maximum4; current authorized0; reuse identical original reference if available | Post-U62 exploratory; no mediation/causal/risk claim; core original model preserved | Not approved / not executed; original171 unchanged |

EXT-I1高重疊及EXT-I4自由面積較高VIF保留設計證據，不優先增加模型；同樣本比較不可因變更樣本誤判係數差異。

### Table 14 — Final Status

| Item | Actual_result |
| --- | --- |
| phase1_student_approval | True |
| original16_QA_accepted | True |
| supplemental8_QA_accepted | True |
| physical_ground_truth_verified | False |
| all24_limited_QA_accepted | True |
| fullcity_gate | A |
| fullcity_candidate_constructed | True |
| primary_method | INT-S1 |
| INT_S2_D10 | Deferred |
| INT_S2_D20 | Deferred |
| primary_boundary | VB-S1 |
| sensitivity_boundary | VB-S2 |
| primary_definition | J |
| sensitivity_definition | J+U |
| formal_feature_adoption | False |
| formal_original_data_merged | False |
| accident_outcome_correlations | 0 |
| real_accident_outcome_fits | 0 |
| X_only_projection_unique | 35 |
| X_only_projection_actual | 70 |
| environment_pairs | 21 |
| core_H | 6 |
| primary_comparisons | 11 |
| primary_models | 7 |
| model_budget | 171 |
| official_research_progress | 0.74 |
| new_findings_approved | 0 |
| unit62c_authorized | False |
| unit63_authorized | False |
| unit64_authorized | False |
| unit65_authorized | False |
| traffic_VKT_authorized | False |
| git_writes | 0 |
| final_unit62b_technical_student_acceptance | False |
| pending_decisions | ['Final fullcity technical acceptance', 'Whether to adopt isolated J, J/A, J/L candidate(s) formally', 'Keep bounded JU/VB2 sensitivity as appropriate', 'Approve or reject up to4 separately budgeted supplementary fits', 'Separately authorize original Unit6.3'] |
| professor_team_acceptance | False |
| stop_after_delivery | True |

## C. Research Interpretation and Limits

道路拓樸交會節點頻率和道路總量在概念上不同。J/A與RD高相關，含相同面積分母及城市密集路網共同分布，不是兩變數完全重複的證明；EXT-I1 maxVIF7.74增加解釋成本。J/L與RD相關較低且EXT-I2 maxVIF2.99，較適合一個有限補充問題；仍與網絡表示、原inclusive路長及通行標籤相依，沒有事故解釋能力的證據。J的原量圖可描述里域與路長尺度，但未證明面積主要造成J，亦不將原量自動當控制暴露。

相容分母L取已驗收PBF原15道路類別inclusive線聯集km，原effective／inclusive與major線長各欄完整保持；L正值456。ID=IR×RD僅對同L與A成立，不任意套用原effective RD。原固定geometry.area為A，不取AREA、不重投影修界、不改洞／微重疊。VB-S2只對合法精確共界1/k，正面積重疊／孔洞不硬分配；權重和1不代表實體真實性。

U包含通行／高度／重訪表示等原政策疑義，地理集中不能當作誤判率。J/JU一致性高但局部差異仍可能重要；U最多及比例最高都保存分母，不自動刪里。未觀測稀有類型不等於不存在，已接受的有限QA不能冒充地面真值，area:highway-only沒有新的獨立驗證。全市結果沿固定快取有效，不能外推任何新的道路來源／快照／整合方法。

本輪是隔離候選與環境設計可行性研究，沒有事故Outcome相關、模型、空間推論或新Finding。新原量／比例候選不能改善缺交通暴露、同期actual-use、來源年份與生態因果辨識等既有限制。候選正式採用與補充模型授權分開；建議結束本次資料擴張，先共同審閱新候選，再另決定原6.3，不自動新增6.2C或大規模暴露研究。

## D. Technical Delivery and Validation

| path | clean_kernel | code_cells | embedded_PNG | errors | seconds | sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| data/code/prepare_unit62b_city_candidates.ipynb | True | 4 | 0 | 0 | 3.8860531999962404 | a67ad38c85b0962ad8eb3ac847d82c1699498815376a957d6f134848106913ce |
| data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb | True | 5 | 0 | 0 | 3.9017978000920266 | 7e86dae7e444d43f9263261d5bc0e7684f2b2bcbeedbc8405eb6ff6768d3e7b2 |
| finding/taipei_historical_osm_topology_intersection_full_city.ipynb | True | 42 | 14 | 0 | 4.148530900012702 | 3ea68482af00f19857d639624a2d03ef561da5e455b2dda8a1f63870925830f4 |

獨立203斷言群通過，原55285點covers集合完整核對、5472計數／密度／每公里值另以Counter與原polygon重建；Pearson/Spearman用pandas獨立式、VIF用逆相關矩陣對照投影，rank用QR及scipy奇異值核對。不重叫生產Helper自證，不重新解析PBF或跑原道路／Pilot。另18個guard拒絕案例，沒有真的執行被禁止操作。原2452前序檔、第一階段109 manifest與前一續篇72輸出保持；PROJECT唯一例外以各起始bytes還原前綴核對，原expected pins未被新觀測baseline替換。

正式Notebook遵教師Background原欄位順序、套件、六表實際前十筆、全使用欄位numeric／categorical摘要（ID與Boolean按類別、SD ddof1、linear quantile、top10百分比分母全非缺失），22研究章節與14圖；沒有HTML。三次review只讀saved-file，新增相關／X投影／GIS／PBF／fit0；無套件／原環境／ACL／安全變更，沿既有Windows DSSI kernel連線。ModeA本機，FullModeB／跨機器未驗證，原ZIP／來源權利依賴保持。

Git維持學生合法新main／HEAD／cached origin/main=f137dc0d23cc041bd026a39de98f250d0c2e7350，stage空；tracked diff僅PROJECT，其餘本批次新檔待學生檢閱。cached ref非即時push證據，未fetch／stage／commit／push／pull／reset／clean／換分支。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任與三共同作者，Codex協助本輪實作與核對；個別人工作業、教授／全組與全市最終技術驗收未確認。

### Technical Acceptance

| number | criterion | status | qualification |
| --- | --- | --- | --- |
| 1 | 原Checkpoint正確恢復 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 2 | 未重做已驗收工作 | Pass | 原已驗收PBF／分類／路長／Pilot與QA不重做；原區碼參照修正只重做X投影，實際70已記錄。 |
| 3 | 原歷史成果保持 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 4 | 第一階段學生驗收登錄 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 5 | 16案QA核准登錄 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 6 | 8案補充範圍保持 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 7 | OLD01中心Node核對 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 8 | OLD08中心Node核對 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 9 | OLD10中心Node核對 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 10 | OLD03真實共界查詢 | Pass | 固定查詢完成但真實目標未觀測；限制已由學生實際接受，不宣稱fallback真實驗證通過。 |
| 11 | OLD04非唯一配對查詢 | Pass | 固定查詢完成但真實目標未觀測；限制已由學生實際接受，不宣稱fallback真實驗證通過。 |
| 12 | NEW09同座標不同Node查詢 | Pass | 固定查詢完成但真實目標未觀測；限制已由學生實際接受，不宣稱fallback真實驗證通過。 |
| 13 | NEW12 Area highway查詢 | Pass | 固定查詢完成但真實目標未觀測；限制已由學生實際接受，不宣稱fallback真實驗證通過。 |
| 14 | NEW11邊界證據 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 15 | Fallback政策正確 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 16 | INTS2正式暫緩 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 17 | INTS1精確變數命名 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 18 | J與U定義明確 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 19 | J+U敏感度契約 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 20 | VB-S1/S2契約 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 21 | 全市建置閘門正確 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 22 | 必要人工核准未被略過 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 23 | 456里候選資料或合法停止 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 24 | 相容道路分母 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 25 | 不確定性診斷 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 26 | 定義敏感度 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 27 | 邊界敏感度 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 28 | 全市敘述統計 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 29 | 全市候選地圖 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 30 | 21組環境相關 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 31 | EXT-I1-I4共線性診斷 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 32 | 候選變數採用建議 | Pass | 採用為有條件建議；補充fit最多4僅提案、當前授權0，原171不變。 |
| 33 | 有限補充模型提案 | Pass | 採用為有條件建議；補充fit最多4僅提案、當前授權0，原171不變。 |
| 34 | Notebook乾淨執行 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 35 | 獨立驗證 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 36 | 負向授權測試 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 37 | 原正式研究契約保持 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 38 | 正式模型預算171 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 39 | 研究進度74% | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 40 | 新事故Outcome分析為零 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 41 | 正式事故模型擬合為零 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 42 | 正式新增變數為零 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 43 | Git寫入為零 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 44 | 最終Checkpoint及Manifest | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |
| 45 | 最終學生研究交接 | Pass | 授權範圍內技術完成，不代表實體真值、候選正式採用或教授／全組驗收。 |

45項指授權範圍技術與誠實限制／交接完成；全市最終學生技術接受及候選正式採用仍Pending，不由這份技術表自動核准。

### Formal Artifacts

- [研究Notebook](../../../../../finding/taipei_historical_osm_topology_intersection_full_city.ipynb)

- [處理Notebook](../../../../../data/code/prepare_unit62b_city_candidates.ipynb)

- [共用資料文件](../../../../../data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb)

- [456里候選主表](../../../../../data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv)

- [四規格明細](../../../../../data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_specifications.csv)

- [候選採用建議](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/junction_candidate_adoption_proposal.json)

- [有限補充模型提案](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/junction_supplementary_model_proposal.json)

- [最終交接](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/unit62b_final_student_decision_handoff.json)

- [Checkpoint](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/unit62b_city_checkpoint.json)

- [本批次Manifest](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/delivery_manifest_city.json)

- [普通節點數 J（VB-S1）](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/01-map-J.png)

- [普通節點密度 J/A（VB-S1）](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/02-map-density.png)

- [每公里普通節點 J/L（相容 inclusive 道路）](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/03-map-perkm.png)

- [不確定節點數 U](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/04-map-U.png)

- [不確定比例 U/(J+U)，不是誤判率](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/05-map-U-share.png)

- [定義敏感度：(J+U)/A − J/A](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/06-map-definition.png)

- [邊界敏感度：VB-S2 − VB-S1 普通節點數](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/07-map-boundary.png)

- [全456里觀測分布；不刪高不確定里](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/08-uncertainty-distributions.png)

- [不確定性集中與原因；不是誤判率](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/09-uncertainty-top10-reasons.png)

- [普通與不確定原Node的空間分布](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/10-J-U-spatial.png)

- [主定義與寬鬆敏感度；虛線為1:1，非真值界限](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/11-definition-sensitivity.png)

- [同尺度完整環境相關；†與 J/A 共用面積分母](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/12-environment21.png)

- [原REG-S3區碼參照相同；全部滿秩，非模型收斂保證](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/13-design-diagnostics.png)

- [數量、面積與道路量不同；上排只尺度描述，未新增相關配對](../../../../../finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/14-scale-network-comparison.png)

逐檔bytes／SHA以本批次Manifest封存後核對；Manifest自身、post-seal結果及兩份敘述報告排除避免循環。前一StatusB的manifest及報告原樣保持，PROJECT是有版本化紀錄的唯一前序更新例外。

**保存交付即STOP。** 全市候選建置與已授權診斷完成，下一個合法工作為學生審查全市技術成果、各候選正式採用與有限補充模型範圍；Unit6.3需另行授權。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2B full-city junction candidate construction and diagnostics`。Codex未做Git寫入。
