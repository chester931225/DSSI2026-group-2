"""Freeze revised sensitivity before new results; preserve old original stages exactly."""
from common import *
import shutil
P=K/'data/temp/arterial_traffic_exposure_3_3';V=K/'data/temp/arterial_traffic_exposure_3_4'
SCENARIOS={'E0':0,'W14':14,'W28':28,'W56':56,'D14':14,'D28':28,'D56':56}
URLS={
 '2024':'https://www.dgpa.gov.tw/FileConversion?filename=dgpa%2Ffiles%2F202407%2F777152e9-fdd1-4a61-876c-2733e7692538.csv&name=113%E5%B9%B4%E4%B8%AD%E8%8F%AF%E6%B0%91%E5%9C%8B%E6%94%BF%E5%BA%9C%E8%A1%8C%E6%94%BF%E6%A9%9F%E9%97%9C%E8%BE%A6%E5%85%AC%E6%97%A5%E6%9B%86%E8%A1%A8.csv&nfix=',
 '2025':'https://www.dgpa.gov.tw/FileConversion?filename=dgpa%2Ffiles%2F202510%2Fb84cb88a-803c-4621-a843-d637b2775615.csv&name=114%E5%B9%B4%E4%B8%AD%E8%8F%AF%E6%B0%91%E5%9C%8B%E6%94%BF%E5%BA%9C%E8%A1%8C%E6%94%BF%E6%A9%9F%E9%97%9C%E8%BE%A6%E5%85%AC%E6%97%A5%E6%9B%86%E8%A1%A8%281141020%E6%9B%B4%E6%96%B0%29.csv&nfix='}
def main():
 assert not (D/'ATER_3_3R_Revision_Protocol.json').exists()
 current=git('rev-parse','HEAD').decode().strip();assert git('branch','--show-current').decode().strip()=='main' and not git('status','--porcelain')
 git('merge-base','--is-ancestor',HEAD,current)
 ar=rows(K/'data/temp/ater_3_2a_incremental_archival/selected_archive_allowlist.csv');assert len(ar)==118
 for r in ar:
  assert sha(R/r['archive_relative_path'])==r['local_archive_sha256']
  assert git('rev-parse',HEAD+':'+r['archive_relative_path']).decode().strip()==r['expected_git_blob_oid']
 protected=read(V/'protection_baseline.json')
 for root,n in [(P,74),(V,119)]:
  m=read(root/'output_manifest.json');assert len(m['files'])==n and read(root/'independent_verification.json')['status']=='PASS'
  for r in m['files']:
   p=root/r['relative_path'];assert sha(p)==r['sha256'];protected['files'][p.relative_to(K).as_posix()]=r['sha256']
  protected['files'][(root/'output_manifest.json').relative_to(K).as_posix()]=sha(root/'output_manifest.json')
 protected['Git_metadata']={n:sha(R/'.git'/n) for n in ['HEAD','index','config','refs/heads/main','refs/remotes/origin/main','packed-refs','logs/HEAD'] if (R/'.git'/n).is_file()}
 protected['created_R']=now();save(D/'protection_baseline.json',protected);protected_check()
 save(D/'git_preflight.json',{'created':now(),'branch':'main','HEAD':current,'required_archival_commit':HEAD,'required_commit_ancestor':True,
  'actual118_blobs_and_local_SHA_match':True,'live_origin_main_before_write':'11767c6079473d77de0bef853946c70ac9278623','remote_evidence':'Successful approved actual git ls-remote call before control; not fetch/cached-only','tracked_staged_empty':True,'original3_3_members':74,'original3_4_members':119,'no_formal3_3_3_4_archive_assumed':True})
 shutil.copyfile(Path('LOCAL_STUDENT_AUTHORIZATION_ATTACHMENT_REQUIRED.txt'),D/'student_authorization_ATER3_3R_3_4R.txt')
 paths=[P/n for n in ['all_candidate_village_pairs_6441.csv','village_case_input_114.csv','reviewed_case_traffic_observations.csv','pair_traffic_scope_eligibility.csv',
  'case_threshold_membership_registry.csv','case_threshold_sensitivity_summary.csv','candidate_display_priority_registry.csv','type_D_reference_candidates.csv','D_joint_crossyear_vehicle_scope_audit.csv',
  'pair_source_dependency_full_registry.csv','source_input_pins.json','ATER_3_3_Case_Matching_Protocol.json','scope_threshold_qualification.csv','independent_verification.json','output_manifest.json']]
 paths += [V/n for n in ['case_role_registry.csv','case_role_scope_application.csv','applied_pair_scope_registry.csv','case_role_threshold_evidence.csv','case_package_selection_rationale.md',
  'case_package_comparison.csv','case_package_applied_source_inventory.csv','applied_case_source_sharing_registry.csv','selected_candidate_environment_quantiles.csv','proposed_case_package_A.csv','proposed_case_package_B.csv','proposed_case_package_C.csv','output_manifest.json']]
 paths += [p for directory in ['case_cards','pair_cards'] for p in sorted((V/directory).glob('*.md'))]
 paths += [S/n for n in ['village_master_456.csv','q6_scope_level_background_registry.csv','q6_existing_versioned_lineage.csv','native_proxy_semantic_use_registry.csv','common_quantile_cutpoints.csv']]
 paths += [C/n for n in ['evidence/cumulative_original_edge_geometry.csv','evidence/cumulative_edge_village_geometry.csv','updated_shared_source_dependency.csv']]
 paths += [K/r['path'] for r in read(P/'source_input_pins.json')['files'] if r['path'].endswith(('.shp','.shx','.dbf','.prj','.cpg'))]
 pins=[]
 for p in paths:
  cols=next(csv.reader(p.open(encoding='utf-8-sig',newline=''))) if p.suffix=='.csv' else []
  pins.append({'path':p.relative_to(K).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'columns':cols,'purpose':'Original saved matching/traffic/village background/decision/geometry only; no original crash event load','limitations':'Known Outcome-aware revision; not preregistered blind validation'})
 save(D/'source_input_pins.json',{'created':now(),'files':pins,'calendar_acquisition_addendum':'calendar_input_pins.json; exact bytes pinned immediately after two authorized official downloads and before classification'})
 protocol={'task':'ATER-3.3R','created':now(),'status':'FROZEN_BEFORE_REVISED_TEMPORAL_RESULTS','revision_after_known_Outcomes':True,
  'original_thresholds':THRESH,'scenarios':SCENARIOS,'priority':['E0','W14','W28','D14','D28'],'wide_exploratory':['W56','D56'],
  'population':114,'all_unordered_pairs':6441,'versions':'Urban_surface_candidate main; retain original full version lineage; not independent copies',
  'source_scope':'Each original native observation and individual saved effective line union. No unrelated length totals or new weights.',
  'calendar_metadata_only_authorized_urls':URLS,'calendar_dataset':'https://data.gov.tw/dataset/14718','calendar_coding':'Official0=work,2=nonwork; weekdays recomputed from ISO. Holidays/specialworkdays separately flagged; UNKNOWN never regular workday.',
  'calendar_use':'Only2024/2025 DGPA; latest2025 revision retained with version note. Government office type is proxy, not proof of school/industry/weather/event equivalence.',
  'E0':'Exact old ordered endpoint-date regime, no new holiday, conflict,span gate; re-identify original36 poolscopes/8pairs and all case counts before temporal results interpreted.',
  'new_W_D':'Same year/road/direction/vehicle/window and compatible original native lane/action semantics. Corresponding upstream-to-upstream/downstream-to-downstream only; finite each maxdelta. W requires sameweekday and same confirmed daytype; D same daytype. Ordinarywork/Saturday/Sunday primary; holiday/specialwork comparable only separate exploratory flag, not automatically primary.',
  'multi_date':'Preserve original endpoint arrays. E0 exact canonical regime. New comparisons require each endpoint singleton; multidate with no unique original correspondence ->NA and reason, no sorting/picking favorable dates.',
  'date_conflict':'Preserve source weekday labels/conflicts; newly unresolved conflict fails W/D. Actual weekday computed from ISO, not label. No existing anomaly evidence ->UNKNOWN, not assumed normal; no broad weather/event downloads.',
  'internal_span':'Save own segment up-down spans and four-endpoint span separately; additionally14/28/56 limits for W/D only, never apply retroactively E0.',
  'distinct_source':'Original scope-level logic fixed: no same logicalpair/endpoint_approach/nativeID/directed edge. Workbook/name only are weaker dependencies, not statistical independence.',
  'A':'Original A qualification fixed1/40/477. Preserve originalDIRECT, add nonexclusive flags exactC1/distinctE0/distinctW/distinctD/partial exploratory/context per scenario and exact length. No numeric contrast from CONTEXT.',
  'B':'All new date-qualified distinct-source pair scopes, not restricted to original8 except E0 reproduction. Original environment, traffic ratio and lengths fixed. No accident/OFR sorting.',
  'C1_D':'Original counts13/49/72 C1 and8/19/30 D fixed. Review all13strictC1 and8strictD with values and full original rank.',
  'C2':'Separate exploratory design: different logicalpair, confirmed shared nativeID/approach/edge, not C1; original C road gap/length, no B ratio gate, by7date scenarios. Name/workbook-only never C2.',
  'updated_display_B':'MAIN first, earliest priority scenarioE0/W14/W28/D14/D28, STRICT case status, smaller frozenD_env, more distinct vehicle/window/direction contexts, shorter maximum own-span, longer minimum actual length, pair_id. No outcome fields.',
  'updated_display_A':'OriginalMAIN then originalSTRICT, distinct-source comparable opportunity before context, ordered date priority, frozen D_env/model ratio, context completeness, pair_id. Preserve original rank separately; not rebrand old ranking.',
  'original_rank_audit':'Reconstruct actual code keys including number-of-scopes completeness; compare richer context/vehicle/window measures as separate audit, never rewrite old sort. Unknown unsaved human judgment remainsUNKNOWN.',
  'original_plan_selection_audit':'OriginalA chosen first MAIN DIRECT/STRICTA, first C rank, then first C new road, first D; record higher-ranked skipped candidates and exact saved reasons, no posthoc accident justifications.',
  'no_new_traffic_events_models_weights_GIS_matching':True,'no_Git_original_edits':True,'progress':87,'P21':'STOP'}
 save(D/'ATER_3_3R_Revision_Protocol.json',protocol)
 out('temporal_scenario_registry.csv',[{'scenario':s,'max_corresponding_endpoint_days':n,'same_weekday_required':s.startswith('W'),'confirmed_daytype_required':s!='E0','E0_original_not_redefined':s=='E0','versioned_not_original_Q6':True} for s,n in SCENARIOS.items()])
 save(D/'helper_provenance.json',{'helpers':[{'source':(P/'code'/n).relative_to(K).as_posix(),'sha256':sha(P/'code'/n),'copy':'code/'+n,'copy_sha256':sha(D/'code'/n),'role':'Pure I/O or saved-output visualization, no old producer run'} for n in ['common.py','review_tools.py']]})
 save(D/'processing_attempt_log.json',{'created':now(),'events':[]})
 checkpoint('CP00',['git_preflight.json','protection_baseline.json'],'Original seals/118blobs/currentmain protected','Freeze revised protocol')
 checkpoint('CP01',['ATER_3_3R_Revision_Protocol.json','source_input_pins.json','temporal_scenario_registry.csv'],'Thresholds/date alignment/classification and audit rules fixed','Authorized two calendar metadata downloads, then immediate SHA pins')
 print('R CP00/01 complete; temporal comparisons not yet computed')
if __name__=='__main__':main()

