"""Independent source-record Counter audit of saved daily cells. No preparation replay."""
import sys,csv,datetime
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from unit65b_control import A,read,sha,write

def main():
    layer=read(A/'temporal_layer_validation.json')
    for p,h in layer['sources'].items():assert sha(ROOT/p)==h
    with (ROOT/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv').open(encoding='utf-8-sig',newline='') as f:
        assign={(r['record_id'],r['source_year']):r['village_id_s0'] for r in csv.DictReader(f) if r['eligible_s0']=='True'}
    sums=defaultdict(lambda:np.zeros(15,dtype=np.int64));dates=set();events=0
    with (ROOT/'data/processed/taipei_crashes_2024_2025_standardized.csv').open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            dates.add(r['accident_date']);vid=assign.get((r['record_id'],r['source_year']))
            if vid is None:continue
            v=sums[(r['accident_date'],vid)];events+=1;v[0]+=1
            if r['injured_count_structural_valid']=='True':v[1]+=int(float(r['injured_count']));v[2]+=1
            for stem,ni,di in [('intersection',3,4),('rear_end',5,6),('pedestrian_collision',7,8)]:
                if r[stem+'_valid']=='True':v[di]+=1;v[ni]+=int(r[stem]=='True')
            if r['time_valid']=='True':
                h=int(float(r['hour']));j=0 if 6<=h<9 else 1 if 9<=h<17 else 2 if 17<=h<19 else 3 if 19<=h<22 else 4;v[9+j]+=1;v[14]+=1
    cols=[r['column'] for r in layer['checks']];checked=0
    with (ROOT/layer['date_village_path']).open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            target=sums.get((r['date'],r['village_id']),np.zeros(15,dtype=np.int64));saved=np.array([int(r[c]) for c in cols]);assert np.array_equal(target,saved),(r['date'],r['village_id']);checked+=1
    calendar={str(datetime.date(2024,1,1)+datetime.timedelta(days=k)) for k in range(731)};assert not calendar-dates;assert checked==333336 and events==44212
    write(A/'temporal_source_independent_verification.json',{'passed':True,'method':'csv.DictReader + source-ID mapping + per-record Counter and direct hour inequalities; no producer preparation helper','date_village_rows_checked':checked,'count_cells_checked':checked*15,'S0_source_events':events,'source_calendar_dates_verified':731,'source_absence_not_zero':True,'model_fits':0,'preparation_replay':0,'writes_existing_data':False})
    print('Independent source-to-daily cells:',checked*15,'match')
if __name__=='__main__':main()
