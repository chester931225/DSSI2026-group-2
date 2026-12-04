"""P02–P04: isolated fixed-road and original S0 location-count preparation."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from chapter7_batch1_control import *
from scipy.linalg import qr
from scipy.spatial.distance import cdist

def load(rel,**kwargs):
    pins=read(DESIGN/'protected_previous_artifacts.json')['files'];assert sha(ROOT/rel)==pins[rel]['sha256'],rel
    kwargs.setdefault('na_values',['__MISSING__'])
    return pd.read_csv(ROOT/rel,**kwargs)

def save_data(path,df):
    assert DATA in path.parents and not path.exists();df.to_csv(path,index=False,float_format='%.17g',lineterminator='\n');saved=pd.read_csv(path,dtype={'village_id':str,'population_district_code':str},float_precision='round_trip');assert saved.shape==df.shape;return {'path':path.relative_to(ROOT).as_posix(),'rows':len(saved),'columns':len(saved.columns),'sha256':sha(path)}

def matrix(d,topology=False,free_area=False,ju=False):
    names=['Intercept',*CORE];arrays=[np.ones(len(d)),*[d[x].to_numpy(float)/SCALES[x] for x in CORE]]
    if topology:
        col='junction_frequency_JU' if ju else 'junction_frequency';names.append(col);arrays.append(d[col].to_numpy(float))
    if free_area:names.append('log_fixed_area');arrays.append(np.log(d.fixed_area_km2.to_numpy(float)))
    codes=sorted(d.population_district_code.unique())
    for c in codes[1:]:names.append('district_'+c);arrays.append(d.population_district_code.eq(c).to_numpy(float))
    return np.column_stack(arrays),names,codes[0]

def prepare():
    if (DESIGN/'chapter7_data_readiness_registry.json').exists():return
    DATA.mkdir(parents=True,exist_ok=True)
    pooled=load('data/processed/association/taipei_association_pooled.csv',dtype={'village_id':str,'population_district_code':str});annual=load('data/processed/association/taipei_association_annual.csv',dtype={'village_id':str,'population_district_code':str})
    candidate=load('data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv',dtype={'village_id':str});layer=load('data/processed/chapter6_association/taipei_topology_supplementary_layer.csv',dtype={'village_id':str});ids=pooled.village_id.tolist();top=candidate.set_index('village_id').loc[ids];tl=layer.set_index('village_id').loc[ids]
    assert len(ids)==len(set(ids))==456
    recon=[]
    for _,r in top.reset_index().iterrows():
        original=r.original_effective_road_length_km;compatible=r.compatible_road_length_km;origmajor=r.original_major_effective_m/1000;topmajor=r.pbf_major_inclusive_m/1000
        recon.append(dict(village_id=r.village_id,district_name=r.district_name,village_name=r.standard_village_name,original_effective_road_km=original,topology_inclusive_road_km=compatible,absolute_difference_km=compatible-original,relative_difference=(compatible-original)/original,original_major_km=origmajor,compatible_major_km=topmajor,major_relative_difference=(topmajor-origmajor)/max(origmajor,1e-100),both_major_zero=origmajor==topmajor==0,original_RD=r.osm_road_density,compatible_RD=compatible/r.fixed_area_km2,original_MR=r.osm_major_road_ratio,compatible_MR=topmajor/compatible,identity_J_A=r.J_VB1/r.fixed_area_km2,identity_J_L_times_same_L_A=(r.J_VB1/compatible)*(compatible/r.fixed_area_km2)))
    reconciled=pd.DataFrame(recon);csv('chapter7_road_length_reconciliation.csv',recon)
    material=bool(reconciled.relative_difference.abs().max()>1e-8 or (reconciled.compatible_MR-reconciled.original_MR).abs().max()>1e-8)
    # No source/geometry recalculation. Floating serialization differences are retained.
    assert np.allclose(top.J_VB1,tl.J_VB1,rtol=0,atol=0) and np.allclose(top.U_VB1,tl.U_VB1,rtol=0,atol=0)
    assert np.allclose(top.osm_junction_nodes_per_road_km_candidate,tl.osm_junction_nodes_per_road_km,rtol=0,atol=1e-12)
    write(DESIGN/'road_length_compatibility_gate.json',{'material_difference':material,'numeric_comparison_tolerance':1e-8,'tolerance_role':'Detect substantive denominator discrepancy, not change any source value or model threshold','maximum_abs_relative_length_difference':reconciled.relative_difference.abs().max(),'maximum_abs_major_ratio_difference':(reconciled.compatible_MR-reconciled.original_MR).abs().max(),'compatible_length_sensitivity':'Required and subject to own source gate' if material else 'Not applicable: same snapshot values equivalent up to floating serialization; no redundant new fits','same_L_identity_verified':True,'general_boundary_policy_equivalence_claimed':False})
    checkpoint('P02','Original and compatible road lengths and six-class major definitions reconciled without GIS or topology rerun',material_length_difference=material)
    cols=['record_id','source_year','accident_date','accident_position_code','accident_position_valid','intersection','intersection_valid','time_valid','accident_type_valid','accident_type_code_reference_code_known','injured_count','injured_count_structural_valid']
    e=load('data/processed/taipei_crashes_2024_2025_standardized.csv',usecols=cols,dtype=str,na_values=['__MISSING__']);s=load('data/processed/taipei_crash_spatial_assignment_2024_2025.csv',usecols=['record_id','source_year','eligible_s0','village_id_s0'],dtype=str)
    assert not e.duplicated(['record_id','source_year']).any() and not s.duplicated(['record_id','source_year']).any()
    e=e.merge(s,on=['record_id','source_year'],validate='one_to_one');e=e[e.eligible_s0.eq('True')].copy();e['village_id']=e.village_id_s0;e['year']=e.source_year.astype(int)
    assert len(e)==44212 and e.village_id.isin(ids).all()
    e['observed_accident_count']=1;valid=e.intersection_valid.eq('True');yes=e.intersection.eq('True');knowninj=e.injured_count_structural_valid.eq('True')
    e['location_valid_count']=valid.astype(int);e['intersection_count']=(valid&yes).astype(int);e['nonintersection_count']=(valid&~yes).astype(int);e['location_unknown_count']=(~valid).astype(int);e['injuries_observed_sum']=pd.to_numeric(e.injured_count,errors='coerce').where(knowninj,0).astype(int);e['injuries_valid_accident_count']=knowninj.astype(int)
    countcols=['observed_accident_count','location_valid_count','intersection_count','nonintersection_count','location_unknown_count','injuries_observed_sum','injuries_valid_accident_count'];audit=[]
    for period,dd in [('pooled',e),('2024',e[e.year.eq(2024)]),('2025',e[e.year.eq(2025)])]:
        loc=dd.intersection_valid.eq('True');time=dd.time_valid.eq('True');collision=dd.accident_type_valid.eq('True')&dd.accident_type_code_reference_code_known.eq('True')
        audit.append(dict(period=period,all_accidents=len(dd),position_valid=int(loc.sum()),position_unknown=int((~loc).sum()),intersection=int((loc&dd.intersection.eq('True')).sum()),nonintersection=int((loc&dd.intersection.eq('False')).sum()),A8_intersection_denominator=int(loc.sum()),TL10_time_position_denominator=int((time&loc).sum()),daily_original_intersection_denominator=int(loc.sum()),location_valid_but_collision_invalid=int((loc&~collision).sum()),location_invalid_but_collision_valid=int((~loc&collision).sum()),position_valid_but_time_invalid=int((loc&~time).sum()),injuries_observed_sum=int(dd.injuries_observed_sum.sum()),injuries_valid_accidents=int(dd.injuries_valid_accident_count.sum())))
    csv('chapter7_outcome_denominator_audit.csv',audit)
    mapping=e[['record_id','source_year','village_id','accident_date','accident_position_code','accident_position_valid','intersection','intersection_valid','observed_accident_count','location_valid_count','intersection_count','nonintersection_count','location_unknown_count','injuries_observed_sum','injuries_valid_accident_count']].copy()
    statics=tl[['J_VB1','U_VB1','compatible_road_length_km','osm_junction_nodes_per_road_km','osm_junction_nodes_per_road_km_JU_sensitivity']].rename(columns={'osm_junction_nodes_per_road_km':'junction_frequency','osm_junction_nodes_per_road_km_JU_sensitivity':'junction_frequency_JU'}).reset_index()
    statics['uncertainty_share']=statics.U_VB1/(statics.J_VB1+statics.U_VB1)
    corecols=['village_id','district_name','standard_village_name','population_district_code',*CORE,'fixed_village_area_km2','osm_road_length_km','osm_major_road_length_km','osm_inclusive_road_length_m','osm_inclusive_major_road_length_m']
    def table(base,events,period,years):
        d=base[corecols].copy().rename(columns={'fixed_village_area_km2':'fixed_area_km2'});d['period']=period;d['period_years']=years
        c=events.groupby('village_id')[countcols].sum().reindex(ids,fill_value=0).reset_index();d=d.merge(c,on='village_id',validate='one_to_one').merge(statics,on='village_id',validate='one_to_one')
        d['intersection_ratio']=np.divide(d.intersection_count,d.location_valid_count,out=np.full(len(d),np.nan),where=d.location_valid_count>0);d['accidents_per_year_fixed_km2']=d.observed_accident_count/(d.period_years*d.fixed_area_km2);d['injuries_per_valid_accident']=np.divide(d.injuries_observed_sum,d.injuries_valid_accident_count,out=np.full(len(d),np.nan),where=d.injuries_valid_accident_count>0)
        b=base.set_index('village_id').loc[d.village_id]
        for col in ['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count']:assert np.array_equal(d[col].to_numpy(),b[col].to_numpy())
        assert np.array_equal(d.intersection_count,b.intersection_numerator) and np.array_equal(d.location_valid_count,b.intersection_denominator)
        assert np.array_equal(d.location_valid_count,d.intersection_count+d.nonintersection_count) and np.array_equal(d.observed_accident_count,d.location_valid_count+d.location_unknown_count)
        assert np.allclose(d.intersection_ratio,b.intersection_ratio,equal_nan=True)
        return d
    p=table(pooled,e,'pooled',2);aa=[]
    for yr in [2024,2025]:
        dd=table(annual[annual.year.eq(yr)],e[e.year.eq(yr)],str(yr),1);dd['year']=yr;aa.append(dd)
    a=pd.concat(aa,ignore_index=True);assert len(p)==456 and len(a)==912
    # Daily sufficient statistics are an independent existing aggregation, not rebuilt here.
    daily=load('data/processed/unit65b_inference/taipei_daily_village_sufficient_statistics.csv',dtype={'village_id':str});daily_sums=daily.groupby('village_id').sum(numeric_only=True).reindex(p.village_id)
    for col,old in [('observed_accident_count','accident_count'),('location_valid_count','intersection_denominator'),('intersection_count','intersection_numerator')]:assert np.array_equal(p[col],daily_sums[old])
    files=[save_data(DATA/'chapter7_focused_pooled.csv',p),save_data(DATA/'chapter7_focused_annual.csv',a),save_data(DATA/'chapter7_location_source_mapping.csv',mapping)]
    csv('chapter7_location_count_reconciliation.csv',p[['village_id','district_name','standard_village_name',*countcols,'intersection_ratio']]);csv('chapter7_location_outcome_registry.csv',[dict(outcome=x,definition=y,unknown_not_nonintersection=True,source='Original S0, intersection_valid, no collision-valid exclusion') for x,y in [('location_valid_count','N^V=N^I+N^O'),('intersection_count','N^I includes original intersection and near-intersection classes'),('nonintersection_count','N^O only known valid False'),('location_unknown_count','Ntotal-Nvalid; excluded from location fraction, retained in total')]])
    write(DESIGN/'chapter7_data_preparation_validation.json',{'data_files':files,'rows_pooled':456,'rows_annual':912,'S0_records':44212,'count_columns':countcols,'source_id_mapping_one_to_one':True,'location_count_identities_exact':True,'A8_TL10_daily_contract_audit':audit,'source_intersection_definition_unchanged':True,'accidents_not_matched_to_OSM_nodes':True,'new_time_or_collision_analysis':False,'original_data_overwritten':False})
    checkpoint('P03','Pooled456, annual912 and source S0 mapping saved; location-valid denominator independently reconciled to A8/TL10/daily',data_files=files)
    support(p,material)

def support(d,material):
    desc=[];variables=[*CORE,'junction_frequency','junction_frequency_JU','J_VB1','U_VB1','uncertainty_share','osm_road_length_km','compatible_road_length_km']
    for name in variables:
        x=d[name];desc.append(dict(variable=name,N=x.notna().sum(),missing=x.isna().sum(),mean=x.mean(),SD_ddof1=x.std(ddof=1),minimum=x.min(),P05=x.quantile(.05),P25=x.quantile(.25),P50=x.median(),P75=x.quantile(.75),P95=x.quantile(.95),maximum=x.max(),zero_N=x.eq(0).sum(),near_zero_variance=bool(x.std(ddof=1)<1e-10)))
    csv('chapter7_road_network_descriptive_statistics.csv',desc)
    corr=[]
    for j,x in enumerate([*CORE,'junction_frequency','junction_frequency_JU']):
        for y in [*CORE,'junction_frequency','junction_frequency_JU'][j+1:]:corr.append(dict(X=x,Y=y,N=456,Pearson=d[x].corr(d[y]),Spearman=d[x].corr(d[y],method='spearman'),formal_p=None))
    csv('chapter7_environmental_correlations.csv',corr)
    diags=[];vifs=[];leverages=[]
    for top,area,ju in [(False,False,False),(False,True,False),(True,False,False),(True,True,False),(True,False,True),(True,True,True)]:
        name=f'core_topology{top}_freeArea{area}_JU{ju}';X,names,ref=matrix(d,top,area,ju);Q,rr=qr(X,mode='economic');leverage=np.sum(Q*Q,axis=1);raw=X.copy();z=X.copy()
        continuous=[i for i,x in enumerate(names) if x!='Intercept' and not x.startswith('district_')]
        for j in continuous:
            raw[:,j]*=SCALES[names[j]];z[:,j]=(X[:,j]-X[:,j].mean())/X[:,j].std(ddof=0)
        C=np.corrcoef(X[:,1:],rowvar=False);inv=np.linalg.solve(C,np.eye(len(C)));vf=np.diag(inv)
        for j,n in enumerate(names[1:]):vifs.append(dict(design=name,variable=n,VIF=vf[j],continuous=not n.startswith('district_'),N=456))
        diags.append(dict(design=name,N=456,columns=X.shape[1],rank=np.linalg.matrix_rank(X),condition_original_units=np.linalg.cond(raw),condition_reporting_increment=np.linalg.cond(X),condition_continuous_zscore=np.linalg.cond(z),max_VIF_continuous=max(vf[j-1] for j in continuous),maximum_curvature_free_design_leverage=leverage.max(),reference_district=ref,rank_pass=np.linalg.matrix_rank(X)==X.shape[1]))
        for vid,h in zip(d.village_id,leverage):leverages.append(dict(design=name,village_id=vid,hat_leverage=h,high_2q_over_n=h>2*X.shape[1]/len(X)))
    csv('chapter7_design_matrix_diagnostics.csv',diags);csv('chapter7_VIF_diagnostics.csv',vifs);csv('chapter7_design_leverage.csv',leverages)
    variation=[]
    for col in [*CORE,'junction_frequency']:
        x=d[col];dm=d.groupby('population_district_code')[col].transform('mean');mean=x.mean();sst=np.sum((x-mean)**2);ssw=np.sum((x-dm)**2);ssb=np.sum((dm-mean)**2);assert np.isclose(sst,ssw+ssb)
        variation.append(dict(variable=col,total_SS=sst,within_SS=ssw,between_SS=ssb,within_fraction=ssw/sst,between_fraction=ssb/sst))
    csv('chapter7_within_between_variation.csv',variation)
    projection=[]
    for area in [False,True]:
        X,names,_=matrix(d,False,area);fit=np.linalg.lstsq(X,d.junction_frequency,rcond=None)[0];res=d.junction_frequency-X@fit
        projection.append(dict(design='core+FE'+('+logA' if area else ''),N=456,response='X-only junction frequency',residual_SD_ddof1=res.std(ddof=1),residual_min=res.min(),residual_P25=res.quantile(.25),residual_P50=res.median(),residual_P75=res.quantile(.75),residual_max=res.max(),partial_R_squared=1-float(np.sum(res*res))/float(np.sum((d.junction_frequency-d.junction_frequency.mean())**2)),charged_outcome_fits=0))
        if not area:csv('chapter7_JF_conditional_residuals.csv',pd.DataFrame({'village_id':d.village_id,'JF':d.junction_frequency,'projected_JF':X@fit,'residual_JF':res}))
    csv('chapter7_X_only_projection_ledger.csv',projection)
    # Outcome-blind operational support rules, fixed before model fitting.
    Z=d[CORE].to_numpy();Z=(Z-Z.mean(axis=0))/Z.std(axis=0,ddof=0);D=cdist(Z,Z);np.fill_diagonal(D,np.inf);jf=d.junction_frequency.to_numpy();lo,hi=np.quantile(jf,[.25,.75]);rows=[]
    for i,r in d.iterrows():
        eligible=np.flatnonzero(d.population_district_code.eq(r.population_district_code).to_numpy()&(D[i]<=2));nearest=eligible[np.argsort(D[i,eligible])[:10]];vals=jf[np.r_[i,nearest]];lower,upper=vals.min(),vals.max();enough=len(nearest)>=8
        rows.append(dict(village_id=r.village_id,district_name=r.district_name,RD=r.osm_road_density,MR=r.osm_major_road_ratio,JF=r.junction_frequency,control_neighbour_N=len(nearest),maximum_control_distance=float(D[i,nearest].max()) if len(nearest) else None,local_JF_min=lower,local_JF_max=upper,one_increment_supported=enough and lower<=r.junction_frequency and r.junction_frequency+1<=upper,common_P25=lo,common_P75=hi,IQR_contrast_supported=enough and lower<=lo and hi<=upper))
    csv('chapter7_topology_support_diagnostics.csv',rows);su=pd.DataFrame(rows);eligible=su[su.IQR_contrast_supported];support_ok=len(eligible)>=30 and eligible.district_name.nunique()>=6
    bins=pd.qcut(d.osm_road_density,5,labels=False,duplicates='drop');csv('chapter7_JF_variation_within_RD_bins.csv',[dict(RD_bin=int(k)+1,N=len(z),RD_min=z.osm_road_density.min(),RD_max=z.osm_road_density.max(),JF_min=z.junction_frequency.min(),JF_P25=z.junction_frequency.quantile(.25),JF_P50=z.junction_frequency.median(),JF_P75=z.junction_frequency.quantile(.75),JF_max=z.junction_frequency.max(),JF_SD=z.junction_frequency.std(ddof=1)) for k,z in d.groupby(bins)])
    write(DESIGN/'chapter7_standardization_support_contract.json',{'fixed_before_real_fit':True,'source':'Road/control distribution only; no accident outcome used','JF_P25':lo,'JF_P75':hi,'JF_IQR':hi-lo,'controls':CORE,'rule':'Within same district, ten nearest other villages in global zscore5 controls, Euclidean distance<=2; need>=8 neighbors; target endpoints within min/max of own+neighbors observed JF','minimum_supported_villages':30,'minimum_supported_districts':6,'supported_villages':len(eligible),'supported_districts':eligible.district_name.nunique(),'standardization_eligible':support_ok,'one_JF_increment_supported_N':int(su.one_increment_supported.sum()),'limitation':'Operational local interval support, not proof of joint positivity or engineering intervention; no relaxation after outcomes'})
    ready={'data_domain_pass':True,'pooled456_annual912':True,'positive_road_denominators':bool((d.compatible_road_length_km>0).all()),'six_designs_full_rank':all(x['rank_pass'] for x in diags),'all_primary_count_positive_y_rank_to_be_checked_per_spec':True,'formal_inference':'Not qualified; SE CI Wald p NA','support_standardization_eligible':support_ok,'compatible_length_material_difference':material,'required_models_status':'Approved for execution under student authorization; conditional numerical qualification, not formal inference or final acceptance','future_units':'Deferred, not executed','X_only_projections':2}
    assert ready['positive_road_denominators'] and ready['six_designs_full_rank'];write(DESIGN/'chapter7_data_readiness_registry.json',ready);checkpoint('P04','X-only support/rank/VIF/leverage and denominator gates completed; point estimation eligible, inference not qualified',IQR_supported_N=len(eligible),IQR_standardization_eligible=support_ok)
    print('P02–P04 ready; data456/912/44212; IQR support',len(eligible),'in',eligible.district_name.nunique(),'districts; compatibility extra fits needed',material)

if __name__=='__main__':prepare()
