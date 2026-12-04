"""Enumerate original directed paths, retaining all complex endpoints and intermediates."""
from ater2c_common import *
from ater2c_network import graphs
import networkx as nx,math,shapely as sh,geopandas as gp
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'font.size':10})
def bearing(a,b):return math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]))%360
def main(batch):
 source_nodes='--source-node-sets' in __import__('sys').argv
 tag=batch+'_source_nodes' if source_nodes else batch
 output=OUT/f'paths_batch_{tag}_complete.json';assert not output.exists()
 selected=[c for c in read(OUT/'selected_corridors.json') if c['batch']==batch]
 if batch=='R':
  pp=[r for r in rows(OUT/'corridor_expansion_selection.csv') if r['first_batch']=='R' and 'ROOSEVELT_ALTERNATIVE' in j(r['purposes'])]
  selected=[dict(corridor='羅斯福路',site_proxies=list(dict.fromkeys(r['site_proxy'] for r in pp)),years=['2024','2025'],batch='R')]
 fams={c['corridor'] for c in selected};ways,gg,xy,edges=graphs(fams)
 nodes=rows(A1/'original_node_candidate_inventory.csv');site_nodes=collections.defaultdict(set)
 for n in nodes:site_nodes[n['site_proxy']].add(int(n['node_id']))
 supplement={r['site_proxy']:r for r in read(OUT/f'source_node_sets_batch_{batch}.json')} if source_nodes else {}
 if source_nodes:
  for s,r in supplement.items():site_nodes[s]=set(r['all_candidate_node_ids'])
 pn=collections.defaultdict(set)
 for n in nodes:pn[int(n['node_id'])].add(n['site_proxy'])
 roi={n for c in selected for s in c['site_proxies'] for n in site_nodes[s]};diag={}
 with (ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   if int(r['node_id']) in xy:diag[int(r['node_id'])]=r
 rr=[];ee=[];geoms=[];nodeinfo=[]
 road=gp.read_file(ROOT/'data/temp/unit62a/regional_roads.gpkg');road['family']=road['name'].fillna('').map(family)
 for c in selected:
  fam=c['corridor'];sites=c['site_proxies'];sets={s:site_nodes[s] for s in sites}
  for s in sites:
   for nid in sorted(sets[s]):nodeinfo.append(dict(site_proxy=s,corridor=fam,node_id=nid,x=xy.get(nid,[None,None])[0],y=xy.get(nid,[None,None])[1],diagnostic=diag.get(nid),original_site_candidate=next((n for n in nodes if n['site_proxy']==s and int(n['node_id'])==nid),None),source_direction_supplement=source_nodes and nid not in {int(n['node_id']) for n in nodes if n['site_proxy']==s}))
  for ver in ['Base6','Expanded8','Urban_surface_candidate']:
   graph=gg.get((ver,fam),nx.DiGraph());G=graph.subgraph([n for n in graph if tuple(n[1:])==('0','no','no')]).copy();states={n[0]:n for n in G}
   for a,b in itertools.permutations(sites,2):
    found=0;A=sets[a];B=sets[b]
    for na,nb in itertools.product(sorted(A),sorted(B)):
     if na not in states or nb not in states or na==nb:continue
     try:path=nx.shortest_path(G,states[na],states[nb],weight='length')
     except nx.NetworkXNoPath:continue
     seq=[n[0] for n in path]
     if any(n in A|B for n in seq[1:-1]):continue
     attrs=[G[u][v] for u,v in zip(path,path[1:])];line=sh.LineString([xy[n] for n in seq]);found+=1
     sid=ver+'|'+fam+'|'+a.split('|')[1]+'>'+b.split('|')[1]+'|'+str(na)+'>'+str(nb)
     third=[s for s in sites if s not in [a,b] and set(seq[1:-1])&sets[s]]
     junctions=[n for n in seq[1:-1] if int(diag.get(n,{}).get('physical_branch_count','0'))>=3]
     idx0=min(len(seq)-1,next((i for i in range(1,len(seq)) if math.dist(xy[seq[0]],xy[seq[i]])>=15),len(seq)-1));idx1=next((i for i in range(len(seq)-2,-1,-1) if math.dist(xy[seq[-1]],xy[seq[i]])>=15),0)
     rr.append(dict(segment_id=sid,batch=batch,version=ver,corridor=fam,upstream_site=a,downstream_site=b,from_node=na,to_node=nb,original_node_ids=seq,original_way_ids=list(dict.fromkeys(t['way_id'] for t in attrs)),local_classes=sorted({t['fclass'] for t in attrs}),grade_signature=['0','no','no'],length_m=line.length,upstream_local_travel_azimuth=bearing(xy[seq[0]],xy[seq[idx0]]),downstream_local_travel_azimuth=bearing(xy[seq[idx1]],xy[seq[-1]]),selected_site_candidates_interior=third,all_other_site_candidates_interior=sorted({s for n in seq[1:-1] for s in pn[n] if s not in [a,b]}),intermediate_junction_nodes=junctions,no_saved_survey_candidate_junction_nodes=[n for n in junctions if n not in pn],node_alerts={str(n):diag[n]['uncertainty_reason'] for n in seq if n in diag and diag[n]['uncertainty_reason']},path_status='ORIGINAL_DIRECTED_SURFACE_CANDIDATE',exact_counting_lines_confirmed=None))
     geoms.append(dict(segment_id=sid,batch=batch,version=ver,corridor=fam,geometry=line))
     for step,(u,v,t) in enumerate(zip(seq,seq[1:],attrs)):ee.append(dict(segment_id=sid,step=step,from_node=u,to_node=v,**t))
    if not found:rr.append(dict(segment_id=ver+'|'+fam+'|'+a.split('|')[1]+'>'+b.split('|')[1]+'|NO_PATH',batch=batch,version=ver,corridor=fam,upstream_site=a,downstream_site=b,path_status='NO_STRICT_DIRECTED_SURFACE_PATH',length_m=None,NA_reason='No class/name/grade/direction-compliant original edge path; no snap or invented connection'))
  fig,ax=plt.subplots(figsize=(10,8),constrained_layout=True);road.loc[road.family.isin(set(family(t) for s in sites for t in s.split('|')[2].split('~'))|{fam})].plot(ax=ax,color='#a8b0b6',linewidth=.9)
  pts=[]
  for s in sites:
   ns=sorted(n for n in sets[s] if n in xy);pts.extend(xy[n] for n in ns);ax.scatter([xy[n][0] for n in ns],[xy[n][1] for n in ns],s=35,label=s.split('|')[1])
   for n in ns:ax.annotate(str(n),xy[n],xytext=(3,3),textcoords='offset points',fontsize=6)
  if pts:
   xx,yy=zip(*pts);pad=max(max(xx)-min(xx),max(yy)-min(yy))*.1+80;ax.set_xlim(min(xx)-pad,max(xx)+pad);ax.set_ylim(min(yy)-pad,max(yy)+pad)
  ax.set_aspect('equal');ax.ticklabel_format(useOffset=False,style='plain');ax.legend();ax.set_title(fam+'：封存站點代理與完整原Node候選集合\n未選第一點／最近點；圖中點不是官方調查坐標');ax.set_xlabel('EPSG:3826 東向公尺');ax.set_ylabel('北向公尺');(OUT/'figures').mkdir(exist_ok=True);fig.savefig(OUT/'figures'/ (fam+('_source_direction_nodes.png' if source_nodes else '_original_candidates.png')),dpi=150);plt.close(fig)
 table(f'path_candidates_batch_{tag}.csv',rr);table(f'directed_edge_lineage_batch_{tag}.csv',ee);save(f'evidence/node_candidates_batch_{tag}.json',nodeinfo)
 if geoms:gp.GeoDataFrame(geoms,geometry='geometry',crs=3826).to_file(OUT/f'path_candidates_batch_{tag}.gpkg',layer='original_surface_candidates',driver='GPKG')
 save(output.name,dict(completed=now(),batch=batch,path_rows=len(rr),actual_paths=len(geoms),edge_records=len(ee),model_calls=0))
 print(read(output))
if __name__=='__main__':main(__import__('sys').argv[1])
