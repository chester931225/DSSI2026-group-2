# Unit 6.5B — Statistical Inference Qualification & Finite-Sample Validation

2026-12-03；繁體中文；Mode A saved-output review。**整體Orange：點估計與數值診斷可用，原11比較未取得正式推論共同資格；技術交付後STOP。**

固定456里不是統計推論不可能的理由。Target A描述原2024–2025實現資料；Target B在固定位置與X下重複生成空間outcomes；Target C重複城市共同時間路徑。B/C涵蓋的不確定性不同，時間重抽樣不會抽到永久空間異質性，亦不能混合其p值。

原174有效模型、222次真實歷史嘗試、48個舊失敗端點、全部原資料／方法及11比較保持。本輪新真實模型／refit／bootstrap完整refit均0。新增14次人工方法fit與14000次MC人工fit（56cell各250）；估計失敗0列，完整失敗清冊保留。14個額外真實HAC位置恰好用滿，正式bootstrap family與draw0。沒有新增來源、碰撞研究、GIS、分群、NB2、Finding或Chapter7估計。

## 原閘門與理論適用性

重審14篇主要方法文獻，逐篇保存URL、取得狀態、假設、適用與不適用範圍；只得摘要或部分章節的來源不當成定理已完整驗證。Kim–Sun的一般moment spatial HAC提供有條件路徑，不等於任意固定域／強相依都有效。Shao的時間DWB以平穩向量與smooth mean條件為核心，不能直接忽略星期、季節或跨年制度。SCPC及多篇空間bootstrap框架以線性／均值或隨機位置為主，未假造對本研究非線性及df4的直接延伸。

保留數值PSD與實質推論之分；修訂三項過嚴理由：固定城市不自動否決模型式推論；1000m無鄰居仍保留kernel自身對角；完整參數矩陣奇異不一定使低維RVR／GVG無效。原11個district-cluster RVR均正且滿contrast rank，即使完整矩陣只有5／6／11秩。這不解決12群、跨區相依與有限樣本coverage。T5五成分AME閉合本來就奇異，原年齡df4係數限制維持，不反轉五成分矩陣。

## Observed Data 空間與時間診斷

原44個Moran全保留描述。另完整保存1204筆score分箱、252筆IF分箱、配對／參與里／高leverage資訊；平均交叉乘積標準化不是Pearson獨立配對相關。空間配對共用里，不能當大量獨立樣本或給iid p。原Wendland1000候選不變，原9規格加4000／8000兩規格，每模型只新增2個完整covariance，共14；121個contrast位置明列full rank與RVR、AMEvariance。較寬頻寬不自動改善coverage，也不按真實SE或p選頻寬。

既有兩份事故／歸里CSV精確SHA核對後，建立隔離日×里充分統計333336列×18欄、城市731日表。731日來源均有紀錄，S0最少每日6件；此為來源日曆完整，不是現實通報完整性認證。全部15個計數欄恢復原456pooled與912annual，S0合計44212、有效受傷事故44211保持。日比例擾動使用(A_it−q_observed_i N_it)/N_i，保留共同分子分母，不直接重抽已算pooled ratio；T5完整五類、PPML固定期間與area offset保持。ACF及星期／月份／年度只描述，不當平穩性證明或自動否決。

共同時間block候選7／14／28日已審查；若重抽，所有里須共用日期、比率共同重算分母。時間DGP涵蓋共同衝擊、serial dependence、星期、季節／跨年、有限區塊及分子分母的校準未建立，本輪選擇Deferred，而非用空間MC代替。小擾動one-step數值通過只支持局部線性計算，沒有核准時間bootstrap。

## Synthetic 設計與有限樣本結果

事前凍結原456設計／位置／FE／N／offset、原R、人工參數、seed65051203、DGP、250次/cell、數值門檻與TypeI／coverage／Wilson資格線。7模型×S0獨立、S1短距500m、S2中長距4km、S3區／城市共同衝擊×null/alternative。比例以Beta再Binomial、T5以Dirichlet stick及multinomial、計數用negative binomial；邊際均值精確對應logit／softmax／exp人工真值，不用真實outcome作真值，不clip Gaussian比例。負二項只是人工DGP，沒有執行真實NB2模型。

250次而非建議500次，係運算與資訊精度的事前有限選擇；TypeI=.05附近MCSE約.0138，因此另列Wilson95界限。每個synthetic sample只fit一次，共用8個covariance比較。14人工測試驗證解析Hessian、AME Jacobian、T5閉合與1%擾動one-step；沒有第二optimizer、失敗免費重跑或真實refit。

以下為null情境、全部11比較與4DGP的範圍；跨比較平均只畫圖，不作放行依據。

| method       |   TypeI_min |   TypeI_max |   worst_Wilson_upper |   coverage_min |   coverage_max |   worst_Wilson_lower |
|:-------------|------------:|------------:|---------------------:|---------------:|---------------:|---------------------:|
| Bartlett1000 |       0.04  |       0.228 |               0.2839 |          0.772 |          0.96  |               0.7161 |
| Cluster12    |       0.06  |       0.412 |               0.4739 |          0.588 |          0.94  |               0.5261 |
| HC1          |       0.024 |       0.172 |               0.2237 |          0.828 |          0.976 |               0.7763 |
| Wendland1000 |       0.036 |       0.228 |               0.2839 |          0.772 |          0.964 |               0.7161 |
| Wendland2000 |       0.04  |       0.224 |               0.2796 |          0.776 |          0.96  |               0.7204 |
| Wendland4000 |       0.036 |       0.244 |               0.3009 |          0.756 |          0.964 |               0.6991 |
| Wendland500  |       0.032 |       0.236 |               0.2924 |          0.764 |          0.968 |               0.7076 |
| Wendland8000 |       0.08  |       0.388 |               0.4497 |          0.612 |          0.92  |               0.5503 |

每一比較×方法需8個null/alternative cell都達有效率≥.99、coverage≥.925且Wilson下界≥.90；null另須TypeI≤.075及Wilson上界≤.10。通過全部8cell的比較×方法共0/88；尚須理論與實際相依／目標相容性。不能只挑較好情境、以多個方法投票或用MC取代漸近理論。

| method       |   passed_cells |   cells |
|:-------------|---------------:|--------:|
| Bartlett1000 |             15 |      88 |
| Cluster12    |              2 |      88 |
| HC1          |             25 |      88 |
| Wendland1000 |             16 |      88 |
| Wendland2000 |             15 |      88 |
| Wendland4000 |              5 |      88 |
| Wendland500  |             18 |      88 |
| Wendland8000 |              0 |      88 |

SE相對empiricalSD（各係數分量，null）：

| method       |    min |   median |    max |
|:-------------|-------:|---------:|-------:|
| Bartlett1000 | 0.6374 |   0.9089 | 1.0996 |
| Cluster12    | 0.7012 |   0.8813 | 1.0119 |
| HC1          | 0.6353 |   0.9426 | 1.2117 |
| Wendland1000 | 0.6304 |   0.9062 | 1.1104 |
| Wendland2000 | 0.6421 |   0.9042 | 1.0919 |
| Wendland4000 | 0.6535 |   0.892  | 1.0607 |
| Wendland500  | 0.6244 |   0.9003 | 1.117  |
| Wendland8000 | 0.6614 |   0.8392 | 0.9919 |

完整逐cell TypeI／power、coverage、SD、meanSE、SEbias、RMSE、CIwidth、數值失敗、MCSE與Wilson均保存。T5主要coverage是原df4 joint ellipsoid；五AME逐成分interval不是同時CI；CMR interval僅係數interval的exp轉換。失敗不從attempted分母消失，coverage視為未涵蓋，TypeI另保存invalid-as-reject最壞值。文獻與實際固定設計所需相依類別仍不充分，不能把有限模擬通過的子情境泛稱臺北已取得推論資格。

## 原11比較、Holm與研究解讀

| contrast_id   | hypothesis   | model_id                          | X                    |   df |   effect_AME |        CMR |   raw_p |   Holm_adjusted_p |
|:--------------|:-------------|:----------------------------------|:---------------------|-----:|-------------:|-----------:|--------:|------------------:|
| PC01          | H6-1         | F-rear_end_ratio-S3-E             | osm_major_road_ratio |    1 |     0.741462 | nan        |     nan |               nan |
| PC02          | H6-1         | F-intersection_ratio-S3-E         | osm_major_road_ratio |    1 |    -1.57695  | nan        |     nan |               nan |
| PC03          | H6-2         | F-intersection_ratio-S3-E         | osm_road_density     |    1 |     2.5373   | nan        |     nan |               nan |
| PC04          | H6-3         | F-pedestrian_collision_ratio-S3-E | population_density   |    1 |     0.966043 | nan        |     nan |               nan |
| PC05          | H6-4         | M-T5-S3-E                         | elderly_ratio        |    4 |   nan        | nan        |     nan |               nan |
| PC06          | H6-4         | M-T5-S3-E                         | children_ratio       |    4 |   nan        | nan        |     nan |               nan |
| PC07          | H6-5         | P-N-freeA-S3                      | osm_road_density     |    1 |    26.135    |   1.30938  |     nan |               nan |
| PC08          | H6-5         | P-N-freeA-S3                      | osm_major_road_ratio |    1 |     4.82735  |   1.05105  |     nan |               nan |
| PC09          | H6-5         | P-J-freeA-S3                      | osm_road_density     |    1 |    34.7323   |   1.30994  |     nan |               nan |
| PC10          | H6-5         | P-J-freeA-S3                      | osm_major_road_ratio |    1 |     7.8211   |   1.06268  |     nan |               nan |
| PC11          | H6-6         | P-N-areaTime-S3                   | population_density   |    1 |    -1.81601  |   0.981444 |     nan |               nan |

正式Wald／SE／CI／raw p／Holm p全NA；診斷SE另表明標DIAGNOSTIC ONLY。不是11個「不顯著」或「無關聯」。Holm family仍11、兩T5各df4，內部placeholder1並非實測p，NA不被刪除，也不混合B/C目標。

原合格條件點估計及反證保持：RD+5對路口+2.5373pp、major+10pp對追撞+.7415pp／路口−1.5769pp、人口密度+1萬對人車代理+.9660pp；RD對事故總量CMR1.309382、major對受傷觀測人次CMR1.062681。它們仍是有界條件描述，不是顯著性、因果或交通風險。集中模型人口CMR.981444與未調整密度正相關的目標不同；LODO人口集中11/12同向及高齡深夜／晚峰反向證據完整保持，不能宣稱完全穩健。完整T5不縮成通勤結論，受傷和不是不同人數。

## Chapter 7 準備與停止

只交付可重用推論契約、矩陣與requirements，未執行道路節點×負擔／稀有事件／夜間／群組等新模型。未來每一模型都須重驗分母、有限解、自己的score／IF、相依、support／leverage、contrast及有限樣本。沒有一種1km HAC、12區bootstrap或SCPC可直接普遍移用。可在接受正式推論限制後整合現有描述與反證；是否進Chapter7由學生另決。

原進度79%保持，83%／88%只作對應單元人工驗收後的規劃節點。Unit6.4／6.5／6.5A／6.5B與教授／全組驗收Pending，新Finding核准0；沒有Roadmap或新單元擴張。

## 預算、交付與可重現性

| scope                                      |   used |   cap | qualification                                  |
|:-------------------------------------------|-------:|------:|:-----------------------------------------------|
| Historical real attempts                   |    222 |   222 | Preserved; no new real fits                    |
| New real refits                            |      0 |     0 | No observed optimizer calls                    |
| New substantive real models                |      0 |     0 | No new equations                               |
| Artificial method fits                     |     14 |    28 | Every base/perturb full artificial fit charged |
| Monte Carlo artificial fits                |  14000 | 28000 | Includes failures and reservations; no retry   |
| Extra real full HAC covariance evaluations |     14 |    14 | Seven models x two added bandwidths            |
| Formal bootstrap families                  |      0 |     2 | Deferred by frozen method selection            |
| Formal bootstrap draws per method/model    |      0 |  1999 | No actual draws                                |
| Real bootstrap complete refits             |      0 |     0 | Prohibited                                     |

正式Notebook有教師Background、套件、精確SHA綁定、原及新資料實際前十筆、全部使用變數摘要、The actual analysis starts below及17主章節，16圖分清Observed Data／Synthetic。另有日充分統計處理與共用資料文件。Mode A乾淨review不重跑MC、bootstrap或covariance；Full Mode B與跨機器未驗證。逐檔SHA、clean-kernel、獨立核對及保護數以最後清冊／驗證為準。原固定ZIP、來源權利、B2、後期MRT與交通暴露限制保持，未安裝套件或改原環境／ACL／安全設定。

三共同作者詹明翰／謝子詮／曾翊涵及預定DA／DE／PM保持；Codex協助程式、統計、圖表與文件，個別人工作業未確認。Git只讀，cached origin不是即時push證據。學生自行VS Code檢閱、stage、commit、push；建議訊息：`Complete Unit 6.5B inference qualification and finite-sample validation`。

**保存交付即STOP。下一步僅人工審查資格／限制、單元驗收與是否另授權Chapter7；不自動開始6.5C／7／8／9或新方法搜尋。**


## 最終實際乾淨執行與獨立驗證

| path                                                                                    | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   fit_calls |   MC_calls |   bootstrap_draws |   new_covariance_positions |   new_Moran | original_environment_ACL_security_changes   | Full_Mode_B_verified   |
|:----------------------------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------:|-----------:|------------------:|---------------------------:|------------:|:--------------------------------------------|:-----------------------|
| data/code/prepare_unit65b_daily_sufficient_statistics.ipynb                             | True           | DSSI Urban Crash |            3 |     0 |        0 |   6.66382 | 22658bcafd857bc39573ef26dc92bd200fd01613ed0b7fed2cba828fed567437 | Mode A saved-output review |           0 |          0 |                 0 |                          0 |           0 | False                                       | False                  |
| data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb | True           | DSSI Urban Crash |            3 |     0 |        0 |   7.251   | c24e5da996ecf9ef33b9dd31cdd113c8cd1d0385f784275643d51e15d108d455 | Mode A saved-output review |           0 |          0 |                 0 |                          0 |           0 | False                                       | False                  |
| finding/taipei_statistical_inference_qualification.ipynb                                | True           | DSSI Urban Crash |           32 |    16 |        0 |   9.1739  | 9af5c35b4276e5439dc8b60471b435d44afe472c0819e337be7a550ea2967798 | Mode A saved-output review |           0 |          0 |                 0 |                          0 |           0 | False                                       | False                  |

獨立核對201,479項通過，保護4,670前序檔與534筆R25歷史expected。另以原事件CSV逐紀錄、不同Counter式與直接hour區間，核對333336日×里列的5,000,040個計數格完全一致。21個政策拒絕情境另列、7個純guard實際拒絕案例。MC scalar決策逐筆重算；joint4的逐次off-diagonal未另存，因此沒有宣稱逐次重建全部joint Wald；獨立T5人工案例確認矩陣與joint算式，MC joint涵蓋指標逐筆計數。所有限制保留，不以未存狀態重擬。

人工方法測試的1% convex擾動是兩份人工criterion的加權混合；PPML混合反應可為非整數，只核對局部數值近似，不冒充真實計數資料或bootstrap校準。14,000次Monte Carlo的計數及組成計數均由合法整數DGP生成。

乾淨review初次於kernel啟動前遇受限shell的Jupyter暫存連線檔WinError5，尚無cell執行；同一已授權review以既有DSSI kernel通過。只有本輪runtime檔的標準建立，未改既有環境、ACL或安全設定。字型快取提示以本輪process暫存目錄處理；無套件變更。

### 實際相依範圍與海報使用界線

原係數IF的標準化交叉乘積並無共通的單一截斷距離。PC07／PC09在250m內為.19142／.18937、500–1000m為.03040／.03093、2–4km仍為.01697／.01476；PC11在250m內為.42899，而PC01同區間為−.11644、500–1000m轉為+.01732。完整score各成分分箱值介於−2.86352與2.17575；分箱相對全市二階矩的尺度可超出±1，絕不可當Pearson r或獨立配對相關。遠距離每對的平均較小仍可能有大量配對貢獻；這些描述不能證明1km以外獨立，也不據此重選最佳頻寬。

最終海報可在人工審查後呈現原觀測分布、完整T5、已合格的有界條件點估計、尺度／分母及LODO反證，並明列正式SE／CI／p未取得資格。不能加顯著性星號、把NA寫不顯著，或用本輪人工模擬當真實事故的新Finding。建議在接受此界線後結束本輪Chapter6的方法搜尋；是否正式驗收單元、增加規劃進度或另授權Chapter7由學生決定，不以等待未限定方法搜尋作前提。

|   number | criterion                         | status         | evidence                                                                       | qualification                                                            |
|---------:|:----------------------------------|:---------------|:-------------------------------------------------------------------------------|:-------------------------------------------------------------------------|
|        1 | 正確接續 Unit 6.5A Checkpoint     | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        2 | 原174個有效模型完整保護           | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        3 | 原48個失敗紀錄完整保護            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        4 | 原研究資料完整保護                | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        5 | 原11項主要比較完整保持            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        6 | 原六組核心假說完整保持            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        7 | 新統計文獻來源可驗證              | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        8 | 推論目標明確定義                  | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|        9 | 空間相依理論審查                  | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 有條件理論路徑與部分原文取得限制明列；非所有定理已完整核對               |
|       10 | 時間相依理論審查                  | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 時間DWB平穩／smooth mean條件明列，季節／跨年適用未驗證                   |
|       11 | 原推論閘門完整重新評估            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       12 | Contrast-specific covariance 正確 | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       13 | T5 聯合限制正確                   | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       14 | Score 空間診斷完成                | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       15 | Influence-function 空間診斷完成   | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       16 | 原 Moran 診斷保持                 | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       17 | Kernel 及頻寬審查完成             | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       18 | 時間資料完整性審查完成            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       19 | 分子及分母精確重建                | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       20 | Temporal dependence 診斷完成      | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       21 | 方法候選資格矩陣完成              | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 候選比較完成；bootstrap／SCPC有限理由Deferred                            |
|       22 | 正式方法事前凍結                  | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       23 | 模擬設計事前凍結                  | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       24 | 人工方法驗證完成                  | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 14人工fit數值／導數通過；不等於相依bootstrap校準                         |
|       25 | DGP 條件平均目標明確              | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       26 | 人工資料合法性驗證                | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       27 | Monte Carlo 預算合法              | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 14000次固定計畫完成；事前250次/cell而非建議500，Wilson揭露精度           |
|       28 | Monte Carlo failure 保留          | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       29 | Type I Error 計算正確             | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       30 | Coverage Rate 計算正確            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       31 | Monte Carlo uncertainty 正確      | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       32 | Null／Alternative 完整區分        | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       33 | Bootstrap 共同相依結構合法        | Not Applicable | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 正式bootstrap Deferred，未產生draw，不能宣稱已驗證其重抽樣涵蓋率         |
|       34 | One-step approximation 驗證       | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 14人工fit含7對1%小擾動one-step對照；僅局部數值資格                       |
|       35 | 正式推論資格有理論支持            | Blocked        | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 理論與實際固定設計／相依範圍尚不足以核准原11比較                         |
|       36 | 正式推論資格有數值支持            | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 點解／Hessian／contrast-specific variance等數值核對通過，非coverage資格  |
|       37 | 正式推論資格有有限樣本支持        | Fail           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 全部88比較×方法至少一個重要cell未達原門檻；如實Fail                      |
|       38 | 原11項結果完整呈現                | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 原11完整更新；正式SE／CI／Wald／p依資格NA，未真的做正式檢定              |
|       39 | Holm family size 固定11           | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       40 | 未合格推論維持 NA                 | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       41 | 不依 p-value 選擇方法             | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       42 | 不重新擬合原真實模型              | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       43 | 不新增 substantive model          | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       44 | Chapter 7 方法沿用框架完成        | Qualified pass | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 只交接可重用框架；未來模型須自己重驗，Chapter7未執行                     |
|       45 | Notebook 乾淨 Kernel 驗證         | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       46 | 獨立數值驗證完成                  | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       47 | Manifest 及 SHA256 完整           | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       48 | PROJECT 歷史保護                  | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       49 | 不提前核准新 Finding              | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |
|       50 | 不執行 Chapter 7，Git 零寫入      | Pass           | unit65b_independent_verification.json; exact saved outputs and frozen protocol | 本輪技術／據實資格交付，不代表學生／教授／全組驗收、可靠coverage或因果。 |

50項是據實技術／方法資格矩陣。理論／實際相依適用Blocked、有限樣本資格Fail，不以完成數量當正式推論或人工驗收。
