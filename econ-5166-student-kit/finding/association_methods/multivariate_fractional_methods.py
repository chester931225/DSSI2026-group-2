"""Equal-row or denominator-weighted multivariate fractional logit QMLE.

Category-major C-order parameters (J−1,q), reference column beta=0. Zero
observed cells are legal. Missing/absent-category/rank failures are explicit.
"""
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import minimize
from .fractional_response_methods import design,diagnostics
def inputs(X,p,w=None,reference=-1):
    X=design(X);p=np.asarray(p,float)
    if p.ndim!=2 or len(p)!=len(X) or p.shape[1]<2 or not np.isfinite(p).all() or np.any((p<0)|(p>1)) or not np.allclose(p.sum(1),1,atol=1e-10,rtol=0):raise ValueError('Incomplete / illegal composition')
    if np.any(p.sum(0)==0):raise ValueError('Entirely absent category; no finite identified estimate')
    w=np.ones(len(X)) if w is None else np.asarray(w,float)
    if w.shape!=(len(X),) or not np.isfinite(w).all() or np.any(w<=0):raise ValueError('Invalid objective weights')
    reference=reference%p.shape[1];return X,p,w,reference
def coefficients(theta,J,q,reference):
    active=[j for j in range(J) if j!=reference];B=np.zeros((J,q));B[active]=np.asarray(theta).reshape(J-1,q);return B,active
def predict(theta,X,J,reference):
    X=np.asarray(X,float);B,_=coefficients(theta,J,X.shape[1],reference);eta=X@B.T;logp=eta-logsumexp(eta,axis=1,keepdims=True)
    return np.exp(logp)
def components(theta,X,p,w=None,reference=-1):
    X,p,w,reference=inputs(X,p,w,reference);J=p.shape[1];B,active=coefficients(theta,J,X.shape[1],reference);eta=X@B.T;lp=eta-logsumexp(eta,axis=1,keepdims=True);pi=np.exp(lp)
    objective=-np.sum(w[:,None]*p*lp)
    score=np.einsum('nj,nk,n->njk',p[:,active]-pi[:,active],X,w).reshape(len(X),-1)
    pn=pi[:,active];C=-np.einsum('ni,nj->nij',pn,pn);ind=np.arange(J-1);C[:,ind,ind]+=pn
    H=np.einsum('njk,na,nb,n->jakb',C,X,X,w).reshape((J-1)*X.shape[1],-1)
    return float(objective),-score.sum(0),H,score,pi
def fit_composition(X,p,w=None,reference=-1,method='BFGS'):
    X,p,w,reference=inputs(X,p,w,reference);fn=lambda b:components(b,X,p,w,reference)
    r=minimize(lambda b:fn(b)[0],np.zeros(X.shape[1]*(p.shape[1]-1)),jac=lambda b:fn(b)[1],hess=(lambda b:fn(b)[2]) if method=='Newton-CG' else None,method=method,options={'gtol':1e-9,'maxiter':1000} if method=='BFGS' else {'xtol':1e-10,'maxiter':1000})
    obj,grad,H,score,pi=fn(r.x);d=diagnostics(r.x,H,grad,w.sum(),r.success);d.update(message=str(r.message),iterations=int(r.nit))
    return {'theta':r.x,'H':H,'score':score,'prediction':pi,'objective':obj,'diagnostics':d,'reference':reference,'J':p.shape[1],'X':X,'p':p,'weights':w,'parameter_order':'category-major nonreference, C reshape(J−1,q)'}
def grouped_composition(counts):
    c=np.asarray(counts,float)
    if c.ndim!=2 or not np.isfinite(c).all() or np.any(c<0) or np.any(c!=np.floor(c)):raise ValueError('Illegal category counts')
    N=c.sum(1)
    if np.any(N<=0):raise ValueError('Zero composition denominator')
    return c/N[:,None],N
