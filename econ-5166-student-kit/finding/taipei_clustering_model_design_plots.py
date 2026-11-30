"""Unit 4.1 baseline figures. Labels remain in their original model order."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import PercentFormatter
import numpy as np

import taipei_clustering_model_design_support as model

SHORT=['早尖峰','晚尖峰','深夜','週末','路口及附近','追撞','側撞','人車碰撞代理']
COLORS=['#286985','#c47a4d']
FIGURES={
    '01-size-and-inertia':'群組規模與 K=1 至 K=2 的相對下降',
    '02-model-centers':'八個模型的原特徵空間群中心',
    '03-proportion-centers':'反轉換後的比例尺度輪廓',
    '04-assignment-distances':'最近中心距離與歐氏距離差',
    '05-low-count':'低分母里指派及 Wilson 寬度',
    '06-membership':'M03 與 M04 原始標籤列聯表',
}


def plots(root,ret):
    out=Path(root)/model.OUT; out.mkdir(parents=True,exist_ok=True)
    font=Path('C:/Windows/Fonts/msjh.ttc')
    if font.is_file():
        font_manager.fontManager.addfont(font)
        plt.rcParams['font.family']=[font_manager.FontProperties(fname=font).get_name(),'DejaVu Sans']
    plt.rcParams.update({'axes.unicode_minus':False,'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    labels=['M01','M02','M03','M04']; routes=('A','B'); paths=[]
    periods={'A':'S0 合併期','B':'S0 2024'}
    def key(r,m): return f'{r}-{m}-K2'
    def finish(i,fig,note,legend=None):
        name=list(FIGURES)[i-1]; fig.suptitle(FIGURES[name],fontsize=17,y=.98)
        fig.text(.018,.014,note,color='#355068',fontsize=9)
        if legend:
            fig.legend(*legend,loc='lower center',bbox_to_anchor=(.5,.032),ncol=len(legend[1]),frameon=False,fontsize=10)
        fig.tight_layout(rect=(.015,.10 if legend else .05,.99,.94))
        path=out/(name+'.png'); fig.savefig(path,dpi=125,bbox_inches='tight',pad_inches=.16); plt.close(fig); paths.append(path)

    fig,ax=plt.subplots(2,2,figsize=(13,8.4))
    for j,r in enumerate(routes):
        d=[ret['diagnostics'][key(r,m)] for m in labels]; nums=np.array([x['cluster_sizes'] for x in d])
        ax[0,j].bar(labels,nums[:,0],label='Cluster 0',color=COLORS[0]); ax[0,j].bar(labels,nums[:,1],bottom=nums[:,0],label='Cluster 1',color=COLORS[1])
        for k,pair in enumerate(nums):
            for v,y in zip(pair,[pair[0]/2,pair[0]+pair[1]/2]):
                ax[0,j].text(k,y,str(v),ha='center',va='center',color='white',fontweight='bold')
        ax[0,j].set(title=f'Route {r}｜{periods[r]}',ylabel='行政里數',ylim=(0,475))
        ax[1,j].bar(labels,[x['relative_inertia_drop'] for x in d],color=COLORS[0]); ax[1,j].set(xlabel='候選',ylabel='1 減 K2 Inertia / K1 TSS',ylim=(0,.42)); ax[1,j].yaxis.set_major_formatter(PercentFormatter(1))
    finish(1,fig,'基準模型｜各候選 n=456，8 維，里等權。Inertia 相對各自 K=1 基準。標籤原值不跨模型對應。',ax[0,0].get_legend_handles_labels())

    fig,ax=plt.subplots(2,4,figsize=(17,6.4))
    common=max(np.abs(ret['centers'][key(r,m)]['space_model']).max() for r in routes for m in labels[1:])
    for i,r in enumerate(routes):
        for j,m in enumerate(labels):
            a=ax[i,j]; data=np.asarray(ret['centers'][key(r,m)]['space_model']); low,hi,cmap=(0,1,'YlGnBu') if j==0 else (-common,common,'RdBu_r')
            image=a.imshow(data,aspect='auto',vmin=low,vmax=hi,cmap=cmap)
            a.set(title=f'{r}｜{m}',yticks=[0,1],yticklabels=['Cluster 0','Cluster 1'],xticks=range(8),xticklabels=SHORT)
            a.tick_params(axis='x',rotation=61); fig.colorbar(image,ax=a,shrink=.65,pad=.025)
    finish(2,fig,'A 為 S0 合併期，B 為 S0 2024。M01 色階為原比例，其餘為模型座標；M04 已含區塊權重平方根。')

    fig,ax=plt.subplots(2,4,figsize=(17,7.4),sharey=True)
    for i,r in enumerate(routes):
        for j,m in enumerate(labels):
            a=ax[i,j]; data=np.asarray(ret['centers'][key(r,m)]['scale_proportion'])
            for g,c in enumerate(COLORS): a.plot(range(8),data[g],marker='o',ms=4,color=c,label=f'Cluster {g}')
            a.set(title=f'{r}｜{m}',ylim=(0,1),xticks=range(8),xticklabels=SHORT)
            a.tick_params(axis='x',rotation=61)
            if j==0:
                a.set_ylabel('比例尺度'); a.yaxis.set_major_formatter(PercentFormatter(1))
    finish(3,fig,'S0/T0｜M01、M02 回到原比例尺度，M03、M04 回到相容平滑尺度。中心是里等權座標。',ax[0,0].get_legend_handles_labels())

    fig,ax=plt.subplots(2,2,figsize=(14.5,8.6))
    a=ret['assignments']
    for i,r in enumerate(routes):
        for j,(field,title) in enumerate([('nearest_centroid_distance','最近中心歐氏距離'),('margin','次近減最近歐氏距離')]):
            vals=[a[(a.route==r)&(a.candidate_id==m)][field] for m in labels]
            box=ax[i,j].boxplot(vals,tick_labels=labels,patch_artist=True,flierprops={'markersize':2,'alpha':.4})
            for p in box['boxes']: p.set_facecolor('#dce8ec')
            ax[i,j].set(title=f'{r}｜{periods[r]}｜{title}',ylabel='實際模型空間距離',xlabel='候選')
    finish(4,fig,'各組 456 里。距離受各模型座標尺度影響；margin 供描述性可靠性診斷。')

    fig,ax=plt.subplots(2,2,figsize=(14,7.8))
    for i,r in enumerate(routes):
        one=a[(a.route==r)&a.village_id.isin(model.SPECIAL)]
        for lab,c in enumerate(COLORS):
            p=one[one.assigned_label==lab]
            ids={v:j for j,v in enumerate(model.SPECIAL)}
            ax[i,0].scatter([labels.index(ca)+.2*(ids[v]-1) for ca,v in zip(p.candidate_id,p.village_id)],
                            [ids[v] for v in p.village_id],color=c,s=34,label=f'Cluster {lab}',alpha=.86)
        fixed=one[one.candidate_id=='M03'].set_index('village_id').loc[model.SPECIAL]
        titles=[f'{n}（分母 {d}）' for n,d in zip(fixed.village,fixed.minimum_valid_denominator)]
        ax[i,0].set(title=f'{r}｜低分母案例原標籤',yticks=[0,1,2],yticklabels=titles,xticks=range(4),xticklabels=labels,ylim=(-.42,2.42))
        groups=a[(a.route==r)&a.denominator_lt5&a.candidate_id.eq('M03')].sort_values('wilson_max_width')
        y=np.arange(len(groups)); ax[i,1].barh(y,groups.wilson_max_width,color=[COLORS[k] for k in groups.assigned_label]);
        ax[i,1].set(title=f'{r}｜M03 分母 1–4 的里',yticks=y,yticklabels=groups.village,xlabel='每里八特徵最大 Wilson 寬',xlim=(0,1)); ax[i,1].xaxis.set_major_formatter(PercentFormatter(1))
    finish(5,fig,'固定三個里另列年度真實最小分母。Wilson 寬來自 Unit 3.5，顏色是各自原始標籤。',ax[0,0].get_legend_handles_labels())

    fig,ax=plt.subplots(1,2,figsize=(12,5.35))
    for j,r in enumerate(routes):
        rec=next(x for x in ret['comparisons'] if x['route']==r and x['before']==key(r,'M03') and x['after']==key(r,'M04'))
        data=np.array(rec['raw_label_contingency']); a=ax[j]; im=a.imshow(data,cmap='Blues',vmin=0,vmax=max(data.ravel()))
        for i,k in np.ndindex(data.shape): a.text(k,i,str(data[i,k]),ha='center',va='center',color='white' if data[i,k]>data.max()*.6 else '#193a50',fontsize=15)
        a.set(xlabel='M04 原始標籤',ylabel='M03 原始標籤',xticks=[0,1],yticks=[0,1],title=f'{r}｜ARI={rec["ari"]:.3f}｜共同里 {rec["n_common"]}')
        fig.colorbar(im,ax=a,shrink=.64,label='行政里數')
    finish(6,fig,'兩路線分開比較。對齊後的成員資料與原始列聯表均保存，僅作 K=2 基準診斷。')
    return paths
