"""Sequential, recoverable Chapter5 batch control. No statistical fitting."""
from pathlib import Path
import os,json,hashlib,sys,subprocess,copy
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]
MASTER=Path('finding/assets/taipei_chapter5_overnight_execution')
ASSETS={54:Path('finding/assets/taipei_accident_burden_comparison'),55:Path('finding/assets/taipei_external_comparison_robustness'),56:Path('finding/assets/taipei_external_profiles_research_findings')}
B5=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
B10=['residential_observed_share','commercial_observed_share','industrial_observed_share','educational_observed_share','park_green_observed_share','observed_signal_location_density','crosswalk_area_ratio','median_annotated_road_width','mrt_entrance_buffer_500m_ratio','mrt_entrance_density']
C4=['observed_accident_count','injuries_observed_sum','mean_injuries_per_accident','mean_annual_observed_accidents_per_fixed_km2'];V=B5+B10+C4
FP={'A-M03-K3':'7939b174034c488e651596a772f1a0fa811b8482543f0846403536cfb2a55a3d','A-M04-K2':'afd07b8b11be16ff61bed3b99cba8684946f83b80ee232e6b6bece38be5b5ed8','B-M04-K2':'f6259ef70904e66cbf46811d73768f6d664a54029d2003256f22e3d3e1f83c04'}
MANIFESTS={'taipei_final_cluster_selection_delivery':'ae81da7e62a68f54558fdd4b1144d6a4e5bab0b7e7e68b77fcd4b929b9a28e80','taipei_external_comparison_design_explainability':'b8f34b670f6ffb5466da4d5c383e33ab5bbf652a3e0200fe1bdaea616ebca731','taipei_gmm_probabilistic_clustering':'03ec73f3ea2ef51bd160ee1d4d88b9016afd2724bb97b072ea046da07b588e2a','taipei_population_road_network_comparison':'6678bd6cb8953978afc513f8c8ae23359623f0c1fc028eff368709d4631292da','taipei_land_use_transportation_facilities_comparison':'da405081bc44ac89435b7e275a02575ccfe5fc61ed723087bae540bf954ee2f4','taipei_land_use_data_enhancement_feasibility':'0ba9c475d1f03fac556f8a617fcfaf4f5951722da8b708cf8c1083a19c6495df'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text('utf8'))
def clean(x):
 import numpy as np
 if isinstance(x,dict):return {str(k):clean(v) for k,v in x.items()}
 if isinstance(x,(list,tuple,np.ndarray)):return [clean(v) for v in x]
 if isinstance(x,np.bool_):return bool(x)
 if isinstance(x,np.integer):return int(x)
 if isinstance(x,(float,np.floating)):return float(x) if np.isfinite(x) else None
 try:
  import pandas as pd
  if x is pd.NA:return None
 except ImportError:pass
 return x
def atomic(path,obj):
 path.parent.mkdir(exist_ok=True,parents=True);tmp=path.with_name(path.name+'.partial');tmp.write_text(json.dumps(clean(obj),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8',newline='\n');os.replace(tmp,path)
def save(unit,name,obj):atomic(ROOT/(MASTER if unit=='master' else ASSETS[unit])/name,obj)
def log(event,**details):
 p=ROOT/MASTER/'overnight_execution_log.jsonl';p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('a',encoding='utf8',newline='\n') as f:f.write(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'event':event,**clean(details)},ensure_ascii=False)+'\n')
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf8').strip()
def checkpoint(unit,stage,completed,next_allowed,outputs=()):
 st=read(ROOT/MASTER/'overnight_execution_state.json');records={str(p.relative_to(ROOT)).replace('\\','/'):sha(p) for p in outputs if p.is_file()};name=f'checkpoint_{unit}_{stage}.json';obj={'unit':unit,'stage':stage,'completed':completed,'remaining':next_allowed,'next_allowed_work':next_allowed,'outputs':records,'fixed_inputs_manifest_sha256':sha(ROOT/MASTER/'protected_artifact_registry.json'),'blocking_issues':[],'state':st,'latest_safe_recovery_position':name};save('master',name,obj);save('master','overnight_checkpoint_manifest.json',{'latest':name,'sha256':sha(ROOT/MASTER/name),'current_unit':unit,'current_stage':stage,'next_allowed':next_allowed});log('checkpoint',unit=unit,stage=stage)
def verify_protected():
 x=read(ROOT/MASTER/'protected_artifact_registry.json');n=0
 for p,h in x['files'].items():
  if not (ROOT/p).is_file() or sha(ROOT/p)!=h:raise ValueError('Protected file fingerprint mismatch: '+p)
  n+=1
 return n
def authorize(unit,action='descriptive',variables=None,labels_ok=True,_state=None):
 st=read(ROOT/MASTER/'overnight_execution_state.json') if _state is None else _state;auth=read(ROOT/MASTER/'overnight_student_authorization.json')
 if not auth['student_authorized'] or not st[f'unit{unit}']['execution_authorized']:raise ValueError('Unit not authorized')
 if action not in ['descriptive','diagnostics','integration']:raise ValueError('Unauthorized action '+action)
 if not labels_ok:raise ValueError('Frozen labels mismatch')
 allowed=C4 if unit==54 else V
 if variables is not None and not set(variables)<=set(allowed):raise ValueError('Unauthorized formal external variable')
 if sha(ROOT/MASTER/'overnight_execution_protocol.json')!=auth['protocol_sha256']:raise ValueError('Protocol fingerprint')
 return True
def negative_tests(unit):
 rows=[];state=read(ROOT/MASTER/'overnight_execution_state.json')
 for name,action,variables,labels in [('new_variable','descriptive',['fatalities_combined'],True),('fit','fit',None,True),('GMM_external','GMM_external',None,True),('merge_mortality','merge_mortality',None,True),('label_mismatch','descriptive',None,False),('Chapter6','Chapter6',None,True),('new_source','download',None,True),('iid_inference','p_value',None,True)]:
  try:authorize(unit,action,variables,labels);bad=False
  except ValueError:bad=True
  assert bad,name;rows.append({'case':name,'rejected':True})
 # Invoke same permission rule against future execution and a missing unit flag.
 for future in [55,56] if unit==54 else [56] if unit==55 else []:
  if not state[f'unit{future}']['execution_authorized']:
   try:authorize(future);bad=False
   except ValueError:bad=True
   assert bad;rows.append({'case':'premature_unit'+str(future),'rejected':True})
 missing=copy.deepcopy(state);missing[f'unit{unit}']['execution_authorized']=False
 try:authorize(unit,_state=missing);bad=False
 except ValueError:bad=True
 assert bad;rows.append({'case':'missing_unit_authorization_fixture','rejected':True})
 return rows
def freeze_unit(unit,files,status='completed'):
 verify_protected();x=read(ROOT/MASTER/'protected_artifact_registry.json')
 for p in files:
  rel=p.relative_to(ROOT).as_posix();assert rel!='PROJECT.md';x['files'][rel]=sha(p)
 x['completed_units'].append(unit);save('master','protected_artifact_registry.json',x)
 st=read(ROOT/MASTER/'overnight_execution_state.json');st[f'unit{unit}']['status']=status
 if unit<56:st[f'unit{unit+1}']['execution_authorized']=True
 else:st['batch_execution_finished']=True;st['chapter5_technical_completion']=True
 save('master','overnight_execution_state.json',st);checkpoint(unit,'technical_gate_passed','Formalunitfrozen; gatepassed','unit'+str(unit+1) if unit<56 else 'FinalReviewPackageonly',files);log('unit_frozen',unit=unit,status=status,files=len(files))

def preflight():
 if (ROOT/MASTER/'overnight_execution_state.json').exists():raise RuntimeError('Batch already initialized: read latestcheckpoint, do not overwrite')
 import validate_taipei_land_use_feasibility_execution as old
 fixed=dict(old.FIXED);historical=[]
 for dirname,expected in MANIFESTS.items():
  path=ROOT/'finding/assets'/dirname/'delivery_manifest.json';assert sha(path)==expected,dirname
  fixed[path.relative_to(ROOT).as_posix()]=expected;x=read(path);files=x.get('files',[])
  if isinstance(files,dict):files=[{'path':k,**v} if isinstance(v,dict) else {'path':k,'sha256':v} for k,v in files.items()]
  for row in files:
   rel=row.get('path',row.get('file'));h=row.get('sha256',row.get('sha256_bytes'))
   if rel and h and rel!='PROJECT.md':
    if rel in fixed:assert fixed[rel]==h,rel
    fixed[rel]=h
  historical.append({'path':path.relative_to(ROOT).as_posix(),'expected_sha256':expected,'actual_sha256':sha(path),'expected_source':'userexplicitmaster except5.3A previouscompletedreport+manifest'})
 for path,h in fixed.items():assert sha(ROOT/path)==h,path
 models=read(ROOT/'finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json')['models']
 for mid,h in FP.items():assert models[mid]['model_fingerprint']==h,mid
 paths=git('ls-files','--cached','--others','--exclude-standard').splitlines();protected={}
 for raw in paths:
  # git paths are repository-root-relative even when called inside package.
  p=ROOT.parent/raw if raw.startswith('econ-5166-student-kit/') else ROOT/raw
  if p.is_file() and p.is_relative_to(ROOT) and p!=ROOT/'PROJECT.md' and p.name!='taipei_chapter5_execution_control.py':protected[p.relative_to(ROOT).as_posix()]=sha(p)
 assert len(protected)>=1050,len(protected)
 save('master','protected_artifact_registry.json',{'files':protected,'fixed_historical_expected':fixed,'historical_manifest_checks':historical,'PROJECT_only_mutable_previous_file':True,'completed_units':[]})
 workspace={'branch':git('branch','--show-current'),'HEAD':git('rev-parse','HEAD'),'cached_origin_main':git('rev-parse','refs/remotes/origin/main'),'status_porcelain':git('status','--porcelain=v1','--untracked-files=all'),'staged':git('diff','--cached','--name-only'),'remote_push':'unverified;no fetch','PROJECT_initial_sha256':sha(ROOT/'PROJECT.md')};save('master','workspace_preflight.json',workspace)
 temp=ROOT/'data/temp/chapter5_overnight';temp.mkdir(exist_ok=True,parents=True);(temp/'PROJECT_initial.md').write_bytes((ROOT/'PROJECT.md').read_bytes())
 registry=[]
 def experiment(eid,family,models=('primary','comparison'),variables=V,threshold=None,labels='original',measurement='S0',eligibility='Per-variable originalvalid; n>=2 forSMD; no imputation',source='OriginalfrozenChapter2/4/5'):
  registry.append({'experiment_id':eid,'family':family,'models':models,'baseline_sample':'fullS0 original456','alternative_sample':eid,'alternative_labels':labels,'alternative_measurement':measurement,'variables':variables,'threshold':threshold,'orientation':{'primary':['0-1','0-2','1-2'],'comparison':['1-0']},'required_source':source,'eligibility':eligibility,'interpretation':'One-factorfinitepopulationdescriptivecontrast; no independenttrials/no CI','failure_handling':'preserve NA reason; supplemental absent source -> nonblocking limitation; core baseline mismatch -> stop'})
 for val in [.75,.90]:experiment('stable'+str(int(val*100)),'classification_reliability',threshold=val,source='4.7 own-model original fixed-subsample assignment_stability')
 experiment('silhouette_nonnegative','classification_reliability',threshold=0,source='4.7 own-model reference_silhouette')
 experiment('original_margin_flag','classification_reliability',source='4.4 original model flag_member_ids margin_bottom_decile / originalwithinmodeldecile; no new threshold')
 for t in [5,10]:experiment('T'+str(t),'low_count',threshold=t,source='4.7 own-model minimumvalidA1denominator; verifyIDs against4.5 savedT*_fixed;notcount>=t')
 for d in range(12):experiment('LODO_'+str(d+1).zfill(2),'district_leaveout',source='Frozen12districtlabels; everydistrict; originalB2bounds on retainedvalidset')
 experiment('within_district','within_district',threshold=5,eligibility='Bothgroups>=5 validforvariable/district; equal-districtsupplementonlycommon-supportdistricts')
 experiment('S1_measurement','spatial_matching',variables=C4,measurement='S1',source='FormalChapter2S1 burdens; originalS0labels')
 for suffix in ['S1_assignment','S1_fixed_refit']:
  experiment(suffix+'_labels','spatial_matching',labels='Chapter4.5savedaligned_'+suffix,source='4.5 preservedlabels+positiveoverlapmapping; ifunmappedblockalignment')
  experiment(suffix+'_joint','spatial_matching',variables=C4,labels='Chapter4.5savedaligned_'+suffix,measurement='S1',source='4.5 savedlabels andChapter2S1; matchedsamplebaseline+labelonly+measureonly+jointseparate')
 experiment('R20_exclude_true','R20',variables=C4,measurement='savedr20_excluded; count/density derivedfromsavedsameperiodcountandfixedarea;ratiofromsavedvaliddenominator',source='FormalCmetadata; unknownpreserved; no newrawprocessing')
 experiment('P1_P99','extreme_values',threshold=[.01,.99],eligibility='Global per-variableS0baseline linearP1/P99, retainties; no-permanentexclusion; keepzero; forB2same-subsetbounds')
 for t in [50,70,80,90]:experiment('coverage'+str(t),'zoning_coverage',variables=B10[:5],threshold=t,source='OriginalB2coverage/shareandL/U; never5.3Apilot;95/99qualitysummaryonly')
 experiment('width_quality','road_width_quality',variables=['median_annotated_road_width'],source='Originalannotatedcounts/flags only; ifnoexistingthreshold reportmissingnessnoinventedcoverage')
 for w in ['Queen','KNN4','KNN8']:experiment(w,'spatial_weights',source='Chapter3savedundirectedgraph; inducedvalid; activemean,row-standardized; no newweights')
 protocol={'date':'2026-12-01','scope':'54->Gate54->55->Gate55->56->Gate56->FinalReview->STOP','external_variables':V,'core_B':B5,'supplementary_B':B10,'core_C':C4,'model_fingerprints':FP,'statistics':'Chapter5approved1.0; equalvillage, variableeligible, ddof1, linearquantile, pooledSDsignedSMD, common20globalbins, ECDF; no iidp/CI/inference/models','near_zero_abs_smd':.10,'sensitivity':registry,'no_cartesian_search':True,'B2_bounds':'OriginalI/A,min(1,I/A+Q/A),samevalidsample; difference[Lg-Uh,Ug-Lh],notCI','robustness_reading':'Family-specificevidence, no success-proportion classification; direction+absdeltaSMD+nearzero; reportcounterevidence, no effect-selectedspecs','claim_sets':{'A':['elderly_ratio','children_ratio'],'B':['osm_major_road_ratio'],'C':['population_density'],'D':['osm_road_density'],'E':['population_density','osm_road_density','osm_major_road_ratio','observed_signal_location_density','crosswalk_area_ratio'],'F':B10[:5],'G':C4,'H':V},'claim_interpretation_rules':'baselineabsSMD<.10 limiteddifference; substantive reversal bothbaseline/alternativeabs>=.10; absdelta>=.20 markedmagnitude-sensitive descriptive reference; familymax andwithin-districtsupport alwayspresent; B2dataqualitylimited; no singlepassrate','S1_scope':'OnlysavedS1_assignment andS1_fixed_refit;noS1full/S2/S3newhistoricaldensitycomparisons','manual_approvals_reserved':['Findings05/06','Chapter5final','Chapter6methods/execution'],'retries':'Atmost3consecutivefixesonsameissue, thenstopaffectedstage; normalindependentdevelopmentallowed','forbidden':['fit','GMMexternal','newsource','landrebuild','paid','application','correlation','regression','inference','Gitwrite','Chapter6execution']}
 save('master','overnight_execution_protocol.json',protocol);save('master','unit55_robustness_experiment_registry.json',{'experiments':registry,'frozen_before_unit54_values':True,'protocol_sha256':sha(ROOT/MASTER/'overnight_execution_protocol.json')})
 prompt=Path('C:/Users/user/.codex/attachments/ebb2b8c4-5454-4b51-8711-006b176c62e1/Pasted text.txt')
 save('master','overnight_student_authorization.json',{'student_authorized':True,'source':'UserexplicitChapter5OvernightMasterPrompt','source_sha256':sha(prompt),'protocol_sha256':sha(ROOT/MASTER/'overnight_execution_protocol.json'),'unit54_authorized':True,'unit55_conditional':True,'unit56_conditional':True,'human_acceptance_waived_between_units_only':True,'chapter5_final_student_approval':False,'finding05_approved':False,'finding06_approved':False,'chapter6_execution_authorized':False,'Gitwrite':False})
 save('master','unit53a_final_student_review.json',{'unit53a_technical_accepted':True,'limits_accepted':True,'original_Q_km2':93.62254181186884,'B2_kept':True,'optionB_rebuild':False,'optionC_acquisition':'blocked/deferred','sensitive_geometry_future_candidate_only':True,'nationalpark_share_future_candidate_only':True,'paid':False,'academic_application':False,'newlandsource':False,'resume54':True,'authorization_source_sha256':sha(prompt),'teacher_group_acceptance':'unconfirmed','oldPendingrecords_preserved':True})
 st={'batch_id':'chapter5_overnight','student_authorized':True,'execution_mode':'sequential','unit54':{'status':'pending','execution_authorized':True},'unit55':{'status':'pending','conditional_authorization':True,'execution_authorized':False},'unit56':{'status':'pending','conditional_authorization':True,'execution_authorized':False},'chapter5_final_student_approval':False,'finding05_approved':False,'finding06_approved':False,'chapter6_execution_authorized':False,'batch_execution_finished':False};save('master','overnight_execution_state.json',st)
 checkpoint('master','methods_frozen','Preflight fixedidentities/protection and54-56methods frozen','Unit54 formalModeAvalidator thenauthorizedC4 values',[ROOT/MASTER/'overnight_execution_protocol.json',ROOT/MASTER/'unit55_robustness_experiment_registry.json']);print('Preflight:',len(fixed),'historicalexpected;',len(protected),'protected;',len(registry),'frozenexperimentrows; noCvaluesread')
if __name__=='__main__':preflight()
