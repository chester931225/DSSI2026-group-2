"""Post-shortlist descriptive comparisons. No fitting, GIS or inference."""
import json,itertools
import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score
import unit57_control as g
import unit57_models as m
O=g.OUT
B=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
C=['observed_accident_count','injuries_observed_sum','mean_injuries_per_accident','mean_annual_observed_accidents_per_fixed_km2']
def readcsv(name):return pd.read_csv(O/name,dtype={'village_id':str})
def csv(name,df):df.to_csv(O/name,index=False,encoding='utf8',lineterminator='\n')
def entropy(p):
 p=np.asarray(p);p=p[p>0];return float(-np.sum(p*np.log(p)))
def cross(a,b):
 aa=np.unique(a);bb=np.unique(b);t=np.array([[np.sum((a==i)&(b==j)) for j in bb] for i in aa]);p=t/t.sum();ha=entropy(p.sum(1));hb=entropy(p.sum(0));hj=entropy(p.ravel())
 return {'N':len(a),'row_labels':aa,'column_labels':bb,'counts':t,'row_shares':t/t.sum(1)[:,None],'column_shares':t/t.sum(0)[None,:],'ARI':adjusted_rand_score(a,b),'NMI':normalized_mutual_info_score(a,b),'H_column_given_row_nats':hj-ha,'H_row_given_column_nats':hj-hb,'sparse_cells_lt5':int((t<5).sum()),'min_cell_N':int(t.min()),'zero_cells':int((t==0).sum()),'not_single_combined_model':True}
def describe(x,total):
 x=np.asarray(x,float);x=x[np.isfinite(x)];n=len(x)
 if not n:return {'N':0,'missing':total,'mean':None,'median':None,'SD':None,'Q1':None,'Q3':None,'P5':None,'P95':None,'min':None,'max':None,'zero':0}
 return dict(N=n,missing=total-n,mean=x.mean(),median=np.median(x),SD=x.std(ddof=1) if n>1 else None,Q1=np.quantile(x,.25),Q3=np.quantile(x,.75),P5=np.quantile(x,.05),P95=np.quantile(x,.95),min=x.min(),max=x.max(),zero=int((x==0).sum()))
def effect(a,b,edges):
 a=np.asarray(a,float);b=np.asarray(b,float);a=a[np.isfinite(a)];b=b[np.isfinite(b)];na=len(a);nb=len(b);s=None;reason=None
 if min(na,nb)<2:reason='N<2'
 else:
  s=np.sqrt(((na-1)*a.var(ddof=1)+(nb-1)*b.var(ddof=1))/(na+nb-2))
  if s==0:reason='zero pooled SD'
 mean=a.mean()-b.mean() if na and nb else None;med=np.median(a)-np.median(b) if na and nb else None
 smd=mean/s if reason is None else None;xx=np.unique(np.r_[a,b]);cdf=lambda z:np.searchsorted(np.sort(z),xx,side='right')/len(z)
 return dict(N1=na,N2=nb,mean1=a.mean() if na else None,mean2=b.mean() if nb else None,SD1=a.std(ddof=1) if na>1 else None,SD2=b.std(ddof=1) if nb>1 else None,median1=np.median(a) if na else None,median2=np.median(b) if nb else None,mean_difference=mean,median_difference=med,pooled_SD=s,signed_SMD=smd,absolute_SMD=abs(smd) if smd is not None else None,undefined_reason=reason,histogram_overlap=np.minimum(np.histogram(a,edges)[0]/na,np.histogram(b,edges)[0]/nb).sum() if na and nb else None,ECDF_max_difference=np.max(np.abs(cdf(a)-cdf(b))) if na and nb else None)
def run():
 g.authorize('evaluate');g.verify_previous();data=m.load();d=data['Pooled'];ids=d.village_id.tolist();raw,meta,old,arrays=m.original();ass=readcsv('candidate_model_assignments.csv');metrics=readcsv('candidate_model_metrics.csv');profiles=g.read(O/'candidate_model_profiles.json');short=g.read(O/'candidate_model_shortlist.json');selected=[v for x in short['families'].values() for v in x['models']];shortsha=g.sha(O/'candidate_model_shortlist.json')
 labels={mid:x.sort_values('village_id').label.to_numpy(int) for mid,x in ass.groupby('model_id')};labels.update({mid:np.array(old[mid]['original_labels']) for mid in ['A-M03-K3','A-M04-K2']})
 pairs=set()
 for time in ['T5','T24']:
  for k in g.KS:pairs.add((f'U57-{time}-K{k}',f'U57-C4-K{k}'))
  for a in short['families'][time]['models']:
   for b in short['families']['C4']['models']:pairs.add((a,b))
 for oldmid in ['A-M03-K3','A-M04-K2']:
  for mid in profiles:pairs.add((oldmid,mid))
 crossrows=[];crossfull={}
 for a,b in sorted(pairs):
  z=cross(labels[a],labels[b]);crossfull[a+'__'+b]=z;crossrows.append(dict(model_a=a,model_b=b,**{k:z[k] for k in ['N','ARI','NMI','H_column_given_row_nats','H_row_given_column_nats','sparse_cells_lt5','min_cell_N','zero_cells']}))
 csv('cross_view_comparison.csv',pd.DataFrame(crossrows));g.save('cross_view_matrices.json',crossfull)
 # No numerical equivalence of native cluster IDs across alpha choices.
 raws=[];rawassign=[];rawprof={};interpret=[];withheld=[];curve=[];case=[]
 for mid,pr in profiles.items():
  fam=pr['family'];k=pr['K'];N=m.counts(d,fam);P=m.composition(N)[0];y=labels[mid];model=g.read(O/'models'/(mid+'-raw.json'));ry,_,_=m.predict(N,model);al,mp,tab=m.align(y,ry,k);small=N.sum(1)<20
  raws.append(dict(model_id=mid,aligned_changed_N=int((al!=y).sum()),unmapped_N=int((al<0).sum()),N_lt20=int(small.sum()),changed_lt20=int(((al!=y)&small).sum()),changed_ge20=int(((al!=y)&~small).sum()),mapping=json.dumps(mp),positive_overlap_table=json.dumps(tab.tolist())))
  rawprof[mid]={'raw_model_groups':[{'native_label':int(j),'N':int((ry==j).sum()),'raw_mean':P[ry==j].mean(0),'raw_median':np.median(P[ry==j],axis=0)} for j in range(k)]}
  for i,v in enumerate(ids):rawassign.append(dict(model_id=mid,village_id=v,alpha10_label=y[i],alpha0_native_label=ry[i],alpha0_aligned_label=al[i],mapped=bool(al[i]>=0)))
  med=metrics[metrics.model_id.eq(mid)].iloc[0]
  for group in pr['groups']:
   j=group['cluster'];mask=y==j;mean=np.array(group['raw_mean']);city=P.mean(0);delta=mean-city
   if fam=='C4':names=['追撞','側撞','人車代理','其他有效'];top=int(np.argmax(delta));name=names[top]+'相對偏高組'
   elif fam in ['T5','TC20']:
    tm=np.array(group['T5_mean']);cm=d[[f'T5_{v}_raw' for v in range(5)]].mean().to_numpy();top=int(np.argmax(tm-cm));name=['晨間06–09','日間09–17','晚峰17–19','晚間19–22','深夜22–06'][top]+'相對偏高組'
    if fam=='TC20':name+='／'+['追撞','側撞','人車代理','其他有效'][int(np.argmax(np.array(group['C4_mean'])-d[[f'C4_{v}_raw' for v in range(4)]].mean().to_numpy()))]+'相對偏高'
   else:
    top=int(np.argmax(delta));name=f'{top:02d}時附近相對偏高組'
   # Names are comparative to the full city on the same equal-village raw measure.
   group['candidate_name']=name+f'（候選原群{j}）';group['name_status']='provisional; no formal model/name adoption';group['naming_reference']='pooled city equal-village raw mean';group['per_hour_T5_relative_frequency']=np.array(group['T5_mean'])/np.array(g.HOURS)
   if fam=='C4':scorefeature=int(np.argmax(delta));hold=float(np.mean(P[mask,scorefeature]>city[scorefeature]))
   elif fam in ['T5','T24']:scorefeature=int(np.argmax(delta));hold=float(np.mean(P[mask,scorefeature]>city[scorefeature]))
   else:scorefeature=int(np.argmax(delta));hold=float(np.mean(P[mask,scorefeature]>city[scorefeature]))
   group['fraction_members_above_city_on_largest_positive_raw_cell']=hold;group['largest_positive_raw_cell_index']=scorefeature
   for role in ['representative','boundary']:
    v=group[role+'_village_id'];ix=ids.index(v);case.append(dict(model_id=mid,cluster=j,role=role,village_id=v,district=meta.iloc[ix].district_name,village=meta.iloc[ix].village_name,valid_N=int(N[ix].sum()),raw_curve=json.dumps(P[ix].tolist()),label_same_as_group=int(y[ix])==j))
   for hour,val in enumerate(group['T24_mean']):curve.append(dict(model_id=mid,cluster=j,hour=hour,mean_share=val,weekday_conditional=group['weekday_curve'][hour],weekend_conditional=group['weekend_curve'][hour],weekday_pooled=group['weekday_aggregate_curve'][hour],weekend_pooled=group['weekend_aggregate_curve'][hour]))
   for feature in g.F:
    a=raw.loc[mask,feature].to_numpy();role='withheld'
    if fam in ['T5','T24'] and feature in g.F[:4]:role='derived or overlapping temporal dimension; not withheld validation'
    if fam=='C4' and feature in g.F[5:]:role='included collision dimension; not withheld validation'
    if fam=='TC20' and feature not in ['intersection_ratio','weekend_ratio']:role='derived/overlapping joint margins; not withheld validation'
    withheld.append(dict(model_id=mid,cluster=j,feature=feature,role=role,**describe(a,int(mask.sum()))))
   if fam=='C4':
    for hour in range(24):withheld.append(dict(model_id=mid,cluster=j,feature=f'hour_{hour:02d}',role='withheld same-source temporal description',**describe(d.loc[mask,f'T24_{hour}_raw'],int(mask.sum()))))
  interpret.append(dict(model_id=mid,conceptual_coherence='Strong' if fam!='TC20' else 'Moderate',profile_clarity='Moderate' if fam in ['T5','C4'] else 'Limited',naming_clarity='Moderate' if fam in ['T5','C4'] else 'Limited',within_group_consistency='Limited',explanation_burden='Moderate' if fam in ['T5','C4'] else 'High',temporal_reliability='Limited',reader_understanding='Not assessable',evidence=f"nativeSil={med.silhouette:.3f}; annualARI={med.annual_ARI:.3f}; membership fractions retained in full profiles",rubric_basis='transparent research judgement; no reader experiment; no summed score'))
 csv('raw_smoothing_alignment.csv',pd.DataFrame(raws));csv('raw_candidate_assignments.csv',pd.DataFrame(rawassign));g.save('raw_candidate_profiles.json',rawprof);g.save('candidate_model_profiles.json',profiles);csv('candidate_representative_boundary_cases.csv',pd.DataFrame(case));csv('candidate_full_hourly_profiles.csv',pd.DataFrame(curve));csv('withheld_feature_descriptions.csv',pd.DataFrame(withheld));csv('interpretability_assessment.csv',pd.DataFrame(interpret))
 # External numerical access happens only after the shortlist has been frozen.
 g.authorize('external_shortlist');g.log('limited_external_read',shortlist_sha256=shortsha,selected_models=selected,allowed_variables=B+C)
 src=g.ROOT/'data/processed/taipei_final_analytical_pooled.csv';e=pd.read_csv(src,usecols=['specification','village_id']+B+C,dtype={'village_id':str});e=e[e.specification.eq('S0')].set_index('village_id').loc[ids];assert len(e)==456 and e.index.is_unique
 extstats=[];effects=[];distribution={};extmodels=selected+['A-M03-K3','A-M04-K2']
 for feature in B+C:
  x=e[feature].to_numpy();finite=x[np.isfinite(x)];edges=np.linspace(finite.min(),finite.max(),21);distribution[feature]={'edges':edges,'source':src.relative_to(g.ROOT).as_posix(),'source_sha256':g.sha(src),'valid_N':len(finite),'city':describe(x,456),'group_values':{}}
  for mid in extmodels:
   y=labels[mid];distribution[feature]['group_values'][mid]={}
   for j in sorted(set(y)):
    mask=y==j;extstats.append(dict(model_id=mid,cluster=int(j),variable=feature,**describe(x[mask],int(mask.sum()))));distribution[feature]['group_values'][mid][str(j)]=x[mask]
   for a,b in itertools.combinations(sorted(set(y)),2):
    if mid=='A-M04-K2':a,b=b,a
    z=effect(x[y==a],x[y==b],edges);effects.append(dict(model_id=mid,variable=feature,comparison=f'{a}-{b}',**z))
 csv('limited_external_descriptive_statistics.csv',pd.DataFrame(extstats));csv('limited_external_pairwise_effects.csv',pd.DataFrame(effects));g.save('limited_external_distributions.json',distribution)
 g.save('limited_external_scope.json',{'shortlist_sha256':shortsha,'selected_models':selected,'historical_reference_models':['A-M03-K3','A-M04-K2'],'allowed_variables':B+C,'all_fixed_pairs':True,'no_external_selection_or_tuning':True,'source':src.relative_to(g.ROOT).as_posix(),'source_sha256':g.sha(src),'B2_or_additional_B3_read':False,'same_accident_source_not_independent_validation':True})
 assert g.sha(O/'candidate_model_shortlist.json')==shortsha
 # Report all options, retain immutable historical models until human decision.
 options=[
 ('A','保留原M03/M04正式基準','既有多面向資訊壓縮、全Chapter5已完成；同K的A8/路口保留較完整','概念橫跨時地型態，原群低分離；不能自稱自然型','低','目前正式狀態保留，非宣稱原模型最佳'),
 ('B','時間分類為主','T5粗曲線較清楚、K2 subsample穩定','T5年度ARI0.043；碰撞與路口資訊大幅損失，不能稱通勤','中至高','不建議直接替換'),
 ('C','碰撞分類為主','C4四類互斥，K2/3較易說明與區隔','年度ARI最高仍僅0.156；時間與路口資訊損失；alpha敏感','中至高','可作說明性補充，暫不正式替換'),
 ('D','聯合分類為主','真實聯合20格及殘差資訊可量化','稀疏、原生Sil低、命名負擔高、年度弱；新增殘差保留有限','高','不建議直接替換'),
 ('E','時間／碰撞分開分類','各自問題清楚，交叉矩陣保留互補性','交叉細胞與兩套標籤增加敘事；年度弱、不保留原路口資訊，非一個模型','高','可供後續研究設計選項，未證明優於全部其他方案'),
 ('F','分群降為次要描述工具','全部候選年度低、抽樣及平滑敏感；有限類型可輔助連續輪廓說明','可能降低敘事簡潔，直接關聯研究仍需方法與授權；本次無Chapter6實證','中至高','建議供學生採決；不是已核准變更')]
 od=[dict(option=a,architecture=b,support=c,counter=d,additional_cost=e,recommendation=f) for a,b,c,d,e,f in options];g.save('research_architecture_options.json',od)
 ledger=g.read(O/'unit57_fit_ledger.json');total=sum(x.get('seconds',0) for x in ledger['fits'])
 g.save('unit57_final_recommendation.json',{'recommended_option':'F','current_formal_state':'A remains unchanged pending human decision','recommendation':'將分群定位為次要描述資訊壓縮；以C4/T5完整輪廓輔助解釋，先審查資訊損失與年度弱證據，再決定是否調整架構。','easiest_candidate_to_explain':'C4 four mutually exclusive known-valid collision compositions; T5 coarser temporal view next','not_preselected_E':True,'main_counter_evidence':['原M03比同K單維候選保留較多A8；M04保留更多路口資訊','各家族K2的subsampleARI較高；有限期間的描述用途仍存在','沒有讀者實驗或Chapter6直接關聯結果，不能保證降低分群地位能改善整體研究'],'annual_ARI_range':[float(metrics.annual_ARI.min()),float(metrics.annual_ARI.max())],'raw_vs_smoothed_ARI_range':readcsv('candidate_smoothing_sensitivity.csv').ARI_alpha0_vs10.agg(['min','max']).to_dict(),'fit_calls':len(ledger['fits']),'new_fit_wall_seconds_sum':total,'development_hours':'not recorded; do not infer from fit runtime','priority_weights':g.read(O/'unit57_research_protocol.json')['weights_priority'],'weighted_total_computed':False,'formal_architecture_adopted':False,'Chapter6_design_or_execution_approved':False})
 impacts=[{'existing_research':x,'retain':True,'reuse':reuse,'revise_if_adopted':rev,'reexecute_now':False,'pending':'student architecture decision; no formal title/model/Finding adoption'} for x,reuse,rev in [('原資料與Chapter2–3','固定邊界／事故／分母／品質','不因候選改原資料'),('原Chapter4與Finding01–04','原核准範圍、方法及分類限制','若降低分群地位，只調未來敘事，不追溯改寫'),('原Chapter5與Findings05/06候選','原模型下完整外部／負擔與反證','若新架構正式採用，才另授權相應有限重做；不能移植候選聲明'),('5.3A','保留原B2及取得／年份／權利限制','不啟動新土地來源'),('Chapter6','承接未解連續多變量問題','正式outcome／分母／空間／推論策略需事前另核准')]];g.save('existing_research_impact.json',impacts)
 g.save('youbike_design_comparison.json',{'actual_youbike_data_read':False,'comparison':'只比較使用分布作直觀分類的研究邏輯；沒有該專案原資料或讀者理解驗證。','time':'T5/T24時間曲線與使用時段型態的形式較接近；事故是事件紀錄而非借還流量，沒有出行目的可供通勤命名。','collision':'C4單一概念的互斥組成容易說明，但不等同自行車使用型態。','joint':'TC20納入相依結構不保證類型更易懂；路口與週末仍未納入，不能宣稱完整資訊。'})
 g.checkpoint('crossview_external_recommendation_complete','All candidates/cross-view/raw alignment, shortlisted9-variable external comparisons and evidence-based recommendation saved','Independent verification, figures, formal notebooks, report and human decision handoff',[O/'cross_view_comparison.csv',O/'limited_external_scope.json',O/'unit57_final_recommendation.json']);print(pd.DataFrame(crossrows).head(6).to_string(index=False));print('Selected',selected,'external effects',len(effects),'recommendation F; formal adoption False')
if __name__=='__main__':run()
