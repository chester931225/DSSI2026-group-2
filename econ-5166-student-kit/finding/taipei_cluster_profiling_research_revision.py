"""Write the readable counterpart to the versioned scheme C decision."""

from validate_taipei_profiling_execution import OUT


def render(root, revision):
    lines=['# 研究架構修訂 2.0 — 方案 C','',
           '2026-11-30｜學生已採用，整組及教授確認待完成','',
           '學生決策原文「好，改採方案C」。保留現有描述性分群及群組外部比較，新增不依賴群組標籤的直接關聯分析。歷史 D 改良版的都市環境獨立分群與雙重分群移為非核心選用研究。','',
           '## 研究題目','',
           f'- 原題目：{revision["original_title"]["zh"]}。英文為 {revision["original_title"]["en"]}。',
           f'- 新題目提案：{revision["revised_title_proposal"]["zh"]}。英文為 {revision["revised_title_proposal"]["en"]}。',
           '- 原題目及已發表研究檔案維持，待全體組員與教授確認題目提案。','',
           '## 研究設計及章節','',
           '- Track A 執行資料驅動的描述性分型及外部比較。Route A 是 2024–2025 合併；Route B 以 2024 擬合並於獲授權後凍結指派 2025。',
           '- Track B 探索都市環境與里級事故組成及負擔的直接統計關聯，不依賴群組標籤。',
           f'- Track B 暫定 RQ7。{revision["tracks"]["B"]["candidate_rq"]}',
           '- 計畫於 Unit 4.7 凍結 Track A 方法。不同研究版本的調整須另經學生授權；直接關聯結果不回饋分群選模。','',
           '| Chapter | 規劃 |','| --- | --- |']
    lines.extend(f'| {i} | {name} |' for i,name in revision['chapters'].items())
    for n in (6,7):
        lines+=['',f'### Chapter {n} 初步單元','']
        lines.extend(f'- {i} {v}' for i,v in revision[f'chapter{n}_units'].items())
    lines+=['','## 研究證據、限制與後續確認','',
            '| 固定候選 | Silhouette | K-means 固定子樣本 ARI 中位數 | Ward 自身 ARI 中位數 | 位置 BSS 中位數占比 |',
            '| --- | --- | --- | --- | --- |']
    for key,v in revision['supporting_unit43']['evidence'].items():
        location=v['location_share_common_bss_median']
        share=f'{location:.1%}' if location is not None else '此規格未估子樣本區塊比例'
        lines.append(f'| {key} | {v["silhouette"]:.3f} | {v["fixed_subsample_ari_median"]:.3f} | {v["ward_subsample_ari_median"]:.3f} | {share} |')
    lines+=['','穩定的切分仍可能由個別特徵主導，並呈現尺度或演算法敏感性。直接關聯分析可檢查分群分類未能完整保留的變異。研究保留連續異質性的可能性，採關聯而非因果解讀。',
            '', '保留正式資料、原模型及標籤、固定舊 Notebook、原 RQ1–RQ6、原歷史章節與已核准 Finding 01。正式假說、模型與多重比較待 6.1 另行核准。現階段假說是在已接觸資料後提出。',
            '', '本次執行限 Unit 4.4。[研究架構 JSON](research_framework_revision_v2.json) · [Track B 規劃](track_b_research_plan.json)','']
    target=root/OUT/'research_framework_revision_v2.md'
    content='\n'.join(lines)
    if target.exists():
        if target.read_text(encoding='utf8')!=content:
            raise ValueError('Frozen scheme C narrative differs')
    else:
        target.write_text(content,encoding='utf8',newline='\n')
