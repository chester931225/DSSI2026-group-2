"""Existing source S0 events -> isolated date-village sufficient statistics.
No changes to original data, GIS, classifications or model definitions.
"""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from unit65b_control import *
DEST=ROOT/'data/processed/unit65b_inference'
EVENT='data/processed/taipei_crashes_2024_2025_standardized.csv'
SPATIAL='data/processed/taipei_crash_spatial_assignment_2024_2025.csv'
PINS={EVENT:'b2ac0704068319b74f9aef2a28ad810d0cef473894a2a5cd23976f3fa7d2c252',SPATIAL:'2abcb5a69c8998c2f8b40c975404b93d629fd725899f74afc991f349d9201ba5'}

def prepare():
    if (A/'temporal_layer_validation.json').exists():return
    for p,h in PINS.items():assert sha(ROOT/p)==h,p
    cols=['record_id','source_year','accident_date','date_valid','hour','time_valid','injured_count','injured_count_structural_valid','intersection','intersection_valid','rear_end','rear_end_valid','pedestrian_collision','pedestrian_collision_valid']
    e=pd.read_csv(ROOT/EVENT,dtype=str,usecols=cols,na_values=['__MISSING__']);s=pd.read_csv(ROOT/SPATIAL,dtype=str,usecols=['record_id','source_year','eligible_s0','village_id_s0'])
    assert not e.duplicated(['record_id','source_year']).any() and not s.duplicated(['record_id','source_year']).any()
    all_dates=pd.to_datetime(e.accident_date,errors='coerce');source_date_counts=e.loc[all_dates.notna()].groupby('accident_date').size()
    e=e.merge(s,on=['record_id','source_year'],validate='one_to_one');e=e[e.eligible_s0.eq('True')].copy();e['village_id']=e.village_id_s0
    dates=pd.to_datetime(e.accident_date,errors='coerce');assert dates.notna().all() and e.date_valid.eq('True').all() and len(e)==44212
    assert e.groupby('source_year').size().to_dict()=={'2024':21920,'2025':22292}
    pooled=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',dtype={'village_id':str,'population_district_code':str})
    calendar=pd.date_range('2024-01-01','2025-12-31',freq='D');dstr=calendar.strftime('%Y-%m-%d');ids=pooled.village_id.tolist();missing=set(dstr)-set(source_date_counts.index)
    assert not missing,('Source absence cannot be filled with zero',missing)
    e['accident_count']=1
    injury=pd.to_numeric(e.injured_count,errors='coerce');injok=e.injured_count_structural_valid.eq('True')
    e['injuries_observed_sum']=injury.where(injok,0);e['injuries_valid_accident_count']=injok.astype(int)
    for stem in ['intersection','rear_end','pedestrian_collision']:
        valid=e[stem+'_valid'].eq('True');e[stem+'_denominator']=valid.astype(int);e[stem+'_numerator']=(e[stem].eq('True')&valid).astype(int)
    hour=pd.to_numeric(e.hour,errors='coerce');timeok=e.time_valid.eq('True')&hour.notna()
    tc=np.select([hour.between(6,8),hour.between(9,16),hour.between(17,18),hour.between(19,21)],[0,1,2,3],default=4)
    for j in range(5):e[f'T5_{j}_count']=((tc==j)&timeok).astype(int)
    e['T5_n']=timeok.astype(int)
    counts=['accident_count','injuries_observed_sum','injuries_valid_accident_count',*[f'{stem}_{part}' for stem in ['intersection','rear_end','pedestrian_collision'] for part in ['numerator','denominator']],*[f'T5_{j}_count' for j in range(5)],'T5_n']
    index=pd.MultiIndex.from_product([dstr,ids],names=['date','village_id'])
    daily=e.groupby(['accident_date','village_id'])[counts].sum().reindex(index,fill_value=0).astype('int64').reset_index()
    daily['source_calendar_day_observed']=True
    DEST.mkdir(parents=True,exist_ok=True);p=DEST/'taipei_daily_village_sufficient_statistics.csv';daily.to_csv(p,index=False)
    saved=pd.read_csv(p,dtype={'village_id':str});assert len(saved)==731*456 and not saved.duplicated(['date','village_id']).any()
    checks=[];p0=pooled.set_index('village_id').reindex(ids)
    aggregate=saved.groupby('village_id')[counts].sum().reindex(ids)
    for c in counts:
        oldc='observed_accident_count' if c=='accident_count' else c
        good=np.array_equal(aggregate[c].to_numpy(),p0[oldc].to_numpy());assert good,c;checks.append({'column':c,'source_pooled_column':oldc,'exact':good,'sum':int(saved[c].sum())})
    assert saved[[f'T5_{j}_count' for j in range(5)]].sum(1).eq(saved.T5_n).all()
    city=saved.groupby('date')[counts].sum().reset_index();city['weekday']=pd.to_datetime(city.date).dt.dayofweek;city['month']=pd.to_datetime(city.date).dt.month;city['year']=pd.to_datetime(city.date).dt.year
    city.to_csv(DEST/'taipei_daily_city_sufficient_statistics.csv',index=False)
    # Exact annual recovery, not only pooled totals.
    annual=pd.read_csv(ROOT/'data/processed/association/taipei_association_annual.csv',dtype={'village_id':str});saved['year']=pd.to_datetime(saved.date).dt.year
    for yr in [2024,2025]:
        a=annual[annual.year.eq(yr)].set_index('village_id').reindex(ids);z=saved[saved.year.eq(yr)].groupby('village_id')[counts].sum().reindex(ids)
        for c in counts:assert np.array_equal(z[c].to_numpy(),a['observed_accident_count' if c=='accident_count' else c].to_numpy()),(yr,c)
    meta={'sources':PINS,'date_village_path':p.relative_to(ROOT).as_posix(),'date_village_SHA':sha(p),'date_village_shape':list(daily.shape),'city_path':(DEST/'taipei_daily_city_sufficient_statistics.csv').relative_to(ROOT).as_posix(),'city_SHA':sha(DEST/'taipei_daily_city_sufficient_statistics.csv'),'calendar_days':731,'source_dates_missing':sorted(missing),'S0_count':len(e),'date_missing_S0':int(dates.isna().sum()),'city_min_daily_S0':int(city.accident_count.min()),'source_reporting_completeness_claim':False,'zero_policy':'Each calendar day has actual source records; unobserved village-day combinations are count0 within this source, not assurance of full real-world reporting','T5':'06–09/09–17/17–19/19–22/22–06; not commuting purpose','known_injury_sum_not_independent_people':True,'original_model_fits':0,'checks':checks,'annual_recovery_exact':True}
    write(A/'temporal_layer_validation.json',meta);csv('temporal_data_readiness.csv',[{'item':k,'value':v} for k,v in meta.items() if k not in ['checks','sources']]);print('Temporal layer',daily.shape,'days731; exact pooled/annual recovery')
if __name__=='__main__':prepare()
