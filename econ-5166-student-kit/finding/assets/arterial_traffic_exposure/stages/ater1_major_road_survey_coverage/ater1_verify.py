"""Independent ATER-1 source identity, name, geometry and saved-file audit.

Does not import producers. Reads no traffic numeric worksheets or accidents.
Writes only this isolated review's validation and output manifest.
"""
from pathlib import Path
import json,csv,hashlib,re,unicodedata,collections,ast
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np,pandas as pd,geopandas as gpd,shapely as sh
from pyproj import Transformer
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(p.read_text('utf-8-sig'))
def rows(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def normalize(v):return re.sub(r'\s+','',unicodedata.normalize('NFKC',str(v or '')).replace('臺','台'))
def stem(v):return re.sub(r'[一二三四五六七八九十百0-9]+段','',normalize(v))
def proxy(r):return r['category']+'|'+re.sub(r'-(113|114)$','',r['physical_station_code'])+'|'+normalize(r['station_name_raw'])
def lineparts(g):
 if g.is_empty:return []
 if g.geom_type in ['LineString','LinearRing']:return [g]
 return [p for c in getattr(g,'geoms',[]) for p in lineparts(c)]
def unite(gs):
 parts=[p for g in gs for p in lineparts(g)]
 return sh.union_all(parts) if parts else sh.LineString()
def near(a,b,tol=.1):assert abs(float(a)-float(b))<=tol,(a,b)
def main():
 p=read(HERE/'ater1_protocol.json');base={'motorway','motorway_link','trunk','trunk_link','primary','primary_link'};sens=base|{'secondary','secondary_link'}
 assert set(p['base_major_classes'])==base and set(p['sensitivity_classes'])==sens
 for rel,m in p['inputs'].items():assert sha(ROOT/rel)==m['sha256'] and (ROOT/rel).stat().st_size==m['bytes'],rel
 source=rows(ROOT/'data/temp/traffic_volume_survey_feasibility/survey_station_inventory.csv');assert len(source)==525
 catalog=collections.defaultdict(dict);meta=collections.defaultdict(dict);years=collections.defaultdict(set);cats={}
 for r in source:
  k=proxy(r);yy=r['calendar_year'];years[k].add(yy);cats[k]=r['category']
  catalog[yy][k]={stem(t) for t in re.split('[~～]',r['station_name_raw']) if normalize(t)}
  labels={stem(x.split('=',1)[1]) for x in json.loads(r['basic_direction_labels']) if '=' in x}
  meta[yy][k]=meta[yy].get(k,set())|catalog[yy][k]|(labels-{'','-','0','__MISSING__'})
 assert len(years)==346
 cross=rows(HERE/'catalogue_record_site_crosswalk.csv');assert len(cross)==525
 byrecord={r['station_key']:r for r in source}
 assert len(byrecord)==525
 for r in cross:assert r['site_proxy']==proxy(byrecord[r['station_key']])
 village=pd.read_csv(HERE/'village_coverage_inventory.csv',dtype={'village_id':str});summary=pd.read_csv(HERE/'city_summary.csv',dtype={'period':str});roadinv=rows(HERE/'road_inventory.csv');cl=rows(HERE/'road_class_summary.csv')
 assert len(village)==2736 and not village.duplicated(['version','period','village_id']).any()
 assert (village.groupby(['version','period']).size()==456).all()
 b3=pd.read_csv(ROOT/'data/processed/taipei_dataset_b3.csv',usecols=['village_id','osm_major_road_length_m'],dtype={'village_id':str}).set_index('village_id')
 assert (b3.osm_major_road_length_m>0).sum()==218
 for period in ['2024','2025','2024_2025_union']:
  z=village.loc[(village.version=='base6')&(village.period==period)].set_index('village_id').loc[b3.index]
  assert np.max(np.abs(z.major_effective_length_m-b3.osm_major_road_length_m))<=.1
  assert (z.original_base218==(b3.osm_major_road_length_m>0)).all()
 for col in ['confirmed_official_station_count','actual_monitored_length_m','qualified_flow_coverage_fraction']:assert village[col].isna().all(),col
 for count,idcol in [('original_node_candidate_site_count','original_node_candidate_site_ids'),('planar_crossing_candidate_site_count','planar_crossing_candidate_site_ids'),('existing_G1_compatible_complex_count','existing_G1_site_ids'),('direct_candidate_site_count','direct_candidate_site_ids'),('incident_original_edge_potential_site_count','incident_original_edge_potential_site_ids')]:
  assert all(int(n)==len(set(json.loads(ids))) for n,ids in zip(village[count],village[idcol]))
 for num,ratio in [('name_associated_major_length_m','name_association_potential_fraction'),('candidate_incident_common_SHP_length_m','candidate_incident_length_fraction')]:
  positive=village.major_effective_length_m>0
  assert village.loc[~positive,ratio].isna().all()
  assert ((village[num]>=-1e-8)&(village[num]<=village.major_effective_length_m+.1)).all()
  assert np.allclose(village.loc[positive,ratio],village.loc[positive,num]/village.loc[positive,'major_effective_length_m'],rtol=1e-10,atol=1e-10)
 # Independent city clipping/name associations from original frozen SHP cache.
 bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');city=sh.union_all(bd.geometry.array);assert bd.crs.to_epsg()==3826
 roads=gpd.read_file(ROOT/'data/temp/unit62a/regional_roads.gpkg');roads=roads.loc[roads.geometry.intersects(city)].copy();roads['fam']=roads['name'].fillna('').map(stem);roads['exact']=roads['name'].fillna('').map(normalize)
 roads.geometry=sh.intersection(roads.geometry.array,city)
 geometries={}
 for version,classes in [('base6',base),('plus_secondary8',sens)]:
  rr=roads.loc[roads.fclass.isin(classes)&(sh.length(roads.geometry.array)>0)];whole=unite(rr.geometry);geometries[version]=whole;families=set(rr.fam)-{''};full=set(rr.exact)-{''}
  for period in ['2024','2025','2024_2025_union']:
   yy=['2024','2025'] if period=='2024_2025_union' else [period];ss={k for k,ys in years.items() if set(yy)&ys}
   names={f for y in yy for fs in catalog[y].values() for f in fs};expanded={f for y in yy for fs in meta[y].values() for f in fs}
   sm=summary.loc[(summary.version==version)&(summary.period==period)].iloc[0]
   assert int(sm.road_family_count)==len(families) and int(sm.exact_road_name_count)==len(full)
   near(sm.total_city_union_length_m,whole.length)
   assert int(sm.family_names_in_all_survey)==len(names&families)
   assert int(sm.metadata_expanded_family_names_in_survey)==len(expanded&families)
   ng=unite(rr.loc[rr.fam.isin(names)].geometry);eg=unite(rr.loc[rr.fam.isin(expanded)].geometry)
   near(sm.family_name_associated_length_m,ng.length);near(sm.metadata_expanded_name_associated_length_m,eg.length)
   near(sm.family_name_associated_length_fraction,ng.length/whole.length,1e-10)
   near(sm.metadata_expanded_name_associated_length_fraction,eg.length/whole.length,1e-10)
   assert int(sm.all_category_site_proxies)==len(ss)
   for row in roadinv:
    if row['version']!=version or row['period']!=period:continue
    fam=row['road_family'];hits={k for k in ss if any(fam in meta[y].get(k,set()) for y in yy)}
    assert set(json.loads(row['metadata_expanded_site_proxies']))==hits
    for category in ['intersections','road_sections','roundabouts','pedestrians']:
     assert int(row['metadata_expanded_'+category+'_site_proxies'])==sum(cats[k]==category for k in hits)
    near(row['length_m'],unite(rr.loc[rr.fam==fam].geometry).length)
    assert row['actual_monitored_length_m']==row['qualified_flow_length_m']==''
   for row in cl:
    if row['version']!=version or row['period']!=period:continue
    g=rr.loc[rr.fclass==row['osm_class']];near(row['length_m'],unite(g.geometry).length)
    near(row['metadata_expanded_name_associated_length_m'],unite(g.loc[g.fam.isin(expanded)].geometry).length)
   vv=village.loc[(village.version==version)&(village.period==period)&village.original_base218]
   assert int(sm.original218_any_direct_or_incident_villages)==sum(vv.any_direct_or_incident_potential_count>0)
   assert int(sm.original218_direct_candidate_villages)==sum(vv.direct_candidate_site_count>0)
   intersection_sites={k for k in ss if cats[k]=='intersections'}
   near(sm.candidate_incident_common_SHP_length_m,unite(gpd.read_file(HERE/'candidate_adjacent_original_edges.gpkg').loc[lambda x:x.fclass.isin(classes)&x.site_proxy.isin(intersection_sites)].geometry).intersection(whole).length)
 print('City names, geometry,456-village policies and source station counts verified',flush=True)
 types=pd.read_csv(HERE/'intersection_name_type_summary.csv',dtype={'period':str})
 for (version,period),g in types.groupby(['version','period']):
  assert sum(g.site_proxy_count)==g.all_intersection_site_proxies.iloc[0]
  near(sum(g.fraction_all_intersections),1,1e-10)
  assert len(g.name_screen_type.unique())==len(g)
 node=rows(HERE/'original_node_candidate_inventory.csv');assert len(node)==927
 assert all(int(n['physical_branch_count'])>=3 and n['survey_position_confirmed']=='False' for n in node)
 # Edge identities are genuine adjacent original Node-Way pairs, no invented segment IDs.
 edges=gpd.read_file(HERE/'candidate_adjacent_original_edges.gpkg');assert len(edges)==2327
 ids=set(edges.way_id.astype(int));ways={}
 with (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8') as f:
  for line in f:
   w=json.loads(line)
   if int(w['way_id']) in ids:ways[int(w['way_id'])]=w
 tr=Transformer.from_crs(4326,3826,always_xy=True)
 for e in edges.itertuples():
  w=ways[e.way_id];matches=[i for i,n in enumerate(w['node_ids']) if n==e.node_id];assert e.fclass==w['tags']['highway'] and e.fclass in sens
  pair=next(((i,j) for i in matches for j in [i-1,i+1] if 0<=j<len(w['node_ids']) and w['node_ids'][j]==e.neighbor_node_id),None);assert pair is not None
  coords=[tr.transform(*w['coordinates_lonlat'][j]) for j in pair];expected=sh.LineString(coords).intersection(city)
  # GPKG promotes a LineString into a one-part MultiLineString when the layer
  # also contains multipart city clips. Verify identical point sets and length.
  assert expected.equals(e.geometry),('edge geometry',e.way_id,e.node_id,e.neighbor_node_id)
  near(expected.length,e.geometry.length,1e-6)
 top=pd.read_csv(HERE/'top20_major_road_names.csv');assert (top.groupby(['version','period']).size()==20).all()
 for (version,period),g in top.groupby(['version','period']):assert list(g['rank'])==list(range(1,21))
 for f in rows(HERE/'figure_registry.csv'):assert (HERE/f['path']).stat().st_size>10000
 assert len(rows(HERE/'figure_registry.csv'))==12
 nb=read(HERE/'ATER1_Review.ipynb');outs=[o for c in nb['cells'] for o in c.get('outputs',[])];assert not any(o.get('output_type')=='error' for o in outs)
 assert all(c.get('execution_count') is not None for c in nb['cells'] if c['cell_type']=='code')
 assert sum('image/png' in o.get('data',{}) for o in outs)==4
 assert read(HERE/'notebook_review_status.json')['status']=='PASS_CLEAN_KERNEL_SAVED_OUTPUT_REVIEW'
 for file in HERE.glob('*.py'):ast.parse(file.read_text('utf-8-sig'))
 report=(HERE/'ATER1_Major_Road_Survey_Coverage_Report.md').read_text('utf-8')
 for link in re.findall(r'\]\(([^)]+)\)',report):
  if link not in ['independent_verification.json','output_manifest.json']:assert (HERE/link).is_file(),link
 for rel,m in p['inputs'].items():assert sha(ROOT/rel)==m['sha256'],('postcheck source changed',rel)
 result={'status':'PASS_WITH_CANDIDATE_ONLY_COVERAGE_LIMITATIONS','verified_at':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),'input_files_unchanged':len(p['inputs']),'original_catalogue_records':525,'site_proxy_union':346,'B3_villages_verified':456,'B3_positive_major_villages':218,'versions':['base6','plus_secondary8'],'periods':['2024','2025','2024_2025_union'],'village_output_rows':2736,'original_node_candidate_records':927,'original_adjacent_edge_records_verified':2327,'maps_verified':12,'clean_review_Notebook':'PASS;4 saved PNG; no model/GIS rerun','all_actual_monitored_or_qualified_flow_lengths':'NA; not silently zero','name_associations':'Not continuously monitored road length','new_external_downloads':0,'accident_Outcome_reads':0,'traffic_estimates_or_models':0,'original_input_writes':0,'formal_progress_percent':87,'P21_STOP':True,'student_acceptance':'pending'}
 (HERE/'independent_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
 files=[{'path':f.relative_to(HERE).as_posix(),'bytes':f.stat().st_size,'sha256':sha(f)} for f in sorted(HERE.rglob('*')) if f.is_file() and 'runtime' not in f.relative_to(HERE).parts and '__pycache__' not in f.parts and f.name!='output_manifest.json']
 (HERE/'output_manifest.json').write_text(json.dumps({'scope':'ATER-1 isolated temporary descriptive inventory; original seals unchanged','excludes':['self','runtime','__pycache__'],'files':files},ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(result,ensure_ascii=False,indent=2));print('Manifest files',len(files))
if __name__=='__main__':main()
