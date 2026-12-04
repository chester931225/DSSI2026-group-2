"""Scientific plots and research interpretation from saved Batch2 outputs only."""
from chapter7_batch2_analysis import effects,blocks,VARS
from chapter7_batch2_control import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':10,'axes.unicode_minus':False,'savefig.dpi':150})
COL=['#2563a6','#e77f31','#459c76'];TLABEL=['晨間06–09','日間09–17','晚峰17–19','晚間19–22','深夜22–06'];LABEL={'osm_road_density':'RD+5 km/km²','osm_major_road_ratio':'MR+10pp','junction_frequency':'J/L+1 節點/km','junction_frequency_JU':'(J+U)/L+1 節點/km','population_density':'人口密度+10000/km²','elderly_ratio':'高齡比+10pp','children_ratio':'幼年比+5pp'}
TITLE={1:'完整T5事故件數與組成：不同持續小時',2:'每觀測小時事故件數：日曆標準化，非交通風險',3:'道路密度與五時段事故負擔：全時段正向點估計',4:'主要道路比例與交會頻率的時間輪廓',5:'高齡比：計數與組成的目標及規格均不同',6:'平日與週末：依523／208日標準化',7:'相對關聯與絕對負擔排序：較大百分比不等於較多件數',8:'原始時間×位置事故數：未知15件另列',9:'時間×位置每觀測小時事故件數',10:'道路密度的時空條件平均百分比',11:'主要道路比例的時空條件平均百分比',12:'普通交會頻率的時空條件平均百分比',13:'路口與非路口的絕對事故負擔',14:'路口／非路口條件數量比的倍率變化',15:'Count-derived share與原fractional AME：不同目標',16:'J與J+U測量敏感度：完整十類保留',17:'年度反證：固定道路快照，真年度人口及事故',18:'整合證據與限制：停止主要模型擴充的建議'}
def folder(n):return A if n<=7 else J
def save(n,draw,size=(12,7)):
 f,ax=plt.subplots(figsize=size);draw(f,ax);f.suptitle(TITLE[n],fontsize=14);f.subplots_adjust(top=.87);f.savefig(folder(n)/f'F{n:02d}.png',bbox_inches='tight');plt.close(f)
def heat(f,ax,values,labels,unit,center=True,limit=None):
 vmax=limit or max(abs(values.min()),abs(values.max()));vmax=max(vmax,.001);im=ax.imshow(values,cmap='RdBu_r' if center else 'YlOrRd',norm=TwoSlopeNorm(vmin=-vmax,vcenter=0,vmax=vmax) if center else None,aspect='auto');ax.set_xticks(range(2),['路口I','非路口O']);ax.set_yticks(range(5),TLABEL)
 for i in range(5):
  for j in range(2):ax.text(j,i,f'{values[i,j]:+.2f}' if center else f'{values[i,j]:,.3g}',ha='center',va='center',color='white' if center and abs(values[i,j])>.65*vmax else 'black')
 f.colorbar(im,ax=ax,label=unit)
def figures():
 t=effects('M74-01');wd=effects('M74-02');main=effects('M75-01');recon=pd.read_csv(A/'chapter7_temporal_outcome_reconciliation.csv');raw=recon[recon.period.eq('pooled')].set_index('category');bridge=pd.read_csv(A/'chapter7_temporal_composition_bridge.csv');rel=pd.read_csv(J/'chapter7_joint_relative_association.csv')
 def f1(f,ax):
  x=np.arange(5);ax.bar(x,raw.loc[TIMES,'total'],color=COL[0]);ax.set_xticks(x,TLABEL,rotation=20);ax.set_ylabel('S0事故紀錄／兩年');b=ax.twinx();b.plot(x,100*raw.loc[TIMES,'total']/44212,'o-',color=COL[1]);b.set_ylabel('占全部44,212件（%）');ax.set_xlabel('原T5左閉右開；不是原A8 07–09晨峰')
 save(1,f1)
 def f2(f,ax):
  vals=raw.loc[TIMES,'total'].to_numpy()/(731*np.array(HOURS));ax.bar(range(5),vals,color=COL[0]);ax.set_xticks(range(5),TLABEL,rotation=20);ax.set_ylabel('全市事故件數／觀測小時');ax.set_xlabel('時段每日小時：3／8／2／3／8；731日')
 save(2,f2)
 def f3(f,ax):
  z=t[t.variable.eq('osm_road_density')].set_index('category').loc[TIMES];ax.plot(range(5),z.CMR_percent,'o-',color=COL[0]);ax.set_xticks(range(5),TLABEL,rotation=20);ax.set_ylabel('RD+5：100×(CMR-1)');ax.axhline(0,color='gray',lw=.8);ax.set_xlabel('456里；原五X＋JF＋自由logA＋行政區FE；無正式CI')
 save(3,f3)
 def f4(f,ax):
  for j,v in enumerate(['osm_major_road_ratio','junction_frequency']):z=t[t.variable.eq(v)].set_index('category').loc[TIMES];ax.plot(range(5),z.CMR_percent,'o-',label=LABEL[v],color=COL[j])
  ax.set_xticks(range(5),TLABEL,rotation=20);ax.set_ylabel('100×(CMR-1)；展示增量不同');ax.legend();ax.axhline(0,color='gray',lw=.8)
 save(4,f4)
 def f5(f,ax):
  ax.remove();aa=f.subplots(1,2);z=t[t.variable.eq('elderly_ratio')].set_index('category').loc[TIMES];aa[0].bar(range(5),z.AME_count,color=COL[0]);aa[0].set_ylabel('高齡比+10pp：count AME／里／兩年');zz=bridge[bridge.variable.eq('elderly_ratio')].set_index('category').loc[TIMES];aa[1].plot(range(5),zz.old_fractional_AME_pp,'o-',label='原fraction：5X+FE');aa[1].plot(range(5),zz.count_derived_share_AME_pp,'o-',label='Count-derived：5X+JF+logA+FE');aa[1].set_ylabel('組成局部AME（pp）；兩者非同一estimand');aa[1].legend(fontsize=8)
  for a in aa:a.set_xticks(range(5),['T1','T2','T3','T4','T5']);a.axhline(0,color='gray',lw=.8)
  f.subplots_adjust(wspace=.5)
 save(5,f5,(14,7))
 def f6(f,ax):
  ax.remove();aa=f.subplots(1,2);a=aa[0];a.bar(['平日523日','週末208日'],[34488/523,9724/208],color=COL[:2]);a.set_ylabel('全市觀測事故／日');a=aa[1]
  for j,v in enumerate(VARS):z=wd[wd.variable.eq(v)].set_index('category').loc[['WD','WE']];a.plot([0,1],z.AME_day,'o-',label=LABEL[v])
  a.set_xticks([0,1],['平日','週末']);a.set_ylabel('等里每日count AME');a.legend(fontsize=7,ncol=2);a.axhline(0,color='gray',lw=.8);f.subplots_adjust(wspace=.4)
 save(6,f6,(14,7))
 def f7(f,ax):
  z=t[t.variable.eq('osm_road_density')].set_index('category').loc[TIMES];ax.remove();aa=f.subplots(1,3)
  for a,col,title in zip(aa,['CMR_percent','FD_count','FD_hour'],['相對：百分比','絕對：FD件／里／兩年','日曆：FD件／里／觀測小時']):a.bar(range(5),z[col],color=COL[0]);a.set_xticks(range(5),['T1','T2','T3','T4','T5']);a.set_title(title);a.set_ylabel('RD+5 '+col)
  f.subplots_adjust(wspace=.45)
 save(7,f7,(16,7))
 totals=np.array([raw.loc[c,'total'] for c in JOINT]).reshape(5,2)
 save(8,lambda f,ax:heat(f,ax,totals,TLABEL,'原有效位置事故／兩年',False))
 save(9,lambda f,ax:heat(f,ax,totals/(731*np.array(HOURS)[:,None]),TLABEL,'全市有效位置事故／觀測小時',False))
 for n,v in [(10,'osm_road_density'),(11,'osm_major_road_ratio'),(12,'junction_frequency')]:
  z=main[main.variable.eq(v)].set_index('category').loc[JOINT];vals=z.CMR_percent.to_numpy().reshape(5,2);save(n,lambda f,ax,vals=vals,v=v:heat(f,ax,vals,TLABEL,LABEL[v]+'：100×(CMR-1)；無CI'))
 def f13(f,ax):
  ax.remove();aa=f.subplots(1,3)
  for a,v in zip(aa,['osm_road_density','osm_major_road_ratio','junction_frequency']):
   z=main[main.variable.eq(v)].set_index('category').loc[JOINT];vals=z.FD_count.to_numpy().reshape(5,2)
   for j,l in enumerate(['I','O']):a.plot(range(5),vals[:,j],'o-',label=l,color=COL[j])
   a.set_xticks(range(5),['T1','T2','T3','T4','T5']);a.set_ylabel('精確FD件／里／兩年');a.set_title(LABEL[v]);a.axhline(0,color='gray',lw=.8);a.legend()
  f.subplots_adjust(wspace=.4)
 save(13,f13,(16,7))
 def f14(f,ax):
  for j,v in enumerate(['osm_road_density','osm_major_road_ratio','junction_frequency']):z=rel[rel.variable.eq(v)].set_index('time_class').loc[TIMES];ax.plot(range(5),z.R,'o-',label=LABEL[v],color=COL[j])
  ax.axhline(1,color='gray',ls='--');ax.set_xticks(range(5),TLABEL,rotation=20);ax.set_ylabel('R=exp(θI-θO)；點比較，非檢定');ax.legend()
 save(14,f14)
 def f15(f,ax):
  z=pd.read_csv(J/'chapter7_joint_count_composition_bridge.csv').set_index('variable');p=pd.read_csv(A/'chapter7_batch1_count_composition_bridge_review.csv');p=p[p['sample'].eq('all456')].set_index('variable');xx=np.arange(3)
  for j,(data,col,label) in enumerate([(p,'fractional_AME_pp','原fraction'),(p,'count_derived_share_AME_pp','Batch1 I/O導出'),(z,'joint_share_AME_pp','TL10邊際導出')]):ax.scatter(data.loc[['osm_road_density','osm_major_road_ratio','junction_frequency'],col],xx+(j-1)*.1,label=label)
  ax.set_yticks(xx,['RD+5','MR+10pp','JF+1']);ax.axvline(0,color='gray');ax.set_xlabel('等里局部路口share AME（pp）；分母／規格不同');ax.legend()
 save(15,f15)
 def f16(f,ax):
  z=effects('M75-01');w=effects('M75-02');z=z[z.variable.eq('junction_frequency')].set_index('category').loc[JOINT];w=w[w.variable.eq('junction_frequency_JU')].set_index('category').loc[JOINT];x=np.arange(10);ax.scatter(z.CMR_percent,x-.1,label='J/L',color=COL[0]);ax.scatter(w.CMR_percent,x+.1,label='(J+U)/L',color=COL[1]);ax.set_yticks(x,JOINT);ax.axvline(0,color='gray');ax.set_xlabel('每+1節點/km：100×(CMR-1)；JU不是真值上界');ax.legend()
 save(16,f16,(12,8))
 def f17(f,ax):
  ax.remove();aa=f.subplots(1,3)
  for a,v in zip(aa,['osm_road_density','osm_major_road_ratio','junction_frequency']):
   for j,sid in enumerate(['M75-01','M75-03','M75-04']):z=effects(sid);z=z[z.variable.eq(v)].set_index('category').loc[JOINT];a.plot(z.CMR_percent,np.arange(10)+(j-1)*.12,'o',label=['pooled','2024','2025'][j],color=COL[j])
   a.set_yticks(range(10),JOINT);a.axvline(0,color='gray');a.set_title(LABEL[v]);a.set_xlabel('100×(CMR-1)；非獨立驗證');a.legend(fontsize=8)
  f.subplots_adjust(wspace=.45)
 save(17,f17,(17,9))
 def f18(f,ax):
  ax.axis('off');lines=['RD：五時段、十類及JU／兩年度皆正；晚峰相對較大，日間絕對件數較大。','JF：路口主值較明確；非路口晚間／深夜為負，JU及年度有轉向。','MR：十類count主值皆正，深夜百分比較大；原fraction刪區反證保持。','年齡：高齡晨間count負、其餘正；原T5與新count不是相同規格或估計目標。','資格：47獨立區塊、3小型人工fit；正式SE／CI／Wald／p均NA。','建議結束主要模型擴充；7.6僅案例規則，7.7另授權；正式83%，交付STOP。']
  for i,line in enumerate(lines):ax.text(.02,.92-i*.15,line,fontsize=12,va='top')
 save(18,f18,(15,7))
 csv('chapter7_batch2_figure_registry.csv',[dict(figure=f'F{n:02d}',title=TITLE[n],path=(folder(n)/f'F{n:02d}.png').relative_to(ROOT).as_posix(),sha256=sha(folder(n)/f'F{n:02d}.png'),formal_CI=False) for n in range(1,19)])

def evidence_and_handoff():
 evidence=[dict(FRQ='FRQ5',result='RD T5 CMR1.282925–1.351282；完整TL10皆正',meaning='普遍較高負擔伴隨幅度分布差異；晚峰百分比較大、日間絕對件數較大',counterevidence='無交通暴露／正式推論，不識別時段因果異質性',priority='Core'),dict(FRQ='FRQ6/9',result='JF T3-I1.054108，T4-O.991162、T5-O.987707',meaning='交會結構補充路口資訊；非路口不能單向解讀',counterevidence='JU非路口全轉正，四非路口格方向不一致',priority='Important supplement'),dict(FRQ='FRQ7',result='高齡T1count CMR.911787，T2 1.128757，T3 1.172390',meaning='比例較低不必然件數較低；count與原fraction還有JF/logA規格差異',counterevidence='晚峰原fraction負、新count-derived share正；不能全歸因estimand或推論當事人年齡',priority='Supplement'),dict(FRQ='FRQ8',result='RD平日/週末CMR1.310732/1.261390；JF1.034576/1.014430',meaning='日數標準化之有限條件描述',counterevidence='週末不等於國定假日；缺旅次目的，非通勤／休閒識別',priority='Supplement'),dict(FRQ='FRQ10',result='RD/MR十類J/JU/兩年度方向一致；JF四非路口格不同向',meaning='測量與年度反證須與主值同呈現',counterevidence='年度固定道路、非獨立驗證；所有點估計仍無CI',priority='Counterevidence')]
 csv('chapter7_batch2_evidence_matrix.csv',evidence)
 candidates=[dict(id='P05',question='RD是否普遍伴隨事故負擔？',actual='五時段CMR1.282925–1.351282；TL10皆正',meaning='道路量為核心；相對與絕對排序有別',limits='非交通風險／因果；展示增量固定',models='M74-01;M75-01',robustness='JU/2024/2025完整十格',figures='F03,F07,F10,F17',future_inference='完整RD時間負擔及有限位置對比',merge_with_Batch1='P02',Finding_approved=False),dict(id='P06',question='道路功能與時間／位置有何差異？',actual='MR深夜I/O CMR1.112112/1.151529',meaning='道路功能保留補充；深夜百分比不等於最大件數',limits='原MR fraction僅7/12刪區同向；非正式異質性檢定',models='M74-01;M75-01',robustness='JU與年度全列',figures='F04,F11,F13,F14',future_inference='少量研究導向跨類別對比',merge_with_Batch1='P01/P03',Finding_approved=False),dict(id='P07',question='JF提供哪些位置資訊與反證？',actual='JF路口1.016544–1.054108；晚間/深夜O為.991162/.987707',meaning='重要補充，不能取代RD或單向非路口故事',limits='JU使O皆正；四O年度或測量方向轉；原北投刪區反證保持',models='M75-01..04;Batch1',robustness='全定義／年度矩陣與原LODO',figures='F12,F16,F17',future_inference='JF I/O與完整時空聯合限制資格',merge_with_Batch1='P04',Finding_approved=False),dict(id='P08',question='件數、組成及模型率如何區分？',actual='Batch1JF count-share AME.738713pp vsfraction1.651481pp，上限.796138pp',meaning='條件數量比與fraction期望、模型規格不同；局部導數與精確FD分開',limits='131支持里不能外推456；不強迫模型加總',models='Batch1 I/O/fraction;M74;M75',robustness='解析及有限差分、原131支持',figures='F05,F07,F15',future_inference='先明定estimand與有限對比，無資格仍可描述',merge_with_Batch1='P03',Finding_approved=False)]
 csv('chapter7_batch2_poster_candidate_registry.csv',candidates);csv('chapter7_integrated_poster_blocks_proposal.csv',[dict(block=i+1,title=title,candidates=ids,approved=False) for i,(title,ids) in enumerate([('道路量的普遍負擔與時間尺度','P01/P02/P05'),('功能與交會結構的位置補充及反證','P03/P04/P06/P07'),('件數與比例的不同估計目標','P03/P08'),('穩健性及未取得推論資格的界線','P04/P07/P08')])]);ck('P17','FRQ5–10 evidence, at mostfournew candidates and integratedfourposter blocks saved; no newFinding')
 # Explicit full coefficient contrast matrices, not just verbal comparisons.
 R={};future=[]
 for sid,cats in [('M74-01',TIMES),('M75-01',JOINT)]:
  K=len(cats)
  for j,v in enumerate(VARS,1):
   rr=np.zeros((K,K*19))
   for k in range(K):rr[k,k*19+j]=1
   R[sid+'__'+v+'__all']=rr
   if K==10:
    diff=np.zeros((5,K*19))
    for k in range(5):diff[k,2*k*19+j]=1;diff[k,(2*k+1)*19+j]=-1
    R[sid+'__'+v+'__IminusO']=diff
 np.savez_compressed(J/'chapter7_future_coefficient_contrast_matrices.npz',**R)
 for label,description,q in [('FUT01','RD與原總負擔','Batch1 Ntop'),('FUT02','RD完整T5負擔','M74-01 RD all5'),('FUT03','RD路口／非路口之完整時間差','M75-01 RD IminusO5'),('FUT04','JF路口／非路口之完整時間差','M75-01 JF IminusO5'),('FUT05','JF完整TL10聯合負擔','M75-01 JF all10')]:future.append(dict(candidate=label,question=description,source=q,based_on='Explicit research questions, not point-estimate significance selection',approved_family=False,formal_test_executed=False))
 csv('chapter7_future_primary_contrast_candidates.csv',future)
 write(A/'chapter7_unit76_case_selection_handoff.json',{'status':'Rules only; no cases chosen or maps produced','proposed_rules':['Same-district, pre-frozen supported131, nearest original population/age controls; compareRD±2.5 anddifferentJF','SameRD bandand population controls, differentMR; report availablepairs before viewing outcomes','Freeze deterministic villageID tie-break andU/leverage strata before outcome narratives'],'data':['Original456 road/population variables','Frozen131 support and exclusion registry','U/leverage diagnostics'],'actual_formal_cases_selected':0,'no_outcome_based_selection':True,'requires_student_authorization':True})
 options=[dict(option='最小',benefit='核心反證審查及有限地理敏感度；無新正式推論承諾',method_tests_proposed=0,MC_fit_budget_proposed=0,bootstrap_draws_proposed=0,real_refit_budget='另議且事前凍結；不在本輪執行',stop='資料／有限解或範圍不合格即停止受影響比較'),dict(option='建議',benefit='前項＋少量N/T5或位置核心的時間bootstrap資格',method_tests_proposed=8,MC_fit_budget_proposed=2000,bootstrap_draws_proposed=499,real_refit_budget='先one-step對照完整重擬；若需每draw完整fit，依1/5/10區塊乘數另定預算',stop='時間DGP/typeI/coverage或one-step精度未達事前門檻，正式量維持NA'),dict(option='完整',benefit='多類聯合限制與更完整時間制度校準',method_tests_proposed=12,MC_fit_budget_proposed=5000,bootstrap_draws_proposed=999,real_refit_budget='須按optimizer block計算；不能把一次draw當一次模型工作',stop='季節/跨年/共同衝擊及永久空間異質性適用未建立則停止推論搜尋')]
 csv('chapter7_temporal_bootstrap_readiness.csv',options);write(A/'chapter7_unit77_readiness.json',{'options':options,'theory_limits':['固定城市條件時間過程目標與空間超母體不同','731日需處理星期/季節/跨年制度；完整全市共同日期區塊','未知相依範圍；數值PSD不保證coverage','時間bootstrap不能自動處理永久空間異質性或OSM測量誤差'],'new_fit_or_draw_budget_current':0,'authorized':False,'describable_without_inference':'完整count/fraction/FD/日曆標準化及反證可描述，不可用NA當無關聯','recommendation':'結束主要實證模型擴充；優先最小或有限建議方案，須人工核准'})
 write(A/'chapter7_temporal_joint_inference_handoff.json',{'status':'Deferred to separately authorized7.7','model_registry':'chapter7_batch2_model_result_resolution_registry.csv','saved':['Perblock X,y,theta,score,H,sampleID,classindicator,calendar/validdenominator','AnalyticAME/FD/CMR gradient','Fullcomposition parameterJacobian andreportingincrement derivative','Explicit crossclass coefficientR matrices','333336 daily completeTL10 layer and44212 record/year/date/village/time/location mapping'],'data_validation':read(A/'chapter7_temporal_data_validation.json'),'contrast_candidates':'chapter7_future_primary_contrast_candidates.csv','joint_calendar_resampling':'One commondateblock selection for all456 villages, rebuild own numerator/denominator synchronously','no_bootstrap_executed':True,'no_formal_family_approved':True});ck('P18','Unit7.6 X-only rules and7.7 boundedcost/validation/contrast proposals saved; zero futureunit execution')

def project():
 before=(A/'PROJECT_before_batch2.bin').read_bytes();s=before.decode('utf-8');oldrows=[next(x for x in s.splitlines() if x.startswith('| '+key+' |')) for key in ['Current task / target variables','Assignment constraints']];newrows=['| Current task / target variables | Chapter7 Batch2：學生驗收7.1–7.3，正式進度83%；RD維持核心、JF重要補充。7.4–7.5完整T5／WD2／TL10六規格、47區塊數值合格，技術交付待學生審查；交付即STOP。 |','| Assignment constraints | 前序174＋73有效模型與歷史嘗試完整保留；本輪上限47主要optimizer＋6修復＝53，實際47真實＋3小型人工、修復0。正式推論NA、bootstrap／MC／covariance搜尋／Git寫入0；7.6–7.8未執行，87%須學生另驗收。 |'];repl=dict(zip(oldrows,newrows))
 for oldr,newr in repl.items():s=s.replace(oldr,newr,1)
 append='\n\n## Chapter7 Batch2 — 時間與位置聯合負擔（2026-12-03）\n\n學生正式驗收7.1–7.3及限制，採用2%／3%／3%權重，正式83%；7.4／7.5各2%之87%僅在後續學生驗收後登錄。正式中英文題目保持。\n\n前序count/fraction橋接唯讀核對：JF count-derived AME.738713pp、局部界.796138pp，原fraction1.651481pp；estimand與自由面積規格不同，並未重擬。131支持里集合保持。\n\n完整T5、WD2及TL10六規格以47個獨立19參數PPML區塊估計；原數值門檻通過，3人工測試、修復／失敗0。RD五時段與十類為正；JF非路口測量及年度反證完整保留。正式SE／CI／Wald／p仍NA。新日×里層不覆寫原6.5B資料；沒有國定假日外部來源、三重交叉研究或bootstrap。\n\n[完成報告](report/chapter7_batch2_completion_report.md)／[時間Notebook](finding/taipei_temporal_accident_burden.ipynb)／[聯合Notebook](finding/taipei_joint_spatiotemporal_accident_burden.ipynb)／[最終交接](finding/assets/taipei_temporal_accident_burden/chapter7_batch2_student_decision_handoff.json)。\n\n### Data Artifacts — Chapter7 Batch2\n\n| Dataset | Role | Data file | Documentation | Processing notebook | Verification | SHA-256 |\n| --- | --- | --- | --- | --- | --- | --- |\n'
 for r in read(A/'chapter7_temporal_data_validation.json')['files']:
  append+=f"| {Path(r['path']).name} | {'sufficient statistics' if '.gz' in r['path'] else 'source lineage audit' if 'mapping' in r['path'] else 'analysis'} | [{Path(r['path']).name}]({r['path']}) | [共用文件](data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_documentation.ipynb) | [處理Notebook](data/code/prepare_chapter7_temporal_joint_datasets.ipynb)／[實際producer](data/code/chapter7_batch2_preparation.py) | 重開SHA／keys／原件數／時間位置閉合，{r['rows']}×{len(r['columns'])} | `{r['sha256']}` |\n"
 append+='\n### Key Contributions — Chapter7 Batch2（Pending）\n\n| Name | Contribution | Commit reference |\n| --- | --- | --- |\n| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM為預定職責；個別人工未確認）；Codex協助 | 唯讀橋接核對、隔離資料、模型／反證、圖表／Notebook、獨立驗證與交接；學生／教授／全組驗收分開 | 待提交；學生VS Code自行stage／commit／push；Codex無Git寫入 |\n\n本批次交付即STOP。海報候選不是Finding；7.6案例與7.7推論只交接，未啟動。\n'
 (ROOT/'PROJECT.md').write_bytes((s+append).encode('utf-8'));write(A/'PROJECT_change_record.json',{'starting_SHA':hashlib.sha256(before).hexdigest(),'replacements':repl,'append_text':append,'only_two_current_rows_and_append':True})

def mdtable(d):return d.to_markdown(index=False,floatfmt='.6g')
def reports():
 t=effects('M74-01');wd=effects('M74-02');main=effects('M75-01');bridge=pd.read_csv(A/'chapter7_temporal_composition_bridge.csv');jointbridge=pd.read_csv(J/'chapter7_joint_count_composition_bridge.csv');sparse=pd.read_csv(A/'chapter7_temporal_joint_sparsity_diagnostics.csv');sup=pd.read_csv(A/'chapter7_batch1_support_exclusions.csv');rat=pd.read_csv(J/'chapter7_joint_relative_association.csv');raw=pd.read_csv(A/'chapter7_temporal_outcome_reconciliation.csv');add=pd.read_csv(J/'chapter7_joint_model_additivity_summary.csv');counter=pd.read_csv(J/'chapter7_joint_counterevidence_registry.csv')
 summary='本批次已完成Unit7.4–7.5完整T5、平日週末及時間×位置六項研究規格，47個獨立PPML區塊與3次小型人工方法測試皆通過原數值門檻，沒有失敗或修復。道路密度與事故負擔的正向條件關聯遍及五時段及路口／非路口；晚尖峰相對百分比較大，日間則因基準件數較多而有較大絕對負擔。J/L提供較明確的路口補充資訊，非路口晚間及深夜的主值略負，但J+U與年度比較出現轉向，不能形成穩定的保護或風險敘事。主要道路比例在深夜的相對關聯較大，仍須保留原比例研究刪區反證。計數導出比例與原fraction模型目標及自由面積規格不同；先前約0.80pp上限與1.65pp之差已據原參數解釋。建議結束主要實證模型擴充，將道路量、位置補充、相對與絕對尺度整合為有限海報主軸。固定道路快照、無交通暴露與尚未建立的可靠推論限制保持，正式SE、CI與p均NA。正式進度83%，87%待學生驗收；7.6以後僅交接未執行。'
 text='# Chapter7 Batch2 — Unit7.4–7.5 Completion Report\n\n2026-12-03；繁體中文；ModeA saved-output review；**技術交付待人工審查，正式83%；完成即STOP。**\n\n## A. Executive Summary\n\n'+summary+'\n\n## B. Previous Evidence Review\n\n'+(A/'chapter7_batch1_evidence_review_addendum.md').read_text(encoding='utf-8')+'\n\n'+mdtable(pd.read_csv(A/'chapter7_batch1_count_composition_bridge_review.csv').query("variable=='junction_frequency'"))+'\n\n'
 text+='原JF P25=6.1773140722、P75=9.5802242765、IQR=3.4029102043。131里平均RD24.0051，相較456里25.9082；平均MR.046799相較.076480，JF8.075116相較7.846955。全部控制、面積與U之mean/SD/quantile另表。排除原因依原鄰里不足或端點不在局部支持分開，未另選更有利集合。\n\n'+mdtable(sup.groupby(['district_name','exclusion_reason']).size().reset_index(name='villages'))+'\n\n'+mdtable(pd.read_csv(A/'chapter7_batch1_common_support_review.csv'))+'\n\n'
 text+='## C. Unit7.4 — Temporal Accident Burden\n\n全456里，原五核心X＋JF＋自由logA＋區碼FE，參照63000010；每區塊19參數，T5共95，WD2共38。採可分離區塊估計，非增加獨立里數；每區塊單位工作權重和456獨立查score/H。全部原合法count零保留。\n\n展示增量：RD+5 km/km²、MR+10pp、JF+1節點/km、人口密度+10000/km²、高齡比+10pp、幼年比+5pp。以下CMR為exp(展示增量係數)，不是交通風險比。\n\n'+mdtable(t.pivot(index='category',columns='variable',values='CMR').reindex(TIMES).reset_index())+'\n\n'+mdtable(pd.read_csv(A/'chapter7_temporal_count_model_results.csv'))+'\n\n'+mdtable(t[['category','variable','CMR_percent','AME_count','FD_count','AME_day','AME_hour']])+'\n\n'
 text+='完整T5：晨間06–09、日間09–17、晚峰17–19、晚間19–22、深夜22–06，左閉右開、跨午夜仍屬原事故發生日曆日；不覆寫A8的07–09。五時段時長3/8/2/3/8小時，pooled731日。T5總件數44,212；位置未知15只從TL10排除，時段差依序1/9/1/3/1件，逐里／年度差皆保存。\n\nRD五時段CMR均正，最大晚峰1.351282；日間基準20,455件，精確FD及局部AME較大，不能只依百分比選『最重要』時段。每觀測小時另標準化，仍不是車流暴露率。JF主要T1–T3約3–3.75%、深夜僅約.64%；MR深夜約12.72%較大，卻不等於最大額外件數。\n\n高齡比晨間count CMR.911787，其餘四時段皆正；日間1.128757支持『較高日間數量』的有限描述。原晚峰fraction AME−1.127261pp，這次count CMR1.172390、count-derived share+1.051216pp，不能說全部一致。幼年比五count皆正，但組成可含負向。原fraction未加JF及自由logA，差異同時涉及目標與規格，不能全部歸因比例／count。人口環境不等於當事人年齡或居住地。\n\n'+mdtable(bridge)+'\n\n平日523日34,488件、週末208日9,724件；全市平均65.9426／46.75件每日。週末僅六日，不是完整假日。WD2固定logD offset與類別截距可互換，只是數學重表達，未當額外穩健性。\n\n'+mdtable(wd[['category','variable','CMR','AME_day','FD_day','days','outcome_mean','fitted_mean']])+'\n\n每日AME為等里每日觀測件數導數；不識別通勤／休閒旅次目的，未做平週末×時段×位置三重研究。\n\n'
 text+='## D. Unit7.5 — Joint Spatiotemporal Accident Burden\n\n完整十類44197件，每規格190參數，十個19參數區塊；仍為456里。所有pooled／JU／兩年度正事故數至少2q、positive-y rank19、無全零FE，保留完整分類，沒有事後合併。最小正事故里數與零比例詳稀疏表；操作閘門不替代估計曲率或推論資格。\n\n'
 for v,label in [('osm_road_density','RD'),('osm_major_road_ratio','MR'),('junction_frequency','JF')]:
  z=main[main.variable.eq(v)].copy();z['time_class']=z.category.str[:2];z['location']=z.category.str[-1];text+='### Matrix '+label+'\n\n'+mdtable(z.pivot(index='time_class',columns='location',values='CMR').reindex(TIMES).reset_index())+'\n\n'
 text+='完整CMR百分比、AME、精確FD、日／小時單位及全部人口控制另完整CSV。\n\n'+mdtable(main[['category','variable','CMR','AME_count','FD_count','AME_day','AME_hour']])+'\n\n'+mdtable(rat[rat.variable.isin(['osm_road_density','osm_major_road_ratio','junction_frequency'])][['time_class','variable','I_CMR','O_CMR','R','I_AME','O_AME','I_FD','O_FD']])+'\n\nR=exp(θI−θO)，只表示相同展示增量下路口／非路口條件數量比倍率，不是正式係數差異檢定。RD晚峰I1.390271/O1.304273、深夜I1.331149/O1.239348；相對I較大不等於最大絕對負擔，日間I FD7.946207、O5.145570件較大。\n\nJF路口五時段皆正（1.016544–1.054108），非路口晚間.991162、深夜.987707略負；絕對AME只有−.041992／−.040310件每里兩年，不能過度解讀。131支持里JF P25→P75，日間I標準化FD+4.088344件，晚間及深夜O−.132527／−.123959件；只適用原131里，沒有工程介入解釋。\n\n模型導出四種分母：joint mu_tl/sumall、time margin、I|T、T|I均保存，完整p範圍0–1／sum1、解析梯度sum0及有限差分另獨立核對。它們是條件count均值之比，非直接估計的fraction期望。\n\n'+mdtable(jointbridge)+'\n\n跨層級逐里差、絕對／相對差及各比較差最大的10里保存，僅作診斷，不是提前選定地理案例。\n\n'+mdtable(add)+'\n\n全市位置邊際差接近0源自截距score校準，不等於逐里閉合；聯合加總相對獨立V模型最大差8.149430件。TL10時間邊際對T5差共15件，還有不同類別投影造成的逐里差。未重分配預測以強迫相等。加總finite CMR由每里原mu加權exp(theta)，分等里平均倍率與全體預測數加權倍率，沒有直接平均類別CMR冒充單一總量係數。\n\n'
 text+='## E. Robustness and Counterevidence\n\n'+mdtable(counter)+'\n\nRD及MR十格在J/JU／兩年度皆正，不代表正式穩定性或獨立驗證。JF非路口T1、T3、T4、T5至少有定義或年度方向不一致；JU下十格皆正。T1-O從2024 .975490到2025 1.043231；T3-O 1.030240→.998673；T4-O .963828→1.021068；T5-O .958353→1.019522。保留反證，不挑較有利Node定義。\n\n原非路口刪北投反向、原MR fraction僅7/12刪區同向及J/JU幅度敏感均保留，本次未新增LODO。2024為366日、2025為365日；count模型都456里，零值保留，年度AME／FD以每日或每小時標準化後比較；原年度人口、固定道路快照不能當道路變化。沒有模型數值不合格，沒有受阻類別或額外修復；正式推論仍不合格。\n\n'
 text+='## F. Research Interpretation\n\n1. RD主要伴隨普遍較高的事故負擔，並有晚峰相對較大／日間絕對較大的描述輪廓，不能稱已證明統計異質性。\n2. JF在路口有較清楚的時間與位置補充，非路口的近零、負向與定義／年度轉向限制其普遍性。\n3. MR可保留功能組成描述，深夜相對值較大；原fraction／地理反證限制單向故事。\n4. Count研究增加了比例的解讀深度：比例變化不能直接推出件數增減，conditional mean ratio與fraction期望也不同。\n5. 核心保留RD的普遍負擔、時間尺度、JF路口補充及全部反證。\n6. 年齡與平日週末為補充；近零非路口／每事故受傷、碰撞研究降優先，不擴張為個人年齡風險。\n7. 建議結束主要實證模型擴充，先整合證據；7.6／7.7只提出有限方案，不無限搜尋新分類、模型或推論方法。\n\n'
 text+='## G. Poster Candidates\n\n'+mdtable(pd.read_csv(A/'chapter7_batch2_poster_candidate_registry.csv'))+'\n\n'+mdtable(pd.read_csv(A/'chapter7_integrated_poster_blocks_proposal.csv'))+'\n\n八個候選合併為四個成果區塊提案；不核准Finding、不製作最終海報。\n\n## H. Next Steps\n\n7.6只提同區／人口控制近似、RD相近而JF／MR不同的X-only選擇規則，凍結tie-break與支持條件後才看Outcome；本次未選正式案例、未做案例地圖或敘事。7.7以全456里共同日期區塊、原731日充分統計同步重算各分母，須處理星期、季節與跨年制度；時間重抽樣不能消除永久空間異質性或OSM誤差。\n\n'+mdtable(pd.read_csv(A/'chapter7_temporal_bootstrap_readiness.csv'))+'\n\n所列8/12人工方法、2000/5000 MC及499/999draw均為未授權提案，MC亦按實際optimizer區塊計費；若逐draw完整重擬，少量draw也可能乘5或10區塊，須另訂可負擔總量。先驗one-step與完整重擬精度，不能以近似抽樣冒稱完整bootstrap。若時序制度／校準／有限解不過，停止該推論，正式量維持NA；已有界描述仍可呈現。\n\n'
 text+='## I. Verification\n\n六研究規格、47獨立參數區塊與47真實optimizer；3小型人工fit、修復0、失敗0，未用額度不轉移。上限47＋6修復＝53真實calls、12人工；前序refit0、新MC0、bootstrap0、covariance搜尋0。總歷史真實嘗試由295加47至342，唯一有效模型由247加47至294；這不代表新增正式假說。原174及73模型、失敗紀錄、原11比較與Holm家族完整保護。\n\n原DampedNewton helper及數值門檻SHA保持，每類用score infinity／456≤1e-7，不用4560稀釋；H特徵值、condition、theta及positive-y finite-solution支持另檢查。人工fit使用原X但人工整數反應，驗offset、零值及序列化；沒有新堆疊optimizer，目標可分離等價以算式核對，不用真實免費重擬除錯。\n\n獨立Validator另以原事件Counter／Python日期與hour分類、逐列score／outer-product H、中心差分AME/FD/組成梯度、R／加總倍率及前序expected pins核對；實際斷言數、Notebook乾淨執行／圖數／SHA見最終清冊。ModeA只讀saved outputs，不為review重擬；FullModeB與跨機器未驗證。原CSV／ZIP／來源權利限制保持；無新外部來源、套件、環境／ACL／安全變更。\n\nGit僅讀，起始main/HEAD/cached origin保持07e4c28cae14de444481a502b8728eb9a2b98352、stage空，原未提交6.5B及Batch1與本輪並存；cached ref不是即時push證據。PROJECT只更新兩現行列及本輪追加，還原後歷史bytes完全一致。三共同作者詹明翰／謝子詮／曾翊涵及DA／DE／PM預定職務保持；Codex協助實作與核對，不冒稱個別人工或教授／全組驗收。\n\n## J. Final Student Decisions\n\n待學生審查7.4／7.5與限制、是否驗收後將83%更新87%、四區塊海報整合、是否採有限7.6／7.7方案。正式題目不改、新Finding未核准。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Chapter 7 Batch 2 temporal and joint accident burden analysis`。\n\n## K. STOP\n\n**本批次保存交付即STOP。** 正式83%；87%只是驗收後建議。7.6–7.8、Chapter8／9未執行。\n'
 (ROOT/'report/chapter7_batch2_completion_report.md').write_text(text,encoding='utf-8');(ROOT/'report/chapter7_batch2_three_minute_research_summary.md').write_text('# Chapter7 Batch2 三分鐘摘要\n\n'+summary+'\n\n'+mdtable(t.pivot(index='category',columns='variable',values='CMR').reindex(TIMES).reset_index())+'\n\n主要限制：JF非路口四格轉向、原fraction目標及模型規格有別、正式推論NA。建議結束主要擴充，待學生選有限案例／推論工作。\n',encoding='utf-8')
 for dest,title,part in [(A,'chapter7_temporal_accident_burden_completion.md','C. Unit7.4'),(J,'chapter7_joint_spatiotemporal_accident_burden_completion.md','D. Unit7.5')]:
  body=text.split('## '+part)[1].split('## '+('D.' if dest==A else 'E.'))[0];s='# '+part+body+'\n\n完整反證、解讀與交接見`report/chapter7_batch2_completion_report.md`；正式推論NA，技術學生驗收Pending，83%保持。\n';(dest/title).write_text(s,encoding='utf-8');(ROOT/'report'/title).write_text(s,encoding='utf-8')

if __name__=='__main__':
 if '--figures' in sys.argv:figures()
 if '--handoff' in sys.argv:evidence_and_handoff()
 if '--project' in sys.argv:project()
 if '--reports' in sys.argv:reports()
