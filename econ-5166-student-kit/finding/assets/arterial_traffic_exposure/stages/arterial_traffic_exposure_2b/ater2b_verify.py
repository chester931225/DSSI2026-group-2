"""Independent read-back: direct original XML/Way IDs, source seals and saved arithmetic.
Never imports preparation, graph, extraction or qualification producers.
"""
from ater2b_common import *
import zipfile,xml.etree.ElementTree as ET,math,subprocess
def original_book(path):
 ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'};z=zipfile.ZipFile(path);strings=[]
 if 'xl/sharedStrings.xml' in z.namelist():strings=[''.join(t.text or '' for t in e.findall('.//s:t',ns)) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
 rel={e.get('Id'):e.get('Target') for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))};out={}
 import posixpath
 for e in ET.fromstring(z.read('xl/workbook.xml')).find('s:sheets',ns):
  p=rel[e.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')];p=p.lstrip('/') if p.startswith('/') else posixpath.normpath('xl/'+p);ss={}
  for c in ET.fromstring(z.read(p)).findall('.//s:sheetData/s:row/s:c',ns):
   v=c.find('s:v',ns);v=v.text if v is not None else None;t=c.get('t');ss[c.get('r')]=strings[int(v)] if t=='s' and v is not None else ''.join(x.text or '' for x in c.findall('.//s:t',ns)) if t=='inlineStr' else v
  out[e.get('name')]=ss
 return out
def verify():
 checks=collections.Counter();errors=[]
 def req(ok,msg):
  checks['assertions']+=1
  if not ok:errors.append(msg)
 p=read(OUT/'corridor_expansion_protocol.json');sel=rows(OUT/'corridor_expansion_selection.csv');ledger=read(OUT/'station_year_review_ledger.json')
 req(sha(OUT/'corridor_expansion_selection.csv')==p['selection_sha256'],'selection mutated');req(sha(OUT/'corridor_candidate_ranking.csv')==p['ranking_sha256'],'ranking mutated');req(len(sel)==len(ledger)==45 and set(ledger)=={r['station_year_key'] for r in sel},'budget or selection mismatch');req(all(r['status']=='DETAIL_REVIEW_SAVED' for r in ledger.values()),'unfinished review');req(read(OUT/'batch_A_checkpoint.json')['proceed_to_B'],'B executed after stop')
 for name,e in {**p['input_pins'],**p['sources']}.items():
  f=ROOT/name;req(f.is_file() and f.stat().st_size==e['bytes'] and sha(f)==e['sha256'],'source pin '+name);checks['source_pins']+=1
 for folder,manifest in [(A1,'output_manifest.json'),(A2,'output_manifest.json'),(SEM,'output_manifest.json'),(P1,'pilot_output_manifest.json')]:
  for e in read(folder/manifest)['files']:
   f=folder/e['path'];req(f.is_file() and f.stat().st_size==e['bytes'] and sha(f)==e['sha256'],'predecessor sealed file '+str(f));checks['predecessor_sealed_files']+=1
 cache={};mm=rows(OUT/'directional_vehicle_proxy_qualification.csv');sections=rows(OUT/'road_section_survey_qualification.csv')
 def book(source):
  if source not in cache:cache[source]=original_book(ACQ/source)
  return cache[source]
 for r in mm+sections:
  b=book(r['source_file']);addresses=j(r['source_cells']);values=j(r['source_values']);actual=[b[r['source_sheet']].get(a) for a in addresses]
  if r.get('vehicle')=='OFFICIAL_PCU' or r.get('metric')=='OFFICIAL_APPROACH_PCU':
   req(all(float(a)==float(v) for a,v in zip(actual,values) if a is not None and v is not None),'publishedPCU raw values '+r['source_file'])
  else:req(actual==values,'raw cell value '+r['source_file']+str(addresses))
  if r.get('value'):
   req(len(addresses) in [2,8] and all(a is not None and str(a).strip() for a in actual),'incomplete window '+str(r))
   if all(a is not None and str(a).strip() for a in actual):req(abs(sum(float(a) for a in actual)-float(r['value']))<1e-8,'saved sum '+str(r['source_file']))
  checks['direction_or_section_rows']+=1
 # Source native cells, including blanks and explicit zeros, independently read.
 for file,cellkey in [('reviewed_native_cells.csv','cell'),('road_section_native_cells.csv','source_cell')]:
  for r in rows(OUT/file):
   original=book(r['source_file'])['調查'].get(r[cellkey]);saved=r.get('value') if cellkey=='cell' else r.get('source_value');req((original or '')==(saved or ''),'long raw cell '+r['source_file']+r[cellkey]);checks['raw_cells']+=1
 # Direct original edge direction, class, grade and mode/access check.
 needed={int(e['way_id']) for batch in ['A','B','R'] for e in rows(OUT/f'common_core_edge_lineage_batch_{batch}.csv')};ww={}
 for ln in (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8'):
  w=json.loads(ln)
  if w['way_id'] in needed:ww[w['way_id']]=w
 modealerts=[]
 for batch in ['A','B','R']:
  prev={}
  for e in rows(OUT/f'common_core_edge_lineage_batch_{batch}.csv'):
   w=ww[int(e['way_id'])];t=w['tags'];idx=int(e['edge_index']);a,b=w['node_ids'][idx:idx+2];forward=e['forward']=='True';u,v=(a,b) if forward else (b,a)
   req((u,v)==(int(e['from_node']),int(e['to_node'])),'edge original node order');one=t.get('oneway','').lower();req(not(one in ['yes','1','true'] and not forward or one in ['-1','reverse'] and forward),'oneway violation')
   req(str(t.get('layer','0'))=='0' and t.get('bridge','no') in ['no','false','0'] and t.get('tunnel','no') in ['no','false','0'],'grade violation');req(not any(t.get(k) in ['no','private'] for k in ['access','vehicle','motor_vehicle']),'access violation')
   for mode in ['motorcar','motorcycle']:
    if t.get(mode) in ['no','private']:modealerts.append(dict(segment_id=e['core_segment_id'],way_id=w['way_id'],mode=mode,tags=t))
   key=e['core_segment_id'];req(key not in prev or prev[key]==u,'common edge chain not contiguous');prev[key]=v;checks['original_core_edges']+=1
 req(not modealerts,'mode-specific restriction requires qualification revision');table('evidence/independent_mode_access_alerts.csv',modealerts,fields=['segment_id','way_id','mode','tags'])
 obs=rows(OUT/'expanded_proxy_observation_comparisons.csv')
 for r in obs:
  if r['status']!='A_NATIVE_STRATUM_PROXY':req(not r['mean_proxy'],'mean on unresolved');continue
  req(r['metric'] in ['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE'],'PCU promoted');req(len(j(r['source_metric_ids']))==2,'not two unique source endpoints');u=float(r['upstream_value']);v=float(r['downstream_value']);req(abs((u+v)/2-float(r['mean_proxy']))<1e-8 and abs(v-u-float(r['downstream_minus_upstream']))<1e-8,'proxy arithmetic');checks['accepted_observation_rows']+=1
 villages=rows(OUT/'expanded_village_case_readiness.csv');old={r['village_id']:r for r in rows(A2/'village_case_readiness.csv')};req(len(villages)==len({r['village_id'] for r in villages})==456,'village skeleton');req(sum(r['original_Base6_positive']=='True' for r in villages)==218,'218 changed')
 for r in villages:
  req(r['original_MR']==old[r['village_id']]['original_MR'],'MR changed');req(not r['actual_monitored_length_m'] and not r['annual_coverage'] and r['final_case_selected']=='False','coverage or final selection violation');req(not r['Urban_surface_candidate_ATER2_motorcycle_effective_m'],'unassessed old motorcycle zero filled')
 # Saved geometry independent read-back and per-village union length; no original processing helper.
 import geopandas as gp,shapely as sh
 bd=gp.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');bd['vid']=bd.CPTVID.astype(str);g=gp.read_file(OUT/'expanded_proxy_paths.gpkg');ids={r['segment_id'] for r in obs if r['status']=='A_NATIVE_STRATUM_PROXY' and r['version']=='Urban_surface_candidate' and r['metric'].endswith('SMALL')};U=sh.union_all(list(g.loc[g.segment_id.isin(ids)].geometry));geo={r['vid']:r.geometry for _,r in bd.iterrows()};vv={r['village_id']:r for r in villages}
 for vid,polygon in geo.items():
  # Intersection can contain dimension0; length is equivalent to its line components.
  actual=U.intersection(polygon).length;req(abs(actual-float(vv[vid]['Urban_surface_candidate_UNION_small_inclusive_m']))<1e-6,'inclusive spatial union '+vid)
 for r in rows(OUT/'expansion_before_after_comparison.csv'):
  if r['assessed']=='False':req(not r['positive_effective_villages'] and not r['nonmicro_candidate_villages'] and not r['candidate_districts'],'unassessed summary zero filled')
  else:
   prefix=r['version']+'_'+r['stage']+('_small' if r['metric'].endswith('SMALL') else '_motorcycle')+'_effective_m';positive=[v for v in villages if float(v[prefix])>0];req(len(positive)==int(r['positive_effective_villages']),'positive village summary');req(sum(float(v[prefix])>=10 for v in positive)==int(r['nonmicro_candidate_villages']),'nonmicro village summary')
 report=(OUT/'ATER_2B_Completion_Report.md').read_text('utf-8');req('P21 STOP' in report and '87%' in report,'STOP missing')
 for link in re.findall(r'\]\(([^)]+)\)',report):
  if not link.startswith(('http:','https:','#')):req((OUT/link.strip('<>')).exists(),'broken report link '+link)
 for required in ['corridor_candidate_ranking.csv','corridor_expansion_protocol.json','corridor_expansion_selection.csv','road_section_survey_qualification.csv','roosevelt_alternative_segment_registry.csv','roosevelt_split_file_recovery.csv','roosevelt_topology_gap_diagnostics.csv','directional_vehicle_proxy_qualification.csv','expanded_arterial_segment_registry.csv','expanded_village_case_readiness.csv','shared_corridor_dependency_registry.csv','expansion_before_after_comparison.csv','unresolved_issue_registry.csv']:req((OUT/required).is_file(),'missing required '+required)
 nb=read(OUT/'ATER2B_Review.ipynb');codes=[c for c in nb['cells'] if c['cell_type']=='code'];req(all(c.get('execution_count') is not None for c in codes),'Notebook not executed');req(not any(o.get('output_type')=='error' for c in codes for o in c.get('outputs',[])),'Notebook saved error')
 diff=subprocess.check_output(['git','diff','--stat'],cwd=ROOT.parent,text=True);staged=subprocess.check_output(['git','diff','--cached','--stat'],cwd=ROOT.parent,text=True);req(not diff.strip() and not staged.strip(),'tracked Git changes');head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT.parent,text=True).strip();req(head=='84b9416a4ae2b84d8b90f79ef97f5d8835745360','HEAD changed')
 result=dict(completed=now(),status='PASS' if not errors else 'FAIL',checks=dict(checks),source_workbooks_independently_read=len(cache),errors=errors,mode_alerts=modealerts,git_HEAD=head,tracked_diff_empty=not diff.strip(),staged_diff_empty=not staged.strip(),progress=87,P21_STOP=True,interpretation='Independent source/arithmetical/geometry protection verification, not student acceptance, site truth or annual traffic qualification');save('independent_verification.json',result)
 ff=[]
 for f in sorted(OUT.rglob('*')):
  if f.is_file() and 'runtime' not in f.relative_to(OUT).parts and '__pycache__' not in f.relative_to(OUT).parts and f.name!='output_manifest.json':ff.append(dict(path=f.relative_to(OUT).as_posix(),bytes=f.stat().st_size,sha256=sha(f)))
 save('output_manifest.json',dict(scope='ATER-2B isolated new deliverables only; old expected seals unchanged',excludes=['runtime','__pycache__','output_manifest.json'],files=ff));print(json.dumps(result,ensure_ascii=False))
 if errors:raise SystemExit(1)
if __name__=='__main__':verify()
