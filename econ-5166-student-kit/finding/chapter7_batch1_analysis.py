"""Saved-array descriptive comparisons; no model fitting or inferential covariance."""
from chapter7_batch1_models import *
from scipy.stats import spearmanr

ROADS=['osm_road_density','osm_major_road_ratio','junction_frequency']
ALIASES={'osm_junction_nodes_per_road_km':'junction_frequency','osm_junction_nodes_per_road_km_JU_sensitivity':'junction_frequency_JU'}

def effects(mid):
    m,a,_=resolve(mid)
    names=[ALIASES.get(x,x) for x in m['X_columns']]
    spec={'model_id':mid,'family':m['family'],'outcome':m['outcome'],'period':m.get('period','pooled'),'offset':('areaTime' if mid=='P-N-areaTime-S3' else 'validInjuryN' if mid=='P-J-validN-S3' else 'none') if mid.startswith('P-') else m.get('offset','none')}
    rows,G,Gr=effect_rows(dict(a,diagnostics=m['diagnostics']),names,spec,None)
    return pd.DataFrame(rows)

def summary(mid):
    m,a,_=resolve(mid);q=m['diagnostics']
    return dict(model_id=mid,outcome=m['outcome'],family=m['family'],N=m['N'],q=len(a['theta']),rank_X=int(np.linalg.matrix_rank(a['X'])),outcome_mean=float(a['response'].mean()),observed_sum=float(a['response'].sum()),fitted_sum=float(a['prediction'].sum()),sample_ID_SHA=m['sample_ID_SHA'],district_reference=m['district_reference'],score=q['score_max_per_weight'],H_condition=q['H_condition'],H_min_per_weight=q['minimum_H_eigen_per_weight'],max_abs_theta=q['max_abs_parameter'],point_qualified=q['finite_reliable_point'],formal_SE=None,CI=None,Wald=None,LR=None,p_value=None)

def compare(pairs):
    out=[]
    for old,new in pairs:
        om,oa,_=resolve(old);nm,na,_=resolve(new)
        assert np.array_equal(oa['sample_ids'],na['sample_ids']) and np.array_equal(oa['response'],na['response']) and np.array_equal(oa['weights'],na['weights']) and np.array_equal(oa['offset'],na['offset'])
        e0=effects(old).set_index('variable');e1=effects(new).set_index('variable')
        for var,r in e1.iterrows():
            z=dict(variable=var,baseline_id=old,topology_id=new,N=nm['N'],same_sample_y_weights_offset=True,increment=r.increment,new_coefficient=r.coefficient_reporting_increment,new_CMR=r.CMR,new_CMR_percent=r.CMR_percent,new_AME=r.AME,new_rate_AME=r.model_rate_AME,AME_unit=r.AME_unit,rate_unit=r.model_rate_unit,formal_p=None)
            if var in e0.index:
                b=e0.loc[var];flip=np.sign(b.coefficient_reporting_increment)!=np.sign(r.coefficient_reporting_increment);near=abs(b.coefficient_reporting_increment)<.01
                z.update(old_coefficient=b.coefficient_reporting_increment,old_CMR=b.CMR,old_CMR_percent=b.CMR_percent,old_AME=b.AME,old_rate_AME=b.model_rate_AME,coefficient_difference=r.coefficient_reporting_increment-b.coefficient_reporting_increment,AME_difference=r.AME-b.AME,CMR_difference=r.CMR-b.CMR,sign_change=flip,relative_change_suppressed=flip or near,relative_change_reason='Sign change' if flip else 'Original absolute reporting coefficient < .01' if near else '',relative_coefficient_change=None if flip or near else (r.coefficient_reporting_increment-b.coefficient_reporting_increment)/abs(b.coefficient_reporting_increment))
            else:z.update(old_coefficient=None,old_CMR=None,old_CMR_percent=None,old_AME=None,old_rate_AME=None,coefficient_difference=None,AME_difference=None,CMR_difference=None,sign_change=None,relative_change_suppressed=True,relative_change_reason='New topology variable has no baseline coefficient')
            out.append(z)
    return pd.DataFrame(out)

def supported_standardization(mids):
    p,_=inputs();s=pd.read_csv(DESIGN/'chapter7_topology_support_diagnostics.csv',dtype={'village_id':str});ids=s.loc[s.IQR_contrast_supported,'village_id'];contract=read(DESIGN/'chapter7_standardization_support_contract.json');out=[];by=[]
    for mid in mids:
        m,a,_=resolve(mid);names=[ALIASES.get(n,n) for n in m['X_columns']];j=names.index('junction_frequency');mask=np.isin(a['sample_ids'],ids);assert sum(mask)==131
        X=a['X'][mask].copy();o=a['offset'][mask];mu=[]
        for v in [contract['JF_P25'],contract['JF_P75']]:
            Z=X.copy();Z[:,j]=v;pred=expit(Z@a['theta']+o) if m['family']=='fractional' else np.exp(Z@a['theta']+o);mu.append(pred)
        rate=m.get('offset','none') in ['areaTime','validInjuryN']
        out.append(dict(model_id=mid,N=131,districts=11,JF_low=contract['JF_P25'],JF_high=contract['JF_P75'],JF_IQR=contract['JF_IQR'],mean_low=mu[0].mean(),mean_high=mu[1].mean(),finite_mean_difference=(mu[1]-mu[0]).mean(),finite_rate_difference=np.mean((mu[1]-mu[0])/np.exp(o)) if rate else None,conditional_multiplier=np.exp(contract['JF_IQR']*a['theta'][j]) if m['family']=='PPML' else None,estimand='Equal village standardized conditional mean on frozen support; not intervention',formal_CI=None))
        for vid,v0,v1 in zip(a['sample_ids'][mask],mu[0],mu[1]):by.append(dict(model_id=mid,village_id=vid,low=v0,high=v1))
    return pd.DataFrame(out),pd.DataFrame(by)

def residuals(mids):
    W=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');out=[]
    for mid in mids:
        m,a,_=resolve(mid);y=a['response'];mu=a['prediction'];r=(y-mu)/np.sqrt(mu);order={v:i for i,v in enumerate(a['sample_ids'])};z=r-r.mean()
        for key,edges in W['undirected_edges'].items():
            pairs=[(order[u],order[v]) for u,v in edges if u in order and v in order];degree=np.zeros(len(y))
            for u,v in pairs:degree[u]+=1;degree[v]+=1
            # Original undirected binary support, row-standardized.
            numerator=sum(z[u]*z[v]*(1/degree[u]+1/degree[v]) for u,v in pairs);s0=sum(degree>0);I=len(y)/s0*numerator/(z@z)
            out.append(dict(model_id=mid,W=key,N=len(y),I=I,isolates=int(sum(degree==0)),residual='Pearson',normalization='row-standardized original undirected support',permutation_p=None,formal_p=None,role='Descriptive spatial residual association only'))
    return pd.DataFrame(out)

def burden_main():
    pairs=[(v[1],'C7B-'+k+'-JF') for k,v in Y.items()];mids=[x[1] for x in pairs]
    csv('chapter7_burden_model_results.csv',[summary(x) for pair in pairs for x in pair],BURDEN)
    pd.concat([effects(x) for pair in pairs for x in pair],ignore_index=True).to_csv(BURDEN/'chapter7_burden_effect_registry.csv',index=False)
    compare(pairs).to_csv(BURDEN/'chapter7_burden_baseline_topology_comparison.csv',index=False)
    s,b=supported_standardization(mids);s.to_csv(BURDEN/'chapter7_burden_support_standardization.csv',index=False);b.to_csv(BURDEN/'chapter7_burden_standardized_predictions.csv',index=False)
    residuals(mids).to_csv(BURDEN/'chapter7_burden_residual_diagnostics.csv',index=False)
    checkpoint('P08','Four burden baseline/topology comparisons,131-village support standardization and descriptive residuals saved; no fit')
    (BURDEN/'chapter7_road_network_burden_completion.md').write_text('# Unit 7.2：主要負擔點估計\n\n四模型與原基準同樣本比較已保存；正式推論為NA。JU、年度與刪區結果及完整研究解讀於本批次最終交付一併補齊。\n',encoding='utf-8')
    checkpoint('P09','Unit7.2 primary technical results saved; frozen common robustness scheduled atP12, final student review pending')

def location_main():
    pairs=[('C7L-'+k+'-B','C7L-'+k+'-JF') for k in L];mids=[x[1] for x in pairs]
    csv('chapter7_location_count_model_results.csv',[summary(x) for pair in pairs for x in pair],LOCATION)
    pd.concat([effects(x) for pair in pairs for x in pair],ignore_index=True).to_csv(LOCATION/'chapter7_location_count_effect_registry.csv',index=False)
    compare(pairs).to_csv(LOCATION/'chapter7_location_baseline_topology_comparison.csv',index=False)
    refs=['F-intersection_ratio-S3-E','EXT-I2-intersection','EXT-I2-JU-intersection']
    pd.concat([effects(x) for x in refs],ignore_index=True).to_csv(LOCATION/'chapter7_location_fractional_model_reference.csv',index=False)
    rows=[]
    for var in ROADS:
        row=dict(variable=var,increment=SCALES[var],N=456,interpretation='Different conditional projections; no formal cross-model contrast or mechanism identification',formal_p=None)
        for k in L:
            r=effects('C7L-'+k+'-JF').set_index('variable').loc[var];row.update({k+'_CMR':r.CMR,k+'_CMR_percent':r.CMR_percent,k+'_AME':r.AME})
        f=effects('EXT-I2-intersection').set_index('variable').loc[var];row['fraction_AME_pp']=f.AME;rows.append(row)
    csv('chapter7_count_composition_bridge.csv',rows,LOCATION)
    p,_=inputs();mv,av,_=resolve('C7L-V-JF');mi,ai,_=resolve('C7L-I-JF');mo,ao,_=resolve('C7L-O-JF');mf,af,_=resolve('EXT-I2-intersection')
    for a in [ai,ao,af]:assert np.array_equal(av['sample_ids'],a['sample_ids'])
    delta=av['prediction']-ai['prediction']-ao['prediction'];ratio=ai['prediction']/(ai['prediction']+ao['prediction'])
    pd.DataFrame(dict(village_id=av['sample_ids'],observed_I=p.intersection_count,observed_O=p.nonintersection_count,observed_V=p.location_valid_count,observed_fraction=p.intersection_ratio,fitted_V=av['prediction'],fitted_I=ai['prediction'],fitted_O=ao['prediction'],V_minus_I_plus_O=delta,count_implied_fraction=ratio,fractional_conditional_mean=af['prediction'],fraction_difference=ratio-af['prediction'])).to_csv(LOCATION/'chapter7_location_model_additivity_diagnostics.csv',index=False)
    write(LOCATION/'chapter7_location_ratio_estimand_audit.json',dict(observed_city_accident_weighted_ratio=float(p.intersection_count.sum()/p.location_valid_count.sum()),observed_equal_village_ratio=float(p.intersection_ratio.mean()),equal_village_fractional_prediction=float(af['prediction'].mean()),equal_village_count_implied_ratio=float(ratio.mean()),ratio_of_aggregate_predicted_counts=float(ai['prediction'].sum()/(ai['prediction'].sum()+ao['prediction'].sum())),mean_additivity_error=float(delta.mean()),maximum_absolute_additivity_error=float(abs(delta).max()),additivity_RMSE=float(np.sqrt(np.mean(delta**2))),observed_identity_exact=True,model_identity_forced=False,correlation_count_ratio_fraction=float(np.corrcoef(ratio,af['prediction'])[0,1]),formal_p=None))
    s,b=supported_standardization([*mids,'EXT-I2-intersection']);s.to_csv(LOCATION/'chapter7_location_support_standardization.csv',index=False);b.to_csv(LOCATION/'chapter7_location_standardized_predictions.csv',index=False)
    lo=b[b.model_id.eq('C7L-I-JF')].set_index('village_id');oo=b[b.model_id.eq('C7L-O-JF')].set_index('village_id');assert lo.index.equals(oo.index)
    write(LOCATION/'chapter7_standardized_count_ratio_bridge.json',{'N':131,'equal_village_count_implied_fraction_low':float((lo.low/(lo.low+oo.low)).mean()),'equal_village_count_implied_fraction_high':float((lo.high/(lo.high+oo.high)).mean()),'aggregate_predicted_count_ratio_low':float(lo.low.sum()/(lo.low.sum()+oo.low.sum())),'aggregate_predicted_count_ratio_high':float(lo.high.sum()/(lo.high.sum()+oo.high.sum())),'not_fractional_estimand':True,'not_causal':True})
    residuals(mids).to_csv(LOCATION/'chapter7_location_residual_diagnostics.csv',index=False)
    checkpoint('P11','Valid/intersection/nonintersection count bridge, three existing compatible fractions reused, nonadditivity and distinct ratio estimands saved')

def robustness():
    spec=pd.read_csv(DESIGN/'chapter7_model_specification_registry.csv',keep_default_na=False,dtype={'period':str,'drop_district':str});rows=[];annual=[];lodo=[];measurement=[]
    for s in spec.to_dict('records'):
        if s['budget_scope'] not in ['JU','annual','LODO']:continue
        m,a,path=resolve(s['model_id']);e=effects(s['model_id']);pe=effects(s['parent']).set_index('variable')
        for r in e.to_dict('records'):
            var='junction_frequency' if r['variable']=='junction_frequency_JU' else r['variable'];old=pe.loc[var];r.update(parent=s['parent'],scope=s['budget_scope'],unit=s['unit'],drop_district=s['drop_district'],parent_AME=old.AME,parent_CMR=old.CMR,parent_coefficient=old.coefficient_reporting_increment,AME_difference=r['AME']-old.AME,coefficient_difference=r['coefficient_reporting_increment']-old.coefficient_reporting_increment,direction_preserved=np.sign(r['AME'])==np.sign(old.AME),period_length_differs=s['budget_scope']=='annual',not_confidence_interval=True)
            rows.append(r)
            if s['budget_scope']=='annual':annual.append(r)
            elif s['budget_scope']=='LODO':lodo.append(r)
            else:measurement.append(r)
    allrows=pd.DataFrame(rows);allrows.to_csv(DESIGN/'chapter7_all_robustness_effects.csv',index=False)
    district=inputs()[0][['population_district_code','district_name']].drop_duplicates().set_index('population_district_code').district_name.to_dict()
    ld=pd.DataFrame(lodo);ld['dropped_district_name']=ld.drop_district.map(district)
    ranges=[]
    for (parent,var),z in ld.groupby(['parent','variable'],sort=False):
        good=z[z.point_qualified];i=(good.AME-good.parent_AME).abs().idxmax()
        ranges.append(dict(parent=parent,variable=var,full_AME=z.parent_AME.iloc[0],qualified_drops=len(good),minimum=good.AME.min(),maximum=good.AME.max(),median=good.AME.median(),direction_preserved_N=int(good.direction_preserved.sum()),maximum_absolute_difference=float((good.AME-good.parent_AME).abs().max()),most_influential_district=good.loc[i,'dropped_district_name'],AME_unit=z.AME_unit.iloc[0],interpretation='Finite deletion range; not confidence interval'))
    csv('chapter7_lodo_range_summary.csv',ranges)
    for folder,unit,prefix in [(BURDEN,'7.2','burden'),(LOCATION,'7.3','location')]:
        for name,data in [('annual_comparison',pd.DataFrame(annual)),('lodo_results',ld),('measurement_sensitivity',pd.DataFrame(measurement))]:data[data.unit.eq(unit)].to_csv(folder/f'chapter7_{prefix}_{name}.csv',index=False)
    checkpoint('P13','All authorized7.3 point and common robustness results saved; sevenJU,eightannual,48LODO, no formal tests; final review pending')

def complete_registry():
    specs=pd.read_csv(DESIGN/'chapter7_model_specification_registry.csv',keep_default_na=False);rows=[];fail=[]
    for s in specs.to_dict('records'):
        m,a,path=resolve(s['model_id']);ok=bool(m['diagnostics']['finite_reliable_point']);rows.append(dict(model_id=m['model_id'],effective_fit_id=m['effective_fit_id'],effective_metadata=path.with_suffix('.json').relative_to(ROOT).as_posix(),effective_array=path.with_suffix('.npz').relative_to(ROOT).as_posix(),array_SHA=m['array_SHA'],qualified=ok,N=m['N'],family=m['family'],budget_scope=m['budget_scope']))
        if not ok:fail.append(dict(model_id=s['model_id'],status='Failed numeric qualification',reason='Original numeric criteria not passed; endpoint retained'))
    csv('chapter7_model_result_resolution_registry.csv',rows);csv('chapter7_model_failure_registry.csv',fail,columns=['model_id','status','reason']);ledger=read(DESIGN/'chapter7_attempt_ledger.json');counts=pd.DataFrame(ledger).budget_scope.value_counts().to_dict()
    write(DESIGN/'chapter7_model_budget_audit.json',{'used':counts,'caps':CAPS,'new_real_attempts':sum(v for k,v in counts.items() if k!='synthetic'),'new_synthetic_attempts':counts.get('synthetic',0),'new_specification_cap':78,'real_total_cap':90,'historical_real222_separate':True,'old_model_refits':0,'new_MC':0,'formal_bootstrap':0,'new_covariance':0,'failed_or_blocked_models':len(fail)})
    write(DESIGN/'chapter7_batch1_estimation_complete.json',{'models':len(rows),'qualified':sum(r['qualified'] for r in rows),'failure_rows':len(fail),'ledger_SHA':sha(DESIGN/'chapter7_attempt_ledger.json')})

if __name__=='__main__':
    if '--burden' in sys.argv:burden_main()
    if '--location' in sys.argv:location_main()
    if '--robustness' in sys.argv:robustness();complete_registry()
