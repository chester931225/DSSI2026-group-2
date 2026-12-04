"""Explicit visual/source interpretation and bounded segment metric qualification."""
from ater2_common import *
import shapely as sh,geopandas as gp,numpy as np,pandas as pd
def main():
 assert not (OUT/'qualification_complete.json').exists()
 picks=rows(OUT/'corridor_pilot_selection.csv');meta=read(OUT/'evidence/source_metadata.json');topo=read(OUT/'evidence/selected_node_topology.json')
 notes={
 'EI051':'兩年和平東西路／羅斯福二段圖示及轉角大樓、中央公車專用道相容。B南側入、D北側入；保留原兩Node，平面羅斯福路不與其他限制支路合併。南行原同名合法路徑缺口仍保留。',
 'EI089':'沿用原G1同一羅斯福／辛亥複合體；A東側、C西側入。兩分檔禁轉及單行定義不同，無截面互斥／交疊定義，不指定唯一分檔，不合成路段端點量。',
 'EI077':'兩年新生南路三段、羅斯福三／四段及316巷簡圖與轉角商店、大學側照片相容。A四段東側入、C三段西側入，實際幹道為西北—東南斜向。A/C公車及待轉車道分開，保留全部四Node。',
 'EI018':'兩年南京西路東西、承德一／二段南北圖示及同一轉角大樓相容。B南側入北行、D北側入南行；四個分隔道路原Node均保留。',
 'EI001':'兩年民權西路東西、承德三段南北，照片可見同一人行天橋及平面標線。人行橋不當車行高架，B北行/D南行；四Node集合保留其他支路限制警告。',
 'EI065':'兩年民族西路東西、承德三段南北圖示及轉角建物相容。B北行/D南行；基本B25明示D晨峰調撥車道，原生一般車道指標不含調撥層，不聲稱所有車道截面。',
 'EI031':'兩年新生南一段與忠孝東二／三段圖示、照片道路配置相容。C西側入東行、A東側入西行；四個地面原Node保留，B公車道不當忠孝東全段交通。',
 'EI032':'兩年忠孝東三段平面穿越建國高架下，照片與A/C圖示相容。C東行/A西行；D另有上下匝道，原註明轉向包含該方向下匝道，不納D或匝道建立本幹道截面。四個平面原Node保留。',
 'EI033':'兩年忠孝東三／四段、復興南一段圖示及SOGO轉角和上方捷運相容。C東行/A西行；高架捷運不是同名汽車道路，保留四個原平面Node，不混成高架交通。',
 'EI061':'兩年長安西路東西、重慶北一段南北及同一街角店面相容。B北行/D南行；兩個原Node為分隔車道集合，不造單一調查座標。',
 'EI017':'沿用原G1與TV-P1R五方向圖註。B北行/D南行；A包括寧夏支路，主表已含部分慢車道，不能再加表(慢)。B/D原生一般直進小型車可獨立審查，未恢復完整五向出口。',
 'EI060':'兩年民族西路／重慶北三段圖示、照片街角建物及B/D公車道相容。B北行/D南行；四Node均同平面標籤，保留其他限制支路，未將國道／匝道投影加入。'}
 roles={c:({'northbound':'B','southbound':'D'} if c not in ['EI077','EI089','EI031','EI032','EI033'] else {'northwestbound':'A','southeastbound':'C'} if c in ['EI077','EI089'] else {'eastbound':'C','westbound':'A'}) for c in notes}
 roles['EI051']={'northwestbound':'B','southeastbound':'D'}
 reviews=[]
 for code,note in notes.items():
  mm=[m for m in meta if m['station_code']==code]
  ns=sorted({r['node_id'] for r in topo if r['station_code']==code})
  reviews.append(dict(station_code=code,reviewed_at=now(),reviewer='Codex source-image/topology review; not student or official survey-location acceptance',approach_to_direction=roles[code],retained_original_node_set=ns,operational_complex_status='PRIOR_G1' if code in ['EI017','EI089'] else 'NEW_OPERATIONAL_IDENTITY_SUPPORTED_ONLY',official_coordinate_confirmed=None,counting_line_confirmed=None,source_contact='evidence/contacts/'+code+'.png',source_contact_sha256=sha(OUT/'evidence/contacts'/ (code+'.png')),source_diagrams=[m['diagram'] for m in mm],visual_scope='Viewed both years, all split-file diagrams and first3 large embedded images per workbook, plus four original-node arterial maps. Not all embedded objects, street-level ground truth or field counting-line verification.',interpretation=note,segment_endpoint_usable=code!='EI089'))
 save('evidence/visual_direction_review.json',reviews)
 qq=rows(OUT/'directional_traffic_qualification.csv')
 # No route quantity is promoted from the two EI089 parts to a unique endpoint.
 for q in qq:
  q['travel_direction']=next((d for d,a in roles[q['station_code']].items() if a==q['approach']),'UNRESOLVED')
  q['location_status']='OPERATIONAL_COMPLEX_APPROACH_ONLY_NOT_FIELD_CUTLINE'
  q['corridor_endpoint_comparable']='False' if q['station_code']=='EI089' else str(q['metric']=='NATIVE_GENERAL_THROUGH_SMALL' and q['value']!='')
  q['comparison_scope']='NATIVE_STRATUM_ONLY' if q['metric']=='NATIVE_GENERAL_THROUGH_SMALL' else 'PUBLISHED_PCU_READABLE_BUT_CONVERSION_SCOPE_NOT_HARMONIZED'
 table('directional_traffic_qualification.csv',qq)
 # Try outlet-small-vehicle reconstruction from explicitly shown4-arm turns.
 # Does not fill prohibited/empty movements and rejects special split/five-arm geometry.
 raw=rows(OUT/'native_direction_cells.csv');rawby=collections.defaultdict(list)
 for r in raw:rawby[r['source']].append(r)
 # Exit side (=the side from which opposite approach enters): source diagram A east,B south,C west,D north.
 components={'A':[('C','直進'),('B','右轉'),('D','左轉')],'B':[('D','直進'),('A','左轉'),('C','右轉')],'C':[('A','直進'),('B','左轉'),('D','右轉')],'D':[('B','直進'),('A','右轉'),('C','左轉')]}
 outlet=[]
 for m in meta:
  for direction,ap in roles[m['station_code']].items():
   side={'A':'C','C':'A','B':'D','D':'B'}[ap]
   for start,end in [[420,540],[1020,1140]]:
    rr=[r for a,mov in components[side] for r in rawby[m['source']] if r['approach']==a and r['movement']==mov and r['vehicle']=='小型車' and r['lane']=='一般車道(快車道)' and int(r['start'])>=start and int(r['end'])<=end]
    good=len(rr)==24 and all(r['numeric']!='' for r in rr) and m['station_code'] not in ['EI017','EI089','EI032']
    outlet.append(dict(source=m['source'],source_sha256=m['sha256'],station_code=m['station_code'],year=m['calendar_year'],direction=direction,start=start,end=end,exit_side=side,source_components=components[side],source_cells=[r['cell'] for r in rr],source_values=[r['value'] for r in rr],outlet_selected_general_small_events=sum(float(r['numeric']) for r in rr) if good else None,status='PARTIAL_NATIVE_ACTION_SUBTOTAL' if good else 'UNRESOLVED',reason='4-arm schematic selected general-lane small-vehicle actions only; not all lanes or unique vehicles' if good else 'Incomplete quarters or five-arm/split/ramp branch assignment unconfirmed. No prohibited blank->0',complete_outlet_flow_confirmed=None))
 table('exit_reconstruction_attempts.csv',outlet)
 # Segment-specific source selection is by reviewed direction only, never volume.
 paths=rows(OUT/'arterial_segment_registry.csv');feas=[]
 for p in paths:
  up=p['upstream_station'];down=p['downstream_station'];fam=p['corridor'];order={r['station_code']:int(r['site_order']) for r in picks if r['corridor']==fam}
  increasing=order[up]<order[down]
  direction=('southeastbound' if increasing else 'northwestbound') if fam=='羅斯福路' else ('eastbound' if increasing else 'westbound') if fam=='忠孝東路' else ('northbound' if increasing else 'southbound')
  for y in ['2024','2025']:
   for win in ['07-09','17-19']:
    for metric in ['NATIVE_GENERAL_THROUGH_SMALL','OFFICIAL_APPROACH_PCU']:
     a=[r for r in qq if r['station_code']==up and r['calendar_year']==y and r['window']==win and r['travel_direction']==direction and r['metric']==metric]
     b=[r for r in qq if r['station_code']==down and r['calendar_year']==y and r['window']==win and r['travel_direction']==direction and r['metric']==metric]
     topo_ok=p['path_status'].startswith('DIRECTED_')
     exact_endpoints=len(a)==len(b)==1 and up!='EI089' and down!='EI089'
     va=float(a[0]['value']) if len(a)==1 and a[0]['value']!='' else None;vb=float(b[0]['value']) if len(b)==1 and b[0]['value']!='' else None
     comparable=topo_ok and exact_endpoints and va is not None and vb is not None and metric=='NATIVE_GENERAL_THROUGH_SMALL'
     cat='A' if comparable else 'B' if topo_ok and exact_endpoints and metric=='NATIVE_GENERAL_THROUGH_SMALL' and ((va is None)!=(vb is None)) else 'C'
     datesa=j(a[0]['dates']) if len(a)==1 else sorted({d for r in a for d in j(r['dates'])});datesb=j(b[0]['dates']) if len(b)==1 else sorted({d for r in b for d in j(r['dates'])})
     reason='Two compatible native general-through-small event observations, source approach and original directed surface path; limited proxy only' if cat=='A' else 'No directed selected-class surface path' if not topo_ok else 'EI089 split-file counting-line overlap unresolved; no file chosen or merged' if not exact_endpoints else 'Published PCU units readable; original conversion/lane classification not harmonized across endpoints, kept separate from raw vehicle events' if metric=='OFFICIAL_APPROACH_PCU' else 'Incomplete native observations'
     feas.append(dict(segment_id=p['segment_id'],version=p['version'],corridor=fam,calendar_year=y,window=win,travel_direction=direction,metric=metric,unit=a[0]['unit'] if a else None,category=cat,qualification_scope='LIMITED_NATIVE_STRATUM_PROXY' if cat=='A' else 'UNRESOLVED_FOR_RECONSTRUCTION',upstream_source_ids=[r['id'] for r in a],downstream_source_ids=[r['id'] for r in b],upstream_value=va,downstream_value=vb,upstream_original_values=[r['value'] for r in a],downstream_original_values=[r['value'] for r in b],upstream_dates=datesa,downstream_dates=datesb,same_date_labels=datesa==datesb and bool(datesa),synchronous_observation_confirmed=None,adjacent_observation_mean=(va+vb)/2 if comparable else None,downstream_minus_upstream=vb-va if comparable else None,upstream_outlet_minus_downstream_inlet=None,network_length_m=p['network_length_m'] or None,reason=reason,assumptions='Same source-labelled general-lane straight small-vehicle event scope; observations can differ in date, lane count and local branches. Arithmetic mean is a chosen endpoint activity proxy, not observed whole-segment flow. No branch0 or conservation.',actual_monitored_segment_length_m=None))
 table('segment_reconstruction_feasibility.csv',feas)
 # A second, explicitly conservative result: no complete directional inlet/outlet is certified.
 table('whole_directional_flow_qualification.csv',[dict(corridor=fam,official_directional_PCU_read='CONFIRMED_SOURCE_READ',native_directional_stratum='CONFIRMED',continuous_native_proxy_paths=len({r['segment_id'] for r in feas if r['corridor']==fam and r['category']=='A' and r['version']=='Urban_surface_candidate'}),full_directional_inlet_outlet_reconstruction='UNRESOLVED',synchronous_segment_flow='UNRESOLVED',whole_road_reconstruction='UNRESOLVED',reason='Native stratum and source display validity do not prove all-lane cross-section completeness, PCU harmonization or cut-line assignment.') for fam in dict.fromkeys(r['corridor'] for r in picks)])
 save('qualification_complete.json',dict(completed=now(),visual_site_complexes=len(reviews),direction_metric_rows=len(qq),segment_metric_rows=len(feas),categories=dict(collections.Counter(r['category'] for r in feas)),native_A_unique_paths_by_version={v:len({r['segment_id'] for r in feas if r['version']==v and r['category']=='A'}) for v in ['Base6','Expanded8','Urban_surface_candidate']},full_directional_flow_qualified_segments=0))
 print(read(OUT/'qualification_complete.json'))
if __name__=='__main__':main()
