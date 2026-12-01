"""Frozen descriptive Chapter5 calculations. Never fits or downloads anything.

Public routines are separated from notebook rendering and independent verification.
All variable-specific masks, label variants and comparison orientations are saved.
"""
from pathlib import Path
import sys, json, itertools
import numpy as np
import pandas as pd
from scipy import sparse
import taipei_chapter5_execution_control as c
import taipei_population_road_network_comparison_support as prior
R=c.ROOT; B5=c.B5; B10=c.B10; C4=c.C4; V=c.V; Z=B10[:5]
D52=R/'finding/assets/taipei_population_road_network_comparison'
D53=R/'finding/assets/taipei_land_use_transportation_facilities_comparison'
D47=R/'finding/assets/taipei_final_cluster_selection_delivery'
D45=R/'finding/assets/taipei_preprocessing_spatial_sensitivity'
D51=R/'finding/assets/taipei_external_comparison_design_explainability'
MIDS={'primary':'A-M03-K3','comparison':'A-M04-K2'}
PAIRS={'primary':[(0,1),(0,2),(1,2)],'comparison':[(1,0)]}
LIMITS=['固定有限456里等權描述，非iid推論、自然群、因果或獨立預測驗證。','A與C同事故來源；C四指標有數學依存，不是四次獨立外部驗證。','戶籍非暴露，OSM非車流；B2方向未辨識；不同設施快照與MRT2026非事故前普查。','敏感度規格互相關聯，不能用通過比例當證據；行政區內與LODO不是控制地理混雜。','GMM OptionC僅診斷；M03 pooled不是年度驗證，RouteB既有年度證據限其原模型。']
def readcsv(p,**kw):return pd.read_csv(p,dtype={'village_id':str},na_values=['__MISSING__'],**kw)
def csv(unit,name,df):
 p=R/c.ASSETS[unit]/name;p.parent.mkdir(exist_ok=True,parents=True);df.to_csv(p,index=False,float_format='%.17g',encoding='utf-8',lineterminator='\n')
def begin(unit):
 c.authorize(unit);c.verify_protected();st=c.read(R/c.MASTER/'overnight_execution_state.json');st[f'unit{unit}']['status']='running';c.save('master','overnight_execution_state.json',st)
 c.save(unit,'execution_readiness.json',{'authorized':True,'protocol_sha256':c.sha(R/c.MASTER/'overnight_execution_protocol.json'),'model_fingerprints':c.FP,'fit_calls':0,'negative_tests':c.negative_tests(unit),'human_acceptance':'pending','limits':LIMITS})
 c.checkpoint(unit,'started','Authorization and protected inputs verified','Read only allowed data')
def labels():
 d=readcsv(D47/'final_pooled_cluster_assignments.csv').sort_values('village_id').reset_index(drop=True)
 assert len(d)==456 and d.village_id.is_unique and d.village_id.str.fullmatch(r'\d{10}').all()
 assert d.primary_label.value_counts().sort_index().tolist()==[161,132,163]
 assert d.comparison_label.value_counts().sort_index().tolist()==[177,279]
 names=c.read(D47/'final_cluster_naming_proposals.json')
 for m,mid in MIDS.items():d[m+'_name']=d[m+'_label'].map({x['original_label']:x['zh'] for x in names[mid]})
 return d
def join(a,b,cols):
 assert a.village_id.is_unique and b.village_id.is_unique
 d=a.merge(b[['village_id']+cols],on='village_id',how='outer',validate='one_to_one',indicator=True)
 assert d['_merge'].eq('both').all();return d.drop(columns='_merge').sort_values('village_id').reset_index(drop=True)
def finite(x):return np.asarray(x,dtype=float)[np.isfinite(np.asarray(x,dtype=float))]
def desc(x,total=None):
 x=finite(x);return prior.describe(x,len(x) if total is None else int(total))
def effect(a,b):return prior.contrast(finite(a),finite(b))
def common_edges(x):
 x=finite(x);lo=x.min();hi=x.max();return np.linspace(lo-.5,hi+.5,21) if lo==hi else np.linspace(lo,hi,21)
def distribute(a,b,edges):return prior.overlap(finite(a),finite(b),edges)
def weights():return c.read(R/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json')
def moran(d,v,weight='Queen',mask=None):
 valid=np.isfinite(pd.to_numeric(d[v],errors='coerce'))
 if 'eligible_'+v in d:valid &=d['eligible_'+v].astype(bool)
 if mask is not None:valid &=mask
 sub=d.loc[valid,['village_id',v]];ids=sub.village_id.tolist();lookup={x:i for i,x in enumerate(ids)}
 edges=[e for e in weights()['undirected_edges'][weight] if e[0] in lookup and e[1] in lookup]
 row=[];col=[]
 for a,b in edges:row.extend([lookup[a],lookup[b]]);col.extend([lookup[b],lookup[a]])
 A=sparse.csr_matrix((np.ones(len(row)),(row,col)),shape=(len(ids),len(ids)));deg=np.asarray(A.sum(axis=1)).ravel();active=deg>0
 z=sub[v].to_numpy(float)[active];z=z-z.mean();W=A[active][:,active];W=sparse.diags(1/deg[active])@W
 val=float(len(z)/W.sum()*(z@(W@z))/(z@z)) if len(z)>1 and z@z>0 else None
 return {'variable':v,'weight':weight,'eligible_n':len(ids),'spatial_n':int(active.sum()),'isolates':[x for x,k in zip(ids,active) if not k],'undirected_edges':len(edges),'moran_i':val,'policy':'valid induced graph; active mean; row standardization; no permutation/p','undefined_reason':None if val is not None else 'constant_or_insufficient_active'}
def analyze(d,variables,model,mask=None,label=None,edges=None):
 mask=np.ones(len(d),bool) if mask is None else np.asarray(mask,bool);lab=d[model+'_label'].to_numpy() if label is None else np.asarray(label)
 stats=[];effects=[]
 for v in variables:
  ok=mask & np.isfinite(pd.to_numeric(d[v],errors='coerce').to_numpy())
  if 'eligible_'+v in d:ok &=d['eligible_'+v].astype(bool).to_numpy()
  ed=(edges or {}).get(v,common_edges(d.loc[np.isfinite(d[v]),v]))
  for k in sorted(d[model+'_label'].unique()):
   a=d.loc[ok & (lab==k),v].to_numpy();stats.append({'model':model,'cluster':int(k),'variable':v,**desc(a,(mask&(lab==k)).sum())})
  for a,b in PAIRS[model]:
   av=d.loc[ok&(lab==a),v];bv=d.loc[ok&(lab==b),v];ov=distribute(av,bv,ed) if len(av) and len(bv) else {'histogram_overlap':None,'ecdf_sup_difference':None,'iqr_intersection':None}
   effects.append({'model':model,'variable':v,'comparison':f'{a}-{b}',**effect(av,bv),**ov})
 return stats,effects
def bounds(d,mask=None,model='primary',label=None,variables=Z,experiment='baseline'):
 mask=np.ones(len(d),bool) if mask is None else np.asarray(mask,bool);lab=d[model+'_label'].to_numpy() if label is None else np.asarray(label);rows=[]
 for v in variables:
  prefix=v.replace('_observed_share','');L=d[prefix+'_conditional_lower_bound'].to_numpy(float);U=d[prefix+'_conditional_upper_bound'].to_numpy(float);ok=mask&np.isfinite(L)&np.isfinite(U)
  for a,b in PAIRS[model]:
   aa=ok&(lab==a);bb=ok&(lab==b);lo=float(L[aa].mean()-U[bb].mean()) if aa.any() and bb.any() else None;hi=float(U[aa].mean()-L[bb].mean()) if aa.any() and bb.any() else None
   rows.append({'experiment_id':experiment,'model':model,'variable':v,'comparison':f'{a}-{b}','n_a':int(aa.sum()),'n_b':int(bb.sum()),'lower':lo,'upper':hi,'width':None if lo is None else hi-lo,'direction_identified':None if lo is None else bool(lo>0 or hi<0),'undefined_reason':None if lo is not None else 'empty_group'})
 return rows
def source_metadata():
 f=c.read(R/'data/processed/taipei_feature_registry.json')['features'];return {x['column_name']:x for x in f if x['column_name'] in V}
def metadata_summary(d):
 rows=[]
 for v in d.columns:
  s=d[v];n=int(s.notna().sum());row={'variable':v,'rows':len(d),'valid_n':n,'missing_n':int(s.isna().sum())}
  if pd.api.types.is_numeric_dtype(s) and v not in ['primary_label','comparison_label'] and not pd.api.types.is_bool_dtype(s):row.update(desc(s,len(d)))
  else:row['levels']=[{'value':str(k),'count':int(nk),'share_among_nonmissing':float(nk/n) if n else None} for k,nk in s.value_counts(dropna=True).head(10).items()];row['distinct_n']=int(s.nunique())
  rows.append(row)
 return {'rows':len(d),'variables':rows,'categorical_denominator':'nonmissing N; model labels categorical','numeric_contract':'ddof1; linear quantile; NA distinct from zero'}
def load54():
 c.authorize(54,variables=C4);lab=labels();headers=readcsv(R/'data/processed/taipei_final_analytical_pooled.csv',nrows=0).columns
 meta=[x for x in headers if x.startswith(('injuries_','fatalities_source_','fatalities_2_30d_','r20_')) or x in ['specification','village_id','period','period_years','district_name','standard_village_name','fixed_village_area_km2']]
 # Mortality and R20 metadata retained for source/validity audit, never additional pairwise families.
 use=list(dict.fromkeys(meta+C4));full=readcsv(R/'data/processed/taipei_final_analytical_pooled.csv',usecols=use)
 s=full[full.specification.eq('S0')].sort_values('village_id').reset_index(drop=True);assert len(s)==456
 d=join(lab,s,[x for x in s if x!='village_id' and x not in lab]);assert d.period_years.eq(2).all()
 for v in C4:
  ok=np.isfinite(d[v])
  if v=='mean_injuries_per_accident':ok &=d.injuries_valid_accident_count.gt(0)
  if v==C4[3]:ok &=d.fixed_village_area_km2.gt(0)&d.period_years.eq(2)
  if v=='injuries_observed_sum':ok &=d.injuries_valid_accident_count.gt(0)|d.observed_accident_count.eq(0)
  d['eligible_'+v]=ok
 return d,full
def aggregates(d,model,mask=None,label=None):
 mask=np.ones(len(d),bool) if mask is None else np.asarray(mask,bool);lab=d[model+'_label'].to_numpy() if label is None else np.asarray(label);rows=[]
 for k in sorted(d[model+'_label'].unique()):
  x=d.loc[mask&(lab==k)];N=x.observed_accident_count.sum();J=x.injuries_observed_sum.sum(min_count=1);A=x.fixed_village_area_km2.sum();den=x.injuries_valid_accident_count.sum()
  rows.append({'model':model,'cluster':int(k),'village_n':len(x),'village_share':len(x)/int(mask.sum()),'accident_sum':N,'accident_share':N/d.loc[mask,'observed_accident_count'].sum(),'injuries_sum':J,'injuries_share':J/d.loc[mask,'injuries_observed_sum'].sum(),'injuries_valid_accident_sum':den,'area_km2_sum':A,'area_share':A/d.loc[mask,'fixed_village_area_km2'].sum(),'aggregate_injuries_per_valid_accident':J/den if den>0 else None,'aggregate_annual_accidents_per_km2':N/(2*A) if A>0 else None,'equal_village_mean_injuries':x.mean_injuries_per_accident.mean(),'equal_village_mean_density':x[C4[3]].mean()})
 return rows
def unit54():
 begin(54);prior.block_fitting();sys.path.insert(0,str(R/'data/code'));from validate_taipei_analysis_ready import validate
 receipt=validate(R);c.save(54,'analysis_ready_validation.json',receipt)
 d,full=load54();out=R/c.ASSETS[54];csv(54,'unit54_analytical_dataset.csv',d)
 annual_cols=['specification','village_id','period','period_years','observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','injuries_missing_accident_count','fatalities_source_observed_sum','fatalities_2_30d_observed_sum','fixed_village_area_km2',C4[2],C4[3]]
 annual=readcsv(R/'data/processed/taipei_final_analytical_annual.csv',usecols=annual_cols);a=annual[annual.specification.eq('S0')]
 ar=[]
 for period,x in a.groupby('period'):ar.append({'period':period,'villages':len(x),'accidents':x.observed_accident_count.sum(),'injuries':x.injuries_observed_sum.sum(),'valid_injury_accidents':x.injuries_valid_accident_count.sum()})
 sums=a.groupby('village_id')[['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count','injuries_missing_accident_count','fatalities_source_observed_sum','fatalities_2_30d_observed_sum']].sum(min_count=1)
 for v in sums:assert np.allclose(sums.loc[d.village_id,v],d[v],equal_nan=True),v
 assert np.allclose(d.mean_injuries_per_accident,d.injuries_observed_sum/d.injuries_valid_accident_count,equal_nan=True)
 assert np.allclose(d[C4[3]],d.observed_accident_count/(2*d.fixed_village_area_km2),equal_nan=True)
 c.save(54,'annual_pooled_reconciliation.json',{'annual_totals':ar,'pooled_accidents':int(d.observed_accident_count.sum()),'pooled_injuries':float(d.injuries_observed_sum.sum()),'pooled_valid_injury_accidents':int(d.injuries_valid_accident_count.sum()),'per_village_additive_columns':list(sums),'pooled_ratio':'sum observed injuries / sum valid injury accidents, not mean annual ratios','density':'pooled count / (2*fixed km2)','all_reconciled':True})
 ss=[];ee=[];ag=[]
 for m in MIDS:
  s,e=analyze(d,C4,m);ss+=s;ee+=e;ag+=aggregates(d,m)
 csv(54,'descriptive_statistics.csv',pd.DataFrame(ss));csv(54,'pairwise_effect_sizes.csv',pd.DataFrame(ee));csv(54,'group_aggregates.csv',pd.DataFrame(ag))
 c.save(54,'city_reference_statistics.json',{v:desc(d.loc[d['eligible_'+v],v],len(d)) for v in C4})
 csv(54,'spatial_diagnostics.csv',pd.DataFrame([moran(d,v) for v in C4]))
 dr=[]
 for district,x in d.groupby('district_name'):
  for v in C4:dr.append({'district':district,'variable':v,**desc(x[v],len(x)),'observed_sum':float(x[v].sum()) if v in C4[:2] else None})
 csv(54,'district_burden_diagnostics.csv',pd.DataFrame(dr))
 mortality=[]
 for stem in ['fatalities_source','fatalities_2_30d']:
  for m in ['city',*MIDS]:
   for k in [None] if m=='city' else sorted(d[m+'_label'].unique()):
    x=d if k is None else d[d[m+'_label'].eq(k)];v=stem+'_observed_sum';mortality.append({'measure':v,'model':m,'cluster':k,'villages':len(x),'valid_sum':int(x[stem+'_valid_accident_count'].sum()),'missing_accidents':int(x[stem+'_missing_accident_count'].sum()),'observed_sum':float(x[v].sum()),'zero_villages':int(x[v].eq(0).sum()),'missing_villages':int(x[v].isna().sum()),'positive_villages':int(x[v].gt(0).sum()),'window':'source field time window unconfirmed' if stem=='fatalities_source' else '2-30 days reported source field; do not add to source fatalities'})
 csv(54,'mortality_measurement_audit.csv',pd.DataFrame(mortality))
 cases=c.read(D52/'representative_village_external_profiles.json')['roles'];cr=[]
 for role in cases:
  x=d.set_index('village_id').loc[role['village_id']];cr.append({**role,'burden':{v:c.clean(x[v]) for v in C4},'injuries_valid_accident_count':int(x.injuries_valid_accident_count),'fixed_area_km2':x.fixed_village_area_km2,'selection':'original seven villages/nine roles; not selected on C'})
 c.save(54,'representative_village_burden_profiles.json',{'roles':cr})
 c.save(54,'variable_registry.json',{v:source_metadata()[v] for v in C4});c.save(54,'analysis_variable_summary.json',metadata_summary(d))
 h=c.read(D51/'chapter5_hypothesis_registry.json');hh=next(x for x in h['hypotheses'] if x['hypothesis_id']=='H5-5')
 c.save(54,'hypothesis_evidence_registry.json',{'original_hypothesis':hh,'original_sha256':c.sha(D51/'chapter5_hypothesis_registry.json'),'complete_comparisons':ee,'interpretation':'指定期間觀測負擔的等里差異及群總量；不等於風險、因果或獨立驗證。','limits':LIMITS,'robustness_pending':'Unit5.5'})
 c.save(54,'research_finding_06_candidate.json',{'finding_id':'06','approved':False,'status':'candidate_pending_robustness_and_student_review','title_zh':'事故描述群的觀測負擔差異依指標與聚合方式而異','title_en':'Observed burden differences depend on the metric and aggregation','evidence':ee,'group_aggregates':ag,'limits':LIMITS,'source_independence':False,'final_disposition':'Unit5.6 review; no automatic adoption'})
 c.save(54,'unit55_handoff.json',{'unit54_technical_outputs_ready':True,'core_C':C4,'baseline_comparisons':len(ee),'model_fingerprints':c.FP,'next_execution':'only after Gate54','B2_formal_unchanged':True,'limits':LIMITS})
 c.save(54,'execution_summary.json',{'rows':456,'core_variables':4,'primary_comparisons':12,'comparison_comparisons':4,'fit_calls':0,'annual_pooled_pass':True,'mortality_new_pairwise':False,'GMM_external':False,'Chapter6_execution':False,'Finding06_approved':False})
 c.checkpoint(54,'data_and_outputs_saved','C4 reconciliation, all16 effects, aggregate and diagnostic outputs','Independent verification, figures, notebook, Gate54',list(out.glob('*.json'))+list(out.glob('*.csv')))
 return d
if __name__=='__main__':unit54()
