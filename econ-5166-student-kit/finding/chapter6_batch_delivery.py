"""Tables, figures and review notebooks from saved fits only; no optimizer calls."""
import os,sys,shutil
from pathlib import Path
from chapter6_batch_control import *
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'data/temp/chapter6_batch_mpl'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import nbformat as nb
from chapter6_batch_models import load_model,model_path
from chapter6_batch_data import POOLED,ANNUAL,SUPP,ALT,CORE,specs

plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':10,'axes.unicode_minus':False,'mathtext.fontset':'dejavusans'})
LABEL={'population_density':'人口密度 +1萬人/km²','elderly_ratio':'高齡比 +10pp','children_ratio':'幼年比 +5pp',
 'osm_road_density':'道路密度 +5km/km²','osm_major_road_ratio':'主要道路比 +10pp',
 'intersection_ratio':'路口事故比例','rear_end_ratio':'追撞比例','pedestrian_collision_ratio':'人車碰撞代理比例',
 'morning_peak_ratio':'早尖峰07–09','evening_peak_ratio':'晚峰17–19','late_night_ratio':'深夜22–06',
 'weekend_ratio':'週末','side_collision_ratio':'側撞','observed_accident_count':'觀測事故數',
 'injuries_observed_sum':'已知受傷人數和','log_fixed_area':'log固定面積','osm_junction_nodes_per_road_km':'每公里普通拓樸節點 +1',
 'osm_junction_node_density':'每km²普通拓樸節點 +100','osm_junction_nodes_per_road_km_JU_sensitivity':'每公里J+U +1'}
T5=['06–09','09–17（參照）','17–19','19–22','22–06'];C4=['追撞','側撞','人車代理','Other valid（參照）']
def asset(unit):return ROOT/'finding/assets'/DIRS[unit]
def savefig(folder,name,title,fig=None):
    fig=plt.gcf() if fig is None else fig
    from matplotlib.ticker import FuncFormatter,NullFormatter
    for ax in fig.axes:
        if ax.get_xscale()=='log':ax.xaxis.set_major_formatter(FuncFormatter(lambda v,p:f'{v:.1g}'));ax.xaxis.set_minor_formatter(NullFormatter())
        if ax.get_yscale()=='log':ax.yaxis.set_major_formatter(FuncFormatter(lambda v,p:f'{v:.1g}'));ax.yaxis.set_minor_formatter(NullFormatter())
    fig.suptitle(title,fontsize=13);fig.tight_layout(rect=(0,.02,1,.95));fig.savefig(folder/name,dpi=160,bbox_inches='tight');plt.close(fig)
def heat(folder,name,title,frame,xlabel,ylabel,center=True):
    fig,ax=plt.subplots(figsize=(max(7,len(frame.columns)*1.25),max(3,len(frame)*.48)))
    v=frame.to_numpy(float);lim=max(.001,np.nanmax(abs(v)))
    im=ax.imshow(v,aspect='auto',cmap='RdBu_r' if center else 'viridis',vmin=-lim if center else None,vmax=lim if center else None)
    ax.set_xticks(range(len(frame.columns)),[LABEL.get(str(x),str(x)) for x in frame.columns],rotation=35,ha='right')
    ax.set_yticks(range(len(frame)),[LABEL.get(str(x),str(x)) for x in frame.index]);ax.set_xlabel(xlabel);ax.set_ylabel(ylabel)
    if v.size<160:
        for i in range(len(frame)):
            for j in range(len(frame.columns)):ax.text(j,i,'NA' if not np.isfinite(v[i,j]) else f'{v[i,j]:.2f}',ha='center',va='center',fontsize=8)
    fig.colorbar(im,ax=ax,label='描述數值；不代表顯著性');savefig(folder,name,title,fig)
def dot(folder,name,title,frame,value='AME',xlabel='AME（pp／固定增量）；實質推論資格不足，CI為NA',zero=0):
    fig,ax=plt.subplots(figsize=(10,max(3,len(frame)*.32)))
    qualified=frame.get('finite_reliable_point',pd.Series(True,index=frame.index)).fillna(False).to_numpy(bool)
    positions=np.arange(len(frame));ax.scatter(frame.loc[qualified,value],positions[qualified],s=28,label='數值合格點' if not qualified.all() else None)
    if not qualified.all():ax.scatter(frame.loc[~qualified,value],positions[~qualified],s=32,marker='x',color='gray',label='未達原數值門檻；僅診斷，不供效果結論');ax.legend(fontsize=8)
    ax.axvline(zero,color='gray',ls='--')
    labs=[str(r.get('model_id',''))+' | '+LABEL.get(str(r.get('variable','')),str(r.get('variable','')))+(f" | 類別{int(r['component'])}" if pd.notna(r.get('component')) else '') for r in frame.to_dict('records')]
    ax.set_yticks(range(len(frame)),labs,fontsize=8);ax.set_xlabel(xlabel);ax.set_ylabel('保存規格／變數');ax.invert_yaxis();ax.grid(axis='x',alpha=.2);savefig(folder,name,title,fig)
def stage_tables(unit):
    f=asset(unit);f.mkdir(parents=True,exist_ok=True)
    states=read(OUT/f'unit{unit.replace(".","")}_model_status.json')
    statuses=[]
    for m in states:
        d=m.get('diagnostics',{});statuses.append({k:m.get(k) for k in ['model_id','outcome','family','role','N','parameters','design_rank','outcome_mean','excluded','district_reference','sample_ID_SHA']}|{'finite_reliable_point':d.get('finite_reliable_point',False),'optimizer_success':d.get('optimizer_success'),'score_max_per_weight':d.get('score_max_per_weight'),'H_condition':d.get('H_condition'),'max_abs_parameter':d.get('max_abs_parameter')})
    pd.DataFrame(statuses).to_csv(f/'model_eligibility_qualification.csv',index=False)
    effects=pd.read_csv(OUT/f'unit{unit.replace(".","")}_effects.csv')
    flags={m['model_id']:m.get('diagnostics',{}).get('finite_reliable_point',False) for m in states}
    effects['finite_reliable_point']=effects.model_id.map(flags)
    effects['estimate_status']=np.where(effects.finite_reliable_point,'numerically qualified point','unqualified optimizer endpoint; diagnostic only')
    effects.to_csv(f/'effect_estimates.csv',index=False)
    coefficients=[];predictions=[];diagnostics_rows=[]
    for m in states:
        mid=m['model_id']
        if not model_path(mid).with_suffix('.npz').exists():continue
        meta,a=load_model(mid);columns=meta['X_columns'];J=a['prediction'].shape[1] if a['prediction'].ndim==2 else 1
        active=[j for j in range(J) if j!=meta['reference_category']] if J>1 else [None]
        for z,component in enumerate(active):
            for k,col in enumerate(columns):
                idx=z*len(columns)+k;coefficients.append({'model_id':mid,'component':component,'variable':col,'is_FE':col.startswith('district_'),'theta_increment_scale':a['theta'][idx],'beta_raw':a['theta_raw'][idx],'SE':None,'CI_low':None,'CI_high':None,'N':meta['N'],'outcome_mean':meta['outcome_mean']})
        for j in range(J):
            yp=a['prediction'][:,j] if J>1 else a['prediction'];yy=a['response'][:,j] if J>1 else a['response']
            predictions += [{'model_id':mid,'village_id':v,'component':j if J>1 else None,'observed':y,'fitted':p,'residual_raw':y-p,'own_N':n} for v,y,p,n in zip(a['sample_ids'],yy,yp,a['own_N'])]
        if meta['family']=='PPML':
            chi=float(np.sum(a['residual_Pearson']**2));diagnostics_rows.append({'model_id':mid,'N':meta['N'],'q':len(a['theta']),'Pearson_chi2':chi,'Pearson_over_residual_df':chi/(meta['N']-len(a['theta'])),'observed_mean':a['response'].mean(),'observed_variance_ddof1':np.var(a['response'],ddof=1),'max_fitted':a['prediction'].max(),'zero_observed_N':int(np.sum(a['response']==0)),'automatic_NB_switch':False})
    pd.DataFrame(coefficients).to_csv(f/'all_coefficients_including_FE.csv',index=False)
    pd.DataFrame(predictions).to_csv(f/'fitted_observed_residuals.csv',index=False)
    if diagnostics_rows:pd.DataFrame(diagnostics_rows).to_csv(f/'count_distribution_diagnostics.csv',index=False)
    write(f/'model_registry.json',{'models':[s for s in specs() if s['unit']==unit],'actual_fit_status':states,'no_restarts':True})
    return f,effects,pd.DataFrame(statuses)
def profiles(mid,var,values):
    from association_methods.multivariate_fractional_methods import predict
    from scipy.special import expit
    m,a=load_model(mid);k=m['X_columns'].index(var);ans=[]
    for val in values:
        x=a['X'].copy();x[:,k]=val/m['X_scales'][k]
        p=predict(a['theta'],x,a['prediction'].shape[1],m['reference_category']) if a['prediction'].ndim==2 else expit(x@a['theta'])
        ans.append(np.mean(p,axis=0))
    return np.array(ans)
def figures63(f,e):
    primary=e[e.model_id.isin(primary_ids())&e.variable.isin(CORE)&e.component.isna()]
    assert len(primary)==15
    dot(f,'01-primary-scalar-AME.png','三個主要比例模型：等里局部AME；非因果、未附推論區間',primary)
    scalar=e[e.model_id.str.startswith('F-')&e.component.isna()&e.variable.isin(CORE)]
    heat(f,'02-all-eight-outcomes.png','八個原比例完整條件輪廓：不依效果挑Outcome',scalar.pivot(index='outcome',columns='variable',values='AME').reindex(columns=CORE),'固定原核心X增量','原Outcome')
    selection=e[e.model_id.str.startswith(('S1-','S2-'))&e.variable.isin(CORE)]
    selection.to_csv(f/'S1_S2_S3_bounded_comparison.csv',index=False)
    dot(f,'03-form-weight-comparison.png','相同問題之有限規格對照：權重／OLS與目標不同',e[e.model_id.str.startswith(('W-inter','W-rear','W-ped','OLS-inter','OLS-rear','OLS-ped'))&e.variable.isin(CORE)])
    for family,labels,number in [('T5',T5,4),('C4',C4,7)]:
        mid=f'M-{family}-S3-E';m,a=load_model(mid)
        fig,ax=plt.subplots(figsize=(8,4));ax.plot(labels,100*a['response'].mean(0),'o-',label='觀測等里均值');ax.plot(labels,100*a['prediction'].mean(0),'s--',label='模型擬合等里均值');ax.set_xlabel('完整互斥類別');ax.set_ylabel('事故組成（%）');ax.legend();savefig(f,f'{number:02d}-{family}-complete-profile.png',f'{family}完整組成：參照只供識別，沒有刪類別',fig)
        es=e[(e.model_id==mid)&e.variable.isin(CORE)];heat(f,f'{number+1:02d}-{family}-full-AME.png',f'{family}全類別AME：各X跨類別和為0（pp）',es.pivot(index='component',columns='variable',values='AME').set_axis(labels).reindex(columns=CORE),'原五核心增量','完整類別')
        if family=='T5':
            pooled=pd.read_csv(ROOT/POOLED);fig,axes=plt.subplots(1,2,figsize=(12,4));records=[]
            for ax,var in zip(axes,['elderly_ratio','children_ratio']):
                v=np.quantile(pooled[var],[.1,.25,.5,.75,.9]);p=profiles(mid,var,v)
                for j,label in enumerate(labels):ax.plot(v*100,p[:,j]*100,'o-',label=label)
                ax.set_xlabel(LABEL[var].split(' +')[0]+'（%）');ax.set_ylabel('等里平均擬合組成（%）');ax.legend(fontsize=8)
                records += [{'variable':var,'X_value':x,**{str(j):p[i,j] for j in range(5)}} for i,x in enumerate(v)]
            pd.DataFrame(records).to_csv(f/'T5_fixed_quantile_standardized_profiles.csv',index=False);savefig(f,'06-T5-age-profiles.png','年齡完整條件輪廓：固定其他X／原FE；無因果介入解讀',fig)
    facets=e[e.model_id.str.startswith('S4-')&e.variable.isin(CORE+['median_annotated_road_width','observed_signal_location_density','crosswalk_area_ratio'])]
    dot(f,'09-facilities-matched.png','交通設施有限補充：路寬baseline與新增版同453里',facets)
    top=e[e.model_id.str.startswith('EXT-')&~e.variable.str.startswith('district')]
    dot(f,'10-topology-supplement.png','道路拓樸補充：原主模型保持；無額外共變異數或檢定',top)
    pd.concat([e[e.model_id=='F-intersection_ratio-S3-E'],top]).to_csv(f/'topology_same_sample_comparison.csv',index=False)
    allmeta=read(OUT/'unit63_model_status.json');fig,axes=plt.subplots(1,2,figsize=(11,4));axes[0].scatter([m['parameters'] for m in allmeta],[m['diagnostics']['score_max_per_weight'] for m in allmeta]);axes[0].set_yscale('log');axes[0].axhline(1e-7,color='red',ls='--');axes[0].set_xlabel('參數數');axes[0].set_ylabel('最大score／總目標權重');axes[1].hist([m['diagnostics']['H_condition'] for m in allmeta],bins=15);axes[1].set_xlabel('Hessian condition');axes[1].set_ylabel('模型數');savefig(f,'11-numerical-qualification.png','數值資格與成功旗標分開；保留所有估計嘗試',fig)
    fig,axes=plt.subplots(1,3,figsize=(13,4))
    for ax,mid in zip(axes,['F-intersection_ratio-S3-E','F-rear_end_ratio-S3-E','F-pedestrian_collision_ratio-S3-E']):
        m,a=load_model(mid);ax.scatter(a['response']*100,a['prediction']*100,s=10,alpha=.5);ax.plot([0,100],[0,100],'k--',lw=.7);ax.set(xlabel='觀測比例（%）',ylabel='樣本內擬合比例（%）',title=LABEL[m['outcome']]);ax.set_xlim(0,100);ax.set_ylim(0,100)
    savefig(f,'12-fitted-observed.png','樣本內條件均值：不等於樣本外預測驗證',fig)
    fig,ax=plt.subplots(figsize=(9,4));means=[]
    for mid in ['F-intersection_ratio-S3-E','EXT-I2-intersection','EXT-I3-intersection','EXT-I2-JU-intersection']:
        m,a=load_model(mid);means.append([mid,*np.quantile(a['prediction'],[.1,.5,.9])])
    for i,row in enumerate(means):ax.plot(np.array(row[1:])*100,[i]*3,'o-',label='P10／中位／P90' if i==0 else None)
    ax.set_yticks(range(4),[r[0] for r in means]);ax.set_xlabel('等里擬合路口比例分布（%；不是信賴區間）');ax.set_ylabel('同456里規格');savefig(f,'13-topology-fitted-spread.png','拓樸規格比較：分布點不當信賴區間',fig)
def figures64(f,e):
    prim=e[e.model_id.isin(primary_ids())&e.variable.isin(CORE)]
    assert len(prim)==15
    dot(f,'01-primary-CMR.png','主要負擔模型：條件期望量比；非個人事故風險',prim,'CMR','CMR＝exp(β×固定增量)；區間未獲推論資格',1)
    dot(f,'02-primary-absolute-AME.png','主要模型絕對AME：同一里域、面積或offset固定',prim,'AME','等里平均期望觀測數改變／固定增量')
    mids=['P-N-freeA-S3','P-J-freeA-S3','P-N-areaTime-S3'];fig,axes=plt.subplots(1,3,figsize=(13,4))
    for ax,mid in zip(axes,mids):
        m,a=load_model(mid);ax.scatter(a['response'],a['prediction'],s=12,alpha=.5);lim=max(a['response'].max(),a['prediction'].max());ax.plot([0,lim],[0,lim],'k--');ax.set(xlabel='原觀測數',ylabel='樣本內擬合期望數',title=mid)
    savefig(f,'03-fitted-counts.png','主要PPML未達原分數門檻：下列端點僅數值診斷',fig)
    fig,axes=plt.subplots(1,3,figsize=(13,4))
    for ax,mid in zip(axes,mids):
        m,a=load_model(mid);ax.scatter(a['prediction'],a['residual_Pearson'],s=12,alpha=.5);ax.axhline(0,color='gray');ax.set(xlabel='擬合期望數',ylabel='Pearson殘差',title=mid)
    savefig(f,'04-Pearson-residuals.png','負擔殘差：異質與極端觀測保留，不據此切換NB2',fig)
    area=e[e.variable=='log_fixed_area'];dot(f,'05-free-area-gamma.png','自由面積係數：γ＝1是額外限制，不等於已檢定',area,'beta_increment','自由log面積係數γ；無合格CI不作γ＝1判定',1)
    dot(f,'06-bounded-specification-CMR.png','原核准有限負擔規格：不按效果刪除或換目標',e[e.model_id.str.startswith(('P-N-freeA-S2','P-J-freeA-S2','P-N-areaTime-S2','P-noarea'))&e.variable.isin(CORE)],'CMR','CMR；目標／面積假設逐規格揭露',1)
    dot(f,'07-original-quantity-R3.png','原人口／道路量R3：與密度設計的研究量綱不同',e[e.model_id.str.startswith('R3-')],'CMR','原量各自固定增量的CMR，不能視為相同參數',1)
    offset=e[(e.model_id=='P-J-validN-S3')&e.variable.isin(CORE)];dot(f,'08-injury-valid-N.png','受傷／有效事故offset：只對44,211筆有效紀錄的工作均值',offset,'model_implied_rate_AME','每有效事故模型均值之AME')
    stats=pd.read_csv(f/'count_distribution_diagnostics.csv');fig,ax=plt.subplots(figsize=(10,4));ax.barh(stats.model_id,stats.Pearson_over_residual_df);ax.axvline(1,color='gray',ls='--');ax.set_xlabel('Pearson χ²／剩餘df（描述診斷）');ax.set_ylabel('全部PPML規格');savefig(f,'09-dispersion-diagnostics.png','過度離散診斷保留；不是自動改負二項的規則',fig)
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    for mid in ['P-N-freeA-S3','P-N-areaTime-S3']:
        m,a=load_model(mid);axes[0].scatter(a['area'],a['prediction'],s=10,alpha=.4,label=mid);axes[1].scatter(a['area'],a['prediction']/(a['area']*a['period_years']),s=10,alpha=.4,label=mid)
    for ax in axes:ax.set_xscale('log');ax.set_xlabel('固定面積（km²；log軸）');ax.legend(fontsize=8)
    axes[0].set_ylabel('期望觀測事故總量');axes[1].set_ylabel('每年每km²期望事故數');savefig(f,'10-scale-versus-concentration.png','相同計數，不同面積假設與集中目標；沒有交通暴露分母',fig)
def notebook(unit,figure_notes=None):
    f=asset(unit);bindings=read(OUT/'analysis_input_bindings.json');source_files=[POOLED,ANNUAL,SUPP]+([ALT] if unit=='6.5' else [])
    title={'6.3':'事故組成的條件關聯','6.4':'觀測事故與受傷負擔的條件關聯','6.5':'空間推論資格、年度與穩健性'}[unit]
    cells=[nb.v4.new_markdown_cell(f"""# Background
- Author: 詹明翰、謝子詮、曾翊涵；Codex協助程式、統計與技術核對；個別人工工作待確認。
- Created At: 2026-12-03
- Research Motivation and Context (why are we interested in the findings?): 以固定456里、2024–2025資料檢視都市環境與{title}。讀取精確原始量 [Pooled](../{POOLED})、[Annual](../{ANNUAL})及[獨立拓樸層](../{SUPP})；[Pooled資料文件](../data/processed/association/taipei_association_pooled_documentation.ipynb)、[Annual資料文件](../data/processed/association/taipei_association_annual_documentation.ipynb)、[拓樸層資料文件](../data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb)。原6H／11比較／REG-S3保持。
- Main Findings and Takeaways: 見下方實際保存的效果、完整組成及反證表。點估計不代表因果、個人風險或獨立驗證；空間數值資格與實質推論分開。完整Unit6.5資格未通過時，SE／CI／p為NA，不能套用iid結果。
- Future Direction: 本批次技術閘門後依已授權路徑續行；最終人工審查後STOP，不開始Chapter7或核准新Finding。
"""),nb.v4.new_code_cell("""from pathlib import Path
import hashlib,json,sys
import numpy as np
import pandas as pd
from IPython.display import display,Image
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').is_file() and (p/'templates').is_dir())
sys.path.insert(0,str(ROOT/'finding'))
pd.set_option('display.max_columns',18)
""")]
    code=f"INPUTS={ {rel:bindings[rel] for rel in source_files}!r}\nframes={{}}\nfor rel,h in INPUTS.items():\n    p=ROOT/rel\n    assert hashlib.sha256(p.read_bytes()).hexdigest()==h,rel\n    frames[rel]=pd.read_csv(p,dtype={{'village_id':str,'population_district_code':str}},na_values=['__MISSING__'])\n    print(rel,frames[rel].shape)\n    display(frames[rel].head(10))\n"
    cells.append(nb.v4.new_code_cell(code))
    used=set(CORE+['village_id','district_name','population_district_code','year','period_years','fixed_village_area_km2'])
    for s in specs():
        if s['unit']!=unit and unit!='6.5':continue
        used.update(s['X']);used.add(s['outcome'])
    outreg=read(U61/'association_outcome_registry.json')['outcomes']
    for r in outreg:
        if r['outcome'] in used:
            used.update(r['numerator'] if isinstance(r['numerator'],list) else [r['numerator']]);used.add(r['denominator'])
    used.update(['injuries_valid_accident_count','injuries_observed_sum','osm_road_length_km','osm_major_road_length_km','mean_monthly_population',
       'r20_retained_accident_count','r20_excluded_injuries_observed_sum','r20_excluded_injuries_valid_accident_count','r20_true_count','r20_unknown_count'])
    cells.append(nb.v4.new_markdown_cell('## 全部實際使用變數摘要\n原量綱；SD ddof1、linear quantile；ID／行政區代碼依類別摘要，top10百分比分母為全部非缺失，不只top10。NA與零分開。'))
    cells.append(nb.v4.new_code_cell(f"""USED={sorted(used)!r}
for path,frame in frames.items():
    cols=[c for c in frame if c in USED or path.endswith('topology_supplementary_layer.csv')]
    cats=[c for c in cols if c in ['village_id','district_name','population_district_code','standard_village_name','year'] or not pd.api.types.is_numeric_dtype(frame[c])]
    nums=[c for c in cols if c not in cats]
    print('Summary',path)
    desc=frame[nums].describe(percentiles=[.25,.5,.75]).T.rename(columns={{'std':'SD_ddof1','count':'N'}})
    desc['missing']=frame[nums].isna().sum();display(desc)
    if 'fixed_village_area_km2' in frame:
        derived=pd.DataFrame({{'log_fixed_area':np.log(frame.fixed_village_area_km2),
            'log_area_time':np.log(frame.fixed_village_area_km2*frame.period_years),
            'log_valid_injury_N':np.log(frame.injuries_valid_accident_count.where(frame.injuries_valid_accident_count>0))}})
        print('Computational offset/free-area terms; nonpositive N remain NA')
        display(derived.describe(percentiles=[.25,.5,.75]).T)
    for c in cats:
        counts=frame[c].value_counts();den=int(frame[c].notna().sum())
        print(c,'N=',den,'missing=',int(frame[c].isna().sum()))
        display(pd.DataFrame({{'count':counts.head(10),'percent_all_nonmissing':counts.head(10)*100/den}}))
"""))
    cells.append(nb.v4.new_markdown_cell('### The actual analysis starts below\n下列程式讀取已保存的實際擬合／診斷，不重新擬合。重現估計請依batch runner與append-only ledger逐個ID執行；已保存模型只核對SHA後重用，禁止為review重跑。'))
    tables=sorted(f.glob('*.csv'))
    for i,p in enumerate(tables,1):
        if p.name in ['all_coefficients_including_FE.csv','fitted_observed_residuals.csv']:continue
        rel=p.relative_to(ROOT).as_posix();h=sha(p)
        cells += [nb.v4.new_markdown_cell(f'## 表{i} — {p.stem}\n每列N與模型目標另列；參照區為原區碼排序首區（松山區），LODO改用保留首區。完整FE係數與逐里擬合／殘差另外保存。'),
                  nb.v4.new_code_cell(f"p=ROOT/{rel!r}\nassert hashlib.sha256(p.read_bytes()).hexdigest()=={h!r}\ntable=pd.read_csv(p)\ndisplay(table)\n")]
    for i,p in enumerate(sorted(f.glob('*.png')),1):
        rel=p.relative_to(ROOT).as_posix();note=(figure_notes or {}).get(p.name,'由本次保存結果產生；原全部規格保留，未按顯著性挑選。圖中的點與分布不冒充信賴區間；未有合格推論時CI／SE／p保留NA。')
        cells += [nb.v4.new_markdown_cell(f'## 圖{i} — {p.stem}\n{note}'),nb.v4.new_code_cell(f"display(Image(filename=str(ROOT/{rel!r})))")]
    cells.append(nb.v4.new_markdown_cell('## Research qualifications and handoff\n等里目標與分母加權目標分開，AME主要仍等里。T5／C4完整類別和為1，全部AME和為0；參照只是識別。道路／人口不是交通暴露，受傷有效事故分母不是全部事故。單一城市、有限鄰域支持、行政區FE及來源時點不能提供因果或個人風險識別。正式技術報告、失敗ledger及後續空間／年度反證一起審閱。學生自行VS Code檢閱／stage／commit／push；Codex無Git寫入，教授／全組與新結果學生驗收未代認定。'))
    n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'}})
    nb.write(n,ROOT/'finding'/f'{DIRS[unit]}.ipynb')
def render(unit):
    f,e,status=stage_tables(unit)
    if unit=='6.3':figures63(f,e)
    if unit=='6.4':figures64(f,e)
    notebook(unit)
    print('Rendered',unit,len(list(f.glob('*.png'))),'figures; no fits')
def seal(unit):
    f=asset(unit);nbpath=ROOT/'finding'/f'{DIRS[unit]}.ipynb'
    record=next(r for r in read(OUT/'notebook_execution.json') if r['path']==nbpath.relative_to(ROOT).as_posix())
    assert record['clean_kernel'] and record['errors']==0 and record['sha256']==sha(nbpath)
    status=read(OUT/f'unit{unit.replace(".","")}_model_status.json');errors=[m['model_id'] for m in status if not m.get('diagnostics',{}).get('finite_reliable_point',False)]
    ledger=[r for r in read(OUT/'fit_attempt_ledger.json') if r['budget']!='synthetic' and r['specification']['unit']==unit]
    fatal=[r['model_id'] for r in ledger if r['status']=='failed_exception']
    gate={'unit':unit,'continue_authorized':False,'status':'Green' if not errors else 'Yellow',
      'failed_or_blocked_models':errors,'systemic_exception_models':fatal,'student_result_acceptance':False,
      'technical_completion_not_human_acceptance':True,'at_UTC':now(),'budget':balance(),
      'notebook_execution':record,'next_unit':'6.4' if unit=='6.3' else '6.5','no_original_protocol_revision':True}
    report=f"# Unit {unit} — {DIRS[unit]}\n\n2026-12-03；繁體中文；Mode A。技術閘門 {gate['status']}，不是學生／教授／全組驗收。\n\n實際估計{len(ledger)}次，數值合格{sum(m.get('diagnostics',{}).get('finite_reliable_point',False) for m in status)}；失敗／受阻{errors}。原模型契約與分母保持，無自動重擬或新Outcome。\n\n完整效果見effect_estimates.csv；全參數、逐里score、Hessian、完整組成與AME Jacobian已保存。SE／CI／p未由iid替代，最終資格見Unit6.5。\n\n已依技術閘門授權接續{gate['next_unit']}，新結果人工驗收Pending，正式進度74%。\n"
    (f/f'unit{unit.replace(".","")}_completion_report.md').write_text(report,encoding='utf8')
    files=[p for p in f.rglob('*') if p.is_file() and p.name!='delivery_manifest.json']+[nbpath]
    # Gate manifest binds saved model payloads required for downstream reuse.
    for m in status:
        files += list((OUT/'models').glob(m['model_id']+'_*'))+[model_path(m['model_id']).with_suffix('.json'),model_path(m['model_id']).with_suffix('.npz')]
    gate['continue_authorized']=not fatal
    write(OUT/f'unit{unit.replace(".","")}_technical_gate.json',gate);write(f/'technical_gate.json',gate)
    files=[p for p in f.rglob('*') if p.is_file() and p.name!='delivery_manifest.json']+[p for p in files if p not in f.parents and f not in p.parents]
    write(f/'delivery_manifest.json',{'stage':unit,'files':{p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in files if p.exists()},'excludes_self':True})
    checkpoint('B11' if unit=='6.3' else 'B14','Unit technical delivery and saved-state gate sealed',completed_units=['6.3'] if unit=='6.3' else ['6.3','6.4'],next_legal_work=gate['next_unit'],technical_gate=gate)
    print(gate['status'],'gate sealed',unit,'continue',gate['continue_authorized'])
if __name__=='__main__':
    if sys.argv[1]=='seal':seal(sys.argv[2])
    else:render(sys.argv[1])
