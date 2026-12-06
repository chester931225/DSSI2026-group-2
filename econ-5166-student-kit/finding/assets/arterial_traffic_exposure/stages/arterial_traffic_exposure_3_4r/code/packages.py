"""CP11. Frozen selection from sealed3.3R. No old producer imports, GIS routing or new values."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3';V=K/'data/temp/arterial_traffic_exposure_3_4'
STATUS='PROPOSED_PENDING_STUDENT_ACCEPTANCE'
def main():
 assert not (D/'evidence/CP11.json').exists();protected_check()
 rank=input_csv(P/'candidate_display_priority_registry.csv');newrank=input_csv(Q/'revised_case_display_priority_registry.csv')
 pairs=input_csv(P/'all_candidate_village_pairs_6441.csv').set_index('pair_id');master=input_csv(P/'village_case_input_114.csv').set_index('village_id')
 obs=input_csv(P/'reviewed_case_traffic_observations.csv');om={(r['village_id'],r['observation_id']):r for r in obs.to_dict('records')}
 sc=input_csv(Q/'scope_pair_date_compatibility_registry.csv');bs=input_csv(Q/'type_B_all_scope_comparison.csv')
 oldroles=input_csv(V/'case_role_registry.csv');oldapp=input_csv(V/'case_role_scope_application.csv');oldscope=input_csv(V/'applied_pair_scope_registry.csv')
 profiles=input_csv(Q/'native_scope_date_profiles.csv');prof={(r['village_id'],r['observation_id']):r for r in profiles.to_dict('records')}
 first=lambda ty:rank.loc[rank.case_type.eq(ty)].sort_values('rank').iloc[0].unit_id
 ap=first('A');cfirst=first('C');dref=first('D');candidates=newrank.loc[newrank.case_type.eq('B')&newrank.case_scenario.eq('MAIN')]
 priority=['E0','W14','W28','D14','D28'];date=next(x for x in priority if candidates.date_scenario.eq(x).any())
 bcan=candidates.loc[candidates.date_scenario.eq(date)].sort_values('rank');b1=bcan.iloc[0].unit_id;b2=bcan.iloc[1].unit_id if len(bcan)>1 else None
 ctab=input_csv(Q/'type_C1_MAIN_49_comparison.csv');xing=ctab.loc[ctab.roads.map(lambda s:'興隆路' in j(s))].sort_values('original_rank').iloc[0].pair_id
 roles=[]
 def add(plan,ty,unit,level,dt,reason):
  assert set(unit.split('|'))<=set(master.index);roles.append({'plan':plan,'role_id':plan+'_'+ty+'_'+str(sum(r['plan']==plan for r in roles)+1),'case_type':ty,'unit_id':unit,'case_scenario':level,'date_scenario':dt,'reason':reason,'status':STATUS,'exploratory':level=='RELAXED' or ty=='C2' or dt in ['W56','D56']})
 add('A','A',ap,'MAIN','E0','Preserve original first STRICT A model-gap question; shared traffic proxy is not the proposed cause')
 add('A','B',b1,'MAIN',date,'Earliest narrow-date MAIN B; fixed new source/environment displayrank1, not accident direction')
 add('A','C1',cfirst,'MAIN','E0','Original first STRICT C1 complementary road-environment question')
 add('A','D',dref,'MAIN','E0','Original first reference after source completeness; retain actual MAIN ranges')
 for ty,unit in [('A',ap),('C1',cfirst),('D',dref)]:add('B',ty,unit,'STRICT','E0','Conservative original E0/STRICT200m; fewer than6 villages allowed')
 add('C','B',b1,'MAIN',date,'Traffic-contrast plan includes first newMAIN B')
 if b2:add('C','B',b2,'MAIN',date,'Second distinct newMAIN B; weaker one-context coverage explicitly retained')
 add('C','A',ap,'MAIN','E0','Keep important original model-gap contrast')
 add('C','D',dref,'MAIN','E0','Reference; no C1 role forced into target scale')
 add('D','C1',xing,'STRICT','E0','Existing Xinglong two-year geographic context, not new expansion; original C rank12')
 add('D','B',b1,'MAIN',date,'Maintain narrow-date distinct-source question while diversifying geography')
 add('D','A',ap,'MAIN','E0','Keep original important model-gap contrast')
 add('D','D',dref,'MAIN','E0','Reference with explicit role/source overlap cost')
 # A+ baseline was discussed, never accepted; its B is only original RELAXED E0.
 for ty,unit,l in [('A',ap,'MAIN'),('C1',cfirst,'MAIN'),('B','6300300007|6300300010','RELAXED'),('D',dref,'MAIN')]:add('ORIGINAL_A_PLUS','B' if ty=='B' else ty,unit,l,'E0','Discussed baseline only; no automatic acceptance or MAIN upgrade')
 out('revised_case_role_registry.csv',[r for r in roles if not r['plan'].startswith('ORIGINAL')])
 members=[];apps=[];pairapps=[];allapps=[];allroles=[]
 for role in roles:
  use={};h=THRESH[role['case_scenario']];ids=role['unit_id'].split('|');ty=role['case_type']
  if ty=='D':
   z=obs.loc[obs.village_id.eq(ids[0])&obs.interpretable&obs.effective_length_m.ge(h['length'])]
   for o in z.to_dict('records'):use[o['village_id'],o['observation_id']]=o
  else:
   z=sc.loc[sc.pair_id.eq(role['unit_id'])&sc.semantic_qualified&sc.positive_effective_geometry&sc.minimum_effective_m.ge(h['length'])]
   if ty=='B':
    goodids=set(bs.loc[bs.case_scenario.eq(role['case_scenario'])&bs.date_scenario.eq(role['date_scenario']),'scope_id']);z=z.loc[z.scope_id.isin(goodids)]
   elif ty=='C1':z=z.loc[z.E0&z.C1_exact_shared]
   else:z=z.loc[z.E0]
   for sr in z.to_dict('records'):
    if not role['plan'].startswith('ORIGINAL'):pairapps.append({**sr,**role})
    for pre in ['a','b']:
     o=om[sr['village_'+pre],sr[pre+'_observation_id']];use[o['village_id'],o['observation_id']]=o
  assert use,role
  for o in use.values():
   a={**o,**role,'application_use':'SINGLE_PAIR_ENDPOINT_MEAN','profile_key':o['village_id']+'|'+o['observation_id']};allapps.append(a)
   if not role['plan'].startswith('ORIGINAL'):apps.append(a)
  for vid in ids:
   members.append({**role,'village_id':vid,'district_name':master.loc[vid,'district_name'],'village_name':master.loc[vid,'village_name'],'original_104_flag':bool(master.loc[vid,'original_104_flag']),'new_10_flag':bool(master.loc[vid,'new_10_flag'])})
  allroles.append(role)
 # Original plan comparison uses actual saved application, including PlanB STRICT200m clarification.
 for plan in ['A','B','C']:
  for role in oldroles.loc[oldroles.plan.eq(plan)].to_dict('records'):
   newplan='ORIGINAL_'+plan;rr={'plan':newplan,'role_id':newplan+'_'+role['role_id'],'case_type':'C1' if role['case_type']=='C' else role['case_type'],'unit_id':role['unit_id'],'case_scenario':role['scenario'],'date_scenario':'E0','reason':role['reason'],'status':STATUS,'exploratory':bool(role['exploratory_not_MAIN'])};allroles.append(rr)
   for o in oldapp.loc[oldapp.application_role_id.eq(role['role_id'])].to_dict('records'):
    a={**o,**rr,'case_scenario':o['application_scenario'],'application_use':'EXACT_ORIGINAL_ROLE_APPLICATION'};allapps.append(a)
   for vid in role['unit_id'].split('|'):members.append({**rr,'village_id':vid,'district_name':master.loc[vid,'district_name'],'village_name':master.loc[vid,'village_name'],'original_104_flag':bool(master.loc[vid,'original_104_flag']),'new_10_flag':bool(master.loc[vid,'new_10_flag'])})
 app=out('revised_case_role_scope_application.csv',apps);out('applied_pair_scope_registry.csv',pairapps)
 out('comparison_baseline_scope_application.csv',[r for r in allapps if r['plan'].startswith('ORIGINAL')]);out('all_plan_role_registry.csv',allroles)
 mem=pd.DataFrame(members);out('all_plan_membership_registry.csv',mem)
 for plan in 'ABCD':out('revised_plan_'+plan+'.csv',mem.loc[mem.plan.eq(plan)])
 used=app.drop_duplicates(['village_id','observation_id']);out('revised_case_traffic_scope_registry.csv',used.drop(columns=['plan','role_id','case_type','unit_id','reason']))
 out('revised_case_source_lineage.csv',used[['village_id','observation_id','logical_pair_id','road_family','calendar_year','metric','direction','window','upstream_site','downstream_site','upstream_approach','downstream_approach','source_pair','endpoint_identity','upstream_source_SHA','downstream_source_SHA','original_directed_edge_ids','endpoint_date_regime','unadjusted_count_proxy','unadjusted_count_status','native_unresolved_source_caveat']])
 keys={(r['village_id'],e) for r in apps for e in j(r['original_directed_edge_ids'])};geom=input_csv(C/'evidence/cumulative_edge_village_geometry.csv');gg=geom.loc[[ (v,e) in keys for v,e in zip(geom.village_id,geom.directed_edge_id)]];out('revised_case_segment_geometry_registry.csv',gg)
 dates=[]
 for r in apps:
  z=prof[r['village_id'],r['observation_id']];dates.append({k:r[k] for k in ['plan','role_id','case_type','case_scenario','date_scenario','village_id','observation_id','road_family','calendar_year','direction','metric','window']}|{k:z[k] for k in ['upstream_original_dates','downstream_original_dates','upstream_profile','downstream_profile','own_up_down_span_days','unresolved_date_conflict'] if k in z})
 out('revised_case_date_qualification_registry.csv',dates)
 # Full source comparison; exact IDs retained separately from counts. Dedup by original source identity, not numeric equality.
 comparison=[];identities=[];dep=[]
 for plan in ['ORIGINAL_A','ORIGINAL_B','ORIGINAL_C','ORIGINAL_A_PLUS','A','B','C','D']:
  pp=[r for r in allapps if r['plan']==plan];ids=set(r['village_id'] for r in pp);unique={(r['village_id'],r['observation_id']):r for r in pp};values=list(unique.values())
  sets={'villages':ids,'logical_pairs':set(r['logical_pair_id'] for r in values),'roads':set(r['road_family'] for r in values),'original_directed_edges':{e for r in values for e in j(r['original_directed_edge_ids'])},'native_source_IDs':{e for r in values for e in j(r['source_pair'])},'endpoint_approaches':{e for r in values for e in j(r['endpoint_identity'])},'workbooks':{r[f] for r in values for f in ['upstream_source_SHA','downstream_source_SHA']},'dates':{e for r in values for f in ['upstream_date','downstream_date'] for e in j(r[f])},'years':set(str(r['calendar_year']) for r in values),'vehicles':set(r['metric'] for r in values),'directions':set(r['direction'] for r in values),'windows':set(r['window'] for r in values)}
  rs=[r for r in allroles if r['plan']==plan];benefit={'A':'A+B+C1+D; newW14B replaces second C1 road','B':'E0 STRICT;5villages accepted as conservative alternative','C':'Two MAIN W14 B; no C1 role, second B has only1context','D':'Existing Xinglong crossyear context;4districts, no new sources'}
  comparison.append({'plan':plan,'distinct_villages':len(ids),'roles':len(rs),'types':sorted({r['case_type'] for r in rs}),'districts':sorted(set(master.loc[list(ids),'district_name'])),'roads':sorted(sets['roads']),
   'unique_village_observation_rows':len(unique),'unique_native_observation_contexts':len({r['observation_id'] for r in values}),**{k+'_count':len(v) for k,v in sets.items() if k not in ['villages','roads']},'dates':sorted(sets['dates']),'years':sorted(sets['years']),
   'minimum_actual_scope_m':min(r['effective_length_m'] for r in values),'maximum_actual_scope_m':max(r['effective_length_m'] for r in values),'exploratory_roles':sum(r['exploratory'] for r in rs),'benefit':benefit.get(plan,'Original/discussed baseline retained; not acceptance'),'limitation':'Differentdates, shared sources, limited native action, event schema/precision unresolved; source counts are engineering cost, not effective N or invented hours','status':STATUS})
  identities.extend({'plan':plan,'identity_type':k,'identities':sorted(v),'count':len(v),'statistical_effective_N':None} for k,v in sets.items())
  if not plan.startswith('ORIGINAL'):
   by={vid:[r for r in values if r['village_id']==vid] for vid in ids}
   def evid(rr):return {'pair':{r['logical_pair_id'] for r in rr},'source':{s for r in rr for s in j(r['source_pair'])},'edge':{s for r in rr for s in j(r['original_directed_edge_ids'])},'endpoint':{s for r in rr for s in j(r['endpoint_identity'])},'workbook':{r[f] for r in rr for f in ['upstream_source_SHA','downstream_source_SHA']},'road':{r['road_family'] for r in rr}}
   for a,b in itertools.combinations(sorted(ids),2):
    ea,eb=evid(by[a]),evid(by[b]);dep.append({'plan':plan,'village_a':a,'village_b':b,**{'shared_'+k:sorted(ea[k]&eb[k]) for k in ea},'statistical_independence':False})
 out('original_and_revised_plan_comparison.csv',comparison);out('plan_source_identity_registry.csv',identities);out('revised_case_source_dependency_registry.csv',dep)
 final=[]
 for vid in sorted(set(app.village_id)):
  rr=mem.loc[mem.village_id.eq(vid)&mem.plan.isin(list('ABCD'))];final.append({**master.loc[vid].to_dict(),'village_id':vid,'plans':sorted(set(rr.plan)),'roles':sorted(set(rr.case_type)),'status':STATUS})
 out('revised_proposed_final_case_registry.csv',final)
 originalA=set(mem.loc[mem.plan.eq('ORIGINAL_A'),'village_id']);repl=[]
 for plan in 'ABCD':
  ids=set(mem.loc[mem.plan.eq(plan),'village_id'])
  for vid in sorted(originalA|ids):repl.append({'revised_plan':plan,'village_id':vid,'district_name':master.loc[vid,'district_name'],'village_name':master.loc[vid,'village_name'],'change':'RETAINED' if vid in ids&originalA else 'REMOVED' if vid in originalA else 'ADDED','basis':'Role/question tradeoff, see frozenProtocol and role registry; no B/C outcome direction ranking','lost_question':'Second original Chongqing C1 question' if vid in originalA-ids else '', 'gained_question':'Narrow-date MAIN distinct-source B or existing Xinglong crossyear context' if vid in ids-originalA else ''})
 out('proposed_case_replacement_registry.csv',repl)
 oldaudit=input_csv(Q/'original_case_selection_audit.csv');out('original_plan_A_selection_audit.csv',oldaudit.loc[oldaudit.original_Plan_A_selected])
 checkpoint('CP11',['revised_plan_A.csv','revised_plan_B.csv','revised_plan_C.csv','revised_plan_D.csv','original_and_revised_plan_comparison.csv','revised_case_role_scope_application.csv','revised_case_source_dependency_registry.csv'],'Four revised and four original/discussed plans compared with actual source/length identities','Role alternatives, cards and revised future research contracts')
 print(pd.DataFrame(comparison)[['plan','distinct_villages','roles','types','districts','roads','unique_village_observation_rows']].to_string(index=False))
if __name__=='__main__':main()
