# Unit 6.5A 保存成果與重現範圍

直接以既有DSSI Urban Crash kernel執行 `finding/taipei_ppml_numerical_remediation_final_qualification.ipynb`，只讀保存資料與結果，fit0；不會再計費Newton或空間估計。這是Mode A saved-output review，沒有聲稱Full Mode B／跨機器重現。

`chapter6_model_result_resolution_registry.csv` 對應174原Model ID的有效Fit版本。原126合格模型仍指向B27，48修復指向本目錄models，原失敗與新Fit分開。models保存原X/y/weights/offset、theta、逐列score、H、prediction、原單位映射、Pearson殘差及迭代；effects與完整Jacobian另存。count工作權重1不是trials，有效事故offset從原來源保存。

方法為 `finding/association_methods/ppml_numerical_remediation.py`；事前固定規則及SHA在method registry。沒有修改原方法Helper。4人工及48真實修復額度已各用滿，每ID一次，不得以重現名義重擬。原B27入口與封存不變，新的R25也是停止點。

只補原27cov／12Moran；原36cov及32Moran全部保留。矩陣算式數值合格不代表可靠coverage，全部11正式推論仍NA。完整原來源權利／固定ZIP／來源時點與暴露不足限制保持。

最終學生驗收及Chapter7另議；本次STOP。請學生自行VS Code檢閱、stage、commit、push，AI不做Git寫入。
