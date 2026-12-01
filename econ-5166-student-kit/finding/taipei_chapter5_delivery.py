"""Reviewable Chapter5 figures, notebooks, gates and reports; no model fitting."""
from pathlib import Path
import json,sys,ast,re,os
import numpy as np,pandas as pd
os.environ.setdefault('MPLCONFIGDIR',str(Path(__file__).resolve().parents[1]/'data/temp/chapter5_overnight/mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import nbformat
import taipei_chapter5_execution_control as c
import taipei_chapter5_batch_support as s
R=c.ROOT;COLORS=['#4477AA','#EE6677','#228833'];FIGS={}
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10,'figure.dpi':130,'savefig.dpi':150})
TITLES={54:'Accident Burden Comparison',55:'External Comparison Robustness',56:'External Profiles & Research Findings'}
STEMS={54:'taipei_accident_burden_comparison',55:'taipei_external_comparison_robustness',56:'taipei_external_profiles_research_findings'}
ZH={54:'觀測事故負擔比較',55:'外部比較有限穩健性',56:'外部輪廓與研究發現整合'}
SHORT={v:t for v,t in zip(c.V,['人口密度','高齡比例','幼年比例','道路密度','主要道路比例','住宅觀測','商業觀測','工業觀測','教育觀測','公園綠地觀測','號誌位置密度','行穿面積比例','註記路寬','MRT500m覆蓋','MRT入口密度','事故數','受傷觀測總數','每有效事故受傷數','每年每km²事故數'])}
UNITS={v:('人/km²' if v=='population_density' else 'km/km²' if v=='osm_road_density' else 'm' if v=='median_annotated_road_width' else '位置/km²' if v=='observed_signal_location_density' else '入口/km²' if v=='mrt_entrance_density' else '件' if v==c.C4[0] else '人次' if v==c.C4[1] else '人次/有效事故' if v==c.C4[2] else '件/年/km²' if v==c.C4[3] else '%') for v in c.V}
def scale(v):return 100 if UNITS[v]=='%' else 1
def readcsv(unit,name):return s.readcsv(R/c.ASSETS[unit]/name)
def figsave(unit,num,name,fig,title,source):
 fig.suptitle(title,fontsize=13);fig.tight_layout(rect=[0,.025,1,.94]);fig.text(.01,.005,'等里描述；無 iid p/CI；固定標籤。來源／限制詳Notebook與機器表。',fontsize=8)
 p=R/c.ASSETS[unit]/f'{num:02d}-{name}.png';fig.savefig(p,bbox_inches='tight');plt.close(fig)
 row={'path':p.relative_to(R).as_posix(),'title':title,'sha256':c.sha(p),'source':source,'actual_research_data':True,'newly_rendered':True};FIGS.setdefault(unit,[]).append(row)
def heat(ax,data,cols,rows,title,lim=None):
 a=np.array(data,float);mx=lim or max(np.nanmax(abs(a)),.01);im=ax.imshow(a,cmap='RdBu_r',vmin=-mx,vmax=mx,aspect='auto');ax.set_xticks(range(len(cols)),cols,rotation=25,ha='right');ax.set_yticks(range(len(rows)),rows);ax.set_title(title)
 if a.size<=100:
  for (i,j),v in np.ndenumerate(a):
   if np.isfinite(v):ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=8)
 return im
def plot54():
 u=54;d=readcsv(u,'unit54_analytical_dataset.csv');e=readcsv(u,'pairwise_effect_sizes.csv');st=readcsv(u,'descriptive_statistics.csv');ag=readcsv(u,'group_aggregates.csv');FIGS[u]=[]
 for i,v in enumerate(c.C4,1):
  f,ax=plt.subplots(1,2,figsize=(11,4));groups=[d.loc[d.primary_label.eq(k),v].dropna().to_numpy() for k in range(3)];box=ax[0].boxplot(groups,tick_labels=['原0','原1','原2'],patch_artist=True,showmeans=True)
  for b,col in zip(box['boxes'],COLORS):b.set_facecolor(col);b.set_alpha(.4)
  ax[0].set_ylabel(UNITS[v]);ax[0].set_title('原始尺度；保留極端值、均數與中位')
  for k,x in enumerate(groups):x=np.sort(x);ax[1].step(x,np.arange(1,len(x)+1)/len(x),where='post',label=f'原{k} N={len(x)}',color=COLORS[k])
  ax[1].legend();ax[1].set_xlabel(UNITS[v]);ax[1].set_ylabel('ECDF');figsave(u,i,'burden-'+str(i),f,SHORT[v]+'：群內異質與重疊完整呈現','unit54_analytical_dataset.csv')
 f,ax=plt.subplots(figsize=(10,5));a=e[e.model.eq('primary')].pivot(index='variable',columns='comparison',values='signed_smd').reindex(c.C4);heat(ax,a,['0−1','0−2','1−2'],[SHORT[x] for x in c.C4],'完整12組 signed SMD，零中心對稱');figsave(u,5,'signed-SMD',f,'事故數與受傷總數較分離；平均每事故受傷數差較小','pairwise_effect_sizes.csv')
 f,ax=plt.subplots(1,2,figsize=(11,4));a=ag[ag.model.eq('primary')]
 for j,cols in enumerate([['village_share','accident_share','injuries_share','area_share'],['aggregate_injuries_per_valid_accident','equal_village_mean_injuries']]):
  for k,(_,row) in enumerate(a.iterrows()):ax[j].bar(np.arange(len(cols))+k*.24,[row[x] for x in cols],width=.24,label=f'原{k}',color=COLORS[k])
  ax[j].set_xticks(np.arange(len(cols))+.24,cols,rotation=20,ha='right');ax[j].legend()
 figsave(u,6,'aggregate-and-share',f,'群總量占比與等里／事故聚合比率回答不同問題','group_aggregates.csv')
 f,ax=plt.subplots(1,2,figsize=(11,4));a=ag[ag.model.eq('primary')];ax[0].bar(a.cluster,a.equal_village_mean_density,color=COLORS);ax[1].bar(a.cluster,a.aggregate_annual_accidents_per_km2,color=COLORS)
 ax[0].set_title('等里年化密度平均');ax[1].set_title('群事故總數 / (2×群總面積)')
 for x in ax:x.set_xlabel('原群ID');x.set_ylabel('件/年/km²')
 figsave(u,7,'density-estimands',f,'面積異質使等里密度平均與聚合密度不同；均非暴露校正風險','group_aggregates.csv')
 geo=s.prior.geography(R).reset_index();geo=geo.merge(d[['village_id']+c.C4],on='village_id',validate='one_to_one');f,ax=plt.subplots(2,2,figsize=(11,9))
 for a,v in zip(ax.flat,c.C4):geo.plot(column=v,ax=a,legend=True,cmap='YlOrRd',linewidth=.08,edgecolor='white',missing_kwds={'color':'lightgrey','hatch':'xx'});a.set_title(SHORT[v]+' '+UNITS[v]);a.set_axis_off()
 figsave(u,8,'four-burden-maps',f,'2024–2025觀測負擔：固定456里／EPSG3826；非風險圖','unit54_analytical_dataset.csv; original fixed geography')
 f,ax=plt.subplots(figsize=(10,4));dd=readcsv(u,'district_burden_diagnostics.csv');a=dd[dd.variable.eq(c.C4[0])];ax.bar(a.district,a.observed_sum,color='#4477AA');ax.tick_params(axis='x',rotation=35);ax.set_ylabel('觀測事故總數');figsave(u,9,'district-burden',f,'十二區觀測總量：地理構成可能共同反映群差','district_burden_diagnostics.csv')
 f,ax=plt.subplots(1,2,figsize=(11,4));mm=readcsv(u,'spatial_diagnostics.csv');ax[0].barh([SHORT[v] for v in mm.variable],mm.moran_i);ax[0].set_xlabel('描述 Moran I；Queen active453');a=e[e.model.eq('comparison')];ax[1].barh([SHORT[v] for v in a.variable],a.signed_smd);ax[1].axvline(0,color='black');ax[1].set_xlabel('M04 高1−低0 signed SMD');figsave(u,10,'spatial-M04',f,'空間相依與路口導向對照：不調整混雜、不替換主模型','spatial_diagnostics.csv;pairwise_effect_sizes.csv')
 roles=c.read(R/c.ASSETS[u]/'representative_village_burden_profiles.json')['roles'];vals=[[x['burden'][v] for v in c.C4] for x in roles];arr=np.array(vals);arr=(arr-d[c.C4].mean().to_numpy())/d[c.C4].std(ddof=1).to_numpy();f,ax=plt.subplots(figsize=(10,6));heat(ax,arr,[SHORT[v] for v in c.C4],[x['village']+'/'+x['case_type'] for x in roles],'相對全市SD；原七里九角色未重選');figsave(u,11,'fixed-cases',f,'既定代表與邊界里可不符合群平均','representative_village_burden_profiles.json')
 f,ax=plt.subplots(figsize=(11,4));ax.axis('off');ax.text(.02,.9,'H5-5：三群觀測事故負擔是否不同？',fontsize=15);ax.text(.02,.67,'完整12＋4比較；事故數／受傷總數、平均每事故受傷數、年化面積密度分開。',fontsize=12);ax.text(.02,.4,'A與C同事故來源；四C指標數學相關；群總量受到群里數及面積影響。',fontsize=12);ax.text(.02,.12,'部分描述差異 → 5.5檢查地理／可靠性／S1／R20；Finding06仍候選。',fontsize=12);figsave(u,12,'hypothesis-evidence',f,'負擔證據不等於事故風險、因果或獨立外部驗證','hypothesis_evidence_registry.json; all16 comparisons')
 c.save(u,'figure_manifest.json',{'figures':FIGS[u],'count':len(FIGS[u])});return FIGS[u]
def mdtable(df,cols=None):
 if cols is not None:df=df[cols]
 def fmt(v):
  if v is None or (isinstance(v,float) and not np.isfinite(v)):return 'NA'
  if isinstance(v,(int,np.integer)):return str(v)
  if isinstance(v,(float,np.floating)):return f'{v:,.6f}'.rstrip('0').rstrip('.')
  return str(v).replace('|','／').replace('\n',' ')
 return '| '+' | '.join(map(str,df.columns))+' |\n| '+' | '.join(['---']*len(df.columns))+' |\n'+'\n'.join('| '+' | '.join(fmt(v) for v in row)+' |' for row in df.itertuples(index=False,name=None))
def notebook(unit,sections,main_dataset='unit54_analytical_dataset.csv'):
 out=R/c.ASSETS[unit];stem=STEMS[unit];figs=c.read(out/'figure_manifest.json')['figures'];summary=c.read(out/'analysis_variable_summary.json')
 inputs={p.relative_to(R).as_posix():c.sha(p) for p in out.glob('*') if p.suffix in ['.csv','.json'] and p.name not in ['notebook_input_bindings.json','notebook_execution_validation.json','delivery_manifest.json','technical_acceptance_gate.json']}
 c.save(unit,'notebook_input_bindings.json',{'inputs':inputs,'raw_inputs':'Original files pinned in master protected registry; no new source','model_fingerprints':c.FP})
 bg=f'''# Background

- **Author**: 詹明翰、謝子詮、曾翊涵（共同作者；個別人工貢獻待確認，Codex協助技術）
- **Created At**: 2026-12-01
- **Research Motivation and Context (why are we interested in the findings?)**: 固定事故描述分類的{ZH[unit]}；依已凍結Chapter5方法與主批次逐單元技術閘門執行。
- **Main Findings and Takeaways**: 詳下方實際研究表與圖；有限母體描述、重疊、地理與資料品質反證並列，無iid推論或因果結論。
- **Future Direction**: 本單元技術結果供下一授權階段與Final Review；Findings05/06與Chapter5最終人工驗收Pending，Chapter6未授權。
'''
 setup=f'''# Load packages here
from pathlib import Path
import sys,json,hashlib
import numpy as np,pandas as pd
from IPython.display import display,Image,Markdown
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists())
sys.path.insert(0,str(ROOT/'finding'))
import taipei_population_road_network_comparison_support as previous
previous.block_fitting()
OUT=ROOT/{str(c.ASSETS[unit]).replace(chr(92),'/')!r}
def data(name):return json.loads((OUT/name).read_text('utf8'))
def table(title,frame):display(Markdown('### '+title));display(frame)
for rel,expected in data('notebook_input_bindings.json')['inputs'].items():
    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==expected,rel
print('固定輸入hash核對；模型／Scaler fit均阻擋。')
'''
 load=f'''# Load input data here and print the actual first ten observations.
df=pd.read_csv(OUT/{main_dataset!r},dtype={{'village_id':str}})
assert df.village_id.is_unique and len(df)==456
table('實際前十筆：固定456里，保留逐變數資格與原標籤',df.head(10))
'''
 summ="""# Complete summary of every used input variable; categorical denominator is nonmissing N.
summary=data('analysis_variable_summary.json')
table('全部數值／類別變數摘要，SD ddof1、linear quantile、類別前10值及有效分母',pd.DataFrame(summary['variables']))
print('NA與0分開；群ID為類別。完整摘要亦保存於JSON，不以節錄替代。')
"""
 cells=[nbformat.v4.new_markdown_cell(bg),nbformat.v4.new_code_cell(setup),nbformat.v4.new_code_cell(load),nbformat.v4.new_code_cell(summ),nbformat.v4.new_markdown_cell('### The actual analysis starts below\n\n固定有限里母體、等里與逐變數有效N；所有比較原方向、無iid p/CI。')]
 for title,prose,filename in sections:
  cells.append(nbformat.v4.new_markdown_cell('## '+title+'\n\n'+prose))
  if filename:
   code=f"table({title!r},pd.read_csv(OUT/{filename!r}))" if filename.endswith('.csv') else f"display(data({filename!r}))"
   cells.append(nbformat.v4.new_code_cell(code))
 if unit==54:
  cells.append(nbformat.v4.new_code_cell("""# Actual independent notebook recalculation from loaded village values.
rows=[]
for v in ['observed_accident_count','injuries_observed_sum','mean_injuries_per_accident','mean_annual_observed_accidents_per_fixed_km2']:
    for model,pairs in [('primary',[(0,1),(0,2),(1,2)]),('comparison',[(1,0)])]:
        for a,b in pairs:
            x=df.loc[df[model+'_label'].eq(a)&df['eligible_'+v],v].dropna().to_numpy()
            y=df.loc[df[model+'_label'].eq(b)&df['eligible_'+v],v].dropna().to_numpy()
            pooled=np.sqrt(((len(x)-1)*np.var(x,ddof=1)+(len(y)-1)*np.var(y,ddof=1))/(len(x)+len(y)-2))
            rows.append((model,v,str(a)+'-'+str(b),(np.mean(x)-np.mean(y))/pooled))
saved=pd.read_csv(OUT/'pairwise_effect_sizes.csv')
assert np.allclose([r[3] for r in rows],saved.set_index(['model','variable','comparison']).loc[[r[:3] for r in rows],'signed_smd'])
assert np.allclose(df.mean_injuries_per_accident,df.injuries_observed_sum/df.injuries_valid_accident_count)
assert np.allclose(df.mean_annual_observed_accidents_per_fixed_km2,df.observed_accident_count/(2*df.fixed_village_area_km2))
print('Notebook實際重算16個SMD與兩個分母公式通過。')
"""))
 for f in figs:
  p=Path(f['path']);cells.append(nbformat.v4.new_markdown_cell('### '+f['title']+'\n\n數值來源：'+str(f['source'])+'；原ID與尺度保持。'));cells.append(nbformat.v4.new_code_cell(f"display(Image(filename=str(ROOT/{p.as_posix()!r})))"))
 cells.append(nbformat.v4.new_markdown_cell('## 限制、重現與停止點\n\n'+'\n\n'.join(s.LIMITS)+'\n\n原固定ZIP與來源授權依賴保留；ModeA，FullModeB及跨機器未驗證。學生人工工作、教授／全組驗收未確認；沒有Git寫入。'))
 for cell in cells:
  if cell.cell_type=='code':ast.parse(cell.source)
 nb=nbformat.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'}});nbformat.write(nb,R/'finding'/f'{stem}.ipynb')
 c.checkpoint(unit,'notebook_built','Figures and AST checked notebook built','Clean existing kernel execution then gate')
def notebook54():
 sections=[('1. 研究問題與固定模型','原M03三群與M04路口導向對照，四C沒有參與分群。','execution_summary.json'),('2. 資料來源、資格與品質','傷亡來源口徑與有效分母分開；缺失不是零。','variable_registry.json'),('3. 年度與Pooled分子分母','2024、2025逐里加總；pooled比率非年度比例平均。','annual_pooled_reconciliation.json'),('4. 四項完整描述統計','保留SD/IQR/P5/P95/min/max及零、missing。','descriptive_statistics.csv'),('5. 完整12＋4效果量','固定原方向；不按效果挑報告。','pairwise_effect_sizes.csv'),('6. 群總量與聚合比率','群里數、事故、受傷與面積占比；等里與加總分母不同。','group_aggregates.csv'),('7. 分布與空間','原Queen誘導圖，isolates保留骨架，無p值。','spatial_diagnostics.csv'),('8. 十二區地理組成','描述地理構成，未控制混雜。','district_burden_diagnostics.csv'),('9. 死亡測量限制','兩死亡口徑不相加；來源時間窗未確認，不建立新推論家族。','mortality_measurement_audit.csv'),('10. 既定代表／邊界里','七里九角色沿5.1，不按C值重選。','representative_village_burden_profiles.json'),('11. H5-5','原非方向性問題；A/C同事故來源、四指標非獨立證據。','hypothesis_evidence_registry.json'),('12. Finding06候選','待5.5及5.6處置，approved=False。','research_finding_06_candidate.json'),('13. 獨立驗證','由原C年度／Pooled與獨立公式核對，非重叫分析函數。','independent_verification.json'),('14. 5.5交接','技術閘門通過後自動續行；最終人工審查保留。','unit55_handoff.json')]
 notebook(54,sections)
def runner():
 code='''from pathlib import Path
import os,sys,asyncio,time
root=Path(__file__).resolve().parents[3];unit=int(sys.argv[1]);temp=root/'data/temp/chapter5_overnight'
for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','jupyterconfig'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
 p=temp/sub;p.mkdir(exist_ok=True,parents=True);os.environ[key]=str(p)
os.environ['JUPYTER_PATH']=str(root/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1';os.environ['PYTHONIOENCODING']='utf8';os.environ['JUPYTER_PLATFORM_DIRS']='1'
if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
import nbformat
from nbclient import NotebookClient
sys.path.insert(0,str(root/'finding'));import taipei_chapter5_execution_control as c
stems={54:'taipei_accident_burden_comparison',55:'taipei_external_comparison_robustness',56:'taipei_external_profiles_research_findings'}
p=root/'finding'/(stems[unit]+'.ipynb');nb=nbformat.read(p,as_version=4)
for cell in nb.cells:
 if cell.cell_type=='code':cell.outputs=[];cell.execution_count=None
start=time.time();NotebookClient(nb,timeout=900,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(root)}}).execute()
errors=[o for cell in nb.cells if cell.cell_type=='code' for o in cell.outputs if o.output_type=='error'];images=sum('image/png' in o.get('data',{}) for cell in nb.cells if cell.cell_type=='code' for o in cell.outputs)
assert not errors;expected=len(c.read(root/c.ASSETS[unit]/'figure_manifest.json')['figures']);assert images==expected,(images,expected)
nbformat.write(nb,p);c.save(unit,'notebook_execution_validation.json',{'clean_kernel':True,'kernel':'DSSI Urban Crash','code_cells':sum(cell.cell_type=='code' for cell in nb.cells),'embedded_PNG':images,'errors':len(errors),'model_fit_calls':0,'seconds':time.time()-start,'notebook_sha256':c.sha(p),'execution':'Existing kernel Windows ACL workflow; no package installation'})
c.checkpoint(unit,'notebook_executed','Clean kernel completed','Technical gate and freeze',[p,root/c.ASSETS[unit]/'notebook_execution_validation.json'])
print('Clean kernel',unit,'passed',images,'images',round(time.time()-start,1),'sec')
'''
 (R/'data/temp/chapter5_overnight/run_notebook.py').write_text(code,encoding='utf8')
def gate(unit,evidence):
 out=R/c.ASSETS[unit];receipt=c.read(out/'notebook_execution_validation.json');verification=c.read(out/'independent_verification.json');assert receipt['errors']==0 and receipt['clean_kernel'] and verification['pass'];assert c.sha(R/'finding'/(STEMS[unit]+'.ipynb'))==receipt['notebook_sha256'];n=c.verify_protected()
 prompt=Path('C:/Users/user/.codex/attachments/ebb2b8c4-5454-4b51-8711-006b176c62e1/Pasted text.txt').read_text('utf8');titles=re.findall(r'G'+str(unit)+r'-(\d+)\s+([^\n]+)',prompt);assert len(titles)=={54:15,55:22,56:25}[unit]
 assert len(evidence)==len(titles);rows=[{'criterion':'G'+str(unit)+'-'+num,'condition':title.strip(),'status':'Pass','evidence':ev} for (num,title),ev in zip(titles,evidence)]
 c.save(unit,'technical_acceptance_gate.json',{'technical_pass':True,'criteria':rows,'protected_file_count':n,'human_research_approval':False,'teacher_whole_team_acceptance':'unconfirmed','final_finding05_06_approved':False})
 files=[p for p in out.glob('*') if p.is_file() and p.name!='delivery_manifest.json'];files+=[R/'finding'/(STEMS[unit]+'.ipynb')]
 c.save(unit,'delivery_manifest.json',{'files':[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':c.sha(p)} for p in sorted(files)],'excluded':['this manifest','completion report','mutable PROJECT','shared batch code covered in final master manifest'],'model_fit_calls':0,'source_licensing_dependencies_retained':True})
 files+=[out/'delivery_manifest.json'];return files
def report54():
 u=54;out=R/c.ASSETS[u];st=readcsv(u,'descriptive_statistics.csv');ef=readcsv(u,'pairwise_effect_sizes.csv');agg=readcsv(u,'group_aggregates.csv');rec=c.read(out/'annual_pooled_reconciliation.json');nb=c.read(out/'notebook_execution_validation.json');g=c.read(out/'technical_acceptance_gate.json')
 text=f'''# Unit5.4 — Accident Burden Comparison Completion Report

2026-12-01；繁體中文；Mode A。

**固定456里、四項C、12主＋4對照比較完成，零模型擬合。** 2024/2025事故共{rec['pooled_accidents']:,}件，受傷觀測總數{rec['pooled_injuries']:,.0f}人次，有效受傷分母{rec['pooled_valid_injury_accidents']:,}件。群1事故數與年化面積密度等里平均較高；平均每事故受傷數差較有限，完整重疊及反證保留。

本次主批次明示授權5.4→技術Gate54→5.5→Gate55→5.6→FinalReview。接受5.3A技術與限制；原B2不改、B/C擴充暫緩。主M03原0/1/2=161/132/163，對照M04低0=177、高1=279，原模型／labels／名稱不變。GMM僅OptionC診斷。Finding06僅候選，Findings01–04原核准保持；最終人工驗收Pending。

依AGENTS、FINDING-RULES、PROJECT、stat-analysis/data-preparation/maintain-project-context與教師Notebook格式。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任；三共同作者保留。Codex協助程式／統計／圖／驗證，個別人工工作及教授全組驗收尚待確認。

方法凍結於C研究值讀取前；689歷史expected及1,056起始前序檔保護。固定有限里母體、逐變數資格、等里、ddof1、linear quantile、pooledSD signedSMD、固定0−1/0−2/1−2及M04高1−低0。無iid p值／CI／檢定、迴歸、相關、因果、GMM外部或模型擬合。傷亡有效分母、來源缺失／部分涵蓋與兩個死亡口徑分開；死亡不相加且無新增成對家族。

## 年度與Pooled

{mdtable(pd.DataFrame(rec['annual_totals']))}

逐里分子、受傷有效／缺失分母及兩死亡來源加總核對。mean injuries = J/有效事故N；面積年化密度=N/(2×固定km²)。不是年度比例平均、人口風險或暴露校正率。原C source annual/pooled經獨立核對，事故第一當事人選取與非官方唯一事故ID等原來源限制保持。

## 完整描述統計

{mdtable(st)}

## 全部16組比較

{mdtable(ef)}

## 群總量與聚合

{mdtable(agg)}

群事故／受傷總量受到里數影響，密度也受面積影響；聚合J/Σ有效N與等里mean(J/N)是不同目標。M04分類目的不同，不硬對齊三群，不依其效果重選主模型。A與C同事故資料，四指標數學相關，不是四次獨立驗證。

## 空間、案例與假說

{mdtable(readcsv(u,'spatial_diagnostics.csv'))}

原Queen誘導圖active453、三孤立仍在456骨架；無置換或p值，不代表空間控制。12區總量及各變數摘要、七里九角色與完整C值另見機器成果。H5-5原非方向性文字保留；觀測差異與重疊同列，5.5可靠性／地理／S1／R20後才整合。Finding06為候選，非自動採用。

## 執行與驗證

乾淨DSSI Urban Crash kernel {nb['code_cells']} code cells、{nb['embedded_PNG']} PNG、0error；Notebook實際重算16SMD及分母公式。獨立程序直接原C annual/pooled、原labels、另寫sum/SD/quantile/ECDF/bin/Moran鄰居迴圈核對；24人工情境及授權負向測試。全部15技術閘門通過，前序未改，fit0。12研究圖完整，非示意；分布保留極端值。技術通過不等於人工作業或教授全組驗收。

{mdtable(pd.DataFrame(g['criteria']))}

## 交付與停止規則

[正式Notebook](../finding/{STEMS[u]}.ipynb)；[完整manifest](../{c.ASSETS[u].as_posix()}/delivery_manifest.json)。manifest SHA `{c.sha(out/'delivery_manifest.json')}`。原固定ZIP與授權依賴保留，FullModeB及跨機器未驗證。Git main/HEAD/cache維持c0a59f45f34db5063d17086596824d15761fbcee，stage空，無Git寫入或新遠端證據。

Gate54後正式成果凍結，再續行已授權5.5；最終停5.6 FinalReview，不進Chapter6。
'''
 p=R/'report/taipei-accident-burden-comparison-completion.md';p.write_text(text,encoding='utf8');return p
def finish54():
 evidence=['689歷史expected與模型內容指紋、原labels/names核對','CSV456唯一10碼ID，one-to-one合併','四C來源Registry與資格／分母／單位','逐里年度分子分母加總、J/validN及N/(2A)核對','pairwise16行，primary12/comparison4','獨立sampleSD/linear quantile/pooledSMD全部核對','五群聚合、有效N與J/ΣN及N/(2ΣA)','12研究圖、4ECDF/box、4Moran及12區','原H5-5／全比較／Finding06候選','A/C同來源與四C數學依存明示','clean kernel receipt＋independent_verification24人工情境','protected registry逐檔核對','fit guard，execution_summary fit0','無GMM外部/推論/Chapter6/新來源/Git寫入','unit55_handoff與checkpoint完成']
 files=gate(54,evidence);rep=report54();files.append(rep);c.freeze_unit(54,files);print('Gate54 passed, frozen',len(files),'files;Unit55 authorized')
def plot55():
 u=55;FIGS[u]=[];out=R/c.ASSETS[u];e=readcsv(u,'sensitivity_effect_sizes.csv');base=readcsv(u,'baseline_effect_sizes.csv');ret=readcsv(u,'sample_retention.csv');inv=readcsv(u,'experiment_inventory.csv');cl=readcsv(u,'claim_robustness_assessment.csv');ld=readcsv(u,'leave_one_district_out_summary.csv');wd=readcsv(u,'within_district_summary.csv')
 f,ax=plt.subplots(figsize=(11,5));a=inv.groupby('family',sort=False).agg(registry_rows=('planned_rows','sum'),actual_cases=('case_count','sum'));ax.barh(a.index,a.registry_rows,label='事前規格列');ax.barh(a.index,a.actual_cases,left=a.registry_rows,alpha=.4,label='展開case（非獨立實驗）');ax.legend();figsave(u,1,'frozen-inventory',f,'34列事前規格：逐項完成；不做多因子交叉搜尋','experiment_inventory.csv')
 f,ax=plt.subplots(figsize=(11,4));a=ret[ret.variable.eq('population_density')&ret.family.isin(['classification_reliability','low_count'])].copy();ax.bar(range(len(a)),a.retained_total,color=[COLORS[0] if m=='primary' else COLORS[1] for m in a.model]);ax.set_xticks(range(len(a)),a.experiment_id+' / '+a.model,rotation=45,ha='right');ax.set_ylabel('保留里數（原456）');figsave(u,2,'sample-retention',f,'各模型使用自己的原可靠性指標與最小A1有效分母','sample_retention.csv;original saved thresholds/flags')
 def deltaheat(number,family,title):
  x=e[e.family.eq(family)];f,ax=plt.subplots(figsize=(10,7));p=x.groupby(['variable','model','comparison']).delta_smd.agg(lambda z:z.abs().max()).unstack(['model','comparison']).reindex(c.V);heat(ax,p,[str(t[0])+'/'+t[1] for t in p.columns],[SHORT[v] for v in c.V],'各對比最大 |ΔSMD|；不是通過率');figsave(u,number,family,f,title,'sensitivity_effect_sizes.csv; all comparisons in this family')
 deltaheat(3,'classification_reliability','可靠性四規格：全19變數、兩模型均保留小差與反證')
 deltaheat(4,'low_count','T5/T10固定原labels：只改原最小有效分母樣本，不用事故總數代替')
 f,ax=plt.subplots(1,2,figsize=(15,7));x=e[e.family.eq('district_leaveout')]
 for a,m in zip(ax,s.MIDS):
  p=x[x.model.eq(m)].groupby(['variable','district']).delta_smd.agg(lambda z:z.abs().max()).unstack().reindex(c.V);heat(a,p,list(p.columns),[SHORT[v] for v in c.V],m+'：各區排除後最大 |ΔSMD|')
 figsave(u,5,'all-twelve-LODO',f,'完整12區逐區排除；不是空間控制或信賴區間','sensitivity_effect_sizes.csv; all12 LODO')
 f,ax=plt.subplots(figsize=(11,7));p=ld.pivot(index='variable',columns=['model','comparison'],values='max_absolute_delta').reindex(c.V);heat(ax,p,[str(t[0])+'/'+t[1] for t in p.columns],[SHORT[v] for v in c.V],'完整76對比的LODO最大 |ΔSMD|');figsave(u,6,'LODO-ranges',f,'影響區、最小／最大／中位與方向數均保存；不挑單一地區講故事','leave_one_district_out_summary.csv')
 f,ax=plt.subplots(1,2,figsize=(14,7));p=wd.pivot(index='variable',columns=['model','comparison'],values='common_support_districts').reindex(c.V);q=wd.pivot(index='variable',columns=['model','comparison'],values='opposite_direction_districts').reindex(c.V);heat(ax[0],p,[str(t[0])+'/'+t[1] for t in p.columns],[SHORT[v] for v in c.V],'各群有效N≥5的共同支持區數',12);heat(ax[1],q,[str(t[0])+'/'+t[1] for t in q.columns],[SHORT[v] for v in c.V],'其中與全市均差方向不同的區數',12);figsave(u,7,'within-district',f,'區內方向異質：支持區不足保留NA；不是固定效果模型或獨立試驗','within_district_summary.csv')
 al=c.read(out/'S1_alignment_verification.json')['alignments'];f,ax=plt.subplots(figsize=(11,4));ax.bar(range(4),[x['agreement'] for x in al],color=[COLORS[0]]*2+[COLORS[1]]*2);ax.set_xticks(range(4),[x['experiment'] for x in al],rotation=20,ha='right');ax.set_ylim(.8,1);ax.set_ylabel('已存S1 aligned labels與原S0一致比例');figsave(u,8,'S1-alignment',f,'只讀4.5既有S1 labels與正重疊mapping；沒有新擬合或重新對齊','S1_alignment_verification.json')
 deltaheat(9,'spatial_matching','S1分開量測、標籤與聯合變動；matched-sample S0另完整保存')
 x=e[e.family.eq('R20')];f,ax=plt.subplots(figsize=(12,5));ax.barh(x.model+'/'+x.variable.map(SHORT)+'/'+x.comparison,x.delta_smd);ax.axvline(0,color='black');ax.set_xlabel('Alternative−original signed SMD');figsave(u,10,'R20-effect-deltas',f,'R20只排除10件明確True，418件Unknown保留；不使用移除數當保留數','R20_measurement_contract.json;sensitivity_effect_sizes.csv')
 deltaheat(11,'extreme_values','原全市逐變數P1–P99保留平手；不永久刪里或截尾')
 x=e[e.family.eq('zoning_coverage')&e.model.eq('primary')];f,ax=plt.subplots(2,3,figsize=(14,8))
 for a,v in zip(ax.flat,s.Z):
  for pair in ['0-1','0-2','1-2']:
   vv=x[(x.variable==v)&(x.comparison==pair)].sort_values('experiment_id');a.plot([50,70,80,90],vv.signed_smd,marker='o',label=pair)
  a.axhline(0,color='black',lw=.5);a.set_title(SHORT[v]);a.set_xlabel('原辨識覆蓋門檻%');a.set_ylabel('signed SMD');a.legend()
 ax.flat[-1].axis('off');ax.flat[-1].text(0,.8,'同樣本原L/U另計；\n觀測SMD變大不等於方向已辨識。\n95/99僅品質計數，未增加效果規格。');figsave(u,12,'coverage-effects',f,'覆蓋率篩選改變研究樣本與觀測分區差，不能當改善後全市結果','sensitivity_effect_sizes.csv;coverage_quality_counts.json')
 b=readcsv(u,'zoning_sensitivity_identification_bounds.csv');x=b[b.experiment_id.str.startswith('coverage')];f,ax=plt.subplots(figsize=(11,5))
 for m,col in [('primary',COLORS[0]),('comparison',COLORS[1])]:
  a=x[x.model.eq(m)].copy();a['threshold']=a.experiment_id.str.extract(r'coverage(\d+)').astype(int);g=a.groupby('threshold').width;ax.plot(g.mean().index,g.mean()*100,marker='o',color=col,label=m+' mean20-family width')
 ax.legend();ax.set_xlabel('原覆蓋率門檻%');ax.set_ylabel('各固定對比的平均辨識界限寬pp');figsave(u,13,'coverage-bounds',f,'界限隨樣本改變：完整每變數每對比L/U保存；非CI、未插補Q','zoning_sensitivity_identification_bounds.csv')
 mo=readcsv(u,'spatial_weight_diagnostics.csv');p=mo.pivot(index='variable',columns='weight',values='moran_i').reindex(c.V)[['Queen','KNN4','KNN8']];f,ax=plt.subplots(figsize=(10,7));heat(ax,p,list(p.columns),[SHORT[v] for v in c.V],'描述性 Moran I；原圖、有效誘導子圖、active mean');figsave(u,14,'spatial-weights',f,'三個既有權重均不提供空間穩健推論；沒有權重搜尋','spatial_weight_diagnostics.csv')
 x=cl[cl.claim.isin(list('ABCDEG'))].copy();f,ax=plt.subplots(figsize=(12,11));y=np.arange(len(x));ax.barh(y,x.within_same_direction,label='區內同全市方向',color=COLORS[0]);ax.barh(y,x.within_opposite_direction,left=x.within_same_direction,label='區內不同方向',color=COLORS[1]);ax.set_yticks(y,x.claim+'/'+x.variable.map(SHORT)+'/'+x.comparison,fontsize=8);ax.legend();ax.set_xlabel('共同支持行政區數；不是成功率');figsave(u,15,'claims-and-geography',f,'全市規格一致與區內異質可以並存；研究主張須附地理限制','claim_robustness_assessment.csv')
 width=readcsv(u,'road_width_quality.csv');f,ax=plt.subplots(1,2,figsize=(11,4));ax[0].hist(width.annotated_road_width_sample_count,bins=20,color=COLORS[0]);ax[0].set_xlabel('每里原已註記樣本數');ax[0].set_ylabel('里數');ax[1].axis('off');missing=width[~width.eligible_median_annotated_road_width];ax[1].text(0,.9,'有效453里；三缺失保持NA\n'+ '\n'.join(missing.standard_village_name)+'\n\n沒有原核准的額外樣本數門檻；\n不事後發明覆蓋率篩選。',va='top',fontsize=12);figsave(u,16,'width-quality',f,'路寬只代表已註記樣本；三缺失與來源時點限制保持','road_width_quality.csv;road_width_quality_contract.json')
 c.save(u,'figure_manifest.json',{'figures':FIGS[u],'count':len(FIGS[u])});return FIGS[u]
def notebook55():
 sections=[('1. 固定規格與授權','34列事前規格；不做多因子交叉搜尋。','execution_summary.json'),('2. 完整76基準核對','原20＋40＋16結果重算一致，不覆寫前序。','baseline_reconciliation.csv'),('3. 全19基準效果','固定主57／對照19，不以最大SMD選模。','baseline_effect_sizes.csv'),('4. 實驗覆蓋','規格列、展開case及diagnostics區分，不當獨立試驗。','experiment_inventory.csv'),('5. 樣本保留','各模型自己的原可靠性、逐變數有效N、原分母門檻。','sample_retention.csv'),('6. 全部效果與變化','包含262等實際未定義情境；以實際表為準。original full、matched與alternative分開。','sensitivity_effect_sizes.csv'),('7. matched baseline','同樣本原labels／原量測，隔離樣本與量測／標籤差。','matched_sample_baseline_effect_sizes.csv'),('8. LODO全12區','完整76對比的min/max/median/range及影響區；不是CI。','leave_one_district_out_summary.csv'),('9. 區內資格與異質','每變數每群N≥5；共同支持區與不同方向保留。','within_district_summary.csv'),('10. S1既有mapping','只讀原4.5正重疊mapping，無新擬合。','S1_alignment_verification.json'),('11. R20語義','移除數與保留數不同，Unknown保留。','R20_measurement_contract.json'),('12. 極端值','全市原P1/P99 linear門檻、平手保留；無永久刪除。','extreme_value_thresholds.csv'),('13. B2覆蓋與界限','原B2、同樣本L/U；95/99只品質摘要。','zoning_sensitivity_identification_bounds.csv'),('14. 路寬品質','原valid453與三NA；不新增任意品質門檻。','road_width_quality_contract.json'),('15. 三個原權重','Queen/KNN4/KNN8誘導圖，孤立保留骨架，無p值。','spatial_weight_diagnostics.csv'),('16. 家族證據','不將相依規格的完成比例當研究主張強度。','family_comparison_summary.csv'),('17. 主張A–H','全市方向多一致，但區內異質與分區品質限制必須並列。','claim_robustness_assessment.csv'),('18. Findings05/06','維持候選，無人工採用。','research_finding_05_06_robustness_review.json'),('19. 獨立驗證','全部mask／替代labels與C值、SMD／bounds／Moran另式核對。','independent_verification.json'),('20. 5.6交接','Gate55通過才續行。Chapter6仍False。','unit56_handoff.json')]
 sections.insert(18,('原H5-1至H5-6','原非方向性文字與時間順序保持；支持與反對均列。','hypothesis_robustness_registry.json'))
 notebook(55,sections,'unit55_analytical_dataset.csv')
def report55():
 u=55;out=R/c.ASSETS[u];ex=c.read(out/'execution_summary.json');nb=c.read(out/'notebook_execution_validation.json');e=readcsv(u,'sensitivity_effect_sizes.csv');family=e.groupby('family',sort=False).agg(effect_rows=('signed_smd','size'),defined=('signed_smd','count'),max_abs_delta=('delta_smd',lambda x:x.abs().max()),substantive_reversals=('substantive_reversal','sum')).reset_index();claim=readcsv(u,'claim_robustness_assessment.csv');short=claim[claim.claim.isin(list('ABCDEG'))]
 text=f'''# Unit5.5 — External Comparison Robustness Completion Report

2026-12-01；繁體中文；Mode A。

**76組基準全部重算一致，34事前規格展開118個case，完成{ex['effect_rows_including_undefined']:,}行比較，{ex['undefined_effects']}行依資格保留NA；零模型擬合。** 核心人口／年齡／主要道路差在有限全市規格下方向多保持；區內異質、道路密度弱差及原B2測量限制仍影響研究解讀。不能把全市方向一致稱為控制空間混雜後成立。

本次由已通過Gate54自動續行，並非學生已人工驗收5.4。主M03/對照M04原labels、名稱及模型指紋維持。事前Protocol SHA `{c.sha(R/c.MASTER/'overnight_execution_protocol.json')}`；主0−1/0−2/1−2，對照高1−低0、等里、ddof1、linear quantile、pooledSD signedSMD。無iid推論、相關、回歸、GMM外部、資料擴充或新fit。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任，Codex完成技術協助；個別人工工作、教授全組驗收待確認。

## 基準與規格覆蓋

{mdtable(readcsv(u,'experiment_inventory.csv'))}

34列是固定研究規格，不等於34次獨立實驗；within12區及逐變數極端值展開使case數118。76=主要19×3＋對照19。全部original full、matched-sample原labels/原measurement及alternative結果另存。相同S0量測使用原全市20共用等寬bins；S1/R20以其完整替代量測全市20bins，overlap變化可能同時反映量測與bins，另保留無分箱ECDF差。未依結果改bins。

{mdtable(family)}

以上完成／方向數僅描述覆蓋，不當通過率。基準|SMD|<0.10近零與|ΔSMD|≥0.20僅事前透明解讀參考，無百分比變化門檻；實質反向要求兩端|SMD|均≥0.10。區內各變數每群N≥5，未達保留NA附原因。另將相同N規則套用區內分區差界限，避免對未符合資格的子組作界限比較。

## 研究主張與地理反證

{mdtable(short)}

status為全市有限規格的摘要，必須連同within_same/opposite欄解讀。例如主要道路兩個指定比較在共同支持的7與8區均同方向；人口密度2相對1在8區同方向，而2相對0有2個支持區反向。年齡亦非各區同型。道路密度0−2支持區4同/4異、1−2為3同/5異，不支持單一都市機制。事故1−2總數與受傷在8個支持區同向，但年化密度1−2為4同/4異。區內均差等區加總與全市等里是不同estimand，不是固定效果或混雜校正。

## 各家族完整結果與限制

可靠性使用各模型原穩定度≥.75/.90、原silhouette≥0及原bottom-decile margin IDs；T5/T10是八A1的原最小有效分母，saved4.5樣本IDs已核對，未重用其重擬labels。12區LODO全列min/max/median/range、最大|Δ|及影響區；非CI。全部S1_assignment／S1_fixed_refit labels及正重疊mapping沿原保存，分開B原量測＋替代label、C原label＋S1量測與聯合；無新fit或重新匹配。

R20只排除10件明確True，418件Unknown保留；原44,212→44,202。`r20_excluded_accident_count`是移除數，真正替代件數用`r20_retained_accident_count`；受傷用原saved排除政策sum/有效N，密度=retained/(2A)。全部16對比最大|ΔSMD|約0.00104，不誇稱排除全部潛在R20。

極端值逐變數原全市P1/P99 linear、保留平手及觀測0，不永久剔除、截尾或Winsorize。B2覆蓋50/70/80/90改變樣本，可令觀測效果明顯不同（本家族最大|ΔSMD|約1.077且存在反向），不等於正式資料品質已改善；原L/U、完整同樣本界限保留。95/99只品質計數。路寬原453有效，平等／湖山／湖田缺失保留，沒有原核准額外樣本數門檻，故不發明新篩選。

19×Queen/KNN4/KNN8=57原權重描述性Moran，原有效誘導圖、active mean及row-standardization；不搜權重、不做置換或p值。孤立里保留完整骨架。A/C同事故來源、四C數學依存，全部敏感度非獨立重複實驗。B2不可用5.3A試驗改正式值，MRT2026仍補充且晚於事故期。

## 完整LODO及區內摘要

{mdtable(readcsv(u,'leave_one_district_out_summary.csv'))}

{mdtable(readcsv(u,'within_district_summary.csv'))}

## 驗證、交付與Gate55

乾淨DSSI Urban Crash：{nb['code_cells']} code cells、{nb['embedded_PNG']}PNG、0error。獨立程序由原Final、原可靠性flags、savedS1與R20欄位另核對118case masks、全部2,652行、262NA資格、全部L/U、57Moran、76LODO及76區內摘要；24人工情境，授權負向測試。無新套件、環境或HTML。所有22技術閘門通過；Findings05/06仍候選。原始固定ZIP、授權及ModeA限制保持，FullModeB／跨機器未驗證。

{mdtable(pd.DataFrame(c.read(out/'technical_acceptance_gate.json')['criteria']))}

[正式Notebook](../finding/{STEMS[u]}.ipynb)；[完整manifest](../{c.ASSETS[u].as_posix()}/delivery_manifest.json)，SHA `{c.sha(out/'delivery_manifest.json')}`。完整76基準、2,652effects、matched表、樣本／界限／區內／家族／主張均機器可讀，未選擇性挑報。Git main/HEAD/cache維持c0a59f45f34db5063d17086596824d15761fbcee、stage空，未執行Git寫入或即時遠端核對。

Gate55凍結成果後續行5.6；教師／全組及最終研究核准Pending，Chapter6未執行。
'''
 p=R/'report/taipei-external-comparison-robustness-completion.md';p.write_text(text,encoding='utf8');return p
def finish55():
 evidence=['Gate54已凍結，protected registry逐檔一致','baseline_reconciliation76行全部原欄一致','34列registry在5.4讀C值前固定SHA','各模型自己的四可靠性規格與原flags','T5/T10原minvalidA1及4.5保存IDs一致','12區×76對比完整LODO912行','區內912行；每群N≥5，262NA附原因','S1四保存mapping/labels核對；量測/labels/joint分開','R20保存欄位、True10與Unknown418核對','19原P1/P99含平手及0；全部76對比','原B2四覆蓋門檻與同樣本L/U，95/99只計數','453valid／三NA、原註記樣本數；無新門檻','57個Queen/KNN4/KNN8描述I獨立核對','2652效果／118mask／matched與delta全核對','全76與所有case保留，無效果選規格','claimA-H逐對比及家族、LODO／區內反證完整','研究Finding05/06 approvedFalse','前序protected hashes全一致','乾淨DSSI kernel16PNG／0error receipt','independent_verification＋24人工情境','fit guard及fit_calls0','unit56_handoff＋checkpoint完成']
 files=gate(55,evidence);rep=report55();files.append(rep);c.freeze_unit(55,files);print('Gate55 passed; frozen',len(files),'files;Unit56 authorized')
def plot56():
 u=56;FIGS[u]=[];out=R/c.ASSETS[u];d=readcsv(u,'unit56_analytical_dataset.csv');mat=readcsv(u,'integrated_nineteen_variable_matrix.csv');ef=readcsv(u,'all_seventy_six_comparisons.csv');cards=c.read(out/'integrated_cluster_research_cards.json')
 f,ax=plt.subplots(figsize=(12,5));ax.axis('off');roles=[('內部事故A','8比例，既有分群／中心／距離','解釋分類；非自然群'),('核心都市環境','5 B，24月戶籍／OSM','部分人口／major差，非暴露'),('補充分區／設施','10 B，品質及年份各異','B2方向未辨識；MRT2026'),('觀測事故負擔','4 C；與A同事故來源','等里／聚合／面積密度不同'),('不確定性與穩健性','34規格、118case；GMM僅診斷','全市方向與區內異質並存')]
 tab=ax.table(cellText=roles,colLabels=['證據層','已完成範圍','解讀界限'],loc='center',cellLoc='left',colWidths=[.2,.4,.4]);tab.auto_set_font_size(False);tab.set_fontsize(11);tab.scale(1,2.5);figsave(u,1,'evidence-hierarchy',f,'五層證據分開呈現，不合成分數或宣稱四次獨立驗證','integration_source_provenance.json; all76 comparisons')
 f,ax=plt.subplots(figsize=(11,5));p=np.array([x['original_A8_profile']['equal_village_mean'] for x in cards['primary_cards']])*100;features=c.read(s.D47/'final_cluster_profiles.json')['feature_order'];heat(ax,p,[v.replace('_ratio','') for v in features],['原0','原1','原2'],'原八事故比例等里平均%；不是B/C重新分群',100);figsave(u,2,'original-A8-profiles',f,'原事故命名、raw／平滑／事故分母加權輪廓完整保留','final_cluster_profiles.json; integrated_cluster_research_cards.json')
 f,ax=plt.subplots(figsize=(11,8));p=[]
 for v in c.V:
  mu=d.loc[d['eligible_'+v],v].mean();sd=d.loc[d['eligible_'+v],v].std(ddof=1);p.append([(d.loc[d.primary_label.eq(k)&d['eligible_'+v],v].mean()-mu)/sd for k in range(3)])
 heat(ax,p,['原0','原1','原2'],[SHORT[v] for v in c.V],'相對全市SD展示單位；不是模型Scaler擬合');figsave(u,3,'nineteen-profiles',f,'19項分層輪廓：數值可並列，來源品質與研究意義不可等同','integrated_nineteen_variable_matrix.csv;unit56_analytical_dataset.csv')
 f,ax=plt.subplots(1,2,figsize=(13,8));p=ef[ef.model.eq('primary')].pivot(index='variable',columns='comparison',values='signed_smd').reindex(c.V);q=ef[ef.model.eq('comparison')].set_index('variable').reindex(c.V);heat(ax[0],p,['0−1','0−2','1−2'],[SHORT[v] for v in c.V],'M03完整57組',1);heat(ax[1],q[['signed_smd']],['高1−低0'],[SHORT[v] for v in c.V],'M04完整19組',1);figsave(u,4,'all-seventy-six-SMD',f,'完整76比較：弱差、反向與兩種分類目的均保留','all_seventy_six_comparisons.csv')
 roles=c.read(out/'integrated_representative_village_cases.json')['roles'];p=[]
 for role in roles:p.append([(role['external_19'][v]-d.loc[d['eligible_'+v],v].mean())/d.loc[d['eligible_'+v],v].std(ddof=1) if role['external_19'][v] is not None else np.nan for v in c.V])
 f,ax=plt.subplots(figsize=(16,6));heat(ax,p,[SHORT[v] for v in c.V],[x['village']+'/'+x['case_type'] for x in roles],'相對全市SD；既定七里九角色，不重挑');figsave(u,5,'fixed-cases-nineteen',f,'個別里可不符合群平均；保留原A8、距離、margin及全部19外部值','integrated_representative_village_cases.json')
 reuse=[
 ('finding/assets/taipei_final_cluster_selection_delivery/04-proposed-pooled-cluster-maps.png','原M03／M04 pooled地理分布；原名稱沿後續核准保持','final_pooled_cluster_assignments.csv','群組地理組成'),
 ('finding/assets/taipei_accident_burden_comparison/06-aggregate-and-share.png','四C：群總量與等里目標不同','group_aggregates.csv','觀測負擔聚合'),
 ('finding/assets/taipei_accident_burden_comparison/08-four-burden-maps.png','四項觀測負擔地圖；非風險','unit54_analytical_dataset.csv','四C空間分布'),
 ('finding/assets/taipei_external_comparison_robustness/05-all-twelve-LODO.png','十二區逐區排除的完整證據','sensitivity_effect_sizes.csv','地理組成敏感度'),
 ('finding/assets/taipei_external_comparison_robustness/07-within-district.png','區內共同支持與不同方向；零變異SMD另列','within_district_summary.csv','區內異質'),
 ('finding/assets/taipei_land_use_transportation_facilities_comparison/05-pair-identification-bounds.png','原20分區差異界限全含0；非CI','zoning_pairwise_identification_bounds.csv','分區辨識限制'),
 ('finding/assets/taipei_land_use_data_enhancement_feasibility/03-uncertainty-attribution.png','原Q互斥來源；5.3A原B2未修改','unknown_area_attribution.json','土地改善決策'),
 ('finding/assets/taipei_gmm_probabilistic_clustering/20-integrated-GMM-evidence.png','GMM OptionC診斷，不能當主模型或外部比較','gmm_model_recommendation.json','分類不確定性'),
 ('finding/assets/taipei_cross_year_temporal_stability/13-annual-map-B-M04-K2.png','僅RouteB B-M04固定2024→2025；不代表Pooled M03年度驗證','final_temporal_cluster_assignments.csv.gz','既有年度範圍'),
 ('finding/assets/taipei_land_use_transportation_facilities_comparison/12-M04-comparison.png','M04路口導向與M03目的不同，原主模型不替換','comparison_model_pairwise_effect_sizes.csv','對照模型定位'),
 ('finding/assets/taipei_external_comparison_robustness/14-spatial-weights.png','三個原權重的描述I，沒有空間推論','spatial_weight_diagnostics.csv','空間相依限制')]
 for path,title,source,purpose in reuse:
  p=R/path;assert p.is_file();FIGS[u].append({'path':path,'title':title,'sha256':c.sha(p),'source':source,'actual_research_data':True,'newly_rendered':False,'reused_existing_verified':True,'purpose':purpose,'layout_changed':False,'scope_caption_added_in_notebook':True})
 c.save(u,'figure_manifest.json',{'figures':FIGS[u],'count':len(FIGS[u]),'new_figures':5,'reused_figures':len(reuse),'reuse_policy':'Original path/hash and numeric source/purpose preserved; no redundant redraw; source scope captions explicit'});return FIGS[u]
def notebook56():
 sections=[('1. 五層證據與範圍','八事故組成、核心B、補充B、C及不確定性分開，不做綜合分數。','execution_summary.json'),('2. 三主群與兩對照群完整研究卡','原A8 raw／smooth／weighted、中心、可靠性、B15、C4及反證。','integrated_cluster_research_cards.json'),('3. 完整19項矩陣','等里mean／median／N、來源年份、三SMD、重疊及穩健性；比例展示%差pp。','integrated_nineteen_variable_matrix.csv'),('4. 全部76組','57主＋19對照完整列出，不按最大效果選模型。','all_seventy_six_comparisons.csv'),('5. 原分區與5.3A','原B2保持；20界限含0。36里試驗不是全市改善上界，不啟動B/C。','land_use_qualified_evidence_review.json'),('6. GMM僅診斷','posterior條件於模型，不是準確率；無MAP／soft外部。','GMM_diagnostic_scope_review.json'),('7. 年度證據限制','Pooled M03／M04與B-M04 RouteB分開；不把對照年度證據移植主模型。','temporal_evidence_scope_review.json'),('8. 原H5-1至6','非方向性原文字保留；支持、反對、區內異質及缺口並列。','hypothesis_integrated_evidence.csv'),('9. 原Findings01–04','完整原核准紀錄及01原Notebook文字保持；新綜整不延伸原核准。','approved_findings_01_04_preserved.json'),('10. Finding05最終候選','部分環境差異、區內與測量限制；pending。','research_finding_05_final_candidate.json'),('11. Finding06最終候選','負擔目標與環境不同，建議獨立附限制候選；A/C非獨立來源。','research_finding_06_final_candidate.json'),('12. Finding狀態','01–04原範圍核准；05/06未核准。','research_finding_status_registry.csv'),('13. 老師問題五層回答','30秒、約2分鐘、正式段落與一頁海報內容候選。','teacher_question_response.json'),('14. 既定七里九角色','原A8、距離、margin及全部19值／群均差、品質，未重挑。','integrated_representative_village_cases.json'),('15. 反證與限制','全市方向一致不能取代區內異質；B2與快照來源限制保留。','research_limitations_and_counter_evidence.json'),('16. Chapter6設計交接','只列問題與方法候選；五核心不升降，所有核准／執行／擬合／推論False。','chapter6_research_design_handoff.json'),('17. 來源與重現','原來源path/hash；無新資料或fit。','integration_source_provenance.json'),('18. 獨立整合核對','19變數、76比較、五卡、九角色、原Findings及狀態逐項。','independent_verification.json')]
 notebook(56,sections,'unit56_analytical_dataset.csv')
def report56():
 u=56;out=R/c.ASSETS[u];mat=readcsv(u,'integrated_nineteen_variable_matrix.csv');nb=c.read(out/'notebook_execution_validation.json');h=readcsv(u,'hypothesis_integrated_evidence.csv');response=c.read(out/'teacher_question_response.json');cards=c.read(out/'integrated_cluster_research_cards.json');txt=f'''# Unit5.6 — External Profiles & Research Findings Completion Report

2026-12-01；繁體中文；Mode A。

**19項外部變數、全部76比較、三主群／兩對照完整研究卡與七里九角色整合完成，零模型擬合。** 人口／年齡／主要道路與負擔提供部分額外描述；全市有限規格方向多保持，仍不能忽略區內異質、重疊與分區方向未辨識。Findings05/06為附限制最終候選，未自行核准。Chapter5最終人工驗收Pending，Chapter6僅設計交接、未執行。

Gate54、Gate55依主批次授權順序完成與凍結後續行本單元。原主A-M03-K3、對照A-M04-K2指紋、labels／名稱、K、中心／Scaler／先驗／權重不變；GMM OptionC僅診斷。原B2及5.3/5.3A保持，敏感幾何、國家公園新變數與國土利用正式建置未啟動。

## 完整19項等里輪廓

{mdtable(mat,['variable','evidence_role','unit','valid_city_N','city_mean','city_median','C0_N','C0_mean','C0_median','C1_N','C1_mean','C1_median','C2_N','C2_mean','C2_median','0-1_SMD','0-2_SMD','1-2_SMD','quality_limit'])}

原Registry完整來源／年份／分母／NA語義另存。五核心B、十項條件或2026補充B、四C不可同等加總成證據分數；四C同事故來源且數學相依。M04完整19組比較保留在all_seventy_six_comparisons，不硬對齊三群、不按較大效果取代主模型。

## 研究卡及反證

'''
 for card in cards['primary_cards']+cards['comparison_cards']:
  g=card['original_A8_profile'];txt+=f"### {card['model_id']} 原{card['original_label']}：{card['approved_name_zh']}\n\nN={g['count']}；原事故八特徵raw等里平均／平滑／分母加權：\n\n"+mdtable(pd.DataFrame({'feature':card['feature_order'],'raw_mean':g['equal_village_mean'],'smoothed_mean':g['smoothed_mean'],'accident_denominator_weighted':g['weighted_ratio']}))+"\n\n原中心、全部SD/IQR、區構成、可靠性與分類旗標、19外部完整摘要、全對比／穩健性與C聚合量都在同一機器卡，不以Gaussian中心代替群均值。\n\n"
 txt+=f'''群0高齡較低、幼年較高，卻非道路／號誌最密；群1major、典型里事故與受傷較高，註記路寬median仍8m；群2人口較密而2026MRT覆蓋反較低。三群不必形成整齊住宅／商業／交通型故事。M04高路口群人口、道路、號誌、行穿較高而major較低，這是不同分類目的，不是M03的替代或獨立重複樣本。

## 穩健性與測量限制

全76基準、34事前規格、118case、2,652行含262NA均在5.5凍結。全市可靠性／T5/T10／LODO／S1／R20／極端值多保持指定核心方向；原B2覆蓋篩選可改觀測差，不代表完成品質改善。區內每群N≥5另列共同支持數，零變異SMD未定義另列；並未把支持區與SMD可定義混稱。主要道路指定兩比較在7與8支持區同向；道路密度及面積密度負擔區內方向有分歧。沒有以規格通過比例當研究強度或聲稱控制混雜。

原分區Q=93.62254181186884 km²（里加總），面積加權覆蓋65.13777225684405%、等里75.59468842332506%；全部20原差界限含0。5.3A主計36里條件增益0.315028754802 km²是有限樣本結果，不能當全市增益上界。正式B2未改；C向量取得／逐片年／權利未解，不新增敏感幾何修復或國家公園share。界限非CI、非sharp joint bounds，不以中點補值。

GMM只引用既有diagK3等不確定性／方法診斷，posterior不等於分類正確率，無MAP／soft外部或選樣。原RouteB B-M04固定2024→2025與Pooled A-M03/A-M04不同；不把年度對照證據當M03時間驗證，原Ward／對齊限制仍保留。

## H5-1至H5-6

{mdtable(h)}

原文字、非方向性與形成時間保持：Chapter4之後／外部比較之前，不稱完整資料接觸前預註冊。不接受／拒絕H0，沒有p值／CI／因果。

## Findings與人工決策

{mdtable(readcsv(u,'research_finding_status_registry.csv'))}

01–04原核准文字與限制完整保留於approved_findings_01_04_preserved；01仍引用原Notebook及原Background，歷史Pending不覆寫。05最終候選含雙語標題／完整主張／全部60環境對比／家族及反證／海報短文／報告長文／recommended status。06保留獨立附限制候選：其負擔estimand不同於05環境背景，但A/C不是獨立驗證來源；含完整16負擔對比、聚合量與地理反證。兩者approved=False，學生可核准、修訂、合併或延後。

## 回應老師

> {response['original_quote']}

**30秒版本：** {response['thirty_second']}

**約2分鐘版本：** {response['approximately_two_minute']}

**正式段落：** {response['formal_report_paragraph']}

一頁海報內容候選已保存於teacher_question_response.json，並非已完成或核准海報。七里九角色原順序、A8 raw／分母、全部距離與margin、B15/C4實值及群平均差、品質／來源時點完整，不按外部結果重選。

## Chapter6設計交接與停止

五核心仍為population_density、elderly_ratio、children_ratio、osm_road_density、osm_major_road_ratio。十補充不因SMD較大升級核心。12個連續關聯／分母／空間／暴露／分區／推論契約問題、outcome及方法候選已保存；Pearson/Spearman/binomial/fractional/OLS/Poisson/NB/area-offset僅候選，未計相關矩陣／係數或擬合，面積offset不是交通暴露校正。design_approved／execution／fitting／inference全部False。

## 實際交付與驗證

乾淨DSSI kernel {nb['code_cells']} code cells、{nb['embedded_PNG']}PNG、0error；5張新圖＋11張既有已驗證圖，以原path/SHA／數值來源／用途／layout未改完整追溯，圖下注明年度／GMM／B2限制，沒有不必要重畫。19矩陣、76比較、五卡、九角色、01–04原文及候選狀態經獨立整合核對；25技術閘門通過。個別人工工作與教授／全組驗收待確認，三共同作者詹明翰／謝子詮／曾翊涵保持；Codex協助統計／程式／圖／驗證。未安裝套件、改環境、產生HTML或Git寫入。

{mdtable(pd.DataFrame(c.read(out/'technical_acceptance_gate.json')['criteria']))}

[正式Notebook](../finding/{STEMS[u]}.ipynb)；[完整manifest](../{c.ASSETS[u].as_posix()}/delivery_manifest.json)，SHA `{c.sha(out/'delivery_manifest.json')}`。原固定ZIP、來源授權與ModeA依賴保持；FullModeB／跨機器未驗證。Git main/HEAD/cache維持c0a59f45f34db5063d17086596824d15761fbcee，stage空，無即時遠端推送證據。

本單元停止於Final Review Package，Chapter5最終人工驗收與Findings05/06未自動核准，不開始Chapter6–9。
'''
 p=R/'report/taipei-external-profiles-research-findings-completion.md';p.write_text(txt,encoding='utf8');return p
def finish56():
 evidence=['54/55已凍結與protected hashes一致','五卡原A8 raw/smooth/weighted中心及可靠性原樣保持','19矩陣含15B來源／單位／mean/median/N及三SMD','C4及五群聚合量與來源／分母限制','完整57主＋19對照，原方向不變','五證據層、B5核心／B10補充／C同源分開','34規格家族＋LODO/within反證整合','原20B2差界限含0；未知不補','5.3A原B2保留，36pilot非全市上界，B/C未採用','GMM OptionC無外部／選樣／新fit','Pooled M03無同模型年度驗證；B-M04只原RouteB','六原非方向性假說支持／反對／缺口','approved registry及01原Background逐字保持','05雙語／完整60環境比較／反證／approvedFalse','06獨立負擔estimand附限制候選，完整16比較','候選05/06與Chapter5final student approval False','原教師quote及五層、30秒／2分鐘／正式／海報候選','七原里九角色A8／距離margin／19值／群差','十主要限制及所有卡反證同列','12問題、五核心與方法候選，所有核准False','無相關／迴歸係數／擬合／推論','乾淨DSSI kernel16PNG/0error receipt','19/76/5cards/9roles獨立核對','protected registry逐檔保護','fit guard及model_fit_calls0']
 files=gate(56,evidence);rep=report56();files.append(rep);c.freeze_unit(56,files);print('Gate56 passed; frozen',len(files),'files;FinalReview package only')
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='56':plot56();notebook56();runner()
 elif len(sys.argv)>1 and sys.argv[1]=='55':plot55();notebook55();runner()
 else:plot54();notebook54();runner()
