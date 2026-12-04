# Chapter 7 Batch 1 — Units 7.1–7.3 Completion Report

2026-12-03；繁體中文；Mode A saved-output review。**技術交付待學生審查；正式進度75%；保存交付即STOP。**

## A. Executive Summary

本批次已完成Unit7.1–7.3的隔離資料、73個新模型、同樣本比較與反證交付；4次小型人工方法測試通過，沒有修復或失敗。交會頻率J/L在控制原五項X、行政區與面積後，仍提供有限的額外條件關聯：每增加1節點/km，事故總數與受傷觀測人次的條件平均約增加3.01%與3.33%，原道路密度關聯仍保留。路口事故數約增加4.24%、非路口約0.97%，與等里路口比例增加1.65pp可作相容但不同目標的描述，不能解釋為事故轉移。非路口效果在刪北投後反向，且改用J+U後明顯增大；主要道路比例的路口比例關聯亦不穩定。建議將有限的完整時間與位置組成列為下一階段審查提案，降低單向非路口及嚴重度故事的優先序。OSM節點不是真實路口真值，缺交通暴露；固定城市的可靠推論資格未建立，SE、CI、Wald與p均為NA。正式進度維持75%，候選不是新Finding，7.4以後尚未執行。

## B. Unit 7.1 — Research Design

學生已接受Chapter6的Orange限制並有條件驗收，結束空間推論方法搜尋；原174個有效Model ID、222次真實嘗試、14,000 MC及11項正式NA保持。Roadmap4.0將0–6章配置75%、第7章15%、第8／9章各5%；舊88%為歷史配置，不是撤回成果。本輪完成不自動分配7.1–7.3權重或人工驗收。正式中英文題目保持，新聚焦題目只供Chapter8審查。

新研究是受前序結果啟發的聚焦探索延伸，並非原研究預註冊。FRQ1–4依序問JF額外資訊、四負擔尺度、位置件數與比例、定義／年度／區域反證。RD為原effective L/A；MR為原六類major effective L/同一L；JF為原普通Node J/相容inclusive L。原15道路類別及motorway、motorway_link、primary、primary_link、trunk、trunk_link六類保持。原／相容路長最大相對差約1.01e-13，僅儲存精度，無須新增重複長度模型；不能外推成一般邊界政策恆等。J+U不是路口真值上界；相容分母恆等式只在相同L與A成立。

456里、12區、兩年912列；44,212筆原S0事故中，位置有效44,197=路口26,899+非路口17,298，未知15獨立保留。受傷觀測和58,663、受傷有效事故44,211分開。2024位置有效21,914、未知6；2025有效22,283、未知9。原A8、TL10、日×里與source key逐列核對；當次時間皆有效，不能推論所有來源永遠相同。未因碰撞類型篩位置分母。合法count零值保留；2025的零位置分母只在fraction排除，count仍456里。原分類包含路口附近，沒有把事故配對到OSM Node。

六個X設計均滿秩；JF加自由logA最大連續VIF5.867998，無自由A為2.990379。原五X、行政區與高leverage里保留。JF與RD r=.471454、rho=.421067，不代表獨立測量。事前以同區、五控制z距離≤2的最多10鄰里、至少8鄰里及兩JF端點皆在局部區間定義支持；131里、11區支持P25=6.177314至P75=9.580224（IQR3.402910），只在這131里標準化。JF+1局部區間支持257/456；全樣本AME為局部導數，不能當全市可行介入。此操作性區間不證明joint positivity。

十份研究契約、73規格、數值門檻、支持、預算與停止條件均在首個模型前封存。原7個基準／fraction精確比對sample、X、response、FE、weights及offset後重用；bridge0、長度敏感度0有明確不適用理由。模型控制原人口三項、RD、MR及原區碼FE；full sample參照63000010，LODO依保留區碼重定參照但不改投影。Count工作權重為1，own denominator與offset分開。PPML先查正計數列滿參數秩的有限解充分條件；原score/W≤1e-7、H最小值/W>1e-10、condition<1e12、|θ|≤25等門檻不變。

## C. Unit 7.2 — Road Network & Accident Burden

| Outcome              |   J/L CMR |   J/L count AME |   J/L rate AME |   原 RD CMR |   新 RD CMR |   原 MR CMR |   新 MR CMR |
|:---------------------|----------:|----------------:|---------------:|------------:|------------:|------------:|------------:|
| 事故總數             |   1.03009 |        2.87444  |   nan          |     1.30938 |     1.29948 |    1.05105  |     1.08028 |
| 受傷觀測人次         |   1.03334 |        4.21969  |   nan          |     1.30994 |     1.29904 |    1.06268  |     1.09549 |
| 事故空間集中         |   1.1032  |        9.52262  |    20.7596     |     1.55941 |     1.46851 |    0.974923 |     1.0827  |
| 每件有效事故受傷負擔 |   1.00251 |        0.323013 |     0.00332908 |     1.00191 |     1.00063 |    1.01125  |     1.01396 |

全部N456且數值合格。RD展示增量+5 km/km²、MR+10pp、JF+1節點/km。CMR=exp(展示增量係數)，CMR百分比=100×(CMR−1)；局部AME是導數乘增量，與有限變化不同。count AME依序為事故件／里／兩年、受傷觀測人次／里／兩年、事故件／里／兩年、受傷觀測人次／里／兩年；第三列另報件／年／固定km²的模型率AME，第四列另報觀測受傷人次／受傷有效事故。自由logA與固定offset研究目標不同，人口／面積／道路皆非交通暴露。

同樣本全部原五X與JF的係數、原始尺度、CMR、百分比、count／rate AME及絕對差保存CSV。相對改變以原係數絕對值作分母，原值<.01或轉向時抑制；例如集中模型MR原−2.5077%變+8.2700%，不能報成單一巨大改善百分比。原RD事故總量CMR從1.309382到1.299476、AME26.1350到25.3987，方向保持；這些差異不識別混淆、機制或中介。

131支持里JF由P25至P75的模型標準化平均，事故數85.4188→94.4860（+9.0672件），受傷觀測人次112.3249→125.5888（+13.2639）；集中模型count+28.8781件、rate+58.8998件／年／km²；有效事故受傷count+1.07988人次、rate+0.011309人次／有效事故。各保留自己的控制與offset，不是兩個實際觀測組的差，也不是政策效益。JF總量關聯幅度小於本研究RD展示增量，但增量單位不同，不作效果大小排名的正式比較。

## D. Unit 7.3 — Intersection & Nonintersection

以下前三欄為條件平均乘數CMR，最後一欄為等里fraction AME（pp）；各增量見變數欄。六個baseline／topology count均數值合格，完整五X比較另CSV。

| Variable       |   位置有效V CMR |   路口I CMR |   非路口O CMR |   路口比例 AME pp |
|:---------------|----------------:|------------:|--------------:|------------------:|
| RD +5 km/km²   |         1.29948 |     1.31317 |       1.28246 |         1.61516   |
| MR +10pp       |         1.0803  |     1.07167 |       1.09031 |         0.0885505 |
| J/L +1 節點/km |         1.03002 |     1.04239 |       1.00972 |         1.65148   |

JF的路口點估計相對較大；兩類件數皆為正，不能把比例上升說成非路口件數必然下降。RD的兩類件數皆正；MR在計數條件平均為正，但等里路口fraction僅+0.088551pp且刪區不穩，不應寫成穩定提高路口比例。跨模型係數大小不同不是正式異質性檢定；計數含自由面積、fraction遵原REG-S3無自由A，估計權重／目標亦不同。

城市觀測事故加權I/V=0.608616；觀測等里比例=0.611319；等里fraction預測=0.611319；等里平均μI/(μI+μO)=0.619410；總預測計數之比=0.608616。均值相近源自不同校準與加權，不能互換估計目標。獨立模型μV−(μI+μO)最大絕對差8.468022件、RMSE1.113862；全市平均差接近零不等於逐里加總成立。本輪沒有強迫獨立模型預測閉合。

## E. Robustness

J+U替代定義7個規格皆合格：JF與JU對N的CMR為1.030091／1.056263，I為1.042389／1.060675，O為1.009717／1.048001。方向相同但O幅度明顯改變；U與通行標籤／地理集中有關，不能把寬鬆定義當真值或成功確認。每有效事故受傷模型RD在JU後由微正轉微負，對近零效果不作方向強敘事。

8個年度規格與48個LODO均合格。2024／2025 N的JF CMR1.025514／1.034646；I1.041027／1.043745；O1.000674／1.018742；fraction AME1.700355／1.549071pp。原B2/B3快照重複、人口用真年度，不能說道路變化造成年度差異。比例2025為455里，計數456；一年AME與兩年AME不直接當穩定性差值，CMR較可比但仍不同投影。

JF LODO：N AME2.080768–3.578801件、I2.021860–2.989706件、fraction1.374461–1.829040pp，皆12/12同向；O−0.091953–0.664936件，刪北投反向、11/12同向。MR的fraction−0.479447–0.456337pp、僅7/12同向。這些為有限刪區範圍，不是CI，不是預測交叉驗證，不刪不利行政區。七個新主count的原四W Pearson殘差Moran共28描述位置保存，無置換p；殘差相依不因數值合格消失。

本輪73新模型、4小型人工方法測試、失敗0、修復0；全部原數值門檻保持。數值滿秩與正曲率不等於可靠coverage；正式SE／CI／Wald／LR／raw p／Holm p全部NA，無新顯著性家族、MC或bootstrap。完整反證、樣本、逐列score／H與解析AME Jacobian均封存。

## F. Research Interpretation

1. **交會頻率有額外資訊嗎？** 有限條件描述顯示總量約+3%、路口約+4.24%／節點每km，足以保留作聚焦補充；沒有新增獨立驗證、預測或因果證據。
2. **RD需修訂嗎？** 原主結果不覆寫。新同樣本條件結果仍為正，幅度略減；集中模型的改變較大，應清楚區分自由面積、固定面積offset與fraction目標。
3. **MR地位改變嗎？** 功能組成保留為核心道路概念；其對路口比例近零／刪區不穩，停止把它講成單向路口比例故事。計數關聯可描述，不以係數調整解釋中介。
4. **位置關聯有實質意義嗎？** 支持把較明顯的I與fraction作有限下一階段問題；O的測量及區域敏感度限制普遍性。沒有外部政策閾值或交通暴露，不能宣稱安全改善效益。
5. **海報主軸？** 道路量與結構、同樣本負擔、件數與比例、主要反證四個候選，審查後才決定，不核准Finding。
6. **哪些不再投入？** 不再搜尋空間推論方法；不在此擴張碰撞、分群或預測；降低近零每有效事故受傷效果與單向O／MR fraction故事優先序。保留所有已完成證據。

## G. Poster Candidates

| candidate_id   | question                       | numerical_result                                           | limitation                               | Finding_approved   |
|:---------------|:-------------------------------|:-----------------------------------------------------------|:-----------------------------------------|:-------------------|
| P01            | 道路總量與交會結構是否相同？   | RD–JF r=.471454；JF+freeA maxVIF5.868，滿秩N456            | OSM Node非真值、共同道路分母、支持131里  | False              |
| P02            | JF能否補充事故總負擔？         | N CMR1.030091；原/新RD1.309382/1.299476；支持IQR約+9.067件 | 條件描述非因果、非暴露風險；JU敏感度     | False              |
| P03            | 較高路口比例對應哪種件數變動？ | JF+1：I+4.2389%、O+0.9717%、路口fraction+1.6515pp          | 模型目標不同，不作正式差異檢定或替代機制 | False              |
| P04            | 哪些反證改變研究主軸？         | O JF LODO−.091953至+.664936件，11/12同向；JU CMR1.048001   | 有限刪區範圍非CI；JU不是上界             | False              |

完整registry另含實質意義、證據來源、呈現形式與未來7.7需求。沒有製作最終海報或新增Finding編號。

## H. Chapter 7 Next Steps

| option   | unit74                                     | unit75                                                    |   new_specifications_proposed | benefit                                    | limit                                                            |
|:---------|:-------------------------------------------|:----------------------------------------------------------|------------------------------:|:-------------------------------------------|:-----------------------------------------------------------------|
| 最小必要 | 完整T5加入RD/MR/JF的單一等里組成模型       | 五時段×位置二類的完整10類組成模型                         |                             2 | 直接回答道路結構的時間及位置分布，模型最少 | 細分里×時段合法分母與零值尚未審查；無實證結果或推論資格          |
| 建議範圍 | 完整T5主模型＋一個預先定義的平假日二類模型 | 完整TL10主模型＋JU替代定義＋兩個年度TL10                  |                             6 | 以完整組成回答核心，保留主要測量與年度反證 | 日期類型及觀測日數契約先凍結；不另展開所有邊際；同來源非獨立驗證 |
| 完整擴充 | T5及平假日二類主／JU／兩年度，共8個        | TL10與一個平假日×位置4類完整組成，各主／JU／兩年度，共8個 |                            16 | 覆蓋時間、日期類型與位置聯合目標           | 模型多、稀疏分母與共同來源依賴較重；不因本輪正結果自動採用       |

建議6規格方案僅供學生選擇。先確認完整組成合法分母、平假日定義及觀測日數，再凍結預算與停止條件；未做新時間、日期類型或聯合Outcome實證。判斷矩陣以B優先（位置組成較明確、總量額外效果較小），兼有A的N/I正向與D的O敏感度；不是顯著性等級。7.6只提X-only分層規則，未挑案例；7.7另驗時間過程、全市共同日期區塊、季節與one-step精度，沒有bootstrap draws。

## I. Verification

事前上限78規格、12次條件修復、90真實optimizer、12小型人工測試；實際73新規格／73真實擬合、4人工測試、修復0、失敗0。分項4負擔＋6位置＋7JU＋8年度＋48LODO；原7結果重用fit0、原222次保持；不轉移未用額度。原PPML及fraction Helper SHA保持，初始化映射事前封存；四人工fit確認有限intercept／zero起點與原求解器，parent warm-start逐欄與FE重定參照另作無擬合獨立核對，不把人工案例說成測過全部映射分支。沒有結果導向換方法或放寬門檻。X-only投影2次另記，不混作事故模型。

獨立驗證從原source逐筆Counter重建位置與受傷，核對原日×里與新表；以另一套命名X、逐列score、outer-product Hessian、中心差分AME／rate Jacobian及獨立預測核對全部73模型。前序4,959檔與I15的283筆expected pins保護；PROJECT為唯一有版本紀錄例外，還原兩現行列及本輪追加後原bytes一致。Pandas round_trip參數有相容性棄用提示，未改套件或原環境。

三研究Notebook及處理／共用資料文件的clean kernel、PNG、error、SHA與實際斷言數由最終verification/Manifest封存。Review僅讀saved outputs，fit／新covariance／MC／bootstrap0。Full Mode B與跨機器重建未驗證；保留原ZIP／權利與Windows kernel依賴。早期比較呼叫端缺少diagnostics key的錯誤已在pure saved-output adapter修正，無新增擬合；PROJECT初次新增文字的編碼問題以原起始bytes重建兩列與追加修正，歷史內容未重寫，記錄保留。

Git僅讀。HEAD／main／cached origin/main均保持07e4c28cae14de444481a502b8728eb9a2b98352，stage空；原Unit6.5B未提交檔與本輪新檔同在工作樹，tracked diff為PROJECT。cached ref不是即時push證據。沒有fetch／stage／commit／push／reset／clean／換分支。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任與三共同作者；Codex協助實作與核對，不冒充各人實際人工工作或教授／全組驗收。

## J. Final Student Decisions

待學生審查7.1–7.3技術成果與全部反證、確認道路量與JF的有限主軸、選擇最多四個海報候選及7.4／7.5範圍；另定7.7推論預算。正式進度75%不自動提高，原正式題目不在本輪改名。新Finding、教授／全組驗收與7.4以後未核准。

## K. STOP

**完成保存交付即STOP。** 學生自行VS Code檢閱、stage、commit、push；建議訊息：`Complete Chapter 7 Batch 1 road network and accident burden analysis`。下一階段必須另授權。


## 最終實際執行與獨立核對

| path                                                                                   | clean_kernel   | kernel           |   code_cells |   PNG |   errors |   seconds | SHA                                                              | mode                       |   fit_calls |   new_covariance |   MC_calls |   bootstrap_draws | original_environment_ACL_security_changes   | Full_Mode_B_verified   |
|:---------------------------------------------------------------------------------------|:---------------|:-----------------|-------------:|------:|---------:|----------:|:-----------------------------------------------------------------|:---------------------------|------------:|-----------------:|-----------:|------------------:|:--------------------------------------------|:-----------------------|
| data/code/prepare_chapter7_focused_analysis.ipynb                                      | True           | DSSI Urban Crash |            6 |     0 |        0 |   4.31751 | a465536a8ae7d61927c7687fc004c0d7d41f8423be6e0d198667058d78d59a20 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb | True           | DSSI Urban Crash |            4 |     0 |        0 |   3.50498 | 45b8c39060fb38b907a8761480af9675f3f639d77d452db28e504360a0bc46b5 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_focused_road_network_research_design.ipynb                              | True           | DSSI Urban Crash |           19 |     7 |        0 |   4.27338 | 169215ce1097694cbc380075772fc9da97bd7a0281945396c66147275349801b | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_road_network_structure_accident_burden.ipynb                            | True           | DSSI Urban Crash |           17 |     6 |        0 |   3.41739 | 1db3f2e235ec1b31bc71d4db378a9feda61a357e4b508c1a7639483ee9f52e24 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |
| finding/taipei_intersection_nonintersection_accident_burden.ipynb                      | True           | DSSI Urban Crash |           23 |     9 |        0 |   3.5014  | 10711a29cbb62fb05c19ba45c82376c7c0804d0aea3622fcb882281a69610e09 | Mode A saved-output review |           0 |                0 |          0 |                 0 | False                                       | False                  |

獨立核對合計1,025,392項斷言與逐格計數比較（含原333,336日×里×3欄的1,000,008個計數格），73組新模型保存值與7個原結果精確重用核對通過；4,959前序檔及283個I15歷史expected逐項核對。24個純政策拒絕情境、9個獨立無擬合資料domain拒絕案例；未執行禁止操作。5份Notebook皆乾淨review，0error、22PNG、fit0，原模型／嘗試ledger逐檔未變。

原擬合payload的count own_N為單位工作placeholder，不能當觀測分母或暴露；每模型另封存具名位置／受傷有效分母、觀測期間、面積與CMR解析轉換梯度的companion，詳`chapter7_future_denominator_payload_registry.csv`。新model npz與原Ledger未因此改寫。

先前圖形字型快取權限提示未造成圖或模型失敗；最終繪圖以本輪process暫存字型快取及Microsoft JhengHei／DejaVu Sans fallback完成。原套件、環境、ACL與安全設定變更0。ModeA本機saved-output可核對，FullModeB未驗證。

|   number | criterion                           | status         | evidence                                                                                                                    | qualification                                                                    |
|---------:|:------------------------------------|:---------------|:----------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------|
|        1 | 正確接續 Unit 6.5B                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        2 | 正確記錄學生 Chapter 6 驗收         | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        3 | 新版 Roadmap 正確生效               | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        4 | 正式研究進度為75%                   | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        5 | 原研究架構及歷史紀錄保留            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        6 | 原174模型完整保護                   | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        7 | 原11項正式推論保持 NA               | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        8 | 新研究問題明確定義                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|        9 | 道路環境變數來源正確                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       10 | 道路長度口徑完整核對                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       11 | J/L 定義正確                        | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 原普通OSM Node／inclusive道路km，非實體路口真值；沒有新增地面驗證。              |
|       12 | J+U/L 定義正確                      | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | J+U為替代測量，非真值上界；七模型敏感度如實保留。                                |
|       13 | 道路變數共同支持度審查              | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 只有131里11區支持凍結兩端點，操作區間不證明joint positivity；JF+1支持257里。     |
|       14 | 共線性及有效設計審查                | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 六X設計滿秩及VIF已核對，不代表模型／推論資格自動成立。                           |
|       15 | 原事故總數完整核對                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       16 | 原有效受傷分母完整核對              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       17 | 位置有效事故分母正確                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       18 | 路口與非路口分類互斥                | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       19 | 位置有效事故數加總正確              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       20 | 未知位置未任意歸類                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       21 | 合法零值處理                        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       22 | 新模型研究契約事前凍結              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       23 | 模型預算事前凍結                    | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       24 | 原基準模型優先重用                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       25 | 四項事故負擔模型完成或具明確阻礙    | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       26 | 三項位置 Count 模型完成或具明確阻礙 | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       27 | 新模型數值資格完整                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       28 | CMR 計算正確                        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       29 | AME 計算及單位正確                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       30 | 基準與拓樸模型比較口徑一致          | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       31 | Count–Composition Bridge 正確       | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 不同count與fraction投影／自由面積及權重目標不同；跨模型差異未正式檢定。          |
|       32 | 不強迫獨立模型滿足加總恆等式        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       33 | J+U 敏感度完成或合理暫緩            | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 七JU通過數值但O幅度明顯敏感，不宣稱完全穩健；長度模型因僅浮點差而NotApplicable。 |
|       34 | 年度比較完成或具明確阻礙            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       35 | LODO 完成或具明確阻礙               | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       36 | 研究反證完整保留                    | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | O刪北投反向、JU幅度增大；MR fraction僅7/12同向，全部保留。                       |
|       37 | 未合格推論不當作正式結果            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 正式推論仍Blocked；本項Pass只表示NA處理與禁止顯著性敘事正確，沒有正式檢定成功。  |
|       38 | 未進行因果或暴露風險宣稱            | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       39 | 時間推論交接完成                    | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 只交接完整score／H／梯度／分母；7.7未驗證、bootstrap0。                          |
|       40 | 海報候選成果完成                    | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 最多四候選，不是正式Finding或最終海報。                                          |
|       41 | 正式 Notebook 乾淨執行              | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       42 | 新模型擬合預算合法                  | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       43 | 獨立驗證及 Manifest 完整            | Qualified pass | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | ModeA獨立數值／來源／保護及manifest；FullModeB／跨機器未驗證。                   |
|       44 | 未提前執行7.4–7.8                   | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |
|       45 | 未核准新 Finding，Git 零寫入        | Pass           | chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json | 本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。               |

45項為技術與限制處理矩陣；正式推論另為Blocked，人工驗收Pending。


本批次Manifest SHA-256：`a74365bfa7a9bf0c9bbd72034d8c52cc407e3f348e2aa0bc6b92fa377825183a`；736份逐檔bytes／SHA。Checkpoint P17，completed_pending_student_review；正式75%，STOP。
