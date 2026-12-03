"""Version 1.0: fixed analytical damped Newton for the unchanged PPML objective.

Pure array functions; no file I/O or implicit fits. Caller reserves one attempt
before fit(), and saves each accepted iteration through its callback.
Qualification is in the ORIGINAL reporting-increment parameter coordinates.
"""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from .fractional_response_methods import valid_y_w,diagnostics

METHOD={'id':'PPML-DampedNewton-v1.0','parameter_transform':'identity on saved reporting-increment coordinates; no further fitted scaling',
        'initialization':'exact saved legal finite BFGS endpoint (artificial: fixed perturbation)',
        'linear_solve':'Cholesky on H/sum(w), RHS s/sum(w); no inverse or penalty',
        'initial_step':1.0,'backtracking_factor':.5,'Armijo':1e-4,'maximum_updates':50,'maximum_backtracking':25,
        'score_infinity_per_weight':1e-7,'minimum_H_eigen_per_weight':1e-10,'maximum_H_condition':1e12,'maximum_abs_parameter':25,
        'stop':'original qualification met; otherwise stop on illegal curvature/line search/max updates; no restart',
        'objective':'sum w*(exp(Xb+offset)-y*(Xb+offset)); minimize; equivalent to negative Q',
        'stable_difference':'sum w*((y-mu)*z-mu*(expm1(z)-z)); maximize Q difference, Armijo >= c*alpha*s_direction',
        'small_z_series':'abs(z)<1e-3: sum z**k/k!, k2..12, longdouble accumulation',
        'serialization':'dict arrays theta,X,y,weights,offset,score,H,prediction + diagnostics/objective/trace; caller atomic JSON/NPZ',
        'charging':'reserve before fit invocation, each ID once; callbacks save current same-attempt state; no interrupted optimizer restart'}

def evaluate(b,X,y,w,o):
    eta=X@b+o
    with np.errstate(over='ignore',invalid='ignore'):mu=np.exp(eta)
    if not np.isfinite(np.r_[b,eta,mu]).all() or np.any(mu<=0):raise ValueError('Nonfinite or underflowed PPML evaluation')
    score=X*(w*(y-mu))[:,None];H=X.T@(X*(w*mu)[:,None])
    objective=float(np.sum(w*(mu-y*eta)))
    return objective,score,H,mu

def stable_improvement(y,mu,w,z):
    z=np.asarray(z,np.longdouble);small=np.abs(z)<1e-3
    remainder=np.empty_like(z);remainder[~small]=np.expm1(z[~small])-z[~small]
    t=z[small]**2/2;v=t.copy()
    for k in range(3,13):t=t*z[small]/k;v+=t
    remainder[small]=v
    return float(np.sum(np.asarray(w,np.longdouble)*((np.asarray(y,np.longdouble)-np.asarray(mu,np.longdouble))*z-np.asarray(mu,np.longdouble)*remainder)))

def fit(X,y,weights,offset,initial,callback=None):
    X,y,w,o=valid_y_w(X,y,weights,'poisson',offset);b=np.array(initial,float,copy=True)
    if b.shape!=(X.shape[1],) or not np.isfinite(b).all():raise ValueError('Invalid initial vector')
    if np.linalg.matrix_rank(X[y>0])!=X.shape[1]:raise ValueError('Positive-outcome design does not certify finite solution under this method gate')
    trace=[];reason='Maximum updates reached';success=False
    for it in range(METHOD['maximum_updates']+1):
        obj,si,H,mu=evaluate(b,X,y,w,o);s=si.sum(0)
        dgn=diagnostics(b,H,-s,w.sum(),False)
        row={'iteration':it,'objective_negative_Q':obj,'score_per_weight':dgn['score_max_per_weight'],
             'H_condition':dgn['H_condition'],'minimum_H_eigen_per_weight':dgn['minimum_H_eigen_per_weight'],
             'max_abs_parameter':dgn['max_abs_parameter'],'step':None,'backtracking':0,'stable_Q_improvement':None}
        trace.append(row)
        if callback:callback(b,trace)
        if dgn['finite_reliable_point']:success=True;reason='Original point qualification satisfied';break
        if it==METHOD['maximum_updates']:break
        if dgn['minimum_H_eigen_per_weight']<=1e-10 or dgn['H_condition']>=1e12 or dgn['max_abs_parameter']>25:reason='Original curvature/parameter qualification failed';break
        direction=cho_solve(cho_factor(H/w.sum(),lower=True),s/w.sum());sd=float(s@direction)
        row.update(direction=direction.tolist(),directional_derivative=sd,solve_residual=float(np.max(abs(H@direction-s))))
        if not np.isfinite(direction).all() or sd<=0:reason='No legal improving Newton direction';break
        accepted=False
        for j in range(METHOD['maximum_backtracking']+1):
            alpha=.5**j;z=alpha*(X@direction)
            change=stable_improvement(y,mu,w,z)
            candidate=b+alpha*direction
            try:evaluate(candidate,X,y,w,o);legal=np.max(abs(candidate))<=25
            except ValueError:legal=False
            row.setdefault('line_search',[]).append({'alpha':alpha,'stable_Q_improvement':change,'Armijo_RHS':1e-4*alpha*sd,'finite_candidate':legal})
            if legal and np.isfinite(change) and change>=1e-4*alpha*sd:
                row.update(step=alpha,backtracking=j,stable_Q_improvement=change);b=candidate;accepted=True;break
        if not accepted:reason='Fixed Armijo line search failed';break
    obj,si,H,mu=evaluate(b,X,y,w,o);dgn=diagnostics(b,H,-si.sum(0),w.sum(),success)
    dgn.update(message=reason,iterations=len(trace)-1,backtracking_total=sum(r['backtracking'] for r in trace),method_id=METHOD['id'])
    return {'theta':b,'X':X,'y':y,'response':y,'weights':w,'offset':o,'score':si,'H':H,'prediction':mu,
            'objective':obj,'diagnostics':dgn,'trace':trace,'kind':'poisson'}
