"""Actual Unit5.3 descriptive figures from fixed data; no inference or fitting."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import textwrap
from matplotlib.patches import Patch
from matplotlib.text import Text
import taipei_land_use_transportation_facilities_comparison_support as s
from taipei_k_selection_cluster_validation_plots import config

COLORS=['#276c86','#c06427','#64905a']

def make(root,only=None):
    config();out=root/s.OUT;f=pd.read_csv(out/'unit53_analytical_dataset.csv',dtype={'village_id':str,'district_id':str});quality=s.read(root,'supplementary_data_quality.json');city=s.read(root,'city_reference_statistics.json')
    a=pd.read_csv(out/'primary_model_descriptive_statistics.csv');p=pd.read_csv(out/'primary_model_pairwise_effect_sizes.csv');b=pd.read_csv(out/'comparison_model_descriptive_statistics.csv');bp=pd.read_csv(out/'comparison_model_pairwise_effect_sizes.csv');gb=pd.read_csv(out/'zoning_group_identification_bounds.csv');pb=pd.read_csv(out/'zoning_pairwise_identification_bounds.csv');figures=[]
    def finish(fig,num,name,title,types,note='等里描述；保留全部有效值及極端值。無 iid p 值、CI 或因果推論。'):
        if only is not None and num not in only:
            plt.close(fig);return
        fig.suptitle(title,fontsize=15,fontweight='bold');fig.text(.01,.012,note,fontsize=9,ha='left');fig.tight_layout(rect=[0,.045,1,.94])
        for t in fig.findobj(match=Text):t.set_text(t.get_text().replace('\u2212','-'))
        file=f'{num:02d}-{name}.png';fig.savefig(out/file,dpi=150,facecolor='white');plt.close(fig);figures.append({'file':file,'title':title,'required_types':types,'sha256':s.gate.sha(out/file)})
    def boxes(ax,v):
        values=[f.loc[f['eligible_'+v]&f.primary_label.eq(k),v].to_numpy()*s.MULT[v] for k in range(3)];d=ax.boxplot(values,patch_artist=True,showmeans=True,meanprops={'marker':'D','markerfacecolor':'black','markersize':4},flierprops={'markersize':2,'alpha':.6})
        for patch,c in zip(d['boxes'],COLORS):patch.set_facecolor(c);patch.set_alpha(.5)
        ax.set_xticks([1,2,3],[f'C{k}\nn={len(x)}' for k,x in enumerate(values)]);ax.set_title(s.ZH[v]);ax.set_ylabel(s.UNIT[v]);ax.grid(axis='y',alpha=.2)
    fig,ax=plt.subplots(figsize=(13,6));y=np.arange(10);valid=np.array([quality[v]['eligible_n'] for v in s.V]);zeros=np.array([quality[v]['zero_n'] for v in s.V]);ax.barh(y,valid-zeros,label='有效非零',color=COLORS[0]);ax.barh(y,zeros,left=valid-zeros,label='觀測零',color='#a6cbda');ax.barh(y,456-valid,left=valid,label='缺失/無資格',color='#aaa');ax.set_yticks(y,[s.ZH[v] for v in s.V]);ax.invert_yaxis();ax.set_xlim(0,500)
    for i,v in enumerate(s.V):ax.text(460,i,f'{valid[i]} / 456',va='center',fontsize=9)
    ax.legend(loc='lower right');ax.set_xlabel('行政里數；分區觀測零不代表確認不存在')
    finish(fig,1,'data-quality','十項補充變數：路寬缺失3里，其餘完整；零值完整保留',[1])
    fig,axs=plt.subplots(1,3,figsize=(15,5))
    for ax,v,title in zip(axs,['identified_zoning_coverage_share','uncertain_union_share','annotated_road_width_sample_count'],['分區辨識覆蓋率','不確定聯集比例','路寬有效註記樣本數']):
        vals=[f.loc[f.primary_label.eq(k),v].to_numpy()*(1 if 'count' in v else 100) for k in range(3)];ax.boxplot(vals,showmeans=True,flierprops={'markersize':2});ax.set_xticks([1,2,3],['C0','C1','C2']);ax.set_title(title);ax.set_ylabel('樣本數' if 'count' in v else '%')
    finish(fig,2,'coverage-and-samples','資料涵蓋不同：不以覆蓋率刪里，路寬樣本非全部道路',[2],note='不確定面積為既有幾何聯集，不能把重疊的來源品質面積相加。所有涵蓋診斷均不作權重。')
    fig,axs=plt.subplots(2,3,figsize=(15,9))
    for ax,v in zip(axs.flat,s.Z):boxes(ax,v)
    axs.flat[-1].axis('off');axs.flat[-1].text(.02,.8,'分母=完整固定里面積\n非已識別面積\n五項不重正規化\n零值非確認無該類分區\n都市計畫分區非實際土地活動',va='top',fontsize=13)
    finish(fig,3,'observed-zoning-profiles','五項分區觀測比例：群內異質與觀測零值保留',[3])
    fig,axs=plt.subplots(1,5,figsize=(18,6))
    for ax,v in zip(axs,s.Z):
        sub=gb.loc[gb.model_role.eq('primary')&gb.variable.eq(v)]
        for row in sub.to_dict('records'):
            k=row['cluster'];ax.plot([100*row['lower_bound'],100*row['upper_bound']],[k,k],color=COLORS[k],lw=5,alpha=.6);ax.scatter(100*row['observed_mean'],k,color=COLORS[k],s=40,zorder=4)
        ax.set_title(s.ZH[v].replace('觀測比例',''));ax.set_yticks([0,1,2],['C0','C1','C2']);ax.set_xlim(0,100);ax.set_ylim(-.5,2.5);ax.set_xlabel('完整里面積 %')
    finish(fig,4,'group-identification-bounds','群平均 identification bounds：圓點是觀測平均，線段不是 CI',[4],note='同一有效 L/U 樣本。L=I/A；U=min(1,L+Q/A)。依原辨識/幾何假設，非真實土地使用保證；各類上界不可同時實現。')
    fig,axs=plt.subplots(1,2,figsize=(17,9),gridspec_kw={'width_ratios':[2,1]})
    for ax,role in zip(axs,['primary','comparison']):
        sub=pb.loc[pb.model_role.eq(role)].reset_index(drop=True)
        for i,row in sub.iterrows():ax.plot([row.lower_bound*100,row.upper_bound*100],[i,i],color=COLORS[i%3],lw=3);ax.scatter(row.observed_difference*100,i,color='black',s=18,zorder=4)
        ax.axvline(0,color='black',ls='--');ax.set_yticks(range(len(sub)),[s.ZH[r.variable].replace('分區觀測比例','')+' '+r.comparison for r in sub.itertuples()]);ax.invert_yaxis();ax.set_xlabel('前群-後群 pp；點=觀測差');ax.set_title('M03完整15組' if role=='primary' else 'M04高1-低0完整5組');ax.grid(axis='x',alpha=.2)
    finish(fig,5,'pair-identification-bounds','差異 identification bounds 全部包含0，觀測差方向未被辨識',[5],note='界限=mean L_g-mean U_h 至 mean U_g-mean L_h；不是 CI、不作中點估計或 bounds SMD。包含零不等於證明兩群相同。')
    fig,axs=plt.subplots(1,2,figsize=(12,6))
    for ax,v in zip(axs,s.T[:2]):boxes(ax,v)
    finish(fig,6,'signals-and-crosswalks','號誌位置與行穿面積：差異有限，不能當交通流量或風險',[6,7],note='號誌檔名20230706/資源2025-07-15，觀測日未確認；行穿封裝2024-07-12/資源2026-03-19。')
    fig,axs=plt.subplots(1,2,figsize=(12,6));boxes(axs[0],s.T[2]);counts=[int(f.loc[f.primary_label.eq(k),'eligible_'+s.T[2]].sum()) for k in range(3)];axs[1].bar(range(3),counts,color=COLORS);axs[1].set_xticks(range(3),['C0','C1','C2']);axs[1].set_title('有效路寬里數 / 原群里數')
    for k,n in enumerate(counts):axs[1].text(k,n,f'{n}/{[161,132,163][k]}',ha='center',va='bottom')
    finish(fig,7,'annotated-width','已註記道路寬度：三群中位皆8m，無樣本留 NA',[8],note='樣本按幾何/寬度去重及唯一中點歸里；不是全部道路平均。ZIP2023-12-28 / XML2021 / metadata2026-06-17。')
    fig,axs=plt.subplots(1,3,figsize=(17,6));boxes(axs[0],s.T[3]);boxes(axs[1],s.T[4]);none=f.observed_mrt_entrance_count.eq(0);axs[2].scatter(f.loc[none,'mrt_entrance_buffer_500m_ratio']*100,f.loc[none,'mrt_entrance_buffer_500m_crossborder_extra_area_m2']/f.loc[none,'fixed_village_area_m2']*100,s=14,alpha=.6);axs[2].set_xlabel('零出入口里：500m覆蓋 %');axs[2].set_ylabel('跨里出入口增加覆蓋 pp');axs[2].set_title(f'零出入口{none.sum()}里仍可被鄰里覆蓋')
    finish(fig,8,'MRT-current-supplement','捷運2026現況補充：出入口非站數，直線覆蓋非步行可達性',[9,10],note='來源快照2026-08-04，晚於事故研究期；保留原市界內外出入口聯集契約，未重建 buffer。')
    for num,vs,label in [(9,s.Z,'zoning'),(10,s.T,'facilities')]:
        fig,axs=plt.subplots(2,3,figsize=(15,9))
        for ax,v in zip(axs.flat,vs):
            for k in range(3):
                x=np.sort(f.loc[f['eligible_'+v]&f.primary_label.eq(k),v].to_numpy()*s.MULT[v]);ax.step(x,np.arange(1,len(x)+1)/len(x),where='post',color=COLORS[k],label=f'C{k} n={len(x)}')
            ax.set_title(s.ZH[v]);ax.set_xlabel(s.UNIT[v]);ax.set_ylim(0,1.02);ax.legend(fontsize=8)
        axs.flat[-1].axis('off');axs.flat[-1].text(.1,.8,'ECDF含全部有效值\n觀測零值保留\n無插補/截尾/覆蓋門檻刪里\n不同變數的有效N分開',va='top',fontsize=13)
        finish(fig,num,label+'-ECDF','完整 ECDF：'+('分區觀測組成' if label=='zoning' else '條件式補充設施'),[11])
    mat=p.pivot(index='variable',columns='comparison',values='signed_smd').loc[s.V,['0-1','0-2','1-2']].to_numpy();lim=max(abs(mat).max(),.1)
    fig,ax=plt.subplots(figsize=(10,9));im=ax.imshow(mat,cmap='RdBu_r',vmin=-lim,vmax=lim,aspect='auto');ax.set_yticks(range(10),[s.ZH[v] for v in s.V]);ax.set_xticks(range(3),['C0-C1','C0-C2','C1-C2'])
    for i in range(10):
        for j in range(3):ax.text(j,i,f'{mat[i,j]:+.3f}',ha='center',va='center',color='white' if abs(mat[i,j])>lim*.7 else 'black')
    fig.colorbar(im,ax=ax,label='Signed SMD；pooled SD ddof1')
    finish(fig,11,'complete-signed-SMD','完整30組比較：對稱零中心尺度，較小差異也全部呈現',[12])
    fig,axs=plt.subplots(1,2,figsize=(15,8));rows=bp.set_index('variable').loc[s.V];axs[0].barh(range(10),rows.signed_smd,color=[COLORS[1] if x>0 else COLORS[0] for x in rows.signed_smd]);axs[0].set_yticks(range(10),[s.ZH[v] for v in s.V]);axs[0].axvline(0,color='black');axs[0].set_xlabel('高原1-低原0 Signed SMD');axs[0].invert_yaxis()
    for i,(v,row) in enumerate(rows.iterrows()):axs[1].text(.02,1-(i+.6)/10,f'{s.ZH[v]}：差 {row.mean_difference*s.MULT[v]:+.3f} {s.UNIT[v]}；n={row.n_a}/{row.n_b}',fontsize=10)
    axs[1].axis('off');finish(fig,12,'M04-comparison','M04完整10組對照：分類目的不同，不用外部效果重選模型',[13],note='同一456里，與M03結果不獨立；路寬另依有效樣本；五項分區對照差異界限亦全部包含0。')
    geo=s.prior.geography(root);maps=geo.join(f.set_index('village_id').drop(columns=[c for c in geo.columns if c in f.columns],errors='ignore'),how='left',validate='one_to_one')
    def mapvar(ax,v,zoning=False):
        vals=maps[v]*s.MULT.get(v,100);lo=0;hi=float(vals.max());hi=hi if hi>0 else 1
        maps.assign(display=vals).plot(column='display',ax=ax,cmap='YlGnBu',vmin=lo,vmax=hi,legend=True,legend_kwds={'shrink':.65},edgecolor='#777',linewidth=.15,missing_kwds={'color':'#aaa','hatch':'xx'})
        zero=maps[v].eq(0)
        if zero.any():maps.loc[zero].plot(ax=ax,facecolor='none',edgecolor='#555',linewidth=.15,hatch='..')
        if zoning:
            low=~maps.coverage_ge_70
            if low.any():maps.loc[low].plot(ax=ax,facecolor='none',edgecolor='#888',linewidth=.15,hatch='///')
        ax.set_title(s.ZH.get(v,{'identified_zoning_coverage_share':'分區辨識覆蓋率','uncertain_union_share':'不確定聯集比例'}[v] if v not in s.ZH else v)+' ('+s.UNIT.get(v,'%')+')',fontsize=10);ax.set_axis_off();ax.set_aspect('equal')
    def groupmap(ax):
        maps.assign(c=pd.Categorical(maps.primary_label,categories=[0,1,2])).plot(column='c',ax=ax,color=None,cmap=matplotlib.colors.ListedColormap(COLORS),edgecolor='#777',linewidth=.15,legend=True);ax.set_title('原M03群0/1/2；456里');ax.set_axis_off()
    for num,vs,label,title,note in [(13,s.Z,'zoning-maps','五項分區觀測比例與原事故分類','2025-01說明/2026-04-09資源，法定生效年未確認；點紋=觀測零(非確認不存在)，斜線=既有覆蓋<70%診斷(不刪里)，灰叉=NA。'),(15,s.T,'facilities-maps','五項設施補充地圖：來源時點不同，非事故風險','號誌檔名20230706，行穿封裝2024-07-12，路寬ZIP2023-12-28，MRT快照2026-08-04；點紋=觀測零，灰叉=NA；非完整歷史暴露。')]:
        fig,axs=plt.subplots(2,3,figsize=(16,12))
        for ax,v in zip(axs.flat,vs):mapvar(ax,v,zoning=vs==s.Z)
        groupmap(axs.flat[-1]);finish(fig,num,label,title,[14],note='固定456里/12區/EPSG3826；'+note)
    fig,axs=plt.subplots(1,3,figsize=(15,8));mapvar(axs[0],'identified_zoning_coverage_share');mapvar(axs[1],'uncertain_union_share');groupmap(axs[2]);finish(fig,14,'coverage-maps','辨識品質的地理分布：未知面積不改成已確認無分區',[14],note='固定EPSG3826；分區Grade B工作幾何，原孔洞/微重疊保持；覆蓋率不是五類占比合計，品質聯集不可分項相加。')
    integrated=s.read(root,'integrated_external_cluster_profiles.json');oldcity=s.gate.read(root/s.P52/'city_reference_statistics.json');vs=s.prior.V+s.V;raw=[];scaled=[]
    for v in vs:
        d=oldcity[v] if v in s.prior.V else city[v];vals=[c['external_population_and_roads'][v]['mean'] if v in s.prior.V else c['supplementary_environment'][v]['mean'] for c in integrated['cards']];raw.append(vals);scaled.append([(x-d['mean'])/d['sd'] if d['sd'] else 0 for x in vals])
    scaled=np.asarray(scaled);limit=max(abs(scaled).max(),.1);fig,ax=plt.subplots(figsize=(12,12));im=ax.imshow(scaled,cmap='RdBu_r',vmin=-limit,vmax=limit,aspect='auto');labels=[s.prior.ZH[v]+' [核心]' for v in s.prior.V]+[s.ZH[v]+' [補充]' for v in s.V];ax.set_yticks(range(15),labels);ax.set_xticks(range(3),['C0','C1','C2']);ax.axhline(4.5,color='black',lw=2)
    for i,v in enumerate(vs):
        mult=s.prior.MULT[v] if v in s.prior.V else s.MULT[v]
        for k in range(3):ax.text(k,i,f'{raw[i][k]*mult:,.2f}',ha='center',va='center',fontsize=9,color='white' if abs(scaled[i,k])>limit*.7 else 'black')
    fig.colorbar(im,ax=ax,label='色彩=(群mean-全市mean)/全市SD；格內=原單位/百分比')
    finish(fig,16,'integrated-fifteen-profiles','十五項外部輪廓：核心與補充品質不同，原群名稱保持',[15],note='五項核心沿Unit5.2保存結果；外部全市SD僅用於展示，不重新擬合Scaler或分群。分區觀測差異方向在辨識界限下未確定。')
    evidence=s.read(root,'hypothesis_evidence_registry.json')['unit53_evidence'];fig,axs=plt.subplots(3,2,figsize=(17,12))
    for ax,row in zip(axs.flat,evidence):
        ax.axis('off');ax.set_title(row['hypothesis_id']+' '+row['short_title'],loc='left',fontweight='bold');ax.text(.02,.9,'\n\n'.join(textwrap.fill(t,width=45) for t in ['觀察：'+row['support'],'限制/反證：'+row['counter'],'後續：'+row['follow_up']]),va='top',fontsize=11)
    finish(fig,17,'hypothesis-evidence','原非方向性假說：觀察差異與反對證據同列',[16],note='H5-5留5.4，H5-6沿5.2；MRT僅補充探索；不事後改方向，不接受/拒絕H0，不自行核准Finding05。')
    cases=s.read(root,'representative_village_supplementary_profiles.json')['cases'];fig,axs=plt.subplots(1,2,figsize=(16,8),gridspec_kw={'width_ratios':[4,1]});data=np.array([[np.nan if c['supplementary'][v] is None else c['supplementary'][v] for v in s.V] for c in cases]);sc=(data-np.array([city[v]['mean'] for v in s.V]))/np.array([city[v]['sd'] for v in s.V]);mx=max(np.nanmax(abs(sc)),1);im=axs[0].imshow(sc,cmap='RdBu_r',vmin=-mx,vmax=mx,aspect='auto');axs[0].set_xticks(range(10),[s.ZH[v] for v in s.V],rotation=60,ha='right');axs[0].set_yticks(range(9),[c['case_type']+' '+c['village'] for c in cases])
    for i,c in enumerate(cases):
        for j,v in enumerate(s.V):axs[0].text(j,i,'NA' if not np.isfinite(data[i,j]) else f'{data[i,j]*s.MULT[v]:.2f}',ha='center',va='center',fontsize=7,color='white' if abs(sc[i,j])>.7*mx else 'black')
    axs[1].barh(range(9),[100*c['identified_coverage'] for c in cases],color=COLORS[0]);axs[1].set_yticks(range(9),[]);axs[1].invert_yaxis();axs[1].set_xlim(0,100);axs[1].set_xlabel('分區辨識覆蓋%');finish(fig,18,'fixed-village-cases','既定七里/九角色全部保留：案例不替代全群分布',[15],note='色彩用全市SD換算，文字用原單位/%；案例沿5.1順序，未依本次外部數值重選。')
    if only is not None:
        original=s.read(root,'figure_manifest.json')['figures'];replaced={x['file'] for x in figures};figures=[x for x in original if x['file'] not in replaced]+figures
    figures.sort(key=lambda x:x['file']);s.save(root,'figure_manifest.json',{'figures':figures,'count':len(figures),'required_types_covered':sorted({x for f in figures for x in f['required_types']}),'fixed_geography':True,'illustrative_results':False});return figures

if __name__=='__main__':print(len(make(Path(__file__).resolve().parents[1])),'actual figures')
