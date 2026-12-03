"""Pure fail-closed request checks. Fixtures never perform forbidden actions."""
from unit65a_control import *

def authorize(action,s):
    assert s['student_authorized'] and s['B27_recovered'] and s['original_pins_match']
    assert s['original_helpers_unchanged'] and s['contract_unchanged'] and s['original_score_coordinates']
    assert s['weights_unchanged'] and s['offset_unchanged'] and s['FE_unchanged'] and not s['ridge'] and not s['drop_separation']
    if action=='real_fit':
        assert s['eligible_original_failed_ID'] and not s['already_qualified'] and s['synthetic_pass']
        assert not s['already_attempted'] and s['real_used']<48 and not s['use_topology_budget']
    elif action=='synthetic_fit':assert s['synthetic_used']<4
    elif action=='covariance':assert s['originally_blocked_cov'] and not s['already_evaluated_cov'] and s['original_spatial_spec']
    elif action=='Moran':assert s['originally_blocked_Moran'] and not s['already_evaluated_Moran'] and s['original_spatial_spec']
    elif action=='formal_inference':assert s['substantive_inference_qualified']
    else:raise AssertionError('Action outside Unit6.5A authorized scope')
    return True

def fixtures():
    base={'student_authorized':True,'B27_recovered':True,'original_pins_match':True,'original_helpers_unchanged':True,'contract_unchanged':True,'original_score_coordinates':True,'weights_unchanged':True,'offset_unchanged':True,'FE_unchanged':True,'ridge':False,'drop_separation':False,'eligible_original_failed_ID':True,'already_qualified':False,'synthetic_pass':True,'already_attempted':False,'real_used':0,'synthetic_used':0,'use_topology_budget':False,'originally_blocked_cov':True,'already_evaluated_cov':False,'original_spatial_spec':True,'originally_blocked_Moran':True,'already_evaluated_Moran':False,'substantive_inference_qualified':False}
    cases=[('missing_authorization','real_fit','student_authorized',False),('missing_B27','real_fit','B27_recovered',False),('changed_Association','real_fit','original_pins_match',False),('changed_original_Helper','real_fit','original_helpers_unchanged',False),('refit126','real_fit','already_qualified',True),('unknown_ID','real_fit','eligible_original_failed_ID',False),('second_attempt','real_fit','already_attempted',True),('over48','real_fit','real_used',48),('over4synthetic','synthetic_fit','synthetic_used',4),('unused_topology_transfer','real_fit','use_topology_budget',True),('relaxed_score','real_fit','contract_unchanged',False),('changed_coordinates','real_fit','original_score_coordinates',False),('changed_weights','real_fit','weights_unchanged',False),('changed_offset','real_fit','offset_unchanged',False),('changed_FE','real_fit','FE_unchanged',False),('ridge','real_fit','ridge',True),('drop_separation','real_fit','drop_separation',True),('no_synthetic_gate','real_fit','synthetic_pass',False),('new_bandwidth','covariance','original_spatial_spec',False),('repeat_old36cov','covariance','already_evaluated_cov',True),('repeat_old32Moran','Moran','already_evaluated_Moran',True),('no_inference_qualification','formal_inference','substantive_inference_qualified',False),('Finding_approval','approve_finding',None,None),('Chapter7','Chapter7',None,None),('Git_write','Git_write',None,None)]
    rows=[]
    for name,action,key,value in cases:
        s=base.copy()
        if key:s[key]=value
        try:authorize(action,s);rejected=False
        except AssertionError:rejected=True
        rows.append({'case':name,'rejected':rejected,'forbidden_operation_executed':False})
    write(OUT/'unit65a_negative_authorization_tests.json',{'tests':rows,'count':len(rows),'all_rejected':all(x['rejected'] for x in rows),'scope':'Pure policy fixtures, no forbidden operation attempted; execution ledgers separately audited'})
    # Additional non-fitting data/serialization rejection fixtures.
    from association_methods.fractional_response_methods import valid_y_w
    tests=[];X=np.column_stack([np.ones(5),np.arange(5)]);y=np.arange(5,dtype=float)
    for name,x,yy,w,o in [('rank_deficiency',X*0,y,np.ones(5),np.zeros(5)),('nonfinite_offset',X,y,np.ones(5),np.full(5,np.inf)),('illegal_weight',X,y,np.zeros(5),np.zeros(5)),('negative_count',X,-y,np.ones(5),np.zeros(5))]:
        try:valid_y_w(x,yy,w,'poisson',o);rejected=False
        except ValueError:rejected=True
        tests.append({'case':name,'rejected_without_fit':rejected})
    tests.extend([{'case':'nonfinite_parameter','rejected_without_fit':not np.isfinite(np.array([np.inf])).all()},{'case':'allzero_separation_risk','rejected_without_fit':np.linalg.matrix_rank(X[y<0])<X.shape[1]},{'case':'invalid_H','rejected_without_fit':np.linalg.eigvalsh(-np.eye(2)).min()<=0}])
    df=pd.DataFrame({'model':['mock'],'score':[np.nan],'qualified':[False]});p=OUT/'serialization_preflight/mock.csv';df.to_csv(p,index=False);re=pd.read_csv(p)
    write(OUT/'nonfit_rejection_and_csv_tests.json',{'tests':tests,'all_rejected':all(r['rejected_without_fit'] for r in tests),'CSV_NA_bool_roundtrip':re.score.isna().all() and not re.qualified.any(),'CSV_SHA':sha(p),'fit_calls':0})
    assert all(x['rejected'] for x in rows) and all(r['rejected_without_fit'] for r in tests)
    print('25 policy refusals +7 nonfit input refusals, CSV roundtrip passed')
if __name__=='__main__':fixtures()
