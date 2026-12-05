"""Freeze ATER-3.1 before new qualifications. Local inputs only, no Git mutation."""
import csv,hashlib,json,subprocess
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

OUT=Path(__file__).resolve().parents[1];ROOT=OUT.parents[2];REPO=ROOT.parent
C=ROOT/'data/temp/arterial_traffic_exposure_2c';A=ROOT/'data/temp/arterial_traffic_exposure_2';B=ROOT/'data/temp/arterial_traffic_exposure_2b'
ACQ=ROOT/'data/temp/traffic_volume_survey_feasibility'
NOW=datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
BASE=['motorway','motorway_link','trunk','trunk_link','primary','primary_link'];EXP=BASE+['secondary','secondary_link']
VERS=['Base6','Expanded8','Urban_surface_candidate'];SMALL='NATIVE_GENERAL_THROUGH_SMALL';MOTO='NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def save(n,v):
 p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def rows(p,cols=None):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f)
  if cols:assert set(cols)<=set(reader.fieldnames),str(p)
  return [{k:r[k] for k in cols} if cols else r for r in reader]
def table(n,rr,fields=None):
 p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True);fields=fields or list(dict.fromkeys(k for r in rr for k in r))
 with p.open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for r in rr:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict,set,tuple)) else v for k,v in r.items()})
def git(*args):return subprocess.run(['git','--no-optional-locks','-c','core.quotepath=false',*args],cwd=REPO,capture_output=True,check=True).stdout
def main():
 assert not (OUT/'ATER_3_1_Eligibility_Protocol.json').exists(),'Frozen protocol exists; do not overwrite'
 head=git('rev-parse','HEAD').decode().strip();assert head=='5d2e331bcd24c143f405aa98cdb4982062a93c70'
 assert git('branch','--show-current').decode().strip()=='main'
 assert not git('diff','--name-status').strip() and not git('diff','--cached','--name-status').strip() and not git('ls-files','--unmerged').strip()
 # Remote branch was independently queried read-only before this freeze; no fetch/pull.
 protocol={'task':'ATER-3.1','created':NOW,'outcome_blind':True,'frozen_before_new_qualification':True,
  'units':['native SHA/sheet/approach/vehicle/window','existing versioned directed source pair','original directed edge','village×segment×direction×year×vehicle×window','fixed456 villages','unordered village pairs'],
  'versions':{'Base6':BASE,'Expanded8':EXP,'Urban_surface_candidate':['primary','secondary:surface_only; final denominator remains NA']},
  'years':[2024,2025],'metrics':[SMALL,MOTO],'windows':{'AM':[420,540],'PM':[1020,1140]},
  'native_gate':'Eight distinct consecutive15-minute cells, numeric nonnegative original values under exact general-lane straight vehicle header; blank/error remainsNA; literal0 retained; no imputation or PCU conversion.',
  'source_ID':'SHA256|sheet|approach|start_minutes|metric, with prior ID aliases; conflicting definitions/values retained unresolved, never first record.',
  'proxy':'(Qup+Qdown)/2; downstream-upstream; absolute difference; relative absolute difference divided by mean only when mean>0.',
  'dates':'Preserve both endpoint date sets and calendar weekdays, original weekday conflicts. Same labels do not prove synchronous observation; different dates remain explicitly different-date proxies.',
  'supplement':{'corridors':{'承德路':['EI018','EI001','EI065'],'忠孝東路':['EI031','EI032','EI033'],'重慶北路':['EI061','EI017','EI060']},'station_year_cap':18,'years':[2024,2025],'vehicle':MOTO,'reuse':'Existing SHA-bound extracted workbook/qualification first; original XLSX re-read only within these18 years. New mode/turn/node checks on existing accepted ATER2 path only; no new routing/edges/stations.'},
  'geometry_gate':'Carry original accepted99 logical source pairs and versioned segment geometries. No geometry union expansion. Reconstruct only their exact saved original edges, not new paths. Missing/contradictory edge or mode evidence yieldsNA.',
  'direction':'Use existing source approach pair and same road family. Diagnostic bearing in eight fixed45-degree sectors from retained path endpoints; only same corridor and sector can be combined. No cross-corridor single score.',
  'cross_year':'Same vehicle, same AM/PM, same logical directed source-pair identity and source-direction meaning, common accepted original directed edges; dates known and retained. Distinguish ANY_NATIVE both-years (possibly different vehicles), same-vehicle both-years and same-vehicle/same-window/common-edge counts.',
  'AM_PM':'Same logical pair/year/vehicle/direction/common edges; strict comparison requires each endpoint date unchanged between AM and PM. Other date patterns saved as partial, never same-day claims.',
  'vehicle_comparison':'Same logical pair/year/window/direction and both endpoints same workbook/date/approach, general straight action scope, common permitted original directed edges. Not all-vehicle shares or identical full cutlines.',
  'village_long':'Each existing accepted segment observation linked to original village length entries; source-level long table preserves all accepted provenance. Edge-by-village lengths computed only for accepted original edges using fixed boundary.',
  'aggregation':'Within village/version/year/vehicle/window/road-family/direction-sector/exact ordered endpoint-date-set combination. Deduplicate canonical directed edge IDs. Multiple distinct endpoint proxy pairs on the same edge => whole stratumNA even if numeric values happen to coincide. Repeated exact same source pair can be collapsed with all lineage retained. Geometrically coincident distinct edges =>NA for weighting rather than double length. Opposite directions stay separate; no forced village-wide scalar.',
  'coverage':'Original exact shared-boundary effective vs inclusive policy; count separately original directed-edge sum and nonduplicated line-geometry union. Keep PBF/SHP measurement difference, ratios>1 as diagnostics, denominator0=>NA. Urban final denominatorNA, do not substitute surface-core denominator.',
  'numerical_geometry_policy':'EPSG3826, no snap/repair/buffer or precision grid. Positive line lengths retained. Arithmetic overlap tolerance1e-7m is numerical diagnostic, never a case inclusion cutoff.',
  'sensitivity':[{'threshold_m':10,'operator':'>'},{'threshold_m':50,'operator':'>='},{'threshold_m':100,'operator':'>='},{'threshold_m':200,'operator':'>='}],
  'pair_dependency':'All456 unordered pairs overall: D if either lacks identifiable eligible sources, C if common logical directed pair/original directed edge/station+approach endpoint/canonical native ID, B if shared corridor without these, A otherwise. Workbook/date/window/physical geometry sharing separately recorded, A is not independence. Scoped compatible comparisons restrict same version/year/metric/window/corridor/direction/date regime.',
  'eligibility_types':{'Q1':'At least one positive-effective native stratum; >10m warning reported separately.',
   'Q2':'At least one common-edge same-vehicle/same-window/same-direction logical pair in both years with known dates.',
   'Q3':'At least one same-year same-vehicle/direction AM-PM common-edge pair with unchanged endpoint dates.',
   'Q4':'At least one same-year/window/direction comparable two-vehicle common-edge pair as defined above.',
   'Q5':'Shares eligible directed segment/source with another village; not independent flows.',
   'Q6':'Has at least one other village with compatible same corridor/direction/year/vehicle/window/exact endpoint-date regime and no direct shared endpoint/count/edge/pair. Shared-name-only allowed with flag. Not statistical independence.',
   'Q7':'Original candidate or qualified partial native evidence lacking at least one Q2/Q3/Q4 specific comparison, or unresolved source/geometry evidence. Overlaps allowed; no ranking.'},
  'NA_policy':'No source/denominator/ambiguous aggregation =>blank NA with reason;0 only explicit native count or observed eligibility/geometry count, not no traffic.',
  'baseline_immutable':{'villages':456,'Base6_positive':218,'original_nonmicro':104,'original_positive':108,'corridors':20,'logical_pairs':99,'path_union_km':56.949,'reported_dual_year':65,'small_pairs':95,'motorcycle_pairs':83},
  'stop':'Complete bounded18 station-year supplement, qualification and documentation only. No new roads/cases, outcomes/residuals/models/MC, downloads, ATER3.2, official progress/PROJECT/AGENTS/ignore edits or Git writes. Only proposed incremental archive list; no new official copies.',
  'formal_progress':87,'P21':'STOP'}
 save('ATER_3_1_Eligibility_Protocol.json',protocol)
 # Pin every explicitly used source before processing; no first glob or mtime selection.
 files=[]
 cfiles='cumulative_village_case_readiness.csv cumulative_arterial_segment_registry.csv cumulative_segment_village_lengths.csv directional_vehicle_proxy_qualification.csv segment_reconstruction_feasibility.csv cumulative_proxy_observations.csv central_proxy_observation_comparisons.csv shared_corridor_dependency_registry.csv road_definition_sensitivity_comparison.csv village_length_diagnostic_sensitivity.csv unresolved_issue_registry.csv central_urban_coverage_registry.csv core_area_coverage_before_after.csv central_urban_definition_protocol.json central_common_core_original_edges.csv cumulative_proxy_paths.gpkg output_manifest.json expansion_before_after_comparison.csv report_table_B.csv evidence/pbf/local_original_ways.jsonl evidence/pbf/local_original_nodes.json evidence/pbf/local_restriction_relations.json ater2c_restrictions.py'
 files += [(C/n,'ATER2C','Existing traffic-only metadata, qualified source strata, exact geometry/mode evidence') for n in cfiles.split()]
 files += [(A/n,'ATER2','Existing original12 qualified paths and selected9 station metadata') for n in 'directional_traffic_qualification.csv arterial_segment_registry.csv segment_original_directed_edges.csv corridor_pilot_selection.csv output_manifest.json'.split()]
 files += [(B/n,'ATER2B','Previous traffic-only source qualification/edge provenance') for n in 'directional_vehicle_proxy_qualification.csv common_core_edge_lineage_batch_A.csv common_core_edge_lineage_batch_B.csv common_core_edge_lineage_batch_R.csv evidence/pbf/local_original_ways.jsonl output_manifest.json'.split()]
 files += [(ROOT/'data/temp/unit62b/regional_ways.jsonl','HISTORICAL_TOPOLOGY','Existing raw Way tags/coordinates for accepted path IDs only')]
 files += [(ROOT/'data/processed/taipei_village_base.csv','FIXED_GEOGRAPHY','ID/district metadata only; explicit whitelist')]
 files += [(ROOT/'data/raw'/('G97_A_CAVLGE_P.'+ext),'FIXED_GEOGRAPHY','Fixed456 original geometry components only') for ext in ['shp','shx','dbf','prj','cpg']]
 for year in [2024,2025]:
  for codes in protocol['supplement']['corridors'].values():
   for code in codes:
    files.append((A/f'evidence/workbooks/{year-1911}_{code}.json','ATER2_PARSE','Reused full original OOXML parse for bounded supplement; only general through motorcycle cells used'))
    files.append((ACQ/f'{year-1911}/intersections/stations/{code}/{code}.xlsx','ACQUISITION','Only bounded supplement original workbook, read-only OOXML'))
 prior={r['replay_relative_path'].removeprefix('econ-5166-student-kit/'):r for r in rows(ROOT/'data/temp/ater_2d_1b_artifact_inventory/artifact_inventory.csv')}
 pins=[]
 for p,stage,purpose in files:
  key=p.relative_to(ROOT).as_posix();digest=sha(p)
  if key in prior:assert digest==prior[key]['sha256'],'Original source identity changed: '+key
  cols=[]
  if p.suffix=='.csv':
   with p.open(encoding='utf-8-sig',newline='') as f:cols=next(csv.reader(f))
  pins.append({'relative_path':key,'sha256':digest,'bytes':p.stat().st_size,'used_fields':cols or ['exact tags, identifiers, source cells or geometry only as scoped in purpose'],'purpose':purpose,'stage':stage,'original_limitations':'Original finite native strata/operational geometry; no full cutline or annual exposure; no accident Outcome.'})
 save('source_input_pins.json',{'created':NOW,'protocol_sha256':sha(OUT/'ATER_3_1_Eligibility_Protocol.json'),'inputs':pins,'policy':'Expected immutable; actual never replaces expected. Supplemental18 raw workbooks are within frozen scope.'})
 save('git_preflight.json',{'head':head,'branch':'main','cached_origin_main':git('rev-parse','refs/remotes/origin/main').decode().strip(),'remote_main_observed':'5d2e331bcd24c143f405aa98cdb4982062a93c70','remote_observation_method':'Read-only git ls-remote --refs origin refs/heads/main succeeded before protocol; no fetch/pull.','approved_paths_committed':277,'working_copy_sha_matches':277,'git_blob_CRLF_to_LF_only':159,'other_git_content_differences':0,'core_autocrlf':True,'staged_before':'','tracked_diff_before':'','AGENTS_same_as_baseline':True,'normalization_limit':'Remote tree bytes for159 differ from local subset SHA only by CRLF-to-LF. This round uses unchanged pinned original local research sources; does not repair prior archive or claim a raw-blob full seal.'})
 save('protection_baseline.json',{'controls':{p.relative_to(ROOT).as_posix():sha(p) for p in [ROOT/'AGENTS.md',ROOT/'PROJECT.md',ROOT/'.gitignore',ROOT/'RESEARCH_HANDOVER.md']},'archive_subset_sha256':sha(ROOT/'finding/assets/arterial_traffic_exposure/archive_subset_manifest.json'),'expected_head':head,'protocol_sha256':sha(OUT/'ATER_3_1_Eligibility_Protocol.json')})
 save('processing_attempt_log.json',[])
 print(json.dumps({'protocol':'FROZEN','pinned_inputs':len(pins),'supplement_cap':18,'outcome_blind':True}))

if __name__=='__main__':main()
