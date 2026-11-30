"""Static research figures from the Unit5.1 actual saved outputs."""
from pathlib import Path
import argparse,textwrap
import numpy as np
import matplotlib.pyplot as plt
import taipei_external_comparison_design_explainability_support as a
from taipei_k_selection_cluster_validation_plots import config

COLORS=['#3569a8','#d48a29','#5e9b61']
TYPES={'typical':'典型里','clear':'高明確性里','boundary':'邊界里'}

def build(root):
    config();a.gate.authorize(root)
    out=root/a.OUT;read=lambda n:a.s.read(out/n)
    sep=read('cluster_feature_separation.json')['models'];pairs=read('pairwise_cluster_separation.json')['pairs']
    cases=read('representative_village_cases.json')['cases'];cards=read('cluster_explainability_cards.json')['cards'];figures=[]
    def done(fig,name,title,types):
        fig.suptitle(title,fontsize=17,y=.985)
        model_note='原A-M03-K3標籤' if 11 not in types else 'M03與M04原固定標籤，模型及空間依各面板標示'
        fig.text(.02,.012,'臺北市固定456里；S0 2024–2025 Pooled；'+model_note+'。距離與貢獻屬模型幾何，不代表因果或歸屬機率。',fontsize=10)
        fig.tight_layout(rect=[0,.045,1,.95]);fig.savefig(out/name,dpi=145,bbox_inches='tight');plt.close(fig)
        figures.append({'path':str(a.OUT/name),'sha256':a.s.sha(out/name),'title':title,'requirement_types':types,'source':'Saved Unit5.1 numeric outputs'})
    rows=sorted(sep['A-M03-K3']['native_model_space']['features'],key=lambda v:v['rank']);labs=[v['label_zh'] for v in rows]
    fig,ax=plt.subplots(1,2,figsize=(14,6))
    for axis,key,title in [(ax[0],'bss_tss','R：該特徵變異被分類區分的比例'),(ax[1],'bss_contribution','Q：該特徵占全部群間變異的比例')]:
        val=np.array([r[key] for r in rows])*100;axis.barh(labs,val,color='#3569a8');axis.invert_yaxis();axis.set(xlabel='比例（%）',title=title,xlim=(0,max(val)*1.2))
        for j,v in enumerate(val):axis.text(v+.3,j,f'{v:.2f}%',va='center')
    done(fig,'01-feature-separation.png','八項事故特徵的區分能力：R與Q的分母不同',[1])
    fig,ax=plt.subplots(1,3,figsize=(18,6))
    for axis,p in zip(ax,pairs):
        val=np.array(p['contribution_shares'])*100;order=np.argsort(-val);axis.barh(np.array(a.ZH)[order],val[order],color='#568293');axis.invert_yaxis()
        axis.set(xlabel='群中心平方距離貢獻（%）',title=f"群{p['left']} vs 群{p['right']}：距離{p['centroid_distance']:.3f}",xlim=(0,55))
        for j,v in enumerate(val[order]):axis.text(v+.3,j,f'{v:.1f}',va='center')
    done(fig,'02-pairwise-centroid-separation.png','不同群對以不同特徵區分：固定八維標準化空間',[4,5])
    fig,ax=plt.subplots(3,3,figsize=(20,16));xx=np.arange(8)
    for axis,c in zip(ax.flat,cases):
        axis.plot(xx,np.array(c['raw_proportions'])*100,'o-',label='該里原始比例',color=COLORS[c['cluster']])
        axis.plot(xx,np.array(c['group_mean_raw'])*100,'s--',label='本群等里平均',color='#333333',alpha=.75)
        axis.plot(xx,np.array(c['city_mean_raw'])*100,':',label='全市等里平均',color='#777777')
        axis.set(xticks=xx,xticklabels=a.ZH,ylabel='事故比例（%）',title=f"群{c['cluster']} {TYPES[c['case_type']]}｜{c['district']}{c['village']}")
        axis.tick_params(axis='x',rotation=45);axis.legend(fontsize=9);axis.grid(axis='y',alpha=.2)
    done(fig,'03-representative-raw-profiles.png','九個選取位置、七個不同里：原始事故比例比較',[6])
    fig,ax=plt.subplots(3,3,figsize=(17,13))
    for axis,c in zip(ax.flat,cases):
        val=c['distance_to_all_centroids'];axis.bar(range(3),val,color=COLORS)
        axis.set(xticks=range(3),xticklabels=['群0','群1','群2'],ylabel='歐氏距離',title=f"{TYPES[c['case_type']]} {c['district']}{c['village']} → 群{c['cluster']}")
        for j,v in enumerate(val):axis.text(j,v+.03,f'{v:.3f}',ha='center')
        axis.set_ylim(0,max(val)*1.22)
    done(fig,'04-case-centroid-distances.png','代表里到三個原固定中心的距離',[7])
    fig,ax=plt.subplots(3,3,figsize=(20,16))
    for axis,c in zip(ax.flat,cases):
        val=np.array(c['signed_contributions']);axis.barh(a.ZH,val,color=np.where(val>=0,'#3569a8','#bd6d47'));axis.axvline(0,color='black',lw=.7);axis.invert_yaxis()
        axis.set(xlabel='Δ：次近中心平方距離 - 本群平方距離',title=f"{c['district']}{c['village']} 群{c['cluster']} vs{c['second_cluster']}\n淨平方距離差={c['squared_margin']:.4f}")
    done(fig,'05-signed-assignment-contributions.png','正值支持本群，負值支持次近群：保留抵銷而不轉成機率',[8])
    chosen=[c for c in cases if c['case_type']!='clear'];names=[f"群{c['cluster']} {TYPES[c['case_type']]}\n{c['village']}" for c in chosen]
    fig,ax=plt.subplots(1,3,figsize=(19,6))
    for axis,key,title in [(ax[0],'squared_margin','固定中心平方距離差'),(ax[1],'assignment_stability','既有固定子樣本指派一致程度'),(ax[2],'minimum_denominator','八特徵最小有效分母')]:
        val=[c[key] for c in chosen];axis.barh(names,val,color=[COLORS[c['cluster']] for c in chosen]);axis.invert_yaxis();axis.set(title=title,xlabel=title)
        for j,v in enumerate(val):axis.text(v+.01*max(val),j,f'{v:.3f}' if key!='minimum_denominator' else f'{v:.0f}',va='center')
        axis.set_xlim(0,max(val)*1.25)
    done(fig,'06-typical-boundary-reliability.png','典型與邊界里：分類明確性和分母資訊分開呈現',[9])
    fig,ax=plt.subplots(1,3,figsize=(25,15))
    for axis,c in zip(ax,cards):
        axis.axis('off');g=c['original_label'];lines=[f"群{g}｜{c['approved_name_zh']}",f"{c['village_count']}里（{100*c['village_share']:.2f}%）",'','原始事故比例｜群平均／全市平均']
        for j,f in enumerate(a.ZH):lines.append(f"{f}：{100*c['raw_equal_village_mean'][j]:.2f}%／{100*c['city_equal_village_mean'][j]:.2f}%")
        lines+=['','與其他群如何不同？']+textwrap.wrap(c['plain_language'],width=27)+['','實際案例（既有抽樣一致程度）']
        for q in c['cases']:lines.append(f"{TYPES[q['case_type']]}：{q['district']}{q['village']}（{q['assignment_stability']:.3f}）")
        lines+=['','全模型fixed抽樣ARI中位：0.890','群界重疊；silhouette約0.124', '尺度／權重依賴；同模型年度尚未驗證', '幾何地圖：沿用4.7固定原標籤地圖', '外部假說：'+', '.join(c['future_hypotheses']), '人口、環境及負擔仍未比較', '不得推論住宅／商業／風險或因果']
        axis.text(.02,.98,'\n'.join(lines),va='top',fontsize=13,linespacing=1.65,color='#202020',bbox=dict(boxstyle='round,pad=.6',facecolor='#f3f6f9',edgecolor=COLORS[g],lw=2))
    done(fig,'07-explainable-cluster-cards.png','三群研究說明卡：事故特徵、實際案例與尚待驗證事項',[10])
    fig,ax=plt.subplots(1,3,figsize=(17,6))
    entries=[('A-M03-K3','common_unweighted_standardized_A1','M03 K3｜共同未加權'),('A-M04-K2','common_unweighted_standardized_A1','M04 K2｜共同未加權'),('A-M04-K2','native_model_space','M04 K2｜原區塊加權')]
    for axis,(mid,key,title) in zip(ax,entries):
        rows=sep[mid][key]['blocks'];val=[rows[b]['share_of_total_bss']*100 for b in a.BLOCKS];axis.bar(['時間','位置','碰撞'],val,color=COLORS)
        axis.set(ylabel='占該空間全部BSS（%）',ylim=(0,100),title=title)
        for j,v in enumerate(val):axis.text(j,v+2,f'{v:.2f}%',ha='center')
    done(fig,'08-M03-M04-variation-spaces.png','M03與M04目的不同：共同空間與原加權空間分開比較',[11])
    models=a.gate.verify_model_fingerprints(root);model=models['A-M03-K3'];p=model['preprocessing']
    fig,ax=plt.subplots(figsize=(18,9));ax.axis('off')
    steps=[('1｜八項原始事故比例','各特徵分子 ÷ 各自有效分母\n456里，不以整體事故數取代所有特徵分母'),
      ('2｜原固定block-compatible平滑','(分子 + α) ÷ (有效分母 + α + β)\n沿用既有先驗；本次沒有重新估計'),
      ('3｜原固定StandardScaler','z = (平滑比例 - 原均數) ÷ 原尺度\nM03八欄乘數全部1；讓變異尺度可比較'),
      ('4｜最近原中心','三個八維原中心保持不變\n指派到平方距離最小的群，完全重現456原標籤'),
      ('5｜解釋與限制','K-means目標：最小化全部里到本群中心的平方距離總和\n本次不最佳化；K3保留時間／碰撞組合，非唯一自然群數')]
    for j,(title,body) in enumerate(steps):
        y=.92-j*.18;ax.text(.03,y,title,fontsize=16,fontweight='bold',va='top');ax.text(.32,y,body,fontsize=15,va='top')
    done(fig,'09-frozen-cluster-formation.png','這三群如何形成：實際凍結模型的計算規則',[0])
    for name,title,types in [('03-original-accident-profiles.png','原始比例與全市百分點差',[2,3]),('04-proposed-pooled-cluster-maps.png','固定456里分群地圖',[10])]:
        path=root/a.P47/name;figures.append({'path':str(a.P47/name),'sha256':a.s.sha(path),'title':title,'requirement_types':types,'source':'Immutable Unit4.7 executed figure reused'})
    a.save(root,'figure_manifest.json',{'new_figures':9,'reused_figures':2,'total':11,'figures':figures,'no_confidence_interval_claim':'Finite observed-village distributions/model geometry, not independent-sample mean inference.'})
    print('9 actual-output figures +2 verified reused figures')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=p.parse_args();build(args.root)
