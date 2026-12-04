"""Lightweight citywide metadata/topology screen, preceding detailed traffic reads."""
from ater2_common import *
import itertools,networkx as nx
def main():
 assert not (OUT/'screening_complete.json').exists(),'Screen already complete'
 sources=[A1/x for x in ['road_inventory.csv','intersection_type_evidence_registry.csv','village_coverage_inventory.csv','original_node_candidate_inventory.csv','survey_site_proxy_inventory.csv','basic_direction_road_name_evidence.csv','existing_G1_operational_complexes.csv','selected_road_lines.gpkg','output_manifest.json','independent_verification.json']]
 sources +=[ACQ/'survey_station_inventory.csv',ACQ/'osm_name_match_candidates.csv',SEM/'output_manifest.json',P1/'pilot_output_manifest.json',ROOT/'data/temp/unit62b/regional_ways.jsonl',ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv',ROOT/'data/processed/taipei_dataset_b3.csv',ROOT/'PROJECT.md',ROOT/'finding/assets/taipei_final_temporal_inference_qualification/chapter7_batch3_checkpoint.json']
 sources +=[ROOT/('data/raw/G97_A_CAVLGE_P.'+ext) for ext in ['shp','shx','dbf','prj','cpg']]
 save('screening_input_pins.json',{str(p.relative_to(ROOT)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in sources})
 nodes=rows(A1/'original_node_candidate_inventory.csv');sites=rows(A1/'survey_site_proxy_inventory.csv');sn=collections.defaultdict(set)
 for n in nodes:sn[n['site_proxy']].add(int(n['node_id']))
 gm={r['site_proxy']:j(r['original_node_ids']) for r in rows(A1/'existing_G1_operational_complexes.csv')}
 inv=rows(A1/'road_inventory.csv');old={(r['version'],r['road_family']):r for r in inv if r['period']=='2024_2025_union'}
 ww,graphs_,xy,edges=graphs();print('Graphs',len(graphs_),len(edges),flush=True)
 ef=collections.defaultdict(list)
 for e in edges:ef[e['family']].append(e)
 out=[];pairs=[]
 for (ver,fam),G in sorted(graphs_.items()):
  ss=[s for s in sites if s['category'] in ['intersections','road_sections','roundabouts'] and fam in j(s['road_families'])]
  if not ss and fam not in PRIORITY and fam not in {x[1] for x in old}:continue
  ns=set(n[0] for n in G)
  compatible={s['site_proxy']:sorted(sn[s['site_proxy']]&ns) for s in ss}
  byyear={y:[s['site_proxy'] for s in ss if y in j(s['years'])] for y in ['2024','2025']}
  states=collections.defaultdict(list)
  for n in G:states[n[0]].append(n)
  for a,b in itertools.combinations([s for s in ss if compatible[s['site_proxy']]],2):
   aa=a['site_proxy'];bb=b['site_proxy'];dist=[];reachable=[]
   for start,end in [(aa,bb),(bb,aa)]:
    for u in compatible[start]:
     for state in states[u]:
      dd=nx.single_source_dijkstra_path_length(G,state,weight='length')
      for v in compatible[end]:
       for target in states[v]:
        if target in dd and dd[target]>0:dist.append(dd[target]);reachable.append([u,v,dd[target]])
   pairs.append(dict(version=ver,road_family=fam,site_a=aa,site_b=bb,common_years=sorted(set(j(a['years']))&set(j(b['years']))),candidate_endpoint_routes=len(dist),minimum_candidate_network_distance_m=min(dist) if dist else None,maximum_endpoint_shortest_distance_m=max(dist) if dist else None,reachable_endpoint_pairs=reachable,position_qualification='UNCONFIRMED_OR_PRIOR_OPERATIONAL_COMPLEX',reason='Distances are original directed same-family grade-state shortest paths, not selected survey sections; endpoint ambiguity retained'))
  e=ef[fam];cls=BASE if ver=='Base6' else EXP if ver=='Expanded8' else ['primary','secondary']
  ee=[x for x in e if x['fclass'] in cls and (ver!='Urban_surface_candidate' or x['grade']==('0','no','no'))]
  base=old.get(('base6',fam),{});exp=old.get(('plus_secondary8',fam),{})
  out.append(dict(version=ver,road_family=fam,full_names=sorted({x['name'] for x in ee}),local_OSM_classes=sorted({x['fclass'] for x in ee}),grade_signatures=sorted({x['grade'] for x in ee}),source_way_ids=sorted({x['way_id'] for x in ee}),weak_components=nx.number_weakly_connected_components(G),directed_nodes=G.number_of_nodes(),directed_edges=G.number_of_edges(),original_candidate_site_count=sum(bool(v) for v in compatible.values()),sites_2024=byyear['2024'],sites_2025=byyear['2025'],site_original_node_sets=compatible,prior_G1_complexes={s:gm[s] for s in compatible if s in gm},candidate_village_ids=sorted({v for s in ss for v in j(s['legacy_candidate_village_ids'])}),Base6_city_SHP_length_m=base.get('length_m'),Expanded8_city_SHP_length_m=exp.get('length_m'),grade_conflict_present=len({x['grade'] for x in e})>1,link_classes_present=sorted({x['fclass'] for x in e if x['fclass'].endswith('_link')}),urban_trunk_status='UNRESOLVED_NOT_ADMITTED' if any(x['fclass']=='trunk' for x in e) else 'NOT_APPLICABLE',confirmed_survey_cross_sections=None,qualified_flow_length_m=None))
 table('corridor_candidate_inventory.csv',out);table('citywide_candidate_network_pairs.csv',pairs)
 # Ways needing trunk/link review are explicit, rather than silently admitted as urban arterials.
 table('urban_trunk_link_review_queue.csv',[dict(road_family=f,way_id=w['way_id'],name=w['tags'].get('name'),tags=w['tags'],status='SURFACE_TRUNK_CANDIDATE_UNREVIEWED' if w['tags']['highway']=='trunk' and surface(w['tags']) else 'LINK_OR_GRADE_REVIEW_REQUIRED',urban_adopted=False) for f in sorted({r['road_family'] for r in out}) for w in ww.values() if family(w['tags'].get('name'))==f and (w['tags']['highway']=='trunk' or w['tags']['highway'].endswith('_link'))])
 save('screening_complete.json',dict(completed=now(),numeric_traffic_files_read=0,corridor_rows=len(out),candidate_pair_rows=len(pairs),priority_summary=[r for r in out if r['road_family'] in PRIORITY]))
 print('Screen complete',len(out),len(pairs),flush=True)
if __name__=='__main__':main()
