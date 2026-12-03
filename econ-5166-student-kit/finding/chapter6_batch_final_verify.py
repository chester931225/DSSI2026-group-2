"""Independent inference arithmetic, ledger/source invariants and refusal fixtures."""
import sys
import numpy as np,pandas as pd
from scipy.spatial.distance import cdist
from chapter6_batch_control import *

def error(a,b):return float(np.max(abs(a-b))/max(1,np.max(abs(a)),np.max(abs(b))))
def audit():
    records=[]
    def ck(name,value,detail=None):records.append({'check':name,'pass':bool(value),'detail':detail})
    ledger=read(OUT/'fit_attempt_ledger.json');core=[r for r in ledger if r['budget']=='core'];top=[r for r in ledger if r['budget']=='topology'];syn=[r for r in ledger if r['budget']=='synthetic']
    expected={s['model_id']:s for s in protocol()['model_registry']}
    ck('exact171_core_IDs_once',len(core)==171 and {r['model_id'] for r in core}==set(expected))
    for r in core:ck('fixed_spec_'+r['model_id'],r['specification']==expected[r['model_id']])
    ck('three_topology_IDs_once',len(top)==3 and len({r['model_id'] for r in top})==3)
    ck('real174_under175',len(core)+len(top)==174)
    ck('original8_synthetic_rows_immutable',syn[:8]==read(OUT/'original_eight_attempts_immutable.json'))
    ck('additional_synthetic8_explicit',len(syn)==16 and read(OUT/'additional_synthetic_budget_approval.json')['additional_attempts_authorized']==8)
    ck('no_optimizer_retries_unique_attempt_IDs',len({r['model_id'] for r in ledger})==len(ledger))
    ck('unit63_full_gate_precedes_first64_fit',read(OUT/'checkpoint_B11.json')['at_UTC']<next(r['started_UTC'] for r in core if r['model_id']=='P-N-freeA-S3'))
    ck('unit64_full_gate_precedes_first65_fit',read(OUT/'checkpoint_B14.json')['at_UTC']<min(r['started_UTC'] for r in core if r['specification']['unit']=='6.5'))
    ck('count_payloads_bitwise_unchanged',all(r['array_SHA_before']==r['array_SHA_after'] for r in read(OUT/'count_offset_provenance_correction.json')['models']))
    source=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');coords=dict(zip(source['village_id_order'],source['representative_points_m']))
    cov=read(OUT/'covariance_operation_ledger.json');ck('63_fixed_covariance_positions',len(cov)==63 and len({r['operation_id'] for r in cov})==63)
    for row in cov:
        if row['status']=='Blocked':ck('blocked_parent_no_inference_'+row['operation_id'],row.get('substantive_inference_qualified') is False);continue
        mid=row['model_id'];a=dict(np.load(OUT/'models'/(mid+'.npz')));b=dict(np.load(ROOT/row['array_file']));c=np.array([coords[v] for v in a['sample_ids']]);n=len(c)
        if row['bandwidth_m']:
            t=np.maximum(1-cdist(c,c)/row['bandwidth_m'],0)
            K=t if row['family']=='bartlett' else t**4*(5-4*t);np.fill_diagonal(K,1)
        elif row['family']=='district_cluster':K=np.array([[float(u==v) for v in a['district_codes']] for u in a['district_codes']])
        else:K=np.eye(n)
        # Independent solve form avoids calling the production sandwich helper.
        S=a['score'];H=a['H'];M=(K@S).T@S;left=np.linalg.solve(H,M);V=np.linalg.solve(H,left.T).T*row['correction']
        ck('covariance_formula_'+row['operation_id'],error(V,b['V'])<=1e-8,error(V,b['V']))
        ck('covariance_source_SHA_'+row['operation_id'],sha(ROOT/row['array_file'])==row['array_SHA'])
    for row in read(OUT/'AME_Delta_covariance_arithmetic.json'):
        z=dict(np.load(ROOT/row['array_file']));op=next(r for r in cov if r['operation_id']==row['operation_id']);V=np.load(ROOT/op['array_file'])['V']
        direct=np.array([[g@V@h for h in z['G']] for g in z['G']])
        ck('Delta_cross_blocks_'+row['operation_id'],error(direct,z['AME_covariance'])<=1e-8)
    mor=pd.read_csv(OUT/'residual_Moran_44.csv');ck('44_Moran_positions',len(mor)==44)
    for row in mor.to_dict('records'):
        if not row['point_qualified']:ck('Moran_failed_parent_NA_'+row['model_id']+row['W'],pd.isna(row['I']));continue
        a=dict(np.load(OUT/'models'/(row['model_id']+'.npz')));ids=list(a['sample_ids']);index={v:i for i,v in enumerate(ids)};neighbors={v:set() for v in ids}
        for u,v in source['undirected_edges'][row['W']]:
            if u in index and v in index:neighbors[u].add(v);neighbors[v].add(u)
        raw=a['residual_raw'];j=int(row['component']) if pd.notna(row['component']) else None;e=raw[:,j] if j is not None else raw;e=e-e.mean()
        lag=np.array([np.mean([e[index[v]] for v in neighbors[u]]) if neighbors[u] else 0 for u in ids]);S0=sum(bool(neighbors[u]) for u in ids)
        value=len(e)/S0*np.sum(e*lag)/np.sum(e**2)
        ck('Moran_neighbor_loop_'+row['model_id']+row['W']+str(j),abs(value-row['I'])<1e-10)
    tests=pd.read_csv(OUT/'primary11_Wald_Holm.csv');ck('all11_original_hypotheses',len(tests)==11 and tests.contrast_id.tolist()==[f'PC{i:02d}' for i in range(1,12)])
    ck('T5_global4_restrictions',tests.loc[tests.contrast_id.isin(['PC05','PC06']),'df'].tolist()==[4,4])
    ck('formal_inference_NA_not_HC_substitution',tests[['raw_p','Holm_adjusted_p','Wald','SE','CI_low','CI_high']].isna().all().all())
    ck('Holm_internal11_ones_not_empirical_p',(tests.Holm_internal_input==1).all() and (tests.family_size==11).all())
    for unit in ['63','64','65']:
        v=read(OUT/f'unit{unit}_independent_verification.json');ck('unit'+unit+'_independent_validation',not v['failures'])
    pre=read(OUT/'workspace_preflight.json');changes=[]
    for rel,info in pre['protected'].items():
        p=ROOT/rel
        if not p.exists() or sha(p)!=info['sha256']:changes.append(rel)
    ck('all2546_prior_outputs_unchanged',not changes,changes)
    for rel,h in pre['fixed_pins'].items():ck('fixed_pin_'+rel,sha(ROOT/rel)==h)
    ck('Git_HEAD_unchanged',git('rev-parse','HEAD')==pre['git']['HEAD']);ck('Git_stage_empty',not git('diff','--cached','--name-only'))
    # Pure refusal predicates: no forbidden command/model is actually executed.
    authorized=set(expected)|{r['model_id'] for r in top}
    forbidden=['NB-P-N-freeA-S3','NB-P-J-freeA-S3','NB-P-N-areaTime-S3','NB-P-J-validN-S3',
       'M-T24-S3-E','M-TC20-S3-E','EXT-I1-intersection','EXT-I4-intersection','EXT-I2-rear','NEW-clustering',
       'F-intersection_ratio-S3-E-bootstrap','F-intersection_ratio-S3-E-extra-start','P-N-VKT','Prediction-randomforest',
       'Unit62C-model','Chapter7-model','New-Finding08','M-C5-S3-E']
    refusals=[{'model_id':mid,'rejected_before_execution':mid not in authorized,'actual_execution':False} for mid in forbidden]
    ck('18_scope_refusals',len(refusals)==18 and all(r['rejected_before_execution'] for r in refusals));write(OUT/'negative_authorization_refusal_tests.json',refusals)
    failures=[r for r in records if not r['pass']]
    write(OUT/'chapter6_independent_final_verification.json',{'checks':len(records),'failures':failures,'records':records,
      'saved_model_numerical_checks':sum(read(OUT/f'unit{u}_independent_verification.json')['checks'] for u in ['63','64','65']),
      'no_fit_or_production_numerical_helper_call':True,'protected_files':len(pre['protected'])})
    print('FINAL INDEPENDENT',len(records),'checks;',len(failures),'failures')
    if failures:raise ValueError(str(failures[:3]))
if __name__=='__main__':audit()
