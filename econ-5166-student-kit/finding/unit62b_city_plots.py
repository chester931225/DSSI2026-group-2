"""Scientific geographic figures from saved candidate data only."""
import os
import unit62b_city_control as c
os.environ['MPLCONFIGDIR']=str(c.TEMP/'mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd,numpy as np,geopandas as gpd
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
def run():
 f=pd.read_csv(c.DATA/'candidate_taipei_village_junction_features.csv',dtype={'village_id':str});b=gpd.read_file(c.ROOT/'data/raw/G97_A_CAVLGE_P.shp');b['village_id']=b.CPTVID.astype(str);m=b[['village_id','geometry']].merge(f,on='village_id',validate='one_to_one');registry=[]
 def finish(fig,name,title):
  fig.suptitle('OSM 道路拓樸交會節點 — '+title,fontsize=15);fig.supxlabel('2025-01-01 快照；原固定456里；© OpenStreetMap contributors / Geofabrik。候選資料，非已確認實體路口；正式採用False。',fontsize=9);fig.savefig(c.OUT/name,dpi=165);plt.close(fig);registry.append(dict(path=(c.OUT/name).relative_to(c.ROOT).as_posix(),sha256=c.sha(c.OUT/name),title=title))
 maps=[('01-map-J.png','J_VB1','普通節點數 J（VB-S1）','節點數'),('02-map-density.png','osm_junction_node_density_candidate','普通節點密度 J/A（VB-S1）','節點/km²'),('03-map-perkm.png','osm_junction_nodes_per_road_km_candidate','每公里普通節點 J/L（相容 inclusive 道路）','節點/km'),('04-map-U.png','U_VB1','不確定節點數 U','節點數'),('05-map-U-share.png','uncertainty_share_VB1','不確定比例 U/(J+U)，不是誤判率','fraction'),('06-map-definition.png','JU_density_VB1','寬鬆 J+U 的密度及相對主定義差','節點/km²'),('07-map-boundary.png','J_VB2','VB-S1／S2 邊界敏感度','節點數差')]
 for name,col,title,unit in maps:
  fig,ax=plt.subplots(figsize=(8.5,8.5),layout='constrained');displaycol=col
  if name.startswith('06'):
   displaycol='_definition_difference';m[displaycol]=m.JU_density_VB1-m.osm_junction_node_density_candidate;title='定義敏感度：(J+U)/A − J/A'
  if name.startswith('07'):
   displaycol='_boundary_difference';m[displaycol]=m.J_VB2-m.J_VB1;title='邊界敏感度：VB-S2 − VB-S1 普通節點數'
  args=dict(column=displaycol,ax=ax,cmap='YlOrRd',edgecolor='#737373',linewidth=.25,legend=True,legend_kwds={'label':unit,'shrink':.7},missing_kwds={'color':'#d9d9d9','label':'NA'})
  if m[displaycol].max()==m[displaycol].min():args.update(vmin=-.5,vmax=.5,cmap='coolwarm');ax.text(.03,.04,'原快取未觀測合法共界節點\n456里差值皆0；不代表邊界政策普遍無影響',transform=ax.transAxes,fontsize=10,bbox=dict(fc='white',ec='#aaa',alpha=.9))
  m.plot(**args);ax.set_axis_off();finish(fig,name,title)
 fig,axes=plt.subplots(1,3,figsize=(14,4.8),layout='constrained')
 for ax,col,label in zip(axes,['J_VB1','U_VB1','uncertainty_share_VB1'],['普通 J：里分布','不確定 U：里分布','U/(J+U)：里分布']):ax.hist(f[col].dropna(),bins=25,color='#176b87',edgecolor='white');ax.set(title=label,xlabel='fraction' if 'share' in col else '節點數',ylabel='行政里數')
 finish(fig,'08-uncertainty-distributions.png','全456里觀測分布；不刪高不確定里')
 top=pd.read_csv(c.OUT/'junction_uncertainty_top10_count.csv');share=pd.read_csv(c.OUT/'junction_uncertainty_top10_share.csv');reasons=pd.read_csv(c.OUT/'junction_uncertainty_reasons.csv');fig,axes=plt.subplots(1,3,figsize=(17,6.5),layout='constrained')
 for ax,d,col in [(axes[0],top,'U_VB1'),(axes[1],share,'uncertainty_share_VB1')]:
  labels=[f'{r.district_name} {r.standard_village_name}\nU={r.U_VB1:g}, J+U={r.JU_VB1:g}' for r in d.itertuples()];ax.barh(labels[::-1],d[col].iloc[::-1],color='#c65b35');ax.set_title('U最多10里' if col=='U_VB1' else '不確定比例最高10里（附分母）');ax.set_xlabel('節點數' if col=='U_VB1' else 'fraction')
 labels={'explicit_access_restriction':'明示通行限制','grade_signature_conflict':'高度signature衝突','grade_signature_conflict_bridge_end_review':'橋隧端點高度衝突','way_revisits_node':'Way重訪原Node'};axes[2].barh([labels.get(x,x) for x in reasons.reason],reasons.unique_uncertain_nodes,color='#176b87');axes[2].set(title='原因可重疊；合計非互斥分類',xlabel='不確定Node數');finish(fig,'09-uncertainty-top10-reasons.png','不確定性集中與原因；不是誤判率')
 nodes=pd.read_csv(c.DATA/'candidate_topological_junction_nodes.csv');fig,axes=plt.subplots(1,2,figsize=(12,8),layout='constrained')
 for ax,kind,color,title in [(axes[0],c.CLASSES['J'],'#176b87','普通 J'),(axes[1],c.CLASSES['U'],'#c65b35','不確定 U')]:
  b.boundary.plot(ax=ax,color='#bbb',linewidth=.25);n=nodes.loc[nodes.candidate_type.eq(kind)];ax.scatter(n.x_m,n.y_m,s=2,c=color,alpha=.65,rasterized=True);ax.set_aspect('equal');ax.set_title(f'{title}：{len(n):,}個原Node');ax.set_axis_off()
 finish(fig,'10-J-U-spatial.png','普通與不確定原Node的空間分布')
 fig,axes=plt.subplots(1,3,figsize=(14,4.8),layout='constrained')
 for ax,x,y,label in zip(axes,[f.J_VB1,f.osm_junction_node_density_candidate,f.osm_junction_nodes_per_road_km_candidate],[f.JU_VB1,f.JU_density_VB1,f.JU_per_road_km_VB1],['數量','密度（節點/km²）','每公里道路（節點/km）']):
  ax.scatter(x,y,c=f.uncertainty_share_VB1,cmap='viridis',s=15,alpha=.75);mx=max(x.max(),y.max());ax.plot([0,mx],[0,mx],color='#777',linestyle='--');ax.set(xlabel='J：'+label,ylabel='J+U：'+label)
 finish(fig,'11-definition-sensitivity.png','主定義與寬鬆敏感度；虛線為1:1，非真值界限')
 correlations=pd.read_csv(c.OUT/'junction_environmental_correlations.csv');fig,axes=plt.subplots(1,2,figsize=(14,5),layout='constrained');candidates=list(correlations.candidate.unique());xs=c.CORE+c.EXTRA
 for ax,method in zip(axes,['Pearson','Spearman']):
  matrix=correlations.pivot(index='candidate',columns='existing_X',values=method).loc[candidates,xs].to_numpy();im=ax.imshow(matrix,vmin=-1,vmax=1,cmap='RdBu_r',aspect='auto');ax.set_xticks(range(7),['人口密度†','高齡比','幼年比','道路密度†','major比','號誌密度†','行穿面積比†'],rotation=35,ha='right');ax.set_yticks(range(3),['J','J/A','J/L']);ax.set_title(method+'：全部21配對');
  for i in range(3):
   for j in range(7):ax.text(j,i,f'{matrix[i,j]:.3f}',ha='center',va='center',color='white' if abs(matrix[i,j])>.6 else 'black')
 fig.colorbar(im,ax=axes,label='描述相關（無iid p／CI）',shrink=.75);finish(fig,'12-environment21.png','同尺度完整環境相關；†與 J/A 共用面積分母')
 vifs=pd.read_csv(c.OUT/'junction_candidate_vif.csv');diag=c.read('junction_candidate_design_diagnostics.json')['designs'];fig,axes=plt.subplots(1,2,figsize=(13,5.5),layout='constrained');names=[x['design'] for x in diag];axes[0].barh(names[::-1],[x['maximum_VIF'] for x in diag][::-1],color='#176b87');axes[0].axvline(5,color='#c65b35',linestyle='--');axes[0].axvline(10,color='#b91c1c',linestyle=':');axes[0].set(title='各設計連續X最大VIF',xlabel='VIF（不自動刪核心X）');axes[1].barh(names[::-1],[x['condition_continuous_zscore'] for x in diag][::-1],color='#c65b35');axes[1].set(title='連續X z-score；截距/區dummy不變',xlabel='condition number');finish(fig,'13-design-diagnostics.png','原REG-S3區碼參照相同；全部滿秩，非模型收斂保證')
 fig,axes=plt.subplots(2,2,figsize=(12,9),layout='constrained')
 pairs=[('fixed_area_km2','J_VB1','固定里域面積（km²）','普通J'),('compatible_road_length_km','J_VB1','相容inclusive道路（km）','普通J'),('osm_road_density','osm_junction_node_density_candidate','原道路密度（km/km²）','普通密度J/A'),('osm_road_density','osm_junction_nodes_per_road_km_candidate','原道路密度（km/km²）','每公里普通節點J/L')]
 for ax,(x,y,xl,yl) in zip(axes.flat,pairs):ax.scatter(f[x],f[y],c=f.uncertainty_share_VB1,cmap='viridis',s=15,alpha=.75);ax.set(xlabel=xl,ylabel=yl)
 finish(fig,'14-scale-network-comparison.png','數量、面積與道路量不同；上排只尺度描述，未新增相關配對')
 c.save('city_figure_registry.json',registry);print('Saved',len(registry),'scientific figures')
if __name__=='__main__':run()
