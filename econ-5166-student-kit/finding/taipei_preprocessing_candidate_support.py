"""Frozen-input candidate preprocessing and descriptive geometry for Unit 3.6."""

from collections import Counter
from importlib.metadata import version
from pathlib import Path
import gzip
import hashlib
import io
import json

import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from scipy.stats import rankdata
from sklearn.decomposition import PCA
from sklearn.preprocessing import RobustScaler, StandardScaler

import taipei_low_count_proportion_support as source

audit = source.audit
REGION = source.spatial
OUT = Path('finding/assets/taipei_preprocessing_candidate_selection')
ESTIMATES = source.OUT/'candidate_proportion_estimates.csv.gz'
PRIORS = source.OUT/'candidate_prior_parameters.json'
PREVIOUS = source.OUT/'proportion_estimation_tables.json'
HANDOFF35 = dict(zip([
    'finding/taipei_low_count_proportion_estimation.ipynb','finding/taipei_low_count_proportion_support.py',
    'finding/taipei_low_count_proportion_plots.py',ESTIMATES.as_posix(),PRIORS.as_posix(),PREVIOUS.as_posix(),
], [
    'c1f9ed6e8c84d4a3c03a22c11863d8b187b10ba957201eab58e98497f340c694',
    '3d63861a7dd1d353c6cdfe044c5782cc5ab94fa901663d74df4e7f7de6649cd5',
    '444523adc146fd5924e0a863c5e447caf52a011e3888c052068defac71265f39',
    '95d427e5ec7683eedc00e0d89f13eee288683304b4166b6e0c5d1a2aed349dcf',
    '367e046d8c5a4cf5ec7a8af76518cff73f505f8d593bf0536d396b9adb413182',
    'a821a82fd8970fd890116a4e13902c85afe9084a376a602a5b797ae513bdad76',
]))
KEY=['route','specification','period','village_id','feature','method']
STR=KEY+['prior_id','status','logical_status']
TOL=1e-12
FIT_COHORTS=[('A',f'S{k}','Pooled') for k in range(4)]+[('B','S0','2024')]
TEST_COHORT=('B','S0','2025')
COHORT_ROWS=456*10*10
SPECIAL=['6300300037','6301100044','6301100048']
BLOCK={f:b for b,fs in REGION.previous.BLOCKS.items() for f in fs}|{REGION.STRICT:'Location'}
STEPS=['路線、期間與配對規格','以原比例和有效分母判定資格','選擇比例估計方法','指定特徵及順序','核對邏輯與缺失',
       '擬合 Scaler','套用 Scaler','乘上特徵權重平方根','PCA 限於 M03 診斷','輸出候選矩陣及資格']
CONTROLS=[('M01','M02','標準化'),('M02','M03','比例平滑'),('M03','M04','區塊權重'),('M03','M05','尺度估計'),
          ('M03','M06','EB'),('M03','M07','加入多人受傷'),('M07','M08','A2 區塊權重'),
          ('M03','M09','路口定義'),('M03','M10','平滑比例的標準化')]


def write_json(path,value):
    path.write_text(json.dumps(audit.clean(value),ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf8',newline='\n')


def fingerprint(value):
    encoded=json.dumps(audit.clean(value),sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode('utf8')
    return hashlib.sha256(encoded).hexdigest()


def load(root):
    root=Path(root)
    for path,expected in HANDOFF35.items():
        audit.require(audit.sha(root/path)==expected,f'Unit 3.5 fixed version mismatch: {path}')
    info,registry,geo,frames,contracts,baseline31,old34,_=source.load(root)
    info['handoff'] |= HANDOFF35
    prior=json.loads((root/PRIORS).read_text('utf8'))
    return info,registry,geo,frames,contracts,baseline31,old34,prior


def feature_sets(registry):
    sets={k:list(registry['candidate_feature_sets'][k]) for k in ('A1','A2')}
    audit.require(sets['A1']==[f for b in ('Temporal','Location','Collision') for f in REGION.previous.BLOCKS[b]] and
                  sets['A2']==sets['A1']+['multi_injury_ratio'],'Four feature-set definitions')
    for label in ('A1','A2'):
        sets[label+'-strict']=[REGION.STRICT if f==REGION.BROAD else f for f in sets[label]]
    return sets


def catalog(sets):
    core=[('raw','A1','none','feature'),('raw','A1','standard','feature'),('compatible','A1','standard','feature'),
          ('compatible','A1','standard','block'),('compatible','A1','robust','feature'),('eb','A1','standard','feature'),
          ('compatible','A2','standard','feature'),('compatible','A2','standard','block'),('compatible','A1-strict','standard','feature'),
          ('compatible','A1','none','feature')]
    def candidate(name,item,cut,category,reason):
        method,group,scale,weight=item
        return dict(candidate_id=name,method=method,feature_set=group,features=sets[group],scaler=scale,weighting=weight,
                    threshold=cut,pca='none',category=category,reason=reason)
    reasons=['原比例原尺度基準','原比例標準化基準','主候選：相容平滑與特徵等權','主候選：相容平滑與區塊等權',
             'Robust／Standard 尺度敏感度','EB 比例估計敏感度','多人受傷特徵敏感度','A2 區塊等權敏感度',
             '點位較窄的路口定義','平滑比例的原尺度基準']
    rows=[candidate(f'M{i:02}',item,0,'core',reason) for i,(item,reason) in enumerate(zip(core,reasons),1)]
    for i in (3,4):
        for t in (5,10):
            rows.append(candidate(f'M{i:02}-T{t}',core[i-1],t,'sensitivity','原始分母資格與對應樣本重新擬合尺度'))
    for m in (5,10,20):
        rows.append(candidate(f'M03-Fixed{m}',(f'city{m}',*core[2][1:]),0,'sensitivity','固定全市中心強度的單因素比較'))
    rows.append(candidate('M07-Strict',('compatible','A2-strict','standard','feature'),0,'sensitivity','在保留多人受傷下替代路口定義'))
    return {r['candidate_id']:r for r in rows}


def read_candidates(root, cohorts, frozen=None):
    # The frozen manifest is a persisted dependency, not just an in-memory flag.
    is_test=cohorts==[TEST_COHORT]
    if is_test:
        path,expected=frozen
        audit.require(path.is_file() and audit.sha(path)==expected,'2024 manifest must exist before opening 2025 candidate rows')
    settings=dict(dtype={k:'string' for k in STR},keep_default_na=False,na_values=['__MISSING__'])
    table=pd.read_csv(Path(root)/ESTIMATES,**settings,skiprows=range(1,5*COHORT_ROWS+1) if is_test else None,
                      nrows=None if is_test else 5*COHORT_ROWS)
    audit.require(not table[KEY].isna().any().any() and not table.duplicated(KEY).any(),'Candidate primary key')
    audit.require(set(map(tuple,table[KEY[:3]].drop_duplicates().to_numpy()))==set(cohorts) and
                  len(table)==COHORT_ROWS*len(cohorts),'Candidate cohort boundary')
    return table


def audit_candidates(table,frames,geo,contracts,prior):
    result={}; ids=geo.index.to_numpy(); params=prior['prior_records']; counts=[]
    for (r,s,p),part in table.groupby(KEY[:3],sort=False):
        frame=frames[s,p]
        audit.require(set(part.village_id)==set(ids) and set(part.feature)==set(contracts.index) and
                      set(part.method)==set(prior['methods']) and len(part)==COHORT_ROWS,'Complete candidate lattice')
        for (feature,method),g in part.groupby(['feature','method'],sort=False):
            g=g.set_index('village_id').loc[ids]; contract=contracts.loc[feature]
            n=g.valid_denominator.to_numpy(); x=g.numerator.to_numpy(); q=g.estimate.to_numpy(float)
            expected=f'{r}/{s}/{"2024" if p=="2025" else p}/{feature}/{method}'
            rec=params[expected]
            audit.require(np.array_equal(n,REGION.array(frame[contract.denominator])) and np.array_equal(x,REGION.array(frame[contract.numerator])) and
                          np.allclose(g.raw_proportion,REGION.array(frame[feature]),rtol=0,atol=TOL,equal_nan=True),'Fixed counts or raw values')
            audit.require(g.prior_id.eq(expected).all() and np.allclose(g.alpha,rec['alpha']) and np.allclose(g.beta,rec['beta']), 'Fixed prior ID or parameters')
            got=np.isfinite(q); zero=n==0
            valid=(n>0)&(rec['status']=='ok')
            audit.require(np.array_equal(got,valid) and np.array_equal(g.eligible.to_numpy(),valid) and
                          g.loc[zero,'status'].eq('zero_denominator').all() and g.loc[valid,'status'].eq('ok').all() and
                          g.loc[~zero&~valid,'status'].eq(rec['status']).all() and np.all(np.isnan(q[~valid])) and
                          ((q[valid]>=0)&(q[valid]<=1)).all() and g.loc[zero,'raw_proportion'].isna().all(),'NA and bounds')
            audit.require(np.allclose(q[valid],(x[valid]+rec['alpha'])/(n[valid]+rec['alpha']+rec['beta']),rtol=0,atol=TOL),'Candidate formula')
        methods={m:{f:g.set_index('village_id').loc[ids] for f,g in d.groupby('feature',sort=False)} for m,d in part.groupby('method',sort=False)}
        for m,g in methods.items():
            flags={f:np.full(len(ids),'outside_shared_blocks',dtype=object) for f in g}
            for _,(valid,x,fs) in source.logical_block({f:df.estimate.to_numpy() for f,df in g.items()}).items():
                for f in fs:
                    flags[f][~valid]='block_unavailable'
                    flags[f][valid]='applicable_no_violation'
                    flags[f][valid&(x>TOL)]='violation'
            audit.require(all(np.array_equal(g[f].logical_status,flag) for f,flag in flags.items()),'Logic flags')
        sugar=ids[geo.village.eq('糖廍里')]
        audit.require(len(sugar)==1 and (part.village_id==sugar[0]).sum()==100,'Sugar village retained')
        kung=part[part.village_id=='6301100044']
        if p=='2025':
            audit.require(len(kung)==100 and kung.valid_denominator.eq(0).all() and kung[['estimate','raw_proportion']].isna().all().all(),'Gongguan NA')
        result[r,s,p]=methods
        counts.append(dict(route=r,specification=s,period=p,rows=len(part),villages=len(ids),features=len(contracts),
                           methods=len(methods),status=part.status.value_counts().to_dict(),logic=part.logical_status.value_counts().to_dict(),
                           sugar_village=sugar[0],gongguan_all_na=bool(kung.estimate.isna().all())))
    return result,counts


def profile(candidate,cohort,data,frames,geo,prior,source_spec=None):
    route,spec,period=cohort
    fs=candidate['features']; method=candidate['method']; originals=data[cohort]['raw']
    x=np.column_stack([originals[f].numerator.to_numpy() for f in fs]); n=np.column_stack([originals[f].valid_denominator.to_numpy() for f in fs]);
    raw=np.column_stack([originals[f].raw_proportion.to_numpy() for f in fs]); width=np.column_stack([originals[f].wilson_width.to_numpy() for f in fs])
    if source_spec is None:
        batches=[data[cohort][method][f] for f in fs]
        estimate=np.column_stack([d.estimate.to_numpy() for d in batches]); ids=[str(d.prior_id.iloc[0]) for d in batches]
    else:
        ids=[f'{route}/{source_spec}/{period}/{f}/{method}' for f in fs]; cols=[]
        for i,key in enumerate(ids):
            p=prior['prior_records'][key]
            audit.require(p['status']=='ok',f'Fixed prior unavailable: {key}')
            cols.append(source.ratio(x[:,i]+p['alpha'],np.where(n[:,i]>0,n[:,i]+p['alpha']+p['beta'],0)))
        estimate=np.column_stack(cols)
    available=(n>0).all(1)&np.isfinite(raw).all(1)
    minimum=n.min(1); eligible=available&(minimum>=candidate['threshold'])
    finite=np.isfinite(estimate).all(1); logic=np.zeros(len(geo),bool)
    for block in ('time','collision'):
        group=source.FEATURE_BLOCKS[block]
        ix=[fs.index(f) for f in group]
        logic |= np.isfinite(estimate[:,ix]).all(1)&(estimate[:,ix].sum(1)>1+TOL)
    if source_spec is None:
        logic |= np.column_stack([d.logical_status.eq('violation').to_numpy() for d in batches]).any(1)
    audit.require(np.all((estimate[np.isfinite(estimate)]>=0)&(estimate[np.isfinite(estimate)]<=1)),'Out-of-bounds estimation')
    # Keep a failed candidate visible; a logic or estimation failure does not redefine original eligibility.
    failed=bool(np.any(eligible&(~finite|logic)))
    usable=eligible&finite&~logic if not failed else np.zeros(len(geo),bool)
    obs=frames[spec,period][REGION.COUNT].to_numpy(int)
    reason=np.select([~available,available&~eligible,eligible&~finite,eligible&logic,eligible&~usable],
                     ['zero_or_missing_raw','below_threshold','candidate_missing','logical_violation','candidate_failed'],default='eligible')
    return dict(x=x,n=n,minimum=minimum,raw=raw,width=width,estimate=estimate,prior_ids=ids,eligible=eligible,finite=finite,
                logic=logic,usable=usable,obs=obs,reason=reason,failed=failed)


def fit(candidate,P,ids,cohort,variant):
    audit.require(cohort[0]!='B' or cohort[1:]==('S0','2024'),'Route B may fit only S0 2024')
    fs=candidate['features']; values=P['estimate'][P['usable']]; n=len(values)
    audit.require(not P['failed'] and n>=2,f'{candidate["candidate_id"]}: invalid fitting sample')
    frame=pd.DataFrame(values,columns=fs)
    variance=values.var(0); iqr=np.subtract(*np.quantile(values,[.75,.25],axis=0))
    mode=candidate['scaler']
    if mode=='standard':
        scaler=StandardScaler().fit(frame); center,scale=scaler.mean_,scaler.scale_
    elif mode=='robust':
        scaler=RobustScaler(quantile_range=(25.,75.),with_centering=True,with_scaling=True,unit_variance=False).fit(frame)
        center,scale=scaler.center_,scaler.scale_
    else:
        center,scale=np.zeros(len(fs)),np.ones(len(fs))
    groups=Counter(BLOCK[f] for f in fs)
    weights=np.array([len(fs)/len(groups)/groups[BLOCK[f]] if candidate['weighting']=='block' else 1. for f in fs])
    audit.require(np.all(weights>0) and np.isclose(weights.sum(),len(fs)) and np.all(scale>0),'Weight or scale')
    item=dict(candidate=candidate,fit_route=cohort[0],fit_specification=cohort[1],fit_period=cohort[2],fit_variant=variant,
              fit_ids=ids[P['usable']].tolist(),n_samples_seen=n,feature_names_in=fs,
              centers=center.tolist(),scales=scale.tolist(),fit_variance_ddof0=variance.tolist(),fit_iqr=iqr.tolist(),
              scaler_definition={'ddof':0} if mode=='standard' else {'quantile_range':[25,75],'method':'linear',
                    'with_centering':True,'with_scaling':True,'unit_variance':False} if mode=='robust' else {'identity':True},
              weights=weights.tolist(),root_weights=np.sqrt(weights).tolist(),block_names=[BLOCK[f] for f in fs],
              blocks=groups,prior_ids=P['prior_ids'],prior_file=PRIORS.as_posix(),prior_sha256=HANDOFF35[PRIORS.as_posix()],
              constant_features=[f for f,v in zip(fs,variance) if v<=TOL**2],
              small_iqr_features=[f for f,v in zip(fs,iqr) if v<=TOL],versions={k:version(k) for k in ('scikit-learn','numpy','scipy','pandas')})
    item['parameter_id']=fingerprint(item)
    return item


def transform(P,params):
    values=P['estimate'][P['usable']]
    standardized=(values-np.asarray(params['centers']))/np.asarray(params['scales'])
    weighted=standardized*np.asarray(params['root_weights'])
    audit.require(np.isfinite(weighted).all(),'Non-finite candidate matrix')
    return standardized,weighted


def summary(values):
    a=np.asarray(values,float); a=a[np.isfinite(a)]
    if not len(a):
        return dict(n=0,**dict.fromkeys(['min','p5','p25','median','p75','p95','max','mean','sd']))
    quant=np.quantile(a,[0,.05,.25,.5,.75,.95,1.])
    return dict(zip(['min','p5','p25','median','p75','p95','max'],quant))|dict(n=len(a),mean=a.mean(),sd=a.std(ddof=1) if len(a)>1 else 0.)


def geometry(values):
    sq=pdist(values,'sqeuclidean'); d=np.sqrt(sq); rms=np.sqrt(sq.mean())
    m=squareform(d)
    search=m.copy(); np.fill_diagonal(search,np.inf)
    nn=np.argsort(search,axis=1,kind='stable')[:,:10]
    return dict(sq=sq,d=d,rms=rms,m=m,nn=nn)


def matrix_digest(ids,features,values):
    # Round-trip text independent from native-endian NumPy array bytes.
    text=pd.DataFrame(values,columns=features,index=pd.Index(ids,name='village_id')).to_csv(float_format='%.17g',lineterminator='\n')
    return hashlib.sha256(text.encode()).hexdigest()


def coverage(P,geo):
    keep=P['eligible']; obs=P['obs']; area=REGION.array(geo.area_km2); districts=geo.district.to_numpy()
    return dict(villages=int(keep.sum()),actual=int(P['usable'].sum()),observed=int(obs[keep].sum()),accident_share=obs[keep].sum()/obs.sum(),
                kept_area=area[keep].sum(),area_share=area[keep].sum()/area.sum(),
                districts=[dict(district=d,villages=int((keep&(districts==d)).sum()),village_share=keep[districts==d].mean(),
                          area_share=area[keep&(districts==d)].sum()/area[districts==d].sum(),
                          accident_share=obs[keep&(districts==d)].sum()/obs[districts==d].sum()) for d in sorted(set(districts))])


def describe(candidate,cohort,variant,P,pars,geo):
    fs=candidate['features']; ids=geo.index.to_numpy(); kept=P['usable']; use=ids[kept]
    info=dict(candidate_id=candidate['candidate_id'],route=cohort[0],specification=cohort[1],period=cohort[2],variant=variant,
              features=fs,threshold=candidate['threshold'],parameter_id=pars['parameter_id'] if pars else None,
              coverage=coverage(P,geo),excluded=dict(Counter(P['reason'])),status='failed' if P['failed'] else 'ok',dimension=len(fs))
    if P['failed']:
        return info,None,[]
    z,u=transform(P,pars); origin=P['estimate'][kept]; n=len(u)
    geo_data=geometry(u); sq=geo_data['sq']; d=geo_data['d']; m=geo_data['m']; nn=geo_data['nn']
    each=2*u.var(0,ddof=1); actual=np.array([pdist(u[:,[j]],'sqeuclidean').mean() for j in range(len(fs))])
    audit.require(len(d)==n*(n-1)//2 and np.allclose(each,actual,rtol=1e-10,atol=1e-12) and np.isclose(each.sum(),sq.mean()),'Distance identity')
    is_fitting=list(use)==pars['fit_ids'] and cohort[1:]==(pars['fit_specification'],pars['fit_period'])
    if is_fitting and candidate['scaler']=='standard':
        nz=np.asarray(pars['fit_variance_ddof0'])>TOL**2
        audit.require(np.allclose(z[:,nz].var(0),1) and np.allclose(z.mean(0),0,atol=TOL),'Train standardized moments')
    block_total={b:float(each[np.array(pars['block_names'])==b].sum()) for b in pars['blocks']}
    if is_fitting and candidate['weighting']=='block' and not pars['constant_features']:
        audit.require(np.allclose(np.array(list(block_total.values()))/each.sum(),1/len(block_total)), 'Equal block geometry')
    pearson=np.corrcoef(u,rowvar=False); spearman=np.corrcoef(rankdata(u,axis=0),rowvar=False)
    input_pearson=np.corrcoef(origin,rowvar=False); input_spearman=np.corrcoef(rankdata(origin,axis=0),rowvar=False)
    audit.require(np.allclose(pearson,input_pearson,equal_nan=True) and np.allclose(spearman,input_spearman,equal_nan=True),'Positive linear transform preserves correlation')
    rank=int(np.linalg.matrix_rank(np.nan_to_num(pearson))); vif=np.diag(np.linalg.inv(pearson)) if rank==len(fs) else []
    info |= dict(matrix_sha256=matrix_digest(use,fs,u),euclidean=summary(d),squared=summary(sq),normalized=summary(d/geo_data['rms']),
                 rms=geo_data['rms'],zero_pairs=int((d==0).sum()),pairs=len(d),concentration_cv=d.std(ddof=1)/d.mean(),
                 feature_summary=[dict(feature=f,input=summary(origin[:,j]),transformed=summary(u[:,j]),variance=u[:,j].var(ddof=1),
                     input_iqr=np.subtract(*np.quantile(origin[:,j],[.75,.25])),transformed_iqr=np.subtract(*np.quantile(u[:,j],[.75,.25])),
                     squared_contribution=each[j],share=each[j]/each.sum()) for j,f in enumerate(fs)],
                 block_contribution={b:dict(squared=v,share=v/each.sum()) for b,v in block_total.items()},
                 block_max_min_ratio=max(block_total.values())/min(block_total.values()),feature_max_min_difference=each.max()-each.min(),
                 pearson=pearson.tolist(),spearman=spearman.tolist(),covariance=np.cov(u,rowvar=False).tolist(),rank=rank,
                 vif_max=float(max(vif)) if len(vif) else None)
    mean_d=m.sum(1)/(n-1); centers=np.linalg.norm(u-u.mean(0),axis=1)
    keep_diagnostic=np.isin(ids,SPECIAL)|(P['minimum']<=4)
    keep_diagnostic[np.flatnonzero(kept)[np.argsort(-centers,kind='stable')[:5]]]=True
    positions={v:i for i,v in enumerate(use)}
    extreme=[]
    for i in np.flatnonzero(keep_diagnostic):
        vid=ids[i]; j=positions.get(vid)
        row=dict(village_id=vid,village=geo.village.iloc[i],district=geo.district.iloc[i],minimum=P['minimum'][i],
                 reason=P['reason'][i],raw=P['raw'][i].tolist(),estimate=P['estimate'][i].tolist(),
                 valid_denominators=P['n'][i].tolist(),wilson_width=P['width'][i].tolist())
        if j is not None:
            influence=(sq.sum()-np.sum(m[j]**2))/((n-1)*(n-2)/2)-sq.mean()
            row |= dict(scaled=z[j].tolist(),weighted=u[j].tolist(),center_distance=centers[j],mean_distance=mean_d[j],
                        mean_nn5=m[j,nn[j,:5]].mean(),mean_nn10=m[j,nn[j]].mean(),nn10=use[nn[j]].tolist(),
                        remove_one_delta_mean_squared=influence)
        extreme.append(row)
    return info,pd.DataFrame(u,columns=fs,index=pd.Index(use,name='village_id')),extreme


def compare(lhs,rhs,*,detail=True):
    ids=lhs.index.intersection(rhs.index).sort_values()
    if len(ids)<11:
        return dict(common_n=len(ids),status='insufficient_common_sample')
    a,b=(geometry(m.loc[ids].to_numpy()) for m in (lhs,rhs)); p=a['d']/a['rms']; q=b['d']/b['rms']
    mean_a=a['m'].sum(1)/(len(ids)-1)/a['rms']; mean_b=b['m'].sum(1)/(len(ids)-1)/b['rms']
    ans=dict(common_n=len(ids),pairs=len(p),pearson=np.corrcoef(p,q)[0,1],spearman=np.corrcoef(rankdata(p),rankdata(q))[0,1],
             difference=summary(abs(p-q)),lhs_rms=a['rms'],rhs_rms=b['rms'],normalization='distance divided by RMS over common pairs',
             lhs_native=summary(pdist(lhs.to_numpy())),rhs_native=summary(pdist(rhs.to_numpy())),
             lhs_native_n=len(lhs),rhs_native_n=len(rhs),lhs_common=summary(a['d']),rhs_common=summary(b['d']),
             village_mean_distance_abs_delta=summary(abs(mean_b-mean_a)),nn={})
    for k in (5,10):
        overlap=np.array([len(set(x[:k])&set(y[:k])) for x,y in zip(a['nn'],b['nn'])]); order=np.argsort(overlap,kind='stable')
        ans['nn'][str(k)]=dict(overlap=summary(overlap/k),jaccard=summary(overlap/(2*k-overlap)),
                             worst=[dict(village_id=ids[i],overlap=overlap[i]/k) for i in order[:10]])
        if detail:
            ans['nn'][str(k)]['per_village']=[dict(village_id=i,overlap=o/k,jaccard=o/(2*k-o)) for i,o in zip(ids,overlap)]
    order=np.argsort(-abs(mean_b-mean_a),kind='stable')
    ans['largest_mean_distance_changes']=[dict(village_id=ids[i],before=mean_a[i],after=mean_b[i],delta=mean_b[i]-mean_a[i]) for i in order[:10]]
    if detail:
        ans['mean_distance_by_village']=[dict(village_id=i,before=x,after=y,delta=y-x) for i,x,y in zip(ids,mean_a,mean_b)]
    return ans


def pca_diagnostics(matrix):
    fit_pca=PCA(svd_solver='full',whiten=False).fit(matrix)
    transformed=fit_pca.transform(matrix); ratio=fit_pca.explained_variance_ratio_; cum=ratio.cumsum()
    ranks={f'p{k}':int(np.searchsorted(cum,k/100)+1) for k in (80,90)}
    full=matrix.shape[1]
    record=dict(mean=fit_pca.mean_.tolist(),components=fit_pca.components_.tolist(),explained_variance=fit_pca.explained_variance_.tolist(),
                explained_ratio=ratio.tolist(),cumulative=cum.tolist(),dimensions=ranks,solver='full',whiten=False,fit_ids=matrix.index.tolist(),
                ordered_features=matrix.columns.tolist(),sklearn=version('scikit-learn'),diagnostics=[],policy='diagnostic only; no model candidate added')
    d=pdist(matrix.to_numpy())
    audit.require(np.allclose(d,pdist(transformed),rtol=0,atol=1e-10),'Full PCA distance preservation')
    for k in sorted(set(ranks.values())|{full}):
        reduced=pd.DataFrame(transformed[:,:k],index=matrix.index); rmse=np.sqrt(np.mean((matrix.to_numpy()-(transformed[:,:k]@fit_pca.components_[:k]+fit_pca.mean_))**2))
        record['diagnostics'].append(dict(components=k,reconstruction_rmse=rmse,max_absolute_native_distance_error=float(np.max(abs(d-pdist(reduced)))),
                   **compare(matrix,reduced,detail=False)))
    return record


def inspect_thresholds(candidates,cohort,training,frames,geo,prior,unit31,unit34,unit35):
    route,spec,period=cohort; expecteds={(r['feature_set'],r['threshold']):r for r in unit31 if
              r['specification']==spec and r['period']==period and r['definition']=='B_min_denominator'}
    spatial={(r['policy'],r['threshold']):r for r in unit34['selection'] if r['period']==period and spec=='S0'}
    low={(r['group'],r['threshold']):r for r in unit35['thresholds'] if r['spec']==spec and r['period']==period and r['rule']=='B_min_denominator'}
    results=[]
    for name in ('M03','M07','M09','M07-Strict'):
        for t in (0,5,10,20,30,50):
            c=candidates[name]|{'threshold':t}; P=profile(c,cohort,training,frames,geo,prior)
            group=c['feature_set']; base=group.replace('-strict',''); kept=geo.index[P['eligible']].tolist(); covered=coverage(P,geo)
            old=expecteds[base,t]; match=(covered['villages'],covered['observed'])==(old['retained_N'],old['retained_accidents'])
            audit.require(match,'Unit 3.1 threshold counts')
            match_area=None; match_low=kept==low[base,t]['eligible_ids'] and np.isclose(covered['kept_area'],low[base,t]['area_km2'])
            if spec=='S0':
                row=spatial[base,t]; match_area=kept==row['retained_ids'] and np.isclose(covered['kept_area'],row['retained_area_km2'])
            audit.require(match_low and match_area is not False,'Unit 3.4/3.5 threshold IDs/area')
            results.append(dict(route=route,specification=spec,period=period,feature_set=group,threshold=t,ids=kept,
                                counts_unit31=match,ids_area_unit34=match_area,ids_area_unit35=match_low,**covered))
    return results


def run(root,info,registry,geo,frames,contracts,unit31,unit34,prior):
    root=Path(root); out=root/OUT; out.mkdir(parents=True,exist_ok=True)
    features=feature_sets(registry); candidates=catalog(features); ids=geo.index.to_numpy()
    data,audits=audit_candidates(read_candidates(root,FIT_COHORTS),frames,geo,contracts,prior)
    prev=json.loads((root/PREVIOUS).read_text('utf8'))['tables']
    fits,matrices,coverage_rows,metrics,extremes,parameters={}, {}, [], {}, {}, {}
    comparisons,thresholds,pca,recommendations=[],[],{},{}
    stage_before_2025=[]
    a,b=FIT_COHORTS[0],FIT_COHORTS[-1]

    def evaluate(c,cohort,variant='fit',pars=None,fixed_spec=None,profile_data=None):
        key=':'.join([*cohort,c['candidate_id'],variant]); P=profile(c,cohort,profile_data or data,frames,geo,prior,fixed_spec)
        if pars is None and not P['failed']:
            pars=fit(c,P,ids,cohort,variant)
            parameters[pars['parameter_id']]=pars
        if pars is not None:
            audit.require(pars['feature_names_in']==c['features'] and pars['candidate']['method']==c['method'] and
                          pars['prior_ids']==P['prior_ids'], f'Parameter compatibility {key}')
            if cohort[0]=='B':
                audit.require(pars['fit_period']=='2024' and pars['fit_specification']=='S0', 'Route B fitting isolate')
        info_row,matrix,x=describe(c,cohort,variant,P,pars,geo)
        info_row['matrix_key']=key
        metrics[key]=info_row; extremes[key]=x
        if matrix is not None:
            matrices[key]=matrix
        fits[key]=pars
        coverage_rows.append(pd.DataFrame(dict(matrix_key=key,candidate_id=c['candidate_id'],route=cohort[0],specification=cohort[1],period=cohort[2],
            variant=variant,parameter_id=pars['parameter_id'] if pars else '',village_id=ids,district=geo.district.to_numpy(),
            village=geo.village.to_numpy(),minimum_valid_denominator=P['minimum'],observed_accidents=P['obs'],fixed_area_km2=geo.area_km2.to_numpy(),
            raw_eligible=P['eligible'],estimate_complete=P['finite'],logical_violation=P['logic'],eligible=P['usable'],reason=P['reason'])))
        return key

    def record(kind,l,r,reason,**extra):
        results=compare(matrices[l],matrices[r]) if l in matrices and r in matrices else dict(status='candidate_failed',common_n=0)
        comparisons.append(dict(kind=kind,before=l,after=r,reason=reason,**extra,**results))

    main_keys={}
    for cohort in (a,b):
        route=cohort[0]; keys={name:evaluate(c,cohort) for name,c in candidates.items()}; main_keys[route]=keys
        thresholds.extend(inspect_thresholds(candidates,cohort,data,frames,geo,prior,unit31,unit34,prev))
        for left,right,reason in CONTROLS:
            record('controlled',keys[left],keys[right],reason,route=route)
        for name,key in keys.items():
            if name!='M03':
                record('M03_reference',keys['M03'],key,'M03 對照',route=route)
            if name not in ('M01','M02') and candidates[name]['category']=='core':
                for raw in ('M01','M02'):
                    record('raw_reference',keys[raw],key,'原比例基準對照',route=route)
        for name in ('M03','M04'):
            for t in (5,10):
                child=name+f'-T{t}'; fixed=evaluate(candidates[child],cohort,'fixed_T0',fits[keys[name]])
                record('threshold_select',keys[name],fixed,'沿用 T0 參數，僅樣本改變',route=route,threshold=t)
                record('threshold_refit',fixed,keys[child],'同一門檻樣本，重估尺度',route=route,threshold=t)
                par0=fits[keys[name]]; part=fits[keys[child]]
                if part is not None:
                    comparisons[-1]['max_center_delta']=float(max(abs(np.array(part['centers'])-par0['centers'])))
                    comparisons[-1]['max_relative_scale_delta']=float(max(abs(np.array(part['scales'])/par0['scales']-1)))
        pca[route]=pca_diagnostics(matrices[keys['M03']]); pca[route]['preprocessing_parameter_id']=fits[keys['M03']]['parameter_id']
        pca[route]['fit_period']=cohort[2]; pca[route]['pca_parameter_id']=fingerprint(pca[route])
        recommendations[route]=[]
        for name,c in candidates.items():
            key=keys[name]; item=metrics[key]
            model_rows=[r for r in prev['recommendations'] if r['route']==route and r['method']==c['method']]
            prior_evidence=model_rows[0] if model_rows else None
            controlled=compare(matrices[keys['M03']],matrices[key],detail=False) if key in matrices else None
            base_raw=matrices[keys['M01']].index.intersection(matrices[key].index) if key in matrices else []
            raw_before=frames[cohort[1:]].loc[base_raw,c['features']].to_numpy(float)
            est_before=profile(c,cohort,data,frames,geo,prior)
            current=est_before['estimate'][geo.index.isin(base_raw)]
            variance_retained=(current.var(0,ddof=1)/raw_before.var(0,ddof=1)).tolist() if len(current)>1 else []
            role='主優先候選' if name in ('M03','M04') else '必要原比例基準' if name in ('M01','M02') else '限量敏感度比較'
            if item['status']!='ok':
                role='不適用'
            recommendations[route].append(dict(candidate_id=name,role=role,reason=c['reason'],input_period=cohort[2],
                validity=item['status'],logical_violations=int(est_before['logic'].sum()),coverage=item['coverage'],
                variance_retained_before_scaling=variance_retained,prior_evidence=prior_evidence,
                block_contribution=item.get('block_contribution'),feature_scale_range=[min(fits[key]['scales']),max(fits[key]['scales'])] if fits[key] else None,
                distance_spearman_to_M03=controlled.get('spearman') if controlled else None,
                nn5_overlap_to_M03=controlled.get('nn',{}).get('5',{}).get('overlap',{}).get('mean') if controlled else None,
                low_denominator=[r for r in extremes[key] if r['minimum']<=4],
                burden_definition_overlap='多人受傷與 C 共用事故事實；只作敏感度' if c['feature_set'].startswith('A2') else '未納多人受傷',
                pca='Diagnostic only',fixed_2024=route=='B'))

    # Save and reread the 2024-only candidate order, evidence and parameters before access to 2025 candidate values.
    fit_only={pid:r for pid,r in parameters.items() if r['fit_route']=='B'}
    frozen={'route':'B','selection_period':'2024','candidate_order':list(candidates),'sensitivity_order':[k for k in metrics if k.startswith('B:')],
            'registry':candidates,'recommendations':recommendations['B'],'fit_parameters':fit_only,'candidate_parameter_ids':{
                name:fits[key]['parameter_id'] if fits[key] else None for name,key in main_keys['B'].items()},'pca_diagnostic':pca['B'],
            'pretest_geometry':{k:metrics[k]['matrix_sha256'] for k in metrics if k.startswith('B:') and metrics[k]['status']=='ok'},
            'method_evidence_sha256':fingerprint(recommendations['B']),'input_versions':info,
            'time_policy':'candidate rows for 2025 are opened only after this file is written and hash verified'}
    frozen_path=out/'route_b_2024_frozen_pipeline.json'; write_json(frozen_path,frozen); frozen_hash=audit.sha(frozen_path)
    fixed=json.loads(frozen_path.read_text('utf8')); stage_before_2025.append('save and hash 2024 manifest')
    audit.require(fixed['candidate_order']==list(main_keys['B']) and fixed['method_evidence_sha256']==fingerprint(recommendations['B']), 'Frozen manifest order')
    table2025=read_candidates(root,[TEST_COHORT],(frozen_path,frozen_hash)); stage_before_2025.append('read 2025 candidate rows with frozen-manifest guard')
    test,test_audits=audit_candidates(table2025,frames,geo,contracts,prior); audits+=test_audits
    thresholds.extend(inspect_thresholds(candidates,TEST_COHORT,test,frames,geo,prior,unit31,unit34,prev))
    temporal=[]
    for name in fixed['candidate_order']:
        pid=fixed['candidate_parameter_ids'][name]
        if pid is None:
            temporal.append(dict(candidate_id=name,status='frozen_candidate_failed'))
            continue
        key2025=evaluate(fixed['registry'][name],TEST_COHORT,'frozen_2024',fixed['fit_parameters'][pid],profile_data=test)
        key2024=main_keys['B'][name]; m2024,m2025=metrics[key2024],metrics[key2025]
        audit.require(m2025['parameter_id']==pid==m2024['parameter_id'] and m2024['features']==m2025['features'],'Temporal freeze identity')
        P=matrices[key2025]; prior_matrix=matrices[key2024]; common=P.index.intersection(prior_matrix.index).sort_values()
        audit.require('6301100044' not in P.index and P.shape[1]==prior_matrix.shape[1],'2025 key and width')
        temporal.append(dict(candidate_id=name,train_key=key2024,test_key=key2025,parameter_id=pid,n2024=len(prior_matrix),n2025=len(P),
                             common=len(common),common_ids=common.tolist(),dimension=P.shape[1],
                             range2024=[float(prior_matrix.min().min()),float(prior_matrix.max().max())],
                             range2025=[float(P.min().min()),float(P.max().max())],
                             means2025=P.mean().tolist(),sd2025=P.std(ddof=0).tolist(),
                             common_row_difference=summary(np.linalg.norm(P.loc[common]-prior_matrix.loc[common],axis=1))))
    audit.require(audit.sha(frozen_path)==frozen_hash and fingerprint(recommendations['B'])==fixed['method_evidence_sha256'], 'Immutable B decisions')

    for cohort in FIT_COHORTS[1:4]:
        thresholds.extend(inspect_thresholds(candidates,cohort,data,frames,geo,prior,unit31,unit34,prev))
        for name in ('M02','M03','M04'):
            main=main_keys['A'][name]; c=candidates[name]
            fixed_key=evaluate(c,cohort,'fixed_S0',fits[main],fixed_spec='S0')
            refit=evaluate(c,cohort,'refit_spec')
            record('spec_fixed',main,fixed_key,'固定 S0 先驗、Scaler、權重',route='A',specification=cohort[1])
            record('spec_refit',main,refit,'替代規格 Unit 3.5 先驗及該規格 Scaler',route='A',specification=cohort[1])
            record('spec_fixed_vs_refit',fixed_key,refit,'同一配對規格固定與重估差',route='A',specification=cohort[1])
    diag=dict(audit=audits,thresholds=thresholds,metadata={'pair_count':'n*(n-1)/2 without self',
              'tie':'exact equal Euclidean distances sorted by ascending village_id','normalization':'root mean squared distance on shared pairs',
              'tol':TOL,'prior_strength_source':'Unit 3.5 researcher candidate configuration; origin as pre-specified or tuned not established',
              'frozen_sha256':frozen_hash,'temporal_access_sequence':stage_before_2025,'Gongguan':'2025 zero denominator; never imputed',
              'high_strength_evidence':{route:[r for r in prev['recommendations'] if r['route']==route and r['method'] in ('city50','city100','laplace','jeffreys')] for route in ('A','B')}},
              matrices=metrics,extreme_villages=extremes,comparisons=comparisons,pca=pca,temporal=temporal,
              recommendations=recommendations,main_keys=main_keys)
    registry_out=dict(candidate_definitions=candidates,feature_sets=features,workflow_steps=STEPS,comparisons=CONTROLS,
        input_versions=info,scope='D original, candidates only',missing_policy='Require original valid ratios; no imputation or permanent exclusions',
        route_A='S0 Pooled with S1–S3 specification comparisons',route_B='S0 2024 fits; S0 2025 frozen transformation',
        matrix_schema=['matrix_key','candidate_id','route','specification','period','variant','village_id','feature','value','parameter_id'],
        feature_order='Per matrix manifest; CSV sorted by matrix append order, then feature order, then village ID',
        manifest=[{k:m[k] for k in ('matrix_key','candidate_id','route','specification','period','variant','features','threshold','parameter_id','coverage','status','dimension')}
                  | {'matrix_sha256':m.get('matrix_sha256')} for m in metrics.values()],
        output_hash_contract='UTF-8 wide serialization, village_id ordered, header order as manifest, newline LF and floats %.17g',
        route_B_freeze={'path':str((OUT/frozen_path.name).as_posix()),'sha256':frozen_hash})
    write_json(out/'candidate_pipeline_registry.json',registry_out)
    write_json(out/'candidate_preprocessing_parameters.json',{'parameters':parameters,'pca_diagnostics':pca,
               'input_versions':info,'route_b_freeze_sha256':frozen_hash})
    eligibility=pd.concat(coverage_rows,ignore_index=True)
    eligibility.to_csv(out/'candidate_sample_eligibility.csv',index=False,lineterminator='\n',float_format='%.17g')
    parts=[]
    for key,frame in matrices.items():
        record_meta=metrics[key]
        rows=frame.reset_index().melt(id_vars='village_id',var_name='feature',value_name='value')
        for k in ('matrix_key','candidate_id','route','specification','period','variant','parameter_id'):
            rows[k]=record_meta[k]
        parts.append(rows[registry_out['matrix_schema']])
    with (out/'candidate_feature_matrices.csv.gz').open('wb') as raw:
        with gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0) as zipped:
            with io.TextIOWrapper(zipped,encoding='utf8',newline='') as stream:
                pd.concat(parts,ignore_index=True).to_csv(stream,index=False,lineterminator='\n',float_format='%.17g')
    return diag,matrices,parameters
