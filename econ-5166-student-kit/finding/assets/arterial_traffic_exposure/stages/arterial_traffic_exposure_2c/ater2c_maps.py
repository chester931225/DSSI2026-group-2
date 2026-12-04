"""Offline scientific maps from saved geometry, no traffic or GIS producer replay."""
from ater2c_common import *
import geopandas as gp,shapely as sh
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':9})
def main():
 G=gp.read_file(OUT/'cumulative_proxy_paths.gpkg');roads=gp.read_file(ROOT/'data/temp/unit62a/regional_roads.gpkg');roads['fam']=roads['name'].fillna('').map(family);bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str);obs=rows(OUT/'cumulative_proxy_observations.csv');V=rows(OUT/'cumulative_village_case_readiness.csv');vr={r['village_id']:r for r in V};cg=gp.read_file(OUT/'central_proxy_paths.gpkg');Cobs=rows(OUT/'central_proxy_observation_comparisons.csv');figs=[];position={};sites=[];candidates=[]
 for b in ['A','B','C']:
  sites+=read(OUT/f'source_node_sets_batch_{b}.json')
  for r in read(OUT/f'evidence/node_candidates_batch_{b}_source_nodes.json'):
   if r['x'] is not None:position[r['node_id']]=(r['x'],r['y'])
  c=gp.read_file(OUT/f'path_candidates_batch_{b}_source_nodes.gpkg');candidates.append(c)
 qualifiedsites={r[k] for r in Cobs for k in ['upstream_site','downstream_site']};urban='Urban_surface_candidate'
 def finish(fig,name,title):
  for ax in fig.axes:
   ax.annotate('N ↑',xy=(.97,.95),xycoords='axes fraction',ha='right',fontsize=9)
  (OUT/'figures').mkdir(exist_ok=True);fig.savefig(OUT/'figures'/name,dpi=155,bbox_inches='tight');plt.close(fig);figs.append(dict(path='figures/'+name,title=title,interpretation='Original native-action proxy geometry, never measured full road flow, monitored distance or annual exposure. Blank background means unknown actual traffic.',data_sources=['cumulative_proxy_observations.csv','cumulative_proxy_paths.gpkg','cumulative_village_case_readiness.csv']))
 def bg(ax):
  bd.plot(ax=ax,color='#f7f8f8',edgecolor='#bcc3c5',linewidth=.3);ax.set_aspect('equal');ax.axis('off')
 def gl(ax,gg,color,width=2,style='-'):
  if len(gg):gg.plot(ax=ax,color=color,linewidth=width,linestyle=style)
 def ids(stage='UNION',ver=urban,metric=None,year=None):return {r['segment_id'] for r in obs if r['version']==ver and (stage=='UNION' or stage=='BEFORE' and r['origin'] in ['ATER2','ATER2B'] or r['origin']==stage) and (not metric or r['metric']==metric) and (not year or r['calendar_year']==year)}
 def zoom(ax,gg,pad=300):
  if len(gg):
   x0,y0,x1,y1=gg.total_bounds;ym=(y0+y1)/2;yd=max((y1-y0)/2+pad,600);ax.set_xlim(x0-pad,x1+pad);ax.set_ylim(ym-yd,ym+yd)
 def source_labels(ax,fams,anchors=None):
  seen=set()
  for s in sites:
   if s['corridor'] not in fams or s['site_proxy'] in seen or anchors is not None and s['site_proxy'].split('|')[1] not in anchors:continue
   seen.add(s['site_proxy']);pp=[position[n] for n in s['all_candidate_node_ids'] if n in position]
   if pp:
    ax.scatter(*zip(*pp),s=12,color='#dc8b2b',zorder=7);ax.annotate(s['site_proxy'].split('|')[1],(max(p[0] for p in pp),max(p[1] for p in pp)),xytext=(5,5),textcoords='offset points',fontsize=8,zorder=8)
 legend=[Line2D([0],[0],color='#bec5c9',label='原道路網'),Line2D([0],[0],color='#dda134',label='同名候選線（非已監測）'),Line2D([0],[0],marker='o',color='none',markeredgecolor='#dc8b2b',label='未確認原Node候選'),Line2D([0],[0],marker='s',color='none',markeredgecolor='#1564a8',label='操作性已審複合體Node集合'),Line2D([0],[0],color='#008276',linewidth=3,label='合格原生方向代理'),Line2D([0],[0],color='#b03e58',linestyle='--',label='未通過／未解候選路徑'),Line2D([0],[0],marker='x',color='#b03e58',linestyle='none',label='未取得代理的截面候選')]
 for task in read(OUT/'selected_corridors.json'):
  fam=task['corridor'];fig,ax=plt.subplots(figsize=(12,7),constrained_layout=True);bg(ax);rd=roads[roads.fam==fam];gl(ax,rd,'#dda134',1);ca=gp.pd.concat([c[c.corridor==fam] for c in candidates]);ca=gp.GeoDataFrame(ca,geometry='geometry',crs=3826);gl(ax,ca[ca.version==urban],'#b03e58',.65,'--');good=G[(G.corridor==fam)&G.segment_id.isin(ids('ATER2C'))];gl(ax,good,'#008276',3);points=[]
  for s in sites:
   if s['corridor']!=fam:continue
   pp=[position[n] for n in s['all_candidate_node_ids'] if n in position];points+=pp
   if not pp:continue
   qualified=s['site_proxy'] in qualifiedsites;ax.scatter(*zip(*pp),s=38,facecolors='none',edgecolors='#dc8b2b',linewidths=.6,zorder=5);ax.scatter(*zip(*pp),s=19,marker='s' if qualified else 'x',color='#1564a8' if qualified else '#b03e58',linewidths=.8,zorder=6);ax.annotate(s['site_proxy'].split('|')[1],(max(p[0] for p in pp),max(p[1] for p in pp)),fontsize=8,xytext=(5,4),textcoords='offset points')
  if points:x,y=zip(*points);pad=220;ax.set_xlim(min(x)-pad,max(x)+pad);ax.set_ylim(min(y)-pad,max(y)+pad)
  ax.set_title(fam+'：固定站點的原生方向代理／未解路徑\n線長為候選原邊共有核心；沒有綠線不等於交通量0',fontsize=13);fig.legend(handles=legend,loc='outside lower center',ncol=3,fontsize=8);finish(fig,fam+'_corridor.png',fam+'指定道路結果')
 # Three stage paths on identical central-city view, retain outer existing corridors.
 fig,axes=plt.subplots(1,3,figsize=(15,7),constrained_layout=True)
 extent=G[G.version==urban].total_bounds
 for ax,stage,color in zip(axes,['ATER2','ATER2B','ATER2C'],['#385b9f','#e49b26','#008276']):bg(ax);gl(ax,G[G.segment_id.isin(ids(stage))],color,2);ax.set_xlim(extent[0]-400,extent[2]+400);ax.set_ylim(extent[1]-400,extent[3]+400);ax.set_title(stage+'；分期保存、不重複當獨立流量')
 fig.suptitle('三階段原生方向活動代理：道路幾何聯集，不是實際監測覆蓋',fontsize=14);finish(fig,'three_stage_proxy_comparison.png','三階段全市成果比較')
 core=gp.read_file(OUT/'core_proxy_geometries.gpkg');coredef=read(OUT/'central_urban_definition_protocol.json')['definitions']
 for index,name in [(0,'xinyi_core_zoom.png'),(2,'nanjing_business_zoom.png')]:
  d=coredef[index];fig,ax=plt.subplots(figsize=(10,8),constrained_layout=True);bg(ax);gg=core[(core.core_name==d['core_name'])&(core.version==urban)&(core.stage=='UNION')&(core.metric=='ANY_NATIVE')];gl(ax,roads[roads.fam.isin(d['road_endpoint_code_sets'])],'#d6b475',.8);gl(ax,gg,'#008276',3);source_labels(ax,d['road_endpoint_code_sets'],set(sum(d['road_endpoint_code_sets'].values(),[])));zoom(ax,gg,300);ax.set_title(d['core_name']+'\n具名端點走廊；非官方區域邊界，非整區覆蓋',fontsize=13);fig.legend(handles=[legend[1],legend[2],legend[4]],loc='outside lower center',ncol=3);finish(fig,name,d['core_name']+'有限走廊放大')
 fam=TASKS[2][1];fig,ax=plt.subplots(figsize=(13,6),constrained_layout=True);bg(ax);gg=G[(G.corridor==fam)&(G.version==urban)];gl(ax,roads[roads.fam==fam],'#d6b475',1);gl(ax,gg[gg.origin=='ATER2'],'#385b9f',4);gl(ax,gg[gg.origin=='ATER2C'],'#008276',2.5);source_labels(ax,[fam]);zoom(ax,gg,250);ax.set_title('忠孝東路：藍=原ATER-2，綠=本輪東延；保留方向、年度及未補齊缺口',fontsize=13);finish(fig,'zhongxiao_east_extension.png','忠孝東路東延')
 fig,axes=plt.subplots(1,2,figsize=(13,8),constrained_layout=True)
 for ax,ver in zip(axes,['Base6',urban]):bg(ax);gg=G[G.segment_id.isin(ids(ver=ver))];gl(ax,gg,'#008276',2);zoom(ax,G[G.version==urban],250);ax.set_title(ver+'原生代理幾何（不改原MR）')
 finish(fig,'Base6_vs_Urban.png','原六類與都市平面候選比較')
 fig,axes=plt.subplots(1,2,figsize=(13,8),constrained_layout=True)
 for ax,metric,label in zip(axes,['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE'],['小型車原生直進事件','普通機車原生直進事件']):bg(ax);gl(ax,G[G.segment_id.isin(ids(metric=metric))],'#008276',2);zoom(ax,G[G.version==urban],250);ax.set_title(label+'\n原ATER-2機車未審為NA，非0')
 finish(fig,'small_vs_motorcycle.png','兩車種資格分開')
 bypair=collections.defaultdict(set)
 for o in obs:
  if o['version']==urban:bypair[o['directed_pair_id']].add(o['calendar_year'])
 sr={r['segment_id']:r for r in rows(OUT/'cumulative_arterial_segment_registry.csv')};two={sid for sid,s in sr.items() if bypair[s['directed_pair_id']]=={'2024','2025'}};fig,ax=plt.subplots(figsize=(10,8),constrained_layout=True);bg(ax);gg=G[G.version==urban];gl(ax,gg[~gg.segment_id.isin(two)],'#dda134',2.5);gl(ax,gg[gg.segment_id.isin(two)],'#1564a8',1.8);zoom(ax,gg,250);ax.set_title('藍=兩年度皆有原生代理；橘=單年度\n同一車種雙年度另查表；兩年度不代表同步或年度暴露',fontsize=13);finish(fig,'dual_vs_single_year.png','雙年度與單年度代理')
 fig,ax=plt.subplots(figsize=(10,8),constrained_layout=True);bg(ax)
 for flag,color in [('previous_nonmicro_candidate','#8c9bb6'),('new_nonmicro_candidate','#efac42')]:
  vids={r['village_id'] for r in V if r[flag]=='True'};bd[bd.vid.isin(vids)].plot(ax=ax,color=color,edgecolor='#777',linewidth=.4)
 gl(ax,G[G.segment_id.isin(ids())],'#008276',1);zoom(ax,G[G.version==urban],350);ax.set_title('灰藍=原40候選里；橘=新增非微小幾何候選\n10m僅警示口徑；無色為本輪未取得，真實交通未知',fontsize=13);finish(fig,'old40_and_new_villages.png','原40里與新增候選')
 deps=rows(OUT/'shared_corridor_dependency_registry.csv');shared={d['segment_id'] for d in deps if d['version']==urban and (int(d['village_count'])>1 or j(d['source_ids_shared_across_logical_pairs']))};fig,ax=plt.subplots(figsize=(10,8),constrained_layout=True);bg(ax);gl(ax,G[G.version==urban],'#b7bec0',2.5);gl(ax,G[G.segment_id.isin(shared)],'#8a398b',2);zoom(ax,G[G.version==urban],250);ax.set_title('紫=跨里共用區段或共享原生來源的路徑\n版本已折疊辨識來源依賴；不是獨立實驗數',fontsize=13);finish(fig,'shared_source_dependencies.png','共享區段與來源依賴')
 table('figure_registry.csv',figs);save('maps_complete.json',dict(completed=now(),figures=len(figs),network_tiles=False));print('Figures',len(figs))
if __name__=='__main__':main()
