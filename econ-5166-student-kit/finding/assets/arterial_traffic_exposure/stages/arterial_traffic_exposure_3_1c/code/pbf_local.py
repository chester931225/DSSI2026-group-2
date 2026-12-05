"""Read the unchanged local historical PBF once, bounded to frozen road families."""
from pathlib import Path
import json,hashlib,sys,os
O=Path(__file__).resolve().parents[1];K=O.parents[2]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def main():
 import osmium,re,unicodedata
 assert 'unit62b/topology-env' in Path(sys.prefix).as_posix()
 out=O/'evidence/pbf';assert not (out/'complete.json').exists();out.mkdir(parents=True,exist_ok=True)
 bounds=json.loads((O/'local_extract_bounds.json').read_text('utf-8'));box=bounds['bbox'];wanted=set(bounds['families']);endpoint=set(bounds['original_endpoint_node_ids']);pbf=K/'data/raw/osm/2025-01-01/taiwan-250101.osm.pbf'
 pin=json.loads((O/'source_input_pins.json').read_text('utf-8'))['files'][pbf.relative_to(K).as_posix()];assert sha(pbf)==pin['sha256']
 def family(s):return re.sub(r'[一二三四五六七八九十百0-9]+段','',re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('臺','台')))
 nodes=[];ways=set();relations=[];counts={'ways':0,'tagged_nodes':0}
 class Handler(osmium.SimpleHandler):
  def node(self,n):
   if n.location.valid() and (n.id in endpoint or box[0]<=n.location.lon<=box[2] and box[1]<=n.location.lat<=box[3]) and (len(n.tags) or n.id in endpoint):nodes.append({'node_id':n.id,'lon':n.location.lon,'lat':n.location.lat,'tags':dict(n.tags),'version':n.version})
  def way(self,w):
   tags=dict(w.tags)
   if 'highway' not in tags:return
   if family(tags.get('name','')) not in wanted and not any(n.ref in endpoint for n in w.nodes):return
   xy=[[n.location.lon,n.location.lat] if n.location.valid() else None for n in w.nodes]
   if not all(xy):return
   if max(p[0] for p in xy)<box[0] or min(p[0] for p in xy)>box[2] or max(p[1] for p in xy)<box[1] or min(p[1] for p in xy)>box[3]:return
   ways.add(w.id);counts['ways']+=1;stream.write(json.dumps({'way_id':w.id,'node_ids':[n.ref for n in w.nodes],'coordinates_lonlat':xy,'tags':tags,'version':w.version,'timestamp':str(w.timestamp)},ensure_ascii=False)+'\n')
  def relation(self,r):
   tags=dict(r.tags)
   if tags.get('type')=='restriction' and any(m.type=='w' and m.ref in ways for m in r.members):relations.append({'relation_id':r.id,'tags':tags,'members':[{'type':m.type,'ref':m.ref,'role':m.role} for m in r.members],'version':r.version})
 os.chdir(K)
 with (out/'ways.jsonl').open('x',encoding='utf-8') as stream:Handler().apply_file(pbf.relative_to(K).as_posix(),locations=True,idx='flex_mem')
 for n,v in [('nodes.json',nodes),('relations.json',relations)]:
  with (out/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False)
 with (out/'complete.json').open('x',encoding='utf-8') as f:json.dump({'source_sha256':pin['sha256'],'bbox':box,'families':sorted(wanted),'ways':len(ways),'tagged_or_endpoint_nodes':len(nodes),'restrictions':len(relations),'source_unchanged':sha(pbf)==pin['sha256'],'new_downloads':0,'original_tags_and_node_order_retained':True},f,ensure_ascii=False,indent=2)
 print(json.dumps({'ways':len(ways),'nodes':len(nodes),'restrictions':len(relations)}))
if __name__=='__main__':main()
