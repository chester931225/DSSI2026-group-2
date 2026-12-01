"""Independent new U57 features from saved first-party S0 assignments; no GIS."""
from pathlib import Path
import sys,json
import numpy as np,pandas as pd
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'finding'))
import unit57_control as g
EVENT=R/'data/temp/unit57/unit57_accident_events.csv.gz';FEATURE=R/'data/processed/unit57_village_feature_counts.csv'
SOURCE='data/processed/taipei_crashes_2024_2025_standardized.csv';SPATIAL='data/processed/taipei_crash_spatial_assignment_2024_2025.csv'
def rc(p,**kw):return pd.read_csv(p,dtype={'village_id':str,'village_id_s0':str},na_values=['__MISSING__'],**kw)
def csv(name,df):
 p=g.OUT/name;p.parent.mkdir(parents=True,exist_ok=True);df.to_csv(p,index=False,float_format='%.17g',encoding='utf8',lineterminator='\n')
def flag(s):
 if pd.api.types.is_bool_dtype(s):return s.fillna(False).astype(bool)
 assert s.dropna().isin([True,False,'True','False']).all();return s.map({True:True,False:False,'True':True,'False':False}).fillna(False).astype(bool)
def timebin(hour):
 h=np.asarray(hour,float);return np.select([(h>=6)&(h<9),(h>=9)&(h<17),(h>=17)&(h<19),(h>=19)&(h<22),(h>=22)|(h<6)],[0,1,2,3,4],default=-1).astype(int)
def subset_counts(events,ids,cell,n):
 v=events.village_id.map({x:i for i,x in enumerate(ids)}).to_numpy(int);k=events[cell].to_numpy(int);ok=k>=0;out=np.zeros((len(ids),n),np.int64);np.add.at(out,(v[ok],k[ok]),1);return out
def aggregate(events,meta,period):
 ids=meta.village_id.tolist();out=meta[['village_id','district_name','standard_village_name']].copy();out['period']=period
 for fam,cell,n in [('T5','T5_bin',5),('T24','hour_cell',24),('C4','C4_bin',4),('TC20','TC20_cell',20),('TL10','TL10_cell',10),('CL8','CL8_cell',8),('TCL40','TCL40_cell',40),('WD24','WD24_cell',24),('WE24','WE24_cell',24)]:
  N=subset_counts(events,ids,cell,n);den=N.sum(1);out[fam+'_n']=den
  for j in range(n):out[fam+'_'+str(j)+'_count']=N[:,j];out[fam+'_'+str(j)+'_raw']=np.divide(N[:,j],den,out=np.full(len(ids),np.nan),where=den>0)
 out['observed_accident_count']=events.groupby('village_id').size().reindex(ids,fill_value=0).to_numpy();return out.copy()
def run():
 g.authorize('prepare');g.verify_previous();pins=g.read(g.OUT/'protected_previous_artifacts.json')['files']
 for p in [SOURCE,SPATIAL]:assert g.sha(R/p)==pins[p]
 cols=['record_id','source_year','source_row_number','party_sequence','year','hour','minute','date_valid','time_valid','accident_date','day_of_week','weekend','weekend_valid','accident_type_code','accident_type_valid','accident_type_code_reference_code_known','accident_position_code','accident_position_valid','intersection','intersection_valid','conditional_casualty_inconsistency_flag','r20_check_valid','candidate_event_key_duplicate_flag','raw_record_duplicate_flag']
 cols+=list(dict.fromkeys([f.removesuffix('_ratio')+suffix for f in g.F for suffix in ['', '_valid']]))
 a=rc(R/SOURCE,usecols=list(dict.fromkeys(cols)));sp=rc(R/SPATIAL,usecols=['record_id','source_year','eligible_s0','village_id_s0']);assert a.record_id.is_unique and sp.record_id.is_unique and set(a.record_id)==set(sp.record_id)
 d=a.merge(sp,on=['record_id','source_year'],how='outer',validate='one_to_one',indicator=True);assert d['_merge'].eq('both').all();d=d[flag(d.eligible_s0)].copy();d=d.rename(columns={'village_id_s0':'village_id'});assert d.village_id.str.fullmatch(r'\d{10}').all()
 timeok=flag(d.time_valid);typeok=flag(d.accident_type_valid)&flag(d.accident_type_code_reference_code_known);locok=flag(d.intersection_valid)
 # Stored validity must match the original three collision predicates.
 for v in ['rear_end','side_collision','pedestrian_collision']:assert np.array_equal(typeok,flag(d[v+'_valid']))
 code=pd.to_numeric(d.accident_type_code,errors='coerce');cl=np.select([code.eq(13),code.eq(16),code.between(1,9),typeok],[0,1,2,3],default=-1).astype(int);cl[~typeok]=-1
 assert np.array_equal((cl==0),flag(d.rear_end)&typeok);assert np.array_equal(cl==1,flag(d.side_collision)&typeok);assert np.array_equal(cl==2,flag(d.pedestrian_collision)&typeok)
 hour=pd.to_numeric(d.hour,errors='coerce');d['hour_cell']=np.where(timeok,hour,-1).astype(int);d['T5_bin']=np.where(timeok,timebin(hour),-1);d['C4_bin']=cl;intersection=flag(d.intersection).to_numpy(int);d['intersection_cell']=np.where(locok,intersection,-1)
 joint=timeok&typeok;tl=timeok&locok;ct=typeok&locok;triple=joint&locok
 d['TC20_cell']=np.where(joint,d.T5_bin*4+cl,-1);d['TL10_cell']=np.where(tl,d.T5_bin*2+intersection,-1);d['CL8_cell']=np.where(ct,cl*2+intersection,-1);d['TCL40_cell']=np.where(triple,d.T5_bin*8+cl*2+intersection,-1)
 wkvalid=flag(d.weekend_valid);wk=flag(d.weekend);d['WD24_cell']=np.where(timeok&wkvalid&~wk,d.hour_cell,-1);d['WE24_cell']=np.where(timeok&wkvalid&wk,d.hour_cell,-1)
 old=rc(R/'data/processed/taipei_final_analytical_pooled.csv',usecols=['specification','village_id','district_name','standard_village_name','observed_accident_count']+g.F+[f.removesuffix('_ratio')+suffix for f in g.F for suffix in ['_numerator','_denominator']]);old=old[old.specification.eq('S0')].sort_values('village_id').reset_index(drop=True);ids=old.village_id.tolist();assert len(ids)==456 and d.village_id.isin(ids).all() and old.district_name.nunique()==12
 annual=rc(R/'data/processed/taipei_final_analytical_annual.csv',usecols=['specification','period','village_id','observed_accident_count']);annual=annual[annual.specification.eq('S0')]
 totals=[]
 for year,x in d.groupby('source_year'):
  ref=annual[annual.period.eq(year)].set_index('village_id').loc[ids].observed_accident_count.to_numpy();counts=x.groupby('village_id').size().reindex(ids,fill_value=0).to_numpy();assert np.array_equal(ref,counts);totals.append({'period':str(year),'observed_accidents':len(x),'time_valid':int(flag(x.time_valid).sum()),'collision_valid':int(x.C4_bin.ge(0).sum()),'location_valid':int(x.intersection_cell.ge(0).sum()),'time_collision_valid':int(x.TC20_cell.ge(0).sum()),'triple_valid':int(x.TCL40_cell.ge(0).sum()),'unique_record_ids':x.record_id.nunique(),'zero_accident_villages':int((counts==0).sum())})
 counts=d.groupby('village_id').size().reindex(ids,fill_value=0);assert np.array_equal(counts,old.observed_accident_count)
 for f in g.F:
  base=f.removesuffix('_ratio');valid=flag(d[base+'_valid']);num=(flag(d[base])&valid).groupby(d.village_id).sum().reindex(ids,fill_value=0).to_numpy();den=valid.groupby(d.village_id).sum().reindex(ids,fill_value=0).to_numpy();assert np.array_equal(num,old[base+'_numerator']) and np.array_equal(den,old[base+'_denominator']),base
 g.save('accident_count_reconciliation.json',{'annual':totals,'pooled_accidents':len(d),'pooled_time_valid':int(timeok.sum()),'pooled_collision_valid':int(typeok.sum()),'pooled_location_valid':int(locok.sum()),'pooled_joint_valid':int(joint.sum()),'pooled_triple_valid':int(triple.sum()),'all_original_A8_numerators_denominators_reconciled':True,'original_R20_true_included':int(flag(d.conditional_casualty_inconsistency_flag).sum()),'R20_unknown_included':int(d.conditional_casualty_inconsistency_flag.isna().sum()),'record_id_unique':True,'official_accident_ID_available':False,'identification_limit':'Original source-row based first-party selection; no official unique event ID; no additional deduplication of same date/address'})
 g.save('accident_level_availability.json',{'source':SOURCE,'saved_spatial_assignment':SPATIAL,'fields':list(d.columns),'no_raw_reprocessing_or_spatial_rematch':True,'join':'record_id and source_year one_to_one; original first-party selection retained','parties':d.party_sequence.value_counts(dropna=False).to_dict(),'source_rows':len(a),'S0_rows':len(d),'missing_collision_codes':int(code.isna().sum()),'unknown_or_invalid_nonmissing_collision':int((~typeok&code.notna()).sum()),'other_valid_code_counts':d.loc[d.C4_bin.eq(3),'accident_type_code'].value_counts().to_dict()})
 keep=['record_id','source_year','village_id','hour','minute','day_of_week','accident_date','time_valid','weekend','weekend_valid','accident_type_code','accident_type_valid','accident_position_code','intersection','intersection_valid','conditional_casualty_inconsistency_flag','r20_check_valid','T5_bin','hour_cell','C4_bin','intersection_cell','TC20_cell','TL10_cell','CL8_cell','TCL40_cell','WD24_cell','WE24_cell']
 d[keep].sort_values(['source_year','record_id']).to_csv(EVENT,index=False,compression={'method':'gzip','mtime':0},encoding='utf8',lineterminator='\n')
 g.checkpoint('accident_data_verified','Saved S0 source records, original counts/flags/denominators reconciled','Build full mutually exclusive distributions',[EVENT,g.OUT/'accident_count_reconciliation.json'])
 features=pd.concat([aggregate(d,old,'Pooled'),aggregate(d[d.source_year.eq(2024)],old,'2024'),aggregate(d[d.source_year.eq(2025)],old,'2025')],ignore_index=True);features.to_csv(FEATURE,index=False,float_format='%.17g',encoding='utf8',lineterminator='\n');reread=rc(FEATURE,dtype_backend='numpy_nullable');assert len(reread)==1368 and not reread.duplicated(['period','village_id']).any()
 q=[];sparsity=[];cols=[]
 for fam,n in {**g.FAMILIES,'TL10':10,'CL8':8,'TCL40':40,'WD24':24,'WE24':24}.items():
  for period,x in features.groupby('period',sort=False):
   N=x[[fam+'_'+str(j)+'_count' for j in range(n)]].to_numpy();den=x[fam+'_n'].to_numpy();P=x[[fam+'_'+str(j)+'_raw' for j in range(n)]].to_numpy();assert np.array_equal(N.sum(1),den);assert np.allclose(P[den>0].sum(1),1);assert np.isnan(P[den==0]).all();q.append({'family':fam,'period':period,'dimensions':n,'eligible_villages':int((den>0).sum()),'total_valid_accidents':int(den.sum()),'minimum_denominator':int(den.min()),'median_denominator':float(np.median(den)),'P5':float(np.quantile(den,.05)),'P25':float(np.quantile(den,.25)),'P75':float(np.quantile(den,.75)),'P95':float(np.quantile(den,.95)),'zero_cell_share':float((N[den>0]==0).mean()),'mean_nonzero_cells':float((N[den>0]>0).sum(1).mean()),'N_lt_dimensions':int((den<n).sum()),'N_lt10':int((den<10).sum()),'N_lt20':int((den<20).sum()),'N_lt30':int((den<30).sum()),'limitation':'empirical zeros may reflect finite records; conditional curves can have zero denominator'})
  cols.extend([{'name':fam+'_'+str(j)+'_raw','definition':f'{fam} mutually exclusive cell{j} count/family valid N','unit':'fraction','missing_rule':'zero family denominator ->NA'} for j in range(n)])
 pooled=features[features.period.eq('Pooled')].sort_values('village_id');P=pooled[[f'TC20_{j}_raw' for j in range(20)]].to_numpy().reshape(-1,5,4);tm=P.sum(2);cm=P.sum(1);res=P-tm[:,:,None]*cm[:,None,:];tv=np.abs(res).sum((1,2))*.5
 csv('joint_marginal_information_diagnostics.csv',pd.DataFrame({'village_id':ids,'joint_N':pooled.TC20_n,'TV':tv,'zero_cell_share':(P==0).mean((1,2)),'time_valid_N':pooled.T5_n,'collision_valid_N':pooled.C4_n,'joint_time_vs_time_only_max_abs_difference':np.max(abs(tm-pooled[[f'T5_{j}_raw' for j in range(5)]].to_numpy()),axis=1),'joint_collision_vs_collision_only_max_abs_difference':np.max(abs(cm-pooled[[f'C4_{j}_raw' for j in range(4)]].to_numpy()),axis=1)}))
 for fam,name in [('T5','temporal_5bin_profiles.csv'),('T24','temporal_24hour_profiles.csv'),('C4','collision_composition_profiles.csv'),('TC20','time_collision_joint_profiles.csv'),('TL10','time_location_joint_profiles.csv'),('CL8','collision_location_joint_profiles.csv')]:csv(name,features[['period','village_id','district_name',fam+'_n']+[fam+'_'+str(j)+suffix for suffix in ['_count','_raw'] for j in range(g.FAMILIES.get(fam,10 if fam=='TL10' else 8))]])
 csv('candidate_feature_denominator_registry.csv',features[['period','village_id','district_name','observed_accident_count']+[f+'_n' for f in list(g.FAMILIES)+['TL10','CL8','TCL40','WD24','WE24']]])
 csv('candidate_feature_quality.csv',pd.DataFrame(q));g.save('candidate_feature_sparsity.json',{'families':q,'per_cell_zero_shares':{fam:dict(zip([str(j) for j in range(n)],(pooled[[fam+'_'+str(j)+'_count' for j in range(n)]].to_numpy()==0).mean(0))) for fam,n in g.FAMILIES.items()},'spatial_valid_villages':pooled.groupby('district_name')[[f+'_n' for f in g.FAMILIES]].agg(lambda x:int(x.gt(0).sum())).to_dict(),'TV_finite_sample_limitation':True})
 cal=[]
 for period,start,end in [('Pooled','2024-01-01','2025-12-31'),('2024','2024-01-01','2024-12-31'),('2025','2025-01-01','2025-12-31')]:
  dates=pd.date_range(start,end);cal.append({'period':period,'calendar_days':len(dates),'weekday_days':int((dates.dayofweek<5).sum()),'weekend_days':int((dates.dayofweek>=5).sum()),'meaning':'calendar observation window, not activity exposure or proof of complete capture every day'})
 g.save('calendar_observation_days.json',{'periods':cal,'weekend_share_vs_daily_rate_vs_conditional_curve':'separate estimands; observed accident dates also retained, no travel-purpose inference'})
 g.write(FEATURE.with_suffix('.schema.json'),{'source_hashes':{p:pins[p] for p in [SOURCE,SPATIAL]},'key':['period','village_id'],'rows':1368,'columns':list(features),'distribution_columns':cols,'raw_counts':'integer; zero exact observed empty cell, not latent probability0','periods':['Pooled','2024','2025'],'T5_vs_original_A1':'new06-09 morning; never overwrite original07-09 peak','ID':'original 10-digit string','R20':'original include True/False/Unknown'})
 g.save('candidate_feature_registry.json',{'families':g.FAMILIES,'T5_hours':g.read(g.OUT/'unit57_research_protocol.json')['T5_hour_sets'],'collision_codes':{'rear':[13],'side':[16],'pedestrian_proxy':list(range(1,10)),'other':'known valid not previous; never missing/unknown'},'joint_common_denominator':True,'prepared_file':FEATURE.relative_to(R).as_posix(),'prepared_sha256':g.sha(FEATURE),'events_file':EVENT.relative_to(R).as_posix(),'events_sha256':g.sha(EVENT),'statistical_fit':False})
 g.checkpoint('joint_features_built','1368 village-period records, full eventwise joints/margins/denominators/zeros and TV saved','Freeze phase2 executable candidates before fitting',[FEATURE,FEATURE.with_suffix('.schema.json'),g.OUT/'candidate_feature_registry.json'])
 freeze_candidates(features);print('U57 features complete:',len(d),'S0 events;',len(features),'village-period rows;phase2 frozen;fit0')
def freeze_candidates(features):
 protocol=g.read(g.OUT/'unit57_research_protocol.json');quality=g.read(g.OUT/'candidate_feature_sparsity.json');fits=[]
 for fam,n in g.FAMILIES.items():
  pooled=features[features.period.eq('Pooled')];annual=features[features.period.eq('2024')];assert pooled[fam+'_n'].gt(0).sum()>=4 and annual[fam+'_n'].gt(0).sum()>=4
  for k in g.KS:
   mid=f'U57-{fam}-K{k}'
   for suffix,phase,alpha,seed in [('main','main',10,42),('raw','raw',0,42),('year2024','annual',10,42)]:fits.append({'fit_id':mid+'-'+suffix,'model_id':mid,'family':fam,'k':k,'phase':phase,'alpha':alpha,'seed':seed,'training':'2024 only' if phase=='annual' else 'all eligible Pooled','n_init':20,'max_iter':300})
   for r in range(30):fits.append({'fit_id':mid+f'-sub{r+1:02d}','model_id':mid,'family':fam,'k':k,'phase':'subsample','alpha':10,'seed':57001+r,'sample_seed':57001+r,'train_fraction':.8,'n_init':20,'max_iter':300,'training':'80% eligible Pooled without replacement; pi recomputed on training IDs only'})
 assert len(fits)==396;g.save('candidate_model_experiment_registry.json',{'fits':fits,'phase1_protocol_sha256':g.sha(g.OUT/'unit57_research_protocol.json'),'feature_input_sha256':g.sha(FEATURE),'frozen_after_availability_and_sparsity_before_any_fit':True,'no_external_selection':True,'parameter':'KMeans init k-means++,n_init20,max_iter300,tol1e-4,algorithmlloyd, no weights','K1_analytic_only':True})
 g.save('unit57_candidate_model_registry.json',{'models':[{'model_id':f'U57-{fam}-K{k}','family':fam,'dimensions':n,'k':k,'status':'registered_not_fitted','role':'candidate only'} for fam,n in g.FAMILIES.items() for k in g.KS],'registered_fit_count':396,'original_models_preserved':True,'formal_adoption':False})
 concepts={fam:{'measurement_target':{'T5':'互斥五時段事故占比','T24':'完整逐小時相對事故曲線','C4':'互斥四類碰撞組成','TC20':'同一事故五時段×四碰撞共同分布'}[fam],'common_concept':'時間分布' if fam.startswith('T') and fam!='TC20' else '碰撞組成' if fam=='C4' else '時間碰撞聯合分布','similarity':'sqrt組成歐氏距離與Hellinger成比例','information_omitted':'路口、週末／活動暴露，以及未納入的時間或碰撞細節','policy_relevance':'描述事故時段／碰撞背景，不推交通行為原因','main_limitation':'有限分母與零格、分布重疊；Hellinger不使用時間循環順序','before_fit_justification':'全部輸入共同衡量指定分布，不需要事後挑高低特徵形成概念'} for fam in g.FAMILIES}
 g.save('conceptual_coherence_registry.json',{'candidates':concepts,'original_M03':'不同面向邊際提供整體資訊壓縮，不能僅以低相關否定，也不能當共同事故機制','original_M04':'區塊等權多面向輸入，原地點導向是觀察到的BSS，不等於設定只用地點','not_formal_multiview_algorithm':True})
 g.save('execution_readiness.json',{'phase1_frozen':True,'phase2_frozen':True,'feature_sha256':g.sha(FEATURE),'phase2_registry_sha256':g.sha(g.OUT/'candidate_model_experiment_registry.json'),'fit_allowed':'registered U57 only','original_models_refit_allowed':False,'maximum_fit_calls':396,'fit_calls':0,'external_values_not_used_in_model_contract':True})
 g.checkpoint('candidate_contract_frozen','Four family data available; exact396 U57 fit contracts frozen','Fit registered primary/raw/subsample/2024 models only',[g.OUT/'candidate_model_experiment_registry.json',g.OUT/'unit57_evaluation_protocol.json'])
if __name__=='__main__':run()
