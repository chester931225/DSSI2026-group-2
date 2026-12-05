"""Freeze all choices from metadata/environment only, before any new count parsing."""
from common import *
import subprocess,statistics
def git(*a):return subprocess.check_output(['git','--no-optional-locks',*a],cwd=R)
def main():
 assert not (O/'ATER_3_1C_Reinforcement_Protocol.json').exists()
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main' and not git('status','--porcelain=v1')
 old=load(GAP/'output_manifest.json')
 for r in old['files']:assert sha(GAP/r['relative_path'])==r['sha256']
 aa=rows(K/'data/temp/ater_3_1b_a_incremental_archival/selected_archive_allowlist.csv');tree={x.split(' ',3)[3]:x.split(' ',3)[2] for x in git('ls-tree','-r',HEAD).decode('utf-8').splitlines()} if False else {}
 # Parse NUL-safe ls-tree; actual committed blobs versus previously predicted identity.
 for rec in git('ls-tree','-r','-z',HEAD).split(b'\0'):
  if rec:meta,path=rec.split(b'\t',1);tree[path.decode()]=meta.split()[2].decode()
 assert len(aa)==66 and all(tree[r['archive_relative_path']]==r['expected_git_blob_oid'] and sha(R/r['archive_relative_path'])==r['local_archive_sha256'] for r in aa)
 cross=rows(A1/'catalogue_record_site_crosswalk.csv');cat={r['station_key']:r for r in rows(Q/'survey_station_inventory.csv')};env={r['village_id']:r for r in rows(GAP/'environment_whitelist_456.csv')};node=rows(A1/'original_node_candidate_inventory.csv');nb=collections.defaultdict(list)
 for n in node:nb[n['site_proxy']].append(n)
 screen=[r for r in rows(A2/'citywide_topology_continuity_screen.csv') if r['version']=='Urban_surface_candidate' and float(r['reconstructed_endpoint_shortest_routes'])>0];byPair={(r['road_family'],*sorted([r['site_a'],r['site_b']])):r for r in screen}
 baselineQroads={r['road_family'] for r in rows(GAP/'q6_comparable_peer_audit.csv')};groups=rows(GAP/'same_date_multicut_metadata_candidates.csv');forbidden={'仁愛路','和平西路','敦化北路','信義路'};feature=['RD','MR','JF','population_density','elderly_ratio','area_km2'];sd={f:statistics.stdev(float(x[f]) for x in env.values()) for f in feature};ranking=[]
 def vids(s,f):return {v for n in nb[s] if f in j(n['matched_road_families']) for v in j(n['compatible_village_ids']) if v in env}
 for g in groups:
  f=g['road_family'];ss=j(g['catalogue_sites'])
  if f in forbidden:
   ranking.append({'road_family':f,'year':g['calendar_year'],'date':g['exact_saved_date'],'eligible_metadata':False,'reason':'Explicitly outside authorized D work package','sites':ss});continue
  for four in itertools.combinations(sorted(ss),4):
   if any(not vids(s,f) for s in four):continue
   for pair in [((four[0],four[1]),(four[2],four[3])),((four[0],four[2]),(four[1],four[3])),((four[0],four[3]),(four[1],four[2]))]:
    a=byPair.get((f,*sorted(pair[0])));b=byPair.get((f,*sorted(pair[1])))
    if not a or not b or g['calendar_year'] not in j(a['common_years']) or g['calendar_year'] not in j(b['common_years']):continue
    overlap=set(j(a['original_node_union_on_candidate_shortest_routes']))&set(j(b['original_node_union_on_candidate_shortest_routes']))
    if overlap:continue
    va=set().union(*(vids(s,f) for s in pair[0]));vb=set().union(*(vids(s,f) for s in pair[1]));districts={env[v]['district_name'] for v in va|vb};geonovel=sum(d in {'內湖區','文山區','士林區','北投區','南港區','萬華區'} for d in districts);dist=math.sqrt(sum(((statistics.mean(float(env[v][x]) for v in va)-statistics.mean(float(env[v][x]) for v in vb))/sd[x])**2 for x in feature)/len(feature))
    ranking.append({'road_family':f,'year':g['calendar_year'],'date':g['exact_saved_date'],'eligible_metadata':True,'sites':list(four),'prospective_endpoint_pairs':pair,'districts':sorted(districts),'candidate_village_ids':sorted(va|vb),'saved_route_node_overlap':0,'new_geographic_context_count':geonovel,'road_not_in_existing_Q6':f not in baselineQroads,'year_not_in_existing_Q6':g['calendar_year']!='2025','six_feature_environment_RMS_SD_difference':dist,'environment_rule':'Mean environment of original Node-compatible villages,6 full456 SD standardizations,RMS; metadata ordering only, no case or traffic composite score','reason':'Two saved reachable disjoint-node candidate spans, four distinct metadata sources/date; source approaches/modes/counts/actual retained common edges remain unreviewed'})
 good=sorted([r for r in ranking if r['eligible_metadata']],key=lambda r:(-r['new_geographic_context_count'],-r['road_not_in_existing_Q6'],-r['year_not_in_existing_Q6'],r['six_feature_environment_RMS_SD_difference'],r['road_family'],r['year'],r['sites'],r['prospective_endpoint_pairs']))
 chosen=good[:1]
 for i,r in enumerate(good,1):r['metadata_rank']=i;r['selected_D']=i==1
 table('targeted_metadata_screen.csv',good+[r for r in ranking if not r['eligible_metadata']])
 specs=[('A','內湖路','2025','EI098','內湖路~文德路'),('A','內湖路','2025','NI001','內湖路~基湖路')]+[('B','興隆路',y,s,n) for y in ['2024','2025'] for s,n in [('EI101','木柵路~興隆路'),('EI110','辛亥路~興隆路')]]+[('C','延平北路','2025','EI129','洲美快速道路~延平北路7段'),('C','延平北路','2025','NI013','延平北路~環河北路~社中街')]
 if chosen:
  g=chosen[0]
  for site in g['sites']:category,sid,name=site.split('|');specs.append(('D',g['road_family'],g['year'],sid,name))
 selection=[]
 for batch,f,y,sid,name in specs:
  site='intersections|'+sid+'|'+name;cc=[r for r in cross if r['site_proxy']==site and r['calendar_year']==y];assert cc,(site,y)
  selection.append({'batch':batch,'road_family':f,'site_proxy':site,'calendar_year':y,'station_year_key':site+'@@'+y,'catalogue_records':[r['station_key'] for r in cc],'Node_candidate_ids':[int(n['node_id']) for n in nb[site]],'detail_gate':'C legal-surface/mode topology before any raw parse' if batch=='C' else 'Source identity/orientation and exact eight cells; no failed-site replacement','qualified_now':False})
 assert len({r['station_year_key'] for r in selection})==len(selection)<=12
 table('frozen_reinforcement_selection.csv',selection);save('station_year_review_ledger.json',{'cap':12,'batch_caps':{'A':2,'B':4,'C':2,'D':4},'reviewed':{}})
 files={}
 def pin(p,purpose,columns=None):
  assert p.is_file(),p;files[p.relative_to(K).as_posix()]={'sha256':sha(p),'bytes':p.stat().st_size,'purpose':purpose,'columns':columns or []}
 for base,nn in [(GAP,['output_manifest.json','environment_whitelist_456.csv','full456_quantile_cutpoints.json','q6_comparable_peer_audit.csv','q6_unique_village_pairs.csv','same_date_multicut_metadata_candidates.csv']), (P,['output_manifest.json','evidence/eligible_segment_observations.csv','evidence/segment_identity_annotations.csv','evidence/original_edge_geometry.csv','evidence/effective_edge_village_geometry.csv','evidence/original_edge_village_lengths.csv','village_segment_traffic_activity_long.csv','village_traffic_eligibility_456.csv','noninteger_native_source_review.csv','ATER_3_1_Eligibility_Protocol.json','cross_year_comparability_registry.csv','am_pm_comparability_registry.csv','vehicle_comparability_registry.csv']), (A1,['original_node_candidate_inventory.csv','catalogue_record_site_crosswalk.csv']), (A2,['citywide_topology_continuity_screen.csv','citywide_topology_node_annotations.csv']), (Q,['survey_station_inventory.csv'])]:
  for n in nn:pin(base/n,'Existing accepted traffic/geometry/environment or metadata only; no Outcome tables')
 for r in selection:
  for key in r['catalogue_records']:
   for path in j(cat[key]['saved_paths']):
    p=Q/path
    if p.is_file():pin(p,'Only frozen station-year source; raw read after ledger/gate')
   for path in j(cat[key]['saved_paths']):
    if path.endswith('.htm'):
     folder=(Q/path).with_suffix('.files')
     for p in folder.glob('sheet*.htm'):pin(p,'Frozen source HTML worksheet existing attachment')
 for ext in ['shp','shx','dbf','prj','cpg']:pin(K/('data/raw/G97_A_CAVLGE_P.'+ext),'Original456 fixed boundaries, no geometry repair')
 pin(K/'data/raw/osm/2025-01-01/taiwan-250101.osm.pbf','Original fixed historical PBF local read only')
 for n in ['ater2c_ooxml.py','ater2c_restrictions.py']:pin(C/n,'Pure helper copied/adapted, no original producer execution')
 save('source_input_pins.json',{'created':now(),'files':files,'Outcome_prediction_residual_tables_allowed':False,'environment_source':'Only prior3.1B environment_whitelist_456; fixed original cuts','no_new_download':True})
 xy=[(float(n['x']),float(n['y'])) for r in selection for n in nb[r['site_proxy']]]
 from pyproj import Transformer
 tr=Transformer.from_crs(3826,4326,always_xy=True);a=tr.transform(min(p[0] for p in xy)-150,min(p[1] for p in xy)-150);b=tr.transform(max(p[0] for p in xy)+150,max(p[1] for p in xy)+150)
 save('local_extract_bounds.json',{'bbox':[*a,*b],'basis':'Frozen original Node-envelope+150m; read search extent only, not station radius or adopted route geometry','families':sorted({r['road_family'] for r in selection}),'original_endpoint_node_ids':sorted({n for r in selection for n in r['Node_candidate_ids']})})
 protected={}
 for p in [K/'PROJECT.md',K/'AGENTS.md',K/'.gitignore',R/'.gitattributes',GAP/'output_manifest.json',P/'output_manifest.json']:
  protected[p.relative_to(R).as_posix()]=sha(p)
 for r in aa:protected[r['archive_relative_path']]=r['local_archive_sha256']
 save('protection_baseline.json',{'files':protected,'HEAD':HEAD,'original3_1_manifest':load(P/'output_manifest.json')['files'],'original3_1B_manifest':old['files'],'Git_metadata':{n:sha(R/'.git'/n) for n in ['HEAD','index','config','refs/heads/main','refs/remotes/origin/main','logs/HEAD'] if (R/'.git'/n).is_file()}})
 save('git_preflight.json',{'created':now(),'HEAD':HEAD,'branch':'main','actual_commit_blob_matches':66,'origin_main_observed':HEAD,'Push':'VERIFIED_READ_ONLY_LS_REMOTE; approved retry after sandbox proxy failure','Git_mutations':0})
 proto={'task':'ATER-3.1C','created':now(),'selection_sha256':sha(O/'frozen_reinforcement_selection.csv'),'metadata_screen_sha256':sha(O/'targeted_metadata_screen.csv'),'source_pins_sha256':sha(O/'source_input_pins.json'),'batch_caps':{'A':2,'B':4,'C':2,'D':4},'global_unique_station_year_cap':12,'original_104_unchanged':True,'baseline':{'villages':456,'districts':12,'Base6_positive':218,'corridors':20,'logical_directed_pairs':99,'Urban_union_km':56.949,'small_and_motorcycle_pairs':[95,95],'strict_cross_year':65,'Q1_Q7_original104':[104,77,104,102,101,11,27],'Q6_original104_pairs':8},'versions':{'Base6':BASE,'Expanded8':EXP,'Urban_surface_candidate':['primary','secondary; surface only; no trunk or link adoption']},'metadata_D_rule':'Exclude explicitly forbidden roads; choose four same-date distinct sites with two saved reachable disjoint-node route spans, prefer count of previously sparse districts then newQ6road then newQ6year then smallest six-feature environment meanRMS/full456SD; fullsite lexical tie. At most one group, all potential source years charged. No count magnitudes used.','D_selection':chosen,'windows':[[420,540],[1020,1140]],'native_metric_scope':['General lane straight small vehicle','General lane straight ordinary motorcycle; not summed with two-stage, bus, reversible,slow lanes'],'complete_rule':'Exactly eight nonoverlapping15min numeric source cells; blanks/forbidden/missing not0; Decimal noninteger flagged and unadjusted_count_proxy NA absent explicit semantic proof','topology':'All original same-family class/grade/oneway/access compatible endpoint shortest-path candidates; group by unique source direction within original50degree diagram/path diagnostic; retain only their common continuous original directed edges. No snap/new connection/unnamed link. Exclude mode/turn forbidden, unresolved conditional =>C; original Node complexes span>300m unresolved. Not all possible road itineraries or confirmed counting lines.','C_gate':'Before raw parse, at least one lawful original surface directed path for native modes with original restrictions; otherwise stop package. No replacements.','eligibility_types':load(P/'ATER_3_1_Eligibility_Protocol.json')['eligibility_types'],'new_nonmicro_candidate':'Positive Urban native proxy effective physical line union>10m original warning; Q1 can positive<=10; distinguish original104, neweligible, updatedunion, noeligible. No case selection.','environment':'Prior3.1B exact456 environment and full-city cutpoints; equal-village mean,median,sampleSD,linearpercentiles; SMD candidate-vs-complement sqrt((s1²+s2²)/2), empty/singleton/zeroSD NA. Same-value left-bin rule, structural empty bins retained. Original tails compared with exact historical extrema, printed11.800/2.309 rounded only.','Q6':'Retain original Urban scope: road/year/mode/window/direction/orderedendpointdates, both known; no shared pair/whole-path original directed edges/endpointapproach/canonicalnativeID in scoped sets. Version lineage separate from unique village pairs; not statistical independence. Exclude unresolved source IDs in separate diagnostic.','stop':'A/B/C/D bounded complete or metadata/native/path stop; no budget reallocation, no forbidden roads/replacement, no external data/Outcome/model/MC/bootstrap/AADT/VKT/fullflow/finalcases/3.2; P21STOP87','progress':87,'P21':'STOP'}
 # Bootstrap the exact user-supplied authorization text here before first execution.
 # The initial run copied it from the user's attachment; replay uses this portable local input.
 assert (O/'student_authorization_ATER3_1C.txt').is_file()
 save('ATER_3_1C_Reinforcement_Protocol.json',proto);save('processing_attempt_log.json',[])
 save('freeze_checkpoint.json',{'created':now(),'Protocol_sha256':sha(O/'ATER_3_1C_Reinforcement_Protocol.json'),'selection_sha256':sha(O/'frozen_reinforcement_selection.csv'),'D_metadata_candidates':len(good),'selected_station_years':len(selection),'raw_counts_read_before_freeze':0})
 print(json.dumps({'station_years':len(selection),'D':[(x['road_family'],x['year'],x['sites']) for x in chosen]},ensure_ascii=False))
if __name__=='__main__':main()
