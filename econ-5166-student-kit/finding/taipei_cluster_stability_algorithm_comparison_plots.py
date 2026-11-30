"""Plot Unit 4.3 diagnostics from the recorded experiments."""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import dendrogram

from taipei_k_selection_cluster_validation_plots import config, begin, finish

import taipei_cluster_stability_algorithm_comparison_support as study

OUT, s = study.OUT, study.s
COLORS = ['#196975','#ad5217','#78549c','#204e9a']
CAPTION = 'B 僅 2024，A 為兩年合併。全樣本 456 里，子樣本 365 里。'
AX_LABELS = ['早尖峰','晚尖峰','深夜','週末','路口附近','追撞','側撞','人車代理']


def box(ax, by_group, color, title, ylabel):
    parts = ax.boxplot(by_group, patch_artist=True, tick_labels=[str(i) for i in range(1,len(by_group)+1)],
                       showfliers=True, flierprops=dict(marker='o',markersize=2,alpha=.35))
    for p in parts['boxes']:
        p.set_facecolor(color)
        p.set_alpha(.75)
    for m in parts['medians']:
        m.set_color('#131f2a')
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis='x',labelrotation=22)


def ids(ax, names):
    ax.set_xticks(range(1,len(names)+1),names,rotation=34,ha='right')
    ax.set_xlabel('路線／Pipeline／候選 K')


def draw(root):
    out=Path(root)/OUT
    config()
    S=s.read(out/'stability_summary_tables.json')
    data={k:v for r in S['routes'].values() for k,v in r['models'].items()}
    names=list(data)
    n2=[k for k in names if data[k]['k']==2]
    read=lambda file:pd.concat([pd.read_csv(out/study.CUTS[r]/file,dtype={'village_id':str}) for r in study.gate.PERIODS],ignore_index=True)
    init=read('initialization_stability_results.csv.gz')
    sub=read('subsampling_stability_results.csv.gz')
    pairs=read('pairwise_stability.csv.gz')
    villages=read('village_level_stability.csv')
    paired={r:s.read(out/study.CUTS[r]/'algorithm_comparison_metrics.json')['paired_replicates'] for r in study.gate.PERIODS}
    output=[]

    fig, axs=begin(2,2,(13,8),'起點數如何改變模型穩定性',CAPTION+' 每個設定 50 次，使用相同 seed。')
    for ax,family in zip(axs[:2],('init1','init50')):
        by=[]
        for mid in names:
            before=s.read(out/'stability_experiment_plan.json')['reference_models'][mid]['inertia']
            by.append((init[(init.candidate_model_id==mid)&(init.family==family)].objective/before-1)*100)
        box(ax,by,COLORS[0] if family=='init1' else COLORS[1],
            '單起點 n_init=1' if family=='init1' else '多起點 n_init=50','相對基準 Inertia 差異（%）')
        ax.axhline(0,color='#444444',linewidth=.8)
        ids(ax,names)
    for ax,kind,title in [(axs[2],'reference','同 Unit 4.2 基準的 ARI'),(axs[3],'pairwise','50 個重複結果之間的 ARI')]:
        for j,(family,color) in enumerate(zip(('init1','init50'),COLORS)):
            source=init if kind=='reference' else pairs
            col='candidate_model_id' if kind=='reference' else 'reference_model'
            by=[source[(source[col]==mid)&(source.family==family)].ari.dropna().to_numpy() for mid in names]
            offsets=np.arange(1,len(names)+1)+(.18 if j else -.18)
            ax.boxplot(by,positions=offsets,widths=.30,patch_artist=True,showfliers=False,
                       boxprops=dict(facecolor=color,alpha=.75),medianprops=dict(color='#191b1e'))
            ax.plot([],[],color=color,label='n_init=1' if j==0 else 'n_init=50',linewidth=5)
        ids(ax,names)
        ax.set_title(title)
        ax.set_ylabel('ARI')
    axs[2].legend(loc='lower right')
    output.append(finish(fig,out,'01-initialization.png'))

    fig, axs=begin(2,2,(13,8),'行政里子樣本的穩定性',CAPTION+' 各組 50 次，分位數為描述性。')
    for ax, fam,title,color in [(axs[0],'fixed','K-means 固定前處理',COLORS[0]),(axs[1],'ward_sub','Ward 固定前處理',COLORS[1])]:
        box(ax,[sub[(sub.candidate_model_id==m)&(sub.family==fam)].ari for m in names],color,title,'對自身完整基準 ARI')
        ids(ax,names)
        ax.set_ylim(-.08,1.05)
    for r,ax in zip(study.gate.PERIODS,axs[2:]):
        mids=[m for m in n2 if m.startswith(r)]
        for mid,color in zip(mids,COLORS):
            batch=[v for v in paired[r] if v['model_id']==mid and v['mode']=='refit']
            df=pd.DataFrame(batch)
            base=sub[(sub.candidate_model_id==mid)&(sub.family=='fixed')][['sample_id','ari']]
            df=df.merge(base,on='sample_id',how='left')
            ax.scatter(df.ari,df.ari+df.other_minus_fixed_ari,label=mid,s=18,alpha=.53,color=color)
        ax.plot([-.03,1.02],[-.03,1.02],color='#555',linestyle='--',linewidth=1)
        ax.set(xlim=(-.06,1.04),ylim=(-.06,1.04),xlabel='固定前處理 ARI',ylabel='完整前處理重擬 ARI',
               title=f'Route {r}：相同子樣本與 K-means seed')
        ax.legend(fontsize=8)
    output.append(finish(fig,out,'02-subsample-and-refit.png'))

    fig, axs=begin(2,2,(13,8),'群組與逐里穩定性',CAPTION+' K-means 固定前處理，50 次。')
    group, sizes = [], []
    for mid in names:
        row=data[mid]['families']['fixed']['groups']
        group.append([g['jaccard']['median'] for g in row.values()])
        sizes.append([g['matched_n']['p95']-g['matched_n']['p5'] for g in row.values()])
    box(axs[0],group,COLORS[0],'各基準群 Jaccard 中位數','跨群分布')
    box(axs[1],sizes,COLORS[1],'各群匹配規模的 P95 − P5','里數')
    box(axs[2],[villages[(villages.candidate_model_id==m)&(villages.family=='fixed')].stability
                for m in names],COLORS[2],'逐里指派穩定性分布','一致／納入次數')
    for ax in axs[:3]:
        ids(ax,names)
    baseline=villages[villages.family=='fixed']
    for i,m in enumerate(n2):
        d=baseline[baseline.candidate_model_id==m]
        axs[3].scatter(d.minimum_denominator,d.stability,s=8,alpha=.35,label=m,color=COLORS[i])
    axs[3].set(xscale='log',xlabel='A1 最小有效分母（對數刻度）',ylabel='一致／納入次數',title='低分母與逐里一致比例（K=2）')
    axs[3].legend(fontsize=7)
    output.append(finish(fig,out,'03-group-and-village.png'))

    fig, axs=begin(2,2,(12,8),'里級品質與重抽樣一致程度',CAPTION+' K=2，K-means 固定前處理，50 次。')
    for ax,mid in zip(axs,n2):
        v=baseline[baseline.candidate_model_id==mid]
        ax.scatter(v.reference_silhouette,v.stability,s=10,alpha=.28,label='基準 Silhouette',color=COLORS[0])
        bx=ax.twiny()
        bx.scatter(v.reference_absolute_margin,v.stability,s=10,alpha=.18,label='基準 margin',color=COLORS[1])
        bx.set_xlabel('最近兩中心距離差',color=COLORS[1],fontsize=9)
        ax.set(xlabel='基準 Silhouette',ylabel='一致／納入次數',title=mid)
        ax.xaxis.label.set_color(COLORS[0])
        ax.legend(handles=ax.get_legend_handles_labels()[0]+bx.get_legend_handles_labels()[0],loc='lower right',fontsize=7)
    output.append(finish(fig,out,'04-village-distance-quality.png'))

    fig, axs=begin(2,3,(13,9),'固定前處理的共分群比例',CAPTION+' 50 次。先依基準群排序，群內依固定里碼。')
    for row,r in enumerate(study.gate.PERIODS):
        selected=[mid for mid in names if mid.startswith(r) and data[mid]['k'] in (2,8)]
        with np.load(out/study.CUTS[r]/'coassignment_matrices.npz',allow_pickle=False) as folder:
            for ax,mid in zip(axs[row*3:row*3+3],selected):
                name=mid.replace('-','_')
                q=folder[name+'__rate']
                y=folder[name+'__reference_labels']
                groups=np.where(np.diff(y))[0]+.5
                image=ax.imshow(q,vmin=0,vmax=1,cmap='viridis',rasterized=True,interpolation='nearest')
                for a in groups:
                    ax.axhline(a,color='white',linewidth=.48,alpha=.65)
                    ax.axvline(a,color='white',linewidth=.48,alpha=.65)
                ax.set(title=mid,xlabel='里序',ylabel='里序')
                ax.grid(False)
    fig.colorbar(image,ax=axs,shrink=.7,label='共同分群次數／有效共同納入次數')
    output.append(finish(fig,out,'05-coassignment.png'))

    fig, axs=begin(2,2,(13,8),'Ward 完整樣本階層樹',CAPTION+' 歐氏 Ward。末端標籤為截短節點內的里數。')
    for i,r in enumerate(study.gate.PERIODS):
        registry=s.read(out/study.CUTS[r]/'ward_model_registry.json')
        with np.load(out/study.CUTS[r]/'ward_linkage_matrices.npz',allow_pickle=False) as trees:
            for j,candidate in enumerate(('M03','M04')):
                ax=axs[i*2+j]
                z=trees[f'{r}-{candidate}-full']
                dendrogram(z,ax=ax,truncate_mode='lastp',p=18,show_leaf_counts=True,leaf_font_size=7,
                           above_threshold_color='#35455c',color_threshold=0)
                for k,color in zip(study.gate.MODEL_K[r][candidate],COLORS):
                    rec=registry[f'{r}-{candidate}-K{k}-ward_full-00']
                    a,b=rec['cut']['height_last_included'],rec['cut']['height_first_excluded']
                    sizes='/'.join(map(str,rec['metric']['sizes']))
                    ax.axhline((a+b)/2,color=color,linestyle='--',linewidth=1.2,label=f'K={k}（{sizes}）')
                ax.set(title=f'{r} {candidate}',xlabel='階層末端節點',ylabel='SciPy 合併高度')
                ax.legend(fontsize=7)
    output.append(finish(fig,out,'06-ward-dendrogram.png'))

    fig, axs=begin(2,2,(12,8),'K-means 與 Ward 的成員列聯',CAPTION+' 四組 K=2 為代表，皆為完整樣本。')
    for ax,mid in zip(axs,n2):
        tab=np.array(data[mid]['ward_agreement']['table'])
        ax.imshow(tab,cmap='Blues',vmin=0,vmax=tab.max()*1.07)
        for (i,j),n in np.ndenumerate(tab):
            ax.text(j,i,str(n),ha='center',va='center',color='white' if n>tab.max()*.55 else '#182331')
        ax.set(title=f'{mid}（ARI {data[mid]["ward_agreement"]["ari"]:.3f}）',xlabel='Ward 原標籤',ylabel='K-means 原標籤',
               xticks=[0,1],yticks=[0,1])
        ax.grid(False)
    output.append(finish(fig,out,'07-algorithm-overlap.png'))

    fig, axs=begin(2,2,(13,8),'演算法在相同矩陣上的評估',CAPTION+' 內部評估使用完整樣本，穩定性為 50 次對各自基準。')
    for ax,metric,title in [(axs[0],'silhouette','平均 Silhouette'),(axs[1],'ch','Calinski–Harabasz'),(axs[2],'db','Davies–Bouldin')]:
        for algo,key,color in [('K-means','internal',COLORS[0]),('Ward','ward_internal',COLORS[1])]:
            y=[d[key][metric]['mean'] if metric=='silhouette' else d[key][metric] for d in data.values()]
            ax.plot(range(1,len(names)+1),y,'o-',color=color,label=algo)
        ax.set_title(title)
        ids(ax,names)
    for algo,fam,color in [('K-means','fixed',COLORS[0]),('Ward','ward_sub',COLORS[1])]:
        ref=[d['families'][fam]['reference']['ari'] for d in data.values()]
        axs[3].plot(range(1,len(names)+1),[t['median'] for t in ref],'o-',color=color,label=algo)
        axs[3].fill_between(range(1,len(names)+1),[t['p5'] for t in ref],[t['p95'] for t in ref],color=color,alpha=.12)
    axs[3].set_title('自身子樣本 ARI 中位數與 P5–P95')
    ids(axs[3],names)
    axs[0].legend()
    axs[3].legend()
    output.append(finish(fig,out,'08-algorithm-quality-and-stability.png'))

    fig, axs=begin(2,2,(13,8),'各群的原始事故組成穩定性',CAPTION+' K=2 固定前處理。點為中位數，線為 P5–P95。')
    for ax,mid in zip(axs,n2):
        d=data[mid]['families']['fixed']['profiles']['groups']
        for g,color in zip(d,COLORS):
            x=np.arange(8)+(int(g)-.5)*.2
            values=d[g]['raw_mean']
            y=np.array([v['median'] for v in values])
            ax.errorbar(x,y,yerr=[y-[v['p5'] for v in values],[v['p95'] for v in values]-y],fmt='o',capsize=2,
                        color=color,label=f'基準群 {g}')
        ax.set_xticks(range(8),AX_LABELS,rotation=30,ha='right')
        ax.set(title=mid,ylabel='等里原始事故比例')
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        ax.legend(fontsize=7)
    output.append(finish(fig,out,'09-accident-profiles.png'))

    fig, axs=begin(2,2,(12,7),'研究區塊在群間變異中的占比',CAPTION+' K=2，共同未加權 M03 空間，子樣本 50 次。')
    for ax,mid in zip(axs,n2):
        d=data[mid]['families']
        for i,(f,color) in enumerate(zip(('fixed','refit','ward_sub'),COLORS)):
            row=[d[f]['blocks'][j]['share_of_full_bss'] for j in study.BLOCKS]
            x=np.arange(3)+(i-1)*.19
            y=np.array([j['median'] for j in row])
            ax.errorbar(x,y,yerr=[y-[v['p5'] for v in row],[v['p95'] for v in row]-y],fmt='o',capsize=3,color=color,
                        label={'fixed':'K-means 固定','refit':'K-means 重擬','ward_sub':'Ward 固定'}[f])
        ax.set(xticks=range(3),xticklabels=['時間','位置','碰撞型態'],title=mid,ylabel='占全體 BSS',ylim=(0,1))
        ax.yaxis.set_major_formatter(PercentFormatter(1))
    axs[0].legend(fontsize=8)
    output.append(finish(fig,out,'10-research-blocks.png'))

    fig,axs=begin(1,1,(12,5.6),'十組候選的穩定性證據',CAPTION+' 逐欄比較，指標未加總。')
    ax=axs[0]
    data_matrix=np.array([[d['families'][f]['reference']['ari']['median'] for f in ['init1','init50','fixed','ward_sub']]+
                          [d['ward_agreement']['ari']] for d in data.values()])
    im=ax.imshow(data_matrix,vmin=0,vmax=1,cmap='YlGnBu',aspect='auto')
    for (i,j),v in np.ndenumerate(data_matrix):
        ax.text(j,i,f'{v:.3f}',ha='center',va='center',color='white' if v>.64 else '#222')
    ax.set_xticks(range(5),['單起點基準','多起點基準','K-means 子樣本','Ward 子樣本','完整樣本演算法比較'])
    ax.set_yticks(range(len(names)),names)
    ax.set_ylabel('路線／Pipeline／候選 K')
    ax.grid(False)
    fig.colorbar(im,ax=ax,label='ARI')
    output.append(finish(fig,out,'11-candidate-evidence.png'))
    return output


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    print(draw(parser.parse_args().root))
