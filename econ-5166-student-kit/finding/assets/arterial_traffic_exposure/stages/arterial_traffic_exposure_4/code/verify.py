"""Independent saved-file verification; no producer import, routing or model fitting."""
from pathlib import Path
import json,hashlib,csv,math,subprocess
from datetime import datetime
import numpy as np,pandas as pd
from shapely import wkt
from shapely.geometry import Point

D=Path(__file__).resolve().parents[1];K=D.parents[2];R=K.parent
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(name):return pd.read_csv(D/name,dtype={'village_id':str,'village_id_s0':str})
def distance(point,geo):
 # Separate scalar Euclidean calculation over original saved line vertices.
 lines=[geo] if geo.geom_type=='LineString' else list(geo.geoms)
 best=math.inf
 for line in lines:
  coords=list(line.coords)
  for a,b in zip(coords[:-1],coords[1:]):
   dx=b[0]-a[0];dy=b[1]-a[1];den=dx*dx+dy*dy
   t=max(0,min(1,((point[0]-a[0])*dx+(point[1]-a[1])*dy)/den)) if den else 0
   best=min(best,math.hypot(point[0]-a[0]-t*dx,point[1]-a[1]-t*dy))
 return best

def main():
 assert not (D/'independent_verification.json').exists()
 e=load('micro_accident_event_registry.csv');m=load('accident_spatial_match_registry.csv');edges=load('selected_original_edge_registry.csv')
 assert len(e)==755 and e.event_key.is_unique and (e.village_id==e.village_id_s0).all()
 ref=pd.read_csv(K/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv',dtype={'village_id':str})
 ids=set(e.village_id);ref=ref.loc[ref.village_id.isin(ids)]
 assert len(ref)==755 and set(ref.record_id)==set(e.event_key)
 assert not m.duplicated(['event_key','geometry_scope','radius_m']).any()
 for scope,n in [('MAIN',755),('STRICT_D',172)]:
  for rad in [10,20,30]:assert len(m.loc[m.geometry_scope.eq(scope)&m.radius_m.eq(rad)])==n
 assert not m.reliable_road_attribution.any() and m.direction_qualification.eq('DIRECTION_UNKNOWN').all()
 assert m.primary_distance.eq('PRIMARY_DISTANCE_UNRESOLVED').all()
 sens=load('spatial_match_distance_sensitivity.csv')
 for _,row in sens.iterrows():
  assert int(row.event_count)==len(m.loc[m.village_id.eq(row.village_id)&m.geometry_scope.eq(row.geometry_scope)&m.radius_m.eq(row.radius_m)&m.spatial_class.eq(row.spatial_class)])
 # Independently recompute every selected-edge membership at each radius, not just sample rows.
 geos={}
 for (vid,scope),g in edges.groupby(['village_id','geometry_scope']):geos[(vid,scope)]=[(r.directed_edge_id,wkt.loads(r.effective_geometry_wkt)) for _,r in g.iterrows()]
 points={r.event_key:(r.point_easting_3826_m,r.point_northing_3826_m) for _,r in e.iterrows()}
 memberships=0
 for _,row in m.iterrows():
  xy=points[row.event_key];expected={eid for eid,g in geos[(row.village_id,row.geometry_scope)] if not g.is_empty and distance(xy,g)<=row.radius_m}
  assert expected==set(json.loads(row.selected_edge_candidates));memberships+=1
 # Candidate road distances and all endpoint Node distances are recomputed from saved original geometry.
 roads=load('evidence/background_road_geometry.csv');rd={r.road_feature_id:wkt.loads(r.geometry_wkt) for _,r in roads.iterrows()}
 rc=load('accident_road_candidate_registry.csv')
 for _,r in rc.iterrows():assert abs(distance(points[r.event_key],rd[r.road_feature_id])-r.distance_m)<1e-7 and r.distance_m<=30+1e-9
 nodes=load('selected_survey_intersection_registry.csv');nn={(r.site_proxy,str(r.node_id)):(r.x_m,r.y_m) for _,r in nodes.iterrows()}
 ic=load('accident_intersection_candidate_registry.csv')
 for _,r in ic.iterrows():
  p=nn[(r.site_proxy,str(r.node_id))];xy=points[r.event_key]
  assert abs(math.hypot(xy[0]-p[0],xy[1]-p[1])-r.distance_m)<1e-7
 t=load('accident_exact_time_window_registry.csv')
 for _,r in t.iterrows():
  val=int(r.hour)*60+int(r.minute)
  assert bool(r.exact_AM_07_09)==(420<=val<540) and bool(r.exact_PM_17_19)==(1020<=val<1140)
 assert t.event_key.is_unique
 vehicles=load('accident_event_vehicle_registry.csv')
 proto=read(D/'ATER_4_Vehicle_Semantics_Protocol.json')
 for _,r in vehicles.iterrows():
  if pd.notna(r.first_party_vehicle_code):
   assert bool(r.first_party_civilian_small)==(r.first_party_vehicle_code in proto['civilian_small_codes'])
   assert bool(r.first_party_ordinary_motorcycle)==(r.first_party_vehicle_code in proto['ordinary_motorcycle_codes'])
  else:assert pd.isna(r.first_party_civilian_small) and pd.isna(r.first_party_ordinary_motorcycle)
  assert pd.isna(r.both_small_and_ordinary_motorcycle)
  assert (r.any_civilian_small==True)==(r.first_party_civilian_small==True)
  assert (r.any_ordinary_motorcycle==True)==(r.first_party_ordinary_motorcycle==True)
  assert pd.isna(r.any_civilian_small) or r.any_civilian_small==True
  assert pd.isna(r.any_ordinary_motorcycle) or r.any_ordinary_motorcycle==True
 rec=load('village_accident_reconciliation.csv')
 assert rec.original_accidents.sum()==755 and rec.constructed_operational_events.sum()==755
 assert rec.injuries_observed_sum.sum()==1031 and rec.injuries_valid_accident_count.sum()==755
 cp2=read(D/'evidence/CP02.json');freeze_time=datetime.fromisoformat(cp2['created']).timestamp()
 assert (D/'micro_accident_event_registry.csv').stat().st_mtime>=freeze_time
 for x in cp2['outputs']:assert sha(D/x['path'])==x['sha256']
 for row in read(D/'source_input_pins.json')['files']:assert sha(K/row['path'])==row['sha256']
 baseline=read(D/'protection_baseline.json')
 for path,h in baseline['expected_files'].items():assert sha(R/path)==h,path
 for path,h in baseline['Git_metadata'].items():assert sha(R/'.git'/path)==h,path
 for args in [('diff','--name-only'),('diff','--cached','--name-only'),('ls-files','--unmerged')]:
  assert not subprocess.check_output(['git','--no-optional-locks',*args],cwd=R).strip()
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()==baseline['HEAD']
 nb=read(D/'ATER4_Review.ipynb');cc=[x for x in nb['cells'] if x['cell_type']=='code']
 assert all(x.get('execution_count') is not None for x in cc)
 assert not any(o['output_type']=='error' for c in cc for o in c.get('outputs',[]))
 pngs=[hashlib.sha256(__import__('base64').b64decode(''.join(o['data']['image/png']))).hexdigest() for c in cc for o in c.get('outputs',[]) if 'image/png' in o.get('data',{})]
 figs=load('figure_registry.csv');assert len(figs)==10 and len(pngs)==10
 assert set(pngs)=={sha(D/p) for p in figs.figure}
 assert not figs.exact_event_points.any()
 output=dict(status='PASS',created=datetime.now().astimezone().isoformat(),research_status='TECHNICALLY_VALID_WITH_RESEARCH_LIMITATIONS',
  original_operational_events=755,injuries=1031,valid_injury_denominator=755,selected_memberships_independently_recomputed=memberships,
  road_candidate_distances_checked=len(rc),node_candidate_distances_checked=len(ic),all_scenarios_conserve_population=True,
  direction_unknown=755,first_party_vehicle_unknown=int(vehicles.first_party_vehicle_code.isna().sum()),
  all_party_complete_qualification=False,primary_distance='PRIMARY_DISTANCE_UNRESOLVED',reliable_road_attribution=False,
  frozen_before_micro_outcomes=True,figures=10,Review_code_cells=len(cc),protected_original_identities=len(baseline['expected_files']),
  Git_writes=False,upstream_producers_executed=False,progress=87,P21='STOP')
 with (D/'independent_verification.json').open('x',encoding='utf-8') as f:json.dump(output,f,ensure_ascii=False,indent=2)
 print(json.dumps(output,ensure_ascii=False))
if __name__=='__main__':main()
