"""Four template-conforming ModeA notebooks; actual model construction lives in frozen scripts."""
from chapter7_batch2_control import *
from chapter7_batch1_notebooks import BOOT,STATS,AUTHOR,DEFS
import nbformat as nb

DOC='data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb'
PRODUCER='data/code/prepare_chapter7_temporal_joint_datasets.ipynb'
def md(s):return nb.v4.new_markdown_cell(s)
def code(s):return nb.v4.new_code_cell(s)
def emit(rel,cells):
 n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','name':'dssi-urban-crash','language':'python'},'language_info':{'name':'python'},'Mode':'A saved-output review','fit_calls':0,'Full_Mode_B_verified':False});nb.write(n,ROOT/rel)
def datasets(files):
 source=['datasets={}']
 for r in files:
  name=Path(r['path']).name;source+=[f"datasets[{name!r}]=checked_csv({r['path']!r},{r['sha256']!r},dtype={{'village_id':str,'population_district_code':str,'record_id':str,'source_year':str,'period':str}},float_precision='round_trip')",f"assert datasets[{name!r}].shape==({r['rows']},{len(r['columns'])})",f"print({r['path']!r},'actual shape, exact SHA verified');display(datasets[{name!r}].head(10))"]
 stats=STATS.replace("categorical={","categorical={'date','date_type','time_class','location_class','hour',")
 return [code('\n'.join(source)),code(stats)]
def table(path):
 rel=path.relative_to(ROOT).as_posix();return code(f"result=checked_csv({rel!r},{sha(path)!r})\nprint({path.name!r},'saved actual results; N and units in columns');display(result)")
def build():
 val=read(A/'chapter7_temporal_data_validation.json');files=val['files'];figreg=pd.read_csv(A/'chapter7_batch2_figure_registry.csv').set_index('figure')
 config=[('finding/taipei_temporal_accident_burden.ipynb','Unit7.4 — 事故時間分布及負擔','FRQ5–8：RD是否各時段皆正、MR/JF時間輪廓、年齡數量與組成、平日週末每日負擔。','RD五時段CMR1.282925–1.351282皆正；晚峰相對較大，日間絕對較大。高齡晨間count負，其餘正；與原fraction差異不能全歸因estimand。',range(1,8),[
  (A/'chapter7_batch1_count_composition_bridge_review.csv','前序唯讀橋接：局部界、AME及有限差分','原JF count-share .738713pp、上限.796138pp、fraction1.651481pp；模型目標及自由面積規格不同，無前序refit。'),
  (A/'chapter7_batch1_common_support_review.csv','原131支持里核對','P25/P75集合保持，不外推至456里；環境及排除原因另CSV。'),
  (A/'chapter7_temporal_outcome_reconciliation.csv','完整時間件數及日數','T5左閉右開3/8/2/3/8小時；深夜用原日曆日；週末不是完整國定假日。'),
  (A/'chapter7_temporal_joint_sparsity_diagnostics.csv','支持與有限解事前閘門','每類正事故里至少2q、positive-y rank=q、無全零FE；不能當正式推論充分條件。'),
  (A/'chapter7_batch2_model_specification_registry.csv','六規格與區塊數','可分離完整交互作用以獨立區塊估計：T5 95參數、WD2 38、TL10 190；仍456里。'),
  (A/'chapter7_temporal_count_model_results.csv','實際數值資格','七區塊保留合法零，工作權重和456；參照區63000010。正式SE/CI/p NA。'),
  (A/'chapter7_temporal_count_effect_registry.csv','相對與絕對關聯','完整六X結果；AME導數與FD精確變動分開；日／小時分母逐類清楚保存。'),
  (A/'chapter7_temporal_composition_bridge.csv','年齡與原T5組成','原fraction 5X+FE、無JF／自由A；新count加JF／自由A，不宣稱完全相同規格或全部吻合。'),
  (A/'chapter7_weekday_weekend_results.csv','平日／週末每日負擔','523/208日，日數offset與截距重表達不是獨立穩健性；不識別旅次目的。')],A/'chapter7_temporal_accident_burden_completion.md'),
 ('finding/taipei_joint_spatiotemporal_accident_burden.ipynb','Unit7.5 — 時間×位置事故負擔','FRQ9–10：完整時間／位置負擔、模型比例、J/JU及年度反證。','RD十格及測量／年度皆正；JF路口較明確，非路口晚間／深夜略負且JU／年度轉向。無正式差異檢定。',range(8,19),[
  (A/'chapter7_temporal_location_denominator_audit.csv','T5／TL10分母差','TL1044197、T544212，未知15件逐里／年／時段保存，不依碰撞有效篩選。'),
  (J/'chapter7_joint_count_model_results.csv','十類及全部反證區塊資格','四joint規格各190參數；每類各自數值資格，沒有用堆疊列數稀釋score。'),
  (J/'chapter7_joint_count_effect_registry.csv','完整六X相對／絕對效果','CMR、AME、精確FD、daily/hourly及own outcome mean全保存，未隱藏負向或近零。'),
  (J/'chapter7_joint_relative_association.csv','同時段I/O相對關聯','R=exp(θI−θO)，點估計對比而非正式差異檢定；同報絕對件數。'),
  (J/'chapter7_joint_derived_ratio_families.csv','四種不同條件比例','joint、time margin、I|T與T|I各自分母明確；不是直接估計fraction期望。'),
  (J/'chapter7_joint_count_composition_bridge.csv','跨層級Count–Composition','加總有限CMR依原mu權重，不能直接平均各類CMR；與fraction目標不同。'),
  (J/'chapter7_joint_model_additivity_summary.csv','模型加總差保持','位置總量校準不等於逐里閉合；原始15件未知差亦保持，不重分配預測。'),
  (J/'chapter7_joint_common_support_results.csv','原131支持里標準化','只改JF原P25/P75，其他控制固定；不是道路工程介入或全456推論。'),
  (J/'chapter7_joint_measurement_sensitivity.csv','J+U測量反證','JU非真值上界；非路口效果明顯變動，不能只呈現J主值。'),
  (J/'chapter7_joint_annual_comparison.csv','兩年度完整反證','2024 366日、2025 365日；真年度人口、固定道路；各456里與零count保留。'),
  (J/'chapter7_joint_counterevidence_registry.csv','三道路×十類完整方向矩陣','JF四非路口格有定義或年度轉向；方向一致也不代表政策重要性。'),
  (A/'chapter7_batch2_evidence_matrix.csv','研究證據整合','結束主要實證擴張建議；RD核心、JF重要補充、人口及WD為輔；既有反證保持。')],J/'chapter7_joint_spatiotemporal_accident_burden_completion.md')]
 for rel,title,questions,takeaways,figs,sections,report in config:
  cells=[md(f'# Background\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-03\n- **Research Motivation and Context (why are we interested in the findings?)：** {questions} 精確輸入`{files[0]["path"]}`及`{files[1]["path"]}`；[共用資料文件](../{DOC})。本次為前序結果引導的探索延伸，不是原研究預註冊。\n- **Main Findings and Takeaways：** {takeaways}\n- **Future Direction：** 完成即STOP，學生審查後才決定7.6／7.7；正式83%，不自動核准87%。'),md('## Research Questions\n\n'+questions+'\n\n## Packages'),code(BOOT),md('## Original Data\n\n原S0來源與已驗收Batch1之人口／道路；原6.5B日層不覆寫。來源ID、T5、位置與日曆契約已由producer核對，不在finding重建原資料。\n\n## Processed Data / First 10 Rows\n\n讀取精確saved processed輸入，SHA變更即停止；count零保留，未知位置獨立，原地理／來源年份限制保持。')]
  dc=datasets(files[:2]);dc.insert(1,code("for frame in datasets.values():\n    frame['log_fixed_area']=np.log(frame.fixed_area_km2)\n    frame['work_weight']=1.0\n    frame['calendar_days']=frame.period.map({'pooled':731,'2024':366,'2025':365})\nprint('Only three small review variables added; source files unchanged. All used transformed/control/weight variables are summarized next.')"));cells+=dc;cells.append(md('### The actual analysis starts below\n\nModeA只讀已封存結果，不呼叫optimizer、covariance、MC或bootstrap。正式推論尚未取得資格，依學生明示授權不套預設HC1、星號或CI；正式SE／CI／Wald／p均NA。完整B模式未驗證，不因review自動重擬。'))
  for p,title2,explain in sections:cells.extend([md('## '+title2+'\n\n'+explain),table(p)])
  for num in figs:
   f=figreg.loc[f'F{num:02d}'];cells.extend([md('## '+f'F{num:02d} — '+f.title+'\n\n456里；原時間／位置分類完整，單位、增量與日／小時分母見圖。所有線與點均為描述或點估計，沒有正式誤差線；無效值不得解讀成零。'),code(f"p=ROOT/{f.path!r}\nassert sha(p)=={f.sha256!r}\ndisplay(Image(filename=str(p)))")])
  cells.append(md('## Research Interpretation / Limitations / Conclusion and Handoff\n\n'+report.read_text(encoding='utf-8')+'\n\n[完整整合報告](../report/chapter7_batch2_completion_report.md)提供全部反證、45項資格與後續成本方案。人口不等於流動暴露、道路不是VKT、Node非實體路口真值；份額的條件期望與條件件數比有別。三作者及職責不代表已完成人工／教授／全組驗收。'))
  emit(rel,cells)

def docs():
 val=read(A/'chapter7_temporal_data_validation.json');files=val['files'];definitions=dict(DEFS)
 definitions.update({'N':'完整時間有效S0事故件數，當次全時間有效','V':'TL10有效位置總數=I+O，未知不歸O','I':'原路口及附近件數，非OSM節點配對','O':'原有效非路口件數','U':'原未知位置件數；N=V+U','WD':'週一至週五事故件數，非國定假日分類','WE':'週六／週日事故件數，非全部休假日','date':'原事故日曆日YYYY-MM-DD；深夜不平移日期','time_class':'原T1–T5，左閉右開，跨午夜仍原日曆日','location_class':'I路口及附近、O有效非路口、U位置未知，三類互斥','date_type':'WD週一至五、WE六日；無外部國定假日','hour':'原0–23整點，僅用原時間分類，不重選切點'})
 for k,t in enumerate(TIMES):
  definitions[t]=f'原T5第{k+1}類事故件數；每日{HOURS[k]}小時，完整T5分母'
  for loc in ['I','O','U']:definitions[t+'-'+loc]=f'{t}×{loc}原事故件數；I/O屬TL10，U獨立，不是O'
 metadata=[]
 for r in files:
  assert all(c in definitions for c in r['columns']),[c for c in r['columns'] if c not in definitions]
  dictionary={c:definitions[c] for c in r['columns']};write(D/(Path(r['path']).name+'.schema.json'),dict(r,definitions=dictionary,role='analysis' if 'pooled' in r['path'] or 'annual' in r['path'] else 'sufficient statistics' if '.gz' in r['path'] else 'source lineage audit'))
  metadata.extend([dict(data_path=r['path'],variable=c,definition=dictionary[c]) for c in r['columns']])
 csv('chapter7_temporal_joint_data_dictionary.csv',metadata)
 source_docs=['data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb']*2+['data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb','data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb','data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb']
 lineage='\n'.join(f'- `{rel}`；expected SHA `{h}`；documentation `{doc}`' for (rel,h),doc in zip(val['sources'].items(),source_docs));outs='\n'.join(f"- `{r['path']}`；{r['rows']}×{len(r['columns'])}；key `{r['key']}`；重開核對通過；SHA `{r['sha256']}`" for r in files);defs='\n'.join(f'- **{v}**：{meaning}' for v,meaning in definitions.items())
 checks='''pooled,annual,daily,event=list(datasets.values())
assert len(pooled)==456 and len(annual)==912 and len(daily)==333336 and len(event)==44212
for d in [pooled,annual,daily]:
    assert (d[['T1','T2','T3','T4','T5']].sum(axis=1)==d['observed_accident_count' if 'observed_accident_count' in d else 'N']).all()
    assert (d.V==d.I+d.O).all()
    assert (d[[f'T{k}-I' for k in range(1,6)]].sum(axis=1)==d.I).all()
    assert (d[[f'T{k}-O' for k in range(1,6)]].sum(axis=1)==d.O).all()
    assert (d.WD+d.WE==d['observed_accident_count' if 'observed_accident_count' in d else 'N']).all()
assert pooled.V.sum()==44197 and pooled.U.sum()==15
assert not daily.duplicated(['date','village_id']).any()
assert not event.duplicated(['record_id','source_year']).any()
print('Exact keys, count closure, unknown positions and own denominator checks passed; no data rewritten.')'''
 cells=[md(f'# Data Description\n- Author: {AUTHOR}\n- Date first created: 20261203\n- Background: Chapter7時間／位置隔離資料，沿用原固定地理與來源。\n- Unit of observation: pooled里、年度里、日×里、source事件key四表。\n- Sample period: 2024–2025，731日；道路固定2025-01-01。\n- Known issues: 無交通暴露、Node非真值、週末非國定假日；未知位置獨立；FullModeB未驗證。\n- Data path / role / verification / SHA / downstream exactinput:\n{outs}\n- Source data:\n{lineage}\n- Processing code: `{PRODUCER}`；實際`data/code/chapter7_batch2_preparation.py`。\n\n## Definition for each variable\n{defs}'),code(BOOT),md('## Sample / Summary\n\n所有讀取欄位摘要；ID／日期／Boolean／時段與位置為類別，百分比分母全部非缺失，numeric SD ddof1與linear quantile。')]+datasets(files)+[md('## Assertions'),code(checks)]
 emit(DOC,cells)
 sourcecode=[]
 for rel,h in val['sources'].items():sourcecode.append(f"sample=checked_csv({rel!r},{h!r},nrows=10,dtype=str);print({rel!r});display(sample)")
 head=f'# README\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-03\n- **Last Modified At**: 2026-12-03\n\n## What does this file do?\n\n記錄實際producer的ModeA saved-output review，不重跑已完成資料。原S0事件以record_id＋source_year一對一配對、原hour左閉右開T5、原intersection_valid分I/O/U、日期週一五與六日分類；建完整731×456，無事件補合法count0；依日期／年度及里加總，合併原人口道路。核對8個原daily欄及A8位置分母；不覆寫原層、不做GIS、不新增假日來源。\n\n## What does this file take?\n{lineage}\n\n## What does this file output?\n{outs}\n\n四表各有獨立key/schema及共同文件`{DOC}`；finding只讀exact pooled／annual processed輸入。daily與事件mapping供7.7交接，未抽bootstrap。CSV17位有效數，daily gzip mtime0，重開核對。原producer exclusive-create與完成guard防重做；ModeB須隔離副本另授權，本輪未完整驗證。'
 cells=[md(head),code(BOOT),code('\n'.join(sourcecode)),md('## 實際已保存輸出與完整摘要')]+datasets(files)+[md('## Assertions'),code(checks),md('## 實際驗證紀錄'),code(f"display(checked_json({(A/'chapter7_temporal_data_validation.json').relative_to(ROOT).as_posix()!r},{sha(A/'chapter7_temporal_data_validation.json')!r}))")];emit(PRODUCER,cells)

if __name__=='__main__':docs();build()
