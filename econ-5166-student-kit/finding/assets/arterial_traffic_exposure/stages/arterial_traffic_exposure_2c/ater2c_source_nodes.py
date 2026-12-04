"""Source-direction road names supplement only original Node candidates, never snap."""
from ater2c_common import *
import math
from pyproj import Transformer
def main(batch,final_provenance=False):
 suffix=(f'evidence/final_source_node_sets_batch_{batch}.json' if final_provenance else f'source_node_sets_batch_{batch}.json');assert not (OUT/suffix).exists()
 cs=[c for c in read(OUT/'selected_corridors.json') if c['batch']==batch]
 if batch=='R':
  pp=[r for r in rows(OUT/'corridor_expansion_selection.csv') if r['first_batch']=='R'];cs=[dict(corridor='羅斯福路',site_proxies=list(dict.fromkeys(r['site_proxy'] for r in pp)))]
 meta=read(OUT/'evidence/source_metadata.json');orig=rows(A1/'original_node_candidate_inventory.csv');tr=Transformer.from_crs(4326,3826,always_xy=True);ww={};nw=collections.defaultdict(set);xy={}
 wanted={c['corridor'] for c in cs}|{a['road_family'] for m in meta for a in m.get('approaches',[])}
 assert (OUT/'evidence/pbf/local_extraction_complete.json').exists()
 with (OUT/'evidence/pbf/local_original_ways.jsonl').open(encoding='utf-8') as f:
  for line in f:
   w=json.loads(line);fam=family(w['tags'].get('name'))
   if fam not in wanted:continue
   w['family']=fam;ww[w['way_id']]=w
   for n,p in zip(w['node_ids'],w['coordinates_lonlat']):nw[n].add(w['way_id']);xy[n]=tr.transform(*p)
 possible={n for n,ids in nw.items() if len({ww[i]['family'] for i in ids})>=2};diag={}
 with (ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   if int(r['node_id']) in possible:diag[int(r['node_id'])]=r
 out=[]
 for c in cs:
  road=c['corridor']
  for s in c['site_proxies']:
   old=[r for r in orig if r['site_proxy']==s];oldids={int(r['node_id']) for r in old};mm=[m for m in meta if m['site_proxy']==s];fams={a['road_family'] for m in mm for a in m.get('approaches',[])};fams.discard(road)
   added=[]
   for n,d in diag.items():
    if n in oldids or int(d['physical_branch_count'])<3:continue
    tags={ww[i]['family'] for i in nw[n]}
    if road not in tags or not (tags&fams):continue
    # Envelope is a candidate-search bound around ORIGINAL Nodes, not a chosen
    # coordinate or location confirmation. All qualifying IDs retained for review.
    if old and not any(abs(xy[n][0]-float(o['x']))<=120 and abs(xy[n][1]-float(o['y']))<=120 for o in old):continue
    added.append(dict(node_id=n,x=xy[n][0],y=xy[n][1],source_direction_cross_families=sorted(tags&fams),original_way_ids=sorted(nw[n]),diagnostic=d))
   out.append(dict(batch=batch,corridor=road,site_proxy=s,original_candidate_node_ids=sorted(oldids),supplement_candidate_nodes=added,all_candidate_node_ids=sorted(oldids|{r['node_id'] for r in added}),source_files=[m['source'] for m in mm],source_sha256=[m['source_sha256'] for m in mm],source_approach_names=[m.get('approaches',[]) for m in mm],rule='Original shared road Nodes degree>=3 matching exact same-family arterial and source-explicit other-direction road. Within original Node envelope +/-120m only as search bound. Retain all; no nearest/first/centroid or new edge. Requires visual operational-complex review; not official coordinates.',source_location_confirmed=None))
 save(suffix,out);print('Source direction Node supplements',batch,[(r['site_proxy'].split('|')[1],len(r['supplement_candidate_nodes'])) for r in out],flush=True)
if __name__=='__main__':main(__import__('sys').argv[1],'--final-provenance' in __import__('sys').argv)
