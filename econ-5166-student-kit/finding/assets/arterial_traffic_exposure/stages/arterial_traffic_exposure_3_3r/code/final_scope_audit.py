"""Final non-destructive supplement: new A display, all D quintiles and raw calendar check."""
from common import *
from datetime import date
import io
P=K/'data/temp/arterial_traffic_exposure_3_3'
def main():
 assert not (D/'evidence/final_scope_verification.json').exists();protected_check()
 a=load('type_A_revised_direct_context_registry.csv');pairs=input_csv(P/'all_candidate_village_pairs_6441.csv').set_index('pair_id');mem=input_csv(P/'case_threshold_membership_registry.csv')
 strict=set(mem.loc[mem.scenario.eq('STRICT')&mem.A,'pair_id']);main=set(mem.loc[mem.scenario.eq('MAIN')&mem.A,'pair_id']);rr=[]
 for (lev,dt),gg in a.groupby(['case_scenario','date_scenario']):
  zz=gg.copy();zz['original_MAIN']=zz.pair_id.isin(main);zz['original_STRICT']=zz.pair_id.isin(strict);zz['D_env']=zz.pair_id.map(pairs.D_env);zz['model_mean_ratio']=zz.pair_id.map(pairs.model_mean_ratio)
  zz=zz.sort_values(['original_MAIN','original_STRICT','distinct_source_DIRECT','D_env','model_mean_ratio','distinct_scopes','pair_id'],ascending=[False,False,False,True,True,False,True])
  for i,r in enumerate(zz.to_dict('records'),1):rr.append(dict(r,revised_display_rank=i,ranking_policy='OriginalMAIN,STRICT,distinct-source opportunity,D_env,model_mean_ratio,distinct_scope_count,ID; no new A qualification'))
 out('revised_type_A_display_priority_registry.csv',rr)
 cuts={r['variable']:j(r['cutpoints']) for r in rows(S/'common_quantile_cutpoints.csv')};dd=load('type_D_MAIN_19_comparison.csv');qu=[]
 for r in dd.to_dict('records'):
  for f in ENV:
   points=cuts[f];value=r[f];binid=next((i+1 for i,c in enumerate(points) if value<=c),5)
   qu.append({'village_id':r['village_id'],'village_name':r['village_name'],'original_rank':r['original_rank'],'STRICT':r['STRICT'],'feature':f,'value':value,'original_full456_cutpoints':points,'quintile':binid,'ties':'equal to cut ->lower bin; repeated cuts retained'})
 out('type_D_all_reference_environment_quintiles.csv',qu)
 calendar={r['date']:r for r in rows(D/'official_calendar_daytype_731.csv')};n=0
 for yr,encoding in [(2024,'utf-8-sig'),(2025,'cp950')]:
  path=D/'evidence/calendar'/f'dgpa_{yr}.csv';expected=next(r for r in read(D/'calendar_input_pins.json')['files'] if r['year']==yr);assert sha(path)==expected['sha256']
  for r in csv.DictReader(io.StringIO(path.read_text(encoding=encoding))):
   ds=r['西元日期'];dt=date(int(ds[:4]),int(ds[4:6]),int(ds[6:]));wd=dt.weekday();nonwork=r['是否放假']=='2';note=r['備註'].strip();c=calendar[dt.isoformat()]
   kind=('SPECIAL_WORKDAY' if wd>=5 else 'REGULAR_WORKDAY') if not nonwork else ('PUBLIC_HOLIDAY' if wd<5 or note else 'SATURDAY_NONWORKDAY' if wd==5 else 'SUNDAY_NONWORKDAY')
   assert c['daytype']==kind and int(c['weekday'])==wd and r['星期']=='一二三四五六日'[wd];n+=1
 assert n==731 and len(qu)==19*7
 write(D/'final_scope_supplement.md','# 最終補充\nrevised_type_A_display_priority_registry.csv保留新A顯示次序；原A排序另存不覆寫。type_D_all_reference_environment_quintiles.csv為全部19個MAIN／8個STRICT D的固定全456環境分位，含重複0切點。官方兩份原CSV的731日型及星期另以標準庫重讀核對。此補充不改任何資格或原數；見evidence/final_scope_verification.json。\n')
 save(D/'evidence/final_scope_verification.json',{'status':'PASS','created':now(),'raw_official_calendar_days_independently_classified':n,'D_reference_quintile_rows':len(qu),'A_priority_rows':len(rr),'prior_independent_verification_sha256':sha(D/'independent_verification.json'),'new_qualification_or_original_edits':False})
if __name__=='__main__':main()
