# Unit 5.8 — Research Framework Transition & Pre-Association Audit Completion Report

2026-12-01；繁體中文；Mode A；**本地技術完成，立即STOP，等待人工審查；不開始Unit6.1。**

## A. Executive Summary

**F+方向已明示核准：以連續事故特徵及都市環境直接關聯為主，分類為次要描述。這次完成資料與方法可行性稽核，尚未執行直接關聯研究。** 原M03/M04及名稱在分類子研究內保持，完整Revision3.0方法契約、正式題目與Chapter6核准仍Pending/False。

原變數全部保留：1357來源－欄位條目，原494欄跨期union及339個既有U57／日曆欄union實體整合為833唯一既有欄；Pooled456×829、Annual912×829。原事件補充、GMM／labels與joint條件診斷以精確SHA／keys參照。刪除0、實質新增0、技術新增欄0；實體整合不代表模型入選。原B2與C4保持。

四項U57報告引用勘誤已由同456里固定矩陣及另一式SS核對，機器表一致，原報告與結論不改。原RQ3歷史檔的not_yet_analyzed是當時狀態，現5.2–5.6已有群間描述；新版crosswalk明示時序，不覆寫歷史。沒有證據需要重做前序GIS、分群或Chapter5。Findings05/06依本次明示有條件採用，僅原模型範圍，06獨立保留；01–04與舊Pending完整保持，U57新方法Finding未編號／未核准。

原事故44212、受傷觀測和58663、受傷有效44211；逐里分子分母、人口person-month、道路L/A及majorL/L、組成／joint邊際與年度加總通過。2025零事故里保留，N0比例NA。沒有新相關、B對A/C散點、VIF、真研究迴歸或分群；研究模型fit0。

現有套件可支援比例與計數候選API，10次獨立人工資料fit、14項API測試分別記錄；完整組成grouped likelihood／等里權重與模型相容空間HAC仍須驗證。缺交通暴露、完整同期actual-use與權利資訊限制風險／因果解讀，不阻斷目前資料稽核或6.1設計討論。**具備另議Unit6.1設計的資料條件，但須新授權；本次STOP。**

## B. Research Framework

原Revision2.1、D原版、題目與七RQ完整保留。新六RQ及題目為提案，沒有正式改題目。TrackA/B共享來源，非獨立驗證；clustering子研究的主模型與全研究主要統計方法分開。新題目提案為「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」。正式題目、RQ編號、H6與推論仍待確認。

### 表1：Research Framework Transition

| Dimension | Revision2.1 | Revision3.0 | Approval |
| --- | --- | --- | --- |
| 主要研究地位 | 分類與直接關聯雙軌 | F+：連續特徵直接關聯為主 | 方向Approved；完整方法Pending |
| TrackA | 原描述分類＋外部比較 | 次要描述，全部保留 | 原核准範圍 |
| TrackB | 尚未執行直接關聯 | 主要方向；不依labels | ExecutionFalse |
| M03/M04 | 原分群主／對照 | 僅分群子研究內主／對照 | 原模型名稱保持 |
| 題目/RQ | 原歷史保持 | 新題目/RQ編號提案 | Pending |

### 表2：Research Question Crosswalk

| OldRQ | Original exact question | Proposed newRQ | Existing evidence | Remaining |
| --- | --- | --- | --- | --- |
| RQ1 | 臺北市各行政里的交通事故組成具有哪些空間異質性？ | R3-RQ1 | Chapter3 spatial heterogeneity + pooled profiles | 正式直接關聯及方法均待Unit6.1授權 |
| RQ2 | 能否透過非監督式學習辨識穩定且具有可解釋性的地區事故型態？ | R3-RQ5 | Unit4.1–4.7 evidence synthesis | 正式直接關聯及方法均待Unit6.1授權 |
| RQ3 | 不同事故型態的地區在人口結構及都市環境特徵上有何差異？ | R3-RQ5 / R3-RQ2 / R3-RQ3 / R3-RQ4 | Chapter3–5／U57；原RQ3歷史檔not_yet_analyzed屬當時狀態，現5.2–5.6已描述完成。 | 正式直接關聯及方法均待Unit6.1授權 |
| RQ4 | 事故型態是否具有跨年度穩定性？ | R3-RQ6 | Unit4.6 three original2024models | 正式直接關聯及方法均待Unit6.1授權 |
| RQ5 | 獨立建立的都市環境分群與事故分群是否具有系統性關聯？ | Historical deferred; retained | Historical non-core dual-clustering plan retained | 環境獨立分群／Prediction維持暫緩，不刪原問題。 |
| RQ6 | 不同類型的都市環境特徵是否具有辨識事故型態的預測能力？ | Historical deferred; retained | Prediction deferred, not executed | 環境獨立分群／Prediction維持暫緩，不刪原問題。 |
| RQ7 | 都市環境特徵與交通事故組成及事故負擔之間具有哪些直接統計關聯？這些關聯是否對不同年度、空間配對規格及統計模型具有穩健性？正式假說、模型及多重比較設計待 6.1。 | R3-RQ2 / R3-RQ3 / R3-RQ4 / R3-RQ6 | TrackB planning only | 正式直接關聯及方法均待Unit6.1授權 |

### 表3：Findings Registry

| Finding | Original scope | Revised role | Approval |
| --- | --- | --- | --- |
| 01 | 原事故組成空間異質 | 核心描述 | Original approved scope preserved |
| 02 | 原B-M04年度路口分類 | 次要描述／方法 | Original approved scope preserved |
| 03 | 原M03多面向分類 | 次要描述／方法 | Original approved scope preserved |
| 04 | 原GMM不確定診斷 | 次要描述／方法 | Original approved scope preserved |
| 05 | 原M03/M04環境與完整反證 | TrackA環境證據 | Qualified student approved |
| 06 | 原觀測負擔及等里／聚合差 | TrackA獨立負擔Finding | Qualified student approved |
| U57 candidate | 概念／資訊／可靠性 | 未編號方法論候選 | Not approved; not07 |

## C. Historical Review and Errata

U57技術接受及05/06限定採用來自本次明示指令，不由角色或Git作者推定。05保留完整核心／補充環境反證、區內異質、重疊、B2方向未辨識；06保留總量／典型里／群聚合密度不同、受傷有效分母及A/C同來源，非風險或因果。教授／全組與Chapter5最終人工驗收未確認。

| Indicator | Conflicting narrative | Verified value | Unit / source | Impact |
| --- | --- | --- | --- | --- |
| A-M03-K3 Joint_residual retention | 0.284% | 0.276797746 | percent / information_retention_matrix.csv | 數值引用修正；不改低保留／資訊取捨結論 |
| U57-TC20-K3 Joint_residual retention | 1.249% | 1.254306451 | percent / information_retention_matrix.csv | 數值引用修正；不改低保留／資訊取捨結論 |
| T5 K3 loss Collision | 24.932pp | 24.940075580 | pp / information_loss_comparison.csv | 數值引用修正；不改重大碰撞／地點資訊損失結論 |
| T5 K3 loss Location | 14.627pp | 14.638940762 | pp / information_loss_comparison.csv | 數值引用修正；不改重大碰撞／地點資訊損失結論 |

正確值為percent或pp（非fraction）；Residual空間是原始joint減同共同分母邊際乘積，並非互資訊。保留Time/Collision/Location等原固定尺度，沒有比較不同K為同K。勘誤原因是敘述近似值未同步；核對原CSV、NPZ及labels，不重擬合。完整勘誤含source／array／原報告SHA。1815起始前序檔、689歷史expected與U57 manifest573筆受保護，PROJECT是唯一更新例外；新觀測baseline沒有取代歷史expected。

## D. Variable Preservation

| Family/source-field entries | Original entries | Materialized | By reference / restricted / historical | Deleted | New substantive |
| --- | --- | --- | --- | --- | --- |
| A | 123 | 123 | 0 | 0 | 0 |
| B1 | 50 | 50 | 0 | 0 | 0 |
| B2 | 121 | 121 | 0 | 0 | 0 |
| B3 | 105 | 105 | 0 | 0 | 0 |
| C | 61 | 61 | 0 | 0 | 0 |
| C4 | 9 | 9 | 0 | 0 | 0 |
| CL8 | 17 | 17 | 0 | 0 | 0 |
| Clustering / joint diagnostic | 217 | 0 | 217 | 0 | 0 |
| Event/source supplementary | 282 | 0 | 282 | 0 | 0 |
| GMM historical diagnostic | 25 | 0 | 25 | 0 | 0 |
| Identifiers / metadata | 34 | 34 | 0 | 0 | 0 |
| T24 | 49 | 49 | 0 | 0 | 0 |
| T5 | 11 | 11 | 0 | 0 | 0 |
| TC20 | 41 | 41 | 0 | 0 | 0 |
| TCL40 | 81 | 81 | 0 | 0 | 0 |
| TL10 | 21 | 21 | 0 | 0 | 0 |
| WD24 | 49 | 49 | 0 | 0 | 0 |
| WE24 | 49 | 49 | 0 | 0 | 0 |
| calendar | 1 | 1 | 0 | 0 | 0 |
| observed | 2 | 2 | 0 | 0 | 0 |
| weekday | 4 | 4 | 0 | 0 | 0 |
| weekend | 5 | 5 | 0 | 0 | 0 |

數量單位為來源－欄位條目，含技術／品質／重複來源，不是1357個獨立實質構念。Materialized833為兩期欄union；每表829，四個期間異名欄各自保留，不合併成新定義。其餘524條目包含受限制事件來源282、歷史分類診斷222及joint條件表20。逐項清冊有定義、原角色、未來候選、單位、分子分母、時空、NA/0、參照鍵、來源SHA與未核准模型納入。A8以外的multi_injury、strict_intersection、死亡補充與所有R20／面積／設施變數保持。原事件道路速限／當事人情境僅原source參照，不變成全里環境新代理。

## E. Measurement and Data Contract

| Source | Measurement period | Role | Main limitation | Availability |
| --- | --- | --- | --- | --- |
| A/C | 2024–2025 | raw outcomes/counts | Original first-party record contract; source injury missing, deaths distinct, R20 uncertainties | Available locally under original licensing / fixed ZIP limitations |
| B1 | 2024–2025 monthly stocks | 3 core candidates | Registered population not flow/exposure; geographic/time changes retained | Available locally under original licensing / fixed ZIP limitations |
| B2 | Fixed zoning source; legal historical applicability unknown | limited supplement | GradeB3826, Q93.6225km², no whole-city full composition; U53A pilot not substituted | Available locally under original licensing / fixed ZIP limitations |
| B3 | OSM2025-01-01; crosswalk package2024; signal filename2023; width resource mixed; MRT2026 | 2 core plus conditional facilities | Metadata release/package/acquisition not observation date; no complete traffic exposure | Available locally under original licensing / fixed ZIP limitations |
| U57 | Pooled and2024/2025 | complete composition candidates | Finite count and sparse zeros; full original categories, time ≠ travel purpose | Available locally under original licensing / fixed ZIP limitations |

| Measurement | 2024 | 2025 | Pooled | Validation |
| --- | --- | --- | --- | --- |
| observed_accident_count | 21,920 | 22,292 | 44,212 | Pass |
| injuries_observed_sum | 29,153 | 29,510 | 58,663 | Pass |
| injuries_valid_accident_count | 21,920 | 22,291 | 44,211 | Pass |
| T5_n | 21,920 | 22,292 | 44,212 | Pass |
| T24_n | 21,920 | 22,292 | 44,212 | Pass |
| C4_n | 21,914 | 22,283 | 44,197 | Pass |
| TC20_n | 21,914 | 22,283 | 44,197 | Pass |
| TCL40_n | 21,914 | 22,283 | 44,197 | Pass |

| Variables | Numerators | Denominator | Potential issue |
| --- | --- | --- | --- |
| population_density; osm_road_density; observed accident density; facilities area densities | P;L;N;facility count/area | fixed area A (and t for annualized accident density) | Common 1/A can induce mathematical association; offset constrains coefficient and does not remove all coupling. |
| elderly_ratio;children_ratio | age-group person-month stocks | total person-month stock | Shared population, disjoint age categories and omitted middle-age composition; do not include a full closed set with intercept. |
| A marginal accident ratios | feature true counts | feature-specific valid N | Some share N; overlap and missingness mean not a single composition. |
| T5;T24;C4;TC20 | mutually exclusive category counts | own valid accident N | Closure; reference category / reduced dimension required; empirical zeros not structural zeros. |
| injuries_observed_sum;mean_injuries_per_accident | J | N_valid | J=N_valid × mean injury; burden outcomes dependent and share accident source. |
| osm_major_road_ratio;osm_road_density | Lmajor;L | L;A | Nested road numerator and shared L; not interchangeable flow exposure. |

人口年度12月及Pooled24月平均；年齡按person-month和之比，人口存量和不是人次流量。原固定面積和268.550083831km²，EPSG3826原geometry.area；不取AREA、不修幾何、不用歷史面積混作固定分母。OSM沿原六major類與同類union線長，零major保持；來源快照2025-01-01，不是流量／VKT。B2 Q約93.6225km²、20原差界限含0；不正規化五類、不以0填未知、不移植5.3A36里0.315029km²試驗。

A各自T/N而非8類multinomial。T5五段長3/8/2/3/8h，06–09不同原A1 07–09；時間不等於通勤。C4Other為其餘已知有效型態，未知15另留。TC20/TCL40真實同筆joint；TC20時間邊際不強迫等於有效N不同的T5。所有N0 raw比例NA、觀測零保留；J是已知受傷和，J/Nvalid與N/(tA)不同。兩死亡口徑不相加。

Offset資格：log(tA)456／912全有效，log(Nvalid)456／911有效，一個年度零事故里不取log0。只核對正值／單位／相容分子，不選模型、不核准係數固定1。共同分母、閉合與巢狀量已登錄，沒有以offset宣稱消除機械關聯。原比例fraction、展示百分比與差pp分開；人口每萬人／major每10pp只候選尺度，未轉換研究欄位。

## F. Analytical Data Readiness

| Dataset | Rows | Columns | Key | Missing policy | Status |
| --- | --- | --- | --- | --- | --- |
| Pooled | 456 | 829 | village_id; S0 | OriginalNA; N0ratioNA; no whole-row exclusion | Validated with source limitations |
| Annual | 912 | 829 | village_id+year; S0 | 2025 zero-accident village kept; fixedB repeated | Validated; not912 independent villages |

| Family | Pooled valid villages | Annual rows available | Numerators | Effective N (pooled city) | Limitation |
| --- | --- | --- | --- | --- | --- |
| T5 | 456 | 912 | All original mutually exclusive cell counts | 44212 | N0rawNA; joint common-denominator only; S0 |
| T24 | 456 | 912 | All original mutually exclusive cell counts | 44212 | N0rawNA; joint common-denominator only; S0 |
| C4 | 456 | 912 | All original mutually exclusive cell counts | 44197 | N0rawNA; joint common-denominator only; S0 |
| TC20 | 456 | 912 | All original mutually exclusive cell counts | 44197 | N0rawNA; joint common-denominator only; S0 |
| TL10 | 456 | 912 | All original mutually exclusive cell counts | 44197 | N0rawNA; joint common-denominator only; S0 |
| CL8 | 456 | 912 | All original mutually exclusive cell counts | 44197 | N0rawNA; joint common-denominator only; S0 |
| TCL40 | 456 | 912 | All original mutually exclusive cell counts | 44197 | N0rawNA; joint common-denominator only; S0 |
| WD24 | 456 | 912 | All original mutually exclusive cell counts | 34488 | N0rawNA; joint common-denominator only; S0 |
| WE24 | 454 | 912 | All original mutually exclusive cell counts | 9724 | N0rawNA; joint common-denominator only; S0 |

兩新表只取原S0骨架，一對一接現有U57 counts與calendar，來源與saved-file值重開一致；沒有全域complete case、低事故N、B2覆蓋或路寬NA刪里。B1是真年度，B2/B3是相同快照重複，MRT2026晚於期；912不是獨立912里。S0–S3／R20與原替代設施欄保留參照，U57全joint其他規格仍Unavailable，不宣稱均已準備。獨立Validator可從原source／flags直接核對所有九家族count及A10，不呼叫處理Helper。資料可供研究設計，並非核准模型自動輸入。

## G. Statistical Feasibility

| Method | Data | Technical status | Package support | Inference / pending |
| --- | --- | --- | --- | --- |
| OLS | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | statsmodels OLS / HC1 artificial test | Bounded fitted values not guaranteed; HC1 not spatial robust；baseline role/sample/functional form |
| Fractional Logit | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | GLM Binomial logit, artificial boundary / HC1 / AME tests | Quasi-mean estimating equations, not Bernoulli event independence; HC1 not spatial; AME average must match target；equal-village vs denominator weighting; district FE; finite/spatial inference |
| Grouped Binomial | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | GLM two-column artificial test | Trials weight the score; not equal-village fractional objective; overdispersion/dependence；trial likelihood/working mean; robust variance; effective denominators |
| Quasi-Binomial | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | Binomial GLM Pearson scale API; no distinct family selection | Scale estimate is not a separate true likelihood; HC/spatial/finite-sample implications require validation；dispersion treatment and compatible weights |
| T5/C4 categorical Multinomial Logit | Existing numerators / denominators and raw variables; eligibility per outcome | Requires further validation | MNLogit categorical artificial prediction simplex passed | API for categorical observations does not establish grouped count matrix or equal-village composition objective；grouped likelihood / village weighting / inference / zero-count cases |
| Grouped multinomial / equal-village composition | Existing numerators / denominators and raw variables; eligibility per outcome | Requires further validation | No validated production grouped likelihood / village-equal weighted implementation in this unit | Event-expanded categorical likelihood targets trial-weighted objective; cannot infer village-equal estimator support；Select/validate implementation in6.1; do not expand real events now |
| Poisson / PPML | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | GLM Poisson, log-offset / HC1 artificial tests | PPML robust mean conditions differ from Poisson full distribution; overdispersion diagnostic not an automatic switch; non-traffic offset；outcome count scope; offset; sandwich/spatial inference |
| Negative Binomial GLM fixed alpha | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | GLM NB alpha1 artificial test | Fixed alpha is assumed, not estimated by this implementation；whether justified alpha and estimand / inference |
| Negative Binomial NB2 estimated alpha | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | discrete NB2 estimated-alpha artificial test | Distinct likelihood/dispersion estimator; convergence alone not adequacy；distribution; alpha; dependence; marginal predictions |
| Area / valid accident / time offset | Existing numerators / denominators and raw variables; eligibility per outcome | Available with limitations | GLM offset API artificial; actual domains audited separately | log0 undefined; coefficient fixed1 is substantive; area is not traffic exposure；offset meaning; zero denominator exclusions matched-sample comparisons |
| Residual Moran I | Existing numerators / denominators and raw variables; eligibility per outcome | Requires further validation | esda/libpysal available | No model residuals yet; finite/spatial inference undecided；residual type / original W / zero isolates handling |
| Spatial HAC / Conley | Existing numerators / denominators and raw variables; eligibility per outcome | Requires further validation | No validated compatible estimator under current approved scope | Generic HAC or spatial regression API insufficient; no threshold chosen；implementation validation; estimand and bandwidth |
| District clustered covariance / FE / LODO | Existing numerators / denominators and raw variables; eligibility per outcome | Requires further validation | artificial OLS cluster API / fixed categorical design; no true-data fit | Only12 clusters; FE does not remove all within-district spatial dependence；finite-cluster inference and spatial residual strategy |

套件實際盤點：pandas 3.1.1、numpy 2.5.5、scipy 1.18.1、statsmodels 0.15.0、sklearn 1.9.1、geopandas 1.2.0、shapely 2.2.0、libpysal 4.15.1、esda 2.10.0、nbformat 5.11.1、nbclient 0.11.0。spreg、linearmodels與pysal總套件未安裝；libpysal/esda可用，未安裝新套件。一般HAC API不等於距離Conley，原變數Moran不等於未來迴歸殘差Moran；只有12區，區固定效果不能消除區內相依。沒有選距離門檻或重搜權重。

Frequency weights、variance weights、binomial trials、等里fractional score與AME平均權重分開；即使某些點估計相同，不能任意替換似然、df、scale或robust covariance。GLM NB固定alpha與discrete NB估alpha是不同實作。categorical Multinomial人工預測閉合，不能自動代表grouped count likelihood或等里組成目標已可用。正式方法／方程／推論均False。

| Decision | Current proposal | Approval |
| --- | --- | --- |
| 正式題目 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| Revision3.0完整方法契約 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| RQ最終措辭及編號 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| H6方向／估計目標 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| Outcome／Explanatory Registry | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| 樣本／缺失／權重 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| 模型方程式與組成識別 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| 推論／多重比較 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| 行政區固定效果與空間穩健策略 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| 年度及敏感度規格 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| 新Finding及Chapter5最終人工驗收 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |
| Unit6.1執行 | 見H6／spec候選及完整資料；需正式設計證據 | Pending; no6.1execution |

## H. Technical Delivery

正式分析Notebook遵教師Background欄位順序、套件、實際前十筆與全部使用數值／類別摘要；27個實際研究／稽核章節涵蓋建議28項（Background為首章），31 code cells／18內嵌PNG／0error。處理4格、pooled文件7格、annual文件6格也乾淨執行；四次review fit0，人工API不重做。SD ddof1、linear quantile，類別百分比用全部非缺失分母。14新圖＋4原圖精確SHA引用，20項要求有合併涵蓋；原EDA23圖保持，新補Other19碼及逐區24h兩種權重。人工概念圖明示非臺北估計值。

| Notebook | Clean kernel | Code cells | PNG | Errors | Review research fits | Seconds |
| --- | --- | --- | --- | --- | --- | --- |
| finding/taipei_research_framework_transition_pre_association_audit.ipynb | True | 31 | 18 | 0 | 0 | 6.62825966 |
| data/code/prepare_taipei_association_datasets.ipynb | True | 4 | 0 | 0 | 0 | 8.82330012 |
| data/processed/association/taipei_association_pooled_documentation.ipynb | True | 7 | 0 | 0 | 0 | 5.89864635 |
| data/processed/association/taipei_association_annual_documentation.ipynb | True | 6 | 0 | 0 | 0 | 5.06794 |

獨立51項來源／數值核對，另9項最終GMM／metadata／Notebook參照核對；23人工資料契約與16授權拒絕案例通過。72項技術驗收Pass，方法未可用狀態另列，沒有把未建真模型說成成功。這些不是假說、教師／全組或最終人工驗收。原helper沒有被重叫當獨立驗證。

既有Windows DSSI kernel沿前序連線流程執行，無ACL／安全／套件變更；字型快取權限提示未影響輸出。Boolean品質旗標原應按類別摘要，首次摘要遇NumPy boolean quantile限制後改以類別處理並完成乾淨執行；沒有改原資料。RQ圖多行重疊已簡化候選編號，GMM補充參照完成後更新保留計數圖。兩處來源索引檔名已改為實存case／H5 evidence表並核對SHA。

PROJECT只替換首組現行focus/constraints兩列並追加Unit5.8與六資料檔七欄表，還原該兩列後歷史前綴與起始bytes一致；舊未提交內容完整保留。DA詹明翰／DE謝子詮／PM曾翊涵為預定責任，三共同作者保持，Codex協助本輪程式／稽核／圖／文件；個別人工工作與教授／全組驗收未確認，未從Git作者推定。

Git維持main／HEAD／cached origin/main=`c0a59f45f34db5063d17086596824d15761fbcee`，stage空；tracked diff只有PROJECT，前序與本批次untracked待學生檢閱。未fetch、stage、commit、push、pull/reset/clean或分支操作；cached ref不是即時push證據。ModeA本地saved-file驗證；FullModeB／跨機器未驗證，固定ZIP與來源權利依賴保持。

## I. Unit6.1 Handoff

| Chapter | Role | Existing retained | Previous weight% | Proposed weight% | Additional work / status |
| --- | --- | --- | --- | --- | --- |
| 0 | 研究架構與方法 | True | 4 | 5 | U58版本化修訂與稽核；原技術成果保留；人工驗收另列 |
| 1 | 資料來源適用性 | True | 15 | 12 | U58版本化修訂與稽核；原技術成果保留；人工驗收另列 |
| 2 | 資料工程 | True | 15 | 15 | U58版本化修訂與稽核；原技術成果保留；人工驗收另列 |
| 3 | 事故描述與空間異質 | True | 11 | 12 | U58版本化修訂與稽核；原技術成果保留；人工驗收另列 |
| 4 | 描述性分群 | True | 11 | 9 | U58版本化修訂與稽核；原技術成果保留；人工驗收另列 |
| 5 | 外部比較與架構轉換 | True | 17 | 15 | U58版本化修訂與稽核；原技術成果保留；人工驗收另列 |
| 6 | 直接關聯 | False | 15 | 20 | 未授權；Unit6.1–6.5設計／探索／組成／負擔／空間年度；7整合、9交付；Pending authorization |
| 7 | 整合證據 | False | 4 | 5 | 未授權；Unit6.1–6.5設計／探索／組成／負擔／空間年度；7整合、9交付；Pending authorization |
| 8 | Prediction暫緩 | False | 0 | 0 | Deferred；Pending authorization |
| 9 | 最終交付 | False | 8 | 7 | 未授權；Unit6.1–6.5設計／探索／組成／負擔／空間年度；7整合、9交付；Pending authorization |

| Status | Result |
| --- | --- |
| U57 technical acceptance | Accepted by explicit Unit58 instruction |
| F+ direction | Approved |
| Full Revision3.0 / title / Chapter5 human acceptance | Pending |
| Finding01–04 | Original approved scopes preserved |
| Finding05 /06 | Qualified original-model student approval / independent06 |
| U57 methodological Finding | Unnumbered candidate; not approved |
| Deleted / new substantive / new technical fields | 0 /0 /0 |
| B2 /C4 modified | False /False |
| New clustering /original refits /real research fits | 0 /0 /0 |
| Synthetic API fits | 10 |
| New data | Pooled456×829 /Annual912×829 |
| ModeA /FullModeB | Validated /Unverified |
| Unit6.1 /Chapter6 /Git writes | Unauthorized /Not executed /0 |
| Human review | Pending; STOP |

可使用兩新資料、原始量、完整保留清冊、測量契約與方法可行性Registry討論6.1。尚需先定Outcome／X與有效分母、等里或trial目標、樣本／NA／權重、組成識別、Poisson/NB及offset意義、空間／有限12群／年度／多重比較與停止規則。H6六組僅前序探索啟發候選，未定方向、單雙尾或p-family。新版68%只是0–5建議權重合計，不是人工驗收／工時／評分；資料與方法限制沒有因進度百分比消失。

### 最後32項研究問題

| # | Question | Actual answer |
| --- | --- | --- |
| 1 | 原分群為主的研究架構是否已完成 F+ 方向轉換？ | 方向已正式轉為F+：連續事故特徵與環境直接關聯為主、分類為補充；完整Revision3.0方法與6.1執行未核准。 |
| 2 | 原研究成果可以保留多少？ | 原資料、固定里界、五Chapter4模型、GMM OptionC、Chapter3–5/U57及全部核准歷史均保留；1815前序檔與689歷史expected核對，PROJECT為唯一更新例外。 |
| 3 | 原研究問題與新版研究問題有何對應？ | 原RQ1→新1；RQ2→新5；RQ3→新5及2/3/4；RQ4→新6；RQ7→新2/3/4/6。RQ5環境分群與RQ6預測保留暫緩；新編號仍候選。 |
| 4 | Finding 01–06 如何納入新版研究？ | 01空間異質作核心描述，02–04分類／年度／GMM作次要方法與描述；05環境及06負擔依本次限定原模型有條件學生採用，不能移植U57或當直接關聯。 |
| 5 | Unit 5.7 是否值得形成新的方法論 Finding 候選？ | 值得保留未編號方法論候選：可解釋性、資訊損失及事件／年度可靠性分層；無讀者或直接關聯實證，未核准、不是Finding07。 |
| 6 | 原所有研究變數是否完整保留？ | 是。1357來源－欄位條目中833唯一既有欄union實體整合，原494欄union全部保持；來源補充／GMM／joint診斷精確參照。刪除0、實質新增0。 |
| 7 | 哪些變數適合未來核心模型？ | 五核心人口密度、高齡比、幼年比、OSM道路密度與major比為解釋候選；事故原始比例、完整T5/C4及負擔為outcome候選。正式納入Registry待6.1核准。 |
| 8 | 哪些變數維持補充或受限定位？ | B2觀測分區及Q/L/U受限補充；號誌／行穿／路寬為條件補充，MRT2026晚於事故期；死亡兩口徑、歷史密度及R20分開保留；不因保留而自動入模。 |
| 9 | 原事故比例是否具有可驗證的分子及分母？ | 有。A1八項、multi_injury及strict_intersection共10組均有原T、有效N、False/Missing與比例，獨立從原source flags及saved S0逐里核對；N0比例NA。 |
| 10 | T5、T24、C4、TC20 是否具備年度資料？ | 有，既有U57每家族均保留Pooled456及2024/2025各456列。2025一里N0不硬造組成；完整joint目前只有S0，其他空間規格未宣稱可用。 |
| 11 | C4 Other 包含哪些重要事故分類？ | Other主要為17車與車其他14510、12同向擦撞4720、15路口交岔撞3479筆；完整19個有效原碼、官方保存碼表名稱與兩種占比均列。15未知不入Other；未建C5/C6。 |
| 12 | 是否存在不需改變變數定義即可修正的資料品質問題？ | 本次只修四個U57報告引用與資料銜接metadata／顯示資格，未發現需全面重建前序資料的實質不一致。原碰撞／B2／NA／來源時點限制不改、不自行清除。 |
| 13 | 是否存在共同分母造成的統計風險？ | 有：共同面積、人口、有效事故N、組成閉合、J=Nvalid×mean及巢狀major線長。只登錄結構，未計真實B對A/C相關；offset不能自動消除數學依賴。 |
| 14 | 是否具備人口及道路原始量？ | 有：12/24月人口person-month分子分母、平均月人口、道路與major線長（m/km）、固定面積。均來自原精確欄，不由四捨五入比例反推。 |
| 15 | 是否具備適當的面積及事故有效分母？ | 有。原固定面積和268.550083831km²，EPSG3826原geometry.area分母；N44212、受傷有效44211及各特徵N分開。歷史面積年及適用旗標另保留。 |
| 16 | Pooled 與 Annual 資料是否一致？ | 一致。事故21920+22292=44212、受傷觀測和58663／有效44211；逐里所有T、N與完整cell加總一致。人口按person-month加總及12/24月平均，不平均兩年度比率。 |
| 17 | 是否存在不可直接進入統計模型的變數？ | 有：N0比例、部分缺失傷亡、路寬NA、B2完整未知分區、晚期MRT、來源情境字段、平滑／標準化／cluster診斷都不能未經角色／樣本／方法審查直接入模型。 |
| 18 | 原平滑及標準化分群特徵是否已與原始關聯分析資料區分？ | 已區分。新829欄表為原始量、比例、品質與現有分布；labels、GMMposterior、silhouette、平滑／Scaler／sqrt/Hellinger僅歷史參照，資料可完全不依clusterID使用。 |
| 19 | 哪些替代資料規格可供未來敏感度研究？ | 原Final S0–S3、R20只排明確True保留Unknown、低N旗標、B2覆蓋／L/U、固定／歷史面積與設施替代欄均有精確SHA參照。U57全joint S1–S3尚無，未重做GIS。 |
| 20 | Fractional Logit 是否具備必要資料及技術支援？ | 技術候選可行。statsmodels0.15 GLM Binomial可接受獨立人工0/1／fractional資料並完成HC1／未加權AME測試；真資料未fit。等里estimand、權重與空間推論待決。 |
| 21 | Grouped Binomial 是否具備合法分子分母？ | 原T與N合法，兩欄[T,N−T]人工API測試通過。trial分母加權與等里fractional目標不同，事件相依／過度離散及covariance契約仍待6.1。 |
| 22 | T5、C4 完整組成模型是否具有技術可行性？ | 資料T5/C4互斥完整、counts/N與零格已核對。categorical MNLogit人工預測和為1，但grouped count likelihood及行政里等權組成估計尚未驗證，不能只因API存在宣稱正式可用。 |
| 23 | Poisson 及 Negative Binomial 是否具備資料及套件支援？ | 有非負計數與套件；人工Poisson、GLM NB固定alpha及discrete NB2估alpha都可執行。兩NB不同，分布、dispersion、平均結構與推論規格未選；真研究fit0。 |
| 24 | Area Offset 及事故分母 Offset 是否可正確建立？ | 資料資格已核對：log(tA)全456/912有效，log(Nvalid)Pooled456／Annual911有效；年度N0一里不取log0。只準備domain，不代表unit coefficient或風險解釋適當。 |
| 25 | 現有環境是否支援適當的空間穩健推論？ | 部分支援。libpysal4.15.1/esda2.10.0人工Moran通過，原四權重保留；一般HC1／12區cluster API不是完整空間穩健推論，Conley型score/sandwich及距離設定仍未驗證。 |
| 26 | 哪些方法仍需要 Unit 6.1 進一步決定？ | Outcome/X搭配、等里或trial權重、完整組成識別、缺失matched samples、Poisson/NB與offset、行政區FE、殘差與空間/有限12群推論、年度／多重比較／停止規則都需正式設計。 |
| 27 | Unit 5.8 是否達到預期目的？ | 達到本單元授權目的：方向及限定採用版本化、變數完整保留、四勘誤、兩分析準備層、測量與方法稽核、Notebook及交接完成；不是Chapter6實際研究完成。 |
| 28 | 是否存在任何阻斷 Chapter 6 的問題？ | 未見阻斷6.1設計的資料不一致。實際建模前仍須核准完整契約，組成等里方法與空間HAC需驗證；缺交通暴露阻斷風險／因果解讀，完整actual-use取得／年份／權利仍Blocked。 |
| 29 | 是否有前序研究必須重新執行？ | 本次沒有證據要求重做原GIS、分群或Chapter5；四勘誤只影響引用。若未來設計選新資料或不同outcome，應先界定範圍再另授權，不全面重跑。 |
| 30 | 是否已具備進入 Unit 6.1 研究設計的條件？ | 具備資料及可審查候選，建議人工審閱後另行授權6.1設計。本次unit61_execution_authorized=False，立即STOP。 |
| 31 | 學生下一步應優先核准哪些統計方法？ | 先確認估計目標與Outcome/X／有效分母，再決定等里Fractional與trial加權對照、T5/C4 grouped實作、Poisson/NB與offset；同時決定空間／12區推論及多重比較，不能只核准套件名。 |
| 32 | 新版研究工作量應如何評估？ | 舊Roadmap73%保持歷史；新版0–5建議權重合計68%，其餘6/7/9為20/5/7%。這是待確認規劃估算，非評分、工時、精確完成時間或人工驗收比例。 |

### 72項技術驗收

| # | Criterion | Status | Evidence | Qualification |
| --- | --- | --- | --- | --- |
| 1 | Unit 5.7 最終學生審查正確登錄 | Pass | unit57_final_student_review.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 2 | Unit 5.8 執行授權正確 | Pass | unit58_student_approval.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 3 | F+ 研究方向正確 | Pass | research_framework_revision_3_0.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 4 | 原 Research Framework 歷史保留 | Pass | protected_artifact_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 5 | Revision 3.0 架構文件完成 | Pass | research_framework_revision_3_0.md | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 6 | Track A／B 主次定位正確 | Pass | research_track_role_amendment.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 7 | 新舊 RQ 對照完整 | Pass | research_question_crosswalk.csv | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 8 | 研究題目維持待核准 | Pass | research_title_proposals.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 9 | Finding 01–04 保持 | Pass | original_findings_01_04_role_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 10 | Finding 05 有條件採用 | Pass | research_finding_05_approved.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 11 | Finding 06 有條件採用 | Pass | research_finding_06_approved.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 12 | Unit 5.7 新 Finding 維持候選 | Pass | unit57_methodological_finding_candidate.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 13 | 四項數值差異完成核對 | Pass | unit57_numerical_errata.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 14 | 勘誤未破壞歷史成果 | Pass | protected_artifact_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 15 | 完整研究變數清冊 | Pass | full_variable_inventory.csv | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 16 | 所有既有研究變數保持 | Pass | variable_preservation_summary.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 17 | 無新增實質研究變數 | Pass | variable_preservation_summary.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 18 | A8 原特徵保持 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 19 | Dataset B1 保持 | Pass | population_measurement_contract.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 20 | Dataset B2 保持及限制完整 | Pass | association_source_suitability_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 21 | Dataset B3 保持 | Pass | road_network_measurement_contract.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 22 | Dataset C 核心及補充變數保持 | Pass | variable_preservation_mapping.csv | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 23 | T5 保持 | Pass | composition_closure_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 24 | T24 保持 | Pass | composition_closure_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 25 | C4 保持 | Pass | composition_closure_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 26 | TC20 保持 | Pass | composition_closure_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 27 | 其他既有聯合分布保持 | Pass | composition_closure_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 28 | C4 Other 稽核完成或據實限制 | Pass | c4_other_collision_audit.csv | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 29 | 資料來源適用性完成 | Pass | association_source_suitability_registry.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 30 | 原事故計數核對 | Pass | pooled_annual_reconciliation.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 31 | 原受傷計數及有效分母核對 | Pass | accident_burden_measurement_contract.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 32 | 事故比例分子分母合法 | Pass | accident_denominator_registry.csv | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 33 | 零分母及缺失處理正確 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 34 | 人口原始量契約 | Pass | population_measurement_contract.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 35 | 道路原始量契約 | Pass | road_network_measurement_contract.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 36 | 固定行政里面積契約 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 37 | 組成總和及邊際核對 | Pass | composition_closure_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 38 | 共同分母問題完整登錄 | Pass | shared_denominator_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 39 | Offset 資料資格確認 | Pass | offset_readiness_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 40 | 變數單位及尺度完整 | Pass | association_variable_scale_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 41 | Pooled 456里資料骨架 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 42 | Annual 912筆資料骨架 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 43 | Pooled／Annual 聚合核對 | Pass | pooled_annual_reconciliation.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 44 | 原始資料未覆寫 | Pass | protected_artifact_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 45 | 所有變數保留方式可追溯 | Pass | variable_preservation_mapping.csv | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 46 | 固定都市環境年度限制完整 | Pass | association_data_quality_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 47 | 原 S0–S3、R20 規格可追溯 | Pass | association_sensitivity_source_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 48 | 分群資料與關聯資料角色區分 | Pass | dataset_role_amendment.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 49 | 分析準備資料獨立 Validator | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 50 | Chapter 3 EDA 涵蓋稽核 | Pass | chapter3_eda_coverage_audit.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 51 | 必要描述性證據整合 | Pass | chapter3_supplementary_descriptive_evidence.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 52 | 原描述性研究證據保留 | Pass | protected_artifact_registry.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 53 | 統計套件盤點 | Pass | statistical_package_inventory.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 54 | 比例模型可行性 | Pass | chapter6_method_feasibility_registry.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 55 | 組成模型可行性 | Pass | chapter6_method_feasibility_registry.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 56 | 計數模型可行性 | Pass | chapter6_method_feasibility_registry.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 57 | 空間方法可行性 | Pass | spatial_method_feasibility.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 58 | 人工 API 測試與研究分析區分 | Pass | synthetic_method_smoke_tests.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 59 | H6 候選及其來源完整 | Pass | chapter6_hypothesis_candidates.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 60 | 正式模型規格仍待核准 | Pass | chapter6_model_specification_candidates.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 61 | 新版 Roadmap | Pass | research_roadmap_revision_3_0.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 62 | 工作量估算及限制 | Pass | research_workload_reassessment.json | 技術稽核完成；不是正式模型可用性或教師／全組驗收。方法與資料實際可用性另見Registry。 |
| 63 | 正式 Notebook 乾淨執行 | Pass | notebook_execution_analysis.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 64 | 獨立驗證完成 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 65 | 人工測試完成 | Pass | unit58_synthetic_contract_tests.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 66 | Checkpoint 及 manifest 完整 | Pass | unit58_checkpoint.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 67 | 原分群模型重新擬合次數為零 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 68 | 實際研究迴歸擬合次數為零 | Pass | synthetic_method_smoke_tests.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 69 | 未進行直接都市環境關聯分析 | Pass | unit58_independent_verification.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 70 | 未執行 Chapter 6 | Pass | unit61_handoff.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 71 | 未執行 Git 寫入 | Pass | git_final_state.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |
| 72 | Unit 6.1 人工審查交接完整 | Pass | unit61_handoff.json | 限本次授權及原始測量；新方法／6.1執行未核准。 |

### 正式成果與版本

- [分析Notebook](../finding/taipei_research_framework_transition_pre_association_audit.ipynb)；bytes=4,686,590；SHA `8b67c3b6e5d5a7ddc8dd7dc709e4dd5ab6ea54d5fde8aad8744767a676064212`
- [處理Notebook](../data/code/prepare_taipei_association_datasets.ipynb)；bytes=66,520；SHA `8c91ab61dc9e9199a84be444308d5f6aaaecb36ea07c576ca856b41bc31c514e`
- [Pooled資料](../data/processed/association/taipei_association_pooled.csv)；bytes=3,649,672；SHA `83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17`
- [Annual資料](../data/processed/association/taipei_association_annual.csv)；bytes=6,831,183；SHA `8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a`
- [Pooled文件](../data/processed/association/taipei_association_pooled_documentation.ipynb)；bytes=1,671,393；SHA `d7da1d515e09025c0954d624958c25136ead49380687bcf4b9eb0121d9864f78`
- [Annual文件](../data/processed/association/taipei_association_annual_documentation.ipynb)；bytes=1,671,493；SHA `2c717c46ecd90c9ba58ceba6b8f6eb2c1127b4d29e569668bb48b6009de5e4f4`
- [獨立Validator](../data/code/validate_taipei_association_ready.py)；bytes=16,661；SHA `9bc5d0a644ba714c64c181dc0cb2d927e08292217ed2e46a1aab453a867176c5`

[完整清冊](../finding/assets/taipei_research_framework_transition_pre_association_audit/full_variable_inventory.csv)／[來源mapping](../finding/assets/taipei_research_framework_transition_pre_association_audit/variable_preservation_mapping.csv)／[可讀架構](../finding/assets/taipei_research_framework_transition_pre_association_audit/research_framework_revision_3_0.md)／[勘誤](../finding/assets/taipei_research_framework_transition_pre_association_audit/unit57_completion_report_errata.md)／[方法Registry](../finding/assets/taipei_research_framework_transition_pre_association_audit/chapter6_method_feasibility_registry.json)／[unit61_handoff](../finding/assets/taipei_research_framework_transition_pre_association_audit/unit61_handoff.json)／[checkpoint](../finding/assets/taipei_research_framework_transition_pre_association_audit/unit58_checkpoint.json)／[delivery_manifest](../finding/assets/taipei_research_framework_transition_pre_association_audit/delivery_manifest.json)。Manifest逐檔bytes/SHA包括四Notebook、六資料／metadata、程式／圖／JSON/CSV、PROJECT；自身與兩份敘述報告排除避免循環。

**保存交付即STOP。學生先審閱Notebook、05/06限定採用、四勘誤、全部變數mapping、測量／共同分母／方法限制，再決定完整架構與是否另授權Unit6.1。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 5.8 framework transition and pre-association audit`。Codex未執行Git寫入或Chapter6。**
