"""ATER-1 offline scope, identity and output control; no old producers imported."""
from pathlib import Path
import csv,json,hashlib,re,unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
ACQ=ROOT/'data/temp/traffic_volume_survey_feasibility'
PILOT=ROOT/'data/temp/traffic_volume_pilot_1'
BASE=['motorway','motorway_link','trunk','trunk_link','primary','primary_link']
SENS=BASE+['secondary','secondary_link']
PERIODS=['2024','2025','2024_2025_union']
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def save(name,obj):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def csvread(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,rows,fields=None):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
 fields=fields or list(dict.fromkeys(k for r in rows for k in r))
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for r in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict,tuple)) else v for k,v in r.items()})
def clean(v):return re.sub(r'\s+','',unicodedata.normalize('NFKC',str(v or '')).replace('臺','台'))
def family(v):return re.sub(r'[一二三四五六七八九十百0-9]+段','',clean(v))
def tokens(v):return list(dict.fromkeys(clean(s) for s in re.split('[~～]',str(v)) if clean(s)))
def siteid(r):
 code=re.sub(r'-(113|114)$','',r['physical_station_code'])
 return r['category']+'|'+code+'|'+clean(r['station_name_raw'])
def pinpaths():
 names=['data/raw/G97_A_CAVLGE_P.'+ext for ext in ['shp','shx','dbf','prj','cpg']]
 names+=['data/raw/taiwan-250101-free.shp.zip','data/temp/unit62a/regional_roads.gpkg','data/temp/unit62b/regional_ways.jsonl','data/temp/unit62b/regional_graph_node_diagnostics.csv','data/processed/taipei_dataset_b3.csv','data/code/unit26_transportation_support.py','finding/assets/taipei_road_network_traffic_exposure_feasibility/regional_road_read.json','data/temp/traffic_volume_survey_feasibility/survey_station_inventory.csv','data/temp/traffic_volume_survey_feasibility/osm_name_match_candidates.csv','data/temp/traffic_volume_survey_feasibility/unconfirmed_geometric_crossings.csv','data/temp/traffic_volume_survey_feasibility/audit_output_manifest.json','data/temp/traffic_volume_pilot_1/pilot_geographic_station_year_registry.csv','data/temp/traffic_volume_pilot_1/pilot_output_manifest.json','data/temp/traffic_volume_pilot_1_semantics_review/output_manifest.json','PROJECT.md','finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_checkpoint.json']
 return names
def initialize():
 assert not (OUT/'ater1_protocol.json').exists(),'Protocol already exists'
 paths=pinpaths()
 save('ater1_protocol.json',{'task':'ATER-1','created':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),'base_major_classes':BASE,'sensitivity_classes':SENS,'periods':PERIODS,'network_snapshot':'2025-01-01T21:21:00Z fixed for all three survey periods; no inferred historical networks','CRS':'EPSG:3826','length_policy':'Inherited planar line union, fixed original village boundary. City union denominator; village effective excludes exact shared boundary line segments. No centroid, road snapping or boundary repair.','road_names':'Exact normalized name and separate section-relaxed family. Preserve directions, bridge/highway words, unknown/unnamed. No fuzzy/substring aliases. Name-associated full corridor length is candidate association, NEVER monitored length.','stations':'525 original catalogue records retained; site proxy=category+physical code (remove A001-113/114 year suffix only)+complete normalized original station name. EI089 split records collapse as a site proxy only; no counts merged. Union uses same key across years, never just code.','categories':'All4 categories for all-survey name association; vehicle-only excludes pedestrian. Intersection classification excludes roundabouts/road_sections/pedestrians; they remain separate counts.','candidate_geometry':'Retain existing unconfirmed planar crossings; separately use original shared Node candidates with >=3 physical branches, all uncertainties retained. No official coordinates created.','adjacent_potential':'Only incident one-edge original Node-Way segments around unconfirmed intersection Node candidates, same selected classes and matched road families. No traffic quantity interpolation or estimation. Report PBF geometry and its exact common SHP subset separately.','known_location':'Carry existing accepted TV-P1 G1 operational node sets only; no new location certification. Official position and qualified flow length/coverage stay NA.','zero_NA':'A completely enumerated observed candidate count may be0. Unknown true station count, monitored length, flow qualification, nonexistent denominators remain NA.','formal_progress_percent':87,'P21_STOP':True,'forbidden':['network/download','accident Outcome reads','traffic prediction or empirical models','AADT/VKT','original input or formal-result edits','Git mutation','progress update'],'inputs':{rel:{'sha256':sha(ROOT/rel),'bytes':(ROOT/rel).stat().st_size} for rel in paths}})
if __name__=='__main__':initialize()
