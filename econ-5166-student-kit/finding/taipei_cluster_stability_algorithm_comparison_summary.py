"""Summarize paired Unit 4.3 experiments and write portable evidence."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

import taipei_cluster_stability_algorithm_comparison_support as u

s = u.s
SUB = ('fixed','refit','ward_sub')


def dist(values):
    return u.unit42.distribution([x for x in values if x is not None])


def rho(x,y):
    good = np.isfinite(x)&np.isfinite(y)
    a,b = np.asarray(x)[good],np.asarray(y)[good]
    if len(a)<3 or a.std()==0 or b.std()==0:
        return {'pearson':None,'spearman':None,'n':len(a)}
    return {'pearson':np.corrcoef(a,b)[0,1], 'spearman':np.corrcoef(rankdata(a),rankdata(b))[0,1],'n':len(a)}


def label_data(e, r, result, ix, y_ref):
    y = result['vectors'][e['experiment_id']][ix]
    mapped = result['mapped'][e['experiment_id']][ix]
    quality = r['q']
    ref_width = quality['wilson'][ix].max(axis=1)
    n = quality['n'][ix].min(axis=1)
    return pd.DataFrame({'experiment_id':e['experiment_id'],'reference_id':e['reference_id'],'village_id':quality['ids'][ix],
                         'sample_id':e['sample_id'],'original_label':y,'reference_label':y_ref,'aligned_label':mapped,
                         'in_valid_alignment':mapped>=0,'agrees_with_reference':(mapped>=0)&(mapped==y_ref),
                         'minimum_denominator':n,'max_wilson_width':ref_width,
                         'observed_accidents':quality['accidents'][ix]})


def comparison_results(eligible, result, rows):
    pairs = []
    vectors = result['vectors']
    status = result['records']
    for ea,eb in combinations(eligible,2):
        a,b = ea['experiment_id'],eb['experiment_id']
        x,y = vectors[a],vectors[b]
        same_members = (x>=0)&(y>=0)
        score = u.score_table(u.table_for(x[same_members],y[same_members],ea['k'],eb['k']))
        if any(status[e]['status']!='valid' for e in (a,b)):
            score.update(ari=None,nmi=None,status='invalid_fit_or_iteration_limit')
        entry = {'first_id':a,'second_id':b}
        pairs.append(entry | score)
        rows.append(entry | score | {'family':ea['family'],'reference_model':ea['candidate_model_id']})
    return {'total_pairs':len(pairs),'valid_pairs':sum(e['status']=='valid' for e in pairs),
            **{key:dist(v[key] for v in pairs) for key in ('ari','nmi','n')},
            'dependence':'overlapping runs are not independent observations'}


def group_summary(evidence, reference_labels, q, k):
    out = {}
    for g in range(k):
        items = [v['compare']['groups'][g] for v in evidence if v['compare']]
        n = q['n'][reference_labels==g].min(axis=1)
        out[str(g)] = {key:dist(row[key] for row in items) for key in
                       ('jaccard','precision','recall','sampled_reference_n','matched_n')}
        out[str(g)] |= {'reference_n':len(n),'reference_lt10_share':float((n<10).mean()) if len(n) else None,
                        'absent_in_sample':sum(row['absent_reference'] for row in items),
                        'unmatched_or_failed':sum(row['matched_n'] is None for row in items)+len(evidence)-len(items),
                        'jaccard_lt_05':sum(row['jaccard'] is not None and row['jaccard']<.5 for row in items),
                        'jaccard_lt_075':sum(row['jaccard'] is not None and row['jaccard']<.75 for row in items)}
    return out


def village_summary(mid,family, experiments, ref, result, samples, ward_eid):
    q = ref['q']
    y_ref = result['vectors'][ward_eid] if family=='ward_sub' else ref['labels']
    view = result['ward'].get(ward_eid)
    silhouette = np.array(view['silhouette']) if family=='ward_sub' and view else ref['frame'].silhouette.to_numpy()
    margin = np.array(view['descriptive_margin']) if family=='ward_sub' and view else ref['frame'].absolute_margin.to_numpy()
    included, aligned, agrees, unusable = np.zeros((4,u.TOTAL), dtype=int)
    for e in experiments:
        ix = samples[e['sample_id']]['row_positions']
        z = result['mapped'][e['experiment_id']]
        included[ix] += 1
        if result['records'][e['experiment_id']]['status']=='valid':
            aligned += z>=0
            agrees += (z>=0)&(z==y_ref)
        else:
            unusable[ix] += 1
    f = pd.DataFrame({'candidate_model_id':mid,'family':family,'village_id':q['ids'],'village':q['village'],
                      'reference_label':y_ref,'included':included,'valid_aligned':aligned,'reference_agreements':agrees,
                      'failed_or_degenerate_draws':unusable,'valid_but_unmatched':included-aligned-unusable,
                      'reference_silhouette':silhouette,'reference_absolute_margin':margin,
                      'minimum_denominator':q['n'].min(axis=1),'wilson_max_width':q['wilson'].max(axis=1)})
    for j, name in enumerate(ref['features']):
        f[f'n_{name}'] = q['n'][:,j]
    f['stability'] = np.divide(agrees,included,out=np.full(u.TOTAL,np.nan),where=included>0)
    f['stability_on_valid'] = np.divide(agrees,aligned,out=np.full(u.TOTAL,np.nan),where=aligned>0)
    groups = pd.cut(f.minimum_denominator,[0,4,9,19,49,99,np.inf],labels=u.BUCKETS)
    strata = {}
    for group in u.BUCKETS:
        part = f[groups==group]
        strata[group] = {key:dist(part[key]) for key in ['stability','stability_on_valid','reference_silhouette','reference_absolute_margin',
                                                        'wilson_max_width','included','valid_aligned']} | {'n_villages':len(part)}
    correlations = {key:rho(f[key],f.stability) for key in
                    ('minimum_denominator','wilson_max_width','reference_silhouette','reference_absolute_margin')}
    overall = dist(f.stability)
    return f, {'overall':overall,'inclusions':dist(f.included),'valid_aligned':dist(f.valid_aligned),'by_minimum_denominator':strata,
               'correlation_to_stability':correlations,'special_villages':f[f.village_id.isin(u.SPECIAL)].to_dict('records'),
               'unmatched_total':int((f.included-f.valid_aligned).sum()),
               'ward_margin_label':'descriptive distance to member means' if family=='ward_sub' else None}


def coassign(experiments, ref, result):
    order = np.lexsort((ref['q']['ids'],ref['labels']))
    ids = ref['q']['ids'][order].astype('U10')
    y = ref['labels'][order]
    together = np.zeros((u.TOTAL,u.TOTAL),dtype='<u2')
    co = np.zeros_like(together)
    for e in experiments:
        eid = e['experiment_id']
        if result['records'][eid]['status']!='valid':
            continue
        z = result['vectors'][eid][order]
        keep = z>=0
        together += keep[:,None]&keep[None,:]
        co += (z[:,None]==z[None,:])&keep[:,None]&keep[None,:]
    z = np.divide(co,together,out=np.full(together.shape,np.nan,dtype='<f4'),where=together>0)
    eye = ~np.eye(u.TOTAL,dtype=bool)
    s.require(np.array_equal(together,together.T) and np.array_equal(co,co.T) and (co<=together).all() and
              np.array_equal(np.diag(co),np.diag(together)), 'Co-assignment count invariant')
    groups = np.unique(y)
    pairs = {}
    own_boundary = []
    for g in groups:
        at = y==g
        for h in groups:
            if h>=g:
                mask = (at[:,None]&(y==h)[None,:])&eye
                pairs[f'{g}:{h}'] = float(np.nanmean(z[mask])) if mask.any() else None
        if at.sum()>1:
            for idx in np.flatnonzero(at):
                own = float(np.nanmean(z[idx,at & (np.arange(u.TOTAL)!=idx)]))
                target = max(float(np.nanmean(z[idx,y==other])) for other in groups if other!=g)
                own_boundary.append({'village_id':str(ids[idx]),'reference_label':int(g),'own_group_rate':own,
                                     'highest_other_group_rate':target,'difference':own-target})
    return {'ids':ids,'reference_labels':y.astype('<i2'),'joint_valid_n':together,'assigned_together_n':co,'rate':z}, {
        'overall_same_reference_pair':float(np.nanmean(z[(y[:,None]==y[None,:])&eye])),
        'overall_different_reference_pair':float(np.nanmean(z[y[:,None]!=y[None,:]])),
        'pairs_by_reference_group':pairs,'joint_inclusion_off_diagonal':dist(together[eye]),
        'display_order':'ascending fixed reference label, then ten-digit village_id',
        'boundary_lowest_own_minus_other':sorted(own_boundary,key=lambda item:item['difference'])[:10]}


def summarize_profiles(evidence, k, ref_profiles, compare_model_space=True):
    values = defaultdict(list)
    pairs = defaultdict(list)
    rank_changes = defaultdict(list)
    keys = ['raw_mean','weighted_raw','smoothed_mean','inverse_fitted_center']
    if compare_model_space:
        keys.append('model_center')
    for item in evidence:
        if item['status']!='valid' or not item['profile']:
            continue
        profiles = {p['reference_label']:p for p in item['profile'] if p['reference_label']>=0}
        for g,p in profiles.items():
            for key in keys:
                values[g,key].append(p[key])
            if str(g) in ref_profiles:
                expected = np.argsort(-np.array(ref_profiles[str(g)]['raw_mean']),kind='stable')
                rank_changes[g].append(float(rho(np.argsort(expected),np.argsort(p['descending_raw_feature_order']))['spearman']))
        for g,h in combinations(sorted(profiles),2):
            pairs[g,h].append(np.array(profiles[h]['raw_mean'])-profiles[g]['raw_mean'])
    outs = {}
    for g in range(k):
        entry = {}
        for key in keys:
            ar = np.asarray(values[g,key])
            if len(ar):
                entry[key] = [dist(ar[:,i]) for i in range(ar.shape[1])]
        entry['raw_feature_rank_spearman'] = dist(rank_changes[g])
        outs[str(g)] = entry
    directions = []
    for (g,h), differences in pairs.items():
        ds = np.asarray(differences)
        baseline = np.array(ref_profiles[str(h)]['raw_mean'])-ref_profiles[str(g)]['raw_mean']
        directions.append({'reference_label_pair':[g,h],'overall_direction_reference':np.sign(baseline).tolist(),
                           'opposite_sign_share':(np.sign(ds)!=np.sign(baseline)).mean(axis=0).tolist(),
                           'raw_difference_h_minus_g':[dist(ds[:,i]) for i in range(ds.shape[1])]})
    return {'groups':outs,'pair_raw_directions':directions, 'common_proportion_scale':True,
            'model_centers_compared_on_fixed_space_only':compare_model_space}


def block_summary(entries):
    valid = [e['blocks'] for e in entries if e.get('blocks') and e['status']=='valid']
    return {block:{k:dist(z[block][k] for z in valid) for k in ('tss','wss','bss','partition_share','share_of_full_bss')}
            for block in u.BLOCKS} if valid else None


def summarize_family(experiments, evidence, r, reference_labels, ref_profiles, result, pair_rows):
    k = r['meta']['k']
    compare = [row['compare'] for row in evidence if row['compare'] and row['status']=='valid']
    obj = [value['objective'] for value in evidence if 'objective' in value]
    fn = experiments[0]['family']
    by_group = group_summary(evidence,reference_labels,r['q'],k)
    center_paired_shift = defaultdict(list)
    for entry in evidence:
        if entry['status']=='valid' and fn.startswith('init'):
            f = np.array(entry['centers'])
            for original, g in entry['compare']['map_original_to_reference'].items():
                center_paired_shift[str(g)].append(np.linalg.norm(f[original]-r['fitted'][g]))
    init_only = fn.startswith('init')
    ratio = [float(z/r['meta']['inertia']-1) for z in obj] if init_only else []
    return {
        'attempts':len(evidence),'valid':len(compare),'failures':sum(z['status']=='failed' for z in evidence),
        'review':sum(z['status'] not in ('valid','failed') for z in evidence),
        'warnings':sum(bool(z.get('warnings')) for z in evidence),'objective':dist(obj),
        'relative_objective_vs_reference':dist(ratio),
        'better_than_reference':sum(z<-1e-10 for z in ratio),
        'exact_partition_n':sum(z['aligned_agreement']==1 for z in compare),
        'smallest_group':dist(min(z['sizes']) for z in evidence if 'sizes' in z),
        'center_l2_vs_reference_by_group':{k:dist(v) for k,v in center_paired_shift.items()},
        'reference':{key:dist(z[key] for z in compare) for key in ('ari','nmi','aligned_agreement')},
        'pairwise':comparison_results(experiments,result,pair_rows) if len(experiments)>1 else None,
        'groups':by_group,
        'profiles':summarize_profiles(evidence,k,ref_profiles,fn!='refit') if fn in SUB else None,
        'blocks':block_summary(evidence) if k==2 else None,
    }


def paired(mid, experiments, result, ward_mapping, rows):
    sub = {family:{e['sample_id']:e for e in experiments.get(family,[])} for family in SUB}
    reference = result['refs'][mid]
    records,vectors = result['records'],result['vectors']
    k = reference['meta']['k']
    differences = []
    for family in ('ward_sub','refit'):
        comparisons = []
        for sample,e in sub[family].items():
            fe = sub['fixed'][sample]
            a,b = fe['experiment_id'],e['experiment_id']
            ra,rb = records[a],records[b]
            y,z = vectors[a],vectors[b]
            ok = (y>=0)&(z>=0)
            if ra['status']!='valid' or rb['status']!='valid':
                comparisons.append({'sample_id':sample,'status':'unavailable','mode':family})
                continue
            direct,mapped = u.alignment(y[ok],z[ok],k)
            cd = []
            for g in range(k):
                if family=='refit':
                    other = g
                else:
                    other = next((label for label, km in ward_mapping.items() if km==g),None)
                l = ra['compare']['groups'][g]['jaccard']
                h = rb['compare']['groups'][other]['jaccard'] if other is not None else None
                cd.append(h-l if h is not None and l is not None else None)
            selected = np.isin(reference['q']['ids'][ok],u.SPECIAL)
            at = np.flatnonzero(ok)
            low = [{'village_id':vid,'fixed_original_label':yl,'other_original_label':zr,
                    'other_aligned_to_fixed':m,'fixed_aligned_to_own_reference':result['mapped'][a][pos],
                    'other_aligned_to_own_reference':result['mapped'][b][pos],
                    'min_denom':int(reference['q']['n'][pos].min())}
                   for vid,yl,zr,m,pos in zip(reference['q']['ids'][ok][selected], y[ok][selected],z[ok][selected],mapped[selected],at[selected])]
            comparisons.append({'sample_id':sample,'status':'valid','other_minus_fixed_ari':
                                 rb['compare']['ari']-ra['compare']['ari'],'mode':family,
                                 'other_minus_fixed_nmi':rb['compare']['nmi']-ra['compare']['nmi'],
                                 'paired_jaccard_differences':cd,'direct':direct,'low_count_examples':low,
                                 'fixed_sizes':ra['sizes'],'other_sizes':rb['sizes']})
        rows.extend({'model_id':mid,**v} for v in comparisons)
        good = [v for v in comparisons if v['status']=='valid']
        if good:
            differences.append((family,{'valid_pairs':len(good),'attempted_pairs':len(comparisons),
                                       **{key:dist(z[key] for z in good) for key in ('other_minus_fixed_ari','other_minus_fixed_nmi')},
                                       'direct':{key:dist(z['direct'][key] for z in good) for key in ('ari','nmi','aligned_agreement')},
                                       'per_group_jaccard_difference':{str(g):dist(v['paired_jaccard_differences'][g] for v in good)
                                                                       for g in range(k)}}))
    return dict(differences)


def recommend(mid, row):
    km = row['families']['fixed']
    ward = row['families']['ward_sub']
    starts = row['families']['init50']
    ar = km['reference']['ari'].get('median')
    aj = row['ward_agreement']['ari'] if row['ward_agreement'] else None
    weakest = min((grp['jaccard'].get('median',1) for grp in km['groups'].values()),default=1)
    b = km['blocks']
    location = b['Location']['share_of_full_bss'].get('median') if b else None
    k = row['k']
    if ar is None:
        label = ['缺乏明確支持的候選']
    elif k>=6:
        label = ['高解析度壓力測試']
    elif k==2 and ar>=.8 and weakest>=.7:
        label = ['優先進入群組解讀']
    else:
        label = ['必要比較候選']
    if ar is not None and ar<.65:
        label.append('穩定性不足候選')
    if aj is not None and aj<.5:
        label.append('演算法敏感候選')
    if location is not None and location>.5:
        label.append('研究面向偏重候選')
    return {'model_id':mid,'evidence':{'reference_silhouette':row['internal']['silhouette']['mean'],
                                     'init50_ari':starts['reference']['ari'],'fixed_ari':km['reference']['ari'],
                                     'ward_own_ari':ward['reference']['ari'],'full_ward_vs_kmeans_ari':aj,
                                     'weakest_group_jaccard_median':weakest,
                                     'village_stability':row['village']['fixed']['overall'],
                                     'low_denominator_strata':{k:v['stability'] for k,v in
                                         row['village']['fixed']['by_minimum_denominator'].items()},
                                     'minimum_size':row['internal']['smallest'],
                                     'location_bss_share_median':location},
            'category':label,
            'support':'Use own-reference initialization and sampled ARI and representative raw/smoothed profiles as descriptive evidence.',
            'contradiction':'Review weak separation, the minimum group Jaccard, lower-tail subsample ARI, Ward partition agreement and block concentration.',
            'interpretation_goal':'Inspect accident profile separation and ambiguous villages without treating stable partitions as natural discrete types.',
            'followup':'Inspect junction dominance and broader contrasts for K=2, or small-cluster risks and profiles for larger K.',
            'final_k_or_pipeline':False,'descriptive_labels_only':True}


def route_results(out, designs, samples, result):
    out.mkdir(parents=True,exist_ok=True)
    records, refs = result['records'],result['refs']
    experiments = defaultdict(lambda:defaultdict(list))
    pair_rows, paired_rows, assignment_rows, villages, init, subs = [], [], [], [], [], []
    models, arrays, cluster = {}, {}, {}
    nwr = result['ward']
    all_ix = np.arange(u.TOTAL)
    for eid,e in designs.items():
        mid = e['candidate_model_id']
        experiments[mid][e['family']].append(e)
        r, value = refs[mid],records[eid]
        ix = np.asarray(samples[e['sample_id']]['row_positions']) if e['sample_id'] else all_ix
        reference = result['vectors'][e['reference_id']][ix] if e['family']=='ward_sub' else r['labels'][ix]
        assignment_rows.append(label_data(e,r,result,ix,reference))
        head = {field:e[field] for field in ('experiment_id','candidate_model_id','route','period','candidate','k','family',
                                             'replicate','seed','sample_id','sample_n','algorithm','preprocessing')}
        cmp = value.get('compare') or {}
        summary = head | {key:value.get(key) for key in ('status','effective_k','objective','iterations','reason')}
        summary |= {key:cmp.get(key) for key in ('ari','nmi','aligned_agreement')}
        summary['sizes'] = '/'.join(map(str,value.get('sizes',[])))
        summary['warning_count'] = len(value.get('warnings',[]))
        (init if e['family'].startswith('init') else subs).append(summary)
    for mid, families in experiments.items():
        r = refs[mid]
        ward_eid = mid+'-ward_full-00'
        v_full = records[ward_eid]
        y_ward = result['vectors'][ward_eid]
        ward_fit = nwr.get(ward_eid)
        ward_profiles = {str(p['original_label']):p | {'fit_center_model':p['model_center']} for p in (v_full.get('profile') or [])}
        model_summary, village = {}, {}
        for family, entries in families.items():
            evidence = [records[e['experiment_id']] for e in entries]
            r_y = y_ward if family=='ward_sub' else r['labels']
            r_p = ward_profiles if family=='ward_sub' else r['metric']['profiles']
            model_summary[family] = summarize_family(entries,evidence,r,r_y,r_p,result,pair_rows)
            if family in SUB:
                vf, vs = village_summary(mid,family,entries,r,result,samples,ward_eid)
                villages.append(vf)
                village[family] = vs
        co, cs = coassign(families['fixed'],r,result)
        co_key = mid.replace('-','_')
        arrays.update({co_key+'__'+k:v for k,v in co.items()})
        ward_mapping = (v_full.get('compare') or {}).get('map_original_to_reference',{})
        pair = paired(mid,families,result,ward_mapping,paired_rows)
        p0_est = [result['refit'][e['experiment_id']] for e in families.get('refit',[]) if e['experiment_id'] in result['refit']]
        models[mid] = {'k':r['meta']['k'],'candidate':r['meta']['candidate_id'],'route':r['meta']['route'],'period':r['meta']['period'],
                       'features':r['features'],'internal':{k:r['metric'][k] for k in ('silhouette','ch','db','smallest','sizes','wss','partition_share')},
                       'families':model_summary,'village':village,'paired':pair,'co_assignment':cs,
                       'ward_agreement':v_full.get('compare'),'ward_internal':ward_fit['metric'] if ward_fit else None,
                       'ward_full_profiles':v_full.get('profile'),
                       'refit_parameter_delta':{key:[dist(p[key][i] for p in p0_est) for i in range(8)] for key in
                            ('p0_difference_vs_frozen','center_difference_vs_frozen','scale_difference_vs_frozen')} if p0_est else None}
        cluster[mid] = {family:val['groups'] for family,val in model_summary.items()}
    u.gz_csv(out/'initialization_stability_results.csv.gz',pd.DataFrame(init))
    u.gz_csv(out/'subsampling_stability_results.csv.gz',pd.DataFrame(subs))
    u.gz_csv(out/'stability_cluster_assignments.csv.gz',pd.concat(assignment_rows,ignore_index=True))
    u.gz_csv(out/'pairwise_stability.csv.gz',pd.DataFrame(pair_rows))
    pd.concat(villages,ignore_index=True).to_csv(out/'village_level_stability.csv',index=False,encoding='utf8',
                                                lineterminator='\n',float_format='%.17g')
    co_meta = u.fingerprints(out/'coassignment_matrices.npz',arrays)
    z_meta = u.fingerprints(out/'ward_linkage_matrices.npz',{k:np.asarray(a,dtype='<f8') for k,a in result['trees'].items()})
    manifest = {'coassignment_matrices.npz':co_meta,'ward_linkage_matrices.npz':z_meta,
                'content_contract':'shape/dtype listed. C-contiguous little-endian numeric and U10 village IDs; SHA-256 covers array content.'}
    payload = {
        'array_manifest.json':manifest,'cluster_level_stability.json':cluster,'ward_model_registry.json':nwr,
        'algorithm_comparison_metrics.json':{'models':{mid:{k:v[k] for k in ('internal','ward_internal','ward_agreement','paired')}
                                                      for mid,v in models.items()}, 'paired_replicates':paired_rows},
        'experiment_states.json':{eid:{k:v[k] for k in ('status','effective_k','actual_matrix_sha256','warnings','reason') if k in v}
                                  for eid,v in records.items()},
        'experiment_diagnostics.json':records,'refitted_preprocessing.json':result['refit'],
    }
    for file,value in payload.items():
        s.write(out/file,value)
    return {'models':models,'recommendations':{mid:recommend(mid,v) for mid,v in models.items()},
            'artifacts':{p.name:{'sha256':s.sha(p),'bytes':p.stat().st_size} for p in sorted(out.iterdir()) if p.is_file()}}
