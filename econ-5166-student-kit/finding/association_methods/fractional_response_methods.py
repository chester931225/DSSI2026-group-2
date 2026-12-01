"""OLS, fractional logit and PPML sum-score estimating equations.

Inputs: numeric arrays; caller selects a legal sample. w are objective weights,
not inverse-variance weights or AME averaging weights. No data I/O or auto-fit.
"""
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
def design(X):
    X=np.asarray(X,float)
    if X.ndim!=2 or not np.isfinite(X).all() or len(X)<X.shape[1] or np.linalg.matrix_rank(X)<X.shape[1]:raise ValueError('Rank-deficient / invalid design')
    return X
def positive_log(v):
    v=np.asarray(v,float)
    if not np.isfinite(v).all() or np.any(v<=0):raise ValueError('Offset input must be positive finite')
    return np.log(v)
def valid_y_w(X,y,w=None,kind='fractional',offset=None):
    X=design(X);y=np.asarray(y,float);w=np.ones(len(y)) if w is None else np.asarray(w,float);offset=np.zeros(len(y)) if offset is None else np.asarray(offset,float)
    if y.shape!=(len(X),) or w.shape!=y.shape or offset.shape!=y.shape or not np.isfinite(np.r_[y,w,offset]).all() or np.any(w<=0):raise ValueError('Invalid response / weights / offset')
    if kind=='fractional' and np.any((y<0)|(y>1)):raise ValueError('Fraction must include only [0,1]')
    if kind=='poisson' and (np.any(y<0) or np.any(y!=np.floor(y))):raise ValueError('Counts must be nonnegative integers')
    return X,y,w,offset
def components(theta,X,y,w=None,kind='fractional',offset=None):
    X,y,w,o=valid_y_w(X,y,w,kind,offset);eta=X@np.asarray(theta)+o
    if kind=='fractional':
        mu=expit(eta);objective=np.sum(w*(np.logaddexp(0,eta)-y*eta));curv=w*mu*(1-mu)
    elif kind=='poisson':
        with np.errstate(over='ignore'):mu=np.exp(eta)
        objective=np.sum(w*(mu-y*eta));curv=w*mu
    elif kind=='ols':
        mu=eta;objective=.5*np.sum(w*(y-mu)**2);curv=w
    else:raise ValueError(kind)
    score=X*(w*(y-mu))[:,None];H=X.T@(X*curv[:,None])
    return float(objective),-score.sum(0),H,score,mu
def diagnostics(theta,H,gradient,weight_sum,optimizer_success,condmax=1e12):
    ev=np.linalg.eigvalsh((H+H.T)/2);finite=bool(np.isfinite(theta).all() and np.isfinite(H).all());condition=float(np.linalg.cond(H)) if finite else None
    stationary=bool(np.max(abs(gradient))/weight_sum<=1e-7);positive=bool(ev.min()/weight_sum>1e-10)
    accepted=finite and stationary and positive and condition<condmax and np.max(abs(theta))<=25
    max_parameter=float(np.max(abs(theta))) if np.isfinite(theta).all() else None
    return {'optimizer_success':bool(optimizer_success),'score_max_per_weight':float(np.max(abs(gradient))/weight_sum),'minimum_H_eigen_per_weight':float(ev.min()/weight_sum),'H_condition':condition,'max_abs_parameter':max_parameter,'stationary':stationary,'finite_reliable_point':bool(accepted),'inference_eligible_curvature':bool(accepted),'failure_reason':None if accepted else 'nonstationarity / separation candidate / weak curvature / rank or parameter growth; retain failure, no silent remedy'}
def fit_response(X,y,w=None,kind='fractional',offset=None,method='BFGS'):
    X,y,w,o=valid_y_w(X,y,w,kind,offset)
    if kind=='ols':
        theta=np.linalg.solve(X.T@(X*w[:,None]),X.T@(w*(y-o)));success=True;message='closed-form weighted OLS';niter=0
    else:
        fn=lambda b:components(b,X,y,w,kind,o)
        r=minimize(lambda b:fn(b)[0],np.zeros(X.shape[1]),jac=lambda b:fn(b)[1],hess=(lambda b:fn(b)[2]) if method=='Newton-CG' else None,method=method,options={'gtol':1e-9,'maxiter':1000} if method=='BFGS' else {'xtol':1e-10,'maxiter':1000})
        theta=r.x;success=r.success;message=str(r.message);niter=int(r.nit)
    obj,gradient,H,score,pred=components(theta,X,y,w,kind,o);d=diagnostics(theta,H,gradient,w.sum(),success);d.update(message=message,iterations=niter)
    return {'theta':theta,'H':H,'score':score,'prediction':pred,'objective':obj,'diagnostics':d,'kind':kind,'X':X,'y':y,'weights':w,'offset':o}
def grouped_input(T,N):
    T=np.asarray(T,float);N=np.asarray(N,float)
    if T.shape!=N.shape or not np.isfinite(np.r_[T,N]).all() or np.any(N<=0) or np.any((T<0)|(T>N)) or np.any(T!=np.floor(T)) or np.any(N!=np.floor(N)):raise ValueError('Illegal grouped binomial counts')
    return T/N,N
