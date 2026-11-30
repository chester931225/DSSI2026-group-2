"""Independently evaluate the saved Unit 4.4 proportions, joins and partitions."""

import argparse
from collections import Counter
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

import taipei_cluster_profiling_interpretation_support as study

gate, s, OUT = study.gate, study.s, study.OUT
TOL = {'atol':5e-10,'rtol':1e-8}
FINDING = 'research_finding_02_candidate.json'


def close(a,b,name):
    np.testing.assert_allclose(np.asarray(a,float),np.asarray(b,float),err_msg=name,**TOL)


def proportion(x,n):
    valid=np.isfinite(x)&np.isfinite(n)&(n>0)
    return np.divide(x,n,out=np.full(np.shape(n),np.nan),where=valid)


def components(ids,edges):
    neighbors={i:set() for i in ids}
    for a,b in edges:
        if a in neighbors and b in neighbors:
            neighbors[a].add(b)
            neighbors[b].add(a)
    seen=set()
    groups=[]
    for start in ids:
        if start in seen:
            continue
        group={start}
        todo=[start]
        while todo:
            i=todo.pop()
            new=neighbors[i]-group
            todo.extend(new)
            group.update(new)
        seen.update(group)
        groups.append(sorted(group))
    return sorted(groups,key=lambda g:(-len(g),g[0])), sorted(i for i,adj in neighbors.items() if not adj)


def synthetic():
    x,n=np.array([1.,1.]),np.array([2.,10.])
    close([proportion(x,n).mean(),x.sum()/n.sum()],[.3,1/6],'equal/weighted proportions')
    labels=np.array([0,0,1])
    values=np.array([10,4,9])
    close([float(values[labels==g].mean()) for g in [0,1]],[7.,9.],'label conditioned summaries')
    df=pd.DataFrame({'district':['A','A','B','B','B'],'label':[2,0,0,0,0]})
    assert pd.crosstab(df.district,df.label).reindex(columns=[0,1,2],fill_value=0).to_numpy().tolist()==[[1,0,1],[3,0,0]]
    assert components(['a','b','c','d'], [('a','b'),('c','x')])==([['a','b'],['c'],['d']],['c','d'])
    close(proportion(np.array([1.,0.,np.nan]),np.array([2.,0.,4.])),[.5,np.nan,np.nan],'missing and zero')
    return {'tests':5,'weighted_metric':'0.30 equal villages versus 1/6 eligible accidents',
            'cases':['summary weighting','relabeled groups','unequal contingency','components','missing and zero denominator']}


def compare_distribution(values, expected):
    for k,q in [('min',0),('p5',.05),('p25',.25),('median',.5),('p75',.75),('p95',.95),('max',1)]:
        close(np.quantile(values,q),expected[k],k)
    close([np.mean(values),np.std(values,ddof=1),np.quantile(values,.75)-np.quantile(values,.25)],
          [expected['mean'],expected['sd'],expected['iqr']],'mean SD IQR')
    assert expected['n']==len(values)


def variance(x,y):
    tss=np.var(x,axis=0,ddof=0)*len(x)
    wss=sum(np.var(x[y==g],axis=0,ddof=0)*np.sum(y==g) for g in sorted(set(y)))
    return np.r_[tss.sum(),wss.sum(),(tss-wss).sum()]


def geo_check(f, saved, edges, ids, areas):
    y=f.set_index('village_id').label.to_dict()
    assert sorted(y)==sorted(ids) and saved['crs_epsg']==3826
    tab=pd.crosstab(f.district_id,f.label)
    by_area=f.pivot_table(index='district_id',columns='label',values='area_km2',aggfunc='sum',fill_value=0)
    for r in saved['district_group']:
        a,b=r['district_id'],r['group']
        assert r['n']==tab.loc[a,b]
        close([tab.loc[a,b]/tab.loc[a].sum(),tab.loc[a,b]/tab[b].sum(),by_area.loc[a,b]],
              [r['share_within_district'],r['share_of_group'],r['area_km2']], 'district counts and area')
    overall=saved['adjacency']
    close(saved['area_km2_city'],sum(areas),'city sum')
    assert overall['same_label_edge_n']==sum(y[a]==y[b] for a,b in edges)
    deg=Counter(i for e in edges for i in e)
    assert sorted(overall['graph_isolated_ids'])==sorted(i for i in ids if deg[i]==0)
    for g,row in overall['groups'].items():
        actual,isolated=components([i for i in ids if y[i]==int(g)],edges)
        assert actual==row['components'] and len(actual)==row['component_n'] and len(actual[0])==row['largest_component_n']
        assert isolated==sorted(row['without_same_label_neighbor'])


def stability_check(sample_assignments, f, fields, mid, record):
    records=sample_assignments[sample_assignments.experiment_id.str.startswith(mid+'-fixed-')]
    look=f.set_index('village_id')
    joined=records.merge(look,left_on='village_id',right_index=True,validate='many_to_one')
    assert len(records)==len(joined) and len(records)==365*record['samples']
    assert (joined.reference_label==joined.label).all()
    matched=joined[joined.aligned_label>=0]
    raw_fields=[f'raw_{field}' for field in fields]
    raw_avg=matched.groupby(['experiment_id','aligned_label'])[raw_fields].mean()
    smooth_avg=matched.groupby(['experiment_id','aligned_label'])[[f'smooth_{field}' for field in fields]].mean()
    sum_x=matched.groupby(['experiment_id','aligned_label'])[[f'x_{field}' for field in fields]].sum()
    sum_n=matched.groupby(['experiment_id','aligned_label'])[[f'n_{field}' for field in fields]].sum()
    wg=pd.DataFrame(sum_x.to_numpy()/sum_n.to_numpy(),index=sum_x.index)
    for g,node in record['groups'].items():
        for frame,key in [(raw_avg,'raw_mean'),(smooth_avg,'smoothed_mean'),(wg,'weighted_raw')]:
            val=frame.xs(int(g),level='aligned_label').to_numpy()
            qs=np.quantile(val,[.05,.25,.5,.75,.95],axis=0).T
            close(qs,[[r[k] for k in ('p5','p25','median','p75','p95')] for r in node[key]],'frozen subsampling quantiles')
    for pair in record['pair_raw_directions']:
        g,h=pair['reference_label_pair']
        sub=(raw_avg.xs(h,level='aligned_label')-raw_avg.xs(g,level='aligned_label')).dropna().to_numpy()
        share=(np.sign(sub)!=np.asarray(pair['overall_direction_reference'])).mean(0)
        close(share,pair['opposite_sign_share'],'frozen pair directions')
    count=joined.groupby('village_id').size().reindex(look.index)
    agree=joined.assign(match=joined.aligned_label==joined.reference_label).groupby('village_id').match.sum().reindex(look.index)
    close(np.column_stack((count,agree,agree/count)),look[['inclusion_count','agreement_count','assignment_stability']],
          'independent stability and observed denominator')
    valid=matched.groupby('village_id').size().reindex(look.index,fill_value=0)
    close(valid,look.aligned_count,'matched-only assignment denominator')
    return len(joined), len(joined)-len(matched)


def finding_draft(tables):
    evidence={}
    for mid in ('B-M04-K2','A-M04-K2'):
        rows=tables['profile'][mid]
        sorted_groups=sorted(rows,key=lambda v:v['equal_village_mean'][4])
        loc=[r['equal_village_mean'][4] for r in sorted_groups]
        smooth=[r['smoothed_mean'][4] for r in sorted_groups]
        weighted=[r['weighted_ratio'][4] for r in sorted_groups]
        e=tables['interpretation'][mid]
        geo=tables['geography'][mid]
        wa=tables['ward'][mid]['groups']
        g1,g2=[v['label'] for v in sorted_groups]
        evidence[mid]={'raw_location_shares':loc,'smoothed_location_shares':smooth,'weighted_location_shares':weighted,
                       'raw_location_gap_pp':100*(loc[1]-loc[0]),'location_common_bss_share':e['location_bss_share'],
                       'ward_location_shares_matched':[
                           next(g['raw_equal_village_mean'][4] for g in wa if g['matched_kmeans_label']==i) for i in (g1,g2)],
                       'ward_ari':e['ward_ari'],'silhouette':e['silhouette'],'fixed_ari':e['fixed_subsample_ari'],
                       'same_label_neighbor_share':e['same_label_edge_share'],
                       'size_implied_neighbor_share':e['size_matched_baseline_edge_share'],
                       'districts_with_both_groups':sum(all(z['n']>0 for z in geo['district_group'] if z['district_id']==d)
                           for d in {z['district_id'] for z in geo['district_group']}),
                       'same_direction_share_in_saved_draws':1-tables['stability'][mid]['pair_raw_directions'][0]['opposite_sign_share'][4]}
    return {'finding_id':'02','status':'Pending student review','recommended_status':'retain draft; adoption after further sensitivity and student review',
            'research_question':'RQ2 — Can observed accident composition support a stable and interpretable descriptive local typology?',
            'statement_zh':'在固定行政里與 M04 區塊等權規格下，路口附近事故比例是可重現的事故組成區隔面向。兩條路線均呈現較穩定的路口高低差，群組邊界仍受演算法與權重影響。',
            'data_methods':'456 Taipei villages, S0/T0/A1; frozen M04 K=2; raw feature-specific compositions, fixed Ward, Queen topology and saved fixed-preprocessing subsamples',
            'numeric_and_geographic_evidence':evidence,
            'counter_evidence':['Modest Silhouette; algorithm agreement is limited and both groups occur in many districts.',
                                'M03 and M04 yield different profiles; M04 weights the one-feature location block.',
                                'Annual 2024 and pooled 2024–2025 overlap and are not independent temporal replication.'],
            'limits':['Observed accident cases, not traffic exposure or natural group evidence.',
                      'Ratio differences arise from input features used for clustering; descriptive comparisons.',
                      'Fixed geography has topology/historical mismatch limits.'],
            'pending_sensitivity':['raw vs compatible vs EB','A1 vs A2','broad vs strict intersection','T0/T5/T10','S0/S1 and warranted S2/S3','M03/M04',
                                   'location-dominance diagnostics; feature ablation only if separately approved'],
            'final_model_selected':False}


def execute(root):
    root=Path(root).resolve()
    out=root/OUT
    inputs=study.source_records(root)
    fields=inputs['features']
    docs={key:s.read(out/file) for key,file in study.EXPORTS.items()}
    manifest=s.read(out/'profile_run_summary.json')
    csv=pd.read_csv(out/'cluster_village_profiles.csv.gz',dtype={'village_id':str,'district_id':str,'period':str})
    assert len(csv)==4560 and csv.model_id.nunique()==10 and not csv.duplicated(['model_id','village_id']).any()
    assert set(csv.period)=={'2024','Pooled'}
    original=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp').set_index('CPTVID').sort_index()
    back=pd.read_csv(root/'data/processed/taipei_village_base.csv',dtype={'village_id':str,'boundary_code':str}).set_index('village_id').sort_index()
    ids=original.index.tolist()
    areas=original.area.to_numpy()/1e6
    close(areas,back.village_area_km2,'original EPSG:3826 polygon areas verified')
    assert ids==back.index.tolist()==back.boundary_code.tolist() and original.crs.to_epsg()==3826
    edges=s.read(root/study.WEIGHTS)['undirected_edges']['Queen']
    report={}
    for route in gate.previous.PERIODS:
        folder=root/gate.previous.OUT/study.prior.CUTS[route]
        label_rows=pd.read_csv(folder/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},
                              usecols=['experiment_id','village_id','aligned_label','reference_label'])
        label_rows=label_rows[label_rows.experiment_id.str.contains('-fixed-',regex=False)]
        refs=study.refs_for_route(root,route,inputs)
        for mid,r in refs.items():
            data=csv[csv.model_id==mid].sort_values('village_id').reset_index(drop=True)
            assert data.village_id.tolist()==ids and data.district_id.tolist()==original.CPTID.tolist()
            close(data.area_km2,areas,'joined area')
            assert data.eligible.all() and np.array_equal(data.label,r['labels']) and np.array_equal(data.original_ward_label,r['ward']['labels'])
            assert np.array_equal(data.aligned_ward_label,r['ward']['alignment'])
            assert set(data.period)=={gate.previous.PERIODS[route]}
            assert np.array_equal(data.district_name,original.TNAME)
            y=data.label.to_numpy(int); yward=data.original_ward_label.to_numpy(int)
            X=data[[f'x_{f}' for f in fields]].to_numpy(int)
            N=data[[f'n_{f}' for f in fields]].to_numpy(int)
            P=proportion(X,N)
            S=data[[f'smooth_{f}' for f in fields]].to_numpy(float)
            Z=data[[f'standard_{f}' for f in fields]].to_numpy(float)
            U=data[[f'model_{f}' for f in fields]].to_numpy(float)
            close(P,r['raw']['raw'],'raw counts and ratios')
            close(P,data[[f'raw_{f}' for f in fields]],'saved eight ratios')
            close(X,r['raw']['x'],'raw numerators')
            close(N,r['raw']['n'],'raw denominators')
            close(S,r['raw']['candidates']['compatible'],'frozen smoothing')
            close(U,r['matrix'],'frozen weighted matrix')
            close(Z* np.sqrt(r['parameters']['weights']),U,'unweighted scale')
            close(data.assignment_stability,r['stability'].stability,'assigned stability')
            close(data.reference_silhouette,r['reference'].silhouette,'reference silhouette')
            close(data.reference_margin,r['reference'].absolute_margin,'reference margin')
            close(data.max_wilson_width,r['raw']['wilson'].max(1),'Wilson width')
            assert np.array_equal(data.minimum_valid_denominator,N.min(1))
            names=docs['naming'][mid]
            C=docs['contrasts'][mid]
            for g,p in enumerate(docs['profile'][mid]):
                at=y==g
                assert p['label']==g and p['count']==at.sum()
                close([p['area_km2'],p['area_share']],[sum(areas[at]),sum(areas[at])/sum(areas)],'group geography')
                close([p['numerator_sum'],p['valid_denominator_sum']],[X[at].sum(0),N[at].sum(0)],'sum(x), sum(n)')
                close(proportion(X[at].sum(0),N[at].sum(0)),p['weighted_ratio'],'weighted')
                close(P[at].mean(0),p['equal_village_mean'],'equal')
                close(S[at].mean(0),p['smoothed_mean'],'smooth means')
                assert p['observed_accidents_context_only']==r['raw']['accidents'][at].sum()
                assert p['low_denominator_lt5']==(N[at].min(1)<5).sum() and p['low_denominator_lt10']==(N[at].min(1)<10).sum()
                close(np.asarray(p['center_model_space'])*np.asarray(r['parameters']['scales'])/np.sqrt(r['parameters']['weights'])
                      +np.asarray(r['parameters']['centers']),p['center_inverse_proportion'],'reverse transform')
                for j in range(8):
                    compare_distribution(P[at,j],p['raw_statistics'][j])
                raw_pp=100*(P[at].mean(0)-P.mean(0))
                close(raw_pp,C['city_difference'][g]['pp'],'vs city pp')
                for ev in names[g]['support']:
                    j=ev['feature_index']
                    close(ev['contrast_pp'],raw_pp[j],'numerical support of draft name')
                    close(ev['raw_equal_village_mean'],P[at,j].mean(),'name profile')
                for key,truth in [('stability_lt075',data.assignment_stability<.75),('stability_lt090',data.assignment_stability<.9),
                                  ('silhouette_negative',data.reference_silhouette<0),('denominator_lt5',data.minimum_valid_denominator<5),
                                  ('denominator_lt10',data.minimum_valid_denominator<10),
                                  ('margin_bottom_decile',data.reference_margin<=data.reference_margin.quantile(.1))]:
                    assert np.array_equal(data[key],truth)
                    assert docs['reliability'][mid]['groups'][str(g)]['flag_counts'][key]==int(truth[at].sum())
            for pair in C['pairs']:
                l,h=pair['label_left'],pair['label_right']
                a,b=P[y==l],P[y==h]
                close(100*(b.mean(0)-a.mean(0)),pair['pp_right_minus_left'],'paired pp')
                pooled=np.sqrt(((a.shape[0]-1)*a.std(0,ddof=1)**2+(b.shape[0]-1)*b.std(0,ddof=1)**2)/(len(a)+len(b)-2))
                close((b.mean(0)-a.mean(0))/pooled,pair['pooled_within_sd_units'],'paired effect size')
                counts=lambda z:np.stack([np.bincount(np.minimum(np.searchsorted(np.linspace(0,1,21),z[:,j],side='right')-1,19),minlength=20)/len(z) for j in range(8)])
                stored=r['raw']['raw']
                close(np.minimum(counts(stored[y==l]),counts(stored[y==h])).sum(1),pair['raw_histogram_overlap'],'overlapping histograms')
            tot=variance(Z,y)
            for name,ix in study.selection.BLOCKS.items():
                vals=variance(Z[:,ix],y)
                result=docs['blocks'][mid]['blocks'][name]
                close(np.r_[vals,vals[2]/vals[0],vals[2]/tot[2]],
                      [result[k] for k in ('tss','wss','bss','partition_share','share_of_total_bss')],'block variance')
            geo_check(data,docs['geography'][mid],edges,ids,areas)
            geo_check(data.assign(label=yward),docs['ward'][mid]['geography'],edges,ids,areas)
            ward_rows=docs['ward'][mid]['groups']
            for g in ward_rows:
                q=yward==g['ward_label']
                assert g['count']==q.sum()
                close(P[q].mean(0),g['raw_equal_village_mean'],'Ward profile')
                close(100*(P[q].mean(0)-P[y==g['matched_kmeans_label']].mean(0)),g['raw_delta_pp_aligned'],'Ward contrast')
            total, unmatched=stability_check(label_rows,data,fields,mid,docs['stability'][mid])
            report[mid]={'village_rows':len(data),'wards':len(ward_rows),'district_rows':len(docs['geography'][mid]['district_group']),
                         'fixed_subsample_assignments_verified':total,'unmatched_saved_alignment_rows':unmatched,'geo_join':'exact one-to-one'}
    frozen=s.read(out/gate.FROZEN)
    fingerprint=frozen.pop('canonical_sha256')
    assert s.digest(frozen)==fingerprint==manifest['route_b_canonical_sha256']
    assert s.sha(out/gate.FROZEN)==manifest['route_b_file_sha256']
    assert frozen['route']=='B' and frozen['period']=='2024' and frozen['frozen_before_route_a_interpretation']
    for key,doc in [('profiles','profile'),('interpretation','interpretation'),('names','naming')]:
        assert frozen[key]=={mid:row for mid,row in docs[doc].items() if mid.startswith('B-')}
    s.write(out/FINDING,finding_draft(docs))
    verified={'status':'verified','models':report,'examples':synthetic(),'tolerance':TOL,'checksum_reference':inputs['ready']['source_hashes'],
              'route_b_file_sha256':manifest['route_b_file_sha256'],'route_b_canonical_sha256':fingerprint,
              'geography':{'villages':456,'districts':12,'source_crs':'EPSG:3826','area_km2':float(sum(areas)),
                           'exact_queen_edges':len(edges),'unmatched':0},
              'final_model_selected':False,
              'output_hashes':{n:s.sha(out/n) for n in [*manifest['files'],FINDING,gate.FROZEN,'profile_run_summary.json',
                       'execution_readiness.json',gate.APPROVAL.name,gate.PROTOCOL.name,gate.REVISION.name,gate.TRACK.name]}}
    s.write(out/'cluster_profiling_reproducibility.json',verified)
    print(f"Verified {len(report)} models, {len(csv)} village-model rows, {sum(x['fixed_subsample_assignments_verified'] for x in report.values())} existing assignments",flush=True)
    return verified


def handoff(root, result, plots):
    out=root/OUT
    locked=result['output_hashes']
    evidence=s.read(out/'candidate_interpretation_summary.json')
    targets=['raw/block-compatible/EB','A1/A2','broad versus strict intersection','T0/T5/T10','S0/S1',
              'S2/S3 if necessary','M03/M04','location dominance diagnostics; feature ablation requires additional authorization']
    package={'unit':'4.5','execution_authorized':False,'unit44_technical_ready':result['status']=='verified',
             'review_required':True,'mode':'A','full_mode_b_reproduction_verified':False,
             'candidates':{m:evidence[m] for m in evidence},
             'focus':list(gate.FOCUS),'detailed':gate.DETAILED,'pending_sensitivity_design':targets,
             'candidate_finding_status':'Pending student review','candidate_finding_path':(OUT/FINDING).as_posix(),
             'pending_decisions':['final K','final Pipeline','provisional names','Finding 02 adoption','team and instructor scheme C review'],
             'track_b_execution_authorized':False,
             'outputs':{(OUT/n).as_posix():fp for n,fp in locked.items()}|{
                 (OUT/'cluster_profiling_reproducibility.json').as_posix():s.sha(out/'cluster_profiling_reproducibility.json')},
             'figures':{(OUT/n).as_posix():s.sha(out/n) for n in plots}}
    s.write(out/'unit45_handoff.json',package)
    return package


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--no-handoff',action='store_true')
    a=p.parse_args()
    v=execute(a.root)
    if not a.no_handoff:
        handoff(a.root,v,[f.name for f in sorted((a.root/OUT).glob('*.png'))])
