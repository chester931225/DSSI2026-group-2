"""Compact final figures from immutable model labels and observed accident features."""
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
from taipei_cross_year_temporal_stability_plots import heat
import taipei_final_cluster_selection_delivery_support as st
s,OUT=st.s,st.OUT
COLORS=['#276c86','#c06427','#64905a']
CAPTION='特定2024–2025觀測期間描述分類；原標籤未改。全456里；名稱、模型與Finding均待人工核准。'

def draw(root):
    root=Path(root);out=root/OUT;config();read=lambda n:s.read(out/n);files=[]
    evidence=read('candidate_model_evidence.json');pro=read('final_cluster_profiles.json')['models']
    fig,axes=begin(1,2,(16,6),'Chapter 4證據整合與後續交接（流程示意）',CAPTION)
    for ax in axes:ax.axis('off')
    axes[0].text(.03,.94,'Chapter 3：A1、平滑及候選矩陣固定\n↓\n4.1–4.3：內部品質、抽樣與演算法\n↓\n4.4–4.5：原始輪廓、地理與方法敏感度\n↓\n4.6：原2024模型固定指派2025\n↓\n4.7：建議模型與標籤版本化交付（零fit）',fontsize=13,va='top',linespacing=1.5)
    axes[1].text(.03,.94,'主要建議：A-M03-K3，多面向描述\n對照建議：A-M04-K2，路口導向\n年度研究：B-M04-K2及兩必要比較\n\n人工最終模型／名稱／Finding審查\n↓（目前未核准）\nChapter 5：凍結群組的B／C外部比較\nChapter 6：Track B直接關聯另行設計\n\n禁止外部結果反向改K、權重或標籤',fontsize=13,va='top',linespacing=1.5)
    files.append(finish(fig,out,'01-evidence-and-handoff-workflow.png'))
    mids=list(evidence);fig,axes=begin(1,3,(17,7),'候選多維證據；各指標分開，不建立綜合分數',CAPTION+' Route A同模型年度未評估。')
    labels=mids;yy=np.arange(len(mids))
    axes[0].barh(yy,[evidence[m]['internal_quality']['silhouette']['mean'] for m in mids],color='#276c86');axes[0].set_yticks(yy,labels);axes[0].set_xlabel('Native Silhouette（不同空間不作絕對排名）');axes[0].set_xlim(0,.25)
    med=np.array([evidence[m]['original_label_stability']['fixed']['ari_median'] for m in mids]);p5=np.array([evidence[m]['original_label_stability']['fixed']['ari_p5'] for m in mids])
    axes[1].scatter(med,yy,color='#64905a',label='固定子樣本ARI中位數');axes[1].hlines(yy,p5,med,color='#64905a');axes[1].set_yticks(yy,labels);axes[1].set_xlim(0,1);axes[1].set_xlabel('P5至中位數（非母體信賴區間）');axes[1].legend(fontsize=8)
    for i,m in enumerate(mids):
        t=evidence[m]['temporal_evidence']
        if 'ari' in t:axes[2].scatter(t['ari'],i,color='#c06427')
        else:axes[2].text(.02,i,'同Pipeline／K未評估',va='center',fontsize=8)
    axes[2].set_yticks(yy,labels);axes[2].set_xlim(0,1);axes[2].set_xlabel('Route B共同455里年度ARI')
    for ax in axes:ax.invert_yaxis()
    files.append(finish(fig,out,'02-candidate-evidence-comparison.png'))
    fig,axes=begin(1,2,(17,6),'主要與對照模型的原始事故輪廓',CAPTION+' 等里平均；百分點基準為全市等里平均。')
    means=[];diff=[];labels=[]
    for mid in ['A-M03-K3','A-M04-K2']:
        city=np.array(pro[mid]['contrasts']['city_equal_village_mean'])
        for row in pro[mid]['groups']:
            means.append(np.array(row['equal_village_mean'])*100);diff.append((np.array(row['equal_village_mean'])-city)*100)
            labels.append(f'{mid} 原群{row["label"]} N={row["count"]}')
    heat(axes[0],means,labels,st.ZH,'原始事故比例（%）','.1f',0,75)
    heat(axes[1],diff,labels,st.ZH,'相對全市等里平均（pp）','.1f',-12,12,'RdBu_r')
    files.append(finish(fig,out,'03-original-accident-profiles.png'))
    frame=pd.read_csv(out/'final_pooled_cluster_assignments.csv',dtype={'village_id':str,'district_id':str})
    geo=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp')[['CPTVID','CPTID','geometry']].rename(columns={'CPTVID':'village_id','CPTID':'district_id'}).set_index('village_id')
    assert geo.crs.to_epsg()==3826 and len(geo)==456 and geo.index.is_unique
    geo=geo.join(frame.drop(columns='district_id').set_index('village_id'),validate='one_to_one');districts=geo.dissolve(by='district_id')
    fig,axes=begin(1,2,(15,10),'Pooled建議模型地圖；同一數字跨模型不表示相同型態',CAPTION+' 固定EPSG3826；未修復／空間重配對。')
    for ax,prefix,mid,k in zip(axes,['primary','comparison'],['A-M03-K3','A-M04-K2'],[3,2]):
        geo.plot(ax=ax,column=prefix+'_label',cmap=ListedColormap(COLORS[:k]),norm=BoundaryNorm(np.arange(k+1)-.5,k),linewidth=.12,edgecolor='#fafafa')
        districts.boundary.plot(ax=ax,color='#243542',linewidth=.65);ax.set_title(mid+'：原群標籤（待核准）');ax.set_axis_off();ax.set_aspect('equal')
        ax.legend(handles=[Patch(color=COLORS[i],label=f'原群{i}，N={pro[mid]["groups"][i]["count"]}') for i in range(k)],loc='lower right',fontsize=9)
    files.append(finish(fig,out,'04-proposed-pooled-cluster-maps.png'))
    fig,axes=begin(1,3,(17,10),'A-M03-K3逐里分類可靠性診斷',CAPTION+' 低可靠性不等於錯誤分類；不作歸屬機率。')
    geo.plot(ax=axes[0],column='primary_assignment_stability',vmin=0,vmax=1,cmap='viridis',legend=True,legend_kwds={'shrink':.35,'label':'固定子樣本一致比例'},linewidth=.1,edgecolor='white')
    geo.plot(ax=axes[1],column='primary_reference_silhouette',cmap='RdYlBu',legend=True,legend_kwds={'shrink':.35,'label':'Reference silhouette'},linewidth=.1,edgecolor='white')
    geo['lowden']=geo.primary_minimum_valid_denominator.lt(10)
    geo.plot(ax=axes[2],column='lowden',categorical=True,cmap=ListedColormap(['#dce7ea','#c06427']),legend=False,linewidth=.1,edgecolor='white')
    axes[2].legend(handles=[Patch(color='#dce7ea',label='有效分母≥10'),Patch(color='#c06427',label='有效分母<10')],loc='lower right',fontsize=9)
    for ax,title in zip(axes,['固定子樣本指派一致程度','原模型分離與重疊','最低有效分母診斷']):
        districts.boundary.plot(ax=ax,color='#243542',linewidth=.55);ax.set_axis_off();ax.set_title(title);ax.set_aspect('equal')
    files.append(finish(fig,out,'05-primary-reliability-maps.png'))
    fig,axes=begin(1,2,(15,5),'M03多面向與M04路口導向：研究用途不同',CAPTION+' 共同未加權StandardScaler空間；非重要性或因果解釋。')
    mids=['A-M03-K3','A-M04-K2'];bottom=np.zeros(2)
    for block,color in zip(['Temporal','Location','Collision'],COLORS):
        values=[pro[m]['blocks']['blocks'][block]['share_of_total_bss'] for m in mids]
        axes[0].bar(mids,values,bottom=bottom,label=block,color=color);bottom+=values
    axes[0].set_ylim(0,1);axes[0].set_ylabel('各區塊占總群間BSS比例');axes[0].legend()
    primary=pro['A-M03-K3']['groups'];x=np.arange(8)
    for g,row in enumerate(primary):
        gap=(np.array(row['weighted_ratio'])-row['equal_village_mean'])*100
        axes[1].plot(x,gap,marker='o',color=COLORS[g],label='原群'+str(g))
    axes[1].axhline(0,color='gray',lw=.6);axes[1].set_xticks(x,st.ZH,rotation=25,ha='right');axes[1].set_ylabel('事故分母加權減等里平均（pp）');axes[1].legend();axes[1].set_title('M03 K3：兩種摘要目標分開')
    files.append(finish(fig,out,'06-research-blocks-and-weighted-profiles.png'))
    entries=[{'path':str(OUT/name).replace('\\','/'),'sha256':s.sha(out/name),'bytes':(out/name).stat().st_size,'origin':'Unit4.7 new integration; actual data except explicit workflow'} for name in files]
    reused=[(st.P45,'03-membership-A-M03-K3.png','主要模型方法敏感度'),(st.P46,'04-membership-flows.png','原2024固定模型年度流向'),
      (st.P46,'12-location-dynamic-fixed-cohort.png','動態與固定成員路口輪廓'),(st.P46,'13-annual-map-B-M04-K2.png','RouteB M04K2年度地圖'),
      (st.P46,'16-transition-reliability-B-M04-K2.png','年度轉移及可靠性地圖')]
    for folder,name,role in reused:
        path=folder/name;s.verify_file(root/path,st.gate.FIXED[path.as_posix()]);entries.append({'path':path.as_posix(),'sha256':st.gate.FIXED[path.as_posix()],'bytes':(root/path).stat().st_size,'origin':'verified prior figure','role':role})
    st.write(root,'figure_manifest.json',{'figures':entries,'new_figures':len(files),'reused_figures':len(reused),
      'required_types_covered':10,'statistical_scope':'Actual observed finite456-village descriptions; empirical spreads, no invented iid mean CI; no external B/C contrasts'})
    return entries

if __name__=='__main__':print('figures',len(draw(Path(__file__).resolve().parents[1])) )
