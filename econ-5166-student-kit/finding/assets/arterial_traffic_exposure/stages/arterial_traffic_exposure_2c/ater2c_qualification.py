"""Source-year/window/mode and original common-edge-core qualification, no flow model."""
from ater2c_common import *
from ater2c_restrictions import relation_effect,edge_mode_status
import math,shapely as sh,geopandas as gp
def delta(a,b):return abs((a-b+180)%360-180)
def bearing(a,b):return math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]))%360
def main():
 assert all((OUT/f'extract_batch_{b}_complete.json').exists() for b in ['A','B','C'])
 dd=rows(OUT/'central_corridor_direction_review.csv');metrics=rows(OUT/'directional_vehicle_proxy_qualification.csv');selection=rows(OUT/'central_corridor_selection.csv');years=collections.defaultdict(set);byM=collections.defaultdict(list);di={(d['source_sha256'],d['approach'],d['road_family']):d for d in dd};tasks=read(OUT/'selected_corridors.json')
 for m in metrics:byM[(m['site_proxy'],m['calendar_year'],m['window'],m['metric'])].append(m)
 for r in selection:years[r['site_proxy']].add(r['calendar_year'])
 nodes={};position={};paths=[];edge=collections.defaultdict(list);identity={}
 for batch in ['A','B','C']:
  for r in read(OUT/f'source_node_sets_batch_{batch}.json'):nodes[r['site_proxy']]=set(r['all_candidate_node_ids'])
  for r in read(OUT/f'evidence/node_candidates_batch_{batch}_source_nodes.json'):
   if r['x'] is not None:position[r['node_id']]=(r['x'],r['y'])
  paths+=rows(OUT/f'path_candidates_batch_{batch}_source_nodes.csv')
  for e in rows(OUT/f'directed_edge_lineage_batch_{batch}_source_nodes.csv'):edge[e['segment_id']].append(e)
 for es in edge.values():es.sort(key=lambda e:int(e['step']))
 for s,ns in nodes.items():
  xy=[position[n] for n in ns if n in position];span=max((math.dist(a,b) for a,b in itertools.combinations(xy,2)),default=0);identity[s]=dict(node_count=len(ns),max_candidate_span_m=span,status='UNRESOLVED_MULTIPLE_DISTANT_COMPLEXES' if span>300 else 'OPERATIONAL_SOURCE_COMPLEX_CANDIDATE' if ns else 'NO_ORIGINAL_NODE_CANDIDATE',criterion='300m multiple-complex ambiguity warning, not station radius or case threshold')
 save('evidence/site_complex_identity_diagnostics.json',identity)
 relations=read(OUT/'evidence/pbf/local_restriction_relations.json');relway=collections.defaultdict(list)
 for r in relations:
  for m in r['members']:
   if m['type']=='w':relway[int(m['ref'])].append(r)
 from pyproj import Transformer
 tr=Transformer.from_crs(4326,3826,always_xy=True);tags={};xy={};families={t['corridor'] for t in tasks}
 for ln in (OUT/'evidence/pbf/local_original_ways.jsonl').open(encoding='utf-8'):
  w=json.loads(ln);tags[w['way_id']]=w['tags']
  if family(w['tags'].get('name')) in families:
   for n,p in zip(w['node_ids'],w['coordinates_lonlat']):xy[n]=tr.transform(*p)
 node_tags={int(n['node_id']):n['tags'] for n in read(OUT/'evidence/pbf/local_original_nodes.json') if n['tags']};groups=collections.defaultdict(list)
 for p in paths:groups[(p['version'],p['corridor'],p['upstream_site'],p['downstream_site'])].append(p)
 def sources(site,year,win,metric,fam,azimuth=None):
  rr=[]
  for m in byM[(site,year,win,metric)]:
   d=di.get((m['source_sha256'],m['approach'],fam))
   if m['value']!='' and m['native_qualification'].startswith('CONFIRMED') and fam in j(m['corridors']) and d and d['orientation_status']=='SOURCE_DIAGRAM_OPERATIONAL_SUPPORT' and (azimuth is None or delta(float(d['incoming_diagram_azimuth']),azimuth)<=50):rr.append(m)
  return rr
 feas=[];segments={};geoms=[];lineage=[];audits=[]
 for (ver,fam,sa,sb),pp in groups.items():
  actual=[p for p in pp if p['path_status']=='ORIGINAL_DIRECTED_SURFACE_CANDIDATE'];commonY=sorted(years[sa]&years[sb]);task=next(t for t in tasks if t['corridor']==fam)
  if not commonY:feas.append(dict(directed_pair_id=ver+'|'+fam+'|'+sa+'>'+sb,segment_id=None,version=ver,corridor=fam,upstream_site=sa,downstream_site=sb,category='D',reason='No common year in exact selected identities',calendar_year=None,window=None,metric=None,mean_proxy=None,full_directional_flow=None));continue
  for year,win,metric in itertools.product(commonY,['07-09','17-19'],['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE','OFFICIAL_APPROACH_PCU']):
   start=420 if win=='07-09' else 1020;end=start+120;pg=collections.defaultdict(list)
   for p in actual:
    aa=sources(sa,year,win,metric,fam,float(p['upstream_local_travel_azimuth']));bb=sources(sb,year,win,metric,fam,float(p['downstream_local_travel_azimuth']))
    if len(aa)==1 and len(bb)==1:pg[(aa[0]['source_metric_id'],bb[0]['source_metric_id'])].append((p,aa[0],bb[0]))
   if not pg:
    aa=sources(sa,year,win,metric,fam);bb=sources(sb,year,win,metric,fam);cat='B' if actual and int(bool(aa))+int(bool(bb))==1 and metric!='OFFICIAL_APPROACH_PCU' else 'C';feas.append(dict(directed_pair_id=ver+'|'+fam+'|'+sa+'>'+sb+'|UNMAPPED',segment_id=None,version=ver,corridor=fam,upstream_site=sa,downstream_site=sb,calendar_year=year,window=win,metric=metric,category=cat,upstream_candidate_source_ids=[m['source_metric_id'] for m in aa],downstream_candidate_source_ids=[m['source_metric_id'] for m in bb],reason='No strict original route' if not actual else 'No unique complete source direction/window, missing scope/photo/north evidence or PCU harmonization',upstream_value=None,downstream_value=None,mean_proxy=None,full_directional_flow=None));continue
   for (ida,idb),triples in pg.items():
    ma,mb=triples[0][1:];pairid='|'.join([ver,fam,sa+'>'+sb,ma['approach']+'>'+mb['approach']]);legal=[];reasons=[];intervening=set();excluded=[];uncertain=False
    for p,_,_ in triples:
     es=edge[p['segment_id']];seq=j(p['original_node_ids']);relset={r['relation_id']:r for e in es for r in relway[int(e['way_id'])]};rules=[x for x in (relation_effect(r,es,seq,metric,start,end) for r in relset.values()) if x];alerts=edge_mode_status(es,seq,node_tags,tags,metric);bad=any(r['status']=='EXPLICIT_PATH_RESTRICTION' for r in rules) or any('PROHIBITED' in a['type'] for a in alerts);u=any(r['status']=='UNRESOLVED_CONDITIONAL' for r in rules) or any('UNRESOLVED' in a['type'] for a in alerts);audits.append(dict(original_path_id=p['segment_id'],calendar_year=year,window=win,metric=metric,restriction_evidence=rules,mode_node_alerts=alerts,prohibited=bad,uncertain=u))
     if bad:reasons.append('Explicit original mode/turn restriction');continue
     uncertain=uncertain or u;adjacent=True
     for third in task['site_proxies']:
      if third in [sa,sb] or not set(seq[1:-1])&nodes.get(third,set()):continue
      observed=[]
      for n in set(seq[1:-1])&nodes[third]:
       i=seq.index(n);az=bearing(xy[seq[max(0,i-1)]],xy[seq[min(len(seq)-1,i+1)]]);observed+=sources(third,year,win,metric,fam,az)
      if observed and identity[third]['status']=='OPERATIONAL_SOURCE_COMPLEX_CANDIDATE':adjacent=False;excluded.append(third)
      else:intervening.add(third)
     if adjacent:legal.append(p)
    if not legal:feas.append(dict(directed_pair_id=pairid,segment_id=None,version=ver,corridor=fam,upstream_site=sa,downstream_site=sb,calendar_year=year,window=win,metric=metric,category='C',upstream_source_id=ida,downstream_source_id=idb,upstream_value=ma['value'],downstream_value=mb['value'],reason='Nonadjacent compatible reviewed source exists' if excluded else ';'.join(reasons) or 'No legal candidate',intervening_qualified_sites=sorted(set(excluded)),mean_proxy=None,full_directional_flow=None));continue
    common=set.intersection(*[{(e['way_id'],e['edge_index'],e['from_node'],e['to_node']) for e in edge[p['segment_id']]} for p in legal]);ordered=[e for e in edge[legal[0]['segment_id']] if (e['way_id'],e['edge_index'],e['from_node'],e['to_node']) in common];connected=bool(ordered) and all(a['to_node']==b['from_node'] for a,b in zip(ordered,ordered[1:]));ids=[int(ordered[0]['from_node'])]+[int(e['to_node']) for e in ordered] if connected else [];good=connected and all(identity[s]['status']=='OPERATIONAL_SOURCE_COMPLEX_CANDIDATE' for s in [sa,sb]) and not uncertain and metric!='OFFICIAL_APPROACH_PCU';digest=hashlib.sha256(json.dumps([(e['way_id'],e['edge_index'],e['from_node'],e['to_node']) for e in ordered]).encode()).hexdigest()[:12];sid=pairid+'|'+digest if connected else None
    if sid and sid not in segments:
     line=sh.LineString([xy[n] for n in ids]);segments[sid]=dict(segment_id=sid,directed_pair_id=pairid,version=ver,corridor=fam,batch=task['batch'],upstream_site=sa,downstream_site=sb,upstream_approach=ma['approach'],downstream_approach=mb['approach'],original_node_ids=ids,original_way_ids=list(dict.fromkeys(int(e['way_id']) for e in ordered)),core_length_m=line.length,compatible_original_path_ids=[p['segment_id'] for p in legal],variant_count=len(legal),local_classes=sorted({e['fclass'] for e in ordered}),grade_signature=['0','no','no'],counting_line_qualification='UNRESOLVED; original common core is proxy span, not monitored extent',full_directional_flow=None);geoms.append(dict(segment_id=sid,directed_pair_id=pairid,version=ver,corridor=fam,geometry=line));lineage.extend(dict(core_segment_id=sid,core_step=i,**e) for i,e in enumerate(ordered))
    reason='' if good else 'PCU cross-station scope not harmonized' if metric=='OFFICIAL_APPROACH_PCU' else 'Conditional restriction/barrier unresolved' if uncertain else 'Parallel/disjoint original paths or multiple distant candidate complexes'
    feas.append(dict(segment_id=sid,directed_pair_id=pairid,version=ver,corridor=fam,upstream_site=sa,downstream_site=sb,calendar_year=year,window=win,metric=metric,category='A' if good else 'C',upstream_source_id=ida,downstream_source_id=idb,upstream_value=float(ma['value']),downstream_value=float(mb['value']),unit=ma['unit'],upstream_dates=j(ma['dates']),downstream_dates=j(mb['dates']),same_date_labels=j(ma['dates'])==j(mb['dates']),synchronous_observation=None,mean_proxy=(float(ma['value'])+float(mb['value']))/2 if good else None,downstream_minus_upstream=float(mb['value'])-float(ma['value']) if good else None,intervening_unqualified_reviewed_sites=sorted(intervening),restriction_uncertainty=uncertain,reason=reason,full_directional_flow=None,actual_monitored_length_m=None))
 table('central_corridor_segment_registry.csv',list(segments.values()));table('segment_reconstruction_feasibility.csv',feas);table('restriction_and_mode_validation.csv',audits);table('central_common_core_original_edges.csv',lineage);table('central_corridor_failure_registry.csv',[r for r in feas if r['category']!='A'])
 if geoms:gp.GeoDataFrame(geoms,geometry='geometry',crs=3826).to_file(OUT/'central_proxy_paths.gpkg',layer='original_common_cores',driver='GPKG')
 obs=[r.copy() for r in feas if r['category']=='A'];values={m['source_metric_id']:float(m['value']) for m in metrics if m['value']!=''}
 for r in obs:
  group=[o for o in obs if all(o[k]==r[k] for k in ['version','corridor','calendar_year','window','metric'])];sourceids={o[k] for o in group for k in ['upstream_source_id','downstream_source_id']};r.update(corridor_unique_source_ids=sorted(sourceids),corridor_unique_observation_mean=sum(values[x] for x in sourceids)/len(sourceids),corridor_mean_scope='Equal-weight distinct SHA/approach/window/metric; dates may differ, not whole-road or synchronized flow')
 table('central_proxy_observation_comparisons.csv',obs);table('zhongxiao_eastward_extension_registry.csv',[r for r in feas if r['corridor']=='忠孝東路']);save('qualification_complete.json',dict(completed=now(),source_station_years=len(read(OUT/'station_year_review_ledger.json')),feasibility_rows=len(feas),categories=collections.Counter(r['category'] for r in feas),native_proxy_geometries=len({r['segment_id'] for r in obs}),native_proxy_directed_pairs=len({r['directed_pair_id'] for r in obs}),qualified_corridors=sorted({r['corridor'] for r in obs}),full_directional_flow_segments=0));log('qualification','COMPLETE',read(OUT/'qualification_complete.json'));print(read(OUT/'qualification_complete.json'))
if __name__=='__main__':main()
