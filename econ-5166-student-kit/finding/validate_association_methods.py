"""Unit6.1 bounded, durable SYNTHETIC-only numerical validation.

No import or read of Taipei analytical/event/environment data. Numerical helpers
are compared with centered differences, closed forms, packages and nested loops.
"""
import json,sys,time,warnings
import numpy as np,pandas as pd
from scipy.special import expit
from scipy.stats import chi2
from statsmodels.stats.multitest import multipletests
import statsmodels.api as sm
from unit61_control import OUT,save,read,sha,ledger_start,ledger_end,checkpoint,TOL
from association_methods import fractional_response_methods as fr
from association_methods import multivariate_fractional_methods as mf
from association_methods import count_association_methods as cm
from association_methods import spatial_score_covariance as sc
from association_methods import association_marginal_effects as me
from association_methods.association_multiple_testing import holm
MODEL_DIR=OUT/'synthetic_models'
def scalar_error(a,b):
    a=np.asarray(a,float);b=np.asarray(b,float);ab=float(np.max(abs(a-b)));return {'absolute_max':ab,'standardized_max':ab/max(1.,float(np.max(abs(a))),float(np.max(abs(b))))}
def derivative(fn,b):
    b=np.asarray(b,float);base=np.atleast_1d(fn(b));J=np.empty((base.size,len(b)))
    for k in range(len(b)):
        h=1e-5*max(1,abs(b[k]));u=b.copy();v=b.copy();u[k]+=h;v[k]-=h;J[:,k]=(np.atleast_1d(fn(u)).ravel()-np.atleast_1d(fn(v)).ravel())/(2*h)
    return J
def run_call(identifier,family,case,fn):
    MODEL_DIR.mkdir(parents=True,exist_ok=True);npz=MODEL_DIR/(identifier+'.npz');meta=MODEL_DIR/(identifier+'.json')
    if meta.exists():
        m=read(meta)
        if m['status']=='expected_rejection':return {'rejected':True,'reason':m['reason']}
        assert sha(npz)==m['array_sha256'];a=np.load(npz,allow_pickle=False);r={k:a[k] for k in a.files};r.update(m['metadata']);return r
    ledger_start(identifier,family,case,'optimizer / estimator call');start=time.perf_counter()
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter('always')
        try:r=fn()
        except ValueError as e:
            if not case.startswith('expected_failure:'):ledger_end(identifier,'unexpected_failure',{'error':str(e)});raise
            m={'status':'expected_rejection','reason':str(e),'case':case,'seconds':time.perf_counter()-start};meta.write_text(json.dumps(m,indent=2),encoding='utf-8');ledger_end(identifier,'expected_rejection',m);return {'rejected':True,'reason':str(e)}
    arrays={k:v for k,v in r.items() if isinstance(v,np.ndarray)};metadata={k:v for k,v in r.items() if isinstance(v,(str,int,float,bool,dict)) and k not in arrays}
    np.savez_compressed(npz,**arrays);m={'status':'completed','metadata':metadata,'array_sha256':sha(npz),'case':case,'warnings':[str(w.message) for w in ws],'seconds':time.perf_counter()-start};meta.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8');ledger_end(identifier,'completed',{'array_sha256':m['array_sha256'],'seconds':m['seconds'],'warnings':m['warnings']});return r
def package_glm(X,y,family,**kw):
    r=sm.GLM(y,X,family=family,**kw).fit(cov_type='HC0')
    return {'theta':np.asarray(r.params),'prediction':np.asarray(r.predict()),'score':r.model.score_obs(r.params),'H':-r.model.hessian(r.params),'covariance':np.asarray(r.cov_params()),'pearson_scale':float(r.pearson_chi2/r.df_resid),'df_resid':float(r.df_resid),'scale':float(r.scale),'diagnostics':{'optimizer_success':bool(r.converged)},'X':X,'response':np.asarray(y)}
def validation():
    rng=np.random.default_rng(61040);n=120;X=np.column_stack([np.ones(n),rng.uniform(-1.4,1.4,n),rng.normal(0,.7,n)]);N=rng.integers(6,55,n);T=rng.binomial(N,expit(X@np.array([.1,.45,-.25])));T[0]=0;T[-1]=N[-1];y=T/N
    save('synthetic_data_generation_contract.json',{'label':'Synthetic Data — Not Taipei Empirical Results','seed_response':61040,'n_response':120,'X':'intercept,Uniform(-1.4,1.4),Normal(0,.7)','N':'integer6..54','T':'Binomial(N,logistic(.1+.45x1−.25x2)); first0,lastN artificial boundary fixtures','seed_composition':61041,'composition_N':'integers5..59','seed_count':61049,'seed_coordinates':61055,'real_data_inputs':[],'no_true_empirical_inference':True})
    results={};tests=[]
    def check(name,condition,details=None,family='general'):
        if not bool(condition):
            save('validation_failure_latest.json',{'test':name,'details':details,'family':family,'preceding_checks':tests,'tolerances_unchanged':True})
            raise AssertionError(name+' '+str(details))
        tests.append({'test':name,'family':family,'status':'Pass','details':details})
    def compare(name,a,b,tol=1e-6,family='general'):
        e=scalar_error(a,b);check(name,e['standardized_max']<=tol,e,family);return e
    eq=run_call('F01_equal','fractional','Fractional equal rows with0/1',lambda:fr.fit_response(X,y));wt=run_call('F02_weighted','fractional','Denominator objective',lambda:fr.fit_response(X,y,w=N));ols=run_call('F03_OLS','fractional','OLS closed-form fit',lambda:fr.fit_response(X,y,kind='ols'))
    results.update(fractional=eq,grouped=wt,OLS=ols)
    ref=run_call('F04_SM_fractional','fractional','Independent package equal-row',lambda:package_glm(X,y,sm.families.Binomial()))
    grp=run_call('F05_SM_grouped','fractional','Independent two-column trials',lambda:package_glm(X,np.column_stack([T,N-T]),sm.families.Binomial()))
    freq=run_call('F06_SM_freq','fractional','Package frequency weights',lambda:package_glm(X,y,sm.families.Binomial(),freq_weights=N))
    var=run_call('F07_SM_var','fractional','Package variance weights',lambda:package_glm(X,y,sm.families.Binomial(),var_weights=N))
    for name,r in [('equal',eq),('weighted',wt),('OLS',ols)]:check(name+' finite/stationary',r['diagnostics']['finite_reliable_point'],r['diagnostics'],'fractional')
    compare('Fractional vs package predictions',eq['prediction'],ref['prediction'],1e-5,'fractional');compare('Grouped vs two-column predictions',wt['prediction'],grp['prediction'],1e-5,'fractional');compare('Grouped vs frequency predictions',wt['prediction'],freq['prediction'],1e-5,'fractional');compare('Grouped vs variance predictions',wt['prediction'],var['prediction'],1e-5,'fractional')
    compare('Grouped score scale vs package',wt['score'],grp['score'],1e-5,'fractional')
    b=np.array([.2,-.3,.4]);fn=lambda v:fr.components(v,X,y);compare('Fractional objective derivative',fn(b)[1],derivative(lambda v:fn(v)[0],b).ravel(),1e-6,'fractional');compare('Fractional analytical Hessian',fn(b)[2],derivative(lambda v:fn(v)[1],b),1e-5,'fractional')
    fnw=lambda v:fr.components(v,X,y,N);compare('Grouped score numeric derivative',fnw(b)[1],derivative(lambda v:fnw(v)[0],b).ravel(),1e-6,'fractional')
    compare('OLS closed form independent lstsq',ols['theta'],np.linalg.lstsq(X,y,rcond=None)[0],1e-10,'fractional')
    check('Boundary0/1 retained without pseudo-count',y.min()==0 and y.max()==1 and len(eq['prediction'])==120,family='fractional')
    HC=sc.sandwich(wt['score'],wt['H'])['covariance'];compare('Grouped village HC0 vs package group covariance',HC,grp['covariance'],1e-8,'fractional')
    dispersion=np.sum((T-N*grp['prediction'])**2/(N*grp['prediction']*(1-grp['prediction'])))/(n-X.shape[1]);compare('Grouped Pearson dispersion',dispersion,grp['pearson_scale'],1e-10,'fractional')
    save('fractional_response_method_validation.json',{'tests':[t for t in tests if t['family']=='fractional'],'point_estimation':'Validated with limitations','weights':'Equal-row fractional vs trial-weighted score differ; freq/var/trials points agree on synthetic fixture, not universal covariance equivalence','covariance_differences':{'group_vs_freq_HC0_max':float(abs(grp['covariance']-freq['covariance']).max()),'group_vs_var_HC0_max':float(abs(grp['covariance']-var['covariance']).max())},'quasi_binomial':{'Pearson_dispersion':float(dispersion),'validated_against_package':True,'not_separate_full_likelihood':True,'do_not_double_scale_robust_sandwich':True},'real_data_fits':0})
    checkpoint('08_fractional_validation',['composition validation','count','spatial','protocol','handoff'])
    # Composition cases: fixed small fixtures and independent categorical references.
    rng=np.random.default_rng(61041);composition={};reference_rows=[];deriv_rows=[]
    fixed=np.array([[4,1,0],[20,70,10],[3,4,5],[30,10,20]],float);pp,nn=mf.grouped_composition(fixed);XX=np.ones((4,1))
    ie=run_call('C01_intercept_equal','composition','Intercept-only equal village',lambda:mf.fit_composition(XX,pp));iw=run_call('C02_intercept_weighted','composition','Intercept-only weighted',lambda:mf.fit_composition(XX,pp,nn))
    compare('Intercept equal mean composition',ie['prediction'][0],pp.mean(0),1e-5,'composition');compare('Intercept weighted aggregate composition',iw['prediction'][0],fixed.sum(0)/fixed.sum(),1e-5,'composition');check('Unequal denominators distinct estimands',np.max(abs(ie['prediction']-iw['prediction']))>.01,family='composition')
    for J in [2,3,4,5]:
        BB=rng.normal(0,.3,(J-1,3));eta=np.column_stack([X@BB.T,np.zeros(n)]);pi=np.exp(eta-np.logaddexp.reduce(eta,axis=1)[:,None]);den=np.full(n,20) if J==3 else rng.integers(5,60,n);counts=np.array([rng.multinomial(int(Ni),pii) for Ni,pii in zip(den,pi)]);P=counts/den[:,None];reference=1 if J==5 else J-1
        ee=run_call(f'C{J}E','composition',f'{J} categories equal village incl empirical zeros',lambda:mf.fit_composition(X,P,reference=reference));ww=run_call(f'C{J}W','composition',f'{J} categories count weighted',lambda:mf.fit_composition(X,P,den,reference));composition[J]=(ee,ww,counts,den,reference)
        for label,r in [('equal',ee),('weighted',ww)]:
            check(f'J{J} {label} finite stationary',r['diagnostics']['finite_reliable_point'],r['diagnostics'],'composition');check(f'J{J} {label} prediction closure',np.max(abs(r['prediction'].sum(1)-1))<=1e-10,family='composition')
        if J==3:compare('Equal denominators equivalent predictions',ee['prediction'],ww['prediction'],1e-5,'composition')
        if J==2:
            # Reference last category means theta predicts category0.
            br=run_call('F08_binary_equal','fractional','Binary composition independent fractional',lambda:fr.fit_response(X,P[:,0]));bw=run_call('F09_binary_weighted','fractional','Binary composition independent grouped',lambda:fr.fit_response(X,P[:,0],den));compare('Binary composition / fractional',ee['prediction'][:,0],br['prediction'],1e-5,'composition');compare('Binary weighted / grouped',ww['prediction'][:,0],bw['prediction'],1e-5,'composition')
        if J==4:
            alt=run_call('C4REF','composition','Reference category change',lambda:mf.fit_composition(X,P,reference=0));perm=np.array([2,0,3,1]);per=run_call('C4PERM','composition','Category permutation',lambda:mf.fit_composition(X,P[:,perm],reference=int(np.where(perm==reference)[0][0])));compare('Reference prediction invariance',ee['prediction'],alt['prediction'],1e-5,'composition');compare('Category permutation invariance',ee['prediction'],per['prediction'][:,np.argsort(perm)],1e-5,'composition')
            altopt=run_call('C4NEWTON','composition','One bounded Newton-CG optimizer comparison',lambda:mf.fit_composition(X,P,reference=reference,method='Newton-CG'));compare('Single alternate optimizer',ee['prediction'],altopt['prediction'],1e-5,'composition')
            expandedX=np.repeat(X,den.astype(int),axis=0);expandedY=np.concatenate([np.repeat(np.arange(J),cc.astype(int)) for cc in counts])
            def categorical():
                res=sm.MNLogit(expandedY,expandedX).fit(disp=0,maxiter=1000,method='bfgs',gtol=1e-9)
                return {'theta':np.asarray(res.params),'prediction':np.asarray(res.predict(X)),'diagnostics':{'optimizer_success':bool(res.mle_retvals['converged'])}}
            expanded=run_call('C4EXPANDED','composition','Independent synthetic event-expanded categorical likelihood',categorical);er=compare('Grouped multinomial vs expanded events',ww['prediction'],expanded['prediction'],1e-5,'composition');reference_rows.append({'case':'J4 grouped / artificial event expanded','max_prediction_error':er['absolute_max'],'expanded_event_rows':len(expandedY),'status':'Pass'})
            # Numerical derivatives at arbitrary finite parameters, away from optimized near-zero score.
            b=np.linspace(-.3,.25,ee['theta'].size);f=lambda z:mf.components(z,X,P,reference=reference)
            eg=compare('Composition objective gradient',f(b)[1],derivative(lambda z:f(z)[0],b).ravel(),1e-6,'composition');eh=compare('Composition Hessian cross-category blocks',f(b)[2],derivative(lambda z:f(z)[1],b),1e-5,'composition');deriv_rows.extend([{'target':'objective gradient',**eg},{'target':'negative Hessian',**eh}]);check('Observed zero cells retained',np.any(P==0) and len(ee['prediction'])==n,family='composition')
    e4,w4,counts4,N4,ref4=composition[4];e5,w5,_,N5,ref5=composition[5];results.update(composition4=e4,composition4_weighted=w4,composition5=e5)
    # Explicit failure fixtures; absent category and rank fail before optimizer.
    for identifier,case,fn in [('CFAIL_ABSENT','Absent category',lambda:mf.fit_composition(X,np.column_stack([np.full(n,.5),np.full(n,.5),np.zeros(n)]))),('CFAIL_RANK','Rank deficiency',lambda:mf.fit_composition(np.column_stack([X,X[:,1]]),e4['p']))]:
        reject=run_call(identifier,'composition','expected_failure:'+case,fn);check(case+' rejected',reject.get('rejected',False),reject,'composition')
    sepX=np.column_stack([np.ones(40),np.r_[-np.ones(20),np.ones(20)]]);sepP=np.column_stack([np.r_[np.zeros(20),np.ones(20)],np.r_[np.ones(20),np.zeros(20)]])
    sep=run_call('CFAIL_SEPARATION','composition','Known separated artificial binary composition',lambda:mf.fit_composition(sepX,sepP));check('Known separation not marked reliable finite estimate',not sep['diagnostics']['finite_reliable_point'],sep['diagnostics'],'composition')
    save('composition_gradient_hessian_validation.json',{'errors':deriv_rows,'tolerance':{'score':1e-6,'H':1e-5},'nearzero_error_denominator':'max(1,maxabs analytic,maxabs numeric)','step':1e-5,'parameter_order':'category-major; reference omitted','no_tolerance_relaxation':True})
    pd.DataFrame(reference_rows).to_csv(OUT/'composition_reference_comparison.csv',index=False)
    save('multivariate_fractional_method_validation.json',{'tests':[t for t in tests if t['family']=='composition'],'reference_categories':{'synthetic_T5':'Daytime index1','synthetic_C4':'Other index3'},'closed_form_equal':ie['prediction'][0],'closed_form_weighted':iw['prediction'][0],'point_prediction_AME_gate':'Pending AME and spatial tests below; do not infer real-data reliability','real_data_fits':0})
    checkpoint('09_composition_validation',['count validation','spatial and AME','protocol','handoff'])
    # Count and offset fixtures use a different artificial generator.
    rng=np.random.default_rng(61049);nc=160;XC=np.column_stack([np.ones(nc),rng.uniform(-1,1,nc),rng.normal(0,.6,nc)]);A=rng.uniform(.2,3,nc);tt=np.full(nc,2.);off=fr.positive_log(A*tt);mu=np.exp(XC@np.array([.4,.3,-.15])+off);Y=rng.poisson(mu);Y[0]=0
    pois=run_call('P01_PPML','count','Artificial area-time offset',lambda:cm.fit_ppml(XC,Y,off));results['PPML']=pois
    intercept=run_call('P02_intercept','count','Count intercept only',lambda:cm.fit_ppml(np.ones((nc,1)),Y));compare('Poisson intercept equals sample mean',intercept['prediction'][0],Y.mean(),1e-6,'count')
    pref=run_call('P03_SM_PPML','count','Independent package Poisson reference',lambda:package_glm(XC,Y,sm.families.Poisson(),offset=off));compare('PPML independent package prediction',pois['prediction'],pref['prediction'],1e-5,'count')
    units=run_call('P04_units','count','Offset unit change same target up to intercept',lambda:cm.fit_ppml(XC,Y,off+np.log(1e6)));compare('Offset units preserve fitted expected counts',pois['prediction'],units['prediction'],1e-5,'count');compare('Offset intercept shifts correctly',units['theta'][0]-pois['theta'][0],-np.log(1e6),1e-5,'count')
    Nv=rng.integers(1,80,nc);J=rng.poisson(Nv*np.exp(.2+.1*XC[:,1]));inj=run_call('P05_valid_offset','count','Artificial valid-accident injury offset',lambda:cm.fit_ppml(XC,J,fr.positive_log(Nv)));check('Valid accident offset legal',np.isfinite(inj['prediction']).all(),family='count')
    b=np.array([.1,.2,-.15]);f=lambda z:fr.components(z,XC,Y,kind='poisson',offset=off);compare('PPML objective score',f(b)[1],derivative(lambda z:f(z)[0],b).ravel(),1e-6,'count');compare('PPML Hessian',f(b)[2],derivative(lambda z:f(z)[1],b),1e-5,'count')
    for name,fn in [('Offset zero',lambda:fr.positive_log([0,1])),('Negative count',lambda:fr.valid_y_w(XC,np.r_[-1,Y[1:]],kind='poisson')),('Rank deficiency',lambda:fr.design(np.column_stack([XC,XC[:,1]])))]:
        try:fn();rejected=False
        except ValueError:rejected=True
        check(name+' rejected',rejected,family='count')
    mumean=np.exp(XC@np.array([.4,.3,-.15])+off);alpha=.8;YNB=rng.negative_binomial(1/alpha,1/(1+alpha*mumean));nb=run_call('P06_NB2','count','NB2 estimated dispersion',lambda:cm.fit_nb2(XC,YNB,off));results['NB2']=nb
    fixed=run_call('P07_NB_fixed','count','GLM NB fixed dispersion1',lambda:package_glm(XC,YNB,sm.families.NegativeBinomial(alpha=1),offset=off));check('NB2 alpha part of parameter vector',len(nb['theta'])==XC.shape[1]+1 and nb['alpha']>0,nb['diagnostics'],'count')
    nbmodel=sm.NegativeBinomial(YNB,XC,offset=off,loglike_method='nb2')
    # Installed statsmodels initializes a fresh model in log(alpha) coordinates;
    # fitted results and the saved score/H use natural alpha. Match coordinates
    # explicitly for this independent derivative check; no optimizer is rerun.
    nbmodel._transparams=False
    bn=nb['theta'].copy();compare('NB2 full score incl alpha',nbmodel.score(bn),derivative(lambda z:nbmodel.loglike(z),bn).ravel(),1e-6,'count');compare('NB2 full Hessian incl mean-dispersion cross-block',-nb['H'],derivative(lambda z:nbmodel.score(z),bn),1e-5,'count');compare('NB2 per-row score sum',nb['score'].sum(0),nbmodel.score(bn),1e-6,'count')
    fail=fr.diagnostics(np.array([np.inf]),np.eye(1),np.zeros(1),1,False);check('Nonfinite / nonconvergence handling',not fail['finite_reliable_point'],fail,'count')
    ratio=np.exp(pois['theta'][1]*.5);px=XC.copy();px[:,1]+=.5;compare('Count conditional mean ratio',np.exp(px@pois['theta']+off)/pois['prediction'],np.full(nc,ratio),1e-10,'count')
    save('count_model_method_validation.json',{'tests':[t for t in tests if t['family']=='count'],'NB2_estimated_alpha':nb['alpha'],'NB_GLM_fixed_alpha':1.,'NB2_parameter_order':nb['parameter_order'],'NB2_spatial_inference':'Requires full-score covariance and Delta validation below; no automatic extrapolation to alpha-boundary or failed fit','PPML_mean_not_variance_assumption':True,'real_data_fits':0})
    checkpoint('10_count_validation',['spatial and AME validation','protocol','handoff'])
    results['composition5_weighted']=w5
    spatial=[];ame=[];rng=np.random.default_rng(61055);coords=rng.uniform(0,3000,(n,2));coordsC=rng.uniform(0,3000,(nc,2));K=sc.kernel(coords,1000,'wendland')
    def loop_cov(S,H,xy,h,kind):
        M=np.zeros_like(H)
        for i in range(len(S)):
            for j in range(len(S)):
                rr=np.hypot(*(xy[i]-xy[j]))/h;t=max(1-rr,0);w=t if kind=='bartlett' else t**4*(1+4*rr);M+=w*np.outer(S[i],S[j])
        Hi=np.linalg.solve(H,np.eye(len(H)));return Hi@M@Hi.T
    for name,r in results.items():
        if name=='NB2' and not r['diagnostics']['inference_eligible_curvature']:
            spatial.append({'model':name,'status':'Requires further validation','reason':'NB2 curvature/convergence failure'});continue
        xy=coordsC if len(r['X'])==nc else coords;KK=sc.kernel(xy,1000,'wendland');co=sc.sandwich(r['score'],r['H'],KK);V=co['covariance'];HC0=sc.sandwich(r['score'],r['H'])['covariance'];compare(name+' dense vs independent loop sandwich',V,loop_cov(r['score'],r['H'],xy,1000,'wendland'),1e-8,'spatial');check(name+' spatial covariance PSD/finite',co['diagnostics']['valid'],co['diagnostics'],'spatial')
        perm=np.random.default_rng(61056).permutation(len(xy));compare(name+' row permutation invariance',V,sc.sandwich(r['score'][perm],r['H'],KK[np.ix_(perm,perm)])['covariance'],1e-8,'spatial');compare(name+' coordinate/cutoff units invariance',KK,sc.kernel(xy/1000,1,'wendland'),1e-12,'spatial')
        # Scalar / vector AMEs and full analytical Jacobian, independent x and theta differences.
        if name.startswith('composition'):
            Jcat=int(r['J']);refcat=int(r['reference']);value,G=me.composition_ame(r['theta'],r['X'],Jcat,refcat,1);fn=lambda z:me.composition_ame(z,r['X'],Jcat,refcat,1)[0];numeric=derivative(fn,r['theta']);compare(name+' AME parameter Jacobian',G,numeric,1e-6,'AME');check(name+' AME closure',abs(value.sum())<=1e-10,family='AME')
            step=1e-5;Xp=r['X'].copy();Xm=Xp.copy();Xp[:,1]+=step;Xm[:,1]-=step;ng=((mf.predict(r['theta'],Xp,Jcat,refcat)-mf.predict(r['theta'],Xm,Jcat,refcat))/(2*step)).mean(0);er=compare(name+' AME x derivative',value,ng,1e-6,'AME');R=np.zeros((Jcat-1,len(r['theta'])));R[np.arange(Jcat-1),np.arange(Jcat-1)*r['X'].shape[1]+1]=1;wtest=me.wald(r['theta'],V,R)
        else:
            kind='poisson' if name in ['PPML','NB2'] else r['kind'];beta=r['theta'][:r['X'].shape[1]];offset=r.get('offset');value,g=me.response_ame(beta,r['X'],1,kind,offset);G=np.r_[g,0.] if name=='NB2' else g;ng=derivative(lambda z:me.response_ame(z,r['X'],1,kind,offset)[0],beta).ravel();er=compare(name+' AME Jacobian',g,ng,1e-6,'AME');wtest=None
        DV=me.delta(G,V);Gn=derivative(fn,r['theta']) if name.startswith('composition') else (np.r_[ng,0.] if name=='NB2' else ng);compare(name+' Delta independent Jacobian propagation',DV,np.atleast_2d(Gn)@V@np.atleast_2d(Gn).T,1e-6,'AME')
        spatial.append({'model':name,'status':'Validated with limitations','score_dimension':list(r['score'].shape),'H_dimension':list(r['H'].shape),'kernel':'Wendland; artificial cutoff1000m','minimum_eigenvalue':co['diagnostics']['minimum_eigenvalue'],'H_condition':float(np.linalg.cond(r['H'])),'HC0_diag':np.diag(HC0),'SHAC_diag':np.diag(V),'sum_score_no_extra_n':True,'wald_artificial':wtest,'inference_limitation':'Matrix and propagation validation only; finite city asymptotic assumptions not established'})
        ame.append({'model':name,'analytical_AME':np.atleast_1d(value),'numerical_error':er,'Delta_variance':np.diag(DV),'closure':float(np.atleast_1d(value).sum()) if name.startswith('composition') else None,'averaging_weights':'equal rows for this check; objective weights independent'})
    compare('Diagonal kernel equals HC0 independent formula',sc.sandwich(eq['score'],eq['H'],np.eye(n))['covariance'],np.linalg.solve(eq['H'],eq['score'].T)@np.linalg.solve(eq['H'],eq['score'].T).T,1e-10,'spatial');compare('OLS HC0 independent lstsq sandwich',sc.sandwich(ols['score'],ols['H'])['covariance'],np.linalg.inv(X.T@X)@(X.T@np.diag((y-X@ols['theta'])**2)@X)@np.linalg.inv(X.T@X),1e-10,'spatial')
    fixture=np.array([[0.,0.],[500,0],[1000,0],[1001,0],[0,0]])
    for kind in ['bartlett','wendland']:
        k=sc.kernel(fixture,1000,kind);check(kind+' self/same coordinate/cutoff/distant',k[0,0]==k[0,4]==1 and k[0,2]==k[0,3]==0 and k[0,1]>0,family='spatial')
    S=np.array([[1.,2.],[-.5,1.]]);H=np.eye(2);V=sc.sandwich(S,H,np.array([[1.,.5],[.5,1.]]))['covariance'];compare('Two-neighbor offdiagonal cross-products',V,S.T@S+.5*(np.outer(S[0],S[1])+np.outer(S[1],S[0])),1e-12,'spatial')
    try:sc.require_inference(np.array([[1,2],[2,1.]]));blocked=False
    except ValueError:blocked=True
    check('Substantive negative eigenvalue blocks inference without clipping',blocked,family='spatial')
    for label,badV in [('singular',np.ones((2,2))),('ill_conditioned',np.diag([1.,1e-13])),('negative_variance',np.diag([1.,-.1])),('asymmetric',np.array([[1.,.1],[0.,1.]]))]:
        try:sc.require_inference(badV);blocked=False
        except ValueError:blocked=True
        check(label+' covariance blocks inference',blocked,family='spatial')
    try:me.wald(np.ones(2),np.eye(2),np.array([[1,0],[1,0]]));blocked=False
    except ValueError:blocked=True
    check('Singular Wald restriction blocks p-value without pseudo-inverse',blocked,family='spatial')
    # Weight-normalization invariance and explicit weighted AME checks.
    compare('Common objective scale cancels sandwich',sc.sandwich(wt['score']*7,wt['H']*7,K)['covariance'],sc.sandwich(wt['score'],wt['H'],K)['covariance'],1e-10,'spatial')
    for name,r,weights in [('fractional',eq,N),('composition4',e4,N4)]:
        if name=='fractional':v,g=me.response_ame(r['theta'],X,1,average_weights=weights);manual=np.sum(weights*r['theta'][1]*r['prediction']*(1-r['prediction']))/weights.sum()
        else:v,g=me.composition_ame(r['theta'],X,4,ref4,1,weights);B,_=mf.coefficients(r['theta'],4,3,ref4);manual=np.average(r['prediction']*(B[:,1]-(r['prediction']@B[:,1])[:,None]),axis=0,weights=weights)
        compare(name+' explicit denominator-weighted AME average',v,manual,1e-12,'AME')
    save('association_marginal_effect_validation.json',{'tests':[t for t in tests if t['family']=='AME'],'model_results':ame,'weights':'Fit objective weights and AME averaging weights specified separately','finite_changes':'Derivative ×increment need not equal nonlinear finite prediction difference; support restrictions before true-data finite changes','real_data_effects':0})
    save('spatial_hac_synthetic_validation.json',{'tests':[t for t in tests if t['family']=='spatial'],'models':spatial,'no_extra_spatial_fit_calls':True,'real_coordinates_or_outcomes_used':False,'no_PSD_clipping':True,'covariance_choice_pending':True})
    save('synthetic_plot_data.json',{'label':'Synthetic Data — Not Taipei Empirical Results','fractional':{'x':X[:,1],'y':y,'equal_prediction':eq['prediction'],'weighted_prediction':wt['prediction']},'composition4':{'x':X[:,1],'equal_prediction':e4['prediction'],'weighted_prediction':w4['prediction']},'composition5':{'x':X[:,1],'equal_prediction':e5['prediction'],'weighted_prediction':w5['prediction']},'composition_intercepts':{'equal':ie['prediction'][0],'weighted':iw['prediction'][0]},'count':{'x':XC[:,1],'y':Y,'prediction':pois['prediction'],'area_time':A*tt,'valid_N':Nv,'injury_prediction':inj['prediction']},'AME':ame,'spatial':spatial})
    checkpoint('11_spatial_validation',['inference and Holm protocol','robustness','final proposal','independent verification','handoff'])
    pvals=np.array([.001,.02,.04,.005,.4,np.nan,.9,.2,.015,.07,.01]);hr=holm(pvals);refholm=multipletests(np.where(np.isnan(pvals),1,pvals),method='holm')[1];compare('Holm against independent installed implementation',hr['adjusted_with_placeholders'],refholm,1e-12,'Holm');check('Unavailable test preserves11 family slots',hr['family_size']==11 and np.isnan(hr['adjusted_actual'][5]) and hr['adjustment_inputs'][5]==1,family='Holm')
    for pv in [np.zeros(4),np.ones(4),np.array([.02,.02,.03,.4])]:
        compare('Holm boundary/ties '+str(pv.tolist()),holm(pv)['adjusted_actual'],multipletests(pv,method='holm')[1],1e-12,'Holm')
    try:holm([.2,-.1]);blocked=False
    except ValueError:blocked=True
    check('Holm illegal p rejected',blocked,family='Holm')
    json_hr={k:([None if not np.isfinite(z) else float(z) for z in v] if isinstance(v,np.ndarray) else v) for k,v in hr.items()}
    save('multiple_testing_synthetic_validation.json',{'tests':[t for t in tests if t['family']=='Holm'],'artificial_example':json_hr,'NA_serialization':'Unavailable actual p and adjusted p are JSON null; adjustment placeholders remain explicit1','real_pvalues':0,'does_not_repair_invalid_spatial_p':True})
    save('unit61_independent_numerical_verification.json',{'tests':tests,'test_count':len(tests),'passed':len(tests),'separate_implementations':['centered objective and gradient derivatives','closed-form composition means and OLS','statsmodels GLM and artificial event-expanded categorical','nested distance/score outer-product loops','independent x and parameter derivatives for AME/Delta','statsmodels Holm reference'],'tolerances_frozen_before_calls':True,'real_data_fits_correlations':0})
    print({'numeric_checks':len(tests),'synthetic_fit_calls':len(read(OUT/'synthetic_experiment_registry.json')['calls']),'all_passed':True})
if __name__=='__main__':validation()
