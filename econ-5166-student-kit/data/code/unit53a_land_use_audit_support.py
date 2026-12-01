"""Unit5.3A isolated original-B2 geometry audit, not a replacement dataset.

Original files and geometry never written. Reuses the frozen Unit2.5 geometry
contract, verifies measured per-village R/Q against official B2, then attributes
uncertainty by atomic source-flag membership rather than summing overlaps.
"""
from pathlib import Path
import sys,json,time,itertools,hashlib
import numpy as np
import pandas as pd
import shapely as sh
import geopandas as gpd

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'finding'))
import validate_taipei_land_use_feasibility_execution as gate
import taipei_land_use_transportation_facilities_comparison_support as previous
import unit25_zoning_support as old
OUT=gate.OUT;TEMP=Path('data/temp/unit53a_land_use_feasibility');CORE=old.CORE
clean=previous.clean
def save(root,name,obj):
 (root/OUT/name).write_text(json.dumps(clean(obj),ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8',newline='\n')
def read(root,name):return gate.read(root/OUT/name)
def geom_save(root,name,g):
 p=root/TEMP/'pilot_geometry'/(name+'.wkb');p.write_bytes(g.wkb);return {'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':gate.sha(p),'area_m2':g.area,'valid':g.is_valid}
def geom_read(root,item):
 p=root/item['path'];assert gate.sha(p)==item['sha256'];return sh.from_wkb(p.read_bytes())
def attributes(root):
 b=pd.read_csv(root/'data/processed/taipei_dataset_b2.csv',dtype={'village_id':str},na_values=['__MISSING__']).sort_values('village_id').reset_index(drop=True)
 labels=pd.read_csv(root/'finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv',usecols=['village_id','primary_label','comparison_label'],dtype={'village_id':str})
 b=b.merge(labels,on='village_id',validate='one_to_one');assert len(b)==456 and b.village_id.is_unique;return b

def atomic_attribution(q,flags):
 cells=[((),q)]
 for name,g in flags.items():
  new=[]
  for key,shape in cells:
   inside=old.poly(shape.intersection(g));outside=old.poly(shape.difference(g))
   if inside.area>0:new.append((key+(name,),inside))
   if outside.area>0:new.append((key,outside))
  cells=new
 return cells

def reconstruct(root):
 gate.authorize(root,'limited_GIS_pilot');gate.verify_sources(root);previous.prior.block_fitting();start=time.perf_counter()
 binding=gate.read(root/'data/temp/unit25_validation/input_bindings.json');hand=gate.read(root/'data/temp/unit25_validation/handoff_bindings.json')
 # Hashes in these old local manifests are independently anchored to the frozen
 # original files/protected preflight list. No existing script's writer runs.
 ctx=old.Context(root,binding,hand);ctx.root=root/TEMP/'intermediate'
 ctx.repair();ctx.revise_classification();scenario=ctx.scenario(ctx.newcat,label='unit53a_original_v2_reconstruction')
 f=attributes(root);assert f.village_id.tolist()==ctx.base.village_id.tolist()
 R=ctx.village_areas(scenario['sets']['identified_zoning']);Q=ctx.village_areas(scenario['sets']['uncertain_union']);A=f.fixed_village_area_m2.to_numpy()
 er=float(np.max(abs(R-f.identified_zoning_area_m2)));eq=float(np.max(abs(Q-f.uncertain_union_area_m2)));assert er<=.1 and eq<=.1,(er,eq)
 sets=scenario['sets'];q=sets['uncertain_union'];geoms={'city':ctx.city,'R':sets['identified_zoning'].intersection(ctx.city),'Q':q,'candidate':sets['candidate_zoning'].intersection(ctx.city),'uncovered':sets['uncovered'],'sensitive':sets['geometry_sensitive'].intersection(ctx.city),'unclassified':sets['unclassified'].intersection(ctx.city),'cross_class':sets['cross_class_overlap'].intersection(ctx.city),'known_unknown':sets['classified_unclassified_overlap'].intersection(ctx.city)}
 flags={'U01_uncovered':geoms['uncovered'],'U02_unclassified':geoms['unclassified'],'U04_cross_class':geoms['cross_class'],'U05_known_unknown':geoms['known_unknown'],'U06_sensitive_geometry':geoms['sensitive']}
 # U03 is NOT assigned from all296 dictionary keys. The original sole unknown
 # feature is separately inventoried; known mixed-special-use is not a Q cause.
 original_unknown=ctx.raw.loc[ctx.newcat=='unclassified',old.KEYS]
 composite_unknown=ctx.raw.loc[(ctx.newcat=='unclassified')&ctx.raw['使用分區'].fillna('').str.contains('兼|暨|／|/|及')]
 assert len(original_unknown)==1
 cells=atomic_attribution(q,flags);ledger=[];parts_by_reason={}
 for i,(key,g) in enumerate(cells):
  category=key[0] if len(key)==1 else 'U07_mixed_causes' if key else 'U07_unattributed'
  parts_by_reason.setdefault(category,[]).append(g);area=ctx.village_areas(g);f[f'atomic_{i:02d}_m2']=area
  ledger.append({'atom_id':i,'flags':list(key),'exclusive_category':category,'city_union_m2':g.area,'village_sum_m2':float(area.sum()),'affected_villages':int((area>0).sum()),'geometry':geom_save(root,'atomic_'+str(i),g),'evidence':'reconstructed original-source membership; mixed means coexistence, not causal priority'})
 sums=np.zeros(456);sources=[]
 for reason in ['U01_uncovered','U02_unclassified','U03_unclassified_compound','U04_cross_class','U05_known_unknown','U06_sensitive_geometry','U07_mixed_causes','U07_unattributed']:
  g=sh.union_all(parts_by_reason.get(reason,[]));area=ctx.village_areas(g) if not g.is_empty else np.zeros(456);f[reason+'_m2']=area;sums+=area
  sources.append({'source':reason,'city_union_km2':g.area/1e6,'village_sum_km2':float(area.sum()/1e6),'share_original_unknown':float(area.sum()/f.uncertain_union_area_m2.sum()),'affected_villages':int((area>0).sum()),'confidence':'direct reconstructed geometry' if reason!='U07_unattributed' else 'explicit unassigned residual','note':'No actual unclassified compound source' if reason=='U03_unclassified_compound' else 'source co-occurrence preserved' if reason=='U07_mixed_causes' else ''})
 f['attribution_residual_m2']=f.uncertain_union_area_m2-sums;assert abs(f.attribution_residual_m2).max()<=.1
 nonexclusive=[]
 for name,g in flags.items():
  area=ctx.village_areas(g.intersection(q));f[name+'_flag_area_m2']=area
  nonexclusive.append({'flag':name,'city_union_km2':g.intersection(q).area/1e6,'village_sum_km2':area.sum()/1e6,'affected_villages':int((area>0).sum()),'not_additive':True})
 groups=[]
 for model,col,ks in [('primary','primary_label',range(3)),('comparison','comparison_label',range(2))]:
  for k in ks:
   sub=f.loc[f[col].eq(k)];groups.append({'model':model,'cluster':k,'n':len(sub),'area_km2':sub.fixed_village_area_m2.sum()/1e6,'recognized_km2':sub.identified_zoning_area_m2.sum()/1e6,'unknown_km2':sub.uncertain_union_area_m2.sum()/1e6,'area_weighted_coverage':sub.identified_zoning_area_m2.sum()/sub.fixed_village_area_m2.sum(),'equal_village_coverage':sub.identified_zoning_coverage_share.mean()})
 districts=[]
 for d,sub in f.groupby('district_name',sort=False):
  reason_areas={s['source']:float(sub[s['source']+'_m2'].sum()/1e6) for s in sources};districts.append({'district':d,'n':len(sub),'area_km2':sub.fixed_village_area_m2.sum()/1e6,'recognized_km2':sub.identified_zoning_area_m2.sum()/1e6,'unknown_km2':sub.uncertain_union_area_m2.sum()/1e6,'area_weighted_coverage':sub.identified_zoning_area_m2.sum()/sub.fixed_village_area_m2.sum(),'equal_village_coverage':sub.identified_zoning_coverage_share.mean(),'main_source':max(reason_areas,key=reason_areas.get),'source_km2':reason_areas})
 choices=[]
 for d,sub in f.groupby('district_name',sort=False):
  order=sub.sort_values(['identified_zoning_coverage_share','village_id']);median=float(sub.identified_zoning_coverage_share.median());selected=[('lowest',order.iloc[0]),('nearest_median',sub.assign(median_distance=(sub.identified_zoning_coverage_share-median).abs()).sort_values(['median_distance','village_id']).iloc[0]),('highest',order.iloc[-1])];seen=set()
  for role,row in selected:
   if row.village_id not in seen:choices.append({'district':d,'role':role,'village_id':row.village_id,'name':row.standard_village_name,'coverage':row.identified_zoning_coverage_share});seen.add(row.village_id)
 assert len(choices)<=36
 f.to_csv(root/OUT/'village_uncertainty_audit.csv',index=False,lineterminator='\n')
 save(root,'baseline_coverage_reconciliation.json',{'village_n':456,'district_n':12,'fixed_area_sum_km2':A.sum()/1e6,'fixed_union_area_km2':ctx.city.area/1e6,'village_sum_minus_union_m2':A.sum()-ctx.city.area,'recognized_village_sum_km2':f.identified_zoning_area_m2.sum()/1e6,'recognized_city_union_km2':geoms['R'].area/1e6,'unknown_village_sum_km2':f.uncertain_union_area_m2.sum()/1e6,'unknown_city_union_km2':q.area/1e6,'area_weighted_coverage':f.identified_zoning_area_m2.sum()/A.sum(),'equal_village_coverage':f.identified_zoning_coverage_share.mean(),'R_reconstruction_max_error_m2':er,'Q_reconstruction_max_error_m2':eq,'partition_max_error_m2':float(abs(f.identified_zoning_area_m2+f.uncertain_union_area_m2-f.fixed_village_area_m2).max()),'attribution_residual_max_m2':float(abs(f.attribution_residual_m2).max()),'threshold_counts':{str(n):int(f['coverage_ge_'+str(n)].sum()) for n in old.THRESHOLDS},'groups':groups,'geographic_concentration':{'top5_villages_unknown_share':f.nlargest(5,'uncertain_union_area_m2').uncertain_union_area_m2.sum()/f.uncertain_union_area_m2.sum(),'top10_villages_unknown_share':f.nlargest(10,'uncertain_union_area_m2').uncertain_union_area_m2.sum()/f.uncertain_union_area_m2.sum(),'top2_districts_unknown_share':sum(sorted([x['unknown_km2'] for x in districts],reverse=True)[:2])/(f.uncertain_union_area_m2.sum()/1e6)},'local_original_geometry_reconstruction_seconds':time.perf_counter()-start,'FullModeB':False,'scope':'Local original-B2 geometry reconstruction under original working assumptions only; not all-source Chapter2 ModeB'})
 save(root,'unknown_area_attribution.json',{'sources_exclusive':sources,'flags_nonexclusive':nonexclusive,'atomic_ledger':ledger,'original_unknown_records':original_unknown.to_dict('records'),'unclassified_compound_source_n':len(composite_unknown),'formal_crosswalk_compound_keys':296,'not296_unknown_types':True,'numeric_residual_not_forced_zero':True,'residual_m2_sum':float(f.attribution_residual_m2.sum()),'area_tolerance_m2':.1})
 save(root,'district_uncertainty_audit.json',districts);save(root,'pilot_village_selection.json',{'selection_before_candidate_overlay':True,'purposive_not_random':True,'rule':'Original within-district coverage min,nearestmedian,max; tiesID','villages':choices,'n':len(choices),'cluster_or_effect_used':False})
 save(root,'baseline_geometry_manifest.json',{'geometries':{name:geom_save(root,name,g) for name,g in geoms.items()},'formal_raw_or_GIS_modified':False,'source_helper':{'path':'data/code/unit25_zoning_support.py','sha256':gate.sha(root/'data/code/unit25_zoning_support.py')},'reconstruction_assumptions':ctx.facts})
 # Each dictionary key gets a union-based area diagnostic, not raw sum as gain.
 inventory=[]
 print('Original R/Q reconciled. Dictionary union audit begins.',flush=True)
 for n,row in enumerate(ctx.v2.to_dict('records')):
  mask=np.ones(len(ctx.raw),dtype=bool)
  for a,b in zip(old.KEYS,old.OUTKEY):mask &= ctx.raw[a].fillna('').astype(str).eq(str(row[b])).to_numpy()
  reference=ctx.reference[mask];g=sh.union_all(reference);inside=g.intersection(ctx.city);contribution=inside.intersection(q)
  inventory.append({**row,'source_records':int(mask.sum()),'raw_area_sum_m2':float(sh.area(ctx.ug[mask]).sum()),'reference_area_sum_m2':float(sh.area(reference).sum()),'union_area_m2':g.area,'city_intersection_m2':inside.area,'original_Q_intersection_m2':contribution.area,'original_invalid_records':int((~ctx.original_valid&mask).sum()),'districts':sorted([d for d,shape in ctx.districts.items() if shape.intersection(inside).area>0]),'Q_contribution_nonexclusive_across_keys':True})
  if n%75==0:print('Dictionary keys',n+1,'/296',flush=True)
 save(root,'original_classification_inventory.json',{'keys':inventory,'records':15518,'dictionary_key_count':296,'definition':'Five-field compound lookup keys, not unique land-use types or automatically ambiguous classifications','original_invalid':143,'accepted_consistent_repairs':105,'sensitive_withheld':38,'known_mixed_special_records':int((ctx.newcat=='mixed_special_use').sum())})
 priorities=[x for x in inventory if x['research_zoning_category'] in ['unclassified','mixed_special_use']];priorities.sort(key=lambda x:(-x['original_Q_intersection_m2'],x['original_zoning_code']))
 save(root,'classification_review_priorities.json',{'review':priorities[:20],'eligible_keys_n':len(priorities),'reviewed_keys_n':min(20,len(priorities)),'priority_by':'Actual Q intersection, not feature count; key contributions may overlap and are not summed','proposed_dictionary_status':'candidate only; no raw or formal crosswalk changes'})
 save(root,'original_measurement_contract_audit.json',{'source_level':'Detailed planning only builds originalB2; official main archive alreadyinUnit1.4 but notusedB2','raw':{'15518features':True,'143invalid':True,'296keys_nottypes':True,'working_CRS':'EPSG3826 GradeB, original PRJ absent','source_snapshot':'2025-01 content description /2026-04-09 resource; not legal effective date or two annualobservations'},'readable_steps':['Five-field exact v2 research mapping; other recognized classes retained','105 consistent linework working repairs;38 method-sensitive candidate unions withheld','Same-class unions; cross-class overlap and known-unknown/sensitive withheld from all reliable classes; no category priority','Unclassified and uncovered join original Q; original fixed village area denominator; no renormalization','0.1m² area tolerance, 1e-4 zoning grid only; original boundaries unchanged'],'original_helper_sha256':gate.sha(root/'data/code/unit25_zoning_support.py'),'raw_source_SHA_binding':binding,'canonical_B2_SHA':gate.FIXED['data/processed/taipei_dataset_b2.csv'],'original_B2_modified':False})
 print('Original audit complete',clean(read(root,'baseline_coverage_reconciliation.json')),flush=True)
 return f

if __name__=='__main__':reconstruct(ROOT)
