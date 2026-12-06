from common import *
def main():
 assert not (D/'evidence/scope_gate_verification.json').exists()
 ss={r['scope_id']:r for r in rows(D/'pair_traffic_scope_eligibility.csv')};pp={r['pair_id']:r for r in rows(D/'all_candidate_village_pairs_6441.csv')};n=0
 for r in rows(D/'scope_threshold_qualification.csv'):
  s=ss[r['scope_id']];p=pp[s['pair_id']];h=THRESH[r['scenario']]
  env=float(p['D_env'])<=h['env'] and float(p['D_max'])<=h['max'];le=min(float(s['a_effective_m']),float(s['b_effective_m']))>=h['length']
  assert (r['B_scope_pass']=='True')==(env and le and s['Q6_source_qualified']=='True' and float(s['traffic_ratio'] or 'nan')>=h['traffic_ratio'])
  assert (r['C1_scope_pass']=='True')==(le and s['shared_type']=='C1_EXACT_SHARED_PROXY' and float(p['D_road_max'])>=h['road_gap'])
  assert float(r['signed_a_minus_b'])==float(s['a_minus_b']) and r['accident_used_in_B_C_gate']=='False';n+=1
 assert n==3*len(ss)
 save(D/'evidence/scope_gate_verification.json',{'status':'PASS','created':now(),'checked_scope_scenario_rows':n,'no_changed_qualifications':True})
 print('scope gates PASS',n)
if __name__=='__main__':main()
