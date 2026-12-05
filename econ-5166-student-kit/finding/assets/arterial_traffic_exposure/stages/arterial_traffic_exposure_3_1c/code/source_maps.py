"""Original candidate Nodes and Way geometry for manual source-direction review."""
from common import *
os.environ['MPLCONFIGDIR']=str(O/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pyproj import Transformer
def main():
 assert not (O/'evidence/source_map_registry.csv').exists()
 plt.rcParams['font.family']=['Microsoft JhengHei','DejaVu Sans'];tr=Transformer.from_crs(4326,3826,always_xy=True);ww=[json.loads(x) for x in (O/'evidence/pbf/ways.jsonl').read_text(encoding='utf-8').splitlines()];xy={n:tr.transform(*p) for w in ww for n,p in zip(w['node_ids'],w['coordinates_lonlat'])};sel=rows(O/'frozen_reinforcement_selection.csv');reg=[]
 for batch in ['A','B','C','D']:
  rr=[r for r in sel if r['batch']==batch]
  if not rr:continue
  fam=rr[0]['road_family'];ss={r['site_proxy']:j(r['Node_candidate_ids']) for r in rr};fig,ax=plt.subplots(figsize=(9,9));points=[xy[n] for ns in ss.values() for n in ns if n in xy]
  for w in ww:
   t=w['tags'];same=family(t.get('name',''))==fam
   if not same and not any(n in {z for ns in ss.values() for z in ns} for n in w['node_ids']):continue
   pp=[tr.transform(*p) for p in w['coordinates_lonlat']];xx,yy=zip(*pp);ax.plot(xx,yy,color='#368195' if same and surface(t) else '#ae6574' if not surface(t) else '#bbbbbb',lw=1 if same else .7)
  for site,ns in ss.items():
   for n in ns:
    if n not in xy:continue
    x,y=xy[n];ax.scatter([x],[y],s=18,c='#cc7926');ax.annotate(site.split('|')[1]+':'+str(n),(x,y),xytext=(3,4),textcoords='offset points',fontsize=7)
  xx,yy=zip(*points);pad=max(max(xx)-min(xx),max(yy)-min(yy))*.1+80;ax.set_xlim(min(xx)-pad,max(xx)+pad);ax.set_ylim(min(yy)-pad,max(yy)+pad);ax.set_aspect('equal');ax.ticklabel_format(useOffset=False,style='plain');ax.set_title(batch+' '+fam+'：原Node候選集合與原Way\n藍：同名平面；紫：非平面；灰：端點其他道路。不是官方調查座標');ax.set_xlabel('EPSG3826 m');fig.text(.02,.01,'原固定OSM 2025-01-01；©OpenStreetMap contributors / ODbL；交工處既有調查清冊',fontsize=8);fig.tight_layout(rect=(0,.03,1,1));folder=O/'figures';folder.mkdir(exist_ok=True);name='source_'+batch+'_original_nodes.png';fig.savefig(folder/name,dpi=140);plt.close(fig);reg.append({'batch':batch,'road_family':fam,'figure':'figures/'+name,'interpretation':'Original topology candidates only, no new surveyed positions'})
 table('evidence/source_map_registry.csv',reg)
if __name__=='__main__':main()
