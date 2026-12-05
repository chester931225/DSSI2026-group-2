# ATER-3.1C：最後一次有限地理／環境補強

先讀[Completion Report](ATER_3_1C_Completion_Report.md)。12唯一站年；原104不變，新增10，更新114。新增Urban5有向來源配對，聯集22道路／104配對／62.647km代理線。Base6沒有新合格代理。

- Protocol、selection、ledger、source pins：事前規則／完整站名／12站年硬上限與來源SHA。
- reinforcement_proxy_qualification.csv的A列才是有限原生代理；reinforcement_segment_registry包含候選共有核心，未必每列取得資格，正式累計只收有A觀測者。
- reviewed_native_sources.csv是最終原生來源層；native_source_semantic_caveats保存EI064D機車NA。evidence/native_*.csv是初始解析，不可跳過後續語意限制。
- updated_village_eligibility_456.csv：原Q與新Q並列；original104／neweligible／updatedunion不是統計獨立；微小片段不加入114。
- `updated_positive_geometry_m`等繼承欄屬原3.1快照；本輪用updated_effective_m、updated_inclusive_m、updated_road_families。原MR與218旗標不變。
- Q6仍全市9里對／12里、候選池8對／11里；原40範圍與88版本lineage不是獨立樣本。
- 環境使用原456固定切點；MR／主要道路長重複0切點保留結構空組NA，0不當未知，無資格不當真實無流量。
- figures、Review Notebook只讀保存結果；evidence/earlier_attempts保留被條件標籤修正取代的草稿，不作當前資格。
- 原照片、完整工作簿解析、PBF／Node／Way證據留受控本機；本包不是新公開授權或獨立完整備份。

CSV UTF-8 BOM；清單欄JSON，未知純量空白。可重現主順序見報告；所有來源依pins恢復，獨立副本重建，不覆寫本包或舊stage，不呼叫原producer。

本輪僅提出Git候選清冊，不複製正式副本；Git寫入由學生執行。正式87%，P21 STOP，等待人工審查；不自動補強或進入ATER-3.2。

最終技術驗證PASS；proposed_git_archive_allowlist只列候選，未複製正式副本。逐檔發布審查保留HOLD；原runtime不封入研究manifest。最終表格schema另見final_output_schema_registry.json。
