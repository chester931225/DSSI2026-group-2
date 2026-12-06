"""Read fixed S0 events after protocol freeze; retain original membership and values."""
from common import *
from collections import Counter

def main():
 assert (D/'evidence/CP02.json').exists() and not (D/'evidence/CP03.json').exists()
 verify_pins(D)
 tpath=K/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv'
 lineage=load(tpath);assert len(lineage)==44212 and not lineage.duplicated(['record_id','source_year']).any()
 seven=lineage.loc[lineage.village_id.isin(IDS)].copy()
 assert seven.groupby('village_id').size().to_dict()==EXPECTED_COUNTS and len(seven)==755
 keys=set(seven.record_id)
 cols=['record_id','source_year','source_file_sha256','source_row_number','party_sequence','first_party_vehicle_code',
       'accident_date','hour','minute','injured_count','injured_count_structural_valid','intersection','intersection_valid',
       'accident_position_code','road_shape_code','first_party_action_code','candidate_event_key_duplicate_flag',
       'time_address_key_duplicate_flag','raw_record_duplicate_flag']
 parts=[]
 for df in pd.read_csv(K/'data/processed/taipei_crashes_2024_2025_standardized.csv',usecols=cols,keep_default_na=False,na_values=['__MISSING__'],chunksize=10000):
  parts.append(df.loc[df.record_id.isin(keys)].copy())
 source=pd.concat(parts,ignore_index=True);assert len(source)==755 and source.record_id.is_unique
 ccols=['record_id','source_year','source_row_number','point_valid','point_easting_3826_m','point_northing_3826_m',
        'eligible_s0','village_id_s0','fixed_geometry_status','fixed_within_candidate_ids','fixed_covered_by_candidate_ids']
 parts=[]
 for df in pd.read_csv(K/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv',usecols=ccols,keep_default_na=False,na_values=['__MISSING__'],dtype={'village_id_s0':str},chunksize=10000):
  parts.append(df.loc[df.record_id.isin(keys)].copy())
 coords=pd.concat(parts,ignore_index=True);assert len(coords)==755 and coords.record_id.is_unique
 events=seven.merge(source,on=['record_id','source_year','accident_date','hour'],validate='one_to_one')
 events=events.merge(coords,on=['record_id','source_year','source_row_number'],validate='one_to_one')
 assert (events.village_id==events.village_id_s0).all() and events.eligible_s0.all()
 assert events.party_sequence.eq(1).all()
 events['event_key']=events.record_id
 events['event_key_qualification']='ORIGINAL_OPERATIONAL_FIRST_PARTY_RECORD_NOT_OFFICIAL_EVENT_ID'
 events['coordinate_qualification']='UNIT2_2_SAVED_WORKING_PROJECTION_DATUM_UNCERTIFIED'
 events['accident_direction_qualification']='DIRECTION_UNKNOWN'
 events['privacy']='HOLD_EVENT_LEVEL'
 master=load(S32/'village_master_456.csv');background=master.loc[master.village_id.isin(IDS)].copy()
 case=read(T/'arterial_traffic_exposure_3_4ra/student_case_acceptance_record.json')['accepted_cases']
 casedf=pd.DataFrame([dict(village_id=x['village_id'],case_role=x['role']) for x in case])
 background=background.merge(casedf,on='village_id',validate='one_to_one')
 events=events.merge(background[['village_id','district_name','village_name','case_role']],on='village_id',validate='many_to_one')
 table(D/'micro_accident_event_registry.csv',events)
 table(D/'accident_coordinate_quality_registry.csv',events[['event_key','village_id','point_valid','point_easting_3826_m','point_northing_3826_m','fixed_geometry_status','coordinate_qualification','privacy']])
 keyaudit=[];rawaudit=[]
 schema=read(K/'data/processed/taipei_crashes_2024_2025_standardized_schema.json')
 for year in [2024,2025]:
  sub=events.loc[events.source_year.eq(year)].set_index('source_row_number')
  path=K/next(p for p in schema['source_inputs'] if p.endswith('.csv') and str(year-1911) in p)
  rawcounts=Counter();start=0;selected=0
  for chunk in pd.read_csv(path,usecols=['當事人序號','車種'],dtype=str,keep_default_na=False,chunksize=15000):
   for seq,n in chunk['當事人序號'].value_counts().items():rawcounts[seq]+=int(n)
   ix=[i for i in sub.index if start<i<=start+len(chunk)]
   for i in ix:
    r=chunk.iloc[int(i)-start-1];saved=sub.loc[i]
    assert r['當事人序號'].strip()=='1'
    expected_code='' if pd.isna(saved.first_party_vehicle_code) else str(saved.first_party_vehicle_code).strip()
    assert r['車種'].strip()==expected_code
    assert saved.source_file_sha256==sha(path);selected+=1
   start+=len(chunk)
  assert selected==len(sub)
  rawaudit.append(dict(source_year=year,source_file=path.relative_to(K).as_posix(),raw_party_rows=start,
    raw_first_party_rows=rawcounts.get('1',0),raw_other_party_rows=start-rawcounts.get('1',0),
    official_event_ID_available=False,seven_first_party_rows_exactly_linked=selected,
    additional_parties_certifiably_linked=None,linkage_qualification='NO_OFFICIAL_ID_OR_PRIOR_CERTIFIED_ALL_PARTY_LINK',
    reason='Source year + source SHA + source row links each original first party; unrelated party rows cannot be assigned by time/coordinates. 2025 local file is first-party only.',
    counts_do_not_imply_unique_official_events=True))
  keyaudit.append(dict(source_year=year,events=len(sub),unique_original_record_ids=sub.record_id.nunique(),
    duplicate_record_ids=int(sub.record_id.duplicated().sum()),existing_composite_duplicate_flags=int(sub.candidate_event_key_duplicate_flag.eq(True).sum()),
    existing_time_address_duplicate_flags=int(sub.time_address_key_duplicate_flag.eq(True).sum()),
    official_event_ID=False,deduplication_applied=False,original_membership_changed=False))
 table(D/'accident_event_key_audit.csv',keyaudit);table(D/'accident_person_event_linkage_audit.csv',rawaudit)
 # Exact time windows derive from actual hour/minute, preserving original T5 and calendar date.
 times=events[['event_key','village_id','source_year','accident_date','hour','minute','time_class','date_type','location_class']].copy()
 minute=times.hour*60+times.minute
 times['exact_AM_07_09']=minute.ge(420)&minute.lt(540);times['exact_PM_17_19']=minute.ge(1020)&minute.lt(1140)
 assert times.hour.between(0,23).all() and times.minute.between(0,59).all()
 times['weekday']=pd.to_datetime(times.accident_date).dt.dayofweek
 cal=load(T/'arterial_traffic_exposure_3_3r/official_calendar_daytype_731.csv')[['date','daytype']]
 times=times.merge(cal.rename(columns={'date':'accident_date'}),on='accident_date',validate='many_to_one')
 assert times.daytype.notna().all()
 table(D/'accident_exact_time_window_registry.csv',times)
 proto=read(D/'ATER_4_Vehicle_Semantics_Protocol.json')
 codes=read(K/'data/processed/taipei_crashes_2024_2025_standardized_schema.json')['reference_codebooks']['vehicle']['labels']
 vr=[]
 for _,r in events.iterrows():
  code=str(r.first_party_vehicle_code).strip();known=code in codes
  small=code in proto['civilian_small_codes'] if known else None
  mc=code in proto['ordinary_motorcycle_codes'] if known else None
  vr.append(dict(event_key=r.event_key,village_id=r.village_id,source_year=r.source_year,first_party_vehicle_code=code,
   official_label=codes.get(code),first_party_civilian_small=small,first_party_ordinary_motorcycle=mc,
   any_civilian_small=True if small is True else None,any_ordinary_motorcycle=True if mc is True else None,
   both_small_and_ordinary_motorcycle=None,all_party_linkage='INCOMPLETE_NO_CERTIFIED_KEY',
   any_involvement_semantics='TRUE is first-party-implied lower bound; otherwise UNKNOWN; no FALSE from absent parties',
   native_traffic_vehicle_equivalence='PARTIAL',first_party_is_fault_party=False,privacy='HOLD_EVENT_LEVEL'))
 table(D/'accident_event_vehicle_registry.csv',vr)
 table(D/'accident_direction_qualification_registry.csv',events[['event_key','village_id','source_year','first_party_action_code','accident_direction_qualification']].assign(reason='Generic action code is not cardinal travel direction; no compass heading field in either local raw schema'))
 rec=[]
 for _,r in background.iterrows():
  e=events.loc[events.village_id.eq(r.village_id)];valid=e.injured_count_structural_valid.eq(True)
  total=e.loc[valid,'injured_count'].sum()
  assert len(e)==int(r.observed_accident_count) and int(valid.sum())==int(r.injuries_valid_accident_count)
  assert abs(total-float(r.injuries_observed_sum))<1e-9
  for year in [2024,2025]:assert e.source_year.eq(year).sum()==int(r[f'accidents_{year}'])
  rec.append(dict(village_id=r.village_id,village_name=r.village_name,case_role=r.case_role,
    original_accidents=int(r.observed_accident_count),constructed_operational_events=len(e),
    injuries_observed_sum=total,injuries_valid_accident_count=int(valid.sum()),
    usable_saved_working_coordinates=int(e.point_valid.eq(True).sum()),reliable_coordinates_certified=None,
    official_unique_event_certification=False,status='PASS_ORIGINAL_OPERATIONAL_BACKGROUND'))
 table(D/'village_accident_reconciliation.csv',rec);table(D/'case_accident_background_registry.csv',background)
 cp(D,3,[D/'micro_accident_event_registry.csv',D/'village_accident_reconciliation.csv',D/'accident_event_key_audit.csv',D/'accident_person_event_linkage_audit.csv'],'Build accepted role-specific saved road/intersection candidate units')
 print('CP03:',len(events),'unchanged operational events; injury and year backgrounds reconciled')
if __name__=='__main__':main()
