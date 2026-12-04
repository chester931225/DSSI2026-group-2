"""456 fixed villages: immutable MR, candidate geometry and limited proxy spans."""
from ater2_common import *
import geopandas as gp,pandas as pd,numpy as np,shapely as sh
def main():
 assert not (OUT/'village_complete.json').exists()
 bd,vg,tree,shared=geodata();city=sh.union_all(vg)
 roads=gp.read_file(A1/'selected_road_lines.gpkg')
 # Same SHP denominator as ATER-1. Urban is an explicit surface core only;
 # unresolved trunk and links are additional queues, not imputed zero length.
 surf=(roads.layer.astype(float)==0)&roads.bridge.eq('F')&roads.tunnel.eq('F')
 urban=roads.loc[roads.fclass.isin(['primary','secondary'])&surf]
 pending=roads.loc[roads.fclass.eq('trunk')&surf]
 whole={v:union(g.geometry) for v,g in [('Base6',roads.loc[roads.fclass.isin(BASE)]),('Expanded8',roads),('Urban_surface_candidate',urban),('Urban_unreviewed_surface_trunk',pending)]}
 # City-only names/classes refine regional graph metadata without revising frozen selection.
 old=rows(OUT/'corridor_candidate_inventory.csv');ref=[]
 for r in old:
  cls=BASE if r['version']=='Base6' else EXP if r['version']=='Expanded8' else ['primary','secondary']
  rr=roads.loc[(roads.family==r['road_family'])&roads.fclass.isin(cls)]
  if r['version']=='Urban_surface_candidate':rr=rr.loc[surf.loc[rr.index]]
  ref.append(dict(version=r['version'],road_family=r['road_family'],in_city_selected_SHP_network=not rr.empty,city_full_names=sorted(set(rr.name_original)),city_actual_classes=sorted(set(rr.fclass)),city_name_line_union_length_m=union(rr.geometry).length,regional_graph_full_names=j(r['full_names']),regional_graph_classes=j(r['local_OSM_classes']),note='Preselection graph used existing regional cache; connectivity/distance is candidate metadata and may include regional portions. City length/name denominators here use fixed city-clipped SHP. Pilot paths independently tested within city.'))
 table('city_scope_metadata_refinement.csv',ref)
 paths=gp.read_file(OUT/'pilot_candidate_paths.gpkg');feas=rows(OUT/'segment_reconstruction_feasibility.csv');regs={r['segment_id']:r for r in rows(OUT/'arterial_segment_registry.csv')}
 ages={v:set(r['segment_id'] for r in feas if r['category']=='A' and r['version']==v) for v in ['Base6','Expanded8','Urban_surface_candidate']}
 candidate={v:union(paths.loc[paths.version==v].geometry) for v in ages}
 proxy={v:union(paths.loc[paths.segment_id.isin(ages[v])].geometry) for v in ages}
 pathby={r['segment_id']:r['geometry'] for _,r in paths.iterrows()}
 site_nodes=read(OUT/'evidence/selected_node_topology.json');picks=rows(OUT/'corridor_pilot_selection.csv')
 oldv={(r['version'],r['village_id']):r for r in rows(A1/'village_coverage_inventory.csv') if r['period']=='2024_2025_union'}
 b3=pd.read_csv(ROOT/'data/processed/taipei_dataset_b3.csv',usecols=['village_id','osm_major_road_ratio','osm_major_road_length_m'],dtype={'village_id':str}).set_index('village_id')
 rv=rows(A1/'road_village_effective_lengths.csv');roadsbyv=collections.defaultdict(set)
 for r in rv:
  if r['version']=='plus_secondary8' and r['road_family']:roadsbyv[r['village_id']].add(r['road_family'])
 roadinv=rows(A1/'road_inventory.csv');name_sites={r['road_family']:j(r['metadata_expanded_site_proxies']) for r in roadinv if r['version']=='plus_secondary8' and r['period']=='2024_2025_union'}
 clips=[];vout=[]
 for i,v in enumerate(vg):
  vid=bd.vid.iloc[i];lengths={}
  for ver,g in whole.items():
   c=union([g.intersection(v)]);inc=c.length;eff=union([c.difference(shared[i])]).length
   lengths[ver]=dict(inclusive=inc,effective=eff,shared=union([c.intersection(shared[i])]).length)
  assert abs(lengths['Base6']['effective']-float(b3.loc[vid,'osm_major_road_length_m']))<=.1
  compatible=sorted({r['station_code'] for r in site_nodes if sh.Point(r['x'],r['y']).covered_by(v)})
  named=sorted(f for f in roadsbyv[vid] if name_sites.get(f));ns=sorted({s for f in named for s in name_sites[f]})
  hits={ver:[] for ver in ages};ahits={ver:[] for ver in ages};span={};cspan={}
  for ver in ages:
   for _,p in paths.loc[paths.version==ver].iterrows():
    c=union([p.geometry.intersection(v)])
    if c.length>0:
     hits[ver].append(p.segment_id)
     if p.segment_id in ages[ver]:ahits[ver].append(p.segment_id)
     clips.append(dict(village_id=vid,version=ver,segment_id=p.segment_id,inclusive_length_m=c.length,effective_length_m=union([c.difference(shared[i])]).length,shared_boundary_length_m=union([c.intersection(shared[i])]).length,limited_native_proxy_A=p.segment_id in ages[ver],actual_whole_segment_monitored_length_m=None))
   c=union([proxy[ver].intersection(v)]);span[ver]=dict(inclusive=c.length,effective=union([c.difference(shared[i])]).length,shared=union([c.intersection(shared[i])]).length)
   c=union([candidate[ver].intersection(v)]);cspan[ver]=dict(inclusive=c.length,effective=union([c.difference(shared[i])]).length,shared=union([c.intersection(shared[i])]).length)
  ar=oldv[('plus_secondary8',vid)]
  # Path-specific dates never replaced by a citywide year label.
  ff=[r for r in feas if r['version']=='Urban_surface_candidate' and r['segment_id'] in ahits['Urban_surface_candidate'] and r['category']=='A']
  r=dict(village_id=vid,district_name=bd.TNAME.iloc[i],village_name=bd.VNAME.iloc[i],original_MR=b3.loc[vid,'osm_major_road_ratio'],original_Base6_positive=float(b3.loc[vid,'osm_major_road_length_m'])>0,
   Base6_effective_length_m=lengths['Base6']['effective'],Base6_inclusive_length_m=lengths['Base6']['inclusive'],Base6_shared_boundary_length_m=lengths['Base6']['shared'],Expanded8_effective_length_m=lengths['Expanded8']['effective'],Expanded8_inclusive_length_m=lengths['Expanded8']['inclusive'],Expanded8_shared_boundary_length_m=lengths['Expanded8']['shared'],Urban_surface_core_candidate_effective_length_m=lengths['Urban_surface_candidate']['effective'],Urban_surface_core_candidate_inclusive_length_m=lengths['Urban_surface_candidate']['inclusive'],Urban_unreviewed_surface_trunk_effective_length_m=lengths['Urban_unreviewed_surface_trunk']['effective'],Urban_final_adopted_length_m=None,
   named_survey_road_families=named,same_name_survey_site_proxies=ns,ATER1_original_Node_candidate_site_count=ar['original_node_candidate_site_count'],ATER1_direct_candidate_sites=j(ar['direct_candidate_site_ids']),Pilot_operational_complex_compatible_sites=compatible,Pilot_directed_candidate_paths=hits['Urban_surface_candidate'],Pilot_limited_native_A_paths=ahits['Urban_surface_candidate'],confirmed_field_survey_cross_sections=None,
   Base6_candidate_path_effective_m=cspan['Base6']['effective'],Expanded8_candidate_path_effective_m=cspan['Expanded8']['effective'],Urban_candidate_path_effective_m=cspan['Urban_surface_candidate']['effective'],Base6_native_proxy_span_effective_m=span['Base6']['effective'],Expanded8_native_proxy_span_effective_m=span['Expanded8']['effective'],Urban_native_proxy_span_effective_m=span['Urban_surface_candidate']['effective'],Urban_native_proxy_span_inclusive_m=span['Urban_surface_candidate']['inclusive'],Urban_native_proxy_span_shared_boundary_m=span['Urban_surface_candidate']['shared'],
   limited_proxy_time_windows=sorted({r['window'] for r in ff}),endpoint_date_pairs=sorted({json.dumps([j(r['upstream_dates']),j(r['downstream_dates'])],ensure_ascii=False) for r in ff}),all_endpoint_same_date=all(r['same_date_labels']=='True' for r in ff) if ff else None,synchronous_observations_confirmed=None,all_lane_directional_reconstruction_qualified_length_m=None,actual_monitored_road_length_m=None,qualified_annual_exposure_coverage=None,
   case_readiness='LIMITED_NATIVE_PROXY_CASE_CANDIDATE' if span['Urban_surface_candidate']['inclusive']>0 else 'PILOT_LOCATION_OR_SCOPE_UNRESOLVED' if compatible or hits['Urban_surface_candidate'] else 'METADATA_CANDIDATE_REVIEW_REQUIRED' if ns or int(ar['original_node_candidate_site_count'])>0 else 'NOT_ASSESSED_NO_POSITIVE_EVIDENCE',
   limitation='Native proxy span = original directed path between operational complexes with compatible labelled native events, not observed whole-road flow. Zero is finite Pilot inventory absence; true coverage unknown remains NA. Boundary-only length is not assigned to one village. Final6-8 villages not selected.')
  vout.append(r)
 table('village_case_readiness.csv',vout);table('segment_village_length_registry.csv',clips)
 # Network-level union avoids counting shared source roads twice across years/directions/versions.
 summary=[]
 for ver in ages:
  rr=[r for r in regs.values() if r['version']==ver];actual=[r for r in rr if r['network_length_m']]
  a=[r for r in actual if r['segment_id'] in ages[ver]]
  fs=[r for r in feas if r['version']==ver]
  summary.append(dict(version=ver,fixed_city_SHP_length_m=whole[ver].length,city_named_families=sum(r['version']==ver and r['in_city_selected_SHP_network'] for r in ref),candidate_corridor_site_pair_directions=len(rr),original_directed_path_candidates=len(actual),missing_path_combinations=len(rr)-len(actual),native_A_directional_paths=len(a),native_A_corridors=sorted({r['corridor'] for r in a}),native_A_undirected_station_pairs=len({tuple(sorted([r['upstream_station'],r['downstream_station']])) for r in a}),candidate_path_line_union_m=candidate[ver].length,native_proxy_span_line_union_m=proxy[ver].length,native_proxy_villages_inclusive=sum(r[ver.replace('Urban_surface_candidate','Urban')+'_native_proxy_span_effective_m']>0 for r in vout) if ver!='Urban_surface_candidate' else sum(r['Urban_native_proxy_span_inclusive_m']>0 for r in vout),native_proxy_villages_original218=sum(r['original_Base6_positive'] and r[ver.replace('Urban_surface_candidate','Urban')+'_native_proxy_span_effective_m']>0 for r in vout),native_A_metric_year_window_rows=sum(r['category']=='A' for r in fs),same_date_A_rows=sum(r['category']=='A' and r['same_date_labels']=='True' for r in fs),all_lane_directional_flow_qualified_segments=0,actual_monitored_length_m=None,qualified_annual_exposure_coverage=None))
 table('city_feasibility_summary.csv',summary)
 save('village_complete.json',dict(completed=now(),villages=len(vout),original_Base6_positive=sum(r['original_Base6_positive'] for r in vout),limited_native_case_candidates=sum(r['case_readiness']=='LIMITED_NATIVE_PROXY_CASE_CANDIDATE' for r in vout),urban_surface_core_city_length_m=whole['Urban_surface_candidate'].length,unreviewed_surface_trunk_city_length_m=whole['Urban_unreviewed_surface_trunk'].length,Urban_total_final=None,summary=summary,all_pilot_paths_city_covered=all(p.geometry.covered_by(city) for _,p in paths.iterrows())))
 print(read(OUT/'village_complete.json'))
if __name__=='__main__':main()
