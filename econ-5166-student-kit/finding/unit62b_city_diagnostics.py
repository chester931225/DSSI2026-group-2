"""Bounded candidate diagnostics: no accident outcomes, p values or model fits."""
import json,hashlib,sys
import pandas as pd,numpy as np
from scipy.stats import rankdata
import unit62b_city_control as c
def corr(x,y):
 mask=np.isfinite(x)&np.isfinite(y);a=np.asarray(x)[mask];b=np.asarray(y)[mask]
 if len(a)<3 or np.ptp(a)==0 or np.ptp(b)==0:return np.nan,np.nan,int(mask.sum()),'Insufficient or constant variable'
 return float(np.corrcoef(a,b)[0,1]),float(np.corrcoef(rankdata(a,method='average'),rankdata(b,method='average'))[0,1]),len(a),None
def stats(x):
 x=pd.Series(x);v=x.dropna();q=v.quantile([.05,.25,.5,.75,.95],interpolation='linear')
 return dict(valid_N=len(v),missing_N=int(x.isna().sum()),zero_count=int(v.eq(0).sum()),mean=v.mean(),sd_ddof1=v.std(ddof=1),minimum=v.min(),P5=q.iloc[0],P25=q.iloc[1],P50=q.iloc[2],P75=q.iloc[3],P95=q.iloc[4],maximum=v.max(),IQR=q.iloc[3]-q.iloc[1])
def run():
 c.guard('environment21');c.guard('EXT-I1-I4')
 if (c.OUT/'city_diagnostics_execution.json').exists():print('Saved diagnostics retained; no repeated calculations');return
 f=pd.read_csv(c.DATA/'candidate_taipei_village_junction_features.csv',dtype={'village_id':str});long=pd.read_csv(c.DATA/'candidate_taipei_village_junction_specifications.csv',dtype={'village_id':str});nodes=pd.read_csv(c.DATA/'candidate_topological_junction_nodes.csv',dtype={'village_id':str})
 descriptive=[];districts=[]
 for spec,sub in long.groupby('specification',sort=False):
  for metric in ['node_count','node_density','nodes_per_road_km','J','U','R','Q','uncertainty_share']:descriptive.append(dict(specification=spec,variable=metric,**stats(sub[metric])))
  for district,g in sub.groupby('district_name'):
   districts.append(dict(specification=spec,district_name=district,villages=len(g),node_count_sum=g.node_count.sum(),J_sum=g.J.sum(),U_sum=g.U.sum(),R_sum=g.R.sum(),Q_sum=g.Q.sum(),uncertainty_share_aggregate=g.U.sum()/(g.J.sum()+g.U.sum()) if g.J.sum()+g.U.sum()>0 else np.nan,equal_village_uncertainty_mean=g.uncertainty_share.mean(),count_mean=g.node_count.mean(),count_median=g.node_count.median(),equal_village_density_mean=g.node_density.mean(),aggregate_density=g.node_count.sum()/g.fixed_area_km2.sum(),equal_village_perkm_mean=g.nodes_per_road_km.mean(),aggregate_perkm=g.node_count.sum()/g.compatible_road_length_km.sum()))
 c.csv('junction_descriptive_statistics.csv',pd.DataFrame(descriptive));c.csv('junction_district_summary.csv',pd.DataFrame(districts))
 uncertainty=f[['village_id','district_name','standard_village_name','J_VB1','U_VB1','JU_VB1','uncertainty_share_VB1','fixed_area_km2']].copy();reasons=[];major_reason={}
 for row in nodes.loc[nodes.candidate_type.eq(c.CLASSES['U'])].itertuples():
  for reason in str(row.uncertainty_reason).split('|'):
   reasons.append(dict(village_id=row.village_id,reason=reason,node_id=row.node_id))
 rf=pd.DataFrame(reasons);vc=rf.groupby(['village_id','reason']).size().rename('node_reason_count').reset_index();topreason=vc.sort_values(['village_id','node_reason_count','reason'],ascending=[True,False,True]).drop_duplicates('village_id').set_index('village_id').reason
 uncertainty['main_uncertainty_reason']=uncertainty.village_id.map(topreason).fillna('No uncertain nodes');uncertainty['uncertain_count_rank']=uncertainty.U_VB1.rank(method='min',ascending=False);uncertainty['uncertain_share_rank']=uncertainty.uncertainty_share_VB1.rank(method='min',ascending=False)
 c.csv('junction_uncertainty_diagnostics.csv',uncertainty);c.csv('junction_uncertainty_reasons.csv',rf.groupby('reason').node_id.nunique().rename('unique_uncertain_nodes').reset_index());c.csv('junction_uncertainty_reason_by_village.csv',vc)
 counts=uncertainty.sort_values(['U_VB1','village_id'],ascending=[False,True]).head(10);shares=uncertainty.sort_values(['uncertainty_share_VB1','JU_VB1','village_id'],ascending=[False,False,True]).head(10)
 c.csv('junction_uncertainty_top10_count.csv',counts);c.csv('junction_uncertainty_top10_share.csv',shares)
 c.save('junction_uncertainty_concentration.json',dict(city_J=float(f.J_VB1.sum()),city_U=float(f.U_VB1.sum()),city_uncertainty_share=float(f.U_VB1.sum()/f.JU_VB1.sum()),villages_with_U=int(f.U_VB1.gt(0).sum()),top10_U_sum=float(counts.U_VB1.sum()),top10_share_of_city_U=float(counts.U_VB1.sum()/f.U_VB1.sum()),reason_counts_overlap=True,not_error_rate=True))
 # Per-village details are retained; only six fixed comparisons per family.
 definition=[];definition_summary=[];boundary=[];boundary_summary=[]
 for vb in ['VB1','VB2']:
  for metric,den in [('count',np.ones(len(f))),('density',f.fixed_area_km2),('per_road_km',f.compatible_road_length_km)]:
   j=f['J_'+vb]/den;ju=f['JU_'+vb]/den;delta=ju-j;relative=delta/j.where(j.ne(0));r,rho,n,why=corr(j.to_numpy(),ju.to_numpy())
   definition_summary.append(dict(boundary=vb,variable=metric,J_total_or_mean=j.sum() if metric=='count' else j.mean(),JU_total_or_mean=ju.sum() if metric=='count' else ju.mean(),median_difference=delta.median(),P95_difference=delta.quantile(.95),maximum_difference=delta.max(),Pearson=r,Spearman=rho,valid_N=n,relative_difference_N=int(relative.notna().sum()),zero_J_N=int(j.eq(0).sum()),limitation='Definition sensitivity, not physical truth bounds'))
   for i in f.index:definition.append(dict(village_id=f.village_id[i],district_name=f.district_name[i],boundary=vb,variable=metric,J=j[i],JU=ju[i],absolute_difference=delta[i],relative_difference=relative[i]))
 for expanded in [False,True]:
  label='JU' if expanded else 'J'
  for metric,den in [('count',np.ones(len(f))),('density',f.fixed_area_km2),('per_road_km',f.compatible_road_length_km)]:
   a=f[label+'_VB1']/den;b=f[label+'_VB2']/den;delta=b-a;rr,rho,n,_=corr(a.to_numpy(),b.to_numpy())
   boundary_summary.append(dict(definition=label,variable=metric,VB_S1_total_or_mean=a.sum() if metric=='count' else a.mean(),VB_S2_total_or_mean=b.sum() if metric=='count' else b.mean(),affected_villages=int(delta.abs().gt(1e-10).sum()),maximum_abs_difference=delta.abs().max(),median_difference=delta.median(),Pearson=rr,Spearman=rho,valid_N=n))
   for i in f.index:boundary.append(dict(village_id=f.village_id[i],district_name=f.district_name[i],definition=label,variable=metric,VB_S1=a[i],VB_S2=b[i],difference=delta[i]))
 c.csv('junction_definition_sensitivity.csv',pd.DataFrame(definition_summary));c.csv('junction_definition_sensitivity_by_village.csv',pd.DataFrame(definition));c.csv('junction_boundary_sensitivity.csv',pd.DataFrame(boundary_summary));c.csv('junction_boundary_sensitivity_by_village.csv',pd.DataFrame(boundary));c.checkpoint('C11A',['All four-spec descriptives and uncertainty distributions complete','Fixed J/JU and VB1/VB2 sensitivity details saved'],['Exactly21 environmental pairs and frozen EXT diagnostics'],full_city_constructed=True)
 correlations=[]
 candidates=['osm_junction_node_count_candidate','osm_junction_node_density_candidate','osm_junction_nodes_per_road_km_candidate']
 area_x={'population_density','osm_road_density','observed_signal_location_density','crosswalk_area_ratio'}
 for j in candidates:
  for x in c.CORE+c.EXTRA:
   a=f[j].to_numpy();b=f[x].to_numpy();r,rho,n,why=corr(a,b);shared=j==candidates[1] and x in area_x;nested=j==candidates[2] and x=='osm_road_density'
   correlations.append(dict(candidate=j,existing_X=x,Pearson=r,Spearman=rho,valid_N=n,missing_pair_N=len(f)-n,candidate_zero_N=int(np.sum(a==0)),X_zero_N=int(np.sum(b==0)),shared_area_denominator=shared,road_length_nested_inverse_structure=nested,mathematical_dependency_flag=shared or nested,undefined_reason=why,measurement_limitation='Same-area ratios share1/A; inverse/nested roadL requires inclusive/effective distinction' if shared or nested else 'OSM topology not physical junction truth; registered population not traffic exposure; facilities not independent truth',role='Fixed21 descriptive environmental pairs, no iid p or CI'))
 c.csv('junction_environmental_correlations.csv',pd.DataFrame(correlations));assert len(correlations)==21;c.checkpoint('C12A',['Exactly21 complete Pearson/Spearman/N environmental pairs saved; no outcomes/p-values'],['EXT-I1-I4 X-only diagnostics'],full_city_constructed=True)
 run_designs(f,candidates)
 print(pd.DataFrame(definition_summary).to_string(index=False));print('Top uncertainty',counts.head(3).to_string(index=False))

def run_designs(f,candidates):
 # Match the approved original population district-code order/reference exactly.
 codes=pd.read_csv(c.ROOT/'data/processed/association/taipei_association_pooled.csv',usecols=['village_id','population_district_code'],dtype=str)
 f=f.merge(codes,on='village_id',validate='one_to_one')
 # Construct raw and display-scaled designs; no outcome or conditional model.
 f['log_fixed_area']=np.log(f.fixed_area_km2);designs={'REG-S3':c.CORE,'EXT-I1':c.CORE+[candidates[1]],'EXT-I2':c.CORE+[candidates[2]],'EXT-I3':[x for x in c.CORE if x!='osm_road_density']+[candidates[1]],'EXT-I4':c.CORE+[candidates[0]],'EXT-I4-free-logA':c.CORE+[candidates[0],'log_fixed_area']}
 increments=dict(zip(c.CORE,[10000,.1,.1,10,.1]));increments.update({candidates[0]:100,candidates[1]:100,candidates[2]:10,'log_fixed_area':1})
 diagnostics=[];vifs=[];variation=[];projections=[];sample_rows=[]
 for name,cols in designs.items():
  mask=np.isfinite(f[cols].to_numpy()).all(axis=1);g=f.loc[mask].copy();fe=pd.get_dummies(g.population_district_code,prefix='district',drop_first=True,dtype=float);X=np.column_stack([np.ones(len(g)),g[cols].to_numpy(),fe.to_numpy()]);names=['Intercept']+cols+fe.columns.tolist();scaled=X.copy();zs=X.copy()
  for k,col in enumerate(cols,1):scaled[:,k]/=increments[col];zs[:,k]=(g[col]-g[col].mean())/g[col].std(ddof=0)
  rank=int(np.linalg.matrix_rank(X));sv=np.linalg.svd(X,compute_uv=False);svz=np.linalg.svd(zs,compute_uv=False);diag=dict(design=name,eligible_N=len(g),missing_N=len(f)-len(g),continuous_predictors=len(cols),design_columns=X.shape[1],rank=rank,condition_original=float(np.linalg.cond(X)),condition_reporting_increment=float(np.linalg.cond(scaled)),condition_continuous_zscore=float(np.linalg.cond(zs)),singular_values_original=sv.tolist(),singular_values_zscore=svz.tolist(),columns=names,matched_original_REG_S3_N=len(g),sample_village_ids=g.village_id.tolist(),sample_sha256=hashlib.sha256('\n'.join(g.village_id).encode()).hexdigest(),no_outcome_used=True)
  for k,col in enumerate(cols,1):
   y=zs[:,k];rest=np.delete(zs,k,axis=1);coef=np.linalg.lstsq(rest,y,rcond=None)[0];resid=y-rest@coef;rss=float(resid@resid);tss=float((y-y.mean())@(y-y.mean()));vif=tss/rss if rss>1e-20 else np.inf
   vifs.append(dict(design=name,variable=col,N=len(g),VIF=vif,flag_ge5=vif>=5,flag_ge10=vif>=10,zero_variation=tss==0,automatic_deletion=False));projections.append(dict(design=name,dependent_X=col,N=len(g),regressors=rest.shape[1],role='X-only algebraic projection, no accident outcome fit'))
   for district,sub in g.groupby('district_name'):variation.append(dict(design=name,variable=col,district_name=district,N=len(sub),within_sd_ddof1=sub[col].std(ddof=1),unique_values=sub[col].nunique(),zero_variation=sub[col].nunique()<=1))
  diag['maximum_VIF']=max(v['VIF'] for v in vifs if v['design']==name);diagnostics.append(diag)
 c.csv('junction_candidate_vif.csv',pd.DataFrame(vifs));c.csv('junction_within_district_variation.csv',pd.DataFrame(variation));c.save('junction_candidate_design_diagnostics.json',dict(designs=diagnostics,district_reference_code=sorted(f.population_district_code.unique())[0],district_dummy_order='Approved original sorted population_district_code; original REG-S3 reference retained',raw_outcome_used=False,X_only_projection_count=len(projections),matched_samples_all456=all(x['eligible_N']==456 for x in diagnostics),INT_S2_explored=False,EXT_I5_I6_created=False,three_log_identity_design_forbidden=True));c.save('X_only_projection_ledger.json',dict(projections=projections,total=len(projections),accident_outcome_fits=0,counted_toward171_budget=False,initial_district_name_reference_projection_calls=35,corrected_original_district_code_reference_projection_calls=35,actual_projection_calls=70,reason='FE reference affects singular values/condition number; original code-based reference restored. No repeated environmental pairs, candidates, QA, PBF or roads.'))
 c.save('city_diagnostics_execution.json',dict(environment_pairs=21,unique_X_designs=len(designs),X_only_projections=len(projections),candidate_models_added_to171=0,real_accident_outcome_fits=0,outcome_correlations=0,iid_p_CI=0,formal_tests=0,core_variables_removed=0))
 c.checkpoint('C13A',['Six fixed design variants incl EXT-I4 free-logA audit; X-only VIF/rank/conditions complete'],['Evidence-based candidate adoption assessment, validation and delivery'],full_city_constructed=True)
 print(pd.DataFrame(diagnostics)[['design','eligible_N','design_columns','rank','maximum_VIF','condition_continuous_zscore']].to_string(index=False))
if __name__=='__main__':
 if '--design-only' in sys.argv:
  f=pd.read_csv(c.DATA/'candidate_taipei_village_junction_features.csv',dtype={'village_id':str});run_designs(f,['osm_junction_node_count_candidate','osm_junction_node_density_candidate','osm_junction_nodes_per_road_km_candidate'])
 else:run()
