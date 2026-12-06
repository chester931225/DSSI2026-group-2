"""CP00/01: freeze before new matching. Only headers, identities and existing seals read."""
from common import *
import shutil,sys
def main():
 assert not (D/'ATER_3_3_Case_Matching_Protocol.json').exists()
 assert git('branch','--show-current').decode().strip()=='main' and git('rev-parse','HEAD').decode().strip()==HEAD
 assert not git('status','--porcelain')
 assert git('log','-1','--format=%s').decode().strip()=='feat(ater): integrate village environment accident and traffic activity evidence'
 diag=K/'data/temp/ater_3_2a_incremental_archival';allow=rows(diag/'selected_archive_allowlist.csv');assert len(allow)==118
 for r in allow:
  p=R/r['archive_relative_path'];assert sha(p)==r['local_archive_sha256']
  assert git('rev-parse',HEAD+':'+r['archive_relative_path']).decode().strip()==r['expected_git_blob_oid']
 remote=sys.argv[1];assert remote==HEAD,'Explicit actual read-only ls-remote result required'
 protected={}
 for root in [S,C,K/'data/temp/arterial_traffic_exposure_3_1',E]:
  m=read(root/'output_manifest.json');protected[(root/'output_manifest.json').relative_to(K).as_posix()]=sha(root/'output_manifest.json')
  for r in m['files']:
   p=root/r['relative_path'];assert sha(p)==r['sha256'];protected[p.relative_to(K).as_posix()]=r['sha256']
 for root in [A]+[A/('stages/'+n) for n in ['arterial_traffic_exposure_3_1','arterial_traffic_exposure_3_1b','arterial_traffic_exposure_3_1c','arterial_traffic_exposure_3_2']]:
  seal=root/'archive_subset_manifest.json';m=read(seal);protected[seal.relative_to(K).as_posix()]=sha(seal)
  for r in m['files']:
   p=R/r['archive_relative_path'];h=r.get('local_archive_sha256',r.get('archive_sha256'));assert sha(p)==h;protected[p.relative_to(K).as_posix()]=h
 for p in [K/'PROJECT.md',K/'AGENTS.md',K/'.gitignore',R/'.gitignore',R/'.gitattributes']:
  if p.exists():protected[p.relative_to(K).as_posix() if p.is_relative_to(K) else '../'+p.name]=sha(p)
 gf={n:sha(R/'.git'/n) for n in ['HEAD','index','config','refs/heads/main','refs/remotes/origin/main','packed-refs','logs/HEAD'] if (R/'.git'/n).is_file()}
 save(D/'protection_baseline.json',{'created':now(),'files':protected,'Git_metadata':gf})
 save(D/'git_preflight.json',{'created':now(),'branch':'main','HEAD':HEAD,'archival_commit':HEAD,'actual_118_commit_blobs_match':True,
   'remote_evidence':{'command':'git --no-optional-locks ls-remote origin refs/heads/main','actual_stdout':remote+'\trefs/heads/main','tool_execution':'Actual successful approved read-only query before any research write; not fetch or cached-only'},
   'tracked_staged_empty':True,'Git_write':False})
 shutil.copyfile(Path('LOCAL_STUDENT_AUTHORIZATION_ATTACHMENT_REQUIRED.txt'),D/'student_authorization_ATER3_3_3_4.txt')
 paths=[S/n for n in ['village_master_456.csv','village_master_updated_114.csv','village_traffic_activity_integrated_long.csv',
   'village_traffic_activity_local_weighted_registry.csv','shared_corridor_background_registry.csv','q6_scope_level_background_registry.csv',
   'q6_village_pair_background_comparison.csv','q6_existing_versioned_lineage.csv','common_quantile_cutpoints.csv','integration_data_dictionary.csv',
   'integration_dictionary_exact_AM_addendum.csv','native_proxy_semantic_use_registry.csv','model_specification_registry.csv','original_case_reconciliation.csv']]
 paths += [C/n for n in ['updated_shared_source_dependency.csv','updated_cumulative_segment_registry.csv','updated_comparison_qualification.csv',
   'evidence/cumulative_original_edge_geometry.csv','evidence/cumulative_edge_village_geometry.csv']]
 paths += [K/'data/temp/arterial_traffic_exposure_3_1/village_traffic_activity_proxy.csv',E/'village_environment_quantile_coverage.csv']
 paths += [K/('data/raw/G97_A_CAVLGE_P'+ext) for ext in ['.shp','.shx','.dbf','.prj','.cpg'] if (K/('data/raw/G97_A_CAVLGE_P'+ext)).exists()]
 pins=[]
 for p in paths:
  cols=next(csv.reader(p.open(encoding='utf-8-sig',newline=''))) if p.suffix=='.csv' else []
  pins.append({'path':p.relative_to(K).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'columns':cols,
    'purpose':'Existing village-level/traffic lineage/geometry or definition only; no individual crash events','unit':'See source schema; no raw event file allowed','limitations':'Saved operational scope; not real exposure, independence or ground truth'})
 save(D/'source_input_pins.json',{'created':now(),'files':pins,'raw_micro_Outcome_files_allowed':False})
 protocol={'created':now(),'task':'ATER-3.3','status':'FROZEN_BEFORE_NEW_PAIR_CALCULATION','Outcome_aware':True,'population':114,'pairs':6441,
  'thresholds':THRESH,'environment':ENV,'SD_reference':'Full456 sample SD ddof1; no remaining-variable rescaling; NA on missing/zeroSD',
  'sensitivity':['Road RD/MR/JF RMS and maximum','Log density/area using corresponding full456 SD, no additive constants','One threshold changed to STRICT/RELAXED, all others MAIN'],
  'case_version':'Urban_surface_candidate for matching and lengths; other versions retained as lineage/background, never independent observations',
  'scope':'Single saved observation/logical source pair x direction x year x vehicle x window x ordered endpoint dates; no sums of unrelated paths; saved effective line union length, unique original edges',
  'semantic_gate':'Eligible native stratum, finite value, dates known, positive effective length; unresolved_native_source_flag excluded from direct scopes. unadjusted_count_proxy only when originally provided, never inferred.',
  'A':'Environment+model ratio+accident ratio+absolute gap+Q1+each one qualifying range. DIRECT if exact same road/year/vehicle/window/direction/ordered dates and each range long enough; shared status explicit; otherwise CONTEXT',
  'B':'Only original8 poolQ6 pairs and original exact scopes; endpoint mean vs endpoint mean; no direct shared original endpoint/native/edge/logical pair. Environmental+traffic ratio+both exact lengths. Never filter/order by accidents or OFR.',
  'C':'C1 same logical pair and exact ordered native endpoints plus context; C2 partial endpoint/source/edge; C3 name only. MAIN C1 only, scope length and max road standardized gap. No accident gate.',
  'D':'Q1/Q2/Q4 flags plus OFR/absolute residual/individual range length; joint same-range crossyear and two-mode intersection separately audited, not inferred from Q flags.',
  'ratio':'Larger/smaller only if smaller>0; zero ->NA with zero-case flag; original signed a-b differences retained',
  'unknown_adjacency':'No new boundary overlay; shared administrative border leftNA unless exact saved evidence exists',
  'display_order':{'A':['MAIN_DIRECT','STRICT','D_env ascending','mu_ratio ascending','valid direct scope count descending','accident absolute gap descending','pair_id'],
    'B':['MAIN exactQ6','STRICT','D_env ascending','distinct vehicle/window/direction completeness descending','scope length descending','pair_id'],
    'C':['C1','MAIN','STRICT','shared scope completeness descending','max abs road standardized difference descending','pair_id'],
    'D':['MAIN','STRICT','joint crossyear/two-mode scope completeness descending','abs(OFR-1) ascending','absolute residual ascending','village_id']},
  'predeclared_package_algorithm_for_next_stage':'PlanA first MAIN A display, then first MAIN B else C, then complementary C/B with new road if total<=8 distinct villages, then MAIN D new village if total<8. No failed category forced. PlanB first STRICT A then STRICT C/B and STRICT D up to6; fallback best MAIN if category absent with label. PlanC different MAIN C road favor saved Xinglong cross-year, then next non-A-plan MAIN A and D; optional RELAXED only explicitly marked. Preserve all alternatives and no outcome-direction sorting B/C.',
  'no_new_road_source_model_GIS_matching_weights_events':True,'no_progress_Git_or_original_edits':True,'progress':87,'P21':'STOP'}
 save(D/'ATER_3_3_Case_Matching_Protocol.json',protocol)
 out('case_selection_threshold_registry.csv',[dict(scenario=n,**v,threshold_origin='Explicit student prompt; not statistical or optimized') for n,v in THRESH.items()])
 write(D/'processing_attempt_log.json',json.dumps({'created':now(),'events':[]},ensure_ascii=False,indent=2))
 checkpoint('CP00',['git_preflight.json','protection_baseline.json'],'Git118blobs and live remote verified; source seals checked','CP01 protocol')
 checkpoint('CP01',['ATER_3_3_Case_Matching_Protocol.json','source_input_pins.json','case_selection_threshold_registry.csv'],'All matching/selection rules frozen','Build114/6441 and exact traffic scopes')
 print('CP00/CP01 complete; no matching computation yet')
if __name__=='__main__':main()
