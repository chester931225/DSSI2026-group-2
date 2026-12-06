"""All compatible context combinations: expose original E0 and separate W/D sensitivities."""
from common import *
from datetime import date
P=K/'data/temp/arterial_traffic_exposure_3_3'
SCENARIOS={'E0':0,'W14':14,'W28':28,'W56':56,'D14':14,'D28':28,'D56':56}
def date_flags(a,b,pa,pb):
 same=canon(a['endpoint_date_regime'])==canon(b['endpoint_date_regime'])
 possible=pa['all_dates_valid_known'] and pb['all_dates_valid_known'] and pa['single_unique_original_endpoint_dates'] and pb['single_unique_original_endpoint_dates']
 r={'E0':same,'unique_date_alignment':possible,'upstream_corresponding_gap_days':None,'downstream_corresponding_gap_days':None,'a_own_span_days':pa['own_up_down_span_days'],'b_own_span_days':pb['own_up_down_span_days'],
  'four_endpoint_span_days':None,'four_endpoint_earliest':None,'four_endpoint_latest':None,'same_weekday_corresponding':None,'same_daytype_corresponding':None,'cross_month':None,'cross_quarter':None,
  'all_four_same_date':None,'special_daytype_exploratory':False,'unresolved_date_conflict':pa['unresolved_date_conflict'] or pb['unresolved_date_conflict'],'abnormal_weather_event_construction':'UNKNOWN_NOT_COLLECTED'}
 if possible:
  ds=[date.fromisoformat(j(x)[0]) for x in [a['upstream_date'],a['downstream_date'],b['upstream_date'],b['downstream_date']]]
  pp=[j(pa[k])[0] if isinstance(pa[k],str) else pa[k][0] for k in ['upstream_profile','downstream_profile']]+[j(pb[k])[0] if isinstance(pb[k],str) else pb[k][0] for k in ['upstream_profile','downstream_profile']]
  ug=abs((ds[0]-ds[2]).days);dg=abs((ds[1]-ds[3]).days);same_week=ds[0].weekday()==ds[2].weekday() and ds[1].weekday()==ds[3].weekday()
  daytypes=[x['daytype'] for x in pp];same_type=daytypes[0]==daytypes[2] and daytypes[1]==daytypes[3] and 'UNKNOWN' not in daytypes
  special=any(x in ['PUBLIC_HOLIDAY','SPECIAL_WORKDAY'] for x in daytypes)
  r.update(upstream_corresponding_gap_days=ug,downstream_corresponding_gap_days=dg,four_endpoint_span_days=(max(ds)-min(ds)).days,
    four_endpoint_earliest=min(ds).isoformat(),four_endpoint_latest=max(ds).isoformat(),same_weekday_corresponding=same_week,same_daytype_corresponding=same_type,
    cross_month=len({(d.year,d.month) for d in ds})>1,cross_quarter=len({(d.year,(d.month-1)//3) for d in ds})>1,all_four_same_date=len(set(ds))==1,special_daytype_exploratory=special)
 for scenario,days in SCENARIOS.items():
  if scenario=='E0':continue
  base=possible and not r['unresolved_date_conflict'] and r['same_daytype_corresponding'] and max(r['upstream_corresponding_gap_days'],r['downstream_corresponding_gap_days'])<=days
  if scenario.startswith('W'):base=base and r['same_weekday_corresponding']
  r[scenario]=bool(base and not r['special_daytype_exploratory']);r[scenario+'_special_exploratory']=bool(base and r['special_daytype_exploratory'])
 return r
def main():
 assert not (D/'scope_pair_date_compatibility_registry.csv').exists();protected_check()
 obs=input_csv(P/'reviewed_case_traffic_observations.csv');profiles={(r['village_id'],r['observation_id']):r for r in rows(D/'native_scope_date_profiles.csv')}
 # CSV booleans restored explicitly, never truthy strings.
 for r in profiles.values():
  for k in ['all_dates_valid_known','single_unique_original_endpoint_dates','unresolved_date_conflict']:r[k]=r[k]=='True'
  for k in ['own_up_down_span_days']:r[k]=float(r[k]) if r[k] else None
 by=collections.defaultdict(lambda:collections.defaultdict(list))
 groupinfo={}
 for r in obs.to_dict('records'):
  cx=(r['road_family'],str(r['calendar_year']),r['metric'],r['window'],r['direction']);by[cx][r['village_id']].append(r)
  key=(cx,r['village_id'],canon(r['endpoint_date_regime']))
  z=groupinfo.setdefault(key,{'pair':set(),'edge':set(),'endpoint':set(),'source':set(),'conflict':False,'observation_ids':[]})
  z['pair'].add(r['logical_pair_id']);z['edge'].update(j(r['original_directed_edge_ids']));z['endpoint'].update(j(r['endpoint_identity']));z['source'].update(j(r['source_pair']))
  z['conflict']=z['conflict'] or profiles[r['village_id'],r['observation_id']]['unresolved_date_conflict'];z['observation_ids'].append(r['observation_id'])
 result=[]
 for cx,groups in sorted(by.items()):
  for a,b in itertools.combinations(sorted(groups),2):
   for x,y in itertools.product(groups[a],groups[b]):
    px,py=set(j(x['source_pair'])),set(j(y['source_pair']));ex,ey=set(j(x['original_directed_edge_ids'])),set(j(y['original_directed_edge_ids']));epx,epy=set(j(x['endpoint_identity'])),set(j(y['endpoint_identity']))
    logical=x['logical_pair_id']==y['logical_pair_id'];native=px&py;endpoint=epx&epy;edges=ex&ey
    c1=logical and j(x['source_pair'])==j(y['source_pair'])
    c2=not logical and bool(native or endpoint or edges);row_distinct=not logical and not(native or endpoint or edges)
    ga=groupinfo[cx,a,canon(x['endpoint_date_regime'])];gb=groupinfo[cx,b,canon(y['endpoint_date_regime'])]
    group_shared={k:sorted(ga[k]&gb[k]) for k in ['pair','edge','endpoint','source']};distinct=not any(group_shared.values())
    semantics=bool(x['interpretable'] and y['interpretable']);positive=x['effective_length_m']>0 and y['effective_length_m']>0
    flags=date_flags(x,y,profiles[a,x['observation_id']],profiles[b,y['observation_id']])
    if ga['conflict'] or gb['conflict']:
     flags['unresolved_date_conflict']=True
     for ss in SCENARIOS:
      if ss!='E0':flags[ss]=False;flags[ss+'_special_exploratory']=False
    rid=hashlib.sha256(json.dumps([a,b,x['observation_id'],y['observation_id']],ensure_ascii=False).encode()).hexdigest()[:24]
    r={'scope_id':rid,'pair_id':pid(a,b),'village_a':a,'village_b':b,'road_family':cx[0],'year':cx[1],'metric':cx[2],'window':cx[3],'direction':cx[4],
     'a_observation_id':x['observation_id'],'b_observation_id':y['observation_id'],'a_segment_id':x['segment_id'],'b_segment_id':y['segment_id'],
     'a_logical_pair':x['logical_pair_id'],'b_logical_pair':y['logical_pair_id'],'semantic_qualified':semantics,'positive_effective_geometry':positive,'distinct_direct_sources':distinct,
     'row_only_distinct_sources':row_distinct,'group_shared_source_evidence':group_shared,'a_complete_date_group_observation_ids':ga['observation_ids'],'b_complete_date_group_observation_ids':gb['observation_ids'],
     'dependency_gate_unit':'Complete original same-context/date-regime source group, not cherry-picked numeric observation pair',
     'C1_exact_shared':c1,'C2_partial_shared':c2,'shared_native_IDs':sorted(native),'shared_endpoint_approaches':sorted(endpoint),'shared_original_directed_edges':sorted(edges),
     'shared_workbook_SHA':sorted({x['upstream_source_SHA'],x['downstream_source_SHA']}&{y['upstream_source_SHA'],y['downstream_source_SHA']}),
     'partial_sharing_type':([k for k,v in [('NATIVE_COUNT',native),('ENDPOINT_APPROACH',endpoint),('ORIGINAL_DIRECTED_EDGE',edges)] if v] if c2 else []),
     'original_Q6_endpoint_rule':'Preserve actual endpoint_approach identity; workbook/station-name-only dependence separately retained',
     'a_value':x['endpoint_average_proxy'],'b_value':y['endpoint_average_proxy'],'a_minus_b':x['endpoint_average_proxy']-y['endpoint_average_proxy'],
     'absolute_difference':abs(x['endpoint_average_proxy']-y['endpoint_average_proxy']),'traffic_ratio':ratio(x['endpoint_average_proxy'],y['endpoint_average_proxy']),
     'zero_ratio_denominator':min(x['endpoint_average_proxy'],y['endpoint_average_proxy'])<=0,'a_effective_m':x['effective_length_m'],'b_effective_m':y['effective_length_m'],
     'minimum_effective_m':min(x['effective_length_m'],y['effective_length_m']),'statistical_independence':False,'scope_level':'Single original logical pair endpoint mean; never village weighted or fullflow',**flags}
    for prefix,oo in [('a',x),('b',y)]:
     for field in ['upstream_count','downstream_count','upstream_date','downstream_date','source_pair','endpoint_identity','original_directed_edge_ids','upstream_source_SHA','downstream_source_SHA',
      'unadjusted_count_proxy','unadjusted_count_status','weekday_conflicts','endpoint_date_regime','inclusive_length_m','shared_boundary_length_m','native_unresolved_source_caveat']:r[prefix+'_'+field]=oo[field]
    for scenario in SCENARIOS:r['Q6_'+scenario]=semantics and positive and distinct and r[scenario]
    result.append(r)
 full=out('scope_pair_date_compatibility_registry.csv',result);print('All same-context scope combinations',len(full))
 # E0 original semantic-qualified exact context must reproduce source scope set exactly.
 e0=full.loc[full.E0 & full.semantic_qualified & full.positive_effective_geometry];old=input_csv(P/'pair_traffic_scope_eligibility.csv')
 assert set(e0.scope_id)==set(old.scope_id),'E0 context source combinations differ; stop before new interpretation'
 assert set(full.loc[full.Q6_E0,'scope_id'])==set(old.loc[old.Q6_source_qualified,'scope_id'])
 out('q6_temporal_qualification_registry.csv',full[['scope_id','pair_id','village_a','village_b','semantic_qualified','positive_effective_geometry','distinct_direct_sources']+['Q6_'+s for s in SCENARIOS]])
 # Do not apply a new calendar filter to old C1 or D; they remain preserved original qualifications.
 audit=[];membership=input_csv(P/'case_threshold_membership_registry.csv');dd=input_csv(P/'type_D_reference_candidates.csv')
 for scenario,expected in [('STRICT',[1,1,0,0,13,8]),('MAIN',[40,5,35,0,49,19]),('RELAXED',[477,34,443,1,72,30])]:
  mm=membership.loc[membership.scenario.eq(scenario)];vals=[int(mm.A.sum()),int((mm.A&mm.A_class.eq('A-DIRECT')).sum()),int((mm.A&mm.A_class.eq('A-CONTEXT')).sum()),int(mm.B.sum()),int(mm.C.sum()),int(dd.loc[dd.scenario.eq(scenario),'D'].sum())]
  for name,actual,exp in zip(['A_total','A_DIRECT','A_CONTEXT','B','C1','D'],vals,expected):audit.append({'case_scenario':scenario,'original_quantity':name,'expected':exp,'read_back_original':actual,'matched':actual==exp,'E0_scope_set_exact':True})
 assert all(r['matched'] for r in audit) and full.Q6_E0.sum()==36 and full.loc[full.Q6_E0,'pair_id'].nunique()==8
 out('original_E0_reproduction_audit.csv',audit)
 checkpoint('CP03',['original_E0_reproduction_audit.csv','scope_pair_date_compatibility_registry.csv','q6_temporal_qualification_registry.csv'],'E0 exact scope set/36/8 and all original case totals reproduced','Seven temporal qualifications/attrition/span sensitivities; then fixedcase gates')
 qpair=[];attr=[];span=[];existing=set(full.loc[full.Q6_E0,'pair_id'])
 for scenario in SCENARIOS:
  q=full.loc[full['Q6_'+scenario]]
  for p,gg in q.groupby('pair_id'):qpair.append({'date_scenario':scenario,'pair_id':p,'village_a':gg.iloc[0].village_a,'village_b':gg.iloc[0].village_b,'scopes':len(gg),'scope_ids':gg.scope_id.tolist(),'original_E0_pair':p in existing,'new_not_original_Q6':p not in existing,'statistical_independence':False})
  for layer,z in [('SAME_CONTEXT',full),('SEMANTIC',full.loc[full.semantic_qualified]),('NO_DIRECT_SHARED',full.loc[full.semantic_qualified&full.distinct_direct_sources]),('POSITIVE_GEOMETRY',full.loc[full.semantic_qualified&full.distinct_direct_sources&full.positive_effective_geometry]),('DATE_COMPATIBLE',q)]:
   sources={s for col in ['a_source_pair','b_source_pair'] for x in z[col] for s in j(x)}
   attr.append({'date_scenario':scenario,'layer':layer,'eligible_villages':len(set(z.village_a)|set(z.village_b)),'eligible_pairs':z.pair_id.nunique(),'scopes':len(z),'native_source_IDs':len(sources),'initial_pair_universe':6441})
  if scenario!='E0':
   for days in [14,28,56]:
    zz=q.loc[q.a_own_span_days.le(days)&q.b_own_span_days.le(days)&q.four_endpoint_span_days.le(days)]
    span.append({'date_scenario':scenario,'additional_own_and_four_span_limit':days,'qualified_scopes':len(zz),'qualified_pairs':zz.pair_id.nunique(),'applied_to_E0':False})
 out('q6_temporal_pair_registry.csv',qpair);out('temporal_gate_attrition_summary.csv',attr);out('temporal_scope_span_sensitivity.csv',span)
 pairs=input_csv(P/'all_candidate_village_pairs_6441.csv');excluded=[]
 for r in pairs.to_dict('records'):
  gg=full.loc[full.pair_id.eq(r['pair_id'])];base=gg.loc[gg.semantic_qualified&gg.distinct_direct_sources&gg.positive_effective_geometry]
  scenarios=[s for s in SCENARIOS if len(base) and base['Q6_'+s].any()]
  excluded.append({'pair_id':r['pair_id'],'non_date_qualified_scopes':len(base),'original_E0_qualified':r['pair_id'] in existing,'new_date_scenarios':scenarios,
   'date_only_exclusion_at_least_one_scope':len(base)>0 and r['pair_id'] not in existing,'restored_by_new_dates':r['pair_id'] not in existing and bool(set(scenarios)-{'E0'}),
   'original_MAIN_environment':r['D_env']<=.5 and r['D_max']<=1,'other_failure':'NO_COMPATIBLE_DISTINCT_SEMANTIC_SCOPE' if not len(base) else ('NO_DATE_SCENARIO' if not scenarios else ''),'not_all_new_cases_caused_by_dates':True})
 out('q6_date_only_exclusion_registry.csv',excluded)
 checkpoint('CP04',['q6_temporal_pair_registry.csv','q6_date_only_exclusion_registry.csv','temporal_gate_attrition_summary.csv','temporal_scope_span_sensitivity.csv'],'Seven source/date scenarios and separate span sensitivities saved','TypeA/B revised application and C2 design separately')
 print('Q6 temporal pairs',[(s,full.loc[full['Q6_'+s],'pair_id'].nunique(),int(full['Q6_'+s].sum())) for s in SCENARIOS])
if __name__=='__main__':main()
