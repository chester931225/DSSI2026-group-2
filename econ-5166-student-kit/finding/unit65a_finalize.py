"""Final versioned handoff and byte/SHA seal; no estimation or new diagnostics."""
import re
from urllib.parse import unquote
from unit65a_control import *
from unit65a_delivery import md

def main():
    assert read(OUT/'unit65a_independent_verification.json')['failed']==0
    execution=read(OUT/'notebook_execution.json');assert execution['errors']==0 and execution['PNG']==16 and execution['fit_calls']==0
    assert sha(ROOT/execution['path'])==execution['SHA']
    led=read(OUT/'attempt_ledger.json');real=[r for r in led if r['scope']=='real'];assert len(real)==48 and sum(r['point_qualified'] for r in real)==48
    b=pd.read_csv(OUT/'ppml_remediation_before_after.csv').set_index('model_id')
    enhanced=[]
    for r in real:
        s=b.loc[r['model_id']];enhanced.append({**r,'original_failure_class':'F1 confirmed; F2 supported','start_objective_negative_Q':s.original_objective,'final_objective_negative_Q':s.final_objective,'stable_Q_improvement':s.stable_Q_improvement,'start_score':s.original_score,'final_score':s.final_score,'iterations':s.iterations,'backtracking':s.backtracking,'point_qualification':s.qualified,'failure_reason':None,'result_artifact_SHA':r['array_SHA']})
    csv('unit65a_remediation_fit_ledger.csv',enhanced)
    resolution=pd.read_csv(OUT/'chapter6_model_result_resolution_registry.csv');resolution[~resolution.effective_qualified].to_csv(OUT/'ppml_remediation_failure_registry.csv',index=False)
    ep=pd.read_csv(OUT/'primary_hypothesis_results_v2.csv').set_index('contrast_id');em=pd.read_csv(OUT/'chapter6_robustness_evidence_matrix_v2.csv')
    for col in ['restriction_covariance_rank','restriction_covariance_positive']:
        em[col]=em.contrast_id.map(ep[col])
    em.to_csv(OUT/'chapter6_robustness_evidence_matrix_v2.csv',index=False)
    # Actual original50 criteria, avoiding invented replacements.
    request=(OUT/'authorized_request.txt').read_text(encoding='utf-8');section=request.split('至少建立下列50項資格矩陣。',1)[1].split('各項據實標記',1)[0]
    criteria=[(int(n),label) for n,label in re.findall(r'(?m)^(\d+)\t([^\n]+)',section)];assert len(criteria)==50
    rows=[]
    for n,label in criteria:
        status='Blocked' if n==45 else 'Qualified pass' if n in [9,13,21,35,42] else 'Pass'
        evidence='unit65a_independent_verification.json / saved arrays and exact original pins'
        if n in [19,20,21,22,23]:evidence='unit65a_serialization_preflight.json / unit65a_synthetic_method_validation.json / immutable method SHA'
        if n in [24,25,26,27,28,29,30,31]:evidence='unit65a_remediation_fit_ledger.csv / models / priority gate'
        if n in [36,37,38,39]:evidence='all_sensitivity_comparisons_v2.csv / table09–11'
        if n in [40,41,42]:evidence='covariance_operation_ledger.json / recovered Moran / independent arithmetic'
        if n in [43,44,45,46]:evidence='primary_hypothesis_results_v2.csv / substantive_inference_qualification_v2.json'
        if n==48:evidence='notebook_execution.json; clean kernel,47 code cells,16PNG,0error,fit0'
        rows.append({'number':n,'criterion':label,'status':status,'evidence':evidence,'qualification':'技術／數值交付，不等於人工驗收、可靠coverage或因果。' if n!=45 else '原空間過程／有限城市推論依據未解除；正式11項Wald/SE/CI/p均NA。'})
    csv('unit65a_acceptance_review.csv',rows);write(OUT/'unit65a_acceptance_review.json',{'criteria':rows,'status_counts':pd.Series([r['status'] for r in rows]).value_counts().to_dict(),'student_final_review':False,'all_models_point_qualified':True,'all_inference_qualified':False})
    decisions=['接受原數值失敗診斷及F2證據限制','接受固定Newton／IRLS等價方法','接受4次人工驗證及測量限制','接受修復後主PPML點估計','接受原失敗歷史保留與有效版本映射','接受年度／LODO／GEO／R20及反向證據','接受27個covariance數值與3個cluster秩不足','接受全部正式推論NA的研究定位','正式驗收Unit6.4','正式驗收Unit6.5','正式驗收Unit6.5A','是否修訂E62-A–D候選（尚未Finding08）','是否依單元驗收更新83%或88%','是否另正式授權Chapter7']
    state={**read(OUT/'final_status.json'),'starting_checkpoint':'B27','final_checkpoint':'R25','status':'completed_pending_student_review','research_status':'Yellow: numerical points recovered; substantive inference blocked','unit65a_execution_authorized':True,'unit65a_final_student_approval':False,'original_core_budget':171,'original_topology_budget':4,'numerical_remediation_budget':48,'combined_real_fit_ceiling':223,'actual_combined_real_attempts':222,'total_synthetic_attempts':20,'original_score_threshold_modified':False,'original_estimand_modified':False,'original_dataset_modified':False,'original_qualified_models_refitted':0,'new_data_sources':0,'new_findings_formally_approved':False,'unit65b_authorized':False,'Chapter9_authorized':False,'teacher_team_acceptance':False,'pending_decisions':decisions,'recommendation':'有條件審查6.4／6.5，接受正式推論限制後可另授權Chapter7；本次不開始','stop_after_delivery':True,'next_legal_action':'Student research review; STOP'}
    write(OUT/'chapter6_final_student_decision_handoff_v2.json',state)
    # Byte-preserving amendment: replace the first current focus rows and append.
    prior=(OUT/'PROJECT_before_unit65a.bin').read_bytes();s=prior.decode('utf-8');orig=[];new=[]
    replacements={
      'Current task / target variables':'Unit6.5A R25：明示驗收Unit6.3，正式進度79%；48原失敗PPML各一次Newton修復均合格，174唯一模型皆有合格有效結果；222累計真實擬合、20累計人工。新27cov／12Moran完成，正式11項推論NA；等待6.4／6.5／6.5A人工審查，STOP。',
      'Assignment constraints':'原171核心＋4拓樸不重設；另48修復與4人工預算已各用滿。原126合格／174歷史端點／B27及829欄保持；Score≤1e-7及原樣本／權重／offset／FE不變。無資料擴張、NB2、新Finding、Chapter7/9或Git寫入；進度79%不自動升88%。'}
    for field,value in replacements.items():
        pattern=r'(?m)^\| '+re.escape(field)+r' \|.*$';match=re.search(pattern,s);assert match
        original=match.group(0);replacement='| '+field+' | '+value+' |';orig.append(original);new.append(replacement);s=s[:match.start()]+replacement+s[match.end():]
    append='''

## Unit 6.5A — PPML數值修復與Chapter6最終資格（2026-12-03）

學生明示接受原B27技術交付及Yellow；Unit6.3 32核心＋3拓樸正式驗收，進度79%。Unit6.4／6.5／6.5A及教師／全組最終驗收仍Pending。

原174次真實估計、126合格／48不合格及16次人工歷史完整保持。新方法為固定解析Damped Newton／IRLS等價，原參數座標及Score門檻不變；新增4次人工與48次真實各一次接續修復。48皆在一步後合格，累計222真實嘗試、174唯一合格模型。原126合格模型未重擬。

道路密度+5對事故總量CMR1.309382／AME+26.1350件每里兩年；major+10pp對觀測受傷總量CMR1.062681／AME+7.8211人次；人口密度+1萬對面積時間offset集中CMR0.981444，與未調整正相關不同。人口集中LODO11/12負向，其餘反證完整保留，不作因果或個人風險。

原受阻27cov位置實算24數值合法、3cluster秩不足；原12Moran完成。累計63cov（56數值合法、7cluster秩不足）、44描述Moran；原11比較及Holm11保持，正式Wald/SE/CI/p全部NA。E62-A–D僅修訂候選，不核准Finding08。沒有新來源、GIS、套件或NB2。ModeA saved-output review，FullModeB／跨機器未驗證，原ZIP與權利限制保持。

[正式Notebook](finding/taipei_ppml_numerical_remediation_final_qualification.ipynb)／[Unit6.5A報告](report/taipei-ppml-numerical-remediation-final-qualification-completion.md)／[Chapter6 v2](report/taipei-chapter6-association-batch-completion-v2.md)／[三分鐘摘要v2](report/taipei-chapter6-three-minute-summary-v2.md)／[R25交接](finding/assets/taipei_ppml_numerical_remediation_final_qualification/chapter6_final_student_decision_handoff_v2.json)／[清冊](finding/assets/taipei_ppml_numerical_remediation_final_qualification/delivery_manifest.json)。資料檔未變，沒有新Data Artifacts列。

| Name | Contribution | Commit reference |
| --- | --- | --- |
| 詹明翰／謝子詮／曾翊涵（原共同作者；DA／DE／PM預定職責，個別人工工作未確認）；Codex協助 | Unit6.5A程式、數值資格、完整反證、Notebook、交接與PROJECT脈絡；學生／教師／全組驗收分開。 | 待提交（由學生VS Code檢閱／stage／commit／push；Codex無Git寫入） |

最新R25完成本次授權技術交付、待人工研究決策，立即STOP。83%／88%依單元最終驗收另定，Chapter7/9與Unit6.5B均未授權。
'''
    current=ROOT/'PROJECT.md';current.write_bytes((s+append).encode('utf-8'));restored=s
    for old,newline in zip(orig,new):restored=restored.replace(newline,old,1)
    assert restored.encode('utf-8')==prior
    write(OUT/'PROJECT_update_validation.json',{'only_first_current_rows_replaced':True,'historical_prefix_restored_bytes_match':True,'original_SHA':sha(OUT/'PROJECT_before_unit65a.bin'),'updated_SHA':sha(current),'append_only_after_restored_prefix':True})
    # Document actual final execution and audit in the new reports only.
    ver=read(OUT/'unit65a_independent_verification.json')
    addition='\n\n## 最終實際驗證與50項資格\n\n'+md(pd.DataFrame([execution]))+'\n\n獨立原來源／數值／保護核對'+str(ver['total'])+'項通過；25個純政策拒絕案例及7個無擬合資料拒絕案例通過。4,134起始檔保護，原B27 manifest1,587筆歷史expected逐項一致。PROJECT只更新首組兩現行列並追加，還原後前綴bytes一致。\n\n'+md(pd.DataFrame(rows))+'\n\n50項為技術與據實資格矩陣；實質推論Blocked，沒有自動人工驗收或新Finding。\n'
    for p in [ROOT/'report/taipei-ppml-numerical-remediation-final-qualification-completion.md',ROOT/'report/taipei-chapter6-association-batch-completion-v2.md',OUT/'unit65a_completion_report.md',OUT/'chapter6_batch_completion_report_v2.md']:
        oldtext=p.read_text(encoding='utf-8');oldtext=oldtext.split('\n\n## 最終實際驗證與50項資格')[0];p.write_text(oldtext+addition,encoding='utf-8')
    # Verify all local Markdown/notebook links before sealing.
    targets=[ROOT/'PROJECT.md',ROOT/execution['path'],*[(ROOT/'report'/x) for x in ['taipei-ppml-numerical-remediation-final-qualification-completion.md','taipei-chapter6-association-batch-completion-v2.md','taipei-chapter6-three-minute-summary-v2.md']],OUT/'unit65a_completion_report.md',OUT/'chapter6_batch_completion_report_v2.md']
    import nbformat
    links=[]
    for p in targets:
        content='\n'.join(c.source for c in nbformat.read(p,4).cells if c.cell_type=='markdown') if p.suffix=='.ipynb' else p.read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)',content):
            if target.startswith(('http','mailto:','#')):continue
            rel=unquote(target.split('#',1)[0]);q=(p.parent/rel).resolve()
            # PROJECT has pre-existing links. Audit only this task's new links.
            if p.name=='PROJECT.md' and 'unit65a' not in rel and 'ppml-numerical' not in rel and '-v2' not in rel:continue
            okay=q.exists() or q==OUT/'delivery_manifest.json'
            links.append({'source':p.relative_to(ROOT).as_posix(),'target':target,'exists_or_planned_manifest':okay})
    assert all(r['exists_or_planned_manifest'] for r in links),[r for r in links if not r['exists_or_planned_manifest']]
    write(OUT/'final_link_audit.json',links)
    git={k:subprocess.check_output(['git',*v],cwd=ROOT,text=True,encoding='utf-8').strip() for k,v in {'branch':['branch','--show-current'],'HEAD':['rev-parse','HEAD'],'cached_origin_main':['rev-parse','origin/main'],'staged':['diff','--cached','--name-only'],'tracked_diff':['diff','--name-only']}.items()}
    assert git['staged']=='' and len(git['tracked_diff'].splitlines())==1 and git['tracked_diff'].endswith('PROJECT.md');git.update(Git_writes=0,cached_ref_is_not_live_push_proof=True);write(OUT/'git_final_state.json',git)
    # Protection again after all output work, retaining historical expected pins.
    pins=read(OUT/'protected_artifact_registry.json')['files'];bad=[rel for rel,v in pins.items() if not (ROOT/rel).exists() or sha(ROOT/rel)!=v['sha256']];assert not bad,bad
    write(OUT/'final_historical_protection_verification.json',{'files_checked':len(pins),'mismatches':bad,'B27_manifest_SHA':sha(OLD/'delivery_manifest.json'),'original_qualified_refits':0,'old_covariance_Moran_recalculations':0,'PROJECT_restored_prefix_match':True})
    (OUT/'README.md').write_text('''# Unit 6.5A 保存成果與重現範圍

直接以既有DSSI Urban Crash kernel執行 `finding/taipei_ppml_numerical_remediation_final_qualification.ipynb`，只讀保存資料與結果，fit0；不會再計費Newton或空間估計。這是Mode A saved-output review，沒有聲稱Full Mode B／跨機器重現。

`chapter6_model_result_resolution_registry.csv` 對應174原Model ID的有效Fit版本。原126合格模型仍指向B27，48修復指向本目錄models，原失敗與新Fit分開。models保存原X/y/weights/offset、theta、逐列score、H、prediction、原單位映射、Pearson殘差及迭代；effects與完整Jacobian另存。count工作權重1不是trials，有效事故offset從原來源保存。

方法為 `finding/association_methods/ppml_numerical_remediation.py`；事前固定規則及SHA在method registry。沒有修改原方法Helper。4人工及48真實修復額度已各用滿，每ID一次，不得以重現名義重擬。原B27入口與封存不變，新的R25也是停止點。

只補原27cov／12Moran；原36cov及32Moran全部保留。矩陣算式數值合格不代表可靠coverage，全部11正式推論仍NA。完整原來源權利／固定ZIP／來源時點與暴露不足限制保持。

最終學生驗收及Chapter7另議；本次STOP。請學生自行VS Code檢閱、stage、commit、push，AI不做Git寫入。
''',encoding='utf-8')
    checkpoint('R24','Final independent/protection/link/Git audit complete',independent_checks=ver['total'],protected_files=len(pins))
    checkpoint('R25','Final Student Handoff; STOP',status='completed_pending_student_review',qualified_unique_models=174,remaining_unqualified=0,new_covariance_evaluations=27,new_Moran_evaluations=12,substantive_inference_qualified=False,stop=True,next_legal_action='Student review; no Chapter7 authorized')
    selected=[p for p in OUT.rglob('*') if p.is_file() and p.name not in ['delivery_manifest.json','postseal_verification.json'] and not p.name.endswith('.pending')]
    selected+=list((ROOT/'finding').glob('unit65a_*.py'))+[ROOT/'finding/association_methods/ppml_numerical_remediation.py',ROOT/execution['path'],ROOT/'PROJECT.md']
    selected += [ROOT/'report'/x for x in ['taipei-ppml-numerical-remediation-final-qualification-completion.md','taipei-chapter6-association-batch-completion-v2.md','taipei-chapter6-three-minute-summary-v2.md']]
    manifest={p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in selected}
    write(OUT/'delivery_manifest.json',{'scope':'Unit6.5A R25; preserve originalB27; no inference/Finding/human acceptance implied','files':manifest,'excluded':['manifest itself','postseal verification','data/temp QA caches'],'frozen_original_B27_manifest_SHA':'a45ae9c7e7a8ff566a654157a4774eaa8cf1ce5ffb2c61ad340122addcf53a87'})
    mismatch=[rel for rel,v in manifest.items() if sha(ROOT/rel)!=v['sha256'] or (ROOT/rel).stat().st_size!=v['bytes']];assert not mismatch
    write(OUT/'postseal_verification.json',{'manifest_SHA':sha(OUT/'delivery_manifest.json'),'files_checked':len(manifest),'all_match':not mismatch,'final_checkpoint':'R25','real_attempts':222,'unique_qualified_models':174,'formal_inference_qualified':False,'student_review_pending':True,'STOP':True})
    print('R25 sealed',len(manifest),'files; manifest SHA',sha(OUT/'delivery_manifest.json'))

if __name__=='__main__':main()
