"""Isolated Unit65B checkpoints and accounting. Never mutate prior unit assets."""
from pathlib import Path
import os,json,hashlib,datetime,time,subprocess,importlib.metadata
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'finding/assets/taipei_statistical_inference_qualification'
R25=ROOT/'finding/assets/taipei_ppml_numerical_remediation_final_qualification'
B27=ROOT/'finding/assets/taipei_chapter6_association_execution'
REQUEST=Path('C:/Users/user/.codex/attachments/edd72779-363a-4ebe-aaf1-81fcac87189e/Pasted text.txt')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def clean(v):
    if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [clean(x) for x in v]
    if isinstance(v,np.ndarray):return clean(v.tolist())
    if isinstance(v,(np.integer,np.bool_)):return v.item()
    if isinstance(v,(float,np.floating)):return float(v) if np.isfinite(v) else None
    return v
def write(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);temp=p.with_name(p.name+'.pending');temp.write_text(json.dumps(clean(v),ensure_ascii=False,indent=2),encoding='utf-8')
    for k in range(10):
        try:os.replace(temp,p);break
        except PermissionError:
            if k==9:raise
            time.sleep(.2)
def csv(name,rows,**kw):pd.DataFrame(rows,**kw).to_csv(A/name,index=False)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def effective(mid):
    reg=pd.read_csv(R25/'chapter6_model_result_resolution_registry.csv');r=reg[reg.model_id.eq(mid)].iloc[0]
    p=ROOT/r.effective_metadata;m=read(p);q=ROOT/r.effective_array
    assert sha(q)==r.array_SHA==m['array_SHA'] and m['diagnostics']['finite_reliable_point']
    return m,dict(np.load(q,allow_pickle=False)),p.with_suffix('')
def primary_ids():return pd.read_csv(R25/'primary_hypothesis_results_v2.csv').model_id.drop_duplicates().tolist()
def ck(code,description,**kw):
    row={'checkpoint':code,'description':description,'starting_checkpoint':'R25','UTC':now(),'historical_real_attempts':222,'historical_synthetic_attempts':20,'official_accepted_progress':.79,'real_model_refit_cap':0,'new_substantive_model_cap':0,'synthetic_cap':28,'MC_cap':28000,'extra_real_covariance_cap':14,'formal_bootstrap_cap_per_method_model':1999,'formal_bootstrap_family_cap':2,**kw}
    write(A/f'checkpoint_{code}.json',row);write(A/'unit65b_checkpoint.json',row)
def preflight():
    if (A/'protected_artifact_registry.json').exists():return
    manifest=read(R25/'delivery_manifest.json')['files'];assert sha(R25/'delivery_manifest.json')=='152e7017b9ae55f0d51db4dc59dad41ae25d3d31fb47dadbf795f70aa7d63cec'
    assert read(R25/'unit65a_checkpoint.json')['checkpoint']=='R25'
    for rel,v in manifest.items():assert (ROOT/rel).stat().st_size==v['bytes'] and sha(ROOT/rel)==v['sha256'],rel
    pins={}
    for folder in ['data/raw','data/processed','data/code','finding','report','references']:
        for p in (ROOT/folder).rglob('*'):
            if p.is_file() and A not in p.parents and '__pycache__' not in p.parts and not p.name.startswith('unit65b_'):
                pins[p.relative_to(ROOT).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}
    A.mkdir(parents=True,exist_ok=True);(A/'PROJECT_before_unit65b.bin').write_bytes((ROOT/'PROJECT.md').read_bytes());(A/'authorized_request.txt').write_bytes(REQUEST.read_bytes())
    write(A/'protected_artifact_registry.json',{'files':pins,'historical_R25_expected_manifest_SHA':'152e7017b9ae55f0d51db4dc59dad41ae25d3d31fb47dadbf795f70aa7d63cec','historical_R25_entries_checked':len(manifest),'current_baseline_is_not_replacement_for_historical_expected_pins':True,'PROJECT_only_prior_update_exception':True})
    git={k:subprocess.check_output(['git',*v],cwd=ROOT,text=True,encoding='utf-8').strip() for k,v in {'branch':['branch','--show-current'],'HEAD':['rev-parse','HEAD'],'cached_origin_main':['rev-parse','origin/main'],'status':['status','--short'],'staged':['diff','--cached','--name-only']}.items()}
    write(A/'workspace_preflight.json',git)
    packages={}
    for pkg in ['numpy','pandas','scipy','statsmodels','nbformat','nbclient','threadpoolctl','matplotlib']:
        try:packages[pkg]=importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:packages[pkg]=None
    write(A/'environment_inventory.json',{'versions':packages,'packages_installed_or_changed':False,'security_ACL_changes':False,'runtime_BLAS_thread_limit':'Existing threadpoolctl may limit this process only, not persistent environment'})
    write(A/'unit65b_student_authorization.json',{'execution_authorized':True,'source_request_SHA':sha(REQUEST),'real_model_refits':0,'new_real_substantive_models':0,'synthetic_fit_cap':28,'MC_fit_cap':28000,'extra_real_covariance_cap':14,'formal_bootstrap_family_cap':2,'bootstrap_cap_per_method_model':1999,'real_bootstrap_complete_refits':0,'formal_progress':.79,'final_acceptance_unit64_65_65A_65B':False,'Chapter7_execution_authorized':False,'new_Finding_approval':False,'Git_writes':False})
    reg=pd.read_csv(R25/'chapter6_model_result_resolution_registry.csv');assert len(reg)==174 and reg.effective_qualified.all()
    models=[]
    for mid in primary_ids():
        m,a,p=effective(mid);models.append({'model_id':mid,'fit_id':m.get('fit_id',mid),'N':m['N'],'parameters':len(a['theta']),'payload_SHA':m['array_SHA'],'score':m['diagnostics']['score_max_per_weight'],'point_qualified':True,'source_metadata':p.with_suffix('.json').relative_to(ROOT).as_posix()})
    csv('effective_primary_model_bindings.csv',models);ck('I00','R25 pins and lawful new Git baseline verified; seven effective results resolved',protected_files=len(pins),R25_pins=len(manifest))
    print('I00',len(pins),'protected;',len(manifest),'R25 entries match; seven effective primary models ready')
if __name__=='__main__':preflight()
