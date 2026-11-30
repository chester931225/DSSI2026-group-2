"""Scientific figures from saved Unit 4.5 outputs; no model fitting."""
from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch
from taipei_k_selection_cluster_validation_plots import config,begin,finish
import taipei_preprocessing_spatial_sensitivity_support as st
s,OUT=st.s,st.OUT
COLORS=['#277f96','#cd7730','#7564a5']
NAMES=['早尖峰','晚尖峰','深夜','週末','路口附近','追撞','側撞','人車代理']
CAPTION='B：2024；A：2024–2025 合併。S0／T0 原骨架 456 里；門檻比較限共同里。'

def heat(ax,arr,rows,cols,title,vmin=0,vmax=1,cmap='YlGnBu',fmt='.2f'):
    a=np.asarray(arr,float);im=ax.imshow(a,aspect='auto',vmin=vmin,vmax=vmax,cmap=cmap)
    ax.set_xticks(range(len(cols)),cols,rotation=35,ha='right');ax.set_yticks(range(len(rows)),rows)
    ax.set_title(title);ax.grid(False)
    if a.size<=150:
        for i in range(len(rows)):
            for j in range(len(cols)):
                if np.isfinite(a[i,j]):
                    rgb=im.cmap(im.norm(a[i,j]))[:3];luminance=sum(c*w for c,w in zip(rgb,[.2126,.7152,.0722]))
                    ax.text(j,i,format(a[i,j],fmt),ha='center',va='center',fontsize=8,color='white' if luminance<.45 else '#182d39')
    return im

def draw(root):
    root=Path(root);out=root/OUT;config();files=[]
    plan=s.read(out/'sensitivity_experiment_registry.json')['experiments'];cmp=s.read(out/'sensitivity_comparison_metrics.json')
    prof=s.read(out/'sensitivity_cluster_profiles.json');blocks=s.read(out/'sensitivity_block_diagnostics.json')
    ev=s.read(out/'sensitivity_profile_robustness.json');geo_diag=s.read(out/'sensitivity_geographic_diagnostics.json')
    assignments=pd.read_csv(out/'sensitivity_assignments.csv.gz',dtype={'village_id':str})
    methods=pd.read_csv(out/'village_method_sensitivity.csv.gz',dtype={'village_id':str})
    allmodels=['B-M04-K2','B-M03-K2','B-M04-K3','A-M03-K3','A-M04-K2','A-M03-K2','A-M04-K3']
    table=pd.DataFrame(plan);tab=pd.crosstab(table.reference_model_id,table.changed_factor).reindex(allmodels).fillna(0)
    fig,axs=begin(1,1,(14,5),'有限敏感度實驗清單：81 組比較',CAPTION+' 所有 K 於運算前固定。')
    heat(axs[0],tab.to_numpy(),tab.index,tab.columns,'各候選 × 規格家族實驗數',0,tab.to_numpy().max(),'Blues','.0f')
    files.append(finish(fig,out,'01-experiment-design.png'))
    for number,mid in enumerate(st.TIER1,2):
        rows=[e for e in plan if e['reference_model_id']==mid];labels=[e['name'] for e in rows]
        values=[[cmp[e['experiment_id']]['ari'],cmp[e['experiment_id']]['nmi'],cmp[e['experiment_id']]['aligned_agreement'],
                 min(g['jaccard'] for g in cmp[e['experiment_id']]['groups'] if g['jaccard'] is not None)] for e in rows]
        fig,axs=begin(1,1,(10,max(6,len(rows)*.38)),mid+'：成員一致性',CAPTION+' ARI/NMI 與最佳對齊一致率概念不同。')
        heat(axs[0],values,labels,['ARI','NMI','對齊一致率','最弱群 Jaccard'],'各規格比較')
        files.append(finish(fig,out,f'{number:02}-membership-{mid}.png'))
    factors=['raw','eb','weight','A2','strict','T10_fixed','S1_fixed_refit']
    fig,axs=begin(1,2,(15,6),'主要與必要比較候選：方法家族',CAPTION+' A2 改變維度及 M04 區塊權重，非純單變因。')
    for ax,field,title in zip(axs,['ari','aligned_agreement'],['共同里 ARI','對齊成員一致率']):
        values=[[cmp[mid+'__'+name][field] for name in factors] for mid in allmodels]
        heat(ax,values,allmodels,factors,title)
    files.append(finish(fig,out,'05-core-method-families.png'))
    rows=[e for e in plan if e['reference_model_id']=='A-M03-K3' and (e['name'] in ['M01','M05','M10','raw'] or e['name'].startswith('fixed'))]
    fig,axs=begin(1,2,(14,5),'尺度與固定平滑強度補充',CAPTION+' 不跨空間比較 Inertia；未搜尋最佳 m。')
    xx=np.arange(len(rows));labs=[r['name'] for r in rows]
    axs[0].bar(xx,[cmp[r['experiment_id']]['ari'] for r in rows],color='#277f96');axs[0].set_xticks(xx,labs,rotation=30);axs[0].set_ylabel('與 M03 K3 的 ARI');axs[0].set_ylim(0,1)
    vals=[ev['scaling_pair_comparisons'][name]['ari'] for name in ev['scaling_pair_comparisons']]
    axs[1].bar(range(3),vals,color='#cd7730');axs[1].set_xticks(range(3),['Raw 原尺度／標準化','平滑標準化／原尺度','平滑標準化／Robust'],rotation=25,ha='right');axs[1].set_ylim(0,1);axs[1].set_ylabel('兩種尺度政策的 ARI')
    files.append(finish(fig,out,'06-scaling-and-fixed-smoothing.png'))
    fig,axs=begin(1,3,(16,5),'門檻敏感度：重新分群及樣本涵蓋',CAPTION+' refit 僅重擬 Scaler；既有平滑先驗保留。')
    for ax,mid in zip(axs,st.TIER1):
        labs=['T5_fixed','T5_refit','T10_fixed','T10_refit'];xx=np.arange(4)
        ax.bar(xx,[cmp[mid+'__'+x]['ari'] for x in labs],color='#277f96');ax.set_ylim(0,1.12);ax.set_ylabel('共同里 ARI');ax.set_title(mid)
        ax.set_xticks(xx,['T5 固定','T5 重擬','T10 固定','T10 重擬'],rotation=25)
        for i,l in enumerate(labs):ax.text(i,1.03,'N='+str(cmp[mid+'__'+l]['common_n']),ha='center',fontsize=8)
    files.append(finish(fig,out,'07-threshold-refits.png'))
    fig,axs=begin(1,3,(16,5),'S1 同期間：三種模型處理政策',CAPTION+' 改變來自資料配對、群中心及前處理；不是跨年度預測。')
    for ax,mid in zip(axs,st.TIER1):
        names=['S1_assignment','S1_fixed_refit','S1_full'];x=np.arange(3);values=[cmp[mid+'__'+z]['ari'] for z in names]
        ax.bar(x,values,color='#277f96');ax.set_ylim(0,1.1);ax.set_ylabel('共同里 ARI');ax.set_title(mid)
        ax.set_xticks(x,['全固定指派','固定前處理重擬','完整規格重擬'],rotation=25,ha='right')
        for i,z in enumerate(names):ax.text(i,values[i]+.02,'改變 '+str(cmp[mid+'__'+z]['changed_n'])+' 里',ha='center',fontsize=8)
    files.append(finish(fig,out,'08-S1-three-policies.png'))
    fig,axs=begin(1,2,(13,5),'歷史里界 S2／S3：補充比較',CAPTION+' 里碼相同不代表地理面積相同；未重跑 GIS。')
    for ax,mid in zip(axs,['A-M03-K3','A-M04-K2']):
        names=['S2_assignment','S2_full','S3_assignment','S3_full'];values=[cmp[mid+'__'+x]['ari'] for x in names]
        ax.bar(range(4),values,color='#277f96');ax.set_xticks(range(4),names,rotation=30);ax.set_ylim(0,1);ax.set_ylabel('共同里 ARI');ax.set_title(mid)
    files.append(finish(fig,out,'09-historical-boundary.png'))
    fig,axs=begin(1,2,(14,5),'移除路口特徵的七維診斷',CAPTION+' M04 七維重新定義兩區塊等權；不取代正式模型。')
    axs[0].bar(range(3),[cmp[mid+'__leave_location_out']['ari'] for mid in st.TIER1],color=['#277f96','#7564a5','#cd7730'])
    axs[0].set_xticks(range(3),st.TIER1,rotation=20);axs[0].set_ylabel('與八維 Reference 的 ARI');axs[0].set_ylim(0,1)
    for i,mid in enumerate(st.TIER1):
        row=prof[mid+'__leave_location_out']['groups'];vals=[g['raw_mean'][4]*100 for g in row]
        axs[1].scatter(np.full(len(vals),i),vals,color=COLORS[:len(vals)],s=70)
    axs[1].set_xticks(range(3),st.TIER1,rotation=20);axs[1].set_ylabel('七維群組的原始路口比例（%）');axs[1].set_title('移除特徵的事後診斷，非獨立驗證')
    files.append(finish(fig,out,'10-leave-location-out.png'))
    selected=['raw','eb','A2','strict','T10_refit','S1_full','S3_full','leave_location_out','weight','M10']
    fig,axs=begin(1,3,(18,8),'Pooled M03 K3：原始事故輪廓方向',CAPTION+' 依共同里最佳對齊；數值為相對全市等里平均的百分點差。')
    for cluster,ax in enumerate(axs):
        vals=[]
        for name in selected:
            eid='A-M03-K3__'+name;mapping=cmp[eid]['map_original_to_reference'];original=next(int(k) for k,v in mapping.items() if v==cluster)
            vals.append(prof[eid]['groups'][original]['city_difference_pp'][:8])
        im=heat(ax,vals,selected,NAMES,'對齊 Reference 群 '+str(cluster),-15,15,'RdBu_r','+.1f')
    fig.colorbar(im,ax=axs,label='百分點（pp）',shrink=.6);files.append(finish(fig,out,'11-M03-profile-robustness.png'))
    fig,axs=begin(1,2,(16,7),'M04 K2：路口差異與區塊主導',CAPTION+' 路口比例仍是分群輸入，不能當成獨立驗證。')
    selected=['raw','eb','A2','strict','T10_refit','S1_full','leave_location_out','weight']
    for ax,mid in zip(axs,['B-M04-K2','A-M04-K2']):
        rows=[ev['M04_K2_location'][mid+'__'+n] for n in selected];x=np.arange(len(rows))
        ax.bar(x-.16,[r['broad_signed_gap_pp'] for r in rows],width=.32,label='廣義路口：對齊1減0')
        ax.bar(x+.16,[r['strict_signed_gap_pp'] for r in rows],width=.32,label='嚴格路口：對齊1減0')
        ax.set_xticks(x,selected,rotation=35,ha='right');ax.set_ylabel('原始事故比例差（pp）');ax.set_title(mid);ax.legend(fontsize=8)
    files.append(finish(fig,out,'12-M04-location-robustness.png'))
    fig,axs=begin(1,3,(16,5),'共同未加權 A1 空間：群間變異來源',CAPTION+' 與各模型 native 指標分開；leave-out 的位置值屬移除後診斷。')
    chosen=['raw','eb','A2','strict','S1_full','leave_location_out','weight']
    for ax,mid in zip(axs,st.TIER1):
        bottom=np.zeros(len(chosen))
        for name,color in zip(['Temporal','Location','Collision'],COLORS):
            values=[blocks[mid+'__'+z]['common_S0_A1_unweighted'][name]['share_of_bss'] for z in chosen]
            ax.bar(range(len(chosen)),values,bottom=bottom,color=color,label=name);bottom+=values
        ax.set_xticks(range(len(chosen)),chosen,rotation=35,ha='right');ax.set_ylim(0,1);ax.set_ylabel('共同空間 BSS 占比');ax.set_title(mid);ax.legend(fontsize=7)
    files.append(finish(fig,out,'13-block-robustness.png'))
    geometry=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp')[['CPTVID','CPTID','geometry']].set_index('CPTVID')
    s.require(len(geometry)==456 and geometry.index.is_unique and geometry.crs.to_epsg()==3826,'fixed map input')
    districts=geometry.dissolve(by='CPTID')
    for number,mid in enumerate(st.TIER1,14):
        fig,axs=begin(2,2,(12,12),mid+'：逐里方法敏感度',CAPTION+' 完整保留固定里界；顏色不代表錯誤分類。')
        for ax,name,title in zip(axs[:3],['S1_assignment','strict','T10_fixed'],['S1 固定群中心指派改變','嚴格路口定義的成員改變','T10 門檻排除']):
            f=assignments[assignments.experiment_id.eq(mid+'__'+name)].set_index('village_id').reindex(geometry.index)
            flag=~f.eligible if name=='T10_fixed' else f.changed
            frame=geometry.assign(value=flag.astype(int).to_numpy());frame.plot(ax=ax,column='value',cmap=ListedColormap(['#e1e9e9','#bd5433']),norm=BoundaryNorm([-.5,.5,1.5],2),edgecolor='white',linewidth=.12)
            districts.boundary.plot(ax=ax,color='#293c49',linewidth=.6);ax.set_axis_off();ax.set_title(title+'：'+str(int(flag.sum()))+' 里')
            ax.legend(handles=[Patch(color='#e1e9e9',label='其他里'),Patch(color='#bd5433',label='排除' if name=='T10_fixed' else '改變')],loc='lower right',fontsize=8)
        f=methods[methods.reference_model_id.eq(mid)&methods.family.eq('proportion')].set_index('village_id').reindex(geometry.index)
        frame=geometry.assign(value=f.agreement_all_eligible.to_numpy());frame.plot(ax=axs[3],column='value',cmap='YlGnBu',vmin=0,vmax=1,legend=True,edgecolor='white',linewidth=.12,legend_kwds={'shrink':.65,'label':'等權兩種比例估計的一致比例'})
        districts.boundary.plot(ax=axs[3],color='#293c49',linewidth=.6);axs[3].set_axis_off();axs[3].set_title('Raw／EB 家族對 Reference 的一致程度')
        files.append(finish(fig,out,f'{number:02}-village-sensitivity-{mid}.png'))
    fig,axs=begin(1,1,(13,6),'候選證據整合：成員敏感度須分家族',CAPTION+' 此圖不是模型綜合分數，也不指定最終模型。')
    factors=['proportion','weighting','feature_set','intersection_definition','threshold','spatial']
    vals=[]
    for mid in allmodels:
        fs=ev['integrated_candidates'][mid]['method_families'];vals.append([min(row['ari'] for row in fs[f]) for f in factors])
    heat(axs[0],vals,allmodels,['比例估計','權重','特徵集合','路口定義','分母門檻','S1 空間'],'每家族最低共同里 ARI（描述性範圍下緣）')
    files.append(finish(fig,out,'17-integrated-evidence.png'))
    st.save(root,'figure_manifest.json',{'figures':[{'file':f,'sha256':s.sha(out/f),'bytes':(out/f).stat().st_size} for f in files],
      'sample':CAPTION,'source':'saved actual Unit4.5 comparisons, counts, labels and fixed geography; no online basemap',
      'interpretation':'Census descriptive method comparisons; no population confidence intervals or confirmatory tests.'})
    print('Rendered',len(files),'figures',flush=True)
    return files

if __name__=='__main__':draw(Path(__file__).resolve().parents[1])
