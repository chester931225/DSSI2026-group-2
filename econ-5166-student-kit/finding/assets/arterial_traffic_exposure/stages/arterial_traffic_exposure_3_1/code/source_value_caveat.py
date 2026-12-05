"""Keep frozen numeric-native eligibility; expose uncertain unadjusted-count semantics."""
from control import *
from qualify_segments import j,yes
from decimal import Decimal
import csv,collections

def update(name,rr):
 p=OUT/name
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rr for k in r)));w.writeheader()
  for r in rr:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in r.items()})
def main():
 assert not (OUT/'evidence/source_value_caveat_complete.json').exists()
 native=rows(OUT/'updated_directional_proxy_qualification.csv');bad=set();flags=[]
 for n in native:
  values=j(n['source_values']);nonint=[]
  for i,v in enumerate(values):
   try:
    d=Decimal(str(v))
    if d!=d.to_integral_value():nonint.append(i)
   except Exception:pass
  questionable=bool(nonint);n['unadjusted_integer_count_qualification']='UNRESOLVED_NONINTEGER_ORIGINAL_VALUES' if questionable else 'NO_NONINTEGER_VALUES_FOUND; NOT_UNIQUE_TRIPS_OR_FIELD_TRUTH'
  n['source_value_interpretation']='Source-preserved numeric field; original integer raw-count meaning unresolved' if questionable else 'Source-labelled native action value; no unique-trip claim'
  if questionable:
   bad.add(n['canonical_source_id']);flags.append({'canonical_source_id':n['canonical_source_id'],'source_sha256':n['source_sha256'],'source_file':n['source_file'],'source_cells':n['source_cells'],'original_values':values,'noninteger_cell_indexes':nonint,'window':n['window'],'status':'UNRESOLVED_UNADJUSTED_COUNT_SEMANTICS','native_numeric_gate_unchanged':True,'not_assumed':'No integer rounding, no reverse engineering or assumed coefficient, no PCU relabelling'})
 update('updated_directional_proxy_qualification.csv',native);table('noninteger_native_source_review.csv',flags,['canonical_source_id','source_sha256','source_file','source_cells','original_values','noninteger_cell_indexes','window','status','native_numeric_gate_unchanged','not_assumed'])
 # Pin and retain already-parsed metadata text only, not additional original XLSX reads.
 prior={r['replay_relative_path'].removeprefix('econ-5166-student-kit/'):r for r in rows(ROOT/'data/temp/ater_2d_1b_artifact_inventory/artifact_inventory.csv')}
 p=C/'evidence/workbooks/114_EI022.json';key=p.relative_to(ROOT).as_posix();expected=prior[key]['sha256'];assert sha(p)==expected
 parsed=load(p);notes={cell:c['value'] for cell,c in parsed['sheets']['基本']['cells'].items() if cell in ['B1','B2','B6','B24','B25','B26','B27']}
 save('evidence/noninteger_source_metadata_review.json',{'created':NOW,'relative_path':key,'sha256':expected,'bytes':p.stat().st_size,'used_fields':['source_sha256','basic text B1/B2/B6/B24:B27 only'],'source_sha256':parsed['source_sha256'],'basic_notes':notes,'finding':'Source notes do not directly define the fractional motorcycle values. Their generation/adjustment remains unresolved; do not assume coefficient. No new raw workbook or station-year reviewed.'})
 obs=rows(OUT/'evidence/eligible_segment_observations.csv');affected=set()
 for o in obs:
  flag=bool({o['upstream_source_id'],o['downstream_source_id']}&bad);o['requires_noninteger_source_review']=flag;o['native_value_semantics']='SOURCE_PRESERVED_NUMERIC_VALUE; UNADJUSTED_COUNT_UNRESOLVED' if flag else 'SOURCE_LABELLED_ACTION_VALUE'
  if flag:affected.add(o['observation_id'])
 update('evidence/eligible_segment_observations.csv',obs)
 matrix=rows(OUT/'segment_year_vehicle_window_eligibility.csv')
 for r in matrix:r['requires_noninteger_source_review']=r['observation_id'] in affected
 update('segment_year_vehicle_window_eligibility.csv',matrix)
 long=rows(OUT/'village_segment_traffic_activity_long.csv')
 for r in long:r['requires_noninteger_source_review']=r['observation_id'] in affected
 update('village_segment_traffic_activity_long.csv',long)
 agg=rows(OUT/'village_traffic_activity_proxy.csv')
 for r in agg:
  flag=bool(set(j(r['observation_ids']))&affected);r['requires_noninteger_source_review']=flag;r['unadjusted_count_proxy']='' if flag else r['village_stratum_proxy'];r['unadjusted_count_NA_reason']='Original fractional numeric fields have unresolved count-adjustment meaning' if flag else ''
 update('village_traffic_activity_proxy.csv',agg)
 evidence=rows(OUT/'evidence/village_comparison_eligibility_evidence.csv');master=rows(OUT/'village_traffic_eligibility_456.csv');sensitivity=[]
 for r in master:
  v=r['village_id'];good=[o for o in long if o['village_id']==v and o['version']=='Urban_surface_candidate' and float(o['effective_length_m'])>0 and not o['observation_id'] in affected]
  q={'Q1':bool(good)}
  for t in ['Q2','Q3','Q4']:q[t]=any(e['village_id']==v and e['version']=='Urban_surface_candidate' and e['Q_type']==t and not set(j(e['observation_ids']))&affected for e in evidence)
  r['noninteger_source_review_affects_any_native_observation']=any(o['village_id']==v and o['observation_id'] in affected for o in long)
  for t,b in q.items():r[t+'_excluding_noninteger_source_observations']=b
  sensitivity.append({'village_id':v,'district_name':r['district_name'],'village_name':r['village_name'],'original_104':r['original_104'],**q,'noninteger_review_affects_any_observation':r['noninteger_source_review_affects_any_native_observation'],'policy':'Diagnostic exclusion of specifically unresolved fractional source fields only; frozen native numeric gate and historical qualifications unchanged'})
 update('village_traffic_eligibility_456.csv',master);update('village_traffic_eligibility_original_104.csv',[r for r in master if yes(r['original_104'])]);table('village_unadjusted_count_eligibility_sensitivity.csv',sensitivity)
 summary={u:{q:sum(yes(r[q]) for r in sensitivity if u=='ALL456' or yes(r['original_104'])) for q in ['Q1','Q2','Q3','Q4']} for u in ['ALL456','ORIGINAL104']}
 save('evidence/source_value_caveat_complete.json',{'created':NOW,'noninteger_source_ids':len(bad),'noninteger_source_cells':sum(len(f['noninteger_cell_indexes']) for f in flags),'affected_versioned_observations':len(affected),'affected_proxy_groups':sum(yes(r['requires_noninteger_source_review']) for r in agg),'sensitivity_excluding_flagged_observations':summary,'frozen_protocol_and_native_thresholds_unchanged':True})
 p=OUT/'unresolved_issue_registry.csv';rr=rows(p);rr.append({'issue_id':'FRACTIONAL_SOURCE_VALUES','status':'UNRESOLVED','evidence_or_constraint':'114EI022 A motorcycle original15min fields include fractional values; no direct adjustment definition in reviewed metadata','handling':'Retain frozen numeric native qualification, prominently mark fields not confirmed unadjusted integer counts; explicit count-use proxyNA and exclusion diagnostic; no rounding/conversion','resolved_by_more_complex_model':False});update(p.name,rr)
 p=OUT/'processing_attempt_log.json';log=load(p);log.append({'time':NOW,'phase':'independent_verification','finding':'Decimal exact-sum test detected original fractional values in114EI022 A motorcycle; tiny1e-13 binary/decimal sum differences separately recorded. Retain original values; no source/coefficient/threshold modification. Added semantic warning, count-useNA and exclusion diagnostic before final seal.'});p.write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(load(OUT/'evidence/source_value_caveat_complete.json'))

if __name__=='__main__':main()
