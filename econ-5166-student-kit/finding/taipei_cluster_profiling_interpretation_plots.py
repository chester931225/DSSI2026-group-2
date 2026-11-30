"""Visualize frozen accident profiles, labels and EPSG:3826 geography in Unit 4.4."""

import argparse
from pathlib import Path
import textwrap

import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch
import numpy as np
import pandas as pd

from taipei_k_selection_cluster_validation_plots import config, begin, finish

import taipei_cluster_profiling_interpretation_support as study

OUT,s,gate=study.OUT,study.s,study.gate
NAMES=study.FEATURE_NAMES
COLORS=['#276c86','#c06427','#64905a','#8a477d','#b08e28','#537194','#b35172','#4c9284']
LOCATION=4
PERIOD='Route B：2024；Route A：2024–2025 合併。每模型 456 里。'


def percent(ax, axis='y'):
    from matplotlib.ticker import PercentFormatter
    (ax.xaxis if axis=='x' else ax.yaxis).set_major_formatter(PercentFormatter(1))


def read_files(root):
    base=root/OUT
    d={name:s.read(base/f) for name,f in study.EXPORTS.items()}
    run=s.read(base/'profile_run_summary.json')
    f=pd.read_csv(base/'cluster_village_profiles.csv.gz',dtype={'village_id':str,'district_id':str,'period':str})
    geometry=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp')[['CPTVID','CPTID','geometry']].rename(
        columns={'CPTVID':'village_id','CPTID':'district_id'})
    assert len(geometry)==456 and geometry.village_id.is_unique and geometry.crs.to_epsg()==3826
    geo=geometry.set_index('village_id')
    districts=geometry.dissolve(by='district_id')
    return d,run,f,geo,districts


def map_base(ax, frame, districts):
    districts.boundary.plot(ax=ax,color='#243542',linewidth=.70,zorder=3)
    ax.set_aspect('equal')
    ax.set_axis_off()


def map_clusters(ax, frame, districts, labels, names, title, named=True):
    k=len(names)
    cmap=ListedColormap(COLORS[:k])
    norm=BoundaryNorm(np.arange(k+1)-.5,k)
    frame.plot(ax=ax,column=labels,cmap=cmap,norm=norm,linewidth=.12,edgecolor='#fbfbfb')
    map_base(ax,frame,districts)
    ax.set_title(title,fontsize=11)
    if named:
        text=[f'{i}  '+v['zh'].removesuffix('型') for i,v in enumerate(names)]
    else:
        text=[f'對齊群 {i}' for i in range(k)]
    ax.legend(handles=[Patch(facecolor=c,label=v) for c,v in zip(COLORS,text)],
              fontsize=7.4,loc='lower right',framealpha=.95,title='原標籤與暫稱' if named else '凍結對齊',title_fontsize=8)


def labels(ax, xs):
    ax.set_xticks(range(len(xs)),xs,rotation=27,ha='right')


def draw(root):
    root=Path(root)
    f_out=root/OUT
    gate.authorize(root)
    ready=s.read(f_out/'execution_readiness.json')
    for k,v in ready['source_hashes'].items():
        if k.startswith('data/raw/G97_A_CAVLGE_P.'):
            s.verify_file(root/k,v)
    config()
    docs, run, data, geo, districts=read_files(root)
    profiles=docs['profile']
    mids=list(profiles)
    detail=[m for a in gate.DETAILED.values() for m in a]
    fields=run['features']
    lookup={m:data[data.model_id==m].copy() for m in mids}
    def plotframe(m):
        f=lookup[m].set_index('village_id').loc[geo.index].drop(columns='district_id')
        assert len(f)==456 and f.label.notna().all()
        return geo.join(f,validate='one_to_one')
    outputs=[]

    fig,axs=begin(2,1,(12,8),'十組候選的群組規模與低分母',PERIOD)
    for i,m in enumerate(mids):
        g=profiles[m]
        offset=0
        for item in g:
            size=item['count']
            label=item['label']
            axs[0].barh(i,size,left=offset,color=COLORS[label],height=.71)
            if size>=25:
                axs[0].text(offset+size/2,i,f'{label}: {size}',ha='center',va='center',fontsize=8,color='white')
            offset+=size
            axs[1].scatter(i,item['low_denominator_lt10']/size,s=5+size/4,color=COLORS[label],alpha=.8,
                           edgecolor='white',linewidth=.5)
    axs[0].set(yticks=range(len(mids)),yticklabels=mids,xlabel='里數',xlim=(0,456),title='原標籤群組規模')
    axs[0].invert_yaxis()
    labels(axs[1],mids)
    axs[1].set(title='每個點為一群，大小對應群規模',ylabel='A1 最低有效分母 <10 里占比')
    percent(axs[1])
    outputs.append(finish(fig,f_out,'01-cluster-size-and-low-denominator.png'))

    heat_groups=[(m,g) for m in detail for g in range(len(profiles[m]))]
    heat_raw=np.array([profiles[m][g]['equal_village_mean'] for m,g in heat_groups])
    heat_delta=np.array([docs['contrasts'][m]['city_difference'][g]['pp'] for m,g in heat_groups])
    fig,axs=begin(1,2,(14,9),'主要候選群組的事故組成',PERIOD+' 以原始比例等里平均。')
    for ax,value,cmap,title,tag in [(axs[0],100*heat_raw,'YlGnBu','原始比例（%）','%'),
                                    (axs[1],heat_delta,'RdBu_r','相對於各路線全市平均（百分點）','百分點')]:
        limit=max(15,np.abs(heat_delta).max())
        im=ax.imshow(value,aspect='auto',cmap=cmap,vmin=0 if tag=='%' else -limit,
                     vmax=75 if tag=='%' else limit)
        labels(ax,NAMES)
        ax.set_yticks(range(len(heat_groups)),[f'{m} · {g}' for m,g in heat_groups])
        ax.set_title(title)
        ax.grid(False)
        for (i,j),z in np.ndenumerate(value):
            ax.text(j,i,f'{z:.1f}',ha='center',va='center',fontsize=7,
                    color='white' if (z>48 if tag=='%' else abs(z)>limit*.55) else '#121f26')
        fig.colorbar(im,ax=ax,shrink=.75,label=tag)
    outputs.append(finish(fig,f_out,'02-raw-profiles-and-city-contrasts.png'))

    for m in ('A-M03-K3','A-M04-K2','B-M04-K2'):
        k=len(profiles[m])
        fig,axs=begin(2,4,(14,7.6),f'{m} 逐里原始比例與群組摘要',
                      PERIOD+' 箱形圖為里級分布，符號為三種群組摘要。')
        z=lookup[m]
        for j,(ax,feature) in enumerate(zip(axs,fields)):
            arrays=[z[z.label==g][f'raw_{feature}'].to_numpy() for g in range(k)]
            bp=ax.boxplot(arrays,positions=np.arange(k),widths=.45,patch_artist=True,showfliers=True,
                          flierprops={'markersize':2,'alpha':.25},medianprops={'color':'#212528'})
            for g, patch in enumerate(bp['boxes']):
                patch.set_facecolor(COLORS[g]);patch.set_alpha(.54)
            for offset,field,marker,color,label in [(-.16,'equal_village_mean','o','#111d29','原始等里'),
                                                    (0.,'weighted_ratio','s','#94531e','有效事故加權'),
                                                    (.16,'smoothed_mean','^','#316d31','相容平滑等里')]:
                ax.scatter(np.arange(k)+offset,[p[field][j] for p in profiles[m]],marker=marker,c=color,s=28,zorder=4,label=label)
            ax.set_title(NAMES[j])
            ax.set_xticks(np.arange(k),[f'群 {g}' for g in range(k)])
            percent(ax)
            ax.set_ylim(bottom=0)
        axs[0].legend(loc='upper left',fontsize=7)
        outputs.append(finish(fig,f_out,f'03-{m.lower()}-feature-distributions.png'))

    fig,axs=begin(1,2,(13,6.4),'研究面向的群間變異',PERIOD+' 每路線使用共同未加權標準化。')
    keys=('Temporal','Location','Collision')
    for col,method in enumerate(('share_of_total_bss','partition_share')):
        ax=axs[col]
        for j,key in enumerate(keys):
            vals=[docs['blocks'][m]['blocks'][key][method] for m in mids]
            if col==0:
                old=sum(np.array([docs['blocks'][m]['blocks'][k][method] for m in mids]) for k in keys[:j])
                ax.barh(range(len(mids)),vals,left=old,color=COLORS[j],label=['時間','位置','碰撞'][j])
            else:
                ax.scatter(vals,np.arange(len(mids))+(j-1)*.13,color=COLORS[j],label=['時間','位置','碰撞'][j])
        ax.set(yticks=range(len(mids)),yticklabels=mids,xlabel='占總 BSS' if col==0 else '區塊內 BSS/TSS')
        ax.invert_yaxis()
        percent(ax,'x')
    axs[0].legend(ncol=3,loc='lower right')
    axs[1].legend()
    outputs.append(finish(fig,f_out,'04-feature-blocks.png'))

    fig,axs=begin(2,2,(13,8),'主要群組的輪廓重抽樣穩定性',
                  PERIOD+' 50 次固定前處理子樣本。點為中位數，線為描述性 P5–P95，空圈為完整基準。')
    for ax,m in zip(axs,['A-M03-K3','A-M04-K2','B-M04-K2','A-M04-K3']):
        stab=docs['stability'][m]['groups']
        for i,(g,values) in enumerate(stab.items()):
            p=values['raw_mean'];xx=np.arange(8)+(i-(len(stab)-1)/2)*.25
            mid=np.array([r['median'] for r in p])
            lo=np.array([r['p5'] for r in p])
            hi=np.array([r['p95'] for r in p])
            ax.errorbar(xx,mid,yerr=[mid-lo,hi-mid],fmt='o',color=COLORS[i],capsize=2,label=f'群 {g}')
            ax.scatter(xx,values['reference_raw_equal_village_mean'],facecolors='none',edgecolors=COLORS[i],s=48)
        labels(ax,NAMES)
        ax.set(title=m,ylabel='原始比例')
        percent(ax)
        ax.legend(fontsize=7)
    outputs.append(finish(fig,f_out,'05-profile-resampling.png'))

    for route,selected in gate.DETAILED.items():
        fig,axs=begin(2,2,(12,11.5),f'Route {route} 候選分群地圖',
                      PERIOD+' 群色只在同一模型內有意義。')
        for ax,m in zip(axs,selected):
            map_clusters(ax,plotframe(m),districts,'label',docs['naming'][m],m)
        for ax in axs[len(selected):]:
            ax.set_axis_off()
        outputs.append(finish(fig,f_out,f'06-route-{route.lower()}-cluster-maps.png'))

    fig,axs=begin(2,4,(15,8),'各行政區內的群組分布',PERIOD+' 每列的占比合計 100%。')
    for ax,m in zip(axs,detail):
        f=pd.DataFrame(docs['geography'][m]['district_group'])
        x=f.pivot(index='district',columns='group',values='share_within_district')
        im=ax.imshow(x.to_numpy(),vmin=0,vmax=1,cmap='YlGnBu',aspect='auto')
        ax.set(yticks=range(len(x)),yticklabels=x.index,xticks=x.columns,xlabel='原標籤',title=m)
        ax.grid(False)
        for (i,j),val in np.ndenumerate(x.to_numpy()):
            ax.text(j,i,f'{100*val:.0f}',ha='center',va='center',fontsize=6.5,color='white' if val>.6 else '#172027')
    axs[-1].set_axis_off()
    fig.colorbar(im,ax=axs,shrink=.68,label='行政區內占比')
    outputs.append(finish(fig,f_out,'07-district-cluster-distribution.png'))

    fig,axs=begin(3,3,(13,13),'逐里指派可靠性',PERIOD+' 前序固定前處理抽樣的經驗一致率。')
    for i,m in enumerate(['A-M03-K3','A-M04-K2','B-M04-K2']):
        f=plotframe(m)
        for j,key in enumerate(('assignment_stability','reference_silhouette','denominator_lt10')):
            ax=axs[3*i+j]
            if key=='denominator_lt10':
                f.assign(quality=f[key].astype(int)).plot(ax=ax,column='quality',cmap=ListedColormap(['#e2e5e6','#aa3e28']),
                                      vmin=0,vmax=1,edgecolor='white',linewidth=.10)
                ax.legend(handles=[Patch(color='#aa3e28',label='<10'),Patch(color='#e2e5e6',label='≥10')],fontsize=7,loc='lower right')
            else:
                f.plot(ax=ax,column=key,cmap='viridis' if j==0 else 'RdBu',
                       vmin=0 if j==0 else -.25,vmax=1 if j==0 else .40,legend=True,
                       legend_kwds={'shrink':.55},edgecolor='white',linewidth=.10)
            map_base(ax,f,districts)
            ax.set_title(m+' · '+['一致率','Silhouette','最小有效分母'][j],fontsize=10)
    outputs.append(finish(fig,f_out,'08-village-reliability-maps.png'))

    fig,axs=begin(2,2,(13,8),'K-means 與既有 Ward 的事故輪廓差異',
                  PERIOD+' 對齊後 Ward 減 K-means。比較原始等里比例。')
    for ax,m in zip(axs,('A-M03-K3','A-M04-K2','B-M03-K2','B-M04-K2')):
        for item in docs['ward'][m]['groups']:
            j=item['matched_kmeans_label']
            ax.plot(np.arange(8),item['raw_delta_pp_aligned'],'o-',color=COLORS[j],label=f'K-means 群 {j}')
        ax.axhline(0,linewidth=.8,color='#333')
        labels(ax,NAMES)
        ax.set(ylabel='百分點差',title=f'{m} · ARI {docs["interpretation"][m]["ward_ari"]:.3f}')
        ax.legend(fontsize=7,ncol=2)
    outputs.append(finish(fig,f_out,'09-aligned-ward-profiles.png'))

    fig,axs=begin(1,3,(14,7),'既有 Ward 的行政里分布',PERIOD+' 色彩依同模型的最大重疊對齊。')
    for ax,m in zip(axs,('A-M03-K3','A-M04-K2','B-M04-K2')):
        map_clusters(ax,plotframe(m),districts,'aligned_ward_label',docs['naming'][m],m,named=False)
    outputs.append(finish(fig,f_out,'10-ward-comparison-maps.png'))

    fig,axs=begin(1,2,(13,6.8),'候選解釋性的多項證據',PERIOD+' 各指標分列，未加總。')
    ev=docs['interpretation']
    heat=np.array([[ev[m]['fixed_subsample_ari']['median'],ev[m]['fixed_subsample_ari']['p5'],ev[m]['ward_ari'],
                    ev[m]['weakest_group_jaccard'],ev[m]['silhouette']] for m in mids])
    ax=axs[0]
    im=ax.imshow(heat,aspect='auto',vmin=0,vmax=1,cmap='YlGnBu')
    ax.set_yticks(range(len(mids)),mids)
    labels(ax,['子樣本 ARI 中位','子樣本 ARI P5','Ward ARI','最弱群 Jaccard','Silhouette'])
    ax.grid(False)
    for (i,j),v in np.ndenumerate(heat):
        ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=8,color='white' if v>.65 else '#202732')
    fig.colorbar(im,ax=ax,shrink=.7)
    ax=axs[1]
    for j,name in enumerate(['same_label_edge_share','size_matched_baseline_edge_share']):
        ax.plot([ev[m][name] for m in mids],range(len(mids)),'o-',color=COLORS[j],
                label=['相鄰同群','僅依規模的參考值'][j])
    ax.set(yticks=range(len(mids)),yticklabels=mids,xlabel='固定 Queen 鄰接同群比例')
    ax.invert_yaxis()
    percent(ax,'x')
    ax.legend()
    outputs.append(finish(fig,f_out,'11-interpretability-diagnostics.png'))
    return outputs


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    print(draw(ap.parse_args().root))
