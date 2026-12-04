"""Rerank all202 saved Expanded8 names using metadata/topology, no traffic counts."""
from ater2b_common import *
import networkx as nx
def main():
 if (OUT/'screen_complete.json').exists():
  assert '--metadata-revision' in __import__('sys').argv
  save('evidence/initial_common_two_year_screen.json',read(OUT/'screen_complete.json'))
 pins=[A1/x for x in ['road_inventory.csv','intersection_type_evidence_registry.csv','original_node_candidate_inventory.csv','survey_site_proxy_inventory.csv','output_manifest.json']]
 pins +=[A2/x for x in ['corridor_candidate_inventory.csv','citywide_topology_continuity_screen.csv','citywide_topology_node_annotations.csv','village_case_readiness.csv','directional_traffic_qualification.csv','arterial_segment_registry.csv','segment_reconstruction_feasibility.csv','pilot_candidate_paths.gpkg','segment_village_length_registry.csv','output_manifest.json','independent_verification.json']]
 pins +=[ACQ/'survey_station_inventory.csv',ACQ/'audit_output_manifest.json',P1/'pilot_output_manifest.json',SEM/'output_manifest.json',ROOT/'data/temp/unit62b/regional_ways.jsonl',ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv',ROOT/'data/processed/taipei_dataset_b3.csv',ROOT/'PROJECT.md',ROOT/'finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_checkpoint.json',ROOT/'data/raw/osm/2025-01-01/taiwan-250101.osm.pbf']
 pins +=[ROOT/('data/raw/G97_A_CAVLGE_P.'+ext) for ext in ['shp','dbf','shx','cpg','prj']]
 save('screen_input_pins.json',{str(p.relative_to(ROOT)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in pins})
 site={r['site_proxy']:r for r in rows(A1/'survey_site_proxy_inventory.csv')};nodes=rows(A1/'original_node_candidate_inventory.csv');old=rows(A2/'village_case_readiness.csv');basev={r['village_id'] for r in old if r['case_readiness']=='LIMITED_NATIVE_PROXY_CASE_CANDIDATE'};vmap={r['village_id']:r for r in old};based={'大安區','大同區'}
 annotations={int(r['original_node_id']):r for r in rows(A2/'citywide_topology_node_annotations.csv')}
 source=rows(A2/'corridor_candidate_inventory.csv');core={r['road_family'] for r in source if r['version']=='Urban_surface_candidate' and r['in_city_selected_SHP_network']=='True'}
 pairs=collections.defaultdict(list)
 for r in rows(A2/'citywide_topology_continuity_screen.csv'):
  if r['version']=='Urban_surface_candidate' and int(r['reconstructed_endpoint_shortest_routes'])>0 and float(r['regional_path_outside_fixed_city_length_max_m'] or '1e9')<=1e-6:pairs[r['road_family']].append(r)
 node_sets=collections.defaultdict(set)
 for n in nodes:node_sets[n['site_proxy']].add(int(n['node_id']))
 ranked=[];triples=[]
 for road in sorted({r['road_family'] for r in source if r['version']=='Expanded8' and r['in_city_selected_SHP_network']=='True'}):
  g=nx.Graph();pairmap={}
  for r in pairs[road]:
   if site[r['site_a']]['category']!='intersections' or site[r['site_b']]['category']!='intersections':continue
   if not set(j(r['common_years'])):continue
   g.add_edge(r['site_a'],r['site_b']);pairmap[frozenset([r['site_a'],r['site_b']])]=r
  common=[s for s in g if set(j(site[s]['years']))=={'2024','2025'}];best=None
  options=set()
  for year in ['2024','2025']:
   available=[s for s in g if year in j(site[s]['years'])]
   for count in [3,2]:options.update(itertools.combinations(sorted(available),count))
  for combo in options:
   # Two renamed/renumbered catalogue proxies sharing original intersection Nodes
   # cannot be counted as two independent candidate cross-sections.
   if any(node_sets[a]&node_sets[b] for a,b in itertools.combinations(combo,2)):continue
   shared_years=sorted(set.intersection(*(set(j(site[s]['years'])) for s in combo)))
   if not shared_years:continue
   sub=g.subgraph(combo).copy()
   for a,b in list(sub.edges):
    if not set(j(pairmap[frozenset([a,b])]['common_years']))&set(shared_years):sub.remove_edge(a,b)
   if not nx.is_connected(sub):continue
   pp=[pairmap[frozenset([a,b])] for a,b in sub.edges];vids={v for r in pp for n in j(r['original_node_union_on_candidate_shortest_routes']) for v in j(annotations.get(n,{}).get('compatible_fixed_village_ids','[]'))}
   districts={vmap[v]['district_name'] for v in vids if v in vmap};novel=vids-basev
   # Count local ordinary-node support, while retaining all Node candidates for later review.
   ordinary=sum(n['candidate_type']=='ordinary_topological_junction' and not n['uncertainty_reason'] for n in nodes if n['site_proxy'] in combo and road in j(n['local_family_classes']))
   distance=max(float(r['max_endpoint_shortest_distance_m']) for r in pp)
   score=(len(combo),len(shared_years),len(districts-based),len(novel),ordinary,-distance)
   candidate=dict(road_family=road,site_proxies=list(combo),shared_years=shared_years,potential_villages=sorted(vids),potential_districts=sorted(districts),new_potential_villages=sorted(novel),new_potential_districts=sorted(districts-based),ordinary_node_support=ordinary,candidate_max_network_span_m=distance,score=list(score))
   if best is None or score>tuple(best['score']) or (score==tuple(best['score']) and combo<tuple(best['site_proxies'])):best=candidate
  reason='ALREADY_ATER2_PILOT_RECOVERY_SEPARATE' if road in OLD else 'LINK_GRADE_OR_NON_CORE_NOT_ADMITTED' if road not in core else 'NO_TWO_COMMON_YEAR_CONNECTED_SURFACE_SITE_CANDIDATES' if best is None else ''
  if best:triples.append(best)
  rr=next(r for r in source if r['version']=='Expanded8' and r['road_family']==road)
  ranked.append(dict(road_family=road,full_city_names=j(rr['city_full_names']),city_local_classes=j(rr['city_local_OSM_classes']),Expanded8_city_name_length_m=rr['city_name_line_union_length_m'],priority_requested=road in PRIORITY,common_two_year_connected_sites=len(common),selected_shared_years=best['shared_years'] if best else [],best_site_proxies=best['site_proxies'] if best else [],best_site_count=len(best['site_proxies']) if best else 0,new_potential_districts=best['new_potential_districts'] if best else [],new_potential_village_count=len(best['new_potential_villages']) if best else 0,potential_villages=best['potential_villages'] if best else [],ordinary_node_support=best['ordinary_node_support'] if best else 0,candidate_span_m=best['candidate_max_network_span_m'] if best else None,eligible_for_fixed_expansion=not reason,exclusion_or_defer_reason=reason or 'ELIGIBLE_PENDING_FIXED_BUDGET_SELECTION'))
  if road not in OLD and best and not reason:print(road,'sites',len(best['site_proxies']),'newdistricts',best['new_potential_districts'],'newvillages',len(best['new_potential_villages']),[s.split('|')[1] for s in best['site_proxies']],flush=True)
 # Explicit fixed citywide sorting; Zhongshan first if eligible, then metadata novelty and structural support.
 ranked.sort(key=lambda r:(not r['eligible_for_fixed_expansion'],r['road_family']!='中山北路',-r['best_site_count'],-len(r['new_potential_districts']),-r['new_potential_village_count'],-int(r['priority_requested']),-r['ordinary_node_support'],float(r['candidate_span_m'] or 1e30),r['road_family']))
 for i,r in enumerate(ranked,1):r['preliminary_rank']=i
 table('corridor_candidate_ranking.csv',ranked);save('candidate_triple_options.json',triples)
 # Entire46 original section records remain metadata-only until source selection is frozen.
 sec=[r for r in rows(ACQ/'survey_station_inventory.csv') if r['category']=='road_sections'];assert len(sec)==46
 table('road_section_metadata_screen.csv',[{k:r[k] for k in ['station_key','calendar_year','physical_station_code','station_name_raw','dates','basic_direction_labels','saved_paths']} for r in sec])
 # Preserve all19 Roosevelt catalogue+basic proxies, without asserting distinct physical sites.
 ro=next(r for r in rows(A1/'road_inventory.csv') if r['version']=='base6' and r['period']=='2024_2025_union' and r['road_family']=='羅斯福路')
 allrosites=j(ro['metadata_expanded_site_proxies']);rosites=[s for s in allrosites if site[s]['category']!='pedestrians']
 table('roosevelt_pedestrian_metadata_only.csv',[site[s] for s in allrosites if site[s]['category']=='pedestrians'])
 table('roosevelt_all_proxy_identity_screen.csv',[dict(site_proxy=s,**{k:site[s][k] for k in ['category','original_names','source_records','years','road_families']},candidate_original_nodes=[int(n['node_id']) for n in nodes if n['site_proxy']==s],distinct_physical_site_confirmed=None,overlap_warning='Proxy keys retain same-code/different-name and possible same-site renumbering; no19-independent-sites assumption') for s in rosites])
 save('screen_complete.json',dict(completed=now(),candidate_road_families=len(ranked),eligible_candidates=sum(r['eligible_for_fixed_expansion'] for r in ranked),section_records=len(sec),roosevelt_proxies=len(rosites),traffic_numeric_files_read=0,criteria='Connected common-year surface metadata; no traffic amounts, accident Outcome or residuals',preliminary_ranking_sha256=sha(OUT/'corridor_candidate_ranking.csv')))
 print(read(OUT/'screen_complete.json'))
if __name__=='__main__':main()
