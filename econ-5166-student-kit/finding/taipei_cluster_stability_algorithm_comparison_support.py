"""Unit 4.3: run the authorized paired stability and Ward experiments."""

import argparse
import gzip
import hashlib
import io
import platform
from itertools import combinations
from importlib.metadata import version
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import pdist
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_info, threadpool_limits

import taipei_k_selection_cluster_validation_support as unit42
import validate_taipei_stability_execution as gate

s, OUT = gate.s, gate.OUT
NUM = {'rtol': 1e-8, 'atol': 5e-10}
SAMPLE_N, TOTAL = 365, 456
CUTS = {'B': 'B_2024', 'A': 'A_pooled'}
ALGORITHM = {'init1': 'K-means', 'init50': 'K-means', 'fixed': 'K-means', 'refit': 'K-means',
             'ward_full': 'Ward', 'ward_sub': 'Ward'}
BUCKETS = ['1-4', '5-9', '10-19', '20-49', '50-99', '100+']
FROZEN = 'route_b_2024_stability_record.json'
SPECIAL = unit42.baseline.SPECIAL
BLOCKS = unit42.BLOCKS


def fingerprints(path, arrays):
    np.savez_compressed(path, **arrays)
    return {k: {'dtype': str(a.dtype), 'shape': list(a.shape),
                'content_sha256': array_hash(a)}
            for k, a in arrays.items()}


def array_hash(a):
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def gz_csv(file, frame):
    with file.open('wb') as raw, gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as packed:
        with io.TextIOWrapper(packed, encoding='utf8', newline='') as text:
            frame.to_csv(text, index=False, lineterminator='\n', float_format='%.17g')


def refs(root):
    access, loaded, matrix_manifest, matrices = gate.validate(root)
    source = root / gate.previous.OUT
    registry = s.read(source / 'k_search_model_registry.json')['models']
    centers = s.read(source / 'k_search_cluster_centers.json')
    existing = s.read(source / 'k_selection_metrics.json')['models']
    rows = pd.read_csv(source / 'k_search_cluster_assignments.csv.gz', dtype={'village_id': str, 'period': str})
    cols = loaded['catalog']['feature_sets']['A1']
    q_by_period = unit42.baseline.quality_inputs(root, loaded, cols)
    prior_data = loaded['parameters']['parameters']
    picks = {}
    for route in gate.PERIODS:
        for pipe, ks in gate.MODEL_K[route].items():
            for k in ks:
                model = f'{route}-{pipe}-K{k}'
                row = registry[model]
                mat = matrices[row['matrix_key']]
                p = prior_data[row['parameter_id']]
                q = q_by_period[row['period']]
                x = np.ascontiguousarray(mat.to_numpy(float))
                fitted = np.array(centers[model]['space_model'])
                frame = rows[rows.model_id == model].reset_index(drop=True)
                labels = frame.original_label.to_numpy(int)
                original = existing[model]
                evidence, si, member = unit42.metrics(x, labels, k)
                d2 = np.sum((x-fitted[labels])**2, axis=1)
                s.require(row['status']=='verified' and row['effective_k']==k and evidence['effective_k']==k and
                          row['period']==gate.PERIODS[route] and row['parameters']==unit42.settings(route,k) and
                          list(mat.columns)==cols==row['feature_order'] and np.array_equal(q['ids'], frame.village_id) and
                          np.array_equal(q['ids'], mat.index) and q['ids'].tolist()==row['fitting_village_ids'] and
                          mat.shape==(TOTAL,8) and frame.eligible.all() and
                          matrix_manifest[row['matrix_key']]['sha256']==row['matrix_sha256'] and
                          matrix_manifest[row['matrix_key']]['parameter_id']==row['parameter_id'] and
                          np.allclose(fitted, member, **NUM) and np.isclose(d2.sum(),row['inertia'], **NUM) and
                          np.allclose(si,frame.silhouette,**NUM) and evidence['sizes']==original['sizes'] and
                          np.allclose([evidence['silhouette']['mean'],evidence['ch'],evidence['db']],
                                      [original['silhouette']['mean'],original['ch'],original['db']], **NUM),
                          f'Unit 4.2 reference mismatch {model}')
                picks[model] = {'id': model, 'meta': row, 'x': x, 'p': p, 'q': q, 'frame': frame, 'labels': labels,
                                'fitted': fitted, 'metric': original, 'features': cols}
    prior_file = Path('finding/assets/taipei_low_count_proportion_estimation/candidate_prior_parameters.json')
    s.require(prior_file.as_posix() in access['source_hashes'], 'Unit 3.5 prior must be pinned')
    prior = s.read(root/prior_file)
    validate_prior_contract(picks, prior)
    return access, picks


def validate_prior_contract(picks, original):
    """Recover m from the pinned Unit 3.5 parameters, and check the whole-sample formula."""
    source = original['prior_records']
    strengths = original['compatible_m_by_feature']
    for ref in picks.values():
        q = ref['q']
        period, route = (ref['meta'][k] for k in ('period','route'))
        x, n = q['x'], q['n']
        m = np.array([strengths.get(f, original['compatible_m_other_features']) for f in ref['features']])
        p0 = x.sum(axis=0)/n.sum(axis=0)
        for f, center, strength in zip(ref['features'],p0,m):
            pri = source[f'{route}/S0/{period}/{f}/compatible']
            s.require(np.isclose(pri['alpha'],strength*center,**NUM) and np.isclose(pri['beta'],strength*(1-center),**NUM),
                      f'Unit 3.5 original m or center: {f}')
        values = (x + m*p0)/(n+m)
        s.require(np.allclose(values, q['candidates']['compatible'], **NUM) and
                  np.allclose(values, unit42.baseline.inverse(ref['x'], ref['p']), **NUM), 'Whole-sample smoothing reproduction')
        ref['m'], ref['p0'] = m, p0


def make_design(refs):
    samples, designs = {}, {}
    for route in gate.PERIODS:
        seed = gate.DESIGN['seed_policy'][route]
        ids = next(v['q']['ids'] for v in refs.values() if v['meta']['route'] == route)
        samples[route] = {}
        for i in range(1,51):
            key = f'{route}-S{i:02}'
            rng = np.random.Generator(np.random.PCG64(seed['samples_first']+i-1))
            ix = np.sort(rng.choice(TOTAL, SAMPLE_N, replace=False))
            inside = ids[ix].tolist()
            outside = np.delete(ids,ix).tolist()
            samples[route][key] = {'sample_id': key, 'seed': seed['samples_first']+i-1, 'n': len(ix),
                                   'included_village_ids': inside, 'excluded_village_ids': outside,
                                   'row_positions': ix.tolist(), 'sample_sha256': s.digest(inside)}
        for mid, r in refs.items():
            meta = r['meta']
            if meta['route'] != route:
                continue
            k = meta['k']
            for family in ALGORITHM:
                if family == 'refit' and k != 2:
                    continue
                for i in ([0] if family=='ward_full' else range(1,51)):
                    init = family.startswith('init')
                    full = init or family=='ward_full'
                    sample = None if full else f'{route}-S{i:02}'
                    algorithm = ALGORITHM[family]
                    state = None
                    if algorithm == 'K-means':
                        seed_type = 'initialization_first' if init else 'sample_kmeans_first'
                        state = seed[seed_type]+i-1
                    config = (unit42.settings(route,k) | {'random_state': state, 'n_init': 1 if family=='init1' else 50}
                              if algorithm=='K-means' else {'linkage':'ward','metric':'euclidean','optimal_ordering':False,'cut':'merge order'})
                    eid = f'{mid}-{family}-{i:02}'
                    designs[eid] = {'experiment_id': eid, 'candidate_model_id':mid, 'route':route, 'period':meta['period'],
                                    'candidate':meta['candidate_id'], 'k':k, 'family':family, 'replicate':i, 'seed':state,
                                    'sample_id':sample, 'sample_n':TOTAL if full else SAMPLE_N, 'configuration':config,
                                    'sample_sha256':s.digest(ids.tolist()) if full else samples[route][sample]['sample_sha256'],
                                    'reference_id':f'{mid}-ward_full-00' if family=='ward_sub' else mid,
                                    'frozen_matrix_sha256':meta['matrix_sha256'], 'matrix_key':meta['matrix_key'],
                                    'preprocessing': 'sample_refit' if family=='refit' else 'fixed', 'algorithm':algorithm,
                                    'expected_outputs':['labels','centers','cluster sizes','stability metrics','warnings','status'],
                                    'failure_policy':'retain attempt and reason; no seed replacement or forced alignment'}
    return samples, designs


def table_for(left, right, n, m):
    return np.bincount(left*m+right, minlength=n*m).reshape(n,m)


def score_table(tab):
    """ARI and arithmetic-mean normalized mutual information from integer counts."""
    t = np.asarray(tab, float)
    n = t.sum()
    r, c = t.sum(axis=1), t.sum(axis=0)
    kleft, kright = np.count_nonzero(r), np.count_nonzero(c)
    if n < 2 or min(kleft,kright) < 2:
        return {'ari':None,'nmi':None,'n':int(n),'effective_left':kleft,'effective_right':kright,
                'status':'insufficient_common_groups'}
    pairs = lambda v: float((v*(v-1)).sum()/2)
    lr, rr = pairs(r), pairs(c)
    chance = lr*rr/(n*(n-1)/2)
    denom = .5*(lr+rr)-chance
    ari = (pairs(t)-chance)/denom if denom else 1.
    mask = t > 0
    mi = (t[mask]/n * np.log((t*n)[mask]/np.outer(r,c)[mask])).sum()
    ar, ac = r[r>0]/n, c[c>0]/n
    h = -.5*((ar*np.log(ar)).sum()+(ac*np.log(ac)).sum())
    return {'ari':float(ari),'nmi':float(np.clip(mi/h,0,1)), 'n':int(n),'effective_left':kleft,'effective_right':kright,
            'status':'valid'}


def alignment(left, right, k, other_k=None, allow=True):
    other_k = other_k or k
    table = table_for(left,right,k,other_k)
    ls, rs = table.sum(axis=1), table.sum(axis=0)
    valid_left, valid_right = np.flatnonzero(ls), np.flatnonzero(rs)
    rr, cc = linear_sum_assignment(-table[np.ix_(valid_left,valid_right)]) if allow else ([], [])
    pairs = [(int(valid_left[a]),int(valid_right[b])) for a,b in zip(rr,cc) if table[valid_left[a],valid_right[b]]]
    mapping = {b:a for a,b in pairs}
    reverse = {a:b for a,b in pairs}
    group = []
    for a in range(k):
        b = reverse.get(a)
        common = int(table[a,b]) if b is not None else 0
        n2 = int(rs[b]) if b is not None else None
        n1 = int(ls[a])
        group.append(dict(reference_label=a, original_label=b, sampled_reference_n=n1, matched_n=n2, overlap=common,
                          absent_reference=n1==0, jaccard=common/(n1+n2-common) if n1 and n2 else None,
                          precision=common/n2 if n2 else None, recall=common/n1 if n1 and n2 else None))
    matched = int(sum(table[a,b] for a,b in pairs))
    aligned = np.array([mapping.get(int(i),-1) for i in right],dtype=np.int16)
    score = score_table(table)
    return score | {'table':table.tolist(),'map_original_to_reference':mapping,'matched_n':matched,
                    'aligned_agreement':matched/len(left) if allow and len(left) else None,
                    'unmatched_reference':sorted(set(range(k))-set(reverse)),
                    'unmatched_original':sorted(set(range(other_k))-set(mapping)),
                    'absent_reference':np.flatnonzero(ls==0).tolist(),'groups':group,
                    'alignment_objective':'maximize common assigned villages; only positive-overlap pairs are mapped'}, aligned


def prefix_cut(z, k):
    """Replay the first n-K rows. Exact K even when heights are tied."""
    n = len(z)+1
    owner = np.arange(n)
    alive = {i: np.array([i]) for i in range(n)}
    for i, (a,b,_,_) in enumerate(z[:n-k]):
        p = np.concatenate((alive.pop(int(a)),alive.pop(int(b))))
        alive[n+i] = p
        owner[p] = n+i
    label_by_first_leaf = {group:i for i,group in enumerate(dict.fromkeys(owner))}
    return np.array([label_by_first_leaf[g] for g in owner], dtype=np.int16)


def cut_diagnostics(z, k):
    n = len(z)+1
    used, following = z[n-k-1,2], z[n-k,2]
    return {'height_last_included':used, 'height_first_excluded':following,
            'tie_at_cut':bool(np.isclose(used,following,rtol=0,atol=1e-12)),
            'equal_or_near_adjacent_heights':int((np.diff(z[:,2])<=1e-12).sum())}


def refit_preparation(ref, ix):
    q = ref['q']
    x, n, m = q['x'][ix], q['n'][ix], ref['m']
    p0 = x.sum(axis=0)/n.sum(axis=0)
    alpha, beta = m*p0, m*(1-p0)
    smooth = (x+alpha)/(n+m)
    for indices in ([0,1,2],[5,6,7]):
        s.require((n[:,indices]==n[:,indices[:1]]).all() and
                  (smooth[:,indices].sum(axis=1)<=1+NUM['atol']).all(), 'Subsample block compatibility')
    scale = StandardScaler().fit(smooth)
    unweighted = scale.transform(smooth)
    p = {'centers':scale.mean_.tolist(),'scales':scale.scale_.tolist(),
         'root_weights':ref['p']['root_weights'],'weights':ref['p']['weights'], 'm':m.tolist(),'p0':p0.tolist(),
         'alpha':alpha.tolist(),'beta':beta.tolist(),'n_samples_fit':int(scale.n_samples_seen_),
         'numerator_sum':x.sum(axis=0).tolist(),'denominator_sum':n.sum(axis=0).tolist(),
         'p0_difference_vs_frozen':(p0-ref['p0']).tolist(),
         'center_difference_vs_frozen':(scale.mean_-ref['p']['centers']).tolist(),
         'scale_difference_vs_frozen':(scale.scale_-ref['p']['scales']).tolist()}
    return np.ascontiguousarray(unweighted*p['root_weights']), unweighted, smooth, p


def model_fit(e, x, z=None):
    if e['algorithm'] == 'Ward':
        local = prefix_cut(z, e['k'])
        c, sizes, part = unit42.partition(x,local,e['k'])
        return local, c, part['wss'], None, [], cut_diagnostics(z,e['k'])
    with warnings.catch_warnings(record=True) as events:
        warnings.simplefilter('always')
        fit = KMeans(**{k:v for k,v in e['configuration'].items() if k!='sample_weight'}).fit(x, sample_weight=None)
    return (fit.labels_.astype(np.int16), fit.cluster_centers_, float(fit.inertia_), int(fit.n_iter_),
            [{'category':w.category.__name__, 'message':str(w.message)} for w in events], None)


def profiles(ref, ix, labels, aligned, centers, p, smooth, direct_compare=True, comparison_profiles=None):
    q = ref['q']
    inv = unit42.baseline.inverse(centers,p)
    reference = comparison_profiles or ref['metric']['profiles']
    exp = []
    for g in np.unique(labels):
        true_pos = labels==g
        original = ix[true_pos]
        mapped = int(aligned[true_pos][0]) if len(aligned) else -1
        count, total = q['x'][original].sum(axis=0), q['n'][original].sum(axis=0)
        raw = q['raw'][original].mean(axis=0)
        nearest_profile = reference.get(str(mapped))
        exp.append({'original_label':g,'reference_label':mapped,'n':len(original),
                    'raw_mean':raw.tolist(),'weighted_raw':(count/total).tolist(),'smoothed_mean':smooth[true_pos].mean(axis=0).tolist(),
                    'inverse_fitted_center':inv[g].tolist(),'model_center':centers[g].tolist(),
                    'descending_raw_feature_order':np.argsort(-raw,kind='stable').tolist(),
                    'raw_difference_vs_full_ref':(raw-nearest_profile['raw_mean']).tolist() if nearest_profile else None,
                    'model_center_difference_vs_full_ref':(centers[g]-nearest_profile['fit_center_model']).tolist()
                    if nearest_profile and direct_compare else None})
    return exp


def block_evidence(x, y):
    _, _, full = unit42.partition(x,y,2)
    decomposition = {}
    for name, columns in BLOCKS.items():
        _, _, block = unit42.partition(x[:,columns],y,2)
        decomposition[name] = block | {'share_of_full_bss':block['bss']/full['bss'] if full['bss'] else None}
    s.require(all(np.isclose(sum(d[key] for d in decomposition.values()),full[key],**NUM)
                  for key in ('tss','wss','bss')), 'Block sums')
    return decomposition


def one_experiment(e, ref, ix, x, y_ref, p, smooth, xb, z=None, comparison_profiles=None):
    k = e['k']
    y, c, objective, iters, warns, cut = model_fit(e,x,z)
    counts = np.bincount(y,minlength=k)
    duplicate = bool((pdist(c)<NUM['atol']).any())
    effective = int((counts>0).sum())
    status = 'degenerate' if effective<k or duplicate else 'iteration_limit' if iters==300 else 'valid'
    cmp, mapped = alignment(y_ref,y,k,allow=status!='degenerate')
    obs = {'status':status, 'effective_k':effective,'objective':objective,'iterations':iters,'warnings':warns,
           'sizes':counts.tolist(),'compare':cmp,'cut':cut,'duplicate_centers':duplicate,'centers':c.tolist(),
           'actual_matrix_sha256':s.prep.matrix_digest(ref['q']['ids'][ix],ref['features'],x),
           'profile':None,'blocks':None}
    if not e['family'].startswith('init'):
        obs['profile'] = profiles(ref,ix,y,mapped,c,p,smooth,direct_compare=e['preprocessing']=='fixed',
                                  comparison_profiles=comparison_profiles)
        if k==2 and status!='degenerate':
            obs['blocks'] = block_evidence(xb,y)
    return obs, y, mapped


def run_route(route, refs, samples, designs):
    ids = next(r['q']['ids'] for r in refs.values() if r['meta']['route']==route)
    records, vectors, mapped, trees, refit, ward = {}, {}, {}, {}, {}, {}
    route_refs = {mid:r for mid,r in refs.items() if r['meta']['route']==route}
    prep_cache = {}
    all_ix = np.arange(TOTAL)
    for eid,e in designs.items():
        if e['route']!=route:
            continue
        mid, family, sample = e['candidate_model_id'],e['family'],e['sample_id']
        r = route_refs[mid]
        ix = all_ix if sample is None else np.asarray(samples[route][sample]['row_positions'])
        x, p, smooth = r['x'][ix], r['p'], r['q']['candidates']['compatible'][ix]
        common_key = f'{route}-M03-K2'
        xb = route_refs[common_key]['x'][ix]
        y_ref = r['labels'][ix]
        z = None
        prof_ref = None
        try:
            if family=='refit':
                if sample not in prep_cache:
                    _, xb, smooth, p = refit_preparation(route_refs[common_key],ix)
                    prep_cache[sample] = (xb,smooth,p)
                xb,smooth,base_p = prep_cache[sample]
                p = base_p | {'root_weights':r['p']['root_weights'],'weights':r['p']['weights']}
                x = np.ascontiguousarray(xb*p['root_weights'])
                refit[eid] = p | {'sample_sha256':e['sample_sha256'], 'feature_order':r['features']}
            if e['algorithm']=='Ward':
                tree_key = f"{route}-{e['candidate']}-{sample or 'full'}"
                if tree_key not in trees:
                    trees[tree_key] = linkage(x,method='ward',metric='euclidean',optimal_ordering=False)
                z = trees[tree_key]
                if family=='ward_sub':
                    y_ref = vectors[e['reference_id']][ix]
                    prof_ref = {str(g['original_label']):g | {'fit_center_model':g['model_center']}
                                for g in records[e['reference_id']]['profile']}
            value, y, m = one_experiment(e,r,ix,x,y_ref,p,smooth,xb,z,prof_ref)
            if family=='ward_full' and value['status']!='degenerate':
                # Full Ward is later the Ward reference. This comparison remains Ward vs K-means.
                evidence, si, c = unit42.metrics(x,y,e['k'])
                values = {}
                for g in range(e['k']):
                    at = y==g
                    n = r['q']['n'][at].min(axis=1)
                    values[g] = {'silhouette':unit42.silhouette_summary(si[at]),
                                 'minimum_denominator':unit42.distribution(n),
                                 'less_than_5':int((n<5).sum()),'less_than_10':int((n<10).sum()),
                                 'wilson_max_width':unit42.distribution(r['q']['wilson'][at].max(axis=1))}
                dist = np.linalg.norm(x[:,None]-c,axis=2)
                sorted_d = np.sort(dist,axis=1)
                ward[eid] = {'input_village_order':ids.tolist(),'feature_order':r['features'],'linkage_key':tree_key,
                             'matrix_key':e['matrix_key'],'matrix_sha256':e['frozen_matrix_sha256'],'k':e['k'],
                             'effective_k':value['effective_k'],'centers':c.tolist(),'metric':evidence,'groups':values,
                             'silhouette':si.tolist(),'descriptive_margin':(sorted_d[:,1]-sorted_d[:,0]).tolist(),
                             'wss_kmeans':r['metric']['wss'],'kmeans_metrics':{key:r['metric'][key] for key in
                                                  ['silhouette','ch','db','wss','partition_share','sizes']},
                             'cut':value['cut'],'status':value['status'],'kmeans_agreement':value['compare']}
            vectors[eid] = np.full(TOTAL,-1,dtype=np.int16)
            vectors[eid][ix] = y
            mapped[eid] = np.full(TOTAL,-1,dtype=np.int16)
            mapped[eid][ix] = m
        except (ValueError, FloatingPointError, np.linalg.LinAlgError, KeyError) as exc:
            value = {'status':'failed','reason':f'{type(exc).__name__}: {exc}','compare':None}
            vectors[eid]=np.full(TOTAL,-1,dtype=np.int16)
            mapped[eid]=np.full(TOTAL,-1,dtype=np.int16)
        records[eid] = value
    return dict(records=records, vectors=vectors, mapped=mapped, trees=trees, refit=refit, ward=ward, refs=route_refs)


def run(root):
    from taipei_cluster_stability_algorithm_comparison_summary import route_results

    root = Path(root).resolve()
    out = root/OUT
    access, references = refs(root)
    access['negative_tests'] = gate.negative(root)
    gate.write_once(out/'execution_readiness.json',access)
    samples, designs = make_design(references)
    software = {'Python':platform.python_version()} | {pkg: version(pkg) for pkg in
                ('numpy','scipy','pandas','scikit-learn','threadpoolctl','matplotlib','nbformat','nbclient')}
    with threadpool_limits(limits=1):
        backends = [{key:t[key] for key in ('user_api','internal_api','num_threads','prefix','version') if key in t}
                    for t in threadpool_info()]
        plan = {'experiments':designs,'design':gate.DESIGN,'software':software,'threadpools':backends,
                'gate_sha256':s.sha(out/'execution_readiness.json'),'families_expected':gate.FAMILIES,
                'before_fit':True, 'reference_models':{mid:r['meta'] for mid,r in references.items()}}
        gate.write_once(out/'stability_experiment_plan.json',plan)
        gate.write_once(out/'subsampling_registry.json',{'routes':samples,'contract':gate.DESIGN['sampling']})
        combined = {}
        b_file = out/FROZEN
        for route in gate.PERIODS:
            if route=='A':
                s.verify_file(b_file,b_hash)
            print('Starting Route',route,gate.PERIODS[route],flush=True)
            result = run_route(route,references,samples,designs)
            route_plan = {eid:e for eid,e in designs.items() if e['route']==route}
            combined[route] = route_results(out/CUTS[route], route_plan, samples[route], result)
            if route=='B':
                frozen = {'route':'B','period':'2024','prior_decision_canonical_sha256':gate.B_PARENT_CANONICAL,
                          'source_matrix_sha256':{mid:r['meta']['matrix_sha256'] for mid,r in result['refs'].items()},
                          'fixed_before_route_a_fit':True,'limitations':['within-route only','descriptive intervals','no natural-group test'],
                          'route_results':combined[route]}
                frozen['canonical_sha256'] = s.digest(s.prep.audit.clean(frozen))
                gate.write_once(b_file,frozen)
                b_hash = s.sha(b_file)
                print('Route B frozen before A:',b_hash,flush=True)
        s.verify_file(b_file,b_hash)
    all_models = {}
    for route in gate.PERIODS:
        records = s.read(out/CUTS[route]/'experiment_states.json')
        all_models.update({eid:e | records[eid] for eid,e in designs.items() if eid in records})
    s.write(out/'stability_experiment_registry.json',{'plan':'stability_experiment_plan.json','experiments':all_models})
    counts = {f:{'expected':n,'success':0,'failed':0,'review':0} for f,n in gate.FAMILIES.items()}
    for e in all_models.values():
        counts[e['family']]['success' if e['status']=='valid' else 'failed' if e['status']=='failed' else 'review']+=1
    summary = {'routes':combined,'counts':counts,'frozen_b_file_sha256':b_hash,
               'frozen_b_canonical_sha256':s.read(b_file)['canonical_sha256'],'software':software,
               'final_k':None,'final_pipeline':None}
    s.write(out/'stability_summary_tables.json',summary)
    s.write(out/'candidate_stability_recommendations.json',{'route_b_sha256':b_hash,'recommendations':{
            mid: d for route in combined.values() for mid,d in route['recommendations'].items()},'final_model':None})
    print(counts,flush=True)
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    run(args.root)
