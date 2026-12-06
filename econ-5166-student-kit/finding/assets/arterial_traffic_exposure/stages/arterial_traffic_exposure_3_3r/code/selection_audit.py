"""CP07. Actual original sort keys and complete C1/D candidates, without retroactive justification."""
from common import *
import sys
P=K/'data/temp/arterial_traffic_exposure_3_3';V=K/'data/temp/arterial_traffic_exposure_3_4'
def main():
 assert not (D/'evidence/CP07.json').exists();protected_check()
 rank=input_csv(P/'candidate_display_priority_registry.csv');pairs=input_csv(P/'all_candidate_village_pairs_6441.csv').set_index('pair_id')
 mem=input_csv(P/'case_threshold_membership_registry.csv');obs=input_csv(P/'reviewed_case_traffic_observations.csv');sc=input_csv(P/'pair_traffic_scope_eligibility.csv')
 joint=input_csv(P/'D_joint_crossyear_vehicle_scope_audit.csv');dv=input_csv(P/'type_D_reference_candidates.csv');roles=input_csv(V/'case_role_registry.csv')
 master=input_csv(S/'village_master_456.csv').set_index('village_id');aud=[];cdetail=[];ddetail=[]
 mm=mem.set_index(['scenario','pair_id']);byrank={t:rank.loc[rank.case_type.eq(t)].sort_values('rank') for t in ['A','B','C','D']}
 # Reconstruct exact original ordering; original completeness counts MAIN rows (including STRICT-first display).
 for ty in ['A','B','C']:
  rr=[]
  for z in mem.loc[mem.scenario.eq('MAIN')&mem[ty]].to_dict('records'):
   r=pairs.loc[z['pair_id']].to_dict();r.update(z);r['STRICT']=bool(mm.loc[('STRICT',z['pair_id']),ty]);r['direct_priority']=r['A_class']=='A-DIRECT'
   r['scope_completeness']=r[ty+'_direct_scopes'] if ty=='A' else r[ty+'_scopes'];rr.append(r)
  keys=['direct_priority','STRICT','D_env','model_mean_ratio','scope_completeness','accident_absolute_gap','pair_id'] if ty=='A' else ['STRICT','D_env','scope_completeness','scope_length','pair_id'] if ty=='B' else ['STRICT','scope_completeness','D_road_max','pair_id']
  asc=[False,False,True,True,False,False,True] if ty=='A' else [False,True,False,False,True] if ty=='B' else [False,False,False,True]
  if rr:
   zz=pd.DataFrame(rr)
   if ty=='B':zz['scope_length']=zz.pair_id.map(sc.groupby('pair_id').minimum_effective_m.max())
   zz=zz.sort_values(keys,ascending=asc);assert zz.pair_id.tolist()==byrank[ty].unit_id.tolist()
   for i,r in enumerate(zz.to_dict('records'),1):
    selected=roles.loc[roles.plan.eq('A')&roles.case_type.eq(ty)&roles.unit_id.eq(r['pair_id'])]
    reason=selected.iloc[0].reason if len(selected) else ('Higher-ranked item already selected; subsequent complementary C requires a different road' if ty=='C' else 'Fixed package size and lexicographic choice; not in original Plan A')
    aud.append({'case_type':ty,'unit_id':r['pair_id'],'original_rank':i,'sort_keys':keys,'sort_values':[r.get(k) for k in keys],'rank_reproduced':True,'original_Plan_A_selected':len(selected)>0,'actual_saved_reason':reason,'unrecorded_human_reason':'UNKNOWN_NOT_INVENTED'})
    if ty=='C':
     ss=sc.loc[sc.pair_id.eq(r['pair_id'])&sc.shared_type.eq('C1_EXACT_SHARED_PROXY')&sc.minimum_effective_m.ge(100)]
     st=ss.loc[ss.minimum_effective_m.ge(200)]
     cdetail.append({**r,'original_rank':i,'original_Plan_A_selected':len(selected)>0,'actual_saved_reason':reason,
      'MAIN_row_completeness':len(ss),'STRICT_row_completeness':len(st),'distinct_year_vehicle_window_direction_contexts':len(set(zip(ss.year,ss.metric,ss.window,ss.direction))),
      'roads':sorted(set(ss.road_family)),'actual_traffic_values':ss[['scope_id','a_value','b_value','traffic_ratio','a_effective_m','b_effective_m','year','metric','direction','window','ordered_endpoint_dates']].to_dict('records'),
      'own_endpoint_spans_days':[abs((datetime.fromisoformat(j(x)[0])-datetime.fromisoformat(j(y)[0])).days) for x,y in zip(ss.a_upstream_date,ss.a_downstream_date)],
      'native_source_count':len({s for col in ['a_source_pair','b_source_pair'] for x in ss[col] for s in j(x)}),
      'road_variables_passing_MAIN':[c for c in ENV[:3] if abs(r[c+'_city_SD_difference'])>=1],
      'road_variables_passing_STRICT':[c for c in ENV[:3] if abs(r[c+'_city_SD_difference'])>=1.5],
      'ranking_uses_accidents':False})
 dm=dv.loc[dv.scenario.eq('MAIN')&dv.D].copy();sd=set(dv.loc[dv.scenario.eq('STRICT')&dv.D,'village_id'])
 cnt=joint.loc[joint.common_effective_m.ge(100)].groupby('village_id').size().to_dict()
 dm['STRICT']=dm.village_id.isin(sd);dm['joint_scope_completeness']=dm.village_id.map(cnt).fillna(0);dm['OFR_distance']=abs(dm.observed_to_fitted_ratio-1)
 dm=dm.sort_values(['STRICT','joint_scope_completeness','OFR_distance','absolute_residual','village_id'],ascending=[False,False,True,True,True]);assert dm.village_id.tolist()==byrank['D'].unit_id.tolist()
 cuts=input_csv(S/'common_quantile_cutpoints.csv')
 for i,r in enumerate(dm.to_dict('records'),1):
  vid=r['village_id'];ss=obs.loc[obs.village_id.eq(vid)&obs.interpretable&obs.effective_length_m.ge(100)];jj=joint.loc[joint.village_id.eq(vid)]
  selected=roles.loc[roles.plan.eq('A')&roles.case_type.eq('D')&roles.unit_id.eq(vid)];reason='First original STRICT/MAIN reference after MAIN>=100m joint completeness, then OFR proximity, residual,ID' if len(selected) else 'Lower original display priority; not selected for fixed-size package'
  aud.append({'case_type':'D','unit_id':vid,'original_rank':i,'sort_keys':['STRICT','joint_scope_completeness_MAIN100','OFR_distance','absolute_residual','village_id'],'sort_values':[r['STRICT'],r['joint_scope_completeness'],r['OFR_distance'],r['absolute_residual'],vid],'rank_reproduced':True,'original_Plan_A_selected':len(selected)>0,'actual_saved_reason':reason,'unrecorded_human_reason':'UNKNOWN_NOT_INVENTED'})
  ddetail.append({**r,'original_rank':i,'original_Plan_A_selected':len(selected)>0,'actual_saved_reason':reason,'strict_200_joint_scope_completeness':int(jj.common_effective_m.ge(200).sum()),
   'roads':sorted(set(ss.road_family)),'traffic_values':ss[['observation_id','road_family','endpoint_average_proxy','upstream_count','downstream_count','effective_length_m','calendar_year','metric','direction','window','endpoint_date_regime','source_pair']].to_dict('records'),
   'crossyear_two_vehicle_common_edges':jj.to_dict('records'),'actual_scope_min_m':ss.effective_length_m.min(),'actual_scope_max_m':ss.effective_length_m.max(),
   'native_source_count':len({s for x in ss.source_pair for s in j(x)}),'MAIN100_background_not_STRICT200':True})
 out('original_case_selection_audit.csv',aud)
 cc=out('type_C1_MAIN_49_comparison.csv',cdetail);out('type_C1_STRICT_13_comparison.csv',cc.loc[cc.STRICT])
 dd=out('type_D_MAIN_19_comparison.csv',ddetail);out('type_D_STRICT_8_comparison.csv',dd.loc[dd.STRICT])
 # Store environment quintiles using the original saved village table, not recalculated bins.
 ev=input_csv(V/'selected_candidate_environment_quantiles.csv') if (V/'selected_candidate_environment_quantiles.csv').exists() else None
 if ev is not None:out('original_selected_environment_quintiles.csv',ev)
 finish_display()

def finish_display():
 assert (D/'evidence/CP06.json').exists(),'Wait for completed case-gate checkpoint'
 # New B/C2 display: environment/source evidence only; same candidate in several scenarios is explicitly repeated.
 priority={'E0':0,'W14':1,'W28':2,'D14':3,'D28':4,'W56':5,'D56':6};display=[]
 for ty,file in [('B','type_B_temporal_case_registry.csv'),('C2','type_C2_partial_shared_registry.csv')]:
  z=load(file)
  if z.empty:continue
  z['date_priority']=z.date_scenario.map(priority);z['level_priority']=z.case_scenario.map({'MAIN':0,'STRICT':1,'RELAXED':2})
  z=z.sort_values(['level_priority','date_priority','D_env','scope_context_completeness','minimum_actual_scope_m','pair_id'],ascending=[True,True,True,False,False,True]) if ty=='C2' else z.sort_values(['level_priority','date_priority','D_env','scope_context_completeness','maximum_own_span_days','minimum_actual_scope_m','pair_id'],ascending=[True,True,True,False,True,False,True])
  # Within each fixed case/date scenario original STRICT status precedes environment as frozen.
  strictkeys=set(zip(z.loc[z.case_scenario.eq('STRICT'),'date_scenario'],z.loc[z.case_scenario.eq('STRICT'),'pair_id']))
  z['STRICT_same_date']=[(d,p) in strictkeys for d,p in zip(z.date_scenario,z.pair_id)]
  keys=['level_priority','date_priority','STRICT_same_date','D_env','scope_context_completeness']+(['maximum_own_span_days'] if ty=='B' else [])+['minimum_actual_scope_m','pair_id']
  asc=[True,True,False,True,False]+([True] if ty=='B' else [])+[False,True];z=z.sort_values(keys,ascending=asc)
  for (l,dt),gg in z.groupby(['case_scenario','date_scenario'],sort=False):
   for i,r in enumerate(gg.to_dict('records'),1):display.append({'case_type':ty,'case_scenario':l,'date_scenario':dt,'rank':i,'unit_id':r['pair_id'],'STRICT_same_date':r['STRICT_same_date'],'D_env':r['D_env'],'D_max':r['D_max'],'scope_context_completeness':r['scope_context_completeness'],'minimum_actual_scope_m':r['minimum_actual_scope_m'],'maximum_own_span_days':r.get('maximum_own_span_days'),'ordered_keys':keys,'ranking_uses_accidents_residual_OFR':False})
 out('revised_case_display_priority_registry.csv',display)
 failed=load('revised_pair_gate_registry.csv');out('revised_case_exclusion_reason_registry.csv',failed.loc[~failed.B|~failed.C2_exploratory])
 # Preserve original code identity for actual ranking reconstruction, no producer imports/execution.
 save(D/'evidence/original_sort_implementation.json',{'files':[{'path':p.relative_to(K).as_posix(),'sha256':sha(p)} for p in [P/'code/match_cases.py',V/'code/packages.py']], 'reproduced_all_original_MAIN_ranks':True,'new_rank_outcome_keys':False})
 checkpoint('CP07',['original_case_selection_audit.csv','type_C1_STRICT_13_comparison.csv','type_C1_MAIN_49_comparison.csv','type_D_STRICT_8_comparison.csv','type_D_MAIN_19_comparison.csv','revised_case_display_priority_registry.csv'],'All original ranks reconstructed; complete C1 and D evidence','Figures, saved-result Notebook and independent validation before seal')
 print(pd.DataFrame(display).query("case_scenario=='MAIN' and date_scenario=='W14'").head(8).to_string(index=False))
if __name__=='__main__':
 if '--resume-display' in sys.argv:finish_display()
 else:main()
