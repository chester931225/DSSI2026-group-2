"""Bind explicit saved sources, their existing expected hashes and actual fields."""
from common import *

def main():
 assert (D/'ATER_3_2_Integration_Protocol.json').exists() and not (D/'source_input_pins.json').exists()
 paths=[J/'chapter7_temporal_joint_pooled.csv',J/'chapter7_temporal_joint_annual.csv',
        J/'chapter7_temporal_joint_pooled.csv.schema.json',J/'chapter7_temporal_joint_annual.csv.schema.json',
        M.with_suffix('.json'),M.with_suffix('.npz'),
        F/'taipei_focused_road_network_research_design/chapter7_model_specification_registry.csv',
        F/'taipei_focused_road_network_research_design/chapter7_model_result_resolution_registry.csv',
        F/'taipei_road_network_geographic_case_studies/chapter7_case_existing_model_comparison.csv',
        F/'taipei_road_network_geographic_case_studies/chapter7_case_selection_frozen.json',
        F/'taipei_temporal_accident_burden/chapter7_calendar_day_contract.csv',
        K/'data/processed/taipei_dataset_b1_pooled.csv',K/'data/processed/taipei_dataset_b3.csv',
        K/'data/processed/taipei_dataset_c_pooled.csv',K/'data/processed/taipei_dataset_c_annual.csv',
        E/'village_environment_quantile_coverage.csv',E/'village_environment_bin_assignments.csv',
        V/'village_traffic_activity_proxy.csv',V/'noninteger_native_source_review.csv',
        V/'output_manifest.json',C/'output_manifest.json',E/'output_manifest.json']
 paths += [C/n for n in ['updated_village_eligibility_456.csv','original_104_preservation_registry.csv','new_candidate_village_registry.csv',
  'updated_village_segment_activity_long.csv','updated_cumulative_segment_registry.csv','updated_shared_source_dependency.csv',
  'updated_q6_comparable_peer_registry.csv','updated_q6_unique_village_pairs.csv','updated_q6_versioned_lineage.csv',
  'updated_village_geometry_coverage.csv','updated_village_aggregation_scope_audit.csv','updated_comparison_qualification.csv',
  'native_source_semantic_caveats.csv','reviewed_native_sources.csv','reinforcement_before_after_comparison.csv',
  'eligibility_types_before_after.csv','source_input_pins.json','unresolved_issue_registry.csv','independent_verification.json']]
 paths += [K/'data/raw'/('G97_A_CAVLGE_P.'+ext) for ext in ['shp','dbf','shx','prj','cpg'] if (K/'data/raw'/('G97_A_CAVLGE_P.'+ext)).exists()]
 # Some existing supplement filename is established from the saved source proposal, not substituted by content.
 missing=[p.relative_to(K).as_posix() for p in paths if not p.exists()];assert not missing,missing
 expected={}
 for root in [V,C,E]:
  manifest=read(root/'output_manifest.json')
  for r in manifest['files']:
   p=root/r['relative_path'];expected[p.relative_to(K).as_posix()]=r['sha256']
 for p in [J/'chapter7_temporal_joint_pooled.csv',J/'chapter7_temporal_joint_annual.csv']:
  expected[p.relative_to(K).as_posix()]=read(p.with_suffix(p.suffix+'.schema.json'))['sha256']
 expected[M.with_suffix('.npz').relative_to(K).as_posix()]=read(M.with_suffix('.json'))['array_SHA']
 files=[]
 for p in paths:
  path=p.relative_to(K).as_posix();h=sha(p)
  if path in expected:assert h==expected[path],('Existing expected mismatch',path)
  cols=[]
  if p.suffix=='.csv':
   with p.open(encoding='utf-8-sig',newline='') as f:cols=next(csv.reader(f))
  if p.name=='taipei_dataset_b1_pooled.csv':cols=['village_id','children_ratio','elderly_ratio','population_density','fixed_village_area_km2']
  if p.name=='taipei_dataset_b3.csv':cols=['village_id','osm_road_density','osm_major_road_ratio','osm_road_length_km','osm_major_road_length_km']
  if p.name.startswith('taipei_dataset_c_'):cols=[c for c in cols if c in ['village_id','specification','period','year','period_start_year','period_end_year','fatalities_source_observed_sum','fatalities_source_valid_accident_count','fatalities_2_30d_observed_sum','fatalities_2_30d_valid_accident_count']]
  files.append({'path':path,'sha256':h,'bytes':p.stat().st_size,'columns':cols,'stage':'ATER local full final source' if '/data/temp/' in '/'+path else 'Original formal saved research/source',
    'unit':'See exact source schema; village master/annual/T5/TL10 or source/segment strata; no event-level table used',
    'period':'2024-2025 or fixed2025-01-01OSM snapshot','purpose':'Read-only existing source integration and verification/plotting; no upstream producer',
    'accepted_status':'Previously accepted source or saved qualified diagnostic; new integration pending review',
    'existing_expected_sha256':expected.get(path,''),'limitations':'No complete traffic exposure, causal interpretation or statistical independence; full local source rather than public projection'})
 save(D/'source_input_pins.json',{'frozen':now(),'Protocol_sha256':sha(D/'ATER_3_2_Integration_Protocol.json'),'files':files,'only_explicit_paths':True,'no_event_or_traffic_workbook_reads':True})
 out('source_data_inventory.csv',files)
 save(D/'first_Outcome_access_authorization.json',{'created':now(),'Protocol_sha256':sha(D/'ATER_3_2_Integration_Protocol.json'),
  'source_pins_sha256':sha(D/'source_input_pins.json'),'metadata_only_before_Protocol':True,
  'first_model_metadata_inspection_after_Protocol':'Saved metadata and array schema inspected; source-array SHA bound to metadata and registry, no fitting',
  'next_stage':'Load saved village aggregate outcomes and predictions only'})
 print('Pinned',len(files),'sources; explicit columns, no event-level reads')

if __name__=='__main__':main()
