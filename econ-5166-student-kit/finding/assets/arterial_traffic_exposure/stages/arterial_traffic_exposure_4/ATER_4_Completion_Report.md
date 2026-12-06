# ATER-4 — Micro-level Spatial Matching and Accident Data Construction

更新：2026-12-06T14:27:10.313389+08:00。固定七里事件及條件式空間診斷完成。技術驗證以最後independent_verification.json為準；本輪不是已認證道路事故歸屬。

## 1. 事前凍結與來源

學生提交0af02e5c164d46e58818705a32e98cdcd7134dda的448新增、3導航、451blob及本機SHA皆相符；開始時唯讀ls-remote確認origin/main相同。原正式1084檔／246072546bytes核對；Git無寫入。來源／保護見git_preflight及pins，原expected均未改。

有限查閱[官方資料頁](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)、[中央目錄](https://data.gov.tw/dataset/130110)及其112.7.1後適用代碼表，仍未找到明確datum或實際定位精度。新官方PDF與原本機碼表SHA完全相同。依學生即時補充授權，使用Unit2.2已保存工作投影，不宣稱EPSG:4326已獲認證；**PRIMARY_DISTANCE_UNRESOLVED，可靠道路歸屬資格未取得**。CP02早於本輪微觀資料建構，不依事故數選規格。查核範圍有限，不斷言其他官方文件不存在。

## 2. 原事件與分母

|   village_id | village_name   | case_role   |   original_accidents |   constructed_operational_events |   injuries_observed_sum |   injuries_valid_accident_count |   usable_saved_working_coordinates |   reliable_coordinates_certified | official_unique_event_certification   | status                               |
|-------------:|:---------------|:------------|---------------------:|---------------------------------:|------------------------:|--------------------------------:|-----------------------------------:|---------------------------------:|:--------------------------------------|:-------------------------------------|
|   6300300012 | 龍泉里         | C1          |                   40 |                               40 |                      50 |                              40 |                                 40 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |
|   6300300014 | 古莊里         | C1          |                  102 |                              102 |                     148 |                             102 |                                102 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |
|   6300300041 | 龍門里         | D           |                  172 |                              172 |                     227 |                             172 |                                172 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |
|   6300400010 | 恆安里         | B           |                  115 |                              115 |                     166 |                             115 |                                115 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |
|   6300400025 | 行仁里         | B           |                   98 |                               98 |                     128 |                              98 |                                 98 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |
|   6300600008 | 光能里         | A           |                   75 |                               75 |                     111 |                              75 |                                 75 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |
|   6300600011 | 雙連里         | A           |                  153 |                              153 |                     201 |                             153 |                                153 |                              nan | False                                 | PASS_ORIGINAL_OPERATIONAL_BACKGROUND |

755件與原背景逐里、逐年及傷亡對帳；受傷觀測人次1031、有效分母755。原record_id由來源年／SHA／原CSV邏輯列構成，僅為操作性第一當事人研究事件，不是官方事故ID。保留原重複診斷，不按時間或座標去重，不重新歸里。所有755均有既有工作坐標，不等於755個位置均已認證。

## 3. 空間分類與敏感度

|   radius_m |   SELECTED_SURVEY_INTERSECTION |   SELECTED_SEGMENT_NON_ENDPOINT |   OTHER_ROAD_CANDIDATE |   OUTSIDE_SELECTED_SCOPE |   AMBIGUOUS |   UNMATCHED |   INVALID_OR_MISSING_COORDINATE |
|-----------:|-------------------------------:|--------------------------------:|-----------------------:|-------------------------:|------------:|------------:|--------------------------------:|
|         10 |                             17 |                              16 |                     85 |                       11 |         610 |          16 |                               0 |
|         20 |                             10 |                               0 |                     27 |                        1 |         713 |           4 |                               0 |
|         30 |                              0 |                               1 |                     15 |                        1 |         738 |           0 |                               0 |

每情境互斥分類合755；龍門STRICT另對相同172件做範圍比較，不加入755分母。選定道路及原Node僅用接受Plan A原範圍；對所有原Node候選取半徑聯集，不造中心點。原OSM SHP只提供相鄰競爭幾何，包含支路／服務道路等原類別，不為增加匹配數事後刪除候選。多路、分離／平行原線、grade／匝道、原共界及調查複合體衝突均保留。距離擴大增加候選，也可能使原單一候選變歧義，並非可靠配對減少的實證。候選分類不代表確定道路歸屬；原事故I/O/U位置欄與新調查路口附近分類另存，不能互換。非選定道路也只稱OTHER_ROAD_CANDIDATE，不升格OTHER_CONFIRMED_ROAD。

## 4. 時間、車種、方向

07≤時間<09、17≤時間<19由實際小時分鐘建立，T5與原日曆日期不變；辦公日型只沿原保存731日曆，不冒稱所有產業或學校。官方B01/B02/B03/B11/B12/B13為明列民用小客／小貨子群，C03/C04/C05為普通重／輕型機車子群；軍車、特種、大型重機、慢車分開，未知代碼NA。這些事故子群與交通一般車道直進僅PARTIAL相容，不因字面相近宣稱完全相同。

第一當事人車種749件可判、6件原空白；民用小型276、普通機車407。無官方事件ID或既有已認證全當事人連結，未以日期坐標硬接：任一涉及僅在第一當事人已知陽性時為True下限，其餘Unknown；共同涉及全部Unknown。不能把已知部分的100%當全體比例。第一當事人不是責任人。

原資料沒有可靠方位欄，755件均DIRECTION_UNKNOWN；行動狀態直行／轉彎不是東西南北。物理道路附近事件不能稱北／西／東向事故。全年同鐘點也不是調查日同步，不能把年度事故除以單次兩小時代理。EI022／EI064D語意與原unadjusted_count_proxy NA、W14、C1 76天及D MAIN/STRICT限制保持。

## 5. 重現、隱私、技術與銜接

preflight → bounded fetch（首次）→ freeze → construct → matching → present → execute_review → verify → closeout。先保存原授權與CRS補充，原兄弟來源及pins不可省略；完成檔拒絕差異覆寫。在受控獨立副本重建，不呼叫舊producer。Review Notebook只讀保存彙整表／圖，不讀原事件或重新GIS。10圖不含事故點；原事件鍵、時間／精確坐標、候選逐筆表及原GIS皆HOLD，僅本機。圖保留來源及OSM ODbL署名。

研究資格不足不是事件建構技術失敗；獨立PASS後以TECHNICALLY_VALID_WITH_RESEARCH_LIMITATIONS本地seal，依授權進入ATER5，不解除datum／方向／全當事人限制。原研究／模型／PROJECT／AGENTS／ignore、Git及舊seal保持。正式87%，P21 STOP，Yellow／B及Orange維持。
