"""Freeze before new Outcome/model-value access; metadata/identity only."""
from common import *
import sys

def main():
 assert not (D/'ATER_3_2_Integration_Protocol.json').exists(),'Frozen already'
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main'
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only') and not git('ls-files','--unmerged')
 aa=K/'data/temp/ater_3_1c_a_incremental_archival'
 allow=pd.read_csv(aa/'git_content_identity_review.csv')
 for r in allow.to_dict('records'):
  assert git('rev-parse','HEAD:'+r['archive_relative_path']).decode().strip()==r['expected_git_blob_oid']
  assert sha(R/r['archive_relative_path'])==r['local_archive_sha256']
 protocol={'task':'ATER-3.2','frozen':now(),'before_new_Outcome_or_model_residual_access':True,
  'groups':{'ALL_456':456,'ORIGINAL_104':104,'NEW_10':10,'UPDATED_114':114,'NON_CANDIDATE_342':342},
  'primary_outcome':'Existing S0 observed_accident_count, 2024-2025 pooled; fixed456, no new spatial assignment',
  'secondary_outcomes':['Annual counts','observed injury-person instances and valid accident denominator','T1-T5','weekday/weekend','intersection/nonintersection/unknown','TL10 known location','existing qualified vehicle aggregates only; otherwise NA'],
  'environment':'Original RD effective km/km2; Base6 MR; ordinary JF per compatible inclusive km; registered population density/elderly/children; fixed area and original road lengths/J counts',
  'core_model_selection':{'id':MODEL,'rule':'Original Unit7.2 full-period accident burden core and Unit7.6 saved case model, confirmed by original model specification registry and case producer; not chosen by coefficient proximity, residuals or candidate fit','family':'PPML log conditional mean','no_refit':True,'prediction':'Prefer saved prediction keyed by original model ids; independently verify exp(X theta + offset). Only complete frozen design/FE/area specification; NA if cannot verify.'},
  'model_diagnostics':{'raw_residual':'Y-mu','OFR':'Y/mu only mu>0','relative_difference':'(Y-mu)/mu only mu>0','absolute_residual':'abs(Y-mu)','zero_tolerance':'Exact arithmetic sign, no outlier/typical threshold','MAE_RMSE':'Descriptive in-sample diagnostics, not prediction performance or causality'},
  'time':{'T1':'06:00-09:00','T2':'09:00-17:00','T3':'17:00-19:00','T4':'19:00-22:00','T5':'22:00-06:00','interval':'Left-closed/right-open; midnight retains calendar incident date','AM':'Traffic07-09 is not T1; NA unless existing exact aggregate','PM':'17-19 label compatible, annual accidents still not specified-day traffic denominator','weekday':'Existing Mon-Fri versus Sat-Sun, no holiday recoding'},
  'location':'Unknown retained in total, excluded from known-location ratios/TL10 applicability; no imputation',
  'missingness':'No unknown->0; retain source denominators; undefined ratio NA; no row substitution; absent aggregate is NA, not new event classification',
  'descriptive_statistics':{'weights':'Each village equal unless explicitly group totals/ratio of sums; ddof1 sampleSD','quantiles':'Linear interpolation at .1,.2,.25,.4,.5,.6,.75,.8,.9; ties go lower bin; repeated cuts/structural empty bins retained','SMD':'(groupMean-complementMean)/sqrt((s1^2+s2^2)/2);114vs342 primary;104vs352 historical;10vs446; overlap labeled','tests_regressions_CI':'No new fitting, tests, bootstrap, MonteCarlo or inferential CI; full fixed-population descriptive plots'},
  'environment_cutpoints':'Reuse3.1B fixed456 environmental cuts; no recomputing by selected population; children ratio first city456 cut rule if not previously fixed',
  'traffic':'Reuse final3.1C long +3.1 local weighted proxies; exact source/mode/year/window/direction/date strata; no new counts, roads, geometry, qualifications or weights; no scalar village flow',
  'unresolved_sources':'EI022A2025 two motorcycle numeric-semantics sources;EI064D2024 two lane-scope motorcycle sources; retain values/warnings and unadjusted proxyNA; no PCU reversal/rounding',
  'Q6':'Existing40 scopes/88 lineage/9 citypairs/8 candidatepairs only; no direct source sharing is not statistical independence',
  'case_readiness':'All existing Q6 and shared scopes, background-only; no residual ranking, similarity thresholds, weights or final cases; typesA-D assessed only for input availability',
  'geography':'Existing fixed456 polygons and saved qualified road geometry for plotting only; no GIS overlay or accident-road matching',
  'protections':['Original456/218/104/new10/114/Q qualifications immutable after Outcomes','No old producer execution','No new data download','No management/expectedSHA/Git changes','No complete flow/AADT/VKT/exposure/accident rate'],
  'output_root':D.relative_to(K).as_posix(),'skill_exceptions':'User explicitly requires isolated temp outputs/noPROJECT change/no inference; template structure retained in Review notebook with verified saved inputs','stop':'Finish integration/diagnostics/Notebook/verification/archive proposal; no3.3 or formal archival','progress':87,'P21':'STOP'}
 save(D/'ATER_3_2_Integration_Protocol.json',protocol)
 protected={}
 # Verify existing formal subset manifests; do not re-run their producers.
 for root in [F/'arterial_traffic_exposure',*[F/'arterial_traffic_exposure/stages'/n for n in ['arterial_traffic_exposure_3_1','arterial_traffic_exposure_3_1b','arterial_traffic_exposure_3_1c']]]:
  seal=root/'archive_subset_manifest.json';o=read(seal);protected[seal.relative_to(K).as_posix()]=sha(seal)
  for z in o['files']:
   p=R/z['archive_relative_path'];h=z.get('local_archive_sha256',z.get('archive_sha256'));assert sha(p)==h;protected[p.relative_to(K).as_posix()]=h
 for name in ['PROJECT.md','AGENTS.md','.gitignore','FINDING-RULES.md']:
  protected[name]=sha(K/name)
 gf={n:sha(R/'.git'/n) for n in ['HEAD','index','config','refs/heads/main','refs/remotes/origin/main','packed-refs','logs/HEAD'] if (R/'.git'/n).is_file()}
 save(D/'protection_baseline.json',{'files':protected,'Git_metadata':gf,'HEAD':HEAD})
 save(D/'git_preflight.json',{'time':now(),'branch':'main','HEAD':HEAD,'previous_stage':'ATER-3.1C-A','submitted_expected_blobs_and_local_SHA_matched':103,'remote_method':'Read-only git ls-remote origin refs/heads/main; sandbox proxy failed then authorized escalation succeeded; no fetch/pull','live_origin_main':HEAD,'actual_push_confirmed_at_start':True,'tracked_and_staged_empty':True,'Git_mutations':0})
 if len(sys.argv)>1:
  p=Path(sys.argv[1]);write(D/'student_authorization_ATER3_2.txt',p.read_text(encoding='utf-8-sig'))
 print('Protocol frozen; source metadata pinning may proceed before Outcome loading.')

if __name__=='__main__':main()
