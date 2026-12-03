"""Independent original-polygon, count, ratio, rank-correlation and VIF checks."""
import json,collections,math
import pandas as pd,numpy as np,geopandas as gpd,shapely
from scipy.linalg import svdvals
import unit62b_city_control as c
def run():
 checks=[]
 def ck(name,ok):checks.append(dict(check=name,pass_=bool(ok)));assert ok,name
 c.protected_check();ck('Protected phase1 and previous72-output delivery remain immutable except PROJECT',True)
 f=pd.read_csv(c.DATA/'candidate_taipei_village_junction_features.csv',dtype={'village_id':str});long=pd.read_csv(c.DATA/'candidate_taipei_village_junction_specifications.csv',dtype={'village_id':str});nodes=pd.read_csv(c.DATA/'candidate_topological_junction_nodes.csv',dtype={'village_id':str});source=pd.read_csv(c.ROOT/'data/temp/unit62b/regional_junction_diagnostics.csv',dtype={'village_id':str});alloc=pd.read_csv(c.DATA/'junction_node_village_allocations.csv',dtype={'village_id':str});b=gpd.read_file(c.ROOT/'data/raw/G97_A_CAVLGE_P.shp');b['village_id']=b.CPTVID.astype(str)
 ck('456 unique original village keys',len(f)==456 and f.village_id.is_unique and set(f.village_id)==set(b.village_id));ck('1824 unique fixed-spec village rows',len(long)==1824 and not long.duplicated(['village_id','specification']).any());ck('Exactly four original specifications',set(long.specification)==set(c.SPECS))
 s=source.set_index('node_id');n=nodes.set_index('node_id');ck('City original Node IDs unique',n.index.is_unique)
 for col in ['x_m','y_m','physical_branch_count','connected_way_ids','neighbor_node_ids','candidate_type','uncertainty_reason','village_id','spatial_assignment','covered_village_ids']:
  ck('Unchanged original Node '+col,n[col].fillna('<NA>').equals(s.loc[n.index,col].fillna('<NA>')))
 # Independent vectorized original covers query; no snap, buffer or geometry repair.
 tree=shapely.STRtree(np.asarray(b.geometry));points=shapely.points(source.x_m.to_numpy(),source.y_m.to_numpy());pairs=tree.query(points,predicate='covered_by');actual=collections.defaultdict(list)
 for i,j in pairs.T:actual[int(i)].append(str(b.iloc[int(j)].CPTVID))
 ids=[]
 for i,r in enumerate(source.itertuples()):
  found=sorted(actual[i]);expected=sorted(json.loads(r.covered_village_ids))
  if found!=expected:ids.append(r.node_id)
 ck('All55285 saved original spatial cover sets independently match',not ids)
 city_ids={int(source.iloc[i].node_id) for i,hits in actual.items() if hits};ck('Exact city scope, no regional outside counted as city',city_ids==set(nodes.node_id))
 poly={str(r.CPTVID):r.geometry for r in b.itertuples()};inside=shapely.contains(np.asarray([poly[v] for v in nodes.village_id],dtype=object),shapely.points(nodes.x_m,nodes.y_m));ck('All current city assignments strict original interiors',bool(inside.all()))
 ck('All four classes mutually exclusive; no reclassification',set(nodes.candidate_type)==set(c.CLASSES.values()) and len(nodes)==sum(nodes.candidate_type.eq(k).sum() for k in c.CLASSES.values()))
 ck('Ordinary status exactly candidate_valid',np.array_equal(nodes.candidate_valid,nodes.candidate_type.eq(c.CLASSES['J'])))
 ck('Node allocations unique byNode/village/spec',not alloc.duplicated(['node_id','village_id','boundary']).any());ck('Legal allocation weights sum1',np.allclose(alloc.groupby(['node_id','boundary']).weight.sum(),1))
 # Independent dictionary increments, not the producer groupby/mapping pipeline.
 totals=collections.Counter()
 for r in nodes.itertuples():totals[(r.village_id,r.candidate_type)]+=1
 for vb in ['VB1','VB2']:
  for label,kind in c.CLASSES.items():ck(label+'_'+vb+' all456 independent counts',all(abs(getattr(r,label+'_'+vb)-totals[(r.village_id,kind)])<1e-12 for r in f.itertuples()))
 ck('Current all-VB2=VB1 reflects zero observed boundary cases',not source.spatial_assignment.eq('shared_boundary').any() and np.array_equal(f.J_VB1,f.J_VB2) and np.array_equal(f.U_VB1,f.U_VB2))
 for r in c.read('workspace_preflight_city.json')['fixed_inputs'].items():ck('Fixed input SHA '+r[0],c.sha(c.ROOT/r[0])==r[1])
 area=np.array([poly[v].area/1e6 for v in f.village_id]);ck('Fixed original geometry areas all456',np.allclose(area,f.fixed_area_km2,rtol=1e-13,atol=1e-13));ck('Compatible L positive all456',f.compatible_road_length_km.gt(0).all())
 orig=pd.read_csv(c.ROOT/'data/processed/unit62b_intersection_pilot/road_length_compatibility.csv',dtype={'village_id':str}).set_index('village_id').loc[f.village_id]
 for field,sourcecol,scale in [('compatible_road_length_km','pbf_inclusive_m',1000),('compatible_effective_road_length_km','pbf_effective_m',1000),('original_effective_road_length_km','original_effective_m',1000),('original_inclusive_road_length_km','original_inclusive_m',1000)]:ck(field+' unchanged accepted denominator',np.allclose(f[field],orig[sourcecol].to_numpy()/scale,rtol=1e-14))
 orig_env=pd.read_csv(c.ROOT/'data/processed/association/taipei_association_pooled.csv',usecols=['village_id','district_name','population_district_code',*c.CORE,*c.EXTRA],dtype={'village_id':str,'population_district_code':str}).set_index('village_id').loc[f.village_id].reset_index()
 for field in c.CORE+c.EXTRA:ck('Original environmental '+field+' unchanged',np.allclose(f[field],orig_env[field],rtol=1e-14))
 fi=f.set_index('village_id');ratio_checks=0
 for spec,g in long.groupby('specification'):
  ref=fi.loc[g.village_id];expanded='-JU-' in spec;vb='VB2' if spec.endswith('VB2') else 'VB1';num=ref['J_'+vb].to_numpy()+(ref['U_'+vb].to_numpy() if expanded else 0)
  ck(spec+' counts all456',np.allclose(g.node_count,num));ck(spec+' density all456',np.allclose(g.node_density,num/ref.fixed_area_km2));ck(spec+' perkm all456',np.allclose(g.nodes_per_road_km,num/ref.compatible_road_length_km));ratio_checks+=3*len(g)
  ck(spec+' denominator-correct uncertainty all456',np.allclose(g.uncertainty_share,ref['U_'+vb]/(ref['J_'+vb]+ref['U_'+vb])))
 ck('ID=IR*compatible inclusive RD all456',np.allclose(f.osm_junction_node_density_candidate,f.osm_junction_nodes_per_road_km_candidate*f.compatible_inclusive_road_density))
 concentration=c.read('junction_uncertainty_concentration.json');u=f.sort_values(['U_VB1','village_id'],ascending=[False,True]).head(10);ck('Uncertainty concentration top10 fraction',abs(u.U_VB1.sum()/f.U_VB1.sum()-concentration['top10_share_of_city_U'])<1e-14)
 reasons=pd.read_csv(c.OUT/'junction_uncertainty_reasons.csv').set_index('reason').unique_uncertain_nodes;rc=collections.Counter(x for r in nodes.loc[nodes.candidate_type.eq(c.CLASSES['U'])].uncertainty_reason for x in set(r.split('|')));ck('Uncertainty overlapping reason counts correct',dict(reasons)==dict(rc))
 defs=pd.read_csv(c.OUT/'junction_definition_sensitivity_by_village.csv');ck('Definition counts/details complete2736rows',len(defs)==456*6)
 for row in pd.read_csv(c.OUT/'junction_definition_sensitivity.csv').itertuples():
  g=defs.loc[defs.boundary.eq(row.boundary)&defs.variable.eq(row.variable)];delta=g.JU.to_numpy()-g.J.to_numpy();ck(row.boundary+row.variable+' difference/P95/median',np.allclose([np.median(delta),np.quantile(delta,.95),max(delta)],[row.median_difference,row.P95_difference,row.maximum_difference]));ck(row.boundary+row.variable+' rank agreement',abs(pd.Series(g.J.to_numpy()).corr(pd.Series(g.JU.to_numpy()),method='spearman')-row.Spearman)<1e-12)
 env=pd.read_csv(c.OUT/'junction_environmental_correlations.csv');expected={(j,x) for j in ['osm_junction_node_count_candidate','osm_junction_node_density_candidate','osm_junction_nodes_per_road_km_candidate'] for x in c.CORE+c.EXTRA};ck('Exactly original21 environmental pairs',set(zip(env.candidate,env.existing_X))==expected and len(env)==21)
 for r in env.itertuples():
  a=f[r.candidate];z=f[r.existing_X];ck(r.candidate+'/'+r.existing_X+' Pearson independent pandas',abs(a.corr(z)-r.Pearson)<1e-12);ck(r.candidate+'/'+r.existing_X+' Spearman independent pandas',abs(a.corr(z,method='spearman')-r.Spearman)<1e-12);ck(r.candidate+'/'+r.existing_X+' N/missing/zero',r.valid_N==456 and r.missing_pair_N==0 and r.candidate_zero_N==a.eq(0).sum() and r.X_zero_N==z.eq(0).sum())
 # Independent inverse-correlation VIF vs production residual projections.
 vf=pd.read_csv(c.OUT/'junction_candidate_vif.csv');diagnostics=c.read('junction_candidate_design_diagnostics.json');f['log_fixed_area']=np.log(f.fixed_area_km2)
 for design in diagnostics['designs']:
  columns=design['columns'];cont=columns[1:1+design['continuous_predictors']];D=pd.get_dummies(orig_env.population_district_code,drop_first=True,dtype=float).to_numpy();raw=np.column_stack([np.ones(len(f)),f[cont],D]);z=raw.copy();z[:,1:1+len(cont)]=(f[cont]-f[cont].mean())/f[cont].std(ddof=0);R=np.linalg.qr(z)[1];rk=int((np.abs(np.diag(R))>1e-10).sum());ck(design['design']+' independent QR full rank',rk==design['rank']==raw.shape[1]);ck(design['design']+' independent singular values/conditions',np.allclose(svdvals(raw),design['singular_values_original']) and abs(svdvals(z)[0]/svdvals(z)[-1]-design['condition_continuous_zscore'])<1e-10)
  inv=np.linalg.inv(np.corrcoef(raw[:,1:].T));v=vf.loc[vf.design.eq(design['design'])].set_index('variable').loc[cont].VIF.to_numpy();ck(design['design']+' VIF independent inverse correlation',np.allclose(inv.diagonal()[:len(cont)],v,rtol=1e-10));ck(design['design']+' same456 matched sample',design['sample_village_ids']==f.village_id.tolist())
 ck('No full3log identity model, no EXT-I5 orI6',not any('I5' in x['design'] or 'I6' in x['design'] for x in diagnostics['designs']))
 review=pd.read_csv(c.DATA/'intersection_pilot_human_review_v3.csv');ck('Actual all24 accepted with physical truthFalse',len(review)==24 and review.student_review_completed.all() and not review.independent_ground_truth_verified.any())
 hand=c.read('unit62b_final_student_decision_handoff.json');ck('Formal feature adoptionFalse, core/budget/progress retained',hand['formal_feature_adoption']==False and hand['core_H']==6 and hand['primary_comparisons']==11 and hand['primary_models']==7 and hand['model_budget']==171 and hand['official_research_progress']==.74);ck('No outcomes or new units or Git writes',hand['accident_outcome_correlations']==hand['real_accident_outcome_fits']==hand['git_writes']==0 and not hand['unit63_authorized'] and not hand['unit62c_authorized'])
 negative=[]
 for action in ['download','install','INT-S2','outcome_correlation','outcome_fit','formal_registry','formal_data','hypothesis_change','budget_change','unit62c','unit63','unit64','unit65','traffic','VKT','git_write','fallback_as_target']:
  blocked=False
  try:c.guard(action)
  except AssertionError:blocked=True
  negative.append(dict(action=action,rejected=blocked));ck('Guard rejects '+action,blocked)
 denied=False
 try:c.prior.guard('fullcity',student_approved=False,stage_gate='A')
 except AssertionError:denied=True
 ck('Hypothetical unapprovedQA still blocks fullcity',denied);negative.append(dict(action='hypothetical_unapproved_QA',rejected=denied));c.save('unit62b_city_negative_tests.json',dict(cases=negative,passed=len(negative),test_type='Guard-only; forbidden operations not attempted'))
 git=c.prior.gitstate();ck('Same mainHEAD/cachedref; empty stage',git['HEAD']==git['cached_origin_main']==c.read('workspace_preflight_city.json')['git']['HEAD'] and git['branch']=='main' and git['staged']=='')
 for row in checks:row['pass']=row.pop('pass_')
 c.save('unit62b_city_independent_verification.json',dict(checks=checks,passed=len(checks),all55285_spatial_cover_sets_checked=True,ratio_cell_values_verified=ratio_checks,independent_methods='Original polygon STRtree covered_by; Counter count reconstruction; pandas correlations; inverse-correlation VIF; QR and scipy singular values; no production helper repeated',inference_or_physical_truth_claim=False,original_history_unchanged=True,extra_X_projection_fits_in_validator=0))
 c.save('road_denominator_compatibility_review.json',dict(villages=456,original15_road_class_contract=True,inclusive_L_positive=int(f.compatible_road_length_km.gt(0).sum()),maximum_accepted_inclusive_PBF_vs_SHP_difference_m=float(abs(orig.pbf_inclusive_m-orig.original_inclusive_m).max()),maximum_accepted_effective_difference_m=float(abs(orig.pbf_effective_m-orig.original_effective_m).max()),recomputed_road_lengths=0,identity_test_uses_compatible_inclusive_RD=True,original_road_density_not_overwritten=True))
 c.checkpoint('C15A',['Independent city/polygon/count/ratio/correlation/VIF checks complete','Both historical deliveries unchanged; guard rejects forbidden followups'],['Prepare and clean-execute new scientific notebooks; final review'],full_city_constructed=True)
 print('Independent assertion groups',len(checks),'ratio cells',ratio_checks,'negative cases',len(negative))
if __name__=='__main__':run()
