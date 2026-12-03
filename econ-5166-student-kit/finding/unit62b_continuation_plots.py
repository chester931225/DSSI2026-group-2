"""Eight new review figures; immutable original QA figures remain untouched."""
import os,json,textwrap
from pathlib import Path
import unit62b_continuation_control as c
os.environ['MPLCONFIGDIR']=str(c.TEMP/'mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import pandas as pd,numpy as np,geopandas as gpd,shapely
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})

def run():
 evidence=c.read('unit62b_supplemental_qa_evidence.json')['cases'];roads=gpd.read_file(c.ROOT/'data/temp/unit62b/regional_pbf_roads.gpkg');boundaries=gpd.read_file(c.ROOT/'data/raw/G97_A_CAVLGE_P.shp');registry=[]
 for case in c.PENDING:
  e=evidence[case];ne=e.get('target_node_evidence',e.get('fallback_node_evidence'));loc=e.get('original_location',c.old('pilot_visual_qa_registry.json')['locations'][0]);x,y=ne['x_m'],ne['y_m']
  if 'center_node_audit' in e:cx,cy=e['original_location']['x_m'],e['original_location']['y_m']
  else:cx,cy=x,y
  radius=90;window=shapely.box(cx-radius,cy-radius,cx+radius,cy+radius);rr=roads.loc[roads.intersects(window)];bb=boundaries.loc[boundaries.intersects(window)]
  fig=plt.figure(figsize=(13,7),layout='constrained');gs=fig.add_gridspec(1,2,width_ratios=[1.25,1]);ax=fig.add_subplot(gs[0]);notes=fig.add_subplot(gs[1]);notes.axis('off')
  rr.plot(ax=ax,color='#94a3b8',linewidth=1.7);bb.boundary.plot(ax=ax,color='#a855f7',linestyle='--',linewidth=1)
  rr.loc[rr.way_id.isin(ne['connected_way_ids'])].plot(ax=ax,color='#176b87',linewidth=2.5)
  ax.scatter(x,y,c='#df5b35',s=100,zorder=6,label=f'原 Node {ne["node_id"]}')
  ax.add_patch(Circle((cx,cy),5,fill=False,color='black',linewidth=1.8,zorder=8,label='QA 中心黑圈（半徑 5m）'))
  ax.set(xlim=(cx-radius,cx+radius),ylim=(cy-radius,cy+radius),xlabel='EPSG:3826 東向座標（m）',ylabel='EPSG:3826 北向座標（m）');ax.set_aspect('equal');ax.ticklabel_format(style='plain',useOffset=False);ax.tick_params(axis='x',rotation=20)
  ax.annotate(f'Node {ne["node_id"]}',(x,y),xytext=(8,9),textcoords='offset points',fontsize=9,bbox=dict(fc='white',alpha=.85,ec='none'))
  tags=[]
  for w in ne['ways']:
   t=w['tags'];tags.append(f"Way {w['way_id']}: "+', '.join(f'{k}={t[k]}' for k in ['highway','layer','bridge','tunnel','junction','access','vehicle','motor_vehicle','area','area:highway'] if k in t))
  common=f"原方法分類：{ne['original_candidate_type']}\n原 Node 分支數：{ne['physical_branch_count']}\n相鄰 Node：{', '.join(map(str,ne['neighbor_node_ids']))}\n\n"
  if 'center_node_audit' in e:
   r=e['center_node_audit'];ax.scatter(cx,cy,marker='x',c='black',s=80,zorder=8,label=f'原 GEO 中心 {r["original_point_id"]}');ax.plot([cx,x],[cy,y],color='#df5b35',linestyle=':',linewidth=2)
   title='原中心與原 Node 是不同位置';body=f"原幾何中心：{r['original_point_id']}\n中心→Node 距離：{r['center_node_distance_m']:.6f} m\n原位置沒有 degree≥3 拓樸交會節點。\n指定 Node 位於原 90m 圖框：{r['target_in_original_square_view']}\n有更近的候選 Node：{r['any_strictly_closer_candidate']}\n\n黑圈／GEO 中心不能由附近 Node 證實。\n保留原 Node 分類，作為另一位置的網絡證據。\n本次為呈現與對應澄清，未證明分類演算法錯誤。"
  elif case=='NEW-11':
   r=e['boundary_assignment'];title='靠近里界，仍為唯一嚴格里內配對';body=f"最近原里界距離：{r['nearest_village_boundary_distance_m']:.9f} m\ncontains：{r['strict_interior_village_ids']}\ncovers：{r['intersecting_village_ids']}\nOverlap：{r['overlap_flag']}\nVB-S1：{r['VB_S1_assignment']}\nVB-S2：{r['VB_S2_assignment']}\n\n不加緩衝、不吸附至里界、不做 1/k。"
   inset=ax.inset_axes([.57,.04,.4,.35]);bb.boundary.plot(ax=inset,color='#a855f7',linestyle='--');inset.scatter(x,y,c='#df5b35',s=35);inset.set(xlim=(x-1,x+1),ylim=(y-1,y+1),title='±1m 真實座標放大');inset.set_aspect('equal');inset.set_xticks([]);inset.set_yticks([])
  else:
   r=e['query'];title='未觀測到真實目標；原 fallback 不是目標';body=f"固定目標：{r['target_category']}\n符合的真實案例：0\n查詢僅既有區域快取，未擴張範圍。\n本圖是原 fallback Node {ne['node_id']}，\n不是新找到的原目標實例。\n\n人工測試支援：\n{r['synthetic_support']}\n\n未觀測類型的真實效度仍未驗證。\nArea:highway-only 未宣稱已通過分類驗證。" if case=='NEW-12' else f"固定目標：{r['target_category']}\n符合的真實案例：0\n查詢僅既有區域快取，未擴張範圍。\n本圖為原 fallback Node {ne['node_id']}，\n不是原目標的真實案例。\n\n人工測試支援：\n{r['synthetic_support']}\n\n人工規則測試不等於真實案例驗證。"
  notes.text(0,.99,'\n'.join(textwrap.fill(line,55) for line in (body+'\n\n'+common+'\n'.join(tags)).splitlines()),va='top',fontsize=9.6,linespacing=1.45)
  ax.legend(loc='upper left',fontsize=8);fig.suptitle(f'{case} — 道路拓樸交會節點補充 QA\n{title}',fontsize=15);fig.supxlabel('2025-01-01 原 OSM Node／Way 快取；紫色虛線為原固定里界。有限圖資 QA，非實體路口真值。新結果待學生確認。',fontsize=10)
  name=f'QA-{case}.png';fig.savefig(c.OUT/name,dpi=170);plt.close(fig);registry.append(dict(case_id=case,path=(c.OUT/name).relative_to(c.ROOT).as_posix(),sha256=c.sha(c.OUT/name),original_figures_overwritten=False,real_target_observed=case not in ['OLD-03','OLD-04','NEW-09','NEW-12'],student_review='Pending'))
 c.save('supplemental_visual_qa_registry.json',registry)
 lines=['# 八案補充 QA：學生審查包','2026-12-02；新結果尚未核准。請逐案檢視圖與資料後決定是否接受有限圖資／方法 QA；不代表實體路口真值。','']
 for r in pd.read_csv(c.DATA/'unit62b_supplemental_qa_results.csv').to_dict('records'):lines.extend([f"## {r['case_id']}",r['technical_result'],f"![{r['case_id']}](QA-{r['case_id']}.png)",''])
 lines.extend(['四類稀有目標未觀測；不將 fallback 當真實驗證。三個幾何中心不等於附近指定 Node。NEW-11 是單一里內節點，非共界點。','依本次 Task 17，需新八案的實際學生接受後，才可建置456里候選、21環境配對與EXT診斷。INT-S2-D10/D20 Deferred；正式變數採用與6.3均未核准。'])
 (c.OUT/'supplemental_qa_student_review.md').write_text('\n\n'.join(lines),encoding='utf8')
 print('Saved8 figures and student review package')
if __name__=='__main__':run()
