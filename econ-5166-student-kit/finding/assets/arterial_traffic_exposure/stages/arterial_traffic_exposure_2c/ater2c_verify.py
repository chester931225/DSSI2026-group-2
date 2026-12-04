"""Independent source XML, original Way/tag, union and protection read-back.
Does not import extraction/routing/qualification/integration producers.
Only writes verification and manifest in this new package.
"""
from ater2c_common import *
import zipfile,xml.etree.ElementTree as ET,math,subprocess,posixpath
def original_book(path):
 ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'};out={}
 with zipfile.ZipFile(path) as z:
  strings=[''.join(t.text or '' for t in e.findall('.//s:t',ns)) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
  rel={e.get('Id'):e.get('Target') for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
  for e in ET.fromstring(z.read('xl/workbook.xml')).find('s:sheets',ns):
   p=rel[e.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')];p=p.lstrip('/') if p.startswith('/') else posixpath.normpath('xl/'+p);cells={}
   for c in ET.fromstring(z.read(p)).findall('.//s:sheetData/s:row/s:c',ns):
    v=c.find('s:v',ns);v=v.text if v is not None else None;t=c.get('t');cells[c.get('r')]=strings[int(v)] if t=='s' and v is not None else ''.join(x.text or '' for x in c.findall('.//s:t',ns)) if t=='inlineStr' else v
   out[e.get('name')]=cells
 return out
def main():
 checks=collections.Counter();errors=[]
 def req(ok,msg):
  checks['assertions']+=1
  if not ok and len(errors)<200:errors.append(msg)
 P=read(OUT/'central_corridor_expansion_protocol.json');pins=read(OUT/'source_input_pins.json');sel=rows(OUT/'central_corridor_selection.csv');ledger=read(OUT/'station_year_review_ledger.json');req(len(sel)==len(ledger)==100<=P['station_year_cap']==120,'station-year budget');req(set(ledger)=={r['station_year_key'] for r in sel},'selection IDs');req(len(P['all_tasks'])==12,'all12 task freeze');req(sha(OUT/'central_corridor_selection.csv')==P['selection_sha256'],'selection SHA');req(sha(OUT/'central_corridor_candidate_inventory.csv')==P['candidate_inventory_sha256'],'candidate SHA');req(sha(OUT/'central_corridor_topology_screen.csv')==P['topology_screen_sha256'],'screen SHA');req(sha(OUT/'source_input_pins.json')==P['input_pins_sha256'],'input pins mutation')
 req(all(r['status']=='DETAIL_REVIEW_SAVED' and r['reserved']>P['created'] and r['completed']>=r['reserved'] for r in ledger.values()),'freeze/reservation order')
 req(read(OUT/'batch_A_checkpoint.json')['proceed_to_next'] and read(OUT/'batch_B_checkpoint.json')['proceed_to_next'],'common obstacle stop violated');req(read(OUT/'extract_batch_B_complete.json')['completed']>read(OUT/'batch_A_checkpoint.json')['completed'],'B before gate');req(read(OUT/'extract_batch_C_complete.json')['completed']>read(OUT/'batch_B_checkpoint.json')['completed'],'C before gate')
 hashcache={}
 def pinfile(f,e,msg):
  if f not in hashcache:hashcache[f]=(f.stat().st_size,sha(f)) if f.is_file() else (None,None)
  req(hashcache[f]==(e['bytes'],e['sha256']),msg+str(f));checks['hash_records']+=1
 for k,e in {**pins['inputs'],**pins['selected_sources']}.items():pinfile(ROOT/k,e,'frozen source ')
 for folder,manifest in [(ACQ,'audit_output_manifest.json'),(A1,'output_manifest.json'),(A2,'output_manifest.json'),(B,'output_manifest.json'),(SEM,'output_manifest.json'),(P1,'pilot_output_manifest.json')]:
  for e in read(folder/manifest)['files']:pinfile(folder/e['path'],e,'old expected seal ')
 for name,expected in read(OUT/'evidence/pbf/local_extraction_complete.json')['output_files'].items():req(sha(OUT/'evidence/pbf'/name)==expected,'local PBF derivative changed '+name)
 print('Source and predecessor expected SHA checks completed',checks['hash_records'],flush=True)
 cache={}
 def book(source):
  if source not in cache:cache[source]=original_book(ACQ/source)
  return cache[source]
 mm=rows(OUT/'directional_vehicle_proxy_qualification.csv');byid={r['source_metric_id']:r for r in mm};metadata=read(OUT/'evidence/source_metadata.json');req(len(metadata)==100,'workbook cost');req(len(read(OUT/'evidence/visual_source_review.json')['viewed_source_keys'])==100,'unreviewed source contacts')
 for r in mm:
  b=book(r['source_file']);aa=j(r['source_cells']);vv=j(r['source_values']);actual=[b[r['source_sheet']].get(a) for a in aa];req(len(aa)==len(vv),'cell value count')
  if r['metric']=='OFFICIAL_APPROACH_PCU':req(all(float(a)==float(v) for a,v in zip(actual,vv) if a is not None and v is not None),'PCU raw cached value')
  else:req(actual==vv,'native original cell values '+r['source_file']+str(aa))
  if r['value']!='':
   req(len(actual)==(2 if r['metric']=='OFFICIAL_APPROACH_PCU' else 8) and all(v not in [None,''] for v in actual),'incomplete qualified source');req(abs(sum(float(v) for v in actual)-float(r['value']))<1e-8,'source sum');req(r['start'] in ['420','1020'] and int(r['end'])-int(r['start'])==120,'window')
   if r['metric']!='OFFICIAL_APPROACH_PCU':
    hdr=[b[r['source_sheet']].get(a.split(':')[0]) for a in j(r['header_ranges'])];req('一般車道(快車道)' in hdr and '直進' in hdr and ('小型車' if r['metric'].endswith('SMALL') else '機車') in hdr,'native class/lane/action header scope')
  checks['directional_rows']+=1
 for r in rows(OUT/'reviewed_native_cells.csv'):
  v=book(r['source_file'])['調查'].get(r['cell']);req((v or '')==(r['value'] or ''),'original long cell '+r['source_file']+r['cell']);checks['raw_cells']+=1
 for r in rows(OUT/'native_display_arithmetic_validation.csv'):
  aa=[book(r['source_file'])[r['source_sheet']].get(a) for a in j(r['source_cells'])];v=book(r['source_file'])[r['display_sheet']].get(r['display_cell']);req((float(v) if v not in [None,''] else None)==(float(r['display_value']) if r['display_value'] else None),'display source value')
  if r['reconstructed']!='':req(len(aa)==4 and abs(sum(float(x) for x in aa)-float(r['reconstructed']))<1e-8,'native hourly arithmetic')
  if r['difference']!='':req(abs(float(r['reconstructed'])-float(r['display_value'])-float(r['difference']))<1e-8,'display difference');req((r['status']=='EXACT')==(float(r['difference'])==0),'arithmetic class')
 # Source direction labels remain exact source-road labels, not code-only geographic joins.
 dirmap={(r['source_sha256'],r['approach'],r['road_family']):r for r in rows(OUT/'central_corridor_direction_review.csv')};accepted=rows(OUT/'central_proxy_observation_comparisons.csv');seg={r['segment_id']:r for r in rows(OUT/'central_corridor_segment_registry.csv')};acceptedids={r['segment_id'] for r in accepted};coreedges=collections.defaultdict(list)
 for e in rows(OUT/'central_common_core_original_edges.csv'):
  if e['core_segment_id'] in acceptedids:coreedges[e['core_segment_id']].append(e)
 original={}
 for ln in (OUT/'evidence/pbf/local_original_ways.jsonl').open(encoding='utf-8'):
  w=json.loads(ln);original[w['way_id']]=w
 from pyproj import Transformer
 tr=Transformer.from_crs(4326,3826,always_xy=True);xy={}
 for sid,ee in coreedges.items():
  ee.sort(key=lambda e:int(e['core_step']));prev=None
  for e in ee:
   w=original[int(e['way_id'])];idx=int(e['edge_index']);u,v=w['node_ids'][idx:idx+2];forward=e['forward']=='True';u,v=(u,v) if forward else (v,u);req((u,v)==(int(e['from_node']),int(e['to_node'])),'original directed edge order');req(prev is None or prev==u,'noncontiguous core');prev=v;t=w['tags'];one=t.get('oneway','').lower();req(not(one in ['yes','1','true'] and not forward or one in ['-1','reverse'] and forward),'oneway violation');req(str(t.get('layer','0'))=='0' and t.get('bridge','no') in ['no','0','false'] and t.get('tunnel','no') in ['no','0','false'],'grade');req(not any(t.get(k) in ['no','private'] for k in ['access','vehicle','motor_vehicle']),'access');req(t['highway'] in (BASE if seg[sid]['version']=='Base6' else EXP if seg[sid]['version']=='Expanded8' else ['primary','secondary']),'version classes');req(family(t.get('name'))==seg[sid]['corridor'],'exact road family')
   for n,p in zip(w['node_ids'][idx:idx+2],w['coordinates_lonlat'][idx:idx+2]):xy[n]=tr.transform(*p)
   checks['original_core_edges']+=1
  edgekeys=[(e['way_id'],e['edge_index'],e['from_node'],e['to_node']) for e in ee]
  # Independent set intersection of saved source-compatible original candidate variants.
  allE=collections.defaultdict(list)
  batch=seg[sid]['batch']
  if batch not in globals().get('_edge_cache',{}):
   globals().setdefault('_edge_cache',{})[batch]=rows(OUT/f'directed_edge_lineage_batch_{batch}_source_nodes.csv')
  for e in globals()['_edge_cache'][batch]:allE[e['segment_id']].append((e['way_id'],e['edge_index'],e['from_node'],e['to_node']))
  common=set.intersection(*[set(allE[p]) for p in j(seg[sid]['compatible_original_path_ids'])]);req(set(edgekeys)==common,'common original edge intersection')
 # Native values and selected vehicle access must independently support accepted observations.
 for o in accepted:
  req(o['category']=='A' and o['metric']!='OFFICIAL_APPROACH_PCU','PCU or nonA elevated');req(not o['full_directional_flow'] and not o['actual_monitored_length_m'],'full flow/monitored claim')
  for key in ['upstream_source_id','downstream_source_id']:
   m=byid[o[key]];d=dirmap[m['source_sha256'],m['approach'],o['corridor']];req(m['native_qualification']=='CONFIRMED_SOURCE_STRATUM' and d['orientation_status']=='SOURCE_DIAGRAM_OPERATIONAL_SUPPORT','source direction qualification');req(m['calendar_year']==o['calendar_year'] and m['window']==o['window'] and m['metric']==o['metric'],'endpoint time/vehicle scope')
  a,b=float(o['upstream_value']),float(o['downstream_value']);req(abs((a+b)/2-float(o['mean_proxy']))<1e-8 and abs(b-a-float(o['downstream_minus_upstream']))<1e-8,'endpoint arithmetic')
  mode='motorcycle' if o['metric'].endswith('MOTORCYCLE') else 'motorcar'
  for e in coreedges[o['segment_id']]:req(original[int(e['way_id'])]['tags'].get(mode) not in ['no','private'],'vehicle mode restriction')
  checks['accepted_rows']+=1
 for o in rows(OUT/'segment_reconstruction_feasibility.csv'):
  if o['category']!='A':req(not o['mean_proxy'],'unqualified mean present')
 # Independent relation classification at original transitions for every saved accepted variant.
 relations=read(OUT/'evidence/pbf/local_restriction_relations.json');audits=rows(OUT/'restriction_and_mode_validation.csv');req(len(relations)==682,'relations missing');req(bool(audits),'no turn audit')
 pa={r['segment_id']:r for b in ['A','B','C'] for r in rows(OUT/f'path_candidates_batch_{b}_source_nodes.csv')};allEdges=collections.defaultdict(list)
 for b in ['A','B','C']:
  for e in rows(OUT/f'directed_edge_lineage_batch_{b}_source_nodes.csv'):allEdges[e['segment_id']].append(e)
 for ee in allEdges.values():ee.sort(key=lambda e:int(e['step']))
 tested=set()
 for o in accepted:
  for pid in j(seg[o['segment_id']]['compatible_original_path_ids']):
   test=(pid,o['metric']);
   if test in tested:continue
   tested.add(test);ee=allEdges[pid];mode='motorcycle' if o['metric'].endswith('MOTORCYCLE') else 'motorcar'
   for r in relations:
    t=r['tags'];excepts=set(re.split('[;, ]+',t.get('except','')))
    if mode in excepts or 'motor_vehicle' in excepts:continue
    restriction=t.get('restriction:'+mode,t.get('restriction:motor_vehicle',t.get('restriction','')));froms={int(m['ref']) for m in r['members'] if m['role']=='from' and m['type']=='w'};tos={int(m['ref']) for m in r['members'] if m['role']=='to' and m['type']=='w'};vias={int(m['ref']) for m in r['members'] if m['role']=='via' and m['type']=='n'}
    for a,b in zip(ee,ee[1:]):
     if int(a['way_id']) in froms and int(a['to_node']) in vias:
      bad=restriction.startswith('no_') and int(b['way_id']) in tos or restriction.startswith('only_') and int(b['way_id']) not in tos
      req(not bad,'original explicit relation '+str(r['relation_id'])+' on accepted saved variant '+pid)
   checks['original_variant_mode_reviews']+=1
 save('evidence/independent_source_readback_checkpoint.json',dict(completed=now(),checks=dict(checks),errors=errors,source_workbooks=len(cache),scope='Completed original SHA/XML/edge read-back before GIS; not final verification or student acceptance'))
 print('Independent XML and original edge checks completed',len(cache),checks['raw_cells'],checks['original_core_edges'],'errors',len(errors),flush=True)
 import geopandas as gp,shapely as sh
 def linear(g):
  def collect(x):
   if x.is_empty:return []
   if x.geom_type in ['LineString','LinearRing']:return [x]
   return [line for z in getattr(x,'geoms',[]) for line in collect(z)]
  return sh.union_all(collect(g)) if not g.is_empty else sh.LineString()
 bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str);polys=list(bd.geometry);shared=[[] for _ in polys]
 for i in range(456):
  for k in range(i):
   if polys[i].intersects(polys[k]):
    z=linear(polys[i].boundary.intersection(polys[k].boundary))
    if z.length>0:shared[i].append(z);shared[k].append(z)
 shared=[sh.union_all(x) if x else sh.LineString() for x in shared];city=sh.union_all(polys);G=gp.read_file(OUT/'cumulative_proxy_paths.gpkg');geom=dict(zip(G.segment_id,G.geometry));obs=rows(OUT/'cumulative_proxy_observations.csv');v=rows(OUT/'cumulative_village_case_readiness.csv');vv={r['village_id']:r for r in v};old={r['village_id']:r for r in rows(B/'expanded_village_case_readiness.csv')};req(len(v)==len(vv)==456,'456 skeleton');req(sum(r['original_Base6_positive']=='True' for r in v)==218,'218 flag');req({r['village_id'] for r in v}==set(bd.vid),'fixed IDs')
 for r in v:req(r['original_MR']==old[r['village_id']]['original_MR'] and r['original_Base6_positive']==old[r['village_id']]['original_Base6_positive'],'MR/original flag');req(not r['actual_monitored_length_m'] and not r['annual_coverage'] and r['final_case_selected']=='False','unknown/final choice');req(not r['Urban_surface_candidate_ATER2_motorcycle_effective_m'],'old motorcycle filled0')
 for r in rows(OUT/'expansion_before_after_comparison.csv'):
  if r['assessed']!='True':req(not r['positive_effective_villages'] and not r['proxy_original_line_union_m'],'unassessed zero');continue
  oo=[o for o in obs if o['version']==r['version'] and (r['stage']=='UNION' or r['stage']=='BEFORE' and o['origin'] in ['ATER2','ATER2B'] or o['origin']==r['stage']) and (r['metric']=='ANY_NATIVE' or o['metric']==r['metric'])];ids={o['segment_id'] for o in oo};U=sh.union_all([geom[s] for s in ids]) if ids else sh.LineString();req(abs(U.intersection(city).length-float(r['proxy_original_line_union_m']))<1e-6,'union length');req(len({o['directed_pair_id'] for o in oo})==int(r['qualified_directed_source_pair_groups']),'source pair count');suffix='small' if r['metric'].endswith('SMALL') else 'motorcycle' if r['metric'].endswith('MOTORCYCLE') else 'any';prefix=r['version']+'_'+r['stage']+'_'+suffix
  req(sum(float(x[prefix+'_effective_m'])>=10 for x in v)==int(r['nonmicro_candidate_villages']),'nonmicro summary')
  if r['stage'] in ['BEFORE','ATER2C','UNION'] and r['metric']=='ANY_NATIVE':
   for i,p in enumerate(polys):
    z=linear(U.intersection(city).intersection(p));row=vv[bd.iloc[i]['vid']];req(abs(z.length-float(row[prefix+'_inclusive_m']))<1e-6,'inclusive length');req(abs(z.difference(shared[i]).length-float(row[prefix+'_effective_m']))<1e-6,'effective length');checks['village_geometry_checks']+=1
 # Core membership is bounded by named road and BOTH exact endpoint identities.
 ss={r['segment_id']:r for r in rows(OUT/'cumulative_arterial_segment_registry.csv')};defs={d['core_name']:d for d in read(OUT/'central_urban_definition_protocol.json')['definitions']}
 for r in rows(OUT/'central_urban_coverage_registry.csv'):
  d=defs[r['core_name']]['road_endpoint_code_sets'];oo=[]
  for o in obs:
   if o['version']!=r['version'] or not(r['stage']=='UNION' or r['stage']=='BEFORE' and o['origin'] in ['ATER2','ATER2B'] or o['origin']==r['stage']) or r['metric']!='ANY_NATIVE' and o['metric']!=r['metric']:continue
   s=ss[o['segment_id']];anchors=d.get(s['corridor'],False)
   if anchors is not False and (anchors is None or s['upstream_site'].split('|')[1] in anchors and s['downstream_site'].split('|')[1] in anchors):oo.append(o)
  req(len({o['directed_pair_id'] for o in oo})==int(r['directed_source_pairs']),'core named endpoints');U=sh.union_all([geom[s] for s in {o['segment_id'] for o in oo}]) if oo else sh.LineString();req(abs(U.intersection(city).length-float(r['proxy_original_line_union_m']))<1e-6,'core union');req(not r['official_area_boundary'] and not r['actual_monitored_length_m'],'official polygon or monitored claim')
 req(len(rows(OUT/'twelve_corridor_results.csv'))==12,'missing road result');req(set(r['corridor'] for r in rows(OUT/'twelve_corridor_results.csv'))=={r['corridor'] for r in P['all_tasks']},'road tasks changed');req(len(rows(OUT/'figure_registry.csv'))>=21,'figure scope')
 for r in rows(OUT/'figure_registry.csv'):req((OUT/r['path']).is_file(),'missing figure')
 n=read(OUT/'ATER2C_Review.ipynb');code=[c for c in n['cells'] if c['cell_type']=='code'];req(all(c.get('execution_count') is not None for c in code),'Notebook not executed');req(not any(o.get('output_type')=='error' for c in code for o in c.get('outputs',[])),'Notebook saved error');req(read(OUT/'notebook_review_execution.json')['mode']=='saved-output review only','Notebook scope')
 report=(OUT/'ATER_2C_Completion_Report.md').read_text('utf8');req('87%' in report and 'P21 STOP' in report,'formal status')
 for link in re.findall(r'\]\(([^)]+)\)',report):
  if not link.startswith(('http:','https:','#')) and link not in ['independent_verification.json','output_manifest.json']:req((OUT/link.strip('<>')).exists(),'broken report link '+link)
 import ast
 for file in OUT.glob('*.py'):ast.parse(file.read_text('utf8'));checks['python_syntax_files']+=1
 diff=subprocess.check_output(['git','diff','--stat'],cwd=ROOT.parent,text=True);stage=subprocess.check_output(['git','diff','--cached','--stat'],cwd=ROOT.parent,text=True);head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT.parent,text=True).strip();req(not diff.strip() and not stage.strip(),'Git diff');req(head=='84b9416a4ae2b84d8b90f79ef97f5d8835745360','HEAD changed')
 result=dict(completed=now(),status='PASS' if not errors else 'FAIL',checks=dict(checks),errors=errors,source_workbooks_independently_read=len(cache),unique_reviewed_station_years=len(ledger),all_twelve_tasks=True,git_HEAD=head,tracked_diff_empty=not diff.strip(),staged_diff_empty=not stage.strip(),progress=87,P21_STOP=True,scope='Independent source/edge/arithmetic/union/NA/protection validation; not field truth, official counting-line identity, professor acceptance or annual traffic qualification',limitations='Per-source-compatible endpoint shortest-route candidate set; no enumeration of all possible real-world routes. Conditional and unresolved scopes remain C; predecessor qualifications carried unchanged, not retroactively re-certified.')
 save('independent_verification.json',result)
 ff=[dict(path=f.relative_to(OUT).as_posix(),bytes=f.stat().st_size,sha256=sha(f)) for f in sorted(OUT.rglob('*')) if f.is_file() and 'runtime' not in f.relative_to(OUT).parts and '__pycache__' not in f.relative_to(OUT).parts and f.name!='output_manifest.json'];save('output_manifest.json',dict(scope='ATER-2C new independent package only; old expected seals unchanged',excluded=['runtime','__pycache__','output_manifest.json'],files=ff));print(json.dumps(result,ensure_ascii=False))
 if errors:raise SystemExit(1)
if __name__=='__main__':main()
