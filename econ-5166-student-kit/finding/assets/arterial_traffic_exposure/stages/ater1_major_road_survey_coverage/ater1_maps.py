"""Offline scientific maps of names/candidates, not measured traffic coverage."""
from ater1_control import *
import os
os.environ['MPLCONFIGDIR']=str(OUT/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd,geopandas as gpd
import shapely as sh
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
def main():
 bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['village_id']=bd.CPTVID.astype(str)
 roads=gpd.read_file(OUT/'selected_road_lines.gpkg');roads['family']=roads.family.fillna('')
 v=pd.read_csv(OUT/'village_coverage_inventory.csv',dtype={'village_id':str});r=pd.read_csv(OUT/'road_inventory.csv');sites=csvread(OUT/'survey_site_proxy_inventory.csv');nodes=csvread(OUT/'original_node_candidate_inventory.csv');figs=[]
 for version,classes in [('base6',BASE),('plus_secondary8',SENS)]:
  road=roads.loc[roads.fclass.isin(classes)]
  for period in PERIODS:
   label={'2024':'2024／113年度','2025':'2025／114年度','2024_2025_union':'2024–2025聯集'}[period]
   title='六類原主要道路' if version=='base6' else '八類敏感度（加secondary/link）'
   row=r.loc[(r.version==version)&(r.period==period)];families=set(row.loc[row.metadata_expanded_name_present,'road_family'])
   fig,ax=plt.subplots(figsize=(9,11));bd.boundary.plot(ax=ax,color='#ced4da',linewidth=.28);road.plot(ax=ax,color='#aab0b7',linewidth=.6)
   matched=road.loc[road.family.isin(families)]
   if len(matched):matched.plot(ax=ax,color='#d97706',linewidth=1.15)
   eligible={s['site_proxy'] for s in sites if s['category']=='intersections' and (period=='2024_2025_union' or period in json.loads(s['years']))}
   nn=[n for n in nodes if n['site_proxy'] in eligible and any(set(c)&set(classes) for c in json.loads(n['local_family_classes']).values())]
   unique={int(n['node_id']):(float(n['x']),float(n['y'])) for n in nn}
   if unique:ax.scatter([p[0] for p in unique.values()],[p[1] for p in unique.values()],s=11,color='#155e75',alpha=.65,linewidths=0,zorder=3)
   ax.set_title(f'ATER-1｜{title}\n{label}：名稱關聯道路與未確認原Node候選',fontsize=14,pad=12)
   ax.legend(handles=[Line2D([0],[0],color='#aab0b7',label='選定類別道路'),Line2D([0],[0],color='#d97706',label='名稱關聯線：不代表整段監測'),Line2D([0],[0],marker='o',color='none',markerfacecolor='#155e75',label='未確認原Node候選',markersize=5)],loc='lower left',framealpha=.95)
   ax.set_axis_off();ax.set_aspect('equal')
   fig.text(.08,.045,'固定OSM 2025-01-01快照／EPSG:3826；無線上底圖。\n橘線包含整條同名候選線，不能解讀為監測路長；候選點不是官方調查座標。',fontsize=9)
   name=f'figures/{version}_{period}_road_names_and_candidates.png';(OUT/'figures').mkdir(exist_ok=True);fig.savefig(OUT/name,dpi=170,bbox_inches='tight');plt.close(fig);figs.append(dict(path=name,version=version,period=period,meaning='Metadata-expanded name association and unconfirmed original Nodes; not monitored coverage'))
   vv=v.loc[(v.version==version)&(v.period==period)];g=bd.merge(vv,on='village_id',validate='one_to_one');assert len(g)==456
   g['length_km']=g.major_effective_length_m/1000;g['name_pct']=g.name_association_potential_fraction*100;g['edge_pct']=g.candidate_incident_length_fraction*100
   fig,axs=plt.subplots(2,2,figsize=(13,13))
   for ax,col,t,cm in zip(axs.flat,['length_km','name_pct','direct_candidate_site_count','edge_pct'],['主要道路有效長度（km）','目錄站名關聯路長／主要道路（%）','直接候選站點代理數（非已定位站數）','相鄰原始邊共同線長／主要道路（%）'],['YlGnBu','YlOrBr','viridis','PuBu']):
    args={'vmin':0,'vmax':100} if col in ['name_pct','edge_pct'] else {'vmin':0}
    g.plot(ax=ax,column=col,cmap=cm,legend=True,linewidth=.15,edgecolor='#9ca3af',missing_kwds={'color':'#e5e7eb','hatch':'///','label':'無主要道路分母：NA'},legend_kwds={'shrink':.55},**args)
    ax.set_title(t,fontsize=11);ax.set_axis_off();ax.set_aspect('equal')
   fig.suptitle(f'ATER-1｜{title}｜{label}\n456里描述性潛在關聯盤點',fontsize=16,y=.99)
   fig.text(.06,.03,'灰色斜線：無主要道路分母，比例為NA。0表示完整盤點中的觀測候選數／候選線長為0，非真實交通量0。\n相鄰邊只指候選Node相接的一條原始Node–Node邊；未估計交通量。所有實際監測／合格流量覆蓋率均為NA。',fontsize=10)
   name=f'figures/{version}_{period}_village_potential.png';fig.savefig(OUT/name,dpi=150,bbox_inches='tight');plt.close(fig);figs.append(dict(path=name,version=version,period=period,meaning='456-village length, catalogue-name association, candidate counts and candidate incident-edge length. Not flow coverage'))
 write('figure_registry.csv',figs);print('Saved maps',len(figs))
if __name__=='__main__':main()
