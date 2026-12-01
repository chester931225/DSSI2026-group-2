"""Feasibility research figures; all real proxy points visibly unconfirmed."""
from pathlib import Path
import sys,os,math
import unit62a_control as c
sys.path.insert(0,str(c.ROOT/'data/code'))
from unit62a_road_pilot import boundaries
os.environ['MPLCONFIGDIR']=str(c.TEMP/'mpl');(c.TEMP/'mpl').mkdir(exist_ok=True)
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd
import numpy as np
import geopandas as gpd
import shapely as s

plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
def save(name,fig,title,foot=''):
 fig.suptitle(title,fontsize=16,fontweight='bold',y=.99)
 if foot:fig.text(.02,.012,foot,fontsize=9,color='#666666')
 fig.tight_layout(rect=(0,.045,1,.95));fig.savefig(c.OUT/name,dpi=160,bbox_inches='tight');plt.close(fig)
def textpanel(ax,title,body,color='#e8f0f5'):
 ax.set_axis_off();ax.text(.03,.92,title,va='top',fontsize=13,fontweight='bold',transform=ax.transAxes)
 ax.text(.03,.75,body,va='top',fontsize=11,linespacing=1.7,transform=ax.transAxes,bbox=dict(boxstyle='round',fc=color,ec='#b5c3cb',pad=.8))
def build():
 g=boundaries();pilot=pd.read_csv(c.DATA/'pilot_village_results.csv',dtype={'village_id':str},na_values=['__MISSING__']);pts=pd.read_csv(c.DATA/'pilot_geometry_crossings.csv',na_values=['__MISSING__'],dtype={'unique_village_id':str})
 roads=gpd.read_file(c.TEMP/'regional_roads.gpkg');rt=s.STRtree(roads.geometry.to_numpy());vg=g.geometry.to_numpy();vt=s.STRtree(vg)
 pg=gpd.GeoDataFrame(pts,geometry=gpd.points_from_xy(pts.x_m,pts.y_m),crs=3826)
 fig,ax=plt.subplots(1,3,figsize=(14,4.5))
 textpanel(ax[0],'道路「量」與「密度」','RD = L / A\nL：指定道路線表示 km\nA：固定里域 km²\n密度不是流量或岔數')
 textpanel(ax[1],'路口概念與幾何代理','J：經節點連接與平面資格確認\nGEO-P1：幾何交會、仍不確定\n同座標不證明共享 OSM node\n目前只能試算 GEO-P1','#fff1d9')
 textpanel(ax[2],'相容口徑下的精確依賴','ID = J / A；IR = J / L\nID = IR × RD\n全正值：logID = logIR + logRD\n三項不得盲目同入對數模型')
 save('01-concepts.png',fig,'道路密度、交會頻繁程度與交通暴露是不同測量','概念圖；沒有事故關聯估計值。')
 fig,ax=plt.subplots(1,3,figsize=(14,4.8))
 textpanel(ax[0],'既有來源','Geofabrik 2025-01-01\n全臺 SHP 737,817 線\nsource EPSG:4326\nworking EPSG:3826')
 textpanel(ax[1],'保留／缺少','有 osm_id、fclass、oneway\n有 layer、bridge、tunnel\n缺原 node ID／way node序列\n缺 junction／access','#fff1d9')
 textpanel(ax[2],'Level B → 停止全市','凍結24里環境選樣\n未切里線先辨識幾何交會\nGrade conflict保守排除\n所有代理仍未確認；不建456里')
 save('02-source-gate.png',fig,'有道路線與部分高度標籤，仍不足以認定實體路口','全市候選建置僅准 Level A；本次未放寬門檻。')
 fig,axes=plt.subplots(2,4,figsize=(13,7))
 examples=[('普通形狀節點：0',[[(-1,0),(0,.3),(1,0)]]),('T字：3分支',[[(-1,0),(1,0)],[(0,-1),(0,0)]]),('十字：4分支',[[(-1,0),(1,0)],[(0,-1),(0,1)]]),('高架跨越：不連通',[[(-1,0),(1,0)],[(0,-1),(0,1)]]),('分隔路口：原節點不等於實體',[[(-1,-.15),(1,-.15)],[(-1,.15),(1,.15)],[(0,-1),(0,1)]]),('圓環：整體另識別',[[(math.cos(t),math.sin(t)) for t in np.linspace(0,2*math.pi,40)]]),('匝道：另列merge/diverge',[[(-1,0),(0,0),(1,0)],[(0,0),(1,1)]]),('鄰近獨立路口：不盲合併',[[(-1,-.3),(1,-.3)],[(-1,.3),(1,.3)],[(-.4,-1),(-.4,1)],[(.4,-1),(.4,1)]])]
 for k,(title,lines) in enumerate(examples):
  a=axes.flat[k]
  for j,line in enumerate(lines):a.plot(*np.array(line).T,lw=3,color='#cb6556' if k==3 and j else '#496b85',ls='--' if k==3 and j else '-')
  a.set_title(title,fontsize=10);a.set_aspect('equal');a.set_axis_off()
 save('03-synthetic-topology.png',fig,'人工拓樸示意：幾何交叉、共享節點、複雜實體必須分開','全部為人工示意；沒有將示意規則通過冒稱真實資料準確率。')
 fig,axes=plt.subplots(1,2,figsize=(12,8))
 g.plot(ax=axes[0],color='#ececec',edgecolor='white',lw=.2);samplemap=g.merge(pilot,on='village_id');samplemap['選樣角色']=pd.Categorical(samplemap.selection_role.map({'high_RD':'區內最高道路密度','low_RD':'區內最低道路密度'}),categories=['區內最高道路密度','區內最低道路密度'],ordered=True);samplemap.plot(ax=axes[0],column='選樣角色',categorical=True,legend=True,edgecolor='#666666',lw=.4)
 axes[0].set_title('每區原道路密度最低／最高各1里\n共24里；未使用事故、分群或代理結果');axes[0].set_axis_off()
 axes[1].scatter(pilot.osm_road_density,pilot.osm_major_road_ratio,c=['#327da3' if v=='high_RD' else '#d78748' for v in pilot.selection_role],s=40)
 axes[1].set_xlabel('既有道路密度（km/km²）');axes[1].set_ylabel('既有六類主要道路長度比例（fraction）');axes[1].set_title('涵蓋道路密度與主要道路組成差異\n非事故關聯、未選最佳效果')
 save('04-pilot-sample.png',fig,'Pilot事前選樣：原環境極值，各區兩里','目的為辨識失效類型；24里不能估全市路口準確率。')
 fig,axes=plt.subplots(4,6,figsize=(18,13))
 gm=g.set_index('village_id')
 for a,row in zip(axes.flat,pilot.itertuples()):
  poly=gm.loc[row.village_id].geometry;ix=rt.query(poly,predicate='intersects');roads.iloc[ix].plot(ax=a,color='#7b8790',lw=.55)
  gpd.GeoSeries([poly],crs=3826).boundary.plot(ax=a,color='#20272c',lw=.8)
  sub=pg.loc[pg.unique_village_id.eq(row.village_id)]
  sub.loc[sub.proxy_candidate].plot(ax=a,color='#d78900',markersize=6)
  sub.loc[sub.grade_conflict_excluded].plot(ax=a,color='#b12636',marker='x',markersize=9)
  xmin,ymin,xmax,ymax=poly.bounds;a.set_xlim(xmin-40,xmax+40);a.set_ylim(ymin-40,ymax+40);a.set_title(f'{row.district_name} {row.standard_village_name}\n代理{row.geometry_proxy_unique_count}；高度衝突{row.grade_conflict_point_count}',fontsize=9);a.set_axis_off()
 save('05-pilot-networks.png',fig,'24里道路網絡與未確認幾何代理（橘點）；紅叉為高度衝突','原線先辨識、後歸里；所有橘點皆未取得共享OSM節點或地面查核。')
 # Twelve deterministic, varied QA centres. If a category has no candidate, say so and use a recorded fallback.
 rules=[('bridge conflict',pts.grade_conflict_excluded&pts.bridge_present),('tunnel conflict',pts.grade_conflict_excluded&pts.tunnel_present),('boundary',pts.assignment.eq('boundary')),('overlap nonunique',pts.assignment.eq('overlap_nonunique')),('three geometric branches',pts.proxy_candidate&pts.max_signature_geometric_branches.eq(3)),('four geometric branches',pts.proxy_candidate&pts.max_signature_geometric_branches.eq(4)),('many geometric branches',pts.proxy_candidate&pts.max_signature_geometric_branches.ge(5)),('ramp links',pts.fclasses.str.contains('_link')),('no endpoint identity',pts.proxy_candidate&pts.endpoint_pair_N.eq(0)),('tunnel present uncertain',pts.tunnel_present),('multi-line complex candidate',pts.source_rows.str.count('\\|').ge(3)),('nearby distinct candidates',pts.proxy_candidate)]
 from scipy.spatial import cKDTree
 candidate_rows=pts.index[pts.proxy_candidate];xy=pts.loc[candidate_rows,['x_m','y_m']].to_numpy();nearest=cKDTree(xy).query(xy,k=2)[0][:,1]
 close=pd.Series(False,index=pts.index);close.loc[candidate_rows]=nearest<=20
 rules[-1]=('nearby distinct candidates <=20m',close)
 selected=[];used=set()
 for label,mask in rules:
  separated=pd.Series(True,index=pts.index)
  for item in selected:separated &= (pts.x_m-item['x_m'])**2+(pts.y_m-item['y_m'])**2>=300**2
  sub=pts.loc[mask&~pts.point_id.isin(used)&separated].sort_values('point_id')
  fallback=None
  if sub.empty:sub=pts.loc[~pts.point_id.isin(used)&separated].sort_values('point_id');fallback='No observed separated case satisfying target category; first unused point >=300m from earlier centres, not claimed as target.'
  assert not sub.empty,'Unable to select twelve distinct local neighbourhoods'
  row=sub.iloc[0];used.add(row.point_id);selected.append({'target_case':label,'point_id':row.point_id,'x_m':row.x_m,'y_m':row.y_m,'fallback':fallback,'human_review':'Pending; source internal diagnostic only','radius_m':90})
 c.save('pilot_visual_QA_registry.json',{'selection':'Fixed category order, first point_id not reused; >=300m between centres; no accident data; no success-only sample','locations':selected,'independent_ground_truth':False,'precision_recall_accuracy':None})
 for page in range(3):
  fig,axes=plt.subplots(2,4,figsize=(18,9))
  for j,item in enumerate(selected[page*4:page*4+4]):
   p=s.Point(item['x_m'],item['y_m']);view=p.buffer(90);ix=rt.query(view,predicate='intersects');sub=pg.loc[pg.geometry.intersects(view)]
   for a in axes.flat[j*2:j*2+2]:
    near=roads.iloc[ix];near.loc[~near.bridge.eq('T')&~near.tunnel.eq('T')].plot(ax=a,color='#80909c',lw=1.3)
    for key,color in [('bridge','#994e93'),('tunnel','#347eb5')]:
     f=near.loc[near[key].eq('T')]
     if len(f):f.plot(ax=a,color=color,lw=2)
    vi=vt.query(view,predicate='intersects');g.iloc[vi].boundary.plot(ax=a,color='#292929',lw=.9,ls='--')
    a.set_xlim(p.x-90,p.x+90);a.set_ylim(p.y-90,p.y+90);a.set_aspect('equal');a.set_axis_off()
   left,right=axes.flat[j*2],axes.flat[j*2+1]
   left.set_title(f'QA{page*4+j+1:02d} 原線／高度標籤\n{item["target_case"]}',fontsize=10)
   if len(sub.loc[sub.proxy_candidate]):sub.loc[sub.proxy_candidate].plot(ax=right,color='#de9700',markersize=26)
   if len(sub.loc[sub.grade_conflict_excluded]):sub.loc[sub.grade_conflict_excluded].plot(ax=right,color='#c22b3d',marker='x',markersize=40)
   right.scatter([p.x],[p.y],facecolors='none',edgecolors='black',s=120,lw=1.2)
   right.set_title(f'{item["point_id"]}：代理／排除／邊界\n'+('目標類型無案例，已記錄替代' if item['fallback'] else '仍未確認共享node；整合Blocked'),fontsize=10)
  save(f'06{chr(97+page)}-local-QA.png',fig,f'真實局部QA {page*4+1}–{page*4+4}：未只挑成功交會','橘點：不確定代理；紅叉：高度衝突；紫線：bridge；藍線：tunnel；虛線：原里界。半徑90m。')
 fig,ax=plt.subplots(1,2,figsize=(12,4.5))
 comparison=pd.read_csv(c.OUT/'intersection_method_comparison.csv',na_values=['__MISSING__'])
 textpanel(ax[0],'INT-S1／INT-S2','原始node ID未保留\n不能辨認原始共享節點\n真實複雜路口整合Blocked\n10／20m只測人工合格情境','#fff1d9')
 rec=c.read('pilot_processing_receipt.json');textpanel(ax[1],'GEO-P1：只限Pilot',f'24里；{rec["proxy_candidates"]:,}唯一幾何代理點\n全數未確認（不是實體路口數）\n{rec["grade_conflict_points"]}點有高度標籤衝突\n全456候選資料：未建立')
 save('07-method-comparison.png',fig,'方法比較：可計算的代理不等於拓樸資格通過')
 devices=pd.read_csv(c.DATA/'current_vd_equipment_locations.csv',dtype={'unique_village_id':str},na_values=['__MISSING__']);audit=c.read('traffic_xml_evidence_audit.json')
 fig,ax=plt.subplots(1,2,figsize=(12,7))
 counts=devices.unique_village_id.value_counts();view=g.copy();view['current_equipment_N']=view.village_id.map(counts).fillna(0)
 view.plot(ax=ax[0],column='current_equipment_N',cmap='Blues',legend=True,legend_kwds={'label':'唯一里內設備點數（座）'},edgecolor='#999999',lw=.2);ax[0].set_axis_off();ax[0].set_title('2026靜態設備點數，非歷史車流涵蓋')
 textpanel(ax[1],'只能量測「現況設備點」',f'XML UpdateTime：2026-11-11\n{audit["static_devices"]}設備；唯一里內{audit["unique_interior_devices"]}\n{audit["current_equipment_villages"]}/456里有設備（54.17%）\n歷史有效流量村里涵蓋：未知\n代表路段長度涵蓋：未知\n舊VD時間戳：2024-11-14\n不得與2026位置硬接為暴露')
 save('08-current-equipment.png',fig,'設備位置存在，不證明2024–2025有效車流或完整道路暴露','地圖0只指這份2026快照沒有唯一里內設備點，不代表無車流或無歷史設備。')
 fig,ax=plt.subplots(1,3,figsize=(15,5.3))
 textpanel(ax[0],'年度調查：已核對內容','2024 A001：09/10（二）\n2025 A001：09/03（三）\n每年路段索引列23站\n只抽核首站，未下載全部\n有車種輛數、方向、PCU總計')
 textpanel(ax[1],'時間不足以作AADT','主觀測07–09、17:30–21:30\n另列尖峰滾動小時，不能重複加總\n沒有完整全天／假日／季節\n沒有22–06深夜\n不能完整對齊T5五時段','#fff1d9')
 textpanel(ax[2],'TDX歷史：須再驗證','官方文件提到2021-07以後\n臺北2024/25實際完整性未知\n會員key／方案可能必要\n本次未登入、申請或付費\n不能把服務存在當資料到手')
 save('09-historical-availability.png',fig,'2024／2025少量歷史站表可取得；完整交通暴露仍未具備')
 fig,ax=plt.subplots(1,3,figsize=(15,5))
 textpanel(ax[0],'需要先具備','完整日期與相容單位車流\n設備真正服務路段及方向\n歷史link幾何→OSM對照\n有效路段切里長度\n未監測道路處理契約')
 textpanel(ax[1],'VKT單位／時間','日均：Σ AADT × L(km)\n2024年：日均 × 366\n2025年：日均 × 365\nPooled：兩年度相加\n逐日實量加總不再乘天數')
 textpanel(ax[2],'目前停止位置','只有部分調查站交通量\n無全里合格道路分母\nPCU不是輛次\nVKT不是行人暴露\n不計任何實際事故率','#fff1d9')
 save('10-vkt-pipeline.png',fig,'VKT可寫出公式，不代表目前可以建置有效分母','此圖為方法與單位示意；未使用真實事故Outcome或計算事故率。')
 fig,ax=plt.subplots(2,2,figsize=(13,8))
 textpanel(ax[0,0],'A｜維持原主要研究（建議）','新增成本最低；保留測量限制\n原6H／11比較／REG-S3不改\n6.3仍需另授權')
 textpanel(ax[0,1],'B｜補路口（先暫緩）','現有LevelB不夠\n另取同時點node-way拓樸與QA\n不能以幾何代理取代')
 textpanel(ax[1,0],'C｜局部車流（可另議）','2024／2025站表抽核已成立\n另定站點、日期及道路研究範圍\n不可外推456里暴露')
 textpanel(ax[1,1],'D｜完整VKT（另立研究）','T3/T4尚未具備\n歷史取得／配對／缺失推估成本高\n不建議阻擋目前課程主線','#fff1d9')
 save('11-options.png',fig,'方案選擇：A供目前採決；C為最具體的可選後續；B/D有資料門檻')
 return sorted(p.name for p in c.OUT.glob('*.png'))
if __name__=='__main__':print(build())
