"""Qualify only inherited directed pairs; no routing, outcomes or new stations."""
from control import *
import collections,math,itertools
from pyproj import Transformer
from shapely.geometry import LineString
from shapely import union_all

def j(v):return json.loads(v) if isinstance(v,str) and v else v if isinstance(v,(list,dict)) else []
def yes(v):return v is True or v=='True'
def number(v):return float(v) if v not in ['',None] else None
def logical(s):return s['directed_pair_id'].split('|',1)[1]
def main():
 assert not (OUT/'evidence/segments_complete.json').exists()
 seg=rows(C/'cumulative_arterial_segment_registry.csv');sm={s['segment_id']:s for s in seg}
 native={r['canonical_source_id']:r for r in rows(OUT/'updated_directional_proxy_qualification.csv')}
 aliases={r['prior_source_id']:r['canonical_source_id'] for r in rows(OUT/'evidence/native_source_aliases.csv')}
 edges=rows(OUT/'evidence/accepted_segment_original_edges.csv');eb=collections.defaultdict(list)
 for e in edges:eb[e['accepted_segment_id']].append(e)
 ways={int(w['way_id']):w for w in load(OUT/'evidence/accepted_original_way_evidence.json')['ways']}
 tr=Transformer.from_crs(4326,3826,always_xy=True);eg={};er={};annotations=[]
 for e in edges:
  eid=e['directed_edge_id'];w=ways[int(e['way_id'])];i=int(e['edge_index'])
  ns=[int(e['from_node']),int(e['to_node'])]
  assert ns==w['node_ids'][i:i+2] or ns==list(reversed(w['node_ids'][i:i+2]))
  co=w['coordinates_lonlat'][i:i+2]
  if ns!=w['node_ids'][i:i+2]:co=list(reversed(co))
  geom=LineString([tr.transform(*x) for x in co]);assert abs(geom.length-float(e['length']))<1e-6
  if eid in eg:assert geom.equals_exact(eg[eid],0)
  eg[eid]=geom;er[eid]=e
 for s in seg:
  sid=s['segment_id'];ee=eb[sid];xy0=eg[ee[0]['directed_edge_id']].coords[0];xy1=eg[ee[-1]['directed_edge_id']].coords[-1]
  bearing=math.degrees(math.atan2(xy1[0]-xy0[0],xy1[1]-xy0[1]))%360
  s['direction_sector']=['N','NE','E','SE','S','SW','W','NW'][int((bearing+22.5)//45)%8]
  s['bearing_degrees']=bearing;s['logical_pair_id']=logical(s);s['original_directed_edge_ids']=[e['directed_edge_id'] for e in ee]
  annotations.append(s)
 table('evidence/segment_identity_annotations.csv',annotations)
 table('evidence/original_edge_geometry.csv',[dict(er[k],geometry_wkt=g.wkt,projected_length_m=g.length) for k,g in eg.items()])
 old=rows(C/'cumulative_proxy_observations.csv');observations=[];keyset=set()
 def make(s,year,win,metric,up,down,origin):
  u=native[up];d=native[down];complete=yes(u['native_complete']) and yes(d['native_complete'])
  datesu=j(u['dates']);datesd=j(d['dates']);a=number(u['value']);b=number(d['value'])
  assert complete and a is not None and b is not None
  assert str(u['calendar_year'])==str(d['calendar_year'])==str(year)
  assert u['metric']==d['metric']==metric and u['window']==d['window']==win
  assert u['site_proxy']==s['upstream_site'] and d['site_proxy']==s['downstream_site']
  pairid=s['logical_pair_id'];scope=[s['version'],pairid,year,metric,win]
  ident=json.dumps(scope,ensure_ascii=False,separators=(',',':'))
  assert ident not in keyset;keyset.add(ident)
  mean=(a+b)/2
  return {'observation_id':ident,'segment_id':s['segment_id'],'logical_pair_id':pairid,'legacy_directed_pair_id':s['directed_pair_id'],
   'origin':origin,'geometry_origin':s['origin'],'version':s['version'],'road_family':s['corridor'],'calendar_year':year,'metric':metric,'window':win,
   'direction':s['direction_sector'],'bearing_degrees':s['bearing_degrees'],'upstream_site':s['upstream_site'],'downstream_site':s['downstream_site'],
   'upstream_approach':u['approach'],'downstream_approach':d['approach'],'upstream_source_id':up,'downstream_source_id':down,
   'upstream_source_SHA':u['source_sha256'],'downstream_source_SHA':d['source_sha256'],'upstream_count':a,'downstream_count':b,
   'endpoint_average_proxy':mean,'endpoint_difference':b-a,'absolute_endpoint_difference':abs(b-a),'relative_endpoint_difference':abs(b-a)/mean if mean>0 else '',
   'upstream_date':datesu,'downstream_date':datesd,'upstream_weekday':[datetime.fromisoformat(x).strftime('%a') for x in datesu],
   'downstream_weekday':[datetime.fromisoformat(x).strftime('%a') for x in datesd],'weekday_conflicts':[j(u.get('weekday_conflicts','')),j(d.get('weekday_conflicts',''))],
   'same_date_flag':bool(datesu and datesu==datesd),'dates_known':bool(datesu and datesd),'synchronous_observation':'UNCONFIRMED',
   'endpoint_date_regime':[datesu,datesd],'source_pair':[up,down],'endpoint_identity':[u['site_proxy']+'|'+u['approach'],d['site_proxy']+'|'+d['approach']],
   'original_directed_edge_ids':s['original_directed_edge_ids'],'count_scope':'General lane straight action events only, source-specific; no full cutline or unique-trip claim',
   'unit':'native_'+('small_vehicle' if metric==SMALL else 'ordinary_motorcycle_action')+'_events_per_2h','eligibility_status':'A_NATIVE_STRATUM_PROXY',
   'full_directional_flow_qualification':False,'actual_monitored_length_m':'','missing_reason':''}
 for o in old:
  s=sm[o['segment_id']];ids=j(o['source_metric_ids']);up=aliases[o['upstream_source_id'] or ids[0]];down=aliases[o['downstream_source_id'] or ids[1]]
  z=make(s,int(o['calendar_year']),o['window'],o['metric'],up,down,o['origin']);assert z['upstream_count']==float(o['upstream_value']) and z['downstream_count']==float(o['downstream_value'])
  observations.append(z)
 before=list(observations)
 supplement=rows(OUT/'motorcycle_supplement_review.csv');sp={(r['source_sha256'],r['approach'],r['window']):r for r in supplement}
 mode={(r['segment_id'],r['window']):r for r in rows(OUT/'evidence/motorcycle_path_mode_review.csv')};attempts=[]
 for o in before:
  s=sm[o['segment_id']]
  if s['origin']!='ATER2' or o['metric']!=SMALL:continue
  us=native[o['upstream_source_id']];ds=native[o['downstream_source_id']]
  u=sp.get((us['source_sha256'],us['approach'],o['window']));d=sp.get((ds['source_sha256'],ds['approach'],o['window']))
  gate=bool(u and d and yes(u['native_complete']) and yes(d['native_complete']) and mode[(s['segment_id'],o['window'])]['mode_status']=='COMPATIBLE_ORIGINAL_RETAINED_PATH')
  duplicate=any(x['segment_id']==s['segment_id'] and x['calendar_year']==o['calendar_year'] and x['window']==o['window'] and x['metric']==MOTO for x in observations)
  if gate and not duplicate:observations.append(make(s,o['calendar_year'],o['window'],MOTO,u['canonical_source_id'],d['canonical_source_id'],'ATER3.1_SUPPLEMENT'))
  attempts.append({'segment_id':s['segment_id'],'road_family':s['corridor'],'version':s['version'],'calendar_year':o['calendar_year'],'window':o['window'],
   'native_source_complete':bool(u and d and yes(u['native_complete']) and yes(d['native_complete'])),'mode_status':mode[(s['segment_id'],o['window'])]['mode_status'],
   'new_observation_added':gate and not duplicate,'already_qualified_segment_observation':duplicate,'failure_reason':'' if gate else 'Native source or motorcycle-specific retained-path mode/turn evidence unresolved/prohibited'})
 table('evidence/supplement_segment_attempts.csv',attempts)
 table('evidence/eligible_segment_observations.csv',observations)
 om={(o['segment_id'],o['calendar_year'],o['metric'],o['window']):o for o in observations};matrix=[]
 for s in seg:
  for y,m,w in itertools.product([2024,2025],[SMALL,MOTO],['07-09','17-19']):
   o=om.get((s['segment_id'],y,m,w));matrix.append({'segment_id':s['segment_id'],'logical_pair_id':s['logical_pair_id'],'version':s['version'],'road_family':s['corridor'],
    'calendar_year':y,'metric':m,'window':w,'direction':s['direction_sector'],'qualification':'A_NATIVE_STRATUM_PROXY' if o else 'UNASSESSED_OR_UNRESOLVED',
    'observation_id':o['observation_id'] if o else '', 'missing_reason':'' if o else 'No accepted matching native source/year/window/mode on this inherited geometry; not zero traffic',
    'full_directional_flow_qualified':False,'dates_known':o['dates_known'] if o else '', 'actual_monitored_length_m':''})
 table('segment_year_vehicle_window_eligibility.csv',matrix)
 # Comparison gates keep date/context, mode and original directed-edge identity separate.
 by=collections.defaultdict(list)
 for o in observations:by[(o['version'],o['logical_pair_id'])].append(o)
 cross=[];ap=[];vc=[]
 for (v,p),oo in by.items():
  for metric,win in itertools.product([SMALL,MOTO],['07-09','17-19']):
   a=[o for o in oo if o['calendar_year']==2024 and o['metric']==metric and o['window']==win];b=[o for o in oo if o['calendar_year']==2025 and o['metric']==metric and o['window']==win]
   z=comparison('CROSS_YEAR',v,p,metric,win,a,b,eg);cross.append(z)
  for year,metric in itertools.product([2024,2025],[SMALL,MOTO]):
   a=[o for o in oo if o['calendar_year']==year and o['metric']==metric and o['window']=='07-09'];b=[o for o in oo if o['calendar_year']==year and o['metric']==metric and o['window']=='17-19']
   z=comparison('AM_PM',v,p,metric,str(year),a,b,eg);ap.append(z)
  for year,win in itertools.product([2024,2025],['07-09','17-19']):
   a=[o for o in oo if o['calendar_year']==year and o['metric']==SMALL and o['window']==win];b=[o for o in oo if o['calendar_year']==year and o['metric']==MOTO and o['window']==win]
   z=comparison('VEHICLE',v,p,str(year),win,a,b,eg);vc.append(z)
 table('cross_year_comparability_registry.csv',cross);table('am_pm_comparability_registry.csv',ap);table('vehicle_comparability_registry.csv',vc)
 rec=[]
 for v in VERS:
  for phase,oo in [('BEFORE',before),('AFTER',observations)]:
   oo=[o for o in oo if o['version']==v];yp=collections.defaultdict(set);mp=collections.defaultdict(set)
   for o in oo:yp[o['logical_pair_id']].add(o['calendar_year']);mp[(o['logical_pair_id'],o['metric'])].add(o['calendar_year'])
   strict={x['logical_pair_id'] for x in cross if x['version']==v and x['qualified'] and (phase=='AFTER' or all(i in {q['observation_id'] for q in before} for i in x['observation_ids']))}
   for name,value in [('logical_pairs',len(yp)),('ANY_NATIVE_both_years_possibly_different_vehicle',sum(ys=={2024,2025} for ys in yp.values())),
      ('same_vehicle_both_years_window_collapsed_original_65_definition',len({p for (p,m),ys in mp.items() if ys=={2024,2025}})),
      ('same_vehicle_same_window_common_directed_edges',len(strict)),('small_vehicle_pairs',len({o['logical_pair_id'] for o in oo if o['metric']==SMALL})),
      ('motorcycle_pairs',len({o['logical_pair_id'] for o in oo if o['metric']==MOTO}))]:
    rec.append({'version':v,'phase':phase,'quantity':name,'value':value,'definition':'Count distinct inherited logical directed source pairs, not independent experiments','reported_original_value':65 if v=='Urban_surface_candidate' and name.startswith('same_vehicle_both') else ''})
 table('baseline_reconciliation_registry.csv',rec)
 save('evidence/segments_complete.json',{'created':NOW,'before_observations':len(before),'after_observations':len(observations),'new_observations':len(observations)-len(before),'versioned_segments':len(seg),'original_directed_edges':len(eg),'new_geometry_added':False})
 print(load(OUT/'evidence/segments_complete.json'))

def comparison(kind,v,p,m,w,aa,bb,eg):
 ids=[];common=set();passed=False;reason='Missing one comparison member; source absent/unassessed, not zero'
 if aa and bb:
  assert len(aa)==len(bb)==1
  a,b=aa[0],bb[0];ids=[a['observation_id'],b['observation_id']];common=set(a['original_directed_edge_ids'])&set(b['original_directed_edge_ids'])
  same_dir=a['direction']==b['direction'] and a['upstream_approach']==b['upstream_approach'] and a['downstream_approach']==b['downstream_approach']
  same_dates=a['endpoint_date_regime']==b['endpoint_date_regime'];same_book=a['upstream_source_SHA']==b['upstream_source_SHA'] and a['downstream_source_SHA']==b['downstream_source_SHA']
  passed=bool(common and same_dir and a['dates_known'] and b['dates_known'] and (kind=='CROSS_YEAR' or same_dates) and (kind!='VEHICLE' or same_book))
  reason='' if passed else 'Missing common directed edges, direction, known dates, unchanged within-year dates or matching vehicle workbook context'
 else:same_dir=same_dates=same_book=''
 return {'comparison':kind,'version':v,'logical_pair_id':p,'metric_or_year':m,'window_or_year':w,'qualified':passed,'observation_ids':ids,
  'common_directed_edge_ids':sorted(common),'common_geometry_union_m':union_all([eg[k] for k in common]).length if common else '',
  'same_direction':same_dir,'same_endpoint_dates':same_dates,'same_endpoint_workbooks':same_book,'missing_reason':reason,
  'interpretation':'Limited native action-event comparison; different cross-year dates retained; no annual trend or full cutline/vehicle-share claim'}

if __name__=='__main__':main()
