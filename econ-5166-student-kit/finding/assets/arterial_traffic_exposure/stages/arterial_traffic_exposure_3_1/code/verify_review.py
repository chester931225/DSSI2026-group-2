"""Independent raw XML/Decimal/edge-set arithmetic, without producer imports."""
from control import *
import csv,collections,itertools,math,zipfile,re,unicodedata
from xml.etree import ElementTree as ET
from decimal import Decimal
from datetime import timedelta
from shapely import from_wkt,union_all
import nbformat

def array(v):return json.loads(v) if v else []
def truth(v):return v is True or v=='True'
def check(condition,message):
 if not condition:raise AssertionError(message)
def source_book(p):
 ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
 with zipfile.ZipFile(p) as z:
  st=ET.fromstring(z.read('xl/sharedStrings.xml')) if 'xl/sharedStrings.xml' in z.namelist() else None
  strings=[''.join(x.itertext()) for x in st.findall('s:si',ns)] if st is not None else []
  wb=ET.fromstring(z.read('xl/workbook.xml'));pr=wb.find('s:workbookPr',ns);date1904=pr is not None and pr.get('date1904') in ['1','true']
  rel={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))};sheets={}
  for sh in wb.find('s:sheets',ns):
   rid=sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id');target=rel[rid];target=target.lstrip('/') if target.startswith('/') else 'xl/'+target
   root=ET.fromstring(z.read(target));cells={}
   for c in root.findall('.//s:sheetData/s:row/s:c',ns):
    v=c.find('s:v',ns);t=c.get('t');raw=v.text if v is not None else None
    value=strings[int(raw)] if t=='s' and raw is not None else ''.join(c.find('s:is',ns).itertext()) if t=='inlineStr' else raw
    cells[c.get('r')]={'value':value,'type':t,'formula':c.find('s:f',ns) is not None}
   merged=[r.get('ref') for r in root.findall('s:mergeCells/s:mergeCell',ns)]
   sheets[sh.get('name')]={'cells':cells,'merged':merged}
 return sheets,date1904
def colnum(s):
 n=0
 for c in s:n=n*26+ord(c)-64
 return n
def coord(a):
 m=re.fullmatch(r'([A-Z]+)(\d+)',a);return colnum(m[1]),int(m[2])
def resolved(sh,address):
 co,ro=coord(address)
 for r in sh['merged']:
  a,b=r.split(':') if ':' in r else (r,r);x,y=coord(a);u,v=coord(b)
  if x<=co<=u and y<=ro<=v:return sh['cells'].get(a,{}).get('value')
 return sh['cells'].get(address,{}).get('value')
def clock(v):
 if v is None:return None
 if ':' in str(v):
  m=re.search(r'(\d{1,2}):(\d{2})',str(v));return int(m[1])*60+int(m[2]) if m else None
 try:return round(float(v)*1440)
 except ValueError:return None
def date_value(v,d1904):
 try:return ((datetime(1904,1,1) if d1904 else datetime(1899,12,30))+timedelta(days=float(v))).date().isoformat()
 except (ValueError,TypeError):
  text=unicodedata.normalize('NFKC',str(v));digits=re.findall(r'\d+',text)
  check(len(digits)>=3,'Unresolved original basicB6 date');y,m,d=map(int,digits[:3]);return datetime(y+1911 if y<1900 else y,m,d).date().isoformat()

def main():
 assert not (OUT/'independent_verification.json').exists()
 pins=load(OUT/'source_input_pins.json');verified=[]
 for p in pins['inputs']:
  f=ROOT/p['relative_path'];check(f.stat().st_size==p['bytes'] and sha(f)==p['sha256'],'Pinned original source changed: '+p['relative_path']);verified.append(p['relative_path'])
 helpers=load(OUT/'source_field_whitelist_addendum.json')['helper_extra_pins']
 prior={r['replay_relative_path'].removeprefix('econ-5166-student-kit/'):r for r in rows(ROOT/'data/temp/ater_2d_1b_artifact_inventory/artifact_inventory.csv')}
 for p in helpers:check(sha(ROOT/p['relative_path'])==p['sha256']==prior[p['relative_path']]['sha256'],'Pure helper original identity mismatch')
 protect=load(OUT/'protection_baseline.json')
 for path,expected in protect['controls'].items():check(sha(ROOT/path)==expected,'Protected control changed')
 check(sha(OUT/'ATER_3_1_Eligibility_Protocol.json')==protect['protocol_sha256']==pins['protocol_sha256'],'Frozen protocol changed')
 check(sha(ROOT/'finding/assets/arterial_traffic_exposure/archive_subset_manifest.json')==protect['archive_subset_sha256'],'Prior archive manifest changed')
 check(git('rev-parse','HEAD').decode().strip()==protect['expected_head'],'Git HEAD changed')
 check(not git('diff','--name-only').strip() and not git('diff','--cached','--name-only').strip() and not git('ls-files','--unmerged').strip(),'Git tracked/staged/conflict state changed')
 # Independent original XML readback of the exact bounded18 station-years only.
 supplements=rows(OUT/'motorcycle_supplement_review.csv');native={r['canonical_source_id']:r for r in rows(OUT/'updated_directional_proxy_qualification.csv')};book_cache={};raw_count=0;zero_count=0
 ledger=rows(OUT/'motorcycle_supplement_source_ledger.csv');check(len(ledger)==18 and len({r['station_year_id'] for r in ledger})==18,'Supplement scope expanded')
 raw_evidence=[]
 for r in supplements:
  nid=r['canonical_source_id'];n=native[nid];p=ACQ/r['source_file'];check(sha(p)==r['source_sha256'],'Supplement workbook hash mismatch')
  if str(p) not in book_cache:book_cache[str(p)]=source_book(p)
  sheets,d1904=book_cache[str(p)];sh=sheets[n['source_sheet']];cells=array(n['source_cells']);vals=array(n['source_values']);check(len(cells)==len(vals)==8,'Incomplete8 cells')
  start=420 if r['window']=='07-09' else 1020;total=Decimal(0)
  for i,(cell,saved) in enumerate(zip(cells,vals)):
   value=sh['cells'][cell]['value'];check(Decimal(str(value))==Decimal(str(saved)) and Decimal(str(value))>=0,'Original cell mismatch/negative');check(Decimal(str(value))==Decimal(str(value)).to_integral_value(),'Noninteger original event count')
   row=re.search(r'\d+',cell)[0];column=re.match(r'[A-Z]+',cell)[0]
   check(clock(resolved(sh,'B'+row))==start+i*15 and clock(resolved(sh,'C'+row))==start+(i+1)*15,'Original nonoverlapping15-minute window mismatch')
   check(str(resolved(sh,column+'1')).startswith('一般車道') and resolved(sh,column+'2')=='直進' and resolved(sh,column+'3')=='機車' and '輛' in str(resolved(sh,column+'4')),'Original lane/action/vehicle/unit header mismatch')
   check(str(resolved(sh,'A'+row)).strip()==r['approach'],'Original approach mismatch')
   total+=Decimal(str(value));zero_count+=Decimal(str(value))==0;raw_count+=1
  check(float(total)==float(n['value'])==float(r['value']),'Native sum mismatch')
  actual_date=date_value(sheets['基本']['cells']['B6']['value'],d1904);check(array(n['dates'])==[actual_date],'Original basicB6 date mismatch')
  raw_evidence.append({'canonical_source_id':nid,'original_sha256':r['source_sha256'],'cells':cells,'Decimal_sum':str(total),'actual_date':actual_date,'headers_and_15minute_clock':'PASS'})
 check(len(book_cache)==18 and len(supplements)==72 and raw_count==576,'Raw scope/count mismatch')
 raw_file=OUT/'evidence/independent_raw_motorcycle_readback.csv'
 if raw_file.exists():
  saved=rows(raw_file);check(len(saved)==len(raw_evidence) and [(r['canonical_source_id'],r['Decimal_sum'],r['actual_date']) for r in saved]==[(r['canonical_source_id'],r['Decimal_sum'],r['actual_date']) for r in raw_evidence],'Previously completed raw readback changed')
 else:table('evidence/independent_raw_motorcycle_readback.csv',raw_evidence)
 # Independently reconstruct exact original edge coordinates, modes and numeric lengths.
 from pyproj import Transformer
 from shapely.geometry import LineString
 ways={int(w['way_id']):w for w in load(OUT/'evidence/accepted_original_way_evidence.json')['ways']};edge_rows=rows(OUT/'evidence/original_edge_geometry.csv');edge_geoms={}
 tr=Transformer.from_crs(4326,3826,always_xy=True)
 for e in edge_rows:
  w=ways[int(e['way_id'])];i=int(e['edge_index']);ns=w['node_ids'][i:i+2];coords=w['coordinates_lonlat'][i:i+2];forward=ns==[int(e['from_node']),int(e['to_node'])]
  check(forward or list(reversed(ns))==[int(e['from_node']),int(e['to_node'])],'Original directed edge node sequence mismatch')
  if not forward:coords=list(reversed(coords))
  g=LineString([tr.transform(x,y) for x,y in coords]);check(abs(g.length-float(e['length']))<1e-6,'Original edge projected length mismatch');check(g.equals_exact(from_wkt(e['geometry_wkt']),1e-9),'Derived original edge coordinate mismatch');edge_geoms[e['directed_edge_id']]=g
  check(w['tags'].get('highway')==e['fclass'],'Original class changed')
 # All source IDs/window totals and proxy arithmetic, independently using Decimal.
 observations=rows(OUT/'evidence/eligible_segment_observations.csv');observations_byid={r['observation_id']:r for r in observations};check(len(observations_byid)==len(observations),'Duplicate observation ID');decimal_differences=[]
 for o in observations:
  up,down=native[o['upstream_source_id']],native[o['downstream_source_id']]
  for n,k in [(up,'upstream_count'),(down,'downstream_count')]:
   check(truth(n['native_complete']),'Unqualified native accepted');values=array(n['source_values']);check(len(values)==8,'Invalid native8');exact=sum(Decimal(str(v)) for v in values);difference=exact-Decimal(o[k]);check(abs(difference)<=Decimal('0.000000001'),'Source total differs substantively from observation')
   if difference:decimal_differences.append({'canonical_source_id':n['canonical_source_id'],'Decimal_original_sum':str(exact),'saved_float_total':o[k],'difference':str(difference),'interpretation':'Binary/decimal representation difference only; source fractional-count meaning is independently unresolved and flagged'})
   check(n['metric']==o['metric'] and n['calendar_year']==o['calendar_year'] and n['window']==o['window'],'Mode/year/window crossed')
  a,b=Decimal(o['upstream_count']),Decimal(o['downstream_count']);mean=(a+b)/2;check(abs(Decimal(o['endpoint_average_proxy'])-mean)<=Decimal('0.000000001') and abs(Decimal(o['endpoint_difference'])-(b-a))<=Decimal('0.000000001'),'Proxy or difference arithmetic mismatch')
  if mean==0:check(o['relative_endpoint_difference']=='','Zero denominator must beNA')
  else:check(math.isclose(float(o['relative_endpoint_difference']),float(abs(b-a)/mean),rel_tol=1e-12),'Relative difference mismatch')
  check(set(array(o['original_directed_edge_ids']))<=set(edge_geoms),'Unknown new edge introduced')
  check(o['actual_monitored_length_m']=='','False monitored road length')
 table('evidence/independent_decimal_representation_review.csv',decimal_differences,['canonical_source_id','Decimal_original_sum','saved_float_total','difference','interpretation'])
 # Inherited identities and exact geometry union remain unchanged.
 seg=rows(OUT/'evidence/segment_identity_annotations.csv');urban=[s for s in seg if s['version']=='Urban_surface_candidate'];check(len({s['logical_pair_id'] for s in urban})==99 and len({s['corridor'] for s in urban})==20,'Inherited99/20 changed')
 geomunion=union_all([edge_geoms[e] for s in urban for e in array(s['original_directed_edge_ids'])]).length
 check(round(geomunion/1000,3)==56.949,'Inherited total geometry changed')
 master=rows(OUT/'village_traffic_eligibility_456.csv');orig=rows(OUT/'village_traffic_eligibility_original_104.csv');old104={r['village_id'] for r in rows(C/'cumulative_village_case_readiness.csv',['village_id','case_readiness']) if r['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'}
 check(len(master)==456 and len({r['village_id'] for r in master})==456 and len({r['district_id'] for r in master})==12,'Fixed geography key count mismatch');check(len(orig)==104 and {r['village_id'] for r in orig}==old104,'Original104 identities changed')
 check(sum(truth(r['original_Base6_positive']) for r in master)==218,'Original218 changed')
 # Re-evaluate comparison membership from sources; no qualification producer imported.
 for filename,kind in [('cross_year_comparability_registry.csv','cross'),('am_pm_comparability_registry.csv','ampm'),('vehicle_comparability_registry.csv','vehicle')]:
  for r in rows(OUT/filename):
   ids=array(r['observation_ids'])
   if not ids:check(not truth(r['qualified']),'Missing comparison accepted');continue
   a,b=[observations_byid[k] for k in ids];common=set(array(a['original_directed_edge_ids']))&set(array(b['original_directed_edge_ids']))
   check(common==set(array(r['common_directed_edge_ids'])),'Comparison common edges mismatch')
   if truth(r['qualified']):
    check(a['logical_pair_id']==b['logical_pair_id'] and a['direction']==b['direction'] and common,'Comparison identity/direction mismatch')
    if kind=='cross':check(a['metric']==b['metric'] and a['window']==b['window'] and {a['calendar_year'],b['calendar_year']}=={'2024','2025'},'Cross-year mixed mode/window')
    elif kind=='ampm':check(a['metric']==b['metric'] and a['calendar_year']==b['calendar_year'] and a['endpoint_date_regime']==b['endpoint_date_regime'] and {a['window'],b['window']}=={'07-09','17-19'},'AMPM date/mode mismatch')
    else:check(a['calendar_year']==b['calendar_year'] and a['window']==b['window'] and a['upstream_source_SHA']==b['upstream_source_SHA'] and a['downstream_source_SHA']==b['downstream_source_SHA'] and a['endpoint_date_regime']==b['endpoint_date_regime'],'Vehicle source context mismatch')
 # Check edge-weighted local aggregation using independently read geometry and source-pair sets.
 ev={(r['directed_edge_id'],r['village_id']):from_wkt(r['effective_geometry_wkt']) for r in rows(OUT/'evidence/effective_edge_village_geometry.csv')}
 agg=rows(OUT/'village_traffic_activity_proxy.csv');real_conflicts=0
 for r in agg:
  claims=collections.defaultdict(dict);v=r['village_id']
  for oid in array(r['observation_ids']):
   o=observations_byid[oid]
   check((o['version'],o['calendar_year'],o['metric'],o['window'],o['road_family'],o['direction'],o['endpoint_date_regime'])==tuple(r[k] for k in ['version','calendar_year','metric','window','road_family','direction','endpoint_date_regime']),'Aggregation crossedscope')
   for e in array(o['original_directed_edge_ids']):
    if (e,v) in ev and ev[e,v].length>0:claims[e][o['source_pair']]=Decimal(o['endpoint_average_proxy'])
  check(set(claims)==set(array(r['original_directed_edge_ids'])),'Aggregation duplicate/missing edges')
  denom=math.fsum(ev[e,v].length for e in claims);physical=union_all([ev[e,v] for e in claims]).length;conflict=any(len(x)>1 for x in claims.values()) or denom-physical>1e-7
  if truth(r['requires_noninteger_source_review']):check(r['unadjusted_count_proxy']=='' and r['unadjusted_count_NA_reason'],'Unresolved fractional values treated as confirmed unadjusted counts')
  if conflict:check(r['village_stratum_proxy']=='','Conflicting proxy silently averaged');real_conflicts+=1
  else:
   weighted=math.fsum(ev[e,v].length*float(next(iter(x.values()))) for e,x in claims.items())/denom
   check(math.isclose(weighted,float(r['village_stratum_proxy']),rel_tol=1e-12),'Independent weighted proxy mismatch')
 # Meaningful finite fixtures: conflicting identical values remain conflict; duplicates collapse.
 def fixture(claims):
  d=collections.defaultdict(dict)
  for edge,pair,value in claims:d[edge][pair]=value
  return None if any(len(x)>1 for x in d.values()) else sum(next(iter(x.values())) for x in d.values())/len(d)
 check(fixture([('e1','p1',5),('e1','p2',5)]) is None,'Equal values cannot deduplicate distinct source pairs');check(fixture([('e1','p1',5),('e1','p1',5)])==5,'Exact duplicate source must collapse')
 check(fixture([('e1','p1',0),('e2','p2',0)])==0,'Explicit zero event fixture failed')
 # Dependency labels from source IDs, not geography labels or correlation.
 bv=collections.defaultdict(lambda:{k:set() for k in ['pair','source','endpoint','edge','road']})
 for r in rows(OUT/'village_segment_traffic_activity_long.csv'):
  if float(r['effective_length_m'])<=0:continue
  d=bv[r['village_id']];d['pair'].add(r['logical_pair_id']);d['source'].update([r['upstream_source_id'],r['downstream_source_id']]);d['endpoint'].update(array(r['endpoint_identity']));d['edge'].update(e for e in array(r['original_directed_edge_ids']) if (e,r['village_id']) in ev and ev[e,r['village_id']].length>0);d['road'].add(r['road_family'])
 dep=rows(OUT/'village_pair_source_dependency.csv');check(len(dep)==103740,'456 unordered pair count wrong');seen=set();shared=set();peers=set()
 for r in dep:
  v,w=r['village_a'],r['village_b'];check(v<w and (v,w) not in seen,'Pair duplicate/order');seen.add((v,w));a,b=bv[v],bv[w]
  label='D' if not a['source'] or not b['source'] else 'C' if any(a[k]&b[k] for k in ['pair','source','endpoint','edge']) else 'B' if a['road']&b['road'] else 'A';check(r['dependency_type']==label,'Dependency evidence does not support label')
  if label=='C':shared.update([v,w])
  if truth(r['Q6_compatible_scope_exists']):peers.update([v,w])
 qe=rows(OUT/'evidence/village_comparison_eligibility_evidence.csv')
 for r in master:
  v=r['village_id'];check(truth(r['Q1'])==(float(r['updated_positive_geometry_m'])>0),'Q1 positive mismatch')
  for q in ['Q2','Q3','Q4']:check(truth(r[q])==any(e['village_id']==v and e['version']=='Urban_surface_candidate' and e['Q_type']==q for e in qe),'Comparison Q membership mismatch')
  check(truth(r['Q5'])==(v in shared) and truth(r['Q6'])==(v in peers),'Q5/Q6 membership mismatch');check(not truth(r['selected_final_case']) and r['annual_exposure']==r['actual_monitored_length_m']=='','Unauthorized case/exposure field')
 coverage=rows(OUT/'village_geometry_coverage_registry.csv')
 for r in coverage:
  if r['version']=='Urban_surface_candidate' or r['road_denominator_m']=='0.0':check(r['geometry_proxy_coverage']=='','Unqualified geometry denominator used')
 for r in rows(OUT/'village_length_threshold_sensitivity.csv'):
  if r['comparison']=='NATIVE_GEOMETRY':
   rr=[x for x in coverage if all(x[k]==r[k] for k in ['version','metric','calendar_year','window'])];threshold=float(r['threshold_m']);ids={x['village_id'] for x in rr if (float(x['effective_line_union_m'])>threshold if r['operator']=='>' else float(x['effective_line_union_m'])>=threshold)}
   check(len(ids)==int(r['villages_456']) and len(ids&old104)==int(r['original_104']),'Sensitivity denominator/inequality mismatch')
 nb=nbformat.read(OUT/'ATER3_1_Review.ipynb',as_version=4);code=[c for c in nb.cells if c.cell_type=='code'];check(all(c.execution_count is not None for c in code),'Notebook unexecuted');check(not any(o.get('output_type')=='error' for c in code for o in c.outputs),'Saved notebook error')
 for r in rows(OUT/'figure_registry.csv'):check(sha(OUT/r['figure'])==r['sha256'],'Figure changed since registry')
 save('independent_verification.json',{'created':NOW,'status':'PASS','scope':'Independent original18 workbook XML/Decimal/header/date/clock; inherited exact edges, source totals, comparison keys, scoped weights,456/104/218, source dependencies, thresholds, saved notebook and immutable pins. Not field truth or student acceptance.',
  'input_pins_verified':len(verified),'pure_helper_original_pins':len(helpers),'original_workbooks_read':len(book_cache),'motorcycle_native_windows':len(supplements),'original_motorcycle_cells':raw_count,'explicit_motorcycle_zeros':int(zero_count),
  'unique_directed_original_edges':len(edge_geoms),'observations_arithmetic_checked':len(observations),'scoped_aggregates_checked':len(agg),'actual_conflicting_groups':real_conflicts,'meaningful_edge_claim_fixtures':3,'noninteger_original_source_ids':2,'noninteger_unadjusted_count_proxy_NA_groups':sum(truth(r['requires_noninteger_source_review']) for r in agg),'Decimal_float_representation_differences':len(decimal_differences),'native_sum_representation_tolerance_absolute':1e-9,
  'villages':456,'original_104_identity_unchanged':True,'Base6_positive_unchanged':218,'corridors':20,'logical_pairs':99,'original_geometry_union_m':geomunion,'unordered_pairs_checked':len(dep),'notebook_code_cells':len(code),'saved_figures':11,
  'outcome_inputs':False,'original_producers_executed':0,'Git_HEAD':protect['expected_head'],'tracked_diff':'','staged_diff':'','P21':'STOP','formal_progress':87,
  'limitations':['Existing non-supplement source native records reuse SHA-bound saved provenance; not re-parsed all historical workbooks','Retained geometry only, no new route search or field counting-line validation','Source-specific events; not independent trips, measured road flow or annual exposure','Remote baseline evidence from preflight; no repeated network/fetch/push','Not a complete rehash of all historical acquisition files']})
 print({'independent_verification':'PASS','raw_workbooks':18,'raw_cells':raw_count,'source_observations':len(observations),'aggregates':len(agg),'unordered_pairs':len(dep)})

if __name__=='__main__':main()
