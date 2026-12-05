"""Fixed-population descriptive statistics only, no tests, regressions or ranking."""
from common import *

ENV=['RD','MR','JF','population_density','elderly_ratio','children_ratio','area_km2','road_length_km','major_road_length_km','ordinary_junction_nodes']
OUTCOMES=['observed_accident_count','accidents_2024','accidents_2025','injuries_observed_sum','injuries_valid_accident_count',
 'injuries_per_valid_accident','annual_mean_accidents','annual_mean_accidents_per_km2','intersection_count','nonintersection_count',
 'location_unknown_count','intersection_share_known','nonintersection_share_known','T1','T2','T3','T4','T5','WD','WE',
 'T1_share','T2_share','T3_share','T4_share','T5_share','weekday_mean_daily','weekend_mean_daily']
GAPS=['fitted_conditional_mean','raw_residual','observed_to_fitted_ratio','relative_difference','absolute_residual']
LABELS={'RD':'道路密度km/km²','MR':'原Base6主要道路比例','JF':'普通交會節點/相容道路km','population_density':'登記人口密度',
 'elderly_ratio':'高齡人口比例','children_ratio':'幼年人口比例','area_km2':'固定里面積km²','observed_accident_count':'兩年觀測事故件數',
 'injuries_observed_sum':'受傷觀測人次','fitted_conditional_mean':'既有模型條件平均事故件數','raw_residual':'觀測−條件平均事故件數',
 'observed_to_fitted_ratio':'觀測/條件平均','annual_mean_accidents_per_km2':'年均每km²事故件數（非暴露事故率）'}

def summary(x):
 x=pd.to_numeric(x,errors='coerce');good=x.dropna()
 return {'N_valid':len(good),'N_missing':int(x.isna().sum()),'Mean':good.mean(),'Median':good.median(),'SD':good.std(ddof=1),
         'Min':good.min(),'P10':good.quantile(.1),'P25':good.quantile(.25),'P75':good.quantile(.75),'P90':good.quantile(.9),'Max':good.max()}
def smd(x,y):
 x=x.dropna();y=y.dropna();sd=np.sqrt((x.var(ddof=1)+y.var(ddof=1))/2)
 return (x.mean()-y.mean())/sd if len(x)>1 and len(y)>1 and sd>0 else np.nan

def main():
 assert not (D/'candidate_population_comparison.csv').exists()
 m=load_master();masks=group_masks(m);stats=[];differences=[];group_rows=[];composition=[];shares=[];gaprows=[]
 for g,mask in masks.items():
  a=m.loc[mask];comp=m.loc[~mask]
  for col in ENV+OUTCOMES+GAPS:
   stats.append({'variable':col,'label':LABELS.get(col,col),'group':g,'N_group':len(a),**summary(a[col]),
    'SMD_vs_named_complement':smd(a[col],comp[col]) if len(comp) else np.nan,'complement_group':'ALL456 minus '+g,
    'complement_N':len(comp),'equal_village_weight':True,'inferential_p_or_CI':np.nan})
   if g!='ALL_456':differences.append({'variable':col,'group':g,'reference':'ALL456 minus '+g,'group_N':len(a),'reference_N':len(comp),
    'group_mean':a[col].mean(),'reference_mean':comp[col].mean(),'group_SD':a[col].std(ddof=1),'reference_SD':comp[col].std(ddof=1),
    'mean_difference_group_minus_reference':a[col].mean()-comp[col].mean(),'SMD':smd(a[col],comp[col]),'p_value':np.nan,
    'reason_no_test':'User requested fixed-population descriptive comparisons only; no statistical significance test'})
  group_rows.append({'group':g,'N':len(a),'accidents_sum':a.observed_accident_count.sum(),'accidents_per_village_mean':a.observed_accident_count.mean(),
   'accidents_per_village_median':a.observed_accident_count.median(),'injury_person_instances_sum':a.injuries_observed_sum.sum(),
   'injury_person_instances_per_village_mean':a.injuries_observed_sum.mean(),'valid_injury_accidents_sum':a.injuries_valid_accident_count.sum(),
   'injuries_per_valid_accident_ratio_of_sums':a.injuries_observed_sum.sum()/a.injuries_valid_accident_count.sum(),
   'injuries_per_valid_accident_equal_village_mean':a.injuries_per_valid_accident.mean(),
   'fixed_area_km2_sum':a.area_km2.sum(),'accidents_per_km2_ratio_of_sums':a.observed_accident_count.sum()/a.area_km2.sum(),
   'annual_accidents_per_km2_ratio_of_sums':a.observed_accident_count.sum()/2/a.area_km2.sum(),
   'annual_accidents_per_km2_equal_village_mean':a.annual_mean_accidents_per_km2.mean(),
   'village_share':len(a)/456,'exposure_accident_rate':np.nan,'overlap_with_other_groups':'104/new10 subset114 subset456;342 complement114'})
  for col in ['observed_accident_count','injuries_observed_sum','intersection_count','nonintersection_count','location_unknown_count','T1','T2','T3','T4','T5']:
   shares.append({'group':g,'N_villages':len(a),'quantity':col,'group_sum':a[col].sum(),'city_sum':m[col].sum(),
    'share_of_city_quantity':a[col].sum()/m[col].sum() if m[col].sum()>0 else np.nan,'share_of_villages':len(a)/456})
  for col in ['T1','T2','T3','T4','T5','WD','WE','intersection_count','nonintersection_count','location_unknown_count']:
   den='location_valid_count' if col in ['intersection_count','nonintersection_count'] else 'observed_accident_count'
   composition.append({'group':g,'N_villages':len(a),'component':col,'numerator_sum':a[col].sum(),'denominator_definition':den,
    'denominator_sum':a[den].sum(),'group_ratio_of_sums':a[col].sum()/a[den].sum() if a[den].sum()>0 else np.nan,
    'mean_of_village_ratios':(a[col]/a[den].where(a[den]>0)).mean(),'ratio_valid_N':int(a[den].gt(0).sum()),
    'unknown_location_not_allocated':True,'T1_is_not_traffic_AM':col=='T1'})
  gaprows.append({'group':g,'N':len(a),'above_conditional_mean':int(a.raw_residual.gt(0).sum()),'below_conditional_mean':int(a.raw_residual.lt(0).sum()),
   'exact_equal':int(a.raw_residual.eq(0).sum()),'raw_residual_mean':a.raw_residual.mean(),'raw_residual_median':a.raw_residual.median(),
   'MAE_in_sample':a.absolute_residual.mean(),'RMSE_in_sample':np.sqrt((a.raw_residual**2).mean()),
   'OFR_mean':a.observed_to_fitted_ratio.mean(),'OFR_median':a.observed_to_fitted_ratio.median(),
   'not_out_of_sample_or_causal':True,'near_mean_threshold':np.nan,'threshold_status':'No typical/outlier threshold set'})
 st=pd.DataFrame(stats);out('candidate_population_comparison.csv',st);out('standardized_mean_difference_registry.csv',differences)
 out('environment_distribution_comparison.csv',st.loc[st.variable.isin(ENV)])
 out('accident_burden_group_comparison.csv',group_rows);out('candidate_accident_burden_share.csv',shares)
 out('accident_composition_group_comparison.csv',composition);out('model_fit_gap_group_comparison.csv',gaprows)
 # Population-wide common bins: reuse fixed environment cuts, otherwise frozen interpolation rule.
 oldcuts=input_csv(E/'village_environment_quantile_coverage.csv');cuts={r['feature']:json.loads(r['cutpoints']) for r in oldcuts.to_dict('records') if r['row_kind']=='QUINTILE'}
 qcols=ENV+['observed_accident_count','annual_mean_accidents_per_km2','intersection_share_known','injuries_observed_sum']+GAPS
 cutrows=[];coverage=[];assign=m[['village_id']].copy()
 for col in qcols:
  x=m[col];valid=x.dropna()
  cc=cuts[col] if col in cuts else valid.quantile([.2,.4,.6,.8]).tolist()
  policy='Original3.1B fixed full456 cuts' if col in cuts else 'Frozen linear full456 valid-value cut rule; no candidate-specific cuts'
  cutrows.append({'variable':col,'N_valid':len(valid),'N_missing':int(x.isna().sum()),'P10':valid.quantile(.1),
   'P20':cc[0],'P40':cc[1],'P60':cc[2],'P80':cc[3],'P90':valid.quantile(.9),'cutpoints':cc,'policy':policy,
   'ties':'Lowest bin with x<=cut; repeated cuts/empty intervals retained; no equal-size forcing'})
  bins=pd.Series(np.searchsorted(np.asarray(cc),x.to_numpy(),side='left')+1,index=m.index).where(x.notna())
  assign[col+'_common_bin']=bins
  for b in range(1,6):
   chosen=bins.eq(b);total=int(chosen.sum())
   row={'variable':col,'bin':b,'row_kind':'QUINTILE','all456_n':total,'structural_empty_bin':total==0,
        'lower_exclusive':cc[b-2] if b>1 else np.nan,'upper_inclusive':cc[b-1] if b<5 else np.nan}
   for g,mask in masks.items():row[g+'_n']=int((mask&chosen).sum())
   row['updated_candidate_rate_in_bin']=row['UPDATED_114_n']/total if total else np.nan
   for q in [2,4,5,6]:
    row[f'all456_Q{q}_n']=int((m['updated_Q'+str(q)]&chosen).sum())
    row[f'updated114_Q{q}_n']=int((m['updated_Q'+str(q)]&chosen&m.updated_114_flag).sum())
   coverage.append(row)
  for kind,mask in [('ZERO_MASS',x.eq(0)),('MISSING',x.isna())]:
   rr={'variable':col,'bin':'','row_kind':kind,'all456_n':int(mask.sum()),'structural_empty_bin':False,'not_additional_mutually_exclusive_quintile':True}
   for g,gm in masks.items():rr[g+'_n']=int((mask&gm).sum())
   coverage.append(rr)
 out('common_quantile_cutpoints.csv',cutrows);out('common_quantile_coverage.csv',coverage);out('village_common_quantile_assignments.csv',assign)
 # Qualities overlap: each flag is described, never interpreted as an ordered tier or summed sample.
 cross=[];quality=[]
 for q in range(1,8):
  col='updated_Q'+str(q)
  for r in m.to_dict('records'):
   cross.append({k:r[k] for k in ['village_id','district_name','village_name','updated_114_flag','observed_accident_count','fitted_conditional_mean','raw_residual','observed_to_fitted_ratio']}|{'Q_type':'Q'+str(q),'qualified':r[col],'background_repeated_reference_not_new_Outcome_observation':True})
  for status in [True,False]:
   a=m.loc[m.updated_114_flag & m[col].eq(status)]
   for var in ['observed_accident_count','fitted_conditional_mean','raw_residual','observed_to_fitted_ratio']:
    quality.append({'Q_type':'Q'+str(q),'qualified':status,'scope':'UPDATED114','variable':var,**summary(a[var]),'overlapping_qualifications':True})
 out('traffic_eligibility_outcome_crosswalk.csv',cross);out('traffic_quality_group_background.csv',quality)
 districts=[]
 for district,a in m.groupby('district_name',sort=True):
  b=a.loc[a.updated_114_flag]
  districts.append({'district_name':district,'city_fixed_villages':len(a),'original104':int(a.original_104_flag.sum()),'new10':int(a.new_10_flag.sum()),'updated114':len(b),
   'candidate_proportion':len(b)/len(a),'district_accidents':a.observed_accident_count.sum(),'candidate_accidents':b.observed_accident_count.sum(),
   'candidate_share_district_accidents':b.observed_accident_count.sum()/a.observed_accident_count.sum(),
   'candidate_injury_person_instances':b.injuries_observed_sum.sum(),'candidate_raw_residual_mean':b.raw_residual.mean(),
   'candidate_OFR_median':b.observed_to_fitted_ratio.median(),**{'candidate_Q'+str(q):int(b['updated_Q'+str(q)].sum()) for q in range(1,8)}})
 out('district_research_background_summary.csv',districts)
 # Full variable inventory summaries for notebook consumption; IDs/codes treated as categorical.
 nsum=[];csum=[]
 for col in m:
  if pd.api.types.is_numeric_dtype(m[col]) and not pd.api.types.is_bool_dtype(m[col]):nsum.append({'variable':col,**summary(m[col])})
  else:
   for value,count in m[col].value_counts(dropna=True).head(10).items():
    csum.append({'variable':col,'category':str(value),'N_valid':int(m[col].notna().sum()),'N_missing':int(m[col].isna().sum()),
     'count':count,'percentage_among_all_nonmissing':count/m[col].notna().sum()*100,'top10_not_percentage_denominator':True})
 out('numeric_variable_summary.csv',nsum);out('categorical_variable_summary.csv',csum)
 save(D/'evidence/descriptive_checkpoint.json',{'created':now(),'groups':{k:int(v.sum()) for k,v in masks.items()},'no_significance_tests':True,
  'candidate_burden':group_rows[3],'fixed_common_quintiles':len(qcols),'no_case_threshold_or_ranking':True})
 print(json.dumps(group_rows[3],ensure_ascii=False,default=lambda x:x.item()))

if __name__=='__main__':main()
