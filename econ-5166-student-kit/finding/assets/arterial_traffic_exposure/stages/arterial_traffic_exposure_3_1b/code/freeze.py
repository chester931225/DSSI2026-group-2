"""Freeze finite coverage audit before computing distribution/gap results."""
from common import *

def main():
 assert not (O/'assessment_protocol.json').exists()
 assert git('branch','--show-current').decode().strip()=='main' and git('rev-parse','HEAD').decode().strip()==HEAD
 assert not git('status','--porcelain=v1','--untracked-files=normal').strip()
 prior=localrows(K/'data/temp/ater_3_1a_incremental_archival/selected_archive_allowlist.csv');expect={r['archive_relative_path']:r for r in prior}
 target='econ-5166-student-kit/finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1'
 tree=git('ls-tree','-r','-z','HEAD','--',target);actual={}
 for block in tree.split(b'\0'):
  if not block:continue
  info,path=block.split(b'\t',1);actual[path.decode()]=info.decode().split()[2]
 assert set(actual)==set(expect) and len(actual)==72
 for path,r in expect.items():assert actual[path]==r['expected_git_blob_oid'] and sha(R/path)==r['local_archive_sha256']
 changed=set(git('diff-tree','--no-commit-id','--name-only','-r','HEAD').decode().splitlines());assert changed==set(expect)
 save('git_preflight.json',{'created':NOW,'branch':'main','HEAD':HEAD,'actual_commit_subset_blob_matches':72,'changed_paths_exact_allowlist':True,'working_diff':'','staged_diff':'',
  'remote_main_observed':HEAD,'push_status':'VERIFIED_READ_ONLY_LS_REMOTE','remote_query':'git ls-remote --refs origin refs/heads/main; approved network retry after sandbox proxy failure; no fetch/pull','P21':'STOP','progress':87})
 save('assessment_protocol.json',{'task':'ATER-3.1B','created':NOW,'frozen_before_distribution_results':True,'outcome_blind':True,'population':456,'original_candidates':104,'remaining':352,
  'accepted_network':{'corridors':20,'logical_directed_pairs':99,'small_pairs':95,'motorcycle_pairs':95,'Base6_positive':218,'Q_definitions':'Immutable prior Q1-Q7'},
  'features':FEATURES,'environment_snapshot':'Original pooled2024-25 B1 and fixed2025-01-01 B3/topology; not same-day traffic exposure',
  'summary':'Village equal weight. N/missing, mean/median/sampleSD ddof1, min/max, linear quantiles0.10,0.25,0.75,0.90. No tests, CI, regressions or clusters.',
  'SMD':'Primary104 minus352 divided by sqrt((sampleVariance104+sampleVariance352)/2); secondary104-vs456/352-vs456 overlap explicitly labelled. Zero or missing SD denominator=>NA, no threshold-based qualification.',
  'quintiles':'Four full456 finite-value linear quantiles(.2,.4,.6,.8), lowest bin with x<=cut; retain all5 labelled intervals including structural empty duplicate-cut bins. Equal values never split. Zero and missing separately counted. No forced equal groups.',
  'environment_gaps':'Candidate observed-range gaps, empty population-nonempty quintile bins and candidate coverage rate vs104/456; no new eligibility cutoff or final-case rank.',
  'districts':'All12, with user priority6 explicitly named; do not label every priority district peripheral. Top3-by-candidate-count descriptive concentration is not official city-center boundary; retain7 prior named corridor cores.',
  'Q6':'Use all original40 scoped comparator rows and exact long metadata. Distinguish unordered village pairs, logical comparator pairs, unique inherited directed segments, scoped rows and versioned lineage representations. Membership unchanged. Check bothoriginal104 and two fractional IDs exclusion per scope.',
  'Q6_environment_similarity':'Per-feature signed/absolute difference standardized by full456 sampleSD, original shared quantile-bin identity, no composite score or matching claim.',
  'reinforcement':'Only existing catalogue/ranking/original-node/continuity/failure metadata. Exact site+full-name+year identity, existing detailed-ledger union. Proposed cost in unique site-years, no time guess or automatic cap spending. Distinct unreviewed endpoints are possibilities, never qualified routes.',
  'maps':'Render existing fixed boundary/previous candidate points only; no GIS reconstruction, intersections, new paths or geocoding.',
  'stop':'Diagnostics and optionsA-D only; no new road review/stations/XLSX parsing/route rebuilding/cases/Outcome/predictions/residuals/ATER3.2/Git or old file edits','P21':'STOP','progress':87})
 files=[]
 def pin(p,cols=None,expected=None,purpose='Existing metadata; no traffic/accident outcomes'):
  p=Path(p);digest=sha(p)
  if expected:assert digest==expected,'Registered hash mismatch: '+str(p)
  if p.suffix=='.csv':
   with p.open(encoding='utf-8-sig') as f:header=next(csv.reader(f))
   if cols is None:cols=header
   assert set(cols)<=set(header)
  else:cols=cols or ['Metadata/geometry only; no Outcome values']
  files.append({'relative_path':p.relative_to(K).as_posix(),'sha256':digest,'bytes':p.stat().st_size,'columns':cols,'purpose':purpose,'expected_origin':'Registered previous SHA verified' if expected else 'Exact existing file pinned before this diagnostic; original version preserved'})
 pin(K/'data/processed/taipei_dataset_b1_pooled.csv',['village_id','population_density','elderly_ratio'],'3b02fb7b338b59f2552972ccb98efa0d723e525826b301cdda021efa9ddd4e50','Pooled population environment only')
 pin(K/'data/processed/taipei_dataset_b3.csv',['village_id','district_name','standard_village_name','fixed_village_area_km2','osm_road_density','osm_major_road_ratio','osm_road_length_km','osm_major_road_length_km'],'36d6f42a86a54ba39552c611332c5185c89a3740e14f5e9e0268158ec8d9debe','Road environment only;6major classes unchanged')
 pin(K/'data/processed/chapter6_association/taipei_topology_supplementary_layer.csv',['village_id','compatible_road_length_km','osm_junction_nodes_per_road_km','J_VB1'],'7dfb13e8fcdf03d5383b79c1782602d8c907bfb46805b014cfcef1054b9f77b2','Original JF and ordinaryNode count only')
 pin(P/'village_traffic_eligibility_456.csv',['village_id','district_id','district_name','village_name','original_MR','original_Base6_positive','original_104','updated_positive_geometry_m','nonmicro_warning_gt10','qualified_road_families','qualified_logical_pairs','Q1','Q2','Q3','Q4','Q5','Q6','Q7'])
 for n in ['village_pair_source_dependency.csv','evidence/compatible_peer_comparison_scopes.csv','noninteger_native_source_review.csv','central_area_eligibility_summary.csv']:
  pin(P/n)
 pin(P/'village_segment_traffic_activity_long.csv',['village_id','segment_id','logical_pair_id','version','calendar_year','metric','window','road_family','direction','endpoint_date_regime','observation_id','upstream_source_id','downstream_source_id','upstream_source_SHA','downstream_source_SHA','endpoint_identity','original_directed_edge_ids','effective_length_m','requires_noninteger_source_review'])
 pin(P/'village_geometry_coverage_registry.csv',['village_id','version','metric','calendar_year','window','effective_line_union_m','inclusive_line_union_m','shared_boundary_line_m'])
 for n in ['cross_year_comparability_registry.csv','am_pm_comparability_registry.csv','vehicle_comparability_registry.csv']:pin(P/n)
 for n in ['road_inventory.csv','original_node_candidate_inventory.csv','catalogue_record_site_crosswalk.csv']:pin(A1/n)
 for n in ['corridor_candidate_inventory.csv','citywide_topology_continuity_screen.csv','citywide_topology_node_annotations.csv','corridor_pilot_selection.csv']:pin(A2/n)
 for n in ['corridor_candidate_ranking.csv','corridor_expansion_selection.csv']:pin(B/n)
 for n in ['central_corridor_candidate_inventory.csv','central_corridor_selection.csv','restriction_and_mode_validation.csv']:pin(C/n)
 pin(C/'central_corridor_failure_registry.csv',['directed_pair_id','segment_id','version','corridor','upstream_site','downstream_site','calendar_year','window','metric','category','reason','restriction_uncertainty'])
 pin(Q/'survey_station_inventory.csv',['station_key','calendar_year','category','physical_station_code','station_name_raw','saved_paths','dates','weekdays','raw_interval_lengths_minutes','basic_direction_labels','coordinate_label_evidence','survey_coordinates_status','printed_weekday_conflicts','downloaded_primary_files','failed_primary_files'])
 pin(K/'data/temp/traffic_volume_pilot_1/pilot_sample_selection.csv',['candidate_id','physical_station_code','normalized_station_name','station_keys','selected'])
 for ext in ['shp','shx','dbf','prj','cpg']:pin(K/('data/raw/G97_A_CAVLGE_P.'+ext),purpose='Existing fixed456 map display only, no new spatial operations')
 save('source_input_pins.json',{'created':NOW,'files':files,'actual_column_whitelist':True,'Outcome_model_prediction_residual_values_loaded':False})
 seals={}
 for p in [P/'output_manifest.json',K/'finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1/archive_subset_manifest.json',K/'PROJECT.md',K/'AGENTS.md',K/'.gitignore',R/'.gitattributes']:
  seals[p.relative_to(R).as_posix()]=sha(p)
 save('protection_baseline.json',{'created':NOW,'files':seals,'HEAD':HEAD,'original_3_1_manifest':load(P/'output_manifest.json')['files'],'new_archive_manifest':load(K/'finding/assets/arterial_traffic_exposure/stages/arterial_traffic_exposure_3_1/archive_subset_manifest.json')['files']})
 save('processing_attempt_log.json',[])
 print({'protocol':'FROZEN','input_files':len(files),'Commit_and_Push':'VERIFIED','Outcome':False})

if __name__=='__main__':main()
