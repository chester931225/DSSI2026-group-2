"""Actual fixed-village figures; no iid intervals or hypothesis tests."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch
import taipei_population_road_network_comparison_support as a
from taipei_k_selection_cluster_validation_plots import config
COLORS=['#276c86','#c06427','#64905a']
def heat(ax,z,rows,cols,title,limit=1):
    im=ax.imshow(z,cmap='RdBu_r',vmin=-limit,vmax=limit,aspect='auto')
    ax.set(yticks=range(len(rows)),yticklabels=rows,xticks=range(len(cols)),xticklabels=cols,title=title)
    for i in range(len(rows)):
        for j in range(len(cols)):ax.text(j,i,f'{z[i,j]:+.3f}',ha='center',va='center',color='white' if abs(z[i,j])>limit*.6 else 'black',fontsize=10)
    return im
def build(root):
    config();frame=a.load(root);out=root/a.OUT;read=lambda n:a.read(root,n);manifest=[]
    S=pd.read_csv(out/'primary_model_descriptive_statistics.csv');P=pd.read_csv(out/'primary_model_pairwise_effect_sizes.csv');C=pd.read_csv(out/'comparison_model_pairwise_effect_sizes.csv');city=read('city_reference_statistics.json')
    geo=a.geography(root);geo=geo.join(frame.set_index('village_id')[a.V+['primary_label']],how='left');districts=geo.dissolve(by='district_id').boundary
    def done(fig,name,title,types):
        fig.suptitle(title,fontsize=17,y=.99);fig.text(.5,.012,'S0 Pooled／固定456里；等里描述，非因果或顯著性；未繪iid信賴區間',ha='center',fontsize=10)
        for text in fig.findobj(match=matplotlib.text.Text):text.set_text(text.get_text().replace('\u2212','-'))
        fig.tight_layout(rect=[0,.04,1,.94]);p=out/name;fig.savefig(p,dpi=150,bbox_inches='tight');plt.close(fig)
        manifest.append({'path':p.relative_to(root).as_posix(),'title':title,'required_types':types,'sha256':a.gate.sha(p),'bytes':p.stat().st_size})
    def box(ax,v,col='primary_label',k=3):
        vals=[frame.loc[frame[col].eq(j)&frame['eligible_'+v],v].to_numpy()*a.MULT[v] for j in range(k)]
        bp=ax.boxplot(vals,positions=range(k),patch_artist=True,tick_labels=[f'原群{j}\nN={len(x)}' for j,x in enumerate(vals)],showfliers=True,flierprops={'markersize':2,'alpha':.45})
        for p,c in zip(bp['boxes'],COLORS):p.set_facecolor(c);p.set_alpha(.55)
        ax.scatter(range(k),[x.mean() for x in vals],marker='D',color='black',s=25,label='等里平均');ax.axhline(city[v]['mean']*a.MULT[v],ls='--',color='#777',lw=1,label='全市等里平均')
        ax.set(title=a.ZH[v],ylabel=a.UNITS[a.V.index(v)],xlabel='固定事故分類原ID');ax.legend(fontsize=8)
    def ecdf(ax,v,col='primary_label',k=3):
        for j in range(k):
            x=np.sort(frame.loc[frame[col].eq(j)&frame['eligible_'+v],v].to_numpy()*a.MULT[v]);ax.step(np.r_[x[0],x],np.r_[0,np.arange(1,len(x)+1)/len(x)],where='post',c=COLORS[j],label=f'原群{j} N={len(x)}')
        ax.set(title=a.ZH[v],xlabel=a.UNITS[a.V.index(v)],ylabel='ECDF：有效行政里累積比例',ylim=(0,1.02));ax.legend(fontsize=8)
    fig,ax=plt.subplots(figsize=(14,5));ax.axis('off')
    steps=['學生核准\nOption C／Finding04／方法','固定KM標籤\nM03主／M04對照','S0 Pooled456\n只讀核心B五變數','15＋5差異\n平均／中位／SMD','分布與地理\nQueen無p值','Final Review\n5.3未授權']
    for i,s in enumerate(steps):ax.text(.085+i*.166,.58,s,ha='center',va='center',bbox={'boxstyle':'round,pad=.6','fc':'#e4eef1','ec':'#276c86'},transform=ax.transAxes,fontsize=10)
    ax.text(.5,.16,'GMM僅分類不確定性診斷；B2／補充B3／C、重擬模型與完整5.5均未執行',ha='center',transform=ax.transAxes)
    done(fig,'01-fixed-external-workflow.png','Unit5.2：已核准分類的外部描述比較',[1])
    q=read('external_data_quality.json');fig,ax=plt.subplots(1,2,figsize=(13,5));y=np.arange(5)
    ax[0].barh(y,[q[v]['eligible_n'] for v in a.V],color='#276c86');ax[0].set(yticks=y,yticklabels=[a.ZH[v] for v in a.V],xlabel='有效行政里數／456',xlim=(0,480),title='五變數資格：逐變數判斷')
    ax[1].barh(y,[q[v]['zero_n'] for v in a.V],color='#c06427');ax[1].set(yticks=y,yticklabels=[a.ZH[v] for v in a.V],xlabel='觀測零值行政里數',title='零值保留，與缺失分開')
    done(fig,'02-data-quality.png','五項核心B：完整資格與主要道路觀測零值',[2])
    fig,ax=plt.subplots(1,2,figsize=(13,5));box(ax[0],a.V[0]);ecdf(ax[1],a.V[0]);done(fig,'03-population-density.png','群2人口密度較高，群0／1接近且分布重疊',[3])
    fig,ax=plt.subplots(1,2,figsize=(13,5));box(ax[0],a.V[1]);box(ax[1],a.V[2]);done(fig,'04-age-structure.png','居民年齡結構：群0高齡較低、幼年較高',[4,5])
    fig,ax=plt.subplots(1,2,figsize=(13,5));box(ax[0],a.V[3]);box(ax[1],a.V[4]);done(fig,'05-road-network-distributions.png','道路密度差異較有限，群1主要道路比例較高',[6,7])
    fig,ax=plt.subplots(1,2,figsize=(12,5));s=S[S.variable.eq(a.V[4])].sort_values('cluster');ax[0].bar(range(3),s.zero_n/s.n,color=COLORS);ax[0].set(xticks=range(3),xticklabels=['原群0','原群1','原群2'],ylim=(0,1),ylabel='觀測零值占有效里比例',title='主要道路比例為0仍保留')
    for k,r in s.iterrows():ax[0].text(r.cluster,r.zero_n/r.n+.03,f'{int(r.zero_n)}/{int(r.n)}',ha='center')
    ecdf(ax[1],a.V[4]);done(fig,'06-major-road-zero-and-ECDF.png','主要道路比例：群0／2中位皆0，平均差不等於典型里分離',[7,8])
    fig,axes=plt.subplots(2,3,figsize=(15,9))
    for ax,v in zip(axes.flat,a.V):ecdf(ax,v)
    axes.flat[-1].axis('off');done(fig,'07-five-variable-ECDF.png','五項外部特徵完整分布：保留全部有效里與觀測零值',[8])
    z=np.array([[P[(P.variable==v)&P.comparison.eq(pair)].signed_smd.iloc[0] for pair in ['0-1','0-2','1-2']] for v in a.V]);fig,ax=plt.subplots(figsize=(10,6));im=heat(ax,z,[a.ZH[v] for v in a.V],['原群0 − 1','原群0 − 2','原群1 − 2'],'固定方向：signed SMD',limit=1);fig.colorbar(im,ax=ax,label='平均差／兩群樣本pooled SD');done(fig,'08-signed-SMD.png','15組成對效果量：正負方向全部保留',[9])
    fig,ax=plt.subplots(figsize=(11,6));y=np.arange(5)
    for j,p in enumerate(['0-1','0-2','1-2']):ax.barh(y+(j-1)*.23,abs(z[:,j]),height=.22,label=p,color=COLORS[j])
    ax.set(yticks=y,yticklabels=[a.ZH[v] for v in a.V],xlabel='|SMD|：相對群內變異的差異，非顯著性門檻');ax.legend(title='原群比較');done(fig,'09-absolute-SMD.png','主要道路、年齡與人口集中有部分差異；道路密度較弱',[10])
    zmean=np.array([[(S[(S.variable==v)&S.cluster.eq(k)]['mean'].iloc[0]-city[v]['mean'])/city[v]['sd'] for k in range(3)] for v in a.V]);fig,ax=plt.subplots(figsize=(10,6));im=heat(ax,zmean,[a.ZH[v] for v in a.V],['原群0','原群1','原群2'],'各群平均 − 全市平均／全市SD',limit=.65);fig.colorbar(im,ax=ax,label='全市SD單位（展示換算，未fit Scaler）');done(fig,'10-city-relative-profiles.png','五項外部輪廓：同色階使用全市SD單位',[11,16])
    fig,axes=plt.subplots(2,3,figsize=(15,9))
    for ax,v in zip(axes.flat,a.V):ecdf(ax,v,'comparison_label',2)
    c=C.set_index('variable').loc[a.V];axes.flat[-1].barh(range(5),c.signed_smd,color='#276c86');axes.flat[-1].set(yticks=range(5),yticklabels=[a.ZH[v] for v in a.V],xlabel='高群1 − 低群0 SMD',title='M04原ID方向');axes.flat[-1].axvline(0,color='black',lw=.7)
    done(fig,'11-M04-external-comparison.png','路口導向對照：高路口群人口／道路較密，主要道路比例反而較低',[12])
    d=read('district_composition_diagnostics.json');did=sorted(d['counts']);counts=np.array([[d['counts'][i][str(k)] for k in range(3)] for i in did]);fig,ax=plt.subplots(1,2,figsize=(14,7))
    for k in range(3):ax[0].barh(range(12),counts[:,k]/counts.sum(axis=1),left=counts[:,:k].sum(axis=1)/counts.sum(axis=1),color=COLORS[k],label=f'原群{k}')
    ax[0].set(yticks=range(12),yticklabels=[d['district_names'][i] for i in did],xlabel='各行政區內群組比例',title='行政區內組成');ax[0].legend()
    im=ax[1].imshow(counts/counts.sum(axis=0),aspect='auto',cmap='Blues');ax[1].set(yticks=range(12),yticklabels=[d['district_names'][i] for i in did],xticks=range(3),xticklabels=['原群0','原群1','原群2'],title='各群的行政區組成比例');fig.colorbar(im,ax=ax[1],label='行政區里數／該群里數')
    done(fig,'12-district-composition.png','群組地理組成不同：本圖未控制混雜或取代5.5',[13])
    def mapvar(ax,v):
        geo.assign(display=geo[v]*a.MULT[v]).plot(ax=ax,column='display',cmap='YlGnBu',legend=True,legend_kwds={'shrink':.52,'label':a.UNITS[a.V.index(v)]},edgecolor='white',linewidth=.15,missing_kwds={'color':'#aaa','hatch':'///','label':'缺失'})
        districts.plot(ax=ax,color='#33444a',linewidth=.6);ax.set_title(a.ZH[v]);ax.set_axis_off();ax.set_aspect('equal')
    fig,axes=plt.subplots(2,2,figsize=(13,13));geo.plot(ax=axes[0,0],column='primary_label',cmap=ListedColormap(COLORS),norm=BoundaryNorm(np.arange(4)-.5,3),edgecolor='white',linewidth=.1);districts.plot(ax=axes[0,0],color='#33444a',linewidth=.6);axes[0,0].set_title('M03 K3原群標籤');axes[0,0].set_axis_off();axes[0,0].legend(handles=[Patch(color=COLORS[k],label=f'原群{k}') for k in range(3)],loc='lower right')
    for ax,v in zip([axes[0,1],axes[1,0],axes[1,1]],a.V[:3]):mapvar(ax,v)
    done(fig,'13-population-maps.png','固定地理與人口：2024–2025完整24個月戶籍資料，非交通暴露',[14])
    fig,ax=plt.subplots(1,2,figsize=(13,8))
    for axis,v in zip(ax,a.V[3:]):mapvar(axis,v)
    done(fig,'14-road-network-maps.png','道路快照2025-01-01：原始線性色階，零值與缺失不同',[15])
    cases=read('representative_village_external_profiles.json')['roles'];unique=list(dict.fromkeys(c['village_id'] for c in cases));lookup=frame.set_index('village_id').loc[unique]
    zz=np.array([[(r[v]-city[v]['mean'])/city[v]['sd'] for v in a.V] for _,r in lookup.iterrows()]);lim=max(1,float(np.max(abs(zz))));fig,ax=plt.subplots(figsize=(12,7));im=heat(ax,zz,[f'{r.village_name}（原群{r.primary_label}）' for _,r in lookup.iterrows()],[a.ZH[v] for v in a.V],'原固定7里案例（全部9角色於資料表保留）',limit=lim);fig.colorbar(im,ax=ax,label='相對全市平均／全市SD；非重新挑例');done(fig,'15-fixed-village-cases.png','既定代表／邊界里可不符合群平均，完整保留',[17])
    fig,ax=plt.subplots(figsize=(14,7));ax.axis('off');entries=[('H5-1','群0道路密度低於其他兩群；差異相對有限\n號誌／行穿設施未分析'),('H5-2','群1主要道路比例平均較高；仍38/132里為零\n路寬未分析，無車速／交通量機制'),('H5-3','群2人口密度平均與中位最高；仍有重疊\n戶籍不是行人流量；行穿設施未分析'),('H5-6','群0高齡較低、幼年較高；群1／2高齡接近\n居民年齡不是事故當事人年齡')]
    for i,(h,t) in enumerate(entries):ax.text(.05,.85-i*.21,h,fontsize=15,fontweight='bold',transform=ax.transAxes);ax.text(.17,.85-i*.21,t,fontsize=13,va='center',transform=ax.transAxes)
    done(fig,'16-hypothesis-evidence.png','非方向性假說的描述證據與反證：不拒絕或接受H0',[18])
    a.save(root,'figure_manifest.json',{'figures':manifest,'required_types_covered':sorted({k for q in manifest for k in q['required_types']}),'figure_count':len(manifest),'no_CI_reason':'Explicit authorized fixed finite-population descriptive comparison; no justified iid inferential target.','map_missing_vs_zero':'Missing gray hatch; zero retained at lowest continuous scale; all five variables currently eligible456.'})
    return manifest
if __name__=='__main__':print({'figure_count':len(build(Path(__file__).resolve().parents[1]))})
