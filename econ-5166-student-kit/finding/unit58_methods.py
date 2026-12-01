"""Installed code inspection and independent artificial API smoke tests ONLY.

No function in this module reads association CSVs, event records or actual B/A/C.
"""
import importlib,importlib.metadata,inspect,warnings
import numpy as np
from unit58_control import ROOT,read,save,sha,checkpoint
def run():
    packages=[];mods={}
    for name in ['pandas','numpy','scipy','statsmodels','sklearn','geopandas','shapely','libpysal','esda','spreg','linearmodels','pysal','nbformat','nbclient']:
        try:
            m=importlib.import_module(name);mods[name]=m
            packages.append({'package':name,'version':getattr(m,'__version__','not exposed'),'import_status':'Available','local_module':m.__file__,'capability':'Inspected installed API only','limitations':'No new installation; execution does not approve estimand/inference'})
        except Exception as e:packages.append({'package':name,'version':None,'import_status':'Unavailable in current environment','reason':type(e).__name__+': '+str(e)})
    save('statistical_package_inventory.json',{'packages':packages,'network_or_install':False,'environment_changed':False})
    tests=[];calls=[];evidence=[]
    def test(name,fn,fit=False):
        with warnings.catch_warnings(record=True) as ws:
            warnings.simplefilter('always')
            try:
                if fit:calls.append(name)
                ans=fn();tests.append({'test':name,'status':'Pass','result':ans,'warnings':[str(w.message) for w in ws]})
            except Exception as e:tests.append({'test':name,'status':'Unavailable / requires further validation','reason':type(e).__name__+': '+str(e),'warnings':[str(w.message) for w in ws]})
    methods=[]
    if 'statsmodels' in mods:
        import statsmodels.api as sm
        from statsmodels.stats import sandwich_covariance as sw
        rng=np.random.default_rng(58052);n=120;x=np.linspace(-1.5,1.5,n);X=sm.add_constant(np.column_stack([x,np.sin(np.arange(n))]));pr=1/(1+np.exp(-(.2+.4*x)));N=rng.integers(5,25,n);success=rng.binomial(N,pr);f=success/N;f[0]=0;f[-1]=1
        # All arrays above are synthetic; no real research inputs are loaded.
        cache={}
        def glm(name,y,family,**kwargs):
            r=sm.GLM(y,X,family=family,**kwargs).fit(cov_type='HC1');cache[name]=r
            assert np.isfinite(r.predict()).all()
            return {'converged':bool(r.converged),'N':n,'cov_type':r.cov_type,'prediction_min':float(r.predict().min()),'prediction_max':float(r.predict().max()),'params_count':len(r.params)}
        def ols():
            r=sm.OLS(f,X).fit(cov_type='HC1');cache['OLS']=r;return {'N':int(r.nobs),'cov_type':r.cov_type,'prediction_finite':bool(np.isfinite(r.predict()).all())}
        test('synthetic_OLS_HC1',ols,True)
        test('synthetic_fractional_logit_equal_rows_boundaries',lambda:glm('fractional',f,sm.families.Binomial()),True)
        test('synthetic_grouped_binomial_success_failure',lambda:glm('grouped',np.column_stack([success,N-success]),sm.families.Binomial()),True)
        test('synthetic_binomial_freq_weights',lambda:glm('frequency',success/N,sm.families.Binomial(),freq_weights=N),True)
        test('synthetic_binomial_var_weights',lambda:glm('variance',success/N,sm.families.Binomial(),var_weights=N),True)
        def quasi():
            r=sm.GLM(success/N,X,family=sm.families.Binomial(),var_weights=N).fit(scale='X2');cache['quasi']=r
            return {'scale':float(r.scale),'implementation':'Binomial quasi-score with Pearson scale, not a distinct likelihood or universally interchangeable QuasiBinomial family','covariance':'Pearson scale only; formal robust and spatial contracts pending'}
        test('synthetic_Pearson_scale_binomial',quasi,True)
        exposure=rng.uniform(.4,3,n);counts=rng.poisson(exposure*np.exp(.5+.3*x));counts[0]=0
        test('synthetic_Poisson_log_offset_HC1',lambda:glm('poisson',counts,sm.families.Poisson(),offset=np.log(exposure)),True)
        test('synthetic_GLM_NB_fixed_alpha_HC1',lambda:glm('glm_nb',counts,sm.families.NegativeBinomial(alpha=1.0),offset=np.log(exposure)),True)
        def discrete_nb():
            y=rng.negative_binomial(2,2/(2+exposure*np.exp(.5+.3*x)))
            r=sm.NegativeBinomial(y,X,offset=np.log(exposure),loglike_method='nb2').fit(disp=0,cov_type='HC1',maxiter=200)
            return {'converged':bool(r.mle_retvals['converged']),'estimated_alpha':float(r.params[-1]),'cov_type':r.cov_type,'predictions_finite':bool(np.isfinite(r.predict()).all())}
        test('synthetic_discrete_NB2_estimated_alpha_HC1',discrete_nb,True)
        def multinomial():
            y=rng.integers(0,4,n);r=sm.MNLogit(y,X).fit(disp=0,maxiter=200);pred=r.predict()
            assert np.allclose(pred.sum(axis=1),1)
            cache['multinomial']=r
            return {'input':'one categorical response per artificial observation','converged':bool(r.mle_retvals['converged']),'prediction_max_sum_error':float(abs(pred.sum(axis=1)-1).max()),'reference_category':'original synthetic category0; K−1 coefficients','does_not_certify_grouped_counts_or_equal_village_target':True}
        test('synthetic_categorical_MNLogit_simplex',multinomial,True)
        def ame():
            r=cache['fractional'];m=r.get_margeff(at='overall');v=np.asarray(m.margeff)
            return {'finite':bool(np.isfinite(v).all()),'average':'Unweighted empirical average of synthetic rows','warning':'get_margeff API support with weights must be checked separately; weighted API may ignore weights, so never infer weighted AME from this test'}
        test('synthetic_unweighted_fractional_AME',ame)
        def cluster_cov():
            r=cache['OLS'];v=sw.cov_cluster(r,np.arange(n)%12)
            return {'shape':list(v.shape),'finite':bool(np.isfinite(v).all()),'clusters':12,'limitation':'API success does not solve finite12-cluster inference; no actual district inference computed'}
        test('synthetic_district_cluster_covariance_API',cluster_cov)
        test('synthetic_Poisson_Pearson_dispersion',lambda:{'Pearson_over_df':float(cache['poisson'].pearson_chi2/cache['poisson'].df_resid),'meaning':'diagnostic API only; not a data-driven research family choice'})
        for obj in [sm.GLM,sm.MNLogit,sm.NegativeBinomial,sm.families.Binomial,sw.cov_cluster,sw.cov_hac]:
            path=inspect.getsourcefile(obj); evidence.append({'API':obj.__module__+'.'+obj.__name__,'signature':str(inspect.signature(obj)),'local_source':path,'local_source_sha256':sha(path),'doc_summary':(inspect.getdoc(obj) or '')[:1000]})
        mnsource=inspect.getsource(sm.MNLogit.loglike)
        save('installed_API_evidence.json',{'APIs':evidence,'MNLogit_loglike_source':mnsource,'interpretation':'Local loglike consumes internally encoded category indicators; categorical smoke test does not validate count matrix likelihood with trial weights. No custom real estimator implemented.','GLM_weight_caution':'freq_weights replicate likelihood contribution, var_weights change variance/scale, two-column response encodes trials; equal-village fractional mean targets differ even if particular coefficient solutions coincide. Robust df/scale, score and AME weighting must be assessed separately.'})
    def method(name,inputs,support,lim,pending,status='Available with limitations'):
        methods.append({'method':name,'required_inputs':inputs,'data_available':'Existing numerators / denominators and raw variables; eligibility per outcome','package_support':support,'status':status,'inference_limitation':lim,'pending_decision':pending,'research_approved':False,'actual_research_fits':0})
    smok={r['test']:r['status'] for r in tests};smavailable='statsmodels' in mods
    method('OLS','raw continuous response; X; sample','statsmodels OLS / HC1 artificial test' if smavailable else 'Unavailable','Bounded fitted values not guaranteed; HC1 not spatial robust','baseline role/sample/functional form',status='Available with limitations' if smavailable else 'Unavailable in current environment')
    method('Fractional Logit','raw T/N with N>0, including0/1; equal village rows','GLM Binomial logit, artificial boundary / HC1 / AME tests','Quasi-mean estimating equations, not Bernoulli event independence; HC1 not spatial; AME average must match target','equal-village vs denominator weighting; district FE; finite/spatial inference')
    method('Grouped Binomial','[T,N−T], integer0≤T≤N; N>0','GLM two-column artificial test','Trials weight the score; not equal-village fractional objective; overdispersion/dependence','trial likelihood/working mean; robust variance; effective denominators')
    method('Quasi-Binomial','T/N,N; variance/scale contract','Binomial GLM Pearson scale API; no distinct family selection','Scale estimate is not a separate true likelihood; HC/spatial/finite-sample implications require validation','dispersion treatment and compatible weights')
    method('T5/C4 categorical Multinomial Logit','mutually exclusive full categories; reference; count and own common N','MNLogit categorical artificial prediction simplex passed' if smavailable else 'Unavailable','API for categorical observations does not establish grouped count matrix or equal-village composition objective','grouped likelihood / village weighting / inference / zero-count cases','Requires further validation')
    method('Grouped multinomial / equal-village composition','K counts summing own N, common X, K−1 parameters','No validated production grouped likelihood / village-equal weighted implementation in this unit','Event-expanded categorical likelihood targets trial-weighted objective; cannot infer village-equal estimator support','Select/validate implementation in6.1; do not expand real events now','Requires further validation')
    method('Poisson / PPML','nonnegative observed N or J; positive compatible exposure','GLM Poisson, log-offset / HC1 artificial tests','PPML robust mean conditions differ from Poisson full distribution; overdispersion diagnostic not an automatic switch; non-traffic offset','outcome count scope; offset; sandwich/spatial inference')
    method('Negative Binomial GLM fixed alpha','nonnegative count, X, optional offset; alpha fixed','GLM NB alpha1 artificial test','Fixed alpha is assumed, not estimated by this implementation','whether justified alpha and estimand / inference')
    method('Negative Binomial NB2 estimated alpha','nonnegative count, X, optional offset','discrete NB2 estimated-alpha artificial test','Distinct likelihood/dispersion estimator; convergence alone not adequacy','distribution; alpha; dependence; marginal predictions')
    method('Area / valid accident / time offset','positive A×t / Nvalid / t matched numerator','GLM offset API artificial; actual domains audited separately','log0 undefined; coefficient fixed1 is substantive; area is not traffic exposure','offset meaning; zero denominator exclusions matched-sample comparisons')
    wpath='finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json';w=read(ROOT/wpath)
    spatial={'original_weight_source':wpath,'sha256':sha(ROOT/wpath),'CRS':'EPSG3826','distance_unit':'metre','coordinate_source':'saved interior representative_points_m; no new geometry or search','diagnostics':w['diagnostics'],'district_fixed_effects':'Design matrix dummies / omitted category available; no actual design matrix or model fitted','residual_Moran':'Need fitted model residual definition + exact ID order; original variable Moran not residual evidence','LODO':'Finite12 districts, geography sensitivity, not spatial adjustment','district_cluster_covariance':'Statsmodels artificial covariance API inspected; only12 clusters, correction/estimand unresolved','spatial_HAC':'Conley-type estimator not validated for fractional/binomial/count score sandwich; statsmodels generic time-series HAC is not distance Conley','distance_threshold_selected':False,'SpatialLag_Error':'Not necessary/selected; package presence does not certify GLM compatibility','packages':{p:p in mods for p in ['libpysal','esda','spreg','linearmodels']},'formal_inference_approved':False}
    if 'libpysal' in mods and 'esda' in mods:
        def moran():
            W=mods['libpysal'].weights.W({0:[1,2],1:[0,3],2:[0,3],3:[1,2]},silence_warnings=True);W.transform='r'
            obj=mods['esda'].Moran(np.array([1.,3.,2.,4.]),W,permutations=0)
            return {'I':float(obj.I),'permutations':0,'synthetic_nodes':4,'no_research_residuals':True}
        test('synthetic_Moran_input_format',moran)
    else:
        # Explicit calculation confirms a format/formula, not availability of an installed esda API.
        W=np.array([[0,1,1,0],[1,0,0,1],[1,0,0,1],[0,1,1,0]],float)/2;v=np.array([1,3,2,4.]);v-=v.mean()
        I=4/W.sum()*(v@W@v)/(v@v)
        tests.append({'test':'synthetic_Moran_formula_only','status':'Pass','I':float(I),'esda_API':'Unavailable in current environment','limitation':'Formula check only; no research Moran or inference'})
    save('spatial_method_feasibility.json',spatial)
    method('Residual Moran I','model-compatible residuals + original order / weights','esda/libpysal available' if 'esda' in mods and 'libpysal' in mods else 'Existing custom original formula, external esda API unavailable','No model residuals yet; finite/spatial inference undecided','residual type / original W / zero isolates handling','Requires further validation')
    method('Spatial HAC / Conley','model scores, bread, projected distances, kernel/cutoff','No validated compatible estimator under current approved scope','Generic HAC or spatial regression API insufficient; no threshold chosen','implementation validation; estimand and bandwidth','Requires further validation')
    method('District clustered covariance / FE / LODO','12 district labels; model score and design','artificial OLS cluster API / fixed categorical design; no true-data fit','Only12 clusters; FE does not remove all within-district spatial dependence','finite-cluster inference and spatial residual strategy','Requires further validation')
    save('chapter6_method_feasibility_registry.json',{'methods':methods,'smoke_results':smok,'formal_method_selection':False,'weights_equivalence':'freq / var / trial inputs and equal-village scores are not freely interchangeable; AME averaging weights separate','data_roles_and_inference_contract_pending':True})
    save('synthetic_method_smoke_tests.json',{'seed':58052,'synthetic_only':True,'real_data_paths_loaded':[],'fit_calls':len(calls),'fit_call_names':calls,'API_calls_not_fits':len(tests)-len(calls),'tests':tests,'actual_research_fits':0,'clustering_refits':0,'not_method_approval':True})
    checkpoint('10_method_feasibility',['descriptive integration','independent verification','handoff'])
    print({'installed':len(mods),'synthetic_fit_calls':len(calls),'actual_research_fits':0,'tests':[(r['test'],r['status']) for r in tests]})
if __name__=='__main__':run()
