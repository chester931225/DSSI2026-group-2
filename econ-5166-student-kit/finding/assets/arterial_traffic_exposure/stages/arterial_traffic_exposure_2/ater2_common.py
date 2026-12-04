"""ATER-2 offline helpers. Writes only this isolated delivery directory."""
from pathlib import Path
import csv,json,hashlib,re,unicodedata,collections,os
from datetime import datetime
from zoneinfo import ZoneInfo
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
A1=OUT.parent/'ater1_major_road_survey_coverage'
ACQ=OUT.parent/'traffic_volume_survey_feasibility'
SEM=OUT.parent/'traffic_volume_pilot_1_semantics_review'
P1=OUT.parent/'traffic_volume_pilot_1'
BASE=['motorway','motorway_link','trunk','trunk_link','primary','primary_link']
EXP=BASE+['secondary','secondary_link']
PRIORITY=['羅斯福路','承德路','忠孝東路','中山北路','重慶北路','市民大道']
def now():return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def save(name,obj):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def rows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def table(name,rr,fields=None):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
 fields=fields or list(dict.fromkeys(k for r in rr for k in r))
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for r in rr:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict,tuple)) else v for k,v in r.items()})
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',str(s or '')).replace('臺','台'))
def family(s):return re.sub(r'[一二三四五六七八九十百0-9]+段','',norm(s))
def j(s):return json.loads(s) if s else []
def surface(t):
 return str(t.get('layer','0'))=='0' and t.get('bridge','no') in ['no','false','0'] and t.get('tunnel','no') in ['no','false','0']
def allowed(t):return not any(t.get(k) in ['no','private'] for k in ['access','vehicle','motor_vehicle']) and t.get('area')!='yes'
def directions(t):
 o=t.get('oneway','').lower()
 if o in ['yes','1','true']:return [1]
 if o in ['-1','reverse']:return [-1]
 if o in ['no','0','false']:return [1,-1]
 if not o and t.get('highway') not in ['motorway','motorway_link'] and t.get('junction') not in ['roundabout','circular']:return [1,-1]
 return [] # implied motorway/roundabout or unfamiliar values left unresolved
def lines(g):
 import shapely as sh
 if g is None or g.is_empty:return []
 if g.geom_type in ['LineString','LinearRing']:return [g]
 return [x for gg in getattr(g,'geoms',[]) for x in lines(gg)]
def union(gs):
 import shapely as sh
 pp=[p for g in gs for p in lines(g)]
 return sh.union_all(pp) if pp else sh.LineString()
def geodata():
 import geopandas as gp,shapely as sh
 bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str)
 vg=list(bd.geometry);tree=sh.STRtree(vg);shared=[[] for _ in vg]
 for i,k in tree.query(vg,predicate='intersects').T:
  if i>=k:continue
  x=union([vg[i].boundary.intersection(vg[k].boundary)])
  if x.length:shared[i].append(x);shared[k].append(x)
 return bd,vg,tree,[union(g) for g in shared]
def graphs():
 """Original directed Node edges, constant grade state; no snapped links."""
 import networkx as nx
 from pyproj import Transformer
 import shapely as sh
 tr=Transformer.from_crs(4326,3826,always_xy=True);ww={};gg=collections.defaultdict(nx.DiGraph);xy={};ee=[]
 with (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8') as f:
  for line in f:
   w=json.loads(line);t=w['tags'];fam=family(t.get('name',''))
   if not fam:continue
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
