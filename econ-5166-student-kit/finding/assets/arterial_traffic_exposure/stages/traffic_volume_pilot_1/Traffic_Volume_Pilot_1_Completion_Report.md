# Traffic Volume Pilot 1 — Completion Report

更新：2026-12-04T10:28:43.763729+08:00。TV-P1獨立資料工程與可行性審查，技術完成、待學生人工研究審查。

**結論：Yellow；固定12組／24站年保留，9組高可信同址、22／24可靠原始擷取、9組有同址原生欄位共同尖峰窗；完整互斥路口彙整未取得資格。不得擴展。正式87%，P21 STOP保持。**

## A. 人工授權與研究範圍

[學生原始授權](student_authorization_TV_P1.txt)明示接受前次取得稽核，授權本機12路口Pilot。前次檔案內Pending為歷史快照，本輪不回寫。沒有取得新外部資料、API、下載、事故Outcome讀取、模型、MC或Bootstrap。

本次沿用Python環境。依明示要求，所有程式、資料與報告只在本獨立暫存目錄，沒有更動PROJECT／Dataset A/B/C或正式封存成果。Codex協助解析／圖像審閱不代表學生、教授或全組已接受本Pilot。

## B. 原始資料與來源保護

[protocol](pilot_protocol.json)先於詳細處理建立；[選樣封存](pilot_selection_manifest.json)綁定候選框、排序、來源檔SHA及時間。[輸入pins](pilot_input_pins.json)另綁定原研究控制、地理、號誌、VD與事故schema。最終獨立驗證重讀前次完整暫存包的22,351檔原expected SHA，並檢查本次輸出；不把新的實際hash覆蓋舊expected。

來源為26份XLSX、26份PDF、26份HTM及已取得附件，代表24站年；多出的兩份XLSX是EI089兩年各一個額外分檔。原始OOXML字串、cell type、formula、cached value、合併範圍全部保留於evidence/workbooks，不啟動Excel、不執行公式或巨集。

## C. 12路口選樣規則

樣本框為127個共同站號＋完整正規化站名候選。先納唯一多分檔EI089，再依新增候選行政區數、新增metadata strata、既有區域重複數依序貪婪排序，seed42只處理平手。strata包括表單工作表組合、方向標籤數、Excel錯誤、幾何候選數、OSM道路類別及星期衝突。沒有使用事故或交通量大小選樣。行政區／道路等級皆為候選特徵。

[完整選中／未選中127筆清冊](pilot_sample_selection.csv)與[候選框](pilot_candidate_registry.csv)保留排序與理由。沒有失敗後替換。

| Pilot | 站號 | 站名 | 候選行政區 | 表格／困難特徵 |
| --- | --- | --- | --- | --- |
| TVP1-02 | EI005 | 民權東路~復興北路 | ["中山區", "松山區"] | Frozen greedy diversity rule; new districts/strata (2, 4) |
| TVP1-04 | EI017 | 南京西路~重慶北路~寧夏路 | ["大同區"] | Frozen greedy diversity rule; new districts/strata (1, 3) |
| TVP1-06 | EI027 | 忠孝西路~中華路~塔城街 | ["萬華區"] | Frozen greedy diversity rule; new districts/strata (1, 1) |
| TVP1-03 | EI059 | 重慶北路~中正路 | ["士林區"] | Frozen greedy diversity rule; new districts/strata (1, 3) |
| TVP1-12 | EI078 | 建國北路~長安東路 | ["中山區"] | Frozen greedy diversity rule; new districts/strata (0, 2) |
| TVP1-01 | EI089 | 羅斯福路~辛亥路 | ["中正區", "大安區"] | Unique predeclared multi-file stress case |
| TVP1-09 | EI097 | 八德路~南港路 | ["南港區"] | Frozen greedy diversity rule; new districts/strata (1, 1) |
| TVP1-08 | EI102 | 木柵路~秀明路 | ["文山區"] | Frozen greedy diversity rule; new districts/strata (1, 1) |
| TVP1-11 | EI111 | 復興北路~北安路(大直橋) | [] | Frozen greedy diversity rule; new districts/strata (0, 2) |
| TVP1-07 | EI114 | 忠孝東路~松仁路 | ["信義區"] | Frozen greedy diversity rule; new districts/strata (1, 1) |
| TVP1-10 | EI120 | 大度路~立德路 | ["北投區"] | Frozen greedy diversity rule; new districts/strata (1, 1) |
| TVP1-05 | EI127 | 瑞湖街~陽光街 | ["內湖區"] | Frozen greedy diversity rule; new districts/strata (1, 1) |

## D. 路口地理定位結果

G1為操作性高可信路口複合體，不是官方座標／現場真值。多節點路口保留完整原Node集合，不挑第一點、最近點或中心。僅瑞湖／陽光的唯一Node可列單一原OSM座標；其他G1使用明示節點集合。所有候選節點及被排除候選仍在證據表。

| Pilot | 資格 | 原節點集合 | 相容行政里 | 限制／圖像審閱 |
| --- | --- | --- | --- | --- |
| TVP1-01 | G1 | [632259022, 632259029, 632259045, 632259047] | ["6300300013", "6300300043", "6300500003", "6300500004"] | 四個分檔圖示與照片支持同一羅斯福三段／辛亥一段路口複合體；(1)/(2)分別有不同單行及禁轉說明，不能因此直接加總；照片建物、專用道及道路布局跨年相容。 |
| TVP1-02 | G1 | [632565185, 632565216, 632565183, 632565218] | ["6300100017", "6300400028"] | 民權東路三段東西向、復興北路南北向圖示一致，照片可見相同高架捷運構造與轉角建物；四個共用節點為同一地面交會範圍，保留原兩節點uncertain標記，不當地面真值認證。 |
| TVP1-03 | G2 | [] | [] | 兩年圖示為中正路／重慶北路T型路口，照片顯示高架及引道；原唯一Node含layer0／bridge／layer2衝突，尚無可靠分層分支歸屬，未把幾何共點升為地面路口真值。 |
| TVP1-04 | G1 | [662313721, 662312795, 662312833, 2092565989, 662313735] | ["6300600003", "6300600006", "6300600007"] | 兩年五方向布局一致：南京西路東西、重慶北路南北、寧夏路北側偏東；照片與原節點路網保留的偏置交會相容。原註記A含往寧夏路車流、C劃分島外側右轉往寧夏路，必須保留車道層。 |
| TVP1-05 | G1 | [257422360] | ["6301000005"] | 瑞湖街南北、陽光街東西四向；兩年同一轉角玻璃大樓與標線／號誌配置相容；唯一原共用節點且無分層衝突。 |
| TVP1-06 | G1 | [662368068, 3799089094, 3799089095, 662368171] | ["6300700001"] | 忠孝西路一／二段東西、塔城街北、中華一路南，圖示及照片路標相容；四個原共用節點涵蓋分隔車道，ramp_network標記保留，不把線型連接直接解讀為新增實體路口。 |
| TVP1-07 | G1 | [631990113, 631990115, 631990116] | ["6300200006"] | 忠孝東路五段東西、松仁路南、永吉路30巷北；兩年建物、巷口及道路箭頭相容，原共享節點保留該北側小巷。 |
| TVP1-08 | G2 | [] | [] | 主要路段為木柵二／三段及秀明一路，可排除遠處木柵三／四段與秀明二路候選；但調查北側巷名木柵二段161巷與原OSM一段161巷不一致，保留路口候選1待核。114照片在未套用Office圖形旋轉／EXIF處理的contact中部分倒置；不據此認定原始展示錯誤，不修原檔。 |
| TVP1-09 | G2 | [] | [] | 兩年五向圖包含八德四段、南港三段雙向、東新街及成美橋，照片轉角及橋頭配置相容；僅兩個命名共用節點不能完整確認東新街／橋頭分支，保留G2，不因兩年圖相似自動判高可信同址。 |
| TVP1-10 | G1 | [260320768, 260108791] | ["6301200037", "6301200038"] | 兩年大度路東西、立德路北、無名巷南的圖示及照片相容；原路網候選有相符南側支路與分隔幹道，未為無名巷另造路名；座標為原節點集合。 |
| TVP1-11 | G1 | [2912581592, 3938968925] | ["6300400013"] | 原目錄的復興北路~北安路不足以直接查點；兩年基本表／簡圖改提供大直橋、崇實路、北安路及橋北端照片，對應原北安／崇實的唯一地面交會複合體；橋名與道路名的別名／分支仍保留，沒有拿高架投影交點或VD代替。 |
| TVP1-12 | G1 | [631821694, 7578670421, 631822079] | ["6300400036", "6300400038", "6300400039"] | 兩年建國北一路南北、長安東二路東西，照片顯示同一建國高架橋下平面交會及專用道；原三節點分隔車道集合保留，橋上車流與橋下／匝道仍不可混為同一事故單位。 |

[逐站年定位清冊](pilot_geographic_station_year_registry.csv)、[證據清冊](pilot_geographic_evidence_registry.csv)、[Codex圖像審閱紀錄](evidence/visual_review.json)。12組兩年簡圖／原照片及12張原節點候選地圖均已查看；contact只含各來源前六張大尺寸內嵌圖，沒有宣稱逐張核對全部嵌入物件或做現場查核。

## E. 跨年度同址確認

[跨年清冊](pilot_cross_year_matching.csv)另以道路段號、方向配置、簡圖與照片交叉判斷，非只按站號／站名／距離。G1有9組，G2為EI059、EI102、EI097，原門檻至少10組未通過。EI089兩分檔雖同一複合體，但禁轉／單行與計數位置不同，不因此合成唯一車流。

## F. 原始交通量擷取成果

共83,968個long-format原單位表頭對應儲存格；保留空白、明示0、錯誤、cached值、inactive範本及完整cell/header/time/approach來源。兩年所有24站年的26份XLSX均可讀。22站年取得限定原生欄位擷取資格；EI097兩站年有20個位於單位表頭外的數值，仍列未分類，不擅當作車種或補0。

[原始long表](pilot_raw_traffic_counts.csv)、[標準化候選層](pilot_standardized_traffic_counts.csv)、[無表頭數值](evidence/unclassified_numeric_cells.csv)、[24站年資格](pilot_station_year_qualification.csv)。標準化只映射原生標籤，不將小型車直接叫乘用車，也不建立正式PCU。

| Pilot | 年 | 來源分檔 | G | 可追溯原生擷取 | raw列 | 數值／空白／明示0 | 未分類格 | 加總資格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TVP1-01 | 113 | ["EI089(1)", "EI089(2)"] | G1 | True | 6784 | [1776, 5008, 1091] | 0 | False |
| TVP1-01 | 114 | ["EI089(1)", "EI089(2)"] | G1 | True | 6784 | [1792, 4992, 1100] | 0 | False |
| TVP1-02 | 113 | ["EI005"] | G1 | True | 3392 | [656, 2736, 36] | 0 | False |
| TVP1-02 | 114 | ["EI005"] | G1 | True | 3392 | [728, 2664, 125] | 0 | False |
| TVP1-03 | 113 | ["EI059"] | G2 | True | 3392 | [1536, 1856, 1207] | 0 | False |
| TVP1-03 | 114 | ["EI059"] | G2 | True | 3392 | [1343, 2049, 978] | 0 | False |
| TVP1-04 | 113 | ["EI017"] | G1 | True | 3392 | [1536, 1856, 869] | 0 | False |
| TVP1-04 | 114 | ["EI017"] | G1 | True | 3392 | [864, 2528, 149] | 0 | False |
| TVP1-05 | 113 | ["EI127"] | G1 | True | 3392 | [837, 2555, 396] | 0 | False |
| TVP1-05 | 114 | ["EI127"] | G1 | True | 3392 | [569, 2823, 152] | 0 | False |
| TVP1-06 | 113 | ["EI027"] | G1 | True | 3392 | [896, 2496, 317] | 0 | False |
| TVP1-06 | 114 | ["EI027"] | G1 | True | 3392 | [896, 2496, 351] | 0 | False |
| TVP1-07 | 113 | ["EI114"] | G1 | True | 3392 | [624, 2768, 96] | 0 | False |
| TVP1-07 | 114 | ["EI114"] | G1 | True | 3392 | [704, 2688, 182] | 0 | False |
| TVP1-08 | 113 | ["EI102"] | G2 | True | 3392 | [896, 2496, 499] | 0 | False |
| TVP1-08 | 114 | ["EI102"] | G2 | True | 3392 | [896, 2496, 483] | 0 | False |
| TVP1-09 | 113 | ["EI097"] | G2 | False | 1280 | [1040, 240, 382] | 10 | False |
| TVP1-09 | 114 | ["EI097"] | G2 | False | 1280 | [1038, 242, 366] | 10 | False |
| TVP1-10 | 113 | ["EI120"] | G1 | True | 3392 | [1280, 2112, 923] | 0 | False |
| TVP1-10 | 114 | ["EI120"] | G1 | True | 3392 | [1280, 2112, 920] | 0 | False |
| TVP1-11 | 113 | ["EI111"] | G1 | True | 3392 | [781, 2611, 143] | 0 | False |
| TVP1-11 | 114 | ["EI111"] | G1 | True | 3392 | [755, 2637, 119] | 0 | False |
| TVP1-12 | 113 | ["EI078"] | G1 | True | 3392 | [710, 2682, 70] | 0 | False |
| TVP1-12 | 114 | ["EI078"] | G1 | True | 3392 | [722, 2670, 70] | 0 | False |

## G. 車種及轉向加總驗證

[逐站字典](pilot_vehicle_movement_dictionary.csv)分開一般、劃分島右／左、調撥、匝道、自行車等原表頭。公車欄在部分原表明示為專用道流量；不能與一般大型車類別語意混為同一分組。機車二段另列，其與直進第一階段／相鄰進口的唯一車輛關係尚未由本機方法文件證明。進口、出口、滑動小時及多分檔均不互加。

主表相容原生車種／動作的小時核對共1,960格：1,265格在明示一般車道候選映射下逐格相等、631格因空白或範圍不明保留NA；64格一般車道小計與展示值不同。後者全部可由同方向同動作其他車道的已知數值補入後算術對上，表示車道範圍差異，不能把它們直接稱為來源資料錯誤。這個已知值小計沒有把空白改0，也沒有證明缺少欄都屬結構性不適用。

例：113 EI059 A方向07–08大型車直進，一般欄I5:I8合0，右側欄U5:U8合48，展示表K10為48；EI017原註記已說明往寧夏路的分隔車道流量。這些情況不可把「表」與「表(慢)」再無條件相加。

26份PDF均完成第一小時原生數字的列內有序序列核對；這是具時間列情境的展示一致性，弱於逐原始cell核對，並非所有PDF儲存格都獨立驗算。原生exact核對、車道範圍差異、PDF序列及NA分開列於[pilot_aggregation_validation.csv](pilot_aggregation_validation.csv)。

[原生分層小計](pilot_native_stratum_subtotals.csv)僅在同一來源、方向、車道、動作、車種與互不重疊時間且所有cell完整時輸出；不是唯一進口車輛總量。[候選路口彙總](pilot_candidate_intersection_aggregates.csv)對未證互斥的12項總量／比例全部保留NA及原因，沒有以既有PCU反推車輛數或設定當量係數。

## H. 時間涵蓋及共同時段

原始有效數值標籤以07–09及17–19的15分鐘格為主。原Morning06–09缺06–07；Daytime、Evening、Late Night不能補成已觀測。明示0保留為來源0，未把空白、全零範本或禁止轉向文字直接轉為真實0。

| Pilot | 年 | 實際日期／日曆星期 | 印刷星期衝突數 | 有值時標AM／PM分鐘 | 方向資料資格 | 同址原生共同尖峰 |
| --- | --- | --- | --- | --- | --- | --- |
| TVP1-01 | 113 | ["2024-05-23 Thu"] | 2 | [120, 120] | T2 | True |
| TVP1-01 | 114 | ["2025-06-24 Tue"] | 0 | [120, 120] | T2 | True |
| TVP1-02 | 113 | ["2024-05-29 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-02 | 114 | ["2025-06-12 Thu"] | 0 | [120, 120] | T2 | True |
| TVP1-03 | 113 | ["2024-04-23 Tue"] | 0 | [120, 120] | T2 | False |
| TVP1-03 | 114 | ["2025-06-11 Wed"] | 0 | [120, 120] | T2 | False |
| TVP1-04 | 113 | ["2024-09-10 Tue"] | 0 | [120, 120] | T2 | True |
| TVP1-04 | 114 | ["2025-06-11 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-05 | 113 | ["2024-05-08 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-05 | 114 | ["2025-06-24 Tue"] | 0 | [120, 120] | T2 | True |
| TVP1-06 | 113 | ["2024-05-23 Thu"] | 0 | [120, 120] | T2 | True |
| TVP1-06 | 114 | ["2025-06-25 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-07 | 113 | ["2024-06-12 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-07 | 114 | ["2025-09-03 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-08 | 113 | ["2024-05-07 Tue"] | 0 | [120, 120] | T2 | False |
| TVP1-08 | 114 | ["2025-06-17 Tue"] | 0 | [120, 120] | T2 | False |
| TVP1-09 | 113 | ["2024-05-15 Wed"] | 0 | [120, 120] | T2 | False |
| TVP1-09 | 114 | ["2025-06-24 Tue"] | 0 | [120, 120] | T2 | False |
| TVP1-10 | 113 | ["2024-06-20 Thu"] | 0 | [120, 120] | T2 | True |
| TVP1-10 | 114 | ["2025-06-25 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-11 | 113 | ["2024-05-08 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-11 | 114 | ["2025-06-26 Thu"] | 0 | [120, 120] | T2 | True |
| TVP1-12 | 113 | ["2024-06-12 Wed"] | 0 | [120, 120] | T2 | True |
| TVP1-12 | 114 | ["2025-06-12 Thu"] | 0 | [120, 120] | T2 | True |

[方向×15分鐘覆蓋矩陣](pilot_temporal_coverage.csv)共1,696列：1,600個active方向時間列為T2（部分原生欄有值、未證完整路口欄位），96列為inactive範本T4。T1門檻沒有放寬為「只要一格有值」。

[共同窗完整清冊](pilot_common_time_windows.csv)保留每一相同分檔×方向×車道×動作×車種的跨年共同15分鐘格，另存[同年12站共同時標](evidence/all_station_common_clock_windows.json)。12組都有共同晨／晚尖峰原生cell的時標證據，其中9組G1有完整17–19同一原生欄位共同窗，故時間比較門檻為9／至少10組。這是原生分層計數的有限時間比較資格，不等於完整路口總量；後者另由互斥彙整閘門判斷，仍0組。沒有依流量大小挑窗，也沒有額外要求時間閘門先具完整路口分母。

指定日、天候、調查時點及道路管制可能不同，兩次原始觀測不能稱作年度趨勢。未乘6、365，未作週末套用、AADT、VKT或全年暴露。

## I. 與既有研究資料整合可行性

9組G1以原Node集合建立25／50／100m聯集緩衝示意（EPSG3826），保留所有相容固定里、其他原Node、既有號誌及VD候選。這是原節點集合的候選範圍，不是單一官方調查點的事故歸屬圓。原Node類型為uncertain／ramp的情況、高架投影與分隔車道限制均保留。

[空間設計清冊](pilot_spatial_integration_feasibility.csv)及evidence/geography/*_buffer_design.png可讀回。號誌CP950／TAB原位置只作輔助；VD來源為2026-11-11設備快照，不證明2024／25運作或調查同址。沒有最近點吸附或事故紀錄查詢。

只讀事故標準化及歸里schema：原研究經緯度為工作假設、S0為保守唯一里內等政策，不自動轉成路口配對政策。[未來整合規格](pilot_future_accident_integration_specification.json)列實際欄位及來源SHA；坐標小數位數不等於定位精度。未來需另定道路層級、位置類別、同日／窗、節點集合與25/50/100m多候選處理，並先授權Outcome讀取；現階段不得按事故數選半徑。

## J. 僅使用現有交通量資料的限制

[15項Data Limitation Registry](pilot_data_limitation_registry.csv)逐項列證據、B1/B2/B3影響、工程／設計可改善程度、額外資料需求、誤解與正式阻礙。

若未來都不再取得其他交通量資料，研究上限是：對已定位、已確認原生計數範圍的特定調查日與共同時間窗，描述所調查路口的局部交通活動／原生車種或動作。可以保留跨年兩次「觀測差異」，須同時列日期、時段與定義差異，不能稱長期年度變化。未解互斥分母仍不能產生完整路口組成。

無法靠資料工程恢復未測道路／時段／日期、抽樣機率、交通活動代表性、同期全年暴露或因果識別。再複雜的模型、插補或交通量預測也不解除這些限制。本輪未實作事故比較。

## K. TV-B1／B2／B3比較與最終回答

| 方向 | 目前支持 | 只能部分支持 | 不能支持 |
| --- | --- | --- | --- |
| TV-B1 | 特定日／窗的原生車道計數描述；可討論長期代理的測量限制 | 若另授權且先解決同址、計數定義與事故同窗，才可能有限描述性補充 | 事故風險、交通暴露校正、全年事故offset、因果或年度交通趨勢 |
| TV-B2 | 同一明確原生車道／動作／車種、共同15分鐘窗的可讀數值；原始輛與PCU分開 | 完整互斥分母／二段式去重與進出口定義確認後才有組成比較可能 | 將未確認欄直接正規化成路口組成、用空白補0、同里兩年全天事故的暴露推論 |
| TV-B3 | 9組操作性G1的原節點集合、道路身分與候選空間設計；明示局部日期交通資料 | 未來可在定義一致的局部單位作描述研究；仍需解決計數範圍及選樣限制 | 全市道路代表性、因果效果、以OSM功能類別預測未觀測交通量 |

現有資料可建立完整追溯的「原生觀測cell資料集」，尚不能可靠建立統一、互斥、完整的路口交通量資料集。暫不值得直接擴展至全部路口；擴解析只增加數量，不解除本輪門檻與結構性限制。

交通量補充並非原456里事故研究的必要條件。可考慮在最終報告的方法／資料限制附錄中，有限說明取得與本Pilot的工程可行性及停止理由；不建議包裝成已驗證暴露校正、正式Finding或新增實證主線。是否納入仍由學生決定。

## L. 資格矩陣、失敗與停止決策

| 閘門 | 門檻 | 實得 | 通過 | 證據 |
| --- | --- | --- | --- | --- |
| fixed_sample | 12 | 12 | True | 12 selected IDs remain, no replacement |
| station_years | 24 | 24 | True | 26 split source workbooks represent24 station-years |
| xlsx_readable | 24 | 24 | True | All26 archives/XML readable |
| high_confidence_same_site_pairs | 10 | 9 | False | G1 operational same-complex; G2 retained |
| reliable_raw_extraction_station_years | 22 | 22 | True | EI097 two station-years retain20 unclassified numeric cells outside unit headers |
| confirmed_full_aggregation_station_years | 22 | 0 | False | Full mutually exclusive intersection totals are not certified; native stratum arithmetic is separate |
| comparable_common_peak_pairs | 10 | 9 | False | 9 G1 pairs have complete shared17-19 same-native-stratum windows. All12 pairs have clock overlap; complete intersection totals remain unqualified separately. |
| complete_traceability | True | True | True | Raw XML, cells, merged headers, source SHA and exclusions retained; final verifier separately checks |
| all_failures_and_NA_recorded | True | True | True | Every12 pair and24 station-year retained; no zero imputation or sample substitution |

**最終Yellow，停止擴展。** 本輪完成固定樣本測試，不因未達門檻就替換站點或調低定義。Yellow表示仍有可界定的本機解析／位置／車道範圍問題可待審，不承諾修正後必達Green。若唯一車輛計數口徑無本機證據可解，該用途應停止，不以人工猜測補齊。

限定待授權修正方案及工作量：只針對EI097兩站年20個無表頭格逐格核對；EI059／EI102／EI097三組定位衝突逐分支審查；26個表單的有效車道／機車二段／分檔交疊建立明確定義清冊。成本以這些固定檔案／儲存格／路口數界定，未虛構工時。此為下一輪建議，本輪不自行擴站、取新資料或重做未知計數。

可重現程式：tvp1_control.py（僅首次選樣，重跑會拒絕）、tvp1_extract.py prepare/reshape、tvp1_geography.py、tvp1_review.py、tvp1_validate_counts.py、tvp1_delivery.py、tvp1_verify.py。相依順序依本句，驗證最後執行；原選樣manifest固定，程式不含任何網路請求。

使用及再散布沿用前次保存的官方開放宣告及第三方／個資／特別聲明例外；OSM為獨立ODbL來源。原照片及資料來源身份保留，本機可讀不等於所有內容無條件再散布。

[停止決策](pilot_stop_decision.json)、[最終獨立驗證程式](tvp1_verify.py)；驗證結果存pilot_independent_verification.json，暫存包逐檔索引存pilot_output_manifest.json。這些檔案不替代學生研究接受。正式進度87%，P21 STOP保持，等待人工審查。
