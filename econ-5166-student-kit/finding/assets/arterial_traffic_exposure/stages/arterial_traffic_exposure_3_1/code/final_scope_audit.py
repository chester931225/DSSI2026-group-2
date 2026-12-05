"""Independent mode/turn and matched-peer audit; close the new draft proposal."""
from control import *
import collections,csv,re

def arr(x):return json.loads(x) if x else []
def truth(x):return x is True or x=='True'
def main():
 assert not (OUT/'evidence/independent_mode_peer_verification.json').exists()
 ways={str(w['way_id']):w for w in load(OUT/'evidence/accepted_original_way_evidence.json')['ways']};nodes=load(OUT/'evidence/supplement_original_node_tags.json')['tags']
 relations=load(C/'evidence/pbf/local_restriction_relations.json');seg={s['segment_id']:s for s in rows(OUT/'evidence/segment_identity_annotations.csv')};edges=collections.defaultdict(list)
 for e in rows(OUT/'evidence/accepted_segment_original_edges.csv'):edges[e['accepted_segment_id']].append(e)
 modechecks=0;turnchecks=0
 for s in seg.values():
  if s['origin']!='ATER2':continue
  es=edges[s['segment_id']];nn=[es[0]['from_node']]+[e['to_node'] for e in es]
  assert all(es[i]['to_node']==es[i+1]['from_node'] for i in range(len(es)-1))
  for e in es:
   t=ways[e['way_id']]['tags'];assert all(t.get(k) not in ['no','private'] for k in ['access','vehicle','motor_vehicle','motorcycle'])
   assert not any(t.get(k+':conditional') for k in ['access','vehicle','motor_vehicle','motorcycle'])
   ow=t.get('oneway:motorcycle',t.get('oneway:motor_vehicle',t.get('oneway','no')))
   assert (ow not in ['yes','1','true'] or e['forward']=='True') and (ow not in ['-1','reverse'] or e['forward']!='True')
   assert t.get('layer','0') in ['0','0.0'] and t.get('bridge','no') in ['no','false','0',''] and t.get('tunnel','no') in ['no','false','0','']
   modechecks+=1
  for node in nn:
   t=nodes[node];assert all(t.get(k) not in ['no','private'] for k in ['access','vehicle','motor_vehicle','motorcycle']);assert not any(t.get(k+':conditional') for k in ['access','vehicle','motor_vehicle','motorcycle'])
   assert t.get('barrier') not in ['bollard','block','cycle_barrier','stile'] or t.get('motorcycle') in ['yes','designated','permissive']
  for rel in relations:
   t=rel['tags'];exc=set(re.split('[;, ]+',t.get('except','')))
   if 'motorcycle' in exc or 'motor_vehicle' in exc or 'vehicle' in exc:continue
   restriction=t.get('restriction:motorcycle',t.get('restriction:motor_vehicle',t.get('restriction','')))
   members=rel['members'];fw=[str(m['ref']) for m in members if m['role']=='from' and m['type']=='w'];tw=[str(m['ref']) for m in members if m['role']=='to' and m['type']=='w'];vn=[str(m['ref']) for m in members if m['role']=='via' and m['type']=='n'];vw=[str(m['ref']) for m in members if m['role']=='via' and m['type']=='w']
   if not fw or not tw:continue
   matched=False
   if vn:
    for a,b in zip(es,es[1:]):
     if a['way_id'] in fw and a['to_node'] in vn:
      matched=True;assert not any(k.startswith('restriction') and k.endswith(':conditional') for k in t)
      if restriction.startswith('no_'):assert b['way_id'] not in tw
      if restriction.startswith('only_'):assert b['way_id'] in tw
      turnchecks+=1
   elif vw:
    sequence=[]
    for e in es:
     if not sequence or sequence[-1]!=e['way_id']:sequence.append(e['way_id'])
    for i,w in enumerate(sequence):
     if w in fw and sequence[i+1:i+1+len(vw)]==vw and i+1+len(vw)<len(sequence):
      matched=True;assert not any(k.startswith('restriction') and k.endswith(':conditional') for k in t);target=sequence[i+1+len(vw)]
      if restriction.startswith('no_'):assert target not in tw
      if restriction.startswith('only_'):assert target in tw
      turnchecks+=1
 metadata=load(OUT/'evidence/noninteger_source_metadata_review.json');assert sha(ROOT/metadata['relative_path'])==metadata['sha256']
 # Verify each Q6 peer uses an identical context and no directly shared source in it.
 long=rows(OUT/'village_segment_traffic_activity_long.csv');peerrows=rows(OUT/'evidence/compatible_peer_comparison_scopes.csv');scoped=collections.defaultdict(list)
 for r in long:
  if float(r['effective_length_m'])<=0:continue
  k=(r['version'],r['calendar_year'],r['metric'],r['window'],r['road_family'],r['direction'],r['endpoint_date_regime']);scoped[(r['village_id'],k)].append(r)
 for p in peerrows:
  context=tuple(arr(p['comparison_scope']));a=scoped[p['village_a'],context];b=scoped[p['village_b'],context];assert a and b
  def evidence(rr):
   return [{r['logical_pair_id'] for r in rr},{x for r in rr for x in [r['upstream_source_id'],r['downstream_source_id']]},{x for r in rr for x in arr(r['endpoint_identity'])},{x for r in rr for x in arr(r['original_directed_edge_ids'])}]
  assert all(not x&y for x,y in zip(evidence(a),evidence(b)))
 # Source fractional warnings have separate count-useNA; exclusion diagnostic preserves identities.
 sensitivity=rows(OUT/'village_unadjusted_count_eligibility_sensitivity.csv');master=rows(OUT/'village_traffic_eligibility_456.csv');assert {r['village_id'] for r in sensitivity}=={r['village_id'] for r in master}
 assert len(rows(OUT/'noninteger_native_source_review.csv'))==2
 save('evidence/independent_mode_peer_verification.json',{'created':NOW,'status':'PASS','motorcycle_original_edge_checks':modechecks,'applicable_original_turn_checks':turnchecks,'matched_Q6_peer_scope_checks':len(peerrows),'source_noninteger_metadata_expected_sha':'MATCH','not_full_field_cutline_or_legality_certification':True,'no_new_geometry_or_native_values':True})
 # Extend this still-unsealed incremental proposal with this necessary verifier only.
 for filename in ['proposed_git_archive_allowlist.csv','incremental_publication_review.csv']:
  rr=rows(OUT/filename);p=Path(__file__);rel=p.relative_to(OUT).as_posix()
  if not any(r['source_relative_path']==rel for r in rr):
   rr.append({'source_relative_path':rel,'restore_relative_path':'data/temp/arterial_traffic_exposure_3_1/'+rel,'proposed_archive_relative_path':'finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1/'+rel,'classification':'A','publication_status':'PROPOSED_MANUAL_REVIEW','bytes':p.stat().st_size,'sha256':sha(p),'reason':'Final independent mode/turn/peer scope verification source, proposal only','risks':'[]','official_copy_created':False,'git_staged':False,'raw_data_or_OSM_rights':'Original OSM attribution and inherited research-source notices retained'})
  with (OUT/filename).open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
 print({'independent_mode_peer_audit':'PASS','mode_edge_checks':modechecks,'turn_checks':turnchecks,'matched_peer_scopes':len(peerrows)})

if __name__=='__main__':main()
