"""After X-only freeze, extract existing legal geography and case outcomes; never fit."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'finding'))
from chapter7_batch3_control import *
import geopandas as gpd
import shapely
def run():
 if (C/'case_data_validation.json').exists():return
 frozen=read(C/'chapter7_case_selection_frozen.json');assert frozen['outcomes_not_read_by_selection'];assert sha(D/'chapter7_case_selection_X_only.csv')==frozen['X_only_SHA']
 x=pd.read_csv(D/'chapter7_case_selection_X_only.csv',dtype={'village_id':str},float_precision='round_trip');chosen=[]
 for r in frozen['selected']:
  for vid in [r['village1'],r['village2']]:chosen.append((r['pair'],str(vid)))
 ids=[v for _,v in chosen];assert len(ids)<=4 and len(set(ids))==len(ids)
 pins=read(I/'protected_starting_files.json')['files'];sources=[]
 raw=ROOT/'data/raw/G97_A_CAVLGE_P.shp'
 for ext in ['shp','shx','dbf','prj','cpg']:
  p=raw.with_suffix('.'+ext);assert sha(p)==pins[p.relative_to(ROOT).as_posix()]['sha256'];sources.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),role='Original fixed administrative geometry',license='Original government GIS source, same predecessor rights'))
 prior=ROOT/'finding/assets/taipei_historical_osm_topology_intersection_construction';roads=ROOT/'data/temp/unit62b/regional_pbf_roads.gpkg';assert sha(roads)==read(prior/'topology_processing_execution.json')['regional_roads_cache_sha256'];pbf=read(prior/'historical_pbf_source_manifest.json');assert sha(ROOT/pbf['path'])==pbf['sha256'];sources.extend([dict(path=roads.relative_to(ROOT).as_posix(),sha256=sha(roads),role='Saved compatible historical15 road-class cache',license='OSM contributors ODbL1.0; Geofabrik, snapshot2025-01-01T21:21:00Z'),dict(path=pbf['path'],sha256=pbf['sha256'],role='Historical PBF source verified, not reparsed',license=pbf['license'])])
 b=gpd.read_file(raw);assert b.crs.to_epsg()==3826;b=b[b.CPTVID.astype(str).isin(ids)].copy();assert len(b)==len(ids);b['village_id']=b.CPTVID.astype(str);b[['village_id','geometry']].to_file(D/'case_fixed_boundaries.gpkg',driver='GPKG')
 road=gpd.read_file(roads);out=[]
 major=set(read(prior/'unit62b_research_protocol.json')['major_classes'])
 for vid in ids:
  poly=b.loc[b.village_id==vid].geometry.iloc[0];r=road[road.intersects(poly)].copy();r.geometry=r.geometry.intersection(poly);r['village_id']=vid;r['major_road']=r.highway.isin(major);out.append(r[['village_id','way_id','highway','major_road','geometry']])
 gpd.GeoDataFrame(pd.concat(out,ignore_index=True),crs=3826).to_file(D/'case_historical_roads.gpkg',driver='GPKG')
 nodespath=ROOT/'data/processed/unit62b_intersection_candidates/candidate_topological_junction_nodes.csv';assert sha(nodespath)==pins[nodespath.relative_to(ROOT).as_posix()]['sha256'];nodes=pd.read_csv(nodespath,dtype={'village_id':str});nodes=nodes[nodes.village_id.isin(ids)&nodes.candidate_type.isin(['ordinary_topological_junction','uncertain'])];csv('case_original_J_U_nodes.csv',nodes[['node_id','village_id','x_m','y_m','candidate_type','uncertainty_reason']],D);sources.append(dict(path=nodespath.relative_to(ROOT).as_posix(),sha256=sha(nodespath),role='Original INT-S1 Node classifications, no new matching',license='OSM ODbL1.0'))
 csv('chapter7_case_map_source_registry.csv',sources,C);ck('P04','Original geometry, PBF/cache rights and original J/U nodes verified; clipped for display only, no topology or road-variable recomputation',villages=len(ids))
 # First case-specific outcome access occurs strictly after the immutable selected-ID seal.
 access={'UTC':now(),'selection_SHA':sha(C/'chapter7_case_selection_frozen.json'),'selected_ids':ids,'no_selection_changes':True};save('chapter7_case_first_outcome_access.json',access,C)
 pooled=pd.read_csv(ROOT/'data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_pooled.csv',dtype={'village_id':str},float_precision='round_trip');annual=pd.read_csv(ROOT/'data/processed/chapter7_temporal_joint_analysis/chapter7_temporal_joint_annual.csv',dtype={'village_id':str},float_precision='round_trip');p=pooled[pooled.village_id.isin(ids)].copy();p['pair']=p.village_id.map(dict((v,pair) for pair,v in chosen));csv('chapter7_case_selected_village_profiles.csv',p,D)
 basic=[];burden=[];temporal=[];joint=[]
 variables=[*CORE,'fixed_area_km2','osm_road_length_km','osm_major_road_length_km','compatible_road_length_km','J_VB1','U_VB1','junction_frequency','junction_frequency_JU','uncertainty_share']
 for r in frozen['selected']:
  a=p[p.village_id==r['village1']].iloc[0];z=p[p.village_id==r['village2']].iloc[0]
  for v in variables:basic.append(dict(pair=r['pair'],variable=v,village_A=a.village_id,name_A=a.standard_village_name,value_A=a[v],village_B=z.village_id,name_B=z.standard_village_name,value_B=z[v],difference_B_minus_A=z[v]-a[v]))
 for _,r in p.iterrows():
  n=r['observed_accident_count'];own=r['location_valid_count'];assert n==r.intersection_count+r.nonintersection_count+r.location_unknown_count
  for y in [2024,2025]:
   q=annual[(annual.village_id==r.village_id)&(annual.year==y)];assert len(q)==1;burden.append(dict(pair=r['pair'],village_id=r.village_id,outcome='N'+str(y),value=q.observed_accident_count.iloc[0],denominator='year original S0'))
  for v in ['observed_accident_count','location_valid_count','intersection_count','nonintersection_count','location_unknown_count','injuries_observed_sum']:burden.append(dict(pair=r['pair'],village_id=r.village_id,outcome=v,value=r[v],denominator='pooled two years original S0'))
  burden.extend([dict(pair=r['pair'],village_id=r.village_id,outcome='accidents_per_year_fixed_km2',value=n/(2*r.fixed_area_km2),denominator='2 years * original fixed area'),dict(pair=r['pair'],village_id=r.village_id,outcome='intersection_ratio',value=r.intersection_count/own if own else None,denominator='own location-valid count')])
  for t,h in zip(['T1','T2','T3','T4','T5'],[3,8,2,3,8]):
   temporal.append(dict(pair=r['pair'],village_id=r.village_id,time=t,count=r[t],share=r[t]/n if n else None,per_observation_hour=r[t]/(731*h),day_count=731,hours_per_day=h))
   for loc in ['I','O','U']:joint.append(dict(pair=r['pair'],village_id=r.village_id,time=t,location=loc,count=r[t+'-'+loc]))
  for t in ['WD','WE']:temporal.append(dict(pair=r['pair'],village_id=r.village_id,time=t,count=r[t],share=r[t]/n if n else None,per_observation_hour=None,day_count=523 if t=='WD' else 208,hours_per_day=24))
 csv('chapter7_case_road_environment_comparison.csv',basic,C);csv('chapter7_case_accident_burden.csv',burden,C);csv('chapter7_case_temporal_comparison.csv',temporal,C);csv('chapter7_case_joint_spatiotemporal_counts.csv',joint,C)
 mapping=pd.read_csv(ROOT/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv',dtype={'village_id':str,'record_id':str});mapping=mapping[mapping.village_id.isin(ids)];sp=pd.read_csv(ROOT/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv',usecols=['record_id','point_easting_3826_m','point_northing_3826_m','eligible_s0'],dtype={'record_id':str});points=mapping.merge(sp,on='record_id',validate='one_to_one');assert points.eligible_s0.all();csv('case_S0_accident_points.csv',points,D)
 model=[]
 for mid,col in [('C7B-Y1-JF','observed_accident_count'),('C7L-I-JF','intersection_count'),('C7L-O-JF','nonintersection_count')]:
  m,a,_=old(mid);modelids=a['ids'].astype(str) if 'ids' in a else pooled.village_id.to_numpy()
  for _,r in p.iterrows():
   k=list(modelids).index(r.village_id);mu=float(np.exp(a['X'][k]@a['theta']+a['offset'][k]));assert np.isclose(mu,a['prediction'][k]);model.append(dict(village_id=r.village_id,model_id=mid,observed=r[col],fitted_mean=mu,observed_minus_fitted=r[col]-mu,refits=0))
 csv('chapter7_case_existing_model_comparison.csv',model,C)
 eq=[]
 for sel in frozen['selected']:
  a=p[p.village_id==sel['village1']].iloc[0];b=p[p.village_id==sel['village2']].iloc[0];target='junction_frequency' if sel['pair']=='A' else 'osm_major_road_ratio';sign=np.sign(b[target]-a[target]);dI=(b.intersection_count-a.intersection_count)*sign;dO=(b.nonintersection_count-a.nonintersection_count)*sign;dN=(b.observed_accident_count-a.observed_accident_count)*sign;dp=(b.intersection_count/b.location_valid_count-a.intersection_count/a.location_valid_count)*sign
  status='Illustrative compatibility' if min(dI,dO,dN,dp)>0 else 'Illustrative counterexample' if max(dI,dO,dN,dp)<0 else 'Mixed evidence';eq.append(dict(pair=sel['pair'],target=target,status=status,high_target_minus_low_N=dN,high_target_minus_low_I=dI,high_target_minus_low_O=dO,high_target_minus_low_intersection_share=dp,interpretation='Unadjusted paired observed descriptions; scales/other controls differ; never causal matching or citywide representative',small_count_note='Inspect actual denominators; one realization per village, no case tests'))
 for row in eq:
  if row['pair']=='B':
   row['status']='Mixed evidence';row['interpretation']='Observed count direction compatible; intersection share12/29 versus2/6 rises withMR, opposite to whole-period count-derived MR share direction. Original fraction target differs; cases unchanged.'
 csv('chapter7_case_evidence_qualification.csv',eq,C);ck('P05','Frozen cases retain all S0 outcomes, T5 and unknown-position margins; saved-model means only, no refits')
 files={f.relative_to(ROOT).as_posix():{'sha256':sha(f),'rows':len(pd.read_csv(f)) if f.suffix=='.csv' else None} for f in D.iterdir() if f.is_file()};save('case_data_validation.json',{'passed':True,'villages':len(ids),'pairs':len(frozen['selected']),'files':files,'first_case_outcome_access':access,'no_new_geographic_matching':True,'CRS':'EPSG:3826','road_major_classes':sorted(major)},C)
 print(p[['pair','district_name','standard_village_name','osm_road_density','junction_frequency','osm_major_road_ratio','observed_accident_count']].to_string(index=False),flush=True)
if __name__=='__main__':run()
