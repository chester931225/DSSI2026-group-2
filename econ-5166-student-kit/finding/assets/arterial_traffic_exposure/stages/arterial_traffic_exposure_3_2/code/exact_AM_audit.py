"""Use already saved, documented A1 07-09 counts, independently checked by T24 cells."""
from common import *
from describe import summary
import re,shutil,math

EXPECTED={'taipei_dataset_a_pooled.csv':'081c7dd42c94e16a5684f27edaebd310a9c556bae7460783dd87fde8d26ea46a',
 'taipei_dataset_a_annual.csv':'4e264176c970263777eb4c564f427e1f839a45b31552a37bc4bdbfbed6b09422',
 'unit57_village_feature_counts.csv':'f6d03c19cd1379e81eb6365d003c50fa5ec875c44d251137b5a727480e6b538a'}

def main():
 assert not (D/'evidence/exact_AM_source_audit.json').exists()
 cols=['specification','village_id','observed_accident_count','morning_peak_numerator','morning_peak_denominator','morning_peak_missing_count']
 paths=[K/'data/processed'/n for n in EXPECTED]
 paths += [K/'data/processed'/n for n in ['taipei_dataset_a_pooled_schema.json','taipei_dataset_a_annual_schema.json','unit57_village_feature_counts.schema.json']]
 pins=[]
 for p in paths:
  h=sha(p)
  if p.name in EXPECTED:assert h==EXPECTED[p.name]
  columns=cols+(['year'] if p.name=='taipei_dataset_a_annual.csv' else []) if p.name.startswith('taipei_dataset_a_') and p.suffix=='.csv' else ['period','village_id','T24_n','T24_7_count','T24_8_count','observed_accident_count'] if p.suffix=='.csv' else []
  pins.append({'path':p.relative_to(K).as_posix(),'sha256':h,'bytes':p.stat().st_size,'columns':columns,'existing_expected_sha256':EXPECTED.get(p.name,''),
   'expected_source':'Existing PROJECT Data Artifacts verified SHA; source metadata separately pinned','purpose':'Reuse original07-09 A1 aggregate; independent07h+08h counts check, no raw event parsing or new classification'})
 save(D/'source_input_pins_exact_AM_addendum.json',{'created':now(),'original_Protocol_sha256':sha(D/'ATER_3_2_Integration_Protocol.json'),
  'reason':'Broader saved source metadata audit found originalA1 explicit07-09 counts after initial T5-only availability diagnosis. Original Protocol already permits qualified existing exactAM; no new outcome/model choice or qualification change.',
  'first_access':'This addendum is frozen before reading these saved count columns','files':pins,'original_pins_not_overwritten':True})
 raw=[]
 for name in ['taipei_dataset_a_pooled.csv','taipei_dataset_a_annual.csv']:
  a=pd.read_csv(K/'data/processed'/name,usecols=cols+(['year'] if 'annual' in name else []),dtype={'village_id':str},keep_default_na=False,na_values=['__MISSING__'],float_precision='round_trip')
  a=a.loc[a.specification.eq('S0')].copy();a['period']='pooled' if 'pooled' in name else a.year.astype(str)
  assert len(a)==(456 if 'pooled' in name else 912)
  raw.append(a)
 counts=pd.concat(raw,ignore_index=True)
 hourly=pd.read_csv(K/'data/processed/unit57_village_feature_counts.csv',usecols=pins[2]['columns'],dtype={'village_id':str,'period':str})
 hourly['period']=hourly.period.str.lower();assert len(hourly)==1368 and not hourly.duplicated(['village_id','period']).any()
 check=counts.merge(hourly,on=['village_id','period'],validate='one_to_one',suffixes=('_A1','_T24'));assert len(check)==1368
 assert (check.morning_peak_numerator==check.T24_7_count+check.T24_8_count).all()
 assert (check.observed_accident_count_A1==check.observed_accident_count_T24).all()
 assert check.morning_peak_missing_count.eq(0).all() and (check.morning_peak_denominator==check.observed_accident_count_A1).all()
 check['time_definition']='07:00 inclusive to09:00 exclusive; documented originalA1; independent hour7+hour8 source counts'
 check['no_new_event_classification']=True
 out('village_exact_AM_accident_background.csv',check)
 history=D/'evidence/pre_AM_audit';history.mkdir(parents=True,exist_ok=True);changes=[]
 def revise(n,a):
  p=D/n;dest=history/n;assert p.exists() and not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True)
  old=sha(p);shutil.copyfile(p,dest);a.to_csv(p,index=False,encoding='utf-8-sig',lineterminator='\n')
  changes.append({'file':n,'initial_sha256':old,'preserved':dest.relative_to(D).as_posix(),'final_sha256':sha(p)})
 pooled=counts.loc[counts.period.eq('pooled')].set_index('village_id')
 for name in ['village_master_456.csv','village_master_updated_114.csv','village_master_original_104.csv','village_master_new_10.csv','village_master_non_candidate_342.csv']:
  a=pd.read_csv(D/name,dtype={'village_id':str,'district_id':str},float_precision='round_trip')
  a['exact_AM_07_09_accidents']=a.village_id.map(pooled.morning_peak_numerator)
  a['AM_exact_window_status']='CONFIRMED_EXISTING_A1_07_09; NOT_T1_06_09'
  revise(name,a)
 annual=pd.read_csv(D/'village_year_accident_background.csv',dtype={'village_id':str},float_precision='round_trip')
 lookup={(r.village_id,int(r.year)):r.morning_peak_numerator for r in counts.loc[counts.period.ne('pooled')].itertuples()}
 annual['exact_AM_07_09_accidents']=[lookup[r.village_id,r.year] for r in annual.itertuples()]
 annual['AM_exact_window_status']='CONFIRMED_EXISTING_A1_07_09; NOT_T1_06_09';revise('village_year_accident_background.csv',annual)
 comp=pd.read_csv(D/'traffic_accident_comparability_registry.csv');mask=comp.traffic_time_window.eq('07-09')
 comp.loc[mask,'temporal_status']='LIMITED_TEMPORAL_COMPARABILITY'
 comp.loc[mask,'accident_time']='OriginalA1 exact07-09 annual/pooled count available; T1 remains06-09; specified-day endpoint observations not synchronized with annual incidents'
 comp['exact_clock_window_accident_aggregate_available']=True;revise('traffic_accident_comparability_registry.csv',comp)
 issue=pd.read_csv(D/'unresolved_issue_registry.csv');mask=issue.issue_id.eq('AM')
 issue.loc[mask,'status']='PARTIAL';issue.loc[mask,'finding']='OriginalA1 documented07-09 aggregate confirmed by existingT24hour7+8 for1368village-periods; T1 remains06-09'
 issue.loc[mask,'handling']='Clock-window label comparable, but annual/specified-day spatial/vehicle/direction mismatch remains; no2/3 scaling or accident rate'
 revise('unresolved_issue_registry.csv',issue)
 ready=pd.read_csv(D/'ater_3_3_input_readiness_registry.csv');mask=ready.component.eq('ExactAM07-09 incidents')
 ready.loc[mask,'status']='PARTIAL';ready.loc[mask,'evidence']='OriginalA1 exact07-09 aggregate available;1368village-period cross-check'
 ready.loc[mask,'remaining_need']='Same clock window is not same date/location/mode/direction exposure; road context remains later authorized task'
 revise('ater_3_3_input_readiness_registry.csv',ready)
 m=load_master();stats=pd.read_csv(D/'numeric_variable_summary.csv');mask=stats.variable.eq('exact_AM_07_09_accidents')
 for k,v in summary(m.exact_AM_07_09_accidents).items():stats.loc[mask,k]=v
 revise('numeric_variable_summary.csv',stats)
 cat=pd.read_csv(D/'categorical_variable_summary.csv');mask=cat.variable.eq('AM_exact_window_status')
 cat.loc[mask,'category']='CONFIRMED_EXISTING_A1_07_09; NOT_T1_06_09';revise('categorical_variable_summary.csv',cat)
 dic=pd.read_csv(D/'integration_data_dictionary.csv');mask=dic.column.eq('exact_AM_07_09_accidents')
 dic.loc[mask,'nonmissing']=dic.loc[mask,'rows'];dic.loc[mask,'missing']=0
 dic.loc[mask,'unit_and_scope']='Existing originalA1 S0 village07-09 accident events;1368periods independently verified byT24hour7+8; not T1 or road exposure'
 revise('integration_data_dictionary.csv',dic)
 out('exact_AM_group_comparison.csv',[{'group':g,'N_villages':int(mask.sum()),'exact_07_09_accidents':int(m.loc[mask].exact_AM_07_09_accidents.sum()),
  'city_exact_07_09_accidents':int(m.exact_AM_07_09_accidents.sum()),'share_city_exact_AM':m.loc[mask].exact_AM_07_09_accidents.sum()/m.exact_AM_07_09_accidents.sum(),
  'T1_06_09_accidents':int(m.loc[mask].T1.sum()),'same_dates_locations_or_vehicle_denominator':False} for g,mask in group_masks(m).items()])
 inventory=pd.read_csv(D/'source_data_inventory.csv');revise('source_data_inventory.csv',pd.concat([inventory,pd.DataFrame(pins)],ignore_index=True))
 save(D/'evidence/exact_AM_source_audit.json',{'created':now(),'status':'PASS','qualified_saved_A1_village_periods':1368,
  'independent_T24_hour7_plus_hour8_mismatches':0,'pooled_exact_AM_accidents':int(m.exact_AM_07_09_accidents.sum()),
  'T1_06_09_unchanged':7406,'sources_added':len(pins),'original_Protocol_and_pins_not_changed':True,'initial_tables_preserved':changes,
  'no_primaryOutcome_model_Q_or_candidate_change':True,'no_raw_event_or_GIS_processing':True})
 print(read(D/'evidence/exact_AM_source_audit.json')['pooled_exact_AM_accidents'],'existing exactAM incidents confirmed')

if __name__=='__main__':main()
