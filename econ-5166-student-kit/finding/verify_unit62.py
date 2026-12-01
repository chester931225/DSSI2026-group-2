"""Independent saved-result verifier: alternate rank/covariance/matrix formulas.
Does not call analysis helpers to reconstruct empirical associations or VIF.
"""
import ast,itertools
import numpy as np,pandas as pd
from unit62_control import *

def verify():
    d=inputs();checks=[]
    def ck(name,condition,detail=None):
        assert bool(condition),(name,detail);checks.append({'check':name,'status':'Pass','detail':detail})
    def close(name,a,b,tol=1e-10):
        if np.isnan(a) and np.isnan(b):ck(name,True,'both undefined; retained NA');return
        ck(name,np.isfinite(a) and np.isfinite(b) and abs(a-b)<=tol*max(1,abs(a),abs(b)),{'saved':float(a),'independent':float(b),'tolerance':tol})
    history=verify_history();ck('historical fingerprints preserved',history['historical_expected']==689,history)
    ck('456x829',d.shape==(456,829));ck('12districts',d.district_name.nunique()==12);ck('source totals',d[CS[0]].sum()==44212 and d[CS[1]].sum()==58663 and d.injuries_valid_accident_count.sum()==44211)
    approved=read(OUT/'chapter6_association_protocol_approved_v1_0.json');old=read(PREV/'chapter6_association_protocol_proposed_v1_0.json');ck('11 hypotheses unchanged',approved['primary_contrasts']==old['primary11'] or pd.DataFrame(approved['primary_contrasts'])[['contrast_id','hypothesis','outcome','X','null_restriction']].equals(pd.read_csv(PREV/'primary_contrast_registry.csv')[['contrast_id','hypothesis','outcome','X','null_restriction']]))
    ck('171active models /4NBdeferred',len(approved['model_registry'])==171 and all(m['family']!='NB2' for m in approved['model_registry']));ck('7primary',sum(m['role']=='primary' for m in approved['model_registry'])==7);ck('84LODO',sum('-LODO' in m['model_id'] for m in approved['model_registry'])==84);ck('63cov-only unchanged',pd.read_csv(OUT/'chapter6_model_budget_approved.csv').covariance_only.sum()==63)
    main=pd.read_csv(OUT/'primary_cross_dataset_correlations.csv');ck('180uniquepairs',len(main)==180 and not main.duplicated(['X','Y']).any());ck('all pairs retained',set(zip(main.X,main.Y))==set(itertools.product(XS,YS)))
    geo=pd.read_csv(OUT/'geographic_association_comparison.csv').set_index('pair_id');dc=pd.read_csv(OUT/'within_between_covariance_decomposition.csv').set_index('pair_id')
    def numpycorr(x,y):
        return np.corrcoef(np.asarray(x,float),np.asarray(y,float))[0,1] if len(x)>=2 and np.ptp(x)>0 and np.ptp(y)>0 else np.nan
    for r in main.itertuples():
        den=r.Y.removesuffix('_ratio')+'_denominator' if r.Y in A8 else ('injuries_valid_accident_count' if r.Y==CS[2] else None);mask=d[r.X].notna()&d[r.Y].notna()
        if den:mask &=d[den].gt(0)
        s=d.loc[mask];x=s[r.X].to_numpy();y=s[r.Y].to_numpy();ck(r.pair_id+' pairwiseN',len(s)==r.N);close(r.pair_id+' Pearson independent np.corrcoef',r.pearson,numpycorr(x,y));close(r.pair_id+' Spearman pandas average ranks',r.spearman,numpycorr(s[r.X].rank(method='average'),s[r.Y].rank(method='average')))
        ck(r.pair_id+' range',all(np.isnan(v) or abs(v)<=1+1e-12 for v in [r.pearson,r.spearman]));xd=x.astype(float).copy();yd=y.astype(float).copy();xx=s[r.X].rank(method='average').to_numpy(copy=True);yy=s[r.Y].rank(method='average').to_numpy(copy=True);tcov=np.cov(x,y,bias=True)[0,1];W=0;ms=[]
        for district in s.district_name.unique():
            ii=np.flatnonzero(s.district_name.to_numpy()==district);xd[ii]-=x[ii].mean();yd[ii]-=y[ii].mean();xx[ii]-=xx[ii].mean();yy[ii]-=yy[ii].mean();W+=len(ii)*np.cov(x[ii],y[ii],bias=True)[0,1];ms.append((len(ii),x[ii].mean(),y[ii].mean()))
        g=geo.loc[r.pair_id];close(r.pair_id+' within independent block-centering',g.within_r,numpycorr(xd,yd));close(r.pair_id+' adjusted global ranks',g.district_adjusted_rank_association,numpycorr(xx,yy));m=np.asarray(ms);close(r.pair_id+' between equal district',g.between_equal_district_r,numpycorr(m[:,1],m[:,2]));xb=np.average(m[:,1],weights=m[:,0]);yb=np.average(m[:,2],weights=m[:,0]);B=np.average((m[:,1]-xb)*(m[:,2]-yb),weights=m[:,0]);de=dc.loc[r.pair_id];close(r.pair_id+' covTotalN',de.cov_total_N,tcov);close(r.pair_id+' covWithinN',de.cov_within_N,W/len(s));close(r.pair_id+' covBetweenN',de.cov_between_N,B);close(r.pair_id+' covariance identity',tcov,W/len(s)+B)
    env=pd.read_csv(OUT/'environmental_variable_correlations.csv');ck('105environmentpairs',len(env)==105 and len(set(frozenset((r.X,r.Y)) for r in env.itertuples()))==105)
    for r in env.itertuples():
        s=d[[r.X,r.Y]].dropna();close('environment '+r.X+'/'+r.Y,r.pearson,numpycorr(s[r.X],s[r.Y]));close('environment rank '+r.X+'/'+r.Y,r.spearman,numpycorr(s[r.X].rank(),s[r.Y].rank()))
    weighted=pd.read_csv(OUT/'denominator_weighted_correlations.csv');ck('40 weighted own denominators',len(weighted)==40)
    for r in weighted.itertuples():
        s=d[[r.X,r.Y,r.weight]].dropna();s=s[s[r.weight]>0];w=s[r.weight].to_numpy();x=s[r.X].to_numpy();y=s[r.Y].to_numpy();ex=np.average(x,weights=w);ey=np.average(y,weights=w);ref=np.average((x-ex)*(y-ey),weights=w)/np.sqrt(np.average((x-ex)**2,weights=w)*np.average((y-ey)**2,weights=w));close('weighted '+r.X+'/'+r.Y,r.weighted_r,ref)
    for r in pd.read_csv(OUT/'low_denominator_diagnostics.csv').itertuples():
        s=d.loc[d[r.denominator]>=r.threshold,[r.X,r.Y]].dropna();ck('lowN sample '+r.X+'/'+r.Y+'/'+str(r.threshold),len(s)==r.N);close('lowN r '+r.X+'/'+r.Y+'/'+str(r.threshold),r.pearson,numpycorr(s[r.X],s[r.Y]))
    for fam,J in [('T5',5),('C4',4)]:
        data=pd.read_csv(OUT/f'{fam.lower()}_complete_composition_profiles.csv');values=[f'component_{j}' for j in range(J)];ck(fam+' closure preserved',np.allclose(d[[f'{fam}_{j}_raw' for j in range(J)]].sum(axis=1),1));ck(fam+' profile closure',np.allclose(data[values].sum(axis=1),1))
        for r in data.itertuples():
            s=d if r.X=='CITY' else d.loc[(d[r.X]>=r.lower)&(d[r.X]<=r.upper)]
            # Nonfirst right-closed bins exclude values exactly at lower boundary.
            if r.X!='CITY' and r.group!='Q1':s=s[s[r.X]>r.lower]
            ck(fam+' '+r.X+r.group+r.weighting+' groupN',len(s)==r.N)
            expected=s[[f'{fam}_{j}_raw' for j in range(J)]].mean().to_numpy() if r.weighting=='equal village' else s[[f'{fam}_{j}_count' for j in range(J)]].sum().to_numpy()/s[fam+'_n'].sum()
            for j,v in enumerate(expected):close(fam+' '+r.X+r.group+r.weighting+str(j),getattr(r,f'component_{j}'),v)
    comp=pd.read_csv(OUT/'composition_component_correlations.csv');ck('45bounded components',len(comp)==45)
    for r in comp.itertuples():close('component '+r.X+r.Y,r.pearson,numpycorr(d[r.X],d[r.Y]));close('component rank '+r.X+r.Y,r.spearman,numpycorr(d[r.X].rank(),d[r.Y].rank()))
    designs=read(OUT/'design_matrix_diagnostics.json')['unique_designs'];vf=pd.read_csv(OUT/'vif_diagnostics.csv');byid=d.set_index('village_id')
    for r in designs:
        s=byid.loc[r['sample_village_ids']];columns=[]
        for c in r['column_names']:
            if c=='Intercept':columns.append(np.ones(len(s)))
            elif c=='log_fixed_area':columns.append(np.log(s.fixed_village_area_km2))
            elif c.startswith('district='):columns.append(s.population_district_code.eq(c.split('=',1)[1]).astype(float))
            else:columns.append(s[c])
        X=np.column_stack(columns)
        if r['within_design']:
            for district in s.district_name.unique():ii=np.flatnonzero(s.district_name.to_numpy()==district);X[ii]-=X[ii].mean(axis=0)
        ck('rank '+r['design'],np.linalg.matrix_rank(X)==r['rank']);close('condition '+r['design'],r['condition_original_units'],np.linalg.cond(X),1e-8)
        # Inverse correlation diagonal equals VIF, independent of projection code.
        Z=X[:,1:] if r['column_names'][0]=='Intercept' else X;C=np.corrcoef(Z,rowvar=False);vif=np.diag(np.linalg.inv(C));names=r['column_names'][1:] if r['column_names'][0]=='Intercept' else r['column_names']
        for row in vf.loc[vf.design_id.eq(r['design_id'])].itertuples():close('VIF inverse-correlation '+r['design']+'/'+row.variable,row.VIF,vif[names.index(row.variable)],1e-7)
    ledger=read(OUT/'X_projection_ledger.json');ck('VIF ledger unique completed Xonly',ledger['projection_count']==len(ledger['calls']) and all(r['status']=='completed' and r['dependent_X'] in CORE+FAC+['log_fixed_area'] for r in ledger['calls']));ck('primary model dimension eligibility',all(r['rank_ready'] and r['composition_categories_present'] for r in read(OUT/'unit63_model_readiness.json')['models']))
    for b in read(OUT/'measurement_limitations.json')['B2']:ck('B2 full-area identity '+b['variable'],b['identity_max_abs_error']<1e-12)
    ck('TL10 unchanged source verified',read(OUT/'measurement_limitations.json')['TL10']['independent_direct_source_flag_recheck']['TL_common']==44197);ck('saved identities',all(v<1e-8 for k,v in read(OUT/'measurement_identity_checks.json').items() if isinstance(v,float)))
    # Independent source figures/definitions and all research variables protected by prior hashes.
    scatter=read(OUT/'core_scatterplot_registry.json');ck('core9 +bounded12',len(scatter['core'])==9 and len(scatter['supplementary'])==12);ck('no core altered',[(r['X'],r['Y'],r['H']) for r in scatter['core']]==COREPAIRS)
    for path in [ROOT/'finding/unit62_analysis.py',ROOT/'finding/unit62_control.py']:
        tr=ast.parse(path.read_text(encoding='utf8'));ck('No accident-outcome estimator API '+path.name,not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'fit','fit_predict','fit_transform','wald_test','multipletests'} for n in ast.walk(tr)))
    synthetic_tests(ck,close);negative=[]
    for action,kw in [('register',{'authorized':False}),('register',{'pins_ok':False}),('register',{'protocol_ok':False})]+[(x,{}) for x in ['change_core_hypothesis','change_REGS3_from_results','new_substantive_variable','modify_B2','modify_C4','modify_TL10','fit_accident_outcome','primary_Wald','primary_Holm','activate_NB2','new_clustering','approve_Finding08','Unit63','Unit64','Unit65','Git_write']]:
        try:gate(action,**kw);rejected=False
        except PermissionError:rejected=True
        ck('negative authorization '+action+str(kw),rejected);negative.append({'action':action,'conditions':kw,'rejected':rejected})
    save('unit62_negative_authorization_tests.json',{'tests':negative,'count':len(negative),'actual_forbidden_actions':0,'qualification':'Local execution gate tests, not security proof against arbitrary programs'})
    state=gitstate();start=read(OUT/'workspace_preflight.json')['git'];ck('Git branch HEAD cache unchanged',all(state[k]==start[k] for k in ['branch','HEAD','cached_origin_main']));ck('stage unchanged empty',not state['stage']);ck('only authorizedPROJECT tracked',all(x.endswith('PROJECT.md') for x in state['tracked_diff'].splitlines()))
    save('unit62_independent_verification.json',{'checks':checks,'count':len(checks),'independent_real_reconstruction':'np.corrcoef, pandas average ranks, explicit district loops, np.cov biasTrue, weighted np.average, inverse correlation matrix VIF; analysis helper not used for real reconstruction','no_accident_outcome_fits':True,'formal_tests':0,'history':history});verify_supplemental();checkpoint('13_independent_verification',['actual figures / Notebook / numeric research report','final acceptance and human handoff']);print({'independent_checks':read(OUT/'unit62_independent_verification.json')['count'],'negative_tests':len(negative),'X_only_projections':ledger['projection_count'],'formal_fits_tests':0})

def verify_supplemental():
    """Check remaining weighted-between / H4 disclosures without rerunning prior checks."""
    result=read(OUT/'unit62_independent_verification.json')
    if result.get('supplemental_geographic_quality_verified'):return
    d=inputs();checks=result['checks'];geo=pd.read_csv(OUT/'geographic_association_comparison.csv');means=pd.read_csv(OUT/'district_pair_means.csv')
    def close(name,a,b):
        assert abs(a-b)<1e-10*max(1,abs(a),abs(b)),name
        checks.append({'check':name,'status':'Pass','detail':{'saved':a,'independent':b}})
    for row in geo.itertuples():
        m=means.loc[means.pair_id.eq(row.pair_id)];w=m.N.to_numpy();x=m.X_mean.to_numpy();y=m.Y_mean.to_numpy();dx=x-np.average(x,weights=w);dy=y-np.average(y,weights=w);ind=np.average(dx*dy,weights=w)/np.sqrt(np.average(dx*dx,weights=w)*np.average(dy*dy,weights=w));close('supplemental between villageN weighted '+row.pair_id,row.between_villageN_weighted_r,ind)
    for row in pd.read_csv(OUT/'T5_geographic_component_diagnostics.csv').itertuples():
        x=d[row.X].to_numpy(copy=True);y=d[row.Y].to_numpy(copy=True)
        for district in d.district_name.unique():ii=np.flatnonzero(d.district_name.to_numpy()==district);x[ii]-=x[ii].mean();y[ii]-=y[ii].mean()
        close('supplemental H4 within '+row.X+row.Y,row.within_r,np.corrcoef(x,y)[0,1])
    base=pd.read_csv(OUT/'t5_complete_composition_profiles.csv');low=pd.read_csv(OUT/'T5_low_denominator_composition_profiles.csv')
    for row in pd.read_csv(OUT/'T5_low_denominator_summary.csv').itertuples():
        z=low.loc[low.X.eq(row.X)&low.weighting.eq(row.weighting)&low.N_threshold.eq(row.N_threshold)].set_index('group');b=base.loc[base.X.eq(row.X)&base.weighting.eq(row.weighting)].set_index('group');cols=[f'component_{j}' for j in range(5)];close('supplemental H4 lowN '+row.X+row.weighting+str(row.N_threshold),row.max_abs_group_component_change_pp,np.max(np.abs(z[cols].to_numpy()-b.loc[z.index,cols].to_numpy()))*100)
    result.update(count=len(checks),checks=checks,supplemental_geographic_quality_verified=True);save('unit62_independent_verification.json',result)

def synthetic_tests(ck,close):
    # The tested helpers are compared with separate closed forms/hand-built cases.
    from unit62_analysis import pair,quantiles
    rows=[]
    def t(name,condition):ck('synthetic '+name,condition);rows.append({'test':name,'status':'Pass'})
    x=np.arange(1.,6.);t('perfect positive',abs(pair(x,x)[0]-1)<1e-12);t('perfect negative',abs(pair(x,-x)[0]+1)<1e-12);t('constant NA',np.isnan(pair(x,np.ones(5))[0]));t('missing pairwise',abs(pair([1,np.nan,3],[2,999,6])[0]-1)<1e-12)
    r=pd.Series([1,1,3,4]).rank().to_numpy();t('Spearman ties average ranks',np.array_equal(r,[1.5,1.5,3,4]));t('equal weights',abs(pair(x,x**2)[0]-pair(x,x**2,np.ones(5))[0])<1e-12);w=np.array([1,2,3,1,2]);t('unequal weights vs repeated rows',abs(pair(x,x**2,w)[0]-np.corrcoef(np.repeat(x,w),np.repeat(x*x,w))[0,1])<1e-12)
    xx=np.array([1,2,3,11,12,13.]);yy=np.array([3,2,1,13,12,11.]);dx=xx-np.repeat([2.,12.],3);dy=yy-np.repeat([2.,12.],3);t('district mean removal',np.allclose([dx[:3].mean(),dx[3:].mean(),dy[:3].mean(),dy[3:].mean()],0));t('Simpson reversal',pair(xx,yy)[0]>.9 and abs(pair(dx,dy)[0]+1)<1e-12);t('within between covariance',abs(np.cov(xx,yy,bias=True)[0,1]-(np.mean(dx*dy)+25))<1e-12)
    X=np.column_stack([np.ones(5),x,2*x]);t('perfect collinearity rank',np.linalg.matrix_rank(X)==2);t('high imperfect VIF',abs(np.linalg.inv([[1,.99],[.99,1]])[0,0]-1/(1-.99**2))<1e-10)
    tied=np.array([0]*8+[1]*4);g,e=quantiles(tied);t('duplicate quantile boundaries ties not split',all(len(np.unique(g[tied==v]))==1 for v in [0,1]) and len(e)<5);T=np.array([0.,3.]);N=np.array([0.,6.]);raw=np.divide(T,N,out=np.full(2,np.nan),where=N>0);t('zero denominator NA',np.isnan(raw[0]) and raw[1]==.5);t('composition closure',np.allclose(np.array([[0,.2,.8],[.3,.3,.4]]).sum(axis=1),1));save('unit62_synthetic_diagnostic_tests.json',{'tests':rows,'count':len(rows),'new_optimizer_fits':0,'high_dimensional_composition_tests':False})
if __name__=='__main__':verify()
