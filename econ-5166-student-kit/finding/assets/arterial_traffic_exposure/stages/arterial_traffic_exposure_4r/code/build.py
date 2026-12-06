from commonR import *
from shapely import wkt
from shapely.geometry import Point
from shapely.ops import unary_union
import geopandas as gp
import hashlib

def main():
 assert (D4/'evidence/RCP01.json').exists() and not (D4/'evidence/RCP07.json').exists()
 verify_pins(D4);protected()
 ev=load(O4/'micro_accident_event_registry.csv');match=load(O4/'accident_spatial_match_registry.csv')
 rc=load(O6/'evidence/spatial_candidate_completeness/accident_road_candidate_registry.complete.csv')
 obs=load(O4/'accepted_role_traffic_scope_registry.csv');nodes=load(O4/'selected_survey_intersection_registry.csv')
 edges=load(O4/'selected_original_edge_registry.csv');old=load(O4/'accident_road_candidate_registry.csv')
 assert len(ev)==755 and ev.event_key.is_unique and len(match)==2781 and len(rc)==8339 and len(obs)==62 and len(nodes)==38
 pd.testing.assert_frame_equal(rc.iloc[:len(old)].reset_index(drop=True),old)
 assert len(load(O4/'traffic_accident_comparability_registry.csv'))==186
 assert not match.duplicated(['event_key','geometry_scope','radius_m']).any()
 assert obs[['village_id','role_id','observation_id']].duplicated().sum()==0
 obs=obs.copy();obs['observation_key']=[hashlib.sha256(json.dumps([r.village_id,r.role_id,r.observation_id],ensure_ascii=False).encode()).hexdigest() for _,r in obs.iterrows()]
 table(D4/'observation_scope_key_registry.csv',obs)
 target=obs.groupby('village_id').road_family.first().to_dict()
 groups={k:g for k,g in rc.groupby(['event_key','geometry_scope'])};familyrows=[];diag=[]
 for _,m in match.iterrows():
  g=groups.get((m.event_key,m.geometry_scope),rc.iloc[:0]);g=g.loc[g.distance_m.le(m.radius_m)]
  fs=set(g.road_family);named={x for x in fs if not x.startswith('UNNAMED_WAY_')};unnamed=fs-named
  kind='TWO_OR_MORE_NAMED' if len(named)>=2 else 'ONE_NAMED_AND_UNNAMED' if len(named)==1 and unnamed else 'ONE_NAMED_ONLY' if len(named)==1 else 'UNNAMED_ONLY' if unnamed else 'NO_CANDIDATE'
  own=target[m.village_id];has=own in fs;allown=bool(fs) and fs=={own}
  familyrows.append(dict(event_key=m.event_key,village_id=m.village_id,geometry_scope=m.geometry_scope,radius_m=m.radius_m,
   target_family=own,family_set_class='ALL_CANDIDATES_IN_TARGET_FAMILY' if allown else 'MIXED_TARGET_AND_OTHER_CANDIDATES' if has else 'NO_TARGET_FAMILY_CANDIDATE' if fs else 'NO_ROAD_CANDIDATE',
   candidate_rows=len(g),named_families=len(named),unnamed_Ways=len(unnamed),candidate_composition=kind,L_qualifies=allown,U_qualifies=has,
   same_family_without_selected_edge=has and not m.selected_road_nearby,original_grade_ambiguity=m.grade_ambiguity_flag,
   original_boundary_nearby=m.boundary_nearby,not_certified_bounds=True))
  reasons=arr(m.ambiguity_reasons)
  diag.append(dict(event_key=m.event_key,village_id=m.village_id,geometry_scope=m.geometry_scope,radius_m=m.radius_m,original_class=m.spatial_class,
   candidate_composition=kind,multiple_family='MULTIPLE_ROAD_FAMILIES_OUTSIDE_UNIQUE_SURVEY_COMPLEX' in reasons,
   parallel=m.parallel_candidate_flag,grade=m.grade_ambiguity_flag,multiple_survey='MULTIPLE_SURVEY_COMPLEXES' in reasons,
   shared_boundary='SELECTED_SHARED_BOUNDARY_EDGE' in reasons,original_ambiguity_reasons=m.ambiguity_reasons))
 fam=pd.DataFrame(familyrows);dg=pd.DataFrame(diag)
 table(D4/'road_family_candidate_set_registry.csv',fam);table(D4/'road_candidate_ambiguity_diagnostic.csv',dg)
 fsum=fam.groupby(['village_id','geometry_scope','radius_m']).agg(L=('L_qualifies','sum'),U=('U_qualifies','sum'),N=('event_key','size'),unnamed_candidate_events=('unnamed_Ways',lambda x:int(x.gt(0).sum())),same_family_without_selected_edge=('same_family_without_selected_edge','sum')).reset_index()
 fsum['not_true_accident_bounds']=True;table(D4/'road_family_candidate_count_range.csv',fsum)
 roads=load(O4/'evidence/background_road_geometry.csv')
 table(D4/'unnamed_road_class_diagnostic.csv',roads.loc[roads.road_family.str.startswith('UNNAMED_WAY_')].groupby('fclass').size().rename('saved_features').reset_index())
 rcp(D4,2,[D4/'road_candidate_ambiguity_diagnostic.csv',D4/'road_family_candidate_set_registry.csv'],'Four-way proximity')
 p=match.copy();p['proximity_class']=[prox(a,b) if c!='INVALID_OR_MISSING_COORDINATE' else 'UNKNOWN' for a,b,c in zip(p.selected_road_nearby,p.survey_complex_nearby,p.spatial_class)]
 p['near_selected_scope']=p.proximity_class.isin(PROX[:3]);p['original_spatial_class']=p.spatial_class
 table(D4/'original_spatial_class_preservation_registry.csv',p[['event_key','village_id','geometry_scope','radius_m','original_spatial_class']])
 table(D4/'accident_spatial_proximity_registry.csv',p)
 vs=[]
 for key,g in p.groupby(['village_id','geometry_scope','radius_m']):
  count=g.proximity_class.value_counts();vs.append(dict(village_id=key[0],village_name=ev.loc[ev.village_id.eq(key[0]),'village_name'].iloc[0],geometry_scope=key[1],radius_m=key[2],N=len(g),
   **{x:int(count.get(x,0)) for x in PROX},NEAR_SELECTED_SCOPE=int(g.near_selected_scope.sum()),original_unique_selected=int(g.spatial_class.isin(CLASSES[:2]).sum()),
   original_ambiguous_near=int((g.spatial_class.eq('AMBIGUOUS')&g.near_selected_scope).sum())))
 table(D4/'village_proximity_summary.csv',vs)
 rcp(D4,3,[D4/'accident_spatial_proximity_registry.csv',D4/'village_proximity_summary.csv'],'Observation-specific intersections')
 orows=[]
 for _,o in obs.iterrows():
  ed=set(arr(o.original_directed_edge_ids));ss={o.upstream_site,o.downstream_site}
  for _,m in p.loc[p.village_id.eq(o.village_id)&p.geometry_scope.eq('MAIN')].iterrows():
   a=bool(ed&set(arr(m.selected_edge_candidates)));b=bool(ss&set(arr(m.survey_site_candidates)))
   orows.append(dict(event_key=m.event_key,village_id=o.village_id,case_role=o.case_type,observation_key=o.observation_key,
    radius_m=m.radius_m,observation_specific_road_nearby=a,observation_specific_survey_nearby=b,
    observation_specific_union_nearby=a or b,observation_specific_proximity_class=prox(a,b),MAIN_nearby=m.near_selected_scope,
    difference=m.near_selected_scope!=(a or b),reverse_difference=(a or b) and not m.near_selected_scope))
 op=pd.DataFrame(orows);table(D4/'observation_specific_proximity_registry.csv',op)
 time=load(O4/'accident_exact_time_window_registry.csv');veh=load(O4/'accident_event_vehicle_registry.csv')
 core=ev.merge(time[['event_key','weekday','daytype','exact_AM_07_09','exact_PM_17_19']],on='event_key',validate='one_to_one')
 core=core.merge(veh[['event_key','first_party_civilian_small','first_party_ordinary_motorcycle','official_label']],on='event_key',validate='one_to_one')
 core['first_party_group']=np.where(core.first_party_civilian_small.eq(True),'SMALL',np.where(core.first_party_ordinary_motorcycle.eq(True),'MC',np.where(core.official_label.notna(),'OTHER_KNOWN','UNKNOWN')))
 linked=p.merge(core.drop(columns=['village_id','case_role']),on='event_key',validate='many_to_one')
 table(D4/'spatial_proximity_time_vehicle_registry.csv',linked)
 ol=op.merge(core[['event_key','source_year','exact_AM_07_09','exact_PM_17_19','first_party_group']],on='event_key',validate='many_to_one').merge(obs[['observation_key','calendar_year','window','metric','direction']],on='observation_key',validate='many_to_one')
 ol['same_year_clock']=ol.source_year.eq(ol.calendar_year)&np.where(ol.window.eq('07-09'),ol.exact_AM_07_09,ol.exact_PM_17_19)
 ol['same_vehicle']=np.where(ol.metric.str.endswith('SMALL'),ol.first_party_group.eq('SMALL'),ol.first_party_group.eq('MC'))
 aud=[]
 for role,g in ol.groupby('case_role'):
  for regime,h in [('ALL_EVENT_OBSERVATION_CONTEXTS',g),('SAME_YEAR_AND_CLOCK',g.loc[g.same_year_clock]),('SAME_YEAR_CLOCK_FIRST_PARTY_VEHICLE',g.loc[g.same_year_clock&g.same_vehicle])]:
   z=h.loc[h.difference];aud.append(dict(case_role=role,regime=regime,rows=len(h),consistent_rows=int((~h.difference).sum()),different_rows=len(z),
    MAIN_only_rows=int((h.MAIN_nearby&~h.observation_specific_union_nearby).sum()),reverse_rows=int(h.reverse_difference.sum()),
    affected_distinct_events=z.event_key.nunique(),affected_observations=z.observation_key.nunique(),reason='MAIN uses union; per-observation uses its own original edges and endpoints'))
 table(D4/'observation_main_scope_difference_audit.csv',aud)
 rcp(D4,4,[D4/'observation_specific_proximity_registry.csv',D4/'observation_main_scope_difference_audit.csv'],'Link exact year/clock/first-party strata')
 table(D4/'observation_event_time_vehicle_linkage.csv',ol)
 rcp(D4,5,[D4/'spatial_proximity_time_vehicle_registry.csv',D4/'observation_event_time_vehicle_linkage.csv'],'Fixed geometry areas / alignment')
 # Fixed polygons, physical edge union and complete original endpoint Node sets.
 boundary=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp',columns=['CPTVID','geometry']);assert boundary.crs.to_epsg()==3826
 poly={str(r.CPTVID):r.geometry for _,r in boundary.iterrows()}
 points={r.event_key:Point(r.point_easting_3826_m,r.point_northing_3826_m) for _,r in ev.iterrows()}
 geos={};contexts=[]
 for _,u in load(O4/'selected_case_analysis_unit_registry.csv').iterrows():
  ob=obs.loc[obs.village_id.eq(u.village_id)]
  if u.geometry_scope=='STRICT_D':ob=ob.loc[ob.effective_length_m.ge(200)]
  contexts.append((u.village_id,u.geometry_scope,set(x for a in ob.original_directed_edge_ids for x in arr(a)),set(ob.upstream_site)|set(ob.downstream_site)))
 for _,o in obs.iterrows():contexts.append((o.village_id,o.observation_key,set(arr(o.original_directed_edge_ids)),{o.upstream_site,o.downstream_site}))
 area=[];precision=[];alignment=[];geometry_registry=[];cache={}
 for vid,context,eds,sites in contexts:
  e=edges.loc[edges.village_id.eq(vid)&edges.geometry_scope.eq('MAIN')&edges.directed_edge_id.isin(eds)].drop_duplicates('directed_edge_id')
  assert len(e) and set(e.directed_edge_id)<=eds
  road=unary_union([wkt.loads(g) for g in e.effective_geometry_wkt]);ns=nodes.loc[nodes.site_proxy.isin(sites)].drop_duplicates('node_id')
  node=unary_union([Point(r.x_m,r.y_m) for _,r in ns.iterrows()]);polygon=poly[vid]
  geos[(vid,context)]=(road,node,polygon)
  geometry_registry.append(dict(village_id=vid,scope_key=context,edge_ids=json.dumps(sorted(eds)),sites=json.dumps(sorted(sites)),physical_union_length_m=road.length,node_count=len(ns),village_area_m2=polygon.area))
  if context in ['MAIN','STRICT_D']:local=p.loc[p.village_id.eq(vid)&p.geometry_scope.eq(context)]
  else:local=op.loc[op.observation_key.eq(context)]
  for radius in [10,20,30]:
   ck=(vid,tuple(sorted(eds)),tuple(sorted(sites)),radius)
   if ck not in cache:
    b=road.buffer(radius,quad_segs=256);s=node.buffer(radius,quad_segs=256);union=b.union(s);cl=union.intersection(polygon)
    hi=road.buffer(radius,quad_segs=512).union(node.buffer(radius,quad_segs=512)).intersection(polygon)
    delta=abs(hi.area-cl.area);rel=delta/hi.area if hi.area else None
    cache[ck]=(b,s,union,cl,hi,delta,rel)
   b,s,union,cl,hi,delta,rel=cache[ck]
   area.append(dict(village_id=vid,scope_key=context,radius_m=radius,physical_line_union_m=road.length,original_village_area_m2=polygon.area,
    uncut_road_area_m2=b.area,uncut_survey_area_m2=s.area,uncut_union_area_m2=union.area,
    clipped_road_area_m2=b.intersection(polygon).area,clipped_survey_area_m2=s.intersection(polygon).area,
    road_only_area_m2=b.difference(s).intersection(polygon).area,survey_only_area_m2=s.difference(b).intersection(polygon).area,
    overlap_area_m2=b.intersection(s).intersection(polygon).area,clipped_union_area_m2=cl.area,outside_village_area_m2=union.area-cl.area,
    area_share=cl.area/polygon.area,area_qualified=bool(rel is not None and rel<=1e-4)))
   precision.append(dict(village_id=vid,scope_key=context,radius_m=radius,quad_segs=256,independent_quad_segs=512,high_precision_area_m2=hi.area,absolute_area_difference_m2=delta,relative_area_difference=rel,threshold=1e-4))
   for _,r in local.loc[local.radius_m.eq(radius)].iterrows():
    pt=points[r.event_key];covered=polygon.covers(pt);nr=road.distance(pt)<=radius;nt=node.distance(pt)<=radius;exact=nr or nt
    saved=r.near_selected_scope if context in ['MAIN','STRICT_D'] else r.observation_specific_union_nearby
    alignment.append(dict(event_key=r.event_key,village_id=vid,scope_key=context,radius_m=radius,original_polygon_covers=covered,
     exact_road_near=nr,exact_survey_near=nt,saved_near=saved,exact_union_near=exact,saved_flag_matches_exact=bool(saved==exact),
     compatible_near=covered and exact,polygon_buffer_covers=cl.covers(pt),approximate_buffer_boundary_difference=bool((covered and exact)!=cl.covers(pt)),
     original_membership_changed=False,qualification='Conditional continuous-distance numerator / converged approximate area; no reliable road attribution'))
 table(D4/'scope_geometry_definition_registry.csv',geometry_registry)
 ar=pd.DataFrame(area);al=pd.DataFrame(alignment)
 table(D4/'geometry_union_area_registry.csv',ar);table(D4/'geometry_buffer_precision_audit.csv',precision)
 table(D4/'numerator_denominator_alignment_registry.csv',al)
 assert al.saved_flag_matches_exact.all(),'Source candidate IDs do not support exact observation geometry'
 rcp(D4,6,[D4/'geometry_union_area_registry.csv',D4/'geometry_buffer_precision_audit.csv',D4/'numerator_denominator_alignment_registry.csv'],'SCI with matched numerator and area scopes')
 # SCI all-year, annual, exact observation year+clock+first-party; unknown retained.
 sci=[]
 for _,a in ar.iterrows():
  vid=a.village_id;scope=a.scope_key
  aligned=al.loc[al.village_id.eq(vid)&al.scope_key.eq(scope)&al.radius_m.eq(a.radius_m)].merge(core[['event_key','source_year','first_party_group','exact_AM_07_09','exact_PM_17_19']],on='event_key',validate='one_to_one')
  if scope in ['MAIN','STRICT_D']:regimes=[('ALL_2024_2025',aligned)]+[(f'YEAR_{yr}',aligned.loc[aligned.source_year.eq(yr)]) for yr in [2024,2025]]
  else:
   o=obs.loc[obs.observation_key.eq(scope)].iloc[0];h=aligned.loc[aligned.source_year.eq(o.calendar_year)]
   h=h.loc[h.exact_AM_07_09 if o.window=='07-09' else h.exact_PM_17_19]
   vehicle='SMALL' if o.metric.endswith('SMALL') else 'MC'
   regimes=[('OBS_YEAR_CLOCK_ALL_VEHICLES',h),('OBS_YEAR_CLOCK_FIRST_PARTY',h.loc[h.first_party_group.eq(vehicle)]),('OBS_YEAR_CLOCK_UNKNOWN_VEHICLE',h.loc[h.first_party_group.eq('UNKNOWN')])]
  for regime,h in regimes:
   compatible=h.loc[h.original_polygon_covers];N=len(compatible);near=int(compatible.exact_union_near.sum());ok=N>0 and a.area_qualified and a.area_share>0
   sci.append(dict(village_id=vid,scope_key=scope,radius_m=a.radius_m,regime=regime,original_subgroup_events=len(h),
    incompatible_events=int((~h.original_polygon_covers).sum()),N=N,N_near=near,A_m2=a.original_village_area_m2,A_near_m2=a.clipped_union_area_m2,
    P_near=near/N if N else None,P_area=a.area_share,SCI=(near/N)/a.area_share if ok else None,
    qualification='CONDITIONAL_AREA_ALIGNED' if ok else 'NA_ZERO_OR_UNQUALIFIED_DENOMINATOR',sparse_N_lt10=N<10,
    missing_reason='' if ok else 'N=0 or unqualified/zero area',not_exposure_accident_rate=True))
 table(D4/'spatial_concentration_index_registry.csv',sci)
 # Metadata and field-limited address availability, no address contents exported.
 sem=[]
 for fn in ['taipei_crashes_2024_2025_standardized_schema.json','taipei_crash_spatial_assignment_2024_2025_schema.json']:
  schema=read(K/'data/processed'/fn)
  cols=schema.get('columns',[])
  if isinstance(cols,list):
   for c in cols:
    if any(x in c.get('name','') for x in ['location_text','road_shape','action_code','coordinate','position_code']):
     sem.append(dict(schema=fn,field=c['name'],definition=c.get('definition'),basis=c.get('basis'),new_road_semantic_qualification=False,
      reason='Existing description/code is not certified physical-road identity; source transcription details unknown'))
  sem.append(dict(schema=fn,field='CRS',definition=json.dumps(schema.get('crs',{}),ensure_ascii=False),basis='Original schema',new_road_semantic_qualification=False,reason='Working datum remains uncertified'))
 addr=[];keys=set(ev.event_key)
 for chunk in pd.read_csv(K/'data/processed/taipei_crashes_2024_2025_standardized.csv',usecols=['record_id','source_year','accident_location_text'],dtype=str,keep_default_na=False,chunksize=15000):
  z=chunk.loc[chunk.record_id.isin(keys)];addr.extend(dict(year=r.source_year,nonempty=bool(str(r.accident_location_text).strip())) for _,r in z.iterrows())
 assert len(addr)==755
 table(D4/'original_schema_semantics_review.csv',sem)
 table(D4/'location_text_availability_review.csv',pd.DataFrame(addr).groupby('year').agg(events=('nonempty','size'),nonempty=('nonempty','sum')).reset_index().assign(road_name_attribution_qualified=False,reason='Accident-location text exists but no reliable road-name identity definition; no lexical matching or address export'))
 # Reference values are comparison-only after actual results are saved.
 refs=[];vs=pd.DataFrame(vs)
 reference={'6300600008':[16,21,23],'6300600011':[9,23,28],'6300400010':[51,60,67],'6300400025':[24,30,32],'6300300012':[7,8,10],'6300300014':[15,16,16],'6300300041':[41,50,56]}
 for vid,values in reference.items():
  for radius,expected in zip([10,20,30],values):
   actual=int(vs.loc[vs.village_id.eq(vid)&vs.geometry_scope.eq('MAIN')&vs.radius_m.eq(radius),'NEAR_SELECTED_SCOPE'].iloc[0])
   refs.append(dict(item='village_near',village_id=vid,radius_m=radius,external_reference=expected,actual=actual,difference=actual-expected))
 for col,values in [('multiple_family',[568,643,656]),('parallel',[104,364,464]),('grade',[69,124,170])]:
  for radius,expected in zip([10,20,30],values):
   actual=int(dg.loc[dg.geometry_scope.eq('MAIN')&dg.radius_m.eq(radius)&dg.original_class.eq('AMBIGUOUS'),col].sum())
   refs.append(dict(item=col,village_id='',radius_m=radius,external_reference=expected,actual=actual,difference=actual-expected))
 aud=pd.DataFrame(aud);actual=int(aud.loc[aud.case_role.eq('D')&aud.regime.eq('SAME_YEAR_AND_CLOCK'),'different_rows'].iloc[0])
 refs.append(dict(item='D_difference_event_observation_radius_same_year_clock',village_id='6300300041',radius_m=None,external_reference=98,actual=actual,difference=actual-98))
 table(D4/'external_review_numeric_reconciliation.csv',refs)
 rcp(D4,7,[D4/'spatial_concentration_index_registry.csv',D4/'original_schema_semantics_review.csv',D4/'external_review_numeric_reconciliation.csv'],'Presentation / saved-output notebook / independent verification')
 print('RCP02-07 complete',len(op),'event-observation-radius rows;',len(ar),'areas;',len(sci),'SCI scopes')
if __name__=='__main__':main()
