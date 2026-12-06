"""Independent completeness correction only; sealed ATER-4/5 are never changed.
Three near-30m candidates were omitted by an inscribed polygon buffer prefilter.
The corrected complete candidate ledger is a local HOLD addendum. All 2,781
saved exclusive classifications must independently agree or this audit stops.
"""
from common6 import *
from shapely import wkt
from shapely.geometry import Point
import shapely,shutil

def component_count(geos):
 # Independent graph of touching candidate geometries, not producer union grouping.
 parent=list(range(len(geos)))
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 for a in range(len(geos)):
  for b in range(a):
   if geos[a].distance(geos[b])<1e-7:parent[root(a)]=root(b)
 return len({root(i) for i in range(len(geos))})

def main():
 out=D/'evidence/spatial_candidate_completeness';assert not (out/'verification.json').exists();out.mkdir(parents=True,exist_ok=True)
 e=load(E4/'micro_accident_event_registry.csv');m=load(E4/'accident_spatial_match_registry.csv')
 rc=load(E4/'accident_road_candidate_registry.csv');roads=load(E4/'evidence/background_road_geometry.csv')
 nodes=load(E4/'selected_survey_intersection_registry.csv');obs=load(E4/'accepted_role_traffic_scope_registry.csv')
 edge=load(E4/'selected_original_edge_registry.csv')
 geos=np.array([wkt.loads(x) for x in roads.geometry_wkt],dtype=object)
 points={r.event_key:Point(r.point_easting_3826_m,r.point_northing_3826_m) for _,r in e.iterrows()};events=e.set_index('event_key')
 extra=[];checks=[];complete_groups={}
 for (key,scope),mm in m.groupby(['event_key','geometry_scope']):
  dist=shapely.distance(geos,points[key]);ix=np.flatnonzero(dist<=30);full=roads.iloc[ix].copy();full['distance_m']=dist[ix]
  original=rc.loc[rc.event_key.eq(key)&rc.geometry_scope.eq(scope)]
  assert set(original.road_feature_id)<=set(full.road_feature_id)
  vid=mm.village_id.iloc[0]
  for _,r in full.loc[~full.road_feature_id.isin(original.road_feature_id)].iterrows():
   extra.append(dict(event_key=key,village_id=vid,geometry_scope=scope,road_feature_id=r.road_feature_id,road_family=r.road_family,
    osm_way_id=r.osm_id,distance_m=r.distance_m,grade_uncertain=r.grade_uncertain))
  complete_groups[(key,scope)]=full
 for _,row in m.iterrows():
  key,scope,vid,rad=row.event_key,row.geometry_scope,row.village_id,row.radius_m;p=points[key]
  full=complete_groups[(key,scope)];cc=full.loc[full.distance_m.le(rad)]
  oo=obs.loc[obs.village_id.eq(vid)]
  if scope=='STRICT_D':oo=oo.loc[oo.effective_length_m.ge(200)]
  ends=set(oo.upstream_site)|set(oo.downstream_site);nn=nodes.loc[nodes.site_proxy.isin(ends)]
  ds=np.hypot(nn.x_m-p.x,nn.y_m-p.y);sites=set(nn.loc[ds.le(rad),'site_proxy'])
  selected=json.loads(row.selected_edge_candidates)
  fams=set(cc.road_family)
  if selected:fams|=set(oo.road_family)
  parallel=any(component_count([wkt.loads(x) for x in g.geometry_wkt])>1 for _,g in cc.groupby('road_family'))
  shape=events.loc[key,'road_shape_code'];grade=bool(cc.grade_uncertain.any()) or (pd.notna(shape) and int(shape) in [6,7,8,9,10])
  shared=bool(edge.loc[edge.village_id.eq(vid)&edge.geometry_scope.eq(scope)&edge.directed_edge_id.isin(selected),'shared_boundary_m'].gt(0).any())
  ambiguous=len(sites)>1 or grade or parallel or shared or (len(fams)>1 and len(sites)!=1)
  if ambiguous:classification='AMBIGUOUS'
  elif len(sites)==1:classification='SELECTED_SURVEY_INTERSECTION'
  elif selected:classification='SELECTED_SEGMENT_NON_ENDPOINT'
  elif len(fams)==1 and not next(iter(fams)).startswith('UNNAMED'):classification='OTHER_ROAD_CANDIDATE'
  elif len(fams):classification='OUTSIDE_SELECTED_SCOPE'
  else:classification='UNMATCHED'
  assert classification==row.spatial_class,('Saved class differs under complete original candidates; stop',scope,rad)
  checks.append(dict(event_key=key,village_id=vid,geometry_scope=scope,radius_m=rad,original_spatial_class=row.spatial_class,
   independently_verified_complete_candidate_class=classification,unchanged=True,privacy='HOLD_EVENT_LEVEL'))
 assert len(extra)==3 and all(29.97<r['distance_m']<30 for r in extra)
 table(out/'omitted_near_30m_candidates.csv',extra)
 table(out/'accident_road_candidate_registry.complete.csv',pd.concat([rc,pd.DataFrame(extra)],ignore_index=True))
 table(out/'exclusive_classification_independent_audit.csv',checks)
 save(out/'verification.json',dict(status='PASS',created=now(),original_candidate_table_sha256=sha(E4/'accident_road_candidate_registry.csv'),
  original_rows=len(rc),supplemental_rows=3,complete_rows=len(rc)+3,complete_candidate_sets=len(complete_groups),
  independent_classifications=len(checks),changed_exclusive_classes=0,source4_5_seals_unchanged=True,
  reason='Inscribed polygon buffer prefilter omitted three candidates near30m; exact all-line distance audit supplements them. All affected rows were and remain AMBIGUOUS. No threshold, result count, selected case or source changed.',
  canonical_full_candidate_reading='Read complete.csv with this provenance, not the sealed initial candidate table alone',privacy='HOLD_EVENT_LEVEL'))
 p=D/'ATER_6_Integrated_Research_Report.md';prior=D/'evidence/earlier_attempts/integrated_before_spatial_completeness_addendum.md';prior.parent.mkdir(parents=True,exist_ok=True);assert not prior.exists();shutil.copyfile(p,prior)
 with p.open('a',encoding='utf-8') as f:f.write('''

## 最終技術補充：30m候選完整性

ATER6獨立對所有背景原線逐一計距，發現原ATER4索引的近似圓形buffer預篩漏了3筆距離29.978–29.997m候選；原8,336筆候選原表／seal保持，新增完整8,339筆清冊與3筆差異在evidence/spatial_candidate_completeness（事件層HOLD）。以完全候選集合及另一套連通檢核獨立核對全部2,781分類，全部不變；3筆受影響事件原本及補充後皆AMBIGUOUS。所有事故件數、A78分解、B、C1、D結論與10/20/30規格均不改。

原ATER4／5封存不覆寫；**最後完整道路候選必須連同本補充讀取**。這是技術候選完整性更正，不是新事故／道路擴樣或事後換距離。原整合報告未補充版本亦保存在本輪history。最終驗證核對原表的全部列與新3列，沒有刪觀測或改原expected。
''')
 print('Complete8339 candidate rows; all2781 exclusive classifications independently unchanged; original4/5 seals preserved')
if __name__=='__main__':main()
