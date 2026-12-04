from ater2c_common import *
def geodata():
 import geopandas as gp,shapely as sh
 bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str)
 vg=list(bd.geometry);tree=sh.STRtree(vg);shared=[[] for _ in vg]
 for i,k in tree.query(vg,predicate='intersects').T:
  if i>=k:continue
  x=union([vg[i].boundary.intersection(vg[k].boundary)])
  if x.length:shared[i].append(x);shared[k].append(x)
 return bd,vg,tree,[union(g) for g in shared]
def graphs(wanted_families=None):
 """Original directed Node edges, constant grade state; no snapped links."""
 import networkx as nx
 from pyproj import Transformer
 import shapely as sh
 tr=Transformer.from_crs(4326,3826,always_xy=True);ww={};gg=collections.defaultdict(nx.DiGraph);xy={};ee=[]
 assert (OUT/'evidence/pbf/local_extraction_complete.json').exists(),'Original PBF local extraction must complete before detailed routing'
 with (OUT/'evidence/pbf/local_original_ways.jsonl').open(encoding='utf-8') as f:
  for line in f:
   w=json.loads(line);t=w['tags'];fam=family(t.get('name',''))
   if not fam or (wanted_families is not None and fam not in wanted_families):continue
   ww[w['way_id']]=w
   coords=[tr.transform(*p) for p in w['coordinates_lonlat']]
   for n,p in zip(w['node_ids'],coords):xy[n]=p
   sig=(str(t.get('layer','0')),t.get('bridge','no'),t.get('tunnel','no'))
   for ix,(a,b) in enumerate(zip(w['node_ids'],w['node_ids'][1:])):
    geom=sh.LineString([coords[ix],coords[ix+1]])
    rec=dict(way_id=w['way_id'],index=ix,a=a,b=b,family=fam,name=t.get('name'),fclass=t['highway'],grade=sig,oneway=t.get('oneway',''),access_allowed=allowed(t),directions=directions(t),length_m=geom.length,geometry=geom)
    ee.append(rec)
    if not allowed(t):continue
    versions=[]
    if t['highway'] in BASE:versions.append('Base6')
    if t['highway'] in EXP:versions.append('Expanded8')
    if t['highway'] in ['primary','secondary'] and surface(t):versions.append('Urban_surface_candidate')
    for ver in versions:
     for d in directions(t):
      u,v=(a,b) if d==1 else (b,a)
      # Grade in node state prohibits grade switching even at a shared original ID.
      u=(u,*sig);v=(v,*sig);G=gg[(ver,fam)]
      attrs=dict(length=geom.length,way_id=w['way_id'],edge_index=ix,forward=d==1,fclass=t['highway'],name=t.get('name'),grade=sig)
      if not G.has_edge(u,v) or geom.length<G[u][v]['length']:G.add_edge(u,v,**attrs)
 return ww,gg,xy,ee
