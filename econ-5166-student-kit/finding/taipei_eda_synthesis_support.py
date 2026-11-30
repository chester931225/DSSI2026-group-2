"""Unit 3.7 frozen evidence, matrix audit and prospective plan. No model fitting."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import os

import numpy as np
import pandas as pd

import taipei_preprocessing_candidate_support as prep

OUT=Path('finding/assets/taipei_eda_synthesis_and_clustering_readiness')
PROTOCOL=OUT/'clustering_analysis_protocol.json'
SOURCE=prep.OUT
FROZEN=SOURCE/'route_b_2024_frozen_pipeline.json'
METHOD_EVIDENCE='b61587f74f8b4edb42d05d8ec7b8dbccf3333eb9184712060077329efeacbf70'
CORE36={
    'finding/taipei_preprocessing_candidate_selection.ipynb':'7210322d98c85277d5868321b040802fe9ce22e65ef0edf0650384d8fb5aa41a',
    'finding/taipei_preprocessing_candidate_support.py':'e8ab91313eef34c2600c0e4530de9e2a3f38c01d3d10d92588af4f66224f9e70',
    'finding/taipei_preprocessing_candidate_plots.py':'afd6b1ec2b8a700734c41e17cc25a1d1cbedb580531d8dd2a2284649f6a3273b',
    **{(SOURCE/k).as_posix():v for k,v in {
        'candidate_feature_matrices.csv.gz':'064c61d309f1f21fc7642017885114aa4b6ba54dadfd76b5ca5d64e7a2ec880a',
        'candidate_sample_eligibility.csv':'329e0def610e077e9814877e812488ac465824e6e29d8422db0185a39a0aad56',
        'candidate_preprocessing_parameters.json':'39f64a9e641522d6c5a23b7c6b62b6cb2d3f992f51b23f184b0d7947de70fb53',
        'candidate_pipeline_registry.json':'ce90ffe0db8c92c1795ad40dbfe37614b11849279afff7efbe1eefda2c1a0298',
        'preprocessing_diagnostics.json':'cb2dec73909b563ee97f2e3fd4bcbf390c22ccca4eedd6269029d2f1fe270d07',
        FROZEN.name:'255776ea972b4bd1ec1285813ee4a6c196b56deaf53d4fc0ef616073237da3f5',
    }.items()},
}
ARTIFACTS={
 '3.1':('taipei_analytical_dataset_audit','audit_tables.json','taipei-analytical-dataset-audit-completion.md'),
 '3.2':('taipei_univariate_distribution_analysis','distribution_tables.json','taipei-univariate-distribution-completion.md'),
 '3.3':('taipei_feature_dependence_analysis','dependence_tables.json','taipei-feature-dependence-completion.md'),
 '3.4':('taipei_spatial_heterogeneity_analysis','spatial_tables.json','taipei-spatial-heterogeneity-completion.md'),
 '3.5':('taipei_low_count_proportion_estimation','proportion_estimation_tables.json','taipei-low-count-proportion-completion.md'),
 '3.6':('taipei_preprocessing_candidate_selection','preprocessing_diagnostics.json','taipei-preprocessing-candidate-completion.md'),
}
TOL=1e-10


def require(ok,message):
    if not ok:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_file(path,expected):
    require(path.is_file(),f'Missing necessary input: {path}')
    require(sha(path)==expected,f'SHA-256 mismatch: {path}')


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def write(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(prep.audit.clean(value),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8',newline='\n')


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf8')).hexdigest()


def verify_order(observed,expected,allowed):
    require(list(observed)==list(expected) and len(set(expected))==len(expected) and set(expected)<=allowed and
            not ({'strict_intersection_ratio','intersection_ratio'}<=set(expected)), 'Feature order or Dataset A contract mismatch')


def verify_frozen(pid_train,pid_test,expected,record):
    require(pid_train==pid_test==expected and record['parameter_id']==expected and
            (record['fit_route'],record['fit_specification'],record['fit_period'])==('B','S0','2024'), 'Frozen 2024 parameter mismatch')


def load(root):
    root=Path(root)
    for rel,v in CORE36.items():
        verify_file(root/rel,v)
    info,registry,geo,frames,contracts,*_=prep.load(root)
    prior=info['handoff'].copy(); require(len(prior)==20 and len(info['chapter2']['five_output_hashes'])==5,'Fixed version manifest count')
    info['handoff'] |= CORE36
    files={u:root/'finding/assets'/stem/name for u,(stem,name,_) in ARTIFACTS.items()}
    data={u:x.get('tables',x) for u,path in files.items() for x in [read(path)]}
    catalog=read(root/SOURCE/'candidate_pipeline_registry.json')
    params=read(root/SOURCE/'candidate_preprocessing_parameters.json')
    frozen=read(root/FROZEN)
    require(frozen['method_evidence_sha256']==METHOD_EVIDENCE==digest(frozen['recommendations'])==digest(data['3.6']['recommendations']['B']), 'Frozen evidence fingerprint')
    require(catalog['route_B_freeze']['sha256']==params['route_b_freeze_sha256']==CORE36[FROZEN.as_posix()], 'Frozen file cross reference')
    return dict(root=root,info=info,registry=registry,geo=geo,frames=frames,contracts=contracts,data=data,catalog=catalog,parameters=params,frozen=frozen)


def audit_matrices(root,loaded):
    root=Path(root); reg=loaded['catalog']; params=loaded['parameters']['parameters']; freeze=loaded['frozen']; diag=loaded['data']['3.6']
    ids=loaded['geo'].index.to_numpy(); ordinary=loaded['frames']; contracts=loaded['contracts']
    by_registry={r['column_name']:r for r in loaded['registry']['features']}
    allowed=set(loaded['registry']['candidate_feature_sets']['A2'])|set(loaded['registry']['candidate_feature_sets']['strict_intersection_alternative'])
    dataset_a={f'data/processed/taipei_dataset_a_{period}.csv' for period in ('annual','pooled')}
    require(all(set(by_registry[f]['source_dataset'])==dataset_a for f in allowed),'Dataset A lineage')
    typed={k:'string' for k in ('matrix_key','village_id','feature','parameter_id','candidate_id','route','specification','period','variant')}
    long=pd.read_csv(root/SOURCE/'candidate_feature_matrices.csv.gz',dtype=typed,converters={'value':float},keep_default_na=False)
    elig=pd.read_csv(root/SOURCE/'candidate_sample_eligibility.csv',dtype=typed,keep_default_na=False)
    require(list(long.columns)==reg['matrix_schema'] and len(long)==293973 and not long.duplicated(['matrix_key','village_id','feature']).any(), 'Long table shape or primary key')
    require(np.isfinite(long.value).all() and len(elig)==36480 and not elig.duplicated(['matrix_key','village_id']).any(),'Value or eligibility primary key')
    manifest={r['matrix_key']:r for r in reg['manifest']}; require(len(manifest)==len(reg['manifest'])==80 and len(params)==45,'Manifest and parameter counts')
    mg={k:g for k,g in long.groupby('matrix_key',sort=False)}; eg={k:g.set_index('village_id') for k,g in elig.groupby('matrix_key',sort=False)}
    require(set(manifest)==set(mg)==set(eg)==set(diag['matrices']), 'Matrix key coverage')
    require(reg['feature_sets']==prep.feature_sets(loaded['registry']), 'Registered four feature sets')
    for pid,v in params.items():
        require(pid==v['parameter_id']==digest({k:x for k,x in v.items() if k!='parameter_id'}),'Parameter fingerprint')
        require(len(v['fit_ids'])==len(set(v['fit_ids']))==v['n_samples_seen'] and set(v['fit_ids'])<=set(ids), 'Fit IDs')
        verify_order(v['feature_names_in'],v['candidate']['features'],allowed)
        require(len(v['centers'])==len(v['scales'])==len(v['weights'])==len(v['prior_ids'])==len(v['feature_names_in']) and
                np.isfinite(v['centers']).all() and np.all(np.array(v['scales'])>0) and np.all(np.array(v['weights'])>0) and
                np.allclose(np.sqrt(v['weights']),v['root_weights']), 'Fitted parameter width or weights')
        if v['fit_route']=='B':
            verify_frozen(pid,pid,pid,v)
            require(freeze['fit_parameters'][pid]==v and all(s.startswith('B/S0/2024/') for s in v['prior_ids']), '2024 prior and parameter manifest')
    count={}; reconstructed={}; sample_sets={}
    for k,v in manifest.items():
        frame=ordinary[v['specification'],v['period']]; f=v['features']; item=reg['candidate_definitions'][v['candidate_id']]
        g=mg[k]; e=eg[k]; par=params[v['parameter_id']]
        for field in ('route','specification','period','candidate_id','variant','parameter_id'):
            require(g[field].eq(v[field]).all() and e[field].eq(v[field]).all(),f'Row identity {field}: {k}')
        verify_order(g.feature.drop_duplicates(),f,allowed); verify_order(f,reg['feature_sets'][item['feature_set']],allowed)
        verify_order(par['feature_names_in'],f,allowed)
        require(list(e.index)==list(ids) and len(e)==456 and g.value.notna().all(),f'Fixed skeleton or no finite values {k}')
        denom=frame[contracts.loc[f,'denominator'].tolist()].to_numpy(dtype=int).min(axis=1)
        obs=frame[prep.REGION.COUNT].to_numpy(dtype=int)
        valid=(denom>0)&(denom>=v['threshold'])&np.isfinite(frame[f].to_numpy(dtype=float,na_value=np.nan)).all(axis=1)
        require(np.array_equal(e.minimum_valid_denominator,denom) and np.array_equal(e.observed_accidents,obs) and
                np.array_equal(e.raw_eligible,valid) and np.array_equal(e.eligible,valid) and np.array_equal(e.estimate_complete,denom>0) and
                not e.logical_violation.any() and e.loc[denom==0,'reason'].eq('zero_or_missing_raw').all(),f'Eligibility {k}')
        use=ids[valid]
        require(set(g.village_id)==set(use) and len(g)==len(use)*len(f) and v['coverage']['actual']==len(use) and
                v['dimension']==len(f) and np.isclose(e.loc[e.eligible,'fixed_area_km2'].sum(),v['coverage']['kept_area']),f'Matrix size {k}')
        m=g.pivot(index='village_id',columns='feature',values='value').loc[use,f]
        require(np.isfinite(m.to_numpy()).all(),f'Unexpected NA {k}')
        encoded=m.to_csv(float_format='%.17g',lineterminator='\n').encode('utf8')
        require(hashlib.sha256(encoded).hexdigest()==v['matrix_sha256']==diag['matrices'][k]['matrix_sha256'],f'Matrix SHA {k}')
        if v['variant'] in ('fit','refit_spec'):
            require(list(use)==par['fit_ids'] and par['fit_period']==v['period'] and par['fit_specification']==v['specification'], f'Fit labels {k}')
        if v['period']=='2025':
            require('6301100044' not in use and e.at['6301100044','minimum_valid_denominator']==0, '2025 Gongguan')
        reconstructed[k]=m; sample_sets[k]=set(use)
        count[k]={'n':len(use),'dimension':len(f),'sha256':v['matrix_sha256'],'parameter_id':v['parameter_id']}
    temporal=[]
    for rec in diag['temporal']:
        name,key1,key2=rec['candidate_id'],rec['train_key'],rec['test_key']; a,b=sample_sets[key1],sample_sets[key2]
        pid=count[key2]['parameter_id']; verify_frozen(count[key1]['parameter_id'],pid,freeze['candidate_parameter_ids'][name],params[pid])
        require(manifest[key1]['period']=='2024' and manifest[key2]['period']=='2025' and manifest[key2]['variant']=='frozen_2024' and
                count[key1]['sha256']==freeze['pretest_geometry'][key1], 'Frozen fit and apply manifest')
        require(sorted(a&b)==rec['common_ids'] and (len(a),len(b),len(a&b))==(rec['n2024'],rec['n2025'],rec['common']), 'Temporal samples')
        temporal.append(dict(candidate_id=name,parameter_id=pid,train=key1,test=key2,both=sorted(a&b),only2024=sorted(a-b),only2025=sorted(b-a),neither=sorted(set(ids)-(a|b)),
            n2024=len(a),n2025=len(b),common=len(a&b)))
    required={f'{r}:S0:{p}:{m}:fit' for r,p in [('A','Pooled'),('B','2024')] for m in ('M01','M02','M03','M04')}
    required|={'B:S0:2025:M03:frozen_2024','B:S0:2025:M04:frozen_2024','A:S0:Pooled:M03-T5:fit','B:S0:2024:M03-T10:fit',
               'A:S1:Pooled:M03:fixed_S0','A:S1:Pooled:M03:refit_spec'}
    require(required<=set(count) and len(temporal)==18,'Necessary candidates and frozen transform count')
    return {'n_matrices':len(count),'n_parameters':len(params),'matrix_rows':len(long),'eligibility_rows':len(elig),
            'n_frozen_transforms':len(temporal),'matrix_manifest':count,'required_examples':sorted(required),'temporal':temporal},reconstructed


def rows(data,**filter_by):
    return [r for r in data if all(r.get(k)==v for k,v in filter_by.items())]


def evidence(loaded,audit,matrices):
    a,b,c,s,l,p=(loaded['data'][u] for u in ARTIFACTS)
    annual=rows(a['sample_inventory'],specification='S0'); distributions=rows(b['accident_distributions'],specification='S0',period='Pooled')
    redundancy=c['covariance_and_redundancy']['S0/Pooled']; ranking=c['ranking']['S0/Pooled']['A2']['abs_pearson'][0]
    side='side_collision_ratio'; group=loaded['frames']['S0','Pooled']; districts=group.district_name
    decomposition=s['decomposition']; check=[]
    for r in decomposition:
        x=group[r['feature']].to_numpy(float); grand=x.mean(); estimates=pd.Series(x).groupby(districts.to_numpy()).agg(['mean','size'])
        total=np.var(x,ddof=0)*len(x); between=np.sum(estimates['size']*(estimates['mean']-grand)**2)
        require(np.allclose([total,total-between,between],[r['total'],r['within'],r['between']],rtol=0,atol=TOL),'Independent district SS')
        check.append({'feature':r['feature'],'within_share':(total-between)/total,'between_share':between/total})
    moran=rows(s['moran'],spec='S0',period='Pooled',feature=side)
    w=read(Path(loaded['root'])/prep.source.spatial.ASSETS/'spatial_weights.json'); x=group[side].astype(float)
    for r in moran:
        edges=w['undirected_edges'][r['weight']]; degree=Counter(i for edge in edges for i in edge); center=sum(x.loc[list(degree)])/len(degree)
        z=x-center; den=sum(z[i]**2 for i in degree)
        val=sum(z[i]*z[j]*(1/degree[i]+1/degree[j]) for i,j in edges)/den
        require(np.isclose(val,r['I'],rtol=0,atol=TOL) and len(degree)==r['n'],'Independent Moran I')
    primary=loaded['registry']['candidate_feature_sets']['A2']; ss={}; highest={}; ss_ex=[]; moran_ex=[]
    for route in ('A','B'):
        points=[x for x in l['spatial'] if x['route']==route and x['feature'] in primary]; ss[route]=[sum(x['within_ss']>x['between_ss'] for x in points),len(points)]
        ss_ex += [dict(route=route,feature=x['feature'],method=x['method'],threshold=x['threshold'],between_share=x['between_share']) for x in points if x['within_ss']<=x['between_ss']]
        candidates={}
        for x in points:
            for k,v in x['weights'].items():
                candidates.setdefault((x['method'],x['threshold'],k),{})[x['feature']]=v['I']
        highest[route]=[sum(max(v,key=v.get)==side for v in candidates.values()),len(candidates)]
        moran_ex += [dict(route=route,method=m,threshold=t,weight=w,winner=max(v,key=v.get),winner_I=max(v.values()),side_I=v[side])
                     for (m,t,w),v in candidates.items() if max(v,key=v.get)!=side]
    require(ss=={'A':[318,324],'B':[324,324]} and highest=={'A':[144,144],'B':[143,144]} and len(ss_ex)==6 and len(moran_ex)==1,'Archived Finding sensitivity counts')
    for r in rows(p['comparisons'],kind='controlled'):
        if r['before'].split(':')[3]=='M03' and r['after'].split(':')[3]=='M04':
            left,right=(matrices[r[key]].to_numpy() for key in ('before','after')); require(len(left)==len(right)==456,'Common M03/M04')
            tri=np.triu_indices(len(left),1); vec=[np.linalg.norm(z[tri[0]]-z[tri[1]],axis=1) for z in (left,right)]
            from scipy.stats import spearmanr
            require(np.isclose(spearmanr(*vec).statistic,r['spearman'],rtol=0,atol=TOL),'Independent controlled geometry')
    var=[]
    for route in ('A','B'):
        for method in ('eb','compatible'):
            rec=rows(l['tradeoff'],route=route,group='A2',method=method,threshold=0)[0]
            var.append(dict(route=route,method=method,side_retained=rec['features'][side]['variance_retained']))
    select=[{k:r[k] for k in ('route','period','threshold','villages','observed','accident_share','area_share')}
            for r in p['thresholds'] if r['specification']=='S0' and r['feature_set']=='A1']
    levels=[{k:rec[k] for k in ('candidate_id','n2024','n2025','common','only2024','only2025','neither')} for rec in audit['temporal'] if rec['candidate_id'] in ('M03','M03-T5','M03-T10')]
    for rec,v in zip(levels,[(456,455,455),(445,451,445),(432,433,422)]):
        require((rec['n2024'],rec['n2025'],rec['common'])==v,'Threshold transitions')
    return dict(samples=annual,denominators=rows(a['effective_denominators'],period='Pooled',specification='S0'),distributions=distributions,
                ranking=ranking,redundancy={k:{key:v for key,v in redundancy[k].items() if key in ('correlation_rank','vif','N')} for k in ('A1','A2')},
                injury_pair=rows(c['injury_C_pairs'],period='Pooled',feature='mean_injuries_per_accident')[0],
                finding=dict(raw_decomposition=check,moran=moran,ss_counts=ss,moran_counts=highest,ss_exceptions=ss_ex,moran_exceptions=moran_ex),
                proportion_evidence={'recommendations':l['recommendations'],'side_variance':var,'validation_repeats':len(l['validation_repeats']),
                'eb_complete':sum(r['status']=='ok' for k,r in read(Path(loaded['root'])/prep.PRIORS)['prior_records'].items() if k.endswith('/eb'))},
                controlled=[{k:r[k] for k in ('route','before','after','spearman','pearson','common_n','reason')}|{'nn5':r['nn']['5']['overlap']['mean']} for r in rows(p['comparisons'],kind='controlled')],
                block_contributions={route:{m:p['matrices'][p['main_keys'][route][m]]['block_contribution'] for m in ('M03','M04')} for route in ('A','B')},
                pca={route:{'dimensions':r['dimensions'],'diagnostics':[{'components':v['components'],'spearman':v['spearman'],'nn5':v['nn']['5']['overlap']['mean'],'rmse':v['reconstruction_rmse']} for v in r['diagnostics']]} for route,r in p['pca'].items()},
                eligibility=select,temporal_thresholds=levels,independent={'district_ss':9,'moran_weights':4,'controlled_geometry':2,'rtol':0.,'atol':TOL})


def research_questions(root):
    project=(root/'PROJECT.md').read_text(encoding='utf8')
    scope=project.split('## Research Question',1)[1].split('### Confirmed Research Settings',1)[0]
    existing=[line.strip('| ').split(' | ',1) for line in scope.splitlines() if line.startswith('| RQ')]
    require([a.split()[0].split('（')[0] for a,_ in existing]==[f'RQ{i}' for i in range(1,7)],'Official RQ mapping')
    descriptions=[('direct descriptive evidence','區內／區間變異、側撞 Moran I 及敏感度','3.4／3.5；3.7 候選 Finding'),
      ('method preparation only','前處理候選與距離可用，群組辨識、離散性及穩定性待分析','3.6；Chapter 4'),
      ('method preparation only','B 各來源的資料契約與品質已驗證，群組條件差異待分析','Chapter 2；Chapter 5'),
      ('exploratory and method preparation','已有年度樣本資格、比例描述及凍結契約，群組轉移待分析','3.5／3.6；Unit 4.6'),
      ('deferred','D 改良版依正式架構暫緩','Chapter 6–7'),('deferred','預測延伸暫緩','Chapter 8')]
    return [dict(id=a,question=b,status=s,evidence=e,dependency=n) for (a,b),(s,e,n) in zip(existing,descriptions)]+[
      dict(id='D 原版補充（不改 RQ 編號）',question='不同事故型態群組是否具有不同事故負擔？',status='method preparation only',evidence='C 具固定定義及限制；群間比較待分析。',dependency='Chapter 5'),
      dict(id='RQ2／RQ4 穩健性延伸',question='比例估計、空間配對及年度差異下的群組穩健性？',status='method preparation only',evidence='候選比例與距離的敏感度已有描述。',dependency='Units 4.3、4.5、4.6')]


def decision_register():
    E='Established research contract'; P='Recommended primary candidate'; R='Required sensitivity'; O='Optional sensitivity'
    D='Diagnostic only'; N='Not recommended'; H='Pending human approval'
    specs=[
      ('觀察單位','固定行政里／village-year','456 里固定地理，底層 village-year','實際年度法定邊界可能不同','合併估計及逐年以里為觀察單位','共同里核對',E,'DE','2.7／3.1','按字串里碼或里年對齊'),
      ('樣本權重','行政里等權／事故加權','估計目標為地區事故組成','低分母的比例更不確定','模型等里權；profile 同時報分母加權比例','低分母與候選方法',E,'DA','3.1／3.5','不傳 sample weights'),
      ('主要配對','S0','固定界保守配對且可重現','仍有地點與行政區不一致','S0 主規格','S1 必要',E,'DE','2.2／3.4','主矩陣 S0'),
      ('配對敏感度','S1 unique','必要配對改變檢驗','固定 S0 與重擬識別不同變動','並列固定與重擬','共同里及群數對齊',R,'DE','3.4／3.6','M02/03/04 有對應矩陣'),
      ('歷史地理','S2／S3','歷史配對補充','固定框架與歷史幾何效力限制','按需要補充','先檢查 S1',O,'DE','1.7／3.6','限制比較範圍'),
      ('特徵集合','A1／A2','A1 時地碰撞；A2 可補受傷','多人受傷與 C 平均受傷 Pearson 0.833259','A1 主候選，A2 必要','M07／M08',P,'DA','3.3／3.6','B/C 不參與模型比較'),
      ('路口定義','寬鬆／嚴格','寬鬆含附近；嚴格替代已驗證','定義改變局部近鄰','寬鬆為主候選','M09，M07-Strict 補充',R,'DA','3.2／3.6','不併用兩欄'),
      ('比例估計','Block-compatible／Raw／EB','同期間拆分的 Brier 改善及邏輯相容','真值未知；較強收縮壓縮里間變異；強度來源未明','相容主候選，Raw 基準，EB 必要敏感度','M01/02、M06',P,'DA','3.5／3.6','按現有估計唯讀'),
      ('固定強度','m=5/10/20；高 m=50/100；Laplace／Jeffreys','固定強度證據可追溯','高 m 會壓縮；兩固定 0.5 方法曾違邏輯','低 m 補充，高 m 與 0.5 診斷','固定強度有限比較',O,'DA','3.5','不擴展至完整搜尋'),
      ('最低分母','T0／T5／T10','無額外門檻有較好涵蓋','低分母 Wilson 寬；平滑不增加事故','T0 主；T5／T10 敏感','T20/30/50 壓力診斷',P,'DE／DA','3.4–3.6','完成資格及不適用骨架'),
      ('標準化','Standard／Robust／None','Standard 讓各特徵單位變異','比例估計誤差仍在；Robust 不保證降低極端距離','Standard 主，Robust 補充','M01／M10 原尺度, M05',P,'DA','3.6','依訓練樣本已凍結'),
      ('特徵權重','M03 個別／M04 區塊等權','時段 50% 改為各塊等距離貢獻','特徵近鄰明顯改變','兩者並列','A2 權重 M08',P,'DA','3.6','維持行政里等權'),
      ('PCA','原維度／全或部分 PC','低冗餘且 90% 需七維','降低近鄰保留率','原 8–9 維，PCA 診斷','可用二維表示投影',D,'DA','3.3／3.6','二維投影不作模型輸入'),
      ('主要演算法','K-means','對應歐氏距離候選','可能有連續而非離散型態','獨立路線候選','Ward 同 K 對照',P,'DA','PROJECT.md／3.6','僅批准後執行'),
      ('替代演算法','Ward','同矩陣下可查演算法敏感','無原生時間外 predict','同年度同 K 比較','必要時最近中心另立規則',R,'DA','PROJECT.md','B 跨年以 K-means'),
      ('候選群數','K1 基準、K2–8、額外 9／10 需理由','有限範圍降低搜尋自由度','離散型態未確定','2–8 作事前搜尋候選','保留無穩定群組結論',H,'PM／DA','PROJECT.md','最終 K 保留學生判斷'),
      ('模型選擇','內部驗證、穩定、規模、輪廓','可兼顧研究解釋與幾何','任意總分或 B/C 造成偏誤','多準則並列；書面決策','報失敗與退化候選',H,'PM／DA','研究設計','正式擬合後審查'),
      ('時間隔離','2024 凍結／2025 fixed assign','18 套已有同參數 ID','研究者看過 2025 描述','B 選擇與模型中心限 2024','先保存模型決策指紋',E,'DE／DA','3.6','2025 僅載入已選定模型'),
      ('排除模型輸入','B/C、座標、分母、Wilson','定義與結果角色已分隔','空間或暴露解釋限制','排除於 A 主模型','外部對照 Chapter 5',N,'DA','Registry／3.1','保證外部資訊不回饋'),
    ]
    fs=['dimension','options','support','counterevidence','policy','required_sensitivity','status','responsible','source','chapter4']
    return [dict(id=f'D{i:02d}',**dict(zip(fs,row)),human_approval='既有契約；本次人工確認待補' if row[6]==E else 'pending_student_approval') for i,row in enumerate(specs,1)]


def risks():
    data=[
      ('Data Coverage','事故觀測不覆蓋全部交通活動','2.7／3.1 僅保留發布觀測','以觀測事故構成、固定欄位定義報告','未知觀測與通報機制','4–5'),
      ('Event Identification','缺官方跨來源唯一事故 ID','1.1／2.1 第一當事人合約','固定已驗證 record_id 與候選母體','無法單靠資料完全識別事件','4–5'),
      ('Spatial Assignment','來源行政區與點位可能不一致','2.2 S0／S1 差異','保守主規格及固定／重擬敏感度','個別里不確定','4.5'),
      ('Geographic Vintage','固定里界未必適用兩年度','1.2／1.7／2.2 歷史地理核對','固定里碼並留 S2/S3','歷史界線及地區效應未分辨','4.5–5'),
      ('MAUP','空間單元與尺度會改變結果','3.4 里與行政區分解','清楚註明里層級及替代權重','不能外推其他界線或人員','4–5'),
      ('Low Count','分母 1–4 的比例有高不確定性','3.5 Wilson；公館 2025 為零','T0、T5/T10 與分母旗標','小樣本群組指派仍脆弱','4.2–4.6'),
      ('Smoothing','收縮可能壓縮在地差異','3.5 側撞變異保留及模擬','Raw、相容及 EB 並列','未知真值、超參數不確定性','4.5'),
      ('Feature Design','定義、強度、標準化及權重具選擇','3.6 M03/M04 近鄰變化','凍結候選、限量配對及審查','限制事故組成可辨識性','4'),
      ('Clustering','資料或為連續異質性','3.6 距離診斷缺群組證據','有限搜尋，保留無穩定群組結論','群數、形狀及解釋待研究','4'),
      ('Spatial Dependence','地理近鄰可能相關','3.4 四種 Moran I','分組比較另考量空間依賴、排列限制','有效推論樣本及變異未知','4–5'),
      ('Exposure','缺完整交通暴露量','2.7 設籍人口定義及資料限制','只述事故組成與事故負擔','不能估計個人交通風險','4–5'),
      ('Temporal Validation','研究者曾接觸 2025 的描述性結果','3.1／3.6 凍結證據','模型決策另以 2024-only 凍結','非完全盲測、年度資料特性可能改變','4.6'),
      ('External Data','人口／分區／道路有時效與品質限制','2.4–2.7／3.1 B 資料來源契約','B2 品質、B3 版本和快照分列','完整實際土地使用仍缺','5'),
      ('Causality','描述性關聯不足建立因果','PROJECT.md D 原版範圍','避免生態謬誤、暴露及跨年因果推論','未測混雜及機制','4–5'),
      ('Reproducibility','Mode B、來源授權、跨機器與即時遠端待驗','Analysis-ready validator 與固定輸入','Mode A hash、冷核心及 validator','完整上游與人員交付待審','3–5'),
    ]
    return [dict(zip(('type','issue','evidence','mitigation','remaining','chapters'),x),blocks_local_technical_readiness=False) for x in data]


def external_contract(registry):
    sets=registry['candidate_feature_sets']; entries={x['column_name']:x for x in registry['features']}
    fields={'B1':sets['B1_core_external'],'B2':sets['B2_supplementary_observed']+['identified_zoning_coverage_share','uncertain_union_share'],
            'B3_primary':sets['B3_priority_external'],'B3_conditional':sets['B3_conditional_supplementary'],
            'B3_2026_snapshot':sets['B3_2026_current_supplementary'],
            'C':[n for n,e in entries.items() if e['analytical_role']=='burden_outcome'],'C_R20':sets['C_R20_sensitivity']}
    return dict(groups={k:[{z:entries[f][z] for z in ('column_name','definition','unit','temporal_reference','missing_policy','analytical_role')} for f in v] for k,v in fields.items()},
        join=['specification','village_id','year for annual'],policy='先固定 A 群組；按同期間、口徑一對一對應 B/C；B/C 排除於模型特徵、權重、K、選擇與定名。',
        limitations=['設籍人口非交通暴露；事故地點非居住地。','B2 分區是可靠辨識比例，品質欄與不確定性需並列。',
                     'B3 道路及 2026 設施快照時效有別，補充欄依 Registry。','原死亡欄與 2–30 日欄分列，R20 供敏感度。',
                     '群間比較時考量相依、缺失、來源重疊與多重比較；不推論因果。'])


def hierarchy(catalog):
    tiers={**dict.fromkeys(('M03','M04'),1),**dict.fromkeys(('M01','M02'),2),**dict.fromkeys(('M06','M07','M08','M09'),3),
           **dict.fromkeys(('M03-T5','M03-T10','M04-T5','M04-T10'),4),**dict.fromkeys(('M05','M10','M03-Fixed5','M03-Fixed10','M03-Fixed20','M07-Strict'),5)}
    result=[]
    for m in catalog['manifest']:
        nk=m['candidate_id']; var=m['variant']; spec=m['specification']; full=tiers[nk]==1 and var=='fit' and spec=='S0'
        fixed=var in ('fixed_S0','frozen_2024'); scope=4 if spec!='S0' else tiers[nk]
        role='補充情境' if spec in ('S2','S3') or scope==5 else '主要' if scope==1 and not fixed else '必要比較' if spec=='S1' or scope in (2,3,4) else '固定模型應用'
        if var=='fixed_T0':
            reason='原始 T0 前處理參數保持固定，限制至保留里；對照重擬'
        elif var=='fixed_S0':
            reason='替代配對資料套用固定 S0 先驗、尺度、權重及後續群中心'
        elif var=='refit_spec':
            reason='替代配對資料以其原估計、Scaler 及日後重擬群中心'
        elif var=='frozen_2024':
            reason='僅適用獲選 2024 模型的對應年度轉換'
        else:
            reason=catalog['candidate_definitions'][nk]['reason']
        result.append(dict(matrix_key=m['matrix_key'],route=m['route'],candidate_id=nk,specification=spec,period=m['period'],variant=var,
            tier=scope,role=role,purpose=reason,requires_full_K_search=full,only_after_primary_K=not full,
            fixed_model_application=fixed,refit_sensitivity=var=='refit_spec' or nk.endswith(('-T5','-T10')) and var=='fit',sha256=m['matrix_sha256']))
    return result


def chapter4_units():
    ls=[
       ('4.1','Clustering Model Design & Baseline','固定主候選模型與基準','簽核 protocol、Unit 3.6 主矩陣','等里權 K-means++ 及既定搜尋規劃','執行契約、版本、種子與基準','矩陣/權重/輸入指紋吻合','Chapter 3 核准；另行授權開始','先處理主候選與基準'),
       ('4.2','K Selection & Cluster Validation','比較有限 K 品質與規模','4.1 成果；各路線自己的訓練資料','inertia/elbow、silhouette、CH、DB、規模','指標與分群輪廓比較表','多標準、列出失敗及無穩定分群的可能','4.1','B 限 2024；K1 不算多群指標'),
       ('4.3','Cluster Stability & Algorithm Comparison','檢查起點、子樣本及算法','4.1–4.2 的短名單','多起點、固定矩陣子抽樣、Ward 同 K','穩定性、dendrogram 與共識限制','共同 ID、種子、對齊與規模核對','4.2','Ward 同年度；不稱原生時間外指派'),
       ('4.4','Cluster Profiling & Interpretation','建立事故組成輪廓','有效群組、A 原/平滑比例與分母','等里與事故分母加權、群內及地理描述','群組輪廓、低分母與命名依據','可解讀、有 N 與保留缺失','4.2–4.3','僅 A 命名；B/C 於 Chapter 5'),
       ('4.5','Preprocessing & Spatial Specification Sensitivity','分辨估計、門檻及配對影響','3.6 限量矩陣、4.2–4.4 模型','固定應用、對應重擬、共同里比較','S1 必要與 T5/10／特徵敏感度','拆解資料、前處理、中心變化','4.2–4.4','不重跑上游；S2/3 限量'),
       ('4.6','Cross-year Temporal Stability','用固定 2024 模型指派 2025','已凍結 2024 模型及對應年度矩陣','最近中心、共同里轉移、四種資格','轉移表、覆蓋、不適用里','先前凍結記錄與 hash；相同參數 ID','B 4.2–4.5 模型決策','2025 只應用；公館里 NA'),
       ('4.7','Final Cluster Selection & Delivery','綜合可解釋性與穩健性','各單元結果、人工審查','多準則比較並列；有條件交付','選擇紀錄或無穩定群組、群組資料與契約','人員審查、版本固定、外部隔離','4.1–4.6','Chapter 5 另行核准'),
    ]
    return [dict(zip(('unit','title','objective','inputs','methods','outputs','acceptance','dependency','restrictions'),r)) for r in ls]


def protocol(loaded,aud,ev):
    inf=loaded['info']; cat=loaded['catalog']; frozen=loaded['frozen']
    metrics=[
        ('Inertia','W_K=Σ_g Σ_{i∈g} ||z_i−μ_g||²','同矩陣，同尺度；K=1 可做基準','全局最小值隨 K 不增；多起點有限解可能波動。跨尺度／維度不直接比較。'),
        ('Elbow','W_(K−1)−W_K；可並列相對下降率','同資料／同尺度','下降率與曲線僅輔助；若無明顯拐點據實報告。'),
        ('Silhouette','s_i=(b_i−a_i)/max(a_i,b_i)；a 同群平均距離，b 最近其他群平均距離','2 ≤有效群數<N；singleton 按 sklearn 為 0','範圍 −1 到 1；距離、尺度、樣本皆影響。'),
        ('Calinski–Harabasz','[B_K/(K−1)]/[W_K/(N−K)]，B_K=Σ_g n_g||μ_g−μ||²','2 ≤有效群數<N；標記 W=0 退化','大值偏好組間分離，多個 K 不可無條件比較。'),
        ('Davies–Bouldin','K⁻¹ Σ_i max_(j≠i) [(s_i+s_j)/d(μ_i,μ_j)]，s 群內至中心平均距離','2 ≤有效群數<N 且中心距離可定義；重合中心明示','較小通常較集中／分離；與特徵度量綁定。'),
        ('Cluster size','n_g、n_g/N、min_g n_g','有效 N 及共同樣本分母','小群須結合穩定與輪廓，另報失敗／空群；無任意最小群門檻。'),
        ('Per-cluster silhouette','按群列 s_i 均值、中位數、分布與負值比例','同 silhouette；保留有效樣本','總平均可掩蓋小群或邊界；並列分布。'),
    ]
    route_a=dict(period='Pooled',fit_specification='S0',candidate_primary=['A:S0:Pooled:M03:fit','A:S0:Pooled:M04:fit'],
                 basis=[r for r in ev['controlled'] if r['route']=='A'],workflow=['載入固定 A 矩陣','限量 K 搜尋','並列內部評估、穩定性及輪廓',
                 '必要基準與敏感度','保存群組或無穩定群組證據','確定 A 之後才給 Chapter 5'],population='S0 Pooled T0 456 里，M03/M04 八欄')
    route_b=dict(period='2024',fit_specification='S0',candidate_primary=['B:S0:2024:M03:fit','B:S0:2024:M04:fit'],
                 basis=[r for r in ev['controlled'] if r['route']=='B'],method_evidence_sha256=METHOD_EVIDENCE,
                 frozen_path=FROZEN.as_posix(),frozen_sha256=CORE36[FROZEN.as_posix()],
                 workflow=['唯讀核對 2024 凍結契約及候選','僅 2024 搜尋和決定 K、參數及候選','固定群中心、模型決策、前處理與 SHA',
                           '才讀 2025 對應候選','固定 K-means 中心最近距離指派，原標籤','只對共同里比較轉移；另報資格變動'],
                 forbidden=['使用 Pooled 的 K 或排序回饋','2025 改先驗、尺度、特徵、權重、K、模型與中心','把 2025 當作完全盲測'],
                 held_out='觀測後的時間外群組指派',qualification=ev['temporal_thresholds'])
    return dict(protocol_version='1.0',approval_status='pending_student_approval',approval_evidence=None,execution_authorization=None,
        research_question='臺北市行政里交通事故組成分群，D 原版描述性／關聯設計',scope='future plan, no fitted model',
        inputs=inf['chapter2']['five_output_hashes']|inf['handoff']|inf['geography'],feature_sets=cat['feature_sets'],
        primary_features='A1；A2 必要敏感度，嚴格路口可替代。',estimate_candidates=['compatible','raw','eb','city5','city10','city20'],
        threshold_candidates=[0,5,10],scale_candidates=['standard','none','robust'],weights=['feature','block'],pca='診斷；8–9 維主候選；二維圖示可另規劃',
        hierarchy=hierarchy(cat),routes={'A':route_a,'B':route_b},units=chapter4_units(),
        algorithms={'kmeans':{'role':'primary','objective':'min Σ_g Σ_{i∈g} ||z_i−μ_g||²','sample_weight':'village equal',
                    'initialization':'k-means++','candidate_n_init':50,'candidate_max_iter':300,'candidate_seed_A':37401,'candidate_seed_B':37402,
                    'record':['matrix SHA / parameter ID','seed/n_init/max_iter/tol/version','inertia / n_iter / convergence','centers / labels / group sizes'],
                    'status':'proposed; no fit'},
                    'ward':{'role':'alternative','distance':'Euclidean','linkage':'Ward; minimize within group SSE expansion',
                    'scope':'同主要矩陣、同 K、同年度；保存 dendrogram、規模、內部指標、K-means ARI/NMI 及輪廓',
                    'application':'無原生 predict；最近訓練群中心規則若另訂，須獨立標示與核准。B 以固定 K-means 中心。'}},
        k={'candidate_range':[2,3,4,5,6,7,8],'inertia_only_baseline':1,'extensions':'9/10 需明確研究/樣本理由及學生同意','final':None},
        validation=[dict(zip(('metric','formula','applicability','limitation'),r)) for r in metrics],
        stability={'initialization':'固定矩陣及 K；用預設種子列重擬並比較 ARI/NMI、共同里與每群規模。保存 objective／收斂狀態；初始值的重啟數待核准。',
                   'subsampling':{'fraction':.8,'repeats':50,'replacement':False,'proposed_seed_A':37501,'proposed_seed_B':37502,
                                  'comparison':'固定完整前處理參數；取固定 80% 里，重擬分群，在每輪與全樣本的交集評估並保存 ID。可另報兩輪交集。',
                                  'full_preprocessing_refit':'另訂研究設計並核准；目前不涵蓋比例估計與 Scaler 重擬抽樣不確定性。'},
                   'preprocessing':'固定主要 K；相同比較里，檢視估計、尺度、權重和特徵組。不同維度以可比較標籤／輪廓為主。',
                   'specification':'S1 為必要，S2/S3 補充；對應固定及重擬。',
                   'temporal':'依固定 2024 中心與相同參數轉換，分開共同里與資格。',
                   'metrics':{'ARI':'pair agreement corrected for chance；不依標籤排列','NMI':'2I(U;V)/(H(U)+H(V))，算術常態化；不依標籤排列',
                              'transition':'共同有效里的原始成員列聯表；縱橫保留群規模','agreement':'同 K 對齊後相同標籤數/共同 N',
                              'jaccard':'|C∩D|/|C∪D| 於共同 N，未配對群另記'}},
        label_alignment=['列聯表，以 Hungarian 最大化同 K 共同樣本重疊；固定字串群序處理並列。','群數不同保留 unmatched/split/merged，不強制虛構一對一。','2025 固定中心使用原 2024 labels，不最佳化年度對齊。'],
        interpretation=['群行政里數、觀測事故數、原比例等里／Σ分子除Σ分母、候選比例摘要、標準尺度群中心、群內變異與分布。',
                        '記低分母里、地理分布與未指派；只按 Dataset A 的實際組成定名；避免高風險、環境或人口先驗命名。'],
        selection=['比較凝聚分離、跨起點與重抽樣穩定、群規模、事故輪廓可讀性及敏感度。','比較各自有效樣本並補共同里對照。',
                   '不建立任意加權總分，保留沒有穩定可解釋群組的結論。','完整 K 搜尋只給兩路線 M03/M04；基準／敏感度以主要 K 固定後有限比較。'],
        confidence=['距離最近與次近中心、差值、樣本個別 silhouette（適用時）、原最小及逐欄分母、Wilson 最大寬及其欄位、T5/T10 命中、估計方法指派一致。',
                    '旗標不校準成機率；T0 合格但較高門檻排除的里仍保留 T0 標籤及品質。公館里 2025 以零分母留在骨架。'],
        spatial_sensitivity={'S0':'保守空間配對','S1':'幾何唯一必要敏感度','S2':'歷史保守補充','S3':'歷史幾何唯一補充',
                              'fixed':'固定 S0 先驗、Scaler、權重與群中心，僅替代配對資料改變',
                              'refit':'替代規格原估計、對應 Scaler 與重擬中心；可在同樣本另以固定參數重擬中心識別其影響',
                              'scope':'S1 必要（M02/03/04 已有資料），S2/3 限量；不重跑 GIS。'},
        external=external_contract(loaded['registry']),failure_handling=['必要版本／schema／凍結不符即停；標記具體檔案與原因。',
                    '常數、非有限、失敗候選、零分母、群重合、少於 K 個 unique profile 或模型未收斂必須明示，保留骨架。',
                    '無穩定或可解讀分群時報描述性連續差異並交學生審查。'],
        planned_deliverables=['矩陣／模型契約與指紋','評估及穩定性 JSON/Notebook','群組原比例輪廓、品質與地圖','敏感度及跨年報告','Chapter 5 交接資料'],
        stop_conditions=['本單元停在學生審查。','未獨立核准 protocol 或未明確授權 Chapter 4，不進入運算。','未保存 2024 模型凍結，不讀入 2025 做模型指派。'])


def evidence_inventory(loaded,ev,aud):
    sources=loaded['info']['handoff']; root=loaded['root']
    content=[
      ('正式樣本與資格', '五項 Chapter 2 輸出', '欄位／里碼、有效分母、門檻', 'S0 三期間及分母可追蹤',[(r['period'],r['accidents']) for r in ev['samples']], '觀測與發布範圍，2025 零分母','T0 完整資格及 T5/T10', 'C 與 B 仍需群後比較'),
      ('事故比例分布', '正式資料、3.1 資格', '等里與事故加權摘要、分位與極端', '同尺度比例的變異和邊界不同',[(r['feature'],r['sd']) for r in ev['distributions']], '極端值可由低分母引起','尺度敏感度與平滑候選', '真值和暴露不可直接觀察'),
      ('依賴及冗餘', '正式比例、3.1/3.2', 'Pearson/Spearman、秩、VIF、距離', '原比例無高度線性冗餘',ev['ranking'],'非線性依賴與 B/C 來源重疊','A1 主候選／不強制 PCA', 'B/C 差異待 Chapter 5'),
      ('空間異質性', '里界、權重與正式比例', '區內區間分解、全域 Moran、配對敏感度','區內高於區間，側撞空間自相關較強',ev['finding']['moran'], 'Queen 有效 N、MAUP 與異質分母','保留里層級與地理診斷','年度及群組地理意義待查'),
      ('低分母與比例估計', '正式分子／分母、3.4 輸入', 'Wilson/EB、同期間計數拆分、模擬','平滑取捨且相容候選可用',ev['proportion_evidence']['side_variance'], 'Brier 針對同期間，真值未知','相容與 Raw/EB 並列','固定強度起源與實際群組穩健性'),
      ('前處理候選', '3.5 固定估計、正式地理資格', 'Scaler、權重、距離、近鄰、PCA、年度凍結','80 矩陣、45 參數、18 年度應用',{'matrices':aud['n_matrices'],'parameters':aud['n_parameters'],'controls':ev['controlled']},'近鄰改變非分群結果','M03/M04 並列、限量搜尋','實際模型及 K 待核准'),
    ]
    result=[]
    for u,r in zip(ARTIFACTS,content):
        stem,name,report=ARTIFACTS[u]; path=f'finding/assets/{stem}/{name}'
        result.append(dict(unit=u,**dict(zip(('purpose','inputs','method','result','numbers','limitations','implications','unresolved'),r)),
            notebook=f'finding/{stem}.ipynb',completion_report='report/'+report,numeric_source=path,expected_sha256=sources[path],
            figures=[p.relative_to(root).as_posix() for p in sorted((root/'finding/assets'/stem).glob('*.png'))]))
    return result


def delivery_inventory(root,loaded,unit37_paths):
    root=Path(root); options=os.environ.copy()|{'GIT_OPTIONAL_LOCKS':'0'}
    tracked=set(subprocess.check_output(['git','ls-files','-z','--cached','--full-name'],cwd=root,env=options).decode('utf8').split('\0'))
    top=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],cwd=root,env=options).decode('utf8').strip())
    base=root.relative_to(top).as_posix()
    manifest=loaded['info']['handoff']; formal=loaded['info']['chapter2']['five_output_hashes']
    records=[]
    for unit,(stem,tab,report) in ARTIFACTS.items():
        paths=set(p.relative_to(root).as_posix() for p in (root/'finding/assets'/stem).glob('*') if p.is_file())
        paths|={f'finding/{stem}.ipynb',f'report/{report}'}
        paths|={p for p in manifest if f'/{stem}/' in p or p.startswith(f'finding/{stem.removesuffix("_analysis").removesuffix("_estimation")}_') and '/../' not in p}
        # Resolve any support names which differ from the notebook stem by matching fixed source assignments.
        scripts={
            '3.1':['taipei_analytical_dataset_audit_support.py'],'3.2':['taipei_univariate_distribution_support.py'],
            '3.3':['taipei_feature_dependence_support.py'],'3.4':['taipei_spatial_heterogeneity_support.py','taipei_spatial_heterogeneity_plots.py'],
            '3.5':['taipei_low_count_proportion_support.py','taipei_low_count_proportion_plots.py'],
            '3.6':['taipei_preprocessing_candidate_support.py','taipei_preprocessing_candidate_plots.py']}
        paths|={'finding/'+p for p in scripts[unit]}
        for rel in sorted(paths):
            file=root/rel; require(file.is_file(),f'Inventory missing {rel}'); kind='Completion Report' if rel.startswith('report/') else '正式 Notebook' if file.suffix=='.ipynb' else '輔助圖' if file.suffix=='.png' else '分析程式' if file.suffix=='.py' else '機器可讀成果'
            records.append(dict(unit=unit,name=file.name,path=rel,type=kind,purpose='版本化 EDA 工作或交接證據',bytes=file.stat().st_size,sha256=sha(file),
                expected=manifest.get(rel),upstream=['Chapter 2 Mode A five outputs',*([f'Unit 3.{int(unit[-1])-1} fixed handoff'] if unit!='3.1' else [])],
                tracked=f'{base}/{rel}' in tracked,review='Completion Report level reviewed (student statement)',
                chapter4_required=rel in manifest or rel in formal))
    for rel in unit37_paths:
        f=root/rel; require(f.is_file(),f'Unit 3.7 inventory missing {rel}')
        kind='正式 Notebook' if f.suffix=='.ipynb' else '輔助圖' if f.suffix=='.png' else '程式' if f.suffix=='.py' else '計畫或機器可讀成果'
        records.append(dict(unit='3.7',name=f.name,path=rel,type=kind,purpose='證據綜整及分群準備',bytes=f.stat().st_size,sha256=sha(f),
            upstream=['Units 3.1–3.6 fixed handoff'],tracked=f'{base}/{rel}' in tracked,review='pending student review',
            chapter4_required=f.name in ('clustering_analysis_protocol.json','validate_taipei_clustering_ready.py','taipei_eda_synthesis_support.py')))
    require(len({r['path'] for r in records})==len(records),'Duplicate delivery inventory paths')
    return records


def human_plan(plan):
    def md_table(headers,body):
        escape=lambda x:str(x).replace('|','\\|').replace('\n',' ')
        return '\n'.join('| '+' | '.join(escape(x) for x in row)+' |' for row in [headers,['---']*len(headers),*body])
    text=['# Chapter 4 分群分析計畫（送學生審查）',
          '版本 1.0｜`pending_student_approval`｜本文件為研究計畫。正式運算須另有明確授權。',
          '## 研究範圍與資料\n\nD 原版以固定臺北市行政里為單位。先以 Dataset A 事故組成建立可解釋分類，再交付 Chapter 5 外部比較。研究問題正式編號沿用 [PROJECT.md](../../../PROJECT.md)。矩陣、硬性條件、指紋及每組用途見 [機器可讀計畫](clustering_analysis_protocol.json)。',
          '## 分層與單元\n\n第一層 M03/M04 兩路線各兩個主候選完整搜尋 K=2–8。第二層 M01/M02 為必要 Raw 基準。第三層 M06、M07、M08、M09 為估計、特徵、等區塊及嚴格路口。第四層 T5/T10 與 S1 固定／重擬，S2/S3 限量。第五層 Robust、原尺度相容、三組固定 m 和 A2-strict。第二至五層待主要 K 固定後照核准範圍比較。',
          md_table(['單元','名稱與目標','輸入與依賴','方法','交付與驗收','限制'],[[r['unit'],f"{r['title']}／{r['objective']}",f"{r['inputs']}／{r['dependency']}",r['methods'],f"{r['outputs']}／{r['acceptance']}",r['restrictions']] for r in plan['units']]),
          '## 演算法與 K\n\nK-means 以等里權最小化群內平方距離，k-means++，建議 n_init=50、max_iter=300，預擬種子 A 37401、B 37402；實際設定待核准，保存軟體版本、tol、inertia、收斂、群中心、標籤與 N。K=1 可作 inertia 基準，K=2–8 為候選；9–10 需另具實質理由。Ward 以歐氏距離與群內 SSE 增幅準則，同資料及 K 作替代檢查，附 dendrogram、群規模、輪廓與 ARI/NMI。Ward 沒有原生 predict。若另用最近訓練群中心須獨立標示並取得授權。',
          '## 內部品質、穩定性及選擇\n\n'+md_table(['指標','公式／定義','適用','限制'],[[r['metric'],r['formula'],r['applicability'],r['limitation']] for r in plan['validation']]),
          '\n'.join(f'- {v}' for v in plan['selection']),
          f"初始化穩定性的設定為 {plan['stability']['initialization']} 子樣本建議 80% 不放回、50 次、A/B 固定種子 37501/37502。{plan['stability']['subsampling']['comparison']} {plan['stability']['subsampling']['full_preprocessing_refit']}",
          md_table(['穩定性指標','用途'],list(plan['stability']['metrics'].items())),
          '## 解讀、對齊與指派可靠性\n\n'+'\n'.join(f'- {r}' for r in plan['interpretation']+plan['label_alignment']+plan['confidence']),
          '## 兩路線、配對及時間隔離\n\n'+ '\n'.join(f"- Route {k}（{plan['routes'][k]['period']}）："+' → '.join(plan['routes'][k]['workflow']) for k in ('A','B')),
          'B 的 2024 決策與模型中心需先持久化並固定指紋，才讀 2025 候選轉換；各候選參數 ID 已核對。2025 為觀測事故的時間外指派，研究者曾接觸其描述性結果。',
          md_table(['門檻','2024','2025','共同','僅 2024','僅 2025','兩年皆不合格'],[[r['candidate_id'],r['n2024'],r['n2025'],r['common'],len(r['only2024']),len(r['only2025']),len(r['neither'])] for r in plan['routes']['B']['qualification']]),
          '\n'.join(f'- {k}：{v}' for k,v in plan['spatial_sensitivity'].items()),
          '## Chapter 5、失敗處理及停止\n\n'+plan['external']['policy'],
          '\n'.join(f'- {v}' for v in plan['external']['limitations']+plan['failure_handling']+plan['stop_conditions']),
          '計畫完整欄位、版本與來源均可由 JSON 追蹤。'
          ]
    return '\n\n'.join(text)+'\n'


def workflow_figure(path):
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    from matplotlib.patches import FancyBboxPatch

    font=Path('C:/Windows/Fonts/msjh.ttc')
    if font.is_file():
        font_manager.fontManager.addfont(font)
        plt.rcParams['font.family']=[font_manager.FontProperties(fname=font).get_name(),'DejaVu Sans']
    fig,ax=plt.subplots(figsize=(15,6)); ax.set(xlim=(0,15),ylim=(0,6)); ax.axis('off')
    boxes=[(0.35,3.77,2.35,1.05,'Chapter 2\n版本化 A／B／C'),(3.25,3.77,2.35,1.05,'Chapter 3\n證據與候選準備'),
           (6.15,3.77,2.35,1.05,'學生審查\n核准計畫與執行'),(9.15,4.65,2.8,1.05,'Route A｜合併期\n描述性模型及分群'),
           (9.15,2.95,2.8,1.05,'Route B｜2024\n固定模型及參數指紋'),(9.15,1.25,2.8,1.05,'Route B｜2025\n固定模型時間外指派'),
           (12.38,4.65,2.25,1.05,'Chapter 5\n外部 B／C 比較')]
    for i,(x,y,w,h,label) in enumerate(boxes):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.12',facecolor='#f6e6cf' if i==2 else '#dceaf1',edgecolor='#264b60',linewidth=1.1))
        ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=11,color='#17374b')
    links=[((2.85,4.3),(3.1,4.3)),((5.75,4.3),(6.0,4.3)),((8.65,4.46),(9.05,5.0)),
           ((8.65,4.1),(9.04,3.53)),((10.55,2.85),(10.55,2.47)),((12.08,5.18),(12.24,5.18))]
    for start,end in links:
        ax.annotate('',end,start,arrowprops={'arrowstyle':'-|>','linewidth':1.4,'color':'#40667d'})
    ax.text(.5,1.65,'現況｜Chapter 3 技術驗證完成。計畫、執行與人工驗收皆待學生確認。',fontsize=12,color='#253b55')
    ax.text(.5,1.0,'研究方法架構｜2025 觀測資料不能回饋 Route B 的模型決策。B／C 於事故型態確定後進行外部比較。',fontsize=10,color='#486278')
    fig.suptitle('臺北市事故型態研究流程與年度隔離',fontsize=18,y=.98)
    fig.savefig(path,dpi=125,bbox_inches='tight',pad_inches=.2); plt.close(fig)
