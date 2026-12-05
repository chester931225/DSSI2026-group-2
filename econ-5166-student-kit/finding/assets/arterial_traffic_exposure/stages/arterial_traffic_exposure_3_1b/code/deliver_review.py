"""Documentation and saved-results notebook only; no source analysis or qualification."""
from common import *
import nbformat

def mdtable(headers,rows):return '| '+' | '.join(headers)+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows)
def main():
 assert not (O/'ATER_3_1B_Candidate_Coverage_Assessment.md').exists()
 ds=localrows(O/'district_coverage_audit.csv');env=localrows(O/'environment_whitelist_456.csv');q6=localrows(O/'q6_candidate_identity_registry.csv');pairs=localrows(O/'q6_unique_village_pairs.csv');gap=localrows(O/'environmental_coverage_gap_registry.csv');qq=localrows(O/'village_environment_quantile_coverage.csv');opts=localrows(O/'targeted_reinforcement_options.csv')
 dtable=mdtable(['行政區','全區里','原104','區內候選%','Q2','Q4','Q6','原104有效片段和km'],[[r['district_name'],r['all_villages'],r['candidate_villages'],f"{100*num(r['candidate_fraction_within_district']):.2f}",r['Q2_candidate104'],r['Q4_candidate104'],r['Q6_candidate104'],f"{num(r['candidate_effective_length_sum_m'])/1000:.3f}"] for r in ds])
 gtable=mdtable(['變數','候選範圍','全市範圍','其餘里低於／高於候選範圍','SMD：104−352'],[[r['label'],f"{num(r['candidate_min']):.4g}–{num(r['candidate_max']):.4g}",f"{num(r['all_min']):.4g}–{num(r['all_max']):.4g}",r['remaining_villages_below_candidate_min']+'／'+r['remaining_villages_above_candidate_max'],f"{num(r['primary_SMD']):+.3f}"] for r in gap])
 identity=mdtable(['ID','行政區／里','不重複同儕數','原104內同儕數'],[[r['village_id'],r['district_name']+r['village_name'],r['unique_peer_count'],r['original104_peer_count']] for r in q6 if yes(r['original104'])])
 pairtable=mdtable(['里對','道路／年／方向','原範圍列','雙方原104'],[[r['district_a']+r['village_name_a']+'／'+r['district_b']+r['village_name_b'],'、'.join(arr(r['road_families']))+'／'+','.join(arr(r['years']))+'／'+','.join(arr(r['directions'])),r['original_scoped_rows'],'是' if yes(r['both_original104']) else '否：含東榮里'] for r in pairs])
 text=f'''# ATER-3.1B — Candidate Coverage Gap Assessment

更新：{NOW}。有限、Outcome-blind涵蓋缺口診斷完成；待學生決定是否補強。

**原104里足以設計「已觀測都市幹道、指定日尖峰、原生方向活動及資料限制」的有限案例；不足以代表全臺北市都市環境或提供均衡、獨立的里級比較。若後續重視地理多樣性，建議先考慮B型內湖／文山的有限補強；若維持既有都市走廊範圍，A型不補強也合理。C型應由具體比較問題決定，D型廣泛擴展目前不建議。** 本輪沒有執行任何補強或選最終案例。

## 1. 基準、Git與Outcome-blind範圍

開始前確認main實際Commit為`{HEAD}`，提交訊息為`feat(ater): define traffic activity indicators and village eligibility`，其72個增量檔Git blob與ATER-3.1A預期身分相符。唯讀`ls-remote`取得origin/main同一提交，故本輪開始時已確認實際Push；不是僅依cached ref判斷。本輪沒有Stage、Commit、Push、Pull、Merge、fetch或切分支；結束時只核對本機Git，不把開始時遠端證據說成永久最新。詳[Git前檢](git_preflight.json)。

事前[Protocol](assessment_protocol.json)與[33個來源pins及實際欄位白名單](source_input_pins.json)在計算前封存。456里、12區、原104身分、218正Base6、20幹道、99有向來源配對、95／95車種資格、65嚴格跨年及56.949km原幾何皆沿用；Q1–Q7沒有重訂。原104的Q1–Q7仍104／77／104／102／101／11／27；10／50／100／200m敏感度104／103／102／95亦不改。

環境值僅從純環境B1 pooled、B3及既有拓樸補充層，以`usecols`讀ID、區里、RD、MR、JF、人口密度、高齡比例、固定里面積、原道路／主要道路／JF相容道路長及普通交會Node數。沒有讀事故Outcome、事故數、傷亡、組成、預測、殘差或分群；沒有載入較寬的事故整合表。來源值是既有操作定義，並非新測量或因果認證。固定里界只作原多邊形繪圖，沒有GIS疊合、重建路徑、吸附或新增座標。沒有解析原XLSX或交通量數值。

## 2. 地理涵蓋：市中心集中，不能假裝全市配置均衡

{dtable}

大安32、中山18、大同14，共**64／104（61.54%）**；這三區在全市為120／456（26.32%）。這是按現有候選最多三區計算的描述，沒有新增「法定市中心」邊界。原104涵蓋10區；內湖39里及文山43里均無候選。六個優先檢視區共有231里（全市50.66%），但只有13候選（候選池12.50%）。士林3／51、北投2／42、萬華3／36明顯配置較少；南港5／20為25%，其問題較偏單年度而非單純比例低。不能把六區都籠統稱作郊區。

上表有效長是**每里既有物理代理線聯集長的區內加總**；不是獨立路徑數、實測監測長或交通量。0候選區的片段和0是本固定Pilot紀錄，里內真實交通量與實際監測仍未知。無候選時中位／最小／最大長度為NA，不補0。[逐區清冊](district_coverage_audit.csv)另完整列Q1–Q7、全區資格與候選資格、有效長總和／中位／範圍；兩個分母不可混用。

![原104與Q6分布](figures/02_fixed_village_candidate_map.png)

## 3. 都市環境多樣性：共同區間都有，但尾端與配置不均

三組固定為全456、原104、其餘352，每里等權；完整Mean、Median、樣本SD（ddof=1）、Min／Max、P10／P25／P75／P90在[分布表](village_environment_distribution_comparison.csv)。沒有以面積、人口或交通量再加權，沒有迴歸、分群、檢定、p值或信賴區間。RD使用原effective道路長／里面積，MR使用原Base6 effective長／原道路長；JF使用普通Node數／原相容inclusive道路長，三種分母不互換。人口為既有2024–25 pooled登記人口，不能當事故當事人或實際交通暴露。

主要SMD=(104均值−352均值)/sqrt((s104²+s352²)/2)。另在[SMD表](village_environment_SMD.csv)列104對456及352對456，但它們與全市參照重疊，只是補充描述，不當獨立樣本推論。沒有用慣用門檻把里評分、配平或判顯著。十個環境欄皆有完整值；未來缺值與分母0仍應NA。

{gtable}

道路密度差異最明顯：候選均值32.242、其餘24.037km/km²，SMD約+0.990；候選最低11.800km/km²以下尚有57里。固定里面積大於候選最大2.309km²的24里也未入候選。人口密度兩端、JF兩端、道路長及交會數尾端同樣有未涵蓋範圍。這些是**已觀測環境支持域缺口**，不是估計出的選樣偏差、因果效果或必須擴至每個極端的指令。JF均值SMD約0.043也不能掩蓋其兩端37里缺席。

全市共同20／40／60／80百分位採線性插值；相同值不拆組，等於切點歸較低組。**每個全市非空五分位區間均至少有一候選**，但RD最低區間僅1／92、最高區間39／91；里面積最高區間僅6／91，配置仍不均衡。MR及主要道路長皆有238個0，前兩切點同為0，保留Q2=(0,0]結構空組，該格配置率為NA；不能把它叫缺乏候選的環境區間。另列ZERO_MASS／MISSING，零值列與分位重疊，不能加成第六個互斥組。詳[分位覆蓋](village_environment_quantile_coverage.csv)、[逐里分位](village_environment_bin_assignments.csv)及[尾端ID清冊](environmental_coverage_gap_registry.csv)。

![共同五分位配置](figures/04_common_quantile_representation.png)

## 4. Q6：11個原候選、8個池內里對，沒有增加獨立樣本

以原**完整版**`village_pair_source_dependency.csv`、原40個compatible peer scopes及既有來源／原邊清冊逐範圍核對，沒有改Q6。原104的完整11里為：

{identity}

全456另有原104外的松山區東榮里（6300100003，原微小片段警示），與江寧里有比較範圍；它不因此加入104。全體12個Q6里形成**9個不重複無序里對，其中8對雙方都在104**；池內11里皆至少有一個池內同儕。

{pairtable}

須分開四種數量：**9個里對、6個不同邏輯比較配對、12個既有有向來源區段、40個原比較範圍／觀測組合**。沿原有來源在Base6／Expanded8／Urban的表達分別8／40／40，共88個版本化lineage列；88不是新Q6資格，也不是88對獨立樣本。里對與邏輯比較配對是多對多關係，同一來源區段可跨里使用。詳[原範圍核對](q6_comparable_peer_audit.csv)、[去重里對](q6_unique_village_pairs.csv)及[版本lineage](q6_versioned_lineage_representations.csv)。

全部範圍來自2025年的南京東路、忠孝東路、民權東路；兩車種及07–09／17–19逐範圍分開。民權東的日期regime是兩端2025-06-12，忠孝東為兩端06-26；南京東包括有序06-19／06-26及反向的06-26／06-19。兩里需有完全相同的**有序兩端日期集合**，並非要求兩個端點一定同日，更不宣稱同步觀測。道路、年、方向、車種、窗、日期的完整條件保存在40列，不能用同道路／同年概括。

每個範圍重新確認兩里沒有直接共用端點、canonical原生來源ID、原有向邊或邏輯來源配對。排除114EI022 A機車的兩個未解來源ID後，**40列全保留、9里對全成立、8池內里對不變**，因為這些Q6範圍本來未用該兩個來源。這不是解除EI022的語意警告，也不是改寫原Q6。全域依賴分類仍可顯示同工作簿或其他範圍共享；局部無直接共享不能推出統計獨立。

Q6也不保證環境相近。[逐特徵差](q6_peer_environment_similarity.csv)對9里對×10環境欄列原值、差／全456 SD及共同分位。例精忠／江寧RD差22.778km/km²，約2.298個全市SD；精忠／下埤約1.907SD。沒有合成環境相似分數、設定新配對門檻或挑最終案例。共同分位相同也不是已匹配。

![Q6環境差](figures/06_Q6_environment_differences.png)

## 5. 既有未使用道路：metadata候選不能當新增資格

重用ATER-1／2／2B／2C既有202道路家族、官方525分檔清冊、2,295拓樸診斷、原Node相容里、排序／選樣及失敗metadata。既有細審來源身分去重為167站年（包括TV-P1的不同範圍）；僅表示曾做某種詳細審查，不代表任何新方向已合格。本輪不讀原交通量、沒有新增Node、路徑或GIS疊合。

[全體metadata篩查](all_existing_road_metadata_screen.csv)保留202家族；[地理缺口候選](unreviewed_road_reinforcement_candidates.csv)57個道路×區域列；[逐來源年度](reinforcement_station_year_metadata.csv)520道路×來源記錄可跨道路重複，不能當工作成本。[區內端點證據](district_specific_saved_endpoint_pairs.csv)236列只是在**已保存**可達配對中，至少一端原Node相容該區；只有另列`both_endpoint_Node_candidates_in_district`才是兩端皆相容。原道路清冊的可達列數是全道路家族範圍，不能拿來聲稱區內連續長度。這些表未宣告任何新里、新站或新路徑合格。

| 缺口 | 既有可考慮道路 | 證據界線與停止理由 |
| --- | --- | --- |
| 內湖0／39 | 內湖路、康寧路、舊宗路、文德路 | 有未審年度／原Node metadata；成功路歷史失敗仍在，堤頂／市民不能把同名高架主線當地面幹道 |
| 文山0／43 | 興隆路、辛亥路、秀明路 | 有同年保存端點；木柵既有G2／失敗不自動修復；汀州局部tertiary不能因別處secondary升格 |
| 士林3／51 | 延平北路、環河北路、既有中山北路北段候選 | 有局部secondary及端點，但快速道路、橋頭／grade與來源方向仍未審；仰德等單站不夠串聯 |
| 北投2／42 | 既有承德／文林北剩餘範圍、大度路清冊 | 道路家族別處可達不保證北投可達；A001定位與晚峰缺格不變，大業等單站不足，不承諾補出一條合格區段 |
| 南港5／20 | 向陽路、八德路、東新街及既有南港路 | 區內metadata存在；原G2、跨年站號錯接、局部道路類別及日期仍有阻礙 |
| 萬華3／36 | 和平西路、西園路、萬大路、艋舺大道 | 有primary／secondary端點；偏密集都市環境，增加地理數量不等於填補低RD／大面積尾端 |

「未審家族」標籤只指未列入ATER走廊Pilot；不表示該路每一份來源從未看過。大度路等早有TV-P1或路段站審查，應以逐站年ledger為準；重新審方向／範圍仍計成本。

## 6. 信義、敦北及仁愛的特定缺口

**信義計畫區跨年：** 既有SI023信義／市府、SI024信義／莊敬只在2024以該完整身分出現，2025同號改為民權東／瑞光、民權東／舊宗。南港NI010／NI011同樣在2024分別是成功／金湖／金龍及承德／石牌，2025才為南港／向陽及南港／經貿一。逐對[缺年度清冊](existing_qualified_corridor_missing_year_metadata.csv)8列均未找到目標年度相同完整代理身分；不是斷言全網站沒有任何別名同址資料，也不能重用站號硬接。此時不能給一個假定成功的補審站年數；C_XINYI／C_NANGANG成本NA，先做另授權的身分metadata閘門。

**敦化北小型車：** 原2C報告曾以車種通行限制解釋部分車種差異，本輪讀到的已保存mode驗證中，敦北小型車128個版本化路徑／年／窗列皆無prohibited／uncertain，反而機車有30列prohibited。已保存Urban小型車未通過列為方向／範圍缺證24、平行或不連續／多處候選16、非相鄰8。故**現有metadata不足以將小型車缺口一概歸因禁行**，也不足以認證其路徑成功；這項敘述與表格落差列入待審，沒有改舊報告、升格小型車或重審GIS。詳[模式表metadata](dunhua_north_existing_mode_barriers.csv)、[特殊缺口原因](special_core_gap_metadata_audit.csv)及[本輪澄清](evidence/metadata_clarification.json)。

**仁愛替代來源：** 原共有核心失敗維持；另從已保存前篩找到不同端點配對，具體可考慮EI037仁愛／金山南與EI038仁愛／新生南，2024／25共4站年（2未細審、2重新審範圍），保存候選距離431.726–468.022m。此配對不同於原失敗端點組合，但可達候選不證共有連續鏈、方向、車道或車種通行。52個[不同既存端點候選](distinct_saved_alternative_endpoint_candidates.csv)跨信義／敦北／仁愛，不是52個已修復區段。此輪只提供來源與成本，不計算新路徑。

## 7. 補強方案與必要性

[決策矩陣](reinforcement_decision_matrix.csv)及[逐方案清冊](targeted_reinforcement_options.csv)分開研究目的、地理／環境效益、現存證據、站年、成本與不能保證之處。以下都是**供人工選擇的示例範圍，不是已授權新選樣或執行計畫**。

| 方案 | 可解決的問題／預期改善 | 既有來源與詳細審查成本 | 建議及不能保證事項 |
| --- | --- | --- | --- |
| A 不補強 | 在既有都市走廊內，按Q2／Q3／Q4或限制敘事設計案例 | 0新增站年；保留原104及依賴 | 可以；必須明示地理／環境支持域，不能要求全市代表性或把Q6當獨立 |
| B1 內湖路 | 補全區無候選的地理缺口 | 2025 EI098內湖／文德、NI001內湖／基湖；2未細審站年 | 有保存兩端原Node與可達metadata；先檢查定位、grade、方向及八格，不保證任何新增合格里 |
| B2 興隆路 | 文山地理空白，兼檢查較低RD範圍 | EI101木柵／興隆、EI110辛亥／興隆，2024／25；4未細審站年 | 兩端保存metadata；不能因路名或原Node就認為已合格 |
| B3 選配和平西 | 增加萬華局部來源 | 2025 I019和平西／艋舺、SI004西園／和平西；2站年 | 不是填低RD或大面積尾端的優先方案；不自動與B1／B2合併授權 |
| B4 選配延平北 | 士林局部及更低RD／較大里面積metadata潛力 | 2025 EI129洲美快速／延平北七段、NI013延平北／環河北／社中；2站年 | 橋頭／快速道路及grade衝突需先停看；不承諾平面相容 |
| C 比較資格 | 只補具名問題：Q6、跨年、雙車種或仁愛替代 | 仁愛示例4站年；信義／南港精確年度身分未成立，成本NA；敦北與Q6先metadata閘門，之後至多4站年各別方案才可另封存 | 不預設所有子方案都做；不改Q6、不保證新增同儕或跨年 |
| D 廣泛擴展 | 若目標是全市／山區低密度或極大里等目前不支持的母體，須重新設計來源與抽樣 | 尚無足以估算的選樣；成本未知 | 現階段不值得只為增加里數展開；公開清冊即使全解析也不保證缺日期／來源獨立或代表性 |

**B1＋B2的示例詳細成本為6個唯一站年**，並非道路×方向×車種×窗重複相加；不是本輪已做6站年。這兩組全為尚未細審身分，但將來重審原站新方向也應計成本。仁愛4站年包括重新審範圍，不能當全免費重用。先檢查metadata阻礙、再封存實際選樣／失敗停止閘門；未達就保存失敗，不替換成結果較好的道路。此處沒有虛構工時、預估合格新里數或新增流量。

環境效益也有限：B1端點相容里RD約11.827–19.733，**沒有低於原候選最低11.800**；B2約10.667–33.261，可能接觸低端，但相容里面積最大僅0.627km²，不能填補>2.309km²的24里面積尾端。B4相容里RD約9.47–25.01、面積至2.544km²較接近兩個尾端，卻帶有尚未解的快速道路／橋頭風險。這些只是原Node相容里的環境值，不是未來合格路徑的行政里清單。**因此地理補強和環境極端補強是不同目的，不能以預期里數代替問題。**

Q6補強可重用41個既有同日≥4站metadata群組作初步搜尋，但「四站同日」只是可能的規劃形式，不是新Q6門檻；原Q6也允許相同有序混合日期regime。沒有符合精確範圍與無直接共享的來源集合時應停止，不應放寬為同道路或不同站號即可。11個Q6里目前僅三條路、2025，若後半部要求不同區或跨年的來源不共用同儕，現有資格確有具體缺口；若只是走廊內相依案例，未必需要以增加Q6數為目標。

## 8. 是否足以進入後續案例設計？

**可以提交有限的ATER-3.2設計審查，但尚不執行。** 原104的77跨年與102雙車種是「至少有一個合格範圍」，不是全部道路、時窗、方向與年份皆可比；必須先用具名來源與Q條件定義問題。若只需既有都市走廊的有限案例，A合理；若學生希望案例能包括內湖／文山，B的有限試驗比直接廣泛擴展更可控；若核心問題是跨年、車種或同儕，先選C的具名缺口。地理、環境、比較用途三者不能用單一候選數取代。

Q5及Q6不代表統計獨立；長度加權仍按道路、方向、年、車種、窗及端點日期分層，沒有單一里交通量綜合分數。114EI022 A機車的非整數原保存值、`unadjusted_count_proxy` NA與排除診斷維持，沒有因Q6排除結果不變就解除限制。全年暴露、AADT、VKT、事故率、全截面與去重車輛仍不具資格。

## 9. 圖表、重現、獨立驗證與停止

[7張圖索引](figure_registry.csv)涵蓋行政區、固定里／Q6、SMD、共同分位、環境ECDF、Q6環境差及同儕示意網絡。圖沒有網路底圖；Q6網絡的佈局是示意，不是調查座標。灰色代表原固定Pilot未入該資格或結構空組，不代表真實交通量0。OSM署名及原來源身份保留；沒有新增再散布授權或改原ODbL義務。

程式順序：`code/freeze.py`（僅首次）→`environment_audit.py`→`q6_audit.py`→`reinforcement_metadata.py`→`target_options.py`→`metadata_clarification.py`→`make_figures.py`→`deliver_review.py`→`execute_review.py`→`verify_assessment.py`→`seal_package.py`。已完成檔拒絕覆寫；`metadata_clarification.py`僅保存本輪草稿並修正metadata敘述，不改原成果。來源與兄弟目錄結構由pins固定；重建請用獨立副本，不呼叫原研究producer。程式只作本輪有限描述及metadata診斷。

[Review Notebook](ATER3_1B_Review.ipynb)以原DSSI乾淨kernel只讀本輪已保存表／圖，不觸發原研究、XLSX、GIS或網路。[獨立驗證](independent_verification.json)以另一套標準庫排序插值、均值／樣本SD、SMD與分位分類核對，並檢查456／104／352、Q6逐範圍無直接來源共享、EI022排除、metadata身分／成本、原33來源SHA、原3.1封存及72正式副本、控制檔與Git。[output manifest](output_manifest.json)只封存本輪新輸出，不覆蓋舊seal。技術驗證不代替人工研究接受、現場真值或統計識別。

[處理紀錄](processing_attempt_log.json)保留本輪純工程中斷與更正。沒有因結果調整資格／門檻、沒有刪失敗、沒有把未知值補0。原來源、PROJECT、AGENTS、ignore、原manifest與expected SHA保持；沒有Git寫入。**完成即停止，等待學生決定是否有限補強；正式87%，P21 STOP，不進入ATER-3.2。**
'''
 write('ATER_3_1B_Candidate_Coverage_Assessment.md',text)
 write('README.md','''# ATER-3.1B：候選涵蓋缺口評估

先讀[完整報告](ATER_3_1B_Candidate_Coverage_Assessment.md)；本輪只有描述性診斷，未執行補強或選里。

- `assessment_protocol.json`、`source_input_pins.json`：事前規則與逐檔欄位白名單。
- `district_coverage_audit.csv`、`village_environment_*`、`environmental_coverage_gap_registry.csv`：456／104／352、共同分位與尾端缺口。
- `q6_*`：原Q6身份、9去重里對、40範圍及88既存版本表達；不是獨立樣本。
- `unreviewed_road_reinforcement_candidates.csv`、`district_specific_saved_endpoint_pairs.csv`：原metadata候選，沒有新增資格。
- `targeted_reinforcement_options.csv`、`reinforcement_decision_matrix.csv`：供人工選擇的成本與限制，不是新執行授權。
- `figure_registry.csv`、`figures/`、`ATER3_1B_Review.ipynb`：只讀保存結果審閱。
- `independent_verification.json`、`output_manifest.json`：本輪技術核對與新seal，不覆蓋歷史。

CSV UTF-8 BOM，清單／字典為JSON；未知留空。零候選是固定Pilot紀錄，非真實無流量。Q2／Q6資格與圖上分位Q1–Q5是不同概念。分位零值列重疊，結構空組NA；不可自行加總。所有原始來源不在本包；依pins恢復兄弟目錄，重建須獨立副本，不呼叫原producer。

正式87%，P21 STOP。等待學生決定，不自動補強或進入ATER-3.2。
''')
 schemas=[]
 for pp in sorted(O.glob('*.csv')):
  rr=localrows(pp);schemas.append({'file':pp.name,'rows':len(rr),'columns':list(rr[0]) if rr else next(csv.reader(pp.open(encoding='utf-8-sig'))),'missing_policy':'Blank unknown scalar, not0; JSON list fields distinguish empty sets','unit_and_meaning':'See protocol/report and explicit column suffixes; no monitored traffic coverage or independence'})
 save('output_schema_registry.json',{'created':NOW,'tables':schemas})
 nb=nbformat.v4.new_notebook();cells=nb.cells
 cells.append(nbformat.v4.new_markdown_cell('''# ATER-3.1B — Saved Results Review

**Author:** 研究團隊；Codex協助有限資料診斷與技術驗證。  
**CreatedAt:** '''+NOW+'''  
**Motivation:** Outcome-blind檢查原104候選的地理、環境及比較資格缺口。  
**MainFindings:** 地理集中；全市非空共同分位都有候選但尾端不足；原11個Q6對應8池內去重里對。  
**FutureDirection:** 學生可選A不補強、B有限地理補強或具名C；本輪不執行。87%，P21 STOP。

只讀此包保存結果；沒有原始XLSX、事故、GIS重算或網路。有限母體描述，不作檢定或CI。'''))
 cells.append(nbformat.v4.new_code_cell("from pathlib import Path\nimport json, pandas as pd\nfrom IPython.display import display, Image\nROOT=Path.cwd()\nassert (ROOT/'assessment_protocol.json').exists()\ndef read(name): return pd.read_csv(ROOT/name,dtype=str,keep_default_na=False,encoding='utf-8-sig')\nprint('Saved-result review only; pandas',pd.__version__)"))
 cells.append(nbformat.v4.new_markdown_cell('## 來源與資料文件\n逐檔來源／SHA與欄位白名單已事前固定。此Notebook只讀本輪副本；下列先呈現十列及全部十個環境變數的三組摘要。'))
 cells.append(nbformat.v4.new_code_cell("pins=json.loads((ROOT/'source_input_pins.json').read_text(encoding='utf-8'))\ndisplay(pd.DataFrame([{'source':r['relative_path'],'columns':r['columns'],'purpose':r['purpose']} for r in pins['files']]))\ndata=read('environment_whitelist_456.csv')\ndisplay(data.head(10))\ndisplay(read('village_environment_distribution_comparison.csv'))"))
 for title,files,figure in [
 ('地理涵蓋',['district_coverage_audit.csv'],'02_fixed_village_candidate_map.png'),
 ('共同環境分布與尾端',['village_environment_SMD.csv','environmental_coverage_gap_registry.csv'],'04_common_quantile_representation.png'),
 ('Q6身份及去重',['q6_candidate_identity_registry.csv','q6_unique_village_pairs.csv'],'06_Q6_environment_differences.png'),
 ('有限補強選項',['reinforcement_decision_matrix.csv'],'01_district_coverage.png')]:
  cells.append(nbformat.v4.new_markdown_cell('## '+title+'\n保存全表以CSV為準；圖與列不代表獨立流量樣本或新增道路資格。'))
  cells.append(nbformat.v4.new_code_cell('\n'.join("display(read('"+f+"'))" for f in files)+"\ndisplay(Image(filename=str(ROOT/'figures'/"+repr(figure)+")))"))
 cells.append(nbformat.v4.new_markdown_cell('## 停止點\nB1＋B2示例成本6站年，尚未執行。未新增任何道路／站點／資格，未選里，未讀Outcome。正式87%，P21 STOP，等待人工決策。來源語意及非獨立限制見完整報告；技術驗證另檔，不代表研究接受。'))
 nb.metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python'}}
 with (O/'ATER3_1B_Review.ipynb').open('x',encoding='utf-8') as f:nbformat.write(nb,f)
 print('Report, README, schemas and saved-results notebook created')
if __name__=='__main__':main()
