"""Freeze metadata-selected four corridors / twelve sites /24 station-years."""
from ater2_common import *
def main():
 assert (OUT/'screening_complete.json').exists()
 assert not (OUT/'corridor_selection_protocol.json').exists()
 selection=[('羅斯福路',['EI051','EI089','EI077'],'Primary divided diagonal arterial; prior G1 EI089 and unresolved split-file stress test'),('承德路',['EI018','EI001','EI065'],'Connected central secondary corridor; tests Expanded8 versus Base6 and nonsynchronous dates'),('忠孝東路',['EI031','EI032','EI033'],'Three consecutive common-year primary surface intersections; under-elevated crossing at Jianguo retained'),('重慶北路',['EI061','EI017','EI060'],'Prior semantics-reviewed five-arm EI017; secondary-to-primary corridor and interchange separation stress test')]
 sites=rows(A1/'survey_site_proxy_inventory.csv');survey=rows(ACQ/'survey_station_inventory.csv');nn=rows(A1/'original_node_candidate_inventory.csv')
 screen=rows(OUT/'corridor_candidate_inventory.csv');picked=[];sources=[]
 for rank,(fam,codes,reason) in enumerate(selection,1):
  for order,code in enumerate(codes,1):
   candidates=[s for s in sites if s['category']=='intersections' and s['site_proxy'].split('|')[1]==code]
   assert len(candidates)==1
   s=candidates[0];assert j(s['years'])==['2024','2025']
   records=[r for r in survey if r['station_key'] in j(s['source_records'])]
   assert all(r['calendar_year'] in ['2024','2025'] for r in records)
   for y in ['2024','2025']:
    rr=[r for r in records if r['calendar_year']==y]
    files=[x for r in rr for x in j(r['saved_paths'])]
    picked.append(dict(corridor=fam,corridor_rank=rank,site_order=order,station_code=code,site_proxy=s['site_proxy'],calendar_year=y,station_year_key=code+'|'+y,catalogue_records=[r['station_key'] for r in rr],source_files=files,candidate_original_nodes=sorted({int(n['node_id']) for n in nn if n['site_proxy']==s['site_proxy']}),metadata_dates=[j(r['dates']) for r in rr],reason=reason,selection_uses_traffic_values=False,selection_uses_accident_outcome=False,replace_failures=False))
    for r in rr:
     for path in j(r['saved_paths']):
      p=ACQ/path
      sources.append(dict(path=str(p.relative_to(ROOT)),sha256=sha(p),bytes=p.stat().st_size))
     xlsx=next(ACQ/x for x in j(r['saved_paths']) if x.endswith('.xlsx'))
     # Include immutable HTML attachment bytes, without parsing traffic values yet.
     for p in sorted(xlsx.with_suffix('.files').rglob('*')):
      if p.is_file():sources.append(dict(path=str(p.relative_to(ROOT)),sha256=sha(p),bytes=p.stat().st_size))
 assert len(picked)==24 and len({r['station_year_key'] for r in picked})==24
 table('corridor_pilot_selection.csv',picked)
 save('corridor_selection_protocol.json',dict(task='ATER-2',created=now(),screening_sha256=sha(OUT/'screening_complete.json'),selection_file_sha256=sha(OUT/'corridor_pilot_selection.csv'),screening_input_pins=read(OUT/'screening_input_pins.json'),sources=sources,
  selection_rule='Purposive metadata-only finite technical coverage: four corridors, three common-year sites per corridor, two years. Covers consecutive primary, secondary contrast, special lanes and a multi-file station. Site order follows corridor geography inferred from metadata/topology, verified later. No numeric flow or accident information used. No failed-site replacement.',
  cap=dict(corridors=4,physical_site_proxies=12,station_years=24,workbooks=26),
  deferred_priority_corridors={'中山北路':'Redundant primary/secondary structure within24-year budget; remains citywide metadata candidate, not failed.', '市民大道':'Surface station candidates largely tertiary while same-name selected-class road is grade-separated/link. Not admitted via name association.'},
  definitions={'Base6':BASE,'Expanded8':EXP,'Urban_surface_candidate':['primary','secondary'],'Urban_trunk':'Only after direct review confirms urban surface function; no citywide automatic trunk adoption. All trunk/link queue rows unresolved. Selected Pilot has no trunk admission.','links':'Separately queued; not automatically admitted to Urban candidate or traversed in surface paths'},
  path_policy='Original directed Node edges only, same normalized family and fixed grade signature. No snapping, synthetic connections, unconfirmed grade change, implied motorway/roundabout direction, access-restricted or area ways. Enumerate all compatible boundary endpoints; retain ambiguity. Shortest endpoint route is a graph candidate, not proof of survey counting line. Intervening survey and unsurveyed junctions retained.',
  direction_flow_policy='Separate native general-lane through-small-vehicle event counts, published approach PCU and broader candidate inlet totals. Compare only identical native strata or clearly labelled published units. No unique-vehicle or full intersection requirement. No PCU weight supplied. Blank remains unknown. EI089 parts remain separate and cannot be merged.',
  route_grade_policy='A surface route can pass an original surface Node below an overpass only using surface-tagged incident ways; other grade branches remain conflicts in evidence. Operational complex is not official coordinate. If branch/approach assignment cannot be confirmed from diagrams, path stays candidate.',
  windows=[[420,540],[1020,1140]],date_policy='Different original dates preserved. Even identical dates do not establish simultaneous field observation. Endpoint means are limited specified-day peak proxies only; never network flow/conservation.',
  segment_categories={'A':'Two comparable directional observations + unambiguous operational surface path; bounded proxy only','B':'Only one endpoint has a qualified directional observation with usable topology','C':'Survey exists but location, route or count scope unresolved','D':'Insufficient evidence'},
  village_readiness='Freeze evidence only; no accident reads or final6-8 village selection. Qualified proxy lengths are explicit limited native/published-metric path scope, never actual monitored whole-road length.',
  formal_progress_percent=87,P21_STOP=True,forbidden=['network/download/payment/contact','accident Outcome','prediction/empirical models','AADT/VKT/annual exposure','original-file/PROJECT/progress/Git mutation']))
 print('Frozen4 corridors,12 sites,24 station-years,26workbooks',flush=True)
if __name__=='__main__':main()
