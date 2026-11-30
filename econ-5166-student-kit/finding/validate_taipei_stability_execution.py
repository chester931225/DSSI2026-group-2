"""Authorize and verify the exact Unit 4.3 model and stability scope."""

import argparse
from pathlib import Path

import validate_taipei_k_selection_execution as previous

s = previous.s
OUT = Path('finding/assets/taipei_cluster_stability_algorithm_comparison')
TEMP = Path('data/temp/unit43_stability')
APPROVAL = OUT / 'unit43_student_approval.json'
PROTOCOL = OUT / 'clustering_analysis_protocol_approved_v1_0_4_3.json'
ID = 'student-review-2026-11-30-unit-4.3'
QUOTE = '本人主動送出本 Prompt，表示接受 Unit 4.2 技術審查結果，並授權執行本 Prompt 所限定的初始化穩定性、行政里子樣本穩定性、有限度完整前處理重擬，以及 Ward 階層式分群比較。'
DENIED = ['4.4', '4.5', '4.6', '4.7', '5']
B_PARENT_CANONICAL = '6d250a001e19cc6a7162b6fd921c165cdbc4b8859fbcd3cd6974b1ae1bd9e9f1'
MODEL_K = {'B': {'M03': [2, 6, 8], 'M04': [2, 3]}, 'A': {'M03': [2, 3, 8], 'M04': [2, 3]}}
PERIODS = previous.PERIODS
FAMILIES = {'init1': 500, 'init50': 500, 'fixed': 500, 'refit': 200, 'ward_full': 10, 'ward_sub': 500}
FIXED42 = {
    "finding/taipei_k_selection_cluster_validation.ipynb":  "588d9988b3ab49c5e8dfd7c9e5ce37df98c6ffa9fa681b19b6d9509d727c062d",
    "finding/taipei_k_selection_cluster_validation_support.py":  "437ac3c86327b6e6e58424873a2e2e9e466b51b2da04d299b4da26361613a972",
    "finding/taipei_k_selection_cluster_validation_plots.py":  "51d5fc8e87f6e2271b058e1f50048c084716ed40fe1a616f559709bbd25a4588",
    "finding/validate_taipei_k_selection_execution.py":  "bc4ee90a36c0a6970152616406db6db957b8b377686ee6f9cb9b2d4a886d7a86",
    "finding/verify_taipei_k_selection_cluster_validation.py":  "d0f88622818f99c49ef42a1fd934ef1a9bc9f429a48267daa7480f88fcbdaf80",
    "finding/assets/taipei_k_selection_cluster_validation/candidate_k_shortlist.json":  "9b6747ab9e5c70e4c056026d7aaec25e9b34f3995f193507c537f91cabbc5b70",
    "finding/assets/taipei_k_selection_cluster_validation/clustering_analysis_protocol_approved_v1_0_4_2.json":  "09df401c3306f76c9f001513fe5a981db1304dc364ddebfc06bb746f58fce76e",
    "finding/assets/taipei_k_selection_cluster_validation/execution_readiness.json":  "efada0fe111cf9c3ec82b26096aea9b1a6285f114f463c327c28ddeef8a3183d",
    "finding/assets/taipei_k_selection_cluster_validation/k_search_cluster_assignments.csv.gz":  "af3f762cf634f1bac3846394fc2debbf56e3572e277426a7e14535837748b21c",
    "finding/assets/taipei_k_selection_cluster_validation/k_search_cluster_centers.json":  "1328f49102097139c3c2b5ed8abc60f22b5c1dd4a05b8826e98d858891e8e8c5",
    "finding/assets/taipei_k_selection_cluster_validation/k_search_model_registry.json":  "bb334560fa890bce05e6e242e5b97975d846ffae09dad9003d4b1e11cbec5104",
    "finding/assets/taipei_k_selection_cluster_validation/k_selection_metrics.json":  "4aa4b6d17e9f0e74fa1df7c088854f8de9403c9ac91604506bfbcf5ac496875f",
    "finding/assets/taipei_k_selection_cluster_validation/k_selection_reproducibility.json":  "50afeadece3c474cb6b9f0ecb0be2ea40439664fd40384bab817391ae3a88e49",
    "finding/assets/taipei_k_selection_cluster_validation/route_b_2024_k_selection_record.json":  "b60c0e4b26c042b56ffdc6f388ef488e34769c63f5cf6a2b0df631dbcee1d016",
    "finding/assets/taipei_k_selection_cluster_validation/unit42_student_approval.json":  "7cf0d60d898bf58964c3f78095952fcb5b90c527a43e28b839a4c15d1bb0b8e0",
    "finding/assets/taipei_k_selection_cluster_validation/unit43_handoff.json":  "6eb16043333268e8c678451a715a8719f7734261f318e32a500d73b277f93284"
}
PREVIEW = {'index_1based': [1, 50], 'families': ['init1', 'init50', 'fixed', 'refit', 'ward_sub'],
           'ward_full': 'all four trees; all ten cuts'}
DESIGN = {
    'replicates_per_route_candidate': 50, 'sample_n': 365, 'population_n': 456,
    'seed_policy': {'B': {'initialization_first': 43001, 'samples_first': 44001, 'sample_kmeans_first': 45001},
                    'A': {'initialization_first': 43101, 'samples_first': 44101, 'sample_kmeans_first': 45101}},
    'sampling': 'NumPy Generator(PCG64), uniform without replacement, sorted fixed village order',
    'init': {'starts': [1, 50], 'paired_seeds': True, 'fit_full_sample': True},
    'fixed': 'select rows of frozen matrix',
    'refit': {'k': 2, 'pipelines': previous.PRIMARY, 'candidate_count': 4,
              'scope': 'recompute sample p0=sum(x)/sum(n), retain per-feature original m, StandardScaler and original weights; paired KMeans seed'},
    'ward': {'family': 'scipy.cluster.hierarchy.linkage(method=ward,metric=euclidean,optimal_ordering=False)',
             'cut': 'merge order; keep first n-K merges; deterministic fixed village order under ties',
             'same_rows_and_space': True},
    'reproducibility_spots': PREVIEW, 'nmi_average_method': 'arithmetic',
    'recommendation_rule': 'consider initialization, own-reference subsamples, weakest groups, Ward agreement, and block breadth independently; no aggregate ranking',
}


def addendum():
    return {'version': '1.0-4.3', 'approval_id': ID, 'date': '2026-11-30',
            'accepted_unit42_completion_report': True, 'authorized_units': ['4.3'], 'unauthorized_units': DENIED,
            'parents': [previous.parent.original_reference(),
                        {'path': previous.parent.APPROVED.as_posix(), 'sha256': previous.FIXED41[previous.parent.APPROVED.as_posix()]},
                        {'path': previous.ADDENDUM.as_posix(), 'sha256': FIXED42[previous.ADDENDUM.as_posix()]}],
            'route_order': list(PERIODS), 'periods': PERIODS, 'candidate_k': MODEL_K, 'expected_attempts': FAMILIES,
            'feature_set': 'A1', 'specification': 'S0', 'eligibility': 'T0', 'year_2025': 'input version and structure only',
            'kmeans_defaults': previous.BASE_PARAMS, 'reference_seeds': previous.SEEDS, 'fit_thread_limit': 1,
            'design': DESIGN, 'model_selection': 'shortlisted evidence only; final K and Pipeline pending'}


def approval(digest):
    return {'approval_id': ID, 'date': '2026-11-30', 'accepted_unit42_completion_report': True,
            'source': {'kind': 'explicit_current_student_request', 'section': 'Unit 4.3 §1', 'verbatim': QUOTE},
            'protocol': {'path': PROTOCOL.as_posix(), 'sha256': digest},
            'authorized_units': ['4.3'], 'unauthorized_units': DENIED, 'human_review': 'pending', 'teacher_acceptance': False}


def fixed(root):
    for name, digest in FIXED42.items():
        s.verify_file(root/name, digest)
    path = root/previous.OUT/'route_b_2024_k_selection_record.json'
    decision = s.read(path)
    s.require(decision.pop('decision_canonical_sha256') == B_PARENT_CANONICAL == s.digest(decision),
              'Unit 4.2 Route B canonical fingerprint')


def write_once(path, record):
    if path.is_file():
        s.require(s.read(path) == s.prep.audit.clean(record), f'The existing frozen record differs: {path.name}')
    else:
        s.write(path, record)


def record(root):
    fixed(root)
    write_once(root/PROTOCOL, addendum())
    write_once(root/APPROVAL, approval(s.sha(root/PROTOCOL)))


def authorize(root, unit='4.3', a=None, p=None):
    a, p = a or root/APPROVAL, p or root/PROTOCOL
    s.require(a.is_file(), 'Missing Unit 4.3 student approval')
    auth = s.read(a)
    digest = auth['protocol']['sha256']
    s.require(auth == approval(digest), 'Unexpected Unit 4.3 student approval')
    s.verify_file(p, digest)
    contract = s.read(p)
    s.require(contract == addendum(), 'Unexpected Unit 4.3 protocol')
    s.require(unit in contract['authorized_units'], f'unauthorized Unit {unit}')
    return digest


def validate(root, unit='4.3', a=None, p=None):
    root = Path(root).resolve()
    digest = authorize(root, unit, a, p)
    fixed(root)
    parent_ready, loaded, manifest, matrices = previous.validate(root, '4.2')
    s.require(all(parent_ready[k] for k in ('technical_ready', 'protocol_approved', 'chapter4_execution_authorized')),
              'Preserved prerequisite from Unit 4.2')
    handoff = s.read(root/previous.OUT/'unit43_handoff.json')
    s.require(handoff['unit'] == '4.3' and not handoff['execution_authorized'] and handoff['unit42_reproducibility']=='verified',
              'Unexpected historical 4.3 handoff')
    candidates = handoff['candidate_pipelines']
    for route, pipes in MODEL_K.items():
        for pipe, ks in pipes.items():
            s.require([row['decision']['k'] for row in candidates[f'{route}-{pipe}']['models']] == ks, 'Shortlist differs')
    evidence = {'technical_ready': True, 'protocol_approved': True, 'chapter4_execution_authorized': True,
                'authorized_unit': '4.3', 'approval_id': ID, 'approval_sha256': s.sha(root/APPROVAL), 'protocol_sha256': digest,
                'source_hashes': parent_ready['source_hashes'] | FIXED42, 'full_mode_b_reproduction_verified': False}
    return evidence, loaded, manifest, matrices


def negative(root):
    path = root/TEMP/'changed_protocol.json'
    tampered = addendum()
    tampered['fit_thread_limit'] = 2
    s.write(path, tampered)
    reports = []
    for unit, a, p, reason in [('4.3', root/TEMP/'absent_approval.json', None, 'Missing Unit 4.3 student approval'),
                               ('4.3', None, path, 'SHA-256 mismatch'), ('4.4', None, None, 'unauthorized Unit 4.4')]:
        result = previous.parent.readiness.gated(lambda: validate(root, unit, a, p)[0])
        s.require(not result['chapter4_execution_authorized'] and reason in result['reason'], reason)
        reports.append({'unit': unit, 'expected_reason': reason, 'passed': True})
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--unit', default='4.3')
    parser.add_argument('--record-student-approval', action='store_true')
    args = parser.parse_args()
    if args.record_student_approval:
        s.require(args.unit == '4.3', 'Approval source is specific to 4.3')
        record(args.root)
    evidence, *_ = validate(args.root, args.unit)
    evidence['negative_tests'] = negative(args.root)
    write_once(args.root/OUT/'execution_readiness.json', evidence)
    print({k: v for k, v in evidence.items() if k != 'source_hashes'})


if __name__ == '__main__':
    main()
