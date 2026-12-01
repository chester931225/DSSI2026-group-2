# Unit 6.2B — Historical OSM Topology Reconstruction & Intersection Feature Construction Completion Report

2026-12-02；繁體中文；Mode A；**完成本輪到人工QA閘門的技術交付；Status B，暫停全市建置，立即STOP。**

## A. Executive Summary

**指定歷史PBF已取得並確認與原SHP精確同快照。原Node–Way缺漏問題已改善，原24里INT-S1 Pilot完成；尚未取得官方實體路口真值或必要學生QA，INT-S2受阻，全456里路口候選未建置。** 原Chapter6主線保持，依本次明示驗收Unit6.2／6.2A，正式進度74%；選Option A＋有限B。

1. PBF為Geofabrik指定 `taiwan-250101.osm.pbf`，289,603,818bytes；SHA `8d599ada093fa2d8fe9ec0480992d1bb0a4d9cd0196051047557e189d36b5f9a`。實際Header2025-01-01T21:21:00Z、sequence4288、generator osmium/1.14.0，與原ZIP README一致。官方歷史.md5回覆404，只完成本地SHA與檔案完整解析，沒有宣稱官方checksum已核對。[官方歷史目錄](https://download.geofabrik.de/asia/taiwan/)。
2. 原15類／六major資格保持。研究區40,322唯一Way ID與highway/fclass全一致；456里依原inclusive及effective線聯集／共界政策計算，最大effective絕對差5.093e-11m、inclusive 5.821e-11m，屬浮點運算。原道路長度未替換。
3. 全臺22,817,280 Nodes、1,593,597 Ways、38,711 Relations；541,064條原資格道路、4,440,415個參照，缺失0。區域保守bbox取54,442條完整Way及266,848個Node，292,891條唯一無向實體edge；沒有按里先裁斷。這些是完整Way抽取的網絡規模，不是臺北市路口總數。
4. 原24里唯一內部共1,369個普通INT-S1拓樸交會節點、188不確定、28匝道網絡節點、4圓環入口節點。原GEO-P1為1,553未確認代理；新數較少不代表更準確。普通Node數不是確認實體路口數。
5. 原2,013幾何交點中1,584個在0.10m內有拓樸degree≥3 Node的表示位置，429無；0.10m只供表示比較，不用來連接道路。原303高度衝突點中277無近位置拓樸Node，25仍不確定，1附近有普通候選但原相交Way並未全部共享該Node；不能說303問題都解決。另2個普通Pilot節點未對應原GEO-P1，完整反向表保留。
6. INT-S2-D10/D20沒有獨立同entity證據，**Blocked**；距離只是必要條件之一，不盲合併。圓環連通標記成分與入口分開，匝道／普通路口分開；高度衝突、private/no、area highway、Way重訪與共點分支都保留不確定。橋頭與隧道口仍保留原連接，不一律排光。
7. 原12個QA中心、半徑與問題保持，另12個問題導向QA，中心彼此≥300m；缺少目標的fallback明示。24案全部學生人工Pending，無虛構簽核、precision、recall或accuracy。
8. **全市Gate Status B：INT-S1技術候選可供審查，必要人工QA未核准；INT-S2分別Status C。** 未產生全456里路口表或全NA／零空殼；21組環境比較、EXT-I1–I4 VIF與全市路口圖均未執行。不能斷言已提供原道路密度以外的實證增量資訊。
9. 建議先審閱INT-S1作條件式描述候選，暫緩實體整合與正式採用。J、J/A、J/L仍需合格全市建置與人工採用決策；四個延伸模型僅事後提案，不改原H6、11比較或171預算。
10. 隔離 `data/temp/unit62b/topology-env` 安裝osmium4.3.2及5項依賴；原DSSI .venv前後套件／kernel fingerprint一致。原Notebook繼續DSSI。原始SHP/B3/Association/Feature Registry、Findings01–07、E62候選完整保持；正式新變數0、事故Outcome新關聯／fit0、分群0、新Finding核准0、Git寫入0。

## B. Required Numerical Summary Tables

### Table 1 — Historical Data Acquisition

| Item | Original SHP | New PBF | Consistency |
| --- | --- | --- | --- |
| Source | Geofabrik taiwan-250101-free.shp.zip | 指定taiwan-250101.osm.pbf | Same provider and target date |
| Actual timestamp | 2025-01-01T21:21:00Z | 2025-01-01T21:21:00Z | Exact snapshot verified |
| Original CRS / working | EPSG4326 /3826 | OSM lon/lat /3826 | 同一投影處理，未覆寫來源 |
| Node IDs / ordered refs | Not preserved | Available, unresolved0 | 拓樸證據改善 |
| Regional unique ways | 40322 | 40322 under same study mask | 全ID／分類一致 |
| Bytes | 215526345 | 289603818 | 各自固定SHA，不互換 |

PBF header bbox為(118.1036,20.72799)–(122.9312,26.60305)，不是原道路圖徵實際extent；extent定義不同不當時間差。完整原metadata與source SHA另存。原PBF研究上不可修改，Git只交來源manifest／程式，raw檔依nested .gitignore排除。[ODbL來源與姓名標示](https://www.openstreetmap.org/copyright)。

### Table 2 — Road Network Reconstruction

| indicator | actual | limitation |
| --- | --- | --- |
| raw_regional_nodes | 266848 | Regional complete-Way extraction context; not city physical-intersection census |
| regional_ways | 54442 | Regional complete-Way extraction context; not city physical-intersection census |
| physical_undirected_edges | 292891 | Regional complete-Way extraction context; not city physical-intersection census |
| physical_branch_incidences | 585782 | Regional complete-Way extraction context; not city physical-intersection census |
| dead_end_nodes | 15823 | Regional complete-Way extraction context; not city physical-intersection census |
| degree2_nodes | 195740 | Regional complete-Way extraction context; not city physical-intersection census |
| degree_ge3_nodes | 55285 | Regional complete-Way extraction context; not city physical-intersection census |
| simplified_anchors | 75193 | Regional complete-Way extraction context; not city physical-intersection census |
| simplified_segments | 101239 | Regional complete-Way extraction context; not city physical-intersection census |
| original_physical_edge_length_m | 8.41791e+06 | Regional complete-Way extraction context; not city physical-intersection census |
| simplified_length_m | 8.41791e+06 | Regional complete-Way extraction context; not city physical-intersection census |
| unresolved_references | 0 | Regional complete-Way extraction context; not city physical-intersection census |

degree2鏈簡化保留端點、路口及class/grade/access轉變點；所有原edge恰分配一次，線長8417914.162274m→8417914.162274m。雙向通行不增加無向分支；6組同node-pair多Way去重並留診斷。197條Way重訪原Node，涉及候選保守不確定，沒有刪除原連接。複雜平行／近同向分支仍可能影響物理岔數，保留人工QA。

### Table 3 — Original versus New Road Length（原24里；完整456里另CSV）

| district_name | standard_village_name | original_effective_road_km | pbf_effective_road_km | original_inclusive_road_km | pbf_inclusive_road_km |
| --- | --- | --- | --- | --- | --- |
| 中山區 | 劍潭里 | 30.0578 | 30.0578 | 30.0578 | 30.0578 |
| 中山區 | 正守里 | 5.2223 | 5.2223 | 5.2223 | 5.2223 |
| 中正區 | 林興里 | 9.15514 | 9.15514 | 9.15514 | 9.15514 |
| 中正區 | 廈安里 | 3.58233 | 3.58233 | 3.58233 | 3.58233 |
| 信義區 | 泰和里 | 5.36717 | 5.36717 | 5.36717 | 5.36717 |
| 信義區 | 四維里 | 2.30877 | 2.30877 | 2.30877 | 2.30877 |
| 內湖區 | 大湖里 | 11.4295 | 11.4295 | 11.4295 | 11.4295 |
| 內湖區 | 瑞陽里 | 6.64385 | 6.64385 | 6.64385 | 6.64385 |
| 北投區 | 大屯里 | 10.8274 | 10.8274 | 10.8274 | 10.8274 |
| 北投區 | 尊賢里 | 3.08053 | 3.08053 | 3.08053 | 3.08053 |
| 南港區 | 九如里 | 34.1029 | 34.1029 | 34.1029 | 34.1029 |
| 南港區 | 聯成里 | 4.3012 | 4.3012 | 4.3012 | 4.3012 |
| 士林區 | 平等里 | 15.9135 | 15.9135 | 15.9135 | 15.9135 |
| 士林區 | 舊佳里 | 6.28527 | 6.28527 | 6.28527 | 6.28527 |
| 大同區 | 大有里 | 3.86559 | 3.86559 | 3.86559 | 3.86559 |
| 大同區 | 建明里 | 6.62903 | 6.62903 | 6.62903 | 6.62903 |
| 大安區 | 群英里 | 0.635487 | 0.635487 | 0.635487 | 0.635487 |
| 大安區 | 誠安里 | 5.25969 | 5.25969 | 5.25969 | 5.25969 |
| 文山區 | 指南里 | 28.801 | 28.801 | 28.801 | 28.801 |
| 文山區 | 興家里 | 5.92345 | 5.92345 | 5.92345 | 5.92345 |
| 松山區 | 精忠里 | 27.2408 | 27.2408 | 27.2408 | 27.2408 |
| 松山區 | 新聚里 | 6.61635 | 6.61635 | 6.61635 | 6.61635 |
| 萬華區 | 騰雲里 | 5.37698 | 5.37698 | 5.37698 | 5.37698 |
| 萬華區 | 和平里 | 6.00481 | 6.00481 | 6.00481 | 6.00481 |

原effective與inclusive分開，不用扣共界的原L強行代替保留邊界網絡的分母。完整[456里相容性表](../../../data/processed/unit62b_intersection_pilot/road_length_compatibility.csv)保留逐里絕對／相對差；effective絕對差mean 2.386e-12m、median 9.095e-13m、P95 1.091e-11m、max 5.093e-11m；無達預先1%且10m異常旗標者。這是道路相容性表，不是全市路口特徵表。

### Table 4 — Pilot Intersection Comparison（全部24里）

| district_name | standard_village_name | GEO_P1 | INT_S1_ordinary_count | INT_S2_D10_count | INT_S2_D20_count | uncertain_count | ramp_junction_node_count | roundabout_entry_node_count |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 中山區 | 劍潭里 | 197 | 103 | NA | NA | 99 | 2 | 4 |
| 中山區 | 正守里 | 37 | 32 | NA | NA | 2 | 5 | 0 |
| 中正區 | 林興里 | 80 | 53 | NA | NA | 26 | 4 | 0 |
| 中正區 | 廈安里 | 43 | 41 | NA | NA | 2 | 0 | 0 |
| 信義區 | 泰和里 | 55 | 55 | NA | NA | 0 | 0 | 0 |
| 信義區 | 四維里 | 37 | 37 | NA | NA | 0 | 0 | 0 |
| 內湖區 | 大湖里 | 53 | 51 | NA | NA | 0 | 2 | 0 |
| 內湖區 | 瑞陽里 | 77 | 77 | NA | NA | 0 | 0 | 0 |
| 北投區 | 大屯里 | 47 | 46 | NA | NA | 3 | 0 | 0 |
| 北投區 | 尊賢里 | 38 | 38 | NA | NA | 0 | 0 | 0 |
| 南港區 | 九如里 | 115 | 108 | NA | NA | 10 | 2 | 0 |
| 南港區 | 聯成里 | 45 | 45 | NA | NA | 0 | 0 | 0 |
| 士林區 | 平等里 | 57 | 55 | NA | NA | 3 | 0 | 0 |
| 士林區 | 舊佳里 | 67 | 66 | NA | NA | 2 | 0 | 0 |
| 大同區 | 大有里 | 36 | 36 | NA | NA | 0 | 0 | 0 |
| 大同區 | 建明里 | 63 | 55 | NA | NA | 10 | 2 | 0 |
| 大安區 | 群英里 | 5 | 5 | NA | NA | 0 | 0 | 0 |
| 大安區 | 誠安里 | 53 | 44 | NA | NA | 6 | 4 | 0 |
| 文山區 | 指南里 | 76 | 67 | NA | NA | 10 | 0 | 0 |
| 文山區 | 興家里 | 53 | 54 | NA | NA | 0 | 0 | 0 |
| 松山區 | 精忠里 | 180 | 167 | NA | NA | 12 | 3 | 0 |
| 松山區 | 新聚里 | 51 | 51 | NA | NA | 1 | 0 | 0 |
| 萬華區 | 騰雲里 | 21 | 20 | NA | NA | 2 | 0 | 0 |
| 萬華區 | 和平里 | 67 | 63 | NA | NA | 0 | 4 | 0 |

原GEO-P1不是真值，普通／特殊／不確定Node與整合實體的計量單位不同。具體新位置Node274800378（劍潭里）及9160843799（興家里）距最近原GEO-P1約21.27／8.94m；這只表示新舊表示／規則不同，沒有獨立地面證據證明新方法較準。

### Table 5 — Pilot Candidate Features（INT-S1 / VB-S1）

| district_name | standard_village_name | original_road_density | INT_S1_ordinary_count | INT_S1_density | INT_S1_per_inclusive_road_km |
| --- | --- | --- | --- | --- | --- |
| 中山區 | 劍潭里 | 11.9777 | 103 | 41.0445 | 3.42673 |
| 中山區 | 正守里 | 46.5162 | 32 | 285.031 | 6.12756 |
| 中正區 | 林興里 | 19.7473 | 53 | 114.319 | 5.7891 |
| 中正區 | 廈安里 | 43.459 | 41 | 497.391 | 11.4451 |
| 信義區 | 泰和里 | 7.63549 | 55 | 78.2445 | 10.2475 |
| 信義區 | 四維里 | 40.4826 | 37 | 648.769 | 16.0259 |
| 內湖區 | 大湖里 | 3.91186 | 51 | 17.4552 | 4.46213 |
| 內湖區 | 瑞陽里 | 34.0822 | 77 | 395.001 | 11.5897 |
| 北投區 | 大屯里 | 2.4699 | 46 | 10.4933 | 4.24846 |
| 北投區 | 尊賢里 | 39.6414 | 38 | 488.997 | 12.3355 |
| 南港區 | 九如里 | 4.7159 | 108 | 14.9347 | 3.16688 |
| 南港區 | 聯成里 | 34.6611 | 45 | 362.631 | 10.4622 |
| 士林區 | 平等里 | 2.47521 | 55 | 8.55479 | 3.45619 |
| 士林區 | 舊佳里 | 37.3571 | 66 | 392.277 | 10.5007 |
| 大同區 | 大有里 | 18.6362 | 36 | 173.558 | 9.31293 |
| 大同區 | 建明里 | 45.0546 | 55 | 373.811 | 8.29684 |
| 大安區 | 群英里 | 9.23225 | 5 | 72.6393 | 7.86799 |
| 大安區 | 誠安里 | 48.8682 | 44 | 408.808 | 8.36552 |
| 文山區 | 指南里 | 4.42543 | 67 | 10.2949 | 2.32631 |
| 文山區 | 興家里 | 37.1414 | 54 | 338.593 | 9.1163 |
| 松山區 | 精忠里 | 11.8002 | 167 | 72.341 | 6.13051 |
| 松山區 | 新聚里 | 44.2979 | 51 | 341.456 | 7.70818 |
| 萬華區 | 騰雲里 | 10.9608 | 20 | 40.7694 | 3.71956 |
| 萬華區 | 和平里 | 42.3045 | 63 | 443.841 | 10.4916 |

原road density為effective km/km²；新候選density為Node/km²、每km為Node／PBF相容inclusive km。J/A=(J/L)×(L/A)只以同一inclusive L成立；不能把表中原effective RD無條件帶入。分母包含原15類道路，普通路口計數排除特殊／不確定節點；每km不是行駛車公里或交通暴露。實體確認數全NA，S2全NA，真正觀測零與缺失分開。

### Table 6 — Road Topology QA（原12＋新12）

| qa_case_id | target | node_id | method_prediction | fallback | review_status |
| --- | --- | --- | --- | --- | --- |
| OLD-01 | bridge conflict | 2490691766 | ramp_network_junction | NA | Pending |
| OLD-02 | tunnel conflict | 3885537658 | uncertain | NA | Pending |
| OLD-03 | boundary | 1491309766 | ordinary_topological_junction | No observed separated case satisfying target category; first unused point >=300m from earlier centres, not claimed as target. | Pending |
| OLD-04 | overlap nonunique | 3800441809 | ordinary_topological_junction | No observed separated case satisfying target category; first unused point >=300m from earlier centres, not claimed as target. | Pending |
| OLD-05 | three geometric branches | 3647066603 | ordinary_topological_junction | NA | Pending |
| OLD-06 | four geometric branches | 1491310146 | ordinary_topological_junction | NA | Pending |
| OLD-07 | many geometric branches | 1506322821 | ordinary_topological_junction | NA | Pending |
| OLD-08 | ramp links | 385078561 | ordinary_topological_junction | NA | Pending |
| OLD-09 | no endpoint identity | 3787085762 | ordinary_topological_junction | NA | Pending |
| OLD-10 | tunnel present uncertain | 4449312417 | ordinary_topological_junction | NA | Pending |
| OLD-11 | multi-line complex candidate | 667387845 | ordinary_topological_junction | NA | Pending |
| OLD-12 | nearby distinct candidates <=20m | 3795927459 | ordinary_topological_junction | NA | Pending |
| NEW-01 | shared_node_T3 | 251474554 | ordinary_topological_junction | NA | Pending |
| NEW-02 | shared_node_cross4 | 260240902 | ordinary_topological_junction | NA | Pending |
| NEW-03 | five_plus | 632257939 | ordinary_topological_junction | NA | Pending |
| NEW-04 | roundabout | 709804632 | roundabout_entry_node | NA | Pending |
| NEW-05 | ramp | 48076213 | uncertain | NA | Pending |
| NEW-06 | bridge_end_connection | 320480981 | uncertain | NA | Pending |
| NEW-07 | height_conflict | 619120462 | uncertain | NA | Pending |
| NEW-08 | access_restriction | 632664130 | uncertain | NA | Pending |
| NEW-09 | coincident_distinct_node_branch | 293868000 | ordinary_topological_junction | No target satisfying300m separation; deterministic first unused separated node, not claimed as target | Pending |
| NEW-10 | nearby_independent_candidate | 293922564 | ordinary_topological_junction | NA | Pending |
| NEW-11 | boundary_near_candidate | 314697918 | ordinary_topological_junction | NA | Pending |
| NEW-12 | area_highway | 305937176 | ordinary_topological_junction | No target satisfying300m separation; deterministic first unused separated node, not claimed as target | Pending |

24個案例均有原SHP／PBF、GEO／新Node、S2受阻與保留問題。原12位置半徑逐欄核對，新增問題類型依固定順序、最小ID與≥300m規則選樣，非事故效果選樣。fallback不當實際目標類型已被觀測。資料文件有精確EPSG3826中心、原Way IDs及待審欄；圖資內部檢查不替代學生／地面真值。

### Table 7 — Full-city Construction Gate

| requirement | status | evidence |
| --- | --- | --- |
| Specified historical source | Pass | historical_pbf_source_manifest.json |
| Source SHA and complete file | Pass | pbf_parse_execution.json |
| ODbL rights and attribution | Pass | historical_pbf_source_manifest.json |
| Snapshot compatibility | Pass | snapshot_consistency_review.json |
| Required original node references | Pass | independent_raw_pbf_scan.json |
| Original road classes | Pass | road_class_harmonization_registry.csv |
| Physical branch and simplification | Pass | road_topology_integrity.json |
| Grade/access limitations | Qualified; human QA required | intersection_definition_registry_v2_0.json |
| Artificial topology rules | Pass | intersection_synthetic_tests.json |
| Original24 pilot | Complete | intersection_pilot_results.csv |
| Original12 QA internal review | Complete; human review Pending | pilot_visual_qa_registry.json |
| Complex consolidation | Blocked for INT-S2; no independently verified entity map | intersection_definition_registry_v2_0.json |
| Boundary policy | Pass artificial; real assignments retained without repair | intersection_synthetic_tests.json |
| Road denominator compatibility | Pass | pbf_shp_road_length_comparison.csv |
| Original data and environment protection | Pass | protected_artifact_registry.json |
| Required student QA approval | Pending human review | intersection_pilot_human_review.csv |

**Task29 StatusB：必要人工QA Pending；INT-S1暫停全市建置。** INT-S2另受同entity證據限制而Blocked，不要求其成功才保留INT-S1研究價值。未將Pending改Approved，不繼續搜尋其他日期、套件或方法。

### Table 8 — Full-city Candidate Summary

Not generated。未建立456里路口候選或NA／零空殼，不能報全市路口均值、SD、中位、零值／缺失與地圖。

### Table 9 — Method Sensitivity

| Method | Pilot count | Boundary | Uncertainty | Research role |
| --- | --- | --- | --- | --- |
| GEO-P1 historical | 1553 | 原精確共界0 | 全部未確認 | 原幾何代理，完整保持 |
| INT-S1 /VB-S1 | 1369 ordinary Nodes | 24里精確共界診斷0 | 另188 Nodes | 待人工QA的拓樸候選 |
| INT-S2-D10 | NA | NA | 實體整合未識別 | Blocked |
| INT-S2-D20 | NA | NA | 實體整合未識別 | Blocked |
| Fullcity VB-S2 | NA | 人工1/k政策通過，實際全市未建置 | Pending | Not executed |

0精確共界命中不表示市界／共界交通交會不存在；原孔洞、微重疊與節點近界不修復。完整道路先識別再配對；複雜路口範圍／代表點跨界仍未獲整合證據，不宣稱已處理全市實體邊界。

### Table 10 — Environmental Correlations

Not executed／Not applicable now：尚無合格全市候選。最多3×7=21組保留為條件式設計，無Pearson／Spearman值或增量資訊結論。沒有任何新路口×事故Outcome相關。

### Table 11 — Candidate Model Readiness

| Design | Eligible N | Parameters/rank/VIF | Limitation |
| --- | --- | --- | --- |
| EXT-I1 原REG-S3＋J/A | NA | Not executed | 全市候選未建 |
| EXT-I2 原REG-S3＋J/L | NA | Not executed | 全市候選未建 |
| EXT-I3 J/A取代RD | NA | Not executed | 改變衡量與估計目標，未核准 |
| EXT-I4 J及面積控制／有限定義對照 | NA | Not executed | 样本、面積與推論需另契約 |

### Table 12 — Feature Adoption Recommendation

| Candidate | Conceptual validity | Data quality | Incremental information | Recommendation |
| --- | --- | --- | --- | --- |
| J | OSM普通拓樸Node數，非實體路口處數 | 原ID／分支改善，人工QA Pending | 未評估 | 條件式Pilot描述；正式採用Pending |
| J/A | 拓樸交會空間集中 | 共享A；不確定與共界限制 | 未評估 | 同上 |
| J/L | 相容道路交會頻繁度 | 同原15類inclusive L；非車流 | 未評估 | 同上 |
| INT-S2、實體岔數占比 | 同entity證據不足 | Blocked／NA | 未評估 | 暫緩 |

### Table 13 — Proposed Supplementary Research

| Proposed question | Variable/model | Additional budget | Approval |
| --- | --- | --- | --- |
| EXT-H1／H2 | 原路口Fractional＋J/A，條件係數比較非中介 | 若另核准，至少1個point fit；另定推論與多重比較 | False |
| EXT-H3 | 原模型＋J/L | 至少1個point fit | False |
| 替代道路衡量 | J/A取代RD | 至少1個point fit，估計目標改變 | False |
| 有限定義敏感度 | 另核准單一候選定義 | 至少1個point fit | False |

最多四種優先模型選項、最低四個point fits只是未核准提案，cov-only／matched baseline／對照與多重比較須另凍結；EXT-H4碰撞組成依賴合格細分類別，暫緩另議。原171、84LODO／63cov-only與原11 Holm比較不變；本輪模型fit0。以上為Unit6.2後事後延伸，不冒稱獨立事前預註冊或因果機制。

### Table 14 — Final Execution Status

| Status | Result |
| --- | --- |
| Unit6.2／6.2A student acceptance | True / True; historical artifacts unchanged |
| Official research progress | 74%; no new6.2B weight |
| PBF acquired / snapshot | True / Exact snapshot verified |
| Node references unresolved | 0 |
| Original24 pilot | Complete;1369 ordinary +188 uncertain +28 ramp +4 roundabout entry Nodes |
| INT-S2-D10 /D20 | Blocked /Blocked; NA counts |
| Fullcity gate /construction | B /False; necessary human QA Pending |
| Formal new variables adopted | 0 |
| New accident-outcome correlations /fits | 0 /0 |
| Core H modified /original model budget | 0 /171 |
| New clustering /Finding approval | 0 /0 |
| Traffic /VKT | Deferred /Deferred |
| Unit6.2C /6.3 /6.4 /6.5 authorized | False /False /False /False |
| Git writes /stage | 0 /empty |
| Unit6.2B student final review | Pending |

## C. Research Interpretation and Counterevidence

PBF真正改善原SHP沒有Node IDs／ordered references的核心資料障礙；在本地國別檔中必要參照完整，且原40322 Way及分類、各里長度相容，無須為配合新資料重建原B3。共享原Node可以排除大量幾何交叉卻沒有相連參照的錯誤推定，保留橋頭與隧道口的合法連接。但這不等於所有共享Node都代表可通行、平面且屬同一實體路口。

工作分支為唯一無向鄰接Node pair，先去掉directed表示的雙倍計數、保留前後分支。完全同pair多Way壓縮，distinct Node鏈、原Way重訪、同座標不同Node的出枝另診斷。近同向但不同原Node的分支是否同一物理支路，並未以角度或距離強合併；大型分隔路口仍可能多Node代表一處。該限制需要人工QA與實體整合證據，不用較小計數替代概念效度。

缺失標籤不能轉成已確認地面／通行。全臺541064合格Way僅27458有layer、30111有bridge、2936有tunnel、17438有access、1982有motor_vehicle、337有junction；存在率及原值完整保存。工作default0/no只是簽章比較，不證明真實高度；access明示no/private保守不確定，缺access不判禁止，亦不認證通行完整。原道路長度仍保留全部原資格，道路用途與普通候選分子範圍須共同解釋。

24里普通候選1369與原代理1553並非同一估計對象。303原高度衝突只有25位置具有原Way全部在近位置Node相連的證據，仍因標籤衝突保留不確定；其餘可能是立體相交、原表示差或只部分道路相連。完整新舊位置／Way-incidence及反向比較保存，沒有用「與舊方法相同占比」當accuracy／recall。新2個未對應舊代理的Node亦保留，不因不一致刪除。

INT-S1量測道路交會Node結構，J/A量測這類Node的空間集中，J/L量測相對於原15類道路長度的交會頻繁度。它們概念上不同於道路總量，但沒有全市合格新特徵，不能從Pilot或概念差異推定提供事故解釋能力。J/A、RD及其他密度共享A，J/L共享L；同口徑恆等式與正值log恆等式只是代數，不是三份獨立資訊，也不是暴露或因果。

保留INT-S1 Pilot有研究價值；實體INT-S2與正式新變數採用仍需明確人工判斷。依本次Task29，本輪合法下一步為審查24個案例與原24里結果，不是直接6.3。若學生不接受品質或不願增加人工成本，可停止本次有限路口改善研究，維持原Chapter6；不再自動新增6.2C、車流或VKT工作。

## D. Validation and Technical Delivery

獨立驗證283項通過；另直接掃原PBF核對27602個Node的全部相連道路、60條有序Way及162個原座標，0差異。Header用獨立stdlib protobuf解析核對；NetworkX另算全266848 Node度數，NumPy逐路段長度與原edge覆蓋、里內配對及24里公式獨立核對。24項新人工案例及22項負向授權通過；保護2341份前序檔，PROJECT為唯一授權例外，原歷史expected／SHA未以新baseline替換。這些不是地面辨識accuracy或學生／教師驗收。

| path | clean_kernel | code_cells | embedded_PNG | errors | seconds | sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| data/code/prepare_unit62b_osm_topology_intersections.ipynb | True | 6 | 0 | 0 | 4.19822 | 1d39a97700863128e1817df89a08d12398bd93ca1d9c29bdf252447d33f44448 |
| data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb | True | 6 | 0 | 0 | 3.19166 | e61e67f12bc0883755abe7ca5e1f7df74bdcdd49a25939bdf173a104b0a1b796 |
| finding/taipei_historical_osm_topology_intersection_construction.ipynb | True | 47 | 19 | 0 | 4.78032 | 96cde0a77261183dd55dc244b97f65b3f77ded0c2342fabaa921f8396cef220a |

正式Notebook依教師Background順序、套件、三份processed實際前十筆、每個使用變數數值／類別摘要與The actual analysis starts below，26研究章節及19PNG。三次review網路0、PBF重解析0、GIS重算0、事故Outcome fit0。人工圖明示非臺北估計值；真實簡化／24案局部圖與Blocked／Not executed章節分開。沒有HTML或新事故散點／相關／迴歸圖。

Python原TLS握手回報憑證過期且無傳入PBF位元組，後改Windows既有Schannel／curl保留TLS驗證完成單次PBF傳輸；未停用驗證或改安全。Pyosmium不接受Windows含中文絕對路徑時改用同一檔的專案相對路徑；原檔未移動。線長第一次混合點／線幾何疊合例外後依原契約取線段，沒有修里界；只重跑失敗處理階段，不重複下載或完整解析PBF。

ModeA本地saved-file驗證完成；GIS處理已實跑但完整raw-data end-to-end未再獨立重跑，FullModeB／跨機器未驗證。PBF與隔離env依規則不進Git；原6.2A區域SHP cache為本地處理相依，完整重建契約／原ZIP可追溯，另見reproducibility文件，不宣稱全新機器一鍵已通過。原固定ZIP、來源權利與缺交通暴露限制保持。

Git main／HEAD／cachedorigin保持`33deabc36957b5bc68192f98c262e5b6822254d7`，stage空。原未提交6.2A與PROJECT內容保留，僅首組現行focus／constraints兩列加本單元append，還原兩列後歷史前綴bytes完全一致。cachedref非即時push證據。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任，三共同作者保持；Codex協助程式／圖／稽核／文件，個別人工工作與教授／全組驗收未確認。Codex未做Git寫入。

### 50項技術驗收

| number | criterion | status | evidence | qualification |
| --- | --- | --- | --- | --- |
| 1 | Unit 6.2 最終學生驗收正確登錄 | Pass | unit62_final_student_review.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 2 | Unit 6.2A 最終學生驗收正確登錄 | Pass | unit62a_final_student_review.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 3 | 正式研究進度74% | Pass | PROJECT_update_validation.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 4 | 原歷史成果完整保護 | Pass | protected_artifact_registry.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 5 | 指定歷史 PBF 取得或明確阻礙 | Pass | historical_pbf_source_manifest.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 6 | PBF Header 核對 | Pass | pbf_header_metadata.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 7 | Snapshot consistency 判定 | Pass | snapshot_consistency_review.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 8 | PBF SHA 保存 | Pass | historical_pbf_source_manifest.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 9 | 原研究環境不變 | Pass | osm_topology_environment_manifest.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 10 | 隔離工具環境可追溯 | Pass | osm_topology_environment_manifest.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 11 | 原道路類別契約保持 | Pass | unit62b_research_protocol.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 12 | PBF–SHP 道路類別對照 | Pass | road_class_harmonization_registry.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 13 | 新舊道路長度相容性 | Pass | pbf_shp_road_length_comparison.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 14 | Node–Way 拓樸完整性 | Pass | independent_raw_pbf_scan.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 15 | 實體道路分支計算 | Pass | road_topology_integrity.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 16 | 形狀節點排除 | Pass | intersection_synthetic_tests.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 17 | 立體交會區隔 | Pass | intersection_definition_registry_v2_0.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 18 | INT-S1 方法 | Pass | intersection_pilot_results.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 19 | INT-S2 方法或明確阻礙 | Blocked | intersection_method_registry.json | INT-S2-D10/D20真實同entity證據不足；不以距離強行合併，計數NA。 |
| 20 | 複雜路口合併限制 | Pass | intersection_definition_registry_v2_0.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 21 | 圓環與匝道處理 | Pass | roundabout_component_diagnostics.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 22 | 人工拓樸測試 | Pass | intersection_synthetic_tests.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 23 | 原24里 Pilot 保持 | Pass | intersection_pilot_sample.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 24 | Pilot 實際成果 | Pass | intersection_pilot_results.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 25 | GEO-P1 與新方法比較 | Pass | geometry_topology_comparison.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 26 | 原12個 QA 位置核對 | Pass | pilot_visual_qa_registry.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 27 | 人工審查文件 | Pass | intersection_pilot_human_review.csv | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 28 | 全市建置資格 | Pending human review | unit62b_full_city_construction_gate.json | INT-S1 StatusB；必要學生QA未核准，全市建置停止。 |
| 29 | 行政里邊界政策 | Pass | intersection_synthetic_tests.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 30 | 全市候選建置或合法停止 | Pass | unit62b_full_city_construction_gate.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 31 | 候選路口數 | Pass | intersection_pilot_results.csv | 僅24里INT-S1/VB-S1 Pilot指標；不是全456里實體路口結果。 |
| 32 | 候選路口密度 | Pass | intersection_pilot_results.csv | 僅24里INT-S1/VB-S1 Pilot指標；不是全456里實體路口結果。 |
| 33 | 每公里道路路口數 | Pass | intersection_pilot_results.csv | 僅24里INT-S1/VB-S1 Pilot指標；不是全456里實體路口結果。 |
| 34 | 數學依賴及共同分母 | Pass | unit62b_independent_verification.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 35 | 方法敏感度或不適用說明 | Not applicable | conditional_stage_status.json | 全市候選未獲人工建置資格；相應全市敏感度／21環境配對／VIF不適用且未執行。 |
| 36 | 環境內部相關或不適用說明 | Not applicable | conditional_stage_status.json | 全市候選未獲人工建置資格；相應全市敏感度／21環境配對／VIF不適用且未執行。 |
| 37 | X-only 診斷或不適用說明 | Not applicable | conditional_stage_status.json | 全市候選未獲人工建置資格；相應全市敏感度／21環境配對／VIF不適用且未執行。 |
| 38 | 候選變數採用建議 | Pass | intersection_candidate_adoption_proposal.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 39 | 補充研究問題及模型提案 | Pass | supplementary_research_design_proposal.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 40 | Notebook 乾淨執行 | Pass | notebook_execution.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 41 | 獨立資料及數值驗證 | Pass | unit62b_independent_verification.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 42 | 負向授權測試 | Pass | unit62b_negative_authorization_tests.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 43 | 原正式研究變數不變 | Pass | protected_artifact_registry.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 44 | 原核心假說及171預算不變 | Pass | unit62b_student_authorization.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 45 | 新事故 Outcome 分析為零 | Pass | unit62b_independent_verification.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 46 | 正式事故 Outcome 擬合為零 | Pass | unit62b_independent_verification.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 47 | 車流及 VKT 研究暫緩 | Pass | unit62b_student_authorization.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 48 | Git 寫入為零 | Pass | git_final_state.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 49 | Checkpoint 及 Manifest | Pass | unit62b_checkpoint.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |
| 50 | 人工研究交接 | Pass | unit62b_student_decision_handoff.json | 本項為技術交付及資料／規則核對，不代表學生／教師驗收、實體真值或正式採用。 |

45 Pass、1 Blocked、1 Pending human review、3 Not applicable。Pass限該項稽核／Pilot／合法停止工作，不能讀為全市已建或方法已正式採用。

## E. Saved Artifacts and Student Handoff

| file | rows | columns | sha256 |
| --- | --- | --- | --- |
| pilot_intersection_features.csv | 24 | 24 | 5d58199ef1912859f395ace5cd932fbae1ce243fadc5de8de8c5e68c4a96383f |
| pilot_topological_junction_nodes.csv | 1589 | 21 | 4668b530eccd860588e313eea666291933a2942373e2ca7740d409d1ea855ae2 |
| road_length_compatibility.csv | 456 | 16 | 70dbf91270ac462ec399f6f6e336f2dda86a90ea3c326c0781473e72ce78cb17 |

- [正式研究Notebook](../../../finding/taipei_historical_osm_topology_intersection_construction.ipynb)
- [處理Notebook](../../../data/code/prepare_unit62b_osm_topology_intersections.ipynb)
- [逐欄資料文件](../../../data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb)
- [人工QA清冊](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/intersection_pilot_human_review.csv)
- [全市建置Gate](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_full_city_construction_gate.json)
- [新舊幾何／拓樸比較](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/geometry_topology_comparison.csv)
- [新Node反向比較](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/topology_geometry_reverse_comparison.csv)
- [變數採用提案](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/intersection_candidate_adoption_proposal.json)
- [學生交接](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_student_decision_handoff.json)
- [Checkpoint](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_checkpoint.json)／[Delivery Manifest](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/delivery_manifest.json)

### Research Figures

- [同快照：SHP 與 PBF 保存的證據不同；拓樸連接證據改善，不等於取得官方實體路口真值。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/01-source-structure.png)
- [456里道路長度相容比較；沒有替換原正式道路變數。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/02-road-length.png)
- [人工示意，非臺北估計值；真實簡化節點／路段／長度另列核對表。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/03-simplification-concept.png)
- [人工 Node–Way 示意：實體分支與 directed degree 不同；人工規則測試不是路口辨識 accuracy。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/04-node-branch.png)
- [平面／立體：共享連接與高度標籤共同判讀；主計數稱 INT-S1 拓樸交會節點候選，不稱確認實體路口。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/05-grade-policy.png)
- [24里ID保持；沒有使用事故、分群或新路口數重新選樣。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/06-frozen-pilot.png)
- [完整24里GEO-P1與INT-S1比較；不把方法一致率稱為辨識準確率。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/07-pilot-comparison.png)
- [原303高度衝突及2013幾何位置完整比較；0.10m只比表示位置，非拓樸推斷容差。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/08-geometry-topology.png)
- [INT-S2-D10／D20：距離不是實體路口識別；不產生「零次合併＝已成功 INT-S2」的假結果。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/09-consolidation-gate.png)
- [真實歷史 OSM QA 第1頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/10-qa-01.png)
- [真實歷史 OSM QA 第2頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/10-qa-02.png)
- [真實歷史 OSM QA 第3頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/10-qa-03.png)
- [真實歷史 OSM QA 第4頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/10-qa-04.png)
- [真實歷史 OSM QA 第5頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/10-qa-05.png)
- [真實歷史 OSM QA 第6頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/10-qa-06.png)
- [各Pilot完整分層；同一圓環的入口節點不冒充多個普通實體路口。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/11-pilot-types.png)
- [人工共界示意：整數內部計數與分配權重不同；人工政策驗證，不宣稱已完成全456里路口特徵。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/12-boundary-policy.png)
- [本輪採用判定：拓樸問題改善，實體路口仍需審查；原171模型、6H及正式Registry保持；車流／VKT暫緩；不自動進6.3。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/13-adoption.png)
- [真實PBF局部簡化前後；道路座標不簡化、不吸附，保留class／grade變更點。](../../../finding/assets/taipei_historical_osm_topology_intersection_construction/14-real-simplification.png)


**本輪到人工QA閘門交付即STOP。請審閱原24里結果與24個無簽核案例，再判斷是否接受INT-S1定義與必要全市建置；不因技術檢查Pass略過本次Task29人工閘門。INT-S2、正式特徵採用、新Finding與6.3–6.5未核准；不繼續車流／VKT或新增6.2C。**

學生自行VSCode檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2B historical OSM topology reconstruction and gated intersection pilot`。原raw PBF與隔離工具env排除Git。Manifest自身及兩份敘述報告排除避免循環；原PBF列為外部raw來源，不代表可由Git取得。


正式manifest SHA-256：`8143c5420f75d82aa0ec859b52a36f91cf756ae1435ad9feb88f04d4fa551fd3`；109份逐檔bytes/SHA（含已排除Git的raw來源紀錄）。Checkpoint=`17 / Final student handoff`，`pilot_complete_pending_human_QA`；下一步STOP。
