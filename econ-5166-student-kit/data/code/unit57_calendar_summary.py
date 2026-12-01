"""Aggregate calendar vs observed-date metadata; event intermediate stays local."""
from pathlib import Path
import sys
import numpy as np,pandas as pd
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'finding'))
import unit57_control as g
def run():
 reg=g.read(g.OUT/'candidate_feature_registry.json');p=R/reg['events_file'];assert g.sha(p)==reg['events_sha256'];e=pd.read_csv(p,dtype={'village_id':str});ids=pd.read_csv(R/reg['prepared_file'],dtype={'village_id':str,'period':str});ids=ids[ids.period.eq('Pooled')].village_id.tolist();rows=[]
 for period,start,end in [('Pooled','2024-01-01','2025-12-31'),('2024','2024-01-01','2024-12-31'),('2025','2025-01-01','2025-12-31')]:
  dates=pd.date_range(start,end);wd=(dates.dayofweek<5).sum();we=len(dates)-wd;ev=e if period=='Pooled' else e[e.source_year.eq(int(period))]
  for vid in ids:
   x=ev[ev.village_id.eq(vid)];week=x.weekend.astype('string').str.lower().eq('true');n=len(x);nw=int(week.sum());rows.append(dict(period=period,village_id=vid,observed_accidents=n,observed_accident_dates=x.accident_date.nunique(),weekday_observed_dates=x.loc[~week,'accident_date'].nunique(),weekend_observed_dates=x.loc[week,'accident_date'].nunique(),calendar_days=len(dates),weekday_calendar_days=wd,weekend_calendar_days=we,weekday_accidents=n-nw,weekend_accidents=nw,weekend_accident_share=nw/n if n else np.nan,weekday_accidents_per_calendar_day=(n-nw)/wd,weekend_accidents_per_calendar_day=nw/we))
 out=R/'data/processed/unit57_calendar_observation_summary.csv';pd.DataFrame(rows).to_csv(out,index=False,encoding='utf8',lineterminator='\n');g.write(out.with_suffix('.schema.json'),{'key':['period','village_id'],'rows':len(rows),'columns':list(rows[0]),'source_local_dependency':reg['events_file'],'source_sha256':reg['events_sha256'],'definition':'calendar days=full fixed observation window; observed dates=distinct recorded accident dates; weekend share vs accidents/calendar-day vs conditional hourly curve are distinct','no_exposure_or_purpose_inference':True});g.save('calendar_summary_binding.json',{'file':out.relative_to(R).as_posix(),'sha256':g.sha(out),'schema_sha256':g.sha(out.with_suffix('.schema.json'))});print('Calendar summary1368 rows; event-level data remains ignored')
if __name__=='__main__':run()
