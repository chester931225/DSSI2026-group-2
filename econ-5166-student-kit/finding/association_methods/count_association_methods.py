"""Count model adapters; NB2 keeps alpha in full score/Hessian parameter vector."""
import numpy as np
from .fractional_response_methods import fit_response,components,positive_log,design
def fit_ppml(X,y,offset=None):return fit_response(X,y,kind='poisson',offset=offset)
def fit_nb2(X,y,offset=None):
    import statsmodels.api as sm
    X=design(X);y=np.asarray(y,float);o=np.zeros(len(y)) if offset is None else np.asarray(offset,float)
    if not np.isfinite(y).all() or np.any(y<0) or np.any(y!=np.floor(y)):raise ValueError('Invalid counts')
    model=sm.NegativeBinomial(y,X,offset=o,loglike_method='nb2');res=model.fit(disp=0,maxiter=1000,method='bfgs',gtol=1e-9)
    theta=np.asarray(res.params);S=model.score_obs(theta);H=-model.hessian(theta);alpha=float(theta[-1]);converged=bool(res.mle_retvals['converged'])
    return {'theta':theta,'score':S,'H':H,'prediction':np.asarray(res.predict()),'alpha':alpha,'parameter_order':'mean beta then alpha (reported natural alpha, not logalpha)','diagnostics':{'optimizer_success':converged,'alpha_positive':bool(alpha>1e-8),'H_condition':float(np.linalg.cond(H)),'inference_eligible_curvature':bool(converged and alpha>1e-8 and np.linalg.eigvalsh((H+H.T)/2).min()>0 and np.linalg.cond(H)<1e12)},'model':model,'result':res,'X':X,'y':y,'offset':o}
