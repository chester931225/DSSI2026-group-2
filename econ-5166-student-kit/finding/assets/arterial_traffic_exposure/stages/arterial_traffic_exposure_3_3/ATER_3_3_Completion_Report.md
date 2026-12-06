# ATER-3.3 — Case Matching and Candidate Screening

更新：2026-12-06T01:54:22.874789+08:00。Outcome-aware目的性案例篩選；技術結果待最後驗證封存，不是學生已核准案例。

**MAIN：A類40里對（5 A-DIRECT、35 A-CONTEXT），B類0，C1類49里對，D類19里。STRICT A1／B0／C13／D8；RELAXED A477／B1／C72／D30。** A/C為里對、D為里，數量不得直接相加或當獨立樣本。MAIN優先，RELAXED不升格；原8組池內Q6未擴張。

## Table A — 全部情境

| scenario   | case_type   |   qualified_villages |   qualified_pairs |   qualified_comparison_scopes |   A_context_pairs |
|:-----------|:------------|---------------------:|------------------:|------------------------------:|------------------:|
| STRICT     | A           |                    2 |                 1 |                             8 |                 0 |
| STRICT     | B           |                    0 |                 0 |                             0 |                 0 |
| STRICT     | C           |                   19 |                13 |                            96 |                 0 |
| STRICT     | D           |                    8 |                 0 |                            72 |                 0 |
| MAIN       | A           |                   47 |                40 |                            52 |                35 |
| MAIN       | B           |                    0 |                 0 |                             0 |                 0 |
| MAIN       | C           |                   50 |                49 |                           366 |                 0 |
| MAIN       | D           |                   19 |                 0 |                           205 |                 0 |
| RELAXED    | A           |                  105 |               477 |                           268 |               443 |
| RELAXED    | B           |                    2 |                 1 |                             4 |                 0 |
| RELAXED    | C           |                   69 |                72 |                           522 |                 0 |
| RELAXED    | D           |                   30 |                 0 |                           311 |                 0 |

固定114／原104／新增10身分、Q、22道路／104有向來源配對不改。使用456的七項樣本SD與RMS／最大標準化差，保留每項有符號差；原道路長與Node數只作背景。log人口／面積及三道路變數距離只作預定敏感度，不取代MAIN。無檢定、模型或因果識別。

## 來源、長度及比較資格

全6,441無序里對完整唯一；pair_source_dependency_full_registry保留完整shared_logical_pairs、端點、nativeID、工作簿SHA及原邊，沒有以Git public投影取代。直接比較逐道路／方向／年／車種／窗／有序端點日期，固定用Urban版本，其他版本不重複當觀測。長度是每個單一來源配對在該里的既有有效線聯集，不拿全里其他道路長補足。D的跨年且雙車種共同原邊另核對，不從Q2和Q4旗標推定交集。讀回已保存邊幾何作去重核對，沒有重新路由或事故GIS配對。

原40個Q6範圍中36個雙方位於114，全部逐範圍對應；8組里對均呈現兩車種／兩窗／方向／日期，不只展示最大比值。MAIN B沒有合格結果是實際資料限制。A-CONTEXT只允許個別背景，不比較不相容代理大小。C1須完全同邏輯配對與相同原生端點；C2部分共用與C3同名另存，不升格共享全里暴露。原未解EI022／EI064D從直接範圍排除，但原值、NA與語意限制保留。未調整計數仍只能用原有unadjusted_count_proxy，不因整數外觀補授資格。

## 透明展示與敏感度

candidate_display_priority_registry按事前字典序，沒有加權價值總分；B/C排序不讀事故方向或差距。全部成功、失敗及逐項原因在完整A／B／C／D與candidate_exclusion_reason_registry。原門檻、單項變動與跨情境重疊分開，沒有為增加數量改名MAIN。同行政區為描述；無可用精確共界配對證據時行政邊界相鄰欄NA，不新作界線疊合。

## 後續與保護

3.3只有技術PASS及manifest完成後才能進3.4；3.4使用固定SHA成果，不能回改門檻。沒有新道路、站、原始交通解析、事故事件、道路吸附、模型fit、檢定、權重或全里交通分數。原研究與正式封存、PROJECT／AGENTS／ignore及Git保持；main的3.2A實際118blob及開始時origin/main已核對，HEAD為11767c6079473d77de0bef853946c70ac9278623。正式87%，P21 STOP，Yellow／B及Orange保持。

12張離線圖保留固定里與原邊署名；Notebook按課程模板只讀本包保存表／圖，完整摘要與NA另存。技術驗證不代替人工研究設計接受；完整結果可支持A/C/D主設計，不能保證B類MAIN或全市代表性。

最終技術驗證：獨立重算全部6,441對環境／比值與58,311個案例閘門，並由唯一原邊保存幾何核對全部適用範圍長度；結果PASS。scope_threshold_qualification.csv補列每個範圍三情境閘門、有符號差及日期／車種／窗，沒有改任何既存資格。Review Notebook以原DSSI乾淨kernel保存輸出；標準安全connection檔於sandbox遇WinError5後經核准重試，未停用安全檢查或改ACL／kernel。只有技術通過，不是人工接受。
