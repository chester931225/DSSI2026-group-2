"""Clean saved-output review, truthful45 criteria and final delivery seal."""
from chapter7_batch2_control import *
import nbformat,time,asyncio,re

NOTEBOOKS=['data/code/prepare_chapter7_temporal_joint_datasets.ipynb','data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb','finding/taipei_temporal_accident_burden.ipynb','finding/taipei_joint_spatiotemporal_accident_burden.ipynb']
REPORTS=['report/chapter7_batch2_completion_report.md','report/chapter7_batch2_three_minute_research_summary.md','report/chapter7_temporal_accident_burden_completion.md','report/chapter7_joint_spatiotemporal_accident_burden_completion.md']
def review():
 tmp=ROOT/'data/temp/chapter7_batch2_review'
 for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
  p=tmp/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
 os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1'
 if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
 from nbclient import NotebookClient
 pins={str(p):sha(p) for folder in [A/'models',J/'models',A/'synthetic'] for p in folder.glob('*') if p.is_file()};pins[str(A/'chapter7_batch2_attempt_ledger.json')]=sha(A/'chapter7_batch2_attempt_ledger.json');rows=[]
 for rel in NOTEBOOKS:
  path=ROOT/rel;n=nbformat.read(path,4);start=time.perf_counter();NotebookClient(n,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute();nbformat.write(n,path);errors=[o for c in n.cells for o in c.get('outputs',[]) if o.output_type=='error'];assert not errors
  r={'path':rel,'clean_kernel':True,'kernel':'DSSI Urban Crash','code_cells':sum(c.cell_type=='code' for c in n.cells),'PNG':sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),'errors':len(errors),'seconds':time.perf_counter()-start,'SHA':sha(path),'mode':'Mode A saved-output review','fit_calls':0,'covariance_calls':0,'MC_calls':0,'bootstrap_draws':0,'original_environment_ACL_security_changes':False,'Full_Mode_B_verified':False};rows.append(r);print(r,flush=True)
 assert all(sha(Path(p))==h for p,h in pins.items());write(A/'notebook_execution.json',rows);write(A/'chapter7_batch2_review_guard.json',{'passed':True,'model_accounting_files_unchanged':len(pins),'new_fits':0,'new_covariance':0,'new_MC':0,'bootstrap':0})
def criteria():
 lines=(A/'authorized_request.txt').read_text(encoding='utf-8').splitlines();start=next(i for i,s in enumerate(lines) if s.startswith('01\t') and 'Batch 1 P17' in s);items=[]
 for line in lines[start:]:
  m=re.match(r'^(\d{2})\t(.+)$',line)
  if m and int(m[1])<=45:items.append((int(m[1]),m[2]))
  if len(items)==45:break
 assert [x[0] for x in items]==list(range(1,46))
 notes={6:'原count-share AME.738713pp與fraction1.651481pp，局部界.796138pp；目標／規格不同，不重擬。',7:'原131里11區集合原樣；與456環境不同，不無條件外推。',17:'pooled／annual及J/JU完整稀疏診斷；positiveN>=2q僅操作閘門，非推論充分條件。',18:'T5 95／WD2 38／TL10 190參數；區塊估計47次，不當47規格或4560獨立里。',20:'完整分類均通過；唯一預定三時段／六聯合fallback未啟用，沒有結果導向改分類。',23:'3個小型人工PPML驗證，原求解器不改；無新堆疊optimizer，等價性以可分離算式核對。',34:'R=exp(θI−θO)為點估計比較，未做正式差異檢定。',35:'條件count均值之比，非直接fraction期望；四分母保持。',39:'原北投／MR fraction反證保留；本次JF四非路口格定義或年度轉向，不宣稱完全穩健。',40:'正式推論仍Blocked；此項Pass指正確保留NA並限制解讀，不代表取得推論資格。',41:'四新增候選整合為四區塊，未核准Finding或最終海報。',42:'只保存X-only案例規則及有限7.7成本／校準提案；沒有執行案例或bootstrap。',44:'ModeA獨立來源／數值／保護與seal完成；FullModeB及跨機器未驗證。'}
 qualified={6,7,17,18,23,34,35,41,42,44}
 rows=[dict(number=n,criterion=c,status='Qualified pass' if n in qualified else 'Pass',evidence='chapter7_batch2_independent_verification.json; frozen protocol; saved results; notebook_execution.json; delivery_manifest.json',qualification=notes.get(n,'授權範圍技術與據實限制處理完成，非學生／教授／全組驗收、因果或可靠推論資格。')) for n,c in items];csv('chapter7_batch2_technical_acceptance_45.csv',rows)
 write(A/'chapter7_batch2_formal_inference_status.json',{'status':'Blocked / deferred to separately authorized7.7','new_formal_SE_CI_Wald_rawp_adjustedp':None,'numeric_qualified_blocks':47,'formal_qualified':0,'original11_Holm_family_preserved':True,'fixed_city_not_impossibility_theorem':'Requires supported target/process and appropriate qualification; no automatic impossibility or coverage claim','new_covariance':0,'new_MC':0,'bootstrap':0})
def seal():
 ver=read(A/'chapter7_batch2_independent_verification.json');assert ver['passed'];exe=read(A/'notebook_execution.json');assert len(exe)==4 and all(r['errors']==0 and sha(ROOT/r['path'])==r['SHA'] for r in exe);assert read(A/'chapter7_batch2_review_guard.json')['passed'];criteria()
 ck('P19','Independent source/numerical/derivative/historical protection passed; fourclean ModeA notebooks,18PNG,0error; manifest prepared',assertions_and_cells=ver['total_assertions_and_integer_cell_comparisons'],Full_Mode_B_verified=False)
 handoff={'status':'completed_pending_student_review','authorized_units':['7.4','7.5'],'technical_complete':True,'final_student_acceptance':False,'professor_team_acceptance':False,'official_progress':.83,'recommended_after_student_acceptance':.87,'automatic87_approved':False,'research_specifications':6,'independent_parameter_blocks':47,'new_real_optimizer_calls':47,'new_synthetic_calls':3,'repairs':0,'failures':0,'numeric_qualified_blocks':47,'old_refits':0,'new_MC':0,'new_covariance_search':0,'bootstrap':0,'full_categories':'T5/WD2/TL10, no reduction','RD':'Core; positive all mainT/time-location cells andJU/year','JF':'Important supplement; nonintersection measurement/year sensitivity retained','MR':'Supplementary functional/time description; oldfraction geographiccounterevidence preserved','old_bridge':'Count-derived.738713pp vsfraction1.651481pp; localbound.796138pp; estimand/specification difference, no forced agreement','formal_inference':'Blocked; SE/CI/Wald/p NA','poster_candidates_approved':False,'new_Findings':0,'formal_title_changed':False,'unit76_cases_selected':0,'unit77_executed':False,'unit78_executed':False,'Chapter8_9_executed':False,'Git_writes':0,'pending_decisions':['Accept7.4/7.5 results andalllimitations; whether to register87% after acceptance','Approve3–4 integratedposter blocks fromeightcandidates','Whether to end mainempirical model expansion','Separately authorize limited7.6 X-only caseplan and7.7 target/calibration/budget'],'Notebook_paths':NOTEBOOKS,'completion_report':'report/chapter7_batch2_completion_report.md','next_action':'STOP; wait for student review','stop':True};write(A/'chapter7_batch2_student_decision_handoff.json',handoff)
 ck('P20','Final saved delivery complete, pending student review; official83, proposed87 notapproved; STOP',status='completed_pending_student_review',real_optimizer_calls=47,synthetic_fits=3,repairs=0,failures=0,formal_inference_status='Blocked',stop=True)
 add='\n\n## 最終實際乾淨執行與獨立驗證\n\n'+pd.DataFrame(exe).to_markdown(index=False)+'\n\n'
 add+=f"獨立核對{ver['actual_assertions']:,}項斷言，另逐格比較原事件重建的{ver['daily_individually_compared_integer_cells']:,}個日×里計數格，合計{ver['total_assertions_and_integer_cell_comparisons']:,}項通過。保護{ver['protected_starting_files']:,}份起始檔及736筆Batch1歷史expected；PROJECT為唯一有紀錄例外，還原兩現行列及本輪追加後原bytes一致。47區塊score／H／CMR／AME／FD與所有組成參數梯度另以獨立式核對，沒有重叫生產求解器自證。\n\n"
 add+='四份Notebook皆乾淨ModeA，18PNG、0error；review前後所有模型、人工結果及嘗試ledger的SHA完全一致，新增擬合0。19項純政策拒絕情境與5項無擬合invalid-block拒絕案例；其中score以456獨立區塊正規化，不容許用4560稀釋誤差。\n\n資料producer初次有list括號語法錯誤，執行前即停止，修正後一次正式產出；數值模型未受影響。獨立Validator初次讀registry的`array`欄遇Pandas Series屬性同名衝突，改用明確key後通過；沒有因此重擬或改模型。Pandas round_trip／日期舊API的棄用提示保留，未升降套件。\n\nModeA為本機saved-output驗證，FullModeB／跨機器未完整驗證；原ZIP、資料權利與Windows kernel依賴保持。沒有新外部來源、原環境／ACL／安全變更。\n\n'
 add+=pd.read_csv(A/'chapter7_batch2_technical_acceptance_45.csv').to_markdown(index=False)+'\n\n45項為技術及限制處理矩陣；正式推論另為Blocked，學生／教授／全組驗收未自動核准。\n'
 for rel in REPORTS:
  p=ROOT/rel;s=p.read_text(encoding='utf-8').split('\n\n## 最終實際乾淨執行與獨立驗證')[0];p.write_text(s+add,encoding='utf-8')
 for folder,name in [(A,'chapter7_temporal_accident_burden_completion.md'),(J,'chapter7_joint_spatiotemporal_accident_burden_completion.md')]: (folder/name).write_bytes((ROOT/'report'/name).read_bytes())
 files=set()
 for folder in [A,J,D]:
  for p in folder.rglob('*'):
   if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ['.tmp','.lock']:files.add(p)
 for rel in ['PROJECT.md','data/code/chapter7_batch2_preparation.py',*[f'finding/chapter7_batch2_{x}.py' for x in ['control','models','analysis','delivery','notebooks','verify','finalize']],*NOTEBOOKS]:files.add(ROOT/rel)
 excluded={A/'delivery_manifest.json',A/'chapter7_batch2_post_seal_verification.json',A/'chapter7_temporal_accident_burden_completion.md',J/'chapter7_joint_spatiotemporal_accident_burden_completion.md'};files-=excluded;records={p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(files)}
 write(A/'delivery_manifest.json',{'unit':'Chapter7 Batch2 Units7.4–7.5','UTC':now(),'files':records,'excluded_to_avoid_cycles':['Manifest itself','post-seal verification','four narrative reports andtwo unit copies, separately pinned postseal'],'prior_Batch1_expected_manifest_SHA':'a74365bfa7a9bf0c9bbd72034d8c52cc407e3f348e2aa0bc6b92fa377825183a','official_progress':.83,'technical_student_acceptance':False,'stop':True});h=sha(A/'delivery_manifest.json')
 for rel in REPORTS:
  p=ROOT/rel;p.write_text(p.read_text(encoding='utf-8')+f'\n\n正式Manifest SHA-256：`{h}`；{len(records)}份逐檔bytes／SHA。Checkpoint P20，completed_pending_student_review；正式83%，STOP。\n',encoding='utf-8')
 for folder,name in [(A,'chapter7_temporal_accident_burden_completion.md'),(J,'chapter7_joint_spatiotemporal_accident_burden_completion.md')]: (folder/name).write_bytes((ROOT/'report'/name).read_bytes())
 for rel,r in records.items():assert (ROOT/rel).stat().st_size==r['bytes'] and sha(ROOT/rel)==r['sha256'],rel
 write(A/'chapter7_batch2_post_seal_verification.json',{'passed':True,'manifest_SHA':h,'sealed_files':len(records),'all_bytes_and_SHA_rechecked':True,'narrative_reports':{rel:sha(ROOT/rel) for rel in REPORTS},'UTC':now(),'stop':True});print('P20 STOP',len(records),h,flush=True)

if __name__=='__main__':
 if '--review' in sys.argv:review()
 if '--seal' in sys.argv:seal()
