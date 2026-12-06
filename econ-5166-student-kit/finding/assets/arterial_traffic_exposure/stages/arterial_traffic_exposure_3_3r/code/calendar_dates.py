"""Official calendar metadata and all existing source endpoint dates; no traffic parsing."""
from common import *
from datetime import date,timedelta
import io
P=K/'data/temp/arterial_traffic_exposure_3_3'
def calendar_class(d,flag,note):
 if flag not in ['0','2']:return 'UNKNOWN'
 if flag=='0':return 'SPECIAL_WORKDAY' if d.weekday()>=5 or '補行上班' in note else 'REGULAR_WORKDAY'
 if note.strip() or d.weekday()<5:return 'PUBLIC_HOLIDAY'
 return 'SATURDAY_NONWORKDAY' if d.weekday()==5 else 'SUNDAY_NONWORKDAY'
def has_conflict(obj):
 if isinstance(obj,dict):return obj.get('weekday_matches') is False or any(has_conflict(v) for v in obj.values())
 if isinstance(obj,list):return any(has_conflict(v) for v in obj)
 return False
def main():
 assert not (D/'native_scope_date_profiles.csv').exists();cal={};meta=[]
 for src in read(D/'calendar_input_pins.json')['files']:
  p=K/src['path'];assert sha(p)==src['sha256'];body=p.read_bytes();encoding='utf-8-sig'
  try:text=body.decode(encoding)
  except UnicodeDecodeError:encoding='cp950';text=body.decode(encoding)
  rr=list(csv.DictReader(io.StringIO(text)));assert len(rr)==(366 if src['year']==2024 else 365)
  meta.append({'path':src['path'],'sha256':src['sha256'],'encoding':encoding,'rows':len(rr),'columns':list(rr[0]),'work_flag_definition':'0working /2nonworking per official dataset page'})
  for r in rr:
   d=date.fromisoformat(r['西元日期'][:4]+'-'+r['西元日期'][4:6]+'-'+r['西元日期'][6:]);assert d.year==src['year'] and d.isoformat() not in cal
   assert r['星期']=='一二三四五六日'[d.weekday()]
   cal[d.isoformat()]={'date':d.isoformat(),'weekday':d.weekday(),'weekday_name':d.strftime('%A'),'official_weekday':r['星期'],'official_nonwork_flag':r['是否放假'],'official_note':r['備註'],
    'daytype':calendar_class(d,r['是否放假'],r['備註']),'calendar_source_sha256':src['sha256'],'large_event_weather_construction':'UNKNOWN_NOT_COLLECTED','not_all_industry_or_school_schedule':True}
 assert len(cal)==731
 for ds,r in cal.items():
  d=date.fromisoformat(ds);r['adjacent_official_holiday']=any(cal.get((d+timedelta(days=k)).isoformat(),{}).get('daytype')=='PUBLIC_HOLIDAY' for k in [-1,1])
 out('official_calendar_daytype_731.csv',list(cal.values()));out('calendar_schema_review.csv',meta)
 obs=input_csv(P/'reviewed_case_traffic_observations.csv');profiles=[];stations={};issues=[]
 for r in obs.to_dict('records'):
  up=j(r['upstream_date']);down=j(r['downstream_date']);conflict=has_conflict(j(r['weekday_conflicts']))
  endpoints=[]
  for side,arr in [('upstream',up),('downstream',down)]:
   ee=[]
   for ds in arr:
    try:dt=date.fromisoformat(ds);known=ds in cal
    except (ValueError,TypeError):known=False
    cc=cal.get(ds,{'weekday':None,'weekday_name':None,'daytype':'UNKNOWN','adjacent_official_holiday':None})
    ee.append({'date':ds,'weekday':cc['weekday'],'daytype':cc['daytype'],'valid':known})
    key=(r[side+'_source_id'],ds)
    stations[key]={'canonical_native_source_id':r[side+'_source_id'],'source_workbook_SHA':r[side+'_source_SHA'],'site':r[side+'_site'],'approach':r[side+'_approach'],'date':ds,
     'computed_weekday':cc['weekday_name'],'computed_weekday_number':cc['weekday'],'government_daytype':cc['daytype'],'original_computed_weekday_field':r[side+'_weekday'],
     'original_conflict_metadata':j(r['weekday_conflicts']),'unresolved_source_date_weekday_conflict':conflict,'adjacent_official_holiday':cc['adjacent_official_holiday'],'weather_event_construction_risk':'UNKNOWN_NOT_COLLECTED','E0_original_not_invalidated':True}
   endpoints.append(ee)
  all_dates=up+down;single=len(up)==len(down)==1;valid=single and all(x['valid'] for a in endpoints for x in a)
  own=abs((date.fromisoformat(up[0])-date.fromisoformat(down[0])).days) if valid else None
  profiles.append({'village_id':r['village_id'],'observation_id':r['observation_id'],'upstream_dates':up,'downstream_dates':down,'upstream_profile':endpoints[0],'downstream_profile':endpoints[1],
    'single_unique_original_endpoint_dates':single,'all_dates_valid_known':valid,'unresolved_date_conflict':conflict,'own_up_down_span_days':own,
    'own_cross_month':valid and up[0][:7]!=down[0][:7],'own_cross_quarter':valid and (int(up[0][5:7])-1)//3!=(int(down[0][5:7])-1)//3,
    'same_date_not_synchronous':valid and up[0]==down[0],'known_abnormal_traffic_condition':'UNKNOWN_NOT_COLLECTED','original_weekday_conflicts':j(r['weekday_conflicts'])})
  if not single or not valid or conflict:issues.append({'village_id':r['village_id'],'observation_id':r['observation_id'],'multi_date_alignment_unresolved':not single,'unknown_date_or_daytype':not valid,'unresolved_weekday_conflict':conflict,'new_W_D_gate':'FAIL_OR_NA','E0_not_retroactively_rejected':True,'source_conflict':j(r['weekday_conflicts'])})
 out('native_scope_date_profiles.csv',profiles);out('station_date_validation_registry.csv',list(stations.values()))
 out('unresolved_date_semantics_registry.csv',issues,fields=['village_id','observation_id','multi_date_alignment_unresolved','unknown_date_or_daytype','unresolved_weekday_conflict','new_W_D_gate','E0_not_retroactively_rejected','source_conflict'])
 checkpoint('CP02',['official_calendar_daytype_731.csv','calendar_schema_review.csv','native_scope_date_profiles.csv','station_date_validation_registry.csv','calendar_input_pins.json'],'Official twoCSV pinned and dates/daytypes/conflicts preserved','Build all samecontext combinations; reproduce originalE0')
 print('CP02',len(stations),'source-date rows',len(profiles),'village-observations; date-conflict rows',sum(x['unresolved_date_conflict'] for x in profiles))
if __name__=='__main__':main()

