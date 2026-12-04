"""Complete city-name denominator and topology-only continuity diagnostics."""
from ater2_common import *
import networkx as nx,geopandas as gp,shapely as sh
def main():
 assert not (OUT/'city_metadata_complete.json').exists()
 current=rows(OUT/'corridor_candidate_inventory.csv')
 table('evidence/preselection_corridor_candidate_inventory.csv',current)
 roads=gp.read_file(A1/'selected_road_lines.gpkg');surf=(roads.layer.astype(float)==0)&roads.bridge.eq('F')&roads.tunnel.eq('F')
 allsites=rows(A1/'survey_site_proxy_inventory.csv');basics=rows(A1/'basic_direction_road_name_evidence.csv');noderows=rows(A1/'original_node_candidate_inventory.csv');by_node=collections.defaultdict(set)
 for r in noderows:by_node[int(r['node_id'])].add(r['site_proxy'])
 for ver,cls in [('Base6',BASE),('Expanded8',EXP),('Urban_surface_candidate',['primary','secondary'])]:
  rr=roads.loc[roads.fclass.isin(cls)]
  if ver=='Urban_surface_candidate':rr=rr.loc[surf.loc[rr.index]]
  fs=sorted(set(rr.family)-{''})
  missing=set(fs)-{r['road_family'] for r in current if r['version']==ver}
  for fam in sorted(missing):
   current.append(dict(version=ver,road_family=fam,full_names=[],local_OSM_classes=[],grade_signatures=[],source_way_ids=[],weak_components=None,directed_nodes=None,directed_edges=None,original_candidate_site_count=None,sites_2024=[],sites_2025=[],site_original_node_sets={},prior_G1_complexes={},candidate_village_ids=[],Base6_city_SHP_length_m=None,Expanded8_city_SHP_length_m=None,grade_conflict_present=None,link_classes_present=[],urban_trunk_status='NOT_REVIEWED',confirmed_survey_cross_sections=None,qualified_flow_length_m=None,graph_identity_status='NO_EXACT_SAVED_PBF_NAME_GRAPH; SHP name retained, no alias invented'))
  for r in current:
   if r['version']!=ver:continue
   g=rr.loc[rr.family==r['road_family']];r['in_city_selected_SHP_network']=not g.empty;r['city_full_names']=sorted(set(g.name_original));r['city_local_OSM_classes']=sorted(set(g.fclass));r['city_name_line_union_length_m']=union(g.geometry).length
   r['screen_graph_scope']='REGIONAL_CACHE_METADATA_CANDIDATE_ONLY; city name/length denominator separate; Pilot routes checked individually'
   fam=r['road_family'];ss=[s for s in allsites if s['category']!='pedestrians' and (fam in j(s['road_families']) or any(b['site_proxy']==s['site_proxy'] and b['road_family']==fam for b in basics))]
   r['catalogue_and_basic_sites_2024']=[s['site_proxy'] for s in ss if '2024' in j(s['years'])];r['catalogue_and_basic_sites_2025']=[s['site_proxy'] for s in ss if '2025' in j(s['years'])]
 table('corridor_candidate_inventory.csv',current)
 ww,graphs_,xy,edges=graphs();possible={n[0] for G in graphs_.values() for n in G};diag={}
 with (ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   if int(r['node_id']) in possible:diag[int(r['node_id'])]=r
 bd,vg,tree,shared=geodata();city=sh.union_all(vg)
 out=[]
 for ix,r in enumerate(rows(OUT/'citywide_candidate_network_pairs.csv')):
  G=graphs_[(r['version'],r['road_family'])];states=collections.defaultdict(list)
  for n in G:states[n[0]].append(n)
  allids=set();junctions=[];unobserved=[];extra=set();outside=[];recon=0
  for a,b,d in j(r['reachable_endpoint_pairs']):
   for u in states[a]:
    for v in states[b]:
     try:route=nx.shortest_path(G,u,v,weight='length')
     except nx.NetworkXNoPath:continue
     length=sum(G[x][y]['length'] for x,y in zip(route,route[1:]))
     if abs(length-d)>1e-7:continue
     ids=[n[0] for n in route];allids.update(ids)
     jj=[n for n in ids[1:-1] if int(diag.get(n,{}).get('physical_branch_count','0'))>=3]
     junctions.append(len(jj));unobserved.append(len([n for n in jj if n not in by_node]));extra.update(s for n in jj for s in by_node[n] if s not in [r['site_a'],r['site_b']]);outside.append(sh.LineString([xy[n] for n in ids]).difference(city).length);recon+=1
  out.append(dict(version=r['version'],road_family=r['road_family'],site_a=r['site_a'],site_b=r['site_b'],common_years=j(r['common_years']),reconstructed_endpoint_shortest_routes=recon,min_network_distance_m=r['minimum_candidate_network_distance_m'] or None,max_endpoint_shortest_distance_m=r['maximum_endpoint_shortest_distance_m'] or None,intermediate_junction_count_min=min(junctions) if junctions else None,intermediate_junction_count_max=max(junctions) if junctions else None,no_catalogue_candidate_junction_count_min=min(unobserved) if unobserved else None,no_catalogue_candidate_junction_count_max=max(unobserved) if unobserved else None,other_unreviewed_survey_candidates=sorted(extra),original_node_union_on_candidate_shortest_routes=sorted(allids),regional_path_outside_fixed_city_length_max_m=max(outside) if outside else None,position_or_direction_qualification='UNREVIEWED_METADATA_ONLY',flow_values_parsed=0,note='All reachable saved endpoint-pair shortest routes are topology candidates; not all possible network paths. No confirmed counting lines; regional outside-city portions flagged, never promoted to Pilot eligibility.'))
  if ix%500==0:print('Topology screen refinement',ix,flush=True)
 table('citywide_topology_continuity_screen.csv',out)
 # Exact administrative clipping residual is retained without geometry snapping.
 paths=gp.read_file(OUT/'pilot_candidate_paths.gpkg')
 table('pilot_path_fixed_city_clipping_audit.csv',[dict(segment_id=r.segment_id,original_path_length_m=r.geometry.length,within_fixed_city_line_length_m=union([r.geometry.intersection(city)]).length,outside_fixed_city_line_length_m=union([r.geometry.difference(city)]).length,whole_line_covered_by_city=r.geometry.covered_by(city),policy='Preserve raw arithmetic residual; no snap/grid, no virtual connection and no village assignment to uncovered part.') for _,r in paths.iterrows()])
 save('city_metadata_complete.json',dict(completed=now(),city_families={v:sum(r['version']==v and r['in_city_selected_SHP_network'] for r in current) for v in ['Base6','Expanded8','Urban_surface_candidate']},SHP_name_no_exact_PBF_graph=[r['road_family'] for r in current if r.get('graph_identity_status')],topology_pair_rows=len(out),new_traffic_numeric_files_read=0,frozen_Pilot_selection_changed=False))
 print(read(OUT/'city_metadata_complete.json'))
if __name__=='__main__':main()
