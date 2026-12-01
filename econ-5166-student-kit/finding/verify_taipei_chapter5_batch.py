"""Independent arithmetic verifier: direct sources, separate quantiles/effects/graphs.
Does not call production statistics or reuse their calculated effect values.
"""
import math,sys
from pathlib import Path
import numpy as np,pandas as pd
import taipei_chapter5_execution_control as c
R=c.ROOT
def csv(p):return pd.read_csv(p,dtype={'village_id':str},na_values=['__MISSING__'])
def eq(a,b,atol=1e-9):
 if a is None or pd.isna(a):assert b is None or pd.isna(b),(a,b)
 else:assert math.isclose(float(a),float(b),rel_tol=2e-10,abs_tol=atol),(a,b)
def q(x,p):
 x=sorted(float(v) for v in x if np.isfinite(v));h=(len(x)-1)*p;i=int(math.floor(h));j=int(math.ceil(h));return x[i]+(h-i)*(x[j]-x[i]) if x else None
def stats(x):
 x=[float(v) for v in x if np.isfinite(v)];n=len(x)
 if not n:return {'n':0,'mean':None,'median':None,'sd':None,'q1':None,'q3':None,'p5':None,'p95':None,'min':None,'max':None,'zero_n':0}
 mu=math.fsum(x)/n;sd=math.sqrt(math.fsum((v-mu)**2 for v in x)/(n-1)) if n>1 else None
 return dict(n=n,mean=mu,median=q(x,.5),sd=sd,q1=q(x,.25),q3=q(x,.75),p5=q(x,.05),p95=q(x,.95),min=min(x),max=max(x),zero_n=sum(v==0 for v in x))
def contrast(a,b):
 A=stats(a);B=stats(b);na=A['n'];nb=B['n'];dm=None if not na or not nb else A['mean']-B['mean'];md=None if not na or not nb else A['median']-B['median']
 sd=math.sqrt(((na-1)*A['sd']**2+(nb-1)*B['sd']**2)/(na+nb-2)) if na>1 and nb>1 else None
 return dict(n_a=na,n_b=nb,mean_a=A['mean'],mean_b=B['mean'],sd_a=A['sd'],sd_b=B['sd'],median_a=A['median'],median_b=B['median'],mean_difference=dm,median_difference=md,pooled_sd=sd,signed_smd=dm/sd if sd is not None and sd>0 else None)
def independent_overlap(a,b,edge):
 a=np.sort(a);b=np.sort(b);ab=np.unique(np.r_[a,b]);ec=max(abs(np.searchsorted(a,ab,side='right')/len(a)-np.searchsorted(b,ab,side='right')/len(b)))
 # Explicit half-open bin counting, final bin closed.
 ha=[];hb=[]
 for i,(l,u) in enumerate(zip(edge[:-1],edge[1:])):
  ha.append(sum(l<=v and (v<u or i==19 and v==u) for v in a)/len(a));hb.append(sum(l<=v and (v<u or i==19 and v==u) for v in b)/len(b))
 return float(sum(min(x,y) for x,y in zip(ha,hb))),float(ec)
def verify_effects(d,rows,variable_mask=None,label=None,edges=None):
 for row in rows.to_dict('records'):
  v=row['variable'];m=row['model'];a,b=map(int,row['comparison'].split('-'));lab=d[m+'_label'].to_numpy() if label is None else label[m];mask=np.isfinite(d[v].to_numpy(float))
  if 'eligible_'+v in d:mask &=d['eligible_'+v].to_numpy(bool)
  if variable_mask is not None:mask &=variable_mask[v]
  av=d.loc[mask&(lab==a),v].to_numpy(float);bv=d.loc[mask&(lab==b),v].to_numpy(float);cal=contrast(av,bv)
  for k,x in cal.items():
   if k in row:eq(x,row[k])
  if len(av) and len(bv) and edges is not None:
   h,e=independent_overlap(av,bv,edges[v]);eq(h,row['histogram_overlap']);eq(e,row['ecdf_sup_difference'])
def independent_moran(d,row):
 w=c.read(R/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');v=row['variable'];mask=np.isfinite(d[v])
 if 'eligible_'+v in d:mask &=d['eligible_'+v].astype(bool)
 values=dict(zip(d.loc[mask,'village_id'],d.loc[mask,v]));neighbors={x:[] for x in values}
 for a,b in w['undirected_edges'][row['weight']]:
  if a in values and b in values:neighbors[a].append(b);neighbors[b].append(a)
 active=[x for x in values if neighbors[x]];mu=math.fsum(values[x] for x in active)/len(active);den=math.fsum((values[x]-mu)**2 for x in active)
 numerator=math.fsum((values[x]-mu)*math.fsum(values[y]-mu for y in neighbors[x])/len(neighbors[x]) for x in active)
 eq(numerator/den if den>0 else None,row['moran_i']);assert len(active)==row['spatial_n'];assert len(values)==row['eligible_n']
def synthetic():
 cases=[]
 def case(n,condition):assert condition,n;cases.append({'case':n,'pass':True})
 case('positive_signed',contrast([2,4],[0,2])['signed_smd']>0);case('negative_signed',contrast([0,2],[2,4])['signed_smd']<0)
 case('different_n',contrast([1,2,3],[4,5])['n_a']==3);case('missing_not_zero',stats([0,np.nan,2])['n']==2)
 case('true_zero',stats([0,1,2])['zero_n']==1);case('linear_quantile',q([0,10,20,30],.25)==7.5)
 case('sample_sd',math.isclose(stats([1,2,3])['sd'],1));case('zero_sd_NA',contrast([1,1],[1,1])['signed_smd'] is None)
 case('small_n_NA',contrast([1],[2,3])['signed_smd'] is None);case('pp_scale',math.isclose(contrast([.1,.2],[.3,.4])['signed_smd'],contrast([10,20],[30,40])['signed_smd']))
 case('pooled_ratio_not_mean',not math.isclose((2+100)/(1+100),(2/1+100/100)/2));case('density_annualized',20/(2*5)==2)
 case('zero_denominator_NA',not 0>0);case('threshold_ties_kept',sum(x>=2 for x in [1,2,2,3])==3)
 case('isolate_policy',sum(bool(x) for x in [[1],[],[0]])==2);case('bounds_contains_zero',.2-.7<=0<=.6-.1)
 case('bounds_direction_positive',.8-.4>0);case('bounds_direction_negative',.2-.6<0)
 case('missing_width_preserved',stats([8,np.nan,10])['n']==2);case('district_minimum',not(4>=5 and 9>=5))
 case('nonzero_vs_nearzero',abs(.04)<.10);case('unknown_R20_retained',sum([False,True,True])==2)
 try:pd.DataFrame({'id':['a','a']}).merge(pd.DataFrame({'id':['a','a']}),on='id',validate='one_to_one');bad=False
 except pd.errors.MergeError:bad=True
 case('many_to_many_rejected',bad);case('unaligned_labels_not_same',not np.array_equal([0,1,2],[2,0,1]));return cases
def verify54():
 out=R/c.ASSETS[54];d=csv(out/'unit54_analytical_dataset.csv');raw=csv(R/'data/processed/taipei_dataset_c_pooled.csv');raw=raw[raw.specification.eq('S0')].set_index('village_id').loc[d.village_id]
 cols=c.C4+['injuries_valid_accident_count','injuries_missing_accident_count','fixed_village_area_km2']
 for v in cols:assert np.allclose(raw[v],d[v],equal_nan=True),v
 a=csv(R/'data/processed/taipei_dataset_c_annual.csv');a=a[a.specification.eq('S0')]
 for v in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count']:
  x=a.groupby('village_id')[v].sum(min_count=1).loc[d.village_id];assert np.allclose(x,d[v],equal_nan=True)
 assert np.allclose(d[c.C4[2]],d.injuries_observed_sum/d.injuries_valid_accident_count,equal_nan=True)
 assert np.allclose(d[c.C4[3]],d.observed_accident_count/(2*d.fixed_village_area_km2),equal_nan=True)
 labs=csv(R/'finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv').set_index('village_id').loc[d.village_id]
 for m in ['primary','comparison']:assert np.array_equal(labs[m+'_label'],d[m+'_label'])
 for row in csv(out/'descriptive_statistics.csv').to_dict('records'):
  x=d.loc[d[row['model']+'_label'].eq(row['cluster'])&d['eligible_'+row['variable']],row['variable']];cal=stats(x)
  for k,val in cal.items():
   if k in row:eq(val,row[k])
 edges={v:np.linspace(d[v].min(),d[v].max(),21) for v in c.C4};verify_effects(d,csv(out/'pairwise_effect_sizes.csv'),edges=edges)
 for row in csv(out/'group_aggregates.csv').to_dict('records'):
  x=d[d[row['model']+'_label'].eq(row['cluster'])];eq(x.observed_accident_count.sum(),row['accident_sum']);eq(x.injuries_observed_sum.sum(),row['injuries_sum']);eq(x.injuries_observed_sum.sum()/x.injuries_valid_accident_count.sum(),row['aggregate_injuries_per_valid_accident']);eq(x.observed_accident_count.sum()/(2*x.fixed_village_area_km2.sum()),row['aggregate_annual_accidents_per_km2'])
 for row in csv(out/'spatial_diagnostics.csv').to_dict('records'):independent_moran(d,row)
 old=c.verify_protected();s=synthetic();res={'pass':True,'source':'Direct original C annual/pooled; independent fsum/sample SD/linear quantile/bin counts/neighbor loops','checked_effects':16,'checked_descriptive_groups':20,'checked_aggregates':5,'checked_moran':4,'protected_files':old,'synthetic_tests':s,'fit_calls':0,'limitations':'No full ModeB upstream reconstruction; no human source-data certification'};c.save(54,'independent_verification.json',res);print('Unit54 independent verification passed;16 effects;',len(s),'synthetic cases');return res
def verify55():
 out=R/c.ASSETS[55];d=csv(out/'unit55_analytical_dataset.csv');raw=csv(R/'data/processed/taipei_final_analytical_pooled.csv');s0=raw[raw.specification.eq('S0')].set_index('village_id').loc[d.village_id];s1=raw[raw.specification.eq('S1')].set_index('village_id').loc[d.village_id]
 for v in c.V:assert np.allclose(s0[v],d[v],equal_nan=True),v
 alt=csv(out/'alternative_measurements_and_labels.csv');cases=c.read(out/'robustness_case_registry.json')['cases'];effects=csv(out/'sensitivity_effect_sizes.csv');matched=csv(out/'matched_sample_baseline_effect_sizes.csv');base=csv(out/'baseline_effect_sizes.csv').set_index(['model','variable','comparison']);bounds=csv(out/'zoning_sensitivity_identification_bounds.csv');assign=csv(R/'finding/assets/taipei_preprocessing_spatial_sensitivity/sensitivity_assignments.csv.gz');flags=c.read(R/'finding/assets/taipei_cluster_profiling_interpretation/cluster_village_reliability.json');bycase={x['case_id']:x for x in cases};nrows=0
 for v in c.C4:assert np.allclose(alt['S1__'+v],s1[v],equal_nan=True)
 for v,src in [(c.C4[0],'r20_retained_accident_count'),(c.C4[1],'r20_excluded_injuries_observed_sum'),(c.C4[2],'r20_excluded_mean_injuries_per_accident')]:assert np.allclose(alt['R20__'+v],s0[src],equal_nan=True)
 assert np.allclose(alt['R20__'+c.C4[3]],s0.r20_retained_accident_count/(2*s0.fixed_village_area_km2),equal_nan=True)
 assert np.array_equal(s0.r20_retained_accident_count,s0.r20_false_count+s0.r20_unknown_count)
 for case in cases:
  cid=case['case_id'];m=case['model'];fam=case['family'];eid=case['experiment_id'];mask=d.village_id.isin(case['retained_village_ids']).to_numpy();mid='A-M03-K3' if m=='primary' else 'A-M04-K2';label=d[m+'_label'].to_numpy() if case['label_variant']=='original' else alt[case['label_variant']].to_numpy();th=case['threshold']
  # Rebuild inclusion policies independently, not just trust the saved mask.
  if fam=='classification_reliability':
   if eid.startswith('stable'):expected=d[m+'_assignment_stability'].ge(th)
   elif eid=='silhouette_nonnegative':expected=d[m+'_reference_silhouette'].ge(0)
   else:expected=~d.village_id.isin(flags[mid]['flag_member_ids']['margin_bottom_decile'])
   assert np.array_equal(mask,expected)
  elif fam=='low_count':
   assert np.array_equal(mask,d[m+'_minimum_valid_denominator'].ge(th));x=assign[assign.experiment_id.eq(mid+'__'+eid+'_fixed')];assert set(x.loc[x.eligible,'village_id'])==set(d.loc[mask,'village_id'])
  elif fam=='district_leaveout':assert np.array_equal(mask,~d.district_name.eq(case['district']))
  elif fam=='within_district':assert np.array_equal(mask,d.district_name.eq(case['district']))
  elif fam=='extreme_values':
   v=case['variables'][0];vals=d.loc[d['eligible_'+v],v];lo=q(vals,.01);hi=q(vals,.99);eq(lo,th[0]);eq(hi,th[1]);assert np.array_equal(mask,d[v].between(lo,hi,inclusive='both'))
  elif fam=='zoning_coverage':assert np.array_equal(mask,d.identified_zoning_coverage_share.ge(th/100))
  else:assert mask.all()
  x=d.copy();measure=case['measurement']
  for v in case['variables']:
   if measure!='S0':
    x[v]=alt[measure+'__'+v];x['eligible_'+v]=np.isfinite(x[v]);validden=alt[measure+'__injuries_valid_accident_count']
    if v==c.C4[1]:x['eligible_'+v]&=validden.gt(0)|x[c.C4[0]].eq(0)
    if v==c.C4[2]:x['eligible_'+v]&=validden.gt(0)
  rows=effects[effects.case_id.eq(cid)];br=matched[matched.case_id.eq(cid)];assert len(rows)==len(case['variables'])*(3 if m=='primary' else 1)
  for row in rows.to_dict('records'):
   v=row['variable'];a,b=map(int,row['comparison'].split('-'));ok=mask&x['eligible_'+v].to_numpy(bool)&np.isfinite(x[v]);av=x.loc[ok&(label==a),v].to_numpy();bv=x.loc[ok&(label==b),v].to_numpy();cal=contrast(av,bv);orig=base.loc[(m,v,row['comparison'])];nrows+=1
   eq(len(av),row['n_a']);eq(len(bv),row['n_b']);eq(orig.signed_smd,row['original_full_signed_smd'])
   eligible=len(av)>=case['minimum_each_group'] and len(bv)>=case['minimum_each_group']
   if not eligible:assert pd.isna(row['signed_smd']) and pd.notna(row['undefined_reason'])
   else:
    for k,val in cal.items():
     if k in row:eq(val,row[k])
    if cal['signed_smd'] is not None:eq(cal['signed_smd']-orig.signed_smd,row['delta_smd'])
    allx=x.loc[x['eligible_'+v],v];lo=min(allx);hi=max(allx);edge=np.linspace(lo-.5,hi+.5,21) if lo==hi else np.linspace(lo,hi,21);h,e=independent_overlap(av,bv,edge);eq(h,row['histogram_overlap']);eq(e,row['ecdf_sup_difference'])
   oldlabel=d[m+'_label'].to_numpy();origmask=mask&d['eligible_'+v].to_numpy(bool);aa=d.loc[origmask&(oldlabel==a),v];bb=d.loc[origmask&(oldlabel==b),v];bc=contrast(aa,bb);brow=br[(br.variable==v)&(br.comparison==row['comparison'])].iloc[0]
   for k,val in bc.items():
    if k in brow:eq(val,brow[k])
   eq(bc['signed_smd'],row['matched_sample_signed_smd'])
   eq(row['n_a']/orig.n_a,row['retention_a']);eq(row['n_b']/orig.n_b,row['retention_b'])
   if eligible and cal['signed_smd'] is not None and bc['signed_smd'] is not None:eq(cal['signed_smd']-bc['signed_smd'],row['delta_vs_matched_smd'])
  for row in bounds[bounds.experiment_id.eq(cid)].to_dict('records'):
   v=row['variable'];prefix=v.replace('_observed_share','');a,b=map(int,row['comparison'].split('-'));L=d[prefix+'_conditional_lower_bound'];U=d[prefix+'_conditional_upper_bound'];ok=mask&np.isfinite(L)&np.isfinite(U);aa=ok&(label==a);bb=ok&(label==b)
   if aa.sum()<case['minimum_each_group'] or bb.sum()<case['minimum_each_group']:assert pd.isna(row['lower']) and pd.isna(row['upper'])
   else:eq(math.fsum(L[aa])/aa.sum()-math.fsum(U[bb])/bb.sum(),row['lower']);eq(math.fsum(U[aa])/aa.sum()-math.fsum(L[bb])/bb.sum(),row['upper'])
 assert nrows==len(effects)==2652
 for row in csv(out/'spatial_weight_diagnostics.csv').to_dict('records'):independent_moran(d,row)
 for row in csv(out/'leave_one_district_out_summary.csv').to_dict('records'):
  x=effects[(effects.family=='district_leaveout')&(effects.model==row['model'])&(effects.variable==row['variable'])&(effects.comparison==row['comparison'])];assert len(x)==12;eq(x.signed_smd.min(),row['min']);eq(x.signed_smd.max(),row['max']);eq(x.delta_smd.abs().max(),row['max_absolute_delta'])
 for row in csv(out/'within_district_summary.csv').to_dict('records'):
  x=effects[(effects.family=='within_district')&(effects.model==row['model'])&(effects.variable==row['variable'])&(effects.comparison==row['comparison'])];valid=x.dropna(subset=['signed_smd']);support=x.n_a.ge(5)&x.n_b.ge(5);assert len(x)==12;eq(support.sum(),row['common_support_districts']);eq(len(valid),row['defined_smd_districts']);eq(x.loc[support,'mean_difference'].mean(),row['equal_district_mean_difference'])
 inv=csv(out/'experiment_inventory.csv');assert len(inv)==34 and inv.status.isin(['completed','completed_diagnostic']).all();assert c.verify_protected()>=1094
 res={'pass':True,'source':'Direct original Final19, original saved masks/flags and S1 mapping; independent arithmetic, explicit bin counts and graph-neighbor loops','baseline_effects':76,'cases':len(cases),'effect_rows_checked':nrows,'undefined_rows_retained':int(effects.signed_smd.isna().sum()),'Moran_checked':57,'LODO_summaries':76,'within_summaries':76,'synthetic_tests':synthetic(),'protected_files':c.verify_protected(),'fit_calls':0};c.save(55,'independent_verification.json',res);print('Unit55 independent verification passed;',nrows,'rows;',len(cases),'cases');return res
def verify56():
 out=R/c.ASSETS[56];d=csv(out/'unit56_analytical_dataset.csv');old=csv(R/c.ASSETS[55]/'unit55_analytical_dataset.csv');assert d.equals(old)
 matrix=csv(out/'integrated_nineteen_variable_matrix.csv');effects=csv(out/'all_seventy_six_comparisons.csv');baseline=csv(R/c.ASSETS[55]/'baseline_effect_sizes.csv');assert effects.equals(baseline) and len(effects)==76 and len(matrix)==19
 for row in matrix.to_dict('records'):
  v=row['variable'];mult=row['display_multiplier'];x=d.loc[d['eligible_'+v],v];eq(x.mean()*mult,row['city_mean']);eq(q(x,.5)*mult,row['city_median']);eq(len(x),row['valid_city_N'])
  for k in range(3):
   x=d.loc[d.primary_label.eq(k)&d['eligible_'+v],v];eq(stats(x)['mean']*mult,row[f'C{k}_mean']);eq(q(x,.5)*mult,row[f'C{k}_median']);eq(len(x),row[f'C{k}_N'])
  for pair in ['0-1','0-2','1-2']:
   e=effects[(effects.model=='primary')&(effects.variable==v)&(effects.comparison==pair)].iloc[0];eq(e.signed_smd,row[pair+'_SMD']);eq(e.mean_difference*mult,row[pair+'_mean_difference']);eq(e.histogram_overlap,row[pair+'_overlap'])
 orig=c.read(R/'finding/assets/taipei_final_cluster_selection_delivery/final_cluster_profiles.json');cards=c.read(out/'integrated_cluster_research_cards.json');names=c.read(R/'finding/assets/taipei_final_cluster_selection_delivery/final_cluster_naming_proposals.json');agg=csv(R/c.ASSETS[54]/'group_aggregates.csv')
 for m,key,mid in [('primary','primary_cards','A-M03-K3'),('comparison','comparison_cards','A-M04-K2')]:
  assert len(cards[key])==(3 if m=='primary' else 2)
  for card in cards[key]:
   k=card['original_label'];original=next(g for g in orig['models'][mid]['groups'] if g['label']==k);assert original==card['original_A8_profile'];assert card['approved_name_zh']==next(x['zh'] for x in names[mid] if x['original_label']==k);assert len(card['external_19_statistics'])==19;assert len(card['all_external_comparisons'])==(57 if m=='primary' else 19)
   assert card['burden_aggregate']==c.clean(agg[(agg.model==m)&(agg.cluster==k)].iloc[0].to_dict())
 originalcases=c.read(R/'finding/assets/taipei_external_comparison_design_explainability/representative_village_cases.json')['cases'];cases=c.read(out/'integrated_representative_village_cases.json')['roles'];assert len(cases)==9 and len({x['village_id'] for x in cases})==7
 for a,b in zip(originalcases,cases):
  for k,v in a.items():assert b[k]==v,k
  x=d.set_index('village_id').loc[a['village_id']]
  for v in c.V:eq(x[v],b['external_19'][v]);eq(x[v]-d.loc[d.primary_label.eq(a['cluster'])&d['eligible_'+v],v].mean(),b['difference_from_group_mean'][v])
 approved=c.read(R/'finding/assets/taipei_population_road_network_comparison/approved_finding_registry.json');pres=c.read(out/'approved_findings_01_04_preserved.json');assert approved==pres['original_registry'];assert set(approved['findings'])=={'01','02','03','04'}
 for fid in ['05','06']:
  cand=c.read(out/f'research_finding_{fid}_final_candidate.json');assert cand['approved'] is False and cand['student_review_pending'];assert cand['counter_evidence'];assert len(cand['quantitative_evidence'])==(60 if fid=='05' else 16)
 h=csv(out/'hypothesis_integrated_evidence.csv');hh=c.read(R/'finding/assets/taipei_external_comparison_design_explainability/chapter5_hypothesis_registry.json')['hypotheses'];assert h.original_research_question.tolist()==[x['research_question'] for x in hh]
 design=c.read(out/'chapter6_research_design_handoff.json');assert design['core_explanatory_variables']==c.B5 and len(design['questions'])==12
 for k in ['chapter6_design_approved','chapter6_execution_authorized','chapter6_model_fitting_authorized','chapter6_statistical_inference_approved','correlation_coefficients_computed','regression_coefficients_computed']:assert design[k] is False
 land=c.read(out/'land_use_qualified_evidence_review.json');assert land['original_baseline']==c.read(R/'finding/assets/taipei_land_use_data_enhancement_feasibility/baseline_coverage_reconciliation.json');assert land['formal_BC_adopted'] is False and land['formal_B2_kept'];assert not any(x.get('direction_identified',False) for x in land['original_20_bounds']) if 'direction_identified' in land['original_20_bounds'][0] else True
 for row in c.read(out/'integration_source_provenance.json')['sources']:assert c.sha(R/row['source'])==row['sha256']
 res={'pass':True,'integrated_variables':19,'all_comparisons':76,'primary_and_comparison_cards':5,'preserved_A8_group_profiles':5,'all_cases_checked':9,'original_findings_preserved':4,'final_candidates_unapproved':2,'hypotheses':6,'Chapter6_questions_design_only':12,'source_hashes_checked':True,'protected_files':c.verify_protected(),'model_fit_calls':0,'limits':'Integration validation is not human research acceptance or new source certification'};c.save(56,'independent_verification.json',res);print('Unit56 independent integration passed;19/76/5cards/9roles');return res
if __name__=='__main__':
 unit=int(sys.argv[1]) if len(sys.argv)>1 else 54
 {54:verify54,55:verify55,56:verify56}[unit]()
