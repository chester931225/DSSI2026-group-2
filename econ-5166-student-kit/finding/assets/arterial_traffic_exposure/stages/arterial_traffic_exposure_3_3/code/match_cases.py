"""CP02/03/04: fixed-purpose descriptive matching; no fit, tests, event reads or new GIS."""
from common import *
from shapely import wkt
from shapely.ops import unary_union

def make_pairs(m,t):
 city=m.set_index('village_id');v=city.loc[city.updated_114_flag].sort_index();std=m[ENV].std(ddof=1)
 st=[{'feature':c,'reference_N':len(m),'effective_N':m[c].count(),'mean':m[c].mean(),'sample_SD':std[c],'ddof':1,'transform':'original'} for c in ENV]
 for c in ['population_density','area_km2']:
  z=np.log(m[c].where(m[c]>0));st.append({'feature':c,'reference_N':len(m),'effective_N':z.count(),'mean':z.mean(),'sample_SD':z.std(ddof=1),'ddof':1,'transform':'log_no_constant'})
 out('full_city_standardization_registry.csv',st)
 out('village_case_input_114.csv',v.reset_index())
 records=[]
 for a,b in itertools.combinations(v.index,2):
  x,y=v.loc[a],v.loc[b];r={'pair_id':pid(a,b),'village_a':a,'village_b':b,'district_a':x.district_name,'name_a':x.village_name,'district_b':y.district_name,'name_b':y.village_name,'same_district':x.district_name==y.district_name,'shared_administrative_boundary':None,'boundary_status':'NA_NO_EXACT_SAVED_PAIR_BOUNDARY_EVIDENCE_USED'}
  dd=[]
  for c in ENV:
   delta=x[c]-y[c];z=delta/std[c] if pd.notna(delta) and std[c]>0 else np.nan;r[c+'_a_minus_b']=delta;r[c+'_city_SD_difference']=z;dd.append(z)
  r['D_env']=math.sqrt(sum(d*d for d in dd)/7) if all(np.isfinite(dd)) else np.nan
  r['D_max']=max(map(abs,dd)) if all(np.isfinite(dd)) else np.nan
  r['D_road']=math.sqrt(sum(d*d for d in dd[:3])/3);r['D_road_max']=max(map(abs,dd[:3]))
  ld=list(dd)
  for c in ['population_density','area_km2']:
   sd=next(z['sample_SD'] for z in st if z['feature']==c and z['transform']=='log_no_constant')
   ld[ENV.index(c)]=(math.log(x[c])-math.log(y[c]))/sd if x[c]>0 and y[c]>0 and sd>0 else np.nan
  r['D_env_log_density_area']=math.sqrt(sum(d*d for d in ld)/7) if all(np.isfinite(ld)) else np.nan;r['D_max_log_density_area']=max(map(abs,ld)) if all(np.isfinite(ld)) else np.nan
  for c in ['observed_accident_count','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio','intersection_share_known','nonintersection_share_known','exact_AM_07_09_accidents','T3']:
   r['a_'+c]=x[c];r['b_'+c]=y[c];r[c+'_a_minus_b']=x[c]-y[c]
  r['accident_ratio']=ratio(x.observed_accident_count,y.observed_accident_count);r['accident_absolute_gap']=abs(x.observed_accident_count-y.observed_accident_count)
  r['model_mean_ratio']=ratio(x.fitted_conditional_mean,y.fitted_conditional_mean);r['accident_zero_denominator']=min(x.observed_accident_count,y.observed_accident_count)<=0
  for q in range(1,8):r['a_Q'+str(q)]=bool(x['updated_Q'+str(q)]);r['b_Q'+str(q)]=bool(y['updated_Q'+str(q)])
  records.append(r)
 p=pd.DataFrame(records);assert len(p)==6441 and p.pair_id.is_unique
 out('environment_similarity_registry.csv',p[['pair_id','village_a','village_b','same_district','D_env','D_max','D_road','D_road_max','D_env_log_density_area','D_max_log_density_area']+[c for c in p if 'city_SD_difference' in c or c in [e+'_a_minus_b' for e in ENV]]])
 out('model_mean_similarity_registry.csv',p[['pair_id','a_fitted_conditional_mean','b_fitted_conditional_mean','fitted_conditional_mean_a_minus_b','model_mean_ratio','accident_ratio','accident_absolute_gap','raw_residual_a_minus_b','observed_to_fitted_ratio_a_minus_b']])
 return p,v

def make_scopes(t,pool,qraw):
 # No version replication: original full source tables remain pinned and separately retained.
 z=t.loc[t.version.eq('Urban_surface_candidate')&t.village_id.isin(pool)].copy()
 assert not z.duplicated(['village_id','observation_id']).any()
 z['interpretable']=[good(r) for r in z.to_dict('records')]
 out('reviewed_case_traffic_observations.csv',z)
 by=collections.defaultdict(lambda:collections.defaultdict(list))
 for r in z.to_dict('records'):
  if r['interpretable']:by[context(r)][r['village_id']].append(r)
 qallowed={}
 for r in qraw.to_dict('records'):
  if not r['both_updated_114']:continue
  s=j(r['comparison_scope']);key=(s[4],str(s[1]),s[2],s[3],s[5],canon(s[6]))
  qallowed[(pid(r['village_a'],r['village_b']),key)]=r
 assert len(qallowed)==36
 ss=[]
 for cx,groups in sorted(by.items()):
  for a,b in itertools.combinations(sorted(groups),2):
   for x,y in itertools.product(groups[a],groups[b]):
    px=set(j(x['source_pair']));py=set(j(y['source_pair']));ex=set(j(x['original_directed_edge_ids']));ey=set(j(y['original_directed_edge_ids']))
    endpoints=set(j(x['endpoint_identity']))&set(j(y['endpoint_identity']))
    same=x['logical_pair_id']==y['logical_pair_id'] and j(x['source_pair'])==j(y['source_pair'])
    shared=bool(px&py or ex&ey or endpoints or x['logical_pair_id']==y['logical_pair_id'])
    qrecord=qallowed.get((pid(a,b),cx));qid=False
    if qrecord is not None:
     aa={canon(s) for s in j(qrecord['a_observation_ids'])};bb={canon(s) for s in j(qrecord['b_observation_ids'])}
     if a==qrecord['village_a']:qid=canon(x['observation_id']) in aa and canon(y['observation_id']) in bb
     else:qid=canon(x['observation_id']) in bb and canon(y['observation_id']) in aa
    sid=hashlib.sha256(json.dumps([a,b,x['observation_id'],y['observation_id']],ensure_ascii=False).encode()).hexdigest()[:24]
    r={'scope_id':sid,'pair_id':pid(a,b),'village_a':a,'village_b':b,'road_family':cx[0],'year':cx[1],'metric':cx[2],'window':cx[3],'direction':cx[4],'ordered_endpoint_dates':cx[5],
       'analysis_level':'SINGLE_LOGICAL_PAIR_ENDPOINT_MEAN','a_observation_id':x['observation_id'],'b_observation_id':y['observation_id'],
       'a_segment_id':x['segment_id'],'b_segment_id':y['segment_id'],'a_logical_pair':x['logical_pair_id'],'b_logical_pair':y['logical_pair_id'],
       'a_value':x['endpoint_average_proxy'],'b_value':y['endpoint_average_proxy'],'a_minus_b':x['endpoint_average_proxy']-y['endpoint_average_proxy'],
       'traffic_ratio':ratio(x['endpoint_average_proxy'],y['endpoint_average_proxy']),'traffic_zero_denominator':min(x['endpoint_average_proxy'],y['endpoint_average_proxy'])<=0,
       'a_effective_m':x['effective_length_m'],'b_effective_m':y['effective_length_m'],'minimum_effective_m':min(x['effective_length_m'],y['effective_length_m']),
       'length_policy':'Each single observation saved physical line union; no unrelated segment sums or repeated original edges',
       'shared_type':'C1_EXACT_SHARED_PROXY' if same else ('C2_PARTIAL_SHARED_SOURCE' if shared else 'NO_DIRECT_SHARING_IN_THIS_SCOPE'),
       'direct_shared':shared,'original_Q6_scope':qid,'Q6_source_qualified':qid and not shared,
       'statistical_independence':False,'synchronous_observation':'UNCONFIRMED','native_action_not_full_flow':True}
    for pre,s in [('a',x),('b',y)]:
     for key in ['source_pair','endpoint_identity','original_directed_edge_ids','upstream_count','downstream_count','upstream_date','downstream_date','unadjusted_count_proxy','unadjusted_count_status','native_unresolved_source_caveat','upstream_source_SHA','downstream_source_SHA']:
      r[pre+'_'+key]=s[key]
    ss.append(r)
 scopes=pd.DataFrame(ss);assert scopes.scope_id.is_unique
 assert scopes.Q6_source_qualified.sum()==36,'Every original poolQ6 scope must be mapped exactly; no scope silently lost or expanded'
 out('pair_traffic_scope_eligibility.csv',scopes)
 out('type_B_exact_scope_comparison.csv',scopes.loc[scopes.original_Q6_scope])
 out('type_C_exact_shared_scope_registry.csv',scopes.loc[scopes.shared_type.eq('C1_EXACT_SHARED_PROXY')])
 return z,scopes

def evaluate_pairs(p,obs,scopes,h):
 avail=obs.loc[obs.interpretable & obs.effective_length_m.ge(h['length'])].groupby('village_id').size().to_dict()
 valid=scopes.loc[scopes.minimum_effective_m.ge(h['length'])]
 direct=valid.groupby('pair_id').size().to_dict()
 bscope=valid.loc[valid.Q6_source_qualified & valid.traffic_ratio.ge(h['traffic_ratio'])]
 bcounts=bscope.groupby('pair_id').size().to_dict()
 cscope=valid.loc[valid.shared_type.eq('C1_EXACT_SHARED_PROXY')];ccounts=cscope.groupby('pair_id').size().to_dict()
 data=[]
 for r in p.to_dict('records'):
  flags={'environment_RMS':r['D_env']<=h['env'],'environment_max':r['D_max']<=h['max'],'model_mean':r['model_mean_ratio']<=h['mu'],
    'accident_ratio':r['accident_ratio']>=h['acc_ratio'],'accident_gap':r['accident_absolute_gap']>=h['acc_gap'],
    'both_Q1':r['a_Q1'] and r['b_Q1'],'individual_scope_lengths':avail.get(r['village_a'],0)>0 and avail.get(r['village_b'],0)>0}
  apass=all(flags.values());bflags={'environment_RMS':flags['environment_RMS'],'environment_max':flags['environment_max'],'original_Q6_and_traffic_ratio_and_lengths':bcounts.get(r['pair_id'],0)>0}
  cflags={'C1_exact_and_both_lengths':ccounts.get(r['pair_id'],0)>0,'road_environment_difference':r['D_road_max']>=h['road_gap']}
  data.append({'pair_id':r['pair_id'],'A':apass,'B':all(bflags.values()),'C':all(cflags.values()),
    'A_class':'A-DIRECT' if apass and direct.get(r['pair_id'],0) else ('A-CONTEXT' if apass else 'NOT_QUALIFIED'),
    'A_direct_scopes':direct.get(r['pair_id'],0) if apass else 0,'B_scopes':bcounts.get(r['pair_id'],0) if all(bflags.values()) else 0,
    'C_scopes':ccounts.get(r['pair_id'],0) if all(cflags.values()) else 0,
    'A_failed':[k for k,v in flags.items() if not v],'B_failed':[k for k,v in bflags.items() if not v],'C_failed':[k for k,v in cflags.items() if not v]})
 return pd.DataFrame(data)

def evaluate_d(v,obs,h):
 avail=obs.loc[obs.interpretable & obs.effective_length_m.ge(h['length'])].groupby('village_id').size().to_dict()
 rr=[]
 for vid,r in v.iterrows():
  flags={'OFR_interval':h['ofr_low']<=r.observed_to_fitted_ratio<=h['ofr_high'],'absolute_residual':r.absolute_residual<=h['resid'],
    'Q1':r.updated_Q1,'Q2':r.updated_Q2,'Q4':r.updated_Q4,'individual_scope_length':avail.get(vid,0)>0}
  rr.append({'village_id':vid,'D':all(flags.values()),'D_failed':[k for k,b in flags.items() if not b],'individual_scope_count':avail.get(vid,0)})
 return pd.DataFrame(rr)

def main():
 assert not (D/'evidence/CP02.json').exists();protected_check()
 m=input_csv(S/'village_master_456.csv');t=input_csv(S/'village_traffic_activity_integrated_long.csv')
 q=input_csv(S/'q6_scope_level_background_registry.csv');dep=input_csv(S/'shared_corridor_background_registry.csv')
 p,v=make_pairs(m,t);obs,scopes=make_scopes(t,set(v.index),q)
 dep['pair_id']=[pid(a,b) for a,b in zip(dep.village_a,dep.village_b)];assert len(dep)==6441 and dep.pair_id.is_unique
 out('pair_source_dependency_full_registry.csv',dep)
 p=p.merge(dep[['pair_id','dependency_type','shared_logical_pairs','shared_endpoint_approaches','shared_source_ids','shared_workbook_SHA','shared_original_directed_edge_count','shared_road_families','Q6_compatible_scope_exists']],on='pair_id',validate='one_to_one')
 out('all_candidate_village_pairs_6441.csv',p)
 checkpoint('CP02',['village_case_input_114.csv','all_candidate_village_pairs_6441.csv','pair_traffic_scope_eligibility.csv','pair_source_dependency_full_registry.csv'],'114/6441 and exact source scopes saved','A/B/C/D gates')
 # Explicit same-range cross-year/two-vehicle intersection for D, separately from village Q flags.
 eg=input_csv(C/'evidence/cumulative_edge_village_geometry.csv');geos={(r['village_id'],r['directed_edge_id']):wkt.loads(r['effective_geometry_wkt']) for r in eg.to_dict('records')}
 joint=[]
 for (vid,lp,di,win),gg in obs.loc[obs.interpretable].groupby(['village_id','logical_pair_id','direction','window']):
  combos={(int(r['calendar_year']),r['metric']) for r in gg.to_dict('records')}
  if len(combos)<4:continue
  sets=[set(j(x)) for x in gg.original_directed_edge_ids];common=set.intersection(*sets)
  length=unary_union([geos[vid,e] for e in common if (vid,e) in geos]).length
  joint.append({'village_id':vid,'logical_pair_id':lp,'direction':di,'window':win,'common_original_edge_ids':sorted(common),'common_effective_m':length,'joint_two_year_two_vehicle':True,'dates_kept_by_observation':gg[['calendar_year','metric','endpoint_date_regime']].to_dict('records'),'source':'Union of unique previously saved clipped edge geometry; no new overlay/weights'})
 out('D_joint_crossyear_vehicle_scope_audit.csv',joint,fields=['village_id','logical_pair_id','direction','window','common_original_edge_ids','common_effective_m','joint_two_year_two_vehicle','dates_kept_by_observation','source'])
 mem=[];ds=[];ex=[];summary=[]
 for scenario,h in THRESH.items():
  pp=evaluate_pairs(p,obs,scopes,h);dd=evaluate_d(v,obs,h);pp['scenario']=scenario;dd['scenario']=scenario;mem.append(pp);ds.append(dd)
  for ty in ['A','B','C']:
   goodp=pp.loc[pp[ty]];ids=set(goodp.pair_id);sel=p.loc[p.pair_id.isin(ids)];vs=set(sel.village_a)|set(sel.village_b)
   ss=scopes.loc[scopes.pair_id.isin(ids)&scopes.minimum_effective_m.ge(h['length'])]
   if ty=='B':ss=ss.loc[ss.Q6_source_qualified&ss.traffic_ratio.ge(h['traffic_ratio'])]
   if ty=='C':ss=ss.loc[ss.shared_type.eq('C1_EXACT_SHARED_PROXY')]
   summary.append({'scenario':scenario,'case_type':ty,'qualified_villages':len(vs),'qualified_pairs':len(ids),'qualified_comparison_scopes':len(ss),'A_context_pairs':sum(goodp.A_class.eq('A-CONTEXT')) if ty=='A' else 0,
     'districts':sorted(set(v.loc[list(vs)].district_name)) if vs else [],'roads':sorted(set(ss.road_family)),'years':sorted(set(ss.year.astype(str))),'vehicles':sorted(set(ss.metric)),'windows':sorted(set(ss.window))})
   for r in pp.to_dict('records'):ex.append({'scenario':scenario,'case_type':ty,'unit_id':r['pair_id'],'qualified':r[ty],'failed_conditions':r[ty+'_failed']})
  dv=set(dd.loc[dd.D,'village_id']);oo=obs.loc[obs.village_id.isin(dv)&obs.interpretable&obs.effective_length_m.ge(h['length'])]
  summary.append({'scenario':scenario,'case_type':'D','qualified_villages':len(dv),'qualified_pairs':0,'qualified_comparison_scopes':len(oo),'A_context_pairs':0,'districts':sorted(set(v.loc[list(dv)].district_name)) if dv else [],'roads':sorted(set(oo.road_family)),'years':sorted(set(oo.calendar_year.astype(str))),'vehicles':sorted(set(oo.metric)),'windows':sorted(set(oo.window))})
  for r in dd.to_dict('records'):ex.append({'scenario':scenario,'case_type':'D','unit_id':r['village_id'],'qualified':r['D'],'failed_conditions':r['D_failed']})
 membership=pd.concat(mem,ignore_index=True);dm=pd.concat(ds,ignore_index=True)
 out('case_threshold_membership_registry.csv',membership);out('type_D_reference_candidates.csv',dm.merge(v.reset_index(),on='village_id',validate='many_to_one'))
 out('case_threshold_sensitivity_summary.csv',summary);out('candidate_exclusion_reason_registry.csv',ex)
 full=membership.merge(p,on='pair_id',validate='many_to_one')
 out('type_A_candidate_pairs.csv',full);out('type_A_direct_context_classification.csv',full[['scenario','pair_id','A','A_class','A_direct_scopes','A_failed']])
 qids=set(scopes.loc[scopes.original_Q6_scope,'pair_id']);assert len(qids)==8
 out('type_B_q6_candidate_pairs.csv',full.loc[full.pair_id.isin(qids)])
 c=full.copy();sharedtypes=scopes.groupby('pair_id').shared_type.agg(lambda s:'C1_EXACT_SHARED_PROXY' if 'C1_EXACT_SHARED_PROXY' in set(s) else ('C2_PARTIAL_SHARED_SOURCE' if 'C2_PARTIAL_SHARED_SOURCE' in set(s) else 'NO_EXACT_SHARED_SCOPE')).to_dict()
 c['sharing_tier']=[sharedtypes.get(i,'C2_PARTIAL_SHARED_SOURCE' if n>0 or j(a) or j(b) else ('C3_SAME_ROAD_FAMILY_ONLY' if j(f) else 'NO_SHARED_EVIDENCE')) for i,n,a,b,f in zip(c.pair_id,c.shared_original_directed_edge_count,c.shared_endpoint_approaches,c.shared_source_ids,c.shared_road_families)]
 out('type_C_shared_corridor_candidates.csv',c)
 out('case_type_overlap_registry.csv',membership[['scenario','pair_id','A','B','C','A_class']])
 checkpoint('CP03',['type_A_candidate_pairs.csv','type_B_q6_candidate_pairs.csv','type_C_shared_corridor_candidates.csv','type_D_reference_candidates.csv'],'A/B/C/D all success/failure outcomes saved','Sensitivity and fixed display')
 ot=[]
 for name in THRESH['MAIN']:
  for lev in ['STRICT','RELAXED']:
   h=dict(THRESH['MAIN']);h[name]=THRESH[lev][name];pp=evaluate_pairs(p,obs,scopes,h);dd=evaluate_d(v,obs,h)
   for ty in ['A','B','C']:ot.append({'changed_threshold':name,'alternate_level':lev,'value':h[name],'all_other_thresholds':'MAIN','case_type':ty,'qualified_pairs':int(pp[ty].sum()),'qualified_villages':len(set(p.loc[pp[ty],'village_a'])|set(p.loc[pp[ty],'village_b']))})
   ot.append({'changed_threshold':name,'alternate_level':lev,'value':h[name],'all_other_thresholds':'MAIN','case_type':'D','qualified_pairs':0,'qualified_villages':int(dd.D.sum())})
 out('one_threshold_at_a_time_sensitivity.csv',ot)
 # Transparent lexicographic priorities. B/C keys never contain accident outcomes.
 mm=membership.set_index(['scenario','pair_id']);rank=[]
 for ty in ['A','B','C']:
  cand=full.loc[full.scenario.eq('MAIN')&full[ty]].copy();cand['STRICT']=[bool(mm.loc[('STRICT',x),ty]) for x in cand.pair_id]
  cand['scope_completeness']=cand[ty+'_direct_scopes'] if ty=='A' else cand[ty+'_scopes']
  lengths=scopes.groupby('pair_id').minimum_effective_m.max();cand['scope_length']=cand.pair_id.map(lengths).fillna(0)
  cand['direct_priority']=cand.A_class.eq('A-DIRECT')
  if ty=='A':keys=['direct_priority','STRICT','D_env','model_mean_ratio','scope_completeness','accident_absolute_gap','pair_id'];asc=[False,False,True,True,False,False,True]
  elif ty=='B':keys=['STRICT','D_env','scope_completeness','scope_length','pair_id'];asc=[False,True,False,False,True]
  else:keys=['STRICT','scope_completeness','D_road_max','pair_id'];asc=[False,False,False,True]
  cand=cand.sort_values(keys,ascending=asc)
  for order,r in enumerate(cand.to_dict('records'),1):rank.append({'case_type':ty,'rank':order,'unit_id':r['pair_id'],'MAIN':True,'STRICT':r['STRICT'],'A_class':r['A_class'] if ty=='A' else '', 'ordered_keys':keys,'D_env':r['D_env'],'scope_completeness':r['scope_completeness'],'scope_length':r['scope_length'],'road_gap':r['D_road_max']})
 dcan=dm.loc[dm.scenario.eq('MAIN')&dm.D].merge(v.reset_index(),on='village_id');strictd=set(dm.loc[dm.scenario.eq('STRICT')&dm.D,'village_id'])
 ji=collections.Counter(r['village_id'] for r in joint if r['common_effective_m']>=100)
 dcan['joint_scope_completeness']=dcan.village_id.map(ji).fillna(0);dcan['STRICT']=dcan.village_id.isin(strictd);dcan['OFR_distance']=abs(dcan.observed_to_fitted_ratio-1)
 dcan=dcan.sort_values(['STRICT','joint_scope_completeness','OFR_distance','absolute_residual','village_id'],ascending=[False,False,True,True,True])
 for order,r in enumerate(dcan.to_dict('records'),1):rank.append({'case_type':'D','rank':order,'unit_id':r['village_id'],'MAIN':True,'STRICT':r['STRICT'],'A_class':'','ordered_keys':['STRICT','joint_scope_completeness','OFR_distance','absolute_residual','village_id'],'D_env':None,'scope_completeness':r['joint_scope_completeness'],'scope_length':None,'road_gap':None})
 out('candidate_display_priority_registry.csv',rank)
 dictionaries=[{'variable':c,'unit':'See pinned3.2 dictionary; derived matching fields defined in frozen Protocol','NA_policy':'No arbitrary constants or imputation; missing/zero denominator fails gate','source':'Saved village/scoped traffic aggregates only'} for c in p.columns]
 out('matching_variable_dictionary.csv',dictionaries)
 checkpoint('CP04',['case_threshold_sensitivity_summary.csv','one_threshold_at_a_time_sensitivity.csv','candidate_display_priority_registry.csv'],'Fixed three scenarios and one-at-a-time sensitivity complete','Figures,Notebook,independent verification and3.3seal')
 print(pd.DataFrame(summary)[['scenario','case_type','qualified_villages','qualified_pairs','qualified_comparison_scopes']].to_string(index=False))
if __name__=='__main__':main()
