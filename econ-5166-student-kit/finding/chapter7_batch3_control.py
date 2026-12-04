"""Batch3 authorization, immutable predecessor audit and outcome-blind selection."""
from chapter7_batch2_control import ROOT,sha,read,write,now,old,CORE
from pathlib import Path
import numpy as np
import pandas as pd
import json,subprocess,itertools
C=ROOT/'finding/assets/taipei_road_network_geographic_case_studies'
I=ROOT/'finding/assets/taipei_final_temporal_inference_qualification'
D=ROOT/'data/processed/chapter7_case_temporal_inference'
B2=ROOT/'finding/assets/taipei_temporal_accident_burden'
REQUEST=Path('C:/Users/user/.codex/attachments/47a9edc0-3d84-4b4f-9e0d-7d1ab9ccdb87/Pasted text.txt')
def save(name,obj,folder=I):write(folder/name,obj)
def csv(name,rows,folder=I,**kw):pd.DataFrame(rows,**kw).to_csv(folder/name,index=False,float_format='%.17g')
def ck(code,description,**kw):
 r=dict(checkpoint=code,description=description,UTC=now(),official_progress=.87,student_final_acceptance=False,Git_writes=0,**kw);save('checkpoint_'+code+'.json',r);save('chapter7_batch3_checkpoint.json',r)
def preflight():
 if (I/'protected_starting_files.json').exists():return
 assert sha(B2/'delivery_manifest.json')=='72754149f653e8a886120d7ca6ee00fe61ff79739da144f9fa250f08a24833d9'
 expected=read(B2/'delivery_manifest.json')['files'];assert len(expected)==489
 for rel,r in expected.items():assert sha(ROOT/rel)==r['sha256'] and (ROOT/rel).stat().st_size==r['bytes'],rel
 assert read(B2/'chapter7_batch2_checkpoint.json')['checkpoint']=='P20'
 pins={}
 for top in ['data/raw','data/processed','data/code','finding','report','references']:
  for p in (ROOT/top).rglob('*'):
   if p.is_file() and not any(f in p.parents for f in [C,I,D]) and '__pycache__' not in p.parts and not p.name.startswith('chapter7_batch3_'):pins[p.relative_to(ROOT).as_posix()]=dict(bytes=p.stat().st_size,sha256=sha(p))
 for p in ROOT.glob('*.md'):pins[p.name]=dict(bytes=p.stat().st_size,sha256=sha(p))
 for p in [C,I,D]:p.mkdir(parents=True,exist_ok=True)
 save('protected_starting_files.json',{'files':pins,'previous_manifest_SHA':sha(B2/'delivery_manifest.json'),'previous_entries':489});(I/'PROJECT_before_batch3.bin').write_bytes((ROOT/'PROJECT.md').read_bytes());(I/'authorized_request.txt').write_bytes(REQUEST.read_bytes())
 git={k:subprocess.check_output(['git',*v],cwd=ROOT,text=True,encoding='utf-8').strip() for k,v in {'HEAD':['rev-parse','HEAD'],'branch':['branch','--show-current'],'cached_origin':['rev-parse','origin/main'],'stage':['diff','--cached','--name-only'],'diff':['diff','--stat'],'remote':['remote','get-url','origin']}.items()};assert not git['stage'];save('starting_git_state.json',git)
 # Exact effective result ledgers; no original model is fitted.
 b1=pd.read_csv(ROOT/'finding/assets/taipei_focused_road_network_research_design/chapter7_model_result_resolution_registry.csv');b2=pd.read_csv(B2/'chapter7_batch2_model_result_resolution_registry.csv');assert len(b1)==73 and len(b2)==47
 for mid in ['C7B-Y1-JF','C7L-I-JF','C7L-O-JF']:
  m,a,p=old(mid);assert len(a['y'])==456 and len(a['theta'])==19
 save('chapter7_batch2_student_acceptance.json',{'accepted':True,'units':['7.4','7.5'],'limitations_accepted':True,'exact_request_SHA':sha(REQUEST),'official_progress':.87,'professor_team_acceptance':False})
 save('chapter7_batch3_student_authorization.json',{'units':['7.6','7.7'],'case_pairs_cap':2,'distinct_villages_cap':4,'real_refits_cap':0,'new_substantive_models':0,'synthetic_fit_cap':8,'MC_fit_cap':2000,'formal_common_draws_cap':499,'method_families_cap':1,'contrasts_cap':3,'future_units_authorized':False,'official_progress':.87,'proposed_after_acceptance':.895,'final_method_search':True,'Git_writes':0})
 ck('P00','Exact Batch2 P20/489 sealed files and effective model ledgers verified; prior work retained',protected_files=len(pins))
 # Update current progress now, preserving all historical context and title.
 p=ROOT/'PROJECT.md';text=p.read_text(encoding='utf-8');changes=[]
 for line in text.splitlines(keepends=True):
  if line.startswith('| Current focus |') or line.startswith('| Formal research progress |'):
   changes.append(line)
 save('PROJECT_current_rows_before.json',changes)
 text+='\n\n## Chapter7 Batch3 — authorized start (2026-12-03)\n\n學生明示驗收7.4–7.5及限制；正式進度87%，7.6／7.7本輪授權、88%／89.5%待後續學生驗收。結束主要模型擴充；最多兩組四里案例及一次有界時間推論資格研究。後續7.8／Chapter8／9、新Finding、題目修改與Git寫入未授權。DA詹明翰／DE謝子詮／PM曾翊涵為原預定職責及三共同作者，個別人工工作與教授／全組驗收未確認。\n'
 p.write_text(text,encoding='utf-8');ck('P01','Explicit Batch2 student acceptance registered; official87%, future89.5 pending')
def select():
 if (C/'chapter7_case_selection_frozen.json').exists():return
 cols=['village_id','district_name','standard_village_name',*CORE,'fixed_area_km2','osm_road_length_km','osm_major_road_length_km','osm_inclusive_road_length_m','osm_inclusive_major_road_length_m','J_VB1','U_VB1','compatible_road_length_km','junction_frequency','junction_frequency_JU','uncertainty_share']
 src=ROOT/'data/processed/chapter7_focused_analysis/chapter7_focused_pooled.csv';x=pd.read_csv(src,usecols=cols,dtype={'village_id':str},float_precision='round_trip')
 support=pd.read_csv(ROOT/'finding/assets/taipei_focused_road_network_research_design/chapter7_topology_support_diagnostics.csv',usecols=['village_id','IQR_contrast_supported'],dtype={'village_id':str});x=x.merge(support,on='village_id',validate='one_to_one');x['log_fixed_area']=np.log(x.fixed_area_km2)
 assert len(x)==456 and sum(x.IQR_contrast_supported)==131
 csv('chapter7_case_selection_X_only.csv',x,D);ck('P02','Whitelist-only reader: selection file contains no accident outcomes, residuals or predictions',X_source_SHA=sha(src))
 variables=[*CORE,'junction_frequency','log_fixed_area'];z=(x[variables]-x[variables].mean())/x[variables].std(ddof=1)
 protocol={'strict':{'RD':.25,'control_max':.75,'RMS':.50,'target_min':.75},'one_fallback':{'RD':.40,'control_max':1.,'RMS':.65,'target_min':.50},'scale':'Fixed full456 sample SD ddof1, raw population density and log area','same_district':True,'A_controls':['population_density','elderly_ratio','children_ratio','osm_major_road_ratio','log_fixed_area'],'B_controls':['population_density','elderly_ratio','children_ratio','junction_frequency','log_fixed_area'],'ranking':['strict before fallback','compatible target-specific local support before others','combined control/RD RMS ascending','target gap descending','ordered village IDs ascending'],'support':'A: prefer both original131; B: symmetric MR endpoints within observed MR range of original same-district control-neighbor z-radius2 with >=8 neighbors. Neither is necessary/sufficient matching validity.','no_outcome_access_before_freeze':True,'knowledge_limit':'Research team has seen citywide outputs; algorithm is outcome-blind, not whole-study blinding','geography_availability':['fixed raw boundary SHP','regional historical PBF road cache','original node ledger','original S0 accident assignment; read only after selection'],'no_case_substitution':True}
 save('chapter7_case_selection_protocol.json',protocol,C)
 rows=[]
 for pair,target in [('A','junction_frequency'),('B','osm_major_road_ratio')]:
  controls=protocol[pair+'_controls']
  for i,j in itertools.combinations(range(456),2):
   if x.iloc[i].district_name!=x.iloc[j].district_name:continue
   dr=abs(z.iloc[i].osm_road_density-z.iloc[j].osm_road_density);delta=abs(z.iloc[i][controls]-z.iloc[j][controls]);rms=np.sqrt(np.mean(delta**2));gap=abs(z.iloc[i][target]-z.iloc[j][target]);strict=dr<=.25 and delta.max()<=.75 and rms<=.50 and gap>=.75;fallback=dr<=.4 and delta.max()<=1 and rms<=.65 and gap>=.50
   if pair=='A':sup=bool(x.iloc[i].IQR_contrast_supported and x.iloc[j].IQR_contrast_supported)
   else:
    sup=True
    for k in [i,j]:
     mask=(x.district_name==x.iloc[k].district_name)&(np.sqrt(np.mean((z[controls+['osm_road_density']]-z.iloc[k][controls+['osm_road_density']])**2,axis=1))<=2)
     values=x.loc[mask,target];sup &= len(values)>=8 and min(x.iloc[i][target],x.iloc[j][target])>=values.min() and max(x.iloc[i][target],x.iloc[j][target])<=values.max()
   rows.append(dict(pair=pair,i=i,j=j,village1=x.iloc[i].village_id,village2=x.iloc[j].village_id,district=x.iloc[i].district_name,RD_sd_difference=dr,control_max=delta.max(),control_RMS=rms,target_sd_difference=gap,strict=bool(strict),fallback=bool(fallback),target_support=bool(sup),rank_distance=float(np.sqrt((dr*dr+sum(delta**2))/6)),exclusion_reason='eligible_strict' if strict else 'eligible_fallback_only' if fallback else 'caliper_or_target_difference_failed'))
 allrows=pd.DataFrame(rows);csv('chapter7_case_candidate_registry.csv',allrows,C);csv('chapter7_case_selection_exclusion_registry.csv',allrows[~allrows.fallback],C);selected=[];rankings=[];used=set()
 for pair in ['A','B']:
  q=allrows[allrows.pair==pair];strict=q[q.strict];q=strict if len(strict) else q[q.fallback];q=q.sort_values(['target_support','rank_distance','target_sd_difference','village1','village2'],ascending=[False,True,False,True,True]).copy();q['rank']=range(1,len(q)+1);rankings.append(q)
  q=q[~q.village1.isin(used)&~q.village2.isin(used)]
  if len(q):r=q.iloc[0].to_dict();selected.append(r);used.update([r['village1'],r['village2']])
 csv('chapter7_case_pair_ranking.csv',pd.concat(rankings),C)
 seal={'UTC':now(),'protocol_SHA':sha(C/'chapter7_case_selection_protocol.json'),'X_only_SHA':sha(D/'chapter7_case_selection_X_only.csv'),'candidate_SHA':sha(C/'chapter7_case_candidate_registry.csv'),'ranking_SHA':sha(C/'chapter7_case_pair_ranking.csv'),'selected':selected,'strict_candidates':allrows.groupby('pair').strict.sum().to_dict(),'fallback_candidates':allrows.groupby('pair').fallback.sum().to_dict(),'outcomes_not_read_by_selection':True,'all_distinct':len(used)==2*len(selected)}
 save('chapter7_case_selection_frozen.json',seal,C);ck('P03','X-only rules, deterministic ordering and selected IDs frozen before case outcome access',selection_SHA=sha(C/'chapter7_case_selection_frozen.json'),selected_pairs=len(selected));print(json.dumps(seal,ensure_ascii=False,default=str),flush=True)
if __name__=='__main__':preflight();select()
