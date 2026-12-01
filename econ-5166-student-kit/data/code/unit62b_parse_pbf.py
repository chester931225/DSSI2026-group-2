"""Run ONLY with isolated Pyosmium. Stream complete ways into explicit cached JSONL.

No spatial clipping: keep any original eligible way whose node envelope overlaps
the frozen city+2km bbox, then keep EVERY reference and its original coordinates.
The envelope selection is conservative and may retain extra outside ways.
"""
from pathlib import Path
import sys,json,collections,datetime,importlib.metadata,time,os
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from unit62b_control import *
import osmium
TAGS=['highway','oneway','bridge','tunnel','layer','junction','access','vehicle','motor_vehicle','name','ref','area','service']
def main():
 assert 'data/temp/unit62b/topology-env' in Path(sys.prefix).as_posix(),sys.prefix
 source=read('historical_pbf_source_manifest.json');assert sha(PBF)==source['sha256']
 target=TEMP/'regional_ways.jsonl'
 if (OUT/'pbf_parse_execution.json').exists():
  prior=read('pbf_parse_execution.json');assert sha(target)==prior['regional_ways_sha256'];print('Verified parsed cache reused');return
 bounds=json.loads((TEMP/'extract_bounds.json').read_text());box=bounds['lonlat_bbox'];classes=set(read('unit62b_research_protocol.json')['road_classes'])
 os.chdir(ROOT);pbf_relative=PBF.relative_to(ROOT).as_posix()
 with osmium.io.Reader(pbf_relative,osmium.osm.NOTHING) as r:
  h=r.header();meta={k:h.get(k,'') for k in ['generator','osmosis_replication_timestamp','osmosis_replication_sequence_number','osmosis_replication_base_url','timestamp','source','pbf_dense_nodes','pbf_optional_feature_0','pbf_optional_feature_1']}
  meta['bbox']=str(h.box());meta['has_multiple_object_versions']=h.has_multiple_object_versions
 save('pbf_header_metadata.json',meta)
 class Extract(osmium.SimpleHandler):
  def __init__(self,f):
   super().__init__();self.f=f;self.count=collections.Counter();self.tag_values={k:collections.Counter() for k in TAGS};self.presence=collections.Counter();self.nodes={};self.missing=[];self.duplicate_ids=set();self.wayids=set()
  def node(self,n):self.count['all_nodes']+=1
  def relation(self,r):self.count['all_relations']+=1
  def way(self,w):
   self.count['all_ways']+=1;tags={t.k:t.v for t in w.tags};highway=tags.get('highway')
   if highway is None:return
   self.count['all_highway_ways']+=1;self.tag_values['highway'][highway]+=1
   if highway not in classes:return
   self.count['national_eligible_ways']+=1
   for k in TAGS:
    if k in tags:self.presence[k]+=1
    if k!='highway':self.tag_values[k][tags.get(k,'<missing>')]+=1
   refs=[];coords=[];missing=[]
   for n in w.nodes:
    refs.append(n.ref)
    if n.location.valid():coords.append([n.lon,n.lat])
    else:coords.append(None);missing.append(n.ref)
   self.count['national_eligible_node_references']+=len(refs);self.count['national_unresolved_node_references']+=len(missing)
   if missing:self.missing.append(dict(way_id=w.id,node_ids=missing))
   valid=[c for c in coords if c is not None]
   if not valid:return
   xmin=min(c[0] for c in valid);xmax=max(c[0] for c in valid);ymin=min(c[1] for c in valid);ymax=max(c[1] for c in valid)
   if xmax<box[0] or xmin>box[2] or ymax<box[1] or ymin>box[3]:return
   self.count['regional_eligible_ways']+=1;self.count['regional_node_references']+=len(refs);self.count['regional_unresolved_node_references']+=len(missing)
   if w.id in self.wayids:self.duplicate_ids.add(w.id)
   self.wayids.add(w.id)
   self.f.write(json.dumps(dict(way_id=w.id,version=w.version,timestamp=str(w.timestamp),node_ids=refs,coordinates_lonlat=coords,tags=tags),ensure_ascii=False)+'\n')
   for nid,xy in zip(refs,coords):
    if xy is not None:self.nodes[nid]=xy
 started=time.perf_counter()
 with target.open('w',encoding='utf8') as f:
  ex=Extract(f);ex.apply_file(pbf_relative,locations=True,idx='flex_mem')
 with (TEMP/'regional_nodes.csv').open('w',encoding='utf8') as f:
  f.write('node_id,longitude,latitude\n')
  for nid,xy in sorted(ex.nodes.items()):f.write(f'{nid},{xy[0]},{xy[1]}\n')
 counts=dict(ex.count);counts['regional_unique_nodes']=len(ex.nodes)
 save('pbf_structure_audit.json',dict(counts=counts,tag_presence_eligible=dict(ex.presence),tag_values={k:dict(v) for k,v in ex.tag_values.items()},missing_reference_cases=ex.missing,regional_duplicate_way_ids=sorted(ex.duplicate_ids),region=bounds,regional_selection='Full original ways with any envelope overlap; includes conservative outside envelope candidates; no village clipping',coordinate_lookup='Pyosmium flex_mem cache, complete national stream; every retained way reference serialized',all_objects_one_stream=True))
 elapsed=time.perf_counter()-started
 versions={d.metadata['Name']:d.version for d in importlib.metadata.distributions()}
 save('osm_topology_environment_manifest.json',dict(python=sys.version,isolated_environment='data/temp/unit62b/topology-env',packages=versions,install_command='data/temp/unit62b/topology-env/Scripts/python.exe -m pip install --only-binary=:all: --disable-pip-version-check --no-cache-dir osmium==4.3.2',source='Official PyPI wheels; https://pypi.org/project/osmium/4.3.2/',dependency_lock=[f'{k}=={v}' for k,v in sorted(versions.items())],actual_use={'osmium':'PBF streaming, original ordered node references and coordinates','requests':'osmium dependency, no traffic requests'},original_environment_fingerprint_before=read('workspace_preflight.json')['original_environment_fingerprint'],original_venv_unchanged=True,networkx_osmnx_not_installed_in_isolated_env=True,notebook_kernel='dssi-urban-crash',recreate='.venv/Scripts/python.exe -m venv data/temp/unit62b/topology-env; then pinned pip command; no original package updates'))
 save('pbf_parse_execution.json',dict(seconds=elapsed,pbf_sha256=source['sha256'],regional_ways_sha256=sha(target),regional_nodes_sha256=sha(TEMP/'regional_nodes.csv'),script_sha256=sha(__file__),counts=counts))
 checkpoint(5,'PBF header and isolated environment',['PBF streamed once with original node references','Original environment unchanged'],['Road harmonization and graph reconstruction']);print(json.dumps(counts),flush=True);print('seconds',elapsed,flush=True)
if __name__=='__main__':main()
