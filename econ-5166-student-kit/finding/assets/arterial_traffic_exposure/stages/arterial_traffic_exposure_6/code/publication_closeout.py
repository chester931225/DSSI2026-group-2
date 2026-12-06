"""CP25: review proposals and final documents only; no research or Git mutation.
Inventory snapshot is explicit. Later closeout files are listed separately to
avoid claiming a manifest includes its own future hash.
"""
from common6 import *
import re, base64

ROOTS=[E4,E5,D]
POST=['proposed_git_archive_allowlist.csv','proposed_publication_review.csv',
 'proposed_archive_source_mapping.csv','reproduction_dependency_registry.csv',
 'proposed_public_derivative_registry.csv','publication_hold_registry.csv',
 'publication_proposal_snapshot.json','publication_closeout_addendum.csv',
 'git_manual_execution_guide.md','ATER_6_Completion_Report.md','FINAL_DELIVERY_STATUS.md',
 'evidence/final_closeout_verification.json','evidence/CP25.json','output_manifest.json']
EVENT_COLUMNS={'event_key','record_id','raw_source_row','point_easting_3826_m','point_northing_3826_m',
 'longitude','latitude','accident_id','event_id','event_date','event_datetime'}
LOCAL_PATH=re.compile(r'(?:[A-Za-z]:[\\/]+Users[\\/]+|/Users/|/home/)[^\r\n"<>]{1,180}')
SECRET=re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----\s*\n|\b(?:ghp_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16})\b')
EMAIL=re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
IDPHONE=re.compile(r'(?<![A-Za-z0-9])[A-Z][12]\d{8}(?![A-Za-z0-9])|(?<!\d)09\d{8}(?!\d)')

def issues(p):
 if p.suffix.lower() not in {'.py','.csv','.json','.md','.txt','.ipynb','.html','.htm'}:return []
 txt=p.read_text('utf-8-sig',errors='replace')
 flags=[]
 if SECRET.search(txt):flags.append('CREDENTIAL_PATTERN_REQUIRES_REVIEW')
 if LOCAL_PATH.search(txt):flags.append('LOCAL_USER_ABSOLUTE_PATH')
 if EMAIL.search(txt):flags.append('EMAIL_PATTERN_REQUIRES_REVIEW')
 # Mask only SHA-like identities for ID/telephone heuristics; keep original text
 # for credential, path and email checks. Numeric WKT false positives remain HOLD.
 cleaned=re.sub(r'(?<![A-Za-z0-9])[a-fA-F0-9]{24,64}(?![A-Za-z0-9])','[HASH]',txt)
 if IDPHONE.search(cleaned):flags.append('IDENTIFIER_OR_PHONE_PATTERN_REQUIRES_REVIEW')
 return flags

def decide(root,p,flags,columns):
 rel=p.relative_to(root).as_posix();parts=p.relative_to(root).parts
 if 'runtime' in parts or '__pycache__' in parts or p.suffix=='.pyc':return 'EXCLUDE_WITH_REASON','Runtime/connection credentials or rebuildable bytecode; never Git'
 if EVENT_COLUMNS & set(columns):return 'HOLD','Event keys, precise event location/date or event-level audit; controlled local evidence only'
 if any('wkt' in x.lower() for x in columns) or {'x_m','y_m'}<=set(columns):
  return 'HOLD','Unreviewed exact GIS/Node geometry; retain controlled local evidence'
 if rel in {'protection_baseline.json','output_manifest.json','research_core_manifest.json'}:return 'HOLD','Original full/core seal or protected identities; preserve local SHA, do not present as future public subset'
 if any(x in rel for x in ['official_crs_lookup/','presentation_history/','earlier_attempts/','preflight','protected_source_identity','supporting_commit_identity']):
  return 'HOLD','Source captures, historical drafts or protection metadata; retain history locally; final decisions/log kept'
 if rel in {'selected_original_edge_registry.csv','selected_survey_intersection_registry.csv','evidence/background_road_geometry.csv'}:
  return 'HOLD','Exact saved spatial/Node/Way source evidence; rights and precision review needed'
 if root==D and rel in {'macro_village_background_456.csv','final_seven_case_summary.csv'}:
  return 'HOLD','Full wide original remains local; all-row explicit review projection proposed separately'
 if flags:return 'HOLD','Unresolved heuristic matches; no matched value is reproduced in review inventory'
 if p.suffix.lower() in {'.html','.htm','.pdf'}:return 'HOLD','Official/third-party source capture, not a new blanket redistribution license'
 if root==D and rel.startswith('review_') and rel.endswith('.csv'):
  return 'PUBLIC_DERIVATIVE','Existing all-row named-column review projection; exact rule/source SHA separately recorded'
 if p.suffix.lower() not in {'.py','.md','.json','.txt','.csv','.png','.ipynb'}:
  return 'HOLD','Unreviewed format; keep local'
 return 'EXACT_COPY','Propose exact saved aggregate, code, protocol, final narrative or verification; student privacy/rights review still required'

def proposal():
 assert read(D/'research_core_manifest.json')['status']=='PASS_WITH_RESEARCH_LIMITATIONS'
 assert not (D/'publication_proposal_snapshot.json').exists()
 rows=[];notebooks=[]
 for root in ROOTS:
  for p in sorted(root.rglob('*')):
   if not p.is_file():continue
   rel=p.relative_to(root).as_posix()
   if root==D and rel in POST:continue
   runtime='runtime' in p.relative_to(root).parts or '__pycache__' in p.parts
   cols=[]
   if p.suffix=='.csv' and not runtime:
    with p.open(encoding='utf-8-sig',newline='') as f:cols=next(csv.reader(f),[])
   flags=[] if runtime else issues(p)
   cls,why=decide(root,p,flags,cols)
   png_count=None;event_output=False
   if p.suffix=='.ipynb' and not runtime:
    nb=read(p);cc=[c for c in nb['cells'] if c['cell_type']=='code']
    png_count=sum('image/png' in o.get('data',{}) for c in cc for o in c.get('outputs',[]))
    for c in cc:
     for o in c.get('outputs',[]):
      data=o.get('data',{});text=''.join(o.get('text',[]))+''.join(data.get('text/plain',[]))+''.join(data.get('text/html',[]))
      if re.search(r'\b(?:event_key|point_easting_3826_m|point_northing_3826_m|record_id)\b',text):event_output=True
    if event_output:cls,why='HOLD','Event-identifying notebook output; no output deletion in this task'
    notebooks.append(dict(stage=root.name,path=rel,code_cells=len(cc),embedded_PNGs=png_count,
     executed=all(c.get('execution_count') is not None for c in cc),event_field_output=event_output,classification=cls))
   target=(Path('finding/assets/arterial_traffic_exposure/stages')/root.name/rel).as_posix() if cls in {'EXACT_COPY','PUBLIC_DERIVATIVE'} else ''
   rows.append(dict(stage=root.name,source_path=p.relative_to(K).as_posix(),relative_path=rel,bytes=p.stat().st_size,
    original_research_sha256='' if runtime else sha(p),classification=cls,proposed_target_path=target,
    rule=why,heuristic_flags=json.dumps(flags),columns=json.dumps(cols,ensure_ascii=False),
    notebook_embedded_PNGs=png_count,privacy_and_rights_status='PENDING_STUDENT_REVIEW' if target else 'LOCAL_ONLY',
    small_cell_aggregate_review='Required for accident aggregate tables/plots; no inference of personal innocence from aggregation',
    actual_archive_copy_sha256='',expected_git_blob_oid='',expected_git_blob_payload_sha256='',
    new_archive_created=False,Git_write=False))
 review=pd.DataFrame(rows);table(D/'proposed_publication_review.csv',review)
 allow=review.loc[review.classification.isin(['EXACT_COPY','PUBLIC_DERIVATIVE'])].copy()
 assert allow.proposed_target_path.is_unique
 table(D/'proposed_git_archive_allowlist.csv',allow)
 table(D/'publication_hold_registry.csv',review.loc[review.classification.eq('HOLD')])
 table(D/'proposed_archive_source_mapping.csv',allow[['stage','source_path','relative_path','proposed_target_path','original_research_sha256','bytes','classification','rule']])
 deriv=[]
 for r in read(D/'review_table_projection_registry.json')['projections']:
  original=D/r['source'];out=D/r['output']
  deriv.append(dict(stage=D.name,source_path=original.relative_to(K).as_posix(),original_research_sha256=sha(original),
   existing_derivative=out.relative_to(K).as_posix(),derivative_sha256=sha(out),ordered_columns=json.dumps(r['columns']),
   all_rows_preserved=True,new_values_computed=False,rule='Exact existing ordered column projection; no filtering, recalculation or NA filling',
   proposal_only=True))
 table(D/'proposed_public_derivative_registry.csv',deriv)
 dep=[]
 for root in ROOTS:
  for r in read(root/'source_input_pins.json')['files']:
   p=K/r['path'];assert sha(p)==r['sha256']
   dep.append(dict(consumer_stage=root.name,path=r['path'],sha256=r['sha256'],bytes=p.stat().st_size,
    role=r.get('role','Read-only source'),columns=json.dumps(r.get('columns'),ensure_ascii=False),
    backup_policy='Keep exact original bytes and sibling relative paths in access-controlled independent backup; publication proposal is not backup',
    data_acquisition='Existing pinned local source; do not redownload substitutes or rerun original producer automatically'))
 for r in read(D/'evidence/figure_input_pins.json')['files']:
  dep.append(dict(consumer_stage=D.name,path=r['path'],sha256=r['sha256'],bytes=(K/r['path']).stat().st_size,
   role='Reused exact aggregate figure',columns='',backup_policy='Preserve exact source and rights notice',data_acquisition='Existing pinned figure; no new image generation'))
 table(D/'reproduction_dependency_registry.csv',dep)
 # Only list future/support path intentions; do not invent bytes/hashes or an
 # actual Git blob/subset identity before a future separately authorized archive.
 add=[dict(relative_path=n,classification='GENERATED_SUPPORT',status='CP25_CLOSEOUT_OR_FINAL_SEAL',
  sha256='',proposed_future_treatment='Review current actual file against final output_manifest; not part of earlier proposal snapshot') for n in POST]
 table(D/'publication_closeout_addendum.csv',add)
 stats=review.groupby(['stage','classification']).agg(files=('bytes','size'),bytes=('bytes','sum')).reset_index()
 snapshot=dict(created=now(),scope='Only three new packages; snapshot before these proposal/final-closeout files',
  snapshot_rows=len(review),candidate_files=len(allow),candidate_bytes=int(allow.bytes.sum()),
  HOLD_files=int(review.classification.eq('HOLD').sum()),excluded_runtime_files=int(review.classification.eq('EXCLUDE_WITH_REASON').sum()),
  counts=stats.to_dict('records'),notebook_review=notebooks,
  no_formal_archive_created=True,no_Git_blob_or_subset_calculated=True,
  caution='Per-file review proposal, not publication permission. Closeout addendum is not a self-referential exact allowlist.',progress=87,P21='STOP')
 save(D/'publication_proposal_snapshot.json',snapshot)
 write(D/'git_manual_execution_guide.md','''# 學生手動Git與後續封存指南 — ATER-4／5／6

本輪只交研究及封存提案，沒有正式副本、subset、預期blob、Stage、Commit或Push。不可直接Stage整個data/temp。

1. 先驗收三份Completion、ATER-6整合報告、20問答、反向證據、CRS／方向／全部涉及限制及6的空間完整性補充。技術PASS不等於研究接受。
2. 按proposed_publication_review逐檔審查；小計數里級表、Notebook內嵌表／圖亦待隱私及既有權利規範審查。HOLD事件鍵、事故點／日期、逐事件分類、Node／Way證據、歷史草稿、來源捕捉及runtime。私人repo不豁免。
3. 接受後另行授權精簡增量封存。依來源SHA選擇性複製，不搬移／刪除原件、不改程式或舊seal。保留原4／5seal、6 core／outer seal、3筆近30m補充及全8339候選的本機依賴。正式subset須新建，不冒充原full seal。
4. 未來正式副本須另列original_research_sha256、local_archive_sha256、expected_git_blob_oid及expected_blob_payload_sha256。現在的提案不冒充這些尚不存在的副本／提交。保持main及現有ignore／attributes／autocrlf。
5. 學生檢查main／HEAD及其他組員變更，只Stage未來實際驗證白名單，檢視diff與blob後自行Commit及Push origin/main。不git add .，不force push、不reset／stash清除別人工作。即時遠端變動由學生檢查，不以cached ref當Push證據。
6. 完整原始資料另做受控獨立備份並核SHA；OneDrive同步不等於獨立備份，不能保證刪除／覆寫後可復原。研究程式需精確兄弟來源結構與原環境，單獨clone公開子集無法保證重播。

正式87%，P21 STOP。等待ChatGPT及學生完整研究審查；不自動正式封存或新增研究。
''')
 return snapshot

def md(df,cols=None):
 if cols is not None:df=df[cols]
 return df.to_markdown(index=False,floatfmt='.6g')

def completion(stats):
 pre=read(E4/'git_preflight.json');ver=read(D/'independent_verification.json')
 v=load(E4/'village_accident_reconciliation.csv');sp=load(E4/'spatial_match_distance_sensitivity.csv')
 t2=v[['village_name','case_role','original_accidents','constructed_operational_events','usable_saved_working_coordinates']].copy()
 for radius in [10,20,30]:
  sel=sp.loc[sp.geometry_scope.eq('MAIN')&sp.radius_m.eq(radius)&sp.spatial_class.isin(CLASSES[:2])].groupby('village_name').event_count.sum()
  t2[f'conditional_selected_{radius}m']=t2.village_name.map(sel)
 vehicle=load(E4/'vehicle_qualification_summary.csv').groupby('indicator',sort=False)[['True_count','False_count','Unknown_count','all_event_denominator']].sum().reset_index()
 gaps=load(E5/'case_A_accident_gap_decomposition.csv')
 bp=load(E5/'case_B_traffic_activity_comparison.csv')
 cv=load(D/'final_seven_case_summary.csv');cv=cv.loc[cv.case_role.eq('C1')]
 c=load(E5/'case_C1_same_day_sensitivity.csv');c=c.loc[c.spatial_class.eq('ALL_VILLAGE')&c.radius_m.eq(10)]
 length=load(E5/'case_geometric_length_comparison.csv');dl=length.loc[length.case_role.eq('D')]
 sh=load(D/'original_shilin_case_preservation_registry.csv')
 ev=load(D/'integrated_research_evidence_registry.csv');limits=load(D/'final_research_limitation_registry.csv')
 summ=[]
 for root in ROOTS:
  files=[p for p in root.rglob('*') if p.is_file() and 'runtime' not in p.relative_to(root).parts and '__pycache__' not in p.parts]
  n=read(root/f'ATER{root.name.rsplit("_",1)[-1]}_Review.ipynb')
  cc=[x for x in n['cells'] if x['cell_type']=='code']
  summ.append(dict(stage=root.name,snapshot_files=len(files),snapshot_bytes=sum(p.stat().st_size for p in files),
   final_figures=len(load(root/'figure_registry.csv')),executed_Review_cells=len(cc),
   independent_verification=read(root/'independent_verification.json')['status'],
   seal='output_manifest.json' if root!=D else 'research_core_manifest.json; final outer seal at CP25'))
 text=f'''# ATER-6 — Completion of ATER-4／5／6

更新：{now()}。**三階段研究實作及獨立核心驗證PASS；本文件及封存提案由CP25最後核對與output_manifest封存。待ChatGPT及學生人工研究審查。** 本輪沒有正式增量副本或Git寫入。

**755件原七里事故完成操作性事件、第一當事人車種、時段及條件式空間診斷；可靠道路歸屬與同向交通事故比較仍未取得資格。** CRS／Datum及實際定位精度未認證，按學生明示授權沿Unit2.2工作假設作10／20／30m探索，PRIMARY_DISTANCE_UNRESOLVED。不能以最多配對選距離。原456里、士林四里與新七里分屬不同設計，不合成11里交通樣本；研究結果有支持、反向及未解證據，未證明交通活動解釋模型殘差。

## Table 1 — Git及來源保護

| 項目 | 核對結果 |
|---|---|
| 學生實際支持Commit | {pre['supporting_commit']} |
| 支持內容 | 448新增＋3導航修改；451實際blob及本機SHA相符 |
| 遠端 | 開始時唯讀ls-remote確認origin/main同提交；不是永久最新證據 |
| 舊正式集合 | 1084檔／246,072,546 bytes，原expected不變 |
| 原來源／控制保護 | 2148身分、7個Git metadata hash均相符；原模型不重fit |
| 本輪寫入 | 只新4／5／6 temp；未改PROJECT、AGENTS、ignore、Git、原里歸屬或舊seal |

## Table 2 — 七里事故建構

{md(t2)}

原事故755、受傷觀測人次1031、有效受傷事故755，逐里與既有S0背景對帳。研究事件鍵是來源年＋原SHA＋第一當事人來源列，**不是官方唯一事故ID**；不以同時同地硬接或重編原事故。上表selected數是本情境可唯一分類的條件式物理候選，全部未授予可靠道路歸屬；不是已認證道路事故。其他道路候選、歧義、未配對完整保存在逐里表，未知不補0。

## Table 3 — 距離敏感度（MAIN七里，每情境755）

{md(load(E4/'spatial_sensitivity_city_case_totals.csv'))}

各列互斥且合755。SELECTED_SURVEY_INTERSECTION是已選調查端點複合體，並非沿路任意路口；SELECTED_SEGMENT_NON_ENDPOINT是排除該端點後的代理線候選。OTHER_ROAD_CANDIDATE沒有被稱為已認證其他道路。10／20／30m已選候選合33／10／1，歧義610／713／738，可靠道路資格計數全0但真實道路事故量仍NA。全部755方位未知，確認同向事故數NA；一般直進動作不能轉成羅盤方位。

**完整性補充必須併讀：** ATER-6全背景線距離獨立驗證發現原空間索引內接buffer預篩漏了3筆約29.98–30.00m的道路候選。原4／5 seal及8336列原表不動；6的[evidence/spatial_candidate_completeness](evidence/spatial_candidate_completeness)保存全部原列加3列，共8339列。927事件×範圍候選集合及2781互斥分類另核對PASS，0分類改變、0研究數值改變；受影響事件原已屬AMBIGUOUS。完整候選讀取以此補充表為準，不只讀舊表。逐事件補充為HOLD，不公開事故鍵或點。

## Table 4 — 車種語意與未知

{md(vehicle)}

第一當事人已知749、原空白6；小型車276、普通機車407。官方小型B01–03／B11–13及普通機車C03–05保留，軍用／特殊車、重機、慢車不硬混。全部涉及僅能以第一當事人推得True下界，其他Unknown，不設False；共同涉及兩車種755皆Unknown。2024多當事人與2025第一當事人來源缺可靠全事件鍵，不強派連結。第一當事人不是肇責。事故車種與原一般車道直進事件的lane/action等價仍PARTIAL，不能當完全相容車種暴露事故。

## Table 5 — Case A：78件差額

{md(gaps,['radius_m','spatial_class','guangneng_count','shuanglian_count','signed_shuanglian_minus_guangneng'])}

光能75、雙連153，相差78。兩里共享承德N原生代理，不能稱一里實測交通較高。10m差額主要在歧義+54及其他道路候選+24；20／30m歧義+72／+77。這是全里事故差的條件式分類帳，不是模型殘差的道路分解，尚未定位差額主要來自哪條道路或機制。

## Table 6 — Case B：具名交通活動與事故背景

{md(bp,['calendar_year','metric','window','hengan_proxy','xingren_proxy','ratio','date_qualification'])}

恆安／行仁均民權東W，2025 MAIN×W14，恆安端點6/26–6/12、行仁6/12–6/12，非E0或同步。全里2025同鐘點全部車種AM4／15、PM11／5；10m條件式物理候選AM1／0、PM1／1，20及30m皆無唯一已選分類，不能讀成真實道路事故0。10m機車PM第一當事人機車1／1，小型AM與PM第一當事人小型皆0／0；完整里級車種×窗背景另保存，未混成全部涉及。

三項原生代理較高均在恆安，但AM全里事故方向相反；空間候選稀少、尺度與方向不相容。保留COUNTER_PATTERN背景及CONTEXT_ONLY判斷，不宣稱「交通越多、事故越多」或正式直接關聯。數值為單一來源配對端點平均，非去重旅次或全年交通量。

## Table 7 — Case C1：共享代理、環境與日期

{md(cv,['village_name','RD','MR','JF','observed_accident_count'])}

{md(c,['analysis_regime','years','longquan_events','guzhuang_events','traffic_dates','exclusion_interpretation'])}

龍泉／古莊共享和平東E同一原生來源；MR差約0.308827（2.894451全市SD）、JF及人口等也不同，不能將共享代理視為全里暴露控制。2024兩端同5/23，2025端點6/25–9/9相隔76天。排除2025後18／47仍同排序，但年份、事件母體也改變，不是隔離日期落差的因果效果。10m條件式已選0／2、20m0／2、30m0／0；支持域及歧義限制保留，為MIXED_EVIDENCE。

## Table 8 — Case D：參考及MAIN／STRICT

{md(dl,['village_name','geometry_scope','actual_observations','logical_pairs','physical_geometry_union_m','min_actual_scope_m','max_actual_scope_m'])}

龍門Y172、原mu172.071032、Raw Residual約−0.071、OFR0.999587。MAIN24列與原STRICT>=200m的16列分開，同172件事故在兩種幾何情境描述，不相加。龍門里不是控制組，不是低風險行政里，也不是樣本外預測成功證據；總量貼近模型不保證位置、時段或車種擬合。與C1仍有來源依賴。

## Table 9 — 跨案例研究矩陣

{md(load(D/'cross_case_research_question_matrix.csv'),['case_type','research_question','evidence_qualification','support','counterevidence'])}

固定同層級端點平均，不與原2580個里級局部加權層混比，不新增權重或單一行政里交通量分數。保留EI022及EI064 D未解機車來源與unadjusted_count_proxy NA。Q5／Q6、相同日期、不同站號均不保證統計獨立或同步；未推算有效樣本N。

## Table 10 — 宏觀與士林原案例

| 層級 | 實際結果 | 與七里之關係 |
|---|---|---|
| 全市456里／12區／731日 | 44,212事故／58,663受傷觀測人次／44,211有效受傷事故 | 原條件平均與制度背景，不是道路暴露分母 |
| C7B-Y1-JF | RD+5 CMR1.299476；MR+10pp1.080283；JF+1 1.030091 | 保存條件關聯，不重fit／不給新SE、CI或p |
| 位置／時間 | 原JF路口CMR1.042389／非路口1.009717；原五時段結果另表 | 不同目標分開；T1 06–09=7406與精確07–09=6608不混 |
| 原比例模型 | MR主分數模型AME−1.576948pp，擴充模型+.088551／−.031225pp | 不將所有比例模型說成同方向；不是新計算的count導數 |

{md(sh)}

名山／天和JF約9.845／8.009、路口占比77/112與13/19接近，作示意兼容，非因果證明。新安／翠山MR約11.91%／0、路口占比12/29與2/6，保留Mixed Evidence，不因方向不合刪去。四里皆不在114且Q1=False，沒有補造交通量。舊士林精確事故點Poster未納新Notebook；改用已保存里級數的彙整圖，原圖保留受控來源。

## Table 11 — 十項Finding與證據資格

{md(ev,['evidence_id','research_level','research_question','numeric_statement','evidence_qualification','source_tables'])}

Finding完整單位、分母、年、方向、車種、時窗、來源依賴及敏感度見integrated_research_evidence_registry.csv。原空間／時間Orange及DIAGNOSTIC_ONLY保持。描述、條件關聯、兼容、反向、混合、敏感度及未解分開，不能升格因果或風險。

## Table 12 — 原有及新增研究限制

{md(limits,['limit_id','category','code','limitation'])}

來源有限、固定路網、一般車道動作事件、指定調查日、異日、非同步、車種與方位、CRS／精度、平行／grade／共界、目的性Outcome-aware七里選擇、原114支持域、來源依賴及樣本內模型全部保留。沒有AADT、VKT、全年暴露、事故率、交通因果效果、新模型或檢定。政策建議限改善定義與精度、保留歧義／多源道路情境，不據此排序危險道路或推算工程避免事故。

## Table 13 — 實際交付與封存提案快照

{md(pd.DataFrame(summ))}

此容量／檔數是CP25提案前實際非runtime快照，排除之後本Completion、closeout驗證、CP25及outer manifest；不是Git容量或自指完整白名單。最終檔案集合及逐件bytes／SHA以各output_manifest為準，seal皆排除自身。三份保存Notebook均用原DSSI乾淨kernel執行、無error；4／5／6 Review嵌入圖10／15／22。6有22最終圖（10新、12精確重用），沒有事故點影像。Jupyter標準安全connection曾在sandbox遇WinError5，經核准使用原本機kernel完成；未停用安全、改ACL／kernel或安裝套件。

共同提案快照共{stats['snapshot_rows']}檔，候選{stats['candidate_files']}檔／{stats['candidate_bytes']:,} bytes；HOLD {stats['HOLD_files']}檔，runtime／bytecode排除{stats['excluded_runtime_files']}檔。這是逐檔待審建議，**不是公開許可、實際正式副本、subset或Git blob**。兩份既有Review CSV是保留全部列與具名欄位投影，來源與衍生SHA及完整規則另表；未為減容量改觀測／資格。重要修訂、3筆補充與HOLD原件仍在本機，不刪除。

發布入口：[候選白名單](proposed_git_archive_allowlist.csv)、[逐件審查](proposed_publication_review.csv)、[HOLD](publication_hold_registry.csv)、[重現依賴](reproduction_dependency_registry.csv)、[收尾補充](publication_closeout_addendum.csv)。原始事故／當事人、事件鍵／精確點／日期、完整來源、Node／Way／GIS／PBF、照片、受控證據及runtime不直接Git。里級小計數、Notebook內嵌輸出及模型背景仍待逐件規範審查，私人repo不免除。官方OGDL及例外、照片／第三方及©OpenStreetMap contributors／ODbL分開沿用，沒有新增全面再散布權認證。同步不是完整備份，須另保留受控原bytes與SHA。

## 二十項研究問題及閱讀入口

{md(load(D/'research_question_answer_registry.csv'))}

完整敘事：[Integrated Research Report](ATER_6_Integrated_Research_Report.md)；論文／簡報定位：[Finding Index](ATER_6_Finding_Index.md)、[18頁Storyline](ATER_6_Presentation_Storyline.md)；原表與圖由registries逐一連結，Notebook只讀保存結果。4／5已先驗證seal後才執行下一階段；6先核心seal，再僅交CP25提案與完成說明，最後outer seal包含全部收尾。本輪沒有重跑舊producer、交通來源解析或模型來收尾。

**完成後停止，等待ChatGPT及學生人工研究審查及另行正式增量封存授權。無正式副本、Stage／Commit／Push／Pull／fetch或其他Git寫入；不再新增道路、站點、案例或分析。正式87%，P21 STOP，原TV-P1 Yellow、TV-P1R B及空間／時間Orange維持。** 技術完成不等於教授／全組接受或研究限制已解除。
'''
 write(D/'ATER_6_Completion_Report.md',text)
 write(D/'FINAL_DELIVERY_STATUS.md',f'''# 最終交付狀態 — ATER-4＋5＋6

更新：{now()}。三階段獨立核心驗證PASS；CP25收尾狀態及完整SHA以evidence/final_closeout_verification.json、evidence/CP25.json及output_manifest.json為準。

先讀[Completion Report](ATER_6_Completion_Report.md)、[研究整合](ATER_6_Integrated_Research_Report.md)、[Finding Index](ATER_6_Finding_Index.md)。755原七里事故逐里對帳，4／5／6 Review乾淨kernel保存實際輸出。原456及士林四里完整保留，不合成11里交通樣本。

CRS／Datum及精度未認證，PRIMARY_DISTANCE_UNRESOLVED，全部空間結果條件式探索，無可靠道路／同向歸屬資格。10／20／30m MAIN已選候選33／10／1，歧義610／713／738。6補入原30m預篩漏的3筆道路候選，完整8339列；2781分類均未改，4／5seal不動，完整讀取須併6補充。

共同封存提案候選{stats['candidate_files']}檔、{stats['candidate_bytes']:,} bytes（提案前快照），HOLD {stats['HOLD_files']}；最後收尾另列addendum。沒有正式副本、subset／Git blob或提交，待人工研究及發布審查。Git仍main／{pre['supporting_commit']}，正式87%、P21 STOP，原Yellow／B及空間時間Orange保持。
''')

if __name__=='__main__':
 stats=proposal();completion(stats)
 print(json.dumps({k:stats[k] for k in ['snapshot_rows','candidate_files','candidate_bytes','HOLD_files','excluded_runtime_files']},ensure_ascii=False))
