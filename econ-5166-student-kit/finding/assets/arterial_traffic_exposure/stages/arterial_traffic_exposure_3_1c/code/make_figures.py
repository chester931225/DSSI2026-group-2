"""Offline maps and finite before/after charts; no new research models."""
from common import *
os.environ['MPLCONFIGDIR']=str(O/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import geopandas as gp,shapely as sh,numpy as np
def main():
 assert not (O/'figure_registry.csv').exists()
 plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10});reg=[];(O/'figures').mkdir(exist_ok=True)
 note='交工處既有指定日調查；固定456里；©OpenStreetMap contributors / ODbL。代理／候選≠實測全路段流量。'
 def finish(fig,name,title,files):
  fig.text(.02,.008,note,fontsize=8);fig.savefig(O/'figures'/name,dpi=150,bbox_inches='tight');plt.close(fig);reg.append({'figure':'figures/'+name,'title':title,'source_tables':files,'attribution':note,'new_external_basemap':False})
 master=rows(O/'updated_village_eligibility_456.csv');vm={r['village_id']:r for r in master};bd=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp',columns=['CPTVID','geometry']);bd['vid']=bd.CPTVID.astype(str);bd['original']=[yes(vm[v]['original_104']) for v in bd.vid];bd['new']=[yes(vm[v]['new_eligible']) for v in bd.vid]
 fig,ax=plt.subplots(figsize=(10,10));bd.plot(ax=ax,color='#eeeeee',edgecolor='#cccccc',linewidth=.2);bd[bd.original].plot(ax=ax,color='#2b7f94',edgecolor='white',linewidth=.3);bd[bd.new].plot(ax=ax,color='#dd862d',edgecolor='white',linewidth=.4);ax.legend(handles=[Patch(color='#2b7f94',label='原104：身分保持'),Patch(color='#dd862d',label='新增10非微小候選'),Patch(color='#eeeeee',label='其他／固定Pilot未知，不是零流量')],loc='upper left');ax.set_axis_off();ax.set_title('ATER-3.1C：更新114候選，涵蓋12區；不是最終案例');finish(fig,'01_candidate_union_map.png','原104與新增10里','updated_village_eligibility_456.csv')
 paths=rows(O/'evidence/original_path_candidates.csv');seg=rows(O/'reinforcement_segment_registry.csv');obs=rows(O/'evidence/new_observations.csv');valid={r['segment_id'] for r in obs};xy={};from pyproj import Transformer
 tr=Transformer.from_crs(4326,3826,always_xy=True);ww=[json.loads(x) for x in (O/'evidence/pbf/ways.jsonl').read_text(encoding='utf-8').splitlines()]
 for w in ww:
  for n,p in zip(w['node_ids'],w['coordinates_lonlat']):xy[n]=tr.transform(*p)
 for batch in 'ABCD':
  ss=[r for r in rows(O/'frozen_reinforcement_selection.csv') if r['batch']==batch];familyname=ss[0]['road_family'];fig,ax=plt.subplots(figsize=(9,8));coordinates=[]
  for w in ww:
   if family(w['tags'].get('name',''))!=familyname:continue
   co=[tr.transform(*p) for p in w['coordinates_lonlat']];xx,yy=zip(*co);ax.plot(xx,yy,color='#bfc4c7',lw=.7)
  for p in paths:
   if p['batch']==batch and p['version']=='Urban_surface_candidate' and p['path_status']=='ORIGINAL_DIRECTED_SURFACE_CANDIDATE':
    g=sh.from_wkt(p['geometry_wkt']);ax.plot(*g.xy,color='#ad4d61',lw=1,ls='--',alpha=.6)
  for s in seg:
   if s['batch']==batch and s['version']=='Urban_surface_candidate' and s['segment_id'] in valid:g=sh.from_wkt(s['geometry_wkt']);ax.plot(*g.xy,color='#dc8529',lw=3)
  for site in sorted({r['site_proxy'] for r in ss}):
   ns=set(j(next(r['Node_candidate_ids'] for r in ss if r['site_proxy']==site)));pp=[xy[n] for n in ns if n in xy];coordinates+=pp
   if pp:ax.scatter([x for x,y in pp],[y for x,y in pp],s=20,label=site.split('|')[1]+f' ({len(pp)}原Node)',zorder=4)
  xx,yy=zip(*coordinates);pad=max(max(xx)-min(xx),max(yy)-min(yy))*.1+80;ax.set_xlim(min(xx)-pad,max(xx)+pad);ax.set_ylim(min(yy)-pad,max(yy)+pad);ax.set_aspect('equal');ax.ticklabel_format(useOffset=False,style='plain');ax.set_xlabel('EPSG3826 m');ax.set_title(batch+' '+familyname+'：橘色為通過的原生代理共有核心\n紅虛線為原候選，含未通過／未解除條件；點是原Node候選，非官方座標');ax.legend(fontsize=8);fig.tight_layout(rect=(0,.035,1,1));finish(fig,'corridor_'+batch+'_qualification.png',batch+' '+familyname+'有限資格','reinforcement_proxy_qualification.csv; original_path_candidates.csv')
 dist=rows(O/'district_coverage_before_after.csv');fig,ax=plt.subplots(figsize=(12,6));x=np.arange(len(dist));ax.bar(x-.17,[int(r['original_candidates']) for r in dist],.34,label='原104',color='#2b7f94');ax.bar(x+.17,[int(r['updated_candidates']) for r in dist],.34,label='更新114',color='#dd862d');ax.set_xticks(x,[r['district_name'] for r in dist],rotation=35);ax.set_ylabel('非微小候選里數');ax.legend();ax.set_title('地理空白改善：內湖2、文山5；候選不是獨立流量樣本');fig.tight_layout(rect=(0,.04,1,1));finish(fig,'02_district_before_after.png','行政區前後比較','district_coverage_before_after.csv')
 support=rows(O/'environmental_support_before_after.csv');features=list(load(GAP/'full456_quantile_cutpoints.json')['cuts']);fig,ax=plt.subplots(figsize=(11,7));ys=np.arange(len(features));label={'RD':'道路密度RD','MR':'原主要道路比例MR','JF':'交會頻率JF','population_density':'人口密度','elderly_ratio':'高齡比例','area_km2':'里面積','road_length_km':'原道路長','major_road_length_km':'原主要道路長','compatible_road_length_km':'JF相容道路長','ordinary_junction_nodes':'原普通交會Node數'}
 for group,offset,col,legend in [('ORIGINAL_104',-.1,'#2b7f94','原104 vs其餘352'),('UPDATED_UNION',.1,'#dd862d','更新114 vs其餘342')]:ax.scatter([float(next(r['SMD_vs_complement'] for r in support if r['feature']==f and r['group']==group)) for f in features],ys+offset,c=col,label=legend)
 ax.set_yticks(ys,[label[f] for f in features]);ax.invert_yaxis();ax.axvline(0,c='grey',lw=.6);ax.legend();ax.set_xlabel('SMD：每組對其自身補集，等里權重；不是檢定或因果估計');ax.set_title('環境配置仍不均；補強沒有新增原RD／面積支持域尾端');fig.tight_layout(rect=(0,.04,1,1));finish(fig,'03_environment_SMD_before_after.png','SMD前後','environmental_support_before_after.csv')
 quant=rows(O/'quantile_coverage_before_after.csv');fig,ax=plt.subplots(1,2,figsize=(12,5))
 for a,f,title in zip(ax,['RD','area_km2'],['道路密度','里面積']):
  for group,off,col,labeltext in [('ORIGINAL_104',-.18,'#2b7f94','原104'),('UPDATED_UNION',.18,'#dd862d','更新114')]:a.bar(np.arange(1,6)+off,[int(next(r['group_count'] for r in quant if r['feature']==f and r['group']==group and r['bin']==str(i))) for i in range(1,6)],width=.36,color=col,label=labeltext)
  a.set_xticks(range(1,6),['Q1','Q2','Q3','Q4','Q5']);a.set_title(title+'：固定全456切點');a.set_ylabel('候選里數');a.legend()
 fig.suptitle('最低RD分位1→2；不等於已填補低於原最低RD的尾端');fig.tight_layout(rect=(0,.05,1,.94));finish(fig,'04_fixed_quantile_before_after.png','固定分位配置','quantile_coverage_before_after.csv')
 summary=rows(O/'reinforcement_before_after_comparison.csv');fig,ax=plt.subplots(1,2,figsize=(12,5));x=np.arange(3)
 for phase,off,col,labeltext in [('ORIGINAL',-.18,'#2b7f94','原結果'),('UNION',.18,'#dd862d','新聯集')]:
  rr=[next(r for r in summary if r['version']==v and r['phase']==phase) for v in VERS];ax[0].bar(x+off,[float(r['physical_line_union_m'])/1000 for r in rr],.36,color=col,label=labeltext);ax[1].bar(x+off,[int(r['logical_directed_pairs']) for r in rr],.36,color=col,label=labeltext)
 for a,title in zip(ax,['原生代理物理線聯集km（不是監測長）','邏輯有向來源配對（不是獨立樣本）']):a.set_xticks(x,['Base6','Expanded8','Urban候選']);a.set_title(title);a.legend()
 fig.tight_layout(rect=(0,.06,1,1));finish(fig,'05_road_definition_before_after.png','三道路版本','reinforcement_before_after_comparison.csv')
 table('figure_registry.csv',reg);print('Saved',len(reg),'final figures plus4 original source-map evidence files')
if __name__=='__main__':main()
