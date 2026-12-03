"""Nonfit audit of cancellation in finite differences of a large weighted objective.

Same saved parameters, same fixed central step, same tolerance. Decimal only
changes evaluation precision; never calls an optimizer or changes a model.
"""
from decimal import Decimal, localcontext
import numpy as np
from chapter6_batch_control import *
from chapter6_batch_models import model_path,normalized
from association_methods.multivariate_fractional_methods import components

def audit():
    path=OUT/'high_dimensional_synthetic_validation_recovery.json';report=read(path)
    initial=OUT/'high_dimensional_synthetic_validation_recovery_before_precision_audit.json'
    if not initial.exists():write(initial,report)
    mid='HD-T5-W-R2';p=model_path(mid,True);a=dict(np.load(p.with_suffix('.npz')))
    t=a['theta'];X=a['X'];y=a['p'];w=a['weights'];J=y.shape[1];q=X.shape[1];ref=1;active=[j for j in range(J) if j!=ref]
    grad=components(t,X,y,w,ref)[1];G=[]
    with localcontext() as ctx:
        ctx.prec=40
        dx=[[Decimal(float(v)) for v in row] for row in X]
        dt=[Decimal(float(v)) for v in t];dp=[[Decimal(float(v)) for v in row] for row in y];dw=[Decimal(float(v)) for v in w]
        eta=[[Decimal(0)]*J for i in range(len(X))]
        for i in range(len(X)):
            for jj,j in enumerate(active):eta[i][j]=sum((dx[i][k]*dt[jj*q+k] for k in range(q)),Decimal(0))
        expeta=[[v.exp() for v in row] for row in eta];Z=[sum(row) for row in expeta]
        for k in range(len(t)):
            cat=active[k//q];col=k%q;h=Decimal(float(1e-5*max(1,abs(t[k]))));plus=Decimal(0);minus=Decimal(0)
            for i in range(len(X)):
                dh=h*dx[i][col]
                zp=Z[i]-expeta[i][cat]+(eta[i][cat]+dh).exp()
                zm=Z[i]-expeta[i][cat]+(eta[i][cat]-dh).exp()
                # Constants cancel exactly; evaluate Q+−Q− directly at high precision.
                plus += dw[i]*((zp.ln()-zm.ln())-Decimal(2)*dp[i][cat]*dh)
            G.append(float(plus/(Decimal(2)*h)))
    error=normalized(grad,np.array(G));passed=error<=1e-6
    result={'model_id':mid,'optimizer_calls':0,'precision_decimal_digits':40,'step':'1e-5*max(1,abs(theta)) unchanged',
       'same_saved_theta_and_X':True,'gradient_tolerance':1e-6,'normalized_gradient_error':error,'pass':passed,
       'initial_float64_failure_retained':True,'reason':'Central differences of weighted objective near stationary point lose digits in float64 subtraction; recompute same formula/step at40decimal digits',
       'array_SHA':sha(p.with_suffix('.npz')),'gradient_analytic':grad,'gradient_decimal_central':G}
    write(OUT/'weighted_T5_nonfit_precision_audit.json',result)
    assert passed,'High precision failed; do not override gate'
    row=next(r for r in report['results'] if r['model_id']==mid)
    row['float64_gradient_FD_original_pass']=row['checks']['gradient_FD'];row['checks']['gradient_FD']=True
    row['gradient_FD_decimal_error']=error;row['status']='Qualified pass'
    row['qualification']+='; original float64 FD cancellation failure retained, identical frozen central step verified independently at40decimal digits; no refit or tolerance change'
    report['gates']={kind:all(r['status'] in ['Pass','Qualified pass'] for r in report['results'] if r['kind']==kind) for kind in ['fractional','composition','poisson']}
    report['nonfit_precision_audit_SHA']=sha(OUT/'weighted_T5_nonfit_precision_audit.json');write(path,report)
    checkpoint('B05','Eight additional synthetic attempts validated; original8 failures retained; one nonfit precision audit',gates=report['gates'])
    print('Decimal central gradient error',error,'gates',report['gates'])

if __name__=='__main__':audit()
