"""Bounded future-work options from existing metadata. No pilot execution."""
from common import *
import collections,itertools

def table_once(name,rr):
 if (O/name).exists():
  import io
  fields=list(dict.fromkeys(k for r in rr for k in r));b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=fields,lineterminator='\n');w.writeheader()
  for r in rr:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict,tuple)) else '' if isinstance(v,float) and not math.isfinite(v) else v for k,v in r.items()})
  assert (O/name).read_bytes()==b.getvalue().encode('utf-8-sig'),'Completed metadata changed'
 else:table(name,rr)

def main():
 assert not (O/'evidence/options_complete.json').exists()
 env={r['village_id']:r for r in localrows(O/'environment_whitelist_456.csv')};nodes=source(A1/'original_node_candidate_inventory.csv');by=collections.defaultdict(list)
 for n in nodes:by[n['site_proxy']].append(n)
 cross=source(A1/'catalogue_record_site_crosswalk.csv');cat=source(Q/'survey_station_inventory.csv');cr={r['station_key']:r for r in cat};catalog=collections.defaultdict(list)
 for r in cross:catalog[r['site_proxy']].append(r)
 ledger=localrows(O/'prior_station_year_detail_review_ledger.csv');reviewed={(r['site_proxy'],r['calendar_year']) for r in ledger}
 def villages(site,f):return {v for n in by[site] if f in arr(n['matched_road_families']) for v in arr(n['compatible_village_ids']) if v in env}
 def sites_district(site,f,d):return any(env[v]['district_name']==d for v in villages(site,f))
 relevant=[]
 for r in source(A2/'citywide_topology_continuity_screen.csv'):
  if r['version']!='Urban_surface_candidate' or num(r['reconstructed_endpoint_shortest_routes'])<=0:continue
  f=r['road_family'];a,b=r['site_a'],r['site_b']
  for d in PRIORITY:
   ina,inb=sites_district(a,f,d),sites_district(b,f,d)
   if not (ina or inb):continue
   relevant.append({'road_family':f,'priority_district':d,'site_a':a,'site_b':b,'both_endpoint_Node_candidates_in_district':ina and inb,'one_or_both_Node_candidates_in_district':True,'common_years':r['common_years'],
    'unused_site_years':[[s,y] for y in arr(r['common_years']) for s in [a,b] if (s,y) not in reviewed],
    'saved_candidate_routes':r['reconstructed_endpoint_shortest_routes'],'min_network_m':r['min_network_distance_m'],'max_endpoint_distance_m':r['max_endpoint_shortest_distance_m'],
    'candidate_village_ids':sorted(villages(a,f)|villages(b,f)),'no_new_route_or_qualification':True})
 table_once('district_specific_saved_endpoint_pairs.csv',relevant)
 # Exact missing-year metadata on already qualified core/priority corridors.
 obs=source(P/'village_segment_traffic_activity_long.csv');dedup={r['observation_id']:r for r in obs if r['version']=='Urban_surface_candidate'};ss={r['site_proxy'] for r in cross}
 # Endpoints are explicitly saved inside observation_id's original logical string only in legacy formats;
 # recover exact site/approach from canonical source metadata in the inherited row endpoint identities.
 missing=[];seen=set()
 for r in dedup.values():
  if r['road_family'] not in ['信義路','基隆路','南港路']:continue
  sites=[x.rsplit('|',1)[0] for x in arr(r['endpoint_identity'])];target='2025' if r['calendar_year']=='2024' else '2024';key=(r['logical_pair_id'],target)
  if key in seen:continue
  seen.add(key)
  same=[x for x in dedup.values() if x['logical_pair_id']==r['logical_pair_id'] and x['calendar_year']==target and x['metric']==r['metric'] and x['window']==r['window']]
  if same:continue
  available={s:[x for x in catalog[s] if x['calendar_year']==target] for s in sites}
  missing.append({'road_family':r['road_family'],'existing_qualified_year':r['calendar_year'],'missing_comparator_year':target,'logical_directed_pair':r['logical_pair_id'],'exact_endpoint_sites':sites,
   'target_year_catalogue_records':{s:[x['station_key'] for x in xx] for s,xx in available.items()},'both_same_proxy_records_available':all(available.values()),
   'future_review_site_year_keys':[[s,target] for s in sites],'previously_detailed_any_scope':[[s,target] for s in sites if (s,target) in reviewed],
   'metadata_only':'Source name/year availability does not verify same counting line, direction, class, date/window or cross-year definition. No new Q2 award.'})
 table_once('existing_qualified_corridor_missing_year_metadata.csv',missing)
 # Same-date4-cut pattern is only a preferred planning pattern, not a new Q6 definition.
 roadinv=[r for r in source(A1/'road_inventory.csv') if r['version']=='plus_secondary8' and r['period']=='2024_2025_union'];same_date=[]
 for road in roadinv:
  f=road['road_family'];groups=collections.defaultdict(set)
  for s in arr(road['metadata_expanded_site_proxies']):
   for x in catalog[s]:
    if x['category'] not in ['intersections','roundabouts']:continue
    for date in arr(cr[x['station_key']]['dates']):groups[x['calendar_year'],date].add(s)
  for (year,date),sites in groups.items():
   if len(sites)<4 or not any((s,year) not in reviewed for s in sites):continue
   ds=sorted({env[v]['district_name'] for s in sites for v in villages(s,f)})
   same_date.append({'road_family':f,'calendar_year':year,'exact_saved_date':date,'catalogue_sites':sorted(sites),'site_count':len(sites),'unused_site_years':[[s,year] for s in sorted(sites) if (s,year) not in reviewed],
    'original_Node_candidate_districts':ds,'priority_districts':sorted(set(ds)&set(PRIORITY)),'Q6_gate_changed':False,'limitation':'Four same-date metadata cuts are a planning pattern only; distinct approaches, nonoverlapping routes, source scope and exact windows remain unqualified. Original Q6 also permits identical ordered mixed-date regimes.'})
 table_once('same_date_multicut_metadata_candidates.csv',same_date)
 # Transparent bounded illustrative packages: selected metadata endpoints, not a new pilot/sample freeze.
 packages=[]
 def add_pair(option,kind,f,d,why,years=None,alternative=False):
  rr=[r for r in relevant if r['road_family']==f and r['priority_district']==d and yes(r['both_endpoint_Node_candidates_in_district'])]
  if alternative:rr=[r for r in localrows(O/'distinct_saved_alternative_endpoint_candidates.csv') if r['road_family']==f]
  if not rr:
   packages.append({'option_id':option,'plan_family':kind,'road_family':f,'priority_or_core_gap':d,'proposal_status':'NO_DISTRICT_SPECIFIC_REACHABLE_PAIR_IN_SAVED_SCREEN','research_problem':why,'proposed_site_years':[],'unique_site_year_cost':None,'new_or_re_review_cost':'Unknown; no endpoint pair asserted','guaranteed_qualified_gain':None,'execute_now':False});return
  def score(r):
   ys=arr(r['common_years']);unused=arr(r.get('unused_site_years','')) or arr(r.get('unused_site_years_present_in_years',''));return (-len(ys),-len(unused),r['site_a'],r['site_b'])
  chosen=sorted(rr,key=score)[0];ys=years or arr(chosen['common_years']);keys=sorted({(s,y) for s in [chosen['site_a'],chosen['site_b']] for y in ys})
  vids=sorted(villages(chosen['site_a'],f)|villages(chosen['site_b'],f));ranges={x:{'min':min([num(env[v][x]) for v in vids],default=math.nan),'max':max([num(env[v][x]) for v in vids],default=math.nan)} for x in ['RD','MR','population_density','area_km2']}
  packages.append({'option_id':option,'plan_family':kind,'road_family':f,'priority_or_core_gap':d,'proposal_status':'ILLUSTRATIVE_BOUNDED_METADATA_PACKAGE_NOT_EXECUTION_AUTHORIZATION','research_problem':why,
   'proposed_endpoint_sites':[chosen['site_a'],chosen['site_b']],'proposed_years':ys,'proposed_site_years':keys,'unique_site_year_cost':len(keys),'previously_detailed_years_requiring_scope_review':sum(k in reviewed for k in keys),'never_detailed_station_years':sum(k not in reviewed for k in keys),
   'saved_topology_evidence':chosen,'existing_Node_candidate_village_ids':vids,'metadata_village_environment_ranges':ranges,'expected_improvement':'Possible limited local geography/environment or comparator evidence only; number and identity of future qualified villages remainNA',
   'limitations':'Original node candidates, mode/grade, direction/cutline, count labels, exact dates/windows and common edges all require future bounded review. No new source acquisition allowed or promised.',
   'work_cost':'Count each unique site-year, including re-review; no invented work-hours. Freeze actual choices and stopping budget only after student authorization.','guaranteed_qualified_gain':None,'execute_now':False})
 add_pair('B1','B','內湖路','內湖區','Address an entire district with0 candidates and test a different local urban environment')
 add_pair('B2','B','興隆路','文山區','Address an entire district with0 candidates; assess lower-density/larger-area metadata potential')
 add_pair('B3_OPTIONAL','B','和平西路','萬華區','Improve low geographic inclusion without pretending it solves lowRD/higharea tails')
 add_pair('B4_OPTIONAL','B','延平北路','士林區','Small northern-district metadata test, not wholesale city representation')
 add_pair('C_RENAI','C','仁愛路','仁愛既有失敗之外','Bounded test of a saved endpoint pair distinct from prior failures; no claim of a repaired route',alternative=True)
 # Missing-year exact sources: preserve both successful and unavailable attempts, no replacement claim.
 for f,label in [('信義路','C_XINYI'),('南港路','C_NANGANG')]:
  rr=[r for r in missing if r['road_family']==f];available=[r for r in rr if r['both_same_proxy_records_available']]
  chosen=sorted(available,key=lambda r:(r['missing_comparator_year'],r['logical_directed_pair']))[:1]
  keys=sorted({tuple(x) for r in chosen for x in r['future_review_site_year_keys']})
  packages.append({'option_id':label,'plan_family':'C','road_family':f,'priority_or_core_gap':'Core cross-year' if f=='信義路' else '南港區跨年','proposal_status':'POSSIBLE_MISSING_YEAR_METADATA_REVIEW' if chosen else 'EXACT_MATCHING_YEAR_RECORDS_NOT_ESTABLISHED',
   'research_problem':'Review missing year of existing qualified direction pair; no new road added','proposed_site_years':keys,'unique_site_year_cost':len(keys) if chosen else None,'saved_topology_evidence':chosen,'guaranteed_qualified_gain':None,'limitations':'Existing same-name/year records are not confirmed same field cutline or compatible native window. No new Q2 award now.','execute_now':False})
 dn=localrows(O/'dunhua_north_existing_mode_barriers.csv');q6possible=[r for r in same_date if arr(r['priority_districts'])]
 packages.append({'option_id':'C_DUNHUA_SMALL','plan_family':'C','road_family':'敦化北路','priority_or_core_gap':'民生敦化北小型車','proposal_status':'TOPOLOGY_MODE_BLOCK_BEFORE_ANY_ADDITIONAL_COUNT_PARSE','research_problem':'Determine whether an existing alternate original-carriageway candidate can support motorcars','proposed_site_years':[],'unique_site_year_cost':0,'saved_topology_evidence':{'existing_prohibited_or_uncertain_small_rows':len(dn)},'future_conditional_cap_site_years':4,'limitations':'Do not retry prohibited retained motorcycle edges or claim more XLSX parsing fixes motorcar access; future original-way alternative review would require authorization.','guaranteed_qualified_gain':None,'execute_now':False})
 packages.append({'option_id':'C_Q6','plan_family':'C','road_family':'Existing date-aligned metadata groups','priority_or_core_gap':'Q6','proposal_status':'METADATA_STOP_GATE_FIRST','research_problem':'Seek source-distinct compatible comparators outside current2core road patterns','proposed_site_years':[],'unique_site_year_cost':0,'future_conditional_cap_site_years':4,'saved_topology_evidence':q6possible,'limitations':'Metadata multicut date pattern does not guarantee original Q6, environmental similarity or independence. If no precise metadata set passes, stop without spending raw-review budget.','guaranteed_qualified_gain':None,'execute_now':False})
 table('targeted_reinforcement_options.csv',packages)
 matrix=[
  {'strategy':'A','decision':'SUFFICIENT_FOR_FINITE_URBAN_CASES_WITH_SCOPE_LIMITS','research_problem':'Describe already qualified urban corridors/limitations; original104 provides diversity for some questions','geographic_or_environment_gain':'None; keep0InnerHu/Wenshan and lowRD/higharea/range gaps explicit','existing_evidence':'104cases,77cross-year,102two-mode;8both-original Q6villagepairs but6logical comparator pairs only','road_and_station_years':'No additional roads;0newreview station-years','cost_unique_site_years':0,'cannot_guarantee':'Whole-city representativeness, independent matched cases or balanced geography','worth_executing':'Yes if scope explicitly remains sampled urban corridors; ATER3.2 still requires authorization','execute_now':False},
  {'strategy':'B','decision':'RECOMMENDED_IF_GEOGRAPHIC_DIVERSITY_IS_NEEDED','research_problem':'Target two zero-candidate districts, not maximize village count','geographic_or_environment_gain':'Possible InnerHu/Wenshan and metadata lower-density/larger-area variation; no guaranteed gap closure','existing_evidence':'District-specific saved endpoint candidates and exact available years; seeB1/B2','road_and_station_years':'Illustrative InnerHuRoad+XinglongRoad2endpoint sets; cost recorded in package rows, possible re-review included','cost_unique_site_years':sum(int(p['unique_site_year_cost']) for p in packages if p['option_id'] in ['B1','B2'] and p['unique_site_year_cost'] is not None),'cannot_guarantee':'Native definition, route/mode/common-date legality, qualified new village count or recovery of verylowRD/highMR tails','worth_executing':'Conditional preferred finite option after student accepts the objective and separately freezes choices/budget','execute_now':False},
  {'strategy':'C','decision':'TARGET_COMPARISON_SPECIFIC_GAPS_ONLY','research_problem':'Existing-road missing year, source-distinct Q6 or limited mode recovery','geographic_or_environment_gain':'May improve comparison types rather than geographic spread','existing_evidence':'Same-proxy missing-year records, alternateRenai endpoints, explicitDunhua mode barriers and exact-date multicut metadata','road_and_station_years':'C_XINYI/C_NANGANG/C_RENAI alternatives; Q6 andDunhua metadata gates before<=4station-year proposals; not automatic cumulative authorization','cost_unique_site_years':'Package-specific, overlaps and re-review must be deduplicated in future freeze','cannot_guarantee':'Exact date/source/cutline/mode equivalence or additional originalQ6; Q5/Q6neverindependence','worth_executing':'Yes only for a named downstream comparison; do not try all subplans by default','execute_now':False},
  {'strategy':'D','decision':'NOT_RECOMMENDED_AS_NEXT_STEP','research_problem':'Citywide/lowdensity mountain/verylarge-area representativeness needs a redesigned source/sampling scope','geographic_or_environment_gain':'Potential broader coverage, not demonstrated by current metadata','existing_evidence':'57villages below candidateRDmin,24above candidateareaMax; geographic zeros and purposive/date/source dependence','road_and_station_years':'Not frozen or costed; requires a separate feasibility/sampling design, not arbitrary many roads','cost_unique_site_years':'Unknown; no invented hours or implied unlimited budget','cannot_guarantee':'Even all current public stations may not cover missing dates or environment tails; wider parsing cannot manufacture representative sampling','worth_executing':'Only if research objective changes to a target requiring these unsupported domains; not justified solely by morevillages','execute_now':False}]
 table('reinforcement_decision_matrix.csv',matrix)
 save('evidence/options_complete.json',{'created':NOW,'district_specific_saved_pair_rows':len(relevant),'missing_year_metadata_rows':len(missing),'same_date_multicut_groups':len(same_date),'bounded_option_packages':len(packages),'selected_for_execution':0,'road_qualification_or_original_Q_changes':0})
 print(load(O/'evidence/options_complete.json'))

if __name__=='__main__':main()
