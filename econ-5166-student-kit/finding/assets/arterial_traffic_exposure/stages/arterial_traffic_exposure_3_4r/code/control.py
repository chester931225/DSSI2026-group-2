"""CP10 freezes selection logic after sealed3.3R technical PASS."""
from common import *
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3';V=K/'data/temp/arterial_traffic_exposure_3_4'
def main():
 assert not (D/'source_input_pins.json').exists()
 assert read(Q/'independent_verification.json')['status']=='PASS' and read(Q/'evidence/final_scope_verification.json')['status']=='PASS'
 manifest=read(Q/'output_manifest.json')
 for r in manifest['files']:assert sha(Q/r['relative_path'])==r['sha256']
 b=read(Q/'protection_baseline.json')
 for r in manifest['files']:b['files'][(Q/r['relative_path']).relative_to(K).as_posix()]=r['sha256']
 b['files'][(Q/'output_manifest.json').relative_to(K).as_posix()]=sha(Q/'output_manifest.json')
 if (D/'protection_baseline.json').exists():assert read(D/'protection_baseline.json')==b
 else:save(D/'protection_baseline.json',b)
 pins=read(Q/'source_input_pins.json');known={r['path'] for r in pins['files']}
 for r in manifest['files']+[{'relative_path':'output_manifest.json','sha256':sha(Q/'output_manifest.json'),'bytes':(Q/'output_manifest.json').stat().st_size}]:
  p=Q/r['relative_path'];rel=p.relative_to(K).as_posix()
  if rel in known:continue
  pins['files'].append({'path':rel,'sha256':r['sha256'],'bytes':r['bytes'],'columns':list(pd.read_csv(p,nrows=0,encoding='cp950' if p.name=='dgpa_2025.csv' else 'utf-8-sig').columns) if p.suffix=='.csv' else [],'role':'Fixed sealed3.3R revision; saved results only','limits':'No original events/new traffic/independence claims'})
 pins['created']=now();pins['3_3R_manifest_sha256']=sha(Q/'output_manifest.json');save(D/'source_input_pins.json',pins)
 save(D/'ATER_3_4R_Case_Design_Protocol.json',{'created':now(),'status':'FROZEN_BEFORE_REVISED_PACKAGE_ASSEMBLY','known_results':'Outcome-aware post-original review; original3.3R B2MAINW14 known, not new blind experiment','input_manifest_sha256':sha(Q/'output_manifest.json'),
 'population':114,'status_all_cases':'PROPOSED_PENDING_STUDENT_ACCEPTANCE','original_thresholds':THRESH,
 'date_priority':['E0','W14','W28','D14','D28'],'wide_dates_exploratory':['W56','D56'],'length':'Each actual observation in each village; STRICT200/MAIN100/RELAXED50, no unrelated road length sums',
 'PlanA':'Original first STRICT A preferred; earliest narrow-date MAIN B then its frozen displayrank; original first C1; first MAIN/STRICT D not already selected. Target6-8, no force.',
 'PlanB':'Original first STRICT A+C1+D, all E0/STRICT actual200m; may remain5 villages.',
 'PlanC':'Traffic-contrast alternative: up to first two distinct MAIN B units at earliest narrow scenario, original first STRICT A and first D; no requirement of C1 or6-8 if insufficient.',
 'PlanD':'Existing Xinglong crossyear STRICT C1 if available, earliest MAIN B, original first STRICT A, first D; diversify existing geography not new data. C2 optional only if it adds a specific source-dependence question within8 villages; do not force it.',
 'Aplus':'Previously discussed original7 alternative is only a comparison baseline. Its B remains originalRELAXED unless a new fixedMAIN/date gate actually passes.',
 'alternatives':'For each selected role list at least3 closest other qualified candidates if available, by fixed D_env distance for pair roles or absolute_residual distance for D as a separate review. Preserve actual original/new priority rank. B/C selection keys contain no accidents/residual/OFR. If only2 MAIN B then only1 other exists; do not invent3.',
 'source_application':'Same-level single original logical-pair endpoint means; no2580weighted-stratum mixing. Selected role/date/threshold application is authoritative, broader saved context not substituted.',
 'C1':'Exact same logicalpair and native sources, original dates; keep13strict/49main audit.', 'C2':'Exploratory partial native/approach/edge sharing only, no independent exposure. If omitted retain qualified alternatives and reason.',
 'D':'Use actual original first reference after completeness then OFR/residual. Show STRICT200 separately from MAIN100, own temporal span caveats.',
 'decision_not_acceptance':True,'no_event_new_GIS_models_tests_weights_Git':True,'progress':87,'P21':'STOP'})
 save(D/'helper_provenance.json',{'files':[{'source':(Q/'code'/n).relative_to(K).as_posix(),'source_sha256':sha(Q/'code'/n),'copy':'code/'+n,'copy_sha256':sha(D/'code'/n),'pure_helpers_not_producers':True} for n in ['common.py','review_tools.py']]})
 save(D/'processing_attempt_log.json',{'created':now(),'events':[]})
 protected_check();checkpoint('CP10',['ATER_3_4R_Case_Design_Protocol.json','source_input_pins.json','helper_provenance.json'],'3.3R fixed seal validated and revised package selection rules frozen','RevisedA/B/C/D and comparison baselines; no old edits')
 print('CP10 frozen with',len(pins['files']),'pins')
if __name__=='__main__':main()
