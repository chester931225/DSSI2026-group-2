"""Construct only four frozen candidate specs from accepted immutable topology cache."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit62b_city_control as c
import pandas as pd,numpy as np
def run():
 c.guard('candidate_construction')
 if (c.OUT/'candidate_construction_execution.json').exists():print('Construction already saved; do not repeat');return
 pins=c.read('workspace_preflight_city.json')['fixed_inputs']
 for name in ['data/temp/unit62b/regional_junction_diagnostics.csv','data/processed/unit62b_intersection_pilot/road_length_compatibility.csv','data/processed/association/taipei_association_pooled.csv']:
  assert c.sha(ROOT/name)==pins[name],name
 nodes=pd.read_csv(ROOT/'data/temp/unit62b/regional_junction_diagnostics.csv',dtype={'village_id':str});assert nodes.node_id.is_unique
 lens=pd.read_csv(ROOT/'data/processed/unit62b_intersection_pilot/road_length_compatibility.csv',dtype={'village_id':str});assert len(lens)==456 and lens.village_id.is_unique
 environmental=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',usecols=['village_id','district_name',*c.CORE,*c.EXTRA],dtype={'village_id':str})
 f=lens.merge(environmental.drop(columns='district_name'),on='village_id',validate='one_to_one').sort_values('village_id').reset_index(drop=True);assert len(f)==456
 nodes['covered_ids_parsed']=nodes.covered_village_ids.map(json.loads);nodes['in_original_city']=nodes.covered_ids_parsed.map(bool)
 city=nodes.loc[nodes.in_original_city].copy();outside=nodes.loc[~nodes.in_original_city];assert city.spatial_assignment.isin(['unique_interior','shared_boundary','city_boundary','micro_overlap']).all()
 allocation=[]
 for r in city.itertuples():
  if r.spatial_assignment=='unique_interior':
   assert r.covered_ids_parsed==[r.village_id]
   for vb in ['VB1','VB2']:allocation.append(dict(node_id=r.node_id,village_id=r.village_id,boundary=vb,weight=1.,candidate_type=r.candidate_type))
  elif r.spatial_assignment=='shared_boundary':
   assert len(r.covered_ids_parsed)>1
   for vid in r.covered_ids_parsed:allocation.append(dict(node_id=r.node_id,village_id=vid,boundary='VB2',weight=1/len(r.covered_ids_parsed),candidate_type=r.candidate_type))
  # Positive area overlap / city edge / original hole never forced to any village.
 alloc=pd.DataFrame(allocation);assert not alloc.duplicated(['node_id','village_id','boundary']).any()
 sums=alloc.groupby(['node_id','boundary']).weight.sum();assert np.allclose(sums,1.)
 for vb in ['VB1','VB2']:
  for label,kind in c.CLASSES.items():
   totals=alloc.loc[alloc.boundary.eq(vb)&alloc.candidate_type.eq(kind)].groupby('village_id').weight.sum()
   f[f'{label}_{vb}']=f.village_id.map(totals).fillna(0.)
 f['compatible_road_length_km']=f.pbf_inclusive_m/1000;f['compatible_effective_road_length_km']=f.pbf_effective_m/1000;f['original_effective_road_length_km']=f.original_effective_m/1000;f['original_inclusive_road_length_km']=f.original_inclusive_m/1000;f['compatible_inclusive_road_density']=f.compatible_road_length_km/f.fixed_area_km2
 fields={'osm_junction_node_count_candidate':'J','osm_uncertain_junction_node_count_candidate':'U','osm_ramp_junction_node_count_candidate':'R','osm_roundabout_entry_node_count_candidate':'Q'}
 for field,label in fields.items():f[field]=f[label+'_VB1']
 f['osm_junction_node_density_candidate']=f.J_VB1/f.fixed_area_km2;f['osm_junction_nodes_per_road_km_candidate']=f.J_VB1/f.compatible_road_length_km.where(f.compatible_road_length_km.gt(0))
 f['JU_VB1']=f.J_VB1+f.U_VB1;f['JU_VB2']=f.J_VB2+f.U_VB2
 for vb in ['VB1','VB2']:
  f['uncertainty_share_'+vb]=f['U_'+vb]/f['JU_'+vb].where(f['JU_'+vb].gt(0));f['JU_density_'+vb]=f['JU_'+vb]/f.fixed_area_km2;f['JU_per_road_km_'+vb]=f['JU_'+vb]/f.compatible_road_length_km.where(f.compatible_road_length_km.gt(0))
 f['osm_uncertain_junction_node_share_candidate']=f.uncertainty_share_VB1
 source=c.prior.old('historical_pbf_source_manifest.json');assert c.sha(ROOT/source['path'])==source['sha256']
 f['source_snapshot']='2025-01-01T21:21:00Z';f['source_pbf_sha256']=source['sha256'];f['method']='INT-S1';f['method_version']='2.1';f['primary_boundary']='VB-S1';f['formal_feature_adoption']=False;f['candidate_measurement_valid']=True;f['uncertain_node_present']=f.U_VB1.gt(0);f['candidate_value_state']=np.where(f.J_VB1.eq(0),'observed_zero','observed_positive')
 long=[]
 for spec in c.SPECS:
  vb='VB2' if spec.endswith('VB2') else 'VB1';expanded='-JU-' in spec;count=f['JU_'+vb] if expanded else f['J_'+vb]
  d=f[['village_id','district_name','standard_village_name','fixed_area_km2','compatible_road_length_km']].copy();d['specification']=spec;d['node_count']=count;d['node_density']=count/f.fixed_area_km2;d['nodes_per_road_km']=count/f.compatible_road_length_km.where(f.compatible_road_length_km.gt(0))
  for k in c.CLASSES:d[k]=f[k+'_'+vb]
  d['uncertainty_share']=f['uncertainty_share_'+vb];d['weighted_boundary_count']=vb=='VB2';d['formal_feature_adoption']=False;long.append(d)
 long=pd.concat(long,ignore_index=True);assert len(long)==1824 and not long.duplicated(['specification','village_id']).any()
 city=city.drop(columns='covered_ids_parsed');city['source_snapshot']=f.source_snapshot.iloc[0];city['source_pbf_sha256']=f.source_pbf_sha256.iloc[0];city['method_version']='2.1'
 ledger=nodes[['node_id','candidate_type','spatial_assignment','covered_village_ids','in_original_city']].copy();ledger['scope_note']=np.where(ledger.in_original_city,'Original polygon cover; city candidate audit','Outside original city or polygon hole; regional context, not city missing-village count')
 review=pd.read_csv(c.prior.DATA/'intersection_pilot_human_review_v2.csv')
 review['student_review_completed']=True;review['student_decision']=np.where(review.original_qa_case_id.isin(c.prior.PENDING),'Accepted actual supplemental results and explicit limits in current user reply',review.student_decision);review['supplemental_student_approval']=review.original_qa_case_id.isin(c.prior.PENDING);review['final_gate_status']='A; candidate construction authorized, formal adoptionFalse';review['independent_ground_truth_verified']=False
 c.csv('candidate_taipei_village_junction_features.csv',f,True);c.csv('candidate_taipei_village_junction_specifications.csv',long,True);c.csv('candidate_topological_junction_nodes.csv',city,True);c.csv('regional_node_assignment_ledger.csv',ledger,True);c.csv('junction_node_village_allocations.csv',alloc,True);c.csv('intersection_pilot_human_review_v3.csv',review,True)
 classifications=[]
 for label,kind in c.CLASSES.items():
  n=int(city.candidate_type.eq(kind).sum());classifications.append(dict(classification=kind,symbol=label,unique_city_nodes=n,share=n/len(city),primary_J_inclusion=label=='J',definition_scope='Original city covered Node; not physical junction truth'))
 c.csv('junction_city_classification.csv',pd.DataFrame(classifications))
 spatial=[]
 for scope,sub in [('regional_all_saved',nodes),('original_city_covered',city),('outside_original_city_or_hole',outside)]:
  for status,n in sub.spatial_assignment.value_counts().items():spatial.append(dict(scope=scope,spatial_assignment=status,node_count=int(n),interpretation='Regional outside nodes are not unassigned city villages; exact original polygons retained'))
 c.csv('junction_spatial_assignment_diagnostics.csv',pd.DataFrame(spatial))
 c.save('junction_candidate_feature_registry.json',dict(method_version='2.1',source_snapshot=f.source_snapshot.iloc[0],primary='INT-S1-J-VB1',specifications=c.SPECS,formal_feature_adoption=False,classification_unchanged=True,original_INT_S1_algorithm_sha256=c.sha(ROOT/'data/code/unit62b_topology.py'),definition_contract_sha256=c.sha(c.PARENT/'intersection_definition_registry_v2_1.json'),area='Original geometry area km2',length='Accepted inclusive PBF15-class line-union km; separate original/effective fields',zero_policy='Qualified no counted nodes=observed0; undefined ratio/zeroL=NA; U/(J+U)NA whenJ+U0',boundary='VB1 unique interior; VB2 additionally exact shared boundary only1/k; no city-edge or area-overlap allocation',all24_QA_accepted_limited_scope=True,rare_case_limits_remain=True,physical_ground_truth=False,formal_dataset_merge_performed=False))
 c.save('candidate_construction_execution.json',dict(full_city_constructed=True,wide_rows=len(f),wide_columns=len(f.columns),long_rows=len(long),city_nodes=len(city),regional_saved_nodes=len(nodes),allocation_rows=len(alloc),raw_PBF_reparse_calls=0,original_pilot_recomputations=0,road_length_recomputations=0,classification_recomputations=0,spatial_assignment_recomputations=0,network_requests=0,package_environment_security_changes=0,accident_outcome_correlations=0,accident_outcome_fits=0,output_hashes={p.relative_to(ROOT).as_posix():c.sha(p) for p in c.DATA.glob('*.csv')}))
 c.checkpoint('C10A',['Constructed isolated456-village wide and1824 four-spec long candidate tables','Reused accepted node assignments and compatible lengths; no original classification/GIS/PBF recomputation'],['Citywide uncertainty and bounded sensitivity diagnostics'],full_city_constructed=True)
 print(pd.DataFrame(classifications).to_string(index=False));print('Wide',f.shape,'Long',long.shape,'Outside context',len(outside))
if __name__=='__main__':run()
