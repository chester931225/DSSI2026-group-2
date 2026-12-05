"""Seal only this new unit; preserve original expected SHA and all prior seals."""
from common import *
import nbformat

def main():
 assert not (D/'output_manifest.json').exists()
 assert read(D/'independent_verification.json')['status']=='PASS'
 required=['ATER_3_2_Completion_Report.md','ATER_3_2_Integration_Protocol.json','source_input_pins.json','source_data_inventory.csv',
 'integration_data_dictionary.csv','model_specification_registry.csv','baseline_reconciliation_registry.csv',
 'village_master_456.csv','village_master_updated_114.csv','village_master_original_104.csv','village_master_new_10.csv','village_master_non_candidate_342.csv',
 'village_traffic_activity_integrated_long.csv','village_year_accident_background.csv','village_time_location_accident_background.csv',
 'village_vehicle_accident_background.csv','village_model_fitted_residual_registry.csv','candidate_population_comparison.csv',
 'accident_burden_group_comparison.csv','accident_composition_group_comparison.csv','environment_distribution_comparison.csv',
 'model_fit_gap_group_comparison.csv','standardized_mean_difference_registry.csv','common_quantile_cutpoints.csv','common_quantile_coverage.csv',
 'candidate_accident_burden_share.csv','district_research_background_summary.csv','original_case_reconciliation.csv',
 'traffic_accident_comparability_registry.csv','traffic_eligibility_outcome_crosswalk.csv','q6_village_pair_background_comparison.csv',
 'q6_scope_level_background_registry.csv','shared_corridor_background_registry.csv','case_type_feasibility_registry.csv',
 'ater_3_3_input_readiness_registry.csv','unresolved_issue_registry.csv','ATER3_2_Review.ipynb','README.md','processing_attempt_log.json',
 'independent_verification.json','proposed_git_archive_allowlist.csv','incremental_publication_review.csv','git_manual_execution_guide.md']
 assert all((D/n).exists() for n in required)
 schema=[]
 for p in sorted(D.glob('*.csv')):
  a=pd.read_csv(p,low_memory=False);schema.append({'file':p.name,'rows':len(a),'columns':a.columns.tolist(),
   'NA_by_column':{c:int(a[c].isna().sum()) for c in a},'sha256':sha(p),'not_overwritten_upstream':True})
 save(D/'output_schema_registry.json',{'created':now(),'tables':schema,'CSV_encoding':'UTF-8 BOM','missing':'Blank NA; source0 retained; no unknown-to-zero'})
 for r in pd.read_csv(D/'proposed_git_archive_allowlist.csv').to_dict('records'):
  assert sha(D/r['source_relative_path'])==r['sha256'] and (D/r['source_relative_path']).stat().st_size==r['bytes']
 baseline=read(D/'protection_baseline.json')
 for path,h in baseline['files'].items():assert sha(K/path)==h
 for path,h in baseline['Git_metadata'].items():assert sha(R/'.git'/path)==h
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only')
 files=[]
 for p in sorted(D.rglob('*')):
  if p.is_file() and not any(x in p.parts for x in ['runtime','__pycache__']) and p.name!='output_manifest.json':
   files.append({'relative_path':p.relative_to(D).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
 save(D/'output_manifest.json',{'task':'ATER-3.2','created':now(),'status':'COMPLETE_PENDING_STUDENT_RESEARCH_REVIEW','files':files,
  'file_count_excluding_self':len(files),'bytes_excluding_self':sum(r['bytes'] for r in files),'self_excluded':True,
  'runtime_and_bytecode_excluded':True,'required_deliverables_checked':len(required),
  'original_seals_expected_SHA_and_source_data_unchanged':True,'formal_archive_copies_created':False,'Git_mutations':0,
  'not_AADTVKT_annual_exposure_or_accident_rate':True,'no_final_case_or_3_3':True,'progress':87,'P21':'STOP'})
 # Read back the final seal without changing it.
 for r in read(D/'output_manifest.json')['files']:assert sha(D/r['relative_path'])==r['sha256']
 print(json.dumps({'status':'COMPLETE','files_excluding_manifest':len(files),'bytes':sum(r['bytes'] for r in files),'required':len(required),'formal_Git_copy':False}))

if __name__=='__main__':main()
