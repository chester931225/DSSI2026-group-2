"""Publication assets from the Unit 3.6 candidate diagnostics."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import PercentFormatter
import numpy as np
from scipy.spatial.distance import pdist

import taipei_preprocessing_candidate_support as prep
from taipei_spatial_heterogeneity_plots import LABEL

COLORS=['#23577f','#25877f','#a16036','#995577','#5e719f','#913f4a','#7b8d39','#5f626e']
PLOTS={
    '01-workflow':'候選前處理流程與年度隔離',
    '02-scale':'原比例、平滑及兩種標準化',
    '03-contributions':'特徵變異及區塊距離貢獻',
    '04-distances':'原尺度與正規化距離分布',
    '05-controls':'受控距離對照及近鄰變動',
    '06-extremes':'低分母行政里的特徵空間位置',
    '07-thresholds':'門檻、覆蓋及擬合選擇',
    '08-specification':'空間配對規格的候選敏感度',
    '09-pca':'PCA 解釋變異、距離及重建',
    '10-frozen-2025':'Route B 固定 2024 轉換',
    '11-method-summary':'兩路線的候選評估摘要',
}
CORE=[f'M{k:02}' for k in range(1,11)]


def render(root,diagnostics,matrices,parameters):
    path=Path(root)/prep.OUT
    font=Path('C:/Windows/Fonts/msjh.ttc')
    if font.is_file():
        font_manager.fontManager.addfont(font)
        plt.rcParams['font.family']=[font_manager.FontProperties(fname=font).get_name(),'DejaVu Sans']
    plt.rcParams.update({'axes.unicode_minus':False,'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    metrics=diagnostics['matrices']; keys=diagnostics['main_keys']; comparisons=diagnostics['comparisons']; paths=[]
    def row(route,m): return metrics[keys[route][m]]
    def finish(index,fig,note,legend=None):
        name=list(PLOTS)[index-1]
        fig.suptitle(PLOTS[name],fontsize=17,y=.98)
        fig.text(.017,.013,note,fontsize=9,color='#314a61')
        if legend:
            handles,labels=legend
            fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.5,.045),ncol=len(labels),frameon=False,fontsize=9)
        fig.tight_layout(rect=(.014,.12 if legend else .05,.99,.935))
        p=path/f'{name}.png'; fig.savefig(p,dpi=125,bbox_inches='tight',pad_inches=.16); plt.close(fig); paths.append(p)

    fig,ax=plt.subplots(figsize=(15,5.5)); ax.set(xlim=(0,10),ylim=(0,5)); ax.axis('off')
    texts=['路線與規格','原分母資格','候選比例','固定特徵順序','邏輯與缺失','擬合 Scaler','固定尺度轉換','乘權重平方根','選擇性 PCA','候選矩陣']
    for i,label in enumerate(texts):
        y=3.25 if i<5 else 1.73; x=(i if i<5 else 9-i)*2+.12
        ax.add_patch(FancyBboxPatch((x,y),1.65,.75,boxstyle='round,pad=.11',facecolor='#e5f0f3',edgecolor=COLORS[0]))
        ax.text(x+.825,y+.375,label,ha='center',va='center',fontsize=10)
        if i not in (4,9):
            direction=1 if i<4 else -1; end=x+2 if direction==1 else x-.25; start=x+1.77 if direction==1 else x-.08
            ax.annotate('',(end,y+.37),(start,y+.37),arrowprops={'arrowstyle':'->','color':COLORS[0]})
        if i==4:
            ax.annotate('',(x+.82,2.54),(x+.82,3.16),arrowprops={'arrowstyle':'->','color':COLORS[0]})
    ax.text(.22,.58,'A：S0 合併期擬合，S1–S3 敏感度　　B：S0 2024 擬合、先保存固定契約，再套到 S0 2025',fontsize=12,color='#253c56')
    finish(1,fig,'方法架構示意。正式矩陣的各欄均以 Dataset A 事故組成為基礎。')

    fig,axs=plt.subplots(1,3,figsize=(16,5.9))
    f='side_collision_ratio'
    for ax,names,title in zip(axs,[['M01','M10'],['M02','M03'],['M03','M05']],['原比例與相容平滑｜原尺度','原比例與相容平滑｜Standard','相容平滑｜Standard 與 Robust']):
        xs=[matrices[keys['A'][m]][f] for m in names]
        ax.boxplot(xs,tick_labels=names,flierprops={'markersize':3,'alpha':.52}); ax.set(title=title,ylabel='側撞比例或轉換座標',xlabel='候選 ID')
        for x,g in enumerate(xs,start=1): ax.scatter(np.full(len(g),x)+np.linspace(-.065,.065,len(g)),g,s=3,alpha=.2,color=COLORS[x-1])
    finish(2,fig,'Route A S0 合併期 T0，每候選 n=456。Robust 以中位數與 IQR 估計中心和尺度。')

    fig,axs=plt.subplots(1,2,figsize=(15.5,6.2))
    fs=row('A','M07')['features']; x=np.arange(len(fs));
    for shift,m,c in zip([-.21,0,.21],['M03','M07','M08'],COLORS):
        d={r['feature']:r['squared_contribution'] for r in row('A',m)['feature_summary']}
        axs[0].bar(x+shift,[d.get(f,0) for f in fs],width=.20,label=m,color=c)
    axs[0].set(xticks=x,xticklabels=[LABEL[f] for f in fs],title='各特徵平均平方距離',ylabel='不重複配對平均貢獻'); axs[0].tick_params(axis='x',rotation=44); axs[0].legend(frameon=False)
    show=['M01','M02','M03','M04','M05','M07','M08','M10']; bottom=np.zeros(len(show))
    for i,(block,label) in enumerate([('Temporal','時段'),('Location','路口'),('Collision','碰撞'),('Injury','受傷')]):
        vals=np.array([row('A',m)['block_contribution'].get(block,{}).get('share',0) for m in show]); axs[1].bar(show,vals,bottom=bottom,label=label,color=COLORS[i]); bottom+=vals
    axs[1].set(title='研究區塊實際距離占比',ylabel='平均平方距離占比'); axs[1].yaxis.set_major_formatter(PercentFormatter(1))
    finish(3,fig,'Route A S0 合併期 T0，n=456。等變異不等同於等區塊權重。',axs[1].get_legend_handles_labels())

    fig,axs=plt.subplots(1,2,figsize=(15,5.6))
    for m,c in zip(['M01','M02','M03','M04','M05','M06','M09','M10'],COLORS):
        d=pdist(matrices[keys['A'][m]]); quant=np.linspace(.005,.995,100)
        for ax,q in zip(axs,[d,d/np.sqrt(np.mean(d*d))]): ax.plot(np.quantile(q,quant),quant,label=m,color=c)
    for ax,title in zip(axs,['原候選歐氏距離','各候選距離除以同批配對 RMS']):
        ax.set(title=title,xlabel='歐氏距離',ylabel='累積比例'); ax.legend(frameon=False,ncol=2,fontsize=8)
    finish(4,fig,'Route A S0 合併期 T0；每候選 n=456，103,740 組不含自身的不重複配對。')

    fig,axs=plt.subplots(1,2,figsize=(15,6.2)); a=[r for r in comparisons if r['kind']=='controlled' and r['route']=='A']; b=[r for r in comparisons if r['kind']=='controlled' and r['route']=='B'];
    names=[x['before'].split(':')[3]+' → '+x['after'].split(':')[3] for x in a]
    for ax,group,heading in zip(axs,[a,b],['Route A S0 合併期','Route B S0 2024']):
        y=np.arange(len(a)); ax.barh(y-.23,[r['spearman'] for r in group],height=.22,color=COLORS[0],label='距離 Spearman')
        for offset,k,c in [(0,'5',COLORS[1]),(.23,'10',COLORS[2])]:
            ax.barh(y+offset,[r['nn'][k]['overlap']['mean'] for r in group],height=.22,color=c,label=f'{k} 近鄰重疊')
        ax.set(yticks=y,yticklabels=names,xlim=(0,1.08),xlabel='係數或重疊率',title=heading); ax.invert_yaxis()
    finish(5,fig,'每項使用雙方共同有效里。近鄰只用事故特徵歐氏距離，距離相同依字串里碼排序。',axs[0].get_legend_handles_labels())

    fig,axs=plt.subplots(1,2,figsize=(15,5.6))
    for ax,route in zip(axs,['A','B']):
        for vid,c in zip(prep.SPECIAL,COLORS):
            names=['M01','M02','M03','M04','M05','M06']; vals=[]; label=vid
            for m in names:
                x=next((r for r in diagnostics['extreme_villages'][keys[route][m]] if r['village_id']==vid),{})
                label=x.get('village',label); v=x.get('center_distance',np.nan)
                vals.append(v/row(route,m)['rms'])
            ax.plot(names,vals,marker='o',color=c,label=label)
        ax.set(title=f'Route {route} S0 '+('合併期' if route=='A' else '2024'),ylabel='中心距離除以配對 RMS',xlabel='候選 ID'); ax.legend(frameon=False)
    finish(6,fig,'相同里碼的測得相對位置隨比例估計、尺度及權重變化。完整表保留分母、Wilson 寬度及近鄰。')

    fig,axs=plt.subplots(1,2,figsize=(15,5.6))
    for route,c in zip(('A','B'),COLORS):
        period='Pooled' if route=='A' else '2024'
        q=[r for r in diagnostics['thresholds'] if r['period']==period and r['specification']=='S0' and r['feature_set']=='A1']
        x=[r['threshold'] for r in q]
        axs[0].plot(x,[r['area_share'] for r in q],marker='o',label=f'{route} 面積',color=c)
        axs[0].plot(x,[r['accident_share'] for r in q],marker='s',ls='--',label=f'{route} 事故',color=c)
        pairs=[r for r in comparisons if r['route']==route and r['kind']=='threshold_refit' and ':M03-' in r['after']]
        axs[1].plot([r['threshold'] for r in pairs],[r['nn']['5']['overlap']['mean'] for r in pairs],marker='o',label=f'{route} 5 近鄰',color=c)
        axs[1].plot([r['threshold'] for r in pairs],[r['spearman'] for r in pairs],marker='s',ls='--',label=f'{route} 距離 Spearman',color=c)
    axs[0].set(title='A1 原有效分母資格',ylabel='保留率',xlabel='候選門檻（起）'); axs[0].yaxis.set_major_formatter(PercentFormatter(1))
    axs[1].set(title='M03 固定 T0 尺度與門檻重新擬合',ylabel='共同樣本係數',xlabel='候選門檻（起）',xticks=[5,10])
    for ax in axs: ax.legend(frameon=False)
    finish(7,fig,'A 合併期，B 2024。T20–T50 僅作地理涵蓋診斷。')

    fig,axs=plt.subplots(1,2,figsize=(14.5,5.6))
    for kind,c,label in [('spec_fixed',COLORS[0],'固定 S0 先驗與尺度'),('spec_refit',COLORS[1],'替代規格先驗與該尺度')]:
        sub=[r for r in comparisons if r['kind']==kind and ':M03:' in r['before']]
        axs[0].plot([r['specification'] for r in sub],[r['spearman'] for r in sub],marker='o',label=label,color=c)
        axs[1].plot([r['specification'] for r in sub],[r['nn']['5']['overlap']['mean'] for r in sub],marker='o',label=label,color=c)
    axs[0].set(title='配對距離排序',ylabel='距離 Spearman',xlabel='替代事故配對規格')
    axs[1].set(title='特徵相近行政里',ylabel='平均 5 近鄰重疊',xlabel='替代事故配對規格')
    for ax in axs: ax.legend(frameon=False)
    finish(8,fig,'Route A 合併期 S0 基準，M03 共同有效里。S2、S3 為補充配對規格。')

    fig,axs=plt.subplots(2,2,figsize=(14.5,9))
    for i,route in enumerate(('A','B')):
        d=diagnostics['pca'][route]; x=np.arange(1,len(d['explained_ratio'])+1)
        axs[0,i].bar(x,d['explained_ratio'],color=COLORS[i],label='單一成分'); axs[0,i].plot(x,d['cumulative'],'o-',color=COLORS[2],label='累積');
        axs[0,i].axhline(.8,color='#8c9ca8',ls='--',lw=.7); axs[0,i].axhline(.9,color='#8c9ca8',ls=':',lw=.7)
        axs[0,i].set(xticks=x,ylabel='解釋變異比例',xlabel='成分',title=f'Route {route}｜{d["fit_period"]}｜n={len(d["fit_ids"])}'); axs[0,i].legend(frameon=False)
        records=d['diagnostics']; k=[r['components'] for r in records]
        axs[1,i].plot(k,[r['spearman'] for r in records],marker='o',label='距離 Spearman',color=COLORS[0]); axs[1,i].plot(k,[r['nn']['5']['overlap']['mean'] for r in records],marker='s',label='平均 5 近鄰重疊',color=COLORS[1]); axs[1,i].legend(frameon=False,loc='lower right');
        right=axs[1,i].twinx(); right.plot(k,[r['reconstruction_rmse'] for r in records],marker='x',color=COLORS[2]); right.set_ylabel('重建 RMSE',color=COLORS[2]); axs[1,i].set(xticks=k,xlabel='保留成分數',ylabel='保留係數與重疊')
    finish(9,fig,'M03 StandardScaler；完整 SVD，whiten=False。PCA 只作候選診斷。')

    fig,axs=plt.subplots(1,2,figsize=(14.5,5.4))
    rec=next(r for r in diagnostics['temporal'] if r['candidate_id']=='M03'); d=[r for r in diagnostics['temporal'] if r['candidate_id'].startswith('M03')]
    x=np.arange(len(d)); axs[0].bar(x-.18,[r['n2024'] for r in d],width=.175,label='2024',color=COLORS[0]); axs[0].bar(x,[r['n2025'] for r in d],width=.175,label='2025',color=COLORS[1]); axs[0].bar(x+.18,[r['common'] for r in d],width=.175,label='共同里',color=COLORS[2]); axs[0].set(xticks=x,xticklabels=[r['candidate_id'] for r in d],ylim=(min(r['common'] for r in d)-6,460),ylabel='里數（局部刻度）',title='候選資格及共同里'); axs[0].tick_params(axis='x',rotation=32); axs[0].legend(frameon=False)
    b=matrices[rec['train_key']].loc[rec['common_ids']]; c=matrices[rec['test_key']].loc[rec['common_ids']]
    for f,col in zip(['intersection_ratio','side_collision_ratio'],COLORS): axs[1].scatter(b[f],c[f],s=10,alpha=.38,label=LABEL[f],color=col)
    axs[1].set(title=f'M03 共同有效 {rec["common"]} 里',xlabel='2024 事故比例轉換座標',ylabel='2025 固定參數轉換座標'); axs[1].legend(frameon=False)
    finish(10,fig,'S0，2025 僅使用固定 2024 prior、Scaler、特徵順序與權重。2025 公館里保留零分母狀態。')

    fig,axs=plt.subplots(1,2,figsize=(15,6.5))
    for ax,route in zip(axs,('A','B')):
        core=diagnostics['recommendations'][route][:10]; y=np.arange(len(core));
        ax.barh(y-.125,[r['distance_spearman_to_M03'] for r in core],height=.23,label='距離 Spearman',color=COLORS[0]);
        ax.barh(y+.125,[r['nn5_overlap_to_M03'] for r in core],height=.23,label='5 近鄰重疊',color=COLORS[1]);
        ax.set(xlim=(0,1.06),yticks=y,yticklabels=CORE,xlabel='與 M03 的共同樣本描述',title=f'Route {route}｜S0'); ax.invert_yaxis()
    finish(11,fig,'以各自合併期或 2024 方法資料比較，距離與近鄰證據不合併成單一方法分數。',axs[0].get_legend_handles_labels())
    diagnostics['figures']=[{'file':f'{k}.png','title':v} for k,v in PLOTS.items()]
    return paths
