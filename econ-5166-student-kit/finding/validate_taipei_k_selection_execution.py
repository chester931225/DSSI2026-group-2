"""Validate the separate Unit 4.2 authorization and the frozen model contract."""

import argparse
import json
from pathlib import Path

import validate_taipei_clustering_execution as parent

s = parent.synthesis
OUT = Path('finding/assets/taipei_k_selection_cluster_validation')
TEMP = Path('data/temp/unit42_k_selection')
APPROVAL = OUT / 'unit42_student_approval.json'
ADDENDUM = OUT / 'clustering_analysis_protocol_approved_v1_0_4_2.json'
APPROVAL_ID = 'student-review-2026-11-30-unit-4.2'
AUTHORIZATION = '本人主動送出本 Prompt，表示接受 Unit 4.1 技術審查結果，並授權執行本 Prompt 所限定的 Unit 4.2 分群模型搜尋、內部評估及候選群數分析。'
UNAUTHORIZED = ['4.3', '4.4', '4.5', '4.6', '4.7', '5']
PRIMARY = ['M03', 'M04']
SUPPLEMENT = ['M01', 'M02']
PERIODS = {'B': '2024', 'A': 'Pooled'}
SEARCH = list(range(2, 9))
BASE_PARAMS = parent.BASE_PARAMS
SEEDS = parent.SEEDS
RULE = ('Report the K=1–8 perpendicular chord heuristic on normalized inertia and inspect adjacent gains. '
        'Retain contrasting candidates for stability using silhouette/CH/DB, parsimony, adjacent gain, '
        'group size, denominator quality and profiles; no composite score or hard exclusion thresholds.')
FIXED41 = {
    "finding/taipei_clustering_model_design_baseline.ipynb":  "6a05eb7fedf37cff8a27f28db0d19c3827003236d99e4c49eef4c736cbeaae1d",
    "finding/taipei_clustering_model_design_support.py":  "f568d111be9b32c37af1cb7d383ddb22d2bac59224420a818757f6ee3c41a3e7",
    "finding/taipei_clustering_model_design_plots.py":  "bcddcf7036654c39b7f6e961358ccef50036b462357e13d1901d84deb479621d",
    "finding/validate_taipei_clustering_execution.py":  "d1bb14fd63abf347af95aeb581b21bab40fd218dc260e4a8fc29d32b0f9e13b9",
    "finding/verify_taipei_clustering_baseline.py":  "ccbe5de3a4749c84c2326852b8508f9c9330a3841b07bc9b0248f3edfeabce61",
    "finding/assets/taipei_clustering_model_design_baseline/chapter4_student_approval.json":  "ff970a3a6537d70165cd81fd27399c78afa95546a3f1fd154b04ff8e98db85cc",
    "finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.json":  "51f86e6c3d072ae3fcc1a379712ac028902ace1f9248dc7debaccc0934f818bd",
    "finding/assets/taipei_clustering_model_design_baseline/clustering_analysis_protocol_approved.md":  "da9f6ac617763e32ae56abcf3bac391ae647152f3bdf9a41437ad02e52e86d14",
    "finding/assets/taipei_clustering_model_design_baseline/finding_status_register.json":  "a105b2a6035f6ad5a06272e56c868b9d7be2be5e555fb2ad6d75a622e48fee7a",
    "finding/assets/taipei_clustering_model_design_baseline/execution_readiness.json":  "edce437d42a706c2344ced981478f7c2d2ab82983fafecdfbcc21a9ce9143f7d",
    "finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json":  "96c6cc3409bb2dbfb11037bedd58877453940c1714d7ad6545fdd31d91096294",
    "finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_centers.json":  "774a12706a79f612d7a9189cc9ae7b32b7d29ae73143c5bc1dacd028841a4686",
    "finding/assets/taipei_clustering_model_design_baseline/baseline_cluster_assignments.csv":  "fc93e648d5065fb685dc4e63767aa153f581cc0986122d36f988e46eb570c6b2",
    "finding/assets/taipei_clustering_model_design_baseline/baseline_clustering_diagnostics.json":  "430125c6cf8501f95f2b95216f2d9f2508f9ab7e467f3bb9c499f29fee7d71a9",
    "finding/assets/taipei_clustering_model_design_baseline/baseline_reproducibility.json":  "a93d4d112ffda5b500425cd875a8979f54ad6460f7fd549b2f9becd9e3a50ebc",
    "finding/assets/taipei_clustering_model_design_baseline/unit42_handoff.json":  "7fbc631a495467a2097558960a7dd97fe31ece554afe9ff0ba5d74235f2fad58"
}


def expected_addendum():
    return {
        'version': '1.0-4.2', 'approval_id': APPROVAL_ID, 'approved_on': '2026-11-30',
        'parent_protocol': parent.original_reference(),
        'unit41_addendum': {'path': parent.APPROVED.as_posix(), 'sha256': FIXED41[parent.APPROVED.as_posix()]},
        'student_accepted_unit41_completion_report': True, 'authorized_units': ['4.2'], 'unauthorized_units': UNAUTHORIZED,
        'scope': {'route_order': list(PERIODS), 'periods': PERIODS, 'specification': 'S0', 'eligibility': 'T0',
                  'feature_set': 'A1', 'matrix_sha256': parent.MATRIX_SHA, 'primary': PRIMARY, 'supplement': SUPPLEMENT,
                  'primary_k': SEARCH, 'reuse_k': 2, 'fitted_k': SEARCH[1:], 'analytic_k': 1,
                  'algorithm': 'K-means', '2025': 'version and structure only', 'shortlist_rule': RULE,
                  'excluded': ['Ward', 'formal stability', 'final K', 'final pipeline', 'Dataset B/C selection']},
        'settings': BASE_PARAMS, 'seeds': SEEDS, 'fit_thread_limit': 1, 'finding_01': 'approved_for_adoption',
    }


def expected_approval(digest):
    return {
        'approval_id': APPROVAL_ID, 'approved_on': '2026-11-30',
        'source': {'kind': 'explicit_current_student_request', 'section': 'Unit 4.2 §1', 'authorization': AUTHORIZATION,
                   'scope_statement': '本次授權不包含 Unit 4.3–4.7 或 Chapter 5。'},
        'student_accepted_unit41_completion_report': True, 'authorized_units': ['4.2'], 'unauthorized_units': UNAUTHORIZED,
        'protocol': {'path': ADDENDUM.as_posix(), 'sha256': digest},
        'teacher_acceptance_verified': False, 'unit42_team_review_verified': False,
    }


def create_records(root):
    for rel, expected in FIXED41.items():
        s.verify_file(root / rel, expected)
    parent.fixed37(root)
    for rel, value in [(ADDENDUM, expected_addendum())]:
        if (root / rel).exists():
            s.require(s.read(root / rel) == value, 'Existing addendum differs')
        else:
            s.write(root / rel, value)
    value = expected_approval(s.sha(root / ADDENDUM))
    if (root / APPROVAL).exists():
        s.require(s.read(root / APPROVAL) == value, 'Existing approval differs')
    else:
        s.write(root / APPROVAL, value)


def authorize(root, unit='4.2', approval=None, addendum=None):
    ap = root / APPROVAL if approval is None else approval
    pp = root / ADDENDUM if addendum is None else addendum
    s.require(ap.is_file(), 'Missing Unit 4.2 student approval')
    record = s.read(ap)
    s.require(record == expected_approval(record['protocol']['sha256']), 'Unit 4.2 student approval contract differs')
    s.verify_file(pp, record['protocol']['sha256'])
    p = s.read(pp)
    s.require(p == expected_addendum(), 'Unit 4.2 protocol contract differs')
    s.require(unit in p['authorized_units'] and unit not in p['unauthorized_units'], f'unauthorized Unit {unit}')
    return record


def validate(root, unit='4.2', approval=None, addendum=None):
    root = Path(root).resolve()
    approval_record = authorize(root, unit, approval, addendum)
    for rel, expected in FIXED41.items():
        s.verify_file(root / rel, expected)
    parent.fixed37(root)
    loaded = s.load(root)
    audit, matrices = s.audit_matrices(root, loaded)
    previous = parent.execute_gate(root, '4.1', loaded, audit)
    s.require(previous['technical_ready'] and previous['protocol_approved'] and previous['chapter4_execution_authorized'],
              'Preserved Unit 4.1 prerequisite did not pass')
    original = s.read(root / s.PROTOCOL)
    s.require(set(SEARCH) <= set(original['k']['candidate_range']), 'Candidate K not allowed by original protocol')
    evidence = {'technical_ready': True, 'protocol_approved': True, 'chapter4_execution_authorized': True,
                'authorized_unit': unit, 'approval_id': APPROVAL_ID, 'approval_sha256': s.sha(root / APPROVAL),
                'addendum_sha256': approval_record['protocol']['sha256'],
                'full_upstream_reproduction_verified': previous['full_upstream_reproduction_verified'],
                'source_hashes': loaded['info']['chapter2']['five_output_hashes'] | loaded['info']['handoff']
                                 | parent.FIXED37 | loaded['info']['geography'] | FIXED41}
    return evidence, loaded, audit['matrix_manifest'], {k: matrices[k] for k in parent.MATRIX_SHA}


def negative_tests(root):
    fixture = root / TEMP / 'gate_changed_protocol.json'
    changed = expected_addendum()
    changed['scope']['fitted_k'] = [9]
    s.write(fixture, changed)
    out = []
    for unit, ap, pp, reason in [
        ('4.2', root / TEMP / 'absent_approval.json', None, 'Missing Unit 4.2 student approval'),
        ('4.2', None, fixture, 'SHA-256 mismatch'),
        ('4.3', None, None, 'unauthorized Unit 4.3'),
    ]:
        result = parent.readiness.gated(lambda: validate(root, unit, ap, pp)[0])
        s.require(not result['chapter4_execution_authorized'] and reason in result['reason'], reason)
        out.append({'unit': unit, 'expected_reason': reason, 'passed': True})
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--unit', default='4.2')
    parser.add_argument('--record-student-approval', action='store_true')
    args = parser.parse_args()
    root = args.root.resolve()
    if args.record_student_approval:
        s.require(args.unit == '4.2', 'Student authorization is specific to 4.2')
        create_records(root)
    result = parent.readiness.gated(lambda: validate(root, args.unit)[0])
    if result['chapter4_execution_authorized']:
        result['negative_tests'] = negative_tests(root)
        s.write(root / OUT / 'execution_readiness.json', result)
    print(json.dumps({k: v for k, v in result.items() if k != 'source_hashes'}, ensure_ascii=False, indent=2))
    return 0 if result['chapter4_execution_authorized'] else 2


if __name__ == '__main__':
    raise SystemExit(main())

