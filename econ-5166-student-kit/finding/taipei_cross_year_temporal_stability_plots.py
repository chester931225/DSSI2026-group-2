"""Plot actual Unit4.6 paired temporal evidence and fixed village maps."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch,PathPatch
from matplotlib.path import Path as Curve
from taipei_k_selection_cluster_validation_plots import config,begin,finish
import taipei_cross_year_temporal_stability_support as st
s,OUT=st.s,st.OUT
COLORS=['#267e99','#cf7c32','#7862a6']
CAPTION='Route B：2024 S0固定模型；原群標籤跨年不變。共同有效455里，未使用Hungarian重新對齊。'

def heat(ax,values,rows,columns,title,fmt='.1f',vmin=None,vmax=None,cmap='YlGnBu'):
    arr=np.array(values,float);im=ax.imshow(arr,aspect='auto',vmin=vmin,vmax=vmax,cmap=cmap)
    ax.set_yticks(range(len(rows)),rows);ax.set_xticks(range(len(columns)),columns,rotation=25,ha='right');ax.grid(False);ax.set_title(title)
    for i in range(len(rows)):
        for j in range(len(columns)):
            rgb=im.cmap(im.norm(arr[i,j]))[:3];lum=sum(a*b for a,b in zip(rgb,[.21,.72,.07]))
            ax.text(j,i,format(arr[i,j],fmt),ha='center',va='center',fontsize=8,color='white' if lum<.45 else '#152d39')
    return im

def draw(root):
    root=Path(root);out=root/OUT;config();R=lambda f:s.read(out/f);files=[];models=st.gate.MODELS
    metrics=R('temporal_membership_metrics.json');profiles=R('annual_cluster_profiles.json');fixed=R('fixed_cohort_profiles.json')
    diag=R('temporal_distance_diagnostics.json');thresholds=R('temporal_threshold_sensitivity.json');spatial=R('temporal_spatial_sensitivity.json')
    low=R('temporal_low_denominator_diagnostics.json');changes=pd.read_csv(out/'village_temporal_feature_changes.csv.gz',dtype={'village_id':str})
    assign=pd.read_csv(out/'temporal_cluster_assignments.csv.gz',dtype={'village_id':str})
    eligible=pd.read_csv(out/'annual_sample_eligibility.csv',dtype={'village_id':str})
    fig,axs=begin(1,2,(15,5),'固定模型流程與年度樣本資格',CAPTION)
    axs[0].axis('off');axs[0].text(.02,.88,'2024-only 候選決策與診斷門檻封存\n↓\n既有2024先驗 → 固定Scaler → 固定權重\n↓\n核對2024原標籤與2025 frozen_2024矩陣\n↓\n固定群中心最近指派；零分母保留NA\n↓\n共同樣本的轉移、輪廓與可靠性',va='top',fontsize=12)
    for year,color in zip([2024,2025],COLORS):
        f=eligible[eligible.year.eq(year)&eligible.specification.eq('S0')];n=f.minimum_valid_denominator
        axs[1].hist(np.log10(n[n>0]),bins=25,alpha=.5,color=color,label=f'{year} 有效{int(f.eligible.sum())}里')
    axs[1].set_xlabel('log10（八特徵最低有效分母）');axs[1].set_ylabel('行政里數');axs[1].set_title('2025公館里零分母保留NA，不補零比例');axs[1].legend()
    files.append(finish(fig,out,'01-freeze-and-eligibility.png'))
    fig,axs=begin(1,2,(15,5),'年度成員一致性與群組保留率',CAPTION)
    xx=np.arange(3)
    for offset,key,name,color in [(-.24,'ari','ARI',COLORS[0]),(0,'nmi','NMI',COLORS[1]),(.24,'exact_label_agreement','直接標籤一致率',COLORS[2])]:
        axs[0].bar(xx+offset,[metrics[m][key] for m in models],width=.24,label=name,color=color)
    axs[0].set_xticks(xx,models);axs[0].set_ylim(0,1);axs[0].set_ylabel('一致性統計量');axs[0].legend(fontsize=8)
    for i,mid in enumerate(models):
        groups=metrics[mid]['groups']
        for g in groups:axs[1].bar(i+(g['cluster']-(len(groups)-1)/2)*.2,g['retention'],width=.18,color=COLORS[g['cluster']],label='原群'+str(g['cluster']) if i==1 else None)
    axs[1].set_xticks(xx,models);axs[1].set_ylim(0,1);axs[1].set_ylabel('原群成員保留率');axs[1].legend(fontsize=8)
    files.append(finish(fig,out,'02-membership-and-retention.png'))
    fig,axs=begin(2,3,(15,9),'原始標籤的年度轉移矩陣',CAPTION+' 列為2024、欄為2025。')
    for i,mid in enumerate(models):
        k=len(metrics[mid]['groups']);names=[f'群{j}' for j in range(k)]
        heat(axs[i],metrics[mid]['counts'],names,names,mid+'：行政里數','.0f')
        heat(axs[i+3],100*np.array(metrics[mid]['row_normalized']),names,names,'原群保留／流出百分比','.1f',0,100)
        axs[i].set_ylabel('2024');axs[i+3].set_ylabel('2024');axs[i+3].set_xlabel('2025')
    files.append(finish(fig,out,'03-transition-matrices.png'))
    fig,axs=begin(1,3,(16,7),'固定標籤群組成員流向',CAPTION+' 流向代表觀測組成分類變動，不是居民搬遷。')
    for ax,mid in zip(axs,models):
        tab=np.array(metrics[mid]['counts']);k=len(tab);left=tab.sum(1);right=tab.sum(0);total=tab.sum();gap=.06
        starts0=np.r_[0,np.cumsum(left/total+gap)[:-1]];starts1=np.r_[0,np.cumsum(right/total+gap)[:-1]]
        pos0=starts0.copy();pos1=starts1.copy()
        for g in range(k):
            ax.bar(.1,left[g]/total,bottom=starts0[g],width=.06,color=COLORS[g]);ax.bar(.9,right[g]/total,bottom=starts1[g],width=.06,color=COLORS[g])
            ax.text(.02,starts0[g]+left[g]/total/2,f'{g}: {left[g]}',ha='right',va='center',fontsize=9)
            ax.text(.98,starts1[g]+right[g]/total/2,f'{g}: {right[g]}',ha='left',va='center',fontsize=9)
        for g in range(k):
            for h in range(k):
                height=tab[g,h]/total;y0,y1=pos0[g],pos1[h]
                points=[(.13,y0),(.45,y0),(.55,y1),(.87,y1),(.87,y1+height),(.55,y1+height),(.45,y0+height),(.13,y0+height),(.13,y0)]
                codes=[Curve.MOVETO,Curve.CURVE4,Curve.CURVE4,Curve.CURVE4,Curve.LINETO,Curve.CURVE4,Curve.CURVE4,Curve.CURVE4,Curve.CLOSEPOLY]
                ax.add_patch(PathPatch(Curve(points,codes),facecolor=COLORS[g],edgecolor='none',alpha=.48 if g==h else .25))
                pos0[g]+=height;pos1[h]+=height
        ax.set_xlim(-.14,1.15);ax.set_ylim(-.05,1+gap*k+.05);ax.axis('off');ax.set_title(mid+'\n2024 → 2025')
    files.append(finish(fig,out,'04-membership-flows.png'))
    fig,axs=begin(1,3,(18,8),'動態群組：年度原始事故比例',CAPTION+' 每年依當年實際指派成員計算，單位%。')
    for ax,mid in zip(axs,models):
        rows=[];names=[]
        for year in [2024,2025]:
            for g in profiles[mid][str(year)+'_common']['groups']:rows.append(100*np.array(g['raw_mean']));names.append(f'{year} 群{g["label"]} N={g["n"]}')
        heat(ax,rows,names,st.LABELS_ZH,mid,'.1f',0,75)
    files.append(finish(fig,out,'05-dynamic-annual-profiles.png'))
    fig,axs=begin(1,3,(18,5),'固定2024成員：同一批里年度事故組成差',CAPTION+' 2025減2024，單位pp；不與動態成員重組混淆。')
    for ax,mid in zip(axs,models):
        rows=[100*(np.array(right['raw_mean'])-left['raw_mean']) for left,right in zip(fixed[mid]['2024']['groups'],fixed[mid]['2025']['groups'])]
        heat(ax,rows,[f'2024原群{g["label"]}' for g in fixed[mid]['2024']['groups']],st.LABELS_ZH,mid,'+.2f',-10,10,'RdBu_r')
    files.append(finish(fig,out,'06-fixed-cohort-changes.png'))
    fig,axs=begin(1,3,(18,5),'逐里原始比例變動：維持與轉移',CAPTION+' 2025減2024，箱體IQR、鬚1.5 IQR，不作獨立樣本顯著性檢定。')
    for ax,mid in zip(axs,models):
        frame=changes[changes.model_id.eq(mid)&changes.common_eligible];xx=np.arange(8)
        for same,offset,color in [(True,-.17,COLORS[0]),(False,.17,COLORS[1])]:
            data=[100*frame.loc[frame.same_cluster.eq(same),'delta_raw_'+f].dropna().to_numpy() for f in st.FEATURES]
            boxes=ax.boxplot(data,positions=xx+offset,widths=.27,patch_artist=True,showfliers=False)
            for b in boxes['boxes']:b.set_facecolor(color);b.set_alpha(.6)
        ax.set_xticks(xx,st.LABELS_ZH,rotation=45,ha='right');ax.set_ylabel('比例變動（pp）');ax.set_title(mid);ax.axhline(0,color='#333',lw=.8)
        ax.legend(handles=[Patch(color=COLORS[0],label='維持'),Patch(color=COLORS[1],label='轉移')],fontsize=8)
    files.append(finish(fig,out,'07-individual-feature-change.png'))
    fig,axs=begin(2,3,(16,8),'固定群中心距離與指派margin',CAPTION+' 診斷門檻來自2024，不由2025事後調整。')
    for i,mid in enumerate(models):
        f=assign[assign.model_id.eq(mid)]
        for year,color in zip([2024,2025],COLORS):
            axs[i].hist(f['distance_'+str(year)].dropna(),bins=30,alpha=.45,color=color,label=str(year))
            axs[i+3].hist(f['absolute_margin_'+str(year)].dropna(),bins=30,alpha=.45,color=color,label=str(year))
        axs[i].set_title(mid);axs[i].set_xlabel('距2024最近群中心（Euclidean）');axs[i].set_ylabel('里數');axs[i].legend()
        axs[i+3].set_xlabel('次近距離減最近距離');axs[i+3].set_ylabel('里數');axs[i+3].legend()
    files.append(finish(fig,out,'08-frozen-distance-margin.png'))
    fig,axs=begin(1,3,(16,5),'兩年較小有效分母與年度一致率',CAPTION+' 各分母組皆保留N，不將不一致歸因於單一原因。')
    for ax,mid in zip(axs,models):
        rows=low[mid];ax.bar(range(6),[r['agreement'] or 0 for r in rows],color=COLORS[0]);ax.set_xticks(range(6),[r['bin'] for r in rows],rotation=30)
        for i,r in enumerate(rows):ax.text(i,1.02,'N='+str(r['n']),ha='center',fontsize=8)
        ax.set_ylim(0,1.13);ax.set_title(mid);ax.set_ylabel('固定原標籤年度一致率')
    files.append(finish(fig,out,'09-low-denominator-agreement.png'))
    fig,axs=begin(1,2,(14,5),'T0／T5／T10共同樣本年度一致性',CAPTION+' 僅改比較樣本，沒有重新分群。')
    for mid,color in zip(models,COLORS):
        for ax,field in zip(axs,['ari','exact_label_agreement']):ax.plot(range(3),[thresholds[mid]['T'+str(t)][field] for t in [0,5,10]],marker='o',color=color,label=mid)
    for ax,title in zip(axs,['年度ARI','直接標籤一致率']):ax.set_xticks(range(3),['T0 N455','T5 N445','T10 N422']);ax.set_ylim(0,1);ax.set_title(title);ax.set_xlabel('兩年共同分母門檻');ax.legend(fontsize=8)
    files.append(finish(fig,out,'10-threshold-temporal-sensitivity.png'))
    fig,axs=begin(1,2,(13,5),'M04 K2：S0／S1年度轉移',CAPTION+' 四種年度／規格皆有效455里；兩者用同一2024 S0中心。')
    for ax,label,key in zip(axs,['S0→S0','S1→S1'],['S0_temporal_fourway','S1_temporal_fourway']):
        heat(ax,spatial[key]['counts'],['2024群0','2024群1'],['2025群0','2025群1'],label+'，ARI='+f'{spatial[key]["ari"]:.3f}', '.0f')
    files.append(finish(fig,out,'11-S1-temporal-sensitivity.png'))
    fig,axs=begin(1,2,(14,5),'M04 K2：動態輪廓與固定成員',CAPTION+' 等里、有效事故分母加權與固定先驗平滑比例均保留。')
    mid='B-M04-K2';x=np.arange(2);width=.12
    for i,(year,key,color) in enumerate([(2024,'2024_common',COLORS[0]),(2025,'2025_full',COLORS[1])]):
        gs=profiles[mid][key]['groups']
        for j,(field,label) in enumerate([('raw_mean','等里'),('denominator_weighted_ratio','分母加權'),('smoothed_mean','固定先驗平滑')]):
            axs[0].bar(x+(i*3+j-2.5)*width,[g[field][4]*100 for g in gs],width=width,label=f'{year} {label}',alpha=.5+j*.2,color=color)
        axs[1].plot(x,[g['raw_mean'][4]*100 for g in fixed[mid][str(year)]['groups']],marker='o',label=f'{year} 固定2024成員',color=color)
    for ax in axs:ax.set_xticks(x,['原群0','原群1']);ax.set_ylabel('路口及附近事故比例（%）');ax.legend(fontsize=7)
    files.append(finish(fig,out,'12-location-dynamic-fixed-cohort.png'))
    geo=st.geography(root);districts=geo.dissolve(by='district_id')
    def base(ax):districts.boundary.plot(ax=ax,color='#233744',linewidth=.6);ax.set_axis_off();ax.set_aspect('equal')
    for number,mid in enumerate(models,13):
        f=assign[assign.model_id.eq(mid)].set_index('village_id').loc[geo.index];k=len(metrics[mid]['groups'])
        fig,axs=begin(1,2,(12,8),mid+'：年度固定標籤地圖',CAPTION+' 同模型跨年同色；不同模型的同色不代表對應。')
        for ax,year in zip(axs,[2024,2025]):
            g=geo.assign(value=f['label_'+str(year)].to_numpy());g.plot(ax=ax,column='value',cmap=ListedColormap(COLORS[:k]),norm=BoundaryNorm(np.arange(k+1)-.5,k),edgecolor='white',linewidth=.12,missing_kwds={'color':'#adadad','hatch':'///'})
            base(ax);ax.set_title(str(year)+'；有效'+str(f['eligible_'+str(year)].sum())+'里')
            ax.legend(handles=[Patch(color=COLORS[j],label='原標籤群'+str(j)) for j in range(k)]+[Patch(color='#adadad',hatch='///',label='無法指派')],loc='lower right',fontsize=8)
        files.append(finish(fig,out,f'{number:02}-annual-map-{mid}.png'))
    for number,mid in enumerate(models,16):
        f=assign[assign.model_id.eq(mid)].set_index('village_id').loc[geo.index]
        fig,axs=begin(1,2,(12,8),mid+'：年度轉移與指派診斷',CAPTION+' 2025公館里NA；低margin不是錯誤分類。')
        flag=np.where(~f.eligible_2025,2,np.where(f.same_cluster,0,1));geo.assign(value=flag).plot(ax=axs[0],column='value',cmap=ListedColormap(['#dce7e9','#c66638','#999999']),norm=BoundaryNorm([-.5,.5,1.5,2.5],3),edgecolor='white',linewidth=.12)
        base(axs[0]);axs[0].set_title('轉組 '+str(metrics[mid]['changed_n'])+'里；不可指派1里')
        axs[0].legend(handles=[Patch(color=c,label=t) for c,t in zip(['#dce7e9','#c66638','#999999'],['原群維持','原群轉移','無法指派'])],loc='lower right',fontsize=8)
        flag=np.where(~f.eligible_2025,4,f.low_margin_2025.astype(int)+2*f.distance_over_2024_p95_2025.astype(int))
        palette=['#e4eaea','#d69b46','#796ba7','#bd514b','#999999'];geo.assign(value=flag).plot(ax=axs[1],column='value',cmap=ListedColormap(palette),norm=BoundaryNorm(np.arange(6)-.5,5),edgecolor='white',linewidth=.12)
        base(axs[1]);axs[1].set_title('以2024 margin P10／距離P95為門檻')
        axs[1].legend(handles=[Patch(color=c,label=t) for c,t in zip(palette,['兩旗標皆無','僅低margin','僅大距離','兩旗標皆有','無法指派'])],loc='lower right',fontsize=8)
        files.append(finish(fig,out,f'{number:02}-transition-reliability-{mid}.png'))
    fig,axs=begin(1,2,(14,5),'整合年度證據：輪廓不等於成員穩定',CAPTION+' 不建立模型加權總分，不依2025表現改2024優先候選。')
    for mid,color in zip(models,COLORS):
        axs[0].plot([2024,2025],[diag[mid][str(y)+'_full']['native_member_internal']['silhouette']['mean'] for y in [2024,2025]],marker='o',color=color,label=mid)
        axs[1].scatter(metrics[mid]['ari'],metrics[mid]['exact_label_agreement'],s=100,color=color,label=mid)
    axs[0].set_xticks([2024,2025]);axs[0].set_ylabel('描述性Silhouette（各自固定模型空間）');axs[0].legend(fontsize=8)
    axs[1].set_xlabel('年度ARI');axs[1].set_ylabel('原標籤直接一致率');axs[1].set_xlim(0,1);axs[1].set_ylim(0,1);axs[1].legend(fontsize=8)
    files.append(finish(fig,out,'19-integrated-temporal-evidence.png'))
    st.save(root,'figure_manifest.json',{'figures':[{'file':file,'bytes':(out/file).stat().st_size,'sha256':s.sha(out/file)} for file in files],
      'source':'Actual saved Unit4.6 results and frozen EPSG3826 geometry','figures_are_descriptive':True,
      'uncertainty_policy':'Observed fixed village summaries, paired changes and empirical distributions; no independent-sample population confidence intervals fabricated.'})
    print('Rendered',len(files),'actual-data figures',flush=True);return files

if __name__=='__main__':draw(Path(__file__).resolve().parents[1])
