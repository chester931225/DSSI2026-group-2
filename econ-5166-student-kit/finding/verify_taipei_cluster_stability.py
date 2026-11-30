"""Reconstruct Unit 4.3 numeric outputs independently and rerun prespecified fits."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
from threadpoolctl import threadpool_limits

import taipei_cluster_stability_algorithm_comparison_support as study
import verify_taipei_k_selection_cluster_validation as base

gate, s, OUT = study.gate, study.s, study.OUT
TOL = study.NUM


def close(a,b,where):
    np.testing.assert_allclose(np.array(a,dtype=float),np.array(b,dtype=float),err_msg=str(where),**TOL)


def integers(frame,names):
    return frame[names].to_numpy(dtype=int)


def table(x,y,l,r):
    data = np.zeros((l,r), int)
    for a,b in zip(x,y):
        data[a,b] += 1
    return data


def max_overlap(t):
    if len(t)>t.shape[1]:
        return max_overlap(t.T)
    opt = {0:0}
    for row in t.tolist():
        next_opt = {}
        for mask, score in opt.items():
            for j, count in enumerate(row):
                bit = 1 << j
                if mask & bit == 0:
                    used = mask|bit
                    next_opt[used] = max(next_opt.get(used,-1),score+count)
        opt = next_opt
    return max(opt.values())


def check_comparison(cmp,x,y,k,check_assignment=True):
    t = table(x,y,k,k)
    assert np.array_equal(t,cmp['table'])
    if min(np.count_nonzero(t.sum(0)),np.count_nonzero(t.sum(1)))>=2:
        close(base.agreement(t),[cmp['ari'],cmp['nmi']],'ARI/NMI from independent contingency formulas')
    else:
        assert cmp['ari'] is None and cmp['nmi'] is None
    if not check_assignment:
        assert not cmp['map_original_to_reference'] and cmp['aligned_agreement'] is None
        return
    mapping = {int(right):left for right,left in cmp['map_original_to_reference'].items()}
    assert len(set(mapping.values()))==len(mapping)
    value = sum(t[g,h] for h,g in mapping.items())
    assert value == cmp['matched_n']
    # Independent subset dynamic programming checks the maximum assignment objective.
    assert value==max_overlap(t)
    close(value/t.sum(),cmp['aligned_agreement'],'aligned agreement')
    for entry in cmp['groups']:
        g,h = entry['reference_label'],entry['original_label']
        m,n = t[g].sum(),t[:,h].sum() if h is not None else None
        assert entry['sampled_reference_n']==m and entry['matched_n']==n
        if h is None or m==0:
            assert entry['jaccard'] is None
        else:
            x = t[g,h]
            close([x/(m+n-x),x/n,x/m],[entry['jaccard'],entry['precision'],entry['recall']],'Jaccard, precision, recall')


def check_tree(z,x,ks):
    n = len(x)
    centroids = [p for p in x]
    count = [1]*n
    owner = {i:[i] for i in range(n)}
    cuts, increments = {}, []
    for i,(a,b,height,size) in enumerate(z):
        a,b = int(a),int(b)
        w = count[a]+count[b]
        p = centroids[a]-centroids[b]
        delta = count[a]*count[b]/w*np.dot(p,p)
        close([height**2/2,size],[delta,w],'Ward height squared over two and merge mass')
        increments.append(delta)
        count.append(w)
        centroids.append((count[a]*centroids[a]+count[b]*centroids[b])/w)
        owner[n+i] = owner.pop(a)+owner.pop(b)
        ng = n-i-1
        if ng in ks:
            y = np.empty(n,dtype=np.int16)
            for j,ids in enumerate(sorted(owner.values(),key=min)):
                y[ids] = j
            close(np.sum((x-np.stack([x[y==g].mean(axis=0) for g in range(ng)])[y])**2),sum(increments),'Ward cut WSS')
            cuts[ng] = y
    assert (np.diff(z[:,2])>=-1e-12).all() and len(owner)==1 and count[-1]==n
    return cuts


def deterministic_plan(root,refs):
    out = root / OUT
    plan = s.read(out/'stability_experiment_plan.json')
    registry = s.read(out/'stability_experiment_registry.json')
    samples = s.read(out/'subsampling_registry.json')['routes']
    seen_samples, seen_seeds = set(), set()
    assert plan['before_fit'] and plan['design']==gate.DESIGN
    assert plan['gate_sha256']==s.sha(out/'execution_readiness.json')
    assert all(t['num_threads']==1 for t in plan['threadpools'])
    assert {k:v['meta'] for k,v in refs.items()}==plan['reference_models']
    plan_ids = plan['experiments']
    assert set(registry['experiments'])==set(plan_ids)
    checks = {family:0 for family in gate.FAMILIES}
    for r in gate.PERIODS:
        ids = refs[f'{r}-M03-K2']['q']['ids']
        spec = gate.DESIGN['seed_policy'][r]
        assert len(samples[r])==50
        for index,(key,row) in enumerate(samples[r].items(),1):
            assert key==f'{r}-S{index:02}'
            expected_seed = spec['samples_first']+index-1
            assert row['seed']==expected_seed and row['n']==365
            order = np.sort(np.random.Generator(np.random.PCG64(expected_seed)).choice(np.arange(len(ids)),365,replace=False))
            assert len(np.unique(order))==365 and np.array_equal(order,row['row_positions'])
            assert ids[order].tolist()==row['included_village_ids'] and np.delete(ids,order).tolist()==row['excluded_village_ids']
            assert s.digest(ids[order].tolist())==row['sample_sha256'] and row['sample_sha256'] not in seen_samples
            seen_samples.add(row['sample_sha256'])
        for token in ('samples_first','initialization_first','sample_kmeans_first'):
            seeds = set(range(spec[token],spec[token]+50))
            assert not seen_seeds & seeds
            seen_seeds |= seeds
    for eid,row in plan_ids.items():
        r, family, i = (row[key] for key in ('route','family','replicate'))
        checks[family] += 1
        assert row['period']==gate.PERIODS[r] and row['k'] in gate.MODEL_K[r][row['candidate']]
        assert row['matrix_key']==refs[row['candidate_model_id']]['meta']['matrix_key']
        sample = row['sample_id']
        assert sample==(f'{r}-S{i:02}' if family in ['fixed','refit','ward_sub'] else None)
        if sample:
            assert row['sample_n']==365 and row['sample_sha256']==samples[r][sample]['sample_sha256']
        else:
            assert row['sample_n']==456
        if family=='refit':
            assert row['k']==2 and row['preprocessing']=='sample_refit'
        else:
            assert row['preprocessing']=='fixed'
        if row['algorithm']=='K-means':
            start = 'initialization_first' if family.startswith('init') else 'sample_kmeans_first'
            assert row['seed']==gate.DESIGN['seed_policy'][r][start]+i-1
            e = study.unit42.settings(r,row['k'])
            e.update(n_init=1 if family=='init1' else 50,random_state=row['seed'])
            assert e==row['configuration']
    assert checks==gate.FAMILIES
    return plan_ids,samples,registry['experiments']


def synthetic():
    a,b = np.array([0,0,1,1]),np.array([1,1,0,0])
    score,_ = study.alignment(a,b,2)
    close([score['ari'],score['nmi']],[1,1],'permutation')
    c = np.array([0,1,1,1])
    score,_ = study.alignment(a,c,2)
    close([g['jaccard'] for g in score['groups']],[.5,2/3],'known matched Jaccards')
    assert score['matched_n']==3==max_overlap(np.array(score['table']))
    first,second = ({'a':0,'c':1,'d':1},{'b':1,'c':0,'d':0})
    ids = sorted(first.keys()&second.keys())
    assert ids==['c','d']
    score,_ = study.alignment(np.array([0,0,1,1]),np.array([0,0,1,1]),3)
    assert score['absent_reference']==[2] and score['groups'][2]['jaccard'] is None
    score,_ = study.alignment(a,np.array([0,0,1,2]),2,3)
    assert score['matched_n']==3 and len(score['unmatched_original'])==1
    assignment = np.array([[0,0,1],[1,-1,1]])
    m = ((assignment[:,None,:]>=0)&(assignment[:,:,None]>=0)).sum(0)
    j = (((assignment[:,None,:]==assignment[:,:,None])) & (assignment[:,None,:]>=0)).sum(0)
    assert (m[0,2],j[0,2])==(2,1) and (m[1,2],j[1,2])==(1,0)
    x = np.array([[0.],[2.],[8.]])
    z = linkage(x,method='ward')
    close(z[0,2]**2/2,2.,'manual delta: (0-2)^2/2')
    assert check_tree(z,x,{2})[2].tolist()==[0,0,1]
    x = np.array([[0.],[0.],[8.],[8.]])
    z = linkage(x,method='ward')
    assert check_tree(z,x,{3})[3].tolist()==study.prefix_cut(z,3).tolist() and z[0,2]==z[1,2]==0
    from sklearn.preprocessing import StandardScaler
    sample = np.array([[1.],[3.]])
    fit = StandardScaler().fit(sample)
    close([fit.mean_[0],fit.scale_[0]],[2.,1.],'subsample-only scaler: excluded 99')
    return {'cases_passed':11,'definition':'label invariance, NMI, Jaccard, Hungarian, common IDs, absent groups, unequal K, '
                                              'co-assignment, Ward delta, duplicate points/ties, scaler'}


def array_contract(folder):
    m = s.read(folder/'array_manifest.json')
    for file in ('coassignment_matrices.npz','ward_linkage_matrices.npz'):
        with np.load(folder/file,allow_pickle=False) as data:
            assert set(data.files)==set(m[file])
            for name in data.files:
                arr, expected = data[name],m[file][name]
                assert (list(arr.shape),str(arr.dtype),study.array_hash(arr))==tuple(expected[k] for k in ('shape','dtype','content_sha256'))


def input_for(e, ref, ids, ix, params):
    if e['family']!='refit':
        return ref['x'][ix], ref['p'], ref['q']['candidates']['compatible'][ix]
    x,n,m = ref['q']['x'][ix],ref['q']['n'][ix],ref['m']
    p = params[e['experiment_id']]
    center = x.sum(0)/n.sum(0)
    q = (x+m*center)/(n+m)
    mean, scale = q.mean(0),np.sqrt(np.mean(np.square(q-q.mean(0)),axis=0))
    scale[scale==0] = 1
    assert p['feature_order']==ref['features'] and p['sample_sha256']==e['sample_sha256'] and p['n_samples_fit']==365
    close(p['p0'],center,'subsample prior p0')
    close([p['alpha'],p['beta']],[m*center,m*(1-center)],'prior pseudo counts')
    close([p['centers'],p['scales'],p['weights'],p['m']],
          [mean,scale,ref['p']['weights'],m],'prior strength, scaler and weights')
    close([p['numerator_sum'],p['denominator_sum']],[x.sum(0),n.sum(0)],'subsample count lineage')
    # Use the verified recorded Scaler values for byte-exact matrix reconstruction.
    return np.ascontiguousarray(((q-p['centers'])/p['scales'])*np.sqrt(p['weights'])),p,q


def checks_route(folder,route,refs,samples,plan,state):
    array_contract(folder)
    entries = {eid:e for eid,e in plan.items() if e['route']==route}
    values = s.read(folder/'experiment_diagnostics.json')
    params = s.read(folder/'refitted_preprocessing.json')
    wr = s.read(folder/'ward_model_registry.json')
    aligned_pairs = s.read(folder/'algorithm_comparison_metrics.json')['paired_replicates']
    raw = pd.read_csv(folder/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},keep_default_na=False)
    v_file = pd.read_csv(folder/'village_level_stability.csv',dtype={'village_id':str})
    init_csv = pd.read_csv(folder/'initialization_stability_results.csv.gz',dtype={'period':str})
    sub_csv = pd.read_csv(folder/'subsampling_stability_results.csv.gz',dtype={'period':str})
    csv = pd.concat([init_csv,sub_csv]).set_index('experiment_id')
    assert set(csv.index)==set(values)==set(entries) and not raw.duplicated(['experiment_id','village_id']).any()
    assert len(params)==len([e for e in entries.values() if e['family']=='refit'])
    treesfile = np.load(folder/'ward_linkage_matrices.npz',allow_pickle=False)
    cofile = np.load(folder/'coassignment_matrices.npz',allow_pickle=False)
    ward_cuts = {}
    for key in treesfile.files:
        r,c,subset = key.split('-',2)
        sample = subset if subset!='full' else None
        ref = refs[f'{r}-{c}-K2']
        ix = samples[route][sample]['row_positions'] if sample else np.arange(study.TOTAL)
        assert r==route
        x = ref['x'][ix]
        z = treesfile[key]
        ward_cuts[key] = check_tree(z,x,gate.MODEL_K[route][c])
        if subset in {'full',f'{r}-S01',f'{r}-S50'}:
            close(z,linkage(x,method='ward',metric='euclidean',optimal_ordering=False),'preset Ward linkage replay')
    vectors, subsets, maps = {}, {}, {}
    checks, centroid_shifts, absent, unavailable = {}, {}, 0, 0
    for eid,frame in raw.groupby('experiment_id',sort=False):
        e,d = entries[eid],values[eid]
        ref = refs[e['candidate_model_id']]
        k,family = e['k'],e['family']
        ids = ref['q']['ids']
        ix = np.asarray(samples[route][e['sample_id']]['row_positions']) if e['sample_id'] else np.arange(study.TOTAL)
        subsets[eid] = ix
        assert np.array_equal(frame.village_id,ids[ix]) and len(frame)==e['sample_n']
        assert state[eid]['status']==d['status']==csv.loc[eid,'status'] and csv.loc[eid,'period']==gate.PERIODS[route]
        close(frame.minimum_denominator,ref['q']['n'][ix].min(axis=1),'original effective denominator')
        close(frame.max_wilson_width,ref['q']['wilson'][ix].max(axis=1),'Wilson source')
        x,p,smooth = input_for(e,ref,ids,ix,params)
        y,yr,m = integers(frame,['original_label','reference_label','aligned_label']).T
        yy,mm = np.full(study.TOTAL,-1,dtype=np.int16),np.full(study.TOTAL,-1,dtype=np.int16)
        yy[ix],mm[ix] = y,m
        vectors[eid],maps[eid] = yy,mm
        expect_ref = vectors[e['reference_id']][ix] if family=='ward_sub' else ref['labels'][ix]
        assert np.array_equal(yr,expect_ref)
        if d['status']=='failed':
            assert d['reason'] and (y==-1).all()
            unavailable+=1
            continue
        assert d['actual_matrix_sha256']==s.prep.matrix_digest(ids[ix],ref['features'],x)
        assert len(np.unique(y)) == d['effective_k'] and np.array_equal(np.bincount(y,minlength=k),d['sizes'])
        c = np.array(d['centers'])
        sq = np.square(x[:,None]-c).sum(2)
        from_y = sq[np.arange(len(x)),y]
        close(from_y.sum(),d['objective'],'saved objective')
        present = np.unique(y)
        shift = float(np.max(np.abs(c[present] - np.array([x[y==g].mean(0) for g in present]))))
        centroid_shifts[eid] = shift
        if e['algorithm']=='K-means':
            close(sq.min(1),from_y,'K-means nearest centroid')
        else:
            key = f"{route}-{e['candidate']}-{e['sample_id'] or 'full'}"
            assert np.array_equal(y,ward_cuts[key][k])
            close(shift,0,'Ward member centers')
        check_comparison(d['compare'],yr,y,k,d['status']!='degenerate')
        absent+=len(d['compare']['absent_reference'])
        cmp = d['compare']
        if cmp['ari'] is not None:
            close([csv.loc[eid,'ari'],csv.loc[eid,'nmi']],[cmp['ari'],cmp['nmi']],'flat result consistency')
        mapped = {int(right):left for right,left in cmp['map_original_to_reference'].items()}
        assert np.array_equal(m,[mapped.get(int(v),-1) for v in y])
        for g in d.get('profile') or []:
            label = g['original_label']
            at = y==label
            pos = ix[at]
            close(g['raw_mean'],ref['q']['raw'][pos].mean(0),'raw profile')
            close(g['weighted_raw'],ref['q']['x'][pos].sum(0)/ref['q']['n'][pos].sum(0),'denominator-weighted profile')
            close(g['smoothed_mean'],smooth[at].mean(0),'compatible profile')
            close(g['inverse_fitted_center'],c[label]/np.sqrt(p['weights'])*p['scales']+p['centers'],'proportion center')
        if d.get('blocks'):
            xb = (x/np.sqrt(p['weights'])) if family=='refit' else refs[f'{route}-M03-K2']['x'][ix]
            grand = xb.mean(0)
            members = np.array([xb[y==g].mean(0) for g in present])
            for block,j in study.BLOCKS.items():
                tss = np.sum((xb[:,j]-grand[j])**2)
                wss = np.sum((xb[:,j]-members[y][:,j])**2)
                v = d['blocks'][block]
                close([v['tss'],v['wss'],v['bss']],[tss,wss,tss-wss],'unweighted block variance')
        if family=='ward_full':
            f = base.formula(x,y)
            base.verify_metrics(f,wr[eid]['metric'],eid)
        chosen = e['replicate'] in gate.PREVIEW['index_1based'] and family in gate.PREVIEW['families']
        if chosen or family=='ward_full':
            if e['algorithm']=='K-means':
                out_y,out_c,objective,it,warn,_ = study.model_fit(e,x)
                assert it==d['iterations'] and warn==d['warnings']
            else:
                out_y = study.prefix_cut(linkage(x,method='ward'),k)
                out_c = np.array([x[out_y==g].mean(0) for g in range(k)])
                objective = np.sum((x-out_c[out_y])**2)
            assert np.array_equal(out_y,y)
            close(out_c,c,'preset rerun original center order')
            close(objective,d['objective'],'preset rerun objective')
            if cmp['ari'] is not None:
                close([adjusted_rand_score(yr,y),normalized_mutual_info_score(yr,y,average_method='arithmetic')],
                      [cmp['ari'],cmp['nmi']],'sklearn spot-check independent of production metrics')
            checks[eid]={'labels_exact':True,'centers_equal':True,'objective_equal':True}
    for (mid,family),frame in v_file.groupby(['candidate_model_id','family'],sort=False):
        y_ref = vectors[mid+'-ward_full-00'] if family=='ward_sub' else refs[mid]['labels']
        taken = np.zeros((len(y_ref),3),int)
        for eid in entries:
            if not eid.startswith(f'{mid}-{family}-'):
                continue
            taken[subsets[eid],0] += 1
            if values[eid]['status']=='valid':
                mapped = maps[eid]
                taken[:,1] += mapped>=0
                taken[:,2] += (mapped>=0)&(mapped==y_ref)
        assert np.array_equal(taken,integers(frame,['included','valid_aligned','reference_agreements']))
        close(np.divide(taken[:,2],taken[:,0],out=np.full(len(taken),np.nan),where=taken[:,0]>0),frame.stability,'all draws denominator')
        close(np.divide(taken[:,2],taken[:,1],out=np.full(len(taken),np.nan),where=taken[:,1]>0),frame.stability_on_valid,'valid alignment denominator')
        if family=='fixed':
            pk=mid.replace('-','_')+'__'
            ids=refs[mid]['q']['ids']
            by_id={v:i for i,v in enumerate(ids)}
            order=np.array([by_id[v] for v in cofile[pk+'ids']])
            draws=np.stack([vectors[eid][order] for eid in entries if eid.startswith(mid+'-fixed-') and values[eid]['status']=='valid'])
            include=(draws>=0).astype(int)
            denominator=include.T@include
            numerator=sum((draws==g).astype(int).T@(draws==g).astype(int) for g in np.unique(y_ref))
            assert np.array_equal(denominator,cofile[pk+'joint_valid_n']) and np.array_equal(numerator,cofile[pk+'assigned_together_n'])
            assert np.array_equal(y_ref[order],cofile[pk+'reference_labels'])
            probability=np.divide(numerator,denominator,out=np.full(denominator.shape,np.nan),where=denominator>0)
            np.testing.assert_allclose(probability,cofile[pk+'rate'],rtol=1e-7,atol=2e-8)
    rows=pd.read_csv(folder/'pairwise_stability.csv.gz')
    for r in rows.itertuples():
        ya,yb=vectors[r.first_id],vectors[r.second_id]
        common=(ya>=0)&(yb>=0)
        assert r.n==common.sum()
        if r.status=='valid':
            k=entries[r.first_id]['k']
            t=np.bincount(ya[common]*k+yb[common],minlength=k*k).reshape(k,k)
            close(base.agreement(t),[r.ari,r.nmi],'pairwise common IDs')
    for row in aligned_pairs:
        if row['status']=='valid':
            mid,rep=row['model_id'],row['sample_id'].split('S')[1]
            a,b=f'{mid}-fixed-{rep}',f"{mid}-{row['mode']}-{rep}"
            l,r=vectors[a],vectors[b]
            both=(l>=0)&(r>=0)
            check_comparison(row['direct'],l[both],r[both],entries[a]['k'])
            close([row['other_minus_fixed_ari'],row['other_minus_fixed_nmi']],
                  [values[b]['compare'][k]-values[a]['compare'][k] for k in ('ari','nmi')],'paired contrast')
    result={'models_checked':len(vectors),'assignment_rows':len(raw),'pairwise_rows':len(rows),'paired_rows':len(aligned_pairs),
            'trees':len(treesfile.files),'ward_cuts':sum(len(d) for d in ward_cuts.values()),'refit_parameters':len(params),
            'largest_member_center_discrepancy':max(centroid_shifts.values()),
            'fitted_center_member_mean_differences':{eid:val for eid,val in centroid_shifts.items() if val>TOL['atol']},
            'unavailable_fits':unavailable,
            'absent_reference_groups':absent,'fixed_reproduction':checks}
    cofile.close()
    treesfile.close()
    return result


def execute(root):
    root=Path(root).resolve()
    out=root/OUT
    access, refs=study.refs(root)
    plan,samples,registry=deterministic_plan(root,refs)
    frozen=s.read(out/study.FROZEN)
    fingerprint=frozen.pop('canonical_sha256')
    summary=s.read(out/'stability_summary_tables.json')
    assert s.digest(frozen)==fingerprint==summary['frozen_b_canonical_sha256']
    assert frozen['route']=='B' and frozen['period']=='2024' and frozen['fixed_before_route_a_fit']
    assert frozen['route_results']==summary['routes']['B'] and summary['final_k'] is None and summary['final_pipeline'] is None
    assert all(mid.startswith('B-') for mid in frozen['source_matrix_sha256'])
    assert s.sha(out/study.FROZEN)==summary['frozen_b_file_sha256']
    reports={}
    with threadpool_limits(limits=1):
        for route in gate.PERIODS:
            folder=out/study.CUTS[route]
            for file,evidence in summary['routes'][route]['artifacts'].items():
                s.verify_file(folder/file,evidence['sha256'])
            print('Independent verification',route,flush=True)
            reports[route]=checks_route(folder,route,refs,samples,plan,registry)
    record={'status':'verified','source_inputs':access['source_hashes'],'tolerance':TOL,'routes':reports,
            'synthetic':synthetic(),'reference_count':len(refs), 'preregistered_checks':gate.PREVIEW,
            'result_hashes':{f.relative_to(out).as_posix():s.sha(f) for f in sorted(out.rglob('*'))
                             if f.is_file() and f.suffix!='.png' and f.name not in ('stability_reproducibility.json','unit44_handoff.json')}}
    s.write(out/'stability_reproducibility.json',record)
    return record


def handoff(root,record):
    out=root/OUT
    summary=s.read(out/'stability_summary_tables.json')
    ready=record['status']=='verified' and all(c['success']==c['expected'] for c in summary['counts'].values())
    result={'unit':'4.4','execution_authorized':False,'unit43_local_technical_ready':ready,'mode':'A',
            'full_mode_b_reproduction_verified':False,'teacher_acceptance':False,
            'reference_models':s.read(out/'stability_experiment_plan.json')['reference_models'],
            'source_fingerprints':{file:s.sha(out/file) for file in ('stability_reproducibility.json',
                 'stability_summary_tables.json','candidate_stability_recommendations.json',study.FROZEN)},
            'route_b_frozen_sha256':summary['frozen_b_file_sha256'],
            'routes':{r:{'recommendations':v['recommendations'],'evidence':{
                 'summary':(OUT/'stability_summary_tables.json').as_posix(),
                 'groups':(OUT/study.CUTS[r]/'cluster_level_stability.json').as_posix(),
                 'villages':(OUT/study.CUTS[r]/'village_level_stability.csv').as_posix(),
                 'original_model_profiles':(gate.previous.OUT/'k_selection_metrics.json').as_posix(),
                 'paired_algorithms':(OUT/study.CUTS[r]/'algorithm_comparison_metrics.json').as_posix()}}
                      for r,v in summary['routes'].items()},
            'planned_only':['detailed accident feature profiles','raw versus smoothed proportions','label interpretation',
                            'village maps and spatial summaries','explain low-denominator and weak separation limits'],
            'decisions_pending':['final K','final Pipeline','natural discrete groups','Unit 4.4 explicit student authorization'],
            'human_review':'pending'}
    s.write(out/'unit44_handoff.json',result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    root=p.parse_args().root
    record=execute(root)
    result=handoff(root,record)
    print({k:(d['models_checked'],len(d['fixed_reproduction'])) for k,d in record['routes'].items()},result['unit43_local_technical_ready'])
