"""Three distinct Roosevelt local-PBF diagnostics; no topology invention."""
from ater2b_common import *
import networkx as nx,shapely as sh
from pyproj import Transformer
def main():
 tr=Transformer.from_crs(4326,3826,always_xy=True);ww=[json.loads(x) for x in (OUT/'evidence/pbf/local_original_ways.jsonl').read_text('utf-8').splitlines()];print('sample keys',ww[0].keys())
 rel=read(OUT/'evidence/pbf/local_restriction_relations.json');nodes=rows(A1/'original_node_candidate_inventory.csv');ends={code:sorted({int(r['node_id']) for r in nodes if r['site_proxy'].split('|')[1]==code}) for code in ['EI051','EI089']};rr=[];ee=[]
 for mode in ['ORIGINAL_STRICT_NAME_CLASS','EVIDENCE_SHORT_UNNAMED_CONNECTORS','MANUAL_PENDING_OTHER_NAMED_EDGES']:
  G=nx.DiGraph();xy={};included={}
  for w in ww:
   t=w['tags'];co=[tr.transform(*p) for p in w['coordinates_lonlat']];ids=w['node_ids'];length=sh.LineString(co).length
   strict=family(t.get('name',''))=='羅斯福路' and t.get('highway') in EXP
   connector=not t.get('name') and t.get('highway') in ['primary_link','secondary_link','unclassified','service'] and length<=80
   manual=not t.get('name') and length<=150 or family(t.get('name','')) in ['和平東路','和平西路','辛亥路'] and length<=150
   if not surface(t) or not allowed(t) or not (strict or mode!='ORIGINAL_STRICT_NAME_CLASS' and connector or mode=='MANUAL_PENDING_OTHER_NAMED_EDGES' and manual):continue
   included[w['way_id']]=w
   for nid,p in zip(ids,co):xy[nid]=p
   for ix,(a,b) in enumerate(zip(ids,ids[1:])):
    for d in directions(t):
     u,v=(a,b) if d==1 else (b,a);attrs=dict(way_id=w['way_id'],edge_index=ix,length=mathdist(co[ix],co[ix+1]),tags=t,scope='strict' if strict else 'unnamed_short_connector' if connector else 'manual_other_name')
     if not G.has_edge(u,v) or attrs['length']<G[u][v]['length']:G.add_edge(u,v,**attrs)
  for a,b in [('EI051','EI089'),('EI089','EI051')]:
   found=0
   for na,nb in itertools.product(ends[a],ends[b]):
    if na not in G or nb not in G:continue
    try:seq=nx.shortest_path(G,na,nb,weight='length')
    except nx.NetworkXNoPath:continue
    if any(n in set(ends[a]+ends[b]) for n in seq[1:-1]):continue
    aa=[G[u][v] for u,v in zip(seq,seq[1:])];ways={x['way_id'] for x in aa};related=[]
    for relation in rel:
     if str(relation).find('restriction')>=0 and any(str(wid) in str(relation) for wid in ways):related.append(relation)
    sid=f'{mode}|{a}>{b}|{na}>{nb}';found+=1
    rr.append(dict(diagnostic_id=sid,mode=mode,from_site=a,to_site=b,from_node=na,to_node=nb,path_exists=True,length_m=sum(x['length'] for x in aa),original_nodes=seq,original_ways=sorted(ways),relaxation_edges=[dict(way_id=x['way_id'],edge_index=x['edge_index'],tags=x['tags']) for x in aa if x['scope']!='strict'],touching_restriction_relations=related,restriction_qualification='UNRESOLVED_REQUIRES_VIA_MEMBER_INTERPRETATION' if related else 'NO_TOUCHING_RELATION_IN_LOCAL_EXTRACT',path_qualification='MANUAL_PENDING' if mode=='MANUAL_PENDING_OTHER_NAMED_EDGES' else 'ORIGINAL_TOPOLOGY_CANDIDATE_ONLY',full_directional_flow=None))
    ee.extend(dict(diagnostic_id=sid,step=i,from_node=u,to_node=v,**at) for i,(u,v,at) in enumerate(zip(seq,seq[1:],aa)))
   if not found:rr.append(dict(diagnostic_id=f'{mode}|{a}>{b}|NO_PATH',mode=mode,from_site=a,to_site=b,path_exists=False,NA_reason='No compliant original directed connection; access=no/private excluded; grade never changed',full_directional_flow=None))
 table('roosevelt_topology_gap_diagnostics.csv',rr);table('roosevelt_recovery_original_edges.csv',ee);save('evidence/roosevelt_topology_summary.json',dict(completed=now(),local_original_ways=len(ww),original_endpoints=ends,modes=collections.Counter(r['mode'] for r in rr),note='Shortest-path diagnostics are candidates; no new connection, snap or full traffic-flow recovery. Short-edge thresholds only search policy, not evidence of actual counted lanes.'))
 print([(r['mode'],r['from_site'],r['to_site'],r.get('path_exists'),r.get('length_m')) for r in rr])
def mathdist(a,b):return ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
if __name__=='__main__':main()
