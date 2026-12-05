"""Audit inherited Q6 peer scopes; no new qualification or traffic parsing."""
from common import *
import collections,itertools

def main():
 assert not (O/'evidence/q6_complete.json').exists()
 env={r['village_id']:r for r in localrows(O/'environment_whitelist_456.csv')};master=source(P/'village_traffic_eligibility_456.csv');scopes=source(P/'evidence/compatible_peer_comparison_scopes.csv')
 long=source(P/'village_segment_traffic_activity_long.csv');pairfull={(r['village_a'],r['village_b']):r for r in source(P/'village_pair_source_dependency.csv')}
 bad={r['canonical_source_id'] for r in source(P/'noninteger_native_source_review.csv')};assert len(bad)==2
 index=collections.defaultdict(dict)
 for r in long:
  if num(r['effective_length_m'])<=0:continue
  context=tuple(r[k] for k in ['version','calendar_year','metric','window','road_family','direction','endpoint_date_regime'])
  index[(r['village_id'],context)][r['observation_id']]=r
 def evidence(rr):return {'source':{x for r in rr for x in [r['upstream_source_id'],r['downstream_source_id']]},'endpoint':{x for r in rr for x in arr(r['endpoint_identity'])},'edge':{x for r in rr for x in arr(r['original_directed_edge_ids'])},'pair':{r['logical_pair_id'] for r in rr}}
 audit=[];representations=[]
 for i,s in enumerate(scopes):
  va,vb=s['village_a'],s['village_b'];context=tuple(arr(s['comparison_scope']));aa=list(index[va,context].values());bb=list(index[vb,context].values());assert aa and bb
  ea,eb=evidence(aa),evidence(bb);assert all(not ea[k]&eb[k] for k in ea)
  for a,b in itertools.product(aa,bb):
   srca=[a['upstream_source_id'],a['downstream_source_id']];srcb=[b['upstream_source_id'],b['downstream_source_id']];flag=bool((set(srca)|set(srcb))&bad)
   logical=json.dumps([context[4],context[5],a['logical_pair_id'],b['logical_pair_id']],ensure_ascii=False,separators=(',',':'))
   z={'original_scope_index':i,'village_a':va,'village_b':vb,'district_a':env[va]['district_name'],'name_a':env[va]['village_name'],'district_b':env[vb]['district_name'],'name_b':env[vb]['village_name'],
    'a_original104':yes(env[va]['original_104']),'b_original104':yes(env[vb]['original_104']),'both_original104':yes(env[va]['original_104']) and yes(env[vb]['original_104']),
    'version':context[0],'calendar_year':context[1],'vehicle':context[2],'window':context[3],'road_family':context[4],'direction':context[5],'exact_ordered_endpoint_dates':context[6],
    'a_observation_id':a['observation_id'],'b_observation_id':b['observation_id'],'a_logical_directed_pair':a['logical_pair_id'],'b_logical_directed_pair':b['logical_pair_id'],
    'logical_comparator_pair_id':logical,'a_source_ids':srca,'b_source_ids':srcb,'direct_shared_in_this_scope':False,'overall_dependency_type':pairfull[va,vb]['dependency_type'],
    'uses_unresolved_114EI022_source':flag,'remains_after_excluding_unresolved_sources':not flag,'original_Q6_qualification_unchanged':True,'statistical_independence_claim':False}
   audit.append(z)
   # Count source-lineage representations in the other existing versions, not new peer awards.
   for v in ['Base6','Expanded8','Urban_surface_candidate']:
    cx=(v,*context[1:]);xa=[r for r in index[va,cx].values() if [r['upstream_source_id'],r['downstream_source_id']]==srca];xb=[r for r in index[vb,cx].values() if [r['upstream_source_id'],r['downstream_source_id']]==srcb]
    for u,w in itertools.product(xa,xb):representations.append({'village_a':va,'village_b':vb,'original_scope_index':i,'version':v,'calendar_year':context[1],'vehicle':context[2],'window':context[3],'road_family':context[4],'direction':context[5],'endpoint_dates':context[6],
     'a_segment_id':u['segment_id'],'b_segment_id':w['segment_id'],'a_existing_observation_id':u['observation_id'],'b_existing_observation_id':w['observation_id'],'logical_comparator_pair_id':logical,'no_new_Q6_award':True,'remains_after_excluding_unresolved_sources':not flag})
 table('q6_comparable_peer_audit.csv',audit);table('q6_versioned_lineage_representations.csv',representations)
 bypair=collections.defaultdict(list)
 for r in audit:bypair[(r['village_a'],r['village_b'])].append(r)
 pairs=[];peers=collections.defaultdict(set);survive=collections.defaultdict(set)
 for (va,vb),rr in sorted(bypair.items()):
  good=[r for r in rr if r['remains_after_excluding_unresolved_sources']];peers[va].add(vb);peers[vb].add(va)
  if good:survive[va].add(vb);survive[vb].add(va)
  pairs.append({'village_a':va,'village_b':vb,'district_a':env[va]['district_name'],'village_name_a':env[va]['village_name'],'district_b':env[vb]['district_name'],'village_name_b':env[vb]['village_name'],'both_original104':rr[0]['both_original104'],
   'a_original104':rr[0]['a_original104'],'b_original104':rr[0]['b_original104'],'original_scoped_rows':len(rr),'distinct_logical_comparator_pairs':len({r['logical_comparator_pair_id'] for r in rr}),
   'existing_versioned_representations':sum(r['village_a']==va and r['village_b']==vb for r in representations),'source_exclusion_retained_scoped_rows':len(good),'pair_survives_source_exclusion':bool(good),
   'road_families':sorted({r['road_family'] for r in rr}),'years':sorted({r['calendar_year'] for r in rr}),'vehicles':sorted({r['vehicle'] for r in rr}),'windows':sorted({r['window'] for r in rr}),
   'directions':sorted({r['direction'] for r in rr}),'exact_date_regimes':sorted({r['exact_ordered_endpoint_dates'] for r in rr}),'retained_vehicle_year_window_scopes':sorted({json.dumps([r['vehicle'],r['calendar_year'],r['window'],r['direction'],r['exact_ordered_endpoint_dates']],ensure_ascii=False) for r in good}),
   'overall_dependency_type':rr[0]['overall_dependency_type'],'statistically_independent':False})
 table('q6_unique_village_pairs.csv',pairs)
 originalQ6={r['village_id'] for r in master if yes(r['Q6'])};assert originalQ6==set(peers) and len(originalQ6)==12;assert sum(yes(env[v]['original_104']) for v in originalQ6)==11
 identities=[]
 for v in sorted(originalQ6):identities.append({'village_id':v,'district_name':env[v]['district_name'],'village_name':env[v]['village_name'],'original104':yes(env[v]['original_104']),'original_Q6':True,
  'unique_peer_ids':sorted(peers[v]),'unique_peer_count':len(peers[v]),'original104_peer_count':sum(yes(env[x]['original_104']) for x in peers[v]),'outside_original104_peer_ids':sorted(x for x in peers[v] if not yes(env[x]['original_104'])),
  'source_exclusion_peer_ids':sorted(survive[v]),'source_exclusion_retained_peer_count':len(survive[v]),'no_final_case_selection':True})
 table('q6_candidate_identity_registry.csv',identities)
 stats={r['feature']:r for r in localrows(O/'village_environment_distribution_comparison.csv') if r['group']=='ALL456'};binlookup={(r['village_id'],r['feature']):r for r in localrows(O/'village_environment_bin_assignments.csv')};comparison=[]
 for pair in pairs:
  a,b=pair['village_a'],pair['village_b']
  for f,(label,unit) in FEATURES.items():
   x,y=num(env[a][f]),num(env[b][f]);sd=num(stats[f]['SD']);diff=x-y;ba=binlookup[a,f]['common_full456_bin'];bb=binlookup[b,f]['common_full456_bin']
   comparison.append({'village_a':a,'village_b':b,'both_original104':pair['both_original104'],'feature':f,'label':label,'unit':unit,'a_value':x,'b_value':y,'a_minus_b':diff,'absolute_difference':abs(diff),'full456_SD':sd,'standardized_signed_difference':diff/sd if sd>0 else math.nan,'standardized_absolute_difference':abs(diff)/sd if sd>0 else math.nan,'a_full456_quantile_bin':ba,'b_full456_quantile_bin':bb,'same_full456_bin':bool(ba and ba==bb),'interpretation':'Feature-wise diagnostic only; equal quantile/bin does not establish environmental matching, causality or independent flows; no composite score'})
 table('q6_peer_environment_similarity.csv',comparison)
 save('evidence/q6_complete.json',{'created':NOW,'all_Q6_villages':12,'original104_Q6_villages':11,'unique_unordered_village_pairs':len(pairs),'pairs_both_original104':sum(r['both_original104'] for r in pairs),
  'original_scoped_comparator_rows':len(scopes),'expanded_observation_combinations':len(audit),'unique_logical_comparator_pairs':len({r['logical_comparator_pair_id'] for r in audit}),
  'unique_inherited_directed_segments_used':len({r[k] for r in audit for k in ['a_logical_directed_pair','b_logical_directed_pair']}),'existing_versioned_lineage_rows':len(representations),'version_counts':dict(collections.Counter(r['version'] for r in representations)),
  'rows_using_unresolved_sources':sum(r['uses_unresolved_114EI022_source'] for r in audit),'retained_pairs_after_source_exclusion':sum(r['pair_survives_source_exclusion'] for r in pairs),'retained_both_original104_pairs_after_exclusion':sum(r['both_original104'] and r['pair_survives_source_exclusion'] for r in pairs),'original_Q6_modified':False})
 print(load(O/'evidence/q6_complete.json'))

if __name__=='__main__':main()
