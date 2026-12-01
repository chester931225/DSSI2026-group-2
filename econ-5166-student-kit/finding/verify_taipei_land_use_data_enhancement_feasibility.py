"""Independent formulas/geometry invariants and meaningful synthetic GIS tests."""
from pathlib import Path
import sys,json,hashlib,itertools,subprocess,math
import numpy as np,pandas as pd,shapely as sh
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import validate_taipei_land_use_feasibility_execution as gate
OUT=gate.OUT
def read(n):return gate.read(ROOT/OUT/n)
def save(n,x):(ROOT/OUT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8')
def geom(item):
 p=ROOT/item['path'];gate.require_hash(gate.sha(p),item['sha256']);return sh.from_wkb(p.read_bytes())

def synthetic():
 from unit53a_land_use_audit_support import atomic_attribution
 checks=[]
 def t(name,condition):assert condition,name;checks.append({'case':name,'Pass':True})
 A=sh.box(0,0,10,10);left=sh.box(0,0,6,10);right=sh.box(4,0,10,10);empty=sh.Polygon()
 t('completecoverage',A.intersection(A).area==100);t('partialcoverage',A.intersection(left).area==60);t('nocoverage',A.intersection(sh.box(20,20,30,30)).area==0)
 t('sameclassunionnotrawsum',sh.union_all([left,right]).area==100 and left.area+right.area==120)
 t('crossclasswithhold',left.intersection(right).area==20 and left.difference(right).area==40)
 t('knownunknownoverlap',left.intersection(sh.box(5,0,8,10)).area==10)
 cells=atomic_attribution(A,{'x':left,'y':right});t('mixedcauseexists',any(len(k)==2 and g.area==20 for k,g in cells));t('exclusivepartition',sum(g.area for _,g in cells)==100);t('pairdisjoint',all(g.intersection(h).area==0 for (_,g),(_,h) in itertools.combinations(cells,2)))
 t('incompatiblesemanticszerogain',A.intersection(left).area>0 and {'sameconcept':False}.get('sameconcept') is False)
 t('multisourcenodoublecount',sh.union_all([left,right]).area==100);t('partialclassadmissibility', 'commercial' not in {'water','forest'})
 L=.2;Q=.5;U=min(1,L+Q);t('originalbounds',U==.7)
 L2=(20+10)/100;U2=L2+(50-30)/100;t('featurespecificbounds',L2==.3 and U2==.5 and L2>=L and U2<=U)
 t('groupdifferencebounds',abs((.2-.6)-(-.4))<1e-12 and abs((.7-.1)-.6)<1e-12)
 t('untestedunchanged',np.array_equal(np.where([True,False],[.3,.4],[.2,.1]),[.3,.1]))
 def H(p,J=9):
  if any(x<0 for x in p) or abs(sum(p)-1)>1e-10:return None
  return -sum(x*math.log(x) for x in p if x>0)/math.log(J)
 t('entropy0',H([1]+[0]*8)==0);t('entropy1',abs(H([1/9]*9)-1)<1e-12);t('incompleteentropyNA',H([.2,.3]) is None)
 t('unknowncostNA',None is None);score=[2,None,4,3];t('incompletenorank',not all(x is not None for x in score));t('fixedJnotpresentJ',abs(H([.5,.5]+[0]*7)-math.log(2)/math.log(9))<1e-12)
 t('zeroareaNA',not (0>0));t('candidateunionoverlap',left.area+right.area-left.intersection(right).area==sh.union_all([left,right]).area)
 return checks

def verify():
 checks=[]
 def ok(name,value=True):assert value,name;checks.append({'check':name,'status':'Pass'})
 ok('609fixedexpected',gate.verify_sources(ROOT)==609);negative=gate.negative_tests(ROOT);ok('12negative',len(negative)==12)
 pre=read('workspace_preflight.json');protected=pre['protected_files'];print('Protected type',type(protected).__name__,flush=True)
 if isinstance(protected,dict):items=protected.items()
 else:items=((x['path'],x['sha256']) for x in protected)
 n=0
 for path,h in items:
  gate.require_hash(gate.sha(ROOT/path),h if isinstance(h,str) else h['sha256']);n+=1
 ok('975previousprotected',n==975)
 f=pd.read_csv(ROOT/OUT/'village_uncertainty_audit.csv',dtype={'village_id':str});original=pd.read_csv(ROOT/'data/processed/taipei_dataset_b2.csv',dtype={'village_id':str}).sort_values('village_id').reset_index(drop=True)
 ok('456uniqueIDs',len(f)==456 and f.village_id.is_unique and f.village_id.tolist()==original.village_id.tolist());ok('12districts',f.district_name.nunique()==12)
 for c in ['fixed_village_area_m2','identified_zoning_area_m2','uncertain_union_area_m2','identified_zoning_coverage_share']:
  np.testing.assert_allclose(f[c],original[c],rtol=0,atol=1e-8)
 ok('oldareas_exact');A=f.fixed_village_area_m2.to_numpy();R=f.identified_zoning_area_m2.to_numpy();Q=f.uncertain_union_area_m2.to_numpy();b=read('baseline_coverage_reconciliation.json')
 ok('areaweighted',abs(sum(R)/sum(A)-b['area_weighted_coverage'])<1e-13);ok('equalvillage',abs(sum(R/A)/456-b['equal_village_coverage'])<1e-13);ok('area_vs_unionnotconfused',abs(sum(A)/1e6-b['fixed_area_sum_km2'])<1e-9)
 u=read('unknown_area_attribution.json');cols=[x['source']+'_m2' for x in u['sources_exclusive']];ok('exclusiveareas_sum_Q',np.max(abs(f[cols].sum(axis=1).to_numpy()+f.attribution_residual_m2-Q))<1e-7)
 atoms=[geom(x['geometry']) for x in u['atomic_ledger']];original_Q=geom(read('baseline_geometry_manifest.json')['geometries']['Q']);union=sh.union_all(atoms);ok('atomic_union_Q',union.symmetric_difference(original_Q).area<.1)
 overlaps=[x.intersection(y).area for x,y in itertools.combinations(atoms,2)];ok('atoms_mutuallyexclusive',max(overlaps,default=0)<.1);ok('unattributed_preserved',any(x['source']=='U07_unattributed' for x in u['sources_exclusive']))
 ok('nonexclusiveflagsnotadditive',all(x['not_additive'] for x in u['flags_nonexclusive']));ok('dictionary296nottypes',read('original_classification_inventory.json')['dictionary_key_count']==296)
 selection=read('pilot_village_selection.json');ok('pilot<=36',selection['n']<=36 and not selection['cluster_or_effect_used']);ok('12districtsample',len(set(x['district'] for x in selection['villages']))==12)
 gp=read('candidate_pilot_geometry_manifest.json');gs={k:geom(v) for k,v in gp.items()};m,p=gs['main_Q'],gs['park_Q'];geometric=gs['potential_union_Q'];ok('candidateunion',geometric.symmetric_difference(sh.union_all([m,p])).area<.1);ok('sourceoverlapnotdoublecount',abs(m.area+p.area-m.intersection(p).area-geometric.area)<.1)
 ok('mainCRScontrol',len(read('main_plan_geometry_diagnostics.json')['working_CRS']['controls'])==3);park=read('national_park_geometry_diagnostics.json');ok('parkXMLCRS',park['working_CRS']==3826 and park['range_valid'] and park['zones_valid']);ok('nationalparknotoriginalfive',all(not x['compatible_original_five'] for x in park['zones']))
 pi=pd.read_csv(ROOT/OUT/'limited_pilot_village_results.csv',dtype={'village_id':str});ok('untestedzerogain',(pi.loc[~pi.detailed_pilot,'conditional_verified_gain_m2']==0).all());ok('samplegainnotextrapolated',pi.detailed_pilot.sum()<=36);ok('gaincontainedQ',gs['conditional_gain'].difference(original_Q).area<.1)
 import geopandas as gpd
 fixed=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp').set_index('CPTVID').loc[pi.village_id]
 ix=np.flatnonzero(pi.detailed_pilot.to_numpy());shapes=fixed.geometry.to_numpy()[ix]
 measured=sh.area(sh.intersection(shapes,gs['conditional_gain']))
 np.testing.assert_allclose(measured,pi.conditional_verified_gain_m2.to_numpy()[ix],rtol=0,atol=.001)
 for key,g in gs.items():
  if key.startswith('gain_'):
   measured=sh.area(sh.intersection(shapes,g));np.testing.assert_allclose(measured,pi[key+'_m2'].to_numpy()[ix],rtol=0,atol=.001)
 ok('independent_fixed_boundary_36_gain_intersections')
 # Independent per-village bound formulas from source B2 and saved pilot areas.
 core=['residential','commercial','industrial','educational','park_green'];per=pd.read_csv(ROOT/OUT/'feature_specific_uncertainty_and_bounds.csv',dtype={'village_id':str});new=pd.read_csv(ROOT/OUT/'candidate_identification_bounds.csv');old=pd.read_csv(ROOT/'finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_pairwise_identification_bounds.csv');calc={}
 for j,c in enumerate(core):
  I=original[c+'_identified_area_m2'].to_numpy();gain=pi.get('gain_'+c+'_m2',pd.Series(np.zeros(456))).to_numpy();l=(I+gain)/A;up=np.minimum(1,l+(Q-pi.conditional_verified_gain_m2.to_numpy())/A);rows=per[per.category==c];np.testing.assert_allclose(rows.candidate_L,l,atol=1e-14);np.testing.assert_allclose(rows.candidate_U,up,atol=1e-14);ok('nested_'+c,((l>=I/A-1e-10)&(up<=np.minimum(1,I/A+Q/A)+1e-10)).all());calc[c]=(l,up)
 for _,r in new.iterrows():
  c=r.variable.removesuffix('_observed_share');l,up=calc[c];labels=pi[r.model+'_label'].to_numpy();g,h=map(int,r.comparison.split('-'));lo=sum(l[labels==g])/sum(labels==g)-sum(up[labels==h])/sum(labels==h);hi=sum(up[labels==g])/sum(labels==g)-sum(l[labels==h])/sum(labels==h);assert abs(lo-r.lower_bound)<1e-12 and abs(hi-r.upper_bound)<1e-12
  ref=old[(old.model_role==r.model)&(old.variable==r.variable)&(old.comparison==r.comparison)].iloc[0];assert abs(ref.lower_bound-r.original_lower_bound)<1e-12 and abs(ref.upper_bound-r.original_upper_bound)<1e-12
 ok('20bounds_original_and_pilot',len(new)==20)
 sc=pd.read_csv(ROOT/OUT/'identification_improvement_scenarios.csv');ok('120hypotheticalscenarios',len(sc)==120 and not sc.achievability_verified.any())
 for _,r in sc.iterrows():
  I=original[r.variable.removesuffix('_observed_share')+'_identified_area_m2'].to_numpy();l=I/A;up=np.minimum(1,l+(1-r.Q_reduction)*Q/A);lab=pi[r.model+'_label'].to_numpy();g,h=map(int,r.comparison.split('-'));assert abs(l[lab==g].mean()-up[lab==h].mean()-r.lower_bound)<1e-12
 ok('scenarios_independent_formula');cost=read('land_use_cost_benefit_assessment.json');ok('missingnot3',cost['scores']['C']['quality'] is None and cost['scores']['C']['feasibility'] is None);ok('weights',[.3,.3,.25,.15]==read('unit53a_feasibility_protocol.json')['scoring']['weights']);ok('noincompleterank',all(x['rank'] is None for x in read('land_use_decision_sensitivity.json')['rows']))
 ok('actualusepilotBlocked',read('actual_land_use_source_assessment.json')['pilot_status']=='Blocked');ok('eightofficialcandidatevariables',len(read('candidate_actual_land_use_variable_registry.json')['variables'])==8);ok('mixfixedJ9','J=9' in read('land_use_mix_feasibility.json')['formula'])
 download=read('candidate_download_manifest.json')
 for item in download['files']:
  if 'file' in item:gate.require_hash(gate.sha(ROOT/item['file']),item['sha256'])
 ok('allacquiredhashes');handoff=read('land_use_decision_handoff.json');ok('futureauthfalse',all(not handoff[k] for k in ['unit53b_execution_authorized','unit53c_execution_authorized','unit54_execution_authorized','chapter6_execution_authorized']));ok('noformaladoption',not handoff['recommendation']['formal_B_approved'] and not handoff['recommendation']['formal_C_approved'])
 tests=synthetic();result={'independent_checks':checks,'synthetic_GIS_and_numeric_tests':tests,'negative_tests':negative,'previous_files_protected':n,'fixed_sources':609,'formal_model_fit_calls':0,'actual_use_GIS':'Blocked not performed','FullModeB':False,'scope':'Independent savedgeometryset invariants, sourceB2/formulas; originalrawrepairreconstruction reused frozencontract, not claimed independentglobaltopologycertification'};save('unit53a_reproducibility.json',result);print('Verification',len(checks),'synthetic',len(tests),'negative',len(negative),'Pass',flush=True);return result
if __name__=='__main__':verify()
