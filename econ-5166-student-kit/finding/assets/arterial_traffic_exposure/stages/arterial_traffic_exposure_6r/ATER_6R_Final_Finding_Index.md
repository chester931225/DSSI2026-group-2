# ATER-6R現行Finding索引

原Finding不覆寫；每項獨立空間／車種／時間／方向／SCI資格見registry。
## F01 — 原道路環境與事故負擔條件關聯

原C7B-Y1-JF RD+5 CMR1.299476、MR+10pp1.080283、JF+1 1.030091；各人口及Y1-Y4另表完整保留

資格：CONDITIONAL_ASSOCIATION。表：original_burden_effects.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F02 — 原位置、時間及不同目標異質性

原JF路口／非路口CMR1.042389／1.009717；T5窗長不同；MR不同fractional目標−1.576948／+.088551／−.031225pp不混

資格：CONDITIONAL_ASSOCIATION。表：original_location_effects.csv; original_temporal_effects.csv; macro_target_scale_clarification.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F03 — 士林四里模型解釋界限

名山／天和112／19而mu75.317／71.004；新安／翠山29／6，保留Mixed Evidence，皆不屬114且Q1=False

資格：MIXED_EVIDENCE。表：original_shilin_case_preservation_registry.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F04 — 局部交通資料可行性

114候選、22道路、104有向配對、62.647km，只是指定日原生端點代理，不是全年暴露

資格：CONTEXT_ONLY。表：../arterial_traffic_exposure_6/traffic_data_research_history.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F05 — A事故差額的空間、時間及車種

78差額：三半徑附近−7／+2／+5、非附近+85／+76／+73；非附近T2差42／36／33最多；NEITHER不是已確認其他道路

資格：OBSERVED_DESCRIPTIVE。表：../arterial_traffic_exposure_5r/case_A_revised_gap_decomposition.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F06 — B代理與相應局部背景

MC-PM原代理9721／6037，附近第一當事人機車5／2跨半徑一致；N8／3，SCI三距離皆恆安較低；小型車稀疏及全里AM反向保持

資格：ILLUSTRATIVE_COMPATIBILITY。表：../arterial_traffic_exposure_5r/case_B_observation_specific_traffic_accident_background.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F07 — C1件數、占比及年度異質性

兩年附近7／15、8／16、10／16，龍泉占比反較高但兩年SCI古莊較高；30m年度占比反轉，2025端點76天

資格：MIXED_EVIDENCE。表：../arterial_traffic_exposure_5r/case_C1_year_and_date_sensitivity.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F08 — D逐觀測範圍參考

Y172 mu172.071032；MAIN附近41／50／56、STRICT35／45／51；同年同窗98不同列涉及15事故18觀測，不是控制組

資格：OBSERVED_DESCRIPTIVE。表：../arterial_traffic_exposure_5r/case_D_observation_specific_analysis.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F09 — 不同尺度下互補證據

宏觀為核心條件關聯，原四里呈模型界限，新七里提供局部接近性／尺度／反向背景，沒有驗證道路因果機制或解釋殘差

資格：ILLUSTRATIVE_COMPATIBILITY。表：final_macro_micro_evidence_matrix.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。

## F10 — 接近性與資料品質限制

原唯一候選33／10／1及歧義610／713／738保持；接近聯集163／208／232是不同問題，可靠道路及行向資格不提高；SCI非暴露事故率

資格：UNRESOLVED。表：final_seven_proximity_comparison.csv；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。
