"""Original PBF bounded Roosevelt re-extract; run only existing isolated osmium env."""
from pathlib import Path
import sys,json,os,hashlib,collections,datetime
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def main():
 import osmium
 assert 'unit62b/topology-env' in Path(sys.prefix).as_posix()
 assert not (OUT/'evidence/pbf/local_extraction_complete.json').exists()
 protocol=json.loads((OUT/'central_corridor_expansion_protocol.json').read_text('utf-8-sig'));bound=json.loads((OUT/'central_local_extract_bounds.json').read_text('utf-8-sig'));box=bound['lonlat_bbox'];pbf=ROOT/'data/raw/osm/2025-01-01/taiwan-250101.osm.pbf';assert sha(pbf)==json.loads((OUT/'source_input_pins.json').read_text('utf-8-sig'))['inputs'][str(pbf.relative_to(ROOT))]['sha256']
 out=OUT/'evidence/pbf';out.mkdir(parents=True,exist_ok=True);count=collections.Counter();nodes=[];relations=[];wayids=set()
 class Extract(osmium.SimpleHandler):
  def node(self,n):
   count['national_nodes_seen']+=1
   if n.location.valid() and box[0]<=n.location.lon<=box[2] and box[1]<=n.location.lat<=box[3]:nodes.append(dict(node_id=n.id,lon=n.location.lon,lat=n.location.lat,tags={t.k:t.v for t in n.tags},version=n.version))
  def way(self,w):
   count['national_ways_seen']+=1;tags={t.k:t.v for t in w.tags}
   if 'highway' not in tags:return
   xy=[[n.location.lon,n.location.lat] if n.location.valid() else None for n in w.nodes];valid=[p for p in xy if p]
   if not valid:return
   if max(p[0] for p in valid)<box[0] or min(p[0] for p in valid)>box[2] or max(p[1] for p in valid)<box[1] or min(p[1] for p in valid)>box[3]:return
   wayids.add(w.id);count['local_highway_ways']+=1
   output.write(json.dumps(dict(way_id=w.id,node_ids=[n.ref for n in w.nodes],coordinates_lonlat=xy,tags=tags,version=w.version,timestamp=str(w.timestamp)),ensure_ascii=False)+'\n')
  def relation(self,r):
   tags={t.k:t.v for t in r.tags}
   if tags.get('type')=='restriction' and any(m.type=='w' and m.ref in wayids for m in r.members):relations.append(dict(relation_id=r.id,tags=tags,members=[dict(type=m.type,ref=m.ref,role=m.role) for m in r.members],version=r.version))
 os.chdir(ROOT)
 with (out/'local_original_ways.jsonl').open('w',encoding='utf-8') as output:Extract().apply_file(pbf.relative_to(ROOT).as_posix(),locations=True,idx='flex_mem')
 for file,obj in [('local_original_nodes.json',nodes),('local_restriction_relations.json',relations)]: (out/file).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
 summary=dict(completed=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_PBF_sha256=sha(pbf),bounds=bound,counts=dict(count),local_tagged_nodes=len(nodes),restriction_relations=len(relations),source_unchanged=True,network_calls=0,original_cache_writes=0,output_files={p.name:sha(p) for p in sorted(out.glob('*')) if p.is_file()})
 (out/'local_extraction_complete.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
