"""Independent Pyosmium scan: no production graph helper or cached parser called."""
from pathlib import Path
import sys,json,collections,time,os
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit62b_control as c
import osmium
def main():
 expected=json.loads((c.TEMP/'independent_raw_targets.json').read_text());nodes=set(map(int,expected['node_neighbors']));sampleways={int(k):v for k,v in expected['sample_ways'].items()};unmatched=set(expected['unmatched_shp_way_ids']);wantedrefs=set(expected['sample_node_ids'])
 neighbors={n:set() for n in nodes};foundways={};foundnodes={};unmatchedways={};started=time.perf_counter()
 classes=set(c.read('unit62b_research_protocol.json')['road_classes'])
 class Verify(osmium.SimpleHandler):
  def node(self,n):
   if n.id in wantedrefs:foundnodes[n.id]=[n.lon,n.lat]
  def way(self,w):
   tags=dict(w.tags);refs=[n.ref for n in w.nodes]
   if w.id in sampleways:foundways[w.id]=dict(node_ids=refs,tags=tags)
   if w.id in unmatched:unmatchedways[w.id]=dict(tags=tags,node_ids=refs)
   if tags.get('highway') not in classes:return
   # Independent index-by-position rather than production pair accumulation.
   for position,nid in enumerate(refs):
    if nid not in nodes:continue
    if position>0 and refs[position-1]!=nid:neighbors[nid].add(refs[position-1])
    if position+1<len(refs) and refs[position+1]!=nid:neighbors[nid].add(refs[position+1])
 os.chdir(ROOT);Verify().apply_file(c.PBF.relative_to(ROOT).as_posix(),locations=False)
 errors=[]
 for nid,ns in expected['node_neighbors'].items():
  if sorted(neighbors[int(nid)])!=ns:errors.append(dict(node_id=nid,expected=ns,actual=sorted(neighbors[int(nid)])))
 for wid,row in sampleways.items():
  if wid not in foundways or foundways[wid]!=row:errors.append(dict(way_id=wid,error='original ordered reference/tag mismatch'))
 for nid,xy in expected['sample_node_coordinates_lonlat'].items():
  if int(nid) not in foundnodes or foundnodes[int(nid)]!=xy:errors.append(dict(node_id=nid,error='original node coordinate mismatch'))
 c.save('independent_raw_pbf_scan.json',dict(seconds=time.perf_counter()-started,pbf_sha256=c.sha(c.PBF),checked_graph_nodes=len(nodes),checked_ordered_ways=len(sampleways),checked_raw_node_coordinates=len(wantedrefs),neighbor_set_mismatches=errors,all_selected_node_incident_ways_scanned_nationally=True,production_helper_called=False,pass_=not errors))
 c.save('unmatched_shp_raw_pbf_diagnosis.json',dict(requested_way_ids=sorted(unmatched),found=unmatchedways,missing_ids=sorted(unmatched-set(unmatchedways))))
 assert not errors,errors[:5]
 print('Independent raw scan',len(nodes),'nodes',len(sampleways),'ways',len(wantedrefs),'coordinates; zero discrepancies',flush=True)
if __name__=='__main__':main()
