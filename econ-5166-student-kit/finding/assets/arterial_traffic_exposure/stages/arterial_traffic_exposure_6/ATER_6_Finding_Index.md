# ATER-6 — Finding導覽

完整方法與限制先讀[整合報告](ATER_6_Integrated_Research_Report.md)。所有空間Finding均條件式，可靠道路歸屬未授予。

## F01 — 道路環境與事故負擔的條件關聯

原C7B-Y1-JF：RD+5 CMR1.299476，MR+10pp1.080283，JF+1 1.030091；不同負擔尺度另列原Y2–Y4

資格：CONDITIONAL_ASSOCIATION。限制：未測活動／固定環境／面積自由係數；原Orange，SE/CI/p維持NA

表：`original_burden_effects.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F02 — 事故位置、時段與尺度異質性

JF路口CMR1.042389、非路口1.009717；RD各T5點估計約28.29/29.03/35.13/29.78/29.51%；時段長度不同，絕對與相對量不同

資格：CONDITIONAL_ASSOCIATION。限制：點估計不是顯著差異；完整40時位方向不是40個獨立研究

表：`original_location_effects.csv; original_temporal_effects.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F03 — 宏觀模型的個案解釋界限

名山/天和112/19、mu75.317/71.004且路口比例68.75%/68.42%接近；新安/翠山29/6、MR11.91%/0%保留Mixed Evidence

資格：MIXED_EVIDENCE。限制：四里不屬114、Q1=False；新七里不能解釋其缺失交通活動

表：`original_shilin_case_preservation_registry.csv; original_shilin_evidence_qualification.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F04 — 為何只用有限端點代理

最終114里、22路104有向配對、62.647km；不是全年全里交通量。端點平均只為一般層直進原生事件

資格：CONTEXT_ONLY。限制：非全市代表，Q5/Q6與不同來源不保證統計獨立；EI022/EI064D及NA保持

表：`traffic_data_research_history.csv; original_case_selection_thresholds.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F05 — 相似環境下的78件事故差距在哪

全里75/153、差78。10m條件式調查路口差−1、非端點差0、其他候選+24、歧義+54；20/30m歧義+72/+77

資格：SENSITIVITY_DEPENDENT。限制：共享承德代理不代表全里同流量；無可靠具名道路差距或道路殘差分解

表：`../arterial_traffic_exposure_5/case_A_accident_gap_decomposition.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F06 — 不同局部活動與事故背景是否相應

恆安/行仁MC-PM9721/6037，小型AM1534.5/987.5、PM2018/1413.5；2025全里同鐘點AM4/15、PM11/5。AM背景方向相反

資格：COUNTER_PATTERN。限制：W14非同步；道路候選稀少且敏感，不能證明同向同車種交通效果；非統計顯著反證

表：`../arterial_traffic_exposure_5/case_B_traffic_activity_comparison.csv; ../arterial_traffic_exposure_5/case_B_compatible_accident_background.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F07 — 共享代理下的環境與事故差異

MR0/0.308827、JF9.539829/6.813713。全里40/102；僅2024同日情境18/47，排序維持

資格：MIXED_EVIDENCE。限制：共享來源不等於暴露控制；2025相隔76日；年度構成改變不是日期落差獨立效果

表：`../arterial_traffic_exposure_5/case_environment_actual_differences.csv; ../arterial_traffic_exposure_5/case_C1_same_day_sensitivity.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F08 — 全里近擬合能提供何種參考

龍門172，mu172.071032，OFR0.999587。24 MAIN／16 STRICT；MAIN物理線702.259m、STRICT513.837m

資格：OBSERVED_DESCRIPTIVE。限制：非控制組／低風險／樣本外成功；未證道路／車種／時間機制

表：`../arterial_traffic_exposure_5/case_D_reference_analysis.csv; ../arterial_traffic_exposure_5/case_D_actual_traffic_scopes.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F09 — 宏觀與微觀是否互補

宏觀原點估計可描述條件平均；原四里呈現模型落差，新七里提供局部來源與反向背景。原模型沒有道路層條件平均，微觀不能驗證其道路因果機制

資格：ILLUSTRATIVE_COMPATIBILITY。限制：地理支持域與來源相依、微觀方向／空間未知，不能說流量已解釋殘差

表：`cross_case_research_question_matrix.csv; macro_micro_evidence_comparison.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。

## F10 — 哪些資料與政策需求可由結果支持

755事件皆有工作座標但datum/精度未認證；10/20/30選定道路／路口排他候選33/10/1、歧義610/713/738；無已認證可靠歸屬資格

資格：UNRESOLVED。限制：主距離未解；749第一當事人可判、6未知；全部涉及未完整、755方向未知；優先改善定位與連結metadata

表：`../arterial_traffic_exposure_4/spatial_sensitivity_city_case_totals.csv; final_research_limitation_registry.csv`；圖見[22圖索引](final_figure_registry.csv)，來源與SHA見pins；[Review Notebook](ATER6_Review.ipynb)。
