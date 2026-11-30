"""Independent frozen transformations, temporal formulas and synthetic edge cases. No fits."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score,silhouette_samples,calinski_harabasz_score,davies_bouldin_score
from threadpoolctl import threadpool_limits
import taipei_cross_year_temporal_stability_support as study
s,OUT=study.s,study.OUT

def check(left,right,name):s.require(np.allclose(left,right,rtol=1e-8,atol=5e-10,equal_nan=True),name)

def manual():
    cases=[]
    a=np.array([0,0,1,1]);same=study.transition(a,a,2)
    s.require(same['ari']==same['exact_label_agreement']==1,'identical years');cases.append('identical groups')
    swapped=study.transition(a,1-a,2)
    s.require(swapped['ari']==1 and swapped['exact_label_agreement']==0,'ARI invariance is not semantic agreement');cases.append('fully swapped groups')
    b=pd.Series([0,1,pd.NA,0],dtype='Int64');common=b.notna().to_numpy();t=study.transition(a[common],b[common].to_numpy(int),2)
    s.require(t['common_n']==3 and t['counts'].sum()==3,'missing member');cases.append('partial missing villages')
    x=np.array([0.,1.]);n=np.array([0.,2.]);ratio=np.divide(x,n,out=np.full(2,np.nan),where=n>0)
    s.require(np.isnan(ratio[0]) and ratio[1]==.5,'zero denominator stays NA');cases.append('zero denominator')
    tie=study.assign(np.array([[1.]]),np.array([[0.],[2.]]))
    s.require(tie['labels'][0]==0 and tie['tie'][0] and tie['absolute_margin'][0]==0,'exact distance tie');cases.append('lowest original ID for exact tie')
    values=np.array([[.1,.5],[.3,.9]]);center=np.array([.2,.7]);scale=np.array([.1,.2]);weight=np.array([2.,.5])
    z=(values-center)/scale*np.sqrt(weight);check(z/np.sqrt(weight)*scale+center,values,'fixed scaler inverse');cases.append('fixed scaler')
    raw=np.array([[2.,1.],[0.,1.]]);rows=raw/raw.sum(1)[:,None];cols=raw/raw.sum(0)[None,:]
    check([rows[0,0],cols[0,0]],[2/3,1],'row/column denominators');cases.append('transition row and column normalization')
    z=np.array([[0.],[2.],[8.],[10.]]);y=np.array([0,0,1,1]);fixed=np.array([[-1.],[11.]]);member=np.array([[1.],[9.]])
    check(np.square(z-fixed[y]).sum(),np.square(z-member[y]).sum()+2*np.square(member-fixed).sum(),'fixed/member WSS decomposition');cases.append('fixed versus member WSS')
    return cases

def metrics_independent(a,b,k,stored):
    tab=np.zeros((k,k),int)
    for left,right in zip(a,b):tab[left,right]+=1
    s.require(tab.tolist()==stored['counts'] and len(a)==stored['common_n'],'Transition count matrix')
    row=tab.sum(1);col=tab.sum(0)
    check(tab/row[:,None],stored['row_normalized'],'Row-normalized matrix')
    check(tab/col[None,:],stored['column_normalized'],'Column-normalized matrix')
    check(tab/len(a),stored['overall_share'],'Overall shares')
    check([adjusted_rand_score(a,b),normalized_mutual_info_score(a,b,average_method='arithmetic'),(a==b).mean()],
      [stored['ari'],stored['nmi'],stored['exact_label_agreement']],'ARI NMI direct original-label agreement')
    s.require(int((a!=b).sum())==stored['changed_n'],'Changed villages')
    for g in stored['groups']:
        label=g['cluster'];both=tab[label,label];union=row[label]+col[label]-both
        check([row[label],col[label],both,both/row[label],both/col[label],both/union],
              [g['n2024'],g['n2025'],g['retained'],g['retention'],g['origin_share_2025'],g['jaccard']],'Retention, origins, Jaccard')
        s.require([int(col[label]-both),int(row[label]-both),int(col[label]-row[label])]==[g['inflow'],g['outflow'],g['net_membership_change']],'Flow counts')

def verify(root):
    root=Path(root).resolve();study.no_fit_guard();study.gate.verify_sources(root);study.gate.authorize(root)
    out=root/OUT;R=lambda name:s.read(out/name)
    frozen=R('route_b_2024_frozen_model_decision.json');content={k:v for k,v in frozen.items() if k!='canonical_sha256'}
    s.require(frozen['canonical_sha256']==s.digest(content) and frozen['used_years']==[2024] and frozen['fixed_before_2025_research_arrays'],'Pre2025 decision freeze')
    s.require(frozen['candidate_order']==['B-M04-K2','B-M04-K3','B-M03-K2'] and frozen['priority_model']=='B-M04-K2','Priority preserved')
    cols=['village_id','specification','year',study.COUNT]+study.FEATURES+[f.removesuffix('_ratio')+suffix for f in study.FEATURES for suffix in ['_numerator','_denominator']]
    annual=pd.read_csv(root/'data/processed/taipei_final_analytical_annual.csv',dtype={'village_id':str},na_values=['__MISSING__'],usecols=cols)
    geo=study.geography(root);frames={};counts={}
    for spec in ['S0','S1']:
        for year in [2024,2025]:
            frame=annual[annual.specification.eq(spec)&annual.year.eq(year)].set_index('village_id').loc[geo.index]
            x=frame[[f.removesuffix('_ratio')+'_numerator' for f in study.FEATURES]].to_numpy(float)
            n=frame[[f.removesuffix('_ratio')+'_denominator' for f in study.FEATURES]].to_numpy(float)
            p=np.divide(x,n,out=np.full_like(x,np.nan),where=n>0)
            eligible=(n>0).all(1)&np.isfinite(p).all(1);check(p,frame[study.FEATURES].to_numpy(float),'Annual raw proportions')
            frames[spec,year]=frame;counts[spec,year]=(x,n,p,eligible)
    train_labels=pd.read_csv(root/study.K42/'k_search_cluster_assignments.csv.gz',dtype={'village_id':str})
    oldmeta=s.read(root/study.K42/'k_search_model_registry.json')['models'];oldcenter=s.read(root/study.K42/'k_search_cluster_centers.json')
    oldparams=s.read(root/study.PREP/'candidate_preprocessing_parameters.json')['parameters'];priors=s.read(root/s.prep.PRIORS)['prior_records']
    source_matrix=pd.read_csv(root/study.PREP/'candidate_feature_matrices.csv.gz',dtype={'village_id':str,'period':str},converters={'value':float})
    assigned=pd.read_csv(out/'temporal_cluster_assignments.csv.gz',dtype={'village_id':str})
    s1assigned=pd.read_csv(out/'temporal_S1_assignments.csv.gz',dtype={'village_id':str})
    change=pd.read_csv(out/'village_temporal_feature_changes.csv.gz',dtype={'village_id':str})
    s1change=pd.read_csv(out/'temporal_S1_feature_changes.csv.gz',dtype={'village_id':str})
    profiles=R('annual_cluster_profiles.json');fixed=R('fixed_cohort_profiles.json');metrics=R('temporal_membership_metrics.json')
    diag=R('temporal_distance_diagnostics.json');thresholds=R('temporal_threshold_sensitivity.json');spatial=R('temporal_spatial_sensitivity.json')
    geography=R('temporal_geographic_diagnostics.json');verification=[];all_matrices={};all_y={};profile_count=0
    for spec,mid in [('S0',mid) for mid in study.gate.MODELS]+[('S1','B-M04-K2')]:
        rec=frozen['models'][mid];p=rec['preprocessing'];k=rec['k'];center=np.array(rec['centers'])
        s.require(rec['parameter_id']==oldmeta[mid]['parameter_id'] and p==oldparams[rec['parameter_id']]
          and rec['centers']==oldcenter[mid]['space_model'],'Reference parameter/center exact identity')
        prior=[priors[key] for key in rec['prior_ids']];check(rec['prior_alpha'],[v['alpha'] for v in prior],'Frozen alpha');check(rec['prior_beta'],[v['beta'] for v in prior],'Frozen beta')
        s.require(all('/2024/' in key for key in rec['prior_ids']) and p['fit_period']=='2024','Only2024 priors/scaler')
        check(p['root_weights'],np.sqrt(p['weights']),'sqrt weights')
        f=(assigned[assigned.model_id.eq(mid)] if spec=='S0' else s1assigned).set_index('village_id').loc[geo.index]
        ch=(change[change.model_id.eq(mid)] if spec=='S0' else s1change).set_index('village_id').loc[geo.index]
        s.require(len(f)==456 and f.index.is_unique,'Complete unique village skeleton')
        ys={};zs={};smooths={};valid={}
        for year in [2024,2025]:
            x,n,raw,keep=counts[spec,year];valid[year]=keep
            smooth=np.divide(x+rec['prior_alpha'],n+np.array(rec['prior_alpha'])+rec['prior_beta'],out=np.full_like(x,np.nan),where=n>0)
            z=(smooth-p['centers'])/p['scales']*p['root_weights']
            if spec=='S0':
                key=f'B:S0:{year}:{mid.split("-")[1]}:'+('fit' if year==2024 else 'frozen_2024')
                old=source_matrix[source_matrix.matrix_key.eq(key)].pivot(index='village_id',columns='feature',values='value').loc[geo.index[keep],study.FEATURES].to_numpy(float)
                check(z[keep],old,'Independent frozen matrix');z[keep]=old
            distances=cdist(z[keep],center);order=np.argsort(distances,axis=1,kind='stable');first=order[:,0];second=order[:,1]
            got=f.loc[keep,'label_'+str(year)].to_numpy(int)
            s.require(np.array_equal(first,got) and f.loc[~keep,'label_'+str(year)].isna().all(),'Nearest center assignment and invalid NA')
            s.require(np.array_equal(keep,f['eligible_'+str(year)]),'Annual eligibility')
            if spec=='S0' and year==2024:
                expected=train_labels[train_labels.model_id.eq(mid)].set_index('village_id').loc[geo.index].original_label.to_numpy(int)
                s.require(np.array_equal(expected,got),'2024 original label reproduction')
            d1=distances[np.arange(len(first)),first];d2=distances[np.arange(len(first)),second]
            check(first,f.loc[keep,'label_'+str(year)],'Original label IDs');check(second,f.loc[keep,'second_label_'+str(year)],'Second label IDs')
            check(d1,f.loc[keep,'distance_'+str(year)],'Nearest distance');check(d2,f.loc[keep,'second_distance_'+str(year)],'Second distance')
            check(d2-d1,f.loc[keep,'absolute_margin_'+str(year)],'Absolute margin');check((d2-d1)/d2,f.loc[keep,'relative_margin_'+str(year)],'Relative margin')
            s.require(np.array_equal(d1==d2,f.loc[keep,'tie_'+str(year)].astype(bool)),'Exact tie flags')
            s.require(np.array_equal(np.isclose(d1,d2,rtol=1e-8,atol=5e-10),f.loc[keep,'near_tie_'+str(year)].astype(bool)),'Near tie flags')
            if spec=='S0' and year==2024:
                thresholds24=rec['diagnostic_thresholds_2024']
                check([np.quantile(d1,.9),np.quantile(d1,.95),np.quantile(d2-d1,.1),np.quantile((d2-d1)/d2,.1)],
                  [thresholds24[key] for key in ['distance_p90','distance_p95','absolute_margin_p10','relative_margin_p10']],'2024 diagnostic thresholds fixed before2025')
            if year==2025:
                s.require(np.array_equal(d1>rec['diagnostic_thresholds_2024']['distance_p95'],f.loc[keep,'distance_over_2024_p95_2025']), 'Frozen distance flag')
                s.require(np.array_equal(d2-d1<=rec['diagnostic_thresholds_2024']['absolute_margin_p10'],f.loc[keep,'low_margin_2025']), 'Frozen low margin flag')
            ys[year]=f['label_'+str(year)].to_numpy(float);zs[year]=z;smooths[year]=smooth
            full_diag=diag[mid][str(year)+'_full'] if spec=='S0' else spatial['S1_distances'][str(year)+'_full']
            member=np.stack([z[keep][first==g].mean(0) for g in range(k)]);sizes=np.bincount(first,minlength=k)
            frozen_sq=np.square(z[keep]-center[first]).sum();wss=np.square(z[keep]-member[first]).sum()
            tss=np.square(z[keep]-z[keep].mean(0)).sum();bss=sum(sizes[g]*np.square(member[g]-z[keep].mean(0)).sum() for g in range(k))
            offset=sum(sizes[g]*np.square(member[g]-center[g]).sum() for g in range(k))
            check([frozen_sq,frozen_sq/keep.sum(),np.sqrt(frozen_sq/keep.sum()),wss,offset],
              [full_diag['frozen_total_squared_distance'],full_diag['mean_squared_distance'],full_diag['rms_distance'],full_diag['member_WSS'],full_diag['frozen_center_offset']],'Fixed/member distance diagnostics')
            check(frozen_sq,wss+offset,'W frozen equals member WSS plus shift')
            met=full_diag['native_member_internal'];check([tss,wss,bss],[met['tss'],met['wss'],met['bss']],'TSS/WSS/BSS')
            with threadpool_limits(limits=1):
                si=silhouette_samples(z[keep],first);sil=si.mean();ch_score=calinski_harabasz_score(z[keep],first);db_score=davies_bouldin_score(z[keep],first)
            check([sil,ch_score,db_score],[met['silhouette']['mean'],met['ch'],met['db']],'Descriptive internal metrics')
            check(si,f.loc[keep,'silhouette_'+str(year)],'Per-village silhouette')
            unweighted=z[keep]/p['root_weights'];grand=unweighted.mean(0)
            ts=np.square(unweighted-grand).sum(0);bs=np.zeros(8)
            for group in range(k):
                at=first==group;bs+=at.sum()*np.square(unweighted[at].mean(0)-grand)
            for name,ix in study.quality.BLOCKS.items():
                stored=full_diag['unweighted_blocks'][name]
                check([ts[ix].sum(),(ts-bs)[ix].sum(),bs[ix].sum(),bs[ix].sum()/bs.sum()],
                  [stored[key] for key in ['tss','wss','bss','share_of_bss']],'Unweighted feature-block decomposition')
            all_matrices[spec,mid,year]=z;all_y[spec,mid,year]=ys[year]
        both=valid[2024]&valid[2025];a=ys[2024][both].astype(int);b=ys[2025][both].astype(int)
        metrics_independent(a,b,k,metrics[mid] if spec=='S0' else spatial['S1_annual'])
        check(np.linalg.norm(zs[2025][both]-zs[2024][both],axis=1),f.loc[both,'model_space_annual_distance'],'Annual 8D change distance')
        for j,feature in enumerate(study.FEATURES):
            check(counts[spec,2025][2][both,j]-counts[spec,2024][2][both,j],ch.loc[both,'delta_raw_'+feature],'Raw annual change')
            check(zs[2025][both,j]-zs[2024][both,j],ch.loc[both,'delta_model_'+feature],'Frozen model annual change')
        dynamic=profiles[mid] if spec=='S0' else spatial['S1_profiles']
        cohort=fixed[mid] if spec=='S0' else None
        descriptors=[(name,profile,int(name[:4]),both if name.endswith('common') else valid[int(name[:4])],False) for name,profile in dynamic.items()]
        if cohort is not None:descriptors +=[(name,profile,int(name),both,True) for name,profile in cohort.items()]
        for name,profile,year,keep,is_fixed in descriptors:
            grouping=ys[2024][keep] if is_fixed else ys[year][keep]
            x,n,raw,_=counts[spec,year]
            for group in profile['groups']:
                label=group['label'];at=keep&(ys[2024 if is_fixed else year]==label)
                s.require(group['n']==int(at.sum()),'Dynamic/fixed-cohort group size')
                check(raw[at].mean(0),group['raw_mean'],'Equal-village profile');check(np.median(raw[at],axis=0),group['raw_median'],'Profile median')
                check(x[at].sum(0),group['numerator_sum'],'Group numerator sums');check(n[at].sum(0),group['denominator_sum'],'Group denominator sums')
                check(x[at].sum(0)/n[at].sum(0),group['denominator_weighted_ratio'],'Feature-denominator weighted profile')
                check(smooths[year][at].mean(0),group['smoothed_mean'],'Frozen-prior smoothed profile')
                check(zs[year][at].mean(0),group['member_mean_model_space'],'Descriptive member mean, not refit center')
                check(center[label],group['fixed_2024_model_center'],'Reference centers preserved in profiles')
                check(geo.loc[at].area_km2.sum(),group['area_km2'],'Fixed geographic area')
                for j,stat in enumerate(group['raw_statistics']):
                    check(np.quantile(raw[at,j],[0,.25,.5,.75,.95,1]),[stat[key] for key in ['min','p25','median','p75','p95','max']],'Raw profile quantiles')
                profile_count+=1
        if spec=='S0':
            minimum24=counts[spec,2024][1].min(1);minimum25=counts[spec,2025][1].min(1)
            for t in [0,5,10]:
                at=both&(minimum24>=t)&(minimum25>=t)
                metrics_independent(ys[2024][at].astype(int),ys[2025][at].astype(int),k,thresholds[mid]['T'+str(t)])
                check(geo.loc[at].area_km2.sum()/geo.area_km2.sum(),thresholds[mid]['T'+str(t)]['fixed_area_share'],'Threshold geographic coverage')
            for year in [2024,2025]:
                at=valid[year];g=geography[mid][str(year)];tab=pd.crosstab(geo.loc[at].district_id,pd.Series(ys[year][at].astype(int),index=geo.index[at])).reindex(index=g['district_ids'],columns=range(k),fill_value=0)
                s.require(tab.to_numpy().tolist()==g['district_cluster_counts'],'District annual counts')
        verification.append({'model_id':mid,'specification':spec,'valid2024':int(valid[2024].sum()),'valid2025':int(valid[2025].sum()),'common':int(both.sum()),'passed':True})
    four=np.logical_and.reduce([counts[spec,year][3] for spec in ['S0','S1'] for year in [2024,2025]])
    s.require(int(four.sum())==spatial['fourway_common_n'],'Fourway S0/S1 common sample')
    for year in [2024,2025]:metrics_independent(all_y['S0','B-M04-K2',year][four].astype(int),all_y['S1','B-M04-K2',year][four].astype(int),2,spatial['specification_comparisons'][str(year)])
    s.require(len(assigned)==1368 and assigned.label_2025.notna().sum()==1365 and assigned.label_2025.isna().sum()==3,'Primary skeleton and NA labels')
    s.require(set(assigned.loc[assigned.label_2025.isna(),'village_id'])=={'6301100044'},'Gongguan unavailable')
    check(assigned.loc[assigned.village_id.eq('6301100044'),'minimum_denominator_2025'],0,'Gongguan zero denominator')
    scope=s.read(root/study.P45/'unit43_ward_alignment_scope_notice.json')
    s.require(scope['all_family_unmapped_rows']==2853 and 'Ward_sub' in frozen['historical_Ward_policy'],'Historical evidence restriction')
    folder=root/'finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024'
    legacy=pd.read_csv(folder/'stability_cluster_assignments.csv.gz',dtype={'village_id':str})
    diagnostic=s.read(folder/'experiment_diagnostics.json');legacy_checks=[]
    for mid in study.gate.MODELS:
        selected=legacy[legacy.reference_id.eq(mid)&legacy.experiment_id.str.contains(r'-(?:init1|init50|fixed)-',regex=True)]
        for eid,f in selected.groupby('experiment_id',sort=False):
            a=f.reference_label.to_numpy(int);b=f.original_label.to_numpy(int)
            ari=adjusted_rand_score(a,b);nmi=normalized_mutual_info_score(a,b,average_method='arithmetic')
            check([ari,nmi],[diagnostic[eid]['compare']['ari'],diagnostic[eid]['compare']['nmi']],'Historical raw-label ARI/NMI')
            s.require(f.aligned_label.ge(0).all(),'Referenced Kmeans family alignment completeness')
            legacy_checks.append({'experiment_id':eid,'common_n':len(f),'ari':ari,'nmi':nmi,'original_labels_verified':True})
    s.require(len(legacy_checks)==450,'Three models times three permitted families times 50 replicates')
    study.save(root,'historical_label_invariant_verification.json',{'status':'passed','comparisons':legacy_checks,
      'families':['init1','init50','fixed'],'restricted_Ward_subsummaries_used':False})
    baseline=s.read(root/study.gate.TEMP/'baseline.json');protected=0
    for rel,fp in baseline['hashes'].items():
        if rel=='PROJECT.md':continue
        s.verify_file(root/rel,fp);protected+=1
    summary=R('temporal_execution_summary.json');s.require(summary['fit_calls']==0 and not summary['year2025_parameter_estimation'],'No parameter fitting')
    result={'status':'passed','models_and_specs':verification,'profile_group_checks':profile_count,'primary_skeleton':1368,
      'valid_assignments':1365,'invalid_assignments':3,'manual_cases':manual(),'protected_prior_files':protected,'fit_calls':0,
      'frozen_decision_canonical':frozen['canonical_sha256'],'frozen_decision_file_sha256':s.sha(root/study.gate.DECISION),
      'no_Hungarian_temporal_relabeling':True,'historical_Ward_scope_enforced':True,'full_mode_B_reproduction':False}
    result['historical_raw_label_ARI_NMI_checks']=len(legacy_checks)
    study.save(root,'temporal_reproducibility.json',result)
    print(result,flush=True);return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=p.parse_args();verify(args.root)
