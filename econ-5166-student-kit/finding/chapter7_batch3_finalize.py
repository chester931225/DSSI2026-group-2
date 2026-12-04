"""Four clean saved-output notebook reviews; honest50-matrix and final immutable seal."""
from chapter7_batch3_control import *
import sys,os,time,asyncio,re,nbformat
NOTEBOOKS=['data/code/prepare_chapter7_case_temporal_inference_datasets.ipynb','data/processed/chapter7_case_temporal_inference/chapter7_case_temporal_inference_documentation.ipynb','finding/taipei_road_network_geographic_case_studies.ipynb','finding/taipei_final_temporal_inference_qualification.ipynb']
REPORTS=['report/chapter7_batch3_completion_report.md','report/chapter7_batch3_three_minute_research_summary.md','report/chapter7_geographic_case_studies_completion.md','report/chapter7_final_temporal_inference_completion.md']
def asset_copy(folder,name):
 source=ROOT/'report'/name;text=source.read_text(encoding='utf-8')
 def replace(m):
  link=m[1]
  if link.startswith(('http:','https:','#','mailto:')):return m[0]
  target=(source.parent/link).resolve();return ']('+os.path.relpath(target,folder).replace('\\','/')+')'
 text=re.sub(r'\]\(([^)]+)\)',replace,text);(folder/name).write_text(text,encoding='utf-8')
def review():
 tmp=ROOT/'data/temp/chapter7_batch3_review'
 for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
  p=tmp/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
 os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1'
 if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
 from nbclient import NotebookClient
 pins={str(p):sha(p) for folder in [I/'artificial_fits',I/'MC_replicates'] for p in folder.iterdir() if p.is_file()};rows=[]
 selected=[]
 if '--case' in sys.argv:selected.append(NOTEBOOKS[2])
 if '--temporal' in sys.argv:selected.append(NOTEBOOKS[3])
 previous=read(I/'notebook_execution.json') if selected else []
 for rel in NOTEBOOKS:
  if selected and rel not in selected:
   row=next(r for r in previous if r['path']==rel);assert sha(ROOT/rel)==row['SHA'];rows.append(row);continue
  path=ROOT/rel;n=nbformat.read(path,4);start=time.perf_counter();NotebookClient(n,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute();nbformat.write(n,path);errors=[o for c in n.cells for o in c.get('outputs',[]) if o.output_type=='error'];assert not errors
  r={'path':rel,'clean_kernel':True,'kernel':'DSSI Urban Crash','code_cells':sum(c.cell_type=='code' for c in n.cells),'PNG':sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),'errors':len(errors),'seconds':time.perf_counter()-start,'SHA':sha(path),'mode':'Mode A saved-output review','optimizer_calls':0,'MC_calls':0,'formal_draws':0,'new_covariance_search':0,'Full_Mode_B_verified':False};rows.append(r);print(r,flush=True)
 assert all(sha(Path(p))==h for p,h in pins.items());save('notebook_execution.json',rows);save('chapter7_batch3_review_guard.json',{'passed':True,'artificial_fit_and_replication_files_unchanged':len(pins),'new_optimizer_calls':0,'new_MC':0,'new_formal_draws':0})
def criteria():
 lines=(I/'authorized_request.txt').read_text(encoding='utf-8').splitlines();start=next(i for i,s in enumerate(lines) if s.startswith('01\t') and 'Batch 2 P20' in s);items=[]
 for line in lines[start:]:
  m=re.match(r'^(\d{2})\t(.+)$',line)
  if m and int(m[1])<=50:items.append((int(m[1]),m[2]))
  if len(items)==50:break
 assert [a for a,b in items]==list(range(1,51));notes={18:'TargetB固定地理、X、場所條件及日曆時間過程，非空間超母體',19:'作者全文sections2–3已讀；stationary smooth-vector定理不是本calendar/PPML設計的直接完整證明',27:'固定calendar10，score-mean span與弱相依為明示條件；數值投影核對，實質適用未完全確立',30:'人工相容擾動方程one-step誤差門檻通過；不宣稱完整count bootstrap或高階修正',31:'6小型fit，另120人工非線性參照root計入1920MC，不是真實refit',32:'共用log-linear三類期望、正規化lognormal衝擊，三Null真值0；未聲稱partial-null/power完整校準',37:'TypeI及失敗分母核對正確，但多情境TypeI／Wilson未取得方法資格',38:'Coverage與MCSE/Wilson核對正確，不代表coverage門檻通過；150次有明顯不確定性',39:'四層資格逐項據實保存；整體Orange，無正式推論通過',40:'正確遵循閘門、正式Bootstrap未執行，不將未執行方法當Pass',41:'正式共同draw0，未執行；499只是授權上限',42:'TC03共同擾動與I/Ocovariance數值核對，正式推論資格仍受阻',44:'三TC及原11正式NA保持；placeholder1不是實測p',47:'四區塊僅候選，Unit7.8／Chapter8只是未執行handoff',49:'獨立方法斷言與整數格核對分計；FullModeB／跨機器未驗證'}
 qualified={18,19,27,30,31,32,37,38,39,42,47,49};rows=[]
 for number,name in items:
  status='Not Applicable' if number==41 else 'Qualified pass' if number in qualified or number==40 else 'Pass'
  rows.append(dict(number=number,criterion=name,status=status,evidence='Independent verification; exact source pins; frozen protocol; per-fit ledger; MC metrics; notebook_execution; manifest',qualification=notes.get(number,'授權範圍技術／資料或限制處理完成，不等於人工、教授／全組驗收或因果／正式推論資格。')))
 csv('chapter7_batch3_technical_acceptance_50.csv',rows)
def seal():
 v=read(I/'chapter7_batch3_independent_verification.json');assert v['passed'];exe=read(I/'notebook_execution.json');assert len(exe)==4 and all(r['errors']==0 and sha(ROOT/r['path'])==r['SHA'] for r in exe);assert read(I/'chapter7_batch3_review_guard.json')['passed'];criteria();ck('P20','Independent observed/selection/score/MC/protection checks passed; four cleanModeA notebooks verified',independent_assertions=v['independent_assertions'],formal_inference='Blocked',Full_Mode_B_verified=False)
 handoff={'status':'completed_pending_student_review','actual_units':['7.6','7.7'],'case_pairs':2,'case_villages':4,'official_progress':.87,'proposed_after_student_acceptance':.895,'automatic_895_approval':False,'final_student_acceptance':False,'professor_team_acceptance':False,'method_final_classification':'Orange','small_artificial_optimizer_calls':6,'MC_optimizer_calls':1920,'MC_perturbed_equation_optimizer_calls_included':120,'MC_shared_inner_draws':299400,'real_substantive_optimizer_calls':0,'real_formal_common_draws':0,'historical_effective_models':294,'historical_real_fits':342,'historical_MC_fits':14000,'original_family_size':11,'new_temporal_family_size':3,'formal_comparisons_qualified':0,'all_method_search_ends':True,'new_Findings':0,'title_changed':False,'poster_final_approved':False,'unit78_executed':False,'Chapter8_executed':False,'Chapter9_executed':False,'Git_writes':0,'ModeA_clean':True,'Full_Mode_B_verified':False,'pending_decisions':['AcceptUnit7.6 two illustrative geographic pairs and limitations','AcceptUnit7.7 Orange final qualification and descriptive research position','Approve registering89.5% after acceptance','Separately authorizeUnit7.8','Select four poster blocks, no final Finding auto-approval'],'next':'STOP'};save('chapter7_batch3_student_decision_handoff.json',handoff);ck('P21','Final Student Decision Handoff; technical delivery saved, official87, student89.5 decision pending; STOP',status='completed_pending_student_review',stop=True)
 add='\n\n## 最終實際驗證與技術交付\n\n'+pd.DataFrame(exe).to_markdown(index=False)+'\n\n'
 add+=f"獨立方法／選樣／來源／保護斷言共{v['independent_assertions']:,}項通過；大型整數格比較另計：{v['integer_cell_comparisons_separate']}。這些格數是資料恆等核對，不是相同數量的統計理論證據。保護起始{v['protected_starting_files']:,}份檔案；PROJECT僅首組現行兩列及本輪追加，反向還原原bytes一致。Review前後人工模型及MC逐次結果SHA不變；無任何review optimizer／MC／正式draw。\n\n"
 add+='G1–G4正式推論未共同合格：三項比較DIAGNOSTIC_ONLY、整體Orange。50項是技術／數值與誠實限制處理，不把未執行正式Bootstrap當成功；學生／教授／全組驗收未自動核准。\n\n'+pd.read_csv(I/'chapter7_batch3_technical_acceptance_50.csv').to_markdown(index=False)+'\n'
 for rel in [REPORTS[0],REPORTS[2],REPORTS[3]]:
  p=ROOT/rel;s=p.read_text(encoding='utf-8').split('\n\n## 最終實際驗證與技術交付')[0];p.write_text(s+add,encoding='utf-8')
 for folder,name in [(C,'chapter7_geographic_case_studies_completion.md'),(I,'chapter7_final_temporal_inference_completion.md')]:asset_copy(folder,name)
 files=set()
 for folder in [C,I,D]:
  for p in folder.rglob('*'):
   if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ['.tmp','.lock']:files.add(p)
 for rel in ['PROJECT.md','data/code/chapter7_batch3_cases.py',*[f'finding/chapter7_batch3_{x}.py' for x in ['control','temporal','simulation','case_figures','evidence','qualification','delivery','parameter_review','verify','finalize']],*NOTEBOOKS]:files.add(ROOT/rel)
 excluded={I/'delivery_manifest.json',I/'chapter7_batch3_post_seal_verification.json',C/'chapter7_geographic_case_studies_completion.md',I/'chapter7_final_temporal_inference_completion.md'};files-=excluded;records={p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(files)}
 save('delivery_manifest.json',{'unit':'Chapter7 Batch3 Units7.6–7.7','UTC':now(),'files':records,'excluded_to_avoid_cycles':['Manifest itself','postseal results','four narrative reports andtwo asset copies; narrative reports separately pinned postseal'],'predecessor_manifest_SHA':'72754149f653e8a886120d7ca6ee00fe61ff79739da144f9fa250f08a24833d9','formal_progress':.87,'final_student_acceptance':False,'stop':True});h=sha(I/'delivery_manifest.json')
 for rel in REPORTS:
  p=ROOT/rel;p.write_text(p.read_text(encoding='utf-8')+f'\n\n本批次Manifest SHA-256：`{h}`；{len(records)}份逐檔bytes／SHA；Checkpoint=P21，completed_pending_student_review；正式87%，STOP。\n',encoding='utf-8')
 for folder,name in [(C,'chapter7_geographic_case_studies_completion.md'),(I,'chapter7_final_temporal_inference_completion.md')]:asset_copy(folder,name)
 for rel,r in records.items():assert (ROOT/rel).stat().st_size==r['bytes'] and sha(ROOT/rel)==r['sha256'],rel
 save('chapter7_batch3_post_seal_verification.json',{'passed':True,'manifest_SHA':h,'sealed_files':len(records),'all_bytes_SHA_rechecked':True,'narrative_reports':{rel:sha(ROOT/rel) for rel in REPORTS},'UTC':now(),'stop':True});print('P21 STOP',len(records),h,flush=True)
if __name__=='__main__':
 if '--review' in sys.argv:review()
 if '--seal' in sys.argv:seal()
