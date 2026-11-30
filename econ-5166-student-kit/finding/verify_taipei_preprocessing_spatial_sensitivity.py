"""Independent formulas, saved-output checks and three prespecified fixed-seed refits."""
from pathlib import Path
import argparse, itertools
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from scipy.sparse.csgraph import connected_components
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score,silhouette_samples,calinski_harabasz_score,davies_bouldin_score
from threadpoolctl import threadpool_limits
import taipei_preprocessing_spatial_sensitivity_support as study
s,OUT=study.s,study.OUT

def check(a,b,label):s.require(np.allclose(a,b,rtol=1e-8,atol=5e-10,equal_nan=True),label)

def align(a,b,k):
    table=np.zeros((k,k),int)
    for x,y in zip(a,b):table[x,y]+=1
    active_a=np.flatnonzero(table.sum(1));active_b=np.flatnonzero(table.sum(0))
    r,c=linear_sum_assignment(-table[np.ix_(active_a,active_b)])
    mapping={int(active_b[j]):int(active_a[i]) for i,j in zip(r,c) if table[active_a[i],active_b[j]]>0}
    aligned=np.array([mapping.get(int(x),-1) for x in b]);groups=[]
    for label in range(k):
        original=next((x for x,v in mapping.items() if v==label),None)
        left=a==label;right=b==original if original is not None else np.zeros(len(a),bool)
        both=(left&right).sum();n1,n2=left.sum(),right.sum()
        groups.append({'jaccard':both/(n1+n2-both) if n1 and n2 else None,
          'precision':both/n2 if n2 else None,'recall':both/n1 if n1 and n2 else None})
    return table,mapping,aligned,groups

def manual():
    cases=[]
    a=np.array([0,0,1,1]);b=1-a;t,m,y,g=align(a,b,2)
    s.require(np.array_equal(a,y) and adjusted_rand_score(a,b)==1 and all(v['jaccard']==1 for v in g),'label permutation');cases.append('label permutation')
    left=pd.Series([0,0,1],index=['a','b','c']);right=pd.Series([1,0,0],index=['b','c','d']);common=left.index.intersection(right.index)
    s.require(common.tolist()==['b','c'] and adjusted_rand_score(left.loc[common],right.loc[common])==1,'common sample policy');cases.append('different sample sets')
    t,m,y,g=align(np.array([0,0,1,1]),np.array([0,0,0,0]),3)
    s.require(t[2].sum()==0 and g[2]['jaccard'] is None and len(m)==1,'absent groups');cases.append('absent groups')
    # Unique perfect assignment needs a zero-overlap edge; positive-only map must leave one label unmapped.
    table=np.array([[3,2,0],[2,0,0],[0,0,1]])
    aa=[];bb=[]
    for i,j in itertools.product(range(3),repeat=2):aa +=[i]*table[i,j];bb +=[j]*table[i,j]
    # Explicit no-overlap mapping absence is also tested on a sparse rectangular active set.
    t,m,y,g=align(np.array([0,0,0,1]),np.array([0,1,2,2]),3)
    s.require((y<0).any() and len(m)<3,'unmapped labels');cases.append('unmapped labels')
    p=np.array([[.1,.5],[.3,.9]]);center=np.array([.2,.7]);scale=np.array([.1,.2]);w=np.array([2.,.5])
    z=(p-center)/scale*np.sqrt(w);check(z/np.sqrt(w)*scale+center,p,'inverse frozen preprocessing');cases.append('fixed transform')
    weight=np.r_[np.full(4,7/8),np.full(3,7/6)]
    check([weight[:4].sum(),weight[4:].sum(),weight.sum()],[3.5,3.5,7],'seven dimension weighting');cases.append('seven-dimensional weighting')
    numerator=np.array([1.,9.]);den=np.array([2.,10.]);check([(numerator/den).mean(),numerator.sum()/den.sum()],[.7,10/12],'weighted proportions');cases.append('feature-specific denominator weighting')
    return cases

def verify(root,do_refit=True):
    root=Path(root).resolve();study.gate.verify44(root);gate=study.gate.authorize(root)
    d=study.inputs(root);out=root/OUT
    registry=s.read(out/'sensitivity_experiment_registry.json');matreg=s.read(out/'sensitivity_matrix_registry.json')['matrices']
    models=s.read(out/'sensitivity_model_registry.json');cmp=s.read(out/'sensitivity_comparison_metrics.json')
    profiles=s.read(out/'sensitivity_cluster_profiles.json');blocks=s.read(out/'sensitivity_block_diagnostics.json')
    geography=s.read(out/'sensitivity_geographic_diagnostics.json');centers=s.read(out/'sensitivity_cluster_centers.json')
    labels=pd.read_csv(out/'sensitivity_assignments.csv.gz',dtype={'village_id':str})
    methods=pd.read_csv(out/'village_method_sensitivity.csv.gz',dtype={'village_id':str})
    s.require(len(registry['experiments'])==81 and len(labels)==81*456,'Full assignment skeleton')
    mats={};matrix_checks=[]
    for key,m in matreg.items():
        ids=m['village_ids'];fs=m['features'];p=m['parameters']
        values=np.asarray(m['derived_values']) if m['newly_derived'] else d['matrices'][key].to_numpy(float)
        s.require(s.prep.matrix_digest(ids,fs,values)==m['matrix_sha256'],'matrix fingerprint')
        s.require(s.digest({k:v for k,v in p.items() if k!='parameter_id'})==p['parameter_id']==m['parameter_id'],'parameter content fingerprint')
        frame=d['frames'][m['specification'],m['period']].loc[ids]
        nums=frame[[d['contracts'].loc[f,'numerator'] for f in fs]].to_numpy(float)
        dens=frame[[d['contracts'].loc[f,'denominator'] for f in fs]].to_numpy(float)
        if 'unit45_priors' in p:
            pri=p['unit45_priors'];alpha=np.array(pri['alpha']);beta=np.array(pri['beta'])
            s.require(m['route']=='B' and p['fit_period']=='2024' and p['fit_specification']=='S1','Annual S1 isolation')
            check(alpha+beta,pri['strength'],'S1 prior strength');check(alpha/(alpha+beta),nums.sum(0)/dens.sum(0),'S1 center uses only2024')
        else:
            pri=[d['priors']['prior_records'][x] for x in p['prior_ids']];alpha=np.array([v['alpha'] for v in pri]);beta=np.array([v['beta'] for v in pri])
        smooth=(nums+alpha)/(dens+alpha+beta);expect=(smooth-p['centers'])/p['scales']*p['root_weights']
        check(values,expect,'independent frozen/refitted transformation')
        fitframe=d['frames'][p['fit_specification'],p['fit_period']].loc[p['fit_ids']]
        fitnum=fitframe[[d['contracts'].loc[f,'numerator'] for f in fs]].to_numpy(float)
        fitden=fitframe[[d['contracts'].loc[f,'denominator'] for f in fs]].to_numpy(float)
        fitprop=(fitnum+alpha)/(fitden+alpha+beta)
        mode=p['candidate']['scaler']
        if mode=='standard':
            recenter=fitprop.mean(0);rescale=fitprop.std(0);rescale[rescale==0]=1
        elif mode=='robust':
            recenter=np.median(fitprop,axis=0);rescale=np.quantile(fitprop,.75,axis=0)-np.quantile(fitprop,.25,axis=0);rescale[rescale==0]=1
        else:recenter=np.zeros(len(fs));rescale=np.ones(len(fs))
        check(recenter,p['centers'],'independent scaler fitting means/medians');check(rescale,p['scales'],'independent scaler scale/IQR')
        check(np.sqrt(p['weights']),p['root_weights'],'root weights')
        if 'leave-location' in key:
            s.require('intersection_ratio' not in fs and 'strict_intersection_ratio' not in fs and len(fs)==7,'leave-location-out feature set')
            if 'M04' in key:check(p['weights'],[7/8]*4+[7/6]*3,'7D block formula')
        # A fixed_T0 matrix keeps the T0 parameter record; its sample cutoff belongs to the matrix manifest.
        cutoff=d['manifest'][key]['threshold'] if key in d['manifest'] else 0
        full=d['frames'][m['specification'],m['period']]
        alln=full[[d['contracts'].loc[f,'denominator'] for f in fs]].to_numpy(float)
        use=(alln>0).all(1)&(alln.min(1)>=cutoff)
        s.require(full.index[use].tolist()==ids,'sample eligibility '+key)
        if m['route']=='B':s.require(m['period']==p['fit_period']=='2024' and all('/2024/' in x for x in p['prior_ids']),'B period and prior isolation')
        mats[key]=values;matrix_checks.append({'key':key,'n':len(ids),'dimension':len(fs),'passed':True})
    checkpoint=root/study.gate.TEMP/'independent_refit_checkpoints.json'
    completed=s.read(checkpoint) if checkpoint.is_file() else {}
    refits=[];verified=[]
    for e in registry['experiments']:
        eid=e['experiment_id'];m=matreg[e['candidate_matrix_key']];x=mats[m['matrix_key']];ids=m['village_ids'];k=e['k']
        f=labels[labels.experiment_id.eq(eid)].set_index('village_id');s.require(f.index.tolist()==d['geo'].index.tolist() and not f.index.duplicated().any(),'village join')
        a=f.loc[ids];y=a.original_label.to_numpy(int);cz=np.array(centers[eid]['fitted_model_space']);dist=cdist(x,cz)
        s.require(np.array_equal(dist.argmin(1),y),'nearest center assignment')
        inertia=np.square(x-cz[y]).sum();check(inertia,models[eid]['inertia'],'inertia')
        member=np.stack([x[y==j].mean(0) for j in range(k)])
        check(member,centers[eid]['member_model_space'],'member centers')
        if e['centers_policy']!='frozen_S0':check(cz,member,'fitted centers')
        sq=np.square(x-x.mean(0)).sum();wss=np.square(x-member[y]).sum();bss=sum((y==j).sum()*np.square(member[j]-x.mean(0)).sum() for j in range(k))
        metric=models[eid]['native_metrics'];check([sq,wss,bss],[metric['tss'],metric['wss'],metric['bss']],'native sums squares')
        with threadpool_limits(limits=1):
            si=silhouette_samples(x,y);ch=calinski_harabasz_score(x,y);db=davies_bouldin_score(x,y)
        check(si,a.silhouette,'silhouette per-village');check([si.mean(),ch,db],[metric['silhouette']['mean'],metric['ch'],metric['db']],'internal metrics')
        ref=f.loc[ids].reference_label.to_numpy(int);t,mp,aligned,group=align(ref,y,k)
        s.require(cmp[eid]['table']==t.tolist() and cmp[eid]['map_original_to_reference']=={str(k):v for k,v in mp.items()} and np.array_equal(aligned,a.aligned_label),'Hungarian and saved mapping')
        check([adjusted_rand_score(ref,y),normalized_mutual_info_score(ref,y,average_method='arithmetic'),(aligned==ref).mean()],
              [cmp[eid]['ari'],cmp[eid]['nmi'],cmp[eid]['aligned_agreement']],'ARI/NMI/agreement')
        for actual,expected in zip(cmp[eid]['groups'],group):
            for name in ['jaccard','precision','recall']:
                if expected[name] is None:s.require(actual[name] is None,'missing-group metric status')
                else:check(actual[name],expected[name],'cluster '+name)
        p=profiles[eid];fs=p['features'];frame=d['frames'][m['specification'],m['period']].loc[ids]
        nums=frame[[d['contracts'].loc[z,'numerator'] for z in fs]].to_numpy(float);dens=frame[[d['contracts'].loc[z,'denominator'] for z in fs]].to_numpy(float)
        raw=nums/dens;pp=m['parameters'];smooth=x/pp['root_weights']*pp['scales']+pp['centers']
        inv=cz/pp['root_weights']*pp['scales']+pp['centers']
        for g in p['groups']:
            j=g['label'];at=y==j;s.require(g['n']==int(at.sum()),'group count')
            check(raw[at].mean(0),g['raw_mean'],'raw profile');check(np.median(raw[at],axis=0),g['raw_median'],'median profile')
            check(nums[at].sum(0),g['numerator_sum'],'numerators');check(dens[at].sum(0),g['denominator_sum'],'denominators')
            check(nums[at].sum(0)/dens[at].sum(0),g['weighted_ratio'],'denominator weighted profile')
            check(smooth[at].mean(0),g['smoothed_mean'],'smoothed profile');check(inv[j],g['inverse_fit_center'],'inverse centers')
            check(100*(raw[at].mean(0)-p['city_equal_village_mean']),g['city_difference_pp'],'city percentage points')
            for col,stat in enumerate(g['raw_statistics']):
                check(np.quantile(raw[at,col],[0,.05,.25,.5,.75,.95,1]),[stat[z] for z in ['min','p5','p25','median','p75','p95','max']],'raw profile quantiles')
        for pair in p['pairwise_pp']:check(100*(raw[y==pair['right']].mean(0)-raw[y==pair['left']].mean(0)),pair['pp_right_minus_left'],'pair percentage points')
        refkey=d['meta'][e['reference_model_id']]['matrix_key'];refmat=d['matrices'][refkey].loc[ids].to_numpy();refp=d['params'][d['manifest'][refkey]['parameter_id']]
        spaces={'native_unweighted':(x/pp['root_weights'],m['features']), 'common_S0_A1_unweighted':(refmat/refp['root_weights'],d['features'])}
        if e['name']=='leave_location_out':spaces['common_seven_unweighted']=(refmat[:,[0,1,2,3,5,6,7]]/np.array(refp['root_weights'])[[0,1,2,3,5,6,7]],m['features'])
        for space,(z,features) in spaces.items():
            ts=np.square(z-z.mean(0)).sum(0);ws=np.zeros(len(features))
            for j in range(k):ws+=np.square(z[y==j]-z[y==j].mean(0)).sum(0)
            bs=ts-ws
            for name,v in blocks[eid][space].items():
                ix=np.array([s.prep.BLOCK[f]==name for f in features]);check([ts[ix].sum(),ws[ix].sum(),bs[ix].sum(),bs[ix].sum()/bs.sum()],[v['tss'],v['wss'],v['bss'],v['share_of_bss']],'feature-block formulas')
        g=geography[eid];geo=d['geo'].loc[ids];tab=pd.crosstab(geo.district_id,pd.Series(y,index=geo.index)).reindex(index=g['district_ids'],columns=range(k),fill_value=0)
        s.require(tab.to_numpy().tolist()==g['district_cluster_counts'],'district table')
        ix=d['geo'].index.get_indexer(ids);adj=d['adj'][ix][:,ix]
        for c in g['components']:
            at=np.flatnonzero(y==c['label']);n,lab=connected_components(adj[at][:,at],directed=False)
            s.require(n==c['components'] and np.bincount(lab).max()==c['largest_component'],'spatial components')
            check(geo.area_km2.to_numpy()[at].sum(),c['area_km2_fixed_display_only'],'fixed geographic area')
        if eid in study.REPRESENTATIVES and do_refit:
            if eid not in completed:
                study.gate.authorize(root)
                with threadpool_limits(limits=1):model=KMeans(**{k:v for k,v in e['configuration'].items() if k!='sample_weight'}).fit(x)
                s.require(np.array_equal(model.labels_,y),'prespecified fixed-seed refit labels');check(model.cluster_centers_,cz,'prespecified centers');check(model.inertia_,inertia,'prespecified inertia')
                completed[eid]={'experiment_id':eid,'exact_labels':True,'centers_and_inertia':True,'matrix_sha256':m['matrix_sha256']}
                s.write(checkpoint,completed)
            s.require(completed[eid]['matrix_sha256']==m['matrix_sha256'],'independent checkpoint matrix binding')
            refits.append(completed[eid])
        verified.append(eid)
    for (mid,family),f in labels.groupby(['reference_model_id','family']):
        target=methods[methods.reference_model_id.eq(mid)&methods.family.eq(family)].set_index('village_id')
        for vid,g in f.groupby('village_id'):
            elig=int(g.eligible.sum());valid=int((g.eligible&g.aligned_label.ge(0)).sum());agree=int((g.eligible&g.aligned_label.eq(g.reference_label)&g.aligned_label.ge(0)).sum())
            a=target.loc[vid];s.require([elig,valid,agree]==[a.eligible_specs,a.valid_specs,a.agreements],'method consistency denominators')
            if elig:check(a.agreement_all_eligible,agree/elig,'all eligible agreement denominator')
    history=s.read(out/'unit43_historical_alignment_addendum.json');s.require(history['fixed_family_total_unmapped']==233 and len(history['unmapped_rows'])==233 and history['seven_detailed_candidates_unmapped']==0,'historical correction')
    for route in ['B','A']:
        path=root/study.gate.previous.previous.OUT/study.p43.CUTS[route]/'stability_cluster_assignments.csv.gz'
        f=pd.read_csv(path,dtype={'village_id':str});f=f[f.experiment_id.str.contains('-fixed-')]
        for mid,g in f.groupby('reference_id'):s.require(int(g.aligned_label.lt(0).sum())==history['models'][mid]['unmapped_rows'],'independent historical row count')
    notice=s.read(out/'unit43_ward_alignment_scope_notice.json')
    historical_rows=pd.read_csv(out/'historical_all_family_unmapped_rows.csv.gz',dtype={'village_id':str})
    s.require(len(historical_rows)==notice['all_family_unmapped_rows']==2853 and historical_rows.aligned_label.lt(0).all(), 'expanded historical row diagnostic')
    s.require(notice['detailed_candidates_affected_in_Ward_subsamples']=={'B-M04-K3/ward_sub':348,'A-M03-K3/ward_sub':697}
      and notice['unit45_81_comparisons_unmapped_rows']==0 and 'stopped' in notice['status'], 'affected Ward interpretation restricted')
    frozen=s.read(out/'route_b_2024_sensitivity_record.json');canonical=frozen.pop('canonical_sha256')
    s.require(s.digest(frozen)==canonical and frozen['used_periods']==['2024'] and frozen['fixed_before_route_a_fit'],'B freeze')
    baseline=s.read(root/study.gate.TEMP/'baseline.json');protected=0
    for file,fp in baseline['hashes'].items():
        if file=='PROJECT.md':continue
        s.verify_file(root/file,fp);protected+=1
    result={'status':'passed','formula_verified_experiments':len(verified),'matrix_checks':matrix_checks,'prespecified_refits':refits,
      'manual_cases':manual(),'protected_preexisting_files':protected,'historical_rows':233,'geo_villages':456,'geo_districts':12,
      'independent_scaler_fit_formula_checked':True,
      'historical_additional_Ward_subsample_interpretation':'stopped; major candidate omissions explicitly reported',
      'route_B_canonical_sha256':canonical,'independent_refit_performed':do_refit,'full_mode_B_reproduction':False,
      'source_hashes':d['access']['source_hashes']|study.gate.FIXED44}
    if do_refit:study.save(root,'sensitivity_reproducibility.json',result)
    print({k:v for k,v in result.items() if k not in ['source_hashes','matrix_checks']},flush=True)
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--no-refit',action='store_true');a=p.parse_args();verify(a.root,not a.no_refit)
