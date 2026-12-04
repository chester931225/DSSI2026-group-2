"""Observed-data score/IF and time diagnostics. No model fits or formal p values."""
from unit65b_control import *
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial.distance import cdist
from association_methods.spatial_score_covariance import kernel,sandwich

def contrasts():return pd.read_csv(R25/'primary_hypothesis_results_v2.csv')
def restrictions():return dict(np.load(B27/'primary11_restriction_matrices.npz'))
def focal(mid):
    m,a,p=effective(mid);ef=pd.read_csv(p.with_name(p.name+'_effects.csv'));G=np.load(p.with_name(p.name+'_effect_Jacobians.npz'))['G'];R=restrictions();rows=[]
    for c in contrasts().query('model_id == @mid').to_dict('records'):
        mask=ef.variable.eq(c['X']);rows.append((c,R[c['contrast_id']],G[np.flatnonzero(mask)],ef[mask]))
    return rows
def existing_covariances():
    rows=read(B27/'covariance_operation_ledger.json');new={r['operation_id']:r for r in read(R25/'covariance_operation_ledger.json')}
    return [new.get(r['operation_id'],r) for r in rows]
def moran_integrated():
    old=pd.read_csv(B27/'residual_Moran_44.csv');new=pd.read_csv(R25/'unit65a_recovered_moran_results.csv')
    d=pd.concat([old[old.point_qualified],new],ignore_index=True);assert len(d)==44 and d.point_qualified.all();d.to_csv(A/'spatial_dependence_diagnostics.csv',index=False)

def spatial():
    if (A/'spatial_diagnostics_complete.json').exists():return
    spec={'distance_bins_m':[0,250,500,1000,2000,4000,8000,'infinity'],'pair_rule':'unordered distinct pairs; shared villages mean pairs are not independent samples','score_metric':'average cross-product divided by global mean squared component','IF_metric':'same normalized second moment, no iid pair p values','additional_real_covariance':[{'kernel':'wendland','bandwidth_m':h} for h in [4000,8000]],'rationale':'Original1000m limits can miss intermediate/cross-district dependence; examine two wider scales without selecting by SE/p. Fixed-domain large bandwidth does not certify asymptotic consistency.','primary_candidate_unchanged':'Wendland1000','formal_results_viewed':False}
    write(A/'spatial_diagnostic_specification_frozen.json',spec)
    sp=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');ind={v:i for i,v in enumerate(sp['village_id_order'])};coords=np.array(sp['representative_points_m']);bins=np.r_[spec['distance_bins_m'][:-1],np.inf];scores=[];infs=[];info=[];leverage=[];IFarrays={}
    for mid in primary_ids():
        m,a,p=effective(mid);X,S,H=a['X'],a['score'],a['H'];n=len(X);cf=cho_factor(H);c=coords[[ind[v] for v in a['sample_ids']]];D=cdist(c,c);ii,jj=np.triu_indices(n,1);dist=D[ii,jj];bb=np.searchsorted(bins,dist,side='right')-1
        # Curvature leverage; composition trace sums to parameter count.
        if m['family']=='composition':
            q=X.shape[1];active=[k for k in range(5) if k!=m['reference_category']];lev=[]
            for i in range(n):
                Z=np.kron(np.eye(4),X[i:i+1]);pi=a['prediction'][i,active];V=np.diag(pi)-np.outer(pi,pi);lev.append(np.trace(V@Z@cho_solve(cf,Z.T)))
            lev=np.array(lev)
        else:
            mu=a['prediction'];curv=mu if m['family']=='PPML' else mu*(1-mu);Z=cho_solve(cf,X.T);lev=curv*np.sum(X*Z.T,axis=1)
        top=np.argsort(lev)[-int(np.ceil(.05*n)):];is_top=np.isin(ii,top)|np.isin(jj,top)
        for i,v in enumerate(a['sample_ids']):leverage.append({'model_id':mid,'village_id':v,'district_code':a['district_codes'][i],'curvature_trace_leverage':lev[i],'high_top5pct':i in top})
        for j in range(S.shape[1]):
            u=S[:,j];scale=np.mean(u*u)
            for k in range(7):
                mask=bb==k;cross=u[ii[mask]]*u[jj[mask]]
                scores.append({'model_id':mid,'score_component':j,'parameter':m['X_columns'][j%X.shape[1]],'bin':k,'lower_m':bins[k],'upper_m':bins[k+1],'pair_count':int(mask.sum()),'mean_cross_product':cross.mean() if len(cross) else None,'normalized_cross_product':cross.mean()/scale if len(cross) and scale>0 else None})
        for row,R,G,ef in focal(mid):
            pc=row['contrast_id'];IF=S@cho_solve(cf,R.T);IFg=S@cho_solve(cf,G.T);IFarrays[pc+'__coefficient']=IF;IFarrays[pc+'__AME']=IFg
            for typ,U in [('coefficient',IF),('AME',IFg)]:
                for j in range(U.shape[1]):
                    u=U[:,j];scale=np.mean(u*u)
                    for k in range(7):
                        mask=bb==k;cross=u[ii[mask]]*u[jj[mask]];normal=cross.mean()/scale if len(cross) and scale>0 else None
                        infs.append({'model_id':mid,'contrast_id':pc,'type':typ,'component':j,'bin':k,'lower_m':bins[k],'upper_m':bins[k+1],'pair_count':int(mask.sum()),'mean_cross_product':cross.mean() if len(cross) else None,'normalized_cross_product':normal,'top5pct_leverage_pair_crossproduct_sum':float(np.sum((u[ii]*u[jj])[mask&is_top])),'top5pct_IF_squared_share':float(np.sum(np.sort(u*u)[-int(np.ceil(n*.05)):])/np.sum(u*u))})
        for k in range(7):
            mask=bb==k;vs=np.unique(np.r_[ii[mask],jj[mask]]);info.append({'model_id':mid,'bin':k,'lower_m':bins[k],'upper_m':bins[k+1],'pair_count':int(sum(mask)),'distinct_villages':len(vs),'districts':len(np.unique(a['district_codes'][vs])),'top5pct_leverage_pairs':int(sum(mask&is_top)),'pairs_not_independent':True})
    csv('spatial_score_correlogram.csv',scores);csv('spatial_influence_correlogram.csv',infs);csv('spatial_distance_bin_information.csv',info);csv('model_curvature_leverage.csv',leverage);np.savez_compressed(A/'observed_influence_arrays.npz',**IFarrays)
    moran_integrated()
    # Exactly14 new full covariance evaluations, each reserved before arithmetic.
    ledger=read(A/'extra_covariance_ledger.json') if (A/'extra_covariance_ledger.json').exists() else []
    folder=A/'extra_covariance';folder.mkdir(exist_ok=True)
    for mid in primary_ids():
        m,a,p=effective(mid);c=coords[[ind[v] for v in a['sample_ids']]]
        for h in [4000,8000]:
            op=mid+'__wendland'+str(h)
            if any(r['operation_id']==op for r in ledger):continue
            assert len(ledger)<14;row={'operation_id':op,'model_id':mid,'family':'wendland','bandwidth_m':h,'status':'reserved_before_evaluation','charged_evaluations':1,'at_UTC':now()};ledger.append(row);write(A/'extra_covariance_ledger.json',ledger)
            ans=sandwich(a['score'],a['H'],kernel(c,h,'wendland'));path=folder/(op+'.npz');np.savez_compressed(path,V=ans['covariance'],score=a['score'],H=a['H'],sample_ids=a['sample_ids'])
            row.update(status='completed',numerical_valid=ans['diagnostics']['valid'],diagnostics=ans['diagnostics'],array_file=path.relative_to(ROOT).as_posix(),array_SHA=sha(path));write(A/'extra_covariance_ledger.json',ledger)
    # Specific low-dimensional restrictions can be eligible despite singular full V.
    qual=[]
    for op in existing_covariances()+ledger:
        V=np.load(ROOT/op['array_file'])['V'];mid=op['model_id'];m,a,p=effective(mid)
        for row,R,G,ef in focal(mid):
            rv=R@V@R.T;gv=G@V@G.T;ev=np.linalg.eigvalsh((rv+rv.T)/2);valid=bool(np.isfinite(rv).all() and ev.min()>1e-12*max(1,np.max(abs(ev))) and np.linalg.matrix_rank(rv)==len(R) and np.linalg.cond(rv)<=1e12)
            qual.append({'operation_id':op['operation_id'],'model_id':mid,'contrast_id':row['contrast_id'],'family':op['family'],'bandwidth_m':op['bandwidth_m'],'full_covariance_rank':np.linalg.matrix_rank(V),'full_parameters':len(V),'full_covariance_numerical_valid':op['numerical_valid'],'contrast_df':len(R),'contrast_rank':np.linalg.matrix_rank(rv),'contrast_min_eigenvalue':ev.min(),'contrast_condition':np.linalg.cond(rv),'contrast_numeric_qualified':valid,'coefficient_SE_DIAGNOSTIC_ONLY':np.sqrt(rv[0,0]) if len(R)==1 and rv[0,0]>0 else None,'AME_variances_DIAGNOSTIC_ONLY':json.dumps(np.diag(gv).tolist()),'AME_closure_expected':m['family']=='composition','formal_inference_qualified':False,'reason':'Specific variance qualification is necessary, not sufficient for finite-G/spatial coverage'})
    csv('spatial_bandwidth_diagnostics.csv',qual);write(A/'spatial_diagnostics_complete.json',{'score_rows':len(scores),'IF_rows':len(infs),'distance_info_rows':len(info),'new_covariance_evaluations':len(ledger),'existing_covariance_recalculated':0,'formal_tests_computed':0});ck('I04','Observed score/IF, leverage,44existing Moran and14predeclared wider covariances saved')
    print('I04 score',len(scores),'IF',len(infs),'14new cov, restriction-specific rows',len(qual))

def temporal():
    if (A/'temporal_diagnostics_complete.json').exists():return
    meta=read(A/'temporal_layer_validation.json');p=ROOT/meta['date_village_path'];assert sha(p)==meta['date_village_SHA'];d=pd.read_csv(p,dtype={'village_id':str});calendar=sorted(d.date.unique());T=len(calendar);city=pd.read_csv(ROOT/meta['city_path']);rows=[];season=[];arrays={}
    def acfs(u,label,mid=None,component=None):
        u=np.asarray(u,float);z=u-u.mean();den=z@z
        for lag in [0,1,2,3,4,5,6,7,14,21,28,56,91,182,365]:rows.append({'series':label,'model_id':mid,'component':component,'lag_days':lag,'ACF':float(z[lag:]@z[:len(z)-lag]/den) if den>0 else None,'N_days':len(z),'iid_p':None})
    for col in ['accident_count','injuries_observed_sum','injuries_valid_accident_count']:
        acfs(city[col],col)
        for group in ['weekday','month','year']:
            for key,g in city.groupby(group):season.append({'series':col,'group':group,'category':key,'days':len(g),'total':int(g[col].sum()),'mean_per_day':g[col].mean(),'SD_ddof1':g[col].std(),'CI':'Not computed; descriptive calendar means'})
    # Closed-form derivative of each ORIGINAL pooled estimating equation w.r.t.
    # common date weights. Ratios include both numerator and denominator changes.
    for mid in primary_ids():
        m,a,path=effective(mid);ids=list(a['sample_ids']);X=a['X'];ordered=d.set_index(['date','village_id']).reindex(pd.MultiIndex.from_product([calendar,ids]));n=len(ids)
        if m['family']=='composition':
            counts=np.stack([ordered[f'T5_{j}_count'].to_numpy().reshape(T,n) for j in range(5)],axis=2);N=ordered.T5_n.to_numpy().reshape(T,n);totN=N.sum(0);obs=counts.sum(0)/totN[:,None];dp=(counts-obs[None,:,:]*N[:,:,None])/totN[None,:,None];active=[j for j in range(5) if j!=m['reference_category']];daily=np.concatenate([dp[:,:,j]@X for j in active],axis=1)
        elif m['family']=='PPML':
            col='accident_count' if m['outcome']=='observed_accident_count' else 'injuries_observed_sum';y=ordered[col].to_numpy().reshape(T,n);raw=(y-a['prediction'][None,:]/T)@X;daily=raw-raw.mean(0)
        else:
            stem=m['outcome'].replace('_ratio','');N=ordered[stem+'_denominator'].to_numpy().reshape(T,n);Y=ordered[stem+'_numerator'].to_numpy().reshape(T,n);totN=N.sum(0);obs=Y.sum(0)/totN;dp=(Y-obs[None,:]*N)/totN;daily=dp@X
        assert np.max(abs(daily.sum(0)))<1e-7
        arrays[mid+'__daily_score_derivative']=daily
        for c,R,G,ef in focal(mid):
            U=daily@cho_solve(cho_factor(a['H']),R.T);arrays[c['contrast_id']+'__temporal_IF']=U
            for j in range(U.shape[1]):acfs(U[:,j],c['contrast_id']+' coefficient linearization',mid,j)
    csv('temporal_dependence_diagnostics.csv',rows);csv('calendar_seasonality_descriptive.csv',season);np.savez_compressed(A/'observed_temporal_score_contributions.npz',**arrays)
    blocks=[]
    for L in [7,14,28]:
        blocks.append({'length_days':L,'full_blocks_731':T//L,'remaining_days':T%L,'full_blocks_2024':366//L,'full_blocks_2025':365//L,'weekday_alignment':'7-day multiples preserve weekday phase only with matched start; year boundary remains distinct','common_city_blocks':True,'ratio_rule':'Resample daily numerator and denominator jointly; N*=0 gives NA, cannot delete silently','fixed_period':'Keep731 calendar weights total; endpoints/partial blocks must be specified','stationarity_qualification':'Conditional; deterministic weekly/calendar effects and only2 annual cycles require explicit mean/seasonality target and temporal DGP validation','status':'Diagnostic only pending verified seasonal time-process validation; no actual bootstrap draws'})
    csv('temporal_block_eligibility.csv',blocks)
    write(A/'temporal_score_derivation.json',{'ratio':'dS/dw_t = sum_i X_i*(A_it - y_observed_i*N_it)/N_i; equal village objective. Sum_t=0. Using fitted mean instead would leave denominator/misspecification terms wrong.','T5':'Same formula for every category; concatenate4nonreference score blocks; full5 composition retained','count':'Raw date score sum_i X_i*(Y_it-mu_i/T), then center across T dates. mu and area-time offset fixed when total period fixed.','validN_offset_future':'For J with varying Nvalid offset derivative is sum_i X_i*(J_it-exp(Xb)*Nvalid_it), centered. This model is not among7primary; no new empirical application.','normalization':'H is original summed village bread. Daily contributions sum0; use H^{-1}sum_t(multiplier_t*contribution_t), no extra division by n or T.','uncertainty_target':'Temporal repeated process conditional on geography/calendar mean structure; does not include permanent omitted spatial heterogeneity','actual_bootstrap_draws':0,'source_semantics_preserved':True})
    write(A/'temporal_diagnostics_complete.json',{'days':T,'score_derivative_models':7,'acf_rows':len(rows),'new_model_fits':0,'full_temporal_MC_validated':False,'stationarity_proven_by_ACF':False,'common_shocks_retained_by_shared_date_weights':True});ck('I05','Daily source731 calendar, joint numerator/denominator derivatives and temporal diagnostics saved');print('I05 days731, date derivatives7, ACFrows',len(rows))
if __name__=='__main__':spatial();temporal()
