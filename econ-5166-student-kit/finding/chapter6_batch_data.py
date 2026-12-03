"""Exact existing-data readers and model-specific eligibility; no GIS/source work."""
import copy, re
import numpy as np
import pandas as pd
from chapter6_batch_control import *

POOLED='data/processed/association/taipei_association_pooled.csv'
ANNUAL='data/processed/association/taipei_association_annual.csv'
ALT='data/processed/taipei_final_analytical_pooled.csv'
CAND='data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv'
SUPP='data/processed/chapter6_association/taipei_topology_supplementary_layer.csv'
CORE=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
ALIASES={'original mean monthly P':'mean_monthly_population','original road length L':'osm_road_length_km','original major length Lmajor':'osm_major_road_length_km'}
def csv(rel):
    return pd.read_csv(ROOT/rel,dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
def prepare():
    if (OUT/'analysis_input_bindings.json').exists(): return
    b=read(OUT/'workspace_preflight.json');pins={}
    for rel in [POOLED,ANNUAL,ALT,CAND,'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json']:
        baseline=b['protected'].get(rel,b['protected'].get(rel.replace('/','\\')))
        assert baseline is not None and sha(ROOT/rel)==baseline['sha256'],rel
        pins[rel]=sha(ROOT/rel)
    d=csv(POOLED);a=csv(ANNUAL);c=csv(CAND)
    assert d.shape==(456,829) and a.shape==(912,829) and d.village_id.is_unique and not a.duplicated(['village_id','year']).any()
    cols={'osm_junction_node_count_candidate':'osm_junction_node_count',
          'osm_junction_node_density_candidate':'osm_junction_node_density',
          'osm_junction_nodes_per_road_km_candidate':'osm_junction_nodes_per_road_km',
          'JU_per_road_km_VB1':'osm_junction_nodes_per_road_km_JU_sensitivity'}
    keep=['village_id','district_name','standard_village_name','fixed_area_km2','compatible_road_length_km','J_VB1','U_VB1',*cols]
    s=c[keep].rename(columns=cols)
    assert set(s.village_id)==set(d.village_id) and s.village_id.is_unique
    assert np.allclose(s.osm_junction_node_density,s.J_VB1/s.fixed_area_km2)
    assert np.allclose(s.osm_junction_nodes_per_road_km,s.J_VB1/s.compatible_road_length_km)
    target=ROOT/SUPP;target.parent.mkdir(parents=True,exist_ok=True);s.to_csv(target,index=False)
    z=csv(SUPP);pd.testing.assert_frame_equal(s,z,check_dtype=False,rtol=1e-13)
    pins[SUPP]=sha(target)
    write(OUT/'analysis_input_bindings.json',pins)
    write(OUT/'topology_formal_adoption_registry.json',{'current_explicit_student_adoption':True,'dataset':'Dataset B independent supplementary layer',
      'path':SUPP,'sha256':pins[SUPP],'rows':456,'columns':len(z.columns),'mapping':cols,
      'source_candidate_path':CAND,'source_sha256':pins[CAND],'original829columns_modified':False,
      'definition':'INT-S1 J primary, VB-S1, inclusive PBF15-class union L; topology nodes, not physical intersection truth',
      'JU':'one bounded definition sensitivity; not physical truth upper bound',
      'priority':'J/L supplementary; J/A description/replacement; J raw descriptive only',
      'IR_increment':1,'ID_increment':100,'former_candidate_false_flags':'Historical preserved; not overwritten',
      'supplementary_fits':['EXT-I2-intersection','EXT-I3-intersection','EXT-I2-JU-intersection'],
      'reference_reused':'F-intersection_ratio-S3-E; identical456 ID sample; no extra reference fit',
      'new_fits_expected':3,'cap':4,'inference':'points only; no extra covariance runs'})
    # Conditional geometry alternatives: same canonical fixed-area/X by ID, alternative own T/N only.
    alt=csv(ALT);checks=[]
    outcomes={x['outcome']:x for x in read(U61/'association_outcome_registry.json')['outcomes']}
    for spec in ['S1','S2','S3']:
        q=alt[alt.specification==spec].set_index('village_id').reindex(d.village_id)
        assert len(q)==456 and q.index.is_unique
        fields=CORE+['fixed_village_area_km2','period_years','population_district_code']
        equal={v: bool(np.allclose(pd.to_numeric(q[v]),pd.to_numeric(d[v]),rtol=1e-12,atol=1e-12,equal_nan=True)) for v in fields}
        for mid in [m for m in protocol()['model_registry'] if m['model_id'].endswith('GEO'+spec)]:
            out=mid['outcome'];r=outcomes.get(out)
            if out.endswith('_ratio'):
                N=q[r['denominator']].to_numpy(float);T=q[r['numerator']].to_numpy(float)
                legal=bool(np.isfinite(np.r_[T,N]).all() and np.all((N>0)&(T>=0)&(T<=N)))
                ratio=bool(np.allclose(q[out],T/N,atol=1e-12,rtol=1e-12))
            else:
                y=q[out].to_numpy(float);legal=bool(np.isfinite(y).all() and np.all((y>=0)&(y==np.floor(y))));ratio=True
            checks.append({'model_id':mid['model_id'],'specification':spec,'N':456,
              'fixed_area_and_environment_equal_by_ID':all(equal.values()),'field_checks':equal,
              'own_numerator_denominator_legal':legal,'saved_ratio_reconciles':ratio,
              'eligible':all(equal.values()) and legal and ratio,
              'interpretation':'Original alternative assignment counts on same fixed456 geometry/X; historical area density not used; no GIS rerun'})
    write(OUT/'conditional_geometry_eligibility.json',checks)
    checkpoint('B03','Independent topology supplemental layer registered; original candidate/Association bytes preserved')
    checkpoint('B04','Exact model budgets/scales/source bindings frozen; 18 geometry alternatives individually checked')

def inputs():
    for p,h in read(OUT/'analysis_input_bindings.json').items():assert sha(ROOT/p)==h,p
    return csv(POOLED),csv(ANNUAL),csv(ALT),csv(SUPP)
def specs():
    a=protocol();r=copy.deepcopy(a['model_registry']);base=next(x for x in r if x['model_id']=='F-intersection_ratio-S3-E')
    for mid,var,replace in [('EXT-I2-intersection','osm_junction_nodes_per_road_km',False),
                            ('EXT-I3-intersection','osm_junction_node_density',True),
                            ('EXT-I2-JU-intersection','osm_junction_nodes_per_road_km_JU_sensitivity',False)]:
        z=copy.deepcopy(base);z.update(model_id=mid,role='separate topology supplement',budget='topology',parent=base['model_id'])
        z['X']=[v for v in CORE if not (replace and v=='osm_road_density')]+[var];r.append(z)
    return r
def model_data(spec):
    pooled,annual,alt,supp=inputs();mid=spec['model_id'];d=pooled.copy();reasons=[]
    if '-Y202' in mid:d=annual[annual.year==int(re.search(r'Y(202[45])',mid).group(1))].copy()
    if '-GEO' in mid:
        gate=next(x for x in read(OUT/'conditional_geometry_eligibility.json') if x['model_id']==mid)
        if not gate['eligible']:raise ValueError('Conditional geometry input gate blocked')
        d=alt[alt.specification==mid.rsplit('GEO',1)[1]].copy()
    if '-LODO' in mid:
        districts=sorted(pooled.population_district_code.unique());omit=districts[int(mid[-2:])-1]
        d=d[d.population_district_code!=omit].copy();reasons.append('LODO omitted district '+omit)
    if mid.endswith('-R20'):
        d['observed_accident_count']=d.r20_retained_accident_count
        d['injuries_observed_sum']=d.r20_excluded_injuries_observed_sum
        d['injuries_valid_accident_count']=d.r20_excluded_injuries_valid_accident_count
        assert d.observed_accident_count.sum()==44202
    if spec.get('budget')=='topology':
        d=d.merge(supp[['village_id',*spec['X'][-1:]]],on='village_id',validate='one_to_one')
    xnames=[ALIASES.get(k,k) for k in spec['X']];required=list(xnames)
    outcome=spec['outcome'];r=next((x for x in read(U61/'association_outcome_registry.json')['outcomes'] if x['outcome']==outcome),None)
    composition=spec['family']=='composition';N=np.ones(len(d));numerator=None
    if composition or outcome.endswith('_ratio') and outcome!='mean_injuries_per_accident':
        N=pd.to_numeric(d[r['denominator']]).to_numpy(float)
        numerator=d[r['numerator']].to_numpy(float) if composition else pd.to_numeric(d[r['numerator']]).to_numpy(float)
        required += [r['denominator']]+(r['numerator'] if composition else [r['numerator']])
    elif outcome=='mean_injuries_per_accident':
        N=d.injuries_valid_accident_count.to_numpy(float);required += ['injuries_observed_sum','injuries_valid_accident_count']
    else: required += [outcome]
    mask=d[required].notna().all(axis=1).to_numpy().copy()
    if composition or outcome.endswith('_ratio'): mask &= N>0
    if '-N10' in mid:mask &= N>=10
    if '-N20' in mid:mask &= N>=20
    if mid=='S4-rear-matched-baseline':mask &= d.median_annotated_road_width.notna().to_numpy()
    if spec['free_area_term']!='none' or spec['offset']!='none':mask &= d.fixed_village_area_km2.to_numpy(float)>0
    if 'injuries_valid_accident_count' in spec['offset']:mask &= d.injuries_valid_accident_count.to_numpy(float)>0
    before=len(d);d=d.loc[mask].copy();N=N[mask]
    if numerator is not None:
        numerator=numerator[mask]
        if composition:
            assert np.allclose(numerator.sum(1),N,rtol=0,atol=0);y=numerator/N[:,None]
        else:
            assert np.all((numerator>=0)&(numerator<=N));y=numerator/N
        assert np.all(numerator==np.floor(numerator))
    elif outcome=='mean_injuries_per_accident':y=d.injuries_observed_sum.to_numpy(float)/N
    else:y=d[outcome].to_numpy(float)
    inc=read(OUT/'implementation_scale_and_inference_contract.json')['increments'];inc['osm_junction_nodes_per_road_km_JU_sensitivity']=1
    columns=['Intercept',*xnames];scales=[1,*[inc.get(v,1) for v in xnames]]
    X=np.column_stack([np.ones(len(d)),*[d[v].to_numpy(float)/inc.get(v,1) for v in xnames]])
    if spec['free_area_term']!='none':
        X=np.column_stack([X,np.log(d.fixed_village_area_km2)]);columns.append('log_fixed_area');scales.append(1)
    districts=sorted(d.population_district_code.unique());reference=districts[0]
    if spec['district_FE']:
        X=np.column_stack([X,*[(d.population_district_code==c).to_numpy(float) for c in districts[1:]]])
        columns += ['district_'+c for c in districts[1:]];scales += [1]*(len(districts)-1)
    offset=np.zeros(len(d))
    if spec['offset']!='none':
        denominator=d.injuries_valid_accident_count.to_numpy(float) if 'injuries_valid' in spec['offset'] else d.period_years.to_numpy(float)*d.fixed_village_area_km2.to_numpy(float)
        assert (denominator>0).all();offset=np.log(denominator)
    w=N if spec['objective_weight']=='own valid accident N' else np.ones(len(d))
    ids=d.village_id.tolist();sample_sha=hashlib.sha256('\n'.join(ids).encode()).hexdigest()
    meta={'model_id':mid,'unit':spec['unit'],'family':spec['family'],'outcome':outcome,'role':spec['role'],
       'parent':spec.get('parent'),'period':spec['period'],'N':len(d),'source_rows':before,'excluded':before-len(d),
       'X_columns':columns,'X_scales':scales,'design_rank':int(np.linalg.matrix_rank(X)),
       'parameters':X.shape[1]*(y.shape[1]-1) if composition else X.shape[1],
       'sample_ID_SHA':sample_sha,'district_reference':reference,'districts':districts,
       'outcome_mean':np.mean(y,axis=0),'objective_weight':spec['objective_weight'],
       'objective_total_weight':w.sum(),'AME_average':'equal eligible villages',
       'denominator_total':N.sum(),'count_zero_N':int(np.sum(y==0)) if not composition else None,
       'own_denominator_min':N.min(),'offset':spec['offset'],'free_area_term':spec['free_area_term'],
       'reference_category':1 if outcome=='T5' else 3 if outcome=='C4' else None,
       'sample_reasons':reasons,'fixed_environment':'B1 annual when annual; B2/B3 original fixed snapshots, no traffic exposure',
       'non_causal':True,'formal_inference_admissible':False,'CI':None,'p_value':None}
    return d,X,y,N,w,offset,meta

if __name__=='__main__':prepare();print('Data prepared; research fit0')
