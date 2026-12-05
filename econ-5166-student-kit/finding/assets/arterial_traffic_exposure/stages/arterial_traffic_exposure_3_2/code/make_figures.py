"""Offline descriptive figures from saved outputs and original polygons/paths only."""
from common import *
from describe import LABELS
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager,colors
from matplotlib.patches import Patch
import geopandas as gpd
from shapely import wkt

def main():
 assert not (D/'figure_registry.csv').exists()
 plt.rcParams.update({'font.family':font_manager.FontProperties(fname='C:/Windows/Fonts/msjh.ttc').get_name(),
  'axes.unicode_minus':False,'font.size':10,'figure.dpi':130})
 m=load_master();g=gpd.read_file(K/'data/raw/G97_A_CAVLGE_P.shp');g['village_id']=g.CPTVID.astype(str)
 assert len(g)==456 and set(g.village_id)==set(m.village_id)
 g=g.merge(m,on='village_id',validate='one_to_one');assert str(g.crs)=='EPSG:3826'
 (D/'figures').mkdir(exist_ok=True);registry=[]
 groups=group_masks(m);short={'ALL_456':'全456','ORIGINAL_104':'原104','NEW_10':'新增10','UPDATED_114':'更新114','NON_CANDIDATE_342':'其餘342'}
 palette={'ALL_456':'#777777','ORIGINAL_104':'#287c91','NEW_10':'#df8529','UPDATED_114':'#9e3c77','NON_CANDIDATE_342':'#a0a0a0'}
 foot='既有臺北市事故／交工處調查及固定456里；©OpenStreetMap contributors／ODbL。指定日原生代理≠完整交通暴露；未取得資格≠零流量。'
 def finish(fig,name,title,sources,requirement):
  fig.suptitle(title,fontsize=14);fig.text(.015,.012,foot,fontsize=8)
  fig.tight_layout(rect=(0,.045,1,.95));fig.savefig(D/'figures'/name,dpi=140);plt.close(fig)
  registry.append({'figure':'figures/'+name,'title':title,'source_tables':sources,'requested_figures_covered':requirement,
   'attribution':foot,'new_network_basemap':False,'new_GIS_overlay_or_accident_matching':False,'inferential_interval':'None; fixed-population descriptive distribution, no new test or fit'})
 def blankmap(ax):g.plot(ax=ax,color='#ececec',edgecolor='#c9c9c9',linewidth=.15);ax.set_axis_off()
 fig,axes=plt.subplots(1,2,figsize=(12,9))
 for ax in axes:blankmap(ax)
 g.loc[g.updated_114_flag].plot(ax=axes[0],color='#9e3c77');axes[0].set_title('更新114里／固定456里；119正幾何含5微小警示')
 g.loc[g.original_104_flag].plot(ax=axes[1],color='#287c91');g.loc[g.new_10_flag].plot(ax=axes[1],color='#df8529')
 axes[1].set_title('原104身分保持；新增內湖2、文山5、士林3')
 axes[1].legend(handles=[Patch(color='#287c91',label='原104'),Patch(color='#df8529',label='新增10'),Patch(color='#ececec',label='其餘342：含5微小警示；不是零流量')],loc='upper left',fontsize=8)
 finish(fig,'01_candidate_populations.png','固定研究母體與已封存候選身分，不是本輪選出的案例','village_master_456.csv + fixed original polygons','1,2')
 fig,axes=plt.subplots(2,3,figsize=(14,8))
 for ax,col in zip(axes.flat,['RD','MR','JF','population_density','elderly_ratio','area_km2']):
  gg=['ORIGINAL_104','NEW_10','UPDATED_114','NON_CANDIDATE_342'];ax.boxplot([m.loc[groups[x],col] for x in gg],tick_labels=[short[x] for x in gg],showfliers=True)
  ax.set_title(LABELS.get(col,col));ax.tick_params(axis='x',labelsize=8);ax.set_ylabel('原操作定義數值；每里等權')
 finish(fig,'02_environment_distributions.png','都市環境支持域：完整固定母體分布，組別重疊不得當獨立樣本','environment_distribution_comparison.csv; village_master_456.csv','3')
 fig,axes=plt.subplots(2,2,figsize=(12,8));gg=['ALL_456','ORIGINAL_104','NEW_10','UPDATED_114','NON_CANDIDATE_342']
 for ax,col in zip(axes.flat,['observed_accident_count','injuries_observed_sum','annual_mean_accidents_per_km2','injuries_per_valid_accident']):
  ax.boxplot([m.loc[groups[x],col] for x in gg],tick_labels=[short[x] for x in gg],showfliers=True);ax.set_title(LABELS.get(col,col));ax.set_ylabel('每里分布；有效分母各自保留');ax.tick_params(axis='x',labelsize=8)
 finish(fig,'03_accident_burden_distributions.png','事故件數、受傷觀測人次及空間負擔；不是交通暴露事故率','village_master_456.csv; accident_burden_group_comparison.csv','4')
 q=pd.read_csv(D/'common_quantile_coverage.csv');fig,axes=plt.subplots(2,2,figsize=(12,8))
 for ax,col in zip(axes.flat,['RD','observed_accident_count','annual_mean_accidents_per_km2','raw_residual']):
  a=q.loc[q.variable.eq(col)&q.row_kind.eq('QUINTILE')];ax.bar(range(1,6),a.updated_candidate_rate_in_bin,color='#9e3c77')
  for j,r in enumerate(a.itertuples(),1):ax.text(j,0 if pd.isna(r.updated_candidate_rate_in_bin) else r.updated_candidate_rate_in_bin,f'{r.UPDATED_114_n}/{r.all456_n}',ha='center',va='bottom',fontsize=9)
  ax.set_ylim(0,1);ax.set_xticks(range(1,6));ax.set_xlabel('全456共同分位；同值不拆組、空組保留');ax.set_ylabel('該分位中114候選比例');ax.set_title(LABELS.get(col,col))
 finish(fig,'04_common_quantile_coverage.png','共同五分位配置；圖中文字為候選里數／該全市分位里數','common_quantile_coverage.csv','5')
 comp=pd.read_csv(D/'accident_composition_group_comparison.csv');fig,axes=plt.subplots(1,3,figsize=(16,5))
 for ax,components,title in [(axes[0],['T1','T2','T3','T4','T5'],'五時段事故組成'),(axes[1],['intersection_count','nonintersection_count','location_unknown_count'],'位置組成：未知15件不分配')]:
  bottom=np.zeros(5)
  for col in components:
   vals=[]
   for group in gg:
    a=m.loc[groups[group]];vals.append(a[col].sum()/a.observed_accident_count.sum())
   ax.bar(range(5),vals,bottom=bottom,label={'intersection_count':'路口','nonintersection_count':'非路口','location_unknown_count':'未知'}.get(col,col));bottom+=vals
  ax.set_xticks(range(5),[short[x] for x in gg],rotation=25);ax.set_ylim(0,1);ax.set_ylabel('以群體全部觀測事故為分母');ax.set_title(title);ax.legend(fontsize=8)
 axes[2].axis('off');axes[2].text(.02,.8,'車種事故圖未產生數值\n所選合格彙整來源未提供\n第一當事人／全部涉及車種完整對應\n相關欄位保留NA\n\nT1=06–09，交通AM=07–09\n不可乘2/3或當同步流量',va='top',fontsize=12)
 finish(fig,'05_time_location_vehicle_limits.png','既有事故型態及尚不可比較的車種／時窗；未知不是0','accident_composition_group_comparison.csv; village_vehicle_accident_background.csv','6,7,8')
 fig,ax=plt.subplots(figsize=(8,7))
 for flag,label,color in [(False,'其餘342','#b3b3b3'),(True,'更新114','#9e3c77')]:
  a=m.loc[m.updated_114_flag.eq(flag)];ax.scatter(a.fitted_conditional_mean,a.observed_accident_count,s=18,alpha=.65,color=color,label=label)
 high=max(m.fitted_conditional_mean.max(),m.observed_accident_count.max());ax.plot([0,high],[0,high],color='black',linewidth=.8,label='觀測=條件平均參考線，非新擬合')
 ax.set_xlabel('既有C7B-Y1-JF條件平均事故件數');ax.set_ylabel('2024–2025觀測事故件數');ax.legend(fontsize=9)
 finish(fig,'06_observed_fitted.png','保存的PPML條件平均與觀測件數：僅樣本內描述性診斷','village_model_fitted_residual_registry.csv','9')
 fig,axes=plt.subplots(1,2,figsize=(12,9));bound=float(m.raw_residual.abs().max());norm=colors.TwoSlopeNorm(vmin=-bound,vcenter=0,vmax=bound)
 for ax,mask,title in [(axes[0],pd.Series(True,index=g.index),'全456'),(axes[1],g.updated_114_flag,'固定114候選')]:
  blankmap(ax);g.loc[mask].plot(column='raw_residual',ax=ax,cmap='RdBu_r',norm=norm);ax.set_title(title+'：觀測−條件平均')
 fig.colorbar(plt.cm.ScalarMappable(norm=norm,cmap='RdBu_r'),ax=axes.ravel().tolist(),shrink=.5,label='事故件數差（不是超額風險／因果效果）',location='bottom',pad=.02)
 # Manual subplot margins avoid colorbar overlap with footer.
 fig.suptitle('Raw Residual地圖：兩面板使用同一連續色階',fontsize=14);fig.text(.015,.01,foot,fontsize=8)
 fig.subplots_adjust(bottom=.16,top=.94,wspace=.02);fig.savefig(D/'figures/07_raw_residual_maps.png',dpi=140);plt.close(fig)
 registry.append({'figure':'figures/07_raw_residual_maps.png','title':'全456與更新114 Raw Residual地圖，同一連續色階','source_tables':'village_master_456.csv + fixed polygons','requested_figures_covered':'10,11','attribution':foot,'new_network_basemap':False,'new_GIS_overlay_or_accident_matching':False})
 fig,ax=plt.subplots(figsize=(10,6))
 for group in gg:
  x=np.sort(m.loc[groups[group]].observed_to_fitted_ratio.to_numpy());ax.step(x,np.arange(1,len(x)+1)/len(x),where='post',label=short[group],color=palette[group])
 ax.axvline(1,color='black',ls='--',lw=.8);ax.set_xlabel('OFR=觀測件數／既有條件平均，mu>0');ax.set_ylabel('固定群體累積里比例');ax.legend()
 finish(fig,'08_OFR_distributions.png','OFR與Raw Residual尺度不同；OFR=1只為算術參考，不是典型案例門檻','village_master_456.csv','12')
 fig,axes=plt.subplots(1,3,figsize=(15,5))
 for ax,col in zip(axes,['observed_accident_count','raw_residual','observed_to_fitted_ratio']):
  data=[m.loc[m.updated_114_flag&m['updated_Q'+str(q)],col] for q in range(1,8)]
  ax.boxplot(data,tick_labels=[f'Q{q}\nn={len(data[q-1])}' for q in range(1,8)]);ax.set_title(LABELS.get(col,col));ax.set_ylabel('固定114內資格群體分布')
 finish(fig,'09_quality_background_crosswalk.png','Q1–Q7可重疊，不能相加；Q5／Q6不代表統計獨立','traffic_quality_group_background.csv; village_master_456.csv','13,15')
 fig,axes=plt.subplots(2,3,figsize=(14,8))
 for i,y in enumerate(['raw_residual','observed_to_fitted_ratio']):
  for j,x in enumerate(['RD','MR','JF']):
   ax=axes[i,j]
   for flag,label,color in [(False,'其餘342','#b3b3b3'),(True,'更新114','#9e3c77')]:
    a=m.loc[m.updated_114_flag.eq(flag)];ax.scatter(a[x],a[y],s=12,alpha=.6,label=label,color=color)
   ax.set_xlabel(LABELS[x]);ax.set_ylabel(LABELS[y]);ax.axhline(0 if y=='raw_residual' else 1,color='black',lw=.7,ls='--')
 axes[0,0].legend(fontsize=8)
 finish(fig,'10_environment_model_gaps.png','都市環境與模型差異的描述性散點；不擬合趨勢、不解釋交通因果效果','village_master_456.csv','14')
 p=pd.read_csv(D/'q6_village_pair_background_comparison.csv');fig,axes=plt.subplots(2,3,figsize=(17,11))
 pairlabels=[a+'/'+b for a,b in zip(p.name_a,p.name_b)]
 for ax,col in zip(axes.flat,['RD','MR','JF','observed_accident_count','fitted_conditional_mean','observed_to_fitted_ratio']):
  a=p['a_'+col].to_numpy();b=p['b_'+col].to_numpy();y=np.arange(8)
  for i in y:ax.plot([a[i],b[i]],[i,i],color='#aaa',lw=1)
  ax.scatter(a,y,label='里A',color='#287c91');ax.scatter(b,y,label='里B',color='#df8529');ax.set_yticks(y,pairlabels,fontsize=8);ax.invert_yaxis();ax.set_xlabel(LABELS[col]);ax.grid(axis='x',alpha=.2)
 axes[0,0].legend(fontsize=8)
 finish(fig,'11_Q6_pair_backgrounds.png','全部8組池內Q6里對：依原順序列示，不排名；同儕不保證環境相近或獨立','q6_village_pair_background_comparison.csv','16')
 fig,ax=plt.subplots(figsize=(9,10));blankmap(ax)
 g.loc[g.updated_114_flag].plot(ax=ax,color='#b8d5db');g.loc[g.updated_114_flag&g.updated_Q5].plot(column='raw_residual',ax=ax,cmap='RdBu_r',norm=norm)
 seg=input_csv(C/'updated_cumulative_segment_registry.csv');ll=pd.read_csv(D/'village_traffic_activity_integrated_long.csv',usecols=['segment_id'])
 seg=seg.loc[seg.version.eq('Urban_surface_candidate')&seg.segment_id.isin(set(ll.segment_id))]
 for text in seg.geometry_wkt.dropna():
  geom=wkt.loads(text)
  for line in list(geom.geoms) if geom.geom_type=='MultiLineString' else [geom]:
   x,y=line.xy;ax.plot(x,y,color='#e58b26',lw=.8,alpha=.8)
 ax.legend(handles=[Patch(color='#e58b26',label='保存的合格原生代理線；非事故配對'),Patch(color='#b8d5db',label='候選但未入Q5'),Patch(color='#ececec',label='其他背景；非零流量')],loc='upper left',fontsize=8)
 finish(fig,'12_shared_corridor_context.png','共享走廊與里級Raw Residual背景；共享代理不等於控制真實交通暴露','shared_corridor_background_registry.csv; village_master_456.csv; saved qualified segment WKT','17')
 fig,ax=plt.subplots(figsize=(13,7));ax.axis('off')
 boxes=[(.17,.78,'既有固定456里\n都市環境＋年度／T5／位置事故'),(.60,.78,'原核心C7B-Y1-JF\n保存條件平均；不重新擬合'),(.38,.48,'每里一列master\n原104／新增10／114／342\nY、mu、Raw Residual、OFR'),(.83,.48,'既有交通來源長表\n道路／方向／年／車種／窗／日期\nQ資格／共享依賴保持'),(.38,.17,'描述性背景與全部Q6／共享範圍\n四類案例輸入資格；沒有最終選樣'),(.83,.17,'停止：待人工研究審查\n3.3規格另授權\n事故道路配對留待ATER4')]
 for x,y,text in boxes:ax.text(x,y,text,ha='center',va='center',bbox=dict(boxstyle='round,pad=.65',facecolor='#e9f1f3',edgecolor='#287c91'),fontsize=11)
 for start,end in [((.2,.67),(.34,.6)),((.58,.67),(.43,.6)),((.68,.48),(.55,.48)),((.38,.36),(.38,.29)),((.81,.36),(.53,.22)),((.57,.17),(.68,.17))]:ax.annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='->',color='#666'))
 finish(fig,'13_integration_flow.png','宏觀研究到有限微觀案例準備：本輪沒有事故率、因果辨識或最終案例','Protocol; model_specification_registry.csv; case_type_feasibility_registry.csv','18')
 out('figure_registry.csv',registry)
 save(D/'evidence/figure_checkpoint.json',{'figures':len(registry),'source_fixed_polygons':456,'new_GIS_overlay_or_accident_matching':False,
  'original_CRSto_plot':'EPSG:3826 unchanged','all_plots_from_saved_values':True,'show_actual_distributions_not_inferential_CI':True})
 print('Saved',len(registry),'offline figures')

if __name__=='__main__':main()
