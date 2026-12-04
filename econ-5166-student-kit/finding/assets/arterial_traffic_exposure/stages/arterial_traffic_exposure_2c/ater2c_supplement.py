"""Selected-source native hourly checks and original connector/grade diagnostics."""
from ater2c_common import *
from ater2c_ooxml import value,resolved,cn,num,displays,norm as no
def main():
 checks=[];by=collections.defaultdict(list)
 for r in rows(OUT/'reviewed_native_cells.csv'):by[r['source_file']].append(r)
 for m in read(OUT/'evidence/source_metadata.json'):
  w=read(OUT/('evidence/workbooks/'+m['key']+'.json'));s=w['sheets'].get('表')
  if not s:continue
  try:unit,cols,dr=displays(s);bound=min(r for r,ap,win in dr if ap=='合計')
  except Exception:continue
  for col in cols:
   vehicle=no(value(s,cn(col)+str(unit-1)));movement=no(resolved(s,cn(col)+str(unit-2))[0])
   if vehicle not in ['小型車','機車'] or movement!='直進':continue
   for r,ap,win in dr:
    if r>=bound or win[0] not in [420,480,1020,1080] or win[1]-win[0]!=60:continue
    rr=[z for z in by[m['source']] if z['approach']==ap and z['lane']=='一般車道(快車道)' and z['movement']=='直進' and z['vehicle']==vehicle and int(z['start'])>=win[0] and int(z['end'])<=win[1]];vals=[num(z['numeric']) for z in rr];v=num(value(s,cn(col)+str(r)));subtotal=sum(vals) if len(vals)==4 and all(z is not None for z in vals) else None;diff=subtotal-v if subtotal is not None and v is not None else None
    checks.append(dict(source_file=m['source'],source_sha256=m['source_sha256'],source_sheet='調查',source_cells=[z['cell'] for z in rr],source_values=[z['value'] for z in rr],source_header_ranges=[j(z['header_ranges']) for z in rr],approach=ap,vehicle=vehicle,movement='直進',lane='一般車道(快車道)',start=win[0],end=win[1],display_sheet='表',display_cell=cn(col)+str(r),display_value=v,reconstructed=subtotal,difference=diff,status='EXACT' if diff==0 else 'SCOPE_DIFFERENCE_OR_ARITHMETIC_UNRESOLVED' if diff is not None else 'NA',NA_reason='Incomplete four raw quarters or display' if diff is None else '',definition_evidence='Direct native merged headers versus separately published display; never add other lanes to force equality',scope_consistency='PARTIAL',classification_exclusive='UNRESOLVED',fullness='UNRESOLVED',independent_vehicle_qualification='UNRESOLVED'))
 table('native_display_arithmetic_validation.csv',checks)
 # Original incident ways at selected candidate Nodes, including unnamed links.
 selectednodes=set()
 for b in ['A','B','C']:
  for r in read(OUT/f'source_node_sets_batch_{b}.json'):selectednodes.update(r['all_candidate_node_ids'])
 incident=[]
 from pyproj import Transformer
 tr=Transformer.from_crs(4326,3826,always_xy=True)
 for ln in (OUT/'evidence/pbf/local_original_ways.jsonl').open(encoding='utf-8'):
  w=json.loads(ln);touch=selectednodes&set(w['node_ids'])
  if not touch:continue
  t=w['tags'];xy=[tr.transform(*p) for p in w['coordinates_lonlat']];length=sum(__import__('math').dist(a,b) for a,b in zip(xy,xy[1:]));incident.append(dict(way_id=w['way_id'],name=t.get('name'),family=family(t.get('name')),touching_candidate_nodes=sorted(touch),highway=t['highway'],original_tags=t,node_ids=w['node_ids'],length_m=length,unnamed=not bool(t.get('name')),short_unnamed_under100m_diagnostic=not t.get('name') and length<=100,surface_tags=surface(t),scope='Diagnostic only; no relaxed connectors automatically admitted. Name/class/grade transitions retained for manual review, never snapped.'))
 table('original_incident_way_diagnostics.csv',incident)
 save('supplement_complete.json',dict(completed=now(),native_display_checks=len(checks),statuses=collections.Counter(r['status'] for r in checks),incident_ways=len(incident),unnamed_incident=sum(r['unnamed'] for r in incident),short_unnamed_incident=sum(r['short_unnamed_under100m_diagnostic'] for r in incident),no_source_write=True))
 print(read(OUT/'supplement_complete.json'))
if __name__=='__main__':main()
