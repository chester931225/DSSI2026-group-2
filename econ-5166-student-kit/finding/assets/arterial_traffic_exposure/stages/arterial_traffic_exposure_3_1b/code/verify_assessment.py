"""Independent readback: standard-library statistics, inherited evidence and protection."""
from common import *
import statistics,bisect,collections,itertools,ast,re
from urllib.parse import unquote

def near(a,b):
 a,b=num(a),num(b)
 assert (math.isnan(a) and math.isnan(b)) or math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)
def quantile(v,p):
 s=sorted(v);h=(len(s)-1)*p;i=int(h);return s[i]+(s[min(i+1,len(s)-1)]-s[i])*(h-i)
def main():
 assert not (O/'independent_verification.json').exists()
 checks={};pins=load(O/'source_input_pins.json')['files']
 for p in pins:assert sha(K/p['relative_path'])==p['sha256'] and (K/p['relative_path']).stat().st_size==p['bytes']
 checks['frozen_input_SHA_matches']=len(pins)
 # Independently bind the exact accepted numeric columns to their original sources.
 env=localrows(O/'environment_whitelist_456.csv');by={r['village_id']:r for r in env};master={r['village_id']:r for r in source(P/'village_traffic_eligibility_456.csv')}
 assert len(env)==len(by)==456 and set(by)==set(master)
 b1={r['village_id']:r for r in source(K/'data/processed/taipei_dataset_b1_pooled.csv')};b3={r['village_id']:r for r in source(K/'data/processed/taipei_dataset_b3.csv')};tp={r['village_id']:r for r in source(K/'data/processed/chapter6_association/taipei_topology_supplementary_layer.csv')}
 groups={'ALL456':env,'ORIGINAL104':[r for r in env if yes(r['original_104'])],'REMAINING352':[r for r in env if not yes(r['original_104'])]};assert [len(x) for x in groups.values()]==[456,104,352]
 mapping={'RD':(b3,'osm_road_density'),'MR':(b3,'osm_major_road_ratio'),'JF':(tp,'osm_junction_nodes_per_road_km'),'population_density':(b1,'population_density'),'elderly_ratio':(b1,'elderly_ratio'),'area_km2':(b3,'fixed_village_area_km2'),'road_length_km':(b3,'osm_road_length_km'),'major_road_length_km':(b3,'osm_major_road_length_km'),'compatible_road_length_km':(tp,'compatible_road_length_km'),'ordinary_junction_nodes':(tp,'J_VB1')}
 for r in env:
  for f,(dd,col) in mapping.items():near(r[f],dd[r['village_id']][col])
  assert all(r[q]==master[r['village_id']][q] for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7'])
  assert yes(r['original_104'])==yes(master[r['village_id']]['original_104'])
 assert [sum(yes(r[q]) for r in groups['ORIGINAL104']) for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']]==[104,77,104,102,101,11,27]
 assert sum(yes(r['original_Base6_positive']) for r in env)==218
 checks['original_456_104_352_218_and_all_Q_unchanged']=True;checks['original_environment_cells_verified']=4560
 stats=localrows(O/'village_environment_distribution_comparison.csv');statindex={(r['feature'],r['group']):r for r in stats};assert len(stats)==30
 sindex={}
 for f in FEATURES:
  for group,rr in groups.items():
   v=[num(r[f]) for r in rr if math.isfinite(num(r[f]))];s=statindex[f,group];assert int(s['N'])==len(v) and int(s['missing'])==len(rr)-len(v)
   expected={'Mean':statistics.mean(v),'Median':statistics.median(v),'SD':statistics.stdev(v),'Min':min(v),'Max':max(v),**{'P'+str(p):quantile(v,p/100) for p in [10,25,75,90]}}
   for k,x in expected.items():near(s[k],x)
   sindex[f,group]=expected
 for r in localrows(O/'village_environment_SMD.csv'):
  a,b=sindex[r['feature'],r['first_group']],sindex[r['feature'],r['second_group']];den=math.sqrt((a['SD']**2+b['SD']**2)/2);near(r['SMD'],(a['Mean']-b['Mean'])/den if den else math.nan)
 qq=localrows(O/'village_environment_quantile_coverage.csv');binrows=localrows(O/'village_environment_bin_assignments.csv');binindex={(r['village_id'],r['feature']):r for r in binrows};assert len(binrows)==4560
 cuts=load(O/'full456_quantile_cutpoints.json')['cuts'];gaps=localrows(O/'environmental_coverage_gap_registry.csv')
 for f in FEATURES:
  v=[num(r[f]) for r in env if math.isfinite(num(r[f]))];cc=[quantile(v,p) for p in [.2,.4,.6,.8]]
  for a,b in zip(cc,cuts[f]):near(a,b)
  counts=collections.Counter();cn=collections.Counter()
  for r in env:
   x=num(r[f]);i=sum(x>cut for cut in cc)+1;assert str(i)==binindex[r['village_id'],f]['common_full456_bin'];counts[i]+=1;cn[i]+=yes(r['original_104'])
  for r in [x for x in qq if x['feature']==f]:
   if r['row_kind']=='QUINTILE':
    i=int(r['bin']);assert int(r['all456_n'])==counts[i] and int(r['candidate104_n'])==cn[i];near(r['relative_representation_vs104of456'],(cn[i]/counts[i])/(104/456) if counts[i] else math.nan)
   else:
    vv=[x for x in env if num(x[f])==0] if r['row_kind']=='ZERO_MASS' else [x for x in env if not math.isfinite(num(x[f]))]
    assert len(vv)==int(r['all456_n']) and sum(yes(x['original_104']) for x in vv)==int(r['candidate104_n'])
  ga=next(r for r in gaps if r['feature']==f);lo=min(num(r[f]) for r in groups['ORIGINAL104']);hi=max(num(r[f]) for r in groups['ORIGINAL104']);assert set(arr(ga['below_candidate_range_ids']))=={r['village_id'] for r in env if num(r[f])<lo};assert set(arr(ga['above_candidate_range_ids']))=={r['village_id'] for r in env if num(r[f])>hi}
 assert all(int(r['candidate104_n'])>0 for r in qq if r['row_kind']=='QUINTILE' and int(r['all456_n'])>0)
 checks['independent_standard_library_statistics_and_tied_quantiles']='PASS:30 summaries,30 SMDs,70 coverage rows,4560 assignments,10 range gaps'
 ds=localrows(O/'district_coverage_audit.csv');assert len(ds)==12
 for d in ds:
  rr=[r for r in env if r['district_name']==d['district_name']];cc=[r for r in rr if yes(r['original_104'])];assert len(rr)==int(d['all_villages']) and len(cc)==int(d['candidate_villages']);near(d['candidate_effective_length_sum_m'],math.fsum(num(r['updated_positive_geometry_m']) for r in cc))
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:assert sum(yes(r[q]) for r in cc)==int(d[q+'_candidate104'])
 checks['district_counts_lengths_and_qualifications']=12
 # Independent evidence lookup without producer helpers: preserve original source scopes.
 long=source(P/'village_segment_traffic_activity_long.csv');scopes=source(P/'evidence/compatible_peer_comparison_scopes.csv');bad={r['canonical_source_id'] for r in source(P/'noninteger_native_source_review.csv')};assert len(bad)==2
 def cx(r):return tuple(r[k] for k in ['version','calendar_year','metric','window','road_family','direction','endpoint_date_regime'])
 index=collections.defaultdict(dict)
 for r in long:
  if num(r['effective_length_m'])>0:index[r['village_id'],cx(r)][r['observation_id']]=r
 audit=localrows(O/'q6_comparable_peer_audit.csv');assert len(audit)==len(scopes)==40
 pairset=set();logical=set();sourcepairs=set()
 def e(rr,key):
  if key=='source':return {r[k] for r in rr for k in ['upstream_source_id','downstream_source_id']}
  if key=='pair':return {r['logical_pair_id'] for r in rr}
  return {v for r in rr for v in arr(r['endpoint_identity' if key=='endpoint' else 'original_directed_edge_ids'])}
 for a in audit:
  s=scopes[int(a['original_scope_index'])];context=tuple(arr(s['comparison_scope']));assert (s['village_a'],s['village_b'])==(a['village_a'],a['village_b'])
  aa=list(index[a['village_a'],context].values());bb=list(index[a['village_b'],context].values());assert aa and bb
  for key in ['source','endpoint','edge','pair']:assert not e(aa,key)&e(bb,key)
  assert not (e(aa,'source')|e(bb,'source'))&bad
  ar=next(r for r in aa if r['observation_id']==a['a_observation_id']);br=next(r for r in bb if r['observation_id']==a['b_observation_id']);assert arr(a['a_source_ids'])==[ar['upstream_source_id'],ar['downstream_source_id']] and arr(a['b_source_ids'])==[br['upstream_source_id'],br['downstream_source_id']]
  pairset.add(tuple(sorted([a['village_a'],a['village_b']])));logical.add(a['logical_comparator_pair_id']);sourcepairs|={ar['logical_pair_id'],br['logical_pair_id']};assert not yes(a['statistical_independence_claim'])
 assert len(pairset)==9 and sum(yes(by[a]['original_104']) and yes(by[b]['original_104']) for a,b in pairset)==8 and len(logical)==6 and len(sourcepairs)==12
 assert {v for ab in pairset for v in ab}=={v for v,r in master.items() if yes(r['Q6'])}
 reps=localrows(O/'q6_versioned_lineage_representations.csv');assert len(reps)==88 and collections.Counter(r['version'] for r in reps)=={'Base6':8,'Expanded8':40,'Urban_surface_candidate':40}
 for r in reps:
  context=(r['version'],r['calendar_year'],r['vehicle'],r['window'],r['road_family'],r['direction'],r['endpoint_dates'])
  assert r['a_existing_observation_id'] in index[r['village_a'],context] and r['b_existing_observation_id'] in index[r['village_b'],context]
 for r in localrows(O/'q6_peer_environment_similarity.csv'):
  x,y=num(by[r['village_a']][r['feature']]),num(by[r['village_b']][r['feature']]);near(r['standardized_absolute_difference'],abs(x-y)/sindex[r['feature'],'ALL456']['SD'])
 checks['Q6']='12 villages;11 original104;9 unique village pairs;8 both original104;6 logical comparisons;12 source directed pairs;40 original scopes;88 inherited version representations;all survive bad-source exclusion'
 # Exact catalogue identity and bounded cost, not estimates of future success.
 cat={(r['site_proxy'],r['calendar_year']) for r in source(A1/'catalogue_record_site_crosswalk.csv')};ledger={(r['site_proxy'],r['calendar_year']) for r in localrows(O/'prior_station_year_detail_review_ledger.csv')};assert len(ledger)==167
 opts=localrows(O/'targeted_reinforcement_options.csv');bs=set()
 for r in opts:
  keys={tuple(x) for x in arr(r['proposed_site_years'])};assert keys<=cat and not yes(r['execute_now']) and not r['guaranteed_qualified_gain']
  if r['unique_site_year_cost']:assert int(r['unique_site_year_cost'])==len(keys)
  if r['option_id'] in ['B1','B2']:bs|=keys
  if r['never_detailed_station_years']:assert int(r['never_detailed_station_years'])==len(keys-ledger)
 assert len(bs)==6 and not bs&ledger
 for r in localrows(O/'existing_qualified_corridor_missing_year_metadata.csv'):
  keys=[tuple(x) for x in arr(r['future_review_site_year_keys'])];assert yes(r['both_same_proxy_records_available'])==all(k in cat for k in keys)
 modes=source(C/'restriction_and_mode_validation.csv');dn=[r for r in modes if '敦化北路' in r['original_path_id'] and r['metric']==SMALL];assert len(dn)==128 and not any(yes(r['prohibited']) or yes(r['uncertain']) for r in dn)
 checks['metadata_only_options']='All proposed site-years exist; B1+B2=6 unique never-detailed site-years;0 executed;missing-year exact identities absent; Dunhua draft mode explanation corrected from saved evidence'
 # Old expected identities, not current-as-expected replacement.
 protection=load(O/'protection_baseline.json')
 for path,expected in protection['files'].items():assert sha(R/path)==expected,path
 for r in protection['original_3_1_manifest']:assert sha(P/r['relative_path'])==r['sha256']
 for r in protection['new_archive_manifest']:assert sha(R/r['archive_relative_path'])==r['local_archive_sha256']
 checks['old_3_1_files_preserved']=len(protection['original_3_1_manifest']);checks['formal_archive_members_preserved']=len(protection['new_archive_manifest']);checks['controls_and_old_manifests_preserved']=len(protection['files'])
 assert git('rev-parse','HEAD').decode().strip()==HEAD and git('branch','--show-current').decode().strip()=='main'
 assert not git('diff','--name-only') and not git('diff','--cached','--name-only') and not git('ls-files','--unmerged')
 checks['git_end']={'HEAD':HEAD,'branch':'main','tracked_diff_empty':True,'staged_diff_empty':True,'conflicts':0,'remote_status':'Confirmed at start only; no fetch/pull or Git mutation'}
 from PIL import Image
 for r in localrows(O/'figure_registry.csv'):
  with Image.open(O/r['relative_path']) as im:im.verify()
 nb=load(O/'ATER3_1B_Review.ipynb');code=[c for c in nb['cells'] if c['cell_type']=='code'];assert all(c['execution_count'] is not None for c in code);assert not any(x.get('output_type')=='error' for c in code for x in c['outputs'])
 checks['figures_valid']=7;checks['notebook_executed_cells']=len(code)
 for pp in (O/'code').glob('*.py'):ast.parse(pp.read_text(encoding='utf-8'))
 for pp in O.glob('*.md'):
  for target in re.findall(r'\]\(([^)]+)\)',pp.read_text(encoding='utf-8')):
   if target.startswith(('https:','http:','#')):continue
   target=unquote(target.split('#')[0].strip('<>'))
   if target in ['independent_verification.json','output_manifest.json']:continue
   assert (pp.parent/target).exists(),(pp.name,target)
 checks['documentation_links_and_python_static_parse']='PASS'
 save('independent_verification.json',{'created':NOW,'status':'PASS','checks':checks,'limits':'Technical evidence and finite arithmetic only; no new road/flow qualification, field truth, inferential validity, student acceptance or final cases','new_XLSX_reads':0,'new_path_searches':0,'new_GIS_overlays':0,'Outcome_prediction_residual_reads':0,'original_Q_changed':False,'progress':87,'P21':'STOP'})
 print(json.dumps({'status':'PASS','checks':checks},ensure_ascii=False))
if __name__=='__main__':main()
