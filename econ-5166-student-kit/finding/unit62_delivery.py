"""Research figures, teacher-format Notebook and numerical Unit6.2 report.
Reads saved verified associations; no regression, optimizer or formal tests.
"""
import os,ast,sys,json,textwrap
from pathlib import Path
from unit62_control import *
temp=ROOT/'data/temp/unit62/mpl';temp.mkdir(parents=True,exist_ok=True);os.environ.setdefault('MPLCONFIGDIR',str(temp))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import nbformat
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
NB='finding/taipei_correlation_exploratory_association.ipynb';REPORT='report/taipei-correlation-exploratory-association-completion.md'
XN=['人口密度','高齡比例','幼年比例','道路密度','主要道路比例','號誌密度†','行穿面積比例†','註記路寬†','MRT500m‡','MRT入口密度‡','住宅分區§','商業分區§','工業分區§','教育分區§','公園綠地§']
YN=['早尖峰07–09','晚尖峰17–19','深夜22–06','週末','路口附近','追撞','側撞','人車代理','事故總數','受傷總人次','有效件均受傷','年均面積密度']
SHORT=dict(zip(XS+YS,XN+YN));SHORT.update({'mean_monthly_population':'平均月人口','osm_road_length_km':'道路線長(km)','fixed_village_area_km2':'固定面積(km²)'})
def label(v):return SHORT.get(v,v)
def display_value(d,v):return d[v]*100 if v in A8 or v in [CORE[1],CORE[2],CORE[4],FAC[1],FAC[3]]+LAND else d[v]
def unit(v):
    if v in A8 or v in [CORE[1],CORE[2],CORE[4],FAC[1],FAC[3]]+LAND:return '%'
    return {CORE[0]:'人/km²',CORE[3]:'km/km²',FAC[0]:'處/km²',FAC[2]:'m',FAC[4]:'處/km²',CS[0]:'件',CS[1]:'人次',CS[2]:'人次/有效事故',CS[3]:'件/年/km²'}.get(v,'原單位')
def figures():
    d=inputs();r=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');geo=pd.read_csv(OUT/'geographic_association_comparison.csv');manifest=[]
    def finish(fig,n,title,source):
        fig.suptitle(title,fontsize=15,y=.985);fig.text(.5,.012,'S0 2024–2025；等里／逐配對有效樣本；探索性描述，非條件模型／因果或顯著性證據',ha='center',fontsize=9);fig.tight_layout(rect=(0,.04,1,.95));p=OUT/f'{n:02d}-{source}.png';fig.savefig(p,dpi=150);plt.close(fig);manifest.append({'number':n,'path':p.relative_to(ROOT).as_posix(),'title':title,'sha256':sha(p),'input_sources':['primary_cross_dataset_correlations.csv','geographic_association_comparison.csv','original pinned pooledCSV' if n in [5,6,7,8] else source],'data_domain':'Actual Taipei descriptive research; no outcome regression','plot_pairs':'9 prespecified +12 bounded supplementary scatter pairs' if n in [7,8] else 'matrix / distribution / group / coefficient diagnostics'})
    def heat(ax,M,xnames,ynames,title,kind='correlation',annot=True):
        a=np.asarray(M,float);cmap=plt.get_cmap('RdBu_r' if kind=='correlation' else 'Blues').copy();cmap.set_bad('#ccc');im=ax.imshow(np.ma.masked_invalid(a),cmap=cmap,vmin=-1 if kind=='correlation' else None,vmax=1 if kind=='correlation' else None,aspect='auto');ax.set_xticks(range(len(xnames)),xnames,rotation=45,ha='right',fontsize=8);ax.set_yticks(range(len(ynames)),ynames,fontsize=9);ax.set_title(title,fontsize=11)
        if annot:
            for iy in range(a.shape[0]):
                for ix in range(a.shape[1]):ax.text(ix,iy,'NA' if not np.isfinite(a[iy,ix]) else (f'{a[iy,ix]:.2f}' if kind=='correlation' else f'{a[iy,ix]:.0f}'),ha='center',va='center',fontsize=7,color='white' if kind=='correlation' and abs(a[iy,ix])>.55 else 'black')
        return im
    for n,col,title in [(1,'pearson','Pearson：完整15×12配對'),(2,'spearman','Spearman：平均名次處理ties'),(3,'difference','Spearman − Pearson；同一±1色階'),(4,'N','逐配對有效行政里N；路寬453，其餘456')]:
        rr=r.assign(difference=r.spearman-r.pearson);M=rr.pivot(index='X',columns='Y',values=col).reindex(index=XS,columns=YS);fig,ax=plt.subplots(figsize=(15,9));im=heat(ax,M,YN,XN,title,'N' if col=='N' else 'correlation');fig.colorbar(im,ax=ax,label='Valid villages' if col=='N' else 'Coefficient / coefficient difference');finish(fig,n,title+ '；†補充 ‡晚期MRT §受限B2','matrix-'+col)
    fig,axs=plt.subplots(3,4,figsize=(15,11))
    for ax,v in zip(axs.flat,YS):ax.hist(display_value(d,v).dropna(),bins=25,color='#387d91',edgecolor='white');ax.set(title=label(v),xlabel=unit(v),ylabel='行政里數')
    finish(fig,5,'12項事故Outcomes完整分布：真零與極端觀測保留','outcome-distributions')
    fig,axs=plt.subplots(1,5,figsize=(17,4.5))
    for ax,v in zip(axs,CORE):ax.hist(display_value(d,v),bins=25,color='#507d72');ax.set(title=label(v),xlabel=unit(v),ylabel='行政里數')
    finish(fig,6,'五項核心環境分布；major大量零值形成ties','core-X-distributions')
    scat=read(OUT/'core_scatterplot_registry.json');scale=pd.read_csv(OUT/'shared_denominator_diagnostics.csv');dep=pd.read_csv(OUT/'accident_burden_dependence.csv')
    def scatter(ax,x,y,core=True):
        z=d[[x,y]+([x.removesuffix('_ratio')+'_denominator'] if y in A8 and False else [])].dropna();xx=display_value(z,x);yy=display_value(z,y);low=d.loc[z.index,y.removesuffix('_ratio')+'_denominator']<20 if y in A8 else np.zeros(len(z),bool)
        ax.scatter(xx,yy,c=np.where(low,'#b44b37','#347d91'),s=15,alpha=.52,linewidths=0);t=r.loc[r.X.eq(x)&r.Y.eq(y)]
        if not len(t):t=pd.concat([scale,dep]).loc[lambda f:(f.X.eq(x)&f.Y.eq(y))]
        a=t.iloc[0];ax.set_title(f"N={len(z)}; r={a.pearson:.3f}, ρ={a.spearman:.3f}",fontsize=9);ax.set(xlabel=f'{label(x)} ({unit(x)})',ylabel=f'{label(y)} ({unit(y)})');ax.tick_params(labelsize=8)
        if y in A8:ax.text(.02,.95,'紅：有效N<20',transform=ax.transAxes,va='top',fontsize=8)
    fig,axs=plt.subplots(3,3,figsize=(16,13))
    for ax,z in zip(axs.flat,scat['core']):scatter(ax,z['X'],z['Y'])
    finish(fig,7,'九個事前核心配對全數呈現：無迴歸線、無結果篩選','core-nine-scatters')
    fig,axs=plt.subplots(4,3,figsize=(16,16))
    for ax,z in zip(axs.flat,scat['supplementary']):scatter(ax,z['X'],z['Y'],False)
    finish(fig,8,'Exploratory diagnostic：固定5例＋方法差異排序7例；共12配對','supplementary-twelve')
    prof=pd.read_csv(OUT/'quantile_group_descriptive_profiles.csv');fig,axs=plt.subplots(3,3,figsize=(15,12))
    for ax,z in zip(axs.flat,scat['core']):
        q=prof.loc[prof.pair_id.eq(z['pair_id'])];mult=100 if z['Y'] in A8 else 1;positions=np.arange(len(q));median=q.Y_median*mult;ax.errorbar(positions,median,yerr=np.array([median-q.Y_P25*mult,q.Y_P75*mult-median]),fmt='o',capsize=4,label='Median / IQR');ax.scatter(positions,q.Y_mean*mult,marker='x',label='Mean');ax.set_xticks(positions,[f'G{i+1}\nN={n}' for i,n in enumerate(q.N)]);ax.set(title=f"{label(z['X'])} → {label(z['Y'])}",ylabel=unit(z['Y']));ax.legend(fontsize=7)
    finish(fig,9,'固定分位組描述；ties不拆分，major合併為342／114里兩組；IQR非CI','quantile-profiles')
    cg=geo.loc[geo.pair_id.isin([x['pair_id'] for x in scat['core']])].set_index('pair_id').loc[[x['pair_id'] for x in scat['core']]];names=[f"{label(z['X'])}×{label(z['Y'])}" for z in scat['core']];pos=np.arange(9);fig,ax=plt.subplots(figsize=(13,7))
    for off,col,lab in [(-.24,'full_r','全市'),(-.08,'within_r','區內去平均'),(.08,'between_equal_district_r','區間等區'),(.24,'between_villageN_weighted_r','區間按里數')]:ax.barh(pos+off,cg[col],.15,label=lab)
    ax.set_yticks(pos,names);ax.invert_yaxis();ax.set(xlim=(-1,1),xlabel='Pearson r；不同研究對象');ax.axvline(0,color='grey',lw=.7);ax.legend(ncol=4);finish(fig,10,'全市、區內與區間關聯不同；區內描述不等於REG-S3','geographic-comparison')
    de=pd.read_csv(OUT/'within_between_covariance_decomposition.csv').set_index('pair_id').loc[cg.index];fig,axs=plt.subplots(3,3,figsize=(14,10))
    for ax,(_,z),name in zip(axs.flat,de.iterrows(),names):ax.bar(['Total','Within','Between'],[z.cov_total_N,z.cov_within_N,z.cov_between_N],color=['#356b7c','#b97848','#708f62']);ax.axhline(0,color='grey',lw=.7);ax.set_title(name,fontsize=9);ax.set_ylabel('Covariance; denominator N')
    finish(fig,11,'Cov(T)=Cov(W)+Cov(B)；相關係數不能直接相加','covariance-decomposition')
    dd=pd.read_csv(OUT/'core_district_specific_correlations.csv');districts=sorted(dd.district.unique());M=dd.pivot(index='pair_id',columns='district',values='pearson').reindex(index=cg.index,columns=districts);fig,ax=plt.subplots(figsize=(15,7));im=heat(ax,M,districts,names,'各區有效N≥10且兩量變異非零；NA保留');fig.colorbar(im,ax=ax);finish(fig,12,'九核心配對×12區：個別區相關','district-core-profiles')
    ee=pd.read_csv(OUT/'environmental_variable_correlations.csv');fig,axs=plt.subplots(1,2,figsize=(22,10))
    for ax,col in zip(axs,['pearson','spearman']):
        M=np.eye(15)
        for z in ee.itertuples():i=XS.index(z.X);j=XS.index(z.Y);M[i,j]=M[j,i]=getattr(z,col)
        im=heat(ax,M,XN,XN,col,annot=True)
    fig.colorbar(im,ax=axs[-1],shrink=.6);finish(fig,13,'15項環境變數完整105不重複配對；受限角色保持','environment-correlations')
    vf=pd.read_csv(OUT/'vif_diagnostics.csv');fig,ax=plt.subplots(figsize=(12,5));pos=np.arange(5)
    for off,design in [(-.25,'REG-S2 full456'),(0,'REG-S3 full456'),(.25,'Within-district coreX VIF')]:
        vals=vf.loc[vf.design.eq(design)].set_index('variable').loc[CORE].VIF;ax.bar(pos+off,vals,.24,label=design)
    ax.axhline(5,color='grey',ls='--',label='VIF5診斷旗標');ax.set_xticks(pos,[label(x) for x in CORE]);ax.set(ylabel='VIF; X-only projections');ax.legend(fontsize=8);finish(fig,14,'核心VIF：全FE與區內VIF不同；不按門檻自動刪X','VIF')
    sc=pd.read_csv(OUT/'original_quantity_density_comparison.csv');fig,ax=plt.subplots(figsize=(11,5));pos=np.arange(4);ax.bar(pos-.16,sc.pearson,.32,label='Pearson');ax.bar(pos+.16,sc.spearman,.32,label='Spearman');ax.set_xticks(pos,['人口量×事故量','人口密度×事故密度','道路長×事故量','道路密度×事故密度']);ax.set(ylim=(-1,1),ylabel='Correlation');ax.axhline(0,color='grey');ax.legend();finish(fig,15,'原始量與密度：研究對象改變，差異不等於已證明分母偏誤','original-density-scale')
    chosen=[('mean_monthly_population',CS[0]),(CORE[0],CS[0]),(CORE[0],CS[3]),('fixed_village_area_km2',CORE[0]),('fixed_village_area_km2',CS[3])];fig,ax=plt.subplots(figsize=(12,5));allr=pd.concat([r,scale]);rr=[allr.loc[allr.X.eq(x)&allr.Y.eq(y)].iloc[0] for x,y in chosen];ax.barh(np.arange(5),[z.pearson for z in rr]);ax.set_yticks(np.arange(5),[f'{label(x)}×{label(y)}' for x,y in chosen]);ax.set(xlim=(-1,1),xlabel='Pearson r');ax.axvline(0,color='grey');finish(fig,16,'人口密度與事故量負向、與事故密度正向：共用面積須並列','population-scale')
    z=geo.loc[geo.X.eq(CORE[3])&geo.Y.isin([CS[0],CS[1],CS[3]])].set_index('Y').loc[[CS[0],CS[1],CS[3]]];fig,ax=plt.subplots(figsize=(10,4.5));pos=np.arange(3);ax.bar(pos-.18,z.full_r,.36,label='全市');ax.bar(pos+.18,z.within_r,.36,label='區內');ax.set_xticks(pos,[label(x) for x in z.index]);ax.set(ylim=(-1,1),ylabel='Pearson r');ax.legend();finish(fig,17,'道路密度與負擔：總量弱、面積集中較高；兩者共享A','road-burden')
    dep=pd.read_csv(OUT/'accident_burden_dependence.csv');M=np.eye(4)
    for z in dep.itertuples():i=CS.index(z.X);j=CS.index(z.Y);M[i,j]=M[j,i]=z.pearson
    fig,ax=plt.subplots(figsize=(8,6));im=heat(ax,M,[label(x) for x in CS],[label(x) for x in CS],'J=Nvalid×M；共來源／共分子／part-whole');fig.colorbar(im,ax=ax);finish(fig,18,'四項C負擔依賴：不是四份獨立驗證或傷勢嚴重度','burden-dependence')
    colors=['#4477aa','#ddaa33','#66aa77','#aa5577','#777777']
    def stackplot(ax,q,J,title,labels):
        bottom=np.zeros(len(q));xx=np.arange(len(q))
        for j in range(J):ax.bar(xx,q[f'component_{j}']*100,bottom=bottom,label=labels[j],color=colors[j]);bottom+=q[f'component_{j}'].to_numpy()*100
        ax.set_xticks(xx,[f'G{i+1}\nN={n}' for i,n in enumerate(q.N)]);ax.set(ylim=(0,100),ylabel='完整組成 (%)',title=title)
    t5=pd.read_csv(OUT/'t5_complete_composition_profiles.csv')
    for number,x in [(19,CORE[1]),(20,CORE[2])]:
        fig,axs=plt.subplots(1,2,figsize=(13,5.5))
        for ax,weight in zip(axs,['equal village','valid-accident denominator']):stackplot(ax,t5.loc[t5.X.eq(x)&t5.weighting.eq(weight)],5,weight,['06–09','09–17','17–19','19–22','22–06'])
        axs[-1].legend(ncol=5,fontsize=8,loc='upper center',bbox_to_anchor=(.5,1.20));finish(fig,number,f'{label(x)}四分位與完整T5：等里與有效事故加權，不是AME','T5-'+x)
    c4=pd.read_csv(OUT/'c4_complete_composition_profiles.csv');fig,axs=plt.subplots(3,2,figsize=(13,12))
    for i,x in enumerate([CORE[4],CORE[3],CORE[0]]):
        for j,weight in enumerate(['equal village','valid-accident denominator']):stackplot(axs[i,j],c4.loc[c4.X.eq(x)&c4.weighting.eq(weight)],4,label(x)+' / '+weight,['追撞','側撞','人車代理','Other valid'])
    axs[0,1].legend(ncol=4,fontsize=8,loc='upper center',bbox_to_anchor=(.5,1.25));finish(fig,21,'三項核心環境與完整C4；major因ties只有兩組，Other不拆分','C4-full-profiles')
    ww=pd.read_csv(OUT/'denominator_weighted_correlations.csv');fig,ax=plt.subplots(figsize=(8,6))
    for x in CORE:
        z=ww.loc[ww.X.eq(x)];ax.scatter(z.equal_r,z.weighted_r,label=label(x),s=36)
    ax.plot([-1,1],[-1,1],ls='--',color='grey');ax.set(xlim=(-1,1),ylim=(-1,1),xlabel='Equal-village Pearson',ylabel='Own valid-N weighted Pearson');ax.legend();finish(fig,22,'40組分母加權描述：權重改變研究對象，不是Grouped模型','weighted40')
    low=pd.read_csv(OUT/'low_denominator_diagnostics.csv');fig,ax=plt.subplots(figsize=(12,5));pos=np.arange(4)
    for off,threshold in [(-.25,1),(0,10),(.25,20)]:
        z=low.loc[low.threshold.eq(threshold)];ax.bar(pos+off,z.pearson,.24,label=f'N≥{threshold}')
    ax.set_xticks(pos,[f'{label(x)}×{label(y)}' for x,y,_ in COREPAIRS[:4]],rotation=10);ax.set(ylim=(-1,1),ylabel='Pearson r');ax.legend();finish(fig,23,'四核心單一比例之有限低分母診斷；主樣本不改','lowN')
    hh=pd.read_csv(OUT/'core_hypothesis_exploratory_evidence.csv');ss=hh.loc[hh.H.ne('H6-4')];fig,ax=plt.subplots(figsize=(13,7));pos=np.arange(9);ax.scatter(ss.pearson,pos,label='Pearson',s=50);ax.scatter(ss.spearman,pos,label='Spearman',s=45,marker='x');ax.scatter(ss.within_r,pos,label='區內Pearson',s=40,marker='s');ax.set_yticks(pos,[f'{z.H}: {label(z.X)}×{label(z.Y)}' for z in ss.itertuples()]);ax.set(xlim=(-1,1),xlabel='探索性係數；H6-4另見完整T5，無全域檢定');ax.invert_yaxis();ax.axvline(0,color='grey');ax.legend();finish(fig,24,'六H完整探索證據：九scalar配對＋兩個完整T5問題','hypothesis-evidence')
    sp=pd.DataFrame(read(OUT/'spatial_neighborhood_support.json')['support']);fig,axs=plt.subplots(1,2,figsize=(12,5))
    for name,z in sp.groupby('kernel'):axs[0].plot(z.cutoff_m,z.offdiagonal_weight_sum_median,marker='o',label=name);axs[1].plot(z.cutoff_m,z.isolated_share*100,marker='o',label=name)
    axs[0].set(xlabel='Cutoff(m)',ylabel='Median nonself weight sum');axs[1].set(xlabel='Cutoff(m)',ylabel='No nonself neighbor (%)');axs[0].legend();axs[1].legend();finish(fig,25,'代表點鄰域支持：1000m有23里無鄰居；核權重比鄰居數更有限','spatial-support')
    save('figure_manifest.json',{'figures':manifest,'count':len(manifest),'unique_raw_scatter_pairs':21,'core':9,'supplementary':12,'new_outcome_regression_lines':0,'source_data_SHA':PINS['data/processed/association/taipei_association_pooled.csv']});return manifest

def table(rows,cols=None):
    f=pd.DataFrame(rows)
    if cols:f=f[cols]
    def fmt(v):
        if isinstance(v,(float,np.floating)):return 'NA' if np.isnan(v) else f'{v:.6g}'
        if isinstance(v,(list,dict)):return json.dumps(clean(v),ensure_ascii=False).replace('|','／')
        return str(v).replace('|','／').replace('\n',' ')
    return '| '+' | '.join(f.columns)+' |\n| '+' | '.join(['---']*len(f.columns))+' |\n'+'\n'.join('| '+' | '.join(fmt(x) for x in row)+' |' for row in f.itertuples(index=False,name=None))+'\n'

def notebook():
    n=nbformat.v4.new_notebook();cells=[]
    def m(s):cells.append(nbformat.v4.new_markdown_cell(s))
    def c(s):ast.parse(s);cells.append(nbformat.v4.new_code_cell(s))
    m('''# Background

- **Author**: 詹明翰、謝子詮、曾翊涵；預定DA／DE／PM，個別人工工作待確認；Codex協助。
- **Created At**: 2026-12-01
- **Research Motivation and Context (why are we interested in the findings?)：** F+直接關聯研究之Unit6.2，正式核准原6H／11比較／7主要模型，僅執行探索。使用原[data/processed/association/taipei_association_pooled.csv](../data/processed/association/taipei_association_pooled.csv)，[資料文件](../data/processed/association/taipei_association_pooled_documentation.ipynb)，Annual僅查資格不展開關聯。原829欄資料不變，pairwise sample及原raw比例為主。
- **Main Findings and Takeaways：** 180配對全數可計，168組N456、路寬12組N453。主要道路與追撞r=.288，與路口r=−.140；道路密度與路口r=.405，但與事故總量r=.128／區內.050。人口密度與事故密度r=.401，人口數與事故數僅.033，尺度與共同面積必須並列。七主矩陣滿秩；不代表非線性模型必收斂。major大量零導致分位描述合併為342／114里兩組。
- **Future Direction：** Unit6.2完成即STOP，人工驗收後另授權6.3，先做17／51／68維有限人工壓力測試。未擬合真實事故Outcome模型、未檢定核心H、未核准Finding08。''')
    c('''from pathlib import Path
import json,sys,hashlib,importlib.metadata as metadata
import numpy as np,pandas as pd
from IPython.display import display,Image
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'data/processed/association').exists())
A=ROOT/'finding/assets/taipei_correlation_exploratory_association'
def j(n):return json.loads((A/n).read_text(encoding='utf8'))
def show(n,key=None,cols=None):
    z=j(n) if n.endswith('.json') else pd.read_csv(A/n)
    if key is not None:z=z[key]
    if isinstance(z,dict):z=[{'field':k,'value':v} for k,v in z.items()]
    f=pd.DataFrame(z);display(f if cols is None else f[cols])
def fig(number):
    f=next(z for z in j('figure_manifest.json')['figures'] if z['number']==number);p=ROOT/f['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'];display(Image(filename=str(p)))
pd.set_option('display.max_rows',1200);pd.set_option('display.max_columns',40);pd.set_option('display.max_colwidth',120)
display(pd.DataFrame([{'package':p,'version':metadata.version(p)} for p in ['numpy','pandas','scipy','matplotlib','statsmodels','nbformat','nbclient']]))''')
    c('''rel='data/processed/association/taipei_association_pooled.csv';pins=j('unit62_checkpoint.json')['fixed_input_SHA'];assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==pins[rel]
d=pd.read_csv(ROOT/rel,dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
reg=pd.read_csv(A/'exploratory_variable_registry.csv');used=list(reg.variable)+['village_id','district_name','population_district_code','mean_monthly_population','fixed_village_area_km2','osm_road_length_km','injuries_valid_accident_count','identified_zoning_coverage_share','uncertain_union_area_m2']
used+=list(reg.denominator[reg.denominator.isin(d.columns)])
used+=[v for v in d if v.startswith(('T5_','C4_')) and v.endswith(('_raw','_count','_n'))]
used=list(dict.fromkeys(used));print('Actual first10; pinned S0 pooled456x829; __MISSING__ isNA, not0');display(d[used].head(10))
protocol=A/'chapter6_association_protocol_approved_v1_0.json';assert hashlib.sha256(protocol.read_bytes()).hexdigest()==j('approved_protocol_binding.json')['sha256']''')
    c('''# All variables used in this Notebook, including controls, own denominators and components.
numeric=[];categorical=[]
for v in used:
    s=d[v]
    if pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s):
        q=s.quantile([.25,.5,.75],interpolation='linear');numeric.append({'variable':v,'N':int(s.notna().sum()),'missing':int(s.isna().sum()),'mean':s.mean(),'min':s.min(),'P25':q.loc[.25],'median':q.loc[.5],'P75':q.loc[.75],'max':s.max(),'SD_ddof1':s.std(ddof=1)})
    else:
        valid=s.notna().sum()
        for level,count in s.value_counts(dropna=True).head(10).items():categorical.append({'variable':v,'valid_N':valid,'missing':s.isna().sum(),'level':str(level),'count':count,'percent_all_valid':100*count/valid if valid else np.nan})
display(pd.DataFrame(numeric));display(pd.DataFrame(categorical));show('descriptive_statistics.csv')''')
    m('### The actual analysis starts below\n探索性觀測結果與正式事故Outcome迴歸分開。相關值無iid p／CI；VIF只有X投影。Notebook重開保存結果並核對SHA，不重跑已完成分析。')
    sections=[
    ('01 學生核准與凍結契約','unit61_final_student_review.json',None,[], '核准設計及本單元探索，不等於教師／全組驗收或6.3–6.5執行授權。原proposal與全部舊Pending保留。'),
    ('02 固定資料與樣本','execution_readiness.json',None,[], 'S0 pooled456×829；pairwise有效N，不全域complete case。原分子分母、死亡／R20、B2及缺失保留。'),
    ('03 變數與測量','exploratory_variable_registry.csv',None,[], 'B2為已辨識類別面積／完整固定里域，不除已辨識總量。TL10原時間×地點，與碰撞有效旗標本次恰重合；未改定義。'),
    ('04 全部分布與品質','descriptive_statistics.csv',None,[5,6], 'SD ddof1／linear quantile／P1–P99與極端旗標；只揭露不剔除／Winsorize。'),
    ('05 Pearson完整180配對','primary_cross_dataset_correlations.csv',None,[1], '每里等權，逐配對有效；NA須保留理由。180均可計，width12組N453，其餘N456。'),
    ('06 Spearman與ties','spearman_correlation_matrix.csv',None,[2], '平均名次；major與B2零值多。Spearman單調描述不排除U型或區域異質。'),
    ('07 方法差異與有效樣本','pearson_spearman_diagnostics.csv',None,[3,4], '事前abs(rho−r)≥.15旗標共6組；不據此選假說或換主規格。'),
    ('08 九核心散布圖','core_scatterplot_registry.json','core',[7], '全部九組產出，不因效果弱而省略；紅點為該比例有效事故N<20。無迴歸線／預測。'),
    ('09 有限補充散布圖','core_scatterplot_registry.json','supplementary',[8], '固定5例及差異排序7例，合計12；Exploratory diagnostic。未篩選高相關作唯一故事。'),
    ('10 分位組非參數描述','quantile_group_descriptive_profiles.csv',None,[9], 'linear quartile、重複切點合併、ties不拆。major原75%切點.135074，下三分位併為342里、另114里；圖G1/G2不是每組25%。IQR不是CI。'),
    ('11 全市與行政區內','geographic_association_comparison.csv',None,[10], '各配對共同有效樣本內去區平均；rank先作全樣本平均名次再去平均，不是平均12區rho，也非控制核心5X之REG-S3。'),
    ('12 區間等權與按里數','between_district_correlations.csv',None,[], '12區均數等區權與各區有效里數權重不同；無12獨立樣本顯著性檢定。'),
    ('13 共變異數分解','within_between_covariance_decomposition.csv',None,[11], '共同分母N，CovT=CovW+CovB；r不可相加、近零或反向成分不報解釋百分比。'),
    ('14 個別區核心關聯','core_district_specific_correlations.csv',None,[12], '各區N≥10且變異非零才展示，未達保留NA；全市樣本不受此門檻篩選。'),
    ('15 環境共線配對','environmental_variable_correlations.csv',None,[13], '完整105不重複環境配對；B2／MRT受限，不全塞進主模型。'),
    ('16 VIF與設計矩陣','vif_diagnostics.csv',None,[14], '39次X-only投影，不含事故Outcome。REG-S2、S3、within、S4 matched與自由logA各自診斷；VIF5／10是旗標不是自動刪除規則。'),
    ('17 原始量與共同面積','shared_denominator_diagnostics.csv',None,[15,16,17], '人口量×事故量r=.033 vs密度×密度.401；道路長×事故量.455 vs道路密度×事故密度.712。尺度改變目標，共同1/A不能只靠係數差便證明偏誤。'),
    ('18 事故負擔依賴','accident_burden_dependence.csv',None,[18], 'J=Nvalid×M；事故量、受傷量、件均與密度非四個獨立驗證，亦非嚴重度或風險。'),
    ('19 高齡與完整T5','t5_complete_composition_profiles.csv',None,[19], '全五類與相同X邊界，等里及有效事故分母加權分開；Q4相對Q1晨間低約2.86pp、深夜高約2.17pp，非條件效果。'),
    ('20 幼年與完整T5','composition_component_correlations.csv',None,[20], '幼年Q4相對Q1深夜低約2.13pp，晨間差僅約.09pp；不能只挑單成分代替原T5聯合假說。45組成分描述全部留存。'),
    ('21 完整C4','c4_complete_composition_profiles.csv',None,[21], 'major／道路密度／人口密度之完整四類，等里與trial分母加權並列；Other不拆、未知15不放Other。'),
    ('22 低分母與權重','denominator_weighted_correlations.csv',None,[22,23], '40組核心X×A8 ownN加權Pearson，無weightedSpearman。四核心單比例N≥10／20及年齡T5固定分位低N描述，不換主樣本。'),
    ('23 測量與年度資格','annual_alternative_data_readiness.json',None,[25], 'B2不做新覆蓋門檻搜尋；MRT2026晚於事故期。年度／S1–S3／R20只查資格，未新增年度相關矩陣。1000m代表點有23里無非自身鄰居，Wendland有效權重支持有限，保留核准候選供人工審查。'),
    ('24 六H探索證據','core_hypothesis_exploratory_evidence.csv',None,[24], '原六H／11限制／7主模型不改；這是未調整的研究線索，未正式接受／拒絕任何H。'),
    ('25 TrackA／B與候選','exploratory_finding_candidates.json','candidates',[], '既有群差與連續相關為不同estimand、共用來源。支持與弱／不一致結果均保留；不編號或核准Finding08。'),
    ('26 Unit6.3資料與方法資格','primary_model_sample_eligibility.csv',None,[], '七主＋C4補充矩陣滿秩；fractional17、T5共68、C4共51、自由面積count18。滿秩不保證MLE存在／收斂；高維人工測試與6.3仍未授權。'),
    ('27 獨立核對與人工交接','unit62_independent_verification.json',None,[], '另式np.corrcoef、pandas平均rank、顯式區塊／np.cov、inverse correlation VIF，不重叫同Helper當獨立實證驗證。15人工診斷／19負向授權；交付即STOP。')]
    for title,file,key,images,prose in sections:
        m('## '+title+'\n\n'+prose)
        extra="\nshow('low_denominator_diagnostics.csv')\nshow('T5_low_denominator_summary.csv')\nshow('T5_geographic_component_diagnostics.csv')" if title.startswith('22 ') else ("\nshow('alternative_data_eligibility.csv')" if title.startswith('23 ') else '')
        c(f'show({file!r}, {key!r})'+extra+''.join(f'\nfig({i})' for i in images))
    m('## 研究限制與可恢復性\n\n固定456里有限期間觀測，非隨機抽樣里或獨立事件；空間相依、共同面積與組成、來源年份／測量不完整、低分母及先前探索接觸均限制推論。原進度正式71%，技術完成不自動變74%；須學生驗收。新契約只核准本單元探索，不准6.3–6.5模型執行。所有數值與來源SHA詳資產清冊，無Git寫入。')
    n.cells=cells;n.metadata={'kernelspec':{'name':'dssi-urban-crash','display_name':'DSSI Urban Crash','language':'python'},'language_info':{'name':'python'},'Unit62':{'review_only_saved_results':True,'accident_model_fits':0,'formal_tests':0,'STOP':True}}
    for cell in cells:
        if cell.cell_type=='code':assert not any(isinstance(z,ast.Call) and isinstance(z.func,ast.Attribute) and z.func.attr in ['fit','fit_predict','corr','corrcoef','pearsonr','spearmanr','lstsq'] for z in ast.walk(ast.parse(cell.source)))
    nbformat.write(n,ROOT/NB);save('notebook_build_metadata.json',{'path':NB,'code_cells':sum(c.cell_type=='code' for c in cells),'research_sections':28,'figures':25,'review_fits_or_correlations_recalculated':0,'clean_execution':'Pending'})

def report():
    r=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');h=pd.read_csv(OUT/'core_hypothesis_exploratory_evidence.csv');geo=pd.read_csv(OUT/'geographic_association_comparison.csv');vif=pd.read_csv(OUT/'vif_diagnostics.csv');desc=pd.read_csv(OUT/'descriptive_statistics.csv');models=pd.read_csv(OUT/'primary_model_sample_eligibility.csv');t5=pd.read_csv(OUT/'t5_complete_composition_profiles.csv');c4=pd.read_csv(OUT/'c4_complete_composition_profiles.csv');low=pd.read_csv(OUT/'low_denominator_diagnostics.csv');wt=pd.read_csv(OUT/'denominator_weighted_correlations.csv');ind=read(OUT/'unit62_independent_verification.json');figs=read(OUT/'figure_manifest.json')['figures'];mats=read(OUT/'design_matrix_diagnostics.json')['unique_designs'];receipt=read(OUT/'notebook_execution_analysis.json') if (OUT/'notebook_execution_analysis.json').exists() else {'clean_execution':'Pending'}
    get=lambda x,y:r.loc[r.X.eq(x)&r.Y.eq(y)].iloc[0]
    top=r.assign(abs_pearson=r.pearson.abs()).sort_values(['X_role','abs_pearson'],ascending=[True,False]).groupby('X_role',sort=False).head(5)
    qtables=[]
    for z in h.loc[h.H.ne('H6-4')].itertuples():
        w=wt.loc[wt.X.eq(z.X)&wt.Y.eq(z.Y)];ll=low.loc[low.X.eq(z.X)&low.Y.eq(z.Y)];qtables.append({'X':z.X,'Y':z.Y,'main_r':z.pearson,'weighted_r':w.weighted_r.iloc[0] if len(w) else np.nan,'N10_r':ll.loc[ll.threshold.eq(10),'pearson'].iloc[0] if len(ll) else np.nan,'N20_r':ll.loc[ll.threshold.eq(20),'pearson'].iloc[0] if len(ll) else np.nan,'meaning':'ownN weighting / restricted-sample target; NA=not planned for this count outcome'})
    parts=['# Unit 6.2 — Correlation & Exploratory Association Completion Report\n\n2026-12-01；繁體中文；Mode A；**本地技術完成、等待學生驗收；立即STOP，不開始Unit6.3。**\n',
    '''## A. Executive Summary

**完成全部180組主要環境×事故配對、105組環境配對、45組完整組成成分及40組分母加權描述。180組全部有效；168組N=456，路寬12組N=453。** 原六H／11主要限制／七主模型不改。這是尚未控制其餘都市環境因素的觀測關聯；無iid p／CI、核心Wald／Holm或事故Outcome迴歸。

最值得後續研究的線索如下，均非因果或正式H檢定：

1. **道路量與道路密度回答不同問題。** 道路密度×路口比例r=.404637／rho=.332971，區內r=.448831；道路密度×事故總量僅r=.128316，區內降至.049561。主要道路比例×事故／受傷總量則r=.416254／.432523，區內.385122／.400575。不能把全部道路指標視為相同。
2. **人口密度與空間集中呈正相關，與事故總量呈負相關。** 人口密度×事故面積密度r=.400875／rho=.531266，區內r=.317958；人口密度×事故數r=−.318430。原人口數×事故數只有r=.033212。道路密度×事故密度r=.711695，但共用1/A。尺度改變估計目標，共同分母是重要限制，係數差本身不能證明偏誤來源。
3. **事故組成的核心配對並非全部同方向。** major×追撞r=.288066／rho=.332298、區內.254962；major×路口r=−.139794／rho=−.160293、區內−.191483。人口密度×人車代理r=.260302／rho=.303919，區內.279417。完整保留弱與反向結果，未因探索改H。
4. **年齡與T5有完整輪廓差，並非每時段都變。** 高齡Q4相對Q1，晨間06–09約−2.859pp、日間約+2.931pp、深夜約+2.166pp。幼年Q4相對Q1深夜約−2.133pp，晨間僅約+.094pp。等里與事故加權、N≥10／20結果均保存；未以單一成分替代完整T5問題。
5. **資料支持基本設計，但不保證正式模型可靠。** 核心REG-S2 VIF最大2.074、REG-S3最大2.979；含自由logA設計最大5.178，屬需留意而非自動刪X。七主模型全N456、滿秩；fractional17、T5共68參數，自由面積count18。C4補充51參數。需另授權6.3並先做有限高維人工測試。

1000m代表點有23里（5.04%）無非自身鄰居；Wendland非對角權重和中位1.150，207里小於1。鄰居數中位11不能等同有效權重支持；保留已核准1000m候選，明列有限支持，正式空間推論仍須人工判斷，不按相關效果換bandwidth。沒有發現要求自動修改原H／REG-S3的rank／分母／類別阻礙。

Unit6.1與條件式統計契約已依本次明示採用；四NB2暫緩，175歷史計畫保持、活躍上限171，原84LODO及63cov-only不變。**39次X-only VIF投影，真實事故Outcome fit0、核心正式檢定0、其他分群0、研究變數新增／刪除0、Finding08核准0、Git寫入0。** 正式規劃進度71%，74%須Unit6.2學生驗收後，技術完成不自動更新。
''',
    '## B. 實際數值摘要\n\n### 表1 — Analysis Data Readiness\n\n'+table([{'dataset':'Pooled S0','rows':456,'columns':829,'validity':'pairwise456; width453','sha':PINS['data/processed/association/taipei_association_pooled.csv']},{'dataset':'Annual S0','rows':912,'columns':829,'validity':'availability only;2025oneN0 retained','sha':PINS['data/processed/association/taipei_association_annual.csv']}]),
    '### 表2 — Core Variable Descriptive Statistics（原儲存單位fraction，非百分比）\n\n'+table(desc,['variable','N','mean','sd_ddof1','P50','P25','P75','missing']),
    '### 表3 — Complete Cross-dataset Correlation Matrices\n\n原順序15X×12Y，正負皆同尺度；欄名依原Registry。完整N表另存。\n']
    for col,title in [('pearson','Pearson'),('spearman','Spearman')]:parts.append('\n**'+title+'**\n\n'+table(r.pivot(index='X',columns='Y',values=col).reindex(index=XS,columns=YS).reset_index()))
    parts += ['### 表4 — Stronger Descriptive Associations（角色內按abs Pearson整理，非研究重要性排名）\n\n'+table(top,['X','Y','pearson','spearman','N','quality']),
    '### 表5 — Core Hypothesis Exploratory Evidence\n\n'+table(h,['H','X','Y','N','pearson','spearman','within_r','weighted_r','N20_r','status']),
    '\nH6-4已包含在45組成分配對的十組全市／區內診斷；不能合併成虛構單一組成相關或全域檢定。\n\n'+table(pd.read_csv(OUT/'T5_geographic_component_diagnostics.csv'),['X','Y','N','full_r','within_r']),
    '### 表6 — Geographic Comparison（九個事前scalar核心配對）\n\n'+table(geo.loc[geo.pair_id.isin([z['pair_id'] for z in read(OUT/'core_scatterplot_registry.json')['core']])],['X','Y','full_r','within_r','between_equal_district_r','between_villageN_weighted_r','district_adjusted_rank_association','N']),
    '''共變異數用一致N分母逐180配對核對CovT=CovW+CovB；不得rT=rW+rB。全部全市／區內方向改變與近零係數分開登錄，本次沒有兩端|r|皆≥.1的反向案例。區間只12區，等區與按里數權重不同；不能把demeaning視為已調整核心5X或因果混淆控制。

### 表7 — VIF and Design Diagnostics

'''+table(vif,['design','variable','N','VIF','within_VIF','flag_ge5','flag_ge10']),
    '\n原始量綱／展示增量／連續變數zscore後condition分開；截距與district dummy保持。\n\n'+table(mats,['design','N','columns','rank','condition_original_units','condition_reporting_increment_scale','condition_continuous_zscore']),
    '### 表8 — Common Denominator Diagnostics\n\n'+table(pd.read_csv(OUT/'shared_denominator_diagnostics.csv'),['X','Y','N','pearson','spearman']),
    '### 表9 — T5 Complete Composition（fraction；等里及分母加權分開）\n\n'+table(t5,['X','group','N','lower','upper','weighting','effective_accidents','component_0','component_1','component_2','component_3','component_4']),
    '五欄依序06–09／09–17／17–19／19–22／22–06，長3/8/2/3/8h；A8早尖峰07–09不同。完整向量和1，事故比例不是每小時事故強度或通勤目的。低N版本另表以原X邊界篩選，未重新選分組。\n',
    '### 表10 — C4 Complete Composition（fraction）\n\n'+table(c4,['X','group','N','lower','upper','weighting','effective_accidents','component_0','component_1','component_2','component_3']),
    '四欄追撞／側撞／人車代理／Other valid。major大量零造成重複四分位切點，因此實際僅兩組342／114里；CSV的Q1/Q2只是合併後順序，非每組25%，圖用G1/G2。Other保留所有原已知有效類，未知15不放Other；未建新碰撞類別。\n',
    '### 表11 — Weighting and Low-denominator Sensitivity\n\n'+table(qtables),
    '\n完整T5的固定主分位邊界低分母描述；最大差為每個分組／成分的最大絕對pp改變，不是正式模型敏感度。\n\n'+table(pd.read_csv(OUT/'T5_low_denominator_summary.csv')),
    '### 表12 — Model Readiness（七主要＋C4補充；尚未擬合）\n\n'+table(models,['model_id','role','eligible_N','design_rank','design_columns','parameters','composition_categories_present','readiness']),
    '### 表13 — Exploratory Finding Candidates（未編正式Finding號）\n\n'+table(read(OUT/'exploratory_finding_candidates.json')['candidates'],['candidate_id','title','evidence','counterevidence','limitation','next','approved']),
    '### 表14 — Required Method Amendments\n\n'+table([{'issue':'資料／rank／必要分母／完整類別','affected':'sevenprimary+C4supp','blocking':'未發現要求改設計的阻礙','response':'保留原H與REG-S3；高維壓力測試留6.3','human_approval':'6.3另授權'},{'issue':'Wendland1000代表點有限有效權重','affected':'future spatial inference','blocking':'不阻斷本次探索；正式推論條件未由鄰居數保證','response':'保存23孤立／207低權重等診斷；保留核准候選，不自動換頻寬','human_approval':'需審閱空間推論支持度'},{'issue':'原nested model metadata舊approved=False','affected':'carried-forward provenance flags','blocking':'非方法變更','response':'新top-level學生核准與有限修訂為現行設計，6.3–6.5執行仍False；原SHA不改','human_approval':'本次明示設計已核准'}]),
    '### 表15 — Final Execution Status\n\n'+table([{'status':'U61學生驗收／Chapter6統計契約','result':'Approved; professor/team unconfirmed'},{'status':'H家族／主要限制／主模型','result':'6 /11 /7；修改0'},{'status':'主要180／有效180／環境105','result':'全部完成；primary168×456+12×453'},{'status':'組成成分／weightedPearson','result':'45 /40；非新增正式H'},{'status':'X-only投影／事故Outcome fit','result':'39 /0'},{'status':'正式Wald／Holm／AME／殘差','result':'0 /0 /0 /0'},{'status':'新增分群／原模型refit／新研究變數／刪除','result':'0 /0 /0 /0'},{'status':'新正式Finding／6.3–6.5授權','result':'0 /False'},{'status':'規劃進度','result':'正式71%；待學生驗收後可74%'},{'status':'Git寫入／人工作業','result':'0 /Pending review; individual manual work unconfirmed'}]),
    '''## C. 研究解釋與反證

本次都市環境與事故形態的線索具有面向差別。major與追撞的中弱單調關聯、與路口負向關聯，呼應原M03高追撞／低路口的部分群平均輪廓，但個別變數相關不是群差，也不是獨立驗證。道路密度與路口的區內關聯仍約.449，反之道路密度與事故／受傷總量區內只約.050／.054；保留弱結果，不以較大的密度相關替換原負擔問題。人口密度×人車代理的trial加權r=.376940，比等里.260302高，權重是在回答較多有效事故紀錄的地區，不是逆變異權重或正式Grouped結果。

人口與道路之「量」與「密度」必須同頁呈現。面積與道路線長r=.727063、rho=.889264；面積與道路密度r=−.533349、與事故密度r=−.368719。人口密度與事故密度共同1/A、與總事故共享分母／分子的交錯，足以要求後續自由面積與offset各守其研究目標，不能據此宣稱已辨識機械偏誤或面積因果作用。J=Nvalid×M以有效事故44,211而非全部44,212核對，事故與傷者同來源及衍生依賴不等於四次驗證。

年齡分組呈現完整T5而非單一「通勤型」。較高高齡比組晨間較低、日間／深夜較高；較高幼年比組深夜較低，但晨間端點差很小。各組114里，完整五類與trial加權均保存。這些未調整的分位描述不是局部AME、模型預測或新固定行政里分類；closure也使成分互相關相依。後續原T5兩個年齡的全4係數限制仍是原問題，未因某成分較明顯而替換。

6組Pearson／Spearman差≥.15者涉及號誌×事故／受傷、路寬×事故／受傷、商業觀測分區×事故／受傷；完整180皆保留，額外7圖依預先差異規則、另5固定品質／尺度例，不只選高r。所有極端原里保留，沒有Winsorize或結果導向刪樣；P1/P99、IQR旗標、紅色低N點、rank對照與有限N10/20表揭露敏感性。這些檢查不能證明任何極端里皆無影響。

B2五觀測比例實為已辨識類別面積／完整固定里域，分母不是已辨識總量。未知面積及原L/U保留，60配對均標Measurement-limited；未計覆蓋門檻相關搜索，未將group差異界限當相關界限。號誌為觀測位置不是完整路口，行穿為面積不是行人流，路寬僅註記且缺3里；MRT2026晚於事故期，相關只能描述後期設施現況與既往事故的空間共同分布。

核心滿秩及中等VIF不是正式非線性模型存在／收斂的證據。自由logA增加一參數、VIF約5.178需注意，但沒有授權按VIF刪變數。Wendland1000代表點的有效非自身支持遠少於中位11個鄰居，23里無鄰居、207里非對角權重和<1，須人工審閱正式空間過程推論的合理性。此次保持原已核准候選，不根據相關大小選頻寬；未計正式殘差、CI、p或Holm。

原Finding05/06、完整分群與原模型值保持；有限TrackA/B比較另JSON列原群1事故mean128.431818／傷者mean172.621212及等里／聚合密度排序差。群平均差與連續關聯的研究對象不同，共用資料不代表獨立證據；Chapter7才正式整合。四個E62候選均未核准、未編Finding08；原Findings01–07核准範圍不變。

## D. 技術交付、驗收與停止

''',
    table([receipt]),
    f'''正式[Notebook](../{NB})遵教師Background欄位順序、套件、原處理資料實際前十筆、全部使用變數摘要及The actual analysis starts below。28研究章節，25PNG涵蓋24要求家族及鄰域支持；scatter僅9核心＋12補充獨特配對。數值／圖表都來自實際已保存結果，乾淨review不重算分析、不fit；無HTML或新環境。

獨立核對共{ind['count']}項，另15人工診斷案例及19授權拒絕（已包含於核對總數）。實證核對用不同np.corrcoef、pandas平均rank、區塊loop、np.cov、加權np.average及相關矩陣逆對角VIF；不重叫同分析Helper自證。X-only39次投影依設計／樣本去重，七個unique設計；不將它們計成事故Outcome迴歸。原Validator保留、3,033斷言通過後只因合法新提交觸發舊Git guard。

2,116起始前序檔與689歷史expected保護；U61manifest177筆及指定proposal／manifest／原資料SHA逐項核對，PROJECT唯一允許更新前序檔。原觀測baseline未替換歷史expected。新正式核准契約SHA `{read(OUT/'approved_protocol_binding.json')['sha256']}`，在新相關查看前凍結；未因探索結果改動，後續metadata說明另檔且保留原SHA。

Git沿用學生本機新提交`07a7a92ebf24bfbb436101f5ff8ce08cc37cde63`、main及cachedorigin，stage空；只有PROJECT tracked diff與本單元untracked，未fetch／stage／commit／push／reset／換分支。cachedref不是即時推送證據。三共同作者與DA詹明翰／DE謝子詮／PM曾翊涵預定職責保持；Codex完成本輪程式／統計／圖／技術核對，個別人工工作與教授／全組驗收未確認。

沿用Windows既有DSSI kernel；無套件／ACL／環境／安全變更。ModeA本地執行，FullModeB／跨機器未驗證，原fixedZIP及來源權利依賴保持。資料無須重建或新增輸入處理層；原CSV bytes不變，分析結果另置finding資產。

### 研究圖索引

'''+ '\n'.join(f"- [{z['number']:02d} {z['title']}](../{z['path']})" for z in figs),
    '\n### 61項技術驗收\n\n']
    if (OUT/'unit62_acceptance_review.json').exists():parts.append(table(read(OUT/'unit62_acceptance_review.json')['criteria']))
    parts.append('\n既有Final S0–S3之Pooled／Annual另有[144筆Outcome資格表](../finding/assets/taipei_correlation_exploratory_association/alternative_data_eligibility.csv)：Pooled各規格12項均N456；Annual依Outcome零分母為455–456。只核對資料domain，未執行替代或年度關聯；歷史面積／固定面積與X之相容性仍須在18個替代模型執行前逐一確認，完整U57組成S1–S3未建立。\n\n完整[delivery_manifest](../finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json)、[checkpoint](../finding/assets/taipei_correlation_exploratory_association/unit62_checkpoint.json)、[unit63_handoff](../finding/assets/taipei_correlation_exploratory_association/unit63_handoff.json)列全部逐檔bytes／SHA、資格與未授權事項。manifest自身及本報告／同內容資產報告排除避免循環。\n\n**交付即STOP。學生審閱全180／105／45／40矩陣、九核心與地理／尺度反證、VIF、T5/C4及空間支持，再驗收本單元與決定是否另授權6.3高維人工測試／正式比例模型。** 不自行進入6.3、不核准Finding08、不執行Git寫入。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.2 correlation and exploratory association analysis`。\n')
    text='\n'.join(parts);(ROOT/REPORT).write_bytes(text.encode('utf8'));(OUT/'unit62_completion_report.md').write_bytes(text.encode('utf8'))
def build():figures();notebook();report();print('Built25figures / formal Notebook / numerical report; clean execution pending')
if __name__=='__main__':build()
