"""Saved-output figures, notebooks and reports. Does not fit or simulate."""
from unit65b_control import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import nbformat
from IPython.display import display

plt.rcParams.update({'font.family':'Microsoft JhengHei','axes.unicode_minus':False,'figure.dpi':120,'savefig.dpi':160,'font.size':10})
COLORS=['#2563a6','#e77f31','#459c76','#a45a9e','#a8a137','#56737b','#a34b4b','#7470b4']
def frame(name):return pd.read_csv(A/name,keep_default_na=False,na_values=[''])
def savefig(n,title,draw,figsize=(12,7)):
    fig,ax=plt.subplots(figsize=figsize);draw(fig,ax);fig.suptitle(title,fontsize=14);fig.savefig(A/f'F{n:02d}.png',bbox_inches='tight');plt.close(fig)

def figures():
    d=frame('spatial_dependence_diagnostics.csv');ivalue='I' if 'I' in d else 'Moran_I'
    def f1(fig,ax):
        dd=d.copy();dd['label']=dd.model_id+dd.component.astype(object).where(dd.component.notna(),'').astype(str).map(lambda x:(' / T5-'+x) if x else '')
        pivot=dd.pivot(index='label',columns='W',values=ivalue);im=ax.imshow(pivot,aspect='auto',vmin=-1,vmax=1,cmap='RdBu_r');ax.set_yticks(range(len(pivot)),pivot.index,fontsize=8);ax.set_xticks(range(len(pivot.columns)),pivot.columns);fig.colorbar(im,ax=ax,label='描述 Moran I；無置換 p');fig.subplots_adjust(left=.35)
    savefig(1,'Observed Data｜原 44 個殘差 Moran 位置：描述用途',f1,(13,8))
    for no,file,title in [(2,'spatial_score_correlogram.csv','Score'),(3,'spatial_influence_correlogram.csv','Influence function')]:
        dat=frame(file)
        def draw(fig,ax,dat=dat):
            for j,(mid,z) in enumerate(dat.groupby('model_id')):
                v=z.groupby('bin').normalized_cross_product.mean();ax.plot(v.index,v,'o-',label=mid,color=COLORS[j%8])
            ax.axhline(0,color='grey',lw=.8);ax.set_xticks(range(7),['0–.25','.25–.5','.5–1','1–2','2–4','4–8','>=8']);ax.set_xlabel('距離區間（km）；共用里的配對並非獨立觀測');ax.set_ylabel('平均標準化交叉乘積（不是 Pearson r）');ax.legend(fontsize=7,ncol=2)
        savefig(no,f'Observed Data｜{title} 空間輪廓：只描述，不用來選 p',draw)
    info=frame('spatial_distance_bin_information.csv').query('model_id == @d.model_id.iloc[0]') if False else frame('spatial_distance_bin_information.csv');info=info[info.model_id.eq(info.model_id.iloc[0])]
    def f4(fig,ax):
        ax.bar(info.bin,info.pair_count,color='#2563a6');ax.set_xticks(range(7),['0–.25','.25–.5','.5–1','1–2','2–4','4–8','>=8']);ax.set_xlabel('距離區間（km）');ax.set_ylabel('不重複配對數（不是有效獨立樣本數）');a=ax.twinx();a.plot(info.bin,info.distinct_villages,'o-',color='#e77f31',label='參與里數');a.set_ylabel('參與里數');ax.text(.02,.95,'原 456 里；各配對會共用行政里\n有限地理範圍與高 leverage 仍須考量',transform=ax.transAxes,va='top')
    savefig(4,'Observed Data｜距離、配對資訊與參與里數',f4)
    band=frame('spatial_bandwidth_diagnostics.csv');band=band[band.contrast_df.eq(1)]
    def f5(fig,ax):
        for j,(pc,z) in enumerate(band.groupby('contrast_id')):
            v=z[z.family.eq('wendland')].sort_values('bandwidth_m');ref=v[v.bandwidth_m.eq(1000)].coefficient_SE_DIAGNOSTIC_ONLY.iloc[0];ax.plot(v.bandwidth_m/1000,v.coefficient_SE_DIAGNOSTIC_ONLY/ref,'o-',label=pc,color=COLORS[j%8])
        ax.axhline(1,color='gray',lw=.8);ax.set_xlabel('Wendland 頻寬 km；原主要候選仍為 1km');ax.set_ylabel('診斷 SE / 原 1km 診斷 SE');ax.legend(ncol=3);ax.text(.02,.98,'DIAGNOSTIC ONLY：非正式SE，未依此選方法或做檢定',va='top',transform=ax.transAxes)
    savefig(5,'Observed Data｜頻寬敏感度：較寬不自動取得資格',f5)
    layer=read(A/'temporal_layer_validation.json');city=pd.read_csv(ROOT/layer['city_path'],parse_dates=['date'])
    def f6(fig,ax):
        ax.plot(city.date,city.accident_count,lw=.7,label='每日原始觀測件數');ax.plot(city.date,city.accident_count.rolling(28,min_periods=28).mean(),lw=2,label='28日移動平均（描述）');ax.set_ylabel('S0 事故紀錄／日');ax.legend();ax.text(.02,.95,'731日來源均有紀錄；不等於真實事故通報完整性認證',transform=ax.transAxes,va='top')
    savefig(6,'Observed Data｜731 個日曆日觀測件數',f6)
    acf=frame('temporal_dependence_diagnostics.csv');cityacf=acf[acf.series.eq('city_accident_count')]
    if cityacf.empty:cityacf=acf[acf.series.str.contains('accident_count')]
    def f7(fig,ax):
        zz=cityacf.drop_duplicates('lag_days');ax.stem(zz.lag_days,zz.ACF);ax.set_xlabel('lag（日）');ax.set_ylabel('描述 ACF；無 iid 置信帶');ax.axhline(0,color='gray',lw=.7)
    savefig(7,'Observed Data｜每日事故時間相依；ACF 不是平穩性證明',f7)
    season=frame('calendar_seasonality_descriptive.csv');series=season.series.unique()[0];ss=season[season.series.eq(series)]
    def f8(fig,ax):
        ax.remove();axes=fig.subplots(1,3)
        for a,group in zip(axes,['weekday','month','year']):
            z=ss[ss.group.eq(group)];a.bar(z.category.astype(str),z.mean_per_day,color='#2563a6');a.set_title(group);a.set_ylabel(f'{series} 每日均值');a.tick_params(axis='x',rotation=60)
        fig.subplots_adjust(wspace=.4,bottom=.2)
    savefig(8,'Observed Data｜星期、月份與年度輪廓：需另驗證時間制度',f8)
    blocks=frame('temporal_block_eligibility.csv')
    def f9(fig,ax):
        ax.axis('off');ax.text(.02,.92,'同一時間區塊必須共同涵蓋全 456 里',fontsize=16,weight='bold');ax.text(.02,.75,'每日聯合向量 → 共同日期區塊 → 同步重算分子／分母 → estimating equation',fontsize=12);ax.text(.02,.55,'候選區塊：7／14／28 日；731 日並非無限區塊資訊\n星期組成、跨年／季節與尾段處理須與推論目標一致。',fontsize=12);ax.text(.02,.28,'Deferred：本輪沒有時間 DGP calibration 或正式 bootstrap draws。\nOne-step 小擾動數值核對不等於時間涵蓋率驗證。\n永久空間異質性不會因時間重抽樣而被抽樣。',fontsize=12,color='#a34b4b')
    savefig(9,'Observed Data／方法設計｜共同時間區塊與資訊限制',f9)
    prot=read(A/'unit65b_inference_validation_protocol.json')
    def f10(fig,ax):
        ax.axis('off');lines=['Synthetic｜固定原 456 位置／X／FE／合法 N／offset；真值由人工參數設定','S0：獨立、異質且過度離散的邊際','S1：Gaussian copula，短距離 500m 指數相依','S2：Gaussian copula，4km 中長距離相依','S3：城市＋行政區共同衝擊＋個別成分','比例：Beta → Binomial／原N；T5：Dirichlet stick → Multinomial／原N','計數：Negative Binomial；精確邊際均值；不用截斷 Gaussian 比例','7模型 × 4DGP × 2真值 × 250 = 14,000 次；無巢狀 bootstrap']
        for j,line in enumerate(lines):ax.text(.02,.95-j*.115,line,fontsize=12,va='top')
    savefig(10,'Synthetic｜事前凍結的有限樣本設計',f10)
    for no,file,y,label in [(11,'monte_carlo_type1_error.csv','rejection_rate','Type I error'),(12,'monte_carlo_coverage.csv','coverage','95% coefficient/joint coverage')]:
        data=frame(file).query("truth == 'null'")
        def draw(fig,ax,data=data,y=y):
            methods=prot['comparisons'];scenarios=['S0','S1','S2','S3'];width=.09
            for j,method in enumerate(methods):
                z=data[data.method.eq(method)].groupby('scenario')[y].agg(['min','mean','max']).reindex(scenarios);x=np.arange(4)+(j-3.5)*width;ax.plot(x,z['mean'],'o',label=method,color=COLORS[j]);ax.vlines(x,z['min'],z['max'],color=COLORS[j],alpha=.7)
            ax.axhline(.05 if y=='rejection_rate' else .95,color='black',ls='--');ax.axhline(.075 if y=='rejection_rate' else .925,color='#a34b4b',ls=':');ax.set_xticks(range(4),scenarios);ax.set_ylabel(label+'（線段為11比較的最小–最大，非CI）');ax.legend(fontsize=7,ncol=4);ax.text(.02,.03,'點為跨比較平均僅供展示；資格逐 cell 判定，不按平均放行。Wilson界限另表。',transform=ax.transAxes,fontsize=9)
        savefig(no,'Synthetic｜'+label+'：原11比較完整保留',draw,(13,7))
    perf=frame('monte_carlo_se_performance.csv').query("quantity == 'coefficient' and truth == 'null'")
    def f13(fig,ax):
        for j,method in enumerate(prot['comparisons']):
            z=perf[perf.method.eq(method)];ax.scatter(z.empirical_SD,z.mean_estimated_SE,s=14,alpha=.6,label=method,color=COLORS[j])
        upper=max(perf.empirical_SD.max(),perf.mean_estimated_SE.max());ax.plot([0,upper],[0,upper],'k--',label='1:1');ax.set_xlabel('Empirical SD（Synthetic）');ax.set_ylabel('Mean estimated SE（Synthetic）');ax.legend(fontsize=8,ncol=2)
    savefig(13,'Synthetic｜估計標準誤與實際模擬波動',f13)
    gates=frame('monte_carlo_cell_gate_results.csv');gs=gates.groupby(['contrast_id','method']).all_pass.sum().unstack().reindex(columns=prot['comparisons'])
    def f14(fig,ax):
        im=ax.imshow(gs,aspect='auto',vmin=0,vmax=8,cmap='Blues');ax.set_xticks(range(len(gs.columns)),gs.columns,rotation=45,ha='right');ax.set_yticks(range(len(gs)),gs.index)
        for i in range(len(gs)):
            for j in range(len(gs.columns)):ax.text(j,i,str(int(gs.iloc[i,j])),ha='center',va='center',color='white' if gs.iloc[i,j]>4 else 'black')
        fig.colorbar(im,ax=ax,label='通過原門檻的 cell 數／8；非正式推論資格');fig.subplots_adjust(bottom=.25)
    savefig(14,'Synthetic／資格｜每個比較 × 方法的有限樣本閘門',f14)
    primary=frame('primary_hypothesis_results_v3.csv')
    def f15(fig,ax):
        ax.remove();axes=fig.subplots(1,3,gridspec_kw={'width_ratios':[1,1,1.5]});scalar=primary[primary.df.eq(1)]
        for a,z,title in [(axes[0],scalar[scalar.contrast_id.isin(['PC01','PC02','PC03','PC04'])],'比例 AME（pp）'),(axes[1],scalar[~scalar.contrast_id.isin(['PC01','PC02','PC03','PC04'])],'計數 AME（每里兩年）')]:
            a.scatter(z.effect_AME,z.contrast_id,color='#2563a6');a.axvline(0,color='gray',lw=.8);a.set_title(title);a.set_xlabel('Observed Data 條件點估計；無正式CI')
        a=axes[2]
        for pc,label in [('PC05','高齡+10pp'),('PC06','幼年+5pp')]:
            z=primary[primary.contrast_id.eq(pc)].iloc[0];v=json.loads(z.complete_composition_AME_pp);a.plot(range(5),v,'o-',label=label)
        a.set_xticks(range(5),['06–09','09–17','17–19','19–22','22–06'],rotation=45);a.axhline(0,color='gray',lw=.8);a.set_title('完整 T5 AME（pp）；正式df4檢定NA');a.legend();fig.subplots_adjust(wspace=.6,bottom=.22)
    savefig(15,'Observed Data｜原 11 比較：條件點估計保留，正式推論 NA',f15,(16,7))
    def f16(fig,ax):
        ax.axis('off');lines=['可重用：Target A／B／C、精確資料版本、score／H、RVR／GVG、失敗與預算紀錄','每個新模型必須重驗：分母／類別、有限解、相依與有效資訊、理論及有限樣本表現','不能自動移用：1km頻寬、12區cluster、SCPC、時間block或已觀測的p值','本輪：0個正式合格比較；原條件點估計可作有界描述與反證整合','Chapter7僅交接框架，未估計新模型；進度保持79%；Finding核准0']
        for i,line in enumerate(lines):ax.text(.02,.9-i*.17,line,fontsize=12,va='top')
    savefig(16,'Chapter 7｜重用框架與逐模型重驗條件（未授權執行）',f16)
    csv('figure_registry.csv',[dict(figure=f'F{i:02d}',path=(A/f'F{i:02d}.png').relative_to(ROOT).as_posix(),observed_or_synthetic='Synthetic' if 10<=i<=14 else 'Observed Data / methodology',formal_CI=False,sha256=sha(A/f'F{i:02d}.png')) for i in range(1,17)])

def summaries(frames):
    num=[];cat=[]
    for name,d in frames.items():
        for col in d:
            x=d[col];categorical=pd.api.types.is_bool_dtype(x) or not pd.api.types.is_numeric_dtype(x) or any(v in col.lower() for v in ['_id','year','weekday','month'])
            if not categorical:
                observed=x.dropna();v=observed[np.isfinite(observed)];num.append(dict(dataset=name,variable=col,N=len(observed),finite_N=len(v),positive_infinite_count=int(np.isposinf(observed).sum()),negative_infinite_count=int(np.isneginf(observed).sum()),missing=int(x.isna().sum()),mean=v.mean(),SD_ddof1=v.std(ddof=1),minimum=v.min(),P25=v.quantile(.25,interpolation='linear'),P50=v.quantile(.5,interpolation='linear'),P75=v.quantile(.75,interpolation='linear'),maximum=v.max(),summary_scope='Finite values; open-ended distance-bound infinity separately counted'))
            else:
                v=x.dropna();counts=v.value_counts(dropna=True)
                for value,n in counts.head(10).items():cat.append(dict(dataset=name,variable=col,N=len(v),missing=int(x.isna().sum()),value=str(value),count=int(n),percent_of_all_nonmissing=100*n/len(v)))
    return pd.DataFrame(num),pd.DataFrame(cat)

def notebooks():
    layer=read(A/'temporal_layer_validation.json');bindings={'pooled':{'path':'data/processed/association/taipei_association_pooled.csv','sha256':'83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17'},'daily_village':{'path':layer['date_village_path'],'sha256':layer['date_village_SHA']},'daily_city':{'path':layer['city_path'],'sha256':layer['city_SHA']}}
    pooled=pd.read_csv(ROOT/bindings['pooled']['path']);core=['village_id','district_name','population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio','observed_accident_count','injuries_observed_sum','intersection_ratio','rear_end_ratio','pedestrian_collision_ratio','fixed_village_area_km2']
    core=[c for c in core if c in pooled];datasets={'pooled_used':pooled[core],'daily_village':pd.read_csv(ROOT/layer['date_village_path']),'daily_city':pd.read_csv(ROOT/layer['city_path'])}
    # All columns in each displayed/used audit table are summarized, IDs/Boolean categorical.
    usedtables=['inference_target_comparison.csv','statistical_literature_registry.csv','effective_primary_model_bindings.csv','spatial_score_correlogram.csv','spatial_influence_correlogram.csv','spatial_distance_bin_information.csv','spatial_bandwidth_diagnostics.csv','spatial_dependence_diagnostics.csv','temporal_dependence_diagnostics.csv','calendar_seasonality_descriptive.csv','temporal_block_eligibility.csv','inference_method_comparison.csv','unit65b_simulation_design_registry.csv','monte_carlo_type1_error.csv','monte_carlo_coverage.csv','monte_carlo_se_performance.csv','monte_carlo_cell_gate_results.csv','inference_method_qualification_registry.csv','primary_hypothesis_results_v3.csv','holm_adjustment_audit_v3.csv','chapter7_inference_reuse_matrix.csv','unit65b_computational_budget.csv']
    datasets.update({f:frame(f) for f in usedtables});num,cat=summaries(datasets);num.to_csv(A/'notebook_all_used_numeric_summary.csv',index=False);cat.to_csv(A/'notebook_all_used_categorical_summary.csv',index=False)
    design_summary=[];D=dict(np.load(A/'simulation_fixed_design.npz',allow_pickle=False));prot=read(A/'unit65b_inference_validation_protocol.json')
    for m in prot['models']:
        mid=m['model_id'];meta,_,_=effective(mid);X=D[mid+'__X'];values={name:X[:,j] for j,name in enumerate(meta['X_columns'])};values['log_offset']=D[mid+'__offset']
        if m['family']!='PPML':values['original_ratio_denominator']=D[mid+'__own_N']
        for name,x in values.items():
            design_summary.append(dict(model_id=mid,variable=name,N=len(x),mean=x.mean(),SD_ddof1=x.std(ddof=1),minimum=x.min(),P25=np.quantile(x,.25),P50=np.median(x),P75=np.quantile(x,.75),maximum=x.max(),unit='Computational reporting-increment X; FE indicator0/1; original log offset or own ratio N as named',source='Frozen original design; PPML own_N placeholder excluded, work weight1 not exposure'))
    csv('notebook_fixed_design_variable_summary.csv',design_summary)
    bindings['pooled']['use_columns']=core
    csv('notebook_input_bindings.csv',[dict(dataset=k,**v) for k,v in bindings.items()]);write(A/'notebook_saved_output_pins.json',{f:sha(A/f) for f in usedtables+['notebook_all_used_numeric_summary.csv','notebook_all_used_categorical_summary.csv','notebook_fixed_design_variable_summary.csv']})
    def md(s):return nbformat.v4.new_markdown_cell(s)
    def code(s):return nbformat.v4.new_code_cell(s)
    bootstrap="""from pathlib import Path
import json, hashlib
import numpy as np
import pandas as pd
from IPython.display import display, Image
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'templates').exists())
A=ROOT/'finding/assets/taipei_statistical_inference_qualification'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(name):
    p=A/name
    if name in PINS: assert sha(p)==PINS[name],name
    return pd.read_csv(p,keep_default_na=False,na_values=[''])
PINS=json.loads((A/'notebook_saved_output_pins.json').read_text(encoding='utf-8'))
MODE='A: saved-output review'; FIT_CALLS=MC_CALLS=BOOTSTRAP_DRAWS=NEW_COVARIANCE=NEW_MORAN=0
print(MODE,'; no fit, simulation, bootstrap or covariance recomputation')
"""
    bg='''# Background

- **Author**: 詹明翰、謝子詮、曾翊涵（共同作者；DA／DE／PM為預定責任，個別人工工作待確認；Codex協助）
- **Created At**: 2026-12-03
- **Research Motivation and Context (why are we interested in the findings?)：** 重新審查固定城市的模型式推論、低維covariance資格與有限樣本表現，保留原11比較及所有歷史結果。
- **Main Findings and Takeaways：** 數值上可行不代表涵蓋率合格；完整矩陣秩不足不必阻斷低維比較。各方法仍需相依假設與設計相容性，正式11比較保持NA。
- **Future Direction：** 人工審閱有界描述與方法資格；Chapter7僅交接框架，本次不執行。

Mode A讀取本輪已保存結果。14人工方法fit、14000 MC fit已在獨立producer實際執行；Notebook乾淨review不再跑它們。Full Mode B／跨機器未驗證。
'''
    cells=[md(bg),md('## 1. Research Questions\n\n固定456里可否進行模型式推論？原數值閘門何處過嚴？哪些方法有理論、數值、有限樣本與實際設計的共同支持？'),md('## 2. Packages'),code(bootstrap),md('## 3. Original Data and Model Results'),code("bindings=read('notebook_input_bindings.csv')\ndisplay(bindings)\ndisplay(read('effective_primary_model_bindings.csv'))"),md('## 4. First 10 Rows'),code("data={}\nfor b in bindings.to_dict('records'):\n    path=ROOT/b['path']; assert sha(path)==b['sha256']\n    d=pd.read_csv(path)\n    if b['dataset']=='pooled':\n        cols="+repr(core)+"\n        d=d[cols]\n    data[b['dataset']]=d\n    print(b['dataset'],d.shape); display(d.head(10))"),md('## 5. Variable and Model Summary\n\n全部Notebook使用欄位：numeric以ddof1及linear quantile；ID／Boolean為categorical，top10百分比分母為該欄全部非缺失。'),code("with pd.option_context('display.max_rows',None):\n    display(read('notebook_all_used_numeric_summary.csv'))\n    display(read('notebook_all_used_categorical_summary.csv'))"),md('# The actual analysis starts below')]
    cells.insert(-1,code("with pd.option_context('display.max_rows',None):\n    display(read('notebook_fixed_design_variable_summary.csv'))\nprint('固定設計含全部FE及offset；數值為原展示增量座標；PPML單位工作權重不當暴露分母。')"))
    sections=[
      ('6. Inference Target','A是已實現資料描述；B固定位置與X但隨機生成空間outcomes；C固定城市、隨機重複時間路徑。B/C的不確定性不同，不能混合p。',['inference_target_comparison.csv'],[]),
      ('7. Literature Review','14篇主要來源清冊明列取得狀態及只讀摘要／部分章節的限制；沒有將摘要當定理已完整核對。',['statistical_literature_registry.csv'],[]),
      ('8. Spatial Dependence Diagnostics','Score與IF關聯的交叉乘積分箱不等於獨立配對Pearson相關。原44 Moran保持描述；14新增cov位置已用滿預算。完整rank與RVR/GVG分開。',['spatial_score_correlogram.csv','spatial_influence_correlogram.csv','spatial_distance_bin_information.csv','spatial_bandwidth_diagnostics.csv'],[1,2,3,4,5]),
      ('9. Temporal Dependence Diagnostics','來源731日均有紀錄且15組日彙總恢復原值；不等於真實通報完整。比例日擾動同時含分子及分母。時間bootstrap缺獨立時間DGP驗證，Deferred。',['temporal_dependence_diagnostics.csv','temporal_block_eligibility.csv','calendar_seasonality_descriptive.csv'],[6,7,8,9]),
      ('10. Method Qualification','修訂過嚴數值理由，不將有限地理或孤立里當不可能定理。選擇HAC進行空間MC；其他方法缺直接適用或獨立驗證而暫緩。',['inference_method_comparison.csv','inference_method_qualification_registry.csv'],[14]),
      ('11. Simulation Design','Synthetic固定原設計、合法N與offset；人工真值不用實際Outcome。四相依情境、null/alternative、250次/cell事前凍結。Beta/binomial、Dirichlet/multinomial及負二項的邊際均值精確正確，不clip Gaussian比例。',['unit65b_simulation_design_registry.csv','unit65b_computational_budget.csv'],[10]),
      ('12. Finite-Sample Results','每個cell獨立判門檻；圖中跨比較平均不當放行依據。失敗保留attempted分母，Wilson界限與MCSE揭露250次的不確定性。df4主要coverage為joint ellipsoid，AME五成分僅componentwise。',['monte_carlo_type1_error.csv','monte_carlo_coverage.csv','monte_carlo_se_performance.csv','monte_carlo_cell_gate_results.csv'],[11,12,13]),
      ('13. Formal Inference Results','原11個coefficient限制、兩個df4與Holm11保持。未取得四閘門者，正式SE／CI／Wald／raw p／adjusted p為NA。內部1只是placeholder。',['primary_hypothesis_results_v3.csv','holm_adjustment_audit_v3.csv'],[15]),
      ('14. Robustness and Method Sensitivity','頻寬只是預定診斷，不以真實p／SE挑方法。原年度、LODO、尺度與高齡深夜／晚峰反向證據保持；有限刪區範圍不是CI。',['spatial_bandwidth_diagnostics.csv'],[]),
      ('15. Research Limitations','有限MC網格不能取代理論；實際依賴過程未知。固定城市可做有假設的模型推論，現有驗證尚不足以核准原11比較。時間區塊不涵蓋永久空間異質性。原人口／道路不是交通暴露，無因果或個人風險解讀。',[],[]),
      ('16. Chapter 7 Handoff','可重用資格框架；未來每個新模型須重驗自己資料、分母、有限解、score/IF、相依、contrast及有限樣本。此處未估計Chapter7。',['chapter7_inference_reuse_matrix.csv'],[16]),
      ('17. Final Technical Handoff','本次技術交付不等於學生／教授／全組驗收；進度79%，Finding核准0，Git寫入0。交付即STOP。',[],[])]
    for title,body,tables,figs in sections:
        cells.append(md('## '+title+'\n\n'+body))
        if tables:cells.append(code('\n'.join("print("+repr(t)+"); display(read("+repr(t)+"))" for t in tables)))
        for n in figs:cells.append(code(f"display(Image(filename=str(A/'F{n:02d}.png')))"))
    cells.append(code("assert FIT_CALLS==MC_CALLS==BOOTSTRAP_DRAWS==NEW_COVARIANCE==NEW_MORAN==0\nassert len(read('primary_hypothesis_results_v3.csv'))==11\nassert read('primary_hypothesis_results_v3.csv').raw_p.isna().all()\nprint('Mode A saved-output review complete; STOP; no new computations beyond table loading.')"))
    nb=nbformat.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python'}});nbformat.write(nb,ROOT/'finding/taipei_statistical_inference_qualification.ipynb')
    # Processing/documentation notebooks verify the already executed producer, without repeating preparation.
    processing=[md('# Background\n\n- **Author**: 詹明翰、謝子詮、曾翊涵；Codex協助\n- **Created At**: 2026-12-03\n- **Data preparation purpose**: 將既有S0事故轉為日×里原11比較充分統計；不新增研究問題。\n\nProducer `unit65b_temporal_preparation.py` 已實際執行。此Notebook為Mode A核對，不重新處理原資料。'),code(bootstrap),code("layer=json.loads((A/'temporal_layer_validation.json').read_text(encoding='utf-8'))\nfor s in layer['sources']:\n    print(s)\ndisplay(pd.DataFrame([{'calendar_days':layer['calendar_days'],'source_dates_missing':layer['source_dates_missing'],'S0_count':layer['S0_count'],'original_model_fits':0}]))"),code("for path,expected in [(layer['date_village_path'],layer['date_village_SHA']),(layer['city_path'],layer['city_SHA'])]:\n    p=ROOT/path; assert sha(p)==expected\n    d=pd.read_csv(p);print(path,d.shape);display(d.head(10))\nassert layer['annual_recovery_exact']\nprint('Saved output validation only; preparation replay0, fit0')"),md('## 方法與限制\n\nrecord_id/source_year一對一接歸里，僅eligible_s0=True；原date與T5定義保持，既有兩年原CSV bytes不變。731日皆有來源紀錄，只有此已核對日曆的里日無事件填0。未知傷者不補成已知，Nvalid另計；T5完整5類與ownN，比例分子分母同時保存。全456×731=333336列，另731列城市表。原逐里pooled及annual15計數欄均可恢復。')]
    for name,cc in [('data/code/prepare_unit65b_daily_sufficient_statistics.ipynb',processing),('data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb',[md('# Daily Sufficient Statistics Documentation\n\nCreated At: 2026-12-03；Author: 詹明翰、謝子詮、曾翊涵；Codex協助。\n\n333336日×里及731日城市兩表共用文件。Source、keys、units、SHA與角色見metadata；不是新增事故研究，僅原11比較的重表達。'),code(bootstrap),code("layer=json.loads((A/'temporal_layer_validation.json').read_text(encoding='utf-8'))\ndaily=pd.read_csv(ROOT/layer['date_village_path']);city=pd.read_csv(ROOT/layer['city_path'])\nassert sha(ROOT/layer['date_village_path'])==layer['date_village_SHA']\nassert sha(ROOT/layer['city_path'])==layer['city_SHA']\nassert not daily.duplicated(['date','village_id']).any()\nassert len(daily)==731*456 and len(city)==731\nassert daily.accident_count.sum()==44212\nassert daily.filter(regex='T5_[0-4]_count').sum(axis=1).eq(daily.T5_n).all()\ndisplay(daily.head(10));display(city.head(10))"),code("numeric=read('notebook_all_used_numeric_summary.csv');categorical=read('notebook_all_used_categorical_summary.csv')\ndisplay(numeric[numeric.dataset.isin(['daily_village','daily_city'])]);display(categorical[categorical.dataset.isin(['daily_village','daily_city'])])"),md('## Domain、units與零／未知\n\n所有count為原紀錄件數或已知受傷觀測人次，不當不同人數；date為當地日期、village_id為固定研究ID。比率不可直接平均日ratio，必須聯合彙總分子分母。來源缺日不可填0；本表731日都有來源，仍不宣稱現實通報完整。不是現成bootstrap樣本或正式推論資格。')])]:
        doc=nbformat.v4.new_notebook(cells=cc,metadata=nb.metadata);nbformat.write(doc,ROOT/name)
    # Literature notes preserve partial-access honesty and separate interpretation.
    refdir=ROOT/'references/unit65b_inference';refdir.mkdir(exist_ok=True)
    for i,r in frame('statistical_literature_registry.csv').iterrows():
        text=f"# {r['title']}\n\n## Citation\n\n{r['authors']} ({r['year']}). [{r['title']}]({r['URL']}). DOI: {r['DOI'] if pd.notna(r['DOI']) else 'not verified in this bounded review'}.\n\n## Relevance to My Work\n\n本研究解讀：{r['incompatibility_or_extra_validation']}。不把摘要或部分原文審查當完整定理驗證。\n\n## Summary\n\n取得狀態：{r['access_status']}。估計量：{r['estimators']}。主要適用條件：{r['dependence_assumptions']}。漸近架構：{r['asymptotic_framework']}。非線性範圍：{r['nonlinear_scope']}。聯合限制：{r['joint_restrictions']}。\n\n此筆為有限方法閱讀紀錄；未宣稱完整證明已核對，也未由文獻標題直接核准臺北固定設計。\n"
        (refdir/f'unit65b-{i+1:02d}-{int(r["year"])}.md').write_text(text,encoding='utf-8')

def report():
    t=frame('monte_carlo_type1_error.csv');c=frame('monte_carlo_coverage.csv');g=frame('monte_carlo_cell_gate_results.csv');s=frame('monte_carlo_se_performance.csv');fail=frame('monte_carlo_failure_registry.csv');q=frame('inference_method_qualification_registry.csv');budget=frame('unit65b_computational_budget.csv');P=frame('primary_hypothesis_results_v3.csv')
    null=t[t.truth.eq('null')];co=c[c.truth.eq('null')];range_table=null.groupby('method').agg(TypeI_min=('rejection_rate','min'),TypeI_max=('rejection_rate','max'),worst_Wilson_upper=('worst_case_Wilson_high','max')).join(co.groupby('method').agg(coverage_min=('coverage','min'),coverage_max=('coverage','max'),worst_Wilson_lower=('Wilson_low','min')));range_table.to_csv(A/'method_MC_range_summary.csv')
    summary_g=g.groupby('method').agg(passed_cells=('all_pass','sum'),cells=('all_pass','size'));se=s.query("truth=='null' and quantity=='coefficient'").groupby('method').SE_ratio.agg(['min','median','max']);se.to_csv(A/'method_SE_ratio_summary.csv')
    bad=g[~g.all_pass];allpass=g.groupby(['contrast_id','method']).all_pass.all();npass=int(allpass.sum())
    text=f'''# Unit 6.5B — Statistical Inference Qualification & Finite-Sample Validation

2026-12-03；繁體中文；Mode A saved-output review。**整體Orange：點估計與數值診斷可用，原11比較未取得正式推論共同資格；技術交付後STOP。**

固定456里不是統計推論不可能的理由。Target A描述原2024–2025實現資料；Target B在固定位置與X下重複生成空間outcomes；Target C重複城市共同時間路徑。B/C涵蓋的不確定性不同，時間重抽樣不會抽到永久空間異質性，亦不能混合其p值。

原174有效模型、222次真實歷史嘗試、48個舊失敗端點、全部原資料／方法及11比較保持。本輪新真實模型／refit／bootstrap完整refit均0。新增14次人工方法fit與14000次MC人工fit（56cell各250）；估計失敗{{len(fail)}}列，完整失敗清冊保留。14個額外真實HAC位置恰好用滿，正式bootstrap family與draw0。沒有新增來源、碰撞研究、GIS、分群、NB2、Finding或Chapter7估計。

## 原閘門與理論適用性

重審14篇主要方法文獻，逐篇保存URL、取得狀態、假設、適用與不適用範圍；只得摘要或部分章節的來源不當成定理已完整驗證。Kim–Sun的一般moment spatial HAC提供有條件路徑，不等於任意固定域／強相依都有效。Shao的時間DWB以平穩向量與smooth mean條件為核心，不能直接忽略星期、季節或跨年制度。SCPC及多篇空間bootstrap框架以線性／均值或隨機位置為主，未假造對本研究非線性及df4的直接延伸。

保留數值PSD與實質推論之分；修訂三項過嚴理由：固定城市不自動否決模型式推論；1000m無鄰居仍保留kernel自身對角；完整參數矩陣奇異不一定使低維RVR／GVG無效。原11個district-cluster RVR均正且滿contrast rank，即使完整矩陣只有5／6／11秩。這不解決12群、跨區相依與有限樣本coverage。T5五成分AME閉合本來就奇異，原年齡df4係數限制維持，不反轉五成分矩陣。

## Observed Data 空間與時間診斷

原44個Moran全保留描述。另完整保存1204筆score分箱、252筆IF分箱、配對／參與里／高leverage資訊；平均交叉乘積標準化不是Pearson獨立配對相關。空間配對共用里，不能當大量獨立樣本或給iid p。原Wendland1000候選不變，原9規格加4000／8000兩規格，每模型只新增2個完整covariance，共14；121個contrast位置明列full rank與RVR、AMEvariance。較寬頻寬不自動改善coverage，也不按真實SE或p選頻寬。

既有兩份事故／歸里CSV精確SHA核對後，建立隔離日×里充分統計333336列×18欄、城市731日表。731日來源均有紀錄，S0最少每日6件；此為來源日曆完整，不是現實通報完整性認證。全部15個計數欄恢復原456pooled與912annual，S0合計44212、有效受傷事故44211保持。日比例擾動使用(A_it−q_observed_i N_it)/N_i，保留共同分子分母，不直接重抽已算pooled ratio；T5完整五類、PPML固定期間與area offset保持。ACF及星期／月份／年度只描述，不當平穩性證明或自動否決。

共同時間block候選7／14／28日已審查；若重抽，所有里須共用日期、比率共同重算分母。時間DGP涵蓋共同衝擊、serial dependence、星期、季節／跨年、有限區塊及分子分母的校準未建立，本輪選擇Deferred，而非用空間MC代替。小擾動one-step數值通過只支持局部線性計算，沒有核准時間bootstrap。

## Synthetic 設計與有限樣本結果

事前凍結原456設計／位置／FE／N／offset、原R、人工參數、seed65051203、DGP、250次/cell、數值門檻與TypeI／coverage／Wilson資格線。7模型×S0獨立、S1短距500m、S2中長距4km、S3區／城市共同衝擊×null/alternative。比例以Beta再Binomial、T5以Dirichlet stick及multinomial、計數用negative binomial；邊際均值精確對應logit／softmax／exp人工真值，不用真實outcome作真值，不clip Gaussian比例。負二項只是人工DGP，沒有執行真實NB2模型。

250次而非建議500次，係運算與資訊精度的事前有限選擇；TypeI=.05附近MCSE約.0138，因此另列Wilson95界限。每個synthetic sample只fit一次，共用8個covariance比較。14人工測試驗證解析Hessian、AME Jacobian、T5閉合與1%擾動one-step；沒有第二optimizer、失敗免費重跑或真實refit。

以下為null情境、全部11比較與4DGP的範圍；跨比較平均只畫圖，不作放行依據。

{range_table.round(4).to_markdown()}

每一比較×方法需8個null/alternative cell都達有效率≥.99、coverage≥.925且Wilson下界≥.90；null另須TypeI≤.075及Wilson上界≤.10。通過全部8cell的比較×方法共{npass}/88；尚須理論與實際相依／目標相容性。不能只挑較好情境、以多個方法投票或用MC取代漸近理論。

{summary_g.to_markdown()}

SE相對empiricalSD（各係數分量，null）：

{se.round(4).to_markdown()}

完整逐cell TypeI／power、coverage、SD、meanSE、SEbias、RMSE、CIwidth、數值失敗、MCSE與Wilson均保存。T5主要coverage是原df4 joint ellipsoid；五AME逐成分interval不是同時CI；CMR interval僅係數interval的exp轉換。失敗不從attempted分母消失，coverage視為未涵蓋，TypeI另保存invalid-as-reject最壞值。文獻與實際固定設計所需相依類別仍不充分，不能把有限模擬通過的子情境泛稱臺北已取得推論資格。

## 原11比較、Holm與研究解讀

{P[['contrast_id','hypothesis','model_id','X','df','effect_AME','CMR','raw_p','Holm_adjusted_p']].to_markdown(index=False)}

正式Wald／SE／CI／raw p／Holm p全NA；診斷SE另表明標DIAGNOSTIC ONLY。不是11個「不顯著」或「無關聯」。Holm family仍11、兩T5各df4，內部placeholder1並非實測p，NA不被刪除，也不混合B/C目標。

原合格條件點估計及反證保持：RD+5對路口+2.5373pp、major+10pp對追撞+.7415pp／路口−1.5769pp、人口密度+1萬對人車代理+.9660pp；RD對事故總量CMR1.309382、major對受傷觀測人次CMR1.062681。它們仍是有界條件描述，不是顯著性、因果或交通風險。集中模型人口CMR.981444與未調整密度正相關的目標不同；LODO人口集中11/12同向及高齡深夜／晚峰反向證據完整保持，不能宣稱完全穩健。完整T5不縮成通勤結論，受傷和不是不同人數。

## Chapter 7 準備與停止

只交付可重用推論契約、矩陣與requirements，未執行道路節點×負擔／稀有事件／夜間／群組等新模型。未來每一模型都須重驗分母、有限解、自己的score／IF、相依、support／leverage、contrast及有限樣本。沒有一種1km HAC、12區bootstrap或SCPC可直接普遍移用。可在接受正式推論限制後整合現有描述與反證；是否進Chapter7由學生另決。

原進度79%保持，83%／88%只作對應單元人工驗收後的規劃節點。Unit6.4／6.5／6.5A／6.5B與教授／全組驗收Pending，新Finding核准0；沒有Roadmap或新單元擴張。

## 預算、交付與可重現性

{budget.to_markdown(index=False)}

正式Notebook有教師Background、套件、精確SHA綁定、原及新資料實際前十筆、全部使用變數摘要、The actual analysis starts below及17主章節，16圖分清Observed Data／Synthetic。另有日充分統計處理與共用資料文件。Mode A乾淨review不重跑MC、bootstrap或covariance；Full Mode B與跨機器未驗證。逐檔SHA、clean-kernel、獨立核對及保護數以最後清冊／驗證為準。原固定ZIP、來源權利、B2、後期MRT與交通暴露限制保持，未安裝套件或改原環境／ACL／安全設定。

三共同作者詹明翰／謝子詮／曾翊涵及預定DA／DE／PM保持；Codex協助程式、統計、圖表與文件，個別人工作業未確認。Git只讀，cached origin不是即時push證據。學生自行VS Code檢閱、stage、commit、push；建議訊息：`Complete Unit 6.5B inference qualification and finite-sample validation`。

**保存交付即STOP。下一步僅人工審查資格／限制、單元驗收與是否另授權Chapter7；不自動開始6.5C／7／8／9或新方法搜尋。**
'''.replace('{len(fail)}',str(len(fail)))
    for path in [A/'unit65b_completion_report.md',A/'chapter6_final_inference_qualification_report.md',ROOT/'report/taipei-statistical-inference-qualification-completion.md',ROOT/'report/chapter6-final-inference-qualification-report.md']:path.write_text(text,encoding='utf-8')
    summary=f'''# Unit6.5B 三分鐘摘要

固定456里可有模型式推論，原「固定城市／無鄰居／完整矩陣秩不足即不行」理由已修訂。原11低維cluster限制數值都可算，但12群、跨區相依與coverage仍須驗證。

14人工方法fit與14000人工MC完成，7模型×4相依×2真值×250。人工邊際均值精確、原X／N／offset保持，不用真實outcome當真值。各方法TypeI、coverage與SE會隨相依情境改變，無法因矩陣合法直接取得臺北正式推論資格。全部正式11比較及Holm p仍NA，不等於沒有關聯。

731日來源日曆與日×里充分統計可還原原總量；時間bootstrap還缺獨立時間DGP驗證，Deferred。原條件點估計、完整T5及LODO反證保持。只交接Chapter7方法框架，不估計新模型。

進度79%、學生／教授／全組驗收Pending。Git寫入0。技術交付即STOP。
'''
    (ROOT/'report/taipei-unit65b-three-minute-summary.md').write_text(summary,encoding='utf-8')
    write(A/'chapter6_final_student_decision_handoff_v3.json',{'status':'completed_pending_student_review','overall':'Orange','formal_qualified_comparisons':0,'formal_p_all_NA':True,'numeric_gate_revisions':['Fixed city not impossibility','Isolates retain diagonal','Contrast-specific RVR/GVG instead of full-rank blanket rejection','T5 closure retained'], 'methods':'HAC diagnostic; temporal/bootstrap/SCPC deferred','MC_attempts':14000,'method_fits':14,'new_real_refits':0,'extra_real_HAC_evaluations':14,'official_progress':.79,'Unit64_65_65A_65B_final_acceptance':False,'Chapter7_authorized':False,'Finding_approval':False,'pending_decisions':['Accept finite-sample evidence and honest formal-NA scope','Review Unit64/65/65A/65B separately; decide progress only after acceptance','Whether later authorize Chapter7 bounded evidence integration','No automatic new simulation, source or optimizer search'],'Git_writes':0,'stop':True})
    ck('I14','Sixteen figure families, saved-output notebooks and Traditional Chinese reports prepared; clean review/audit pending')

if __name__=='__main__':figures();notebooks();report()
