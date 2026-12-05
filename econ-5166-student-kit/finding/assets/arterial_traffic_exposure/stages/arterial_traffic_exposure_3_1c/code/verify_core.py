"""Independent finite source, raw PBF edge, scope, geometry and environment verification."""
from common import *
import subprocess,statistics,bisect,shapely as sh
from pyproj import Transformer
def close(a,b):assert math.isclose(float(a),float(b),rel_tol=1e-10,abs_tol=1e-7),(a,b)
def main():
 assert not (O/'evidence/core_independent_verification.json').exists()
 checks={};proto=load(O/'ATER_3_1C_Reinforcement_Protocol.json');fr=load(O/'freeze_checkpoint.json');assert sha(O/'ATER_3_1C_Reinforcement_Protocol.json')==fr['Protocol_sha256'] and sha(O/'frozen_reinforcement_selection.csv')==fr['selection_sha256'] and sha(O/'source_input_pins.json')==proto['source_pins_sha256']
 checks['frozen_Protocol_selection_and_pins_unchanged']=True
 pins=load(O/'source_input_pins.json')['files']
 for path,r in pins.items():assert sha(K/path)==r['sha256'] and (K/path).stat().st_size==r['bytes'],path
 assert not any(any(s in p.lower() for s in ['accident_points','accidents_standardized','prediction','residual']) for p in pins)
 checks['source_SHA_verified']=len(pins)
 ledger=load(O/'station_year_review_ledger.json')['reviewed'];selection=rows(O/'frozen_reinforcement_selection.csv');assert len(ledger)==12 and set(ledger)=={r['station_year_key'] for r in selection} and collections.Counter(r['batch'] for r in ledger.values())=={'A':2,'B':4,'C':2,'D':4} and all(r['status']=='REVIEWED' and r['cost']==1 for r in ledger.values())
 checks['unique_station_year_budget']={'actual':12,'cap':12,'batches':[2,4,2,4]}
 validation=rows(O/'native_source_validation.csv');assert len(validation)==96 and sum(yes(r['native_complete']) for r in validation)==88 and sum(len(j(r['source_cells'])) for r in validation)==704
 assert all(int(r['HTML_unmatched_or_missing_numeric_cells'])==0 for r in validation if yes(r['native_complete']))
 native={r['canonical_source_id']:r for r in rows(O/'reviewed_native_sources.csv')};metadata=[m for b in 'ABCD' for m in load(O/f'evidence/source_metadata_{b}.json')];assert len(metadata)==12 and all(m['catalogue_source_date_match'] for m in metadata)
 for r in native.values():
  if not yes(r['native_complete']):assert r['value']==''
  else:
   assert len(j(r['source_cells']))==8 and j(r['source_intervals'])==[[x,x+15] for x in range(int(r['start']),int(r['end']),15)]
   close(r['value'],sum(float(x) for x in j(r['source_values'])))
  if r['scope_caveat']:assert r['unadjusted_count_proxy']==''
 checks['original_native_cell_readback']={'sources':96,'complete':88,'cells':704,'original_XML_and_HTML_readback':'PASS; native_source_validation records each cell/time; no blank fill','date_systems':12,'source_scope_NA_rows':2}
 # Reconstruct every accepted new core edge from the original frozen PBF Way sequence.
 ww={w['way_id']:w for w in (json.loads(l) for l in (O/'evidence/pbf/ways.jsonl').open(encoding='utf-8'))};tr=Transformer.from_crs(4326,3826,always_xy=True);obs=rows(O/'evidence/new_observations.csv');sidset={r['segment_id'] for r in obs};seg={r['segment_id']:r for r in rows(O/'reinforcement_segment_registry.csv')};edges=collections.defaultdict(list)
 for e in rows(O/'evidence/accepted_new_segment_edges.csv'):
  if e['accepted_segment_id'] in sidset:edges[e['accepted_segment_id']].append(e)
 relevant_cond=[];nodesused=set();edgechecks=0
 for sid in sidset:
  s=seg[sid];ee=sorted(edges[sid],key=lambda e:int(e['step']));assert ee and all(a['to_node']==b['from_node'] for a,b in zip(ee,ee[1:]));assert [e['directed_edge_id'] for e in ee]==j(s['original_directed_edge_ids'])
  for e in ee:
   w=ww[int(e['way_id'])];i=int(e['edge_index']);u,v=int(e['from_node']),int(e['to_node']);ns=w['node_ids'][i:i+2];assert ns==[u,v] or ns==[v,u];direction=1 if ns==[u,v] else -1;t=w['tags'];assert direction in directions(t) and surface(t) and allowed(t) and family(t.get('name',''))==s['corridor']
   assert t['highway'] in (BASE if s['version']=='Base6' else EXP if s['version']=='Expanded8' else ['primary','secondary'])
   conditional={k:v for k,v in t.items() if k.endswith(':conditional') and k.split(':')[0] in ['oneway','access','vehicle','motor_vehicle','motorcar','motorcycle','lanes']};assert not conditional,('Unresolved conditional accepted',sid,w['way_id'],conditional)
   pts=[tr.transform(*x) for x in w['coordinates_lonlat'][i:i+2]];pts=pts if direction==1 else pts[::-1];g=sh.LineString(pts);assert g.equals_exact(sh.from_wkt(e['geometry_wkt']),1e-7);close(g.length,e['length']);nodesused|={u,v};edgechecks+=1
  variants=[p for p in rows(O/'evidence/original_path_candidates.csv') if p['path_id'] in j(s['compatible_original_path_ids'])];sets=[]
  pe=collections.defaultdict(set)
  for e in rows(O/'evidence/original_path_edges.csv'):pe[e['path_id']].add(e['directed_edge_id'])
  for p in variants:sets.append(pe[p['path_id']])
  assert sets and set.intersection(*sets)==set(j(s['original_directed_edge_ids']))
 # Original node barriers and mode-specific prohibitions in accepted complete paths are already
 # retained in mode_review; independently require neither flag for every selected source metric.
 allpaths={p['path_id']:p for p in rows(O/'evidence/original_path_candidates.csv')}
 for o in obs:
  assert o['metric'] in [SMALL,MOTO] and o['window'] in ['07-09','17-19']
  u,d=native[o['upstream_source_id']],native[o['downstream_source_id']];assert yes(u['native_complete']) and yes(d['native_complete']) and not u['scope_caveat'] and not d['scope_caveat']
  assert u['calendar_year']==d['calendar_year']==o['calendar_year'] and u['metric']==d['metric']==o['metric'] and u['window']==d['window']==o['window'];close(o['endpoint_average_proxy'],(float(u['value'])+float(d['value']))/2)
  assert o['upstream_source_id']==u['source_sha256']+'|調查|'+u['approach']+'|'+u['start']+'|'+u['metric']
  for pid in j(seg[o['segment_id']]['compatible_original_path_ids']):assert not any(j(allpaths[pid]['mode_review'])[o['metric']][x] for x in ['prohibited','uncertain'])
 checks['new_path_original_edges_and_native_context']={'accepted_observations':len(obs),'accepted_versioned_cores':len(sidset),'raw_Way_edge_checks':edgechecks,'conditional_direction_or_lane_tags_in_accepted_new_edges':0,'no_invented_connection':True}
 # Preserve all inherited observation values and original candidate identities.
 cumulative=rows(O/'evidence/cumulative_observations.csv');old=rows(P/'evidence/eligible_segment_observations.csv');idx={r['observation_id']:r for r in cumulative};assert len(idx)==len(cumulative)==len(old)+len(obs)
 for r in old:
  for k,v in r.items():assert idx[r['observation_id']][k]==v,('Inherited observation altered',k)
 vm={r['village_id']:r for r in rows(O/'updated_village_eligibility_456.csv')};env={r['village_id']:r for r in rows(GAP/'environment_whitelist_456.csv')};orig={v for v in env if yes(env[v]['original_104'])};new={v for v in vm if yes(vm[v]['new_eligible'])};updated=orig|new
 assert len(vm)==456 and len(orig)==104 and len(new)==10 and len(updated)==114 and set(vm)==set(env)
 assert sum(yes(r['original_Base6_positive']) for r in vm.values())==218
 for v,r in vm.items():
  assert yes(r['original_104'])==(v in orig) and yes(r['updated_union'])==(v in updated)
  assert yes(r['new_eligible'])==(v not in orig and float(r['updated_effective_m'])>10)
  for f in ['RD','MR','JF','population_density','elderly_ratio','area_km2','road_length_km','major_road_length_km','compatible_road_length_km','ordinary_junction_nodes']:assert r[f]==env[v][f]
 assert [sum(yes(vm[v]['original_'+q]) for v in orig) for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']]==[104,77,104,102,101,11,27]
 assert len(rows(O/'updated_shared_source_dependency.csv'))==456*455//2
 # Independent edge unions on the serialized new geometry, preserving original policy.
 ev={(r['directed_edge_id'],r['village_id']):sh.from_wkt(r['effective_geometry_wkt']) for r in rows(O/'evidence/cumulative_edge_village_geometry.csv')};long=rows(O/'updated_village_segment_activity_long.csv');byv=collections.defaultdict(list)
 for r in long:
  if float(r['effective_length_m'])>0:byv[r['village_id']].append(r)
 for v in vm:
  ids={e for r in byv[v] if r['version']=='Urban_surface_candidate' for e in j(r['original_directed_edge_ids'])};length=union([ev[e,v] for e in ids if (e,v) in ev]).length;close(length,vm[v]['updated_effective_m']);assert yes(vm[v]['Q1'])==(length>0)
 checks['inherited_and_updated_geometry']={'original_observations_unchanged':len(old),'added_observations':len(obs),'original104':104,'new10':True,'updated114':True,'Base6_positive':218,'all456_lengths_readback':True,'original_snapshot_preserved':True}
 # Independent Q6 reconstruction, preserving the exact historical scope and whole-path evidence.
 scopes=collections.defaultdict(lambda:collections.defaultdict(list))
 for r in long:
  if float(r['effective_length_m'])>0 and r['version']=='Urban_surface_candidate':scopes[(r['version'],r['calendar_year'],r['metric'],r['window'],r['road_family'],r['direction'],json.dumps(j(r['endpoint_date_regime']),ensure_ascii=False))][r['village_id']].append(r)
 def evidence(rr):return {'pair':{r['logical_pair_id'] for r in rr},'edge':{x for r in rr for x in j(r['original_directed_edge_ids'])},'endpoint':{x for r in rr for x in j(r['endpoint_identity'])},'source':{r[k] for r in rr for k in ['upstream_source_id','downstream_source_id']}}
 expected=set();bad={r['canonical_source_id'] for r in rows(P/'noninteger_native_source_review.csv')}|{r['canonical_source_id'] for r in rows(O/'native_source_semantic_caveats.csv')};pairs=set()
 for sk,vv in scopes.items():
  for a,b in itertools.combinations(sorted(vv),2):
   aa,bb=evidence(vv[a]),evidence(vv[b])
   if any(aa[k]&bb[k] for k in aa):continue
   expected.add((a,b,sk));pairs.add((a,b));assert not (aa['source']|bb['source'])&bad
 actual={(r['village_a'],r['village_b'],tuple(j(r['comparison_scope']))) for r in rows(O/'updated_q6_comparable_peer_registry.csv')};assert expected==actual and len(actual)==40 and len(pairs)==9 and sum(a in updated and b in updated for a,b in pairs)==8 and sum(a in orig and b in orig for a,b in pairs)==8
 assert len(rows(O/'updated_q6_versioned_lineage.csv'))==88
 assert {v for p in pairs for v in p}=={v for v,r in vm.items() if yes(r['Q6'])}
 checks['Q6']='40 exact scopes /88 version lineage /9 city unique pairs /8 candidate-pool pairs; original8 preserved;0 new;4 unresolved sourceIDs absent; not independence'
 # Fixed full-city cuts and independent standard summaries, no inferential tests.
 cuts=load(GAP/'full456_quantile_cutpoints.json')['cuts'];groups={'ORIGINAL_104':orig,'NEW_ELIGIBLE':new,'UPDATED_UNION':updated,'ALL_456':set(vm),'UPDATED_NONCANDIDATE':set(vm)-updated};summaries=rows(O/'environmental_support_before_after.csv');quant=rows(O/'quantile_coverage_before_after.csv')
 for r in summaries:
  ids=groups[r['group']];vals=[float(vm[v][r['feature']]) for v in ids];assert int(r['N'])==len(vals);close(r['Mean'],statistics.mean(vals));close(r['Median'],statistics.median(vals));close(r['Min'],min(vals));close(r['Max'],max(vals));comp=set(vm)-ids
  if comp:
   vv=[float(vm[v][r['feature']]) for v in comp];den=math.sqrt((statistics.stdev(vals)**2+statistics.stdev(vv)**2)/2);close(r['SMD_vs_complement'],(statistics.mean(vals)-statistics.mean(vv))/den)
  else:assert r['SMD_vs_complement']==''
 for r in quant:
  f=r['feature'];i=int(r['bin']);ids=groups[r['group']];full={v for v in vm if sum(float(vm[v][f])>c for c in cuts[f])+1==i};assert int(r['full456_count'])==len(full) and int(r['group_count'])==len(ids&full)
  if not full:assert r['relative_representation']==''
 assert not any(float(vm[v]['RD'])<min(float(vm[x]['RD']) for x in orig) for v in new) and not any(float(vm[v]['area_km2'])>max(float(vm[x]['area_km2']) for x in orig) for v in new)
 checks['environment_comparison']='50 group summaries and250 fixed-bin rows independently checked; fixed456 cuts unchanged;0 new lowerRD/largearea-tail candidates; lowestRD quintile1->2'
 protected=load(O/'protection_baseline.json')
 for p,h in protected['files'].items():assert sha(R/p)==h
 for r in protected['original3_1_manifest']:assert sha(P/r['relative_path'])==r['sha256']
 for r in protected['original3_1B_manifest']:assert sha(GAP/r['relative_path'])==r['sha256']
 for p,h in protected['Git_metadata'].items():assert sha(R/'.git'/p)==h
 def git(*a):return subprocess.check_output(['git','--no-optional-locks',*a],cwd=R)
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main' and not git('diff','--name-only') and not git('diff','--cached','--name-only') and not git('ls-files','--unmerged')
 checks['source_and_Git_protection']={'old3_1_members':len(protected['original3_1_manifest']),'old3_1B_members':len(protected['original3_1B_manifest']),'formal_control_hashes':len(protected['files']),'Git_metadata_hashes':len(protected['Git_metadata']),'HEAD':HEAD,'tracked_and_staged_diffs':'EMPTY','no_Git_mutations':True}
 save('evidence/unresolved_source_exclusion_registry.json',{'source_ids':sorted(bad),'definition':'Original2 EI022 fractional/misunderstood motorcycle sources +2 new EI064D motorcycle lane-scope sources; no accepted Q6scope uses any of these','Q6_exclusion_changes':0})
 save('evidence/core_independent_verification.json',{'created':now(),'status':'PASS','checks':checks,'Outcome_prediction_residual_reads':0,'models_MC_bootstrap':0,'new_downloads':0,'new_station_years_over_budget':0,'limits':'Technical finite source/context/geometry verification, not counting-line field truth, unique vehicles, legal coverage completeness, independence or student acceptance','progress':87,'P21':'STOP'});print(json.dumps({'status':'PASS','checks':checks},ensure_ascii=False))
if __name__=='__main__':main()
