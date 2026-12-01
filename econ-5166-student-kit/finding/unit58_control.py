"""Unit 5.8 controls. No network, GIS, Git mutation or research estimator."""
from pathlib import Path
import hashlib, json, subprocess, datetime
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'finding/assets/taipei_research_framework_transition_pre_association_audit'
DATA = ROOT/'data/processed/association'
U57 = ROOT/'finding/assets/taipei_clustering_design_reassessment'
PROMPT = Path('C:/Users/user/.codex/attachments/b8bb2143-2e48-4c1f-ab27-d34edadde578/Pasted text.txt')
PINS = {'data/processed/taipei_final_analytical_annual.csv':'b2a6e14d945555b1fa3c4f01d7eadbe38cda4b537cd4327fb16e368fa29d74e6','data/processed/taipei_final_analytical_pooled.csv':'ce31390a3af8d941e93b0f150f377f01772b7d748aa75756ef66c8d55a4022e2','data/processed/taipei_final_analytical_annual_schema.json':'06c3979a676d6124a4fa2db8d7e0cea8129ccec1211947d15750408ee952d8ca','data/processed/taipei_final_analytical_pooled_schema.json':'471c04ca171adc5d49e2a2647460b9d3e896acb1a5088ccccb86bfe5ea95227e','data/processed/taipei_feature_registry.json':'57c36e5572be721de86dabe992be2a0e0828893bab493c6ae104884cd062309c','finding/assets/taipei_clustering_design_reassessment/delivery_manifest.json':'95550b9290a49242ce1491697b9de320bc157e85675ba8cb0322ac419bf2efa2'}
FP = {'A-M03-K3':'7939b174034c488e651596a772f1a0fa811b8482543f0846403536cfb2a55a3d','A-M04-K2':'afd07b8b11be16ff61bed3b99cba8684946f83b80ee232e6b6bece38be5b5ed8','B-M04-K2':'f6259ef70904e66cbf46811d73768f6d664a54029d2003256f22e3d3e1f83c04'}
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def read(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def normal(x):
    if isinstance(x,Path):return x.as_posix()
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError(type(x).__name__)
def write(p,x):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    assert p.is_relative_to(OUT) or p.is_relative_to(DATA),p
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2,default=normal,allow_nan=False)+'\n',encoding='utf-8')
def save(name,x):write(OUT/name,x)
def git(*args):
    assert args[0] in {'status','diff','rev-parse','ls-files','remote'},args
    return subprocess.check_output(['git',*args],cwd=ROOT,encoding='utf-8',errors='replace').strip()
def gitstate():
    return {'branch':git('rev-parse','--abbrev-ref','HEAD'),'HEAD':git('rev-parse','HEAD'),'cached_origin_main':git('rev-parse','origin/main'),'stage':git('diff','--cached','--name-only'),'tracked_diff':git('diff','--name-only'),'status':git('status','--short'),'git_writes':0,'live_remote':'Unverified; no fetch'}
def authorize(action,state=None):
    state={'authorized':True,'source_ok':True,'model_ok':True} if state is None else state
    if not all(state.get(k,False) for k in ['authorized','source_ok','model_ok']):raise PermissionError('authorization/source/model gate')
    if action not in {'audit','materialize_existing','synthetic_api','document','qualified_finding05_06'}:raise PermissionError(action)
    return True
def checkpoint(stage,remaining):
    completed={p.relative_to(ROOT).as_posix():sha(p) for p in OUT.iterdir() if p.is_file() and p.name not in {'unit58_checkpoint.json','delivery_manifest.json'} and not p.name.startswith('checkpoint_')}
    completed.update({p.relative_to(ROOT).as_posix():sha(p) for p in DATA.iterdir() if p.is_file()})
    x={'stage':stage,'completed_tasks':stage,'remaining_tasks':remaining,'fixed_input_SHA':PINS,'completed_artifact_SHA':completed,'original_clustering_refits':0,'actual_research_model_fits':0,'synthetic_api_fit_calls':read(OUT/'synthetic_method_smoke_tests.json').get('fit_calls',0) if (OUT/'synthetic_method_smoke_tests.json').exists() else 0,'blocking_issues':[],'next_allowed_task':remaining[0] if remaining else 'STOP; Unit6.1 requires new authorization','recovery':'Verify hashes; do not repeat completed successful work','time':datetime.datetime.now().isoformat()}
    save('checkpoint_'+stage+'.json',x);save('unit58_checkpoint.json',x)
def verify_protected():
    x=read(OUT/'protected_artifact_registry.json')
    bad=[p for p,h in x['observed_baseline'].items() if p!='PROJECT.md' and (not (ROOT/p).exists() or sha(ROOT/p)!=h)]
    assert not bad,bad
    for p,h in x['historical_expected'].items():
        if p!='PROJECT.md':assert sha(ROOT/p)==h,p
    for p,h in PINS.items():assert sha(ROOT/p)==h,p
    return {'observed_files':len(x['observed_baseline']),'historical_expected':len(x['historical_expected']),'all_unchanged_except_authorized_PROJECT':True}
def preflight():
    OUT.mkdir(parents=True,exist_ok=True);DATA.mkdir(parents=True,exist_ok=True)
    if (OUT/'protected_artifact_registry.json').exists():return verify_protected()
    for p,h in PINS.items():assert sha(ROOT/p)==h,p
    old=read(U57/'protected_previous_artifacts.json');manifest=read(U57/'delivery_manifest.json')
    for v in manifest['files']:
        assert sha(ROOT/v['path'])==v['sha256'],v['path']
    paths=git('ls-files','--cached','--others','--exclude-standard','-z').split('\0')
    # Git output is relative to the project directory. Exclude this newly created unit.
    paths=[p for p in paths if p and (ROOT/p).is_file() and not (p.startswith('finding/unit58_') or 'taipei_research_framework_transition_pre_association_audit' in p or p.startswith('data/processed/association/') or 'unit58' in p)]
    observed={p:sha(ROOT/p) for p in paths}
    save('protected_artifact_registry.json',{'observed_baseline':observed,'observed_not_replacement_for_expected':True,'historical_expected':old['historical_expected'],'U57_manifest_expected':PINS['finding/assets/taipei_clustering_design_reassessment/delivery_manifest.json'],'U57_manifest_records':len(manifest['files']),'PROJECT_only_mutable_previous_file':True})
    save('workspace_preflight.json',{'git':gitstate(),'prompt_sha256':sha(PROMPT),'expected':PINS,'repo_remote_configured':bool(git('remote')),'format':'Python/Jupyter; Traditional Chinese; Mode A','no_new_packages_or_security_changes':True})
    save('unit58_student_approval.json',{'source':'Explicit user Unit5.8 attachment','source_sha256':sha(PROMPT),'unit58_execution_authorized':True,'framework_f_plus_direction_approved':True,'finding05_student_approved':True,'finding06_student_approved':True,'scope':'qualified_original_model_scope','unit61_execution_authorized':False,'chapter6_execution_authorized':False,'git_write_authorized':False})
    save('unit57_final_student_review.json',{'technical_outputs_accepted':True,'source':'Unit5.8 explicit student attachment','four_errata_to_audit':True,'architecture':'F+ direction accepted; complete Revision3.0 pending','chapter5_final_acceptance':False})
    save('unit58_research_protocol.json',{'version':'1.0 before materialization','allowed':['versioned framework and qualified approvals','all existing variable inventory','S0 456/912 association layers; exact existing definitions','numerator/denominator/scale audits','descriptive gaps; no B to A/C association','installed API inspection and synthetic-only tests'],'forbidden':['new substantive variables','GIS/download/install','new clustering/refit','real research regression','B to A/C correlations/VIF/scatter','formal method selection','Chapter6 execution','Git writes'],'fixed_sources':PINS,'all_model_inclusion_approved':False,'synthetic_data_separate':True,'no_effect_or_significance_selection':True,'stop':'Unit5.8 completion then STOP'})
    save('execution_readiness.json',{'authorized':True,'source_pins_verified':True,'U57_manifest_verified':True,'original_outputs_protected':True,'proceed_unit58_only':True})
    checkpoint('01_preflight',['historical freeze','framework','data audits','methods','verification','handoff'])
    result=verify_protected();checkpoint('02_history_frozen',['framework','data audits','methods','verification','handoff']);return result
if __name__=='__main__':print(preflight())
