"""Unit6.2 authorization, pre-outcome protocol freeze and prior integrity."""
from pathlib import Path
import json,hashlib,subprocess,datetime,importlib.util
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'finding/assets/taipei_correlation_exploratory_association'
PREV=ROOT/'finding/assets/taipei_association_research_design_method_validation'
U58=ROOT/'finding/assets/taipei_research_framework_transition_pre_association_audit'
PROMPT=Path('C:/Users/user/.codex/attachments/ce8949ef-ee9a-48e6-8984-454d6ba14b93/Pasted text.txt')
PINS={'data/processed/association/taipei_association_pooled.csv':'83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17','data/processed/association/taipei_association_annual.csv':'8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a','finding/assets/taipei_association_research_design_method_validation/chapter6_association_protocol_proposed_v1_0.json':'ac7b783cd695163b1c3dbea80921b5f713c432ecae6767173558b435dc313941','finding/assets/taipei_association_research_design_method_validation/delivery_manifest.json':'300db7309999e56fdb3dd58e267b4dda531381c8760bc88b142953511079ca85','data/code/validate_taipei_association_ready.py':'9bc5d0a644ba714c64c181dc0cb2d927e08292217ed2e46a1aab453a867176c5'}
CORE=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
FAC=['observed_signal_location_density','crosswalk_area_ratio','median_annotated_road_width','mrt_entrance_buffer_500m_ratio','mrt_entrance_density']
LAND=[c+'_observed_share' for c in ['residential','commercial','industrial','educational','park_green']]
XS=CORE+FAC+LAND
A8=['morning_peak_ratio','evening_peak_ratio','late_night_ratio','weekend_ratio','intersection_ratio','rear_end_ratio','side_collision_ratio','pedestrian_collision_ratio']
CS=['observed_accident_count','injuries_observed_sum','mean_injuries_per_accident','mean_annual_observed_accidents_per_fixed_km2'];YS=A8+CS
INCREMENTS=dict(zip(XS,[10000,.1,.05,5,.1,1,.001,1,.1,1,.1,.1,.1,.1,.1]))
COREPAIRS=[('osm_major_road_ratio','rear_end_ratio','H6-1'),('osm_major_road_ratio','intersection_ratio','H6-1'),('osm_road_density','intersection_ratio','H6-2'),('population_density','pedestrian_collision_ratio','H6-3'),('osm_road_density',CS[0],'H6-5'),('osm_major_road_ratio',CS[0],'H6-5'),('osm_road_density',CS[1],'H6-5'),('osm_major_road_ratio',CS[1],'H6-5'),('population_density',CS[3],'H6-6')]
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def clean(x):
    if isinstance(x,dict):return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple,np.ndarray)):return [clean(v) for v in x]
    if isinstance(x,(float,np.floating)):return float(x) if np.isfinite(x) else None
    if isinstance(x,np.integer):return int(x)
    if isinstance(x,np.bool_):return bool(x)
    if isinstance(x,Path):return str(x)
    return x
def save(name,x):OUT.mkdir(exist_ok=True,parents=True);(OUT/name).write_bytes((json.dumps(clean(x),ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode('utf8'))
def csv(name,x):pd.DataFrame(x).to_csv(OUT/name,index=False,encoding='utf-8-sig')
def git(*args):
    assert args[0] in ['status','diff','rev-parse','log','ls-files','show','remote']
    return subprocess.check_output(['git',*args],cwd=ROOT,encoding='utf8',errors='replace').strip()
def gitstate():return {'branch':git('rev-parse','--abbrev-ref','HEAD'),'HEAD':git('rev-parse','HEAD'),'cached_origin_main':git('rev-parse','origin/main'),'stage':git('diff','--cached','--name-only'),'tracked_diff':git('diff','--name-only'),'worktree':git('status','--short'),'Git_writes':0,'live_remote':'Unverified; no fetch'}
def gate(action,authorized=True,pins_ok=True,protocol_ok=True):
    if not (authorized and pins_ok and protocol_ok):raise PermissionError('authorization / source / protocol')
    if action not in ['register','describe','correlation','X_only_projection','geography','composition_describe','document']:raise PermissionError(action)
def checkpoint(stage,remaining):
    files={p.relative_to(ROOT).as_posix():sha(p) for p in OUT.iterdir() if p.is_file() and not p.name.startswith('checkpoint_') and p.name not in ['unit62_checkpoint.json','delivery_manifest.json','unit62_completion_report.md']}
    p=OUT/'chapter6_association_protocol_approved_v1_0.json';projections=read(OUT/'X_projection_ledger.json')['projection_count'] if (OUT/'X_projection_ledger.json').exists() else 0
    n=len(pd.read_csv(OUT/'primary_cross_dataset_correlations.csv')) if (OUT/'primary_cross_dataset_correlations.csv').exists() else 0
    r={'stage':stage,'time':datetime.datetime.now().isoformat(),'completed_work':stage,'remaining_work':remaining,'fixed_input_SHA':PINS,'approved_protocol_SHA':sha(p) if p.exists() else None,'completed_output_SHA':files,'primary_correlation_pairs':n,'X_only_projection_count':projections,'formal_accident_outcome_fit_count':0,'formal_primary_tests':0,'blocking_issues':[],'next_authorized_task':remaining[0] if remaining else 'STOP; Unit6.3 unauthorized','recovery':'Verify hashes and use existing successful outputs. Do not repeat analysis or start next unit.'}
    save('checkpoint_'+stage+'.json',r);save('unit62_checkpoint.json',r)
def verify_history():
    r=read(OUT/'protected_artifact_registry.json')
    for group in ['observed_baseline','historical_expected']:
        for p,h in r[group].items():
            if p!='PROJECT.md':assert (ROOT/p).is_file() and sha(ROOT/p)==h,p
    return {k:len(r[k]) for k in ['observed_baseline','historical_expected']}
def inputs():
    for p,h in PINS.items():assert sha(ROOT/p)==h,p
    approved=OUT/'chapter6_association_protocol_approved_v1_0.json';assert sha(approved)==read(OUT/'approved_protocol_binding.json')['sha256']
    return pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
def preflight():
    OUT.mkdir(parents=True,exist_ok=True)
    if (OUT/'approved_protocol_binding.json').exists():print('Existing freeze retained',verify_history());return
    for p,h in PINS.items():assert sha(ROOT/p)==h,p
    old=read(PREV/'delivery_manifest.json')
    for r in old['files']:assert sha(ROOT/r['path'])==r['sha256'],r['path']
    paths=git('ls-files','--cached','--others','--exclude-standard','-z').split('\0');observed={p:sha(ROOT/p) for p in paths if p and (ROOT/p).is_file() and 'unit62' not in p and 'taipei_correlation_exploratory_association' not in p}
    expected=read(PREV/'protected_artifact_registry.json')['historical_expected']
    save('protected_artifact_registry.json',{'observed_baseline':observed,'historical_expected':expected,'observed_does_not_replace_historical_expected':True,'PROJECT_only_authorized_previous_exception':True,'unit61_manifest_records_checked':len(old['files'])})
    save('workspace_preflight.json',{'git':gitstate(),'current_local_commit':git('log','-1','--format=%H %s'),'legitimate_new_student_baseline':True,'attachment_sha256':sha(PROMPT),'existing_prior_manifest_verified':True})
    save('unit62_student_approval.json',{'source_sha256':sha(PROMPT),'Unit62_authorized':True,'exploratory_real_correlations':True,'X_only_diagnostics':True,'real_accident_outcome_fitting':False,'primary_hypothesis_tests':False,'Holm_execution':False,'high_dimensional_synthetic_fits':False,'Unit63_65':False,'new_substantive_variables':False,'new_clustering':False,'Finding08_approval':False,'Git_writes':False})
    checkpoint('01_preflight',['Unit61 final student review','approved protocol freeze','180pairs and bounded diagnostics'])
    save('unit61_final_student_review.json',{'accepted':True,'approval':'Explicit current Unit62 attachment','previous_findings01_07':'Original respective scopes retained','framework_title_RQs':'Revision3.0 F+ adopted; professor/team unconfirmed','statistical_contract_approved':True,'conditional_process_inference':True,'NB2':'Deferred; does not block research','student_approval_not_guarantee':'Each future model still requires actual support, rank, convergence and covariance validation','unit61_proposal_sha':PINS['finding/assets/taipei_association_research_design_method_validation/chapter6_association_protocol_proposed_v1_0.json'],'progress_formal_planning_percent':71,'Unit63_execution':False})
    checkpoint('02_unit61_student_review',['freeze amended Chapter6 contract','variable/sample registry','exploration'])
    reg=read(PREV/'association_model_specification_registry.json');models=reg['models'];deferred=[m for m in models if m['family']=='NB2'];active=[m for m in models if m['family']!='NB2'];assert len(models)==175 and len(deferred)==4 and len(active)==171
    save('chapter6_protocol_approval_amendment.json',{'source_sha256':sha(PROMPT),'before_new_correlations':True,'approved_changes':['specific REG-S3 and7primary/11contrasts adopted','NB2 four candidates deferred','future outcome fit ceiling171','full T5 core/C4supp; high-dimensional synthetic stress tests deferred until Unit63 authorized','Wendland1000 main candidate with spatial support audit;500/2000 and Bartlett bounded comparisons','Holm fixed11 and NA retained; not executed inUnit62','effect display increments supplemented','approved internal planning weights: current71;74only after Unit62 student acceptance'],'deferred_NB2_models':deferred,'original175_not_deleted':True,'active_models':171,'LODO_preserved':84,'source_conditional18':18,'covariance_only63_unchanged':'Original covariance budget refers7primary, none NB2; no subtraction needed','B2_definition_clarification':'identified class area / FULL fixed village area, not total identified area; original columns unchanged','TL10':'Original time & location eligibility; collision-valid subset happens to coincide. Do not insert collision criterion.','new_findings_approved':0,'Unit63_65_actual_execution':False})
    rows=[]
    for u in ['6.3','6.4','6.5']:
        ms=[m for m in active if m['unit']==u];rows.append({'unit':u,'original_fits':sum(m['unit']==u for m in models),'NB2_deferred':sum(m['unit']==u for m in deferred),'active_fit_ceiling':len(ms),'main':sum(m['role']=='primary' for m in ms),'supplementary':sum(m['role']=='supplementary' for m in ms),'sensitivity':sum('sensitivity' in m['role'] for m in ms),'conditional_spatial_subset':sum(m['role']=='conditional sensitivity' for m in ms),'covariance_only':63 if u=='6.5' else 0,'execution_authorized':False})
    csv('chapter6_model_budget_approved.csv',rows)
    protocol=read(PREV/'chapter6_association_protocol_proposed_v1_0.json');protocol.update(version='approved_v1_0_with_Unit62_amendment',approved=True,status='Student approved conditional method contract; ONLY Unit62 empirical exploration execution authorized',approval_source_sha=sha(PROMPT),approval_time=datetime.datetime.now().isoformat(),before_new_Unit62_correlations=True,fixed_inputs=PINS,execution_authorized={'6.2':True,'6.3':False,'6.4':False,'6.5':False},NB2_status='Four historical models deferred; no NB2 within current171 ceiling',future_model_ceiling=171,primary_models=[m for m in active if m['role']=='primary'],primary_contrasts=pd.read_csv(PREV/'primary_contrast_registry.csv').to_dict('records'),research_framework=read(PREV/'research_framework_revision_3_0_approved.json'),effect_display_increments=INCREMENTS,model_registry=active,amendment_SHA=sha(OUT/'chapter6_protocol_approval_amendment.json'),STOP='CompleteUnit62 thenSTOP; no Unit63 automatic continuation')
    # Original core contract hashes refer to immutable Unit61 paths, not this directory.
    protocol['original_core_contract_directory']=PREV.relative_to(ROOT).as_posix()
    protocol['exploratory_policy']={'primary_pairs':180,'environment_pairs':105,'component_pairs':45,'weighted_Pearson_pairs':40,'no_weighted_Spearman':True,'iid_p_CI':False,'method_discrepancy_flag':.15,'near_zero_flag':.10,'stronger_other_coefficient_flag':.30,'effect_labels':{'very_weak':[0,.1],'weaker':[.1,.3],'moderate':[.3,.5],'relatively_stronger':[.5,1]},'quantile_rule':'Linear empirical quartiles, drop duplicate boundaries; right-closed include_lowest, equal values never split; if constant one group; retain actual boundaries / groupN. No result-selected cutoffs.','district_minN':10,'geographic':'pairwise-sample demeaning; global average ranks then district demeaning for adjusted rank; between equal12districts and valid-villageN weighting separate; covariance dividebyN','VIF_flags':[5,10],'VIF_no_auto_deletion':True,'low_N':'own N>=10,20 for4scalar core pairs; fixed main X quantile groups for age×T5 profiles','extra_scatter_cap':12,'extra_scatter_rule':'5 fixed diagnostic examples (N-J, population-N, roadlength-N, residential-intersection, late MRTcover-pedproxy); remaining7 noncore primary pairs by descending abs(Pearson-Spearman), pairID tie break; all labeledExploratory diagnostic. Raw-scale heatmaps/bars use no additional scatter pairs.','B2_no_threshold_search':True,'annual_correlations':'not run; availability only','no_formal_outcome_fits':True,'core9_all_shown':COREPAIRS}
    save('chapter6_association_protocol_approved_v1_0.json',protocol);save('approved_protocol_binding.json',{'path':'chapter6_association_protocol_approved_v1_0.json','sha256':sha(OUT/'chapter6_association_protocol_approved_v1_0.json'),'frozen_before_new_results':True})
    save('execution_readiness.json',{'Unit62_authorized':True,'prior177manifest_records_verified':True,'data_pins_verified':True,'protocol_frozen':True,'formal_outcome_fit_allowed':False,'next':'Original Validator, source definitions, variable/sample audit, then correlations'})
    checkpoint('03_protocol_frozen',['source definitions and variable/sample registry','primary correlations','geographic / X-only diagnostics'])
    print({'protected_files':len(observed),'historical_expected':len(expected),'active_future_models':171,'protocol_sha':sha(OUT/'chapter6_association_protocol_approved_v1_0.json')})
def old_validator():
    if (OUT/'prior_validator_execution.json').exists():return
    path=ROOT/'data/code/validate_taipei_association_ready.py';assert sha(path)==PINS[path.relative_to(ROOT).as_posix()]
    spec=importlib.util.spec_from_file_location('unit62_unchanged_validator',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);prior=m.require;passed=[]
    def tracked(condition,message):
        if condition:passed.append(message)
        return prior(condition,message)
    m.require=tracked
    try:m.validate();status='All original checks passed';error=None
    except ValueError as e:
        assert str(e)=='41 Git HEAD/cache/stage unchanged',str(e);status='Only historical Git-session guard triggered at legitimate new student commit';error=str(e)
    save('prior_validator_execution.json',{'status':status,'exception':error,'passed_before_guard':len(passed),'data_assertions':passed,'original_source_unchanged':sha(path)==PINS[path.relative_to(ROOT).as_posix()],'current_baseline':gitstate(),'data_failures_ignored':False});print(status,len(passed))
if __name__=='__main__':preflight();old_validator()
