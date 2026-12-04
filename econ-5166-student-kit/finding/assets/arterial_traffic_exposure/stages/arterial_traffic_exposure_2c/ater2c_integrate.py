"""Immutable predecessor carry-forward plus new qualified original-edge unions."""
from ater2c_common import *
from ater2c_network import geodata
import geopandas as gp,shapely as sh
VERS=['Base6','Expanded8','Urban_surface_candidate'];METRICS=['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE'];STAGES=['ATER2','ATER2B','BEFORE','ATER2C','UNION']
ASSESS=METRICS+['ANY_NATIVE'];metric_suffix=lambda m:'small' if m==METRICS[0] else 'motorcycle' if m==METRICS[1] else 'any'
def code(site):return site.split('|')[1] if site else ''
def main():
 if (OUT/'integration_complete.json').exists():raise RuntimeError('Integration already completed')
 oldsegs=rows(B/'expanded_arterial_segment_registry.csv');oldobs=[r for r in rows(B/'expanded_proxy_observation_comparisons.csv') if r['status']=='A_NATIVE_STRATUM_PROXY'];oldgm=dict(zip((g:=gp.read_file(B/'expanded_proxy_paths.gpkg')).segment_id,g.geometry));cs={r['segment_id']:r for r in rows(OUT/'central_corridor_segment_registry.csv')};cg=gp.read_file(OUT/'central_proxy_paths.gpkg');cgm=dict(zip(cg.segment_id,cg.geometry));segs={};obs=[];gm={}
 for r in oldsegs:
  if r['segment_id'] not in {o['segment_id'] for o in oldobs}:continue
  rr=r.copy();rr['directed_pair_id']='|'.join([r['version'],r['corridor'],r['upstream_site']+'>'+r['downstream_site'],r.get('upstream_approach','')+'>'+r.get('downstream_approach','')])
  if not r.get('upstream_approach'):rr['directed_pair_id']=r['segment_id'] # Preserve historical original direction identity exactly.
  segs[r['segment_id']]=rr;gm[r['segment_id']]=oldgm[r['segment_id']]
 for o in oldobs:obs.append(dict(**o,directed_pair_id=segs[o['segment_id']]['directed_pair_id']))
 for o in rows(OUT/'central_proxy_observation_comparisons.csv'):
  sid=o['segment_id'];segs[sid]=dict(**cs[sid],origin='ATER2C');gm[sid]=cgm[sid];obs.append(dict(**o,origin='ATER2C',status='A_NATIVE_STRATUM_PROXY',source_metric_ids=j([o['upstream_source_id'],o['downstream_source_id']]),unobserved_branches_zero_assumed=False))
 # One row per exact stage/version/source pair/year/window/metric, independent of geometry count.
 keyed={}
 for o in obs:
  key=(o['origin'],o['version'],o['directed_pair_id'],o['calendar_year'],o['window'],o['metric'],tuple(j(o['source_metric_ids'])));assert key not in keyed,'Duplicate source observation';keyed[key]=o
 table('cumulative_arterial_segment_registry.csv',list(segs.values()));table('cumulative_proxy_observations.csv',obs)
 gp.GeoDataFrame([dict(segment_id=s,version=segs[s]['version'],corridor=segs[s]['corridor'],origin=segs[s]['origin'],geometry=g) for s,g in gm.items()],crs=3826).to_file(OUT/'cumulative_proxy_paths.gpkg',layer='retained_original_spans',driver='GPKG')
 bd,vg,tree,shared=geodata();city=sh.union_all(vg);oldv={r['village_id']:r for r in rows(B/'expanded_village_case_readiness.csv')};sl=[];vbyseg=collections.defaultdict(list)
 for sid,g in gm.items():
  for i in tree.query(g,predicate='intersects'):
   line=union([g.intersection(vg[i])]);inc=line.length
   if inc<=0:continue
   bound=union([line.intersection(shared[i])]).length;eff=union([line.difference(shared[i])]).length;r=dict(segment_id=sid,directed_pair_id=segs[sid]['directed_pair_id'],origin=segs[sid]['origin'],version=segs[sid]['version'],corridor=segs[sid]['corridor'],village_id=bd.iloc[i]['vid'],effective_m=eff,inclusive_m=inc,shared_boundary_m=bound,micro_under10m_warning=0<eff<10);sl.append(r);vbyseg[sid].append(r)
 table('cumulative_segment_village_lengths.csv',sl)
 def selected(stage,ver,metric=None,year=None):return [o for o in obs if o['version']==ver and (stage=='UNION' or stage=='BEFORE' and o['origin'] in ['ATER2','ATER2B'] or o['origin']==stage) and (metric in [None,'ANY_NATIVE'] or o['metric']==metric) and (year is None or o['calendar_year']==year)]
 unions={};lens={};summary=[]
 for ver,stage,metric in itertools.product(VERS,STAGES,ASSESS):
  oo=selected(stage,ver,metric);sids={r['segment_id'] for r in oo};U=union([gm[s].intersection(city) for s in sids]);unions[(ver,stage,metric)]=U;length=[]
  for i in range(456):
   line=union([U.intersection(vg[i])]);length.append((union([line.difference(shared[i])]).length,line.length,union([line.intersection(shared[i])]).length))
  lens[(ver,stage,metric)]=length;assessed=not(stage=='ATER2' and metric==METRICS[1]);nonmicro=[i for i,x in enumerate(length) if x[0]>=10];pairs=collections.defaultdict(set)
  for o in oo:pairs[o['directed_pair_id']].add(o['calendar_year'])
  summary.append(dict(version=ver,stage=stage,metric=metric,assessed=assessed,corridors=sorted({r['corridor'] for r in oo}) if assessed else None,corridor_count=len({r['corridor'] for r in oo}) if assessed else None,qualified_directed_source_pair_groups=len(pairs) if assessed else None,qualified_geometry_records=len(sids) if assessed else None,proxy_original_line_union_m=U.length if assessed else None,positive_effective_villages=sum(x[0]>0 for x in length) if assessed else None,nonmicro_candidate_villages=len(nonmicro) if assessed else None,candidate_districts=sorted(set(bd.iloc[i].TNAME for i in nonmicro)) if assessed else None,candidate_district_count=len(set(bd.iloc[i].TNAME for i in nonmicro)) if assessed else None,dual_year_source_pairs=sum(v=={'2024','2025'} for v in pairs.values()) if assessed else None,full_directional_flow_segments=0,actual_monitored_length_m=None,annual_exposure=None))
 table('expansion_before_after_comparison.csv',summary);table('road_definition_sensitivity_comparison.csv',[r for r in summary if r['stage'] in ['BEFORE','ATER2C','UNION']])
 # Annual geometry qualification is distinct from per-village two-year extent.
 annual={}
 for ver,metric,year in itertools.product(VERS,ASSESS,['2024','2025']):
  sids={o['segment_id'] for o in selected('UNION',ver,metric,year)};U=union([gm[s].intersection(city) for s in sids]);annual[(ver,metric,year)]=[union([union([U.intersection(p)]).difference(shared[i])]).length for i,p in enumerate(vg)]
 defs=read(OUT/'central_urban_definition_protocol.json')['definitions'];core_members=collections.defaultdict(list)
 for d in defs:
  for sid,s in segs.items():
   anchors=d['road_endpoint_code_sets'].get(s['corridor'],False)
   if anchors is not False and (anchors is None or code(s['upstream_site']) in anchors and code(s['downstream_site']) in anchors):core_members[d['core_name']].append(sid)
 deps=[];source_to_sids=collections.defaultdict(set)
 for o in obs:
  for source in j(o['source_metric_ids']):source_to_sids[source].add(o['segment_id'])
 for sid,s in segs.items():
  oo=[o for o in obs if o['segment_id']==sid];sources=sorted({x for o in oo for x in j(o['source_metric_ids'])});vids=[r['village_id'] for r in vbyseg[sid]]
  deps.append(dict(segment_id=sid,directed_pair_id=s['directed_pair_id'],origin=s['origin'],version=s['version'],corridor=s['corridor'],compatible_village_ids=vids,village_count=len(vids),source_metric_ids=sources,source_workbook_sha256=sorted({x.split('|')[0] for x in sources}),other_segments_sharing_source=sorted({ss for x in sources for ss in source_to_sids[x]}-{sid}),years=sorted({o['calendar_year'] for o in oo}),windows=sorted({o['window'] for o in oo}),metrics=sorted({o['metric'] for o in oo}),independent_experiments=None,note='Shared physical paths, endpoints, workbook, years, windows and vehicle strata are dependencies, not independent village experiments.'))
 table('shared_corridor_dependency_registry.csv',deps)
 vrows=[]
 for i,b in bd.iterrows():
  vid=b['vid'];old=oldv[vid];r={k:v for k,v in old.items() if k in ['original_MR','original_Base6_positive','Base6_effective_length_m','Base6_inclusive_length_m','Base6_shared_boundary_length_m','Expanded8_effective_length_m','Expanded8_inclusive_length_m','Expanded8_shared_boundary_length_m','Urban_surface_core_candidate_effective_length_m','Urban_surface_core_candidate_inclusive_length_m','Urban_unreviewed_surface_trunk_effective_length_m','Urban_final_adopted_length_m','named_survey_road_families','same_name_survey_site_proxies']};r.update(village_id=vid,district_name=b.TNAME,village_name=b.VNAME)
  for ver,stage,metric in itertools.product(VERS,STAGES,ASSESS):
   prefix=ver+'_'+stage+'_'+metric_suffix(metric);x=lens[(ver,stage,metric)][i];assessed=not(stage=='ATER2' and metric==METRICS[1])
   for suffix,v in zip(['effective_m','inclusive_m','shared_boundary_m'],x):r[prefix+'_'+suffix]=v if assessed else None
  for ver,metric,year in itertools.product(VERS,ASSESS,['2024','2025']):r[ver+'_UNION_'+metric_suffix(metric)+'_'+year+'_effective_m']=annual[(ver,metric,year)][i]
  ss=[s for s in segs if any(z['village_id']==vid for z in vbyseg[s]) and segs[s]['version']=='Urban_surface_candidate'];oo=[o for o in obs if o['segment_id'] in ss];eff=r['Urban_surface_candidate_UNION_any_effective_m'];before=r['Urban_surface_candidate_BEFORE_any_effective_m'];r.update(qualified_proxy_segment_ids=ss,shared_corridors=sorted({segs[s]['corridor'] for s in ss}),source_metric_ids=sorted({x for o in oo for x in j(o['source_metric_ids'])}),core_area_candidates=[d['core_name'] for d in defs if set(ss)&set(core_members[d['core_name']])],date_window_pairs=[dict(year=o['calendar_year'],window=o['window'],upstream=j(o['upstream_dates']),downstream=j(o['downstream_dates'])) for o in oo],previous_nonmicro_candidate=before>=10,new_nonmicro_candidate=eff>=10 and before<10,micro_span_under10m_warning=0<eff<10,shared_boundary_proxy=r['Urban_surface_candidate_UNION_any_shared_boundary_m']>0,warning_is_selection_threshold=False,final_case_selected=False,full_directional_flow_qualified_length_m=None,actual_monitored_length_m=None,annual_coverage=None,case_readiness='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT' if eff>=10 else 'MICRO_OR_BOUNDARY_ONLY' if ss else 'NO_QUALIFIED_PROXY_IN_BOUNDED_REVIEW')
  for ver in VERS:
   denom=float(r['Base6_effective_length_m'] if ver=='Base6' else r['Expanded8_effective_length_m'] if ver=='Expanded8' else r['Urban_surface_core_candidate_effective_length_m']);r[ver+'_UNION_proxy_to_SHP_road_length_ratio']=r[ver+'_UNION_any_effective_m']/denom if denom>0 else None
  r['ratio_note']='PBF proxy span/SHP selected road length: different source geometry and measurement; not monitored coverage, may exceed1; denominator0=NA.';r['NA_policy']='0 means no positive qualified geometry in finite review only; true traffic, monitoring and annual exposure unknown.';vrows.append(r)
 table('cumulative_village_case_readiness.csv',vrows)
 cores=[];core_geometry=[]
 for d in defs:
  for ver,stage,metric in itertools.product(VERS,['BEFORE','ATER2C','UNION'],ASSESS):
   oo=[o for o in selected(stage,ver,metric) if o['segment_id'] in core_members[d['core_name']]];sid={o['segment_id'] for o in oo};U=union([gm[s].intersection(city) for s in sid]);vv=[]
   for i in tree.query(U,predicate='intersects'):
    eff=union([union([U.intersection(vg[i])]).difference(shared[i])]).length
    if eff>0:vv.append((i,eff))
   nonmicro=[i for i,l in vv if l>=10];pairs=collections.defaultdict(set)
   for o in oo:pairs[o['directed_pair_id']].add(o['calendar_year'])
   sourceids={x for o in oo for x in j(o['source_metric_ids'])};sharedsources={x for x in sourceids if len(source_to_sids[x])>1};cores.append(dict(core_name=d['core_name'],version=ver,stage=stage,metric=metric,definition=d,qualified_corridors=sorted({o['corridor'] for o in oo}),directed_source_pairs=len(pairs),dual_year_pairs=sum(y=={'2024','2025'} for y in pairs.values()),proxy_original_line_union_m=U.length,positive_village_ids=[bd.iloc[i]['vid'] for i,l in vv],nonmicro_village_ids=[bd.iloc[i]['vid'] for i in nonmicro],nonmicro_village_names=[bd.iloc[i].TNAME+bd.iloc[i].VNAME for i in nonmicro],nonmicro_villages=len(nonmicro),years=sorted({o['calendar_year'] for o in oo}),windows=sorted({o['window'] for o in oo}),source_metric_ids=sorted(sourceids),shared_source_fraction=len(sharedsources)/len(sourceids) if sourceids else None,full_directional_flow_segments=0,actual_monitored_length_m=None,official_area_boundary=None,limitations='Named anchor corridor only; general straight events, not all core streets, commercial intensity or synchronized volume. Definitions overlap; do not sum cores.'))
   if not U.is_empty:core_geometry.append(dict(core_name=d['core_name'],version=ver,stage=stage,metric=metric,geometry=U))
 table('central_urban_coverage_registry.csv',cores);table('core_area_coverage_before_after.csv',[r for r in cores if r['version']=='Urban_surface_candidate' and r['metric']=='ANY_NATIVE'])
 gp.GeoDataFrame(core_geometry,crs=3826).to_file(OUT/'core_proxy_geometries.gpkg',layer='anchor_corridor_spans',driver='GPKG')
 xids=set(core_members[defs[0]['core_name']]);table('xinyi_core_recovery_registry.csv',[dict(**o,core_name=defs[0]['core_name'],core_definition=defs[0]) for o in rows(OUT/'segment_reconstruction_feasibility.csv') if code(o['upstream_site']) in set(sum(defs[0]['road_endpoint_code_sets'].values(),[])) and code(o['downstream_site']) in set(sum(defs[0]['road_endpoint_code_sets'].values(),[])) and o['corridor'] in defs[0]['road_endpoint_code_sets']])
 tasks=read(OUT/'selected_corridors.json');results=[]
 for t in tasks:
  fam=t['corridor'];oo=[o for o in obs if o['origin']=='ATER2C' and o['version']=='Urban_surface_candidate' and o['corridor']==fam];sid={o['segment_id'] for o in oo};U=union([gm[s].intersection(city) for s in sid]);vv=[]
  for i in tree.query(U,predicate='intersects'):
   l=union([union([U.intersection(vg[i])]).difference(shared[i])]).length
   if l>=10:vv.append(i)
  ff=[r for r in rows(OUT/'central_corridor_failure_registry.csv') if r['corridor']==fam and r['version']=='Urban_surface_candidate'];results.append(dict(corridor=fam,batch=t['batch'],reviewed_station_years=len(t['selected_station_years']),candidate_sites=t['candidate_count'],reviewed_sites=len(t['site_proxies']),qualified_directed_pairs=len({o['directed_pair_id'] for o in oo}),proxy_union_m=U.length,years=sorted({o['calendar_year'] for o in oo}),small=any(o['metric']==METRICS[0] for o in oo),ordinary_motorcycle=any(o['metric']==METRICS[1] for o in oo),nonmicro_village_ids=[bd.iloc[i]['vid'] for i in vv],nonmicro_villages=[bd.iloc[i].TNAME+bd.iloc[i].VNAME for i in vv],new_nonmicro_villages=[bd.iloc[i].TNAME+bd.iloc[i].VNAME for i in vv if not vrows[i]['previous_nonmicro_candidate']],is_existing_road_extension=t['is_existing_road_extension'],qualification='PARTIAL_NATIVE_DIRECTION_PROXY' if oo else 'UNRESOLVED_NO_QUALIFIED_COMMON_CORE',failure_reasons=collections.Counter(r['reason'] for r in ff)))
 table('twelve_corridor_results.csv',results)
 save('integration_complete.json',dict(completed=now(),village_rows=len(vrows),qualified_new_task_count=sum(r['qualified_directed_pairs']>0 for r in results),new_independent_roads=sum(r['qualified_directed_pairs']>0 and not r['is_existing_road_extension'] for r in results),new_nonmicro_villages=[r['district_name']+r['village_name'] for r in vrows if r['new_nonmicro_candidate']],summary_rows=len(summary),new_union_rows=len(obs),full_directional_flow_segments=0));print(read(OUT/'integration_complete.json'))
if __name__=='__main__':main()
