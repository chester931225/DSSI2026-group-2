"""Saved qualifications -> original-edge union,456 village/dependency inventories."""
from ater2b_common import *
from ater2b_network import geodata
import shapely as sh,geopandas as gp,math
def main():
 segments=[];obs=[];gg=[]
 for batch in ['A','B','R']:
  sr=rows(OUT/f'qualified_segments_batch_{batch}.csv');oo=rows(OUT/f'proxy_observation_comparisons_batch_{batch}.csv');g=gp.read_file(OUT/f'qualified_cores_batch_{batch}.gpkg');gm=dict(zip(g.segment_id,g.geometry))
  for r in sr:
   r['origin']='ATER2B';r['geometry_available']=r['segment_id'] in gm;segments.append(r)
   if r['geometry_available']:gg.append(dict(segment_id=r['segment_id'],version=r['version'],corridor=r['corridor'],origin='ATER2B',geometry=gm[r['segment_id']]))
  obs.extend([dict(origin='ATER2B',**r) for r in oo])
 oldobs=rows(A2/'segment_reconstruction_feasibility.csv');oldgeo=gp.read_file(A2/'pilot_candidate_paths.gpkg');oldgm=dict(zip(oldgeo.segment_id,oldgeo.geometry));oldmeta=rows(A2/'directional_traffic_qualification.csv');qid={r['id']+'|'+r['metric']:r['source_sha256']+'|'+r['approach']+'|'+r['start']+'|'+r['metric'] for r in oldmeta}
 oldsegments={r['segment_id']:r for r in rows(A2/'arterial_segment_registry.csv')}
 for sid in sorted({r['segment_id'] for r in oldobs if r['category']=='A'}):
  r=oldsegments[sid];segments.append(dict(segment_id=sid,version=r['version'],corridor=r['corridor'],origin='ATER2',upstream_site=r['upstream_site_proxy'],downstream_site=r['downstream_site_proxy'],geometry_available=True,core_length_m=r['network_length_m'],retained_original_node_ids=r['original_node_ids'],eligible_native_observation_rows=sum(o['segment_id']==sid and o['category']=='A' for o in oldobs),geometry_status='PREDECESSOR_OPERATIONAL_ORIGINAL_PATH_UNCHANGED'));gg.append(dict(segment_id=sid,version=r['version'],corridor=r['corridor'],origin='ATER2',geometry=oldgm[sid]))
 for o in oldobs:
  if o['category']!='A':continue
  ids=[qid[x+'|'+o['metric']] for x in j(o['upstream_source_ids'])+j(o['downstream_source_ids'])]
  obs.append(dict(origin='ATER2',segment_id=o['segment_id'],version=o['version'],corridor=o['corridor'],calendar_year=o['calendar_year'],window=o['window'],metric=o['metric'],status='A_NATIVE_STRATUM_PROXY',source_metric_ids=ids,upstream_value=o['upstream_value'],downstream_value=o['downstream_value'],upstream_dates=o['upstream_dates'],downstream_dates=o['downstream_dates'],unit=o['unit'],mean_proxy=o['adjacent_observation_mean'],downstream_minus_upstream=o['downstream_minus_upstream'],synchronous_observation='UNRESOLVED',full_directional_flow_qualification='UNRESOLVED'))
 table('expanded_arterial_segment_registry.csv',segments);table('expanded_proxy_observation_comparisons.csv',obs);table('roosevelt_alternative_segment_registry.csv',[r for r in segments if r['origin']=='ATER2B' and r['corridor']=='羅斯福路'])
 G=gp.GeoDataFrame(gg,geometry='geometry',crs=3826);G.to_file(OUT/'expanded_proxy_paths.gpkg',layer='original_proxy_spans',driver='GPKG');gm=dict(zip(G.segment_id,G.geometry))
 bd,vg,tree,shared=geodata();city=sh.union_all(vg);vv={r['village_id']:r for r in rows(A2/'village_case_readiness.csv')};allA=[r for r in obs if r['status']=='A_NATIVE_STRATUM_PROXY'];lengths=[];deps=[];vrows=[];summary=[]
 bysid=collections.defaultdict(list)
 for r in allA:bysid[r['segment_id']].append(r)
 for sid,oo in bysid.items():
  g=gm[sid];vids=[]
  for i in tree.query(g,predicate='intersects'):
   line=union([g.intersection(vg[i])]);incl=line.length
   if not incl:continue
   bound=union([line.intersection(shared[i])]).length;effective=union([line.difference(shared[i])]).length;vid=bd.iloc[i]['vid'];vids.append(vid)
   lengths.append(dict(segment_id=sid,origin=oo[0]['origin'],version=oo[0]['version'],corridor=oo[0]['corridor'],village_id=vid,inclusive_m=incl,effective_m=effective,shared_boundary_m=bound,micro_span_under10m_warning=0<effective<10,warning_is_case_selection_threshold=False))
  deps.append(dict(segment_id=sid,origin=oo[0]['origin'],version=oo[0]['version'],corridor=oo[0]['corridor'],compatible_village_ids=vids,village_count=len(vids),source_metric_ids=sorted({x for o in oo for x in j(o['source_metric_ids'])}),year_window_metric_rows=len(oo),independent_traffic_experiments=None,note='Shared source endpoints, versions,vehicle strata and same paths are dependent; no multiplication into independent village experiments'))
 table('expanded_segment_village_lengths.csv',lengths);table('shared_corridor_dependency_registry.csv',deps)
 for i,b in bd.iterrows():
  vid=b['vid'];old=vv[vid];row=dict(village_id=vid,district_name=b.TNAME,village_name=b.VNAME,original_MR=old['original_MR'],original_Base6_positive=old['original_Base6_positive'])
  for k in ['Base6_effective_length_m','Base6_inclusive_length_m','Base6_shared_boundary_length_m','Expanded8_effective_length_m','Expanded8_inclusive_length_m','Expanded8_shared_boundary_length_m','Urban_surface_core_candidate_effective_length_m','Urban_surface_core_candidate_inclusive_length_m','Urban_unreviewed_surface_trunk_effective_length_m','Urban_final_adopted_length_m','named_survey_road_families','same_name_survey_site_proxies']:
   row[k]=old[k]
  for ver in ['Base6','Expanded8','Urban_surface_candidate']:
   for stage in ['ATER2','ATER2B','UNION']:
    for metric in ['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE']:
     sid={r['segment_id'] for r in allA if r['version']==ver and (stage=='UNION' or r['origin']==stage) and r['metric']==metric};g=union([gm[s].intersection(city) for s in sid]);line=union([g.intersection(vg[i])]);effective=union([line.difference(shared[i])]).length;inclusive=line.length;bound=union([line.intersection(shared[i])]).length;prefix=ver+'_'+stage+('_small' if metric.endswith('SMALL') else '_motorcycle')
     # Prior motorcycle was not assessed, not a measured zero; new finite Pilot absence is a countable inventory zero.
     for suffix,value_ in [('effective_m',effective),('inclusive_m',inclusive),('shared_boundary_m',bound)]:row[prefix+'_'+suffix]=None if stage=='ATER2' and metric.endswith('MOTORCYCLE') else value_
  urban='Urban_surface_candidate';small=row[urban+'_UNION_small_effective_m'];new=row[urban+'_ATER2B_small_effective_m'];prev=row[urban+'_ATER2_small_effective_m'];ls=[r for r in lengths if r['version']==urban and r['village_id']==vid];ids=sorted({r['segment_id'] for r in ls});corrs=sorted({r['corridor'] for r in ls});oo=[r for r in allA if r['segment_id'] in ids]
  row.update(qualified_proxy_segment_ids=ids,shared_corridors=corrs,source_metric_ids=sorted({x for r in oo for x in j(r['source_metric_ids'])}),date_window_pairs=[dict(year=r['calendar_year'],window=r['window'],upstream=j(r['upstream_dates']),downstream=j(r['downstream_dates'])) for r in oo],has_shared_boundary_proxy=any(float(r['shared_boundary_m'])>0 for r in ls),micro_span_under10m_warning=0<small<10,warning_is_selection_threshold=False,new_nonmicro_candidate=small>=10 and prev<10,previous_nonmicro_candidate=prev>=10,case_readiness='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT' if small>=10 else 'MICRO_OR_BOUNDARY_ONLY_REVIEW' if small>0 or ids else 'NO_QUALIFIED_PROXY_IN_FIXED_PILOT',full_directional_flow_qualified_length_m=None,actual_monitored_length_m=None,annual_coverage=None,final_case_selected=False,NA_policy='Zero denotes finite Pilot qualified geometry absence only. True flow/coverage unknown; predecessor motorcycle not assessed remains NA.')
  vrows.append(row)
 table('expanded_village_case_readiness.csv',vrows)
 for ver,stage,metric in itertools.product(['Base6','Expanded8','Urban_surface_candidate'],['ATER2','ATER2B','UNION'],['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE']):
  sid={r['segment_id'] for r in allA if r['version']==ver and (stage=='UNION' or r['origin']==stage) and r['metric']==metric};g=union([gm[s].intersection(city) for s in sid]);prefix=ver+'_'+stage+('_small' if metric.endswith('SMALL') else '_motorcycle');positive=[r for r in vrows if r[prefix+'_effective_m'] is not None and r[prefix+'_effective_m']>0];nonmicro=[r for r in positive if r[prefix+'_effective_m']>=10]
  summary.append(dict(version=ver,stage=stage,metric=metric,assessed=not(stage=='ATER2' and metric.endswith('MOTORCYCLE')),qualified_directed_source_pair_groups=len(sid) if not(stage=='ATER2' and metric.endswith('MOTORCYCLE')) else None,corridors=sorted({r['corridor'] for r in allA if r['segment_id'] in sid}),proxy_original_line_union_m=g.length if not(stage=='ATER2' and metric.endswith('MOTORCYCLE')) else None,positive_effective_villages=len(positive),nonmicro_candidate_villages=len(nonmicro),candidate_districts=sorted({r['district_name'] for r in nonmicro}),full_directional_flow_segments=0,actual_monitored_length_m=None,annual_coverage=None))
 for r in summary:
  if not r['assessed']:r.update(positive_effective_villages=None,nonmicro_candidate_villages=None,candidate_districts=None,corridors=None)
 table('expansion_before_after_comparison.csv',summary)
 save('integration_complete.json',dict(completed=now(),reviewed_station_years=len(read(OUT/'station_year_review_ledger.json')),corridors_with_new_native_proxy=sorted({r['corridor'] for r in allA if r['origin']=='ATER2B' and r['version']=='Urban_surface_candidate'}),new_nonmicro_villages=[r['district_name']+r['village_name'] for r in vrows if r['new_nonmicro_candidate']],new_nonmicro_districts=sorted({r['district_name'] for r in vrows if r['new_nonmicro_candidate']}),union_nonmicro_villages=[r['district_name']+r['village_name'] for r in vrows if r['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'],summary_rows=len(summary),village_rows=len(vrows)))
 print(read(OUT/'integration_complete.json'))
if __name__=='__main__':main()
