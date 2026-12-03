"""Unit 6.3–6.5: fixed registry, append-only attempts, immutable input bindings.

Run from project root. No optimizer is invoked by this module's preflight.
"""
from pathlib import Path
import hashlib, json, subprocess, sys, datetime, os, time
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'finding/assets/taipei_chapter6_association_execution'
U61 = ROOT/'finding/assets/taipei_association_research_design_method_validation'
U62 = ROOT/'finding/assets/taipei_correlation_exploratory_association'
PROTOCOL = U62/'chapter6_association_protocol_approved_v1_0.json'
PROTOCOL_SHA = '0590f9630e8216cdaf31c3bbb4ee991fb4a7d3dfe9177f92eac1f1df0ef30abf'
REQUEST = Path('C:/Users/user/.codex/attachments/20e62c76-f57e-4cfb-a557-5e5b4b0e6b11/Pasted text.txt')
DIRS = {'6.3':'taipei_accident_composition_conditional_association',
        '6.4':'taipei_accident_burden_conditional_association',
        '6.5':'taipei_spatial_inference_robustness_analysis'}
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def clean(x):
    if isinstance(x,dict): return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return [clean(v) for v in x]
    if isinstance(x,np.ndarray): return clean(x.tolist())
    if isinstance(x,np.generic): return clean(x.item())
    if isinstance(x,float) and not np.isfinite(x): return None
    if isinstance(x,Path): return str(x)
    return x
def write(p,x):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(clean(x),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8')
    for attempt in range(10):
        try:tmp.replace(p);break
        except PermissionError:
            if attempt==9:raise
            time.sleep(.2)  # IO lock retry only; never an optimizer retry.
def read(p): return json.loads(Path(p).read_text('utf8'))
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf8').strip()
def protocol():
    assert sha(PROTOCOL)==PROTOCOL_SHA,'Approved protocol changed'
    return read(PROTOCOL)
def primary_ids():return [x['model_id'] if isinstance(x,dict) else x for x in protocol()['primary_models']]
def checkpoint(code,description,**extra):
    ledger=read(OUT/'fit_attempt_ledger.json') if (OUT/'fit_attempt_ledger.json').exists() else []
    done=[r['model_id'] for r in ledger if r['status']=='completed']
    models=[m['model_id'] for m in protocol()['model_registry']]
    covariance=read(OUT/'covariance_operation_ledger.json') if (OUT/'covariance_operation_ledger.json').exists() else []
    attempted={r['model_id'] for r in ledger}
    x={'checkpoint':code,'description':description,'at_UTC':now(),**balance(),
       'completed_units':[],'completed_model_IDs':done,'attempted_model_IDs':sorted(attempted),
       'failed_no_retry_model_IDs':[r['model_id'] for r in ledger if r['status'].startswith('failed')],
       'pending_core_model_IDs':[m for m in models if m not in attempted],
       'covariance_only_completed':len(covariance),'covariance_only_remaining':63-len(covariance),
       'saved_result_SHA':{r['model_id']:r.get('array_SHA') for r in ledger if r.get('array_SHA')},
       'student_acceptance_of_new_results':False,'professor_team_acceptance':False,
       'current_fit_qualifications':{r['model_id']:r['status'] for r in ledger},**extra}
    write(OUT/f'checkpoint_{code}.json',x);write(OUT/'latest_checkpoint.json',x);write(OUT/'chapter6_batch_checkpoint.json',x)
def balance():
    p=OUT/'fit_attempt_ledger.json';a=read(p) if p.exists() else []
    counts={k:sum(v['budget']==k for v in a) for k in ['core','topology','synthetic']}
    caps={'core':171,'topology':4,'synthetic':16 if (OUT/'additional_synthetic_budget_approval.json').exists() and read(OUT/'additional_synthetic_budget_approval.json')['additional_attempts_authorized']==8 else 8}
    return {'attempts':counts,'caps':caps,'remaining':{k:c-counts[k] for k,c in caps.items()}}
def start_attempt(mid,budget,spec,sample_hash):
    p=OUT/'fit_attempt_ledger.json';a=read(p) if p.exists() else []
    assert not any(x['model_id']==mid for x in a),f'Existing attempt, cannot retry {mid}'
    caps=balance()['caps']; assert balance()['attempts'][budget]<caps[budget]
    if budget=='core': assert mid in {x['model_id'] for x in protocol()['model_registry']}
    if budget=='topology': assert mid in ['EXT-I2-intersection','EXT-I3-intersection','EXT-I2-JU-intersection']
    row={'model_id':mid,'budget':budget,'started_UTC':now(),'status':'started_charged',
         'specification':spec,'sample_sha256':sample_hash,'optimizer':'BFGS (OLS analytic solve counted as model estimate)',
         'initialization':'single all-zero vector; no restart'}
    a.append(row);write(p,a)
def finish_attempt(mid,**status):
    p=OUT/'fit_attempt_ledger.json';a=read(p);r=next(x for x in a if x['model_id']==mid)
    r.update(clean(status));r['finished_UTC']=now();write(p,a)
def preflight():
    if (OUT/'workspace_preflight.json').exists():
        print('Existing preflight retained; no reset');return
    OUT.mkdir(parents=True,exist_ok=True)
    a=protocol();pins={str(PROTOCOL.relative_to(ROOT)):PROTOCOL_SHA,**a['fixed_inputs'],**a['implementation_SHA']}
    pins.update({str((U61/k).relative_to(ROOT)):v for k,v in a['core_contracts'].items()})
    pins['finding/assets/taipei_correlation_exploratory_association/delivery_manifest.json']='4ee7cda79ee199b2759c5cbd07c1a1ff770c2f78ee0d3c3c4a80e2d820d83ad5'
    pins['finding/assets/taipei_historical_osm_topology_intersection_construction/continuation/full_city/delivery_manifest_city.json']='4938b05634cd5e65ceaf05d7751f1ae74a6181691be6a9fa30869da59847dc4d'
    for p,h in pins.items(): assert sha(ROOT/p)==h,p
    # All existing deliverables protected, including prior uncommitted work.
    protected={}
    for top in ['data','finding','report']:
        for p in (ROOT/top).rglob('*'):
            if not p.is_file() or any(k in p.parts for k in ['temp','__pycache__']):continue
            if OUT in p.parents or p.name.startswith('chapter6_batch_'):continue
            protected[str(p.relative_to(ROOT))]={'bytes':p.stat().st_size,'sha256':sha(p)}
    (OUT/'PROJECT_before_batch.bin').write_bytes((ROOT/'PROJECT.md').read_bytes())
    g={'HEAD':git('rev-parse','HEAD'),'branch':git('branch','--show-current'),
       'cached_origin_main':git('rev-parse','origin/main'),'staged':git('diff','--cached','--name-only'),
       'tracked_diff':git('diff','--stat'),'status':git('status','--porcelain')}
    assert not g['staged'],'Do not alter existing stage'
    write(OUT/'workspace_preflight.json',{'at_UTC':now(),'git':g,'fixed_pins':pins,'protected':protected,
        'request_sha256':sha(REQUEST),'request_bytes':REQUEST.stat().st_size,'research_fits_at_start':0})
    (OUT/'authorized_request.txt').write_bytes(REQUEST.read_bytes())
    write(OUT/'chapter6_batch_authorization.json',{'source':'Current explicit Chapter 6 Batch Execution attachment',
      'source_SHA':sha(REQUEST),'prior_units_final_student_acceptance':True,
      'revision3_framework_title_approved':True,'Units63_64_65_execution_authorized':True,
      'unit_transition':'technical gate; no renewed permission required for authorized continuation',
      'new_result_student_acceptance':False,'professor_team_acceptance':False,
      'core_cap':171,'supplemental_topology_cap':4,'real_total_cap':175,'new_synthetic_cap':8,
      'original_historical_plan':175,'NB2_deferred':4,'covariance_only':63,'LODO':84,
      'no_Git_write':True,'no_new_source_GIS_environment_security':True,'stop_after_B27':True,
      'official_progress':.74,'Unit7_9_authorized':False,'new_Finding_approval':False})
    write(OUT/'active_exact_model_registry.json',{'original_approved_protocol_SHA':PROTOCOL_SHA,
      'original_nested_false_flags':'Historical metadata; current execution authorization is versioned in this batch only',
      'models':a['model_registry'],'primary_models':a['primary_models'],'primary11':a['primary11']})
    write(OUT/'implementation_scale_and_inference_contract.json',{
      'frozen_before_new_outcome_fits':True,'optimizer':'existing BFGS helper; zero init; frozen tolerances unchanged',
      'computational_X':'continuous X divided by fixed reporting increment; no centering, no learned scaler; intercept/FE unchanged',
      'increments':{**a['effect_display_increments'],'mean_monthly_population':1000,'osm_road_length_km':5,
                    'osm_major_road_length_km':1,'osm_junction_nodes_per_road_km':1,'osm_junction_node_density':100},
      'log_area':'unscaled log(fixed km2); free coefficient where exact registry requires',
      'parameter_transform':'beta_raw=theta/increment; H_raw=D H_scaled D; scores_raw=scores_scaled D; preserve full category blocks',
      'AME':'primary equal eligible villages, including weighted objective models; own-N average separately labelled',
      'spatial_candidate':'Wendland1000, no result-based bandwidth selection',
      'inference_qualification':'Numerical matrix validity is necessary but insufficient. Weak spatial dependence/increasing-domain approximation remains an explicit unverified substantive assumption for this fixed single city. Candidate asymptotic intervals/tests, if shown, must be labelled conditional on that assumption, with formal admissibility assessed and recorded separately in Unit6.5.',
      'topology_inference':'point summaries only; no extra covariance operations or iid significance',
      'no_retries':True,'finite_change':'same X/FE/offset except x+one fixed increment; record city/district support exceedance',
      'synthetic_seed':61300,'synthetic_X':'n456, synthetic 12 groups, 5 independent continuous variables, one extra supplemental X; no Taipei outcome or X used'})
    write(OUT/'fit_attempt_ledger.json',[])
    checkpoint('B00','Resume and immutable preflight complete',protected_files=len(protected))
    checkpoint('B01','Current explicit prior student acceptance recorded')
    checkpoint('B02','171 exact IDs, independent topology budget and existing input SHA frozen')
    print('Preflight saved',len(protected),'protected files',balance())

if __name__=='__main__': preflight()
