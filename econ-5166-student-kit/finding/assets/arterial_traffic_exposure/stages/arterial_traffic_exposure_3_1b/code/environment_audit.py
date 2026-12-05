"""Equal-village descriptive census comparisons; no inferential tests or models."""
from common import *
import numpy as np,bisect,collections

def summarize(values):
 a=np.asarray(values,dtype=float);a=a[np.isfinite(a)];n=len(a)
 if not n:return {'N':0,**{k:math.nan for k in ['Mean','Median','SD','Min','Max','P10','P25','P75','P90']}}
 return {'N':n,'Mean':float(a.mean()),'Median':float(np.median(a)),'SD':float(a.std(ddof=1)) if n>1 else math.nan,'Min':float(a.min()),'Max':float(a.max()),**{f'P{p}':float(np.quantile(a,p/100,method='linear')) for p in [10,25,75,90]}}
def main():
 assert not (O/'evidence/environment_complete.json').exists()
 m=source(P/'village_traffic_eligibility_456.csv');b1={r['village_id']:r for r in source(K/'data/processed/taipei_dataset_b1_pooled.csv')};b3={r['village_id']:r for r in source(K/'data/processed/taipei_dataset_b3.csv')};top={r['village_id']:r for r in source(K/'data/processed/chapter6_association/taipei_topology_supplementary_layer.csv')}
 assert len(m)==len(b1)==len(b3)==len(top)==456 and len({r['village_id'] for r in m})==456
 output=[]
 for r in m:
  v=r['village_id'];pop,road,t=b1[v],b3[v],top[v]
  z=dict(r,original_104=yes(r['original_104']),group='ORIGINAL104' if yes(r['original_104']) else 'REMAINING352')
  z.update(RD=num(road['osm_road_density']),MR=num(road['osm_major_road_ratio']),JF=num(t['osm_junction_nodes_per_road_km']),population_density=num(pop['population_density']),elderly_ratio=num(pop['elderly_ratio']),area_km2=num(road['fixed_village_area_km2']),road_length_km=num(road['osm_road_length_km']),major_road_length_km=num(road['osm_major_road_length_km']),compatible_road_length_km=num(t['compatible_road_length_km']),ordinary_junction_nodes=num(t['J_VB1']))
  assert math.isclose(z['MR'],num(r['original_MR']),abs_tol=1e-15)
  assert yes(r['original_Base6_positive'])==(z['major_road_length_km']>0)
  for actual,expected in [(z['RD'],z['road_length_km']/z['area_km2']),(z['MR'],z['major_road_length_km']/z['road_length_km']),(z['JF'],z['ordinary_junction_nodes']/z['compatible_road_length_km'])]:assert math.isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-12)
  output.append(z)
 assert sum(r['original_104'] for r in output)==104 and sum(yes(r['original_Base6_positive']) for r in output)==218
 table('environment_whitelist_456.csv',output)
 groups={'ALL456':output,'ORIGINAL104':[r for r in output if r['original_104']],'REMAINING352':[r for r in output if not r['original_104']]}
 stats=[];smd=[];qs=[];bins=[];gap=[];cuts={};statsmap={}
 for f,(label,unit) in FEATURES.items():
  for name,rr in groups.items():
   ss=summarize([r[f] for r in rr]);statsmap[f,name]=ss
   stats.append({'feature':f,'label':label,'unit':unit,'group':name,'total_villages':len(rr),'missing':len(rr)-ss['N'],**ss,'weight':'ONE_PER_VILLAGE','SD_ddof':1,'quantile_method':'linear(full sort/interpolation)','formal_p_CI':''})
  for first,second,role in [('ORIGINAL104','REMAINING352','PRIMARY_NONOVERLAPPING_GROUPS'),('ORIGINAL104','ALL456','SECONDARY_OVERLAPPING_REFERENCE'),('REMAINING352','ALL456','SECONDARY_OVERLAPPING_REFERENCE')]:
   a,b=statsmap[f,first],statsmap[f,second];den=math.sqrt((a['SD']**2+b['SD']**2)/2);smd.append({'feature':f,'label':label,'first_group':first,'second_group':second,'role':role,'N_first':a['N'],'N_second':b['N'],'mean_first':a['Mean'],'mean_second':b['Mean'],'SD_first':a['SD'],'SD_second':b['SD'],'mean_difference_first_minus_second':a['Mean']-b['Mean'],'standardizer':den,'SMD':(a['Mean']-b['Mean'])/den if den>0 else math.nan,'NA_reason':'' if den>0 else 'Zero/nonfinite pooled groupSD; no arbitrary0 assignment','significance_test_or_balancing_claim':False})
  finite=[r[f] for r in output if math.isfinite(r[f])];cc=[float(x) for x in np.quantile(finite,[.2,.4,.6,.8],method='linear')];cuts[f]=cc
  assigned={r['village_id']:bisect.bisect_left(cc,r[f])+1 if math.isfinite(r[f]) else None for r in output}
  for r in output:bins.append({'village_id':r['village_id'],'original_104':r['original_104'],'feature':f,'value':r[f],'common_full456_bin':assigned[r['village_id']],'is_zero':r[f]==0,'missing':not math.isfinite(r[f])})
  for i in range(1,6):
   rr=[r for r in output if assigned[r['village_id']]==i];n=len(rr);nc=sum(r['original_104'] for r in rr);lo=cc[i-2] if i>1 else None;hi=cc[i-1] if i<5 else None
   qs.append({'feature':f,'label':label,'row_kind':'QUINTILE','bin':i,'lower_exclusive':lo,'upper_inclusive':hi,'lower_unbounded':i==1,'upper_unbounded':i==5,'all456_n':n,'candidate104_n':nc,'remaining352_n':n-nc,'candidate_rate_in_bin':nc/n if n else math.nan,'candidate_share_of104':nc/104,'population_share_of456':n/456,'relative_representation_vs104of456':(nc/n)/(104/456) if n else math.nan,'zero_values_in_bin':sum(r[f]==0 for r in rr),'structural_empty_repeated_cut':lo is not None and hi is not None and lo==hi,'cutpoints':cc,'ties_policy':'Lowest bin with x<=cut; equal values never split; retain empty bins'})
  for kind,rr in [('ZERO_MASS',[r for r in output if r[f]==0]),('MISSING',[r for r in output if not math.isfinite(r[f])])]:
   n=len(rr);nc=sum(r['original_104'] for r in rr);qs.append({'feature':f,'label':label,'row_kind':kind,'bin':'','all456_n':n,'candidate104_n':nc,'remaining352_n':n-nc,'candidate_rate_in_bin':nc/n if n else math.nan,'candidate_share_of104':nc/104,'population_share_of456':n/456,'relative_representation_vs104of456':(nc/n)/(104/456) if n else math.nan,'zero_values_in_bin':n if kind=='ZERO_MASS' else 0,'structural_empty_repeated_cut':False,'cutpoints':cc,'ties_policy':'ZERO_MASS overlaps finite bins; do not sum as sixth disjoint group'})
  allstat,cs=statsmap[f,'ALL456'],statsmap[f,'ORIGINAL104'];below=[r for r in output if math.isfinite(r[f]) and r[f]<cs['Min']];above=[r for r in output if math.isfinite(r[f]) and r[f]>cs['Max']]
  empty=[r['bin'] for r in qs if r['feature']==f and r['row_kind']=='QUINTILE' and r['all456_n']>0 and r['candidate104_n']==0]
  gap.append({'feature':f,'label':label,'unit':unit,'all_min':allstat['Min'],'candidate_min':cs['Min'],'candidate_max':cs['Max'],'all_max':allstat['Max'],
   'remaining_villages_below_candidate_min':len(below),'remaining_villages_above_candidate_max':len(above),'below_candidate_range_ids':[r['village_id'] for r in below],'above_candidate_range_ids':[r['village_id'] for r in above],'population_nonempty_bins_without_candidates':empty,
   'primary_SMD':next(x['SMD'] for x in smd if x['feature']==f and x['role'].startswith('PRIMARY')),'entire_population_has_missing':allstat['N']<456,'candidate_has_missing':cs['N']<104,
   'interpretation':'Missing observed environment range, not causal selection bias estimate or a new qualification threshold; ties/zero/structural-empty bins separate'})
 table('village_environment_distribution_comparison.csv',stats);table('village_environment_SMD.csv',smd);table('village_environment_quantile_coverage.csv',qs);table('village_environment_bin_assignments.csv',bins);save('full456_quantile_cutpoints.json',{'created':NOW,'cuts':cuts,'assignment':'bisect_left(cuts,x)+1; equality in lower bin','empty_duplicate_bins_retained':True})
 table('environmental_coverage_gap_registry.csv',gap)
 district=[]
 for d in sorted({r['district_name'] for r in output}):
  rr=[r for r in output if r['district_name']==d];cc=[r for r in rr if r['original_104']];lengths=[num(r['updated_positive_geometry_m']) for r in cc];n=len(rr);nc=len(cc)
  z={'district_name':d,'priority_review_district':d in PRIORITY,'all_villages':n,'candidate_villages':nc,'remaining_villages':n-nc,'candidate_fraction_within_district':nc/n,'district_share_of104':nc/104,'district_share_of456':n/456,'candidate_share_to_population_share':(nc/104)/(n/456),
   'candidate_effective_length_sum_m':sum(lengths),'candidate_effective_length_median_m':float(np.median(lengths)) if lengths else math.nan,'candidate_effective_length_min_m':min(lengths) if lengths else math.nan,'candidate_effective_length_max_m':max(lengths) if lengths else math.nan,'candidate_length_interpretation':'Sum of per-village physical line unions; not independent route length, city monitored length or traffic amount'}
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:z[q+'_candidate104']=sum(yes(r[q]) for r in cc);z[q+'_all_district_villages']=sum(yes(r[q]) for r in rr)
  district.append(z)
 table('district_coverage_audit.csv',district)
 top3=sorted(district,key=lambda r:(-r['candidate_villages'],r['district_name']))[:3];priority=[r for r in district if r['priority_review_district']]
 save('evidence/environment_complete.json',{'created':NOW,'villages':456,'original104':104,'remaining352':352,'features':len(FEATURES),'districts':12,'top3_candidate_districts':[r['district_name'] for r in top3],
  'top3_candidate_count':sum(r['candidate_villages'] for r in top3),'top3_all_count':sum(r['all_villages'] for r in top3),'six_priority_candidates':sum(r['candidate_villages'] for r in priority),'six_priority_all_villages':sum(r['all_villages'] for r in priority),'tests_models':0})
 print(load(O/'evidence/environment_complete.json'))

if __name__=='__main__':main()
