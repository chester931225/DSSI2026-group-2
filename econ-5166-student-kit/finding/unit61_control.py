"""Unit6.1 authorization, fixed inputs, durable synthetic budget and checkpoints."""
from pathlib import Path
import hashlib,json,subprocess,datetime,ast
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'finding/assets/taipei_association_research_design_method_validation'
PREV=ROOT/'finding/assets/taipei_research_framework_transition_pre_association_audit'
PROMPT=Path('C:/Users/user/.codex/attachments/02e38fac-db12-416a-86cd-635e0a38a7e6/Pasted text.txt')
PINS={'data/processed/association/taipei_association_pooled.csv':'83c15c513857c95adf22619cf6eb69738755b473bd1b32e4446324d112aeea17','data/processed/association/taipei_association_annual.csv':'8811a2a11212d982007f1a658cdfb04f46efd3bb43e7390f04edafef87329c1a','data/code/validate_taipei_association_ready.py':'9bc5d0a644ba714c64c181dc0cb2d927e08292217ed2e46a1aab453a867176c5','finding/assets/taipei_research_framework_transition_pre_association_audit/delivery_manifest.json':'0768e0bdf8a513d0e2a120b251682d9815a761862e995927021f6f914c0208da'}
BUDGET={'fractional':40,'composition':80,'count':40,'spatial_fit':40}
TOL={'prediction_closure':1e-10,'score_standardized':1e-6,'hessian_standardized':1e-5,'compatible_prediction':1e-5,'finite_difference_step':1e-5,'covariance_relative':1e-8,'covariance_symmetry':1e-10,'PSD_relative':1e-10,'maximum_condition':1e12,'optimizer_gtol':1e-9,'score_acceptance_per_total_weight':1e-7,'max_absolute_parameter':25.,'minimum_H_eigen_per_weight':1e-10,'optimizer_maxiter':1000,'primary_optimizer':'BFGS','single_alternate_optimizer':'Newton-CG on one fixed artificial case only'}
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def default(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,Path):return v.as_posix()
    raise TypeError(type(v).__name__)
def save(name,x):
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/name).write_text(json.dumps(x,ensure_ascii=False,indent=2,default=default,allow_nan=False)+'\n',encoding='utf-8')
def git(*args):
    assert args[0] in ['rev-parse','status','diff','ls-files','log','show','remote']
    return subprocess.check_output(['git',*args],cwd=ROOT,encoding='utf-8',errors='replace').strip()
def gitstate():return {'branch':git('rev-parse','--abbrev-ref','HEAD'),'HEAD':git('rev-parse','HEAD'),'cached_origin_main':git('rev-parse','origin/main'),'stage':git('diff','--cached','--name-only'),'tracked_diff':git('diff','--name-only'),'status':git('status','--short'),'git_write_operations':0,'live_remote':'Unverified; no fetch'}
def gate(action,authorized=True,pins_ok=True,budget_ok=True):
    if not authorized or not pins_ok or not budget_ok:raise PermissionError('authorization / source / budget')
    if action not in ['audit_contract','synthetic_method','versioned_registration','document']:raise PermissionError(action)
def ledger_start(identifier,family,case,operation):
    gate('synthetic_method');p=OUT/'synthetic_experiment_registry.json';x=read(p) if p.exists() else {'budget':BUDGET,'calls':[],'true_data_fits':0}
    if any(r['id']==identifier for r in x['calls']):raise RuntimeError('Already attempted '+identifier+'; resume saved result, do not repeat successful work')
    if sum(r['family']==family for r in x['calls'])>=BUDGET[family] or len(x['calls'])>=200:raise PermissionError('synthetic budget exhausted')
    x['calls'].append({'id':identifier,'family':family,'case':case,'operation':operation,'input_domain':'Synthetic Data — Not Taipei Empirical Results','status':'started','time':datetime.datetime.now().isoformat()});save(p.name,x)
def ledger_end(identifier,status,details):
    x=read(OUT/'synthetic_experiment_registry.json');r=next(r for r in x['calls'] if r['id']==identifier);r.update(status=status,details=details);save('synthetic_experiment_registry.json',x)
def checkpoint(stage,remaining):
    files={p.relative_to(ROOT).as_posix():sha(p) for p in OUT.iterdir() if p.is_file() and p.name not in ['unit61_checkpoint.json','delivery_manifest.json'] and not p.name.startswith('checkpoint_')}
    x={'stage':stage,'completed_work':stage,'remaining_work':remaining,'fixed_input_SHA':PINS,'completed_output_SHA':files,'synthetic_fit_optimizer_calls':len(read(OUT/'synthetic_experiment_registry.json')['calls']) if (OUT/'synthetic_experiment_registry.json').exists() else 0,'real_data_fits':0,'original_model_refits':0,'blocking_issues':[],'next_authorized_task':remaining[0] if remaining else 'STOP; Unit6.2 unauthorized','recovery':'Verify latest hashes; reuse saved synthetic outputs and ledger; do not repeat completed calls'}
    save('checkpoint_'+stage+'.json',x);save('unit61_checkpoint.json',x)
def verify_history():
    r=read(OUT/'protected_artifact_registry.json')
    bad=[p for p,h in r['observed_baseline'].items() if p!='PROJECT.md' and (not (ROOT/p).exists() or sha(ROOT/p)!=h)];assert not bad,bad
    for p,h in r['historical_expected'].items():
        if p!='PROJECT.md':assert sha(ROOT/p)==h,p
    return {'previous_observed_files':len(r['observed_baseline']),'historical_expected':len(r['historical_expected']),'unchanged_except_authorized_PROJECT':True}
def preflight():
    OUT.mkdir(parents=True,exist_ok=True)
    if (OUT/'protected_artifact_registry.json').exists():return verify_history()
    for p,h in PINS.items():assert sha(ROOT/p)==h,p
    prior=read(PREV/'delivery_manifest.json')
    for r in prior['files']:assert sha(ROOT/r['path'])==r['sha256'],r['path']
    ls=git('ls-files','--cached','--others','--exclude-standard','-z').split('\0')
    old={p:sha(ROOT/p) for p in ls if p and (ROOT/p).is_file() and 'unit61' not in p and 'taipei_association_research_design_method_validation' not in p and 'finding/association_methods/' not in p}
    save('protected_artifact_registry.json',{'observed_baseline':old,'observed_not_replacement_for_historical_expected':True,'historical_expected':read(PREV/'protected_artifact_registry.json')['historical_expected'],'U58_manifest_expected':PINS['finding/assets/taipei_research_framework_transition_pre_association_audit/delivery_manifest.json'],'U58_records_checked':len(prior['files']),'PROJECT_only_mutable_previous_file':True})
    save('workspace_preflight.json',{'git':gitstate(),'attachment_sha256':sha(PROMPT),'fixed_inputs':PINS,'student_local_commit':git('log','-1','--format=%H %s'),'head_change_from_history':'Legitimate current workspace; no reset. Cached ref does not verify live push.','U58_manifest_verified':True})
    save('unit61_student_approval.json',{'source':'Explicit Unit6.1 attachment','source_sha256':sha(PROMPT),'unit61_execution_authorized':True,'allowed':'research design / numerical implementation / independent artificial validation / outcome-blind contract and geography checks','unit62_execution_authorized':False,'real_data_correlation_authorized':False,'real_data_model_fitting_authorized':False,'new_substantive_variables_authorized':False,'additional_clustering_authorized':False,'git_write_authorized':False,'final_statistical_contract_approved':False})
    save('unit61_validation_protocol.json',{'version':'1.0 frozen before synthetic optimizers','seed_base':61000,'tolerances':TOL,'synthetic_budget':BUDGET,'total_cap':200,'no_tolerance_relaxation_after_results':True,'normalization_error':'maxabs(analytic−numeric) / max(1,maxabs(analytic),maxabs(numeric)); report absolute max separately','finite_difference':'centered; step1e-5 × max(1,abs(parameter))','covariance_policy':'No pseudo-inverse, no eigen-clipping, no negative diagonal replacement; materialPSD/rank/conditioning failure blocks inference; tiny roundoff only recorded.','fit_status':'Optimizer success OR stationary score per weight1e-7 with positive well-conditioned curvature; record actual optimizer flag; divergent/abs parameter>25 or curvature/weight<=1e-10 rejects inference. Separation diagnostics not proof of general existence.','references':'Named primary papers and local installed source inspected; no new research data','reserved_decisions':['11 exact tests / model equations / kernel / bandwidth / inference / multiplicity / execution budget / actual research authorization']})
    save('execution_readiness.json',{'Unit61_authorized':True,'U58_pins_and_manifest_verified':True,'current_workspace_accepted':True,'old_approvalFalse_records_preserved':True,'only_synthetic_fit_execution':True})
    checkpoint('01_preflight',['historical protection','register framework','registries','synthetic validation','protocol','human handoff'])
    result=verify_history();checkpoint('02_history_frozen',['framework and Finding07','registries','methods','handoff']);print(result)
if __name__=='__main__':preflight()
