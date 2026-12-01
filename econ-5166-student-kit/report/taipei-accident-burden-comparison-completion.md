# Unit5.4 — Accident Burden Comparison Completion Report

2026-12-01；繁體中文；Mode A。

**固定456里、四項C、12主＋4對照比較完成，零模型擬合。** 2024/2025事故共44,212件，受傷觀測總數58,663人次，有效受傷分母44,211件。群1事故數與年化面積密度等里平均較高；平均每事故受傷數差較有限，完整重疊及反證保留。

本次主批次明示授權5.4→技術Gate54→5.5→Gate55→5.6→FinalReview。接受5.3A技術與限制；原B2不改、B/C擴充暫緩。主M03原0/1/2=161/132/163，對照M04低0=177、高1=279，原模型／labels／名稱不變。GMM僅OptionC診斷。Finding06僅候選，Findings01–04原核准保持；最終人工驗收Pending。

依AGENTS、FINDING-RULES、PROJECT、stat-analysis/data-preparation/maintain-project-context與教師Notebook格式。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任；三共同作者保留。Codex協助程式／統計／圖／驗證，個別人工工作及教授全組驗收尚待確認。

方法凍結於C研究值讀取前；689歷史expected及1,056起始前序檔保護。固定有限里母體、逐變數資格、等里、ddof1、linear quantile、pooledSD signedSMD、固定0−1/0−2/1−2及M04高1−低0。無iid p值／CI／檢定、迴歸、相關、因果、GMM外部或模型擬合。傷亡有效分母、來源缺失／部分涵蓋與兩個死亡口徑分開；死亡不相加且無新增成對家族。

## 年度與Pooled

| period | villages | accidents | injuries | valid_injury_accidents |
| --- | --- | --- | --- | --- |
| 2024 | 456 | 21920 | 29153 | 21920 |
| 2025 | 456 | 22292 | 29510 | 22291 |

逐里分子、受傷有效／缺失分母及兩死亡來源加總核對。mean injuries = J/有效事故N；面積年化密度=N/(2×固定km²)。不是年度比例平均、人口風險或暴露校正率。原C source annual/pooled經獨立核對，事故第一當事人選取與非官方唯一事故ID等原來源限制保持。

## 完整描述統計

| model | cluster | variable | total_n | n | missing_n | zero_n | mean | median | sd | q1 | q3 | iqr | p5 | p95 | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | 0 | observed_accident_count | 161 | 161 | 0 | 0 | 96.732919 | 77 | 85.546388 | 51 | 112 | 61 | 20 | 222 | 5 | 717 |
| primary | 1 | observed_accident_count | 132 | 132 | 0 | 0 | 128.431818 | 115 | 90.741659 | 60.25 | 163 | 102.75 | 24.1 | 328.6 | 1 | 467 |
| primary | 2 | observed_accident_count | 163 | 163 | 0 | 0 | 71.687117 | 64 | 42.156018 | 41 | 96.5 | 55.5 | 19.1 | 152.1 | 4 | 243 |
| primary | 0 | injuries_observed_sum | 161 | 161 | 0 | 0 | 126.813665 | 101 | 111.800336 | 68 | 145 | 77 | 27 | 311 | 7 | 917 |
| primary | 1 | injuries_observed_sum | 132 | 132 | 0 | 0 | 172.621212 | 154 | 123.334246 | 73.5 | 217.25 | 143.75 | 32.3 | 413.05 | 4 | 640 |
| primary | 2 | injuries_observed_sum | 163 | 163 | 0 | 0 | 94.846626 | 82 | 56.176484 | 53.5 | 127.5 | 74 | 28.1 | 199.9 | 4 | 324 |
| primary | 0 | mean_injuries_per_accident | 161 | 161 | 0 | 0 | 1.320319 | 1.313725 | 0.095306 | 1.255102 | 1.37037 | 0.115268 | 1.19802 | 1.48 | 1 | 1.785714 |
| primary | 1 | mean_injuries_per_accident | 132 | 132 | 0 | 0 | 1.356489 | 1.339761 | 0.24982 | 1.269634 | 1.400352 | 0.130718 | 1.177881 | 1.494681 | 1.12069 | 4 |
| primary | 2 | mean_injuries_per_accident | 163 | 163 | 0 | 0 | 1.324817 | 1.317308 | 0.109274 | 1.25 | 1.390434 | 0.140434 | 1.1675 | 1.490599 | 1 | 1.807692 |
| primary | 0 | mean_annual_observed_accidents_per_fixed_km2 | 161 | 161 | 0 | 0 | 169.136523 | 155.855341 | 118.362293 | 67.359347 | 238.22182 | 170.862473 | 21.945228 | 365.035921 | 0.570286 | 559.441284 |
| primary | 1 | mean_annual_observed_accidents_per_fixed_km2 | 132 | 132 | 0 | 0 | 259.268707 | 232.067306 | 178.265211 | 113.093019 | 381.093704 | 268.000684 | 11.917802 | 587.533153 | 0.278501 | 728.071456 |
| primary | 2 | mean_annual_observed_accidents_per_fixed_km2 | 163 | 163 | 0 | 0 | 211.772077 | 204.155174 | 146.658469 | 105.006787 | 302.244221 | 197.237433 | 4.317418 | 451.114706 | 0.895872 | 896.408598 |
| comparison | 0 | observed_accident_count | 177 | 177 | 0 | 0 | 108.423729 | 85 | 96.915533 | 41 | 138 | 97 | 18 | 282.6 | 1 | 717 |
| comparison | 1 | observed_accident_count | 279 | 279 | 0 | 0 | 89.681004 | 77 | 62.363019 | 52 | 111 | 59 | 21.9 | 210.8 | 4 | 455 |
| comparison | 0 | injuries_observed_sum | 177 | 177 | 0 | 0 | 143.836158 | 118 | 128.637754 | 53 | 184 | 131 | 23.8 | 393.6 | 4 | 917 |
| comparison | 1 | injuries_observed_sum | 279 | 279 | 0 | 0 | 119.010753 | 100 | 84.109747 | 68.5 | 144.5 | 76 | 30.9 | 267.1 | 4 | 628 |
| comparison | 0 | mean_injuries_per_accident | 177 | 177 | 0 | 0 | 1.342081 | 1.325 | 0.22652 | 1.253846 | 1.391892 | 0.138046 | 1.177222 | 1.489554 | 1 | 4 |
| comparison | 1 | mean_injuries_per_accident | 279 | 279 | 0 | 0 | 1.326254 | 1.32 | 0.096987 | 1.255883 | 1.381699 | 0.125815 | 1.181087 | 1.491049 | 1 | 1.785714 |
| comparison | 0 | mean_annual_observed_accidents_per_fixed_km2 | 177 | 177 | 0 | 0 | 184.330239 | 152.20494 | 170.239087 | 47.619538 | 268.626555 | 221.007016 | 2.591223 | 554.593099 | 0.278501 | 896.408598 |
| comparison | 1 | mean_annual_observed_accidents_per_fixed_km2 | 279 | 279 | 0 | 0 | 227.049627 | 207.889268 | 136.506423 | 120.442932 | 312.042689 | 191.599757 | 40.012948 | 473.402888 | 4.792669 | 656.796494 |

## 全部16組比較

| model | variable | comparison | n_a | n_b | mean_a | mean_b | sd_a | sd_b | mean_difference | median_a | median_b | median_difference | pooled_sd | signed_smd | absolute_smd | undefined_reason | histogram_overlap | ecdf_sup_difference | iqr_intersection |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | observed_accident_count | 0-1 | 161 | 132 | 96.732919 | 128.431818 | 85.546388 | 90.741659 | -31.698899 | 77 | 115 | -38 | 87.923153 | -0.36053 | 0.36053 | NA | 0.707086 | 0.277762 | True |
| primary | observed_accident_count | 0-2 | 161 | 163 | 96.732919 | 71.687117 | 85.546388 | 42.156018 | 25.045803 | 77 | 64 | 13 | 67.30861 | 0.372104 | 0.372104 | NA | 0.841062 | 0.155013 | True |
| primary | observed_accident_count | 1-2 | 132 | 163 | 128.431818 | 71.687117 | 90.741659 | 42.156018 | 56.744702 | 115 | 64 | 51 | 68.29357 | 0.830894 | 0.830894 | NA | 0.673592 | 0.356339 | True |
| primary | injuries_observed_sum | 0-1 | 161 | 132 | 126.813665 | 172.621212 | 111.800336 | 123.334246 | -45.807548 | 101 | 154 | -53 | 117.133217 | -0.391072 | 0.391072 | NA | 0.717391 | 0.293666 | True |
| primary | injuries_observed_sum | 0-2 | 161 | 163 | 126.813665 | 94.846626 | 111.800336 | 56.176484 | 31.967039 | 101 | 82 | 19 | 88.309337 | 0.361989 | 0.361989 | NA | 0.872728 | 0.15547 | True |
| primary | injuries_observed_sum | 1-2 | 132 | 163 | 172.621212 | 94.846626 | 123.334246 | 56.176484 | 77.774586 | 154 | 82 | 72 | 92.443585 | 0.841319 | 0.841319 | NA | 0.652305 | 0.37586 | True |
| primary | mean_injuries_per_accident | 0-1 | 161 | 132 | 1.320319 | 1.356489 | 0.095306 | 0.24982 | -0.03617 | 1.313725 | 1.339761 | -0.026036 | 0.181905 | -0.198841 | 0.198841 | NA | 0.92476 | 0.159138 | True |
| primary | mean_injuries_per_accident | 0-2 | 161 | 163 | 1.320319 | 1.324817 | 0.095306 | 0.109274 | -0.004498 | 1.313725 | 1.317308 | -0.003582 | 0.102571 | -0.043851 | 0.043851 | NA | 0.933506 | 0.120337 | True |
| primary | mean_injuries_per_accident | 1-2 | 132 | 163 | 1.356489 | 1.324817 | 0.24982 | 0.109274 | 0.031672 | 1.339761 | 1.317308 | 0.022453 | 0.185757 | 0.170505 | 0.170505 | NA | 0.940649 | 0.109872 | True |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | 161 | 132 | 169.136523 | 259.268707 | 118.362293 | 178.265211 | -90.132184 | 155.855341 | 232.067306 | -76.211965 | 148.353191 | -0.607551 | 0.607551 | NA | 0.734519 | 0.244589 | True |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 0-2 | 161 | 163 | 169.136523 | 211.772077 | 118.362293 | 146.658469 | -42.635554 | 155.855341 | 204.155174 | -48.299832 | 133.350885 | -0.319725 | 0.319725 | NA | 0.789544 | 0.173951 | True |
| primary | mean_annual_observed_accidents_per_fixed_km2 | 1-2 | 132 | 163 | 259.268707 | 211.772077 | 178.265211 | 146.658469 | 47.496631 | 232.067306 | 204.155174 | 27.912133 | 161.555916 | 0.293995 | 0.293995 | NA | 0.795176 | 0.157232 | True |
| comparison | observed_accident_count | 1-0 | 279 | 177 | 89.681004 | 108.423729 | 62.363019 | 96.915533 | -18.742725 | 77 | 85 | -8 | 77.605745 | -0.241512 | 0.241512 | NA | 0.775409 | 0.156552 | True |
| comparison | injuries_observed_sum | 1-0 | 279 | 177 | 119.010753 | 143.836158 | 84.109747 | 128.637754 | -24.825406 | 100 | 118 | -18 | 103.667199 | -0.239472 | 0.239472 | NA | 0.747707 | 0.156734 | True |
| comparison | mean_injuries_per_accident | 1-0 | 279 | 177 | 1.326254 | 1.342081 | 0.096987 | 0.22652 | -0.015827 | 1.32 | 1.325 | -0.005 | 0.160161 | -0.09882 | 0.09882 | NA | 0.955653 | 0.065913 | True |
| comparison | mean_annual_observed_accidents_per_fixed_km2 | 1-0 | 279 | 177 | 227.049627 | 184.330239 | 136.506423 | 170.239087 | 42.719388 | 207.889268 | 152.20494 | 55.684328 | 150.483582 | 0.283881 | 0.283881 | NA | 0.757852 | 0.206792 | True |

## 群總量與聚合

| model | cluster | village_n | village_share | accident_sum | accident_share | injuries_sum | injuries_share | injuries_valid_accident_sum | area_km2_sum | area_share | aggregate_injuries_per_valid_accident | aggregate_annual_accidents_per_km2 | equal_village_mean_injuries | equal_village_mean_density |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | 0 | 161 | 0.35307 | 15574 | 0.352257 | 20417 | 0.348039 | 15573 | 78.008334 | 0.29048 | 1.311051 | 99.822667 | 1.320319 | 169.136523 |
| primary | 1 | 132 | 0.289474 | 16953 | 0.383448 | 22786 | 0.388422 | 16953 | 90.365949 | 0.336496 | 1.344069 | 93.801925 | 1.356489 | 259.268707 |
| primary | 2 | 163 | 0.357456 | 11685 | 0.264295 | 15460 | 0.263539 | 11685 | 100.1758 | 0.373025 | 1.323064 | 58.322469 | 1.324817 | 211.772077 |
| comparison | 0 | 177 | 0.388158 | 19191 | 0.434068 | 25459 | 0.433987 | 19191 | 188.365852 | 0.701418 | 1.326611 | 50.940762 | 1.342081 | 184.330239 |
| comparison | 1 | 279 | 0.611842 | 25021 | 0.565932 | 33204 | 0.566013 | 25020 | 80.184232 | 0.298582 | 1.327098 | 156.021947 | 1.326254 | 227.049627 |

群事故／受傷總量受到里數影響，密度也受面積影響；聚合J/Σ有效N與等里mean(J/N)是不同目標。M04分類目的不同，不硬對齊三群，不依其效果重選主模型。A與C同事故資料，四指標數學相關，不是四次獨立驗證。

## 空間、案例與假說

| variable | weight | eligible_n | spatial_n | isolates | undirected_edges | moran_i | policy | undefined_reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| observed_accident_count | Queen | 456 | 453 | ['6300300008', '6301100034', '6301100037'] | 1221 | 0.309663 | valid induced graph; active mean; row standardization; no permutation/p | NA |
| injuries_observed_sum | Queen | 456 | 453 | ['6300300008', '6301100034', '6301100037'] | 1221 | 0.312532 | valid induced graph; active mean; row standardization; no permutation/p | NA |
| mean_injuries_per_accident | Queen | 456 | 453 | ['6300300008', '6301100034', '6301100037'] | 1221 | 0.063588 | valid induced graph; active mean; row standardization; no permutation/p | NA |
| mean_annual_observed_accidents_per_fixed_km2 | Queen | 456 | 453 | ['6300300008', '6301100034', '6301100037'] | 1221 | 0.632767 | valid induced graph; active mean; row standardization; no permutation/p | NA |

原Queen誘導圖active453、三孤立仍在456骨架；無置換或p值，不代表空間控制。12區總量及各變數摘要、七里九角色與完整C值另見機器成果。H5-5原非方向性文字保留；觀測差異與重疊同列，5.5可靠性／地理／S1／R20後才整合。Finding06為候選，非自動採用。

## 執行與驗證

乾淨DSSI Urban Crash kernel 30 code cells、12 PNG、0error；Notebook實際重算16SMD及分母公式。獨立程序直接原C annual/pooled、原labels、另寫sum/SD/quantile/ECDF/bin/Moran鄰居迴圈核對；24人工情境及授權負向測試。全部15技術閘門通過，前序未改，fit0。12研究圖完整，非示意；分布保留極端值。技術通過不等於人工作業或教授全組驗收。

| criterion | condition | status | evidence |
| --- | --- | --- | --- |
| G54-01 | 正式資料及模型保持一致 | Pass | 689歷史expected與模型內容指紋、原labels/names核對 |
| G54-02 | 完整456里骨架 | Pass | CSV456唯一10碼ID，one-to-one合併 |
| G54-03 | 四項事故負擔變數定義正確 | Pass | 四C來源Registry與資格／分母／單位 |
| G54-04 | Pooled 分子分母核對 | Pass | 逐里年度分子分母加總、J/validN及N/(2A)核對 |
| G54-05 | 12組主比較及4組對照比較完整 | Pass | pairwise16行，primary12/comparison4 |
| G54-06 | 描述性統計及效果量正確 | Pass | 獨立sampleSD/linear quantile/pooledSMD全部核對 |
| G54-07 | 群組總量及聚合比率正確 | Pass | 五群聚合、有效N與J/ΣN及N/(2ΣA) |
| G54-08 | 分布及空間診斷完成 | Pass | 12研究圖、4ECDF/box、4Moran及12區 |
| G54-09 | H5-5 證據及限制完整 | Pass | 原H5-5／全比較／Finding06候選 |
| G54-10 | Dataset A／C 非獨立限制完整 | Pass | A/C同來源與四C數學依存明示 |
| G54-11 | Notebook 執行及獨立驗證完成 | Pass | clean kernel receipt＋independent_verification24人工情境 |
| G54-12 | 前序成果未修改 | Pass | protected registry逐檔核對 |
| G54-13 | 模型擬合次數為零 | Pass | fit guard，execution_summary fit0 |
| G54-14 | 未執行未授權研究 | Pass | 無GMM外部/推論/Chapter6/新來源/Git寫入 |
| G54-15 | Unit 5.5 交接及 Checkpoint 完整 | Pass | unit55_handoff與checkpoint完成 |

## 交付與停止規則

[正式Notebook](../finding/taipei_accident_burden_comparison.ipynb)；[完整manifest](../finding/assets/taipei_accident_burden_comparison/delivery_manifest.json)。manifest SHA `6a6cfd64d6f335575d627295699dece86b7e671bfd1fbed1c8b3595997563e8f`。原固定ZIP與授權依賴保留，FullModeB及跨機器未驗證。Git main/HEAD/cache維持c0a59f45f34db5063d17086596824d15761fbcee，stage空，無Git寫入或新遠端證據。

Gate54後正式成果凍結，再續行已授權5.5；最終停5.6 FinalReview，不進Chapter6。
