"""Registered U57 fits and finite diagnostics. Historical models never fit."""
from pathlib import Path
import sys,time,warnings,itertools
import numpy as np,pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples,adjusted_rand_score,normalized_mutual_info_score
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from threadpoolctl import threadpool_limits
import unit57_control as g
R=g.ROOT;O=g.OUT
FEATURE=R/'data/processed/unit57_village_feature_counts.csv'
P47=R/'finding/assets/taipei_final_cluster_selection_delivery';P51=R/'finding/assets/taipei_external_comparison_design_explainability'
def csv(name,d):d.to_csv(O/name,index=False,float_format='%.17g',encoding='utf8',lineterminator='\n',compression={'method':'gzip','mtime':0} if name.endswith('.gz') else None)
def rc(p,**kw):return pd.read_csv(p,dtype={'village_id':str,'period':str},na_values=['__MISSING__'],**kw)
def load():
 assert g.sha(FEATURE)==g.read(O/'candidate_feature_registry.json')['prepared_sha256'];d=rc(FEATURE);return {period:x.sort_values('village_id').reset_index(drop=True) for period,x in d.groupby('period')}
def counts(d,fam):return d[[f'{fam}_{j}_count' for j in range(g.FAMILIES[fam])]].to_numpy(float)
def composition(N,alpha=0,pi=None):
 den=N.sum(1);P=np.divide(N,den[:,None],out=np.full_like(N,np.nan,dtype=float),where=den[:,None]>0)
 if pi is None:pi=np.nanmean(P,axis=0)
 Q=np.divide(N+alpha*np.asarray(pi),den[:,None]+alpha,out=np.full_like(N,np.nan,dtype=float),where=(den[:,None]+alpha)>0);Q[den==0]=np.nan;return P,Q,np.asarray(pi)
def predict(N,model):
 _,Q,_=composition(N,model['alpha'],model['pi']);valid=N.sum(1)>0;y=np.full(len(N),-1,int);dist=np.full((len(N),model['k']),np.nan);dist[valid]=cdist(np.sqrt(Q[valid]),np.array(model['centers']));y[valid]=dist[valid].argmin(1);return y,dist,Q
def variance(X,y):
 ok=np.isfinite(X).all(1)&(y>=0);X=X[ok];y=y[ok];mu=X.mean(0);t=((X-mu)**2).sum(0);w=np.zeros(X.shape[1]);b=w.copy()
 for k in sorted(set(y)):
  q=X[y==k];m=q.mean(0);w+=((q-m)**2).sum(0);b+=len(q)*(m-mu)**2
 assert np.allclose(t,w+b,rtol=1e-10,atol=1e-10)
 return {'N':len(X),'TSS':float(t.sum()),'WSS':float(w.sum()),'BSS':float(b.sum()),'retention':float(b.sum()/t.sum()) if t.sum()>0 else None,'per_feature_TSS':t,'per_feature_WSS':w,'per_feature_BSS':b,'per_feature_retention':np.divide(b,t,out=np.full_like(t,np.nan),where=t>0)}
def align(ref,alt,k):
 tab=np.array([[int(((ref==i)&(alt==j)).sum()) for j in range(k)] for i in range(k)]);a,b=linear_sum_assignment(-tab);mp={int(j):int(i) for i,j in zip(a,b) if tab[i,j]>0};mapped=np.array([mp.get(int(j),-1) for j in alt]);return mapped,mp,tab
def fit_one(spec,N,ids):
 path=O/'models'/(spec['fit_id']+'.json');ledger=g.read(O/'unit57_fit_ledger.json');old=[x for x in ledger['fits'] if x['fit_id']==spec['fit_id']]
 if old:
  if path.exists():
   model=g.read(path);assert model['fit_id']==spec['fit_id'] and model['training_ids']==list(ids)
   if old[0]['status']!='completed':old[0].update(status='completed',model_sha256=g.sha(path));g.save('unit57_fit_ledger.json',ledger)
   return model
  raise RuntimeError('Started fit has no durable parameters; do not silently refit: '+spec['fit_id'])
 g.authorize('candidate_fit',spec['family'],spec['k'],spec['fit_id']);P,Q,pi=composition(N,spec['alpha']);assert np.isfinite(Q).all() and np.allclose(Q.sum(1),1)
 entry={'fit_id':spec['fit_id'],'phase':spec['phase'],'n_init':20,'status':'started','training_n':len(ids),'training_ids_sha256':__import__('hashlib').sha256('\n'.join(ids).encode()).hexdigest()};ledger['fits'].append(entry);g.save('unit57_fit_ledger.json',ledger);start=time.time()
 with threadpool_limits(limits=1),warnings.catch_warnings(record=True) as ww:
  km=KMeans(n_clusters=spec['k'],init='k-means++',n_init=20,max_iter=300,tol=1e-4,algorithm='lloyd',random_state=spec['seed']);km.fit(np.sqrt(Q))
 model={**spec,'training_ids':list(ids),'training_valid_accidents':int(N.sum()),'training_counts_sha256':__import__('hashlib').sha256(np.asarray(N,dtype='<f8').tobytes()).hexdigest(),'pi':pi,'centers':km.cluster_centers_,'labels':km.labels_,'inertia':km.inertia_,'iterations':km.n_iter_,'warnings':[str(x.message) for x in ww],'seconds':time.time()-start,'effective_K':len(set(km.labels_)),'training_period':'2024' if spec['phase']=='annual' else 'Pooled','original_model_refit':False}
 g.write(path,model);entry.update(status='completed',model_sha256=g.sha(path),seconds=model['seconds']);g.save('unit57_fit_ledger.json',ledger);return g.read(path)
def original():
 models=g.read(P47/'final_cluster_model_registry.json')['models'];raw=rc(R/'data/processed/taipei_final_analytical_pooled.csv',usecols=['specification','village_id']+g.F+[f.removesuffix('_ratio')+s for f in g.F for s in ['_numerator','_denominator']]);raw=raw[raw.specification.eq('S0')].set_index('village_id').sort_index();meta=rc(P47/'final_pooled_cluster_assignments.csv').sort_values('village_id').reset_index(drop=True)
 import taipei_cross_year_temporal_stability_support as old
 matrices=old.load_matrices(R,[models[m]['matrix_key'] for m in ['A-M03-K3','A-M04-K2']]);arrays={}
 for mid in ['A-M03-K3','A-M04-K2']:
  m=models[mid];ids=m['fitting_village_ids'];X=matrices[m['matrix_key']].loc[ids].to_numpy();assert old.s.prep.matrix_digest(ids,g.F,X)==m['matrix_fingerprint'];arrays[mid]=X
 return raw,meta,models,arrays
def audit_original_and_joint():
 g.authorize('audit');features=load();d=features['Pooled'];raw,meta,models,arrays=original();ids=d.village_id.tolist();assert ids==raw.index.tolist()==meta.village_id.tolist();P=raw[g.F];m=models['A-M03-K3'];N=raw[[f.removesuffix('_ratio')+'_numerator' for f in g.F]].to_numpy(float);den=raw[[f.removesuffix('_ratio')+'_denominator' for f in g.F]].to_numpy(float);smooth=(N+np.array(m['prior_alpha']))/(den+np.array(m['prior_alpha'])+np.array(m['prior_beta']));ss=pd.DataFrame(smooth,index=P.index,columns=g.F)
 for label,df in [('original',P),('smoothed',ss)]:
  for method in ['pearson','spearman']:csv(f'{label}_feature_{method}.csv',df.corr(method=method).rename_axis('feature').reset_index())
 csv('original_feature_pairwise_valid_N.csv',P.notna().astype(int).T.dot(P.notna().astype(int)).rename_axis('feature').reset_index())
 concept=[]
 for j,f in enumerate(g.F):concept.append({'feature':f,'dimension':'Time' if j<4 else 'Location' if j==4 else 'Collision','measurement':'original numerator / own valid denominator','common_concept':'事故時間邊際' if j<4 else '事故地點背景' if j==4 else '部分互斥碰撞類別邊際','potential_overlap':'週末與時段交疊；早/晚/深夜不是完整24h' if j<4 else '地點與任何時段碰撞可交疊' if j==4 else '追撞13、側撞16、人車1–9互斥，但原三類未涵蓋其他有效型態','research_justification':'以指定尺度壓縮事故多面向邊際輪廓；非要求高度相關','limitation':'共同分母／閉合約束／不同有效分母／有限數及平滑影響；非共同形成機制'})
 csv('original_feature_conceptual_audit.csv',pd.DataFrame(concept));decomp={}
 for mid,X in arrays.items():
  y=np.array(models[mid]['original_labels']);z=variance(X,y);b=z['per_feature_BSS'];decomp[mid]={'total':z,'allocated_distance_weights':np.square(models[mid]['preprocessing']['root_weights']),'observed_BSS_contribution':b/b.sum(),'blocks':{name:{'TSS':z['per_feature_TSS'][idx].sum(),'BSS':b[idx].sum(),'share_of_total_BSS':b[idx].sum()/b.sum()} for name,idx in [('Time',[0,1,2,3]),('Location',[4]),('Collision',[5,6,7])]}}
 g.save('original_model_information_decomposition.json',{'feature_order':g.F,'models':decomp,'weight_vs_observed_contribution':'allocated distance weights are not observed BSS shares','original_models_refitted':False})
 # Joint common denominators, not marginal products, supply all conditionals.
 J=counts(d,'TC20').reshape(-1,5,4);TL=d[[f'TL10_{j}_count' for j in range(10)]].to_numpy().reshape(-1,5,2);CL=d[[f'CL8_{j}_count' for j in range(8)]].to_numpy().reshape(-1,4,2);rows=[];narr=[]
 scopes=[('city','all',np.ones(456,bool))]+[(m,str(k),meta[m+'_label'].eq(k).to_numpy()) for m in ['primary','comparison'] for k in sorted(meta[m+'_label'].unique())]
 for model,k,mask in scopes:
  for relation,A,namesr,namesc in [('time_collision',J,g.TIME,g.COLLISION),('time_location',TL,g.TIME,['not_intersection','intersection']),('collision_location',CL,g.COLLISION,['not_intersection','intersection'])]:
   x=A[mask];total=x.sum(0)
   for i in range(x.shape[1]):
    for j in range(x.shape[2]):
     cell=x[:,i,j];rd=x[:,i,:].sum(1);cd=x[:,:,j].sum(1)
     for conditioning,denom,name in [('row',rd,namesr[i]),('column',cd,namesc[j])]:
      ok=denom>0;rows.append({'model':model,'cluster':k,'relation':relation,'row':namesr[i],'column':namesc[j],'conditioning':conditioning,'valid_village_N':int(ok.sum()),'conditioning_accident_N':int(denom.sum()),'joint_accident_N':int(cell.sum()),'pooled_conditional':float(cell.sum()/denom.sum()) if denom.sum()>0 else None,'equal_village_conditional_mean':float(np.mean(cell[ok]/denom[ok])) if ok.any() else None})
  if model=='primary':
   y=int(k);a=P.iloc[np.where(mask)[0]];side=a.side_collision_ratio;late=a.late_night_ratio;table=J[mask].sum(0);p=table/table.sum();narr.append({'original_cluster':y,'name':meta.loc[mask,'primary_name'].iloc[0] if 'primary_name' in meta else ['側撞偏高、深夜偏低型','追撞偏高、路口比例偏低型','追撞偏低、週末偏高型'][y],'raw_feature_means':a.mean().to_dict(),'raw_feature_medians':a.median().to_dict(),'fraction_side_above_city':float(side.gt(P.side_collision_ratio.mean()).mean()),'fraction_late_below_city':float(late.lt(P.late_night_ratio.mean()).mean()),'fraction_joint_side_high_late_low':float((side.gt(P.side_collision_ratio.mean())&late.lt(P.late_night_ratio.mean())).mean()),'joint_N':int(table.sum()),'P_side_and_late':p[4,1],'P_side_given_late':table[4,1]/table[4].sum(),'P_late_given_side':table[4,1]/table[:,1].sum(),'independence_reference_side_and_late':p[4].sum()*p[:,1].sum(),'supported':'邊際比例共同輪廓與實際條件比例可描述；須分開比較','unsupported':'同一群平均高低不證明側撞集中非深夜的共同機制，也非行為目的／因果'})
 csv('conditional_accident_relationships.csv',pd.DataFrame(rows));g.save('original_cluster_narrative_audit.json',{'clusters':narr,'original_feature_correlations':{'side_late_Pearson':P.side_collision_ratio.corr(P.late_night_ratio),'side_late_Spearman':P.side_collision_ratio.corr(P.late_night_ratio,method='spearman')},'city_joint_P':(J.sum(0)/J.sum()),'city_P_side_given_late':J[:,4,1].sum()/J[:,4,:].sum(),'city_P_late_given_side':J[:,4,1].sum()/J[:,:,1].sum(),'no_independence_or_mechanism_test':True})
 evals={'A8':arrays['A-M03-K3'],'Time':np.sqrt(counts(d,'T5')/d.T5_n.to_numpy()[:,None]),'Collision':np.sqrt(counts(d,'C4')/d.C4_n.to_numpy()[:,None]),'Joint':np.sqrt(counts(d,'TC20')/d.TC20_n.to_numpy()[:,None]),'Location':P[['intersection_ratio']].to_numpy(),'Joint_residual':(J/J.sum((1,2))[:,None,None]-(J.sum(2)/J.sum((1,2))[:,None])[:,:,None]*(J.sum(1)/J.sum((1,2))[:,None])[:,None,:]).reshape(-1,20)}
 for fam,key in [('T5','Time_smooth'),('C4','Collision_smooth'),('TC20','Joint_smooth')]:evals[key]=np.sqrt(composition(counts(d,fam),10)[1])
 common=np.logical_and.reduce([np.isfinite(x).all(1) for x in evals.values()]);assert common.sum()>4;np.savez_compressed(O/'common_evaluation_arrays.npz',ids=np.array(ids),common_mask=common,**evals)
 g.save('common_evaluation_space_registry.json',{'spaces':{key:{'dimensions':x.shape[1],'scale':'raw signed residual' if key=='Joint_residual' else 'frozen M03 standardized smoothed A8' if key=='A8' else 'raw proportion' if key=='Location' else 'sqrt composition','source':'Formal frozen M03 matrix' if key=='A8' else 'new verified eventwise family counts','common_N':int(common.sum())} for key,x in evals.items()},'primary_spaces':['A8','Time','Collision','Joint','Location','Joint_residual'],'common_village_ids':np.array(ids)[common],'array_sha256':g.sha(O/'common_evaluation_arrays.npz'),'new_Scaler_fit':False})
 g.checkpoint('original_audit_complete','A8 conceptual/correlation/block/narrative and true event conditional audit; common spaces fixed','Execute registered fits; originals read only',[O/'original_cluster_narrative_audit.json',O/'common_evaluation_arrays.npz']);print('Original audit complete; side/late correlation',P.side_collision_ratio.corr(P.late_night_ratio))
def train_all():
 g.authorize('evaluate');g.verify_previous();data=load();reg=g.read(O/'candidate_model_experiment_registry.json')['fits'];models={}
 for phase in ['main','raw','subsample','annual']:
  for fam in g.FAMILIES:
   for spec in [r for r in reg if r['phase']==phase and r['family']==fam]:
    d=data['2024' if phase=='annual' else 'Pooled'];N=counts(d,fam);valid=np.where(N.sum(1)>0)[0]
    if phase=='subsample':valid=np.sort(np.random.default_rng(spec['sample_seed']).choice(valid,size=int(np.floor(.8*len(valid))),replace=False))
    fit_one(spec,N[valid],d.village_id.iloc[valid].tolist())
   if phase!='main':g.checkpoint('fits_'+phase+'_'+fam,phase+' '+fam+' registered fits saved','Continue remaining registry only; completed fits restored without refit')
  if phase=='main':g.checkpoint('primary_models_complete','All12 primary U57 models saved','Registered raw,subsample and2024 training fits only')
 ledger=g.read(O/'unit57_fit_ledger.json');assert len(ledger['fits'])==396 and all(x['status']=='completed' for x in ledger['fits']);print('All registered fits complete:396 calls,7920 starts;original refits0')
def analyze_models():
 data=load();d=data['Pooled'];raw,meta,originalmodels,arrays=original();ids=d.village_id.tolist();A=np.load(O/'common_evaluation_arrays.npz',allow_pickle=False);spaces={k:A[k] for k in A.files if k not in ['ids','common_mask']};common=A['common_mask'];models={};assign=[];metrics=[];profiles={};sub=[];subassign=[];boot=[];bootassign=[];bootmembers=[];annual={};low=[];rawsens=[];ret=[];perfeat=[]
 def retention(mid,y,kind,k,mask=common):
  for space,X in spaces.items():
   valid=mask&(y>=0)&np.isfinite(X).all(1);v=variance(X[valid],y[valid]);ret.append({'model_id':mid,'model_kind':kind,'K':k,'evaluation_space':space,'common_N':int(valid.sum()),'TSS':v['TSS'],'WSS':v['WSS'],'BSS':v['BSS'],'retention':v['retention']})
   for j,(t,b,r) in enumerate(zip(v['per_feature_TSS'],v['per_feature_BSS'],v['per_feature_retention'])):perfeat.append({'model_id':mid,'evaluation_space':space,'feature_index':j,'feature':g.F[j] if space=='A8' else str(j),'K':k,'N':int(valid.sum()),'TSS':t,'BSS':b,'retention':r})
 labels={mid:np.array(originalmodels[mid]['original_labels']) for mid in ['A-M03-K3','A-M04-K2']}
 for mid,y in labels.items():retention(mid,y,'historical',len(set(y)))
 retention('U57-K1-analytic',np.zeros(len(d),int),'no_classification',1)
 for fam,n in g.FAMILIES.items():
  N=counts(d,fam);P=composition(N)[0];eligible=N.sum(1)>0;eval_ids=np.where(eligible)[0]
  # Exactly20 within-village categorical record resamples; common draws across K.
  rng=np.random.default_rng(575000+list(g.FAMILIES).index(fam));resamples=[]
  for r in range(20):resamples.append(np.array([rng.multinomial(int(row.sum()),row/row.sum()) if row.sum()>0 else row for row in N]))
  np.savez_compressed(O/('accident_resampled_counts_'+fam+'.npz'),counts=np.array(resamples,dtype=np.int64),ids=np.array(ids),seed=np.array(575000+list(g.FAMILIES).index(fam)))
  for k in g.KS:
   mid=f'U57-{fam}-K{k}';model=g.read(O/'models'/(mid+'-main.json'));models[mid]=model;y,dist,Q=predict(N,model);labels[mid]=y;X=np.sqrt(Q[eligible]);sil=np.full(len(d),np.nan);sil[eligible]=silhouette_samples(X,y[eligible]);var=variance(X,y[eligible]);ordered=np.sort(dist,axis=1);margin=ordered[:,1]-ordered[:,0]
   metric={'model_id':mid,'family':fam,'dimensions':n,'K':k,'N':int(eligible.sum()),'silhouette':float(np.nanmean(sil)),'negative_silhouette_n':int(np.sum(sil<0)),'negative_silhouette_share':float(np.mean(sil[eligible]<0)),'TSS':var['TSS'],'WSS':var['WSS'],'BSS':var['BSS'],'BSS_TSS':var['retention'],'fitted_center_inertia':model['inertia'],'cluster_sizes':[int((y==j).sum()) for j in range(k)],'smallest_cluster':min((y==j).sum() for j in range(k)),'iterations':model['iterations'],'feature_weights':'none beyond sqrt composition; equal village','model_fingerprint':g.sha(O/'models'/(mid+'-main.json'))}
   group=[]
   for j in range(k):
    ok=y==j;J=counts(d,'TC20')[ok].sum(0).reshape(5,4);jp=J/J.sum();rep=sorted(np.where(ok)[0],key=lambda i:(dist[i,j],ids[i]))[0];boundary=sorted(np.where(ok)[0],key=lambda i:(margin[i],ids[i]))[0]
    group.append({'cluster':j,'N':int(ok.sum()),'raw_mean':P[ok].mean(0),'raw_median':np.median(P[ok],axis=0),'raw_sd':P[ok].std(0,ddof=1),'raw_Q1':np.quantile(P[ok],.25,axis=0),'raw_Q3':np.quantile(P[ok],.75,axis=0),'smoothed_mean':Q[ok].mean(0),'accident_aggregate_composition':N[ok].sum(0)/N[ok].sum(),'effective_accidents':int(N[ok].sum()),'denominator_summary':{'min':float(N[ok].sum(1).min()),'median':float(np.median(N[ok].sum(1))),'max':float(N[ok].sum(1).max())},'zero_cell_share':float((N[ok]==0).mean()),'silhouette_mean':float(sil[ok].mean()),'silhouette_negative_share':float((sil[ok]<0).mean()),'representative_village_id':ids[rep],'boundary_village_id':ids[boundary],'representative_full_curve':P[rep],'boundary_full_curve':P[boundary],'centroid_sqrt':model['centers'][j],'within_village_curves':{'village_ids':np.array(ids)[ok],'raw_proportions':P[ok]},'all_A8_withheld_description':raw[g.F].iloc[np.where(ok)[0]].mean().to_dict(),'T5_mean':d.loc[ok,[f'T5_{v}_raw' for v in range(5)]].mean().to_numpy(),'T24_mean':d.loc[ok,[f'T24_{v}_raw' for v in range(24)]].mean().to_numpy(),'weekday_curve':np.nanmean(d.loc[ok,[f'WD24_{v}_raw' for v in range(24)]].to_numpy(),axis=0),'weekend_curve':np.nanmean(d.loc[ok,[f'WE24_{v}_raw' for v in range(24)]].to_numpy(),axis=0),'weekday_aggregate_curve':d.loc[ok,[f'WD24_{v}_count' for v in range(24)]].sum().to_numpy()/d.loc[ok,'WD24_n'].sum(),'weekend_aggregate_curve':d.loc[ok,[f'WE24_{v}_count' for v in range(24)]].sum().to_numpy()/d.loc[ok,'WE24_n'].sum(),'C4_mean':d.loc[ok,[f'C4_{v}_raw' for v in range(4)]].mean().to_numpy(),'TC20_mean':d.loc[ok,[f'TC20_{v}_raw' for v in range(20)]].mean().to_numpy().reshape(5,4),'TC20_aggregate_P':jp,'TC20_aggregate_minus_independence':jp-jp.sum(1)[:,None]*jp.sum(0)[None,:],'TC20_time_given_collision':J/J.sum(0)[None,:],'TC20_collision_given_time':J/J.sum(1)[:,None],'candidate_name':f'{fam}原生群{j}（完整輪廓待下方命名審查）','causal_or_purpose_label':False})
   profiles[mid]={'model_id':mid,'family':fam,'K':k,'groups':group,'center_pairwise_distances':cdist(model['centers'],model['centers']),'smoothing_alpha':10,'pi':model['pi'],'naming_policy':'observed distribution only; no commuting/residential/business/nightlife/risk label'}
   for i,vid in enumerate(ids):assign.append({'model_id':mid,'family':fam,'K':k,'village_id':vid,'eligible':bool(eligible[i]),'label':int(y[i]) if eligible[i] else None,'silhouette':sil[i],'nearest_distance':ordered[i,0],'second_distance':ordered[i,1],'absolute_margin':margin[i],'distances':__import__('json').dumps(dist[i].tolist()),'valid_accidents':N[i].sum()})
   aris=[];nmis=[];seen=np.zeros(len(ids),int);agree=np.zeros(len(ids),int)
   for r in range(30):
    submodel=g.read(O/'models'/(mid+f'-sub{r+1:02d}.json'));trainids=submodel['training_ids'];ix=np.array([ids.index(v) for v in trainids]);sy=np.array(submodel['labels']);aligned,mp,tab=align(y[ix],sy,k);ari=adjusted_rand_score(y[ix],sy);nmi=normalized_mutual_info_score(y[ix],sy);aris.append(ari);nmis.append(nmi);np.add.at(seen,ix,1);np.add.at(agree,ix,(aligned==y[ix]).astype(int))
    sub.append({'model_id':mid,'repeat':r+1,'training_N':len(ix),'ARI':ari,'NMI':nmi,'mapping':__import__('json').dumps(mp),'overlap_table':__import__('json').dumps(tab.tolist()),'unmapped_rows':int((aligned<0).sum()),'group_counts':__import__('json').dumps(np.bincount(sy,minlength=k).tolist()),'reference_groups_present':__import__('json').dumps(np.bincount(y[ix],minlength=k).tolist()),'mean_center_drift':float(np.mean([np.linalg.norm(np.array(submodel['centers'][j])-np.array(model['centers'][mp[j]])) for j in mp])) if mp else None})
    for i,lab in zip(ix,aligned):subassign.append({'model_id':mid,'repeat':r+1,'village_id':ids[i],'aligned_label':int(lab),'reference_label':int(y[i]),'mapped':bool(lab>=0)})
   metric.update(subsample_ARI_median=float(np.median(aris)),subsample_ARI_P5=float(np.quantile(aris,.05)),subsample_ARI_Q1=float(np.quantile(aris,.25)),subsample_ARI_Q3=float(np.quantile(aris,.75)),subsample_NMI_median=float(np.median(nmis)))
   hold=np.zeros(len(ids),int);bootaris=[]
   for r,BN in enumerate(resamples):
    by,_,_=predict(BN,model);bootaris.append(adjusted_rand_score(y[eligible],by[eligible]));hold+=(by==y);tab=np.array([[( (y==a)&(by==b)).sum() for b in range(k)] for a in range(k)]);boot.append({'model_id':mid,'repeat':r+1,'ARI':bootaris[-1],'label_agreement':float((by[eligible]==y[eligible]).mean()),'transition_table':__import__('json').dumps(tab.tolist()),'fit_performed':False,'resampling':'within-village full categorical record; exact multinomial count equivalence; TC20 joint cells sampled together'})
    for i in eval_ids:bootmembers.append({'model_id':mid,'repeat':r+1,'village_id':ids[i],'reference_label':int(y[i]),'sampled_label':int(by[i])})
   for i,vid in enumerate(ids):bootassign.append({'model_id':mid,'village_id':vid,'valid_accidents':N[i].sum(),'subsample_seen':seen[i],'subsample_agreed':agree[i],'subsample_stability':agree[i]/seen[i] if seen[i] else None,'accident_draws':20,'original_label_held':int(hold[i]),'accident_label_retention':hold[i]/20,'conditional_on_fixed_model':True})
   metric.update(accident_sampling_ARI_median=float(np.median(bootaris)),accident_sampling_village_retention_median=float(np.median(hold[eligible]/20)),N_vs_label_retention_Spearman=pd.Series(N[eligible].sum(1)).corr(pd.Series(hold[eligible]/20),method='spearman'))
   annualmodel=g.read(O/'models'/(mid+'-year2024.json'));assert annualmodel['training_period']=='2024';N24=counts(data['2024'],fam);N25=counts(data['2025'],fam);y24,_,Q24=predict(N24,annualmodel);y25,_,Q25=predict(N25,annualmodel);valid=(N24.sum(1)>0)&(N25.sum(1)>0);transition=np.array([[(valid&(y24==a)&(y25==b)).sum() for b in range(k)] for a in range(k)]);annual[mid]={'model_id':mid,'training':'2024 only; no2025 pi/centers; no2025fit','training_village_ids':annualmodel['training_ids'],'training_valid_accidents':annualmodel['training_valid_accidents'],'pi2024':annualmodel['pi'],'common_N':int(valid.sum()),'unassigned_2024':data['2024'].loc[y24<0,'village_id'].tolist(),'unassigned_2025':data['2025'].loc[y25<0,'village_id'].tolist(),'ARI':adjusted_rand_score(y24[valid],y25[valid]),'NMI':normalized_mutual_info_score(y24[valid],y25[valid]),'exact_agreement':float((y24[valid]==y25[valid]).mean()),'transition':transition,'transition_row_shares':np.divide(transition,transition.sum(1)[:,None],out=np.full_like(transition,np.nan,dtype=float),where=transition.sum(1)[:,None]>0),'village_ids':ids,'labels2024':y24,'labels2025_fixed2024':y25,'N2024':N24.sum(1),'N2025':N25.sum(1),'fixed_cohort_profiles':{str(j):{'2024':composition(N24)[0][valid&(y24==j)].mean(0),'2025':composition(N25)[0][valid&(y24==j)].mean(0)} for j in range(k)},'dynamic_profiles':{'2024':{str(j):composition(N24)[0][y24==j].mean(0) for j in range(k)},'2025':{str(j):composition(N25)[0][y25==j].mean(0) for j in range(k)}}};metric.update(annual_ARI=annual[mid]['ARI'],annual_exact_agreement=annual[mid]['exact_agreement'])
   for threshold in [10,20]:
    mask=common&(N.sum(1)>=threshold);native=variance(np.sqrt(Q[mask]),y[mask]);ns=float(np.mean(silhouette_samples(np.sqrt(Q[mask]),y[mask]))) if 1<len(set(y[mask]))<mask.sum() else None
    for space,xx in spaces.items():
     z=variance(xx[mask],y[mask]);full=variance(xx[common],y[common]);low.append({'model_id':mid,'family':fam,'K':k,'minimum_valid_N':threshold,'retained_villages':int(mask.sum()),'cluster_retained':__import__('json').dumps([int((mask&(y==j)).sum()) for j in range(k)]),'space':space,'retention':z['retention'],'original_full_retention':full['retention'],'delta_pp':100*(z['retention']-full['retention']) if z['retention'] is not None and full['retention'] is not None else None,'native_silhouette':ns,'native_BSS_TSS':native['retention'],'common_A8_silhouette':float(np.mean(silhouette_samples(spaces['A8'][mask],y[mask]))) if 1<len(set(y[mask]))<mask.sum() else None,'group_raw_means':__import__('json').dumps([P[mask&(y==j)].mean(0).tolist() for j in range(k)])})
   rmodel=g.read(O/'models'/(mid+'-raw.json'));ry,_,_=predict(N,rmodel);labels[mid+'-raw']=ry;retention(mid,y,'primary',k);retention(mid+'-raw',ry,'alpha0',k);rawsens.append({'model_id':mid,'ARI_alpha0_vs10':adjusted_rand_score(y[eligible],ry[eligible]),'NMI':normalized_mutual_info_score(y[eligible],ry[eligible]),'raw_silhouette':float(np.mean(silhouette_samples(np.sqrt(P[eligible]),ry[eligible]))),'raw_cluster_sizes':__import__('json').dumps(np.bincount(ry[eligible],minlength=k).tolist()),'lowN_lt20_changed_partition':'ARI/NMI label-invariant; raw originalIDs not directly equated','model_fingerprint':g.sha(O/'models'/(mid+'-raw.json'))});metrics.append(metric)
  g.checkpoint('reliability_'+fam,'30 subsamples,20 fixed-model accident draws,2024→2025,lowN/raw diagnostics saved in memory for '+fam,'Finish all registered family reliability summaries')
 csv('candidate_model_assignments.csv',pd.DataFrame(assign));csv('candidate_model_metrics.csv',pd.DataFrame(metrics));g.save('candidate_model_profiles.json',profiles);csv('candidate_subsample_stability.csv',pd.DataFrame(sub));csv('candidate_subsample_memberships.csv.gz',pd.DataFrame(subassign));csv('candidate_accident_sampling_stability.csv',pd.DataFrame(boot));csv('candidate_accident_sampling_memberships.csv.gz',pd.DataFrame(bootmembers));csv('candidate_village_reliability.csv',pd.DataFrame(bootassign));g.save('candidate_temporal_stability.json',annual);csv('candidate_low_count_sensitivity.csv',pd.DataFrame(low));csv('candidate_smoothing_sensitivity.csv',pd.DataFrame(rawsens));csv('information_retention_matrix.csv',pd.DataFrame(ret));csv('feature_level_information_retention.csv',pd.DataFrame(perfeat))
 summary=pd.DataFrame(metrics);short={}
 for fam in g.FAMILIES:
  x=summary[summary.family.eq(fam)].copy();eligible=x[x.smallest_cluster.ge(max(10,int(np.ceil(.02*len(d)))))];joint=eligible[eligible.silhouette.ge(eligible.silhouette.max()-.02)&eligible.subsample_ARI_median.ge(eligible.subsample_ARI_median.max()-.05)]
  if len(joint):selected=[joint.sort_values('K').iloc[0].model_id];reason='Predeclared minimalK inside silhouette .02 and subsample medianARI .05 windows; full profile/heterogeneity retained'
  elif len(eligible):selected=list(dict.fromkeys([eligible.sort_values(['subsample_ARI_median','K'],ascending=[False,True]).iloc[0].model_id,eligible.sort_values(['silhouette','K'],ascending=[False,True]).iloc[0].model_id]));reason='No common near-best; two explicit separation/stability trade-off candidates retained'
  else:selected=[];reason='No candidate meets predeclared minimum cluster size'
  short[fam]={'models':selected,'reason':reason,'evidence':x.to_dict('records'),'external_values_used':False,'candidate_only_not_formal_adoption':True}
 g.save('candidate_model_shortlist.json',{'families':short,'frozen_before_new_external_comparisons':True,'frozen_protocol_sha256':g.sha(O/'unit57_research_protocol.json'),'all12_results_preserved':True})
 rr=pd.DataFrame(ret);loss=[]
 for row in rr[rr.model_kind.eq('primary')].to_dict('records'):
  references=['A-M04-K2'] if row['K']==2 else ['A-M03-K3'] if row['K']==3 else ['A-M03-K3','A-M04-K2']
  for ref in references:
   b=rr[(rr.model_id==ref)&(rr.evaluation_space==row['evaluation_space'])].iloc[0];loss.append({'candidate':row['model_id'],'reference':ref,'common_K':row['K']==b.K,'candidate_K':row['K'],'reference_K':b.K,'evaluation_space':row['evaluation_space'],'common_N':row['common_N'],'reference_retention':b.retention,'candidate_retention':row['retention'],'loss_pp':100*(b.retention-row['retention']),'interpretation':'matched-K primary comparison' if row['K']==b.K else 'differentK reference; no superiority ranking'})
 csv('information_loss_comparison.csv',pd.DataFrame(loss));g.checkpoint('reliability_information_shortlist_frozen','All396 fits accounted;12 model diagnostics,9 common spaces,raw alternatives,losses and family shortlist durable','Cross-view and limited nine-variable external comparison only after shortlist',list(O.glob('candidate_*.json'))+[O/'candidate_model_metrics.csv',O/'information_retention_matrix.csv']);print(summary[['model_id','silhouette','BSS_TSS','subsample_ARI_median','annual_ARI']].to_string(index=False));print('SHORTLIST',{f:x['models'] for f,x in short.items()})
if __name__=='__main__':
 phase=sys.argv[1] if len(sys.argv)>1 else 'audit'
 {'audit':audit_original_and_joint,'fit':train_all,'evaluate':analyze_models}[phase]()
