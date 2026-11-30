"""Versioned, unit-scoped extension to the preserved Chapter 3 readiness gate."""

import argparse
import json
from pathlib import Path

import taipei_eda_synthesis_support as synthesis
import validate_taipei_clustering_ready as readiness

OUT=Path('finding/assets/taipei_clustering_model_design_baseline')
APPROVAL=OUT/'chapter4_student_approval.json'
APPROVED=OUT/'clustering_analysis_protocol_approved.json'
FIXED37={
    'finding/taipei_eda_synthesis_and_clustering_readiness.ipynb':'60251d379e131e454fefeae60f108b59ae103892b2cb50c06c3107af283d437c',
    'finding/taipei_village_spatial_heterogeneity_finding.ipynb':'a31a78074aeab5ee88bebceeec45334f7ba12492911e273a7c05dd9d6d493a2a',
    'finding/taipei_eda_synthesis_support.py':'736e37aa43533b78a29e89c7edd3908f861569fa847523b1e72eeef813d7fba3',
    'finding/validate_taipei_clustering_ready.py':'0fd9a3f2a23cfc6b1fd13c73959b41552a917ec90acc1766f068840d3759bf78',
    **{(synthesis.OUT/k).as_posix():v for k,v in {
        'chapter3_synthesis_tables.json':'92a4d995d0cdb5c0f47fe143db21e28de6d4f89c80d19c24866e369b04a8da00',
        'clustering_analysis_protocol.json':'87be1d5f0205a21d722a9dd39ea44ee00998f3c621736fc4959830ac504abd6b',
        'clustering_analysis_protocol.md':'56710f5dd47e982f69bcf5df583c82f8b9c8b8e70cca2f38ca69d0d03b4b28d7',
        'readiness_validation.json':'99488fa6be30503fac679f08b8178222a02eb265247aa0eaa215496c27e9c4b9',
    }.items()},
}
MATRIX_SHA={
    'A:S0:Pooled:M01:fit':'9866d60c000c66adb32dd123c1830b8a8e9b5930e288b301968df04b08527a4e',
    'A:S0:Pooled:M02:fit':'bd2711f88defd780f53ca70014aafb85e6cce2870ab01f83fb8aba630d323ec8',
    'A:S0:Pooled:M03:fit':'21af862e0b186353895025b79a2a4bcbe50d5714792c05ad66916a1e90e59589',
    'A:S0:Pooled:M04:fit':'7163eb212012cf4e55c02a00d742ef0df7c976136544f1344eba14a9ef42e5c5',
    'B:S0:2024:M01:fit':'1e020749676c0b11414722011401fe2d6afc1e0984c2d01b41d5d075842b97b2',
    'B:S0:2024:M02:fit':'b10fe2f13c24228daecb3f4e12cf1d56775dd111623fed3aabfe6d76b7cc6e8c',
    'B:S0:2024:M03:fit':'423c344c5f541e6d841d73a9d9b200ca59a944200331407f9acf253e8578b8b8',
    'B:S0:2024:M04:fit':'8572aaef078400ed56d50dcad910ea9692200642cf0296dfb09db972d52155ce',
}
APPROVAL_ID='student-review-2026-11-30-unit-4.1'
BASE_PARAMS={'init':'k-means++','n_init':50,'max_iter':300,'tol':1e-4,'algorithm':'lloyd','copy_x':True,'sample_weight':None}
SEEDS={'A':37401,'B':37402}
FUTURE=[f'4.{i}' for i in range(2,8)]
ENHANCEMENTS={
    'initialization_stability':{'single_start_n_init':1,'formal_repeat_n_init':50,'execution':'later Unit 4.3'},
    'small_cluster_diagnostics':{'fields':['min_cluster_size','cluster_share','low_denominator_share','subsampling_stability'],
                                 'policy':'retain small groups; no automatic deletion','subsampling':'later Unit 4.3'},
    'no_meaningful_clustering':{'possible_outcome':True,'interpretation':'continuous heterogeneity or descriptive partition without stable separation'},
}
DECISIONS={'chapter3_student_review':'accepted','research_finding_01':'approved_for_adoption','chapter4_protocol_approved':True,
           'chapter4_execution_authorized':True,'authorized_units':['4.1'],'team_review_verified':False,'teacher_acceptance_verified':False}


def fixed37(root):
    for rel,expected in FIXED37.items():
        synthesis.verify_file(root/rel,expected)


def original_reference():
    path=synthesis.PROTOCOL.as_posix()
    return {'path':path,'version':'1.0','sha256':FIXED37[path]}


def create_approval(root):
    """Mint the immutable record from the student's explicit Unit 4.1 prompt."""
    root=Path(root); fixed37(root)
    parent=synthesis.read(root/synthesis.PROTOCOL)
    synthesis.require(parent['protocol_version']=='1.0' and parent['approval_status']=='pending_student_approval', 'Original protocol status')
    addendum={'addendum_version':'1.0-4.1','approval_id':APPROVAL_ID,'approval_date':'2026-11-30',
              'status':'approved_by_requesting_student','parent_protocol':original_reference(),
              'execution':{'authorized_units':['4.1'],'unauthorized_units':FUTURE,'algorithm':'K-means',
                           'analytic_null_K':1,'fitted_K':2,'candidate_keys_sha256':MATRIX_SHA,
                           'routes':{'A':{'period':'Pooled','specification':'S0'},'B':{'period':'2024','specification':'S0'}}},
              'model_implementation':BASE_PARAMS,'route_seeds':SEEDS,'methodological_enhancements':ENHANCEMENTS,
              'execution_limits':['Unit 4.1 baseline only','2025 structural verification only','no selection of final K or pipeline',
                                  'later units require distinct approval to execute'],
              'higher_K_and_stability':'Authorized as research plan only; no execution in Unit 4.1.'}
    synthesis.write(root/APPROVED,addendum)
    approval={'approval_id':APPROVAL_ID,'approval_date':'2026-11-30','approval_source':{
        'kind':'explicit_current_student_request','section':'Unit 4.1 — Explicit Student Authorization §2–2.2',
        'decisions':['同意：接受 Chapter 3 最終技術審查結果','同意：正式採用 Research Finding 01',
                     '同意：核准 Chapter 4 分群分析計畫及上述方法補強','同意：授權開始 Unit 4.1']},
        **DECISIONS,'unauthorized_units':FUTURE,'parent_protocol':original_reference(),
        'approved_protocol':{'path':APPROVED.as_posix(),'sha256':synthesis.sha(root/APPROVED)},
        'methodological_enhancements':ENHANCEMENTS,
        'limitations':['requesting student decision only','whole-team and independent PM assessment pending','teacher assessment pending',
                       'full Mode B and cross-machine verification not established by this approval','cached ref is not live remote proof']}
    synthesis.write(root/APPROVAL,approval)
    (root/OUT/'clustering_analysis_protocol_approved.md').write_text(
        '# Chapter 4 已核准分析計畫附錄\n\n'
        '2026-11-30｜學生核准 Protocol 1.0 及三項方法補強，執行授權限 Unit 4.1。\n\n'
        f"原始 [Protocol 1.0](../{synthesis.OUT.name}/clustering_analysis_protocol.json) SHA-256 `{original_reference()['sha256']}`。"
        ' [核准紀錄](chapter4_student_approval.json) · [附錄 JSON](clustering_analysis_protocol_approved.json)\n\n'
        '## 核准補強\n\n'
        '- 初始化穩定性分開評估 `n_init=1` 與 `n_init=50` 的重複擬合，安排在後續 Unit 4.3。\n'
        '- 小群報規模、占比、低分母占比與子樣本穩定性。保留小群，子樣本檢查安排在後續 Unit 4.3。\n'
        '- 允許結果支持連續異質性、描述性分類，或缺少穩定且具研究解釋性的離散群組。\n\n'
        '## Unit 4.1 執行範圍\n\n'
        'S0／T0／A1。Route A 合併期、Route B 僅 2024，分開用 M01–M04 的固定矩陣。'
        'K=1 採 NumPy 數學基準，正式 K-means 僅 K=2。k-means++，n_init=50，max_iter=300，tol=1e−4，lloyd，copy_x=True，里等權；'
        '種子 A 37401、B 37402。tol、演算法實作及 copy_x 是本單元可重現預設。\n\n'
        'Unit 4.2–4.7 執行、完整 K 搜尋、正式起點／子樣本穩定性、Ward、2025 指派及外部比較皆在本單元授權之外。原始計畫與 Finding Notebook 保留固定版本。\n',
        encoding='utf8',newline='\n')
    finding='finding/taipei_village_spatial_heterogeneity_finding.ipynb'
    synthesis.write(root/OUT/'finding_status_register.json',{'finding_id':'01','research_question':'RQ1','status':'approved_for_adoption',
        'date':'2026-11-30','approval_id':APPROVAL_ID,'source_notebook':{'path':finding,'sha256':FIXED37[finding]},
        'original_notebook_status':'Pending student review — preserved as historical state of submitted version',
        'finding':'臺北市行政區內部的交通事故組成差異普遍大於行政區間差異，且側撞事故比例呈現相對較強的空間自相關。',
        'scope':'descriptive spatial finding; all prior exceptions, permutation and MAUP limits retained'})


def approval_check(root,unit='4.1',approval_path=None,approved_path=None):
    root=Path(root); ap=Path(approval_path) if approval_path is not None else root/APPROVAL
    pp=Path(approved_path) if approved_path is not None else root/APPROVED
    synthesis.require(ap.is_file(),'Missing student approval record')
    a=synthesis.read(ap)
    synthesis.require(a['approval_id']==APPROVAL_ID and a['approval_date']=='2026-11-30' and len(a['approval_source']['decisions'])==4 and
                      all(a[k]==v for k,v in DECISIONS.items()) and
                      a['approval_source']['kind']=='explicit_current_student_request','Student approval fields or scope mismatch')
    synthesis.require(a['parent_protocol']==original_reference() and a['methodological_enhancements']==ENHANCEMENTS and
                      a['unauthorized_units']==FUTURE,'Approval reference or enhancements mismatch')
    synthesis.verify_file(root/synthesis.PROTOCOL,a['parent_protocol']['sha256'])
    synthesis.require(a['approved_protocol']['path']==APPROVED.as_posix(),'Unexpected approved protocol path')
    synthesis.verify_file(pp,a['approved_protocol']['sha256'])
    p=synthesis.read(pp); e=p['execution']
    synthesis.require(p['status']=='approved_by_requesting_student' and p['approval_id']==a['approval_id'] and p['approval_date']==a['approval_date'] and
                      p['parent_protocol']==a['parent_protocol'] and p['methodological_enhancements']==a['methodological_enhancements'] and
                      e['authorized_units']==a['authorized_units'] and e['unauthorized_units']==a['unauthorized_units'], 'Approval/addendum mismatch')
    synthesis.require(e['algorithm']=='K-means' and e['fitted_K']==2 and e['analytic_null_K']==1 and e['candidate_keys_sha256']==MATRIX_SHA and
                      e['routes']=={'A':{'period':'Pooled','specification':'S0'},'B':{'period':'2024','specification':'S0'}} and
                      p['model_implementation']==BASE_PARAMS and p['route_seeds']==SEEDS, 'Unexpected model scope or implementation contract')
    synthesis.require(unit in e['authorized_units'] and unit not in e['unauthorized_units'],f'Execution scope refuses unauthorized Unit {unit}')
    return a,p


def execute_gate(root,unit='4.1',loaded=None,counts=None,approval_path=None,approved_path=None):
    root=Path(root).resolve(); fixed37(root)
    a,p=approval_check(root,unit,approval_path,approved_path)
    if loaded is None:
        loaded=synthesis.load(root)
    if counts is None:
        counts,_=synthesis.audit_matrices(root,loaded)
    original=readiness.validate(root,loaded,counts)
    synthesis.require(original['technical_ready'] and not original['protocol_approved'] and not original['chapter4_execution_authorized'],
                      'Preserved technical gate has unexpected status')
    parent=synthesis.read(root/synthesis.PROTOCOL); kmeans=parent['algorithms']['kmeans']
    synthesis.require(kmeans['initialization']==p['model_implementation']['init'] and kmeans['candidate_n_init']==p['model_implementation']['n_init'] and
                      kmeans['candidate_max_iter']==p['model_implementation']['max_iter'] and all(kmeans[f'candidate_seed_{r}']==seed for r,seed in SEEDS.items()) and
                      p['execution']['fitted_K'] in parent['k']['candidate_range'] and p['execution']['analytic_null_K']==parent['k']['inertia_only_baseline'],
                      'Implementation conflicts with approved parent plan')
    for k,fp in MATRIX_SHA.items():
        row=counts['matrix_manifest'][k]
        synthesis.require(row['sha256']==fp and (row['n'],row['dimension'])==(456,8), f'Baseline matrix binding {k}')
    return {'technical_ready':original['technical_ready'],'protocol_approved':p['status']=='approved_by_requesting_student',
            'chapter4_execution_authorized':a['chapter4_execution_authorized'] and unit in p['execution']['authorized_units'],
            'authorized_unit':unit,'full_upstream_reproduction_verified':original['full_upstream_reproduction_verified'],
            'approval_id':a['approval_id'],'approved_sha256':a['approved_protocol']['sha256'],'parent_readiness':original}


def failure_cases(root):
    root=Path(root); d=root/'data/temp/unit41_baseline/failure_fixtures'; d.mkdir(parents=True,exist_ok=True)
    a=d/'approval_copy.json'; p=d/'protocol_copy.json'; bad=d/'changed_protocol.json'
    a.write_bytes((root/APPROVAL).read_bytes()); p.write_bytes((root/APPROVED).read_bytes())
    changed=synthesis.read(p); changed['model_implementation']['n_init']=1; synthesis.write(bad,changed)
    tests=[('missing_approval','4.1',d/'missing_record.json',p,'Missing student approval record'),
           ('approved_protocol_sha_mismatch','4.1',a,bad,'SHA-256 mismatch'),
           ('unauthorized_4.2','4.2',a,p,'unauthorized Unit 4.2')]
    out=[]
    for name,unit,ap,pp,reason in tests:
        ret=readiness.gated(lambda:execute_gate(root,unit,approval_path=ap,approved_path=pp))
        synthesis.require(not ret['chapter4_execution_authorized'] and reason in ret['reason'], f'Failed to refuse {name}')
        out.append({'case':name,'unit':unit,'authorized':False,'reason_matches':reason,'passed':True})
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); parser.add_argument('--unit',default='4.1')
    opts=parser.parse_args(); result=readiness.gated(lambda:execute_gate(opts.root,opts.unit))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['chapter4_execution_authorized'] else 2


if __name__=='__main__':
    raise SystemExit(main())
