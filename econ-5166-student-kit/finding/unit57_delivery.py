"""Unit5.7 research synthesis, formal notebook construction and delivery control."""
from pathlib import Path
import sys,json,ast,re,itertools,platform
import numpy as np,pandas as pd
import nbformat as nbf
import unit57_control as g
import unit57_models as m
O=g.OUT;R=g.ROOT
REPORT=R/'report/taipei-clustering-design-reassessment-completion.md'
def rc(name):return pd.read_csv(O/name,dtype={'village_id':str})
def csv(name,d):d.to_csv(O/name,index=False,encoding='utf8',lineterminator='\n')
def mdtable(d):
 d=pd.DataFrame(d).copy()
 def fmt(v):
  if v is None:return 'NA'
  if isinstance(v,(list,dict,np.ndarray)):return json.dumps(g.clean(v),ensure_ascii=False).replace('|','／')
  if isinstance(v,(float,np.floating)):return f'{v:.6f}'.rstrip('0').rstrip('.') if np.isfinite(v) else 'NA'
  return str(v).replace('|','／').replace('\n','；')
 return '| '+' | '.join(d.columns)+' |\n| '+' | '.join(['---']*len(d.columns))+' |\n'+'\n'.join('| '+' | '.join(fmt(v) for v in row)+' |' for row in d.itertuples(index=False,name=None))+'\n'
def summary(df):
 numeric=[];categorical=[]
 for col in df:
  s=df[col];cat=col in ['village_id','period','district_name','standard_village_name','specification','source_year','model_id','label','cluster','family','K','hour','day_of_week'] or pd.api.types.is_bool_dtype(s) or not pd.api.types.is_numeric_dtype(s)
  if cat:
   counts=s.value_counts(dropna=True);den=s.notna().sum();categorical.append({'variable':col,'valid_N':int(den),'missing_N':int(s.isna().sum()),'all_nonmissing_denominator':int(den),'top10':{str(k):{'count':int(v),'percent':100*int(v)/den if den else None} for k,v in counts.head(10).items()}})
  else:
   x=s.to_numpy(float);x=x[np.isfinite(x)];numeric.append({'variable':col,'valid_N':len(x),'missing_or_nonfinite_N':len(s)-len(x),'mean':float(x.mean()) if len(x) else None,'min':float(x.min()) if len(x) else None,'Q1':float(np.quantile(x,.25)) if len(x) else None,'median':float(np.median(x)) if len(x) else None,'Q3':float(np.quantile(x,.75)) if len(x) else None,'max':float(x.max()) if len(x) else None,'SD_ddof1':float(x.std(ddof=1)) if len(x)>1 else None})
 return {'numeric':numeric,'categorical':categorical,'percent_denominator':'all nonmissing observations, not top10 subtotal'}
def prepare():
 g.authorize('deliver');g.verify_previous();d=m.load()['Pooled'];raw,meta,old,arrays=m.original();profiles=g.read(O/'candidate_model_profiles.json');met=rc('candidate_model_metrics.csv');ret=rc('information_retention_matrix.csv');short=sum([x['models'] for x in g.read(O/'candidate_model_shortlist.json')['families'].values()],[]);stats=rc('limited_external_descriptive_statistics.csv');loss=rc('information_loss_comparison.csv');ass=rc('candidate_model_assignments.csv');cards=[];rubric=[];t5=[];c4=[];joint=[];overview=[];withh=[];cases=rc('candidate_representative_boundary_cases.csv')
 for mid,p in profiles.items():
  metric=met[met.model_id.eq(mid)].iloc[0];family=p['family'];yy=ass[ass.model_id.eq(mid)].sort_values('village_id').label.to_numpy(int)
  for group in p['groups']:
   j=group['cluster'];tm=np.array(group['T5_mean']);city=d[[f'T5_{i}_raw' for i in range(5)]].mean().to_numpy();delta=tm-city
   if family=='T24':
    a=int(np.argmax(delta));b=int(np.argmin(delta));group['candidate_name']=['晨間06–09','日間09–17','晚峰17–19','晚間19–22','深夜22–06'][a]+'較高、'+['晨間06–09','日間09–17','晚峰17–19','晚間19–22','深夜22–06'][b]+'較低（完整24h候選原群'+str(j)+'）'
   if family=='T5':t5.append(dict(Model=mid,Cluster=j,N=group['N'],**{k:100*v for k,v in zip(['Morning','Daytime','Evening peak','Evening','Late night'],group['raw_mean'])},Candidate_name=group['candidate_name']))
   if family=='C4':c4.append(dict(Model=mid,Cluster=j,N=group['N'],**{k:100*v for k,v in zip(['Rear-end','Side','Pedestrian proxy','Other valid'],group['raw_mean'])},Candidate_name=group['candidate_name']))
   if family=='TC20':
    J=np.array(group['TC20_mean']);top=np.argsort(J.ravel())[::-1][:3];joint.append(dict(Model=mid,Cluster=j,N=group['N'],Main_joint_cells={g.TIME[i//4]+'×'+g.COLLISION[i%4]:100*J.ravel()[i] for i in top},Time_marginal_percent=100*J.sum(1),Collision_marginal_percent=100*J.sum(0),Conditional_evidence='完整5×4 P(C|T)/P(T|C)見機器卡；非乘積推估',Candidate_name=group['candidate_name']))
   ext=stats[stats.model_id.eq(mid)&stats.cluster.eq(j)].to_dict('records') if mid in short else 'not_evaluated: not on pre-external shortlist'
   cards.append({'model_id':mid,'native_cluster_id':j,'group_size':group['N'],'input_concept':g.read(O/'conceptual_coherence_registry.json')['candidates'][family],'complete_input_profile':group,'stability':metric.to_dict(),'representative_and_boundary':cases[cases.model_id.eq(mid)&cases.cluster.eq(j)].to_dict('records'),'withheld_features':rc('withheld_feature_descriptions.csv').query('model_id==@mid and cluster==@j').to_dict('records'),'external_environment_and_burden':ext,'information_tradeoff':loss[loss.candidate.eq(mid)].to_dict('records'),'candidate_name':group['candidate_name'],'counter_evidence':['finite denominators and empirical zeros','limited separation; membership perturbation and alpha sensitivity','annual fixed-model agreement weak','same-source withheld/burden not independent validation','no trip-purpose, exposure, causal or true-class claim']})
  rr=ret[ret.model_id.eq(mid)].set_index('evaluation_space').retention
  criteria={'Conceptual clarity':'Strong','Feature coherence':'Strong','Profile clarity':'Moderate' if family in ['T5','C4'] else 'Limited','Naming clarity':'Moderate' if family in ['T5','C4'] else 'Limited','Within-group consistency':'Moderate' if min(x['fraction_members_above_city_on_largest_positive_raw_cell'] for x in p['groups'])>=.6 else 'Limited','Distinct research purpose':'Moderate','Information trade-off':'Limited','Explanation burden':'Moderate' if family in ['T5','C4'] else 'Limited'}
  rubric.append({'model_id':mid,'criteria':criteria,'evidence':{'native_silhouette':metric.silhouette,'annual_ARI':metric.annual_ARI,'common_retention':rr.to_dict(),'members_above_city_largest_cell_fraction':[x['fraction_members_above_city_on_largest_positive_raw_cell'] for x in p['groups']]},'limitation':'Codex transparent research judgement; no reader/professor/group acceptance; no weighted total','reader_study':'Not assessable'})
  for space in ['A8','Time','Collision','Location','Joint','Joint_residual']:
   withh.append(dict(Model=mid,Included=family,Evaluation_space=space,Information_retention_percent=100*rr[space],Group_description='各群完整mean/median/SD/有效N見withheld_feature_descriptions.csv；TC20邊際非獨立未納入驗證',Limitation='同事故來源；未納入不等於獨立驗證'))
  overview.append({'Model':mid,'Features':family,'K':p['K'],'N':456,'Native_Silhouette':metric.silhouette,'Native_BSS_TSS':metric.BSS_TSS,'Subsample_ARI_median':metric.subsample_ARI_median,'Annual_ARI':metric.annual_ARI,'Main_limitation':'原生空間不同；年度弱、平滑敏感及群內重疊'})
  from sklearn.metrics import silhouette_score
  commonA8=silhouette_score(arrays['A-M03-K3'],yy);metric['common_A8_Silhouette']=commonA8
 g.save('candidate_model_profiles.json',profiles);g.save('candidate_cluster_research_cards.json',{'cards':cards,'formal_adoption':False});g.save('interpretability_assessment.json',{'models':rubric,'rubric':['Strong','Moderate','Limited','Not assessable'],'no_reader_study':True});csv('withheld_information_retention_summary.csv',pd.DataFrame(withh))
 rows=[]
 for x in rubric:rows.append({'Model':x['model_id'],**x['criteria'],'Reader_study':'Not assessable'})
 csv('interpretability_assessment.csv',pd.DataFrame(rows))
 for mid,field in [('A-M03-K3','primary'),('A-M04-K2','comparison')]:
  v=m.variance(arrays[mid],np.array(old[mid]['original_labels']));overview.insert(0,{'Model':mid,'Features':'原A8（原各自前處理）','K':len(set(old[mid]['original_labels'])),'N':456,'Native_Silhouette':float(meta[field+'_reference_silhouette'].mean()),'Native_BSS_TSS':v['retention'],'Subsample_ARI_median':None,'Annual_ARI':None,'Main_limitation':'本次不重擬合；無同契約新年度ARI，歷史B-M04不可移植'})
 csv('candidate_overview.csv',pd.DataFrame(overview));csv('temporal_group_summary.csv',pd.DataFrame(t5));csv('collision_group_summary.csv',pd.DataFrame(c4));csv('joint_group_summary.csv',pd.DataFrame(joint))
 commonSil=[]
 for mid,p in profiles.items():
  yy=ass[ass.model_id.eq(mid)].sort_values('village_id').label.to_numpy(int);commonSil.append(dict(model_id=mid,common_A8_silhouette=silhouette_score(arrays['A-M03-K3'],yy),native_silhouette=float(met[met.model_id.eq(mid)].silhouette.iloc[0]),common_N=456))
 csv('native_vs_common_silhouette.csv',pd.DataFrame(commonSil))
 # Full conditional triple is descriptive only, on the independently verified joint denominator.
 triples=[]
 scopes=[('city','all',np.ones(456,bool))]+[(key,str(j),meta[key+'_label'].eq(j).to_numpy()) for key in ['primary','comparison'] for j in sorted(meta[key+'_label'].unique())]
 for name,j,mask in scopes:
  N=d.loc[mask,[f'TCL40_{i}_count' for i in range(40)]].sum().to_numpy().reshape(5,4,2)
  for t,c,l in itertools.product(range(5),range(4),range(2)):triples.append({'model':name,'cluster':j,'time':g.TIME[t],'collision':g.COLLISION[c],'intersection':l,'count':N[t,c,l],'valid_triple_N':N.sum(),'joint_fraction':N[t,c,l]/N.sum(),'P_location_given_time_collision':N[t,c,l]/N[t,c].sum() if N[t,c].sum() else None})
 csv('time_collision_location_triple_diagnostics.csv',pd.DataFrame(triples))
 # Calendar / daily rates retain their own clear estimands.
 cb=g.read(O/'calendar_summary_binding.json');cal=pd.read_csv(R/cb['file'],dtype={'village_id':str,'period':str});g.save('analysis_variable_summary.json',{'village_features':summary(d),'original_A8':summary(raw[g.F].reset_index()),'calendar_metadata':summary(cal),'group_metadata':summary(ass.drop(columns=['distances'])),'external_values':summary(pd.DataFrame({k:np.concatenate([np.array(v) for v in vals['group_values']['A-M03-K3'].values()]) for k,vals in g.read(O/'limited_external_distributions.json').items()}))})
 # Exact comparable quantitative dimensions only, within the same K. Qualitative evidence is not converted to numbers.
 pivot=ret.pivot(index='model_id',columns='evaluation_space',values='retention');pareto=[]
 for k in g.KS:
  mids=met[met.K.eq(k)].model_id.tolist()
  for a,b_ in itertools.permutations(mids,2):
   va=pivot.loc[a,['Time','Collision','Location','Joint','Joint_residual']].to_numpy();vb=pivot.loc[b_,['Time','Collision','Location','Joint','Joint_residual']].to_numpy();pareto.append({'K':k,'candidate':a,'other':b_,'dominated_on_common_information_spaces':bool(np.all(vb>=va)&np.any(vb>va)),'dimensions':['Time','Collision','Location','Joint','Joint_residual'],'not_overall_research_dominance':True})
 g.save('pareto_common_information_diagnostics.json',pareto)
 trade=[]
 for mid in ['A-M03-K3','A-M04-K2']+short:
  row=next(x for x in overview if x['Model']==mid);r=pivot.loc[mid];trade.append({'Architecture':mid,'Purpose':'多面向壓縮' if mid=='A-M03-K3' else '路口導向對照' if mid=='A-M04-K2' else profiles[mid]['family']+'單一分布描述','Concept':'Moderate' if mid.startswith('A-') else 'Strong','Interpretability':'Moderate' if 'T5-' in mid or 'C4-' in mid else 'Limited','Time_retention_percent':100*r.Time,'Collision_retention_percent':100*r.Collision,'Location_retention_percent':100*r.Location,'Joint_retention_percent':100*r.Joint,'Residual_retention_percent':100*r.Joint_residual,'Native_separation':row['Native_Silhouette'],'Subsample_ARI':row['Subsample_ARI_median'],'Accident_sampling_ARI':float(met[met.model_id.eq(mid)].accident_sampling_ARI_median.iloc[0]) if mid in short else None,'Annual_ARI':row['Annual_ARI'],'Small_denominator':'原品質旗標與分布／有限N限制均保留','External_relevance':'原5.2–5.6保持' if mid.startswith('A-') else '短名單九項有條件描述，不能用效果升級地位','Naming_burden':'Moderate' if 'T5-' in mid or 'C4-' in mid else 'High','Data_cost':'low; existing data only','Additional_research_cost':'low' if mid.startswith('A-') else 'medium-high if formally adopted'})
 trade.append({'Architecture':'Separate views','Purpose':'時間與碰撞兩套問題及交叉關係','Concept':'Strong for each view','Interpretability':'Moderate','Time_retention_percent':'各時間模型','Collision_retention_percent':'各碰撞模型','Location_retention_percent':'各自資訊損失不可加總','Joint_retention_percent':'不把交叉細分當新模型優勢','Residual_retention_percent':'未虛構整體分數','Native_separation':None,'Subsample_ARI':None,'Accident_sampling_ARI':None,'Annual_ARI':None,'Small_denominator':'兩視角有限N與交叉格數需共同審查','External_relevance':'不加總SMD','Naming_burden':'two label systems','Data_cost':'existing data; no new download','Additional_research_cost':'high'})
 g.save('research_tradeoff_matrix.json',trade)
 tasks=['更新研究問題','正式模型／名稱登錄','候選Findings重審','外部描述比較','穩健性分析','研究圖表','正式研究報告','Chapter6設計調整','可重用資料與品質']
 cost=[{'future_task':x,'Retain_M03':'低／現有成果保持','Temporal':'中至高／候選結果可重用但正式範圍待核准','Collision':'中至高／需新問題與人工審查','Joint':'高／維度與稀疏負擔','Separate_view':'高／兩套模型及交叉研究','work_type':'已有數值可重用；正式結論須人工重新審查，不能直接移植'} for x in tasks];g.save('research_cost_assessment.json',{'tasks':cost,'measured_fit_seconds':sum(x.get('seconds',0) for x in g.read(O/'unit57_fit_ledger.json')['fits']),'development_hours':None,'future_walltime_estimate':None,'not_inferred_from_previous_sunk_cost':True})
 rec=g.read(O/'unit57_final_recommendation.json');rec['new_fit_wall_seconds_sum']=sum(x.get('seconds',0) for x in g.read(O/'unit57_fit_ledger.json')['fits']);g.save('unit57_final_recommendation.json',rec)
 g.save('chapter6_design_implications.json',{'execution_authorized':False,'methods_approved':False,'question_only':['是否採連續時間組成而非硬標籤？','是否納入完整四碰撞組成或jointoutcome？','各outcome有效分母與0/NA政策','組成約束／共線、空間相依及多重比較','有限母體描述或推論目標與驗證停止規則'],'actual_correlations_or_regressions':False,'direct_TrackB_can_remain_without_any_clustering_labels':True})
 impacts=[]
 for n,scope in [(1,'事故組成空間異質性'),(2,'原B-M04年度路口導向結果'),(3,'原M03多面向描述性分類'),(4,'原GMM不確定性實驗'),(5,'原M03環境候選'),(6,'原M03負擔候選')]:impacts.append({'Finding':n,'Existing_scope':scope,'Retain':True,'Reuse':'限原模型／樣本／方法與原核准範圍','Revise':'03主次定位可供未來討論；05/06仍候選，不移植U57' if n in [3,5,6] else '不改原核准內容','Re_execute_now':False,'Approved':n<=4,'Pending_decision':'新架構及05/06由學生共同決定'})
 g.save('existing_findings_impact.json',impacts)
 g.checkpoint('delivery_synthesis_prepared','36 complete candidate cards, eight-criterion rubric,16-table sources, triple/calendar/Pareto/cost and implications durable','Build clean formal notebooks and complete report',[O/'candidate_cluster_research_cards.json',O/'research_tradeoff_matrix.json'])

def code(s):ast.parse(s);return nbf.v4.new_code_cell(s)
def markdown(s):return nbf.v4.new_markdown_cell(s)
def notebook(path,cells):
 nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python','version':'3.12.2'}});nbf.write(nb,path)
BOOT="""from pathlib import Path
import sys,json,hashlib
import numpy as np,pandas as pd
from IPython.display import display,Image,Markdown
root=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').is_file())
sys.path.insert(0,str(root/'finding'))
import unit57_control as g
O=g.OUT
def table(name):
    d=pd.read_csv(O/name,dtype={'village_id':str})
    display(d)
    return d
def obj(name):
    x=g.read(O/name);display(x);return x
def figure(number):
    item=next(x for x in g.read(O/'figure_manifest.json')['figures'] if Path(x['path']).name.startswith(f'{number:02d}-'))
    assert g.sha(root/item['path'])==item['sha256']
    display(Image(filename=str(root/item['path'])))
"""
def notebooks():
 reg=g.read(O/'candidate_feature_registry.json');cal=g.read(O/'calendar_summary_binding.json');paths=[reg['prepared_file'],cal['file']];hashes={p:g.sha(R/p) for p in paths};g.save('notebook_input_bindings.json',{'processed_paths':hashes,'source_expected_sha256':g.read((R/reg['prepared_file']).with_suffix('.schema.json'))['source_hashes'],'saved_models_only':True,'fit_rerun_allowed':False,'local_event_intermediate_not_published':True})
 author='詹明翰、謝子詮、曾翊涵（共同作者；個別人工貢獻待確認；Codex技術協助）'
 # Course data processing notebook: reconstruct actual event categorization and saved village outputs in memory.
 cells=[markdown('# README\n- Author: '+author+'\n- Created At: 2026-12-01\n- Last Modified At: 2026-12-01\n\n## What does this file input?\n`data/processed/taipei_crashes_2024_2025_standardized.csv`、`data/processed/taipei_crash_spatial_assignment_2024_2025.csv`與原FinalS0里骨架；文件連結見各同名documentation.ipynb。\n\n## What does this file output?\n`data/processed/unit57_village_feature_counts.csv`（1368里期唯一鍵）與`data/processed/unit57_calendar_observation_summary.csv`。實際首次建置程式為[unit57_feature_preparation.py](unit57_feature_preparation.py)與[unit57_calendar_summary.py](unit57_calendar_summary.py)。逐筆中介僅存ignored temp，不列公開交付。\n\n本Notebook重新從原標準化source及既有S0配對核對分類，記憶體重建里分布並核對已保存輸出；不重寫資料、不重擬合。兩份正式資料文件在data/processed，role=Unit5.7描述分析輸入，非train/test拆分。'),code(BOOT),code("bindings=g.read(O/'notebook_input_bindings.json')\nfor rel,h in {**bindings['processed_paths'],**bindings['source_expected_sha256']}.items():\n    assert g.sha(root/rel)==h\ndisplay(bindings)"),code("""sys.path.insert(0,str(root/'data/code'))
import unit57_feature_preparation as prep
source=pd.read_csv(root/prep.SOURCE,usecols=['record_id','source_year','hour','time_valid','accident_type_code','accident_type_valid','accident_type_code_reference_code_known','intersection','intersection_valid','weekend','weekend_valid'],na_values=['__MISSING__'],low_memory=False)
sp=pd.read_csv(root/prep.SPATIAL,usecols=['record_id','source_year','eligible_s0','village_id_s0'],dtype={'village_id_s0':str})
x=source.merge(sp,on=['record_id','source_year'],how='outer',validate='one_to_one',indicator=True)
assert x['_merge'].eq('both').all()
x=x[prep.flag(x.eligible_s0)].copy().rename(columns={'village_id_s0':'village_id'})
ok=prep.flag(x.time_valid);known=prep.flag(x.accident_type_valid)&prep.flag(x.accident_type_code_reference_code_known)
cc=pd.to_numeric(x.accident_type_code,errors='coerce');loc=prep.flag(x.intersection).to_numpy(int);lv=prep.flag(x.intersection_valid)
x['hour_cell']=np.where(ok,x.hour,-1).astype(int);x['T5_bin']=np.where(ok,prep.timebin(x.hour),-1)
x['C4_bin']=np.select([known&cc.eq(13),known&cc.eq(16),known&cc.between(1,9),known],[0,1,2,3],default=-1)
x['TC20_cell']=np.where(ok&known,x.T5_bin*4+x.C4_bin,-1);x['TL10_cell']=np.where(ok&lv,x.T5_bin*2+loc,-1)
x['CL8_cell']=np.where(known&lv,x.C4_bin*2+loc,-1);x['TCL40_cell']=np.where(ok&known&lv,x.T5_bin*8+x.C4_bin*2+loc,-1)
week=prep.flag(x.weekend);wv=prep.flag(x.weekend_valid)
x['WD24_cell']=np.where(ok&wv&~week,x.hour_cell,-1);x['WE24_cell']=np.where(ok&wv&week,x.hour_cell,-1)
assert len(x)==44212 and x.record_id.is_unique
display(x.groupby('source_year').size().rename('actual_S0_records'))"""),code("""saved=pd.read_csv(root/'data/processed/unit57_village_feature_counts.csv',dtype={'village_id':str,'period':str})
meta=saved[saved.period.eq('Pooled')][['village_id','district_name','standard_village_name']]
reconstructed=pd.concat([prep.aggregate(x,meta,'Pooled'),prep.aggregate(x[x.source_year.eq(2024)],meta,'2024'),prep.aggregate(x[x.source_year.eq(2025)],meta,'2025')],ignore_index=True)
pd.testing.assert_frame_equal(reconstructed,saved,check_dtype=False,check_exact=False,rtol=1e-12,atol=1e-12)
assert not saved.duplicated(['period','village_id']).any()
display(saved.head(10));print('All1368 rows independently reopened and memory reconstruction agrees; no overwrite')"""),code("""calendar=pd.read_csv(root/'data/processed/unit57_calendar_observation_summary.csv',dtype={'village_id':str,'period':str})
assert len(calendar)==1368 and not calendar.duplicated(['period','village_id']).any()
assert calendar.query("period=='Pooled'").calendar_days.eq(731).all()
assert calendar.query("period=='Pooled'").observed_accidents.sum()==44212
display(calendar.head(10));print({p:g.sha(root/p) for p in bindings['processed_paths']})"""),markdown('## Processing checks and limitations\n原source-row識別並非官方唯一事故ID；原R20全部納入。T5晨間06–09不得覆寫原A1 07–09；未知碰撞−1，不放Other；各共同分母獨立。原資料、labels與GIS不變。日曆日數非交通暴露；觀測日期不是資料完整率。資料hash、schema及文件與PROJECT一致。'),code("obj('accident_count_reconciliation.json');table('candidate_feature_quality.csv');print('Processing verification completed; model fit calls in this kernel=0')")]
 notebook(R/'data/code/prepare_unit57_candidate_features.ipynb',cells)
 for path,docstem in [(paths[0],'unit57_village_feature_counts_documentation'),(paths[1],'unit57_calendar_observation_summary_documentation')]:
  schema=g.read((R/path).with_suffix('.schema.json'));desc='各期／里之完整互斥分布原始counts、raw fraction、各自有效分母；九組分布含四模型及TL/CL/TCL/WD/WE診斷。' if 'feature_counts' in path else '完整日曆觀測窗與逐里有事故日期、週末占比及每日事故數；三者估計目標不同。'
  text='# Data Description\n- Author: '+author+'\n- Date first created: 20261201\n- Background: '+desc+'\n- Unit of observation: 里×period；456里×Pooled/2024/2025=1368\n- Sample period: 2024–2025\n- Known issues: 2025一里無事故；無分母之raw為NA，觀測零不是潛在機率零。原來源識別與涵蓋限制保持；無因果／暴露／出行目的。\n- Definition for each variable: 下列完整schema逐欄列出；*_count為整數、*_n為該家族分母、*_raw=count/n；period重疊，Pooled非獨立第三期。\n- Data path: `'+path+'`\n- Source data: 原標準化事故與既有空間配對，exact hashes見bindings；不新GIS。\n- Processing code: [prepare_unit57_candidate_features.ipynb](../code/prepare_unit57_candidate_features.ipynb)、[feature helper](../code/unit57_feature_preparation.py)、[calendar helper](../code/unit57_calendar_summary.py)\n- Role: analysis; Unit5.7候選研究輸入，非train/test資料副本\n- Verification status: 以本Notebook實際Assertions輸出為準\n- SHA-256: `'+hashes[path]+'`\n- Downstream analysis input: `'+path+'`\n'
  cells=[markdown(text),code(BOOT),markdown('## Change for Your Own Data\n本次已綁定實際檔案，hash不同即停止，不自動換版本。'),code(f"rel={path!r};expected={hashes[path]!r}\nassert g.sha(root/rel)==expected\ndf=pd.read_csv(root/rel,dtype={{'village_id':str,'period':str}})\nschema=g.read((root/rel).with_suffix('.schema.json'))\ndisplay(schema)"),markdown('## Summary'),code("print({'rows':len(df),'columns':len(df.columns),'periods':df.period.value_counts().to_dict(),'ID_length':df.village_id.str.len().value_counts().to_dict()})"),markdown('## Sample'),code('display(df.head(10))'),markdown('## Summary Stats\n數值有效N／missing及ddof1；識別、period與行政區按類別處理，百分比以所有非缺失為分母。'),code("import unit57_delivery as delivery\ns=delivery.summary(df)\ndisplay(pd.DataFrame(s['numeric']));display(s['categorical'])"),markdown('## Assertions'),code("assert len(df)==1368 and df.village_id.str.fullmatch(r'\\d{10}').all() and not df.duplicated(['period','village_id']).any()\nassert list(df.columns)==schema['columns']\nassert set(df.period)=={'Pooled','2024','2025'}\nfor fam in ['T5','T24','C4','TC20','TL10','CL8','TCL40','WD24','WE24']:\n    if fam+'_n' in df:\n        cols=[c for c in df if c.startswith(fam+'_') and c.endswith('_count')]\n        rawcols=[c for c in df if c.startswith(fam+'_') and c.endswith('_raw')]\n        assert np.array_equal(df[cols].sum(axis=1),df[fam+'_n'])\n        assert np.allclose(df.loc[df[fam+'_n']>0,rawcols].sum(axis=1),1)\n        assert df.loc[df[fam+'_n']==0,rawcols].isna().all().all()\nassert g.sha(root/rel)==expected\nprint('Assertions passed; no repair, model fit0, exact data and documentation binding retained')")]
  notebook(R/'data/processed'/(docstem+'.ipynb'),cells)
 # Formal statistical notebook: read documented processed inputs, actual results, and saved fit parameters only.
 cells=[markdown('# Background\n\n- **Author**: '+author+'\n- **Created At**: 2026-12-01\n- **Research Motivation and Context (why are we interested in the findings?)：** 回答原八事故邊際分類的概念與側撞／深夜關係，檢視T5/T24/C4/TC20候選的可解釋性、資訊及可靠性。原5.4–5.6只技術接受，新架構與Findings未核准。\n- **Main Findings and Takeaways：** C4與T5較直觀但年度與alpha敏感；建議F供人工審查，正式A保持。\n- **Future Direction：** 審查完整資訊損失與替代架構成本後再決策；不開始Chapter6。\n\n正式輸入為[里特徵資料](../data/processed/unit57_village_feature_counts.csv)／[文件](../data/processed/unit57_village_feature_counts_documentation.ipynb)、[日曆摘要](../data/processed/unit57_calendar_observation_summary.csv)／[文件](../data/processed/unit57_calendar_observation_summary_documentation.ipynb)，以及原Final S0 A8與九項已授權外部欄位。大量處理於data/code；本Notebook核對已凍結模型並執行有限描述，不重擬合396次。'),code(BOOT+"\n# Load packages here; disable all further fitting in this review kernel.\nfrom sklearn.cluster import KMeans,AgglomerativeClustering\nfrom sklearn.mixture import GaussianMixture\nfrom sklearn.preprocessing import StandardScaler\ndef denied_fit(*args,**kwargs): raise RuntimeError('No fitting in delivered review notebook')\nfor cls in [KMeans,AgglomerativeClustering,GaussianMixture,StandardScaler]:\n    cls.fit=denied_fit\n    if hasattr(cls,'fit_predict'): cls.fit_predict=denied_fit\n    if hasattr(cls,'fit_transform'): cls.fit_transform=denied_fit\n"),code("bindings=g.read(O/'notebook_input_bindings.json')\nfor rel,h in bindings['processed_paths'].items(): assert g.sha(root/rel)==h\nfeatures=pd.read_csv(root/'data/processed/unit57_village_feature_counts.csv',dtype={'village_id':str,'period':str})\ndf=features[features.period.eq('Pooled')].sort_values('village_id').reset_index(drop=True)\nassert len(df)==456 and df.village_id.is_unique\n# Load input data here: actual first ten observations.\ndisplay(df.head(10))"),code("# Complete summary statistics for every analysis input and group metadata.\ns=g.read(O/'analysis_variable_summary.json')\nfor name,blocks in s.items():\n    display(Markdown('### '+name+'：數值摘要'))\n    display(pd.DataFrame(blocks['numeric']))\n    display(Markdown('類別摘要：百分比以所有非缺失為分母；另列missing'))\n    display(blocks['categorical'])"),markdown('### The actual analysis starts below\n固定有限里母體等里描述；無iid p/CI、星號或正式推論。全部模型資訊由已凍結U57參數及結果核對，原模型不重擬合。')]
 sections=[
 ('Research Background','原M03並非錯誤的統計問題；需區分多面向壓縮與同一事故機制。',"figure(1)"),
 ('Student Authorization','本單元只授權候選研究；原正式模型、Findings及後續授權保留。',"obj('unit57_student_approval.json')"),
 ('Existing Clustering Design','原M03八比例特徵等權；M04區塊等權。實際BSS貢獻不等於指定距離權重。',"obj('original_model_information_decomposition.json');figure(3)"),
 ('Conceptual Coherence Audit','時段／週末／路口／碰撞跨面向可壓縮，但缺乏共同單一行為測量。',"table('original_feature_conceptual_audit.csv');obj('conceptual_coherence_registry.json')"),
 ('Original Feature Relationships','原側撞／深夜Pearson−0.210、Spearman−0.200；不是因果或事故層級相依檢定。',"figure(2);table('smoothed_feature_pearson.csv');table('smoothed_feature_spearman.csv')"),
 ('Accident-level Data Availability','44,212 S0筆；共同碰撞44,197。識別限原source-row契約，未新增去重或GIS。逐筆中介不公開。',"obj('accident_level_availability.json');obj('accident_count_reconciliation.json');figure(4)"),
 ('Marginal versus Joint Distribution','20格由同一事故共同有效欄位計算。邊際乘積僅診斷參考，不當觀察值。',"table('joint_marginal_information_diagnostics.csv');figure(5)"),
 ('Conditional Accident Relationships','pooled事故加權與等里有效條件平均分開；零條件分母NA。',"table('conditional_accident_relationships.csv');table('time_collision_location_triple_diagnostics.csv');figure(6)"),
 ('Candidate Feature Design','T5 06–09晨間不同原A1 07–09；C4未知不放Other。T24完整24h，未做48維。',"obj('candidate_feature_registry.json');table('candidate_feature_denominator_registry.csv')"),
 ('Data Sufficiency and Sparsity','有限N和空格會影響joint／hour曲線，所有正分母里保留。',"table('candidate_feature_quality.csv');figure(7)"),
 ('Feature Transformation and Smoothing','(counts+alpha*pi)/(N+alpha)，pi僅訓練等里均值；sqrt組成相容Hellinger，未做Scaler/PCA。',"obj('unit57_research_protocol.json');table('raw_smoothing_alignment.csv');figure(15)"),
 ('T5 Temporal Clustering','三個K完整輪廓、群內IQR及候選名稱。占比不是每小時率。',"table('temporal_group_summary.csv');figure(8)"),
 ('T24 Temporal Clustering','完整逐小時／平日週末診斷。相同實際空間無循環平移配對，原生區隔弱。',"table('candidate_full_hourly_profiles.csv');figure(9)"),
 ('C4 Collision Clustering','四類互斥組成；Other已知有效但內部異質，不能當一種具體碰撞。',"table('collision_group_summary.csv');figure(10)"),
 ('TC20 Joint Clustering','全部9個群聯合曲線與邊際／條件。完整profiles可查；不將邊際當獨立外部驗證。',"table('joint_group_summary.csv');figure(11)"),
 ('Separate-view Classification','交叉標籤不是一個新模型，不算單一Silhouette或加總SMD。',"table('cross_view_comparison.csv');figure(16)"),
 ('Cross-view Relationships','同K與短名單、原M03/M04×候選皆保留row/column shares、entropy及稀疏格。',"obj('cross_view_matrices.json')"),
 ('Common-space Information Retention','共同456里，固定各欄尺度，分析K1參考為零，未擬合K1。',"obj('common_evaluation_space_registry.json');table('information_retention_matrix.csv');figure(17)"),
 ('Information Loss','原參考減候選pp可正可負；K2對M04、K3對M03；K4異K參考不作優越排名。',"table('information_loss_comparison.csv');figure(18);figure(19)"),
 ('Classification Reliability','30個80%樣本自己的pi，不正重疊配對不強制映射；原生與共同A8Sil分開。',"table('candidate_model_metrics.csv');table('native_vs_common_silhouette.csv');figure(12)"),
 ('Accident Sampling Uncertainty','每里完整分類事件經驗重抽，TC20整個cell一起抽；固定中心pi無新fit。',"table('candidate_accident_sampling_stability.csv');figure(13)"),
 ('Temporal Stability','2024訓練固定預測2025，共同455里；年度弱證據不以subsample替代。',"obj('candidate_temporal_stability.json');figure(14)"),
 ('Withheld-feature Comparison','時間候選以碰撞／路口、C4以24h／週末／路口，TC20以週末／路口；同事故來源。',"table('withheld_feature_descriptions.csv');figure(20)"),
 ('Limited External Comparison','每家族短名單K2先凍結才讀九欄；全36新比較及36歷史參考，無B2額外B3。',"obj('limited_external_scope.json');table('limited_external_descriptive_statistics.csv');table('limited_external_pairwise_effects.csv');figure(21);figure(22)"),
 ('Interpretability Assessment','八準則定性研究意見，非教授／讀者理解實驗。群內完整曲線及比例均公開。',"obj('interpretability_assessment.json')"),
 ('YouBike-style Comparison','只比較研究設計形式，沒有讀取或虛構YouBike模型結果。時間不等於通勤目的。',"obj('youbike_design_comparison.json')"),
 ('Comparative Research Evaluation','六優先權重是研究重心；不虛構加權總分，重要資訊損失不能被單指標補償。',"obj('research_tradeoff_matrix.json');obj('pareto_common_information_diagnostics.json');figure(23)"),
 ('Research Cost and Trade-offs','量測fit時間與未量測開發工時分開；正式更換需重新審查而非只改labels。',"obj('research_cost_assessment.json')"),
 ('Final Research Architecture Recommendation','建議F供共同審查；正式A保持，未採新主要模型或E。',"obj('unit57_final_recommendation.json');obj('research_architecture_options.json');figure(24)"),
 ('Finding and Chapter 6 Implications','Findings01–04原範圍保持、05/06仍候選；Chapter6只設計問題，方法與執行未核准。',"obj('existing_findings_impact.json');obj('chapter6_design_implications.json')"),
 ('Limitations','有限分母、時間／碰撞非暴露、平滑與年度弱、來源共享、無自然群真值、無讀者驗證；完整舊限制保持。',"obj('unit57_synthetic_tests.json')"),
 ('Reproducibility','獨立從原source及另一套SS/ARI/NMI/分位/SMD/ECDF公式核對，不做額外fit。',"obj('unit57_independent_verification.json');print('Review kernel model/Scaler/prior fit calls=0')"),
 ('Pending Human Decision','本單元技術完成不代表架構、Findings或教師全組驗收。立即STOP。',"handoff=g.read(O/'unit57_student_decision_handoff.json')\ndisplay({k:v for k,v in handoff.items() if k not in ['unit57_technical_completion','technical_delivery_receipts','completion_status']})")]
 for i,(title,prose,source) in enumerate(sections,1):cells.extend([markdown(f'## {i}. {title}\n\n'+prose),code(source)])
 notebook(R/'finding/taipei_clustering_design_reassessment.ipynb',cells)
 print('Built processing notebook,2processed documentation notebooks and33-section statistical notebook; no fits')

def handoff():
 g.save('unit57_student_decision_handoff.json',{'unit57_execution_authorized':True,'unit57_technical_completion':'pending final notebook/delivery checks','original_research_question':'固定里事故多面向分類及其都市環境描述價值','recommended_option':'F as research recommendation; formal state A unchanged','recommended_next_step':'學生與ChatGPT共同審查完整輪廓、年度弱證據、資訊損失及重做成本，決定是否降低分群主要地位；停止，不開始Chapter6。','original_m03_preserved':True,'original_m04_preserved':True,'original_B_M04_preserved':True,'new_primary_model_approved':False,'new_comparison_model_approved':False,'new_clustering_architecture_approved':False,'finding01_original_approval_preserved':True,'finding02_original_approval_preserved':True,'finding03_original_approval_preserved':True,'finding04_original_approval_preserved':True,'finding05_approved':False,'finding06_approved':False,'chapter5_final_student_approval':False,'chapter5_full_reanalysis_authorized':False,'chapter6_execution_authorized':False,'chapter6_design_or_methods_approved':False,'git_write_authorized':False,'human_review_required':True,'teacher_whole_team_acceptance':'unconfirmed','original_strengths':'M03多面向A8壓縮；M04路口資訊保留，已完成Chapter5可重用','original_limits':'邊際同存不是同一事故機制；低分離、地理與測量限制保持','candidate_strengths':'C4/T5共同概念較清楚，完整分布與真實條件比例可說明','candidate_counter':'年度ARI低、事件擾動及平滑敏感；單面向路口與另一面向資訊損失；Other內部異質','separate_view_feasibility':'形式上可行且互補；同KARI接近0，不虛構單一模型指標，不因此自動核准E','information_contract':'same456 IDs and fixedspace scales; signed reference-minus-candidate pp; sameK2/M04,3/M03','external_scope':'four frozen K2 shortlist only, coreB5+burden4; all36new pairs; oldreference36pairs; no effect-based adoption','additional_cost':'正式採用新架構需重新審查問題、Findings、相應外部與穩健；中至高，無精確工時','pending_student_choices':['是否採F並調整分群主次定位','若改選B/C/D/E，先確認新研究問題及可接受資訊損失','是否正式接受Unit5.7技術與限制','Findings05/06與Chapter5最終人工驗收另決定','Chapter6另行核准方法及執行；本次所有旗標False'],'actual_contributions':'Codex協助程式/統計/圖表/核對；DA詹明翰/DE謝子詮/PM曾翊涵為預定責任，個別人工完成與驗收待確認','completion_status':'analysis_complete_pending_final_delivery'})
if __name__=='__main__':{'prepare':prepare,'notebooks':notebooks,'handoff':handoff}[sys.argv[1]]()
