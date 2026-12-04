"""Only allowed finite arithmetic for category-A labelled native activity."""
from ater2_common import *
def main():
 assert not (OUT/'corridor_observation_proxy_comparison.csv').exists()
 qq=rows(OUT/'directional_traffic_qualification.csv');ff=rows(OUT/'segment_reconstruction_feasibility.csv');out=[]
 for r in ff:
  if r['category']!='A':continue
  pp=[q for q in qq if q['metric']==r['metric'] and q['corridor']==r['corridor'] and q['calendar_year']==r['calendar_year'] and q['window']==r['window'] and q['travel_direction']==r['travel_direction'] and q['corridor_endpoint_comparable']=='True' and q['value']!='']
  assert len({q['station_code'] for q in pp})==len(pp)
  mean=sum(float(q['value']) for q in pp)/len(pp)
  out.append(dict(segment_id=r['segment_id'],version=r['version'],corridor=r['corridor'],calendar_year=r['calendar_year'],window=r['window'],direction=r['travel_direction'],metric=r['metric'],unit=r['unit'],corridor_source_ids=[q['id'] for q in pp],corridor_source_values=[float(q['value']) for q in pp],corridor_source_date_labels=[j(q['dates']) for q in pp],corridor_compatible_native_observation_mean=mean,adjacent_endpoint_observation_mean=float(r['adjacent_observation_mean']),adjacent_mean_minus_corridor_mean=float(r['adjacent_observation_mean'])-mean,upstream_value=float(r['upstream_value']),downstream_value=float(r['downstream_value']),downstream_minus_upstream=float(r['downstream_minus_upstream']),upstream_outlet_downstream_inlet_difference=None,outlet_inlet_NA_reason='Selected general-through-small counts are not complete outlet/inlet totals. Exit action subtotal completeness/exit-lane allocation and side-branch additions unresolved; no substitute0 or conservation.',assumption='Finite arithmetic only; sources may be on different dates. Three station-labelled strata are equal-weighted, not length- or exposure-weighted. Neither mean is measured segment flow.'))
 table('corridor_observation_proxy_comparison.csv',out)
 print('Allowed native arithmetic rows',len(out))
if __name__=='__main__':main()
