"""Chapter7 Batch1 scientific figures, documented saved-output notebooks and reports.
No fit, covariance, simulation, bootstrap or new time-pattern analysis.
"""
from chapter7_batch1_analysis import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as colors
import nbformat

plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'figure.dpi':110,'savefig.dpi':155,'font.size':10})
C=['#2563a6','#e77f31','#459c76','#a45a9e']
LABEL={'osm_road_density':'RD +5 km/km²','osm_major_road_ratio':'MR +10pp','junction_frequency':'J/L +1 節點/km','junction_frequency_JU':'(J+U)/L +1 節點/km'}
YT={'Y1':'事故總數','Y2':'受傷觀測人次','Y3':'事故空間集中','Y4':'每件有效事故受傷負擔'}
TITLES={1:'道路總量、功能與交會結構是不同概念',2:'普通拓樸交會頻率 J/L：原 Node，非實體路口真值',3:'原道路密度與普通拓樸交會頻率',4:'道路與原人口控制變數：完整環境相關',5:'事前支持規則與高 leverage：不刪極端里',6:'J 與 J+U：替代測量定義，不是真值上下界',7:'原位置與受傷分母：未知位置獨立保留',8:'J/L 與四種負擔目標：CMR，不是事故風險',9:'加入 J/L 前後：原道路密度條件 CMR',10:'加入 J/L 前後：主要道路比例條件 CMR',11:'三種道路概念與四種負擔：條件平均百分比',12:'凍結支持的131里：J/L四分位端點標準化',13:'七個主模型的 J 與 J+U 測量敏感度',14:'路口及附近事故數：原分類，非 OSM Node 配對',15:'有效非路口事故數：與路口圖共用計數色階',16:'有效位置事故中路口比例：自有分母',17:'道路結構與位置有效／路口／非路口負擔',18:'Count–Composition Bridge：數量與比例的目標不同',19:'獨立計數模型的比例與 fractional mean 不相同',20:'年度反證：固定道路快照，實際年度人口及事故',21:'刪一行政區有限範圍：不是信賴區間',22:'證據資格：可作條件描述，正式推論仍為 NA'}

def table(path):return pd.read_csv(path)
def figure_folder(n):return DESIGN if n<=7 else BURDEN if n<=13 else LOCATION
def save(n,draw,size=(12,7)):
    fig,ax=plt.subplots(figsize=size);draw(fig,ax);fig.suptitle(TITLES[n],fontsize=14);fig.subplots_adjust(top=.88);fig.savefig(figure_folder(n)/f'F{n:02d}.png',bbox_inches='tight');plt.close(fig)

def figures():
    p,_=inputs();support=table(DESIGN/'chapter7_topology_support_diagnostics.csv');cor=table(DESIGN/'chapter7_environmental_correlations.csv');comp=table(BURDEN/'chapter7_burden_baseline_topology_comparison.csv');br=table(LOCATION/'chapter7_count_composition_bridge.csv');rob=table(DESIGN/'chapter7_all_robustness_effects.csv')
    def f1(fig,ax):
        ax.axis('off')
        for j,(name,text) in enumerate([('RD：原有效道路量／固定面積','原15類道路，km/km²；+5為展示增量'),('MR：原六類主要道路量／同一道路量','motorway／trunk／primary及其link；+10pp'),('JF：普通拓樸 Node J／相容 inclusive km','+1節點/km；不是實體路口或交通暴露')]):
            ax.text(.03,.88-j*.24,name,weight='bold',fontsize=15,color=C[j]);ax.text(.06,.77-j*.24,text,fontsize=12)
        ax.text(.03,.08,'五個原核心X＋行政區FE；自由面積或具明確分母的offset。\n固定來源與已知限制保持；沒有事故資料對應到OSM節點。',fontsize=12)
    save(1,f1)
    import geopandas as gpd
    geo=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');geo['village_id']=geo.CPTVID.astype(str);geo=geo[['village_id','geometry']].merge(p,on='village_id',validate='one_to_one');assert len(geo)==456
    def map_plot(n,col,label,vmin=None,vmax=None,cmap='viridis'):
        def draw(fig,ax):
            geo.plot(column=col,ax=ax,cmap=cmap,vmin=vmin,vmax=vmax,edgecolor='white',linewidth=.25,legend=True,legend_kwds={'label':label,'shrink':.7});ax.set_axis_off();ax.text(.01,.01,'固定原里界；456里，2024–2025事故\n道路快照2025-01-01；無暴露風險意涵',transform=ax.transAxes,fontsize=9)
        save(n,draw,(9,9))
    map_plot(2,'junction_frequency','原普通 Node／相容 inclusive road km')
    def f3(fig,ax):
        im=ax.scatter(p.osm_road_density,p.junction_frequency,c=p.osm_major_road_ratio,s=22,alpha=.7,cmap='viridis');ax.set_xlabel('原 RD（km/km²）');ax.set_ylabel('J/L（節點/km）');fig.colorbar(im,ax=ax,label='原 MR（比例）');ax.text(.02,.98,'456里；r=.471454、rho=.421067\n不同資訊不代表獨立量測或事故解釋力',transform=ax.transAxes,va='top')
    save(3,f3)
    def f4(fig,ax):
        names=[*CORE,'junction_frequency','junction_frequency_JU'];v=p[names].corr();im=ax.imshow(v,vmin=-1,vmax=1,cmap='RdBu_r');labels=['人口密度','高齡比','幼年比','RD','MR','J/L','(J+U)/L'];ax.set_xticks(range(7),labels,rotation=45,ha='right');ax.set_yticks(range(7),labels)
        for i in range(7):
            for j in range(7):ax.text(j,i,f'{v.iloc[i,j]:.2f}',ha='center',va='center',color='white' if abs(v.iloc[i,j])>.65 else 'black')
        fig.colorbar(im,ax=ax,label='Pearson r，N456；無一般iid p');fig.subplots_adjust(bottom=.18)
    save(4,f4)
    def f5(fig,ax):
        ax.remove();aa=fig.subplots(1,2);z=support.IQR_contrast_supported
        for flag,col,label in [(False,'#b9bec7','未涵蓋兩端點'),(True,C[0],'支持P25/P75')]:aa[0].scatter(support.loc[z==flag,'RD'],support.loc[z==flag,'JF'],s=18,color=col,label=label,alpha=.75)
        aa[0].set_xlabel('RD km/km²');aa[0].set_ylabel('J/L 節點/km');aa[0].legend();h=table(DESIGN/'chapter7_design_leverage.csv');h=h[h.design.eq('core_topologyTrue_freeAreaTrue_JUFalse')].sort_values('hat_leverage');aa[1].plot(range(len(h)),h.hat_leverage,'.',ms=3);aa[1].axhline(2*19/456,ls='--',color=C[1]);aa[1].set_xlabel('依 leverage 排序的456里');aa[1].set_ylabel('設計 hat leverage；全數保留');fig.subplots_adjust(wspace=.35)
    save(5,f5)
    def f6(fig,ax):
        im=ax.scatter(p.junction_frequency,p.junction_frequency_JU,c=p.uncertainty_share,s=20,cmap='magma');lim=p.junction_frequency_JU.max();ax.plot([0,lim],[0,lim],'k--',lw=.8);ax.set_xlabel('J/L 節點/km');ax.set_ylabel('(J+U)/L 節點/km');fig.colorbar(im,ax=ax,label='U/(J+U)，不是誤判率');ax.text(.02,.98,'JF差異不可當作真實漏計界限；高U里保留',va='top',transform=ax.transAxes)
    save(6,f6)
    def f7(fig,ax):
        d=table(DESIGN/'chapter7_outcome_denominator_audit.csv');x=np.arange(3);w=.19
        for j,(key,label) in enumerate([('all_accidents','全部事故N'),('position_valid','有效位置V'),('injuries_valid_accidents','受傷有效N'),('injuries_observed_sum','受傷觀測人次')]):ax.bar(x+(j-1.5)*w,d[key],width=w,label=label,color=C[j])
        ax.set_xticks(x,['兩年','2024','2025']);ax.set_ylabel('原S0紀錄／觀測人次；不能混作同一分母');ax.set_ylim(0,70000);ax.legend();ax.text(.02,.97,'位置未知：15／6／9；I+O=有效位置，未知不歸O\n受傷有效44,211與總事故44,212分開',va='top',transform=ax.transAxes)
    save(7,f7)
    def f8(fig,ax):
        z=comp[comp.variable.eq('junction_frequency')];ax.scatter(z.new_CMR_percent,range(4),s=65,color=C[0]);ax.axvline(0,color='gray',lw=.8);ax.set_yticks(range(4),list(YT.values()));ax.set_xlabel('J/L+1節點/km：條件平均百分比 100×(CMR−1)；無CI')
        for j,r in enumerate(z.to_dict('records')):ax.annotate(f"CMR {r['new_CMR']:.6f}",(r['new_CMR_percent'],j),xytext=(6,8),textcoords='offset points')
        ax.margins(x=.3)
    save(8,f8)
    for n,var in [(9,'osm_road_density'),(10,'osm_major_road_ratio')]:
        def draw(fig,ax,var=var):
            z=comp[comp.variable.eq(var)];x=np.arange(4);ax.scatter(z.old_CMR_percent,x-.1,s=55,label='原基準',color=C[0]);ax.scatter(z.new_CMR_percent,x+.1,s=55,label='加J/L',color=C[1]);ax.axvline(0,color='gray',lw=.8);ax.set_yticks(x,list(YT.values()));ax.set_xlabel(LABEL[var]+'：100×(CMR−1)；無正式CI');ax.legend();ax.text(.02,.03,'原樣本、分母及offset相同；係數差不證明中介或機制',transform=ax.transAxes)
        save(n,draw)
    def f11(fig,ax):
        data=np.array([[comp[(comp.topology_id=='C7B-'+k+'-JF')&comp.variable.eq(v)].new_CMR_percent.iloc[0] for k in Y] for v in ROADS]);im=ax.imshow(data,cmap='RdBu_r',vmin=-50,vmax=50,aspect='auto');ax.set_xticks(range(4),list(YT.values()),rotation=15);ax.set_yticks(range(3),[LABEL[v] for v in ROADS]);fig.colorbar(im,ax=ax,label='條件平均百分比；各自展示增量不同')
        for i in range(3):
            for j in range(4):ax.text(j,i,f'{data[i,j]:+.2f}%',ha='center',va='center')
        fig.subplots_adjust(left=.22,bottom=.18)
    save(11,f11)
    def f12(fig,ax):
        z=table(BURDEN/'chapter7_burden_support_standardization.csv');ax.remove();aa=fig.subplots(2,2)
        for a,(r,label) in zip(aa.ravel(),zip(z.to_dict('records'),YT.values())):
            a.plot([r['JF_low'],r['JF_high']],[r['mean_low'],r['mean_high']],'o-',color=C[0]);a.set_title(label+f"：差{r['finite_mean_difference']:.3f}");a.set_xlabel('J/L 節點/km');a.set_ylabel('標準化觀測計數／里／兩年')
        fig.subplots_adjust(hspace=.65,wspace=.4,bottom=.12)
    save(12,f12,(13,9))
    def f13(fig,ax):
        ju=rob[(rob.scope=='JU')&rob.variable.eq('junction_frequency_JU')];x=np.arange(len(ju));ax.scatter(100*(ju.parent_CMR-1),x-.1,label='J/L',color=C[0]);ax.scatter(ju.CMR_percent,x+.1,label='(J+U)/L',color=C[1]);ax.set_yticks(x,ju.parent);ax.axvline(0,color='gray',lw=.8);ax.set_xlabel('每+1節點/km：條件平均百分比；不同測量定義');ax.legend();fig.subplots_adjust(left=.23)
    save(13,f13,(12,8))
    vmax=max(p.intersection_count.max(),p.nonintersection_count.max());map_plot(14,'intersection_count','路口及附近事故紀錄／兩年',0,vmax,'YlOrRd');map_plot(15,'nonintersection_count','有效非路口事故紀錄／兩年',0,vmax,'YlOrRd');map_plot(16,'intersection_ratio','I / (I+O)，不含15件位置未知',0,1,'viridis')
    def f17(fig,ax):
        data=br[['V_CMR_percent','I_CMR_percent','O_CMR_percent']].to_numpy();im=ax.imshow(data,cmap='RdBu_r',vmin=-35,vmax=35,aspect='auto');ax.set_xticks(range(3),['位置有效V','路口I','非路口O']);ax.set_yticks(range(3),[LABEL[v] for v in ROADS]);fig.colorbar(im,ax=ax,label='100×(CMR−1)；全部456里，無CI')
        for i in range(3):
            for j in range(3):ax.text(j,i,f'{data[i,j]:+.2f}%',ha='center',va='center')
        fig.subplots_adjust(left=.22)
    save(17,f17)
    def f18(fig,ax):
        ax.remove();aa=fig.subplots(1,2,gridspec_kw={'width_ratios':[1.5,1]});x=np.arange(3)
        for k,col in enumerate(['V','I','O']):aa[0].scatter(br[col+'_CMR_percent'],x+(k-1)*.13,label=col,color=C[k])
        aa[0].set_yticks(x,[LABEL[v] for v in ROADS]);aa[0].set_xlabel('計數條件平均百分比');aa[0].legend();aa[1].scatter(br.fraction_AME_pp,x,color=C[0]);aa[1].set_yticks(x,['RD','MR','JF']);aa[1].set_xlabel('等里 fractional AME（pp）')
        for a in aa:a.axvline(0,color='gray',lw=.8)
        fig.subplots_adjust(left=.17,wspace=.45)
    save(18,f18,(14,7))
    def f19(fig,ax):
        d=table(LOCATION/'chapter7_location_model_additivity_diagnostics.csv');ax.remove();aa=fig.subplots(1,2);aa[0].scatter(d.fractional_conditional_mean,d.count_implied_fraction,s=16,alpha=.6);aa[0].plot([0,1],[0,1],'k--');aa[0].set_xlabel('等里 fractional conditional mean');aa[0].set_ylabel('μI/(μI+μO)');aa[1].hist(d.V_minus_I_plus_O,bins=35,color=C[0]);aa[1].set_xlabel('μV−(μI+μO)，件／里／兩年');aa[1].set_ylabel('里數');fig.subplots_adjust(wspace=.4)
    save(19,f19)
    def f20(fig,ax):
        ax.remove();aa=fig.subplots(2,2)
        for a,parent,label in zip(aa.ravel(),['C7B-Y1-JF','C7L-I-JF','C7L-O-JF','EXT-I2-intersection'],['全部事故','路口','非路口','等里路口比例']):
            z=rob[(rob.scope=='annual')&rob.parent.eq(parent)&rob.variable.isin(ROADS)]
            for j,var in enumerate(ROADS):
                zz=z[z.variable.eq(var)].sort_values('period');a.plot(zz.period.astype(str),zz.AME if parent.startswith('EXT') else zz.CMR_percent,'o-',label=LABEL[var],color=C[j])
            a.set_title(label);a.set_ylabel('AME pp' if parent.startswith('EXT') else '100×(CMR−1)');a.axhline(0,color='gray',lw=.8);a.legend(fontsize=8)
        fig.subplots_adjust(hspace=.5,wspace=.4)
    save(20,f20,(14,9))
    def f21(fig,ax):
        d=table(DESIGN/'chapter7_lodo_range_summary.csv');ax.remove();aa=fig.subplots(2,2)
        for a,parent,label in zip(aa.ravel(),['C7B-Y1-JF','C7L-I-JF','C7L-O-JF','EXT-I2-intersection'],['全部事故','路口','非路口','等里路口比例']):
            z=d[d.parent.eq(parent)&d.variable.isin(ROADS)].set_index('variable').loc[ROADS]
            for j,(_,r) in enumerate(z.iterrows()):a.plot([r.minimum,r.maximum],[j,j],'-',lw=3,color=C[j]);a.plot(r.full_AME,j,'D',color='black');a.text(r.maximum,j+.15,f'{r.direction_preserved_N}/12同向',fontsize=8)
            a.set_yticks(range(3),['RD+5','MR+10pp','JF+1']);a.set_title(label);a.set_xlabel('AME pp' if parent.startswith('EXT') else 'AME 件／里／兩年');a.axvline(0,color='gray',lw=.8);a.margins(x=.3)
        fig.subplots_adjust(hspace=.5,wspace=.4)
    save(21,f21,(15,9))
    def f22(fig,ax):
        ax.axis('off');lines=['可描述：J/L與路口件數較明顯；總負擔額外關聯較小，原RD仍為正。','主要反證：非路口JF刪北投反向；JU定義使非路口效果明顯增大。','目標有別：路口比例增加，可伴隨兩類件數同增且幅度不同。','數值資格：73新模型、4小型人工測試；原門檻不變；修復0。','正式資格：SE／CI／Wald／LR／p均NA；沒有顯著性或因果結論。','建議：有限7.4／7.5提案供審查；7.7時間推論另授權；本批次STOP。']
        for j,line in enumerate(lines):ax.text(.02,.92-j*.15,line,fontsize=12,va='top',color=C[0] if j<2 else '#30343b')
    save(22,f22,(14,7))
    csv('chapter7_figure_registry.csv',[dict(figure_id=f'F{n:02d}',title=TITLES[n],path=(figure_folder(n)/f'F{n:02d}.png').relative_to(ROOT).as_posix(),sample='456 villages; F12 frozen131 supported villages; annual/LODO own sample as labeled',formal_CI=False,sha256=sha(figure_folder(n)/f'F{n:02d}.png')) for n in range(1,23)])

def compact_tables():
    c=table(BURDEN/'chapter7_burden_baseline_topology_comparison.csv');out=[]
    for key,label in YT.items():
        z=c[c.topology_id.eq('C7B-'+key+'-JF')].set_index('variable');j=z.loc['junction_frequency'];rd=z.loc['osm_road_density'];mr=z.loc['osm_major_road_ratio'];out.append({'Outcome':label,'J/L CMR':j.new_CMR,'J/L count AME':j.new_AME,'J/L rate AME':j.new_rate_AME,'原 RD CMR':rd.old_CMR,'新 RD CMR':rd.new_CMR,'原 MR CMR':mr.old_CMR,'新 MR CMR':mr.new_CMR})
    burden=pd.DataFrame(out);burden.to_csv(BURDEN/'chapter7_burden_main_comparison_table.csv',index=False)
    br=table(LOCATION/'chapter7_count_composition_bridge.csv');loc=[]
    for r in br.to_dict('records'):loc.append({'Variable':LABEL[r['variable']],'位置有效V CMR':r['V_CMR'],'路口I CMR':r['I_CMR'],'非路口O CMR':r['O_CMR'],'路口比例 AME pp':r['fraction_AME_pp']})
    location=pd.DataFrame(loc);location.to_csv(LOCATION/'chapter7_location_main_comparison_table.csv',index=False)
    return burden,location

def decisions():
    evidence=[
        dict(question='FRQ1 交會結構額外資訊',result='JF+1：N CMR1.030091、受傷1.033344；RD仍約1.299',meaning='額外條件描述較小但保留；未取代道路量',counterevidence='JU使N乘數1.056263；非獨立量測驗證',decision='保留JF作有限核心補充',formal_inference=False),
        dict(question='FRQ2 量／集中／有效事故負擔',result='JF集中CMR1.103201；每有效事故受傷1.002514',meaning='不同條件目標，後者相對小',counterevidence='MR集中加入JF後由負轉正；近零分母模型不報誇大相對變化',decision='總量與集中分開；不優先擴張傷害嚴重度問題',formal_inference=False),
        dict(question='FRQ3 Count–Composition',result='JF：I+4.2389%、O+0.9717%、fraction+1.6515pp',meaning='比例較高伴隨兩類計數皆正但幅度不同，非已證明替代',counterevidence='O年度2024約+0.0674%；LODO一次反向；JU下O+4.8001%',decision='優先有限位置×時間提案，保留反證',formal_inference=False),
        dict(question='FRQ4 定義／年度／區域',result='N/I/fraction JF刪區12/12正；O11/12',meaning='不能宣稱所有結果完全穩健',counterevidence='MR fraction僅7/12同向；O替代定義明顯變動',decision='減弱功能比例與非路口JF的單向故事',formal_inference=False)]
    csv('chapter7_batch1_evidence_matrix.csv',evidence)
    posters=[
        dict(candidate_id='P01',question='道路總量與交會結構是否相同？',numerical_result='RD–JF r=.471454；JF+freeA maxVIF5.868，滿秩N456',meaning='可區分量與結構的有限條件描述',limitation='OSM Node非真值、共同道路分母、支持131里',source='F01–F06；道路核對與設計CSV',presentation='概念圖＋散點；避免顯著性星號',future77_need='若延伸事故推論，逐模型重驗',Finding_approved=False),
        dict(candidate_id='P02',question='JF能否補充事故總負擔？',numerical_result='N CMR1.030091；原/新RD1.309382/1.299476；支持IQR約+9.067件',meaning='額外關聯保留且小於RD展示增量；兩增量不可等同',limitation='條件描述非因果、非暴露風險；JU敏感度',source='F08–F13；Y1模型與131里標準化',presentation='同樣本CMR對照及有限支持標準化',future77_need='N主模型及新增道路對比需時間資格驗證',Finding_approved=False),
        dict(candidate_id='P03',question='較高路口比例對應哪種件數變動？',numerical_result='JF+1：I+4.2389%、O+0.9717%、路口fraction+1.6515pp',meaning='兩類皆正的點估計，I相對較大；比例不是總量',limitation='模型目標不同，不作正式差異檢定或替代機制',source='F14–F19；Count–Composition Bridge',presentation='件數與比例分面；明確各自分母',future77_need='I/O/fraction聯合score對比須另驗證',Finding_approved=False),
        dict(candidate_id='P04',question='哪些反證改變研究主軸？',numerical_result='O JF LODO−.091953至+.664936件，11/12同向；JU CMR1.048001',meaning='非路口關聯受地區與不確定Node定義影響',limitation='有限刪區範圍非CI；JU不是上界',source='F13、F20–F22；全敏感度CSV',presentation='主結果與反證並排',future77_need='優先辨識資料測量與時間變異限制，不能以bootstrap消除',Finding_approved=False)]
    csv('chapter7_batch1_poster_candidate_registry.csv',posters)
    checkpoint('P14','Four evidence questions and at mostfour poster candidates saved; no Finding approval or final poster')
    return evidence,posters

def future():
    options=[
        {'option':'最小必要','unit74':'完整T5加入RD/MR/JF的單一等里組成模型','unit75':'五時段×位置二類的完整10類組成模型','new_specifications_proposed':2,'repair_cap':'另議','benefit':'直接回答道路結構的時間及位置分布，模型最少','limit':'細分里×時段合法分母與零值尚未審查；無實證結果或推論資格'},
        {'option':'建議範圍','unit74':'完整T5主模型＋一個預先定義的平假日二類模型','unit75':'完整TL10主模型＋JU替代定義＋兩個年度TL10','new_specifications_proposed':6,'repair_cap':'另議','benefit':'以完整組成回答核心，保留主要測量與年度反證','limit':'日期類型及觀測日數契約先凍結；不另展開所有邊際；同來源非獨立驗證'},
        {'option':'完整擴充','unit74':'T5及平假日二類主／JU／兩年度，共8個','unit75':'TL10與一個平假日×位置4類完整組成，各主／JU／兩年度，共8個','new_specifications_proposed':16,'repair_cap':'另議','benefit':'覆蓋時間、日期類型與位置聯合目標','limit':'模型多、稀疏分母與共同來源依賴較重；不因本輪正結果自動採用'}]
    ready={'status':'Design handoff only; no7.4–7.8 empirical work','why_time':'JF與I和fraction較明顯而O較弱／敏感；值得提出完整時間與位置組成問題，不能由目前結果推定尖離峰差異','gates':['原日×里資料精確ID／分母','T5與TL10完整閉合及合法零值','平假日定義與日數／假期來源先核准','每模型X rank/曲率與來源期相容','事前預算／停止／對比凍結'],'options':options,'recommended_for_student_review':'建議範圍6個規格；尚未授權，若分母不合格縮為最小範圍','unit76_X_only_selection_rules_proposed':['在RD與JF五分位交叉層內按village_id排序事前選取','地理區域平衡、U比例與leverage作事前展示分層；不得依事故殘差或效果挑例'],'actual_cases_selected':0,'decision_matrix':{'A':'條件負擔較明確且主要反證有限→提案完整時間／位置','B':'位置組成較強、總量額外效果較小→優先位置×時間','C':'總量關聯且I/O相近→保留道路負擔','D':'效果小或不穩→降低JF或該目標權重','E':'資料／數值不合格→停止受影響模型'},'current_assessment':'B為主要研究優先序，兼有A的N/I正向與D的O測量／刪區敏感度；不是顯著性分類','no_external_policy_threshold':True,'approved':False}
    write(DESIGN/'chapter7_unit74_75_readiness.json',ready)
    reg=pd.read_csv(DESIGN/'chapter7_model_result_resolution_registry.csv')
    write(DESIGN/'chapter7_temporal_inference_handoff.json',{'status':'Deferred to7.7; current formal inference not qualified','priority_model_IDs':['C7B-Y1-JF','C7L-I-JF','C7L-O-JF','EXT-I2-intersection'],'saved_new_models':reg.to_dict('records'),'reused_fraction_reference':read(DESIGN/'chapter7_protocol_binding.json')['files'],'future_contrast_registry':'chapter7_future_contrast_registry.csv','saved_fields':['X,theta,response,weights,offset,sample_ids,district_codes,area,period_years,own_N,score,H,prediction','analytic AME G and rate G; reporting increments and CMR exp transform','source record/year/village/date mapping; exact731-date predecessor layer'],'target_definitions':'Time-process variation conditional on fixed city/X must be separated from spatial superpopulation and finite observed descriptive targets','future_necessary_validation':['Joint resampling of same date blocks across456 villages','Synchronous own numerator/denominator and offset reconstruction','Calendar/season/year and fixed-road limits','All new models/domain/rank and temporal finite-sample calibration','One-step vs complete-refit accuracy under an explicitly approved budget','Keep formal quantities NA unless substantive and numerical qualification both established'],'forbidden_current':['No draws','No covariance re-selection','No newMC','No7.7 inference'],'full_bootstrap_executed':0})
    return ready

def md_table(d):return d.to_markdown(index=False,floatfmt='.6g')

SUMMARY='本批次已完成Unit7.1–7.3的隔離資料、73個新模型、同樣本比較與反證交付；4次小型人工方法測試通過，沒有修復或失敗。交會頻率J/L在控制原五項X、行政區與面積後，仍提供有限的額外條件關聯：每增加1節點/km，事故總數與受傷觀測人次的條件平均約增加3.01%與3.33%，原道路密度關聯仍保留。路口事故數約增加4.24%、非路口約0.97%，與等里路口比例增加1.65pp可作相容但不同目標的描述，不能解釋為事故轉移。非路口效果在刪北投後反向，且改用J+U後明顯增大；主要道路比例的路口比例關聯亦不穩定。建議將有限的完整時間與位置組成列為下一階段審查提案，降低單向非路口及嚴重度故事的優先序。OSM節點不是真實路口真值，缺交通暴露；固定城市的可靠推論資格未建立，SE、CI、Wald與p均為NA。正式進度維持75%，候選不是新Finding，7.4以後尚未執行。'

def reports():
    bt,lt=compact_tables();ev=table(DESIGN/'chapter7_batch1_evidence_matrix.csv');post=table(DESIGN/'chapter7_batch1_poster_candidate_registry.csv');ready=read(DESIGN/'chapter7_unit74_75_readiness.json');rob=table(DESIGN/'chapter7_all_robustness_effects.csv');lodo=table(DESIGN/'chapter7_lodo_range_summary.csv');audit=read(LOCATION/'chapter7_location_ratio_estimand_audit.json');support=read(DESIGN/'chapter7_standardization_support_contract.json');budget=read(DESIGN/'chapter7_model_budget_audit.json')
    main='''# Chapter 7 Batch 1 — Units 7.1–7.3 Completion Report

2026-12-03；繁體中文；Mode A saved-output review。**技術交付待學生審查；正式進度75%；保存交付即STOP。**

## A. Executive Summary

'''+SUMMARY+'''

## B. Unit 7.1 — Research Design

學生已接受Chapter6的Orange限制並有條件驗收，結束空間推論方法搜尋；原174個有效Model ID、222次真實嘗試、14,000 MC及11項正式NA保持。Roadmap4.0將0–6章配置75%、第7章15%、第8／9章各5%；舊88%為歷史配置，不是撤回成果。本輪完成不自動分配7.1–7.3權重或人工驗收。正式中英文題目保持，新聚焦題目只供Chapter8審查。

新研究是受前序結果啟發的聚焦探索延伸，並非原研究預註冊。FRQ1–4依序問JF額外資訊、四負擔尺度、位置件數與比例、定義／年度／區域反證。RD為原effective L/A；MR為原六類major effective L/同一L；JF為原普通Node J/相容inclusive L。原15道路類別及motorway、motorway_link、primary、primary_link、trunk、trunk_link六類保持。原／相容路長最大相對差約1.01e-13，僅儲存精度，無須新增重複長度模型；不能外推成一般邊界政策恆等。J+U不是路口真值上界；相容分母恆等式只在相同L與A成立。

456里、12區、兩年912列；44,212筆原S0事故中，位置有效44,197=路口26,899+非路口17,298，未知15獨立保留。受傷觀測和58,663、受傷有效事故44,211分開。2024位置有效21,914、未知6；2025有效22,283、未知9。原A8、TL10、日×里與source key逐列核對；當次時間皆有效，不能推論所有來源永遠相同。未因碰撞類型篩位置分母。合法count零值保留；2025的零位置分母只在fraction排除，count仍456里。原分類包含路口附近，沒有把事故配對到OSM Node。

六個X設計均滿秩；JF加自由logA最大連續VIF5.867998，無自由A為2.990379。原五X、行政區與高leverage里保留。JF與RD r=.471454、rho=.421067，不代表獨立測量。事前以同區、五控制z距離≤2的最多10鄰里、至少8鄰里及兩JF端點皆在局部區間定義支持；131里、11區支持P25=6.177314至P75=9.580224（IQR3.402910），只在這131里標準化。JF+1局部區間支持257/456；全樣本AME為局部導數，不能當全市可行介入。此操作性區間不證明joint positivity。

十份研究契約、73規格、數值門檻、支持、預算與停止條件均在首個模型前封存。原7個基準／fraction精確比對sample、X、response、FE、weights及offset後重用；bridge0、長度敏感度0有明確不適用理由。模型控制原人口三項、RD、MR及原區碼FE；full sample參照63000010，LODO依保留區碼重定參照但不改投影。Count工作權重為1，own denominator與offset分開。PPML先查正計數列滿參數秩的有限解充分條件；原score/W≤1e-7、H最小值/W>1e-10、condition<1e12、|θ|≤25等門檻不變。

## C. Unit 7.2 — Road Network & Accident Burden

'''+md_table(bt)+'''

全部N456且數值合格。RD展示增量+5 km/km²、MR+10pp、JF+1節點/km。CMR=exp(展示增量係數)，CMR百分比=100×(CMR−1)；局部AME是導數乘增量，與有限變化不同。count AME依序為事故件／里／兩年、受傷觀測人次／里／兩年、事故件／里／兩年、受傷觀測人次／里／兩年；第三列另報件／年／固定km²的模型率AME，第四列另報觀測受傷人次／受傷有效事故。自由logA與固定offset研究目標不同，人口／面積／道路皆非交通暴露。

同樣本全部原五X與JF的係數、原始尺度、CMR、百分比、count／rate AME及絕對差保存CSV。相對改變以原係數絕對值作分母，原值<.01或轉向時抑制；例如集中模型MR原−2.5077%變+8.2700%，不能報成單一巨大改善百分比。原RD事故總量CMR從1.309382到1.299476、AME26.1350到25.3987，方向保持；這些差異不識別混淆、機制或中介。

131支持里JF由P25至P75的模型標準化平均，事故數85.4188→94.4860（+9.0672件），受傷觀測人次112.3249→125.5888（+13.2639）；集中模型count+28.8781件、rate+58.8998件／年／km²；有效事故受傷count+1.07988人次、rate+0.011309人次／有效事故。各保留自己的控制與offset，不是兩個實際觀測組的差，也不是政策效益。JF總量關聯幅度小於本研究RD展示增量，但增量單位不同，不作效果大小排名的正式比較。

## D. Unit 7.3 — Intersection & Nonintersection

以下前三欄為條件平均乘數CMR，最後一欄為等里fraction AME（pp）；各增量見變數欄。六個baseline／topology count均數值合格，完整五X比較另CSV。

'''+md_table(lt)+f'''

JF的路口點估計相對較大；兩類件數皆為正，不能把比例上升說成非路口件數必然下降。RD的兩類件數皆正；MR在計數條件平均為正，但等里路口fraction僅+0.088551pp且刪區不穩，不應寫成穩定提高路口比例。跨模型係數大小不同不是正式異質性檢定；計數含自由面積、fraction遵原REG-S3無自由A，估計權重／目標亦不同。

城市觀測事故加權I/V={audit['observed_city_accident_weighted_ratio']:.6f}；觀測等里比例={audit['observed_equal_village_ratio']:.6f}；等里fraction預測={audit['equal_village_fractional_prediction']:.6f}；等里平均μI/(μI+μO)={audit['equal_village_count_implied_ratio']:.6f}；總預測計數之比={audit['ratio_of_aggregate_predicted_counts']:.6f}。均值相近源自不同校準與加權，不能互換估計目標。獨立模型μV−(μI+μO)最大絕對差{audit['maximum_absolute_additivity_error']:.6f}件、RMSE{audit['additivity_RMSE']:.6f}；全市平均差接近零不等於逐里加總成立。本輪沒有強迫獨立模型預測閉合。

## E. Robustness

J+U替代定義7個規格皆合格：JF與JU對N的CMR為1.030091／1.056263，I為1.042389／1.060675，O為1.009717／1.048001。方向相同但O幅度明顯改變；U與通行標籤／地理集中有關，不能把寬鬆定義當真值或成功確認。每有效事故受傷模型RD在JU後由微正轉微負，對近零效果不作方向強敘事。

8個年度規格與48個LODO均合格。2024／2025 N的JF CMR1.025514／1.034646；I1.041027／1.043745；O1.000674／1.018742；fraction AME1.700355／1.549071pp。原B2/B3快照重複、人口用真年度，不能說道路變化造成年度差異。比例2025為455里，計數456；一年AME與兩年AME不直接當穩定性差值，CMR較可比但仍不同投影。

JF LODO：N AME2.080768–3.578801件、I2.021860–2.989706件、fraction1.374461–1.829040pp，皆12/12同向；O−0.091953–0.664936件，刪北投反向、11/12同向。MR的fraction−0.479447–0.456337pp、僅7/12同向。這些為有限刪區範圍，不是CI，不是預測交叉驗證，不刪不利行政區。七個新主count的原四W Pearson殘差Moran共28描述位置保存，無置換p；殘差相依不因數值合格消失。

本輪73新模型、4小型人工方法測試、失敗0、修復0；全部原數值門檻保持。數值滿秩與正曲率不等於可靠coverage；正式SE／CI／Wald／LR／raw p／Holm p全部NA，無新顯著性家族、MC或bootstrap。完整反證、樣本、逐列score／H與解析AME Jacobian均封存。

## F. Research Interpretation

1. **交會頻率有額外資訊嗎？** 有限條件描述顯示總量約+3%、路口約+4.24%／節點每km，足以保留作聚焦補充；沒有新增獨立驗證、預測或因果證據。
2. **RD需修訂嗎？** 原主結果不覆寫。新同樣本條件結果仍為正，幅度略減；集中模型的改變較大，應清楚區分自由面積、固定面積offset與fraction目標。
3. **MR地位改變嗎？** 功能組成保留為核心道路概念；其對路口比例近零／刪區不穩，停止把它講成單向路口比例故事。計數關聯可描述，不以係數調整解釋中介。
4. **位置關聯有實質意義嗎？** 支持把較明顯的I與fraction作有限下一階段問題；O的測量及區域敏感度限制普遍性。沒有外部政策閾值或交通暴露，不能宣稱安全改善效益。
5. **海報主軸？** 道路量與結構、同樣本負擔、件數與比例、主要反證四個候選，審查後才決定，不核准Finding。
6. **哪些不再投入？** 不再搜尋空間推論方法；不在此擴張碰撞、分群或預測；降低近零每有效事故受傷效果與單向O／MR fraction故事優先序。保留所有已完成證據。

## G. Poster Candidates

'''+md_table(post[['candidate_id','question','numerical_result','limitation','Finding_approved']])+'''

完整registry另含實質意義、證據來源、呈現形式與未來7.7需求。沒有製作最終海報或新增Finding編號。

## H. Chapter 7 Next Steps

'''+md_table(pd.DataFrame(ready['options'])[['option','unit74','unit75','new_specifications_proposed','benefit','limit']])+'''

建議6規格方案僅供學生選擇。先確認完整組成合法分母、平假日定義及觀測日數，再凍結預算與停止條件；未做新時間、日期類型或聯合Outcome實證。判斷矩陣以B優先（位置組成較明確、總量額外效果較小），兼有A的N/I正向與D的O敏感度；不是顯著性等級。7.6只提X-only分層規則，未挑案例；7.7另驗時間過程、全市共同日期區塊、季節與one-step精度，沒有bootstrap draws。

## I. Verification

事前上限78規格、12次條件修復、90真實optimizer、12小型人工測試；實際73新規格／73真實擬合、4人工測試、修復0、失敗0。分項4負擔＋6位置＋7JU＋8年度＋48LODO；原7結果重用fit0、原222次保持；不轉移未用額度。原PPML及fraction Helper SHA保持，初始化映射事前封存；四人工fit確認有限intercept／zero起點與原求解器，parent warm-start逐欄與FE重定參照另作無擬合獨立核對，不把人工案例說成測過全部映射分支。沒有結果導向換方法或放寬門檻。X-only投影2次另記，不混作事故模型。

獨立驗證從原source逐筆Counter重建位置與受傷，核對原日×里與新表；以另一套命名X、逐列score、outer-product Hessian、中心差分AME／rate Jacobian及獨立預測核對全部73模型。前序4,959檔與I15的283筆expected pins保護；PROJECT為唯一有版本紀錄例外，還原兩現行列及本輪追加後原bytes一致。Pandas round_trip參數有相容性棄用提示，未改套件或原環境。

三研究Notebook及處理／共用資料文件的clean kernel、PNG、error、SHA與實際斷言數由最終verification/Manifest封存。Review僅讀saved outputs，fit／新covariance／MC／bootstrap0。Full Mode B與跨機器重建未驗證；保留原ZIP／權利與Windows kernel依賴。早期比較呼叫端缺少diagnostics key的錯誤已在pure saved-output adapter修正，無新增擬合；PROJECT初次新增文字的編碼問題以原起始bytes重建兩列與追加修正，歷史內容未重寫，記錄保留。

Git僅讀。HEAD／main／cached origin/main均保持07e4c28cae14de444481a502b8728eb9a2b98352，stage空；原Unit6.5B未提交檔與本輪新檔同在工作樹，tracked diff為PROJECT。cached ref不是即時push證據。沒有fetch／stage／commit／push／reset／clean／換分支。DA詹明翰、DE謝子詮、PM曾翊涵為預定責任與三共同作者；Codex協助實作與核對，不冒充各人實際人工工作或教授／全組驗收。

## J. Final Student Decisions

待學生審查7.1–7.3技術成果與全部反證、確認道路量與JF的有限主軸、選擇最多四個海報候選及7.4／7.5範圍；另定7.7推論預算。正式進度75%不自動提高，原正式題目不在本輪改名。新Finding、教授／全組驗收與7.4以後未核准。

## K. STOP

**完成保存交付即STOP。** 學生自行VS Code檢閱、stage、commit、push；建議訊息：`Complete Chapter 7 Batch 1 road network and accident burden analysis`。下一階段必須另授權。
'''
    (ROOT/'report/chapter7_batch1_completion_report.md').write_text(main,encoding='utf-8')
    for name,title,body,folder in [
        ('chapter7_research_design_completion.md','Unit7.1 — Research Design',main.split('## B. Unit 7.1 — Research Design\n\n')[1].split('## C.')[0],DESIGN),
        ('chapter7_road_network_burden_completion.md','Unit7.2 — Road Network & Accident Burden',main.split('## C. Unit 7.2 — Road Network & Accident Burden\n\n')[1].split('## D.')[0]+main.split('## E. Robustness\n\n')[1].split('## F.')[0],BURDEN),
        ('chapter7_location_burden_completion.md','Unit7.3 — Intersection & Nonintersection',main.split('## D. Unit 7.3 — Intersection & Nonintersection\n\n')[1].split('## E.')[0]+main.split('## E. Robustness\n\n')[1].split('## F.')[0],LOCATION)]:
        text='# '+title+'\n\n2026-12-03；Mode A；技術完成待學生審查；正式進度75%。\n\n'+body+'\n\n完整整合報告：`report/chapter7_batch1_completion_report.md`。正式推論NA；本批次交付後STOP，不自動進入7.4。\n';(folder/name).write_text(text,encoding='utf-8');(ROOT/'report'/name).write_text(text,encoding='utf-8')
    summary='# Chapter7 Batch1 — 三分鐘研究摘要\n\n'+SUMMARY+'\n\n'+md_table(bt)+'\n\n'+md_table(lt)+'\n\n建議先審查六規格的完整時間與位置組成提案，保留非路口JU與刪區反證。推論框架另交7.7，未抽bootstrap，未啟動7.4。\n';(ROOT/'report/chapter7_batch1_three_minute_research_summary.md').write_text(summary,encoding='utf-8')

if __name__=='__main__':
    if '--figures' in sys.argv:figures()
    if '--evidence' in sys.argv:decisions()
    if '--future' in sys.argv:future()
    if '--reports' in sys.argv:reports()
