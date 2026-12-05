"""Fixed456 geometry, conservative scoped aggregation and transparent Q1-Q7."""
from control import *
from qualify_segments import j,yes,number
import collections,itertools,math
import geopandas as gpd
from shapely import STRtree,union_all,from_wkt

def lines(g):
 if g.is_empty:return []
 if g.geom_type in ('LineString','LinearRing'):return [g]
 if hasattr(g,'geoms'):return [x for z in g.geoms for x in lines(z)]
 return []
def main():
 assert not (OUT/'evidence/villages_complete.json').exists()
 meta=rows(OUT/'evidence/village_environment_whitelist.csv');vm={r['village_id']:r for r in meta};assert len(vm)==456
 bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');assert bd.crs.to_epsg()==3826 and len(bd)==456
 geo={str(r.CPTVID):r.geometry for _,r in bd.iterrows()};assert set(vm)==set(geo)
 vids=list(geo);gg=list(geo.values());tree=STRtree(gg);bound=collections.defaultdict(list)
 for i,g in enumerate(gg):
  for k in tree.query(g,predicate='intersects'):
   if k<=i:continue
   ll=lines(g.boundary.intersection(gg[k].boundary))
   if ll:bound[vids[i]].extend(ll);bound[vids[k]].extend(ll)
 shared={v:union_all(bound[v]) for v in vids}
 edge_rows=rows(OUT/'evidence/original_edge_geometry.csv');eg={r['directed_edge_id']:from_wkt(r['geometry_wkt']) for r in edge_rows}
 edgeVillage={};ev=[];vg=collections.defaultdict(set)
 for eid,g in eg.items():
  for i in tree.query(g,predicate='intersects'):
   v=vids[i];inside=union_all(lines(g.intersection(gg[i])));inc=inside.length
   if inc<=0:continue
   effective=inside.difference(shared[v]);eff=effective.length
   edgeVillage[(eid,v)]={'inclusive':inside,'effective':effective,'shared':inc-eff};vg[v].add(eid)
   ev.append({'directed_edge_id':eid,'village_id':v,'inclusive_m':inc,'effective_m':eff,'shared_boundary_m':inc-eff})
 table('evidence/original_edge_village_lengths.csv',ev)
 segments={s['segment_id']:s for s in rows(OUT/'evidence/segment_identity_annotations.csv')}
 obs=rows(OUT/'evidence/eligible_segment_observations.csv')
 def eids(o):return j(o['original_directed_edge_ids'])
 def commonLength(v,ids):return union_all([edgeVillage[(e,v)]['effective'] for e in ids if (e,v) in edgeVillage]).length
 sl=collections.defaultdict(list)
 for r in rows(C/'cumulative_segment_village_lengths.csv'):sl[r['segment_id']].append(r)
 long=[];byv=collections.defaultdict(list);ag=collections.defaultdict(list)
 for o in obs:
  for r in sl[o['segment_id']]:
   v=r['village_id'];length=float(r['effective_m']);inc=float(r['inclusive_m'])
   if inc<=0:continue
   z=dict(o,village_id=v,district_id=v[:5],district_name=vm[v]['district_name'],village_name=vm[v]['village_name'],
    effective_length_m=length,inclusive_length_m=inc,shared_boundary_length_m=float(r['shared_boundary_m']),shared_boundary_flag=float(r['shared_boundary_m'])>1e-7,
    original_104=vm[v]['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT',micro_fragment_warning=0<length<=10,
    source_dependency_flag='NOT_ASSESSED_INDEPENDENT; SEE_PAIR_REGISTRY')
   recompute=commonLength(v,eids(o));assert abs(length-recompute)<1e-5,('Original length changed',o['segment_id'],v,length,recompute)
   long.append(z)
   if length>0:
    byv[v].append(z)
    key=(v,o['version'],o['calendar_year'],o['metric'],o['window'],o['road_family'],o['direction'],o['endpoint_date_regime'])
    ag[key].append(o)
 table('village_segment_traffic_activity_long.csv',long)
 aggregates=[];failures=[]
 for key,oo in sorted(ag.items()):
  v,ver,year,metric,win,road,direction,dates=key;edgeclaims=collections.defaultdict(dict)
  for o in oo:
   for eid in eids(o):
    if (eid,v) in edgeVillage and edgeVillage[(eid,v)]['effective'].length>0:edgeclaims[eid][o['source_pair']]=o
  conflicts={e:list(claim) for e,claim in edgeclaims.items() if len(claim)>1}
  gs=[edgeVillage[(e,v)]['effective'] for e in edgeclaims];denom=sum(g.length for g in gs);physical=union_all(gs).length
  overlap=max(0,denom-physical);reason=''
  if conflicts:reason='Different endpoint proxy pairs claim identical original directed edges; no average/first/high/low selection'
  elif overlap>1e-7:reason='Geometrically coincident distinct original directed edges; length weighting would double count'
  elif denom<=0:reason='No positive effective original-edge length'
  weighted=sum(edgeVillage[(e,v)]['effective'].length*float(next(iter(claim.values()))['endpoint_average_proxy']) for e,claim in edgeclaims.items())/denom if not reason else ''
  z={'village_id':v,'district_name':vm[v]['district_name'],'village_name':vm[v]['village_name'],'version':ver,'calendar_year':year,'metric':metric,'window':win,
   'road_family':road,'direction':direction,'endpoint_date_regime':dates,'village_stratum_proxy':weighted,'unique_directed_edge_length_m':denom,
   'nonduplicated_effective_line_union_m':physical,'coincident_length_difference_m':overlap,'original_directed_edge_ids':sorted(edgeclaims),
   'source_pair_ids':sorted({o['source_pair'] for o in oo}),'observation_ids':sorted({o['observation_id'] for o in oo}),
   'status':'NA_AMBIGUOUS_AGGREGATION' if reason else 'QUALIFIED_LIMITED_CORRIDOR_DIRECTION_DATE_STRATUM','missing_reason':reason,
   'single_village_global_score':'NOT_CREATED','unit':'native_source_action_events_per_2h; length-weighted local proxy, not road total'}
  aggregates.append(z)
  if reason:failures.append(dict(z,conflicting_original_edge_claims=conflicts))
 table('village_traffic_activity_proxy.csv',aggregates)
 table('village_aggregation_failure_registry.csv',failures,list(aggregates[0])+['conflicting_original_edge_claims'])
 # Q2/Q3/Q4 use the common original directed edges, not broad ANY_NATIVE geometry.
 compare={k:rows(OUT/f) for k,f in [('Q2','cross_year_comparability_registry.csv'),('Q3','am_pm_comparability_registry.csv'),('Q4','vehicle_comparability_registry.csv')]}
 qedges={q:collections.defaultdict(set) for q in compare};qdetail=[]
 for q,rr in compare.items():
  for r in rr:
   if not yes(r['qualified']):continue
   es=set(j(r['common_directed_edge_ids']))
   for v in set().union(*(set(x for e,x in edgeVillage if e==eid) for eid in es)):
    lm=commonLength(v,es)
    if lm>0:
     qedges[q][(v,r['version'])].update(es);qdetail.append({'village_id':v,'Q_type':q,'version':r['version'],'logical_pair_id':r['logical_pair_id'],
      'metric_or_year':r['metric_or_year'],'window_or_year':r['window_or_year'],'common_effective_length_m':lm,'common_directed_edge_ids':sorted(es),'observation_ids':j(r['observation_ids'])})
 table('evidence/village_comparison_eligibility_evidence.csv',qdetail)
 # Entire456 pairs: direct shared native/count/endpoint/path evidence is not independence.
 info={};scopes=collections.defaultdict(lambda:collections.defaultdict(list))
 for v in vids:
  oo=byv[v];d={k:set() for k in ['pair','edge','endpoint','source','workbook','road','date','window']}
  for o in oo:
   d['pair'].add(o['logical_pair_id']);d['edge'].update(e for e in eids(o) if (e,v) in edgeVillage and edgeVillage[(e,v)]['effective'].length>0)
   d['endpoint'].update(j(o['endpoint_identity']));d['source'].update([o['upstream_source_id'],o['downstream_source_id']]);d['workbook'].update([o['upstream_source_SHA'],o['downstream_source_SHA']]);d['road'].add(o['road_family']);d['date'].update(j(o['upstream_date'])+j(o['downstream_date']));d['window'].add(o['window'])
   if o['version']=='Urban_surface_candidate':
    sk=(o['version'],o['calendar_year'],o['metric'],o['window'],o['road_family'],o['direction'],o['endpoint_date_regime']);scopes[sk][v].append(o)
  info[v]=d
 def direct(a,b):return any(a[k]&b[k] for k in ['pair','edge','endpoint','source'])
 peers=collections.defaultdict(set);peer_evidence=[]
 for sk,vv in scopes.items():
  for v,w in itertools.combinations(sorted(vv),2):
   def local(oo):
    d={k:set() for k in ['pair','edge','endpoint','source']}
    for o in oo:
     d['pair'].add(o['logical_pair_id']);d['edge'].update(eids(o));d['endpoint'].update(j(o['endpoint_identity']));d['source'].update([o['upstream_source_id'],o['downstream_source_id']])
    return d
   if not direct(local(vv[v]),local(vv[w])):
    peers[v].add(w);peers[w].add(v);peer_evidence.append({'village_a':v,'village_b':w,'comparison_scope':sk,'direct_shared_sources_in_scope':False,'same_corridor':True,'interpretation':'Q6 compatible scope only; not statistical independence'})
 table('evidence/compatible_peer_comparison_scopes.csv',peer_evidence,['village_a','village_b','comparison_scope','direct_shared_sources_in_scope','same_corridor','interpretation'])
 pairrows=[];shared_villages=collections.defaultdict(set)
 for v,w in itertools.combinations(sorted(vids),2):
  a,b=info[v],info[w];common={k:sorted(a[k]&b[k]) for k in a}
  cls='D' if not a['source'] or not b['source'] else 'C' if direct(a,b) else 'B' if common['road'] else 'A'
  if cls=='C':shared_villages[v].add(w);shared_villages[w].add(v)
  pairrows.append({'village_a':v,'village_b':w,'dependency_type':cls,'shared_road_family':common['road'],'shared_logical_pair_ids':common['pair'],
   'shared_original_directed_edge_count':len(common['edge']),'shared_station_approach_endpoints':common['endpoint'],'shared_native_source_ids':common['source'],
   'shared_workbook_SHA':common['workbook'],'shared_date_labels':common['date'],'shared_windows':common['window'],
   'Q6_compatible_scope_exists':w in peers[v],'physical_effective_geometry_overlap_m':union_all([edgeVillage[(e,v)]['effective'] for e in info[v]['edge'] if (e,v) in edgeVillage]).intersection(union_all([edgeVillage[(e,w)]['effective'] for e in info[w]['edge'] if (e,w) in edgeVillage])).length if cls=='C' else '',
   'scope':'OVERALL all versions/years/modes/windows; Q6 uses separate matched stratum','A_means_statistical_independence':False})
 table('village_pair_source_dependency.csv',pairrows)
 # One456 master; qualification types overlap, no sorting or final selection.
 master=[];qregistry=[];coverage=[]
 for v in sorted(vids):
  base=vm[v];oo=byv[v];urban=[o for o in oo if o['version']=='Urban_surface_candidate'];orig=base['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'
  q={'Q1':bool(urban),'Q2':bool(qedges['Q2'][(v,'Urban_surface_candidate')]),'Q3':bool(qedges['Q3'][(v,'Urban_surface_candidate')]),'Q4':bool(qedges['Q4'][(v,'Urban_surface_candidate')]),'Q5':bool(shared_villages[v]),'Q6':bool(peers[v])}
  q['Q7']=(orig or bool(urban)) and (not(q['Q2'] and q['Q3'] and q['Q4']) or any(r['village_id']==v for r in failures))
  allids=set(e for o in urban for e in eids(o));length=commonLength(v,allids)
  row={**base,'district_id':v[:5],'district_id_definition':'Fixed CPTVID first5 operational key; not asserted official district-code scheme','original_104':orig,
   'updated_positive_geometry_m':length,'nonmicro_warning_gt10':length>10,'micro_fragment_warning':0<length<=10,
   'qualified_road_families':sorted({o['road_family'] for o in urban}),'qualified_logical_pairs':sorted({o['logical_pair_id'] for o in urban}),
   'qualified_years':sorted({o['calendar_year'] for o in urban}),'qualified_metrics':sorted({o['metric'] for o in urban}),'qualified_windows':sorted({o['window'] for o in urban}),
   'Q6_compatible_peer_village_ids':sorted(peers[v]),'direct_shared_other_villages':len(shared_villages[v]),'Q_types':[k for k,val in q.items() if val],**q,
   'eligibility_status':'LIMITED_NATIVE_DATA_QUALIFICATION_ONLY' if q['Q1'] else 'NO_QUALIFIED_NATIVE_GEOMETRY_IN_FIXED_PILOT',
   'missing_reason':'' if q['Q1'] else 'No accepted positive-effective path here; unknown actual traffic/monitoring, not zero',
   'actual_monitored_length_m':'','annual_exposure':'','full_directional_flow_qualified':False,'selected_final_case':False}
  master.append(row)
  for k,value in q.items():qregistry.append({'village_id':v,'original_104':orig,'qualification_type':k,'qualified':value,'definition':load(OUT/'ATER_3_1_Eligibility_Protocol.json')['eligibility_types'][k],'overlap_allowed':True,'ranking_or_case_selected':False})
  for ver in VERS:
   vv=[o for o in oo if o['version']==ver]
   selectors=[('ANY_NATIVE','ALL','ALL',vv)]
   for metric in [SMALL,MOTO]:
    selectors.append((metric,'ALL','ALL',[o for o in vv if o['metric']==metric]))
    for year in ['2024','2025']:
     selectors.append((metric,year,'ALL',[o for o in vv if o['metric']==metric and o['calendar_year']==year]))
     for win in ['07-09','17-19']:selectors.append((metric,year,win,[o for o in vv if o['metric']==metric and o['calendar_year']==year and o['window']==win]))
   for metric,year,win,rr in selectors:
    ids=set(e for o in rr for e in eids(o));gs=[edgeVillage[(e,v)]['effective'] for e in ids if (e,v) in edgeVillage];igs=[edgeVillage[(e,v)]['inclusive'] for e in ids if (e,v) in edgeVillage]
    ll=union_all(gs).length;il=union_all(igs).length
    den=number(base.get(ver+'_effective_length_m','')) if ver!='Urban_surface_candidate' else None
    coverage.append({'village_id':v,'district_name':base['district_name'],'village_name':base['village_name'],'original_104':orig,'version':ver,'metric':metric,'calendar_year':year,'window':win,
     'effective_line_union_m':ll,'inclusive_line_union_m':il,'shared_boundary_line_m':il-ll,'original_directed_edge_sum_effective_m':sum(g.length for g in gs),'road_denominator_m':den,
     'geometry_proxy_coverage':ll/den if den and den>0 else '', 'coverage_over_100pct_warning':bool(den and den>0 and ll/den>1),
     'coverage_NA_reason':'Urban final adopted denominator remains unqualified' if den is None else 'Zero denominator' if den==0 else '',
     'ANY_METRIC_ANY_WINDOW_cross_year_common_edge_m':commonLength(v,qedges['Q2'][(v,ver)]),'ANY_METRIC_ANY_YEAR_AM_PM_common_edge_m':commonLength(v,qedges['Q3'][(v,ver)]),
     'ANY_YEAR_ANY_WINDOW_two_vehicle_common_edge_m':commonLength(v,qedges['Q4'][(v,ver)]),'actual_monitored_coverage':'','interpretation':'Nonduplicated native-proxy geometry; comparison fields explicitly union all modes/windows. Scoped comparison lengths are separately recorded, not monitored coverage.'})
 table('village_traffic_eligibility_456.csv',master);table('village_traffic_eligibility_original_104.csv',[r for r in master if r['original_104']]);table('village_eligibility_type_registry.csv',qregistry)
 table('village_geometry_coverage_registry.csv',coverage)
 save('evidence/villages_complete.json',{'created':NOW,'villages':len(master),'original_104':sum(r['original_104'] for r in master),'original_Base6_positive':sum(yes(r['original_Base6_positive']) for r in master),
  'long_rows':len(long),'scoped_proxy_rows':len(aggregates),'aggregation_NA_rows':len(failures),'all_unordered_village_pairs':len(pairrows),'Q_counts':{q:sum(r[q] for r in master) for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']},
  'after_geometry_positive':sum(r['updated_positive_geometry_m']>0 for r in master),'after_gt10':sum(r['updated_positive_geometry_m']>10 for r in master),'new_case_selections':0})
 print(load(OUT/'evidence/villages_complete.json'))

if __name__=='__main__':main()
