"""Sum-score sandwich; coordinates in explicit units. No outcome loading."""
import numpy as np
from scipy.spatial.distance import cdist
def kernel(coordinates,cutoff,kind='bartlett'):
    c=np.asarray(coordinates,float)
    if c.ndim!=2 or c.shape[1]!=2 or not np.isfinite(c).all() or not np.isfinite(cutoff) or cutoff<=0:raise ValueError('Finite projected2D coordinates / positive cutoff required')
    r=cdist(c,c)/cutoff;t=np.maximum(1-r,0)
    K=t if kind=='bartlett' else t**4*(1+4*r) if kind=='wendland' else None
    if K is None:raise ValueError(kind)
    np.fill_diagonal(K,1.);return K
def covariance_diagnostics(V):
    V=np.asarray(V,float)
    if V.ndim!=2 or V.shape[0]!=V.shape[1] or not np.isfinite(V).all():return {'valid':False,'reason':'dimensions / nonfinite'}
    asym=float(np.max(abs(V-V.T)));ev=np.linalg.eigvalsh((V+V.T)/2);scale=max(1.,float(np.max(abs(ev))));tol=1e-10*scale
    rank=int(np.linalg.matrix_rank(V));condition=float(np.linalg.cond(V))
    return {'valid':bool(asym<=1e-10*max(1,float(np.max(abs(V)))) and ev.min()>=-tol and np.diag(V).min()>=0 and rank==len(V) and condition<=1e12),'asymmetry':asym,'eigenvalues':ev,'minimum_eigenvalue':float(ev.min()),'PSD_tolerance':tol,'rank':rank,'condition':condition,'diagonal_nonnegative':bool((np.diag(V)>=0).all()),'clipped':False,'limitation':'Full parameter covariance rank/condition/PSD technical check only; composition AME covariance may have known closure rank deficiency and is not inverted.'}
def sandwich(score,H,K=None,correction=1.):
    S=np.asarray(score,float);H=np.asarray(H,float);K=np.eye(len(S)) if K is None else np.asarray(K,float)
    if S.ndim!=2 or H.shape!=(S.shape[1],S.shape[1]) or K.shape!=(len(S),len(S)) or not all(np.isfinite(v).all() for v in [S,H,K]):raise ValueError('Score / H / K dimensions or nonfinite')
    if not np.allclose(H,H.T,atol=1e-10,rtol=1e-10) or not np.allclose(K,K.T,atol=1e-10,rtol=1e-10):raise ValueError('Asymmetric bread / kernel')
    if np.linalg.eigvalsh(H).min()<=0 or np.linalg.cond(H)>1e12:raise ValueError('Nonpositive / ill-conditioned H; no pseudo-inverse')
    if correction<=0 or not np.isfinite(correction):raise ValueError('Invalid finite-sample correction')
    M=S.T@K@S;Hi=np.linalg.solve(H,np.eye(len(H)));V=correction*(Hi@M@Hi.T)
    return {'covariance':V,'meat':M,'bread_inverse':Hi,'diagnostics':covariance_diagnostics(V),'score_normalization':'sum H and per-row raw scores, no extra n factor','correction':correction}
def require_inference(V):
    d=covariance_diagnostics(V)
    if not d['valid']:raise ValueError('Invalid covariance; formal inference blocked')
    return np.asarray(V,float)
