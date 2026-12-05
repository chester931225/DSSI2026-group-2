"""Correct this audit's draft wording from saved metadata; never alter old results."""
from common import *
import collections,io

def replace_table(name,rows):
 p=O/name
 evidence=O/'evidence/draft_metadata'
 evidence.mkdir(exist_ok=True)
 old=evidence/name
 assert not old.exists()
 old.write_bytes(p.read_bytes())
 p.unlink() # Only this new audit's named draft, preserved above; no source mutation.
 table(name,rows)

def main():
 assert not (O/'evidence/metadata_clarification.json').exists()
 rr=[r for r in source(C/'restriction_and_mode_validation.csv') if '敦化北路' in r['original_path_id']]
 small=[r for r in rr if r['metric']==SMALL]
 assert len(small)==128 and not any(yes(r['prohibited']) or yes(r['uncertain']) for r in small)
 alerts=small+[r for r in rr if r['metric']==MOTO and (yes(r['prohibited']) or yes(r['uncertain']))]
 replace_table('dunhua_north_existing_mode_barriers.csv',alerts)
 opts=localrows(O/'targeted_reinforcement_options.csv')
 for r in opts:
  if r['option_id']=='C_DUNHUA_SMALL':
   r['proposal_status']='SAVED_SCOPE_AND_PARALLEL_PATH_GAP_BEFORE_NEW_RAW_REVIEW'
   r['research_problem']='Disambiguate saved source-direction scope and parallel common-core candidates; prior narrative mode explanation is not supported for small cars by this saved validation table'
   r['saved_topology_evidence']=json.dumps({'small_versioned_rows':128,'small_prohibited_or_uncertain':0,'motorcycle_prohibited_rows':30},ensure_ascii=False)
   r['limitations']='Saved small-car failures are source/scope (24), parallel/disjoint candidates (16), nonadjacency (8) Urban rows. Existing report narrative mentions vehicle restrictions but these saved small-car mode rows do not establish that explanation. No old qualification changed; no new path or source review.'
  if r['option_id']=='C_Q6':r['research_problem']='Seek source-distinct compatible comparators beyond the existing three-road scoped peer pattern; do not change Q6'
 replace_table('targeted_reinforcement_options.csv',opts)
 matrix=localrows(O/'reinforcement_decision_matrix.csv')
 for r in matrix:
  if r['strategy']=='C':r['existing_evidence']='Missing-year exact-source absence, alternate Renai endpoints, Dunhua saved scope/parallel-path failures and exact-date multicut metadata; saved small-car mode flags do not prove the prior narrative restriction explanation'
 replace_table('reinforcement_decision_matrix.csv',matrix)
 log=load(O/'processing_attempt_log.json')
 log.extend([{'stage':'target_options','event':'Missing required explanatory argument after three metadata outputs; corrected call and verified existing draft CSV bytes before continuing. No original sources, routes or qualifications recalculated.'},
 {'stage':'metadata_clarification','event':'Saved Dunhua mode table has no small-car prohibited/uncertain rows (128 checked), while 30 motorcycle rows are prohibited. Replaced unsupported draft small-car restriction wording with saved source/parallel-path failures; old reports and qualifications remain unchanged. Original draft files retained.'},
 {'stage':'metadata_clarification','event':'Q6 scoped roads are three, not two; corrected this audit draft wording only.'}])
 (O/'processing_attempt_log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 save('evidence/metadata_clarification.json',{'small_rows':128,'small_flagged':0,'motorcycle_prohibited':30,'original_qualifications_changed':False,'old_reports_changed':False,'drafts_retained':'evidence/draft_metadata/'})
 print('Metadata clarified; prior qualifications unchanged')
if __name__=='__main__':main()
