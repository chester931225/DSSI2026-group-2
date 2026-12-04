"""Isolated Batch2 authorization, exact predecessor protection and no-fit review."""
from chapter7_batch1_control import ROOT,read,write,sha,now,CORE,SCALES,effective
from pathlib import Path
import sys,os,subprocess,hashlib
import numpy as np
import pandas as pd
from scipy.special import expit

A=ROOT/'finding/assets/taipei_temporal_accident_burden'
J=ROOT/'finding/assets/taipei_joint_spatiotemporal_accident_burden'
D=ROOT/'data/processed/chapter7_temporal_joint_analysis'
B1=ROOT/'finding/assets/taipei_focused_road_network_research_design'
B1L=ROOT/'finding/assets/taipei_intersection_nonintersection_accident_burden'
B1B=ROOT/'finding/assets/taipei_road_network_structure_accident_burden'
REQUEST=Path('C:/Users/user/.codex/attachments/8a9c9d61-3e24-4244-8dfe-94ba08a5cc0b/Pasted text.txt')
HOURS=[3,8,2,3,8];TIMES=[f'T{k}' for k in range(1,6)];JOINT=[t+'-'+l for t in TIMES for l in ['I','O']]
def csv(name,rows,folder=A,**kwargs):pd.DataFrame(rows,**kwargs).to_csv(folder/name,index=False)
def ck(code,text,**kwargs):
 r=dict(checkpoint=code,UTC=now(),description=text,official_progress=.83,formal_inference=False,authorized_units=['7.4','7.5'],future_units_executed=False,Git_writes=0,**kwargs);write(A/f'checkpoint_{code}.json',r);write(A/'chapter7_batch2_checkpoint.json',r)
def old(mid):
 folder=B1B if mid.startswith('C7B') else B1L;p=folder/'models'/mid
 if p.with_suffix('.json').exists():
  m=read(p.with_suffix('.json'));assert sha(p.with_suffix('.npz'))==m['array_SHA'];return m,dict(np.load(p.with_suffix('.npz'),allow_pickle=False)),p
 return effective(mid)
def preflight():
 if (A/'protected_previous_artifacts.json').exists():return
 assert sha(B1/'delivery_manifest.json')=='a74365bfa7a9bf0c9bbd72034d8c52cc407e3f348e2aa0bc6b92fa377825183a'
 manifest=read(B1/'delivery_manifest.json')['files']
 for rel,e in manifest.items():p=ROOT/rel;assert p.stat().st_size==e['bytes'] and sha(p)==e['sha256'],rel
 assert read(B1/'chapter7_batch1_checkpoint.json')['checkpoint']=='P17'
 pins={}
 for folder in ['data/raw','data/processed','data/code','finding','report','references']:
  for p in (ROOT/folder).rglob('*'):
   if p.is_file() and not any(q in p.parents for q in [A,J,D]) and '__pycache__' not in p.parts and not p.name.startswith('chapter7_batch2_'):pins[p.relative_to(ROOT).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}
 for p in ROOT.glob('*.md'):pins[p.name]={'bytes':p.stat().st_size,'sha256':sha(p)}
 A.mkdir(parents=True,exist_ok=True);J.mkdir(parents=True,exist_ok=True);D.mkdir(parents=True,exist_ok=True)
 write(A/'protected_previous_artifacts.json',{'files':pins,'predecessor_expected_entries':len(manifest),'predecessor_manifest_SHA':sha(B1/'delivery_manifest.json'),'PROJECT_only_versioned_exception':True});(A/'PROJECT_before_batch2.bin').write_bytes((ROOT/'PROJECT.md').read_bytes());(A/'authorized_request.txt').write_bytes(REQUEST.read_bytes())
 git={k:subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip() for k,args in {'HEAD':['rev-parse','HEAD'],'branch':['branch','--show-current'],'cached_origin_main':['rev-parse','origin/main'],'staged':['diff','--cached','--name-only'],'status':['status','--short'],'diff':['diff','--stat']}.items()};assert not git['staged'];write(A/'starting_git_state.json',git)
 r=pd.read_csv(B1/'chapter7_model_result_resolution_registry.csv');assert len(r)==73 and r.qualified.all();assert read(B1/'chapter7_model_budget_audit.json')['new_real_attempts']==73
 ck('P00','Exact Batch1 P17 manifest736 and all73 effective results verified; prior uncommitted work retained',prior_files=len(pins))
 write(A/'chapter7_batch1_student_acceptance.json',{'explicit_student_acceptance':True,'units':['7.1','7.2','7.3'],'limitations_accepted':True,'request_SHA':sha(REQUEST),'professor_team_acceptance':False})
 write(A/'chapter7_unit_weight_allocation_approved.json',{'weights':{'Chapter0_6':75,'7.1':2,'7.2':3,'7.3':3,'7.4':2,'7.5':2,'7.6':1,'7.7':1.5,'7.8':.5,'Chapter8':5,'Chapter9':5},'official_progress':.83,'proposed_after_74_75_student_acceptance':.87,'automatic_87_approval':False})
 write(A/'chapter7_batch2_student_authorization.json',{'specifications_cap':6,'main_optimizer_cap':47,'repair_cap':6,'real_optimizer_total_cap':53,'synthetic_fit_cap':12,'old_refit_cap':0,'MC_cap':0,'bootstrap_cap':0,'covariance_search_cap':0,'execute_without_reasking':True,'RD_core':True,'JF_important_supplement':True,'injury_and_collision_lower_priority':True,'unit76_77_handoff_only':True,'new_Finding':False,'formal_title_change':False,'Git_writes':False,'official_progress':.83})
 ck('P01','Student acceptance of7.1–7.3 and explicit weights registered; official83, RD core/JF supplement; future87 pending')

def previous_review():
 if (A/'chapter7_batch1_count_composition_bridge_review.csv').exists():return
 pooled=pd.read_csv(ROOT/'data/processed/chapter7_focused_analysis/chapter7_focused_pooled.csv',dtype={'village_id':str},float_precision='round_trip');su=pd.read_csv(B1/'chapter7_topology_support_diagnostics.csv',dtype={'village_id':str});support=su.IQR_contrast_supported.to_numpy();assert sum(support)==131 and su[support].district_name.nunique()==11
 mi,ai,_=old('C7L-I-JF');mo,ao,_=old('C7L-O-JF');mf,af,_=old('EXT-I2-intersection');q=ai['prediction']/(ai['prediction']+ao['prediction']);rows=[]
 variables=[*CORE,'junction_frequency'];alias={'junction_frequency':'osm_junction_nodes_per_road_km'}
 for v in variables:
  j=mi['X_columns'].index(v);jf=mf['X_columns'].index(alias.get(v,v));bi=ai['theta'][j];bo=ao['theta'][j];bf=af['theta'][jf];d=bi-bo;qp=expit(np.log(q/(1-q))+d);f=af['prediction'];fp=expit(np.log(f/(1-f))+bf)
  for name,mask in [('all456',np.ones(456,dtype=bool)),('frozen131',support)]:
   u=ai['prediction'][mask];z=ao['prediction'][mask];derived=q[mask]*(1-q[mask])*d
   rows.append(dict(variable=v,increment=SCALES[v],sample=name,N=int(sum(mask)),count_reporting_coefficient_difference=d,local_absolute_bound_pp=25*abs(d),count_derived_share_AME_pp=100*derived.mean(),fractional_AME_pp=100*np.mean(f[mask]*(1-f[mask])*bf),count_exact_finite_difference_pp=100*np.mean(qp[mask]-q[mask]),fractional_exact_finite_difference_pp=100*np.mean(fp[mask]-f[mask]),equal_village_count_share=q[mask].mean(),aggregate_model_share=u.sum()/(u.sum()+z.sum()),aggregate_exact_finite_difference_pp=100*(np.sum(u*np.exp(bi))/(np.sum(u*np.exp(bi))+np.sum(z*np.exp(bo)))-u.sum()/(u.sum()+z.sum())),estimand_difference='Equal-village fractional conditional mean vs ratio of separate conditional count means; count includes free logA, fraction REG-S3 excludes it; objectives/weighting differ',old_refits=0))
   assert np.max(abs(derived))<=abs(d)/4+1e-15
 csv('chapter7_batch1_count_composition_bridge_review.csv',rows)
 env=[]
 for v in [*CORE,'junction_frequency','junction_frequency_JU','fixed_area_km2','uncertainty_share']:
  for name,mask in [('all456',np.ones(456,dtype=bool)),('included131',support),('excluded325',~support)]:
   z=pooled.loc[mask,v];env.append(dict(variable=v,sample=name,N=len(z),mean=z.mean(),SD=z.std(ddof=1),P25=z.quantile(.25),median=z.median(),P75=z.quantile(.75),min=z.min(),max=z.max()))
 csv('chapter7_batch1_common_support_environment_review.csv',env)
 exclusions=su.copy();exclusions['exclusion_reason']=np.where(support,'Included',np.where(su.control_neighbour_N<8,'Fewer than8 same-district control neighbors within z-distance2','GlobalJF endpoints outside frozen local observed interval'));csv('chapter7_batch1_support_exclusions.csv',exclusions)
 oldsupport=read(B1/'chapter7_standardization_support_contract.json');out=[]
 for mid in ['C7B-Y1-JF','C7B-Y2-JF','C7B-Y3-JF','C7B-Y4-JF','C7L-I-JF','C7L-O-JF','EXT-I2-intersection']:
  m,a,_=old(mid);names=[alias.get('junction_frequency') if n=='osm_junction_nodes_per_road_km' else n for n in m['X_columns']];j=m['X_columns'].index('osm_junction_nodes_per_road_km' if mid.startswith('EXT') else 'junction_frequency');x=a['X'][support].copy();pred=[]
  for val in [oldsupport['JF_P25'],oldsupport['JF_P75']]:
   x[:,j]=val;eta=x@a['theta']+a['offset'][support];pred.append(expit(eta) if mid.startswith('EXT') else np.exp(eta))
  out.append(dict(model_id=mid,N=131,districts=11,JF_P25=oldsupport['JF_P25'],JF_P75=oldsupport['JF_P75'],JF_IQR=oldsupport['JF_IQR'],mean_low=pred[0].mean(),mean_high=pred[1].mean(),finite_difference=(pred[1]-pred[0]).mean(),rate_difference=np.mean((pred[1]-pred[0])/np.exp(a['offset'][support])) if mid in ['C7B-Y3-JF','C7B-Y4-JF'] else None,old_refits=0))
 csv('chapter7_batch1_common_support_review.csv',out)
 r=pd.DataFrame(rows);z=r[(r.variable=='junction_frequency')&(r['sample']=='all456')].iloc[0]
 text=f"# Batch1 唯讀補充核對\n\nJ/L使用原未四捨五入係數，d={z.count_reporting_coefficient_difference:.12g}；局部比例絕對上限{z.local_absolute_bound_pp:.6f}pp，實際等里count-derived AME={z.count_derived_share_AME_pp:.6f}pp，fractional AME={z.fractional_AME_pp:.6f}pp。兩者精確+1有限差分分別{z.count_exact_finite_difference_pp:.6f}／{z.fractional_exact_finite_difference_pp:.6f}pp，不能與局部導數混用。\n\n差異未顯示實作錯誤：兩count有自由logA，原fraction無此項；ratio of conditional means與conditional expectation of fraction、等里與預測數加權目標不同。原『相容描述』只指方向，不代表幅度相等；本補充明確收窄該措辭，不強迫一致。未重擬任何前序模型。\n\n131里／11區支持集合、P25/P75/IQR原樣保持。與全456及排除325里之環境分布、每里排除原因、四負擔及I/O標準化見CSV。不外推至456里，不當道路工程介入。\n\n反證保持：非路口JF刪北投反向、LODO−.09195至+.66494件；JU CMR1.048001相較J1.009717；MR fraction僅7/12同向；逐里預測不強迫加總，最大差8.468件。\n"
 (A/'chapter7_batch1_evidence_review_addendum.md').write_text(text,encoding='utf-8');ck('P02','No-fit original bridge bound/AME/finite contrast and fixed131 support audited; estimand/specification differences retained',old_refits=0)

if __name__=='__main__':preflight();previous_review()
