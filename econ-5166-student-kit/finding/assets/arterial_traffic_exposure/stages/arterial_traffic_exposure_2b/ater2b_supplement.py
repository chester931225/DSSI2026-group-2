"""Bounded selected section schema, native/display checks and split restrictions."""
from ater2b_common import *
from ater2b_ooxml import value,resolved,cn,ci,num,clock,interval,displays,norm as no
def main():
 meta=read(OUT/'evidence/source_metadata.json');allraw=rows(OUT/'reviewed_native_cells.csv');checks=[];section=[];cells=[]
 for m in meta:
  w=read(OUT/('evidence/workbooks/'+m['key']+'.json'))
  if m['station_id_raw'].startswith(('A001','A019')):
   s=w['sheets']['調查'];rr=[]
   for r in range(3,200):
    a=clock(value(s,'C'+str(r)));b=clock(value(s,'D'+str(r)))
    if a is None or b is None or b-a!=15:continue
    scope,sref=resolved(s,'A'+str(r));direction,dref=resolved(s,'B'+str(r))
    for col in range(5,12):
     address=cn(col)+str(r);v=value(s,address);n=None if s['cells'].get(address,{}).get('xml_type')=='e' else num(v)
     row=dict(source_file=m['source'],source_sha256=m['source_sha256'],source_sheet='調查',scope=scope,direction=direction,start=a,end=b,vehicle=value(s,cn(col)+'1'),unit=value(s,cn(col)+'2'),source_cell=address,source_value=v,numeric=n,header_cells=[sref,dref,cn(col)+'1',cn(col)+'2'])
     rr.append(row);cells.append(row)
   for scope,direction,start,vehicle in itertools.product(sorted({r['scope'] for r in rr if r['scope']}),sorted({r['direction'] for r in rr if r['direction']}),[420,1020],['小型車','機車']):
    subset=[r for r in rr if r['scope']==scope and r['direction']==direction and r['vehicle']==vehicle and start<=r['start']<start+120]
    if not subset:continue
    good=len(subset)==8 and all(r['numeric'] is not None for r in subset)
    sheet='表(主幹道)' if scope=='主幹道' else '表(匝道)';sd=w['sheets'].get(sheet);displaychecks=[]
    if sd and scope=='主幹道' and direction in ['進城','出城']:
     col={('進城','小型車'):'M',('進城','機車'):'S',('出城','小型車'):'AJ',('出城','機車'):'AP'}[direction,vehicle]
     for t in [start,start+60]:
      rows_=[r for r in range(7,16) if interval(value(sd,'A'+str(r)))==[t,t+60]]
      raw=[r for r in subset if t<=r['start']<t+60];v=value(sd,col+str(rows_[0])) if len(rows_)==1 else None;subtotal=sum(r['numeric'] for r in raw) if len(raw)==4 and all(r['numeric'] is not None for r in raw) else None
      displaychecks.append(dict(display_sheet=sheet,display_cell=col+str(rows_[0]) if rows_ else None,display_value=v,reconstructed=subtotal,difference=subtotal-num(v) if subtotal is not None and num(v) is not None else None))
    section.append(dict(station_year_key=m['station_year_key'],source_file=m['source'],source_sha256=m['source_sha256'],calendar_year=m['station_year_key'].split('@@')[-1],station_code=m['station_id_raw'],dates=m['dates'],scope=scope,direction=direction,vehicle=vehicle,window='07-09' if start==420 else '17-19',source_sheet='調查',source_cells=[r['source_cell'] for r in subset],source_values=[r['source_value'] for r in subset],source_header_cells=[r['header_cells'] for r in subset],value=sum(r['numeric'] for r in subset) if good else None,unit='original_vehicle_class_events_per_2h',native_qualification='CONFIRMED_SOURCE_STRATUM' if good else 'UNRESOLVED',hourly_display_validation=displaychecks,counting_line_definition='Source主幹道/匝道 and進城/出城 towards named city only',geographic_cross_section='UNRESOLVED_NO_COORDINATE_OR_UNIQUE_CHAINAGE',intersection_scope_comparability='UNRESOLVED; section through-section and intersection straight action are different scopes',ordinary_motorcycle_definition='Source機車 separate大型重型機車 and自行車; no two-stage column; no cross-schema harmonization',additional_geolocated_segment_qualification='UNRESOLVED',NA_reason='' if good else 'Incomplete eight quarter cells; never blank->0'))
   # Retain official section PCU readings separately; no raw conversion or coefficients.
   sd=w['sheets']['表(主幹道)']
   for direction,col in [('進城','Y'),('出城','AV')]:
    for start in [420,1020]:
     ids=[r for r in range(7,16) if interval(value(sd,'A'+str(r))) in [[start,start+60],[start+60,start+120]]];vals=[num(value(sd,col+str(r))) for r in ids]
     section.append(dict(station_year_key=m['station_year_key'],source_file=m['source'],source_sha256=m['source_sha256'],calendar_year=m['station_year_key'].split('@@')[-1],station_code=m['station_id_raw'],dates=m['dates'],scope='主幹道',direction=direction,vehicle='OFFICIAL_PCU',window='07-09' if start==420 else '17-19',source_sheet='表(主幹道)',source_cells=[col+str(r) for r in ids],source_values=vals,value=sum(vals) if len(vals)==2 and all(v is not None for v in vals) else None,unit='published_PCU_per_2h',native_qualification='PARTIAL_DISPLAY_READ_NO_RAW_CONVERSION',geographic_cross_section='UNRESOLVED',intersection_scope_comparability='UNRESOLVED',additional_geolocated_segment_qualification='UNRESOLVED'))
   continue
  if '表' not in w['sheets']:continue
  s=w['sheets']['表']
  try:unit,cols,dr=displays(s);bound=min(r for r,ap,win in dr if ap=='合計')
  except Exception:continue
  raw=[r for r in allraw if r['source_file']==m['source']]
  for col in cols:
   vehicle=no(value(s,cn(col)+str(unit-1)));movement=no(resolved(s,cn(col)+str(unit-2))[0])
   if vehicle not in ['小型車','機車'] or movement!='直進':continue
   for r,ap,win in dr:
    if r>=bound or win[0] not in [420,480,1020,1080] or win[1]-win[0]!=60:continue
    rr=[z for z in raw if z['approach']==ap and z['lane']=='一般車道(快車道)' and z['movement']=='直進' and z['vehicle']==vehicle and int(z['start'])>=win[0] and int(z['end'])<=win[1]];vals=[num(z['numeric']) for z in rr];v=num(value(s,cn(col)+str(r)));total=sum(vals) if len(vals)==4 and all(z is not None for z in vals) else None;difference=total-v if total is not None and v is not None else None
    checks.append(dict(source_file=m['source'],source_sha256=m['source_sha256'],approach=ap,vehicle=vehicle,scope='general lane straight only; official display may include divided lanes',start=win[0],end=win[1],source_sheet='調查',source_cells=[z['cell'] for z in rr],source_values=[z['value'] for z in rr],source_header_ranges=[j(z['header_ranges']) for z in rr],display_sheet='表',display_cell=cn(col)+str(r),display_value=v,reconstructed=total,difference=difference,status='EXACT' if difference==0 else 'SCOPE_DIFFERENCE_REQUIRES_REVIEW' if difference is not None else 'NA',scope_consistency='PARTIAL_NOT_INFERRED_FROM_ARITHMETIC',mutually_exclusive_complete_total='UNRESOLVED'))
 for item in section:
  tests=item.get('hourly_display_validation',[]);diffs=[z['difference'] for z in tests if z['difference'] is not None]
  item['source_to_display_consistency']='CONTRADICTED_FOR_TESTED_ARITHMETIC' if any(z!=0 for z in diffs) else 'CONFIRMED_TESTED_HOURS' if len(diffs)==2 else 'UNRESOLVED_OR_NO_FIXED_HOUR_DISPLAY'
  item['research_qualification']='PARTIAL_SOURCE_ONLY_NO_GEOLOCATION' if item['native_qualification']=='CONFIRMED_SOURCE_STRATUM' else 'UNRESOLVED'
  if item['vehicle']=='OFFICIAL_PCU' and item['value'] is None:item['native_qualification']='UNRESOLVED'
 table('road_section_survey_qualification.csv',section);table('road_section_native_cells.csv',cells);table('native_display_arithmetic_validation.csv',checks)
 mm=rows(OUT/'directional_vehicle_proxy_qualification.csv');split=[]
 for r in mm:
  if not r['part'].startswith('EI089'):continue
  split.append(dict(**r,file_specific_native_scope='PARTIAL_SOURCE_LABELLED_STRATUM' if r['native_qualification']=='CONFIRMED_SOURCE_STRATUM' else r['native_qualification'],source_direction_evidence='A/C羅斯福三段, public bus lane separately noted; (1)B active D往北單行; (2)D active B往南單行; different A/C turn restrictions',physical_counting_line='UNRESOLVED',cross_file_overlap='UNRESOLVED',across_part_comparability='UNRESOLVED',merge_allowed=False,merged_value=None,recovery_decision='Keep each SHA/part/approach separately; no privileged part selected, no sum, no unique endpoint'))
 table('roosevelt_split_file_recovery.csv',split)
 relchecks=[]
 for r in rows(OUT/'roosevelt_topology_gap_diagnostics.csv'):
  if r['path_exists']!='True':continue
  es=[e for e in rows(OUT/'roosevelt_recovery_original_edges.csv') if e['diagnostic_id']==r['diagnostic_id']];widseq=list(dict.fromkeys(int(e['way_id']) for e in es));relevant=j(r['touching_restriction_relations'])
  for q in relevant:
   members=q['members'];fromways=[m['ref'] for m in members if m['role']=='from'];toways=[m['ref'] for m in members if m['role']=='to'];via=[m['ref'] for m in members if m['role']=='via'];internal=all(x in widseq for x in fromways+toways) and all(x in widseq or x in j(r['original_nodes']) for x in via)
   endpoint=bool(es) and int(es[0]['way_id']) in toways and any(m['ref']==int(es[0]['from_node']) and m['role']=='via' for m in members)
   relchecks.append(dict(diagnostic_id=r['diagnostic_id'],relation_id=q['relation_id'],original_relation=q,all_from_via_to_on_path=internal,restricted_target_starts_at_source_node=endpoint,qualification='ENDPOINT_APPROACH_CONFLICT' if endpoint else 'INTERNAL_RESTRICTION_REVIEW' if internal else 'TOUCHES_OTHER_BRANCH_ONLY',note='EI051 southbound connector first way23416672 is target of relation18331962 from named羅斯福way229845407 via244380402: prohibited left turn. Starting path at viaNode must not hide missing legal incoming transition. No corrected qualified flow path.'))
 table('roosevelt_turn_restriction_review.csv',relchecks)
 save('supplement_complete.json',dict(completed=now(),section_rows=len(section),section_source_cells=len(cells),native_display_checks=len(checks),statuses=collections.Counter(r['status'] for r in checks),split_rows=len(split),no_source_change=True))
 print(read(OUT/'supplement_complete.json'))
if __name__=='__main__':main()
