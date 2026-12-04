# Project Context

這份文件保存本組專案脈絡、教師設定的預設值與學生已確認的偏好。除明列的預設值外，未填項目不代表已確認；AI 應詢問當前任務需要的資訊。

## Repository Context

學生先自行建立小組 repo，再於 VS Code clone 並開啟，把完整工作包內容放在 repo 根目錄。正式學生產出前核對設定；AI 可唯讀檢查與提供說明，stage、commit、push、pull／sync 由學生親自操作。此空白範本不代表學生已經建好 repo；教師維護範本時不代填學生的 URL 或狀態。

| Field | Details |
| --- | --- |
| Remote repository | `origin`：https://github.com/chester931225/DSSI2026-group-2.git （2026-11-25 本機設定唯讀核對；不等於已核對遠端提交狀態）。 |
| Target branch | 本機目前為 `main`，追蹤 `origin/main`；本次不變更分支或同步。 |
| Setup status | Git 根目錄為 `DSSI2026-group-2/`；研究工作包根目錄為其下 `econ-5166-student-kit/`，含 `AGENTS.md` 與 `templates/`。依學生 Unit 0.3 指示維持現有結構；下列研究路徑均相對於工作包根目錄。 |
| Last push verification | 2026-11-30本機main與cached origin/main皆`c0a59f45f34db5063d17086596824d15761fbcee`；該本機提交123檔含5.1／5.1A已唯讀核對，不能證明即時remote push。Unit5.2／5.3／5.3A待學生提交，Codex無Git寫入。 |

## Research Question

2026-11-25 研究方向移轉：依學生已審查通過的 Unit 0.1、0.2 及本次 Unit 0.3 指示記錄。前兩階段完成的是既有專案盤點、研究定義及記憶體中的唯讀可行性診斷，並非新研究的正式資料處理、GIS 整合或分析結果。

- 暫定中文題目：**都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群分析為例**。
- 英文題目：**Urban Spatial Heterogeneity and Traffic Accident Patterns: A Clustering-Based Analysis of Taipei City**。
- **主要設計 D 原版**：建立各里的事故組成特徵，以分群辨識地區事故型態，再比較人口結構、都市計畫分區及其他可取得的都市環境，討論社會意義及政策意涵。
- **歷史保留 D 改良版（非核心選用）**：獨立建立 Accident Clustering 與 Urban Environment Clustering，再比較關聯；僅在 Dataset B 品質及特徵適切性通過評估，且群組具足夠穩定性及可解釋性後，才考慮典型／非典型社區。不預設兩套分群必有顯著關聯。

| Question | 研究問題與狀態 |
| --- | --- |
| RQ1 | 臺北市各行政里的交通事故組成具有哪些空間異質性？ |
| RQ2 | 能否透過非監督式學習辨識穩定且具有可解釋性的地區事故型態？ |
| RQ3 | 不同事故型態的地區在人口結構及都市環境特徵上有何差異？ |
| RQ4 | 事故型態是否具有跨年度穩定性？ |
| RQ5（有條件延伸） | 獨立建立的都市環境分群與事故分群是否具有系統性關聯？ |
| RQ6（選用） | 不同類型的都市環境特徵是否具有辨識事故型態的預測能力？ |
| RQ7（方案 C 暫定） | 都市環境特徵與交通事故組成及事故負擔之間具有哪些直接統計關聯？這些關聯是否對不同年度、空間配對規格及統計模型具有穩健性？正式假說、模型及多重比較設計待 6.1。 |


2026-11-30 學生明確採用方案 C。Track A 保留 D 原版的描述性事故分型與外部比較，Track B 新增直接關聯，後續 Chapter 7 整合。原題目保留，新題目提案為「都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群與關聯分析為例」，全組及教授確認待完成。 [架構版本 2.0](finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md)。

### Confirmed Research Settings

| Setting | 已確立的研究設定 |
| --- | --- |
| Period and unit | 2024–2025 年、全天、不限定夜間；空間單位為臺北市行政里，基礎資料結構為 village-year。 |
| Accident record selection | 2024 選取當事人序號 1；2025 保留現有第一當事人紀錄。此方案有檔內一致性證據，仍缺官方事故 ID；完整保留所有原始當事人紀錄。 |
| Candidate sample | 2024候選事故22,368筆、2025為22,762筆，合計45,130筆；[Unit2.1事故CSV](data/processed/taipei_crashes_2024_2025_standardized.csv)及[Unit2.2空間配對CSV](data/processed/taipei_crash_spatial_assignment_2024_2025.csv)均完整保留。固定界保守主規格S0為21,920／22,292筆，合計44,212；S1／S2／S3為敏感度規格，詳本次交接。這是歸里資格，不是最終分群樣本數；無官方事故唯一ID。 |
| Population | Unit2.4已正式建立B1年度912列及pooled456列，核心population_density／elderly_ratio／children_ratio。只用里層級計，男／女只驗證；年度12個月、pooled24個月存量平均，65歲以上含100歲以上、兒童0–14歲，比例用同期間人口和之比，不直接平均月／年比例。固定面積沿用Unit2.2；缺月／缺值不補、不以少月平均冒充完整期間，零分母比例NA；月存量和非不同個人總數。舊Unit1.3試算保留歷史範圍。 |
| Interpretation | 設籍人口不是交通暴露人口；不假設當事人居住於事故發生地；都市計畫分區不等於實際土地使用。 |
| Scope exclusions | 排除付費電信信令人流；暫不執行 Causal Inference，Prediction 為選用延伸。 |
| Population linkage policy — Unit 1.4 Revision | 學生接受糖廍里63000070015↔6300700015，456里同規則納主要人口／都市環境及後續整合，標準名稱糖廍里。原糖?／糖蔀名稱與provisional_match證據狀態保留，不再限制資格或僅因此設NA；不另作排除糖廍里敏感度、不再查碼。此決策取代所有先前相反設定；Unit 1.3不重跑，舊Notebook僅保留當時規則／試算。 |
| Fixed research geography and area | 依Unit 1.3明確審查決策，採現有456里作2024–2025固定研究地理單位，保留原geometry及歷史空間錯配限制，不宣稱兩年歷史幾何完全相同。密度以EPSG:3826原geometry.area／1e6為km²分母，AREA只供稽核；不修復、消除重疊或填洞。 |
| Urban planning working assumption — Unit 1.5 review | 學生已通過Unit 1.4：續用原細計面圖層，僅記憶體工作副本採EPSG:3826，證據維持B級strongly supported，非本機CRS正式認證；不補PRJ、不換主計、不處理細計-文或繼續查其CRS。固定都市計畫快照的生效及2024–2025歷史適用仍未知，不宣稱兩年事前環境。糖廍里沿用最新Revision，456里同規則。 |
| Adopted processing policies — Unit 1.6 | 學生通過Unit 1.5：原有效面不修復，無效143筆優先linework、保留來源／非面稽核，不合理或方法敏感者待確認；296複合鍵／13研究類與特專混合獨立保留，陽明山公園維持unclassified，IF／B指定用途／C文教作必要映射審查但不直接覆寫crosswalk。採方案B：排除三範圍、同類union、扣跨類及已分類對未知交集，不設類別優先或正規化100%，分母固定原里面積。這些政策已採用，個別修復／分類例外及品質門檻仍須實證診斷與審查。 |
| Historical work | 舊夜間事故研究、資料與成果完整保留，不作為新行政里研究的正式結論；歷史設定見下方 Historical Research Context。 |

### Candidate Methods and Pending Decisions

- 以事故組成為主要分群依據，事故總數及負擔原則上分群後比較，亦可作替代特徵設定。
- K-means 為主要候選；Hierarchical Clustering（Ward）為替代及穩健性方法。PCA 視特徵相關性及研究需求決定，不強制使用。
- 候選主分析：合併兩年各項事故分子與有效分母後重算比例，不直接平均兩年比例；保留 village-year 基礎資料以支援分年比較。兩年合併規格的觀察單位是里，不將同里兩年當作獨立社區。
- 候選跨年驗證：所有前處理參數及分群中心僅以 2024 擬合，再指派 2025 群組；Ward 的跨年比較方式須另行規劃，不能假定與 K-means 相同。
- Unit3.1現行路線區分：Route A可依2024–2025 S0 Pooled規劃描述性分群，不宣稱樣本外預測；Route B的特徵／低樣本政策資料驅動選擇、平滑／缺失參數、Scaler、PCA、群數／超參數及中心只能用2024擬合，再固定套用2025。前期及本次已接觸兩年，2025不是完全未見測試集；不能把2025或Pooled診斷回饋Route B規格後仍稱未受影響驗證。本次未擬合。
- 上述原候選設定已由Chapter3–4及本次5.1明示核准確立：主A-M03-K3、A1、既有block-compatible／StandardScaler／特徵等權，對照A-M04-K2；原探索歷史保留。零事故里不將組成比例設0，低分母里主分析不自行刪除。
- 若群組不穩定或難以解釋，據實呈現，不強行建立分群結論。RQ6 的預測目標、時點及防洩漏設計尚未決定。

### Feature Definitions and Environment Planning

Unit2.3已正式建立Dataset A及C的年度與兩年合併資料，各以長格式保留S0–S3；Unit2.4已建立無事故規格重複的B1年度／pooled人口資料；Unit2.5已建立固定456里、單一快照的B2補充都市計畫資料，B3已於Unit2.6逐項建立，最終整合待Unit2.7。下列A定義已落實為各自分子、有效分母、False數、缺失數、覆蓋率及比例；A1八項／A2九項仍只是未來分群候選，最終特徵、低樣本及模型前處理待Chapter3審查。

**Dataset A — Accident Composition Features**

| Variable | 候選操作定義 |
| --- | --- |
| `morning_peak_ratio` | 07:00 至未滿 09:00 的事故比例。 |
| `evening_peak_ratio` | 17:00 至未滿 19:00 的事故比例。 |
| `late_night_ratio` | 22:00 至次日未滿 06:00 的事故比例；與 Unit 0.2 尚未定案的其他夜間定義區分。 |
| `weekend_ratio` | 星期六及星期日事故比例，不等同所有國定假日。 |
| `intersection_ratio` | 事故位置代碼 1–4，表示路口及附近，含待轉／停等區。 |
| `rear_end_ratio` | 事故類型及型態代碼 13（追撞）。 |
| `side_collision_ratio` | 事故類型及型態代碼 16（側撞），不混同擦撞。 |
| `pedestrian_collision_ratio` | 事故類型及型態代碼 1–9（人與車）；不宣稱已辨識所有涉入行人的事故。 |
| `multi_injury_ratio` | 受傷人數至少 2 人的事故比例，不代表重傷程度。 |

每項比例以該變數可判定事故數為分母，保留分子、有效分母、缺失數與有效涵蓋率；缺失不是不符合，分母為零保留 NA。各比例可重疊，並非相加等於 100% 的單一分類。早晚尖峰只是操作定義，不是實測尖峰車流。

Unit1.1確認的前八項事故特徵組合A1與加入`multi_injury_ratio`的九特徵組合A2，已於Unit2.3 schema列明欄位，不另建重複CSV；模型比較尚未執行，照明仍不入主要分群。額外`strict_intersection_ratio`（位置碼1）及完整品質欄已保存；平日限定時段、天文夜間仍為未建構敏感度候選。第一當事人年齡、性別、車種及事故道路情境先列補充變數，不代表全部涉入者，也不直接全部納入主分群。舊研究規則保留其適用範圍，不自動套用於新案。

**Dataset B — Urban Environment Features**

| Block | 候選變數與限制 |
| --- | --- |
| B1 人口結構 | Unit2.4正式核心名稱為`population_density`、`elderly_ratio`（65歲以上含100歲以上）、`children_ratio`（0–14）；年度912×46、pooled456×46，各里12／24月完整，三核心均有效、無事故S0–S3重複。[年度說明](data/processed/taipei_dataset_b1_annual_documentation.ipynb)／[pooled說明](data/processed/taipei_dataset_b1_pooled_documentation.ipynb)含原始分子分母與固定面積。Crosswalk原455 verified＋1 provisional保留，糖廍依既定接受政策同規則納入；舊Unit1.3的910可用／2待審不再是資格規則。月基準日／歷史幾何及龍福、幸福2025-06原始存量跳動仍有限制，人工驗收待完成。 |
| B2 都市計畫分區 | Unit2.5已正式建立[單一B2 CSV](data/processed/taipei_dataset_b2.csv)、[schema](data/processed/taipei_dataset_b2_schema.json)及[獨立說明](data/processed/taipei_dataset_b2_documentation.ipynb)，456×127；核心名稱為residential／commercial／industrial／educational／park_green各自的`*_observed_share`，取代先前候選`*_zoning_ratio`名稱。工作CRS仍為B級3826，105候選linework／38方法敏感分開；[crosswalk v2](data/processed/urban_zoning_crosswalk_v2.csv)僅修訂指定IF／B兩鍵三圖徵，原版不改。方案B後保留全部11類可靠工作分類、Q幾何聯集、完整原里面積分母、五類L／U／width及品質旗標；不正規化、不冒充完整分區或實際土地使用。全市可靠辨識65.1378%，逐里中位數76.2294%；50／70／80／90／95／99%候選門檻為441／331／162／49／16／2里，未採正式排除政策。D原版事故＋B1核心維持，B2只作補充環境，品質不足不刪其他資料集里；D改良版／Prediction仍暫緩，DE交付確認及DA／PM驗收待完成。 |
| B3 交通基礎設施（Unit2.6本地處理完成，人工驗收待完成） | [唯一B3](data/processed/taipei_dataset_b3.csv) 456×113、[schema](data/processed/taipei_dataset_b3_schema.json)及[獨立說明](data/processed/taipei_dataset_b3_documentation.ipynb)。七候選：osm_road_density、osm_major_road_ratio、observed_signal_location_density、crosswalk_area_ratio、median_annotated_road_width、mrt_entrance_buffer_500m_ratio、mrt_entrance_density。道路／major與MRT兩主項為Ready with explicit assumptions；號誌／行穿／路寬Partially ready。major沿既有六類，號誌保守A及幾何B／LCS敏感度分開；計畫寬度中點樣本453里有效、3里NA；MRT2026入口、500m主候選與300／800m敏感度只補充。混合標線型人行道及缺可靠單位／拓樸指標維持Blocked。僅事故分群後外部比較，不入A、不當暴露／事前預測；無年度或S0–S3重複，全部456里保留。 |

Dataset B 不含事故數、事故組成、傷亡結果，亦不以事故紀錄中的道路特徵取代全里道路環境。單一時間快照依實際版本描述，不宣稱已有兩年度獨立環境資料；分區未覆蓋、未分類或缺失不當作 0。

**Dataset C — External Profiling Variables**

Unit2.3正式C採`observed_accident_count`、`injuries_observed_sum`、`fatalities_source_observed_sum`、`fatalities_2_30d_observed_sum`、`mean_injuries_per_accident`、`source_positive_fatality_ratio`及分開命名的固定期間累計／固定平均年度／歷史面積年加權密度，用於分群後事故負擔描述與比較。三傷亡欄各有有效分母、缺失、覆蓋及品質旗標；原死亡時間窗未認證，兩死亡欄不合計。空集合觀測和0，有事故但全缺傷亡NA，部分缺失僅已知值和；比例分母0則NA。R20主口徑不改，另存僅排除明確True、保留未知的傷亡敏感度及差值。低樣本以5／10／20／30／50候選旗標保存，未採唯一正式門檻。空間密度不是暴露校正率，詳本輪交接與四份資料說明。

同一變數在替代模型變更角色時須記錄；參與分群的變數差異不能當成獨立驗證。A 已含多人受傷比例時，C 的受傷負擔比較也不是完全獨立的驗證。

## Team

**每組預設 3–4 位學生（教師預設）**，以學生已確認的實際名單為準。AI 在學生開始使用時，主動確認全組成員姓名、各自已確認的實際工作，以及目前對話的學生是哪位。先沿用對話或本文件中已確認的資訊，只補問缺少的部分，不只是留下待填。尚未分配的工作由組員決定，未確認的欄位保留「待確認」。已確認的人數不同時依實際名單記錄，不為符合預設補造或刪除成員。

AI 只整理學生提供或明確確認的姓名與工作，不自行指派 PM／DE／DA，也不從 Git 作者、電腦帳號、檔名、範本示例或檔案提供者推定作者或責任；保留有依據的既有作者，不自動改成本次提供檔案的學生。等待回答時可先進行不依賴歸屬的檢查或討論。保留下列既有欄位，按已確認名單一人一列；尚無名單時保持空表，不先填入 3 或 4 位假成員。`Role` 記錄學生提供的角色與實際工作，確認姓名與工作不需額外要求學號或 GitHub 帳號。

目前對話者沿用既有詹明翰紀錄；2026-11-26學生正式確認下列PM／DE／DA分工，取代先前角色待釐清設定。歷史上曾自述「除了PM跟DA的那個」，該舊說法僅作歷史紀錄，不再作現行分工依據。

| Name   | Student ID | GitHub Account | Role |
|--------|------------|----------------|------|
| 謝子詮 | B12303045  | chester931225  | Data Engineer（DE）；負責data/資料蒐集、文件化、品質、跨年標準化、GIS、清理整合及特徵工程，交付可直接分析且文件完整的processed dataset。 |
| 曾翊涵 | B12607049  | TBD | Project Manager（PM）；統合研究意見、協調分工與進度、審查教師規範／Git及文件完整性、會議紀錄、四次口頭報告、異常回報及成果／貢獻協調；不單方面決定研究分工。 |
| 詹明翰 | B12302350  | hank94224-commits | Data Analyst（DA）；負責finding/研究背景與文獻、問題方法、變數需求、EDA、統計圖表、PCA／K-means／階層分群、穩健性、群間推論與解釋、Finding Notebook及期末海報。 |

### Permanent Team Responsibilities and Unit Ownership — 2026-11-26

以上為學生正式確認、持續適用於後續Chapters／Units的職務；預定職務、單元任務分配及實際完成貢獻分開記錄。共同作者不等於主要負責人，不回溯改寫既有Notebook作者、歷史貢獻或Git紀錄。

- DE依DA研究需求補充／調整資料，交付已驗證、可直接使用的processed dataset及說明；DA優先讀取該版本，除少量分析衍生變數外，不重新執行完整raw清理整合。PM協調、規範及交付審查，任務分配由團隊確認。
- 後續每Unit開始前記錄Primary Owner、Collaborator、Reviewer、Deliverables；完成後依可核對事實記錄Actual Contribution，不因職務推定已執行或已審查。成員依教師規範自行操作實際工作相關Git提交，不建立虛假author或history。

| Unit | Primary Owner | Collaborator | Reviewer | Deliverables | Actual Contribution |
| --- | --- | --- | --- | --- | --- |
| Unit 1.6 Data Integration Readiness Review | 謝子詮（DE）：整合可行性、GIS診斷、品質驗證 | 詹明翰（DA）：資料定義及分析適切性確認 | 曾翊涵（PM）：進度、規範與交付成果審查 | [整合審查Notebook](data/code/taipei_data_integration_readiness.ipynb)；PROJECT.md正式分工、政策、readiness及Chapter 2交接 | 學生本次明確確認「目前僅本次Codex協助執行，成員驗收與審查尚待完成」。本機執行證據於下方交接據實記錄；不因職務／共同作者推定任何成員已完成修改、驗收或PM審查。 |
| Unit 1.7 Supplementary Data Acquisition & Validation | 謝子詮（DE）：來源文件、歷史里界／事故交叉驗證、B3 GIS品質與處理建議 | 詹明翰（DA）：B3定義、研究價值與分析品質審查 | 曾翊涵（PM）：研究範圍、進度、規範與交付完整性 | 12份原始資料盤點與家族說明；兩份補充驗證Notebook；B3定義／readiness／Chapter 2與Git儲存建議 | 本輪由Codex協助執行；尚無成員個別完成或DA／PM審查完成的證據，完成後據實記錄本機執行與驗收待辦。 |
| Unit 2.1 Standardized Accident Data | 謝子詮（DE）：跨年標準化、品質、正式輸出及文件 | 詹明翰（DA）：欄位／特徵定義及分析需求確認 | 曾翊涵（PM）：規範、進度與交付完整性 | [處理Notebook](data/code/prepare_taipei_crashes_2024_2025.ipynb)、[正式事故CSV](data/processed/taipei_crashes_2024_2025_standardized.csv)、[schema／字典](data/processed/taipei_crashes_2024_2025_standardized_schema.json)、[獨立資料說明](data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb) | 本輪Codex協助本地執行及驗證；成員實際修改／驗收／審查尚無完成證據，不把職務或共同作者當已完成貢獻。 |
| Unit 2.2 Village Base Data & Accident Spatial Assignment | 謝子詮（DE）：里基礎、GIS歸里、品質與正式資料文件 | 詹明翰（DA）：地理單位、敏感度規格及後續特徵需求驗收 | 曾翊涵（PM）：規範、進度與交付完整性 | [處理Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb)、兩CSV、兩schema、兩份獨立說明及[共用helper](data/code/unit22_spatial_support.py)，詳下方交接索引 | 本輪由Codex協助執行及驗證；共同作者保留三人，成員實際修改／DE交付確認、DA驗收及PM審查待完成，不由預定職務推定實際貢獻。 |
| Unit 2.3 Dataset A & C Feature Engineering | 謝子詮（DE）：特徵工程、分子分母、品質及正式交付 | 詹明翰（DA）：特徵、敏感度、分析需求及解釋限制驗收 | 曾翊涵（PM）：規範、進度與交付完整性 | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb)、四CSV／四schema／四獨立說明及[helper](data/code/unit23_feature_support.py)，詳本輪交接 | Codex協助本地執行；保留三位共同作者，尚無成員個別實際工作、DE確認交付、DA驗收或PM審查完成證據，待據實補錄。 |
| Unit 2.4 Dataset B1 Population Processing | 謝子詮（DE）：人口讀取、年齡／代碼、年度／pooled特徵、品質及正式交付 | 詹明翰（DA）：人口定義、用途及解釋限制驗收 | 曾翊涵（PM）：規範、進度與交付完整性 | [處理Notebook](data/code/prepare_taipei_dataset_b1.ipynb)、兩CSV／兩schema／兩獨立說明及[helper](data/code/unit24_population_support.py) | Codex協助本地執行；保留共同作者三人，不推定成員已完成個別修改、交付確認或DA／PM審查，待據實補錄。 |
| Unit 2.5 Dataset B2 Urban Planning Processing | 謝子詮（DE）：分類版本化、幾何工程、不確定範圍及正式交付 | 詹明翰（DA）：observed／條件式區間、補充用途及品質限制驗收 | 曾翊涵（PM）：規範、進度與交付完整性 | [處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb)、[helper](data/code/unit25_zoning_support.py)、一份B2及schema／獨立說明、v2 crosswalk及schema／獨立說明；完整版本見下方交接與Data Artifacts | Codex協助本地執行及技術驗證；共同作者保留三人，成員實際修改、DE交付確認及DA／PM驗收待據實記錄，預定職務不等於已完成貢獻。 |
| Unit 2.6 Dataset B3 Transportation Infrastructure Processing | 謝子詮（DE）：交通來源、CRS、點線面工程、品質及正式交付 | 詹明翰（DA）：操作型定義、外部比較用途及分析品質驗收 | 曾翊涵（PM）：範圍、規範、進度與交付完整性 | [處理Notebook](data/code/prepare_taipei_dataset_b3.ipynb)、[helper](data/code/unit26_transportation_support.py)、[B3](data/processed/taipei_dataset_b3.csv)及[schema](data/processed/taipei_dataset_b3_schema.json)／[獨立說明](data/processed/taipei_dataset_b3_documentation.ipynb)；Readiness Matrix及道路分類嵌入schema | Codex協助本地執行及技術驗證；共同作者維持三人，成員實際修改、DE交付確認、DA驗收及PM審查待據實記錄，不由預定職務推定完成貢獻。 |
| Unit 2.7 Final Analytical Dataset Integration & Validation | 謝子詮（DE）：正式整合、主鍵／schema、品質、可重現性及資料交付 | 詹明翰（DA）：候選特徵、外部環境／負擔、敏感度與分析需求驗收 | 曾翊涵（PM）：規範、版本、交付完整性與Chapter2結束條件 | [主處理](data/code/prepare_taipei_final_analytical_datasets.ipynb)、[helper](data/code/unit27_integration_support.py)、[Annual](data/processed/taipei_final_analytical_annual.csv)／[Pooled](data/processed/taipei_final_analytical_pooled.csv)及各schema／獨立說明、[Feature Registry](data/processed/taipei_feature_registry.json)及[獨立說明](data/processed/taipei_feature_registry_documentation.ipynb)；完整17項Chapter2資料交付見Registry | Codex協助完成本地處理與技術驗證；三位共同作者保留，成員實際修改、DE交付確認、DA驗收及PM審查待完成，不由職務推定已完成貢獻。 |
| Unit 3.1 Analytical Dataset Audit | 詹明翰（DA）：樣本定義、特徵角色、分母／缺失、描述性資格及方法規劃 | 謝子詮（DE）：資料契約、分子分母、品質及上游限制確認 | 曾翊涵（PM）：研究範圍、規範、版本、交付及審查 | [稽核Notebook](finding/taipei_analytical_dataset_audit.ipynb)、[必要helper](finding/taipei_analytical_dataset_audit_support.py)、[完整診斷表](finding/assets/taipei_analytical_dataset_audit/audit_tables.json)、七圖及[Completion Report](report/taipei-analytical-dataset-audit-completion.md) | 預定分工；Codex協助本地執行，三位共同作者保留。成員實際工作、人工驗收及本次Git提交待據實補錄，不以職務推定完成。 |
| Unit 3.2 Univariate Distribution Analysis | 詹明翰（DA）統計分析及方法建議 | 謝子詮（DE）定義、分母及品質 | 曾翊涵（PM）範圍、規範及審查 | [Notebook](finding/taipei_univariate_distribution_analysis.ipynb) 與[完整報告](report/taipei-univariate-distribution-completion.md) | Codex 協助本地編寫、執行及驗證。共同作者維持三人，個別實際工作及人工驗收待確認。 |
| Unit 3.3 Feature Dependence & Correlation | 詹明翰（DA）統計解讀及特徵區塊 | 謝子詮（DE）資料定義及分母 | 曾翊涵（PM）範圍、規範與審查 | [Notebook](finding/taipei_feature_dependence_analysis.ipynb) 與[完成報告](report/taipei-feature-dependence-completion.md) | 預定分工，Codex 協助實作、執行及驗證。個別實際貢獻及 Unit 3.3 人工驗收待確認。 |
| Unit 3.4 Spatial Heterogeneity Diagnostics | 詹明翰（DA）空間統計、地圖及方法 | 謝子詮（DE）固定里界、CRS、里碼與配對契約 | 曾翊涵（PM）研究範圍、規範及交付審查 | [Notebook](finding/taipei_spatial_heterogeneity_analysis.ipynb)、[統計表](finding/assets/taipei_spatial_heterogeneity_analysis/spatial_tables.json)、[空間權重](finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json)、[完成報告](report/taipei-spatial-heterogeneity-completion.md) | 預定分工；三位共同作者保留。Codex 協助編寫、執行及技術驗證；成員實際貢獻與人工驗收待確認。 |
| Unit 3.5 Low-Count & Proportion Estimation | 詹明翰（DA）比例估計、模擬及驗證 | 謝子詮（DE）分子、有效分母及契約 | 曾翊涵（PM）研究範圍、估計政策及規範審查 | [Notebook](finding/taipei_low_count_proportion_estimation.ipynb)、[統計表](finding/assets/taipei_low_count_proportion_estimation/proportion_estimation_tables.json)、[完成報告](report/taipei-low-count-proportion-completion.md) | 預定分工；共同作者三人，Codex 協助編寫、運算與核驗，人工驗收及個別貢獻待確認。 |
| Unit 3.6 Preprocessing & Candidate Selection | 詹明翰（DA）尺度、權重、距離及 PCA | 謝子詮（DE）資料輸入、分母與候選契約 | 曾翊涵（PM）範圍、規範及成果審查 | [Notebook](finding/taipei_preprocessing_candidate_selection.ipynb)、[候選索引](finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json)、[完成報告](report/taipei-preprocessing-candidate-completion.md) | 預定分工；共同作者三位；Codex 協助實作、執行、驗證，個別人工作業與驗收待確認。 |
| Unit 3.7 EDA Synthesis & Clustering Readiness | 詹明翰（DA）證據與方法計畫 | 謝子詮（DE）資料、參數及矩陣契約 | 曾翊涵（PM）規範、Finding 與計畫審查 | [Notebook](finding/taipei_eda_synthesis_and_clustering_readiness.ipynb)、[候選 Finding](finding/taipei_village_spatial_heterogeneity_finding.ipynb)、[完成報告](report/taipei-eda-synthesis-and-clustering-readiness-completion.md) | 預定分工及共同作者；Codex 協助綜整、執行與核驗。個別人工貢獻、學生及教師驗收待確認。 |
| Unit 4.1 Clustering Model Design & Baseline | 詹明翰（DA）K-means 設計與基準 | 謝子詮（DE）矩陣與資料契約 | 曾翊涵（PM）授權、規範及成果審查 | [Notebook](finding/taipei_clustering_model_design_baseline.ipynb)、[模型索引](finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json)、[完成報告](report/taipei-clustering-model-design-baseline-completion.md) | 預定角色、共同作者三人；Codex 協助編寫、執行與核驗，個別人工工作待確認。 |
| Unit 4.2 K Selection & Cluster Validation | 詹明翰（DA）搜尋與統計診斷 | 謝子詮（DE）固定矩陣與成果契約 | 曾翊涵（PM）範圍與成果審查 | [Notebook](finding/taipei_k_selection_cluster_validation.ipynb)、[完成報告](report/taipei-k-selection-cluster-validation-completion.md) | 預定分工及三位共同作者。Codex 實際協助編寫、運算、圖表及核驗。個別人工工作及審查待確認。 |
| Unit 4.3 Cluster Stability & Algorithm Comparison | 詹明翰（DA）穩定性與模型比較 | 謝子詮（DE）版本與抽樣／重擬契約 | 曾翊涵（PM）範圍、進度與成果審查 | [Notebook](finding/taipei_cluster_stability_algorithm_comparison.ipynb)、[報告](report/taipei-cluster-stability-algorithm-comparison-completion.md) | 預定分工及三人共同作者。Codex 協助程式、擬合、圖表及核驗。個別人工工作及審查待據實登錄。 |
| Unit 4.4 Cluster Profiling & Interpretation | 詹明翰（DA）事故輪廓與研究架構 | 謝子詮（DE）資料契約及 GIS | 曾翊涵（PM）協調及成果審查 | [Notebook](finding/taipei_cluster_profiling_interpretation.ipynb)、[報告](report/taipei-cluster-profiling-interpretation-completion.md) | 預定分工及三人共同作者。Codex 協助摘要、繪圖、核驗；個別人工貢獻待登錄。 |
| Unit 4.5 Preprocessing & Spatial Specification Sensitivity | 詹明翰（DA）敏感度及輪廓解讀 | 謝子詮（DE）矩陣、分母及GIS契約 | 曾翊涵（PM）範圍及成果審查 | [Notebook](finding/taipei_preprocessing_spatial_sensitivity.ipynb)、[報告](report/taipei-preprocessing-spatial-sensitivity-completion.md) | 預定分工、三人共同作者保留；Codex協助運算及核驗，人工貢獻與審查待確認。 |
| Unit 4.6 Cross-year Temporal Stability | 詹明翰（DA）年度固定分類與輪廓解讀 | 謝子詮（DE）年度分子分母、凍結契約及版本 | 曾翊涵（PM）規範、研究主張及交付審查 | [Notebook](finding/taipei_cross_year_temporal_stability.ipynb)、[完整報告](report/taipei-cross-year-temporal-stability-completion.md) | 預定分工及三人共同作者；Codex協助指派、統計、圖表及核驗；人工工作／審查待確認。 |
| Unit 4.7 Final Cluster Selection & Delivery | 詹明翰（DA）選模判斷／解讀／Findings | 謝子詮（DE）固定契約／ID／資料完整性 | 曾翊涵（PM）範圍／規範／交付審查 | [Notebook](finding/taipei_final_cluster_selection_delivery.ipynb)、[Final Review](finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_review.md)、[完整報告](report/taipei-final-cluster-selection-delivery-completion.md) | 預定責任、三位共同作者；Codex協助證據整合／繪圖／交付及核驗，人工工作與審查待據實登錄。 |
| Unit 5.1 External Comparison Design & Cluster Explainability | 詹明翰（DA）形成解釋／研究假說／方法規劃 | 謝子詮（DE）固定契約／ID／來源metadata | 曾翊涵（PM）範圍／規範／人工審查 | [Notebook](finding/taipei_external_comparison_design_explainability.ipynb)、[完成報告](report/taipei-external-comparison-design-explainability-completion.md) | 預定分工、三共同作者保留；本次Codex協助編寫／運算／繪圖／驗證；成員實際工作與5.1驗收待確認。 |
| Unit 5.1A Probabilistic Clustering & Soft Membership | 詹明翰（DA）GMM／EM／研究解讀 | 謝子詮（DE）矩陣／參數／固定地理 | 曾翊涵（PM）範圍／規範／方法審查 | [Notebook](finding/taipei_gmm_probabilistic_clustering.ipynb)、[報告](report/taipei-gmm-probabilistic-clustering-completion.md) | 預定責任及三共同作者保留；Codex實際協助擬合／統計／圖表／驗證；本單元人工工作與驗收待確認。 |
| Unit 5.2 Population & Road Network Comparison | 詹明翰（DA）方法／效果量／研究解讀 | 謝子詮（DE）來源／分母／ID／驗證 | 曾翊涵（PM）假說／規範／範圍審查 | [Notebook](finding/taipei_population_road_network_comparison.ipynb)、[報告](report/taipei-population-road-network-comparison-completion.md) | 預定責任及三共同作者；Codex協助程式／統計／圖表／驗證；人工實際工作與5.2驗收待確認。 |
| Unit 5.3 Land Use & Transportation Facilities Comparison | 詹明翰（DA）：品質／辨識界限／效果量／解讀 | 謝子詮（DE）：原分母／ID／來源時間／獨立驗證 | 曾翊涵（PM）：規範／假說／範圍審查 | [Notebook](finding/taipei_land_use_transportation_facilities_comparison.ipynb)、[報告](report/taipei-land-use-transportation-facilities-comparison-completion.md) | 預定責任及三共同作者保持；Codex協助技術，個別人工工作及5.3驗收待據實確認。 |
| Unit 5.3A Land Use Data Audit & Enhancement Feasibility | 詹明翰（DA）：測量／界限／決策審查 | 謝子詮（DE）：來源／幾何／面積／驗證 | 曾翊涵（PM）：範圍／資料權利／共同審查 | [Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)、[報告](report/taipei-land-use-data-enhancement-feasibility-completion.md) | 預定責任與三共同作者保留；Codex實際協助技術，個別人工貢獻及驗收待確認。 |

## Student Preferences

- Tool / artifact format: Python／Jupyter Notebook（謝子詮於 2026-09-29 本次對話確認）
- Report language: 繁體中文（台灣用語，zh-TW；教師預設，學生明確指定其他語言時優先沿用）
- Other explicit preferences: 尚未提供

## AI Agent Context

依 `AGENTS.md` 的 `Model and Agent Selection`，記錄每位已確認學生目前使用的 AI 工具、模型與選用入口。同組成員可以使用不同模型；不要將前一位學生或教師的設定當作全組預設。姓名確認後按學生一人一列，換工具或模型時更新該列；尚無學生資訊時保持空表。

`Model` 保留學生提供或目前執行環境可靠顯示的名稱；只知道工具或模型家族時註明「完整型號未確認」，不自行猜版本。`Source` 記錄「學生本次提供」或「目前執行環境」等實際依據。先確認選用入口即可，不為填滿模型版本而打斷工作。

| Student | AI tool / client | Model | Agent entrypoint | Source |
| --- | --- | --- | --- | --- |
| 謝子詮 | Codex | GPT-5 | `AGENTS.md` | 目前執行環境 |
| 詹明翰 | Codex | GPT-6 家族（完整型號未確認） | `AGENTS.md` | 2026-10-16：本次對話確認姓名；工具與模型家族依目前執行環境 |

## Data and Current Focus

| Field | Details |
| --- | --- |
| Data sources / documentation | [事故官方來源](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)：[2024 CSV](data/raw/113年-臺北市死傷交通事故明細.csv)、[2025 CSV](data/raw/114年-臺北市死傷交通事故明細.csv)、[事故對照表](data/raw/事故對照表.pdf)；[人口 CSV](data/raw/112迄今各里人口數按年齡分.csv)及[官方說明](https://data.taipei/dataset/detail?id=a6394e3f-3514-4542-87bd-de4310a40db3)；[里界 SHP](data/raw/G97_A_CAVLGE_P.shp)及[官方來源（學生提供）](https://data.taipei/dataset/detail?id=6b17b31d-4e16-495e-95b1-9fd1f47c80d8)；[細計-面](data/raw/細計-面.shp)、[細計-文](data/raw/細計-文.shp)及[官方來源（學生提供）](https://data.taipei/dataset/detail?id=3bab0a01-7936-4218-8cb5-f74dfcb43dda)。四個官方來源網址均由學生於 Unit 0.4 提供／確認；都市計畫本機六檔已於Unit 1.4與2026-04-09官方細計資源逐bytes核對一致；原下載日期、計畫生效日與其他圖資歷史適用性仍未認證，詳下表。Unit 0.5 已建立並執行[兩年事故及 PDF 說明](data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb)、[人口說明](data/raw/taipei_population_age_raw_documentation.ipynb)、[里界說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)及[都市計畫說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；15 個來源實體檔（含 GIS 配套）逐檔列於 Data Artifacts。新增[Unit 1.1事故驗證](data/code/taipei_2024_2025_crash_validation.ipynb)、[Unit 1.2里界驗證](data/code/taipei_village_boundary_validation.ipynb)及[Unit 1.3人口驗證／crosswalk處理](data/code/taipei_population_validation.ipynb)；[crosswalk說明](data/processed/village_crosswalk_documentation.ipynb)與[新增官方碼表證據說明](data/raw/unit13_official_code_evidence_documentation.ipynb)銜接實際檔案，新增[Unit 1.4都市計畫來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb)與[官方證據包說明](data/raw/unit14_urban_planning_evidence_documentation.ipynb)；四份既有原始文件不改寫。2026-11-25 已查閱四官方頁的機關、欄名及更新日期；網頁更新日與本機下載／版本證明分開記錄。 |
| Unit of observation | Final Annual為specification＋village_id＋year唯一3648×490，Final Pooled為specification＋village_id唯一1824×490；各規格／年度完整456里。S0 Annual912／Pooled456，S1必要穩健性、S2/S3地理配對敏感度，不作獨立樣本。固定10碼CPTVID為共同鍵，B1依相應12／24月資料連接，B2／B3按village_id重複固定快照，不形成年度獨立環境觀測。 |
| Current task / target variables | Chapter7 Batch3??????7.4?7.5?????87%?7.6????X-only???7.7??????????????????????Orange??TC??NA??????????P21??STOP? |
| Assignment constraints | ?294?????342??????14000MC?11???????6?????1920MC??120?????????refit0???draw0?????????????matching?7.8?Chapter8?9?Finding?????????89.5%??????Git??0? |

### Known Data Issues and Verification Status

本節先前單元敘述保留為歷史檢查脈絡；現行狀態以Unit2.7交接為準：Final Annual／Pooled已忠實整合A／B1／B2／B3／C及固定里基礎，Feature Registry區分模型候選與外部／負擔／品質用途。所有原datum、死亡／R20、固定界拓樸、B2的B級CRS／不完整分區、B3時間與單位／完整性、B1月存量跳動及低分母限制保留。微量GIS超界依來源分子分母核對並保留原值／旗標；沒有analysis_safe或clip。Chapter2只能標本地技術完成，不代表DE交付確認、DA驗收、PM審查或跨機器重現已完成。

以下沿用 Unit 0.1、0.2 的實際檢查及學生審查結果；Unit 0.3 未重做資料診斷，未宣稱問題已解決。Unit 0.4 僅補充環境建置與原始資料可讀性驗證，未解除下列實質資料限制。Unit 0.5 已在 raw 說明 Notebook 重算必要唯讀診斷並補充個體幾何有效性；下列已觀測結果與正式驗證待辦分列，不宣稱 Chapter 1 完成。Unit 1.1更新事故驗證、碼表與候選規則；Unit 1.2依學生已通過審查的決策更新狀態，另實際驗證現有里界幾何／拓樸／面積。Unit 1.3另核對研究期人口及代碼，接受固定幾何／面積決策，但不重跑Unit 1.2拓樸或舊研究；Unit 1.4只補都市計畫來源／CRS診斷並記錄人口Revision，不重跑Unit 1.3，未宣稱Chapter 1全部完成。

| Area | 已知事實、限制及待驗證工作 |
| --- | --- |
| Accident Data | Unit 1.1重算：2024原始51,810×49、第一當事人22,368；2025原始22,762×47、全為第一當事人，合計45,130候選，非GIS後最終樣本。groupby保留缺失鍵，所有原始列均納診斷；候選群各恰一筆第一當事人，事故情境群內一致，完整列及第一當事人候選鍵重複皆0；候選鍵不是官方ID。49列schema覆蓋兩年全部欄位，照明映射、死亡發布口徑、職業完整碼表及座標基準仍待證。候選型態／位置有效N為22,359／22,750，受傷人數22,367／22,761，座標可解析22,367／22,760。速限0為328／315、502為1／0；年齡負值1／0、0歲222／217、逾100歲11／18，均不自動判錯／刪事故。詳見[驗證及候選規則](data/code/taipei_2024_2025_crash_validation.ipynb)。 |
| Village Boundary | Unit 1.2重新核對12區456 Polygon、CPTVID唯一非空10碼字串、區里組合唯一、UTF-8及EPSG:3826；無缺失／空／無效／非有限座標／非正面積／完全相同或空間等價幾何、無bbox結構異常。3IQR寬高篩查27里僅大小離群標記，非錯誤。空間索引1,380對中157對正面積交集，涉143里（125同區、32跨區），總1.161746m²，最大士林天壽／天玉1.150362m²，僅1對大於1m²，未採容差忽略或修復。聯集1 Polygon、335孔洞共69.351601m²、最大37.454176m²，外部覆蓋缺獨立市界未完整驗證。幾何面積和268.550083831km²、聯集268.550082669km²；AREA定義仍未知，條件式數值比較最大相對差34.2009%（南港東明），全市正負差抵銷不代表逐里一致。官方網頁更新2026-09-21與DBF寫入欄2026-09-16均非幾何生效版本；2024／2025年末均456里但名稱／代碼／幾何一致性無完整歷史證據。固定456里與幾何面積分母已依Unit 1.3審查決策採用，歷史幾何相同仍未證實；本次人口碼表快照穩定不解除幾何限制。詳見[已執行驗證](data/code/taipei_village_boundary_validation.ipynb)及保留的[raw說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)。 |
| Population Data | Unit 1.3重算研究期2024–2025：24月、每月456里×計男女三列，共32,832列，選計10,944列；年×月×碼×性別唯一，101年齡合計及男＋女一致，無人口缺失／非數值／負值／非有限值，兩年碼集合一致且同碼無觀測名稱變動。五份戶政司11109／11406／11409／11411／11509臺北456里代碼／名稱相同，支持糖廍里63000070015；本機人口糖?里及里界糖蔀里6300700015均保留。Crosswalk為455 verified_exact_match、1 provisional_match，無重複／跨區／未配對；官方10碼CPTVID轉換規範仍缺，455里規律不作官方認證。Unit 1.3年度912列、合併456列僅為當時記憶體試算，910可用／2待審不再作現行資格限制。Unit 1.4最新Revision已接受糖廍配對，456里同規則納入主要分析；保留provisional證據狀態，但不得僅因此設NA／排除，不另作糖廍排除敏感度或追加查碼。原Notebook不重跑。精確月基準日與歷史空間錯配仍受限，設籍人口非交通暴露。詳見[驗證](data/code/taipei_population_validation.ipynb)、[對照表說明](data/processed/village_crosswalk_documentation.ipynb)。保留先前Unit 0.5原檔觀測：112年1月–115年10月、64,722×107及全檔品質檢查，未重跑其餘年度；[原始說明](data/raw/taipei_population_age_raw_documentation.ipynb)未修改。 |
| Urban Planning Data | Unit 1.4已取官方主／細計ZIP，本機細計六配套與官方2026-04-09資源逐bytes／hash相同，全屬性及WKB亦一致，來源關係A級；頁內容標示更新至2025-01，各計畫生效日與原下載日未知。兩ZIP均無PRJ／CPG／XML；同族市府GIS服務來源metadata為3826、顯示3857，但面數15,511與本機15,518不同，不能認定全檔同版。3個以屬性與輪廓唯一辨識的共同面在3826假設下輪廓差約1e-9m，3828約854.034m；面層B級3826工作候選，點註記缺控制為C級，未正式指定CRS。保留Unit 0.5：15,508 Polygon＋10 MultiPolygon、143無效、5組11列相同WKB、97原圖層／260分區碼、4使用分區空白及範圍要素；未修復／刪重／分類／算面積。主計面3,840／點3,824亦缺CRS，無更完整CRS優勢，不直接替換細計。只可提出固定快照環境候選，非事前資料／實際土地使用。詳見[來源及CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb)與保留的[raw說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)。 |
| Environment | 歷史狀態：Unit 0.1、0.2 所見 Python 3.12.2 預設環境缺 geopandas、shapely、pyproj、pyogrio、scikit-learn、seaborn。Unit 0.4 已以 Python 3.12.2 64-bit 建立 [.venv](.venv/pyvenv.cfg)，無 system-site-packages，不依賴舊 data/temp/python-deps；19 項指定套件及 pip check、GIS／分群／統計／繪圖與實際 Notebook 驗證均通過。[依賴清單](data/code/urban_crash_requirements.txt)及[驗證紀錄](data/code/urban_crash_environment_validation.json)已保存。原 Windows 受限權限曾阻擋 Notebook 連線檔 ACL；獲准提升該次執行權限後通過。VS Code 畫面的 interpreter／kernel 選擇仍需學生手動核對。 |
| Historical Artifacts | 原始資料說明 Notebook 當前缺失；舊衍生資料索引與部分程式有 LF／CRLF 所致 SHA-256 差異，舊嚴格綁定可能停止。歷史索引、已知 hash 與原成果保留，不默默重設綁定、不重跑舊研究；新輸入版本及正式文件另待驗證。 |

待補來源資訊包括里界下載版本與年度適用性、事故座標基準及 2025 第一當事人發布口徑、都市計畫下載檔專屬CRS／生效歷史／完整官方分類說明。Unit 1.5已承接學生接受面層B級3826工作假設，新增分類依據但非完整官方碼表，未知覆蓋及修復例外仍待審（見下方交接）；不再重開CRS或點註記調查。糖廍里依最新Revision不再追加代碼查證或設定分析資格障礙。Unit 1.3已取得官方人口碼與糖廍里正式名稱，主特徵65歲以上／0–14歲及年度／合併口徑已確認；補充最高齡界線、低樣本門檻等仍待審。事故CRS查閱市府與data.gov.tw同資料集後仍未確認：EPSG:4326僅工作候選，不能排除EPSG:3824等地理基準，未指派CRS；死亡兩欄不合併；另有6／4筆第一當事人程度碼5但2–30日總量為0，屬待查單向一致性疑點，不以單位不同略過或自行填補，詳見Unit 1.1來源表／表22C／R20。

### Project Roadmap and Sequential Handoff

PROJECT.md承接研究方向及單元狀態，不另建ROADMAP.md。Chapter0–2技術完成，學生於2026-11-29回報已Push；本機931377e基準存在。舊交接與各Unit歷史提交／驗收字樣保留當時狀態，不因本次Push回報改寫人工驗收紀錄。Chapter3正式開始且3.1本地完成，等待DA／DE／PM審查，不自動進3.2；B2／B3不足不阻核心事故＋B1，糖廍正常納入，環境及C負擔不自動入A主分群。

| Chapter / Unit | 狀態 | 研究範圍與條件 |
| --- | --- | --- |
| Chapter 0 Project Transition | 已完成；學生審查通過 | 依學生Unit 1.1明確指示，0.1–0.5盤點、定義、脈絡、環境與raw文件化均完成；未建立新研究正式分析資料。 |
| Chapter 0 / Unit 0.1 Existing Project Audit | 已完成；學生審查通過 | 唯讀盤點與歷史成果辨識，非新案正式分析。 |
| Chapter 0 / Unit 0.2 Research Definition & Feasibility Assessment | 已完成；學生審查通過 | 研究定義、可行性與必要唯讀診斷，尚無正式里層級資料。 |
| Chapter 0 / Unit 0.3 Project Documentation Update | 已完成；學生審查通過；待自行提交 | 依本次 Unit 0.4 指示確認審查通過；原階段僅更新 PROJECT.md，貢獻歸屬及 commit／push 仍待確認。 |
| Chapter 0 / Unit 0.4 Environment Setup | 已完成；學生審查通過；既有貢獻索引待核對 | 依本次 Unit 0.5 指示確認審查通過。獨立 .venv、19 項套件及專用 kernel 的實際測試完成；保留環境紀錄、VS Code 手動核對及受限權限說明。 |
| Chapter 0 / Unit 0.5 Raw Data Documentation | 已完成；學生審查通過；既有貢獻索引待核對 | 依學生Unit 1.1指示確認通過；四份已執行raw文件、15個原始檔hash及索引保留，不重建或覆寫。 |
| Chapter 1 Data Validation | 1.1–1.7本地技術驗證完成 | 依Unit2.1指示記錄；保留datum、死亡／R20、候選事件、固定幾何、B2部分就緒及B3時間／單位限制；技術完成不等於DA驗收／PM審查或所有資料無條件就緒。 |
| Chapter 1 / Unit 1.1 Cross-Year Traffic Accident Data Validation | 已完成；學生審查通過；待自行提交 | 依本次Unit 1.2指示確認通過；[Notebook](data/code/taipei_2024_2025_crash_validation.ipynb)與原輸出完整保留，下方記錄審查決策，未重跑／清理／合併／歸里。 |
| Chapter 1 / Unit 1.2 Village Boundary Validation | 已完成；學生審查通過；待自行提交 | 依本次Unit 1.3指示確認通過；[Notebook](data/code/taipei_village_boundary_validation.ipynb)與原輸出保留，接受固定456里及幾何面積分母，歷史／拓樸／AREA／datum限制不因此消失。 |
| Chapter 1 / Unit 1.3 Population Data Validation & Village Code Crosswalk | 已完成；學生審查通過；待自行提交 | 原[驗證文件](data/code/taipei_population_validation.ipynb)、[crosswalk](data/processed/village_crosswalk.csv)及[說明](data/processed/village_crosswalk_documentation.ipynb)保持原樣、不重跑。最新Revision接受糖廍納入456里主要分析；provisional僅證據狀態，舊2列NA／待審資格規則已被取代，無須另作糖廍排除敏感度或追加查碼。 |
| Chapter 1 / Unit 1.4 Urban Planning CRS & Source Validation | 已依Unit 1.5指示審查通過；提交仍由學生自行處理 | [Notebook](data/code/taipei_urban_planning_crs_validation.ipynb)、[官方證據包說明](data/raw/unit14_urban_planning_evidence_documentation.ipynb)保留原輸出及四圖；採原細計面B級EPSG:3826工作假設及固定快照限制，點註記排除，不升級正式認證。 |
| Chapter 1 / Unit 1.5 Geometry & Zoning Validation | 已依Unit 1.6指示審查通過；Git提交仍由學生自行處理 | [驗證Notebook](data/code/taipei_urban_planning_geometry_validation.ipynb)、[分類crosswalk說明](data/processed/urban_zoning_crosswalk_documentation.ipynb)、[分類來源說明](data/raw/unit15_zoning_classification_evidence_documentation.ipynb)原檔保留；linework優先、296鍵／13類、方案B及例外待確認政策已採用，不代表所有幾何／B2已無條件通過。 |
| Chapter 1 / Unit 1.6 Data Integration Review | 本地完成；待學生驗收及PM審查，未自行提交 | [Notebook](data/code/taipei_data_integration_readiness.ipynb)15 code cells／六圖，兩CRS結果相同但datum未認證，143修復105算法一致候選／38待審，456里品質及912／456整合通過。B2僅部分就緒，其餘可依明示假設進正式處理。 |
| Chapter 1 / Unit 1.7 Supplementary Data Validation | 本地技術完成；人工驗收待完成 | 12新來源、九家族raw說明＋證據文件、兩主驗證、歷史界／跨來源／B3診斷及其候選限制保留，未重跑。 |
| Chapter 2 Data Processing | 技術完成；本機931377e已核對，學生回報已Push；人工驗收仍待完成 | 17項正式交付及五項Final版本保留。Mode A直接分析；Mode B原件與113項依賴限制不變。學生Push回報不代表教師／團隊驗收、歷史證據散布許可或跨機器驗證完成。 |
| Chapter 2 / Unit 2.1 Standardized Accident Data | 正式CSV及兩Notebook已完成本地驗證；待學生審查 | 45,130列、191欄，一份事故資料及schema；保留全部第一當事人候選、原欄／NA／品質與來源追溯，不提前歸里。 |
| Chapter 2 / Unit 2.2 Village Base Data & Accident Spatial Assignment | 兩份正式資料及三Notebook已完成本地驗證；人工驗收待完成 | 456×41里基礎及45,130×91事故配對、四規格、兩schema、獨立說明與helper；未建立正式A／B／C，停止等待學生審查。 |
| Chapter 2 / Unit 2.3 Dataset A & C Feature Engineering | 四份資料與五Notebook本地驗證完成；人工驗收待完成 | A年度3648×128、合併1824×127；C年度3648×80、合併1824×79；各四規格完整里骨架、獨立分母／NA／R20與密度。未建B或模型，停止等待學生審查。 |
| Chapter 2 / Unit 2.4 Dataset B1 Population Processing | 兩資料及三Notebook本地驗證完成；人工驗收待完成 | 年度912×46、pooled456×46，456里12／24月完整，三核心人口特徵及原分子分母／固定面積保留；月人口跳動待審，不建B2／B3或正式整合，停止等待學生審查。 |
| Chapter 2 / Unit 2.5 Dataset B2 Urban Planning Processing | 一份B2、分類支援v2及三Notebook本地驗證完成；人工驗收待完成 | 456×127 B2、296×21 v2 crosswalk，兩schema及獨立說明；五observed／條件式區間、Q聯集、品質／數值殘差與同政策分類比較，全部456里保留，不建B3或最終整合。 |
| Chapter 2 / Unit 2.6 Dataset B3 Transportation Infrastructure Processing | 一份B3及兩Notebook本地驗證完成；人工驗收待完成 | 456×113 B3、schema／獨立說明及必要helper；七候選及敏感度，精確線／面／點處理與原固定面積，逐特徵readiness，全部456里保留；未建最終整合或模型。 |
| Chapter 2 / Unit 2.7 Final Analytical Dataset Integration & Validation | Final兩表／schema／Registry及四Notebook本地驗證完成；人工驗收待完成 | Annual3648×490、Pooled1824×490、494欄Registry，完整四規格／固定456里；來源逐值／dtype／NA與五輸出重現通過，新增人口品質註記，原GIS微量超界保留；停止等待DE交付確認、DA驗收及PM審查。 |
| Chapter 3 Exploratory Data Analysis | 本地技術完成，本次學生審查已接受 | 固定版本及 3.7 成果保留，Finding 01 核准採用。全組、PM 與教師另待確認。 |
| Chapter 3 / Unit 3.1 Analytical Dataset Audit | 本地技術完成，報告層級已審查，已本機提交 | 已核對交接 Notebook、helper 與 JSON。ec8b5a1 包含正式成果，即時遠端待核對。 |
| Chapter 3 / Unit 3.2 Univariate Distribution Analysis | 本地技術完成，報告層級已審查，已本機提交 | 已核對三項固定交接 SHA。ec8b5a1 包含正式成果，即時遠端待核對。 |
| Chapter 3 / Unit 3.3 Feature Dependence & Correlation | 本地完成，報告層級已審查，提交待辦 | 雙相關、共變異數、門檻／年度／規格、VIF、外部及距離診斷均有實際表圖及獨立驗證。 |
| Chapter 3 / Unit 3.4 Spatial Heterogeneity Diagnostics | 本地技術完成，報告層級已審查，提交待辦 | 456 里固定地理、四種權重、行政區變異、候選門檻、Global Moran I、年度及配對逐里差值。 |
| Chapter 3 / Unit 3.5 Low-Count & Proportion Estimation | 本地技術完成，報告層級已審查，已本機提交 | 十項 Wilson、固定先驗與 EB、30 次訓練期分割、模擬與比例候選，c0c20e7。 |
| Chapter 3 / Unit 3.6 Preprocessing & Candidate Selection | 本地技術完成，報告層級已審查，提交待辦 | 兩路線各十核心與八敏感度，18 組 2025 固定轉換。 |
| Chapter 3 / Unit 3.7 EDA Synthesis & Clustering Readiness | 本地技術完成，人工審查待確認 | RQ1 候選 Finding、綜整、候選矩陣驗證、分群計畫與學生核准門檻。 |
| Chapter 4 Accident Pattern Segmentation | TrackA，4.1–4.7本地技術完成；學生於5.1明示最終核准 | 主A-M03-K3、對照A-M04-K2、原B-M04-K2優先及名稱／附限制Findings02／03採用；教授與全組確認仍待記錄。歷史pending由新附錄取代現行狀態，不改舊檔。 |
| Chapter 4 / Unit 4.1 Clustering Model Design & Baseline | 本地技術完成，學生接受技術報告 | 八組 K=1 與八組 K=2、原標籤及群中心、固定重擬與低分母檢查。全組與教師人工紀錄待確認。 |
| Chapter 4 / Unit 4.2 K Selection & Cluster Validation | Mode A 本地技術完成，學生接受技術報告 | 28 組主模型及四組補充基準、內部及共同空間評估、候選短名單與交接。 |
| Chapter 4 / Unit 4.3 Cluster Stability & Algorithm Comparison | Mode A 本地技術完成，學生接受技術報告 | 十候選穩定性及 Ward 原成果保留。4.4 發現高 K 原始對齊有 233 筆未映射，依逐列證據保留實際分母。 |
| Chapter 4 / Unit 4.4 Cluster Profiling & Interpretation | Mode A本地完成；學生於4.5指令接受技術報告 | 原十候選、七深入解讀及Finding02草案保持原檔；非教授／全組驗收。 |
| Chapter 4 / Unit 4.5 Preprocessing & Spatial Specification Sensitivity | 學生於4.6接受附限制技術結果與歷史更正 | 81比較與Ward scope notice保留；受影響Ward_sub摘要持續停用，非全組／教授驗收。 |
| Chapter 4 / Unit 4.6 Cross-year Temporal Stability | 學生於4.7接受有限年度成員穩健性的技術結果 | 原3模型、455共同里及125／191／166轉組結果保留，不回改原2024優先模型。 |
| Chapter 4 / Unit 4.7 Final Cluster Selection & Delivery | 本地技術完成，學生於5.1接受附限制技術與最終建議 | 原4.7資產／pending紀錄保留；新5.1核准附錄使模型、名稱、Finding02／03決策生效。4.6／4.7本機14578cc已核對，遠端待核對。 |
| Chapter 5 Cluster-based External Comparison | TrackA；5.2技術接受、5.3本地技術完成待審查 | 五核心及十補充完整外部描述；分區差方向未辨識、設施來源限制保留。Finding05候選；5.4未授權、5.5完整敏感度未執行。 |
| Chapter 6 Direct Association Analysis | Track B 規劃；尚未執行 | RQ7 暫定，直接關聯比例及負擔；正式方法由 6.1 決定。 |
| Chapter 7 Integrated Research Findings | 跨 Track 整合規劃；尚未執行 | 7.1 Cross-track Evidence Integration，7.2 Integrated Findings & Implications。 |
| Chapter 8 Prediction | 暫緩 | 保留歷史選用規劃，須另行確認目標、時點與防洩漏設計。 |
| Chapter 9 Research Deliverables | 待執行 | 依實際完成研究及教師範本整理成果、報告與簡報，學生自行檢閱及提交。 |

### Unit 0.4 Environment Handoff — 2026-11-25

Unit 0.5 銜接註：本節原「待審查」敘述保留當時狀態；學生已於 Unit 0.5 指示確認 Unit 0.4 審查通過，仍不代表 Git 提交或 VS Code 介面選擇已核對。

- 新環境：工作包根目錄 `.venv/Scripts/python.exe`，Python 3.12.2 64-bit／Windows 11 AMD64，未使用 system-site-packages；全域套件、舊 kernel 及 175 個受保護既有檔案（排除本文件）經前後比較未變。
- [環境與重現指令](data/code/urban_crash_environment.md)、[127 項固定版本依賴清單](data/code/urban_crash_requirements.txt)、[可重跑驗證程式](data/code/validate_urban_crash_environment.py)、[實際測試結果 JSON](data/code/urban_crash_environment_validation.json)。未改寫舊 descriptive_requirements.txt；.venv 與 data/temp 使用原有 Git 忽略規則。
- 專案內 kernel `dssi-urban-crash`／**DSSI Urban Crash** 指向新環境；nbformat／nbclient 已實際執行三個測試 code cells 並核對 sys.executable。命令列不能確認 VS Code 介面目前選擇，學生依環境文件手動核對。
- 合成 CSV、圖表、執行後最小 Notebook、快取及安裝／測試紀錄僅置於 `data/temp/urban_crash_environment/`。合成測試數值不是新研究成果；未建立正式 processed、finding 或實際空間整合。
- 實際唯讀讀取：2024 事故 51,810×49、2025 事故 22,762×47（UTF-8-SIG）；人口 64,722×107（CP950）；里界 456 筆、PRJ 辨識 EPSG:3826；細計-面 15,518 筆／細計-文 3 筆（CP950、CRS=None）；事故對照表 PDF 4 頁。讀取成功不等於資料定義、幾何品質或分析適用性通過；未指派都市計畫未知 CRS。
- 未有未解依賴衝突或未安裝的指定套件；沙箱 Notebook 執行限制及 Windows 非阻斷提示詳見環境文件。既有 CRS／版本／資料口徑／代碼問題仍待驗證，正式 raw 文件化留待 Unit 0.5。
- 本階段成果待學生審查，貢獻歸屬待確認，學生自行 commit／push；環境已具備 Unit 0.5 所需工具，尚未開始下一單元。

### Unit 0.5 Raw Documentation Handoff — 2026-11-25

- 本次起始工作區乾淨；目前 HEAD `56920e4` 已含前階段 PROJECT.md 與四份環境檔案。本次未變更 HEAD，未回填先前的貢獻 reference；舊「待提交」文字保留其歷史狀態，貢獻及遠端推送仍須另行核對，不以本機 tracking ref 認證推送。
- 共同作者／貢獻者：詹明翰、謝子詮、曾翊涵；依學生本次回覆「三者共同完成」，不推定個別分工，不追溯改寫 Unit 0.3／0.4 歸屬。
- 四份正式資料文件位於 data/raw/，依教師 raw 範本保留 Data Description／Change for Your Own Data／Summary／Sample／Summary Stats；完整欄位表、前十列、摘要、已知問題及 A／B／C 來源關係均有實際輸出或明確規劃標記。
- 兩年事故＋PDF 共用事故說明；人口主檔另含里界名稱唯讀比對；兩份 GIS 說明逐一綁定全部現有配套。15 個來源實體檔各有 Data Artifacts 一列，未將正式說明本身當作 raw dataset。
- 四個官方頁的機關、更新日期與欄名於本次查閱；未重新下載原始資料，下載／收到日期、本機版本與歷史適用性仍未知。原 AREA、部分編碼欄及精確統計／發布定義未取得，文件明列未知而未由欄名編造。
- 四個乾淨 dssi-urban-crash kernel，31 個 code cells 全部完成；以 .venv/Scripts/python.exe、從 data/raw/ 工作目錄測試可攜定位，保存執行輸出與讀取前後 hash 檢查。無 processed、crosswalk、幾何修復、事故歸里、分區疊合或研究模型產出。
- 與 Unit 0.2 的事故／人口／里數／精確名稱配對／重複幾何數一致；本次補正面幾何類型細分並新增 143 筆無效面幾何及里界個體有效性診斷。歷史 Notebook、成果、原始檔與教師規範未改寫。
- Chapter 1 須處理：官方事故／座標及跨年欄位映射、傷亡／速限／年齡／缺失；里界版本、年度適用性、重疊／縫隙、AREA；人口正式代碼及糖廍里 crosswalk、統計基準；都市計畫原包、CRS、年代、圖層／分類、無效與重複／重疊幾何。
- Chapter 0 工具與文件已備妥供審查；Unit 0.5 與 Chapter 0 結束仍待學生審查確認，沒有開始 Chapter 1。貢獻 commit reference 由學生自行提交後再核對。

### Unit 1.1 Accident Validation and Candidate Definitions — 2026-11-26

- Chapter 0銜接：學生已於本次指示確認0.1–0.5通過；上方Unit 0.5原「待審查」敘述保留當時狀態，不再作為本單元阻礙。共同作者沿用詹明翰、謝子詮、曾翊涵，不回填個別分工。
- 文件索引：[跨年事故驗證與候選定義](data/code/taipei_2024_2025_crash_validation.ipynb)；§1單位／研究ID，§2完整欄位映射，§3官方碼表與年度分布，§4缺失／特殊／碼外，§5座標證據，§6 Dataset A，§7 Dataset C，§8清理規則／Sample Flow，§9待審決策。正式交付為一份已執行Notebook，未另建事故資料表。
- 固定輸入為兩年CSV、本機PDF及Unit 0.5事故raw文件；原始三檔hash與0.5一致，讀前／讀後檢查均通過。11個code cells於乾淨dssi-urban-crash kernel、.venv Python 3.12.2，從data/code工作目錄完整執行；不連網、不重跑舊Notebook，輸出僅保存在新文件，開發／驗證暫存位於data/temp/unit11_validation/。
- 研究用record_id建議由source_year、完整來源hash及CSV解析後的1-based原始邏輯列序構成，source_file另留；篩選第一當事人後不重編號。已於記憶體核對跨年唯一，但不是官方事故ID，候選事件鍵只用於診斷，不能據以自動刪重。
- 主要型態、位置、天候、道路型態、車種、性別等觀測碼均在本次可核對表單印列集內；照明／視距有版本混列，職業碼表不完整（21等未印列），碼外未證實值不可逕判無效。PDF支持死亡欄24小時候選解釋，CSV映射及2–30日追蹤／彙整仍待證，兩死亡欄維持分列。
- A九候選特徵已列中英文定義、端點、分子／有效分母、缺失、跨年限制及敏感度；尚非最終分群特徵。時間／週末分母為22,368／22,762，位置與型態22,359／22,750，多人受傷22,367／22,761。C六候選均保留有效N與缺失N；部分已知人數和不是完整總量。
- 20條規則有明確條件及逐年受影響數，均未正式套用清理。除了已確認第一當事人口徑，異常值處理只在記憶體標記／試算；新增R20傷亡條件式疑點：第一當事人程度碼5但2–30日死亡人數為0，有6／4筆，保留兩欄原值待查更新／追蹤口徑。全欄完整案例會令2024歸零，已明列不採用。Sample Flow為獨立有效條件，不是逐步排除漏斗，也不把可解析座標當作已歸里。
- CRS證據：[市府事故頁](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)、[data.gov.tw同資料集](https://data.gov.tw/dataset/130110)與官方表單（本次查閱2026-11-26）未提供足以認證此批datum的說明。X約121、Y約25只支持角度形式；EPSG:4326為未確認工作候選，不能排除EPSG:3824等，未set_crs／轉換／Spatial Join。
- 原Unit 1.1待審清單之速限0／502、年齡負值／0／高齡、照明及multi_injury，已由本次Unit 1.2明確決策更新，見下方審查表；不再將這些處理原則列為未決。官方定義、年齡有效分母、fatal_accident_ratio時間窗及後續低樣本／平滑／最終特徵仍待驗證；本次不重新執行事故分析。
- 後續仍需官方事件／發布口徑、死亡欄生成與追蹤（含R20的6／4筆條件式不一致）、照明／完整碼表及座標基準來源；Chapter 1里界／人口／都市計畫驗證依後續授權進行。原Unit 1.1完成當時未開始Unit 1.2；後續本單元里界驗證見下方。正式資料清理、事故歸里及研究模型仍未執行。

### Unit 1.1 Review Decisions — confirmed in Unit 1.2, 2026-11-26

以下為學生本次明確提供的已通過審查決策；是後續研究規則／候選規格，不代表清理、敏感度或分群已實際執行。Unit 1.1 Notebook保持原樣，其原「待審」狀態由此表銜接。

| Item | 審查決策及適用限制 |
| --- | --- |
| 觀察單位與缺失 | 第一當事人繼續作主要事故觀察單位；不採全欄完整案例刪除。保留45,130候選，非GIS後最終樣本。 |
| 速限0／502 | 保留原值及異常標記；定義未確認前不納主要平均速限統計，不因此刪掉整起事故。 |
| 年齡 | 負值不納有效年齡統計；0歲及超過100歲保留，等待定義確認及敏感度分析，不自行補值或刪事故。 |
| R20 | 2024／2025的6／4筆疑點保留原欄，不自行填補或刪除。 |
| 死亡欄 | 24小時候選欄及2–30日欄保持分列；後續原欄描述與排除R20的敏感度分析並行，發布口徑仍待證。 |
| 照明 | 暫不納主要分群；跨年定義與碼表仍待驗證。 |
| 多人受傷及特徵規格 | `multi_injury_ratio`保留候選；後續比較八個事故型態特徵（早尖峰、晚尖峰、深夜、週末、路口附近、追撞、側撞、人車碰撞）與加入多人受傷比例的九特徵規格，並注意傷亡profile非獨立驗證。 |

### Unit 1.2 Village Boundary Validation Handoff — 2026-11-26

- 文件索引：[行政里界驗證Notebook](data/code/taipei_village_boundary_validation.ipynb)；§1來源／歷史，§2 CRS／屬性，§3個別幾何，§4正面積交集，§5聯集／孔洞，§6面積，§7合成配對，§8事故datum後續，§9七張品質診斷圖，§10限制／交接。依教師data-processing範本保留README欄位；驗證表均在文件內，未登記成正式資料集。
- 五個原始配套hash與Unit 0.5一致；兩份既有銜接Notebook也綁定hash且未執行／修改。新文件11個code cells以.venv Python 3.12.2、乾淨dssi-urban-crash kernel完整執行，保存所有表、七張圖及八種合成情境斷言。暫存程式、執行檔及供目視核對的圖片位於Git忽略的data/temp/unit12_validation/，Notebook內嵌圖片可獨立檢閱。
- 官方[里界資料頁](https://data.taipei/dataset/detail?id=6b17b31d-4e16-495e-95b1-9fd1f47c80d8)為民政局公務GIS參考圖，收錄期間2010-08-17至2025-06-17，資源更新2026-09-21；本機DBF header僅記最後寫入2026-09-16。官方[年末統計表](https://www-ws.gov.taipei/001/Upload/367/relfile/48245/8011552/77090739-2147-45bc-9e12-03b5c5b7f6e8.pdf)顯示2024、2025年底各456里／12區，未提供兩年度全套名稱代碼或幾何。未取得完整異動清冊及相容歷史向量，不能宣稱無合併／更名／邊界微調；未下載額外圖資。
- 拓樸詳表保留157組每組面積／位置、335孔洞及27個bbox大小篩查標記。正常共享線1,034對、點接觸189對；包含與空間等價重複0。正面積門檻敏感度：>0為157對、>1e-8為124、>1e-6為17、>1e-4為10、>0.001為6、>0.01／0.1／1均1、>10為0（單位m²）；未採任何門檻當作修復規則。各里原幾何面積和減聯集為1.161745m²；聯集僅1個連續Polygon，孔洞成因未知，未填洞。
- 原AREA定義／單位／更新算法未獲證實。僅在暫視可與m²對照的假設下計算數值差：60里>1%、17里>5%、10里>10%；最大相對差南港東明34.2009%，最大絕對差南港新光164,708.48數值單位；逐里絕對差合計1,817,551.26但正負差合計僅126.24，不能以全市總量接近認證逐里。行政區合計已列文件；市界外部覆蓋缺版本相容的獨立幾何，統計土地面積271.7997km²不能替代獨立市界測試。
- 原Unit 1.2面積建議（已於Unit 1.3獲學生採用）：歸里與密度分母皆用同一hash原幾何在EPSG:3826的`geometry.area / 1e6`，原AREA保留供稽核；人口須另解歷史地理／代碼對照。事故每km²為空間密度，非設籍人口或交通暴露風險。固定快照現為已確認研究單位，仍不等於證實2024–2025原生邊界相同。
- 合成測試比較within／intersects／covered_by，涵蓋內部、共同邊、共同頂點、界外、重疊內、重疊邊界混合、缺失、不可解析。候選政策：只有within及covered_by皆唯一且同里才列明確內部；邊界／多重候選保留集合，有座標未配對與缺失／解析失敗分列，不取第一筆、不任意最近里或設定距離門檻；政策未用於真實事故。
- 事故datum沿用Unit 1.1未知，本次未取得新增官方定義。後續可經授權比較4326／3824假設轉3826的位置與配對敏感度，記錄operation、accuracy、grid／ballpark及軸序；預設null／近似轉換結果相同不能證明datum，不能反推指定正式CRS。
- 本單元只更新PROJECT.md及新增驗證Notebook；原始資料、舊文件／成果、教師規範均保留。未建立修復後Shapefile、processed、人口crosswalk、真實事故歸里或都市計畫疊合，未分群／推論。原Unit 1.2完成後依序等待審查；本次Unit 1.3已確認通過並完成下方人口驗證。正式歸里仍須datum、歷史對齊、多重／未匹配政策及實際敏感度驗證，並未由crosswalk完成取代。

### Unit 1.2 Review Decisions — confirmed in Unit 1.3, 2026-11-26

以下十項沿用學生本次明確決策；接受研究地理單位不等於完成事故歸里或證實歷史邊界相同。

| Decision | 已確認內容 |
| --- | --- |
| 1–3 固定地理單位 | 採現有456里作2024–2025固定研究單位；不宣稱與兩年歷史幾何完全一致，保留歷史適用及人口空間錯配限制。 |
| 4 原geometry | 原始geometry保留，不修復、不消除重疊、不填補孔洞。 |
| 5–6 面積分母 | 密度統一採EPSG:3826的geometry.area（換算km²）；原AREA保留稽核，不作主要密度分母。 |
| 7–8 事故配對狀態 | 共同邊界、重疊區及無法配對分別保留標記；不任意最近里指派，不取第一筆處理多重配對。 |
| 9–10 事故CRS與後續 | datum仍未確認，EPSG:4326只是候選；後續須實際事故配對及候選CRS敏感度驗證。本單元未執行。 |

### Unit 1.3 Population Validation and Crosswalk Handoff — 2026-11-26

本節保留當時驗證及試算；其中糖廍待審／主要密度NA／資格限制已被下方Unit 1.4最新Revision取代。舊Notebook及crosswalk未改寫或重跑，後續不得將provisional當作排除規則。

- 文件／資料：[人口驗證及crosswalk處理](data/code/taipei_population_validation.ipynb)、[456×11對照表](data/processed/village_crosswalk.csv)、[獨立processed說明](data/processed/village_crosswalk_documentation.ipynb)、[新增官方碼表來源說明](data/raw/unit13_official_code_evidence_documentation.ipynb)與[原始回應證據包](data/raw/unit13_official_code_evidence.zip)。三份新文件按教師範本以三個乾淨kernel實際執行4＋8＋5＝17個code cells；不覆寫／重跑既有文件，不另建年度人口表或HTML。
- 來源／版本：官方[代碼目錄168](https://www.ris.gov.tw/documents/html/5/1/168.html)、[現行索引167](https://www.ris.gov.tw/documents/html/5/1/167.html)、[歷史索引558](https://www.ris.gov.tw/documents/html/5/1/558.html)、RSCD0103及11109／11406／11409／11411／11509的VillageUTF8，共9個原始回應以原bytes封裝於新增ZIP，包內manifest保存精確網址、版本、取得UTC時間、逐檔hash及HTTP欄位；ZIP為本地保存容器，不冒稱政府發布ZIP。完整來源hash固定在Notebook中，離線執行不依賴暫存下載檔或即時網頁。
- 研究人口實測32,832列、計10,944列、24月份各456里，必要數值無缺失／非數值／負值，101年齡和與總人口、男＋女與計均一致；年月里碼性別唯一。兩年456碼集合一致，同碼未觀測名稱變更。官方五快照臺北456里碼／名相同；不是逐月異動清冊，不能由此認證歷史幾何未變。
- 代碼分層：RSCD0103官方名稱為省市縣市鄉鎮市區代碼、X(08)。官方村里表的11碼村里碼與8碼所屬區碼實際核對為8＋3；本機CPTVID為7碼CPTID＋3碼里尾碼，CPID為5碼的層級關係經逐列驗證，但未取得官方10碼編碼／跨碼轉換規格。以12區名稱建立區碼橋接後，455個精確配對里全部符合尾三碼規律，不作任意截碼／補零或全臺通用規則。
- 對照表一里一列，village_id＝CPTVID；population_code、boundary_code、village_id均唯一字串，原始兩端里名完整保留。455 verified_exact_match（99.7807%）、1 provisional_match（0.2193%）、verified_official及unmatched均0；候選覆蓋456／456，一對一、無跨區錯配或漏里。名稱精確配對不稱官方跨碼認證。
- 糖廍里：人口原名糖?里63000070015；里界原名糖蔀里6300700015。五版本官方村里表均列63000070015／63000070／糖廍里，支持人口碼及正式名稱；但尚缺官方CPTVID對照／里界誤植更正依據，因此只列高可信provisional_match。該證據狀態原樣保留；最新Revision已接受糖廍里與其他455里同規則納入，無須額外敏感度或繼續查碼。
- B1年度規則：只用「計」；年度平均人口＝12個月總人口和／12；高齡65+（含100歲以上）、兒童0–14比例各為12月該組人口和／12月總人口和。兩年合併改用24月平均及24月分子／分母，不直接平均年度比例。密度分母固定為同一原geometry在3826下的km²面積，AREA只供稽核。缺月、缺人口、零比率分母不補零；月人口和不解釋為實際人口總量。
- 補充候選可由原欄建立：working_age_population_ratio（15–64，與兒童高齡和為1）、oldest_old_population_ratio（80+或85+待選）、aging_index（高齡／兒童×100）、dependency_ratio〔（兒童＋高齡）／工作年齡×100〕、female_population_ratio（同月女／計）、population_change_rate（年度平均間變化或12月間變化須另定）。分母0則NA，年齡結構有代數依存；補充項不預設主分群，也不把設籍人口當通勤／事故／暴露人口。
- 記憶體試算：年度912列、合併456列，鍵唯一，比例0–1、平均介於月最小最大，逐年重組與24月直接計算的平均／年齡比例／密度一致，幾何面積皆正值。缺月及零分母反例測試通過。配對前後計人口10,944列不增不減；455已驗證配對覆蓋10,920月列／910年列，糖廍里24月列／2年列保留待審。候選密度另作診斷，主要密度2列NA是政策待審而非人口缺失；未正式輸出任何年度人口資料。
- 原後續限制（糖廍分析資格已由最新Revision解除）：保留固定地理／歷史人口空間錯配及里界拓樸限制；精確月內統計基準日與年齡計算細則仍待來源。事故datum、實際事故配對及敏感度、都市計畫CRS／幾何／分類仍未完成。現有Unit 0.5及1.1／1.2文件按原版本保留，不以新索引冒稱已改寫其舊待辦；人口採用決策現以下方Unit 1.4 Revision為準；Unit 1.3完成當時未開始1.4，本次1.4結果另列於下方。

### Unit 1.3 Review Decisions — Latest Revision Applied in Unit 1.4, 2026-11-26

- Unit 1.3審查通過，crosswalk維持456里、455 verified_exact_match＋糖廍里1 provisional_match；證據狀態不升級official。
- 學生根據五版本官方歷史人口碼、萬華區、455里代碼規律及一對一證據，接受63000070015↔6300700015；標準名稱糖廍里，原糖?里／糖蔀里及原始檔案不改。
- 糖廍里直接納主要人口、都市環境及後續整合，與其餘455里同規則；不另作排除糖廍里的敏感度、不再查碼，provisional不構成資格障礙，後續不得僅因此將人口密度或其他人口特徵設NA。此Revision取代附件舊敏感度要求及先前相反設定，不重跑Unit 1.3。
- 舊Unit 1.3程式中的integration_allowed及兩列NA僅是當時記憶體試算，後續新處理必須依456里全納入決策實作，不能直接沿用舊狀態閘門；本次不改舊Notebook／crosswalk或重新計人口。
- B1仍為密度、65+、0–14三主要候選；年度12月平均存量及加總分子／分母比例，合併24月重算，其他人口變數僅補充；事故分群資格不受名稱差異影響。

### Unit 1.4 Urban Planning Source and CRS Handoff — 2026-11-26

以下保留Unit 1.4完成當時的證據與待審狀態；面層工作假設及固定快照已由學生於Unit 1.5接受，現行決策與結果見下節，舊Notebook未改寫。

- 文件索引：[正式驗證Notebook](data/code/taipei_urban_planning_crs_validation.ipynb)、[來源證據說明](data/raw/unit14_urban_planning_evidence_documentation.ipynb)及[證據ZIP](data/raw/unit14_urban_planning_evidence.zip)。兩份新文件從乾淨dssi-urban-crash kernel、.venv Python 3.12.2執行11＋4＝15個code cells，保存完整表及四張品質診斷圖；不重跑既有Notebook。
- 新包保存12個官方原始回應：指定資料頁、主細計原ZIP、GIS入口回應、服務／面／點metadata、少量具名特徵查詢及筆數、官方主細計層級與通檢說明；manifest含URL、取得時間、版本、大小及hash。未成功取得的中央手冊／點控制請求另留失敗紀錄，不充作證據。外層ZIP是本地保存容器，原始回應bytes未更動；Notebook離線重現，不依賴暫存下載。
- 來源／版本：[官方頁](https://data.taipei/dataset/detail?id=3bab0a01-7936-4218-8cb5-f74dfcb43dda)為都發局臺北市都市計畫使用分區圖，內容標示2025-01，細計資源更新2026-04-09 11:49:14、主計11:49:21。本機六個細計SHP／SHX／DBF與本次官方同名配套逐bytes／SHA相同，獨立讀取的全屬性、schema、WKB及bounds一致，來源身分A；DBF header寫入2026-04-09，非計畫生效日。兩官方ZIP均無PRJ／CPG／XML／README。
- CRS直接證據限服務：[UrbanPlan2圖層2 metadata](https://uptilev.gov.taipei/arcgis/rest/services/UrbanPlan2/UrbanPlan2/MapServer/2?f=pjson)及點層0來源sourceSpatialReference為3826，服務顯示參考為3857。服務面15,511筆與下載15,518及欄位不同，不能聲稱全檔同版，outSR=3826亦非原CRS證明。同編號樣本指向不同分區／形狀，不能當跨版穩定ID。
- 以相同分區代碼／使用分區、頂點數及完整邊長序列辨識5個官方面樣本，其中3個取得唯一共同輪廓（官方編號100／5000／10000對本機103／4253／8863），另2個保留無對應，未用最近距離或同ID強配。邊長數值容差1e-6m附1e-8至1e-5敏感度，非地面精度或距離門檻。3826假設下Hausdorff約9.76e-10至2.79e-9m，3828約854.033693m；數值貼合不解釋成測量精度。
- 合理候選僅3826（TWD97／TM2 zone121）及3828（TWD67／TM2 zone121），PyProj核對datum／投影／參數／軸序／範圍。當前3826→3826為noop、accuracy0；3828→3826為資料庫operation的affine xoff828.589、yoff−206.915，accuracy7m，無不可用operation，PROJ_NETWORK關閉、不下載grid。這是所選資料庫轉換，不是任意平移以吻合圖面；完整operation／grid紀錄在Notebook。
- 證據分級：細計面 **B Strongly supported working CRS**，3826為有共同輪廓支持的工作候選；仍缺下載檔專屬投影定義／提供機關版本聲明，不能列A。細計點註記 **C Ambiguous CRS**，同包及服務支持3826候選但未建立3點的獨立共同控制，不能由面控制外推正式認證。原始兩層CRS=None、WKB不變，候選只在記憶體副本測試，未指定正式CRS。
- 原始面頂點417,971、點3，無非有限坐標；面bounds約X294,770.79–319,674.63、Y2,759,513.05–2,790,592.10，坐標量級及里界3826只作旁證。原數值小數對齊比例及97種原圖層bbox已列出，不作測量精度認證、面積或正式分區分類。
- 時間／替代方案：未找到研究兩年度各一份全市細計歷史SHP；計畫生效日與本機原下載日期仍未知，只能提出固定時點環境快照候選，保留2024事後／2025年內變動或後續修訂的時間錯配，不作事前環境、無時間洩漏預測或因果證據。主計面3,840（3,796 Polygon＋44 MultiPolygon）、點3,824，亦無PRJ，沒有較完整CRS優勢；規劃層級與管制內容不同，不直接取代／混算細計。
- Unit 1.5交接：保留Unit 0.5的143無效面、5組11列相同WKB、97原圖層／260分區碼、4使用分區空白及計畫／規劃範圍，部分重疊／覆蓋仍待檢查。官方GIS欄位及分區簡稱renderer有221個符號值，可作查證線索但非完整分類碼表；先取得／審查正式分類與範圍定義，不直接作B2。建議繼續現有細計面，若後續涉及投影後處理／面積／疊合，須學生採用3826工作假設與固定快照限制；本單元未修復、刪重、分類、算面積或Overlay。
- 若暫停B2，D原版仍可保留事故分群及B1人口比較，但環境解釋縮減；D改良版須重評環境特徵充分性。完成本單元後停止，等待學生審查，未開始Unit 1.5。

### Unit 1.5 Geometry and Zoning Validation Handoff — 2026-11-26

以下保留Unit 1.5完成時之結果與待審紀錄；學生於Unit 1.6已接受linework優先、原分類架構與方案B，現行個別例外／覆蓋診斷見Unit 1.6，新舊Notebook不回溯改寫。

- 接受Unit 1.4：續用細計面、記憶體EPSG:3826、B級證據、固定快照及歷史生效限制；不補PRJ、不換主計、不處理細計-文。糖廍里與其他455里同規則，不改provisional、不設資格NA、不重跑1.3。
- [幾何／分類驗證](data/code/taipei_urban_planning_geometry_validation.ipynb)12個code cells、[獨立crosswalk說明](data/processed/urban_zoning_crosswalk_documentation.ipynb)5個、[新官方證據說明](data/raw/unit15_zoning_classification_evidence_documentation.ipynb)4個，均乾淨DSSI Urban Crash kernel實際執行，保留21個code cells及六圖；不產出HTML、修復GIS或逐里Overlay／B2。
- 143無效：Self-intersection 67、Ring Self-intersection 52、Hole lies outside shell 15、Nested shells 9。僅無效筆試算linework／structure／buffer(0)。三法均有效，但後兩法各15空幾何；linework無空面、68筆GeometryCollection含80非面構件、195面components及51個小於1m²碎面。原始面積不是真值；linework面積總改變8.602910km²僅診斷，不能稱修復誤差。全部143筆穩定來源ID／原屬性／原因／bounds／方法差異／非面構件摘要留表，93高優先、50一般，需人審；建議linework作診斷起點，尚未批准正式採用。
- 原始WKB5組11列：1組三筆範圍要素（1／2／3），4組同類同主要屬性但單筆編號不同（13259／13261、14497／14498、14542／14562、15192／15194）。沒有刪列；同類union可避免面積重複。索引空間等價8對，其中新增非相同WKB為14450（圖層5／R3／第三種住宅區）對14454（圖層32／PEA／公園用地），兩原始幾何均有效，約0.000082291m²，屬C跨類衝突，不因極小自行刪除；完整比較見Notebook。
- 97原圖層、260碼完整檢閱；單碼不足以保留名稱／描述／簡稱差異，建立[urban_zoning_crosswalk.csv](data/processed/urban_zoning_crosswalk.csv)296組五欄複合鍵、12欄，對應15518原始列。18鍵8468列official_supported、275鍵7046列research_classification、1鍵1列ambiguous、2鍵3列excluded_non_zoning。資格為15514已分類eligible、3範圍、1待確認；55鍵540列mixed_special_use獨立保留，不逕併住商工。
- 三範圍原列＝圖層368細部計畫範圍1筆＋370規劃範圍2筆，只排除於分區面積用途。第四筆名稱空白「陽明山公園」圖層295／原編號2221，不因空白排除，不擅自當綠地，保留ambiguous_layer／unclassified。
- 新[官方分類證據包](data/raw/unit15_zoning_classification_evidence.zip)：法規FL003962現行114-07-09、歷史112-08-04及都發局專有名詞三件原回應，manifest載URL／版本／取得時間／bytes／SHA-256；歷史member名.html實為PDF，依Content-Type與magic讀取，不改bytes。法規第3條支持大類語義、都發局解釋支持公設研究合併；不證明全部本機代碼或個案計畫生效，不當完整碼表。renderer仍僅參考。住宅／商業(特)按明示母類作研究寬類，文教、IF產業服務及B指定用途等邊界歸類待學生審查。
- STRtree僅56,584對相交候選，避免120,396,403全組合。含範圍正面積48,554對；排除範圍後2,006對＝716同類＋1,272跨類＋18待確認對已分類，另共享線6,862對、點接觸1,168對。排除範圍後pairwise面積總22,640.679861m²，不是唯一重疊面積。大於0.01／1／10／100m²為813／320／25／4對，僅容差敏感度，不自動刪微片；全部組合、分位數及主要來源列見Notebook。
- 全市記憶體診斷（linework面構件參考，不是正式分區成果）：固定里聯集268.550083km²；已分類eligible覆蓋195.753924km²＝72.8929%；含待確認候選覆蓋243.679422km²＝90.7389%；未知面47.925545km²，其中未知獨占47.925497km²；全候選未覆蓋24.870661km²＝9.2611%。跨已分類唯一重疊909.784619m²，另已分類與未知重疊47.791979m²，集合可能交疊不可直接相加。候選超出固定研究區5.661111km²（已分類5.540911km²）。不推論未覆蓋處沒有任何分區。
- 面積規則建議待審：同類先union；方案A需官方逐案優先序，本次沒有，故不擅採。推薦B將跨類聯集及已分類對未知交集保留待確認，從各類有效分子扣除；方案C明示為非互斥覆蓋，可合計超100%。不任意指定類別優先或重新正規化成100%。非面構件獨立報告，不能靜默捨棄。
- 五主候選均有原始分區可定義，但未形成正式逐里值。分母固定原里面積，分子經審查規則處理的類別有效面交里；品質指標zoning_coverage_ratio、unclassified_area_ratio、unresolved_overlap_ratio、uncovered_area_ratio獨立報告，不當主要環境分群特徵。未知／未覆蓋／低品質不補零；NA粒度與覆蓋門檻待審，不自訂。交通／農保／其他公設僅補充候選；分區不等於實際使用、綠覆、道路長度或交通暴露。
- Unit 1.6條件：本單元本地驗證及文件已完成，但正式B2尚未無條件具備456里可比性。學生須先審修復／分類／重疊與覆蓋規則，決定未知處理與可接受品質，並另確認整合依賴；本次完成後停止，等待學生確認，不自動開始Unit 1.6。原始六細計配套、五里界配套、人口crosswalk及舊Notebook均保留原bytes，Git寫入由學生自行操作。

### Unit 1.6 Integration Readiness Handoff — 2026-11-26

- [主要整合審查Notebook](data/code/taipei_data_integration_readiness.ipynb)使用教師data/code範本與固定22項輸入hash，乾淨DSSI Urban Crash kernel完整執行15個code cells、六張實際診斷圖；未重跑舊Notebook、未輸出正式資料集。來源、兩crosswalk與舊成果維持原bytes。原有24筆Data Artifacts保留，不把診斷Notebook假登錄為正式資料集。
- 職務已永久確認：PM曾翊涵、DE謝子詮、DA詹明翰；本Unit DE主責、DA協作、PM審查。依學生明確回覆，目前僅Codex協助執行，成員驗收與審查尚待完成；共同作者與主要負責人不同，不追溯改作者／歷史貢獻，不推定人工審查已完成。
- 事故CRS：PyProj本機EPSG定義確認4326=WGS84、3824=TWD97 geographic、3826=TWD97/TM2 121；X=經度、Y=緯度，always_xy。4326→3826含inverse TWD97 to WGS84(1)，operation accuracy 1m；3824投影accuracy=-1未知；兩者均無ballpark、無所需grid或不可用operation，數值pipeline相同，兩年所有位置差分位數及最大值皆0m、行政里／狀態差0。故無法辨識原datum，建議4326僅作明示工作慣例、3824保留替代，不作官方來源認證或以配對率判定。
- 真實候選事故2024／2025為22368／22762，可解析22367／22760；各CRS下within與covered_by同里且唯一22351／22732，占全部99.9240%／99.8682%、占可解析99.9285%／99.8770%；界外或孔洞16／28、缺或不可解析1／2，其餘共享邊界／頂點／正面積重疊／其他多重及單一邊界皆0。四份audit共90260列只表示兩種候選的診斷複本，原候選仍45130筆，全部ID可追溯且互斥完整，未輸出正式歸里。
- 區名：原區序含明示名稱，但正式數字碼規格仍未知，不直接轉CPTID；以原字串區名比TNAME。唯一配對中一致21920／22294、不一致431／438、來源未知0／0；地址開頭無法判讀85／67筆。區名不一致距原始區域≤100m為320／327，>100m各111筆，最大6.410／5.317km；多數地址支持原區名（415／425），不能全部解釋為邊界捨入，遠距例外與可能座標／地址／版本問題留表，不指定最近里。非唯一空間例外另按區／時／型態列完整分布，未作統計推論。
- 歸里候選政策待審：A幾何唯一同里，且不帶區名／明確地址衝突者可先列保守候選21920／22292；其餘幾何唯一仍保留原結果及衝突旗標，不直接刪原事故。B多重候選需可信非空間資訊唯一排除，另標輔助待審；本次沒有多重實例，不能宣稱已驗證B效果。C未解邊界／重疊留待確認；D界外／孔洞／缺座標保留、不納尚無法確認的里統計。不取第一筆、不任意最近指派。2025有1里明確觀測事故數0，但不能由此保證真實全年無事故或將來源缺失補0。
- 都市計畫：143筆優先93高優先均逐筆檢查，linework面有效且正面積；三法面差≤10⁻⁶m²且非空者105筆列算法一致候選，38方法敏感待確認，其中21筆涉及主B2類別。這是浮點／算法一致性條件，非人工或官方正確性認證；原有效面不修復。保留非面構件及微碎片稽核。38筆三方法候選包絡在市研究區20.827694km²，供保守扣除，不保證真實誤差只限包絡。
- 分類：296鍵／13類及CSV不變；IF2筆39016.529m²、B指定展會1筆33594.480m²提出改mixed_special_use待審，診斷暫扣3筆分類待審面，未直接修訂crosswalk。其他B指定用途維持商業母類，C84筆文教維持文教學校寬類（非實際校園人流），540筆混合特殊為已知分類，不一律當未知。陽明山公園仍unclassified。
- 全市47.925545km²未分類面完全來自陽明山公園一筆，分布北投約27.469549、士林20.455996km²。方案B扣正面積跨類／未知交集957.577118m²，線／點接觸另留稽核不混入面積扣除；另保守扣方法敏感包絡與分類待審。候選覆蓋243.679422km²、已分類195.753924、有效174.854933，其中五主類73.143556、已知非五主類101.711378；未覆蓋24.870661、總不確定聯集93.695150km²。各品質集合可能相交，不相加；原里面積不改。
- 456里有效覆蓋率平均75.5839%、中位76.2057%、Q1／Q3為69.3985%／84.3513%，範圍0–99.3972%；90%以下407里，≥50／70／80／90／95／99%為441／331／162／49／16／2里。低值包含北投湖田0%、大屯0.3198%、湖山0.8060%、泉源1.3224%及士林溪山12.6513%；城市核心也有未覆蓋，不能只以山區解釋。完整456里表、407低覆蓋清單、行政區與地圖保存在Notebook診斷輸出，未選正式排除門檻。
- B2完整比例／零值政策：全部456里都有不確定範圍，故本輪沒有可認證「完整已知零」的里。住宅／商業／工業／文教／公綠觀測正下界為415／319／32／237／374里，其餘41／137／424／219／82里不能因觀測0就說指定分區不存在。L僅已辨識覆蓋或條件性下界；U=min(1,L＋不確定聯集比例)只在接受已知面正確及目前包絡涵蓋全部不確定的假設下成立，否則完整比例上界不可認證，不作信賴區間。正式完整比例不能由L直接填入；品質指標不當主要分群特徵。
- 整合測試通過：CPTVID字串456基礎、912 village-year、456合併鍵唯一，人口crosswalk一對一、24月計10944列全部銜接、年度／24月分子分母重組一致，912人口密度無缺值。糖廍2年及24月同規則計算、密度不缺、原provisional保留。B2固定快照many-to-one接入912列但不是年度獨立環境，同里兩年非獨立社區；B2不足未排除任何事故／B1架構，未保存正式整合資料。

| Dataset readiness（正式處理條件，非已產出） | Status | 限制及Chapter 2交付 |
| --- | --- | --- |
| 事故標準化 | Ready with explicit assumptions | 2.1可先做；來源ID、跨年欄位及局部分母，無官方事件ID與部分發布口徑限制保留。 |
| 事故歸里 | Ready with explicit assumptions | 2.2需學生接受工作CRS及A–D／衝突旗標政策；未解例外保留，不任意指派。 |
| 固定行政里基礎 | Ready with explicit assumptions | 2.2固定456原幾何，保留歷史及微量拓樸限制。 |
| Dataset A | Ready with explicit assumptions | 2.3依2.1／2.2後建分子、有效分母及缺失／低樣本旗標；最終分群樣本待EDA。 |
| Dataset B1 | Ready | 2.4可獨立處理，糖廍正常納入；設籍非交通暴露及固定地理限制保留。 |
| Dataset B2 | Partially ready | 2.5限經審查的觀測覆蓋／品質及條件性範圍，不冒充完整比例；不阻其他資料。 |
| Dataset C | Ready with explicit assumptions | 2.3依歸里；24h／2–30d死亡分列、傷亡缺失不補零，空間密度非事故率。 |
| 跨年度驗證架構 | Ready with explicit assumptions | 2.6保留year、同里依賴、2024擬合／2025指派及固定B2快照；未執行模型。 |

- 研究及交付優先序：先完成D原版基礎版（事故分群＋B1）；B2只在品質／目標量定義審查後補充，D改良版暫不建議啟動獨立環境分群，跨年度事故穩定性可保留，Prediction仍缺目標／時點／防洩漏設計。Chapter 2建議2.1→2.2→2.3、2.4可獨立、2.5有條件、2.6整合驗證；DE在data/交付已驗證／文件化資料，DA在finding/優先使用同版本，PM協調規範與交付審查，不以職務推定已完成工作。每Unit開始前團隊另確認Primary Owner／Collaborator／Reviewer／Deliverables，完成後記Actual Contribution。
- 本單元本地驗證完成，具附明示假設分項進Chapter 2的條件，仍待學生驗收／PM審查；未認證事故datum、全部修復或完整B2，未將Chapter 1所有資料無條件通過。完成後停止，不自動進Chapter 2；Git提交由實際成員依教師規範操作。

### Unit 1.7 Supplementary Data Validation Handoff — 2026-11-26

- 原因／範圍：學生於Unit1.6技術審查後追加12份原始資料，新增來源、歷史里界、跨來源事故及B3可建立性診斷；保留Unit1.6所有結果與限制，不重跑Chapter0／Unit1.1–1.6。正式分析資料集輸出仍為 **0**，不改固定里界、事故座標或兩crosswalk。糖廍里接受納入及provisional_match不變，不另查碼或排除敏感度。
- 職務／實際：DE謝子詮主責，DA詹明翰協作／分析需求審查，PM曾翊涵專案審查；共同作者三人保留。本輪僅Codex本地協助，無成員完成／DA驗收／PM通過之證據，不把分工當實際貢獻。Deliverables為12份資料之九家族raw說明、證據包說明、兩主驗證及本段紀錄，Actual Contribution與人類審查待據實補錄。
- 教師流程：使用四項本地skills（data-preparation、data-processing、raw-data-documentation、maintain-project-context）及原raw／data-code範本；正式新增 **12個Notebook、78個乾淨kernel code cells、5個PNG輸出**。九家族raw文件與12原檔對應，另有來源證據說明；[事故／里界驗證](data/code/taipei_supplementary_accident_boundary_validation.ipynb)、[設施／B3驗證](data/code/taipei_transportation_infrastructure_validation.ipynb)。共用[固定來源config](data/code/unit17_validation_config.json)及[診斷helper](data/code/unit17_validation_support.py)均在Notebook綁定SHA-256，重新執行不依賴手改temp表；ZIP安全路徑／完整CRC、原始hash、選取成員與讀取範圍留實際輸出。PNG、機器摘要僅ignored temp衍生，不登錄為正式資料。
- 來源證據：[來源證據包](data/raw/unit17_supplementary_source_evidence.zip)及[獨立說明](data/raw/unit17_supplementary_source_evidence_documentation.ipynb)保存原始HTTP回應、manifest／SHA及web工具原始擷取回應（明示不是HTTP原始bytes）。部分官方TLS過期，未繞過驗證。歷史說明候選URL意外回傳兩個外包ZIP，已保留原始回應、停止重取；其單一內包hash與學生113／114原檔完全相同，未替換原檔。其他來源僅metadata／檔內版本支持，不聲稱與官方最新版bytes相同。學生原始下載／收到日未知，2026-11-26為首次本機檢視，ZIP及檔名日期不當觀測日期。
- 歷史里界：本機`113村里界.zip`／`114村里界.zip`已證對應官方內包`202609301102412236.zip`／`202609301104109864.zip`，不是猜測不存在檔案。主層全國7953／7956列，臺北各456個有效Polygon，EPSG:3824（PRJ支持）→3826，VILLCODE透過既有crosswalk人口官方碼一對一、區名與標準名均吻合；臺北無新增／刪除／合併／拆分碼證據。1131128／11401031保留原成員字串，後者不強解日曆日期；只為官方年版快照，不認證全年逐日有效界。三合里附層獨立記錄、不混主層。幾何差不能單獨判定法定行政界變更，製作精度／測繪差仍可能。

| comparison | villages | nonzero_symdiff | sum_symdiff_m2 | min_iou | median_iou |
| --- | --- | --- | --- | --- | --- |
| 2024_2025 | 456 | 140 | 1.99144520 | 0.99999979 | 1.00000000 |
| 2024_fixed | 456 | 456 | 5994802.15378481 | 0.72208467 | 0.98998680 |
| 2025_fixed | 456 | 456 | 5994802.45331125 | 0.72208467 | 0.98998680 |

- 45,130真實事故沿用工作4326→3826、唯一配對／衝突互斥規則之記憶體診斷；未認證原datum，未輸出正式歸里。歷史界造成的狀態／歸屬改變完整列在主Notebook，不由較高配對率取代固定研究單元。

| year | boundary | N | unique | district_conflict | extra_address_conflict | outside_or_hole | missing | multiple_or_boundary | conservative |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024 | fixed | 22368 | 22351 | 431 | 0 | 16 | 1 | 0 | 21920 |
| 2024 | historical | 22368 | 22350 | 419 | 0 | 17 | 1 | 0 | 21931 |
| 2025 | fixed | 22762 | 22732 | 438 | 2 | 28 | 2 | 0 | 22292 |
| 2025 | historical | 22762 | 22730 | 426 | 2 | 30 | 2 | 0 | 22302 |

| year | status_changed | village_or_status_changed | district_changed | old_district_conflicts_resolved | new_district_conflicts |
| --- | --- | --- | --- | --- | --- |
| 2024 | 11 | 544 | 230 | 115 | 103 |
| 2025 | 12 | 585 | 249 | 124 | 112 |

- 事故斑點圖：22368／22762列、五原欄，CP950；2025僅一非法byte位於offset42947（實體第620行），可逆surrogateescape往返bytes不變，該受損地址不得進地址A或C配對。2024一完整重複列保留。匹配A為兩來源全體唯一日期分鐘＋無損原文地址，C為明示格式轉換後日期分鐘＋地址鍵全體唯一之候選，B為兩邊全體該分鐘皆唯一的剩餘候選，E未配對／不唯一，不按列序硬合；任何階段均不用座標／代碼／處理別／傷亡作鍵。C只轉換重複市區前綴、交口分隔符／末口及零偏移裝飾，不刪門牌巷弄或非零偏移、不模糊比對，兩地址原文保留；正規化鍵本身不稱無損可逆或官方事件對照。
- 全國版：各A1全年＋A2十二月、UTF-8-sig，每批5萬列讀18必要欄，先臺北地址再順位1；處理警局獨有口徑另報。每CSV兩行日期／事故類別尾註（每年26）不作當事人；各檔原「資料提供日期」逐條留表（不同於事故年、網站初次發布／更新）。原始總列、有效當事人與臺北篩選分開，未要求兩來源筆數相同，也未附加到45,130。

| path | national_raw_csv_rows | national_party_rows | non_observation_rows | taipei_address_party_rows | taipei_address_first | taipei_agency_first |
| --- | --- | --- | --- | --- | --- | --- |
| 113 | 888551 | 888525 | 26 | 51242 | 22115 | 21876 |
| 114 | 910283 | 910257 | 26 | 53053 | 22860 | 22647 |

| source | year | local_N | other_city_first_N | exact_unique | normalized_address_candidate | temporal_unique_candidate | local_unmatched | other_unmatched | other_key_duplicate_rows | other_bad_address | other_missing_coordinates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| accident_points | 2024 | 22368 | 22368 | 22346 | 0 | 0 | 22 | 22 | 22 | 0 | 0 |
| accident_points | 2025 | 22762 | 22762 | 22739 | 0 | 1 | 22 | 22 | 22 | 1 | 2 |

| source | year | local_N | other_city_first_N | exact_unique | normalized_address_candidate | temporal_unique_candidate | local_unmatched | other_unmatched | other_key_duplicate_rows | other_bad_address | other_missing_coordinates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| national_accidents | 2024 | 22368 | 22115 | 0 | 12087 | 8922 | 1359 | 1106 | 10 | 0 | 0 |
| national_accidents | 2025 | 22762 | 22860 | 0 | 12745 | 9087 | 930 | 1028 | 8 | 0 | 0 |

- 座標跨來源差異（匹配鍵未用座標）：A_same為數值完全相同、B_one_missing為僅一方缺、C_different均可解析但不同、both_missing兩方缺。日期唯一B配對不冒稱地址已證；來源同警方底層，吻合不是獨立地理認證。既有869區名／2額外地址／44界外／3缺座標逐條對照；新位置不自動改正區名或原座標。唯一事件對照支持的缺座標補充候選：斑點圖0、全國0筆；另列所有同時間／地址多重候選位置供審查，不將有座標但事件不唯一者視為可直接填補，原值、來源hash／成員／列與配對等級保留於Notebook，未套用。

| year | match_grade | coordinate_class | N |
| --- | --- | --- | --- |
| 2024 | A_unique_minute_exact_address | A_same | 22346 |
| 2025 | A_unique_minute_exact_address | A_same | 22738 |
| 2025 | A_unique_minute_exact_address | both_missing | 1 |
| 2025 | B_unique_minute_without_coordinates | A_same | 1 |

| year | match_grade | coordinate_class | N |
| --- | --- | --- | --- |
| 2024 | B_unique_minute_without_coordinates | A_same | 75 |
| 2024 | B_unique_minute_without_coordinates | C_different | 8847 |
| 2024 | C_unique_minute_normalized_address_candidate | A_same | 100 |
| 2024 | C_unique_minute_normalized_address_candidate | C_different | 11987 |
| 2025 | B_unique_minute_without_coordinates | A_same | 79 |
| 2025 | B_unique_minute_without_coordinates | C_different | 9008 |
| 2025 | C_unique_minute_normalized_address_candidate | A_same | 102 |
| 2025 | C_unique_minute_normalized_address_candidate | C_different | 12643 |

- 傷亡／代碼：全國與地方原文地址A為0；採A／C具地址支持的候選逐碼檢查事故型態、位置、第一當事人車種、2024照明／2025光線，分列原文精確與C候選，B純時間者不納。全國中文標籤為候選事件實證補充，不冒稱官方事件認證，不用未出現值冒充已驗證完整官方碼表，不覆寫既有對照。地方明細沒有處理別欄，A1／A2只能在兩補充來源經各自A／C地址支持候選對應後比較。官方A1＝當場或24h內死亡、A2＝受傷或超過24h死亡，不直接認證地方所有死亡欄時間窗口。兩欄死亡分列、傷亡缺失不補零；R20六／四筆沒有同義個人傷勢欄，仍未解，不因事故合計一致結案。

| year | raw_exact_pairs | normalized_address_candidates | address_supported_pairs | national_casualty_parse_fail | local_death_vs_national_mismatch | local_death_plus_2_30_vs_national_mismatch | injury_mismatch | A1 | A2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024 | 0 | 12087 | 12087 | 0 | 0 | 3 | 30 | 39 | 12048 |
| 2025 | 0 | 12745 | 12745 | 0 | 0 | 1 | 9 | 30 | 12715 |

- OSM：包內README明示2025-01-01T21:21:00Z，ODbL1.0／OpenStreetMap contributors。737817全國道路僅bbox讀93215，其中研究區2km相關73507；機動候選40322線。有效線、fclass分組與oneway／layer／bridge／tunnel均留表；重複線聯集、平行分離車道保持表示，里內裁切非質心歸里。全市表示線聯集約3706.203383km，各里合計3706.203422km，微差含原界微拓樸／浮點，非真實中心線或VKT；共享界段單列。本地／主要比例為研究分組，缺完整OSM節點／轉向，端點degree不當正式intersection_density。
- 號誌：CP950、實際tab分隔，2710列，2699有效座標／11缺，唯一歸里2697、界外2、同位置重複涉及11列，ID本版唯一；來源區名與固定幾何歸區不一致118筆（不直接認定何者錯誤），名稱另含5筆測試及3筆LCS等待審單位，正式路口數需先審查納入規則，不能把所有位置列當實體路口；22里未觀測不等於無號誌，密度是路口位置紀錄，非燈頭。檔名20230706與資源2025更新不認證每筆研究年存量，界外／極端點另表不修正。
- 行穿線：六個明示層共19643個有效面，完全相同幾何涉及2414列；構件不直接等完整設施，長寬0／未知單位與1899／缺設置日保留。按里正面積交集先union，僅試算已觀測標線面積覆蓋，不把周長當設施長度，2024封裝不代表2025完整存量。
- 路寬：22676有效尺寸線，全部road_width可解析公尺、標註中位8.0m，22655線長距寬度標註≤1cm。官方依都市計畫參酌地籍標註＋幾何形態支持為寬度尺寸線，不是道路縱向中心線或實測車行寬度；僅標註樣本中位數Partially ready，加權平均／窄寬路長比Blocked，不任設門檻。
- 標線型人行道候選檔：43016有效面、30種LICODE，20494列屬明示行穿線代碼，與舊行穿檔keyid重合19643；未取得可靠人行道子集碼表。整檔覆蓋僅以NOT_sidewalk名作資料範圍診斷，全部人行道長／密度／面積特徵Blocked。2026快照、現存設置日資格不含拆除／遷移歷史，無法宣稱2024–2025事前暴露。
- 捷運：390入口、119站名標籤（無正式站碼），280唯一歸里、110市外，市外距市界800m內15點保留，未因在新北先刪；318里未觀測入口非交通活動為零。300／500／800m先union的市內覆蓋約28.002336／58.374045／92.927724km²，含跨界入口額外0.016556／0.102257／0.431737km²。2026-08-04快照無逐入口設置史，候選直線可及範圍非步行時間或流量。
- B3定義／逐里：主Notebook保存22項逐變數來源原欄、觀察單位、分子／分母、單位、CRS、時間、重複／缺失／界線／涵蓋及用途限制；完整456里計數、比例、缺值、觀測零、極端里與12區分布均在記憶體輸出。原里面積分母不改，未觀測不當完整已知0；Blocked欄保NA。優先少量道路密度、號誌密度、MRT候選buffer覆蓋，major比例次候選，無模型／顯著性選特徵。B3僅分群後外部特徵，整體不無條件升為主要環境解釋，更不校正真實交通暴露。
- 待學生審查政策：維持固定456、主44,212／幾何敏感45,083候選；歷史界敏感比較另候選但不替界，不重開糖廍；補充座標只提交候選不套用；死亡欄及R20未自行結案；B2仍補充；B3分項而非整體Blocked。原決策、新證據、影響數、處理成本、解釋後果與待審事項保存在事故主Notebook，沒有把建議寫成已獲學生批准。

| component | status | conditions |
| --- | --- | --- |
| 事故標準化／跨年度 | Ready with explicit assumptions | 45,130候選；缺官方事件ID，依來源hash+列鍵；照明跨年差異、R20／死亡窗口仍保留 |
| 事故歸里 | Ready with explicit assumptions | 固定456原幾何、工作4326；主44,212、幾何敏感45,083維持；來源吻合不認證位置 |
| 固定行政里基礎 | Ready with explicit assumptions | 456原幾何面積；歷史年版只診斷，不取代固定界 |
| Dataset A | Ready with explicit assumptions | 八項基本組成與加入多人受傷的九項規格待Chapter2處理；缺值有效分母、低樣本及零事件NA |
| Dataset B1 | Ready | 承接Unit1.6；既有crosswalk及12/24月分子分母政策，糖廍里同規則納入，固定地理與設籍非暴露限制保留 |
| Dataset B2 | Partially ready | 沿Unit1.6方案B；未覆蓋／未知不補零，105修復一致／38待審，不拖延核心 |
| Dataset C | Ready with explicit assumptions | 事故負擔非暴露校正率；死亡原值分列不冒稱全部官方24h認證 |
| 跨年度驗證架構 | Ready with explicit assumptions | 保留year與同里依賴；2024擬合／2025指派，B2/B3固定快照非年度獨立觀測 |
| B3 OSM | Ready with explicit assumptions | 已觀測道路表示密度與分類；路口密度Blocked |
| B3 signals | Ready with explicit assumptions | 已觀測路口位置；時間未知、重複診斷保留；118筆區名不一致及名稱含測試／LCS等單位待審；本表只計觀測位置紀錄。正式實體路口需先確認排除／合併規則，不能把全部列當路口。 |
| B3 crossings | Partially ready | 僅已觀測幾何面積覆蓋；完整設施數與長度Blocked |
| B3 road width | Partially ready | 僅計畫寬度標註樣本中位數；縱向加權及窄寬比Blocked |
| B3 sidewalk | Blocked | 混合標線檔未證人行道子集、2026時間錯配 |
| B3 MRT | Ready with explicit assumptions | 2026出入口快照、含跨市buffer；非歷史或流量 |

- 建議Chapter2順序（取代舊規劃作後續候選，未啟動）：2.1 Standardized Accident Data → 2.2 Village Base Data & Accident Spatial Assignment → 2.3 Dataset A & C；2.4 B1可獨立，2.5 B2有條件，2.6 B3來源分項，2.7 Final Integration & Validation。DE交付已核對／文件化processed，DA驗收分析需求，PM審查規範與交付。不得因人行道或B2不足拖延D原版＋B1核心；D改良版／Prediction仍有條件／暫緩。
- Git儲存：OSM 215526345 bytes（205.54MiB）超一般GitHub100MiB限制，但**本次開始前已由既有Git LFS追蹤**（HEAD為134-byte指標，oid與工作原ZIP相同）；本輪只讀檢查，不安裝／改LFS、.gitattributes或.gitignore、不操作stage／commit／push等。其他11原檔與44,635,308-byte新證據包各<50MiB，可用一般Git但需評估累積成本；新Notebook實際大小均<50MiB。未驗證遠端LFS物件已上傳；外部存放不能自行取代教師規範，若改方案待學生／PM確認，須有可存取版本URL／SHA／取得程序。單檔限制依GitHub官方about-large-files文件，非25MiB網頁上傳限制。
- 本地保護：12補充來源hash與基線相同，除授權更新PROJECT.md外既有211檔不改，兩crosswalk、原始資料、舊Notebook、教師規範與模板均保留；main／HEAD不變、無staged項目、正式processed輸出0。正式結束Chapter1並附假設分項進Chapter2的**技術條件已具備**，仍待學生驗收與DA／PM審查，不把待審政策當已確認，不自動執行Unit2.1。

### Unit 2.1 Standardized Accident Data Handoff — 2026-11-26

**現行工作規格與驗收分開。** 本次學生明示採用以下Chapter1技術規格並啟動Chapter2；Chapter0及1.1–1.7為本地技術驗證完成，不表示成員已完成DA驗收／PM審查。D原版為主，事故＋B1核心、B2補充、B3優先外部候選及補充；D改良版與Prediction暫緩。舊交接／候選建議保留其歷史狀態，衝突時以本次規格為準。

- 來源／觀察單位：仍採兩年臺北事故明細，2024原51,810列選第一當事人22,368，排除29,442個非第一當事人原列僅為觀察口徑；2025全22,762為第一當事人。正式CSV完整保留45,130個候選，不依缺值、座標、區名或補充欄刪事件；不把補充資料加入總數，不宣稱官方唯一事故ID。八項必要來源／既有證據hash先核對，沒有重設expected或重跑Chapter1 Notebook／全國大型資料。
- 位置工作規格：EPSG:4326工作慣例、原datum未官方認證；既有4326／3824轉換相同不當datum識別。Unit2.2固定456原幾何；幾何唯一、原行政區一致且無明確地址衝突作保守主規格（既有44,212候選），within與covered_by均唯一同里作幾何敏感規格（45,083候選）；**2.2必須依本正式CSV重新驗證，2.1不提前套用或排除**。三筆缺座標保留，不採外部位置補值或未證修正。
- 歷史界工作規格：保留2024／2025官方年版敏感度，原544／585筆里別或狀態變更是診斷，不替換主固定456。後續優先檢查A、C及分群穩定性；若計歷史地理事故密度，分母須記對應原幾何面積與版本；不為歷史界另建完整B1／B2／B3流程。本Unit未做歷史界正式敏感分析。
- 補充證據：沿用Unit1.7，斑點圖已配對且均有座標者未提供新位置；全國C候選仍有對照不確定性，受傷30／9筆差異不判哪方正確、不覆寫。原死亡時間窗及R20六／四筆未解；不重新掃描全國資料、查事故CRS或下載大型資料。
- B1／糖廍：人口密度、65歲以上及0–14歲比例維持核心；糖廍里正常納主要分析、provisional_match只表證據狀態，不設人口NA、另查碼或排除敏感度。本Unit未處理人口。
- B2承接：原細計面B級3826工作CRS、固定快照、105算法一致修復候選與38方法敏感分開、方案B跨類重疊規則；IF／B指定展會分類延2.5，陽明山公園仍未分類。已辨識覆蓋不冒充完整分區比例，不因B2品質刪其他資料集行政里；本Unit未修復GIS或修訂crosswalk。
- B3承接：2.6優先osm_road_density、osm_major_road_ratio、observed_signal_location_density；行穿面積、標註路寬中位數、捷運500m buffer及入口密度補充。OSM為線表示非車流／實體中心線；號誌重複、區名衝突、測試／LCS先審查。捷運2026快照非事前環境，500m主要候選、300／800m比較；缺可靠拓樸／設施單位／分類的指標不建立。2.1沒有任何B1／B2／B3處理。
- 正式交付：[處理Notebook](data/code/prepare_taipei_crashes_2024_2025.ipynb)、[CSV](data/processed/taipei_crashes_2024_2025_standardized.csv)、[schema／完整字典](data/processed/taipei_crashes_2024_2025_standardized_schema.json)、[獨立資料說明](data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb)。**一份事故資料，45,130×191，50,400,834 bytes，SHA-256 `b2ac0704068319b74f9aef2a28ad810d0cef473894a2a5cd23976f3fa7d2c252`**；metadata schema 230,186 bytes，SHA-256 `c3f064b3572d940489bdc86bb5c49dfaea8a228a3e7addbc8f9544bad324b650`，不是另一份事故樣本。
- Schema／型態：沿用Unit1.1全部49對應列，照明／光線拆開後50個原變數字串完整保存；原始前導0、空白與座標精度可回查。191欄為93 string、80 boolean、12 Int64、6 Float64，含ID／來源、日期時間、原值／分析值、有效性與品質。四個年度適用旗標區分原欄不存在與來源空值。原死亡正式名fatalities_source_count，不使用24h認證名稱；schema_mapping_49僅保留Unit1.1歷史提案，舊F08暫定名稱已被本次中性定義取代，以columns正式字典為準。沒有geometry或village_id。
- CSV契約：UTF-8-SIG、LF；衍生缺值／年度不適用為`__MISSING__`，原始空字串仍為空。先以string、keep_default_na=False及唯一sentinel讀取，再依schema明轉nullable integer／float／boolean；True／False／NA不混同。日期YYYY-MM-DD、時間HH:MM、datetime為YYYY-MM-DDTHH:MM+08:00，分鐘精度、Asia/Taipei，星期一0至星期日6。原民國年另保留，未重複加1911。具名載入程式在兩Notebook內，不依賴手改temp或處理kernel。
- ID／來源：沿Unit1.1 `tpe-crash:{source_year}:{source_file_sha256}:r{source_row_number:06d}`，來源列為CSV邏輯資料列、1起算不含header，非清理後列序／物理行。所有45,130筆ID唯一且可重現，所有適用原欄均逐值回查原CSV；完整原列／含座標候選鍵重複均0。兩年各22筆日時地址鍵非唯一，僅標記、不當重複事故合併。
- 日期／局部有效性：日期時間兩年全有效；型態及位置各22,359／22,750，受傷22,367／22,761、原死亡22,359／22,755、2–30日22,359／22,752，可解析座標22,367／22,760，全部與既有基準一致。三筆缺座標完整保留，不因其他欄缺值影響某特徵分母；嚴格路口位置1另保留，未決定最終分群特徵。

| 事故旗標 | 2024 True／False／NA／有效N | 2025 True／False／NA／有效N |
| --- | --- | --- |
| morning_peak | 3323／19045／0／22368 | 3415／19347／0／22762 |
| evening_peak | 3332／19036／0／22368 | 3473／19289／0／22762 |
| late_night | 2119／20249／0／22368 | 2112／20650／0／22762 |
| weekend | 4988／17380／0／22368 | 4966／17796／0／22762 |
| intersection | 13556／8803／9／22359 | 13836／8914／12／22750 |
| rear_end | 3131／19228／9／22359 | 3440／19310／12／22750 |
| side_collision | 4483／17876／9／22359 | 4383／18367／12／22750 |
| pedestrian_collision | 1969／20390／9／22359 | 2046／20704／12／22750 |
| multi_injury | 6253／16114／1／22367 | 6409／16352／1／22761 |

- 特殊值：速限0為328／315筆、502為1／0，原值保留但不入預設有效速限；負年齡1／0不納結構有效年齡，0歲222／217及>100歲11／18保留並待審，不判必錯。年齡有效欄僅指非負整數結構，不認證待審年齡或自然人資格。兩死亡欄獨立、缺失非0，不用第一當事人傷勢代填總量。R20三態旗標True六／四筆；相應欄不足不可判者227／215為NA，未當False或排除事故。
- 執行及品質：兩個新Notebook各用乾淨DSSI Urban Crash kernel完成8／7個code cells，共15；固定來源、全年／第一當事人數、ID／全部原欄回查、日期／星期、時段端點、九特徵及嚴格路口的獨立定義／有效性、NA不轉False、R20、座標、年度專欄、輸出後精確值及dtype均通過。CSV／schema保存後重開核對，與記憶體資料逐值及dtype完全相同；原始來源hash不變，沒有以舊結果冒充新輸出。
- 版本／Git：CSV約48.07MiB，未變更LFS／Git設定；本機core.autocrlf=true且此CSV無明示eol屬性，後續學生提交／checkout需留意LF／CRLF造成bytes差異並重核固定hash，不能直接重設expected。這不改變本輪已通過的本機bytes契約；若版本變更須依教師規範記錄。Git寫入仍由實際成員自行操作。
- Chapter2順序：**2.1 Standardized Accident Data → 2.2 Village Base Data & Accident Spatial Assignment → 2.3 Dataset A & C Feature Engineering；2.4 B1 Population、2.5 B2 Urban Planning、2.6 B3 Transportation Infrastructure、2.7 Final Analytical Dataset Integration & Validation**。2.2／2.3以同一正式CSV＋schema／hash讀取；2.2重新驗證主／敏感配對，2.3按feature_valid算分子及有效分母，不直接平均跨年比例。DE交付同版本文件化資料，DA確認需求及驗收，PM審查規範／交付；本輪技術交付已完成不代表人類已驗收。
- 保護與停止：除本文件授權更新外，開始前226個既有檔案保持原bytes（含Unit1.7未提交成果、raw、兩crosswalk、教師規範及舊Notebook），未重跑舊分析或建立里層級A／B／C。僅Codex協助執行，實際成員貢獻及DA／PM驗收待完成。具備進Unit2.2技術條件，**完成後停止，等待學生審查，不自動歸里或進下一Unit**。

### Unit 2.2 Village Base and Spatial Assignment Handoff — 2026-11-26

- **本地技術完成，人工驗收待完成**：承接Unit2.1正式事故CSV，建立兩份正式processed dataset及各自schema／獨立說明。預定Owner為DE謝子詮、協作者及分析驗收為DA詹明翰、專案審查為PM曾翊涵；本輪實際為Codex協助執行，未將成員職務或保留的三人共同作者視為已完成個別工作或驗收。D原版及S0仍為主要規格，D改良版／Prediction暫緩。
- **輸入版本與讀取契約**：19份必要既有輸入均依先前正式紀錄固定SHA-256核對，另綁定本輪helper，共20項來源；完整清單內嵌於處理Notebook及兩schema。正式事故45,130×191、50,400,834 bytes、SHA `b2ac0704068319b74f9aef2a28ad810d0cef473894a2a5cd23976f3fa7d2c252`，為唯一事故觀測輸入，不重讀raw事故另建版本。依schema明示string、nullable Int64／boolean、float及時間型態，保留原空字串。附件誤寫的`**MISSING**`與固定Unit2.1 schema不符，本輪沿用實檔的`__MISSING__`缺值記號，未改上游CSV／schema／Notebook或重設hash。
- **固定地理與代碼**：456里、12區，原Polygon均有效且面積正；10碼CPTVID作共同`village_id`，固定原7碼CPTID另存，人口及歷史11碼代碼透過既有crosswalk一對一對應，不以截碼或模糊比對混成同套編碼。固定界原EPSG:3826及原幾何不變；157對正面積重疊涉143里保留。Unit1.2的335孔洞是**全市聯集**內環；個別里Polygon內環合計為1，兩者定義不同，已分列檢查，沒有填洞、snap、buffer或消重疊。
- **歷史版對照**：只在ignored temp安全解壓主圖層及五配套，2024採`113村里界.zip::村里界歷史圖資_113/VILLAGE_NLSC_1131128.shp`，2025採`114村里界.zip::村里界歷史圖資_114/VILLAGE_NLSC_11401031.shp`；保留檔名原樣，不另推定其曆日。原EPSG:3824轉3826後各456里有效幾何，原完整VILLCODE精確連至crosswalk.population_code，再連共同10碼ID，行政區一致且一對一。年度圖資只代表所選快照，不宣稱涵蓋全年每一天的法定界線。
- **面積與糖廍里**：固定幾何面積和268.550083831km²、最小0.031743936、中位0.207945634、最大16.324433788；歷史2024／2025和均約269.847772524km²、中位0.209283347，逐里面積與IoU／對稱差保留。原AREA只作追溯，不作主要分母。糖廍里共同ID `6300700015`、人口／歷史碼`63000070015`，標準名糖廍里、人口原名糖?里、固定界原名糖蔀里及`provisional_match`均保留，與其他455里同規則納入；無額外排除、設NA或追加查證。
- **事故點與行政區／地址**：全45,130筆保留，2024／2025為22,368／22,762；45,127筆有效Point，缺座標1／2筆，其他無效0。經緯度僅採EPSG:4326工作假設後轉3826，不稱官方datum認證，不改原X／Y、不補值。原行政區全可由明示區名判讀，不猜數字代碼順序；地址僅取明確市／區前綴，無法判讀85／67筆，未知不等於衝突、不單因此排除。
- **相同配對邏輯及完整狀態**：空間索引分別查within及covered_by，兩者各恰一候選且同里才是唯一內部配對。候選ID存排序JSON陣列，`[]`表示已查無命中、NA表示未建立有效點而未查；多候選不選第一筆、不擴增事故列數。十種互斥主狀態依序為缺座標、無效座標、界外／孔洞、邊界非唯一、多重幾何、predicate不一致、原行政區未知、行政區衝突、額外地址衝突、保守成功；所有零筆狀態亦保留定義，另存獨立旗標。固定及歷史採同一規則，未知原區不能成立保守資格，可判讀地址與空間區名衝突則排除保守規格。

| Specification | 操作定義 | 2024 | 2025 | 合計 |
| --- | --- | ---: | ---: | ---: |
| S0（主要） | 固定界幾何唯一、原區可判讀且一致、無明確地址衝突 | 21,920 | 22,292 | 44,212 |
| S1（敏感度） | 固定界幾何唯一 | 22,351 | 22,732 | 45,083 |
| S2（敏感度） | 對應年歷史界，與S0相同保守條件 | 21,931 | 22,302 | 44,233 |
| S3（敏感度） | 對應年歷史界幾何唯一 | 22,350 | 22,730 | 45,080 |

- **品質及基準重驗**：S0⊆S1、S2⊆S3且共同有效ID相同；所有不合資格ID均NA、全部ID存在456里主表。固定界主狀態2024／2025：缺座標1／2、界外16／28、區衝突431／438、額外地址衝突0／2、成功21,920／22,292，其他五狀態均0；S0未納入918筆全部保留。歷史界缺座標1／2、界外17／30、區衝突419／426、額外地址衝突0／2、成功21,931／22,302，其他狀態均0。Unit1.6／1.7指定數字全部吻合，未人工調整以符合基準。
- **跨界變化及距離**：2024／2025幾何唯一間變里533／573筆、配對資格改變11／12筆，合計變里或幾何資格544／585。原區衝突消失115＋124＝239筆，新衝突103＋112＝215筆；S0→S2失去資格109／118、取得120／128，不能以淨保留較高替換S0。比較明定雙NA同為未指派、單NA與有效ID不同、兩有效ID逐值比較。固定界衝突距原區原幾何超過100m各111筆，最大約6409.81／5316.70m；距離僅品質診斷，不作最近里補值、座標修正或強制改歸。
- **選擇風險及覆蓋**：已按年及原始／固定空間／歷史空間行政區檢查候選、四規格保留、區名／地址衝突、界外及缺座標率；空間無法唯一歸區另列，分母明示。S0納入／排除之月份、小時、週末、型態、位置、傷亡品質及九候選特徵均列有效N與缺值。例2024追撞納入3044/21914＝13.89%、排除87/445＝19.55%；2025為3339/22283＝14.98%、101/467＝21.63%，各組型態缺值6／3與9／3；2025多人受傷6231/22291＝27.95%對178/470＝37.87%，納入缺1、排除缺0。描述差異提示選擇性排除風險，須保留S1比較，不作推論或更改S0。完整912個village-year保留，四規格2024零觀測里0、2025各1（士林公館里`6301100044`）；零觀測不證明現實無事故。已列<5／10／20／30／50多門檻及逐里變化，未採正式排除門檻、未建立A／C或九項里比例。
- **正式輸出、版本及索引**：兩份資料合計僅2個processed dataset，schema是metadata；資料字典含所有41／91欄、型態、單位、來源、缺值與代碼命名空間。以下四檔均由同一[處理Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb)產生，兩份獨立說明分別為[里基礎說明](data/processed/taipei_village_base_documentation.ipynb)與[事故配對說明](data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb)。

| 正式檔案 | Shape / size | SHA-256 |
| --- | --- | --- |
| [里基礎CSV](data/processed/taipei_village_base.csv) | 456×41；345,137 bytes | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| [里基礎schema](data/processed/taipei_village_base_schema.json) | 20,481 bytes | `a7e5e3b4d77ab506736ecc940e26a87df6cace3a738cbdaeef1e835e6bed7070` |
| [事故配對CSV](data/processed/taipei_crash_spatial_assignment_2024_2025.csv) | 45,130×91；40,948,727 bytes | `2abcb5a69c8998c2f8b40c975404b93d629fd725899f74afc991f349d9201ba5` |
| [事故配對schema](data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json) | 37,204 bytes | `d43e0e3bcc1af2b7683d9466ccb4c441c39a6d9ce56f957b0ed5a89c1b487ad3` |

- **程式索引與執行**：[unit22_spatial_support.py](data/code/unit22_spatial_support.py)為新增正式helper，SHA `06af690caf93af87b0f203d354fc894310aee87eca1d9f6f33df6930b13863fc`，提供schema讀取、配對、品質診斷、穩定輸出與驗證；由Notebook相對路徑載入並綁定hash，不依賴手改temp或上份Notebook記憶體。既有.venv／DSSI Urban Crash乾淨kernel執行：主處理10個code cells、兩份獨立說明各8個，共26個及4組PNG診斷圖，實際輸出與圖均已檢查。主處理另以第二乾淨kernel重跑，四份CSV／JSON逐bytes hash完全相同；兩說明各自讀正式CSV／schema與上游資料核對，不重跑GIS。獨立逐值／dtype／ID／NA／原空字串讀回、候選JSON及來源座標／record_id對照皆通過。CSV為UTF-8-SIG、LF與`__MISSING__`，不能使用pandas預設NA／dtype推論取代契約。
- **後續技術交付**：Unit2.3可依record_id將Unit2.1正式CSV與本輪配對表一對一合併，再依各規格共同village_id連主表，完整建立912年里及456兩年合併單位；S0主要，S1–S3視問題作敏感度，不要求所有模型執行四次。合併兩年比例須加總分子及有效分母後重算，不能平均年比例；零分母NA。歷史地理密度用對應年歷史面積，固定共同分母密度用固定面積，兩者命名分開；2.4–2.6沿用共同village_id及固定面積。這些僅交付條件檢查，尚未產出A／B1／B2／B3／C或啟動下單元。
- **保護、Git與審查**：除授權更新本PROJECT外，開始前其餘230個受保護既有檔案須保持原bytes，最終核對記於ignored temp稽核紀錄；保留Unit1.7／2.1未提交成果、兩crosswalk、教師規範及歷史Notebook。Git維持main／原HEAD、staged空；未stage／commit／push／pull／sync或變更Git／LFS／.gitattributes／.gitignore。兩新CSV均小於50MiB；core.autocrlf=true且相關text／eol未指定，有日後行尾改寫破壞hash風險，只建議學生審查LF規則，不自行套用或重設hash。DE交付確認、DA對地理／敏感度及選擇風險驗收、PM規範／檔案審查與本人Git提交均待完成。
- **限制與停止點**：事故datum工作假設、候選事故無官方ID、三缺座標、原行政區／地址與位置衝突、固定界孔洞／重疊、歷史快照時間及S0選擇風險均保留，未宣稱來源錯誤已修正。具進Unit2.3的本地技術條件；**本輪停止，等待學生審查，不自動進Unit2.3**。以上為正式資料處理與診斷，未建立正式Finding或執行EDA／分群／預測／推論。

### Unit 2.3 Dataset A & C Feature Engineering Handoff — 2026-11-26

- **本地技術完成，人工驗收待完成**：本輪Codex協助建立四份正式processed dataset、四schema、五份已執行Notebook及一份必要helper。預定Owner謝子詮（DE）、協作者／分析驗收詹明翰（DA）、專案審查曾翊涵（PM）；保留三人共同作者，不推定已實際完成個別修改、交付確認或驗收。D原版及S0主要，D改良版／Prediction暫緩，未開始Unit2.4。
- **來源與整合**：13份必要既有輸入（Unit2.1／2.2三CSV、三schema、三獨立說明、兩處理Notebook、Unit2.2 helper及Unit1.1定義驗證）依既有固定SHA逐檔吻合；加本輪helper共14項來源，完整hash清單內嵌處理Notebook及四schema。只選必要欄位，依實際schema明示string／nullable Int64／Float64／boolean、UTF-8-SIG及`__MISSING__`；讀取檢查原受傷空字串2筆與NA分開。45,130筆事故以record_id一對一整合，source_year及eligible／ID一致；不重讀raw、不重跑標準化或GIS、不修改上游hash或檔案。

| 規格 | 用途 | 2024觀測事故 | 2025觀測事故 | 兩年觀測事故 |
| --- | --- | ---: | ---: | ---: |
| S0 | 固定界保守，主要分析 | 21,920 | 22,292 | 44,212 |
| S1 | 固定界幾何唯一，必要選擇敏感度 | 22,351 | 22,732 | 45,083 |
| S2 | 歷史界保守，地理版本敏感度 | 21,931 | 22,302 | 44,233 |
| S3 | 歷史界幾何唯一，共同敏感度 | 22,350 | 22,730 | 45,080 |

- **骨架與主鍵**：四規格各456里，年度各912列，共3648列，主鍵`specification + village_id + year`；pooled各456列，共1824列，主鍵`specification + village_id`，period_years=2。各規格不是獨立樣本，不混合加總；共同10碼village_id及區／標準里名沿用里主表。糖廍里`6300700015`同規則保留，不因provisional排除或補NA；2025士林公館里`6301100044`四規格均保留0觀測，其他年度與pooled骨架亦完整。
- **Dataset A**：九主要候選morning_peak（07–09）、evening_peak（17–19）、late_night（22–06）、weekend（週六日）、intersection（位置1–4）、rear_end（型態13）、side_collision（型態16）、pedestrian_collision（型態1–9代理）及multi_injury（受傷≥2）；另保存strict_intersection（位置1）。全部直接使用既有三態特徵及valid旗標，每項各有numerator／denominator／false_count／missing_count／coverage／ratio與5／10／20／30／50低有效分母候選旗標。A1八項排除multi_injury，A2九項包含，schema明列欄名、不另存重複CSV；未決定最終分群特徵。人與車代理非所有行人涉入，多人受傷非重傷程度，九比例非總和1完整組成，不正規化或刪相關變數。
- **分母與pooled**：每項numerator＋false＝denominator，denominator＋missing＝observed_N；ratio=num/den、coverage=den/N，den=0則ratio NA、N=0則coverage NA。S0時間／週末無缺失，位置／型態有效分母21914／22283（缺6／9），multi_injury為21920／22291（缺0／1）。S1位置／型態22343／22722、S2為21925／22292、S3為22342／22720，不能以總事故數取代。pooled直接加總原始分子、有效分母、False及缺失數後重算；與事故層級直接兩年彙整逐值及NA精確一致，沒有平均年度比例或平均覆蓋。
- **Dataset C與傷亡缺失**：觀測事故數、has_observed_accident、期間、四規格及五低事故數候選旗標皆保留。injuries／fatalities_source／fatalities_2_30d各自有已知有效人數和、valid／missing／positive accident counts、coverage、all_missing及partial_missing旗標，並保留平均每事故受傷及原死亡欄正值事故比例的分子／分母。空集合觀測和定義為0，有事故但全缺傷亡則NA，部分缺失只代表已知有效值和；原死亡中性名稱不認證24h，兩死亡欄不合計。S0受傷和2024／2025為29153／29510人，有效事故21920／22291、缺0／1；原死亡和68／56人、有效21914／22286、缺6／6；2–30日和4／3人、有效21914／22283、缺6／9。完整四規格結果保存於處理Notebook，不宣稱已知和是完整傷亡總量。
- **R20**：全候選基準True=6／4、NA=227／215通過。四配對規格各年True皆6／4；NA依S0／S1／S2／S3分別214／204、225／212、215／205、225／212，False另列。主傷亡口徑及A／主事故數不變；敏感度只排除明確True，保留未知並重算三傷亡欄各自分母，另保存原值及差值。S0已知受傷和由29153／29510變為29144／29503（兩年58663→58647），兩死亡欄已知和不變；不據此判定哪個來源欄錯誤。四種合成nullable年度加總情境及零分母／未知R20保留檢查通過。
- **密度分母**：固定期間密度`observed_accidents_per_fixed_km2`為N／原固定km²，年度當年、pooled兩年累計；`mean_annual_observed_accidents_per_fixed_km2`為N／（固定km²×period_years）。S2／S3另有`historical_area_time_km2_year`及`historical_mean_annual_accidents_per_km2`：年度該年歷史面積×1年、pooled兩年歷史面積和作面積年分母，屬平均年度而非兩年累計密度；S0／S1不適用為NA。全部面積獨立核對正式Unit2.2里主表，不用AREA，不解讀為交通暴露校正率或個人風險。
- **低樣本及跨規格診斷**：已檢查年度／pooled觀測數、各特徵有效分母分布、零有效分母及5／10／20／30／50門檻。S0／S1／S2／S3 pooled低於20筆的里數22／22／25／25、低於50筆123／121／125／122；pooled均無零觀測里，2025各1、2024各0。2025公館各特徵den=0、ratio／coverage NA，傷亡均數／死亡正值比例NA，事故密度0；沒有移除任何里。跨規格僅雙方有效值作數值差，單／雙方缺失與事故資格差另列。pooled S1相對S0在140里改變觀測數，追撞135里／多人受傷140里比例不同，最大絕對差約6.70／10.19個百分點；S2／S3相對S0觀測數變化345／358里。這些只是資料品質差異，保留S1必要敏感度，不改主規格、不作推論／分群，正式低樣本與平滑政策留Chapter3。
- **正式索引與版本**：共同[處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb)；新增[unit23_feature_support.py](data/code/unit23_feature_support.py)提供schema讀取、特徵工程、nullable彙整、獨立驗證及診斷，SHA `0d2078a764239aba8035355b224193c3b4c073995c860575bf4ed19834607fcc`。四CSV及各自schema、獨立說明見下表及Data Artifacts；四schema共128／127／80／79欄字典，含dtype／定義／單位／來源／缺失規則、鍵／期間／規格及完整來源綁定。

| 正式CSV（各有同名_schema.json及_documentation.ipynb） | Shape | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [Dataset A Annual](data/processed/taipei_dataset_a_annual.csv) | 3648×128 | 2,605,036 | `4e264176c970263777eb4c564f427e1f839a45b31552a37bc4bdbfbed6b09422` |
| [Dataset A Pooled](data/processed/taipei_dataset_a_pooled.csv) | 1824×127 | 1,362,574 | `081c7dd42c94e16a5684f27edaebd310a9c556bae7460783dd87fde8d26ea46a` |
| [Dataset C Annual](data/processed/taipei_dataset_c_annual.csv) | 3648×80 | 1,545,763 | `9ab1970ed0f790ebdf31e1726094493305da00ac4efaf84b8a554f7debfa560e` |
| [Dataset C Pooled](data/processed/taipei_dataset_c_pooled.csv) | 1824×79 | 799,355 | `caceea61ff906b3e2f0b4796a31af3373a929307a0c7f7094fb9373794f76bc6` |

- **實際執行與讀回**：既有.venv／DSSI Urban Crash，主處理10 code cells及四組診斷PNG，四獨立說明各8 code cells，合計五Notebook／42 code cells保存實際輸出且無error。最終版本由兩次乾淨kernel重跑，八份CSV／schema bytes hash一致；四說明各自驗證輸出及producer／helper／來源hash，讀saved檔核對A/C共同主鍵與事故數、pooled對年度計數與nullable傷亡和、面積與里主表一致，不重跑GIS。逐值、dtype、ID、NA、空字串語義及未四捨五入浮點精確讀回通過。診斷圖已檢視，無正式Finding或HTML要求。
- **後續交付及限制**：Unit2.4–2.6可沿用Unit2.2共同ID及固定面積，不需要重做事故工程；2.7可依年度／pooled共同主鍵一對一整合A、C及未來B1／B2／B3。Chapter3可直接取S0年度912／pooled456列、A1/A2、嚴格路口、有效分母／coverage／低樣本與S1–S3；未來2024訓練之模型前處理及分群中心只用2024擬合，不能使用2025驗證資訊。尚未建立B／最終整合、做EDA／模型／推論或決定樣本門檻。原datum、無官方事件ID、歷史快照／拓樸、死亡語義及R20未解，不把技術完成當所有資料已無條件可分析。
- **保護、Git及停止**：除PROJECT授權更新外，其餘238個既有受保護檔案執行前後hash須一致；最終稽核記於ignored temp，不動raw、crosswalk、教師規範、Unit1.7／2.1／2.2未提交成果或舊Notebook。維持main及原HEAD，staged空，未執行Git寫入或更動.gitignore／.gitattributes／LFS／環境。沿用core.autocrlf=true及未指定eol的hash風險，僅建議學生審查LF規則，不自行套用。DE交付確認、DA驗收、PM審查及本人Git提交仍待完成。**具進Unit2.4的本地技術條件，本輪停止等待學生審查，不自動開始Unit2.4。**

### Unit 2.4 Dataset B1 Population Processing Handoff — 2026-11-26

- **本地技術完成，人工驗收待完成**：Codex協助建立B1年度及pooled兩份正式資料、兩schema、三份已執行Notebook及必要helper。Primary Owner謝子詮（DE）、Collaborator / Analytical Reviewer詹明翰（DA）、Project Reviewer曾翊涵（PM）為預定分工；三位共同作者保留，未推定已實際完成交付或驗收。D原版維持主要，B1為核心外部人口環境，不自動加入事故組成分群；D改良版／Prediction暫緩，本輪未開始2.5。
- **來源與版本**：原人口[data/raw/112迄今各里人口數按年齡分.csv](data/raw/112迄今各里人口數按年齡分.csv)，SHA `a663a4f0329b18bb0514da7fd9f6845312d08fadef71e566faf1930c03541641`，嚴格CP950、64722×107，原期間2023-01至2026-10。人口工程10份既有必要輸入逐檔符合先前固定hash，加本輪helper共11項；原檔／原說明、crosswalk／說明、里主表／schema／說明及Unit1.3／1.6／2.2處理證據均保留原bytes，不重跑舊Notebook。原始空字串獨立檢查，不將processed的__MISSING__規則強套raw。另綁定A／C四CSV及四schema，只讀鍵作交付檢查，不作人口數值輸入。完整清單與hash內嵌於處理Notebook及兩schema。
- **研究月、性別與層級**：只選民國113／114、加1911一次成2024／2025，保留原年／月／碼／名／性別及統一年／月／year_month於記憶體。研究期含市／區／里33768列，其中里層級32832列，正式只用計10944列＝456×24；男／女僅驗證。101年齡欄（0–99逐歲＋100歲以上）與總計、男＋女＝計全部吻合；性別一致性1148112個數值比較無差異，研究人口無缺失／不可解析／非整數／負值／非有限值或重複鍵。市／區紀錄不重複加到里人口。
- **代碼與年齡**：既有[crosswalk](data/processed/village_crosswalk.csv) SHA `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69`，人口11碼精確連共同10碼village_id，456里一對一，與正式里主表代碼／區／原名／標準名／證據狀態一致；人口父區碼沿用Unit1.3已驗證階層，不由截碼重建village_id。高齡65–99加100歲以上共36欄、兒童0–14共15欄，15–64共50欄只作三群和＝總計的品質核對。糖廍6300700015↔63000070015及原糖?／糖蔀名、provisional_match保留，同規則正常納入，不另查碼或排除；士林公館6301100044不依事故零觀測篩除。
- **完整性與公式**：所有里年度各12個月、pooled24個月均完整，三成分有效月數皆12／24，coverage=1；三核心每年及pooled各456有效、0缺失。每類保留人口月存量和、有效月份與完整性、平均月人口及比例的原分子／分母；月和單位是計算用存量加總，不是期間不同個人總數。年度平均月人口=sum/12、pooled=sum/24，mean_monthly_population可非整數；elderly_ratio／children_ratio用相應人口月和／總人口月和，不平均月或年比例。缺月／成分缺值不補0、不改以較少月份平均冒稱完整期間，相關特徵NA；零人口分母比例NA，合成邊界情境已驗證。實際研究期未出現這些缺失情境。
- **固定面積與地理口徑**：population_density＝mean_monthly_population／fixed_village_area_km2，面積逐值等於Unit2.2 village_area_km2，沒有讀Polygon、重算面積、用AREA或歷史面積。B1不設specification、不複製S0–S3；事故配對規格不改原設籍人口。固定456里是研究共同框架，非每月歷史行政界線認證，人口精確月基準日及年齡計算慣例仍有限制。

| 期間 | 總人口月存量和 | 高齡人口月存量和 | 兒童人口月存量和 | 全市平均月人口 | 全市高齡比例 | 全市兒童比例 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2024（12月） | 30,039,269 | 6,780,091 | 3,677,758 | 2,503,272.4167 | 22.5708% | 12.2432% |
| 2025（12月） | 29,476,539 | 6,978,874 | 3,561,360 | 2,456,378.2500 | 23.6760% | 12.0820% |
| 2024–2025（24月） | 59,515,808 | 13,758,965 | 7,239,118 | 2,479,825.3333 | 23.1182% | 12.1634% |

- **加總與品質診斷**：24個月全市原始計紀錄×102人口欄2448格、12區×24月×102欄29376格，均與逐里加總精確相同。Annual原始人口月和／月數加總與直接24月彙整逐值及nullable dtype相同；完整兩年之年度平均人口平均亦與24月平均一致，但正式仍用原始和／24。全市與各區比例皆用人口分子和／分母和，不把里比例平均當全市比例；本單元未計全市密度，以免混用逐里面積和與union分母。
- **特徵分布與極端值**：完整九組（2024／2025／pooled×三特徵）有效N、缺失、min／Q1／median／Q3／max／mean／sample std已保存。pooled里密度中位26999.96、範圍52.13–105636.97人/km²，行政里高齡比例中位23.7070%、兒童10.9196%。最高密度萬華凌霄里平均月人口3353.33、固定面積0.031743936km²，保留小面積分母影響；最低北投湖田52.13人/km²。三特徵最高／最低里均核對原碼／面積，未刪極端值、補值、縮尾、標準化或對數轉換。
- **跨年與原始月跳動限制**：平均月人口2025較2024增加36里、減少420里，中位變動-106.4167人；高齡比例455里增加、1里減少，中位+1.0981百分點；兒童比例132里增加、324里減少，中位-0.1653百分點。已逐里比較人口絕對／相對、密度及年齡百分點，追查最大月變動及幸福／龍福／大仁原始24月序列。2025-06龍福里原總計5140→6215（+1075），幸福5537→4471（-1066），直接存在原檔，同月同區相反變動；兩里原名／代碼及12／24月皆完整，並非本輪漏月或crosswalk失敗。**變動原因及歷史空間可比性未獲證據確認，不能自行認定里界調整或資料錯誤；保留原值，待DA／PM審查，不因診斷排除或修正人口。**技術欄位完整不等於來源變動已獲實質解釋，未作人口原因識別或事故因果推論。
- **正式檔案索引**：[處理Notebook](data/code/prepare_taipei_dataset_b1.ipynb)及新增[unit24_population_support.py](data/code/unit24_population_support.py)，helper SHA `ce49653ccfec3fc9000f56f58076021ac906764806780d0c7a9e44b4aa2060a4`，提供CP950讀取／既有對照、月組成、完整性、年度／pooled、獨立schema讀取與品質／鍵檢查。兩資料各46欄，含完整字典、原始人口分子／有效分母、固定面積、期間、月數與證據狀態；pooled人口月和以pooled_前綴，核心三欄名稱一致。

| 正式檔案 | Shape / bytes | SHA-256 |
| --- | --- | --- |
| [B1 Annual CSV](data/processed/taipei_dataset_b1_annual.csv) | 912×46；358,874 bytes | `d4ad76e82ad6f00d5b146c00c0e065d2095cd9fd36fe6bbbad5feb40705ae795` |
| [Annual schema](data/processed/taipei_dataset_b1_annual_schema.json) | 24,385 bytes | `89bb5ace9a7abf9bcedcc1ff0d6b2f91d45578f7c6cfe20a685bd6802d8fa7ca` |
| [B1 Pooled CSV](data/processed/taipei_dataset_b1_pooled.csv) | 456×46；185,548 bytes | `3b02fb7b338b59f2552972ccb98efa0d723e525826b301cdda021efa9ddd4e50` |
| [Pooled schema](data/processed/taipei_dataset_b1_pooled_schema.json) | 24,503 bytes | `63f46e1ae0cba9c19549ee5f8b9ad39084a22f5d2d738b62567b1b3f5e86f340` |

- **文件及實際執行**：[Annual獨立說明](data/processed/taipei_dataset_b1_annual_documentation.ipynb)、[Pooled獨立說明](data/processed/taipei_dataset_b1_pooled_documentation.ipynb)各讀正式CSV／schema及里主表，不重新處理raw。既有.venv／DSSI Urban Crash，主處理10 code cells、兩說明各8，共三Notebook／26 code cells／三組診斷PNG保存實際輸出；圖已檢視。最終主流程兩次乾淨kernel輸出四CSV／schema hash一致，UTF-8-SIG／LF／__MISSING__、string IDs及nullable dtype逐值精確讀回通過，未提前四捨五入計算。
- **後續交付**：已實際只讀A／C鍵驗證，Annual依village_id＋year連B1 Annual，Pooled依village_id連B1 Pooled，均many-to-one、未配對0、合併前後A／C列數各3648／1824不變，不產出正式整合表。Unit2.5／2.6沿用共同ID與固定面積，2.7整合既有A／C及本輪B1與未來B2／B3。B1是外部環境資料，2024訓練研究不能以兩年pooled冒充2024人口，也不能用2025資訊擬合2024前處理。
- **解釋、保護及停止**：設籍人口不是實住、日間、通勤、道路使用人口或交通暴露，事故地非當事人住地，地區年齡比例不代表涉事者或行人年齡。里層級關聯不能支持個人或因果推論，避免生態謬誤；未建立事故／人口、居民事故風險、B2／B3、最終整合、正式Finding或模型。除PROJECT授權更新外，其餘252個受保護既有檔案須保持原hash，最終稽核另記ignored temp；保留所有Unit1.7／2.1–2.3未提交成果、raw、crosswalk及教師規範。Git維持main／原HEAD、staged空，不改Git／LFS／.gitattributes／.gitignore或環境；core.autocrlf=true行尾風險保留，只建議學生審查LF規則。成員實際修改、DE交付確認、DA對月跳動／解釋限制驗收、PM規範審查與本人Git提交仍待完成。**具進Unit2.5的本地技術條件，完成本輪後停止等待學生審查，不自動進入Unit2.5。**

### Unit 2.5 Dataset B2 Urban Planning Processing Handoff — 2026-11-27

- **本地技術完成，人工驗收待完成**：本輪於2026-11-26開始、11-27完成；Codex協助本地處理與驗證。Primary Owner謝子詮（DE）、Collaborator／Analytical Reviewer詹明翰（DA）、Project Reviewer曾翊涵（PM）；共同作者沿用三人，尚無成員實際修改、DE交付確認、DA驗收或PM審查完成證據。D原版事故＋B1仍為核心，B2只作補充，不因覆蓋不足刪除其他資料集里；D改良版／Prediction仍暫緩。
- **來源與版本**：24份必要來源包含原都市計畫六配套、固定里界五配套、正式里主表／schema／說明、原296鍵crosswalk／說明、原raw說明、Unit1.4／1.5 ZIP與說明及三份既有驗證Notebook逐檔固定hash核對；另綁定本輪helper，合計25。A／B1／C六CSV及六schema另12 hash只讀鍵作交付檢查，不作B2特徵值來源。舊Notebook未執行、未改；[新處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb)與[helper](data/code/unit25_zoning_support.py)可直接由正式來源重建，不依賴手改temp或先前kernel。Helper SHA `a5d1a8bbc8b0473921340b01af09506902123030502a61035def77c83af7b2a4`；實際producer SHA `d3666314a709587732dc23905837d3c62014cd3cc1b142c7221037dc21d1b00e`。
- **幾何、CRS與時點**：原面15518筆＝15508 Polygon＋10 MultiPolygon；原有效15375筆不修復。143無效中105依三法面部分差≤1e-6m²採linework工作候選，38敏感採linework／structure／buffer0面候選聯集作不確定，buffer0只比較；68筆含80個非面構件另記，不算面積。原raw缺PRJ，記憶體EPSG:3826仍為B級工作假設，無新增PRJ或官方A級認證。單一固定快照：2025-01內容標示、2026-04-09資源及DBF標頭日期分開保存；共同法定生效日未知，不是2024／2025兩套觀測或事故前環境。
- **分類版本化**：原296×12五欄鍵many-to-one完整覆蓋15518筆；新296×21 crosswalk只把`25／IF／產業服務區／空字串／產服`之2筆（39016.528866528m²），以及`11／B／商業區／(供第二代展會中心使用)／商`之1筆（33594.480341061m²）改為mixed_special_use，參考聯集72611.009207589m²。其他294鍵原欄位與全部原verification_status保留；原v1不覆寫，新增原分類／新分類、理由、證據／狀態、版本、來源ID及影響面積。這是指定研究工作分類，不是法定變更；特殊混合為已知類別，C文教仍廣義分區，陽明山公園1筆保持unclassified，3筆非分區邊界不作有效分類。
- **方案B與數值規格**：11類各自union，同類重複工作參考面積共扣0.021679 km²（全圖層口徑，非市域裁切量）；5組11筆原WKB重複只稽核，不刪原紀錄。不同類正面積重疊、已分類對未知交集、38敏感範圍從所有可靠類別扣除，無優先／第一候選／比例分派；零面積接觸另記。衍生分區union／intersection／difference採0.0001m一致網格控制共邊浮點碎面，原有效面及原固定里界WKB／座標不變，原city邊界不放網格。逐里／全市面積核對容忍0.1m²，分類間衍生殘留交集另採0.01m²；這不是定位精度或真值認證，不clip比例。初期失敗診斷留ignored temp，未當成功交付；所有正式結果以通過版為準。
- **不確定來源與面積口徑**：全市union各來源km²為unclassified 47.925545／cross_class_overlap 0.000910／classified_unclassified_overlap 0.000048／geometry_sensitive 20.827694／uncovered 24.870661；來源可重疊，不直接加總。Q幾何聯集93.622541 km²，I可靠工作分類174.927542 km²；原固定city union=268.550082669304 km²，逐里原面積和=268.550083831048 km²，原跨里微量重疊不修補。真實原里intersection按12區union預裁、另5里直交抽查；不用bbox或centroid代替，不填洞／修界。每里I＋Q−A最大絕對0.010988633m²、11類和−I最大0.011514949m²、I∩Q最大0.007680964m²；全市殘差-0.017663538m²及I∩Q 0.024274692m²，均依明示容忍核對，處理失敗0里。
- **正式欄位與零／未知**：五核心住宅／商業／工業／文教／公園綠地保存m²、km²及`*_observed_share`，共同分母是Unit2.2完整原里面積，無五類正規化；11類逐類欄位與其餘六類`other_noncore_identified_*`合計分開，禁止重複欄名覆蓋`other_classified`單一類別。L=observed，U=min(1,L＋Q/A)，width=U−L；假定工作分類及敏感範圍足夠的條件範圍，不是信賴區間、法定／土地使用真值界，各上界不能同時實現，不以中點插補。五核心均456個有效observed／L／U、NA=0，但全部456里Q仍正值；已辨識零不證明該類確定不存在，失敗則保留ID／NA／原因。共同法定生效日仍NA。十品質來源比例不截斷；浮點微量超界依0.1m²/A容忍，185里有旗標，最大超額0.000112370m²。
- **品質診斷**：全市union辨識65.1378%；逐里面積加權65.1378%；里比例算術平均75.5947%、中位數76.2294%，四者分開。50／70／80／90／95／99%候選旗標=441／331／162／49／16／2里，不選正式排除門檻。12區逐里面積加權辨識：中山區 70.8532%、中正區 74.8740%、信義區 77.4481%、內湖區 88.2136%、北投區 38.9427%、南港區 93.8611%、士林區 54.1247%、大同區 73.1962%、大安區 75.5294%、文山區 68.0441%、松山區 81.8832%、萬華區 81.8133%；北投／士林之未分類、敏感、未覆蓋與可靠公園／農保／特殊類分開診斷，不由景觀猜分類。五observed及L／U／width共20項完整統計、零值／NA、區品質及5組診斷圖保存於Notebook；非正式Finding。
- **分類及Unit1.6差異**：同原資料／修復／方案B／數值政策分別計算v1與v2；另重建Unit1.6原double及額外暫扣三筆的診斷政策，不混同分類改動與暫扣解除。uncertain_union：重建Unit1.6=93.695150、v2=93.622541、差=-0.072609050 km²（數值網格=-0.000000486、解除三筆暫扣=-0.072608775、同政策純分類修訂=0.000000210）；identified_zoning：重建Unit1.6=174.854933、v2=174.927542、差=0.072609032 km²（數值網格=-0.000000128、解除三筆暫扣=0.072609371、同政策純分類修訂=-0.000000210）。修訂來源實際涉及3里（南港區三重里、士林區永倫里、士林區福安里），面積變動超0.1m²者3里，逐類全市及逐里變動完整保存，其他微量數值差異不隱匿、不強行對齊舊數字。
- **正式交付與驗證**：[B2](data/processed/taipei_dataset_b2.csv) 456×127、770,517 bytes，SHA `1af7ce133e62a1188e8755a1e4e7bc55db8b89d639f089f1c75319c8a9ee0269`；[B2 schema](data/processed/taipei_dataset_b2_schema.json)、[獨立說明](data/processed/taipei_dataset_b2_documentation.ipynb)。[v2分類支援](data/processed/urban_zoning_crosswalk_v2.csv) 296×21、139,463 bytes，SHA `3af29de364a10cd135252b9851ce6bbb74586ab47d5c5d68ade036e4a2960583`；[v2 schema](data/processed/urban_zoning_crosswalk_v2_schema.json)、[獨立說明](data/processed/urban_zoning_crosswalk_v2_documentation.ipynb)。四資料／schema完整指紋見Data Artifacts；UTF-8-SIG CSV／LF／17位有效數字、__MISSING__與原空字串分開、nullable dtype／string ID、逐欄字典及saved-file精確讀回均驗證。一份正式里層級B2，crosswalk只是處理支援；沒有year／S0–S3重複。三份新Notebook乾淨既有kernel共28 code cells、5 PNG無error；主流程兩次乾淨執行四輸出hash一致，說明獨立讀saved files且綁定最終producer／helper，不重跑GIS。
- **後續交付、保護及停止**：A／C annual各3648列、pooled各1824列；B1 annual912／pooled456，六表只讀鍵以village_id many-to-one連同一B2，未配對0、列數不變、NA／低覆蓋不刪其他資料集里，未保存整合表。Unit2.7具共同鍵與固定面積技術條件，完整最終整合仍待2.6及另行啟動。除授權PROJECT更新外260個既有受保護檔案、24來源與12交付hash保持原值；8個新增正式檔案均索引，Data Artifacts由55至59列，舊55列／歷史／既有貢獻保留。Git維持main及原HEAD、staged空，原49個未追蹤成果保留加8至57；未做Git寫入、環境安裝或修改Git／LFS設定。core.autocrlf=true及未指定eol的未來hash風險留學生審查，不自行改規則。**具進Unit2.6的本地技術條件；完成停止Unit2.5，等待學生審查，不自動進入Unit2.6。**
- **Task26人口異常之有限官方補充**（2026-11-26查閱，僅指定四個官方來源及同ID無查詢字串版本）：[內政部戶政司搬遷公告](https://www.ris.gov.tw/info-liferay/app/channel/newsDetail/25146917)於114-05-26公告臺北市中正區戶政事務所114-06-23遷至羅斯福路1段8號5樓；[市府行政中心新聞](https://www.gov.taipei/News_Content.aspx?n=F0DDAF49B89E9413&s=365BA4A6BA461177)於114-06-30刊登，內文確認區公所及戶政所已於6月23日進駐試營運。這些支持實際搬遷的時間與地址，不能單獨證明人口跳動原因。[龍福里官方介紹](https://li.taipei/News_Content.aspx?n=8CC4391B60340D9C&s=593EB98A791FB6FA)列出南門行政中心及該地址戶政所，頁面基本統計更新至115-10-01，僅輔助地點確認，不能當2025個別戶籍異動或人口存量證據；不採其頁面面積替換正式固定幾何分母。[戶政司FAQ](https://www.ris.gov.tw/documents/html/8/7/1/158_Q04.html)說明特定條件下戶籍可暫遷戶政事務所地址，僅確認此登記機制存在，不代表本次個案已發生或提供個案法律判斷。
- **人口證據界線與後續旗標**：B1原始月存量龍福5140→6215（+1075）、幸福5537→4471（−1066），合計+9；戶政所搬遷與暫遷戶政所制度提供時間相容的研究假說，尚缺實際涉及人數、統計歸屬及2025-06調整機制證據，不認定為實際人口移入移出、一般居住人口改變或行政里法定界線變更。保留兩里，Chapter3人口關聯分析視需求比較包含／排除兩里的敏感度，不自動刪除；不因此重跑Unit2.4、不改B1資料／schema／Notebook。另唯讀核對兩份B1 schema：正式缺值標記均為`__MISSING__`，原空字串另保留，不將先前回報的拼寫誤植當成實際資料契約。

### Unit 2.6 Dataset B3 Transportation Infrastructure Processing Handoff — 2026-11-27

- **範圍及責任**：D原版為主，B3只作事故分群後外部環境比較，不直接入Dataset A分群、暴露或事前預測。DE謝子詮為Primary Owner、DA詹明翰協作／分析驗收、PM曾翊涵專案審查；共同作者三人保留，本輪實際Codex協助，成員修改／交付確認／DA驗收／PM審查待完成。全部456里含糖廍及士林公館保留，不因B3缺失刪其他資料集里；provisional_match仍只是證據狀態。
- **來源綁定與空間分母**：28個固定既有來源／證據／utility加本輪helper共29項，另14項A／B1／B2／C CSV與schema只作最後鍵／必要面積檢查；所有hash從既定紀錄核對，未以重設expected掩蓋差異。OSM完整ZIP 215,526,345 bytes，非LFS指標；只解壓必要配套至ignored temp。正式里基礎456×41／345,137 bytes／SHA `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209`，10碼string village_id。原里界WKB及分母未變，非原AREA；市域union 268.550082669304 km²，逐里和268.550083831048 km²分開。全部29＋14逐檔hash見主Notebook及schema。
- **各來源CRS與時間**：OSM實際PRJ4326、行穿／路寬PRJ3826為檔案metadata A級；號誌與MRT分別依既有證據採4326工作解讀B級，非正式datum認證。長度、面積、buffer統一3826，保留原幾何與轉換證據。OSM README2025-01-01T21:21:00Z；號誌檔名20230706／資源2025-07-15、觀測日未知；行穿2024-07-12封裝／資源頁2026更新；路寬2023-12-28資源、XML2021；MRT2026-08-04。不是同時點普查、兩套年度觀測或事故前環境，不建立annual／pooled／S0–S3重複B3。
- **OSM分類及線長**：全國737,817→bbox93,215→2km相關73,507→15類機動候選40,322；major沿Unit1.7 motorway／trunk／primary及相應三link六類，secondary／tertiary仍入全部線而非major。完整28個實際fclass納排與理由嵌入schema，無未映射類別；不是臺灣官方法定道路級別。候選正規化同線4列、原WKB完全重複0列，union消除共位置重算，不合併平行車道。逐里實際裁線，從主長度扣精確共同原里界線，另存inclusive／shared；本來源共享界線長0。市域候選union 3,706.203383370213 km，major 397.055663485299 km；逐里主和3,706.203422006569 km，差0.038636 m，由原微重疊支持，不強行相等。保留橋隧／layer／方向，平面union不是完整3D中心線、道路容量、拓樸路口或VKT。
- **來源文件有限補查**：Unit1.7 ZIP內Geofabrik格式PDF紀錄其實是存取失敗回應，原檔不改。本次只有限查閱[官方通用格式PDF](https://download.geofabrik.de/osm-data-in-gis-formats-free.pdf)2026-04-02版及官方shapefile說明，記錄版本與讀取日，僅輔助欄位語義，不能認證2025匯出全部語義；不覆寫既定狹義major六類。保留© OpenStreetMap contributors／ODbL1.0與Geofabrik來源標示。
- **號誌操作型位置**：TAB／CP950原2,710列，2,699有效座標、11缺失；2,697唯一內部歸里、2界外、邊界／多配對0。精確同座標涉及11列且名異，不用距離併點、不當實體路口。5筆明示機房測試排除；原LCS14列中有效座標3列，未單憑LCS判非設施。原來源區名衝突118列、未知0；保守A要求基本有效、within／covered_by各唯一同里且同位置全部基本成員區名已知吻合，B只放寬區名規則。A有效原列2,576／位置2,568，B位置2,684（差116），排除LCS-only的A／B為2,567／2,682。主要包含LCS，三敏感度獨立保存，所有號誌特徵Partially ready；無最近里、任取第一筆或實體普查主張。
- **行穿面與計畫寬度**：六層19,643有效面、重複幾何涉及2,414列，跨層union後市域675,558.480784 m²；逐里和675,558.590625 m²，差0.109841 m²由原里重疊上界0.109841 m²解釋並加0.1m²容忍，不宣稱總差小於0.1。只觀測標線面積，不產完整設施數／長度。路寬22,676有效尺寸線，22,655長度與寬度差≤1cm；正規化geometry＋width精確去重涉及548列，去275冗餘為22,401樣本，來源ID連結保留。中點唯一歸里，3,780跨里整線另稽核；不是縱向線長加權或實測通行寬度。舊全線相交改中點政策使143里中位數變動，453里有樣本，士林平等／北投湖山／北投湖田樣本0而中位數／四分位NA。行穿與路寬均Partially ready。
- **MRT及Blocked**：390個有效唯一入口紀錄，280唯一歸里、110界外；距市界800m內界外入口15個。全部390先按300／500／800m、quad_segs16 buffer union再交原里。市域覆蓋28.002336288042／58.374045252726／92.927724367581 km²，界外入口增量0.016556125956／0.102257145615／0.431736819124 km²；逐里和／重疊另稽核，半徑遞增通過。318里無觀測入口不代表無可及性；2026入口不是站數、人次、歷史設施或實際步行路網。2026混合標線型人行道維持Blocked、未解壓重分類或填行穿；完整實體路口／號誌數、行穿數／長、縱向加權／窄寬路比例、人行道密度／面積、VKT／交通量及實際步行路網均無假0數值欄。
- **逐特徵品質與正式交付**：七候選及5敏感度的Readiness Matrix各列來源hash／單位／CRS證據／時間／分子分母／完整性／統計／用途與限制。主項道路兩項＋MRT兩項為Ready with explicit assumptions；號誌／行穿／路寬Partially ready，未有無條件Ready主項。無路寬樣本為NA；觀測0與缺失、處理失敗、未知完整性分開。3里有核心NA、空間處理失敗0里；微量面積超界93里、最大0.000112370268m²保留原值與flag，未clip、補值、winsorize、log、標準化或刪里。數值QA面積0.1m²、長度0.1m，比例以面積容忍換算；原始里微重疊不可用市域總量互斥假設抹平。
- **檔案與重現**：[處理](data/code/prepare_taipei_dataset_b3.ipynb) SHA `c10ccbd944f96710af4cbb25b7bb980bf80ef50e109ecbae8a40a863880c4f06`；[helper](data/code/unit26_transportation_support.py) SHA `dcdbeb261cec78d6eb3d967755da79607d25186671dea3988d61696db7f6c557`；[B3](data/processed/taipei_dataset_b3.csv) 456×113、717,179 bytes、SHA `36d6f42a86a54ba39552c611332c5185c89a3740e14f5e9e0268158ec8d9debe`；[schema](data/processed/taipei_dataset_b3_schema.json) 105,713 bytes、SHA `440f6020e336990071a3492eba2f42ea36229f11948a8ea14f59427c9e25b8bf`；[獨立資料說明](data/processed/taipei_dataset_b3_documentation.ipynb)。五個新增正式檔案均索引；分類／Readiness嵌入schema，沒有第二份分析B3。UTF-8-SIG CSV／LF／17有效數字、`__MISSING__`、原空字串、nullable dtype、string ID、113欄字典、分子分母及saved-file逐值讀回均驗證。最終版兩次乾淨既有kernel執行CSV／schema hash一致；主14＋說明8＝22 code cells、六組PNG均成功並實際檢視；說明只讀saved files與最終producer，不重跑GIS。來源總覽文字座標曾造成圖幅過大，僅修axes transform；修前版本／證據留ignored temp，修後CSV與修前完全一致，schema變更僅helper SHA。
- **交付及保護**：A年度／pooled、C年度／pooled、B1年度／pooled及B2七份資料，僅讀鍵與必要固定面積，many-to-one接同一B3均未配對0、列數不變。A無面積欄者核對共同base SHA，不捏造面積欄；未保存最終整合。除PROJECT外268個既有受保護檔案維持原bytes；Data Artifacts舊59列原樣加2至61，舊歷史、貢獻與Unit2.5交接完整保留。Git main／原HEAD與staged空維持，原57未追蹤成果保留加5至62；未Git寫入／LFS下載或設定修改／套件安裝，core.autocrlf=true及未指定eol的後續hash風險留學生審查。**具進Unit2.7的本地技術條件；人工驗收尚待完成，完成停止Unit2.6等待學生審查，不自動開始Unit2.7。**

### Unit 2.7 Final Analytical Dataset Integration & Validation Handoff — 2026-11-27

- **研究範圍與分工**：D原版為主，D改良版／Prediction暫緩。DE謝子詮為Primary Owner，DA詹明翰協作／分析驗收，PM曾翊涵專案審查；共同作者三人維持，本輪實際Codex協助。Chapter2只能標本地技術完成，成員實際修改、DE交付確認、DA驗收及PM審查待完成，不以作者／職務推定貢獻。
- **固定版本與實際契約**：49項既有CSV／schema／documentation／producer／helper依Unit2.6已固定紀錄核對，加本輪helper共50項精確SHA綁定；不重設expected、不重跑舊Notebook／事故歸里／GIS。九份正式CSV各自UTF-8-SIG、LF、string ID、nullable integer／boolean／Float64、`__MISSING__`且原空字串分開；B1／B3實際sentinel相同，`**MISSING**`只屬報告字形核對議題，不是不同schema契約。九份input_manifest完整記錄版本、shape、bytes、hash、schema及說明／producer、主鍵、觀察單位、時間與限制。
- **共同地理與完整骨架**：沿Unit2.2固定456里／12區／10碼CPTVID及正式原面積，不使用原AREA、不修補幾何。Final Annual `specification + village_id + year` 唯一3,648×490，每規格每年456里，S0共912列；Final Pooled `specification + village_id` 唯一1,824×490，每規格456里，S0為456列。四規格是同批資料的替代配對，不作獨立樣本；S0 pooled為主要研究候選骨架，未選正式分析樣本。
- **事故數與合併基數**：2024／2025／pooled的S0為21,920／22,292／44,212，S1為22,351／22,732／45,083，S2為21,931／22,302／44,233，S3為22,350／22,730／45,080。A／C逐鍵one-to-one，B1按相應year／pooled、B2／B3／base按共同里鍵many-to-one；兩份資料各五步合併皆列數不變、重複鍵0、左未配對0、右未用鍵0。每步保留before／after／新增欄數／共通欄核對紀錄，未inner join刪里。
- **語義與全部欄位忠實度**：共同主鍵／名稱／代碼／固定面積／事故數及候選低樣本旗標僅在明示共同語義且逐值／dtype／NA完全一致後合併；`b2_`／`b3_`前綴保留不同來源的working_crs、analysis_role及year_specific_observation。所有源欄有source_dataset／source_column／definition／unit／transformation／role與annual／pooled variant，無_x／_y或為縮欄而刪品質／分母。Annual來源原535欄、Pooled533欄均可由映射追溯；原始值未改，另加5個人口／固定快照品質註記至各490欄。
- **年度與pooled一致性**：核對64個A／C可加總計數欄、各自分子／有效分母／False／missing、傷亡nullable加總及獨立有效事故數；B1人口月存量及有效月份12＋12＝24，比例／均數保留原pooled分子分母，不直接平均年度比例。B2／B3每項快照值跨年／規格及pooled完全一致，只是重複連接。固定面積不取代S2／S3歷史面積年分母，S0／S1歷史密度NA原樣保留。
- **零、缺失與特殊行政里**：全部456里保留。糖廍里接受配對、人口原糖?里／界原糖蔀里與標準糖廍里及provisional_match維持，不因證據標記設NA或再查碼。士林公館2025四規格事故0、密度0，九事故比例／傷亡均數／正值死亡比例NA，B1／B2／B3正常保留。士林平等、北投湖山／湖田三里路寬樣本0，中位數及四分位NA，不補0、不完整案例刪里；來源不完整／未可靠辨識／不適用／Blocked／處理失敗亦各自保留。
- **B1人口品質註記**：新增`population_geographic_comparability_flag`及`population_geographic_comparability_note`，標記中正龍福／幸福兩里既有2025-06存量+1075／−1066；Annual16列、Pooled8列只是兩里各規格／期間重複。既有官方搬遷及暫遷戶籍制度只支持背景，與本次人口跳動的直接關係未證實；原值／行政里保留，不重查。Chapter3／5視需求審查包含／排除兩里敏感度，不當實住人口或交通暴露。
- **B2不確定性**：原五observed與各類已辨識面積、上下界／區間寬、I/A、Q/A、各不確定來源／品質及v2_unit25／B級CRS保留；不正規化、不取區間中點補未知。面積加權I/A 65.137772%，里等權平均75.594688%、中位76.229400%；456里皆Q>0，北投湖田I=0，工業觀測零424里。該里五觀測零不代表確定不存在各分區。Chapter5群間比較須同時呈現群組I/A與Q/A；本輪不設定B2正式排除門檻。
- **B3技術readiness與用途分開**：原12項Readiness及12項Blocked保留。道路密度／major比例為第一級優先外部比較；號誌位置／行穿面積／計畫寬度第二級有條件或補充；MRT500m／入口密度第三級2026當期補充。道路及MRT主項原Ready with explicit assumptions、號誌／行穿／路寬原Partially ready不被研究tier覆寫。A／B／LCS替代口徑與MRT300／800m敏感度保存；Blocked無假0或代用品，B3不是VKT／實體路口普查／實測路寬／步行路網。
- **浮點超界**：不重跑GIS或改上游值。B2 non_zoning_boundary_share185里，B3 MRT300／500／800m各1／36／93里超嚴格1，聯集93里；逐欄來源面積分子／固定分母核對，最大面積等價殘差約0.000112370m²，小於既有0.1m²容忍。MRT500m最大1.0000000000000229原樣保留，原roundoff旗標完整。無當前運算需要嚴格0–1，本輪不新增analysis_safe欄、不全面clip；後續如需要另以獨立名稱、來源／容忍與修正幅度記錄，不覆寫原欄。
- **Feature Registry及候選集合**：[Registry](data/processed/taipei_feature_registry.json)含494個Final欄位聯集條目，每項含來源、定義、型態、單位、時間／地理、缺失／零、readiness、建議用途、main／external資格、敏感度、防洩漏及解釋限制；annual／pooled各490欄variant與schema互核。角色數identifier13、clustering_candidate9、core_external3、priority_external2、supplementary_external10、burden_outcome9、numerator_denominator195、quality_indicator174、sensitivity39、metadata40。A1為morning_peak／evening_peak／late_night／weekend／intersection／rear_end／side_collision／pedestrian_collision各`_ratio`；A2加multi_injury_ratio，strict_intersection_ratio另為替代；A1或A2尚未定案。B1三核心、B2五observed、B3分級／敏感度及C負擔／R20集合均機器可讀；只有九A2比例具主要分群候選資格，不意味九項已被選為最終模型。
- **結構依賴及低樣本交付**：Registry記錄時段共同時間、碰撞共同欄位、九比例非總和1、multi_injury與受傷負擔、密度共同面積分母、觀測零、MRT巢狀半徑及B2共用Q；這是定義檢查，未作相關性或權重／刪欄選擇。觀測事故、有效分母／覆蓋與5／10／20／30／50候選旗標均保留；S0 pooled低於各事故門檻3／6／22／52／123里，只作完整性描述，不採正式排除／平滑政策。
- **時間隔離與研究角色**：A僅事故組成候選；B1核心外部、B2補充、B3分項外部、C分群後負擔，環境／負擔／分母／品質不自動入主要分群，禁止select_dtypes挑所有數值。未來2024特徵選擇、平滑／低樣本擬合參數、Scaler／Imputer／PCA／分群中心只用2024擬合，2025保留驗證，不用pooled擬合；同里跨年非獨立樣本。MRT2026不當2024／2025事前環境，B2／B3固定快照不當年度環境變化。本輪只示範S0各年456／pooled456骨架與顯式A1欄位存取，未選模型、刪NA或擬合。
- **正式版本與獨立說明**：[Annual](data/processed/taipei_final_analytical_annual.csv) 3,648×490、18,638,817 bytes、SHA `b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6`；[Annual schema](data/processed/taipei_final_analytical_annual_schema.json) 2,201,275 bytes、SHA `06c3979a676d6124a4fa2db8d7e0cea8129ccec1211947d15750408ee952d8ca`；[Annual說明](data/processed/taipei_final_analytical_annual_documentation.ipynb)。[Pooled](data/processed/taipei_final_analytical_pooled.csv) 1,824×490、9,436,147 bytes、SHA `ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2`；[Pooled schema](data/processed/taipei_final_analytical_pooled_schema.json) 2,201,600 bytes、SHA `471c04ca171adc5d49e2a2647460b9d3e896acb1a5088ccccb86bfe5ea95227e`；[Pooled說明](data/processed/taipei_final_analytical_pooled_documentation.ipynb)。[Registry](data/processed/taipei_feature_registry.json) 3,213,528 bytes、SHA `57c36e5572be721de86dabe992be2a0e0828893bab493c6ae104884cd062309c`、[獨立說明](data/processed/taipei_feature_registry_documentation.ipynb)。Registry不嵌自身hash避免循環，schema綁Registry SHA，三說明共同固定五輸出。
- **處理與實際執行**：[主Notebook](data/code/prepare_taipei_final_analytical_datasets.ipynb) SHA `b0083fc4b44c5193f95b09dc669fac9cf9744e1bc1364760d860872bc7a452ba`；[helper](data/code/unit27_integration_support.py) SHA `21367cd5b3bab12eab10c63cbf8e1d67b808b4fc4ba31e1ecc242daab0f7867d`。既有DSSI Urban Crash kernel、Python3.12.2，主12＋Annual說明8＋Pooled說明8＋Registry說明6＝34 code cells、1組多面板品質圖，全部乾淨kernel執行成功、無error並實際檢視。最終主流程兩次獨立kernel，兩CSV／兩schema／Registry五輸出SHA完全一致；三說明獨立讀saved files，未重做整合／GIS。新10個正式檔案與兩CSV／JSON／Notebook／helper均使用LF；原273個受保護檔案（除PROJECT）保留原bytes。
- **Chapter2完整17項交付**：Registry.chapter2_inventory及[Registry獨立說明](data/processed/taipei_feature_registry_documentation.ipynb)逐項保存Village Crosswalk、Zoning v1／v2、標準事故、固定里主表、事故配對、A annual／pooled、B1 annual／pooled、B2、B3、C annual／pooled、Final annual／pooled及Registry的用途／路徑／觀察單位／shape／版本／hash／producer／說明與品質。原資料索引61列原樣保留加5至66，舊歷史／貢獻／Unit2.6交接不改；主Notebook及helper由owner／handoff／索引連結。DA可直接讀同版本Final及Registry，取得S0／敏感度、A1/A2、原分母／低樣本、環境／負擔及固定／歷史地理，不必重跑Chapter1／2；這是本地技術交付，非DA人工驗收。
- **Git與跨機器限制**：只讀重新核對main／HEAD `13b7713043eea7791da893ecb5cd7f3723df4bb0`／staged空；原62未追蹤正式成果保留加10至72，tracked修改仍僅PROJECT，未stage／commit／push／pull／sync／改分支或Git／LFS／ignore／attributes設定。新增本輪檔均小於25MiB；累積未追蹤中標準事故48.066MiB、配對39.052MiB、Unit1.7證據ZIP42.568MiB大於25、小於50MiB，沒有未追蹤檔大於50／100MiB。OSM 215,526,345 bytes為完整本地ZIP且已有LFS／-text；git lfs ls-files可見本地OID，不代表驗證遠端LFS或其他電腦。虛擬環境及temp仍ignored，core.autocrlf=true，CSV／JSON／Notebook／helper未普遍指定eol；OSM來源標示／ODbL及其他來源原授權限制保留，沒有重新認證散布權限。
- **最小行尾建議，未實際修改**：真正repo根的.gitattributes在工作包上一層，現僅OSM LFS／-text規則。日後由學生先審查新增Unit2.7這10個LF衍生檔的精確路徑，考慮各自text eol=lf；對hash固定且可能CRLF／CP950的既有原始及上游文字檔，應保留原bytes、必要時按精確路徑採-text並另驗hash。不要以全域*.csv／*.ipynb規則或git add --renormalize全面改舊bytes。未核對的其他電腦／GitHub內容不能宣稱一致；需成員自行提交／取回同版後逐檔核對已固定SHA。
- **Chapter3交接建議與停止**：既有Chapter3只訂研究範圍，沒有正式Unit安排；本次保留原架構並建議3.1 Analytical Dataset Audit→3.2 Univariate Distribution→3.3 Feature Dependence／Correlation→3.4 Spatial Heterogeneity→3.5 Low-Count／Proportion Estimation Policy→3.6 Preprocessing／Candidate Selection→3.7 EDA Synthesis／Clustering Readiness，最終單元規格待學生另行審查。沒有開始EDA、相關／群間比較、檢定、PCA、分群或模型；沒有決定最終A1/A2／低分母／B2門檻。**Chapter2具本地技術結束條件，具進Chapter3本地技術條件；人工驗收、本人Git提交及跨機器驗證尚待完成。完成停止Unit2.7，等待學生、DE交付確認、DA驗收及PM審查，不自動開始Chapter3。**

### Chapter 2 Evidence Delivery Revision & Analysis Access Validation — 2026-11-27

- **本次範圍與實際執行**：非新研究Unit；Primary Owner曾翊涵（PM）、Data Engineering Collaborator謝子詮（DE）、Analytical Reviewer詹明翰（DA）為學生指定職務。本次實際由Codex協助完成本地文件與驗證；不推定成員已完成授權、資料交付、人工驗收或Git提交，不回溯改既有共同作者。
- **授權與原件政策**：原[data/raw/unit17_supplementary_source_evidence.zip](data/raw/unit17_supplementary_source_evidence.zip)為44,635,308 bytes、14成員、SHA `f5394c215f0db5a0124ea831d0552fe9aa26ea1c5901797a5a8fcce042f6b3bf`；逐成員讀取／CRC及原hash吻合。前次授權審查為3 Allowed、2 Conditional、9 Unclear、0 Not permitted；資料集OGDL不自動涵蓋完整網站HTML，OSM文件CC BY-SA 2.0與資料ODbL分開，GitHub文件CC BY 4.0／程式MIT與完整部署HTML範圍分開。官方依據逐項見新版manifest；不宣稱Unclear已取得許可。原件本機原路徑完整保留，公開／私人GitHub均暫不提交；私人repo不是散布授權。本次未上傳、轉交或重新封裝。
- **來源清單交付**：新增[manifest JSON](data/raw/unit17_supplementary_source_evidence_manifest.json)及[獨立說明](data/raw/unit17_supplementary_source_evidence_manifest_documentation.ipynb)，記錄14成員實際HTML／JSON／ZIP格式、來源、提供者、已知擷取時間（未知保留null及原因）、大小／hash、官方授權網址、適用範圍、署名及原件恢復／驗證方式。僅事實性紀錄與自行撰寫摘要，不含完整HTML、網站正文／程式、工具全文或原件重建payload；是來源追溯metadata，不是新上游raw資料，也不能取代ZIP。新說明沿用教師raw文件章節，明示metadata例外用途，5個code cells乾淨kernel執行並保留輸出。
- **有限散布檢查**：直接相關14檔（Unit1.7設定、證據說明、兩驗證Notebook、B3主處理／schema／說明、Final主處理／兩schema／三說明與Registry）檢查程式、文字及實際保存輸出，未發現完整未確權來源HTML或工具正文嵌入；Notebook的HTML table為本地資料／診斷表，不是保存來源網頁。此結論只限本次內容檢查，非所有資料的全面法律認證。已tracked的Unit1.3／1.4／1.5證據ZIP含網頁類成員，列為另行授權審查，不刪歷史、不改依賴、不在本次擴張查證。
- **Mode A — Analysis-ready Usage**：直接使用Final Annual、Final Pooled、兩schema及Feature Registry五項固定輸出，無須讀原證據ZIP或重新整合資料。新增[validate_taipei_analysis_ready.py](data/code/validate_taipei_analysis_ready.py)固定五項既有SHA，僅讀正式資料，依schema使用string／Int64／Float64／boolean、UTF-8-SIG及`__MISSING__`（保留原空字串），核對主鍵、骨架、Registry variants、A1/A2分子分母／覆蓋／NA／5–50低分母旗標、B1/B2/B3/C欄位與特殊里品質。程式明確輸出上游來源未驗證，不能宣稱完整重現。
- **Mode B — Full Pipeline Reproduction**：從原始資料與來源證據重現Chapter1／2，原113項完整固定依賴與既有驗證工具不變；本次獨立讀取核對113/113吻合，含47項tracked來源與未提交ZIP。Unit1.7兩驗證Notebook直接綁ZIP；B3製備／說明的B3_INPUTS及schema也綁ZIP；Final原說明的50項直接檔案檢查不遞迴認證全部113項，所以其成功不等於Mode B成功。原ZIP須合法取得後放回原路徑、通過原SHA；清單不能替代、不能跳過檢查、不能從最新網站重封裝冒充同版。原始資料／全部113項清單見既有schema及Notebook；本次診斷清單另留ignored temp。
- **隔離測試與實際結果**：在ignored `data/temp/evidence_delivery_revision/`建立`five_only`（五輸出、待測說明副本及工具）及`delivery_without_zip`（其他必要交付檔與tracked依賴副本，排除ZIP）。兩處均不存在原ZIP、無原資料路徑回退；只以junction使用既有Python環境，不建立或修改環境。兩情境Analysis-only工具均通過：Annual3648×490、Pooled1824×490、Registry聯集494；兩表各Float64 186／Int64 118／boolean101／string85欄，NA cells7592／3732；鍵唯一、S0年度各456及pooled456、A1八項／A2九項及品質可讀。
- **三份既有說明實測**：`delivery_without_zip`中Annual／Pooled／Registry完整8／8／6 code cells均成功；`five_only`中三份均於cell index2因缺`data/processed/taipei_village_base.csv`觸發原`INPUT HASH MISMATCH`而停止，保存實際失敗輸出，沒有跳過檢查。此失敗是額外直接依賴缺檔，不是數值錯誤，也不是缺ZIP本身。新工具補足五輸出的獨立使用情境，未修改原說明或helper。最初沙箱Jupyter ACL啟動失敗另留診斷；核對本次附件Task5授權後，以原環境重試並取得上述實際結果。
- **Git方案（僅建議）**：真正repo根`.gitignore`精確規則為`/econ-5166-student-kit/data/raw/unit17_supplementary_source_evidence.zip`，不採`*.zip`。原ZIP仍untracked且未staged。原72未追蹤加本次3檔為75，其中排除ZIP後74檔，加PROJECT共75項成果建議；不得沿用舊73項pending。依實際路徑及實際行尾重建attributes方案為100條：16項tracked固定依賴採`text eol=crlf`；另8項tracked固定文字、PROJECT及33項含CRLF待提交成果共42項採`-text`；41項LF待提交成果採`text eol=lf`；加既有OSM LFS規則1條。沒有將所有待提交檔假設為LF，其他二進位無新增轉換。舊99條不是本次直接加算基準。若學生日後另實作根`.gitignore`與`.gitattributes`，預期stage75成果＋2控制檔＝77；目前staged為0，未修改兩控制檔或Git設定。完整75項`$pending`、逐路徑attributes方案、大小／hash與測試紀錄留ignored temp，供學生審查，不是新增正式研究資料。
- **Git blob與本機bytes的補充核對**：47項tracked依賴本機均維持原固定SHA；HEAD中30項blob直接吻合、OSM另1項LFS pointer OID吻合（不代表遠端LFS可取回）。其餘16項為15份Notebook及114年原始事故CSV，HEAD保存LF、本機固定版本為CRLF；16項均已在記憶體驗證僅LF→CRLF即可精確還原expected hash，未改檔或hash。因而不能全面套`-text`到這16項，否則新checkout可能取得與既有依賴不同的bytes；上述逐路徑`text eol=crlf`建議保留它們既有工作區版本，其餘規則依實際bytes。此為唯讀比對及方案，不是已套用或已跨機器驗證。
- **教師及團隊待確認**：已讀AGENTS／FINDING-RULES／README及context／資料交接skills要求精確版本、來源可追溯及學生自行Git提交；未找到明文要求此完整ZIP必須上GitHub或每份Notebook僅靠repo獨立重現，不能據此推定教師已批准排除。README另列尚未完整核對的原課程交付規範，外部要求及本交付模式仍請PM向教師確認；不自行降低要求。歷史三證據包另審、受限原件取得／保存權、DE交付、DA人工驗收、PM規範審查、學生Git／跨機器與LFS驗證均待完成。具Mode A本地技術條件；整體授權／正式提交與Mode B跨機器重現尚未通過驗收。完成停止，不開始Chapter3。

### Unit 3.1 Analytical Dataset Audit Handoff — 2026-11-29

- **交付及執行**：[正式Notebook](finding/taipei_analytical_dataset_audit.ipynb)沿用stat-analysis範本Background欄位、packages、讀入前10列、使用變數摘要及actual analysis順序；[必要分析helper](finding/taipei_analytical_dataset_audit_support.py)、[24份完整診斷表JSON](finding/assets/taipei_analytical_dataset_audit/audit_tables.json)、同目錄七張PNG及[40項Completion Report](report/taipei-analytical-dataset-audit-completion.md)。JSON為本Unit描述性結果，不是新Final資料或永久排除清單。預定DA詹明翰主責、DE謝子詮協作、PM曾翊涵審查；共同作者維持三人，實際Codex協助，成員工作及人工驗收待據實記錄。
- **版本及模式**：起始main／HEAD與快取origin/main同為931377e4ee25503cc298d90557baeb622bc161c6、工作區乾淨；Chapter2 Push為學生回報，不作即時遠端認證。既有validator通過五項SHA、Annual3648×490／Pooled1824×490、nullable型態與主鍵、494欄聯集；只讀Mode A，不要求證據ZIP、不重驗113項、不重跑上游。原件授權及Mode B限制全部保留。
- **骨架與比例**：12組specification×period各456里／12區，事故總數S0為21920／22292／44212，S1為22351／22732／45083，S2為21931／22302／44233，S3為22350／22730／45080。45130候選為固定Registry的既有上游metadata核對，不是本次事故層重驗。十比例（A2九＋嚴格路口）54,720列逐列計數／coverage／NA／0–1核對，rtol1e-12、atol1e-14；四種計數pooled逐里等於年度加總，不能平均年度比例。
- **有效樣本與缺失**：S0 Pooled／2024的A1／A2全有效456里，2025為455里，公館2025零觀測與比例NA保留；十比例有效分母各自統計，並保留原始missing_count，不把缺失當False。觀測零、零分母、無路寬標註、地理不適用、B2不完整辨識及Blocked分開，不用490欄總缺失率判定分群品質。
- **候選門檻**：432組specification／period／A1-A2／三定義／0-50門檻診斷及5184列行政區明細均保存；A_count_only、A_count_valid與B_min_denominator分開，B不忽略NA。S0 Pooled事故門檻5／10／20／30／50保留453／450／434／404／333里、44203／44185／43939／43211／40367起；A1／A2最小有效分母於本合併期同結果，不代表兩特徵組等價。≥50保留73.03%里與91.30%事故，僅描述涵蓋權衡。
- **代表性與跨年**：S0 Pooled／A1最小分母≥50各區保留率中山95.24%、北投57.14%、士林58.82%等；排除組固定面積mean1.0583km²但median0.1880km²，保留組mean0.4155／median0.2119，顯示分布尾端不能由均數概括。人口密度保留／排除中位數約25689.91／31054.30，不能將少事故當低人口密度或暴露代理。S0／A1最小分母≥20跨年兩年皆符356、僅2024為18、僅2025為17、皆不符65，變動35/456；≥50為147／13／28／268。完整S0/S1、A1/A2及各定義72組四類合計均456；未建正式train/test。
- **外部與特殊里**：糖廍依既定接受政策正常納入、不再查碼或做糖廍排除敏感度；龍福／幸福人口註記保留、不推論原因。B1三核心可讀，非交通暴露；B2五observed連I/A、Q/A與條件式上下界補充使用（非信賴區間），湖田I=0不當完整分區不存在。B3道路優先、號誌／行穿／路寬有條件、MRT2026當期補充，平等／湖山／湖田三里無路寬樣本不刪A骨架。C九個burden_outcome與分母／品質／R20分開，中性死亡欄命名不改，固定／歷史及累計／平均年度密度不混用，C不入主要分群。
- **方法路線與Finding**：Route A pooled描述性分群可依pooled診斷規劃；Route B所有資料驅動規格／參數只用2024擬合，2025固定套用。兩年度已接觸，不能稱2025完全未見；不能把本次2025／pooled診斷回饋Route B選擇後仍稱未受影響驗證。只產生data validation／sample diagnostic／methodological evidence，沒有新增正式Research Finding；門檻涵蓋差異可供學生審查為候選方法觀察，非都市環境因果結論。
- **重現、保護及停止**：正式Notebook19 code cells／7個PNG；第二獨立乾淨kernel重跑並額外以獨立NumPy計算核對全部432種資格政策，24份表完整數值一致；不要求Notebook bytes相同。圖例已移至圖外並檢查實際圖。既有Chapter0–2與raw不寫入、不改expected hash／環境／Git設定。原有未完成人工驗收、教師要求、歷史證據授權與跨電腦／LFS事項仍待確認；本次成果待學生自行commit／push。Unit3.2優先檢查候選特徵單變量分布、零值與有效分母；3.4處理詳細空間、3.5審查低樣本政策，最終A1/A2／門檻／平滑／模型尚未選定。具進3.2本地技術條件，完成停止等待學生審查，不自動執行。

### Unit 3.2 Univariate Distribution Analysis Handoff — 2026-11-29

- Unit 3.1 Completion Report 的學生端審查依本次指示記錄，Notebook、helper 及診斷表三項版本與交接 SHA 吻合。起始 main／HEAD 及本機快取 origin/main 為 931377e。Unit 3.1 正式成果仍待本地提交。Chapter 2 Push 依學生回報，教師、團隊及跨機器驗收、歷史證據散布權及 Mode B 原件存取依既有待辦。
- Unit 3.2 採 Mode A。Final Annual／Pooled、兩份 schema、Feature Registry 五項輸入沿用 Data Artifacts 中的 SHA-256，由 Analysis-ready validator 核對。DA 詹明翰主責、DE 謝子詮協作、PM 曾翊涵審查為預定分工，實際由 Codex 協助。三位共同作者保留，個別貢獻與人工審查待確認。
- S0 Pooled 456 里的十比例以各自分母分析。路口及附近：比例離散最大（SD 0.1235），深夜：比例最小（SD 0.0507）。追撞事故加權較里等權高 1.90 個百分點。寬鬆減嚴格路口逐里差值的中位數為 17.80 個百分點。多人受傷零 2 里、精確一 1 里，精確一來自分母 1 的公館里。
- 36 種候選資格與 3.1 完全吻合。A2 最小有效分母 ≥50 時，保留 333 里、40,367 起事故，多人受傷 SD 由 0.0850 為 0.0667。固定及各門檻重算的 IQR 旗標分開。2024／2025 各項全部有效 456／455 里，共同有效 455 里。S0–S3 合併分布及逐里差值分開比較。
- B1 設籍人口只供外部比較，龍福／幸福保留註記。B2 工業觀測零 424 里，搭配 I/A、Q/A 及條件式範圍。B3 路寬 3 里 NA，MRT 為 2026 補充。C 原死亡與 2–30 日死亡欄分別解讀，保留有效分母、R20 政策及結構不適用。
- [正式 Notebook](finding/taipei_univariate_distribution_analysis.ipynb) 由 DSSI Urban Crash 乾淨核心執行並保留 14 圖。[分布表](finding/assets/taipei_univariate_distribution_analysis/distribution_tables.json) SHA-256 為 `c31f8dd0cd57362032ca1ca0663bdcfb697dc58152339d43c8453c91a592f225`。獨立 csv／NumPy／SciPy 程序重算主要分布、加權、門檻、年度與規格差通過。[完整 Completion Report](report/taipei-univariate-distribution-completion.md) 含 37 項交付說明。
- 原尺度、StandardScaler、RobustScaler、有界轉換、適當 B／C 變數的 log、平滑、低分母、極端值及區塊權重均為待評估方法。Route A 使用 Pooled 作描述，Route B 未來只由 2024 資料選擇設定，並揭露既有 2025 接觸。Unit 3.3 優先研究共同分母、定義套疊及 A2 與 C 的來源重疊。完成本單元後等待學生審查。

### Unit 3.3 Feature Dependence and Correlation Handoff — 2026-11-30

- Chapter 2 五項 Mode A 固定輸入與 Unit 3.1、3.2 六項交接版本皆吻合。報告層級技術審查源自學生指示。ec8b5a1 本機提交已核對，個別人工驗收與即時遠端證據另記。Unit 3.3 預定 DA 詹明翰、DE 謝子詮、PM 曾翊涵，共同作者三人。Codex 協助編寫、執行及技術驗證。
- S0 Pooled A2 36 組完整配對，最大絕對 Pearson 為 0.397（追撞／人車代理）。主樣本 A2 無 |r| 或 |ρ| ≥0.7。寬嚴路口 r=0.848、ρ=0.824，共用有效分母且嚴格定義為位置碼子集合。共有分母、互斥、可重疊及事故共現資訊分開。多人受傷與每起平均受傷 r=0.833，外部 C 解讀保留共享來源。
- A2 Pooled 最小分母 ≥50 保留 333 里與 40,367 起事故。相對門檻 0 最大 |Δr|=0.210，需合併樣本涵蓋與低分母解讀。年度共 455 里比較的平均 |Δr|=0.075，S1−S0 共 456 里平均 |Δr|=0.007。逐次省略、S2／S3 及 A1/A2 路口替代結果保留於完整表。
- A2 合併主樣本最大 VIF 1.29。原比例的路口區塊平均平方距離占 30.4%，單位變異的時段區塊占 44.4%。區塊等權為候選度量，權重不由相關直接決定。十二項方法候選分開以 Pooled、2024-only 建立，正式組合、門檻、平滑、尺度、權重、PCA 與分群規格待研究。
- [正式 Notebook](finding/taipei_feature_dependence_analysis.ipynb) 由既有乾淨核心執行並保留十張圖。獨立程式核對主要矩陣、有效 N、36 組配對、門檻里碼、差值及實際配對距離。[完整統計表](finding/assets/taipei_feature_dependence_analysis/dependence_tables.json) SHA-256 `97045714928036a165ccf3bee60e6e627dafed403c6c3be746759e5f60f41dd4`。[完成報告](report/taipei-feature-dependence-completion.md) 含 42 項說明。
- 3.4 優先驗證低樣本、極端里、各政策或規格下的行政區覆蓋及固定／歷史地理的配對變動。技術條件具備，依本次指示等待學生審查。年際資料驅動決策限 2024，保留研究者曾接觸 2025 的揭露。Mode B、歷史授權、跨機器及教師驗收待辦依原紀錄。

### Unit 3.4 Spatial Heterogeneity Diagnostics Handoff — 2026-11-30

- 學生已確認 Unit 3.1–3.3 Completion Report 層級技術審查。本機 main 與快取 origin/main 均為 `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`，3.1、3.2 在該提交，3.3 原成果仍在工作區。Git 僅唯讀，未取得即時遠端狀態。詹明翰（DA）、謝子詮（DE）、曾翊涵（PM）為預定分工及共同作者；Codex 協助執行，個別實際貢獻待據實確認。
- 五項正式分析輸出、九項前序交接及五個里界配套、基礎表與 crosswalk 逐一吻合既有 SHA-256。固定 EPSG:3826 原始幾何透過字串 CPTVID 一對一對齊 456 里／12 區，包含糖廍里。保留地理微重疊、孔洞及未認證的跨年度法定效力。S2／S3 以共同里碼在固定地理展示原歷史配對結果。
- 主 Queen 採精確 `touches`（1,221 無向邊，3 孤立里），另比較 `intersects` Queen-like、代表點公尺距離 KNN4／8。對原圖使用有效樣本誘導子圖，排除孤立里後列標準化。合併期側撞 Queen I=0.402（453 里），區間 SS 占 41.1%（456 里）。999 次排列及 9 項 BH 為探索性證據，異質分母使可交換性受限。
- 合併期 A2 最小分母 1–4 為群英、公館、平等三里。A2 ≥50 保留 333 里、40,367 起與 51.5% 固定里面積，Queen 為 7 個分量。S1−S0 路口平均絕對差 0.37 個百分點，最大 8.14 個百分點在愛國里；跨年共同有效 455 里，2025 公館里比例維持 NA。寬鬆減嚴格路口逐里中位差 17.80 個百分點。
- [正式 Notebook](finding/taipei_spatial_heterogeneity_analysis.ipynb) 保存 23 圖，由既有 DSSI Urban Crash 核心乾淨執行，地理與主要數值經獨立復核。[完成報告](report/taipei-spatial-heterogeneity-completion.md) 保存版本與 29 項本地驗收。外部 B／C 用於描述與外部比較，座標和空間滯後保留作診斷。設籍人口與個人交通暴露定義有別，傷亡、R20、分區及道路資料限制沿用既有契約。
- Unit 3.5 交接有效零與零分母差別、原比例與平滑候選、門檻代表性及穩健性。A1 作主候選、A2 作補充，非空間限制 K-means 為後續候選。Route B 僅用 2024 的方法診斷，2025 與 Pooled 供描述與時間外比較。固定地理缺 2024 事前快照認證。Mode B 原件、來源授權、跨機器與學生驗收待辦沿用既有紀錄。具備 Unit 3.5 本地技術條件，等待學生審查後另行開始。

### Unit 3.5 Low-Count and Proportion Estimation Handoff — 2026-11-30

- 教師規範依既有課程工作包。Unit 3.1–3.4 完成報告層級技術審查；3.3／3.4 未進入本機 HEAD `ec8b5a18b1119b9b34ff98979d77a2d4e3326e2d`，快取 origin/main 同版本，Git 僅唯讀。預定 DA 詹明翰、DE 謝子詮、PM 曾翊涵，三人為共同作者。Codex 協助編寫與技術驗證，人工驗收待學生。
- 五項 Chapter 2 輸出、十四項前序交接、七項地理輸入皆吻合固定 SHA-256。各特徵重新核對 x、n、缺失及 Wilson 區間。合併期路口中位 Wilson 寬 20.31 個百分點。A2 門檻 50 保留 333 里及 51.53% 固定面積。
- 固定 Laplace、Jeffreys、全市先驗 m=0/5/10/20/50/100，另比較區塊相容與獨立 Beta-Binomial EB。50 項完整資料 EB 的狀態為 {'ok': 50}。區塊相容在主樣本無邏輯違規；獨立先驗與 0.5 中心候選按逐里違規或不穩定證據個別保留。
- 兩路線分別使用每特徵 30 次 hypergeometric 計數拆分，所有資料驅動先驗於當輪訓練計數擬合。區塊相容候選的等權 Brier 改善特徵數為 A 10/10、B 10/10。三種模擬情境展示可變的偏差與變異取捨。
- 合併期區塊相容側撞 Queen I=0.415，行政區間 SS 占 42.67%。前序候選 Finding 由共同樣本與門檻表檢視，維持候選。Route B 固定 2024 先驗應用於 2025，公館里零分母仍 NA，保留曾接觸 2025 的限制。
- [正式 Notebook](finding/taipei_low_count_proportion_estimation.ipynb)、[候選比例](finding/assets/taipei_low_count_proportion_estimation/candidate_proportion_estimates.csv.gz)、[參數](finding/assets/taipei_low_count_proportion_estimation/candidate_prior_parameters.json) 與[完成報告](report/taipei-low-count-proportion-completion.md) 可供 3.6 唯讀交接。正式 A1／A2、低分母門檻、估計方法及分群規格待審；固定地理跨年效力、Mode B、授權、跨機器及人工驗收限制依既有紀錄。

### Unit 3.6 Preprocessing and Candidate Selection Handoff — 2026-11-30

- 3.1–3.5 Completion Report 層級技術審查依學生說明。3.3–3.5 已核對本機提交 `c0c20e7aba095b3bdea2de98975541a390d242e1`，快取 origin/main 同版，Git 僅唯讀，遠端現況待查。預定 DA 詹明翰、DE 謝子詮、PM 曾翊涵，三位共同作者；Codex 協助編寫、執行、核驗，學生個別作業待記。
- Chapter 2 五檔、Unit 3.1–3.5 二十檔及七地理檔吻合固定 SHA-256。3.5 的 273,600 列與原分子、分母及先驗逐列核對。使用 A1、A2 與兩種嚴格路口替代，各以原始有效分母及 T0／5／10 完整資格，保留 456 里狀態。m=10/20/10/5 為先前研究者候選配置，選定來源未足以證明獨立驗證最佳。
- 各路線十核心加八限量敏感度。先核對原始資格、候選比例與固定特徵順序，再擬合訓練 Standard（ddof=0）或 Robust（中位數、IQR），以 sqrt(w) 轉換。A1 區塊各 1/3、A2 各 1/4。A 合併期 M03／M04 距離 Spearman 0.913，5 近鄰平均重疊 72.19%；B 2024 分別 0.910、71.05%。
- PCA 各路線 M03 需 6／7 成分方達 80%／90%，為診斷。門檻固定及重擬、S1–S3 固定及替代規格重擬各自記錄。凍結 [2024 契約](finding/assets/taipei_preprocessing_candidate_selection/route_b_2024_frozen_pipeline.json) 後才讀 2025 候選比例；M03 2024／2025 及共同有效為 456／455／455，公館里仍缺失。
- [正式 Notebook](finding/taipei_preprocessing_candidate_selection.ipynb) · [候選索引](finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json) · [固定參數](finding/assets/taipei_preprocessing_candidate_selection/candidate_preprocessing_parameters.json) · [完成報告](report/taipei-preprocessing-candidate-completion.md)。M03、M04 續作主優先候選，M01、M02 為原比例基準。正式比例、分母、尺度、權重、A1／A2、路口及分群仍待審查。Unit 3.7 綜合樣本、地理及解釋性，保留 Unit 3.4 候選 Finding。待學生審查與人工驗收。

### Unit 3.7 EDA Synthesis and Clustering Readiness Handoff — 2026-11-30

- Unit 3.1–3.6 Completion Report 層級已審查（學生說明）。本機 main 與快取 origin/main 為 `c0c20e7aba095b3bdea2de98975541a390d242e1`，含 3.3–3.5。3.6 原交付留工作區；本次 Git 唯讀。DA 詹明翰、DE 謝子詮、PM 曾翊涵為預定分工；三人共同作者；Codex 協助統整、執行及驗證，人工貢獻與驗收待確認。
- 五正式檔、二十九前序檔及七地理檔吻合。Unit 3.1 固定 456 里、S0 Pooled 44,212 起；3.2 路口比例變異高、極低分母區間寬；3.3 A2 最大絕對 Pearson 0.397、最大 VIF 1.287；3.4 區內異質性與側撞 Moran I；3.5 相容平滑 Brier 證據與變異保留；3.6 80 矩陣、45 參數及 18 套 2025 固定轉換。
- RQ1 [候選 Finding](finding/taipei_village_spatial_heterogeneity_finding.ipynb) 等待審查，側撞 Queen I=0.401904（n=453）；合併期側撞區內變異 58.88%。例外為 T50 的六個變異格與 2024 的一格 Moran 排序。RQ2 待分群，RQ3 待外部比較，RQ4 待跨年指派；事故負擔是 D 原版延伸，保留原 RQ5/6 定義。
- A1、區塊相容、T0、StandardScaler 為主候選；M03 特徵等權及 M04 區塊等權並列。M01/02 原比例；EB、A2、strict、T5/T10 與 S1 為必要敏感度；S2/S3 及 Robust、固定 m 限量，PCA 保留診斷。區塊強度為研究者候選。
- [Chapter 4 計畫](finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.md)／[JSON](finding/assets/taipei_eda_synthesis_and_clustering_readiness/clustering_analysis_protocol.json) 規劃兩路線各 M03/M04 搜尋 K=2–8，K-means 為主，Ward 同年度替代，品質、穩定、規模、解釋及敏感度並列。Route A S0 合併期描述。Route B 2024-only 先保存凍結先驗、Scaler、權重及真正模型選擇紀錄，再固定指派 2025 觀測；2025 未完全盲測。B／C 限群組確認後的外部對照。
- [綜整 Notebook](finding/taipei_eda_synthesis_and_clustering_readiness.ipynb)、[驗證狀態](finding/assets/taipei_eda_synthesis_and_clustering_readiness/readiness_validation.json)、[交付清單](finding/assets/taipei_eda_synthesis_and_clustering_readiness/chapter3_delivery_inventory.json)及[完成報告](report/taipei-eda-synthesis-and-clustering-readiness-completion.md)。Chapter 3 技術完成，人工驗收待確認；Chapter 4 technical_ready=true，protocol_approved=false，chapter4_execution_authorized=false。Mode B 完整上游重現、原證據授權、跨機器與即時遠端依既有限制，等待學生最終審查及另行授權。

### Unit 4.1 Clustering Model Design and Baseline Handoff — 2026-11-30（交接當時狀態）

- 本次學生接受 Chapter 3 最終技術審查、正式核准採用 [Finding 01 原始依據](finding/taipei_village_spatial_heterogeneity_finding.ipynb)、核准 Chapter 4 計畫及方法補強、授權 4.1。原 Finding Notebook 保留歷史送審標記與固定數字，[採用狀態](finding/assets/taipei_clustering_model_design_baseline/finding_status_register.json) 以新核准記錄為準。見[學生授權](finding/assets/taipei_clustering_model_design_baseline/chapter4_student_approval.json)與[核准附錄](finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.md)。
- 三項補強：單次 n_init=1 與 50 次起點的穩定性分開；小群另報大小、占比、低分母、子樣本穩定性並保留；允許研究最後支持連續異質性或無穩定離散群。4.2–4.7 執行尚未授權。
- Mode A 五項正式及 37 項 Chapter 3 成果吻合；原 Protocol 1.0 保存，版本化授權閘門在擬合前通過並拒絕三反例。Route B 先用獨立 2024，A 後用 Pooled，八組固定 456×8 的 S0/T0/A1。固定 K-means++、n_init=50、max_iter=300、tol=1e−4、Lloyd、里等權，seed A 37401／B 37402；K=1 數學，K=2 基準。
- 八個模型有效 K=2，群中心近似固定點，指派、Inertia、WSS/BSS、比例反轉換和同設定獨立重擬均通過。M03／M04 的觀測成員 ARI 為 A 0.020、B 0.030。保留分母、Wilson、中心距離與小群診斷；這是基準方法差異，最終 K 與 Pipeline 仍待研究。
- DA 詹明翰、DE 謝子詮、PM 曾翊涵為預定分工及共同作者；Codex 協助執行與驗證。main／快取 origin/main 為 `f2b78de78901aae8de8e37f413f0e34941ca179a`，含 Chapter 3，4.1 待提交。即時遠端、全部成員、PM、教師、跨機器及 Mode B 重現待確認或沿用既有限制。
- [Notebook](finding/taipei_clustering_model_design_baseline.ipynb)、[模型 Registry](finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json)、[完成報告](report/taipei-clustering-model-design-baseline-completion.md)及[Unit 4.2 交接](finding/assets/taipei_clustering_model_design_baseline/unit42_handoff.json)。4.2 已具本地技術條件，等待學生審查與另行授權。

### Unit 4.2 K Selection and Cluster Validation — 2026-11-30（交接當時狀態）

- 學生接受 4.1 技術報告並授權 4.2。[授權](finding/assets/taipei_k_selection_cluster_validation/unit42_student_approval.json)與[附錄 1.0-4.2](finding/assets/taipei_k_selection_cluster_validation/clustering_analysis_protocol_approved_v1_0_4_2.json)綁定原 1.0／4.1；新版閘門與三項拒絕測試通過。核對 Chapter 2 五個輸出、Chapter 3 29＋8 個成果、7 個地理輸入、16 個 4.1 固定交接。Research Finding 01 維持核准採用及原 Notebook。
- S0／T0／A1 八矩陣各 456×8；原 K=1 保留、K=2 八組重用、M03/M04 K=3–8 共 24 組新增。K-means++、n_init=50、max_iter=300、tol 0.0001、Lloyd、一執行緒、里等權，A seed 37401／B 37402。32 組獨立驗證與 24 組同設定重擬通過。兩條原生 M04 在 K=2 同獲最高 Silhouette（B 0.193、A 0.199）、最高 CH 及最低 DB。兩條 M03 的 CH 偏向 K=2、DB 偏向 K=8，Silhouette 最優為 B K=6／A K=2；弦距提示 B-M03 K=4，其餘 K=3。M03 邊際改善漸降。
- 同 K M03/M04 的 ARI 在 B 為 0.030–0.293、A 為 0.020–0.327。兩路線 7 個 K 在各自共同空間均由該空間的 Pipeline 獲優勢。未加權空間中 M04 K=2 的位置區塊占 BSS 約 75%。主要模型唯一 <20 里的群為 A-M04 K=8 的 10 里群，4 里負 Silhouette、無分母 <10。低分母診斷及原標籤保留。指標差異與低至有限的分離度容許連續異質性。
- 先固定 [Route B 的 2024 決策](finding/assets/taipei_k_selection_cluster_validation/route_b_2024_k_selection_record.json)（SHA-256 `b60c0e4b26c042b56ffdc6f388ef488e34769c63f5cf6a2b0df631dbcee1d016`），再擬合 Route A。短名單 B-M03 2／6／8、B-M04 2／3、A-M03 2／3／8、A-M04 2／3。最終 K、Pipeline 待定。年度 2025 僅版本與結構查核。
- [Notebook](finding/taipei_k_selection_cluster_validation.ipynb)、[完整指標](finding/assets/taipei_k_selection_cluster_validation/k_selection_metrics.json)、[完成報告](report/taipei-k-selection-cluster-validation-completion.md)及[4.3 交接](finding/assets/taipei_k_selection_cluster_validation/unit43_handoff.json)。初始化／重抽樣及 Ward 為後續計畫。4.3 技術就緒，待學生審查、另行授權。Mode B 與跨機器重現未在本次驗證。Git main／快取 origin/main 皆 `f2b78de78901aae8de8e37f413f0e34941ca179a`，無暫存檔，4.1／4.2 成果待提交。

### Unit 4.3 Cluster Stability and Algorithm Comparison — 2026-11-30（交接當時狀態）

- 學生接受 4.2 技術報告並授權 4.3。[授權](finding/assets/taipei_cluster_stability_algorithm_comparison/unit43_student_approval.json)及[附錄 1.0-4.3](finding/assets/taipei_cluster_stability_algorithm_comparison/clustering_analysis_protocol_approved_v1_0_4_3.json)綁定原 1.0、4.1、4.2。固定 81 項輸入指紋、十組來自 4.2 的模型和新閘門均通過。Finding 01 原樣保留。
- B-M03 K=2/6/8、B-M04 K=2/3、A-M03 K=2/3/8、A-M04 K=2/3。每路線配對 50 個 seed，n_init=1／50 各 500。每路線 50 次等機率不放回抽 365/456 里，全部候選共用名單。固定前處理 K-means 500、完整重擬 200（四個 K=2，保留 m 與權重，子樣本重算 p0/Scaler）、Ward 完整 10、子樣本 500，全部有效。98 組事前指定重擬通過。兩個 B-M03 K=2 單起點解的 fitted 中心與最終成員平均有微差，原指派及 Inertia 核對通過。
- M04 K=2 固定子樣本 ARI 中位數 B 0.978、A 0.935，Ward 自身僅 0.378、0.385；未加權空間位置區塊約占 BSS 75.4%、73.8%，重擬亦相近。B-M03 K=2 多起點 ARI 中位數 0.974、固定子樣本 0.487。A-M03 K=2 固定中位數 0.909、P5 0.144；A-M03 K=3 固定 P5 0.803。M03 高 K 最弱群 Jaccard 中位數偏低；完整低分母、逐里穩定性及十組共分群診斷保留。自然離散群組仍待確認。
- [B 的 2024-only 固定成果](finding/assets/taipei_cluster_stability_algorithm_comparison/route_b_2024_stability_record.json) 在 A 之前固定。檔案 SHA-256 `a6e1d1667e0c00092b3ea85462bfc342ea8df9cf42fa1dfd0244faffc96a0bea`，canonical `5d4518c961902675a7e94300699cf823e26b7928fa5ba07778799d4723687a64`。B 優先解讀 M04 K=2，M03 K=2 作組成廣度對照。A 建議並看 M04 K=2、M03 K=2，另保留 A-M03 K=3 對照。高 K 作壓力測試，最終 K／Pipeline 待定。
- [Notebook](finding/taipei_cluster_stability_algorithm_comparison.ipynb)、[統計摘要](finding/assets/taipei_cluster_stability_algorithm_comparison/stability_summary_tables.json)、[報告](report/taipei-cluster-stability-algorithm-comparison-completion.md)、[Unit 4.4 交接](finding/assets/taipei_cluster_stability_algorithm_comparison/unit44_handoff.json)。4.4 技術就緒，等待人工審查與另行授權。未在本次驗證完整 Mode B 或跨機器重現。main 與本機快取 origin/main 均為 `9f8f8c902151f38da7e4339b92883a395bb7cc61`，暫存區為空。

### Unit 4.4 Cluster Profiling and Interpretation — 2026-11-30（交接當時狀態）

- 學生接受 4.3 技術報告，明確「好，改採方案C」，授權版本化架構及 4.4。[研究修訂 2.0](finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md)與[授權](finding/assets/taipei_cluster_profiling_interpretation/unit44_student_approval.json)已登錄。全組及教授對改版／新題目的確認待完成。原題目、RQ5/6、原模型及原歷史計畫保留。
- Track A 為 Chapter 4 描述性分型及 Chapter 5 外部比較；Track B 為 Chapter 6 直接關聯，RQ7 暫定；Chapter 7 跨軌整合，8 暫緩，9 交付。Route A/B 維持合併期／2024 擬合後凍結指派 2025 的定義。正式分群於 4.7 凍結，Track B 不回饋選模。
- 十組 4,560 里×模型列與 39 群基本輪廓、七組深入解讀及地圖完成。A-M03 K=3 為 161／132／163 里，側撞／追撞／週末與人車代理呈不同組合，共同未加權 BSS 約碰撞61%、時間30%、位置9%。M04 K=2 的路口原差 B20.50／A18.91百分點，位置 BSS 約75.3%／74.9%；其他七欄多重疊。暫稱及 Finding 02 草案均待審查，最終 K／Pipeline 待定。
- 456 里、12 區、EPSG:3826 一對一連接，固定面積268.550083831km²，Queen1,221邊。七候選每區皆含全部群組。A-M03 K=3 相鄰同群47.7%，規模參考33.5%。完整輪廓及可靠性核對通過，含182,500筆既有抽樣。高 K 歷史未映射 B-M03 K6=58／K8=104，A-M03 K8=71；保留原逐列資料與實際可比較分母。
- [B 2024-only 解讀](finding/assets/taipei_cluster_profiling_interpretation/route_b_2024_interpretation_record.json)先於 A 固定。bytes SHA-256 `c0c01dfd2fd34bd2c4f938a7e7d095c717ad8c35da2834046e265cab580fc6cc`，canonical `53417ee8a998aea965c330f54f2151ce9d86a6ee4d58d43d5a852b6d4e5a47b0`。[Notebook](finding/taipei_cluster_profiling_interpretation.ipynb)、[報告](report/taipei-cluster-profiling-interpretation-completion.md)、[4.5 交接](finding/assets/taipei_cluster_profiling_interpretation/unit45_handoff.json)。4.5 技術就緒，待人工審查及另行授權。
- [Track B 契約](finding/assets/taipei_cluster_profiling_interpretation/track_b_research_plan.json)僅規劃。6.1–6.5 為設計、探索、事故組成模型、負擔模型、空間年度穩健性；7.1／7.2 為跨軌整合及整合發現。核心五項人口／道路欄位、B2及其他B3補充，等里與有效事故分母加權目標分開。正式假說、模型及多重比較待6.1；候選假說屬接觸資料後。Chapter5–7尚未實際分析。
- Git main／快取 origin/main `3052a3fa8248b0b6eafb90469dc3efd4207f19c7`，4.3 已在該提交。4.4 待學生審閱提交，暫存區空。Codex 協助編寫與驗證；人工貢獻、PM與教師驗收待登錄。Mode B、原來源授權及跨機器等既有限制保留。

### Unit 4.5 Preprocessing and Spatial Specification Sensitivity — 2026-11-30（交接當時狀態）

- 學生接受4.4技術報告，維持方案C／研究架構2.0，本次明確授權4.5及限定控制矩陣、2024 S1、移除位置診斷。Track A/B與Route A/B定義、原標題、新標題提案、教授及全組核准待確認等設定均保持。
- [Notebook](finding/taipei_preprocessing_spatial_sensitivity.ipynb)、[完整報告](report/taipei-preprocessing-spatial-sensitivity-completion.md)、[實驗Registry](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_registry.json)：事先固定81組、57個矩陣（12限定衍生），65新增模型、9個Unit4.2模型重用、7組同期間固定中心指派。含初次匯出失敗後43次同設定A恢復及3次獨立重擬，實際111次K-means呼叫，未擴張搜尋或改K。
- Route B只以2024資料及S1估計參數，判讀canonical `dbc84fe83afadb08190ca298170bfa553964835a701e29a1764ccfe2345afc4d`，在Route A擬合前封存。未用Pooled或2025改寫B；未執行2025指派，不稱未接觸的盲測。
- Pooled M03 K3在S1完整重擬ARI=0.860875、EB=0.782609、A2=0.852723；三組時間／碰撞雙特徵方向在20/23規格保留，原尺度M10及改區塊權重有反證。Pooled／2024 M04 K2的S1完整重擬ARI=0.973737／0.973775，strict=0.348883／0.265833，leave-location-out=0.025671／0.005544；路口導向訊號與逐里成員穩健性分開。
- T5/T10均重新擬合群中心；沿用的門檻refit矩陣只重擬Scaler、保留T0先驗，不能稱完整先驗重估。S1區分固定指派、固定前處理重擬、S1先驗／尺度完整重擬；A補充S2/S3，B缺年度凍結歷史矩陣列未執行。七維M04權重為Temporal 7/8、Collision 7/6，為診斷候選。
- [歷史fixed補充](finding/assets/taipei_preprocessing_spatial_sensitivity/unit43_historical_alignment_addendum.json)核對233列。另有[Ward範圍限制](finding/assets/taipei_preprocessing_spatial_sensitivity/unit43_ward_alignment_scope_notice.json)：全部家族2,853列未映射，A-M03-K3／B-M04-K3的Ward_sub分別697／348列。停止使用其受影響的Ward子樣本輪廓／Jaccard摘要作新穩健性解讀，等待學生審查；七主要候選fixed K-means及本次81比較均0未映射，原檔未改。
- [Finding02補充](finding/assets/taipei_preprocessing_spatial_sensitivity/research_finding_02_evidence_addendum.json)建議Supported with qualification，成員method-dependent；仍待學生核准，Finding01及4.4草案未改。M03輪廓僅列額外候選素材，不強制新增Finding。
- 獨立核對81組公式、57矩陣與Scaler參數、地理及分母，3組事先指定重擬通過；乾淨DSSI Urban Crash kernel的9 code cells、17內嵌圖、0錯誤。保護561既有檔案（PROJECT另授權更新）。[4.6交接](finding/assets/taipei_preprocessing_spatial_sensitivity/unit46_handoff.json)本地條件具備，歷史Ward限制須審查，4.6執行授權False。
- main／快取origin/main仍為`3052a3fa8248b0b6eafb90469dc3efd4207f19c7`，暫存區空；4.4／4.5待學生自行提交，未核對即時遠端。人工貢獻、PM及教師審查待據實登錄，完整Mode B與跨機器重現未驗證；來源授權、固定ZIP依賴、資料與研究限制保留。

### Unit 4.6 Cross-year Temporal Stability — 2026-11-30（交接當時狀態）

- 學生接受4.5附限制技術結果、歷史更正與停用受影響Ward子樣本摘要，方案C維持，授權三個2024固定模型指派2025；[授權](finding/assets/taipei_cross_year_temporal_stability/unit46_student_approval.json)及Protocol 1.0-4.6只含4.6，五個負向測試拒絕缺授權、指紋不符、4.7、Chapter5及6。
- [2024-only決策](finding/assets/taipei_cross_year_temporal_stability/route_b_2024_frozen_model_decision.json)先於2025研究分析固定M04 K2優先、M04 K3／M03 K2必要比較；canonical `cfe24b4399e4679af22edc52d71db70196a326acd4a47921fc40aa4c86074328`，bytes `487c25a2ef14a039666fde8e57b23965c3fe3275bcc95db181935f9d6c84ada6`。沿用2024先驗、Scaler、權重、中心與原標籤；事後未依2025改選，不稱完全未見的盲測。
- [Notebook](finding/taipei_cross_year_temporal_stability.ipynb)、[完成報告](report/taipei-cross-year-temporal-stability-completion.md)：S0 2024有效456里、2025有效455里、共同455里；三模型1368里×模型骨架，1365有效2025指派、3個公館里NA。糖廍里正常保留。只使用DatasetA及允許背景，B/C無外部比較。
- M04 K2年度ARI=0.200337、NMI=0.139554、直接原標籤一致率72.53%，125里轉組；矩陣[[122,63],[62,208]]，原群0／1保留率65.95%／77.04%。M04 K3為ARI0.140885／58.02%、191里轉組；M03 K2為0.071038／63.52%、166里轉組。年度成員敏感，未Hungarian重新對齊或fit。
- M04 K2動態路口比例原群0／1在2024共同樣本49.16%／69.39%、2025為48.52%／70.27%；固定2024成員後2025為53.79%／66.74%，差由20.23縮至12.95pp。位置未加權BSS占比2025約81.75%；動態輪廓持續不等於成員高度穩定，不是個人風險或因果。
- T0／T5／T10共同455／445／422；M04 K2一致率72.53%／72.13%／73.22%，僅限制樣本，未重擬。S1只做M04 K2，兩年使用原2024 S0模型；四種年度×規格共同455里，年度ARI0.200503／一致率72.53%，S0/S1各年各3里不同。無S2/S3年度分析、GIS重做或2025參數估計。
- [Finding02年度補充](finding/assets/taipei_cross_year_temporal_stability/research_finding_02_temporal_addendum.json)：路口導向輪廓Supported with qualification、成員Temporally sensitive，仍待學生核准。RouteA Pooled M03 K3缺同模型跨年證據，不借不同RouteB Pipeline／K驗證；正式K／Pipeline與暫稱留待4.7。
- 237前序固定來源、五項Chapter2驗證通過，官方凍結矩陣精確hash與獨立重算容忍核對；三模型與S1、50群輪廓、450歷史原標籤ARI/NMI及8人工案例獨立驗證。乾淨DSSI Urban Crash 8 code cells、19內嵌圖、0 error、0 fit。620舊檔案未變（PROJECT另授權更新），Ward限制及Mode A／B與固定ZIP依賴保留。
- [4.7交接](finding/assets/taipei_cross_year_temporal_stability/unit47_handoff.json)本地技術就緒，execution_authorized=False；Chapter5–7與TrackB實際分析未做。DA／DE／PM為預定分工，Codex協助本地編寫、指派、摘要及核驗；個別人工貢獻、Unit4.6審查、教授與全組核准待確認。main／快取origin/main仍`0bf430a23c8275a091fe1660a8d941bf660045af`，起始乾淨、暫存區空，4.6待學生自行提交，未查即時遠端。

### Unit 4.7 Final Cluster Selection and Delivery — 2026-11-30（交接當時狀態）

- 學生接受4.6技術結果及有限年度成員穩健性、維持歷史Ward限制與方案C，授權4.7證據整合及待核准交付；非最終人工核准。[Notebook](finding/taipei_final_cluster_selection_delivery.ipynb)、[完整報告](report/taipei-final-cluster-selection-delivery-completion.md)、[Final Review](finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_review.md)。
- [決策建議](finding/assets/taipei_final_cluster_selection_delivery/final_cluster_selection_decision.json)：A-M03-K3為主要描述性建議，161／132／163里；A-M04-K2為路口對照177／279里。原K／中心／標籤／平滑／Scaler／權重未改；定位Period-specific Descriptive Accident Typology，不證明自然群或永久型態。原題目及新版題目提案、教授／全組待確認皆保持。
- 主模型Silhouette0.124116、fixed抽樣ARI0.890092（P5 0.802778），20/23指定規格保留三組雙方向；Raw0.902524／EB0.782609／S1full0.860875等與weight0.218116／M100.116441／Ward full0.320911等反證並列。RouteA同Pipeline/K年度欄not_evaluated_same_pipeline_and_k，未借B填補。
- 維持B-M04-K2原2024-only優先及M04K3／M03K2必要比較，原決策bytes／canonical未改。共同455里年度ARI0.200337／0.140885／0.071038；M04K2原標籤一致72.53%、125里轉組；動態路口高低維持，固定2024成員差20.23→12.95pp。T10／S1未明顯消除成員敏感性。
- [五模型Registry](finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json)、完整456里Pooled與1368列年度標籤交付，公館里2025三個NA保持，糖廍正常納入。主要暫稱依原群0／1／2為側撞偏高深夜偏低、追撞偏高路口偏低、追撞偏低週末偏高；不含環境或風險命名，所有名稱待核准。可靠性旗標與56項A來源品質保留，不作機率或永久刪里。
- Finding01原核准成果保持；[Finding02修訂候選](finding/assets/taipei_final_cluster_selection_delivery/research_finding_02_final_candidate.json)為有條件路口輪廓及年度成員敏感性；[Finding03候選](finding/assets/taipei_final_cluster_selection_delivery/research_finding_03_candidate.json)為有條件多面向描述。02／03均pending_student_approval，未正式採用。
- [Chapter5契約](finding/assets/taipei_final_cluster_selection_delivery/chapter5_external_comparison_contract.json)依正式Registry核對B1三核心／B3兩道路優先、B2及其他B3補充、C傷亡負擔及不同死亡口徑分開；只讀metadata，不用B/C數值選模或外部比較。等里目標、NA／涵蓋、空間相依、多重比較及方法待5.1；TrackB仍待6.1，不可外部結果回改模型。
- 312項必要固定來源及五項Chapter2驗證通過，另有680舊檔保護（PROJECT授權更新除外）。獨立核對五模型、12群輪廓／原始分子分母／加權／中心／標籤、1510歷史原標籤ARI/NMI、年度／地理／契約；乾淨kernel8程式格、11內嵌圖、0錯誤、0fit。受影響Ward_sub對齊摘要持續停用，完整樣本Ward依獨立原標籤驗證保留；固定ZIP與來源授權及ModeA/B限制保持。
- [最終人工核准狀態](finding/assets/taipei_final_cluster_selection_delivery/chapter4_final_approval_status.json)、[九項待學生決策](finding/assets/taipei_final_cluster_selection_delivery/student_final_review_decisions.json)及[Chapter5交接](finding/assets/taipei_final_cluster_selection_delivery/chapter5_handoff.json)：本地技術完成，但模型／名稱／Finding及契約人工待確認，Chapter5執行授權False。停止Chapter4 Final Review，未開始5.1／Chapter6–7。DA／DE／PM為預定責任；Codex協助，人工貢獻／教授及全組審查待紀錄。main／快取origin/main仍0bf430a23c8275a091fe1660a8d941bf660045af，4.6原60成果與4.7待學生自行提交，暫存區空、無Git寫入，即時遠端未核對。

### Unit 5.1 External Comparison Design and Cluster Explainability — 2026-11-30

- 學生本次明示核准Chapter4九項最終決策：接受技術與全部限制、採用A-M03-K3主／A-M04-K2路口對照、保留B-M04-K2原2024優先、採用正式名稱、附限制Finding02／03、核准Chapter5框架並授權5.1。[新核准附錄](finding/assets/taipei_external_comparison_design_explainability/chapter4_final_student_approval.json)以新版本生效；原4.7 pending資產及全部歷史不改。
- Finding01維持原核准；[Finding01–03 Registry](finding/assets/taipei_external_comparison_design_explainability/approved_finding_registry.json)與新Notebook的02／03正式章節及證據wrapper銜接。教師規則未要求每個Finding各一本Notebook，故重用原已執行證據、不重算舊結果。教授／全組確認及5.1人工驗收仍待紀錄。
- 回應學生轉述老師「無法理解為何如此分群以及群間有何不同」：本次完成A形成原因、B內部事故輪廓；C外部差異只規劃。此回饋不當成教師研究核准或驗收證據。[Notebook](finding/taipei_external_comparison_design_explainability.ipynb)、[完整報告](report/taipei-external-comparison-design-explainability-completion.md)、[三說明卡](finding/assets/taipei_external_comparison_design_explainability/07-explainable-cluster-cards.png)。
- 固定八維中心完整重現456里原標籤。追撞、側撞、人車代理的BSS貢獻24.55%／22.56%／13.84%；時間／位置／碰撞30.03%／9.01%／60.96%。群0–1以側撞／追撞／路口、0–2以側撞／週末／深夜、1–2以追撞／人車代理／路口區分；不是因果重要性。M04另列native與共同空間，位置導向不作完整多面向分類替代。
- 逐里保留3中心距離、raw／smooth／standard／model8欄、正負距離差貢獻及可靠性。典型文北／慈祐／朝陽，高明確寶湖／慈祐／朝陽，邊界中央／華聲／三玉；九選取位置／七不同里，不以B/C選例。三邊界既有一致程度0.525／0.625／0.459，不作歸屬機率、錯分或剔除依據。
- [外部假說](finding/assets/taipei_external_comparison_design_explainability/chapter5_hypothesis_registry.json)H5-1至6皆非方向性；根據Chapter4、於本輪外部比較前固定，不稱接觸資料前預註冊。核心B5項、主要C4項，B2／其他B3及C補充；C同事故來源及平滑／分母依賴不作完全獨立驗證。
- [統計計畫](finding/assets/taipei_external_comparison_design_explainability/external_comparison_analysis_protocol.json)、[多重比較](finding/assets/taipei_external_comparison_design_explainability/multiple_comparison_plan.json)、[空間計畫](finding/assets/taipei_external_comparison_design_explainability/spatial_inference_plan.json)、[敏感度](finding/assets/taipei_external_comparison_design_explainability/external_sensitivity_plan.json)均為pending方法提案。等里有限母體差異優先；Welch／KW不解決空間相依，Holm／探索BH不能修復無效p值。有限單因子規格，不全排列搜尋；外部弱差異亦不回改模型。
- Chapter5單元版本1.0：5.1本次；5.2 Population & Road Network Comparison；5.3 Land Use & Transportation Facilities；5.4 Accident Burden Comparison；5.5 External Comparison Robustness；5.6 External Profiles & Research Findings。[正式路線表](finding/assets/taipei_external_comparison_design_explainability/chapter5_roadmap.json)保留原歷史規劃。除5.1外尚未授權。
- 驗證355固定來源、五模型指紋、724前序檔案（PROJECT授權更新除外）；Chapter2五項validator通過。乾淨DSSI Urban Crash八code cells／11內嵌PNG／0error，9新圖＋2固定舊圖；7負向授權與7人工公式案例通過，fit=0。Windows Jupyter ACL需沙箱外既有kernel，無安裝套件。B/C僅metadata／schema／ID及完整契約驗證，沒有群差、檢定、相關或迴歸。
- [5.2交接](finding/assets/taipei_external_comparison_design_explainability/unit52_handoff.json)本地技術條件具備；正式方法審查與5.2明示授權仍待完成。TrackB未執行，無Chapter6／7；FullModeB／跨機器未驗證，原ZIP固定hash與來源授權依賴不省略。糖廍正常保留，2025公館里既有NA未改，歷史Ward停用與年度限制維持。
- Git起始乾淨，main／HEAD及cached origin/main=`14578ccccef16bb04698bb5cd3daa71128d94ed8`，實際該提交含4.6／4.7共104成果及PROJECT。當前5.1待提交，暫存區空、無Git寫入；遠端待即時核對。Codex協助本地技術工作，不推定三人實際人工貢獻或教授／全組核准。至5.1停止。

### Unit 5.1A Probabilistic Clustering and Soft Membership — 2026-11-30

- 學生接受Unit5.1技術結果，明示授權GMM有限擬合／初始化／重抽樣／敏感度與Framework2.1。[新版架構](finding/assets/taipei_gmm_probabilistic_clustering/research_framework_revision_v2_1.json)引用2.0原SHA，RQ1–RQ7保持；GMM屬RQ2延伸，TrackB的Chapter6保持獨立，Chapter7未來整合Hard／Soft／Direct，8暫緩、9交付。原題目保留，新版仍proposal；教授／全組尚未核准。
- [正式Notebook](finding/taipei_gmm_probabilistic_clustering.ipynb)、[Completion Report](report/taipei-gmm-probabilistic-clustering-completion.md)。[授權](finding/assets/taipei_gmm_probabilistic_clustering/unit51a_student_approval.json)及[事前Protocol](finding/assets/taipei_gmm_probabilistic_clustering/gmm_analysis_protocol.json)只含5.1A；8負向測試通過。原KMeans主／對照與B原2024優先、正式名稱及Finding01–03原核准不改。
- 同原A:S0:Pooled:M03:fit、456里、八項A1、固定平滑／StandardScaler／等權，無額外人口／道路／地理／權重。20名目GMM（K1–5×4covariance）全部保留，K1不算多群entropy／ARI／silhouette。K1 Full與Tied等價，但實際各擬合一次，不假稱重用。
- Diagonal K3 BIC10269.213最低、K4為10278.380；K1 Full／Tied為10316.523，K3 Full為10513.697。BIC僅相同矩陣iid工作似然診斷，不證明自然真K，不和KM inertia比較。K3／K4在穩定性前凍結深入候選；全部20基準收斂、無警告，完整參數／covariance eigenvalues／condition及逐EM起點紀錄可追溯。
- diagK3 MAP為227／134／95里，soft mass215.240／140.162／100.598；平均H0.387、median maxP0.865。與KM ARI0.464871／NMI0.472307、silhouette0.107713（原KM0.124116）。KM0→GMM0、KM1→GMM2、KM2→GMM1只是比較映射，原labels不變。diagK4含18MAP里小成分，保持中性ID，不強稱第四自然型態。
- 全部5.1七歷史案例／九角色保留，另依最高posterior／近後驗加權中心／最高H選例。三玉里6301100033：最低分母121、原KM距離2.604913／3.354165／2.603040、原穩定性0.459459；GMM posterior0.388883／0.475362／0.135754、H0.902863。log mixing、logdet、Mahalanobis共同決定，不由KM距離反推機率。
- 每深入候選20單起點與50個365里子樣本，重用4.3原A-S01至50、10EM起點，固定完整Pooled前處理；不是無洩漏預測。diagK3 init／sub ARI中位0.756／0.621、平均TV0.133；diagK4約0.570／0.563、TV0.179。posterior成本對齊完整50／50，子樣本歧義2／5次另存，不等於語意一致。原Ward歷史對齊停用範圍保持。
- 主要K3 Raw／EB ARI0.208／0.200、平均TV0.396／0.394；Strict ARI0.619，S1凍結指派／規格重擬ARI0.958／0.830，兩正則化補充ARI皆1但posterior仍有微差。原／平滑／MAP／soft與各特徵事故分母共同加權分開，M09嚴格第五欄與commonS0輪廓不混用；不同尺度不比較BIC絕對值。
- [建議](finding/assets/taipei_gmm_probabilistic_clustering/gmm_model_recommendation.json)OptionC：只作分類重疊／不確定性診斷。Gaussian／Diagonal與前處理依賴、擾動穩定較弱等反證並列。OptionA僅作學生接受限制後的可選補充，B不因低BIC成立，D可不納後續。GMM最終採用False；[Finding04候選](finding/assets/taipei_gmm_probabilistic_clustering/research_finding_04_candidate.json)Pending，未修改Finding01–03。
- [Soft外部契約](finding/assets/taipei_gmm_probabilistic_clustering/chapter5_soft_comparison_contract.json)只提案：KM hard／GMM MAP／gamma加權mean、NA／weighted median／variance／Kish集中度、共享觀測與空間／模型不確定性。不得直接把soft成分當iid普通樣本做Welch／KW；無B/C實際比較。核心B5與主要C4不變，5.1詳細方法仍未核准。
- 單執行緒、既有.venv／DSSI Urban Crash／Microsoft JhengHei，無安裝。實際168GMMfit=20baseline+40init+100sub+6sensitivity+2verify，1600EM／內部KMeans初始化；正式KMrefit0。20研究圖涵蓋24類型，固定456／12／3826地圖、統一0–1機率色階，不作風險解讀。乾淨kernel10code cells／20內嵌圖／0error；Notebook由參數重算而不再fit。14人工公式案例、8負向授權及獨立SciPy密度／posteriors／profiles／140穩定比較均通過；兩事前固定seed重擬密度／posterior差0。
- 406固定必要來源與775既有檔案（PROJECT授權更新除外）SHA一致；包含尚未提交的5.1全部51成果。[新版5.2交接](finding/assets/taipei_gmm_probabilistic_clustering/unit52_handoff_after_gmm.json)另存不改舊handoff。GMM／Finding04／統計方法待學生審查，5.2授權False；無GMM年度、TrackB／Chapter6–7。FullModeB／跨機器未驗證，原ZIP固定hash與來源授權依賴不省略。
- Git起始main、HEAD／cached origin/main=`14578ccccef16bb04698bb5cd3daa71128d94ed8`；1個PROJECT修改＋51個5.1 untracked，stage空。本次5.1A亦待學生自行提交。唯讀ls-remote因GitHub連線失敗無法核對即時remote；無fetch或任何Git寫入。三共同作者／預定DA／DE／PM保留，實際本次Codex協助技術，人工工作及驗收待確認。停止Unit5.1A Final Review。

### Unit5.2 人口與道路外部比較（2026-11-30，Mode A）

- 學生明示接受5.1A，採GMM OptionC只作不確定性診斷、Finding04附限制採用；[新核准](finding/assets/taipei_population_road_network_comparison/unit51a_final_student_approval.json)及[Finding Registry](finding/assets/taipei_population_road_network_comparison/approved_finding_registry.json)使現行狀態生效，舊Pending／False與Soft候選契約保持。GMM MAP／posterior未進任何外部分析或選樣。
- [正式方法1.0](finding/assets/taipei_population_road_network_comparison/chapter5_external_comparison_protocol_approved_v1_0.json)：H5-1..6非方向性核准，等里固定有限地理母體／逐變數有效N／ddof1／linear quantile／固定15＋5比較／pooledSD之SMD。無iid p值／普通CI／星號／HolmBH執行；空間與測量不確定性保持。原有限單因子敏感度規劃核准，實際執行仍待5.5。
- [Notebook](finding/taipei_population_road_network_comparison.ipynb)、[報告](report/taipei-population-road-network-comparison-completion.md)。原主A-M03-K3與對照A-M04-K2、中心／labels／先驗／Scaler／名稱不改。五核心population_density／elderly_ratio／children_ratio／osm_road_density／osm_major_road_ratio，各有效456、Missing0；主要道路觀測0為238里，原群100／38／100。
- 主要群0／1／2人口密度mean23,657.779／24,041.331／33,562.075人/km²；高齡22.248／24.341／24.141%、幼年12.645／11.861／10.986%；道路密度24.545／27.457／26.000km/km²、major6.147／12.960／4.828%。全部15比較保留，最大|SMD|依major／高齡／人口／幼年／道路0.799／0.627／0.561／0.456／0.301。群0／1人口、群1／2高齡差很小；major群0／2中位皆0，分布重疊。
- M04高原1−低原0：人口+9,951.809人/km²、道路+5.696km/km²，major−4.300pp；分類目的與M03不同，不能以外部差異換模。12區組成與五原尺度Queen I0.396／0.510／0.575／0.578／0.355，active453／isolates3；完整456保留。未控制地理混雜或執行5.5，戶籍非暴露／OSM非交通量／因果。
- 老師問題可回答至事故內部輪廓及部分非輸入B差異，不能稱三種清楚都市環境自然類型；土地／設施／負擔與完整敏感度未做。Finding05是[待審查候選](finding/assets/taipei_population_road_network_comparison/research_finding_05_candidate.json)，含完整反證、未核准。
- 480固定來源、846舊檔（PROJECT另授權更新）hash保持；獨立原B1/B3／Final／25群摘要／20對比／稀疏Moran／地理／12人工及12負向案例通過；model fit calls0。正式Notebook乾淨kernel9格／16內嵌圖／0error；Windows Jupyter ACL需沙箱外既有kernel啟動，未裝套件／HTML。
- [Unit5.3交接](finding/assets/taipei_population_road_network_comparison/unit53_handoff.json)保存固定結果及B2／補充B3 metadata，execution_authorized=False。無B2／補充B3／C／年度外部／GMM外部／TrackB或Chapter6–9分析。保留Ward、年度、固定ZIP與來源授權限制，FullModeB／跨機器未驗證。
- 起始main、HEAD／cache c0a59f45…、乾淨、stage空；核對5.1／5.1A本機提交，不推定人工貢獻或即時push。三作者與預定DA／DE／PM保留，本單元Codex技術工作據實記錄，個別人工修改／5.2驗收與教授全組仍待確認。Git寫入由學生自行操作，停止Unit5.2。

### Unit5.3 土地分區與交通設施補充比較（2026-11-30，Mode A）

- 學生本次明示[接受5.2技術及限制](finding/assets/taipei_land_use_transportation_facilities_comparison/unit52_student_review.json)、[授權5.3](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_student_approval.json)。Framework2.1、原Chapter5方法1.0/H5-1..6保持；GMM OptionC僅診斷，Finding01–04原核准保持，05候選補充而非正式採用。歷史Pending及舊handoff不改寫。
- [Notebook](finding/taipei_land_use_transportation_facilities_comparison.ipynb)、[報告](report/taipei-land-use-transportation-facilities-comparison-completion.md)、[Protocol](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analysis_protocol.json)。固定S0 Pooled456里、A-M03-K3與A-M04-K2原指紋/labels/名稱不變；五B2 observed_share及號誌/行穿/註記路寬/MRT500m/MRT入口密度共十補充，嚴格usecols。五核心B沿5.2原結果，不重新分群十五變數。
- B2已識別類別面積/完整里面積，不重新正規化，不當實際土地活動。辨識覆蓋mean C0/1/2=78.209/74.838/73.625%，不確定聯集21.791/25.162/26.375%；不能把重疊的品質成分相加，不設新覆蓋刪除門檻。住宅觀測mean31.172/26.989/33.211%、商業7.109/10.398/12.707%、工業2.599/0.735/0.156%、教育6.553/6.524/4.730%、公園8.176/4.222/3.400%。
- 原L=I/A、U=min(1,L+Q/A)逐里核對；同有效L/U集合等里群平均與[差異界限](finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_pairwise_identification_bounds.csv)完整保存。15主比較及5對照分區差界限全部含0，沒有辨識確定方向；不是CI/相等證明/官方真值，不用中點/界限SMD。工作GradeB CRS、105既有工作修復與38敏感包絡、2025-01說明/2026-04-09資源/生效日不同等限制保留。
- 號誌mean22.278/19.559/24.936位置/km²；行穿mean0.617/0.604/0.674%；路寬mean9.188/9.644/9.087m，三群median皆8m。路寬有效161/130/162（平等/湖山/湖田NA），不插補；其餘九項各456有效，觀測零保留。MRT500m mean50.429/58.180/45.549%、入口密度2.226/3.484/2.341/km²；318零入口里中210仍有鄰近入口覆蓋。
- 號誌為觀測唯一座標非路口/流量；行穿有效面聯集非行人流量；註記路寬非完整道路/長度加權或速度。號誌檔名20230706/資源2025-07-15、行穿封裝2024-07-12/資源2026-03-19、路寬ZIP2023-12-28/XML2021/metadata2026-06-17語義不同；MRT2026-08-04是晚於事故期的現況補充，非歷史或步行路網/旅次。
- 完整30主＋10對照SMD均可定義；M03補充最大|SMD|公園0.496、工業0.413、商業0.390，均是方向未辨識的觀測值；設施最大MRT覆蓋0.303。M04高1-低0行穿+0.239pp(SMD0.605)、號誌+7.330/km²(0.430)、路寬反低0.779m(-0.226)，定位不同、同樣本非獨立，不回選模型。
- 十項原Queen I逐變數有效圖/active mean/row-standardization，通常456/active453、路寬453/active450，三孤立原里保留；無p值/置換/地理控制。H5-1..4加設施/分區支持與反證、H5-5待5.4、H5-6沿5.2；七里九角色不重挑。三卡保留原事故/品質/核心並增十補充。[Finding05補充](finding/assets/taipei_land_use_transportation_facilities_comparison/finding_05_evidence_extension.json)仍候選；重疊、來源時間/涵蓋及5.5未做，不強制住宅/商業/交通型故事。
- 545固定來源與910前序檔（PROJECT唯一授權修改除外）hash保持，包含5.2原64未追蹤；Chapter2五輸出validator通過。獨立原B2/B3/50群摘要/40效果/25群界限/20差界限/sparse Moran/九案例與14人工、12負向測試通過；18圖，乾淨DSSI kernel10格/18PNG/0error，model fit0。不裝套件/HTML，不做新GIS/Scaler/分群擬合。
- [5.4交接](finding/assets/taipei_land_use_transportation_facilities_comparison/unit54_handoff.json)保存15外部及反證/方法/模型、C原Registry/schema metadata及四主負擔指標，未讀C值做研究或計算群差。unit54 authorization=False；5.5有限敏感度/5.6整合/Chapter6需另行授權。FullModeB/跨機器未驗證，原ZIP固定hash、來源授權、Ward及年度限制保留。
- Git起始及結束main、HEAD/cache c0a59f45f34db5063d17086596824d15761fbcee，stage空；起始PROJECT修改與5.2原64未追蹤，5.2/5.3待學生自行stage/commit/push，Codex無fetch或Git寫入，遠端未即時驗證。三共同作者及DA/DE/PM預定責任保持，Codex技術工作與人工貢獻分開，5.3人工/教師全組驗收待確認。停止Unit5.3。

## Historical Research Context

以下保留原夜間事故研究問題與當時的工作焦點原文，**僅為歷史研究階段**；其中「目前」「下一步」「必要範圍」指原記錄時間，不是新案的工作指令。原 Team／AI Agent Context 中的「本次對話」亦指當時紀錄，不用來推定本次學生身分、模型或貢獻歸屬。

### Original Research Question

- 本組於 2026-10-19 確認將研究主軸改為夜間交通事故情境 segmentation：以事故為觀察單位，利用道路、時間與環境特徵進行 PCA，採階層式分群輔助選擇群數，並以 k-means 建立主要群組；照明狀況、死亡與受傷結果不納入分群輸入，而於分群後比較各群的照明異常、無照明、死亡比例及地理分布。研究目的是辨識可解釋的事故情境並建立優先現勘線索，不推論照明改善的因果效果，也不以只有事故案件的資料預測全市道路事故風險。下一步為完成類別轉碼、主要分群特徵確認及 $K=2$ 至 $K=6$ 的實際比較。

### Original Data and Focus Snapshot

| Field | Details |
| --- | --- |
| Data sources / documentation | [臺北市資料大平臺－臺北市死傷交通事故資料](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)，提供機關為臺北市政府警察局交通大隊；目前檔案為民國 114 年（2025 年）。代碼定義見 [事故對照表](data/raw/事故對照表.pdf)，完整檢查見 [原始資料說明](data/raw/taipei_2025_casualty_crashes_documentation.ipynb)。 |
| Unit of observation | 檔案每列皆為 `當事人序號 = 1`；2026-10-16 核對 22,762 列，完整列及「年月日時分＋肇事地點＋座標」候選鍵均無重複。敘述性統計暫以每列一事故；因無官方事故識別碼，觀察單位與路口彙整仍未獲官方確認。 |
| Current task / target variables | Chapter7 Batch1：7.1–7.3聚焦道路密度、主要道路比與拓樸J/L之事故負擔及位置件數；73新模型數值合格、正式推論NA。Roadmap4.0正式進度75%；本批次技術交付待學生審查，交付即STOP。 |
| Assignment constraints | 原Chapter6的174有效Model ID、222真實嘗試、14,000 MC與11項正式NA保持。Chapter7獨立上限78規格、12修復、90真實optimizer及12小型人工測試；實際73真實＋4人工、修復0。無新MC／bootstrap／covariance搜尋／Finding／Git寫入；7.4–7.8及Chapter8／9未授權。 |

### Research Evolution and Artifact Index

- Unit 0.2 已查閱 2026-10-10 提案歷史：當時曾規劃無照明與嚴重程度的 logistic regression，未找到足以認定已實際完成該迴歸的結果；不把構想列為完成分析。
- 保留[舊研究提案](report/taipei-nighttime-unlit-crash-proposal.md)、[敘述統計](finding/敘述性統計.ipynb)、上列含月份分群與 profile，以及[不含月份期中 Notebook](finding/nighttime_no_month_midterm.ipynb)與[期中報告](report/taipei-nighttime-crash-midterm.md)。2026-11-09 的不含月份 K=5 是舊案探索展示，不是新案的群數設定。
- 保留 [Beamer 原始檔](deliverable/slides/taipei-nighttime-crash-3min.tex)、[講稿](deliverable/slides/taipei-nighttime-crash-3min-script.md)、[提案簡報 PDF](<deliverable/slides/資料科學與社會研究 proposal report.pdf>)及 finding/assets 下全部結果。本次未改寫、重跑或更新任何成果。
- 早晨尖峰事故位置與推測通勤方向的探索依學生提供的歷史背景記錄；Unit 0.2 未找到足以核對的專用程式與結果，不作正式結論。

## Data Artifacts

以下保留原有七欄格式與夜間研究的衍生資料紀錄／SHA-256。Unit 0.5 已更新同一份 2025 raw 的正式文件連結與本次核對，並補入其餘原始實體檔；原 2025 raw 歷史敘述與缺失文件路徑仍保留。analysis 是舊案用途，不代表已成為新行政里研究輸入；Dataset A／B／C 均未建立。

**已知缺件／版本限制（Unit 0.1、0.2 診斷，非本次重新驗證）：**下表連結的 `data/raw/taipei_2025_casualty_crashes_documentation.ipynb` 當前缺失，保留歷史路徑與已知身分，狀態為 missing／pending。歷史 hash 不靜默覆寫；Unit 0.1 所見全年衍生檔為 `09c8...`，分群三檔為 `d409...`、`179d...`、`ba81...`，與下表部分紀錄因 LF／CRLF 不同；期中 Notebook 已列接受版本，部分舊綁定仍會停止。這不等於本次重現或所有下游成果已更新。Unit 0.5 新事故說明提供兩年 raw 現況，但未重建該缺失的歷史文件，也未改寫任何舊 finding 的綁定或索引 hash。

2026-11-05 同儕建議評估：依使用者委託判斷是否修訂 proposal，保留既定 PCA／階層式分群／k-means 主線，於 proposal 補充類別編碼、尺度與權重、主成分數敏感性及未降維比較的適用性檢查。唯讀核對既有衍生資料的 6,795 列夜間樣本，四個主要類別變數合計 46 個非缺失代碼，連同速限與時間週期欄位約 51 欄；這是欄位檢查，尚未執行 PCA 或分群。FAMD 僅為替代方法建議，尚非組內確認決定；類別合併及權重規則仍待正式分析前確認。

資料建立或核對後，由 AI 依 [資料銜接規則](FINDING-RULES.md#資料銜接與檔案驗證) 填入實際紀錄，一個資料檔一列。尚無資料時保持空表，不把範例當成已完成結果。

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| 都市計畫分區研究分類對照 | crosswalk | [urban_zoning_crosswalk.csv](data/processed/urban_zoning_crosswalk.csv) | [獨立資料說明](data/processed/urban_zoning_crosswalk_documentation.ipynb) | [幾何／分類驗證](data/code/taipei_urban_planning_geometry_validation.ipynb) | 2026-11-26 Unit 1.5：UTF-8-SIG、296×12；圖層／碼／名／說明／簡稱五欄唯一，260碼、15518原列many-to-one完整覆蓋，保存CSV獨立讀回一致。18鍵official_supported、275研究歸類、1待確認、2範圍排除；55鍵540列特專混合獨立保留。結構已驗證，正式修復／B2面積及低品質規則待審，非逐里資料。 | `4326d92d1567167ca67c13dc1c083426bf6d4d789b88ed5da1feec422306383f` |
| 都市計畫分類官方原始證據包 | raw | [ZIP](data/raw/unit15_zoning_classification_evidence.zip) | [來源說明](data/raw/unit15_zoning_classification_evidence_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.5：三官方原始回應＋manifest，逐件URL／時間／版本／bytes／hash核對；112-08-04歷史PDF74頁及現行114-07-09條例、都發局名詞。歷史member名.html實為application/pdf，以magic讀取，原bytes保留。本地容器不是官方發布ZIP；分類語義證據非260碼完整認證或個案有效期證明。 | `82effe1535fc7577d73accf81ee0663daa78944a11517b9e50c7bc2e197ba9b9` |
| 都市計畫官方來源及CRS查證原始證據包 | raw | [ZIP](data/raw/unit14_urban_planning_evidence.zip) | [來源說明Notebook](data/raw/unit14_urban_planning_evidence_documentation.ipynb)；[來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：12個官方原始回應與manifest／失敗紀錄；主細計ZIP各6配套均無PRJ，六本機細計檔與官方同bytes。服務來源3826／顯示3857及3個共同面控制支持面B級工作候選，點C級；不是正式processed圖資或A級本機CRS認證。逐回應URL、取得時間、版本、大小及hash保存在包內，外ZIP為本地保存容器。 | `695e15f7230c076b2b827f72b4337273ff795f6fc7e9c52680641c972dd72730` |
| 戶政司官方代碼查證原始回應證據包 | raw | [ZIP](data/raw/unit13_official_code_evidence.zip) | [來源說明Notebook](data/raw/unit13_official_code_evidence_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.3：9份官方原始回應與包內manifest；來源／版本／取得時間／逐檔hash齊備，5個村里快照臺北皆456里且碼／名相同，RSCD0103以CP950讀取。現行與歷史快照不認證歷史幾何；本地封裝非政府原ZIP。 | `9f27bd2f9211f4c21253876529efec1414b82f0b7014f6d4028b70f66b58cc40` |
| 臺北市固定研究行政里代碼對照 | crosswalk | [village_crosswalk.csv](data/processed/village_crosswalk.csv) | [資料說明Notebook](data/processed/village_crosswalk_documentation.ipynb) | [人口驗證與處理](data/code/taipei_population_validation.ipynb) | 2026-11-26 Unit 1.3：UTF-8-SIG、456×11、全欄字串，磁碟讀回一致；三鍵唯一、一對一無跨區／漏里，455 verified_exact_match、1 provisional_match（糖廍）；verified_official與unmatched皆0。證據狀態按原表保留；Unit 1.4 Revision已接受糖廍里，456里同規則納主要分析，provisional不得作排除／設NA原因，不需糖廍排除敏感度或再查碼；本CSV未修改、非年度人口表。 | `dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69` |
| 臺北市 114 年死傷交通事故明細 | raw | [CSV](data/raw/114年-臺北市死傷交通事故明細.csv) | [2024–2025 新研究原始說明](data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb)；[歷史文件（缺失／pending）](data/raw/taipei_2025_casualty_crashes_documentation.ipynb)；[事故對照表](data/raw/事故對照表.pdf)；[Unit 1.1 驗證及候選定義](data/code/taipei_2024_2025_crash_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.1：hash與0.5一致；第一當事人22,762；候選鍵及完整列無重複；型態／位置有效22,750、受傷數22,761；速限0為315、502為0。候選規則未正式清理。保留前次紀錄：2026-11-25：重新計算本機 SHA-256，UTF-8-SIG、22,762×47、全為第一當事人，候選鍵與完整列無重複、2 筆候選紀錄缺座標；已執行新 raw 文件，CRS／官方事件及跨年映射待驗證。歷史驗證紀錄保留：2026-09-29：已核對 UTF-8 with BOM、22,762 列、47 欄、民國 114 年 1–12 月、0 筆完整列重複、欄位缺失、候選事故鍵及主要代碼分布；另已核對 4 頁事故對照表（SHA-256：`f40ded1ded1c816a38f421bc972cdc1320bbd280e647792207ec037d05fd3670`）。夜間規則後續已確認為臺北市當日日落後至隔日日出前，固定 18:00–06:00 作敏感度分析，但尚未實際計算與驗證；觀察單位、事故唯一鍵、重傷所需的其他資料來源或辨識方式、路口彙整仍 pending。 | `61f0bdb52a49176746ab8b66926224b294498c9e26b2dec6eefe44906fdffa0c` |
| 各里人口年齡原始統計 | raw | [112迄今各里人口數按年齡分.csv](data/raw/112迄今各里人口數按年齡分.csv) | [原始資料說明](data/raw/taipei_population_age_raw_documentation.ipynb)；[Unit 1.3驗證／crosswalk](data/code/taipei_population_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.3：hash與0.5一致；研究24月32,832列／計10,944列，數值／年齡加總／性別／唯一鍵／代碼及名稱穩定檢查通過；455精確配對＋1糖廍暫定；年度912列只在記憶體試算，未正式輸出。保留前次紀錄：2026-11-25：CP950、64,722×107、112年1月–115年10月；研究24個月各456里，101年齡組加總及男＋女一致，無缺失／負值／鍵重複；455／456精確名稱配對，正式碼表及月基準待驗證。未建立年度人口表。 | `a663a4f0329b18bb0514da7fd9f6845312d08fadef71e566faf1930c03541641` |
| 臺北市 113 年死傷交通事故原始明細 | raw | [113年-臺北市死傷交通事故明細.csv](data/raw/113年-臺北市死傷交通事故明細.csv) | [原始資料說明](data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb)；[Unit 1.1 驗證及候選定義](data/code/taipei_2024_2025_crash_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.1：hash與0.5一致；第一當事人22,368，groupby含缺失鍵、候選群及場景一致性／重複檢查完成；型態／位置有效22,359，受傷數22,367；速限0為328、502為1。候選規則未正式清理。保留前次紀錄：2026-11-25：UTF-8-SIG、51,810×49；第一當事人 22,368，候選時地群各恰一筆；完整列與第一當事人候選鍵無重複，1 筆候選紀錄缺座標。傷亡／速限／年齡／CRS 等限制見已執行文件；非正式事故表。 | `b6ad23f05658531998f34ba4995a190d03872940ea48013115da89bb2a4e92c5` |
| 臺北市行政里界圖資配套 CPG | raw | [G97_A_CAVLGE_P.cpg](data/raw/G97_A_CAVLGE_P.cpg) | [原始資料說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)；[Unit 1.2驗證](data/code/taipei_village_boundary_validation.ipynb)；[Unit 1.3人口碼對照](data/code/taipei_population_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.2：hash與0.5一致；UTF-8宣告與實際讀取一致；區里名無空白，名稱歷史等價及人口crosswalk仍待證。 保留前次紀錄：2026-11-25：文字編碼宣告：UTF-8；本機里名糖蔀里仍保留，正式名稱／碼表待驗證。 五個配套檔均逐檔hash並綁定於已執行文件。 | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |
| 臺北市行政里界圖資配套 DBF | raw | [G97_A_CAVLGE_P.dbf](data/raw/G97_A_CAVLGE_P.dbf) | [原始資料說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)；[Unit 1.2驗證](data/code/taipei_village_boundary_validation.ipynb)；[Unit 1.3人口碼對照](data/code/taipei_population_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.2：hash與0.5一致；456×28屬性及全部型態已檢查，CPTVID唯一非空字串、區里組合唯一；header寫入2026-09-16不代表生效版本，AREA定義未知。 保留前次紀錄：2026-11-25：屬性表：456×28；CPTVID唯一10碼、區里名完整；AREA及其他正式碼定義待補。 五個配套檔均逐檔hash並綁定於已執行文件。 | `2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577` |
| 臺北市行政里界圖資配套 PRJ | raw | [G97_A_CAVLGE_P.prj](data/raw/G97_A_CAVLGE_P.prj) | [原始資料說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)；[Unit 1.2驗證](data/code/taipei_village_boundary_validation.ipynb)；[Unit 1.3人口碼對照](data/code/taipei_population_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.2：hash與0.5一致；EPSG:3826、TWD97／TM中央經線121°、Easting／Northing及公尺確認；不證明事故datum。 保留前次紀錄：2026-11-25：座標定義：本機WKT辨識EPSG:3826（TWD97、TM中央經線121°、公尺）；不證明事故或都市計畫CRS。 五個配套檔均逐檔hash並綁定於已執行文件。 | `8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5` |
| 臺北市行政里界圖資配套 SHP | raw | [G97_A_CAVLGE_P.shp](data/raw/G97_A_CAVLGE_P.shp) | [原始資料說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)；[Unit 1.2驗證](data/code/taipei_village_boundary_validation.ipynb)；[Unit 1.3人口碼對照](data/code/taipei_population_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.2：hash與0.5一致；456 Polygon個體有效；157對正面積交集、335內孔、1聯集component，面積及容差敏感度詳驗證；未修復，歷史版本與外部覆蓋仍受限。 保留前次紀錄：2026-11-25：幾何主檔：456 Polygon、12區；無缺失／空／無效／完全相同WKB幾何；年度適用性、重疊／縫隙未認證。 五個配套檔均逐檔hash並綁定於已執行文件。 | `f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc` |
| 臺北市行政里界圖資配套 SHX | raw | [G97_A_CAVLGE_P.shx](data/raw/G97_A_CAVLGE_P.shx) | [原始資料說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)；[Unit 1.2驗證](data/code/taipei_village_boundary_validation.ipynb)；[Unit 1.3人口碼對照](data/code/taipei_population_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.2：hash與0.5一致；同名五配套可共同讀取；空間索引與拓樸診斷已執行，未修改或重新輸出索引。 保留前次紀錄：2026-11-25：幾何索引：與同名SHP／DBF可共同讀取；不以索引可讀認證拓樸。 五個配套檔均逐檔hash並綁定於已執行文件。 | `ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e` |
| 事故代碼對照表參考文件 | raw | [事故對照表.pdf](data/raw/事故對照表.pdf) | [原始資料說明](data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb)；[Unit 1.1 驗證及候選定義](data/code/taipei_2024_2025_crash_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.1：hash與0.5一致；逐碼核對p.1／p.3／p.4，主要型態／位置及補充碼附來源頁；職業／部分版本碼表仍不足，CSV死亡映射與事故CRS未因此認證。保留前次紀錄：2026-11-25：PyMuPDF 讀取4頁及文字，表單印有112.07.01後適用；主要代碼及逐欄定義附於事故文件。原始下載日期／本機與官方位元組版本未認證，CSV映射及完整職業等碼表仍待補。 | `f40ded1ded1c816a38f421bc972cdc1320bbd280e647792207ec037d05fd3670` |
| 都市計畫 細計-文 DBF | raw | [細計-文.dbf](data/raw/細計-文.dbf) | [原始資料說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；[Unit 1.4來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：hash與0.5一致且與官方細計ZIP同名配套bytes相同；C級點註記，未建立獨立控制，均非正式CRS確認，原圖資未改。保留前次紀錄：2026-11-25：3 Point，無無效／完全相同WKB幾何；SHP／SHX／DBF組合以CP950讀取，12屬性欄；缺PRJ／CPG、CRS=None，未指定CRS／修復／算面積／正式分類。來源版本與部分重疊待驗證；本檔hash及組合見已執行文件。 | `eba92881fc11e574f24024380c946d73cf213e86040663c4070d15b1d552a7be` |
| 都市計畫 細計-文 SHP | raw | [細計-文.shp](data/raw/細計-文.shp) | [原始資料說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；[Unit 1.4來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：hash與0.5一致且與官方細計ZIP同名配套bytes相同；C級點註記，未建立獨立控制，均非正式CRS確認，原圖資未改。保留前次紀錄：2026-11-25：3 Point，無無效／完全相同WKB幾何；SHP／SHX／DBF組合以CP950讀取，12屬性欄；缺PRJ／CPG、CRS=None，未指定CRS／修復／算面積／正式分類。來源版本與部分重疊待驗證；本檔hash及組合見已執行文件。 | `fa1767fc78c69b7683ec53e0fab8937bac6c33868bedee3c3dcc2ed38dcab731` |
| 都市計畫 細計-文 SHX | raw | [細計-文.shx](data/raw/細計-文.shx) | [原始資料說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；[Unit 1.4來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：hash與0.5一致且與官方細計ZIP同名配套bytes相同；C級點註記，未建立獨立控制，均非正式CRS確認，原圖資未改。保留前次紀錄：2026-11-25：3 Point，無無效／完全相同WKB幾何；SHP／SHX／DBF組合以CP950讀取，12屬性欄；缺PRJ／CPG、CRS=None，未指定CRS／修復／算面積／正式分類。來源版本與部分重疊待驗證；本檔hash及組合見已執行文件。 | `32d642964d494f49d08830f9c12857f9f4995b56eebf09ef2be994034b864760` |
| 都市計畫 細計-面 DBF | raw | [細計-面.dbf](data/raw/細計-面.dbf) | [原始資料說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；[Unit 1.4來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：hash與0.5一致且與官方細計ZIP同名配套bytes相同；B級面層，3826工作候選，均非正式CRS確認，原圖資未改。保留前次紀錄：2026-11-25：15,508 Polygon＋10 MultiPolygon，143無效；5組11列相同WKB；SHP／SHX／DBF組合以CP950讀取，12屬性欄；缺PRJ／CPG、CRS=None，未指定CRS／修復／算面積／正式分類。來源版本與部分重疊待驗證；本檔hash及組合見已執行文件。 | `29b0484feef66c6c8417821ada8a28ed1edc0efcdffb492476fe7ada8739e1d4` |
| 都市計畫 細計-面 SHP | raw | [細計-面.shp](data/raw/細計-面.shp) | [原始資料說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；[Unit 1.4來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：hash與0.5一致且與官方細計ZIP同名配套bytes相同；B級面層，3826工作候選，均非正式CRS確認，原圖資未改。保留前次紀錄：2026-11-25：15,508 Polygon＋10 MultiPolygon，143無效；5組11列相同WKB；SHP／SHX／DBF組合以CP950讀取，12屬性欄；缺PRJ／CPG、CRS=None，未指定CRS／修復／算面積／正式分類。來源版本與部分重疊待驗證；本檔hash及組合見已執行文件。 | `67d2ecc469383459e43f2609cf384a4129e09b27c590cbbb82dfa750eba758ee` |
| 都市計畫 細計-面 SHX | raw | [細計-面.shx](data/raw/細計-面.shx) | [原始資料說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)；[Unit 1.4來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb) | not applicable (source) | 2026-11-26 Unit 1.4：hash與0.5一致且與官方細計ZIP同名配套bytes相同；B級面層，3826工作候選，均非正式CRS確認，原圖資未改。保留前次紀錄：2026-11-25：15,508 Polygon＋10 MultiPolygon，143無效；5組11列相同WKB；SHP／SHX／DBF組合以CP950讀取，12屬性欄；缺PRJ／CPG、CRS=None，未指定CRS／修復／算面積／正式分類。來源版本與部分重疊待驗證；本檔hash及組合見已執行文件。 | `277e5f623c5c81865aa7288fac979a279b340899a4b3bc4335638f797fc5fd69` |
| 臺北市 114 年事故敘述性統計輸入 | analysis | [CSV](data/processed/taipei_2025_descriptive.csv) | [資料說明 Notebook](data/processed/taipei_2025_descriptive_documentation.ipynb)；[完整整合版](finding/敘述性統計.ipynb#data-description) | [處理 Notebook](data/code/prepare_descriptive_statistics.ipynb) | 2026-10-16：原始47欄及22,762列完整保留，衍生資料58欄。主要夜間6,795筆、未知2筆。2026-11-06 為建立分群輸入重新核對目前磁碟檔案，列數、欄數、`record_id` 唯一性與夜間樣本數符合既有紀錄，但實際位元組 SHA-256 為 `e98f...`，不同於既有資料說明與 finding 綁定的 `09c8...`；新分群處理明確綁定目前版本，舊敘述分析尚未重新執行或宣稱版本一致。官方事故識別碼、重傷與速限0定義仍待確認。 | `e98fb4c4d62bd08440d58bbe17af7f3c03b48b4bb91e02bf306e48dda8250465` |
| 臺北市 114 年夜間事故分群正式輸入 | analysis | [CSV](data/processed/taipei_2025_nighttime_clustering_input.csv) | [資料說明 Notebook](data/processed/taipei_2025_nighttime_clustering_documentation.ipynb) | [處理 Notebook](data/code/prepare_nighttime_clustering_data.ipynb) | 2026-11-06：由6,795筆主要夜間事故排除3筆關鍵類別欄位缺失及91筆速限為0紀錄，保留6,701筆、11欄；低頻類別未合併。重新讀檔後列數與欄序相符、`record_id` 唯一、無缺失，且不含照明、傷亡、行政區或座標。速限0官方意義仍待確認，後續應作敏感度分析。 | `02869cf20f9362a6bf3d54ca2ca8e4b75dca983069d220bc527d6dbe9122b0f1` |
| 臺北市 114 年夜間事故一般 one-hot 分群矩陣 | analysis | [CSV](data/processed/taipei_2025_nighttime_clustering_matrix_unweighted.csv) | [資料說明 Notebook](data/processed/taipei_2025_nighttime_clustering_documentation.ipynb) | [處理 Notebook](data/code/prepare_nighttime_clustering_data.ipynb) | 2026-11-06：6,701筆、50欄（`record_id`、5個標準化數值欄、44個 one-hot 欄）；重新讀檔、唯一鍵、無缺失、有限值、每個類別區塊列和為1及結果變數排除檢查均通過。 | `6a6d92299d333cce4dcc9b1f425faa28e0d8a20ba2b76dc7221ecc1d85328ab6` |
| 臺北市 114 年夜間事故區塊加權分群矩陣 | analysis | [CSV](data/processed/taipei_2025_nighttime_clustering_matrix_block_weighted.csv) | [資料說明 Notebook](data/processed/taipei_2025_nighttime_clustering_documentation.ipynb) | [處理 Notebook](data/code/prepare_nighttime_clustering_data.ipynb) | 2026-11-06：與一般矩陣使用相同6,701筆及欄序；每個類別區塊除以該區塊類別數平方根。重新讀檔、唯一鍵、無缺失、有限值、數值欄一致及區塊權重檢查均通過；第三階段須與一般矩陣比較，不預先視為較佳模型。 | `88173998c8c597af0ce653e1b6764b03ed2582cdb961c3975de12079ab304e37` |

| Unit1.7 歷史村里界 — 113村里界.zip | raw | [113村里界.zip](<data/raw/113村里界.zip>) | [原始資料說明](data/raw/unit17_historical_boundaries_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：22,267,184 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：內政部地政司／國土測繪中心，官方URL／各時間／授權及限制見文件。主圖層與獨立Sanhe層分開；以既有crosswalk人口官方碼連接，不截碼或重開糖廍爭議。僅診斷，非正式處理。 | `32d7f1d611f91b1c63bea7290dd4db93b919bf380cce92b634fca992c974dd94` |
| Unit1.7 歷史村里界 — 114村里界.zip | raw | [114村里界.zip](<data/raw/114村里界.zip>) | [原始資料說明](data/raw/unit17_historical_boundaries_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：22,200,490 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：內政部地政司／國土測繪中心，官方URL／各時間／授權及限制見文件。主圖層與獨立Sanhe層分開；以既有crosswalk人口官方碼連接，不截碼或重開糖廍爭議。僅診斷，非正式處理。 | `08d2feeced98473215703defdbe9da8f8d551f2fb221029557b813e1a3dd8845` |
| Unit1.7 臺北事故斑點圖 — 113年臺北市道路交通事故斑點圖 .csv | raw | [113年臺北市道路交通事故斑點圖 .csv](<data/raw/113年臺北市道路交通事故斑點圖 .csv>) | [原始資料說明](data/raw/unit17_accident_points_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：1,580,764 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北市警察局交通大隊，官方URL／各時間／授權及限制見文件。114原始CP950含非法byte；可逆surrogateescape只作診斷，受損地址不得確認精確配對。僅診斷，非正式處理。 | `63dbff7974735ab16ed000f344b72d5a7b9ffc6106e1dfb8030b666e99ddd45c` |
| Unit1.7 臺北事故斑點圖 — 114年臺北市道路交通事故斑點圖.csv | raw | [114年臺北市道路交通事故斑點圖.csv](<data/raw/114年臺北市道路交通事故斑點圖.csv>) | [原始資料說明](data/raw/unit17_accident_points_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：1,606,943 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北市警察局交通大隊，官方URL／各時間／授權及限制見文件。114原始CP950含非法byte；可逆surrogateescape只作診斷，受損地址不得確認精確配對。僅診斷，非正式處理。 | `30851896b0df6000c5bca3032ecf5ad05baae04fa6973bd563ee77341cb958eb` |
| Unit1.7 全國傷亡事故 — 113年傷亡道路交通事故資料.zip | raw | [113年傷亡道路交通事故資料.zip](<data/raw/113年傷亡道路交通事故資料.zip>) | [原始資料說明](data/raw/unit17_national_accidents_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：40,598,237 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：內政部警政署，官方URL／各時間／授權及限制見文件。每列當事人，先臺北篩選再順位1；不同公開版本不能附加重複事件或當獨立位置認證。僅診斷，非正式處理。 | `f5a8802333ebbd5ba6573e3d7d14e3d8fb1e57be238272140e39d07c66a89e63` |
| Unit1.7 全國傷亡事故 — 114年傷亡道路交通事故資料.zip | raw | [114年傷亡道路交通事故資料.zip](<data/raw/114年傷亡道路交通事故資料.zip>) | [原始資料說明](data/raw/unit17_national_accidents_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：43,253,520 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：內政部警政署，官方URL／各時間／授權及限制見文件。每列當事人，先臺北篩選再順位1；不同公開版本不能附加重複事件或當獨立位置認證。僅診斷，非正式處理。 | `2a8e32266708fba9bd9764cefc07717ded978f65bae834c3b6795a992d04fbc7` |
| Unit1.7 Geofabrik OSM道路 — taiwan-250101-free.shp.zip | raw | [taiwan-250101-free.shp.zip](<data/raw/taiwan-250101-free.shp.zip>) | [原始資料說明](data/raw/unit17_osm_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：215,526,345 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：Geofabrik／OpenStreetMap contributors，官方URL／各時間／授權及限制見文件。僅讀道路及研究區外圍bbox；線表示密度非實體中心線、交通流量或VKT；免費格式欠完整OSM節點拓樸。僅診斷，非正式處理。 | `ad19e79129efc0a447db5fe5d684e732199a900251f04f2aacef821cfa9ff1ab` |
| Unit1.7 號誌路口位置 — 號誌路口經緯度一覽20230706.csv | raw | [號誌路口經緯度一覽20230706.csv](<data/raw/號誌路口經緯度一覽20230706.csv>) | [原始資料說明](data/raw/unit17_signals_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：150,844 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北市交通局交通管制工程處，官方URL／各時間／授權及限制見文件。原檔為tab分隔；路口位置紀錄不等於燈頭或設備數，完整歷史號誌存量未證。僅診斷，非正式處理。 | `4de42a369f6b6ba38df29ff2d357f8ad5aec7a237b8709edc431d77c3cfb29a7` |
| Unit1.7 行人穿越線圖資 — (交工處)行人穿越線圖資_202407121519.zip | raw | [(交工處)行人穿越線圖資_202407121519.zip](<data/raw/(交工處)行人穿越線圖資_202407121519.zip>) | [原始資料說明](data/raw/unit17_crossings_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：2,005,308 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北市交通局交通管制工程處，官方URL／各時間／授權及限制見文件。六個明示行穿線圖層，Polygon構件不先假定完整設施；長寬欄0與單位未證，面積以有效幾何聯集診斷。僅診斷，非正式處理。 | `a7f4241ea1ecccfb09050fb38f4d8537a7f5ec1d4134eb7b8929217601ba0493` |
| Unit1.7 道路路寬標註 — 路寬檔_提供.zip | raw | [路寬檔_提供.zip](<data/raw/路寬檔_提供.zip>) | [原始資料說明](data/raw/unit17_road_width_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：1,062,574 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北市都市發展局，官方URL／各時間／授權及限制見文件。官方稱依都市計畫參酌地籍標註；線長與標註寬度相近，不能當道路縱向長度作權重或實測車行空間。僅診斷，非正式處理。 | `a92d7b7225509489181606158d1d9cbe3b1a4c83b120ee12d577460109852d70` |
| Unit1.7 標線型人行道來源候選 — (交工處)標線型人行道圖資_202610300914.zip | raw | [(交工處)標線型人行道圖資_202610300914.zip](<data/raw/(交工處)標線型人行道圖資_202610300914.zip>) | [原始資料說明](data/raw/unit17_sidewalk_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：4,487,594 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北市交通局交通管制工程處，官方URL／各時間／授權及限制見文件。實檔含多種LICODE並重現行穿線；缺確切人行道代碼篩選依據，不能全部43016面當人行道。僅診斷，非正式處理。 | `c17a853905ee242f88a9cbdefd4cf59130c08ab0eae40495365b6d36857a70a9` |
| Unit1.7 臺北捷運出入口 — 臺北捷運車站出入口座標_1150804.csv | raw | [臺北捷運車站出入口座標_1150804.csv](<data/raw/臺北捷運車站出入口座標_1150804.csv>) | [原始資料說明](data/raw/unit17_mrt_raw_documentation.ipynb) | not applicable (source) | 2026-11-26 Unit1.7乾淨kernel：17,633 bytes、精確hash／結構／欄位／品質／ZIP CRC（適用者）已檢查；來源：臺北大眾捷運股份有限公司，官方URL／各時間／授權及限制見文件。固定設施快照，不證明研究年存在；站名與入口分開、保留跨市點，直線緩衝非實際步行可及性。僅診斷，非正式處理。 | `134d8488c240fb23e04535db6a94da73006f890c83617eeedaa9b26c9f120015` |
| Unit1.7 官方來源與版本證據包 | raw | [ZIP](data/raw/unit17_supplementary_source_evidence.zip) | [證據包說明](data/raw/unit17_supplementary_source_evidence_documentation.ipynb)；[交付限制manifest](data/raw/unit17_supplementary_source_evidence_manifest.json) | not applicable (source) | 2026-11-27：原44,635,308 bytes／14成員／CRC及SHA不變；3 Allowed／2 Conditional／9 Unclear，完整原件留本機原路徑，暫不提交公開或私人GitHub、不上傳／轉交；Mode B固定依賴不取消。保留2026-11-26 HTTP／web工具分別保存、TLS失敗及歷史ZIP內包一致性證據；其餘不宣稱最新版bytes認證。不是正式分析資料。 | `f5394c215f0db5a0124ea831d0552fe9aa26ea1c5901797a5a8fcce042f6b3bf` |
| Unit1.7 來源證據交付manifest | source_traceability_metadata | [JSON](data/raw/unit17_supplementary_source_evidence_manifest.json) | [獨立說明](data/raw/unit17_supplementary_source_evidence_manifest_documentation.ipynb)；[交付政策](#chapter-2-evidence-delivery-revision--analysis-access-validation--2026-11-27) | not applicable (factual documentation; not new upstream data) | 2026-11-27：22,503 bytes、14成員來源／實際格式／時間與未知原因／大小／SHA／官方授權及署名；僅事實metadata與自行摘要，不含來源全文；說明5 cells乾淨kernel通過。不能取代原ZIP或113項依賴；人工驗收待完成。 | `e82a1eeafa2594b30bc8121f566dd9564e6c4291bd23d1e8685c637077649146` |

| 臺北市2024–2025第一當事人事故標準化正式資料 | analysis | [CSV](data/processed/taipei_crashes_2024_2025_standardized.csv) | [獨立資料說明](data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb)；[schema／字典](data/processed/taipei_crashes_2024_2025_standardized_schema.json) | [處理Notebook](data/code/prepare_taipei_crashes_2024_2025.ipynb) | 2026-11-26 Unit2.1：45,130×191、50,400,834 bytes；兩年22368／22762、ID唯一可追溯、全原欄回查、日期／三態特徵／有效分母／特殊值／R20／三缺座標及精確讀回dtype均通過；UTF-8-SIG、LF、NA sentinel與原空字串分開。8＋7個乾淨kernel code cells；未補座標／去重／歸里，非最終GIS或分群樣本，人工驗收待完成。 | `b2ac0704068319b74f9aef2a28ad810d0cef473894a2a5cd23976f3fa7d2c252` |
| Unit2.1正式事故CSV讀取契約與完整資料字典 | metadata | [JSON](data/processed/taipei_crashes_2024_2025_standardized_schema.json) | [獨立資料說明](data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_crashes_2024_2025.ipynb) | 2026-11-26：230,186 bytes；191欄序／dtype／單位／層級／來源／缺值、八項固定輸入hash、49歷史映射與50實作來源變數、碼表完整性及CSV時間／NA規格；獨立讀回與CSV一致。F08歷史24h提案已由中性正式欄取代；metadata不是第二份事故樣本。 | `c3f064b3572d940489bdc86bb5c49dfaea8a228a3e7addbc8f9544bad324b650` |

| Unit2.2臺北市固定456行政里基礎表 | geographic_base | [CSV](data/processed/taipei_village_base.csv) | [獨立說明](data/processed/taipei_village_base_documentation.ipynb)；[schema](data/processed/taipei_village_base_schema.json) | [處理Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb) | 2026-11-26：456×41、345,137 bytes；12區／ID唯一、人口與歷史碼一對一、固定及歷史正面積、糖廍正常納入、原幾何品質保留；兩乾淨kernel輸出相同、逐值及dtype讀回通過；人工驗收待完成。 | `db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209` |
| Unit2.2行政里基礎表讀取契約與字典 | metadata | [JSON](data/processed/taipei_village_base_schema.json) | [獨立說明](data/processed/taipei_village_base_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb) | 2026-11-26：20,481 bytes；41欄型態／單位／來源／NA、20項固定輸入與CSV讀取契約；兩次輸出一致及獨立讀回通過。 | `a7e5e3b4d77ab506736ecc940e26a87df6cace3a738cbdaeef1e835e6bed7070` |
| Unit2.2臺北市2024–2025事故四規格空間配對 | spatial_assignment | [CSV](data/processed/taipei_crash_spatial_assignment_2024_2025.csv) | [獨立說明](data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb)；[schema](data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json) | [處理Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb) | 2026-11-26：45,130×91、40,948,727 bytes；事故ID全保留唯一，S0／S1／S2／S3為44212／45083／44233／45080，子集合／互斥狀態／既有基準／912骨架及逐值dtype讀回通過；未改原座標／區／地址，人工驗收待完成。 | `2abcb5a69c8998c2f8b40c975404b93d629fd725899f74afc991f349d9201ba5` |
| Unit2.2事故配對讀取契約與完整資料字典 | metadata | [JSON](data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json) | [獨立說明](data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb) | 2026-11-26：37,204 bytes；91欄型態／單位／來源／NA、十狀態優先順序、候選JSON與四規格、20項固定輸入；兩次輸出一致及獨立讀回通過。 | `d43e0e3bcc1af2b7683d9466ccb4c441c39a6d9ce56f957b0ed5a89c1b487ad3` |

| Unit2.3 Dataset A Annual | accident_composition_candidates | [CSV](data/processed/taipei_dataset_a_annual.csv) | [獨立說明](data/processed/taipei_dataset_a_annual_documentation.ipynb)；[schema](data/processed/taipei_dataset_a_annual_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：3648×128、2,605,036 bytes；四規格完整456×2年、九候選＋嚴格路口獨立分母／False／缺失／coverage與五門檻旗標、無低樣本排除；精確讀回及兩次輸出hash一致，人工驗收待完成。 | `4e264176c970263777eb4c564f427e1f839a45b31552a37bc4bdbfbed6b09422` |
| Unit2.3 Dataset A Annual schema | metadata | [JSON](data/processed/taipei_dataset_a_annual_schema.json) | [獨立說明](data/processed/taipei_dataset_a_annual_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：45,512 bytes；128欄型態／定義／單位／來源／NA、14項來源hash、主鍵與A1/A2／低樣本候選規格；獨立讀回通過。 | `4d0c5b7b307b1cca4261a9595cd1ca894f549d88e06bed1b0b071dcf7c40fb21` |
| Unit2.3 Dataset A Pooled | accident_composition_candidates | [CSV](data/processed/taipei_dataset_a_pooled.csv) | [獨立說明](data/processed/taipei_dataset_a_pooled_documentation.ipynb)；[schema](data/processed/taipei_dataset_a_pooled_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：1824×127、1,362,574 bytes；四規格完整456里，原始分子／分母加總重算，直接事故彙整獨立吻合，未平均年度比例／coverage；精確讀回及兩次hash一致，人工驗收待完成。 | `081c7dd42c94e16a5684f27edaebd310a9c556bae7460783dd87fde8d26ea46a` |
| Unit2.3 Dataset A Pooled schema | metadata | [JSON](data/processed/taipei_dataset_a_pooled_schema.json) | [獨立說明](data/processed/taipei_dataset_a_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：45,328 bytes；127欄字典、期間／共同主鍵、14項來源hash及重新計算分母規則；獨立讀回通過。 | `7878146fac39d4bfabee965b6001d0cf5e101ca1d76778599fec4b480ad59b5a` |
| Unit2.3 Dataset C Annual | external_accident_burden | [CSV](data/processed/taipei_dataset_c_annual.csv) | [獨立說明](data/processed/taipei_dataset_c_annual_documentation.ipynb)；[schema](data/processed/taipei_dataset_c_annual_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：3648×80、1,545,763 bytes；事故數／三傷亡欄獨立有效和與分母／R20三態與只排除True敏感度／固定及歷史密度；A/C事故數、nullable與面積驗證通過，兩次hash一致，人工驗收待完成。 | `9ab1970ed0f790ebdf31e1726094493305da00ac4efaf84b8a554f7debfa560e` |
| Unit2.3 Dataset C Annual schema | metadata | [JSON](data/processed/taipei_dataset_c_annual_schema.json) | [獨立說明](data/processed/taipei_dataset_c_annual_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：32,014 bytes；80欄字典／14項來源／空集合0與有事故全缺NA／R20保留未知／面積分母與密度單位，獨立讀回通過。 | `4a8151a9a5dcd716cc03312b303c4455cb47210192c43b86cf3a0e06d268cb6f` |
| Unit2.3 Dataset C Pooled | external_accident_burden | [CSV](data/processed/taipei_dataset_c_pooled.csv) | [獨立說明](data/processed/taipei_dataset_c_pooled_documentation.ipynb)；[schema](data/processed/taipei_dataset_c_pooled_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：1824×79、799,355 bytes；年度原始計數與nullable傷亡和加總後重算均數／比例，直接事故彙整吻合；累計／平均年度／歷史面積年密度分開，兩次hash及精確讀回通過，人工驗收待完成。 | `caceea61ff906b3e2f0b4796a31af3373a929307a0c7f7094fb9373794f76bc6` |
| Unit2.3 Dataset C Pooled schema | metadata | [JSON](data/processed/taipei_dataset_c_pooled_schema.json) | [獨立說明](data/processed/taipei_dataset_c_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb) | 2026-11-26：31,830 bytes；79欄字典、兩年nullable加總與獨立有效分母、14項來源hash及面積年加權定義，獨立讀回通過。 | `44baac19975650d792e23e81c5463b84e00f299c9c606ef0f95abf8b3756d3ab` |

| Unit2.4 Dataset B1 Annual | external_environment_population | [CSV](data/processed/taipei_dataset_b1_annual.csv) | [獨立說明](data/processed/taipei_dataset_b1_annual_documentation.ipynb)；[schema](data/processed/taipei_dataset_b1_annual_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_b1.ipynb) | 2026-11-26：912×46、358,874 bytes；每年456里／12區、12月完整、三核心有效無缺失、人口碼／固定面積／年齡／性別／原市區加總吻合，精確讀回及重現通過；龍福／幸福月跳動原因與人工驗收待審。 | `d4ad76e82ad6f00d5b146c00c0e065d2095cd9fd36fe6bbbad5feb40705ae795` |
| Unit2.4 B1 Annual schema | metadata | [JSON](data/processed/taipei_dataset_b1_annual_schema.json) | [獨立說明](data/processed/taipei_dataset_b1_annual_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_b1.ipynb) | 2026-11-26：24,385 bytes；46欄型態／單位／定義／來源／缺失、11人口來源與8僅交付鍵hash、CP950及年齡／完整性／期間／固定面積契約；獨立讀回通過。 | `89bb5ace9a7abf9bcedcc1ff0d6b2f91d45578f7c6cfe20a685bd6802d8fa7ca` |
| Unit2.4 Dataset B1 Pooled | external_environment_population | [CSV](data/processed/taipei_dataset_b1_pooled.csv) | [獨立說明](data/processed/taipei_dataset_b1_pooled_documentation.ipynb)；[schema](data/processed/taipei_dataset_b1_pooled_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_b1.ipynb) | 2026-11-26：456×46、185,548 bytes；24月原人口和／24平均、人口分子分母重算比例，直接24月彙整對年度和吻合，無S0–S3重複，糖廍／公館保留；精確讀回及重現通過，人工驗收待完成。 | `3b02fb7b338b59f2552972ccb98efa0d723e525826b301cdda021efa9ddd4e50` |
| Unit2.4 B1 Pooled schema | metadata | [JSON](data/processed/taipei_dataset_b1_pooled_schema.json) | [獨立說明](data/processed/taipei_dataset_b1_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_b1.ipynb) | 2026-11-26：24,503 bytes；46欄完整字典、24月／pooled人口存量和及獨立有效月份、來源／鍵交付與固定面積契約；獨立讀回通過。 | `63f46e1ae0cba9c19549ee5f8b9ad39084a22f5d2d738b62567b1b3f5e86f340` |
| Unit2.5 Dataset B2 | supplementary_external_zoning | [CSV](data/processed/taipei_dataset_b2.csv) | [獨立說明](data/processed/taipei_dataset_b2_documentation.ipynb)；[schema](data/processed/taipei_dataset_b2_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb) | 2026-11-27：770,517 bytes；456×127、共同原里面積、五observed／條件式區間、Q聯集／品質／數值旗標，全部456里及糖廍／公館保留；單一快照補充，非完整分區；精確讀回及重現通過，人工驗收待完成。 | `1af7ce133e62a1188e8755a1e4e7bc55db8b89d639f089f1c75319c8a9ee0269` |
| Unit2.5 Dataset B2 schema | metadata | [JSON](data/processed/taipei_dataset_b2_schema.json) | [獨立說明](data/processed/taipei_dataset_b2_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb) | 2026-11-27：49,833 bytes；127欄型態／定義／單位／來源／缺失、CSV契約、25來源／helper與12僅交付鍵hash、CRS／修復／方案B／區間及精度規格，獨立讀回通過。 | `d5857362444df6bea1f606330d0363d792cc1a7f56812c9bb4917ce1b5e3a102` |
| Unit2.5 urban zoning crosswalk v2 | processing_support_zoning_classification | [CSV](data/processed/urban_zoning_crosswalk_v2.csv) | [獨立說明](data/processed/urban_zoning_crosswalk_v2_documentation.ipynb)；[schema](data/processed/urban_zoning_crosswalk_v2_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb) | 2026-11-27：139,463 bytes；296×21，五欄唯一，指定2鍵3圖徵改mixed_special_use，其餘294原欄及原證據狀態保留，v1未改；分類支援非第二份B2，精確讀回與重現通過。 | `3af29de364a10cd135252b9851ce6bbb74586ab47d5c5d68ade036e4a2960583` |
| Unit2.5 urban zoning crosswalk v2 schema | metadata | [JSON](data/processed/urban_zoning_crosswalk_v2_schema.json) | [獨立說明](data/processed/urban_zoning_crosswalk_v2_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb) | 2026-11-27：18,290 bytes；21欄型態／定義／單位／來源／缺失、CSV契約、25來源／helper與12僅交付鍵hash、CRS／修復／方案B／區間及精度規格，獨立讀回通過。 | `5925bf3b77fd129bfd1e7eb4aaf765596b4d26fe0228b1c34f3a9935f9711a5f` |

| Unit2.6 Dataset B3 | external_environment_transportation | [CSV](data/processed/taipei_dataset_b3.csv) | [獨立說明](data/processed/taipei_dataset_b3_documentation.ipynb)；[schema](data/processed/taipei_dataset_b3_schema.json) | [處理Notebook](data/code/prepare_taipei_dataset_b3.ipynb)；[helper](data/code/unit26_transportation_support.py) | 2026-11-27：717,179 bytes；456×113，固定原里面積／七候選＋敏感度／零NA／來源時點與品質，456里完整保留；分項Ready with explicit assumptions或Partially ready，非完整普查／暴露；兩次最終版重現與精確讀回通過，人工驗收待完成。 | `36d6f42a86a54ba39552c611332c5185c89a3740e14f5e9e0268158ec8d9debe` |
| Unit2.6 Dataset B3 schema | metadata | [JSON](data/processed/taipei_dataset_b3_schema.json) | [獨立說明](data/processed/taipei_dataset_b3_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_dataset_b3.ipynb)；[helper](data/code/unit26_transportation_support.py) | 2026-11-27：105,713 bytes；113欄完整型態／定義／單位／來源／缺失，29來源／helper及14交付鍵hash、CRS／時間／道路分類／Readiness Matrix／Blocked理由／數值精度，獨立讀回與最終版重現通過。 | `440f6020e336990071a3492eba2f42ea36229f11948a8ea14f59427c9e25b8bf` |
| Unit2.7 Final Analytical Annual | final_analysis_annual | [CSV](data/processed/taipei_final_analytical_annual.csv) | [獨立說明](data/processed/taipei_final_analytical_annual_documentation.ipynb)；[schema](data/processed/taipei_final_analytical_annual_schema.json)；[Registry](data/processed/taipei_feature_registry.json) | [主處理](data/code/prepare_taipei_final_analytical_datasets.ipynb)；[helper](data/code/unit27_integration_support.py) | 2026-11-27：18,638,817 bytes；3648×490，specification＋village_id＋year唯一，完整456里×2年×4規格、S0為912列；全部來源保留欄逐值／dtype／NA忠實，五輸出兩次乾淨kernel重現、saved-file讀回通過。人工驗收待完成，非已選模型樣本。 | `b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6` |
| Unit2.7 Final Annual schema | metadata | [JSON](data/processed/taipei_final_analytical_annual_schema.json) | [獨立說明](data/processed/taipei_final_analytical_annual_documentation.ipynb) | [主處理](data/code/prepare_taipei_final_analytical_datasets.ipynb)；[helper](data/code/unit27_integration_support.py) | 2026-11-27：2,201,275 bytes；490欄來源／定義／unit／dtype／NA／角色／時間地理、50來源綁定、九input manifest、merge cardinality、Registry SHA及限制；獨立讀回與重現通過。 | `06c3979a676d6124a4fa2db8d7e0cea8129ccec1211947d15750408ee952d8ca` |
| Unit2.7 Final Analytical Pooled | final_analysis_pooled | [CSV](data/processed/taipei_final_analytical_pooled.csv) | [獨立說明](data/processed/taipei_final_analytical_pooled_documentation.ipynb)；[schema](data/processed/taipei_final_analytical_pooled_schema.json)；[Registry](data/processed/taipei_feature_registry.json) | [主處理](data/code/prepare_taipei_final_analytical_datasets.ipynb)；[helper](data/code/unit27_integration_support.py) | 2026-11-27：9,436,147 bytes；1824×490，specification＋village_id唯一，四規格各456里、S0主研究候選骨架456列；保留原pooled分子分母與24月人口、固定快照品質；逐值／dtype／NA、重現及獨立讀回通過，人工驗收待完成。 | `ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2` |
| Unit2.7 Final Pooled schema | metadata | [JSON](data/processed/taipei_final_analytical_pooled_schema.json) | [獨立說明](data/processed/taipei_final_analytical_pooled_documentation.ipynb) | [主處理](data/code/prepare_taipei_final_analytical_datasets.ipynb)；[helper](data/code/unit27_integration_support.py) | 2026-11-27：2,201,600 bytes；490欄來源／定義／unit／dtype／NA／角色與pooled variant、50來源綁定、九input manifest、主鍵／merge及Registry版本；原期間分母與限制保留，讀回及重現通過。 | `471c04ca171adc5d49e2a2647460b9d3e896acb1a5088ccccb86bfe5ea95227e` |
| Unit2.7 Feature Registry | metadata_feature_use_contract | [JSON](data/processed/taipei_feature_registry.json) | [獨立說明](data/processed/taipei_feature_registry_documentation.ipynb)；[Annual說明](data/processed/taipei_final_analytical_annual_documentation.ipynb)／[Pooled說明](data/processed/taipei_final_analytical_pooled_documentation.ipynb) | [主處理](data/code/prepare_taipei_final_analytical_datasets.ipynb)；[helper](data/code/unit27_integration_support.py) | 2026-11-27：3,213,528 bytes；494個欄位聯集條目、十角色、A1/A2及環境／負擔／敏感度集合、Blocked、readiness、時間隔離、來源版本與17項Chapter2交付清單；兩Final schema逐欄互核及兩次重現通過。非第三份分析CSV，人工驗收待完成。 | `57c36e5572be721de86dabe992be2a0e0828893bab493c6ae104884cd062309c` |
| Unit 3.6 轉換特徵 | candidate_analysis | [資料](finding/assets/taipei_preprocessing_candidate_selection/candidate_feature_matrices.csv.gz) | [輸出契約](finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json)、[完成報告](report/taipei-preprocessing-candidate-completion.md) | [Notebook](finding/taipei_preprocessing_candidate_selection.ipynb) | 2026-11-30：293,973 列；matrix_key、里碼、特徵唯一；固定順序、浮點值、參數鏈及重現通過。待人工審查。 | `064c61d309f1f21fc7642017885114aa4b6ba54dadfd76b5ca5d64e7a2ec880a` |
| Unit 3.6 完整資格 | candidate_eligibility | [資料](finding/assets/taipei_preprocessing_candidate_selection/candidate_sample_eligibility.csv) | [輸出契約](finding/assets/taipei_preprocessing_candidate_selection/candidate_pipeline_registry.json)、[完成報告](report/taipei-preprocessing-candidate-completion.md) | [Notebook](finding/taipei_preprocessing_candidate_selection.ipynb) | 2026-11-30：36,480 列；每矩陣 456 里；原分母、排除原因及年度凍結核對通過。待人工審查。 | `329e0def610e077e9814877e812488ac465824e6e29d8422db0185a39a0aad56` |
| Unit 4.1 基準群組指派 | baseline_model_output | [CSV](finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_assignments.csv) | [模型契約](finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json)、[完成報告](report/taipei-clustering-model-design-baseline-completion.md) | [Notebook](finding/taipei_clustering_model_design_baseline.ipynb) | 2026-11-30：3,648 列、model_id＋village_id 唯一；8 組各 456 里，最近中心及固定重擬核對通過。原始標籤與低分母旗標只供基準。 | `fc93e648d5065fb685dc4e63767aa153f581cc0986122d36f988e46eb570c6b2` |
| Unit 4.2 群數候選指派 | candidate_model_output | [CSV.gz](finding/assets/taipei_k_selection_cluster_validation/k_search_cluster_assignments.csv.gz) | [模型索引](finding/assets/taipei_k_selection_cluster_validation/k_search_model_registry.json)、[完成報告](report/taipei-k-selection-cluster-validation-completion.md) | [Notebook](finding/taipei_k_selection_cluster_validation.ipynb) | 2026-11-30：32 組模型、14,592 列、model_id＋village_id 唯一，八組 K=2 重用、24 組固定配置擬合。 | `af3f762cf634f1bac3846394fc2debbf56e3572e277426a7e14535837748b21c` |
| Unit 4.3 分群穩定性 | candidate_stability_output | [摘要](finding/assets/taipei_cluster_stability_algorithm_comparison/stability_summary_tables.json) | [重現與逐檔指紋](finding/assets/taipei_cluster_stability_algorithm_comparison/stability_reproducibility.json)、[完成報告](report/taipei-cluster-stability-algorithm-comparison-completion.md) | [Notebook](finding/taipei_cluster_stability_algorithm_comparison.ipynb) | 2026-11-30：2,210 個實驗、898,560 筆指派分路線交付，重抽樣用描述性分布。 | `c9bbec2fdd1ef5bca2a0ccd29bd1af86452e7e12a15140ab2b120048f0ffa980` |
| Unit 4.4 群組事故輪廓 | candidate_profile_output | [CSV.gz](finding/assets/taipei_cluster_profiling_interpretation/cluster_village_profiles.csv.gz) | [輪廓契約](finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_registry.json)、[驗證](finding/assets/taipei_cluster_profiling_interpretation/cluster_profiling_reproducibility.json)、[完成報告](report/taipei-cluster-profiling-interpretation-completion.md) | [Notebook](finding/taipei_cluster_profiling_interpretation.ipynb) | 2026-11-30：4,560 里×模型列，39 群，原模型標籤、八比例／分子分母、平滑及品質可追溯。 | `a9bafa389ec1802ca9442a2659e8a05bb52aac15ed15c038c0783bb0438900f2` |

路徑與連結相對於本專案根目錄。Role 記錄 raw／analysis／train／test 或已確認用途；Verification 說明實際執行的檢查、日期與限制，未完成時明列 pending／failed。SHA-256 由實際檔案計算。外部整理檔沒有產生程式可記 not available；原始來源可記 not applicable (source)。

2026-10-16 補充：raw CSV 與 PDF 雜湊均再次核對一致；原索引所列 `data/raw/taipei_2025_casualty_crashes_documentation.ipynb` 目前工作區不存在，保留歷史紀錄並標示文件缺失，不宣稱已檢閱該 Notebook。本次處理與分析的定義、檢查和結果記於新增三份 Notebook。上列 raw 舊紀錄中的「尚未計算夜間」為先前狀態，本次已在衍生資料中完成。

| Unit4.5 敏感度資格及指派 | sensitivity_assignment_output | [sensitivity_assignments.csv.gz](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_assignments.csv.gz) | [Registry](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_registry.json)、[獨立驗證](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_reproducibility.json) | [Notebook](finding/taipei_preprocessing_spatial_sensitivity.ipynb) | 2026-11-30：已序列化重開與公式核對；僅事故A及允許背景，不作外部比較；歷史Ward限制另列 | `9d4451e89aadf0620fcc3fc43c3b6e9010c9133fa26cc32838ab44a9e0896f27` |
| Unit4.5 逐里家族一致程度 | descriptive_method_consistency | [village_method_sensitivity.csv.gz](finding/assets/taipei_preprocessing_spatial_sensitivity/village_method_sensitivity.csv.gz) | [Registry](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_registry.json)、[獨立驗證](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_reproducibility.json) | [Notebook](finding/taipei_preprocessing_spatial_sensitivity.ipynb) | 2026-11-30：已序列化重開與公式核對；僅事故A及允許背景，不作外部比較；歷史Ward限制另列 | `4bda5bd30e727431738891e1c8458a47bdd1506e285bdd47f427fdc99fce68e0` |
| Unit4.5 矩陣與參數契約 | diagnostic_matrix_registry | [sensitivity_matrix_registry.json](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_matrix_registry.json) | [Registry](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_experiment_registry.json)、[獨立驗證](finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_reproducibility.json) | [Notebook](finding/taipei_preprocessing_spatial_sensitivity.ipynb) | 2026-11-30：已序列化重開與公式核對；僅事故A及允許背景，不作外部比較；歷史Ward限制另列 | `2ef4074d33db4a9ec4cbff12f25d06955fe56e49dd410c79e5593f14f5b065f5` |
| Unit4.6 固定年度指派 | frozen_model_assignment | [temporal_cluster_assignments.csv.gz](finding/assets/taipei_cross_year_temporal_stability/temporal_cluster_assignments.csv.gz) | [模型契約](finding/assets/taipei_cross_year_temporal_stability/temporal_model_registry.json)、[獨立核對](finding/assets/taipei_cross_year_temporal_stability/temporal_reproducibility.json) | [Notebook](finding/taipei_cross_year_temporal_stability.ipynb) | 2026-11-30：1,368列，序列化重開、主鍵／年度分母與資格核對；零fit，僅固定分類及配對描述 | `10a99f79d4a27384c84bb3e3d71920028d89b247c79352f379197c1760c87a35` |
| Unit4.6 年度資格 | annual_village_eligibility | [annual_sample_eligibility.csv](finding/assets/taipei_cross_year_temporal_stability/annual_sample_eligibility.csv) | [模型契約](finding/assets/taipei_cross_year_temporal_stability/temporal_model_registry.json)、[獨立核對](finding/assets/taipei_cross_year_temporal_stability/temporal_reproducibility.json) | [Notebook](finding/taipei_cross_year_temporal_stability.ipynb) | 2026-11-30：1,824列，序列化重開、主鍵／年度分母與資格核對；零fit，僅固定分類及配對描述 | `f515333c2f7b6a4a248773c4a7767f24e11acaf5881f53f18108d23d71615640` |
| Unit4.6 逐里年度特徵變動 | paired_descriptive_changes | [village_temporal_feature_changes.csv.gz](finding/assets/taipei_cross_year_temporal_stability/village_temporal_feature_changes.csv.gz) | [模型契約](finding/assets/taipei_cross_year_temporal_stability/temporal_model_registry.json)、[獨立核對](finding/assets/taipei_cross_year_temporal_stability/temporal_reproducibility.json) | [Notebook](finding/taipei_cross_year_temporal_stability.ipynb) | 2026-11-30：1,368列，序列化重開、主鍵／年度分母與資格核對；零fit，僅固定分類及配對描述 | `93f9d65feffe32be6cc199431fc2bb28425aef158ae089ffdc66c384fe2f62cc` |
| Unit4.7 Pooled建議群組 | pending_approval_fixed_cluster_labels | [final_pooled_cluster_assignments.csv](finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv) | [schema](finding/assets/taipei_final_cluster_selection_delivery/final_cluster_assignment_schema.json)、[驗證](finding/assets/taipei_final_cluster_selection_delivery/chapter4_reproducibility.json) | [Notebook](finding/taipei_final_cluster_selection_delivery.ipynb) | 2026-11-30：456列，主鍵／原標籤／輪廓／品質／地理獨立核對；零fit；學生於5.1以新附錄核准（舊pending檔保留）；無B/C數值 | `3ee2ecf2871e72f00659ccc61494fea0276e221c6a31710e6a95f8b3362184cf` |
| Unit4.7 年度固定群組 | frozen_temporal_assignment_delivery | [final_temporal_cluster_assignments.csv.gz](finding/assets/taipei_final_cluster_selection_delivery/final_temporal_cluster_assignments.csv.gz) | [schema](finding/assets/taipei_final_cluster_selection_delivery/final_cluster_assignment_schema.json)、[驗證](finding/assets/taipei_final_cluster_selection_delivery/chapter4_reproducibility.json) | [Notebook](finding/taipei_final_cluster_selection_delivery.ipynb) | 2026-11-30：1368列，主鍵／原標籤／輪廓／品質／地理獨立核對；零fit；學生於5.1以新附錄核准（舊pending檔保留）；無B/C數值 | `9cefaf86286fc4b87acfad539cde3ea4020af88e4079b35abaec2172607b09d5` |
| Unit5.1 逐里分群形成解釋 | fixed_model_assignment_explanations | [village_assignment_explanations.csv.gz](finding/assets/taipei_external_comparison_design_explainability/village_assignment_explanations.csv.gz) | [schema](finding/assets/taipei_external_comparison_design_explainability/village_assignment_explanation_schema.json)、[獨立驗證](finding/assets/taipei_external_comparison_design_explainability/unit51_reproducibility.json) | [Notebook](finding/taipei_external_comparison_design_explainability.ipynb) | 2026-11-30：456列、76欄、village_id唯一，3中心距離與8有符號貢獻核對；原標籤完全重現、0fit、無B/C數值 | `532c04278cf9fc71c00720f5f3f789aaee820141221fc4f7708771d2a2f0c27e` |
| Unit5.1A GMM後驗歸屬 | conditional_gaussian_responsibilities | [gmm_posterior_memberships.csv.gz](finding/assets/taipei_gmm_probabilistic_clustering/gmm_posterior_memberships.csv.gz) | [schema](finding/assets/taipei_gmm_probabilistic_clustering/gmm_membership_schema.json)、[驗證](finding/assets/taipei_gmm_probabilistic_clustering/unit51a_reproducibility.json) | [Notebook](finding/taipei_gmm_probabilistic_clustering.ipynb) | 2026-11-30：27360列，主鍵model_id＋village_id＋original_component_id、row sum／MAP／entropy核對；固定456里／20規格，K1NA；非真實標籤機率／事故比例，GMM待採用 | `20accff4248ef1e1bb91c39ccc2ec707607a2e04d933f232521124e8a3dd899f` |
| Unit5.1A GMM分類不確定性 | model_conditional_entropy_probability_margin | [gmm_classification_uncertainty.csv](finding/assets/taipei_gmm_probabilistic_clustering/gmm_classification_uncertainty.csv) | [schema](finding/assets/taipei_gmm_probabilistic_clustering/gmm_membership_schema.json)、[驗證](finding/assets/taipei_gmm_probabilistic_clustering/unit51a_reproducibility.json) | [Notebook](finding/taipei_gmm_probabilistic_clustering.ipynb) | 2026-11-30：9120列，主鍵model_id＋village_id、row sum／MAP／entropy核對；固定456里／20規格，K1NA；非真實標籤機率／事故比例，GMM待採用 | `a26a9c379e154704865fb75b93c9b9f9631ffbcd76eaf6166f513554347733a8` |
| Unit5.2 五核心外部比較 | fixed_finite_village_external_comparison | [unit52_analytical_dataset.csv](finding/assets/taipei_population_road_network_comparison/unit52_analytical_dataset.csv) | [schema](finding/assets/taipei_population_road_network_comparison/unit52_analytical_dataset_schema.json)、[獨立驗證](finding/assets/taipei_population_road_network_comparison/unit52_reproducibility.json) | [Notebook](finding/taipei_population_road_network_comparison.ipynb) | 2026-11-30：456里一對一／五欄逐變數資格／原KM labels／分母及原B1/B3公式／15＋5效果／Moran核對，無GMM外部或fit | `d4415c276a62b91a6ae3dfd9a10deeb485d95e05221295d00ef2b641382d6cac` |

### Unit5.3 新增交付索引

| Artifact | Role | File | Schema / validation | Notebook / report | Status / limitation | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| Unit5.3 補充外部分析骨架 | supplementary_external_observed | [456里CSV](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analytical_dataset.csv) | [schema](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analytical_dataset_schema.json)、[Registry](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_variable_registry.json) | [Notebook](finding/taipei_land_use_transportation_facilities_comparison.ipynb) | 2026-11-30：十補充、原labels/必要品質/原L-U，不含GMM/C；逐變數資格、零/NA保留 | `adcde19827b59e5e48d0ceb2cba7e379c2eebf2d745e43d7649f514e1f832f73` |
| Unit5.3 統計/辨識/地圖交付 | descriptive_supplementary_evidence | [資產manifest](finding/assets/taipei_land_use_transportation_facilities_comparison/delivery_manifest.json) | [獨立驗證](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_reproducibility.json)、[方法](finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_analysis_protocol.json) | [報告](report/taipei-land-use-transportation-facilities-comparison-completion.md) | 2026-11-30：30＋10效果、25群平均/20差異界限、18圖、15外部卡及5.4 metadata交接；Finding05候選、5.4未授權 | 逐檔bytes/SHA見manifest；自排除 |
| Unit5.3A `village_uncertainty_audit.csv` | isolated_feasibility_diagnostic | [CSV](finding/assets/taipei_land_use_data_enhancement_feasibility/village_uncertainty_audit.csv) | [正式Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)；[schema](finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | [原資料稽核](data/code/unit53a_land_use_audit_support.py)／[有限pilot](data/code/unit53a_land_use_candidate_pilot.py)／[界限helper](finding/taipei_land_use_data_enhancement_feasibility_support.py) | 2026-12-01：456列×160欄、882,919bytes；本地43獨立/24人工/12拒絕核對；隔離可行性資料，非正式新B2，C向量Blocked、人工待審查 | `487a175d46b6a357de9ba410db4871999885bc8e88e736dbb295cbf329841678` |
| Unit5.3A `limited_pilot_village_results.csv` | isolated_feasibility_diagnostic | [CSV](finding/assets/taipei_land_use_data_enhancement_feasibility/limited_pilot_village_results.csv) | [正式Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)；[schema](finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | [原資料稽核](data/code/unit53a_land_use_audit_support.py)／[有限pilot](data/code/unit53a_land_use_candidate_pilot.py)／[界限helper](finding/taipei_land_use_data_enhancement_feasibility_support.py) | 2026-12-01：456列×24欄、100,466bytes；本地43獨立/24人工/12拒絕核對；隔離可行性資料，非正式新B2，C向量Blocked、人工待審查 | `4c0e2681187b0692555f6afe270f2dbfaa5d843cd0d4d6552142237c144d35e7` |
| Unit5.3A `candidate_classification_dictionary.csv` | isolated_feasibility_diagnostic | [CSV](finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_classification_dictionary.csv) | [正式Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)；[schema](finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | [原資料稽核](data/code/unit53a_land_use_audit_support.py)／[有限pilot](data/code/unit53a_land_use_candidate_pilot.py)／[界限helper](finding/taipei_land_use_data_enhancement_feasibility_support.py) | 2026-12-01：296列×14欄、80,330bytes；本地43獨立/24人工/12拒絕核對；隔離可行性資料，非正式新B2，C向量Blocked、人工待審查 | `81340ca8670bd3de85bba15a9d24f5e1abf8215fe4ef1d8afa02ab40672d5c24` |
| Unit5.3A `feature_specific_uncertainty_and_bounds.csv` | isolated_feasibility_diagnostic | [CSV](finding/assets/taipei_land_use_data_enhancement_feasibility/feature_specific_uncertainty_and_bounds.csv) | [正式Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)；[schema](finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | [原資料稽核](data/code/unit53a_land_use_audit_support.py)／[有限pilot](data/code/unit53a_land_use_candidate_pilot.py)／[界限helper](finding/taipei_land_use_data_enhancement_feasibility_support.py) | 2026-12-01：2280列×12欄、421,096bytes；本地43獨立/24人工/12拒絕核對；隔離可行性資料，非正式新B2，C向量Blocked、人工待審查 | `4112ab6671112ee8ed1c798f0dce5c1fa3591c4341d31c02302cc2c8302b75b1` |
| Unit5.3A `candidate_identification_bounds.csv` | isolated_feasibility_diagnostic | [CSV](finding/assets/taipei_land_use_data_enhancement_feasibility/candidate_identification_bounds.csv) | [正式Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)；[schema](finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | [原資料稽核](data/code/unit53a_land_use_audit_support.py)／[有限pilot](data/code/unit53a_land_use_candidate_pilot.py)／[界限helper](finding/taipei_land_use_data_enhancement_feasibility_support.py) | 2026-12-01：20列×17欄、5,504bytes；本地43獨立/24人工/12拒絕核對；隔離可行性資料，非正式新B2，C向量Blocked、人工待審查 | `aa82327f78ecbd997c85c9c7730ffd7fe1638db40714024318c61ba98f9bc464` |
| Unit5.3A `identification_improvement_scenarios.csv` | hypothetical_scenario_not_observed | [CSV](finding/assets/taipei_land_use_data_enhancement_feasibility/identification_improvement_scenarios.csv) | [正式Notebook](finding/taipei_land_use_data_enhancement_feasibility.ipynb)；[schema](finding/assets/taipei_land_use_data_enhancement_feasibility/audit_artifact_schema.json) | [原資料稽核](data/code/unit53a_land_use_audit_support.py)／[有限pilot](data/code/unit53a_land_use_candidate_pilot.py)／[界限helper](finding/taipei_land_use_data_enhancement_feasibility_support.py) | 2026-12-01：120列×13欄、19,751bytes；本地43獨立/24人工/12拒絕核對；隔離可行性資料，非正式新B2，C向量Blocked、人工待審查 | `fa1e9cecf7ffa6dbc662d465907e50e18a3c4b263fa7af7a4d7b4dd079068502` |

## Key Contributions

**課程原則：所有 contribution 都必須由學生在 VS Code 自行 commit 並 push。** 各成員隨成果更新下表，每項貢獻一列，記錄誰、做了什麼，以及實際包含該成果的 commit 連結或 SHA。AI 可整理待提交紀錄，在學生操作後唯讀核對再回填。程式、資料處理、文件、提案及專案紀錄的修改都適用；外部成果須有已 commit 的說明或連結紀錄可追溯。

尚未 commit 的工作標示「待提交」，已有 reference 但尚未核對者標示「待核對」；兩者均不視為完成貢獻紀錄。檔案連結不能取代 commit reference。不要以 commit 次數或程式行數替代成果評估。

已核對的本地 commit 不等於已 push；在 reference 後註明「推送待核對」或經證實的「待 push」，遠端目標分支包含該 commit 的證據核對完成後才記「已推送並核對」。學生自行回報但未核對時註明來源。貢獻表回填後，由學生在下一次 commit／push 納入；reference 指向先前的成果 commit，不要求填該表更新自身的未來 hash。

姓名與貢獻歸屬須由學生提供或確認；資訊缺少時先詢問，未回答前保留待填，不以 commit 作者直接認定實際負責人。commit 用來核對成果紀錄，不取代學生確認的分工。

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助本地建立及執行[Unit 3.3](finding/taipei_feature_dependence_analysis.ipynb)，完成描述性依賴、冗餘、門檻、距離、十張圖及獨立驗證。[完成報告](report/taipei-feature-dependence-completion.md) 保留預定分工與人工審查待辦。 | 待提交（貢獻紀錄未完成） |
| 待人工驗收後記錄 | 2026-11-29 Unit 3.2 由 Codex 協助建立並執行[單變量 Notebook](finding/taipei_univariate_distribution_analysis.ipynb)，產生分布表及 14 圖，獨立核對主要數值並完成[交付報告](report/taipei-univariate-distribution-completion.md)。成員個別實際工作與審查待確認。 | 待提交（貢獻紀錄未完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-29 Unit3.1：Codex協助完成[分析稽核Notebook](finding/taipei_analytical_dataset_audit.ipynb)、[helper](finding/taipei_analytical_dataset_audit_support.py)、24份診斷表／七圖與[Completion Report](report/taipei-analytical-dataset-audit-completion.md)，核對五輸出、比例與候選資格，兩次乾淨kernel重現，更新PROJECT現行脈絡。預定DA詹明翰、DE謝子詮、PM曾翊涵的實際工作／人工審查未推定，不因Chapter2 Push回報填寫本次貢獻或回改既有共同作者。 | 待提交（貢獻紀錄未完成；成員實際工作／人工驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-27 Chapter2交付修訂：Codex協助建立[14成員事實性manifest](data/raw/unit17_supplementary_source_evidence_manifest.json)及[來源清單說明](data/raw/unit17_supplementary_source_evidence_manifest_documentation.ipynb)、[Analysis-only工具](data/code/validate_taipei_analysis_ready.py)，完成兩種缺ZIP隔離情境、三說明成功／缺直接依賴失敗紀錄、113項固定依賴與47 tracked來源核對、有限散布檢查、75項pending及100條attributes建議，更新PROJECT政策與索引。預定PM曾翊涵／DE謝子詮／DA詹明翰的實際工作、交付確認及人工驗收未推定；原件及既有成果不改，未開始Chapter3、未代作Git寫入。 | 待提交（貢獻紀錄未完成；成員實際工作、DE交付／DA驗收／PM審查待完成） |
| 待確認 | 評估同儕對類別變數與 PCA 的建議，核對夜間樣本類別數並局部修訂 [Project Proposal](report/taipei-nighttime-unlit-crash-proposal.md) 的方法與限制；實際負責成員待確認。 | 待提交（貢獻紀錄未完成） |
| 謝子詮 | 提供 [臺北市 114 年死傷交通事故原始資料](data/raw/114年-臺北市死傷交通事故明細.csv)與[事故對照表](data/raw/事故對照表.pdf)，並建立及核對 [原始資料說明 Notebook](data/raw/taipei_2025_casualty_crashes_documentation.ipynb)。 | 待提交（貢獻紀錄未完成） |
| 詹明翰 | 在 Codex 協助下製作並執行 [樣本、光線及夜間照明敘述性統計](finding/敘述性統計.ipynb)、[資料整理程式](data/code/prepare_descriptive_statistics.ipynb)及[衍生資料說明](data/processed/taipei_2025_descriptive_documentation.ipynb)，核對 PDF 代碼與日出日落定義，保存六份表格 CSV，更新本次資料索引。後續補充四份工作 Notebook 的步驟說明與結果解讀，將資料說明的七個類別摘要分表呈現並重新執行驗證。 補充Astral方法定義，依確認改採全年最早日出／最晚日落固定時段並同步重跑三份Notebook及表格。 新增3×2照明與日夜交叉分析、不同分母比例及三份表格CSV，已重跑正式分析並核對原始代碼與缺值排除。 整合全部資料說明與七張類別摘要至正式finding，加入目錄、分章表格、簡報重點與CSV索引，已從乾淨kernel執行且既有九份表格及資料版本不變。 將文件重編為連續八節，移除重複表1/2與CSV及製作階段敘述，將交叉分析、夜間比較、敏感度及解讀融入各節，重跑後資料與保留八份CSV數值不變。 另依確認規則製作並執行[夜間事故分群資料整理](data/code/prepare_nighttime_clustering_data.ipynb)與[三份輸出資料說明](data/processed/taipei_2025_nighttime_clustering_documentation.ipynb)，建立正式輸入、一般 one-hot 及類別區塊加權矩陣並完成重新讀檔驗證。 完成並執行[夜間事故 PCA 與分群比較](finding/夜間事故PCA與分群比較.ipynb)，比較兩種矩陣的PCA、K=2至K=6 K-means、跨種子穩定性、Ward抽樣與跨矩陣一致度，產出候選群數及支援圖表。 完成並執行[K=5群組profile與照明比較](finding/夜間事故五群profile與照明比較.ipynb)，建立五群命名與profile，檢查區塊加權敏感度，並計算照明三分類、死亡比例、Wilson信賴區間及照明卡方關聯。 | 待提交（貢獻紀錄未完成） |
| 待確認 | 確認六週研究改採 PCA、階層式分群輔助選群及 k-means 的事故情境 segmentation，並修訂 [Project Proposal](report/taipei-nighttime-unlit-crash-proposal.md)及專案研究脈絡。實際負責成員待學生確認。 | 待提交（貢獻紀錄未完成） |
| 待確認 | 2026-11-25 Unit 0.3：依學生已審查的 Unit 0.1、0.2 及本次決策更新 [PROJECT.md](PROJECT.md)，記錄新行政里研究的題目、RQ、確立設定、候選特徵／方法、資料限制及單元規劃，保留舊夜間研究與索引；僅完成文件維護，無新正式資料處理或分析。本次實際負責成員待學生確認，不由舊對話或 Git 作者推定。 | 待提交（貢獻紀錄未完成） |
| 待確認 | 2026-11-25 Unit 0.4：建立獨立 Python 3.12 環境，安裝及驗證所需套件、GIS／分群／統計／繪圖、原始資料唯讀讀取及專用 kernel 的最小 Notebook；保存[環境文件](data/code/urban_crash_environment.md)、[依賴清單](data/code/urban_crash_requirements.txt)、[驗證程式](data/code/validate_urban_crash_environment.py)與[結果](data/code/urban_crash_environment_validation.json)，更新本文件；未執行正式研究分析。實際負責成員待學生確認，未自行改寫作者或分工。 | 待提交（貢獻紀錄未完成） |
| 詹明翰、謝子詮、曾翊涵 | 2026-11-25 Unit 0.5：依學生本次確認共同完成[事故與PDF說明](data/raw/taipei_2024_2025_crashes_raw_documentation.ipynb)、[人口說明](data/raw/taipei_population_age_raw_documentation.ipynb)、[里界說明](data/raw/taipei_village_boundaries_raw_documentation.ipynb)及[都市計畫說明](data/raw/taipei_urban_planning_raw_documentation.ipynb)，保存31個code cells的乾淨kernel實際輸出、15個原始檔hash與唯讀診斷，更新本文件／逐檔索引；未執行正式清理或研究分析。共同貢獻不推定個別分工，未追溯改寫先前單元歸屬。 | 待提交（貢獻紀錄未完成） |
| 詹明翰、謝子詮、曾翊涵 | 2026-11-26 Unit 1.1：共同完成[跨年度事故驗證Notebook](data/code/taipei_2024_2025_crash_validation.ipynb)及PROJECT.md狀態／索引更新，保存11個乾淨kernel code cells實際輸出；覆蓋49列schema、官方碼表、全欄品質、座標來源、Dataset A／C候選定義、20條規則及獨立有效分母／樣本影響。未正式清理／跨年合併、歸里或建模；沿用學生明確共同作者，不推定個別分工。 | 待提交（貢獻紀錄未完成） |
| 詹明翰、謝子詮、曾翊涵 | 2026-11-26 Unit 1.2：沿用已確認共同作者，完成[里界品質驗證Notebook](data/code/taipei_village_boundary_validation.ipynb)，保存11個乾淨kernel code cells、拓樸／面積完整診斷、八種合成配對情境及七張圖；更新PROJECT.md的Unit 1.1審查決策、里界結果／限制及文件索引。未修復圖資、指定事故CRS或正式歸里，不推定個別分工。 | 待提交（貢獻紀錄未完成） |
| 詹明翰、謝子詮、曾翊涵 | 2026-11-26 Unit 1.3：沿用已確認共同作者，完成[人口驗證／crosswalk處理](data/code/taipei_population_validation.ipynb)、[crosswalk與獨立說明](data/processed/village_crosswalk_documentation.ipynb)及[新增官方碼表證據包說明](data/raw/unit13_official_code_evidence_documentation.ipynb)，三個乾淨kernel共17 code cells實際執行；驗證24月人口、455精確＋1暫定對照及記憶體年度／兩年規則，更新PROJECT.md的Unit 1.2審查決策、B1定義／限制及來源與資料索引。未輸出年度人口或進行事故歸里，不推定個別分工。 | 待提交（貢獻紀錄未完成） |
| 詹明翰、謝子詮、曾翊涵 | 2026-11-26 Unit 1.4：沿用共同作者，完成[都市計畫來源／CRS驗證](data/code/taipei_urban_planning_crs_validation.ipynb)及[官方原始證據包說明](data/raw/unit14_urban_planning_evidence_documentation.ipynb)，兩個乾淨kernel共15 code cells、四圖，核對六配套bytes、來源版本、候選轉換與3個共同面輪廓；PROJECT.md記錄面B／點C、時間限制及糖廍最新Revision。未重跑1.3或改crosswalk，未修復／分類／算面積／Overlay／輸出processed GIS，不推定個別分工。 | 待提交（貢獻紀錄未完成） |
| 詹明翰、謝子詮、曾翊涵 | 2026-11-26 Unit 1.5：沿用共同作者，完成[幾何／分類驗證](data/code/taipei_urban_planning_geometry_validation.ipynb)、[296鍵crosswalk及獨立說明](data/processed/urban_zoning_crosswalk_documentation.ipynb)、[新官方分類證據說明](data/raw/unit15_zoning_classification_evidence_documentation.ipynb)，三個乾淨kernel共21 code cells、六張診斷圖；PROJECT.md記錄Unit 1.4通過、B級工作CRS、固定快照、記憶體修復／索引重疊／全市覆蓋與待審B2規則。未改原資料或舊Notebook、未輸出修復GIS或逐里B2，不推定個別分工。 | 待提交（貢獻紀錄未完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-26 Unit 1.6本地成果：[整合準備審查](data/code/taipei_data_integration_readiness.ipynb)15個乾淨kernel code cells／六圖，PROJECT.md記錄正式PM曾翊涵、DE謝子詮、DA詹明翰、任務分配、採用政策及readiness。學生明確確認本輪目前僅Codex協助執行，成員驗收與審查尚待完成，故不將職務或保留的共同作者視為三人已完成之個別貢獻；實際修改／驗收／審查及支持commit待後續據實補錄，不回溯改既有作者／紀錄。 | 待提交（貢獻紀錄未完成；成員實際工作待完成） |

| 待成員實際執行／驗收後記錄 | 2026-11-26 Unit1.7：Codex協助完成12補充原檔盤點、九家族raw說明＋來源證據包說明、事故／里界與B3兩主驗證，共12個乾淨kernel Notebook／78個code cells／5個PNG；更新PROJECT索引及候選政策／readiness／Chapter2順序。DE謝子詮／DA詹明翰／PM曾翊涵為預定職務，保留共同作者不等於已完成個別貢獻；無成員完成、DA驗收或PM通過證據，待實際審查交付與本人Git紀錄據實補錄。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-26 Unit2.1：Codex協助完成[處理](data/code/prepare_taipei_crashes_2024_2025.ipynb)、[正式45,130×191事故CSV](data/processed/taipei_crashes_2024_2025_standardized.csv)、[schema／字典](data/processed/taipei_crashes_2024_2025_standardized_schema.json)及[獨立說明](data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb)，兩個乾淨kernel共15 code cells；更新工作規格、資料索引、品質及2.2交接。DE謝子詮、DA詹明翰、PM曾翊涵為預定職務，未取得成員實際完成、DA驗收或PM審查證據；不追溯改作者或其他貢獻，待本人實際工作及Git紀錄後據實補錄。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-26 Unit2.2：Codex協助完成[處理](data/code/prepare_taipei_village_base_and_crash_spatial_assignment.ipynb)、[helper](data/code/unit22_spatial_support.py)、[456×41里基礎](data/processed/taipei_village_base.csv)及[schema](data/processed/taipei_village_base_schema.json)／[獨立說明](data/processed/taipei_village_base_documentation.ipynb)、[45,130×91配對表](data/processed/taipei_crash_spatial_assignment_2024_2025.csv)及[schema](data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json)／[獨立說明](data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb)，三Notebook共26 code cells／4組診斷圖、第二次主處理四輸出hash相同；更新PROJECT索引與交接。DE謝子詮、DA詹明翰、PM曾翊涵為預定職務，實際成員修改、交付確認及DA／PM驗收待完成，不以共同作者推定工作，未代作Git提交。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-26 Unit2.3：Codex協助完成[A／C處理Notebook](data/code/prepare_taipei_dataset_a_and_c.ipynb)、[helper](data/code/unit23_feature_support.py)、[A年度](data/processed/taipei_dataset_a_annual.csv)／[A合併](data/processed/taipei_dataset_a_pooled.csv)／[C年度](data/processed/taipei_dataset_c_annual.csv)／[C合併](data/processed/taipei_dataset_c_pooled.csv)及各schema／獨立說明，五Notebook共42 code cells與四組診斷圖，兩次最終版主流程八輸出hash一致；更新PROJECT資料索引、分母／NA／R20／密度與後續交接。共同作者保留三人，不推定預定DE謝子詮、DA詹明翰或PM曾翊涵已實際完成交付或審查；本人實際工作、人工驗收及Git證據待據實補錄。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-26 Unit2.4：Codex協助完成[B1人口處理](data/code/prepare_taipei_dataset_b1.ipynb)、[helper](data/code/unit24_population_support.py)、[Annual](data/processed/taipei_dataset_b1_annual.csv)及[schema](data/processed/taipei_dataset_b1_annual_schema.json)／[獨立說明](data/processed/taipei_dataset_b1_annual_documentation.ipynb)、[Pooled](data/processed/taipei_dataset_b1_pooled.csv)及[schema](data/processed/taipei_dataset_b1_pooled_schema.json)／[獨立說明](data/processed/taipei_dataset_b1_pooled_documentation.ipynb)，三Notebook共26 code cells與三組診斷圖、兩次主流程四輸出hash一致；記錄原始月跳動、人口／面積／分母／交付限制及PROJECT索引。三位共同作者保留；DE謝子詮、DA詹明翰、PM曾翊涵為預定職務，實際成員修改、交付驗收、審查及Git證據待據實補錄。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-27 Unit2.5：Codex協助完成[處理Notebook](data/code/prepare_taipei_dataset_b2.ipynb)、[helper](data/code/unit25_zoning_support.py)、[B2](data/processed/taipei_dataset_b2.csv)與[schema](data/processed/taipei_dataset_b2_schema.json)／[獨立說明](data/processed/taipei_dataset_b2_documentation.ipynb)、[v2分類支援](data/processed/urban_zoning_crosswalk_v2.csv)與[schema](data/processed/urban_zoning_crosswalk_v2_schema.json)／[獨立說明](data/processed/urban_zoning_crosswalk_v2_documentation.ipynb)，三Notebook共28 code cells／五組圖、兩次主流程四輸出hash相同；完整不確定聯集、五類條件式區間、同政策分類影響、有限人口官方證據與PROJECT索引。保留共同作者三人，DE謝子詮、DA詹明翰、PM曾翊涵為預定職務，成員實際修改、交付確認、驗收及Git證據待據實補錄。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-27 Unit2.6：Codex協助完成[處理Notebook](data/code/prepare_taipei_dataset_b3.ipynb)、[helper](data/code/unit26_transportation_support.py)、[B3](data/processed/taipei_dataset_b3.csv)與[schema](data/processed/taipei_dataset_b3_schema.json)／[獨立說明](data/processed/taipei_dataset_b3_documentation.ipynb)，兩Notebook共22 code cells／六組圖，最終版主流程兩次獨立kernel的CSV／schema hash一致；分項品質、時間／單位、道路分類、Readiness／Blocked、唯讀鍵交付與PROJECT索引。共同作者維持三人；DE謝子詮、DA詹明翰、PM曾翊涵為預定職務，成員實際修改、交付確認、驗收、審查及本人Git證據待據實補錄。 | 待提交（成員實際工作、DA／PM驗收待完成） |
| 待成員實際執行／驗收後記錄 | 2026-11-27 Unit2.7：Codex協助完成[Final整合](data/code/prepare_taipei_final_analytical_datasets.ipynb)、[helper](data/code/unit27_integration_support.py)、[Annual](data/processed/taipei_final_analytical_annual.csv)／[Pooled](data/processed/taipei_final_analytical_pooled.csv)及兩schema／獨立說明、[Feature Registry](data/processed/taipei_feature_registry.json)及[獨立說明](data/processed/taipei_feature_registry_documentation.ipynb)，四Notebook共34 code cells／一組品質圖；主流程兩次乾淨kernel五輸出hash相同，所有來源保留欄逐值／dtype／NA、主鍵／合併／期間／特殊里／浮點容忍核對通過，更新PROJECT、17項Chapter2交付、Chapter3建議與只讀Git稽核。三位共同作者維持；DE謝子詮、DA詹明翰、PM曾翊涵為預定職務，成員實際修改、交付確認、人工驗收／審查及本人Git證據待據實補錄，未開始Chapter3。 | 待提交（成員實際工作、DE交付／DA驗收／PM審查待完成） |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助本地執行 [Unit 3.5](finding/taipei_low_count_proportion_estimation.ipynb)，完成比例估計、驗證及候選交接，[完成報告](report/taipei-low-count-proportion-completion.md) 保存結果及人工驗收待辦。 | `c0c20e7aba095b3bdea2de98975541a390d242e1`（本機已核對，遠端待核對；個別貢獻待確認） |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助本地執行 [Unit 3.6](finding/taipei_preprocessing_candidate_selection.ipynb)，交付前處理、凍結契約與獨立核驗。 [完成報告](report/taipei-preprocessing-candidate-completion.md) | `f2b78de78901aae8de8e37f413f0e34941ca179a`（本機已核對，遠端與個別貢獻待確認） |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助執行 [Unit 3.7](finding/taipei_eda_synthesis_and_clustering_readiness.ipynb)，綜整、候選 Finding、Chapter 4 計畫與準備驗證。 [完成報告](report/taipei-eda-synthesis-and-clustering-readiness-completion.md) | `f2b78de78901aae8de8e37f413f0e34941ca179a`（本機已核對，遠端與個別貢獻待確認） |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助執行 [Unit 4.1](finding/taipei_clustering_model_design_baseline.ipynb)，完成核准契約、八組基準、獨立重擬與 4.2 交接。[完成報告](report/taipei-clustering-model-design-baseline-completion.md) | 待提交（貢獻紀錄未完成） |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助編寫、擬合、驗證及呈現 [Unit 4.2](finding/taipei_k_selection_cluster_validation.ipynb)，[完成報告](report/taipei-k-selection-cluster-validation-completion.md)。各成員實際工作及審查待確認。 | 待提交（貢獻紀錄未完成） |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助 [Unit 4.3](finding/taipei_cluster_stability_algorithm_comparison.ipynb) 擬合、執行、驗證與製圖。[完成報告](report/taipei-cluster-stability-algorithm-comparison-completion.md)。人工成果及審查待登錄。 | 待學生提交與實際貢獻核對 |
| 待人工驗收後記錄 | 2026-11-30 Codex 協助 [Unit 4.4](finding/taipei_cluster_profiling_interpretation.ipynb) 的輪廓、研究架構、地圖與核驗。[完成報告](report/taipei-cluster-profiling-interpretation-completion.md)。人工工作待據實確認。 | `0bf430a23c8275a091fe1660a8d941bf660045af`（本機成果已核對；即時遠端、人工貢獻及審查待確認） |
| 待人工驗收後記錄 | 2026-11-30 Codex協助[Unit4.5](finding/taipei_preprocessing_spatial_sensitivity.ipynb)固定K敏感度、矩陣、地圖、歷史對齊補充及獨立驗證。[完成報告](report/taipei-preprocessing-spatial-sensitivity-completion.md)。成員人工貢獻／審查待據實確認。 | `0bf430a23c8275a091fe1660a8d941bf660045af`（本機成果已核對；即時遠端、人工貢獻及審查待確認） |
| 待人工驗收後記錄 | 2026-11-30 Codex協助[Unit4.6](finding/taipei_cross_year_temporal_stability.ipynb)固定年度指派、轉移／輪廓／距離、門檻與S1、19圖及獨立驗證。[完成報告](report/taipei-cross-year-temporal-stability-completion.md)。人工實際工作與審查待確認。 | `14578ccccef16bb04698bb5cd3daa71128d94ed8`（本機提交內容已核對，遠端待核對；人工歸屬待確認） |
| 待人工驗收後記錄 | 2026-11-30 Codex協助[Unit4.7](finding/taipei_final_cluster_selection_delivery.ipynb)證據整合、待核准模型／標籤／Findings、Chapter5規劃與獨立驗證、PROJECT紀錄。[報告](report/taipei-final-cluster-selection-delivery-completion.md)。成員人工實際工作與審查待確認。 | `14578ccccef16bb04698bb5cd3daa71128d94ed8`（本機提交內容已核對，遠端待核對；人工歸屬待確認） |
| 待人工驗收後據實登錄（DA／DE／PM為預定職務） | 2026-11-30 Codex協助[Unit5.1](finding/taipei_external_comparison_design_explainability.ipynb)最終核准登錄、Finding02／03正式交付、456里距離／有符號解釋、代表／邊界案例、圖表、外部方法規劃及獨立驗證。[報告](report/taipei-external-comparison-design-explainability-completion.md)。實際成員修改與本單元人工驗收待確認。 | `c0a59f45f34db5063d17086596824d15761fbcee`（本機內容核對，遠端與人工歸屬待確認） |
| 待人工驗收後據實登錄 | 2026-11-30 Codex協助[Unit5.1A](finding/taipei_gmm_probabilistic_clustering.ipynb)Framework2.1／GMM有限擬合／HardSoft／案例／穩定／敏感度／地圖／獨立驗證及方法交接。[報告](report/taipei-gmm-probabilistic-clustering-completion.md)。DA／DE／PM為預定職務，成員實際工作與本單元驗收待確認。 | `c0a59f45f34db5063d17086596824d15761fbcee`（本機內容核對，遠端與人工歸屬待確認） |
| 待人工驗收後據實登錄 | 2026-11-30 Codex協助[Unit5.2](finding/taipei_population_road_network_comparison.ipynb)核准版本解析、五核心B資料／完整描述與效果量／分布地圖／假說／獨立驗證及PROJECT交接。[報告](report/taipei-population-road-network-comparison-completion.md)。成員實際人工工作與驗收待確認。 | 待提交（貢獻紀錄未完成） |
| 待人工驗收後據實登錄 | 2026-11-30 Codex協助[Unit5.3](finding/taipei_land_use_transportation_facilities_comparison.ipynb)十補充品質/描述/原辨識界限/40效果/地圖/15外部卡/假說/獨立驗證及5.4 metadata交接。[報告](report/taipei-land-use-transportation-facilities-comparison-completion.md)。三作者保留，成員人工工作及5.3驗收待確認，不以職務/Git作者推定。 | 待提交（貢獻紀錄未完成） |
| 待確認（Codex協助技術，個別人工貢獻待確認） | [Unit5.3A稽核/有限GIS/來源與研究決策](report/taipei-land-use-data-enhancement-feasibility-completion.md) | 待提交（貢獻紀錄未完成） |

### Unit 5.3A Land Use Data Audit & Enhancement Feasibility — 2026-12-01

學生接受Unit5.3技術並授權本次稽核、免費合法候選及有限GIS；5.4暫緩。原面積加權65.137772%、等里75.594688%、Q93.622542km²。互斥未分類47.925497、未涵蓋24.868475、敏感20.825424km²，其他混合/微殘差另列。原296為複合鍵，無已確認大面積字典五類增益。

主計既有Unit1.4官方包重用，GradeB三面控制；公園第4次通盤檢討新取得，XML3826。主計/公園Q聯集78.767329km²為Tier2，不可算原五類辨識增益。36里條件主計增益0.315029km²；420里保持原資訊，20界限仍含0。候選檔只在ignoredtemp，無正式新B2/actualuse資料。

國土利用官方分類與取得管道核對；114批次僅臺北部分、456里逐片年未知。免費圖台不代表自由向量；學術WFS/API需申請、SHP付費，未申請或購買。八actual_use_*候選、固定J=9混合度契約，完整性/年份/研究與散布權利待確認；C向量GIS Blocked。

建議目前維持A正式基準、Pending取得/年份/權利必要資訊；B/C/B+C均未正式採用。四權重均不補償缺資料條件，NA不補3、不排名不完整分數。新增資料品質不保證增加群差；不是找漂亮結果。

609必要expected與975前序檔保持，PROJECT唯一授權更新。原模型/名稱/Findings01–04/候選05、GMM OptionC、來源ZIP授權、ModeA/B、Ward/年度限制保持。Notebook乾淨執行/18圖/獨立集合與數值/24人工/12拒絕案例；局部原GIS重建非FullModeB/跨機器。main/HEAD/cache c0a59f45...、stage空；5.2/5.3/5.3A待學生自行提交。個別人工貢獻/教授全組驗收未確認。停止5.3A，5.3B/5.3C/5.4/Chapter6=False；僅決策交接，沒有正式後續執行計畫。

### Chapter 5 Overnight Batch — Units5.4/5.5/5.6 Final Review, 2026-12-01

學生明示授權依序執行5.4→技術Gate54→5.5→技術Gate55→5.6→Gate56→FinalReview→STOP，單元間無需人工再核准；這不等於最終研究或教師／全組驗收已完成。已接受5.3A技術及限制，原B2保留；敏感幾何與國家公園變數僅未來候選，未新取土地來源、申請、付款或啟動5.3B/5.3C。

5.4四C及完整12＋4比較：兩年44,212件、受傷觀測58,663人次、有效受傷事故44,211件。原群1等里事故／受傷／年化面積密度mean最高；但群總事故/(2×群總面積)群0=99.823高於群1=93.802，須分開estimand。每事故受傷差較弱，A/C同事故來源，均非暴露校正風險，死亡口徑分開。

5.5原76比較全部重算一致；34事前規格展開118case，2,652行含262未定義結果附原因。可靠性、T5/T10、12區LODO、區內每群有效N≥5、原S1 labels與量測分解、R20、P1/P99、原B2覆蓋與界限、路寬品質及三原權重完整。區內N支持與零變異SMD可定義分開；全市方向多保持，但區內異質不能視為空間混雜已控制。R20明確True10排除，Unknown418保留。

5.6原A8 raw／smoothed／事故分母加權、中心／距離／margin及分類可靠性保持；三主群與兩對照卡、全部19變數／76比較、七里九角色、原H5-1–6與教師五層回答整合。原B2全部20差界限含0；5.3A 36里0.315029km²不是全市增益上界。MRT2026、來源年份、GMM OptionC及RouteB年度限制保留，不將B-M04年度結果移植M03。

Findings01–04原核准文字／限制保留，05環境與06負擔為附限制最終候選，approved=False。Chapter5最終人工驗收Pending；Chapter6保留原五核心，12問題與方法候選僅設計交接，design／execution／fitting／inference均False。未計相關係數、迴歸或推論。

| Unit | Primary Owner（預定） | Collaborator（預定） | Reviewer（預定） | Actual Contribution／驗收 |
| --- | --- | --- | --- | --- |
| 5.4 Accident Burden | 詹明翰 DA | 謝子詮 DE | 曾翊涵 PM | Codex協助程式／統計／圖／驗證；個別人工工作及教授全組驗收未確認 |
| 5.5 External Robustness | 詹明翰 DA | 謝子詮 DE | 曾翊涵 PM | 同上；不以職務或Git作者推定人工完成 |
| 5.6 External Profiles & Findings | 詹明翰 DA | 謝子詮 DE | 曾翊涵 PM | 同上；Findings05/06及最終研究決策待學生 |

| Artifact | Current delivery |
| --- | --- |
| 5.4 Notebook / report | [Notebook](finding/taipei_accident_burden_comparison.ipynb)；[完成報告](report/taipei-accident-burden-comparison-completion.md)；[manifest](finding/assets/taipei_accident_burden_comparison/delivery_manifest.json) |
| 5.5 Notebook / report | [Notebook](finding/taipei_external_comparison_robustness.ipynb)；[完成報告](report/taipei-external-comparison-robustness-completion.md)；[manifest](finding/assets/taipei_external_comparison_robustness/delivery_manifest.json) |
| 5.6 Notebook / report | [Notebook](finding/taipei_external_profiles_research_findings.ipynb)；[完成報告](report/taipei-external-profiles-research-findings-completion.md)；[manifest](finding/assets/taipei_external_profiles_research_findings/delivery_manifest.json) |
| Chapter5 Final Review | [總報告與14表／28問](report/taipei-chapter5-overnight-completion.md)；[主checkpoint／log／方法](finding/assets/taipei_chapter5_overnight_execution/overnight_checkpoint_manifest.json) |
| Finding05 / Finding06 | [05最終候選](finding/assets/taipei_external_profiles_research_findings/research_finding_05_final_candidate.json)；[06最終候選](finding/assets/taipei_external_profiles_research_findings/research_finding_06_final_candidate.json) |
| Chapter6 design only | [待核准交接](finding/assets/taipei_external_profiles_research_findings/chapter6_research_design_handoff.json)；無Chapter6實際分析 |

15/22/25項技術閘門、三Notebook乾淨DSSI kernel、獨立數值／整合核對與24人工情境通過；fit0，無套件安裝／環境改動／HTML。689歷史expected與1,056起始前序檔保護，並逐單元凍結新成果。ModeA與原固定ZIP／來源授權依賴保留，FullModeB／跨機器未驗證。Git main、HEAD/cached origin仍c0a59f45f34db5063d17086596824d15761fbcee、stage空；原5.2/5.3/5.3A及本次成果皆待學生自行VS Code檢閱提交，未fetch或確認即時push。停止FinalReview，不自動開始Chapter6–9。



## Unit 5.7 — Clustering Design Reassessment（2026-12-01現行交接）

學生本次接受5.4–5.6技術成果作固定輸入，未代表Chapter5最終人工驗收。Phase1概念／預算與Phase2確切規格在fit前分階段凍結；只新增U57-T5/T24/C4/TC20×K2/3/4候選，12主＋12alpha0＋360subsample＋12年2024訓練=396fit、7920初始化。原五Chapter4模型、labels/名稱、中心、Scaler/先驗/權重不改；不重擬合原模型、原GIS或前序Chapter5。

原S0 44,212筆與共同碰撞/聯合44,197核對。新T5晨間06–09不覆寫原A1 07–09，碰撞未知不放Other；全分布和條件比例、分母、零/NA及T24/TC20稀疏保持。逐筆中介只存ignored `data/temp/unit57`，來源/hash與storage migration可供本機追溯，不公開複製原事故。

全部12主要模型完整輪廓、原生與共同空間、資訊損失、事件擾動/子樣本/年度/alpha0/N≥10/20，以及原M03/M04交叉保留。共同456里27模型（含12raw/兩歷史/K1解析）×9尺度243列；K2對M04、K3對M03，K4異K參考不宣稱優越。短名單事前規則各K2才讀B5＋C4，36新＋36歷史參考比較，沒有B2/額外B3或B↔事故相關迴歸。

研究建議為OptionF：分群降為次要描述工具，C4/T5可供解釋分布；正式狀態仍A保持。C4/T5較清楚但全部年度ARI約0.014–0.160、alpha0/10 ARI約0.019–0.536；時間/碰撞同K交叉ARI近0，單面向失去路口/另一面向資訊。E可提供互補但非預設勝者。原側撞/深夜里Pearson−0.210；原群0 joint側撞且深夜1.7475%接近邊際乘積1.7523%，不能以名稱解釋統一機制。沒有出行目的、交通暴露或因果證據。

正式交付：[分析Notebook](finding/taipei_clustering_design_reassessment.ipynb)、[Completion Report](report/taipei-clustering-design-reassessment-completion.md)、[完整成果與manifest](finding/assets/taipei_clustering_design_reassessment/delivery_manifest.json)、[人工決策交接](finding/assets/taipei_clustering_design_reassessment/unit57_student_decision_handoff.json)。分析33章/36 code cells/24內嵌PNG/0error；處理與兩資料文件亦乾淨執行，review fit0。獨立44項/24人工情境/15負向通過。Windows既有DSSI ACL流程執行kernel，沒有改ACL/環境/安裝套件/新資料或GIS；FullModeB/跨機器未驗證，原固定ZIP與權利依賴保持。

新主/對照模型、架構、改題目、Findings05/06及Chapter5最終人工驗收均待共同決策；原Findings01–04核准範圍/GMM OptionC保持。Chapter6只列設計問題，所有設計/方法/執行核准False。無5.3B/5.3C、TrackB實際分析、Chapter6–9、Git stage/commit/push/fetch/pull/reset/clean/分支操作。main/HEAD/cached origin仍c0a59f45f34db5063d17086596824d15761fbcee、stage空；即時遠端未驗證，學生自行檢閱提交。

### Unit5.7 Data Artifacts（沿原七欄；一資料檔一列）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| Unit5.7 unit57_village_feature_counts | analysis：候選特徵／日曆診斷，不是正式主模型或train/test副本 | [unit57_village_feature_counts.csv](data/processed/unit57_village_feature_counts.csv) | [獨立文件](data/processed/unit57_village_feature_counts_documentation.ipynb) | [處理Notebook](data/code/prepare_unit57_candidate_features.ipynb)／[feature helper](data/code/unit57_feature_preparation.py)／[calendar helper](data/code/unit57_calendar_summary.py) | 1368里期唯一鍵、完整分母/零NA、乾淨kernel及獨立核對；原source-row/來源限制保持 | `f6d03c19cd1379e81eb6365d003c50fa5ec875c44d251137b5a727480e6b538a` |
| Unit5.7 unit57_calendar_observation_summary | analysis：候選特徵／日曆診斷，不是正式主模型或train/test副本 | [unit57_calendar_observation_summary.csv](data/processed/unit57_calendar_observation_summary.csv) | [獨立文件](data/processed/unit57_calendar_observation_summary_documentation.ipynb) | [處理Notebook](data/code/prepare_unit57_candidate_features.ipynb)／[feature helper](data/code/unit57_feature_preparation.py)／[calendar helper](data/code/unit57_calendar_summary.py) | 1368里期唯一鍵、完整分母/零NA、乾淨kernel及獨立核對；原source-row/來源限制保持 | `5e87045f049212f0394a76674ac3d098f6299bfbf2973765f26bb4091c79d95f` |

### Unit5.7責任與實際貢獻（待人工確認）

| Unit | Primary Owner | Collaborator | Reviewer | Deliverables | Actual Contribution |
| --- | --- | --- | --- | --- | --- |
| Unit5.7 | DA詹明翰：預定研究分析／模型與解釋 | DE謝子詮：預定來源／分母／特徵工程與重現 | PM曾翊涵：預定範圍／文件／交付協調 | 分析Notebook、處理及資料文件、24圖、完整模型/資訊/反證、報告與人工交接 | Codex本輪協助程式／數值／圖／核對；三共同作者保持；個別學生人工工作與教師全組驗收未確認，不能由職務或Git作者推定。 |

本次已授權工作完成即STOP，等待學生與ChatGPT審查實際證據，再決定是否調整研究架構。原歷史段落及所有先前未提交內容保持；只有首組現行task/constraints兩列更新，另追加本節。


## Unit5.8 — F+方向轉換與分析前稽核（2026-12-01）

本節為最新方向登錄；原D原版／Revision2.1／原題目、舊RQ及所有歷史Pending完整保留。學生接受U57技術成果，明示採F+：TrackB連續事故與環境的直接關聯為主要方向、TrackA分類為次要描述。原M03/M04及名稱只在分類子研究保留主／對照，五原模型／GMM OptionC／U57不變。完整Rev3.0方法契約及正式題目仍未核准。

Findings01–04原核准範圍保持；[05](finding/assets/taipei_research_framework_transition_pre_association_audit/research_finding_05_approved.json)／[06](finding/assets/taipei_research_framework_transition_pre_association_audit/research_finding_06_approved.json)依本次明示有條件學生採用，只限原模型／原樣本與來源；06獨立保留。舊Pending不覆寫。U57方法論Finding未編號、未核准。四[勘誤](finding/assets/taipei_research_framework_transition_pre_association_audit/unit57_completion_report_errata.md)由固定456里另一式SS核對，只修敘述引用，不改原報告或結論。

完整1357來源－欄位條目：原494欄union與U57／日曆等339欄union實體整合為833唯一欄（兩表各829欄）；原事件補充、joint conditional、labels／GMM等精確SHA參照保留。既有變數刪除0、實質新增0、技術新增欄0；模型納入尚未核准。原B2、C4、時間定義與NA/0均保持。Pooled456里、Annual912里年；2025零事故里保留；B1真年度12／24月、B2/B3固定重複、MRT2026晚於期。S0–S3/R20/低N/覆蓋／歷史面積規格參照保留；U57完整joint只有S0，未宣稱其他規格齊備。

事故44212、受傷觀測和58663、受傷有效分母44211；各自T/N、人口person-month、道路L/A及majorL/L、固定EPSG3826面積、九組閉合／joint邊際、年度聚合、共享分母與offset資格均核對。未知不補0、不正規化B2、不採5.3A條件pilot。未取得流量/VKT／人流／活動人口等暴露與同期actual-use；不下載／申請／付款。

現有statsmodels0.15.0、libpysal4.15.1／esda2.10.0等已盤點；10次獨立人工資料fit與14項API smoke tests，真實研究模型fit及原分群重擬皆0。Fractional／GroupedBinomial／OLS／Poisson／兩種NB可列技術候選；完整組成grouped likelihood／等里權重及模型相容空間HAC待驗證，12區推論、權重／AME／多重比較／樣本契約待6.1決定。H6源自前序探索，非獨立預註冊。沒有B↔A/C相關、散點、VIF或正式迴歸。

[分析Notebook](finding/taipei_research_framework_transition_pre_association_audit.ipynb)、[處理Notebook](data/code/prepare_taipei_association_datasets.ipynb)、兩資料文件皆乾淨既有DSSI kernel執行；31/4/7/6 code cells，18內嵌PNG、0error、review fit0。14新圖＋4舊圖SHA重用，原EDA保持，只補Other原碼與逐區24h兩權重缺口。獨立51項來源／數值及9項最終參照核對、23資料契約與16授權拒絕案例；技術Pass不等於教師／全組或Chapter5最終驗收。

[Revision3.0](finding/assets/taipei_research_framework_transition_pre_association_audit/research_framework_revision_3_0.md)／[Roadmap](finding/assets/taipei_research_framework_transition_pre_association_audit/research_roadmap_revision_3_0.json)保留章0–9與6.1–6.5。舊73%與新版前置68%只是建議工作量權重，不是工時／評分／人工驗收；權重待確認。[完整報告](report/taipei-research-framework-transition-pre-association-audit-completion.md)、[manifest](finding/assets/taipei_research_framework_transition_pre_association_audit/delivery_manifest.json)、[unit61_handoff](finding/assets/taipei_research_framework_transition_pre_association_audit/unit61_handoff.json)。具備另議6.1設計之資料條件，尚未授權；Chapter6設計／推論／執行、Chapter5最終人工驗收、正式題目仍False/Pending。

ModeA本地驗證；FullModeB／跨機器及固定ZIP／授權限制未解除。1815起始前序檔與689歷史expected受保護；PROJECT唯一更新例外，保留既有未提交內容。main/HEAD/cached origin維持c0a59f45f34db5063d17086596824d15761fbcee、stage空，只有PROJECT tracked diff及舊／新untracked；未fetch或任何Git寫入，即時推送未核對。

### Unit5.8 Data Artifacts（七欄；一實際資料檔一列）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| taipei_association_pooled.csv | analysis preparation | [taipei_association_pooled.csv](data/processed/association/taipei_association_pooled.csv) | [獨立文件](data/processed/association/taipei_association_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_association_datasets.ipynb) | saved-file/schema/keys/source值核對；模型未核准 | `83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17` |
| taipei_association_annual.csv | analysis preparation | [taipei_association_annual.csv](data/processed/association/taipei_association_annual.csv) | [獨立文件](data/processed/association/taipei_association_annual_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_association_datasets.ipynb) | saved-file/schema/keys/source值核對；模型未核准 | `8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a` |
| taipei_association_pooled_schema.json | metadata；非模型選擇 | [taipei_association_pooled_schema.json](data/processed/association/taipei_association_pooled_schema.json) | [獨立文件](data/processed/association/taipei_association_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_association_datasets.ipynb) | saved-file/schema/keys/source值核對；模型未核准 | `4a4c1e182f5645e53447afe58cf5ab203146dc71d15183aa57c544629e3f6fdb` |
| taipei_association_annual_schema.json | metadata；非模型選擇 | [taipei_association_annual_schema.json](data/processed/association/taipei_association_annual_schema.json) | [獨立文件](data/processed/association/taipei_association_annual_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_association_datasets.ipynb) | saved-file/schema/keys/source值核對；模型未核准 | `bee01a3465e18313f7376fdd10104fad4ae341303d5a645844bb5364e5fe4961` |
| taipei_association_variable_registry.json | metadata；非模型選擇 | [taipei_association_variable_registry.json](data/processed/association/taipei_association_variable_registry.json) | [獨立文件](data/processed/association/taipei_association_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_association_datasets.ipynb) | saved-file/schema/keys/source值核對；模型未核准 | `424888ef3036bd6ba5bb0f62983368947fb3b5dcf3d250f21182a6300a7241c2` |
| taipei_association_data_manifest.json | metadata；非模型選擇 | [taipei_association_data_manifest.json](data/processed/association/taipei_association_data_manifest.json) | [獨立文件](data/processed/association/taipei_association_pooled_documentation.ipynb) | [處理Notebook](data/code/prepare_taipei_association_datasets.ipynb) | saved-file/schema/keys/source值核對；模型未核准 | `fae3e45546e61053c125250fff93c47ba4d8c648abfd33d14c39e37d3749cc15` |

### Unit5.8責任與實際貢獻

| Unit | Primary Owner | Collaborator | Reviewer | Deliverables | Actual Contribution |
| --- | --- | --- | --- | --- | --- |
| Unit5.8 | DA詹明翰（預定） | DE謝子詮（預定） | PM曾翊涵（預定） | 新版方向、05/06版本化核准、勘誤、完整清冊、準備資料與文件、可行性、報告交接 | Codex協助程式／稽核／圖與文件；三共同作者保持；個別學生人工完成與教授／全組驗收未確認。 |

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（個別人工工作待確認） | Unit5.8已授權本地技術成果；Codex協助，不能從角色或Git作者推定個別工作 | 待提交；學生自行VS Code檢閱、stage、commit、push |

**STOP：Unit5.8完成；不因Auto Resume自行開始Unit6.1、Chapter6–9或Git寫入。**


## Unit 6.1 — Association Research Design & Statistical Method Validation（2026-12-01）

本次學生明示接受Unit5.8技術、Chapter5最終學生驗收，正式採Revision3.0 F+、六RQ（含修訂RQ5）與中文題目「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」。教授／全組驗收仍未確認；完整統計方程／H6檢定／樣本／推論及6.2–6.5執行仍False。原歷史題目、核准及Pending保持，不覆寫舊文件。

Finding07限定原U57固定456里、2024–2025、M03/M04及全12候選實驗：概念一致性、資訊保留與村里子樣本／事件擾動／年度／平滑可靠性各自解讀，保留K2穩定反證；無讀者實驗、不推廣為所有分群失敗或把年度弱單歸有限N／真實改變。Findings01–06保持原範圍；新Finding08未建立。U58四勘誤正確值：M03 residual0.276797746%、TC20K3 residual1.254306451%、T5K3collisionloss24.940075580pp、locationloss14.638940762pp。

主目標等里比例／完整組成；分母加權僅補充，count每里一列不另加事故權重。5核心X尺度固定為人口10000人/km²、高齡10pp、幼年5pp、道路5km/km²、major10pp；保留原15X全部探索與B2／設施／MRT時點限制，未選入所有條件模型。完整原1357來源欄位條目、833欄union／兩表829欄及分子分母保持；新增／刪除實質與技術研究欄0。TL10原時間與地點共同有效、與碰撞有效子集本次恰同；直接原旗標核對44212／44197，不改定義。

已完成139項獨立人工數值核對（中心差分、closed form、獨立套件及雙迴圈）與93項資料／授權核對（含21負向授權案例）。完整T5/C4等里與加權softmax、Fractional／Grouped／OLS／PPML以及8種相容score covariance／AME算式通過列明案例。數值通過不證明單市456里之模型式空間漸近推論成立。NB2自然alpha導數核對通過，但人工估計未收斂，NB2 SpatialHAC／AME推論保持Blocked；固定alpha GLM不能代替。未搜索新優化器、未放寬容許值。

人工ledger計34保守嘗試＝32實際估計（含解析OLS1、statsmodels NB2內部Poisson初始化1）＋2估計前拒絕，數值優化31；額外Spatialfit0，真實相關／VIF／散點／regression／composition／residual0，原fit0。NB內部呼叫事後由原始碼與保存呼叫確認補登，未假稱另有事前instrument。保存case／warnings／score／H／參數／NPZ，後續恢復重用，未重做已完成擬合。

研究提案含6家族11主限制（7共享主模型）、180探索配對／360係數摘要、REG-S1–4與地理S0–3分開、S4 matched baseline、ownN≥10/20、完整offset／共同分母／FE／失敗停止政策。Wendland1000m與500/2000m對照、Bartlett合法性比較、95%漸近CI／完整Delta／Wald／Holm11固定NA位置均仍待人工採決；不clip eigen／負variance歸0／pinv。有限12區cluster不自動當可靠替代。

未來模型有界提案175：6.3=32（4主28補）、6.4=16（3主13補）、6.5≤127（年度14、LODO84、低N8、S1–S3條件式18、R20現有C3）；含4需再驗證NB2，未來起始值必須重用matched PPML避免隱藏初始化fit。covariance-only≤63，殘差Moran≤44；皆未執行，不作全排列。核准Chapter0–9權重5/12/15/12/9/15/20/5/0/7；原0–5規劃68%，71%只在另採6.1內部3%權重後，非工時／評分／人工比例。

正式[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb)保留教師Background、套件、實際前十筆及全部用變數摘要；乾淨DSSI kernel30 code cells／20PNG／0error／reviewfit0，28研究章節。新20PNG均直接來自已保存人工／設計結果，明示非臺北實證；無HTML。既有Windows kernel連線流程，未改ACL／套件／安全／環境。ModeA；FullModeB／跨機器未驗證，原固定ZIP／權利依賴保持。

1937前序觀測檔、689歷史expected、U58manifest121筆及來源pins不變；PROJECT唯一例外，只替換首組兩列與追加此段，原歷史完整。原Validator不改，3033資料斷言通過後僅歷史HEADguard因學生U58新提交觸發；以本次合法main/HEAD/cachedorigin `f5ccbd666e4e8da9cc443bef6c3414f291f7c277`另核對，無reset/fetch/stage/commit/push，cachedref非即時push證據。本單元均待學生檢閱提交。

### Unit6.1 Data Artifacts（方法與規格資料；不是新增實質研究變數）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| Primary contrasts | 11planned restrictions | [primary_contrast_registry.csv](finding/assets/taipei_association_research_design_method_validation/primary_contrast_registry.csv) | [association_hypothesis_registry.json](finding/assets/taipei_association_research_design_method_validation/association_hypothesis_registry.json) | [處理／驗證程式](finding/unit61_design.py)；[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb) | 11rows; no true tests；本地技術，方法與實證待核准 | `7a37f16bd089abfc17e8ca21de1fb064ef6d14cae972f11bc95ee91cf8257ed6` |
| Future model budget | 175fit ceiling, not executed | [chapter6_model_budget.csv](finding/assets/taipei_association_research_design_method_validation/chapter6_model_budget.csv) | [association_model_specification_registry.json](finding/assets/taipei_association_research_design_method_validation/association_model_specification_registry.json) | [處理／驗證程式](finding/unit61_design.py)；[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb) | 3unit rows;175unique modelIDs;63cov-only；本地技術，方法與實證待核准 | `8c36acd221b426e6ae61526f512512c1a1cec133ebd478536bca281d47a52690` |
| District design readiness | outcome-blind within-X constant flags | [district_design_readiness.csv](finding/assets/taipei_association_research_design_method_validation/district_design_readiness.csv) | [association_sample_contract.json](finding/assets/taipei_association_research_design_method_validation/association_sample_contract.json) | [處理／驗證程式](finding/unit61_design.py)；[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb) | 12district×5coreX=60rows; no VIF；本地技術，方法與實證待核准 | `b06d2d61bd69e54e02fe9dea189ae641c9817df0d654b639a4175bb37b31abe2` |
| Composition artificial reference | independent numerical comparison | [composition_reference_comparison.csv](finding/assets/taipei_association_research_design_method_validation/composition_reference_comparison.csv) | [multivariate_fractional_method_validation.json](finding/assets/taipei_association_research_design_method_validation/multivariate_fractional_method_validation.json) | [處理／驗證程式](finding/unit61_design.py)；[分析Notebook](finding/taipei_association_research_design_method_validation.ipynb) | 1artificial grouped/expanded comparison; no real events published；本地技術，方法與實證待核准 | `9d6255835679140f89f372df5e00b0b1353e40f93970199d9ea9293de87e1872` |

完整人工NPZ及相應JSON逐筆列於[delivery_manifest](finding/assets/taipei_association_research_design_method_validation/delivery_manifest.json)與synthetic_experiment_registry，皆為人工fixtures，不冒稱新的臺北資料；原兩份association資料bytes／SHA保持，既有Data Artifacts行不改。

### Unit6.1預定分工與實際協助

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA，預定主責） | 研究假說／估計目標／規格／效果量之預定責任；個別人工完成待確認。Codex本輪完成程式／統計／圖／驗證協助，非推定DA人工完成。 | 本單元待學生自行檢閱提交；U58本機提交f5ccbd6已唯讀核對，不據此推定個人工作或即時遠端。 |
| 謝子詮（DE，預定協作） | 資料契約／方法實作／測試與重現之預定責任；個別人工完成待確認。 | 本單元待提交；不由Git作者推定。 |
| 曾翊涵（PM，預定審查） | 研究定位／目的／範圍／報告之預定審查；人工審查未確認。 | 本單元待提交；不推定已審查。 |

正式協定僅[proposed_v1_0](finding/assets/taipei_association_research_design_method_validation/chapter6_association_protocol_proposed_v1_0.json)，無approved統計協定；[完成報告](report/taipei-association-research-design-method-validation-completion.md)、[unit62_handoff](finding/assets/taipei_association_research_design_method_validation/unit62_handoff.json)列人工待決事項。**本單元完成即STOP，不自行開始Unit6.2。**


## Unit 6.2 — Correlation & Exploratory Association（2026-12-01）

依學生本次明示，Unit6.1技術與限制正式驗收，採原六H／11限制／7主模型、REG-S3、等里Fractional主／Grouped與OLS補、完整T5主／C4補、PPML自由面積及既定offset、條件式空間過程推論與Holm11NA保留政策。教授／全組核准未推定。完整[核准版契約](finding/assets/taipei_correlation_exploratory_association/chapter6_association_protocol_approved_v1_0.json)在新相關查看前凍結SHA `0590f9630e8216cdaf31c3bbb4ee991fb4a7d3dfe9177f92eac1f1df0ef30abf`，原proposal及SHA保持。NB2四個唯一候選Deferred、原175歷史保留、活躍模型上限171（6.3=32／6.4=12／6.5≤127，含18資料資格條件式）；原84LODO與63cov-only不變，因後者原本只對7主要非NB模型。僅本單元探索執行獲授權，6.3–6.5仍False。

Unit6.2完成180主要配對，全數可計：168組N456、路寬12組N453；105環境對、45完整組成成分、40ownN加權Pearson。另180配對全市／pair-sample區內demean／global-average-rank再demean／12區等權及按里數權重、N分母CovT=CovW+CovB；9core×12district展示N≥10資格。沒有iid p／CI、核心Wald／Holm、事故Outcome OLS／Fractional／Grouped／softmax／PPML／NB、預測／殘差／AME，正式Outcome fit0。39次X-only VIF投影依7unique設計／樣本去重，不計入事故模型預算。

實際核心：major×追撞r=.288066／rho=.332298／區內.254962；major×路口r=−.139794／rho=−.160293／區內−.191483；道路密度×路口r=.404637／區內.448831。道路密度×事故量r=.128316／區內.049561，但major×事故量.416254／區內.385122，major×傷者.432523／區內.400575。人口密度×人車代理r=.260302／rho=.303919／區內.279417，ownN加權r=.376940；不同權重不是同一estimand，未稱條件效果或風險。

尺度：人口量×事故量r=.033212、人口密度×事故密度.400875／rho=.531266／區內.317958；人口密度×事故量−.318430。道路長×事故量.454649、道路密度×事故密度.711695／rho=.757379。共用1/A及原數量各自呈現，差異不直接證明機械偏誤。J=Nvalid×M以有效事故44211核對；N事故44212、J58663及四負擔依賴保留，非四份獨立證據或嚴重度分析。

完整T5：高齡Q4−Q1晨間約−2.859pp、日間+2.931pp、深夜+2.166pp；幼年Q4−Q1深夜約−2.133pp、晨間僅+.094pp。四組各114里，等里及事故分母加權、固定主X邊界的N≥10/20、十個既定成分區內描述與排除里地理分布均保存。C4按major／道路密度／人口密度完整四類，不拆Other或把未知15補進Other。major零值ties導致重複分位點，合併為342／114里兩組，不強拆成各25%；CSV Q1/Q2為合併後順序，圖用G1/G2。

核心REG-S2 VIF最大2.073595、REG-S3最大2.979295；自由logA設計最大5.178353，僅診斷旗標、不刪X。width matched453與全樣本456分開，S4 signal／crosswalk／width規格按既定範圍。七主矩陣滿秩、全N456，fractional17參數、T5共68，自由面積count18；C4補充51。滿秩不代表非線性MLE存在／收斂，17／51／68維有限人工壓力測試留待6.3授權，本次未執行。

B2五觀測分區為已辨識類別面積／完整固定里面積，未除以已辨識總面積；覆蓋、Q、原L/U及旗標按原欄保存，60配對均Measurement-limited，不做新門檻搜索、不把原群差界限當correlation界限。TL10原時間與地點有效、與collision有效旗標本次恰重合，不增加碰撞篩選條件。展示尺度新增號誌1處/km²、行穿.1pp、路寬1m、MRT500m10pp、入口1處/km²，原變數bytes與定義不改。MRT2026晚於事故期，不能稱同期設施效果；年度／S1–S3／R20只列可用性，未展開年度相關或新GIS。

空間代表點沿原EPSG3826。1000m有2479里對、非自身鄰居中位11；23里（5.044%）無鄰居，Wendland非對角權重和中位1.149770、207里<1、有效非自身鄰居中位3.870395。保留已核准1000m候選及500/2000/Bartlett對照，不用新相關結果換bandwidth；有限有效支持需人工審閱，非空間漸近假設已證明。沒有rank／必要分母／完整類別問題要求自動改H或REG-S3。

四E62探索候選附精確支持、區內／權重／低N反證與未完成模型；未編號或核准Finding08，原01–07保持。TrackA原05/06群間數值僅有限比較，不重做分群、不視群差與連續相關為同一estimand或獨立驗證；Chapter7正式整合未執行。

正式[Notebook](finding/taipei_correlation_exploratory_association.ipynb)教師Background／套件／實際前十筆／全部用變數摘要與分析順序保留，28研究章節；乾淨DSSI kernel30code cells／25PNG／0error，review不重算相關或投影。25新PNG涵蓋24要求家族與鄰域支持；scatter獨特配對僅9core＋12supplement（固定5例＋差異排序7例），不輸出HTML。獨立核對2882項含15人工診斷、19負向授權，原Validator3033斷言先通過後僅歷史Git-session guard因合法新提交觸發；原Validator未改。核對用另式corrcoef／pandas平均rank／districtloop／np.cov／inverse-correlation VIF，不重叫原Helper自證。

2,116起始前序檔、689歷史expected、U61manifest177筆及原CSV／proposal／manifestpins保持。PROJECT唯一例外，只替換首組兩列並追加本段，還原兩列後起始prefix bytes完全一致；所有舊歷史與核准留存。Git沿學生本機Unit6.1提交`07a7a92ebf24bfbb436101f5ff8ce08cc37cde63`，main／HEAD／cachedorigin不變、stage空；本單元未fetch／stage／commit／push／reset／換分支，cachedref不是即時推送證據。ModeA，FullModeB／跨機器未驗證，原fixedZIP／來源權利依賴保持；無套件／ACL／安全或環境變更。

### Unit6.2 Data Artifacts（已保存分析結果，非新增實質研究變數）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| Primary associations | 180fixed pairwise descriptive associations | [primary_cross_dataset_correlations.csv](finding/assets/taipei_correlation_exploratory_association/primary_cross_dataset_correlations.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | 180valid;168N456/12N453；原輸入CSV不變 | `bddee0867bdb9a9d7201319a8bad2d5aa909888b82807479840d729abccd5c7a` |
| Environmental associations | 105unique pairs | [environmental_variable_correlations.csv](finding/assets/taipei_correlation_exploratory_association/environmental_variable_correlations.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | 105pairs; no automatic screening；原輸入CSV不變 | `9beab71920c7d1fb71de99f5f3e934300040b8dbf0f8783153833347a93c33d2` |
| Geographic comparison | within/between and full-city180 | [geographic_association_comparison.csv](finding/assets/taipei_correlation_exploratory_association/geographic_association_comparison.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | 180pair-specific demeaning / rank and weightedbetween；原輸入CSV不變 | `7bfae75274f9406b9e2cc31f8b04f7059d8bd2738e888af56bffcb1f7cba9012` |
| VIF diagnostics | X-only projection results | [vif_diagnostics.csv](finding/assets/taipei_correlation_exploratory_association/vif_diagnostics.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | 39Xprojections;7unique designs; no accident-outcome regression；原輸入CSV不變 | `86ef0c7df30ff5f1e8d05069596e9209e2869c0d7e0563c025fbd1f975225c53` |
| Complete component associations | 45bounded T5/C4 pairs | [composition_component_correlations.csv](finding/assets/taipei_correlation_exploratory_association/composition_component_correlations.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | 45same-source dependent component pairs；原輸入CSV不變 | `b59c01e7554d4bbc752e3a26e265743dc8c3c3f8737c0cec6727b1341997c2e7` |
| Denominator weighting | 40coreX×A8 | [denominator_weighted_correlations.csv](finding/assets/taipei_correlation_exploratory_association/denominator_weighted_correlations.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | own effectiveN weighted Pearson only；原輸入CSV不變 | `3e7389906628ed14bb6e14d5682333395b76cdb2b7dc512563299f377096fc6f` |
| Model eligibility | 7primary +C4supplement | [primary_model_sample_eligibility.csv](finding/assets/taipei_correlation_exploratory_association/primary_model_sample_eligibility.csv) | [正式Notebook](finding/taipei_correlation_exploratory_association.ipynb)／[報告](report/taipei-correlation-exploratory-association-completion.md) | [分析Notebook](finding/taipei_correlation_exploratory_association.ipynb)；[分析程式](finding/unit62_analysis.py) | 8data/design rows; sevenmain plus oneC4supp; actualfit0；原輸入CSV不變 | `3344e16beb65ee6e68f8516c2ded0b3a12ccaf7ade60636a0ea8e71cff7175be` |

### Unit6.2分工與提交狀態

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA，預定主責） | 探索性分析／統計解釋／候選與模型準備之預定責任；個別人工完成待確認。Codex協助實際程式／統計／圖／技術驗證。 | 本單元待學生檢閱提交；U61本機07a7a92已核對，不據Git作者推定個人工作或即時push。 |
| 謝子詮（DE，預定協作） | 資料契約／程式／數值驗證／重現之預定責任；個別人工完成待確認。 | 本單元待提交。 |
| 曾翊涵（PM，預定審查） | 範圍／證據／教師規範之預定審查；人工驗收未確認。 | 本單元待提交。 |

現行規劃完成度正式71%（已採6.1內部3%）；Unit6.2技術成果待學生驗收，驗收後才更新74%，非工時／教師評分／人工比例。[完整報告](report/taipei-correlation-exploratory-association-completion.md)、[manifest](finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json)、[unit63_handoff](finding/assets/taipei_correlation_exploratory_association/unit63_handoff.json)列全部限制。**交付完成即STOP，不自行進入6.3或執行事故Outcome模型／核心正式檢定。**


## Unit 6.2A — Road Network & Traffic Exposure Enhancement Feasibility（2026-12-01）

學生在Unit6.2後提出道路交會與交通暴露資料增強的有限可行性研究；不是原始事前核心變數。前序研究與本次新增候選分開。原Geofabrik2025-01-01T21:21:00Z ZIP與全部前序檔保持；原ZIP CRS實為EPSG4326，既有工作CRS3826。SHP有way標籤與bridge/tunnel/layer，缺原node identity、junction與access，研究用PBF未找到，判LevelB。

24里依各行政區原道路密度最低／最高各1里、ID平手規則先凍結，不用事故、分群或相關選樣。2013幾何交點紀錄中1553為未確認GEO-P1代理，303點有高度標籤衝突而排除；全部確認路口數NA，不宣稱實體路口普查。12局部QA中心相隔至少300m，含失敗、類型缺口及不確定情況。INT-S1／S2真實拓樸及全456里候選門檻不通過；不建空白CSV，不計候選與事故關聯，亦不對不合格全市候選做21環境配對或EXT-I1–I4 VIF。原線先辨識後歸里、唯一內部主規格／邊界1/k補充及原孔洞重疊限制均保存；10／20m複雜整合僅人工有前提試驗。

官方113／114年度各有23路段站索引；只抽核每年第一站A001大度路實際兩頁表，日期2024-09-10（二）／2025-09-03（三），07–09與17:30–21:30及額外滾動尖峰列。分車種輛數、PCU總計及主線／匝道分開，不能當全天ADT／AADT／完整T5、不能重複加總。現況VD XML UpdateTime2026-11-11，有726設備，725唯一里內、247里54.1667%；只有設備點涵蓋，不是歷史有效流量或道路長度涵蓋，後兩者NA。舊VD回應時間戳2024-11-14，未硬接2026位置；原格式單位／區間仍未完整認證。TDX官方摘要提歷史服務，但臺北2024/25具體端點完整性及金額未驗證；未用帳號／憑證／申請／付費。166031為已下架目錄，107年限閱報告不當新年度資料。

T2局部歷史站點資料可議；T3/T4與里級VKT受阻：缺完整日期、合格路段與方向長度／服務範圍、歷史OSM對照、未監測道路及權利契約。VKT年日數2024=366、2025=365，逐日實量不再乘天數；不以少量道路VKT作全里事故分母，車公里不能替代行人暴露。本次實際事故率0。

建議OptionA維持原主線供學生採決，OptionC可另授權站點局部研究，OptionB需另取同時點node-way拓樸與人工QA，D另立完整暴露研究。全部為待確認方案；原H6-1–6、11Holm比較、REG-S3、171模型上限、84LODO／63cov-only與Finding01–07／E62候選不改。不自行更動Roadmap；Unit6.2人工最終驗收仍Pending，正式71%、其驗收後74%，6.2A不自行加權。6.2B／6.3–6.5與新候選正式採用False。

正式[Notebook](finding/taipei_road_network_traffic_exposure_feasibility.ipynb)47code cells／13PNG／0error，處理4格與共用資料文件5格亦乾淨DSSI kernel通過；review未重算GIS／網路擷取。獨立363項核對及16負向授權案例，21人工拓樸情境；人工規則不等於地面精確率。原2245前序檔逐檔保護，PROJECT唯一授權例外；原固定pins與歷史版本未以本次觀測取代。無套件／環境／ACL／安全變更、Outcome關聯／fit／分群／正式新變數／Git寫入皆0。跨機器FullModeB未驗證，原固定ZIP／權利依賴保持。

Git合法新baseline main／HEAD／cachedorigin=`33deabc36957b5bc68192f98c262e5b6822254d7`，不恢復歷史07a7a92；stage空，cachedref不是即時push證明。新檔與本PROJECT更新待學生VSCode檢閱提交。Codex協助本輪實作／統計與GIS稽核／圖／文件；預定DA詹明翰、DE謝子詮、PM曾翊涵，個別人工工作、學生人工QA、教授／全組驗收未確認。

### Unit6.2A Data Artifacts（隔離候選；非正式Association／Feature Registry）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| pilot_environment.csv | 24里事前環境選樣；無事故／labels | [pilot_environment.csv](data/processed/unit62a_road_candidate_pilot/pilot_environment.csv) | [共用四表文件](data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62a_road_candidate_pilot.ipynb)；unit62a_road_pilot／traffic_assessment | 24列，key唯一，saved-file SHA與公式／NA核對；正式採用False | `7846cda8f50b79cde2f08e28989d15e0b71481debe5b5a8e0c383b1585750712` |
| pilot_village_results.csv | 24里不確定GEO-P1結果；確認路口全NA | [pilot_village_results.csv](data/processed/unit62a_road_candidate_pilot/pilot_village_results.csv) | [共用四表文件](data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62a_road_candidate_pilot.ipynb)；unit62a_road_pilot／traffic_assessment | 24列，key唯一，saved-file SHA與公式／NA核對；正式採用False | `72da14898f36ae7323c9dee2d9db0424bf7b1a307d91cdeafb1b741576fae532` |
| pilot_geometry_crossings.csv | 2013幾何交點及來源／歸里QA；非OSMnode | [pilot_geometry_crossings.csv](data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv) | [共用四表文件](data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62a_road_candidate_pilot.ipynb)；unit62a_road_pilot／traffic_assessment | 2013列，key唯一，saved-file SHA與公式／NA核對；正式採用False | `c2c4058c566b9219b60862e955944702ef0926acfb25200976166dd51c368b99` |
| current_vd_equipment_locations.csv | 726當期設備點；非2024/25有效車流 | [current_vd_equipment_locations.csv](data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv) | [共用四表文件](data/processed/unit62a_road_candidate_pilot/unit62a_candidate_pilot_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62a_road_candidate_pilot.ipynb)；unit62a_road_pilot／traffic_assessment | 726列，key唯一，saved-file SHA與公式／NA核對；正式採用False | `88a20e20a206ef0d76eda129add06825ee866e108bdf34dce8de28e1a76d069c` |

### Unit6.2A Key Contributions（預定分工與實際協助分開）

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA，預定主責） | 道路與交通暴露研究問題／可行性採決之預定責任，個別人工完成未確認；Codex協助本輪程式、GIS／數值稽核與圖文。 | 待提交，由學生VSCode操作；不以Git作者推定個人工作。 |
| 謝子詮（DE，預定協作） | 原來源／拓樸／隔離資料及重現性之預定責任；個別人工完成未確認。 | 待提交。 |
| 曾翊涵（PM，預定審查） | 範圍／資料品質／方案成本之預定審查；人工驗收未確認。 | 待提交。 |

[完整完成報告](report/taipei-road-network-traffic-exposure-feasibility-completion.md)、[來源與結果manifest](finding/assets/taipei_road_network_traffic_exposure_feasibility/delivery_manifest.json)、[學生決策交接](finding/assets/taipei_road_network_traffic_exposure_feasibility/unit62a_student_decision_handoff.json)。**有限可行性交付後STOP；不自行建立全市路口、VKT、新正式模型或開始後續單元。**


### Unit 6.2B — Historical OSM Topology Reconstruction & Intersection Feature Construction（2026-12-02）

本次學生明示最終驗收Unit6.2及6.2A，正式研究進度74%；不是教授／全組驗收。選Option A＋有限B，原Chapter6主線、6H／11比較／7主要模型／REG-S3及171預算保持；Findings01–07與E62-A–D未改。原所有Pending歷史文件保持，不回寫舊檔。

指定Geofabrik `taiwan-250101.osm.pbf` 已取289603818bytes，SHA `8d599ada093fa2d8fe9ec0480992d1bb0a4d9cd0196051047557e189d36b5f9a`；Header2025-01-01T21:21:00Z／sequence4288與原SHP相同。研究區40322唯一Way ID／分類一致，原15類及六major不變；456里inclusive/effective路長差僅浮點。必要道路原Node參照缺失0。原SHP／里界／道路長度與正式CSV不改。

隔離工具位於Git已忽略的`data/temp/unit62b/topology-env`，新增osmium4.3.2及requests／charset-normalizer／idna／urllib3／certifi直接或傳遞依賴；原.venv fingerprint前後一致。原DSSI kernel乾淨review三Notebook，不再次解析PBF／GIS／下載。原24里INT-S1有1369普通拓樸交會節點、188不確定、28匝道網絡節點、4圓環入口；普通Node不是確認實體路口。INT-S2-D10/D20缺同entity證據而Blocked，保留NA。

原12局部QA位置與半徑保持，另12固定問題導向QA，全部人工Pending／未簽署。全市建置StatusB，沒有456里路口表或NA／0空殼；21環境配對、EXT-I1–I4及全市路口圖未執行。J／J/A／J/L只條件式描述候選，沒有實證增量資訊結論或正式採用。依本次Task29，下一步為學生人工QA，不是自行開始6.3。

[正式Notebook](finding/taipei_historical_osm_topology_intersection_construction.ipynb)、[處理Notebook](data/code/prepare_unit62b_osm_topology_intersections.ipynb)、[完成報告](report/taipei-historical-osm-topology-intersection-construction-completion.md)、[人工審查表](finding/assets/taipei_historical_osm_topology_intersection_construction/intersection_pilot_human_review.csv)、[Gate](finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_full_city_construction_gate.json)、[交接](finding/assets/taipei_historical_osm_topology_intersection_construction/unit62b_student_decision_handoff.json)。

ModeA本地saved-file與獨立原PBF抽核完成；Raw-data end-to-end未另重跑、FullModeB／跨機器未驗證，原固定ZIP及權利依賴保留。原raw PBF與新工具env排除Git；manifest／程式／小型衍生資料與Notebook交學生檢閱。Git main／HEAD／cachedorigin保持33deabc36957b5bc68192f98c262e5b6822254d7，stage空，cachedref非即時push證據；無Git寫入。

車流／VKT暫緩；不自動新增6.2C；6.3–6.5仍False。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任與三共同作者，個別人工工作未確認，Codex協助本輪程式／圖／稽核／文件。6.2B不增Roadmap權重。到人工閘門交付，最終學生審查Pending；STOP。

#### Unit 6.2B Data Artifacts

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| 指定歷史OSM PBF | 不可修改raw來源；排除Git | [taiwan-250101.osm.pbf](data/raw/osm/2025-01-01/taiwan-250101.osm.pbf) | [historical_pbf_source_manifest.json](finding/assets/taipei_historical_osm_topology_intersection_construction/historical_pbf_source_manifest.json) | [unit62b_acquire_pbf.py](data/code/unit62b_acquire_pbf.py) | 實際Header／原Node參照／SHA；官方歷史md5 unavailable | 8d599ada093fa2d8fe9ec0480992d1bb0a4d9cd0196051047557e189d36b5f9a |
| pilot_intersection_features.csv | frozen24 pilot village；formal adoption False | [pilot_intersection_features.csv](data/processed/unit62b_intersection_pilot/pilot_intersection_features.csv) | [unit62b_intersection_pilot_documentation.ipynb](data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb) | [prepare_unit62b_osm_topology_intersections.ipynb](data/code/prepare_unit62b_osm_topology_intersections.ipynb) | 24列；saved-file／keys／SHA／獨立核對；人工QA Pending | 5d58199ef1912859f395ace5cd932fbae1ce243fadc5de8de8c5e68c4a96383f |
| pilot_topological_junction_nodes.csv | original OSM junction Node in24 pilot；formal adoption False | [pilot_topological_junction_nodes.csv](data/processed/unit62b_intersection_pilot/pilot_topological_junction_nodes.csv) | [unit62b_intersection_pilot_documentation.ipynb](data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb) | [prepare_unit62b_osm_topology_intersections.ipynb](data/code/prepare_unit62b_osm_topology_intersections.ipynb) | 1589列；saved-file／keys／SHA／獨立核對；人工QA Pending | 4668b530eccd860588e313eea666291933a2942373e2ca7740d409d1ea855ae2 |
| road_length_compatibility.csv | fixed village road-length audit；formal adoption False | [road_length_compatibility.csv](data/processed/unit62b_intersection_pilot/road_length_compatibility.csv) | [unit62b_intersection_pilot_documentation.ipynb](data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb) | [prepare_unit62b_osm_topology_intersections.ipynb](data/code/prepare_unit62b_osm_topology_intersections.ipynb) | 456列；saved-file／keys／SHA／獨立核對；人工QA Pending | 70dbf91270ac462ec399f6f6e336f2dda86a90ea3c326c0781473e72ce78cb17 |
| Unit6.2B schema | 逐欄定義／NA／角色 | [unit62b_pilot_schema.json](data/processed/unit62b_intersection_pilot/unit62b_pilot_schema.json) | [unit62b_intersection_pilot_documentation.ipynb](data/processed/unit62b_intersection_pilot/unit62b_intersection_pilot_documentation.ipynb) | [unit62b_delivery.py](finding/unit62b_delivery.py) | 三表全部欄位定義及單位；未合併正式表 | 1c674fcba705b9d5610c2d8464558ba16816fa18fe7ac469970f159045b1ee3b |

#### Unit 6.2B Key Contributions

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；預定DA／DE／PM，人工工作未確認） | 歷史OSM拓樸來源／24里Pilot／人工QA交接；Codex協助本輪實作與技術核對 | 待提交；學生自行VSCode檢閱、stage、commit、push，AI未代行 |


### Unit 6.2B Continuation — Final QA（2026-12-02）

本次明示接受第一階段及16指定案的有限圖資／方法QA（非實體真值），Ch0–5與U61／U62／U62A學生驗收保持。僅完成8案補充：OLD01／08／10原中心至指定Node距離9.659704／21.129741／33.657174m，中心沒有degree≥3原Node，附近Node僅另一位置證據；沒有因此修改原分類。OLD03共界、OLD04面積重疊、NEW09同座標異ID、NEW12 area物件在既有區域快取均未觀測，原fallback不得當目標驗證。NEW11至界0.175526424m、嚴格唯一里6300800036，VB-S1=VB-S2權重1、不吸附。

新2項有限人工fixture補足面積重疊不配對及area=yes分類為uncertain；原24人工測試不重跑。area:highway-only未獨立驗證，不以Not applicable解除限制。原15道路及普通／不確定／匝道／圓環互斥規則不改；INT-S1 v2.1統一OSM道路拓樸交會節點命名，J／J+U及U/(J+U)零分母NA、相容inclusive L與原effective L分開。INT-S2-D10/D20正式Deferred，歷史Blocked原檔保持。

Task17要求新8案實際學生接受，當前StatusB／Pending。全456候選、全市不確定／定義／邊界圖表、21環境配對及EXT-I1–I4未執行，沒有空白456列表。候選三變數採用Blocked pending QA與全市診斷；額外模型僅條件性提案，未增加171上限。6H／11比較／7主模型、Findings01–07／E62、原A/B/C／Association／Registry保持；正式進度74%，不改Roadmap權重。車流／VKT暫緩，6.2C／6.3–6.5未授權，事故Outcome關聯／fit、正式變數採用及Git寫入0。

沿合法學生新本地main／HEAD／cached origin/main=f137dc0d23cc041bd026a39de98f250d0c2e7350，stage空；cached ref非即時push證據，不回復舊33de基準。本次前序2452檔保護，PROJECT唯一例外；原manifest109筆保持，原PROJECT版本以起始bytes核對，其餘歷史預期不替換。新三Notebook乾淨review，原PBF／GIS／Pilot重算0、網路與套件／環境／ACL／安全變更0；ModeA，FullModeB／跨機器未驗證。

最新Checkpoint C16，supplemental_qa_complete_pending_student_review；下一個合法工作是審查新8案結果及限制，再判全市資格，不自動跨人工閘門。[QA圖文包](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/supplemental_qa_student_review.md)、[續篇Notebook](finding/taipei_historical_osm_topology_intersection_continuation.ipynb)、[完成報告](report/taipei-historical-osm-topology-intersection-continuation-completion.md)、[Gate v2](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/unit62b_full_city_construction_gate_v2.json)、[續篇Manifest](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/delivery_manifest_continuation.json)。原第一階段Notebook／清冊／圖與manifest皆不改。

#### Unit 6.2B Continuation Data Artifacts

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| qa_center_node_location_audit.csv | 隔離QA；3列×25欄；非456里特徵 | [qa_center_node_location_audit.csv](data/processed/unit62b_continuation_qa/qa_center_node_location_audit.csv) | [共用資料文件](data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb) | [處理續篇](data/code/prepare_unit62b_continuation_qa.ipynb) | 精確saved-file／key／SHA；新8案學生Pending | 38dd8c73e2027f5401a32fa3f80c62e64e749593d17b35c4a6710f188efe766c |
| qa_fallback_target_verification.csv | 隔離QA；4列×21欄；非456里特徵 | [qa_fallback_target_verification.csv](data/processed/unit62b_continuation_qa/qa_fallback_target_verification.csv) | [共用資料文件](data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb) | [處理續篇](data/code/prepare_unit62b_continuation_qa.ipynb) | 精確saved-file／key／SHA；新8案學生Pending | e72b1f02c500cc0802bb2678960989ae09d2c7fd5b55f57c20eba75fdcb9f71f |
| qa_boundary_assignment_review.csv | 隔離QA；1列×19欄；非456里特徵 | [qa_boundary_assignment_review.csv](data/processed/unit62b_continuation_qa/qa_boundary_assignment_review.csv) | [共用資料文件](data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb) | [處理續篇](data/code/prepare_unit62b_continuation_qa.ipynb) | 精確saved-file／key／SHA；新8案學生Pending | 46560a300ae720e85599e3a324f76d163b6b260834274117fcb668c4f4941668 |
| unit62b_supplemental_qa_results.csv | 隔離QA；8列×11欄；非456里特徵 | [unit62b_supplemental_qa_results.csv](data/processed/unit62b_continuation_qa/unit62b_supplemental_qa_results.csv) | [共用資料文件](data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb) | [處理續篇](data/code/prepare_unit62b_continuation_qa.ipynb) | 精確saved-file／key／SHA；新8案學生Pending | e26e51d8a0021683dd3d4480b415a735f159dfe51d8202ff87455d557f2ff331 |
| intersection_pilot_human_review_v2.csv | 隔離QA；24列×15欄；非456里特徵 | [intersection_pilot_human_review_v2.csv](data/processed/unit62b_continuation_qa/intersection_pilot_human_review_v2.csv) | [共用資料文件](data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb) | [處理續篇](data/code/prepare_unit62b_continuation_qa.ipynb) | 精確saved-file／key／SHA；新8案學生Pending | 49ae383e1a12b966ccb55ffb4ad0df3f6848075076015f50adeded6babefe861 |
| 逐欄schema | 全五表定義／單位／NA／來源 | [schema](data/processed/unit62b_continuation_qa/continuation_qa_schema.json) | [共用資料文件](data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb) | [實際建置程式](finding/unit62b_continuation_delivery.py) | 完整逐欄清冊 | caf0f3a0623d13923a12c7f8a8199bc34feac971bc36c4ce831c90428ec4b2a1 |

#### Unit 6.2B Continuation Key Contributions

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA預定主責） | QA解讀與候選變數研究定位之預定責任；Codex協助本輪程式／圖／技術核對；個別人工完成未確認 | 待提交，學生自行VSCode操作 |
| 謝子詮（DE預定協作） | 原快取／來源／隔離表與重現性預定責任；個別人工完成未確認 | 待提交；不以Git作者推定工作 |
| 曾翊涵（PM預定審查） | 8案結果／全市資格／範圍預定審查；最終人工接受Pending | 待提交；教授／全組驗收未確認 |


### Unit 6.2B Full-city — Actual QA Acceptance and Conditional Construction（2026-12-02）

學生明示「接受 8 案結果及限制，續判全市建置資格」，因此本輪將新8案有限圖資／方法查核接受登錄；原16＋新8共24案，非實體真值。原StatusB／C16交付72份成果、QA圖／Notebook／report／manifest全部保留，不覆寫歷史。Gate v3=A：固定區域未觀測四稀有目標及area:highway-only未驗證限制已揭露並接受，原分類政策未改；INT-S2-D10/D20維持Deferred。

直接用已保存原Node配對與相容道路長度，建隔離456×60主表、四規格1824×16明細、27364原市域節點、55285區域配對ledger與兩boundary分配表。全市J24448／U2046／R723／Q147；另27921區域節點在原市域外或孔洞，不當作全市缺失里。當前市域均唯一內部配對，未觀測合法共界／非唯一重疊節點，VB-S1=VB-S2各里差0；不代表邊界政策普遍無影響。相容inclusive L與原effective L分開，固定原里界不snap／buffer／repair，原路長、道路密度與major不改。

U/(J+U)=7.7225%，等里平均6.0267%；306里有U，前10里U500占全U24.4379%。劍潭U99／(J+U202)=49.0099%，非誤判率。J與JU每公里Spearman0.966449，差的典型0.266563／P951.637351／最大3.457789節點/km。原24里Pilot為極端選樣，現在全市結果獨立列出，未重跑Pilot。

全21環境相關保留：J/A×RD r0.861256／rho0.863760，有共同A；J/L×RD r0.471454／rho0.421067。EXT-I1最大VIF7.7408；EXT-I2 2.9904；EXT-I3 2.9816；EXT-I4自由logA8.3347，所有456里滿秩。保留原區碼dummy基準，最初中文名參照修正後只重做X投影：實際70、最終unique35，另獨立逆相關矩陣檢查；非事故fit，不計入171。J/L為優先有條件補充、J/A建議有限replacement對照、J原量描述；無事故解釋力／因果中介證據。最多4額外fit僅提案、授權0，原171不增加。

新3Notebook原DSSI kernel乾淨review（14PNG／0error），203獨立斷言群、原55285點covers集合及5472比值／計數格核對、18負向guard案例通過。原PBF／GIS分類／路長／Pilot重算0，網路、套件／原環境／ACL／安全變更0。原2452前序檔及上一72份交付保護，PROJECT為唯一例外：只首組現行兩列＋本附錄，還原兩列後前綴逐bytes一致。ModeA；FullModeB／跨機器未驗證。原6H／11比較／7模型／REG-S3、Findings01–07／E62、正式進度74%與Roadmap保持；正式A/B/C／Association／Registry合併0、事故Outcome相關／fit0、Git寫入0。

[全市研究Notebook](finding/taipei_historical_osm_topology_intersection_full_city.ipynb)、[全市完成報告](report/taipei-historical-osm-topology-intersection-full-city-completion.md)、[Gate A登錄](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/unit62b_full_city_construction_gate_v3.json)、[候選採用建議](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/junction_candidate_adoption_proposal.json)、[最終交接](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/unit62b_final_student_decision_handoff.json)、[全市Manifest](finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/delivery_manifest_city.json)。C16A技術交付完成即STOP；全市最終技術接受／各候選正式採用／最多4fit／Unit6.3另待學生採決，不自動新增6.2C、進入6.3–6.5或啟動車流／VKT。

#### Unit 6.2B Full-city Data Artifacts

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| candidate_taipei_village_junction_features.csv | 隔離候選／品質；456×60；非正式採用 | [candidate_taipei_village_junction_features.csv](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv) | [共用資料文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62b_city_candidates.ipynb) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | f8caba98f7fa11aac4b4ec921e2ac5cac4237238b5a9dbedd3021aebc9e36b4b |
| candidate_taipei_village_junction_specifications.csv | 隔離候選／品質；1824×16；非正式採用 | [candidate_taipei_village_junction_specifications.csv](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_specifications.csv) | [共用資料文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62b_city_candidates.ipynb) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | ef49221af88f09693ba33a9ce53fd53781170fd8d10ceb48a316f8b79a72ec4f |
| candidate_topological_junction_nodes.csv | 隔離候選／品質；27364×25；非正式採用 | [candidate_topological_junction_nodes.csv](data/processed/unit62b_intersection_candidates/candidate_topological_junction_nodes.csv) | [共用資料文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62b_city_candidates.ipynb) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | 86dd9992f6458c040b8ad63afcbb5ac3ebc6f6523b0578acdc9ad68d10705a81 |
| regional_node_assignment_ledger.csv | 隔離候選／品質；55285×6；非正式採用 | [regional_node_assignment_ledger.csv](data/processed/unit62b_intersection_candidates/regional_node_assignment_ledger.csv) | [共用資料文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62b_city_candidates.ipynb) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | 80260da6dd12770ed406f81f4f3f31c911102c6b5c4a117737a15c2acdf6706b |
| junction_node_village_allocations.csv | 隔離候選／品質；54728×5；非正式採用 | [junction_node_village_allocations.csv](data/processed/unit62b_intersection_candidates/junction_node_village_allocations.csv) | [共用資料文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62b_city_candidates.ipynb) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | 69c66976a2fd2b9b2362764fe4a24ff21e1c21c09f87ed312bfde91576d0378d |
| intersection_pilot_human_review_v3.csv | 隔離候選／品質；24×15；非正式採用 | [intersection_pilot_human_review_v3.csv](data/processed/unit62b_intersection_candidates/intersection_pilot_human_review_v3.csv) | [共用資料文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [處理Notebook](data/code/prepare_unit62b_city_candidates.ipynb) | saved-file／原polygon／計數／比值／keys通過，人工採用Pending | a9c7cb34b8385eaf3a770672db2a778bc6e167f51be72bd5ec085d4f9bfbc7f4 |
| 六表schema | 全欄單位／定義／NA／來源 | [schema](data/processed/unit62b_intersection_candidates/candidate_schema.json) | [共用文件](data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb) | [實際文件程式](finding/unit62b_city_delivery.py) | 完整逐欄清冊 | fe90ace43b26f7314b2552984c9dc9f3cc00dceb609b2cb8dd446ae73f36bcf1 |

#### Unit 6.2B Full-city Key Contributions

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰（DA預定主責） | 網絡候選／增量資訊與補充研究採決預定責任；Codex協助本輪實作、統計與圖，個別人工完成未確認 | 待提交，由學生VSCode操作 |
| 謝子詮（DE預定協作） | 原快取／候選資料及重現性預定責任；個別人工完成未確認 | 待提交；不以Git作者推定人工作業 |
| 曾翊涵（PM預定審查） | 範圍／品質／正式採用及模型預算預定審查；全市最終技術審查Pending | 待提交；教授／全組驗收未確認 |


## Chapter 6 Batch — 2026-12-03 B05_PAUSED

本次明示接受Unit0–5／6.1／6.2／6.2A／6.2B及Revision3正式題目，授權原6.3–6.5連續依技術閘門執行。新成果未自動驗收。原框架／原候選False歷史旗標保留，本輪正式採用另檔記錄。

前序2,546檔保護；171核准ID及3拓樸補充設計共174資格表全滿秩，18替代資料gate核對。8次人工擬合因本輪呼叫端誤讀Helper字典回傳而封存失敗，已全計費；修正與無擬合fixture完成。真實Outcome fit0。額外最多8次人工預算待明示核准，原171＋4上限不變。

[中途報告](report/taipei-chapter6-batch-execution-checkpoint.md)／[Checkpoint](finding/assets/taipei_chapter6_association_execution/chapter6_batch_checkpoint.json)／[Ledger](finding/assets/taipei_chapter6_association_execution/fit_attempt_ledger.json)。方法閘門未通過，不把6.3–6.5或88%登錄完成；正式進度74%。

### Data Artifacts — Independent Topology Supplement

| Data file | Documentation | Processing code | Role | Verification | SHA-256 | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [data/processed/chapter6_association/taipei_topology_supplementary_layer.csv](data/processed/chapter6_association/taipei_topology_supplementary_layer.csv) | [資料文件](data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter6_topology_supplementary_layer.ipynb) | 正式獨立DatasetB補充；非原829欄合併 | 456唯一里；精確來源欄read-back及J/A、J/L、JU/L；兩Notebook乾淨0error；非實體真值 | `7dfb13e8fcdf03d5383b79c1782602d8c907bfb46805b014cfcef1054b9f77b2` | 本地已驗證；待學生提交 |

### Key Contributions — Chapter 6 Batch Preflight (Pending)

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定責任沿用，個別實際人工未確認） | Codex協助本輪起點保護、獨立補充層／兩Notebook、174資格檢查、人工失敗紀錄與恢復點；未完成Chapter6模型分析 | 待提交（學生VS Code操作）；未從Git作者推定人工貢獻 |


## Chapter 6 Batch — 2026-12-03 Final B27 (Yellow, STOP)

本次明示接受前序與6.2B全市技術成果、Revision3.0正式架構與題目「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」，正式採用獨立DatasetB道路拓樸層，授權6.3–6.5連續依技術閘門執行。此為本輪核准，不覆寫歷史Pending／False。

原171核心全部嘗試，獨立拓樸3次且重用同456里主baseline，合計174≤175。126數值合格、48未合格；6.3為32核心＋3拓樸全合格，6.4為5/12合格，6.5為86/127合格。原8次人工封存失敗保留，明示新增8次後通過方法閘門，人工共16；無擬合重試、改演算法或容許值。

主要局部AME：RD+5對路口+2.5373pp，major+10pp對追撞+0.7415pp，人口密度+10000對人車代理+0.9660pp。完整T5高齡+10pp之晨間-3.1576pp／日間+4.6687pp；五類與兩年齡全向量保留。拓樸J/L+1之路口AME+1.6515pp（詳正式表精確值）；不是實體路口真值、交通暴露或因果。

三主要PPML未達原分數門檻，不報合格負擔／集中CMR。原63cov位置為36實算／32數值合法／4cluster rank不足／27父模型受阻；44Moran為32描述與12受阻。單一固定城市及有限鄰域未有足夠實質空間推論依據，11限制與Holm家族保持，全部正式Wald／SE／CI／p及adjusted-p皆NA。不是「沒有關聯」，也不以iid替代。

LODO84（59合格）、年度14（10合格）、低N8（全合格）、GEO18（9比例合格、9負擔未合格）、R20 3（未合格）完整保存。所有失敗／反向／弱結果保持，無新Finding核准。正式進度74%，6.3技術可對應79%規劃節點；主要負擔與推論受阻，不把83/88%登錄無保留完成或人工驗收。

[整合報告](report/taipei-chapter6-association-batch-completion.md)／[3分鐘摘要](report/taipei-chapter6-three-minute-summary.md)／[6.3 Notebook](finding/taipei_accident_composition_conditional_association.ipynb)／[6.4 Notebook](finding/taipei_accident_burden_conditional_association.ipynb)／[6.5 Notebook](finding/taipei_spatial_inference_robustness_analysis.ipynb)／[50項驗收](finding/assets/taipei_chapter6_association_execution/chapter6_technical_acceptance_50.csv)／[最終交接](finding/assets/taipei_chapter6_association_execution/chapter6_final_student_decision_handoff.json)。

原Association829欄兩表、候選與2,546前序檔保持。ModeA saved-file核對，FullModeB未驗證，固定ZIP／權利限制保持。原獨立拓樸補充層Data Artifacts列保持精確SHA；模型參數、score、H、sample與Jacobians為finding結果，不另作新原始資料。

### Key Contributions — Chapter 6 Final Batch (Pending)

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定責任保持，個別人工工作未確認） | Codex協助本輪模型／資格／完整反證／圖表／Notebook／獨立核對／報告；主要負擔與正式推論受阻如實保留；未冒充各人手工或教授／全組驗收 | 待提交；由學生VS Code檢閱／stage／commit／push，cached origin非即時push證據 |

下一步僅人工研究審查。若需PPML實作修訂、重估或改推論契約，另定驗證及預算；本輪B27 STOP，Chapter7/9與新Finding未授權。


## Unit 6.5A — PPML數值修復與Chapter6最終資格（2026-12-03）

學生明示接受原B27技術交付及Yellow；Unit6.3 32核心＋3拓樸正式驗收，進度79%。Unit6.4／6.5／6.5A及教師／全組最終驗收仍Pending。

原174次真實估計、126合格／48不合格及16次人工歷史完整保持。新方法為固定解析Damped Newton／IRLS等價，原參數座標及Score門檻不變；新增4次人工與48次真實各一次接續修復。48皆在一步後合格，累計222真實嘗試、174唯一合格模型。原126合格模型未重擬。

道路密度+5對事故總量CMR1.309382／AME+26.1350件每里兩年；major+10pp對觀測受傷總量CMR1.062681／AME+7.8211人次；人口密度+1萬對面積時間offset集中CMR0.981444，與未調整正相關不同。人口集中LODO11/12負向，其餘反證完整保留，不作因果或個人風險。

原受阻27cov位置實算24數值合法、3cluster秩不足；原12Moran完成。累計63cov（56數值合法、7cluster秩不足）、44描述Moran；原11比較及Holm11保持，正式Wald/SE/CI/p全部NA。E62-A–D僅修訂候選，不核准Finding08。沒有新來源、GIS、套件或NB2。ModeA saved-output review，FullModeB／跨機器未驗證，原ZIP與權利限制保持。

[正式Notebook](finding/taipei_ppml_numerical_remediation_final_qualification.ipynb)／[Unit6.5A報告](report/taipei-ppml-numerical-remediation-final-qualification-completion.md)／[Chapter6 v2](report/taipei-chapter6-association-batch-completion-v2.md)／[三分鐘摘要v2](report/taipei-chapter6-three-minute-summary-v2.md)／[R25交接](finding/assets/taipei_ppml_numerical_remediation_final_qualification/chapter6_final_student_decision_handoff_v2.json)／[清冊](finding/assets/taipei_ppml_numerical_remediation_final_qualification/delivery_manifest.json)。資料檔未變，沒有新Data Artifacts列。

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（原共同作者；DA／DE／PM預定職責，個別人工工作未確認）；Codex協助 | Unit6.5A程式、數值資格、完整反證、Notebook、交接與PROJECT脈絡；學生／教師／全組驗收分開。 | 待提交（由學生VS Code檢閱／stage／commit／push；Codex無Git寫入） |

最新R25完成本次授權技術交付、待人工研究決策，立即STOP。83%／88%依單元最終驗收另定，Chapter7/9與Unit6.5B均未授權。


## Unit 6.5B — 推論資格與有限樣本驗證（2026-12-03）

學生明示授權本輪獨立預算與方法設計。原174有效模型及所有歷史端點完整保持；固定城市不是推論不可能，kernel自身對角與低維RVR／GVG應單獨檢查。原11個cluster低維限制數值均合法，不等於12群或跨區相依已解決。

14人工方法fit、14000 MC人工估計完成，7模型×4空間DGP×null／alternative×250；全部數值合格，但88組比較×方法沒有任何組通過全部8個預定cell。原Wendland1km TypeI範圍3.6%–22.8%，最低coverage77.2%；未按p或SE挑方法。原11正式SE／CI／Wald／p及Holm仍NA，不當無關聯。時間共同block缺獨立時間DGP驗證而Deferred。新增14真實HAC covariance位置，無真實fit或正式bootstrap。

來源731日均有紀錄，建立兩份隔離充分統計並恢復原15計數欄pooled／annual；不變更原來源、分母、T5／碰撞定義或研究問題。16圖、正式分析Notebook及兩份資料Notebook均以ModeA saved-output乾淨review；FullModeB／跨機器未驗證。原資料品質、交通暴露及因果限制保持。

[正式Notebook](finding/taipei_statistical_inference_qualification.ipynb)／[完成報告](report/taipei-statistical-inference-qualification-completion.md)／[Chapter6資格報告](report/chapter6-final-inference-qualification-report.md)／[3分鐘摘要](report/taipei-unit65b-three-minute-summary.md)／[學生交接](finding/assets/taipei_statistical_inference_qualification/chapter6_final_student_decision_handoff_v3.json)。

### Data Artifacts — Unit 6.5B

| Data file | Documentation | Producing notebook / code | Role | Definition | Validation | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| [taipei_daily_village_sufficient_statistics.csv](data/processed/unit65b_inference/taipei_daily_village_sufficient_statistics.csv) | [共用資料文件](data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb) | [處理Notebook](data/code/prepare_unit65b_daily_sufficient_statistics.ipynb)／[實際producer](data/code/unit65b_temporal_preparation.py) | 原11比較日×里充分統計333336×18 | 原S0既有來源之隔離重表達；非新研究變數 | 731日來源存在；keys／T5閉合／15計數pooled及annual恢復；不宣稱現實通報完整 | `c975716c6c291993e614d4e4c8023b5520d726d3d33431fa7d639fa44e0e9ee0` |
| [taipei_daily_city_sufficient_statistics.csv](data/processed/unit65b_inference/taipei_daily_city_sufficient_statistics.csv) | [共用資料文件](data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb) | [處理Notebook](data/code/prepare_unit65b_daily_sufficient_statistics.ipynb)／[實際producer](data/code/unit65b_temporal_preparation.py) | 同一充分統計城市731日彙總 | 原S0既有來源之隔離重表達；非新研究變數 | 731日來源存在；keys／T5閉合／15計數pooled及annual恢復；不宣稱現實通報完整 | `7b98c0907c4d457c45e6866ccfdd9057b07aad799be7a4fa51365cb9018bd6e6` |

### Key Contributions — Unit 6.5B（Pending）

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定職責，個別人工工作未確認）；Codex協助 | 本輪方法閱讀、閘門重審、日充分統計、人工／MC驗證、圖表、Notebook、獨立核對與交接 | 待提交；學生VS Code自行檢閱／stage／commit／push；Codex無Git寫入，cached origin非即時push證據 |

整體Orange是技術研究資格，不是人工驗收。Unit6.4／6.5／6.5A／6.5B與教授／全組審查Pending，正式進度79%；83%／88%須對應人工驗收。僅交付Chapter7可重用框架，未執行Chapter7／8／9、新Finding或方法擴張。I15完成後STOP。


## Chapter7 Batch1 — 學生正式決策與技術交付（2026-12-03）

學生接受Chapter6 Orange限制，有條件驗收6.4／6.5A與6.5／6.5B；原11項正式SE／CI／Wald／p仍NA。結束空間推論方法搜尋，6.5C不啟動。Roadmap4.0：0–6章75%、第7章15%、第8／9章各5%；舊88%歷史保留，正式75%保持。

本輪7.1–7.3：道路分母核對、來源位置分母建置、73新模型及4小型人工方法測試、22圖、三研究Notebook、處理與共用資料文件、完整反證及交接完成；修復／失敗0。JF與I較明顯，O受JU／刪區影響；沒有正式顯著性、因果或暴露風險結論。原正式中英文題目保持，聚焦新題只供Chapter8審查。

[整合報告](report/chapter7_batch1_completion_report.md)／[研究設計](finding/taipei_focused_road_network_research_design.ipynb)／[道路負擔](finding/taipei_road_network_structure_accident_burden.ipynb)／[位置負擔](finding/taipei_intersection_nonintersection_accident_burden.ipynb)／[最終交接](finding/assets/taipei_focused_road_network_research_design/chapter7_batch1_student_decision_handoff.json)。正式推論NA；學生本批次驗收Pending，進度75%；7.4–7.8／Chapter8–9未執行。

### Data Artifacts — Chapter7 Batch1

| Data file | Documentation | Producing notebook / code | Role | Definition | Validation | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| [chapter7_focused_pooled.csv](data/processed/chapter7_focused_analysis/chapter7_focused_pooled.csv) | [共用資料文件](data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_focused_analysis.ipynb)／[實際producer](data/code/chapter7_batch1_preparation.py) | analysis | 456×32；原S0位置件數／原道路與人口，來源期及分母分開 | 精確key／原分母／重開SHA已核對 | `6332945a97c2e531233f82118343b02ba97d66b13c1c797c03613763f8f5e283` |
| [chapter7_focused_annual.csv](data/processed/chapter7_focused_analysis/chapter7_focused_annual.csv) | [共用資料文件](data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_focused_analysis.ipynb)／[實際producer](data/code/chapter7_batch1_preparation.py) | analysis | 912×33；原S0位置件數／原道路與人口，來源期及分母分開 | 精確key／原分母／重開SHA已核對 | `36bc4328b8f74ed6b04bd37cefc10d7dd75bbfb7eea54966b2ed1bc08d07c171` |
| [chapter7_location_source_mapping.csv](data/processed/chapter7_focused_analysis/chapter7_location_source_mapping.csv) | [共用資料文件](data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_focused_analysis.ipynb)／[實際producer](data/code/chapter7_batch1_preparation.py) | source lineage audit | 44212×15；原S0位置件數／原道路與人口，來源期及分母分開 | 精確key／原分母／重開SHA已核對 | `444d6daceb3bd0530ad8b10480dcf3cf782151b33525e1a37b679c2e78ac991a` |

### Key Contributions — Chapter7 Batch1（Pending）

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定責任，個別人工工作未確認）；Codex協助 | 本輪隔離資料、方法／模型、反證、圖表、Notebook、獨立核對與交接；教授／全組及學生最終驗收未自動核准 | 待提交；學生VS Code自行檢閱／stage／commit／push；Codex無Git寫入 |

本批次保存交付即STOP。候選海報不是新Finding；7.4／7.5三範圍僅提案；7.7時間推論另授權。


## Chapter7 Batch2 — 時間與位置聯合負擔（2026-12-03）

學生正式驗收7.1–7.3及限制，採用2%／3%／3%權重，正式83%；7.4／7.5各2%之87%僅在後續學生驗收後登錄。正式中英文題目保持。

前序count/fraction橋接唯讀核對：JF count-derived AME.738713pp、局部界.796138pp，原fraction1.651481pp；estimand與自由面積規格不同，並未重擬。131支持里集合保持。

完整T5、WD2及TL10六規格以47個獨立19參數PPML區塊估計；原數值門檻通過，3人工測試、修復／失敗0。RD五時段與十類為正；JF非路口測量及年度反證完整保留。正式SE／CI／Wald／p仍NA。新日×里層不覆寫原6.5B資料；沒有國定假日外部來源、三重交叉研究或bootstrap。

[完成報告](report/chapter7_batch2_completion_report.md)／[時間Notebook](finding/taipei_temporal_accident_burden.ipynb)／[聯合Notebook](finding/taipei_joint_spatiotemporal_accident_burden.ipynb)／[最終交接](finding/assets/taipei_temporal_accident_burden/chapter7_batch2_student_decision_handoff.json)。

### Data Artifacts — Chapter7 Batch2

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| chapter7_temporal_joint_pooled.csv | analysis | [chapter7_temporal_joint_pooled.csv](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_pooled.csv) | [共用文件](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_temporal_joint_datasets.ipynb)／[實際producer](data/code/chapter7_batch2_preparation.py) | 重開SHA／keys／原件數／時間位置閉合，456×58 | `f2248b2b2cd2ea0a76e161be8b6f451664f1518e672cb97a09671d984745b293` |
| chapter7_temporal_joint_annual.csv | analysis | [chapter7_temporal_joint_annual.csv](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_annual.csv) | [共用文件](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_temporal_joint_datasets.ipynb)／[實際producer](data/code/chapter7_batch2_preparation.py) | 重開SHA／keys／原件數／時間位置閉合，912×59 | `07b10a833abcbe2fc7dac0de1e3a2ccef80a715d39674aaa32616d66fa765ce0` |
| chapter7_daily_temporal_joint.csv.gz | sufficient statistics | [chapter7_daily_temporal_joint.csv.gz](data/processed/chapter7_temporal_joint_analysis/chapter7_daily_temporal_joint.csv.gz) | [共用文件](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_temporal_joint_datasets.ipynb)／[實際producer](data/code/chapter7_batch2_preparation.py) | 重開SHA／keys／原件數／時間位置閉合，333336×31 | `86f65b33213e4d9dd0d6abb56aea2d6158cd4571678a0db39d47f32f1cb3f693` |
| chapter7_event_temporal_joint_mapping.csv | source lineage audit | [chapter7_event_temporal_joint_mapping.csv](data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv) | [共用文件](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_temporal_joint_datasets.ipynb)／[實際producer](data/code/chapter7_batch2_preparation.py) | 重開SHA／keys／原件數／時間位置閉合，44212×8 | `df8c718687557acb3ed65b9e3f50cfc0cb16c8142f7d3d5c17d4900a3e870985` |

### Key Contributions — Chapter7 Batch2（Pending）

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM為預定職責；個別人工未確認）；Codex協助 | 唯讀橋接核對、隔離資料、模型／反證、圖表／Notebook、獨立驗證與交接；學生／教授／全組驗收分開 | 待提交；學生VS Code自行stage／commit／push；Codex無Git寫入 |

本批次交付即STOP。海報候選不是Finding；7.6案例與7.7推論只交接，未啟動。


## Chapter7 Batch3 ? Unit7.6?7.7 technical delivery (2026-12-03)

??????7.4?7.5????????87%?7.6?????X-only?????Outcome?7.7?14?Gaussian dependent-multiplier one-step???????6????fit?1920MC optimizer??120?????????299400??????draw??????????????draw???Orange?????SE/CI/p NA??11?????????????????????

[????](report/chapter7_batch3_completion_report.md)?[?????](report/chapter7_batch3_three_minute_research_summary.md)?[??Notebook](finding/taipei_road_network_geographic_case_studies.ipynb)?[????Notebook](finding/taipei_final_temporal_inference_qualification.ipynb)?88%?89.5%??????Unit7.8?Chapter8?9?????????????

### Batch3 Data Artifacts

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| case_fixed_boundaries.gpkg | ??????????.gpkg | [case_fixed_boundaries.gpkg](data/processed/chapter7_case_temporal_inference/case_fixed_boundaries.gpkg) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 5d9110d8313e35cf59cb3fdb76cd6f772e1c05bd7d52ca219477a51d5c71a7ab |
| case_historical_roads.gpkg | ??????????.gpkg | [case_historical_roads.gpkg](data/processed/chapter7_case_temporal_inference/case_historical_roads.gpkg) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 5bbccd3d630809d19778281de9a17d380a8bfbb1736f740317011d81e4954542 |
| case_original_J_U_nodes.csv | ??????????.csv | [case_original_J_U_nodes.csv](data/processed/chapter7_case_temporal_inference/case_original_J_U_nodes.csv) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | e053bc0172da79b10b27b0db8befac83a5f0c21e2ee015da2d3d25a4d38b629f |
| case_S0_accident_points.csv | ??????????.csv | [case_S0_accident_points.csv](data/processed/chapter7_case_temporal_inference/case_S0_accident_points.csv) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 708cf61732c3748ee13ada9b0d03eb2e66b10e2bd3f92e6091974ef615695cdb |
| chapter7_case_selected_village_profiles.csv | ??????????.csv | [chapter7_case_selected_village_profiles.csv](data/processed/chapter7_case_temporal_inference/chapter7_case_selected_village_profiles.csv) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 1f28a104a4c80bcbcdcd7a792dbf5438fb50120003a1b0f27a123154971708e5 |
| chapter7_case_selection_X_only.csv | ??????????.csv | [chapter7_case_selection_X_only.csv](data/processed/chapter7_case_temporal_inference/chapter7_case_selection_X_only.csv) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 0f3d29a55d894cbe223d966ed9eb6be54c3576924158812f43b8eabc2047833b |
| chapter7_daily_temporal_inference.csv | ??????????.csv | [chapter7_daily_temporal_inference.csv](data/processed/chapter7_case_temporal_inference/chapter7_daily_temporal_inference.csv) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 2ea69a16715ab0e94c4e485d7e7dafb19d13442c05507382b469114bd3a3b78d |
| temporal_score_inputs.npz | ??????????.npz | [temporal_score_inputs.npz](data/processed/chapter7_case_temporal_inference/temporal_score_inputs.npz) | [????](data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb) | [??Notebook](data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb) | ???SHA?keys?????????????????? | 03827f96fa73ed1d1328a2fc8cb639de7357d72a065fa0c8e5b3dec184154786 |

### Batch3 Key Contributions ? pending student Git recording

| Name | Contribution | Commit reference |
| --- | --- | --- |
| ??????????????????????????? | ???????????????????Codex??????????????DA/DE/PM??????? | ????????VSCode???stage?commit?push? |

??????????Finding??????????????????Pending?ModeA??saved-output?FullModeB???????????????????Git????cachedorigin?????push??????`Complete Chapter 7 Batch 3 geographic cases and final temporal inference qualification`?
