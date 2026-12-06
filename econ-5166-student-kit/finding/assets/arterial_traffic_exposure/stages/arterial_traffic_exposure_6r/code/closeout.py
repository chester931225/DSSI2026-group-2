"""RCP24/25 layered seal, six-stage proposal and final delivery. No archive/Git writes."""
from common6R import *
import importlib.util,subprocess

ROOTS=[O4,O5,O6,D4,D5,D6]
POST=['proposed_git_archive_allowlist.csv','proposed_publication_review.csv','proposed_archive_source_mapping.csv',
 'proposed_public_derivative_registry.csv','publication_hold_registry.csv','reproduction_dependency_registry.csv',
 'publication_closeout_addendum.csv','publication_proposal_snapshot.json','git_manual_execution_guide.md',
 'ATER_6R_Completion_Report.md','FINAL_DELIVERY_STATUS.md','evidence/final_closeout_verification.json','evidence/RCP25.json','output_manifest.json']
def members(root):return [p for p in sorted(root.rglob('*')) if p.is_file() and 'runtime' not in p.relative_to(root).parts and '__pycache__' not in p.parts]
def core():
 assert read(D6/'independent_verification.json')['status']=='PASS'
 save(D6/'research_core_manifest.json',dict(stage='ATER-6R RCP24 core',created=now(),status='PASS',self_excluded=True,
  files=[dict(relative_path=p.relative_to(D6).as_posix(),sha256=sha(p),bytes=p.stat().st_size) for p in members(D6)],
  post_core_scope='RCP24 record, final16-table Completion, six-stage proposal and RCP25 outer seal only; no core overwrite'))
 rcp(D6,24,[D6/'independent_verification.json',D6/'research_core_manifest.json'],'RCP25 proposal and finalCompletion only')

def proposal():
 # Reuse only pure prior publication-review helpers; do not call an old producer.
 path=O6/'code/publication_closeout.py'
 spec=importlib.util.spec_from_file_location('prior_archival_review_helpers',path);module=importlib.util.module_from_spec(spec)
 sys.path.insert(0,str(O6/'code'));spec.loader.exec_module(module)
 review=[]
 for root in ROOTS:
  for p in sorted(root.rglob('*')):
   if not p.is_file():continue
   rel=p.relative_to(root).as_posix()
   if root==D6 and rel in POST:continue
   runtime='runtime' in p.relative_to(root).parts or '__pycache__' in p.parts
   columns=[]
   if p.suffix=='.csv' and not runtime:
    with p.open(encoding='utf-8-sig',newline='') as f:columns=next(csv.reader(f),[])
   flags=[] if runtime else module.issues(p)
   cls,reason=module.decide(root,p,flags,columns)
   if any(x in rel for x in ['checkpoint_notebook_execution_history/','figure_mapping_before_','protection_baseline','research_core_manifest','processing_attempt_log_old']):cls,reason='HOLD','Historical snapshot / protected identities; retain controlled original history, not delete'
   if any('wkt' in c.lower() for c in columns) or {'x_m','y_m'}<=set(columns):cls,reason='HOLD','Unreviewed precise saved GIS/Node evidence'
   if rel=='scope_geometry_definition_registry.csv':cls,reason='HOLD','Detailed edge/site definition source evidence; aggregate areas and exact mapping retained separately'
   if cls=='EXACT_COPY' and (rel.startswith('code/') or rel.endswith('README.md')):subtype='CODE_OR_REPRODUCTION'
   else:subtype='AGGREGATE_OR_PROTOCOL_VERIFICATION'
   target=(Path('finding/assets/arterial_traffic_exposure/stages')/root.name/rel).as_posix() if cls in ['EXACT_COPY','PUBLIC_DERIVATIVE'] else ''
   review.append(dict(stage=root.name,source_path=p.relative_to(K).as_posix(),relative_path=rel,bytes=p.stat().st_size,
    original_research_sha256='' if runtime else sha(p),classification=cls,role=subtype,proposed_target_path=target,reason=reason,
    heuristic_flags=json.dumps(flags),columns=json.dumps(columns,ensure_ascii=False),
    publication_status='PENDING_STUDENT_PRIVACY_RIGHTS_REVIEW' if target else 'LOCAL_ONLY',
    small_cell_review='All accident aggregates/plots/notebook outputs require contextual re-identification and source-rights review',
    local_archive_sha256='',expected_git_blob_oid='',expected_blob_payload_sha256='',actual_copy_created=False,Git_write=False))
 frame=pd.DataFrame(review);allow=frame.loc[frame.classification.isin(['EXACT_COPY','PUBLIC_DERIVATIVE'])]
 table(D6/'proposed_publication_review.csv',frame);table(D6/'proposed_git_archive_allowlist.csv',allow)
 table(D6/'publication_hold_registry.csv',frame.loc[frame.classification.eq('HOLD')])
 table(D6/'proposed_archive_source_mapping.csv',allow[['stage','source_path','proposed_target_path','original_research_sha256','bytes','classification']])
 # Existing projected originals carry exact source / output SHA and ordered rules.
 original_deriv=load(O6/'proposed_public_derivative_registry.csv')
 table(D6/'proposed_public_derivative_registry.csv',original_deriv)
 dependencies=[]
 for root in ROOTS:
  for r in read(root/'source_input_pins.json')['files']:
   dependencies.append(dict(consumer=root.name,path=r['path'],sha256=r['sha256'],role=r.get('role'),columns=json.dumps(r.get('columns'),ensure_ascii=False),
    local_backup='Exact original bytes, controlled independent backup with SHA; OneDrive sync is not independent backup',
    replay='Restore original project-relative sibling roots and original environment; do not replace pinned originals with public projections'))
 table(D6/'reproduction_dependency_registry.csv',dependencies)
 table(D6/'publication_closeout_addendum.csv',[dict(path=n,classification='GENERATED_SUPPORT',sha256='',status='Added after proposal snapshot; actual identity in final outer manifest, not invented self hash') for n in POST])
 stats=dict(created=now(),scope='Six new research packages only; before final support / self-seals',rows=len(frame),
  candidate_files=len(allow),candidate_bytes=int(allow.bytes.sum()),HOLD=int(frame.classification.eq('HOLD').sum()),
  excluded=int(frame.classification.eq('EXCLUDE_WITH_REASON').sum()),
  stage_summary=frame.groupby(['stage','classification']).agg(files=('bytes','size'),bytes=('bytes','sum')).reset_index().to_dict('records'),
  prior201_candidates_and35_HOLD='Historical original6 proposal preserved; this is new six-stage snapshot',
  formal_copies_created=0,publication_permission=False,Git_blob_or_subset_calculated=False,progress=87,P21='STOP')
 save(D6/'publication_proposal_snapshot.json',stats)
 write(D6/'git_manual_execution_guide.md','''# 學生後續封存與手動Git指南 — 六階段提案

本輪沒有正式增量副本、subset、預期Git blob或提交；不直接Stage整個data/temp。

1. 先驗收原4/5/6、修訂4R/5R/6R的問題、分母、來源、反向及未解證據。新接近性及SCI不解除道路、方向、Datum或暴露限制。
2. 逐檔審查本提案、Notebook輸出與小計數再識別／來源權利。HOLD原事件、事件鍵、精確時地、逐道路候選、逐事件／逐觀測連結、原GIS/Node/Way、照片、工作簿、來源捕捉及runtime。私人repo不免審。
3. 接受後另授權精簡正式增量封存，選擇性複製不搬移／刪除原件，不改舊seal或程式。保留原6的8339補正與全部歷史、修訂三階段seal及Notebook前後checkpoint身分映射。提案前快照加closeout不是自指最終白名單。
4. 未來正式副本另驗original_research_sha256、local_archive_sha256、expected_git_blob_oid、expected_blob_payload_sha256，建立新subset，不把原full seal當subset，也不把預期blob當已提交。
5. 學生於main檢查HEAD與組員合法變更，僅Stage未來實際封存白名單，檢查diff及blob後自行Commit、Push origin/main並核對實際分支。AI不Stage/Commit/Push/Pull/Fetch或改分支，不force/reset/stash清別人工作。cached ref不是即時Push證據。
6. 原始資料另建受控獨立備份並核SHA，OneDrive同步不保證獨立復原。重播需原相對兄弟來源、環境及完整HOLD，單clone公開子集不保證重播，不自動重跑舊producer。

等待最終研究驗收及另行封存授權。正式87%，P21 STOP；原Yellow/B/Orange不改。
''')
 return stats

def tab(root,name,cols=None):
 x=load(root/name)
 if cols is not None:x=x[cols]
 return x.to_markdown(index=False,floatfmt='.6g')

def complete(stats):
 counts=[]
 for root in ROOTS:
  f=members(root);counts.append(dict(stage=root.name,nonruntime_snapshot_files=len(f),snapshot_bytes=sum(p.stat().st_size for p in f),
   technical_status=read(root/'independent_verification.json')['status'],
   seal='research_core_manifest then outer seal atRCP25' if root==D6 else 'output_manifest.json'))
 b=load(D5/'case_B_observation_specific_traffic_accident_background.csv');b=b.loc[b.regime.eq('OBS_YEAR_CLOCK_FIRST_PARTY')]
 qa=load(D6/'final_research_question_answers.csv');clar=load(D6/'final_research_question_answer_clarification.csv')
 qa.loc[qa.question_number.eq(2),'answer']=clar.answer.iloc[0]
 report=f'''# ATER-6R — Completion of ATER-4R／5R／6R

更新：{now()}。三修訂階段獨立技術驗證PASS，原4／5／6及原正式集合保持；RCP24 core已seal，RCP25最終提案與本報告由outer seal封存。**待ChatGPT及學生最終研究驗收；沒有正式副本或Git寫入。** 本輪是已知結果後的最後有限探索修訂，不是盲選或確認性驗證。

新增資訊是接近性、逐觀測範圍及同子群SCI，不提高原Datum／精度、方向或可靠道路歸屬資格。PRIMARY_DISTANCE_UNRESOLVED。宏觀仍核心，士林四里與新七里不合成11里交通樣本。

## Table 1 — 原研究、Git及六階段保護

| 項目 | 實際狀態 |
|---|---|
| Branch／HEAD | main／0af02e5c164d46e58818705a32e98cdcd7134dda |
| 支持提交 | 學生原448新增＋3導航＝451；既有實際blob／SHA記錄保留並核來源 |
| 工作區 | tracked/staged diff空，衝突0，無Git寫入 |
| 遠端 | 本輪未即時查詢；先前ls-remote僅歷史證據，不冒稱本輪Push |
| 正式封存 | 原1084檔／246,072,546bytes未改 |
| 原seal | 原4／5／6全成員、各full seal與2148舊保護身分保持；4R基準另納原三包 |
| 三新階段 | 4R先驗證seal→5R驗證seal→6R核心與最後outer；不改原expected |

## Table 2 — 完整道路候選及歧義

{tab(D6,'ambiguity_composition_summary.csv')}

原8336加原6補3筆為8339，原2781分類不改。多道路家族568/643/656、平行104/364/464、grade69/124/170原因非互斥，不直接加總事故；同名與無名Way都不等於已驗物理道路，無名不排除，L/U只候選集合資格。

## Table 3 — 七里原唯一候選與接近性

{tab(D6,'final_seven_proximity_count_share.csv',['village_name','geometry_scope','radius_m','N','original_unique_selected','NEAR_SELECTED_SCOPE','P_near','original_ambiguous_near'])}

MAIN每情境755、STRICT_D另172，不相加。原唯一33/10/1、歧義610/713/738保持；新near163/208/232，其中原歧義仍near130/198/231，不是新增可靠道路匹配。全部事故方位UNKNOWN、全部涉及未取得、第一當事人非責任人。

## Table 4 — 四類互斥接近性

{tab(D4,'village_proximity_summary.csv',['village_name','geometry_scope','radius_m','ROAD_ONLY','SURVEY_ONLY','BOTH','NEITHER','UNKNOWN'])}

NEAR為ROAD_ONLY＋SURVEY_ONLY＋BOTH，BOTH只一次；UNKNOWN不補NEITHER；NEITHER不叫已確認其他道路。原I/O/U是另維度。

## Table 5 — 逐觀測與MAIN差異

{tab(D4,'observation_main_scope_difference_audit.csv')}

62觀測以village＋role＋observation_id驗唯一；23,181事件×觀測×距離列不是23,181獨立事故。原完整邊集合取既有里內有效片段交集、兩端全部原Node，無新中心／路由。D同年同窗98列涉15事故18觀測，非98不重複事故；A/B/C1無差異。

## Table 6 — 幾何長度、搜索面積與SCI資格

{tab(D4,'geometry_union_area_registry.csv',['village_id','scope_key','radius_m','physical_line_union_m','original_village_area_m2','clipped_union_area_m2','area_share','area_qualified'])}

共210面積規格（MAIN、STRICT_D及62觀測各3距離），buffer quad256／512最大相對收斂差約1.10e-6。道路、端點、重疊／專屬、界外另表；不以2*r*L。755皆原面域相容，無歸里更動或內接buffer點判定差異。630SCI規格N限相同子群，N0留NA，near0可為觀測0。SCI=(N_near/N)/(A_near/A)是描述集中程度，**不是交通暴露事故率、個人風險或交通控制效果**。

## Table 7 — Case A差距分解

{tab(D5,'case_A_revised_gap_decomposition.csv')}

{tab(D5,'case_A_time_gap_decomposition.csv')}

{tab(D5,'case_A_vehicle_gap_decomposition.csv')}

{tab(D5,'case_A_original_location_gap_decomposition.csv')}

雙連−光能固定78，near−7/+2/+5與NEITHER+85/+76/+73。非附近T2差42/36/33最多；每千日曆小時用731×時窗，非車輛小時。結論是差距主要不在已選範圍附近，未證明由其他道路造成、控制交通或找出殘差因果。

## Table 8 — Case B相應背景與SCI

{b[['village_name','metric','window','radius_m','endpoint_average_proxy','N','N_near','P_near','P_area','SCI']].to_markdown(index=False,floatfmt='.6g')}

{tab(D5,'case_B_whole_village_to_local_comparison.csv')}

僅原2025三項。晚峰MC附近5/2三距離一致、與代理9721/6037件數方向相容，但N8/3，SCI恆安皆較低，件數／比例／面積不同。小型AM0/0→1/0→1/0、PM0/0→1/0→2/0，N1/4與2/2稀疏。全里AM4/15反向及未知保留。W14非E0、非同步，第一當事人車種PARTIAL，不是同向事故或全年暴露。

## Table 9 — Case C1件數、占比、SCI及年度

{tab(D5,'case_C1_year_and_date_sensitivity.csv')}

古莊兩年附近件數較多，龍泉占比反較高；古莊兩年SCI較高。2024同日情境全里18/47，2025為22/55；30m占比年度方向反轉，2025SCI亦半徑敏感。MR/JF及其他環境有差，不能歸因MR；76天日期差不能與年度效果隔離。保留Mixed Evidence、原I/O/U／T5／車種／傷人次完整表。

## Table 10 — Case D MAIN／STRICT及觀測

{tab(D5,'case_D_main_strict_proximity_comparison.csv')}

{tab(D5,'case_D_observation_specific_analysis.csv',['village_name','calendar_year','metric','window','direction','radius_m','regime','N','N_near','P_area','SCI','original_STRICT_at_least200m'])}

原Y172、mu172.071032、OFR.999587；24／16觀測、702.259／513.837m，同172件分情境不相加。龍門不是控制組、低風險里或樣本外驗證。逐觀測不能套MAIN，來源與C1共享。

## Table 11 — 跨案例支持、反向與未解

{tab(D5,'support_and_counterevidence_registry.csv')}

{tab(D5,'cross_case_metric_sensitivity.csv')}

巢狀三半徑不是獨立證據。件數方向與SCI方向不同、年度方向反轉及稀疏事件都保留，不挑有利度量或距離。方向未知不補、EI022/EI064D及unadjusted_count_proxy NA不改；原2580里加權層不混端點均值。

## Table 12 — 原及修訂Finding

{tab(D6,'original_to_revised_finding_crosswalk.csv')}

原結果不回寫，新增問題及證據維度明列；描述資訊改善不是可靠道路歸屬提升。

## Table 13 — 456里、士林四里及七里整合

{tab(D6,'final_macro_micro_evidence_matrix.csv')}

{tab(D6,'original_shilin_case_preservation_registry.csv')}

{tab(D6,'original_macro_annual_background.csv')}

宏觀44212／58663／44211與位置有效44197、核心C7B-Y1-JF及其他模型／人口／位置／時段／年度原目標完整保留，不重fit或恢復SE/CI/p。MR不同fractional目標−1.576948／+.088551／−.031225pp不混成count推導。原四里皆不在114且Q1False，Mixed Evidence不移除，新七里不能稱已解釋它們或合11里交通樣本。

## Table 14 — 完整限制

{tab(D6,'final_research_limitation_registry.csv',['limit_id','category','code','limitation'])}

事故地點文字755皆非空，但schema不足以授予可靠道路名身分，未模糊文字歸路、聯絡／購買／新增下載。工作Datum／精度與主要距離未解；後驗探索、目的性、非代表、日期與尺度、全部涉及及來源依賴保持。SCI非事故率／風險，不做因果或工程減量主張。

## Table 15 — 成果、圖、Notebook及驗證

{pd.DataFrame(counts).to_markdown(index=False)}

表內為最後提案與Completion前的非runtime實際快照；末段檔案及seal另增，最終各output_manifest列實際bytes/SHA並排除自身，不假裝自指容量。4R／5R／6R Review乾淨原DSSI kernel實際執行18／32／41 code cells及7／18／28嵌入圖；6R含三距離無事故點幾何圖。標準Jupyter安全connection在既有sandbox限制下經核准使用原本機kernel，沒有停用安全、改ACL或套件。Notebook執行前RCP08／16／23與執行後SHA分開，6R/evidence/checkpoint_notebook_execution_transition保留精確前版復原與後版身分，原RCP／seal／expected不改。圖表mapping修訂歷史保留，沒有更改研究數值。

## Table 16 — 六階段共同封存提案

{pd.DataFrame(stats['stage_summary']).to_markdown(index=False)}

共同提案前快照{stats['rows']}檔，候選{stats['candidate_files']}份／{stats['candidate_bytes']:,}bytes，HOLD {stats['HOLD']}、排除runtime等{stats['excluded']}。原6的201候選／35HOLD是歷史快照，完整保留，現行新提案不冒充已授權發布或實際白名單。最後closeout檔另列publication_closeout_addendum；實際身分由outer seal補齊，沒有新正式副本、subset／預期blob或Git提交。原始事件、鍵、精確日期時地、逐事件及觀測連結、來源GIS／PBF／工作簿／照片及runtime保持HOLD／排除；里級小計數與Notebook輸出也逐件待權利與再識別審查。政府開放資料例外、第三方／照片及OSM署名／ODbL分開，私人repo不免審。提案不是完整備份，OneDrive同步不等於獨立備份。

## 第46節三十項直接回答

{qa.to_markdown(index=False)}

入口：[Final Integrated Research Report](ATER_6R_Final_Integrated_Research_Report.md)、[Finding Index](ATER_6R_Final_Finding_Index.md)、[Presentation Storyline](ATER_6R_Final_Presentation_Storyline.md)、[Review](ATER6R_Review.ipynb)。19節完整研究整合保留原宏觀核心、士林四里、原匹配限制與修訂空間／尺度結果。

**最後有限修訂完成後停止，等待ChatGPT及學生最終研究驗收。無正式Git副本、Stage／Commit／Push／Pull／Fetch／分支操作；不擴道路、站點或案例，不改原研究及正式進度。正式87%，P21 STOP，原TV-P1 Yellow、TV-P1R B及空間／時間Orange保持。技術PASS不等於學生／教授／全組接受或資料限制解除。**
'''
 write(D6/'ATER_6R_Completion_Report.md',report)
 write(D6/'FINAL_DELIVERY_STATUS.md',f'''# 最終交付狀態 — ATER-4R＋5R＋6R

更新：{now()}。三修訂核心獨立驗證PASS，最後提案與外層seal由RCP25核對。先讀[Completion](ATER_6R_Completion_Report.md)、[完整研究](ATER_6R_Final_Integrated_Research_Report.md)。

原755事件、原2781分類及完整8339候選不改。新near163／208／232，其中歧義仍near130／198／231；不是可靠歸屬。D同年同窗98列差涉15事故18觀測。A差額主要NEITHER，B晚峰MC5/2但SCI反向，C1件數／占比／年度／SCI方向不互換。所有半徑、原反向、未知與NA保留。

6R19節主文、10Finding歷史對照、30問答及28最終圖（無事件點）、三乾淨kernel Review完成。六階段提案候選{stats['candidate_files']}份／{stats['candidate_bytes']:,}bytes，HOLD{stats['HOLD']}；前快照及晚期closeout分開，沒有正式副本或Git寫入。

工作Datum／精度未認證，PRIMARY_DISTANCE_UNRESOLVED，可靠道路及同向資格不提高，SCI不是交通暴露事故率。宏觀456為核心，原士林四里不與新七里合11交通樣本。最後有限修訂完成後停止；正式87%，P21 STOP，Yellow／B／Orange保持，待ChatGPT及學生最終驗收。
''')

def final():
 assert not (D6/'output_manifest.json').exists();protected()
 for root in ROOTS:
  m=read(root/('research_core_manifest.json' if root==D6 else 'output_manifest.json'))
  for r in m['files']:assert sha(root/r['relative_path'])==r['sha256']
 snapshot=read(D6/'publication_proposal_snapshot.json');rv=load(D6/'proposed_publication_review.csv');allow=load(D6/'proposed_git_archive_allowlist.csv')
 assert len(rv)==snapshot['rows'] and len(allow)==snapshot['candidate_files'] and allow.bytes.sum()==snapshot['candidate_bytes']
 assert allow.proposed_target_path.is_unique
 for _,r in rv.iterrows():
  p=K/r.source_path;assert p.stat().st_size==r.bytes
  if pd.notna(r.original_research_sha256):assert sha(p)==r.original_research_sha256
 for _,r in allow.iterrows():
  assert not (K/r.proposed_target_path).exists()
  assert arr(r.heuristic_flags)==[]
  assert not set(arr(r['columns']))&{'event_key','record_id','point_easting_3826_m','point_northing_3826_m'}
  assert pd.isna(r.local_archive_sha256) and pd.isna(r.expected_git_blob_oid)
  if Path(r.source_path).suffix=='.ipynb':
   nb=read(K/r.source_path)
   for cell in nb['cells']:
    for out in cell.get('outputs',[]):
     tx=''.join(out.get('text',[]))+''.join(out.get('data',{}).get('text/plain',[]))+''.join(out.get('data',{}).get('text/html',[]))
     assert 'tpe-crash:' not in tx and 'point_easting_3826_m' not in tx
 report=(D6/'ATER_6R_Completion_Report.md').read_text('utf-8');assert all(f'## Table {i} ' in report for i in range(1,17))
 assert len(load(D6/'final_research_question_answers.csv'))==30
 for args in [('diff','--name-only'),('diff','--cached','--name-only'),('ls-files','--unmerged')]:assert not subprocess.check_output(['git','--no-optional-locks',*args],cwd=R).strip()
 verification=dict(status='PASS',created=now(),original_and_revised_seals_unchanged=True,original_expected_SHA_unchanged=True,
  proposal_snapshot_rows=len(rv),proposal_candidate_files=len(allow),proposal_candidate_bytes=int(allow.bytes.sum()),HOLD=snapshot['HOLD'],
  formal_copies_created=0,Git_blob_subset_or_submission_claims=0,Completion_tables=16,explicit_answers=30,
  primary_distance='PRIMARY_DISTANCE_UNRESOLVED',reliable_road_attribution=False,SCI_not_exposure_rate=True,
  Git_writes=False,tracked_diff=[],staged_diff=[],conflicts=0,progress=87,P21='STOP')
 save(D6/'evidence/final_closeout_verification.json',verification)
 rcp(D6,25,[D6/x for x in POST if (D6/x).exists()],'STOP; ChatGPT/student final research review; separate future archival authorization')
 sealR(D6,'ATER-6R final outer seal including RCP25')
 for r in read(D6/'output_manifest.json')['files']:assert sha(D6/r['relative_path'])==r['sha256']
 print(json.dumps(verification))

if __name__=='__main__':
 if sys.argv[1]=='core':core()
 elif sys.argv[1]=='proposal':complete(proposal())
 else:final()
