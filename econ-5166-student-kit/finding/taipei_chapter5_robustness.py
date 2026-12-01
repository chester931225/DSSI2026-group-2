"""Unit5.5 finite, predeclared one-factor diagnostics. No fitting or searches."""
import sys,json
import numpy as np,pandas as pd
import taipei_chapter5_execution_control as c
import taipei_chapter5_batch_support as s
R=c.ROOT;U=55
def load():
 d=s.labels()
 for p,variables in [(s.D52/'unit52_analytical_dataset.csv',c.B5),(s.D53/'unit53_analytical_dataset.csv',c.B10),(R/c.ASSETS[54]/'unit54_analytical_dataset.csv',c.C4)]:
  x=s.readcsv(p);assert np.array_equal(x.sort_values('village_id').primary_label,d.primary_label)
  d=s.join(d,x,[k for k in x if k not in d])
 return d.copy()
def previous_baseline():
 rows=[]
 for folder in [s.D52,s.D53]:
  for m in s.MIDS:
   x=s.readcsv(folder/(m+'_model_pairwise_effect_sizes.csv'));x['model']=m;rows.extend(x.to_dict('records'))
 rows+=s.readcsv(R/c.ASSETS[54]/'pairwise_effect_sizes.csv').to_dict('records');return pd.DataFrame(rows)
def baseline(d):
 ss=[];ee=[]
 for m in s.MIDS:
  a,b=s.analyze(d,c.V,m);ss+=a;ee+=b
 x=pd.DataFrame(ee);old=previous_baseline().set_index(['model','variable','comparison']);assert len(old)==len(x)==76
 recon=[]
 for row in x.to_dict('records'):
  orig=old.loc[(row['model'],row['variable'],row['comparison'])]
  for key in ['n_a','n_b','mean_a','mean_b','sd_a','sd_b','median_a','median_b','mean_difference','median_difference','pooled_sd','signed_smd','absolute_smd','histogram_overlap','ecdf_sup_difference']:
   assert np.isclose(row[key],orig[key],rtol=1e-10,atol=1e-9,equal_nan=True),(key,row)
  recon.append({'model':row['model'],'variable':row['variable'],'comparison':row['comparison'],'old_signed_smd':orig.signed_smd,'recomputed_signed_smd':row['signed_smd'],'difference':row['signed_smd']-orig.signed_smd,'all_fields_pass':True})
 s.csv(U,'baseline_descriptive_statistics.csv',pd.DataFrame(ss));s.csv(U,'baseline_effect_sizes.csv',x);s.csv(U,'baseline_reconciliation.csv',pd.DataFrame(recon));return x
def alternatives(d):
 # Only already-authorized C4 and their required denominators are read.
 cols=['specification','village_id']+c.C4+['injuries_valid_accident_count','r20_true_count','r20_false_count','r20_unknown_count','r20_excluded_accident_count','r20_retained_accident_count','r20_excluded_injuries_observed_sum','r20_excluded_injuries_valid_accident_count','r20_excluded_mean_injuries_per_accident','fixed_village_area_km2']
 raw=s.readcsv(R/'data/processed/taipei_final_analytical_pooled.csv',usecols=cols);s0=raw[raw.specification.eq('S0')].set_index('village_id').loc[d.village_id];s1=raw[raw.specification.eq('S1')].set_index('village_id').loc[d.village_id]
 alt=pd.DataFrame({'village_id':d.village_id})
 for v in c.C4:alt['S1__'+v]=s1[v].to_numpy()
 assert np.array_equal(s0.r20_excluded_accident_count,s0.r20_true_count)
 assert np.array_equal(s0.r20_retained_accident_count,s0.r20_false_count+s0.r20_unknown_count)
 assert np.array_equal(s0.observed_accident_count,s0.r20_true_count+s0.r20_false_count+s0.r20_unknown_count)
 alt['R20__'+c.C4[0]]=s0.r20_retained_accident_count.to_numpy();alt['R20__'+c.C4[1]]=s0.r20_excluded_injuries_observed_sum.to_numpy();alt['R20__'+c.C4[2]]=s0.r20_excluded_mean_injuries_per_accident.to_numpy();alt['R20__'+c.C4[3]]=(s0.r20_retained_accident_count/(2*s0.fixed_village_area_km2)).to_numpy()
 for kind,src,col in [('S1',s1,'injuries_valid_accident_count'),('R20',s0,'r20_excluded_injuries_valid_accident_count')]:
  alt[kind+'__injuries_valid_accident_count']=src[col].to_numpy()
  assert np.allclose(alt[kind+'__'+c.C4[2]],alt[kind+'__'+c.C4[1]]/alt[kind+'__injuries_valid_accident_count'],equal_nan=True)
 assignments=s.readcsv(s.D45/'sensitivity_assignments.csv.gz');metrics=c.read(s.D45/'sensitivity_comparison_metrics.json');alignment=[]
 for m,mid in s.MIDS.items():
  for suffix in ['S1_assignment','S1_fixed_refit']:
   eid=mid+'__'+suffix;x=assignments[assignments.experiment_id.eq(eid)].set_index('village_id').reindex(d.village_id);met=metrics[eid];mp={int(k):int(v) for k,v in met['map_original_to_reference'].items()};valid=x.eligible.astype(bool)&x.valid_comparison.astype(bool)
   assert met['unmapped_rows']==0 and not met['unmatched_original'] and not met['unmatched_reference']
   assert np.array_equal(x.loc[valid,'reference_label'].astype(int),d.set_index('village_id').loc[x.index[valid],m+'_label'])
   assert np.array_equal(x.loc[valid,'original_label'].map(mp),x.loc[valid,'aligned_label'])
   for a,b in mp.items():assert ((x.original_label==a)&(x.reference_label==b)&valid).sum()>0
   alt[m+'__'+suffix]=x.aligned_label.to_numpy();alignment.append({'model':m,'experiment':eid,'mapping_original_to_reference':mp,'valid_n':int(valid.sum()),'agreement':float(x.loc[valid,'aligned_label'].eq(x.loc[valid,'reference_label']).mean()),'unmapped_rows':0,'source_sha256':c.sha(s.D45/'sensitivity_assignments.csv.gz'),'original_mapping_reused':True,'new_fit':False})
 s.csv(U,'alternative_measurements_and_labels.csv',alt);c.save(U,'S1_alignment_verification.json',{'alignments':alignment,'T5_T10_use_saved_sample_only':True})
 c.save(U,'R20_measurement_contract.json',{'excluded_count_semantics':'r20_excluded_accident_count equals removed explicit True count; not retained count','alternative_count_field':'r20_retained_accident_count','unknown_retained':True,'observed_true_removed':int(s0.r20_true_count.sum()),'unknown_retained_count':int(s0.r20_unknown_count.sum()),'original_count':int(s0.observed_accident_count.sum()),'retained_count':int(s0.r20_retained_accident_count.sum()),'injuries':'saved r20_excluded injury sums/valid denominator; prefix denotes exclusion policy','density':'retained_count/(2*original_fixed_area)'})
 return alt,assignments
def hypothesis_review():
 out=R/c.ASSETS[55];ef=s.readcsv(out/'sensitivity_effect_sizes.csv');claims=s.readcsv(out/'claim_robustness_assessment.csv');h=c.read(s.D51/'chapter5_hypothesis_registry.json');rows=[]
 for hh in h['hypotheses']:
  vs=hh['external_variables'];vs=c.C4 if hh['hypothesis_id']=='H5-5' else [v for v in vs if v in c.V]
  x=claims[claims.variable.isin(vs)&claims.model.eq('primary')&~claims.claim.eq('H')].drop_duplicates(['model','variable','comparison'])
  rows.append({'original_hypothesis':hh,'evidence':x.to_dict('records'),'complete_family_file':'family_comparison_summary.csv','support':'全市指定規格的原方向及幅度另表完整保存；不預設原非方向性假說成立。','counter_evidence':'行政區內有效N不足與反向並列；道路密度／路寬／行穿差多有限；B2方向未辨識。','conclusion':'有條件描述，不能接受／拒絕H0、因果或空間控制後成立。','follow_up':'5.6整合與學生審查；Chapter6方法另授權'})
 c.save(55,'hypothesis_robustness_registry.json',{'original_source_sha256':c.sha(s.D51/'chapter5_hypothesis_registry.json'),'hypotheses':rows,'original_wording_and_non_directional_preserved':True,'no_inference':True})
def qualify_within_summary():
 out=R/c.ASSETS[55];ef=s.readcsv(out/'within_district_comparisons.csv');wd=s.readcsv(out/'within_district_summary.csv');cl=s.readcsv(out/'claim_robustness_assessment.csv')
 for i,row in wd.iterrows():
  x=ef[(ef.model==row.model)&(ef.variable==row.variable)&(ef.comparison==row.comparison)];support=x.n_a.ge(5)&x.n_b.ge(5);wd.loc[i,'common_support_districts']=int(support.sum());wd.loc[i,'ineligible_districts']=int((~support).sum());wd.loc[i,'defined_smd_districts']=int(x.loc[support,'signed_smd'].notna().sum());wd.loc[i,'undefined_smd_despite_N_support']=int(x.loc[support,'signed_smd'].isna().sum());wd.loc[i,'equal_district_mean_difference']=x.loc[support,'mean_difference'].mean()
  cm=(cl.model==row.model)&(cl.variable==row.variable)&(cl.comparison==row.comparison);cl.loc[cm,'within_support_districts']=int(support.sum());cl.loc[cm,'within_defined_smd_districts']=int(x.loc[support,'signed_smd'].notna().sum())
 s.csv(55,'within_district_summary.csv',wd);s.csv(55,'claim_robustness_assessment.csv',cl)
def unit55():
 s.begin(U);s.prior.block_fitting();d=load();s.csv(U,'unit55_analytical_dataset.csv',d);base=baseline(d);bidx=base.set_index(['model','variable','comparison']);alt,assignment=alternatives(d)
 registry=c.read(R/c.MASTER/'unit55_robustness_experiment_registry.json')['experiments'];flags=c.read(R/'finding/assets/taipei_cluster_profiling_interpretation/cluster_village_reliability.json');districts=d[['district_id','district_name']].drop_duplicates().sort_values('district_id');districtlist=districts.district_name.tolist();assert len(districtlist)==12
 specs=[];metrics=[];matched=[];stats=[];bd=[];counts=[];within=[];inventory=[];thresholds=[]
 def run(eid,family,m,variables,mask,lab=None,measure='S0',threshold=None,district=None,minimum=2):
  lab=d[m+'_label'].to_numpy() if lab is None else np.asarray(lab);mask=np.asarray(mask,bool)&np.isfinite(lab);candidate=d.copy()
  if measure!='S0':
   for v in variables:
    candidate[v]=alt[measure+'__'+v].to_numpy();candidate['eligible_'+v]=np.isfinite(candidate[v])
    if v in [c.C4[1],c.C4[2]]:candidate['eligible_'+v]&=alt[measure+'__injuries_valid_accident_count'].gt(0).to_numpy()|((candidate[c.C4[0]].eq(0)) if v==c.C4[1] else False)
  cid=eid+'__'+m+('___'+str(district) if district is not None else '')
  specs.append({'case_id':cid,'experiment_id':eid,'family':family,'model':m,'variables':variables,'retained_village_ids':d.loc[mask,'village_id'].tolist(),'label_variant':('original' if np.array_equal(lab,d[m+'_label']) else m+'__'+eid.replace('_labels','').replace('_joint','')),'measurement':measure,'threshold':threshold,'district':district,'minimum_each_group':minimum})
  # Each spec uses the full alternative measurement distribution to form 20 shared city bins.
  # For S0 the original global bins are identical; for S1/R20 bins reflect that explicit measurement.
  edges={v:s.common_edges(candidate.loc[candidate['eligible_'+v],v]) for v in variables}
  _,orig=s.analyze(d,variables,m,mask=mask);aa,ee=s.analyze(candidate,variables,m,mask=mask,label=lab,edges=edges)
  for row in aa:stats.append({'case_id':cid,'experiment_id':eid,'family':family,'district':district,**row})
  for row,br in zip(ee,orig):
   b=bidx.loc[(m,row['variable'],row['comparison'])];undef=row['n_a']<minimum or row['n_b']<minimum
   if undef:row.update({k:None for k in ['signed_smd','absolute_smd','pooled_sd','mean_difference','median_difference','histogram_overlap','ecdf_sup_difference']});row['undefined_reason']='within_district_each_group_n_lt5' if minimum==5 else 'insufficient_group_n'
   row.update({'case_id':cid,'experiment_id':eid,'family':family,'district':district,'measurement':measure,'original_full_signed_smd':b.signed_smd,'matched_sample_signed_smd':br['signed_smd'],'delta_smd':None if row['signed_smd'] is None else row['signed_smd']-b.signed_smd,'delta_vs_matched_smd':None if row['signed_smd'] is None or br['signed_smd'] is None else row['signed_smd']-br['signed_smd'],'original_full_mean_difference':b.mean_difference,'original_full_median_difference':b.median_difference,'matched_sample_mean_difference':br['mean_difference'],'matched_sample_median_difference':br['median_difference'],'retention_a':row['n_a']/b.n_a,'retention_b':row['n_b']/b.n_b,'label_agreement_on_retained':float(np.mean(lab[mask]==d.loc[mask,m+'_label'])),'near_zero_baseline':abs(b.signed_smd)<.10,'overlap_bin_contract':'S0 original global20; S1/R20 full alternative-global20; ECDF bin-free; no outcome-selected bins'})
   row['substantive_reversal']=False if row['signed_smd'] is None else bool(abs(b.signed_smd)>=.1 and abs(row['signed_smd'])>=.1 and np.sign(b.signed_smd)!=np.sign(row['signed_smd']))
   metrics.append(row);matched.append({'case_id':cid,'experiment_id':eid,'family':family,'district':district,**br})
   if minimum==5:within.append(row)
  for v in variables:
   counts.append({'case_id':cid,'experiment_id':eid,'family':family,'model':m,'variable':v,'retained_total':int(mask.sum()),'valid_retained':int((mask&candidate['eligible_'+v]).sum()),'original_valid':int(d['eligible_'+v].sum())})
   if v in s.Z:
    rb=s.bounds(d,mask,m,lab,[v],cid)
    for rr in rb:
     if rr['n_a']<minimum or rr['n_b']<minimum:
      rr.update(lower=None,upper=None,width=None,direction_identified=None,undefined_reason='within_district_each_group_n_lt5' if minimum==5 else 'insufficient_group_n')
    bd.extend(rb)
 for spec in registry:
  eid=spec['experiment_id'];family=spec['family'];variables=spec['variables'];nstart=len(specs)
  if family in ['spatial_weights','road_width_quality']:
   inventory.append({'experiment_id':eid,'family':family,'planned_rows':1,'case_count':0,'status':'completed_diagnostic','reason':'saved graph Moran diagnostics' if family=='spatial_weights' else 'original missing/sample-count audit; no approved extra threshold'});continue
  for m in s.MIDS:
   mask=np.ones(len(d),bool);lab=None;measure='S0';th=spec['threshold']
   if eid.startswith('stable'):mask=d[m+'_assignment_stability'].ge(th).to_numpy()
   elif eid=='silhouette_nonnegative':mask=d[m+'_reference_silhouette'].ge(0).to_numpy()
   elif eid=='original_margin_flag':mask=~d.village_id.isin(flags[s.MIDS[m]]['flag_member_ids']['margin_bottom_decile']).to_numpy()
   elif family=='low_count':
    mask=d[m+'_minimum_valid_denominator'].ge(th).to_numpy();saved=assignment[assignment.experiment_id.eq(s.MIDS[m]+'__'+eid+'_fixed')];assert set(saved.loc[saved.eligible,'village_id'])==set(d.loc[mask,'village_id'])
   elif family=='district_leaveout':mask=~d.district_name.eq(districtlist[int(eid[-2:])-1]).to_numpy()
   elif family=='within_district':
    for district in districtlist:run(eid,family,m,variables,d.district_name.eq(district),district=district,minimum=5)
    continue
   elif family=='spatial_matching':
    if eid=='S1_measurement':measure='S1'
    else:
     suffix=eid.replace('_labels','').replace('_joint','');lab=alt[m+'__'+suffix].to_numpy(float);measure='S1' if eid.endswith('_joint') else 'S0'
   elif family=='R20':measure='R20'
   elif family=='extreme_values':
    for v in variables:
     x=d.loc[d['eligible_'+v],v];lo,hi=np.quantile(x,[.01,.99],method='linear');mask=d[v].between(lo,hi,inclusive='both').to_numpy();thresholds.append({'model':m,'variable':v,'P1':lo,'P99':hi,'kept_ties':True,'eligible_after':int((mask&d['eligible_'+v]).sum()),'zero_retained':int((mask&d[v].eq(0)).sum())});run(eid+'_'+v,family,m,[v],mask,threshold=[lo,hi])
    continue
   elif family=='zoning_coverage':mask=d.identified_zoning_coverage_share.ge(th/100).to_numpy()
   else:raise ValueError(eid)
   run(eid,family,m,variables,mask,lab,measure,th,districtlist[int(eid[-2:])-1] if family=='district_leaveout' else None)
  inventory.append({'experiment_id':eid,'family':family,'planned_rows':1,'case_count':len(specs)-nstart,'status':'completed','reason':None})
 ef=pd.DataFrame(metrics);s.csv(U,'sensitivity_effect_sizes.csv',ef);s.csv(U,'matched_sample_baseline_effect_sizes.csv',pd.DataFrame(matched));s.csv(U,'sensitivity_descriptive_statistics.csv',pd.DataFrame(stats));s.csv(U,'sample_retention.csv',pd.DataFrame(counts));s.csv(U,'zoning_sensitivity_identification_bounds.csv',pd.DataFrame(bd));s.csv(U,'within_district_comparisons.csv',pd.DataFrame(within));s.csv(U,'extreme_value_thresholds.csv',pd.DataFrame(thresholds));c.save(U,'robustness_case_registry.json',{'cases':specs,'frozen_experiment_registry_sha256':c.sha(R/c.MASTER/'unit55_robustness_experiment_registry.json'),'one_factor_only':True,'no_effect_selected_specifications':True});s.csv(U,'experiment_inventory.csv',pd.DataFrame(inventory))
 sr=[s.moran(d,v,w) for w in ['Queen','KNN4','KNN8'] for v in c.V];s.csv(U,'spatial_weight_diagnostics.csv',pd.DataFrame(sr))
 width=d[['village_id','district_name','standard_village_name','primary_label','comparison_label','annotated_road_width_sample_count','annotated_road_width_no_valid_samples','median_annotated_road_width','eligible_median_annotated_road_width']];s.csv(U,'road_width_quality.csv',width)
 c.save(U,'road_width_quality_contract.json',{'valid_n':int(d.eligible_median_annotated_road_width.sum()),'missing_ids':d.loc[~d.eligible_median_annotated_road_width,'village_id'].tolist(),'missing_villages':d.loc[~d.eligible_median_annotated_road_width,'standard_village_name'].tolist(),'existing_sample_count_summary':s.desc(d.annotated_road_width_sample_count),'new_threshold':False,'reason':'No previously approved extra annotation-count threshold; retain original validity only'})
 c.save(U,'coverage_quality_counts.json',{str(t):{'total':int(d.identified_zoning_coverage_share.ge(t/100).sum()),'primary':{str(k):int((d.identified_zoning_coverage_share.ge(t/100)&d.primary_label.eq(k)).sum()) for k in range(3)},'new_effect_comparison':t in [50,70,80,90]} for t in [50,70,80,90,95,99]})
 lodo=[];wd=[];family=[]
 for (m,v,p),x in ef.groupby(['model','variable','comparison'],sort=False):
  original=bidx.loc[(m,v,p)].signed_smd
  xx=x[x.family.eq('district_leaveout')];valid=xx.dropna(subset=['signed_smd']);influ=valid.loc[valid.delta_smd.abs().idxmax()]
  lodo.append({'model':m,'variable':v,'comparison':p,'original_smd':original,'min':valid.signed_smd.min(),'max':valid.signed_smd.max(),'median':valid.signed_smd.median(),'range':valid.signed_smd.max()-valid.signed_smd.min(),'max_absolute_delta':valid.delta_smd.abs().max(),'influential_district':influ.district,'defined_n':len(valid),'undefined_n':len(xx)-len(valid),'same_direction_n':int((np.sign(valid.signed_smd)==np.sign(original)).sum()),'opposite_direction_n':int((np.sign(valid.signed_smd)!=np.sign(original)).sum()),'substantive_reversal_n':int(valid.substantive_reversal.sum())})
  xx=x[x.family.eq('within_district')];valid=xx.dropna(subset=['signed_smd']);wd.append({'model':m,'variable':v,'comparison':p,'original_smd':original,'common_support_districts':len(valid),'ineligible_districts':len(xx)-len(valid),'same_direction_districts':int((np.sign(valid.signed_smd)==np.sign(original)).sum()),'opposite_direction_districts':int((np.sign(valid.signed_smd)!=np.sign(original)).sum()),'min_smd':valid.signed_smd.min(),'max_smd':valid.signed_smd.max(),'equal_district_mean_difference':valid.mean_difference.mean(),'equal_district_median_smd':valid.signed_smd.median(),'estimand':'unweighted average of eligible district mean differences; not global village mean or fixed effects'})
  for fam,xx in x.groupby('family',sort=False):
   valid=xx.dropna(subset=['signed_smd']);family.append({'model':m,'variable':v,'comparison':p,'family':fam,'baseline_smd':original,'defined_specs':len(valid),'undefined_specs':len(xx)-len(valid),'min_smd':valid.signed_smd.min(),'max_smd':valid.signed_smd.max(),'max_absolute_delta':valid.delta_smd.abs().max(),'substantive_reversals':int(valid.substantive_reversal.sum()),'min_overlap':valid.histogram_overlap.min(),'max_overlap':valid.histogram_overlap.max(),'interpretation':'dependent specifications; counts are coverage diagnostics, not independent success rates'})
 s.csv(U,'leave_one_district_out_summary.csv',pd.DataFrame(lodo));s.csv(U,'within_district_summary.csv',pd.DataFrame(wd));fs=pd.DataFrame(family);s.csv(U,'family_comparison_summary.csv',fs)
 claims={
 'A':[(m,v,p) for m,v,p in bidx.index if m=='primary' and v in ['elderly_ratio','children_ratio'] and p in ['0-1','0-2']],
 'B':[('primary','osm_major_road_ratio',p) for p in ['0-1','1-2']],
 'C':[('primary','population_density',p) for p in ['0-2','1-2']],
 'D':[('primary','osm_road_density',p) for p in ['0-1','0-2','1-2']],
 'E':[('comparison',v,'1-0') for v in ['population_density','osm_road_density','osm_major_road_ratio','observed_signal_location_density','crosswalk_area_ratio']],
 'F':[(m,v,p) for m,v,p in bidx.index if m=='primary' and v in s.Z],
 'G':[(m,v,p) for m,v,p in bidx.index if v in c.C4],
 'H':list(bidx.index)}
 claimrows=[]
 for claim,keys in claims.items():
  for m,v,p in keys:
   x=ef[(ef.model==m)&(ef.variable==v)&(ef.comparison==p)];globalx=x[~x.family.eq('within_district')];b=bidx.loc[(m,v,p)];l=next(r for r in lodo if (r['model'],r['variable'],r['comparison'])==(m,v,p));w=next(r for r in wd if (r['model'],r['variable'],r['comparison'])==(m,v,p))
   if v in s.Z:status='Data-quality-limited'
   elif abs(b.signed_smd)<.1:status='Limited baseline difference'
   elif globalx.substantive_reversal.any():status='Specification-sensitive'
   elif globalx.delta_smd.abs().max()>=.2:status='Direction-consistent but magnitude-sensitive'
   else:status='Broadly consistent'
   if claim=='H':status='Overlap persists; variable-specific magnitude and geography differ'
   claimrows.append({'claim':claim,'model':m,'variable':v,'comparison':p,'baseline_smd':b.signed_smd,'status':status,'max_global_abs_delta_smd':globalx.delta_smd.abs().max(),'substantive_global_reversals':int(globalx.substantive_reversal.sum()),'LODO_influential_district':l['influential_district'],'LODO_min':l['min'],'LODO_max':l['max'],'within_support_districts':w['common_support_districts'],'within_same_direction':w['same_direction_districts'],'within_opposite_direction':w['opposite_direction_districts'],'global_min_overlap':globalx.histogram_overlap.min(),'within_warning':'District-specific heterogeneity remains; no spatial confounding adjustment','family_evidence_file':'family_comparison_summary.csv'})
 s.csv(U,'claim_robustness_assessment.csv',pd.DataFrame(claimrows));c.save(U,'interpretation_rules.json',{'frozen_protocol_sha256':c.sha(R/c.MASTER/'overnight_execution_protocol.json'),'near_zero':.10,'absolute_delta_magnitude_reference':.20,'no_percentage_smd_change':True,'classifications':'descriptive reading aids, not finding adoption/independent tests','overlap_edges':'Each full measurement specification uses 20 global equal-width bins shared by groups; sample filters retain S0 bins; original full/matched baselines retain original bins; S1/R20 overlap changes may reflect bins and measurement, ECDF supplied','within_district':'all 12 districts, each variable/group N>=5; unsupported pairs remain NA; no adjusted causal estimand'})
 c.save(U,'research_finding_05_06_robustness_review.json',{'05':{'approved':False,'status':'candidate_qualified','evidence':'claimA-F and H complete family tables','limits':s.LIMITS},'06':{'approved':False,'status':'candidate_qualified_pending_synthesis','evidence':'all claimG16 contrasts, no effect-selected burden statements','limits':s.LIMITS},'student_review_pending':True})
 c.save(U,'unit56_handoff.json',{'baseline_comparisons':76,'experiment_registry_rows':len(registry),'case_count':len(specs),'all_LODO_districts':districtlist,'within_minimum_per_group':5,'findings05_06_approved':False,'model_fingerprints':c.FP,'Chapter6_execution':False,'missing_sources':[],'limits':s.LIMITS})
 qualify_within_summary();hypothesis_review();c.save(U,'analysis_variable_summary.json',s.metadata_summary(d));c.save(U,'execution_summary.json',{'rows':456,'variables':19,'baseline_comparisons':76,'frozen_experiment_rows':len(registry),'actual_cases':len(specs),'effect_rows_including_undefined':len(ef),'undefined_effects':int(ef.signed_smd.isna().sum()),'spatial_diagnostics':57,'fit_calls':0,'new_sources':0,'all_cases_status':'completed or completed_diagnostic','finding05_06_approved':False,'Chapter6_execution':False})
 c.checkpoint(U,'data_and_outputs_saved','76 baseline comparisons and all frozen families saved','Independent verification, figures/notebook,Gate55',list((R/c.ASSETS[U]).glob('*.csv')));print('Unit55 outputs',len(ef),'effect rows;',len(specs),'cases; fit0');return d
if __name__=='__main__':unit55()
