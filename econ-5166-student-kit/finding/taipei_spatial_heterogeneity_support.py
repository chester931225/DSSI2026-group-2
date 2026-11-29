"""Unit 3.4. Spatial diagnostics on the frozen analytical and village frameworks."""

from pathlib import Path
import json

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
from scipy.sparse import csr_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import cdist

import taipei_feature_dependence_support as previous

audit = previous.audit
ASSETS = Path('finding/assets/taipei_spatial_heterogeneity_analysis')
HANDOFF33 = {
    'finding/taipei_feature_dependence_analysis.ipynb': '42f9cc803ef8d733070b95d7f29abe6b2524d5f19592cb777d9d186bcbda75fd',
    'finding/taipei_feature_dependence_support.py': 'daafeae3c46621a18dfb11661e0d244ba2225c55d8414ae4ff93c9bf72a66319',
    'finding/assets/taipei_feature_dependence_analysis/dependence_tables.json': '97045714928036a165ccf3bee60e6e627dafed403c6c3be746759e5f60f41dd4',
}
GEOGRAPHY = {
    'data/raw/G97_A_CAVLGE_P.shp': 'f7fb4813a2283198ca564f5686823c454c5fd832d2f6981a2ee88a94719be3cc',
    'data/raw/G97_A_CAVLGE_P.shx': 'ab7bc5e63229f676d3580b68e98db59b91a2d327c74ca23b0000ca1c568d414e',
    'data/raw/G97_A_CAVLGE_P.dbf': '2f43f92e84279a45b2512cf453e9b72f706d1ad1402665c946b1a354f75d8577',
    'data/raw/G97_A_CAVLGE_P.prj': '8dac7d82ea889063f9eaa7df408fcaeb7307d32831ea973b6534d0139a4523c5',
    'data/raw/G97_A_CAVLGE_P.cpg': '3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824',
    'data/processed/taipei_village_base.csv': 'db0a225df3568ddb2a47eab1e1d28843e1594dec37956c57eea926e444968209',
    'data/processed/village_crosswalk.csv': 'dd9e762419c302cf5b4bb19daad2673d7d54d0bb750204e7e33ecbf1a9983f69',
}
PERIODS = ('Pooled', '2024', '2025')
THRESHOLDS = audit.THRESHOLDS
SEED, PERMUTATIONS = 34034, 999
COUNT = 'observed_accident_count'
STRICT, BROAD = previous.STRICT, previous.BROAD
LAG_FEATURES = [BROAD, 'rear_end_ratio', 'pedestrian_collision_ratio', 'late_night_ratio', 'multi_injury_ratio']
QUALITY = ['identified_zoning_coverage_share', 'uncertain_union_share']
C_FIELDS = [COUNT, 'injuries_observed_sum', 'mean_injuries_per_accident',
            'mean_annual_observed_accidents_per_fixed_km2', 'fatalities_source_observed_sum',
            'fatalities_2_30d_observed_sum']
MAP_SOURCE = 'Chapter 2 Mode A；Unit 1.2／2.2 固定臺北市里界（EPSG:3826）'


def array(series):
    return series.to_numpy(dtype=float, na_value=np.nan)


def load(root):
    root = Path(root)
    for path, expected in (HANDOFF33 | GEOGRAPHY).items():
        audit.require(audit.sha(root/path) == expected, f'Input version mismatch: {path}')
    validation, registry, frames, _, prior_eligibility, _ = previous.load(root)
    geography = gpd.read_file(root/next(iter(GEOGRAPHY)))
    audit.require(geography.crs.to_epsg() == 3826 and geography.crs.is_projected
                  and all(a.unit_name == 'metre' for a in geography.crs.axis_info), 'CRS contract')
    audit.require(geography.CPTVID.map(lambda s: isinstance(s, str) and s.isdigit() and len(s) == 10).all(), 'CPTVID format')
    geography = geography.set_index('CPTVID', verify_integrity=True).sort_index().rename_axis('village_id')
    audit.require(len(geography) == 456 and geography.geometry.notna().all() and not geography.is_empty.any()
                  and geography.is_valid.all() and geography.geom_type.isin(['Polygon','MultiPolygon']).all(), 'Geometry contract')
    base, crosswalk = [pd.read_csv(root/path, dtype='string', keep_default_na=False).set_index('village_id', verify_integrity=True)
                       for path in list(GEOGRAPHY)[-2:]]
    ids = geography.index
    for source in (base, crosswalk):
        audit.require(set(ids) == set(source.index) and np.array_equal(ids, source.loc[ids, 'boundary_code']), 'Boundary ID contract')
    geography['district'] = crosswalk.loc[ids, 'district_name']
    geography['village'] = crosswalk.loc[ids, 'standard_village_name']
    audit.require(geography.district.nunique() == 12 and geography.district.eq(geography.TNAME).all()
                  and geography.district.eq(base.loc[ids,'district_name']).all(), 'District contract')
    geography['area_km2'] = base.loc[ids,'village_area_km2'].astype(float)
    audit.require(np.allclose(geography.area_km2, geography.area/1e6, rtol=0, atol=1e-9), 'Fixed area contract')
    sugar = geography.index[geography.village.eq('糖廍里')]
    audit.require(len(sugar) == 1 and geography.loc[sugar[0],'district'] == '萬華區', 'Sugar village contract')
    groups = {}
    for key, frame in audit.samples(frames).items():
        frame = frame.set_index('village_id', verify_integrity=True)
        audit.require(set(frame.index) == set(ids), f'Mismatched village IDs {key}')
        frame = frame.loc[ids]
        audit.require(frame.district_name.eq(geography.district).all() and
                      frame.standard_village_name.eq(geography.village).all(), f'Display key mismatch {key}')
        groups[key] = frame
    versions = dict(chapter2=validation, handoff=previous.prior.HANDOFF | previous.HANDOFF32 | HANDOFF33,
                    geography=GEOGRAPHY, expected_geography_sources=['data/code/unit17_validation_config.json',
                    'data/processed/taipei_village_base_schema.json', 'data/processed/taipei_dataset_b2_schema.json'])
    return versions, registry, geography, groups, prior_eligibility


def topology(geometries):
    tree = shapely.STRtree(geometries)
    pairs = tree.query(geometries, predicate='intersects').T
    pairs = pairs[pairs[:,0] < pairs[:,1]]
    i, j = pairs.T
    shared = shapely.intersection(geometries[i], geometries[j])
    areas = shapely.area(shared)
    touches = shapely.touches(geometries[i], geometries[j])
    shared_line = shapely.length(shared) > 0
    numerical_contact = pairs[~touches & (areas==0)]
    near = tree.query(geometries, predicate='dwithin', distance=1).T
    near = near[near[:,0] < near[:,1]]
    near = near[shapely.disjoint(geometries[near[:,0]], geometries[near[:,1]])]
    return dict(line=pairs[touches & shared_line], point=pairs[touches & ~shared_line],
                overlap=pairs[areas > 0], overlap_m2=areas[areas > 0],
                intersects_zero_area_without_touches=numerical_contact, near_disjoint_le_1m=near)


def adjacency(edges, n):
    edges = np.asarray(edges, dtype=int).reshape(-1,2)
    return csr_matrix((np.ones(2*len(edges)), (edges.ravel(), edges[:,::-1].ravel())), shape=(n,n))


def graph_summary(a, ids):
    degree = np.asarray(a.sum(axis=1)).ravel().astype(int)
    components, labels = connected_components(a, directed=False)
    return dict(villages=len(ids), directed_links=a.nnz, edges=a.nnz//2, degree_min=int(degree.min()) if len(ids) else None,
                degree_median=float(np.median(degree)) if len(ids) else None,
                degree_mean=float(degree.mean()) if len(ids) else None,
                degree_max=int(degree.max()) if len(ids) else None, isolates=ids[degree==0].tolist(),
                component_count=components, component_sizes=sorted(np.bincount(labels).tolist(),reverse=True),
                self_links=int(a.diagonal().sum()), symmetric=(a != a.T).nnz == 0,
                weight_sum=int((degree>0).sum()))


def graphs(geography):
    geom = np.asarray(geography.geometry)
    ids = geography.index.to_numpy()
    points = shapely.point_on_surface(geom)
    audit.require(shapely.contains(geom,points).all(), 'Point on surface outside polygon interior')
    xy = np.column_stack([shapely.get_x(points),shapely.get_y(points)])
    distances = cdist(xy, xy)
    np.fill_diagonal(distances,np.inf)
    topo = topology(geom)
    queen = np.vstack([topo['line'],topo['point']])
    edges = {'Queen':queen, 'Queen-like':np.vstack([queen,topo['overlap'],topo['intersects_zero_area_without_touches']])}
    definitions = {'Queen':'Exact touches: shared line or point', 'Queen-like':'Intersects: includes overlaps and numerical zero-area intersections'}
    ties, directed = {}, {}
    for k in (4,8):
        name=f'KNN{k}'
        order = np.argsort(distances,axis=1,kind='stable')  # geography is ordered by village ID
        left = np.repeat(np.arange(len(ids)),k)
        right = order[:,:k].ravel()
        directed[name] = np.column_stack([left,right])
        edges[name] = np.unique(np.sort(directed[name],axis=1),axis=0)
        ties[name] = ids[distances[np.arange(len(ids)),order[:,k-1]] == distances[np.arange(len(ids)),order[:,k]]].tolist()
        definitions[name] = f'{k} EPSG:3826 Euclidean nearest interior representative points, stable ID tie break; union symmetrization'
    matrices = {name:adjacency(pairs,len(ids)) for name,pairs in edges.items()}
    summaries = {}
    for name,a in matrices.items():
        i,j = edges[name].T
        d = distances[i,j]
        summaries[name] = graph_summary(a,ids) | {'definition':definitions[name], 'distance_m':{
            'min':d.min(),'median':np.median(d),'mean':d.mean(),'p95':np.quantile(d,.95),'max':d.max()},
            'directed_before_union':len(directed[name]) if name in directed else None,
            'cutoff_tied_ids':ties.get(name,[])}
        audit.require(summaries[name]['symmetric'] and summaries[name]['self_links']==0,'Graph contract')
    city = shapely.union_all(geom)
    quality = {'crs':'EPSG:3826','unit':'metre','village_count':len(ids),'district_count':geography.district.nunique(),
               'types':geography.geom_type.value_counts().to_dict(),'invalid':int((~geography.is_valid).sum()),
               'empty':int(geography.is_empty.sum()), 'polygon_holes':int(sum(len(p.interiors) for g in geom for p in shapely.get_parts(g))),
               'dissolved_components':len(shapely.get_parts(city)),
               'dissolved_holes':int(sum(len(p.interiors) for p in shapely.get_parts(city))),
               'positive_overlap_area_max_m2':max(topo['overlap_m2'],default=0),
               'sum_area_minus_union_m2':float(geography.area.sum()-city.area)}
    weights = {'village_id_order':ids.tolist(),'normalization':'Binary original adjacency. On an induced subgraph weight = 1 / current row degree, zero for isolates.',
               'representative_points_m':xy.tolist(), 'diagnostics':summaries,
               'undirected_edges':{key:ids[val].tolist() for key,val in edges.items()},
               'directed_knn_before_union':{key:ids[val].tolist() for key,val in directed.items()},
               'pair_classification':{k:ids[v].tolist() for k,v in topo.items() if k!='overlap_m2'},
               'positive_overlap_pair_m2':topo['overlap_m2'].tolist()}
    return matrices, weights, quality


def row_standardized(a):
    d = np.asarray(a.sum(axis=1)).ravel()
    inverse = np.divide(1.,d,out=np.zeros_like(d,dtype=float),where=d!=0)
    w = diags(inverse) @ a
    audit.require(np.allclose(np.asarray(w.sum(axis=1)).ravel(),d>0),'Row weights')
    return w


def moran(x, original, ids, eligible=None, permutations=0):
    keep = np.flatnonzero(np.isfinite(x) if eligible is None else np.isfinite(x) & eligible)
    induced = original[keep,:][:,keep]
    info = graph_summary(induced,ids[keep])
    active = np.flatnonzero(induced.getnnz(axis=1)>0)
    keep = keep[active]
    x = x[keep]
    n = len(x)
    w = row_standardized(induced[active,:][:,active]) if n else csr_matrix((0,0))
    sw = float(w.sum())
    z = x-x.mean() if n else x
    denom = float(z@z)
    valid = n >= 3 and sw>0 and denom>0
    expectation = -1/(n-1) if n>1 else None
    lag = w@x
    value = float(n/sw*(z@(w@z))/denom) if valid else None
    result = info | dict(n=n, spatial_weight_sum=sw, I=value, expected=expectation,
                         reason=None if valid else 'constant, insufficient N or no edges', permutations=0)
    if permutations and valid:
        rng = np.random.default_rng(SEED)
        ref = np.empty(permutations)
        for p in range(permutations):
            sample = rng.permutation(z)
            ref[p] = n/sw*(sample@(w@sample))/denom
        result |= dict(permutations=permutations,seed=SEED,perm_mean=ref.mean(),perm_sd=ref.std(ddof=1),
                       extreme_count=int((np.abs(ref-expectation)>=abs(value-expectation)).sum()),
                       perm_p=(1+(np.abs(ref-expectation)>=abs(value-expectation)).sum())/(permutations+1),
                       perm_q025=np.quantile(ref,.025),perm_q975=np.quantile(ref,.975))
    return result, (ids[keep], x, lag)


def district_profiles(groups, contracts, districts):
    profiles, decomposition = [], []
    for period in PERIODS:
        frame = groups['S0',period]
        for name, contract in contracts.iterrows():
            x = array(frame[name]); grand = np.nanmean(x)
            within = between = 0.
            counts = {}
            for district in sorted(districts.unique()):
                subset = frame.loc[districts.eq(district)]
                p = array(subset[name].dropna())
                numerator = int(subset[contract.numerator].sum())
                denominator = int(subset[contract.denominator].sum())
                mean = p.mean() if len(p) else None
                profiles.append(dict(period=period,district=district,feature=name,villages=len(subset),valid=len(p),
                                     observed=int(subset[COUNT].sum()),numerator=numerator,denominator=denominator,
                                     mean=mean,median=np.median(p) if len(p) else None,
                                     iqr=np.quantile(p,.75)-np.quantile(p,.25) if len(p) else None,
                                     weighted=numerator/denominator if denominator else None))
                counts[district] = len(p)
                if len(p):
                    within += ((p-mean)**2).sum()
                    between += len(p)*(mean-grand)**2
            total = np.nansum((x-grand)**2)
            audit.require(np.isclose(total,within+between,rtol=0,atol=1e-12),'Sum of squares identity')
            if period=='Pooled' and name!=STRICT:
                decomposition.append(dict(feature=name,total=total,within=within,between=between,
                                          between_share=between/total if total else None,valid=int(np.isfinite(x).sum()),
                                          district_valid_counts=counts,identity_error=total-within-between))
    return profiles,decomposition


def summary(values):
    vals = array(values.dropna())
    return dict(valid=len(vals),missing=int(values.isna().sum()),zero=int((vals==0).sum()),
                min=vals.min() if len(vals) else None, median=np.median(vals) if len(vals) else None,
                mean=vals.mean() if len(vals) else None, p95=np.quantile(vals,.95) if len(vals) else None,
                max=vals.max() if len(vals) else None)


def threshold_diagnostics(groups, sets, contracts, geography, matrices, prior_eligibility):
    ids = geography.index.to_numpy()
    area = array(geography.area_km2)
    district_names = geography.district.unique()
    selection, by_district, low, thresholds, binary = [],[],[],[],[]
    prior = pd.DataFrame(prior_eligibility['eligibility'])
    for period in PERIODS:
        frame = groups['S0',period]
        for name, contract in contracts.iterrows():
            den = frame[contract.denominator]
            low.append(dict(period=period,feature=name,**summary(den),
                            zero_ids=den.index[den.eq(0)].tolist(),extreme_ids=den.index[den.between(1,4)].tolist()))
        for policy in ('A1','A2'):
            names = sets[policy]
            minimum = frame[contracts.loc[names,'denominator'].tolist()].min(axis=1,skipna=False)
            if period != '2025':
                for graph,a in matrices.items():
                    diagnostic,_ = moran(array(minimum.between(1,4).astype(int)),a,ids)
                    binary.append(dict(period=period,policy=policy,weight=graph,definition='Minimum denominator 1–4',
                                       positive_ids=ids[minimum.between(1,4)].tolist(),**diagnostic))
            baseline = {}
            for t in THRESHOLDS:
                mask = audit.eligibility(frame,names,contracts.reset_index(),t,'B_min_denominator').to_numpy(bool)
                count_only = audit.eligibility(frame,names,contracts.reset_index(),t,'A_count_only').to_numpy(bool)
                count_valid = audit.eligibility(frame,names,contracts.reset_index(),t,'A_count_valid').to_numpy(bool)
                obs = int(frame.loc[mask,COUNT].sum()); all_obs = int(frame[COUNT].sum())
                record = dict(period=period,policy=policy,threshold=t,retained_ids=ids[mask].tolist(),
                              villages=int(mask.sum()),observed=obs,village_share=mask.mean(),accident_share=obs/all_obs,
                              retained_area_km2=area[mask].sum(),excluded_area_km2=area[~mask].sum(),area_share=area[mask].sum()/area.sum(),
                              excluded_area_share=area[~mask].sum()/area.sum(),
                              count_only_symmetric_difference_ids=ids[mask^count_only].tolist(),
                              count_valid_symmetric_difference_ids=ids[mask^count_valid].tolist(),
                              density_retained=summary(frame.loc[mask,'population_density']),
                              density_excluded=summary(frame.loc[~mask,'population_density']),graphs={})
                key = prior[(prior.specification=='S0') & (prior.period==period) & (prior.feature_set==policy) &
                            (prior.threshold==t) & (prior.definition=='B_min_denominator')]
                audit.require(len(key)==1 and int(key.iloc[0].retained_N)==mask.sum() and
                              int(key.iloc[0].retained_accidents)==obs,'Unit 3.1 threshold mismatch')
                for district in sorted(district_names):
                    district_mask = geography.district.eq(district).to_numpy(bool)
                    remaining = mask & district_mask
                    dob = int(frame.loc[remaining,COUNT].sum()); total = int(frame.loc[district_mask,COUNT].sum())
                    by_district.append(dict(period=period,policy=policy,threshold=t,district=district,
                                            retained=int(remaining.sum()),villages=int(district_mask.sum()),
                                            village_share=remaining.sum()/district_mask.sum(),observed=dob,
                                            total_observed=total,accident_share=dob/total if total else None,
                                            area_share=area[remaining].sum()/area[district_mask].sum()))
                loc = np.flatnonzero(mask)
                for graph,a in matrices.items():
                    record['graphs'][graph] = graph_summary(a[loc,:][:,loc],ids[loc])
                    if period=='2025':
                        continue
                    for name in contracts.index:
                        result,_ = moran(array(frame[name]),a,ids,mask)
                        if t==0:
                            baseline[graph,name] = result['I']
                        base = baseline[graph,name]
                        result['delta_from_t0'] = result['I']-base if result['I'] is not None and base is not None else None
                        thresholds.append(dict(period=period,policy=policy,threshold=t,weight=graph,feature=name,**result))
                selection.append(record)
    return dict(selection=selection,selection_district=by_district,denominators=low,threshold_moran=thresholds,low_indicator_moran=binary)


def spatial_statistics(groups, contracts, matrices, ids):
    results, lags = [],[]
    cohorts = [('S0',p) for p in PERIODS] + [(s,'Pooled') for s in ('S1','S2','S3')]
    for spec,period in cohorts:
        main = (spec,period)==('S0','Pooled')
        for weight,a in matrices.items():
            for name in contracts.index:
                result, (lag_ids,x,lag) = moran(array(groups[spec,period][name]),a,ids,
                                                 permutations=PERMUTATIONS if main and weight=='Queen' else 0)
                if main and weight=='Queen' and name in LAG_FEATURES:
                    z = x-x.mean()
                    slope = float(z@(lag-x.mean())/(z@z))
                    audit.require(np.isclose(slope,result['I']) and np.isclose(result['spatial_weight_sum'],len(x)), 'Lag slope identity')
                    lags.append(dict(feature=name,ids=lag_ids.tolist(),x=x.tolist(),lag=lag.tolist(),center=x.mean(),slope=slope))
                results.append(dict(spec=spec,period=period,weight=weight,feature=name,**result))
    family = sorted((r for r in results if r['permutations'] and r['feature']!=STRICT),key=lambda r:r['perm_p'])
    audit.require(len(family)==9,'BH family definition')
    best=1.
    for rank in range(len(family),0,-1):
        record=family[rank-1]
        best=min(best,record['perm_p']*len(family)/rank)
        record['bh_q']=best
    return results,lags


def delta_analysis(groups, contracts, sets, geography):
    ids = geography.index.to_numpy()
    points = geography.representative_point()
    profile = geography[['district','village']].copy()
    profile['x_m'],profile['y_m'] = points.x,points.y
    comparisons = [(f'{s}-S0',groups['S0','Pooled'],groups[s,'Pooled']) for s in ('S1','S2','S3')]
    comparisons.append(('2025-2024',groups['S0','2024'],groups['S0','2025']))
    details,districts,overall = [],[],[]
    magnitude = [1e-12,.01,.05,.10,.20,float('inf')]
    count_magnitude = [0,1,5,10,20,float('inf')]
    scopes = {'all':np.ones(len(ids),bool)} | {district:geography.district.eq(district).to_numpy(bool) for district in sorted(geography.district.unique())}
    for key,base,alt in comparisons+[('broad-strict',groups['S0','Pooled'],groups['S0','Pooled'])]:
        names = [BROAD] if key=='broad-strict' else list(contracts.index)+[COUNT,'min_A1','min_A2']
        for name in names:
            if name.startswith('min_'):
                denom = contracts.loc[sets[name[-2:]],'denominator'].tolist()
                before = base[denom].min(axis=1,skipna=False); after = alt[denom].min(axis=1,skipna=False)
                before_den,after_den = before,after
            else:
                before_name = STRICT if key=='broad-strict' else name
                before,after = base[before_name],alt[name]
                before_den = base[contracts.loc[before_name,'denominator']] if before_name in contracts.index else base[COUNT]
                after_den = alt[contracts.loc[name,'denominator']] if name in contracts.index else alt[COUNT]
            if key=='broad-strict':
                audit.require(before_den.eq(after_den).all() and after.ge(before).all(),'Intersection containment')
            diff = array(after)-array(before)
            vals = pd.DataFrame(dict(comparison=key,feature=name,village_id=ids,before=array(before),after=array(after),
                                     before_n=array(before_den),after_n=array(after_den),before_obs=array(base[COUNT]),
                                     after_obs=array(alt[COUNT]),delta=diff,absolute=np.abs(diff)),index=profile.index).join(profile)
            records = vals.to_dict('records')
            details.extend(records)
            bounds = magnitude if name in contracts.index else count_magnitude
            for district,mask in scopes.items():
                valid = np.flatnonzero(mask & np.isfinite(diff))
                dist = np.abs(diff[valid]); signed=diff[valid]
                top = valid[np.argmax(dist)] if len(valid) else None
                counts = [int((dist<=bounds[0]).sum())]+[int(((dist>lo)&(dist<=hi)).sum()) for lo,hi in zip(bounds,bounds[1:])]
                row = dict(comparison=key,feature=name,district=district,valid=len(valid),missing=int(mask.sum())-len(valid),
                           mean_delta=signed.mean() if len(valid) else None,median_delta=np.median(signed) if len(valid) else None,
                           mean_abs=dist.mean() if len(valid) else None,p95_abs=np.quantile(dist,.95) if len(valid) else None,
                           max_abs=dist.max() if len(valid) else None,top_village=records[top] if top is not None else None,
                           magnitude_bin_upper=bounds[:-1]+[None],magnitude_counts=counts)
                (overall if district=='all' else districts).append(row)
    return dict(deltas=details,delta_summary=overall,delta_district=districts)


def compute(registry, geography, groups, prior_eligibility):
    sets = registry['candidate_feature_sets']
    contracts = audit.ratio_contracts(registry).set_index('feature')
    matrices,weights,quality = graphs(geography)
    ids = geography.index.to_numpy()
    profiles,decomposition = district_profiles(groups,contracts,geography.district)
    statistics,lags = spatial_statistics(groups,contracts,matrices,ids)
    pool = groups['S0','Pooled']
    entries = {e['column_name']:e for e in registry['features']}
    # Explicit presentation scope, validated against the registry rather than renaming its fields.
    external = ['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio',
                *[stem+'_observed_share' for stem in ('residential','commercial','industrial','educational','park_green')],*QUALITY]
    for name in external+C_FIELDS:
        audit.require(name in entries and name in pool,name)
    damage_quality = [f'{p}_{s}' for p in ('injuries','fatalities_source','fatalities_2_30d')
                      for s in ('valid_accident_count','missing_accident_count','partial_missing_flag')]
    r20 = ['r20_true_count','r20_false_count','r20_unknown_count','r20_retained_accident_count',
           'r20_excluded_accident_count','r20_excluded_injuries_observed_sum','r20_excluded_fatalities_source_observed_sum',
           'r20_excluded_fatalities_2_30d_observed_sum']
    district_shapes = geography.district.value_counts().sort_index().to_dict()
    metadata = dict(geography=quality,district_villages=district_shapes,ratio_contracts=contracts.reset_index().to_dict('records'),
                    candidate_sets={key:sets[key] for key in ('A1','A2')},
                    route_b='2024-only method diagnostics; 2025 and pooled are descriptive, no feedback; fixed geometry is not a certified pre-2024 map',
                    s2_s3='Common village IDs on fixed display frame; historical specification geometry not replaced',
                    zero_status=['valid zero','zero effective denominator','missing ratio with positive or missing denominator','geography inapplicable'],
                    permutations={'seed':SEED,'count':PERMUTATIONS,'p':'(1 + number of |Iperm + 1/(n-1)| >= |Iobs + 1/(n-1)|) / (R+1)',
                                  'bh_family':'Nine A2 features, S0 Pooled, Queen; strict reported separately',
                                  'limitation':'Heterogeneous effective denominators and dependence can violate exchangeability'},
                    district_ss='Village equal weight; between uses district valid village counts; no inference',
                    isolation='For every feature and eligible set induce original graph; remove isolates before Moran I and row-standardize; no KNN refit')
    inventory = [dict(spec=s,period=p,villages=len(f),observed=int(f[COUNT].sum()),complete_A1=int(f[sets['A1']].notna().all(axis=1).sum()),
                      complete_A2=int(f[sets['A2']].notna().all(axis=1).sum())) for (s,p),f in groups.items()]
    quality_villages = geography[['district','village','area_km2']].reset_index()
    quality_villages['interior_holes'] = [sum(len(p.interiors) for p in shapely.get_parts(g)) for g in geography.geometry]
    extremes = []
    for period in PERIODS:
        frame=groups['S0',period]
        for feature,contract in contracts.iterrows():
            den=frame[contract.denominator]
            for vid in den.index[den.le(4)]:
                extremes.append(dict(period=period,feature=feature,village_id=vid,district=geography.loc[vid,'district'],
                                     village=geography.loc[vid,'village'],observed=frame.at[vid,COUNT],denominator=den[vid],
                                     numerator=frame.at[vid,contract.numerator],ratio=frame.at[vid,feature]))
    tables = dict(metadata=metadata,samples=inventory,geometry_villages=quality_villages.to_dict('records'),
                  district_profiles=profiles,decomposition=decomposition,moran=statistics,lags=lags,extreme_villages=extremes,
                  external_summary={name:summary(pool[name]) for name in external},external_fields=external,
                  burden_summary={name:summary(pool[name]) for name in C_FIELDS+damage_quality+r20},
                  burden_quality=pool[C_FIELDS+damage_quality+r20].reset_index().to_dict('records'))
    tables |= threshold_diagnostics(groups,sets,contracts,geography,matrices,prior_eligibility)
    tables |= delta_analysis(groups,contracts,sets,geography)
    tables['method_candidates'] = method_candidates(tables)
    return tables,weights


def method_candidates(tables):
    primary = [r for r in tables['moran'] if r['spec']=='S0' and r['period']=='Pooled' and r['weight']=='Queen']
    top = max((r for r in primary if r['feature']!=STRICT),key=lambda r:r['I'])
    spread = max(tables['decomposition'],key=lambda r:r['between_share'])
    coverage = next(r for r in tables['selection'] if r['period']=='Pooled' and r['policy']=='A2' and r['threshold']==50)
    binary = next(r for r in tables['low_indicator_moran'] if r['period']=='Pooled' and r['weight']=='Queen' and r['policy']=='A2')
    deltas = [r for r in tables['delta_summary'] if r['comparison']=='S1-S0' and r['feature'].endswith('_ratio')]
    large = max(deltas,key=lambda r:r['max_abs'])
    values = [r['I'] for r in tables['moran'] if r['spec']=='S0' and r['period']=='Pooled' and r['feature']==top['feature']]
    return [
        {'question':'事故空間異質性', 'evidence':f"最大區間 SS 占比 {spread['between_share']:.1%}（{spread['feature']}）", 'candidate':'保留行政里層級，並列區內與區間描述。'},
        {'question':'各特徵空間自相關', 'evidence':f"主要比例最大 Queen I={top['I']:.3f}（{top['feature']}）", 'candidate':'解讀逐特徵強度；探索性 p 值與效應量分列。'},
        {'question':'權重定義敏感性', 'evidence':f"該特徵四權重 I 範圍 {min(values):.3f} 至 {max(values):.3f}", 'candidate':'並列接觸與 KNN 診斷，保留取樣變動與權重原始定義。'},
        {'question':'低分母空間分布', 'evidence':f"A2 分母 1–4 有 {len(binary['positive_ids'])} 里，Queen 指標 I={binary['I']:.3f}", 'candidate':'以地圖和二值描述互補，注意罕見標記。'},
        {'question':'排除後地理代表性', 'evidence':f"A2 ≥50 保留 {coverage['villages']} 里，面積 {coverage['area_share']:.1%}、觀測 {coverage['accident_share']:.1%}", 'candidate':'將區域、面積、人口密度及連通性代價並列評估。'},
        {'question':'比例估計', 'evidence':'有效分母 1–4 的極端比例與門檻誘導圖有明示診斷。', 'candidate':'Unit 3.5 比較原比例與候選平滑及可靠度口徑。'},
        {'question':'逐里配對風險', 'evidence':f"S1−S0 比例最大絕對差 {large['max_abs']:.1%}，{large['top_village']['district']}{large['top_village']['village']}", 'candidate':'按里碼、分子分母與原事故數查閱逐里表。'},
        {'question':'未來群組地圖', 'evidence':'連接關係依權重改變，行政區內外異質性並存。', 'candidate':'保留非空間限制 K-means；地圖供解讀，座標、空間滯後、環境及負擔置於模型輸入之外。'},
        {'question':'群間比較與空間相依', 'evidence':'異質分母和鄰接關係會影響交換性。', 'candidate':'保留空間相依限制；A1 主候選、A2 補充、PCA 較低優先；各項政策待審查。'},
    ]


def save(root, versions, tables, weights):
    out = Path(root)/ASSETS
    out.mkdir(parents=True,exist_ok=True)
    for name,data in [('spatial_tables.json',{'versions':versions,'tables':tables}),('spatial_weights.json',weights)]:
        (out/name).write_text(json.dumps(audit.clean(data),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8')
