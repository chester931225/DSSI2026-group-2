"""Sensitivity comparisons and Unit65 figures. Saved models only, no fits."""
import sys
import numpy as np,pandas as pd
from chapter6_batch_control import *
from chapter6_batch_delivery import asset,stage_tables,notebook,savefig,heat,dot,LABEL,T5,C4
import matplotlib.pyplot as plt
from chapter6_batch_models import load_model,model_path
from chapter6_batch_data import CORE

def classify(mid):
    if '-LODO' in mid:return 'LODO'
    if '-Y202' in mid:return 'Annual'
    if '-N10' in mid or '-N20' in mid:return 'LowN'
    if '-GEO' in mid:return 'GEO'
    if '-R20' in mid:return 'R20'
    return 'Other'
def tables():
    f,e,status=stage_tables('6.5');allrows=[]
    for r in e.to_dict('records'):
        mid=r['model_id'];m,_=load_model(mid);parent=m['parent'];pm,_=load_model(parent)
        pe=pd.read_csv(model_path(parent).with_name(parent+'_effects.csv'))
        selected=pe[(pe.variable==r['variable'])&(pe.component.isna() if pd.isna(r['component']) else pe.component==r['component'])]
        assert len(selected)==1
        base=selected.iloc[0];both=bool(r['finite_reliable_point'] and pm['diagnostics']['finite_reliable_point'])
        allrows.append({**r,'parent':parent,'sensitivity':classify(mid),
            'parent_point_qualified':pm['diagnostics']['finite_reliable_point'],
            'comparison_qualified':both,'parent_AME':base.AME if pm['diagnostics']['finite_reliable_point'] else None,
            'AME_difference':r['AME']-base.AME if both else None,
            'direction_preserved':bool(r['AME']*base.AME>=0) if both else None,
            'comparison_limitation':'Changed period / retained sample / inclusion rule; not independent confirmations. Failed endpoint cannot substitute for main model.'})
    comparison=pd.DataFrame(allrows);comparison.to_csv(f/'all_sensitivity_effect_comparisons.csv',index=False)
    for group in ['LODO','Annual','LowN','GEO','R20']:comparison[comparison.sensitivity==group].to_csv(f/(group+'_comparisons.csv'),index=False)
    lodo=comparison[(comparison.sensitivity=='LODO')&comparison.comparison_qualified]
    ranges=lodo.groupby(['parent','variable','component'],dropna=False).agg(eligible_drops=('model_id','count'),minimum=('AME','min'),maximum=('AME','max'),maximum_abs_difference=('AME_difference',lambda v:abs(v).max()),direction_preserved_N=('direction_preserved','sum')).reset_index()
    ranges['meaning']='Finite twelve-district deletion range, not CI, standard error, prediction CV or independent replication'
    ranges.to_csv(f/'LODO_descriptive_ranges.csv',index=False)
    cov=read(OUT/'covariance_operation_ledger.json');flat=[]
    for r in cov:
        d=r.get('diagnostics',{});flat.append({k:r.get(k) for k in ['operation_id','model_id','family','bandwidth_m','status','numerical_valid','substantive_inference_qualified','reason']}|{'rank':d.get('rank'),'condition':d.get('condition'),'minimum_eigenvalue':d.get('minimum_eigenvalue')})
    pd.DataFrame(flat).to_csv(f/'covariance_63_qualification.csv',index=False)
    pd.DataFrame(read(OUT/'substantive_inference_qualification.json')).to_csv(f/'substantive_inference_qualification.csv',index=False)
    for file in ['primary11_Wald_Holm.csv','residual_Moran_44.csv','spatial_support_by_model.csv']:
        (f/file).write_bytes((OUT/file).read_bytes())
    counts=[]
    for name in ['LODO','Annual','LowN','GEO','R20']:
        ss=status[status.model_id.map(classify)==name]
        counts.append({'sensitivity':name,'registered_models':len(ss),'attempted':len(ss),'qualified_points':int(ss.finite_reliable_point.sum()),'unqualified_points':int((~ss.finite_reliable_point).sum())})
    pd.DataFrame(counts).to_csv(f/'robustness_budget_qualification.csv',index=False)
    return f,comparison,pd.DataFrame(flat),ranges,status

def figures(f,c,cov,ranges,status):
    support=pd.read_csv(f/'spatial_support_by_model.csv');s=support[support.model_id==primary_ids()[0]]
    fig,axes=plt.subplots(1,3,figsize=(12,4))
    for ax,col,label in zip(axes,['zero_neighbor_N','median_neighbors','median_offdiag_weight_sum'],['無其他代表點之里數','鄰居數中位數','Wendland非對角權重和中位數']):
        ax.bar(s.bandwidth_m.astype(str),s[col]);ax.set_xlabel('原固定頻寬（m）');ax.set_ylabel(label)
    savefig(f,'01-spatial-support.png','有限鄰域支持：鄰居數不能代替核權重支持，無資料導向換頻寬',fig)
    cov['spec']=cov.family+cov.bandwidth_m.fillna(0).astype(int).map(lambda x:str(x) if x else '')
    cov['code']=np.where(cov.status=='Blocked',-1,np.where(cov.numerical_valid,1,0))
    heat(f,'02-covariance-status.png','63位置：1數值合法／0數值失效／-1父模型不合格；實質推論均未成立',cov.pivot(index='model_id',columns='spec',values='code'),'原核准共變異數規格','七主要模型')
    diag=[]
    for mid in primary_ids():
        m,a=load_model(mid)
        for family in ['wendland','bartlett','HC0','HC1','district_cluster']:
            for bw in ([500,1000,2000] if family in ['wendland','bartlett'] else [None]):
                op=mid+'__'+family+(str(bw) if bw else '');p=OUT/'covariance'/(op+'.npz')
                row=next(r for r in read(OUT/'covariance_operation_ledger.json') if r['operation_id']==op)
                if not p.exists() or not row.get('numerical_valid'):continue
                V=np.load(p)['V'];idx=m['X_columns'].index('osm_road_density')
                diag.append({'model_id':mid,'family':family,'bandwidth_m':bw,'variance_element':float(V[idx,idx]),'not_a_qualified_SE':True})
    diag=pd.DataFrame(diag);diag.to_csv(f/'candidate_covariance_diagonal_diagnostics.csv',index=False)
    fig,axes=plt.subplots(1,2,figsize=(12,4))
    for mid,z in diag[diag.family.isin(['wendland','bartlett'])].groupby('model_id'):
        for family,zz in z.groupby('family'):axes[0].plot(zz.bandwidth_m,zz.variance_element,'o--' if family=='bartlett' else 'o-',label=mid+' '+family)
    axes[0].set(xlabel='原固定頻寬（m）',ylabel='道路密度參數共變異數對角元素');axes[0].set_yscale('log');axes[0].legend(fontsize=6)
    for mid,z in diag[diag.family.isin(['HC0','HC1'])].groupby('model_id'):axes[1].plot(z.family,z.variance_element,'o-',label=mid)
    axes[1].set(xlabel='非空間數值基準',ylabel='共變異數對角元素');axes[1].legend(fontsize=7);savefig(f,'03-04-covariance-diagonal.png','Kernel／HC數值診斷，不當作已獲推論資格的SE／CI',fig)
    cluster=cov[cov.family=='district_cluster'];fig,ax=plt.subplots(figsize=(9,4));ax.barh(cluster.model_id,cluster['rank'].fillna(0));ax.set_xlabel('矩陣rank；未計算者0僅作狀態定位');ax.set_ylabel('主要模型');savefig(f,'05-cluster-rank.png','12區cluster：已計算矩陣rank不足；父模型不合格者受阻',fig)
    mor=pd.read_csv(f/'residual_Moran_44.csv');mor['row']=mor.model_id+mor.component.map(lambda x:'' if pd.isna(x) else ' / '+T5[int(x)])
    heat(f,'06-Moran-four-W.png','32項可描述Moran；12項父模型不合格為NA；沒有置換p',mor.pivot(index='row',columns='W',values='I'),'原空間權重；induced graph再標準化','原殘差向量')
    s=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');coordinates=dict(zip(s['village_id_order'],s['representative_points_m']))
    fig,axes=plt.subplots(3,4,figsize=(13,10));k=0
    for mid in primary_ids():
        m,a=load_model(mid);res=a['residual_raw'];res=res[:,None] if res.ndim==1 else res
        for j in range(res.shape[1]):
            ax=axes.flat[k];k+=1
            if not m['diagnostics']['finite_reliable_point']:ax.text(.5,.5,'父模型未達原門檻\n殘差解釋受阻',ha='center',transform=ax.transAxes);ax.set_axis_off();continue
            xy=np.array([coordinates[v] for v in a['sample_ids']]);z=res[:,j];lim=max(abs(z));im=ax.scatter(xy[:,0],xy[:,1],c=z,cmap='RdBu_r',vmin=-lim,vmax=lim,s=9)
            ax.set_title(m['outcome']+((' '+T5[j]) if res.shape[1]>1 else ''),fontsize=8);ax.set_aspect('equal');ax.set_xlabel('EPSG3826 E（m）',fontsize=7);ax.set_ylabel('N（m）',fontsize=7);ax.tick_params(labelsize=6);fig.colorbar(im,ax=ax,shrink=.6)
    axes.flat[-1].set_axis_off();savefig(f,'07-residual-representative-maps.png','固定代表點殘差圖：不插值、不重建GIS，不代表整里均一',fig)
    l=ranges[ranges.component.isna()&ranges.variable.isin(CORE)];fig,ax=plt.subplots(figsize=(11,7))
    for i,r in enumerate(l.to_dict('records')):ax.plot([r['minimum'],r['maximum']],[i,i],color='steelblue');ax.plot((r['minimum']+r['maximum'])/2,i,'o',color='steelblue')
    ax.set_yticks(range(len(l)),[str(r.parent)+' | '+LABEL.get(r.variable,r.variable) for r in l.itertuples()],fontsize=8);ax.set_xlabel('刪一區AME最小–最大（pp）；中點非估計量、範圍非CI');ax.set_ylabel('有合格主模型的規格');ax.axvline(0,color='gray',ls='--');savefig(f,'08-LODO-scalar-ranges.png','12區刪除之有限敏感度；不是交叉驗證或12份獨立證據',fig)
    t=ranges[(ranges.parent=='M-T5-S3-E')&ranges.variable.isin(['elderly_ratio','children_ratio'])]
    fig,axes=plt.subplots(1,2,figsize=(12,4))
    for ax,var in zip(axes,['elderly_ratio','children_ratio']):
        z=t[t.variable==var].sort_values('component');ax.vlines(z.component,z.minimum,z.maximum);ax.scatter(z.component,(z.minimum+z.maximum)/2);ax.set_xticks(range(5),T5,rotation=25);ax.set_ylabel('完整T5局部AME（pp）');ax.set_xlabel(LABEL[var]);ax.axhline(0,color='gray',ls='--')
    savefig(f,'09-LODO-full-T5.png','年齡與完整五類AME：刪區最小–最大非CI',fig)
    qualification=status.copy();qualification['sensitivity']=qualification.model_id.map(classify)
    counts=qualification.groupby(['sensitivity','finite_reliable_point']).size().unstack(fill_value=0)
    counts.plot.barh(stacked=True,figsize=(9,4),color=['gray','steelblue']);plt.xlabel('真實模型嘗試數');plt.ylabel('原敏感度類型');savefig(f,'10-sensitivity-fit-qualification.png','敏感度估計資格：失敗不免費重跑、不以另規格替代原主模型')
    annual=c[(c.sensitivity=='Annual')&c.variable.isin(CORE)&c.component.isna()&c.parent.str.startswith('F-')].copy();annual=annual[annual.finite_reliable_point]
    dot(f,'11-annual-scalar.png','2024／2025各自估計；B1真年度，固定B2/B3不是獨立重測',annual,xlabel='年度單一比例局部AME（pp）；非獨立重複驗證')
    low=c[(c.sensitivity=='LowN')&c.variable.isin(CORE)&c.component.isna()];dot(f,'12-low-own-denominator.png','各Outcome自己的N≥10／20；低N限制改變目標樣本',low)
    for sensitivity,prefix in [('Annual','11b'),('LowN','12b')]:
        fig,axes=plt.subplots(1,2,figsize=(12,4))
        for ax,var in zip(axes,['elderly_ratio','children_ratio']):
            z=c[(c.sensitivity==sensitivity)&(c.parent=='M-T5-S3-E')&(c.variable==var)&c.finite_reliable_point]
            for mid,zz in z.groupby('model_id'):ax.plot(zz.component,zz.AME,'o-',label=mid.rsplit('-E-',1)[-1])
            ax.set_xticks(range(5),T5,rotation=25);ax.set_xlabel(LABEL[var]);ax.set_ylabel('全類別AME（pp）');ax.axhline(0,color='gray',ls='--');ax.legend(fontsize=8)
        savefig(f,prefix+'-T5-full-profile.png',sensitivity+'：完整五類年齡AME，不以單一成分代替',fig)
    geo=c[(c.sensitivity=='GEO')&c.variable.isin(CORE)&c.component.isna()&c.comparison_qualified];heat(f,'13-GEO-source-sensitivity.png','原S1/S2/S3配對敏感度：同固定面積/X；合格比較之AME差',geo.pivot(index='model_id',columns='variable',values='AME_difference').reindex(columns=CORE),'原核心固定增量','原空間配對規格')
    pooled=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv');fig,ax=plt.subplots(figsize=(8,4));ax.bar(['原觀測事故','只排明確R20 True'],[pooled.observed_accident_count.sum(),pooled.r20_retained_accident_count.sum()]);ax.set_ylabel('原保存事故紀錄數');ax.set_xlabel('Unknown418保留；只移除True10');savefig(f,'14-R20-record-scope.png','R20只改原已授權C計數；主要PPML不合格，不能宣稱模型穩健',fig)
    tests=pd.read_csv(f/'primary11_Wald_Holm.csv');fig,ax=plt.subplots(figsize=(10,5));ax.scatter(np.zeros(11),range(11),marker='x',color='gray');ax.set_yticks(range(11),tests.contrast_id+' / '+tests.hypothesis);ax.set_xticks([0],['SE／CI／Wald／p／Holm實值皆NA']);ax.set_xlabel('實質推論未具足夠支持；NA不當p＝1');ax.set_ylabel('原固定11位置；PC05/06各df4');savefig(f,'15-fixed11-inference-status.png','Holm家族固定11；內部placeholder1不是實測p-value',fig)
    labels=['主要比例／T5','主要負擔','拓樸補充'];good=[4,0,3];bad=[0,3,0]
    fig,ax=plt.subplots(figsize=(8,4));ax.barh(labels,good,label='數值合格點');ax.barh(labels,bad,left=good,color='gray',label='原門檻未達');ax.set_xlabel('模型數；所有正式推論另受實質資格限制');ax.legend();savefig(f,'16-integrated-primary-status.png','主要點估計資格與研究限制同頁呈現，不核准新Finding',fig)

def run():
    f,c,cov,ranges,status=tables();figures(f,c,cov,ranges,status);notebook('6.5')
    for code,kind in [('B18','LODO'),('B19','Annual'),('B20','LowN'),('B21','GEO'),('B22','R20')]:
        checkpoint(code,kind+' fixed sensitivity attempts saved',recorded_after_completion=True,qualified_models=int(status.loc[status.model_id.map(classify)==kind,'finite_reliable_point'].sum()))
    print('Unit65 saved-result tables and figures complete; no fits')
if __name__=='__main__':run()
