"""Exact original calendar/T5/location sufficient statistics, isolated new version."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from chapter7_batch2_control import *
from scipy.linalg import qr

SOURCES=['data/processed/chapter7_focused_analysis/chapter7_focused_pooled.csv','data/processed/chapter7_focused_analysis/chapter7_focused_annual.csv','data/processed/taipei_crashes_2024_2025_standardized.csv','data/processed/taipei_crash_spatial_assignment_2024_2025.csv','data/processed/unit65b_inference/taipei_daily_village_sufficient_statistics.csv']
def load(rel,**kwargs):
 e=read(A/'protected_previous_artifacts.json')['files'][rel];assert sha(ROOT/rel)==e['sha256'];return pd.read_csv(ROOT/rel,**kwargs)
def matrix(d,ju=False):
 names=['Intercept',*CORE,'junction_frequency_JU' if ju else 'junction_frequency','log_fixed_area'];x=[np.ones(len(d)),*[d[c].to_numpy(float)/SCALES[c] for c in CORE],d[names[-2]].to_numpy(float),np.log(d.fixed_area_km2.to_numpy(float))]
 for c in sorted(d.population_district_code.unique())[1:]:names.append('district_'+c);x.append(d.population_district_code.eq(c).to_numpy(float))
 return np.array(x).T,names
def save(name,d,key):
 p=D/name;assert not p.exists();d.to_csv(p,index=False,float_format='%.17g',compression={'method':'gzip','mtime':0} if name.endswith('.gz') else None);q=pd.read_csv(p,dtype={'village_id':str,'population_district_code':str,'source_year':str,'period':str,'record_id':str},float_precision='round_trip');assert q.shape==d.shape and not q.duplicated(key).any();return {'path':p.relative_to(ROOT).as_posix(),'rows':len(q),'columns':list(q.columns),'key':key,'sha256':sha(p)}
def prepare():
 if (A/'chapter7_temporal_data_validation.json').exists():return
 p=load(SOURCES[0],dtype={'village_id':str,'population_district_code':str,'period':str},float_precision='round_trip');annual=load(SOURCES[1],dtype={'village_id':str,'population_district_code':str,'period':str},float_precision='round_trip')
 e=load(SOURCES[2],usecols=['record_id','source_year','hour','accident_date','time_valid','intersection','intersection_valid','weekend','weekend_valid'],dtype=str);sp=load(SOURCES[3],usecols=['record_id','source_year','eligible_s0','village_id_s0'],dtype=str);e=e.merge(sp,on=['record_id','source_year'],validate='one_to_one');e=e[e.eligible_s0.eq('True')].copy();assert len(e)==44212 and e.time_valid.eq('True').all()
 h=e.hour.astype(int);e['time_class']=np.select([(h>=6)&(h<9),(h>=9)&(h<17),(h>=17)&(h<19),(h>=19)&(h<22)],TIMES[:4],default='T5');e['location_class']=np.where(e.intersection_valid.eq('True'),np.where(e.intersection.eq('True'),'I','O'),'U');e['village_id']=e.village_id_s0;e['year']=e.source_year.astype(int);dates=pd.to_datetime(e.accident_date);e['date_type']=np.where(dates.dt.dayofweek>=5,'WE','WD');assert np.array_equal(e.date_type.eq('WE'),e.weekend.eq('True')) and e.weekend_valid.eq('True').all()
 cal=pd.DataFrame({'date':pd.date_range('2024-01-01','2025-12-31')});cal['year']=cal.date.dt.year;cal['date_type']=np.where(cal.date.dt.dayofweek>=5,'WE','WD');cal['date']=cal.date.dt.strftime('%Y-%m-%d');assert len(cal)==731 and sum(cal.date_type=='WD')==523 and sum(cal.date_type=='WE')==208
 calendar=[]
 for period,ee,cc in [('pooled',e,cal),('2024',e[e.year==2024],cal[cal.year==2024]),('2025',e[e.year==2025],cal[cal.year==2025])]:
  for typ in ['all','WD','WE']:
   es=ee if typ=='all' else ee[ee.date_type==typ];cs=cc if typ=='all' else cc[cc.date_type==typ];calendar.append(dict(period=period,date_type=typ,calendar_days=len(cs),N=len(es),days_with_source_records=es.accident_date.nunique()))
 assert sum(e.date_type=='WD')==34488 and sum(e.date_type=='WE')==9724
 csv('chapter7_calendar_day_contract.csv',calendar)
 e['N']=1;countcols=['N']
 for t in TIMES:
  e[t]=(e.time_class==t).astype(int);countcols.append(t)
 for typ in ['WD','WE']:e[typ]=(e.date_type==typ).astype(int);countcols.append(typ)
 for t in TIMES:
  for loc in ['I','O','U']:
   name=t+'-'+loc;e[name]=((e.time_class==t)&(e.location_class==loc)).astype(int);countcols.append(name)
 daily=e.groupby(['accident_date','village_id'])[countcols].sum();index=pd.MultiIndex.from_product([cal.date,p.village_id],names=['date','village_id']);daily=daily.reindex(index,fill_value=0).reset_index();daily=daily.merge(cal,on='date',validate='many_to_one');daily['V']=daily[JOINT].sum(axis=1);daily['I']=daily[[t+'-I' for t in TIMES]].sum(axis=1);daily['O']=daily[[t+'-O' for t in TIMES]].sum(axis=1);daily['U']=daily[[t+'-U' for t in TIMES]].sum(axis=1)
 assert len(daily)==333336 and np.array_equal(daily[TIMES].sum(1),daily.N) and np.array_equal(daily.V+daily.U,daily.N)
 original=load(SOURCES[4],dtype={'village_id':str,'date':str}).set_index(['date','village_id']).reindex(index)
 for new,oldcol in [('N','accident_count'),('V','intersection_denominator'),('I','intersection_numerator'),*[(t,f'T5_{j}_count') for j,t in enumerate(TIMES)]]:assert np.array_equal(daily[new],original[oldcol]),(new,oldcol)
 ck('P03','Original T5 boundaries/calendar day andWD2 verified; all44212 time valid,523weekday34488/208weekend9724')
 def frame(base,dd):
  sums=dd.groupby('village_id')[[*countcols[1:],'V','I','O','U']].sum();out=base.merge(sums,on='village_id',validate='one_to_one');assert np.array_equal(out[TIMES].sum(1),out.observed_accident_count) and np.array_equal(out.V,out.location_valid_count) and np.array_equal(out.I,out.intersection_count) and np.array_equal(out.O,out.nonintersection_count) and np.array_equal(out.U,out.location_unknown_count)
  return out
 pooled=frame(p,daily);years=[]
 for yr in [2024,2025]:years.append(frame(annual[annual.year==yr],daily[daily.year==yr]))
 yearly=pd.concat(years,ignore_index=True);rows=[]
 for period,dd in [('pooled',pooled),('2024',yearly[yearly.year==2024]),('2025',yearly[yearly.year==2025])]:
  for t in TIMES:
   for r in dd.to_dict('records'):rows.append(dict(period=period,village_id=r['village_id'],time_class=t,T5_count=r[t],TL10_time_margin=r[t+'-I']+r[t+'-O'],difference_unknown_position=r[t+'-U'],I=r[t+'-I'],O=r[t+'-O'],identity_exact=r[t]==r[t+'-I']+r[t+'-O']+r[t+'-U']))
 csv('chapter7_temporal_location_denominator_audit.csv',rows)
 csv('chapter7_temporal_outcome_reconciliation.csv',[dict(period=per,category=c,total=int(dd[c].sum()),mean=float(dd[c].mean()),median=float(dd[c].median()),zero_N=int(sum(dd[c]==0)),N=len(dd)) for per,dd in [('pooled',pooled),('2024',yearly[yearly.year==2024]),('2025',yearly[yearly.year==2025])] for c in [*TIMES,'WD','WE',*JOINT,'U']])
 ck('P04','TL10 44197 and fullT5 44212 reconciled;15unknown differences retained by village/year/time; no collision filter')
 mapping=e[['record_id','source_year','village_id','accident_date','hour','time_class','location_class','date_type']].copy();files=[save('chapter7_temporal_joint_pooled.csv',pooled,['village_id']),save('chapter7_temporal_joint_annual.csv',yearly,['village_id','year']),save('chapter7_daily_temporal_joint.csv.gz',daily,['date','village_id']),save('chapter7_event_temporal_joint_mapping.csv',mapping,['record_id','source_year'])]
 write(A/'chapter7_temporal_data_validation.json',{'files':files,'sources':{s:sha(ROOT/s) for s in SOURCES},'calendar':calendar,'all_S0_time_valid':True,'unknown_position_total':15,'T5_total':44212,'TL10_total':44197,'source_keys_unique':True,'daily333336_verified_to_original8_count_columns':True,'midnight':'22–06 uses original accident calendar date; no day shifting','weekend':'Saturday/Sunday only; not national/public holidays','no_original_data_overwritten':True});ck('P05','New daily333336 completeTL10 sufficient statistics and44212 event mapping saved; no bootstrap')
 diagnostics(pooled,yearly)

def diagnostics(p,a):
 rows=[];design=[];district=[]
 for period,d in [('pooled',p),('2024',a[a.year==2024]),('2025',a[a.year==2025])]:
  for ju in [False,True]:
   X,names=matrix(d,ju);q=X.shape[1];Q,R=qr(X,mode='economic');hat=(Q*Q).sum(1);vf=np.diag(np.linalg.solve(np.corrcoef(X[:,1:],rowvar=False),np.eye(q-1)));design.append(dict(period=period,JU=ju,N=len(d),q=q,rank=np.linalg.matrix_rank(X),condition_reporting=np.linalg.cond(X),max_continuous_VIF=max(vf[:7]),max_leverage=hat.max(),high_leverage_N=int(sum(hat>2*q/len(d))),FE_reference=sorted(d.population_district_code.unique())[0]))
   for c in [*TIMES,'WD','WE',*JOINT]:
    y=d[c].to_numpy();pos=y>0;rank=np.linalg.matrix_rank(X[pos]);ds=d.groupby('population_district_code')[c].sum();allzero=int(sum(ds==0));gate=rank==q and sum(pos)>=2*q and allzero==0
    z=d.loc[pos,['osm_road_density','osm_major_road_ratio','junction_frequency']];r=dict(period=period,JU=ju,category=c,N=len(y),total=int(y.sum()),zero_N=int(sum(~pos)),zero_fraction=np.mean(~pos),positive_N=int(sum(pos)),mean=y.mean(),median=np.median(y),P25=np.quantile(y,.25),P75=np.quantile(y,.75),minimum=y.min(),maximum=y.max(),q=q,rank_X=np.linalg.matrix_rank(X),positive_rank=rank,allzero_districts=allzero,positive_N_at_least_2q=sum(pos)>=2*q,data_gate=gate,finite_solution_support='Positive-y full rank sufficient certificate; actual curvature still required')
    for name in z:r[name+'_positive_min']=z[name].min();r[name+'_positive_max']=z[name].max()
    rows.append(r)
    if not ju:
     for code,total in ds.items():district.append(dict(period=period,category=c,district_code=code,total=int(total),all_zero=total==0))
 csv('chapter7_temporal_joint_sparsity_diagnostics.csv',rows);csv('chapter7_temporal_joint_design_diagnostics.csv',design);csv('chapter7_temporal_joint_district_counts.csv',district)
 full=all(r['data_gate'] for r in rows);assert full,'Full gates failed; freeze authorized fallback decision before any fit'
 write(A/'chapter7_batch2_support_qualification.json',{'full_T5_TL10_gate_pass':full,'retain_full_categories':True,'reduction_not_needed':True,'preregistered_fallback':'Only if full pre-fit gates fail: (T1+T3),T2,(T4+T5), then sixjoint; if bothfail stopjoint; never outcome-selected after fit','operational_gate':'rankX=q; rankX[y>0]=q; positiveN>=2q; no allzeroFE district; not inference sufficient','single_class_q':19,'T5_blocks':5,'T5_parameters':95,'WD2_blocks':2,'WD2_parameters':38,'TL10_blocks':10,'TL10_parameters':190,'independent_villages':456,'stacked4560_not_independent_sample':True,'frozen_support131_11_preserved':True,'formal_inference':False});ck('P06','FullT5/WD2/TL10 pooled and annual, J/JU data/finite-solution gates pass; no category reduction, zeros retained')

if __name__=='__main__':prepare()
