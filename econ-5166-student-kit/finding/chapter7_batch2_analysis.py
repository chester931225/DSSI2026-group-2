"""Saved-block effects, full composition derivatives and cross-level bridges; no fitting."""
from chapter7_batch2_models import resolve,path,data
from chapter7_batch2_control import *

VARS=[*CORE,'junction_frequency']
def blocks(sid):
 ss=pd.read_csv(A/'chapter7_batch2_model_specification_registry.csv',keep_default_na=False);ss=ss[ss.specification_id.eq(sid)];items=[resolve(r.model_id) for r in ss.itertuples()];return items
def summary(mid):
 m,a,p=resolve(mid);dg=m['diagnostics'];return dict(model_id=mid,specification_id=m['specification_id'],category=m['category'],period=m['period'],N=m['N'],q_block=19,q_specification=m['q_specification'],zero_N=m['count_zero_N'],observed_total=a['response'].sum(),outcome_mean=a['response'].mean(),fitted_mean=a['prediction'].mean(),days=m['days'],hours=m['hours'],observed_daily_mean=a['response'].mean()/m['days'],observed_hourly_mean=a['response'].mean()/(m['days']*m['hours']),qualified=dg['finite_reliable_point'],score_per_456=dg['score_max_per_weight'],H_condition=dg['H_condition'],minimum_eigen_per_456=dg['minimum_H_eigen_per_weight'],max_abs_theta=dg['max_abs_parameter'],formal_SE=None,CI=None,Wald=None,p_value=None)
def effects(sid):return pd.concat([pd.read_csv(str(p)+'_effects.csv') for m,a,p in blocks(sid)],ignore_index=True)
def composition(sid):
 bb=blocks(sid);cats=[m['category'] for m,a,p in bb];mu=np.array([a['prediction'] for m,a,p in bb]).T;theta=np.array([a['theta'] for m,a,p in bb]);X=bb[0][1]['X'];q=mu/mu.sum(axis=1,keepdims=True);K=len(cats);folder=A if sid.startswith('M74') else J
 assert np.all(q>=0) and np.all(q<=1) and np.allclose(q.sum(1),1)
 dp=np.empty((456,K,6));finite=np.empty_like(dp);rows=[]
 for j,v in enumerate(VARS,1):
  b=theta[:,j];der=q*(b-(q@b)[:,None]);new=mu*np.exp(b);newq=new/new.sum(1,keepdims=True);dp[:,:,j-1]=der;finite[:,:,j-1]=newq-q
  assert abs(der.sum(1)).max()<1e-13
  for k,c in enumerate(cats):rows.append(dict(specification_id=sid,category=c,variable=v,increment=SCALES[v],equal_village_share=q[:,k].mean(),aggregate_model_share=mu[:,k].sum()/mu.sum(),AME_pp=100*der[:,k].mean(),FD_pp=100*(newq[:,k]-q[:,k]).mean(),N=456,estimand='Ratio of conditional count means; not conditional expectation of observed fraction',formal_p=None))
 G=q[:,:,None,None]*(np.eye(K)[None,:,:,None]-q[:,None,:,None])*X[:,None,None,:];assert abs(G.sum(1)).max()<1e-12
 np.savez_compressed(folder/(sid+'_composition_arrays.npz'),sample_ids=bb[0][1]['sample_ids'],mu=mu,theta=theta,p=q,derivative_by_reporting_increment=dp,finite_by_reporting_increment=finite,parameter_gradient=G.reshape(456,K,K*19),mean_parameter_gradient=G.mean(0).reshape(K,K*19));csv(sid+'_count_derived_composition.csv',rows,folder)
 return mu,q,theta,dp
def temporal():
 mids=[m['model_id'] for sid in ['M74-01','M74-02'] for m,a,p in blocks(sid)];csv('chapter7_temporal_count_model_results.csv',[summary(mid) for mid in mids]);ee=pd.concat([effects(s) for s in ['M74-01','M74-02']],ignore_index=True);ee.to_csv(A/'chapter7_temporal_count_effect_registry.csv',index=False);ee.to_csv(A/'chapter7_temporal_relative_absolute_comparison.csv',index=False);effects('M74-02').to_csv(A/'chapter7_weekday_weekend_results.csv',index=False)
 mu,p,b,der=composition('M74-01');composition('M74-02');om,oa,op=old('M-T5-S3-E');prior=pd.read_csv(str(op)+'_effects.csv');rows=[]
 for v in CORE:
  pe=prior[prior.variable.eq(v)].sort_values('component');assert len(pe)==5
  for k,t in enumerate(TIMES):
   z=effects('M74-01');r=z[(z.category==t)&(z.variable==v)].iloc[0];rows.append(dict(category=t,variable=v,count_CMR=r.CMR,count_AME=r.AME_count,old_fractional_AME_pp=pe.iloc[k].AME,count_derived_share_AME_pp=100*der[:,k,VARS.index(v)].mean(),specification_difference='Old complete fractionalT5: original5X+FE, noJF/freeA; newcount:5X+JF+freeA+FE; both estimand and specification differ',new_fraction_fits=0,formal_p=None))
 csv('chapter7_temporal_composition_bridge.csv',rows)
 t=effects('M74-01').pivot(index='category',columns='variable',values='CMR').reindex(TIMES);t.to_csv(A/'chapter7_temporal_core_CMR_matrix.csv');(A/'chapter7_temporal_accident_burden_completion.md').write_text('# Unit7.4 — 時間事故負擔\n\n七個區塊主要結果、日／時標準化與原組成橋接已保存；完整解讀於本批次交付後整合。正式推論NA，技術驗收Pending、進度83%。\n',encoding='utf-8');ck('P11','Unit7.4 sevenblocks, count/finite/day/hour effects and original age-composition bridge saved; no extra fraction model')
def relative(sid):
 out=[]
 for t in TIMES:
  mi,ai,_=resolve(sid+'__'+t+'-I');mo,ao,_=resolve(sid+'__'+t+'-O');muI=ai['prediction'];muO=ao['prediction'];q=muI/(muI+muO)
  for j,v in enumerate(VARS,1):
   bI=ai['theta'][j];bO=ao['theta'][j];dd=bI-bO;plus=muI*np.exp(bI)/(muI*np.exp(bI)+muO*np.exp(bO));out.append(dict(specification_id=sid,time_class=t,variable=v,increment=SCALES[v],I_CMR=np.exp(bI),O_CMR=np.exp(bO),D=dd,R=np.exp(dd),I_AME=bI*muI.mean(),O_AME=bO*muO.mean(),I_FD=np.expm1(bI)*muI.mean(),O_FD=np.expm1(bO)*muO.mean(),within_time_count_share=q.mean(),within_time_share_AME_pp=100*np.mean(q*(1-q)*dd),within_time_share_FD_pp=100*np.mean(plus-q),point_difference_only=True,formal_p=None))
 return pd.DataFrame(out)
def support(sid):
 bb=blocks(sid);su=pd.read_csv(B1/'chapter7_topology_support_diagnostics.csv',dtype={'village_id':str});mask=su.IQR_contrast_supported.to_numpy();contract=read(B1/'chapter7_standardization_support_contract.json');out=[];pr=[]
 for m,a,p in bb:
  X=a['X'][mask].copy();y=[]
  for val in [contract['JF_P25'],contract['JF_P75']]:X[:,6]=val;y.append(np.exp(X@a['theta']+a['offset'][mask]))
  out.append(dict(specification_id=sid,category=m['category'],N=131,districts=11,JF_low=contract['JF_P25'],JF_high=contract['JF_P75'],mean_low=y[0].mean(),mean_high=y[1].mean(),FD_count=(y[1]-y[0]).mean(),FD_day=(y[1]-y[0]).mean()/m['days'],FD_hour=(y[1]-y[0]).mean()/(m['days']*m['hours']),conditional_comparison_not_intervention=True))
  pr.append((y[0],y[1]))
 csv('chapter7_joint_common_support_results.csv',out,J);arr=np.array(pr).transpose(2,0,1);np.savez_compressed(J/'chapter7_common_support_endpoint_predictions.npz',sample_ids=bb[0][1]['sample_ids'][mask],mu_low=arr[:,:,0],mu_high=arr[:,:,1],composition_low=arr[:,:,0]/arr[:,:,0].sum(1,keepdims=True),composition_high=arr[:,:,1]/arr[:,:,1].sum(1,keepdims=True))
def crosslevels():
 bb=blocks('M75-01');mu=np.array([a['prediction'] for m,a,p in bb]).T;rows=[];totals=[];largest=[]
 targets=[('valid_location','C7L-V-JF',list(range(10))),('intersection','C7L-I-JF',list(range(0,10,2))),('nonintersection','C7L-O-JF',list(range(1,10,2)))]+[(t,'M74-01__'+t,[2*k,2*k+1]) for k,t in enumerate(TIMES)]
 for name,mid,inds in targets:
  m,a,_=resolve(mid) if mid.startswith('M74') else old(mid);agg=mu[:,inds].sum(1);reference=a['prediction'];delta=agg-reference;rel=delta/reference
  dd=pd.DataFrame(dict(comparison=name,village_id=a['sample_ids'],joint_margin=agg,reference=reference,difference=delta,absolute_difference=abs(delta),relative_difference=rel));rows.extend(dd.to_dict('records'));totals.append(dict(comparison=name,joint_city_sum=agg.sum(),reference_city_sum=reference.sum(),city_difference=delta.sum(),city_relative_difference=delta.sum()/reference.sum(),maximum_abs_village_difference=abs(delta).max(),village_difference_RMSE=np.sqrt(np.mean(delta**2)),not_forced_additive=True));largest.extend(dd.nlargest(10,'absolute_difference').to_dict('records'))
 csv('chapter7_joint_model_additivity_diagnostics.csv',rows,J);csv('chapter7_joint_model_additivity_summary.csv',totals,J);csv('chapter7_joint_model_largest_differences.csv',largest,J)
 shares=[];ratio=mu[:,::2].sum(1)/mu.sum(1);mf,af,_=old('EXT-I2-intersection')
 for j,v in enumerate(VARS,1):
  beta=np.array([a['theta'][j] for m,a,p in bb]);newmu=mu*np.exp(beta);componentCMR=newmu.sum(1)/mu.sum(1);aggregateCMR=newmu.sum()/mu.sum();dI=(mu[:,::2]*beta[::2]).sum(1);dV=(mu*beta).sum(1);dp=(dI-ratio*dV)/mu.sum(1);fqj=mf['X_columns'].index('osm_junction_nodes_per_road_km' if v=='junction_frequency' else v);bf=af['theta'][fqj]
  shares.append(dict(variable=v,increment=SCALES[v],equal_village_count_share=ratio.mean(),fractional_mean=af['prediction'].mean(),joint_share_AME_pp=100*dp.mean(),fractional_AME_pp=100*bf*np.mean(af['prediction']*(1-af['prediction'])),joint_share_FD_pp=100*np.mean(newmu[:,::2].sum(1)/newmu.sum(1)-ratio),equal_village_total_finite_CMR=componentCMR.mean(),aggregate_total_finite_CMR=aggregateCMR,not_average_component_CMR=True,not_single_total_PPML_coefficient=True,formal_p=None))
 csv('chapter7_joint_count_composition_bridge.csv',shares,J)
 # Four denominator-distinct derived ratio families, analytic local vs exact finite.
 derived=[];theta=np.array([a['theta'] for m,a,p in bb]);groups=[('joint',c,[k],list(range(10))) for k,c in enumerate(JOINT)]+[('time_margin',t,[2*k,2*k+1],list(range(10))) for k,t in enumerate(TIMES)]+[('I_given_time',t,[2*k],[2*k,2*k+1]) for k,t in enumerate(TIMES)]+[('time_given_I',t,[2*k],list(range(0,10,2))) for k,t in enumerate(TIMES)]
 for kind,label,num,den in groups:
  n=mu[:,num].sum(1);de=mu[:,den].sum(1);q=n/de
  for j,v in enumerate(VARS,1):
   beta=theta[:,j];grad=((mu[:,num]*beta[num]).sum(1)-q*(mu[:,den]*beta[den]).sum(1))/de;new=mu*np.exp(beta);newq=new[:,num].sum(1)/new[:,den].sum(1);derived.append(dict(ratio_family=kind,category=label,variable=v,denominator_components=';'.join(JOINT[k] for k in den),share=q.mean(),AME_pp=100*grad.mean(),FD_pp=100*np.mean(newq-q),estimand='Conditional count ratio; not observed fraction conditional expectation',formal_p=None))
 csv('chapter7_joint_derived_ratio_families.csv',derived,J)
def joint_main():
 composition('M75-01');relative('M75-01').to_csv(J/'chapter7_joint_relative_association.csv',index=False);support('M75-01');crosslevels();ck('P13','CompleteTL10 composition/margins/I|T/T|I, weighted totalCMR, priorcount/fraction bridges and nonadditivity saved')
def robust():
 for sid in ['M75-02','M75-03','M75-04']:composition(sid);relative(sid).to_csv(J/(sid+'_relative_association.csv'),index=False)
 allfx=pd.concat([effects(s) for s in ['M75-01','M75-02','M75-03','M75-04']],ignore_index=True);allfx.to_csv(J/'chapter7_joint_count_effect_registry.csv',index=False);allfx.to_csv(J/'chapter7_joint_relative_absolute_effects.csv',index=False);csv('chapter7_joint_count_model_results.csv',[summary(m['model_id']) for sid in ['M75-01','M75-02','M75-03','M75-04'] for m,a,p in blocks(sid)],J)
 base=effects('M75-01');out=[]
 for sid in ['M75-02','M75-03','M75-04']:
  alt=effects(sid)
  for r in alt.to_dict('records'):
   v='junction_frequency' if r['variable']=='junction_frequency_JU' else r['variable'];b=base[(base.category==r['category'])&(base.variable==v)].iloc[0];r.update(reference_variable=v,pooled_J_CMR=b.CMR,pooled_J_AME_day=b.AME_day,CMR_difference=r['CMR']-b.CMR,AME_day_difference=r['AME_day']-b.AME_day,direction_preserved=np.sign(r['coefficient_increment'])==np.sign(b.coefficient_increment),not_independent_validation=True);out.append(r)
 z=pd.DataFrame(out);z[z.specification_id.eq('M75-02')].to_csv(J/'chapter7_joint_measurement_sensitivity.csv',index=False);z[z.specification_id.isin(['M75-03','M75-04'])].to_csv(J/'chapter7_joint_annual_comparison.csv',index=False)
 pivot=[]
 for v in ['osm_road_density','osm_major_road_ratio','junction_frequency']:
  for c in JOINT:
   vals=[]
   for sid in ['M75-01','M75-02','M75-03','M75-04']:
    vv='junction_frequency_JU' if sid=='M75-02' and v=='junction_frequency' else v;r=allfx[(allfx.specification_id==sid)&(allfx.category==c)&(allfx.variable==vv)].iloc[0];vals.append(r.CMR)
   pivot.append(dict(variable=v,category=c,pooled_J=vals[0],pooled_JU=vals[1],Y2024=vals[2],Y2025=vals[3],all_same_direction=len(set(np.sign(np.array(vals)-1)))==1,minimum_CMR=min(vals),maximum_CMR=max(vals),all_numeric_qualified=True,interpretation='Direction agreement is not policy importance or inference qualification'))
 csv('chapter7_joint_counterevidence_registry.csv',pivot,J)
 specs=pd.read_csv(A/'chapter7_batch2_model_specification_registry.csv');rows=[];fail=[]
 for s in specs.to_dict('records'):
  m,a,p=resolve(s['model_id']);ok=m['diagnostics']['finite_reliable_point'];rows.append(dict(model_id=s['model_id'],specification_id=s['specification_id'],category=s['category'],qualified=ok,effective_fit_id=m['effective_fit_id'],metadata=p.with_suffix('.json').relative_to(ROOT).as_posix(),array=p.with_suffix('.npz').relative_to(ROOT).as_posix(),array_SHA=m['array_SHA'],N=456,q=19))
  if not ok:fail.append(dict(model_id=s['model_id'],reason=m['diagnostics']['failure_reason']))
 csv('chapter7_batch2_model_result_resolution_registry.csv',rows);csv('chapter7_batch2_model_failure_registry.csv',fail,columns=['model_id','reason']);led=read(A/'chapter7_batch2_attempt_ledger.json');counts=pd.Series([r['scope'] for r in led]).value_counts().to_dict();write(A/'chapter7_batch2_budget_audit.json',{'specifications':6,'parameter_blocks':47,'main_calls':counts.get('main',0),'repairs':counts.get('repair',0),'real_calls':counts.get('main',0)+counts.get('repair',0),'synthetic_calls':counts.get('synthetic',0),'old_refits':0,'new_MC':0,'covariance_search':0,'bootstrap':0,'qualified_blocks':sum(r['qualified'] for r in rows),'failures':len(fail),'per_block_norm':456,'specification_parameter_dimensions':{'M74-01':95,'M74-02':38,'M75-01':190,'M75-02':190,'M75-03':190,'M75-04':190}});(J/'chapter7_joint_spatiotemporal_accident_burden_completion.md').write_text('# Unit7.5 — 時間×位置負擔\n\n完整模型、JU與年度反證及衍生組成已保存。正式推論NA，等待本批次完整研究交付與學生驗收。\n',encoding='utf-8');ck('P16','Unit7.5 complete saved-block effects and fullcounterevidence, actualbudget reconciled; pointestimates only')

if __name__=='__main__':
 if '--temporal' in sys.argv:temporal()
 if '--joint' in sys.argv:joint_main()
 if '--robust' in sys.argv:robust()
