# 四階段增量封存提案 — 尚未建立正式副本
1. 學生先接受日期工作假設、案例方案與ATER4/5/6設計。本輪全部案例待接受，沒有正式封存副本或Git寫入。
2. 審查原3.3／3.4及修訂3.3R／3.4R四階段白名單與逐檔發布審查。HOLD完整原件／失敗歷史／來源陣列／calendar原件保留受控本機；重要決策與澄清不能因HOLD而刪除。需要精簡時另授權欄位投影，不刪觀測、不重算資格，記原SHA及衍生SHA。
3. 另行授權選擇性複製至正式stages，各自保留原seal及研究SHA，建立新subset，來源／副本SHA與不帶-w的預期Gitblob／payload身分分開。不要直接從新stage跑producer；依source mapping恢復原data/temp兄弟結構及pins，在獨立副本重播。現有Git換行規則不改，預期blob不是已提交。
4. 維持main及origin/main。唯讀核對實際HEAD及他人變更，不reset／stash／force清除。不要git add .或追蹤整個temp；只由學生逐檔Stage已正式接受的subset，核對Staged Changes／實際blob／Commit後再Push。AI不Stage／Commit／Push／Pull／fetch／Merge／切分支。
5. 建議訊息：feat(ater): review temporal comparability and revise case selection design。只有實際commit及遠端分支成員證據才記完成，cachedorigin/main不是永久Push證據。
6. 不混原事件／工作簿／照片／PBF／GIS／runtime／未審來源。事故及模型彙整仍逐檔權利、schema與個資審查，保留政府條款例外及©OpenStreetMap contributors／ODbL，私人Repository不免審。
完成提案後停止，不自動進ATER4／5／6。正式87%，P21 STOP。
