"""Read-only Chapter 4 readiness and separate student-authorization gates."""

import argparse
import json
from pathlib import Path

import taipei_eda_synthesis_support as synthesis


def gated(operation):
    try:
        return operation()
    except (ValueError, KeyError, OSError, TypeError) as exc:
        return {'technical_ready':False,'protocol_approved':False,'chapter4_execution_authorized':False,
                'full_upstream_reproduction_verified':False,'reason':str(exc)}


def validate_protocol(plan,loaded,counts):
    fields={'protocol_version','approval_status','approval_evidence','execution_authorization','research_question','inputs',
            'feature_sets','primary_features','estimate_candidates','threshold_candidates','scale_candidates','weights','pca','hierarchy','routes',
            'units','algorithms','k','validation','stability','label_alignment','interpretation','selection','confidence','spatial_sensitivity',
            'external','failure_handling','planned_deliverables','stop_conditions'}
    synthesis.require(fields<=plan.keys() and all(plan[k] for k in fields-{'approval_evidence','execution_authorization'}),'Protocol incomplete')
    versions=loaded['info']; expected=versions['chapter2']['five_output_hashes']|versions['handoff']|versions['geography']
    synthesis.require(plan['inputs']==expected and plan['feature_sets']==loaded['catalog']['feature_sets'],'Protocol input/feature bindings')
    manifest=counts['matrix_manifest']; h=plan['hierarchy']; planned={r['matrix_key']:r for r in h}
    synthesis.require(len(planned)==len(h)==80 and set(planned)==set(manifest) and all(planned[k]['sha256']==r['sha256'] for k,r in manifest.items()),'Protocol matrix coverage')
    full=[r['matrix_key'] for r in h if r['requires_full_K_search']]
    expected_full={'A:S0:Pooled:M03:fit','A:S0:Pooled:M04:fit','B:S0:2024:M03:fit','B:S0:2024:M04:fit'}
    synthesis.require(set(full)==expected_full and len(full)==4 and plan['k']['candidate_range']==list(range(2,9)) and plan['k']['final'] is None,
                      'Bounded comparison plan, with final K unset')
    a,b=(plan['routes'][r] for r in ('A','B'))
    synthesis.require(set(a['candidate_primary'])|set(b['candidate_primary'])==expected_full and
                      all(k.startswith('B:S0:2024:') for k in b['candidate_primary']) and b['period']=='2024' and
                      b['basis'] and all(r['route']=='B' and ':2024:' in r['before'] and ':2024:' in r['after'] for r in b['basis']), 'Route B isolation')
    synthesis.require(b['frozen_path']==synthesis.FROZEN.as_posix() and b['frozen_sha256']==synthesis.CORE36[b['frozen_path']] and
                      b['method_evidence_sha256']==synthesis.METHOD_EVIDENCE,'Protocol frozen reference')
    synthesis.require(len(plan['units'])==7 and len(plan['validation'])==7 and set(plan['algorithms'])=={'kmeans','ward'} and
                      plan['threshold_candidates']==[0,5,10],'Scope and validation plan')
    status=plan['approval_status']
    synthesis.require(status in ('pending_student_approval','approved'),'Unrecognized approval status')
    def documented(record):
        return isinstance(record,dict) and all(isinstance(record.get(k),str) and record[k].strip() for k in ('reviewer','date','evidence'))
    if status=='pending_student_approval':
        synthesis.require(plan['approval_evidence'] is None and plan['execution_authorization'] is None,'Pending approval forbids execution record')
    else:
        synthesis.require(documented(plan['approval_evidence']),'Document student approval separately')
    execution=plan['execution_authorization']
    if execution is not None:
        synthesis.require(documented(execution) and execution.get('scope')=='Chapter 4', 'Execution authorization must be explicit')
    return status=='approved',bool(execution)


def validate(root,loaded=None,counts=None):
    root=Path(root).resolve()
    if loaded is None:
        loaded=synthesis.load(root)
    if counts is None:
        counts,_=synthesis.audit_matrices(root,loaded)
    path=root/synthesis.PROTOCOL
    plan=synthesis.read(path)
    approved,authorized=validate_protocol(plan,loaded,counts)
    return {'technical_ready':True,'protocol_approved':approved,'chapter4_execution_authorized':approved and authorized,
            'full_upstream_reproduction_verified':bool(loaded['info']['chapter2']['full_pipeline_reproduction_verified']),
            'mode':'Mode A + fixed spatial research inputs','protocol_approval_status':plan['approval_status'],
            'verified_chapter2_files':5,'verified_handoff_files':len(loaded['info']['handoff']),
            'matrices':counts['n_matrices'],'parameters':counts['n_parameters'],'frozen_transforms':counts['n_frozen_transforms'],
            'protocol_sha256':synthesis.sha(path),'route_b_2024_frozen_sha256':synthesis.CORE36[synthesis.FROZEN.as_posix()]}


def failure_cases(root):
    directory=Path(root)/'data/temp/unit37_synthesis/failure_fixtures'
    directory.mkdir(parents=True,exist_ok=True)
    sample=directory/'present.txt'; sample.write_text('independent test only\n',encoding='utf8')
    actual=synthesis.sha(sample)
    invalid_order=directory/'invalid_order.json'; synthesis.write(invalid_order,{'features':['f2','f1']})
    invalid_frozen=directory/'invalid_frozen.json'; synthesis.write(invalid_frozen,{
        'parameter_id':'train-id','fit_route':'B','fit_specification':'S0','fit_period':'2024','test_id':'other-id'})
    record=synthesis.read(invalid_frozen)
    checks=[('missing_input',lambda:synthesis.verify_file(directory/'missing.txt',actual),'Missing necessary input'),
            ('hash_mismatch',lambda:synthesis.verify_file(sample,'0'*64),'SHA-256 mismatch'),
            ('feature_order',lambda:synthesis.verify_order(synthesis.read(invalid_order)['features'],['f1','f2'],{'f1','f2'}),'Feature order'),
            ('frozen_parameter',lambda:synthesis.verify_frozen('train-id',record['test_id'],'train-id',record),'Frozen 2024 parameter mismatch')]
    results=[]
    for name,operation,msg in checks:
        outcome=gated(operation)
        synthesis.require(outcome is not None and not outcome['technical_ready'] and not outcome['chapter4_execution_authorized'] and msg in outcome['reason'],
                          f'Failure test did not close the gate: {name}')
        results.append({'name':name,'passed':True,'expected_rejection':msg,'execution_authorized':False})
    return results


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--require-execution',action='store_true',help='Return a nonzero status unless execution has been explicitly authorized')
    args=parser.parse_args()
    result=gated(lambda:validate(args.root))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if not result['technical_ready']:
        return 1
    return 2 if args.require_execution and not result['chapter4_execution_authorized'] else 0


if __name__=='__main__':
    raise SystemExit(main())
