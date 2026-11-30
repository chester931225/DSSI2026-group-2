"""GMM scientific figures and maps; theoretical covariance illustrations labeled separately."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse,Patch
import taipei_gmm_probabilistic_clustering_support as a
from taipei_k_selection_cluster_validation_plots import config

COLORS=['#3569a8','#d28b28','#5e9c63','#9467aa','#a76b57']

def heat(ax,values,rows,cols,title,fmt='.2f',vmin=None,vmax=None,cmap='viridis'):
    values=np.asarray(values);im=ax.imshow(values,aspect='auto',cmap=cmap,vmin=vmin,vmax=vmax)
    ax.set(xticks=np.arange(len(cols)),xticklabels=cols,yticks=np.arange(len(rows)),yticklabels=rows,title=title)
    ax.tick_params(axis='x',rotation=45)
    if values.size<=70:
        threshold=(np.nanmin(values)+np.nanmax(values))/2
        for i in range(len(rows)):
            for j in range(len(cols)):ax.text(j,i,format(values[i,j],fmt),ha='center',va='center',fontsize=9,color='white' if values[i,j]<threshold else 'black')
    return im

def build(root):
    config();d=a.load(root);out=root/a.OUT;read=lambda n:a.s.read(out/n);manifest=[]
    params=read('gmm_model_parameters.json')['models'];deep=read('gmm_candidate_screening.json')['deep_candidates'];main=deep[0]
    sizes=read('gmm_cluster_profiles.json')['models'];unc=read('gmm_uncertainty_summary.json');prob,_=a.posterior(d['z'],params[main]);u=a.uncertainty(prob)
    stability=read('gmm_stability_results.json')['models'];cases=read('gmm_representative_village_cases.json')['cases'];geo=a.old.geography(root)
    districts=geo.dissolve(by='district_id').boundary
    def done(fig,name,title,types,theory=False):
        fig.suptitle(title,fontsize=17,y=.99)
        fig.text(.02,.012,'方法教學示意：非臺北市估計結果。' if theory else '臺北市固定456里，S0 Pooled M03；後驗僅條件於所擬合GMM，不是校準真實歸屬機率、事故比例或風險。',fontsize=10)
        fig.tight_layout(rect=[0,.045,1,.95]);fig.savefig(out/name,dpi=135,bbox_inches='tight');plt.close(fig)
        manifest.append({'path':str(a.OUT/name),'sha256':a.s.sha(out/name),'title':title,'types':types,'teaching_illustration':theory})
    def mapvalue(ax,values,title,categorical=False,vmin=0,vmax=1):
        g=geo.copy();g['display_value']=values
        g.plot(column='display_value',ax=ax,cmap='tab10' if categorical else 'viridis',categorical=categorical,legend=True,
          vmin=None if categorical else vmin,vmax=None if categorical else vmax,edgecolor='white',linewidth=.15,
          legend_kwds={'fontsize':9} if categorical else {'shrink':.65})
        districts.plot(ax=ax,color='#333333',linewidth=.65);ax.set_title(title);ax.set_axis_off()
    fig,ax=plt.subplots(figsize=(16,8));ax.axis('off')
    lines=['固定M03八維／456里 → 20基準規格（K1–5 × 4 covariance）',
      '先檢查收斂／有限似然／正定covariance／合法posterior，再作BIC排序',
      'K3公平比較：Diagonal K3；補充：Diagonal K4（原KMeans主模型保留）',
      '每候選20單起點、50次365里子樣本；固定原前處理，不作完全獨立預測',
      '主要K3：Raw／EB／Strict／S1、兩正則化；不跨矩陣排名BIC',
      '完成168次GMM fit、1600次EM起點；正式KMeans refit=0',
      '採用建議：僅不確定性診斷；GMM／Finding04／5.2皆待學生審查']
    for i,line in enumerate(lines):ax.text(.03,.94-i*.135,line,fontsize=16,va='top',bbox=dict(boxstyle='round,pad=.4',facecolor='#f1f5fa',edgecolor='#6585a5'))
    done(fig,'01-GMM-workflow.png','Unit5.1A研究設計與實際執行範圍',[1])
    fig,ax=plt.subplots(1,4,figsize=(16,5))
    for axis,typ in zip(ax,['Spherical','Diagonal','Tied','Full']):
        for j,center in enumerate([(-1,0),(1,.3)]):
            width,height,angle=({'Spherical':[(1.4,1.4,0),(2,2,0)],'Diagonal':[(1.6,.7,0),(1.3,2,0)],'Tied':[(1.8,.7,35),(1.8,.7,35)],'Full':[(1.8,.7,35),(1.2,2,-25)]}[typ][j])
            axis.add_patch(Ellipse(center,width,height,angle=angle,fill=False,lw=2,color=COLORS[j]))
        axis.set(xlim=(-3,3),ylim=(-2,2),aspect='equal',xlabel='示意特徵1',ylabel='示意特徵2',title=typ)
    done(fig,'02-covariance-teaching.png','共變異數限制：理論形狀示意，非研究估計',[2],True)
    fig,ax=plt.subplots(1,2,figsize=(14,6))
    for typ in ['spherical','diag','tied','full']:
        rows=[params[f'GMM-{typ}-K{k}'] for k in range(1,6)]
        for axis,metric in zip(ax,['aic','bic']):axis.plot(range(1,6),[p[metric] for p in rows],'o-',label=typ);axis.set(xlabel='K',ylabel=metric.upper(),title=metric.upper()+'：相同矩陣及樣本');axis.legend()
    done(fig,'03-information-criteria.png','工作似然資訊準則：保留K1，最低BIC不證明自然群數',[3,4])
    fig,ax=plt.subplots(1,3,figsize=(18,6))
    for typ in ['spherical','diag','tied','full']:
        ps=[v for v in params.values() if v['covariance_type']==typ]
        ax[0].plot([v['q'] for v in ps],[v['total_log_likelihood'] for v in ps],'o-',label=typ)
        ax[1].plot([v['k'] for v in ps],[v['n_iter'] for v in ps],'o-',label=typ)
        ax[2].plot([v['k'] for v in ps],[max(v['covariance_diagnostics']['condition_numbers']) for v in ps],'o-',label=typ)
    for axis,xlabel,ylabel in zip(ax,['自由參數q','K','K'],['總log-likelihood','選中起點EM迭代數','最大covariance condition number']):axis.set(xlabel=xlabel,ylabel=ylabel,title=ylabel);axis.legend()
    done(fig,'04-density-and-diagnostics.png','模型複雜度、收斂與共變異數診斷',[5,6])
    fig,ax=plt.subplots(1,2,figsize=(15,6))
    for axis,mid in zip(ax,deep):
        rows=sizes[mid];x=np.arange(len(rows));axis.bar(x-.25,[q['hard_count'] for q in rows],width=.25,label='MAP里數');axis.bar(x,[q['soft_mass'] for q in rows],width=.25,label='Soft mass');axis.bar(x+.25,[q['effective_weight_size'] for q in rows],width=.25,label='Kish權重有效規模')
        axis.set(xticks=x,xlabel='原Component ID',ylabel='里數／權重規模（概念不同）',title=mid);axis.legend()
    done(fig,'05-hard-soft-sizes.png','MAP成員數、加總後驗權重與權重集中度',[7])
    fig,ax=plt.subplots(2,2,figsize=(14,10))
    for j,mid in enumerate(deep):
        pp,_=a.posterior(d['z'],params[mid]);uu=a.uncertainty(pp)
        for axis,key in [(ax[0,j],'max_posterior'),(ax[1,j],'entropy')]:axis.hist(uu[key],bins=np.linspace(0,1,21),color=COLORS[j],edgecolor='white');axis.set(xlabel=key,ylabel='行政里數',title=mid+' '+key)
    done(fig,'06-posterior-and-entropy-distributions.png','分類明確程度具有分布差異，低entropy不等於研究品質較佳',[8,9])
    fig,ax=plt.subplots(2,2,figsize=(18,12))
    for j,mid in enumerate(deep):
        for i,kind in enumerate(['hard_profile','soft_profile']):
            values=np.array([q[kind]['raw_mean'] for q in sizes[mid]])*100
            heat(ax[i,j],values,[f'C{k}' for k in range(len(values))],a.ZH,mid+' '+kind+' 原始比例%',vmin=0,vmax=75)
    done(fig,'07-hard-soft-accident-profiles.png','原始事故輪廓：MAP平均與後驗加權平均分開',[10,11])
    oldprof=a.s.read(root/a.P47/'final_cluster_profiles.json')['models']['A-M03-K3']['groups'];mapping=read('gmm_component_alignment.json')['KMeans_original_to_GMM_original']
    fig,ax=plt.subplots(1,3,figsize=(20,6))
    for g,axis in enumerate(ax):
        k=mapping[str(g)];x=np.arange(8);axis.plot(x,np.array(oldprof[g]['equal_village_mean'])*100,'o-',label=f'KM群{g}')
        axis.plot(x,np.array(sizes[main][k]['hard_profile']['raw_mean'])*100,'s--',label=f'GMM C{k} MAP')
        axis.plot(x,np.array(sizes[main][k]['soft_profile']['raw_mean'])*100,'^:',label=f'GMM C{k} soft')
        axis.set(xticks=x,xticklabels=a.ZH,ylabel='原始事故比例%',title=f'比較對應KM{g}／GMM{k}');axis.tick_params(axis='x',rotation=45);axis.legend()
    done(fig,'08-KMeans-GMM-profile-comparison.png','對齊僅供輪廓比較，原標籤與成分ID不變',[12])
    fig,ax=plt.subplots(1,2,figsize=(14,6));cont=np.array(read('gmm_component_alignment.json')['contingency'])
    heat(ax[0],cont,['KM0','KM1','KM2'],['GMM0','GMM1','GMM2'],'原標籤重疊（里）',fmt='.0f')
    heat(ax[1],cont/cont.sum(1,keepdims=True),['KM0','KM1','KM2'],['GMM0','GMM1','GMM2'],'各KM群去向比例',vmin=0,vmax=1)
    done(fig,'09-overlap-contingency.png','K-means與GMM MAP成員重疊',[13])
    fig,ax=plt.subplots(3,3,figsize=(20,18))
    for i,q in enumerate(sizes[main]):
        cov=np.array(q['model_covariance']);sample=np.array(q['MAP_sample_covariance']);weighted=np.array(q['posterior_weighted_covariance'])
        for j,(v,label) in enumerate([(cov,'模型covariance'),(sample,'MAP樣本correlation'),(weighted,'後驗權重correlation')]):
            if j:v=v/np.sqrt(np.outer(np.diag(v),np.diag(v)))
            im=heat(ax[i,j],v,a.ZH,a.ZH,f'C{i} '+label,vmin=-1 if j else 0,vmax=1 if j else max(1,cov.max()),cmap='coolwarm' if j else 'viridis');fig.colorbar(im,ax=ax[i,j],shrink=.65)
    done(fig,'10-covariance-and-correlations.png','Diagonal模型限制與實際MAP／後驗加權描述不同',[14])
    table=pd.read_csv(out/'gmm_kmeans_village_comparison.csv')
    fig,ax=plt.subplots(1,2,figsize=(14,6));ax[0].scatter(table.KMeans_absolute_margin,table.entropy,s=12,alpha=.5);ax[1].scatter(table.KMeans_subsample_stability,table.max_posterior,s=12,alpha=.5)
    ax[0].set(xlabel='KMeans歐氏margin',ylabel='GMM normalized entropy',title='兩種模糊度不是同一概念');ax[1].set(xlabel='KMeans固定子樣本一致程度',ylabel='GMM最大後驗機率',title='擾動穩定性與條件後驗不同')
    done(fig,'11-uncertainty-model-comparison.png','逐里不確定性指標比較：無iid顯著性檢定',[15])
    unique=list({r['village_id']:r for r in cases}.values());fig,ax=plt.subplots(figsize=(17,7));bottom=np.zeros(len(unique));x=np.arange(len(unique))
    for k in range(params[main]['k']):
        values=[c['posterior'][k] for c in unique];ax.bar(x,values,bottom=bottom,color=COLORS[k],label=f'原Component{k}');bottom+=values
    ax.set(xticks=x,xticklabels=[c['village'] for c in unique],ylabel='後驗機率',ylim=(0,1),title='全部固定歷史案例＋預定GMM代表案例（去重展示）');ax.tick_params(axis='x',rotation=45);ax.legend()
    done(fig,'12-representative-posteriors.png','實際行政里的完整後驗向量',[16])
    sanyu=read('san_yu_complete_case.json')['case'];fig,ax=plt.subplots(1,3,figsize=(18,6))
    ax[0].bar(range(3),sanyu['KMeans_distance_to_all'],color=COLORS[:3]);ax[0].set(xticks=range(3),xlabel='原KM群ID',ylabel='歐氏距離',title='三玉里：KM0與2距離接近')
    ax[1].bar(range(3),sanyu['posterior'],color=COLORS[:3]);ax[1].set(xticks=range(3),xlabel='原GMM Component ID',ylabel='後驗機率',ylim=(0,1),title=f"三玉里：H={sanyu['normalized_entropy']:.3f}")
    terms=sanyu['score_decomposition'];xx=np.arange(3)
    ax[2].plot(xx,[r['log_mixing_weight'] for r in terms],'o-',label='log混合權重');ax[2].plot(xx,[-.5*r['log_determinant'] for r in terms],'o-',label='負半log determinant');ax[2].plot(xx,[-.5*r['mahalanobis_squared'] for r in terms],'o-',label='負半Mahalanobis平方')
    ax[2].set(xticks=range(3),xlabel='原GMM Component ID',ylabel='log-score可加項（不含共同常數）',title='混合比例、體積及相對距離共同決定');ax[2].legend()
    done(fig,'13-SanYu-complete-comparison.png','三玉里完整案例：後驗來自實際高斯密度而非KM距離',[17])
    fig,ax=plt.subplots(1,3,figsize=(18,6))
    for j,mid in enumerate(deep):
        ex=stability[mid]['init']['experiments'];ax[0].plot(range(1,21),[v['ari'] for v in ex],'o-',label=mid)
        ax[1].plot(range(1,21),[v['log_likelihood_all'] for v in ex],'o-',label=mid)
        ax[2].plot(range(1,21),[np.mean(v['tv_by_village']) for v in ex],'o-',label=mid)
    for axis,title in zip(ax,['與Reference MAP ARI','全部456里log-likelihood','對齊後平均TV']):axis.set(xlabel='獨立單起點編號',ylabel=title,title=title);axis.legend()
    done(fig,'14-initialization-stability.png','20次單起點完整保留，未替換Reference',[18])
    fig,ax=plt.subplots(1,3,figsize=(18,6))
    for j,mid in enumerate(deep):
        ex=stability[mid]['sub']['experiments'];ax[0].plot(range(1,51),[v['ari'] for v in ex],'.-',label=mid)
        ax[1].plot(range(1,51),[np.mean(v['tv_by_village']) for v in ex],'.-',label=mid)
        ax[2].plot(range(1,51),[v['out_of_subsample_density']['difference'] for v in ex],'.-',label=mid)
    for axis,title in zip(ax,['共365里MAP ARI','全部456里對齊posterior平均TV','未抽樣91里平均loglik差']):axis.set(xlabel='原固定子樣本編號',ylabel=title,title=title);axis.legend()
    done(fig,'15-subsampling-hard-soft-stability.png','50次固定前處理子樣本：非無洩漏未來預測驗證',[19])
    sens=read('gmm_method_sensitivity.json')['experiments'];labs=list(sens);fig,ax=plt.subplots(1,2,figsize=(15,6))
    ax[0].barh(labs,[sens[k]['ari'] for k in labs],color='#3569a8');ax[0].set(xlabel='MAP ARI',xlim=(0,1),title='與主要S0 M03參考模型比較')
    ax[1].barh(labs,[np.mean(sens[k]['tv_by_village']) for k in labs],color='#a96545');ax[1].set(xlabel='平均posterior TV',xlim=(0,.5),title='對齊後後驗機率差')
    done(fig,'16-method-sensitivity.png','Raw／EB變更成員及後驗，正則化／S1影響較小',[20])
    fig,ax=plt.subplots(1,3,figsize=(18,9));mapvalue(ax[0],u['map'],'GMM原MAP成分',True)
    aligned=table.GMM_aligned_to_KMeans.to_numpy();disagree=aligned!=d['y_km'];mapvalue(ax[1],disagree.astype(int),'與KMeans對齊後成員不同（1）',True)
    mapvalue(ax[2],u['entropy'],'案例位置（背景為entropy）')
    caseids=list({r['village_id'] for r in cases});g=geo.loc[caseids].copy();g.geometry=g.geometry.representative_point();g.plot(ax=ax[2],color='red',markersize=18)
    done(fig,'17-MAP-and-disagreement-maps.png','原GMM硬分類、模型不一致與代表案例位置',[21])
    fig,ax=plt.subplots(1,3,figsize=(18,9))
    for k,axis in enumerate(ax):mapvalue(axis,prob[:,k],f'原Component{k} posterior（0–1）')
    done(fig,'18-component-probability-maps.png','三張成分後驗地圖使用相同0–1色階',[22])
    fig,ax=plt.subplots(1,3,figsize=(18,9))
    for axis,key,title in zip(ax,['max_posterior','entropy','probability_margin'],['最大後驗機率','正規化Entropy','後驗機率Margin']):mapvalue(axis,u[key],title+'（0–1）')
    done(fig,'19-classification-uncertainty-maps.png','GMM條件分類不確定性：完整固定456里',[23])
    fig,ax=plt.subplots(figsize=(18,8));ax.axis('off');lines=[
      '主要比較：Diagonal K3；BIC=10269.213，K1 diagonal=10450.535（同M03矩陣）',
      'MAP 227／134／95里；Soft mass約215.24／140.16／100.60；權重有效規模不是獨立N',
      '平均H約0.387；對KM ARI約0.465；GMM silhouette約0.108，低於KM約0.124',
      '初始化ARI中位約0.756；50子樣本ARI中位約0.621；平均posterior TV約0.133',
      'Raw／EB ARI約0.208／0.200，TV約0.396／0.394；不可只報較佳BIC',
      '建議OptionC：不確定性診斷；保留KMeans主模型，GMM正式採用與Finding04待審查',
      '未做B/C外部差異、GMM年度驗證、TrackB或Git寫入；5.2授權False']
    for j,line in enumerate(lines):ax.text(.02,.94-j*.135,line,fontsize=16,va='top')
    done(fig,'20-integrated-GMM-evidence.png','研究價值與反證並列：尚不預設Soft外部比較',[24])
    a.save(root,'figure_manifest.json',{'figure_count':len(manifest),'required_visualization_types':24,'figures':manifest})
    print('20 figures cover24 requested types',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=parser.parse_args();build(args.root)
