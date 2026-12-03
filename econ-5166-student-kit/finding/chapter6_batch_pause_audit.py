"""Seal a truthful recoverable pause. No fitting and no Git mutation."""
from chapter6_batch_control import *
from chapter6_batch_data import SUPP
import pandas as pd

def audit():
    baseline=read(OUT/'workspace_preflight.json');violations=[]
    for rel,x in baseline['protected'].items():
        p=ROOT/rel
        if not p.exists() or p.stat().st_size!=x['bytes'] or sha(p)!=x['sha256']:violations.append(rel)
    assert not violations,violations
    assert not git('diff','--cached','--name-only')
    ledger=read(OUT/'fit_attempt_ledger.json')
    assert len(ledger)==8 and all(r['budget']=='synthetic' and r['status']=='failed_exception' for r in ledger)
    assert not (OUT/'models').exists()
    elig=read(OUT/'all_model_prefit_eligibility.json');assert len(elig)==174 and all(r['rank_full'] for r in elig)
    geo=read(OUT/'conditional_geometry_eligibility.json');assert len(geo)==18 and all(r['eligible'] for r in geo)
    data=pd.read_csv(ROOT/SUPP,dtype={'village_id':str});assert len(data)==456 and data.village_id.is_unique
    records=read(OUT/'notebook_execution.json');assert len(records)==2 and all(r['errors']==0 and r['review_fit_calls']==0 for r in records)
    # Preserve every byte of prior PROJECT except the two permitted current rows.
    old=(OUT/'PROJECT_before_batch.bin').read_bytes();lines=old.splitlines(keepends=True);replacement={}
    updates={
      b'| Current task / target variables |':'| Current task / target variables | Chapter6批次已明示授權，前序及6.2B全市已接受；拓樸補充層正式採用且獨立保存，原829欄不改。174項設計資格已查；8次人工擬合因新增封存呼叫端錯誤耗用、未通過驗證，真實Outcome fit0。B05_PAUSED待額外最多8次人工預算確認；正式進度74%。 |',
      b'| Assignment constraints |':'| Assignment constraints | 原6H／11比較／7主模型／REG-S3及171核心＋最多4拓樸／63cov-only上限保持；6.3–6.5已授權但須先通過高維閘門。本輪8次人工嘗試不得重置或免費重跑；新8次未核准前停止依賴擬合。無新來源／GIS／INT-S2／交通暴露／環境安全或Git寫入；Chapter7/9及新Finding未授權。 |'}
    for prefix,text in updates.items():
        i=next(i for i,l in enumerate(lines) if l.startswith(prefix));replacement[i]=lines[i]
        ending=b'\r\n' if lines[i].endswith(b'\r\n') else b'\n';lines[i]=text.encode('utf8')+ending
    append=f"""

## Chapter 6 Batch — 2026-12-03 B05_PAUSED

本次明示接受Unit0–5／6.1／6.2／6.2A／6.2B及Revision3正式題目，授權原6.3–6.5連續依技術閘門執行。新成果未自動驗收。原框架／原候選False歷史旗標保留，本輪正式採用另檔記錄。

前序2,546檔保護；171核准ID及3拓樸補充設計共174資格表全滿秩，18替代資料gate核對。8次人工擬合因本輪呼叫端誤讀Helper字典回傳而封存失敗，已全計費；修正與無擬合fixture完成。真實Outcome fit0。額外最多8次人工預算待明示核准，原171＋4上限不變。

[中途報告](report/taipei-chapter6-batch-execution-checkpoint.md)／[Checkpoint](finding/assets/taipei_chapter6_association_execution/chapter6_batch_checkpoint.json)／[Ledger](finding/assets/taipei_chapter6_association_execution/fit_attempt_ledger.json)。方法閘門未通過，不把6.3–6.5或88%登錄完成；正式進度74%。

### Data Artifacts — Independent Topology Supplement

| Data file | Documentation | Processing code | Role | Verification | SHA-256 | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [{SUPP}]({SUPP}) | [資料文件](data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter6_topology_supplementary_layer.ipynb) | 正式獨立DatasetB補充；非原829欄合併 | 456唯一里；精確來源欄read-back及J/A、J/L、JU/L；兩Notebook乾淨0error；非實體真值 | `{sha(ROOT/SUPP)}` | 本地已驗證；待學生提交 |

### Key Contributions — Chapter 6 Batch Preflight (Pending)

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定責任沿用，個別實際人工未確認） | Codex協助本輪起點保護、獨立補充層／兩Notebook、174資格檢查、人工失敗紀錄與恢復點；未完成Chapter6模型分析 | 待提交（學生VS Code操作）；未從Git作者推定人工貢獻 |
"""
    project=b''.join(lines)+append.encode('utf8');(ROOT/'PROJECT.md').write_bytes(project)
    restored=project[:len(b''.join(lines))].splitlines(keepends=True)
    for i,v in replacement.items():restored[i]=v
    assert b''.join(restored)==old
    write(OUT/'pause_independent_audit.json',{'at_UTC':now(),'protected_files_checked':len(baseline['protected']),
      'protected_violations':violations,'original_helper_and_protocol_pins_checked':True,
      'eligibility_records':174,'all_designs_full_rank':True,'conditional_geometry_gate_count':18,
      'formal_supplementary_layer_rows':456,'clean_data_notebooks':2,'research_outcome_fits':0,
      'charged_synthetic_attempts':8,'additional_synthetic_authorization':False,
      'PROJECT_prefix_restoration_exact':True,'stage_empty':True,'HEAD':git('rev-parse','HEAD'),
      'original_HEAD_unchanged':git('rev-parse','HEAD')==baseline['git']['HEAD'],'Git_writes':0,
      'scope':'Partial preflight and error recovery only, not Unit63–65 completion'})
    checkpoint('B05_PAUSED','Method validation incomplete; awaiting additional synthetic budget; no real Outcome fits',
       next_legal_work='Only proceed with new synthetic attempts after explicit increased-budget authorization; retain original8 attempts and use separate IDs',
       blocking_condition='Original8 synthetic attempt cap exhausted by post-fit reporting failure',
       completed_preparatory_work=['immutable protection','current authorization registration','topology independent layer','all174 prefit eligibility','18 conditional geometry source gates','two clean data notebooks','nonfit corrected API serialization fixture'],
       extra_synthetic_permission_pending=True)
    files=[p for p in OUT.rglob('*') if p.is_file() and p.name not in ['partial_delivery_manifest.json','postseal_partial_verification.json']]
    files += list((ROOT/'finding').glob('chapter6_batch_*.py'))
    files += [ROOT/SUPP,ROOT/'data/code/prepare_chapter6_topology_supplementary_layer.ipynb',ROOT/'data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb',ROOT/'PROJECT.md',ROOT/'report/taipei-chapter6-batch-execution-checkpoint.md']
    rows={str(p.relative_to(ROOT)).replace('\\','/'):{'bytes':p.stat().st_size,'sha256':sha(p)} for p in files}
    write(OUT/'partial_delivery_manifest.json',{'scope':'B05_PAUSED partial outputs; not final Chapter6 delivery','files':rows})
    assert all((ROOT/p).stat().st_size==v['bytes'] and sha(ROOT/p)==v['sha256'] for p,v in rows.items())
    write(OUT/'postseal_partial_verification.json',{'files_checked':len(rows),'all_match':True,'manifest_SHA':sha(OUT/'partial_delivery_manifest.json'),'status':'paused_pending_budget_confirmation'})
    print('Partial sealed:',len(rows),'files;',len(baseline['protected']),'prior files unchanged; real fits0')

if __name__=='__main__':audit()
