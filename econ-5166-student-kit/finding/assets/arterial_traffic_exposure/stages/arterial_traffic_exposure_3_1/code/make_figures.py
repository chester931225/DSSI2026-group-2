"""Offline descriptive figures; no tiled maps or research model execution."""
from control import *
from qualify_segments import j,yes
import os
os.environ['MPLCONFIGDIR']=str(OUT/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np,pandas as pd,geopandas as gpd

def main():
 assert not (OUT/'figure_registry.csv').exists()
 fonts={f.name for f in font_manager.fontManager.ttflist}
 plt.rcParams['font.family']=next((n for n in ['Microsoft JhengHei','Noto Sans CJK TC','Arial Unicode MS','DejaVu Sans'] if n in fonts),'DejaVu Sans')
 plt.rcParams['axes.unicode_minus']=False
 registry=[]
 def finish(fig,n,title,source):
  fig.suptitle(title,fontsize=14);fig.text(.02,.015,'來源：臺北市交工處既有調查；固定里界；© OpenStreetMap contributors (ODbL) | openstreetmap.org/copyright\n限定原生動作代理；灰色＝本有限資料無合格幾何／未審，不表示真實交通量為0。',fontsize=8)
  fig.tight_layout(rect=(0,.085,1,.94));p=OUT/'figures'/n;p.parent.mkdir(exist_ok=True);fig.savefig(p,dpi=160);plt.close(fig)
  registry.append({'figure':p.relative_to(OUT).as_posix(),'title':title,'saved_source_tables':source,'offline':True,'accident_outcome_used':False,'unknown_is_zero':False,'attribution':'Taipei BOTE; fixed village boundaries; © OpenStreetMap contributors / ODbL','sha256':sha(p)})
 master=pd.read_csv(OUT/'village_traffic_eligibility_456.csv',dtype={'village_id':str});orig=master[master.original_104]
 fig,ax=plt.subplots(figsize=(10,6));qs=['Q'+str(i) for i in range(1,8)];x=np.arange(7)
 ax.bar(x-.18,[int(master[q].sum()) for q in qs],.36,label='全部456里');ax.bar(x+.18,[int(orig[q].sum()) for q in qs],.36,label='原104里');ax.set_xticks(x,qs);ax.set_ylabel('具有該資格的里數（可重疊）');ax.legend();finish(fig,'01_eligibility_overview.png','Q1–Q7資格；不是分數或最終案例排序','eligibility_count_summary.csv')
 cov=pd.read_csv(OUT/'village_geometry_coverage_registry.csv',dtype={'village_id':str,'calendar_year':str});urban=cov[cov.version=='Urban_surface_candidate']
 fig,ax=plt.subplots(figsize=(9,6));labels=[];values=[]
 for m,label in [(SMALL,'小型車'),(MOTO,'普通機車')]:
  for y in ['2024','2025']:
   rr=urban[(urban.metric==m)&(urban.calendar_year==y)&(urban.window=='ALL')];labels.append(label+' '+y);values.append(int((rr.effective_line_union_m>10).sum()))
 ax.bar(labels,values,color=['#3c81ad','#95bfd8','#d49b48','#edca93']);ax.set_ylabel('>10m幾何警示口徑的里數');finish(fig,'02_vehicle_year.png','車種與年度分開，不拼接成全年流量','village_geometry_coverage_registry.csv')
 fig,ax=plt.subplots(figsize=(10,6));labels=[];values=[]
 for m,label in [(SMALL,'小型車'),(MOTO,'普通機車')]:
  for y in ['2024','2025']:
   for w in ['07-09','17-19']:
    rr=urban[(urban.metric==m)&(urban.calendar_year==y)&(urban.window==w)];labels.append(label+' '+y+' '+w);values.append(int((rr.effective_line_union_m>10).sum()))
 ax.bar(labels,values);ax.tick_params(axis='x',rotation=35);ax.set_ylabel('>10m原生代理幾何里數');finish(fig,'03_am_pm.png','AM與PM：原生八格完整窗分開呈現','village_geometry_coverage_registry.csv')
 sensitivity=pd.read_csv(OUT/'village_length_threshold_sensitivity.csv');fig,ax=plt.subplots(figsize=(9,6))
 for ver,label in [('Base6','Base6'),('Expanded8','Expanded8'),('Urban_surface_candidate','Urban平面候選')]:
  rr=sensitivity[(sensitivity.version==ver)&(sensitivity.metric=='ANY_NATIVE')&(sensitivity.comparison=='NATIVE_GEOMETRY')].sort_values('threshold_m');ax.plot(rr.threshold_m,rr.villages_456,marker='o',label=label)
 ax.set_xticks([10,50,100,200],['>10','>=50','>=100','>=200']);ax.set_xlabel('有效線聯集長度警示（m）；不是案例篩選門檻');ax.set_ylabel('里數／456');ax.legend();finish(fig,'04_length_sensitivity.png','長度口徑敏感度；不依結果調整門檻','village_length_threshold_sensitivity.csv')
 dd=pd.read_csv(OUT/'district_eligibility_summary.csv');fig,ax=plt.subplots(figsize=(12,6));x=np.arange(len(dd))
 for i,q in enumerate(['Q1','Q2','Q4','Q6']):ax.bar(x+(i-1.5)*.2,dd[q],.2,label=q)
 ax.set_xticks(x,dd.district_name,rotation=35);ax.legend();ax.set_ylabel('具有資格的里數');finish(fig,'05_district_eligibility.png','行政區資料資格；未認證區域代表性','district_eligibility_summary.csv')
 bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['village_id']=bd.CPTVID.astype(str);bd=bd.merge(master,on='village_id',validate='one_to_one')
 def mapped(values,n,title,source):
  df=bd.copy();df['_value']=df.village_id.map(values);fig,ax=plt.subplots(figsize=(9,10));df.plot(ax=ax,color='#e5e5e5',edgecolor='#bdbdbd',linewidth=.25)
  use=df[df._value.notna()];use.plot(ax=ax,column='_value',cmap='YlGnBu',legend=True,edgecolor='white',linewidth=.25,legend_kwds={'label':'資料資格／幾何診斷值，非交通量'});ax.set_axis_off();finish(fig,n,title,source)
 for m,n,title in [(SMALL,'06_small_vehicle_map.png','小型車：指定日原生代理幾何有效長度（m）'),(MOTO,'07_motorcycle_map.png','普通機車：指定日直進動作代理幾何有效長度（m）')]:
  rr=urban[(urban.metric==m)&(urban.calendar_year=='ALL')&(urban.window=='ALL')];mapped({r.village_id:r.effective_line_union_m for r in rr.itertuples() if r.effective_line_union_m>0},n,title,'village_geometry_coverage_registry.csv')
 mapped({r.village_id:1 for r in master.itertuples() if r.Q2},'08_cross_year_map.png','跨年共同車種／方向／窗／原邊資格（Q2）','village_traffic_eligibility_456.csv')
 pairs=pd.read_csv(OUT/'village_pair_source_dependency.csv',dtype={'village_a':str,'village_b':str});ids=sorted(orig.village_id);ix={v:i for i,v in enumerate(ids)};mat=np.full((len(ids),len(ids)),np.nan);codes={'A':1,'B':2,'C':3,'D':0}
 for r in pairs.itertuples():
  if r.village_a in ix and r.village_b in ix:mat[ix[r.village_a],ix[r.village_b]]=codes[r.dependency_type];mat[ix[r.village_b],ix[r.village_a]]=codes[r.dependency_type]
 fig,ax=plt.subplots(figsize=(10,9));im=ax.imshow(mat,cmap=plt.colormaps['viridis'].resampled(4),vmin=-.5,vmax=3.5);cb=fig.colorbar(im,ax=ax,ticks=[0,1,2,3]);cb.ax.set_yticklabels(['D：不足','A：未見直接共用','B：同幹道','C：直接共用']);ax.set_xlabel('原104里，依ID排列');ax.set_ylabel('原104里，依ID排列');finish(fig,'09_source_dependency_matrix.png','來源依賴矩陣；A不代表統計獨立','village_pair_source_dependency.csv')
 rr=cov[(cov.metric=='ANY_NATIVE')&(cov.calendar_year=='ALL')&(cov.window=='ALL')];fig,axes=plt.subplots(1,2,figsize=(13,8))
 for ax,ver,title in zip(axes,['Base6','Urban_surface_candidate'],['原Base6','Urban平面候選']):
  d=bd.copy();lookup={r.village_id:r.effective_line_union_m for r in rr[rr.version==ver].itertuples()};d['_eligible']=d.village_id.map(lookup)>10;d.plot(ax=ax,color='#e5e5e5',edgecolor='#bdbdbd',linewidth=.2);d[d._eligible].plot(ax=ax,color='#3987a5',edgecolor='white',linewidth=.25);ax.set_title(title+'：>10m');ax.set_axis_off()
 finish(fig,'10_base6_urban_comparison.png','道路定義對資料資格的影響；原MR保持','village_geometry_coverage_registry.csv')
 mapped({r.village_id:r.direct_shared_other_villages for r in master.itertuples() if r.Q1},'11_shared_source_map.png','直接共用來源／端點／原邊的其他里數（Q5）','village_traffic_eligibility_456.csv')
 table('figure_registry.csv',registry);print({'figures':len(registry),'network_basemap':False})

if __name__=='__main__':main()
