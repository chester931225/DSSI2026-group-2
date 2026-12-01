"""Preserve previous work, update authorized context and freeze U57 delivery."""
from pathlib import Path
import sys,json,platform
import numpy as np,pandas as pd
import unit57_control as g
R=g.ROOT;O=g.OUT
def context():
 initial=(R/'data/temp/unit57/PROJECT_initial.md').read_bytes();current=(R/'PROJECT.md').read_bytes();assert current==initial,'Only update original Unit57 context once; review existing update first'
 oldlines=initial.splitlines(keepends=True);lines=[];n=0
 replacements={'| Current task / target variables |':'| Current task / target variables | Unit5.7候選研究技術完成：四家族×K2/3/4、396fit/7920starts、共同456里資訊與短名單九外部；建議F供共同審查，正式M03/M04保持；STOP等待人工架構決策。 |','| Assignment constraints |':'| Assignment constraints | U57候選不取代原M03/M04/B-M04；原B2/Findings01–04保護，05/06仍候選未核准；新主模型/新架構/Chapter5最終人工驗收/Chapter6設計方法執行均未核准。無新資料/GIS/套件或Git寫入。 |'}
 for line in oldlines:
  s=line.decode('utf8');key=next((k for k in replacements if s.startswith(k) and n<2),None)
  if key:
   ending='\r\n' if line.endswith(b'\r\n') else '\n';line=(replacements[key]+ending).encode('utf8');n+=1
  lines.append(line)
 assert n==2;prefix=b''.join(lines)
 rows=[]
 for stem in ['unit57_village_feature_counts','unit57_calendar_observation_summary']:
  p=f'data/processed/{stem}.csv';rows.append(f'| Unit5.7 {stem} | analysis：候選特徵／日曆診斷，不是正式主模型或train/test副本 | [{stem}.csv]({p}) | [獨立文件](data/processed/{stem}_documentation.ipynb) | [處理Notebook](data/code/prepare_unit57_candidate_features.ipynb)／[feature helper](data/code/unit57_feature_preparation.py)／[calendar helper](data/code/unit57_calendar_summary.py) | 1368里期唯一鍵、完整分母/零NA、乾淨kernel及獨立核對；原source-row/來源限制保持 | `{g.sha(R/p)}` |')
 append='''

## Unit 5.7 — Clustering Design Reassessment（2026-12-01現行交接）

學生本次接受5.4–5.6技術成果作固定輸入，未代表Chapter5最終人工驗收。Phase1概念／預算與Phase2確切規格在fit前分階段凍結；只新增U57-T5/T24/C4/TC20×K2/3/4候選，12主＋12alpha0＋360subsample＋12年2024訓練=396fit、7920初始化。原五Chapter4模型、labels/名稱、中心、Scaler/先驗/權重不改；不重擬合原模型、原GIS或前序Chapter5。

原S0 44,212筆與共同碰撞/聯合44,197核對。新T5晨間06–09不覆寫原A1 07–09，碰撞未知不放Other；全分布和條件比例、分母、零/NA及T24/TC20稀疏保持。逐筆中介只存ignored `data/temp/unit57`，來源/hash與storage migration可供本機追溯，不公開複製原事故。

全部12主要模型完整輪廓、原生與共同空間、資訊損失、事件擾動/子樣本/年度/alpha0/N≥10/20，以及原M03/M04交叉保留。共同456里27模型（含12raw/兩歷史/K1解析）×9尺度243列；K2對M04、K3對M03，K4異K參考不宣稱優越。短名單事前規則各K2才讀B5＋C4，36新＋36歷史參考比較，沒有B2/額外B3或B↔事故相關迴歸。

研究建議為OptionF：分群降為次要描述工具，C4/T5可供解釋分布；正式狀態仍A保持。C4/T5較清楚但全部年度ARI約0.014–0.160、alpha0/10 ARI約0.019–0.536；時間/碰撞同K交叉ARI近0，單面向失去路口/另一面向資訊。E可提供互補但非預設勝者。原側撞/深夜里Pearson−0.210；原群0 joint側撞且深夜1.7475%接近邊際乘積1.7523%，不能以名稱解釋統一機制。沒有出行目的、交通暴露或因果證據。

正式交付：[分析Notebook](finding/taipei_clustering_design_reassessment.ipynb)、[Completion Report](report/taipei-clustering-design-reassessment-completion.md)、[完整成果與manifest](finding/assets/taipei_clustering_design_reassessment/delivery_manifest.json)、[人工決策交接](finding/assets/taipei_clustering_design_reassessment/unit57_student_decision_handoff.json)。分析33章/36 code cells/24內嵌PNG/0error；處理與兩資料文件亦乾淨執行，review fit0。獨立44項/24人工情境/15負向通過。Windows既有DSSI ACL流程執行kernel，沒有改ACL/環境/安裝套件/新資料或GIS；FullModeB/跨機器未驗證，原固定ZIP與權利依賴保持。

新主/對照模型、架構、改題目、Findings05/06及Chapter5最終人工驗收均待共同決策；原Findings01–04核准範圍/GMM OptionC保持。Chapter6只列設計問題，所有設計/方法/執行核准False。無5.3B/5.3C、TrackB實際分析、Chapter6–9、Git stage/commit/push/fetch/pull/reset/clean/分支操作。main/HEAD/cached origin仍c0a59f45f34db5063d17086596824d15761fbcee、stage空；即時遠端未驗證，學生自行檢閱提交。

### Unit5.7 Data Artifacts（沿原七欄；一資料檔一列）

| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
'''+ '\n'.join(rows)+'''

### Unit5.7責任與實際貢獻（待人工確認）

| Unit | Primary Owner | Collaborator | Reviewer | Deliverables | Actual Contribution |
| --- | --- | --- | --- | --- | --- |
| Unit5.7 | DA詹明翰：預定研究分析／模型與解釋 | DE謝子詮：預定來源／分母／特徵工程與重現 | PM曾翊涵：預定範圍／文件／交付協調 | 分析Notebook、處理及資料文件、24圖、完整模型/資訊/反證、報告與人工交接 | Codex本輪協助程式／數值／圖／核對；三共同作者保持；個別學生人工工作與教師全組驗收未確認，不能由職務或Git作者推定。 |

本次已授權工作完成即STOP，等待學生與ChatGPT審查實際證據，再決定是否調整研究架構。原歷史段落及所有先前未提交內容保持；只有首組現行task/constraints兩列更新，另追加本節。
'''
 (R/'PROJECT.md').write_bytes(prefix+append.encode('utf8'));assert (R/'PROJECT.md').read_bytes().startswith(prefix)
 # Show exact old/new allowed lines; all remaining initial bytes are preserved in order.
 g.save('PROJECT_update_validation.json',{'initial_sha256':g.sha(R/'data/temp/unit57/PROJECT_initial.md'),'new_sha256':g.sha(R/'PROJECT.md'),'replaced_initial_lines':2,'replacement_fields':list(replacements),'append_only_after_initial_except_two_lines':True,'data_artifact_rows':2,'historic_title_and_all_other_lines_preserved':True});print('PROJECT updated:2 current rows plus Unit57 append; historical lines preserved')
def audit():
 g.authorize('deliver');assert g.verify_previous()==1240;pins=g.read(O/'protected_previous_artifacts.json')
 for rel,h in pins['historical_expected'].items():assert g.sha(R/rel)==h
 for key in ['analysis','processing','features_doc','calendar_doc']:
  r=g.read(O/f'notebook_execution_{key}.json');assert g.sha(R/r['path'])==r['sha256'] and r['clean_kernel'] and r['errors']==0
 # Reopen all newly published files; event intermediate intentionally excluded.
 for p in O.rglob('*.json'):g.read(p)
 for p in O.glob('*.csv*'):pd.read_csv(p,nrows=2)
 for p in O.glob('*.npz'):
  with np.load(p,allow_pickle=False) as a:assert a.files
 figures=g.read(O/'figure_manifest.json');covered=set()
 for fig in figures['figures']:
  assert g.sha(R/fig['path'])==fig['sha256'];covered.update(fig['required_content_types'])
 assert set(range(1,29))<=covered and len(figures['figures'])==24
 ledger=g.read(O/'unit57_fit_ledger.json')['fits'];assert len(ledger)==396 and all(x['status']=='completed' for x in ledger);assert len(list((O/'models').glob('*.json')))==396
 registry=g.read(O/'unit57_candidate_model_registry.json')
 for entry in registry['models']:
  entry['status']='completed_candidate_only';entry['main_parameter_sha256']=g.sha(O/'models'/(entry['model_id']+'-main.json'));entry['formal_adoption']=False
 registry['actual_completed_fit_calls']=396;registry['initialization_starts']=7920;g.save('unit57_candidate_model_registry.json',registry)
 readiness=g.read(O/'execution_readiness.json');readiness.update(fit_calls=396,fit_allowed=False,fit_budget_exhausted=True,technical_analysis_complete=True,formal_adoption=False,next_action='STOP pending human architecture decision');g.save('execution_readiness.json',readiness)
 diff=g.git('diff','--name-only').splitlines();assert all(x.endswith('PROJECT.md') for x in diff);assert not g.git('diff','--cached','--name-only');initial=g.read(O/'workspace_preflight.json');assert g.git('rev-parse','HEAD')==initial['HEAD'] and g.git('rev-parse','refs/remotes/origin/main')==initial['cached_origin_main'] and g.git('branch','--show-current')==initial['branch']
 assert g.git('check-ignore','data/temp/unit57/unit57_accident_events.csv.gz');assert not (R/'data/processed/unit57_accident_events.csv.gz').exists()
 g.save('git_final_state.json',{'branch':g.git('branch','--show-current'),'HEAD':g.git('rev-parse','HEAD'),'cached_origin_main':g.git('rev-parse','refs/remotes/origin/main'),'stage':g.git('diff','--cached','--name-only'),'tracked_diff':diff,'working_tree':g.git('status','--porcelain=v1','--untracked-files=all'),'Git_writes':0,'live_remote_push':'unverified; no fetch','student_submission':'VS Code review/stage/commit/push by student'})
 v=g.read(O/'unit57_independent_verification.json');assert v['independent_checks']==44 and v['synthetic_cases']==24 and v['negative_cases']==15
 import sklearn,scipy,matplotlib,geopandas,shapely,nbformat,nbclient
 g.save('environment_versions.json',{'Python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scipy':scipy.__version__,'sklearn':sklearn.__version__,'matplotlib':matplotlib.__version__,'geopandas':geopandas.__version__,'shapely':shapely.__version__,'nbformat':nbformat.__version__,'nbclient':nbclient.__version__,'installation_or_environment_change':False})
 h=g.read(O/'unit57_student_decision_handoff.json');h['unit57_technical_completion']=True;h['completion_status']='completed_pending_human_architecture_decision_STOP';h['technical_delivery_receipts']={k:g.sha(O/f'notebook_execution_{k}.json') for k in ['analysis','processing','features_doc','calendar_doc']};g.save('unit57_student_decision_handoff.json',h)
 for key in ['new_primary_model_approved','new_comparison_model_approved','new_clustering_architecture_approved','finding05_approved','finding06_approved','chapter5_final_student_approval','chapter5_full_reanalysis_authorized','chapter6_execution_authorized','chapter6_design_or_methods_approved','git_write_authorized']:assert h[key] is False
 g.save('unit57_reproducibility.json',{'independent_verifier':'finding/verify_unit57_clustering_design.py','independent_checks':44,'synthetics':24,'negative_tests':15,'original_protected_files':1240,'historical_expected':689,'fit_calls':396,'initialization_starts':7920,'old_model_Scaler_prior_refits':0,'review_notebook_fit_calls':0,'fixed_local_event_dependency':g.read(O/'candidate_feature_registry.json')['events_file'],'FullModeB_cross_machine':'unverified; original fixedZIP and licensing dependencies retained','not_professor_whole_team_or_student_human_acceptance':True})
 g.save('final_delivery_audit.json',{'previous_files_checked':1240,'historical_expected_checked':689,'model_parameter_files':396,'primary_model_count':12,'complete_group_cards':36,'common_information_rows':243,'limited_new_external_pairs':36,'historical_reference_pairs':36,'figure_count':24,'all_required_visual_content_types':28,'clean_notebooks':4,'analysis_embedded_PNG':24,'notebook_errors':0,'reserved_human_flags_all_false':True,'event_intermediate_ignored_not_published':True,'PROJECT_only_previous_mutation':True,'Git_writes':0,'open_risks':['annual weak and alpha/event perturbation sensitive','finite counts and same-source validation','formal architecture/findings and final human review pending','FullModeB/cross-machine not verified']})
 print('Final artifact/protection/Notebook/Git audit passed')
def manifest():
 files=list(O.rglob('*'));files=[p for p in files if p.is_file() and p.name not in ['delivery_manifest.json'] and not p.name.endswith('.partial')]
 for rel in ['finding/unit57_control.py','finding/unit57_models.py','finding/unit57_comparison.py','finding/unit57_plots.py','finding/unit57_delivery.py','finding/unit57_report.py','finding/finalize_unit57_delivery.py','finding/verify_unit57_clustering_design.py','finding/taipei_clustering_design_reassessment.ipynb','data/code/unit57_feature_preparation.py','data/code/unit57_calendar_summary.py','data/code/prepare_unit57_candidate_features.ipynb','data/processed/unit57_village_feature_counts.csv','data/processed/unit57_village_feature_counts.schema.json','data/processed/unit57_village_feature_counts_documentation.ipynb','data/processed/unit57_calendar_observation_summary.csv','data/processed/unit57_calendar_observation_summary.schema.json','data/processed/unit57_calendar_observation_summary_documentation.ipynb','PROJECT.md']:files.append(R/rel)
 rows=[]
 for p in sorted(set(files)):
  assert p.stat().st_size<25*1024**2,p
  rows.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':g.sha(p)})
 g.save('delivery_manifest.json',{'files':rows,'self_excluded':True,'narrative_report_excluded_to_avoid_cycle':'report/taipei-clustering-design-reassessment-completion.md','local_event_intermediate_excluded':True,'original_sources_listed_only_by_dependencies':True,'all_files_under25MiB':True})
 for row in rows:assert (R/row['path']).stat().st_size==row['bytes'] and g.sha(R/row['path'])==row['sha256']
 print('Manifest',len(rows),'files, SHA',g.sha(O/'delivery_manifest.json'))
if __name__=='__main__':{'context':context,'audit':audit,'manifest':manifest}[sys.argv[1]]()
