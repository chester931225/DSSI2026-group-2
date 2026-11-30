"""Independently verify the saved Unit 4.2 model and metric outputs."""

import argparse
from itertools import permutations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

import taipei_k_selection_cluster_validation_support as main

s, gate, OUT = main.s, main.gate, main.OUT
TOL = {'rtol': 1e-8, 'atol': 5e-10}
FILES = ['execution_readiness.json', 'k_search_model_registry.json', 'k_search_cluster_centers.json',
         'k_search_cluster_assignments.csv.gz', 'k_selection_metrics.json', 'candidate_k_shortlist.json',
         main.FROZEN_B]


def close(a, b, context):
    np.testing.assert_allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), err_msg=str(context), **TOL)


def formula(x, labels):
    ids = np.unique(labels)
    n = len(labels)
    members = [np.flatnonzero(labels == k) for k in ids]
    counts = np.array([len(i) for i in members])
    centers = np.stack([np.add.reduce(x[i], axis=0) / len(i) for i in members])
    grand = np.add.reduce(x, axis=0) / n
    wss = sum(float(np.linalg.norm(x[i] - c)**2) for i, c in zip(members, centers))
    bss = sum(int(m) * float(np.dot(c-grand, c-grand)) for m, c in zip(counts, centers))
    tss = float(np.linalg.norm(x-grand)**2)
    scatter = np.array([np.linalg.norm(x[i]-c, axis=1).sum()/len(i) for i, c in zip(members, centers)])
    dc = np.linalg.norm(centers[None, :, :] - centers[:, None, :], axis=2)
    center_duplicate = bool(np.any(dc[np.triu_indices(len(ids), 1)] < main.NUM['atol']))
    if not 2 <= len(ids) < n or center_duplicate:
        return dict(tss=tss, wss=wss, bss=bss, centers=centers, sizes=counts, sil=None,
                    ch=None, db=None, unavailable='duplicate centers' if center_duplicate else 'invalid effective K')
    d = np.linalg.norm(x[:, None, :] - x[None, :, :], axis=2)
    sums = np.column_stack([d[:, at].sum(axis=1) for at in members])
    means = sums / counts
    index = np.searchsorted(ids, labels)
    row = np.arange(n)
    within_n = counts[index] - 1
    a = np.divide(sums[row, index], within_n, out=np.zeros(n), where=within_n > 0)
    means[row, index] = np.inf
    b = means.min(axis=1)
    denominator = np.maximum(a, b)
    si = np.divide(b-a, denominator, out=np.zeros(n), where=(within_n > 0) & (denominator > 0))
    ratios = np.divide(scatter[:, None]+scatter[None, :], dc, out=np.zeros_like(dc), where=dc > 0)
    worst = ratios.max(axis=1)
    ch = (bss/(len(ids)-1))/(wss/(n-len(ids))) if wss else 1.
    return dict(tss=tss, wss=wss, bss=bss, centers=centers, sizes=counts, sil=si, ch=ch,
                db=float(worst.mean()), scatter=scatter, center_distances=dc, worst=worst, unavailable=None)


def agreement(table):
    a = np.asarray(table, float)
    row, col = a.sum(axis=1), a.sum(axis=0)
    n = a.sum()
    def choose2(v):
        return (v*(v-1)/2).sum()
    l, r, joint = choose2(row), choose2(col), choose2(a)
    expected = l*r/choose2(n)
    ari_denom = (l+r)/2-expected
    ari = (joint-expected)/ari_denom if ari_denom else 1.
    ij = a > 0
    mi = ((a[ij]/n)*np.log(a[ij]*n/(row[:, None]*col[None, :])[ij])).sum()
    def entropy(v):
        p = v[v > 0]/n
        return -(p*np.log(p)).sum()
    denom = (entropy(row)+entropy(col))/2
    return ari, mi/denom if denom else 1.


def synthetic():
    f = formula(np.array([[0.], [2.], [8.], [10.]]), np.array([0, 0, 1, 1]))
    close(f['sil'], [7/9, 5/7, 5/7, 7/9], 'two-cluster ordinary Euclidean silhouette')
    close([f['ch'], f['db']], [32., .25], 'two-cluster CH and DB')
    singleton = formula(np.array([[0.], [2.], [8.]]), np.array([0, 0, 1]))
    close(singleton['sil'], [3/4, 2/3, 0], 'singleton convention')
    duplicate = formula(np.array([[-2.], [2.], [-1.], [1.]]), np.array([0, 0, 1, 1]))
    s.require(duplicate['unavailable'] == 'duplicate centers' and duplicate['ch'] is None and duplicate['db'] is None,
              'Degenerate coincident member means')
    ari, nmi = agreement([[0, 2, 0], [0, 0, 2], [2, 0, 0]])
    close([ari, nmi], [1., 1.], 'permuted label invariance')
    return {'two_cluster_silhouettes': f['sil'].tolist(), 'CH': f['ch'], 'DB': f['db'],
            'singleton_silhouettes': singleton['sil'].tolist(), 'duplicate_center_status': duplicate['unavailable'],
            'permuted_labels_ari': ari, 'cases_passed': 6}


def verify_metrics(f, saved, context, unavailable=False):
    close([f[k] for k in ('tss', 'wss', 'bss')], [saved[k] for k in ('tss', 'wss', 'bss')], (context, 'variance'))
    close(f['tss'], f['wss']+f['bss'], (context, 'decomposition'))
    close(f['bss']/f['tss'] if f['tss'] else None, saved['partition_share'], (context, 'BSS/TSS'))
    if f['unavailable'] or unavailable:
        s.require(saved['ch'] is None and saved['db'] is None and saved['silhouette']['n'] == 0, f'{context}: expected undefined')
        return
    close([f['sil'].mean(), f['ch'], f['db']], [saved['silhouette']['mean'], saved['ch'], saved['db']], context)
    close(f['scatter'], saved['db_components']['scatter'], (context, 'DB scatter'))
    close(f['center_distances'], saved['db_components']['center_distances'], (context, 'DB distances'))
    close(f['worst'], saved['db_components']['max_ratio'], (context, 'DB worst'))
    worst_indices = np.asarray(saved['db_components']['worst_other_label'])
    own = np.arange(len(worst_indices))
    s.require(np.all(own != worst_indices), f'{context}: DB compared a center to itself')
    close((f['scatter'][own]+f['scatter'][worst_indices])/f['center_distances'][own, worst_indices], f['worst'], (context, 'DB worst labels'))


def check_distribution(values, got, context):
    values = np.asarray(values, float)
    values = values[np.isfinite(values)]
    s.require(got['n'] == len(values), f'{context}: summary N')
    if len(values):
        vals = np.quantile(values, [0, .05, .25, .5, .75, .95, 1])
        close([*vals, values.mean(), values.std(ddof=1) if len(values) > 1 else 0.],
              [got[k] for k in ('min', 'p5', 'p25', 'median', 'p75', 'p95', 'max', 'mean', 'sd')], context)


def check_labels(frame, y, f, c, meta, d, record):
    x, q, param = (record[key] for key in ('x', 'q', 'p'))
    assert np.array_equal(frame.village_id, q['ids']) and np.array_equal(frame.village_id, meta['fitting_village_ids'])
    assert frame.eligible.all() and frame.period.eq(meta['period']).all() and meta['effective_k'] == len(np.unique(y))
    assert (frame.candidate_id == meta['candidate_id']).all() and (frame.route == meta['route']).all() and (frame.k == meta['k']).all()
    assert all(meta[key] == record[key] for key in ('matrix_key', 'matrix_sha256', 'parameter_id'))
    assert meta['parameters'] == main.settings(meta['route'], meta['k'])
    assert all(library.get('num_threads') == 1 for library in meta['threadpool'])
    assert abs(d['inertia'] - meta['inertia']) < TOL['atol']
    close(f['sizes'], np.array(d['sizes'])[np.unique(y)], 'effective size')
    close(np.bincount(y, minlength=meta['k']), d['sizes'], 'all sizes')
    close(f['centers'], np.asarray(c['member_mean_model'], float)[np.unique(y)], 'member centers')
    fitted = np.asarray(c['space_model'])
    dist = np.linalg.norm(x[:, None]-fitted, axis=2)
    assigned = dist[np.arange(len(y)), y]
    sorted_dist = np.sort(dist, axis=1)
    close(assigned, sorted_dist[:, 0], 'nearest center')
    close(assigned, frame.assigned_distance, 'saved assigned distances')
    close(np.dot(assigned, assigned), meta['inertia'], 'independent Inertia')
    close(sorted_dist[:, 0], frame.nearest_distance, 'nearest saved distances')
    close(sorted_dist[:, 1], frame.second_nearest_distance, 'next nearest saved distances')
    close(dist[np.arange(len(y)), frame.nearest_label], sorted_dist[:, 0], 'nearest labels')
    close(dist[np.arange(len(y)), frame.second_nearest_label], sorted_dist[:, 1], 'second labels')
    assert not (frame.nearest_label == frame.second_nearest_label).any()
    difference = sorted_dist[:, 1] - sorted_dist[:, 0]
    close(difference, frame.absolute_margin, 'absolute margin')
    close(np.divide(difference, sorted_dist[:, 1], out=np.full(len(y), np.nan), where=sorted_dist[:, 1] > 0),
          frame.relative_margin, 'relative margin')
    assert np.array_equal(sorted_dist[:, 1] == 0, frame.relative_margin_zero_denominator)
    assert np.array_equal(np.isclose(sorted_dist[:, 0], sorted_dist[:, 1], **main.NUM), frame.tie)
    matching = [bool(g in np.unique(y) and np.allclose(fitted[g], x[y == g].mean(axis=0), **main.NUM)) for g in range(meta['k'])]
    assert matching == d['center_matches_member_mean'] == c['center_matches_member_mean']
    assert meta['status'] != 'verified' or all(matching)
    if f['sil'] is not None and not d['undefined_reason']:
        close(f['sil'], frame.silhouette, 'per-village silhouette')
        check_distribution(f['sil'], d['silhouette'], 'model silhouette distribution')
        close((f['sil'] < 0).mean(), d['silhouette']['negative_share'], 'overall negative silhouette share')
        for field in ('absolute_margin', 'relative_margin'):
            check_distribution(frame[field], d[field], field)
        valid_pair = frame[['silhouette','relative_margin']].dropna().to_numpy().T
        if d['margin_silhouette']['pearson'] is not None:
            close(np.corrcoef(valid_pair)[0, 1], d['margin_silhouette']['pearson'], 'Pearson margin versus silhouette')
            close(np.corrcoef(np.array([rankdata(v) for v in valid_pair]))[0, 1], d['margin_silhouette']['spearman'], 'Spearman margin versus silhouette')
    else:
        assert frame.silhouette.isna().all()
    min_n = np.min(q['n'], axis=1)
    assert (frame.minimum_denominator.to_numpy() == min_n).all()
    assert np.array_equal(frame.denominator_lt10, min_n < 10)
    assert np.array_equal(frame.denominator_lt5, min_n < 5)
    assert np.array_equal(frame.denominator_1_4, (min_n >= 1) & (min_n <= 4))
    assert np.array_equal(frame.observed_accidents, q['accidents'])
    close(frame.max_wilson_width, np.max(q['wilson'], axis=1), 'Wilson width')
    assert {row['village_id'] for row in d['low_denominator_cases']} == set(main.baseline.SPECIAL)
    weights = np.asarray(param['weights'])
    scales, offsets = np.asarray(param['scales']), np.asarray(param['centers'])
    scale_back = scales / np.sqrt(weights)
    close(fitted*scale_back+offsets, c['scale_proportion'], 'inverse-fitted centers')
    for g in np.unique(y):
        at = y == g
        prof = d['profiles'][str(g)]
        grp = d['groups'][str(g)]
        close(np.mean(q['raw'][at], axis=0), prof['raw_mean'], 'raw equal-village profile')
        close(np.median(q['raw'][at], axis=0), prof['raw_median'], 'raw median profile')
        close(q['x'][at].sum(axis=0), prof['sum_numerators'], 'total numerators')
        close(q['n'][at].sum(axis=0), prof['sum_denominators'], 'total denominators')
        close(q['x'][at].sum(axis=0)/q['n'][at].sum(axis=0), prof['denominator_weighted'], 'pooled denominator profile')
        close(np.mean(q['candidates']['compatible'][at], axis=0), prof['compatible_mean'], 'compatible profile')
        close(x[at].mean(axis=0)*scale_back+offsets, prof['member_center_proportion'], 'inverse member mean')
        assert grp['n'] == at.sum() and grp['lt5'] == (at.sum() < 5) and grp['lt10'] == (at.sum() < 10) and grp['lt20'] == (at.sum() < 20)
        for key in ('denominator_1_4', 'denominator_lt5', 'denominator_lt10'):
            close([frame[key][at].sum(), frame[key][at].mean()], [grp[key+'_sum'], grp[key+'_mean']], key)
        check_distribution(min_n[at], grp['minimum_denominator'], 'min denominator by group')
        check_distribution(frame.max_wilson_width[at], grp['max_wilson_width'], 'Wilson by group')
        if not d['undefined_reason']:
            check_distribution(f['sil'][at], grp['silhouette'], 'group silhouette distribution')
            close((f['sil'][at] < 0).mean(), grp['silhouette']['negative_share'], 'group negative silhouette')
    return float(np.max(np.abs(assigned - sorted_dist[:, 0])))


def compare_tables(data, labels):
    def fit_labels(route, candidate, k):
        return labels[f'{route}-{candidate}-K{k}']
    for name, equal in [('adjacent_k', False), ('equal_k', True)]:
        for e in data[name]:
            l = fit_labels(e['route'], 'M03', e['k']) if equal else fit_labels(e['route'], e['candidate_id'], e['k_from'])
            r = fit_labels(e['route'], 'M04', e['k']) if equal else fit_labels(e['route'], e['candidate_id'], e['k_to'])
            a = e['k'] if equal else e['k_from']
            b = e['k'] if equal else e['k_to']
            table = np.bincount(l*b+r, minlength=a*b).reshape(a, b)
            assert np.array_equal(table, e['contingency'])
            assert np.array_equal(table.sum(axis=1), e['source_sizes']) and np.array_equal(table.sum(axis=0), e['target_sizes'])
            close(agreement(table), [e['ari'], e['nmi']], name)
            if equal:
                best = max(sum(table[i, j] for i, j in enumerate(perm)) for perm in permutations(range(a)))
                actual = sum(table[i, int(j)] for j, i in e['mapping_m04_to_m03'].items())
                assert best == actual and 456-actual == e['changed_villages']
                close(actual/456, e['aligned_share'], 'aligned agreement')
                for pair in e['matches']:
                    i, j = pair['m03_label'], pair['m04_label']
                    overlap = table[i, j]
                    union = table[i].sum()+table[:, j].sum()-overlap
                    close(overlap/union if union else None, pair['jaccard'], 'Jaccard')
            else:
                actual_rows = np.divide(table, table.sum(1)[:, None], out=np.zeros(table.shape), where=table.sum(1)[:, None] > 0)
                actual_cols = np.divide(table, table.sum(0)[None, :], out=np.zeros(table.shape), where=table.sum(0)[None, :] > 0)
                close(actual_rows, e['row_share'], 'adjacent K source shares')
                close(actual_cols, e['column_share'], 'adjacent K target shares')


def verify(root, refit=False):
    root = Path(root).resolve()
    out = root / OUT
    access, inputs = main.get_inputs(root)
    files = {p: s.sha(out/p) for p in FILES}
    model_info = s.read(out / 'k_search_model_registry.json')
    centers = s.read(out / 'k_search_cluster_centers.json')
    data = s.read(out / 'k_selection_metrics.json')
    shortlist = s.read(out / 'candidate_k_shortlist.json')
    frozen = s.read(out / main.FROZEN_B)
    fingerprint = frozen.pop('decision_canonical_sha256')
    assert s.digest(frozen) == fingerprint and frozen['period'] == '2024' and frozen['route'] == 'B'
    assert all(k.startswith('B-') for k in frozen['model_ids']) and frozen['fixed_before_route_a_fit']
    assert files[main.FROZEN_B] == model_info['frozen_route_b_sha256'] == shortlist['frozen_route_b_sha256']
    assert all(v == shortlist['pipelines'][k] for k, v in frozen['decision'].items())
    assert all(v == data['curves'][k] for k, v in frozen['curves'].items())
    for mid, d in frozen['model_metrics'].items():
        assert d == {key: data['models'][mid][key] for key in d}
    assert shortlist['final_k'] is None and shortlist['final_pipeline'] is None
    frames = pd.read_csv(out / 'k_search_cluster_assignments.csv.gz',
                         dtype={'village_id': str, 'period': str})
    assert len(frames) == model_info['assignment_rows'] == 14592 and not frames.duplicated(['model_id','village_id']).any()
    assert len(centers) == len(data['models']) == len(model_info['models']) == frames.model_id.nunique() == 32
    labels, tested, fits = {}, {}, {}
    old_models, old_centers, _, old_labels = main.baseline_inputs(root)
    for mid, frame in frames.groupby('model_id', sort=False):
        meta, c, saved = model_info['models'][mid], centers[mid], data['models'][mid]
        r, candidate = meta['route'], meta['candidate_id']
        record = inputs[r, candidate]
        x, y = record['x'], frame.original_label.to_numpy(int)
        labels[mid] = y
        f = formula(x, y)
        verify_metrics(f, saved, mid, unavailable=bool(saved['undefined_reason']))
        maximum_nearest_error = check_labels(frame, y, f, c, meta, saved, record)
        tested[mid] = {'metrics_verified': True, 'status': meta['status'], 'effective_k': meta['effective_k'],
                       'largest_assignment_distance_discrepancy': maximum_nearest_error,
                       'centroid_max_abs_vs_member': saved['max_abs_center_member_difference']}
        if meta['model_origin'] == 'reused':
            assert meta['k'] == 2 and np.array_equal(y, old_labels.get_group(mid).assigned_label)
            close(c['space_model'], old_centers[mid]['space_model'], 'exact reused K2 source')
            close(meta['inertia'], old_models[mid]['inertia'], 'K2 inertia')
            fits[mid] = {'method': 'verified frozen 4.1 reuse', 'same_labels': True,
                         'independent_fixed_refit': 'already completed in Unit 4.1'}
        elif refit:
            assert access['authorized_unit'] == '4.2' and meta['k'] in gate.SEARCH[1:] and candidate in gate.PRIMARY
            params = {k: v for k, v in meta['parameters'].items() if k != 'sample_weight'}
            km, warns, threads = main.baseline.fit(x, params)
            same = bool(np.array_equal(y, km.labels_))
            comparable = np.bincount(y*meta['k']+km.labels_, minlength=meta['k']**2).reshape(meta['k'], meta['k'])
            matching = bool(np.allclose(km.cluster_centers_, c['space_model'], **TOL))
            inertia_close = bool(np.isclose(km.inertia_, meta['inertia'], **TOL))
            fits[mid] = {'method': 'same settings technical refit', 'same_labels': same, 'ari': agreement(comparable)[0],
                         'centers_equal_original_order': matching, 'inertia_equal': inertia_close,
                         'n_iter_equal': bool(km.n_iter_ == meta['n_iter']), 'warnings': warns,
                         'passed': same and matching and inertia_close and km.n_iter_ == meta['n_iter'] and all(t['num_threads'] == 1 for t in threads)}
    for group, curve in data['curves'].items():
        route, candidate = group.split('-')
        x = inputs[route, candidate]['x']
        tss = np.square(x-x.mean(axis=0)).sum()
        close(tss, data['nulls'][group]['tss'], 'K1 TSS')
        close(x.mean(axis=0), data['nulls'][group]['center'], 'K1 global center')
        prev = None
        for row in curve['points']:
            k = row['k']
            current = tss if k == 1 else data['models'][f'{group}-K{k}']['inertia']
            close([current, current/tss, 1-current/tss], [row['inertia'], row['normalized_inertia'], row['inertia_reduction']], 'curve')
            if prev is not None:
                close([prev-current, (prev-current)/prev, (prev-current)/tss],
                      [row['delta_w'], row['delta_relative_previous'], row['delta_r']], 'marginal gains')
            prev = current
    for route, candidate in inputs:
        x = inputs[route,candidate]['x']
        null = data['nulls'][f'{route}-{candidate}']
        close(x.var(axis=0,ddof=0).sum()*len(x), null['tss'], 'independent null variance formula')
    compare_tables(data, labels)
    for row in data['cross_space']:
        x = inputs[row['route'], row['evaluation_space']]['x']
        y = labels[f"{row['route']}-{row['label_source']}-K{row['k']}"]
        verify_metrics(formula(x, y), row, 'cross-space', unavailable=bool(row['undefined_reason']))
    for row in data['feature_blocks']:
        x = inputs[row['route'], 'M03']['x'][:, main.BLOCKS[row['block']]]
        y = labels[f"{row['route']}-{row['label_source']}-K{row['k']}"]
        f = formula(x, y)
        close([f[k] for k in ('tss', 'wss', 'bss')], [row[k] for k in ('tss', 'wss', 'bss')], 'block partition')
        close(f['bss']/f['tss'], row['partition_share'], 'block share')
    block_frame = pd.DataFrame(data['feature_blocks'])
    for group, part in block_frame.groupby(['route','label_source','k']):
        other = next(e for e in data['cross_space'] if (e['route'],e['label_source'],e['k']) == group and e['evaluation_space']=='M03')
        close(part[['tss','wss','bss']].sum(), [other[k] for k in ('tss','wss','bss')], 'block equals full variance')
    result = {'status': 'verified' if all(rec.get('passed', True) for rec in fits.values()) else 'refit_review',
              'tolerance': TOL, 'metrics_verified_models': len(tested), 'assignment_rows': len(frames), 'models': tested,
              'cross_space_rows': len(data['cross_space']), 'block_rows': len(data['feature_blocks']),
              'adjacent_k_rows': len(data['adjacent_k']), 'same_k_rows': len(data['equal_k']),
              'refit_new_models': sum(rec['method']=='same settings technical refit' for rec in fits.values()),
              'refits': fits, 'hands_on_examples': synthetic(), 'source_files_sha256': files,
              'interpretation': 'Same-settings reproduction is local numerical verification only; no stability study.'}
    print({k: result[k] for k in ('status','metrics_verified_models','refit_new_models','cross_space_rows','block_rows')},flush=True)
    return result


def deliver_handoff(root, verification):
    out = root / OUT
    models = s.read(out / 'k_search_model_registry.json')
    metrics = s.read(out / 'k_selection_metrics.json')
    shortlist = s.read(out / 'candidate_k_shortlist.json')
    by_pipeline = {}
    for pipe, record in shortlist['pipelines'].items():
        candidates = []
        for choice in record['shortlist']:
            mid = choice['model_id']
            model = models['models'][mid]
            data = metrics['models'][mid]
            candidates.append({
                'decision': choice,
                'model_contract': {k: model[k] for k in ('matrix_key', 'matrix_sha256', 'parameter_id', 'feature_order',
                                                        'parameters', 'centers_ref', 'assignments_ref', 'model_origin')},
                'metrics': {k: data[k] for k in ('inertia', 'partition_share', 'silhouette', 'ch', 'db', 'groups')},
            })
        by_pipeline[pipe] = {'route': record['route'], 'period': record['period'],
                             'internal_metric_extrema': record['best'], 'elbow_heuristic': record['elbow_heuristic'],
                             'criterion_disagreement': record['criterion_disagreement'], 'models': candidates}
    handoff = {
        'unit': '4.3', 'execution_authorized': False, 'status': 'technically_prepared_awaiting_student_review_and_authorization',
        'final_k': None, 'final_pipeline': None, 'unit42_completion_mode': 'Mode A; local',
        'unit42_reproducibility': verification['status'],
        'full_mode_b_reproduction_verified': False, 'teacher_accepted': False,
        'frozen_route_b_2024_record_sha256': models['frozen_route_b_sha256'],
        'model_outputs': {name: {'path': (OUT/name).as_posix(), 'sha256': s.sha(out/name)} for name in [*FILES, 'k_selection_reproducibility.json']},
        'candidate_pipelines': by_pipeline,
        'planned_checks_not_executed': main.TESTS,
        'pending_questions': [
            'Do weakly separated partitions reproduce across starts, subsamples and Ward?',
            'Does pipeline disagreement persist under independent stability evaluation, including comparison in common spaces?',
            'Do small groups and villages with low effective denominators keep membership?',
            'Do stability and profile evidence support discrete groups or continuous heterogeneity?',
        ],
        'preconditions': ['Student review of Unit 4.2', 'Separate explicit Unit 4.3 approval',
                          'Verify immutable input hashes, frozen preprocessing and current model hashes before fitting'],
        'role_plan': {'DA': '詹明翰', 'DE': '謝子詮', 'PM': '曾翊涵'},
        'human_contributions_verified': False,
    }
    s.write(out / 'unit43_handoff.json', handoff)
    return handoff

def main_cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--refit', action='store_true')
    args = parser.parse_args()
    result = verify(args.root, refit=args.refit)
    s.write(args.root / OUT / 'k_selection_reproducibility.json', result)
    if result['status'] == 'verified' and args.refit:
        deliver_handoff(args.root.resolve(), result)
    return 0 if result['status']=='verified' else 2


if __name__ == '__main__':
    raise SystemExit(main_cli())
