"""Profile the ten frozen Taipei partitions and their existing Ward alternatives."""

import argparse
from importlib.metadata import version
from pathlib import Path
import platform

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.stats import rankdata

import taipei_cluster_stability_algorithm_comparison_support as prior
import taipei_k_selection_cluster_validation_support as selection
import validate_taipei_profiling_execution as gate

s, OUT = gate.s, gate.OUT
NUM = selection.NUM
WEIGHTS = Path('finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json')
FEATURE_NAMES = ['早尖峰','晚尖峰','深夜','週末','路口附近','追撞','側撞','人車碰撞代理']
SHORT_EN = ['morning peak','evening peak','late night','weekend','intersection vicinity',
            'rear-end','side collision','pedestrian collision proxy']
GRAPH_SCOPE = 'Unit 3.4 fixed exact-touch Queen graph; binary undirected, no fitted spatial clustering'
PURPOSE = {'A-M03-K3':'主要多面向候選','A-M04-K2':'主要高穩定性候選','A-M03-K2':'兩群多面向對照',
           'A-M04-K3':'三群區塊等權對照','B-M04-K2':'2024 主要高穩定性候選','B-M03-K2':'2024 多面向對照',
           'B-M04-K3':'2024 三群區塊等權對照'}


def geo_contract(root, loaded):
    g = loaded['geo'][['CPTID','district','village','area_km2','geometry']].copy().rename(
        columns={'CPTID':'district_id','district':'district_name','village':'village_name'})
    edges = s.read(root/WEIGHTS)
    s.require(g.crs.to_epsg()==3826 and len(g)==456 and g.index.is_unique and g.district_id.nunique()==12 and
              g.groupby('district_id').district_name.nunique().eq(1).all() and
              g.groupby('district_name').district_id.nunique().eq(1).all() and
              np.isclose(g.area_km2.sum(),g.geometry.area.sum()/1e6,rtol=0,atol=1e-9),
              'Frozen geography contract')
    s.require(g.index.tolist()==edges['village_id_order'] and WEIGHTS.as_posix() in loaded['info']['handoff'],
              'Fixed Queen village order and version')
    ix={v:i for i,v in enumerate(g.index)}
    q=np.array([(ix[a],ix[b]) for a,b in edges['undirected_edges']['Queen']],dtype=int)
    s.require((q[:,0]!=q[:,1]).all() and len(np.unique(np.sort(q,axis=1),axis=0))==len(q),'Queen edges unique')
    a,b=q.T
    adj=csr_matrix((np.ones(2*len(q),dtype=int),(np.r_[a,b],np.r_[b,a])),shape=(len(g),len(g)))
    return g,q,adj


def distribution(x):
    d=selection.distribution(x)
    if d['n']:
        d['iqr']=d['p75']-d['p25']
    return d


def source_records(root):
    ready, loaded, matrices, table, stability=gate.validate(root)
    g,edges,adj=geo_contract(root,loaded)
    folder=root/gate.previous.previous.OUT
    meta=s.read(folder/'k_search_model_registry.json')['models']
    center=s.read(folder/'k_search_cluster_centers.json')
    metric=s.read(folder/'k_selection_metrics.json')['models']
    features=loaded['catalog']['feature_sets']['A1']
    raw=pd.read_csv(folder/'k_search_cluster_assignments.csv.gz',dtype={'village_id':str,'period':str})
    quality=selection.baseline.quality_inputs(root,loaded,features)
    sources={'ready':ready,'geo':g,'edges':edges,'adjacency':adj,'features':features,
             'meta':meta,'centers':center,'metrics':metric,'matrix_manifest':matrices,
             'matrices':table,'parameters':loaded['parameters']['parameters'],'quality':quality,'assignments':raw,
             'stability':stability}
    return sources


def refs_for_route(root, route, data):
    out=root/gate.previous.OUT/prior.CUTS[route]
    village=pd.read_csv(out/'village_level_stability.csv',dtype={'village_id':str})
    ward_ref=s.read(out/'ward_model_registry.json')
    ward_labels=pd.read_csv(out/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},
                          usecols=['experiment_id','village_id','original_label','reference_label','aligned_label'])
    ward_labels=ward_labels[ward_labels.experiment_id.str.endswith('-ward_full-00')]
    models={}
    for pipe,ks in gate.previous.MODEL_K[route].items():
        for k in ks:
            mid=f'{route}-{pipe}-K{k}'
            m=data['meta'][mid]; fp=data['matrix_manifest'][m['matrix_key']]
            ref=data['assignments'][data['assignments'].model_id==mid].set_index('village_id')
            X=data['matrices'][m['matrix_key']]
            p=data['parameters'][m['parameter_id']]
            period=gate.previous.PERIODS[route]
            q=data['quality'][period]
            cz=np.asarray(data['centers'][mid]['space_model'])
            y=ref.original_label.to_numpy(int)
            z=X.to_numpy(float)
            linkage_id=mid+'-ward_full-00'
            w=ward_labels[ward_labels.experiment_id==linkage_id].set_index('village_id')
            wr=ward_ref[linkage_id]
            wy=w.original_label.to_numpy(int)
            st=data['stability']['routes'][route]['models'][mid]
            sv=village[(village.candidate_model_id==mid)&(village.family=='fixed')].set_index('village_id')
            i=data['metrics'][mid]
            s.require(ref.index.is_unique and w.index.is_unique and sv.index.is_unique and m['status']=='verified' and m['k']==m['effective_k']==np.unique(y).size==k and m['period']==period and
                      m['matrix_sha256']==fp['sha256'] and m['parameter_id']==fp['parameter_id'] and
                      np.array_equal(ref.index,X.index) and np.array_equal(ref.index,q['ids']) and
                      ref.index.tolist()==m['fitting_village_ids'] and np.array_equal(ref.index,data['geo'].index) and
                      ref.eligible.all() and np.array_equal(y,sv.loc[ref.index].reference_label) and
                      np.array_equal(w.index,ref.index) and np.array_equal(w.reference_label,y) and
                      wr['input_village_order']==m['fitting_village_ids'] and wr['matrix_sha256']==m['matrix_sha256'] and
                      wr['effective_k']==np.unique(wy).size==k and
                      np.allclose(z,((q['candidates']['compatible']-p['centers'])/p['scales'])*p['root_weights'],**NUM) and
                      np.allclose(cz,np.stack([z[y==g].mean(0) for g in range(k)]),**NUM) and
                      i['sizes']==np.bincount(y).tolist()==st['internal']['sizes'] and
                      np.allclose([i['silhouette']['mean'],i['ch'],i['db'],m['inertia']],
                                  [ref.silhouette.mean(),st['internal']['ch'],st['internal']['db'],np.square(z-cz[y]).sum()],**NUM) and
                      np.isclose(wr['kmeans_agreement']['ari'],st['ward_agreement']['ari'],**NUM),'Reference model audit '+mid)
            models[mid]={'meta':m,'parameters':p,'raw':q,'labels':y,'matrix':z,'fitted_centers':cz,
                         'reference':ref,'stability':sv.loc[ref.index],'unit42':i,'unit43':st,
                         'ward':{'registry':wr,'labels':wy,'alignment':w.aligned_label.to_numpy(int)}}
    return models


def group_stats(data, g, raw, sz, mn, rho):
    n=int(g.sum())
    numerator=raw['x'][g].sum(0); denom=raw['n'][g].sum(0)
    geodata=data.iloc[g]
    return {'count':n,'village_share':n/len(data),'area_km2':float(geodata.area_km2.sum()),
            'area_share':float(geodata.area_km2.sum()/data.area_km2.sum()),
            'district_counts':geodata.district_id.value_counts().sort_index().to_dict(),
            'observed_accidents_context_only':int(geodata.observed_accident_count.sum()),
            'numerator_sum':numerator.tolist(),'valid_denominator_sum':denom.tolist(),
            'equal_village_mean':np.mean(raw['raw'][g],axis=0).tolist(),
            'weighted_ratio':np.divide(numerator,denom,out=np.full(8,np.nan),where=denom>0).tolist(),
            'smoothed_mean':np.mean(sz[g],axis=0).tolist(),
            'raw_statistics':[distribution(raw['raw'][g,j]) for j in range(8)],
            'minimum_denominator':distribution(mn[g]),'low_denominator_lt5':int((mn[g]<5).sum()),
            'low_denominator_lt10':int((mn[g]<10).sum()),
            'village_assignment_stability':distribution(rho[g]),'n_valid_villages':n}


def village_profiles(mid, ref, geodata, features):
    base=geodata.drop(columns='geometry')
    raw, meta=ref['raw'],ref['meta']
    assignments, stability=ref['reference'],ref['stability']
    f=base.assign(model_id=mid,route=meta['route'],pipeline=meta['candidate_id'],period=meta['period'],k=meta['k'],
                  label=ref['labels'],eligible=assignments.eligible,observed_accident_count=raw['accidents'],
                  reference_silhouette=assignments.silhouette,reference_margin=assignments.absolute_margin,
                  minimum_valid_denominator=raw['n'].min(1),max_wilson_width=raw['wilson'].max(1),
                  inclusion_count=stability.included,aligned_count=stability.valid_aligned,agreement_count=stability.reference_agreements,
                  assignment_stability=stability.stability,assignment_stability_valid=stability.stability_on_valid,
                  original_ward_label=ref['ward']['labels'],aligned_ward_label=ref['ward']['alignment'])
    margin=f.reference_margin.quantile(.1)
    f=f.assign(stability_lt075=f.assignment_stability.lt(.75),stability_lt090=f.assignment_stability.lt(.9),
               margin_bottom_decile=f.reference_margin.le(margin),silhouette_negative=f.reference_silhouette.lt(0),
               denominator_lt5=f.minimum_valid_denominator.lt(5),denominator_lt10=f.minimum_valid_denominator.lt(10))
    sets={'raw':raw['raw'],'x':raw['x'],'n':raw['n'],'smooth':raw['candidates']['compatible'],
          'standard':ref['matrix']/ref['parameters']['root_weights'],'model':ref['matrix'],
          'wilson_width':raw['wilson']}
    for prefix,mat in sets.items():
        for j,name in enumerate(features):
            f[f'{prefix}_{name}']=mat[:,j]
    return f.reset_index(), float(margin)


def feature_contrasts(raw, y, standardized, groups):
    values=raw['raw']
    city=np.mean(values,axis=0); sd=values.std(axis=0,ddof=1)
    group_means=[np.asarray(g['equal_village_mean']) for g in groups]
    diff_city=[{'label':g,'pp':(100*(avg-city)).tolist(),'city_sd_units':((avg-city)/sd).tolist()}
               for g,avg in enumerate(group_means)]
    key_comps=[]
    for g in range(len(groups)):
        for h in range(g+1,len(groups)):
            left,right=values[y==g],values[y==h]
            pooled=np.sqrt(((len(left)-1)*left.var(axis=0,ddof=1)+(len(right)-1)*right.var(axis=0,ddof=1))/
                           (len(left)+len(right)-2))
            diff=group_means[h]-group_means[g]
            bins=np.linspace(0,1,21)
            overlap=[float(np.minimum(np.histogram(left[:,j],bins)[0]/len(left),np.histogram(right[:,j],bins)[0]/len(right)).sum())
                     for j in range(8)]
            key_comps.append({'label_left':g,'label_right':h,'pp_right_minus_left':(100*diff).tolist(),
                              'pooled_within_sd_units':np.divide(diff,pooled,out=np.full(len(diff),np.nan),where=pooled>0).tolist(),
                              'raw_histogram_overlap':overlap,'directions_right_minus_left':np.sign(diff).tolist()})
    feature_values=[]
    for mat in (values,standardized):
        tss=np.square(mat-mat.mean(0)).sum(0)
        means=np.stack([mat[y==g].mean(0) for g in range(len(groups))])
        wss=np.square(mat-means[y]).sum(0)
        feature_values.append({'tss':tss.tolist(),'wss':wss.tolist(),'bss':(tss-wss).tolist(),
                               'bss_tss':np.divide(tss-wss,tss,out=np.full(8,np.nan),where=tss>0).tolist()})
    return {'city_equal_village_mean':city.tolist(),'city_raw_sd':sd.tolist(),'city_difference':diff_city,
            'pairs':key_comps,'raw_partition_variance':feature_values[0],
            'common_standard_smoothed_variance':feature_values[1],
            'overlap_definition':'Sum of min of two group histograms on 20 equal probability-scale bins; 0 means no shared bins, 1 identical bin shares.'}


def block_stats(x,y,k):
    _,_,total=selection.partition(x,y,k)
    rows={}
    for block,pos in selection.BLOCKS.items():
        _,_,d=selection.partition(x[:,pos],y,k)
        rows[block]=d|{'share_of_total_bss':d['bss']/total['bss']}
    s.require(all(np.isclose(sum(v[key] for v in rows.values()),total[key],**NUM) for key in ('tss','wss','bss')),
              'Common unweighted variance decomposition')
    return {'total':total,'blocks':rows,'space':'route-specific fixed unweighted StandardScaler, shared by M03 and M04'}


def geography(frame,y,edges,adj,k,spatial=True):
    groups=np.bincount(y,minlength=k)
    joint = []
    for did, df in frame.groupby('district_id',sort=True):
        same=np.bincount(df.label.to_numpy(int),minlength=k)
        p=same/same.sum()
        h=-np.sum(p[p>0]*np.log(p[p>0]))
        for label in range(k):
            area=float(df.loc[df.label==label,'area_km2'].sum())
            joint.append({'district_id':did,'district':df.district_name.iloc[0],'group':label,'n':int(same[label]),
                          'share_within_district':p[label],'share_of_group':same[label]/groups[label],
                          'area_km2':area,'district_area_share':area/df.area_km2.sum(),
                          'district_entropy':h,'district_normalized_entropy':h/np.log(k)})
    by_group={}
    if spatial:
        deg=np.asarray(adj.sum(axis=1)).ravel()
        n_same=(y[edges[:,0]]==y[edges[:,1]])
        for g in range(k):
            ix=np.flatnonzero(y==g)
            sub=adj[ix][:,ix]
            n,labs=connected_components(sub,directed=False)
            comps=[frame.iloc[ix[labs==i]].village_id.tolist() for i in range(n)]
            comps.sort(key=lambda v:(-len(v),v[0]))
            area_dist=sorted((e for e in joint if e['group']==g and e['n']>0),key=lambda e:(-e['n'],e['district_id']))
            hhi=float(sum(e['share_of_group']**2 for e in area_dist))
            by_group[str(g)]={'component_n':int(n),'components':comps,'largest_component_n':len(comps[0]),
                              'largest_component_share':len(comps[0])/len(ix),
                              'without_same_label_neighbor':frame.iloc[ix[np.asarray(sub.sum(axis=1)).ravel()==0]].village_id.tolist(),
                              'outside_largest_component':sum(map(len,comps[1:])), 'district_share_hhi':hhi,
                              'top_districts_by_n':area_dist[:3]}
        graph={'edge_n':len(edges),'same_label_edge_n':int(n_same.sum()),'same_label_edge_share':float(n_same.mean()),
               'label_size_baseline_agreement':float(np.sum(groups*(groups-1))/(len(y)*(len(y)-1))),
               'graph_isolated_ids':frame.loc[deg==0,'village_id'].tolist(),'definition':GRAPH_SCOPE,
               'groups':by_group}
    else:
        graph=None
    return {'district_group':joint,'adjacency':graph,'area_km2_city':float(frame.area_km2.sum()),
            'crs_epsg':3826,'area_definition':'Sum of frozen EPSG:3826 raw polygon areas; overlap/hole limitations retained.'}


def reliability(frame, k, margin):
    flags=['stability_lt075','stability_lt090','silhouette_negative','margin_bottom_decile','denominator_lt5','denominator_lt10']
    by={}
    X=frame[flags].to_numpy(int)
    intersection=X.T@X
    match={key:int(frame[key].sum()) for key in flags}
    partition= {key:frame.loc[frame[key],'village_id'].tolist() for key in flags}
    for g, group in frame.groupby('label'):
        by[str(g)]={'n':len(group),'flag_counts':{key:int(group[key].sum()) for key in flags},
                    'flag_shares':{key:float(group[key].mean()) for key in flags},
                    'stability':distribution(group.assignment_stability),'silhouette':distribution(group.reference_silhouette),
                    'margin':distribution(group.reference_margin),'wilson':distribution(group.max_wilson_width),
                    'denominator':distribution(group.minimum_valid_denominator)}
    return {'groups':by,'flags':flags,'flag_counts':match,'co_flags':intersection.tolist(),'flag_member_ids':partition,
            'within_model_margin_decile':margin,'stability_and_silhouette_spearman':
                float(np.corrcoef(rankdata(frame.assignment_stability),rankdata(frame.reference_silhouette))[0,1]),
            'special_villages':frame[frame.village_id.isin(prior.SPECIAL)][
                ['village_id','village_name','label','minimum_valid_denominator','reference_silhouette','reference_margin',
                 'assignment_stability','max_wilson_width']].to_dict('records'),
            'scope':'Descriptive flags, preserve all assignments; stability is agreement on previously sampled rows.'}


def ward_stats(ref, frame, groups, edges, adj, k):
    wr=ref['ward']['registry']
    y=ref['ward']['labels']
    raw=ref['raw']
    compare=wr['kmeans_agreement']
    mapping={int(a):b for a,b in compare['map_original_to_reference'].items()}
    s.require(np.array_equal([mapping.get(int(a),-1) for a in y],ref['ward']['alignment']), 'Frozen Ward alignment')
    baselines=[]
    for g in range(k):
        at=y==g
        avg=raw['raw'][at].mean(0); m=mapping[g]
        d=avg-groups[m]['equal_village_mean']
        baselines.append({'ward_label':g,'matched_kmeans_label':m,'count':int(at.sum()),
                          'raw_equal_village_mean':avg.tolist(),'raw_weighted_ratio':(raw['x'][at].sum(0)/raw['n'][at].sum(0)).tolist(),
                          'weighted_delta_pp_aligned':(100*(raw['x'][at].sum(0)/raw['n'][at].sum(0)-groups[m]['weighted_ratio'])).tolist(),
                          'raw_delta_pp_aligned':(100*d).tolist(),
                          'ward_vs_city_direction':np.sign(avg-raw['raw'].mean(0)).tolist(),
                          'kmeans_vs_city_direction':np.sign(np.array(groups[m]['equal_village_mean'])-raw['raw'].mean(0)).tolist()})
    return {'groups':baselines,'agreement':compare,'metrics':{n:wr['metric'][n] for n in ['silhouette','ch','db','sizes','wss']},
            'geography':geography(frame.assign(label=y),y,edges,adj,k),
            'scope':'Unit 4.3 saved Ward cuts and matching only; profile similarity does not establish membership equivalence.'}


def stable_profiles(ref, groups):
    st=ref['unit43']['families']['fixed']
    summary=st['profiles']
    by_group={}
    for g,node in summary['groups'].items():
        copied=node.copy()
        copied['reference_raw_equal_village_mean']=groups[int(g)]['equal_village_mean']
        copied['median_minus_reference_pp']=[100*(d['median']-b) for d,b in zip(node['raw_mean'],copied['reference_raw_equal_village_mean'])]
        copied['jaccard']=st['groups'][g]['jaccard']
        by_group[g]=copied
    return {'groups':by_group,'pair_raw_directions':summary['pair_raw_directions'],'samples':st['valid'],
            'ari':st['reference']['ari'],'definition':'Previously saved fixed-preprocessing draws. Resampling quantiles are descriptive.'}


def naming(mid, profiles, comparisons, blocks, stability, detailed):
    rows=[]
    city=np.asarray(comparisons['city_equal_village_mean'])
    sigma=np.asarray(comparisons['city_raw_sd'])
    location=blocks['blocks']['Location']['share_of_total_bss']
    for g, group in enumerate(profiles):
        observed=np.asarray(group['equal_village_mean'])
        delta=observed-city
        order=np.argsort(-abs(np.divide(delta,sigma)),kind='stable')
        supporting=[]
        if detailed and location>=.60 and abs(delta[4])>=.05:
            chosen=[4]
        elif detailed:
            chosen=[]
            seen=set()
            for j in order:
                block=next(key for key,cols in selection.BLOCKS.items() if j in cols)
                sg=stability['groups'][str(g)]['raw_mean'][j]
                if (abs(delta[j])>=.02 and abs(delta[j]/sigma[j])>=.35 and
                    ((sg['p5']>city[j]) if delta[j]>0 else (sg['p95']<city[j])) and block not in seen):
                    chosen.append(int(j)); seen.add(block)
                if len(chosen)==2:
                    break
        else:
            chosen=[]
        if chosen:
            zh='、'.join(FEATURE_NAMES[j]+('比例偏高' if delta[j]>0 else '比例偏低') for j in chosen)+'型'
            en=', '.join(('Higher ' if delta[j]>0 else 'Lower ')+SHORT_EN[j]+' share' for j in chosen)
        else:
            zh=f'群組 {g}（暫無描述名）'; en=f'Cluster {g} (neutral ID)'
        for j in chosen or [int(order[0])]:
            qs=stability['groups'][str(g)]['raw_mean'][j]
            supporting.append({'feature_index':int(j),'named_feature':j in chosen,'raw_equal_village_mean':observed[j],
                               'city_mean':city[j],'contrast_pp':100*delta[j],
                               'smoothed_mean':group['smoothed_mean'][j],'weighted_ratio':group['weighted_ratio'][j],
                               'sample_p5':qs['p5'],'sample_p95':qs['p95']})
        contrary=next((int(j) for j in order if int(j) not in chosen),int(order[0]))
        rows.append({'model_id':mid,'original_label':g,'zh':zh,'en':en,'status':'provisional_pending_student_review',
                     'support':supporting,'counter_evidence':{'other_feature_index':contrary,
                     'other_feature_pp':100*delta[contrary],
                     'ward_ari_model_scope':'check candidate interpretation summary',
                     'jaccard_median':stability['groups'][str(g)]['jaccard']['median'],
                     'neutral_label_reason':'Supplementary high K or insufficient broad/robust deviation' if not chosen else None},
                     'limitations':'Names summarize Dataset A observations only. They describe relative proportions and preserve original IDs.'})
    return rows


def candidate_result(mid, model, sources, common):
    f, margin=village_profiles(mid,model,sources['geo'],sources['features'])
    raw,y=model['raw'],model['labels']
    k=model['meta']['k']
    smooth=raw['candidates']['compatible']
    p=model['parameters']
    transformed=selection.baseline.inverse(model['fitted_centers'],p)
    groups=[]
    for g in range(k):
        at=y==g
        row=group_stats(f,at,raw,smooth,f.minimum_valid_denominator.to_numpy(),f.assignment_stability.to_numpy())
        s.require(np.allclose(row['smoothed_mean'],transformed[g],**NUM),'Inverse matches smoothed means')
        row |= {'label':g,'center_model_space':model['fitted_centers'][g].tolist(),'center_inverse_proportion':transformed[g].tolist(),
                'raw_minus_smoothed_pp':(100*(np.array(row['equal_village_mean'])-row['smoothed_mean'])).tolist(),
                'denominator_weighted_minus_equal_pp':(100*(np.array(row['weighted_ratio'])-row['equal_village_mean'])).tolist()}
        groups.append(row)
    contrast=feature_contrasts(raw,y,common,groups)
    block=block_stats(common,y,k)
    stabil=stable_profiles(model,groups)
    geo=geography(f,y,sources['edges'],sources['adjacency'],k)
    rel=reliability(f,k,margin)
    ward=ward_stats(model,f,groups,sources['edges'],sources['adjacency'],k)
    names=naming(mid,groups,contrast,block,stabil,mid in PURPOSE)
    evidence={'model_id':mid,'route':model['meta']['route'],'purpose':PURPOSE.get(mid,'高解析度補充壓力測試'),
              'silhouette':model['unit42']['silhouette']['mean'],'ch':model['unit42']['ch'],'db':model['unit42']['db'],
              'fixed_subsample_ari':stabil['ari'],'weakest_group_jaccard':min(g['jaccard']['median'] for g in stabil['groups'].values()),
              'location_bss_share':block['blocks']['Location']['share_of_total_bss'],
              'block_bss_shares':{n:z['share_of_total_bss'] for n,z in block['blocks'].items()},
              'raw_feature_span_pp':(100*np.ptp(np.array([g['equal_village_mean'] for g in groups]),axis=0)).tolist(),
              'smoothed_span_pp':(100*np.ptp(np.array([g['smoothed_mean'] for g in groups]),axis=0)).tolist(),
              'ward_ari':ward['agreement']['ari'],'ward_nmi':ward['agreement']['nmi'],'min_cluster_n':min(g['count'] for g in groups),
              'negative_silhouette_n':rel['flag_counts']['silhouette_negative'],'stability_lt075_n':rel['flag_counts']['stability_lt075'],
              'same_label_edge_share':geo['adjacency']['same_label_edge_share'],
              'size_matched_baseline_edge_share':geo['adjacency']['label_size_baseline_agreement'],
              'geographic_note':'Exact-touch concentration and district diversity are descriptive. Static 456-village boundary and topology assumptions retained.',
              'naming_status':'provisional','names_with_feature_evidence':sum(bool(x['support'][0]['named_feature']) for x in names),
              'limitations':['Clustering inputs are also profiling features. Group separations are descriptive.',
                             'Weak Silhouette and Ward agreement allow continuous heterogeneity and model-specific borders.',
                             'Counts provide sample context and feature-specific denominators.'] }
    return dict(profile=groups,contrasts=contrast,blocks=block,stability=stabil,geography=geo,
                reliability=rel,ward=ward,naming=names,interpretation=evidence,frame=f,
                registry={k:model['meta'][k] for k in ('model_id','route','k','candidate_id','period','matrix_key','matrix_sha256',
                                                      'parameter_id','fitting_village_ids','feature_order','effective_k','status')})


EXPORTS={'profile':'cluster_profile_tables.json','contrasts':'cluster_feature_contrasts.json',
         'blocks':'cluster_block_diagnostics.json','stability':'cluster_profile_stability.json',
         'geography':'cluster_geographic_distribution.json','reliability':'cluster_village_reliability.json',
         'ward':'ward_profile_comparison.json','naming':'cluster_naming_proposals.json',
         'interpretation':'candidate_interpretation_summary.json','registry':'cluster_profile_registry.json'}


def run(root):
    root=Path(root).resolve()
    source=source_records(root)
    folder=root/OUT
    ready=source['ready']
    ready['negative_tests']=gate.negative(root)
    gate.previous.write_once(folder/'execution_readiness.json', ready)
    compiled={}
    for route in gate.previous.PERIODS:
        if route=='A':
            s.verify_file(folder/gate.FROZEN,frozen_bytes)
        print('Profiling',route,gate.previous.PERIODS[route],flush=True)
        refs=refs_for_route(root,route,source)
        common=refs[f'{route}-M03-K2']['matrix']
        items={mid:candidate_result(mid,r,source,common) for mid,r in refs.items()}
        if route=='B':
            record={'route':'B','period':'2024','frozen_before_route_a_interpretation':True,
                    'previous_route_b_stability_sha256':gate.FIXED43[
                        (gate.previous.OUT/'route_b_2024_stability_record.json').as_posix()],
                    'model_ids':list(items),'profiles':{m:d['profile'] for m,d in items.items()},
                    'interpretation':{m:d['interpretation'] for m,d in items.items()},
                    'names':{m:d['naming'] for m,d in items.items()},
                    'recommendation':'M04 K=2 for intersection-oriented description; M03 K=2 and M04 K=3 are comparative; higher K are stress tests.',
                    'limitations':['Only 2024 outcomes. Shared fixed geometry. No 2025 fitting or assignment.',
                                   'Single-feature dominance, relative shares, and low Ward agreement limit interpretation.']}
            record['canonical_sha256']=s.digest(s.prep.audit.clean(record))
            gate.previous.write_once(folder/gate.FROZEN,record)
            frozen_bytes=s.sha(folder/gate.FROZEN)
            print('2024-only evidence frozen:',frozen_bytes,flush=True)
        compiled.update(items)
    s.verify_file(folder/gate.FROZEN,frozen_bytes)
    for key,name in EXPORTS.items():
        s.write(folder/name,{mid:row[key] for mid,row in compiled.items()})
    frame=pd.concat([r['frame'] for r in compiled.values()],ignore_index=True)
    s.require(len(frame)==4560 and not frame.duplicated(['model_id','village_id']).any(),'Output skeleton')
    prior.gz_csv(folder/'cluster_village_profiles.csv.gz',frame)
    runtime={pkg:version(pkg) for pkg in ('numpy','pandas','scipy','geopandas','shapely','pyproj','matplotlib','scikit-learn')}
    manifest={'models':len(compiled),'detailed':sum(len(v) for v in gate.DETAILED.values()),
              'village_model_rows':len(frame),'features':source['features'],'files':list(EXPORTS.values())+['cluster_village_profiles.csv.gz'],
              'route_b_file_sha256':frozen_bytes,'route_b_canonical_sha256':s.read(folder/gate.FROZEN)['canonical_sha256'],
              'software':{'Python':platform.python_version()}|runtime,'final_k':None,'final_pipeline':None,
              'scope':'All original labels retained. Mode A; no model fitting or county boundary repairs.'}
    s.write(folder/'profile_run_summary.json',manifest)
    print(manifest,flush=True)
    return manifest


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    run(parser.parse_args().root)
