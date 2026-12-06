"""CP07: freeze case design from already sealed3.3. No case assembly before this."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3'
def main():
 assert not (D/'ATER_3_4_Case_Design_Protocol.json').exists()
 m=read(Q/'output_manifest.json');assert read(Q/'independent_verification.json')['status']=='PASS'
 for r in m['files']:assert sha(Q/r['relative_path'])==r['sha256']
 protected=read(Q/'protection_baseline.json');protected['files'][ (Q/'output_manifest.json').relative_to(K).as_posix()]=sha(Q/'output_manifest.json')
 for r in m['files']:protected['files'][(Q/r['relative_path']).relative_to(K).as_posix()]=r['sha256']
 save(D/'protection_baseline.json',protected);protected_check()
 inputs=[Q/n for n in ['village_case_input_114.csv','all_candidate_village_pairs_6441.csv','candidate_display_priority_registry.csv',
  'case_threshold_membership_registry.csv','case_threshold_sensitivity_summary.csv','type_D_reference_candidates.csv','pair_traffic_scope_eligibility.csv',
  'scope_threshold_qualification.csv','reviewed_case_traffic_observations.csv','D_joint_crossyear_vehicle_scope_audit.csv','pair_source_dependency_full_registry.csv',
  'candidate_exclusion_reason_registry.csv','type_B_q6_candidate_pairs.csv','type_C_shared_corridor_candidates.csv','full_city_standardization_registry.csv',
  'source_input_pins.json','output_manifest.json','independent_verification.json','ATER_3_3_Case_Matching_Protocol.json','student_authorization_ATER3_3_3_4.txt']]
 inputs += [K/r['path'] for r in read(Q/'source_input_pins.json')['files'] if r['path'].endswith(('.shp','.shx','.dbf','.prj','.cpg')) or any(z in r['path'] for z in ['cumulative_original_edge_geometry.csv','cumulative_edge_village_geometry.csv','common_quantile_cutpoints.csv','village_master_456.csv'])]
 pins=[]
 for p in inputs:
  cols=next(csv.reader(p.open(encoding='utf-8-sig',newline=''))) if p.suffix=='.csv' else []
  pins.append({'path':p.relative_to(K).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'columns':cols,'purpose':'Frozen3.3 matching/case inputs or original saved geometry/background bound by3.3pins; not newmicroOutcome','unit':'village/pair/qualified source scope','limitations':'Purposeful Outcome-aware, proposed not accepted'})
 save(D/'source_input_pins.json',{'created':now(),'files':pins,'3_3_full_seal_sha256':sha(Q/'output_manifest.json'),'no_new_micro_events':True})
 p={'task':'ATER-3.4','created':now(),'status':'FROZEN_BEFORE_PACKAGE_ASSEMBLY','input3_3_seal_sha256':sha(Q/'output_manifest.json'),
  'priority':['A model discrepancy','B or C complementary activity/environment','D auxiliary reference'],'target_distinct_villages':[6,8],'not_forced_minimum':True,
  'accepted_limits':['B MAIN absent may yield A/C/D','A-CONTEXT cannot be direct numeric contrast','MAIN/STRICT/RELAXED not interchanged','same source level endpoint averages only','No geographic expansion to fit old cases'],
  'Plan_A':'First MAIN A from frozen display (DIRECT then STRICT first); first MAIN B else first MAIN C; one further complementary C or B with a new road if total<=8; add first MAIN D not yet included if total<8. No accident-direction sorting for B/C.',
  'Plan_B':'First STRICT A, first STRICT C or B, first STRICT D, up to6distinct villages. If an individual category has no STRICT use clearest MAIN and label fallback. May have fewer than6.',
  'Plan_C':'First MAIN C involving Xinglong saved crossyear context, otherwise first MAIN C on a road absent PlanA; next MAIN A not identical to PlanA pair; MAIN D outside current selection. Optional first RELAXED B not MAIN may be added only as EXPLORATORY replacement if total<=8, never upgraded.',
  'scope_selection':'Carry all qualifying source scopes for each role; contexts carry per-village individually qualifying scopes and no direct numerical comparison. D joint scope verified separately; retain other ranges as background not a merged flow.',
  'duplicate_rule':'Unique villages per plan; repeated roles preserved. Distinct logicalpair/nativeID/endpoint/workbook/edge and dates separately counted. No effective statisticalN.',
  'geometry':'Read previously saved edge and clipped effective WKT only; no new road/overlay/route or accident points. OriginalNode candidates not official cutlines.',
  'future_spatial_design':'10/20/30m search alternatives only; provisional20m discussion, no definitive main until source coordinate precision and formal future authorization. Explicit ambiguity/no-match labels, no nearest forced assignment.',
  'prohibited':['ATER4/5/6 execution','raw crash event load','model/test/cluster/weights/exposure/rates','3.3 gate revision','final student acceptance claim','Git/PROJECT edits'],
  'case_status':'PROPOSED_PENDING_STUDENT_ACCEPTANCE','progress':87,'P21':'STOP','Yellow_B_Orange_retained':True}
 save(D/'ATER_3_4_Case_Design_Protocol.json',p)
 save(D/'helper_provenance.json',{'created':now(),'files':[{'source':str((Q/'code'/n).relative_to(K)),'source_sha256':sha(Q/'code'/n),'copy':'code/'+n,'copy_sha256':sha(D/'code'/n),'execution':'New pure helper only, not old research producer'} for n in ['common.py','review_tools.py']]})
 write(D/'processing_attempt_log.json',json.dumps({'created':now(),'events':[]},ensure_ascii=False,indent=2))
 checkpoint('CP07',['ATER_3_4_Case_Design_Protocol.json','source_input_pins.json'],'3.3sealed and design frozen; source protection extended','Assemble plans from fixed lexicographic lists')
 print('CP07 complete')
if __name__=='__main__':main()
