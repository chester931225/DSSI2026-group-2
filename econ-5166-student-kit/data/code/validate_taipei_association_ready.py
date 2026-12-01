"""Independent Unit5.8 Mode A validation. Does not call preparation/analysis helpers.

No research estimator, network, geometry reconstruction, or Git mutation.
"""
from pathlib import Path
import argparse,hashlib,json,subprocess,ast
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
O=ROOT/'finding/assets/taipei_research_framework_transition_pre_association_audit';D=ROOT/'data/processed/association'
def j(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def h(p):
    s=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):s.update(b)
    return s.hexdigest()
def readcsv(p):return pd.read_csv(p,dtype=str,encoding='utf-8-sig',keep_default_na=False,na_values=['__MISSING__'])
def num(d,n):return pd.to_numeric(d[n].replace('',pd.NA),errors='raise').to_numpy(dtype=float,na_value=np.nan)
def eq(a,b):return bool(np.allclose(np.asarray(a,dtype=float),np.asarray(b,dtype=float),equal_nan=True,atol=1e-10,rtol=1e-10))
def require(v,msg):
    if not bool(v):raise ValueError(msg)
    return True
def ratio(t,n):
    t=np.asarray(t,dtype=float);n=np.asarray(n,dtype=float)
    require(not np.any((t<0)|(n<0)|(t>n)),'illegal numerator/denominator')
    return np.divide(t,n,out=np.full(t.shape,np.nan),where=(n>0)&np.isfinite(n))
def keys(d,annual=False):
    key=['village_id']+(['year'] if annual else [])
    require(not d.duplicated(key).any(),'duplicate key')
    require(d.village_id.str.fullmatch(r'\d{10}').all(),'invalid ID')
    if annual:require(set(d.year)=={'2024','2025'},'invalid year')
    require(d.specification.eq('S0').all(),'wrong spatial specification')
def validate(history=True):
    checks=[]
    def check(name,v,details=None):require(v,name);checks.append({'check':name,'status':'Pass','details':details})
    protection=j(O/'protected_artifact_registry.json')
    if history:
        bad=[p for p,s in protection['observed_baseline'].items() if p!='PROJECT.md' and h(ROOT/p)!=s]
        check('01 historical1815 observed baseline preserved',not bad,len(protection['observed_baseline']))
        bad=[p for p,s in protection['historical_expected'].items() if p!='PROJECT.md' and h(ROOT/p)!=s]
        check('02 historical689 expected not replaced',not bad,len(protection['historical_expected']))
    else:check('01_02 historical evidence retained',len(protection['historical_expected'])==689,'Full hash audit performed separately; this lightweight review skips hashing prior raw inputs')
    pins=j(O/'unit58_research_protocol.json')['fixed_sources'];check('03 formal source pins',all(h(ROOT/p)==s for p,s in pins.items()))
    fp=j(O/'original_model_fingerprint_audit.json');registry=j(ROOT/fp['source'])['models'];check('04 original model fingerprints',all(registry[k]['model_fingerprint']==s for k,s in fp['expected'].items()))
    inv=readcsv(O/'full_variable_inventory.csv');old=j(ROOT/'data/processed/taipei_feature_registry.json')['features']
    check('05 all original494 variable IDs retained',set(c['column_name'] for c in old)<=set(inv.original_id))
    original=inv[inv.original_metadata_json.notna() & inv.original_metadata_json.ne('')]
    for c in old:
        q=original[(original.original_id==c['column_name']) & original.preservation_status.eq('Materialized')]
        require(len(q)>0,'original registry row absent '+c['column_name']);require(json.loads(q.iloc[0].original_metadata_json)==c,'definition altered')
    check('06 original variable definitions exact',True)
    refs=inv[['source_path','source_sha256']].drop_duplicates();check('07 all variable references resolve',all((ROOT/p).is_file() and h(ROOT/p)==s for p,s in refs.itertuples(index=False,name=None)),len(refs))
    check('08 original B2 and C4 protected',h(ROOT/'data/processed/taipei_dataset_b2.csv')==protection['observed_baseline']['data/processed/taipei_dataset_b2.csv'] and h(ROOT/'data/processed/unit57_village_feature_counts.csv')==protection['observed_baseline']['data/processed/unit57_village_feature_counts.csv'])
    findings=j(O/'original_findings_01_04_role_registry.json');check('09 original Findings01_04 content',j(ROOT/findings['source'])==findings['original_content'])
    check('10 qualified Findings05_06 scopes',all(j(O/f'research_finding_{i:02d}_approved.json')['student_approved'] and j(O/f'research_finding_{i:02d}_approved.json')['scope']=='qualified_original_model_scope' and not j(O/f'research_finding_{i:02d}_approved.json')['teacher_whole_team_acceptance']!='Unconfirmed' for i in [5,6]))
    er=j(O/'unit57_numerical_errata.json');check('11 errata source4 / report preserved',len(er['entries'])==4 and h(ROOT/er['historical_report'])==er['historical_report_sha256'])
    frames={p:readcsv(D/f'taipei_association_{p}.csv') for p in ['pooled','annual']};p=frames['pooled'];a=frames['annual'];keys(p);keys(a,True)
    check('12 pooled456 / annual912 skeleton',len(p)==456 and len(a)==912 and set(p.village_id)==set(a.village_id) and a.groupby('year').size().eq(456).all())
    check('13 keys and10digit IDs',True)
    check('14 S0 / districts12',p.district_name.nunique()==12 and p.specification.eq('S0').all() and a.specification.eq('S0').all())
    for period,d in frames.items():
        schema=j(D/f'taipei_association_{period}_schema.json');check('15 schema '+period,list(d)==[c['name'] for c in schema['columns']])
        oldframe=readcsv(ROOT/f'data/processed/taipei_final_analytical_{period}.csv');oldframe=oldframe[oldframe.specification.eq('S0')]
        key=['village_id']+(['year'] if period=='annual' else []);left=d.set_index(key).sort_index();right=oldframe.set_index(key).sort_index()
        for c in j(ROOT/f'data/processed/taipei_final_analytical_{period}_schema.json')['columns']:
            n=c['name']
            if n in key:continue
            if c['dtype'] in ['Float64','Int64']:require(eq(num(left,n),num(right,n)),'source field changed '+n)
            else:require(left[n].fillna('__MISSING__').equals(right[n].fillna('__MISSING__')),'source metadata changed '+n)
        check('16 all490 original fields exact '+period,True)
        area=num(d,'fixed_village_area_km2');check('17 fixed positive area '+period,np.all(area>0))
        check('18 N / J / Nvalid '+period,num(d,'observed_accident_count').sum()==(44212 if period=='pooled' else 44212) and num(d,'injuries_observed_sum').sum()==58663 and num(d,'injuries_valid_accident_count').sum()==44211)
        for c in d:
            if c.endswith('_ratio') and c[:-6]+'_numerator' in d:
                st=c[:-6];require(eq(num(d,c),ratio(num(d,st+'_numerator'),num(d,st+'_denominator'))),'ratio mismatch '+c)
        check('19 all A numerator denominator / raw ratio '+period,True)
        for fam,k in {'T5':5,'T24':24,'C4':4,'TC20':20,'TL10':10,'CL8':8,'TCL40':40,'WD24':24,'WE24':24}.items():
            T=np.column_stack([num(d,f'{fam}_{i}_count') for i in range(k)]);N=num(d,fam+'_n');raw=np.column_stack([num(d,f'{fam}_{i}_raw') for i in range(k)])
            require(eq(T.sum(1),N),'closure counts');require(eq(raw,T/np.where(N>0,N,np.nan)[:,None]),'raw composition')
        check('20 full composition / zeroNA '+period,True)
        tc=np.column_stack([num(d,f'TC20_{i}_count') for i in range(20)]).reshape(-1,5,4);cl=np.column_stack([num(d,f'C4_{i}_count') for i in range(4)])
        require(eq(tc.sum(1),cl),'TC20 margin');tcl=np.column_stack([num(d,f'TCL40_{i}_count') for i in range(40)]).reshape(-1,5,4,2)
        check('21 same-denominator joint margins '+period,eq(tcl.sum(3),tc) and eq(tcl.sum(2).reshape(-1,10),np.column_stack([num(d,f'TL10_{i}_count') for i in range(10)])) and eq(tcl.sum(1).reshape(-1,8),np.column_stack([num(d,f'CL8_{i}_count') for i in range(8)])))
        check('22 original population denominator '+period,eq(num(d,'population_density'),num(d,'mean_monthly_population')/area) and all(eq(num(d,g+'_ratio'),ratio(num(d,g+'_ratio_numerator'),num(d,g+'_ratio_denominator'))) for g in ['elderly','children']))
        check('23 road original L/A and Lmajor/L '+period,eq(num(d,'osm_road_density'),num(d,'osm_road_length_km')/area) and eq(num(d,'osm_major_road_ratio'),num(d,'osm_major_road_length_km')/num(d,'osm_road_length_km')))
        check('24 burden raw scales '+period,eq(num(d,'mean_injuries_per_accident'),num(d,'injuries_observed_sum')/np.where(num(d,'injuries_valid_accident_count')>0,num(d,'injuries_valid_accident_count'),np.nan)) and eq(num(d,'mean_annual_observed_accidents_per_fixed_km2'),num(d,'observed_accident_count')/(num(d,'period_years')*area)))
    p=p.set_index('village_id');a=a.set_index(['village_id','year'])
    additive=[n for n in p if n.endswith(('_numerator','_denominator','_count','_n')) and n in a and (n.startswith(tuple(['T5','T24','C4','TC20','TL10','CL8','TCL40','WD24','WE24'])) or n[:-10]+'_ratio' in p)]
    additive+=['observed_accident_count','injuries_observed_sum','injuries_valid_accident_count']
    for n in set(additive):
        v=pd.to_numeric(a[n]);s=v.groupby(level=0).sum().reindex(p.index);require(eq(s,num(p,n)),'annual sum '+n)
    check('25 independent pooled-annual sums',True,len(set(additive)))
    check('26 population person-month aggregation',all(eq(pd.to_numeric(a[an]).groupby(level=0).sum().reindex(p.index),num(p,pn)) for an,pn in [('total_population_month_sum','pooled_total_population_month_sum'),('elderly_population_month_sum','pooled_elderly_population_month_sum'),('children_population_month_sum','pooled_children_population_month_sum')]))
    fixed=j(ROOT/'data/processed/taipei_dataset_b2_schema.json')['columns']+j(ROOT/'data/processed/taipei_dataset_b3_schema.json')['columns']
    for c in fixed:
        n=c['name']
        if n in a:
            require(a[n].unstack('year').fillna('__MISSING__').nunique(axis=1).eq(1).all(),'fixed B annual mismatch '+n)
    check('27 fixed annual B repeated / late MRT flags',True)
    offs=j(O/'offset_readiness_registry.json');check('28 offset positive eligibility',all(c['negative_N']==0 and c['missing_N']==0 and c['approved'] is False for c in offs['candidates']))
    check('29 common denominators not correlated',len(j(O/'shared_denominator_registry.json')['groups'])>=6 and not j(O/'shared_denominator_registry.json')['actual_correlation_or_VIF'])
    check('30 no deleted / added substantive variables',j(O/'variable_preservation_summary.json')['deleted']==0 and j(O/'variable_preservation_summary.json')['added_substantive']==0 and inv.substantive_addition.eq('False').all())
    check('31 cluster independent CSV',not any(any(t in c.lower() for t in ['cluster_label','posterior','hellinger','silhouette','scaler']) for c in frames['pooled']))
    check('32 sensitivity references / S0-only U57',all(h(ROOT/q['path'])==q['sha256'] for q in j(O/'association_sensitivity_source_registry.json')['references']))
    check('33 formal methods and Chapter6 unauthorized',not j(O/'research_framework_revision_3_0.json')['full_method_contract_approved'] and not j(O/'unit58_student_approval.json')['chapter6_execution_authorized'])
    check('34 synthetic tests isolated',j(O/'synthetic_method_smoke_tests.json')['real_data_paths_loaded']==[] and j(O/'synthetic_method_smoke_tests.json')['actual_research_fits']==0)
    # Independent direct reconstruction from saved standardized source and original S0 flags.
    source=readcsv(ROOT/'data/processed/taipei_crashes_2024_2025_standardized.csv');sp=readcsv(ROOT/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv')[['record_id','source_year','eligible_s0','village_id_s0']]
    e=source.merge(sp,on=['record_id','source_year'],validate='one_to_one');e=e[e.eligible_s0.eq('True')].copy();e['village_id']=e.village_id_s0
    check('35 source first-party S0 counts',len(e)==44212 and e.groupby('source_year').size().to_dict()=={'2024':21920,'2025':22292})
    for yr in ['2024','2025','Pooled']:
        ee=e if yr=='Pooled' else e[e.source_year.eq(yr)];target=p if yr=='Pooled' else a.xs(yr,level='year').reindex(p.index)
        counts=ee.groupby('village_id').size().reindex(p.index,fill_value=0);require(eq(counts,num(target,'observed_accident_count')),'event count')
        for stem in ['morning_peak','evening_peak','late_night','weekend','intersection','rear_end','side_collision','pedestrian_collision','multi_injury','strict_intersection']:
            st='intersection_strict' if stem=='strict_intersection' else stem
            v=ee[st+'_valid'].eq('True');t=ee[st].eq('True')&v
            T=t.groupby(ee.village_id).sum().reindex(p.index,fill_value=0);N=v.groupby(ee.village_id).sum().reindex(p.index,fill_value=0)
            require(eq(T,num(target,stem+'_numerator')) and eq(N,num(target,stem+'_denominator')),'source A '+stem)
        hour=pd.to_numeric(ee.hour);valid=ee.time_valid.eq('True');code=pd.to_numeric(ee.accident_type_code);known=ee.accident_type_valid.eq('True')&ee.accident_type_code_reference_code_known.eq('True')
        times=pd.cut(hour,bins=[-1,5,8,16,18,21,23],labels=[4,0,1,2,3,4],ordered=False).astype(int)
        coll=np.where(code.eq(13),0,np.where(code.eq(16),1,np.where(code.between(1,9),2,3)))
        loc=ee.intersection.eq('True').astype(int);locok=ee.intersection_valid.eq('True');wk=ee.weekend.eq('True');wv=ee.weekend_valid.eq('True')
        specs={'T5':(times,valid,5),'T24':(hour,valid,24),'C4':(coll,known,4),'TC20':(times*4+coll,valid&known,20),'TL10':(times*2+loc,valid&locok,10),'CL8':(coll*2+loc,known&locok,8),'TCL40':(times*8+coll*2+loc,valid&known&locok,40),'WD24':(hour,valid&wv&~wk,24),'WE24':(hour,valid&wv&wk,24)}
        for fam,(cell,ok,k) in specs.items():
            cells=pd.crosstab(ee.loc[ok,'village_id'],pd.Series(np.asarray(cell),index=ee.index)[ok]).reindex(index=p.index,columns=range(k),fill_value=0)
            for ii in range(k):require(eq(cells[ii],num(target,f'{fam}_{ii}_count')),'event joint '+fam)
        injury=pd.to_numeric(ee.injured_count);ok=ee.injured_count_structural_valid.eq('True');J=injury.where(ok).groupby(ee.village_id).sum(min_count=1).reindex(p.index);N=ok.groupby(ee.village_id).sum().reindex(p.index,fill_value=0)
        J=J.mask(counts.eq(0),0);require(eq(J,num(target,'injuries_observed_sum')) and eq(N,num(target,'injuries_valid_accident_count')),'source injuries')
    check('36 independent event A10 counts / denominators',True)
    check('37 independent all9 composition count families',True)
    check('38 independent injury partial sum / valid N',True)
    check('39 C4 Other known valid codes',set(readcsv(O/'c4_other_collision_audit.csv').original_code).isdisjoint({'13','16',*[str(i) for i in range(1,10)]}))
    # AST: no fit / correlation / VIF calls outside the isolated synthetic module.
    forbidden={'fit','fit_predict','fit_transform','corr','corrcoef','pearsonr','spearmanr','variance_inflation_factor'}
    for f in [ROOT/'data/code/unit58_association_preparation.py',ROOT/'finding/unit58_framework.py',ROOT/'finding/unit58_measurement.py']:
        tree=ast.parse(f.read_text(encoding='utf-8'));require(not [n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in forbidden],f.name)
    check('40 real research fits / B association / cluster refits zero',True,'AST execution surface and isolated synthetic-only inputs; not an external process-wide audit')
    git=lambda *args:subprocess.check_output(['git',*args],cwd=ROOT,encoding='utf-8',errors='replace').strip()
    before=j(O/'workspace_preflight.json')['git'];check('41 Git HEAD/cache/stage unchanged',git('rev-parse','HEAD')==before['HEAD'] and git('rev-parse','origin/main')==before['cached_origin_main'] and git('diff','--cached','--name-only')==before['stage'])
    return {'status':'Pass','mode':'Mode A saved files + independent eventwise reconstruction; no GIS or fits','checks':checks,'check_count':len(checks),'pooled_shape':list(frames['pooled'].shape),'annual_shape':list(frames['annual'].shape),'actual_research_fits':0,'original_clustering_refits':0,'synthetic_fit_calls_not_repeated':j(O/'synthetic_method_smoke_tests.json')['fit_calls'],'FullModeB':'Not verified; fixedZIP/licensing/source dependencies remain','no_direct_B_to_A_C_association':True}
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--light-history',action='store_true');parser.add_argument('--save',action='store_true');args=parser.parse_args()
    x=validate(not args.light_history)
    if args.save:(O/'unit58_independent_verification.json').write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'status':x['status'],'check_count':x['check_count'],'pooled_shape':x['pooled_shape'],'annual_shape':x['annual_shape']},ensure_ascii=False))
