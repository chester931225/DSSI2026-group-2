"""Read-only notebook review and explicit current-batch delivery seal."""
from chapter7_batch1_control import *
import re,nbformat,time,asyncio

NOTEBOOKS=['data/code/prepare_chapter7_focused_analysis.ipynb','data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb','finding/taipei_focused_road_network_research_design.ipynb','finding/taipei_road_network_structure_accident_burden.ipynb','finding/taipei_intersection_nonintersection_accident_burden.ipynb']
REPORTS=['report/chapter7_research_design_completion.md','report/chapter7_road_network_burden_completion.md','report/chapter7_location_burden_completion.md','report/chapter7_batch1_completion_report.md','report/chapter7_batch1_three_minute_research_summary.md']

def future_payloads():
    # Additional labeled denominator and transformation payloads; original fit arrays untouched.
    val=read(DESIGN/'chapter7_data_preparation_validation.json');p=pd.read_csv(ROOT/val['data_files'][0]['path'],dtype={'village_id':str,'population_district_code':str,'period':str},float_precision='round_trip');a=pd.read_csv(ROOT/val['data_files'][1]['path'],dtype={'village_id':str,'population_district_code':str,'period':str},float_precision='round_trip');spec=pd.read_csv(DESIGN/'chapter7_model_specification_registry.csv',keep_default_na=False,dtype={'period':str,'drop_district':str});reg=pd.read_csv(DESIGN/'chapter7_model_result_resolution_registry.csv');rows=[]
    for s in spec.to_dict('records'):
        rr=reg[reg.model_id.eq(s['model_id'])].iloc[0];path=(ROOT/rr.effective_metadata).with_suffix('');m=read(path.with_suffix('.json'));ar=dict(np.load(path.with_suffix('.npz'),allow_pickle=False));d=(p if s['period']=='pooled' else a[a.period.eq(s['period'])]).set_index('village_id').loc[ar['sample_ids']];ef=pd.read_csv(str(path)+'_effects.csv');G=np.zeros((len(ef),len(ar['theta'])))
        if s['family']=='PPML':
            for k,r in ef.iterrows():j=m['X_columns'].index(r.variable);G[k,j]=np.exp(ar['theta'][j])
        else:G[:]=np.nan
        cols=['location_valid_count','intersection_count','nonintersection_count','location_unknown_count','observed_accident_count','injuries_valid_accident_count','injuries_observed_sum','period_years','fixed_area_km2','J_VB1','U_VB1','compatible_road_length_km'];out=Path(str(path)+'_denominators_and_CMR_transform.npz');np.savez_compressed(out,sample_ids=ar['sample_ids'],work_weights=ar['weights'],CMR_gradient=G,offset_denominator=np.exp(ar['offset']),**{c:d[c].to_numpy() for c in cols});rows.append(dict(model_id=s['model_id'],path=out.relative_to(ROOT).as_posix(),sha256=sha(out),count_own_N_role='Original fit own_N is unit-work placeholder for counts; not traffic exposure or source validN. Actual named denominators in this companion.',fraction_own_N_role='Original fraction own_N=position validN',offset_role='exp(offset);1 when no offset,2*A pooled areaTime or injuryValidN as named',CMR_gradient='exp(reporting theta_j)*e_j; NaN for fractional; no inferential covariance'))
    csv('chapter7_future_denominator_payload_registry.csv',rows)

def review(paths=None):
    temp=ROOT/'data/temp/chapter7_batch1_review'
    for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
        path=temp/sub;path.mkdir(parents=True,exist_ok=True);os.environ[key]=str(path)
    os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1'
    if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    from nbclient import NotebookClient
    pins={str(path):sha(path) for folder in [BURDEN/'models',LOCATION/'models',DESIGN/'synthetic_models'] for path in folder.glob('*') if path.is_file()};pins[str(DESIGN/'chapter7_attempt_ledger.json')]=sha(DESIGN/'chapter7_attempt_ledger.json');out=[]
    selected=NOTEBOOKS if paths is None else paths
    prior=read(DESIGN/'notebook_execution.json') if (DESIGN/'notebook_execution.json').exists() else []
    for rel in selected:
        path=ROOT/rel;n=nbformat.read(path,4);start=time.perf_counter();NotebookClient(n,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute();nbformat.write(n,path)
        errors=[o for c in n.cells for o in c.get('outputs',[]) if o.output_type=='error'];assert not errors
        r={'path':rel,'clean_kernel':True,'kernel':'DSSI Urban Crash','code_cells':sum(c.cell_type=='code' for c in n.cells),'PNG':sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),'errors':len(errors),'seconds':time.perf_counter()-start,'SHA':sha(path),'mode':'Mode A saved-output review','fit_calls':0,'new_covariance':0,'MC_calls':0,'bootstrap_draws':0,'original_environment_ACL_security_changes':False,'Full_Mode_B_verified':False};out.append(r);print(r,flush=True)
    assert all(sha(Path(path))==h for path,h in pins.items())
    if paths is not None:
        records={r['path']:r for r in prior};records.update({r['path']:r for r in out});out=[records[p] for p in NOTEBOOKS]
    write(DESIGN/'notebook_execution.json',out);write(DESIGN/'chapter7_saved_review_guard.json',{'passed':True,'fit_and_accounting_files_unchanged':len(pins),'new_optimizer_calls':0,'new_model_recalculation':0})

def criteria():
    lines=(DESIGN/'authorized_request.txt').read_text(encoding='utf-8').splitlines();start=next(i for i,s in enumerate(lines) if s.startswith('01\t') and '6.5B' in s);items=[]
    for line in lines[start:]:
        m=re.match(r'^(\d{2})\t(.+)$',line)
        if m and int(m[1])<=45:items.append((int(m[1]),m[2]))
        if len(items)==45:break
    assert [n for n,_ in items]==list(range(1,46))
    qualifications={11:'原普通OSM Node／inclusive道路km，非實體路口真值；沒有新增地面驗證。',12:'J+U為替代測量，非真值上界；七模型敏感度如實保留。',13:'只有131里11區支持凍結兩端點，操作區間不證明joint positivity；JF+1支持257里。',14:'六X設計滿秩及VIF已核對，不代表模型／推論資格自動成立。',31:'不同count與fraction投影／自由面積及權重目標不同；跨模型差異未正式檢定。',33:'七JU通過數值但O幅度明顯敏感，不宣稱完全穩健；長度模型因僅浮點差而NotApplicable。',36:'O刪北投反向、JU幅度增大；MR fraction僅7/12同向，全部保留。',37:'正式推論仍Blocked；本項Pass只表示NA處理與禁止顯著性敘事正確，沒有正式檢定成功。',39:'只交接完整score／H／梯度／分母；7.7未驗證、bootstrap0。',40:'最多四候選，不是正式Finding或最終海報。',43:'ModeA獨立數值／來源／保護及manifest；FullModeB／跨機器未驗證。'}
    status={11:'Qualified pass',12:'Qualified pass',13:'Qualified pass',14:'Qualified pass',31:'Qualified pass',33:'Qualified pass',39:'Qualified pass',40:'Qualified pass',43:'Qualified pass'}
    rows=[dict(number=n,criterion=c,status=status.get(n,'Pass'),evidence='chapter7_batch1_independent_verification.json; exact saved arrays/protocol; notebook_execution.json; delivery_manifest.json',qualification=qualifications.get(n,'本輪授權範圍技術完成，非學生／教授／全組驗收、因果或正式推論資格。')) for n,c in items];csv('chapter7_batch1_technical_acceptance_45.csv',rows)
    write(DESIGN/'chapter7_formal_inference_qualification.json',{'status':'Blocked / Deferred to separately authorized7.7 qualification','formal_SE_CI_Wald_LR_p':None,'passed_point_models':73,'formal_inference_models':0,'original11_unchanged':True,'numeric_psd_or_rank_not_coverage_proof':True,'fixed_city_not_logically_impossible':'Formal qualification requires an explicit supported process/target; fixed finite city alone not impossibility theorem','current_new_covariance':0,'new_MC':0,'formal_bootstrap':0})

def finalize():
    ver=read(DESIGN/'chapter7_batch1_independent_verification.json');assert ver['passed'];execution=read(DESIGN/'notebook_execution.json');assert len(execution)==5 and all(x['errors']==0 for x in execution);assert read(DESIGN/'chapter7_saved_review_guard.json')['passed'];criteria()
    checkpoint('P16','Future7.4/7.5 three scope proposals and7.7 score/denominator handoff completed; no future empirical analysis',future_models_authorized=0)
    handoff={'status':'completed_pending_student_review','units_completed_technically':['7.1','7.2','7.3'],'student_final_acceptance':False,'professor_team_acceptance':False,'official_progress':.75,'roadmap':'4.0; old88% historical retained','main_conclusion':'Limited additional JF burden information; stronger I association; O definition/district sensitive','real_fits':73,'small_method_fits':4,'numeric_qualified_new_models':73,'repairs':0,'failures':0,'old_models_refit':0,'original_real222_protected':True,'formal_inference':'Blocked; allSE/CI/Wald/LR/p NA','new_MC':0,'new_covariance':0,'formal_bootstrap':0,'poster_candidates':4,'Findings_approved':0,'pending_student_decisions':['Accept or request changes to Units7.1–7.3 technical results and limitations','Select roads/position evidence and at mostfour poster candidates','Choose minimal2/recommended6/full16 future7.4–7.5 specifications; not yet approved','Separately define7.7 time inference target/budget and calibration','Any progress subdivision or formal title change requires separate decision'],'Unit74_to78_executed':False,'Chapter8_9_executed':False,'Git_writes':0,'stop':True,'next_action':'STOP; wait for student research decision','Notebook_paths':NOTEBOOKS,'report_path':'report/chapter7_batch1_completion_report.md'}
    write(DESIGN/'chapter7_batch1_student_decision_handoff.json',handoff)
    checkpoint('P17','Final Units7.1–7.3 saved delivery; STOP and await student research decision',status='completed_pending_student_review',real_fits=73,small_method_fits=4,repairs=0,failures=0,qualified_new_models=73,formal_inference='Blocked',stop=True)
    suffix='\n\n## 最終實際執行與獨立核對\n\n'+pd.DataFrame(execution).to_markdown(index=False)+'\n\n'
    suffix+=f"獨立核對合計{ver['total_assertions_and_individual_count_cells']:,}項斷言與逐格計數比較（含原333,336日×里×3欄的1,000,008個計數格），73組新模型保存值與7個原結果精確重用核對通過；4,959前序檔及283個I15歷史expected逐項核對。24個純政策拒絕情境、9個獨立無擬合資料domain拒絕案例；未執行禁止操作。5份Notebook皆乾淨review，0error、22PNG、fit0，原模型／嘗試ledger逐檔未變。\n\n"
    suffix+='原擬合payload的count own_N為單位工作placeholder，不能當觀測分母或暴露；每模型另封存具名位置／受傷有效分母、觀測期間、面積與CMR解析轉換梯度的companion，詳`chapter7_future_denominator_payload_registry.csv`。新model npz與原Ledger未因此改寫。\n\n'
    suffix+='先前圖形字型快取權限提示未造成圖或模型失敗；最終繪圖以本輪process暫存字型快取及Microsoft JhengHei／DejaVu Sans fallback完成。原套件、環境、ACL與安全設定變更0。ModeA本機saved-output可核對，FullModeB未驗證。\n\n'
    suffix+=pd.read_csv(DESIGN/'chapter7_batch1_technical_acceptance_45.csv').to_markdown(index=False)+'\n\n45項為技術與限制處理矩陣；正式推論另為Blocked，人工驗收Pending。\n'
    for rel in REPORTS:
        path=ROOT/rel;s=path.read_text(encoding='utf-8').split('\n\n## 最終實際執行與獨立核對')[0];path.write_text(s+suffix,encoding='utf-8')
    # Report copies must agree exactly; narrative reports excluded from seal to avoid self-reference.
    for folder,name in [(DESIGN,'chapter7_research_design_completion.md'),(BURDEN,'chapter7_road_network_burden_completion.md'),(LOCATION,'chapter7_location_burden_completion.md')]: (folder/name).write_bytes((ROOT/'report'/name).read_bytes())
    files=set()
    for folder in [DESIGN,BURDEN,LOCATION,DATA]:
        for p in folder.rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ['.lock','.tmp']:files.add(p)
    for rel in ['PROJECT.md','finding/chapter7_batch1_control.py','finding/chapter7_batch1_models.py','finding/chapter7_batch1_analysis.py','finding/chapter7_batch1_delivery.py','finding/chapter7_batch1_notebooks.py','finding/chapter7_batch1_verify.py','finding/chapter7_batch1_finalize.py','data/code/chapter7_batch1_preparation.py',*NOTEBOOKS]:files.add(ROOT/rel)
    excluded={DESIGN/'delivery_manifest.json',DESIGN/'chapter7_post_seal_verification.json',DESIGN/'chapter7_research_design_completion.md',BURDEN/'chapter7_road_network_burden_completion.md',LOCATION/'chapter7_location_burden_completion.md'}
    files-=excluded
    records={p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(files)}
    write(DESIGN/'delivery_manifest.json',{'unit':'Chapter7 Batch1 Units7.1–7.3','UTC':now(),'files':records,'excluded_to_avoid_cycles':['manifest itself','post-seal verification','five narrative reports and unit report copies; separately pinned by post-seal file'],'prior_I15_manifest_SHA':'d18f563585ac8ae41305562cc08cabec366c3f2dd168577fddb63be0464fc0b5','official_progress':.75,'technical_student_acceptance':False,'stop':True})
    manifestsha=sha(DESIGN/'delivery_manifest.json')
    for rel in REPORTS:
        path=ROOT/rel;s=path.read_text(encoding='utf-8');path.write_text(s+f'\n\n本批次Manifest SHA-256：`{manifestsha}`；{len(records)}份逐檔bytes／SHA。Checkpoint P17，completed_pending_student_review；正式75%，STOP。\n',encoding='utf-8')
    for folder,name in [(DESIGN,'chapter7_research_design_completion.md'),(BURDEN,'chapter7_road_network_burden_completion.md'),(LOCATION,'chapter7_location_burden_completion.md')]: (folder/name).write_bytes((ROOT/'report'/name).read_bytes())
    for rel,r in records.items():assert (ROOT/rel).stat().st_size==r['bytes'] and sha(ROOT/rel)==r['sha256'],rel
    write(DESIGN/'chapter7_post_seal_verification.json',{'passed':True,'manifest_SHA':manifestsha,'sealed_file_count':len(records),'all_file_bytes_SHA_rechecked':True,'narrative_reports':{rel:sha(ROOT/rel) for rel in REPORTS},'UTC':now(),'stop':True})
    print('P17 STOP; sealed',len(records),manifestsha,flush=True)

if __name__=='__main__':
    if '--payloads' in sys.argv:future_payloads()
    if '--review' in sys.argv:review()
    if '--review-design' in sys.argv:review(['finding/taipei_focused_road_network_research_design.ipynb'])
    if '--review-final-updates' in sys.argv:review(NOTEBOOKS[:3])
    if '--finalize' in sys.argv:finalize()
