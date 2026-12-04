"""Evaluate common source obstacle gate without dropping road-specific failures."""
from ater2c_common import *
def main(batch):
 rr=[read(p) for p in sorted((OUT/'evidence/reviews').glob('*.json'))];tasks=[r for r in read(OUT/'selected_corridors.json') if r['batch']==batch];results=[]
 for task in tasks:
  reviewed=[r for r in rr if task['corridor'] in r['corridors']];evidence=[r for r in reviewed if any(c['numeric'] is not None for c in r['native'])];results.append(dict(corridor=task['corridor'],reviewed_station_years=len(reviewed),has_labelled_native_numeric_evidence=bool(evidence),unresolved_if_no_evidence='No native labelled quarter values under current schema; metadata-only cannot imply zero' if not evidence else None))
 fraction=sum(not x['has_labelled_native_numeric_evidence'] for x in results)/len(results);proceed=fraction<.75
 save(f'batch_{batch}_checkpoint.json',dict(completed=now(),task_evidence=results,common_obstacle_fraction=fraction,proceed_to_next=proceed,station_year_cost=len(read(OUT/'station_year_review_ledger.json')),qualification_is_not_geographic_or_full_flow_acceptance=True,selection_unchanged=True));log('batch_'+batch,'CONTINUE_FIXED_SEQUENCE' if proceed else 'STOP_COMMON_OBSTACLE',results);print(read(OUT/f'batch_{batch}_checkpoint.json'))
if __name__=='__main__':main(__import__('sys').argv[1])
