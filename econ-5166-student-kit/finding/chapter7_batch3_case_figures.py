"""Saved-case geographic visualizations; common scales, no new accident-node matching."""
from chapter7_batch3_control import *
import os
cache=ROOT/'data/temp/chapter7_batch3_plot_cache';cache.mkdir(parents=True,exist_ok=True);os.environ['MPLCONFIGDIR']=str(cache)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import geopandas as gpd
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':11,'figure.dpi':140})
def run():
 b=gpd.read_file(D/'case_fixed_boundaries.gpkg');r=gpd.read_file(D/'case_historical_roads.gpkg');n=pd.read_csv(D/'case_original_J_U_nodes.csv',dtype={'village_id':str});a=pd.read_csv(D/'case_S0_accident_points.csv',dtype={'village_id':str});p=pd.read_csv(D/'chapter7_case_selected_village_profiles.csv',dtype={'village_id':str});sel=read(C/'chapter7_case_selection_frozen.json');reg=[]
 def finish(fig,name,title):
  fig.suptitle(title,fontsize=16)
  if name in ['F02','F03','F05','F06']:
   fig.set_layout_engine(None);fig.subplots_adjust(top=.84,bottom=.18,wspace=.23)
  fig.savefig(C/(name+'.png'),bbox_inches='tight');plt.close(fig);reg.append(dict(figure=name,title=title,path=(C/(name+'.png')).relative_to(ROOT).as_posix(),sha256=sha(C/(name+'.png')),data='Observed original S0 and original historical OSM; no new matching',formal_CI=False))
 def draw(ax,vid,mode,wh):
  bb=b[b.village_id==vid];q=p[p.village_id==vid].iloc[0];bounds=bb.geometry.iloc[0].bounds;cx,cy=(bounds[0]+bounds[2])/2,(bounds[1]+bounds[3])/2;ww,hh=wh;ax.set_xlim(cx-ww/2,cx+ww/2);ax.set_ylim(cy-hh/2,cy+hh/2);bb.boundary.plot(ax=ax,color='black',lw=1.3);roads=r[r.village_id==vid]
  roads[~roads.major_road].plot(ax=ax,color='.68',linewidth=.7)
  if roads.major_road.any():roads[roads.major_road].plot(ax=ax,color='#bd4a36',linewidth=1.5)
  if mode=='road':
   for cl,color,marker in [('ordinary_topological_junction','#2366a5','o'),('uncertain','#dd8b22','^')]:
    z=n[(n.village_id==vid)&(n.candidate_type==cl)];ax.scatter(z.x_m,z.y_m,s=12,c=color,marker=marker,alpha=.9,linewidths=0)
  else:
   for cl,color,marker in [('I','#235ea4','o'),('O','#b74483','o'),('U','black','x')]:
    z=a[(a.village_id==vid)&(a.location_class==cl)];ax.scatter(z.point_easting_3826_m,z.point_northing_3826_m,s=16,c=color,marker=marker,alpha=.55,linewidths=.7 if cl=='U' else 0)
  scale=max(100,round(ww/5/100)*100);x0=cx-ww*.42;y0=cy-hh*.41;ax.plot([x0,x0+scale],[y0,y0],color='black',lw=3);ax.text(x0,y0+hh*.025,f'{scale} m',fontsize=9);ax.annotate('N',xy=(.94,.93),xytext=(.94,.79),xycoords='axes fraction',ha='center',arrowprops={'arrowstyle':'->','color':'black'});ax.set_aspect('equal');ax.set_title(f'{q.district_name}{q.standard_village_name}\nRD {q.osm_road_density:.2f}；JF {q.junction_frequency:.2f}；MR {100*q.osm_major_road_ratio:.1f}%',fontsize=11);ax.set_xlabel('EPSG:3826 東向座標 m');ax.set_ylabel('北向座標 m');ax.ticklabel_format(style='plain',useOffset=False);ax.tick_params(labelsize=8)
  if mode=='road':handles=[Line2D([],[],color='.68',lw=1,label='普通道路'),Line2D([],[],color='#bd4a36',lw=2,label='原主要道路類別'),Line2D([],[],marker='o',color='none',markerfacecolor='#2366a5',label='普通拓樸Node J'),Line2D([],[],marker='^',color='none',markerfacecolor='#dd8b22',label='不確定Node U')]
  else:handles=[Line2D([],[],marker='o',color='none',markerfacecolor=c,label=cl) for cl,c in [('來源路口類別 I','#235ea4'),('來源非路口類別 O','#b74483')]]+[Line2D([],[],marker='x',color='black',ls='',label='未知位置類別 U')]
  ax.legend(handles=handles,loc='upper left',fontsize=7,framealpha=.8)
 fig,ax=plt.subplots(figsize=(9,5));ax.bar(['Pair A J/L','Pair B MR'],[sel['strict_candidates']['A'],sel['strict_candidates']['B']],color=['#2366a5','#dd8b22']);ax.set_ylabel('同區嚴格門檻合格配對數');ax.set_xlabel('X-only配對：RD≤.25 SD、控制max≤.75、RMS≤.50、目標差≥.75 SD');finish(fig,'F01','74與63組嚴格候選；先封存四里，之後才讀事故結果')
 for j,s in enumerate(sel['selected']):
  vids=[s['village1'],s['village2']];bounds=[b[b.village_id==v].geometry.iloc[0].bounds for v in vids];wh=(max(z[2]-z[0] for z in bounds)*1.22,max(z[3]-z[1] for z in bounds)*1.22)
  for mode,idx in [('road',2+j*3),('accident',3+j*3)]:
   fig,axes=plt.subplots(1,2,figsize=(13,7),layout='constrained')
   for ax,v in zip(axes,vids):draw(ax,v,mode,wh)
   fig.supxlabel('同組視窗寬高及符號尺寸一致；原固定界／OSM contributors, Geofabrik 2025-01-01；事故2024–2025 S0。\n路口事故是來源位置分類，未配對最近OSM Node；原點重疊、不抖動，件數完整見表。',fontsize=10);finish(fig,f'F{idx:02d}',f'Pair {s["pair"]}：'+('道路環境與原拓樸節點（非實體真值）' if mode=='road' else '原S0事故空間分布（同組共同地圖尺度）'))
  fig,axes=plt.subplots(1,2,figsize=(12,4.5),layout='constrained')
  for v in vids:
   row=p[p.village_id==v].iloc[0];axes[0].plot(range(5),row[['T1','T2','T3','T4','T5']].to_numpy(dtype=float),'o-',label=row.standard_village_name);axes[1].plot(range(5),100*row[['T1','T2','T3','T4','T5']].to_numpy(dtype=float)/row.observed_accident_count,'o-',label=row.standard_village_name)
  for ax in axes:ax.set_xticks(range(5),['晨間','日間','晚峰','晚間','深夜']);ax.legend();ax.set_xlabel('完整原T5時段，持續小時不同')
  axes[0].set_ylabel('觀測事故件數／兩年');axes[1].set_ylabel('占該里全部事故 %');finish(fig,f'F{4+j*3:02d}',f'Pair {s["pair"]}：完整時間件數與組成（小分母不作正式推論）')
  # At most one integrated poster candidate per pair.
  fig,axes=plt.subplots(3,2,figsize=(13,16),layout='constrained')
  for col,v in enumerate(vids):
   draw(axes[0,col],v,'road',wh);draw(axes[1,col],v,'accident',wh);row=p[p.village_id==v].iloc[0];axes[2,col].bar(['晨間','日間','晚峰','晚間','深夜'],row[['T1','T2','T3','T4','T5']].to_numpy(dtype=float),color='#2366a5');axes[2,col].set_ylabel('原S0事故件數／兩年');axes[2,col].set_title(f'N={int(row.observed_accident_count)}；I={int(row.intersection_count)}；O={int(row.nonintersection_count)}；未知={int(row.location_unknown_count)}')
  maximum=max(float(p[p.village_id==v][['T1','T2','T3','T4','T5']].to_numpy().max()) for v in vids)
  for ax in axes[2]:ax.set_ylim(0,maximum*1.15)
  fig.supxlabel('X-only同區環境配對，非因果Matching；相同地圖寬高與件數縱軸，不代表所有混淆已控制。\n道路是2025年初固定快照、事故為2024–2025；路口來源分類未做事故—Node新配對；少量事件不穩定。',fontsize=11);finish(fig,'Poster-Pair-'+s['pair'],f'Pair {s["pair"]} 整合候選：道路結構、地理與有限觀測（待學生審查）')
 eq=pd.read_csv(C/'chapter7_case_evidence_qualification.csv');fig,ax=plt.subplots(figsize=(10,5));xx=np.arange(len(eq));w=.23
 for j,col in enumerate(['high_target_minus_low_N','high_target_minus_low_I','high_target_minus_low_O']):ax.bar(xx+(j-1)*w,eq[col],w,label=col.split('_')[-1])
 ax.set_xticks(xx,['Pair '+s for s in eq['pair']]);ax.set_ylabel('高目標里－低目標里，觀測事故件數／兩年');ax.set_xlabel('未調整案例差；Pair B路口比例反證另表保留；非全市條件效果或CI');ax.legend();finish(fig,'F08','案例件數方向相容；Pair B位置比例為混合證據')
 csv('chapter7_case_figure_registry.csv',reg,C);csv('chapter7_case_poster_candidate_registry.csv',[dict(pair=s['pair'],figure='Poster-Pair-'+s['pair']+'.png',approved=False,unit76='illustrative only') for s in sel['selected']],C);ck('P06','Common-scale original network/accident maps and full temporal counts plus two bounded integrated candidates saved');ck('P07','Unit7.6 descriptive two-pair/four-village technical delivery complete, student acceptance pending',formal_case_tests=0)
if __name__=='__main__':run()
