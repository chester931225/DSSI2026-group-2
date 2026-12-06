"""CP08: deterministic packages from sealed3.3 only, no new matching gates."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3'
STATUS='PROPOSED_PENDING_STUDENT_ACCEPTANCE'
def main():
 assert not (D/'proposed_case_package_A.csv').exists();protected_check()
 rank=input_csv(Q/'candidate_display_priority_registry.csv');v=input_csv(Q/'village_case_input_114.csv').set_index('village_id')
 sc=input_csv(Q/'pair_traffic_scope_eligibility.csv');gate=input_csv(Q/'scope_threshold_qualification.csv');obs=input_csv(Q/'reviewed_case_traffic_observations.csv')
 pair=input_csv(Q/'all_candidate_village_pairs_6441.csv').set_index('pair_id');membership=input_csv(Q/'case_threshold_membership_registry.csv')
 rby={t:rank.loc[rank.case_type.eq(t)].sort_values('rank').to_dict('records') for t in ['A','B','C','D']}
 packages={x:[] for x in 'ABC'}
 def add(plan,ty,unit,scenario='MAIN',reason='Frozen display priority'):
  if any(r['case_type']==ty and r['unit_id']==unit for r in packages[plan]):return
  ids=unit.split('|');old={x for r in packages[plan] for x in r['unit_id'].split('|')}
  if len(old|set(ids))>8:return
  packages[plan].append({'plan':plan,'case_type':ty,'unit_id':unit,'scenario':scenario,'reason':reason,'status':STATUS,'role_id':plan+'_'+ty+'_'+str(len(packages[plan])+1),
    'strict_qualified':next((r['STRICT'] for r in rby[ty] if r['unit_id']==unit),False),'exploratory_not_MAIN':scenario=='RELAXED'})
 if rby['A']:add('A','A',rby['A'][0]['unit_id'])
 secondary='B' if rby['B'] else 'C'
 if rby[secondary]:add('A',secondary,rby[secondary][0]['unit_id'],reason='MAIN B absent -> C1 complementary question' if secondary=='C' else 'MAIN B')
 usedroads=set()
 for r in packages['A']:
  if r['case_type'] in ['B','C']:usedroads.update(sc.loc[sc.pair_id.eq(r['unit_id']),'road_family'])
 for ty in ['C','B']:
  found=False
  for r in rby[ty]:
   if any(x['unit_id']==r['unit_id'] for x in packages['A']):continue
   roads=set(sc.loc[sc.pair_id.eq(r['unit_id']),'road_family'])
   if roads-usedroads:add('A',ty,r['unit_id'],reason='Complementary MAIN case with a new road');found=True;break
  if found:break
 for r in rby['D']:
  ids={i for z in packages['A'] for i in z['unit_id'].split('|')}
  if len(ids)<8 and r['unit_id'] not in ids:add('A','D',r['unit_id']);break
 for ty in ['A',secondary,'D']:
  rs=[r for r in rby[ty] if r['STRICT']] or rby[ty]
  if rs:
   old={i for z in packages['B'] for i in z['unit_id'].split('|')};rr=next((r for r in rs if len(old|set(r['unit_id'].split('|')))<=6),None)
   if rr:add('B',ty,rr['unit_id'],reason='STRICT preferred; explicitly MAIN fallback if no STRICT' if not rr['STRICT'] else 'STRICT conservative source-qualified case')
 cc=next((r for r in rby['C'] if '興隆路' in set(sc.loc[sc.pair_id.eq(r['unit_id']),'road_family'])),None)
 if cc:add('C','C',cc['unit_id'],reason='MAIN C1 saved Xinglong crossyear alternative context')
 else:
  ar={x for r in packages['A'] for x in sc.loc[sc.pair_id.eq(r['unit_id']),'road_family']}
  rr=next((r for r in rby['C'] if set(sc.loc[sc.pair_id.eq(r['unit_id']),'road_family'])-ar),None)
  if rr:add('C','C',rr['unit_id'],reason='Different MAIN road context')
 aunits={r['unit_id'] for r in packages['A'] if r['case_type']=='A'}
 rr=next((r for r in rby['A'] if r['unit_id'] not in aunits),None)
 if rr:add('C','A',rr['unit_id'],reason='Next frozen MAIN A alternative; not accident-direction optimization')
 ids={i for r in packages['C'] for i in r['unit_id'].split('|')};rr=next((r for r in rby['D'] if r['unit_id'] not in ids),None)
 if rr:add('C','D',rr['unit_id'])
 relaxed=membership.loc[membership.scenario.eq('RELAXED')&membership.B].copy()
 if len(relaxed):
  relaxed['D_env']=relaxed.pair_id.map(pair.D_env);rr=relaxed.sort_values(['D_env','pair_id']).iloc[0]
  add('C','B',rr.pair_id,'RELAXED','Exploratory alternative only; original MAIN environmental gates failed; never upgrade')
 rolerows=[r for p in packages.values() for r in p];out('case_role_registry.csv',rolerows)
 member=[];usage=collections.defaultdict(lambda:{'plans':set(),'roles':set(),'comparison_use':set()});scoperows=[]
 for plan,rr in packages.items():
  tmp=[]
  for role in rr:
   ty=role['case_type'];ids=role['unit_id'].split('|');h=THRESH[role['scenario']]
   for vid in ids:
    rr0=dict(role,village_id=vid,district_name=v.loc[vid,'district_name'],village_name=v.loc[vid,'village_name'],original104=bool(v.loc[vid,'original_104_flag']),new10=bool(v.loc[vid,'new_10_flag']),partner_ids=[x for x in ids if x!=vid]);tmp.append(rr0);member.append(rr0)
   use=[]
   if ty=='D':
    use=obs.loc[obs.village_id.eq(ids[0])&obs.interpretable&obs.effective_length_m.ge(h['length'])].to_dict('records')
   else:
    possible=sc.loc[sc.pair_id.eq(role['unit_id'])&sc.minimum_effective_m.ge(h['length'])]
    if ty=='B':passed=set(gate.loc[gate.scenario.eq(role['scenario'])&gate.B_scope_pass,'scope_id']);possible=possible.loc[possible.scope_id.isin(passed)]
    if ty=='C':passed=set(gate.loc[gate.scenario.eq(role['scenario'])&gate.C1_scope_pass,'scope_id']);possible=possible.loc[possible.scope_id.isin(passed)]
    for z in possible.to_dict('records'):
     scoperows.append(dict(z,role_id=role['role_id'],plan=plan,case_type=ty,scenario=role['scenario'],status=STATUS))
     for pre in ['a','b']:
      oo=obs.loc[obs.village_id.eq(z['village_'+pre])&obs.observation_id.eq(z[pre+'_observation_id'])];assert len(oo)==1;use.extend(oo.to_dict('records'))
    if ty=='A' and possible.empty:
     use=obs.loc[obs.village_id.isin(ids)&obs.interpretable&obs.effective_length_m.ge(h['length'])].to_dict('records')
   assert use,'Every proposed role needs an actual qualified range'
   for o in use:
    k=(o['village_id'],o['observation_id']);usage[k]['plans'].add(plan);usage[k]['roles'].add(role['role_id']);usage[k]['comparison_use'].add('INDIVIDUAL_CONTEXT_ONLY' if ty=='A' and not any(z['role_id']==role['role_id'] for z in scoperows) else ('AUXILIARY_REFERENCE_ONLY' if ty=='D' else 'MATCHED_SAME_LEVEL_ENDPOINT_PROXY'))
  out('proposed_case_package_'+plan+'.csv',tmp)
 selected=sorted({r['village_id'] for r in member});final=[]
 for vid in selected:
  mm=[r for r in member if r['village_id']==vid];final.append(dict(v.loc[vid].to_dict(),village_id=vid,plans=sorted({r['plan'] for r in mm}),case_roles=sorted({r['case_type'] for r in mm}),role_ids=[r['role_id'] for r in mm],partners=sorted({x for r in mm for x in r['partner_ids']}),status=STATUS))
 out('proposed_final_case_registry.csv',final)
 used=[]
 for (vid,oid),meta in sorted(usage.items()):
  r=obs.loc[obs.village_id.eq(vid)&obs.observation_id.eq(oid)].iloc[0].to_dict();r.update({k:sorted(v) for k,v in meta.items()},status=STATUS);used.append(r)
 out('selected_candidate_traffic_scope_registry.csv',used)
 out('selected_pair_scope_registry.csv',scoperows)
 out('case_role_overlap_registry.csv',[{'village_id':vid,'plans':sorted({r['plan'] for r in member if r['village_id']==vid}),'role_ids':[r['role_id'] for r in member if r['village_id']==vid],'unique_village_count':1,'not_independent_repeated_role':True} for vid in selected])
 # Full per-observation lineage, no variant/window/mode counted as independent road.
 lineage=[]
 for r in used:lineage.append({k:r[k] for k in ['village_id','observation_id','segment_id','logical_pair_id','road_family','calendar_year','metric','window','direction','endpoint_date_regime','upstream_site','downstream_site','upstream_approach','downstream_approach','source_pair','endpoint_identity','upstream_source_SHA','downstream_source_SHA','original_directed_edge_ids','plans','roles','native_unresolved_source_caveat','unadjusted_count_status','unadjusted_count_proxy']})
 out('selected_candidate_source_lineage.csv',lineage)
 geometry=input_csv(C/'evidence/cumulative_edge_village_geometry.csv');keys={(r['village_id'],e) for r in used for e in j(r['original_directed_edge_ids'])}
 selected_geo=[r for r in geometry.to_dict('records') if (r['village_id'],r['directed_edge_id']) in keys];out('selected_candidate_segment_geometry_registry.csv',selected_geo)
 depend=[];comparison=[];full_dep=input_csv(Q/'pair_source_dependency_full_registry.csv')
 for plan,roles in packages.items():
  oo=[r for r in used if plan in r['plans']];vids={r['village_id'] for r in oo}
  sets={'roads':{r['road_family'] for r in oo},'logical_pairs':{r['logical_pair_id'] for r in oo},'original_edges':{e for r in oo for e in j(r['original_directed_edge_ids'])},
   'native_source_IDs':{e for r in oo for e in j(r['source_pair'])},'endpoint_approaches':{e for r in oo for e in j(r['endpoint_identity'])},'workbooks':{r[f] for r in oo for f in ['upstream_source_SHA','downstream_source_SHA']},'years':{str(r['calendar_year']) for r in oo},'dates':{e for r in oo for ff in ['upstream_date','downstream_date'] for e in j(r[ff])}}
  comparison.append({'plan':plan,'status':STATUS,'distinct_villages':len(vids),'case_groups':len(roles),'types':sorted({r['case_type'] for r in roles}),'districts':sorted(set(v.loc[list(vids)].district_name)),**{k+'_count':len(x) for k,x in sets.items()},'roads':sorted(sets['roads']),'date_range':sorted(sets['dates']),'exploratory_RELAXED_roles':sum(r['scenario']=='RELAXED' for r in roles),'new10_count':sum(bool(v.loc[i,'new_10_flag']) for i in vids),'not_effective_statistical_N':True,
    'benefit':'A/C/D MAIN complementary; B MAIN unavailable' if plan=='A' else ('STRICT conservative fewer cases' if plan=='B' else 'Different saved road/crossyear context; RELAXED B only exploratory'),
    'cost':'Counts of actual saved scopes/edges/sources only; future event-schema audit, ambiguity spatial matching and sensitivity still required; no invented hours'})
  for r in full_dep.loc[full_dep.village_a.isin(vids)&full_dep.village_b.isin(vids)].to_dict('records'):
   r.update(plan=plan,status=STATUS);depend.append(r)
 out('case_package_comparison.csv',comparison);out('case_package_dependency_registry.csv',depend)
 envcols=['village_id','district_name','village_name','original_104_flag','new_10_flag']+ENV+['road_length_km','major_road_length_km','ordinary_junction_nodes']
 acccols=['village_id','accidents_2024','accidents_2025','observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','injuries_per_valid_accident','intersection_count','nonintersection_count','location_unknown_count','intersection_share_known','nonintersection_share_known','T1','T2','T3','T4','T5','T1_share','T2_share','T3_share','T4_share','T5_share','exact_AM_07_09_accidents']
 modcols=['village_id','model_id','fitted_conditional_mean','raw_residual','absolute_residual','observed_to_fitted_ratio','updated_Q1','updated_Q2','updated_Q3','updated_Q4','updated_Q5','updated_Q6','updated_Q7']
 for name,cols in [('environment',envcols),('accident',acccols),('model',modcols)]:out('selected_candidate_'+name+'_profiles.csv' if name=='environment' else 'selected_candidate_'+name+'_background.csv',v.loc[selected].reset_index()[cols])
 rationale='''# 方案選擇理由
所有案例均PROPOSED_PENDING_STUDENT_ACCEPTANCE。Plan A依事前規則先取MAIN A（DIRECT／STRICT優先），B MAIN不存在則取C1，再加入不同道路C1及D，沒有依B/C事故方向排序；Plan B保留STRICT優先，可少於6里；Plan C先使用興隆跨年地理情境，再取其他MAIN A及D，如原RELAXED B可容納則明示探索性而非MAIN。地理多樣性不能使不合格者升格。
同里多角色只算一里。全部適用範圍另存selected_pair_scope_registry及selected_candidate_traffic_scope_registry；個別原生事件不是全里交通量。共享来源不是控制真实暴露，C1同一代理在不同里数值相同是来源定义而非两个独立测量。MAIN B缺席不得以替代门槛掩盖。各方案工程成本以来源、原边、范围及未完成语意义务呈现，不捏造工时。不执行道路事故配对或活动效果估计。
'''
 write(D/'case_package_selection_rationale.md',rationale)
 checkpoint('CP08',['proposed_case_package_A.csv','proposed_case_package_B.csv','proposed_case_package_C.csv','proposed_final_case_registry.csv','case_package_dependency_registry.csv'],'Three plans and unique-village/source dependence saved','Case/Pair Cards, future contracts and figures')
 print(pd.DataFrame(comparison)[['plan','distinct_villages','case_groups','types','roads']].to_string(index=False))
 print(pd.DataFrame(final)[['district_name','village_name','plans','case_roles']].to_string(index=False))
if __name__=='__main__':main()
