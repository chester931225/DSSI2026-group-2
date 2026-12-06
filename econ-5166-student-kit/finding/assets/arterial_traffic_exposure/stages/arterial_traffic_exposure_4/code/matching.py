"""Frozen conditional spatial candidate classification. No nearest-road assignment."""
from common import *
import geopandas as gp
from shapely import wkt
from shapely.geometry import Point
from shapely.ops import unary_union
import re

def family(name,osm):
 if pd.isna(name) or not str(name).strip():return 'UNNAMED_WAY_'+str(osm)
 return re.sub(r'[一二三四五六七八九十0-9]+段.*$','',str(name).strip())
def components(geos):
 if not geos:return 0
 groups=[]
 for geo in geos:
  touching=[i for i,g in enumerate(groups) if g.distance(geo)<1e-7]
  if not touching:groups.append(geo)
  else:
   merged=unary_union([geo]+[groups[i] for i in touching])
   groups=[g for i,g in enumerate(groups) if i not in touching]+[merged]
 return len(groups)

def main():
 assert (D/'evidence/CP03.json').exists() and not (D/'evidence/CP05.json').exists()
 verify_pins(D)
 obs=load(W/'revised_case_role_scope_application.csv');obs=obs.loc[obs.plan.eq('A')].copy()
 assert len(obs)==62 and set(obs.village_id)==set(IDS)
 table(D/'accepted_role_traffic_scope_registry.csv',obs)
 geometry=load(W/'revised_case_segment_geometry_registry.csv')
 full=load(C/'evidence/cumulative_original_edge_geometry.csv').drop_duplicates('directed_edge_id')
 edges=[];units=[];roles={};clipped={};polygons={}
 boundary=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp',columns=['CPTVID','geometry'])
 assert boundary.crs.to_epsg()==3826 and len(boundary)==456
 boundary['village_id']=boundary.CPTVID.astype(str)
 for vid in IDS:
  polygons[vid]=boundary.loc[boundary.village_id.eq(vid),'geometry'].iloc[0]
  for scope in ['MAIN']+(['STRICT_D'] if vid=='6300300041' else []):
   sub=obs.loc[obs.village_id.eq(vid)]
   if scope=='STRICT_D':sub=sub.loc[sub.effective_length_m.ge(200)]
   ids=set(x for a in sub.original_directed_edge_ids for x in arr(a))
   g=geometry.loc[geometry.village_id.eq(vid)&geometry.directed_edge_id.isin(ids)].copy()
   assert len(g) and not g.duplicated(['village_id','directed_edge_id']).any()
   g=g.merge(full[['directed_edge_id','way_id','from_node','to_node','fclass','name','grade','geometry_wkt']],on='directed_edge_id',validate='many_to_one')
   assert g.geometry_wkt.notna().all()
   lines=[wkt.loads(x) for x in g.effective_geometry_wkt if pd.notna(x) and not wkt.loads(x).is_empty]
   physical=unary_union(lines)
   clipped[(vid,scope)]=(g,physical)
   roles[(vid,scope)]=sub
   for _,r in g.iterrows():edges.append(dict(**r.to_dict(),geometry_scope=scope))
   units.append(dict(village_id=vid,village_name=sub.village_name.iloc[0],case_role=sub.case_type.iloc[0],geometry_scope=scope,
    actual_observations=len(sub),logical_pairs=sub.logical_pair_id.nunique(),original_directed_edges=len(g),
    physical_geometry_union_m=physical.length,effective_edge_sum_m=g.effective_m.sum(),
    min_actual_scope_m=sub.effective_length_m.min(),max_actual_scope_m=sub.effective_length_m.max(),
    sources_are_not_independent_samples=True,road_accident_density=None,road_accident_density_reason='Uncertified datum / positional attribution and endpoint exclusion denominator not certified'))
 table(D/'selected_original_edge_registry.csv',edges);table(D/'selected_case_analysis_unit_registry.csv',units)
 nodes=load(T/'ater1_major_road_survey_coverage/original_node_candidate_inventory.csv')
 sites=sorted(set(obs.upstream_site)|set(obs.downstream_site));node_rows=[]
 for site in sites:
  nn=nodes.loc[nodes.site_proxy.eq(site)];assert len(nn)
  span=float(np.hypot(nn.x.max()-nn.x.min(),nn.y.max()-nn.y.min()))
  for _,r in nn.iterrows():node_rows.append(dict(site_proxy=site,node_id=str(r.node_id),x_m=r.x,y_m=r.y,
   source_grade_signatures=r.grade_signatures,source_candidate_type=r.candidate_type,
   source_uncertainty=r.uncertainty_reason,original_survey_position_confirmed=r.survey_position_confirmed,
   all_candidate_node_span_m=span,official_cutline_confirmed=False,qualification='ACCEPTED_OPERATIONAL_COMPLEX_CANDIDATES_NOT_OFFICIAL_COORDINATES'))
 survey=pd.DataFrame(node_rows);table(D/'selected_survey_intersection_registry.csv',survey)
 # Original SHP snapshot supplies only competing-road candidates. It does not extend accepted traffic routes.
 area=boundary.loc[boundary.village_id.isin(IDS)].to_crs(4326).total_bounds
 pad=.001
 bbox=(area[0]-pad,area[1]-pad,area[2]+pad,area[3]+pad)
 source='zip://'+(K/'data/raw/taiwan-250101-free.shp.zip').as_posix()+'!gis_osm_roads_free_1.shp'
 raw=gp.read_file(source,bbox=bbox);assert raw.crs.to_epsg()==4326
 raw=raw.to_crs(3826);raw['road_feature_id']=['SHP_'+str(i) for i in raw.index]
 raw['road_family']=[family(n,o) for n,o in zip(raw['name'],raw.osm_id)]
 raw['grade_uncertain']=raw.layer.fillna(0).astype(float).ne(0)|raw.bridge.astype(str).eq('T')|raw.tunnel.astype(str).eq('T')|raw.fclass.astype(str).str.endswith('_link')
 raw['geometry_wkt']=raw.geometry.to_wkt(rounding_precision=-1)
 table(D/'evidence/background_road_geometry.csv',pd.DataFrame(raw.drop(columns='geometry')))
 save(D/'evidence/background_geometry_source.json',dict(source_zip_sha256=sha(K/'data/raw/taiwan-250101-free.shp.zip'),source_crs='EPSG:4326 PRJ verified',projected_crs='EPSG:3826',bbox_lonlat=bbox,features=len(raw),role='Competing geometry only; no added traffic route, source or event population'))
 cp(D,4,[D/'selected_original_edge_registry.csv',D/'selected_survey_intersection_registry.csv',D/'selected_case_analysis_unit_registry.csv'],'Classify all events under all frozen distances')
 events=load(D/'micro_accident_event_registry.csv');matches=[];rc=[];ic=[];bound=[]
 for (vid,scope),(gg,physical) in clipped.items():
  sub=roles[(vid,scope)];ends=set(sub.upstream_site)|set(sub.downstream_site)
  sn=survey.loc[survey.site_proxy.isin(ends)]
  local=raw.loc[raw.geometry.intersects(polygons[vid].buffer(31))]
  tree=local.sindex
  es=events.loc[events.village_id.eq(vid)]
  selgeos=[wkt.loads(x) for x in gg.effective_geometry_wkt]
  for _,e in es.iterrows():
   valid=e.point_valid==True and pd.notna(e.point_easting_3826_m) and pd.notna(e.point_northing_3826_m)
   point=Point(e.point_easting_3826_m,e.point_northing_3826_m) if valid else None
   if valid:
    ix=tree.query(point.buffer(30),predicate='intersects');cand=local.iloc[ix].copy()
    cand['distance_m']=cand.geometry.distance(point);cand=cand.loc[cand.distance_m.le(30)]
    distances=[g.distance(point) for g in selgeos]
    nodedist=np.hypot(sn.x_m-point.x,sn.y_m-point.y)
    near_nodes=sn.loc[nodedist.le(30)].copy();near_nodes['distance_m']=nodedist.loc[near_nodes.index]
    for _,rr in cand.iterrows():rc.append(dict(event_key=e.event_key,village_id=vid,geometry_scope=scope,road_feature_id=rr.road_feature_id,road_family=rr.road_family,osm_way_id=rr.osm_id,distance_m=rr.distance_m,grade_uncertain=rr.grade_uncertain))
    for _,nn in near_nodes.iterrows():ic.append(dict(event_key=e.event_key,village_id=vid,geometry_scope=scope,site_proxy=nn.site_proxy,node_id=nn.node_id,distance_m=nn.distance_m))
   for radius in [10,20,30]:
    reasons=[];sites_near=[];sel_ids=[];othernames=[];bd=None;parallel=False;grade=False
    if not valid:classification='INVALID_OR_MISSING_COORDINATE'
    else:
     cc=cand.loc[cand.distance_m.le(radius)];ns=near_nodes.loc[near_nodes.distance_m.le(radius)]
     sites_near=sorted(set(ns.site_proxy));sel_ids=gg.loc[np.array(distances)<=radius,'directed_edge_id'].tolist()
     fams=sorted(set(cc.road_family));own=set(sub.road_family);othernames=[x for x in fams if x not in own]
     grade=bool(cc.grade_uncertain.any()) or int(e.road_shape_code) in [6,7,8,9,10] if pd.notna(e.road_shape_code) else bool(cc.grade_uncertain.any())
     parallel=any(components(list(z.geometry))>1 for _,z in cc.groupby('road_family'))
     shared=bool(gg.loc[np.array(distances)<=radius,'shared_boundary_m'].gt(0).any())
     bd=point.distance(polygons[vid].boundary)
     # Connected crossing road families inside one exact survey complex are expected.
     if len(sites_near)>1:reasons.append('MULTIPLE_SURVEY_COMPLEXES')
     if grade:reasons.append('GRADE_RAMP_OR_REPORTED_STRUCTURE_UNRESOLVED')
     if parallel:reasons.append('DISCONNECTED_PARALLEL_OR_SPLIT_ROAD_CANDIDATES')
     if shared:reasons.append('SELECTED_SHARED_BOUNDARY_EDGE')
     if len(fams)>1 and len(sites_near)!=1:reasons.append('MULTIPLE_ROAD_FAMILIES_OUTSIDE_UNIQUE_SURVEY_COMPLEX')
     if reasons:classification='AMBIGUOUS'
     elif len(sites_near)==1:classification='SELECTED_SURVEY_INTERSECTION'
     elif sel_ids:classification='SELECTED_SEGMENT_NON_ENDPOINT'
     elif len(fams)==1 and not fams[0].startswith('UNNAMED'):classification='OTHER_ROAD_CANDIDATE'
     elif len(fams):classification='OUTSIDE_SELECTED_SCOPE'
     else:classification='UNMATCHED'
    matches.append(dict(event_key=e.event_key,village_id=vid,case_role=e.case_role,geometry_scope=scope,radius_m=radius,
     spatial_class=classification,selected_edge_candidates=json.dumps(sel_ids,ensure_ascii=False),survey_site_candidates=json.dumps(sites_near,ensure_ascii=False),
     other_road_families=json.dumps(othernames,ensure_ascii=False),selected_road_nearby=bool(sel_ids),survey_complex_nearby=bool(sites_near),
     boundary_distance_m=bd,boundary_nearby=bd<=radius if bd is not None else None,parallel_candidate_flag=parallel,grade_ambiguity_flag=grade,
     ambiguity_reasons=json.dumps(reasons),direction_qualification='DIRECTION_UNKNOWN',
     evidence_qualification='CONDITIONAL_EXPLORATORY',reliable_road_attribution=False,primary_distance='PRIMARY_DISTANCE_UNRESOLVED'))
 table(D/'accident_road_candidate_registry.csv',rc);table(D/'accident_intersection_candidate_registry.csv',ic,
  columns=['event_key','village_id','geometry_scope','site_proxy','node_id','distance_m'])
 out=pd.DataFrame(matches);assert len(out)==3*(755+172)
 table(D/'accident_spatial_match_registry.csv',out)
 table(D/'accident_spatial_ambiguity_registry.csv',out.loc[out.spatial_class.eq('AMBIGUOUS')])
 table(D/'accident_boundary_registry.csv',out[['event_key','village_id','geometry_scope','radius_m','boundary_distance_m','boundary_nearby','spatial_class']].assign(original_village_unchanged=True))
 cp(D,5,[D/'accident_spatial_match_registry.csv',D/'accident_road_candidate_registry.csv',D/'accident_intersection_candidate_registry.csv'],'Time, vehicle, direction and descriptive sensitivity assessment')
 # Entire-year and exact-window counts remain background, not traffic-exposure numerators.
 time=load(D/'accident_exact_time_window_registry.csv');vehicles=load(D/'accident_event_vehicle_registry.csv')
 join=out.merge(time,on=['event_key','village_id'],validate='many_to_one')
 sens=join.groupby(['village_id','geometry_scope','radius_m','spatial_class']).size().rename('event_count').reset_index()
 grid=[]
 for (vid,scope),grp in out.groupby(['village_id','geometry_scope']):
  for radius in [10,20,30]:
   n=grp.loc[grp.radius_m.eq(radius),'spatial_class'].value_counts()
   for cls in CLASSES:grid.append(dict(village_id=vid,village_name=events.loc[events.village_id.eq(vid),'village_name'].iloc[0],geometry_scope=scope,radius_m=radius,spatial_class=cls,event_count=int(n.get(cls,0)),denominator_original_events=int(len(grp)/3),qualification='CONDITIONAL_EXPLORATORY',reliable_attribution_qualified_count=0))
 table(D/'spatial_match_distance_sensitivity.csv',grid)
 comp=[]
 for _,r in obs.iterrows():
  for radius in [10,20,30]:
   m=join.loc[join.village_id.eq(r.village_id)&join.geometry_scope.eq('MAIN')&join.radius_m.eq(radius)&join.source_year.eq(r.calendar_year)]
   mask=m.exact_AM_07_09.eq(True) if r.window=='07-09' else m.exact_PM_17_19.eq(True)
   total=m.loc[mask];sel=total.loc[total.spatial_class.isin(CLASSES[:2])]
   comp.append(dict(**r.to_dict(),radius_m=radius,same_year_same_clock_village_events=len(total),
     conditional_physical_road_or_survey_background=len(sel),direction_confirmed_compatible=None,
     vehicle_native_equivalence='PARTIAL',space_qualification='CONDITIONAL_ONLY_DATUM_UNCERTIFIED',time_qualification='Annual same-clock background, not survey-day synchronized',
     direct_comparison_qualification='NOT_DIRECTLY_COMPARABLE',comparison_use='CONDITIONAL_PHYSICAL_ROAD_BACKGROUND_ONLY',
     source_level='Original endpoint average, no new weighting',exposure_denominator_qualified=False))
 table(D/'traffic_accident_comparability_registry.csv',comp)
 table(D/'micro_analysis_readiness_registry.csv',[dict(dimension=x,status=s,reason=r) for x,s,r in [
  ('event_population','TECHNICALLY_VALID','755 original operational first-party S0 events; not certified official IDs'),
  ('CRS','UNRESOLVED','Original working datum retained by explicit student authorization'),
  ('primary_distance','PRIMARY_DISTANCE_UNRESOLVED','10/20/30 descriptions only; no reliable attribution'),
  ('first_party_vehicle','PARTIAL','Official accident code groups supported; traffic lane/action equivalence unconfirmed'),
  ('all_involved_vehicle','UNRESOLVED','No certified all-party key; first-party positive only lower bound'),
  ('direction','UNRESOLVED','No reliable cardinal travel direction'),
  ('accident_rate','NOT_ESTABLISHED','Annual events cannot divide single-day two-hour proxies')]])
 cp(D,6,[D/'accident_exact_time_window_registry.csv',D/'accident_event_vehicle_registry.csv',D/'accident_direction_qualification_registry.csv'],'Review sensitivity and comparison-use restrictions')
 cp(D,7,[D/'spatial_match_distance_sensitivity.csv',D/'traffic_accident_comparability_registry.csv',D/'micro_analysis_readiness_registry.csv'],'Aggregate-only figures / saved-output Review Notebook')
 print('CP04-07 complete:',len(out),'event x scenario x scope rows; no reliable road attribution granted')
if __name__=='__main__':main()
