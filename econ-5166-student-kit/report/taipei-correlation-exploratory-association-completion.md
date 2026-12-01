# Unit 6.2 — Correlation & Exploratory Association Completion Report

2026-12-01；繁體中文；Mode A；**本地技術完成、等待學生驗收；立即STOP，不開始Unit6.3。**

## A. Executive Summary

**完成全部180組主要環境×事故配對、105組環境配對、45組完整組成成分及40組分母加權描述。180組全部有效；168組N=456，路寬12組N=453。** 原六H／11主要限制／七主模型不改。這是尚未控制其餘都市環境因素的觀測關聯；無iid p／CI、核心Wald／Holm或事故Outcome迴歸。

最值得後續研究的線索如下，均非因果或正式H檢定：

1. **道路量與道路密度回答不同問題。** 道路密度×路口比例r=.404637／rho=.332971，區內r=.448831；道路密度×事故總量僅r=.128316，區內降至.049561。主要道路比例×事故／受傷總量則r=.416254／.432523，區內.385122／.400575。不能把全部道路指標視為相同。
2. **人口密度與空間集中呈正相關，與事故總量呈負相關。** 人口密度×事故面積密度r=.400875／rho=.531266，區內r=.317958；人口密度×事故數r=−.318430。原人口數×事故數只有r=.033212。道路密度×事故密度r=.711695，但共用1/A。尺度改變估計目標，共同分母是重要限制，係數差本身不能證明偏誤來源。
3. **事故組成的核心配對並非全部同方向。** major×追撞r=.288066／rho=.332298、區內.254962；major×路口r=−.139794／rho=−.160293、區內−.191483。人口密度×人車代理r=.260302／rho=.303919，區內.279417。完整保留弱與反向結果，未因探索改H。
4. **年齡與T5有完整輪廓差，並非每時段都變。** 高齡Q4相對Q1，晨間06–09約−2.859pp、日間約+2.931pp、深夜約+2.166pp。幼年Q4相對Q1深夜約−2.133pp，晨間僅約+.094pp。等里與事故加權、N≥10／20結果均保存；未以單一成分替代完整T5問題。
5. **資料支持基本設計，但不保證正式模型可靠。** 核心REG-S2 VIF最大2.074、REG-S3最大2.979；含自由logA設計最大5.178，屬需留意而非自動刪X。七主模型全N456、滿秩；fractional17、T5共68參數，自由面積count18。C4補充51參數。需另授權6.3並先做有限高維人工測試。

1000m代表點有23里（5.04%）無非自身鄰居；Wendland非對角權重和中位1.150，207里小於1。鄰居數中位11不能等同有效權重支持；保留已核准1000m候選，明列有限支持，正式空間推論仍須人工判斷，不按相關效果換bandwidth。沒有發現要求自動修改原H／REG-S3的rank／分母／類別阻礙。

Unit6.1與條件式統計契約已依本次明示採用；四NB2暫緩，175歷史計畫保持、活躍上限171，原84LODO及63cov-only不變。**39次X-only VIF投影，真實事故Outcome fit0、核心正式檢定0、其他分群0、研究變數新增／刪除0、Finding08核准0、Git寫入0。** 正式規劃進度71%，74%須Unit6.2學生驗收後，技術完成不自動更新。

## B. 實際數值摘要

### 表1 — Analysis Data Readiness

| dataset | rows | columns | validity | sha |
| --- | --- | --- | --- | --- |
| Pooled S0 | 456 | 829 | pairwise456; width453 | 83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17 |
| Annual S0 | 912 | 829 | availability only;2025oneN0 retained | 8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a |

### 表2 — Core Variable Descriptive Statistics（原儲存單位fraction，非百分比）

| variable | N | mean | sd_ddof1 | P50 | P25 | P75 | missing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | 456 | 27309.2 | 17913.6 | 27000 | 13319.4 | 38638.8 | 0 |
| elderly_ratio | 456 | 0.235304 | 0.0343632 | 0.23707 | 0.21321 | 0.257591 | 0 |
| children_ratio | 456 | 0.118248 | 0.037731 | 0.109196 | 0.0906682 | 0.137692 | 0 |
| osm_road_density | 456 | 25.9082 | 9.9119 | 27.2267 | 19.5851 | 33.6184 | 0 |
| osm_major_road_ratio | 456 | 0.0764798 | 0.106696 | 0 | 0 | 0.135074 | 0 |
| observed_signal_location_density | 456 | 22.4412 | 17.4004 | 19.6064 | 8.67438 | 33.6357 | 0 |
| crosswalk_area_ratio | 456 | 0.00633439 | 0.00411007 | 0.00648409 | 0.00262051 | 0.00913533 | 0 |
| median_annotated_road_width | 453 | 9.28275 | 3.46861 | 8 | 8 | 10 | 3 |
| mrt_entrance_buffer_500m_ratio | 456 | 0.509287 | 0.409065 | 0.546809 | 0.0211824 | 0.957637 | 0 |
| mrt_entrance_density | 456 | 2.63129 | 5.34369 | 0 | 0 | 2.64681 | 0 |
| residential_observed_share | 456 | 0.306901 | 0.209221 | 0.303364 | 0.130775 | 0.460769 | 0 |
| commercial_observed_share | 456 | 0.100621 | 0.141306 | 0.0404213 | 0 | 0.142792 | 0 |
| industrial_observed_share | 456 | 0.0118621 | 0.056238 | 0 | 0 | 0 | 0 |
| educational_observed_share | 456 | 0.058926 | 0.0960867 | 0.00210223 | 0 | 0.0904366 | 0 |
| park_green_observed_share | 456 | 0.0532413 | 0.097958 | 0.0177804 | 0.00323805 | 0.0497085 | 0 |
| morning_peak_ratio | 456 | 0.149445 | 0.0582286 | 0.149364 | 0.111111 | 0.180997 | 0 |
| evening_peak_ratio | 456 | 0.143132 | 0.0539993 | 0.143718 | 0.111111 | 0.175874 | 0 |
| late_night_ratio | 456 | 0.0896084 | 0.0506954 | 0.0851064 | 0.058701 | 0.11318 | 0 |
| weekend_ratio | 456 | 0.225775 | 0.0619013 | 0.221042 | 0.186026 | 0.261463 | 0 |
| intersection_ratio | 456 | 0.611319 | 0.123493 | 0.625168 | 0.55 | 0.692308 | 0 |
| rear_end_ratio | 456 | 0.125431 | 0.066345 | 0.123894 | 0.08 | 0.166756 | 0 |
| side_collision_ratio | 456 | 0.191359 | 0.0845731 | 0.177969 | 0.133133 | 0.241932 | 0 |
| pedestrian_collision_ratio | 456 | 0.100901 | 0.0588934 | 0.0909091 | 0.0619241 | 0.12963 | 0 |
| observed_accident_count | 456 | 96.9561 | 78.0578 | 78 | 47 | 120.25 | 0 |
| injuries_observed_sum | 456 | 128.647 | 104.259 | 104.5 | 61 | 165 | 0 |
| mean_injuries_per_accident | 456 | 1.3324 | 0.160171 | 1.32258 | 1.25544 | 1.38756 | 0 |
| mean_annual_observed_accidents_per_fixed_km2 | 456 | 210.468 | 151.756 | 185.362 | 90.4629 | 305.622 | 0 |

### 表3 — Complete Cross-dataset Correlation Matrices

原順序15X×12Y，正負皆同尺度；欄名依原Registry。完整N表另存。


**Pearson**

| X | morning_peak_ratio | evening_peak_ratio | late_night_ratio | weekend_ratio | intersection_ratio | rear_end_ratio | side_collision_ratio | pedestrian_collision_ratio | observed_accident_count | injuries_observed_sum | mean_injuries_per_accident | mean_annual_observed_accidents_per_fixed_km2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | -0.0908635 | -0.034037 | 0.045447 | 0.0299033 | 0.379327 | -0.161493 | -0.176515 | 0.260302 | -0.31843 | -0.317831 | -0.0555628 | 0.400875 |
| elderly_ratio | -0.180387 | -0.136921 | 0.161902 | 0.116596 | -0.0898139 | 0.0128916 | -0.255675 | -0.00857295 | 0.0127787 | 0.0129512 | 0.0421917 | 0.228788 |
| children_ratio | 0.0627403 | 0.162441 | -0.164687 | -0.228796 | 0.171406 | 0.113906 | 0.0549517 | -0.0728668 | 0.0699866 | 0.0627001 | -0.105041 | 0.0101571 |
| osm_road_density | -0.106855 | 0.107214 | 0.0852028 | -0.12776 | 0.404637 | 0.145774 | -0.0684878 | -0.000608754 | 0.128316 | 0.131261 | -0.0269809 | 0.711695 |
| osm_major_road_ratio | 0.0227697 | 0.0928105 | 0.173781 | -0.0461559 | -0.139794 | 0.288066 | -0.0338516 | -0.194307 | 0.416254 | 0.432523 | 0.0616995 | 0.153451 |
| observed_signal_location_density | -0.0579034 | 0.0332839 | 0.0594249 | -0.0339304 | 0.283524 | 0.0137507 | 0.0519406 | 0.0638229 | 0.142205 | 0.143816 | -0.0122066 | 0.569157 |
| crosswalk_area_ratio | -0.0530339 | 0.0555644 | 0.0890188 | -0.103849 | 0.39095 | 0.0816162 | 0.0129357 | 0.0492065 | 0.165095 | 0.158939 | -0.097139 | 0.697208 |
| median_annotated_road_width | 0.0719561 | 0.0169869 | 0.034112 | 0.0819924 | -0.159689 | 0.099653 | 0.0382843 | -0.0150824 | 0.280841 | 0.277414 | 0.00438759 | 0.0138155 |
| mrt_entrance_buffer_500m_ratio | -0.133183 | 0.125697 | 0.0892749 | -0.129593 | 0.238746 | 0.186392 | -0.0147314 | -0.0400417 | 0.184734 | 0.180266 | -0.0940531 | 0.526205 |
| mrt_entrance_density | -0.0583218 | 0.0597447 | 0.141259 | -0.0571183 | 0.13796 | 0.158845 | -0.0633048 | -0.0284826 | 0.218958 | 0.221575 | -0.0244971 | 0.353272 |
| residential_observed_share | -0.028699 | -0.0436653 | -0.175657 | -0.064984 | 0.306954 | -0.186765 | -0.0667628 | 0.157341 | -0.388643 | -0.392028 | 0.0426578 | 0.0473689 |
| commercial_observed_share | -0.210638 | -0.000773281 | 0.30522 | 0.0198462 | 0.152009 | 0.083453 | -0.0144572 | 0.0787096 | 0.189543 | 0.184984 | -0.0523612 | 0.6084 |
| industrial_observed_share | 0.0893448 | 0.106714 | -0.0779922 | -0.153868 | -0.013518 | 0.0743165 | 0.144832 | -0.0963747 | 0.338541 | 0.322152 | -0.0421852 | -0.0251918 |
| educational_observed_share | 0.0522493 | 0.0757376 | -0.0908151 | -0.104357 | 0.0665275 | 0.108518 | 0.0671657 | -0.062817 | 0.128081 | 0.132548 | -0.00262811 | 0.023065 |
| park_green_observed_share | 0.087589 | 0.132084 | -0.11999 | 0.0235179 | 0.0507723 | 0.0766302 | 0.2007 | -0.039961 | 0.0574649 | 0.0520497 | -0.0629449 | -0.167989 |


**Spearman**

| X | morning_peak_ratio | evening_peak_ratio | late_night_ratio | weekend_ratio | intersection_ratio | rear_end_ratio | side_collision_ratio | pedestrian_collision_ratio | observed_accident_count | injuries_observed_sum | mean_injuries_per_accident | mean_annual_observed_accidents_per_fixed_km2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | -0.122293 | -0.0507257 | 0.0403786 | 0.0274559 | 0.37219 | -0.150561 | -0.16722 | 0.303919 | -0.238732 | -0.238188 | -0.0164303 | 0.531266 |
| elderly_ratio | -0.213489 | -0.126269 | 0.171803 | 0.125687 | -0.0700123 | -0.00351546 | -0.278795 | -0.00368665 | 0.0660269 | 0.060278 | -0.0058361 | 0.240169 |
| children_ratio | 0.0542877 | 0.165478 | -0.174385 | -0.236153 | 0.124455 | 0.128846 | 0.106957 | -0.0389688 | 0.0634801 | 0.058632 | -0.120236 | 0.00314192 |
| osm_road_density | -0.160387 | 0.0578421 | 0.165973 | -0.0741749 | 0.332971 | 0.148571 | -0.0937476 | 0.0449233 | 0.196293 | 0.199161 | 0.0544307 | 0.757379 |
| osm_major_road_ratio | 0.018039 | 0.0860256 | 0.243866 | -0.0418529 | -0.160293 | 0.332298 | -0.0417951 | -0.251402 | 0.41543 | 0.42384 | 0.153058 | 0.163051 |
| observed_signal_location_density | -0.0886235 | 0.0762284 | 0.0973162 | -0.0484055 | 0.304949 | 0.0508087 | 0.0986235 | 0.0895809 | 0.326388 | 0.330398 | 0.0275566 | 0.667346 |
| crosswalk_area_ratio | -0.110709 | 0.052781 | 0.121192 | -0.0784786 | 0.352084 | 0.097873 | 0.0203618 | 0.122775 | 0.280451 | 0.271902 | -0.0799036 | 0.789171 |
| median_annotated_road_width | 0.136264 | 0.0135553 | -0.0160432 | 0.0610234 | -0.095061 | 0.0573948 | 0.100605 | 0.023024 | 0.128746 | 0.120308 | -0.038478 | -0.0217148 |
| mrt_entrance_buffer_500m_ratio | -0.148316 | 0.13929 | 0.116942 | -0.115898 | 0.193178 | 0.208618 | -0.015972 | 0.00130385 | 0.286786 | 0.27899 | -0.0679782 | 0.555965 |
| mrt_entrance_density | -0.0643371 | 0.114207 | 0.119935 | -0.0758704 | 0.0949492 | 0.236698 | 0.00720992 | -0.0427104 | 0.351061 | 0.344122 | -0.0524179 | 0.306769 |
| residential_observed_share | -0.0265296 | -0.0440629 | -0.169232 | -0.0667927 | 0.283259 | -0.186255 | -0.082995 | 0.158655 | -0.372018 | -0.373544 | -0.0340536 | 0.117688 |
| commercial_observed_share | -0.231981 | 0.0458528 | 0.216025 | -0.0618193 | 0.182484 | 0.173115 | 0.0111043 | 0.0898628 | 0.373441 | 0.365774 | -0.0655805 | 0.670761 |
| industrial_observed_share | 0.119161 | 0.146892 | -0.0496331 | -0.157015 | -0.0481371 | 0.113164 | 0.160753 | -0.129593 | 0.266436 | 0.262596 | -0.054131 | -0.0633861 |
| educational_observed_share | 0.0745373 | 0.0896511 | -0.134679 | -0.104165 | -0.0293073 | 0.0733303 | 0.0845994 | -0.0498412 | 0.191214 | 0.187793 | -0.0317392 | -0.0679827 |
| park_green_observed_share | 0.0548466 | 0.124572 | -0.204899 | -0.0614374 | 0.100953 | 0.0483839 | 0.329857 | -0.0331189 | 0.113768 | 0.109102 | -0.067984 | -0.140927 |

### 表4 — Stronger Descriptive Associations（角色內按abs Pearson整理，非研究重要性排名）

| X | Y | pearson | spearman | N | quality |
| --- | --- | --- | --- | --- | --- |
| osm_road_density | mean_annual_observed_accidents_per_fixed_km2 | 0.711695 | 0.757379 | 456 | Core; registered stocks / fixed OSM, not traffic exposure |
| osm_major_road_ratio | injuries_observed_sum | 0.432523 | 0.42384 | 456 | Core; registered stocks / fixed OSM, not traffic exposure |
| osm_major_road_ratio | observed_accident_count | 0.416254 | 0.41543 | 456 | Core; registered stocks / fixed OSM, not traffic exposure |
| osm_road_density | intersection_ratio | 0.404637 | 0.332971 | 456 | Core; registered stocks / fixed OSM, not traffic exposure |
| population_density | mean_annual_observed_accidents_per_fixed_km2 | 0.400875 | 0.531266 | 456 | Core; registered stocks / fixed OSM, not traffic exposure |
| commercial_observed_share | mean_annual_observed_accidents_per_fixed_km2 | 0.6084 | 0.670761 | 456 | Measurement-limited B2 identified class area / full fixed area; unknown not0 |
| residential_observed_share | injuries_observed_sum | -0.392028 | -0.373544 | 456 | Measurement-limited B2 identified class area / full fixed area; unknown not0 |
| residential_observed_share | observed_accident_count | -0.388643 | -0.372018 | 456 | Measurement-limited B2 identified class area / full fixed area; unknown not0 |
| industrial_observed_share | observed_accident_count | 0.338541 | 0.266436 | 456 | Measurement-limited B2 identified class area / full fixed area; unknown not0 |
| industrial_observed_share | injuries_observed_sum | 0.322152 | 0.262596 | 456 | Measurement-limited B2 identified class area / full fixed area; unknown not0 |
| crosswalk_area_ratio | mean_annual_observed_accidents_per_fixed_km2 | 0.697208 | 0.789171 | 456 | Supplementary facilities; incomplete coverage / mixed source dates |
| observed_signal_location_density | mean_annual_observed_accidents_per_fixed_km2 | 0.569157 | 0.667346 | 456 | Supplementary facilities; incomplete coverage / mixed source dates |
| crosswalk_area_ratio | intersection_ratio | 0.39095 | 0.352084 | 456 | Supplementary facilities; incomplete coverage / mixed source dates |
| observed_signal_location_density | intersection_ratio | 0.283524 | 0.304949 | 456 | Supplementary facilities; incomplete coverage / mixed source dates |
| median_annotated_road_width | observed_accident_count | 0.280841 | 0.128746 | 453 | Supplementary facilities; incomplete coverage / mixed source dates |
| mrt_entrance_buffer_500m_ratio | mean_annual_observed_accidents_per_fixed_km2 | 0.526205 | 0.555965 | 456 | Time-limited MRT2026 after2024–2025 |
| mrt_entrance_density | mean_annual_observed_accidents_per_fixed_km2 | 0.353272 | 0.306769 | 456 | Time-limited MRT2026 after2024–2025 |
| mrt_entrance_buffer_500m_ratio | intersection_ratio | 0.238746 | 0.193178 | 456 | Time-limited MRT2026 after2024–2025 |
| mrt_entrance_density | injuries_observed_sum | 0.221575 | 0.344122 | 456 | Time-limited MRT2026 after2024–2025 |
| mrt_entrance_density | observed_accident_count | 0.218958 | 0.351061 | 456 | Time-limited MRT2026 after2024–2025 |

### 表5 — Core Hypothesis Exploratory Evidence

| H | X | Y | N | pearson | spearman | within_r | weighted_r | N20_r | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H6-1 | osm_major_road_ratio | rear_end_ratio | 456 | 0.288066 | 0.332298 | 0.254962 | 0.325307 | 0.281835 | Descriptive evidence consistent with proposed question |
| H6-1 | osm_major_road_ratio | intersection_ratio | 456 | -0.139794 | -0.160293 | -0.191483 | -0.173612 | -0.176024 | Descriptive evidence consistent with proposed question |
| H6-2 | osm_road_density | intersection_ratio | 456 | 0.404637 | 0.332971 | 0.448831 | 0.35366 | 0.387683 | Descriptive evidence consistent with proposed question |
| H6-3 | population_density | pedestrian_collision_ratio | 456 | 0.260302 | 0.303919 | 0.279417 | 0.37694 | 0.298226 | Descriptive evidence consistent with proposed question |
| H6-5 | osm_road_density | observed_accident_count | 456 | 0.128316 | 0.196293 | 0.0495612 | NA | NA | Descriptive evidence consistent with proposed question |
| H6-5 | osm_major_road_ratio | observed_accident_count | 456 | 0.416254 | 0.41543 | 0.385122 | NA | NA | Descriptive evidence consistent with proposed question |
| H6-5 | osm_road_density | injuries_observed_sum | 456 | 0.131261 | 0.199161 | 0.0540363 | NA | NA | Descriptive evidence consistent with proposed question |
| H6-5 | osm_major_road_ratio | injuries_observed_sum | 456 | 0.432523 | 0.42384 | 0.400575 | NA | NA | Descriptive evidence consistent with proposed question |
| H6-6 | population_density | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0.400875 | 0.531266 | 0.317958 | NA | NA | Descriptive evidence consistent with proposed question |
| H6-4 | elderly_ratio | T5 complete5 | 456 | NA | NA | NA | NA | NA | Mixed exploratory evidence; complete profile, no global test |
| H6-4 | children_ratio | T5 complete5 | 456 | NA | NA | NA | NA | NA | Mixed exploratory evidence; complete profile, no global test |


H6-4已包含在45組成分配對的十組全市／區內診斷；不能合併成虛構單一組成相關或全域檢定。

| X | Y | N | full_r | within_r |
| --- | --- | --- | --- | --- |
| elderly_ratio | T5_0_raw | 456 | -0.180097 | -0.120544 |
| elderly_ratio | T5_1_raw | 456 | 0.162256 | 0.14707 |
| elderly_ratio | T5_2_raw | 456 | -0.136921 | -0.0854296 |
| elderly_ratio | T5_3_raw | 456 | -0.074262 | -0.0938916 |
| elderly_ratio | T5_4_raw | 456 | 0.161902 | 0.084087 |
| children_ratio | T5_0_raw | 456 | 0.0317465 | 0.059412 |
| children_ratio | T5_1_raw | 456 | -0.116211 | -0.109381 |
| children_ratio | T5_2_raw | 456 | 0.162441 | 0.101813 |
| children_ratio | T5_3_raw | 456 | 0.153857 | 0.117195 |
| children_ratio | T5_4_raw | 456 | -0.164687 | -0.114581 |

### 表6 — Geographic Comparison（九個事前scalar核心配對）

| X | Y | full_r | within_r | between_equal_district_r | between_villageN_weighted_r | district_adjusted_rank_association | N |
| --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | pedestrian_collision_ratio | 0.260302 | 0.279417 | 0.0481148 | 0.137135 | 0.322111 | 456 |
| population_density | mean_annual_observed_accidents_per_fixed_km2 | 0.400875 | 0.317958 | 0.684579 | 0.699806 | 0.471037 | 456 |
| osm_road_density | intersection_ratio | 0.404637 | 0.448831 | 0.284493 | 0.300799 | 0.395319 | 456 |
| osm_road_density | observed_accident_count | 0.128316 | 0.0495612 | 0.587316 | 0.571084 | 0.0817581 | 456 |
| osm_road_density | injuries_observed_sum | 0.131261 | 0.0540363 | 0.599961 | 0.573848 | 0.093905 | 456 |
| osm_major_road_ratio | intersection_ratio | -0.139794 | -0.191483 | 0.527305 | 0.491606 | -0.208798 | 456 |
| osm_major_road_ratio | rear_end_ratio | 0.288066 | 0.254962 | 0.481041 | 0.534879 | 0.297311 | 456 |
| osm_major_road_ratio | observed_accident_count | 0.416254 | 0.385122 | 0.745153 | 0.745583 | 0.353224 | 456 |
| osm_major_road_ratio | injuries_observed_sum | 0.432523 | 0.400575 | 0.774179 | 0.775664 | 0.363286 | 456 |

共變異數用一致N分母逐180配對核對CovT=CovW+CovB；不得rT=rW+rB。全部全市／區內方向改變與近零係數分開登錄，本次沒有兩端|r|皆≥.1的反向案例。區間只12區，等區與按里數權重不同；不能把demeaning視為已調整核心5X或因果混淆控制。

### 表7 — VIF and Design Diagnostics

| design | variable | N | VIF | within_VIF | flag_ge5 | flag_ge10 |
| --- | --- | --- | --- | --- | --- | --- |
| REG-S2 full456 | population_density | 456 | 2.0235 | False | False | False |
| REG-S2 full456 | elderly_ratio | 456 | 1.81463 | False | False | False |
| REG-S2 full456 | children_ratio | 456 | 1.77787 | False | False | False |
| REG-S2 full456 | osm_road_density | 456 | 2.07359 | False | False | False |
| REG-S2 full456 | osm_major_road_ratio | 456 | 1.25382 | False | False | False |
| REG-S3 full456 | population_density | 456 | 2.233 | False | False | False |
| REG-S3 full456 | elderly_ratio | 456 | 2.97929 | False | False | False |
| REG-S3 full456 | children_ratio | 456 | 2.79017 | False | False | False |
| REG-S3 full456 | osm_road_density | 456 | 2.36523 | False | False | False |
| REG-S3 full456 | osm_major_road_ratio | 456 | 1.36078 | False | False | False |
| Within-district coreX VIF | population_density | 456 | 1.87304 | True | False | False |
| Within-district coreX VIF | elderly_ratio | 456 | 2.12748 | True | False | False |
| Within-district coreX VIF | children_ratio | 456 | 2.12306 | True | False | False |
| Within-district coreX VIF | osm_road_density | 456 | 1.65753 | True | False | False |
| Within-district coreX VIF | osm_major_road_ratio | 456 | 1.23353 | True | False | False |
| REG-S3 count free logA | population_density | 456 | 3.50291 | False | False | False |
| REG-S3 count free logA | elderly_ratio | 456 | 2.97959 | False | False | False |
| REG-S3 count free logA | children_ratio | 456 | 2.79024 | False | False | False |
| REG-S3 count free logA | osm_road_density | 456 | 3.38903 | False | False | False |
| REG-S3 count free logA | osm_major_road_ratio | 456 | 1.41138 | False | False | False |
| REG-S3 count free logA | log_fixed_area | 456 | 5.17835 | False | True | False |
| REG-S3 matched width453 | population_density | 453 | 2.20449 | False | False | False |
| REG-S3 matched width453 | elderly_ratio | 453 | 2.99294 | False | False | False |
| REG-S3 matched width453 | children_ratio | 453 | 2.76158 | False | False | False |
| REG-S3 matched width453 | osm_road_density | 453 | 2.33611 | False | False | False |
| REG-S3 matched width453 | osm_major_road_ratio | 453 | 1.36684 | False | False | False |
| REG-S4 rear matched width453 | population_density | 453 | 2.20954 | False | False | False |
| REG-S4 rear matched width453 | elderly_ratio | 453 | 2.99548 | False | False | False |
| REG-S4 rear matched width453 | children_ratio | 453 | 2.76432 | False | False | False |
| REG-S4 rear matched width453 | osm_road_density | 453 | 2.33932 | False | False | False |
| REG-S4 rear matched width453 | osm_major_road_ratio | 453 | 1.37836 | False | False | False |
| REG-S4 rear matched width453 | median_annotated_road_width | 453 | 1.06368 | False | False | False |
| REG-S4 signal+crosswalk | population_density | 456 | 2.23937 | False | False | False |
| REG-S4 signal+crosswalk | elderly_ratio | 456 | 3.06179 | False | False | False |
| REG-S4 signal+crosswalk | children_ratio | 456 | 2.84643 | False | False | False |
| REG-S4 signal+crosswalk | osm_road_density | 456 | 3.38217 | False | False | False |
| REG-S4 signal+crosswalk | osm_major_road_ratio | 456 | 1.42278 | False | False | False |
| REG-S4 signal+crosswalk | observed_signal_location_density | 456 | 2.18855 | False | False | False |
| REG-S4 signal+crosswalk | crosswalk_area_ratio | 456 | 3.46709 | False | False | False |


原始量綱／展示增量／連續變數zscore後condition分開；截距與district dummy保持。

| design | N | columns | rank | condition_original_units | condition_reporting_increment_scale | condition_continuous_zscore |
| --- | --- | --- | --- | --- | --- | --- |
| REG-S2 full456 | 456 | 6 | 6 | 1.61198e+06 | 88.5003 | 2.61947 |
| REG-S3 full456 | 456 | 17 | 17 | 2.11145e+06 | 144.566 | 18.8247 |
| Within-district coreX VIF | 456 | 5 | 5 | 1.02072e+06 | 11.0468 | 2.66091 |
| REG-S3 count free logA | 456 | 18 | 18 | 2.11167e+06 | 148.179 | 23.0342 |
| REG-S3 matched width453 | 453 | 17 | 17 | 2.12341e+06 | 145.164 | 18.7344 |
| REG-S4 rear matched width453 | 453 | 18 | 18 | 2.12385e+06 | 241.861 | 18.8824 |
| REG-S4 signal+crosswalk | 456 | 19 | 19 | 1.48115e+07 | 605.244 | 24.2736 |

### 表8 — Common Denominator Diagnostics

| X | Y | N | pearson | spearman |
| --- | --- | --- | --- | --- |
| mean_monthly_population | observed_accident_count | 456 | 0.0332121 | 0.0872049 |
| population_density | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0.400875 | 0.531266 |
| osm_road_length_km | observed_accident_count | 456 | 0.454649 | 0.436641 |
| osm_road_density | mean_annual_observed_accidents_per_fixed_km2 | 456 | 0.711695 | 0.757379 |
| fixed_village_area_km2 | mean_monthly_population | 456 | -0.1792 | 0.185994 |
| fixed_village_area_km2 | osm_road_length_km | 456 | 0.727063 | 0.889264 |
| fixed_village_area_km2 | observed_accident_count | 456 | 0.00066538 | 0.232862 |
| fixed_village_area_km2 | population_density | 456 | -0.440568 | -0.894321 |
| fixed_village_area_km2 | osm_road_density | 456 | -0.533349 | -0.712307 |
| fixed_village_area_km2 | mean_annual_observed_accidents_per_fixed_km2 | 456 | -0.368719 | -0.626904 |

### 表9 — T5 Complete Composition（fraction；等里及分母加權分開）

| X | group | N | lower | upper | weighting | effective_accidents | component_0 | component_1 | component_2 | component_3 | component_4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CITY | CITY | 456 | 0 | 1 | equal village | 44212 | 0.167581 | 0.474427 | 0.143132 | 0.125251 | 0.0896084 |
| CITY | CITY | 456 | 0 | 1 | valid-accident denominator | 44212 | 0.167511 | 0.462657 | 0.150615 | 0.126165 | 0.0930517 |
| elderly_ratio | Q1 | 114 | 0.136607 | 0.21321 | equal village | 11055 | 0.176408 | 0.463932 | 0.151812 | 0.127528 | 0.08032 |
| elderly_ratio | Q1 | 114 | 0.136607 | 0.21321 | valid-accident denominator | 11055 | 0.178019 | 0.456264 | 0.160289 | 0.123835 | 0.081592 |
| elderly_ratio | Q2 | 114 | 0.21321 | 0.23707 | equal village | 10772 | 0.175654 | 0.463844 | 0.147164 | 0.129399 | 0.0839386 |
| elderly_ratio | Q2 | 114 | 0.21321 | 0.23707 | valid-accident denominator | 10772 | 0.174062 | 0.461938 | 0.148069 | 0.127553 | 0.0883773 |
| elderly_ratio | Q3 | 114 | 0.23707 | 0.257591 | equal village | 10228 | 0.170447 | 0.476693 | 0.136782 | 0.123886 | 0.0921915 |
| elderly_ratio | Q3 | 114 | 0.23707 | 0.257591 | valid-accident denominator | 10228 | 0.17237 | 0.460012 | 0.14431 | 0.126613 | 0.0966953 |
| elderly_ratio | Q4 | 114 | 0.257591 | 0.341135 | equal village | 12157 | 0.147814 | 0.49324 | 0.136772 | 0.12019 | 0.101984 |
| elderly_ratio | Q4 | 114 | 0.257591 | 0.341135 | valid-accident denominator | 12157 | 0.148063 | 0.471333 | 0.149379 | 0.126676 | 0.104549 |
| children_ratio | Q1 | 114 | 0.0562662 | 0.0906682 | equal village | 8863 | 0.165308 | 0.495039 | 0.125405 | 0.112794 | 0.101454 |
| children_ratio | Q1 | 114 | 0.0562662 | 0.0906682 | valid-accident denominator | 8863 | 0.164843 | 0.471736 | 0.135507 | 0.120275 | 0.107638 |
| children_ratio | Q2 | 114 | 0.0906682 | 0.109196 | equal village | 11571 | 0.173447 | 0.461694 | 0.147075 | 0.123864 | 0.0939202 |
| children_ratio | Q2 | 114 | 0.0906682 | 0.109196 | valid-accident denominator | 11571 | 0.170426 | 0.453202 | 0.148302 | 0.128425 | 0.0996457 |
| children_ratio | Q3 | 114 | 0.109196 | 0.137692 | equal village | 13018 | 0.165325 | 0.476957 | 0.14818 | 0.1266 | 0.0829369 |
| children_ratio | Q3 | 114 | 0.109196 | 0.137692 | valid-accident denominator | 13018 | 0.164081 | 0.464664 | 0.159241 | 0.125211 | 0.0868029 |
| children_ratio | Q4 | 114 | 0.137692 | 0.267821 | equal village | 10760 | 0.166244 | 0.464019 | 0.151869 | 0.137745 | 0.0801224 |
| children_ratio | Q4 | 114 | 0.137692 | 0.267821 | valid-accident denominator | 10760 | 0.170725 | 0.462918 | 0.155112 | 0.12974 | 0.0815056 |

五欄依序06–09／09–17／17–19／19–22／22–06，長3/8/2/3/8h；A8早尖峰07–09不同。完整向量和1，事故比例不是每小時事故強度或通勤目的。低N版本另表以原X邊界篩選，未重新選分組。

### 表10 — C4 Complete Composition（fraction）

| X | group | N | lower | upper | weighting | effective_accidents | component_0 | component_1 | component_2 | component_3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CITY | CITY | 456 | 0 | 1 | equal village | 44197 | 0.125431 | 0.191359 | 0.100901 | 0.582309 |
| CITY | CITY | 456 | 0 | 1 | valid-accident denominator | 44197 | 0.144422 | 0.19757 | 0.0890558 | 0.568953 |
| osm_major_road_ratio | Q1 | 342 | 0 | 0.135074 | equal village | 27739 | 0.116506 | 0.190928 | 0.10671 | 0.585856 |
| osm_major_road_ratio | Q1 | 342 | 0 | 0.135074 | valid-accident denominator | 27739 | 0.132377 | 0.195897 | 0.0978406 | 0.573885 |
| osm_major_road_ratio | Q2 | 114 | 0.135074 | 0.488236 | equal village | 16458 | 0.152205 | 0.192652 | 0.0834751 | 0.571668 |
| osm_major_road_ratio | Q2 | 114 | 0.135074 | 0.488236 | valid-accident denominator | 16458 | 0.164722 | 0.200389 | 0.0742496 | 0.560639 |
| osm_road_density | Q1 | 114 | 2.4699 | 19.5851 | equal village | 8985 | 0.114865 | 0.203659 | 0.0988483 | 0.582628 |
| osm_road_density | Q1 | 114 | 2.4699 | 19.5851 | valid-accident denominator | 8985 | 0.143795 | 0.220033 | 0.0825821 | 0.553589 |
| osm_road_density | Q2 | 114 | 19.5851 | 27.2267 | equal village | 12580 | 0.125217 | 0.198128 | 0.102533 | 0.574123 |
| osm_road_density | Q2 | 114 | 19.5851 | 27.2267 | valid-accident denominator | 12580 | 0.143402 | 0.205723 | 0.0872019 | 0.563672 |
| osm_road_density | Q3 | 114 | 27.2267 | 33.6184 | equal village | 11159 | 0.12393 | 0.182828 | 0.102245 | 0.590998 |
| osm_road_density | Q3 | 114 | 27.2267 | 33.6184 | valid-accident denominator | 11159 | 0.138453 | 0.186934 | 0.0940048 | 0.580608 |
| osm_road_density | Q4 | 114 | 33.6184 | 48.8682 | equal village | 11473 | 0.137713 | 0.18082 | 0.0999802 | 0.581487 |
| osm_road_density | Q4 | 114 | 33.6184 | 48.8682 | valid-accident denominator | 11473 | 0.151835 | 0.181382 | 0.0913449 | 0.575438 |
| population_density | Q1 | 114 | 52.1279 | 13319.4 | equal village | 14367 | 0.13617 | 0.20335 | 0.0807803 | 0.5797 |
| population_density | Q1 | 114 | 52.1279 | 13319.4 | valid-accident denominator | 14367 | 0.162664 | 0.219252 | 0.0697432 | 0.54834 |
| population_density | Q2 | 114 | 13319.4 | 27000 | equal village | 12914 | 0.130348 | 0.200042 | 0.0990072 | 0.570603 |
| population_density | Q2 | 114 | 13319.4 | 27000 | valid-accident denominator | 12914 | 0.143333 | 0.193821 | 0.0883537 | 0.574493 |
| population_density | Q3 | 114 | 27000 | 38638.8 | equal village | 9662 | 0.126053 | 0.197948 | 0.0965587 | 0.57944 |
| population_density | Q3 | 114 | 27000 | 38638.8 | valid-accident denominator | 9662 | 0.14024 | 0.193645 | 0.0935624 | 0.572552 |
| population_density | Q4 | 114 | 38638.8 | 105637 | equal village | 7254 | 0.109153 | 0.164095 | 0.12726 | 0.599492 |
| population_density | Q4 | 114 | 38638.8 | 105637 | valid-accident denominator | 7254 | 0.115798 | 0.166529 | 0.122553 | 0.59512 |

四欄追撞／側撞／人車代理／Other valid。major大量零造成重複四分位切點，因此實際僅兩組342／114里；CSV的Q1/Q2只是合併後順序，非每組25%，圖用G1/G2。Other保留所有原已知有效類，未知15不放Other；未建新碰撞類別。

### 表11 — Weighting and Low-denominator Sensitivity

| X | Y | main_r | weighted_r | N10_r | N20_r | meaning |
| --- | --- | --- | --- | --- | --- | --- |
| osm_major_road_ratio | rear_end_ratio | 0.288066 | 0.325307 | 0.289115 | 0.281835 | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| osm_major_road_ratio | intersection_ratio | -0.139794 | -0.173612 | -0.171178 | -0.176024 | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| osm_road_density | intersection_ratio | 0.404637 | 0.35366 | 0.384511 | 0.387683 | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| population_density | pedestrian_collision_ratio | 0.260302 | 0.37694 | 0.285589 | 0.298226 | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| osm_road_density | observed_accident_count | 0.128316 | NA | NA | NA | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| osm_major_road_ratio | observed_accident_count | 0.416254 | NA | NA | NA | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| osm_road_density | injuries_observed_sum | 0.131261 | NA | NA | NA | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| osm_major_road_ratio | injuries_observed_sum | 0.432523 | NA | NA | NA | ownN weighting / restricted-sample target; NA=not planned for this count outcome |
| population_density | mean_annual_observed_accidents_per_fixed_km2 | 0.400875 | NA | NA | NA | ownN weighting / restricted-sample target; NA=not planned for this count outcome |


完整T5的固定主分位邊界低分母描述；最大差為每個分組／成分的最大絕對pp改變，不是正式模型敏感度。

| X | weighting | N_threshold | retained_villages | excluded_villages | max_abs_group_component_change_pp | fixed_main_quantile_boundaries |
| --- | --- | --- | --- | --- | --- | --- |
| children_ratio | equal village | 10 | 450 | 6 | 1.12194 | True |
| children_ratio | equal village | 20 | 434 | 22 | 0.944376 | True |
| children_ratio | valid-accident denominator | 10 | 450 | 6 | 0.0622809 | True |
| children_ratio | valid-accident denominator | 20 | 434 | 22 | 0.0820112 | True |
| elderly_ratio | equal village | 10 | 450 | 6 | 1.1444 | True |
| elderly_ratio | equal village | 20 | 434 | 22 | 1.23272 | True |
| elderly_ratio | valid-accident denominator | 10 | 450 | 6 | 0.0396454 | True |
| elderly_ratio | valid-accident denominator | 20 | 434 | 22 | 0.0776682 | True |

### 表12 — Model Readiness（七主要＋C4補充；尚未擬合）

| model_id | role | eligible_N | design_rank | design_columns | parameters | composition_categories_present | readiness |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-intersection_ratio-S3-E | primary | 456 | 17 | 17 | 17 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| F-rear_end_ratio-S3-E | primary | 456 | 17 | 17 | 17 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| F-pedestrian_collision_ratio-S3-E | primary | 456 | 17 | 17 | 17 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| M-T5-S3-E | primary | 456 | 17 | 17 | 68 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| P-N-freeA-S3 | primary | 456 | 18 | 18 | 18 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| P-J-freeA-S3 | primary | 456 | 18 | 18 | 18 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| P-N-areaTime-S3 | primary | 456 | 17 | 17 | 17 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |
| M-C4-S3-E | supplementary | 456 | 17 | 17 | 51 | True | Data/design ready; high-dimensional synthetic test and Unit63 authorization required |

### 表13 — Exploratory Finding Candidates（未編正式Finding號）

| candidate_id | title | evidence | counterevidence | limitation | next | approved |
| --- | --- | --- | --- | --- | --- | --- |
| E62-A | 主要道路與事故組成之連續描述 | [{"H": "H6-1", "X": "osm_major_road_ratio", "Y": "rear_end_ratio", "N": 456, "pearson": 0.28806636378227, "spearman": 0.33229813569256256, "within_r": 0.25496165056842984, "adjusted_rank": 0.2973108596350042, "weighted_r": 0.3253070368359608, "N20_r": 0.281834747446271, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}, {"H": "H6-1", "X": "osm_major_road_ratio", "Y": "intersection_ratio", "N": 456, "pearson": -0.13979382616468705, "spearman": -0.1602925845497778, "within_r": -0.1914832642053621, "adjusted_rank": -0.20879778723585432, "weighted_r": -0.17361234810278442, "N20_r": -0.17602368304375487, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}, {"H": "H6-2", "X": "osm_road_density", "Y": "intersection_ratio", "N": 456, "pearson": 0.4046369502498177, "spearman": 0.33297139592581876, "within_r": 0.4488308006026545, "adjusted_rank": 0.3953192234463085, "weighted_r": 0.3536596528798033, "N20_r": 0.3876826368917845, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}] | Geography, ties/extremes, weaker counterparts, weighting/lowN differences and full composition closure as attached | Unadjusted exploratory association; source time/quality, shared denominators, finite city spatial dependence; no effect/causal claim | Frozen REG-S3 later; no automatic model change or Finding approval | False |
| E62-B | 人口與事故空間集中：尺度與區內差異 | [{"H": "H6-3", "X": "population_density", "Y": "pedestrian_collision_ratio", "N": 456, "pearson": 0.2603023991575692, "spearman": 0.303918610355946, "within_r": 0.27941696304678365, "adjusted_rank": 0.3221110690777247, "weighted_r": 0.376939570558716, "N20_r": 0.29822634358205186, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}, {"H": "H6-6", "X": "population_density", "Y": "mean_annual_observed_accidents_per_fixed_km2", "N": 456, "pearson": 0.40087450058684765, "spearman": 0.5312657168928043, "within_r": 0.31795765417947613, "adjusted_rank": 0.47103727630657377, "weighted_r": null, "N20_r": null, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": true, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}] | Geography, ties/extremes, weaker counterparts, weighting/lowN differences and full composition closure as attached | Unadjusted exploratory association; source time/quality, shared denominators, finite city spatial dependence; no effect/causal claim | Frozen REG-S3 later; no automatic model change or Finding approval | False |
| E62-C | 年齡結構與完整時間輪廓 | [{"H": "H6-4", "X": "elderly_ratio", "Y": "T5 complete5", "N": 456, "pearson": null, "spearman": null, "within_r": null, "adjusted_rank": null, "weighted_r": null, "N20_r": null, "status": "Mixed exploratory evidence; complete profile, no global test", "quality": "registered age stock; closure; unadjusted quantile groups", "shared_area": false, "T5_Q4_minus_Q1_pp": "[-2.8594373524235275, 2.930806989230489, -1.50399551702467, -0.7337334972050052, 2.1663593774227135]", "next_model": "Original full T5 age global4 restrictions; needs high-dimensional synthetic tests / Unit63 authorization", "formal_test_performed": false}, {"H": "H6-4", "X": "children_ratio", "Y": "T5 complete5", "N": 456, "pearson": null, "spearman": null, "within_r": null, "adjusted_rank": null, "weighted_r": null, "N20_r": null, "status": "Mixed exploratory evidence; complete profile, no global test", "quality": "registered age stock; closure; unadjusted quantile groups", "shared_area": false, "T5_Q4_minus_Q1_pp": "[0.09353543389153396, -3.101955634676423, 2.646429155736257, 2.495171486153511, -2.1331804411048787]", "next_model": "Original full T5 age global4 restrictions; needs high-dimensional synthetic tests / Unit63 authorization", "formal_test_performed": false}] | Geography, ties/extremes, weaker counterparts, weighting/lowN differences and full composition closure as attached | Unadjusted exploratory association; source time/quality, shared denominators, finite city spatial dependence; no effect/causal claim | Frozen REG-S3 later; no automatic model change or Finding approval | False |
| E62-D | 道路與觀測事故／受傷負擔 | [{"H": "H6-5", "X": "osm_road_density", "Y": "observed_accident_count", "N": 456, "pearson": 0.12831622013412256, "spearman": 0.1962927738019148, "within_r": 0.04956118309969163, "adjusted_rank": 0.08175813783942064, "weighted_r": null, "N20_r": null, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}, {"H": "H6-5", "X": "osm_major_road_ratio", "Y": "observed_accident_count", "N": 456, "pearson": 0.41625445288554835, "spearman": 0.4154295192176528, "within_r": 0.3851221150886886, "adjusted_rank": 0.35322390281579447, "weighted_r": null, "N20_r": null, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}, {"H": "H6-5", "X": "osm_road_density", "Y": "injuries_observed_sum", "N": 456, "pearson": 0.13126088679461914, "spearman": 0.19916058653373606, "within_r": 0.05403633145720391, "adjusted_rank": 0.09390503918035292, "weighted_r": null, "N20_r": null, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}, {"H": "H6-5", "X": "osm_major_road_ratio", "Y": "injuries_observed_sum", "N": 456, "pearson": 0.43252250779043977, "spearman": 0.42383982334212245, "within_r": 0.40057530073135394, "adjusted_rank": 0.36328601111768344, "weighted_r": null, "N20_r": null, "status": "Descriptive evidence consistent with proposed question", "quality": "Core; registered stocks / fixed OSM, not traffic exposure", "shared_area": false, "next_model": "Original frozen REG-S3; no hypothesis modification", "formal_test_performed": false}] | Geography, ties/extremes, weaker counterparts, weighting/lowN differences and full composition closure as attached | Unadjusted exploratory association; source time/quality, shared denominators, finite city spatial dependence; no effect/causal claim | Frozen REG-S3 later; no automatic model change or Finding approval | False |

### 表14 — Required Method Amendments

| issue | affected | blocking | response | human_approval |
| --- | --- | --- | --- | --- |
| 資料／rank／必要分母／完整類別 | sevenprimary+C4supp | 未發現要求改設計的阻礙 | 保留原H與REG-S3；高維壓力測試留6.3 | 6.3另授權 |
| Wendland1000代表點有限有效權重 | future spatial inference | 不阻斷本次探索；正式推論條件未由鄰居數保證 | 保存23孤立／207低權重等診斷；保留核准候選，不自動換頻寬 | 需審閱空間推論支持度 |
| 原nested model metadata舊approved=False | carried-forward provenance flags | 非方法變更 | 新top-level學生核准與有限修訂為現行設計，6.3–6.5執行仍False；原SHA不改 | 本次明示設計已核准 |

### 表15 — Final Execution Status

| status | result |
| --- | --- |
| U61學生驗收／Chapter6統計契約 | Approved; professor/team unconfirmed |
| H家族／主要限制／主模型 | 6 /11 /7；修改0 |
| 主要180／有效180／環境105 | 全部完成；primary168×456+12×453 |
| 組成成分／weightedPearson | 45 /40；非新增正式H |
| X-only投影／事故Outcome fit | 39 /0 |
| 正式Wald／Holm／AME／殘差 | 0 /0 /0 /0 |
| 新增分群／原模型refit／新研究變數／刪除 | 0 /0 /0 /0 |
| 新正式Finding／6.3–6.5授權 | 0 /False |
| 規劃進度 | 正式71%；待學生驗收後可74% |
| Git寫入／人工作業 | 0 /Pending review; individual manual work unconfirmed |

## C. 研究解釋與反證

本次都市環境與事故形態的線索具有面向差別。major與追撞的中弱單調關聯、與路口負向關聯，呼應原M03高追撞／低路口的部分群平均輪廓，但個別變數相關不是群差，也不是獨立驗證。道路密度與路口的區內關聯仍約.449，反之道路密度與事故／受傷總量區內只約.050／.054；保留弱結果，不以較大的密度相關替換原負擔問題。人口密度×人車代理的trial加權r=.376940，比等里.260302高，權重是在回答較多有效事故紀錄的地區，不是逆變異權重或正式Grouped結果。

人口與道路之「量」與「密度」必須同頁呈現。面積與道路線長r=.727063、rho=.889264；面積與道路密度r=−.533349、與事故密度r=−.368719。人口密度與事故密度共同1/A、與總事故共享分母／分子的交錯，足以要求後續自由面積與offset各守其研究目標，不能據此宣稱已辨識機械偏誤或面積因果作用。J=Nvalid×M以有效事故44,211而非全部44,212核對，事故與傷者同來源及衍生依賴不等於四次驗證。

年齡分組呈現完整T5而非單一「通勤型」。較高高齡比組晨間較低、日間／深夜較高；較高幼年比組深夜較低，但晨間端點差很小。各組114里，完整五類與trial加權均保存。這些未調整的分位描述不是局部AME、模型預測或新固定行政里分類；closure也使成分互相關相依。後續原T5兩個年齡的全4係數限制仍是原問題，未因某成分較明顯而替換。

6組Pearson／Spearman差≥.15者涉及號誌×事故／受傷、路寬×事故／受傷、商業觀測分區×事故／受傷；完整180皆保留，額外7圖依預先差異規則、另5固定品質／尺度例，不只選高r。所有極端原里保留，沒有Winsorize或結果導向刪樣；P1/P99、IQR旗標、紅色低N點、rank對照與有限N10/20表揭露敏感性。這些檢查不能證明任何極端里皆無影響。

B2五觀測比例實為已辨識類別面積／完整固定里域，分母不是已辨識總量。未知面積及原L/U保留，60配對均標Measurement-limited；未計覆蓋門檻相關搜索，未將group差異界限當相關界限。號誌為觀測位置不是完整路口，行穿為面積不是行人流，路寬僅註記且缺3里；MRT2026晚於事故期，相關只能描述後期設施現況與既往事故的空間共同分布。

核心滿秩及中等VIF不是正式非線性模型存在／收斂的證據。自由logA增加一參數、VIF約5.178需注意，但沒有授權按VIF刪變數。Wendland1000代表點的有效非自身支持遠少於中位11個鄰居，23里無鄰居、207里非對角權重和<1，須人工審閱正式空間過程推論的合理性。此次保持原已核准候選，不根據相關大小選頻寬；未計正式殘差、CI、p或Holm。

原Finding05/06、完整分群與原模型值保持；有限TrackA/B比較另JSON列原群1事故mean128.431818／傷者mean172.621212及等里／聚合密度排序差。群平均差與連續關聯的研究對象不同，共用資料不代表獨立證據；Chapter7才正式整合。四個E62候選均未核准、未編Finding08；原Findings01–07核准範圍不變。

## D. 技術交付、驗收與停止


| path | clean_kernel | kernel | code_cells | embedded_PNG | errors | new_correlation_or_projection_calculations_this_review | accident_outcome_fit_calls | seconds | sha256 | no_packages_environment_ACL_security_changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| finding/taipei_correlation_exploratory_association.ipynb | True | DSSI Urban Crash | 30 | 25 | 0 | 0 | 0 | 4.00999 | c6dce594ab46b33f9390f66f289346174589e8876c85a1d8ca5cd16dec137ed4 | True |

正式[Notebook](../finding/taipei_correlation_exploratory_association.ipynb)遵教師Background欄位順序、套件、原處理資料實際前十筆、全部使用變數摘要及The actual analysis starts below。28研究章節，25PNG涵蓋24要求家族及鄰域支持；scatter僅9核心＋12補充獨特配對。數值／圖表都來自實際已保存結果，乾淨review不重算分析、不fit；無HTML或新環境。

獨立核對共2882項，另15人工診斷案例及19授權拒絕（已包含於核對總數）。實證核對用不同np.corrcoef、pandas平均rank、區塊loop、np.cov、加權np.average及相關矩陣逆對角VIF；不重叫同分析Helper自證。X-only39次投影依設計／樣本去重，七個unique設計；不將它們計成事故Outcome迴歸。原Validator保留、3,033斷言通過後只因合法新提交觸發舊Git guard。

2,116起始前序檔與689歷史expected保護；U61manifest177筆及指定proposal／manifest／原資料SHA逐項核對，PROJECT唯一允許更新前序檔。原觀測baseline未替換歷史expected。新正式核准契約SHA `0590f9630e8216cdaf31c3bbb4ee991fb4a7d3dfe9177f92eac1f1df0ef30abf`，在新相關查看前凍結；未因探索結果改動，後續metadata說明另檔且保留原SHA。

Git沿用學生本機新提交`07a7a92ebf24bfbb436101f5ff8ce08cc37cde63`、main及cachedorigin，stage空；只有PROJECT tracked diff與本單元untracked，未fetch／stage／commit／push／reset／換分支。cachedref不是即時推送證據。三共同作者與DA詹明翰／DE謝子詮／PM曾翊涵預定職責保持；Codex完成本輪程式／統計／圖／技術核對，個別人工工作與教授／全組驗收未確認。

沿用Windows既有DSSI kernel；無套件／ACL／環境／安全變更。ModeA本地執行，FullModeB／跨機器未驗證，原fixedZIP及來源權利依賴保持。資料無須重建或新增輸入處理層；原CSV bytes不變，分析結果另置finding資產。

### 研究圖索引

- [01 Pearson：完整15×12配對；†補充 ‡晚期MRT §受限B2](../finding/assets/taipei_correlation_exploratory_association/01-matrix-pearson.png)
- [02 Spearman：平均名次處理ties；†補充 ‡晚期MRT §受限B2](../finding/assets/taipei_correlation_exploratory_association/02-matrix-spearman.png)
- [03 Spearman − Pearson；同一±1色階；†補充 ‡晚期MRT §受限B2](../finding/assets/taipei_correlation_exploratory_association/03-matrix-difference.png)
- [04 逐配對有效行政里N；路寬453，其餘456；†補充 ‡晚期MRT §受限B2](../finding/assets/taipei_correlation_exploratory_association/04-matrix-N.png)
- [05 12項事故Outcomes完整分布：真零與極端觀測保留](../finding/assets/taipei_correlation_exploratory_association/05-outcome-distributions.png)
- [06 五項核心環境分布；major大量零值形成ties](../finding/assets/taipei_correlation_exploratory_association/06-core-X-distributions.png)
- [07 九個事前核心配對全數呈現：無迴歸線、無結果篩選](../finding/assets/taipei_correlation_exploratory_association/07-core-nine-scatters.png)
- [08 Exploratory diagnostic：固定5例＋方法差異排序7例；共12配對](../finding/assets/taipei_correlation_exploratory_association/08-supplementary-twelve.png)
- [09 固定分位組描述；ties不拆分，major合併為342／114里兩組；IQR非CI](../finding/assets/taipei_correlation_exploratory_association/09-quantile-profiles.png)
- [10 全市、區內與區間關聯不同；區內描述不等於REG-S3](../finding/assets/taipei_correlation_exploratory_association/10-geographic-comparison.png)
- [11 Cov(T)=Cov(W)+Cov(B)；相關係數不能直接相加](../finding/assets/taipei_correlation_exploratory_association/11-covariance-decomposition.png)
- [12 九核心配對×12區：個別區相關](../finding/assets/taipei_correlation_exploratory_association/12-district-core-profiles.png)
- [13 15項環境變數完整105不重複配對；受限角色保持](../finding/assets/taipei_correlation_exploratory_association/13-environment-correlations.png)
- [14 核心VIF：全FE與區內VIF不同；不按門檻自動刪X](../finding/assets/taipei_correlation_exploratory_association/14-VIF.png)
- [15 原始量與密度：研究對象改變，差異不等於已證明分母偏誤](../finding/assets/taipei_correlation_exploratory_association/15-original-density-scale.png)
- [16 人口密度與事故量負向、與事故密度正向：共用面積須並列](../finding/assets/taipei_correlation_exploratory_association/16-population-scale.png)
- [17 道路密度與負擔：總量弱、面積集中較高；兩者共享A](../finding/assets/taipei_correlation_exploratory_association/17-road-burden.png)
- [18 四項C負擔依賴：不是四份獨立驗證或傷勢嚴重度](../finding/assets/taipei_correlation_exploratory_association/18-burden-dependence.png)
- [19 高齡比例四分位與完整T5：等里與有效事故加權，不是AME](../finding/assets/taipei_correlation_exploratory_association/19-T5-elderly_ratio.png)
- [20 幼年比例四分位與完整T5：等里與有效事故加權，不是AME](../finding/assets/taipei_correlation_exploratory_association/20-T5-children_ratio.png)
- [21 三項核心環境與完整C4；major因ties只有兩組，Other不拆分](../finding/assets/taipei_correlation_exploratory_association/21-C4-full-profiles.png)
- [22 40組分母加權描述：權重改變研究對象，不是Grouped模型](../finding/assets/taipei_correlation_exploratory_association/22-weighted40.png)
- [23 四核心單一比例之有限低分母診斷；主樣本不改](../finding/assets/taipei_correlation_exploratory_association/23-lowN.png)
- [24 六H完整探索證據：九scalar配對＋兩個完整T5問題](../finding/assets/taipei_correlation_exploratory_association/24-hypothesis-evidence.png)
- [25 代表點鄰域支持：1000m有23里無鄰居；核權重比鄰居數更有限](../finding/assets/taipei_correlation_exploratory_association/25-spatial-support.png)

### 61項技術驗收


| number | criterion | status | evidence | qualification |
| --- | --- | --- | --- | --- |
| 1 | Unit 6.1 最終學生核准正確登錄 | Pass | unit61_final_student_review.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 2 | Chapter 6 正式核准契約完成 | Pass | chapter6_association_protocol_approved_v1_0.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 3 | 原 Protocol 歷史版本保留 | Pass | protected_artifact_registry.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 4 | 契約於新實證分析前凍結 | Pass | approved_protocol_binding.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 5 | 171次模型上限正確核對 | Pass | chapter6_model_budget_approved.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 6 | NB2 正確暫緩 | Pass | chapter6_protocol_approval_amendment.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 7 | 前序研究成果保持 | Pass | protected_artifact_registry.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 8 | 原資料 SHA 核對 | Pass | unit62_independent_verification.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 9 | B2 定義核對 | Pass | measurement_limitations.json | 原定義／品質與限制完整揭露；B2／後期MRT／有限空間支持限制未解除。 |
| 10 | TL10 有效分母核對 | Pass | measurement_limitations.json | 原定義／品質與限制完整揭露；B2／後期MRT／有限空間支持限制未解除。 |
| 11 | 變數展示尺度完成 | Pass | chapter6_association_protocol_approved_v1_0.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 12 | 空間門檻鄰域支持度核對 | Pass | spatial_neighborhood_support.json | 原定義／品質與限制完整揭露；B2／後期MRT／有限空間支持限制未解除。 |
| 13 | 15項環境變數完整 | Pass | exploratory_variable_registry.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 14 | 12項主要探索 Outcomes 完整 | Pass | exploratory_variable_registry.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 15 | 180組相關配對完整保留 | Pass | primary_cross_dataset_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 16 | Pearson 計算正確 | Pass | unit62_independent_verification.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 17 | Spearman 計算正確 | Pass | unit62_independent_verification.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 18 | Ties 處理正確 | Pass | unit62_synthetic_diagnostic_tests.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 19 | Pairwise valid N 正確 | Pass | pairwise_valid_n_matrix.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 20 | Pearson Heatmap | Pass | 01-matrix-pearson.png | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 21 | Spearman Heatmap | Pass | 02-matrix-spearman.png | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 22 | 相關方法差異診斷 | Pass | pearson_spearman_diagnostics.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 23 | 九組核心散布圖 | Pass | core_scatterplot_registry.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 24 | 分位組描述 | Pass | quantile_group_descriptive_profiles.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 25 | 全市關聯分析 | Pass | primary_cross_dataset_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 26 | 行政區內關聯分析 | Pass | within_district_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 27 | 行政區間關聯分析 | Pass | between_district_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 28 | 共變異數分解 | Pass | within_between_covariance_decomposition.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 29 | 地理敏感度描述 | Pass | core_district_specific_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 30 | 105組環境配對 | Pass | environmental_variable_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 31 | REG-S2 VIF | Pass | vif_diagnostics.csv | X-only及資料設計資格；滿秩不保證非線性模型存在／收斂，高維人工測試仍待6.3授權。 |
| 32 | REG-S3 VIF | Pass | vif_diagnostics.csv | X-only及資料設計資格；滿秩不保證非線性模型存在／收斂，高維人工測試仍待6.3授權。 |
| 33 | 設計矩陣 rank | Pass | design_matrix_diagnostics.json | X-only及資料設計資格；滿秩不保證非線性模型存在／收斂，高維人工測試仍待6.3授權。 |
| 34 | Condition number | Pass | design_matrix_diagnostics.json | X-only及資料設計資格；滿秩不保證非線性模型存在／收斂，高維人工測試仍待6.3授權。 |
| 35 | 七個主要模型資格核對 | Pass | primary_model_sample_eligibility.csv | X-only及資料設計資格；滿秩不保證非線性模型存在／收斂，高維人工測試仍待6.3授權。 |
| 36 | 共同分母診斷 | Pass | shared_denominator_diagnostics.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 37 | 原始量與密度比較 | Pass | original_quantity_density_comparison.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 38 | 事故負擔數學依賴 | Pass | accident_burden_dependence.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 39 | T5 完整組成描述 | Pass | t5_complete_composition_profiles.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 40 | C4 完整組成描述 | Pass | c4_complete_composition_profiles.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 41 | 完整組成成分相關 | Pass | composition_component_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 42 | 低分母診斷 | Pass | low_denominator_diagnostics.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 43 | 分母加權相關 | Pass | denominator_weighted_correlations.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 44 | B2 測量限制 | Pass | B2_measurement_context.csv | 原定義／品質與限制完整揭露；B2／後期MRT／有限空間支持限制未解除。 |
| 45 | 交通設施時間限制 | Pass | measurement_limitations.json | 原定義／品質與限制完整揭露；B2／後期MRT／有限空間支持限制未解除。 |
| 46 | 年度及替代資料可用性 | Pass | annual_alternative_data_readiness.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 47 | 六組核心假說證據摘要 | Pass | core_hypothesis_exploratory_evidence.csv | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 48 | Track A／B 初步比較 | Pass | track_a_b_preliminary_comparison.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 49 | 探索性 Finding 候選 | Pass | exploratory_finding_candidates.json | 未編正式Finding號、未核准Finding08，支持與反證並列。 |
| 50 | 原核心假說未修改 | Pass | approved_protocol_binding.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 51 | 未新增或刪除實質研究變數 | Pass | protected_artifact_registry.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 52 | 正式 Notebook 完整執行 | Pass | notebook_execution_analysis.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 53 | 獨立數值驗證 | Pass | unit62_independent_verification.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 54 | 人工診斷測試 | Pass | unit62_synthetic_diagnostic_tests.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 55 | 負向授權測試 | Pass | unit62_negative_authorization_tests.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 56 | Checkpoint 及 Manifest | Pass | unit62_checkpoint.json | 最終checkpoint與manifest封存後再逐檔核對；本表為交付範圍驗收。 |
| 57 | 正式事故 Outcome 模型擬合為零 | Pass | X_projection_ledger.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 58 | 正式核心假說檢定為零 | Pass | unit62_final_delivery_audit.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 59 | Unit 6.3–6.5 未執行 | Pass | unit63_handoff.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 60 | Git 寫入為零 | Pass | git_final_state.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |
| 61 | Unit 6.3 人工審查交接 | Pass | unit63_handoff.json | 本單元探索／技術交付完成；非事故Outcome條件模型、正式H檢定、因果或教師／全組驗收。 |


既有Final S0–S3之Pooled／Annual另有[144筆Outcome資格表](../finding/assets/taipei_correlation_exploratory_association/alternative_data_eligibility.csv)：Pooled各規格12項均N456；Annual依Outcome零分母為455–456。只核對資料domain，未執行替代或年度關聯；歷史面積／固定面積與X之相容性仍須在18個替代模型執行前逐一確認，完整U57組成S1–S3未建立。

完整[delivery_manifest](../finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json)、[checkpoint](../finding/assets/taipei_correlation_exploratory_association/unit62_checkpoint.json)、[unit63_handoff](../finding/assets/taipei_correlation_exploratory_association/unit63_handoff.json)列全部逐檔bytes／SHA、資格與未授權事項。manifest自身及本報告／同內容資產報告排除避免循環。

**交付即STOP。學生審閱全180／105／45／40矩陣、九核心與地理／尺度反證、VIF、T5/C4及空間支持，再驗收本單元與決定是否另授權6.3高維人工測試／正式比例模型。** 不自行進入6.3、不核准Finding08、不執行Git寫入。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2 correlation and exploratory association analysis`。


正式manifest SHA-256：`4ee7cda79ee199b2759c5cbd07c1a1ff770c2f78ee0d3c3c4a80e2d820d83ad5`。核准Protocol SHA-256：`0590f9630e8216cdaf31c3bbb4ee991fb4a7d3dfe9177f92eac1f1df0ef30abf`。最新checkpoint=`14_final_handoff`，狀態completed_pending_student_review；下一步STOP。
