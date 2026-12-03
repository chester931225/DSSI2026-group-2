"""Exactly63 covariance operations,44 residual diagnostics,fixed11 Holm family.

No fitting. Numerical covariance admissibility is distinct from substantive
qualification for inference in this fixed single city.
"""
import sys
import numpy as np,pandas as pd
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from chapter6_batch_control import *
from chapter6_batch_models import load_model,model_path
from association_methods.spatial_score_covariance import sandwich,kernel,covariance_diagnostics
from association_methods.association_multiple_testing import holm

def spatial_source():
    rel='finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json'
    assert sha(ROOT/rel)==read(OUT/'analysis_input_bindings.json')[rel]
    return read(ROOT/rel)
def covariance():
    if (OUT/'covariance_operation_ledger.json').exists() and len(read(OUT/'covariance_operation_ledger.json'))==63:
        print('63 covariance operations reused');return
    s=spatial_source();allids=s['village_id_order'];coords=np.array(s['representative_points_m']);index={v:i for i,v in enumerate(allids)}
    ledger=read(OUT/'covariance_operation_ledger.json') if (OUT/'covariance_operation_ledger.json').exists() else []
    support=[];qualifications=[];folder=OUT/'covariance';folder.mkdir(exist_ok=True)
    primary=primary_ids()
    for mid in primary:
        m,a=load_model(mid);ix=[index[v] for v in a['sample_ids']];c=coords[ix];D=cdist(c,c);n=len(ix);q=len(a['theta'])
        for bw in [500,1000,2000]:
            K=kernel(c,bw,'wendland');off=K.copy();np.fill_diagonal(off,0);neighbors=np.sum((D<bw)&(D>0),axis=1)
            row={'model_id':mid,'bandwidth_m':bw,'N':n,'zero_neighbor_N':int(np.sum(neighbors==0)),
                'median_neighbors':np.median(neighbors),'P5_neighbors':np.quantile(neighbors,.05),'median_offdiag_weight_sum':np.median(off.sum(1)),
                'offdiag_sum_lt1_N':int(np.sum(off.sum(1)<1)),'nonzero_offdiag_weights':int(np.sum(off>0)),
                'median_effective_weighted_neighbors':np.median(np.divide(off.sum(1)**2,(off**2).sum(1),out=np.zeros(n),where=(off**2).sum(1)>0))}
            support.append(row)
        for name,bw in [('wendland',500),('wendland',1000),('wendland',2000),('bartlett',500),('bartlett',1000),('bartlett',2000),('HC0',None),('HC1',None),('district_cluster',None)]:
            op=mid+'__'+name+(str(bw) if bw else '')
            existing=next((r for r in ledger if r['operation_id']==op),None)
            if existing and existing['status']!='started':continue
            if not existing:
                ledger.append({'operation_id':op,'model_id':mid,'family':name,'bandwidth_m':bw,'status':'started','at_UTC':now()});write(OUT/'covariance_operation_ledger.json',ledger)
            row=next(r for r in ledger if r['operation_id']==op)
            try:
                if not m['diagnostics']['finite_reliable_point']:raise ValueError('Point fit not qualified')
                K=kernel(c,bw,name) if bw else np.eye(n) if name in ['HC0','HC1'] else (a['district_codes'][:,None]==a['district_codes'][None,:]).astype(float)
                # Cluster uses raw grouped sum-score meat; no unvalidated finite-G correction.
                correction=n/(n-q) if name=='HC1' else 1.
                result=sandwich(a['score'],a['H'],K,correction=correction)
                V=result['covariance'];d=result['diagnostics'];p=folder/(op+'.npz')
                np.savez_compressed(p,V=V,meat=result['meat'],bread_inverse=result['bread_inverse'],sample_ids=a['sample_ids'],theta=a['theta'])
                row.update(status='completed',numerical_valid=d['valid'],diagnostics=d,array_SHA=sha(p),array_file=p.relative_to(ROOT).as_posix(),
                    correction=correction,cluster_G=len(np.unique(a['district_codes'])) if name=='district_cluster' else None,
                    substantive_inference_qualified=False,SE=None,CI=None,p_value=None,
                    reason='Numerical arithmetic only. Fixed city456, sparse1000m support; no justified increasing-domain approximation or dependence-range bound established. HC/12-cluster not replacement for spatial assumptions.')
            except Exception as e:row.update(status='Blocked',numerical_valid=False,reason=repr(e),substantive_inference_qualified=False)
            write(OUT/'covariance_operation_ledger.json',ledger)
        qualifications.append({'model_id':mid,'N':n,'point_qualified':m['diagnostics']['finite_reliable_point'],
            'primary_candidate':'Wendland1000','numerical_covariance_qualified':next(r for r in ledger if r['operation_id']==mid+'__wendland1000').get('numerical_valid',False),
            'substantive_inference_qualified':False,'formal_SE_CI_p':'NA',
            'reason':'No supported spatial-process/increasing-domain justification from current sources; finite kernel support and a single fixed city do not establish reliable coverage. Do not equate FE or numerical PSD with this assumption.',
            'point_scope':'Finite-period model-based conditional association, full counterevidence retained','new_bandwidth_search':False})
    pd.DataFrame(support).to_csv(OUT/'spatial_support_by_model.csv',index=False)
    write(OUT/'substantive_inference_qualification.json',qualifications)
    checkpoint('B15','Numerical and substantive spatial inference qualifications recorded',numerical_valid=sum(r.get('numerical_valid',False) for r in ledger),formal_inference_qualified=0)
    checkpoint('B16','63 covariance-only operations saved, no coefficient refits',covariance_operations=len(ledger))
    print('Covariance operations',len(ledger),'numeric valid',sum(r.get('numerical_valid',False) for r in ledger),'formal inference qualified0')

def moran():
    target=OUT/'residual_Moran_44.csv'
    if target.exists():print('44 residual Moran reused');return
    s=spatial_source();order=s['village_id_order'];index={v:i for i,v in enumerate(order)};rows=[];states=[]
    for mid in primary_ids():
        m,a=load_model(mid);res=a['residual_Pearson'] if m['family']=='PPML' else a['residual_raw'];res=np.atleast_2d(res.T).T if res.ndim==1 else res
        ids=a['sample_ids'];ix=np.array([index[v] for v in ids]);local={v:i for i,v in enumerate(ix)}
        for name,edges in s['undirected_edges'].items():
            W=np.zeros((len(ids),len(ids)))
            for u,v in edges:
                # Original edge payload uses integer positional indices.
                if isinstance(u,str):u=index[u];v=index[v]
                if u in local and v in local:W[local[u],local[v]]=W[local[v],local[u]]=1
            degree=W.sum(1);components=connected_components(csr_matrix(W),directed=False,return_labels=False)
            W=np.divide(W,degree[:,None],out=np.zeros_like(W),where=degree[:,None]>0)
            for j in range(res.shape[1]):
                e=res[:,j]-res[:,j].mean();S0=W.sum();den=e@e
                value=len(e)/S0*(e@W@e)/den if S0>0 and den>0 else np.nan
                point_ok=m['diagnostics']['finite_reliable_point']
                rows.append({'model_id':mid,'component':j if res.shape[1]>1 else None,'W':name,'N':len(ids),'S0':S0,'isolates':int(np.sum(degree==0)),
                    'components':int(components),'centered_residual_sum':e.sum(),'residual_sum_squares':den,'I':value if point_ok else None,
                    'point_qualified':point_ok,'status':'descriptive only' if point_ok else 'Blocked: parent point qualification failed',
                    'residual_type':'Pearson' if m['family']=='PPML' else 'raw response residual','p_value':None,'permutations':0,'sample_ID_SHA':m['sample_ID_SHA']})
            states.append({'model_id':mid,'W':name,'IDs':ids,'degree':degree,'component_count':int(components),'row_standardization':'induced graph current degree; isolates zero'})
    assert len(rows)==44
    pd.DataFrame(rows).to_csv(target,index=False);write(OUT/'Moran_induced_graph_ID_mapping.json',states)
    checkpoint('B17','44 centered residual Moran diagnostics saved; no iid permutations');print('Moran44 saved')

def tests():
    c=pd.read_csv(U61/'primary_contrast_registry.csv');q={r['model_id']:r for r in read(OUT/'substantive_inference_qualification.json')};rows=[];Rstore={}
    for row in c.to_dict('records'):
        mid=row['model_id'];m,a=load_model(mid);k=m['X_columns'].index(row['X']);p=len(a['theta']);R=np.zeros((row['df'],p))
        if row['df']==4:
            for j in range(4):R[j,j*len(m['X_columns'])+k]=1
        else:R[0,k]=1
        op=next(r for r in read(OUT/'covariance_operation_ledger.json') if r['operation_id']==mid+'__wendland1000')
        rv_rank=None;rv_positive=False
        if op.get('numerical_valid'):
            v=np.load(ROOT/op['array_file'])['V'];rv=R@v@R.T;ev=np.linalg.eigvalsh((rv+rv.T)/2);rv_rank=int(np.linalg.matrix_rank(rv));rv_positive=bool(ev.min()>1e-12*max(1,np.max(abs(ev))) and np.linalg.cond(rv)<=1e12)
        # Formal inference is blocked on substantive qualification, not silently
        # filled from the numerical candidate or HC baseline.
        rows.append({**row,'N':m['N'],'df':int(np.linalg.matrix_rank(R)),'numerical_covariance_valid':op.get('numerical_valid',False),
          'restriction_covariance_rank':rv_rank,'restriction_covariance_positive':rv_positive,
          'substantive_inference_qualified':q[mid]['substantive_inference_qualified'],'Wald':None,'SE':None,'CI_low':None,'CI_high':None,'raw_p':None,
          'status':'Not inferentially assessable','reason':q[mid]['reason'],'formal_execution_authorized':True,'hypothesis_changed':False})
        Rstore[row['contrast_id']]=R
    adjusted=holm(np.full(11,np.nan));assert adjusted['family_size']==11
    for i,r in enumerate(rows):r.update(Holm_adjusted_p=None,Holm_internal_input=float(adjusted['adjustment_inputs'][i]),placeholder_is_not_empirical_p=True,family_size=11)
    pd.DataFrame(rows).to_csv(OUT/'primary11_Wald_Holm.csv',index=False);np.savez_compressed(OUT/'primary11_restriction_matrices.npz',**Rstore)
    write(OUT/'fixed11_Holm_audit.json',adjusted)
    checkpoint('B23','All11 hypotheses retained; formal p/CI NA on substantive gate; Holm11 placeholders internal only');print('Fixed11 tests/NA reasons saved')

def propagate_saved_AME_covariances():
    rows=[]
    for r in read(OUT/'covariance_operation_ledger.json'):
        if not r.get('numerical_valid'):continue
        mid=r['model_id'];m,a=load_model(mid)
        G=np.load(model_path(mid).with_name(mid+'_effect_Jacobians.npz'))['G'];V=np.load(ROOT/r['array_file'])['V']
        A=G@V@G.T;ev=np.linalg.eigvalsh((A+A.T)/2)
        path=OUT/'covariance'/(r['operation_id']+'__AME_delta.npz')
        np.savez_compressed(path,AME_covariance=A,G=G)
        rows.append({'operation_id':r['operation_id'],'model_id':mid,'AME_rows':len(G),'parameter_columns':G.shape[1],
            'AME_covariance_rank':int(np.linalg.matrix_rank(A)),'minimum_eigenvalue':float(ev.min()),
            'finite':bool(np.isfinite(A).all()),'diagonal_nonnegative':bool((np.diag(A)>=0).all()),
            'closure_rank_deficiency_expected':m['family']=='composition','full_cross_category_parameter_covariance_used':True,
            'formal_SE_CI_admissible':False,'new_covariance_estimation_operations':0,
            'array_file':path.relative_to(ROOT).as_posix(),'array_SHA':sha(path)})
    write(OUT/'AME_Delta_covariance_arithmetic.json',rows)
    print('Saved Delta arithmetic',len(rows),'; no new covariance estimates or formal SE')
if __name__=='__main__':
    covariance();moran();tests();propagate_saved_AME_covariances()
