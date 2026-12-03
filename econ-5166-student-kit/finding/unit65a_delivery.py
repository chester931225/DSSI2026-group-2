"""Saved-result research tables, scientific figures, reports and notebook."""
import os
from unit65a_control import *
os.environ['MPLCONFIGDIR']=str(ROOT/'data/temp/unit65a_review/mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import nbformat
from unit65a_results import effective,PRIMARY
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10,'figure.dpi':120})

def load(name):return pd.read_csv(OUT/name)
def md(d):
    d=d.copy().map(lambda x:json.dumps(clean(x),ensure_ascii=False) if isinstance(x,(list,dict)) else x)
    return d.to_markdown(index=False,floatfmt='.7g',missingval='NA').replace('nan','NA')
def title(ax,t,x=None,y=None):
    ax.set_title(t,fontsize=11)
    if x:ax.set_xlabel(x)
    if y:ax.set_ylabel(y)
def save(fig,num,name):
    for ax in fig.axes:
        for axis in [ax.xaxis,ax.yaxis]:
            if axis.get_scale()=='log':axis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:.0e}'));axis.set_minor_formatter(FuncFormatter(lambda x,pos:''))
    fig.tight_layout();path=OUT/f'{num:02}-{name}.png';fig.savefig(path,bbox_inches='tight',dpi=150);plt.close(fig);return path.name
VARS=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
LABELS=['人口密度 +1萬人/km²','高齡比 +10pp','幼年比 +5pp','道路密度 +5km/km²','major比 +10pp']
def select(df,mid):return df[df.model_id.eq(mid)&df.variable.isin(VARS)].set_index('variable').reindex(VARS)

def tables():
    b=load('ppml_remediation_before_after.csv');r=load('chapter6_model_result_resolution_registry.csv');fx=load('effective_all_effects.csv');cf=load('all_sensitivity_comparisons_v2.csv');pc=load('primary_hypothesis_results_v2.csv');cov=read(OUT/'covariance_operation_ledger.json');mor=load('unit65a_recovered_moran_results.csv')
    ts={}
    ts[1]=pd.DataFrame([['Original core',171,0,171,171],['Topology',3,0,3,4],['Remediation',0,48,48,48],['All real attempts',174,48,222,223],['Synthetic',16,4,20,20]],columns=['scope','historical','new','total','ceiling'])
    ts[2]=pd.DataFrame([['F1',48,'Confirmed precision-loss stop; original score failed',48],['F2',48,'Objective ULP vs local decrement supports cancellation; original line-search history unavailable',48],['F3',48,'Already scaled; condition audited; not established sole cause',48],['F4/F5/F6/F7',0,'No indication in audited data/curvature; positive-y rank certifies finite solution',0]],columns=['class','models_or_audited','evidence','eligible'])
    sy=read(OUT/'unit65a_synthetic_method_validation.json')['results'];ts[3]=pd.DataFrame([{k:v for k,v in s.items() if k in ['model_id','initial_score','final_score','iterations','passed']} for s in sy])
    ts[4]=b[b.model_id.isin(PRIMARY+['P-J-validN-S3'])][['model_id','original_score','final_score','score_reduction_factor','iterations','qualified']]
    ts[5]=b[['model_id','original_score','final_score','iterations','qualified']]
    ts[6]=r.groupby('unit',dropna=False).agg(original_unique=('model_id','size'),original_qualified=('original_qualified','sum'),final_qualified=('effective_qualified','sum')).reset_index();ts[6]['recovered']=ts[6].final_qualified-ts[6].original_qualified;ts[6]['remaining_unqualified']=ts[6].original_unique-ts[6].final_qualified
    # Unit63 has32core+3topology; report budgets separately in table1.
    ts[7]=fx[fx.model_id.isin(PRIMARY+['P-J-validN-S3'])&fx.variable.isin(VARS)][['model_id','variable','increment','N','CMR','CMR_percent','AME','model_implied_rate_AME']]
    areas=[]
    for mid in PRIMARY+['P-J-validN-S3','P-N-freeA-S2','P-J-freeA-S2']:
        m,a,p,rec=effective(mid);areas.append({'model_id':mid,'N':m['N'],'outcome_mean':m['outcome_mean'],'free_area_gamma':a['theta'][m['X_columns'].index('log_fixed_area')] if 'log_fixed_area' in m['X_columns'] else None,'offset':m['offset'],'qualified':m['diagnostics']['finite_reliable_point'],'gamma_equals1_test':'NA; no new hypothesis family and no substantive inference'})
    ts[8]=pd.DataFrame(areas)
    ls=load('lodo_effect_summary_v2.csv');ts[9]=ls[ls.parent.str.startswith('P-')&ls.variable.isin(VARS)][['parent','variable','full_AME','qualified_drops','minimum','maximum','median','direction_preserved_N','largest_influence_model']].copy()
    pop=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',dtype={'population_district_code':str});names=pop.drop_duplicates('population_district_code').set_index('population_district_code').district_name.to_dict();dcodes=sorted(names)
    ts[9]['largest_influence_district']=[names[dcodes[int(x[-2:])-1]] for x in ts[9].largest_influence_model]
    ts[10]=cf[cf.type.eq('Annual')&cf.variable.isin(['population_density','osm_road_density','osm_major_road_ratio'])][['model_id','parent','variable','N','parent_AME','AME','CMR','qualified','recovered']]
    ts[11]=cf[cf.type.isin(['GEO','R20'])&cf.variable.isin(['population_density','osm_road_density','osm_major_road_ratio'])][['model_id','type','variable','N','parent_AME','parent_CMR','AME','CMR','qualified']]
    ts[12]=pd.DataFrame([{'parent':mid,'original_blocked':9,'evaluated':sum(x['model_id']==mid and x['status']=='completed' for x in cov),'numerical_qualified':sum(x['model_id']==mid and x.get('numerical_valid',False) for x in cov),'inference_qualified':0} for mid in PRIMARY])
    ts[13]=mor[['model_id','W','N','I','isolates','components','residual_type','status']]
    ts[14]=pc[['contrast_id','hypothesis','model_id','X','df','effect_AME','complete_composition_AME_pp','CMR','point_qualified','numerical_covariance_valid','raw_p','Holm_adjusted_p','family_size']]
    candidates=[{'candidate':'E62-A','updated_evidence':'原四項比例條件關聯及拓樸完整保持','counterevidence':'拓樸加入後major/RD改變不是中介證明；無正式推論','recommendation':'保留有界描述候選','Finding_approved':False},
      {'candidate':'E62-B','updated_evidence':'人口密度×人車代理+0.9660pp；N總量CMR0.811034；集中CMR0.981444','counterevidence':'原探索事故密度r=+0.400875，條件集中方向略負；共同面積、非因果','recommendation':'修訂為尺度及條件目標有別','Finding_approved':False},
      {'candidate':'E62-C','updated_evidence':'完整T5及兩年齡AME保持','counterevidence':'高齡深夜LODO含正負，晚峰一次反向；時間不等於通勤','recommendation':'保留完整組成與反證','Finding_approved':False},
      {'candidate':'E62-D','updated_evidence':'RD×N CMR1.309382；major×J CMR1.062681，原敏感度均數值合格','counterevidence':'LODO部分方向變動；條件點估計不等於顯著性或交通風險','recommendation':'可提有界負擔條件描述候選','Finding_approved':False}]
    ts[15]=pd.DataFrame(candidates);write(OUT/'chapter6_candidate_findings_v2.json',candidates)
    status={'Unit63_student_approval':True,'Unit64_final_student_approval':'Pending','Unit65_final_student_approval':'Pending','Unit65A_final_student_approval':'Pending','historical_qualified_protected':126,'new_synthetic_attempts':4,'new_real_attempts':48,'historical_real_attempts':174,'total_real_attempts':222,'qualified_unique_models':174,'remaining_unqualified':0,'primary_PPML_recovered':3,'priority_models_recovered':4,'new_covariance_evaluations':27,'new_covariance_numerically_valid':24,'new_Moran_evaluations':12,'formal_inference_qualified_comparisons':0,'new_substantive_specifications':0,'new_sources':0,'NB2':'Deferred','Findings_approved':0,'official_progress':.79,'Chapter7_authorized':False,'Git_writes':0}
    ts[16]=pd.DataFrame(status.items(),columns=['item','actual_result']);write(OUT/'final_status.json',status)
    for i,t in ts.items():t.to_csv(OUT/f'table_{i:02}.csv',index=False)
    # Complete fixed11 robustness synthesis, using only applicable pre-existing model sets.
    evidence=[];corpath=ROOT/'finding/assets/taipei_correlation_exploratory_association/core_hypothesis_exploratory_evidence.csv';cor=pd.read_csv(corpath)
    for row in pc.to_dict('records'):
        mid=row['model_id'];m,a,p,_=effective(mid);var=row['X'];sub=cf[cf.parent.eq(mid)&cf.variable.eq(var)];lc=ls[ls.parent.eq(mid)&ls.variable.eq(var)]
        corr_y='mean_annual_observed_accidents_per_fixed_km2' if row['contrast_id']=='PC11' else 'T5 complete5' if mid=='M-T5-S3-E' else m['outcome']
        cr=cor[cor.X.eq(var)&cor.Y.eq(corr_y)]
        evidence.append({**row,'exploratory_evidence':cr.to_json(orient='records',force_ascii=False),'LODO':lc.to_json(orient='records',force_ascii=False),'Annual':sub[sub.type.eq('Annual')].to_json(orient='records',force_ascii=False),'LowN':sub[sub.type.eq('LowN')].to_json(orient='records',force_ascii=False) if mid.startswith(('F-','M-')) else 'Not applicable','GEO':sub[sub.type.eq('GEO')].to_json(orient='records',force_ascii=False) if mid!='M-T5-S3-E' else 'Not applicable; full joint alternatives unavailable','R20':sub[sub.type.eq('R20')].to_json(orient='records',force_ascii=False) if mid.startswith('P-') else 'Not applicable','weighting_sensitivity':'Original W-'+('T5' if mid.startswith('M-') else m['outcome'])+' reused' if mid.startswith(('F-','M-')) else 'Not applicable; unit working weights retained','final_descriptive_evidence':'Qualified finite-period conditional points with full counterevidence; formal tests NA'})
    for e in evidence:
        if e['model_id'].startswith(('F-','M-')):
            outcome=effective(e['model_id'])[0]['outcome'];wm='W-'+outcome
            e['weighting_sensitivity_effects']=fx[fx.model_id.eq(wm)&fx.variable.eq(e['X'])].to_json(orient='records',force_ascii=False)
    csv('chapter6_robustness_evidence_matrix_v2.csv',evidence);checkpoint('R22','Original robustness evidence fully reconciled');checkpoint('R23','Fixed11 and candidate evidence integrated')
    return ts

def plots():
    out=[];b=load('ppml_remediation_before_after.csv');fx=load('effective_all_effects.csv');cf=load('all_sensitivity_comparisons_v2.csv');n=len(b);ticks=np.arange(n)
    fig,ax=plt.subplots(figsize=(8,4));ax.bar(['F1：原停止訊息與未達Score','F2：精度限制之支持證據'],[48,48],color=['#b65d33','#6687a1']);title(ax,'原48案：F1確認；F2有支持證據，非互斥原因','分類（不能相加為96案）','模型數');ax.text(.02,.95,'原BFGS完整line-search紀錄未保存；不推定每次停止的唯一原因',transform=ax.transAxes,va='top',fontsize=9);out.append(save(fig,1,'failure-classes'))
    fig,ax=plt.subplots(figsize=(12,4));ax.semilogy(ticks+1,b.original_score,'o',label='原失敗端點');ax.axhline(1e-7,color='red',ls='--',label='原門檻1e-7');title(ax,'原48案 Score／總工作權重','失敗ID索引（完整表5）','原座標 infinity Score／W');ax.legend();out.append(save(fig,2,'original-score'))
    for num,name,models,folder in [(3,'synthetic-traces',[f'R0{i}' for i in range(1,5)],'synthetic_models'),(4,'priority-traces',PRIMARY+['P-J-validN-S3'],'models')]:
        fig,axs=plt.subplots(2,2,figsize=(12,7))
        for ax,mid in zip(axs.flat,models):
            tr=read((OUT/folder/mid).with_suffix('.json'))['trace'];ax.semilogy([r['iteration'] for r in tr],[r['score_per_weight'] for r in tr],'o-');ax.axhline(1e-7,color='red',ls='--');title(ax,mid,'已計費同一次擬合內更新次數','原座標 Score／W')
        fig.suptitle('人工資料方法驗證' if num==3 else '優先四個模型：一次接續更新，原門檻不變');out.append(save(fig,num,name))
    fig,ax=plt.subplots(figsize=(12,4));ax.semilogy(ticks+1,b.original_score,'o',label='原端點（不合格）');ax.semilogy(ticks+1,b.final_score,'s',label='修復結果（合格）');ax.axhline(1e-7,color='red',ls='--');title(ax,'全部48案原／修復後Score；每個ID一次修復','失敗ID索引（表5）','原座標 Score／W');ax.legend();out.append(save(fig,5,'score-before-after'))
    fig,ax=plt.subplots(figsize=(10,14));ax.imshow(np.column_stack([np.zeros(n),np.ones(n)]),cmap='RdYlGn',vmin=0,vmax=1,aspect='auto');ax.set_yticks(ticks,b.model_id,fontsize=8);ax.set_xticks([0,1],['原始：不合格','修復：合格']);title(ax,'48個唯一ID的版本資格','估計版本','原模型ID');out.append(save(fig,6,'qualification-matrix'))
    fig,axs=plt.subplots(1,3,figsize=(15,5))
    for ax,mid in zip(axs,PRIMARY):
        d=select(fx,mid);ax.scatter(d.CMR_percent,np.arange(5));ax.axvline(0,color='gray',ls='--');ax.set_yticks(np.arange(5),LABELS);title(ax,mid,'條件平均乘數差 100×(CMR−1)%','原展示增量');ax.invert_yaxis()
    fig.suptitle('主要PPML合格點估計；無正式CI，不是個人風險');out.append(save(fig,7,'primary-effects'))
    fig,axs=plt.subplots(1,2,figsize=(12,4));ar=load('table_08.csv');free=ar[ar.free_area_gamma.notna()];axs[0].scatter(free.free_area_gamma,np.arange(len(free)));axs[0].set_yticks(np.arange(len(free)),free.model_id);axs[0].axvline(1,color='gray',ls='--');title(axs[0],'自由面積係數：合格點估計','γ（虛線1非檢定）','模型');axs[1].axis('off');axs[1].text(0,.9,'固定offset與自由面積回答不同目標\n\nlog(tA)：面積時間係數固定1\nlog(Nvalid)：有效事故分母係數固定1\n\nγ=1正式檢定：NA\n不新增假說家族',va='top');out.append(save(fig,8,'area-offset'))
    fig,axs=plt.subplots(1,3,figsize=(14,4))
    for ax,mid in zip(axs,PRIMARY):
        m,a,p,_=effective(mid);ax.scatter(a['response'],a['prediction'],s=12,alpha=.5);lim=max(max(a['response']),max(a['prediction']));ax.plot([0,lim],[0,lim],ls='--',color='gray');title(ax,mid+'；N456','實際觀測計數','模型條件平均擬合計數')
    out.append(save(fig,9,'observed-fitted'))
    sp=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');ix={v:i for i,v in enumerate(sp['village_id_order'])};coords=np.array(sp['representative_points_m']);fig,axs=plt.subplots(1,3,figsize=(14,5));bound=max(max(abs(effective(mid)[1]['residual_Pearson'])) for mid in PRIMARY)
    for ax,mid in zip(axs,PRIMARY):
        m,a,p,_=effective(mid);c=coords[[ix[v] for v in a['sample_ids']]];sc=ax.scatter(c[:,0]/1000,c[:,1]/1000,c=a['residual_Pearson'],cmap='RdBu_r',vmin=-bound,vmax=bound,s=15);ax.set_aspect('equal');title(ax,mid,'EPSG3826 東向 km','北向 km')
    fig.colorbar(sc,ax=list(axs),label='Pearson 殘差；固定原代表點，非面積插值',shrink=.7);fig.subplots_adjust(right=.85,wspace=.4);path=OUT/'10-residual-maps.png';fig.savefig(path,dpi=150,bbox_inches='tight');plt.close(fig);out.append(path.name)
    fig,axs=plt.subplots(1,3,figsize=(15,4));ls=load('lodo_effect_summary_v2.csv')
    for ax,mid in zip(axs,PRIMARY):
        d=ls[ls.parent.eq(mid)&ls.variable.isin(['population_density','osm_road_density','osm_major_road_ratio'])].set_index('variable');vs=list(d.index)
        for i,var in enumerate(vs):
            row=d.loc[var];ax.plot([row.minimum,row.maximum],[i,i],lw=3);ax.scatter(row.full_AME,i,c='black',zorder=3)
            oldvals=[]
            for k in range(1,13):
                oid=f'{mid}-LODO{k:02}';om,oa=oldmodel(oid)
                if om['diagnostics']['finite_reliable_point']:
                    of=pd.read_csv((OLD/'models'/oid).with_name(oid+'_effects.csv'));oldvals+=of[of.variable.eq(var)].AME.tolist()
            if oldvals:ax.plot([min(oldvals),max(oldvals)],[i+.12,i+.12],color='orange',lw=2)
        ax.set_yticks(np.arange(len(vs)),[LABELS[VARS.index(v)] for v in vs]);ax.axvline(0,c='gray',ls='--');title(ax,mid,'AME：每里期望觀測數／展示增量','線：修訂12刪區範圍；黑點：完整樣本')
    fig.suptitle('LODO有限刪區範圍，非CI；橘線為原合格子集原始AME範圍，非原主要效果');out.append(save(fig,11,'lodo-ranges'))
    for num,name,typ in [(12,'annual-effects','Annual'),(13,'GEO-effects','GEO'),(14,'R20-effects','R20')]:
        fig,axs=plt.subplots(1,3,figsize=(15,5))
        for ax,mid in zip(axs,PRIMARY):
            d=cf[cf.parent.eq(mid)&cf.type.eq(typ)&cf.variable.isin(['population_density','osm_road_density','osm_major_road_ratio'])];base=fx[fx.model_id.eq(mid)&fx.variable.isin(['population_density','osm_road_density','osm_major_road_ratio'])];mods=list(d.model_id.unique());ys=np.arange(3);vs=['population_density','osm_road_density','osm_major_road_ratio']
            ax.scatter([float(base[base.variable.eq(v)].CMR.iloc[0]*100-100) for v in vs],ys,label='Pooled S0',c='black',s=25)
            for j,mod in enumerate(mods):
                q=d[d.model_id.eq(mod)].set_index('variable');ax.scatter(q.reindex(vs).CMR*100-100,ys+.09*(j+1),label=mod.replace(mid+'-',''),s=20)
            ax.set_yticks(ys,[LABELS[VARS.index(v)] for v in vs]);ax.axvline(0,c='gray',ls='--');ax.legend(fontsize=8);title(ax,mid,'條件平均乘數差%（同展示增量）','原變數')
        fig.suptitle({'Annual':'年度投影不同；方向相同不等於獨立驗證','GEO':'原S0–S3資料定義敏感度，未重跑GIS','R20':'只排明示True10、保留Unknown418；原規格不變'}[typ]);out.append(save(fig,num,name))
    fig,ax=plt.subplots(figsize=(10,4));xx=np.arange(3);ax.bar(xx,[8,8,8],label='新數值合法');ax.bar(xx,[1,1,1],bottom=[8,8,8],label='12區cluster秩不足');ax.set_xticks(xx,PRIMARY);title(ax,'原受阻27位置恢復：24數值合法，0具正式推論資格','主要PPML','位置數');ax.legend();out.append(save(fig,15,'covariance-recovery'))
    pc=load('primary_hypothesis_results_v2.csv');fig,ax=plt.subplots(figsize=(11,7));matrix=np.column_stack([pc.point_qualified,pc.numerical_covariance_valid,pc.substantive_inference_qualified]).astype(int);ax.imshow(matrix,aspect='auto',vmin=0,vmax=1,cmap='RdYlGn');ax.set_yticks(np.arange(11),pc.contrast_id+' '+pc.hypothesis+' '+pc.X,fontsize=9);ax.set_xticks([0,1,2],['點估計合格','候選cov數值合法','實質正式推論合格']);title(ax,'固定11比較完整資格；全部正式Wald／p／Holm p為NA','資格維度','原比較（PC05/06各df4）');out.append(save(fig,16,'primary11-evidence'))
    write(OUT/'figure_registry.json',[{'number':i+1,'path':x,'SHA':sha(OUT/x),'fit_calls':0,'CI':'Not drawn; substantive inference unqualified'} for i,x in enumerate(out)])
    return out

def summary_text():
    fx=load('effective_all_effects.csv');ls=load('lodo_effect_summary_v2.csv')
    def C(mid,var):return float(fx[fx.model_id.eq(mid)&fx.variable.eq(var)].CMR.iloc[0])
    return f'''48個原未合格PPML已全部在原有限BFGS端點接續一次Damped Newton更新後通過原數值契約。4次人工擬合完成；48次真實修復，累計222次真實擬合，174個唯一Model ID均有合格有效結果。原126個合格模型及B27失敗紀錄完整保持。

原失敗為原Score未過關且BFGS回報precision loss。已採展示增量尺度，不能歸因為「完全未標準化」。正計數列滿參數秩、有限offset與正權重提供有限解的充分條件；原曲率合法。穩定局部objective差可辨識大型objective相減難以顯示的改善，支持F2精度限制，但未保存原line search，不能斷言唯一停止機制。全部48次更新均完整接受步長1，沒有重啟或改門檻。

原已驗收的組成結果保持：道路密度+5 km/km²對路口比例+2.53730pp；major+10pp對路口−1.57695pp、追撞+0.741462pp；人口密度+1萬人/km²對人車代理+0.966043pp。拓樸J/L+1節點/km對路口+1.65148pp，與原RD同時納入後RD+1.61516pp；不能解釋為機制或中介。

修復後事故總量模型：道路密度+5 km/km²的CMR={C('P-N-freeA-S3','osm_road_density'):.6f}，條件平均約+30.9382%，局部AME+26.1350件／里／兩年；major+10pp約+5.1049%。受傷觀測人次模型：RD約+30.9941%，major約+6.2681%，後者局部AME+7.8211觀測人次／里／兩年。這些是模型條件平均，非駕駛事故風險或獨立受傷人數。

人口密度+1萬人/km²：事故總量CMR={C('P-N-freeA-S3','population_density'):.6f}，約−18.8966%；面積時間offset集中模型CMR={C('P-N-areaTime-S3','population_density'):.6f}，約−1.8556%，等里模型率局部AME約−3.9471件／年／固定km²。原未調整事故密度相關r=+0.400875，條件集中點估計略負；不能將調整前後差異視為已辨識混淆或因果。自由面積γ約0.344995（N）、0.341253（受傷），與固定offset係數1的目標有別；γ=1未正式檢定。

有效事故offset模型的major+10pp CMR約1.011248，模型率AME約+0.014830觀測受傷人次／有效事故；不與總量AME混用。Nvalid44,211與事故總數44,212分開，工作權重仍為1。

原84LODO、14年度、18GEO、3R20及8低N模型現在全部數值合格。道路密度×事故總量LODO AME為+23.5550至+27.4113件，12/12同向；major×受傷為+6.4920至+10.0348觀測人次，12/12同向。人口密度×集中模型的count AME為−4.7103至+0.1359件，11/12保持負向，不能宣稱方向完全穩健。兩年度B2/B3仍為固定快照，2025比例455里與計數456里不同。高齡完整T5深夜及晚峰的刪區反向證據保持；LODO範圍不是CI。全部修復端點與原診斷AME最大差約0.000002292，不能據此回溯把原失敗改判成功。

原受阻27個covariance已實算，24數值合法、3個12區cluster秩不足；加上原36，累計63次實算、56數值合法、7cluster秩不足。原受阻12個Pearson殘差Moran均完成，加上原32共44個描述位置；無置換p。單一固定城市、有限鄰域、未知依賴範圍與未支持的空間漸近仍未解決，11比較的正式Wald、SE、CI、raw p與Holm p均為NA。placeholder1不是實測p。

建議在接受上述推論限制下，有條件審查Unit6.4／6.5並結束本次數值方法搜尋。可另行決定Chapter7的證據整合；本次沒有授權或執行Chapter7。正式進度保持79%，83%／88%須對應單元由學生驗收，不新增Finding08。'''

def reports(ts):
    lead=summary_text();titles=['Historical and Remediation Budget','Original Failure Classification','Synthetic Method Validation','Priority Four-model Remediation','All48 Remediation Results','Unique Model Qualification Reconciliation','Qualified PPML Effects and Explicit Rate Units','Area and Offset Contracts','Revised LODO — finite ranges, not CI','Revised Annual — count AME period differs; CMR comparable scale','Original GEO and R20','Covariance Recovery','Moran Recovery — no permutation p','Fixed11 Primary Comparisons — all formal p NA','Candidate Evidence — no Finding approval','Final Status']
    body='# Unit 6.5A — PPML Numerical Remediation & Chapter 6 Final Qualification\n\n2026-12-03；繁體中文；Mode A saved-output review。**數值點估計恢復；整體Yellow，正式推論受阻；交付後STOP。**\n\n'+lead+'\n\n'
    for i,t in ts.items():body+=f'## Table {i} — {titles[i-1]}\n\n'+md(t)+'\n\n'
    body+='''## 方法、資格與來源限制

最終資格回到原展示增量設計的infinity Score／總單位權重≤1e-7，原Hessian條件數<1e12、最小特徵值／W>1e-10、參數絕對值≤25及樣本／有限預測規則不改。Newton以H/W及s/W作Cholesky求解，沒有反矩陣、pinv、penalty、clipping或重選最佳化器；Armijo常數1e-4、初步長1、回退0.5、最多50更新／每次25回退事前凍結。IRLS僅作同一更新的人工等價核對，沒有第二次真實optimizer。

每個修復Fit ID與原Model ID分開；有效結果Registry指向REM版本，原失敗payload、原126個合格模型、16次人工歷史、36個covariance與32個Moran原樣保護。48個正計數列設計均滿參數秩，可排除符合現設計的非零recession direction，不能僅以全設計滿秩宣稱有限解存在。

第一人工案例端點的固定步長有限差分梯度接近零且受截斷／相減精度影響。初次測量保存；以相同預定步長及容許值核對保存的固定非平穩初始點，端點score另以逐列公式核對。沒有重擬該案例或改新Helper。一次Ledger原子替換被檔案鎖中斷，traceback證明發生在下一optimizer呼叫前；只加入IO重試並保存pending紀錄，已發生擬合沒有重新執行。

CMR使用展示增量後的係數exp(theta)，為固定其餘變數及FE的條件平均乘數。局部AME為導數乘增量，與完整有限變化分開。count AME保留每里每觀測期間的期望觀測計數；offset另存模型率AME（年／km²或有效事故），不將AME圖混用單位。自由logA係數只作點估計描述，沒有新增γ=1檢定。

原A/B/C／829欄、原W、代表點、幾何、S0–S3／R20保持。B1登記人口不是流動暴露，B3道路與面積不是VKT；受傷和不等於獨立人數；來源時點、B2未知與閉合限制均在。沒有新增來源、套件、分群、GIS重算或NB2。Full Mode B及跨機器未驗證，原fixedZIP及來源權利依賴保持。

## 正式交付與停止

正式Notebook為 [taipei_ppml_numerical_remediation_final_qualification.ipynb](../finding/taipei_ppml_numerical_remediation_final_qualification.ipynb)。完整表、迭代、原端點診斷、有效結果mapping、27矩陣與Delta、12殘差診斷及逐檔SHA見 [交付清冊](../finding/assets/taipei_ppml_numerical_remediation_final_qualification/delivery_manifest.json)。原B27報告與Notebook沒有覆寫。三共同作者為詹明翰、謝子詮、曾翊涵；DA／DE／PM為原預定職責，Codex協助程式／數值／文件，不冒充個別人工工作或教授／全組驗收。

學生審閱診斷、方法、人工驗證、修復主模型、全敏感度、推論NA與有條件驗收建議，再決定Unit6.4／6.5／6.5A、進度與Chapter7。新Finding及Chapter7／9均未授權。Git僅讀；學生自行VS Code檢閱、stage、commit、push。建議訊息：`Complete Unit 6.5A PPML numerical remediation and final qualification`。

**保存交付即STOP，等待人工研究決策。**
'''
    (ROOT/'report/taipei-ppml-numerical-remediation-final-qualification-completion.md').write_text(body,encoding='utf-8')
    # Asset report uses correct relative links for its deeper location.
    assetbody=body.replace('](../finding/','](../../../finding/')
    (OUT/'unit65a_completion_report.md').write_text(assetbody,encoding='utf-8')
    integrated='# Chapter 6 — 修訂版最終資格與研究交接（v2）\n\n'+lead+'\n\n原B27維持其當時失敗／推論受阻判定，本版有效結果另立。詳細48案與完整表見 [Unit6.5A報告](taipei-ppml-numerical-remediation-final-qualification-completion.md)。\n\n'
    for i in [1,6,7,8,9,12,13,14,15,16]:integrated+=f'## 表{i} — {titles[i-1]}\n\n'+md(ts[i])+'\n\n'
    (ROOT/'report/taipei-chapter6-association-batch-completion-v2.md').write_text(integrated,encoding='utf-8')
    (OUT/'chapter6_batch_completion_report_v2.md').write_text(integrated.replace('](taipei-ppml-numerical-remediation-final-qualification-completion.md)','](unit65a_completion_report.md)'),encoding='utf-8')
    summ='''# Chapter 6 — 三分鐘研究摘要 v2

本研究以臺北市456里、2024–2025年44,212件觀測事故及58,663觀測受傷人次，研究都市環境與事故組成、總量及集中的條件關聯。控制原五項核心環境與行政區，人口／道路／面積都不是交通暴露，不能推為因果或個人風險。

原組成研究保持：道路密度+5 km/km²對路口比例AME+2.5373pp；major+10pp對追撞+0.7415pp、對路口−1.5769pp；人口密度+1萬人/km²對人車代理+0.9660pp。完整T5保留兩年齡、五時段及反證。拓樸J/L+1節點/km對路口+1.6515pp，但OSM節點不等於實體路口。

本次48個原失敗PPML全部經各一次Newton更新修復，174個唯一模型皆數值合格，原失敗歷史保持。新負擔結果：道路密度+5的事故總量CMR1.309382，約+30.94%，局部AME+26.14件／里／兩年；major+10pp的受傷總量CMR1.062681，約+6.27%，AME+7.82觀測人次。

人口密度的反證值得保留：原未調整事故密度相關r=+0.4009，面積時間offset模型CMR0.981444，約−1.86%；事故總量自由面積模型CMR0.811034。估計目標與調整條件不同，不能據此認定已識別因果。自由面積γ約0.345／0.341，未檢定γ=1。

全部原年度、刪區、GEO與R20模型數值資格已恢復。RD×事故總量、major×受傷的12刪區皆同方向；人口密度×集中僅11/12負向。高齡T5深夜也有反向。有限範圍不是CI，兩年度固定環境不是獨立驗證。

27個受阻covariance與12個Moran已補算，3個cluster矩陣仍秩不足。單一固定城市、有限空間支持與未知依賴範圍未解除，全部11正式比較的SE／CI／p／Holm p仍NA。

建議接受限制後有條件審查Unit6.4／6.5，停止本次數值搜尋，再另決定Chapter7。進度維持79%，新Finding及Chapter7未核准，本次交付即STOP。
'''
    (ROOT/'report/taipei-chapter6-three-minute-summary-v2.md').write_text(summ,encoding='utf-8');(OUT/'chapter6_three_minute_research_summary_v2.md').write_text(summ,encoding='utf-8')

def notebook(figs):
    n=nbformat.v4.new_notebook();cells=[]
    def text(s):cells.append(nbformat.v4.new_markdown_cell(s))
    def code(s):cells.append(nbformat.v4.new_code_cell(s))
    text('# Background\n\n- **Author**: 詹明翰、謝子詮、曾翊涵（預定DA／DE／PM；個別人工工作未確認；Codex協助數值及文件）\n- **Created At**: 2026-12-03\n- **Research Motivation and Context (why are we interested in the findings?)：** 原PPML停止是否可在同估計目標下修復？使用 `data/processed/association/taipei_association_pooled.csv`、`taipei_association_annual.csv` 與 `data/processed/taipei_final_analytical_pooled.csv`；[Pooled文件](../data/processed/association/taipei_association_pooled_documentation.ipynb)、[Annual文件](../data/processed/association/taipei_association_annual_documentation.ipynb)。本續篇沿原已核對S1–S3資料契約，無新處理層。\n- **Main Findings and Takeaways：** 48/48修復、174唯一模型均數值合格；道路密度×事故總量CMR1.309382，major×受傷CMR1.062681，人口密度×集中CMR0.981444；全部正式推論NA。\n- **Future Direction：** 有條件審閱Unit6.4／6.5；進度79%，另授權Chapter7，本次STOP。')
    code("from pathlib import Path\nimport json, hashlib\nimport numpy as np\nimport pandas as pd\nfrom IPython.display import display, Image, Markdown\nROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'templates').exists())\nA=ROOT/'finding/assets/taipei_ppml_numerical_remediation_final_qualification'\nB=ROOT/'finding/assets/taipei_chapter6_association_execution'\ndef rd(name): return pd.read_csv(A/name)\ndef js(name): return json.loads((A/name).read_text(encoding='utf-8'))\nprint('Saved-output review: fit0, no covariance/Moran recalculation; package versions',pd.__version__,np.__version__)")
    code("pins=json.loads((B/'analysis_input_bindings.json').read_text(encoding='utf-8'))\npaths=['data/processed/association/taipei_association_pooled.csv','data/processed/association/taipei_association_annual.csv','data/processed/taipei_final_analytical_pooled.csv']\nsources={}\nfor rel in paths:\n    p=ROOT/rel\n    assert hashlib.sha256(p.read_bytes()).hexdigest()==pins[rel],rel\n    d=pd.read_csv(p,dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])\n    assert not d.duplicated(['village_id']+(['year'] if 'annual' in rel else ['specification'] if 'final_analytical' in rel else [])).any()\n    sources[rel]=d\n    display(Markdown('**實際原處理資料前十筆：'+rel+'；'+str(d.shape)+'**'));display(d.head(10))")
    code("used=['village_id','population_district_code','district_name','standard_village_name','year','specification','population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio','mean_monthly_population','osm_road_length_km','osm_major_road_length_km','fixed_village_area_km2','period_years','observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','r20_retained_accident_count','r20_excluded_injuries_observed_sum','r20_excluded_injuries_valid_accident_count']\ncategory={'village_id','population_district_code','district_name','standard_village_name','year','specification'}\nfor rel,d in sources.items():\n    cols=[c for c in used if c in d];nums=[c for c in cols if c not in category]\n    st=d[nums].describe(percentiles=[.25,.5,.75]).T.rename(columns={'count':'effective_N','std':'SD_ddof1'});st['missing_N']=d[nums].isna().sum();display(Markdown('**全使用來源變數摘要：'+rel+'；SD ddof1／linear quantile**'));display(st)\n    for c in [c for c in cols if c in category]:\n        v=d[c].dropna();z=v.value_counts().head(10).rename('count').to_frame();z['percent_all_nonmissing']=100*z['count']/len(v);display(Markdown(c+'；非缺失N='+str(len(v))+'；missing='+str(d[c].isna().sum())));display(z)\n# 實際模型內 logA、offset、工作權重與FE列另依全部48保存payload摘要，不重擬。\nreg=rd('unit65a_eligible_remediation_registry.csv');arrays=[]\nfor mid in reg.model_id:\n    meta=json.loads((A/'models'/f'{mid}.json').read_text(encoding='utf-8'));a=np.load(A/'models'/f'{mid}.npz');x=pd.DataFrame(a['X'],columns=meta['X_columns']);x['offset']=a['offset'];x['objective_weight']=a['weights'];x['response']=a['response'];x['model_id']=mid;arrays.append(x)\nmodelvars=pd.concat(arrays,ignore_index=True);display(modelvars.select_dtypes('number').describe(percentiles=[.25,.5,.75]).T);display(modelvars.model_id.value_counts().head(10).to_frame('rows'))\nprint('模型列是重複設計摘要，非獨立新增資料；模型ID百分比分母',len(modelvars))")
    text('### The actual analysis starts below\n\n27章實際研究內容。原契約及已驗收模型沿用；saved-output review只讀保存成果。')
    sections=[('Student Authorization','unit65a_student_authorization.json',None),('B27 Recovery','workspace_preflight.json',None),('Historical Qualification','table_06.csv',6),('Forty-eight Failure Registry','table_05.csv',1),('Original PPML Objective','ppml_endpoint_independent_audit.csv',2),('Numerical Failure Diagnostics','ppml_parameter_scaling_diagnostics.csv',None),('Hessian and Parameter Scaling','ppml_hessian_diagnostics.csv',None),('Finite-solution Qualification','ppml_finite_solution_diagnostics.json',None),('Damped Newton／IRLS','ppml_numerical_remediation_method_registry.json',None),('Stable Objective Evaluation','ppml_remediation_before_after.csv',5),('Artificial Method Validation','table_03.csv',3),('Priority Four-model Remediation','table_04.csv',4),('Remaining Remediation','table_05.csv',None),('Numerical Before／After','ppml_remediation_before_after.csv',None),('Recovered Primary Effects','table_07.csv',7),('Area and Offset','table_08.csv',8),('Observed／Fitted and Residuals','unit65a_recovered_moran_results.csv',9),('Updated LODO','table_09.csv',11),('Annual Models','table_10.csv',12),('GEO／R20','table_11.csv',13),('Recovered Covariance','table_12.csv',15),('Recovered Moran','table_13.csv',10),('Inference Qualification','substantive_inference_qualification_v2.json',16),('Fixed Eleven Comparisons','table_14.csv',None),('Candidate Research Evidence','table_15.csv',14),('Independent Verification','unit65a_independent_verification.json',None),('Limitations and Student Handoff','table_16.csv',None)]
    notes={4:'全48原失敗數值門檻未過，原端點只能作診斷。',6:'原已按展示增量縮放；不能假定完全未標準化。',8:'正計數列張成完整參數空間是本次有限解充分條件；不刪零值。',11:'人工僅4次，最初梯度測量與檔案IO中斷完整保留。',15:'CMR百分比與局部AME／有限變化有別，沒有CI，不解釋個人風險。',16:'兩個自由面積γ小於1只是點值，沒有正式γ=1檢定。',18:'黑點完整樣本，修訂線為12刪區範圍；原合格子集橘線不是主要研究成功證明。',19:'年度count AME是年度計數，Pooled是兩年；圖以相同增量CMR比較。',20:'原S0–S3與R20資料定義不改，方向改變保留。',21:'27新矩陣24數值合法，3區cluster秩不足，正式推論仍0。',23:'固定城市與未知空間相依範圍未解除；NA不是無關聯。',25:'候選未編Finding08，未核准。',26:'直接重建來源與獨立逐列公式；未用新生產Helper自證。'}
    for i,(heading,file,fig) in enumerate(sections,1):
        text(f'## {i}. {heading}\n\n'+notes.get(i,'以實際保存數值為準；保持原研究目標及授權邊界。'))
        if file.endswith('.csv'):code(f"display(Markdown('**{heading}；實際N與資格依各列**'));display(rd('{file}'))")
        elif file=='unit65a_independent_verification.json':code("v=js('unit65a_independent_verification.json');display({k:v[k] for k in ['total','failed','fit_calls','old_helper_called_as_independent_evidence']})")
        elif file=='ppml_finite_solution_diagnostics.json':code("v=js('ppml_finite_solution_diagnostics.json');display(pd.DataFrame(v['models']));display({k:v[k] for k in v if k!='models'})")
        else:code(f"display(js('{file}'))")
        if fig:code(f"display(Image(filename=str(A/'{figs[fig-1]}')))")
    # Image05/06 etc eachactual output once; all16figure family included.
    shown={s[2] for s in sections if s[2]}
    for fig in range(1,17):
        if fig not in shown:code(f"display(Image(filename=str(A/'{figs[fig-1]}')))")
    text('### 研究結論與停止\n\n'+summary_text()+'\n\n[完整修復報告](../report/taipei-ppml-numerical-remediation-final-qualification-completion.md)；[交付清冊](assets/taipei_ppml_numerical_remediation_final_qualification/delivery_manifest.json)。')
    # FE indicators and model IDs are categorical by meaning even when float.
    extra=nbformat.v4.new_code_cell("for c in [c for c in modelvars if c.startswith('district_') or c=='model_id']:\n    v=modelvars[c].dropna();z=v.value_counts().head(10).rename('count').to_frame();z['percent_all_nonmissing']=100*z['count']/len(v);display(Markdown('**模型內類別欄：'+c+'；有效N='+str(len(v))+'；missing='+str(modelvars[c].isna().sum())+'**'));display(z)")
    cells.insert(4,extra)
    n.cells=cells;n.metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python'}}
    nbformat.write(n,ROOT/'finding/taipei_ppml_numerical_remediation_final_qualification.ipynb')

if __name__=='__main__':
    if (OUT/'unit65a_checkpoint.json').exists() and read(OUT/'unit65a_checkpoint.json').get('checkpoint')=='R25':raise SystemExit('R25 sealed; no implicit regeneration, STOP.')
    ts=tables();figs=plots();reports(ts);notebook(figs);print('16 tables,16 PNG,27-section notebook and reports generated; not yet clean executed')
