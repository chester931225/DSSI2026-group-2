"""Final honest acceptance, minimal PROJECT update, B27 seal and STOP."""
import sys,re
import numpy as np,pandas as pd,nbformat
from chapter6_batch_control import *
from chapter6_batch_integrate import REPORTS,INTEGRATED,collect,md
from chapter6_batch_delivery import asset

def acceptance():
    text=(OUT/'authorized_request.txt').read_text('utf8');section=text.split('32. Final Technical Acceptance',1)[1].split('33. PROJECT.md',1)[0]
    criteria=[(int(k),v.strip()) for k,v in re.findall(r'(?m)^(\d+)\t([^\r\n]+)',section)]
    assert len(criteria)==50
    special={8:('Qualified pass','原8次封存失敗保留，新授權8次數值驗證通過；穩定score/曲率而optimizer旗標False；一個同固定步長Decimal覆核'),
      14:('Qualified pass','原W模型3個trial加權fractional/grouped score合格；不宣稱事件獨立或正式binomial分布成立'),
      24:('Fail','主要P-N-freeA-S3未達score門檻；端點保存、不重跑，不以補充模型替代'),
      25:('Fail','主要P-J-freeA-S3未達score門檻，無合格主要受傷負擔效果'),
      26:('Fail','資料offset domain合法；主要P-N-areaTime-S3估計未達門檻，不能當方法成功'),
      27:('Fail','正值Nvalid44211使用正確，但P-J-validN-S3未達score門檻'),
      28:('Qualified pass','S2兩個自由面積估計合格；主要REG-S3自由面積未合格；gamma=1正式判定NA'),
      29:('Qualified pass','原量／密度／自由面積／offset契約與有限補充完成；主要負擔效果受阻'),
      31:('Qualified pass','原Wendland/Bartlett固定6規格；數值算式與實質推論資格分開'),
      32:('Qualified pass','原1000m有限支持如實保留；不聲稱鄰域數足以保證推論'),
      33:('Qualified pass','63位置中36實算、32數值合法、4cluster rank不足；27父模型受阻'),
      34:('Qualified pass','32份完整Delta GVG保存，T5閉合秩不足不反轉；沒有正式AME SE/CI資格'),
      35:('Qualified pass','44位置中32描述Moran、12父模型不合格NA；原W/孤立/ID保持；無置換p'),
      36:('Qualified pass','84次LODO中59合格25未合格；原主負擔未合格，不以刪區值替換；有限範圍非CI'),
      37:('Qualified pass','14次年度中10合格4未合格；2025比例455、count456，固定B2/B3非獨立驗證'),
      39:('Qualified pass','18資料資格均通過；9比例估計合格、9負擔未合格；未重做GIS'),
      40:('Fail','原3次R20敏感度已嘗試但均未達分數門檻；只移除True10保留Unknown418，不能宣稱模型穩健'),
      41:('Blocked','11限制R完整保留，PC05/06各df4；因實質推論資格不足不執行正式Wald'),
      42:('Qualified pass','固定11 family及NA處理通過；11個實測p與adjusted-p均NA，placeholder1不當結果')}
    rows=[]
    for number,criterion in criteria:
        status,note=special.get(number,('Pass','授權範圍已由保存檔／獨立驗證核對；不代表學生／教授／全組驗收或因果結論'))
        rows.append({'number':number,'criterion':criterion,'status':status,'evidence':note})
    pd.DataFrame(rows).to_csv(OUT/'chapter6_technical_acceptance_50.csv',index=False);write(OUT/'chapter6_technical_acceptance_50.json',rows)
    return pd.DataFrame(rows)

def project_update():
    p=ROOT/'PROJECT.md';current=p.read_bytes();lines=current.splitlines(keepends=True)
    updates={b'| Current task / target variables |':'| Current task / target variables | Chapter6 B27：171核心＋3拓樸＝174次真實估計已依原ID嘗試，126數值合格、48未合格。主要比例與完整T5合格，三主要PPML未達原門檻；63cov位置／44Moran／11固定限制保存，正式SE/CI/p皆NA。正式進度74%，新結果人工審查Pending；交付即STOP。 |',
      b'| Assignment constraints |':'| Assignment constraints | 保持6H／11比較／7主模型／REG-S3與171＋4上限，原8失敗人工＋明示新增8計16次，不重設預算；真實失敗不補跑。6.2B已最終接受，DatasetB拓樸正式獨立採用，原829欄／候選不覆寫。無新來源／GIS／套件／環境安全／Git寫入；不核准新Finding或開始Chapter7/9。 |'}
    for prefix,value in updates.items():
        i=next(i for i,l in enumerate(lines) if l.startswith(prefix));ending=b'\r\n' if lines[i].endswith(b'\r\n') else b'\n';lines[i]=value.encode('utf8')+ending
    # Preserve the prior pause append verbatim; append the final status after it.
    append=f"""

## Chapter 6 Batch — 2026-12-03 Final B27 (Yellow, STOP)

本次明示接受前序與6.2B全市技術成果、Revision3.0正式架構與題目「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」，正式採用獨立DatasetB道路拓樸層，授權6.3–6.5連續依技術閘門執行。此為本輪核准，不覆寫歷史Pending／False。

原171核心全部嘗試，獨立拓樸3次且重用同456里主baseline，合計174≤175。126數值合格、48未合格；6.3為32核心＋3拓樸全合格，6.4為5/12合格，6.5為86/127合格。原8次人工封存失敗保留，明示新增8次後通過方法閘門，人工共16；無擬合重試、改演算法或容許值。

主要局部AME：RD+5對路口+2.5373pp，major+10pp對追撞+0.7415pp，人口密度+10000對人車代理+0.9660pp。完整T5高齡+10pp之晨間-3.1576pp／日間+4.6687pp；五類與兩年齡全向量保留。拓樸J/L+1之路口AME+1.6541pp（詳正式表精確值）；不是實體路口真值、交通暴露或因果。

三主要PPML未達原分數門檻，不報合格負擔／集中CMR。原63cov位置為36實算／32數值合法／4cluster rank不足／27父模型受阻；44Moran為32描述與12受阻。單一固定城市及有限鄰域未有足夠實質空間推論依據，11限制與Holm家族保持，全部正式Wald／SE／CI／p及adjusted-p皆NA。不是「沒有關聯」，也不以iid替代。

LODO84（59合格）、年度14（10合格）、低N8（全合格）、GEO18（9比例合格、9負擔未合格）、R20 3（未合格）完整保存。所有失敗／反向／弱結果保持，無新Finding核准。正式進度74%，6.3技術可對應79%規劃節點；主要負擔與推論受阻，不把83/88%登錄無保留完成或人工驗收。

[整合報告](report/{INTEGRATED})／[3分鐘摘要](report/taipei-chapter6-three-minute-summary.md)／[6.3 Notebook](finding/{DIRS['6.3']}.ipynb)／[6.4 Notebook](finding/{DIRS['6.4']}.ipynb)／[6.5 Notebook](finding/{DIRS['6.5']}.ipynb)／[50項驗收](finding/assets/taipei_chapter6_association_execution/chapter6_technical_acceptance_50.csv)／[最終交接](finding/assets/taipei_chapter6_association_execution/chapter6_final_student_decision_handoff.json)。

原Association829欄兩表、候選與2,546前序檔保持。ModeA saved-file核對，FullModeB未驗證，固定ZIP／權利限制保持。原獨立拓樸補充層Data Artifacts列保持精確SHA；模型參數、score、H、sample與Jacobians為finding結果，不另作新原始資料。

### Key Contributions — Chapter 6 Final Batch (Pending)

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定責任保持，個別人工工作未確認） | Codex協助本輪模型／資格／完整反證／圖表／Notebook／獨立核對／報告；主要負擔與正式推論受阻如實保留；未冒充各人手工或教授／全組驗收 | 待提交；由學生VS Code檢閱／stage／commit／push，cached origin非即時push證據 |

下一步僅人工研究審查。若需PPML實作修訂、重估或改推論契約，另定驗證及預算；本輪B27 STOP，Chapter7/9與新Finding未授權。
"""
    # Use saved exact IR instead of a hand-copied rounded narrative value.
    ir=float(pd.read_csv(OUT/'models/EXT-I2-intersection_effects.csv').query("variable=='osm_junction_nodes_per_road_km'").AME.iloc[0])
    append=append.replace('+1.6541pp',f'{ir:+.4f}pp')
    marker='## Chapter 6 Batch — 2026-12-03 Final B27'.encode('utf8')
    content=b''.join(lines)
    if marker not in content:content+=append.encode('utf8')
    p.write_bytes(content)
    # Recover the exact original prefix by restoring only its two permitted rows.
    old=(OUT/'PROJECT_before_batch.bin').read_bytes();oldlines=old.splitlines(keepends=True);newlines=content.splitlines(keepends=True)
    prefix=newlines[:len(oldlines)]
    for token in updates:
        i=next(i for i,l in enumerate(oldlines) if l.startswith(token));prefix[i]=oldlines[i]
    assert b''.join(prefix)==old
    write(OUT/'PROJECT_update_validation.json',{'original_prefix_restored_exact':True,'old_pause_append_retained':True,
       'only_two_original_rows_modified':True,'official_progress':.74,'unreserved_83_88_completion_claim':False})

def finalize():
    if read(OUT/'latest_checkpoint.json').get('checkpoint')=='B27' and (OUT/'postseal_final_verification.json').exists():
        print('B27 already sealed; STOP. No mutation or next chapter.');return
    state,e=collect();records=read(OUT/'notebook_execution.json')
    assert len(records)==5 and all(r['clean_kernel'] and r['errors']==0 and r['sha256']==sha(ROOT/r['path']) for r in records)
    validation=read(OUT/'chapter6_independent_final_verification.json');assert not validation['failures']
    assert len(state)==174 and sum(m['diagnostics']['finite_reliable_point'] for m in state.values())==126
    a=acceptance();project_update()
    # Publish explicit result/sample and failure registries without overwriting original contracts.
    modelrows=[]
    for m in state.values():modelrows.append({k:m.get(k) for k in ['model_id','unit','family','role','outcome','N','parameters','design_rank','sample_ID_SHA','outcome_mean','objective_weight','AME_average','denominator_total','offset','free_area_term','district_reference']}|m['diagnostics'])
    pd.DataFrame(modelrows).to_csv(OUT/'actual_model_result_sample_registry.csv',index=False)
    pd.DataFrame([r for r in modelrows if not r['finite_reliable_point']]).to_csv(OUT/'failed_model_registry.csv',index=False)
    write(OUT/'research_framework_revision3_batch_approval.json',{'source':'Current explicit batch attachment','formal_title':'都市空間異質性與交通事故型態之關聯：以臺北市行政里為例','Revision3_framework_approved':True,'old_versions_preserved':True,'new_results_student_accepted':False})
    write(OUT/'chapter6_research_progress.json',{'official_student_approved':.74,'unit63_technical_planning_milestone':.79,'unit64_unreserved_83_claim':False,'unit65_unreserved_88_claim':False,
       'execution_scope_complete':True,'scientific_all_models_successful':False,'reason':'Main burden point qualification failed and substantive spatial inference blocked; no automatic human acceptance'})
    handoff={'status':'completed_authorized_execution_scope_with_failures_and_inference_blocks_pending_student_review',
      'checkpoint':'B27','stop':True,'core_attempts':171,'topology_attempts':3,'real_attempts_total':174,'real_cap':175,
      'numerically_qualified_real_models':126,'unqualified_real_models':48,'synthetic_original_failed':8,'additional_synthetic_authorized_and_used':8,
      'main_composition_models_qualified':True,'main_burden_models_qualified':False,'formal_inference_qualified':False,
      'covariance_positions':63,'covariance_actually_evaluated':36,'numerically_valid_covariances':32,'invalid_cluster_covariances':4,'blocked_covariances':27,
      'Moran_positions':44,'Moran_descriptive_values':32,'Moran_blocked':12,'fixed_primary_contrasts':11,'actual_formal_p_values_available':0,
      'new_findings_approved':False,'Chapter7_9_authorized':False,'student_acceptance_of_new_results':False,'professor_team_acceptance':False,
      'official_progress':.74,'required_human_decisions':['Interpret bounded composition/topology associations and all counterevidence','Review numerical PPML failures without substituting another model','Decide whether any revised implementation/inference contract and new fit budget are needed','Review E62 candidates; do not number or approve a Finding automatically'],
      'next_legal_work':'Student research review only; automatic resume at B27 must remain stopped',
      'Mode':'A saved-file local','FullModeB_verified':False,'Git_writes':0,'kernel_environment_security_packages_changed':False}
    write(OUT/'chapter6_final_student_decision_handoff.json',handoff)
    # Every required milestone has an evidence-backed record, not an invented earlier date.
    for code,description in [('B06','Primary scalar models saved'),('B07','Supplementary scalar/OLS/matched models saved'),('B08','Full T5 saved'),('B09','Full C4 saved'),('B10','Three bounded topology fits saved'),('B12','Primary PPML attempted and failed original score qualification'),('B13','All12 burden attempts and source/offset audits saved')]:
        if not (OUT/f'checkpoint_{code}.json').exists():checkpoint(code,description,recorded_posthoc_from_immutable_attempt_timestamps=True)
    checkpoint('B24','Unit65 fixed sensitivity/covariance/Moran/test positions technically delivered with explicit failed/blocked qualifications',completed_units=['6.3 scope','6.4 scope with failures','6.5 scope with substantive blocks'])
    model_checks=sum(read(OUT/f'unit{u}_independent_verification.json')['checks'] for u in ['63','64','65'])
    checkpoint('B26','Independent source/numerical/protection and final Notebook checks passed',independent_model_checks=model_checks,independent_final_checks=validation['checks'])
    checkpoint('B27','Final Chapter6 student handoff; STOP',status=handoff['status'],completed_units=['6.3','6.4 execution scope with failures','6.5 execution scope with inference blocks'],
       next_legal_work='Student research review only; do not fit further models or startChapter7',stop=True,
       official_progress=.74,technical_88_unreserved=False,pending_core_model_IDs=[],budget_reconciliation=balance())
    gitstate={'HEAD':git('rev-parse','HEAD'),'branch':git('branch','--show-current'),'cached_origin_main':git('rev-parse','origin/main'),
        'stage':git('diff','--cached','--name-only'),'tracked_diff':git('diff','--stat'),'status':git('status','--porcelain'),
        'Git_writes':0,'cached_ref_not_current_remote_push_proof':True}
    assert not gitstate['stage'];write(OUT/'git_final_state.json',gitstate)
    # Add final execution/acceptance to the four human-readable reports before sealing.
    appendix='\n## 最終乾淨執行與獨立驗證\n\n'+md(pd.DataFrame(records)[['path','clean_kernel','code_cells','PNG','errors','review_fit_calls','sha256']])
    appendix+=f"\n模型來源／數值獨立核對{model_checks:,}項通過，另{validation['checks']}項獨立推論算式／預算／保護核對通過；18個授權拒絕案例未執行禁止操作。前序2,546檔保持，PROJECT僅兩現行列及本輪追加，還原原列後前綴bytes一致。計數模型單位工作權重與offset原分母已分開登錄，參數／score／H／預測payload逐位未變。\n"
    for rel in [INTEGRATED,*REPORTS.values()]:
        p=ROOT/'report'/rel;text=p.read_text('utf8')
        text=text.replace('## Table 5 — Complete C4 supplementary AMEs (all components, pp)\n','## Table 5 — Complete C4 supplementary AMEs (all components, pp)\n\nComponent依序0追撞、1側撞、2人車代理、3Other valid；參照3只供識別。\n')
        text=text.replace('## Table 12 — Annual actual models; failed baselines not replaced\n','## Table 12 — Annual actual models; failed baselines not replaced\n\n比例AME單位為pp，計數AME為每里期望觀測數改變，不能混同比較。finite_reliable_point=False列僅最佳化端點診斷，不是合格AME；完整effect_unit與分母見CSV Registry。\n')
        if '## 最終乾淨執行與獨立驗證' not in text:text+=appendix
        if rel==INTEGRATED:text+='\n## 50項實際技術／方法驗收\n\n'+md(a)
        p.write_text(text,encoding='utf8')
    # Update each final unit manifest; earlier stage gate snapshots are retained.
    for unit in ['6.3','6.4','6.5']:
        f=asset(unit);localreport=f/f'unit{unit.replace(".","")}_completion_report.md'
        localtext=(ROOT/'report'/REPORTS[unit]).read_text('utf8').replace('(../finding/','(../../').replace(f'({INTEGRATED})',f'(../../../report/{INTEGRATED})')
        localreport.write_text(localtext,encoding='utf8')
        write(f/'unit_final_qualification.json',{'unit':unit,'status':'Qualified technical delivery','student_acceptance':False,'Chapter6_final_handoff':handoff['status'],'notebook_execution':next(r for r in records if r['path']==f'finding/{DIRS[unit]}.ipynb')})
        write(f/f'unit{unit.replace(".","")}_checkpoint.json',{'unit':unit,'status':'execution_scope_complete_with_qualifications','final_batch_checkpoint':'B27','student_review_pending':True,'next':'STOP; final student research review'})
        write(f/'final_student_handoff.json',handoff)
        if unit=='6.5':write(OUT/'unit65_technical_gate.json',{'status':'Yellow','authorized_execution_scope_delivered':True,'substantive_inference_blocked':True,'continue_to_Chapter7':False,'next':'B27 STOP and student review'})
        files=[p for p in f.rglob('*') if p.is_file() and p.name!='delivery_manifest.json']+[ROOT/'finding'/f'{DIRS[unit]}.ipynb']
        write(f/'delivery_manifest.json',{'phase':'final with qualification','earlier_gate_snapshot':'global gate_history/','files':{p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in files}})
    excluded={'delivery_manifest.json','postseal_final_verification.json'}
    files=[p for p in OUT.rglob('*') if p.is_file() and p.name not in excluded and p.suffix!='.tmp']
    files+=list((ROOT/'finding').glob('chapter6_batch_*.py'))+[ROOT/'PROJECT.md']
    for unit in ['6.3','6.4','6.5']:files+=list(asset(unit).rglob('*'))+[ROOT/'finding'/f'{DIRS[unit]}.ipynb']
    files += [ROOT/'data/code/prepare_chapter6_topology_supplementary_layer.ipynb']+list((ROOT/'data/processed/chapter6_association').glob('*'))
    files += [ROOT/'report'/r for r in [INTEGRATED,*REPORTS.values(),'taipei-chapter6-three-minute-summary.md','taipei-chapter6-batch-execution-checkpoint.md']]
    entries={p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in files if p.is_file()}
    write(OUT/'delivery_manifest.json',{'scope':'Final B27; authorized execution delivered with failures and substantive inference blocks',
      'files':entries,'excludes':['global manifest itself','postseal_final_verification.json','.tmp transient files'],
      'historical_partial_manifest':'Prior paused/gate manifests bind their earlier versions; current file identities are in this final manifest'})
    assert all((ROOT/p).stat().st_size==info['bytes'] and sha(ROOT/p)==info['sha256'] for p,info in entries.items())
    write(OUT/'postseal_final_verification.json',{'manifest_SHA':sha(OUT/'delivery_manifest.json'),'files_checked':len(entries),'all_match':True,'latest_checkpoint':'B27','STOP':True,
       'formal_inference_still_unqualified':True,'all_models_successful':False,'student_review_pending':True})
    print('FINAL B27 STOP:',len(entries),'files sealed;174fits126qualified48failed; no new Finding/Git write')
if __name__=='__main__':finalize()
