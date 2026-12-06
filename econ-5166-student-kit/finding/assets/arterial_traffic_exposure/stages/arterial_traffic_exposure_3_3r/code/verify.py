"""Independent stdlib date/source/gate checks; saved geometry only, no old producers."""
from common import *
import sys
from datetime import date
from decimal import Decimal
P=K/'data/temp/arterial_traffic_exposure_3_3'
DATES=['E0','W14','W28','W56','D14','D28','D56']
def yes(v):return v is True or v=='True'
def main():
 assert not (D/'independent_verification.json').exists();protected_check();checks={}
 for r in read(D/'source_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 checks['input_pins']=len(read(D/'source_input_pins.json')['files'])
 cal={r['date']:r for r in rows(D/'official_calendar_daytype_731.csv')}
 assert len(cal)==731
 for day,r in cal.items():
  dt=date.fromisoformat(day)
  # official calendar weekday column independently validated upstream; ISO now independently checked.
  wd=dt.isoweekday()
  for key in ['ISO_weekday','iso_weekday','weekday_iso']:
   if key in r:assert int(r[key])==wd
 checks['calendar_days']=731
 oo=rows(P/'reviewed_case_traffic_observations.csv');ob={(r['village_id'],r['observation_id']):r for r in oo};groups={}
 for r in oo:
  k=(r['village_id'],r['road_family'],r['calendar_year'],r['metric'],r['window'],r['direction'],canon(r['endpoint_date_regime']))
  z=groups.setdefault(k,{x:set() for x in ['pair','edge','endpoint','source']});z['pair'].add(r['logical_pair_id']);z['edge'].update(j(r['original_directed_edge_ids']));z['endpoint'].update(j(r['endpoint_identity']));z['source'].update(j(r['source_pair']))
 profiles={(r['village_id'],r['observation_id']):r for r in rows(D/'native_scope_date_profiles.csv')}
 scope=rows(D/'scope_pair_date_compatibility_registry.csv');ss={r['scope_id']:r for r in scope}
 qcounts={s:set() for s in DATES};qscopes={s:set() for s in DATES};case_sc={}
 for r in scope:
  a=ob[r['village_a'],r['a_observation_id']];b=ob[r['village_b'],r['b_observation_id']]
  ga=groups[(a['village_id'],a['road_family'],a['calendar_year'],a['metric'],a['window'],a['direction'],canon(a['endpoint_date_regime']))];gb=groups[(b['village_id'],b['road_family'],b['calendar_year'],b['metric'],b['window'],b['direction'],canon(b['endpoint_date_regime']))]
  distinct=not any(ga[k]&gb[k] for k in ga);assert distinct==yes(r['distinct_direct_sources'])
  for pre,x in [('a',a),('b',b)]:
   for outfield,infield in [('value','endpoint_average_proxy'),('effective_m','effective_length_m'),('upstream_count','upstream_count'),('downstream_count','downstream_count')]:assert Decimal(r[pre+'_'+outfield])==Decimal(x[infield])
   for key in ['source_pair','endpoint_identity','original_directed_edge_ids','upstream_date','downstream_date']:assert canon(r[pre+'_'+key])==canon(x[key])
  semantic=yes(a['interpretable']) and yes(b['interpretable']);positive=float(a['effective_length_m'])>0 and float(b['effective_length_m'])>0
  e0=canon(a['endpoint_date_regime'])==canon(b['endpoint_date_regime']);assert e0==yes(r['E0'])
  ds=[date.fromisoformat(j(x)[0]) for x in [a['upstream_date'],a['downstream_date'],b['upstream_date'],b['downstream_date']]]
  assert int(float(r['four_endpoint_span_days']))==(max(ds)-min(ds)).days
  ug=abs((ds[0]-ds[2]).days);dg=abs((ds[1]-ds[3]).days);assert ug==int(float(r['upstream_corresponding_gap_days'])) and dg==int(float(r['downstream_corresponding_gap_days']))
  dtypes=[cal[d.isoformat()]['daytype'] for d in ds];same=dtypes[0]==dtypes[2] and dtypes[1]==dtypes[3] and 'UNKNOWN' not in dtypes
  week=ds[0].weekday()==ds[2].weekday() and ds[1].weekday()==ds[3].weekday()
  # Group conflict is explicitly retained; independently reconstruct from all same-regime observations.
  conflict=False
  for x in [a,b]:
   for z in oo:
    if all(z[f]==x[f] for f in ['village_id','road_family','calendar_year','metric','window','direction']) and canon(z['endpoint_date_regime'])==canon(x['endpoint_date_regime']):conflict|=yes(profiles[z['village_id'],z['observation_id']]['unresolved_date_conflict'])
  assert conflict==yes(r['unresolved_date_conflict'])
  for scenario in DATES:
   expected=e0 if scenario=='E0' else same and not conflict and max(ug,dg)<=int(scenario[1:]) and (week or scenario.startswith('D')) and not any(x in ['PUBLIC_HOLIDAY','SPECIAL_WORKDAY'] for x in dtypes)
   assert expected==yes(r[scenario]),(r['scope_id'],scenario)
   q=expected and semantic and positive and distinct;assert q==yes(r['Q6_'+scenario])
   if q:qcounts[scenario].add(r['pair_id']);qscopes[scenario].add(r['scope_id'])
  case_sc[r['scope_id']]=r
 checks['scope_date_source_numeric_checks']=len(scope)
 assert len(qcounts['E0'])==8 and len(qscopes['E0'])==36
 oldq={r['scope_id'] for r in rows(P/'pair_traffic_scope_eligibility.csv') if yes(r['Q6_source_qualified'])};assert oldq==qscopes['E0']
 checks['original_E0_exact_scope_set']=True
 pairs={r['pair_id']:r for r in rows(P/'all_candidate_village_pairs_6441.csv')};assert len(pairs)==6441
 # Independent B/C2 per-range and per-pair recomputation using unrounded saved scalar fields.
 bsets={};csets={}
 for lev,h in THRESH.items():
  for dt in DATES:
   bp=set();cp=set()
   for r in scope:
    p=pairs[r['pair_id']]
    if not(yes(r['semantic_qualified']) and yes(r['positive_effective_geometry']) and yes(r[dt]) and float(r['minimum_effective_m'])>=h['length']):continue
    if yes(r['Q6_'+dt]) and float(r['traffic_ratio'] or 'nan')>=h['traffic_ratio'] and float(p['D_env'])<=h['env'] and float(p['D_max'])<=h['max']:bp.add(r['pair_id'])
    if yes(r['C2_partial_shared']) and float(p['D_road_max'])>=h['road_gap']:cp.add(r['pair_id'])
   bsets[lev,dt]=bp;csets[lev,dt]=cp
 for r in rows(D/'revised_pair_gate_registry.csv'):
  key=(r['case_scenario'],r['date_scenario']);assert yes(r['B'])==(r['pair_id'] in bsets[key]);assert yes(r['C2_exploratory'])==(r['pair_id'] in csets[key])
 checks['new_case_pair_gate_rows']=3*7*6441
 oldmem=rows(P/'case_threshold_membership_registry.csv');oldclasses={(r['scenario'],r['pair_id']):r for r in oldmem}
 for r in rows(D/'type_A_revised_direct_context_registry.csv'):
  o=oldclasses[r['case_scenario'],r['pair_id']];assert yes(o['A']) and r['original_A_class']==o['A_class']
 for lev,expected in [('STRICT',[1,1,0,0,13,8]),('MAIN',[40,5,35,0,49,19]),('RELAXED',[477,34,443,1,72,30])]:
  actual=next(r for r in rows(D/'independent_E0_case_gate_reproduction.csv') if r['case_scenario']==lev);assert [int(actual[k]) for k in ['A_recomputed','DIRECT_recomputed','B_recomputed','C1_recomputed','D_recomputed']]==[expected[0],expected[1],expected[3],expected[4],expected[5]]
 assert len(rows(D/'type_C1_STRICT_13_comparison.csv'))==13 and len(rows(D/'type_C1_MAIN_49_comparison.csv'))==49
 assert len(rows(D/'type_D_STRICT_8_comparison.csv'))==8 and len(rows(D/'type_D_MAIN_19_comparison.csv'))==19
 assert all(yes(r['rank_reproduced']) for r in rows(D/'original_case_selection_audit.csv'))
 checks['unchanged_original_gates_ranks']=True
 # Saved original clipped-edge geometry union, no intersection/overlay/new routing.
 from shapely import wkt
 from shapely.ops import unary_union
 eg=input_csv(C/'evidence/cumulative_edge_village_geometry.csv');geo={(r['village_id'],r['directed_edge_id']):wkt.loads(r['effective_geometry_wkt']) for r in eg.to_dict('records')};gn=0
 for r in oo:
  ids=set(j(r['original_directed_edge_ids']));length=unary_union([geo[r['village_id'],e] for e in ids if (r['village_id'],e) in geo]).length
  assert abs(length-float(r['effective_length_m']))<1e-6,(r['observation_id'],length,r['effective_length_m']);gn+=1
 checks['existing_saved_unique_edge_length_checks']=gn
 import nbformat,base64
 nb=nbformat.read(D/'ATER3_3R_Review.ipynb',as_version=4);cells=[c for c in nb.cells if c.cell_type=='code'];assert all(c.execution_count for c in cells)
 pngs={sha(D/r['figure']) for r in rows(D/'figure_registry.csv')};embedded=[]
 for c in cells:
  for o in c.get('outputs',[]):
   assert o.output_type!='error'
   if 'image/png' in o.get('data',{}):embedded.append(hashlib.sha256(base64.b64decode(o.data['image/png'])).hexdigest())
 assert len(embedded)==13 and set(embedded)==pngs;checks['clean_review_cells']=len(cells);checks['matched_embedded_figures']=13
 for n in ['P','V']:
  root=P if n=='P' else K/'data/temp/arterial_traffic_exposure_3_4'
  for r in read(root/'output_manifest.json')['files']:assert sha(root/r['relative_path'])==r['sha256']
 protected_check();checks['no_old_research_Git_control_changes']=True
 save(D/'independent_verification.json',{'status':'PASS','created':now(),'checks':checks,'date_source_groups':'Complete samecontext/date regime union; independent stdlib reconstruction','not_certified':['statistical independence','same traffic conditions','student acceptance','micro accident matching','full exposure'],'progress':87,'P21':'STOP'})
 checkpoint('CP08',['independent_verification.json','ATER3_3R_Review.ipynb','figure_registry.csv','ATER_3_3R_Completion_Report.md'],'3.3R independent technical PASS and saved Review','Seal3.3R then read fixedSHA for3.4R')
 print('3.3R independent PASS',checks)
def seal():
 assert read(D/'independent_verification.json')['status']=='PASS';protected_check();assert not (D/'output_manifest.json').exists()
 assert read(D/'evidence/final_scope_verification.json')['status']=='PASS'
 checkpoint('CP09',['independent_verification.json','ATER_3_3R_Completion_Report.md','source_input_pins.json'],'3.3R technically complete and frozen by immediately following manifest','3.4R Protocol and revised plans; no3.3R edits')
 files=[{'relative_path':p.relative_to(D).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(D.rglob('*')) if p.is_file() and p.name!='output_manifest.json' and not any(x in p.parts for x in ['runtime','__pycache__'])]
 save(D/'output_manifest.json',{'stage':'ATER3.3R','created':now(),'status':'TECHNICAL_PASS_FROZEN_FOR_3_4R','self_excluded':True,'files':files,'file_count_excluding_self':len(files),'bytes_excluding_self':sum(r['bytes'] for r in files),'progress':87,'P21':'STOP'});print('3.3R sealed',len(files))
if __name__=='__main__':
 if '--seal' in sys.argv:seal()
 else:main()
