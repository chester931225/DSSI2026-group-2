# Unit 5.7 — Clustering Design Reassessment & Alternative Typologies Completion Report

2026-12-01；繁體中文；Mode A；新模型只作U57候選。完成本單元即STOP，等待人工研究架構決策。

## A. Executive Summary

**建議供共同採決：Option F，降低分群的主要研究地位，保留完整事故曲線、碰撞組成與分群作次要描述工具。目前正式狀態仍為A：原M03/M04及名稱完整不變。**

1. 原八特徵可以合理壓縮多面向事故邊際，但沒有共同單一行為構念。概念跨面向不是統計錯誤；名稱若被解讀為統一事故機制便超出證據。
2. 原群0確有側撞較高、深夜較低的平均輪廓；里層級Pearson−0.210。事故層級P(側撞且深夜)=1.7475%，邊際乘積參考1.7523%，不支持只靠名稱建立強共同機制；條件與邊際必須分開。
3. C4互斥碰撞組成與T5粗時間輪廓較易說明。C4的Other仍異質，時間不能推為通勤；沒有教授／讀者理解實驗。
4. 較簡單名稱伴隨資訊損失。T5 K3相對M03共同碰撞資訊損失約24.93pp、路口14.63pp；所有同K候選未提高共同A8總保留。TC20新增joint殘差保留，但量有限。
5. K2子樣本ARI較高，事件擾動、年度與平滑敏感度則弱。全部候選2024→2025固定模型ARI約0.014–0.160，alpha0/10 ARI約0.019–0.536，不能宣稱可靠自然類型。
6. E分開視角可提供互補描述，但時間／碰撞標籤同K ARI近0、兩套標籤增加成本，也未解決年度問題；不因學生原先偏好就強制推薦E。
7. 下一步先審查F與原研究定位、資訊損失及重做成本，再決定後續。沒有正式替換主模型、核准Findings05/06、改題目或執行Chapter6。

固定456里；原S0 44,212筆、共同碰撞／聯合有效44,197筆。四家族×K2/3/4全12主要候選保留；396實際fit／7,920初始化，原模型／Scaler／先驗重擬0。短名單先凍結各K2，再讀五核心B＋四C；新36組及原參考36組完整描述，不依外部效果選模。

## B. Existing Clustering Audit

原M03 A8前四欄為時段／週末，路口一欄，追撞／側撞／人車代理三欄。三碰撞互斥但不是完整類別；週末可與時段／碰撞同時成立，各欄有效分母可能不同。原StandardScaler與特徵／區塊權重保持。本次使用保存矩陣逐位核對原fingerprint，沒有重擬合。

原始及既有平滑八欄各保存Pearson、Spearman及pairwise有效N；描述性相關僅限A8。共同分母／閉合、有限N、平滑與來源都影響相關，不以低相關否定多面向研究，也不以相關證明機制。

| Model | Block | TSS | BSS | Share_of_total_BSS_percent |
| --- | --- | --- | --- | --- |
| A-M03-K3 | Time | 1824 | 248.217375 | 30.03324 |
| A-M03-K3 | Location | 456 | 74.468252 | 9.01034 |
| A-M03-K3 | Collision | 1368 | 503.789893 | 60.95642 |
| A-M04-K2 | Time | 1216 | 3.958244 | 0.493577 |
| A-M04-K2 | Location | 1216 | 722.552067 | 90.099281 |
| A-M04-K2 | Collision | 1216 | 75.440667 | 9.407142 |

M03實際BSS約時間30.03%、地點9.01%、碰撞60.96%；M04約0.49%、90.10%、9.41%。這是觀察到的區隔貢獻，不等於指定距離權重或「只用路口」建模。

### 表3：原群名稱與共同分布稽核

| 原群 | 原名稱 | 側撞mean% | 深夜mean% | 側撞高且深夜低里占比% | Joint_N | P(side|late)% | P(late|side)% | 可支持 | 不可支持 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 側撞偏高、深夜偏低型 | 26.27402 | 6.160376 | 67.080745 | 15565 | 26.153846 | 6.6634 | 多面向邊際與實際條件輪廓分層描述 | 自然群／統一行為或因果機制 |
| 1 | 追撞偏高、路口比例偏低型 | 14.845413 | 10.063957 | 7.575758 | 16950 | 16.351119 | 10.367406 | 多面向邊際與實際條件輪廓分層描述 | 自然群／統一行為或因果機制 |
| 2 | 追撞偏低、週末偏高型 | 15.559813 | 10.833625 | 9.815951 | 11682 | 15.714286 | 10.994214 | 多面向邊際與實際條件輪廓分層描述 | 自然群／統一行為或因果機制 |

## C. Accident-level Joint Distribution

已保存的標準化45,130筆與原S0配對以record_id＋source_year一對一核對，44,212筆符合既有S0；2024=21,920、2025=22,292。原source-row/hash與第一當事人識別契約不等於官方唯一事故ID，未新增相同日期地址去重。原R20 True10與Unknown418都沿原政策納入；不重新GIS。

時間有效44,212、碰撞／路口／time-collision／三維共同有效各44,197。缺失或未知碰撞15筆不放Other。C4追撞13、側撞16、人車代理1–9、其餘已知有效；Other原碼實際組成保存在availability，未猜未知類別。

T5五互斥時段為06–09／09–17／17–19／19–22／22–06，長度3／8／2／3／8小時；主分析為占整日事故比例，另保存每時段占比／長度供不同目標參考。晨間06–09不覆寫原A1早尖峰07–09。T24保留全部0–23；平日／週末條件曲線只診斷，未擬48維模型。

Pooled完整731日、平日523／週末208日。另正式保存1368里期的觀測事故日期數、週末占比、平日及週末事故／日曆日。條件時間曲線分母是該條件事故數；三者不是同一量，也不是交通暴露或完整捕捉率。

TC20真實同筆事故joint；以共同分母求邊際、P(C|T)、P(T|C)。原城市／M03三群／M04兩群另有TL10、CL8、TCL40完整表。pooled事故加權與等里有效條件平均、各自有效里N分開，零條件分母留NA。獨立參考p_t p_c與signed residual及TV只描述有限樣本偏離，沒有獨立性檢定。

## D. Alternative Model Results

Phase1先凍結概念／家族／範圍；核對事件、分母及稀疏後Phase2凍結396個確切fit規格，才首次fit。這是本單元事前契約，並非整個研究資料接觸前預註冊。全部K2/3/4與alpha0替代保留，沒有為效果重搜K或演算法。

主模型每家族採訓練里等權mean composition作pi，alpha10、sqrt組成，歐氏距離為Hellinger的固定倍數。KMeans++／n_init20／max_iter300／tol1e-4／lloyd；主seed42。無新Scaler/PCA/DTW或事故數權重；K1直接解析平均無fit。

### 表1：全部主要候選及歷史模型

| Model | Features | K | N | Native_Silhouette | Native_BSS_TSS | Subsample_ARI_median | Annual_ARI | Main_limitation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-M04-K2 | 原A8（原各自前處理） | 2 | 456 | 0.199143 | 0.219833 | NA | NA | 本次不重擬合；無同契約新年度ARI，歷史B-M04不可移植 |
| A-M03-K3 | 原A8（原各自前處理） | 3 | 456 | 0.124116 | 0.226556 | NA | NA | 本次不重擬合；無同契約新年度ARI，歷史B-M04不可移植 |
| U57-T5-K2 | T5 | 2 | 456 | 0.205169 | 0.212421 | 0.929515 | 0.043342 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-T5-K3 | T5 | 3 | 456 | 0.190193 | 0.333377 | 0.742702 | 0.022904 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-T5-K4 | T5 | 4 | 456 | 0.187886 | 0.411218 | 0.766157 | 0.014318 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-T24-K2 | T24 | 2 | 456 | 0.054044 | 0.055882 | 0.786832 | 0.039669 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-T24-K3 | T24 | 3 | 456 | 0.045681 | 0.089149 | 0.352541 | 0.024683 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-T24-K4 | T24 | 4 | 456 | 0.036387 | 0.114358 | 0.311064 | 0.019179 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-C4-K2 | C4 | 2 | 456 | 0.254244 | 0.277459 | 0.898056 | 0.123283 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-C4-K3 | C4 | 3 | 456 | 0.257745 | 0.443548 | 0.914892 | 0.155666 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-C4-K4 | C4 | 4 | 456 | 0.235833 | 0.528812 | 0.441772 | 0.087409 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-TC20-K2 | TC20 | 2 | 456 | 0.085189 | 0.091681 | 0.856763 | 0.159816 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-TC20-K3 | TC20 | 3 | 456 | 0.071014 | 0.146549 | 0.831407 | 0.144054 | 原生空間不同；年度弱、平滑敏感及群內重疊 |
| U57-TC20-K4 | TC20 | 4 | 456 | 0.058315 | 0.177066 | 0.527245 | 0.10665 | 原生空間不同；年度弱、平滑敏感及群內重疊 |

原生Sil／BSS不可跨不同特徵尺度直接排名。歷史模型沒有本次相容subsample或年度ARI，保留NA；不得用原B-M04年度結果代替M03。

### 表2：四家族Pooled資料品質

| family | dimensions | eligible_villages | total_valid_accidents | median_denominator | zero_cell_share | N_lt_dimensions | N_lt10 | N_lt20 | limitation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T5 | 5 | 456 | 44212 | 78 | 0.022807 | 3 | 6 | 22 | empirical zeros may reflect finite records; conditional curves can have zero denominator |
| T24 | 24 | 456 | 44212 | 78 | 0.227979 | 35 | 6 | 22 | empirical zeros may reflect finite records; conditional curves can have zero denominator |
| C4 | 4 | 456 | 44197 | 78 | 0.02193 | 1 | 6 | 22 | empirical zeros may reflect finite records; conditional curves can have zero denominator |
| TC20 | 20 | 456 | 44197 | 78 | 0.220504 | 22 | 6 | 22 | empirical zeros may reflect finite records; conditional curves can have zero denominator |

### 表4：T5完整群組原始平均輪廓（%）

| Model | Cluster | N | Morning | Daytime | Evening peak | Evening | Late night | Candidate_name |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U57-T5-K2 | 0 | 175 | 12.8892 | 44.880176 | 14.721981 | 14.447259 | 13.061384 | 深夜22–06相對偏高組（候選原群0） |
| U57-T5-K2 | 1 | 281 | 19.167556 | 49.038634 | 14.058677 | 11.32801 | 6.407123 | 晨間06–09相對偏高組（候選原群1） |
| U57-T5-K3 | 0 | 115 | 10.53314 | 47.431735 | 13.892212 | 14.179545 | 13.963368 | 深夜22–06相對偏高組（候選原群0） |
| U57-T5-K3 | 1 | 180 | 20.133123 | 41.194988 | 16.394736 | 13.546472 | 8.730681 | 晨間06–09相對偏高組（候選原群1） |
| U57-T5-K3 | 2 | 161 | 17.43118 | 54.435648 | 12.28682 | 10.201421 | 5.644931 | 日間09–17相對偏高組（候選原群2） |
| U57-T5-K4 | 0 | 98 | 10.060703 | 48.009759 | 13.607152 | 13.870972 | 14.451413 | 深夜22–06相對偏高組（候選原群0） |
| U57-T5-K4 | 1 | 100 | 22.843644 | 47.711675 | 9.484838 | 10.695237 | 9.264606 | 晨間06–09相對偏高組（候選原群1） |
| U57-T5-K4 | 2 | 136 | 17.9739 | 40.673578 | 18.271099 | 14.591765 | 8.489658 | 晚峰17–19相對偏高組（候選原群2） |
| U57-T5-K4 | 3 | 122 | 15.794505 | 54.312757 | 14.42607 | 10.640019 | 4.826649 | 日間09–17相對偏高組（候選原群3） |

T24全K逐小時與平日／週末曲線見[完整hourly CSV](../finding/assets/taipei_clustering_design_reassessment/candidate_full_hourly_profiles.csv)及圖9。全部群內456里實際曲線、mean／median／SD／IQR、平滑mean與事故加權組成在profiles／研究卡，沒有只用最高一小時作完整分類解釋。

### 表5：C4完整碰撞組成（%）

| Model | Cluster | N | Rear-end | Side | Pedestrian proxy | Other valid | Candidate_name |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U57-C4-K2 | 0 | 238 | 8.657373 | 15.109683 | 11.705136 | 64.527808 | 其他有效相對偏高組（候選原群0） |
| U57-C4-K2 | 1 | 218 | 16.785319 | 23.531452 | 8.326992 | 51.356237 | 側撞相對偏高組（候選原群1） |
| U57-C4-K3 | 0 | 151 | 19.408018 | 18.580799 | 6.351788 | 55.659395 | 追撞相對偏高組（候選原群0） |
| U57-C4-K3 | 1 | 174 | 8.663255 | 13.016659 | 11.568983 | 66.751103 | 其他有效相對偏高組（候選原群1） |
| U57-C4-K3 | 2 | 131 | 9.783491 | 27.903525 | 12.434989 | 49.877995 | 側撞相對偏高組（候選原群2） |
| U57-C4-K4 | 0 | 123 | 7.627822 | 11.705836 | 12.452746 | 68.213596 | 其他有效相對偏高組（候選原群0） |
| U57-C4-K4 | 1 | 121 | 8.481876 | 25.318529 | 13.58328 | 52.616315 | 側撞相對偏高組（候選原群1） |
| U57-C4-K4 | 2 | 82 | 17.079115 | 28.294115 | 6.324616 | 48.302154 | 側撞相對偏高組（候選原群2） |
| U57-C4-K4 | 3 | 130 | 18.112598 | 14.634492 | 6.978642 | 60.274267 | 追撞相對偏高組（候選原群3） |

名稱對全市同尺度等里raw mean的相對高低命名，只屬候選；Other異質、群內重疊及非每里符合保留。

### 表6：TC20各群共同格與邊際

| Model | Cluster | N | Main_joint_cells | Time_marginal_percent | Collision_marginal_percent | Conditional_evidence | Candidate_name |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U57-TC20-K2 | 0 | 233 | {'09-17×Other valid': np.float64(33.202321639346636), '06-09×Other valid': np.float64(10.34929109985147), '17-19×Other valid': np.float64(7.692150881745572)} | [15.60991239 49.65194    13.14185521 12.34036246  9.25592995] | [ 8.80594817 14.90136338 11.54197377 64.75071468] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 日間09–17相對偏高組／其他有效相對偏高（候選原群0） |
| U57-TC20-K2 | 1 | 223 | {'09-17×Other valid': np.float64(23.384122100695894), '09-17×Side collision': np.float64(11.28593708307283), '06-09×Other valid': np.float64(9.009970599340342)} | [17.96164923 45.12582756 15.54450868 12.71284404  8.65517048] | [16.44784026 23.56028507  8.57321388 51.4186608 ] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 晚峰17–19相對偏高組／側撞相對偏高（候選原群1） |
| U57-TC20-K3 | 0 | 169 | {'09-17×Other valid': np.float64(27.15224903084461), '06-09×Other valid': np.float64(9.069896136683413), '17-19×Other valid': np.float64(8.729317963383261)} | [15.13904986 45.36108862 14.75569834 13.83398135 10.91018184] | [17.3089349  15.59827557  7.94052587 59.15226366] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 深夜22–06相對偏高組／追撞相對偏高（候選原群0） |
| U57-TC20-K3 | 1 | 129 | {'09-17×Other valid': np.float64(22.39901734386711), '09-17×Side collision': np.float64(13.687582373114443), '06-09×Other valid': np.float64(9.09246604677853)} | [19.30434008 46.05418538 15.66027417 11.98134359  6.99985679] | [13.55825383 28.66524542  9.52522801 48.25127274] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 晨間06–09相對偏高組／側撞相對偏高（候選原群1） |
| U57-TC20-K3 | 2 | 158 | {'09-17×Other valid': np.float64(34.63668890412249), '06-09×Other valid': np.float64(10.853593055597226), '09-17×Side collision': np.float64(7.894933394028232)} | [16.41644348 50.79080807 12.75056528 11.56159812  8.48058505] | [ 6.61664278 15.13946839 12.85065379 65.39323504] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 日間09–17相對偏高組／其他有效相對偏高（候選原群2） |
| U57-TC20-K4 | 0 | 100 | {'09-17×Other valid': np.float64(22.18615285910089), '09-17×Side collision': np.float64(13.789998236303488), '06-09×Other valid': np.float64(9.02333542072838)} | [19.15497758 45.14743069 16.79411185 11.70250233  7.20097754] | [14.84390789 29.02134829  7.61460023 48.52014359] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 晚峰17–19相對偏高組／側撞相對偏高（候選原群0） |
| U57-TC20-K4 | 1 | 117 | {'09-17×Other valid': np.float64(27.907410982442975), '09-17×Side collision': np.float64(11.674382211689123), '06-09×Other valid': np.float64(10.421820741504336)} | [17.85596904 49.42139248 12.85032087 12.5572214   7.31509621] | [ 7.48978055 21.53021462 15.23062706 55.74937777] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 日間09–17相對偏高組／人車代理相對偏高（候選原群1） |
| U57-TC20-K4 | 2 | 111 | {'09-17×Other valid': np.float64(37.67924204628837), '06-09×Other valid': np.float64(10.396572054608605), '17-19×Other valid': np.float64(8.384324669419133)} | [14.96798376 50.88140061 13.15803643 11.57246907  9.42011012] | [ 8.84991813 11.23338306  9.64800014 70.26869867] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 日間09–17相對偏高組／其他有效相對偏高（候選原群2） |
| U57-TC20-K4 | 3 | 128 | {'09-17×Other valid': np.float64(25.661108847101744), '06-09×Other valid': np.float64(8.944548461155382), '17-19×Other valid': np.float64(8.588423605364017)} | [15.44113306 44.43031335 14.72685101 13.95530836 11.44639423] | [18.56733028 16.07723263  7.70886859 57.64656849] | 完整5×4 P(C／T)/P(T／C)見機器卡；非乘積推估 | 深夜22–06相對偏高組／追撞相對偏高（候選原群3） |

上表列最大三格只供定位，完整20格／P(C|T)／P(T|C)與群內曲線均保存；不以三格替代完整輪廓。每群最近中心代表里與最小距離margin邊界里按ID平手規則保存，未用外部效果挑案例。

## E. Cross-view Classification

### 表7：時間×碰撞同K比較

| model_a | model_b | N | ARI | NMI | H_column_given_row_nats | H_row_given_column_nats | sparse_cells_lt5 | min_cell_N | zero_cells |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U57-T24-K2 | U57-C4-K2 | 456 | -0.000962 | 0.001158 | 0.691386 | 0.686798 | 0 | 93 | 0 |
| U57-T24-K3 | U57-C4-K3 | 456 | 0.003888 | 0.009874 | 1.081233 | 1.064564 | 0 | 27 | 0 |
| U57-T24-K4 | U57-C4-K4 | 456 | 0.002162 | 0.013245 | 1.353685 | 1.344173 | 0 | 9 | 0 |
| U57-T5-K2 | U57-C4-K2 | 456 | 0.001074 | 0.00353 | 0.689788 | 0.663483 | 0 | 76 | 0 |
| U57-T5-K3 | U57-C4-K3 | 456 | 0.014018 | 0.021152 | 1.068941 | 1.05892 | 0 | 20 | 0 |
| U57-T5-K4 | U57-C4-K4 | 456 | 0.01789 | 0.031047 | 1.329124 | 1.334089 | 0 | 9 | 0 |

各表N456，完整交叉counts／row及column shares／conditional entropy／小於5格與0格另存cross_view_matrices。原M03/M04各對全部12候選之24組比較也完整保留。時間×碰撞ARI接近0表示標籤對應弱，可有互補資訊，不能自動斷言E優越或無價值。Separate-view不是新單一分群，沒有虛構總Sil、加總SMD或把交叉細分較多當資訊優勢。

## F. Information Retention and Trade-offs

共同456里／相同ID與尺度：E1原凍結M03標準化平滑A8；E2 sqrt rawT5；E3 sqrt rawC4；E4 sqrt rawTC20；E5原路口fraction；E6 raw joint減同共同分母邊際乘積。另三個alpha10共同尺度補充獨立標記，不混成主結論。所有模型以群經驗平均計TSS=WSS+BSS；TSS0為NA，不是互資訊、因果R²或全部資訊。

### 表8：共同資訊保留矩陣（fraction）

| model_id | K | A8 | Time | Collision | Location | Joint | Joint_residual |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-M03-K3 | 3 | 0.226556 | 0.073114 | 0.275164 | 0.14664 | 0.098155 | 0.002768 |
| A-M04-K2 | 2 | 0.099168 | 0.003862 | 0.04248 | 0.558189 | 0.013356 | 0.001521 |
| U57-T5-K2 | 2 | 0.090693 | 0.163416 | 0.00877 | 0.000007 | 0.041536 | 0.003704 |
| U57-T5-K3 | 3 | 0.128924 | 0.265057 | 0.025763 | 0.00025 | 0.0738 | 0.006145 |
| U57-T5-K4 | 4 | 0.181858 | 0.323114 | 0.033942 | 0.0092 | 0.091807 | 0.008812 |
| U57-T24-K2 | 2 | 0.075843 | 0.128177 | 0.002096 | 0.001118 | 0.03245 | 0.004894 |
| U57-T24-K3 | 3 | 0.113375 | 0.189704 | 0.008987 | 0.001896 | 0.051266 | 0.008433 |
| U57-T24-K4 | 4 | 0.124853 | 0.186403 | 0.023752 | 0.013073 | 0.057311 | 0.013903 |
| U57-C4-K2 | 2 | 0.099086 | 0.009124 | 0.244836 | 0.000031 | 0.079915 | 0.00619 |
| U57-C4-K3 | 3 | 0.175063 | 0.013811 | 0.377796 | 0.025042 | 0.11249 | 0.005753 |
| U57-C4-K4 | 4 | 0.213194 | 0.024549 | 0.455458 | 0.041595 | 0.142233 | 0.010258 |
| U57-TC20-K2 | 2 | 0.097356 | 0.029442 | 0.237483 | 0.000008 | 0.085683 | 0.008813 |
| U57-TC20-K3 | 3 | 0.179726 | 0.069481 | 0.355282 | 0.027852 | 0.131881 | 0.012543 |
| U57-TC20-K4 | 4 | 0.219867 | 0.079147 | 0.42013 | 0.037603 | 0.155163 | 0.019886 |
| U57-K1-analytic | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

全部12 raw替代與K1另在完整27模型×9空間=243列CSV；逐特徵TSS/BSS/retention完整，沒有任意整體加權總分。

### 表9：同K相對原模型資訊損失（reference−candidate，pp）

| candidate | reference | common_K | evaluation_space | reference_retention | candidate_retention | loss_pp |
| --- | --- | --- | --- | --- | --- | --- |
| U57-T5-K2 | A-M04-K2 | True | A8 | 0.099168 | 0.090693 | 0.847489 |
| U57-T5-K2 | A-M04-K2 | True | Time | 0.003862 | 0.163416 | -15.955344 |
| U57-T5-K2 | A-M04-K2 | True | Collision | 0.04248 | 0.00877 | 3.371006 |
| U57-T5-K2 | A-M04-K2 | True | Joint | 0.013356 | 0.041536 | -2.817936 |
| U57-T5-K2 | A-M04-K2 | True | Location | 0.558189 | 0.000007 | 55.818179 |
| U57-T5-K2 | A-M04-K2 | True | Joint_residual | 0.001521 | 0.003704 | -0.218237 |
| U57-T5-K3 | A-M03-K3 | True | A8 | 0.226556 | 0.128924 | 9.763171 |
| U57-T5-K3 | A-M03-K3 | True | Time | 0.073114 | 0.265057 | -19.194262 |
| U57-T5-K3 | A-M03-K3 | True | Collision | 0.275164 | 0.025763 | 24.940076 |
| U57-T5-K3 | A-M03-K3 | True | Joint | 0.098155 | 0.0738 | 2.435484 |
| U57-T5-K3 | A-M03-K3 | True | Location | 0.14664 | 0.00025 | 14.638941 |
| U57-T5-K3 | A-M03-K3 | True | Joint_residual | 0.002768 | 0.006145 | -0.337746 |
| U57-T24-K2 | A-M04-K2 | True | A8 | 0.099168 | 0.075843 | 2.33253 |
| U57-T24-K2 | A-M04-K2 | True | Time | 0.003862 | 0.128177 | -12.431476 |
| U57-T24-K2 | A-M04-K2 | True | Collision | 0.04248 | 0.002096 | 4.038332 |
| U57-T24-K2 | A-M04-K2 | True | Joint | 0.013356 | 0.03245 | -1.90933 |
| U57-T24-K2 | A-M04-K2 | True | Location | 0.558189 | 0.001118 | 55.707134 |
| U57-T24-K2 | A-M04-K2 | True | Joint_residual | 0.001521 | 0.004894 | -0.33729 |
| U57-T24-K3 | A-M03-K3 | True | A8 | 0.226556 | 0.113375 | 11.318107 |
| U57-T24-K3 | A-M03-K3 | True | Time | 0.073114 | 0.189704 | -11.658992 |
| U57-T24-K3 | A-M03-K3 | True | Collision | 0.275164 | 0.008987 | 26.617635 |
| U57-T24-K3 | A-M03-K3 | True | Joint | 0.098155 | 0.051266 | 4.688863 |
| U57-T24-K3 | A-M03-K3 | True | Location | 0.14664 | 0.001896 | 14.474386 |
| U57-T24-K3 | A-M03-K3 | True | Joint_residual | 0.002768 | 0.008433 | -0.566536 |
| U57-C4-K2 | A-M04-K2 | True | A8 | 0.099168 | 0.099086 | 0.008167 |
| U57-C4-K2 | A-M04-K2 | True | Time | 0.003862 | 0.009124 | -0.52615 |
| U57-C4-K2 | A-M04-K2 | True | Collision | 0.04248 | 0.244836 | -20.23568 |
| U57-C4-K2 | A-M04-K2 | True | Joint | 0.013356 | 0.079915 | -6.655916 |
| U57-C4-K2 | A-M04-K2 | True | Location | 0.558189 | 0.000031 | 55.815807 |
| U57-C4-K2 | A-M04-K2 | True | Joint_residual | 0.001521 | 0.00619 | -0.466869 |
| U57-C4-K3 | A-M03-K3 | True | A8 | 0.226556 | 0.175063 | 5.14923 |
| U57-C4-K3 | A-M03-K3 | True | Time | 0.073114 | 0.013811 | 5.930387 |
| U57-C4-K3 | A-M03-K3 | True | Collision | 0.275164 | 0.377796 | -10.263258 |
| U57-C4-K3 | A-M03-K3 | True | Joint | 0.098155 | 0.11249 | -1.433511 |
| U57-C4-K3 | A-M03-K3 | True | Location | 0.14664 | 0.025042 | 12.159728 |
| U57-C4-K3 | A-M03-K3 | True | Joint_residual | 0.002768 | 0.005753 | -0.298507 |
| U57-TC20-K2 | A-M04-K2 | True | A8 | 0.099168 | 0.097356 | 0.181254 |
| U57-TC20-K2 | A-M04-K2 | True | Time | 0.003862 | 0.029442 | -2.55798 |
| U57-TC20-K2 | A-M04-K2 | True | Collision | 0.04248 | 0.237483 | -19.500334 |
| U57-TC20-K2 | A-M04-K2 | True | Joint | 0.013356 | 0.085683 | -7.232693 |
| U57-TC20-K2 | A-M04-K2 | True | Location | 0.558189 | 0.000008 | 55.818083 |
| U57-TC20-K2 | A-M04-K2 | True | Joint_residual | 0.001521 | 0.008813 | -0.729146 |
| U57-TC20-K3 | A-M03-K3 | True | A8 | 0.226556 | 0.179726 | 4.682934 |
| U57-TC20-K3 | A-M03-K3 | True | Time | 0.073114 | 0.069481 | 0.363319 |
| U57-TC20-K3 | A-M03-K3 | True | Collision | 0.275164 | 0.355282 | -8.011881 |
| U57-TC20-K3 | A-M03-K3 | True | Joint | 0.098155 | 0.131881 | -3.372667 |
| U57-TC20-K3 | A-M03-K3 | True | Location | 0.14664 | 0.027852 | 11.878759 |
| U57-TC20-K3 | A-M03-K3 | True | Joint_residual | 0.002768 | 0.012543 | -0.977509 |

正值代表候選保留較少，負值較多；K2主參考M04、K3主參考M03。K4對兩原模型另列differentK reference，不作同K優越性結論。

TC20 K3 joint約13.19% vs M03 9.82%，residual約1.249% vs0.284%，有新增但有限；同時A8約17.97%低於原22.66%，路口僅約2.79%低於14.66%。更多維度不能自動補償重要面向損失。Pareto診斷只在同K共同固定五資訊空間計算，不把不同原生Sil、定性可解釋性或成本強壓為數值frontier。

## G. Robustness

### 表10：全部候選可靠性與敏感度

| model_id | K | subsample_ARI_median | subsample_ARI_P5 | accident_sampling_ARI_median | annual_ARI | N_vs_label_retention_Spearman | ARI_alpha0_vs10 | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U57-T5-K2 | 2 | 0.929515 | 0.443073 | 0.421587 | 0.043342 | 0.027172 | 0.292473 | -0.101279 | -0.070835 |
| U57-T5-K3 | 3 | 0.742702 | 0.470431 | 0.354413 | 0.022904 | 0.130046 | 0.278514 | -0.120257 | 0.053507 |
| U57-T5-K4 | 4 | 0.766157 | 0.392282 | 0.309285 | 0.014318 | 0.087343 | 0.420777 | -0.263741 | -0.152342 |
| U57-T24-K2 | 2 | 0.786832 | 0.483496 | 0.46087 | 0.039669 | 0.041085 | 0.018889 | -0.157627 | -0.101887 |
| U57-T24-K3 | 3 | 0.352541 | 0.224076 | 0.413303 | 0.024683 | 0.080855 | 0.038046 | -0.185391 | -0.087917 |
| U57-T24-K4 | 4 | 0.311064 | 0.200348 | 0.37606 | 0.019179 | 0.024852 | 0.118453 | -0.114746 | 0.05273 |
| U57-C4-K2 | 2 | 0.898056 | 0.503154 | 0.516329 | 0.123283 | 0.097828 | 0.354408 | 0.180686 | 0.319121 |
| U57-C4-K3 | 3 | 0.914892 | 0.302638 | 0.4666 | 0.155666 | 0.136698 | 0.293189 | 0.263536 | 0.814861 |
| U57-C4-K4 | 4 | 0.441772 | 0.323851 | 0.417605 | 0.087409 | 0.186238 | 0.384429 | 0.272966 | 0.668717 |
| U57-TC20-K2 | 2 | 0.856763 | 0.568436 | 0.538707 | 0.159816 | 0.058359 | 0.284952 | 0.109213 | 0.273814 |
| U57-TC20-K3 | 3 | 0.831407 | 0.247958 | 0.503482 | 0.144054 | 0.125036 | 0.536363 | 0.155859 | 0.536168 |
| U57-TC20-K4 | 4 | 0.527245 | 0.304876 | 0.477008 | 0.10665 | 0.152348 | 0.273631 | 0.14716 | 0.552458 |

30次80%不放回訓練子樣本每次364里，seed57001–57030並重估各自訓練pi；保存共同比較ARI/NMI及正重疊Hungarian對齊、未映射與漂移，並非真實類別準確率。20次里內經驗事件抽樣採完整分類multinomial等價重抽，TC20整個joint cell一起抽；固定主pi與中心、fit0，保存所有draw counts與membership供核對。

2024訓練12組、使用2024自己的pi與中心；2025只固定predict，共同455里。2025一里零事故不因平滑而硬分群。所有候選年度ARI弱，不能以subsample穩代替，也不追溯當原M03年度測試。

N≥10／20只限制評估樣本，保留原labels／pi／中心，原生與共同A8Sil、共同9空間的資訊保留、各群保留N與完整raw輪廓都保存。alpha0同家族同K只允許12次已登錄替代；raw完整群輪廓與原生ID、正重疊映射及低N／非低N改變數保留。T5 K3的最大全域一對一配對有0重疊配對，該raw群18里保持unmapped，未硬塞標籤。

## H. External Research Value

### 表11：未納入面向與共同資訊

| Model | Included | Evaluation_space | Information_retention_percent | Group_description | Limitation |
| --- | --- | --- | --- | --- | --- |
| U57-T5-K2 | T5 | A8 | 9.069319 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K2 | T5 | Time | 16.341579 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K2 | T5 | Collision | 0.876962 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K2 | T5 | Location | 0.000707 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K2 | T5 | Joint | 4.153569 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K2 | T5 | Joint_residual | 0.370379 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K3 | T5 | A8 | 12.892408 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K3 | T5 | Time | 26.505701 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K3 | T5 | Collision | 2.576279 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K3 | T5 | Location | 0.02501 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K3 | T5 | Joint | 7.379995 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K3 | T5 | Joint_residual | 0.614544 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K4 | T5 | A8 | 18.185841 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K4 | T5 | Time | 32.311409 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K4 | T5 | Collision | 3.394162 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K4 | T5 | Location | 0.920042 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K4 | T5 | Joint | 9.18074 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T5-K4 | T5 | Joint_residual | 0.881188 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K2 | T24 | A8 | 7.584278 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K2 | T24 | Time | 12.81771 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K2 | T24 | Collision | 0.209635 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K2 | T24 | Location | 0.111752 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K2 | T24 | Joint | 3.244963 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K2 | T24 | Joint_residual | 0.489433 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K3 | T24 | A8 | 11.337472 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K3 | T24 | Time | 18.970431 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K3 | T24 | Collision | 0.898719 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K3 | T24 | Location | 0.189564 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K3 | T24 | Joint | 5.126617 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K3 | T24 | Joint_residual | 0.843334 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K4 | T24 | A8 | 12.485284 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K4 | T24 | Time | 18.640286 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K4 | T24 | Collision | 2.375209 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K4 | T24 | Location | 1.307264 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K4 | T24 | Joint | 5.731119 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-T24-K4 | T24 | Joint_residual | 1.390297 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K2 | C4 | A8 | 9.90864 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K2 | C4 | Time | 0.912384 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K2 | C4 | Collision | 24.483648 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K2 | C4 | Location | 0.003079 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K2 | C4 | Joint | 7.991549 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K2 | C4 | Joint_residual | 0.619011 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K3 | C4 | A8 | 17.506349 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K3 | C4 | Time | 1.381052 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K3 | C4 | Collision | 37.779612 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K3 | C4 | Location | 2.504223 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K3 | C4 | Joint | 11.248991 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K3 | C4 | Joint_residual | 0.575305 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K4 | C4 | A8 | 21.319391 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K4 | C4 | Time | 2.454889 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K4 | C4 | Collision | 45.54579 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K4 | C4 | Location | 4.15953 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K4 | C4 | Joint | 14.223264 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-C4-K4 | C4 | Joint_residual | 1.025837 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K2 | TC20 | A8 | 9.735553 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K2 | TC20 | Time | 2.944214 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K2 | TC20 | Collision | 23.748301 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K2 | TC20 | Location | 0.000802 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K2 | TC20 | Joint | 8.568326 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K2 | TC20 | Joint_residual | 0.881289 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K3 | TC20 | A8 | 17.972645 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K3 | TC20 | Time | 6.94812 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K3 | TC20 | Collision | 35.528236 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K3 | TC20 | Location | 2.785192 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K3 | TC20 | Joint | 13.188147 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K3 | TC20 | Joint_residual | 1.254306 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K4 | TC20 | A8 | 21.986744 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K4 | TC20 | Time | 7.914747 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K4 | TC20 | Collision | 42.013008 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K4 | TC20 | Location | 3.760319 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K4 | TC20 | Joint | 15.51634 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |
| U57-TC20-K4 | TC20 | Joint_residual | 1.988618 | 各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證 | 同事故來源；未納入不等於獨立驗證 |

時間模型的碰撞／路口，C4的24h／原早晚深夜／週末／路口，TC20的週末／路口均完整mean/median/SD/有效N另列。TC20的時間與碰撞邊際是輸入衍生，不能冒稱獨立未納入驗證。

短名單依先凍結規則，每家族最小K2同時位於家族最佳Sil .02與subsample medianARI .05視窗內，群最小N≥10；四家族皆一組，未因外部差變更。只比較原五核心B＋四觀測負擔，無B2／補充設施／相關／迴歸。

四K2的新36組與原M03/M04參考36組全部有效。原fraction保存、展示比例差pp；ddof1 pooledSMD、20全市共同bins overlap與逐點ECDF差，完整n／mean／median／SD／IQR、分布／觀測零／極端值均存。有限母體描述無iid p/CI。

| model_id | variable | comparison | N1 | N2 | mean_difference | median_difference | signed_SMD | histogram_overlap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U57-T5-K2 | population_density | 0-1 | 175 | 281 | 3705.382198 | 4701.851394 | 0.207675 | 0.831805 |
| U57-T24-K2 | population_density | 0-1 | 204 | 252 | 2315.937729 | 3124.931895 | 0.12941 | 0.840803 |
| U57-C4-K2 | population_density | 0-1 | 238 | 218 | 9312.458431 | 11018.332314 | 0.53777 | 0.75503 |
| U57-TC20-K2 | population_density | 0-1 | 233 | 223 | 8890.358452 | 10890.12877 | 0.511779 | 0.743856 |
| U57-T5-K2 | elderly_ratio | 0-1 | 175 | 281 | 0.011689 | 0.013695 | 0.344547 | 0.821881 |
| U57-T24-K2 | elderly_ratio | 0-1 | 204 | 252 | 0.007287 | 0.006505 | 0.213008 | 0.837768 |
| U57-C4-K2 | elderly_ratio | 0-1 | 238 | 218 | 0.01044 | 0.014262 | 0.307029 | 0.783787 |
| U57-TC20-K2 | elderly_ratio | 0-1 | 233 | 223 | 0.012616 | 0.014836 | 0.373085 | 0.808946 |
| U57-T5-K2 | children_ratio | 0-1 | 175 | 281 | -0.00954 | -0.011031 | -0.254494 | 0.845084 |
| U57-T24-K2 | children_ratio | 0-1 | 204 | 252 | -0.001444 | -0.001616 | -0.038241 | 0.878385 |
| U57-C4-K2 | children_ratio | 0-1 | 238 | 218 | -0.008232 | -0.009524 | -0.219248 | 0.812775 |
| U57-TC20-K2 | children_ratio | 0-1 | 233 | 223 | -0.008224 | -0.006661 | -0.219028 | 0.799977 |
| U57-T5-K2 | osm_road_density | 0-1 | 175 | 281 | 3.495264 | 4.567051 | 0.357554 | 0.795018 |
| U57-T24-K2 | osm_road_density | 0-1 | 204 | 252 | 2.946004 | 4.150521 | 0.300196 | 0.842204 |
| U57-C4-K2 | osm_road_density | 0-1 | 238 | 218 | -0.619276 | 1.187552 | -0.06244 | 0.819636 |
| U57-TC20-K2 | osm_road_density | 0-1 | 233 | 223 | -0.745597 | 1.103161 | -0.075193 | 0.82925 |
| U57-T5-K2 | osm_major_road_ratio | 0-1 | 175 | 281 | 0.012608 | 0.046694 | 0.11823 | 0.846955 |
| U57-T24-K2 | osm_major_road_ratio | 0-1 | 204 | 252 | 0.011776 | 0.031948 | 0.110412 | 0.85831 |
| U57-C4-K2 | osm_major_road_ratio | 0-1 | 238 | 218 | -0.043945 | -0.065743 | -0.420431 | 0.784635 |
| U57-TC20-K2 | osm_major_road_ratio | 0-1 | 233 | 223 | -0.037598 | -0.061029 | -0.357596 | 0.785446 |
| U57-T5-K2 | observed_accident_count | 0-1 | 175 | 281 | 3.409456 | 8 | 0.04364 | 0.842237 |
| U57-T24-K2 | observed_accident_count | 0-1 | 204 | 252 | 4.053221 | 2 | 0.051886 | 0.88212 |
| U57-C4-K2 | observed_accident_count | 0-1 | 238 | 218 | -54.522088 | -39.5 | -0.744615 | 0.739534 |
| U57-TC20-K2 | observed_accident_count | 0-1 | 233 | 223 | -54.928001 | -42 | -0.751015 | 0.717142 |
| U57-T5-K2 | injuries_observed_sum | 0-1 | 175 | 281 | 4.486162 | 11 | 0.042991 | 0.860966 |
| U57-T24-K2 | injuries_observed_sum | 0-1 | 204 | 252 | 4.985294 | 5.5 | 0.047777 | 0.873249 |
| U57-C4-K2 | injuries_observed_sum | 0-1 | 238 | 218 | -73.36015 | -51 | -0.750877 | 0.716984 |
| U57-TC20-K2 | injuries_observed_sum | 0-1 | 233 | 223 | -73.647126 | -53 | -0.75431 | 0.695298 |
| U57-T5-K2 | mean_injuries_per_accident | 0-1 | 175 | 281 | -0.015871 | 0.001634 | -0.099096 | 0.974438 |
| U57-T24-K2 | mean_injuries_per_accident | 0-1 | 204 | 252 | 0.009261 | 0.007029 | 0.057778 | 0.947946 |
| U57-C4-K2 | mean_injuries_per_accident | 0-1 | 238 | 218 | 0.011583 | -0.004058 | 0.072285 | 0.932735 |
| U57-TC20-K2 | mean_injuries_per_accident | 0-1 | 233 | 223 | 0.014019 | 0.001354 | 0.087512 | 0.964222 |
| U57-T5-K2 | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | 175 | 281 | 93.678824 | 96.074923 | 0.646505 | 0.727809 |
| U57-T24-K2 | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | 204 | 252 | 75.978106 | 85.178503 | 0.516402 | 0.748833 |
| U57-C4-K2 | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | 238 | 218 | -24.297611 | -0.535908 | -0.160449 | 0.78768 |
| U57-TC20-K2 | mean_annual_observed_accidents_per_fixed_km2 | 0-1 | 233 | 223 | -30.421631 | -5.713951 | -0.201259 | 0.778325 |

人口／major與四C呈部分描述差；例如C4 K2的事故／受傷SMD約−0.745/−0.751，但不得因此將C4升為主模型。A/C與新特徵共享事故來源，負擔數學相依，不是獨立驗證或暴露風險。T5/T24時間曲線不測量通勤，戶籍非人流、OSM非速度／VKT；原來源年份及固定ZIP權利限制保持。原5.3A/B2、5.3補充與5.5全家族未在候選上重做；不建議直接擴充完整Chapter5，待架構決策後界定範圍。

## I. Final Recommendation

### 表12：八準則可解釋性審查

| Model | Conceptual clarity | Feature coherence | Profile clarity | Naming clarity | Within-group consistency | Distinct research purpose | Information trade-off | Explanation burden | Reader_study |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U57-T5-K2 | Strong | Strong | Moderate | Moderate | Moderate | Moderate | Limited | Moderate | Not assessable |
| U57-T5-K3 | Strong | Strong | Moderate | Moderate | Moderate | Moderate | Limited | Moderate | Not assessable |
| U57-T5-K4 | Strong | Strong | Moderate | Moderate | Moderate | Moderate | Limited | Moderate | Not assessable |
| U57-T24-K2 | Strong | Strong | Limited | Limited | Limited | Moderate | Limited | Limited | Not assessable |
| U57-T24-K3 | Strong | Strong | Limited | Limited | Limited | Moderate | Limited | Limited | Not assessable |
| U57-T24-K4 | Strong | Strong | Limited | Limited | Limited | Moderate | Limited | Limited | Not assessable |
| U57-C4-K2 | Strong | Strong | Moderate | Moderate | Moderate | Moderate | Limited | Moderate | Not assessable |
| U57-C4-K3 | Strong | Strong | Moderate | Moderate | Moderate | Moderate | Limited | Moderate | Not assessable |
| U57-C4-K4 | Strong | Strong | Moderate | Moderate | Moderate | Moderate | Limited | Moderate | Not assessable |
| U57-TC20-K2 | Strong | Strong | Limited | Limited | Moderate | Moderate | Limited | Limited | Not assessable |
| U57-TC20-K3 | Strong | Strong | Limited | Limited | Moderate | Moderate | Limited | Limited | Not assessable |
| U57-TC20-K4 | Strong | Strong | Limited | Limited | Moderate | Moderate | Limited | Limited | Not assessable |

Strong/Moderate/Limited/Not assessable為透明候選研究意見，不是教師標準或讀者測驗；完整群內成員在最大正差格高於全市比例保存，避免名稱只對平均成立而不揭露。

### 表13：架構取捨

| Architecture | Purpose | Concept | Interpretability | Time_retention_percent | Collision_retention_percent | Location_retention_percent | Joint_retention_percent | Residual_retention_percent | Native_separation | Subsample_ARI | Accident_sampling_ARI | Annual_ARI | Small_denominator | External_relevance | Naming_burden | Data_cost | Additional_research_cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-M03-K3 | 多面向壓縮 | Moderate | Limited | 7.311439 | 27.516354 | 14.663951 | 9.815479 | 0.276798 | 0.124116 | NA | NA | NA | 原品質旗標與分布／有限N限制均保留 | 原5.2–5.6保持 | High | low; existing data only | low |
| A-M04-K2 | 路口導向對照 | Moderate | Limited | 0.386234 | 4.247968 | 55.818886 | 1.335633 | 0.152143 | 0.199143 | NA | NA | NA | 原品質旗標與分布／有限N限制均保留 | 原5.2–5.6保持 | High | low; existing data only | low |
| U57-T5-K2 | T5單一分布描述 | Strong | Moderate | 16.341579 | 0.876962 | 0.000707 | 4.153569 | 0.370379 | 0.205169 | 0.929515 | 0.421587 | 0.043342 | 原品質旗標與分布／有限N限制均保留 | 短名單九項有條件描述，不能用效果升級地位 | Moderate | low; existing data only | medium-high if formally adopted |
| U57-T24-K2 | T24單一分布描述 | Strong | Limited | 12.81771 | 0.209635 | 0.111752 | 3.244963 | 0.489433 | 0.054044 | 0.786832 | 0.46087 | 0.039669 | 原品質旗標與分布／有限N限制均保留 | 短名單九項有條件描述，不能用效果升級地位 | High | low; existing data only | medium-high if formally adopted |
| U57-C4-K2 | C4單一分布描述 | Strong | Moderate | 0.912384 | 24.483648 | 0.003079 | 7.991549 | 0.619011 | 0.254244 | 0.898056 | 0.516329 | 0.123283 | 原品質旗標與分布／有限N限制均保留 | 短名單九項有條件描述，不能用效果升級地位 | Moderate | low; existing data only | medium-high if formally adopted |
| U57-TC20-K2 | TC20單一分布描述 | Strong | Limited | 2.944214 | 23.748301 | 0.000802 | 8.568326 | 0.881289 | 0.085189 | 0.856763 | 0.538707 | 0.159816 | 原品質旗標與分布／有限N限制均保留 | 短名單九項有條件描述，不能用效果升級地位 | High | low; existing data only | medium-high if formally adopted |
| Separate views | 時間與碰撞兩套問題及交叉關係 | Strong for each view | Moderate | 各時間模型 | 各碰撞模型 | 各自資訊損失不可加總 | 不把交叉細分當新模型優勢 | 未虛構整體分數 | NA | NA | NA | NA | 兩視角有限N與交叉格數需共同審查 | 不加總SMD | two label systems | existing data; no new download | high |

六項優先權重25/25/20/15/10/5只表研究重心，沒有最佳化或加權總分。完整成本表分資料／問題／正式模型／Findings／外部／穩健／圖／報告／Chapter6設計，原可重用、需運算與需人工審查各分開。

### 表14：方案決策

| option | architecture | support | counter | additional_cost | recommendation |
| --- | --- | --- | --- | --- | --- |
| A | 保留原M03/M04正式基準 | 既有多面向資訊壓縮、全Chapter5已完成；同K的A8/路口保留較完整 | 概念橫跨時地型態，原群低分離；不能自稱自然型 | 低 | 目前正式狀態保留，非宣稱原模型最佳 |
| B | 時間分類為主 | T5粗曲線較清楚、K2 subsample穩定 | T5年度ARI0.043；碰撞與路口資訊大幅損失，不能稱通勤 | 中至高 | 不建議直接替換 |
| C | 碰撞分類為主 | C4四類互斥，K2/3較易說明與區隔 | 年度ARI最高仍僅0.156；時間與路口資訊損失；alpha敏感 | 中至高 | 可作說明性補充，暫不正式替換 |
| D | 聯合分類為主 | 真實聯合20格及殘差資訊可量化 | 稀疏、原生Sil低、命名負擔高、年度弱；新增殘差保留有限 | 高 | 不建議直接替換 |
| E | 時間／碰撞分開分類 | 各自問題清楚，交叉矩陣保留互補性 | 交叉細胞與兩套標籤增加敘事；年度弱、不保留原路口資訊，非一個模型 | 高 | 可供後續研究設計選項，未證明優於全部其他方案 |
| F | 分群降為次要描述工具 | 全部候選年度低、抽樣及平滑敏感；有限類型可輔助連續輪廓說明 | 可能降低敘事簡潔，直接關聯研究仍需方法與授權；本次無Chapter6實證 | 中至高 | 建議供學生採決；不是已核准變更 |

Pending保留為人工尚未採決狀態；不是逃避已有證據。建議F的主要支持是所有候選年度低、事件擾動／平滑敏感、單面向失去其他資訊；主要反證是K2子樣本穩定及C4/T5概念較清楚、原M03/M04仍有壓縮價值，且沒有Chapter6或讀者研究證明F必然更優。正式替換工作量中至高，未虛構精確開發工時；已量測396 fit合計15.759秒只指KMeans運算，不是完整工程或未來成本。

### 表15：原研究影響

| Finding | Existing_scope | Retain | Reuse | Revise | Re_execute_now | Approved | Pending_decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 事故組成空間異質性 | True | 限原模型／樣本／方法與原核准範圍 | 不改原核准內容 | False | True | 新架構及05/06由學生共同決定 |
| 2 | 原B-M04年度路口導向結果 | True | 限原模型／樣本／方法與原核准範圍 | 不改原核准內容 | False | True | 新架構及05/06由學生共同決定 |
| 3 | 原M03多面向描述性分類 | True | 限原模型／樣本／方法與原核准範圍 | 03主次定位可供未來討論；05/06仍候選，不移植U57 | False | True | 新架構及05/06由學生共同決定 |
| 4 | 原GMM不確定性實驗 | True | 限原模型／樣本／方法與原核准範圍 | 不改原核准內容 | False | True | 新架構及05/06由學生共同決定 |
| 5 | 原M03環境候選 | True | 限原模型／樣本／方法與原核准範圍 | 03主次定位可供未來討論；05/06仍候選，不移植U57 | False | False | 新架構及05/06由學生共同決定 |
| 6 | 原M03負擔候選 | True | 限原模型／樣本／方法與原核准範圍 | 03主次定位可供未來討論；05/06仍候選，不移植U57 | False | False | 新架構及05/06由學生共同決定 |

原資料／固定里界／五Chapter4模型／01–04原核准保持；GMM OptionC只限原診斷，不能移植新候選。05/06仍原模型候選，不改編號、不核准或改為U57發現。若採F，只能在另行決策後調未來主次定位。

YouBike-style比較僅研究邏輯：T5/T24完整時間曲線較接近使用時段分類的形式，事故無出行目的，未取得或虛構原YouBike數值。曲線高度重疊時，直接分布描述可以比硬標籤更節制。

Chapter6直接問題原則不依分類labels，基本TrackB概念可留；是否用完整時間／碰撞／joint outcome、有效分母、組成／共線／空間／年度／多重比較及有限母體描述或推論目標，只列待核准問題。沒有實算B對事故相關、迴歸、計數、因果或預測；設計／方法／執行均未核准。

## J. Technical Delivery

[正式Notebook](../finding/taipei_clustering_design_reassessment.ipynb)含原教師Background欄位／順序、套件、實際前十筆、全部數值與類別有效N／missing／摘要及The actual analysis starts below；33研究章節。新資料處理與文件分離，不以報告代替Notebook。

### 表16：最終狀態

| Status | Result |
| --- | --- |
| Unit5.7 technical completion | True；本地技術，不代表人工驗收 |
| Original M03/M04/B-M04 modified/refitted | False/False |
| Original B2 modified | False |
| New primary candidate fits | 12 |
| All actual fit calls / initialization starts | 396 / 7920 |
| Historical model/Scaler/prior refits | 0 |
| Candidate shortlist | T5/T24/C4/TC20各K2；非正式採用 |
| Recommended architecture | F；目前正式A保持 |
| New primary/comparison/architecture approved | False/False/False |
| Finding01–04 | Original approved scopes preserved |
| Finding05/06 | Pending / Pending |
| Chapter5 final human acceptance | Pending |
| Chapter6 design/method/execution approved | False/False/False |
| New source / GIS / package installation | Not executed |
| FullModeB/cross-machine | Unverified; fixedZIP/licensing/local dependencies retained |
| Git writes | 0；remote live unverified |
| Human review | Pending |

### 實際乾淨kernel紀錄

| path | clean_kernel | kernel | code_cells | embedded_PNG | errors | fit_calls_this_execution | seconds | sha256 | no_packages_or_security_changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| finding/taipei_clustering_design_reassessment.ipynb | True | DSSI Urban Crash | 36 | 24 | 0 | 0 | 6.691029 | e0179f127b5d0237d14e9ab958e5ec25e5b1300e9f70624bc0dc08453ecd7887 | True |
| data/code/prepare_unit57_candidate_features.ipynb | True | DSSI Urban Crash | 6 | 0 | 0 | 0 | 5.962015 | ab2e2709f11883e3a5c7b7445bd14fe004be25d3c4cce6f11ed189755952a819 | True |
| data/processed/unit57_village_feature_counts_documentation.ipynb | True | DSSI Urban Crash | 6 | 0 | 0 | 0 | 9.720783 | f258d0c69b09f2df1cb1ba8f647e39399a0648e31485da07a6430ab608eb666d | True |
| data/processed/unit57_calendar_observation_summary_documentation.ipynb | True | DSSI Urban Crash | 6 | 0 | 0 | 0 | 20.040486 | e386dd97340c165ad4435439cd91f9230f27f86bd755e3ce0808db2fb3843a28 | True |

既有DSSI Urban Crash kernel；分析36 code cells／24PNG／0error，處理6格、兩資料文件各6格亦0error；這四次review執行fit0，396次實際fit已事前保存。Windows沿既有連線檔ACL流程沙箱外執行，沒有改ACL或安全設定、套件、環境；既有Microsoft JhengHei與DejaVu符號fallback。

獨立核對44項，24人工數值及15負向案例；直接由原source/flags核對分母／分類／joint、另一式SS／ARI／NMI／分位／SMD／ECDF，以及全部396參數與pi／sample／年度隔離、事件draw、完整資訊與九外部。獨立fit0，不是重叫分析helper完成同一數值驗證。

原1,240前序檔與689歷史expected逐檔受保護；PROJECT唯一獲授權更新例外，原主manifest精確SHA `8a304adb665d34891e34de48288524041a32aa9e3d42f6facb057a88821e0a7e`保持。原expected沒有以本次觀測hash替換。原5.2–5.6等未提交成果也保持。

中斷恢復：264次模型完成後，第265次尚未fit即遇Windows原子檔案替換鎖定；保留durable ledger／參數，只恢復剩餘132次，沒有重做已完成fit或超過396。處理過程有dtype／fragmentation／字型快取提示，獨立型別解析核對；Notebook建置多行文字SyntaxError已在輸出前修正並加AST預檢。逐筆中介曾暫存新processed路徑，交付前以相同SHA移至既有ignored temp，原事件來源及正式資料未改；migration紀錄解釋歷史checkpoint路徑。沒有將逐筆事故任意公開。

PROJECT只更新首組現行task/constraints兩列並附本單元、七欄Data Artifacts與待確認貢獻；既有原題目、歷史、共同作者與未提交內容保持。預定DA詹明翰／DE謝子詮／PM曾翊涵；Codex協助程式／統計／圖／驗證，個別人工完成與教授全組驗收未確認，不由Git作者推定。

### 正式24張研究圖

- [原多面向分類與替代研究架構：測量概念不同，沒有預設勝者](../finding/assets/taipei_clustering_design_reassessment/01-concept.png)
- [八特徵的相關與側撞／深夜：里層級關係不等於事故層級共同機制](../finding/assets/taipei_clustering_design_reassessment/02-correlations.png)
- [原模型八項完整輪廓與資訊貢獻：設定權重與實際形成貢獻分開](../finding/assets/taipei_clustering_design_reassessment/03-original-information.png)
- [完整時間分布：平日／週末曲線與原三群，非交通暴露或出行目的](../finding/assets/taipei_clustering_design_reassessment/04-hourly-original.png)
- [原三群真實時間×碰撞分布：邊際平均不能代替條件比例](../finding/assets/taipei_clustering_design_reassessment/05-joint-original.png)
- [地點與時間／碰撞的共同分布：不同分母各自有效，不補未知](../finding/assets/taipei_clustering_design_reassessment/06-location-joints.png)
- [T24與TC20的稀疏與有限分母限制：觀測零不等於母體機率零](../finding/assets/taipei_clustering_design_reassessment/07-sparsity.png)
- [T5完整五時段輪廓：時段長度不同，不能把占比當每小時強度](../finding/assets/taipei_clustering_design_reassessment/08-T5-profiles.png)
- [T24保留細時間曲線，但群內重疊與年度弱證據須並列](../finding/assets/taipei_clustering_design_reassessment/09-T24-profiles.png)
- [C4四類互斥組成較直觀；其他有效型態仍是異質集合](../finding/assets/taipei_clustering_design_reassessment/10-C4-profiles.png)
- [TC20全K與全群聯合輪廓：原始等里平均百分比（%），共同色階0–40](../finding/assets/taipei_clustering_design_reassessment/11-TC20-profiles.png)
- [區隔僅在各自原生空間評估；K2/3/4全部保留](../finding/assets/taipei_clustering_design_reassessment/12-native-diagnostics.png)
- [子樣本穩定不代表里內有限事故抽樣或年度穩定](../finding/assets/taipei_clustering_design_reassessment/13-reliability.png)
- [年度分類轉移弱：保留原共同有效分母與2025無事故未分配里](../finding/assets/taipei_clustering_design_reassessment/14-annual.png)
- [平滑與低分母敏感度：樣本限制、重擬合規格與標籤對齊各自區分](../finding/assets/taipei_clustering_design_reassessment/15-sensitivity.png)
- [時間與碰撞標籤對應弱：可揭露互補，不能自動支持分開視角](../finding/assets/taipei_clustering_design_reassessment/16-crossviews.png)
- [共同空間的資訊取捨：單面向分類失去路口與另一面向資訊](../finding/assets/taipei_clustering_design_reassessment/17-common-information.png)
- [逐特徵資訊損失可為正或負：不以A8總量掩蓋路口損失](../finding/assets/taipei_clustering_design_reassessment/18-feature-loss.png)
- [額外共同資訊與解釋取捨：不把更多維度或更多類別當優越證明](../finding/assets/taipei_clustering_design_reassessment/19-joint-tradeoff.png)
- [未納入面向仍有大量群內異質；同來源比較不是獨立驗證](../finding/assets/taipei_clustering_design_reassessment/20-withheld.png)
- [短名單九項有限外部比較：完整分布、零值與極端值保留](../finding/assets/taipei_clustering_design_reassessment/21-external-core.png)
- [短名單九項有限外部比較：完整分布、零值與極端值保留](../finding/assets/taipei_clustering_design_reassessment/22-external-burden.png)
- [可解釋性、資訊、可靠性及成本並列；不能以單指標決策](../finding/assets/taipei_clustering_design_reassessment/23-interpretability-cost.png)
- [建議與核准分開：Option F為研究建議，正式M03/M04與人工決策保持](../finding/assets/taipei_clustering_design_reassessment/24-decision.png)

### 最後34項研究問題

| number | question | actual_answer |
| --- | --- | --- |
| 1 | 原八項事故特徵具有何種共同研究概念？ | 共同概念是指定期間／固定里之事故多面向邊際組成：時段、週末、路口及部分碰撞比例；不是同一潛在行為構念，比例間可相關也可互補。 |
| 2 | 原多面向分群是否具有合理研究用途？ | 有。原M03可壓縮八維標準化平滑輪廓，原M04為區塊等權的路口導向對照；低相關不自動否定資訊壓縮，但不能用一個自然型或共同因果機制概括。 |
| 3 | 原群組名稱是否存在事後拼湊解釋問題？ | 原名稱忠實摘要部分群平均，若當作整體機制會有事後拼湊風險。群0側撞高於全市平均占83.230%、深夜低於全市占80.745%，兩條同時成立67.081%；不是每一里都符合。原正式名稱保持，降低機制解讀。 |
| 4 | 側撞偏高與深夜偏低之間有何行政里層級關係？ | 456里原始比例Pearson=-0.209842、Spearman=-0.200288；另完整保存原／平滑八欄兩相關矩陣及有效N。這是描述關係，不是側撞致深夜減少。 |
| 5 | 側撞與深夜事故是否存在實際共同分布？ | 有實際共同紀錄。原群0共同N15,565，P(側撞且深夜)=1.747510%、P(側撞／深夜)=26.153846%、P(深夜／側撞)=6.663400%；邊際乘積參考1.752299%，差僅−0.004789pp。不能把兩個群平均高低當強烈事故層級相依證據，未做獨立性檢定。 |
| 6 | 原邊際分布遺失了哪些聯合資訊？ | 原八個邊際不保留每一時段內各碰撞型態與路口的共同出現，且早晚深夜未涵蓋全天。TC20真實聯合揭露這些差，逐里TV中位0.126020；TV亦受有限N影響。 |
| 7 | 事故時間分群是否具有清楚時間曲線？ | T5 K2可描述深夜／晚間較高與晨間較高兩輪廓；完整五時段、IQR、病例及曲線皆有。T24也有逐時曲線，但原生Sil僅0.036–0.054，細曲線群內重疊，沒有讀者理解實驗。 |
| 8 | T5 與 T24 哪種解析度較適合本研究？ | 若只需時間背景，T5較節制易說明：K2 Sil0.205、subsampleARI0.930；T24 K2為0.054/0.787。兩者年度ARI0.043/0.040皆弱，不能因T5較好就立刻當主架構；T24保留作細時間描述。 |
| 9 | 碰撞型態分群是否具有容易理解的組成輪廓？ | C4是四個已知有效互斥比例，較易完整解釋；K2原0/1=238/218里，側撞mean15.110%/23.531%、其他有效64.528%/51.356%。原群1亦追撞較高，不能只挑單一特色；Other內含多種型態並非單一事故類。 |
| 10 | 聯合分布是否提供額外研究資訊？ | 提供真實共同格、條件比例與邊際以外殘差。TC20 K3共同Joint保留13.188%，原M03為9.815%；共同殘差保留1.254%，新增有限且非資訊全保留。 |
| 11 | 聯合分布是否受到資料稀疏限制？ | 是。Pooled TC20有22.050%觀測零格，T24為22.798%；有效事故中位78，TC20有22里N<20。年度分母更少；觀測零不是實際機率零，沒有藉任意排里取得清楚分類。 |
| 12 | 時間與碰撞分類是否具有共同結構？ | 標籤共同結構很弱。同K2/3/4，T5×C4 ARI=0.001074/0.014018/0.017890，T24×C4=-0.000962/0.003888/0.002162。完整counts、row/column shares、NMI、條件entropy及稀疏格保存；低ARI不是概念無價值的證明。 |
| 13 | 兩套分類是否提供互補研究資訊？ | 可描述互補面向：時間分類保留更多時間，碰撞保留更多碰撞。但兩者均少保留路口，年度弱；不能將交叉成更多群後的BSS當優勢，也沒有單一Separate-view Silhouette。 |
| 14 | 分開分群是否比單一多面向分群更適合研究目的？ | 尚不足確定。E讓問題分明，但增加兩套標籤與交叉敘事、重做成本，且無法克服年度弱與平滑敏感。本次沒有預設E；推薦F供共同採決。 |
| 15 | 單純時間分群會犧牲多少碰撞資訊？ | 同K2對M04：T5碰撞保留0.877% vs 4.248%，損失+3.371pp；同K3對M03：T5為2.576% vs 27.516%，損失+24.940pp。T24各K亦完整列於loss表，不能只看單一參考。 |
| 16 | 單純碰撞分群會犧牲多少時間資訊？ | C4 K2時間保留0.912%，相對M04損失-0.526pp（負值為增加）；C4 K3為1.381%，相對M03損失+5.930pp。原M04本身時間保留很低，因此必須並列K3與完整尺度。 |
| 17 | 哪些候選模型會犧牲地點資訊？ | 所有新家族相對同K的M04/M03都大量失去路口資訊；M04共同Location保留55.819%，新K2各接近0；M03為14.664%，新K3約0.03%–2.79%。 |
| 18 | 新候選模型是否提升原 A8 整體資訊保留？ | 本次同K2候選A8保留約7.58%–9.91%，原M04約9.92%；同K3約11.34%–17.97%，原M03約22.66%，均未提升。K4不同K只作參考，不因更多類別宣稱優越。 |
| 19 | TC20 是否保留邊際分布以外的共同資訊？ | 有但有限：TC20 K2/3/4殘差保留0.878%/1.249%/1.988%，原M030.284%、M040.148%。殘差是固定原始joint減其邊際乘積，不是互資訊或相依顯著性；多維零格及有限N限制保持。 |
| 20 | 可解釋性改善是否伴隨重大資訊損失？ | 會。例T5 K3相對M03碰撞損失約24.932pp、路口14.627pp，A8損失約9.761pp；換取較單一的時間概念。完整signed loss包含增加與減少，不加總成任意整體分數。 |
| 21 | 新候選模型是否具有合理群組區隔？ | 區隔有限且家族不同：T5 Sil0.188–0.205，C4約0.236–0.258；T24/TC20更低。原生與共同A8另表，不能跨不同fit空間排名為最佳模型。 |
| 22 | 新候選模型是否具有足夠分類穩定性？ | K2各subsample medianARI0.787–0.930顯示對訓練里抽樣較穩，但20次固定模型事件擾動ARI中位僅0.422–0.539、年度更低；不足支持長期穩定自然類型。 |
| 23 | 低事故數是否使新模型特別不可靠？ | 低N會增加曲線與標籤波動，但不是唯一原因。N<20有22里；alpha0/10正重疊對齊後各候選仍有大量N≥20改變。N≥10/20固定標籤共同A8保留變動範圍-0.264至+0.815pp，全部native/common結果保存。 |
| 24 | 新候選模型是否具有合理年度穩定性？ | 證據弱。2024訓練pi/中心固定預測2025，共同455里，所有12候選ARI0.014318–0.159816。2025零事故1里未硬分配；沒有2025fit或借未來pi。不能移植為原M03的年度結論。 |
| 25 | 新模型是否高度依賴平滑方法？ | 有明顯敏感度：alpha0對10 ARI0.018889–0.536363；T24 K2僅0.018889。全部raw群規模、輪廓、正重疊映射、共同資訊及低N改變數保留，沒有因結果挑新alpha。 |
| 26 | 哪個研究設計最容易回應老師對分群意義的問題？ | 先用真實完整事故曲線、互斥碰撞組成與條件joint說明測量，再談標籤最直接。C4較容易一句話說明分類概念，但事件／年度可靠性仍不足作自然類型；教師實際理解尚未測試。 |
| 27 | 哪個研究設計最接近 YouBike 專案的直觀分類邏輯？ | T5/T24以完整時間分布分類，在形式上較接近YouBike時間使用曲線；事故沒有借還流量與出行目的，不能命名通勤／夜生活。沒有取得或虛構原YouBike數值表現。 |
| 28 | 哪個研究設計在資訊及可解釋性之間具有較合理取捨？ | 目前F較合理：保留分群為次要資訊壓縮，C4/T5作輔助說明，持續呈現完整曲線與共同分布；不強迫單一硬分類同時承擔所有問題。此為附反證的研究建議，沒有宣稱新架構已證明優越。 |
| 29 | 是否應保留 M03、M04 為正式主模型及對照模型？ | 本次正式仍保留。原M03的A8多面向保留及M04路口資訊有價值，已完成的原研究不因新候選刪改。若學生採F，未來可調主次定位；正式模型與名稱變更需另決定。 |
| 30 | 是否值得採用時間及碰撞分開分群的研究架構？ | 可作候選設計，現不建議直接採用E為主。兩視角互補但弱對應、年度弱，需更多研究敘事與重審成本；不能把互補等同可靠或自動加總資訊。 |
| 31 | 是否值得重新執行部分 Chapter 5？ | 目前不值得直接重跑完整Chapter5。僅已完成短名單九項有限比較；正式架構若採決，再界定哪些外部與穩健需另授權重做，不把原05/06候選移植新模型。 |
| 32 | 哪些前序研究成果可以直接保留？ | 原資料／品質／分母／GIS與Chapter2–3、原Chapter4五模型、Findings01–04原核准及5.2–5.6原模型條件結果均保持；5.3A與原B2限制及本地來源授權依賴不變。 |
| 33 | 整份研究應維持分群為核心，還是降低其主要地位？ | 建議降低分群主要地位，保留為描述工具；尚無Chapter6直接關聯或讀者實驗證據證明替代主架構更好，因此不可逕自調題目、主模型、方法或研究結論。 |
| 34 | 最終建議下一步做什麼？ | 先共同審查本Notebook／報告、資訊損失、年度與平滑反證，以及F對原研究定位與成本；人工決定架構與後續範圍。本次保存完整交付即STOP，Chapter6、Findings05/06及Git寫入未授權。 |

### Acceptance逐項

| # | 原驗收條件 | Status | 具體證據 | 限制 |
| --- | --- | --- | --- | --- |
| 1 | Unit 5.7 授權正確 | Pass | unit57_student_approval.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 2 | 原 Chapter 5 成果凍結 | Pass | protected_previous_artifacts.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 3 | 原 M03、M04 完整保留 | Pass | protected_previous_artifacts.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 4 | 原模型無重新擬合 | Pass | unit57_fit_ledger.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 5 | 原八項特徵概念稽核完成 | Pass | original_feature_conceptual_audit.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 6 | 原八項特徵描述性相關完成 | Pass | original_feature_pearson.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 7 | 原群組形成邏輯完整檢討 | Pass | original_cluster_narrative_audit.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 8 | 原事故層級資料可用性確認 | Pass | accident_count_reconciliation.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 9 | 原事故數及識別規則核對 | Pass | accident_count_reconciliation.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 10 | 時間及碰撞有效分母正確 | Pass | candidate_feature_registry.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 11 | 五時段分類互斥及完整 | Pass | candidate_feature_registry.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 12 | 24小時分布正確 | Pass | candidate_feature_registry.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 13 | 碰撞分類契約正確 | Pass | candidate_feature_registry.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 14 | 未知碰撞與其他有效碰撞區分 | Pass | accident_count_reconciliation.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 15 | 聯合分布正確或有合理受阻說明 | Pass | conditional_accident_relationships.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 16 | 原邊際及聯合資訊明確區分 | Pass | original_cluster_narrative_audit.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 17 | 時間碰撞條件比例正確 | Pass | conditional_accident_relationships.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 18 | 地點共同分布評估完成 | Pass | time_collision_location_triple_diagnostics.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 19 | 稀疏程度完整診斷 | Pass | candidate_feature_quality.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 20 | 候選特徵及 K 事前凍結 | Pass | candidate_model_experiment_registry.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 21 | 平滑及轉換契約正確 | Pass | unit57_research_protocol.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 22 | T5 候選研究完成或據實受阻 | Pass | candidate_model_profiles.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 23 | T24 候選研究完成或據實受阻 | Pass | candidate_model_profiles.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 24 | C4 候選研究完成或據實受阻 | Pass | candidate_model_profiles.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 25 | TC20 候選研究完成或據實受阻 | Pass | candidate_model_profiles.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 26 | 分開分群交叉研究完成 | Pass | cross_view_matrices.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 27 | 未強制採用 K=3 | Pass | candidate_model_experiment_registry.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 28 | 全部候選模型結果保存 | Pass | candidate_model_profiles.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 29 | 內部群組區隔診斷完成 | Pass | candidate_model_metrics.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 30 | Subsample stability 完成 | Pass | candidate_subsample_stability.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 31 | 事故抽樣不確定性診斷完成 | Pass | candidate_accident_sampling_stability.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 32 | 年度模型未使用未來資料 | Pass | candidate_temporal_stability.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 33 | 年度分類穩定性完成 | Pass | candidate_temporal_stability.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 34 | 低事故數敏感度完成 | Pass | candidate_low_count_sensitivity.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 35 | 未平滑替代規格完成 | Pass | candidate_smoothing_sensitivity.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 36 | 擬合次數符合預定範圍 | Pass | unit57_fit_ledger.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 37 | 原生及共同特徵空間區分 | Pass | native_vs_common_silhouette.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 38 | 資訊保留矩陣完成 | Pass | information_retention_matrix.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 39 | 資訊損失可量化 | Pass | information_loss_comparison.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 40 | 同 K 模型比較正確 | Pass | information_loss_comparison.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 41 | 聯合資訊新增價值評估 | Pass | joint_marginal_information_diagnostics.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 42 | 未納入事故特徵比較 | Pass | withheld_feature_descriptions.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 43 | 外部比較範圍正確 | Pass | limited_external_scope.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 44 | 外部變數未用於選模 | Pass | candidate_model_shortlist.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 45 | 群組完整輪廓可解釋 | Pass | candidate_cluster_research_cards.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 46 | 未將事故時間解讀為出行目的 | Pass | interpretability_assessment.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 47 | YouBike-style研究設計比較完成 | Pass | youbike_design_comparison.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 48 | 側撞與深夜問題獲得實際回應 | Pass | original_cluster_narrative_audit.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 49 | 概念一致性及資訊損失並列評估 | Pass | information_loss_comparison.csv | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 50 | 後續研究成本評估完成 | Pass | research_cost_assessment.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 51 | 最終研究架構建議有證據支持 | Pass | unit57_final_recommendation.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 52 | 反對證據完整保留 | Pass | unit57_final_recommendation.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 53 | Finding 01–04 原範圍保持 | Pass | existing_findings_impact.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 54 | Finding 05、06 未正式核准 | Pass | unit57_student_decision_handoff.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 55 | 正式 Notebook 乾淨執行 | Pass | notebook_execution_analysis.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 56 | 獨立驗證完成 | Pass | unit57_independent_verification.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 57 | 人工測試完成 | Pass | unit57_synthetic_tests.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 58 | Checkpoint 及 manifest 完整 | Pass | latest_checkpoint.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 59 | PROJECT.md 正確更新 | Pass | PROJECT.md | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 60 | 未修改原正式分析資料 | Pass | protected_previous_artifacts.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 61 | 未替換正式主模型 | Pass | unit57_student_decision_handoff.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 62 | 未執行 Chapter 6 | Pass | chapter6_design_implications.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 63 | 未執行 Git 寫入 | Pass | git_final_state.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |
| 64 | 最終人工決策交接完整 | Pass | unit57_student_decision_handoff.json | 本地技術／授權範圍；非人工／自然群／假說驗證 |

技術Pass不等於原假說、自然類型、人工理解、教師／全組或Chapter5最終驗收。

### Git唯讀最終狀態

| branch | HEAD | cached_origin_main | stage | tracked_diff | Git_writes | live_remote_push | student_submission |
| --- | --- | --- | --- | --- | --- | --- | --- |
| main | c0a59f45f34db5063d17086596824d15761fbcee | c0a59f45f34db5063d17086596824d15761fbcee |  | ["econ-5166-student-kit/PROJECT.md"] | 0 | unverified; no fetch | VS Code review/stage/commit/push by student |

工作區完整狀態另存git_final_state；stage空、原main/HEAD/cached origin保持，只有PROJECT tracked diff與前序／本次untracked。無fetch/stage/commit/push/pull/reset/clean/換分支；cached ref不等於即時推送證據。

### 正式成果bytes及SHA-256

[完整delivery manifest](../finding/assets/taipei_clustering_design_reassessment/delivery_manifest.json)自排除且不含本敘述報告以避免循環；含每個模型參數、CSV/JSON/NPZ/PNG、程式、四Notebook／schema／PROJECT之bytes及SHA，非只目錄總hash。manifest自身SHA `95550b9290a49242ce1491697b9de320bc157e85675ba8cb0322ac419bf2efa2`。

| path | bytes | sha256 |
| --- | --- | --- |
| data/code/prepare_unit57_candidate_features.ipynb | 73534 | ab2e2709f11883e3a5c7b7445bd14fe004be25d3c4cce6f11ed189755952a819 |
| data/code/unit57_calendar_summary.py | 2282 | 3c0c1d7129b53dc8d0d58795e3f25877e5b0505dabd64ffafe0a7f2c5d369a45 |
| data/code/unit57_feature_preparation.py | 17645 | eaff7fe256cffde88f8307f190b928d47489fa1fa8d254c142aaae21a69808b9 |
| data/processed/unit57_calendar_observation_summary.csv | 139885 | 5e87045f049212f0394a76674ac3d098f6299bfbf2973765f26bb4091c79d95f |
| data/processed/unit57_calendar_observation_summary.schema.json | 881 | ccd384bf7cb57569b4cd289e745edefa83a7337bc71ced187d2494c6db3106bc |
| data/processed/unit57_calendar_observation_summary_documentation.ipynb | 33996 | e386dd97340c165ad4435439cd91f9230f27f86bd755e3ce0808db2fb3843a28 |
| data/processed/unit57_village_feature_counts.csv | 3382244 | f6d03c19cd1379e81eb6365d003c50fa5ec875c44d251137b5a727480e6b538a |
| data/processed/unit57_village_feature_counts.schema.json | 38124 | 196223d2cac95ac4ab9bd977014349c741e4e98113255abf1ad9243710abefd2 |
| data/processed/unit57_village_feature_counts_documentation.ipynb | 82404 | f258d0c69b09f2df1cb1ba8f647e39399a0648e31485da07a6430ab608eb666d |
| finding/assets/taipei_clustering_design_reassessment/01-concept.png | 125300 | 936258afa8aaa6aa76db61291d382394e0fce7eedceec191353a3ba2542f623f |
| finding/assets/taipei_clustering_design_reassessment/02-correlations.png | 279676 | 4e19c10eb14b746054d69cd72009b9f60172ab1e4e34566b5f6d9d2926802dc3 |
| finding/assets/taipei_clustering_design_reassessment/03-original-information.png | 197109 | de47a7b262cb8b4fb8a665179bd5a4c78ad956c604321754db9fc1e3201c47c1 |
| finding/assets/taipei_clustering_design_reassessment/04-hourly-original.png | 178620 | 7a3ee2242b0d06da89bd3165eb422cc502ec99564dfce12c8e805fd3c16f2b72 |
| finding/assets/taipei_clustering_design_reassessment/05-joint-original.png | 313645 | 46fabbc6a675573b64ea5ecc7f30a9d09badd78c4dc17cf2f695e36b3baf0899 |
| finding/assets/taipei_clustering_design_reassessment/06-location-joints.png | 154135 | a1d2ee57e10254e47169645a7586c6214fe2733c850f51b020706925be0424f3 |
| finding/assets/taipei_clustering_design_reassessment/07-sparsity.png | 146842 | 32ea1f3609b51d0d5cd3241fc1edbe03a439682d3b878145c79e15e480ad31aa |
| finding/assets/taipei_clustering_design_reassessment/08-T5-profiles.png | 299404 | 91850852535e68c9b38da2d4bd23dbcdc9f53bd5039787e274346f3d24c04724 |
| finding/assets/taipei_clustering_design_reassessment/09-T24-profiles.png | 427260 | 52e580a124c11d969c3005bbfbd71e3138736afe33c03b10e46f35809733d78c |
| finding/assets/taipei_clustering_design_reassessment/10-C4-profiles.png | 91252 | 14ff1aafa6b48e851f4df9e2d165aecd4ca8aedc0e477435da4528363685a019 |
| finding/assets/taipei_clustering_design_reassessment/11-TC20-profiles.png | 324841 | 1d37e2f4b42b87804f31927f72daaf32cff42dbf3d389ea1534ba1c75af2df13 |
| finding/assets/taipei_clustering_design_reassessment/12-native-diagnostics.png | 97663 | d2d499e655894d2efd332a53ecacdf9be3918df0128035bb50422dc126e3f4c1 |
| finding/assets/taipei_clustering_design_reassessment/13-reliability.png | 245383 | 374899e723c9b3f286972c5fc016f17ae511115443c1a6193e23de6a2943e724 |
| finding/assets/taipei_clustering_design_reassessment/14-annual.png | 130488 | 5497f90970f10f5d541b6e0bbd53f444b7a0a1cc663c7f07d503fe8cfc7999c1 |
| finding/assets/taipei_clustering_design_reassessment/15-sensitivity.png | 144144 | 864ea89600c629e0b90f4b78bc73284cbc4b777ea3c970f6d8bfbd9427429a23 |
| finding/assets/taipei_clustering_design_reassessment/16-crossviews.png | 129071 | e8227508a409ab34960eb602fdc0a81ead7a42b7222b12b886a5d40d007e5369 |
| finding/assets/taipei_clustering_design_reassessment/17-common-information.png | 86521 | 5b73c9b018633b7e4ce2448fa0c92423f6e78e8c52ee9e5052925347fb63d86d |
| finding/assets/taipei_clustering_design_reassessment/18-feature-loss.png | 123825 | 9bfa2598a7e9aba637702b19aff100bebe66cbbd4ecd7d53b331ee8f788b2ec8 |
| finding/assets/taipei_clustering_design_reassessment/19-joint-tradeoff.png | 127594 | 06d50ecf5dae14c40d3ec4a058c7e3010677a30f7103951adb20e3d5bbc4bb86 |
| finding/assets/taipei_clustering_design_reassessment/20-withheld.png | 158869 | c62b3f2df123896b5a4c383b0ff5ea3da64466715707eeced85bcf79fb61d82a |
| finding/assets/taipei_clustering_design_reassessment/21-external-core.png | 274943 | 423ce07ca5f7530d4abae016d93b9cf60413f734c11ac4a95466e221f75e29d1 |
| finding/assets/taipei_clustering_design_reassessment/22-external-burden.png | 247741 | 3d1d280ea4f91482c1cce3d3d01d5f0078321c16105ee8c618322e065ec6738b |
| finding/assets/taipei_clustering_design_reassessment/23-interpretability-cost.png | 120793 | d153d957c27d996fab866b0f028215e38d6c58338c64a7962ad1630ecc0f33cf |
| finding/assets/taipei_clustering_design_reassessment/24-decision.png | 145785 | 7d996f9ebc65c452af0f5198e2add2c08e3c2a4822c64423e75920920bc24ff8 |
| finding/assets/taipei_clustering_design_reassessment/accident_count_reconciliation.json | 1160 | 237a0d35c87a9216ebecbb0adff94ab0af4ac5015d083016e3e347f89aabe9a6 |
| finding/assets/taipei_clustering_design_reassessment/accident_level_availability.json | 1931 | 0662fa4c78780e6511e08c825875232e64adfe36fd0c971439961fbbc17979fe |
| finding/assets/taipei_clustering_design_reassessment/accident_resampled_counts_C4.npz | 48643 | 5f515e934adf73df046f6f39ccb03576f067bb886511091d2e5395e61246f86c |
| finding/assets/taipei_clustering_design_reassessment/accident_resampled_counts_T24.npz | 167503 | 5c22795db7fca234e5bfed032137e9d2ffd4949cc3ece61096297aa128a46ce6 |
| finding/assets/taipei_clustering_design_reassessment/accident_resampled_counts_T5.npz | 56322 | 06bad441f4a10e6cd0124c2d043903ba690432dec83d0bcf6a4c2381e60e6259 |
| finding/assets/taipei_clustering_design_reassessment/accident_resampled_counts_TC20.npz | 155635 | 8757d8d1ef93d30e9a798936cbdf764183b9c8eb557cda38848b1013cfee95cf |
| finding/assets/taipei_clustering_design_reassessment/analysis_variable_summary.json | 126148 | 71bb20f887a5afe3021b7fbb3dfc67c9c55113310ee33a84836500c24508efd3 |
| finding/assets/taipei_clustering_design_reassessment/calendar_observation_days.json | 852 | 89d23058d4fe521923809adbb72adba89f9c9493deb2f7ddcecaa19271d2d8e7 |
| finding/assets/taipei_clustering_design_reassessment/calendar_summary_binding.json | 238 | a801e34f888e969fdeca06732f415a313101cb0030e7798f2d4ba3f4690ca238 |
| finding/assets/taipei_clustering_design_reassessment/candidate_accident_sampling_memberships.csv.gz | 316272 | 6f2279dc478dbbdc1b2c44a7f04a6489978d92b8498dc8d2bbfadf3139c1b70b |
| finding/assets/taipei_clustering_design_reassessment/candidate_accident_sampling_stability.csv | 52180 | 9ff87cdb1a0f793f0b3c3aaa26a6d1b935269b6b4ed8b4d3d908af961dfd37f0 |
| finding/assets/taipei_clustering_design_reassessment/candidate_cluster_research_cards.json | 3745455 | 1624fd6dda0e350c9f7d38ad7d654eb6b809b7b361bf5daec2f4d36ab3d8ae11 |
| finding/assets/taipei_clustering_design_reassessment/candidate_feature_denominator_registry.csv | 78603 | 0c709e1a17389977a39af23b93542f0f50794a14bdbc8688dec44274915e5e52 |
| finding/assets/taipei_clustering_design_reassessment/candidate_feature_quality.csv | 5227 | 5126dcf4ba3f55252e1722559dbe8f6e4e6a88cb2d0e541a0d290bdeaff2ce5b |
| finding/assets/taipei_clustering_design_reassessment/candidate_feature_registry.json | 1111 | 0fe391e86438c625a1d90e003f44298283065c3e4fbbb5529ca6a7971fc30391 |
| finding/assets/taipei_clustering_design_reassessment/candidate_feature_sparsity.json | 19021 | 1b84ee57e8351b8fe2616176f9d6f4be8446c703f89755a8ad446405cf94832d |
| finding/assets/taipei_clustering_design_reassessment/candidate_full_hourly_profiles.csv | 101132 | def25541dff6c8b8b408a37902979c590357745a17b77b76309fa8304a19da5a |
| finding/assets/taipei_clustering_design_reassessment/candidate_low_count_sensitivity.csv | 222363 | 4a0734961c50dc251f7e83835dd8b376647fdaeb06eb70d85a9b9994bdd298d5 |
| finding/assets/taipei_clustering_design_reassessment/candidate_model_assignments.csv | 1008762 | aafd1b22fd6d21cbe524f1ba3db8853f001817bd8c1ce47d73353188848e95f7 |
| finding/assets/taipei_clustering_design_reassessment/candidate_model_experiment_registry.json | 146930 | 38a0038ae3ac773f2528ef46d7da3b32597ce83faa7ca6145074bebb8183f7f0 |
| finding/assets/taipei_clustering_design_reassessment/candidate_model_metrics.csv | 6342 | 4b2b67bd339b28fda56e4c69e2008d68b93068e5ff2f1555d5c4c415ded40885 |
| finding/assets/taipei_clustering_design_reassessment/candidate_model_profiles.json | 3087420 | 7089884b707c0f74b9f198d7ff85a99fb5611688ae40a10940ec00e6384f55f3 |
| finding/assets/taipei_clustering_design_reassessment/candidate_model_shortlist.json | 17950 | 2500cd6c620006dec259b48bb4639f6153c9f247551b3fe402905706b578498c |
| finding/assets/taipei_clustering_design_reassessment/candidate_overview.csv | 2336 | acb6fbca5a38d87fb2ebeee9ef630f74eb43c0a4403a5ca51f53958fd02984fb |
| finding/assets/taipei_clustering_design_reassessment/candidate_representative_boundary_cases.csv | 21567 | efe4e3b18c41e112157f9381cf0724a9e306de915e7a1b1b1368265e3f5bd79e |
| finding/assets/taipei_clustering_design_reassessment/candidate_smoothing_sensitivity.csv | 2689 | 2ea174a1a82822629f88c0ef72802247f74b479eaabf73d014fa272426584eb2 |
| finding/assets/taipei_clustering_design_reassessment/candidate_subsample_memberships.csv.gz | 378958 | 3988053b698e483e7abcafe7baf79015df9a1f5bfe389b2fc8685f0459c5ae99 |
| finding/assets/taipei_clustering_design_reassessment/candidate_subsample_stability.csv | 68755 | a5791e499f586077cb1e0fd12dc3ec893525c239e1854077a33dcf860182eed9 |
| finding/assets/taipei_clustering_design_reassessment/candidate_temporal_stability.json | 532080 | 41636a03cdf0fd4374930597738f04bb88c25e88f706b7ea1f3e7f5086ddb12a |
| finding/assets/taipei_clustering_design_reassessment/candidate_village_reliability.csv | 377149 | 5ad3385cd0e2b8fd3a9d776ea0d81c0012e93acabd8c0f24d4191b9692733357 |
| finding/assets/taipei_clustering_design_reassessment/chapter6_design_implications.json | 479 | 7475c4033ded6034ed131efe39a5d0aef64843a1b053c25d0f36e44673895cf3 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_accident_data_verified.json | 811 | 1916caa0eff18f0a6d51d9688f9cd3b7383c12745805c415eb025bd21bcaaea9 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_candidate_contract_frozen.json | 874 | 7a0d4d6e87ee0f4cd8c02415e5975a1f5bfcfa5387bab3c98eb08b200fd90b50 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_crossview_external_recommendation_complete.json | 1183 | 4eef7c2319af61f6973b24cab1a97f12117c0bd5db6e99fafe85ac7499f3293d |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_delivery_synthesis_prepared.json | 929 | e064b4f04842da10e11147d17ceacebdbfbd864c43f0d880744d408e975e88e7 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_event_intermediate_isolated.json | 894 | 8c23cdfbd7b6b019e131fb44ba96a942660b32371041ca88898a0f78e7a41fc2 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_annual_C4.json | 532 | 8754355585a26d298c6b8a7e0c145c9326e46b3a0eb2c072f08a937cd750d1d9 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_annual_T24.json | 535 | 70dfc9a714b8e9263bea17d6fa0af9aeaacf33b0abc032281d6c7eb3874a8bd1 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_annual_T5.json | 532 | 43ad9bb35d894e118fd2207ff939250247ad9fa2229fa7bb7d185fe7c27cb236 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_annual_TC20.json | 538 | c5033685bce4d2ff5dc949aec071f29a569d74e6ee8328d54693de639b3e564d |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_raw_C4.json | 523 | 4d703a74f924ea4c7579e7135e32d3f69d80eb1609891df2fdea04e8e4690468 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_raw_T24.json | 526 | a204891ecacdb9ac54d8ef13e83237d4df979298151fdef40c3017730e78c51c |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_raw_T5.json | 523 | aa5559e7b58661610be156f4bbdc1fa5a3781bbfc989a3db43af09a0c272c0c2 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_raw_TC20.json | 529 | b1350dbcd9fd1661097f9674d7c9e7fdf59abe4f4931009131aa418096bea4bf |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_subsample_C4.json | 541 | 13cb93d2ffbc569f1b95799cde6920bd9de20c1b9f3cd7c6baa9c8c4a32a0cdb |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_subsample_T24.json | 544 | 32b1ded6b6d6e9342a32f366e30b7ca87a855dda6f306532a64b60bf7c148550 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_subsample_T5.json | 541 | 548e7e6c461dfebbd555ab375b61d2f6dff83e021a737e7bb044720fe480a2fe |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_fits_subsample_TC20.json | 547 | 3ca8de8f73cf3cf8a7136accfca31b50a92ea4b23b93d01e49c60725399ad7c6 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_joint_features_built.json | 974 | 22a40f15cdfce5ea50b314744633cdb74affaed088d060f410d4672f279cbdbd |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_original_audit_complete.json | 880 | 4eced183091ee85a72f6ff19b5d27fdb609ab453285150053a754247c5cf8cb9 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_preflight.json | 748 | 19af8a51c487be1c77f1195d2801b0fe09f91de58e756676d3fb76285f6a78ad |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_primary_models_complete.json | 509 | c4353e9fbd9b67e224cd43d77ecbcd77eafce1ed3939e4eadcfd8a783a484e6b |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_reliability_C4.json | 558 | 1aca45e8c483dde1bac28d85b70e06f8d7d227460988efb71349040a7f04a8d5 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_reliability_information_shortlist_frozen.json | 1963 | c9ce12276308b082b5e618e2a01ded0418be86e364bd66a908fb44fe21f29d5e |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_reliability_T24.json | 561 | fb20c4be7da6d4e21b102443f131fa87c58799afead9948a82885acb7cd84b21 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_reliability_T5.json | 558 | 8b81494afe31dfd668395356f39c87ec953b555de7e295a9eb9f65cfc1c83132 |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_reliability_TC20.json | 564 | 57d01d32810e4bb0fe3ec56fe1c3307f56b07c524eff92a619110de4911c46ee |
| finding/assets/taipei_clustering_design_reassessment/checkpoint_unit57_complete.json | 1192 | 37a9a43c5c08152113397a4fa75ae166d90178b3dd49cb4a51993d99988ac596 |
| finding/assets/taipei_clustering_design_reassessment/collision_composition_profiles.csv | 154669 | f90f67f311dd6568ab06d3c843466370d2d4805130f8e5c41b737ee03de240a6 |
| finding/assets/taipei_clustering_design_reassessment/collision_group_summary.csv | 1262 | 14650b930d98716a8ad0ee16eee90a0b2f19b87b3fd6280cebbd6471600b4673 |
| finding/assets/taipei_clustering_design_reassessment/collision_location_joint_profiles.csv | 255544 | 72eee5501b5f028884169d1633d8354c1523f9e6ef532f2fb7bf3311a5a3e97c |
| finding/assets/taipei_clustering_design_reassessment/common_evaluation_arrays.npz | 208553 | 794deeba73581b37b5e9f9ba2565994564b22801b564d3516bd5cfbf91353d90 |
| finding/assets/taipei_clustering_design_reassessment/common_evaluation_space_registry.json | 9957 | 13b3d90d62046a3b028965102fac29f1e0eab75c10120a80b67d941727450145 |
| finding/assets/taipei_clustering_design_reassessment/conceptual_coherence_registry.json | 2752 | 929e6801d556df03e87ac6f3d2b5ae1c49ab4ae44e928e42373963f7c4a8eb66 |
| finding/assets/taipei_clustering_design_reassessment/conditional_accident_relationships.csv | 48991 | 13ad0c4a9f0ff4543d5109f545768ba67163941d299c66d40a87d2ca740a0d7f |
| finding/assets/taipei_clustering_design_reassessment/cross_view_comparison.csv | 3386 | 43035cacb17f63243105d2908a69d132a6181d791fb199cd92b2eda9157deac8 |
| finding/assets/taipei_clustering_design_reassessment/cross_view_matrices.json | 34802 | 638dd0ee1e5f1e12e3732738514e914ce60b0e189efdda703804bc0db1640a56 |
| finding/assets/taipei_clustering_design_reassessment/environment_versions.json | 276 | 3b91fd68c8f21c8daece1023a8bc48cfc27a8406a46f2e0bc0aa23b8e6af19b1 |
| finding/assets/taipei_clustering_design_reassessment/event_intermediate_storage_migration.json | 585 | d2edc0b30d1b9656044359495ac61b56052e54e2cfbf166bc2bf9a7ba8a49923 |
| finding/assets/taipei_clustering_design_reassessment/execution_readiness.json | 565 | c80e2adc5446f37f15bc9f2771a6b0267add9e637a63d1cd29255cdebf7f466e |
| finding/assets/taipei_clustering_design_reassessment/existing_findings_impact.json | 2041 | 0b2b4a7856a37b482d94f72efadc33ffb3c69fe69292f273ab442c1ed44c0710 |
| finding/assets/taipei_clustering_design_reassessment/existing_research_impact.json | 1648 | b17d726a0edf6e7dfa9954df26cd83536818b6bd1b6c35de2c333debb1707a21 |
| finding/assets/taipei_clustering_design_reassessment/feature_level_information_retention.csv | 222674 | f82d981d46fba12e40f8d71e1386077fbcb6951f459afd6fb14e2d9e3d63c476 |
| finding/assets/taipei_clustering_design_reassessment/figure_manifest.json | 13989 | 98c8a826c5bb5254b22354766bb587a0816240abdec645fb10e6f6207921dba0 |
| finding/assets/taipei_clustering_design_reassessment/final_delivery_audit.json | 810 | 5fa09ce2fec01e85c6515915f34c0c160ca327eb9935371bc5f0efa6440f77d7 |
| finding/assets/taipei_clustering_design_reassessment/git_final_state.json | 105802 | d37afd0efa649ba37fa7bf555f0d51c30f55a4e858c9a756b01cef8b03057a7a |
| finding/assets/taipei_clustering_design_reassessment/information_loss_comparison.csv | 20497 | 7247eb0d6d9ed1a014df6d1a7ccebf93584c52f8bc8dbe9316d4a29359f4a91b |
| finding/assets/taipei_clustering_design_reassessment/information_retention_matrix.csv | 27621 | 5822be0b56643a3207ff32bb896577d11377f6edf7d797c9ce114f279fe9c023 |
| finding/assets/taipei_clustering_design_reassessment/interpretability_assessment.csv | 1271 | 4fa05a3b478d7df85a16e38a3651fbc63fcc013c2e2ddc71865d2f49f56df9e9 |
| finding/assets/taipei_clustering_design_reassessment/interpretability_assessment.json | 15405 | aaa98aff860aa2c1eabf2f16f015bb8bb57033c536dc3845687e40240fe97ce0 |
| finding/assets/taipei_clustering_design_reassessment/joint_group_summary.csv | 3909 | d60a8b04c8d078d3abbce3e86fe8ece45fffdec56c58f4759d1705eadc922cc5 |
| finding/assets/taipei_clustering_design_reassessment/joint_marginal_information_diagnostics.csv | 39349 | 0bc86fb1072dccad951f0744ba990d1d3586fd65a0f2c5cda0fa291b489d15a5 |
| finding/assets/taipei_clustering_design_reassessment/latest_checkpoint.json | 260 | 5625002f076b06528b80b9bfd543ae145b882932838485e2934942a8050649e2 |
| finding/assets/taipei_clustering_design_reassessment/limited_external_descriptive_statistics.csv | 21837 | 591a258fe3bbd19346226de1ad0f0d22b5cf6e9283ac9fd2431403c9cb02da80 |
| finding/assets/taipei_clustering_design_reassessment/limited_external_distributions.json | 641929 | a8fa2bf5f1b08579a1dd187d5cc05e0db6a1d7779c7f7bbf343c8375ac16dae7 |
| finding/assets/taipei_clustering_design_reassessment/limited_external_pairwise_effects.csv | 20737 | 1874feb18fe81248e042e6ec40cf8c9d690698a64c9a9c81b3da8f3b68a17f5a |
| finding/assets/taipei_clustering_design_reassessment/limited_external_scope.json | 876 | f330313af2fbb081be6d5a2bcee8cfcec5a880d464d0ccb16dcb1e5785f4f834 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-main.json | 12335 | 3ee24b3f58e0123a7d7ed94cf3e7be13c6034fc6377df58cd4fc26da9d46baf2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-raw.json | 12335 | 623b6e4c09ddeb0f4d0afe32a1e0f0d925bcb3c3d7d83a641c45b57d95561d3f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub01.json | 10151 | 8d7e32719316904f37b99f130c9cb05de0836e4799f8330ea1d2c6fa1d64edae |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub02.json | 10152 | 453f54c127bf545713226865b2a461a18f49e592cd1b8917bee9a0e4c52bf3af |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub03.json | 10155 | a842b132842bd15132e6e8e2969f2abecd772ff36cde9ffc2e33b7e07e751654 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub04.json | 10149 | cafbbf695622b01bd59d3bb12e25ee07a14825e512c1be2ce5e155545bad502d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub05.json | 10152 | 8bc362df5f345ca7ee30c96af8db646097a8b327ba7e46a080fdacb85c3f7b45 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub06.json | 10154 | ace36f3ea4886e284c94166bfaa40b67473f2ba5baf671f37806c627fd86a354 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub07.json | 10150 | 384a2c0813c47e10085184484d2c20458b0fffa7ae7efac21f0e2ca5e1d14ad5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub08.json | 10151 | 9fe9adf6e614030c0a8d23ab69190c82d2b54f9634725989fcc5e8c0f0b32c7d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub09.json | 10152 | bbd1a62659789b5c7c6538bab5477a6517d251db03ff02d2b11124c94e3faf74 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub10.json | 10150 | c9675c07e6c2fe422bc6a9abff1d12146684a84ec2dfd8424888abab1059a8ec |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub11.json | 10154 | 3848dde556d339c46ef69ead03a000b6ec00f78ebbf373faee3596d6973c0405 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub12.json | 10153 | 1f1414905bb6565f201a7d7fb7ccf640f57fedc836a76a1fa3d94655175ca766 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub13.json | 10149 | 87a5d974ee235118024d4e90d987911ca2fb896dcc1745353a41e03bcee8268e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub14.json | 10153 | 447077d93507a472fe80ddfd6369a42b9eda88ce666510bdc6d219049082318f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub15.json | 10153 | 9f2305d60b13f636105def33eb4b23c618b55e26132aa635373f5c8f8d969144 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub16.json | 10151 | 6444151eeced3ddab6404b35b5ba6cb9be0c8d306b57b1ab8e431a997211e882 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub17.json | 10152 | 823751a0ae439e9146ca8d0481a7c94529a7fe2dfc6454a7463e47ee6ffab692 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub18.json | 10149 | 15e3cddb25f9907e451cd90d2f499b3c55aa451e7494c5f94805199a0cfe6df7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub19.json | 10149 | df8a0ebb54eb35943f36b9ef111d6c76b5ac944db4b6c315a79de8bc446bcd9f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub20.json | 10151 | e564927a00476d42614331463d942b608434efa84a9f1d62bb0fb5791903c1b4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub21.json | 10151 | bb2bec58de7f08974e9b8805e953db8350312a13732df5c31fd3791f7722242c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub22.json | 10149 | 6a874fa9560486a0aa5a350949a96410e4e9fa096758cd5ef112462079e1ae89 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub23.json | 10151 | 64a7314cfff1636c03ba4ce956381d300c3e04cd5e569659a47c3cf3b6e27501 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub24.json | 10146 | 6be1e69b11a2ea0c3a548508c3fb9928f6bed3ebdb9676949624a3fedb73dc57 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub25.json | 10151 | 26130fa216032b99ead580877dc580cf9f2eb1a72c49079d286293869eefd271 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub26.json | 10149 | 551569e07074417db34d345f2b789382c6a3e0affe2ee658a4d026ca2ef18122 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub27.json | 10149 | e5b13b1f571554a5cae8b50e5eda88381ab3d2cdc7029b45ee601637d896a31d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub28.json | 10152 | c6082a69b43237bb6cc49e051acfd4aeaff3de76fc63514471654996c310e9ff |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub29.json | 10152 | 891ce1190cfc99ca0ceab42389f9c19bf72629dd5b73b59da981058e42c8f20d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-sub30.json | 10151 | 67a82f28e6666ae0952f9fab370daccc71f131aae43c8f3ba1300fdff7cf2232 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K2-year2024.json | 12331 | aa1e6e6c53be5e96181ad4b87331f49e22eb05ae44f7844201c282e3bd569df2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-main.json | 12454 | 409262ca4e6b0a606fc758f1e55db9c752f80418481088a985428535fca374ad |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-raw.json | 12449 | f6006515d6ee594b55cf042e195097a5c00e6228523381caca03e827f250e32c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub01.json | 10268 | 1cf0ae20cdc2a4e5961ccaf9b620f3e195260d0e55a177cc1c3bfcca0837d83c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub02.json | 10270 | 64eb9a6229d730e01df6d1a3ac31665a4f467323d11323471d971afa426aae3f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub03.json | 10272 | 76f94528cce0bf20746a26283881808d37e6d4c3ab26e32edea379ae43834896 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub04.json | 10268 | e36bfc191e8170453400a6b4820eaa3917152e7a0a8ba7760bf998be81a5d3ee |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub05.json | 10267 | faca5525db44c7ad442bd30d837b1baa0ce9cbc47e772c22a5f028555038738d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub06.json | 10266 | ae4648cabc77ef277917298914fbc999f5468cddad5d67861104b18e5314f759 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub07.json | 10268 | c2561211631caa098e81affd7cd91525d62228283e5bcb9092df2735161c7fa6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub08.json | 10266 | 4e2eab6a16fdcc39034067227f20fc5a4203ca6db587eea32f3cbb4e10674047 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub09.json | 10266 | 71806242d740819b3be5ad02baf3a675e54130d148748dcc6422876bf2aeb5d8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub10.json | 10268 | c5534fccab0a5f50f2272df793d7e79fc44eaf961fc8a7df7fc26aeb46ae8810 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub11.json | 10266 | 0a041dcdf4bfb4f508cb41b717f229e5dcf64e156f6fe5be0970b58a391764c6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub12.json | 10266 | 41b60b58003bcca5e8726ba9ffd39320c6accc07c9067423bd79c65ddeb6912d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub13.json | 10264 | 85f3ecb3acec0df7bf56c85e7bf06ba93aebcbfb8d93991599693ada38840a3f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub14.json | 10269 | b1698cc769a54852b53bbab9ee6dac058a48edec3177612dfbfcc93ac1b35433 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub15.json | 10270 | a7f9a97a98102dfd26de58a088ee218ded6f1caa2af3bbf4f755513ede6b93be |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub16.json | 10269 | 9334413ea4afa71c1a9b522b3921b7d2cf6daf636506aeac736e9c75c7a1493f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub17.json | 10267 | 957a61a914c3acb9b87895125447cdb7c4f7371062599918232ddcce4f06c097 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub18.json | 10269 | e725b96659c32620078e80b1876de1e060eb2ee67ed8afff6ed168aaf01683eb |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub19.json | 10266 | 2bd27724ef30a49ebc0f6fcd1ceac3f311592aa4fed6f843cf08198a07b82261 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub20.json | 10272 | 623e3a1564d5fd62d7f186865ec8010ac774b95ca18e4d1ef3a4e6bb7639c4d2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub21.json | 10268 | c9b9c164bb239289d0de42abc4907e342d0b3ec7581f369b8ae070fd96162e9d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub22.json | 10264 | f81c4b691acc24f1d830fdae7bd1725f5e6a4e8b2c67ba503c0086b48c814d8c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub23.json | 10268 | 6c21dacd65f4e0259b0962b40649e67eecd3c301582a6f0d7a99c1d8829a4ade |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub24.json | 10269 | 47ef16603d03c05a6badce67bae1f01bce03fdc484d565b24aac3ec99f48106c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub25.json | 10264 | 59cd6e11170b1a299db3020f46c169cfe72b869e84f3c1a37eb22e12b552eb49 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub26.json | 10267 | 80336094206f16029f1122efeb0cc5372e89d96b5c752949e76d8b11db4b4cd5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub27.json | 10268 | c464bbb19209599b239e2fbd50747e3ab88223ff176e45143f8422f09481731c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub28.json | 10265 | 263f6767be159dd4b3cafca42e7a9d139b35ba5a82ebebc60d90106e5d888891 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub29.json | 10269 | 56fa12d1e403fb2b97ffe20665fce36d47f81b18633e0d1cc3ddfcd01b374948 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-sub30.json | 10265 | a73f13ae8862b2e6beac3059a7db4d7d37f7312c969f9f01e9afc2472d8cbefc |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K3-year2024.json | 12447 | f97a9df11b214645e92cc838fb1fd94b610181c22e0286cabc499e185a6c2128 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-main.json | 12573 | 39dc0e77cf812bb2477f0262b4726cad24dfffe6a74b2598c9008976cf72c484 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-raw.json | 12570 | fa64945842de7f57501476339b28346749964dc3d184356a615108e803e4cc27 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub01.json | 10385 | c91ca4187b6fb1ea3123f6b41c61e5f0c7011d1fa90e115303d493f3f749abc8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub02.json | 10384 | d428b2a13df15b7275dbf12aba71fb7cba59ea1f24631defed044196cd3a1b81 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub03.json | 10387 | 6dd28ff019a8e75078b13839057374511e0afd5de861f578cf0e1b54a0001dbf |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub04.json | 10386 | 48fb44f8e979b280659d1b484d7dbbd86ebc50a70a284c0ac33742ba4aaa79b2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub05.json | 10388 | 848a9af1e212f09e3f38aa1caad99444fba7ad6c63d15111c587cdc56a60f5d6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub06.json | 10388 | 7a0b928ef562b4dc20476625b815e10d427d82352c203f6f5a2ae9a5bc226fc4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub07.json | 10386 | 96383848a52ae1ba984eb64cb68c9c54ecb84ba07bebf05a787ea5157fcb5a6a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub08.json | 10380 | 9696a8309d8220f16d5e51764e5646a6210192894ad16077c4520f577011d4a2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub09.json | 10389 | 7b9832c37f59f71f9a022e5e00a82e25d6af8a4c86c787bddc6045b4066868fb |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub10.json | 10386 | e7b7a9112c7be46750b4b5ad0283a830cd16f2f0aa53aa6d081f178ff89c30e9 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub11.json | 10384 | bf58fbd3145efe9278c1a05ed533c769a26fdb20532a653860cd242235849787 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub12.json | 10385 | 174ad32c3eb5b2aba8f64ac848c7ed5a51d2544f7fb8121cf36169dac0ed4688 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub13.json | 10381 | b4feea47120a2f4d95ed364567865598805c35784b14f11935d9064bf93592de |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub14.json | 10385 | 7e40946e247491775254b1bf87f56ea759a9a3be1712647aa1e732acbd2bd214 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub15.json | 10386 | f136513afe72e40ee1e6fe684822c31b99da26f7326b294168fa829f28fe20b8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub16.json | 10389 | 64b00c6226b56a843aff1fdefdbe282d071959aafba01063d26689420abe7893 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub17.json | 10387 | d8c70253456f6336e69311582baf8276200a75c35b829a3175b11a352eba2e15 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub18.json | 10386 | 4fbbd5292d6483f4b39d4d060c62ce614bc45cbd25e6b77028e110a35be34b0c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub19.json | 10382 | d03971b985e5281f6ea36a96ae66acbf3eb9331c1f5f88914486b644d5bd2903 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub20.json | 10386 | bd41ceaf5229ef708dda4f367f580d221218a3895ee281bfad208408152ec6fc |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub21.json | 10387 | 7b9d45e32f7f8e13e126404b2c0c2086c2d8e65492efba51dd9a823c4957d786 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub22.json | 10384 | c9016e9feb2852e9089a6b717658dcf6f416718edc188a1db90647db1d82429d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub23.json | 10388 | 7538291d97c4b307421c3c72810a435c0cb8529daa495fd067770f6ac205837c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub24.json | 10390 | 40c7de1f621007172eef902495748a51ea1aa8a19d50eda6a3cafad8066f1ce5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub25.json | 10385 | a9ec22591a19bcd5e48cb9953a17b2b9df44e91193950c5001cac0b6025f572c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub26.json | 10385 | 70da111085f4251de015eb5bd3842201b0fb5bd420d1fd7a28d8a5581e04c74e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub27.json | 10387 | e709586d20369fc337e5e2a0899f4659b55ed65ed416c80c8154855d97818f8d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub28.json | 10381 | 8009eb238c14306d3b5b2a1384dbe66e3376db08eb49ce4b256129d1ad3ab6cf |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub29.json | 10383 | e72eaa6450ec5282a2b4e65d8928b6f4043d5fd8f449fc1f3157152c15b2d8a6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-sub30.json | 10386 | aaed978c359a13d44da0aae15f2183750998028b630548c0a103ba636f743b19 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-C4-K4-year2024.json | 12567 | 38fe3adbd9c2a231044a5b29c555667a19c5c87f73fd686dd17ecab5b9bc000a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-main.json | 13925 | 05a3809ab0e9a1dbac7e3fe0f17ea3b617f50f3a558a474e749b16a19f4d3f2f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-raw.json | 13927 | 597ad1febe4b8eeabd6c4eef3635c8fe3101db1e6e2da277884079f2726f6704 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub01.json | 11739 | 01af6082090f9c27866f1ddd03849d5380cc8efce948a9d219eafd797c95837e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub02.json | 11735 | 99e94597d2b4063682c45b122f5d305ef2baf8f82a9054be4eb10a1c56a6f74b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub03.json | 11737 | 9167a446c3a75cdc60a757e0d17d97bf1402ec617e2e01de270c82ba10904107 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub04.json | 11734 | 02ab9654b1c6c7fa56e277f799c95fbda0f8d4e31f32188ccd7ed7a3dbf07d38 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub05.json | 11729 | c95acb58fe833f4c3ad62e176f37b90fac7bbc74a3172d98ab4e66c1524563ff |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub06.json | 11743 | 4a3511dc2cc3a0aa73d83226ad81b84a8228ab0aeeccccea06e7a3846d928034 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub07.json | 11740 | bb6608f897a4ca694fdfb10f9359554ba7f56fbd2ee1312eec2d3330a62d779a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub08.json | 11738 | e058b21f4a164a53ff25c36c88bf8300c6f3c8e01ed08d8f5f478d5994de72f4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub09.json | 11742 | f9b3e17cce1dd5e6bace284a03504e678908f055221d124f085519de97a3e938 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub10.json | 11738 | 9362d4e2eedcdc10637ccf185a2ff17241b6a74eb3a513c1949e1e25872ca02e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub11.json | 11739 | 15bd7b5bf14b15d9a1100edeccc2119900bdd93affd1145e6eb5eff591611e80 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub12.json | 11741 | 7b9c7ac62b9db1904f3db49b97d2c7aadf7f22a66d6c8e778aac5d9b075c6dc7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub13.json | 11743 | c3d15f2895a44dbbf428209b5fb43ca1f3a33f631ac3bd4a0953cf9522a9249b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub14.json | 11734 | 136af03245a45ad682eb9519564e7a21066285615c3a13b99ebf3f237f5cf2ed |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub15.json | 11738 | 657ae0742886f592b4abbd6cd0b9bdc0086d90cec77503013fc0a372f20c1888 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub16.json | 11729 | 5503c6a4c81bc87ea35d7f12627bf57141f2aaae3f061f902614ece6f07f23dd |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub17.json | 11738 | 594f1d218692bd94b4d070568e35f37961b039a5264a2dc0b0d9e29cc51b3df3 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub18.json | 11739 | a564d75cb9df4e5957b91aaa919a3eb4d2fe74c87f600472a99abfd234b358d4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub19.json | 11743 | f343cdfbd108ba7154a71542bb33d81d05dd34d40c0818f02e8e445b8df3c52d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub20.json | 11741 | 1ff35f341d15c17678ddf9224b31411cd551a7089b6e01fbd6bf43f8c8a7f44d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub21.json | 11728 | 32a1e5e3bb172a9b81a969ed77659e8479f532dcbe2c88c86bf4dd83df19f0b8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub22.json | 11738 | 6935d4321f57732cbed4407361c45f6a992d18d2824f7d6ed76857aee8c5804c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub23.json | 11731 | 2ff5b1d942b54ff4a675a7d94c3f4d10b6f9b1132b954635a66214b14a630aa6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub24.json | 11738 | c24d2e9e864805247bd8b7ab2c9ba010ba586ca89b09a5ad88125e9166e1b416 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub25.json | 11736 | 8184ad6c57c5015315a96a5b20a384f5fcef5acfc4b41809476fcd3b51e43366 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub26.json | 11738 | 9bc7018dc23534a15ddec991d8023348c39eb761fed2de9dcb2d4bd42fe39fe8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub27.json | 11740 | 63c9af6d99ee44cff5c2fcad173f65c45d848d0f237527e27e502e228c405a7b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub28.json | 11745 | 1d5ce2b1970722bf4592dac3561f40859a891de3d1886329947b23bdee22ac0e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub29.json | 11736 | 32c3f934a7e92d789a2e8c179dc8e68fef054f651c4a83dfa29ce10b60f44806 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-sub30.json | 11741 | 8868340757d54704ff8193495a50b60074ef2a125ec7118607b5b7a6f35ba9ee |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K2-year2024.json | 13926 | 04b72ac742b5f5eb854aae87ea8a8d5287b6ca466b8a789415308226ac41392b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-main.json | 14580 | 50026d86622df934425a2260d98113b6d5ec452dc27845871c557d89d0451766 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-raw.json | 14600 | 7892e11f2bc26a0f38d05cc84074bcd71b452f228351f9d549c9e1cf1bb79a71 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub01.json | 12386 | eac30050d1fe5e20308414554bc23ae9ba9651d4b41ba81455e7299744157d8a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub02.json | 12386 | c63e17236676d96ccbd6f694c802564a4d983e9efdcbf2dd3845a548f60f6b84 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub03.json | 12391 | 44e1c22f995aa65ae26bfd06f3ded263a73c328a114fc5826c8b197702607918 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub04.json | 12386 | 788de80089523ce87bd7bfcc0684e7b763c98094ea70a23fa9c548d31221e668 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub05.json | 12397 | 0e5b8fb5719655c689209254450a1a50b6bbc0fc0147ec4a584f5e5c1562734e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub06.json | 12389 | 9b31175dd8ec24cc9e17bea3455f739d811f3f679bbf5a551685dc40ab433647 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub07.json | 12389 | 376c8121725e85c26f3508c0b21213457170cb798e9186553b887a5e1d3fff4e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub08.json | 12390 | 75b73488452430e7eb40bbef0a64b64af8b183421bdb5dc6cddc55603174b55c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub09.json | 12394 | 4eb6c62d7f673abb77c89421c0c86d834784fb2888e021361bd0608a496b6fd4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub10.json | 12388 | dd405bb59463564cd850bc63a71b941ab329245938c3ec36464bce58530349f7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub11.json | 12397 | 312cafb1c8de408e18afeac0186a977df079f89b447d26d7cc7dffcb4a1733a6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub12.json | 12390 | 394e567118406b89242d9bb72fb28b079084c93950cd32dd352c05438f1acd26 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub13.json | 12393 | 610291c49cbefcabedb11da5be6fbaaf0eece4f985aa5a3a982f5d8fb05dd0e0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub14.json | 12391 | ce5d3ae9ddd0780eecb2067785fd1ddaeee73e31a043c873d97bfb061429954f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub15.json | 12389 | 7cacabbc1da2aedbe086ccc29571cee4c0d4cfaaf35f2681395e5eb0f3c36fde |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub16.json | 12392 | fc50f67004cdae632d38d62aa4cb287ba9895ad9797bcf2d1ddf3f8619ed17bd |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub17.json | 12390 | 5aefb46c071223bd0da9d65d99a991f588a2d64e24f1d4bc59300c27ca686629 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub18.json | 12392 | 9b834a9df8ce4a5f46a99e2f02a6efd49a9bb17f14d7323ba41849b7bd2306bc |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub19.json | 12391 | bf2daaf29679ac5216ee32be255f5b8bddc0c674d558985f5ea83e024e94a4e6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub20.json | 12388 | 978e9196b163c956d1bb4483e5f4fd65049774a7f13851470ee395807c92e6d2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub21.json | 12392 | df86f9060875427dd24bfa279401d495141c9c006397bf332e4763b136e103f1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub22.json | 12387 | f7d713d2c1a6594507031a5aea701bbcd3e0ca56b392af8bab2b949041b6fdf4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub23.json | 12383 | f2a77cf1c39e7c8a0ee35085e2fd9ac6e942e519e06a3db1a97dc8b9b094369a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub24.json | 12400 | 7ea0bbc8fc92ed61205b84d7898ac70db3e2e06a19f344496d28b72708ae9697 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub25.json | 12392 | b095c24b862f8729c446c1b998ffbd155b129c11be49406dd6e867c4aef944b5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub26.json | 12377 | ed7159f114d24f7c782d90fe49c4f1a44fe9efc4b4abc35eb4cd7f80384c5667 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub27.json | 12391 | d27c8938f871cd02ac148cc28c6601fb7d3e74d81aef8f782c75b488dba9265a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub28.json | 12387 | b6f1cc9f710c40380fc0271e4af07405b6e15d4fc884ecbd1f222be2debfeb50 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub29.json | 12388 | 375a03edc831a2cbd6cbefc9e4d7c083d1538960fff4f0f5bbdd2172ae46bcd5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-sub30.json | 12392 | 220ef8ea73757be8e88fa4d00f05df7e98b269d622aa103fab5894481ce660d7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K3-year2024.json | 14570 | c4cfdbe6224268b3b312155293a2b8ece313253a6bf67a1c782b652aff7c9e1a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-main.json | 15227 | 8502fcb9f963d52e4e8aaf30363cf6d4142ddbe9686a00c1d0f64c79b0ff9e2e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-raw.json | 15235 | 8d16944b39acc46d24698a7e5249008bd2917f4d6051d453971e5e44087969b4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub01.json | 13041 | 6ae9452cd77ab0e4be5b5f71f4f08082bee75c786ccfe05aef7f39951577fce0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub02.json | 13048 | 64d532110a77e0139a36fd67073930b59631dc4fd06ca97d9017ab377f8c9284 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub03.json | 13048 | 4665dae818f7e45fc683d7de2f0a0e85023d6f6968f88a0e833b08663e70f993 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub04.json | 13051 | c90ded10503885b67c43c453bdc0ffd849d0e2a683fcfff17616569e6c26f1d9 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub05.json | 13041 | 0b3b31f20f843a677c5ccef696ba77fac33e550db6cade5c9f742fec14d8c7ad |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub06.json | 13050 | 720ea82ee235ff0066f38f58c544d567c92c746d1f0e1d9ab24476003665debd |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub07.json | 13040 | 99a9b8d0fa667a2b5e4ba01685e17f541c8b7d372a2df410252487e8d61c1abb |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub08.json | 13040 | b4d07ab62a2e582ebc32799af9554ee705798c77d2fdfd258d5352f853ebb347 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub09.json | 13053 | 57024d0a9541e6936f8cd7186817d6a6c18ea5ae82bd4e55b506ed03a926959f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub10.json | 13049 | b51ea3716c3a2df9cdb4e68c96377870da5c08e794f9d807da1b48e6dcf77bd1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub11.json | 13043 | 816870b69fb8664c429896b475f6da5de159ffa35fbd4497c548c8895cd7874f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub12.json | 13046 | b4dec29c6e68b8dd814d66286bb42eb5d453992a197502cbcfd15dee19c8b802 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub13.json | 13039 | d1efd3e2208d3724f7f3fa6a7e0bc61003bb4d3c655feca1b2b7e10d0cdfc3da |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub14.json | 13044 | cbe38ca04ab22039480ed7957b59c42f965e50a8dc658cdcce388af5f9351039 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub15.json | 13043 | 4f8273f7a88b3c109d3b4079d1c94687ffe18c9d0d1a5654a942c8e87edd668e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub16.json | 13036 | cd599411d4c08f57b00f3c8482215c1b750994d3240d5fa865bb25183f16a686 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub17.json | 13046 | f98429bb150bd3f306237df2f79ae662ef94fbd9d30e4979c39bab460a8b2e30 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub18.json | 13055 | 27fc88d4bd55f20dd4f2ccaef552e2f8fe62db94112ad738be8beffb7cde20a8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub19.json | 13044 | 9b09f14bcdb59b0e2847e868c85298d463b566a24f83ce443ba94719b0e02a1c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub20.json | 13034 | 29a33b401c94cf1133a05e1e4a92f59efaf71127562796fe7e023e5776e4e204 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub21.json | 13046 | 80e50f0d60c820b681e567e5218f648a2efd92cfa92f1e5f3116a294842f4347 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub22.json | 13058 | 791f77be7de76eb784b113cb9a8b910772395d36a7f41fa1ce7e6298211ceaec |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub23.json | 13035 | de5ddc283d8914df73bb602a6b5127ee9bdd729b4d32199bd995abb5cdc35acf |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub24.json | 13050 | 380e31fc9964b44c47ec0bea913a398135decb44fbde87f7a69821b761745720 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub25.json | 13045 | cf68b0e2c05cf12edd04e842975e911d7ffe20490e8c2ef1c1c873f3645c1359 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub26.json | 13030 | 71d2a23f0ef7e2874b4ba31d22c04c00b28870bbbd98d08e007236d73c55cd56 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub27.json | 13044 | ed33bbba73cfb26eaa944b053eaf064a63caf8844b375a4c8b43a5fee166ad90 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub28.json | 13043 | a97d4e9ff495410bd5991abc79b48debe977a260b1bad3da566d556de85eed6e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub29.json | 13048 | 49d8c4f7abb598ac1431efe42b2e2d56fb5e54ca33cf995a92fbb34fbfffcaea |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-sub30.json | 13045 | 7b572fb827eb2a4de03eaed2caec80d5b27e01f553c383dee8e4bb97722a336b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T24-K4-year2024.json | 15233 | 16da4c4ffc3cade67eaa6bf88fc0d38bb80f55727629ac9e7375fa8cb9ab86a6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-main.json | 12415 | 901d774986b7f4aee7dedc4fc25a362b801c022dd3567535dcd338be3a0d70f0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-raw.json | 12414 | 12a9d5d8fa73207cee28e9e2fddec863930d6547f15a64e58e23471b7211cb59 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub01.json | 10228 | 32447a6eded481b9f210564fc9656d380975086833c172da28dca647f80d681f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub02.json | 10230 | 3ffc36b87e77c4e671a29c0a78f1def25c6c3c0c951e04aad7717b89a81cdce7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub03.json | 10228 | 9dcd91cdab25fa7965d9ab7a6b6b86caf26b1427985342e0f9ed7224f3d404a1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub04.json | 10230 | 7d2d36d42732767d4b9623718dcc2ee65d3a88b5d3722525e41f04c284982bf2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub05.json | 10231 | a571e724bf18735b15e63efc5edab89edde22ff041a347de9f786c0087f2e341 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub06.json | 10230 | 54b01a52215c26b5406fe6dbcbc0ef6a73b30c4726dcc267e3f920e3a42b2acc |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub07.json | 10232 | 2915e4250554c68881c00db731054fc9abdae2c09ab661dbc53fb2d66c4da165 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub08.json | 10233 | a790b7eaedf911076b8044322b83d2ec8059514b1e413916b7df7548d439ddf9 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub09.json | 10229 | 4dd4f7e6929a61c7d8ce953aaddf35c111fcadfae5e44531287730fbeb670f62 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub10.json | 10231 | d18e0dbd1fedfeaa50ca599ed6fc5318af1abf11df4228f431a57f73717b5a07 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub11.json | 10229 | e89005aab187b30b6c004f84d44a1f3d611b883399c048025f67a98c6ef0db48 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub12.json | 10231 | bc78d4c7a0fbc6ba1c954c3a7fbfb800a52c197bc46cd821d7266bf71cd07d05 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub13.json | 10227 | cd9249ff63a7949e7a067da51f2bc60958feb677100ddd35643b8cdb44d70350 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub14.json | 10226 | 8cf0b530662643237e7c5b15f9d101949dae6dc2547e2fb286b934e64218ee81 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub15.json | 10228 | 8b757c45f28fd632fb1fd9d27c6e20201988af8499060d961347af24f4bdf992 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub16.json | 10229 | 9606973831687446594f941059ef7a10a4ee76af5c6c1bd7bf4700c4c9df6378 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub17.json | 10229 | 7f5a3e4deeb286b08a45397ba182d1f49c92169e499a0a5780f492b58b7a99aa |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub18.json | 10228 | 873b64a1e4f1823214f06f0fc5198b62a5658918489bd7cfac29fb2ddb0ee2eb |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub19.json | 10229 | 6976edf1806f18d1c5129ceb8902c5e143e2c473a28494af62506a8d1d28d90b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub20.json | 10228 | 0eb87d7eef1c889cd7772f5377c93e40576e4013d1d4e5543598a27ecd461f3f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub21.json | 10232 | 048d8d8f1e734e7df8c8c0fafc41b582bfeeb910aa14764edddc625ba78c41fe |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub22.json | 10229 | a36bfb05e06fb1769a116da097daf425247bba2c488357d80f4db48ff4cdc929 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub23.json | 10230 | 0d2175b37a76d1e449446aeef884bb6e626b28db04471e3831e202504ad3cc25 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub24.json | 10229 | d501b6d6bbd686f0f91eb7323b1d845ee31a215762040575c833e73559a5dbf7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub25.json | 10228 | de0a11246effe91bd6476d9765341a7ce0e80112585d3179687234d7d3c15171 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub26.json | 10227 | e59254a9d4ea2edc418534e170bcc11351807a14a6aa59397065a7fac1935a57 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub27.json | 10232 | c6961ca5af0ee7c30a081b0e2804b43e2b05cf1166192be098881150e1221991 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub28.json | 10228 | d8e80e4c1cc2deb5361a3b461c51c1ac38bb428fee9e282d45b06021f0fd8c72 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub29.json | 10227 | 3cf3c2fd9418ce1ad9201c2a890b5537d69ed1a0f3151289561fdb98cddaae73 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-sub30.json | 10232 | 5acc05aead92f51893883afbdc311bb3d3d5c2d5f6d7988e84cf2cda25513dc0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K2-year2024.json | 12406 | 54c876685a2236f0cea4fb2db53eabdd83fa24f3c11ae844e4bc23e8842fe35b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-main.json | 12559 | 24babfd7296a8a122a8feaef4bca11f0c3c1ba973fd3f59786a856e941ab7f98 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-raw.json | 12558 | 1dc0a81b26ed24b8d0ae61952e1dcc80e8590b39bb1c686d4b5011bc0edf297b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub01.json | 10372 | f20807f78f3207d64954100154e76af068e066d9f46dafd5e2c724612321711d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub02.json | 10375 | 3ce0a6a4331203df964380fa0959e13d6207e7bccb71092562665b70f313422f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub03.json | 10376 | 169fb4442ca8636aed3efe92d184e4608307e5d6a950bb9680e880c48bcb4c88 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub04.json | 10376 | b319bc07d95f246e7d4ba775d58c789ca2b89e8f5a22fa3e4abd3592a5e1a996 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub05.json | 10371 | 6f0b220e1c8f750f00a1bd872c9f8badc6583c996bd5d7469080468b40ad1c9f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub06.json | 10374 | 3a4ea86f6631fc92de9f89891805e73c34564c5a04e52579afb092a4d375e79b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub07.json | 10373 | 87b0316204e16b3e08ea7224c0734a4a2bd002ed618820646122c31ed999f344 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub08.json | 10374 | 69f633107fef9b8491c94e1a8ef96013ef360d9ca2bc559ae4b6bab3c7dddd3e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub09.json | 10373 | 5feba49b660fea798d409ee94a9659a1d63306cf02f85ab598b68e5dc4640cf4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub10.json | 10371 | c10aa91b675f33ad5a6259eaaa6e6f618fa8d9fa1cfb12fa2b8e696157492ff1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub11.json | 10374 | 6a65a5d9efa0c4ac1a1787381c5f4b351bebf2ff2bbf88428c43eff2e3329932 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub12.json | 10372 | 4e2538e69c44eeea1cbbe29a0aab8e453350bce2aefbde85367e415779847d76 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub13.json | 10369 | 8728255aa010ab9498f429c548dddc231ca347cdb393659b648f8a30c3b883c2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub14.json | 10368 | 7e06ff0da547de47ea2e8ad3aad65276c360647aaf3a2e560561ac43982ec3cd |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub15.json | 10372 | 5fc98bdfa9ea82b9c4464de3e4ea8b1ba6f40a06eebc67e7ce809bef0b6df4ab |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub16.json | 10376 | 0dc5218dbb593e69c16ca0fe9ca85b392f7fb7111ad7ef22a9c601eebfbceef2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub17.json | 10374 | 91856020b7e71796190fd180e27e34ca66a1bda1d706b4223f7b85c813bf937c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub18.json | 10371 | 8cbab72b633c86099146cd3313362b7206212a21b210d07231237d3b179a4d65 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub19.json | 10372 | 3cbf861a2e3641288f560a6c1dae9f4f4d6cc5535b9ac3155323d2e6b055023c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub20.json | 10375 | 02bd4f80bbc9f873aea0c30ec77dd78d876cb804b04cc8da4eb9fb304bf84e4c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub21.json | 10379 | 0cdaef73ec12d92b259acca93dca68f9889dd10a38f9dad0939ac0490206a00c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub22.json | 10376 | 534fb04c42d8e3c665467781181b9a120c8e60605162b96337b070f051724774 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub23.json | 10372 | 8ac43f3fa2fac1d4d03322f9e30a2dc32372b780236593578113bc2d080e8b62 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub24.json | 10374 | eff8615a26c6365524096f53c7dba78363309d67861de6991cdad60643863f18 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub25.json | 10368 | 535f952c8618c1963ed468e95acec2b9ed81dce3c15ff7a731f323057ddc2dbf |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub26.json | 10370 | f723c0e84c9ca836cb498971a9f66dee75838a92186342f1a2034fb03b3f2325 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub27.json | 10368 | f2f5beaa0d1e38fdd3674f3a6cb2d72d65548dada90b03a1e2badd70547c1c45 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub28.json | 10364 | de11b9bc57320c9c121de7440ab6113a29caceab942d3b041ad48aefd9309e34 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub29.json | 10373 | 502bfc4919f9e18a67e7232beab9bfa3e2f05b86428b1227ed4af79c64b943c9 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-sub30.json | 10373 | 0b427353e36be61ecda8d5a9a212d1dfaec4d70552f6fe7c6ab00d016824e2d0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K3-year2024.json | 12550 | 5e4098628e40844828f5af40b087d2f53925b83822e84d8b46d1be2ab250b192 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-main.json | 12702 | 3371494320ef677b4d574c70aeea619bf0af6b22d7105cbf43d394233d044ca7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-raw.json | 12703 | 2b35ab03b757215691a85f145f1a1483acaee72173174a938c6efd479ed43b55 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub01.json | 10510 | 0e5ae74fe78104c653bb477700b546976be379ee5b5125c3047f4a1707f09c1c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub02.json | 10514 | 940ea47f22471f887634b89c1f5a172a1586f7ea22fd863d59e9f47b5b0c51a8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub03.json | 10512 | bf4b5c2d97ad7c490a27d8654fdc9788a5f8f73e9522086fcc8035fedbcef1d0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub04.json | 10516 | 9505e6d40e1ee64cc66b374268516dbddcd1d087b8654588a59776541bc9be72 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub05.json | 10514 | 8b71c011ab5a5c4e4c49c176a6f0d0374aa9df49c113bfe7a7f1f2f594fad693 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub06.json | 10515 | 0e61c2b99504db034797bd9ac8c9a936000b78d1a947f34ded320ea87f55e771 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub07.json | 10516 | e1d5e248daddf8b165e75fecb403f2c84a4745d232e40505d51a9432245e6d13 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub08.json | 10516 | 1c19cab8287e9381fdb5d536286ff4de5b24fc9e08a46cad6ad6037e8698695b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub09.json | 10514 | 1476e109eaf1a2cd76223be2faa887863921f230dfa904ff0d10d53585e7ba69 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub10.json | 10514 | 6f8c746fa80aa2def795e5cec3c40c532c2dcf5e7d4f1f35eb2104ad765bd6a9 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub11.json | 10518 | 9b4142784044f4688b957a1e4727f6e1645a0238af2ea30c34abf548eaa34936 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub12.json | 10521 | c772f88b02535747bc47256fbc3d7839139ac4ef29aa7f1cc94495ce43e668c1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub13.json | 10516 | e1ce2afbefbf88c2c2db7366dff9f740fadb87aa49a3c7dc9160c311f52930cc |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub14.json | 10514 | e13647a585cf78e19b3e9c402969fffeae6e6328cbf85a1e7387e4673ea86b6d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub15.json | 10514 | ab34f2f36e203f7b152a4ce7fff7b81f45f3f1275b96c7ca15a7e2d58b67b357 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub16.json | 10515 | fb33201ed9c228a050d4c16e2ab3d63db1f14409aaff55b4feaeb1ef1544333a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub17.json | 10515 | 6724826631cd1a3a2443bfd8b7c0577e642bee668f535cf0658205b63cc4c621 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub18.json | 10523 | 3569d395dd6e70490753d8c72ba8001f7276a9912ec64e088bfe2538f2312b34 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub19.json | 10514 | 00f6e2ff300b210c31118dda1986c024c80d0d2242c32d3d3f434d1b16b31aa0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub20.json | 10518 | 1994da00fbf8e3a14d3d951056638452b7cad7ca61ea107dbda4f67fff0dfe72 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub21.json | 10518 | 65f1ef294a423d123d855c3b770eff3ccbff57b175438baf7f992581dfd50249 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub22.json | 10515 | 02927978388b6df6e0d5786329adbadd462dd859f8236e940180a736c8a3fb92 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub23.json | 10519 | 8a16fc41ad185fac98cd04d02bf686315b1992b992983d759b0db7724f3b38aa |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub24.json | 10518 | 26fb505a47c3e70dc48850b015c32bc8a3ceee4ec8099c533a54306156269aa6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub25.json | 10511 | 2223b3af1d81c3421bd2d9c5f918401d0485501643fbde13e9a95be312f4502b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub26.json | 10518 | 7fd6b0ec14285199de8e50929b14b2df45c5952387299ab2c9bff2f41eef0c73 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub27.json | 10514 | 6559ab02b4c1bf2695d57a42c1ee46c31eab3389d2c4dfea4096544ae0cc78a6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub28.json | 10511 | 698c9526ecc63b9f02f4700ee87f4cdff97d73cc542b8978e0f28d264de16cac |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub29.json | 10517 | 41e4db8dcb3fc21d0cf3f8af08d2d85427bea9b8dd9256b8e198f80a32143602 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-sub30.json | 10514 | ff8e4dacc9d683fae42b2d23082a356d571a6e9f8f36eca3e47ce40f4c9170d0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-T5-K4-year2024.json | 12690 | 41f12198aff417f1444703e3d947e5bfdae6bb9e0613bd313ea04bbaa3402f3c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-main.json | 13610 | e8b11e386782c00a5cc5fe1419c9da2a86b6bafc6059ee8c07bc8b3c14520911 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-raw.json | 13610 | 2d7dc3e15ee51276d9352f7464d73d37cc3e4c51cb84f7550a3745864ad1c309 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub01.json | 11420 | d507e1496b3d0b8bd1f1bf170b4bfafb3418babe4169adb3f7287a97916a275d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub02.json | 11426 | c59e331df3cc692de17bc174422ad4b8f450df00a4084be7c060cf3919e7b94d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub03.json | 11419 | 220064f8ece4aa11d471fc31651ecbc5f91f5f0cd38369f2aba59d720e8dbfc7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub04.json | 11419 | a9d93b90118336f3287e686618c31eafe793ed4b1d9c4d62bb7cd4db3e86a093 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub05.json | 11420 | d417e7dd2a85ce939d4770a55f218f782f1b5c2c4d87cdcdfac559bc1f7b7988 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub06.json | 11418 | de7264006568a0f94ed00ea67e0b1300f95fff00de65be38cf2a74c3b9cb5bd2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub07.json | 11424 | 43375ffe67014fee789d7957020891ec0bbf20f167cf760a377ff185d95f61af |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub08.json | 11430 | 261ff8ad78e3db3467cc3adabb190f7febd1d5de9a67505a7d006258edbf3e6e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub09.json | 11423 | 0cfd3e0b4d36b80f16c833c78739f34cb1ff0a22026b53e41519f61ab6258148 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub10.json | 11426 | ce89ec109789773919fd1ee9c0ca5632e9d6b5402bf3703c5fd49ee8b8383d1f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub11.json | 11425 | bd4d5a0e4624ddd112e38e15a1542f8fce32fc685450fc29fda1a8fa07710e3f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub12.json | 11417 | d6b55e088e957d5dcddc1e84501d68a346b4c4a3d43952f34ba6fd8e8642b1d5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub13.json | 11427 | 0e4f2b2c577dd65f1673ec35d0238d43ddd064bdf4470acc72765956d256a254 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub14.json | 11426 | 48d0cdd1030b0316a580eb88d11440d9efb17066894f3f0cc79e34638e85a551 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub15.json | 11419 | c4e0293f31a18ef69e48aeae9d8caf00fd37d7b65006c21703c874aa4178e337 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub16.json | 11417 | a2b9c5760b7c0fee3780ceea4d0a078afee41248885d104b842c4246e7842cd0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub17.json | 11426 | 1c16585ab4ce6ad5ab7cdadae7bc78a1efa90ad341cf046cafa3b920f3cbc8f7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub18.json | 11424 | fc43ad918000a778481e9ca97ca97c11ddb9e2c1e77be70affdbc2dab7433483 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub19.json | 11418 | 113a515843bd37bfb03c39731a63ae5c58ea4fd36ed688fef0c0340895be4e12 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub20.json | 11424 | 82dde84431140d57e8a642cd4c62d032fface3e4ac1c7499e6802995ca8e9df6 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub21.json | 11423 | 6281bdb2c5a1eee9fdee1850620de311c1139012e9400487677452b657431c58 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub22.json | 11425 | e39a1b6b5ae9dd77eee8c02ab44c91b2ecb77d3bc4cf7d78519258968a8ea5ca |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub23.json | 11421 | 6875af159c55697595f0f060644ffc165f15c1d98c1f4c5cbff9c60c4eac994c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub24.json | 11431 | 836a8fedddc45bbdddf5441d523c9296a6c92707c4f29cc87bb445e77e9730a3 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub25.json | 11415 | 0474a5d8acdb58d7bd8637440bb0373d15c82cca89ac0343415059da98c43e5a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub26.json | 11429 | 97e64c95d658eea6b88e814a583be92482836b036564a3a28fa9b3a9a1dfa3d9 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub27.json | 11430 | 04c2c0634b435a0fb84671039eb5e5d9a070b3b7cedd9f865a50621de771f10c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub28.json | 11419 | 43464da5efc3a638e0a733520ecd167864707ed4599e8009eda4399775ec932d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub29.json | 11419 | 0519407cb5ff6e083761674943eeb6a27d90ebba8e29c76ec90124e56be013f4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-sub30.json | 11414 | 922dfd6e29e87678396d8bcdb7e161250e567f8e1af005d4867c2d9480bb2b3d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K2-year2024.json | 13602 | a2c85291e43116c600abf03d470fb025f737478f648cf51709e77839b74a71b8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-main.json | 14158 | 4c62f1be415faa75816a73b1d095f9d3abd3e331ae7ad9448fdd3871a97d8595 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-raw.json | 14161 | 0855b8e08f227cbe7529f7bb0b0d94bf0748ed27122086fae9684b542e166abf |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub01.json | 11970 | 5a11ad2adfa6db080450fced4e8f72d5fdb187cae856c36c10fa92e0d8517f15 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub02.json | 11976 | 0a62ef5abad9f302963dcf0f5fcf061f21cfef0dc44b9ee74e462b9c2ecc7551 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub03.json | 11962 | 6b72bb19c06372692a41cec78aab5569c53b6527701627f8bf586e622457a580 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub04.json | 11966 | 1dce9870ca6f2d4ad71222e728f6176d0eb419c83988e93978bed2e49b1a4bbe |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub05.json | 11967 | 228ca5ddafc8bfa9603b92ed0706fe3b8cd208be7a2380fd548c0d5118a54a46 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub06.json | 11962 | 8833c8dd15be26210429408b9c9f96d5da7e06ea3e532c2d6cd5d80a50448ada |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub07.json | 11974 | 1f8e99c4437f85b56d3e4e38f21cfada9363de1e55c935bb243c770fc9a7e890 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub08.json | 11965 | 86efb96bc1b47cb74ed838ca92ba155a868209dc6bf5595f0a1a7792749ddb3a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub09.json | 11966 | 13fbf3231e38748c6ff23fe692654d0f51bcc7520388e87f18a97545d400be99 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub10.json | 11968 | 6d7297e3cfc7bdc1ebe3add66d1a8d4c5f4541f7f84a83addfc2070ea645ac6e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub11.json | 11970 | 1abb7e4441d19211effca08fcbc85936d3a8fdc18195ce2115d417882463c74e |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub12.json | 11964 | 83a711ca7a0be5f2fb94b39486eb59b616bd2dd965b7a4ec75e0d291cace10c2 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub13.json | 11961 | 629bb617fee1a27c209b170783fb09642f52c5eab18566261df1d0f0aac1d044 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub14.json | 11969 | 92e0682b6b026906ff766683aef5b0ce7f65c3dc832ef385f4d7bf9602d10087 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub15.json | 11964 | abf0439b9b3810388bc078e5b968a0746dec7f334c32e70fc12c4f255f14e19b |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub16.json | 11963 | e8bc0706307bfa7252e57219004f92432ca13f8171b9da54474d6ff2733ba9f4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub17.json | 11959 | 1ffbb876c87055b6f02a6654e2d4b050333f4f986f90db7a6d9688f91e198e04 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub18.json | 11970 | c7d097c9096b9e5bec82dd6df426a6a6ae1ff6bf1752da79ef4682bf4aa2720c |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub19.json | 11961 | 83b0770be807760c718e6715b24494ee3b59146d4806dd17eaae5bd96bcccc38 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub20.json | 11964 | 046d3aa2a74a1d98607c879aeee13ebf815a9eba0ec0c75e9d66bcc8ae433c0a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub21.json | 11967 | b38305f441fbed69fad5631c61f26b292cb614f77b22c6d97484db12f620ab44 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub22.json | 11966 | 3b83b3893e99e1006726400c3f2572844c7a9fa1b731df04dc47aee2393c43aa |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub23.json | 11964 | 285e9f5eca047c26e0d6be1d9432218e09c8e4506af2f7633b57acd80f14ea90 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub24.json | 11969 | c0ce68beee003381ab99fec8163a79f5f0b5a074147cf8044100fecd15ddef00 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub25.json | 11966 | 2260c79fc78b74004874f4c8d6c4f4b69c50265eae0902d60edbcffcfe3df925 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub26.json | 11969 | b62cc0c2bc1e5a2610eb628f6bc8145510fdc02d3a55bbe3843a1573afb4391f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub27.json | 11961 | 0157d1faf7db7ee91bd0460bcf5a8e124aa893f10d78f0c5ec0f58f9b9a0eeaf |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub28.json | 11966 | de3195d7006d3650df6f315d7c2642d8823d152ccd7d7fdd1ff4844da9181b51 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub29.json | 11963 | df4f8cca04e01a98b545978b36cb107bd1584f44e0a169659cfc391df9f45534 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-sub30.json | 11959 | 98ff140ce577264e923940c246da3579ab9ef61bdd6f5f496b30f32e96fba37f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K3-year2024.json | 14151 | 6239dd145d266e13e72b64dd41a5d995c601d0c06047d764967d975571a5d99d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-main.json | 14708 | 44235fe67b62aa8c7ee611af9ce87dc02ea8b24f0d9931fbcbcc0ac3bfefb3db |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-raw.json | 14702 | 3aac27b1f0d4185265f92d169de5a539ff8498603957be3a4883b667f703895a |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub01.json | 12514 | 1400f3b3959b881f2ac9ebc444b66ccab854b26affdf21f09ec95b51c80c4dc5 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub02.json | 12518 | 62ba5265c6ff34f332ce3aaf0a2485591cc688d5b49f49f2e8b95cf214518826 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub03.json | 12500 | c016e202589cfd11e11c60ea7c0e6f1cfce30eb5bdfb7d56a1779d5c3d764361 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub04.json | 12512 | 7960835e3354e81725d343306983b6b6572ae568067a5c1eb397d8a1c3c6b3b7 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub05.json | 12508 | ac10f64d41c417358e8ff133ed44248baa6469c6779608be5b08efeaac262dda |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub06.json | 12509 | d5e72585f0cd7023ac9ed3d4bd73a814c06aa81025a7b92f27b6864c6902d4c4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub07.json | 12513 | f427e135e0f8b978d58810a6afb1452f6826c2c82124a2e827872a4959b9d6bc |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub08.json | 12511 | c4a52cd12cd443a3b139db9e74d29eea7bf861e8b79a1cb6756746a82cbfb89f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub09.json | 12508 | 4981c7079dd21ce3653945c659307fb406a96f2e07c489e81a495e1d0c1cd738 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub10.json | 12508 | 85beeeb93a7013ecca5e16919bcd9897773b891c92bd53766514df8408f8e6e1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub11.json | 12526 | 72ed9e81ad5136f5ecd182c93fc21a1445e365747a618cacf8bc82cf93c332eb |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub12.json | 12513 | 3dd76c18f06be03a494a2b01b89336a72e544077ffa687355aa76105dff231ee |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub13.json | 12514 | e96c1238a9848f6edc24cae8363b9aa1fd7989702273e88c02cec87898cabe6f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub14.json | 12517 | e41cf14a9b07dea02daa1ae73b2dc932aa6b6ea515636e31fa82c7a37153b4f8 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub15.json | 12516 | f592b808b9660839cd1b632c4c38afc3025d6f46a523d083449cf84da3990f8f |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub16.json | 12504 | 7de48e2852bbbcf4bd3a19b2c21614cc5b12f3e6e693e3f8fbe8740c0204a421 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub17.json | 12505 | fb2029e46b192ff8072fb20b44241cf74f93b3d4bd610e779ed73ffe03d41520 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub18.json | 12511 | 744fb67ffcb58760e4d58bffd110ca8fe70fe8b2f8c1bb647b8028abc5d8cba4 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub19.json | 12511 | 6a2dde67d517754754c7c63429f3f73bf889aa27f869770f0af80f032cf17f60 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub20.json | 12512 | c36dbe19e0c7984ebbda7ee2acb459b0e08485cc30fcb42690134196c3860477 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub21.json | 12502 | e06114549d1d6fbbfe56a56b0495b4e194355acdeb81a73811e07d9c475a9fca |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub22.json | 12508 | 7bf19c907978cd000c1c6c17a0f53b7b77338d70272316127697519f1e450872 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub23.json | 12518 | 4e235dc240b1e3902bb45dc60352ffec3d09da6ddb08aa2637bb8a6d795bbd71 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub24.json | 12517 | dca38e7ec7b3b8cd659b2d3f2fffba5fb14fc18416b428d743e651b68c2b4ac1 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub25.json | 12508 | 61da2703b311486ad5c3357167b8d0e1158e7fe7725c8191f079fdcbc35976ec |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub26.json | 12509 | aae8cf8dccaa32d896ee2d91b7afd8c8abeabb6cdfcb02d1b671396522031e1d |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub27.json | 12520 | 918774f38ea9e98f198e8513c43ad757c2b30c45aaea2e062dc871e6f433f5db |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub28.json | 12513 | 9a049730b981370b5b2ffbd873d9b93492709d59f904c498cf7958125af541fa |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub29.json | 12519 | d87dd0e69f343aac5fe5a1d7c479e561fde5f750adffe5d24bce5ec9648c6dd0 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-sub30.json | 12509 | 72d1a74753b44476c8225cac7696770a5bd9ef4c94ea34a6191a9090aa63dc16 |
| finding/assets/taipei_clustering_design_reassessment/models/U57-TC20-K4-year2024.json | 14695 | 153287680bd9d698ea685eaae9989bfbe06f0e06ca48efb5df6155be61862de7 |
| finding/assets/taipei_clustering_design_reassessment/native_vs_common_silhouette.csv | 711 | d6a0f0b7c5e86526e6c5c0c3f67120a9a6674537d1a6b5a38b3db8d68394fac9 |
| finding/assets/taipei_clustering_design_reassessment/notebook_execution_analysis.json | 369 | 3f36355d795204768dfaa54e7e760cc168bca8329b799abadf5dfb6ebf3bc50d |
| finding/assets/taipei_clustering_design_reassessment/notebook_execution_calendar_doc.json | 387 | fcf90bbb10a2f11bef128fbcc497f1ccd3ac75ff003f2b55969731f043410762 |
| finding/assets/taipei_clustering_design_reassessment/notebook_execution_features_doc.json | 379 | b75015f16c6442763683921751861ec6ae57eafa0a49163185dee107cf6af84b |
| finding/assets/taipei_clustering_design_reassessment/notebook_execution_processing.json | 364 | 576b7191812aea9b4a73471bfdcdc8185af364fe56b079caa43a6b478eaf1eab |
| finding/assets/taipei_clustering_design_reassessment/notebook_input_bindings.json | 695 | e3c38dffb1da9b1fa94e262e0092fb6eb4a39f2873399767357c330cca941eea |
| finding/assets/taipei_clustering_design_reassessment/original_cluster_narrative_audit.json | 5702 | b190b03fb3543818ccce0aa2f3cb2d05e599e432d78a3564f80d0c44df883c4c |
| finding/assets/taipei_clustering_design_reassessment/original_feature_conceptual_audit.csv | 2722 | c9c3cae301a62ad9cab9356e0d19eb29877c21069dc97a54e137f76e43151d88 |
| finding/assets/taipei_clustering_design_reassessment/original_feature_pairwise_valid_N.csv | 566 | 23c941d90cf74f3aa9af395210d27fc745a9f401b5ad3cccb3c7af55ce476aa3 |
| finding/assets/taipei_clustering_design_reassessment/original_feature_pearson.csv | 1492 | 493127e2385a9c561c62f747826b07feb117176dfbdab2675570018b0143ae7a |
| finding/assets/taipei_clustering_design_reassessment/original_feature_spearman.csv | 1494 | 6f768e575d9114b9bbc0877f70f201d4b2cad1a3554e9da6d0781f4db2c3320a |
| finding/assets/taipei_clustering_design_reassessment/original_model_information_decomposition.json | 4983 | bd0c33746d7b2a372546a415b9ff33f47d84e8fc195d87c687789c68413e3625 |
| finding/assets/taipei_clustering_design_reassessment/pareto_common_information_diagnostics.json | 10461 | 2ece51cfe82f26e1da610fb628c42f3b9ddc74048dbcd0ad0ec74cb2cb5b59b5 |
| finding/assets/taipei_clustering_design_reassessment/PROJECT_update_validation.json | 450 | f15386ba1b07f047f51c329d1c43f1bfebfe4d6318175dd3e7526dcbf05beb99 |
| finding/assets/taipei_clustering_design_reassessment/protected_previous_artifacts.json | 294744 | 927805f01ca3956c439b6558d88d13ceb888e89f76b6cf7d7866c288cefc9259 |
| finding/assets/taipei_clustering_design_reassessment/raw_candidate_assignments.csv | 179326 | 3ae3b29ce2c7b27af104454c2b40b5cdaeb70f58b80643956ae7309cba485afc |
| finding/assets/taipei_clustering_design_reassessment/raw_candidate_profiles.json | 32822 | c1af4f60ce0392a714b23bae9a33c38dd75609a1bd0d42e13b13770308bc68cb |
| finding/assets/taipei_clustering_design_reassessment/raw_smoothing_alignment.csv | 1342 | 17ce91ccd9d560d9a8bc402aa5e89d11a74ffadc34e50e16a1677a3b28366ea0 |
| finding/assets/taipei_clustering_design_reassessment/research_architecture_options.json | 2091 | e5fb5e8fa99208d0b7f1e5179bb02b72ba3c79f9b2928be5ca28d634d7d99d31 |
| finding/assets/taipei_clustering_design_reassessment/research_cost_assessment.json | 4248 | a0d43c91444c666943cf098b783492ae788506ed169ab58eac2068d203dc62a1 |
| finding/assets/taipei_clustering_design_reassessment/research_tradeoff_matrix.json | 5959 | 4ff0eb8825b528c971691389c0af3db1340124fe902a15ad22ce2c867e677075 |
| finding/assets/taipei_clustering_design_reassessment/smoothed_feature_pearson.csv | 1502 | 37109c078eb04c2e1fa6b62aaab18b6c4097078e07766879a1afa0445e4a4cfc |
| finding/assets/taipei_clustering_design_reassessment/smoothed_feature_spearman.csv | 1508 | 3a7a6461e17af2f7cc1fc1a9ae39e3ae77a666d9806504bbee8eaadadb1b7a0b |
| finding/assets/taipei_clustering_design_reassessment/temporal_24hour_profiles.csv | 584510 | 935f5222259b7190695b64a8d88d11c5252a6c06860d696701df63d71e1594f1 |
| finding/assets/taipei_clustering_design_reassessment/temporal_5bin_profiles.csv | 182557 | aa1656f52ff8649bc0a273c00527eb82d7dfc85421a724ca48d2ff84f661b543 |
| finding/assets/taipei_clustering_design_reassessment/temporal_group_summary.csv | 1485 | f0ebb461f14e8a71ea9805da4c35cc6371b877b1f4b49a6ffbd785ea6a8a7550 |
| finding/assets/taipei_clustering_design_reassessment/time_collision_joint_profiles.csv | 491525 | 257f6d7c2a9341ae2fd692849d47d7fdf1ab2e6b6a7df1921c6822e45f1b267a |
| finding/assets/taipei_clustering_design_reassessment/time_collision_location_triple_diagnostics.csv | 19623 | 357ecc188c86f906f6e9823aa44e93d8e625e1f14021593714f511b5d96e434e |
| finding/assets/taipei_clustering_design_reassessment/time_location_joint_profiles.csv | 311127 | b68b5f871ff0cf3094e88cd7b5d818ae44f18e6bfcbeae3c87745044895c03f0 |
| finding/assets/taipei_clustering_design_reassessment/unit57_acceptance_review.json | 16385 | f7addb4cdc5d513fe0991e7cac752ea4a19d99f17b1f5cbb076aa114553476d6 |
| finding/assets/taipei_clustering_design_reassessment/unit57_candidate_model_registry.json | 3919 | 8a090b7d159ff647f52ec57e4583e2da771b8936ce21d42799dc4f6ffc545684 |
| finding/assets/taipei_clustering_design_reassessment/unit57_evaluation_protocol.json | 791 | fff8d7b38f1dad3b65b8cdd67a63e4d864ddfceb9be5eb08be3839d7a8f31496 |
| finding/assets/taipei_clustering_design_reassessment/unit57_execution_log.jsonl | 4462 | 1c449be6129435ca4aea425b3e469b99534516cc4a1cd7156b4226a185e6c320 |
| finding/assets/taipei_clustering_design_reassessment/unit57_final_recommendation.json | 1354 | b36372616d2a35028555ba8bf8417aa311fbb7104f351d1a8078b2b826bc69c2 |
| finding/assets/taipei_clustering_design_reassessment/unit57_fit_ledger.json | 148418 | 9b3909d7907f24afe15f992a775687a89b336af1cd60ed3e3b827cfa3ab58cae |
| finding/assets/taipei_clustering_design_reassessment/unit57_independent_verification.json | 8686 | 1c24a3005162ac377b73856f5fee039b185117e64eeac7c575d6ffd12ace5331 |
| finding/assets/taipei_clustering_design_reassessment/unit57_reproducibility.json | 584 | 49e4c5aadcb7ba82022e4d87ee494d7e1b903c92ec56a7fcbca8eb13dff6116f |
| finding/assets/taipei_clustering_design_reassessment/unit57_research_protocol.json | 3488 | 65a6dd1cc954fdee9a0a55467b29443b2f796ad037650c9b2cc15bad6cefbb26 |
| finding/assets/taipei_clustering_design_reassessment/unit57_research_questions_and_answers.json | 11131 | b774e6dd5d1e97c3e13ec755ba148ab0b96171a0f841b6edf33663c62f0dc758 |
| finding/assets/taipei_clustering_design_reassessment/unit57_student_approval.json | 540 | e89a342f973716200adca2a21a044d6b5d72f7fe48e529bdc3c04f6472f3b3da |
| finding/assets/taipei_clustering_design_reassessment/unit57_student_decision_handoff.json | 3143 | 3bcfcf4b1efdc0fc1eaca1631d0425348f3e1e80d3f3fa0205cd965c75ed662a |
| finding/assets/taipei_clustering_design_reassessment/unit57_synthetic_tests.json | 3489 | d75a9ea3aab3f725448388e31d8caf18561091c501f60fd269ca6a36680397eb |
| finding/assets/taipei_clustering_design_reassessment/visual_review.json | 1028 | a63864a236cd1a2bafda388b897746a983871abf2e2a186f57f1a20e385f02cf |
| finding/assets/taipei_clustering_design_reassessment/withheld_feature_descriptions.csv | 113476 | 47e7b1b31ac5b0b16dea26b95f2f762194086cb176100cd7961c88af0035fd2e |
| finding/assets/taipei_clustering_design_reassessment/withheld_information_retention_summary.csv | 14366 | adbbd25b4fd083d65fd1b7af5ab67564804581fb670e501962dbe37e6fd134ce |
| finding/assets/taipei_clustering_design_reassessment/workspace_preflight.json | 44341 | 0b2b75acb3c1f8196794f170de0d4c504d1d5632ea61a702bfc13080d0f0b27d |
| finding/assets/taipei_clustering_design_reassessment/youbike_design_comparison.json | 537 | f134efae5605ed9377e2437f3eddb1bb3ae16c61034824a519cfaeeb05bc18e4 |
| finding/finalize_unit57_delivery.py | 13745 | a03fdbe3958152967d6ce8d7710384d2fec6ec6d8237361606ef284ab9721306 |
| finding/taipei_clustering_design_reassessment.ipynb | 7511773 | e0179f127b5d0237d14e9ab958e5ec25e5b1300e9f70624bc0dc08453ecd7887 |
| finding/unit57_comparison.py | 16340 | da0afe3333a5e9173ed8daf617cca18c9f07d9476214494fb3398ab97c347fa5 |
| finding/unit57_control.py | 11806 | ecdb84ed4e1f18a8ff361c70d81df79e5904ed348ffeb4bda52cea9e74d9f357 |
| finding/unit57_delivery.py | 37799 | 5350a20c99174b299c0b4a3ad84d191f90f3cc0011b42e5eda126dbf3d361c8e |
| finding/unit57_models.py | 29133 | 389870276fe8d15143976fd3e74f4992530295043cf198ebaa1e33ec70f6b77e |
| finding/unit57_plots.py | 23727 | b86cf5f85da0345ddaa6a1673c418e48895b0b493a9cc288486d4f8bc98308c0 |
| finding/unit57_report.py | 34644 | b283df59f64545654d6ee2787e44c8b93ac5b4e0c1935f1a028120e5b42ab769 |
| finding/verify_unit57_clustering_design.py | 26488 | a1a6aa5de1aa39db9aba1c624cf11d452b77302f4aae4a310d3a5da05987007e |
| PROJECT.md | 359312 | 5d14e48930a662c5d916440b934a9b16d86d6820e6cb3f791996dd24b0aff8bc |

### 學生交付與停止點

請先共同審查正式Notebook／本報告、全部12模型／raw／年度與抽樣反證、完整共同資訊與signed loss、短名單九外部及OptionA–F成本。Findings05/06、原模型／名稱、新架構與Chapter5最終人工驗收均待學生決定；Chapter6未授權。學生自行VS Code stage/commit/push，建議訊息：`Complete Unit 5.7 clustering design reassessment and alternative typology evaluation`。Codex未做Git寫入；最新checkpoint為交付完成與STOP，不自行修改正式研究架構或開始後續分析。
