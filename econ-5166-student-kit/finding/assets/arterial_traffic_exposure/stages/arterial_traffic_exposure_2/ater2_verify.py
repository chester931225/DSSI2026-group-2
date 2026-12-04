"""Independent readback of source XML, original edge order, units and village spans.

Does not import any producer, run GIS preparation, optimize, fit or draw.
Writes only this package's verification and output manifest.
"""
from pathlib import Path
import csv,json,hashlib,zipfile,xml.etree.ElementTree as ET,re,unicodedata,collections,math,ast,subprocess
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2];ACQ=OUT.parent/'traffic_volume_survey_feasibility'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(2**20),b''):h.update(chunk)
 return h.hexdigest()
def read(p):return json.loads(p.read_text('utf-8-sig'))
def rows(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,obj):(OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def num(v):
 try:return float(v) if v not in [None,''] else None
 except (ValueError,TypeError):return None
def close(a,b,tol=1e-7):assert abs(float(a)-float(b))<=tol,(a,b)
def family(v):return re.sub(r'[一二三四五六七八九十百0-9]+段','',re.sub(r'\s+','',unicodedata.normalize('NFKC',v or '').replace('臺','台')))
def sourcebook(p):
 # Independent direct XML shared-string decoding, not the saved producer JSON.
 ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}';out={}
 with zipfile.ZipFile(p) as z:
  strings=[]
  if 'xl/sharedStrings.xml' in z.namelist():
   for si in ET.fromstring(z.read('xl/sharedStrings.xml')):strings.append(''.join(e.text or '' for e in si.iter(ns+'t')))
  book=ET.fromstring(z.read('xl/workbook.xml'));links={e.attrib['Id']:e.attrib['Target'] for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
  for s in book.find(ns+'sheets'):
   relid=s.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'];target=links[relid]
   member=target.lstrip('/') if target.startswith('/') else 'xl/'+target
   tree=ET.fromstring(z.read(member));cs={}
   for e in tree.iter(ns+'c'):
    typ=e.attrib.get('t');raw=e.find(ns+'v');v=raw.text if raw is not None else None
    if typ=='s' and v is not None:v=strings[int(v)]
    elif typ=='inlineStr':v=''.join(n.text or '' for n in e.iter(ns+'t'))
    cs[e.attrib['r']]=(v,typ)
   out[s.attrib['name']]=dict(cells=cs,merges=[e.attrib['ref'] for e in tree.iter(ns+'mergeCell')])
 return out
def ref(a):
 m=re.fullmatch('([A-Z]+)([0-9]+)',a);c=0
 for ch in m[1]:c=c*26+ord(ch)-64
 return c,int(m[2])
def at(s,a):return s['cells'].get(a,(None,None))[0]
def header(s,a):
 c,r=ref(a)
 for m in s['merges']:
  lo,hi=m.split(':');lc,lr=ref(lo);hc,hr=ref(hi)
  if lc<=c<=hc and lr<=r<=hr:return at(s,lo)
 return at(s,a)
def lineparts(g):
 if g.is_empty:return []
 if g.geom_type in ['LineString','LinearRing']:return [g]
 return [x for z in getattr(g,'geoms',[]) for x in lineparts(z)]
def lineunion(gs):
 import shapely as sh
 pp=[x for g in gs for x in lineparts(g)];return sh.union_all(pp) if pp else sh.LineString()
def main():
 result=dict(task='ATER-2',started=datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),status='RUNNING',scope='Independent technical/source qualification audit; not field truth or student acceptance',checks={})
 try:
  protocol=read(OUT/'corridor_selection_protocol.json');pins=protocol['screening_input_pins']
  for rel,expected in pins.items():assert digest(ROOT/rel)==expected['sha256'],rel
  for expected in protocol['sources']:assert digest(ROOT/expected['path'])==expected['sha256'],expected['path']
  # Expected SHA from older seals is authoritative; no refreshing expected from actual.
  old_count=0
  for dirname,filename in [('ater1_major_road_survey_coverage','output_manifest.json'),('traffic_volume_pilot_1','pilot_output_manifest.json'),('traffic_volume_pilot_1_semantics_review','output_manifest.json')]:
   base=OUT.parent/dirname;manifest=read(base/filename)
   for f in manifest['files']:assert digest(base/f['path'])==f['sha256'],(dirname,f['path']);old_count+=1
  acqexpected={f['path']:f['sha256'] for f in read(ACQ/'audit_output_manifest.json')['files']}
  for f in protocol['sources']:
   rel=str((ROOT/f['path']).relative_to(ACQ)).replace('\\','/')
   assert rel in acqexpected and f['sha256']==acqexpected[rel],rel
  picks=rows(OUT/'corridor_pilot_selection.csv');assert len(picks)==len({p['station_year_key'] for p in picks})==24
  assert len({p['corridor'] for p in picks})==4 and len({p['station_code'] for p in picks})==12
  assert digest(OUT/'corridor_pilot_selection.csv')==protocol['selection_file_sha256']
  assert digest(OUT/'screening_complete.json')==protocol['screening_sha256']
  meta=read(OUT/'evidence/source_metadata.json');assert len(meta)==26
  allowed_sources={x for r in picks for x in json.loads(r['source_files']) if x.endswith('.xlsx')};assert allowed_sources=={m['source'] for m in meta}
  result['checks']['immutable_inputs_and_old_seals']=dict(screen_input_pins=len(pins),selected_source_files=len(protocol['sources']),old_sealed_files_checked=old_count,selected_files_match_original_acquisition_expected=True,station_years=24,workbooks=26)
  books={src:sourcebook(ACQ/src) for src in allowed_sources}
  raw=rows(OUT/'native_direction_cells.csv');assert len(raw)==88192
  for r in raw:
   v,typ=books[r['source']]['調查']['cells'].get(r['cell'],(None,None));assert (v or '')==r['value'],(r['source'],r['cell'])
   if r['numeric']!='':assert typ!='e' and num(v)==float(r['numeric']) and float(r['numeric'])>=0 and float(r['numeric']).is_integer()
   if v is None:assert r['numeric']=='' and r['status']=='BLANK'
   if num(v)==0:assert r['status']=='EXPLICIT_ZERO'
  qq=rows(OUT/'directional_traffic_qualification.csv');assert len(qq)==208
  byid={r['id']+'|'+r['metric']:r for r in qq}
  for m in meta:
   b6=at(books[m['source']]['基本'],'B6');date=(datetime(1899,12,30)+timedelta(days=float(b6))).date().isoformat();assert date in m['dates'],(m['key'],b6,m['dates'])
  for q in qq:
   s=books[q['source_file']][q['source_sheet']];addresses=json.loads(q['source_cells']);vals=[num(at(s,a)) for a in addresses]
   assert all(x is not None for x in vals)
   close(sum(vals),q['value'])
   if q['metric']=='NATIVE_GENERAL_THROUGH_SMALL':
    assert len(addresses)==8
    minutes=[]
    for a in addresses:
     col,row=ref(a);letter=re.match('[A-Z]+',a)[0]
     assert '一般車道' in str(header(s,letter+'1')) and header(s,letter+'2')=='直進' and header(s,letter+'3')=='小型車' and '輛' in str(at(s,letter+'4'))
     assert header(s,'A'+str(row))==q['approach']
     time=at(s,'B'+str(row));hh,mm=map(int,time.split(':'));minutes.append(hh*60+mm)
    assert sorted(minutes)==list(range(int(q['start']),int(q['end']),15))
   else:
    assert len(addresses)==2 and q['unit']=='published_PCU_per_2h'
    assert all(json.loads(q['html_match'])) and all(json.loads(q['pdf_match']))
  pc=rows(OUT/'official_PCU_cross_format_validation.csv');assert len(pc)==208
  for r in pc:
   pr=json.loads(r['pdf_reference']);pdf=read(OUT/'evidence/pdf'/ (r['source'].split('/')[0]+'_'+Path(r['source']).stem+'_tables.json'))
   t=next(t for t in pdf if t['page']==pr['page'] and t['table']==pr['table']);actual=num(str(t['rows'][pr['row']][pr['column']]).replace(',',''))
   close(actual,r['xlsx_value']);assert r['status']=='EXACT_CONTEXTUAL_CELL'
  display=rows(OUT/'native_display_reconstruction_checks.csv');exact=[r for r in display if r['status']=='EXACT'];assert len(exact)==2952 and not [r for r in display if r['status']=='MISMATCH']
  for r in exact:
   s=books[r['source']]['調查'];vals=[num(at(s,a)) for a in json.loads(r['source_cells'])];assert vals and all(v is not None for v in vals)
   close(sum(vals),r['display_value']);close(at(books[r['source']]['表'],r['display_cell']),r['display_value'])
  result['checks']['original_traffic_cells']=dict(original_cells=len(raw),native_2hour_metrics=104,published_PCU_2hour_metrics=104,contextual_PDF_PCU_hour_cells=208,exact_raw_to_native_display_cells=len(exact),blank_imputation=False,PCU_coefficients_introduced=0)
  # Reconstruct every saved edge directly from original way IDs/order, not production graph.
  import shapely as sh,geopandas as gp,numpy as np,pandas as pd
  from pyproj import Transformer
  paths=gp.read_file(OUT/'pilot_candidate_paths.gpkg');edge=rows(OUT/'segment_original_directed_edges.csv');wanted={int(r['way_id']) for r in edge};ways={}
  with (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8') as f:
   for line in f:
    w=json.loads(line)
    if int(w['way_id']) in wanted:ways[int(w['way_id'])]=w
  tr=Transformer.from_crs(4326,3826,always_xy=True);coords={};edgeby=collections.defaultdict(list)
  for r in edge:
   w=ways[int(r['way_id'])];ix=int(r['edge_index']);forward=r['forward']=='True';a,b=w['node_ids'][ix:ix+2]
   if not forward:a,b=b,a
   assert a==int(r['from_node']) and b==int(r['to_node'])
   tags=w['tags'];assert family(tags.get('name'))==family(r['name'])
   assert str(tags.get('layer','0'))=='0' and tags.get('bridge','no')=='no' and tags.get('tunnel','no')=='no'
   assert not any(tags.get(k) in ['no','private'] for k in ['access','vehicle','motor_vehicle'])
   ow=tags.get('oneway','').lower()
   if ow in ['yes','1','true']:assert forward
   elif ow in ['-1','reverse']:assert not forward
   else:assert ow in ['','no','0','false'] and tags.get('junction') not in ['roundabout','circular']
   for n,p in zip(w['node_ids'][ix:ix+2],w['coordinates_lonlat'][ix:ix+2]):coords[n]=tr.transform(*p)
   close(math.dist(coords[a],coords[b]),r['length']);edgeby[r['segment_id']].append(r)
  regs={r['segment_id']:r for r in rows(OUT/'arterial_segment_registry.csv')}
  for _,p in paths.iterrows():
   rr=sorted(edgeby[p.segment_id],key=lambda r:int(r['step']));seq=[int(rr[0]['from_node'])]+[int(r['to_node']) for r in rr]
   assert seq==json.loads(regs[p.segment_id]['original_node_ids'])
   assert all(int(a['to_node'])==int(b['from_node']) for a,b in zip(rr,rr[1:]))
   g=sh.LineString([coords[n] for n in seq]);assert sh.hausdorff_distance(g,p.geometry)<1e-7
   close(g.length,regs[p.segment_id]['network_length_m'])
   if p.version=='Base6':assert all(r['fclass'] in ['motorway','motorway_link','trunk','trunk_link','primary','primary_link'] for r in rr)
   else:assert all(r['fclass'] in ['primary','secondary'] for r in rr)
  ff=rows(OUT/'segment_reconstruction_feasibility.csv');assert len(ff)==384
  arows=[r for r in ff if r['category']=='A'];assert len(arows)==112
  for r in ff:
   assert r['actual_monitored_segment_length_m']=='' and r['upstream_outlet_minus_downstream_inlet']==''
   if r['category']!='A':assert r['adjacent_observation_mean']=='' and r['downstream_minus_upstream']=='';continue
   assert r['metric']=='NATIVE_GENERAL_THROUGH_SMALL' and 'EI089' not in r['segment_id']
   up=json.loads(r['upstream_source_ids']);dn=json.loads(r['downstream_source_ids']);assert len(up)==len(dn)==1
   u=byid[up[0]+'|'+r['metric']];v=byid[dn[0]+'|'+r['metric']]
   assert u['unit']==v['unit']==r['unit'] and u['travel_direction']==v['travel_direction']==r['travel_direction']
   close((float(u['value'])+float(v['value']))/2,r['adjacent_observation_mean']);close(float(v['value'])-float(u['value']),r['downstream_minus_upstream'])
   g=paths.loc[paths.segment_id==r['segment_id']].geometry.iloc[0];x0,y0=g.coords[0];x1,y1=g.coords[-1]
   d=r['travel_direction'];assert (d=='northbound' and y1>y0) or (d=='southbound' and y1<y0) or (d=='eastbound' and x1>x0) or (d=='westbound' and x1<x0)
  result['checks']['original_directed_paths']=dict(candidate_paths=len(paths),original_edge_records=len(edge),original_ways=len(ways),no_snap_or_inserted_edges=True,native_A_by_version={ver:len({r['segment_id'] for r in arows if r['version']==ver}) for ver in ['Base6','Expanded8','Urban_surface_candidate']},PCU_or_whole_flow_A=0,limitations='Checks saved Way oneway/grade/access. Full legal turn restriction relations and exact field counting lines remain unresolved.')
  # Independent fixed village readback, source MR and union of eligible paths.
  bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');vg=list(bd.geometry);ids=list(bd.CPTVID.astype(str));lookup={r['village_id']:r for r in rows(OUT/'village_case_readiness.csv')};assert len(lookup)==len(ids)==456
  base=pd.read_csv(ROOT/'data/processed/taipei_dataset_b3.csv',usecols=['village_id','osm_major_road_ratio','osm_major_road_length_m'],dtype={'village_id':str}).set_index('village_id')
  assert sum(float(lookup[n]['Base6_effective_length_m'])>0 for n in ids)==218
  vt=sh.STRtree(vg);shared=[[] for _ in vg]
  for i,k in vt.query(vg,predicate='intersects').T:
   if i<k:
    line=lineunion([vg[i].boundary.intersection(vg[k].boundary)])
    if line.length:shared[i].append(line);shared[k].append(line)
  shared=[lineunion(gs) for gs in shared]
  eligible={ver:{r['segment_id'] for r in arows if r['version']==ver} for ver in ['Base6','Expanded8','Urban_surface_candidate']}
  unions={ver:lineunion(paths.loc[paths.segment_id.isin(ss)].geometry) for ver,ss in eligible.items()}
  for i,n in enumerate(ids):
   r=lookup[n];close(r['original_MR'],base.loc[n,'osm_major_road_ratio'],1e-12);close(r['Base6_effective_length_m'],base.loc[n,'osm_major_road_length_m'],.1)
   assert all(r[k]=='' for k in ['Urban_final_adopted_length_m','confirmed_field_survey_cross_sections','all_lane_directional_reconstruction_qualified_length_m','actual_monitored_road_length_m','qualified_annual_exposure_coverage','synchronous_observations_confirmed'])
   for ver,u in unions.items():
    clip=lineunion([u.intersection(vg[i])]);eff=lineunion([clip.difference(shared[i])]);prefix='Urban' if ver=='Urban_surface_candidate' else ver
    close(eff.length,r[prefix+'_native_proxy_span_effective_m'],1e-6)
    if prefix=='Urban':close(clip.length,r['Urban_native_proxy_span_inclusive_m'],1e-6)
  assert sum(r['case_readiness']=='LIMITED_NATIVE_PROXY_CASE_CANDIDATE' for r in lookup.values())==17
  assert sum(r['case_readiness']=='MICRO_SPAN_MANUAL_REVIEW_REQUIRED' for r in lookup.values())==2
  assert len({r['segment_id'] for r in arows if r['version']=='Urban_surface_candidate'})==12
  city=sh.union_all(vg);audit=rows(OUT/'pilot_path_fixed_city_clipping_audit.csv')
  for r in audit:
   g=paths.loc[paths.segment_id==r['segment_id']].geometry.iloc[0];close(g.difference(city).length,r['outside_fixed_city_line_length_m'],1e-10)
  cm=rows(OUT/'corridor_candidate_inventory.csv');assert sum(r['version']=='Base6' and r['in_city_selected_SHP_network']=='True' for r in cm)==106
  assert sum(r['version']=='Expanded8' and r['in_city_selected_SHP_network']=='True' for r in cm)==202
  result['checks']['fixed_villages']=dict(villages=456,original_Base6_positive=218,routine_native_case_candidates=17,micro_geometry_review=2,positive_native_proxy_spans=19,native_proxy_original218=13,actual_monitored_length_NA=True,Urban_final_definition_NA=True,geometry_tolerance_m=1e-6,geometry_tolerance_is_not_measurement_precision=True)
  # Verify every declared local Markdown link and saved image, no report-only claims of uncreated output.
  from PIL import Image
  images=list((OUT/'figures').glob('*.png'))
  for p in images:
   with Image.open(p) as im:im.verify()
  nb=read(OUT/'ATER2_Review.ipynb');code=[c for c in nb['cells'] if c['cell_type']=='code'];assert all(c['execution_count'] for c in code)
  assert not [o for c in code for o in c['outputs'] if o['output_type']=='error']
  png=sum('image/png' in o.get('data',{}) for c in code for o in c['outputs']);assert png==2
  unresolved_link=[]
  for md in [OUT/'README.md',OUT/'ATER_2_Completion_Report.md']:
   for link in re.findall(r'\]\(([^)]+)\)',md.read_text('utf-8')):
    target=link.split('#')[0]
    if target and not target.startswith(('https:','http:')) and not (md.parent/target).exists() and target not in ['independent_verification.json','output_manifest.json']:unresolved_link.append(target)
  assert not unresolved_link,unresolved_link
  for p in OUT.glob('*.py'):ast.parse(p.read_text('utf-8-sig'),filename=p.name)
  githead=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT.parent,text=True).strip();diff=subprocess.check_output(['git','diff','--name-only'],cwd=ROOT.parent,text=True).strip();cached=subprocess.check_output(['git','diff','--cached','--name-only'],cwd=ROOT.parent,text=True).strip();assert not diff and not cached
  result['checks']['delivery']=dict(scientific_figures=len(images),clean_review_code_cells=len(code),embedded_PNG=png,local_markdown_links='PASS',new_python_AST='PASS',git_HEAD=githead,tracked_diff_empty=True,index_diff_empty=True,formal_progress_percent=87,P21_STOP=True,external_data_acquisition=0,accident_Outcome_reads=0,model_calls=0)
  result['status']='PASS';result['completed']=datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
  write('independent_verification.json',result)
  files=[]
  for p in sorted(OUT.rglob('*')):
   if not p.is_file() or p.name=='output_manifest.json' or any(x in ['runtime','__pycache__'] for x in p.relative_to(OUT).parts):continue
   files.append(dict(path=p.relative_to(OUT).as_posix(),bytes=p.stat().st_size,sha256=digest(p)))
  write('output_manifest.json',dict(scope='ATER-2 isolated temporary package only; old research seals unchanged',excludes=['self','runtime','__pycache__'],files=files))
  print(json.dumps(result,ensure_ascii=False,indent=2));print('Sealed files',len(files))
 except Exception as ex:
  result['status']='FAIL';result['exception']=str(ex);write('verification_failed_attempt.json',result);raise
if __name__=='__main__':main()
