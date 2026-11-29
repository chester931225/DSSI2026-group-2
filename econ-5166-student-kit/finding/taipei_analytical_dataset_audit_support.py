"""Unit 3.1 descriptive audit support; no upstream processing or fitted models.

All analysis reads the five frozen Mode A outputs through the existing validator.
Tables are diagnostics, never permanent exclusions or new analytical datasets.
"""
from pathlib import Path
from collections import Counter
import importlib.util
import hashlib
import json
import os
import numpy as np
import pandas as pd

VALIDATOR = 'data/code/validate_taipei_analysis_ready.py'
VALIDATOR_SHA = 'c7a6fdd0cd1fae3d4d965500369062063564b0b6c15b22b24169f46fdcba328a'
THRESHOLDS = [0, 5, 10, 20, 30, 50]
EXPECTED_COUNTS = {'S0':[21920,22292,44212], 'S1':[22351,22732,45083],
                   'S2':[21931,22302,44233], 'S3':[22350,22730,45080]}
STEM_LABELS = {'morning_peak':'早尖峰','evening_peak':'晚尖峰','late_night':'深夜',
               'weekend':'週末','intersection':'路口及附近','rear_end':'追撞',
               'side_collision':'側撞','pedestrian_collision':'人與車碰撞代理',
               'multi_injury':'多人受傷','strict_intersection':'嚴格路口'}
LABELS = {'observed_accident_count':'觀測事故數','fixed_village_area_km2':'固定里面積（km²）',
          'population_density':'設籍人口密度','elderly_ratio':'65歲以上比例','children_ratio':'0–14歲比例',
          'osm_road_density':'OSM道路線表示密度','osm_major_road_ratio':'OSM主要道路比例',
          'observed_signal_location_density':'觀測號誌位置密度','crosswalk_area_ratio':'行穿線面積比例',
          'median_annotated_road_width':'計畫路寬標註中位數',
          'mrt_entrance_buffer_500m_ratio':'捷運入口500公尺覆蓋比例（2026）',
          'mrt_entrance_density':'捷運入口密度（2026）',
          'identified_zoning_coverage_share':'可靠辨識比例 I/A','uncertain_union_share':'不確定比例 Q/A'}
for stem, name in STEM_LABELS.items():
    for suffix, desc in {'ratio':'比例','numerator':'符合事故數','denominator':'有效分母',
                         'false_count':'有效但不符合數','missing_count':'來源缺失數','coverage':'有效涵蓋率'}.items():
        LABELS[stem+'_'+suffix] = name+'：'+desc
for stem, name in {'residential':'住宅','commercial':'商業','industrial':'工業',
                   'educational':'教育','park_green':'公園綠地'}.items():
    LABELS[stem+'_observed_share'] = name+'已辨識面積／完整里面積'
FORMULAS = {
 'population_density':('mean_monthly_population','fixed_village_area_km2'),
 'elderly_ratio':('elderly_ratio_numerator','elderly_ratio_denominator'),
 'children_ratio':('children_ratio_numerator','children_ratio_denominator'),
 'osm_road_density':('osm_road_length_km','fixed_village_area_km2'),
 'osm_major_road_ratio':('osm_major_road_length_m','osm_road_length_m'),
 'observed_signal_location_density':('observed_unique_signal_location_count','fixed_village_area_km2'),
 'crosswalk_area_ratio':('observed_crosswalk_area_m2','fixed_village_area_m2'),
 'median_annotated_road_width':('not a fraction: median of annotated samples','annotated_road_width_sample_count (sample N, not divisor)'),
 'mrt_entrance_buffer_500m_ratio':('mrt_entrance_buffer_500m_area_m2','fixed_village_area_m2'),
 'mrt_entrance_density':('observed_mrt_entrance_count','fixed_village_area_km2'),
 'observed_accident_count':('observed_accident_count','not applicable: count'),
 'injuries_observed_sum':('injuries_observed_sum','not a fraction; valid N: injuries_valid_accident_count'),
 'fatalities_source_observed_sum':('fatalities_source_observed_sum','not a fraction; valid N: fatalities_source_valid_accident_count'),
 'fatalities_2_30d_observed_sum':('fatalities_2_30d_observed_sum','not a fraction; valid N: fatalities_2_30d_valid_accident_count'),
 'mean_injuries_per_accident':('injuries_observed_sum','injuries_valid_accident_count'),
 'source_positive_fatality_ratio':('fatalities_source_positive_accident_count','fatalities_source_valid_accident_count'),
 'observed_accidents_per_fixed_km2':('observed_accident_count','fixed_village_area_km2'),
 'mean_annual_observed_accidents_per_fixed_km2':('observed_accident_count','fixed_village_area_km2 × period_years'),
 'historical_mean_annual_accidents_per_km2':('observed_accident_count','historical_area_time_km2_year')}
for stem in ['residential','commercial','industrial','educational','park_green']:
    FORMULAS[stem+'_observed_share']=(stem+'_identified_area_m2','fixed_village_area_m2')


def require(condition, message):
    if not bool(condition):
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(root):
    root = Path(root).resolve()
    require(sha(root/VALIDATOR) == VALIDATOR_SHA, 'Existing validator version mismatch')
    spec = importlib.util.spec_from_file_location('unit31_existing_validator',root/VALIDATOR)
    v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
    validation = v.validate(root)
    registry = json.loads((root/'data/processed/taipei_feature_registry.json').read_text('utf8'))
    frames, schemas = {}, {}
    for period in ['annual','pooled']:
        stem = 'data/processed/taipei_final_analytical_'+period
        schemas[period] = json.loads((root/(stem+'_schema.json')).read_text('utf8'))
        frames[period] = v.read_csv(root/(stem+'.csv'),schemas[period])
    return v, validation, registry, frames, schemas


def samples(frames):
    result = {}
    for spec in EXPECTED_COUNTS:
        for period in ['Pooled','2024','2025']:
            f = frames['pooled' if period=='Pooled' else 'annual']
            mask = f.specification.eq(spec)
            if period!='Pooled': mask &= f.year.eq(int(period))
            g = f.loc[mask].copy().reset_index(drop=True)
            require(len(g)==456 and g.village_id.nunique()==456,'Incomplete skeleton')
            result[(spec,period)] = g
    universe = set(result[('S0','Pooled')].village_id)
    require(all(set(g.village_id)==universe for g in result.values()),'Different village universes')
    return result


def ratio_contracts(registry):
    entries = {e['column_name']:e for e in registry['features']}
    names = registry['candidate_feature_sets']['A2'] + registry['candidate_feature_sets']['strict_intersection_alternative']
    rows = []
    for name in names:
        # Resolve and verify the canonical source-column family through registry records.
        source = entries[name]['source_column']
        require(source==[name],'Unexpected source ratio field')
        stem = source[0].removesuffix('_ratio')
        row = {'feature':name, 'label':LABELS[name], 'ratio':name}
        for kind in ['numerator','denominator','false_count','missing_count','coverage']:
            field = stem+'_'+kind
            require(field in entries and entries[field]['source_column']==[field], 'Missing registry relationship '+field)
            require(entries[field]['source_dataset']==entries[name]['source_dataset'], 'Mixed ratio source families')
            row[kind]=field
        rows.append(row)
    return pd.DataFrame(rows)


def feature_dictionary(registry, contracts):
    entries = {e['column_name']:e for e in registry['features']}
    sets = registry['candidate_feature_sets']
    principal = list(dict.fromkeys(sets['A2']+sets['strict_intersection_alternative']+
        sets['B1_core_external']+sets['B2_supplementary_observed']+
        sets['B3_priority_external']+sets['B3_conditional_supplementary']+
        sets['B3_2026_current_supplementary']+
        [n for n,e in entries.items() if e['analytical_role']=='burden_outcome']))
    cm = contracts.set_index('feature').to_dict('index'); rows=[]
    for name in principal:
        e=entries[name]; c=cm.get(name,{})
        rows.append({'feature':name,'中文名稱':LABELS.get(name,e['definition']),
          'dataset_family':sorted({Path(p).stem for p in e['source_dataset']}),
          'definition':e['definition'],'unit':e['unit'],'analytical_role':e['analytical_role'],
          'numerator':c.get('numerator',FORMULAS.get(name,('not applicable','not applicable'))[0]),
          'denominator':c.get('denominator',FORMULAS.get(name,('not applicable','not applicable'))[1]),
          'missing_policy':e['missing_policy'],'temporal_reference':e['temporal_reference'],
          'readiness':e['readiness'],'interpretation_limitation':e['interpretation_limitations'],
          'variants':list(e['dataset_variants'])})
    return pd.DataFrame(rows)


def quantiles(values):
    v=values.dropna().astype(float)
    return {'valid_N':len(v),'NA_N':int(values.isna().sum()),'mean':v.mean(),'sd':v.std(ddof=1),
            'min':v.min(),'P5':v.quantile(.05),'P25':v.quantile(.25),'median':v.median(),
            'P75':v.quantile(.75),'P95':v.quantile(.95),'max':v.max(),'IQR':v.quantile(.75)-v.quantile(.25)}


def used_columns(registry, contracts, frames):
    sets=registry['candidate_feature_sets']
    names={'specification','village_id','district_name','standard_village_name','year',
           'fixed_village_area_km2','verification_status','population_geographic_comparability_flag',
           'identified_zoning_area_m2','identified_zoning_coverage_share','uncertain_union_share',
           'annotated_road_width_sample_count','annotated_road_width_no_valid_samples'}
    names.update(n for cols in sets.values() for n in cols)
    names.update(x for c in contracts.to_dict('records') for x in [c[k] for k in ['numerator','denominator','false_count','missing_count','coverage','ratio']])
    for n in frames['annual']:
        if n.endswith(('_conditional_lower_bound','_conditional_upper_bound')): names.add(n)
        if any(n.startswith(x) for x in ['injuries_','fatalities_source_','fatalities_2_30d_']): names.add(n)
    return sorted(names)


def summary_tables(groups, columns, registry):
    entries={e['column_name']:e for e in registry['features']};numeric=[];categorical=[]
    for (spec,period),g in groups.items():
        for col in columns:
            if col not in g:continue
            s=g[col];base={'specification':spec,'period':period,'feature':col,
                'label':LABELS.get(col,entries[col]['definition']),'candidate_N':len(g)}
            if str(s.dtype) in ['Int64','Float64'] and col!='year':
                numeric.append({**base,**quantiles(s)})
            else:
                counts=s.value_counts(dropna=True);valid=int(s.notna().sum())
                for category,count in counts.head(10).items():
                    categorical.append({**base,'category':str(category),'count':int(count),'valid_N':valid,
                                        'NA_N':int(s.isna().sum()),'percent_of_all_nonmissing':100*count/valid})
    return pd.DataFrame(numeric),pd.DataFrame(categorical)


def eligibility(g, cols, contracts, threshold, definition):
    valid=g[cols].notna().all(axis=1)
    den=[contracts.loc[contracts.feature.eq(c),'denominator'].iloc[0] for c in cols]
    if definition=='A_count_only':return g.observed_accident_count.ge(threshold).fillna(False)
    if definition=='A_count_valid':return (g.observed_accident_count.ge(threshold)&valid).fillna(False)
    require(definition=='B_min_denominator','Unknown eligibility definition')
    # Never skip an invalid feature or missing denominator when finding the minimum.
    minimum=g[den].min(axis=1,skipna=False)
    return (valid & g[den].notna().all(axis=1) & minimum.ge(threshold)).fillna(False)


def compute(v, registry, frames, schemas, summaries=None):
    groups=samples(frames);contracts=ratio_contracts(registry);sets=registry['candidate_feature_sets']
    entries={e['column_name']:e for e in registry['features']};role_counts=Counter(e['analytical_role'] for e in entries.values())
    require(dict(role_counts)==registry['role_counts'] and len(entries)==494,'Registry roles inconsistent')
    role_table=pd.DataFrame([{'role':k,'union_fields':n} for k,n in role_counts.items()])
    dictionary=feature_dictionary(registry,contracts)
    columns=used_columns(registry,contracts,frames)
    numeric,categorical=summary_tables(groups,columns,registry) if summaries is None else summaries
    sample_rows=[];candidate_rows=[];audit_rows=[];den_rows=[];missing_rows=[]
    external=sets['B1_core_external']+sets['B2_supplementary_observed']+sets['B3_priority_external']+sets['B3_conditional_supplementary']+sets['B3_2026_current_supplementary']
    for (spec,period),g in groups.items():
        expected=EXPECTED_COUNTS[spec][{'2024':0,'2025':1,'Pooled':2}[period]]
        require(int(g.observed_accident_count.sum())==expected,'Accident count baseline mismatch')
        sample_rows.append({'specification':spec,'period':period,'villages':len(g),'districts':g.district_name.nunique(),
             'accidents':expected,'nonzero_accident_villages':int(g.observed_accident_count.gt(0).sum())})
        for feature_set in ['A1','A2']:
            cols=sets[feature_set];den=[contracts.loc[contracts.feature.eq(c),'denominator'].iloc[0] for c in cols]
            complete=g[cols].notna().all(axis=1)
            candidate_rows.append({'specification':spec,'period':period,'feature_set':feature_set,'candidate_N':456,
                'complete_N':int(complete.sum()),'any_missing_N':int((~complete).sum()),
                'any_zero_denominator_N':int(g[den].eq(0).any(axis=1).sum())})
        for c in contracts.to_dict('records'):
            n,d,f,m,coverage,ratio=[g[c[k]] for k in ['numerator','denominator','false_count','missing_count','coverage','ratio']]
            require((n+f).equals(d) and (d+m).equals(g.observed_accident_count),'Count identity')
            require(g[[c[k] for k in ['numerator','denominator','false_count','missing_count']]].ge(0).all().all(),'Negative count')
            require(n.le(d).all(),'Numerator exceeds denominator')
            v.check_fraction(ratio,n,d,c['feature']);v.check_fraction(coverage,d,g.observed_accident_count,c['coverage'])
            require(ratio.dropna().between(0,1).all(),'Proportion outside [0,1]')
            audit_rows.append({'specification':spec,'period':period,'feature':c['feature'],'checked_rows':456,
                'count_identities':True,'nonnegative':True,'ratio_and_coverage':True,'zero_denominator_stays_NA':True})
            den_rows.append({'specification':spec,'period':period,'feature':c['feature'],'label':c['label'],
                'candidate_N':456,'ratio_valid_villages':int(ratio.notna().sum()),'denominator_total':int(d.sum()),
                **quantiles(d),'zero_denominator_N':int(d.eq(0).sum()),'denominator_below_observed_N':int(d.lt(g.observed_accident_count).sum()),
                **{'denominator_lt_'+str(t):int(d.lt(t).sum()) for t in THRESHOLDS[1:]}})
            missing_rows.append({'specification':spec,'period':period,'feature':c['feature'],'candidate_N':456,
                'valid_N':int(ratio.notna().sum()),'NA_N':int(ratio.isna().sum()),
                'observed_zero_N':int((n.eq(0)&d.gt(0)).sum()),'nonzero_valid_N':int(ratio.gt(0).sum()),
                'zero_denominator_N':int(d.eq(0).sum()),'source_missing_accidents':int(m.sum()),
                'villages_with_source_missing':int(m.gt(0).sum()),'missing_cause':'denominator zero -> NA; source missing counted separately'})
        for name in external:
            s=g[name]
            missing_rows.append({'specification':spec,'period':period,'feature':name,'candidate_N':456,
                'valid_N':int(s.notna().sum()),'NA_N':int(s.isna().sum()),'observed_zero_N':int(s.eq(0).sum()),
                'nonzero_valid_N':int(s.ne(0).fillna(False).sum()),'zero_denominator_N':None,
                'source_missing_accidents':None,'villages_with_source_missing':None,
                'missing_cause':'road-width no annotation samples' if name=='median_annotated_road_width' else entries[name]['missing_policy']})
    # Pooled counts: check each specification and village, not a mean of annual ratios.
    pooled_checks=[];pooled_vs_mean=[]
    for spec in EXPECTED_COUNTS:
        annual=frames['annual'].loc[frames['annual'].specification.eq(spec)]
        pooled=groups[(spec,'Pooled')].set_index('village_id')
        for c in contracts.to_dict('records'):
            for kind in ['numerator','denominator','false_count','missing_count']:
                field=c[kind];summed=annual.groupby('village_id')[field].sum().reindex(pooled.index)
                require(summed.equals(pooled[field]),'Pooled annual sum mismatch '+field)
            pooled_checks.append({'specification':spec,'feature':c['feature'],'villages_checked':456,'four_counts_sum_exactly':True,'ratio_recomputed_from_sums':True})
            ratio=c['feature'];wide=annual.pivot(index='village_id',columns='year',values=ratio).reindex(pooled.index)
            naive=wide.mean(axis=1,skipna=False);valid=naive.notna()&pooled[ratio].notna()
            delta=(naive[valid]-pooled.loc[valid,ratio]).abs()
            pooled_vs_mean.append({'specification':spec,'feature':ratio,'both_years_valid_N':int(valid.sum()),
                'differs_from_unweighted_mean_N':int((delta>1e-12).sum()),'max_abs_difference':delta.max(),
                'correct_rule':'sum numerator / sum valid denominator; not mean annual ratios'})
    inventory=[];district=[];consequences=[];differences=[]
    compare=['fixed_village_area_km2','observed_accident_count','population_density']+contracts.denominator.tolist()+sets['A2']
    for (spec,period),g in groups.items():
        total=int(g.observed_accident_count.sum())
        for feature_set in ['A1','A2']:
            for definition in ['A_count_only','A_count_valid','B_min_denominator']:
                for threshold in THRESHOLDS:
                    keep=eligibility(g,sets[feature_set],contracts,threshold,definition)
                    key={'specification':spec,'period':period,'feature_set':feature_set,'definition':definition,'threshold':threshold}
                    retained=int(g.loc[keep,'observed_accident_count'].sum())
                    inventory.append({**key,'candidate_N':456,'retained_N':int(keep.sum()),'excluded_N':int((~keep).sum()),
                        'village_retention':float(keep.mean()),'candidate_accidents':total,'retained_accidents':retained,'accident_retention':retained/total})
                    for name,idx in g.groupby('district_name').groups.items():
                        flag=keep.loc[idx];district.append({**key,'district':name,'candidate_N':len(idx),
                            'retained_N':int(flag.sum()),'excluded_N':int((~flag).sum()),'retention':float(flag.mean())})
                    if spec=='S0' and period=='Pooled':
                        for field in compare:
                            qs={group:quantiles(g.loc[mask,field]) for group,mask in [('retained',keep),('excluded',~keep)]}
                            for group,mask in [('retained',keep),('excluded',~keep)]:
                                consequences.append({**key,'group':group,'group_N':int(mask.sum()),'feature':field,**qs[group]})
                            differences.append({**key,'feature':field,'retained_N':int(keep.sum()),'excluded_N':int((~keep).sum()),
                                'mean_difference_retained_minus_excluded':qs['retained']['mean']-qs['excluded']['mean'],
                                'interpretation':'descriptive only; no p-value or causal claim'})
    inv=pd.DataFrame(inventory)
    for threshold,expected in {5:3,10:6,20:22,30:52,50:123}.items():
        g=inv.query("specification=='S0' and period=='Pooled' and feature_set=='A1' and definition=='A_count_only' and threshold==@threshold")
        require(g.excluded_N.iloc[0]==expected,'S0 pooled low-count baseline mismatch')
    transition=[];spec_difference=[]
    for spec in ['S0','S1']:
        for feature_set in ['A1','A2']:
            for definition in ['A_count_only','A_count_valid','B_min_denominator']:
                for threshold in THRESHOLDS:
                    status={}
                    for period in ['2024','2025']:
                        g=groups[(spec,period)];m=eligibility(g,sets[feature_set],contracts,threshold,definition)
                        status[period]=pd.Series(m.to_numpy(dtype=bool),index=g.village_id).sort_index()
                    a,b=status['2024'],status['2025'];require(a.index.equals(b.index),'Cross-year ID alignment')
                    values={'both':int((a&b).sum()),'only_2024':int((a&~b).sum()),'only_2025':int((~a&b).sum()),'neither':int((~a&~b).sum())}
                    require(sum(values.values())==456,'Cross-year categories not exhaustive')
                    transition.append({'specification':spec,'feature_set':feature_set,'definition':definition,'threshold':threshold,
                        **values,'eligible_2024':int(a.sum()),'eligible_2025':int(b.sum()),'changed_fraction':float((a!=b).mean())})
    for spec in ['S1','S2','S3']:
        for period in ['Pooled','2024','2025']:
            for feature_set in ['A1','A2']:
                for definition in ['A_count_only','A_count_valid','B_min_denominator']:
                    for threshold in THRESHOLDS:
                        flags=[]
                        for sp in ['S0',spec]:
                            g=groups[(sp,period)];m=eligibility(g,sets[feature_set],contracts,threshold,definition)
                            flags.append(pd.Series(m.to_numpy(dtype=bool),index=g.village_id).sort_index())
                        a,b=flags
                        spec_difference.append({'comparison':'S0 vs '+spec,'period':period,'feature_set':feature_set,'definition':definition,
                            'threshold':threshold,'both':int((a&b).sum()),'S0_only':int((a&~b).sum()),'alternative_only':int((~a&b).sum()),
                            'neither':int((~a&~b).sum()),'changed_N':int((a!=b).sum())})
    readiness=[];burden=[];b2=[];special=[];c_support=[]
    special_names=[('士林區','公館里'),('萬華區','糖廍里'),('中正區','龍福里'),('中正區','幸福里'),
                   ('北投區','湖田里'),('士林區','平等里'),('北投區','湖山里')]
    outcomes=[n for n,e in entries.items() if e['analytical_role']=='burden_outcome'];require(len(outcomes)==9,'C role count')
    for (spec,period),g in groups.items():
        for name in external:
            e=entries[name];s=g[name]
            readiness.append({'specification':spec,'period':period,'feature':name,'label':LABELS[name],
                'definition':e['definition'],'valid_N':int(s.notna().sum()),'NA_N':int(s.isna().sum()),'observed_zero_N':int(s.eq(0).sum()),
                'temporal_reference':e['temporal_reference'],'geographic_reference':e['geographic_reference'],
                'role':e['analytical_role'],'readiness':e['readiness'],'limitations':e['interpretation_limitations']})
        for name in outcomes:
            s=g[name];e=entries[name]
            burden.append({'specification':spec,'period':period,'feature':name,'definition':e['definition'],'unit':e['unit'],
                'role':e['analytical_role'],'valid_N':int(s.notna().sum()),'NA_N':int(s.isna().sum()),
                'observed_zero_N':int(s.eq(0).sum()),'structurally_not_applicable':name=='historical_mean_annual_accidents_per_km2' and spec in ['S0','S1'],
                'missing_policy':e['missing_policy']})
        c_names=[n for n in g if n in sets['C_R20_sensitivity'] or n.startswith(('injuries_','fatalities_source_','fatalities_2_30d_'))]
        for name in c_names:
            c_support.append({'specification':spec,'period':period,'feature':name,'role':entries[name]['analytical_role'],
                **quantiles(g[name].astype('Float64'))})
        for name in ['identified_zoning_coverage_share','uncertain_union_share']+[n for n in g if n.endswith(('_conditional_lower_bound','_conditional_upper_bound'))]:
            b2.append({'specification':spec,'period':period,'feature':name,**quantiles(g[name]),'zero_N':int(g[name].eq(0).sum())})
        for district_name,village_name in special_names:
            case=g.loc[g.district_name.eq(district_name)&g.standard_village_name.eq(village_name)]
            require(len(case)==1,'Special village identification')
            row=case.iloc[0]
            special.append({'specification':spec,'period':period,'village_id':row.village_id,'district':district_name,'village':village_name,
                **{n:row[n] for n in ['observed_accident_count','verification_status','population_density','population_geographic_comparability_flag',
                    'identified_zoning_area_m2','identified_zoning_coverage_share','uncertain_union_share',
                    'annotated_road_width_sample_count','median_annotated_road_width']},
                'A1_missing_N':int(case[sets['A1']].isna().sum().sum()),'A2_missing_N':int(case[sets['A2']].isna().sum().sum())})
    upstream=next(x for x in registry['chapter2_inventory'] if x['dataset']=='taipei_crashes_2024_2025_standardized')
    require(upstream['rows']==45130,'Frozen candidate accident metadata baseline')
    tables={'sample_inventory':pd.DataFrame(sample_rows),'role_counts':role_table,'feature_dictionary':dictionary,
      'ratio_contracts':contracts,'summary_numeric':numeric,'summary_categorical':categorical,
      'candidate_completeness':pd.DataFrame(candidate_rows),'ratio_audit':pd.DataFrame(audit_rows),
      'pooled_sum_audit':pd.DataFrame(pooled_checks),'pooled_vs_unweighted_mean':pd.DataFrame(pooled_vs_mean),'effective_denominators':pd.DataFrame(den_rows),
      'missingness_zeros':pd.DataFrame(missing_rows),'eligibility':inv,'district_eligibility':pd.DataFrame(district),
      'selection_consequences':pd.DataFrame(consequences),'selection_mean_differences':pd.DataFrame(differences),
      'year_eligibility':pd.DataFrame(transition),'specification_differences':pd.DataFrame(spec_difference),
      'external_readiness':pd.DataFrame(readiness),'burden_readiness':pd.DataFrame(burden),
      'C_denominators_quality_R20':pd.DataFrame(c_support),
      'B2_quality_and_bounds':pd.DataFrame(b2),'special_villages':pd.DataFrame(special),
      'blocked_features':pd.DataFrame(registry['blocked_features'])}
    return tables,groups,{'unit':'3.1','mode':'Analysis-ready only','candidate_accidents_metadata':45130,
       'upstream_accident_records_revalidated':False,'registry_union_fields':494,'ratio_rows_checked':len(audit_rows)*456,
       'float_tolerance':{'rtol':1e-12,'atol':1e-14},'quantile_method':'pandas linear interpolation',
       'summary_columns':columns,'formal_exclusions_created':False,'formal_feature_set_selected':False,
       'models_or_preprocessors_fitted':False,'p_values_computed':False,'chapter32_started':False}


def clean(value):
    if isinstance(value,dict):return {str(k):clean(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [clean(v) for v in value]
    if isinstance(value,np.generic):return clean(value.item())
    if value is pd.NA or value is None:return None
    if isinstance(value,float) and not np.isfinite(value):return None
    return value


def save_tables(root,tables,meta,validation):
    body={'metadata':meta,'formal_inputs':validation['five_output_hashes'],
          'tables':{name:clean(frame.to_dict('records')) for name,frame in tables.items()}}
    body=clean(body)
    raw=(json.dumps(body,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode('utf8')
    folder=Path(root)/('data/temp/unit31_audit/verification_assets' if os.environ.get('UNIT31_VERIFY_ONLY')=='1'
                      else 'finding/assets/taipei_analytical_dataset_audit')
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'audit_tables.json').write_bytes(raw)
    return {'path':folder/'audit_tables.json','sha256':hashlib.sha256(raw).hexdigest(),'table_count':len(tables),'bytes':len(raw)}


def show(title,frame,columns=None,max_rows=30):
    from IPython.display import display,Markdown
    display(Markdown('**'+title+f'**（表列數 {len(frame)}；完整表見 `assets/taipei_analytical_dataset_audit/audit_tables.json`）'))
    view=frame if columns is None else frame[columns]
    with pd.option_context('display.max_colwidth',100,'display.max_columns',20,'display.width',180):
        display(view.head(max_rows))


def figures(root,tables):
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    available={f.name for f in fm.fontManager.ttflist}
    font=next((n for n in ['Microsoft JhengHei','Noto Sans CJK TC','Microsoft YaHei'] if n in available),None)
    require(font is not None,'Existing Traditional Chinese font unavailable')
    plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    folder=Path(root)/('data/temp/unit31_audit/verification_assets' if os.environ.get('UNIT31_VERIFY_ONLY')=='1'
                      else 'finding/assets/taipei_analytical_dataset_audit')
    folder.mkdir(parents=True,exist_ok=True)
    periods=['Pooled','2024','2025'];paths=[]
    def finish(fig,name,caption):
        handles=[];labels=[]
        for ax in fig.axes:
            if ax.get_legend() is not None:
                if not handles:handles,labels=ax.get_legend_handles_labels()
                ax.get_legend().remove()
        if handles:
            fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.5,.94),ncol=min(4,len(labels)),fontsize=9)
        fig.text(.5,.012,caption,ha='center',fontsize=9)
        fig.tight_layout(rect=(0,.045,1,.85 if handles else .94));p=folder/name;fig.savefig(p,dpi=150,bbox_inches='tight')
        paths.append(p);plt.show();plt.close(fig)
    c=tables['candidate_completeness'].query("specification=='S0'")
    fig,ax=plt.subplots(figsize=(10,5))
    x=np.arange(3)
    for i,fs in enumerate(['A1','A2']):
        y=[int(c.loc[c.period.eq(p)&c.feature_set.eq(fs),'complete_N'].iloc[0]) for p in periods]
        bars=ax.bar(x+(i-.5)*.28,y,.28,label=fs)
        ax.bar_label(bars,padding=3)
    ax.set(xticks=x,xticklabels=['2024–2025合併','2024','2025'],ylim=(0,490),ylabel='全部候選比例有效的行政里數（里）',xlabel='研究期間')
    ax.legend();fig.suptitle('圖1｜S0：A1／A2完整有效樣本（各期間候選456里）')
    finish(fig,'01_complete_samples.png','有效只代表比例可計算；未採門檻、未刪里，A1／A2尚未選定。')
    d=tables['effective_denominators'].query("specification=='S0'")
    fig,axes=plt.subplots(1,3,figsize=(16,6),sharey=True)
    for ax,period in zip(axes,periods):
        q=d.loc[d.period.eq(period)].reset_index(drop=True);y=np.arange(len(q))
        ax.hlines(y,q.P5,q.P95,color='#90b8d4',lw=4,label='P5–P95（分布）')
        ax.hlines(y,q.P25,q.P75,color='#24618c',lw=8,label='P25–P75（分布）')
        ax.scatter(q['median'],y,color='#d26930',s=24,zorder=3,label='中位數')
        ax.set(title=period,xlabel='各里有效分母（起事故）',yticks=y,yticklabels=q.label.str.replace('：比例','',regex=False));ax.invert_yaxis()
    axes[0].set_ylabel('事故組成候選特徵');axes[-1].legend(loc='lower right',fontsize=8)
    fig.suptitle('圖2｜S0：十項比例有效分母分布（各期間456里，含零分母）')
    finish(fig,'02_denominator_distribution.png','橫線是行政里分布的分位數範圍，並非平均估計的信賴區間；合併期間分母自然較大。')
    e=tables['eligibility'];fig,axes=plt.subplots(1,3,figsize=(15,4.6),sharey=True)
    for ax,period in zip(axes,periods):
        for definition,label in [('A_count_only','僅事故總數'),('A_count_valid','事故總數＋A1有效')]:
            q=e.query("specification=='S0' and feature_set=='A1'").loc[lambda z:z.period.eq(period)&z.definition.eq(definition)].sort_values('threshold')
            ax.plot(q.threshold,q.village_retention*100,'o-',label=label)
        ax.set(title=period,xlabel='候選事故數門檻（起；0＝無額外門檻）',ylim=(0,105));ax.grid(alpha=.2)
    axes[0].set_ylabel('行政里保留率（%；分母456里）');axes[-1].legend(fontsize=9)
    fig.suptitle('圖3｜S0：事故總數門檻與行政里保留率')
    finish(fig,'03_count_retention.png','同一期間／規格內計算保留比例；全部為候選診斷，沒有正式排除。')
    fig,axes=plt.subplots(1,3,figsize=(15,4.6),sharey=True)
    for ax,period in zip(axes,periods):
        for definition,fs,label in [('A_count_valid','A1','事故數＋A1有效'),('B_min_denominator','A1','A1最小有效分母'),('B_min_denominator','A2','A2最小有效分母')]:
            q=e.loc[e.specification.eq('S0')&e.period.eq(period)&e.definition.eq(definition)&e.feature_set.eq(fs)].sort_values('threshold')
            ax.plot(q.threshold,q.retained_N,'o-',label=label,alpha=.8)
        ax.set(title=period,xlabel='候選門檻（起；0仍要求比例有效）',ylim=(0,480));ax.grid(alpha=.2)
    axes[0].set_ylabel('保留行政里數（候選456里）');axes[-1].legend(fontsize=8)
    fig.suptitle('圖4｜S0：事故數與全部特徵最小有效分母的資格比較')
    finish(fig,'04_count_vs_denominator.png','線重疊表示該診斷結果相同，不表示A1／A2的研究意義或表現相同。')
    q=tables['district_eligibility'].query("specification=='S0' and period=='Pooled' and feature_set=='A1' and definition=='B_min_denominator'")
    matrix=q.pivot(index='threshold',columns='district',values='retention').sort_index()
    ns=q.groupby('district').candidate_N.first().reindex(matrix.columns)
    fig,ax=plt.subplots(figsize=(14,6));im=ax.imshow(matrix.to_numpy()*100,vmin=0,vmax=100,cmap='Blues',aspect='auto')
    ax.set(xticks=np.arange(12),xticklabels=[f'{n}\nN={int(ns[n])}' for n in matrix.columns],yticks=np.arange(len(matrix)),yticklabels=[str(x) for x in matrix.index],xlabel='行政區（N為該區候選行政里數）',ylabel='候選最小有效分母門檻（起）')
    for i in range(len(matrix)):
        for j in range(12):ax.text(j,i,f'{matrix.iloc[i,j]*100:.0f}%',ha='center',va='center',color='white' if matrix.iloc[i,j]>.6 else 'black')
    fig.colorbar(im,ax=ax,label='區內行政里保留率（%）');fig.suptitle('圖5｜S0 Pooled／A1：行政區資格保留差異（全市候選456里）')
    finish(fig,'05_district_retention.png','各格分母為同一行政區的候選里數；描述地理集中可能性，不選正式門檻。')
    q=tables['year_eligibility'];fig,axes=plt.subplots(1,2,figsize=(14,5),sharey=True)
    colors=['#3976a5','#d18a3e','#61a895','#c8c8c8']
    for ax,spec in zip(axes,['S0','S1']):
        d=q.query("feature_set=='A1' and definition=='B_min_denominator'").loc[lambda z:z.specification.eq(spec)].sort_values('threshold');bottom=np.zeros(len(d))
        for col,label,color in zip(['both','only_2024','only_2025','neither'],['兩年皆符合','僅2024符合','僅2025符合','兩年皆不符合'],colors):
            ax.bar(np.arange(len(d)),d[col].to_numpy(dtype=float),bottom=bottom,label=label,color=color)
            bottom+=d[col].to_numpy(dtype=float)
        ax.set(title=spec,xticks=np.arange(len(d)),xticklabels=d.threshold.astype(str),xlabel='A1最小有效分母門檻（起）',ylim=(0,480))
    axes[0].set_ylabel('共同行政里數（每組四類合計456）');axes[-1].legend(fontsize=8,loc='lower left')
    fig.suptitle('圖6｜2024→2025：年度樣本資格並非固定（共同456里）')
    finish(fig,'06_year_eligibility.png','此為資料資格診斷，未建立訓練集／測試集；2025不是完全未接觸的資料。')
    q=tables['missingness_zeros'];a2=list(STEM_LABELS)[:9];names=[x+'_ratio' for x in a2]
    fig,axes=plt.subplots(1,3,figsize=(16,6),sharey=True)
    for ax,period in zip(axes,periods):
        d=q.loc[q.specification.eq('S0')&q.period.eq(period)&q.feature.isin(names)].set_index('feature').reindex(names)
        left=np.zeros(len(d))
        for col,label,color in [('nonzero_valid_N','有效且非零','#3976a5'),('observed_zero_N','有效且觀測零','#78b39e'),('NA_N','比例NA','#d18a3e')]:
            vals=d[col].to_numpy(dtype=float);ax.barh(np.arange(len(d)),vals,left=left,label=label,color=color);left+=vals
        ax.set(title=period,xlabel='行政里數（各列分母456里）',xlim=(0,460),yticks=np.arange(len(d)),yticklabels=[STEM_LABELS[x] for x in a2]);ax.invert_yaxis()
    axes[0].set_ylabel('A2事故組成候選');axes[-1].legend(fontsize=8,loc='lower right')
    fig.suptitle('圖7｜S0：比例缺失與觀測零不同（各期間456里）')
    finish(fig,'07_missingness_zeros.png','NA不補0；來源事故缺失另有missing_count，不能由此圖視為False或現實無事故。')
    return paths,font
