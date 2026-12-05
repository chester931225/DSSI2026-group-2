"""Render saved audit tables and original fixed polygons; no route/overlay analysis."""
from common import *
import os
os.environ['MPLCONFIGDIR']=str(O/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
import geopandas as gpd

def main():
 assert not (O/'figure_registry.csv').exists()
 plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
 (O/'figures').mkdir(exist_ok=True);registry=[]
 note='固定456里／交工處既有清冊；© OpenStreetMap contributors / ODbL。描述性資格，非實測交通量覆蓋。'
 def finish(fig,name,title,source):
  fig.text(.02,.008,note,fontsize=8);fig.savefig(O/'figures'/name,dpi=160,bbox_inches='tight');plt.close(fig)
  registry.append({'relative_path':'figures/'+name,'title':title,'saved_table_sources':source,'new_GIS_overlay':False,'network_basemap':False,'meaning':'Outcome-blind finite audit; no inferential interval or traffic coverage claim'})
 env=localrows(O/'environment_whitelist_456.csv');ds=sorted(localrows(O/'district_coverage_audit.csv'),key=lambda r:(-int(r['candidate_villages']),r['district_name']))
 fig,ax=plt.subplots(1,2,figsize=(13,6));names=[r['district_name'] for r in ds];y=np.arange(12)
 ax[0].barh(y,[int(r['all_villages']) for r in ds],color='#dedede',label='全區里數');ax[0].barh(y,[int(r['candidate_villages']) for r in ds],color='#237d94',label='原104候選');ax[0].set_yticks(y,names);ax[0].invert_yaxis();ax[0].legend();ax[0].set_xlabel('行政里數')
 vals=[100*num(r['candidate_fraction_within_district']) for r in ds];ax[1].barh(y,vals,color=['#c77625' if yes(r['priority_review_district']) else '#237d94' for r in ds]);ax[1].set_yticks(y,names);ax[1].invert_yaxis();ax[1].set_xlabel('候選占全區里數 (%)')
 for i,v in enumerate(vals):ax[1].text(v+.5,i,f'{v:.1f}%',va='center',fontsize=8)
 ax[1].set_xlim(0,75);fig.suptitle('地理涵蓋：母體與候選分布');fig.tight_layout(rect=(0,.035,1,.94));finish(fig,'01_district_coverage.png','行政區涵蓋','district_coverage_audit.csv')
 # Original polygons rendered as saved; no buffer, dissolve, union, spatial join or route reconstruction.
 shape=K/'data/raw/G97_A_CAVLGE_P.shp'
 for pin in load(O/'source_input_pins.json')['files']:
  if 'G97_A_CAVLGE_P.' in pin['relative_path']:assert sha(K/pin['relative_path'])==pin['sha256']
 geo=gpd.read_file(shape,columns=['CPTVID','geometry']);assert str(geo.crs).upper()=='EPSG:3826';geo['village_id']=geo['CPTVID'].astype(str)
 ee={r['village_id']:r for r in env};assert set(geo.village_id)==set(ee)
 geo['candidate']=[yes(ee[v]['original_104']) for v in geo.village_id];geo['priority']=[ee[v]['district_name'] in PRIORITY for v in geo.village_id];geo['q6']=[yes(ee[v]['Q6']) and yes(ee[v]['original_104']) for v in geo.village_id]
 fig,ax=plt.subplots(1,2,figsize=(12,9));geo.plot(ax=ax[0],color='#eeeeee',edgecolor='#bbbbbb',linewidth=.2);geo[geo.priority].plot(ax=ax[0],color='#f4e5ce',edgecolor='#aaaaaa',linewidth=.2);geo[geo.candidate].plot(ax=ax[0],color='#237d94',edgecolor='white',linewidth=.25)
 geo.plot(ax=ax[1],color='#eeeeee',edgecolor='#bbbbbb',linewidth=.2);geo[geo.candidate].plot(ax=ax[1],color='#bddce1',edgecolor='white',linewidth=.25);geo[geo.q6].plot(ax=ax[1],color='#c77625',edgecolor='white',linewidth=.3)
 extra=[v for v,r in ee.items() if yes(r['Q6']) and not yes(r['original_104'])];geo[geo.village_id.isin(extra)].plot(ax=ax[1],color='#9b59b6',edgecolor='#522c61',linewidth=.6)
 ax[0].legend(handles=[Patch(color='#237d94',label='原104候選'),Patch(color='#f4e5ce',label='六個優先檢視區其餘里'),Patch(color='#eeeeee',label='其他未入原104里')],loc='upper left',fontsize=8)
 ax[1].legend(handles=[Patch(color='#c77625',label='原104內Q6：11里'),Patch(color='#9b59b6',label='原104外Q6：東榮里（微小片段）'),Patch(color='#bddce1',label='其餘原104候選')],loc='upper left',fontsize=8)
 for a,t in zip(ax,['固定候選地理分布','Q6範圍：不代表統計獨立']):a.set_title(t);a.set_axis_off()
 fig.tight_layout(rect=(0,.03,1,1));finish(fig,'02_fixed_village_candidate_map.png','固定里候選與Q6分布','environment_whitelist_456.csv; original fixed456 polygons')
 ss=[r for r in localrows(O/'village_environment_SMD.csv') if r['role']=='PRIMARY_NONOVERLAPPING_GROUPS'];fig,ax=plt.subplots(figsize=(10,6));ys=np.arange(len(ss));ax.scatter([num(r['SMD']) for r in ss],ys,color='#237d94',s=50);ax.axvline(0,color='grey',linewidth=.7);ax.set_yticks(ys,[r['label'] for r in ss]);ax.invert_yaxis();ax.set_xlabel('(候選均值 − 其餘352均值) / sqrt((s104²+s352²)/2)');ax.set_title('環境分布均值差：描述性SMD，非檢定／因果偏差估計');fig.tight_layout(rect=(0,.04,1,1));finish(fig,'03_environment_SMD.png','環境SMD','village_environment_SMD.csv')
 qq=localrows(O/'village_environment_quantile_coverage.csv');features=list(FEATURES);mat=np.array([[num(next(r['relative_representation_vs104of456'] for r in qq if r['feature']==f and r['row_kind']=='QUINTILE' and r['bin']==str(i))) for i in range(1,6)] for f in features]);cmap=plt.get_cmap('YlGnBu').copy();cmap.set_bad('#dddddd');fig,ax=plt.subplots(figsize=(10,6));im=ax.imshow(mat,aspect='auto',vmin=0,vmax=max(2,float(np.nanmax(mat))),cmap=cmap);ax.set_yticks(range(len(features)),[FEATURES[f][0] for f in features]);ax.set_xticks(range(5),['Q1','Q2','Q3','Q4','Q5']);
 for j,f in enumerate(features):
  for i in range(1,6):
   r=next(r for r in qq if r['feature']==f and r['row_kind']=='QUINTILE' and r['bin']==str(i));ax.text(i-1,j,f"{r['candidate104_n']}/{r['all456_n']}" if int(r['all456_n']) else '結構空組',ha='center',va='center',fontsize=8,color='black')
 fig.colorbar(im,ax=ax,label='相對配置率：該區間候選率 / (104/456)');ax.set_title('全456里共同分位：格內為候選數／母體數；MR重複切點保留空組');fig.tight_layout(rect=(0,.04,1,1));finish(fig,'04_common_quantile_representation.png','共同分位配置','village_environment_quantile_coverage.csv')
 fig,axes=plt.subplots(2,3,figsize=(13,8))
 for ax,f in zip(axes.ravel(),['RD','MR','JF','population_density','elderly_ratio','area_km2']):
  for flag,label,col in [(False,'其餘352','#999999'),(True,'原104','#237d94')]:
   vals=sorted(num(r[f]) for r in env if yes(r['original_104'])==flag and math.isfinite(num(r[f])));ax.step(vals,np.arange(1,len(vals)+1)/len(vals),where='post',color=col,label=label)
  ax.set_title(FEATURES[f][0]);ax.set_xlabel(FEATURES[f][1]);ax.set_ylabel('累積里比例')
 axes[0,0].legend();fig.suptitle('既有環境分布：等里權重、有限母體描述');fig.tight_layout(rect=(0,.04,1,.96));finish(fig,'05_environment_ECDF.png','環境累積分布','environment_whitelist_456.csv')
 pairs=localrows(O/'q6_unique_village_pairs.csv');sim=localrows(O/'q6_peer_environment_similarity.csv');mat=np.array([[num(next(r['standardized_absolute_difference'] for r in sim if r['village_a']==p['village_a'] and r['village_b']==p['village_b'] and r['feature']==f)) for f in features] for p in pairs]);fig,ax=plt.subplots(figsize=(13,6));im=ax.imshow(mat,cmap='YlOrBr',aspect='auto',vmin=0);ax.set_xticks(range(len(features)),[FEATURES[f][0] for f in features],rotation=35,ha='right');ax.set_yticks(range(len(pairs)),[p['village_name_a']+'／'+p['village_name_b']+(' *' if not yes(p['both_original104']) else '') for p in pairs]);fig.colorbar(im,ax=ax,label='兩里絕對差 / 全456里樣本SD');ax.set_title('Q6同範圍不等於環境相似：逐變數差，沒有綜合配對分數；* 含原104外里');fig.tight_layout(rect=(0,.04,1,1));finish(fig,'06_Q6_environment_differences.png','Q6環境逐特徵差異','q6_peer_environment_similarity.csv')
 # Schematic graph only, no inferred survey coordinates.
 import networkx as nx
 g=nx.Graph()
 for p in pairs:g.add_edge(p['village_a'],p['village_b'])
 pos=nx.spring_layout(g,seed=42);fig,ax=plt.subplots(figsize=(11,6));nx.draw_networkx(g,pos,ax=ax,labels={v:ee[v]['village_name'] for v in g},node_color=['#237d94' if yes(ee[v]['original_104']) else '#b389c7' for v in g],font_family='Microsoft JhengHei',font_color='black',node_size=1350,font_size=10,edge_color='#888888');ax.set_title('Q6示意網絡：12里、9不重複里對（8對雙方在原104）；不是地理位置或獨立樣本');ax.set_axis_off();fig.tight_layout(rect=(0,.04,1,1));finish(fig,'07_Q6_peer_schematic.png','Q6示意依賴圖','q6_unique_village_pairs.csv')
 table('figure_registry.csv',registry);print('Rendered',len(registry),'offline figures; no new geometry')
if __name__=='__main__':main()
