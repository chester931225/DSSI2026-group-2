"""Resolve versioned effective fits and recover only the previously blocked slots."""
import sys
from unit65a_control import *
from association_methods.association_marginal_effects import response_ame
from association_methods.spatial_score_covariance import sandwich,kernel
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

PRIMARY=['P-N-freeA-S3','P-J-freeA-S3','P-N-areaTime-S3']
def effective(mid):
    p=OUT/'models'/mid
    if p.with_suffix('.json').exists() and read(p.with_suffix('.json'))['diagnostics']['finite_reliable_point']:
        m=read(p.with_suffix('.json'));assert sha(p.with_suffix('.npz'))==m['array_SHA'];return m,dict(np.load(p.with_suffix('.npz'))),p,True
    m,a=oldmodel(mid);return m,a,OLD/'models'/mid,False

def reconcile():
    resolution=[];effects=[];before=[];coeff=[];traces=[]
    for mid in ids():
        original,oa=oldmodel(mid);m,a,p,recovered=effective(mid);ok=m['diagnostics']['finite_reliable_point']
        resolution.append({'model_id':mid,'unit':m['unit'],'role':m['role'],'parent':m.get('parent'),'outcome':m['outcome'],'family':m['family'],'original_fit_id':mid,'effective_fit_id':'REM-'+mid if recovered else mid,'original_qualified':original['diagnostics']['finite_reliable_point'],'effective_qualified':ok,'status':'Remediated qualified' if recovered else 'Original qualified' if ok else 'Original failure unresolved','effective_metadata':p.with_suffix('.json').relative_to(ROOT).as_posix(),'effective_array':p.with_suffix('.npz').relative_to(ROOT).as_posix(),'array_SHA':sha(p.with_suffix('.npz')),'sample_ID_SHA':m['sample_ID_SHA']})
        if recovered:
            rows=[];G=[]
            for k,var in enumerate(m['X_columns']):
                coeff.append({'model_id':mid,'variable':var,'coefficient_original_units':a['theta_raw'][k],'coefficient_increment_units':a['theta'][k],'increment':m['X_scales'][k],'N':m['N'],'outcome_mean':m['outcome_mean'],'district_reference':m['district_reference'],'SE':None,'p_value':None})
                if k==0 or var.startswith('district_'):continue
                v,jac=response_ame(a['theta'],a['X'],k,'poisson',a['offset']);cmr=np.exp(a['theta'][k]);finite=np.mean(a['prediction']*np.expm1(a['theta'][k]))
                row={'model_id':mid,'fit_id':'REM-'+mid,'unit':m['unit'],'role':m['role'],'outcome':m['outcome'],'variable':var,'increment':m['X_scales'][k],'component':None,'N':m['N'],'AME':v,'finite_change':finite,'CMR':cmr,'CMR_percent':100*(cmr-1),'beta_increment':a['theta'][k],'effect_unit':'expected observed count per village-period per reporting increment','denominator_average_AME':None,'denominator_average_AME_applicable':False,'finite_reliable_point':ok,'SE':None,'CI_low':None,'CI_high':None,'p_value':None,'formal_inference_admissible':False}
                if m['offset']!='none':row.update(model_implied_rate_AME=float(a['theta'][k]*np.exp(a['X']@a['theta']).mean()),rate_target='injuries per valid accident' if 'injuries_valid' in m['offset'] else 'observed accidents per year per fixed km2')
                rows.append(row);G.append(jac)
            pd.DataFrame(rows).to_csv(p.with_name(mid+'_effects.csv'),index=False);np.savez_compressed(p.with_name(mid+'_effect_Jacobians.npz'),G=G)
            olde=pd.read_csv((OLD/'models'/mid).with_name(mid+'_effects.csv'));newe=pd.DataFrame(rows)
            before.append({'model_id':mid,'unit':m['unit'],'role':m['role'],'parent':m.get('parent'),'original_score':original['diagnostics']['score_max_per_weight'],'final_score':m['diagnostics']['score_max_per_weight'],'score_reduction_factor':original['diagnostics']['score_max_per_weight']/m['diagnostics']['score_max_per_weight'],'original_objective':original['objective'],'final_objective':m['objective'],'stable_Q_improvement':sum(r.get('stable_Q_improvement') or 0 for r in m['trace']),'iterations':m['diagnostics']['iterations'],'backtracking':m['diagnostics']['backtracking_total'],'max_abs_parameter_difference':max(abs(a['theta']-oa['theta'])),'parameter_difference_L2':np.linalg.norm(a['theta']-oa['theta']),'max_prediction_difference':max(abs(a['prediction']-oa['prediction'])),'max_eta_difference':max(abs(a['X']@(a['theta']-oa['theta']))),'original_total_discrepancy':oa['prediction'].sum()-oa['response'].sum(),'final_total_discrepancy':a['prediction'].sum()-a['response'].sum(),'max_CMR_difference':max(abs(newe.CMR-olde.CMR)),'max_AME_difference':max(abs(newe.AME-olde.AME)),'qualified':ok,'original_H_condition':original['diagnostics']['H_condition'],'final_H_condition':m['diagnostics']['H_condition'],'original_parameter_max':original['diagnostics']['max_abs_parameter'],'final_parameter_max':m['diagnostics']['max_abs_parameter'],'final_mu_min':a['prediction'].min(),'final_mu_max':a['prediction'].max(),'free_area_coefficient':float(a['theta'][m['X_columns'].index('log_fixed_area')]) if 'log_fixed_area' in m['X_columns'] else None})
            for r in m['trace']:traces.append({'model_id':mid,**{k:v for k,v in r.items() if k not in ['direction','line_search']}})
        ef=pd.read_csv(p.with_name(mid+'_effects.csv'));ef['finite_reliable_point']=ok;effects.append(ef)
    csv('chapter6_model_result_resolution_registry.csv',resolution);csv('ppml_remediation_before_after.csv',before);csv('ppml_remediation_coefficients.csv',coeff);csv('ppml_remediation_iteration_trace.csv',traces)
    allfx=pd.concat(effects,ignore_index=True);allfx.to_csv(OUT/'effective_all_effects.csv',index=False)
    allfx[allfx.model_id.isin([r['model_id'] for r in before])].to_csv(OUT/'ppml_remediation_effects.csv',index=False)
    csv('ppml_remediation_failure_registry.csv',[r for r in resolution if not r['effective_qualified']])
    # Match each sensitivity to its exact original parent, variable and category.
    lookup={(r['model_id'],r['variable'],str(r['component'])):r for r in allfx.to_dict('records')};comp=[]
    for mid in ids():
        m,a,p,recovered=effective(mid);parent=m.get('parent')
        if not parent:continue
        pm,pa,pp,pr=effective(parent)
        pf=pd.read_csv(pp.with_name(parent+'_effects.csv'));ef=pd.read_csv(p.with_name(mid+'_effects.csv'))
        for r in ef.to_dict('records'):
            matches=pf[pf.variable.eq(r['variable'])]
            if pd.notna(r.get('component')):matches=matches[matches.component.eq(r['component'])]
            if len(matches)!=1:continue
            base=matches.iloc[0];both=m['diagnostics']['finite_reliable_point'] and pm['diagnostics']['finite_reliable_point']
            typ='LODO' if '-LODO' in mid else 'Annual' if '-Y202' in mid else 'GEO' if '-GEO' in mid else 'R20' if '-R20' in mid else 'LowN' if '-N10' in mid or '-N20' in mid else 'Other'
            comp.append({**r,'parent':parent,'type':typ,'parent_qualified':pm['diagnostics']['finite_reliable_point'],'qualified':m['diagnostics']['finite_reliable_point'],'parent_AME':base.AME if both else None,'AME_difference':r['AME']-base.AME if both else None,'parent_CMR':base.get('CMR') if both else None,'direction_preserved':np.sign(r['AME'])==np.sign(base.AME) if both else None,'recovered':recovered,'period':m['period'],'original_model_specification_unchanged':True})
    cf=pd.DataFrame(comp);cf.to_csv(OUT/'all_sensitivity_comparisons_v2.csv',index=False)
    for typ,fn in [('Annual','annual_effect_comparison_v2.csv'),('GEO','alternative_spatial_spec_results_v2.csv'),('R20','r20_sensitivity_results_v2.csv')]:cf[cf.type.eq(typ)].to_csv(OUT/fn,index=False)
    lodo=[]
    for (parent,var,component),group in cf[cf.type.eq('LODO')].groupby(['parent','variable','component'],dropna=False):
        q=group[group.qualified & group.parent_qualified];maxrow=q.loc[q.AME_difference.abs().idxmax()] if len(q) else None
        lodo.append({'parent':parent,'variable':var,'component':component,'qualified_drops':len(q),'remaining_unqualified':len(group)-len(q),'full_AME':q.parent_AME.iloc[0] if len(q) else None,'minimum':q.AME.min(),'maximum':q.AME.max(),'median':q.AME.median(),'direction_preserved_N':int(q.direction_preserved.sum()),'maximum_abs_deviation':q.AME_difference.abs().max(),'largest_influence_model':maxrow.model_id if maxrow is not None else None,'unit':group.effect_unit.iloc[0],'range_is_CI':False})
    csv('lodo_effect_summary_v2.csv',lodo)
    checkpoint('R17','174 unique model IDs resolved; historical failures retained');checkpoint('R18','Qualified effects, CMR, rates and full sensitivity comparisons saved')
    print('Resolved',len(resolution),'qualified',sum(r['effective_qualified'] for r in resolution),'recovered',len(before),'types',cf.type.value_counts().to_dict())

def covariance():
    ledgerpath=OUT/'covariance_operation_ledger.json';led=read(ledgerpath) if ledgerpath.exists() else []
    spatial=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');index={v:i for i,v in enumerate(spatial['village_id_order'])};coords=np.array(spatial['representative_points_m'])
    old=[r for r in read(OLD/'covariance_operation_ledger.json') if r['status']=='Blocked'];assert len(old)==27
    folder=OUT/'covariance';folder.mkdir(exist_ok=True);Rall=dict(np.load(OLD/'primary11_restriction_matrices.npz'))
    for original in old:
        op=original['operation_id'];mid=original['model_id'];m,a,p,rec=effective(mid)
        if any(r['operation_id']==op for r in led):continue
        row={k:original[k] for k in ['operation_id','model_id','family','bandwidth_m']};row.update(original_status='Blocked',original_reason=original['reason'],parent_fit_id=m.get('fit_id',mid),status='reserved_before_evaluation',substantive_inference_qualified=False,SE=None,CI=None,p_value=None)
        led.append(row);write(ledgerpath,led)
        if not m['diagnostics']['finite_reliable_point']:row.update(status='Blocked',numerical_valid=False,reason='Parent unqualified');write(ledgerpath,led);continue
        name,bw=row['family'],row['bandwidth_m'];n=len(a['X']);q=len(a['theta']);c=coords[[index[v] for v in a['sample_ids']]]
        K=kernel(c,bw,name) if bw else np.eye(n) if name in ['HC0','HC1'] else (a['district_codes'][:,None]==a['district_codes'][None,:]).astype(float)
        correction=n/(n-q) if name=='HC1' else 1.;result=sandwich(a['score'],a['H'],K,correction=correction);V=result['covariance'];G=np.load(p.with_name(mid+'_effect_Jacobians.npz'))['G'];A=G@V@G.T
        path=folder/(op+'.npz');np.savez_compressed(path,V=V,meat=result['meat'],bread_inverse=result['bread_inverse'],G=G,AME_covariance=A,theta=a['theta'],sample_ids=a['sample_ids'])
        rv=[]
        for pc in pd.read_csv(OLD/'primary11_Wald_Holm.csv').query('model_id == @mid').contrast_id:
            R=Rall[pc];C=R@V@R.T;rv.append({'contrast':pc,'rank':np.linalg.matrix_rank(C),'eigenvalues':np.linalg.eigvalsh((C+C.T)/2),'condition':np.linalg.cond(C)})
        row.update(status='completed',numerical_valid=result['diagnostics']['valid'],diagnostics=result['diagnostics'],correction=correction,array_file=path.relative_to(ROOT).as_posix(),array_SHA=sha(path),AME_Delta_rank=np.linalg.matrix_rank(A),AME_Delta_diagonal_nonnegative=bool(np.all(np.diag(A)>=0)),restriction_covariance=rv,reason='Numerical matrix arithmetic only; original fixed-city substantive inference block remains')
        write(ledgerpath,led)
    csv('unit65a_covariance_recovery_registry.csv',[{k:v for k,v in r.items() if k not in ['diagnostics','restriction_covariance']} for r in led]);csv('unit65a_recovered_covariance_diagnostics.csv',[{'operation_id':r['operation_id'],'model_id':r['model_id'],**r.get('diagnostics',{}),'substantive_inference_qualified':False} for r in led]);checkpoint('R19','Only original27 blocked covariance slots evaluated',new_evaluations=sum(r['status']=='completed' for r in led),numerically_valid=sum(r.get('numerical_valid',False) for r in led))
    print('Cov27 new, valid',sum(r.get('numerical_valid',False) for r in led))

def moran():
    path=OUT/'unit65a_recovered_moran_results.csv'
    if path.exists():return
    sp=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');rows=[];graphs=[]
    old=pd.read_csv(OLD/'residual_Moran_44.csv');blocked=old[~old.point_qualified];assert len(blocked)==12
    for row in blocked.to_dict('records'):
        mid=row['model_id'];m,a,p,rec=effective(mid);ids0=list(a['sample_ids']);ind={v:i for i,v in enumerate(ids0)};W=np.zeros((len(ind),len(ind)))
        for u,v in sp['undirected_edges'][row['W']]:
            if u in ind and v in ind:W[ind[u],ind[v]]=W[ind[v],ind[u]]=1
        deg=W.sum(1);components=connected_components(csr_matrix(W),directed=False,return_labels=False);W=np.divide(W,deg[:,None],out=np.zeros_like(W),where=deg[:,None]>0)
        e=a['residual_Pearson']-a['residual_Pearson'].mean();I=len(e)/W.sum()*(e@W@e)/(e@e)
        rows.append({**row,'I':I if m['diagnostics']['finite_reliable_point'] else None,'parent_fit_id':m.get('fit_id',mid),'point_qualified':m['diagnostics']['finite_reliable_point'],'status':'descriptive only','residual_type':'Pearson','p_value':None,'permutations':0,'S0':W.sum(),'isolates':int(sum(deg==0)),'components':components,'centered_residual_sum':e.sum(),'residual_sum_squares':e@e})
        graphs.append({'model_id':mid,'W':row['W'],'sample_ids':ids0,'degree':deg,'row_standardization':'induced current degree; isolates zero'})
    csv(path.name,rows);write(OUT/'recovered_Moran_graph_ID_mapping.json',graphs);checkpoint('R20','Only original12 blocked Moran slots recovered; no permutations');print('Moran12 saved')

def hypotheses():
    old=pd.read_csv(OLD/'primary11_Wald_Holm.csv');ef=pd.read_csv(OUT/'effective_all_effects.csv');cov={r['operation_id']:r for r in read(OUT/'covariance_operation_ledger.json')};rows=[]
    for row in old.to_dict('records'):
        mid=row['model_id'];m,a,p,rec=effective(mid);fx=ef[ef.model_id.eq(mid)&ef.variable.eq(row['X'])];op=mid+'__wendland1000'
        if op in cov:
            row['numerical_covariance_valid']=cov[op]['numerical_valid']
            saved_r=next(x for x in cov[op]['restriction_covariance'] if x['contrast']==row['contrast_id'])
            ev=np.asarray(saved_r['eigenvalues']);row['restriction_covariance_rank']=saved_r['rank']
            row['restriction_covariance_positive']=bool(ev.min()>1e-12*max(1,np.max(abs(ev))) and saved_r['condition']<=1e12)
        row.update(effective_fit_id=m.get('fit_id',mid),point_qualified=m['diagnostics']['finite_reliable_point'],effect_AME=fx.AME.iloc[0] if len(fx)==1 else None,complete_composition_AME_pp=json.dumps(fx.AME.tolist()) if len(fx)>1 else None,CMR=fx.CMR.iloc[0] if len(fx)==1 else None,raw_p=None,Holm_adjusted_p=None,Wald=None,SE=None,CI_low=None,CI_high=None,substantive_inference_qualified=False,family_size=11,Holm_internal_input=1.,reason='Original fixed-city dependence/asymptotics qualification unresolved; numerical remediation does not change inference assumptions')
        rows.append(row)
    csv('primary_hypothesis_results_v2.csv',rows)
    write(OUT/'substantive_inference_qualification_v2.json',{'formal_qualified_comparisons':0,'family_size':11,'Wald_SE_CI_raw_p_Holm_p':'NA for all11','PC05_PC06_df':4,'fixed_spatial_primary':'Wendland1000','existing_PC01_PC06_qualification_unchanged':True,'new_inference_methods':0,'placeholder1_is_not_empirical_p':True,'remaining_barrier':'Single fixed city, unknown dependence range, sparse kernel support, no supported spatial asymptotics;12-cluster rank deficiency persists'})
    checkpoint('R21','Inference gate unchanged; all11 formal tests NA')
if __name__=='__main__':
    if (OUT/'unit65a_checkpoint.json').exists() and read(OUT/'unit65a_checkpoint.json').get('checkpoint')=='R25':raise SystemExit('R25 sealed; retain saved results, STOP.')
    reconcile();covariance();moran();hypotheses()
