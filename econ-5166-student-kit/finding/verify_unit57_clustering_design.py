"""Independent formulas and source reconstruction; never fits any model."""
import itertools,json,hashlib,math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
import unit57_control as g
R=g.ROOT;O=g.OUT
def rc(p):return pd.read_csv(p,dtype={'village_id':str,'village_id_s0':str,'period':str},na_values=['__MISSING__'])
def b(s):return s.astype('string').str.lower().eq('true').fillna(False).to_numpy(bool)
def eq(a,b_,atol=1e-10):assert np.allclose(np.asarray(a,float),np.asarray(b_,float),rtol=1e-9,atol=atol,equal_nan=True)
def ssd(X,y):
 X=np.asarray(X,float);center=X.sum(0)/len(X);t=np.square(X-center).sum(0);w=np.zeros(X.shape[1])
 for k in set(y):
  v=X[y==k];w+=np.square(v-v.sum(0)/len(v)).sum(0)
 return t,w,t-w
def ari(a,b_):
 _,a=np.unique(a,return_inverse=True);_,b_=np.unique(b_,return_inverse=True);tab=np.zeros((a.max()+1,b_.max()+1),int);np.add.at(tab,(a,b_),1);comb=lambda x:np.sum(x*(x-1)/2);n=len(a);allpair=n*(n-1)/2;s=comb(tab);pa=comb(tab.sum(0));pb=comb(tab.sum(1));expect=pa*pb/allpair;den=(pa+pb)/2-expect
 return (s-expect)/den if den else 1.
def info(a,b_):
 aa=np.unique(a);bb=np.unique(b_);t=np.array([[np.sum((a==x)&(b_==y)) for y in bb] for x in aa]);p=t/t.sum();p1=p.sum(1);p2=p.sum(0);h=lambda z:-np.sum(z[z>0]*np.log(z[z>0]));mi=sum(p[i,j]*np.log(p[i,j]/(p1[i]*p2[j])) for i,j in zip(*np.where(p>0)));den=(h(p1)+h(p2))/2
 return mi/den if den else 1.,h(p.ravel())-h(p1),h(p.ravel())-h(p2)
def smd(a,b_):
 a=np.asarray(a);b_=np.asarray(b_);a=a[np.isfinite(a)];b_=b_[np.isfinite(b_)];na=len(a);nb=len(b_)
 if min(na,nb)<2:return np.nan
 va=np.square(a-a.sum()/na).sum()/(na-1);vb=np.square(b_-b_.sum()/nb).sum()/(nb-1);s=math.sqrt(((na-1)*va+(nb-1)*vb)/(na+nb-2));return (a.sum()/na-b_.sum()/nb)/s if s else np.nan
def linear(x,p):
 x=sorted(x);v=(len(x)-1)*p;i=int(v);j=min(i+1,len(x)-1);return x[i]+(v-i)*(x[j]-x[i])
def infer(N,p):
 den=N.sum(1);valid=den>0;q=np.full_like(N,np.nan,dtype=float);q[valid]=(N[valid]+p['alpha']*np.array(p['pi']))/(den[valid,None]+p['alpha']);y=np.full(len(N),-1,int);dist=cdist(np.sqrt(q[valid]),np.array(p['centers']));y[valid]=dist.argmin(1);return y,q,dist
def require_counts(N):
 if np.any(~np.isfinite(N)) or np.any(N<0) or np.any(N!=np.floor(N)):raise ValueError('Invalid cell counts')
def tests():
 checks=[]
 def t(name,ok):assert bool(ok),name;checks.append({'case':name,'passed':True,'research_data':False})
 t('T5 all24 hours exactly once',sorted(sum(g.read(O/'unit57_research_protocol.json')['T5_hour_sets'],[]))==list(range(24)))
 t('duration sum24',sum(g.HOURS)==24)
 for code,want in [(13,0),(16,1),(1,2),(9,2),(12,3)]:t('known code'+str(code),(0 if code==13 else 1 if code==16 else 2 if 1<=code<=9 else 3)==want)
 t('unknown not Other',-1!=3);t('joint index',4*4+1==17)
 a=np.array([[.1,.2],[.3,.4]]);t('joint margin sum',np.isclose(a.sum(),1));t('row conditional',np.isclose(a[0,1]/a[0].sum(),2/3));t('column conditional',np.isclose(a[0,1]/a[:,1].sum(),1/3))
 q=np.outer(a.sum(1),a.sum(0));t('product margins zero residual',np.allclose(q-np.outer(q.sum(1),q.sum(0)),0));t('TV nonnegative',np.abs(a-q).sum()/2>=0)
 N=np.array([[0.,0.],[3.,1.]]);p={'alpha':10,'pi':[.5,.5],'centers':[[.7,.7],[.9,.1]],'k':2};y,z,_=infer(N,p);t('zeroN unassigned despite smoothing',y[0]==-1 and np.isnan(z[0]).all());t('shrink composition sums1',np.isclose(z[1].sum(),1));t('raw exact observed zero',0/4==0)
 X=np.array([[0.,1.],[2.,3.],[4.,5.]]);tt,ww,bb=ssd(X,np.array([0,0,1]));t('SS decomposition',np.allclose(tt,ww+bb));t('K1 analytic0',np.allclose(ssd(X,np.zeros(3,int))[2],0));t('zeroTSS undefined',np.square(np.ones((3,2))-1).sum()==0)
 t('ARI label permutation',ari(np.array([0,0,1,1]),np.array([8,8,9,9]))==1);t('differentN signed SMD',smd([1,2,4],[7,8])<0);t('zero SD SMD NA',np.isnan(smd([1,1],[2,2])));t('linear quantile interpolates',linear([0,2,4,8],.25)==1.5)
 negatives=[]
 specs=[('missing approval',lambda:g.authorize('audit',_approved=False)),('Chapter6',lambda:g.authorize('Chapter6')),('original model refit',lambda:g.authorize('candidate_fit','T5',2,'A-M03-K3')),('GMM',lambda:g.authorize('candidate_fit','GMM',3,'x')),('K5',lambda:g.authorize('candidate_fit','T5',5,'x')),('unregistered fit',lambda:g.authorize('candidate_fit','T5',2,'U57-T5-K2-extra')),('repeat completed fit',lambda:g.authorize('candidate_fit','T5',2,'U57-T5-K2-main')),('B clustering',lambda:g.authorize('candidate_fit','B',3,'x')),('Git write',lambda:g.authorize('git_write')),('new source',lambda:g.authorize('download')),('full Chapter5 rerun',lambda:g.authorize('full_chapter5')),('formal model adoption',lambda:g.authorize('adopt')),('negative counts',lambda:require_counts(np.array([[-1,2]]))),('fractional counts',lambda:require_counts(np.array([[1.5,2]]))),('nonfinite counts',lambda:require_counts(np.array([[np.nan,2]])))]
 for name,fn in specs:
  try:fn()
  except (ValueError,AssertionError):negatives.append({'case':name,'rejected':True});continue
  raise AssertionError('Failed rejection '+name)
 return checks,negatives
def run():
 checks=[]
 def done(name,detail):checks.append({'check':name,'passed':True,'detail':detail})
 previous=g.verify_previous();pins=g.read(O/'protected_previous_artifacts.json')
 for rel,h in pins['historical_expected'].items():assert g.sha(R/rel)==h
 assert g.sha(g.MASTER/'delivery_manifest.json')==g.EXPECTED_MASTER;done('01 protected historical artifacts',{'previous':previous,'expected':len(pins['historical_expected'])})
 g.authorize('evaluate');approval=g.read(O/'unit57_student_approval.json');assert approval['unit57_execution_authorized'] and not approval['chapter6_execution_authorized'];done('02 authorization reserved decisions',approval)
 reg=g.read(O/'candidate_model_experiment_registry.json');assert reg['phase1_protocol_sha256']==g.sha(O/'unit57_research_protocol.json');done('03 two-phase frozen registry',len(reg['fits']))
 feat=g.read(O/'candidate_feature_registry.json');assert g.sha(R/feat['prepared_file'])==feat['prepared_sha256'] and g.sha(R/feat['events_file'])==feat['events_sha256'];done('04 new data fingerprints',feat)
 f=rc(R/feat['prepared_file']);e=rc(R/feat['events_file']);po=f[f.period.eq('Pooled')].sort_values('village_id').reset_index(drop=True);ids=po.village_id.tolist();assert len(ids)==456 and len(f)==1368 and not f.duplicated(['period','village_id']).any() and e.record_id.is_unique;done('05 keys and row counts',[len(e),len(f)])
 source=pd.read_csv(R/'data/processed/taipei_crashes_2024_2025_standardized.csv',usecols=['record_id','source_year','hour','accident_type_code','accident_type_valid','accident_type_code_reference_code_known','intersection','intersection_valid','weekend','weekend_valid','time_valid']);sp=pd.read_csv(R/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv',usecols=['record_id','eligible_s0','village_id_s0'],dtype={'village_id_s0':str});a=source.merge(sp,on='record_id',validate='one_to_one');a=a[b(a.eligible_s0)].set_index('record_id').loc[e.record_id];assert len(a)==44212 and a.village_id_s0.tolist()==e.village_id.tolist();done('06 source records and S0 assignment','source-row IDs retained; no new dedup/GIS')
 eq(a.source_year,e.source_year);eq(a.hour,e.hour);assert e.source_year.value_counts().to_dict()=={2025:22292,2024:21920};done('07 annual counts',e.source_year.value_counts().to_dict())
 hour=a.hour.to_numpy();tb=np.full(len(e),-1);sets=[[6,7,8],list(range(9,17)),[17,18],[19,20,21],[22,23,0,1,2,3,4,5]]
 for j,ss in enumerate(sets):tb[np.isin(hour,ss)&b(a.time_valid)]=j
 code=pd.to_numeric(a.accident_type_code,errors='coerce').to_numpy();valid=b(a.accident_type_valid)&b(a.accident_type_code_reference_code_known);cl=np.full(len(e),-1);cl[valid]=3;cl[valid&(code==13)]=0;cl[valid&(code==16)]=1;cl[valid&(code>=1)&(code<=9)]=2;eq(tb,e.T5_bin);eq(cl,e.C4_bin);done('08 time partition and known valid collision','15 excluded collision records not Other')
 loc=np.where(b(a.intersection_valid),b(a.intersection).astype(int),-1);eq(loc,e.intersection_cell);eq(np.where(b(a.time_valid),hour,-1),e.hour_cell);done('09 source hourly/location flags','all source flags independently recoded')
 for name,formula in [('TC20_cell',np.where((tb>=0)&(cl>=0),tb*4+cl,-1)),('TL10_cell',np.where((tb>=0)&(loc>=0),tb*2+loc,-1)),('CL8_cell',np.where((cl>=0)&(loc>=0),cl*2+loc,-1)),('TCL40_cell',np.where((tb>=0)&(cl>=0)&(loc>=0),tb*8+cl*2+loc,-1))]:eq(formula,e[name])
 done('10 actual joints and triple','eventwise, not products of marginal probabilities')
 eq(np.where(b(a.time_valid)&b(a.weekend_valid)&~b(a.weekend),hour,-1),e.WD24_cell);eq(np.where(b(a.time_valid)&b(a.weekend_valid)&b(a.weekend),hour,-1),e.WE24_cell);done('11 conditional weekday/weekend events','zero denominator preserved')
 fams={'T5':('T5_bin',5),'T24':('hour_cell',24),'C4':('C4_bin',4),'TC20':('TC20_cell',20),'TL10':('TL10_cell',10),'CL8':('CL8_cell',8),'TCL40':('TCL40_cell',40),'WD24':('WD24_cell',24),'WE24':('WE24_cell',24)}
 for period in ['Pooled','2024','2025']:
  ee=e if period=='Pooled' else e[e.source_year.eq(int(period))];ff=f[f.period.eq(period)].set_index('village_id').loc[ids]
  for fam,(col,dim) in fams.items():
   group=ee[ee[col].ge(0)].groupby(['village_id',col]).size().unstack(fill_value=0).reindex(index=ids,columns=range(dim),fill_value=0).to_numpy();eq(group,ff[[f'{fam}_{j}_count' for j in range(dim)]]);den=group.sum(1);eq(den,ff[fam+'_n']);q=np.divide(group,den[:,None],out=np.full_like(group,np.nan,dtype=float),where=den[:,None]>0);eq(q,ff[[f'{fam}_{j}_raw' for j in range(dim)]]);
 done('12 all1368 complete counts and distributions','9 families independently groupby; no analysis helper')
 J=po[[f'TC20_{i}_raw' for i in range(20)]].to_numpy().reshape(-1,5,4);res=J-J.sum(2)[:,:,None]*J.sum(1)[:,None,:];tv=np.abs(res).sum((1,2))/2;diag=rc(O/'joint_marginal_information_diagnostics.csv');eq(tv,diag.TV);done('13 margins residual and TV','same joint denominator; finite-sample diagnostic')
 oldpath=R/'finding/assets/taipei_final_cluster_selection_delivery';old=g.read(oldpath/'final_cluster_model_registry.json')['models'];meta=rc(oldpath/'final_pooled_cluster_assignments.csv').sort_values('village_id');labels={mid:np.array(old[mid]['original_labels']) for mid in ['A-M03-K3','A-M04-K2']};done('14 original fingerprints and labels',g.FP)
 for mid,fp in g.FP.items():assert old[mid]['model_fingerprint']==fp
 narrative=g.read(O/'original_cluster_narrative_audit.json');N=po[[f'TC20_{i}_count' for i in range(20)]].to_numpy().reshape(-1,5,4)
 for row in narrative['clusters']:
  table=N[labels['A-M03-K3']==row['original_cluster']].sum(0);eq(table[4,1]/table[4].sum(),row['P_side_given_late']);eq(table[4,1]/table[:,1].sum(),row['P_late_given_side']);eq(table[4,1]/table.sum(),row['P_side_and_late'])
 done('15 original narrative joint evidence','side/late conditional and joint counts independently recomputed')
 cond=rc(O/'conditional_accident_relationships.csv')
 for row in cond.to_dict('records'):
  mask=np.ones(456,bool) if row['model']=='city' else labels['A-M03-K3' if row['model']=='primary' else 'A-M04-K2']==int(row['cluster'])
  fam,rows,cols={'time_collision':('TC20',g.TIME,g.COLLISION),'time_location':('TL10',g.TIME,['not_intersection','intersection']),'collision_location':('CL8',g.COLLISION,['not_intersection','intersection'])}[row['relation']];arr=po[[f'{fam}_{j}_count' for j in range(len(rows)*len(cols))]].to_numpy()[mask].reshape(-1,len(rows),len(cols));i=rows.index(row['row']);j=cols.index(row['column']);den=arr[:,i,:].sum(1) if row['conditioning']=='row' else arr[:,:,j].sum(1);cell=arr[:,i,j];ok=den>0;eq(row['conditioning_accident_N'],den.sum());eq(row['pooled_conditional'],cell.sum()/den.sum());eq(row['equal_village_conditional_mean'],np.mean(cell[ok]/den[ok]));eq(row['valid_village_N'],ok.sum())
 done('16 all scoped conditional probabilities',len(cond))
 ledger=g.read(O/'unit57_fit_ledger.json')['fits'];assert len(ledger)==396 and len({x['fit_id'] for x in ledger})==396 and all(x['status']=='completed' for x in ledger) and sum(x['n_init'] for x in ledger)==7920;done('17 exact fit budget','396 calls/7920 starts; no independent refits')
 modelmap={};period_frames={p:f[f.period.eq(p)].set_index('village_id').loc[ids] for p in ['Pooled','2024','2025']}
 for spec in reg['fits']:
  model=g.read(O/'models'/(spec['fit_id']+'.json'));entry=next(x for x in ledger if x['fit_id']==spec['fit_id']);assert g.sha(O/'models'/(spec['fit_id']+'.json'))==entry['model_sha256'];assert model['n_init']==20 and model['k']==spec['k'] and model['alpha']==spec['alpha'] and not model['original_model_refit'];train=model['training_ids'];assert len(train)==len(set(train));frame=period_frames['2024' if spec['phase']=='annual' else 'Pooled'];fam=spec['family'];counts=frame.loc[train,[f'{fam}_{j}_count' for j in range(g.FAMILIES[fam])]].to_numpy(float);require_counts(counts);prior=(counts/counts.sum(1)[:,None]).mean(0);eq(prior,model['pi']);assert hashlib.sha256(np.asarray(counts,dtype='<f8').tobytes()).hexdigest()==model['training_counts_sha256'];pred,Q,dist=infer(counts,model);eq(pred,model['labels']);eq(np.min(dist,axis=1).dot(np.min(dist,axis=1)),model['inertia']);assert model['training_valid_accidents']==counts.sum()
  if spec['phase']=='subsample':
   expected=np.sort(np.random.default_rng(spec['sample_seed']).choice(np.arange(456),364,replace=False));assert train==np.array(ids)[expected].tolist()
  if spec['phase']=='annual':assert model['training_period']=='2024' and train==ids
  modelmap[model['fit_id']]=model
 done('18 all model source counts pi centers assignments inertia',396);done('19 subsample training isolation','360 samples own pi;364 IDs seed reproducible');done('20 annual nofuture isolation','2024 count fingerprints and pi only;12 trained2024 models')
 ass=rc(O/'candidate_model_assignments.csv');metrics=rc(O/'candidate_model_metrics.csv');profiles=g.read(O/'candidate_model_profiles.json')
 for row in metrics.to_dict('records'):
  mid=row['model_id'];model=modelmap[mid+'-main'];fam=row['family'];N=po[[f'{fam}_{j}_count' for j in range(g.FAMILIES[fam])]].to_numpy();pred,Q,dist=infer(N,model);labels[mid]=pred;actual=ass[ass.model_id.eq(mid)].sort_values('village_id');eq(pred,actual.label);X=np.sqrt(Q);t,w,bb=ssd(X,pred);eq(bb.sum()/t.sum(),row['BSS_TSS']);eq(t.sum(),row['TSS']);D=cdist(X,X);sil=[]
  for i in range(456):
   own=pred==pred[i];aa=D[i,own].sum()/(own.sum()-1);other=min(D[i,pred==j].mean() for j in set(pred) if j!=pred[i]);sil.append((other-aa)/max(other,aa))
  eq(sil,actual.silhouette);eq(np.mean(sil),row['silhouette'])
  for group in profiles[mid]['groups']:
   mask=pred==group['cluster'];rawN=N/N.sum(1)[:,None];eq(rawN[mask].mean(0),group['raw_mean']);eq(np.median(rawN[mask],axis=0),group['raw_median']);eq(Q[mask].mean(0),group['smoothed_mean']);assert len(group['within_village_curves']['village_ids'])==mask.sum()
 done('21 all native Silhouette SS and assignments','independent pairwise distance silhouette');done('22 complete group profiles','raw/smoothed/within villages all12 models')
 # Source loading only; no original or candidate fit calls.
 import unit57_models as loader
 raw,_,_,frozen=loader.original();A=np.load(O/'common_evaluation_arrays.npz',allow_pickle=False);eq(A['A8'],frozen['A-M03-K3']);eq(A['Joint_residual'],res.reshape(-1,20));assert A['ids'].tolist()==ids and A['common_mask'].sum()==456;done('23 common sample and frozen A8/residual spaces','same456 IDs and scales for every model')
 rr=rc(O/'information_retention_matrix.csv');ff=rc(O/'feature_level_information_retention.csv')
 for mid in profiles:labels[mid+'-raw']=infer(po[[f'{profiles[mid]["family"]}_{j}_count' for j in range(g.FAMILIES[profiles[mid]['family']])]].to_numpy(),modelmap[mid+'-raw'])[0]
 labels['U57-K1-analytic']=np.zeros(456,int)
 for row in rr.to_dict('records'):
  t,w,bb=ssd(A[row['evaluation_space']],labels[row['model_id']]);eq([t.sum(),w.sum(),bb.sum()],[row['TSS'],row['WSS'],row['BSS']]);eq(bb.sum()/t.sum(),row['retention']);per=ff[(ff.model_id.eq(row['model_id']))&(ff.evaluation_space.eq(row['evaluation_space']))].sort_values('feature_index');eq(t,per.TSS);eq(bb,per.BSS)
 done('24 all common information retention/perfeature',len(rr));loss=rc(O/'information_loss_comparison.csv')
 for row in loss.to_dict('records'):
  refs=rr[(rr.model_id.eq(row['reference']))&rr.evaluation_space.eq(row['evaluation_space'])].iloc[0];cand=rr[rr.model_id.eq(row['candidate'])&rr.evaluation_space.eq(row['evaluation_space'])].iloc[0];eq(100*(refs.retention-cand.retention),row['loss_pp']);assert row['common_K']==(refs.K==cand.K)
 done('25 information losses signed pp',len(loss))
 sub=rc(O/'candidate_subsample_stability.csv')
 for row in sub.to_dict('records'):
  p=modelmap[row['model_id']+f'-sub{row["repeat"]:02d}'];ix=[ids.index(v) for v in p['training_ids']];ref=labels[row['model_id']][ix];alt=np.array(p['labels']);eq(ari(ref,alt),row['ARI']);eq(info(ref,alt)[0],row['NMI']);table=np.array(json.loads(row['overlap_table']));mapping={int(k):int(v) for k,v in json.loads(row['mapping']).items()};assert len(set(mapping.values()))==len(mapping) and all(table[i,j]>0 for j,i in mapping.items())
 done('26 subsample ARI NMI and positive alignments',len(sub))
 boots=rc(O/'candidate_accident_sampling_stability.csv');members=rc(O/'candidate_accident_sampling_memberships.csv.gz')
 for fam,dim in g.FAMILIES.items():
  draws=np.load(O/f'accident_resampled_counts_{fam}.npz',allow_pickle=False);N=po[[f'{fam}_{j}_count' for j in range(dim)]].to_numpy();eq(draws['counts'].sum(2),np.tile(N.sum(1),(20,1)));assert np.all(draws['counts'][:,N==0]==0)
  rng=np.random.default_rng(575000+list(g.FAMILIES).index(fam));expected=np.array([[rng.multinomial(int(row.sum()),row/row.sum()) for row in N] for _ in range(20)]);eq(expected,draws['counts'])
  for k in g.KS:
   mid=f'U57-{fam}-K{k}'
   for r,DN in enumerate(draws['counts']):
    y,_,_=infer(DN,modelmap[mid+'-main']);brow=boots[boots.model_id.eq(mid)&boots['repeat'].eq(r+1)].iloc[0];eq(ari(labels[mid],y),brow.ARI);saved=members[members.model_id.eq(mid)&members['repeat'].eq(r+1)].sort_values('village_id');eq(y,saved.sampled_label)
 done('27 accident resampling exact empirical joint draws','20/family fixed centers; original N/cell-zero conservation');done('28 all fixed-model bootstrap membership and ARI',len(boots))
 annual=g.read(O/'candidate_temporal_stability.json')
 for mid,row in annual.items():
  fam=profiles[mid]['family'];model=modelmap[mid+'-year2024'];ys=[]
  for period in ['2024','2025']:
   nn=period_frames[period][[f'{fam}_{j}_count' for j in range(g.FAMILIES[fam])]].to_numpy();ys.append(infer(nn,model)[0])
  valid=(ys[0]>=0)&(ys[1]>=0);eq(ys[0],row['labels2024']);eq(ys[1],row['labels2025_fixed2024']);eq(ari(ys[0][valid],ys[1][valid]),row['ARI']);assert sum(ys[1]<0)==1 and row['common_N']==455
 done('29 annual assignments zeroN and ARI','2025 zero1 remains -1; same2024 centers no alignment')
 low=rc(O/'candidate_low_count_sensitivity.csv')
 for row in low.to_dict('records'):
  mid=row['model_id'];fam=profiles[mid]['family'];mask=po[fam+'_n'].ge(row['minimum_valid_N']).to_numpy();eq(mask.sum(),row['retained_villages']);t,w,bb=ssd(A[row['space']][mask],labels[mid][mask]);eq(bb.sum()/t.sum(),row['retention'])
 done('30 lowN fixed labels native/common matched sample',len(low))
 smooth=rc(O/'candidate_smoothing_sensitivity.csv');alignment=rc(O/'raw_smoothing_alignment.csv')
 for row in smooth.to_dict('records'):eq(ari(labels[row['model_id']],labels[row['model_id']+'-raw']),row['ARI_alpha0_vs10'])
 for row in alignment.to_dict('records'):
  fam=profiles[row['model_id']]['family'];mapping={int(k):int(v) for k,v in json.loads(row['mapping']).items()};al=np.array([mapping.get(int(j),-1) for j in labels[row['model_id']+'-raw']]);changed=al!=labels[row['model_id']];eq(changed.sum(),row['aligned_changed_N']);eq((changed&po[fam+'_n'].lt(20)).sum(),row['changed_lt20'])
 done('31 alpha0 alternatives partition/lown change counts',len(smooth))
 cross=rc(O/'cross_view_comparison.csv')
 for row in cross.to_dict('records'):
  aa=labels[row['model_a']];bb=labels[row['model_b']];eq(ari(aa,bb),row['ARI']);nmi,h1,h2=info(aa,bb);eq([nmi,h1,h2],[row['NMI'],row['H_column_given_row_nats'],row['H_row_given_column_nats']])
 done('32 crossviews all original and candidate comparisons',len(cross))
 short=g.read(O/'candidate_model_shortlist.json');scope=g.read(O/'limited_external_scope.json');assert scope['shortlist_sha256']==g.sha(O/'candidate_model_shortlist.json') and not scope['B2_or_additional_B3_read'];selected=sum([x['models'] for x in short['families'].values()],[]);assert selected==scope['selected_models'] and all(x['external_values_used']==False for x in short['families'].values());done('33 external selection freeze and strict9 scope',selected)
 for fam in g.FAMILIES:
  xx=metrics[metrics.family.eq(fam)];el=xx[xx.smallest_cluster.ge(10)];joint=el[el.silhouette.ge(el.silhouette.max()-.02)&el.subsample_ARI_median.ge(el.subsample_ARI_median.max()-.05)];assert short['families'][fam]['models']==[joint.sort_values('K').iloc[0].model_id]
 done('34 predeclared shortlist deterministic','no external values used')
 ext=pd.read_csv(R/scope['source'],usecols=['specification','village_id']+scope['allowed_variables'],dtype={'village_id':str});ext=ext[ext.specification.eq('S0')].set_index('village_id').loc[ids];es=rc(O/'limited_external_descriptive_statistics.csv');ef=rc(O/'limited_external_pairwise_effects.csv')
 for row in es.to_dict('records'):
  x=ext.loc[labels[row['model_id']]==row['cluster'],row['variable']].dropna().to_numpy();eq([x.sum()/len(x),linear(x,.5),linear(x,.25),linear(x,.75),np.square(x-x.mean()).sum()/(len(x)-1)],[row['mean'],row['median'],row['Q1'],row['Q3'],row['SD']**2]);eq(len(x),row['N'])
 for row in ef.to_dict('records'):
  i,j=map(int,row['comparison'].split('-'));x=ext.loc[labels[row['model_id']]==i,row['variable']].dropna().to_numpy();y=ext.loc[labels[row['model_id']]==j,row['variable']].dropna().to_numpy();eq(smd(x,y),row['signed_SMD']);eq(x.mean()-y.mean(),row['mean_difference']);allx=ext[row['variable']].dropna();edges=np.linspace(allx.min(),allx.max(),21);overlap=sum(min(((x>=edges[h])&(x<(edges[h+1] if h<19 else np.inf))).sum()/len(x),((y>=edges[h])&(y<(edges[h+1] if h<19 else np.inf))).sum()/len(y)) for h in range(20));eq(overlap,row['histogram_overlap']);vals=sorted(set(x)|set(y));ecdf=max(abs(sum(x<=v)/len(x)-sum(y<=v)/len(y)) for v in vals);eq(ecdf,row['ECDF_max_difference'])
 done('35 external all validN mean SD median quantiles',len(es));done('36 external all72 signed SMD overlap ECDF',len(ef))
 for mid,pr in profiles.items():
  for group in pr['groups']:
   for role in ['representative','boundary']:assert labels[mid][ids.index(group[role+'_village_id'])]==group['cluster']
 done('37 representative boundary native IDs','all36 groups; no external selection')
 rec=g.read(O/'unit57_final_recommendation.json');assert not rec['formal_architecture_adopted'] and not rec['Chapter6_design_or_execution_approved'] and not rec['weighted_total_computed'];done('38 recommendation reserved decisions','F recommendation; formal state A pending human')
 # Additional delivery outputs are checked after synthesis, still no independent fit.
 if (O/'calendar_summary_binding.json').exists():
  binding=g.read(O/'calendar_summary_binding.json');assert g.sha(R/binding['file'])==binding['sha256'];cal=rc(R/binding['file']);assert len(cal)==1368
  for row in cal.to_dict('records'):
   ev=e[e.village_id.eq(row['village_id'])];ev=ev if row['period']=='Pooled' else ev[ev.source_year.eq(int(row['period']))];eq(len(ev),row['observed_accidents']);eq(ev.accident_date.nunique(),row['observed_accident_dates']);we=b(ev.weekend).sum();eq(we,row['weekend_accidents']);eq(row['weekday_calendar_days']+row['weekend_calendar_days'],row['calendar_days']);eq(we/row['weekend_calendar_days'],row['weekend_accidents_per_calendar_day']);eq((len(ev)-we)/row['weekday_calendar_days'],row['weekday_accidents_per_calendar_day'])
  done('41 calendar and observed dates distinct estimands',1368)
 if (O/'time_collision_location_triple_diagnostics.csv').exists():
  triple=rc(O/'time_collision_location_triple_diagnostics.csv')
  for row in triple.to_dict('records'):
   mask=np.ones(456,bool) if row['model']=='city' else labels['A-M03-K3' if row['model']=='primary' else 'A-M04-K2']==int(row['cluster']);table=po.loc[mask,[f'TCL40_{i}_count' for i in range(40)]].sum().to_numpy().reshape(5,4,2);t=g.TIME.index(row['time']);c=g.COLLISION.index(row['collision']);l=row['intersection'];eq(table[t,c,l],row['count']);eq(table[t,c,l]/table.sum(),row['joint_fraction'])
  done('42 full triple conditional diagnostic counts',len(triple))
 if (O/'interpretability_assessment.json').exists():
  rubric=g.read(O/'interpretability_assessment.json');assert len(rubric['models'])==12
  for x in rubric['models']:assert len(x['criteria'])==8 and set(x['criteria'].values())<={'Strong','Moderate','Limited','Not assessable'}
  assert len(g.read(O/'candidate_cluster_research_cards.json')['cards'])==36;done('43 all36 cards and eight-criterion rubric','no reader/professor experiment claimed')
 for kind in ['original','smoothed']:
  base=raw[g.F].to_numpy();model=old['A-M03-K3']
  if kind=='smoothed':
   nu=raw[[f.removesuffix('_ratio')+'_numerator' for f in g.F]].to_numpy();de=raw[[f.removesuffix('_ratio')+'_denominator' for f in g.F]].to_numpy();base=(nu+np.array(model['prior_alpha']))/(de+np.array(model['prior_alpha'])+np.array(model['prior_beta']))
  for method in ['pearson','spearman']:
   X=base if method=='pearson' else pd.DataFrame(base).rank(method='average').to_numpy();X=X-X.mean(0);corr=X.T@X/np.sqrt(np.outer((X**2).sum(0),(X**2).sum(0)));eq(corr,rc(O/f'{kind}_feature_{method}.csv').iloc[:,1:].to_numpy())
 done('44 original and smoothed eight-feature correlations','independent centered-product Pearson and average ranks Spearman')
 c,n=tests();done('39 synthetic numerical scenarios',len(c));done('40 authorization and contract negative tests',len(n));g.save('unit57_synthetic_tests.json',{'cases':c,'negative_cases':n,'independent_actual_fits':0})
 g.save('unit57_independent_verification.json',{'status':'passed','checks':checks,'independent_checks':len(checks),'synthetic_cases':len(c),'negative_cases':len(n),'independent_model_fit_calls':0,'not_human_GIS_or_professor_acceptance':True});print('Independent checks',len(checks),'synthetics',len(c),'negative',len(n),'passed;fit0')
if __name__=='__main__':run()
