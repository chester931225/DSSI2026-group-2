"""Check strict local strata for duplicate edge claims, preserving inherited Q definitions."""
from common import *
import shapely as sh
def main():
 assert not (O/'evidence/scope_consistency_complete.json').exists()
 ev={(r['directed_edge_id'],r['village_id']):sh.from_wkt(r['effective_geometry_wkt']) for r in rows(O/'evidence/cumulative_edge_village_geometry.csv')};groups=collections.defaultdict(list)
 for r in rows(O/'updated_village_segment_activity_long.csv'):
  if float(r['effective_length_m'])>0:groups[(r['village_id'],r['version'],r['calendar_year'],r['metric'],r['window'],r['road_family'],r['direction'],json.dumps(j(r['endpoint_date_regime']),ensure_ascii=False))].append(r)
 failures=[];checks=[]
 for key,rr in groups.items():
  claims=collections.defaultdict(set);v=key[0]
  for r in rr:
   for e in j(r['original_directed_edge_ids']):
    if (e,v) in ev and ev[e,v].length>0:claims[e].add(tuple(j(r['source_pair'])))
  conflicts={e:list(x) for e,x in claims.items() if len(x)>1};gs=[ev[e,v] for e in claims];overlap=max(0,sum(g.length for g in gs)-union(gs).length);reason='Different source pairs claim the same original directed edge' if conflicts else 'Coincident distinct directed-edge geometries would duplicate local weight' if overlap>1e-7 else ''
  check={'village_id':v,'scope':key[1:],'unique_edge_claims':len(claims),'physical_overlap_m':overlap,'ambiguous_weighted_aggregation':bool(reason),'reason':reason,'no_global_score_created':True};checks.append(check)
  if reason:failures.append(dict(check,conflicts=conflicts))
 assert not failures,'Updated Q7 must account for any new local aggregation conflict before delivery'
 table('updated_village_aggregation_scope_audit.csv',checks);table('updated_village_aggregation_conflict_registry.csv',failures,['village_id','scope','unique_edge_claims','physical_overlap_m','ambiguous_weighted_aggregation','reason','no_global_score_created','conflicts'])
 master=rows(O/'updated_village_eligibility_456.csv');qq=[]
 for group,sub in [('ALL456',master),('ORIGINAL104',[r for r in master if yes(r['original_104'])]),('NEW_ELIGIBLE',[r for r in master if yes(r['new_eligible'])]),('UPDATED_UNION',[r for r in master if yes(r['updated_union'])])]:
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:qq.append({'group':group,'N':len(sub),'Q_type':q,'original_qualification_n':sum(yes(r['original_'+q]) for r in sub),'updated_qualification_n':sum(yes(r[q]) for r in sub),'original_results_not_overwritten':True,'qualifications_overlap_not_rank':True})
 table('eligibility_types_before_after.csv',qq)
 save('evidence/scope_consistency_complete.json',{'local_strata':len(checks),'ambiguous_aggregation_NA':len(failures),'single_village_composite_score':False,'raw_sources_reparsed':False});print(load(O/'evidence/scope_consistency_complete.json'))
if __name__=='__main__':main()
