"""CP05/06. Apply unchanged gates to saved numeric scopes; no new research inputs."""
from common import *
P=K/'data/temp/arterial_traffic_exposure_3_3'
DATES=['E0','W14','W28','W56','D14','D28','D56']

def main():
 assert not (D/'evidence/CP05.json').exists();protected_check()
 p=input_csv(P/'all_candidate_village_pairs_6441.csv').set_index('pair_id',drop=False)
 old=input_csv(P/'case_threshold_membership_registry.csv');obs=input_csv(P/'reviewed_case_traffic_observations.csv')
 sc=load('scope_pair_date_compatibility_registry.csv');od=input_csv(P/'type_D_reference_candidates.csv')
 originalsc=input_csv(P/'pair_traffic_scope_eligibility.csv')
 ar=[];bs=[];c2s=[];gate=[];summ=[];over=[];transition=[];independent_e0=[]
 bscope=[];ascope=[];c2scope=[]
 for level,h in THRESH.items():
  mm=old.loc[old.scenario.eq(level)].set_index('pair_id');avail=set(obs.loc[obs.interpretable&obs.effective_length_m.ge(h['length']),'village_id'])
  # Fresh formulas reproduce original A rather than relying solely on readback.
  aa=p.D_env.le(h['env'])&p.D_max.le(h['max'])&p.model_mean_ratio.le(h['mu'])&p.accident_ratio.ge(h['acc_ratio'])&p.accident_absolute_gap.ge(h['acc_gap'])&p.a_Q1&p.b_Q1&p.village_a.isin(avail)&p.village_b.isin(avail)
  assert set(p.loc[aa,'pair_id'])==set(mm.loc[mm.A].index)
  originalvalid=originalsc.loc[originalsc.minimum_effective_m.ge(h['length'])]
  oc=set(originalvalid.loc[originalvalid.shared_type.eq('C1_EXACT_SHARED_PROXY'),'pair_id'])
  cc=p.pair_id.isin(oc)&p.D_road_max.ge(h['road_gap']);assert set(p.loc[cc,'pair_id'])==set(mm.loc[mm.C].index)
  dv=od.loc[od.scenario.eq(level)].copy()
  dcalc=dv.observed_to_fitted_ratio.between(h['ofr_low'],h['ofr_high'])&dv.absolute_residual.le(h['resid'])&dv.updated_Q1&dv.updated_Q2&dv.updated_Q4&dv.village_id.isin(avail)
  assert set(dv.loc[dcalc,'village_id'])==set(dv.loc[dv.D,'village_id'])
  base=sc.loc[sc.semantic_qualified&sc.positive_effective_geometry&sc.minimum_effective_m.ge(h['length'])]
  for date in DATES:
   valid=base.loc[base[date]]
   distinct=valid.loc[valid['Q6_'+date]]
   bg=distinct.loc[distinct.traffic_ratio.ge(h['traffic_ratio'])]
   bp=set(bg.pair_id)&set(p.loc[p.D_env.le(h['env'])&p.D_max.le(h['max']),'pair_id'])
   bg=bg.loc[bg.pair_id.isin(bp)]
   cs=valid.loc[valid.C2_partial_shared&valid.pair_id.isin(p.loc[p.D_road_max.ge(h['road_gap']),'pair_id'])];cp=set(cs.pair_id)
   bscope.extend(dict(case_scenario=level,date_scenario=date,**r) for r in bg.to_dict('records'))
   c2scope.extend(dict(case_scenario=level,date_scenario=date,**r) for r in cs.to_dict('records'))
   exact=set(base.loc[base.E0&base.C1_exact_shared,'pair_id'])
   dist=set(distinct.pair_id);part=set(valid.loc[valid.C2_partial_shared,'pair_id'])
   for r in p.to_dict('records'):
    key=r['pair_id'];af=bool(aa.loc[key]);bpass=key in bp;cpass=key in cp
    if af:
     z=valid.loc[valid.pair_id.eq(key)];zdist=z.loc[z['Q6_'+date]]
     ex=key in exact;ds=key in dist;ps=key in part
     # Preserve original direct status separately from new (potentially overlapping) flags.
     arec={'case_scenario':level,'date_scenario':date,'pair_id':key,'village_a':r['village_a'],'village_b':r['village_b'],'original_A_class':mm.loc[key,'A_class'],
       'exact_shared_DIRECT':ex,'distinct_source_DIRECT':ds,'partial_shared_exploratory':ps,'CONTEXT_no_comparable_scope':not(ex or ds or ps),
       'original_CONTEXT_converted':mm.loc[key,'A_class']=='A-CONTEXT' and ds,'original_DIRECT_gained_distinct':mm.loc[key,'A_class']=='A-DIRECT' and ds,
       'distinct_scopes':len(zdist),'exact_scopes':len(base.loc[base.pair_id.eq(key)&base.E0&base.C1_exact_shared]),'partial_scopes':int(z.C2_partial_shared.sum()),'original_A_qualification_unchanged':True}
     ar.append(arec)
     for sr in z.to_dict('records'):ascope.append({'case_scenario':level,'date_scenario':date,'pair_id':key,'scope_id':sr['scope_id'],
      'distinct_source_DIRECT':bool(sr['Q6_'+date]),'partial_shared_exploratory':bool(sr['C2_partial_shared']),
      'traffic_difference_and_accident_difference_opposite':bool(sr['a_minus_b']*r['observed_accident_count_a_minus_b']<0)})
    # Complete pair universe, all failed gates retained with compact booleans, no duplicate background values.
    gate.append({'case_scenario':level,'date_scenario':date,'pair_id':key,'original_A':af,'B':bpass,'C1_preserved':bool(cc.loc[key]),'C2_exploratory':cpass,
      'B_environment_RMS':r['D_env']<=h['env'],'B_environment_max':r['D_max']<=h['max'],
      'B_distinct_compatible_length_scope':key in dist,'B_traffic_ratio_scope':key in set(distinct.loc[distinct.traffic_ratio.ge(h['traffic_ratio']),'pair_id']),
      'C2_road_difference':r['D_road_max']>=h['road_gap'],'C2_partial_compatible_length_scope':key in set(valid.loc[valid.C2_partial_shared,'pair_id'])})
    if bpass:
     gg=bg.loc[bg.pair_id.eq(key)];contexts=set(zip(gg.year,gg.metric,gg.window,gg.direction,gg.road_family))
     bs.append({'case_scenario':level,'date_scenario':date,**r,'B':True,'scopes':len(gg),'scope_ids':gg.scope_id.tolist(),'scope_context_completeness':len(contexts),
       'maximum_own_span_days':max(gg.a_own_span_days.max(),gg.b_own_span_days.max()),'minimum_actual_scope_m':gg.minimum_effective_m.min(),
       'maximum_four_endpoint_span_days':gg.four_endpoint_span_days.max(),'original_B':bool(mm.loc[key,'B']), 'A_overlap':af,
       'statistical_independence':False,'ranking_uses_outcomes':False})
    if cpass:
     gg=cs.loc[cs.pair_id.eq(key)];c2s.append({'case_scenario':level,'date_scenario':date,**r,'scopes':len(gg),'scope_ids':gg.scope_id.tolist(),
       'scope_context_completeness':len(set(zip(gg.year,gg.metric,gg.window,gg.direction,gg.road_family))),'minimum_actual_scope_m':gg.minimum_effective_m.min(),
       'new_design_not_original_C1':True,'ranking_uses_outcomes':False})
    if af and bpass:over.append({'case_scenario':level,'date_scenario':date,'pair_id':key,'A':True,'B':True,'not_causal':True})
   aaout=[x for x in ar if x['case_scenario']==level and x['date_scenario']==date]
   for ty,num,scnum in [('A',int(aa.sum()),sum(x['distinct_scopes'] for x in aaout)),('B',len(bp),len(bg)),('C1',int(cc.sum()),len(originalvalid.loc[originalvalid.shared_type.eq('C1_EXACT_SHARED_PROXY')&originalvalid.pair_id.isin(p.loc[cc,'pair_id'])])),('C2',len(cp),len(cs)),('D',int(dcalc.sum()),int(dv.loc[dcalc,'individual_scope_count'].sum()))]:
    summ.append({'case_scenario':level,'date_scenario':date,'case_type':ty,'qualified_pairs':num if ty!='D' else 0,'qualified_villages':num if ty=='D' else len(set(p.loc[p.pair_id.isin(bp if ty=='B' else cp if ty=='C2' else p.loc[aa if ty=='A' else cc,'pair_id']),'village_a'])|set(p.loc[p.pair_id.isin(bp if ty=='B' else cp if ty=='C2' else p.loc[aa if ty=='A' else cc,'pair_id']),'village_b'])), 'qualified_scopes':scnum,
      'A_exact_shared_pairs':sum(x['exact_shared_DIRECT'] for x in aaout) if ty=='A' else None,'A_distinct_pairs':sum(x['distinct_source_DIRECT'] for x in aaout) if ty=='A' else None,'A_partial_pairs':sum(x['partial_shared_exploratory'] for x in aaout) if ty=='A' else None,'A_context_pairs':sum(x['CONTEXT_no_comparable_scope'] for x in aaout) if ty=='A' else None})
   if date=='E0':
    assert bp==set(mm.loc[mm.B].index)
    independent_e0.append({'case_scenario':level,'A_recomputed':int(aa.sum()),'DIRECT_recomputed':len(set(originalvalid.pair_id)&set(p.loc[aa,'pair_id'])),'B_recomputed':len(bp),'C1_recomputed':int(cc.sum()),'D_recomputed':int(dcalc.sum()),'matches_original':True})
 out('type_A_revised_direct_context_registry.csv',ar)
 out('type_A_context_conversion_registry.csv',[r for r in ar if r['original_CONTEXT_converted'] or r['original_DIRECT_gained_distinct']])
 out('type_A_distinct_source_comparison.csv',[r for r in ascope if r['distinct_source_DIRECT']])
 out('type_A_all_scope_application.csv',ascope)
 out('type_B_temporal_case_registry.csv',bs);out('type_B_all_scope_comparison.csv',bscope)
 out('type_AB_overlap_registry.csv',over,fields=['case_scenario','date_scenario','pair_id','A','B','not_causal'])
 out('type_C2_partial_shared_registry.csv',c2s);out('type_C2_temporal_comparison.csv',c2scope)
 out('revised_pair_gate_registry.csv',gate);out('temporal_by_case_threshold_summary.csv',summ)
 out('independent_E0_case_gate_reproduction.csv',independent_e0)
 checkpoint('CP05',['type_A_revised_direct_context_registry.csv','type_B_temporal_case_registry.csv','type_B_all_scope_comparison.csv','revised_pair_gate_registry.csv','independent_E0_case_gate_reproduction.csv'],'Original A and E0 case gates independently recomputed; seven B date applications','C1/C2/D detailed comparison and old selection audit')
 # C1/D unchanged under every date scenario; detail saved separately by audit script.
 out('type_C1_preservation_audit.csv',[{'case_scenario':l,'original_pairs':int(old.loc[old.scenario.eq(l),'C'].sum()),'revised_pairs':int(old.loc[old.scenario.eq(l),'C'].sum()),'dates_do_not_change_original_C1':True} for l in THRESH])
 out('candidate_membership_transition_registry.csv',[{'case_scenario':r['case_scenario'],'date_scenario':r['date_scenario'],'pair_id':r['pair_id'],'original_B':r['original_B'],'revised_B':True,'new_date_qualified':not r['original_B']} for r in bs])
 out('revised_case_type_overlap_registry.csv',pd.DataFrame(gate)[['case_scenario','date_scenario','pair_id','original_A','B','C1_preserved','C2_exploratory']])
 checkpoint('CP06',['type_C1_preservation_audit.csv','type_C2_partial_shared_registry.csv','type_C2_temporal_comparison.csv','temporal_by_case_threshold_summary.csv'],'Original C1/D preserved; C2 separate exploratory design','All13 STRICT C1/8 STRICT D and selection evidence')
 print(pd.DataFrame(summ).query("case_scenario=='MAIN'")[['date_scenario','case_type','qualified_pairs','qualified_villages','A_distinct_pairs','A_context_pairs']].to_string(index=False))
if __name__=='__main__':main()
