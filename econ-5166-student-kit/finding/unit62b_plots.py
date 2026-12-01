"""Actual historic topology figures; artificial concepts explicitly labelled."""
from pathlib import Path
import os,json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import unit62b_control as c
os.environ.setdefault('MPLCONFIGDIR',str(c.TEMP/'mpl'))
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd,numpy as np,geopandas as gpd,shapely as s
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10,'figure.dpi':120})
FIGURES=[]
def save(fig,name,caption):
 fig.savefig(c.OUT/name,dpi=150,bbox_inches='tight');plt.close(fig);FIGURES.append(dict(file=name,caption=caption,artificial='人工' in caption))
def textfig(name,title,boxes,footer):
 fig,ax=plt.subplots(figsize=(12,6));ax.axis('off');ax.set_title(title,fontsize=17,pad=20)
 for i,(head,body) in enumerate(boxes):
  x=.04+i*.48;ax.text(x,.87,head,fontsize=14,weight='bold',va='top');ax.text(x,.73,body,fontsize=12,va='top',linespacing=1.8,bbox=dict(boxstyle='round,pad=.7',fc='#edf3f5',ec='#aac1ca'))
 ax.text(.04,.05,footer,fontsize=11,color='#6b3349');save(fig,name,title+'；'+footer)
def run():
 res=pd.read_csv(c.DATA/'pilot_intersection_features.csv',dtype={'village_id':str});length=pd.read_csv(c.DATA/'road_length_compatibility.csv',dtype={'village_id':str});nodes=pd.read_csv(c.DATA/'pilot_topological_junction_nodes.csv');cmp=pd.read_csv(c.OUT/'geometry_topology_comparison.csv');b=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');b.CPTVID=b.CPTVID.astype(str)
 textfig('01-source-structure.png','同快照：SHP 與 PBF 保存的證據不同',[
 ('原 Geofabrik SHP','Way ID、道路幾何與有限標籤\n737,817 全臺道路圖徵\n缺原始 Node ID／有序參照\n原檔 CRS：EPSG4326'),
 ('指定歷史 PBF','Node ID＋Way ordered references\n22,817,280 Nodes；1,593,597 Ways\n原15類道路參照缺失：0\n2025-01-01T21:21:00Z')], '拓樸連接證據改善，不等於取得官方實體路口真值。')
 fig,ax=plt.subplots(1,2,figsize=(13,5));x=length.original_effective_m/1000;y=length.pbf_effective_m/1000
 ax[0].scatter(x,y,s=12,alpha=.6);lo=0;hi=max(x.max(),y.max());ax[0].plot([lo,hi],[lo,hi],color='grey',lw=1);ax[0].set(xlabel='原 effective 道路長度（km）',ylabel='PBF 相同口徑長度（km）',title='456里：同口徑長度一致')
 d=length.effective_difference_m.abs();ax[1].hist(d,bins=20,color='#32849b');ax[1].set(xlabel='絕對差（m；浮點運算尺度）',ylabel='行政里數',title=f'最大差 {d.max():.2e} m');fig.suptitle('PBF–SHP：40,322個區域 Way ID／類別全數一致；保留 inclusive 與 effective 口徑');save(fig,'02-road-length.png','456里道路長度相容比較；沒有替換原正式道路變數。')
 # Explicit artificial graph simplification examples, not Taipei observations.
 fig,axs=plt.subplots(1,2,figsize=(12,4.5))
 for ax,simple in zip(axs,[False,True]):
  ax.plot([-2,2],[0,0],color='#688694',lw=3);ax.plot([0,0],[0,2],color='#688694',lw=3);pts=[(-2,0),(-1,0),(0,0),(1,0),(2,0),(0,1),(0,2)] if not simple else [(-2,0),(0,0),(2,0),(0,2)]
  ax.scatter(*zip(*pts),s=60,c=['#ac2a55' if p==(0,0) else '#206c89' for p in pts],zorder=4);ax.set(xlim=(-2.5,2.5),ylim=(-.5,2.5),xlabel='人工 x（任意單位）',ylabel='人工 y（任意單位）',title='保留原始形狀節點' if not simple else '僅壓縮 degree2 鏈；交會連接保持');ax.set_aspect('equal')
 fig.suptitle('人工示意：拓樸簡化不將普通 degree2 當成路口');save(fig,'03-simplification-concept.png','人工示意，非臺北估計值；真實簡化節點／路段／長度另列核對表。')
 textfig('04-node-branch.png','人工 Node–Way 示意：實體分支與 directed degree 不同',[
 ('共享原始 Node 0','Way A：1 → 0 → 2\nWay B：3 → 0\n鄰接集合 {1,2,3}\n實體分支＝3'),
 ('雙向 graph 表示','A 正反向 edges 不增加實體分支\n只去重同一 unordered node pair\n不同原 Node 的幾何交叉不連接\n重複／重訪與高度衝突另標示')], '人工規則測試不是路口辨識 accuracy。')
 textfig('05-grade-policy.png','平面／立體：共享連接與高度標籤共同判讀',[
 ('可追溯證據','不同 Node ID 幾何交叉：不連接\n共享 ID 且分支≥3：拓樸交會候選\n橋頭／隧道口：保留原連接\n矛盾標籤：不確定，等待 QA'),
 ('仍然受限','缺 layer 不證明在地面\n缺 access 不證明通行完整\n圓環入口與匝道不算普通路口\nOSM 缺漏仍需歷史人工證據')], '主計數稱 INT-S1 拓樸交會節點候選，不稱確認實體路口。')
 fig,ax=plt.subplots(figsize=(9,9));b.plot(ax=ax,color='#f1f2f0',edgecolor='#b0b7ba',lw=.25);g=b.merge(res[['village_id']],left_on='CPTVID',right_on='village_id');g.plot(ax=ax,color='#eaad54',edgecolor='#78472f',lw=.4);ax.set(title='原凍結24里 Pilot：每區原道路密度最低／最高各1里',xlabel='EPSG3826 東向（m）',ylabel='EPSG3826 北向（m）');save(fig,'06-frozen-pilot.png','24里ID保持；沒有使用事故、分群或新路口數重新選樣。')
 fig,ax=plt.subplots(figsize=(14,7));xx=np.arange(24);labels=res.district_name.str.replace('區','')+' '+res.standard_village_name
 ax.bar(xx-.18,res.GEO_P1,.36,label='原 GEO-P1 未確認幾何代理',color='#e0a34e');ax.bar(xx+.18,res.INT_S1_ordinary_count,.36,label='新 INT-S1 普通拓樸交會節點候選',color='#276b8b');ax.set_xticks(xx,labels,rotation=65,ha='right');ax.set(ylabel='唯一內部點／Node 計數',title='24里新舊方法：不同概念、不同排除政策；原幾何代理不是真值');ax.legend();save(fig,'07-pilot-comparison.png','完整24里GEO-P1與INT-S1比較；不把方法一致率稱為辨識準確率。')
 fig,ax=plt.subplots(1,2,figsize=(12,5));sub=cmp.loc[cmp.old_grade_conflict];cats=sub.loc[sub.representation_match_0_10m].new_candidate_type.value_counts();cats.loc['no shared degree≥3 node within0.10m']=(~sub.representation_match_0_10m).sum();ax[0].barh(cats.index,cats.values,color='#727ca2');ax[0].set(xlabel='原高度衝突位置數',title='原303個高度衝突點重新診斷')
 ax[1].hist(cmp.distance_m,bins=35,color='#4e94a2');ax[1].set(xlabel='至最近拓樸 degree≥3 Node（m）',ylabel='原幾何交點紀錄數',title='完整2,013位置的表示差異');save(fig,'08-geometry-topology.png','原303高度衝突及2013幾何位置完整比較；0.10m只比表示位置，非拓樸推斷容差。')
 textfig('09-consolidation-gate.png','INT-S2-D10／D20：距離不是實體路口識別',[
 ('人工有前提示意','x=0與8m；同 entity、同高度\n有連接且無獨立路口證據\n可列同一整合候選\n群內最大距離須≤10／20m'),
 ('真實資料狀態','尚無獨立同 entity 判定\n鄰近分隔道路／兩路口易混淆\nD10、D20計數均 NA\nBlocked；不以距離盲目合併')], '不產生「零次合併＝已成功 INT-S2」的假結果。')
 # Reuse exact old12 QA centers and new bounded locations; two representations per case.
 origroadmeta=json.loads((ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility/regional_road_read.json').read_text());shp=gpd.read_file(ROOT/origroadmeta['cache_path']);pbf=gpd.read_file(c.TEMP/'regional_pbf_roads.gpkg');allnodes=pd.read_csv(c.TEMP/'regional_junction_diagnostics.csv');geo=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv');qa=c.read('pilot_visual_qa_registry.json')['locations']
 legend=[Line2D([0],[0],color='#a6b4b9',label='原符合資格道路'),Line2D([0],[0],marker='o',color='w',markerfacecolor='#e5a03a',label='GEO-P1／原交點'),Line2D([0],[0],marker='o',color='w',markerfacecolor='#ad2c55',label='普通拓樸候選'),Line2D([0],[0],marker='x',color='#725ca3',label='不確定／特殊交會')]
 for page in range(6):
  part=qa[page*4:(page+1)*4]
  if not part:continue
  fig,axs=plt.subplots(len(part),2,figsize=(14,3.7*len(part)),squeeze=False)
  for i,loc in enumerate(part):
   x,y=loc['x_m'],loc['y_m'];r=loc['radius_m'];box=s.box(x-r,y-r,x+r,y+r)
   for j,(road,label) in enumerate([(shp,'原 SHP＋幾何紀錄'),(pbf,'歷史 PBF＋共享 Node 候選')]):
    ax=axs[i,j];sel=road.loc[road.intersects(box)]
    if len(sel):sel.plot(ax=ax,color='#a6b4b9',lw=1.2)
    border=b.loc[b.intersects(box)]
    if len(border):border.boundary.plot(ax=ax,color='#677b84',lw=.5,linestyle=':')
    gp=geo.loc[geo.x_m.between(x-r,x+r)&geo.y_m.between(y-r,y+r)]
    if j==0:ax.scatter(gp.x_m,gp.y_m,s=14,c='#e5a03a',zorder=3)
    else:
     pp=allnodes.loc[allnodes.x_m.between(x-r,x+r)&allnodes.y_m.between(y-r,y+r)];valid=pp.candidate_valid
     ax.scatter(pp.loc[valid,'x_m'],pp.loc[valid,'y_m'],s=24,c='#ad2c55',zorder=4);ax.scatter(pp.loc[~valid,'x_m'],pp.loc[~valid,'y_m'],s=24,c='#725ca3',marker='x',zorder=4)
    ax.scatter([x],[y],s=90,facecolors='none',edgecolors='black',linewidths=1,zorder=5);ax.set(xlim=(x-r,x+r),ylim=(y-r,y+r),xlabel='東向（m）',ylabel='北向（m）',title=f"{loc['case_id']} {loc['target_case']}｜{label}");ax.set_aspect('equal');ax.ticklabel_format(style='plain',useOffset=False)
    ax.text(.01,.02,'目標類型未找到：fallback' if loc.get('fallback') else 'INT-S2未執行；人工審查Pending',transform=ax.transAxes,fontsize=8,color='#71394d',bbox=dict(fc='white',alpha=.8,ec='none'))
  fig.legend(handles=legend,loc='upper center',ncol=4,bbox_to_anchor=(.5,1.01));fig.tight_layout();save(fig,f'10-qa-{page+1:02d}.png',f"真實歷史 OSM QA 第{page+1}頁；中心／範圍可追溯，非地面真值；必要人工簽核尚未完成。")
 fig,ax=plt.subplots(figsize=(13,6));xx=np.arange(24);bottom=np.zeros(24)
 for col,label,color in [('INT_S1_ordinary_count','普通拓樸交會候選','#276b8b'),('uncertain_count','標籤／通行等不確定','#9d6bab'),('ramp_junction_node_count','匝道／高速網絡交會','#5b9da8'),('roundabout_entry_node_count','圓環入口 Node（非圓環處數）','#75a26e')]:
  ax.bar(xx,res[col],bottom=bottom,label=label,color=color);bottom+=res[col]
 ax.set_xticks(xx,labels,rotation=65,ha='right');ax.set(ylabel='原始 degree≥3 Node 數',title='24里候選分層：普通、特殊與不確定分開');ax.legend();save(fig,'11-pilot-types.png','各Pilot完整分層；同一圓環的入口節點不冒充多個普通實體路口。')
 textfig('12-boundary-policy.png','人工共界示意：整數內部計數與分配權重不同',[
 ('VB-S1','唯一內部：整數1\n恰在兩里共界：不強配\n微量重疊／孔洞另保留\n不修復原里界、不吸附節點'),
 ('VB-S2','合格共界涉及 k 里：各1/k\n兩里示意：0.5＋0.5＝1\n市界、重疊與代表點敏感分開\n全市建置尚未獲人工核准')], '人工政策驗證，不宣稱已完成全456里路口特徵。')
 textfig('13-adoption.png','本輪採用判定：拓樸問題改善，實體路口仍需審查',[
 ('已取得的改善','同快照 PBF／原始有序 Node\n40,322 Way ID與分類一致\n原24里INT-S1可追溯 Pilot\n原12 QA與有限新 QA清冊'),
 ('研究採用仍待決','INT-S1：條件式描述候選\nINT-S2：Blocked\n全市：Status B，人工 QA Pending\n21環境配對／VIF未執行')], '原171模型、6H及正式Registry保持；車流／VKT暫緩；不自動進6.3。')
 c.save('figure_registry.json',dict(figures=FIGURES,fullcity_maps_not_executed='StatusB human gate; no456 shell',environment_figures_not_executed='No qualified fullcity feature table',new_outcome_scatter_correlation_regression_figures=0))
 print('Saved figures',len(FIGURES))
def actual_simplification():
 qa=c.read('pilot_visual_qa_registry.json')['locations'][12];x,y,r=qa['x_m'],qa['y_m'],qa['radius_m'];box=s.box(x-r,y-r,x+r,y+r)
 roads=gpd.read_file(c.TEMP/'regional_pbf_roads.gpkg');seg=gpd.read_file(c.TEMP/'topological_segments.gpkg');nd=pd.read_csv(c.TEMP/'regional_graph_node_diagnostics.csv');nd=nd.loc[nd.x_m.between(x-r,x+r)&nd.y_m.between(y-r,y+r)]
 local=seg.loc[seg.intersects(box)];anchor=set(local.from_node)|set(local.to_node)
 fig,axs=plt.subplots(1,2,figsize=(12,6))
 for j,ax in enumerate(axs):
  roads.loc[roads.intersects(box)].plot(ax=ax,color='#9eaeb7',lw=1.1)
  shown=nd if j==0 else nd.loc[nd.node_id.isin(anchor)]
  ax.scatter(shown.x_m,shown.y_m,s=13 if j==0 else 30,c='#276b8b' if j==0 else '#ad2c55',zorder=3)
  ax.set(xlim=(x-r,x+r),ylim=(y-r,y+r),xlabel='EPSG3826 東向（m）',ylabel='EPSG3826 北向（m）',title='原始 Node 與完整道路幾何' if j==0 else '簡化路段端點；degree2形狀仍存線內');ax.set_aspect('equal');ax.ticklabel_format(style='plain',useOffset=False)
 fig.suptitle('真實歷史 PBF：只壓縮可追溯 degree2 鏈，全部292,891條實體edge均恰保留一次');save(fig,'14-real-simplification.png','真實PBF局部簡化前後；道路座標不簡化、不吸附，保留class／grade變更點。')
 registry=c.read('figure_registry.json');registry['figures']=[f for f in registry['figures'] if f['file']!='14-real-simplification.png']+FIGURES;c.save('figure_registry.json',registry)
def conflict_figure():
 cmp=pd.read_csv(c.OUT/'geometry_topology_comparison.csv');sub=cmp.loc[cmp.old_grade_conflict]
 counts=[int((~sub.representation_match_0_10m).sum()),int((sub.representation_match_0_10m&sub.new_candidate_type.eq('uncertain')).sum()),int((sub.representation_match_0_10m&sub.new_candidate_type.eq('ordinary_topological_junction')).sum())]
 fig,ax=plt.subplots(1,2,figsize=(12,5));bars=ax[0].barh(['0.10m內無拓樸交會Node','對應仍不確定Node','附近有普通候選；非全部道路相連'],counts,color='#727ca2');ax[0].bar_label(bars,padding=4);ax[0].set(xlim=(0,310),xlabel='原高度衝突位置數',title='原303個高度衝突位置重新診斷')
 ax[1].hist(cmp.distance_m,bins=35,color='#4e94a2');ax[1].set(xlabel='至最近拓樸degree≥3 Node（m）',ylabel='原幾何交點紀錄數',title='完整2,013位置的表示差異');fig.tight_layout();save(fig,'08-geometry-topology.png','原303高度衝突及2013幾何位置完整比較；0.10m只比表示位置，非拓樸推斷容差。')
if __name__=='__main__':
 if '--actual-only' in sys.argv:actual_simplification()
 elif '--conflict-only' in sys.argv:conflict_figure()
 else:
  run();FIGURES.clear();actual_simplification();FIGURES.clear();conflict_figure()
