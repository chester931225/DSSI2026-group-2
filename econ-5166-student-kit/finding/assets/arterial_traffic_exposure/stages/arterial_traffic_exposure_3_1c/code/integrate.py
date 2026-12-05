"""New cumulative version only: inherited observations plus qualified bounded additions."""
from common import *
import shapely as sh,geopandas as gp
def main():
 assert not (O/'evidence/integration_complete.json').exists()
 for p in [P/'evidence/eligible_segment_observations.csv',P/'evidence/segment_identity_annotations.csv',P/'evidence/original_edge_geometry.csv',GAP/'environment_whitelist_456.csv']:pinned(p)
 oldobs=rows(P/'evidence/eligible_segment_observations.csv');newobs=rows(O/'evidence/new_observations.csv');oldseg=rows(P/'evidence/segment_identity_annotations.csv');newvalid={r['segment_id'] for r in newobs};newseg=[r for r in rows(O/'reinforcement_segment_registry.csv') if r['segment_id'] in newvalid];segments=oldseg+newseg;assert len({r['segment_id'] for r in segments})==len(segments)
 obs=list(oldobs);oids={r['observation_id'] for r in oldobs};duplicates=[]
 for r in newobs:
  if r['observation_id'] in oids:duplicates.append({'observation_id':r['observation_id'],'decision':'Existing accepted source context not duplicated'});continue
  oids.add(r['observation_id']);obs.append(r)
 table('evidence/cumulative_observations.csv',obs);table('updated_cumulative_segment_registry.csv',segments);table('evidence/duplicate_observation_review.csv',duplicates,['observation_id','decision'])
 eg={r['directed_edge_id']:sh.from_wkt(r['geometry_wkt']) for r in rows(P/'evidence/original_edge_geometry.csv')};er={r['directed_edge_id']:r for r in rows(P/'evidence/original_edge_geometry.csv')}
 for r in rows(O/'evidence/accepted_new_segment_edges.csv'):
  if r['accepted_segment_id'] not in newvalid:continue
  eid=r['directed_edge_id'];g=sh.from_wkt(r['geometry_wkt'])
  if eid in eg:assert g.equals_exact(eg[eid],1e-6),'Original same-edge geometry differs'
  else:eg[eid]=g;er[eid]=r
 table('evidence/cumulative_original_edge_geometry.csv',[dict(er[e],geometry_wkt=g.wkt) for e,g in eg.items()])
 bd=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp',columns=['CPTVID','geometry']);assert len(bd)==456 and bd.crs.to_epsg()==3826;geo={str(r.CPTVID):r.geometry for _,r in bd.iterrows()};vids=list(geo);gg=list(geo.values());tree=sh.STRtree(gg);bound=collections.defaultdict(list)
 for i,k in tree.query(gg,predicate='intersects').T:
  if i>=k:continue
  line=union([gg[i].boundary.intersection(gg[k].boundary)])
  if line.length:bound[vids[i]].append(line);bound[vids[k]].append(line)
 shared={v:union(bound[v]) for v in vids};ev={};ee=[]
 for eid,g in eg.items():
  for i in tree.query(g,predicate='intersects'):
   v=vids[i];inc=union([g.intersection(gg[i])]);eff=inc.difference(shared[v]);
   if inc.length<=0:continue
   ev[eid,v]={'inc':inc,'eff':eff};ee.append({'directed_edge_id':eid,'village_id':v,'inclusive_m':inc.length,'effective_m':eff.length,'shared_boundary_m':inc.length-eff.length,'effective_geometry_wkt':eff.wkt,'inclusive_geometry_wkt':inc.wkt})
 table('evidence/cumulative_edge_village_geometry.csv',ee)
 def effective(v,es):return union([ev[e,v]['eff'] for e in es if (e,v) in ev]).length
 obsby=collections.defaultdict(list)
 for r in obs:obsby[r['version'],r['logical_pair_id']].append(r)
 comps=[]
 for (ver,pair),rr in obsby.items():
  defs=[('Q2',metric,win,[x for x in rr if x['calendar_year']=='2024' and x['metric']==metric and x['window']==win],[x for x in rr if x['calendar_year']=='2025' and x['metric']==metric and x['window']==win]) for metric,win in itertools.product([SMALL,MOTO],['07-09','17-19'])]
  defs += [('Q3',metric,year,[x for x in rr if x['calendar_year']==year and x['metric']==metric and x['window']=='07-09'],[x for x in rr if x['calendar_year']==year and x['metric']==metric and x['window']=='17-19']) for metric,year in itertools.product([SMALL,MOTO],['2024','2025'])]
  defs += [('Q4',year,win,[x for x in rr if x['calendar_year']==year and x['window']==win and x['metric']==SMALL],[x for x in rr if x['calendar_year']==year and x['window']==win and x['metric']==MOTO]) for year,win in itertools.product(['2024','2025'],['07-09','17-19'])]
  for q,m,w,aa,bb in defs:
   passed=False;common=set();ids=[]
   if aa and bb:
    assert len(aa)==len(bb)==1;a,b=aa[0],bb[0];common=set(j(a['original_directed_edge_ids']))&set(j(b['original_directed_edge_ids']));same_dir=all(a[k]==b[k] for k in ['direction','upstream_approach','downstream_approach']);same_date=j(a['endpoint_date_regime'])==j(b['endpoint_date_regime']);samebook=all(a[k]==b[k] for k in ['upstream_source_SHA','downstream_source_SHA']);passed=bool(common and same_dir and yes(a['dates_known']) and yes(b['dates_known']) and (q=='Q2' or same_date) and (q!='Q4' or samebook));ids=[a['observation_id'],b['observation_id']]
   comps.append({'version':ver,'logical_pair_id':pair,'Q_type':q,'metric_or_year':m,'window_or_year':w,'qualified':passed,'observation_ids':ids,'common_directed_edge_ids':sorted(common),'NA_reason':'' if passed else 'Missing one accepted scope or common edges/direction/date/workbook context; not zero'})
 table('updated_comparison_qualification.csv',comps)
 vm={r['village_id']:r for r in rows(GAP/'environment_whitelist_456.csv')};origmaster={r['village_id']:r for r in rows(P/'village_traffic_eligibility_456.csv')};byv=collections.defaultdict(list);long=[]
 for o in obs:
  es=set(j(o['original_directed_edge_ids']));vv={v for e,v in ev if e in es}
  for v in vv:
   inc=union([ev[e,v]['inc'] for e in es if (e,v) in ev]).length;eff=effective(v,es)
   r=dict(o,village_id=v,district_name=vm[v]['district_name'],village_name=vm[v]['village_name'],effective_length_m=eff,inclusive_length_m=inc,shared_boundary_length_m=inc-eff,original_104=yes(vm[v]['original_104']));long.append(r)
   if eff>0:byv[v].append(r)
 table('updated_village_segment_activity_long.csv',long)
 # Reconcile inherited physical geometry without treating new paths as replacements.
 reconciliation=[]
 for v in vids:
  es={e for r in byv[v] if r['origin']!='ATER3.1C' and r['version']=='Urban_surface_candidate' for e in j(r['original_directed_edge_ids'])};oldlength=effective(v,es);expected=float(origmaster[v]['updated_positive_geometry_m']);assert abs(oldlength-expected)<1e-5,(v,oldlength,expected)
  reconciliation.append({'village_id':v,'original104':yes(vm[v]['original_104']),'original_effective_m':expected,'inherited_recomputed_effective_m':oldlength,'difference_m':oldlength-expected,'original_Q1_Q7':{q:yes(origmaster[v][q]) for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']},'old_qualification_unchanged':True})
 table('original_104_preservation_registry.csv',[r for r in reconciliation if r['original104']]);table('evidence/all456_inherited_geometry_reconciliation.csv',reconciliation)
 qedges={q:collections.defaultdict(set) for q in ['Q2','Q3','Q4']}
 for r in comps:
  if not r['qualified']:continue
  es=set(r['common_directed_edge_ids'])
  for v in {v for e,v in ev if e in es}:
   if effective(v,es)>0:qedges[r['Q_type']][v,r['version']].update(es)
 info={};scope=collections.defaultdict(lambda:collections.defaultdict(list))
 def evidence(rr,local=False):
  z={k:set() for k in ['pair','edge','endpoint','source','road','workbook','date','window']}
  for r in rr:
   z['pair'].add(r['logical_pair_id']);z['edge'].update(j(r['original_directed_edge_ids']) if local else [e for e in j(r['original_directed_edge_ids']) if (e,r['village_id']) in ev and ev[e,r['village_id']]['eff'].length>0]);z['endpoint'].update(j(r['endpoint_identity']));z['source'].update([r['upstream_source_id'],r['downstream_source_id']]);z['road'].add(r['road_family']);z['workbook'].update([r['upstream_source_SHA'],r['downstream_source_SHA']]);z['date'].update(j(r['upstream_date'])+j(r['downstream_date']));z['window'].add(r['window'])
  return z
 for v in vids:
  info[v]=evidence(byv[v])
  for o in byv[v]:
   if o['version']=='Urban_surface_candidate':scope[(o['version'],str(o['calendar_year']),o['metric'],o['window'],o['road_family'],o['direction'],json.dumps(j(o['endpoint_date_regime']),ensure_ascii=False))][v].append(o)
 def direct(a,b):return any(a[k]&b[k] for k in ['pair','edge','endpoint','source'])
 bad={r['canonical_source_id'] for r in rows(P/'noninteger_native_source_review.csv')}|{r['canonical_source_id'] for batch in ['A','B','C','D'] if (O/f'evidence/native_{batch}.csv').exists() for r in rows(O/f'evidence/native_{batch}.csv') if yes(r['requires_noninteger_source_review'])};peers=collections.defaultdict(set);peerrows=[]
 for sk,vv in scope.items():
  for v,w in itertools.combinations(sorted(vv),2):
   a,b=evidence(vv[v],True),evidence(vv[w],True)
   if direct(a,b):continue
   peers[v].add(w);peers[w].add(v);aa=[r for r in vv[v] if not ({r['upstream_source_id'],r['downstream_source_id']}&bad)];bb=[r for r in vv[w] if not ({r['upstream_source_id'],r['downstream_source_id']}&bad)];remain=bool(aa and bb and not direct(evidence(aa,True),evidence(bb,True)))
   peerrows.append({'village_a':v,'village_b':w,'comparison_scope':sk,'a_observation_ids':sorted({r['observation_id'] for r in vv[v]}),'b_observation_ids':sorted({r['observation_id'] for r in vv[w]}),'a_source_ids':sorted(a['source']),'b_source_ids':sorted(b['source']),'direct_shared_in_scope':False,'remains_after_excluding_unresolved_native_sources':remain,'statistical_independence':False})
 table('updated_q6_comparable_peer_registry.csv',peerrows,['village_a','village_b','comparison_scope','a_observation_ids','b_observation_ids','a_source_ids','b_source_ids','direct_shared_in_scope','remains_after_excluding_unresolved_native_sources','statistical_independence'])
 sharedv=collections.defaultdict(set);deps=[]
 for v,w in itertools.combinations(sorted(vids),2):
  a,b=info[v],info[w];common={k:sorted(a[k]&b[k]) for k in a};cls='D' if not a['source'] or not b['source'] else 'C' if direct(a,b) else 'B' if common['road'] else 'A'
  if cls=='C':sharedv[v].add(w);sharedv[w].add(v)
  deps.append({'village_a':v,'village_b':w,'dependency_type':cls,'shared_logical_pairs':common['pair'],'shared_original_directed_edge_count':len(common['edge']),'shared_endpoint_approaches':common['endpoint'],'shared_source_ids':common['source'],'shared_workbook_SHA':common['workbook'],'shared_road_families':common['road'],'Q6_compatible_scope_exists':w in peers[v],'A_or_Q6_statistically_independent':False})
 table('updated_shared_source_dependency.csv',deps)
 master=[];coverage=[]
 for v in sorted(vids):
  urban=[r for r in byv[v] if r['version']=='Urban_surface_candidate'];es={e for r in urban for e in j(r['original_directed_edge_ids'])};inc=union([ev[e,v]['inc'] for e in es if (e,v) in ev]).length;eff=effective(v,es);orig=yes(vm[v]['original_104']);new=not orig and eff>10
  q={'Q1':bool(urban),'Q2':bool(qedges['Q2'][v,'Urban_surface_candidate']),'Q3':bool(qedges['Q3'][v,'Urban_surface_candidate']),'Q4':bool(qedges['Q4'][v,'Urban_surface_candidate']),'Q5':bool(sharedv[v]),'Q6':bool(peers[v])};q['Q7']=(orig or bool(urban)) and not(q['Q2'] and q['Q3'] and q['Q4'])
  # Preserve an existing aggregation-failure diagnostic if present; do not manufacture a global score.
  old_q7=yes(origmaster[v]['Q7']);old_missing=not all(yes(origmaster[v][q]) for q in ['Q2','Q3','Q4'])
  if old_q7 and not old_missing:q['Q7']=True
  r={**vm[v],'original_104':orig,'new_eligible':new,'updated_union':orig or new,'candidate_group':'ORIGINAL_104' if orig else 'NEW_ELIGIBLE' if new else 'MICRO_FRAGMENT_ONLY' if eff>0 else 'NO_ELIGIBLE_PROXY','updated_effective_m':eff,'updated_inclusive_m':inc,'updated_shared_boundary_m':inc-eff,'micro_fragment_warning':0<eff<=10,'updated_road_families':sorted({x['road_family'] for x in urban}),'updated_logical_pairs':sorted({x['logical_pair_id'] for x in urban}),'updated_dates':sorted(info[v]['date']),'updated_windows':sorted(info[v]['window']),'Q6_peer_ids':sorted(peers[v]),'shared_source_other_villages':len(sharedv[v]),**q,'actual_monitored_length_m':None,'annual_exposure':None,'full_directional_flow_qualified':False,'selected_final_case':False}
  for qq in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:r['original_'+qq]=yes(origmaster[v][qq])
  master.append(r)
  for ver,phase,metric in itertools.product(VERS,['ORIGINAL','NEW','UNION'],['ANY_NATIVE',SMALL,MOTO]):
   rr=[x for x in byv[v] if x['version']==ver and (phase=='UNION' or (x['origin']=='ATER3.1C')==(phase=='NEW')) and (metric=='ANY_NATIVE' or x['metric']==metric)];ids={e for x in rr for e in j(x['original_directed_edge_ids'])};ef=effective(v,ids);il=union([ev[e,v]['inc'] for e in ids if (e,v) in ev]).length;coverage.append({'village_id':v,'version':ver,'phase':phase,'metric':metric,'effective_line_union_m':ef,'inclusive_line_union_m':il,'shared_boundary_line_m':il-ef,'no_monitored_coverage_claim':True})
 table('updated_village_eligibility_456.csv',master);table('new_candidate_village_registry.csv',[r for r in master if r['new_eligible']],list(master[0]));table('updated_village_geometry_coverage.csv',coverage)
 cand={r['village_id'] for r in master if r['updated_union']};original={r['village_id'] for r in master if r['original_104']};bypair=collections.defaultdict(list)
 for r in peerrows:bypair[r['village_a'],r['village_b']].append(r)
 prs=[]
 for (v,w),rr in sorted(bypair.items()):
  group='ORIGINAL_104_BOTH' if v in original and w in original else 'ORIGINAL_TO_NEW' if (v in original and w in cand-original) or (w in original and v in cand-original) else 'NEW_BOTH' if v in cand-original and w in cand-original else 'INCLUDES_OUTSIDE_UPDATED_POOL_MICRO'
  prs.append({'village_a':v,'village_b':w,'district_a':vm[v]['district_name'],'name_a':vm[v]['village_name'],'district_b':vm[w]['district_name'],'name_b':vm[w]['village_name'],'pool_relationship':group,'both_updated_union':v in cand and w in cand,'original_scope_rows':len(rr),'remains_after_excluding_unresolved_sources':any(r['remains_after_excluding_unresolved_native_sources'] for r in rr),'roads':sorted({r['comparison_scope'][4] for r in rr}),'years':sorted({r['comparison_scope'][1] for r in rr}),'statistical_independence':False})
 table('updated_q6_unique_village_pairs.csv',prs,['village_a','village_b','district_a','name_a','district_b','name_b','pool_relationship','both_updated_union','original_scope_rows','remains_after_excluding_unresolved_sources','roads','years','statistical_independence'])
 oldpairs={tuple(sorted([r['village_a'],r['village_b']])) for r in rows(GAP/'q6_unique_village_pairs.csv')};assert oldpairs<=set(bypair),'Inherited Q6 scopes must remain; audit rather than replace if not'
 summary=[]
 for ver,phase in itertools.product(VERS,['ORIGINAL','NEW','UNION']):
  rr=[r for r in obs if r['version']==ver and (phase=='UNION' or (r['origin']=='ATER3.1C')==(phase=='NEW'))];ids={e for r in rr for e in j(r['original_directed_edge_ids'])};co=[r for r in coverage if r['version']==ver and r['phase']==phase and r['metric']=='ANY_NATIVE'];summary.append({'version':ver,'phase':phase,'roads':len({r['road_family'] for r in rr}),'logical_directed_pairs':len({r['logical_pair_id'] for r in rr}),'small_pairs':len({r['logical_pair_id'] for r in rr if r['metric']==SMALL}),'motorcycle_pairs':len({r['logical_pair_id'] for r in rr if r['metric']==MOTO}),'physical_line_union_m':union([eg[e] for e in ids]).length,'positive_effective_villages':sum(r['effective_line_union_m']>0 for r in co),'gt10_villages':sum(r['effective_line_union_m']>10 for r in co),'full_flow_segments':0,'actual_monitored_length_m':None})
 table('reinforcement_before_after_comparison.csv',summary)
 save('evidence/integration_complete.json',{'old_observations':len(oldobs),'added_observations':len(obs)-len(oldobs),'original104':len(original),'new_eligible':len(cand-original),'updated_union':len(cand),'updated_Q_counts':{q:sum(r[q] for r in master) for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']},'Q6_all_unique_pairs':len(prs),'Q6_pool_groups':dict(collections.Counter(r['pool_relationship'] for r in prs)),'all_village_dependency_rows':len(deps),'source_bounded_count':len(load(O/'station_year_review_ledger.json')['reviewed'])});print(load(O/'evidence/integration_complete.json'))
if __name__=='__main__':main()
