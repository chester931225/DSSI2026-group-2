"""Isolated, bounded candidate pilot. Never writes formal B2 or source geometry."""
from pathlib import Path
import sys,json,time,itertools,zipfile,xml.etree.ElementTree as ET
import numpy as np,pandas as pd,geopandas as gpd,shapely as sh
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
import unit53a_land_use_audit_support as a
gate=a.gate;OUT=a.OUT;TEMP=a.TEMP;save=a.save

def candidate_geometries(frame):
 raw=frame.geometry.to_numpy();valid=sh.is_valid(raw);reference=[];sensitive=[];ledger=[]
 for i,g in enumerate(raw):
  if valid[i]:reference.append(g);continue
  line=a.old.poly(sh.make_valid(g,method='linework'));structure=a.old.poly(sh.make_valid(g,method='structure'));buffer=a.old.poly(g.buffer(0))
  delta=max(line.symmetric_difference(structure).area,line.symmetric_difference(buffer).area)
  reference.append(line);union=sh.union_all([line,structure,buffer])
  if delta>1e-6:sensitive.append(union)
  ledger.append({'row':i,'raw_area_m2':g.area,'linework_area_m2':line.area,'structure_area_m2':structure.area,'buffer0_area_m2':buffer.area,'max_symmetric_difference_m2':delta,'sensitive':delta>1e-6})
 return np.array(reference,dtype=object),sh.union_all(sensitive),{'records':len(raw),'types':frame.geom_type.value_counts().to_dict(),'CRS_from_file':str(frame.crs),'bounds':frame.total_bounds.tolist(),'invalid':int((~valid).sum()),'empty':int(sh.is_empty(raw).sum()),'duplicate_geometry_records':int(pd.Series(sh.to_wkb(sh.normalize(raw))).duplicated().sum()),'repair_working_copies_only':True,'repair_ledger':ledger}

def run(root=ROOT):
 gate.authorize(root,'limited_GIS_pilot');gate.verify_sources(root);a.previous.prior.block_fitting();start=time.perf_counter()
 manifest=a.read(root,'baseline_geometry_manifest.json');geoms={k:a.geom_read(root,v) for k,v in manifest['geometries'].items()};city,Q=geoms['city'],geoms['Q']
 base=pd.read_csv(root/'data/processed/taipei_village_base.csv',dtype={'village_id':str}).sort_values('village_id').reset_index(drop=True)
 # Fixed source boundary read exactly as original contract, no repair or snapping.
 binding=gate.read(root/'data/temp/unit25_validation/input_bindings.json');hand=gate.read(root/'data/temp/unit25_validation/handoff_bindings.json');ctx=a.old.Context(root,binding,hand);ctx.root=root/TEMP/'intermediate'
 villages=ctx.bg;selection=a.read(root,'pilot_village_selection.json');ids=[v['village_id'] for v in selection['villages']];indices=np.flatnonzero(base.village_id.isin(ids));sample_union=sh.union_all(villages[indices])
 p=root/TEMP/'option_b/main_planning';main=gpd.read_file(next(x for x in p.glob('*.shp') if x.stem.endswith('面')),encoding='cp950');mg,ms,diag=candidate_geometries(main)
 controls=gate.read(p/'coordinate_controls.json');assert len(controls)>=3 and max(c['hausdorff_m'] for c in controls)<.01
 # Coordinate evidence uses three distinct polygon correspondences to the
 # separately validated detail source. It supports GradeB, not official PRJ.
 assert len({c['detail_row'] for c in controls})==3
 diag['working_CRS']={'EPSG':3826,'grade':'B','source_prj_absent':True,'basis':'Three distinct matching polygons versus original detailed layer; original detailed GradeB controls anchored to official service3826','controls':controls,'not_official_confirmation':True}
 eligible=main['使用分區'].notna() & ~main['分區代碼'].fillna('').str.contains('範圍|界線')
 G=sh.union_all(mg[eligible]);main_inside=a.old.poly(G.intersection(city));mainQ=a.old.poly(main_inside.intersection(Q))
 diag.update({'eligible_records':int(eligible.sum()),'excluded_boundary_or_no_use_records':int((~eligible).sum()),'eligible_sum_minus_union_m2':float(sh.area(mg[eligible]).sum()-G.area),'sensitive_envelope_m2':ms.area,'city_candidate_m2':main_inside.area,'Q_overlap_m2':mainQ.area,'uncovered_overlap_m2':main_inside.intersection(geoms['uncovered']).area,'R_overlap_m2':main_inside.intersection(geoms['R']).area})
 save(root,'main_plan_geometry_diagnostics.json',diag)
 cross=pd.read_csv(root/'data/processed/urban_zoning_crosswalk_v2.csv',keep_default_na=False,dtype=str);lookup={}
 for key,sub in cross.groupby(['original_zoning_code','original_zoning_name']):
  cats=set(sub.research_zoning_category);lookup[key]=next(iter(cats)) if len(cats)==1 and not cats.intersection({'unclassified','non_zoning_boundary'}) else None
 matrix=[];clip_by_cat={};sample_records=[]
 for (code,name),sub in main.loc[eligible].groupby(['分區代碼','使用分區'],dropna=False):
  cat=lookup.get((code,name));national='國家公園' in str(name);cat=None if national else cat
  status='B_conditional_exact_code_name' if cat else 'D_different_legal_regime' if national else 'C_pending_semantics'
  ix=sub.index.to_numpy();clipped=[a.old.poly(mg[i].intersection(sample_union)) for i in ix if mg[i].intersects(sample_union)]
  cg=sh.union_all(clipped)
  matrix.append({'code':str(code),'name':str(name),'records':len(sub),'proposed_category':cat,'confidence':status,'scope':'research coarse compatibility only; no legal priority/effective-year certification','sample_union_m2':cg.area,'sample_Q_overlap_m2':cg.intersection(Q).area,'formal_adoption':False})
  if cat:clip_by_cat.setdefault(cat,[]).extend(clipped)
  for i in ix:
   if mg[i].intersects(sample_union):sample_records.append({'row':int(i),'code':str(code),'name':str(name),'category':cat,'confidence':status})
 cat_union={cat:sh.union_all(gs) for cat,gs in clip_by_cat.items()};conflict=sh.union_all([g.intersection(h) for g,h in itertools.combinations(cat_union.values(),2)])
 # Any unmapped candidate also conflicts with mapped coverage; no priority.
 unknown=sh.union_all([a.old.poly(mg[i].intersection(sample_union)) for i in main.index[eligible] if lookup.get((main.at[i,'分區代碼'],main.at[i,'使用分區'])) is None or '國家公園' in str(main.at[i,'使用分區'])])
 conflict=sh.union_all([conflict,sh.union_all(list(cat_union.values())).intersection(unknown),ms])
 gains={k:a.old.poly(g.intersection(geoms['uncovered']).difference(conflict)) for k,g in cat_union.items()};gain_union=sh.union_all(list(gains.values()))
 # Park source has no PRJ; publisher XML explicitly EPSG3826.
 pp=root/TEMP/'option_b/national_park';meta=ET.parse(pp/'park_range/Metadata.xml');text=' '.join(e.text or '' for e in meta.iter());assert 'EPSG:3826' in text
 park=gpd.read_file(next((pp/'park_range').glob('*.shp')),encoding='cp950');zones=gpd.read_file(next((pp/'park_zones').glob('*.shp')),encoding='cp950');assert park.is_valid.all() and zones.is_valid.all()
 P=sh.union_all(park.geometry.to_numpy());Z=sh.union_all(zones.geometry.to_numpy());parkQ=a.old.poly(P.intersection(Q));potential_union=sh.union_all([mainQ,parkQ])
 park_details=[]
 for zone,sub in zones.groupby('zone'):
  z=sh.union_all(sub.geometry.to_numpy());park_details.append({'zone':zone,'records':len(sub),'city_m2':z.intersection(city).area,'Q_m2':z.intersection(Q).area,'compatible_original_five':False,'evidence_tier':2})
 save(root,'national_park_geometry_diagnostics.json',{'range_records':len(park),'zone_records':len(zones),'source_CRS':None,'working_CRS':3826,'CRS_evidence':'Publisher range Metadata.xml EPSG:3826/TWD97/121; zones identical range extent and union','range_bounds':P.bounds,'range_valid':P.is_valid,'zones_valid':bool(zones.is_valid.all()),'empty':int(park.is_empty.sum()+zones.is_empty.sum()),'duplicates':int(zones.geometry.to_wkb().duplicated().sum()),'zone_sum_minus_union_m2':zones.area.sum()-Z.area,'range_zone_symdiff_m2':P.symmetric_difference(Z).area,'city_m2':P.intersection(city).area,'Q_m2':parkQ.area,'uncovered_m2':P.intersection(geoms['uncovered']).area,'main_Q_overlap_m2':parkQ.intersection(mainQ).area,'zones':park_details,'approval_date':'2022-02-16','announcement_date':'2022-04-08','legal_effective_date':'not independently certified','reference':'Fourth comprehensive review; separate nationalpark regime','verified_original_variable_improvement_m2':0})
 f=pd.read_csv(root/OUT/'village_uncertainty_audit.csv',dtype={'village_id':str});result=f[['village_id','district_name','standard_village_name','primary_label','comparison_label','fixed_village_area_m2','identified_zoning_area_m2','uncertain_union_area_m2']].copy();result['detailed_pilot']=result.village_id.isin(ids)
 # Per-village candidate coverage is simple geographic coverage, not semantic
 # classification outside the selected36. All untested semantic gains zero.
 for name,g in [('main_Q',mainQ),('park_Q',parkQ),('potential_union_Q',potential_union),('conditional_verified_gain',gain_union)]:result[name+'_m2']=[x.intersection(g).area for x in villages]
 for cat,g in gains.items():result['gain_'+cat+'_m2']=[x.intersection(g).area if i in indices else 0 for i,x in enumerate(villages)]
 result.loc[~result.detailed_pilot,'conditional_verified_gain_m2']=0
 result['candidate_R_m2']=result.identified_zoning_area_m2+result.conditional_verified_gain_m2;result['candidate_Q_m2']=result.uncertain_union_area_m2-result.conditional_verified_gain_m2
 assert (result.candidate_Q_m2>=-.1).all()
 result.to_csv(root/OUT/'limited_pilot_village_results.csv',index=False,lineterminator='\n')
 save(root,'main_detailed_compatibility_matrix.json',{'rules':'Exact original(code,name) unanimous category; nationalpark excluded; sensitive/unknown/cross-category overlap withheld; original detail reliable never overridden','matrix':matrix,'sample_records':sample_records,'review_status':'candidate only','sample_n':len(ids),'classified_full_city':False})
 save(root,'candidate_pilot_geometry_manifest.json',{k:a.geom_save(root,'pilot_'+k,g) for k,g in {'main_Q':mainQ,'park_Q':parkQ,'potential_union_Q':potential_union,'conditional_gain':gain_union,**{'gain_'+c:g for c,g in gains.items()}}.items()})
 save(root,'option_b_improvement_evidence.json',{'sample_n':len(ids),'sampling':'purposive; no extrapolation','Tier1_conditional_verified_pilot_m2':gain_union.area,'Tier1_limit':'Conditional original coarse research mapping, source timing/GradeB persist; no formal adoption','Tier2_main_geometric_m2':mainQ.area,'Tier2_park_geometric_m2':parkQ.area,'Tier2_union_geometric_m2':potential_union.area,'Tier2_intersection_m2':mainQ.intersection(parkQ).area,'remaining_original_Q_after_conditional_pilot_m2':Q.area-gain_union.area,'dictionary_verified_gain_m2':0,'park_compatible_gain_m2':0,'formal_B2_changed':False,'runtime_seconds':time.perf_counter()-start,'workload':'Main3840;park1+27;onecitycoverage each;semantic<=36;noformaldata','unverified_city_semantic_gain':None})
 print('Candidate pilot complete',a.read(root,'option_b_improvement_evidence.json'),flush=True)
if __name__=='__main__':run()
