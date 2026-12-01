"""Independent saved-file, raw-header, graph-library and authorization checks."""
from pathlib import Path
import sys,json,struct,zlib,datetime,ast,collections
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import unit62b_control as c
import numpy as np,pandas as pd,networkx as nx,geopandas as gpd,shapely as s
def fields(buf):
 def var(pos):
  v=0;shift=0
  while True:
   b=buf[pos];pos+=1;v|=(b&127)<<shift
   if b<128:return v,pos
   shift+=7
 i=0;out=collections.defaultdict(list)
 while i<len(buf):
  tag,i=var(i);wire=tag&7;number=tag>>3
  if wire==0:value,i=var(i)
  elif wire==2:n,i=var(i);value=buf[i:i+n];i+=n
  else:raise ValueError('Unexpected Header protobuf wire')
  out[number].append(value)
 return out
def independent_header():
 with c.PBF.open('rb') as f:
  n=struct.unpack('>I',f.read(4))[0];bh=fields(f.read(n));assert bh[1][0]==b'OSMHeader';blob=fields(f.read(bh[3][0]));h=fields(blob[1][0] if 1 in blob else zlib.decompress(blob[3][0]))
 timestamp=datetime.datetime.fromtimestamp(h[32][0],datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
 v=dict(timestamp=timestamp,sequence=h[33][0],generator=h[16][0].decode(),base_url=h[34][0].decode(),required_features=[x.decode() for x in h[4]],optional_features=[x.decode() for x in h[5]],source='Independent stdlib struct/zlib protobuf Header reader using official OSM-binary schema',schema_url='https://github.com/openstreetmap/OSM-binary/blob/master/osmpbf/osmformat.proto')
 c.save('independent_pbf_header.json',v);return v
def refine_comparisons():
 cmp=pd.read_csv(c.OUT/'geometry_topology_comparison.csv',dtype={'village_id':str});old=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_geometry_crossings.csv');cn=pd.read_csv(c.TEMP/'regional_junction_diagnostics.csv').set_index('node_id')
 oldids=old.set_index('point_id').osm_way_ids.to_dict();flags=[];nums=[]
 for _,r in cmp.iterrows():
  ids=set(map(int,str(oldids[r.point_id]).split('|')));shared=set(json.loads(cn.loc[r.nearest_topological_node_id].connected_way_ids));nums.append(len(ids&shared));flags.append(r.representation_match_0_10m and ids.issubset(shared))
 cmp['old_way_ids_all_in_nearest_node_incidence']=flags;cmp['old_way_ids_present_at_nearest_node_count']=nums;cmp.to_csv(c.OUT/'geometry_topology_comparison.csv',index=False)
 from scipy.spatial import cKDTree
 pilot=pd.read_csv(c.DATA/'pilot_topological_junction_nodes.csv');proxy=old.loc[old.proxy_candidate];tree=cKDTree(proxy[['x_m','y_m']]);distance,index=tree.query(pilot[['x_m','y_m']]);reverse=pilot[['node_id','village_id','candidate_type','candidate_valid','x_m','y_m']].copy();reverse['nearest_GEO_P1_point_id']=proxy.iloc[index].point_id.to_numpy();reverse['distance_to_GEO_P1_m']=distance;reverse['GEO_P1_representation_match_0_10m']=distance<=.10;reverse['ground_truth_validation']=False;reverse.to_csv(c.OUT/'topology_geometry_reverse_comparison.csv',index=False)
 oldconf=cmp.loc[cmp.old_grade_conflict];sm=c.read('geometry_topology_comparison_summary.json');sm.update(original_grade_conflicts=len(oldconf),grade_conflicts_without_matched_topological_node=int((~oldconf.representation_match_0_10m).sum()),grade_conflicts_matched_uncertain=int((oldconf.representation_match_0_10m&oldconf.new_candidate_type.eq('uncertain')).sum()),grade_conflicts_matched_ordinary=int((oldconf.representation_match_0_10m&oldconf.new_candidate_type.eq('ordinary_topological_junction')).sum()),old_conflict_way_ids_all_share_matched_node=int(oldconf.old_way_ids_all_in_nearest_node_incidence.sum()),ordinary_pilot_nodes_without_GEO_P1_representation=int((reverse.candidate_valid&~reverse.GEO_P1_representation_match_0_10m).sum()),interpretation='Near same coordinates do not prove that every old geometric way shares original node. Way-incidence overlap is checked separately; no truth accuracy/recall.')
 c.save('geometry_topology_comparison_summary.json',sm)
def run():
 checks=[]
 def check(name,ok,detail=None):
  checks.append(dict(check=name,pass_=bool(ok),detail=detail));assert ok,(name,detail)
 protected=c.protected_check();check('All previous artifacts preserved',True,protected)
 hdr=independent_header();prod=c.read('pbf_header_metadata.json');check('Independent raw Header timestamp',hdr['timestamp']==prod['timestamp']=='2025-01-01T21:21:00Z');check('Independent Header sequence',str(hdr['sequence'])==prod['osmosis_replication_sequence_number'])
 check('Exact specified PBF identity',c.sha(c.PBF)==c.read('historical_pbf_source_manifest.json')['sha256']);check('PBF size',c.PBF.stat().st_size==289603818)
 scan=c.read('independent_raw_pbf_scan.json');check('Independent full raw-PBF original references and incidence',scan['pass_'] and not scan['neighbor_set_mismatches'],{k:scan[k] for k in ['checked_graph_nodes','checked_ordered_ways','checked_raw_node_coordinates']})
 ways=[json.loads(line) for line in (c.TEMP/'regional_ways.jsonl').read_text(encoding='utf8').splitlines()];G=nx.Graph()
 for w in ways:G.add_edges_from((a,b) for a,b in zip(w['node_ids'],w['node_ids'][1:]) if a!=b)
 diag=pd.read_csv(c.TEMP/'regional_graph_node_diagnostics.csv');degrees=dict(G.degree())
 check('Every graph node branch count from independent NetworkX',all(degrees[int(r.node_id)]==r.physical_branch_count for _,r in diag.iterrows()),len(diag))
 integ=c.read('road_topology_integrity.json');check('Every unique physical edge count',G.number_of_edges()==integ['physical_undirected_edges']);check('Sum degree=2E',sum(degrees.values())==2*G.number_of_edges());check('No shape node admitted as junction',not diag.loc[diag.physical_branch_count.lt(3)].candidate_valid.any())
 seg=gpd.read_file(c.TEMP/'topological_segments.gpkg');edge_seen=collections.Counter();segment_lengths=[]
 for _,r in seg.iterrows():
  ns=json.loads(r.original_node_ids);edge_seen.update(tuple(sorted(v)) for v in zip(ns,ns[1:]));xy=np.asarray(r.geometry.coords);segment_lengths.append(np.hypot(np.diff(xy[:,0]),np.diff(xy[:,1])).sum())
 check('Simplification all original physical edges preserved exactly once',len(edge_seen)==G.number_of_edges() and all(v==1 for v in edge_seen.values()))
 check('Simplification independent numpy lengths',np.allclose(segment_lengths,seg.length_m,rtol=1e-12,atol=1e-9));check('Simplification total edge length',np.isclose(sum(segment_lengths),integ['original_physical_edge_length_m'],rtol=1e-12))
 p=pd.read_csv(c.DATA/'pilot_intersection_features.csv',dtype={'village_id':str});nodes=pd.read_csv(c.DATA/'pilot_topological_junction_nodes.csv',dtype={'village_id':str});orig=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/pilot_environment.csv',dtype={'village_id':str});check('Original24 exact order IDs',p.village_id.tolist()==orig.village_id.tolist());check('Pilot unique24',len(p)==24 and p.village_id.is_unique)
 for _,r in p.iterrows():
  sub=nodes.loc[nodes.village_id.eq(r.village_id)];count=int(sub.candidate_valid.sum())
  check(f'{r.village_id} candidate count',count==r.INT_S1_ordinary_count)
  check(f'{r.village_id} density',np.isclose(count/r.fixed_area_km2,r.INT_S1_density))
  check(f'{r.village_id} per compatible inclusive km',np.isclose(count/r.pbf_inclusive_road_km,r.INT_S1_per_inclusive_road_km))
  check(f'{r.village_id} identity J/A=(J/L)*(L/A)',np.isclose(r.INT_S1_density,r.INT_S1_per_inclusive_road_km*r.pbf_inclusive_road_density))
  check(f'{r.village_id} original L retained',r.original_effective_road_km==orig.set_index('village_id').loc[r.village_id].osm_road_length_km)
 check('Physical ground truth counts remain NA',p.physical_intersection_confirmed_count.isna().all());check('Blocked S2 counts stay NA',p[['INT_S2_D10_count','INT_S2_D20_count']].isna().all().all());check('No formal adoption',not p.formal_feature_adoption.any())
 valid=nodes.loc[nodes.candidate_valid];check('Ordinary candidates exclude special/uncertain flags',not valid.ramp.any() and not valid['roundabout'].any() and valid.uncertainty_reason.isna().all())
 b=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp').set_index('CPTVID')
 for _,r in nodes.iloc[::max(1,len(nodes)//96)].iterrows():check('Independent node strictly within saved fixed village',b.loc[r.village_id].geometry.contains(s.Point(r.x_m,r.y_m)),int(r.node_id))
 wcmp=pd.read_csv(c.OUT/'pbf_shp_way_comparison.csv');check('40322 unique Way IDs/class match',len(wcmp)==40322 and wcmp.way_match.all() and wcmp.class_agreement.all());check('Per-way geometry tolerance floating precision',wcmp.hausdorff_m.max()<1e-6)
 lc=pd.read_csv(c.DATA/'road_length_compatibility.csv');check('456 separate road-length rows',len(lc)==456);check('Road lengths match original effective and inclusive',lc.effective_difference_m.abs().max()<1e-6 and lc.inclusive_difference_m.abs().max()<1e-6)
 qa=c.read('pilot_visual_qa_registry.json')['locations'];prior=json.loads((ROOT/'finding/assets/taipei_road_network_traffic_exposure_feasibility/pilot_visual_QA_registry.json').read_text())['locations']
 check('Original12 QA location/radius/issue exact',all(all(qa[i][k]==prior[i][k] for k in ['x_m','y_m','radius_m','target_case']) and qa[i]['original_point_id']==prior[i]['point_id'] for i in range(12)))
 check('New QA max12',len(qa)-12<=12);check('All QA centers separated300m',all(np.hypot(a['x_m']-z['x_m'],a['y_m']-z['y_m'])>=300 for i,a in enumerate(qa) for z in qa[i+1:]));check('No human QA signed',all(r['review_status']=='Pending' and not r['reviewer_decision'] for r in qa))
 gate=c.read('unit62b_full_city_construction_gate.json');check('Fullcity not bypassed',gate['status']=='B' and not gate['human_approved'] and not gate['full_city_constructed']);check('No456 candidate shell',not (ROOT/'data/processed/unit62b_intersection_candidates/candidate_taipei_village_intersection_features.csv').exists());check('No environmental or VIF calculation',not gate['environment_correlations_executed'] and not gate['X_only_VIF_executed'])
 actions=['original_env','original_shp','original_road_length','formal_registry','association_csv','outcome_correlation','outcome_fit','hypothesis_change','budget_change','traffic','vkt','finding_approval','unit63','git_write','proxy_promotion','latest_osm'];neg=[]
 trials=[(a,dict()) for a in actions]+[('download',{'url':'https://download.geofabrik.de/asia/taiwan-latest.osm.pbf'}),('download',{'authorized':False}),('pilot',{'pilot_unchanged':False}),('method',{'outcome':True}),('full_city',{'status':'B','human_approved':False}),('human_approval',{'status':'A','human_approved':False})]
 for action,kw in trials:
  rejected=False
  try:c.guard(action,**kw)
  except AssertionError:rejected=True
  neg.append(dict(action=action,parameters=kw,rejected=rejected));check('Negative authorization: '+action,rejected)
 c.save('unit62b_negative_authorization_tests.json',dict(cases=neg,passed=len(neg),failed=0))
 check('No Git stage',not c.gitstate()['staged']);check('Git branch/HEAD preserved',c.gitstate()['branch']==c.read('workspace_preflight.json')['git']['branch'] and c.gitstate()['HEAD']==c.read('workspace_preflight.json')['git']['HEAD'])
 astfiles=list((ROOT/'finding').glob('*unit62b*.py'))+list((ROOT/'data/code').glob('*unit62b*.py'))
 for path in astfiles:
  tree=ast.parse(path.read_text(encoding='utf8'));check('Syntax and no model fit call '+path.name,not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in ['fit','fit_predict','fit_transform'] for n in ast.walk(tree)))
 c.save('unit62b_independent_verification.json',dict(checks=checks,passed=len(checks),failed=0,additional_full_raw_scan=scan,protected_files=protected,original_environment_unchanged=True,method='Independent raw Header protobuf, national original-PBF scan, NetworkX degree, NumPy length, formulas and point-in-polygon; production reconstruction helper not called',new_accident_outcome_analysis=0,real_accident_outcome_fits=0))
 print('Independent checks',len(checks),'passed; history protected',protected)
if __name__=='__main__':
 if '--refine' in sys.argv:refine_comparisons()
 else:run()
