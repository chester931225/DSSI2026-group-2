"""Descriptive gap coverage and export figures. No B-to-A/C scatter or association."""
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from unit58_control import ROOT,OUT,U57,save,read,sha
from unit58_measurement import load
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10,'figure.dpi':140})
def tablefig(name,title,headers,rows,width=13):
    fig,ax=plt.subplots(figsize=(width,max(3.4,.5*len(rows)+1.8)));ax.axis('off');ax.set_title(title,fontsize=14,pad=22)
    t=ax.table(cellText=rows,colLabels=headers,loc='center',cellLoc='left',colLoc='left');t.auto_set_font_size(False);t.set_fontsize(9);t.scale(1,1.9)
    for (i,j),c in t.get_celld().items():
        c.set_edgecolor('#d0d8df')
        if i==0:c.set_facecolor('#e2edf5')
    fig.text(.02,.02,'Unit5.8｜核准方向、資料稽核與方法候選分開；沒有真實資料迴歸或直接關聯分析。',fontsize=9)
    fig.savefig(OUT/name,bbox_inches='tight');plt.close(fig)
def run():
    frames=load();p=frames['pooled'];a=frames['annual'];figs=[]
    if (OUT/'figure_manifest.json').exists():
        finish_summaries(frames)
        return
    def add(n,purpose,kind='new',sources=None):
        path=OUT/n if kind=='new' else ROOT/n
        figs.append({'path':path.relative_to(ROOT).as_posix(),'sha256':sha(path),'kind':kind,'purpose':purpose,'source_paths':sources or [],'sample':'Fixed456 S0 / annual912 or explicit conceptual illustration','inference':'Finite-population description; no CI/p-values; not method approval'})
    tablefig('01-framework.png','F+轉換：連續事故特徵為主要研究方向，分類保留其描述價值',['研究層次','歷史Revision2.1','Unit5.8確認與待決'],[['主要路線','分群＋直接關聯雙軌','TrackB直接關聯為主；尚未執行'],['描述分類','M03主／M04對照','僅在分群子研究保留主次與原名稱'],['完整方法','Chapter6待設計','Revision3.0契約及6.1執行仍未核准'],['證據關係','相同資料來源','TrackA／B並非獨立驗證']]);add('01-framework.png','Required1 architecture')
    q=pd.read_csv(OUT/'research_question_crosswalk.csv')
    tablefig('02-RQ.png','原RQ完整保留：新版編號只屬提案',['原問題','新版候選對應（R3-RQ）','工作定位'],[[r.old_RQ,str(r.proposed_RQ_ids).replace('R3-RQ','').replace(' / ','、').replace('Historical deferred; retained','暫緩；歷史保留'), '歷史延伸／預測暫緩' if r.old_RQ in ['RQ5','RQ6'] else '原描述保留；直接關聯另設計'] for r in q.itertuples()],width=12);add('02-RQ.png','Required2 RQ crosswalk')
    tablefig('03-roles.png','Dataset A／B／C角色：全部保留，實體整合不代表模型納入',['資料','原始測量','未來候選角色／限制'],[['A','時段、週末、路口、碰撞、多人受傷','原始比例outcome；非共同8類組成'],['B1＋OSM兩項','人口三核心、道路密度／major','五核心explanatory候選；非交通暴露'],['B2','觀測分區、Q及L/U','品質受限補充；五類不正規化'],['B3設施','號誌、行穿、路寬、MRT','條件補充；MRT2026晚於事故期'],['C','事故、傷亡、每有效事故與面積密度','觀測負擔outcome；兩死亡口徑分開'],['U57','完整T5/T24/C4/joint及日曆','組成outcome候選；labels僅診斷']]);add('03-roles.png','Required3 and17 dataset/core-supplement roles')
    inv=pd.read_csv(OUT/'full_variable_inventory.csv');counts=inv.groupby('preservation_status').size()
    fig,ax=plt.subplots(figsize=(9,4));ax.barh(counts.index,counts.values,color=['#557a95','#438b86','#9e7a4c','#86849b'][:len(counts)]);ax.set_xlabel('來源－欄位條目數（跨來源同名欄保留各自脈絡）');ax.set_title('完整保留清冊：沒有刪除原變數，沒有新增實質變數')
    for i,v in enumerate(counts):ax.text(v+3,i,str(v),va='center')
    ax.set_xlim(0,counts.max()*1.14);fig.tight_layout();fig.savefig(OUT/'04-preservation.png');plt.close(fig);add('04-preservation.png','Required4 complete preservation')
    tablefig('05-periods.png','來源觀測期與發布／取得日期分開：快照不產生年度變動',['來源','觀測／測量時間','限制'],[['事故／人口','2024–2025；人口每年12月','年度與pooled分開；來源存量不等於暴露'],['OSM','2025-01-01固定快照','2024／2025重複同值'],['B2','原固定法定分區快照','法定生效／歷史適用年份未知'],['號誌／行穿／路寬','來源混合日期、包裝／資源日期','不能等同實際觀測日'],['MRT','2026現況','晚於事故期；僅補充']]);add('05-periods.png','Required5 source timing')
    vars=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio','median_annotated_road_width','observed_accident_count','mean_injuries_per_accident','T5_n','C4_n']
    fig,ax=plt.subplots(figsize=(11,5));mat=np.array([[p[v].notna().sum(),a[v].notna().sum()] for v in vars]);im=ax.imshow(mat/np.array([456,912]),vmin=.98,vmax=1,cmap='YlGnBu',aspect='auto');ax.set_xticks([0,1],['Pooled N456','Annual N912']);ax.set_yticks(range(len(vars)),vars)
    for i in range(len(vars)):
        for j in range(2):ax.text(j,i,str(mat[i,j]),ha='center',va='center',color='white' if mat[i,j]/[456,912][j]>.995 else 'black')
    ax.set_title('逐變數有效N：完整骨架保留；有效分母為0與資料缺失不同');fig.colorbar(im,ax=ax,label='非缺失比例');fig.tight_layout();fig.savefig(OUT/'06-completeness.png');plt.close(fig);add('06-completeness.png','Required6 completeness')
    fig,axs=plt.subplots(1,3,figsize=(13,3.8),sharex=True,sharey=True);edges=np.arange(0,501,20)
    for ax,(lab,d) in zip(axs,[('2024',a[a.year.eq(2024)]),('2025',a[a.year.eq(2025)]),('Pooled',p)]):
        ax.hist(d.morning_peak_denominator,bins=edges,alpha=.5,label='原時間有效N');ax.hist(d.C4_n,bins=edges,histtype='step',linewidth=1.5,label='碰撞有效N');ax.set_title(lab+'｜456里');ax.set_xlabel('有效事故分母（>500另列摘要）');ax.legend(fontsize=8)
    axs[0].set_ylabel('行政里數');fig.suptitle('事故有效分母：年度較小；各特徵自己的有效N不強迫一致');fig.tight_layout();fig.savefig(OUT/'07-denominators.png');plt.close(fig);add('07-denominators.png','Required7 denominator distributions')
    other=pd.read_csv(OUT/'c4_other_collision_audit.csv');o=other[other.period.eq('Pooled')].sort_values('count')
    fig,ax=plt.subplots(figsize=(11,7));ax.barh(o.original_code.astype(str)+' '+o.official_label_from_saved_codebook,o['count'],color='#6b8fa5');ax.set_xlabel('S0共同有效Other事故紀錄數（人／車分類沿原契約）');ax.set_title('C4 Other保留異質性：已知有效碼，15筆未知不放入Other');fig.tight_layout();fig.savefig(OUT/'08-Other.png');plt.close(fig);add('08-Other.png','Required8 full original Other composition')
    hours=[f'T24_{i}_count' for i in range(24)];raw=[f'T24_{i}_raw' for i in range(24)];dist=[]
    for period,d in [('2024',a[a.year.eq(2024)]),('2025',a[a.year.eq(2025)]),('Pooled',p)]:
        for district,g in d.groupby('district_name',sort=False):
            sums=g[hours].sum().to_numpy(float);weighted=sums/sums.sum();equal=g[raw].mean().to_numpy(float)
            for hr in range(24):dist.append({'period':period,'district_name':district,'hour':hr,'villages':len(g),'valid_village_N':int(g.T24_n.gt(0).sum()),'accident_count':int(sums[hr]),'accident_weighted_share':weighted[hr],'equal_village_mean_share':equal[hr]})
    dd=pd.DataFrame(dist);dd.to_csv(OUT/'district_hourly_descriptive.csv',index=False,encoding='utf-8-sig')
    fig,axs=plt.subplots(1,2,figsize=(14,5),sharey=True);districts=p.district_name.drop_duplicates().tolist()
    for ax,metric,title in zip(axs,['accident_weighted_share','equal_village_mean_share'],['事故紀錄加權','等里平均']):
        ar=dd[dd.period.eq('Pooled')].pivot(index='district_name',columns='hour',values=metric).reindex(districts).to_numpy()*100;im=ax.imshow(ar,aspect='auto',cmap='YlOrRd',vmin=0,vmax=9);ax.set_yticks(range(12),districts);ax.set_xticks(range(0,24,3));ax.set_xlabel('小時（00–23）');ax.set_title(title)
    fig.colorbar(im,ax=axs.ravel().tolist(),label='占各自全天事故比例（%）',shrink=.8);fig.suptitle('補充原EDA缺口：十二區完整24h輪廓，兩種分母分開；非通勤或暴露');fig.subplots_adjust(left=.08,right=.89,top=.85,bottom=.12,wspace=.15);fig.savefig(OUT/'09-district-hourly.png');plt.close(fig);add('09-district-hourly.png','New EDA gap: district hourly equal vs event-weighted')
    tablefig('10-shared-denominator.png','共同分母是測量結構：本圖為公式概念圖，沒有實際相關係數',['變數組','共享／巢狀量','未來設計問題'],[['P/A、L/A、N/(tA)','共同面積A','共同1/A可能造成數學關聯；offset不是自動解法'],['高齡／幼年比','共同總人口','年齡組成及省略類別'],['T/N、各joint cell/N','各自有效事故N與閉合','不同N不強迫一致；不是8類multinomial'],['J與J/Nvalid','傷者觀測和與有效事故數','數學相依；非獨立驗證'],['Lmajor/L、L/A','Lmajor是L子集','道路表徵不是流量或VKT']]);add('10-shared-denominator.png','Required14 conceptual common-denominator')
    tablefig('11-count-ratio.png','原始計數與比例關係（公式概念圖；非臺北估計結果）',['目標','原始資料','合法比例／強制條件'],[['事故特徵','T、N有效、False、Missing','T/N；0≤T≤N；N0→NA'],['完整組成','K個互斥完整cell count','sum count=N；sum share=1（N>0）'],['Pooled','兩年T與N分別相加','(T2024+T2025)/(N2024+N2025)'],['受傷負擔','J已知值和、Nvalid','J/Nvalid；缺傷者資料不任意0'],['面積年化密度','事故N、原固定A、年數t','N/(tA)；不是交通暴露率']]);add('11-count-ratio.png','Required15 raw count/proportion relationship')
    tablefig('12-integration.png','分析準備資料整合：全部既有量，沒有新實質變數',['步驟','輸入／輸出','控制'],[['1','Final原S0 annual／pooled','歷史SHA固定；保留原490欄'],['2','U57九完整分布與日曆摘要','按village及year一對一identity join'],['3','Pooled456×829；Annual912×829','所有里保留；不做全域complete case'],['4','原494欄union＋339既有欄union','共833唯一欄；跨期異名不合併'],['5','原source／cluster／joint診斷','精確SHA與keys參照保留；不進核心模型'],['6','獨立source flags／事件cell重建核對','沒有GIS、原模型重擬或真實研究迴歸']]);add('12-integration.png','Required16 identity integration flow')
    methods=read(OUT/'chapter6_method_feasibility_registry.json')['methods']
    tablefig('13-methods.png','方法可行性 ≠ 正式核准：人工API與研究樣本分開',['方法','本機技術狀態','尚需設計'],[['OLS／Fractional／Binomial','人工邊界、HC1、AME、trial輸入可呼叫','估計目標、權重、空間／有限群組推論'],['T5／C4完整組成','categorical預測閉合已測','grouped likelihood／等里權重待驗證'],['Poisson／兩種NB','offset、零計數、收斂API可呼叫','固定alpha與估alpha不同；模型適用待決'],['Moran／行政區FE／LODO','原權重保留；人工Moran可呼叫','實際殘差定義、12區推論待決'],['Spatial HAC／Conley','尚未驗證模型相容實作','score、sandwich、距離門檻未選']]);add('13-methods.png','Required18 method feasibility')
    tablefig('14-findings-roadmap.png','Findings與Roadmap：新版定位保留原證據範圍',['項目','目前狀態','後續界線'],[['Finding01','原空間異質核准保持','核心描述'],['Finding02–04','原分類／時間／GMM核准保持','次要描述；不移植U57年度結果'],['Finding05／06','有條件學生採用；原模型範圍','非直接連續關聯／風險／因果'],['U57方法候選','未編號、未核准','不是Finding07'],['Chapter0–5','技術成果與本次修訂保留','新版5+12+15+12+9+15=68%規劃量'],['Chapter6／7／9','設計／研究／整合／交付待授權','20%／5%／7%；不是工時或人工驗收'],['Chapter8','Prediction暫緩','不開始6.1；STOP']]);add('14-findings-roadmap.png','Required19 Findings roles and20 roadmap')
    for file,purpose in [('04-hourly-original.png','Required9 complete24h and10 weekday/weekend curves'),('08-T5-profiles.png','Required11 completeT5, duration limitations'),('10-C4-profiles.png','Required12 completeC4'),('05-joint-original.png','Required13 true joint, conditional versus marginal')]:add((U57/file).relative_to(ROOT).as_posix(),purpose,'reused')
    save('figure_manifest.json',{'figures':figs,'new_count':sum(f['kind']=='new' for f in figs),'reused_count':sum(f['kind']=='reused' for f in figs),'required_visualization_count':20,'coverage':'Some figures cover two related requirements; not20 new figures','original_reused_images_unchanged':True,'conceptual_figures':['01','02','03','05','10','11','12','13','14']})
    ch3=ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis';oldfigs=[{'path':q.relative_to(ROOT).as_posix(),'sha256':sha(q)} for q in sorted(ch3.glob('*.png'))]
    save('chapter3_eda_coverage_audit.json',{'original_figures':oldfigs,'original_table':{'path':(ch3/'spatial_tables.json').relative_to(ROOT).as_posix(),'sha256':sha(ch3/'spatial_tables.json')},'coverage':[{'topic':'原比例分布／分母／空間／年度／負擔','status':'Original23 figures retained','sources':'Chapter3 spatial evidence'}, {'topic':'完整24h／T5／C4／joint／平日週末','status':'Reuse verified U57 figures4,5,8,10','sources':'U57 full distributions'}, {'topic':'Other19碼及逐區完整24h兩種權重','status':'New descriptive gap only','sources':'U58 district_hourly_descriptive.csv / c4_other_collision_audit.csv'}, {'topic':'原始人口／道路線長／面積與全部欄單變數摘要','status':'Formal Notebook complete summaries; no B-vs-A/C plots','sources':'Association datasets'}, {'topic':'都市環境對事故相關／VIF／回歸','status':'Pending Chapter6; not executed','sources':None}],'old_EDA_modified':False,'existing_variable_spatial_autocorrelation_not_residual_evidence':True})
    finish_summaries(frames)
def finish_summaries(frames):
    p=frames['pooled'];a=frames['annual']
    dd=pd.read_csv(OUT/'district_hourly_descriptive.csv');other=pd.read_csv(OUT/'c4_other_collision_audit.csv')
    # All numeric fields, one-variable summaries (no cross-quantity products/correlation).
    numeric=[];categorical=[]
    for period,d in frames.items():
        schema=read(ROOT/f'data/processed/association/taipei_association_{period}_schema.json')
        for c in schema['columns']:
            n=c['name'];s=d[n]
            if pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s) and c.get('analytical_role') not in ['identifier','metadata'] and n!='year':
                desc=s.describe(percentiles=[.25,.5,.75]);numeric.append({'period':period,'variable':n,'unit':c.get('unit'),'N':int(s.notna().sum()),'missing_N':int(s.isna().sum()),'zero_N':int(s.eq(0).sum()),'mean':float(s.mean()) if s.notna().any() else None,'min':float(s.min()) if s.notna().any() else None,'Q1':float(s.quantile(.25)) if s.notna().any() else None,'median':float(s.median()) if s.notna().any() else None,'Q3':float(s.quantile(.75)) if s.notna().any() else None,'max':float(s.max()) if s.notna().any() else None,'sd_ddof1':float(s.std(ddof=1)) if s.notna().sum()>1 else None})
            else:
                co=s.value_counts(dropna=True).head(10)
                categorical.append({'period':period,'variable':n,'N':int(s.notna().sum()),'missing_N':int(s.isna().sum()),'all_nonmissing_denominator':int(s.notna().sum()),'top10':[{'category':str(k),'count':int(v),'percent':100*v/s.notna().sum()} for k,v in co.items()]})
    save('analysis_variable_summary.json',{'numeric':numeric,'categorical':categorical,'quantiles':'linear','sd':'ddof1','categorical_percent_denominator':'all nonmissing, not top10 subtotal','no_CI_or_p_values':True})
    pp=dd[dd.period.eq('Pooled')];top=other[other.period.eq('Pooled')].nlargest(3,'count').to_dict('records')
    save('chapter3_supplementary_descriptive_evidence.json',{'new_gap':'District24h curves / equal-village versus event-weighted; full Other code inventory; completeness / denominator / raw single-variable summaries','district_hourly_table':'district_hourly_descriptive.csv','rows':len(dd),'Other_top3':top,'Other_unknown_excluded':15,'time':{'complete_hours':24,'T5_hours':[3,8,2,3,8],'weekday_weekend':'Existing condition-specific curves not traffic exposure; calendar731/523/208 days retained'},'no_B_to_A_C_results':True,'all_single_variable_summary':'analysis_variable_summary.json','high_N_over500':{lab:int(d.morning_peak_denominator.gt(500).sum()) for lab,d in [('Pooled',p),('2024',a[a.year.eq(2024)]),('2025',a[a.year.eq(2025)])]},'not_new_Finding':True})
    print({'new_figures':14,'reused':4,'district_hour_rows':len(dd),'numeric_summary_rows':len(numeric),'categorical_summary_rows':len(categorical)})
def refresh_changed_figures():
    q=pd.read_csv(OUT/'research_question_crosswalk.csv')
    tablefig('02-RQ.png','原RQ完整保留：新版編號只屬提案',['原問題','新版候選對應（R3-RQ）','工作定位'],[[r.old_RQ,str(r.proposed_RQ_ids).replace('R3-RQ','').replace(' / ','、').replace('Historical deferred; retained','暫緩；歷史保留'), '歷史延伸／預測暫緩' if r.old_RQ in ['RQ5','RQ6'] else '原描述保留；直接關聯另設計'] for r in q.itertuples()],width=12)
    inv=pd.read_csv(OUT/'full_variable_inventory.csv');counts=inv.groupby('preservation_status').size()
    fig,ax=plt.subplots(figsize=(9,4));ax.barh(counts.index,counts.values,color=['#557a95','#438b86','#9e7a4c','#86849b'][:len(counts)]);ax.set_xlabel('來源－欄位條目數（跨來源同名欄保留各自脈絡）');ax.set_title('完整保留清冊：沒有刪除原變數，沒有新增實質變數')
    for i,v in enumerate(counts):ax.text(v+3,i,str(v),va='center')
    ax.set_xlim(0,counts.max()*1.14);fig.tight_layout();fig.savefig(OUT/'04-preservation.png');plt.close(fig)
    manifest=read(OUT/'figure_manifest.json')
    for item in manifest['figures']:item['sha256']=sha(ROOT/item['path'])
    save('figure_manifest.json',manifest)
if __name__=='__main__':run()
