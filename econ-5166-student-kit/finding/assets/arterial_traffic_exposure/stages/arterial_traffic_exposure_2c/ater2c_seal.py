"""Final new-package artifact/link/AST checks; no source/GIS/model recomputation."""
from ater2c_common import *
import ast,subprocess
def main():
 v=read(OUT/'independent_verification.json');t=read(OUT/'evidence/independent_time_date_verification.json');assert v['status']==t['status']=='PASS'
 required=['ATER_2C_Completion_Report.md','central_corridor_expansion_protocol.json','station_year_review_ledger.json','central_corridor_selection.csv','source_input_pins.json','central_corridor_candidate_inventory.csv','central_corridor_topology_screen.csv','central_corridor_direction_review.csv','central_corridor_segment_registry.csv','central_corridor_failure_registry.csv','xinyi_core_recovery_registry.csv','zhongxiao_eastward_extension_registry.csv','directional_vehicle_proxy_qualification.csv','native_display_arithmetic_validation.csv','segment_reconstruction_feasibility.csv','central_proxy_observation_comparisons.csv','cumulative_arterial_segment_registry.csv','cumulative_village_case_readiness.csv','central_urban_coverage_registry.csv','core_area_coverage_before_after.csv','shared_corridor_dependency_registry.csv','expansion_before_after_comparison.csv','road_definition_sensitivity_comparison.csv','unresolved_issue_registry.csv','independent_verification.json','processing_attempt_log.json','ATER2C_Review.ipynb','README.md','figure_registry.csv']
 assert all((OUT/p).is_file() for p in required)
 for r in OUT.glob('*.py'):ast.parse(r.read_text('utf8'))
 for file in ['ATER_2C_Completion_Report.md','README.md']:
  for link in re.findall(r'\]\(([^)]+)\)',(OUT/file).read_text('utf8')):
   if not link.startswith(('http:','https:','#')):assert (OUT/link.strip('<>')).exists(),link
 assert not subprocess.check_output(['git','diff','--stat'],cwd=ROOT.parent,text=True).strip();assert not subprocess.check_output(['git','diff','--cached','--stat'],cwd=ROOT.parent,text=True).strip()
 v['final_artifact_checks']=dict(completed=now(),required_artifacts=len(required),python_syntax_files=len(list(OUT.glob('*.py'))),report_and_README_links=True,existing_source_tests_not_repeated=True);save('independent_verification.json',v)
 ff=[dict(path=f.relative_to(OUT).as_posix(),bytes=f.stat().st_size,sha256=sha(f)) for f in sorted(OUT.rglob('*')) if f.is_file() and 'runtime' not in f.relative_to(OUT).parts and '__pycache__' not in f.relative_to(OUT).parts and f.name!='output_manifest.json'];save('output_manifest.json',dict(scope='ATER-2C isolated new package only; expected source seals never overwritten',excluded=['runtime','__pycache__','output_manifest.json'],files=ff));print('Final seal PASS',len(ff),'files; stop for student review.87%, P21 STOP.')
if __name__=='__main__':main()
