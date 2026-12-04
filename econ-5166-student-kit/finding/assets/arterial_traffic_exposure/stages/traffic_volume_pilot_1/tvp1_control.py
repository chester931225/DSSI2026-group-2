"""TV-P1 offline scope, immutable protocol and outcome-blind pilot selection."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import csv,json,hashlib,re,unicodedata,collections,random,sqlite3,shutil

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
SRC=ROOT/'data/temp/traffic_volume_survey_feasibility'
assert OUT==ROOT/'data/temp/traffic_volume_pilot_1'

def now(): return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def save(name,obj):
    p=OUT/name; assert p.resolve().is_relative_to(OUT)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,allow_nan=False,indent=2)+'\n',encoding='utf-8')
def read(name): return json.loads((OUT/name).read_text(encoding='utf-8'))
def csvread(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def csvout(name,rows,fields=None):
    fields=fields or list(dict.fromkeys(k for r in rows for k in r))
    p=OUT/name; assert p.resolve().is_relative_to(OUT); p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); w.writeheader()
        for r in rows: w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list,tuple)) else v for k,v in r.items()})
def norm(s): return re.sub(r'\s+','',unicodedata.normalize('NFKC',str(s)).replace('臺','台'))
def family(s): return re.sub(r'[一二三四五六七八九十百\d]+段','',norm(s))

def protocol():
    if (OUT/'pilot_protocol.json').exists(): return
    save('pilot_protocol.json',dict(id='TV-P1',version='1.0',frozen_at=now(),
      authority='Student pasted TV-P1 instruction; acquisition audit accepted; formal progress 87%; P21 STOP retained',
      scope='Offline 12 intersections / 24 station-years only; split files retained within station-year',
      no_network=True,no_accident_outcomes=True,no_models=True,no_bootstrap_MC=True,no_formal_research_writes=True,
      frame='127 common (physical station code, NFKC/whitespace/臺台 normalized full name) pairs, intersections only',
      selection=dict(seed=42,size=12,replacement=False,features='Existing acquisition metadata and existing OSM road classes only; never traffic count values or accident outcomes',
        order=['Retain the unique multi-file candidate EI089 (if frame contains it)',
          'Greedy maximum coverage of candidate district sets, then new metadata strata; seeded tie order'],
        strata=['sheet-name layout signatures','observed direction-label count bins <=3 / 4 / >=5',
          'any original Excel error / none','geometric candidate count 0 / 1 / 2-4 / >=5',
          'OSM named-road class sets (candidate only)','printed weekday conflict / none'],
        score='(new candidate districts, new strata, -already represented candidate districts); lexicographic descending; seed-42 tie rank then code/name',
        caveat='All district, highway and approach features are unverified selection proxies, not location truth'),
      geography=dict(G1='Independent 113/114 survey diagram/approach/photograph evidence agrees with a unique at-grade named-road junction complex in original OSM node-way evidence; documented visual review required',
        G2='Plausible named-road/topology candidates, but multiple complexes or missing important corroboration',
        G3='Road names or broad area only',G4='No reliable candidate or unresolved identity/grade conflict',
        coordinate_policy='Never first/nearest/centroid. Preserve all candidate nodes. A multi-node junction complex has a node-set footprint, not an invented survey point. No automatic coordinate assignment.',
        cross_year='Separate diagram + approach/full road identity review, not code/name/proximity alone',
        village_policy='All compatible covered/touched villages; no single assignment at boundaries'),
      parsing=dict(unit='One original raw-sheet count cell with header/time/approach provenance',
        raw='Preserve raw cell type, formula, cached value, blank/error and merged header source',
        standardized='Separate candidate table, no imputation, no PCU reconstruction',
        aggregation='Only documented mutually exclusive vehicle/movement/approach cells; motorcycle two-stage auxiliary counts never silently added; ambiguous definitions produce NA with reason',
        split_files='Keep file IDs; deduplicate only identical explicit observation keys/counts with documented physical approach equivalence; conflicting or unproven overlap remains unaggregated'),
      temporal=dict(T5=[['Morning',360,540],['Daytime',540,1020],['Evening Peak',1020,1140],['Evening',1140,1320],['Late Night',1320,1800]],
        T1='Explicit quarter-hour labels and all expected active count cells valid nonnegative integers, observed blank/zero distinction retained',
        T2='Some valid cells / incomplete target window',T3='Labels exist but observation or active header identity unresolved',T4='Absent data or irreconcilable temporal conflict',
        common_rule='Preserve all common valid quarter-hours and maximal contiguous windows; compare all shared peak intervals without choosing by traffic magnitude',
        no_annualization=True),
      thresholds=dict(station_pairs=12,station_years=24,xlsx_readable_station_years=24,
        high_confidence_same_site_pairs=10,reliable_raw_extraction_station_years=22,
        confirmed_aggregation_station_years=22,comparable_common_peak_pairs=10,complete_traceability=True,all_failures_recorded=True),
      final=dict(Green='All frozen engineering gates pass; human consideration only, no automatic expansion',
        Yellow='Some gates fail with identified bounded repair requiring new authorization',
        Red='Critical identity, counting or common-time issue cannot be reliably resolved from current evidence',
        stop='After TV-P1 delivery, human review; no automatic all-city pipeline or formal Finding')))

def selection():
    protocol()
    assert not (OUT/'pilot_selection_manifest.json').exists(),'Selection already frozen; do not reselect'
    stations=json.loads((SRC/'analysis/station_audit.json').read_text(encoding='utf-8'))
    geo={r['station_key']:r for r in csvread(SRC/'osm_name_match_candidates.csv')}
    village={r['village_id']:r for r in csvread(ROOT/'data/processed/taipei_village_base.csv')}
    common={y:{(r['physical_station_code'],norm(r['station_name_raw'])) for r in stations if r['category']=='intersections' and r['year']==y} for y in (113,114)}
    frame=sorted(common[113]&common[114]); assert len(frame)==127
    conn=sqlite3.connect('file:'+str((ROOT/'data/temp/unit62b/regional_pbf_roads.gpkg').resolve())+'?mode=ro',uri=True)
    classes={str(w):h for w,h in conn.execute('select way_id,highway from regional_pbf_roads')}; conn.close()
    rng=random.Random(42); ties=list(range(len(frame))); rng.shuffle(ties)
    candidates=[]
    for ix,(code,name) in enumerate(frame):
        rr=[r for r in stations if r['category']=='intersections' and (r['physical_station_code'],norm(r['station_name_raw']))==(code,name)]
        gg=[geo[r['station_key']] for r in rr]
        districts=sorted({village[v]['district_name'] for g in gg for v in json.loads(g['candidate_village_ids'])})
        cl=sorted({classes[w] for g in gg for w in json.loads(g['matched_osm_way_ids']) if w in classes})
        n=max(int(g['geometric_crossing_candidate_count']) for g in gg)
        dirs=max(len(r['basic_direction_labels']) for r in rr)
        layouts=sorted({'+'.join(r['survey_sheet_names']) for r in rr})
        errors=any(r['excel_error_count']>0 for r in rr); conflicts=any(r['printed_weekday_conflicts'] for r in rr)
        features=['layout:'+x for x in layouts]+['directions:'+('<=3' if dirs<=3 else '4' if dirs==4 else '>=5'),
            'excel_error:'+str(errors),'geo_candidates:'+('0' if n==0 else '1' if n==1 else '2-4' if n<=4 else '>=5'),
            'road_classes:'+','.join(cl),'weekday_conflict:'+str(conflicts)]
        candidates.append(dict(candidate_id=code+'|'+name,physical_station_code=code,normalized_station_name=name,
            station_keys=[r['station_key'] for r in rr],candidate_districts=districts,candidate_highway_classes=cl,
            candidate_max_approaches=dirs,candidate_crossings=n,layout_signatures=layouts,any_excel_error=errors,
            any_weekday_conflict=conflicts,source_file_record_count=len(rr),multi_file=len(rr)>2,strata=features,tie_rank=ties[ix],
            feature_qualification='Outcome-blind metadata proxies; location/approach truth not yet verified'))
    chosen=[]; districts=set(); seen=set(); district_uses=collections.Counter()
    while len(chosen)<12:
        available=[r for r in candidates if r not in chosen]
        if not chosen:
            multi=[r for r in available if r['multi_file']]
            assert len(multi)==1 and multi[0]['physical_station_code']=='EI089'
            item=multi[0]; reason='Unique predeclared multi-file stress case'
        else:
            def key(r): return (len(set(r['candidate_districts'])-districts),len(set(r['strata'])-seen),-sum(district_uses[d] for d in r['candidate_districts']),-r['tie_rank'])
            item=max(available,key=key); reason='Frozen greedy diversity rule; new districts/strata '+str(key(item)[:2])
        item.update(selected=True,selection_order=len(chosen)+1,selection_reason=reason,pilot_station_id='TVP1-'+str(len(chosen)+1).zfill(2))
        chosen.append(item); districts.update(item['candidate_districts']); seen.update(item['strata']); district_uses.update(item['candidate_districts'])
    for r in candidates:
        if 'selected' not in r: r.update(selected=False,selection_order=None,selection_reason='Not selected by frozen 12-slot rule',pilot_station_id=None)
    csvout('pilot_candidate_registry.csv',candidates); csvout('pilot_sample_selection.csv',candidates)
    selected_records=[dict(r,pilot_station_id=c['pilot_station_id']) for c in chosen for r in stations if r['station_key'] in c['station_keys']]
    save('selection/selected_source_records.json',selected_records)
    paths=set()
    sources=json.loads((SRC/'audit_output_manifest.json').read_text(encoding='utf-8'))
    expected={r['path']:r for r in sources['files']}
    for r in selected_records:
        paths.update(r['saved_paths'])
        folder=str(Path(r['saved_paths'][0]).parent)
        paths.update(k for k in expected if k.startswith(folder+'/'))
    source_pins=[]
    for p in sorted(paths):
        e=expected[p]; assert sha(SRC/p)==e['sha256']; source_pins.append(dict(path=p,sha256=e['sha256'],bytes=e['bytes']))
    saved=['pilot_protocol.json','pilot_candidate_registry.csv','pilot_sample_selection.csv','selection/selected_source_records.json']
    save('pilot_selection_manifest.json',dict(frozen_at=now(),protocol_sha256=sha(OUT/'pilot_protocol.json'),
        frame_size=127,selected_pairs=12,station_years=24,physical_source_records=len(selected_records),
        selected_ids=[r['pilot_station_id'] for r in chosen],selected_codes=[r['physical_station_code'] for r in chosen],
        acquisition_output_manifest_sha256=sha(SRC/'audit_output_manifest.json'),
        selection_files={p:sha(OUT/p) for p in saved},source_files=source_pins,
        no_accident_outcome_read=True,no_detailed_station_processing_before_freeze=True))
    print(json.dumps([dict(id=r['pilot_station_id'],code=r['physical_station_code'],name=r['normalized_station_name'],districts=r['candidate_districts'],crossings=r['candidate_crossings'],dirs=r['candidate_max_approaches']) for r in chosen],ensure_ascii=False,indent=2))

def bind():
    manifest=read('pilot_selection_manifest.json')
    if (OUT/'pilot_input_pins.json').exists():
        for p,h in read('pilot_input_pins.json').items():assert sha(ROOT/p)==h,p
    assert sha(OUT/'pilot_protocol.json')==manifest['protocol_sha256']
    for p,h in manifest['selection_files'].items(): assert sha(OUT/p)==h,p
    for p in manifest['source_files']: assert sha(SRC/p['path'])==p['sha256'],p['path']
    return read('selection/selected_source_records.json')

if __name__=='__main__': selection()
