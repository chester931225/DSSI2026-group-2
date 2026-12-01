# Unit 5.3 — Land Use & Transportation Facilities Comparison Completion Report

2026-11-30；繁體中文。Mode A。

**結果：固定456里、十項補充變數、M03完整30組與M04十組描述比較及辨識界限完成，零模型擬合。分區觀測輪廓有差異，但15主比較及5對照的差異界限均含0，方向無法辨識；設施差異多有限。**

路寬453里有效，其餘九項各456；原標籤/名稱、五核心B、GMM OptionC與Finding01–04保留。Finding05只新增候選補充證據；無C比較、GMM外部、iid推論、完整5.5或Git寫入。停止Unit5.3，Unit5.4未授權。

## A. Execution Context

學生本次明示接受Unit5.2技術成果及限制，新增unit52_student_review；Unit5.3=True，Unit5.4=False、TrackB=False。舊授權及歷史Pending不覆寫，Finding01–04維持原核准，Finding05仍候選，GMM OptionC僅診斷。

先凍結Unit5.3 Protocol1.0及授權SHA，再讀十項補充變數。沿原Chapter5核准Protocol1.0：固定有限里母體、等里、逐變數有效N、SD ddof1、linear quantile、固定0-1/0-2/1-2及M04高1-低0、pooledSD之SMD、共同20bins/ECDF。無iid p值/CI/星號、Holm/BH實際調整、相關/迴歸或因果。分區界限另依原L/U，不計bounds SMD或中點。

固定A-M03-K3內容指紋`7939b174034c488e651596a772f1a0fa811b8482543f0846403536cfb2a55a3d`；A-M04-K2為`afd07b8b11be16ff61bed3b99cba8684946f83b80ee232e6b6bece38be5b5ed8`。原labels、中心、名稱、K、先驗/Scaler/權重及五個Chapter4模型不變。主群161/132/163、對照低0=177/高1=279。

起始main，HEAD及cached origin/main=`c0a59f45f34db5063d17086596824d15761fbcee`；PROJECT已有修改、5.2原64個未追蹤成果、stage空。545必要來源expected SHA核對，910前序檔案保護；Chapter2既有validator五項通過。未fetch，cached ref不是即時推送證據。

閱讀AGENTS、PROJECT、FINDING-RULES、README及stat-analysis/data-preparation/maintain-project-context、教師Notebook範本；沒有另有實際適用GIS/clustering skill。既有.venv/DSSI Urban Crash/Microsoft JhengHei，不安裝套件或產生HTML。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任，三共同作者保留；Codex協助技術，個別人工貢獻及教授/全組驗收待確認，不由Git作者推定。

執行閘門檢查本次授權、原模型/labels及protocol SHA；12負向案例拒絕缺核准、錯指紋/labels、額外變數、GMM、C、fit、5.4及Chapter6。執行時KMeans/Ward/GMM/Scaler fit方法阻擋，model fit calls=0。無新GIS配對、幾何修復、buffer、重下載或前處理擬合。
## B. Data Quality

固定S0 Pooled456里骨架，10碼字串village_id一對一接原labels；糖廍正常。只讀十項補充研究變數、原分子分母/界限與必要品質metadata，不做全域complete-case、插補、截尾、Winsorize或任意覆蓋門檻刪里。

五分區=各類已識別面積/完整固定里面積；不除已識別總面積、不把五類重新正規化。覆蓋率含其他非核心已識別分區；不把其他類硬塞進五類。Q為原未知/交疊/敏感/未覆蓋等不確定面積的幾何聯集，成分可重疊不能相加。沿原50/70/80/90/95/99旗標僅診斷；地圖<70%斜線不是新排除規則。

路寬缺3里：士林平等、北投湖山/湖田；無有效註記為NA，非0，主群有效N161/130/162，M04低174/高279。其他九變數各456有效。工業424觀測零、住宅41、商業137、教育219、公園82；號誌27零，MRT覆蓋108零、入口密度318零，行穿與有效路寬無零。觀測零不保證現實不存在，尤其未知分區不能當確認無該類。

極端值依1.5IQR僅旗標並完整保留：住宅0、商業28、工業32、教育32、公園54、號誌7、行穿1、路寬27、MRT覆蓋0、入口密度77。這些是診斷而非錯值或排除名單。

都市計畫原無PRJ，EPSG3826為GradeB工作慣例；2025-01說明、2026-04-09資源/DBF日期不是法定生效年，不是兩次年度實際用地。105既有一致工作修復與38敏感特徵包絡均非官方/人工認證，陽明山公園原未分類保持。號誌、行穿、註記路寬、MRT的不同日期語義見表一，MRT2026尤其不能當已驗證2024–2025事故前環境。

核心分區比例與界限嚴格0–1；品質來源比例只沿0.1m²/原面積之微誤差契約與原旗標。non_zoning_boundary_share有185里微高於1（max1.0000000006673901），MRT500m比例36里微高於1（max1.0000000000000229）；原值保留且原容差核對，未clipping隱藏。不能把浮點微差當額外土地或捷運覆蓋。
## C. Land Use Results

住宅觀測mean C0/1/2=31.172%/26.989%/33.211%，median29.514%/26.927%/33.557%；商業mean7.109%/10.398%/12.707%，median2.769%/5.932%/6.449%。工業mean2.599%/0.735%/0.156%，三群median0；教育mean6.553%/6.524%/4.730%；公園綠地mean8.176%/4.222%/3.400%。完整SD/IQR/P5/P95/min/max及零值另表，不能只用平均說明群組。

五類觀測最大|SMD|依住宅/商業/工業/教育/公園為0.290/0.390/0.413/0.200/0.496；完整原單位pp差與15比較全列。工業、MRT入口的三群中位都0，平均不同不表示典型里明確分離。分布有重疊，不按最大效果挑報告。

各群辨識覆蓋mean78.209%/74.838%/73.625%、不確定聯集mean21.791%/25.162%/26.375%；涵蓋品質可能影響觀測差。本次不能分離品質差與完整分區差，未按品質重估模型或排樣本。

沿每里原L=I/A、U=min(1,L+Q/A)、width=U-L；群平均在共同有效L/U集合等里平均，成對界限為[meanL_g-meanU_h,meanU_g-meanL_h]。例如住宅0-1觀測+4.183pp，界限[-20.980,+25.974]pp；公園0-2觀測+4.776pp，界限[-21.599,+26.567]pp。

全部15主比較及5個M04分區對照界限均含0；沒有在既有辨識假設下維持確定方向的比較。這不是兩群相同的證明，也不是H0/CI檢定。界限依分類與敏感幾何包絡足夠的條件，非sharp joint bounds、官方分區/實際活動保證；各類上界不能同時達成，不使用中點、全份額插補或bounds SMD。
## D. Transportation Facilities Results

號誌主A觀測唯一座標位置/固定km²：三群mean22.278/19.559/24.936，median20.477/17.745/22.640；群0非最高，SMD0-1=+0.180、0-2=-0.148、1-2=-0.290。去重座標非實體號誌路口數，一路口可多位置；未比較LCS或其他政策變體。

行穿六明示有效面圖層聯集/固定面積，mean0.617%/0.604%/0.674%；群0-1均差+0.012pp但中位差-0.012pp，是小幅摘要排序不同。群2較高但差僅0.057/0.069pp，最大|SMD|0.165，非行人流量、設施完整性或事故風險。

路寬由幾何/寬度去重、唯一中點歸里的已註記樣本取里內中位，再作等里群摘要；mean9.188/9.644/9.087m，三群median8m。主群有效N161/130/162；路寬mean差小，不能據群1主要道路比例較高就推論寬路、速度或容量；不以尺寸線長當道路縱向長度權重。

2026-08-04捷運500m原聯集覆蓋mean50.429%/58.180%/45.549%，median50.723%/69.340%/39.362%；最大|SMD|0.303。出入口密度mean2.226/3.484/2.341入口/km²，三群median0，最大|SMD|0.237。318零入口里中210仍有500m覆蓋，沿原市界內外出入口契約；入口不等於站數，500m是直線幾何而非步行路網/時間/搭乘流量，且晚於事故期。

五核心B沿5.2；B2五類與號誌/行穿/路寬為條件式補充；MRT為2026現況補充。Registry readiness原值保持，不因SMD而提升核心地位。設施來源時間和涵蓋不同，不能假稱同時點普查或兩年度外部驗證。
## E. Integrated Research Evidence

完整30主比較與10對照SMD均可定義，未省略弱差；mean/median/SD、pooledSD、signed/absSMD、共同20bins overlap、ECDF最大CDF差及未定義原因全部保存。比例保存fraction、展示%/差pp。n<2或pooledSD=0的人工情境為NA附reason，不填0。20bins重疊依分箱，不是自然群歸屬機率。

M04高1-低0：住宅+9.872pp(SMD0.484)、商業+4.467pp(0.320)，五分區差界限皆含0；號誌+7.330位置/km²(0.430)、行穿+0.239pp(0.605)、路寬-0.779m(-0.226)、MRT覆蓋+15.288pp(0.380)、入口密度+0.857/km²(0.161)。與M03目的不同、同一群里非獨立樣本，不強制三群對兩群，也不按外部效果重選模型。

十項描述Moran I與原Queen誘導圖逐變數計算；一般有效456/active453，路寬453/active450。原三孤立6300300008、6301100034、6301100037仍在完整骨架，未因空間計算刪里；本次缺失未新增孤立。active mean、row-standardization、有效邊數全部保存。MRT覆蓋I0.600、行穿0.514、商業0.504，地理組成須納入限制；無置換、p值、名目群ID連續Moran或空間控制，完整敏感度留5.5。

H5-1–6原文字與非方向性不變：5.1形成於Chapter4後/外部差異前，不稱完整資料接觸前預註冊。H5-1/2/3新增設施、H5-4分區；H5-5待5.4、H5-6沿5.2；MRT僅探索補充。每項保留原方向、有效N、全部指定效果/重疊、支持、反對及後續，未事後改方向。

三群完整研究卡保留原事故raw/平滑/事故分母加權、區隔因素、分類可靠性及五核心B，增十補充/界限/時間/品質/反證。群0年齡較年輕且工業/公園觀測較高，非道路/號誌最密；群1major較高、路寬mean略高但median未升、2026MRT較高；群2人口較密及住宅/商業觀測較高、行穿略高，MRT覆蓋反較低。無需形成整齊的住宅型/商業型/交通型故事，正式事故名稱不變。

七不同里/九角色沿5.1原順序完整保留：文北、寶湖、中央、慈祐(兩角色)、華聲、朝陽(兩角色)、三玉，增加十項實值/覆蓋/不確定比例，不按外部結果重挑。單里可不符群mean，案例不替代全群分布。

Finding01–04原版與核准保持；新增Finding05 evidence extension引用原候選SHA及完整30比較、界限/時點反證，仍candidate，未覆寫5.2。未另拆新Finding，因本次仍是同一外部描述實質問題，完整穩健與人工審查尚待。

對老師的更新回答：八事故特徵分類可增加部分人口/道路/分區觀測/設施組合描述，但低分類分離、重疊、來源涵蓋、分區方向未辨識與空間組成不足支持清楚自然都市環境類型或完整機制。5.4負擔、5.5有限敏感度、5.6整合及Chapter6直接連續多變量關聯各需另行授權，不能反向調K/權重/中心/labels。
## F. Delivery and Acceptance

正式Notebook依教師Background原欄位/順序、套件、實際前十筆、所有使用變數摘要及The actual analysis starts below；研究章節涵蓋模型/品質/分區/辨識/設施/成對/M04/空間/整合/假說/Findings/限制/重現/5.4交接。實際乾淨執行狀態以notebook_execution_validation.json為證，不以報告替代Notebook。

18張實際多面板圖涵蓋16要求類型，完整研究數值而非示意；三群原配色，456里/12區/EPSG3826，比例原線性色階、零點紋/低覆蓋斜線/NA灰叉分開，來源時點及口徑標示，沒有新GIS操作或風險解讀。界限圖明示identification bounds非CI，SMD零中心對稱。

獨立程序直接讀原B2/B3授權欄位、原labels/names與新CSV，獨立sum/n、樣本SD、自寫linear quantile、分母/個別及群界限/40SMD、20bins及逐點ECDF、sparse Queen Moran/isolates、來源日期、九案例/三卡、前序hash核對。不是重叫分析Helper宣稱獨立。14人工情境包含完整/部分/未辨識、正/負/含零界限、不同N、真零、路寬NA、零SD、非法比例、孤立、非法join；另12授權負向通過。人工資料不當臺北研究證據。

建置時曾因既有案例JSON使用roles而非cases鍵中斷；已依原schema修正，接續缺少的交接部分，沒有變動前序檔案或重新擬合。繪圖字型快取沙箱不可寫只產生提示，圖形仍由既有Microsoft JhengHei完成；未安裝套件。Notebook初次建置的研究卡換行文字造成SyntaxError，已修正並加AST預檢；重新乾淨DSSI kernel10格/18PNG/0error，既有kernel依Windows ACL流程在沙箱外啟動，無套件安裝。

910前序檔案(除授權修改PROJECT)及545必要expected來源受保護，包含尚未提交的5.2。PROJECT最小更新本次接受/授權/結果/限制/資料索引/待提交貢獻；歷史、共同作者、原題目/提案、ModeA/B、Ward與年度、來源授權固定ZIP依賴保留。所有新JSON/CSV/Notebook/PNG可重開，manifest逐檔bytes/SHA，自排除且不含本敘述報告以避免循環，報告另列manifest自身SHA。

Git結束main、HEAD/cached origin維持c0a59f45f34db5063d17086596824d15761fbcee，stage空；PROJECT及既有5.2/本次5.3成果待學生自行VS Code提交。無fetch/stage/commit/push/pull/reset/分支操作，無即時遠端推送證據。

Unit5.4交接只讀DatasetC metadata：四主指標observed_accident_count、injuries_observed_sum、mean_injuries_per_accident、mean_annual_observed_accidents_per_fixed_km2，附原Registry/schema/fingerprints/方法及15外部已完成證據。兩死亡口徑/時間窗分開、不相加；R20/密度依原契約，非暴露校正風險，H5-5未有數值。保留5.5待做，Finding05候選，Unit5.4=False，未計算C群差或啟動TrackB/Chapter6–9。

63項逐項結果為本地技術/授權範圍核對，非假說成立、自然群、教師/全組或本單元人工驗收。FullModeB及跨機器未驗證，原固定ZIP與來源授權依賴仍必要。完成5.3即停止，等待學生審查。

## 必要摘要表

### 表一：十項補充變數資料品質

| Variable | Source date | Eligible N | Missing N | Zero N | Unit | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| residential_observed_share | 2025-01說明／2026-04-09資源；法定生效年未確認 | 456 | 0 | 41 | fraction | 已識別分區/完整里面積；非實際活動，Grade B工作幾何，觀測零非確認無分區 |
| commercial_observed_share | 2025-01說明／2026-04-09資源；法定生效年未確認 | 456 | 0 | 137 | fraction | 已識別分區/完整里面積；非實際活動，Grade B工作幾何，觀測零非確認無分區 |
| industrial_observed_share | 2025-01說明／2026-04-09資源；法定生效年未確認 | 456 | 0 | 424 | fraction | 已識別分區/完整里面積；非實際活動，Grade B工作幾何，觀測零非確認無分區 |
| educational_observed_share | 2025-01說明／2026-04-09資源；法定生效年未確認 | 456 | 0 | 219 | fraction | 已識別分區/完整里面積；非實際活動，Grade B工作幾何，觀測零非確認無分區 |
| park_green_observed_share | 2025-01說明／2026-04-09資源；法定生效年未確認 | 456 | 0 | 82 | fraction | 已識別分區/完整里面積；非實際活動，Grade B工作幾何，觀測零非確認無分區 |
| observed_signal_location_density | 檔名20230706／資源2025-07-15；觀測日未確認 | 456 | 0 | 27 | locations/km² | 去重觀測位置非實體路口；快照時點未確認 |
| crosswalk_area_ratio | 封裝2024-07-12／資源2026-03-19 | 456 | 0 | 0 | fraction | 六明示圖層有效面聯集，非行人流量／安全 |
| median_annotated_road_width | ZIP2023-12-28／XML2021／資源2026-06-17 | 453 | 3 | 0 | m | 註記樣本按唯一中點，非全道路或長度加權路寬 |
| mrt_entrance_buffer_500m_ratio | 快照2026-08-04 | 456 | 0 | 108 | fraction | 2026現況直線緩衝，非已驗證2024–2025環境或步行可達 |
| mrt_entrance_density | 快照2026-08-04 | 456 | 0 | 318 | entrances/km² | 2026出入口非站數、旅次或已驗證事故前環境 |

### 表二：各群分區資料品質

| Model | Cluster | N | Identified coverage mean% | Median% | Uncertain union mean% | Data limitation |
| --- | --- | --- | --- | --- | --- | --- |
| primary | 0 | 161 | 78.209 | 79.083 | 21.791 | 完整里面積；品質聯集非分項相加，不因覆蓋刪里 |
| primary | 1 | 132 | 74.838 | 74.015 | 25.162 | 完整里面積；品質聯集非分項相加，不因覆蓋刪里 |
| primary | 2 | 163 | 73.625 | 75.288 | 26.375 | 完整里面積；品質聯集非分項相加，不因覆蓋刪里 |
| comparison | 0 | 177 | 75.182 | 78.210 | 24.818 | 完整里面積；品質聯集非分項相加，不因覆蓋刪里 |
| comparison | 1 | 279 | 75.857 | 75.601 | 24.143 | 完整里面積；品質聯集非分項相加，不因覆蓋刪里 |

### 表三：五項分區觀測平均輪廓

| Variable | C0 mean% | C1 mean% | C2 mean% | City mean% |
| --- | --- | --- | --- | --- |
| residential_observed_share | 31.172 | 26.990 | 33.211 | 30.690 |
| commercial_observed_share | 7.109 | 10.398 | 12.707 | 10.062 |
| industrial_observed_share | 2.599 | 0.734 | 0.156 | 1.186 |
| educational_observed_share | 6.553 | 6.524 | 4.730 | 5.893 |
| park_green_observed_share | 8.176 | 4.223 | 3.400 | 5.324 |

### 表四：群平均分區 identification bounds（非CI）

| Model | Variable | Cluster | Eligible N | Observed mean% | Lower% | Upper% | Width pp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary | residential_observed_share | 0 | 161 | 31.172 | 31.172 | 52.963 | 21.791 |
| primary | residential_observed_share | 1 | 132 | 26.990 | 26.990 | 52.152 | 25.162 |
| primary | residential_observed_share | 2 | 163 | 33.211 | 33.211 | 59.585 | 26.375 |
| primary | commercial_observed_share | 0 | 161 | 7.109 | 7.109 | 28.900 | 21.791 |
| primary | commercial_observed_share | 1 | 132 | 10.398 | 10.398 | 35.560 | 25.162 |
| primary | commercial_observed_share | 2 | 163 | 12.707 | 12.707 | 39.082 | 26.375 |
| primary | industrial_observed_share | 0 | 161 | 2.599 | 2.599 | 24.390 | 21.791 |
| primary | industrial_observed_share | 1 | 132 | 0.734 | 0.734 | 25.897 | 25.162 |
| primary | industrial_observed_share | 2 | 163 | 0.156 | 0.156 | 26.531 | 26.375 |
| primary | educational_observed_share | 0 | 161 | 6.553 | 6.553 | 28.343 | 21.791 |
| primary | educational_observed_share | 1 | 132 | 6.524 | 6.524 | 31.686 | 25.162 |
| primary | educational_observed_share | 2 | 163 | 4.730 | 4.730 | 31.104 | 26.375 |
| primary | park_green_observed_share | 0 | 161 | 8.176 | 8.176 | 29.967 | 21.791 |
| primary | park_green_observed_share | 1 | 132 | 4.223 | 4.223 | 29.385 | 25.162 |
| primary | park_green_observed_share | 2 | 163 | 3.400 | 3.400 | 29.774 | 26.375 |
| comparison | residential_observed_share | 0 | 177 | 24.650 | 24.650 | 49.468 | 24.818 |
| comparison | residential_observed_share | 1 | 279 | 34.522 | 34.522 | 58.665 | 24.143 |
| comparison | commercial_observed_share | 0 | 177 | 7.329 | 7.329 | 32.147 | 24.818 |
| comparison | commercial_observed_share | 1 | 279 | 11.796 | 11.796 | 35.939 | 24.143 |
| comparison | industrial_observed_share | 0 | 177 | 1.157 | 1.157 | 25.975 | 24.818 |
| comparison | industrial_observed_share | 1 | 279 | 1.205 | 1.205 | 25.348 | 24.143 |
| comparison | educational_observed_share | 0 | 177 | 5.610 | 5.610 | 30.429 | 24.818 |
| comparison | educational_observed_share | 1 | 279 | 6.072 | 6.072 | 30.215 | 24.143 |
| comparison | park_green_observed_share | 0 | 177 | 5.425 | 5.425 | 30.243 | 24.818 |
| comparison | park_green_observed_share | 1 | 279 | 5.260 | 5.260 | 29.403 | 24.143 |

### 表五：群間差異 identification bounds（非CI）

| Model | Variable | Comparison | Observed difference pp | Lower pp | Upper pp | Direction identifiable? |
| --- | --- | --- | --- | --- | --- | --- |
| primary | residential_observed_share | 0-1 | 4.183 | -20.980 | 25.974 | 否；界限含0 |
| primary | residential_observed_share | 0-2 | -2.038 | -28.413 | 19.752 | 否；界限含0 |
| primary | residential_observed_share | 1-2 | -6.221 | -32.596 | 18.941 | 否；界限含0 |
| primary | commercial_observed_share | 0-1 | -3.289 | -28.451 | 18.502 | 否；界限含0 |
| primary | commercial_observed_share | 0-2 | -5.598 | -31.973 | 16.192 | 否；界限含0 |
| primary | commercial_observed_share | 1-2 | -2.309 | -28.684 | 22.853 | 否；界限含0 |
| primary | industrial_observed_share | 0-1 | 1.865 | -23.297 | 23.656 | 否；界限含0 |
| primary | industrial_observed_share | 0-2 | 2.443 | -23.932 | 24.234 | 否；界限含0 |
| primary | industrial_observed_share | 1-2 | 0.578 | -25.797 | 25.740 | 否；界限含0 |
| primary | educational_observed_share | 0-1 | 0.029 | -25.133 | 21.820 | 否；界限含0 |
| primary | educational_observed_share | 0-2 | 1.823 | -24.552 | 23.614 | 否；界限含0 |
| primary | educational_observed_share | 1-2 | 1.794 | -24.580 | 26.957 | 否；界限含0 |
| primary | park_green_observed_share | 0-1 | 3.953 | -21.209 | 25.744 | 否；界限含0 |
| primary | park_green_observed_share | 0-2 | 4.776 | -21.598 | 26.567 | 否；界限含0 |
| primary | park_green_observed_share | 1-2 | 0.823 | -25.552 | 25.985 | 否；界限含0 |
| comparison | residential_observed_share | 1-0 | 9.872 | -14.947 | 34.015 | 否；界限含0 |
| comparison | commercial_observed_share | 1-0 | 4.467 | -20.351 | 28.610 | 否；界限含0 |
| comparison | industrial_observed_share | 1-0 | 0.047 | -24.771 | 24.191 | 否；界限含0 |
| comparison | educational_observed_share | 1-0 | 0.461 | -24.357 | 24.605 | 否；界限含0 |
| comparison | park_green_observed_share | 1-0 | -0.165 | -24.983 | 23.978 | 否；界限含0 |

### 表六：交通設施群組比較

| Variable | C0 mean / median (N) | C1 mean / median (N) | C2 mean / median (N) | Unit | Source limitation |
| --- | --- | --- | --- | --- | --- |
| observed_signal_location_density | 22.278 / 20.477 (161) | 19.559 / 17.745 (132) | 24.936 / 22.640 (163) | 位置/km² | 去重觀測位置非實體路口；快照時點未確認 |
| crosswalk_area_ratio | 0.617 / 0.624 (161) | 0.604 / 0.636 (132) | 0.674 / 0.684 (163) | % | 六明示圖層有效面聯集，非行人流量／安全 |
| median_annotated_road_width | 9.188 / 8.000 (161) | 9.644 / 8.000 (130) | 9.087 / 8.000 (162) | m | 註記樣本按唯一中點，非全道路或長度加權路寬 |
| mrt_entrance_buffer_500m_ratio | 50.429 / 50.723 (161) | 58.180 / 69.340 (132) | 45.549 / 39.362 (163) | % | 2026現況直線緩衝，非已驗證2024–2025環境或步行可達 |
| mrt_entrance_density | 2.226 / 0.000 (161) | 3.484 / 0.000 (132) | 2.341 / 0.000 (163) | 出入口/km² | 2026出入口非站數、旅次或已驗證事故前環境 |

### 表七：主要模型完整30組效果量

| Variable | Comparison | N1 | N2 | Mean difference | Median difference | Signed SMD | Absolute SMD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| residential_observed_share | 0-1 | 161 | 132 | 4.183 | 2.587 | 0.214102 | 0.214102 |
| residential_observed_share | 0-2 | 161 | 163 | -2.038 | -4.043 | -0.095444 | 0.095444 |
| residential_observed_share | 1-2 | 132 | 163 | -6.221 | -6.630 | -0.290200 | 0.290200 |
| commercial_observed_share | 0-1 | 161 | 132 | -3.289 | -3.163 | -0.279535 | 0.279535 |
| commercial_observed_share | 0-2 | 161 | 163 | -5.598 | -3.681 | -0.390445 | 0.390445 |
| commercial_observed_share | 1-2 | 132 | 163 | -2.309 | -0.518 | -0.149310 | 0.149310 |
| industrial_observed_share | 0-1 | 161 | 132 | 1.865 | 0.000 | 0.272656 | 0.272656 |
| industrial_observed_share | 0-2 | 161 | 163 | 2.443 | 0.000 | 0.412913 | 0.412913 |
| industrial_observed_share | 1-2 | 132 | 163 | 0.578 | 0.000 | 0.185276 | 0.185276 |
| educational_observed_share | 0-1 | 161 | 132 | 0.029 | 0.510 | 0.002823 | 0.002823 |
| educational_observed_share | 0-2 | 161 | 163 | 1.823 | 1.516 | 0.199529 | 0.199529 |
| educational_observed_share | 1-2 | 132 | 163 | 1.794 | 1.006 | 0.189816 | 0.189816 |
| park_green_observed_share | 0-1 | 161 | 132 | 3.953 | 1.657 | 0.365259 | 0.365259 |
| park_green_observed_share | 0-2 | 161 | 163 | 4.776 | 1.695 | 0.496467 | 0.496467 |
| park_green_observed_share | 1-2 | 132 | 163 | 0.823 | 0.038 | 0.101439 | 0.101439 |
| observed_signal_location_density | 0-1 | 161 | 132 | 2.720 | 2.732 | 0.179946 | 0.179946 |
| observed_signal_location_density | 0-2 | 161 | 163 | -2.658 | -2.163 | -0.148045 | 0.148045 |
| observed_signal_location_density | 1-2 | 132 | 163 | -5.378 | -4.895 | -0.289640 | 0.289640 |
| crosswalk_area_ratio | 0-1 | 161 | 132 | 0.012 | -0.012 | 0.030822 | 0.030822 |
| crosswalk_area_ratio | 0-2 | 161 | 163 | -0.057 | -0.060 | -0.137766 | 0.137766 |
| crosswalk_area_ratio | 1-2 | 132 | 163 | -0.069 | -0.048 | -0.164634 | 0.164634 |
| median_annotated_road_width | 0-1 | 161 | 130 | -0.456 | 0.000 | -0.119744 | 0.119744 |
| median_annotated_road_width | 0-2 | 161 | 162 | 0.101 | 0.000 | 0.035562 | 0.035562 |
| median_annotated_road_width | 1-2 | 130 | 162 | 0.557 | 0.000 | 0.149348 | 0.149348 |
| mrt_entrance_buffer_500m_ratio | 0-1 | 161 | 132 | -7.751 | -18.617 | -0.197326 | 0.197326 |
| mrt_entrance_buffer_500m_ratio | 0-2 | 161 | 163 | 4.880 | 11.360 | 0.119144 | 0.119144 |
| mrt_entrance_buffer_500m_ratio | 1-2 | 132 | 163 | 12.631 | 29.978 | 0.302693 | 0.302693 |
| mrt_entrance_density | 0-1 | 161 | 132 | -1.258 | 0.000 | -0.236624 | 0.236624 |
| mrt_entrance_density | 0-2 | 161 | 163 | -0.115 | 0.000 | -0.022558 | 0.022558 |
| mrt_entrance_density | 1-2 | 132 | 163 | 1.143 | 0.000 | 0.204780 | 0.204780 |

### 表八：Signed SMD矩陣與重疊

| Variable | C0-C1 SMD | C0-C2 SMD | C1-C2 SMD | Overlap 0-1 / 0-2 / 1-2 |
| --- | --- | --- | --- | --- |
| residential_observed_share | 0.214102 | -0.095444 | -0.290200 | 0.759 / 0.729 / 0.782 |
| commercial_observed_share | -0.279535 | -0.390445 | -0.149310 | 0.792 / 0.806 / 0.850 |
| industrial_observed_share | 0.272656 | 0.412913 | 0.185276 | 0.896 / 0.888 / 0.967 |
| educational_observed_share | 0.002823 | 0.199529 | 0.189816 | 0.884 / 0.818 / 0.843 |
| park_green_observed_share | 0.365259 | 0.496467 | 0.101439 | 0.721 / 0.785 / 0.905 |
| observed_signal_location_density | 0.179946 | -0.148045 | -0.289640 | 0.781 / 0.812 / 0.790 |
| crosswalk_area_ratio | 0.030822 | -0.137766 | -0.164634 | 0.815 / 0.807 / 0.781 |
| median_annotated_road_width | -0.119744 | 0.035562 | 0.149348 | 0.854 / 0.850 / 0.918 |
| mrt_entrance_buffer_500m_ratio | -0.197326 | 0.119144 | 0.302693 | 0.782 / 0.742 / 0.741 |
| mrt_entrance_density | -0.236624 | -0.022558 | 0.204780 | 0.841 / 0.912 / 0.835 |

### 表九：M04對照：高原1減低原0

| Variable | Low0 mean (N) | High1 mean (N) | High1-Low0 mean diff | Median diff | SMD |
| --- | --- | --- | --- | --- | --- |
| residential_observed_share | 24.650 (177) | 34.522 (279) | 9.872 | 14.637 | 0.484316 |
| commercial_observed_share | 7.329 (177) | 11.796 (279) | 4.467 | 4.691 | 0.319590 |
| industrial_observed_share | 1.157 (177) | 1.205 (279) | 0.047 | 0.000 | 0.008425 |
| educational_observed_share | 5.610 (177) | 6.072 (279) | 0.461 | -1.013 | 0.047965 |
| park_green_observed_share | 5.425 (177) | 5.260 (279) | -0.165 | 0.690 | -0.016817 |
| observed_signal_location_density | 17.957 (177) | 25.286 (279) | 7.330 | 11.199 | 0.429942 |
| crosswalk_area_ratio | 0.487 (177) | 0.726 (279) | 0.239 | 0.290 | 0.604727 |
| median_annotated_road_width | 9.762 (174) | 8.984 (279) | -0.779 | 0.000 | -0.225581 |
| mrt_entrance_buffer_500m_ratio | 41.575 (177) | 56.863 (279) | 15.288 | 36.750 | 0.379679 |
| mrt_entrance_density | 2.107 (177) | 2.964 (279) | 0.857 | 0.000 | 0.160764 |

### 表十：描述性空間診斷

| Variable | Eligible N | Spatial N | Isolates | Edges | Moran I | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| residential_observed_share | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.369272 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| commercial_observed_share | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.503804 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| industrial_observed_share | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.272040 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| educational_observed_share | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.049356 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| park_green_observed_share | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.198913 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| observed_signal_location_density | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.251970 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| crosswalk_area_ratio | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.513653 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| median_annotated_road_width | 453 | 450 | 6300300008,6301100034,6301100037 | 1209 | 0.091590 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| mrt_entrance_buffer_500m_ratio | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.600397 | 逐變數誘導Queen、active mean、row std；無置換/p值 |
| mrt_entrance_density | 456 | 453 | 6300300008,6301100034,6301100037 | 1221 | 0.235061 | 逐變數誘導Queen、active mean、row std；無置換/p值 |

### 表十一：十五項都市環境整合輪廓

| Dimension | C0 mean / median | C1 mean / median | C2 mean / median | Evidence quality |
| --- | --- | --- | --- | --- |
| 人口密度 | 23,657.779 / 22,140.699 | 24,041.331 / 22,340.982 | 33,562.075 / 34,652.346 | 核心；沿Unit5.2固定結果 |
| 高齡人口比例 | 22.248 / 22.405 | 24.341 / 24.649 | 24.141 / 24.447 | 核心；沿Unit5.2固定結果 |
| 幼年人口比例 | 12.645 / 11.591 | 11.861 / 10.893 | 10.986 / 10.341 | 核心；沿Unit5.2固定結果 |
| OSM道路密度 | 24.545 / 25.095 | 27.457 / 29.433 | 26.000 / 27.586 | 核心；沿Unit5.2固定結果 |
| OSM主要道路比例 | 6.147 / 0.000 | 12.960 / 10.739 | 4.828 / 0.000 | 核心；沿Unit5.2固定結果 |
| 住宅分區觀測比例 | 31.172 / 29.514 | 26.990 / 26.927 | 33.211 / 33.557 | 補充分區；方向未辨識 |
| 商業分區觀測比例 | 7.109 / 2.769 | 10.398 / 5.932 | 12.707 / 6.449 | 補充分區；方向未辨識 |
| 工業分區觀測比例 | 2.599 / 0.000 | 0.734 / 0.000 | 0.156 / 0.000 | 補充分區；方向未辨識 |
| 教育分區觀測比例 | 6.553 / 1.516 | 6.524 / 1.006 | 4.730 / 0.000 | 補充分區；方向未辨識 |
| 公園綠地分區觀測比例 | 8.176 / 2.969 | 4.223 / 1.312 | 3.400 / 1.274 | 補充分區；方向未辨識 |
| 號誌觀測位置密度 | 22.278 / 20.477 | 19.559 / 17.745 | 24.936 / 22.640 | 條件式補充設施 |
| 行穿道觀測面積比例 | 0.617 / 0.624 | 0.604 / 0.636 | 0.674 / 0.684 | 條件式補充設施 |
| 已註記道路寬度中位數 | 9.188 / 8.000 | 9.644 / 8.000 | 9.087 / 8.000 | 條件式補充設施 |
| 捷運500m緩衝區覆蓋 | 50.429 / 50.723 | 58.180 / 69.340 | 45.549 / 39.362 | 2026現況補充 |
| 捷運出入口密度 | 2.226 / 0.000 | 3.484 / 0.000 | 2.341 / 0.000 | 2026現況補充 |

### 表十二：原研究假說證據

| Hypothesis | Supporting evidence | Counter-evidence | Current interpretation | Follow-up |
| --- | --- | --- | --- | --- |
| H5-1 側撞與路口的相對差異是否伴隨道路網／設施差異？ | 群0號誌22.278位置/km²，較群1高2.720、較群2低2.658；行穿平均0.617%。 | 號誌SMD +0.180/-0.148；行穿SMD +0.031/-0.138。非最高設施密度，部分均數/中位排序不同。 | 有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證 | 設施快照未同時點；5.5地理/可靠性，Chapter6直接關聯。 |
| H5-2 追撞偏高群是否有不同主要道路及可觀測路寬？ | 群1路寬mean9.644m，高於群0的9.188與群2的9.087；原5.2主要道路比例亦較高。 | 三群median均8m；SMD群0-1=-0.120、1-2=+0.149；有效N161/130/162，非完整道路寬度。 | 有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證 | 不得推論車速或容量；涵蓋/空間敏感度待5.5。 |
| H5-3 人車碰撞代理相對較高群是否有不同人口密度或行穿設施？ | 群2行穿平均0.674%，高於群0的0.617%、群1的0.604%；核心人口密度亦較高。 | 差僅+0.057/+0.069pp；固定0-2/1-2 SMD=-0.138/-0.165，仍大量重疊，非行人流量。 | 有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證 | 5.5地理/分類敏感度；多變量直接關聯待Chapter6。 |
| H5-4 週末偏高群是否有不同已識別分區組成？ | 群2住宅/商業觀測mean33.211%/12.707%，均較群0/1高；工業/教育/公園綠地較低。 | 辨識覆蓋C0/1/2=78.209/74.838/73.625%；全部15組分區差異界限含0，方向均未辨識。 | 有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證 | 分區非實際土地使用；5.5有限敏感度，不能自行提升為住宅/商業型。 |
| H5-5 三群觀測事故負擔是否不同？ | 本單元沒有事故負擔數值或群組比較。 | 都市環境差異不替代事故負擔證據；Dataset C與事故來源非完全獨立。 | 有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證 | 5.4須另行明示授權；C四核心及死亡口徑保留原metadata。 |
| H5-6 三群戶籍人口年齡結構是否不同？ | 沿5.2：群0高齡22.248%、幼年12.645%；相對其他兩群呈部分差異。 | 群1/2高齡僅差0.200pp、SMD0.061；本單元未重估核心結果。 | 有條件描述；不接受/拒絕H0、不推論因果或獨立外部驗證 | 5.5地理/可靠性；直接多變量關聯待Chapter6。 |

### 表十三：最終研究狀態

| Status | Result |
| --- | --- |
| Unit5.2 technical acceptance | True |
| Unit5.3 execution authorization | True |
| Unit5.3 technical completion | True |
| Unit5.3 human review | Pending |
| Primary model | A-M03-K3 unchanged |
| Comparison model | A-M04-K2 unchanged |
| GMM role | Option C; external not enabled |
| Core external variables | 5 |
| Supplementary external variables | 10 |
| Land use identification bounds | 25群平均＋20成對；15主＋5對照均含0 |
| Primary supplementary comparisons | 30；全部SMD可定義 |
| Comparison supplementary comparisons | 10；全部SMD可定義 |
| Finding01–04 | Approved existing scopes preserved |
| Finding05 | Candidate; extension only |
| Formal iid inference | Not executed |
| DatasetC comparison | Not executed |
| Full external robustness | Unit5.5 pending |
| Unit5.4 execution authorization | False |
| TrackB | Not executed |
| Model fit calls | 0 |
| FullModeB / cross-machine | Unverified; original fixedZIP/licensing dependencies retained |
| Teacher/whole-team acceptance | No completed evidence; unconfirmed |
| Git Commit/Push | Not performed by Codex; live remote unverified |

### 補充：完整描述統計（比例以%，密度/路寬原單位）

| Variable | Cluster | N | Missing | Zero | Mean | Median | SD | Q1 | Q3 | P5 | P95 | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| residential_observed_share | 0 | 161 | 0 | 9 | 31.172 | 29.514 | 19.628 | 15.824 | 46.214 | 0.000 | 63.132 | 0.000 | 92.807 |
| residential_observed_share | 1 | 132 | 0 | 13 | 26.990 | 26.927 | 19.424 | 9.947 | 41.399 | 0.000 | 58.900 | 0.000 | 83.753 |
| residential_observed_share | 2 | 163 | 0 | 19 | 33.211 | 33.557 | 22.936 | 13.372 | 48.330 | 0.000 | 71.306 | 0.000 | 85.916 |
| commercial_observed_share | 0 | 161 | 0 | 48 | 7.109 | 2.769 | 10.663 | 0.000 | 9.785 | 0.000 | 28.260 | 0.000 | 63.745 |
| commercial_observed_share | 1 | 132 | 0 | 33 | 10.398 | 5.932 | 12.986 | 0.000 | 15.890 | 0.000 | 41.616 | 0.000 | 63.658 |
| commercial_observed_share | 2 | 163 | 0 | 56 | 12.707 | 6.449 | 17.215 | 0.000 | 17.141 | 0.000 | 56.098 | 0.000 | 69.384 |
| industrial_observed_share | 0 | 161 | 0 | 140 | 2.599 | 0.000 | 8.297 | 0.000 | 0.000 | 0.000 | 16.665 | 0.000 | 44.754 |
| industrial_observed_share | 1 | 132 | 0 | 124 | 0.734 | 0.000 | 4.453 | 0.000 | 0.000 | 0.000 | 0.407 | 0.000 | 35.341 |
| industrial_observed_share | 2 | 163 | 0 | 160 | 0.156 | 0.000 | 1.258 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 13.011 |
| educational_observed_share | 0 | 161 | 0 | 71 | 6.553 | 1.516 | 9.838 | 0.000 | 9.315 | 0.000 | 25.621 | 0.000 | 54.266 |
| educational_observed_share | 1 | 132 | 0 | 56 | 6.524 | 1.006 | 10.624 | 0.000 | 9.546 | 0.000 | 26.190 | 0.000 | 58.444 |
| educational_observed_share | 2 | 163 | 0 | 92 | 4.730 | 0.000 | 8.387 | 0.000 | 7.505 | 0.000 | 21.059 | 0.000 | 50.153 |
| park_green_observed_share | 0 | 161 | 0 | 21 | 8.176 | 2.969 | 11.806 | 1.345 | 9.841 | 0.000 | 36.807 | 0.000 | 61.874 |
| park_green_observed_share | 1 | 132 | 0 | 25 | 4.223 | 1.312 | 9.485 | 0.181 | 3.131 | 0.000 | 13.688 | 0.000 | 51.548 |
| park_green_observed_share | 2 | 163 | 0 | 36 | 3.400 | 1.274 | 6.804 | 0.055 | 3.379 | 0.000 | 12.867 | 0.000 | 50.379 |
| observed_signal_location_density | 0 | 161 | 0 | 7 | 22.278 | 20.477 | 14.713 | 11.071 | 34.185 | 1.423 | 44.578 | 0.000 | 68.551 |
| observed_signal_location_density | 1 | 132 | 0 | 9 | 19.559 | 17.745 | 15.589 | 7.862 | 27.548 | 0.000 | 48.039 | 0.000 | 88.355 |
| observed_signal_location_density | 2 | 163 | 0 | 11 | 24.936 | 22.640 | 20.664 | 8.323 | 37.098 | 0.000 | 59.589 | 0.000 | 116.584 |
| crosswalk_area_ratio | 0 | 161 | 0 | 0 | 0.617 | 0.624 | 0.391 | 0.267 | 0.876 | 0.094 | 1.320 | 0.003 | 1.651 |
| crosswalk_area_ratio | 1 | 132 | 0 | 0 | 0.604 | 0.636 | 0.400 | 0.214 | 0.897 | 0.034 | 1.284 | 0.002 | 1.605 |
| crosswalk_area_ratio | 2 | 163 | 0 | 0 | 0.674 | 0.684 | 0.438 | 0.320 | 0.965 | 0.020 | 1.453 | 0.004 | 1.929 |
| median_annotated_road_width | 0 | 161 | 0 | 0 | 9.188 | 8.000 | 2.933 | 8.000 | 10.000 | 6.000 | 12.730 | 5.450 | 30.000 |
| median_annotated_road_width | 1 | 130 | 2 | 0 | 9.644 | 8.000 | 4.672 | 8.000 | 10.000 | 6.000 | 20.000 | 5.450 | 37.000 |
| median_annotated_road_width | 2 | 162 | 1 | 0 | 9.087 | 8.000 | 2.754 | 8.000 | 10.000 | 6.000 | 14.950 | 6.000 | 20.000 |
| mrt_entrance_buffer_500m_ratio | 0 | 161 | 0 | 26 | 50.429 | 50.723 | 38.688 | 7.999 | 89.407 | 0.000 | 100.000 | 0.000 | 100.000 |
| mrt_entrance_buffer_500m_ratio | 1 | 132 | 0 | 24 | 58.180 | 69.340 | 39.995 | 16.599 | 99.068 | 0.000 | 100.000 | 0.000 | 100.000 |
| mrt_entrance_buffer_500m_ratio | 2 | 163 | 0 | 58 | 45.549 | 39.362 | 43.080 | 0.000 | 96.187 | 0.000 | 100.000 | 0.000 | 100.000 |
| mrt_entrance_density | 0 | 161 | 0 | 114 | 2.226 | 0.000 | 4.827 | 0.000 | 1.562 | 0.000 | 14.866 | 0.000 | 24.485 |
| mrt_entrance_density | 1 | 132 | 0 | 78 | 3.484 | 0.000 | 5.859 | 0.000 | 6.697 | 0.000 | 15.768 | 0.000 | 32.821 |
| mrt_entrance_density | 2 | 163 | 0 | 126 | 2.341 | 0.000 | 5.347 | 0.000 | 0.000 | 0.000 | 15.244 | 0.000 | 26.603 |

### 補充：M04完整描述統計

| Variable | Cluster | N | Missing | Zero | Mean | Median | SD | Q1 | Q3 | P5 | P95 | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| residential_observed_share | 0 | 177 | 0 | 12 | 24.650 | 20.762 | 19.729 | 7.601 | 38.689 | 0.000 | 59.616 | 0.000 | 79.110 |
| residential_observed_share | 1 | 279 | 0 | 29 | 34.522 | 35.399 | 20.786 | 19.420 | 48.208 | 0.000 | 69.195 | 0.000 | 92.807 |
| commercial_observed_share | 0 | 177 | 0 | 68 | 7.329 | 1.527 | 10.865 | 0.000 | 11.702 | 0.000 | 28.538 | 0.000 | 48.997 |
| commercial_observed_share | 1 | 279 | 0 | 69 | 11.796 | 6.217 | 15.630 | 0.179 | 16.113 | 0.000 | 52.415 | 0.000 | 69.384 |
| industrial_observed_share | 0 | 177 | 0 | 164 | 1.157 | 0.000 | 5.794 | 0.000 | 0.000 | 0.000 | 3.638 | 0.000 | 40.603 |
| industrial_observed_share | 1 | 279 | 0 | 260 | 1.205 | 0.000 | 5.523 | 0.000 | 0.000 | 0.000 | 9.747 | 0.000 | 44.754 |
| educational_observed_share | 0 | 177 | 0 | 70 | 5.610 | 1.013 | 9.149 | 0.000 | 8.612 | 0.000 | 21.298 | 0.000 | 58.444 |
| educational_observed_share | 1 | 279 | 0 | 149 | 6.072 | 0.000 | 9.901 | 0.000 | 9.126 | 0.000 | 26.073 | 0.000 | 54.266 |
| park_green_observed_share | 0 | 177 | 0 | 31 | 5.425 | 1.377 | 11.021 | 0.149 | 4.095 | 0.000 | 38.361 | 0.000 | 51.548 |
| park_green_observed_share | 1 | 279 | 0 | 51 | 5.260 | 2.068 | 8.952 | 0.548 | 5.592 | 0.000 | 26.758 | 0.000 | 61.874 |
| observed_signal_location_density | 0 | 177 | 0 | 10 | 17.957 | 12.838 | 17.584 | 4.687 | 25.157 | 0.000 | 50.783 | 0.000 | 88.355 |
| observed_signal_location_density | 1 | 279 | 0 | 17 | 25.286 | 24.037 | 16.699 | 13.327 | 36.494 | 0.000 | 53.396 | 0.000 | 116.584 |
| crosswalk_area_ratio | 0 | 177 | 0 | 0 | 0.487 | 0.424 | 0.382 | 0.123 | 0.816 | 0.014 | 1.126 | 0.002 | 1.605 |
| crosswalk_area_ratio | 1 | 279 | 0 | 0 | 0.726 | 0.715 | 0.403 | 0.423 | 1.006 | 0.128 | 1.449 | 0.010 | 1.929 |
| median_annotated_road_width | 0 | 174 | 3 | 0 | 9.762 | 8.000 | 4.316 | 8.000 | 10.875 | 6.000 | 20.000 | 5.450 | 37.000 |
| median_annotated_road_width | 1 | 279 | 0 | 0 | 8.984 | 8.000 | 2.781 | 8.000 | 10.000 | 6.000 | 12.730 | 5.450 | 30.000 |
| mrt_entrance_buffer_500m_ratio | 0 | 177 | 0 | 57 | 41.575 | 29.782 | 41.092 | 0.000 | 88.189 | 0.000 | 100.000 | 0.000 | 100.000 |
| mrt_entrance_buffer_500m_ratio | 1 | 279 | 0 | 51 | 56.863 | 66.532 | 39.733 | 11.760 | 97.155 | 0.000 | 100.000 | 0.000 | 100.000 |
| mrt_entrance_density | 0 | 177 | 0 | 128 | 2.107 | 0.000 | 4.678 | 0.000 | 0.875 | 0.000 | 13.279 | 0.000 | 23.950 |
| mrt_entrance_density | 1 | 279 | 0 | 190 | 2.964 | 0.000 | 5.709 | 0.000 | 4.456 | 0.000 | 16.173 | 0.000 | 32.821 |

### 補充：同資格分區中位數

| Variable | C0 median% | C1 median% | C2 median% | City median% |
| --- | --- | --- | --- | --- |
| residential_observed_share | 29.514 | 26.927 | 33.557 | 30.336 |
| commercial_observed_share | 2.769 | 5.932 | 6.449 | 4.042 |
| industrial_observed_share | 0.000 | 0.000 | 0.000 | 0.000 |
| educational_observed_share | 1.516 | 1.006 | 0.000 | 0.210 |
| park_green_observed_share | 2.969 | 1.312 | 1.274 | 1.778 |

### 補充：既定七里/九角色十項實際數值

| Role | Village | District | Original cluster | residential_observed_share | commercial_observed_share | industrial_observed_share | educational_observed_share | park_green_observed_share | observed_signal_location_density | crosswalk_area_ratio | median_annotated_road_width | mrt_entrance_buffer_500m_ratio | mrt_entrance_density | Identified coverage% | Uncertain share% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| typical | 文北里 | 中正區 | 0 | 60.089 | 6.415 | 0.000 | 0.000 | 0.000 | 17.464 | 0.986 | 7.270 | 77.245 | 0.000 | 67.130 | 32.870 |
| clear | 寶湖里 | 內湖區 | 0 | 21.196 | 4.421 | 0.000 | 0.000 | 16.964 | 16.087 | 0.441 | 10.000 | 0.000 | 0.000 | 87.386 | 12.614 |
| boundary | 中央里 | 北投區 | 0 | 28.688 | 13.994 | 0.000 | 0.000 | 2.728 | 21.958 | 0.535 | 8.000 | 88.593 | 3.660 | 82.575 | 17.425 |
| typical | 慈祐里 | 松山區 | 1 | 0.000 | 32.705 | 0.000 | 6.221 | 0.000 | 50.036 | 0.971 | 10.000 | 88.623 | 16.679 | 73.223 | 26.777 |
| clear | 慈祐里 | 松山區 | 1 | 0.000 | 32.705 | 0.000 | 6.221 | 0.000 | 50.036 | 0.971 | 10.000 | 88.623 | 16.679 | 73.223 | 26.777 |
| boundary | 華聲里 | 大安區 | 1 | 49.477 | 11.712 | 0.000 | 0.000 | 1.729 | 37.860 | 1.271 | 8.000 | 100.000 | 7.572 | 69.137 | 30.863 |
| typical | 朝陽里 | 大同區 | 2 | 0.000 | 58.949 | 0.000 | 0.000 | 4.099 | 38.723 | 1.039 | 6.000 | 22.726 | 0.000 | 72.568 | 27.432 |
| clear | 朝陽里 | 大同區 | 2 | 0.000 | 58.949 | 0.000 | 0.000 | 4.099 | 38.723 | 1.039 | 6.000 | 22.726 | 0.000 | 72.568 | 27.432 |
| boundary | 三玉里 | 士林區 | 2 | 16.295 | 0.965 | 0.000 | 34.463 | 1.237 | 18.720 | 0.612 | 12.000 | 0.000 | 0.000 | 81.086 | 18.914 |

數值單位依表一；fraction展示%，不把NA填0；同一里重複角色完整保留。

## 最後17項研究問題

| # | 研究問題 | 實際回答 |
| --- | --- | --- |
| 1 | 三群是否具有不同住宅分區觀測比例？ | 觀測mean C0/1/2為31.172%/26.989%/33.211%；C1較低、C2較高，最大／SMD／0.290。所有住宅差異界限含0，不能確定完整分區差方向。 |
| 2 | 三群是否具有不同商業分區觀測比例？ | mean為7.109%/10.398%/12.707%，最大／SMD／0.390（0-2）。有觀測輪廓差，但全部商業差界限含0；非商業活動或因果。 |
| 3 | 工業、教育、公園綠地分區是否具有外部區隔價值？ | 工業mean2.599%/0.735%/0.156%，三群median皆0；教育6.553%/6.524%/4.730%；公園綠地8.176%/4.222%/3.400%。觀測最大／SMD／0.413/0.200/0.496，但均受辨識限制，非完整外部分離。 |
| 4 | 三群分區辨識覆蓋率是否不同？ | 平均78.209%/74.838%/73.625%，中位79.083%/74.015%/75.288%；平均與中位排序不完全相同。是描述差，未作檢定。 |
| 5 | 觀測分區差異是否可能受到資料辨識品質影響？ | 可能。三群不確定聯集mean21.791%/25.162%/26.375%；覆蓋與地理不同，未分離品質影響與真實分區差，不能只把低觀測值當較少分區。 |
| 6 | 哪些分區差異在既有辨識上下界假設下仍能維持方向？ | 沒有。本次15主比較及5對照的條件式差異界限均包含0；不是證明相同，也不是CI涵蓋零的檢定。 |
| 7 | 側撞偏高群是否具有不同號誌位置或行穿設施特徵？ | 群0號誌22.278位置/km²，介於群1的19.559與群2的24.936；行穿0.617%，與群1/2的0.604%/0.674%接近。SMD小、仍重疊，非最高設施密度群。 |
| 8 | 追撞偏高群是否具有不同已註記道路寬度？ | 群1mean9.644m，較0/2高0.456/0.557m；三群median皆8m，／SMD／約0.120/0.149。有效N161/130/162，不能概括全部道路。 |
| 9 | 週末及人車碰撞代理比例偏高群是否具有不同交通設施輪廓？ | 群2號誌/行穿mean較高；但2026捷運500m覆蓋45.549%，低於群0/1的50.429%/58.180%。不是所有設施皆較多；保留不一致結果。 |
| 10 | 捷運設施是否提供額外都市環境資訊？ | 提供2026現況幾何背景。群1覆蓋與出入口密度mean最高；318里出入口密度0，其中210里仍有500m覆蓋；非研究期歷史驗證、旅次、站數或步行路網可達性。 |
| 11 | 哪些補充變數具有較大描述性差異？ | M03本集合最大／SMD／：公園綠地0.496、工業0.413、商業0.390，均為分區觀測值且方向未辨識；設施最大為捷運覆蓋0.303。M04行穿0.605較大，但分類目的不同且非獨立樣本。 |
| 12 | 哪些變數受到資料品質嚴重限制？ | 五分區都有未知/敏感幾何與GradeB定位；工業424觀測零，不能當確認不存在。路寬有3里缺失及註記覆蓋不均；號誌/行穿缺同時點完整普查；MRT2026晚於事故期。 |
| 13 | M03與M04是否具有不同外部輪廓？ | 是。M04高路口群行穿+0.239pp(SMD0.605)、號誌+7.330位置/km²(0.430)、路寬mean反低0.779m(-0.226)。M03路寬/行穿差較弱；不強制對齊或重選模型。 |
| 14 | 十五項都市環境特徵是否能更完整描述三群差異？ | 能增加分層、有限的描述資訊；核心人口/年齡/major與補充分區/設施組合不同。但品質不同、重疊、分區方向未辨識與來源年份限制，不能當十五項同等證據。 |
| 15 | 哪些結果與原先研究推測不一致？ | 群0側撞較高卻非最高道路/號誌密度；追撞群1註記路寬median未增加；群2人口與部分行穿較高但MRT覆蓋較低。原假說非方向性，未事後改寫。 |
| 16 | 目前能否更完整回應老師對分群研究價值的問題？ | 能說明八事故比例的資訊壓縮與部分外部組合描述，並指出哪些差異弱、無法辨識或來源受限；仍不足證明自然都市環境類型、完整機制、因果或獨立預測價值。 |
| 17 | 哪些問題必須等待Unit5.4–5.6或Chapter6？ | 負擔5.4、地理/可靠性等有限敏感度5.5、整合5.6；連續、多變量及年度/空間直接關聯Chapter6。全部另行授權，本次停止5.3。 |

## 方法來源與適用範圍

[NumPy官方quantile文件](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html)支持本次linear插值的計算契約；[PySAL官方Moran文件](https://pysal.org/esda/v2.9.0/generated/esda.Moran.html)說明全域Moran與row-standardization。本次以NumPy/SciPy原圖獨立實作描述統計，沒有使用PySAL預設置換/分析p值。分區辨識式採專案固定B2 schema，不以網頁目前版本替換來源快照。

## 實際Notebook執行與環境

實際乾淨DSSI Urban Crash kernel：10個code cells、18內嵌PNG、0errors、fit0；Notebook bytes 6,560,778，SHA `fee878d240d51289d9ea40eac5712ebf487bb60a3fa82e1af64e7bbc6b0454ee`。

| Package | Version |
| --- | --- |
| Python | 3.12.2 |
| numpy | 2.5.5 |
| pandas | 3.1.1 |
| scipy | 1.18.1 |
| sklearn | 1.9.1 |
| geopandas | 1.2.0 |
| matplotlib | 3.11.2 |

既有環境、未安裝或改套件；FullModeB/跨機器未驗證。

## 實際研究圖表

- [十項補充變數：路寬缺失3里，其餘完整；零值完整保留](../finding/assets/taipei_land_use_transportation_facilities_comparison/01-data-quality.png)
- [資料涵蓋不同：不以覆蓋率刪里，路寬樣本非全部道路](../finding/assets/taipei_land_use_transportation_facilities_comparison/02-coverage-and-samples.png)
- [五項分區觀測比例：群內異質與觀測零值保留](../finding/assets/taipei_land_use_transportation_facilities_comparison/03-observed-zoning-profiles.png)
- [群平均 identification bounds：圓點是觀測平均，線段不是 CI](../finding/assets/taipei_land_use_transportation_facilities_comparison/04-group-identification-bounds.png)
- [差異 identification bounds 全部包含0，觀測差方向未被辨識](../finding/assets/taipei_land_use_transportation_facilities_comparison/05-pair-identification-bounds.png)
- [號誌位置與行穿面積：差異有限，不能當交通流量或風險](../finding/assets/taipei_land_use_transportation_facilities_comparison/06-signals-and-crosswalks.png)
- [已註記道路寬度：三群中位皆8m，無樣本留 NA](../finding/assets/taipei_land_use_transportation_facilities_comparison/07-annotated-width.png)
- [捷運2026現況補充：出入口非站數，直線覆蓋非步行可達性](../finding/assets/taipei_land_use_transportation_facilities_comparison/08-MRT-current-supplement.png)
- [完整 ECDF：分區觀測組成](../finding/assets/taipei_land_use_transportation_facilities_comparison/09-zoning-ECDF.png)
- [完整 ECDF：條件式補充設施](../finding/assets/taipei_land_use_transportation_facilities_comparison/10-facilities-ECDF.png)
- [完整30組比較：對稱零中心尺度，較小差異也全部呈現](../finding/assets/taipei_land_use_transportation_facilities_comparison/11-complete-signed-SMD.png)
- [M04完整10組對照：分類目的不同，不用外部效果重選模型](../finding/assets/taipei_land_use_transportation_facilities_comparison/12-M04-comparison.png)
- [五項分區觀測比例與原事故分類](../finding/assets/taipei_land_use_transportation_facilities_comparison/13-zoning-maps.png)
- [辨識品質的地理分布：未知面積不改成已確認無分區](../finding/assets/taipei_land_use_transportation_facilities_comparison/14-coverage-maps.png)
- [五項設施補充地圖：來源時點不同，非事故風險](../finding/assets/taipei_land_use_transportation_facilities_comparison/15-facilities-maps.png)
- [十五項外部輪廓：核心與補充品質不同，原群名稱保持](../finding/assets/taipei_land_use_transportation_facilities_comparison/16-integrated-fifteen-profiles.png)
- [原非方向性假說：觀察差異與反對證據同列](../finding/assets/taipei_land_use_transportation_facilities_comparison/17-hypothesis-evidence.png)
- [既定七里/九角色全部保留：案例不替代全群分布](../finding/assets/taipei_land_use_transportation_facilities_comparison/18-fixed-village-cases.png)

## Acceptance逐項

| # | 原驗收條件 | 結果 | 具體證據與限制 |
| --- | --- | --- | --- |
| 1 | Unit 5.2 技術接受正確登錄 | 通過（本地技術/範圍） | unit52_student_review：學生本次明示接受技術及限制，非教師全組驗收。 |
| 2 | Unit 5.3 授權正確 | 通過（本地技術/範圍） | unit53_student_approval／Protocol SHA／readiness，5.4與TrackB仍False。 |
| 3 | 原 Chapter 5 正式方法保持 | 通過（本地技術/範圍） | 原核准Chapter5 Protocol1.0 SHA保持；等里／ddof1／linear quantile／pooledSD，不執行iid推論。 |
| 4 | GMM Option C 保持 | 通過（本地技術/範圍） | GMM OptionC、MAP/soft不進CSV/比較/選樣，原GMM檔案受保護。 |
| 5 | 前序成果及資料指紋一致 | 通過（本地技術/範圍） | 545必要來源expected SHA與910前序檔一致，原ZIP/來源限制保持。 |
| 6 | 正式主模型及對照模型不變 | 通過（本地技術/範圍） | 原兩KM內容指紋、每里labels/names與主161/132/163、對照177/279不變。 |
| 7 | 執行閘門負向測試通過 | 通過（本地技術/範圍） | 12拒絕案例，缺核准/錯指紋labels/未授權變數/GMM/C/fit/5.4/6。 |
| 8 | 完整456里骨架 | 通過（本地技術/範圍） | CSV456唯一10碼ID、one-to-one接labels、糖廍正常、逐變數資格。 |
| 9 | 十項補充變數定義正確 | 通過（本地技術/範圍） | 十欄Registry定義/單位/NA/readiness/來源保持，僅必要分母與品質metadata。 |
| 10 | 來源時間正確 | 通過（本地技術/範圍） | B2日期語義分開、號誌/行穿/路寬不同快照、MRT2026非事故前驗證。 |
| 11 | 逐變數有效樣本正確 | 通過（本地技術/範圍） | 九欄有效456；路寬453，主群161/130/162、對照低174/高279。 |
| 12 | 缺失及零值正確區分 | 通過（本地技術/範圍） | 原觀測零保留；平等/湖山/湖田無路寬樣本NA，不補零或刪全列。 |
| 13 | 分區測量口徑正確 | 通過（本地技術/範圍） | 各類已識別面積/完整固定里面積；非已識別總面積、實際土地活動。 |
| 14 | 分區覆蓋率正確 | 通過（本地技術/範圍） | 原identified area/area與群mean/median、原門檻診斷均獨立核對，不作排除。 |
| 15 | 不確定聯集比例正確 | 通過（本地技術/範圍） | 原不確定幾何聯集面積/area，與原B2逐值一致，不將重疊成分相加。 |
| 16 | 原分區上下界正確 | 通過（本地技術/範圍） | 原L=I/A,U=min(1,L+Q/A),width=U-L逐里核對，核心0–1、品質微差按原旗標容差。 |
| 17 | 群平均上下界正確 | 通過（本地技術/範圍） | 25群平均上下界，同有效L/U集合、等里原observed mean及有效N保存。 |
| 18 | 群間差異界限正確 | 通過（本地技術/範圍） | 20差異界限，15主及5對照；meanL_g-meanU_h至meanU_g-meanL_h獨立核對。 |
| 19 | 上下界非CI解讀完整 | 通過（本地技術/範圍） | 條件式辨識非CI/sharp/官方真值；全部差界限含0，不推定相同，不用中點。 |
| 20 | 未重新正規化分區 | 通過（本地技術/範圍） | 五觀測比例原值保持；非核心識別面積另列，不正規化、不補未知。 |
| 21 | 住宅分區比較完成 | 通過（本地技術/範圍） | 住宅完整三群分布/原差/SMD及上下界；mean31.172/26.989/33.211%。 |
| 22 | 商業分區比較完成 | 通過（本地技術/範圍） | 商業完整三群分布/原差/SMD及上下界；mean7.109/10.398/12.707%。 |
| 23 | 工業分區比較完成 | 通過（本地技術/範圍） | 工業完整結果，424觀測零、三群median0，mean2.599/0.735/0.156%。 |
| 24 | 教育分區比較完成 | 通過（本地技術/範圍） | 教育完整結果，mean6.553/6.524/4.730%；小差與界限反證保留。 |
| 25 | 公園綠地分區比較完成 | 通過（本地技術/範圍） | 公園綠地完整結果，mean8.176/4.222/3.400%；|SMD|max0.496不當已辨識完整分區差。 |
| 26 | 號誌位置密度比較完成 | 通過（本地技術/範圍） | 號誌主A去重觀測位置/area，mean22.278/19.559/24.936，不當路口數/流量。 |
| 27 | 行人穿越道比較完成 | 通過（本地技術/範圍） | 行穿有效面聯集/area，mean0.617/0.604/0.674%，非行人流量或風險。 |
| 28 | 已註記道路寬度比較完成 | 通過（本地技術/範圍） | 原註記樣本里內median、群mean9.188/9.644/9.087m、median皆8m；三NA及涵蓋保留。 |
| 29 | 捷運緩衝區覆蓋比較完成 | 通過（本地技術/範圍） | 沿原500m幾何聯集及跨界契約，mean50.429/58.180/45.549%，無新buffer。 |
| 30 | 捷運出入口密度比較完成 | 通過（本地技術/範圍） | 入口數/area非站數；318零入口中210仍有鄰近覆蓋，2026來源明示。 |
| 31 | 交通設施測量限制完整 | 通過（本地技術/範圍） | 位置非路口、行穿非人流、路寬非完整道路/速度、MRT非歷史/路網/旅次。 |
| 32 | 等里描述統計正確 | 通過（本地技術/範圍） | 50群摘要、全市mean/median/SD/分位與實際N；等里無人口/面積/事故權重。 |
| 33 | 主要30組比較完整 | 通過（本地技術/範圍） | 完整10變數×3固定pairs=30，包含弱差，不按最大值挑報。 |
| 34 | 對照10組比較完整 | 通過（本地技術/範圍） | 完整10變數×高1-低0=10，路寬另有有效N。 |
| 35 | SMD計算正確 | 通過（本地技術/範圍） | 獨立pooledSD、signed/absoluteSMD40組核對，保存兩組mean/SD/median及分母。 |
| 36 | 未定義效果量處理正確 | 通過（本地技術/範圍） | 全部實際40可定義；人工n不足/零pooledSD為NA附reason，不填0。 |
| 37 | 分布重疊正確 | 通過（本地技術/範圍） | 全10ECDF、20共同全市bins overlap/最大CDF差/IQR及極端值保留，揭露分箱依賴。 |
| 38 | 原始差異及百分點正確 | 通過（本地技術/範圍） | 原fraction保存；展示比例乘100與pp差、密度/路寬原單位，SMD尺度不變。 |
| 39 | 未選擇性回報研究結果 | 通過（本地技術/範圍） | 完整30+10、零/NA/小差與反證均保存，無外部結果回選模型。 |
| 40 | M03／M04 定位正確 | 通過（本地技術/範圍） | M03主多面向、M04路口導向、同里非獨立樣本，不強制三群對兩群。 |
| 41 | 描述性空間診斷完成 | 通過（本地技術/範圍） | 十Moran原Queen誘導圖、active mean、row std及有效邊數，獨立sparse核對，無p值/置換。 |
| 42 | 空間孤立點處理正確 | 通過（本地技術/範圍） | 三原孤立里保留456骨架，通常active453/路寬450，缺失不新增孤立。 |
| 43 | 真實分區及設施地圖完成 | 通過（本地技術/範圍） | 18圖覆蓋16類型，固定EPSG3826/456/12、原色、原尺度、零點紋/低覆蓋斜線/NA灰叉。 |
| 44 | H5-1 補充證據完整 | 通過（本地技術/範圍） | H5-1原0vs1/2號誌/行穿完整差/N/SMD/重疊，群0非最高，原非方向性保留。 |
| 45 | H5-2 補充證據完整 | 通過（本地技術/範圍） | H5-2原1vs0/2路寬補充；mean略高、median皆8m，非速度因果。 |
| 46 | H5-3 補充證據完整 | 通過（本地技術/範圍） | H5-3原2vs0/1行穿略高、SMD小且重疊，核心人口沿5.2。 |
| 47 | H5-4 研究證據完整 | 通過（本地技術/範圍） | H5-4五分區完整比較/覆蓋/界限，方向未辨識；不命名住宅/商業自然型。 |
| 48 | 支持及反對證據完整 | 通過（本地技術/範圍） | 每假說support/counter/有效N/原差/效果/限制/待做均列，H5-5未評、H5-6沿5.2。 |
| 49 | 核心與補充變數明確區分 | 通過（本地技術/範圍） | 核心5沿5.2；B2/設施條件補充、MRT2026現況補充，Registry readiness不升級。 |
| 50 | 十五項外部輪廓完整 | 通過（本地技術/範圍） | 三卡保留原事故/可靠性/核心，增十補充/界限/日期/重疊/反證，負擔not_evaluated。 |
| 51 | 既定代表性行政里保持 | 通過（本地技術/範圍） | 七不同里/九角色原ID/順序保持，十補充值/覆蓋皆列，不按結果重挑。 |
| 52 | Finding 05 維持候選 | 通過（本地技術/範圍） | finding_05_evidence_extension引用原候選SHA，approvedFalse；01–04原版受保護，未拆新Finding。 |
| 53 | 未提前執行事故負擔分析 | 通過（本地技術/範圍） | 分析strict usecols無C值；C僅交接Registry/schema metadata，H5-5留5.4。 |
| 54 | 未執行未授權統計檢定 | 通過（本地技術/範圍） | 無Welch/KW/普通CI/p值/星號/多重調整/迴歸/相關/因果。 |
| 55 | 未執行 GMM 外部比較 | 通過（本地技術/範圍） | CSV/執行摘要/Notebook無GMM外部，OptionC保持。 |
| 56 | 未重新擬合分群模型 | 通過（本地技術/範圍） | 所有分群/Scaler fit阻擋；原中心/labels/先驗保持，fit calls0。 |
| 57 | Notebook 乾淨執行 | 通過（本地技術/範圍） | 實際乾淨DSSI kernel10 code cells、18內嵌PNG、0error；Notebook SHA與receipt一致。 |
| 58 | 獨立數值驗證完成 | 通過（本地技術/範圍） | 原B2/B3、50摘要/40效果/25群界限/20差界限/10Moran/九案例/三卡/來源日期獨立核對。 |
| 59 | 人工測試完成 | 通過（本地技術/範圍） | 14人工情境全過；非法比例與零SD實際應用guard受測；另12授權拒絕。 |
| 60 | 正式成果及 manifest 完整 | 通過（本地技術/範圍） | JSON/CSV重開、Notebook驗證/圖hash、逐檔bytes/SHA manifest；自排除/不含報告避免循環。 |
| 61 | PROJECT.md 正確更新 | 通過（本地技術/範圍） | PROJECT現行focus/分工/結果/限制/資料索引/貢獻待提交更新；歷史段落逐字保留。 |
| 62 | 未執行 Git 寫入 | 通過（本地技術/範圍） | main/HEAD/cache不變，stage空；只PROJECT tracked修改及既有/新untracked；無Git寫入。 |
| 63 | Unit 5.4 交接完整且未授權 | 通過（本地技術/範圍） | unit54_handoff含模型/方法/15外部/反證/C四主/Registry/schema，execution_authorized=False。 |

## 正式成果bytes及SHA-256

| 檔案（相對工作包） | Bytes | SHA-256 |
| --- | --- | --- |
| [PROJECT.md](../PROJECT.md) | 342191 | `c06918a3a03dc0cb8e4cced40e48760dec7d79e5301dff8efa604d90bb655944` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/01-data-quality.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/01-data-quality.png) | 100383 | `a524f4cd520f7d06cb6d080105c610f8b1e3a045028a5eea97f1b7bddfba8b6e` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/02-coverage-and-samples.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/02-coverage-and-samples.png) | 80460 | `c64142377a42f5870c6bff9c884f3792b9e1f98f7b648db9a600311094e7ede7` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/03-observed-zoning-profiles.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/03-observed-zoning-profiles.png) | 153486 | `1f2ae9842a0187d68f0428ecc699d35dff50edd796317df885dcde5f25ac6ba1` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/04-group-identification-bounds.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/04-group-identification-bounds.png) | 71534 | `b82609c0727b76dd3c37e8d290161056095744346267efb779d6149b5eb33147` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/05-pair-identification-bounds.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/05-pair-identification-bounds.png) | 122604 | `07ec419ee0b7cf2d1d4c7d82cdabb5184d9cdc3be36c495f688503cbb349fada` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/06-signals-and-crosswalks.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/06-signals-and-crosswalks.png) | 74205 | `dfa6fffb1b852db2b12564e66877a11e4a8b8244cade1887370ca45185b263ca` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/07-annotated-width.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/07-annotated-width.png) | 73160 | `b97e898307d390821f5cbaef9a4c150cc2e21690d68a155726f34a0951055474` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/08-MRT-current-supplement.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/08-MRT-current-supplement.png) | 114864 | `ec3ee71b8d3a0cc0f90baf8d4f9ceb2521191c7a32a7bb5795f31bc368ed7568` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/09-zoning-ECDF.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/09-zoning-ECDF.png) | 187869 | `2b9a111c3e546dc5b3234ad252d04de725e9c8fbf6b9475c89e07d0eb18483db` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/10-facilities-ECDF.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/10-facilities-ECDF.png) | 198935 | `7edb6c895912304a1b1ba4653060c163b926f65295b95d284c81de50396491a0` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/11-complete-signed-SMD.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/11-complete-signed-SMD.png) | 139405 | `903c9789b4111e7c21cf082becb2766ecdd01e9cc24ea85b4d7a11bdb69c1646` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/12-M04-comparison.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/12-M04-comparison.png) | 164892 | `19e64144346e4ab6fd1b865a429c0259d7f79e44773ccf485dac99ac2390c82d` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/13-zoning-maps.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/13-zoning-maps.png) | 942327 | `e88bd02d6b94a6a4c9c2ede713dda0d5b631b4db55cc7aec18c5b26d66e327dc` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/14-coverage-maps.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/14-coverage-maps.png) | 492984 | `e33e0377878dc90a0aba14794d9a52b9b678b0724f8216fdfc8aad171a9c4252` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/15-facilities-maps.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/15-facilities-maps.png) | 888102 | `81361b6e4a575dc4976926539eac1e3c54ad96b1aced2d20a816464c3eadac8b` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/16-integrated-fifteen-profiles.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/16-integrated-fifteen-profiles.png) | 194711 | `0561639559eb6eb74a1315503955dd6bbd88ba9f406036e022edbf3535654795` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/17-hypothesis-evidence.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/17-hypothesis-evidence.png) | 324638 | `5aac86b8c05602225a77e7ec90a6a7b542a11cbee89f1780da6a40a7f736f242` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/18-fixed-village-cases.png](../finding/assets/taipei_land_use_transportation_facilities_comparison/18-fixed-village-cases.png) | 206915 | `3fc5c4f0b79769ddcb452837a8bcba4b99cfcc65ac7eab510a21e671bf9af295` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/analysis_ready_validation.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/analysis_ready_validation.json) | 23977 | `d945ba9a1d11a98b0edc8c739cea59a26c940b4a709289c9ffa4a40aecbe6b8d` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/analysis_variable_summary.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/analysis_variable_summary.json) | 50177 | `fcdf0bbe38a093723bc59135f583ea33a8f65f2601474902abd0e7d8ee100109` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/city_reference_statistics.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/city_reference_statistics.json) | 3765 | `d60a18221051ae8dbf8db575b86f97fa80e9c4df324ae81b80c05fb6ca509140` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/comparison_model_descriptive_statistics.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/comparison_model_descriptive_statistics.csv) | 3842 | `796f94e6e961aebe353dd12ea05d7f678ad9ed3b9645e2c000453b3729b26a82` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/comparison_model_pairwise_effect_sizes.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/comparison_model_pairwise_effect_sizes.csv) | 3165 | `c3270322e22a0dd82fc866bf1e77d253d7de20dcb627da804dbf84a9922d6e1b` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/environment_versions.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/environment_versions.json) | 99 | `faebf8e178106fb1d431fdb46a0414f9d5bc8e158a8eb8d3cd8f966ee937d65c` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/execution_readiness.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/execution_readiness.json) | 1532 | `10fffd12f2371f59f7c81bae305630fe6e26befa38651773d39b443dbb30132f` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/execution_summary.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/execution_summary.json) | 421 | `8bead43a6d3e537e0600dbec59fa044873cd58eca5ebdcd6ff0c2155a20fa9fe` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/external_distribution_summary.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/external_distribution_summary.json) | 527213 | `1dadc5ae5236c874fbd569429ab57b85bc4efbc45eaa57f0f31a8af90ff4e765` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/figure_manifest.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/figure_manifest.json) | 5083 | `4b702fd5f556d9d969f72bc997d6435cccb3709ac673053ff15d147edf75ff9f` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/final_audit.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/final_audit.json) | 852 | `64e9e507dd8eb87be0a826a81f71eb30c22e5d7d0695745f73fc0c4c2ac230cf` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/finding_05_evidence_extension.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/finding_05_evidence_extension.json) | 24792 | `817208003531f0f343615f15ef50b07e18917f282c3a3cdcc76c1dac3b18bec6` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/geographic_join_verification.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/geographic_join_verification.json) | 222 | `526365f5975a7174a566eb8e2d59ff8e90bac60ea292c760aef4ade831cca9bc` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/hypothesis_evidence_registry.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/hypothesis_evidence_registry.json) | 66361 | `12abffa1e673a8c6338a0b2ee6cf6eb05b59c1f1616c2c2b1c01f5e8e09f31b8` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/integrated_external_cluster_profiles.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/integrated_external_cluster_profiles.json) | 248026 | `4653de5c8db0a6c245a6987ad6cc342f566f67a0b01f6a3522854d6d44d02939` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/land_use_profiles.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/land_use_profiles.json) | 38263 | `a62d1436d5aa7fb795d72c184eda9d420af21c2c64518bd36cf3c006d9e058fd` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/notebook_execution_validation.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/notebook_execution_validation.json) | 433 | `bdd9a588e7d3afa96f59e1352741d997df0f7540e7c35c0877d601d11b52ebc1` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/notebook_input_bindings.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/notebook_input_bindings.json) | 9921 | `e86cadb78795c3a0a3a69c64c7c3895c29ad45b02e460f3ac18dea3ca291aa4a` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/primary_model_descriptive_statistics.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/primary_model_descriptive_statistics.csv) | 5697 | `486d86a8ebfd4e00363a09fde714ecbfbd94ad30f94c58d279f56642efb59ed4` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/primary_model_pairwise_effect_sizes.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/primary_model_pairwise_effect_sizes.csv) | 9080 | `73d53bec8fd5ce111f8d921c2bc6fee3dd21f095affafdb2e6885d4328b28a06` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/representative_village_supplementary_profiles.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/representative_village_supplementary_profiles.json) | 13850 | `58c5f298714a429eef27e5a9266f9ad5fbf6509108d4f7a910348262b847af27` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/source_definition_verification.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/source_definition_verification.json) | 2195 | `e32a9f40dc0a3c56128eebbf94b1990362dea1b3eab908b28108ff57d87f2d5f` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/supplementary_data_quality.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/supplementary_data_quality.json) | 43515 | `99676052378f51f4d68558728fa23418ea723825f572f97d825fec5a6cd2a28c` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/supplementary_spatial_diagnostics.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/supplementary_spatial_diagnostics.json) | 6084 | `d411baad789e4dd858bc9ba19124f1bc3e8bf54e45ea33e264a2dc35b1fe7702` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/teacher_question_response.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/teacher_question_response.json) | 1117 | `3247a585746c97b652cdd0500d71f7001604f0538911967142865e557310926a` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/transportation_facility_profiles.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/transportation_facility_profiles.json) | 21286 | `4c961fbfa53840ef0c1575302dcc3bb98df373254aa61b252c106e2be71f0d2b` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit52_student_review.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit52_student_review.json) | 322 | `3c2312ad3d389d3f69ea3b59254b1171cbd60a528eea5a5ef826854ccc5d27a4` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_acceptance_review.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_acceptance_review.json) | 16399 | `9982b5d9491a3d54dc065f648b109949e4ceadcb21e492310c8c78f936b5c7f8` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analysis_protocol.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analysis_protocol.json) | 2615 | `a029089881ccd524819fae856e68740de6bfb778957452a473a85e47efdb91e7` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analytical_dataset.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analytical_dataset.csv) | 707072 | `adcde19827b59e5e48d0ceb2cba7e379c2eebf2d745e43d7649f514e1f832f73` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analytical_dataset_schema.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analytical_dataset_schema.json) | 5866 | `194c5d1c6e896c038780817d7fc0042b36f3bb3f209ee42ea7fd13380023bb18` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_delivery_scope.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_delivery_scope.json) | 7215 | `4320e71a7f0e3a259b27ce196f343f9439730ebe0b780bed49b6ff3740200abc` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_reproducibility.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_reproducibility.json) | 7784 | `29e4e77b852ba3eb094674a35335861910b3eab9a3b0873a94580134e5be917e` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_student_approval.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_student_approval.json) | 872 | `8149faa7d14e548d6260882ac70624e5ffe183024ea66b58e1587f88f146b0de` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_variable_registry.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_variable_registry.json) | 64482 | `beb226ae532de18c4a923073bf94902b756fe901cf8a2c7d2b8c8bb6aa19d0c6` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/unit54_handoff.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/unit54_handoff.json) | 509973 | `1420cf7f97b6d1f95f6a0582c4ec37d8474231ae9b508fd89dcaf993bef8a967` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/workspace_preflight.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/workspace_preflight.json) | 140656 | `c8a6571a720dadad2df339c6d1ea54eb7c1768303b7a18532ed4720cb31c0d10` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_coverage_diagnostics.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_coverage_diagnostics.json) | 17221 | `ee5f8d0ed4cf7097ed619fabd9892a225026ca597100c760b93e2d9421552a56` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_group_identification_bounds.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_group_identification_bounds.csv) | 3381 | `8f23704aabc83c7295aac808d715694b87ffd0d2eba8b95109aa6adb4da91538` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_pairwise_identification_bounds.csv](../finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_pairwise_identification_bounds.csv) | 3072 | `528a2aca5add21fd63bcc6851f6c15c0abd751fe224a33786470aec47a2cbe62` |
| [finding/taipei_land_use_transportation_facilities_comparison.ipynb](../finding/taipei_land_use_transportation_facilities_comparison.ipynb) | 6560778 | `fee878d240d51289d9ea40eac5712ebf487bb60a3fa82e1af64e7bbc6b0454ee` |
| [finding/taipei_land_use_transportation_facilities_comparison_plots.py](../finding/taipei_land_use_transportation_facilities_comparison_plots.py) | 16510 | `4c662b3c89d53f8558ef1c590277becdbc41fb278aa96368cc2758cf8b4986f9` |
| [finding/taipei_land_use_transportation_facilities_comparison_support.py](../finding/taipei_land_use_transportation_facilities_comparison_support.py) | 27466 | `a0e9df4a7c976dc2e62f36e99961f4d416585426747839ca3188a6cfbf7b2c74` |
| [finding/validate_taipei_land_facilities_execution.py](../finding/validate_taipei_land_facilities_execution.py) | 86183 | `88fecf2bc2a8a5ac060cd842b246ed8ff94d6404c1faae8c36d5c63e2c33cd29` |
| [finding/verify_taipei_land_use_transportation_facilities_comparison.py](../finding/verify_taipei_land_use_transportation_facilities_comparison.py) | 14668 | `10f401637ff09fa53a6cb530eda8aad19baf403c5b1132d8c2082b295b5377c6` |
| [finding/assets/taipei_land_use_transportation_facilities_comparison/delivery_manifest.json](../finding/assets/taipei_land_use_transportation_facilities_comparison/delivery_manifest.json) | 16936 | `da405081bc44ac89435b7e275a02575ccfe5fc61ed723087bae540bf954ee2f4` |

## 學生交付與停止點

請審閱[正式Notebook](../finding/taipei_land_use_transportation_facilities_comparison.ipynb)、30＋10完整比較、分區辨識界限、來源時點/重疊反證及PROJECT diff。Finding05仍候選，5.4仍須另行明示授權；本次停止Unit5.3，不開始5.4或Chapter6–9。學生自行VS Code stage/commit/push；建議訊息：`Complete Unit 5.3 qualified zoning and transportation facility comparisons`。Codex未執行Git寫入，未推定人工成員貢獻。
