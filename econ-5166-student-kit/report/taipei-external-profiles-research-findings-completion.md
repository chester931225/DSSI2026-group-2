# Unit5.6 — External Profiles & Research Findings Completion Report

2026-12-01；繁體中文；Mode A。

**19項外部變數、全部76比較、三主群／兩對照完整研究卡與七里九角色整合完成，零模型擬合。** 人口／年齡／主要道路與負擔提供部分額外描述；全市有限規格方向多保持，仍不能忽略區內異質、重疊與分區方向未辨識。Findings05/06為附限制最終候選，未自行核准。Chapter5最終人工驗收Pending，Chapter6僅設計交接、未執行。

Gate54、Gate55依主批次授權順序完成與凍結後續行本單元。原主A-M03-K3、對照A-M04-K2指紋、labels／名稱、K、中心／Scaler／先驗／權重不變；GMM OptionC僅診斷。原B2及5.3/5.3A保持，敏感幾何、國家公園新變數與國土利用正式建置未啟動。

## 完整19項等里輪廓

| variable | evidence_role | unit | valid_city_N | city_mean | city_median | C0_N | C0_mean | C0_median | C1_N | C1_mean | C1_median | C2_N | C2_mean | C2_median | 0-1_SMD | 0-2_SMD | 1-2_SMD | quality_limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| population_density | core_environment | 人/km² | 456 | 27,309.15864 | 26,999.959963 | 161 | 23,657.778768 | 22,140.699203 | 132 | 24,041.331293 | 22,340.982051 | 163 | 33,562.075015 | 34,652.346422 | -0.024432 | -0.560635 | -0.515488 | 來源口徑／地理相依／分布重疊 |
| elderly_ratio | core_environment | % | 456 | 23.530417 | 23.707016 | 161 | 22.24784 | 22.404511 | 132 | 24.340901 | 24.649188 | 163 | 24.140913 | 24.447459 | -0.626796 | -0.574216 | 0.060741 | 來源口徑／地理相依／分布重疊 |
| children_ratio | core_environment | % | 456 | 11.824834 | 10.919641 | 161 | 12.644558 | 11.591061 | 132 | 11.861305 | 10.893284 | 163 | 10.985634 | 10.341451 | 0.201374 | 0.455816 | 0.241848 | 來源口徑／地理相依／分布重疊 |
| osm_road_density | core_environment | km/km² | 456 | 25.908186 | 27.226714 | 161 | 24.54505 | 25.095041 | 132 | 27.45737 | 29.433352 | 163 | 26.000042 | 27.586033 | -0.30077 | -0.14974 | 0.142876 | 來源口徑／地理相依／分布重疊 |
| osm_major_road_ratio | core_environment | % | 456 | 7.64798 | 0 | 161 | 6.147309 | 0 | 132 | 12.960354 | 10.739149 | 163 | 4.828193 | 0 | -0.617357 | 0.143903 | 0.799289 | 來源口徑／地理相依／分布重疊 |
| residential_observed_share | conditional_zoning | % | 456 | 30.690098 | 30.336355 | 161 | 31.172274 | 29.513747 | 132 | 26.989536 | 26.92691 | 163 | 33.210613 | 33.557192 | 0.214102 | -0.095444 | -0.2902 | B2方向未辨識 |
| commercial_observed_share | conditional_zoning | % | 456 | 10.062075 | 4.042134 | 161 | 7.108846 | 2.76869 | 132 | 10.397744 | 5.931629 | 163 | 12.707236 | 6.449451 | -0.279535 | -0.390445 | -0.14931 | B2方向未辨識 |
| industrial_observed_share | conditional_zoning | % | 456 | 1.18621 | 0 | 161 | 2.599302 | 0 | 132 | 0.73448 | 0 | 163 | 0.156275 | 0 | 0.272656 | 0.412913 | 0.185276 | B2方向未辨識 |
| educational_observed_share | conditional_zoning | % | 456 | 5.892595 | 0.210223 | 161 | 6.552584 | 1.516011 | 132 | 6.523794 | 1.005918 | 163 | 4.72955 | 0 | 0.002823 | 0.199529 | 0.189816 | B2方向未辨識 |
| park_green_observed_share | conditional_zoning | % | 456 | 5.324125 | 1.778044 | 161 | 8.175787 | 2.969046 | 132 | 4.222515 | 1.311849 | 163 | 3.399555 | 1.274263 | 0.365259 | 0.496467 | 0.101439 | B2方向未辨識 |
| observed_signal_location_density | conditional_facility | 位置/km² | 456 | 22.441216 | 19.606408 | 161 | 22.278288 | 20.477091 | 132 | 19.558647 | 17.744708 | 163 | 24.936496 | 22.640012 | 0.179946 | -0.148045 | -0.28964 | 來源口徑／地理相依／分布重疊 |
| crosswalk_area_ratio | conditional_facility | % | 456 | 0.633439 | 0.648409 | 161 | 0.61651 | 0.624323 | 132 | 0.604346 | 0.63632 | 163 | 0.673719 | 0.684409 | 0.030822 | -0.137766 | -0.164634 | 來源口徑／地理相依／分布重疊 |
| median_annotated_road_width | conditional_facility | m | 453 | 9.282748 | 8 | 161 | 9.188043 | 8 | 130 | 9.644115 | 8 | 162 | 9.086883 | 8 | -0.119744 | 0.035562 | 0.149348 | 來源口徑／地理相依／分布重疊 |
| mrt_entrance_buffer_500m_ratio | 2026_current_supplement | % | 456 | 50.928694 | 54.68085 | 161 | 50.429189 | 50.722587 | 132 | 58.180445 | 69.339911 | 163 | 45.549488 | 39.362223 | -0.197326 | 0.119144 | 0.302693 | MRT2026非事故前 |
| mrt_entrance_density | 2026_current_supplement | 入口/km² | 456 | 2.631295 | 0 | 161 | 2.226056 | 0 | 132 | 3.484047 | 0 | 163 | 2.340988 | 0 | -0.236624 | -0.022558 | 0.20478 | MRT2026非事故前 |
| observed_accident_count | observed_burden_same_accident_source | 件 | 456 | 96.95614 | 78 | 161 | 96.732919 | 77 | 132 | 128.431818 | 115 | 163 | 71.687117 | 64 | -0.36053 | 0.372104 | 0.830894 | C非暴露風險／A同來源 |
| injuries_observed_sum | observed_burden_same_accident_source | 人次 | 456 | 128.64693 | 104.5 | 161 | 126.813665 | 101 | 132 | 172.621212 | 154 | 163 | 94.846626 | 82 | -0.391072 | 0.361989 | 0.841319 | C非暴露風險／A同來源 |
| mean_injuries_per_accident | observed_burden_same_accident_source | 人次/有效事故 | 456 | 1.332397 | 1.322581 | 161 | 1.320319 | 1.313725 | 132 | 1.356489 | 1.339761 | 163 | 1.324817 | 1.317308 | -0.198841 | -0.043851 | 0.170505 | C非暴露風險／A同來源 |
| mean_annual_observed_accidents_per_fixed_km2 | observed_burden_same_accident_source | 件/年/km² | 456 | 210.467759 | 185.362304 | 161 | 169.136523 | 155.855341 | 132 | 259.268707 | 232.067306 | 163 | 211.772077 | 204.155174 | -0.607551 | -0.319725 | 0.293995 | C非暴露風險／A同來源 |

原Registry完整來源／年份／分母／NA語義另存。五核心B、十項條件或2026補充B、四C不可同等加總成證據分數；四C同事故來源且數學相依。M04完整19組比較保留在all_seventy_six_comparisons，不硬對齊三群、不按較大效果取代主模型。

## 研究卡及反證

### A-M03-K3 原0：側撞偏高、深夜偏低型

N=161；原事故八特徵raw等里平均／平滑／分母加權：

| feature | raw_mean | smoothed_mean | accident_denominator_weighted |
| --- | --- | --- | --- |
| morning_peak_ratio | 0.170946 | 0.166381 | 0.165147 |
| evening_peak_ratio | 0.160137 | 0.159542 | 0.165982 |
| late_night_ratio | 0.061604 | 0.067471 | 0.066778 |
| weekend_ratio | 0.197598 | 0.199609 | 0.195197 |
| intersection_ratio | 0.652888 | 0.648508 | 0.648057 |
| rear_end_ratio | 0.114259 | 0.124009 | 0.128686 |
| side_collision_ratio | 0.26274 | 0.247077 | 0.262255 |
| pedestrian_collision_ratio | 0.093434 | 0.089577 | 0.083456 |

原中心、全部SD/IQR、區構成、可靠性與分類旗標、19外部完整摘要、全對比／穩健性與C聚合量都在同一機器卡，不以Gaussian中心代替群均值。

### A-M03-K3 原1：追撞偏高、路口比例偏低型

N=132；原事故八特徵raw等里平均／平滑／分母加權：

| feature | raw_mean | smoothed_mean | accident_denominator_weighted |
| --- | --- | --- | --- |
| morning_peak_ratio | 0.141496 | 0.144022 | 0.146346 |
| evening_peak_ratio | 0.147396 | 0.149664 | 0.152716 |
| late_night_ratio | 0.10064 | 0.099959 | 0.102873 |
| weekend_ratio | 0.218111 | 0.219372 | 0.220138 |
| intersection_ratio | 0.539041 | 0.553355 | 0.549381 |
| rear_end_ratio | 0.189491 | 0.182023 | 0.192802 |
| side_collision_ratio | 0.148454 | 0.161806 | 0.162183 |
| pedestrian_collision_ratio | 0.068061 | 0.072951 | 0.068142 |

原中心、全部SD/IQR、區構成、可靠性與分類旗標、19外部完整摘要、全對比／穩健性與C聚合量都在同一機器卡，不以Gaussian中心代替群均值。

### A-M03-K3 原2：追撞偏低、週末偏高型

N=163；原事故八特徵raw等里平均／平滑／分母加權：

| feature | raw_mean | smoothed_mean | accident_denominator_weighted |
| --- | --- | --- | --- |
| morning_peak_ratio | 0.134646 | 0.137577 | 0.133077 |
| evening_peak_ratio | 0.122883 | 0.128885 | 0.127086 |
| late_night_ratio | 0.108336 | 0.105618 | 0.113821 |
| weekend_ratio | 0.259811 | 0.255001 | 0.252632 |
| intersection_ratio | 0.62879 | 0.627655 | 0.642013 |
| rear_end_ratio | 0.08459 | 0.103284 | 0.095189 |
| side_collision_ratio | 0.155598 | 0.168727 | 0.162729 |
| pedestrian_collision_ratio | 0.134872 | 0.121095 | 0.126862 |

原中心、全部SD/IQR、區構成、可靠性與分類旗標、19外部完整摘要、全對比／穩健性與C聚合量都在同一機器卡，不以Gaussian中心代替群均值。

### A-M04-K2 原0：低路口附近事故比例群

N=177；原事故八特徵raw等里平均／平滑／分母加權：

| feature | raw_mean | smoothed_mean | accident_denominator_weighted |
| --- | --- | --- | --- |
| morning_peak_ratio | 0.156018 | 0.155666 | 0.156688 |
| evening_peak_ratio | 0.141657 | 0.146473 | 0.15648 |
| late_night_ratio | 0.086982 | 0.088867 | 0.092127 |
| weekend_ratio | 0.227047 | 0.226729 | 0.218488 |
| intersection_ratio | 0.495608 | 0.519178 | 0.517565 |
| rear_end_ratio | 0.149233 | 0.15295 | 0.170958 |
| side_collision_ratio | 0.16306 | 0.174026 | 0.176014 |
| pedestrian_collision_ratio | 0.093027 | 0.090663 | 0.081205 |

原中心、全部SD/IQR、區構成、可靠性與分類旗標、19外部完整摘要、全對比／穩健性與C聚合量都在同一機器卡，不以Gaussian中心代替群均值。

### A-M04-K2 原1：高路口附近事故比例群

N=279；原事故八特徵raw等里平均／平滑／分母加權：

| feature | raw_mean | smoothed_mean | accident_denominator_weighted |
| --- | --- | --- | --- |
| morning_peak_ratio | 0.145276 | 0.145772 | 0.143919 |
| evening_peak_ratio | 0.144068 | 0.145249 | 0.146117 |
| late_night_ratio | 0.091275 | 0.091555 | 0.093761 |
| weekend_ratio | 0.224967 | 0.224116 | 0.221054 |
| intersection_ratio | 0.684726 | 0.673354 | 0.678461 |
| rear_end_ratio | 0.110331 | 0.120988 | 0.124065 |
| side_collision_ratio | 0.209312 | 0.207303 | 0.214106 |
| pedestrian_collision_ratio | 0.105897 | 0.099436 | 0.095078 |

原中心、全部SD/IQR、區構成、可靠性與分類旗標、19外部完整摘要、全對比／穩健性與C聚合量都在同一機器卡，不以Gaussian中心代替群均值。

群0高齡較低、幼年較高，卻非道路／號誌最密；群1major、典型里事故與受傷較高，註記路寬median仍8m；群2人口較密而2026MRT覆蓋反較低。三群不必形成整齊住宅／商業／交通型故事。M04高路口群人口、道路、號誌、行穿較高而major較低，這是不同分類目的，不是M03的替代或獨立重複樣本。

## 穩健性與測量限制

全76基準、34事前規格、118case、2,652行含262NA均在5.5凍結。全市可靠性／T5/T10／LODO／S1／R20／極端值多保持指定核心方向；原B2覆蓋篩選可改觀測差，不代表完成品質改善。區內每群N≥5另列共同支持數，零變異SMD未定義另列；並未把支持區與SMD可定義混稱。主要道路指定兩比較在7與8支持區同向；道路密度及面積密度負擔區內方向有分歧。沒有以規格通過比例當研究強度或聲稱控制混雜。

原分區Q=93.62254181186884 km²（里加總），面積加權覆蓋65.13777225684405%、等里75.59468842332506%；全部20原差界限含0。5.3A主計36里條件增益0.315028754802 km²是有限樣本結果，不能當全市增益上界。正式B2未改；C向量取得／逐片年／權利未解，不新增敏感幾何修復或國家公園share。界限非CI、非sharp joint bounds，不以中點補值。

GMM只引用既有diagK3等不確定性／方法診斷，posterior不等於分類正確率，無MAP／soft外部或選樣。原RouteB B-M04固定2024→2025與Pooled A-M03/A-M04不同；不把年度對照證據當M03時間驗證，原Ward／對齊限制仍保留。

## H5-1至H5-6

| hypothesis_id | original_research_question | original_expected_direction | support | counter_evidence | proposed_conclusion | robustness_source | follow_up |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H5-1 | 側撞與路口的相對差異是否伴隨道路網／設施差異？ | non-directional | 道路密度與號誌／行穿有部分差異；群0不是道路／號誌最高。 | 道路密度全市差較有限，0−2區內4同/4異、1−2為3同/5異；不能將側撞解釋為密路網。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-2 | 追撞偏高群是否有不同主要道路及可觀測路寬？ | non-directional | 群1major平均與中位較高，指定兩比較在7與8支持區皆同方向。 | 路寬三群中位皆8m，SMD小且來源僅已註記；不能推車速或容量。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-3 | 人車碰撞代理相對較高群是否有不同人口密度或行穿設施？ | non-directional | 群2戶籍密度較高；相對群1在8支持區同方向。 | 相對群0有2支持區反向，行穿差小；戶籍非行人暴露。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-4 | 週末偏高群是否有不同已識別分區組成？ | non-directional | 群2住宅／商業觀測平均較高，公園／工業觀測較低。 | 全部原20差界限含0，覆蓋率篩選可改觀測方向；原分區方向未辨識。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-5 | 三群觀測事故負擔是否不同？ | non-directional | 群1事故及受傷等里平均較高，四C完整比較與聚合分開。 | 每事故受傷差小；密度1−2區內4同/4異；A/C同來源，不是風險或獨立驗證。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |
| H5-6 | 三群戶籍人口年齡結構是否不同？ | non-directional | 群0高齡較低／幼年較高，全市有限規格多維持。 | 群1/2高齡基準SMD僅0.061；各區年齡方向不一致，非事故當事人年齡。 | 有條件描述，保留原非方向性；不接受／拒絕H0 | Unit5.5全家族＋區內/LODO | 學生審查；Chapter6連續多變量問題另設計授權 |

原文字、非方向性與形成時間保持：Chapter4之後／外部比較之前，不稱完整資料接觸前預註冊。不接受／拒絕H0，沒有p值／CI／因果。

## Findings與人工決策

| finding_id | title | status | approved_existing_scope | new_claims_approved | source |
| --- | --- | --- | --- | --- | --- |
| 1 | 臺北市行政里事故組成的空間異質性 | previously_approved_original_preserved | True | False | approved_findings_01_04_preserved.json |
| 2 | 路口導向事故分類具有可重複辨識的群組輪廓，但個別行政里的分類具有年度敏感性。 | approved_with_qualifications | True | False | approved_findings_01_04_preserved.json |
| 3 | 臺北市行政里的事故組成可建立具有一定方法穩健性的多面向描述性分類。 | approved_with_qualifications | True | False | approved_findings_01_04_preserved.json |
| 4 | 機率式事故分類揭露群組重疊，但分類結果仍具有方法依賴性。 | approved_with_qualifications | True | False | approved_findings_01_04_preserved.json |
| 5 | 事故描述群呈現部分人口與主要道路輪廓差異，但外部區隔受地理與測量限制 | qualified_final_candidate_pending_student | False | False | research_finding_05_final_candidate.json |
| 6 | 觀測事故負擔差異依總量、典型里與面積密度而異 | qualified_final_candidate_pending_student | False | False | research_finding_06_final_candidate.json |

01–04原核准文字與限制完整保留於approved_findings_01_04_preserved；01仍引用原Notebook及原Background，歷史Pending不覆寫。05最終候選含雙語標題／完整主張／全部60環境對比／家族及反證／海報短文／報告長文／recommended status。06保留獨立附限制候選：其負擔estimand不同於05環境背景，但A/C不是獨立驗證來源；含完整16負擔對比、聚合量與地理反證。兩者approved=False，學生可核准、修訂、合併或延後。

## 回應老師

> 分群的意義在於我們能夠從被分類的種類中明確認為各群間會有不同表現，但我從分群的結果似乎無法理解為何是這樣分群以及群間會有什麼差異。

**30秒版本：** 我們依八項事故比例與固定尺度，得到側撞／深夜、追撞／路口、週末等不同相對輪廓。外部可見群2戶籍人口較密、群0年齡結構較年輕、群1主要道路比例及每里觀測負擔較高。但群內重疊、區內異質與土地分區缺口仍大，所以這是指定期間的資訊壓縮與條件描述，不能稱自然都市類型或事故風險機制。

**約2分鐘版本：** 我們依八項事故比例與固定尺度，得到側撞／深夜、追撞／路口、週末等不同相對輪廓。外部可見群2戶籍人口較密、群0年齡結構較年輕、群1主要道路比例及每里觀測負擔較高。但群內重疊、區內異質與土地分區缺口仍大，所以這是指定期間的資訊壓縮與條件描述，不能稱自然都市類型或事故風險機制。

為何如此分類可由原中心、八特徵raw／平滑／事故分母加權輪廓、個別距離與margin逐里解釋；不是把外部變數放進模型後得到的群。五個核心環境變數和十項補充提供品質不同的背景，全部19變數57主＋19對照都列報。群1每里事故128.432件、受傷172.621人次及年化259.269件/km²較高，但平均每有效事故受傷差小；群總量與等里平均不同。有限全市敏感度多保持方向，區內人口、年齡、道路密度與密度負擔仍有反向。原B2所有20界限含0，5.3A不支持直接全市重建，GMM只補不確定性。這些證據能說明部分分類意義，無法證明自然群、獨立預測或因果；連續與多變量關聯需要另行設計Chapter6。

**正式段落：** 本研究以固定456里、2024–2025事故八項組成的既定K-means模型作描述性資訊壓縮，並在不更動模型或標籤下，比較十五項分層都市環境與四項觀測事故負擔。完整成對效果、分布及有限單因子敏感度顯示部分人口、主要道路與負擔輪廓差異，惟群內分布重疊、區內異質、原土地分區測量方向未辨識及來源時點不一致限制解讀。事故組成與負擔共享來源且指標相依，故結果不構成自然都市類型、因果機制或獨立預測驗證。

一頁海報內容候選已保存於teacher_question_response.json，並非已完成或核准海報。七里九角色原順序、A8 raw／分母、全部距離與margin、B15/C4實值及群平均差、品質／來源時點完整，不按外部結果重選。

## Chapter6設計交接與停止

五核心仍為population_density、elderly_ratio、children_ratio、osm_road_density、osm_major_road_ratio。十補充不因SMD較大升級核心。12個連續關聯／分母／空間／暴露／分區／推論契約問題、outcome及方法候選已保存；Pearson/Spearman/binomial/fractional/OLS/Poisson/NB/area-offset僅候選，未計相關矩陣／係數或擬合，面積offset不是交通暴露校正。design_approved／execution／fitting／inference全部False。

## 實際交付與驗證

乾淨DSSI kernel 37 code cells、16PNG、0error；5張新圖＋11張既有已驗證圖，以原path/SHA／數值來源／用途／layout未改完整追溯，圖下注明年度／GMM／B2限制，沒有不必要重畫。19矩陣、76比較、五卡、九角色、01–04原文及候選狀態經獨立整合核對；25技術閘門通過。個別人工工作與教授／全組驗收待確認，三共同作者詹明翰／謝子詮／曾翊涵保持；Codex協助統計／程式／圖／驗證。未安裝套件、改環境、產生HTML或Git寫入。

| criterion | condition | status | evidence |
| --- | --- | --- | --- |
| G56-01 | Unit 5.4、5.5 固定成果一致 | Pass | 54/55已凍結與protected hashes一致 |
| G56-02 | 三群完整事故組成輪廓 | Pass | 五卡原A8 raw/smooth/weighted中心及可靠性原樣保持 |
| G56-03 | 十五項都市環境輪廓 | Pass | 19矩陣含15B來源／單位／mean/median/N及三SMD |
| G56-04 | 四項事故負擔輪廓 | Pass | C4及五群聚合量與來源／分母限制 |
| G56-05 | 全部76組比較整合 | Pass | 完整57主＋19對照，原方向不變 |
| G56-06 | 核心及補充證據區分 | Pass | 五證據層、B5核心／B10補充／C同源分開 |
| G56-07 | 穩健性證據整合 | Pass | 34規格家族＋LODO/within反證整合 |
| G56-08 | 原土地分區限制保留 | Pass | 原20B2差界限含0；未知不補 |
| G56-09 | Unit 5.3A 決策保持 | Pass | 5.3A原B2保留，36pilot非全市上界，B/C未採用 |
| G56-10 | GMM Option C 保持 | Pass | GMM OptionC無外部／選樣／新fit |
| G56-11 | 年度模型限制保持 | Pass | Pooled M03無同模型年度驗證；B-M04只原RouteB |
| G56-12 | H5-1至H5-6完整 | Pass | 六原非方向性假說支持／反對／缺口 |
| G56-13 | Finding 01–04保持 | Pass | approved registry及01原Background逐字保持 |
| G56-14 | Finding 05最終候選或合理處置 | Pass | 05雙語／完整60環境比較／反證／approvedFalse |
| G56-15 | Finding 06最終候選或合理處置 | Pass | 06獨立負擔estimand附限制候選，完整16比較 |
| G56-16 | 所有候選尚未正式核准 | Pass | 候選05/06與Chapter5final student approval False |
| G56-17 | 教師研究問題完整回應 | Pass | 原教師quote及五層、30秒／2分鐘／正式／海報候選 |
| G56-18 | 代表性行政里完整 | Pass | 七原里九角色A8／距離margin／19值／群差 |
| G56-19 | 反對證據及研究限制完整 | Pass | 十主要限制及所有卡反證同列 |
| G56-20 | Chapter 6交接完整 | Pass | 12問題、五核心與方法候選，所有核准False |
| G56-21 | Chapter 6未執行 | Pass | 無相關／迴歸係數／擬合／推論 |
| G56-22 | Notebook乾淨執行 | Pass | 乾淨DSSI kernel16PNG/0error receipt |
| G56-23 | 獨立驗證完成 | Pass | 19/76/5cards/9roles獨立核對 |
| G56-24 | 前序成果保持不變 | Pass | protected registry逐檔保護 |
| G56-25 | 模型擬合次數為零 | Pass | fit guard及model_fit_calls0 |

[正式Notebook](../finding/taipei_external_profiles_research_findings.ipynb)；[完整manifest](../finding/assets/taipei_external_profiles_research_findings/delivery_manifest.json)，SHA `9cf02d1ec8b159ce5510caafa305a6da29e720492c7c80f35bb6f29ee846f1e1`。原固定ZIP、來源授權與ModeA依賴保持；FullModeB／跨機器未驗證。Git main/HEAD/cache維持c0a59f45f34db5063d17086596824d15761fbcee，stage空，無即時遠端推送證據。

本單元停止於Final Review Package，Chapter5最終人工驗收與Findings05/06未自動核准，不開始Chapter6–9。
