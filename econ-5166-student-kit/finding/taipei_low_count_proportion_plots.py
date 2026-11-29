"""Figures from the actual Unit 3.5 tables and a separately labeled simulation."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd
from scipy.stats import beta

import taipei_low_count_proportion_support as model
from taipei_spatial_heterogeneity_plots import Figures, LABEL, COLORS

PLOTS={
    '01-wilson':'十項 Wilson 寬度及有效分母', '02-low-count':'低分母行政里的 Wilson 區間',
    '03-fixed-priors':'固定先驗及各固定強度比較','04-eb-priors':'合併期與 2024 的 EB 先驗',
    '05-posterior-weight':'原比例、後驗均值及收縮權重','06-distributions-ranks':'分布、變異及行政里排序',
    '07-dependence':'方法間 A2 Pearson 矩陣差','08-validation':'計數拆分驗證與分母組結果',
    '09-simulation':'模擬偏差平方與變異取捨','10-spatial':'Moran I 及行政區間變異占比',
    '11-side-collision-map':'側撞原比例及候選估計地圖','12-representation':'地理涵蓋與 Wilson 區間寬度',
    '13-frozen-years':'2024 先驗固定應用至 2025','14-candidate-comparison':'候選方法證據綜合比較',
}
METHOD={'raw':'原比例','laplace':'Laplace','jeffreys':'Jeffreys','eb':'EB','compatible':'區塊相容'} | {f'city{m}':f'm={m}' for m in model.STRENGTHS}
HIGHLIGHT=['intersection_ratio','side_collision_ratio','multi_injury_ratio']
SHADE=('#245f83','#d5864e','#4a8d7c','#8c5779','#3a9197','#6473ad','#986128','#407f59','#9a4878','#70707b')


def plots(root,geo,rows,tables,priors):
    fx=Figures(root,geo)
    fx.out=Path(root)/model.OUT
    fx.out.mkdir(parents=True,exist_ok=True)
    ids=geo.index.to_numpy()
    features=list(priors['S0','Pooled'])
    keys=[x for x in model.METHODS if x!='raw']
    pool=rows[(rows.specification=='S0')&(rows.period=='Pooled')]
    n=int(pool.village_id.nunique())
    def finish(num,fig,note='',maps=False,legend=None):
        stem=next(k for k in PLOTS if k.startswith(f'{num:02}'))
        fx.finish(stem,fig,PLOTS[stem],note,maps,legend)

    fig,axs=plt.subplots(1,2,figsize=(14,5.8))
    raw=pool[pool.method=='raw']
    values=[raw.loc[raw.feature==f,'wilson_width'].dropna()*100 for f in features]
    axs[0].boxplot(values,orientation='horizontal',tick_labels=[LABEL[f] for f in features],showfliers=False)
    axs[0].set(xlabel='95% Wilson 區間寬度（百分點）',title=f'S0 合併期｜每項 n={n} 里'); axs[0].invert_yaxis()
    for f,c in zip(HIGHLIGHT,SHADE):
        x=raw[raw.feature==f]; axs[1].scatter(x.valid_denominator,x.wilson_width*100,s=12,alpha=.45,label=LABEL[f],color=c)
    axs[1].set(xscale='log',xlabel='有效分母（起，對數軸）',ylabel='Wilson 寬度（百分點）',title='各里估計精確度'); axs[1].legend(frameon=False)
    finish(1,fig,'箱體為四分位數；區間反映二項觀測假設。')

    low=raw[(raw.valid_denominator.between(1,4)) & raw.feature.isin(HIGHLIGHT)]
    low=low.assign(place=low.village_id.map(geo.village)).sort_values(['feature','place'])
    fig,ax=plt.subplots(figsize=(10,6))
    y=np.arange(len(low)); p=low.raw_proportion.to_numpy(); text=[f"{r.place}　{LABEL[r.feature]}　{r.numerator}/{r.valid_denominator}" for r in low.itertuples()]
    ax.errorbar(p,y,xerr=np.maximum(0,np.array([p-low.wilson_lo,low.wilson_hi-p])),fmt='o',color=SHADE[0],capsize=4)
    ax.set(yticks=y,yticklabels=text,xlim=(-.04,1.04),xlabel='觀測比例與 95% Wilson 區間',title=f'S0 合併期｜所示三特徵 {len(low)} 組'); ax.invert_yaxis()
    finish(2,fig,'極端觀測值的 plug-in 標準誤可為零，Wilson 區間仍有寬度。')

    fig,axs=plt.subplots(1,2,figsize=(14,5.3))
    for f,c in zip(HIGHLIGHT,SHADE):
        sub=pool[(pool.feature==f)&(pool.method.isin(['laplace','jeffreys']))].copy()
        mean=sub.groupby('method').raw_minus_estimate.apply(lambda d: d.abs().mean()*100).reindex(['laplace','jeffreys'])
        axs[0].plot(mean.index,mean,marker='o',label=LABEL[f],color=c)
        rows_f=pool[pool.feature==f]; order=['raw',*[f'city{m}' for m in model.STRENGTHS]]
        avg=rows_f.groupby('method').raw_minus_estimate.apply(lambda d: d.abs().mean()*100).reindex(order)
        axs[1].plot([0,*model.STRENGTHS],avg,marker='o',label=LABEL[f],color=c)
    for ax,title in zip(axs,['平滑中心 0.5','平滑中心為全市分母加權比例']):
        ax.set(title=title,ylabel='平均絕對調整（百分點）'); ax.legend(frameon=False)
    axs[1].set_xlabel('先驗強度 m'); finish(3,fig,f'S0 合併期｜各特徵有效 {n} 里｜無額外門檻。')

    fig,axs=plt.subplots(2,5,figsize=(17,7.5))
    for ax,f in zip(axs.flat,features):
        for key,style,c,lab in [(('S0','Pooled'),'-',SHADE[0],'合併期'),(('S0','2024'),'--',SHADE[1],'2024')]:
            fit=priors[key][f]['eb']
            if fit['alpha'] is None:
                continue
            a,b=fit['alpha'],fit['beta']
            x=np.linspace(max(.0001,beta.ppf(.001,a,b)),min(.9999,beta.ppf(.999,a,b)),200)
            ax.plot(x,beta.pdf(x,a,b),style,color=c,label=f"{lab}，κ={fit['kappa']:.1f}")
        ax.set(title=LABEL[f],xlabel='潛在比例',ylabel='先驗密度'); ax.legend(frameon=False,fontsize=7)
    finish(4,fig,'S0｜按期獨立 marginal likelihood，2025 使用固定的 2024 先驗。')

    fig,axs=plt.subplots(1,3,figsize=(15,5.3))
    for ax,f in zip(axs[:2],HIGHLIGHT[:2]):
        d=pool[(pool.feature==f)&(pool.method=='eb')]
        ax.scatter(d.raw_proportion,d.estimate,c=np.log10(d.valid_denominator),cmap='viridis',s=13,alpha=.66)
        pmax=float(max(d.raw_proportion.max(),d.estimate.max())); ax.plot([0,pmax],[0,pmax],color='#8294a5',ls='--')
        ax.set(xlabel='原比例',ylabel='EB 後驗均值',title=f'{LABEL[f]}｜n={d.estimate.notna().sum()}')
    d=pool[pool.feature=='side_collision_ratio']
    for m,c in zip(['city10','city20','city50','eb','compatible'],SHADE):
        g=d[d.method==m].sort_values('valid_denominator'); axs[2].plot(g.valid_denominator,g.prior_weight,label=METHOD[m],color=c)
    axs[2].set(xscale='log',xlabel='側撞有效分母（起，對數軸）',ylabel='先驗權重',title='分母越小，先驗權重越高'); axs[2].legend(frameon=False,fontsize=8)
    finish(5,fig,'S0 合併期｜各特徵先驗以同期間全市計數估計。散點顏色隨有效分母增加而變亮。')

    fig,axs=plt.subplots(1,3,figsize=(16,5.5))
    mlist=['raw','city10','city20','city50','eb','compatible']
    for ax,f in zip(axs[:2],['side_collision_ratio','multi_injury_ratio']):
        data=[pool.loc[(pool.feature==f)&(pool.method==m),'estimate'].dropna() for m in mlist]
        ax.boxplot(data,tick_labels=[METHOD[m] for m in mlist],showfliers=True,flierprops={'markersize':2})
        ax.set(title=LABEL[f],ylabel='比例'); ax.tick_params(axis='x',rotation=30)
    ranking=[r for r in tables['ranking'] if r['route']=='A' and r['spec']=='S0' and r['method'] in ('eb','compatible')]
    by=pd.DataFrame(ranking)
    for m,c in zip(['eb','compatible'],SHADE):
        g=by[by.method==m]; axs[2].plot([LABEL[f] for f in g.feature],[r['p95'] for r in g['shift']],marker='o',label=METHOD[m],color=c)
    axs[2].tick_params(axis='x',rotation=47); axs[2].set(ylabel='絕對名次變動 P95',title='行政里排序'); axs[2].legend(frameon=False)
    finish(6,fig,'S0 合併期｜名次採平均同名次；比例估計的例外狀態另存資料。')

    fig,axs=plt.subplots(1,3,figsize=(15,5.5))
    for ax,(period,m) in zip(axs,[('Pooled','eb'),('Pooled','compatible'),('2024','compatible')]):
        d=next(r for r in tables['dependence'] if r['spec']=='S0' and r['period']==period and r['group']=='A2' and r['method']==m)
        v=np.array(d['pearson']['estimated'])-np.array(d['pearson']['raw']); h=ax.imshow(v,vmin=-.25,vmax=.25,cmap='RdBu_r')
        ax.set(xticks=np.arange(9),yticks=np.arange(9),xticklabels=[LABEL[f] for f in d['features']],yticklabels=[LABEL[f] for f in d['features']],title=f'{period}｜{METHOD[m]}｜n={d["n"]}')
        ax.tick_params(axis='x',rotation=60); fig.colorbar(h,ax=ax,shrink=.65,label='相關係數差')
    finish(7,fig,'S0 A2｜各方法比較使用原比例及候選共同完整樣本。')

    fig,axs=plt.subplots(1,3,figsize=(17,5.8))
    val=tables['validation']; strata=tables['validation_strata']
    for ax,met,title in zip(axs[:2],['brier','log_loss_weighted'],['里等權 Brier','事故加權 Log loss']):
        for route,c in zip(('A','B'),SHADE):
            v=[np.mean([r['paired_raw_delta'][met]['mean'] for r in val if r['route']==route and r['method']==m and r['paired_raw_delta']]) for m in keys]
            ax.plot([METHOD[m] for m in keys],v,marker='o',color=c,label=route)
        ax.axhline(0,color='#8ea4b6',lw=.7); ax.tick_params(axis='x',rotation=42); ax.set(title=title,ylabel='與 Raw 的配對差'); ax.legend(frameon=False)
    for m,c in zip(['eb','compatible'],SHADE):
        v=[np.mean([r['paired_raw_delta']['brier']['mean'] for r in strata if r['route']=='B' and r['method']==m and r['group']==g and r['paired_raw_delta']]) for g in model.GROUPS]
        axs[2].plot(model.GROUPS,v,marker='o',label=METHOD[m],color=c)
    axs[2].axhline(0,color='#8ea4b6',lw=.7); axs[2].set(title='Route B 分母組',ylabel='里等權 Brier 配對差',xlabel='原有效分母（起）'); axs[2].legend(frameon=False)
    finish(8,fig,'S0｜A 合併期、B 2024，各 30 次訓練／驗證拆分。圖上跨特徵等權平均僅描述，明細保存各特徵與 N。')

    fig,axs=plt.subplots(1,3,figsize=(16,5.7))
    show=['raw','laplace','jeffreys','city20','city50','eb']
    for ax,(scenario,title) in zip(axs,[('concentrated','真值較集中'),('heterogeneous','真值較異質'),('mixture','含 6% 高比例偏離里')]):
        d=[next(r for r in tables['simulation'] if r['route']=='A' and r['scenario']==scenario and r['method']==m and r['group']=='all') for m in show]
        v=np.array([r['variance'] for r in d],float); b=np.array([r['bias_squared'] for r in d],float)
        ax.bar([METHOD[m] for m in show],v,label='變異',color=SHADE[0]); ax.bar([METHOD[m] for m in show],b,bottom=v,label='逐里偏差平方平均',color=SHADE[1]);
        ax.set(title=title,ylabel='MSE'); ax.tick_params(axis='x',rotation=33); ax.legend(frameon=False,fontsize=8)
    finish(9,fig,'模擬資料｜以 S0 合併期側撞分母分布與比例作設計參考，固定真值後重複 40 次二項觀測。')

    fig,axs=plt.subplots(1,2,figsize=(14,5.4))
    r=[d for d in tables['spatial'] if d['feature']=='side_collision_ratio' and d['threshold']==0]
    for route,c in zip(('A','B'),SHADE):
        data=[d for d in r if d['route']==route]
        for ax,y in [(axs[0],[d['weights']['Queen']['I'] for d in data]),(axs[1],[d['between_share'] for d in data])]:
            ax.plot([METHOD[d['method']] for d in data],y,marker='o',color=c,label=route); ax.legend(frameon=False)
    axs[0].set(ylabel="Global Moran's I",title='側撞｜Queen 接觸（有效 n=453）')
    axs[1].set(ylabel='行政區間占總平方和',title='側撞｜各里等權（有效 n=456）'); axs[1].yaxis.set_major_formatter(PercentFormatter(1))
    finish(10,fig,'S0｜A 合併期、B 2024。使用原圖的共同樣本，完整表另列各門檻和四種權重。')

    fig,axs=plt.subplots(1,3,figsize=(15,5.7))
    for ax,m in zip(axs,['raw','eb','compatible']):
        d=pool[(pool.feature=='side_collision_ratio')&(pool.method==m)].set_index('village_id').reindex(ids)
        fx.numeric(fig,ax,d.estimate.to_numpy(),METHOD[m],'比例',(0,.5),d.valid_denominator,key=m)
    finish(11,fig,'S0 合併期｜無額外門檻，0–0.5 共用色階。上界外的值以頂格顯示。',True,COLORS)

    fig,axs=plt.subplots(1,2,figsize=(14,5.2))
    for ax,period in zip(axs,['Pooled','2024']):
        r=sorted((r for r in tables['thresholds'] if r['spec']=='S0' and r['period']==period and r['group']=='A2' and r['rule']=='B_min_denominator'),key=lambda z:z['threshold'])
        t=[x['threshold'] for x in r]
        for k,lab,c in zip(['village_share','accident_share','area_share'],['里數','事故','固定里面積'],SHADE):
            ax.plot(t,[x[k]*100 for x in r],marker='o',label=lab,color=c)
        ax.plot(t,[x['wilson_width']['intersection_ratio']['median']*100 for x in r],marker='s',label='路口 Wilson 中位寬度',color=SHADE[3]);
        ax.set(title=f'S0 {period}｜A2',xlabel='候選最低有效分母（起）',ylabel='保留百分比／寬度百分點',xticks=t); ax.legend(frameon=False,fontsize=8)
    finish(12,fig,'從原有樣本剔除候選低分母里同時改變地理涵蓋和觀測期間組成。')

    fig,axs=plt.subplots(1,2,figsize=(14,5.5))
    frozen=tables['frozen_years']; f='side_collision_ratio'
    for m,c in zip(['raw','compatible'],SHADE):
        a=rows[(rows.specification=='S0')&(rows.period=='2024')&(rows.method==m)&(rows.feature==f)].set_index('village_id').reindex(ids)
        b=rows[(rows.specification=='S0')&(rows.period=='2025')&(rows.method==m)&(rows.feature==f)].set_index('village_id').reindex(ids)
        axs[0].scatter(a.estimate,b.estimate,s=12,alpha=.4,c=c,label=METHOD[m]);
    axs[0].set(xlabel='2024 比例',ylabel='2025 比例',title='側撞｜共同有效 n=455'); axs[0].legend(frameon=False)
    show=['raw','city10','eb','compatible']
    for f,c in zip(HIGHLIGHT,SHADE):
        a=[next(r['abs_delta']['mean'] for r in frozen if r['feature']==f and r['method']==m)*100 for m in show]
        axs[1].plot([METHOD[m] for m in show],a,marker='o',label=LABEL[f],color=c)
    axs[1].set(ylabel='跨年平均絕對差（百分點）',title='候選估計的時間外描述'); axs[1].legend(frameon=False)
    finish(13,fig,'S0 Route B｜先驗固定於 2024，公館里 2025 零分母保留缺失。')

    fig,axs=plt.subplots(1,2,figsize=(15,6),sharey=True)
    for route,ax in zip(('A','B'),axs):
        d=[r for r in tables['recommendations'] if r['route']==route]
        j=np.arange(len(d)); ax.barh(j-.15,[x['improved_features']['brier'] for x in d],height=.3,label='等權 Brier',color=SHADE[0]);
        ax.barh(j+.15,[x['improved_features']['brier_weighted'] for x in d],height=.3,label='事故加權 Brier',color=SHADE[1]);
        for i,r in enumerate(d):
            if r['logical_violations']:
                ax.text(10.35,i,f"違規 {r['logical_violations']}",va='center',fontsize=8,color='#9d4656')
        ax.set(yticks=j,yticklabels=[METHOD[r['method']] for r in d],xlim=(0,12.9),xticks=range(0,11,2),
               xlabel='比原比例有較低平均分數的特徵數',title=f'Route {route}')
        ax.legend(frameon=False,loc='lower right',fontsize=9)
    axs[0].invert_yaxis()
    finish(14,fig,'A 為合併期，B 只使用 2024。違規計數取完整候選估計；驗證證據與地理取捨分別使用。')
    tables['figures']=[{'file':f'{k}.png','title':v} for k,v in PLOTS.items()]
    tables['map_scales']=fx.scales
    return sorted(fx.paths)
