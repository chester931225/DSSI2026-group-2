"""Synthetic-only fixed-design estimator and projected sandwich, version1.

No observed outcome fitting API. Callers must label and ledger every invocation.
H is the SUM negative objective Hessian; score rows are NOT divided by n.
"""
import numpy as np
from scipy.special import expit,logsumexp,ndtr
from scipy.stats import beta,nbinom
from scipy.linalg import cho_factor,cho_solve

ACTIVE=[0,2,3,4]
def components(X,y,t,offset,family):
    n,q=X.shape
    if family=='composition':
        eta=np.zeros((n,5));eta[:,ACTIVE]=X@t.reshape(4,q).T;p=np.exp(eta-logsumexp(eta,axis=1)[:,None]);e=y[:,ACTIVE]-p[:,ACTIVE]
        S=np.einsum('nk,nj->nkj',e,X).reshape(n,4*q);H=np.empty((4*q,4*q))
        for k in range(4):
            for l in range(k,4):
                w=p[:,ACTIVE[k]]*((1 if k==l else 0)-p[:,ACTIVE[l]]);block=X.T@(X*w[:,None]);H[k*q:(k+1)*q,l*q:(l+1)*q]=block;H[l*q:(l+1)*q,k*q:(k+1)*q]=block.T
        return p,S,H
    eta=X@t+offset
    p=np.exp(eta) if family=='PPML' else expit(eta)
    S=X*(y-p)[:,None];w=p if family=='PPML' else p*(1-p);H=X.T@(X*w[:,None]);return p,S,H

def local_loss_difference(X,y,t,step,offset,family,p):
    if family=='composition':
        h=np.zeros_like(p);h[:,ACTIVE]=X@step.reshape(4,X.shape[1]).T
        return np.sum(np.log1p(np.sum(p*np.expm1(h),axis=1))-np.sum(y*h,axis=1))
    h=X@step
    if family=='PPML':return np.sum(p*np.expm1(h)-y*h)
    return np.sum(np.log1p(p*np.expm1(h))-y*h)

def fit_synthetic(X,y,initial,offset,family):
    """One damped Newton invocation, <=50 updates and <=25 backtracks each."""
    t=np.array(initial,copy=True);history=[];status='iteration_limit';n=len(X)
    for iteration in range(51):
        p,S,H=components(X,y,t,offset,family);s=S.sum(0);score=np.max(np.abs(s))/n
        if not(np.isfinite(p).all() and np.isfinite(H).all() and np.isfinite(t).all()):status='nonfinite';break
        if score<=1e-7:status='score_met';break
        if iteration==50:break
        try:step=cho_solve(cho_factor(H/n),s/n)
        except Exception:status='nonpositive_curvature';break
        decrement=s@step;accepted=False
        for back in range(25):
            alpha=.5**back;delta=local_loss_difference(X,y,t,alpha*step,offset,family,p)
            if np.isfinite(delta) and delta<=-1e-4*alpha*decrement:
                t+=alpha*step;accepted=True;history.append([iteration,alpha,float(delta),float(score)]);break
        if not accepted:status='line_search_failed';break
    ev=np.linalg.eigvalsh(H/n) if np.isfinite(H).all() else np.array([np.nan]);cond=ev[-1]/ev[0] if ev[0]>0 else np.inf
    qualified=bool(status=='score_met' and ev[0]>1e-10 and cond<1e12 and np.max(np.abs(t))<=25)
    return dict(theta=t,prediction=p,score=S,H=H,qualified=qualified,status=status,score_per_weight=float(score),minimum_H_eigen_per_weight=float(ev[0]),H_condition=float(cond),iterations=len(history),history=history)

def generate(X,theta,offset,N,family,L,rng):
    """Exact known marginal mean; spatial Gaussian copula, no clipping."""
    p,_,_=components(X,np.zeros((len(X),5)) if family=='composition' else np.zeros(len(X)),theta,offset,family)
    k=30+7.5*(1+np.sin(np.arange(len(X))))
    def uniforms():
        u=ndtr(L@rng.standard_normal(len(X)))
        if not ((u>0)&(u<1)).all():raise FloatingPointError('Finite Gaussian CDF hit endpoint; record failed generation, no clipping')
        return u
    if family=='PPML':
        shape=8+2*(1+np.cos(np.arange(len(X))));y=nbinom.ppf(uniforms(),shape,shape/(shape+p));assert np.all(y>=0) and np.all(y==np.floor(y));return y
    if family!='composition':
        probability=beta.ppf(uniforms(),k*p,k*(1-p));draw=rng.binomial(N.astype(int),probability);return draw/N
    remaining=N.astype(int).copy();counts=np.zeros((len(X),5),int);remaining_probability=np.ones(len(X))
    for c in range(4):
        # Independent fields at each stick; marginal vector is Dirichlet, then multinomial.
        probability=beta.ppf(uniforms(),k*p[:,c],k*(remaining_probability-p[:,c]));counts[:,c]=rng.binomial(remaining,probability);remaining-=counts[:,c];remaining_probability-=p[:,c]
    counts[:,4]=remaining;assert np.all(counts.sum(1)==N) and np.all(counts>=0)
    return counts/N[:,None]

def effects(X,t,offset,family,j):
    n,q=X.shape;p,_,_=components(X,np.zeros((n,5)) if family=='composition' else np.zeros(n),t,offset,family)
    if family=='composition':
        B=np.zeros((5,q));B[ACTIVE]=t.reshape(4,q);bj=B[:,j];avg=p@bj;g=100*np.mean(p*(bj[None,:]-avg[:,None]),axis=0);G=np.zeros((5,4*q))
        for c in range(5):
            for a,k in enumerate(ACTIVE):
                w=p[:,c]*((int(c==k)-p[:,k])*(bj[c]-avg)-p[:,k]*(bj[k]-avg))
                grad=100*(X.T@w)/n;grad[j]+=100*np.mean(p[:,c]*(int(c==k)-p[:,k]));G[c,a*q:(a+1)*q]=grad
        return g,G
    ej=np.eye(1,len(t),j).ravel()
    if family=='PPML':return np.array([t[j]*p.mean()]),(ej*p.mean()+t[j]*(X.T@p)/n)[None,:]
    w=p*(1-p);return np.array([100*t[j]*w.mean()]),(100*(ej*w.mean()+t[j]*(X.T@(w*(1-2*p)))/n))[None,:]

def wilson(k,n,z=1.959963984540054):
    if not n:return (np.nan,np.nan)
    p=k/n;den=1+z*z/n;center=(p+z*z/(2*n))/den;half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den;return center-half,center+half
