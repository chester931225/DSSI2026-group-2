"""Independent Unit 6.5A governance; never mutate the sealed B27 tree."""
from pathlib import Path
import json, hashlib, os, datetime, subprocess, time
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT/'finding/assets/taipei_chapter6_association_execution'
OUT=ROOT/'finding/assets/taipei_ppml_numerical_remediation_final_qualification'
REQUEST=Path('C:/Users/user/.codex/attachments/d4875399-aaac-41f6-816f-0bc100800019/Pasted text.txt')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def arrsha(a):
    a=np.asarray(a); return hashlib.sha256(str(a.dtype).encode()+str(a.shape).encode()+a.tobytes()).hexdigest()
def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def clean(v):
    if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [clean(x) for x in v]
    if isinstance(v,np.ndarray):return clean(v.tolist())
    if isinstance(v,(np.integer,np.bool_)):return v.item()
    if isinstance(v,(float,np.floating)):return float(v) if np.isfinite(v) else None
    return v
def write(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+'.pending');tmp.write_text(json.dumps(clean(v),ensure_ascii=False,indent=2),encoding='utf-8')
    for attempt in range(10):
        try:os.replace(tmp,p);break
        except PermissionError:
            if attempt==9:raise
            time.sleep(.2)  # File-lock retry only; never restart an optimizer.
def csv(name,rows):pd.DataFrame(rows).to_csv(OUT/name,index=False,encoding='utf-8')
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def oldmodel(mid):
    p=OLD/'models'/mid;m=read(p.with_suffix('.json'));assert sha(p.with_suffix('.npz'))==m['array_SHA']
    return m,dict(np.load(p.with_suffix('.npz'),allow_pickle=False))
def ids():return [x['model_id'] for x in read(OLD/'fit_attempt_ledger.json') if x['budget']!='synthetic']
def checkpoint(code,description,**kw):
    led=read(OUT/'attempt_ledger.json') if (OUT/'attempt_ledger.json').exists() else []
    v={'checkpoint':code,'description':description,'at_UTC':now(),'starting_checkpoint':'B27',
       'historical_real':174,'historical_qualified':126,'historical_synthetic':16,
       'new_synthetic':sum(x['scope']=='synthetic' for x in led),'new_real':sum(x['scope']=='real' for x in led),
       'synthetic_cap':4,'remediation_cap':48,'official_accepted_progress':.79,**kw}
    write(OUT/f'checkpoint_{code}.json',v);write(OUT/'unit65a_checkpoint.json',v)
def reserve(mid,scope,**kw):
    assert read(OUT/'unit65a_student_authorization.json')['execution_authorized']
    assert read(OLD/'latest_checkpoint.json')['checkpoint']=='B27'
    p=OUT/'attempt_ledger.json';led=read(p) if p.exists() else []
    assert not any(x['model_id']==mid for x in led),'No second attempt, including interrupted attempts'
    assert sum(x['scope']==scope for x in led)<(4 if scope=='synthetic' else 48)
    if scope=='real':
        eligible=pd.read_csv(OUT/'unit65a_eligible_remediation_registry.csv')
        assert mid in set(eligible.loc[eligible.eligible,'model_id'])
        assert read(OUT/'unit65a_synthetic_method_validation.json')['gate_passed']
        m,_=oldmodel(mid);assert m['family']=='PPML' and not m['diagnostics']['finite_reliable_point']
    led.append({'fit_id':('SYN-' if scope=='synthetic' else 'REM-')+mid,'model_id':mid,'scope':scope,
                'status':'reserved_before_optimizer','charged_attempts':1,'started_UTC':now(),**kw});write(p,led)
def finish(mid,**kw):
    p=OUT/'attempt_ledger.json';led=read(p);r=next(x for x in led if x['model_id']==mid);r.update(finished_UTC=now(),**kw);write(p,led)

def preflight():
    if (OUT/'protected_artifact_registry.json').exists():return
    # Snapshot before any task mutation; raw, processed, findings, code and reports.
    files={}
    for folder in ['data/raw','data/processed','data/code','finding','report']:
        for p in (ROOT/folder).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and OUT not in p.parents and not p.name.startswith('unit65a_'):
                files[p.relative_to(ROOT).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}
    manifest=read(OLD/'delivery_manifest.json')['files'];bad=[]
    for rel,v in manifest.items():
        p=ROOT/rel
        if not p.exists() or sha(p)!=v['sha256'] or p.stat().st_size!=v['bytes']:bad.append(rel)
    assert not bad,('Historical B27 mismatch',bad)
    assert sha(OLD/'delivery_manifest.json')=='a45ae9c7e7a8ff566a654157a4774eaa8cf1ce5ffb2c61ad340122addcf53a87'
    assert read(OLD/'latest_checkpoint.json')['checkpoint']=='B27'
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'PROJECT_before_unit65a.bin').write_bytes((ROOT/'PROJECT.md').read_bytes())
    (OUT/'authorized_request.txt').write_bytes(REQUEST.read_bytes())
    write(OUT/'protected_artifact_registry.json',{'files':files,'scope':'Observed current baseline, separate from historical expected pins','B27_expected_manifest_SHA':'a45ae9c7e7a8ff566a654157a4774eaa8cf1ce5ffb2c61ad340122addcf53a87','B27_manifest_checked':len(manifest),'historical_mismatches':bad,'PROJECT_only_prior_update_exception':True})
    git={k:subprocess.check_output(['git',*v],cwd=ROOT,text=True,encoding='utf-8').strip() for k,v in {'branch':['branch','--show-current'],'HEAD':['rev-parse','HEAD'],'cached_origin_main':['rev-parse','origin/main'],'status':['status','--short'],'staged':['diff','--cached','--name-only'],'tracked_diff':['diff','--stat']}.items()}
    write(OUT/'workspace_preflight.json',git)
    auth={'execution_authorized':True,'source':'Explicit student Unit6.5A attachment','request_SHA':sha(REQUEST),'synthetic_cap':4,'remediation_cap':48,'historical_real':174,'core_cap':171,'topology_cap':4,'combined_ceiling':223,'actual_possible_total':222,'refit_qualified':False,'new_data':False,'NB2':False,'new_inference_methods':False,'Chapter7':False,'Git_writes':False}
    write(OUT/'unit65a_student_authorization.json',auth)
    write(OUT/'unit63_final_student_review.json',{'approved':True,'core_models':32,'topology_models':3,'source_request_SHA':sha(REQUEST),'scope':'Numerical point estimates and stated limits; formal inference remains NA','professor_team_acceptance':False})
    write(OUT/'chapter6_batch_student_review.json',{'technical_delivery_accepted':True,'Yellow_accepted':True,'unit64_final_acceptance':False,'unit65_final_acceptance':False,'official_progress':.79,'B27_history_not_overwritten':True})
    checkpoint('R00','B27 recovered and manifest verified');checkpoint('R01','Historical files frozen',protected_files=len(files));checkpoint('R02','Unit63 explicitly student accepted; progress79%')
    print('Preflight',len(files),'protected;',len(manifest),'B27 pins match')

if __name__=='__main__':preflight()
