"""Actual-data figures, fixed color identities, no model fitting."""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from pathlib import Path
import unit57_control as g
import unit57_models as m
O=g.OUT;COLORS=['#0072B2','#D55E00','#009E73','#CC79A7'];FN=['晨間06–09','日間09–17','晚峰17–19','晚間19–22','深夜22–06'];CN=['追撞','側撞','人車代理','其他有效'];FL=['早尖峰','晚尖峰','深夜','週末','路口','追撞','側撞','人車代理']
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':10,'axes.unicode_minus':True,'figure.dpi':110,'savefig.dpi':140})
def read(name):return pd.read_csv(O/name,dtype={'village_id':str})
def heat(ax,A,rows,cols,title,vmin=None,vmax=None,fmt='.1f',cmap='YlGnBu'):
 A=np.array(A,float);im=ax.imshow(A,aspect='auto',vmin=vmin,vmax=vmax,cmap=cmap);ax.set_xticks(range(len(cols)),cols,rotation=35,ha='right');ax.set_yticks(range(len(rows)),rows);ax.set_title(title,fontsize=11)
 if A.size<=80:
  for i in range(A.shape[0]):
   for j in range(A.shape[1]):ax.text(j,i,format(A[i,j],fmt),ha='center',va='center',fontsize=8,color='white' if A[i,j]>(np.nanmax(A)+np.nanmin(A))/2 else 'black')
 return im
def box(ax,arr,labels,title,ylabel):
 bp=ax.boxplot(arr,tick_labels=labels,patch_artist=True,showfliers=True,flierprops={'markersize':2,'alpha':.3})
 for patch,c in zip(bp['boxes'],COLORS*4):patch.set_facecolor(c);patch.set_alpha(.4)
 ax.set_title(title);ax.set_ylabel(ylabel)
def run():
 met=read('candidate_model_metrics.csv');profiles=g.read(O/'candidate_model_profiles.json');ret=read('information_retention_matrix.csv');loss=read('information_loss_comparison.csv');d=m.load()['Pooled'];raw,meta,old,arr=m.original();ass=read('candidate_model_assignments.csv');labs={mid:x.sort_values('village_id').label.to_numpy(int) for mid,x in ass.groupby('model_id')};short=sum([v['models'] for v in g.read(O/'candidate_model_shortlist.json')['families'].values()],[]);manifest=[]
 def save(fig,num,stem,title,types,sources):
  fig.suptitle(title,fontsize=15);fig.tight_layout(rect=(0,.035,1,.95));fig.text(.01,.008,'固定臺北456里・2024–2025 S0・描述性；群間重疊及有限分母保留。無 p 值／CI。',fontsize=9);p=O/f'{num:02d}-{stem}.png';fig.savefig(p);plt.close(fig);manifest.append({'path':p.relative_to(g.ROOT).as_posix(),'title':title,'required_content_types':types,'numeric_sources':sources,'sha256':g.sha(p),'layout':'actual-data multipanel; fixed native group colors; no risk or causal interpretation'})
 fig,ax=plt.subplots(figsize=(13,6));ax.axis('off');texts=[('原M03','八個時／地／碰撞邊際\n可作多面向資訊壓縮\n不保證單一形成機制'),('T5 / T24','完整時間組成\n粗5時段／24小時\n非通勤或出行目的'),('C4','已知有效四類互斥組成\n未知不當其他\n時間／路口未納入'),('TC20','同一事故5×4格\n保留聯合分布\n稀疏與命名負擔'),('分開視角','各自問題與標籤\n檢視交叉矩陣\n不是一個新模型'),('決策','資訊／可解釋／可靠性並列\n新架構仍未核准\n正式M03/M04保持')]
 for i,(a,b) in enumerate(texts):ax.text(.03+(i%3)*.335,.92-(i//3)*.51,a+'\n\n'+b,va='top',fontsize=12,bbox={'boxstyle':'round,pad=.8','facecolor':'#eaf2f8','edgecolor':'#666'})
 save(fig,1,'concept','原多面向分類與替代研究架構：測量概念不同，沒有預設勝者',[1],['conceptual_coherence_registry.json'])
 fig,axs=plt.subplots(1,3,figsize=(17,5));
 for ax,method in zip(axs[:2],['pearson','spearman']):
  cc=read('original_feature_'+method+'.csv').iloc[:,1:].to_numpy();heat(ax,cc,FL,FL,method+'：原始比例，N各456',-1,1,'.2f','RdBu_r')
 y=old['A-M03-K3']['original_labels'];axs[2].scatter(raw.side_collision_ratio*100,raw.late_night_ratio*100,c=[COLORS[i] for i in y],s=14,alpha=.6);axs[2].set(xlabel='側撞比例 %',ylabel='深夜比例 %',title='里層級 Pearson −0.210；非事故條件機制');save(fig,2,'correlations','八特徵的相關與側撞／深夜：里層級關係不等於事故層級共同機制',[2,3],['original_feature_pearson.csv','original_feature_spearman.csv','original_cluster_narrative_audit.json'])
 dec=g.read(O/'original_model_information_decomposition.json');fig,axs=plt.subplots(1,3,figsize=(17,5))
 for mid,color in zip(['A-M03-K3','A-M04-K2'],COLORS):
  v=dec['models'][mid];axs[0].plot(range(8),np.array(v['total']['per_feature_retention'])*100,'o-',label=mid,color=color);axs[1].plot(range(8),np.array(v['observed_BSS_contribution'])*100,'o-',label=mid,color=color)
 for ax in axs[:2]:ax.set_xticks(range(8),FL,rotation=40);ax.legend();ax.set_ylabel('%')
 axs[0].set_title('各特徵 BSS/TSS');axs[1].set_title('各特徵占總BSS：不同於設定權重')
 for j in range(3):axs[2].plot(range(8),raw.loc[np.array(y)==j,g.F].mean()*100,'o-',color=COLORS[j],label=f'原群{j}')
 axs[2].set_xticks(range(8),FL,rotation=40);axs[2].set_ylabel('原始比例等里平均 %');axs[2].legend();axs[2].set_title('原三群完整八項事故輪廓');save(fig,3,'original-information','原模型八項完整輪廓與資訊貢獻：設定權重與實際形成貢獻分開',[4,5],['original_model_information_decomposition.json','original_cluster_narrative_audit.json'])
 fig,axs=plt.subplots(1,2,figsize=(14,5));hourcols=[f'T24_{h}_count' for h in range(24)];rawcols=[f'T24_{h}_raw' for h in range(24)];hh=np.arange(24);city=d[hourcols].sum().to_numpy();axs[0].plot(hh,100*city/city.sum(),color='black',label='全市事故加權')
 for fam,label in [('WD24','平日條件曲線'),('WE24','週末條件曲線')]:
  v=d[[f'{fam}_{h}_count' for h in range(24)]].sum().to_numpy();axs[0].plot(hh,100*v/v.sum(),label=label)
 for j in range(3):axs[1].plot(hh,d.loc[np.array(y)==j,rawcols].mean()*100,label=f'原群{j} 等里',color=COLORS[j])
 for ax in axs:ax.set(xticks=range(0,24,2),xlabel='事故發生小時',ylabel='該條件／群組分布比例 %');ax.legend()
 axs[0].set_title('完整24小時：條件曲線不是每日事故數');axs[1].set_title('原三群；早尖峰原A1是07–09，新T5是06–09');save(fig,4,'hourly-original','完整時間分布：平日／週末曲線與原三群，非交通暴露或出行目的',[6,7],['temporal_24hour_profiles.csv','calendar_observation_days.json'])
 fig,axs=plt.subplots(2,3,figsize=(15,9));J=d[[f'TC20_{j}_count' for j in range(20)]].to_numpy().reshape(-1,5,4)
 for j in range(3):
  v=J[np.array(y)==j].sum(0);heat(axs[0,j],100*v/v.sum(),FN,CN,f'原群{j}：聯合比例%（N={v.sum()}）',0,30)
  cond=v/v.sum(0)[None,:]*100
  for c in range(3):axs[1,j].plot(range(5),cond[:,c],'o-',label=CN[c],color=COLORS[c])
  axs[1,j].set_xticks(range(5),FN,rotation=25);axs[1,j].set(ylabel='各碰撞條件下時段比例 %',title='P(時段 | 碰撞)：同一有效分母');axs[1,j].legend()
 save(fig,5,'joint-original','原三群真實時間×碰撞分布：邊際平均不能代替條件比例',[8,9],['time_collision_joint_profiles.csv','conditional_accident_relationships.csv'])
 fig,axs=plt.subplots(2,3,figsize=(14,9))
 for j in range(3):
  mask=np.array(y)==j
  for ax,fam,dim,rnames in [(axs[0,j],'TL10',5,FN),(axs[1,j],'CL8',4,CN)]:
   v=d.loc[mask,[f'{fam}_{i}_count' for i in range(dim*2)]].sum().to_numpy().reshape(dim,2);heat(ax,100*v/v.sum(),rnames,['非路口','路口'],f'原群{j}・{fam}共同分布 %',0,50)
 save(fig,6,'location-joints','地點與時間／碰撞的共同分布：不同分母各自有效，不補未知',[18],['time_location_joint_profiles.csv','collision_location_joint_profiles.csv'])
 fig,axs=plt.subplots(1,3,figsize=(15,5));q=read('candidate_feature_quality.csv');q=q[q.period.eq('Pooled')&q.family.isin(g.FAMILIES)];axs[0].bar(q.family,q.zero_cell_share*100,color=COLORS);axs[0].set(ylabel='觀測空格 %',title='維度增加伴隨更多觀測空格');jd=read('joint_marginal_information_diagnostics.csv');axs[1].scatter(jd.joint_N,jd.zero_cell_share,s=13,alpha=.5);axs[1].set(xlabel='里聯合有效事故數',ylabel='20格觀測零占比',xscale='log',title='事故數與零格');axs[2].scatter(jd.joint_N,jd.TV,s=13,alpha=.5);axs[2].set(xlabel='里聯合有效事故數',ylabel='TV(P,邊際乘積)',xscale='log',title='有限分母會造成觀測偏離；非相依檢定');save(fig,7,'sparsity','T24與TC20的稀疏與有限分母限制：觀測零不等於母體機率零',[10,11],['candidate_feature_quality.csv','joint_marginal_information_diagnostics.csv'])
 fig,axs=plt.subplots(1,3,figsize=(16,5))
 for k,ax in zip(g.KS,axs):
  for group in profiles[f'U57-T5-K{k}']['groups']:
   j=group['cluster'];ax.plot(range(5),100*np.array(group['raw_mean']),'o-',color=COLORS[j],label=f'原群{j} N={group["N"]}');ax.fill_between(range(5),100*np.array(group['raw_Q1']),100*np.array(group['raw_Q3']),color=COLORS[j],alpha=.08)
  ax.set_xticks(range(5),FN,rotation=30);ax.set(ylabel='原始等里比例 %',title=f'T5 K{k}：淡帶為群內IQR，非CI');ax.legend(fontsize=8)
 save(fig,8,'T5-profiles','T5完整五時段輪廓：時段長度不同，不能把占比當每小時強度',[12],['candidate_model_profiles.json'])
 fig,axs=plt.subplots(2,3,figsize=(16,9))
 for col,k in enumerate(g.KS):
  for group in profiles[f'U57-T24-K{k}']['groups']:
   j=group['cluster'];axs[0,col].plot(hh,np.array(group['T24_mean'])*100,label=f'原群{j} N{group["N"]}',color=COLORS[j]);axs[1,col].plot(hh,np.array(group['weekend_curve'])*100,color=COLORS[j],label=f'原群{j} 週末')
  for ax in axs[:,col]:ax.set(xticks=range(0,24,3),xlabel='小時',ylabel='條件等里比例 %');ax.legend(fontsize=8)
  axs[0,col].set_title(f'T24 K{k}：完整24維，未只用單峰命名');axs[1,col].set_title('週末條件曲線：非48維擬合')
 save(fig,9,'T24-profiles','T24保留細時間曲線，但群內重疊與年度弱證據須並列',[13],['candidate_full_hourly_profiles.csv'])
 fig,axs=plt.subplots(1,3,figsize=(16,5))
 for k,ax in zip(g.KS,axs):
  bottom=np.zeros(k)
  groups=profiles[f'U57-C4-K{k}']['groups']
  for c in range(4):
   val=np.array([x['raw_mean'][c]*100 for x in groups]);ax.bar(range(k),val,bottom=bottom,color=COLORS[c],label=CN[c]);bottom+=val
  ax.set(xticks=range(k),xlabel='候選原生群ID',ylabel='原始等里組成 %',title=f'C4 K{k}・群N='+str([x['N'] for x in groups]));ax.legend(fontsize=8)
 save(fig,10,'C4-profiles','C4四類互斥組成較直觀；其他有效型態仍是異質集合',[14],['candidate_model_profiles.json','accident_level_availability.json'])
 fig,axs=plt.subplots(3,4,figsize=(17,12))
 for r,k in enumerate(g.KS):
  groups=profiles[f'U57-TC20-K{k}']['groups']
  for j,ax in enumerate(axs[r]):
   if j>=k:ax.axis('off');continue
   heat(ax,np.array(groups[j]['TC20_mean'])*100,FN,CN,f'TC20 K{k} 原群{j} N{groups[j]["N"]}（%）',0,40)
 save(fig,11,'TC20-profiles','TC20全K與全群聯合輪廓：原始等里平均百分比（%），共同色階0–40',[15],['candidate_model_profiles.json'])
 fig,axs=plt.subplots(1,2,figsize=(13,5))
 for fam,c in zip(g.FAMILIES,COLORS):
  x=met[met.family.eq(fam)];axs[0].plot(x.K,x.silhouette,'o-',label=fam,color=c);axs[1].plot(x.K,x.BSS_TSS*100,'o-',label=fam,color=c)
 axs[0].set(ylabel='原生 Silhouette',title='尺度與維度不同：不作跨家族總排名');axs[1].set(ylabel='原生 BSS/TSS %',title='不同特徵空間；共同比較另圖')
 for ax in axs:ax.set_xticks(g.KS);ax.set_xlabel('K');ax.legend()
 save(fig,12,'native-diagnostics','區隔僅在各自原生空間評估；K2/3/4全部保留',[16],['candidate_model_metrics.csv'])
 fig,axs=plt.subplots(2,2,figsize=(16,10));sub=read('candidate_subsample_stability.csv');boot=read('candidate_accident_sampling_stability.csv');mids=met.model_id.tolist();shortlabels=[x.replace('U57-','') for x in mids]
 for ax,z,title in [(axs[0,0],sub,'30次80%訓練子樣本：自身pi重算'),(axs[0,1],boot,'20次里內事件擾動：固定pi與中心')]:box(ax,[z.loc[z.model_id.eq(mid),'ARI'] for mid in mids],shortlabels,title,'ARI');ax.tick_params(axis='x',rotation=70)
 vr=read('candidate_village_reliability.csv')
 for mid,c in zip(short,COLORS):
  xx=vr[vr.model_id.eq(mid)];axs[1,0].scatter(xx.valid_accidents,xx.accident_label_retention,s=9,alpha=.22,color=c,label=mid.replace('U57-',''))
 axs[1,0].set(xscale='log',xlabel='有效事故數',ylabel='20擾動中原標籤保留比例',title='不是posterior／正確分類機率');axs[1,0].legend(fontsize=8);axs[1,1].scatter(met.subsample_ARI_median,met.accident_sampling_ARI_median)
 for row in met.to_dict('records'):axs[1,1].annotate(row['model_id'].replace('U57-',''),(row['subsample_ARI_median'],row['accident_sampling_ARI_median']),fontsize=7)
 axs[1,1].set(xlabel='子樣本 ARI中位',ylabel='事件擾動 ARI中位',title='兩種不確定性評估不同；不能互相替代');save(fig,13,'reliability','子樣本穩定不代表里內有限事故抽樣或年度穩定',[17,18],['candidate_subsample_stability.csv','candidate_accident_sampling_stability.csv','candidate_village_reliability.csv'])
 fig,axs=plt.subplots(2,3,figsize=(15,9));annual=g.read(O/'candidate_temporal_stability.json')
 for ax,mid in zip(axs.flat[:4],short):
  x=annual[mid];heat(ax,np.array(x['transition_row_shares'])*100,['2024群0','2024群1'],['2025群0','2025群1'],mid+f' ARI={x["ARI"]:.3f}',0,100)
 axs[1,1].barh(range(12),met.annual_ARI,color=[COLORS[list(g.FAMILIES).index(v)] for v in met.family]);axs[1,1].set_yticks(range(12),shortlabels,fontsize=8);axs[1,1].set(xlabel='2024→2025 ARI',title='全部12規格：沒有2025重擬合');axs[1,2].axis('off');axs[1,2].text(.03,.9,'2024訓練中心／pi固定\n2025僅predict\n共同455里；2025零事故1里未分配\n轉移百分比是行比例，非預測準確率\n新候選年度結果不能倒推原M03。',va='top',fontsize=12);save(fig,14,'annual','年度分類轉移弱：保留原共同有效分母與2025無事故未分配里',[19],['candidate_temporal_stability.json'])
 fig,axs=plt.subplots(1,3,figsize=(17,5));smooth=read('candidate_smoothing_sensitivity.csv');alignment=read('raw_smoothing_alignment.csv');low=read('candidate_low_count_sensitivity.csv');axs[0].barh(range(12),smooth.ARI_alpha0_vs10);axs[0].set_yticks(range(12),shortlabels,fontsize=8);axs[0].set(xlabel='alpha0 vs alpha10 ARI',title='平滑敏感度；不是相同群ID直接比較');axs[1].barh(range(12),alignment.changed_ge20,label='N≥20');axs[1].barh(range(12),alignment.changed_lt20,left=alignment.changed_ge20,label='N<20');axs[1].set_yticks(range(12),shortlabels,fontsize=8);axs[1].set(xlabel='正重疊對齊後改變里數',title='並非只低事故數里改變');axs[1].legend();
 for t,c in zip([10,20],COLORS):
  xx=low[low.minimum_valid_N.eq(t)&low.space.eq('A8')].set_index('model_id').loc[mids];axs[2].plot(range(12),xx.delta_pp,'o-',label=f'N≥{t}',color=c)
 axs[2].set_xticks(range(12),shortlabels,rotation=70,fontsize=8);axs[2].set(ylabel='共同A8保留變動 pp',title='固定標籤，限制樣本；非新模型');axs[2].axhline(0,color='grey');axs[2].legend();save(fig,15,'sensitivity','平滑與低分母敏感度：樣本限制、重擬合規格與標籤對齊各自區分',[17],['candidate_smoothing_sensitivity.csv','raw_smoothing_alignment.csv','candidate_low_count_sensitivity.csv'])
 fig,axs=plt.subplots(2,4,figsize=(17,9));cross=g.read(O/'cross_view_matrices.json');pairs=[(f'U57-{fam}-K{k}',f'U57-C4-K{k}') for fam in ['T5','T24'] for k in g.KS]+[('A-M03-K3','U57-C4-K2'),('A-M03-K3','U57-T5-K2')]
 for ax,(a,b_) in zip(axs.flat,pairs):
  v=cross[a+'__'+b_];heat(ax,v['counts'],[str(i) for i in v['row_labels']],[str(i) for i in v['column_labels']],a.replace('U57-','')+'×'+b_.replace('U57-','')+f'\nARI{v["ARI"]:.3f}・NMI{v["NMI"]:.3f}',fmt='.0f')
 save(fig,16,'crossviews','時間與碰撞標籤對應弱：可揭露互補，不能自動支持分開視角',[20,21],['cross_view_matrices.json'])
 fig,ax=plt.subplots(figsize=(12,9));spaces=['A8','Time','Collision','Location','Joint','Joint_residual'];displaymids=['A-M03-K3','A-M04-K2']+mids;mat=ret[ret.model_id.isin(displaymids)&ret.evaluation_space.isin(spaces)].pivot(index='model_id',columns='evaluation_space',values='retention').loc[displaymids,spaces];im=heat(ax,mat.to_numpy()*100,displaymids,spaces,'相同456里／各欄固定尺度 BSS/TSS %',0,60);fig.colorbar(im,ax=ax,label='資訊保留 %');save(fig,17,'common-information','共同空間的資訊取捨：單面向分類失去路口與另一面向資訊',[22],['common_evaluation_space_registry.json','information_retention_matrix.csv'])
 fig,axs=plt.subplots(1,2,figsize=(16,7));per=read('feature_level_information_retention.csv');
 for ax,k,ref in [(axs[0],2,'A-M04-K2'),(axs[1],3,'A-M03-K3')]:
  mm=[f'U57-{fam}-K{k}' for fam in g.FAMILIES];piv=per[per.evaluation_space.eq('A8')].pivot(index='model_id',columns='feature',values='retention');delta=(piv.loc[ref,g.F].to_numpy()-piv.loc[mm,g.F].to_numpy())*100;heat(ax,delta,mm,FL,f'同K{k}參考{ref}減候選（pp）',-40,60,cmap='RdBu_r')
 save(fig,18,'feature-loss','逐特徵資訊損失可為正或負：不以A8總量掩蓋路口損失',[23],['feature_level_information_retention.csv','information_loss_comparison.csv'])
 fig,axs=plt.subplots(1,3,figsize=(16,5));resret=ret[ret.evaluation_space.eq('Joint_residual')&ret.model_id.isin(displaymids)].set_index('model_id').loc[displaymids];axs[0].barh(range(14),resret.retention*100);axs[0].set_yticks(range(14),displaymids,fontsize=8);axs[0].set(xlabel='聯合殘差 BSS/TSS %',title='TC20增加偏離資訊保留，但仍有限')
 pivot=ret.pivot(index='model_id',columns='evaluation_space',values='retention')
 for mid in mids:
  j=list(g.FAMILIES).index(profiles[mid]['family']);x=pivot.loc[mid];axs[1].scatter(x.Time*100,x.Collision*100,color=COLORS[j],s=25);axs[1].annotate(mid.replace('U57-',''),(x.Time*100,x.Collision*100),fontsize=7)
 axs[1].set(xlabel='共同時間保留 %',ylabel='共同碰撞保留 %',title='同尺度兩指標；K不同仍須分開')
 for fam,c in zip(g.FAMILIES,COLORS):
  xx=met[met.family.eq(fam)];axs[2].scatter(xx.silhouette,xx.annual_ARI,label=fam,color=c)
 axs[2].set(xlabel='各自原生 Silhouette',ylabel='年度 ARI',title='原生Sil跨家族僅展示，非共同Pareto排序');axs[2].legend();save(fig,19,'joint-tradeoff','額外共同資訊與解釋取捨：不把更多維度或更多類別當優越證明',[24,27],['information_retention_matrix.csv','candidate_model_metrics.csv'])
 fig,axs=plt.subplots(2,4,figsize=(17,9));
 for col,mid in enumerate(short):
  yy=labs[mid]
  for ax,feature,title in [(axs[0,col],'intersection_ratio','路口：各候選均未納入'),(axs[1,col],'weekend_ratio','週末：T5/T24也未直接使用')]:box(ax,[raw.loc[yy==j,feature].to_numpy()*100 for j in sorted(set(yy))],[f'原群{j}' for j in sorted(set(yy))],mid+'\n'+title,'原始比例 %')
 save(fig,20,'withheld','未納入面向仍有大量群內異質；同來源比較不是獨立驗證',[25],['withheld_feature_descriptions.csv'])
 ext=g.read(O/'limited_external_distributions.json');features=list(ext)
 for num,subset,stem in [(21,features[:5],'external-core'),(22,features[5:],'external-burden')]:
  fig,axs=plt.subplots(len(subset),4,figsize=(17,3*len(subset)))
  for row,feature in enumerate(subset):
   factor=100 if feature in ['elderly_ratio','children_ratio','osm_major_road_ratio'] else 1
   unit='%' if factor==100 else '人/km²' if feature=='population_density' else 'km/km²' if feature=='osm_road_density' else '人次/有效事故' if feature=='mean_injuries_per_accident' else '件/年/km²' if feature.endswith('fixed_km2') else '件' if feature=='observed_accident_count' else '人次'
   for col,mid in enumerate(short):
    dic=ext[feature]['group_values'][mid];box(axs[row,col],[np.array(v)*factor for v in dic.values()],[f'原群{j}' for j in dic],mid+'\n'+feature,unit)
  save(fig,num,stem,'短名單九項有限外部比較：完整分布、零值與極端值保留',[26],['limited_external_scope.json','limited_external_distributions.json'])
 fig,axs=plt.subplots(1,2,figsize=(15,6));
 for mid in mids:
  row=met[met.model_id.eq(mid)].iloc[0];color=COLORS[list(g.FAMILIES).index(row.family)];axs[0].scatter(pivot.loc[mid,'A8']*100,row.subsample_ARI_median,color=color);axs[0].annotate(mid.replace('U57-',''),(pivot.loc[mid,'A8']*100,row.subsample_ARI_median),fontsize=8)
 axs[0].set(xlabel='共同A8資訊保留 %',ylabel='子樣本 ARI中位',title='可解釋性不是實測讀者理解分數')
 axs[1].axis('off');axs[1].text(.02,.98,'C4／T5：概念單一，輪廓較易說明\nT24：細曲線、區隔弱、平滑敏感\nTC20：有聯合資訊，稀疏／命名負擔高\n分開視角：兩套問題，不虛構單一Silhouette\n\n成本：原模型保留低；正式替換中至高\n需人工重審研究問題／Findings／外部／穩健\n未虛構精確開發工時或加總定性分數',va='top',fontsize=12)
 save(fig,23,'interpretability-cost','可解釋性、資訊、可靠性及成本並列；不能以單指標決策',[27],['interpretability_assessment.csv','research_architecture_options.json'])
 fig,axs=plt.subplots(1,2,figsize=(15,7));
 for ax in axs:ax.axis('off')
 axs[0].text(.02,.98,'建議供人工採決：Option F\n分群降為次要描述工具\n\n證據\n・原生群分離有限\n・年度ARI約0.014–0.160\n・事件擾動與alpha敏感\n・單面向損失路口／另一面向資訊\n\n反對證據\n・K2子樣本ARI高，仍有有限描述用途\n・C4/T5概念較清楚\n・原M03整體資訊保留仍有優勢',va='top',fontsize=13)
 axs[1].text(.02,.98,'目前正式狀態：保留A\nM03/M04原樣；新架構未核准\n\n交付供學生共同審查\n1.完整輪廓、聯合證據及資訊損失\n2.是否接受降低分群主要地位\n3.若另採B/C/D/E需先定新問題與重做範圍\n4.Findings05/06仍待審；不移植新模型\n5.Chapter6方法／執行仍False\n\n本單元完成即STOP；不做Git寫入',va='top',fontsize=13)
 save(fig,24,'decision','建議與核准分開：Option F為研究建議，正式M03/M04與人工決策保持',[28],['unit57_final_recommendation.json','existing_research_impact.json'])
 g.save('figure_manifest.json',{'figures':manifest,'count':len(manifest),'all_required_content_types_covered':list(range(1,29)),'content18':'extra time/location joint plot supports task18 as well; content17 appears in figures13/15','real_data_not_schematic_results':True,'no_errorbars_presented_as_CI':True});print('Saved24 figures')
def refresh_joint_only():
 profiles=g.read(O/'candidate_model_profiles.json');fig,axs=plt.subplots(3,4,figsize=(17,12))
 for r,k in enumerate(g.KS):
  groups=profiles[f'U57-TC20-K{k}']['groups']
  for j,ax in enumerate(axs[r]):
   if j>=k:ax.axis('off');continue
   heat(ax,np.array(groups[j]['TC20_mean'])*100,FN,CN,f'TC20 K{k} 原群{j} N{groups[j]["N"]}（%）',0,40)
 title='TC20全K與全群聯合輪廓：原始等里平均百分比（%），共同色階0–40';fig.suptitle(title,fontsize=15);fig.tight_layout(rect=(0,.035,1,.95));fig.text(.01,.008,'固定臺北456里・2024–2025 S0・描述性；群間重疊及有限分母保留。無 p 值／CI。',fontsize=9);p=O/'11-TC20-profiles.png';fig.savefig(p);plt.close(fig)
 manifest=g.read(O/'figure_manifest.json');entry=next(x for x in manifest['figures'] if Path(x['path']).name==p.name);entry['title']=title;entry['sha256']=g.sha(p);entry['visual_check']='0–40 shared scale includes all actual cells; percent units explicit';g.save('figure_manifest.json',manifest);print('Joint figure11 refreshed; no numerical or model changes')
if __name__=='__main__':
 import sys
 refresh_joint_only() if len(sys.argv)>1 and sys.argv[1]=='joint' else run()
