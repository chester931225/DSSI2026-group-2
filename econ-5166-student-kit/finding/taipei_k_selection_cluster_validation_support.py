"""Run the authorized Unit 4.2 candidate search on frozen Taipei accident features."""

import argparse
import gzip
import io
import platform
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist, pdist
from scipy.stats import pearsonr, spearmanr
from sklearn.metrics import (adjusted_rand_score, calinski_harabasz_score,
                             davies_bouldin_score, normalized_mutual_info_score,
                             silhouette_samples)
from threadpoolctl import threadpool_limits

import taipei_clustering_model_design_support as baseline
import validate_taipei_k_selection_execution as gate

s = gate.s
OUT = gate.OUT
FROZEN_B = 'route_b_2024_k_selection_record.json'
BLOCKS = {'Temporal': [0, 1, 2, 3], 'Location': [4], 'Collision': [5, 6, 7]}
NUM = {'rtol': 1e-9, 'atol': 1e-10}
TESTS = ['Initialization: fixed seed grid, n_init=1 and 50 separately',
         'Subsampling: 80% without replacement, 50 repetitions, common villages; fixed preprocessing and full pipeline refit separately',
         'Ward: Euclidean Ward linkage, same matrix/K, internal metrics and ARI/NMI']


def distribution(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return baseline.distribution(x) | {'p5': float(np.quantile(x, .05)), 'n': len(x)} if len(x) else {'n': 0}


def silhouette_summary(x):
    x = np.asarray(x, float)
    valid = x[np.isfinite(x)]
    return distribution(valid) | {'negative_n': int((valid < 0).sum()),
                                   'negative_share': float((valid < 0).mean()) if len(valid) else None}


def settings(route, k):
    return gate.BASE_PARAMS | {'n_clusters': k, 'random_state': gate.SEEDS[route]}


def get_inputs(root):
    access, loaded, manifest, tables = gate.validate(root)
    features = loaded['catalog']['feature_sets']['A1']
    quality = baseline.quality_inputs(root, loaded, features)
    inputs = {}
    for key, table in tables.items():
        route, specification, period, candidate, variant = key.split(':')
        q = quality[period]
        row = manifest[key]
        p = loaded['parameters']['parameters'][row['parameter_id']]
        expected_method = 'raw' if candidate in gate.SUPPLEMENT else 'compatible'
        x = np.ascontiguousarray(table.to_numpy(dtype='float64'))
        blocks = [s.prep.BLOCK[f] for f in features]
        s.require(blocks == ['Temporal'] * 4 + ['Location'] + ['Collision'] * 3, f'A1 block order: {key}')
        weights = [8 / (3 * len(indices)) for indices in BLOCKS.values() for _ in indices]
        s.require(
            (specification, variant, period) == ('S0', 'fit', gate.PERIODS[route]) and
            list(table.columns) == features and x.shape == (456, 8) and np.isfinite(x).all() and
            np.array_equal(table.index, q['ids']) and len(set(q['ids'])) == 456 and (q['n'] > 0).all() and
            p['fit_route'] == route and p['fit_period'] == period and list(p['fit_ids']) == list(q['ids']) and
            p['candidate']['method'] == expected_method and np.allclose(p['weights'], weights if candidate == 'M04' else 1) and
            s.digest({k: v for k, v in p.items() if k != 'parameter_id'}) == row['parameter_id'] and
            np.allclose(baseline.inverse(x, p), q['candidates'][expected_method], **NUM), f'Frozen matrix contract: {key}')
        inputs[route, candidate] = {'x': x, 'q': q, 'p': p, 'features': features, 'proportion_type': expected_method,
                                    'matrix_key': key, 'matrix_sha256': row['sha256'], 'parameter_id': row['parameter_id']}
    return access, inputs


def partition(x, y, k):
    sizes = np.bincount(y, minlength=k)
    centers = np.full((k, x.shape[1]), np.nan)
    present = np.flatnonzero(sizes)
    centers[present] = [x[y == j].mean(axis=0) for j in present]
    overall = x.mean(axis=0)
    tss = float(np.square(x - overall).sum())
    wss = float(np.square(x - centers[y]).sum())
    bss = float((sizes[present] * np.square(centers[present] - overall).sum(axis=1)).sum())
    s.require(np.isclose(tss, wss + bss, **NUM), 'TSS must equal WSS + BSS')
    return centers, sizes, {'tss': tss, 'wss': wss, 'bss': bss, 'partition_share': bss / tss if tss else None}


def metrics(x, y, k, invalid=None):
    centers, sizes, result = partition(x, y, k)
    effective = int(np.count_nonzero(sizes))
    reason = invalid
    if not 2 <= effective < len(x) or effective < k:
        reason = 'effective K outside contract'
    if effective == k and (pdist(centers) < NUM['atol']).any():
        reason = 'duplicate member centers'
    scatter = [np.linalg.norm(x[y == j] - centers[j], axis=1).mean() if sizes[j] else None for j in range(k)]
    db_components = {'scatter': scatter}
    if reason:
        si, ch, db = np.full(len(x), np.nan), None, None
    else:
        with threadpool_limits(limits=1):
            si = silhouette_samples(x, y, metric='euclidean')
            ch = float(calinski_harabasz_score(x, y))
            db = float(davies_bouldin_score(x, y))
        dist = cdist(centers, centers)
        ratio = np.divide(np.add.outer(scatter, scatter), dist, out=np.full_like(dist, -np.inf), where=dist > 0)
        worst = ratio.argmax(axis=1)
        db_components |= {'center_distances': dist.tolist(), 'worst_other_label': worst.tolist(),
                          'max_ratio': ratio[np.arange(k), worst].tolist()}
    return result | {'effective_k': effective, 'valid_n': len(x), 'sizes': sizes.tolist(), 'ch': ch, 'db': db,
                     'db_components': db_components, 'silhouette': silhouette_summary(si), 'undefined_reason': reason}, si, centers


def original_profiles(q, y, member, fitted, p, k):
    inverse_fitted = baseline.inverse(fitted, p)
    inverse_member = baseline.inverse(member, p)
    result = {}
    for j in range(k):
        at = y == j
        if not at.any():
            continue
        num, den = q['x'][at].sum(axis=0), q['n'][at].sum(axis=0)
        selected = q['candidates'][p['candidate']['method']][at].mean(axis=0)
        result[j] = {'raw_mean': q['raw'][at].mean(axis=0).tolist(), 'raw_median': np.median(q['raw'][at], axis=0).tolist(),
                     'sum_numerators': num.tolist(), 'sum_denominators': den.tolist(), 'denominator_weighted': (num / den).tolist(),
                     'compatible_mean': q['candidates']['compatible'][at].mean(axis=0).tolist(),
                     'member_mean_model': member[j].tolist(), 'fit_center_model': fitted[j].tolist(),
                     'fit_center_proportion': inverse_fitted[j].tolist(), 'member_center_proportion': inverse_member[j].tolist(),
                     'inverse_member_matches_input': bool(np.allclose(inverse_member[j], selected, **NUM))}
    s.require(all(v['inverse_member_matches_input'] for v in result.values()), 'Frozen inverse transform does not match member values')
    s.require(np.isfinite(inverse_fitted).all() and (inverse_fitted >= -NUM['atol']).all() and (inverse_fitted <= 1 + NUM['atol']).all(),
              'Fitted center inverse outside proportion range')
    return result, inverse_fitted


def baseline_inputs(root):
    p = root / gate.parent.OUT
    labels = pd.read_csv(p / 'baseline_cluster_assignments.csv', dtype={'village_id': str})
    return (s.read(p / 'baseline_model_registry.json')['models'], s.read(p / 'baseline_cluster_centers.json'),
            s.read(p / 'baseline_clustering_diagnostics.json')['diagnostics'], labels.groupby('model_id', sort=False))


def get_model(mid, route, k, record, stored, access):
    x, q = record['x'], record['q']
    params = settings(route, k)
    s.require(access['technical_ready'] and access['protocol_approved'] and
              access['chapter4_execution_authorized'] and access['authorized_unit'] == '4.2', 'Unit 4.2 fitting gate is closed')
    if k == 2:
        models, centers, _, labels = stored
        old = models[mid]
        data = labels.get_group(mid)
        s.require(old['status'] == 'verified' and old['parameters'] == params and old['effective_k'] == k and
                  old['fitting_village_ids'] == q['ids'].tolist() and np.array_equal(data.village_id, q['ids']) and
                  all(old[key] == record[key] for key in ('matrix_key', 'matrix_sha256', 'parameter_id')) and old['feature_order'] == record['features'], f'K=2 reuse mismatch: {mid}')
        return np.array(centers[mid]['space_model']), data.assigned_label.to_numpy(int), old['inertia'], old['n_iter'], old['warning_records'], old['threadpool'], 'reused'
    s.require(k in gate.SEARCH[1:] and mid.split('-')[1] in gate.PRIMARY, f'New fit outside scope: {mid}')
    model, warnings, threads = baseline.fit(x, {name: value for name, value in params.items() if name != 'sample_weight'})
    return model.cluster_centers_, model.labels_, float(model.inertia_), int(model.n_iter_), warnings, threads, 'newly_fitted'


def evaluate(mid, route, candidate, k, record, stored, access):
    x, q, p = (record[key] for key in ('x', 'q', 'p'))
    fitted, labels, inertia, iterations, warnings, threads, origin = get_model(mid, route, k, record, stored, access)
    sizes = np.bincount(labels, minlength=k)
    duplicate = bool((pdist(fitted) < NUM['atol']).any())
    met, si, member = metrics(x, labels, k, 'duplicate fitted centers' if duplicate else None)
    distance = cdist(x, fitted)
    order = np.argsort(distance, axis=1, kind='stable')
    nearest, second = np.take_along_axis(distance, order[:, :2], axis=1).T
    assigned = distance[np.arange(len(x)), labels]
    tie = np.isclose(nearest, second, **NUM)
    rel = np.divide(second - nearest, second, out=np.full(len(x), np.nan), where=second != 0)
    actual_inertia = float(np.square(assigned).sum())
    s.require(np.isclose(actual_inertia, inertia, **NUM) and np.allclose(assigned, nearest, **NUM), f'Assignment/Inertia check: {mid}')
    match = np.array([bool(sizes[g] and np.allclose(fitted[g], member[g], **NUM)) for g in range(k)])
    status = 'degenerate' if met['undefined_reason'] else 'centroid_review' if not match.all() else 'iteration_review' if iterations >= gate.BASE_PARAMS['max_iter'] else 'verified'
    profiles, inverse = original_profiles(q, labels, member, fitted, p, k)
    minimum_n = q['n'].min(axis=1)
    counts = {g: int(n) for g, n in enumerate(sizes)}
    min_size, max_size = int(sizes.min()), int(sizes.max())
    shares = sizes / len(x)
    nonempty = shares[shares > 0]
    meta = dict(model_id=mid, route=route, period=gate.PERIODS[route], specification='S0', candidate_id=candidate,
                k=k, effective_k=met['effective_k'], feature_order=record['features'], parameters=settings(route, k),
                fitting_village_ids=q['ids'].tolist(), model_origin=origin, primary=candidate in gate.PRIMARY,
                matrix_key=record['matrix_key'], matrix_sha256=record['matrix_sha256'], parameter_id=record['parameter_id'],
                centers_ref=f'k_search_cluster_centers.json#{mid}', assignments_ref='k_search_cluster_assignments.csv.gz',
                n_iter=iterations, inertia=inertia, warning_records=warnings, threadpool=threads, status=status,
                unit41_model_ref=f'{gate.parent.OUT.as_posix()}/baseline_model_registry.json#{mid}' if origin == 'reused' else None)
    df = pd.DataFrame(dict(model_id=mid, route=route, period=gate.PERIODS[route], candidate_id=candidate, k=k,
                           village_id=q['ids'], village_name=q['village'], original_label=labels, eligible=True, silhouette=si,
                           nearest_label=order[:, 0], second_nearest_label=order[:, 1], nearest_distance=nearest,
                           second_nearest_distance=second, assigned_distance=assigned, absolute_margin=second-nearest,
                           relative_margin=rel, relative_margin_zero_denominator=second == 0, tie=tie,
                           minimum_denominator=minimum_n, denominator_1_4=(minimum_n >= 1) & (minimum_n <= 4),
                           denominator_lt5=minimum_n < 5, denominator_lt10=minimum_n < 10,
                           observed_accidents=q['accidents'], max_wilson_width=q['wilson'].max(axis=1)))
    groups = {}
    for g, size in counts.items():
        if not size:
            groups[g] = {'n': 0, 'share': 0, 'empty': True}
            continue
        rows = df[df.original_label == g]
        n_summary = distribution(rows.minimum_denominator)
        groups[g] = {'n': size, 'share': shares[g], 'singleton': size == 1,
                     'lt5': size < 5, 'lt10': size < 10, 'lt20': size < 20,
                     'silhouette': silhouette_summary(rows.silhouette), 'minimum_denominator': n_summary,
                     'denominator_iqr': n_summary['p75'] - n_summary['p25'],
                     **{f'{flag}_{agg}': getattr(rows[flag], agg)() for flag in ('denominator_1_4', 'denominator_lt5', 'denominator_lt10')
                        for agg in ('sum', 'mean')},
                     **{col: distribution(rows[col]) for col in ('observed_accidents', 'max_wilson_width',
                                                                 'assigned_distance', 'nearest_distance', 'second_nearest_distance',
                                                                 'absolute_margin', 'relative_margin')}}
    valid = df[['silhouette', 'relative_margin']].dropna()
    correlations = (dict(pearson=float(pearsonr(*valid.to_numpy().T).statistic),
                         spearman=float(spearmanr(*valid.to_numpy().T).statistic), n=len(valid))
                    if len(valid) > 2 and (valid.nunique() > 1).all() else {'pearson': None, 'spearman': None, 'n': len(valid)})
    raw_group_means = np.asarray([g['raw_mean'] for g in profiles.values()])
    spread = np.ptp(raw_group_means, axis=0)
    pairs = [{'labels': [g, h], 'raw_mean_difference': (np.array(profiles[h]['raw_mean']) - profiles[g]['raw_mean']).tolist()}
             for g in profiles for h in profiles if h > g]
    diag = met | dict(inertia=inertia, independently_recomputed_inertia=actual_inertia, inertia_minus_wss=inertia-met['wss'],
                      inertia_reduction=1-inertia/met['tss'], smallest=min_size, largest=max_size, shares=shares.tolist(),
                      largest_smallest_ratio=max_size/min_size if min_size else None, singleton=bool((sizes == 1).any()),
                      empty=bool((sizes == 0).any()), normalized_entropy=float(-(nonempty*np.log(nonempty)).sum()/np.log(k)),
                      duplicate_fitted_center=duplicate, center_matches_member_mean=match.tolist(),
                      max_abs_center_member_difference=float(np.nanmax(np.abs(fitted-member))),
                      max_iter_reached=iterations >= gate.BASE_PARAMS['max_iter'], warnings=warnings, groups=groups,
                      margin_silhouette=correlations, ties=int(tie.sum()), absolute_margin=distribution(df.absolute_margin),
                      relative_margin=distribution(df.relative_margin), low_denominator_cases=df[df.village_id.isin(baseline.SPECIAL)].to_dict('records'),
                      profiles=profiles, raw_profile_spread=spread.tolist(), raw_profile_pairs=pairs,
                      raw_profile_mean_spread_by_block={b: float(spread[idx].mean()) for b, idx in BLOCKS.items()})
    center = dict(feature_order=record['features'], original_label_order=list(range(k)), space_model=fitted.tolist(),
                  member_mean_model=member.tolist(), proportion_type=record['proportion_type'],
                  scale_proportion=inverse.tolist(), center_matches_member_mean=match.tolist())
    return meta, center, diag, df


def overlap(left, right, kl, kr):
    tab = np.zeros((kl, kr), dtype=int)
    np.add.at(tab, (left, right), 1)
    row_totals, col_totals = tab.sum(axis=1), tab.sum(axis=0)
    row = np.divide(tab, row_totals[:, None], out=np.zeros(tab.shape), where=row_totals[:, None] > 0)
    col = np.divide(tab, col_totals[None, :], out=np.zeros(tab.shape), where=col_totals[None, :] > 0)
    return tab, {'ari': adjusted_rand_score(left, right), 'nmi': normalized_mutual_info_score(left, right),
                 'contingency': tab.tolist(), 'row_share': row.tolist(), 'column_share': col.tolist(),
                 'source_sizes': row_totals.tolist(), 'target_sizes': col_totals.tolist()}


def comparisons(route, frames, diagnostics, inputs):
    adjacent, aligned, cross, blocks = [], [], [], []
    def label(candidate, k):
        return frames[f'{route}-{candidate}-K{k}'].original_label.to_numpy(int)
    for candidate in gate.PRIMARY:
        for k in gate.SEARCH[:-1]:
            tab, row = overlap(label(candidate, k), label(candidate, k+1), k, k+1)
            left, right = np.asarray(row['row_share']), np.asarray(row['column_share'])
            adjacent.append(dict(route=route, candidate_id=candidate, k_from=k, k_to=k+1, **row,
                                 strongest_target=[int(j) if size else None for j, size in zip(tab.argmax(axis=1), tab.sum(axis=1))],
                                 strongest_source=[int(j) if size else None for j, size in zip(tab.argmax(axis=0), tab.sum(axis=0))],
                                 split_at_20pct={i: np.flatnonzero(p >= .2).tolist() for i, p in enumerate(left) if (p >= .2).sum() > 1},
                                 merge_at_20pct={j: np.flatnonzero(p >= .2).tolist() for j, p in enumerate(right.T) if (p >= .2).sum() > 1}))
    for k in gate.SEARCH:
        tab, row = overlap(label('M03', k), label('M04', k), k, k)
        left, right = linear_sum_assignment(-tab)
        matches = []
        matched_n = int(tab[left, right].sum())
        for i, j in zip(left, right):
            p3 = diagnostics[f'{route}-M03-K{k}']['profiles'].get(i)
            p4 = diagnostics[f'{route}-M04-K{k}']['profiles'].get(j)
            delta = np.array(p4['raw_mean']) - p3['raw_mean'] if p3 and p4 else np.full(8, np.nan)
            common = int(tab[i, j])
            union = int(tab[i].sum() + tab[:, j].sum() - common)
            matches.append(dict(m03_label=i, m04_label=j, overlap=common, jaccard=common/union if union else None,
                                size_m04_minus_m03=int(tab[:, j].sum()-tab[i].sum()), raw_mean_m03=p3['raw_mean'] if p3 else None,
                                raw_mean_m04=p4['raw_mean'] if p4 else None, raw_mean_m04_minus_m03=delta.tolist(),
                                raw_mean_absolute_difference_by_block={b: float(np.abs(delta[idx]).mean()) for b, idx in BLOCKS.items()}))
        aligned.append(dict(route=route, k=k, **row, aligned_share=matched_n/456, changed_villages=456-matched_n, matches=matches,
                            mapping_m04_to_m03={j: i for i, j in zip(left, right)}))
        for source in gate.PRIMARY:
            y = label(source, k)
            reason = diagnostics[f'{route}-{source}-K{k}']['undefined_reason']
            for space in gate.PRIMARY:
                x = inputs[route, space]['x']
                m, _, _ = metrics(x, y, k, reason)
                cross.append(dict(route=route, k=k, label_source=source, evaluation_space=space, native=source == space, **m))
            x = inputs[route, 'M03']['x']
            _, _, full = partition(x, y, k)
            out = []
            for name, cols in BLOCKS.items():
                _, _, part = partition(x[:, cols], y, k)
                out.append(dict(route=route, k=k, label_source=source, evaluation_space='M03', block=name, features=len(cols),
                                **part, share_of_full_bss=part['bss']/full['bss'] if full['bss'] else None))
            s.require(all(np.isclose(sum(z[key] for z in out), full[key], **NUM) for key in ('tss', 'wss', 'bss')), 'Block reconstruction')
            blocks.extend(out)
    return adjacent, aligned, cross, blocks


def curves_and_shortlist(route, diagnostics, nulls):
    curves, choices = {}, {}
    for m in gate.PRIMARY:
        key = f'{route}-{m}'
        base = nulls[key]['tss']
        rows = [{'k': 1, 'inertia': base, 'normalized_inertia': 1., 'inertia_reduction': 0.,
                 'partition_share': 0., 'delta_w': None, 'delta_r': None, 'delta_relative_previous': None}]
        for k in gate.SEARCH:
            d = diagnostics[f'{key}-K{k}']
            prev = rows[-1]['inertia']
            delta = prev - d['inertia']
            rows.append(dict(k=k, inertia=d['inertia'], normalized_inertia=d['inertia']/base,
                             inertia_reduction=1-d['inertia']/base, partition_share=d['partition_share'], delta_w=delta,
                             delta_r=delta/base, delta_relative_previous=delta/prev if prev else None))
        normalized = np.array([r['normalized_inertia'] for r in rows])
        progress = np.linspace(0, 1, len(rows))
        chord = normalized[0] + (normalized[-1] - normalized[0]) * progress
        distance = (chord-normalized) / np.sqrt(1 + (normalized[-1]-normalized[0])**2)
        elbow = int(np.argmax(distance[1:-1])) + 2
        for row, value in zip(rows, distance):
            row['elbow_chord_distance'] = value
        valid = {k: diagnostics[f'{key}-K{k}'] for k in gate.SEARCH if not diagnostics[f'{key}-K{k}']['undefined_reason']}
        s.require(valid, f'No valid shortlist model: {key}')
        best = {
            'silhouette': max(valid, key=lambda k: valid[k]['silhouette']['mean']),
            'CH': max(valid, key=lambda k: valid[k]['ch']),
            'DB': min(valid, key=lambda k: valid[k]['db']),
        }
        # The extrema ensure each distinct internal criterion can make its case.
        # Add a parsimonious elbow contrast if fewer than three distinct extrema are represented.
        candidates = list(dict.fromkeys(best.values()))
        if len(candidates) < 3 and elbow in valid and elbow not in candidates:
            candidates.append(elbow)
        if len(candidates) < 2:
            contrast = next((k for k in valid if k not in candidates), None)
            if contrast is not None:
                candidates.append(contrast)
        gains = [float(r['delta_r']) for r in rows[1:]]
        curves[key] = {'points': rows, 'monotone': all(g >= -NUM['atol'] for g in gains),
                       'elbow_k_heuristic': elbow, 'elbow_suspect_of_boundary_bias': elbow == 2,
                       'assessed_elbow': 'descriptive heuristic, gains decrease in stages; see adjacent gains',
                       'last_gain_relative_to_first': gains[-1]/gains[0] if gains[0] else None}
        shortlist = []
        for k in sorted(candidates):
            d = valid[k]
            g = max((j for j in d['groups'].values() if j['n']), key=lambda j: j['denominator_lt10_mean'])
            qualifying = [name for name, winner in best.items() if winner == k]
            contrast = [name for name, winner in best.items() if winner != k]
            shortlist.append(dict(k=k, model_id=f'{key}-K{k}', status='retain_for_stability_only',
                                  support={'best_internal_metrics': qualifying, 'chord_candidate': k == elbow,
                                           'marginal_drop_from_previous_K1_scaled': rows[k-1]['delta_r']},
                                  contrary={'metrics_favor_other_k': contrast, 'negative_silhouette_share': d['silhouette']['negative_share'],
                                            'minimum_cluster_size': d['smallest'], 'centroid_status_sensitive': not all(d['center_matches_member_mean'])},
                                  cluster_sizes=d['sizes'], max_cluster_lt10_share=g['denominator_lt10_mean'],
                                  max_cluster_lt10_n=g['denominator_lt10_sum'], max_cluster_lt10_group_n=g['n'],
                                  raw_profile_mean_spread_by_block=d['raw_profile_mean_spread_by_block'],
                                  stability_tests=TESTS))
        choices[key] = {'route': route, 'period': gate.PERIODS[route], 'candidate_id': m, 'best': best, 'elbow_heuristic': elbow,
                        'shortlist': shortlist, 'criterion_disagreement': len(set(best.values())) > 1,
                        'limits': 'Internal descriptive evidence only. No final K, final pipeline, or natural cluster claim.'}
    return curves, choices


def run(root):
    root = Path(root).resolve()
    access, inputs = get_inputs(root)
    access['negative_tests'] = gate.negative_tests(root)
    s.write(root / OUT / 'execution_readiness.json', access)
    stored = baseline_inputs(root)
    software = {'Python': platform.python_version(), **{p: version(p) for p in
                ['numpy', 'scipy', 'pandas', 'scikit-learn', 'threadpoolctl', 'matplotlib', 'nbformat', 'nbclient']}}
    models, centers, diag, rows, nulls, curves, shortlist = {}, {}, {}, {}, {}, {}, {}
    comparison = {'adjacent_k': [], 'equal_k': [], 'cross_space': [], 'feature_blocks': []}
    b_hash = None
    for route in gate.PERIODS:
        if route == 'A':
            s.require(b_hash is not None and s.sha(root / OUT / FROZEN_B) == b_hash, 'B decision must be frozen before A fitting')
        print(f'Route {route}: {gate.PERIODS[route]}', flush=True)
        for candidate in gate.SUPPLEMENT + gate.PRIMARY:
            ref = f'{route}-{candidate}'
            record = inputs[route, candidate]
            saved = stored[2][f'{ref}-K2']['null']
            rebuilt = baseline.null(record['x'], record['q']['ids'])
            s.require(rebuilt['village_ids'] == saved['village_ids'] and all(np.allclose(rebuilt[f], saved[f], **NUM) for f in
                      ('tss', 'center', 'squared_distances')), f'Reused null: {ref}')
            nulls[ref] = {'source': f'{gate.parent.OUT.as_posix()}/baseline_clustering_diagnostics.json#{ref}-K2',
                          'tss': saved['tss'], 'center': saved['center'], 'n': saved['n'], 'fitted': False}
            for k in gate.SEARCH if candidate in gate.PRIMARY else [2]:
                mid = f'{ref}-K{k}'
                models[mid], centers[mid], diag[mid], rows[mid] = evaluate(mid, route, candidate, k, record, stored, access)
        for family, values in zip(comparison, comparisons(route, rows, diag, inputs)):
            comparison[family].extend(values)
        curve, decision = curves_and_shortlist(route, diag, nulls)
        curves.update(curve)
        shortlist.update(decision)
        if route == 'B':
            result = {'route': 'B', 'period': '2024', 'policy': gate.RULE, 'fixed_before_route_a_fit': True,
                      'inputs': {m: inputs['B', m]['matrix_sha256'] for m in gate.PRIMARY},
                      'model_ids': list(models), 'software': software, 'settings': settings('B', 2),
                      'curves': curve, 'model_metrics': {mid: {key: d[key] for key in ('inertia', 'silhouette', 'ch', 'db', 'sizes', 'undefined_reason')} for mid, d in diag.items()}, 'decision': decision, 'provenance': 'Only 2024 labels, metrics and profiles enter B decision'}
            result['decision_canonical_sha256'] = s.digest(s.prep.audit.clean(result))
            frozen = root / OUT / FROZEN_B
            if frozen.exists():
                s.require(s.read(frozen) == s.prep.audit.clean(result), 'Existing frozen 2024 decision differs on replay')
            else:
                s.write(frozen, result)
            b_hash = s.sha(root / OUT / FROZEN_B)
            print(f'Route B decision frozen: {b_hash}', flush=True)
    s.verify_file(root / OUT / FROZEN_B, b_hash)
    assignment = pd.concat(rows.values(), ignore_index=True)
    s.require(len(models) == 32 and len(assignment) == 14592 and
              not assignment.duplicated(['model_id', 'village_id']).any(), 'Output model/assignment skeleton')
    s.require(sum(m['model_origin'] == 'newly_fitted' for m in models.values()) == 24, 'New fit scope')
    meta = dict(models=models, software=software, unit='4.2', fit_thread_limit=1, fitting_order=list(gate.PERIODS),
                approval_sha256=access['approval_sha256'], assignment_rows=len(assignment),
                assignment_primary_rows=int(assignment.candidate_id.isin(gate.PRIMARY).sum()),
                frozen_route_b_sha256=b_hash)
    payloads = {'k_search_model_registry.json': meta, 'k_search_cluster_centers.json': centers,
                'k_selection_metrics.json': dict(models=diag, nulls=nulls, curves=curves, **comparison),
                'candidate_k_shortlist.json': dict(policy=gate.RULE, pipelines=shortlist, frozen_route_b_sha256=b_hash,
                                                  final_k=None, final_pipeline=None)}
    for name, data in payloads.items():
        s.write(root / OUT / name, data)
    with (root / OUT / 'k_search_cluster_assignments.csv.gz').open('wb') as raw:
        with gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0) as zipped:
            with io.TextIOWrapper(zipped, encoding='utf8', newline='') as stream:
                assignment.to_csv(stream, index=False, lineterminator='\n', float_format='%.17g')
    print('Model assets saved: 32 models, 14592 assignments', flush=True)
    return meta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    run(args.root)


if __name__ == '__main__':
    main()
