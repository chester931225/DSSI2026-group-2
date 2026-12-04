# ATER-2D.2 derivative: local authorization path redacted; source remains sealed locally.
"""All12 metadata screen + fixed fair-budget station selection before numeric reads."""
from ater2c_common import *
import networkx as nx
# Metadata-based anchor order, frozen before detailed traffic values. Xinyi leads are
# explicit user requests; remaining anchors form adjacent core surface tests.
ANCHORS={
'信義路':['EI048','SI023','SI022','SI024','EI046','EI045','EI047','EI044'],
'南京東路':['EI021','EI022','EI023','EI024','EI025','EI026','EI020'],
'忠孝東路':['EI033','EI034','EI035','EI036','EI114','I010'],
'基隆路':['EI048','EI036','SI011','EI085','EI084','EI086','EI057'],
'敦化南路':['EI034','EI046','EI056','EI082','EI083'],
'復興南路':['EI033','EI040','EI045','EI055','EI112'],
'敦化北路':['EI006','EI015','EI024','EI081'],
'松江路':['EI021','EI073','EI074','NI034'],
'仁愛路':['EI040','EI041','EI039','EI038','SI006'],
'和平東路':['EI053','EI054','EI055','EI056','EI057','EI052'],
'忠孝西路':['EI027','EI028','EI029','I003','SI028'],
'民權東路':['EI002','EI004','EI005','EI006','EI007','NI034']}
def main():
 assert not (OUT/'central_corridor_expansion_protocol.json').exists()
 OUT.mkdir(parents=True,exist_ok=True);log('metadata_screen','START','All12 tasks, metadata only; no detailed traffic values read')
 (OUT/'student_authorization_ATER2C.txt').write_bytes(Path('LOCAL_AUTHORIZATION_INPUT.txt').read_bytes())
 pins={};priorpins=read(B/'screen_input_pins.json')
 for rel in priorpins:
  p=ROOT/rel;pins[rel]=dict(sha256=sha(p),bytes=p.stat().st_size)
 for name in ['corridor_candidate_ranking.csv','expanded_village_case_readiness.csv','expanded_arterial_segment_registry.csv','directional_vehicle_proxy_qualification.csv','shared_corridor_dependency_registry.csv','expanded_proxy_observation_comparisons.csv','expanded_proxy_paths.gpkg','output_manifest.json','independent_verification.json']:
  p=B/name;pins[str(p.relative_to(ROOT))]=dict(sha256=sha(p),bytes=p.stat().st_size)
 sites={r['site_proxy']:r for r in rows(A1/'survey_site_proxy_inventory.csv')};nodes=rows(A1/'original_node_candidate_inventory.csv');ns=collections.defaultdict(list)
 for n in nodes:ns[n['site_proxy']].append(n)
 roadrows=rows(A1/'road_inventory.csv');candidates=[];pairs=[];pool=rows(A2/'citywide_topology_continuity_screen.csv');survey={r['station_key']:r for r in rows(ACQ/'survey_station_inventory.csv')};vmap={r['village_id']:r for r in rows(B/'expanded_village_case_readiness.csv')};oldv={v for v,r in vmap.items() if r['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'}
 for batch,fam in TASKS:
  road=next(r for r in roadrows if r['version']=='plus_secondary8' and r['period']=='2024_2025_union' and r['road_family']==fam);ss=j(road['metadata_expanded_site_proxies']);pp=[r for r in pool if r['road_family']==fam];pairs.extend(dict(task_family=fam,**r) for r in pp)
  for s in ss:
   site=sites[s];nn=ns[s];available={};conflicts=[]
   for year in j(site['years']):
    recs=[survey[x] for x in j(site['source_records']) if survey[x]['calendar_year']==year];available[year]=dict(records=[r['station_key'] for r in recs],workbooks=[f for r in recs for f in j(r['saved_paths']) if f.endswith('.xlsx')],PDFs=[f for r in recs for f in j(r['saved_paths']) if f.endswith('.pdf')],HTMs=[f for r in recs for f in j(r['saved_paths']) if f.endswith('.htm')])
   code=s.split('|')[1];samecode=[r for r in sites.values() if r['category']==site['category'] and r['site_proxy'].split('|')[1]==code and r['site_proxy']!=s]
   if samecode:conflicts=[dict(other_site=r['site_proxy'],years=j(r['years'])) for r in samecode]
   linked=[p for p in pp if s in [p['site_a'],p['site_b']] and int(p['reconstructed_endpoint_shortest_routes'])>0];vids={v for n in nn for v in j(n['compatible_village_ids'])};classes=sorted({c for n in nn for c in j(n['local_family_classes']).get(fam,[])})
   core_members=[name for name,roads in CORES.items() if fam in roads]
   candidates.append(dict(task_family=fam,batch=batch,site_proxy=s,station_code=code,category=site['category'],original_station_names=j(site['original_names']),complete_OSM_names=j(road['original_full_names']) if 'original_full_names' in road else [],road_family=fam,city_family_classes=j(road['classes']),local_candidate_classes=classes,years=j(site['years']),source_records=j(site['source_records']),source_availability=available,original_node_ids=sorted({int(n['node_id']) for n in nn}),candidate_node_evidence=nn,candidate_villages=sorted(vids),new_candidate_villages=sorted(vids-oldv),candidate_districts=sorted({vmap[v]['district_name'] for v in vids if v in vmap}),same_code_different_name_conflicts=conflicts,topology_metadata_rows=len(linked),minimum_candidate_network_distance_m=min((float(p['min_network_distance_m']) for p in linked),default=None),maximum_candidate_network_distance_m=max((float(p['max_endpoint_shortest_distance_m']) for p in linked),default=None),core_area_task_membership=core_members,prior_G1_or_operational='CARRY_SOURCE_EVIDENCE_ONLY_LOOKUP_AFTER_FREEZE',detail_selected=False,selection_reason='NON_INTERSECTION_METADATA_ONLY' if site['category']!='intersections' else 'PENDING_FAIR_BUDGET',actual_counting_line_confirmed=None))
 # Fair allocation: first two distinct catalogue proxies per each12 task, then
 # round-robin fixed anchor order. All same-code cross-year name identities kept.
 selection=collections.OrderedDict();selected_by=collections.defaultdict(list);anchor_rank={f:{c:i for i,c in enumerate(ANCHORS[f])} for _,f in TASKS};eligible={}
 for batch,fam in TASKS:
  rr=[r for r in candidates if r['task_family']==fam and r['category']=='intersections' and r['station_code'] in ANCHORS[fam] and any(z['workbooks'] for z in r['source_availability'].values())]
  # NI0342024 success-family and2025松江 are distinct; match target family metadata,
  # never connect them by code. Longitude-free final tie: full exact proxy string.
  rr.sort(key=lambda r:(anchor_rank[fam][r['station_code']],r['site_proxy']));eligible[fam]=rr
 def add(r,reason):
  s=r['site_proxy'];fam=r['task_family'];extra=[]
  for y,a in r['source_availability'].items():
   if a['workbooks'] and s+'@@'+y not in selection:extra.append((y,a))
  if len(selection)+len(extra)>120:return False
  if s not in selected_by[fam]:selected_by[fam].append(s)
  for y,a in r['source_availability'].items():
   if not a['workbooks']:continue
   key=s+'@@'+y
   if key not in selection:
    records=a['records'];files=[f for rid in records for f in j(survey[rid]['saved_paths'])]
    selection[key]=dict(station_year_key=key,site_proxy=s,station_code=r['station_code'],category=r['category'],calendar_year=y,catalogue_records=records,source_files=files,corridors=[],first_batch=r['batch'],selection_reasons=[],conservative_detail_cost=1)
   if fam not in selection[key]['corridors']:selection[key]['corridors'].append(fam)
   selection[key]['selection_reasons'].append(reason)
  return True
 for _,fam in TASKS:
  count=0
  for r in eligible[fam]:
   if count>=2:break
   if add(r,'MINIMUM_TWO_TASK_ALLOCATION_BEFORE_OTHER_SPENDING'):count+=1
 for index in range(2,max(len(v) for v in eligible.values())):
  for _,fam in TASKS:
   if index<len(eligible[fam]):add(eligible[fam][index],'FROZEN_ROUND_ROBIN_CORE_TOPOLOGY_ANCHOR')
 for r in candidates:
  r['detail_selected']=r['site_proxy'] in selected_by[r['task_family']]
  r['selection_reason']='FROZEN_TASK_ANCHOR_NO_VALUE_BASED_REPLACEMENT' if r['detail_selected'] else 'METADATA_ONLY_OUTSIDE_FIXED_ANCHOR_OR_BUDGET; FULL_REASON_RETAINED'
  r['annual_site_proxy_key']='Exact normalized full station name + code + category; no code-only cross-year join'
 table('central_corridor_candidate_inventory.csv',candidates);table('central_corridor_topology_screen.csv',pairs);table('central_corridor_selection.csv',list(selection.values()))
 tasksel=[dict(batch=batch,corridor=f,site_proxies=selected_by[f],candidate_count=sum(r['task_family']==f for r in candidates),selected_station_years=[k for k,r in selection.items() if f in r['corridors']],is_existing_road_extension=f=='忠孝東路',anchor_order=ANCHORS[f]) for batch,f in TASKS];save('selected_corridors.json',tasksel)
 sources={}
 # Bind exact files and existing HTML-side resources; no downloads and missing PDF remains absent.
 for r in selection.values():
  for f in r['source_files']:
   p=ACQ/f
   if p.exists():sources[str(p.relative_to(ROOT))]=dict(sha256=sha(p),bytes=p.stat().st_size)
   if p.suffix=='.htm':
    for q in sorted(p.with_suffix('.files').glob('*')):
     if q.is_file():sources[str(q.relative_to(ROOT))]=dict(sha256=sha(q),bytes=q.stat().st_size)
 save('source_input_pins.json',dict(inputs=pins,selected_sources=sources,created=now(),expected_SHA_policy='Capture before this new detailed review; selected acquisition sources additionally checked against preexisting acquisition manifest in independent verifier, never replace old expected'))
 protocol=dict(task='ATER-2C',created=now(),all_tasks=tasksel,station_year_cap=120,planned_unique_station_years=len(selection),planned_workbooks=sum(f.endswith('.xlsx') for r in selection.values() for f in r['source_files']),selection_sha256=sha(OUT/'central_corridor_selection.csv'),candidate_inventory_sha256=sha(OUT/'central_corridor_candidate_inventory.csv'),topology_screen_sha256=sha(OUT/'central_corridor_topology_screen.csv'),input_pins_sha256=sha(OUT/'source_input_pins.json'),batch_order=['A','B','C'],budget_by_first_batch=collections.Counter(r['first_batch'] for r in selection.values()),all_twelve_protected_minimum='Allocate first two workbook-bearing catalogue sites for each task before round-robin additions; all planned sources frozen before A',selection_rule='Fixed metadata anchor chains from user requested Xinyi/eastward leads and intersection network identity; source values never used. Minimum two per task, then round-robin anchor position across all12. Both available years kept, same code different full-name identities separate. Full proxy Unicode tie; no failure replacements or extra stations.',count_policy='Conservatively charge each selected physical proxy-year once, including prior sources when reviewing a new arterial direction. Reuse exact parsed OOXML/native cells where SHA matches; no free new approach review. Old already-qualified path/metric carry-forward unchanged costs0.',stop_gate='After each batch, if >=75% of source workbooks structurally unreadable or >=75% of selected task roads lack any labelled native count evidence due the SAME common data problem, stop later detail, record specific uncompleted reasons for all12. Mere road-specific topology/parallel/cross-section failure does not cancel other designated tasks.',definitions={'Base6':BASE,'Expanded8':EXP,'Urban_surface_candidate':'Unchanged primary/secondary surface core only; trunk/link separately pending'},windows=[[420,540],[1020,1140]],common_core='All source-compatible endpoint candidate shortest routes retained. Only identical contiguous original directed edges common to all variants may be proxy span; no first/nearest/volume route selection. Adjacency considers compatible reviewed metric endpoints; unqualified intervening source retained.',local_PBF='Original full historical snapshot only, source metadata-derived selected corridor envelope; keep original tag/order, nodes and touching restrictions; diagnostics do not authorize named/link/class redefinition.',cores=CORES,core_scope='Named corridor and compatible village registry, not official commercial/core polygons; Xinyi additionally anchored source cross-streets/segments and nearby road topology, not whole信義區',ordinary_motorcycle='General-lane straight original機車 action only; separately labelled二段式 never added, no independent journey or unique vehicle claim',forbidden=['external download/API/payment/contact','accident Outcome/residuals/clustering or matching','models/MC/bootstrap/forecast/AADT/VKT/annual exposure/rates','old source/Dataset/PROJECT/Git/progress mutation','final village selection or automatic ATER3'],progress=87,P21_STOP=True)
 save('central_corridor_expansion_protocol.json',protocol);save('station_year_review_ledger.json',{});log('freeze','COMPLETE',dict(station_years=len(selection),workbooks=protocol['planned_workbooks'],budget_by_batch=dict(protocol['budget_by_first_batch']),traffic_values_read=0))
 print('Frozen',len(selection),'stationyears',protocol['planned_workbooks'],'books',protocol['budget_by_first_batch'])
 for r in tasksel:print(r['batch'],r['corridor'],len(r['selected_station_years']),[s.split('|')[1] for s in r['site_proxies']])
if __name__=='__main__':main()
