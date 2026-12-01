"""Explicit AME averaging weights and analytical Delta-method derivatives."""
import numpy as np
from scipy.special import expit
from scipy.stats import chi2
from .multivariate_fractional_methods import predict,coefficients
from .spatial_score_covariance import require_inference
def averaging(n,w=None):
    w=np.ones(n) if w is None else np.asarray(w,float)
    if w.shape!=(n,) or not np.isfinite(w).all() or np.any(w<0) or w.sum()<=0:raise ValueError('Invalid AME averaging weights')
    return w/w.sum()
def response_ame(theta,X,k,kind='fractional',offset=None,average_weights=None):
    b=np.asarray(theta,float);X=np.asarray(X,float);a=averaging(len(X),average_weights);eta=X@b+(0 if offset is None else np.asarray(offset));e=np.eye(len(b))[k]
    if kind=='ols':return float(b[k]),e
    if kind=='fractional':
        mu=expit(eta);f=mu*(1-mu);value=b[k]*(a@f);jac=e*(a@f)+b[k]*((a*f*(1-2*mu))@X)
    elif kind=='poisson':
        mu=np.exp(eta);value=b[k]*(a@mu);jac=e*(a@mu)+b[k]*((a*mu)@X)
    else:raise ValueError(kind)
    return float(value),jac
def composition_ame(theta,X,J,reference,k,average_weights=None):
    X=np.asarray(X,float);a=averaging(len(X),average_weights);pi=predict(theta,X,J,reference);B,active=coefficients(theta,J,X.shape[1],reference);mk=pi@B[:,k];g=pi*(B[:,k]-mk[:,None]);value=a@g;Jac=np.zeros((J,len(theta)))
    for jj,cat in enumerate(active):
        for b in range(X.shape[1]):
            dP=pi*((np.arange(J)==cat)[None,:]-pi[:,cat,None])*X[:,b,None]
            dm=dP@B[:,k]+pi[:,cat]*(b==k)
            dG=dP*(B[:,k]-mk[:,None])+pi*((np.arange(J)==cat)[None,:]*(b==k)-dm[:,None])
            Jac[:,jj*X.shape[1]+b]=a@dG
    return value,Jac
def delta(jac,V):
    V=require_inference(V);G=np.atleast_2d(jac);result=G@V@G.T
    if not np.isfinite(result).all() or np.any(np.diag(result)<0):raise ValueError('Invalid Delta variance; no replacement with zero')
    return result
def wald(theta,V,R):
    V=require_inference(V);R=np.atleast_2d(np.asarray(R,float));z=R@np.asarray(theta);C=R@V@R.T
    ev=np.linalg.eigvalsh((C+C.T)/2)
    if ev.min()<=1e-12*max(1,float(abs(ev).max())) or np.linalg.cond(C)>1e12:raise ValueError('Singular / nonpositive restriction covariance; no pseudo-inverse')
    W=float(z@np.linalg.solve(C,z));return {'W':W,'df':len(z),'p_value':float(chi2.sf(W,len(z))),'inference':'asymptotic model-based, subject to covariance assumptions'}
