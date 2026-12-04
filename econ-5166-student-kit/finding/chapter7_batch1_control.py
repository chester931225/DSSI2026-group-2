"""Isolated Chapter7 Batch1 control; no implicit model fitting or old-state writes."""
from pathlib import Path
import sys,subprocess,hashlib,datetime,os
import numpy as np
import pandas as pd
from unit65b_control import ROOT,read,write,sha,clean,now

DESIGN=ROOT/'finding/assets/taipei_focused_road_network_research_design'
BURDEN=ROOT/'finding/assets/taipei_road_network_structure_accident_burden'
LOCATION=ROOT/'finding/assets/taipei_intersection_nonintersection_accident_burden'
DATA=ROOT/'data/processed/chapter7_focused_analysis'
I15=ROOT/'finding/assets/taipei_statistical_inference_qualification'
R25=ROOT/'finding/assets/taipei_ppml_numerical_remediation_final_qualification'
B27=ROOT/'finding/assets/taipei_chapter6_association_execution'
REQUEST=Path('C:/Users/user/.codex/attachments/dd3a3ff2-dd85-47b0-a257-6968dda79d74/Pasted text.txt')
CORE=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
SCALES={'population_density':10000,'elderly_ratio':.1,'children_ratio':.05,'osm_road_density':5,'osm_major_road_ratio':.1,'junction_frequency':1,'junction_frequency_JU':1,'log_fixed_area':1,'compatible_road_density':5,'compatible_major_ratio':.1}

def csv(name,rows,folder=DESIGN,**kwargs):pd.DataFrame(rows,**kwargs).to_csv(folder/name,index=False)
def checkpoint(code,description,**kwargs):
    row=dict(checkpoint=code,description=description,UTC=now(),official_progress=.75,Chapter6_conditional_student_acceptance=True,formal_inference_qualified=False,authorized_units=['7.1','7.2','7.3'],units74_to78_authorized=False,Git_writes=0,**kwargs)
    write(DESIGN/f'checkpoint_{code}.json',row);write(DESIGN/'chapter7_batch1_checkpoint.json',row)

def effective(mid):
    reg=pd.read_csv(R25/'chapter6_model_result_resolution_registry.csv');r=reg[reg.model_id.eq(mid)].iloc[0];meta=ROOT/r.effective_metadata;arr=ROOT/r.effective_array;m=read(meta)
    assert sha(arr)==r.array_SHA==m['array_SHA'] and bool(r.effective_qualified)
    return m,dict(np.load(arr,allow_pickle=False)),meta.with_suffix('')

def preflight():
    if (DESIGN/'protected_previous_artifacts.json').exists():return
    assert sha(I15/'delivery_manifest.json')=='d18f563585ac8ae41305562cc08cabec366c3f2dd168577fddb63be0464fc0b5'
    manifest=read(I15/'delivery_manifest.json')['files']
    for rel,expected in manifest.items():assert (ROOT/rel).stat().st_size==expected['bytes'] and sha(ROOT/rel)==expected['sha256'],rel
    assert read(I15/'unit65b_checkpoint.json')['checkpoint']=='I15'
    pins={}
    for folder in ['data/raw','data/processed','data/code','finding','report','references']:
        for p in (ROOT/folder).rglob('*'):
            if p.is_file() and not any(q in p.parents for q in [DESIGN,BURDEN,LOCATION,DATA]) and '__pycache__' not in p.parts and not p.name.startswith('chapter7_batch1_'):
                pins[p.relative_to(ROOT).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}
    for p in ROOT.glob('*.md'):pins[p.name]={'bytes':p.stat().st_size,'sha256':sha(p)}
    for p in [DESIGN,BURDEN,LOCATION]:p.mkdir(parents=True,exist_ok=True)
    write(DESIGN/'protected_previous_artifacts.json',{'files':pins,'historical_I15_manifest_SHA':'d18f563585ac8ae41305562cc08cabec366c3f2dd168577fddb63be0464fc0b5','I15_expected_entries_checked':len(manifest),'PROJECT_only_versioned_update_exception':True,'observed_pins_do_not_replace_historical_expected':True})
    (DESIGN/'PROJECT_before_chapter7_batch1.bin').write_bytes((ROOT/'PROJECT.md').read_bytes());(DESIGN/'authorized_request.txt').write_bytes(REQUEST.read_bytes())
    git={k:subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip() for k,args in {'HEAD':['rev-parse','HEAD'],'branch':['branch','--show-current'],'cached_origin_main':['rev-parse','origin/main'],'status':['status','--short'],'tracked_diff':['diff','--stat'],'staged':['diff','--cached','--name-only']}.items()};assert not git['staged'];write(DESIGN/'starting_git_state.json',git)
    reg=pd.read_csv(R25/'chapter6_model_result_resolution_registry.csv');assert len(reg)==174 and reg.effective_qualified.all()
    p=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',dtype={'village_id':str});a=pd.read_csv(ROOT/'data/processed/association/taipei_association_annual.csv',dtype={'village_id':str});top=pd.read_csv(ROOT/'data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv',dtype={'village_id':str})
    state={'villages':len(p),'districts':p.population_district_code.nunique(),'annual_rows':len(a),'days':read(I15/'temporal_layer_validation.json')['calendar_days'],'N_2024':int(a[a.year.eq(2024)].observed_accident_count.sum()),'N_2025':int(a[a.year.eq(2025)].observed_accident_count.sum()),'N_pooled':int(p.observed_accident_count.sum()),'injuries':int(p.injuries_observed_sum.sum()),'injuries_valid_N':int(p.injuries_valid_accident_count.sum()),'fixed_area_km2':float(p.fixed_village_area_km2.sum()),'J_nodes':int(top.J_VB1.sum()),'U_nodes':int(top.U_VB1.sum()),'effective_model_IDs':len(reg),'historical_real_attempts':read(R25/'unit65a_checkpoint.json').get('total_real_attempts',222),'MC_attempts':read(I15/'monte_carlo_complete.json')['attempted'],'primary_comparisons':len(pd.read_csv(I15/'primary_hypothesis_results_v3.csv')),'formal_qualified':0}
    expected={'villages':456,'districts':12,'annual_rows':912,'days':731,'N_2024':21920,'N_2025':22292,'N_pooled':44212,'injuries':58663,'injuries_valid_N':44211,'J_nodes':24448,'U_nodes':2046,'effective_model_IDs':174,'historical_real_attempts':222,'MC_attempts':14000,'primary_comparisons':11,'formal_qualified':0}
    for key,val in expected.items():assert state[key]==val,(key,state[key],val)
    assert 268<state['fixed_area_km2']<269
    check11=pd.read_csv(I15/'primary_hypothesis_results_v3.csv');assert check11[['SE','CI_low','CI_high','Wald','raw_p','Holm_adjusted_p']].isna().all().all()
    write(DESIGN/'predecessor_state_verified.json',state);checkpoint('P00','I15 exact historical manifest, lawful Git state and expected actual study quantities verified',protected_files=len(pins),I15_entries=len(manifest))
    approvals={'Chapter6_acceptance':'Conditional completed; formal inference not qualified','Unit64':True,'Unit65A':True,'Unit65':'Conditional accepted, formal NA','Unit65B':'Orange accepted conditionally; formal NA','spatial_inference_search':'Ended','Unit65C':False,'time_bootstrap':'Deferred to7.7, not authorized in Batch1','professor_team_acceptance':'Unconfirmed','explicit_source_SHA':sha(REQUEST)}
    write(DESIGN/'chapter6_final_student_acceptance.json',approvals)
    write(DESIGN/'research_roadmap_revision_4_0_approved.json',{'version':'4.0','approved_by':'Current explicit student attachment','previous_version':'3.0 preserved unchanged','weights':{'Chapters0_to6':.75,'Chapter7':.15,'Chapter8':.05,'Chapter9':.05},'old_roadmap_Chapter6_accepted_cumulative':.88,'new_official_progress':.75,'interpretation':'Workload reallocation, no withdrawal of prior results','Unit71_to73_final_acceptance':False,'subunit_weights_not_approved':True})
    write(DESIGN/'chapter7_focused_research_direction_approved.json',{'main_direction':'都市道路結構與交通事故時空分布及負擔的關聯','road_concepts':['Road density','Major road ratio','Topological junction frequency'],'controls':'Original population information retained','collision_research':'Historical preserved; no new analysis','clustering_prediction':False,'formal_title_changed':False,'suggested_title_for_Chapter8':'都市道路網絡結構與交通事故時空分布及負擔之關聯：以臺北市行政里為例','suggested_title_approved':False})
    write(DESIGN/'chapter7_batch1_student_authorization.json',{'units':['7.1','7.2','7.3'],'execute72_73_after_71_gate_without_reasking':True,'main_burden_cap':4,'location_main_cap':6,'bridge_fraction_cap':2,'JU_cap':7,'annual_cap':8,'LODO_cap':48,'compatible_length_cap':3,'specification_cap':78,'conditional_repair_cap':12,'all_real_attempts_cap':90,'small_synthetic_fit_cap':12,'new_MC_cap':0,'formal_bootstrap_cap':0,'new_covariance_search_cap':0,'new_external_empirical_sources':False,'original_models_refit':False,'official_progress':.75,'unit74_to78_authorized':False,'Chapter8_9_authorized':False,'Finding_approval':False,'Git_writes':False,'packages_environment_security_changes':False,'request_SHA':sha(REQUEST)})
    checkpoint('P01','Explicit Chapter6 conditional acceptance and approved Roadmap4.0 registered; official progress75; original title and all history retained')
    print('P00/P01',len(pins),'prior files;',len(manifest),'I15 pins; progress75; original174 effective results protected')

if __name__=='__main__':preflight()
