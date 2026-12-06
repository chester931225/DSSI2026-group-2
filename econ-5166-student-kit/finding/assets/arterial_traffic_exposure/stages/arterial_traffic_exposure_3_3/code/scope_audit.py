"""Expose every source-scope gate and signed direction without changing eligibility."""
from common import *
def main():
 assert not (D/'scope_threshold_qualification.csv').exists()
 sc=load('pair_traffic_scope_eligibility.csv');p=load('all_candidate_village_pairs_6441.csv').set_index('pair_id');r=[]
 for s,h in THRESH.items():
  for z in sc.to_dict('records'):
   pp=p.loc[z['pair_id']];env=pp.D_env<=h['env'] and pp.D_max<=h['max'];length=z['minimum_effective_m']>=h['length'];ratio_ok=pd.notna(z['traffic_ratio']) and z['traffic_ratio']>=h['traffic_ratio']
   r.append({'scenario':s,'scope_id':z['scope_id'],'pair_id':z['pair_id'],'original_Q6_scope':z['original_Q6_scope'],
      'environment_pass':env,'both_range_lengths_pass':length,'traffic_ratio_pass':ratio_ok,
      'B_scope_pass':env and length and ratio_ok and z['Q6_source_qualified'],
      'C1_scope_pass':length and z['shared_type']=='C1_EXACT_SHARED_PROXY' and pp.D_road_max>=h['road_gap'],
      'signed_a_minus_b':z['a_minus_b'],'traffic_difference_direction':'A_GREATER' if z['a_minus_b']>0 else ('B_GREATER' if z['a_minus_b']<0 else 'EQUAL'),
      'road':z['road_family'],'year':z['year'],'direction':z['direction'],'metric':z['metric'],'window':z['window'],'ordered_endpoint_dates':z['ordered_endpoint_dates'],
      'unadjusted_claim':'Only original nonmissing unadjusted_count_proxy; this gate does not grant it','accident_used_in_B_C_gate':False})
 out('scope_threshold_qualification.csv',r)
 print('All scope-specific gates retained',len(r))
if __name__=='__main__':main()

