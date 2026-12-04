"""Original directed same-family routes between selected operational complexes."""
from ater2_common import *
import networkx as nx,shapely as sh,geopandas as gp
import numpy as np
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']=['Microsoft JhengHei','DejaVu Sans']
def main():
 assert not (OUT/'paths_complete.json').exists()
 picks=rows(OUT/'corridor_pilot_selection.csv');sel={}
 for r in picks:sel[(r['corridor'],int(r['site_order']))]=r
 ww,gg,xy,edges=graphs();bd,vg,tree,shared=geodata();city=sh.union_all(vg)
 allnodes=rows(A1/'original_node_candidate_inventory.csv');byid={}
 for r in allnodes:byid[int(r['node_id'])]=r
 candby=collections.defaultdict(set)
 for r in allnodes:candby[int(r['node_id'])].add(r['site_proxy'])
 nodewanted={n for g in gg.values() for n,*_ in g.nodes};diag={}
 with (ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   if int(r['node_id']) in nodewanted:diag[int(r['node_id'])]=r
 pathrows=[];edgeout=[];geoms=[];nodeevidence=[]
 for fam in dict.fromkeys(r['corridor'] for r in picks):
  ss=[sel[(fam,i)] for i in [1,2,3]]
  # Full original shared-node candidate sets retained. No one-point centroid or nearest choice.
  sets={r['station_code']:set(j(r['candidate_original_nodes'])) for r in ss}
  for r in ss:
   for n in sorted(sets[r['station_code']]):
    incident=[e for e in edges if e['family']==fam and n in [e['a'],e['b']]]
    nodeevidence.append(dict(corridor=fam,station_code=r['station_code'],node_id=n,x=xy[n][0],y=xy[n][1],diagnostic=diag.get(n),incident_arterial_edges=[{k:v for k,v in e.items() if k!='geometry'} for e in incident]))
  for version in ['Base6','Expanded8','Urban_surface_candidate']:
   G=gg.get((version,fam),nx.DiGraph())
   # Only surface-to-surface paths used in Pilot even when broad Base6 admits grade roads.
   G=G.subgraph([n for n in G if tuple(n[1:])==('0','no','no')]).copy()
   states={n[0]:n for n in G}
   for up,down in zip(ss,ss[1:]):
    for a,b in [(up,down),(down,up)]:
     codea=a['station_code'];codeb=b['station_code'];A=sets[codea];B=sets[codeb];found=[]
     for na in sorted(A):
      if na not in states:continue
      for nb in sorted(B):
       if nb not in states:continue
       try:path=nx.shortest_path(G,states[na],states[nb],weight='length')
       except nx.NetworkXNoPath:continue
       ids=[n[0] for n in path]
       # Boundary-to-boundary path, not arbitrary internal complex origin/destination.
       if any(n in A|B for n in ids[1:-1]):continue
       route=sh.LineString([xy[n] for n in ids]);attrs=[G[u][v] for u,v in zip(path,path[1:])]
       others=sorted(set(s for n in ids[1:-1] for s in candby[n] if s not in [a['site_proxy'],b['site_proxy']]))
       junctions=[n for n in ids[1:-1] if int(diag.get(n,{}).get('physical_branch_count','0'))>=3]
       nonsurveyed=[n for n in junctions if n not in candby]
       gradealerts={str(n):diag[n]['uncertainty_reason'] for n in ids if n in diag and diag[n]['uncertainty_reason']}
       idx=f'{version}|{fam}|{codea}>{codeb}|{na}>{nb}'
       row=dict(segment_id=idx,version=version,corridor=fam,upstream_station=codea,downstream_station=codeb,upstream_site_proxy=a['site_proxy'],downstream_site_proxy=b['site_proxy'],from_node=na,to_node=nb,original_node_ids=ids,original_way_ids=list(dict.fromkeys(e['way_id'] for e in attrs)),original_names=list(dict.fromkeys(e['name'] for e in attrs)),local_classes=sorted({e['fclass'] for e in attrs}),grade_signature=['0','no','no'],network_length_m=route.length,edge_length_sum_m=sum(e['length'] for e in attrs),intermediate_junction_nodes=junctions,unreviewed_survey_site_candidates=others,intermediate_no_catalogue_candidate_nodes=nonsurveyed,node_uncertainty_reasons=gradealerts,compatible_villages=sorted(bd.vid.iloc[tree.query(route,predicate='intersects')]),official_counting_line_position_confirmed=None,path_status='DIRECTED_TOPOLOGY_CANDIDATE_PENDING_APPROACH_REVIEW',survey_overlap_risk='Unknown field counting line within each operational intersection complex',whole_segment_flow_observed=None)
       found.append(row);pathrows.append(row);geoms.append(dict(segment_id=idx,version=version,corridor=fam,upstream=codea,downstream=codeb,geometry=route))
       for step,(u,v,e) in enumerate(zip(ids,ids[1:],attrs)):
        edgeout.append(dict(segment_id=idx,step=step,from_node=u,to_node=v,**e))
     if not found:pathrows.append(dict(segment_id=f'{version}|{fam}|{codea}>{codeb}|NO_PATH',version=version,corridor=fam,upstream_station=codea,downstream_station=codeb,path_status='NO_LEGAL_SAME_FAMILY_SURFACE_PATH',network_length_m=None,NA_reason='Selected class, original connectivity, direction or grade-state exclusion; no snap or link insertion'))
  # Candidate map before visual review, original Nodes retained and labelled.
  fig,ax=plt.subplots(figsize=(10,9),constrained_layout=True)
  relevant=[e for e in edges if e['family']==fam]
  for e in relevant:
   xs,ys=e['geometry'].xy;ax.plot(xs,ys,color='#a8b0b7' if e['grade']==('0','no','no') else '#c44747',lw=1)
  pts=[xy[n] for ns in sets.values() for n in ns]
  for i,r in enumerate(ss):
   ns=sorted(sets[r['station_code']]);ax.scatter([xy[n][0] for n in ns],[xy[n][1] for n in ns],s=35,label=r['station_code']+' 原Node集合')
   for n in ns:ax.annotate(str(n),xy[n],fontsize=6,xytext=(3,3),textcoords='offset points')
  if pts:
   xx=[p[0] for p in pts];yy=[p[1] for p in pts];ax.set_xlim(min(xx)-250,max(xx)+250);ax.set_ylim(min(yy)-250,max(yy)+250)
  ax.set_aspect('equal');ax.ticklabel_format(useOffset=False,style='plain');ax.legend(loc='best');ax.set_title(fam+'：原道路與候選路口集合\n灰=平面標籤，紅=其他層級；皆非官方調查座標');ax.set_xlabel('EPSG:3826 東向公尺');ax.set_ylabel('北向公尺')
  folder=OUT/'figures';folder.mkdir(exist_ok=True);fig.savefig(folder/(fam+'_candidate_topology.png'),dpi=160);plt.close(fig)
 table('arterial_segment_registry.csv',pathrows);table('segment_original_directed_edges.csv',edgeout);save('evidence/selected_node_topology.json',nodeevidence)
 if geoms:gp.GeoDataFrame(geoms,geometry='geometry',crs=3826).to_file(OUT/'pilot_candidate_paths.gpkg',layer='directed_surface_candidates',driver='GPKG')
 save('paths_complete.json',dict(completed=now(),route_records=len(pathrows),actual_path_records=len(geoms),edge_records=len(edgeout),topology_only=True))
 print('Path candidates',len(pathrows),'actual',len(geoms),flush=True)
if __name__=='__main__':main()
