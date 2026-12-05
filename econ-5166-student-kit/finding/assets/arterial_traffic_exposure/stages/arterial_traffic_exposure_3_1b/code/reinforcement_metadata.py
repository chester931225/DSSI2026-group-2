"""Reuse saved metadata only. Proposed roads/station-years never become qualified."""
from common import *
import collections,itertools

def main():
 assert not (O/'evidence/reinforcement_metadata_complete.json').exists()
 env={r['village_id']:r for r in localrows(O/'environment_whitelist_456.csv')};cross=source(A1/'catalogue_record_site_crosswalk.csv');catalog={r['station_key']:r for r in source(Q/'survey_station_inventory.csv')}
 nodes=source(A1/'original_node_candidate_inventory.csv');ranking={r['road_family']:r for r in source(B/'corridor_candidate_ranking.csv')};continuity=source(A2/'citywide_topology_continuity_screen.csv');corr=source(A2/'corridor_candidate_inventory.csv');candidatesC=source(C/'central_corridor_candidate_inventory.csv')
 oldroads=set();reviewed=collections.defaultdict(set);reviewedkey=set();ledger=[]
 for stage,p in [('ATER2',A2/'corridor_pilot_selection.csv'),('ATER2B',B/'corridor_expansion_selection.csv'),('ATER2C',C/'central_corridor_selection.csv')]:
  for r in source(p):
   site,year=r['site_proxy'],r['calendar_year'];roads=[r['corridor']] if stage=='ATER2' else arr(r['corridors']);oldroads.update(roads);reviewed[(site,year)].update(roads);reviewedkey.add((site,year));ledger.append({'stage':stage,'site_proxy':site,'calendar_year':year,'reviewed_corridor_scopes':roads})
 selectedTV=[r for r in source(K/'data/temp/traffic_volume_pilot_1/pilot_sample_selection.csv') if yes(r['selected'])];tvkeys={x for r in selectedTV for x in arr(r['station_keys'])}
 for r in cross:
  if r['station_key'] in tvkeys:reviewedkey.add((r['site_proxy'],r['calendar_year']));ledger.append({'stage':'TVP1','site_proxy':r['site_proxy'],'calendar_year':r['calendar_year'],'reviewed_corridor_scopes':'Native source/site review; no inferred new corridor directional qualification'})
 table('prior_station_year_detail_review_ledger.csv',ledger)
 catby=collections.defaultdict(list)
 for r in cross:
  if r['category'] in ['intersections','roundabouts','road_sections']:catby[r['site_proxy']].append(r)
 nodeby=collections.defaultdict(list)
 for r in nodes:nodeby[r['site_proxy']].append(r)
 roadinv=[r for r in source(A1/'road_inventory.csv') if r['version']=='plus_secondary8' and r['period']=='2024_2025_union']
 graphby=collections.defaultdict(list)
 for r in continuity:
  if r['version']=='Urban_surface_candidate':graphby[r['road_family']].append(r)
 # Regional candidates retain separate city/SHP and local Node semantics.
 output=[];station_registry=[];all_family_records=[]
 for road in roadinv:
  f=road['road_family'];sites=sorted({s for s in arr(road['metadata_expanded_site_proxies']) if s in catby});rank=ranking.get(f,{})
  actualnode={s:[n for n in nodeby[s] if f in arr(n['matched_road_families'])] for s in sites}
  nodevillages={v for ns in actualnode.values() for n in ns for v in arr(n['compatible_village_ids'])};priorvillages=set(arr(rank.get('potential_villages','')));vv={v for v in nodevillages|priorvillages if v in env}
  potential_districts=sorted({env[v]['district_name'] for v in vv});target_districts=sorted(set(potential_districts)&set(PRIORITY))
  newkeys=sorted({(s,x['calendar_year']) for s in sites for x in catby[s] if (s,x['calendar_year']) not in reviewedkey});years=collections.defaultdict(set)
  for s,y in newkeys:years[y].add(s)
  route=graphby[f];reachable=[r for r in route if num(r['reconstructed_endpoint_shortest_routes'])>0];unreviewedroutes=[]
  for r in reachable:
   ys=[y for y in arr(r['common_years']) if (r['site_a'],y) in newkeys or (r['site_b'],y) in newkeys]
   if ys:unreviewedroutes.append((r,ys))
  all_family_records.append({'road_family':f,'previous_detail_family':f in oldroads,'candidate_site_count':len(sites),'unused_station_years':len(newkeys),'potential_districts':potential_districts,'priority_districts':target_districts,'existing_reachable_topology_rows':len(reachable),'existing_reachable_rows_with_unused_years':len(unreviewedroutes),'prior_exclusion_or_defer_reason':rank.get('exclusion_or_defer_reason',''),'already_qualified_by_this_audit':False})
  if not target_districts and f not in ['信義路','敦化北路','仁愛路']:continue
  candidateyears=[{'site_proxy':s,'calendar_year':y,'site_year_previously_detailed':False} for s,y in newkeys]
  for d in target_districts or ['SPECIAL_CORE_GAP']:
   dvids=sorted(v for v in vv if d=='SPECIAL_CORE_GAP' or env[v]['district_name']==d);uncovered=[v for v in dvids if not yes(env[v]['original_104'])]
   ns=[n for nlist in actualnode.values() for n in nlist if set(arr(n['compatible_village_ids']))&set(dvids)];localclasses=sorted({c for n in ns for c in arr(n['local_family_classes']).get(f,[])})
   intervals={feature:{'min':min([num(env[v][feature]) for v in dvids if math.isfinite(num(env[v][feature]))],default=math.nan),'max':max([num(env[v][feature]) for v in dvids if math.isfinite(num(env[v][feature]))],default=math.nan)} for feature in ['RD','MR','JF','population_density','elderly_ratio','area_km2']}
   status='UNREVIEWED_FAMILY_METADATA_CANDIDATE' if f not in oldroads else 'PREVIOUS_FAMILY_WITH_UNUSED_YEAR_OR_DIRECTION_SCOPE'
   if not newkeys:status='PREVIOUS_DETAIL_REVIEW_OR_RECOVERY_ONLY; NOT_UNREVIEWED_STATIONS'
   output.append({'road_family':f,'priority_district':d,'road_detail_status':status,'city_OSM_classes':road['classes'],'local_Node_family_classes':localclasses,
    'catalogue_vehicle_site_count':len(sites),'saved_Node_candidate_sites':sum(bool(x) for x in actualnode.values()),'original_Node_ids':sorted({n['node_id'] for n in ns}),
    'candidate_village_ids':dvids,'outside_original104_candidate_village_ids':uncovered,'candidate_geography_evidence':'Original Node compatible villages + prior ranking potential-village metadata, not confirmed survey positions or future qualified segments',
    'potential_environment_ranges_of_metadata_villages':intervals,'unused_station_year_count':len(newkeys),'unused_site_years':candidateyears,'unused_sites_by_year':{y:sorted(ss) for y,ss in years.items()},
    'prior_preliminary_rank':rank.get('preliminary_rank',''),'prior_exclusion_or_defer_reason':rank.get('exclusion_or_defer_reason',''),
    'saved_reachable_topology_rows':len(reachable),'saved_reachable_rows_with_unused_station_years':len(unreviewedroutes),
    'topology_pair_evidence':[{'site_a':r['site_a'],'site_b':r['site_b'],'common_years':ys,'min_candidate_network_m':r['min_network_distance_m'],'max_candidate_network_m':r['max_endpoint_shortest_distance_m']} for r,ys in unreviewedroutes],
    'grade_or_position_uncertainty':sorted({n['uncertainty_reason'] or n['candidate_type'] for n in ns}),
    'bounded_future_cost_unit':'Unique chosen site-years, including any old-site new-direction/recovery re-review; future sample must be separately frozen','qualified_new_villages':None,'qualified_new_routes':None,'reviewed_now':False})
  for site in sites:
   for x in catby[site]:
    raw=catalog[x['station_key']];station_registry.append({'road_family':f,'site_proxy':site,'station_key':x['station_key'],'calendar_year':x['calendar_year'],'category':x['category'],'exact_station_name':x['station_name_raw'],'saved_paths':raw['saved_paths'],'dates':raw['dates'],'weekdays':raw['weekdays'],'existing_direction_labels':raw['basic_direction_labels'],'previously_detailed_any_scope':(site,x['calendar_year']) in reviewedkey,'reviewed_corridor_scopes':sorted(reviewed[(site,x['calendar_year'])]),'candidate_Node_ids':[n['node_id'] for n in actualnode[site]],'coordinate_status':raw['survey_coordinates_status'],'downloaded_primary_files':raw['downloaded_primary_files'],'failed_primary_files':raw['failed_primary_files'],'new_numeric_values_read':False})
 table('unreviewed_road_reinforcement_candidates.csv',output);table('reinforcement_station_year_metadata.csv',station_registry);table('all_existing_road_metadata_screen.csv',all_family_records)
 # Special gaps use exact existing failures and unused endpoints; no new path search.
 failed=source(C/'central_corridor_failure_registry.csv');special=[];alternatives=[]
 for f in ['信義路','敦化北路','仁愛路']:
  ff=[r for r in failed if r['corridor']==f and r['version']=='Urban_surface_candidate'];byreason=collections.Counter((r['calendar_year'],r['metric'],r['reason']) for r in ff)
  for (year,metric,reason),n in sorted(byreason.items()):special.append({'road_family':f,'record_type':'SAVED_FAILURE_REASON','calendar_year':year,'vehicle':metric,'saved_versioned_failure_rows':n,'evidence':reason,'not_independent_failure_count':True})
  candidates=[r for r in candidatesC if r['road_family']==f];unselected=[r for r in candidates if not yes(r['detail_selected'])]
  for r in unselected:
   special.append({'road_family':f,'record_type':'EXISTING_UNSELECTED_SITE','site_proxy':r['site_proxy'],'years':r['years'],'candidate_villages':r['candidate_villages'],'candidate_districts':r['candidate_districts'],'original_node_ids':r['original_node_ids'],'evidence':r['selection_reason'],'new_qualification':False})
  failed_endpoint_pairs={tuple(sorted([r['upstream_site'],r['downstream_site']])) for r in ff}
  for r in graphby[f]:
   pair=tuple(sorted([r['site_a'],r['site_b']]))
   if num(r['reconstructed_endpoint_shortest_routes'])>0 and pair not in failed_endpoint_pairs:
    available=[y for y in arr(r['common_years']) if (r['site_a'],y) not in reviewedkey or (r['site_b'],y) not in reviewedkey]
    alternatives.append({'road_family':f,'site_a':r['site_a'],'site_b':r['site_b'],'common_years':r['common_years'],'unused_site_years_present_in_years':available,'same_as_recorded_failed_endpoint_pair':False,'saved_candidate_route_count':r['reconstructed_endpoint_shortest_routes'],'min_candidate_network_m':r['min_network_distance_m'],'max_candidate_network_m':r['max_endpoint_shortest_distance_m'],'definition':'Different saved endpoint pair only; route variants/common core, modes, cutline, dates and native fields unreviewed. Not a recovered qualified route.'})
 table('special_core_gap_metadata_audit.csv',special);table('distinct_saved_alternative_endpoint_candidates.csv',alternatives,['road_family','site_a','site_b','common_years','unused_site_years_present_in_years','same_as_recorded_failed_endpoint_pair','saved_candidate_route_count','min_candidate_network_m','max_candidate_network_m','definition'])
 modes=source(C/'restriction_and_mode_validation.csv');alerts=[]
 for r in modes:
  if '敦化北路' in r['original_path_id'] and r['metric']==SMALL and (yes(r['prohibited']) or yes(r['uncertain'])):
   alerts.append(r)
 table('dunhua_north_existing_mode_barriers.csv',alerts,['original_path_id','calendar_year','window','metric','restriction_evidence','mode_node_alerts','prohibited','uncertain'])
 save('evidence/reinforcement_metadata_complete.json',{'created':NOW,'existing_families_screened':len(all_family_records),'road_district_candidate_rows':len(output),'exact_station_year_metadata_rows':len(station_registry),'existing_detailed_unique_site_years':len(reviewedkey),'distinct_special_endpoint_candidates':len(alternatives),'new_XLSX_reads':0,'new_route_searches':0,'new_GIS_overlays':0,'new_qualifications':0})
 print(load(O/'evidence/reinforcement_metadata_complete.json'))

if __name__=='__main__':main()
