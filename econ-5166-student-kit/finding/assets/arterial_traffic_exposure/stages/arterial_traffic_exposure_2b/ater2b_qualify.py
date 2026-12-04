"""Source-reviewed approaches and original common-edge proxy qualification; no full flows."""
from ater2b_common import *
import math,networkx as nx,shapely as sh,geopandas as gp
# Travel azimuth of incoming source-labelled approach, from diagram north arrow.
APPROACHES={'EI002':{'B':0,'D':180},'EI010':{'B':0,'D':180},'EI070':{'B':0,'D':180},'EI041':{'B':0,'D':180},'EI047':{'B':0,'D':180},'EI099':{'C':0,'E':180},'EI027':{'B':0},'EI049':{'B':0,'D':180},'EI118':{'B':0,'D':180}}
BLOCKED={}
def delta(a,b):return abs((a-b+180)%360-180)
def qualify(batch):
 conf=read(OUT/'evidence/manual_source_direction_review.json') if (OUT/'evidence/manual_source_direction_review.json').exists() else {}
 app={**APPROACHES,**conf.get('approaches',{})};blocked={**BLOCKED,**conf.get('unresolved_sites',{})}
 tag=batch+'_source_nodes' if (OUT/f'paths_batch_{batch}_source_nodes_complete.json').exists() else batch
 paths=rows(OUT/f'path_candidates_batch_{tag}.csv');edges=rows(OUT/f'directed_edge_lineage_batch_{tag}.csv');byedge=collections.defaultdict(list)
 for e in edges:byedge[e['segment_id']].append(e)
 metrics=rows(OUT/'directional_vehicle_proxy_qualification.csv');groups=collections.defaultdict(list);rejected=[]
 for p in paths:
  if p['path_status']!='ORIGINAL_DIRECTED_SURFACE_CANDIDATE':rejected.append(dict(**p,proxy_status='C',reason='No original compliant directed path'));continue
  a=p['upstream_site'].split('|')[1];b=p['downstream_site'].split('|')[1]
  aa=[k for k,v in app.get(a,{}).items() if delta(float(p['upstream_local_travel_azimuth']),v)<=50];bb=[k for k,v in app.get(b,{}).items() if delta(float(p['downstream_local_travel_azimuth']),v)<=50]
  intervening=[s for s in j(p['selected_site_candidates_interior']) if s.split('|')[1] not in blocked]
  if len(aa)!=1 or len(bb)!=1 or a in blocked or b in blocked or intervening:
   rejected.append(dict(**p,proxy_status='C_OR_NONADJACENT',reason=blocked.get(a,blocked.get(b,'')) or 'Unresolved source direction or intervening selected site; not replaced'));continue
  groups[(p['version'],p['corridor'],p['upstream_site'],p['downstream_site'],aa[0],bb[0])].append(p)
 out=[];geom=[];lineage=[];checks=[]
 for key,pp in groups.items():
  ver,fam,sa,sb,ap,bp=key;sets=[]
  for p in pp:sets.append({(e['way_id'],e['edge_index'],e['from_node'],e['to_node']) for e in byedge[p['segment_id']]})
  common=set.intersection(*sets);ordered=[e for e in byedge[pp[0]['segment_id']] if (e['way_id'],e['edge_index'],e['from_node'],e['to_node']) in common]
  connected=bool(ordered) and all(a['to_node']==b['from_node'] for a,b in zip(ordered,ordered[1:]));sid='|'.join(key)
  # No choice between parallel carriageways: only an identical contiguous original-edge core.
  geo_ok=connected
  ms=[m for m in metrics if m['site_proxy'] in [sa,sb]]
  years=sorted(set(m['calendar_year'] for m in ms if m['site_proxy']==sa)&set(m['calendar_year'] for m in ms if m['site_proxy']==sb))
  accepted=0
  for year,start,metric in itertools.product(years,['420','1020'],['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE','OFFICIAL_APPROACH_PCU']):
   ends=[]
   for site,approach in [(sa,ap),(sb,bp)]:ends.append([m for m in ms if m['site_proxy']==site and m['approach']==approach and m['calendar_year']==year and m['start']==start and m['metric']==metric and m['value'] and m['native_qualification'].startswith('CONFIRMED')])
   good=geo_ok and all(len(x)==1 for x in ends) and metric!='OFFICIAL_APPROACH_PCU' and not any('EI089' in s for s in [sa,sb]);status='A_NATIVE_STRATUM_PROXY' if good else 'C_UNRESOLVED'
   rr=dict(segment_id=sid,batch=batch,version=ver,corridor=fam,upstream_site=sa,downstream_site=sb,upstream_approach=ap,downstream_approach=bp,calendar_year=year,window='07-09' if start=='420' else '17-19',metric=metric,status=status,source_metric_ids=[x[0]['source_metric_id'] for x in ends if len(x)==1],upstream_value=ends[0][0]['value'] if len(ends[0])==1 else None,downstream_value=ends[1][0]['value'] if len(ends[1])==1 else None,upstream_dates=j(ends[0][0]['dates']) if len(ends[0])==1 else [],downstream_dates=j(ends[1][0]['dates']) if len(ends[1])==1 else [],unit=ends[0][0]['unit'] if len(ends[0])==1 else None,mean_proxy=None,downstream_minus_upstream=None,reason='' if good else 'No unique complete native source/contiguous common edge core, EI089 cross-section unresolved, or PCU cross-station scope not harmonized',full_directional_flow_qualification='UNRESOLVED',synchronous_observation='UNRESOLVED',unobserved_branches_zero_assumed=False)
   if good:rr.update(mean_proxy=(float(rr['upstream_value'])+float(rr['downstream_value']))/2,downstream_minus_upstream=float(rr['downstream_value'])-float(rr['upstream_value']));accepted+=1
   checks.append(rr)
  row=dict(segment_id=sid,batch=batch,version=ver,corridor=fam,upstream_site=sa,downstream_site=sb,upstream_approach=ap,downstream_approach=bp,compatible_original_path_ids=[p['segment_id'] for p in pp],original_variants=len(pp),common_original_edge_count=len(ordered),contiguous_common_core=connected,core_length_m=sum(float(e['length']) for e in ordered) if connected else None,retained_original_node_ids=[int(ordered[0]['from_node'])]+[int(e['to_node']) for e in ordered] if connected else [],eligible_native_observation_rows=accepted,geometry_status='IDENTICAL_ORIGINAL_DIRECTED_CORE' if connected else 'UNRESOLVED_PARALLEL_OR_DISJOINT_VARIANTS',counting_line_geometry='UNRESOLVED; common core is candidate path, not measured extent',original_complete_length_range_m=[min(float(p['length_m']) for p in pp),max(float(p['length_m']) for p in pp)])
  out.append(row)
  if connected:
   sourcegp=gp.read_file(OUT/f'path_candidates_batch_{tag}.gpkg');g=sourcegp.loc[sourcegp.segment_id==pp[0]['segment_id']].geometry.iloc[0];seq=j(pp[0]['original_node_ids']);xy=dict(zip(seq,list(g.coords)));line=sh.LineString([xy[n] for n in row['retained_original_node_ids']]);geom.append(dict(segment_id=sid,version=ver,corridor=fam,eligible=bool(accepted),geometry=line))
   lineage.extend([dict(core_segment_id=sid,core_step=i,**e) for i,e in enumerate(ordered)])
 table(f'qualified_segments_batch_{batch}.csv',out);table(f'proxy_observation_comparisons_batch_{batch}.csv',checks);table(f'common_core_edge_lineage_batch_{batch}.csv',lineage);table(f'rejected_path_variants_batch_{batch}.csv',rejected)
 if geom:gp.GeoDataFrame(geom,geometry='geometry',crs=3826).to_file(OUT/f'qualified_cores_batch_{batch}.gpkg',layer='common_original_cores',driver='GPKG')
 if batch=='A':
  corridors=sorted({p['corridor'] for p in paths});good={r['corridor'] for r in checks if r['status']=='A_NATIVE_STRATUM_PROXY'};save('batch_A_checkpoint.json',dict(completed=now(),corridors=corridors,usable_native_corridors=sorted(good),failed_corridor_count=len(set(corridors)-good),stop_rule='Stop B/S if >=2 of first3 lack any usable same-year pair',proceed_to_B=len(set(corridors)-good)<2,cost=len(read(OUT/'station_year_review_ledger.json')),no_result_based_replacement=True))
 print(batch,'core groups',len(out),'native A rows',sum(r['status']=='A_NATIVE_STRATUM_PROXY' for r in checks),'corridors',sorted({r['corridor'] for r in checks if r['status']=='A_NATIVE_STRATUM_PROXY'}))
if __name__=='__main__':qualify(__import__('sys').argv[1])
