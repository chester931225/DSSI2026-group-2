"""Independent synthesis and full spatial-candidate completeness audit.
No fitting, source processing producer or matching producer is executed.
"""
from pathlib import Path
from datetime import datetime
import json,hashlib,base64,math,subprocess
import pandas as pd,numpy as np
import shapely
from shapely import wkt
from shapely.geometry import Point

D=Path(__file__).resolve().parents[1];K=D.parents[2];R=K.parent
E4=K/'data/temp/arterial_traffic_exposure_4';E5=K/'data/temp/arterial_traffic_exposure_5'
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(p):return pd.read_csv(p,dtype={'village_id':str,'village_a':str,'village_b':str,'node_id':str})
def main():
 assert not (D/'independent_verification.json').exists()
 sealed_count=0
 for root in [E4,E5]:
  assert read(root/'independent_verification.json')['status']=='PASS'
  for row in read(root/'output_manifest.json')['files']:
   assert sha(root/row['relative_path'])==row['sha256'];sealed_count+=1
 for r in read(D/'source_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 for r in read(D/'evidence/figure_input_pins.json')['files']:assert sha(K/r['path'])==r['sha256']
 city=load(D/'macro_village_background_456.csv');seven=load(D/'final_seven_case_summary.csv');sh=load(D/'original_shilin_case_preservation_registry.csv')
 assert len(city)==456 and city.village_id.is_unique and city.district_name.nunique()==12
 assert [city.observed_accident_count.sum(),city.injuries_observed_sum.sum(),city.injuries_valid_accident_count.sum()]==[44212,58663,44211]
 assert len(seven)==7 and seven.observed_accident_count.sum()==755
 assert len(sh)==4 and not sh.updated_114.any() and not sh.traffic_Q1.any() and not set(sh.village_id)&set(seven.village_id)
 assert dict(zip(sh.village_name,sh.observed_accidents))=={'名山里':112,'天和里':19,'新安里':29,'翠山里':6}
 assert sh.loc[sh.pair.eq('B'),'evidence_qualification'].eq('MIXED_EVIDENCE').all()
 original_model=load(K/'finding/assets/taipei_road_network_geographic_case_studies/chapter7_case_existing_model_comparison.csv')
 for _,r in sh.iterrows():
  o=original_model.loc[original_model.village_id.eq(r.village_id)&original_model.model_id.eq('C7B-Y1-JF')].iloc[0]
  assert abs(r.saved_conditional_mean-o.fitted_mean)<1e-9 and r.observed_accidents==o.observed
 refs=[('original_burden_effects.csv','taipei_road_network_structure_accident_burden/chapter7_burden_effect_registry.csv'),
  ('original_location_effects.csv','taipei_intersection_nonintersection_accident_burden/chapter7_location_count_effect_registry.csv'),
  ('original_temporal_effects.csv','taipei_temporal_accident_burden/chapter7_temporal_count_effect_registry.csv'),
  ('original_joint_time_location_effects.csv','taipei_joint_spatiotemporal_accident_burden/chapter7_joint_count_effect_registry.csv')]
 for local,source in refs:
  assert (D/local).read_bytes()==(K/'finding/assets'/source).read_bytes()
  df=load(D/local)
  for col in ['formal_SE','SE','CI_low','CI_high','p_value']:
   if col in df:assert df[col].isna().all()
 inference=load(D/'original_temporal_inference_qualification.csv');assert not inference.formal_qualified.any()
 f=load(D/'integrated_research_evidence_registry.csv');assert len(f)==10 and f.evidence_id.is_unique
 assert f.formal_SE.isna().all() and f.formal_CI.isna().all() and f.formal_p.isna().all() and not f.causal_claim.any()
 assert len(load(D/'research_question_answer_registry.csv'))==20
 assert len(load(D/'cross_case_research_question_matrix.csv'))==4
 # Independent all-source geometric completeness, using scalar saved points against every background line,
 # rather than the producer's local spatial index query. No alternative spec is selected.
 e=load(E4/'micro_accident_event_registry.csv');m=load(E4/'accident_spatial_match_registry.csv')
 rc_original=load(E4/'accident_road_candidate_registry.csv')
 correction=D/'evidence/spatial_candidate_completeness'
 assert read(correction/'verification.json')['status']=='PASS'
 rc=load(correction/'accident_road_candidate_registry.complete.csv')
 pd.testing.assert_frame_equal(rc.iloc[:len(rc_original)].reset_index(drop=True),rc_original)
 assert len(rc)==len(rc_original)+3
 roads=load(E4/'evidence/background_road_geometry.csv')
 geometry=np.array([wkt.loads(x) for x in roads.geometry_wkt],dtype=object)
 points={r.event_key:Point(r.point_easting_3826_m,r.point_northing_3826_m) for _,r in e.iterrows()}
 gcount=0
 for (key,scope),rows in m.groupby(['event_key','geometry_scope']):
  dist=shapely.distance(geometry,points[key]);expected=set(roads.loc[dist<=30,'road_feature_id'])
  actual=set(rc.loc[rc.event_key.eq(key)&rc.geometry_scope.eq(scope),'road_feature_id'])
  assert actual==expected,('Incomplete original SHP candidate set',scope)
  gcount+=1
 # Node candidate completeness uses all exact original accepted sites, not the first/closest Node.
 nodes=load(E4/'selected_survey_intersection_registry.csv');obs=load(E4/'accepted_role_traffic_scope_registry.csv')
 ic=load(E4/'accident_intersection_candidate_registry.csv')
 for (vid,scope),rows in m.groupby(['village_id','geometry_scope']):
  o=obs.loc[obs.village_id.eq(vid)]
  if scope=='STRICT_D':o=o.loc[o.effective_length_m.ge(200)]
  ns=nodes.loc[nodes.site_proxy.isin(set(o.upstream_site)|set(o.downstream_site))]
  for key in rows.event_key.unique():
   p=points[key];dist=np.hypot(ns.x_m-p.x,ns.y_m-p.y)
   expected=set(zip(ns.loc[dist.le(30),'site_proxy'],ns.loc[dist.le(30),'node_id']))
   rr=ic.loc[ic.event_key.eq(key)&ic.geometry_scope.eq(scope)]
   assert expected==set(zip(rr.site_proxy,rr.node_id))
 # Verify the interpretation was not upgraded from candidates to confirmed physical/directional accidents.
 assert not m.reliable_road_attribution.any() and m.direction_qualification.eq('DIRECTION_UNKNOWN').all()
 assert m.primary_distance.eq('PRIMARY_DISTANCE_UNRESOLVED').all()
 totals=load(E4/'spatial_sensitivity_city_case_totals.csv')
 assert totals.AMBIGUOUS.tolist()==[610,713,738]
 assert (totals.SELECTED_SURVEY_INTERSECTION+totals.SELECTED_SEGMENT_NON_ENDPOINT).tolist()==[33,10,1]
 report=(D/'ATER_6_Integrated_Research_Report.md').read_text('utf-8')
 for term in ['PRIMARY_DISTANCE_UNRESOLVED','Mixed Evidence','W14','76','條件式','不是官方唯一事故ID','不是控制','原空間與時間推論Orange']:assert term in report,term
 assert '事故數除以兩小時' not in report or '不' in report
 # Fixed source protection, including authorized navigation transition and student commit, remains intact.
 baseline=read(E4/'protection_baseline.json')
 for path,h in baseline['expected_files'].items():assert sha(R/path)==h,path
 for path,h in baseline['Git_metadata'].items():assert sha(R/'.git'/path)==h,path
 for args in [('diff','--name-only'),('diff','--cached','--name-only'),('ls-files','--unmerged')]:assert not subprocess.check_output(['git','--no-optional-locks',*args],cwd=R).strip()
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()==baseline['HEAD']
 nb=read(D/'ATER6_Review.ipynb');cc=[c for c in nb['cells'] if c['cell_type']=='code'];assert all(c.get('execution_count') is not None for c in cc)
 assert not any(o['output_type']=='error' for c in cc for o in c.get('outputs',[]))
 png=[hashlib.sha256(base64.b64decode(''.join(o['data']['image/png']))).hexdigest() for c in cc for o in c.get('outputs',[]) if 'image/png' in o.get('data',{})]
 figs=load(D/'final_figure_registry.csv');assert len(figs)==22 and len(png)==22 and not figs.exact_event_points.any()
 assert set(png)=={sha(D/p) for p in figs.figure}
 # Original point-based Shilin posters are intentionally absent from the executed Review.
 assert not any('Poster-Pair-' in ''.join(c.get('source',[])) for c in nb['cells'])
 result=dict(status='PASS',created=datetime.now().astimezone().isoformat(),research_status='TECHNICALLY_VALID_WITH_RESEARCH_LIMITATIONS',
  original_macro_sample=456,accidents=44212,injuries=58663,valid_injury_denominator=44211,
  old_shilin_cases=4,new_traffic_cases=7,combined_as_single_traffic_sample=False,new_case_events=755,
  original_model_CSVs_byte_identical=len(refs),new_model_fits=0,new_tests=0,
  source4_5_sealed_members_unchanged=sealed_count,background_candidate_sets_independently_complete=gcount,
  all_endpoint_Node_candidate_sets_complete=True,corrected_complete_candidate_rows=len(rc),supplemental_near30m_candidates=3,exclusive_classes_changed=0,source_protection_count=len(baseline['expected_files']),
  figure_count=22,new_figures=int(figs.new_figure.sum()),reused_figures=int(figs.reused_original.sum()),Review_code_cells=len(cc),
  no_event_point_images_in_Review=True,findings=10,explicit_questions=20,primary_distance='PRIMARY_DISTANCE_UNRESOLVED',
  reliable_road_attribution_granted=False,spatial_temporal_inference='Orange / DIAGNOSTIC_ONLY',Git_writes=False,progress=87,P21='STOP')
 with (D/'independent_verification.json').open('x',encoding='utf-8') as out:json.dump(result,out,ensure_ascii=False,indent=2)
 print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
