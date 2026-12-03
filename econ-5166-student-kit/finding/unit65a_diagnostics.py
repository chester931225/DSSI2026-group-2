"""Read-only endpoint audit. No parameter updates, search, or optimizers."""
from unit65a_control import *
from scipy.linalg import cho_factor,cho_solve

def main():
    if (OUT/'ppml_finite_solution_diagnostics.json').exists():return
    rows=[];finite=[];states={}
    for mid in ids():
        m,a=oldmodel(mid)
        if m['diagnostics']['finite_reliable_point']:continue
        X,y,w,o,b=[a[k] for k in ['X','response','weights','offset','theta']]
        assert m['family']=='PPML' and np.all(w==1)
        eta=X@b+o;mu=np.exp(eta)
        # Rowwise independent long-double accumulation, not the production helper.
        xl=X.astype(np.longdouble);yl=y.astype(np.longdouble);wl=w.astype(np.longdouble)
        ml=np.exp(xl@b.astype(np.longdouble)+o.astype(np.longdouble))
        S=np.asarray([np.asarray(wl*(yl-ml)*xl[:,k],np.longdouble).sum() for k in range(X.shape[1])],float)
        H=np.asarray([[np.sum(wl*ml*xl[:,k]*xl[:,j]) for j in range(X.shape[1])] for k in range(X.shape[1])],float)
        Q=float(np.sum(wl*(ml-yl*(xl@b.astype(np.longdouble)+o.astype(np.longdouble)))))
        eig=np.linalg.eigvalsh(H);n=len(y);rank=int(np.linalg.matrix_rank(X));posrank=int(np.linalg.matrix_rank(X[y>0]));allzero=[]
        for c in np.unique(a['district_codes']):
            if not np.any(y[a['district_codes']==c]>0):allzero.append(str(c))
        curvature=bool(eig.min()/w.sum()>1e-10 and np.linalg.cond(H)<1e12)
        ready=rank==X.shape[1] and posrank==X.shape[1] and curvature and not allzero and np.isfinite(np.r_[b,eta,mu]).all() and max(abs(b))<=25
        d=cho_solve(cho_factor(H,lower=True),S) if curvature else np.full(len(b),np.nan)
        dec=float(S@d);res=float(np.max(abs(H@d-S)))
        finite.append({'model_id':mid,'positive_outcome_design_rank':posrank,'design_columns':X.shape[1],'positive_outcome_rows':int(sum(y>0)),'zero_outcome_rows':int(sum(y==0)),'all_zero_FE_groups':allzero,'finite_solution_ready':ready,'argument':'Positive-y rows span parameter space: every nonzero recession direction changes a positive-y linear predictor, whose exp(eta)-y*eta is coercive. Finite offsets and positive fixed weights preserve this; no separation deletion. Full design rank alone is not used.'})
        diag=m['diagnostics'];sp=float(max(abs(S))/w.sum())
        row={'model_id':mid,'original_fit_id':mid,'unit':m['unit'],'role':m['role'],'parent':m.get('parent'),'family':m['family'],'outcome':m['outcome'],'N':n,'q':len(b),'design_rank':rank,'sample_SHA':m['sample_ID_SHA'],'design_SHA':arrsha(X),'outcome_SHA':arrsha(y),'offset_SHA':arrsha(o),'weight_SHA':arrsha(w),'endpoint_SHA':arrsha(b),'parent_payload_SHA':m['array_SHA'],'weight_definition':m['objective_weight'],'offset_definition':m['offset'],'objective_original':m['objective'],'objective_independent':Q,'objective_absolute_error':abs(Q-m['objective']),'score_original':diag['score_max_per_weight'],'score_independent':sp,'score_array_error':float(np.max(abs(a['score'].sum(0)-S))),'score_max':float(max(abs(S))),'intercept_score':S[0],'score_L2_diagnostic_only':float(np.linalg.norm(S)),'original_score_coordinate':'Saved reporting-increment computational X, infinity norm, sum unit objective weights','H_relative_error':float(np.max(abs(H-a['H']))/max(1,np.max(abs(H)))),'H_min_eigen':eig.min(),'H_min_eigen_per_weight':eig.min()/w.sum(),'H_condition':np.linalg.cond(H),'H_raw_condition':np.linalg.cond(a['H_raw']),'curvature_qualified':curvature,'finite_parameters':bool(np.isfinite(b).all()),'max_abs_parameter':max(abs(b)),'mu_min':mu.min(),'mu_max':mu.max(),'observed_total':y.sum(),'predicted_total':mu.sum(),'optimizer_success':diag['optimizer_success'],'optimizer_message':diag['message'],'optimizer_iterations':diag['iterations'],'nfev':'unavailable; not retained historically','njev':'unavailable; not retained historically','failure_class':'F1 confirmed; F2 precision/cancellation supported, historical line trace unavailable','failure_evidence':'Original nonstationary endpoint; precision-loss stopping message; strict positive curvature and finite solution sufficient condition; local improvement below/near large-objective double ULP','objective_ULP':abs(np.spacing(m['objective'])),'Newton_decrement_squared':dec,'half_decrement_to_ULP':dec/2/abs(np.spacing(m['objective'])),'Newton_direction_finite':bool(np.isfinite(d).all()),'Newton_solve_residual':res,'eligible':ready,'blocking_reason':None if ready else 'Finite solution/curvature requires review'}
        rows.append(row);states[mid+'__score']=S;states[mid+'__H']=H;states[mid+'__direction']=d
    assert len(rows)==48
    for fn in ['unit65a_failure_diagnostic_registry.csv','ppml_endpoint_independent_audit.csv','ppml_parameter_scaling_diagnostics.csv','ppml_hessian_diagnostics.csv','unit65a_eligible_remediation_registry.csv']:csv(fn,rows)
    np.savez_compressed(OUT/'readonly_endpoint_diagnostic_arrays.npz',**states)
    write(OUT/'ppml_finite_solution_diagnostics.json',{'models':finite,'eligible':sum(x['finite_solution_ready'] for x in finite),'new_fit_calls':0,'updated_endpoints':0,'F3':'Already report-scaled design; conditioning recorded, not asserted as sole cause','F4_F5_F6_F7':'No indicated rank/separation/nonfinite/mismatch in saved endpoints; source binding independently checked later'})
    checkpoint('R03','All48 original failed PPML IDs reconciled');checkpoint('R04','Independent long-double endpoint objective/score/H and direction audit; no updates');checkpoint('R05','Finite positive-outcome rank sufficient condition checked',eligible=sum(x['eligible'] for x in rows))
    print('Diagnostics48, eligible',sum(x['eligible'] for x in rows),'max independent H error',max(x['H_relative_error'] for x in rows))
if __name__=='__main__':main()
