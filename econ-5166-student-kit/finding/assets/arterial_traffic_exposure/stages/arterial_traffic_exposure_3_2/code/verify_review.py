"""Final saved-notebook, report, source and protection checks; no research producer."""
from common import *
from verify_core import records,close
import ast,base64,re

def main():
 assert not (D/'independent_verification.json').exists()
 core=read(D/'evidence/independent_core_verification.json');scope=read(D/'evidence/independent_final_scope_audit.json')
 assert core['status']==scope['status']=='PASS' and scope['original_core_evidence_sha256']==sha(D/'evidence/independent_core_verification.json')
 pins=read(D/'source_input_pins.json')['files']+read(D/'source_input_pins_exact_AM_addendum.json')['files'];assert len(pins)==52
 for r in pins:assert sha(K/r['path'])==r['sha256'] and (K/r['path']).stat().st_size==r['bytes']
 baseline=read(D/'protection_baseline.json')
 for path,h in baseline['files'].items():assert sha(K/path)==h
 for path,h in baseline['Git_metadata'].items():assert sha(R/'.git'/path)==h
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only') and not git('ls-files','--unmerged')
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main'
 assert not (F/'arterial_traffic_exposure/stages/arterial_traffic_exposure_3_2').exists()
 report=(D/'ATER_3_2_Completion_Report.md').read_text(encoding='utf-8')
 for title in ['Table A','Table B','Table C','Table D','Table E','Table F','Table G']:assert title in report
 for token in ['15,014','19,931','6,608','7,406','114／82／114／112／111／11／32','131.70','85.37','P21 STOP']:assert token in report
 from urllib.parse import unquote
 for name in ['ATER_3_2_Completion_Report.md','README.md']:
  for href in re.findall(r'\]\(([^)]+)\)',(D/name).read_text(encoding='utf-8')):
   if href=='independent_verification.json':continue
   assert (D/unquote(href)).exists(),('Broken review link',name,href)
 m=load_master();assert len(m)==456 and m.village_id.is_unique and m.updated_114_flag.sum()==114 and m.new_10_flag.sum()==10
 assert m.original_base6_positive_flag.sum()==218 and m.positive_geometry_flag.sum()==119
 assert m.exact_AM_07_09_accidents.sum()==6608 and m.T1.sum()==7406
 for suffix,n in [('original_104',104),('updated_114',114),('new_10',10),('non_candidate_342',342)]:
  subset=pd.read_csv(D/('village_master_'+suffix+'.csv'),dtype={'village_id':str});assert len(subset)==n and set(subset.village_id)<=set(m.village_id)
  for col in ['observed_accident_count','raw_residual','observed_to_fitted_ratio','exact_AM_07_09_accidents']:
   assert np.allclose(subset.set_index('village_id')[col],m.set_index('village_id')[col].reindex(subset.village_id),atol=1e-9)
 comp=pd.read_csv(D/'traffic_accident_comparability_registry.csv');assert not comp.accident_rate_qualified.any() and comp.exact_clock_window_accident_aggregate_available.all()
 assert all('specified' in x or 'full-year' in x for x in comp.accident_time)
 semantic=pd.read_csv(D/'native_proxy_semantic_use_registry.csv');assert len(semantic)==4 and not semantic.unadjusted_claim_permitted.any()
 oldC=read(C/'output_manifest.json')
 for row in oldC['files']:assert sha(C/row['relative_path'])==row['sha256']
 review=read(D/'review_input_pins.json')
 for p in review['files']:assert sha(D/p['path'])==p['sha256'] and (D/p['path']).stat().st_size==p['bytes']
 notebook=read(D/'ATER3_2_Review.ipynb');code=[c for c in notebook['cells'] if c['cell_type']=='code'];assert len(code)==8
 images=[]
 for c in code:
  assert c.get('execution_count') is not None
  for output in c.get('outputs',[]):
   assert output['output_type']!='error'
   if 'image/png' in output.get('data',{}):images.append(base64.b64decode(output['data']['image/png']))
 figs=records(D/'figure_registry.csv');assert len(figs)==13
 assert len(images)==13 and {hashlib.sha256(b).hexdigest() for b in images}=={sha(D/r['figure']) for r in figs}
 for row in figs:assert 'OpenStreetMap' in row['attribution'] and 'ODbL' in row['attribution']
 assert notebook['cells'][0]['source'] and 'Background' in ''.join(notebook['cells'][0]['source'])
 for p in (D/'code').glob('*.py'):
  tree=ast.parse(p.read_text(encoding='utf-8'))
  for node in ast.walk(tree):
   if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute):assert node.func.attr not in ['fit','fit_regularized','bootstrap','minimize','ols','poisson']
 assert read(D/'evidence/notebook_execution.json')['saved_output_only'] is True
 save(D/'independent_verification.json',{'created':now(),'status':'PASS','core_evidence':'evidence/independent_core_verification.json','core_sha256':sha(D/'evidence/independent_core_verification.json'),
   'post_AM_evidence':'evidence/independent_final_scope_audit.json','post_AM_sha256':sha(D/'evidence/independent_final_scope_audit.json'),
   'source_pins_unchanged':52,'original_research_sealed_members_checked':405,'existing_formal_and_control_files_unchanged':len(baseline['files']),
   'Git_metadata_unchanged':len(baseline['Git_metadata']),'fixed_village_master':456,'original104_new10_updated114_non342':[104,10,114,342],
   'Base6_positive':218,'positive_geometry':119,'traffic_roads_pairs_km':[22,104,62.647],'ordinary_small_and_motorcycle_pairs':[100,100],
   'updated114_Q1_Q7':[114,82,114,112,111,11,32],'original104_Q1_Q7':[104,77,104,102,101,11,27],
   'accidents_injuries_valid_denominator':[44212,58663,44211],'T5_counts':[7406,20455,6659,5578,4114],
   'location_unknown':15,'TL10_valid':44197,'exact_AM_existing_A1_07_09':6608,'exact_AM_independent_village_period_checks':1368,
   'new_model_fits':0,'existing_prediction_scalar_replays':456,'independent_summary_rows':210,'independent_bin_assignments':8664,
   'original_Q6_city_scopes_lineage_pool_pairs':[40,88,8],'traffic_long_source_rows_preserved':2808,'no_accident_outcome_in_traffic_long':True,
   'Notebook_clean_kernel':'Original dssi-urban-crash','Notebook_code_cells':8,'Notebook_embedded_matching_PNGs':13,'offline_figures':13,
   'formal_archive_copy_created':False,'Git_writes':0,'branch':'main','HEAD':HEAD,'tracked_and_staged_diff_empty':True,
   'final_cases_selected':False,'new_accident_road_matching':False,'new_tests_or_inference':False,'progress':87,'P21':'STOP',
   'limits':['Village-level background not segment accident counts','Same clock window not same date/exposure','No vehicle aggregate qualification in selected sources','Shared sources not independence','No complete flow/AADT/VKT/annual exposure/accident rate','Technical verification not research acceptance']})
 print('Final independent verification PASS; Notebook8cells/13images;52sources/522controls preserved')

if __name__=='__main__':main()
