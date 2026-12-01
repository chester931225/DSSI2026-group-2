"""Two-stage authorization, immutable inputs and finite candidate-fit accounting."""
from pathlib import Path
import json,hashlib,os,sys,subprocess,time
from datetime import datetime,timezone
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'finding/assets/taipei_clustering_design_reassessment'
FAMILIES={'T5':5,'T24':24,'C4':4,'TC20':20};KS=[2,3,4]
F=['morning_peak_ratio','evening_peak_ratio','late_night_ratio','weekend_ratio','intersection_ratio','rear_end_ratio','side_collision_ratio','pedestrian_collision_ratio']
COLLISION=['Rear-end','Side collision','Pedestrian proxy','Other valid'];TIME=['06-09','09-17','17-19','19-22','22-06'];HOURS=[3,8,2,3,8]
MASTER=ROOT/'finding/assets/taipei_chapter5_overnight_execution'
EXPECTED_MASTER='8a304adb665d34891e34de48288524041a32aa9e3d42f6facb057a88821e0a7e'
FP={'A-M03-K3':'7939b174034c488e651596a772f1a0fa811b8482543f0846403536cfb2a55a3d','A-M04-K2':'afd07b8b11be16ff61bed3b99cba8684946f83b80ee232e6b6bece38be5b5ed8','B-M04-K2':'f6259ef70904e66cbf46811d73768f6d664a54029d2003256f22e3d3e1f83c04'}
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text('utf8'))
def clean(x):
 import pandas as pd
 if isinstance(x,dict):return {str(k):clean(v) for k,v in x.items()}
 if isinstance(x,(list,tuple,np.ndarray)):return [clean(v) for v in x]
 if isinstance(x,(np.bool_,)):return bool(x)
 if isinstance(x,(np.integer,)):return int(x)
 if isinstance(x,(float,np.floating)):return float(x) if np.isfinite(x) else None
 if x is pd.NA:return None
 return x
def write(path,x):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_name(path.name+'.partial');tmp.write_text(json.dumps(clean(x),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8',newline='\n')
 for attempt in range(3):
  try:os.replace(tmp,path);return
  except PermissionError:
   if attempt==2:raise
   time.sleep(.15*(attempt+1))
def save(name,x):write(OUT/name,x)
def log(event,**kw):
 with (OUT/'unit57_execution_log.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(clean({'utc':datetime.now(timezone.utc).isoformat(),'event':event,**kw}),ensure_ascii=False)+'\n')
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf8').strip()
def verify_previous():
 p=read(OUT/'protected_previous_artifacts.json')
 for rel,h in p['files'].items():assert (ROOT/rel).is_file() and sha(ROOT/rel)==h,'Previous artifact changed: '+rel
 return len(p['files'])
def checkpoint(stage,completed,remaining,files=(),blocking=()):
 ledger=read(OUT/'unit57_fit_ledger.json') if (OUT/'unit57_fit_ledger.json').exists() else {'fits':[]}
 item={'stage':stage,'completed':completed,'remaining':remaining,'next_authorized_work':remaining,'blocking_issues':list(blocking),'fit_calls':len(ledger['fits']),'initialization_starts':sum(x['n_init'] for x in ledger['fits']),'fixed_inputs_sha256':sha(OUT/'protected_previous_artifacts.json'),'completed_outputs':{Path(p).relative_to(ROOT).as_posix():sha(p) for p in files if Path(p).is_file()},'latest_valid_recovery':f'checkpoint_{stage}.json'}
 save(item['latest_valid_recovery'],item);save('latest_checkpoint.json',{'file':item['latest_valid_recovery'],'sha256':sha(OUT/item['latest_valid_recovery']),'stage':stage,'fit_calls':len(ledger['fits']),'next_authorized_work':remaining});log('checkpoint',stage=stage,fit_calls=len(ledger['fits']))
def authorize(action='audit',family=None,k=None,fit_id=None,_approved=None):
 approved=read(OUT/'unit57_student_approval.json')['unit57_execution_authorized'] if _approved is None else _approved
 if not approved:raise ValueError('Missing Unit5.7 approval')
 if action not in ['audit','prepare','candidate_fit','evaluate','external_shortlist','deliver']:raise ValueError('Unauthorized action: '+action)
 if family is not None and family not in FAMILIES:raise ValueError('Unapproved feature family')
 if k is not None and k not in KS:raise ValueError('Unapproved K')
 if action=='candidate_fit':
  reg=read(OUT/'candidate_model_experiment_registry.json');allowed={x['fit_id']:x for x in reg['fits']}
  if fit_id not in allowed or allowed[fit_id]['family']!=family or allowed[fit_id]['k']!=k:raise ValueError('Unregistered fit')
  ledger=read(OUT/'unit57_fit_ledger.json');ids=[x['fit_id'] for x in ledger['fits']]
  if fit_id in ids:raise ValueError('Fit already completed: restore parameters instead')
  if len(ids)>=396:raise ValueError('Fit budget exhausted')
  assert sha(OUT/'unit57_research_protocol.json')==reg['phase1_protocol_sha256']
 if action=='external_shortlist' and not (OUT/'candidate_model_shortlist.json').is_file():raise ValueError('External values before shortlist freeze')
 return True
def preflight():
 assert not (OUT/'latest_checkpoint.json').exists(),'Already initialized: recover latest checkpoint'
 assert sha(MASTER/'delivery_manifest.json')==EXPECTED_MASTER
 manifest=read(MASTER/'delivery_manifest.json')
 for x in manifest['files']:assert sha(ROOT/x['path'])==x['sha256'] and (ROOT/x['path']).stat().st_size==x['bytes'],x['path']
 prior=read(MASTER/'protected_artifact_registry.json');fixed=prior['fixed_historical_expected'];
 for p,h in fixed.items():assert sha(ROOT/p)==h,p
 for p,h in prior['files'].items():assert sha(ROOT/p)==h,p
 models=read(ROOT/'finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json')['models']
 for mid,fp in FP.items():assert models[mid]['model_fingerprint']==fp
 allpaths=git('ls-files','--cached','--others','--exclude-standard').splitlines();files={}
 for rel in allpaths:
  p=ROOT.parent/rel if rel.startswith('econ-5166-student-kit/') else ROOT/rel
  if p.is_file() and p.is_relative_to(ROOT) and p!=ROOT/'PROJECT.md' and p!=Path(__file__):files[p.relative_to(ROOT).as_posix()]=sha(p)
 OUT.mkdir(parents=True,exist_ok=True);save('protected_previous_artifacts.json',{'files':files,'historical_expected':fixed,'historical_expected_count':len(fixed),'prior_master_expected_sha256':EXPECTED_MASTER,'prior_master_checked_records':len(manifest['files']),'PROJECT_only_mutable_previous_file':True})
 save('workspace_preflight.json',{'branch':git('branch','--show-current'),'HEAD':git('rev-parse','HEAD'),'cached_origin_main':git('rev-parse','refs/remotes/origin/main'),'staged':git('diff','--cached','--name-only'),'working_tree':git('status','--porcelain=v1','--untracked-files=all'),'remote_push':'not verified; no fetch','PROJECT_initial_sha256':sha(ROOT/'PROJECT.md')})
 temp=ROOT/'data/temp/unit57';temp.mkdir(parents=True,exist_ok=True);(temp/'PROJECT_initial.md').write_bytes((ROOT/'PROJECT.md').read_bytes())
 attachment=Path('C:/Users/user/.codex/attachments/cf3c1b91-b7d0-4357-84e7-f364889e2262/Pasted text.txt')
 save('unit57_student_approval.json',{'unit57_execution_authorized':True,'source_sha256':sha(attachment),'old_Chapter5_technical_inputs_accepted':True,'chapter5_final_student_approval':False,'new_primary_model_approved':False,'new_comparison_model_approved':False,'new_clustering_architecture_approved':False,'finding05_approved':False,'finding06_approved':False,'chapter6_execution_authorized':False,'git_write_authorized':False,'teacher_whole_team_acceptance':'unconfirmed'})
 save('unit57_research_protocol.json',{'phase':1,'frozen_before_accident_audit':True,'research_question':'Conceptually coherent typologies: interpretability vs information/separation/stability; no assumption of improvement','families':FAMILIES,'K':KS,'primary_alpha':10,'raw_alternative_alpha':0,'prior':'training-village equal mean composition only','transform':'sqrt composition; no cellwise Scaler; Euclidean distance=sqrt(2)*Hellinger','T5_hour_sets':[[6,7,8],list(range(9,17)),[17,18],[19,20,21],[22,23,0,1,2,3,4,5]],'collision_contract':'13 rear;16 side;1-9 pedestrian proxy;other known valid codes; unknown not Other','sample':'Saved S0 unique first-party record IDs; original R20 include; 456 fixed villages; no GIS rematch','fit_budget':{'main':12,'alpha0':12,'subsample30':360,'2024_train':12,'total':396,'n_init_per_fit':20},'K1':'analytic mean, no fitting','bootstrap20':'within-village empirical records with replacement; equivalent joint categorical resampling; fixed centers/pi, no fit','annual':'2024 training and pi only;2025 prediction no fit','subsample30':'80% without replacement; seed57001..57030; pi from sample only; positive-overlap alignment; preserve unmatched','lowN':[10,20],'evaluation_spaces':['Original frozen standardized A8','sqrt raw T5','sqrt raw C4','sqrt raw TC20','original intersection ratio','raw joint minus product margins'],'common_sample':'intersection positive family denominators and finite frozen A8/location; same IDs/scales for every model; report native separately','evaluation_alpha10_supplement':True,'shortlist':'One per family; a second only if unresolved trade-off, no external selection. Primary recommendation minimizes K among technically valid models with min cluster>=max(10,2%N), native Silhouette within .02 of family best and subsample medianARI within .05 of family best; if none jointly qualifies, retain explicit Pareto candidates max2. Describe profiles/heterogeneity before any external comparison. Numerical windows are transparent exploratory screening, not human approval.','representative_cases':'closest own centroid and smallest absolute distance margin per cluster, ties village_id; provisional labels only','external':'shortlist only; 5 coreB+4burden; no B2/B3full/Chapter6 relation; all group pairs ddof1 pooledSMD, common20 bins ECDF','weights_priority':{'concept':.25,'interpretability':.25,'stability':.20,'information':.15,'separation':.10,'external':.05},'no_weighted_total_score':True,'rubric':['Strong','Moderate','Limited','Not assessable'],'noncompensatory':'verifiable concept/denominators, interpretable full profiles, reliable enough for claim, no causal labels, explicit losses, allresults saved, preserve originals','forbidden':['refit original models','new feature family','K5+','external clustering','external tuning','independence test/pvalues/CI','Chapter6','fullChapter5rerun','newdata/GIS','Gitwrite']})
 save('unit57_evaluation_protocol.json',{'phase1_sha256':sha(OUT/'unit57_research_protocol.json'),'BSS_TSS':'same IDs/features/scale per space; TSS=WSS+BSS; TSS0 ->NA; analytic K1 retention0','loss':'reference retention minus candidate retention in pp; K2 vs M04/K3 vs M03 primary; K4 separate','A8_correlation':'raw/smoothed Pearson/Spearman, pairwise validN; no p/CI','joint':'P/time-margin/collision-margin same joint valid denominator; conditional row/column fractions and TV=.5sum|P-product|; no independence inference','uncertainty':'finite empirical perturbations not iid CI or true membership probability','withheld':'same-source description, not independent validation','concept_vs_mechanism':'marginal coexistence not eventwise interaction or causal mechanism'})
 save('unit57_candidate_model_registry.json',{'status':'phase1 permitted families only; exact executable fits frozen after audit','families':FAMILIES,'namespace':'U57-*','historical_models_protected':FP,'new_formal_adoption':False})
 save('unit57_fit_ledger.json',{'fits':[],'maximum':396,'maximum_initialization_starts':7920});save('execution_readiness.json',{'phase1_frozen':True,'phase2_frozen':False,'fit_allowed':False,'original_models_refit_allowed':False,'preflight_previous_files':len(files),'historical_expected':len(fixed),'fit_calls':0})
 checkpoint('preflight','Previous manifest, fixed data/models, all prior files and phase1 method verified','Accident-level validity/denominator/sparsity audit then freeze executable registry',[OUT/'unit57_research_protocol.json']);print('Unit57 preflight:',len(files),'protected;',len(fixed),'expected; phase1 frozen;fit0')
if __name__=='__main__':preflight()
