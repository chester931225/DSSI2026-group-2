"""Pure original tag and restriction evaluation; preserves unresolved conditional rules."""
from ater2c_common import *
def relation_effect(relation,edges,nodes,metric,start,end):
 tags=relation['tags'];members=relation['members'];mode='motorcycle' if metric.endswith('MOTORCYCLE') else 'motorcar';excepts=set(re.split('[;, ]+',tags.get('except','')))
 if mode in excepts or ('motor_vehicle' in excepts):return None
 restriction=tags.get('restriction:'+mode,tags.get('restriction:motor_vehicle',tags.get('restriction','')));conditional=tags.get('restriction:conditional') or tags.get('restriction:'+mode+':conditional')
 seq=[]
 for e in edges:
  wid=int(e['way_id'])
  if not seq or seq[-1]!=wid:seq.append(wid)
 f=[int(m['ref']) for m in members if m['role']=='from' and m['type']=='w'];to=[int(m['ref']) for m in members if m['role']=='to' and m['type']=='w'];vn=[int(m['ref']) for m in members if m['role']=='via' and m['type']=='n'];vw=[int(m['ref']) for m in members if m['role']=='via' and m['type']=='w']
 # A same-name relation touching a side branch is not a path violation.
 relevant=False;violates=False
 if vn:
  for i in range(len(edges)-1):
   if int(edges[i]['to_node']) in vn and int(edges[i]['way_id']) in f:
    relevant=True;nextway=int(edges[i+1]['way_id']);violates=(restriction.startswith('no_') and nextway in to) or (restriction.startswith('only_') and nextway not in to)
    if violates:break
 elif vw:
  target=f+vw+to
  relevant=any(seq[i:i+len(f+vw)]==f+vw for i in range(len(seq)))
  matched=any(seq[i:i+len(target)]==target for i in range(len(seq)))
  violates=restriction.startswith('no_') and matched
  if restriction.startswith('only_') and relevant:
   for i in range(len(seq)-len(f+vw)):
    if seq[i:i+len(f+vw)]==f+vw and seq[i+len(f+vw)] not in to:violates=True
 if not relevant:return None
 timed=any(k in tags for k in ['hour_on','hour_off','day_on','day_off','restriction:conditional']) or bool(conditional)
 # Conditional timing not silently interpreted as universal/no restriction.
 status='UNRESOLVED_CONDITIONAL' if timed and (violates or conditional) else 'EXPLICIT_PATH_RESTRICTION' if violates else 'OTHER_BRANCH_OR_ALLOWED_TRANSITION'
 return dict(relation_id=relation['relation_id'],metric=metric,status=status,original_tags=tags,original_members=members,window=[start,end])
def edge_mode_status(edges,nodes,node_tags,way_tags,metric):
 mode='motorcycle' if metric.endswith('MOTORCYCLE') else 'motorcar';alerts=[]
 for e in edges:
  t=way_tags[int(e['way_id'])]
  for k in ['access','vehicle','motor_vehicle',mode]:
   if t.get(k) in ['no','private']:alerts.append(dict(type='WAY_MODE_PROHIBITED',way_id=int(e['way_id']),key=k,value=t[k]))
  if any(k.endswith(':conditional') and k.split(':')[0] in ['access','vehicle','motor_vehicle',mode] for k in t):alerts.append(dict(type='WAY_CONDITIONAL_ACCESS_UNRESOLVED',way_id=int(e['way_id']),tags=t))
 for n in nodes:
  t=node_tags.get(int(n),{})
  for k in ['access','vehicle','motor_vehicle',mode]:
   if t.get(k) in ['no','private']:alerts.append(dict(type='NODE_MODE_PROHIBITED',node_id=int(n),key=k,value=t[k]))
  if t.get('barrier') in ['bollard','block','cycle_barrier','stile'] and not any(t.get(k) in ['yes','permissive','designated'] for k in ['access','vehicle','motor_vehicle',mode]):alerts.append(dict(type='NODE_BARRIER_UNRESOLVED',node_id=int(n),tags=t))
 return alerts
