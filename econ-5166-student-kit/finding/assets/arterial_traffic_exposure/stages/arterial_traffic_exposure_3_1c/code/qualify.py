"""Source direction matching and common original-edge native-stratum qualification."""
from common import *
from ooxml import ci
from paths import bearing
import shapely as sh
def delta(a,b):return abs((a-b+180)%360-180)
def main():
 assert not (O/'evidence/qualification_complete.json').exists()
 sel=rows(O/'frozen_reinforcement_selection.csv');bykey={r['station_year_key']:r for r in sel};view=load(O/'evidence/visual_review.json');meta=[];metrics=[];directions=[]
 for batch in ['A','B','C','D']:
  assert (O/f'evidence/extract_{batch}_complete.json').exists()
  if (O/f'evidence/source_metadata_{batch}.json').exists():meta+=load(O/f'evidence/source_metadata_{batch}.json');metrics+=rows(O/f'evidence/native_{batch}.csv')
 byM=collections.defaultdict(list)
 for m in metrics:byM[m['site_proxy'],m['calendar_year'],m['metric'],m['window']].append(m)
 for m in meta:
  w=load(O/'evidence/workbooks'/ (m['key']+'.json'));cs=w['sheets']['基本']['cells'];letters=collections.defaultdict(list)
  for a,c in cs.items():
   if ci(a)>=7 and int(re.search(r'\d+',a)[0])<=12 and c['value'] in list('ABCDEF'):letters[c['value']].append(a)
  north={a:c['value'] for a,c in cs.items() if ci(a)>=7 and int(re.search(r'\d+',a)[0])<=12 and c['value'] in ['N','Ｎ','↑']};northOK=any(v in ['N','Ｎ'] for v in north.values()) and '↑' in north.values();pos={a:(sum(ci(p) for p in pp)/len(pp),sum(int(re.search(r'\d+',p)[0]) for p in pp)/len(pp)) for a,pp in letters.items()};cx=sum(x for x,y in pos.values())/len(pos) if pos else None;cy=sum(y for x,y in pos.values())/len(pos) if pos else None
  for a in m['approaches']:
   if a['family']!=m['road_family']:continue
   ap=a['approach'];az=None
   if northOK and ap in pos:x,y=pos[ap];az=math.degrees(math.atan2((cx-x)*40,(y-cy)*15))%360
   override=view.get('approach_overrides',{}).get(m['key']+'|'+ap)
   if override:az=override['azimuth']
   block=view.get('excluded_source_approaches',{}).get(m['key']+'|'+ap);support=m['key'] in view['viewed_source_keys'] and az is not None and not block and m['catalogue_source_date_match']
   directions.append({'source_key':m['key'],'station_year_key':m['station_year_key'],'site_proxy':m['site_proxy'],'calendar_year':m['calendar_year'],'source_sha256':m['source_sha256'],'road_family':m['road_family'],'source_approach':ap,'source_road':a['road'],'source_road_header_cells':a['header_cells'],'source_North_cells':north,'source_letter_cells':letters.get(ap,[]),'incoming_diagram_azimuth':az,'orientation_supported':bool(support),'excluded_reason':block,'date_match':m['catalogue_source_date_match'],'source_contact':m['contact'],'definition_notes':m['notes'],'direction_evidence':'Original source North/arrow/letter layout,40:15 display aspect and photo review;50degree unique local path orientation diagnostic only, not measured counting-line bearing','official_coordinate_confirmed':False})
 di={(r['source_sha256'],r['source_approach']):r for r in directions};paths=rows(O/'evidence/original_path_candidates.csv');edge=collections.defaultdict(list)
 for e in rows(O/'evidence/original_path_edges.csv'):edge[e['path_id']].append(e)
 for ee in edge.values():ee.sort(key=lambda e:int(e['step']))
 complex={r['site_proxy']:r for r in rows(O/'evidence/site_complex_metadata.csv')};groups=collections.defaultdict(list)
 for p in paths:groups[p['batch'],p['version'],p['corridor'],p['upstream_site'],p['downstream_site']].append(p)
 def sources(site,year,metric,win,az=None):
  rr=[]
  for m in byM[site,year,metric,win]:
   d=di[m['source_sha256'],m['approach']]
   blocked=view.get('excluded_source_metric_approaches',{}).get(m['source_key']+'|'+m['approach']+'|'+metric)
   if yes(m['native_complete']) and d['orientation_supported'] and not blocked and (az is None or delta(d['incoming_diagram_azimuth'],az)<=50):rr.append(m)
  return rr
 feas=[];segments={};lineage=[];observations=[]
 for (batch,ver,f,sa,sb),pp in groups.items():
  yy={r['calendar_year'] for r in sel if r['site_proxy']==sa}&{r['calendar_year'] for r in sel if r['site_proxy']==sb};actual=[p for p in pp if p['path_status']=='ORIGINAL_DIRECTED_SURFACE_CANDIDATE']
  for year,metric,win in itertools.product(sorted(yy),[SMALL,MOTO],['07-09','17-19']):
   base={'batch':batch,'version':ver,'road_family':f,'upstream_site':sa,'downstream_site':sb,'calendar_year':year,'metric':metric,'window':win};pg=collections.defaultdict(list)
   for p in actual:
    aa=sources(sa,year,metric,win,float(p['upstream_azimuth']));bb=sources(sb,year,metric,win,float(p['downstream_azimuth']))
    if len(aa)==len(bb)==1:pg[aa[0]['canonical_source_id'],bb[0]['canonical_source_id']].append((p,aa[0],bb[0]))
   if not pg:
    aa=sources(sa,year,metric,win);bb=sources(sb,year,metric,win);feas.append(dict(base,category='B' if actual and int(bool(aa))+int(bool(bb))==1 else 'C',reason='No original strict path' if not actual else 'No unique source direction/complete eight cells/date/visual support for path endpoints',new_qualification=False));continue
   for (us,ds),triples in pg.items():
    u,d=triples[0][1:];legal=[];uncertain=False;reasons=[]
    for p,_,_ in triples:
     mode=j(p['mode_review'])[metric]
     if mode['prohibited']:reasons.append('Explicit original mode/turn prohibition');continue
     uncertain|=mode['uncertain'];thirdblocked=False
     for third in j(p['other_selected_sites_interior']):
      if sources(third,year,metric,win):thirdblocked=True
     if thirdblocked:reasons.append('Intervening compatible reviewed source; not adjacent');continue
     legal.append(p)
    ordered=[]
    if legal:
     common=set.intersection(*[{e['directed_edge_id'] for e in edge[p['path_id']]} for p in legal]);ordered=[e for e in edge[legal[0]['path_id']] if e['directed_edge_id'] in common]
    connected=bool(ordered) and all(a['to_node']==b['from_node'] for a,b in zip(ordered,ordered[1:]));good=connected and not uncertain and all(yes(complex[s]['operational_complex']) for s in [sa,sb]);logical=f+'|'+sa+'>'+sb+'|'+u['approach']+'>'+d['approach'];sid=None
    if connected:
     eid=[e['directed_edge_id'] for e in ordered];sid=ver+'|'+logical+'|'+hashlib.sha256(json.dumps(eid).encode()).hexdigest()[:12]
     if sid not in segments:
      coords=[]
      for e in ordered:
       co=list(sh.from_wkt(e['geometry_wkt']).coords);coords+=co if not coords else co[1:]
      g=sh.LineString(coords);az=bearing(coords[0],coords[-1]);direction=['N','NE','E','SE','S','SW','W','NW'][int((az+22.5)//45)%8]
      segments[sid]={'segment_id':sid,'logical_pair_id':logical,'directed_pair_id':ver+'|'+logical,'version':ver,'corridor':f,'batch':batch,'upstream_site':sa,'downstream_site':sb,'upstream_approach':u['approach'],'downstream_approach':d['approach'],'original_directed_edge_ids':eid,'original_node_ids':[int(ordered[0]['from_node'])]+[int(e['to_node']) for e in ordered],'original_way_ids':list(dict.fromkeys(int(e['way_id']) for e in ordered)),'core_length_m':g.length,'geometry_wkt':g.wkt,'direction_sector':direction,'bearing_degrees':az,'variant_count':len(legal),'compatible_original_path_ids':[p['path_id'] for p in legal],'origin':'ATER3.1C','counting_line_qualification':'UNRESOLVED; source-stratum proxy only','full_directional_flow':False}
      lineage.extend({'accepted_segment_id':sid,'step':i,**e} for i,e in enumerate(ordered))
    reason='' if good else 'Conditional/bbox mode evidence unresolved' if uncertain else ';'.join(sorted(set(reasons))) if not legal else 'No continuous common directed core or source complex unresolved'
    z=dict(base,category='A' if good else 'C',segment_id=sid,logical_pair_id=logical,upstream_source_id=us,downstream_source_id=ds,upstream_value=num(u['value']),downstream_value=num(d['value']),endpoint_mean_proxy=(num(u['value'])+num(d['value']))/2 if good else None,endpoint_difference=num(d['value'])-num(u['value']) if good else None,reason=reason,new_qualification=good,full_flow_qualified=False);feas.append(z)
    if not good:continue
    s=segments[sid];dateu=j(u['dates']);dated=j(d['dates']);a,b=num(u['value']),num(d['value']);fractional=yes(u['requires_noninteger_source_review']) or yes(d['requires_noninteger_source_review']);obsid=json.dumps([ver,logical,int(year),metric,win],ensure_ascii=False,separators=(',',':'))
    observations.append({'observation_id':obsid,'segment_id':sid,'logical_pair_id':logical,'legacy_directed_pair_id':ver+'|'+logical,'origin':'ATER3.1C','geometry_origin':'ATER3.1C','version':ver,'road_family':f,'calendar_year':year,'metric':metric,'window':win,'direction':s['direction_sector'],'bearing_degrees':s['bearing_degrees'],'upstream_site':sa,'downstream_site':sb,'upstream_approach':u['approach'],'downstream_approach':d['approach'],'upstream_source_id':us,'downstream_source_id':ds,'upstream_source_SHA':u['source_sha256'],'downstream_source_SHA':d['source_sha256'],'upstream_count':a,'downstream_count':b,'endpoint_average_proxy':(a+b)/2,'endpoint_difference':b-a,'absolute_endpoint_difference':abs(b-a),'relative_endpoint_difference':abs(b-a)/((a+b)/2) if a+b>0 else None,'upstream_date':dateu,'downstream_date':dated,'upstream_weekday':[datetime.fromisoformat(x).strftime('%a') for x in dateu],'downstream_weekday':[datetime.fromisoformat(x).strftime('%a') for x in dated],'weekday_conflicts':[j(u['weekday_conflicts']),j(d['weekday_conflicts'])],'same_date_flag':dateu==dated,'dates_known':bool(dateu and dated),'synchronous_observation':'UNCONFIRMED','endpoint_date_regime':[dateu,dated],'source_pair':[us,ds],'endpoint_identity':[sa+'|'+u['approach'],sb+'|'+d['approach']],'original_directed_edge_ids':s['original_directed_edge_ids'],'count_scope':'Original general-lane straight action only; no two-stage/special-lane/full-flow/unique-trip sum','unit':'native_'+('small_vehicle' if metric==SMALL else 'ordinary_motorcycle_action')+'_events_per_2h','eligibility_status':'A_NATIVE_STRATUM_PROXY','full_directional_flow_qualification':False,'actual_monitored_length_m':None,'requires_noninteger_source_review':fractional,'native_value_semantics':'UNRESOLVED_FRACTIONAL_SAVED_VALUE' if fractional else 'SOURCE_LABELLED_ACTION_VALUE','unadjusted_count_proxy':None if fractional else (a+b)/2})
 assert len({r['observation_id'] for r in observations})==len(observations)
 table('source_direction_review.csv',directions);table('reinforcement_proxy_qualification.csv',feas);table('reinforcement_failure_registry.csv',[r for r in feas if r['category']!='A']);table('reinforcement_segment_registry.csv',list(segments.values()));table('evidence/accepted_new_segment_edges.csv',lineage);table('evidence/new_observations.csv',observations)
 save('evidence/qualification_complete.json',{'source_years':len(load(O/'station_year_review_ledger.json')['reviewed']),'source_metric_rows':len(metrics),'supported_source_directions':sum(r['orientation_supported'] for r in directions),'feasibility_rows':len(feas),'A_rows':len(observations),'new_logical_pairs_Urban':len({o['logical_pair_id'] for o in observations if o['version']=='Urban_surface_candidate'}),'full_flow_segments':0,'batch_counts':dict(collections.Counter(o['origin'] for o in observations))});print(load(O/'evidence/qualification_complete.json'))
if __name__=='__main__':main()
