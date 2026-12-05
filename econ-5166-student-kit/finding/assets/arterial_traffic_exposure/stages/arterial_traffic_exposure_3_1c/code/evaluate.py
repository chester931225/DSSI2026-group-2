"""Compare the new candidate union with fixed original456 environmental support and Q6."""
from common import *
import statistics,bisect
def stats(a):
 if not a:return {k:None for k in ['Mean','Median','SD','Min','Max','P10','P25','P75','P90']}
 def q(p):
  s=sorted(a);h=(len(s)-1)*p;i=int(h);return s[i]+(s[min(i+1,len(s)-1)]-s[i])*(h-i)
 return {'Mean':statistics.mean(a),'Median':statistics.median(a),'SD':statistics.stdev(a) if len(a)>1 else None,'Min':min(a),'Max':max(a),**{'P'+str(p):q(p/100) for p in [10,25,75,90]}}
def main():
 assert not (O/'evidence/evaluation_complete.json').exists()
 master=rows(O/'updated_village_eligibility_456.csv');vm={r['village_id']:r for r in master};features=list(load(GAP/'full456_quantile_cutpoints.json')['cuts']);cuts=load(GAP/'full456_quantile_cutpoints.json')['cuts'];original={r['village_id'] for r in master if yes(r['original_104'])};new={r['village_id'] for r in master if yes(r['new_eligible'])};updated=original|new;allids=set(vm)
 groups={'ORIGINAL_104':original,'NEW_ELIGIBLE':new,'UPDATED_UNION':updated,'ALL_456':allids,'UPDATED_NONCANDIDATE':allids-updated};complement={'ORIGINAL_104':allids-original,'NEW_ELIGIBLE':allids-new,'UPDATED_UNION':allids-updated,'ALL_456':set(),'UPDATED_NONCANDIDATE':updated};summary=[];quant=[];assign=[]
 for f in features:
  olo=min(float(vm[v][f]) for v in original);ohi=max(float(vm[v][f]) for v in original)
  for v in sorted(vm):assign.append({'village_id':v,'feature':f,'value':vm[v][f],'fixed_full456_bin':bisect.bisect_left(cuts[f],float(vm[v][f]))+1,'ORIGINAL_104':v in original,'NEW_ELIGIBLE':v in new,'UPDATED_UNION':v in updated})
  for name,ids in groups.items():
   a=[float(vm[v][f]) for v in ids];b=[float(vm[v][f]) for v in complement[name]];sa,sb=stats(a),stats(b);den=math.sqrt((sa['SD']**2+sb['SD']**2)/2) if sa['SD'] is not None and sb['SD'] is not None else None;smd=(sa['Mean']-sb['Mean'])/den if den and den>0 else None
   summary.append({'feature':f,'group':name,'N':len(a),**sa,'SMD_vs_complement':smd,'complement_N':len(b),'SMD_definition':'Group minus its named complement / sqrt((s1²+s2²)/2); fullcity/empty/singleton/zeroSD NA, no significance','below_exact_original_min_n':sum(x<olo for x in a),'above_exact_original_max_n':sum(x>ohi for x in a),'below_exact_original_min_ids':sorted(v for v in ids if float(vm[v][f])<olo),'above_exact_original_max_ids':sorted(v for v in ids if float(vm[v][f])>ohi),'original_min_exact':olo,'original_max_exact':ohi,'equal_village_weight':True})
   for i in range(1,6):
    vv={v for v in ids if bisect.bisect_left(cuts[f],float(vm[v][f]))+1==i};full={v for v in allids if bisect.bisect_left(cuts[f],float(vm[v][f]))+1==i};quant.append({'feature':f,'group':name,'bin':i,'row_kind':'FIXED_FULL456_QUINTILE','group_count':len(vv),'group_N':len(ids),'group_fraction':len(vv)/len(ids) if ids else None,'full456_count':len(full),'selected_fraction_within_full_bin':len(vv)/len(full) if full else None,'relative_representation':(len(vv)/len(full))/(len(ids)/456) if full and ids else None,'cutpoints':cuts[f],'structural_empty_full_bin':not bool(full),'no_new_cutpoints_or_equal_size_forcing':True})
 table('environmental_support_before_after.csv',summary);table('quantile_coverage_before_after.csv',quant);table('evidence/fixed_quantile_assignments.csv',assign)
 district=[]
 for d in sorted({r['district_name'] for r in master}):
  vv={v for v in vm if vm[v]['district_name']==d};z={'district_name':d,'all_villages':len(vv),'original_candidates':len(vv&original),'new_candidates':len(vv&new),'updated_candidates':len(vv&updated),'original_within_district_fraction':len(vv&original)/len(vv),'updated_within_district_fraction':len(vv&updated)/len(vv),'original_share_of_pool':len(vv&original)/len(original),'updated_share_of_pool':len(vv&updated)/len(updated),'updated_effective_sum_m':sum(float(vm[v]['updated_effective_m']) for v in vv&updated),'not_independent_city_monitored_length':True}
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:z['original_pool_'+q]=sum(yes(vm[v]['original_'+q]) for v in vv&original);z['updated_pool_'+q]=sum(yes(vm[v][q]) for v in vv&updated)
  district.append(z)
 table('district_coverage_before_after.csv',district)
 # Q6 existing Urban scopes and inherited source-lineage expressions by version.
 long=rows(O/'updated_village_segment_activity_long.csv');index=collections.defaultdict(list)
 for r in long:
  if float(r['effective_length_m'])<=0:continue
  key=(r['village_id'],r['version'],r['calendar_year'],r['metric'],r['window'],r['road_family'],r['direction'],json.dumps(j(r['endpoint_date_regime']),ensure_ascii=False));index[key].append(r)
 scopes=rows(O/'updated_q6_comparable_peer_registry.csv');reps=[]
 for i,r in enumerate(scopes):
  sk=j(r['comparison_scope']);aa=index[(r['village_a'],*sk)];bb=index[(r['village_b'],*sk)]
  for a,b in itertools.product(aa,bb):
   for ver in VERS:
    cx=[ver,*sk[1:]];xx=[x for x in index[(r['village_a'],*cx)] if x['source_pair']==a['source_pair']];yy=[x for x in index[(r['village_b'],*cx)] if x['source_pair']==b['source_pair']]
    for x,y in itertools.product(xx,yy):reps.append({'scope_index':i,'village_a':r['village_a'],'village_b':r['village_b'],'version':ver,'calendar_year':sk[1],'metric':sk[2],'window':sk[3],'road_family':sk[4],'direction':sk[5],'endpoint_date_regime':sk[6],'a_existing_observation':x['observation_id'],'b_existing_observation':y['observation_id'],'not_an_independent_sample':True})
 table('updated_q6_versioned_lineage.csv',reps,['scope_index','village_a','village_b','version','calendar_year','metric','window','road_family','direction','endpoint_date_regime','a_existing_observation','b_existing_observation','not_an_independent_sample'])
 oldpairs={tuple(sorted([r['village_a'],r['village_b']])) for r in rows(GAP/'q6_unique_village_pairs.csv')};peer=rows(O/'updated_q6_unique_village_pairs.csv');sim=[]
 for p in peer:
  for f in features:
   a,b=float(vm[p['village_a']][f]),float(vm[p['village_b']][f]);sd=statistics.stdev(float(r[f]) for r in vm.values());sim.append({'village_a':p['village_a'],'village_b':p['village_b'],'existing_original_pair':tuple(sorted([p['village_a'],p['village_b']])) in oldpairs,'feature':f,'a_value':a,'b_value':b,'absolute_difference':abs(a-b),'full456_SD':sd,'absolute_difference_over_citySD':abs(a-b)/sd if sd else None,'no_composite_case_score':True})
 table('updated_q6_environment_similarity.csv',sim,['village_a','village_b','existing_original_pair','feature','a_value','b_value','absolute_difference','full456_SD','absolute_difference_over_citySD','no_composite_case_score'])
 batch=[];newobs=rows(O/'evidence/new_observations.csv');segments={r['segment_id']:r for r in rows(O/'reinforcement_segment_registry.csv')};paths=rows(O/'evidence/original_path_candidates.csv');feas=rows(O/'reinforcement_proxy_qualification.csv')
 for b in ['A','B','C','D']:
  rr=[r for r in newobs if r['version']=='Urban_surface_candidate' and segments[r['segment_id']]['batch']==b];ids={r['logical_pair_id'] for r in rr};byids={v for r in long if r['observation_id'] in {x['observation_id'] for x in rr} and float(r['effective_length_m'])>0 for v in [r['village_id']]};batch.append({'batch':b,'family':next(r['road_family'] for r in rows(O/'frozen_reinforcement_selection.csv') if r['batch']==b),'station_year_cost':sum(r['batch']==b for r in load(O/'station_year_review_ledger.json')['reviewed'].values()),'Urban_qualified_logical_pairs':len(ids),'observations':len(rr),'positive_effective_villages':len(byids),'NEW_ELIGIBLE_villages':len(byids&new),'qualified_years':sorted({r['calendar_year'] for r in rr}),'failure_reason_counts':dict(collections.Counter(r['reason'] for r in feas if r['batch']==b and r['version']=='Urban_surface_candidate' and r['category']!='A')),'no_guaranteed_geography_or_Q6_gain':True})
 table('batch_reinforcement_results.csv',batch)
 dflow=[r for r in newobs if r['road_family']==next(r['road_family'] for r in rows(O/'frozen_reinforcement_selection.csv') if r['batch']=='D') and r['version']=='Urban_surface_candidate' and r['metric']==SMALL and r['window']=='07-09'];table('D_exact_scope_stop_audit.csv',[{'logical_pair_id':r['logical_pair_id'],'calendar_year':r['calendar_year'],'direction':r['direction'],'bearing_degrees':r['bearing_degrees'],'endpoint_date_regime':r['endpoint_date_regime'],'definition':'Original8-sector direction definition retained; do not mergeN/NW to manufacture peers','new_Q6_from_this_D':False} for r in dflow])
 issues=[{'id':'C_POSITION_AND_SCHEMA','status':'UNRESOLVED','evidence':'NI0132025 original Node span exceeds300m;原调查询表非标准一般层直进原字段，目标八格为空而非0；PBF平面候选不能解除位置/原数口径问题','consequence':'Batch C no qualified directional proxy, original cells and2station-year cost retained'},
 {'id':'A_REVERSE_DIRECTION','status':'PARTIAL','evidence':'内湖路EI098 D为内湖二段来自北侧，原路径另一端对应内湖一段的反向端部方位不符唯一50度诊断；不改角度/转向来补逆向','consequence':'Only NI001→EI098 retained, not complete bidirectional corridor'},
 {'id':'D_Q6_DIRECTION','status':'NO_NEW_Q6','evidence':'Separate Chengde sections haveNW vsN/S inherited8-sector directions; exact same-direction scope absent despite same date/distinct endpoints','consequence':'Original Q6scopes/pairs remain; no direction relaxation or station replacement'},
 {'id':'D_SOURCE_MOTORCYCLE_SCOPE','status':'UNRESOLVED','evidence':'EI064 D原注明包括机车专用道；不得与纯一般层相加或直接跨站比较','consequence':'Source values retained; only corresponding metric approach excluded'},
 {'id':'D_MODE_CONDITIONAL','status':'UNRESOLVED','evidence':'Some retained candidate alternatives have original conditional/mode barriers or source-direction gaps; all rules saved','consequence':'C rows remain, no chosen shortcut'},
 {'id':'ENV_TAILS','status':'NOT_RESOLVED','evidence':'Read environmental_support_before_after: qualified new route villages need not be original endpoint-compatible lowRD/largearea metadata villages','consequence':'Geographic success not proof of environmental-tail closure'},
 {'id':'EI022_PRIOR','status':'UNRESOLVED_PRESERVED','evidence':'Two original114EI022A motorcycle sourceIDs remain fractional/semantically unresolved; exclude for unadjusted claims','consequence':'No overwrite of original warnings,NA or qualifications'},
 {'id':'INFERENCE_EXPOSURE','status':'NOT_SUPPORTED','evidence':'Different dates, non-synchronous counts, omitted branches, shared sources, operational complexes, fixed2025road snapshot','consequence':'No wholecity representation, fullflow, unique trips,AADT,VKT,annual exposure,accident rate or independent Q6 claim'}]
 table('unresolved_issue_registry.csv',issues)
 result={'new_candidates':len(new),'updated_candidates':len(updated),'districts_before':len({vm[v]['district_name'] for v in original}),'districts_after':len({vm[v]['district_name'] for v in updated}),'new_below_original_RD_min':[v for v in new if float(vm[v]['RD'])<min(float(vm[x]['RD']) for x in original)],'new_above_original_area_max':[v for v in new if float(vm[v]['area_km2'])>max(float(vm[x]['area_km2']) for x in original)],'original_lowest_RD_bin':sum(bisect.bisect_left(cuts['RD'],float(vm[v]['RD']))==0 for v in original),'updated_lowest_RD_bin':sum(bisect.bisect_left(cuts['RD'],float(vm[v]['RD']))==0 for v in updated),'Q6_scopes':len(scopes),'versioned_lineage_rows':len(reps),'Q6_unique_pairs':len(peer),'Q6_updated_pool_pairs':sum(yes(r['both_updated_union']) for r in peer),'new_Q6_pairs':sum(tuple(sorted([r['village_a'],r['village_b']])) not in oldpairs for r in peer),'top3_original':sorted((sum(vm[v]['district_name']==d for v in original),d) for d in {r['district_name'] for r in master})[-3:],'top3_updated':sorted((sum(vm[v]['district_name']==d for v in updated),d) for d in {r['district_name'] for r in master})[-3:]}
 save('evidence/evaluation_complete.json',result);print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
