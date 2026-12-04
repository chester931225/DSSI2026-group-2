"""Independent offline final verification; never import production pipeline helpers."""
from pathlib import Path
from datetime import datetime,date,timedelta
import csv,json,hashlib,collections,zipfile,xml.etree.ElementTree as ET,re,math,ast,unicodedata,random

OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[2]; SRC=OUT.parent/'traffic_volume_survey_feasibility'
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def j(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def rows(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def canonical(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('臺','台'))

def verify():
    protocol=j(OUT/'pilot_protocol.json'); frozen=j(OUT/'pilot_selection_manifest.json'); stop=j(OUT/'pilot_stop_decision.json')
    assert sha(OUT/'pilot_protocol.json')==frozen['protocol_sha256']
    assert protocol['thresholds']['high_confidence_same_site_pairs']==10
    assert protocol['thresholds']['reliable_raw_extraction_station_years']==22
    assert protocol['thresholds']['confirmed_aggregation_station_years']==22
    assert protocol['thresholds']['comparable_common_peak_pairs']==10
    assert datetime.fromisoformat(protocol['frozen_at'])<=datetime.fromisoformat(frozen['frozen_at'])
    for p,h in frozen['selection_files'].items(): assert sha(OUT/p)==h,p
    expected_manifest=frozen['acquisition_output_manifest_sha256']; assert sha(SRC/'audit_output_manifest.json')==expected_manifest
    original=j(SRC/'audit_output_manifest.json')['files']
    for ix,e in enumerate(original,1):
        p=SRC/e['path']; assert p.resolve().is_relative_to(SRC)
        assert p.stat().st_size==e['bytes'] and sha(p)==e['sha256'],e['path']
        if ix%5000==0:print('Unchanged acquisition files',ix,flush=True)
    pins=j(OUT/'pilot_input_pins.json')
    for p,h in pins.items():assert sha(ROOT/p)==h,p
    stations=j(SRC/'analysis/station_audit.json'); sets={y:{(r['physical_station_code'],canonical(r['station_name_raw'])) for r in stations if r['year']==y and r['category']=='intersections'} for y in (113,114)}
    expected_frame=sets[113]&sets[114]; candidate=rows(OUT/'pilot_candidate_registry.csv'); sample=rows(OUT/'pilot_sample_selection.csv')
    assert len(candidate)==len(sample)==len(expected_frame)==127
    assert {(r['physical_station_code'],r['normalized_station_name']) for r in candidate}==expected_frame
    selected=sorted([r for r in sample if r['selected']=='True'],key=lambda r:int(r['selection_order']))
    assert len(selected)==len({r['pilot_station_id'] for r in selected})==12
    assert [r['physical_station_code'] for r in selected]==frozen['selected_codes']
    # Verify frozen greedy order from its saved proxy features, independently.
    chosen=[]; district_uses=collections.Counter(); districts=set(); strata=set()
    for actual in selected:
        remaining=[r for r in candidate if r['candidate_id'] not in {s['candidate_id'] for s in chosen}]
        if not chosen: expected=next(r for r in remaining if r['multi_file']=='True')
        else:
            def rank(r):
                dd=set(json.loads(r['candidate_districts']));ss=set(json.loads(r['strata']))
                return (len(dd-districts),len(ss-strata),-sum(district_uses[d] for d in dd),-int(r['tie_rank']))
            expected=max(remaining,key=rank)
        assert actual['candidate_id']==expected['candidate_id'];chosen.append(actual)
        dd=json.loads(actual['candidate_districts']);districts.update(dd);district_uses.update(dd);strata.update(json.loads(actual['strata']))
    source=j(OUT/'evidence/source_records.json'); assert len(source)==26
    assert len({(r['pilot_station_id'],r['year']) for r in source})==24
    assert set(r['pilot_station_id'] for r in source)=={r['pilot_station_id'] for r in selected}
    # Independent source XML readback, not the production serialized workbook JSON.
    ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}; values={}; dates={}; expected_raw_rows=0
    def col(s):
        n=0
        for c in s:n=n*26+ord(c)-64
        return n
    for r in source:
        p=SRC/r['xlsx'];assert sha(p)==next(e['sha256'] for e in frozen['source_files'] if e['path']==r['xlsx'])
        with zipfile.ZipFile(p) as z:
            ss=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns)]
            basic=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
            day=next(c.find('m:v',ns).text for c in basic.findall('m:sheetData/m:row/m:c',ns) if c.get('r')=='B6')
            dates[r['xlsx']]=(day,(date(1899,12,30)+timedelta(days=float(day))).isoformat())
            sheet=ET.fromstring(z.read('xl/worksheets/sheet2.xml')); cells={}
            for c in sheet.findall('m:sheetData/m:row/m:c',ns):
                v=c.find('m:v',ns); raw=v.text if v is not None else None; v=ss[int(raw)] if c.get('t')=='s' and raw is not None else raw
                cells[c.get('r')]=(v,c.get('t','n'),c.find('m:f',ns) is not None)
            values[r['xlsx']]=cells
            unitcols={re.match('[A-Z]+',a)[0] for a,(v,_,_) in cells.items() if re.search(r'\d+$',a)[0]=='4' and '輛' in str(v)}
            timecount=sum(bool(re.fullmatch(r'\d{1,2}:\d{2}',str(v))) and re.fullmatch(r'\d{1,2}:\d{2}',str(cells.get('C'+a[1:],(None,))[0])) is not None for a,(v,_,_) in cells.items() if a.startswith('B') and not a.startswith('BA') and re.match(r'^B\d+$',a))
            expected_raw_rows+=timecount*len(unitcols)
    raw=rows(OUT/'pilot_raw_traffic_counts.csv'); std=rows(OUT/'pilot_standardized_traffic_counts.csv')
    assert len(raw)==len(std)==expected_raw_rows==83968
    keys=[(r['source_file'],r['source_sheet'],r['source_cell']) for r in raw]; assert len(set(keys))==len(keys)
    for r,s in zip(raw,std):
        assert (r['source_file'],r['source_sheet'],r['source_cell'])==(s['source_file'],s['source_sheet'],s['source_cell'])
        original_value,typ,formula=values[r['source_file']].get(r['source_cell'],(None,None,False))
        assert r['count_raw']==('' if original_value is None else original_value),(r['source_file'],r['source_cell'])
        assert r['count_numeric']==s['count_numeric']
        assert (r['survey_date_raw'],r['survey_date_parsed'])==dates[r['source_file']]
        if r['count_numeric']!='':assert float(original_value)==int(r['count_numeric'])>=0 and typ!='e'
        if original_value is None or typ=='e':assert r['count_numeric']==''
        if r['value_status']=='EXPLICIT_ZERO':assert original_value is not None and float(original_value)==0 and not formula
        assert int(r['end_minute'])-int(r['start_minute'])==15
        assert r['spatial_qualification'] in ('G1','G2','G3','G4') and r['temporal_qualification'] in ('T1','T2','T3','T4')
        assert r['header_source_range'] and r['approach_source_range'] and r['time_source_range']
    rawmap={ (r['source_file'],r['source_cell']):r for r in raw}
    checks=rows(OUT/'pilot_aggregation_validation.csv'); checked=0
    for r in checks:
        if r['validation_type']!='RAW_QUARTER_HOUR_TO_CACHED_NATIVE_HOUR':continue
        source_cells=json.loads(r['raw_cells']); rr=[rawmap[(r['source_file'],c)] for c in source_cells]
        if r['raw_count_sum']!='':assert sum(int(v['count_numeric']) for v in rr)==int(r['raw_count_sum'])
        if r['status']=='PASS_EXACT':assert r['raw_count_sum']==r['displayed_value'];checked+=1
        if r['status']=='GENERAL_LANE_SCOPE_DIFFERS_DISPLAY':
            more=json.loads(r['other_lane_known_cells']); both={v['source_cell']:v for v in rr}
            both.update({a:rawmap[(r['source_file'],a)] for a in more})
            known=sum(int(v['count_numeric']) for v in both.values() if v['count_numeric']!='')
            assert known==int(r['known_same_movement_all_lane_subtotal'])==int(r['displayed_value'])
    assert checked==1265
    native=rows(OUT/'pilot_native_stratum_subtotals.csv')
    for r in native:
        if r['native_count_sum']=='':continue
        rr=[rawmap[(r['source_file'],a)] for a in json.loads(r['source_cells'])]
        assert all(v['count_numeric']!='' for v in rr)
        assert sum(int(v['count_numeric']) for v in rr)==int(r['native_count_sum'])
        covered={t for v in rr for t in range(int(v['start_minute']),int(v['end_minute']))}
        assert len(covered)==int(r['end_minute'])-int(r['start_minute'])
    geo=j(OUT/'evidence/geographic_review.json'); assert len(geo)==12 and sum(r['high_confidence_same_site'] for r in geo)==9
    from pyproj import Transformer
    from shapely.geometry import MultiPoint,shape
    all_ids={n for r in geo for n in r['selected_original_node_ids']}; originals={}
    with (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8') as f:
        for line in f:
            w=json.loads(line)
            for n,coord in zip(w['node_ids'],w['coordinates_lonlat']):
                if n in all_ids:
                    if n in originals:assert originals[n]==coord
                    originals[n]=coord
    assert set(originals)==all_ids
    project=Transformer.from_crs(4326,3826,always_xy=True)
    buffers=j(OUT/'evidence/geography/buffer_design_3826.geojson')['features']
    buffers={(r['properties']['pilot_station_id'],r['properties']['radius_m']):shape(r['geometry']) for r in buffers}
    for r in geo:
        candidates=j(OUT/'evidence/geography'/(r['pilot_station_id']+'_candidates.json'))
        if r['geographic_qualification']=='G1':
            assert len(candidates['complexes'])==1
            assert set(r['selected_original_node_ids'])=={n['node_id'] for n in candidates['candidate_nodes']}
            projected=[]
            for node in candidates['candidate_nodes']:
                assert [node['longitude'],node['latitude']]==originals[node['node_id']]
                x,y=project.transform(*originals[node['node_id']]);assert math.hypot(x-node['x'],y-node['y'])<1e-5
                projected.append((x,y))
            for radius in (25,50,100):
                derived=MultiPoint(projected).buffer(radius);saved=buffers[(r['pilot_station_id'],radius)]
                assert derived.symmetric_difference(saved).area<1e-5
            if len(r['selected_original_node_ids'])>1:assert r['longitude'] is None and r['latitude'] is None
        else:assert r['longitude'] is None and r['latitude'] is None and not r['selected_original_node_ids']
    sy=rows(OUT/'pilot_station_year_qualification.csv'); assert len(sy)==24
    assert sum(r['reliable_raw_extraction']=='True' for r in sy)==22
    assert sum(r['full_mutually_exclusive_aggregation_qualified']=='True' for r in sy)==0
    gates=rows(OUT/'pilot_qualification_matrix.csv'); assert any(r['passed']=='False' for r in gates)
    windows=rows(OUT/'pilot_common_time_windows.csv')
    native_pairs={r['pilot_station_id'] for r in windows if r['spatial_qualification']=='G1' and r['T5']=='Evening Peak' and r['full_T5_window']=='True'}
    assert len(native_pairs)==stop['qualified_native_common_peak_pairs']==9
    assert stop['complete_intersection_common_peak_pairs']==0
    assert next(r for r in gates if r['gate']=='comparable_common_peak_pairs')['observed']=='9'
    assert stop['qualification']=='Yellow' and stop['formal_progress']==87 and stop['P21_STOP'] is True
    assert stop['models_fit']==stop['accident_outcome_reads']==stop['network_requests']==0
    for p in OUT.glob('*.py'):
        tree=ast.parse(p.read_text(encoding='utf-8'))
        imports=[n.module or '' for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)]+[a.name for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names]
        assert not any(name.split('.')[0] in ('requests','urllib','socket','http','statsmodels','sklearn') for name in imports),p
    for name in ('README.md','Traffic_Volume_Pilot_1_Completion_Report.md'):
        text=(OUT/name).read_text(encoding='utf-8');assert '\ufffd' not in text and not re.search(r'\?{4,}',text)
        for target in re.findall(r'\]\(([^)]+)\)',text):
            if not target.startswith(('http:','https:')) and '(' not in target:assert (OUT/target).exists(),target
    result=dict(verified_at=datetime.now().astimezone().isoformat(),status='PASS_WITH_DOCUMENTED_PILOT_LIMITATIONS',
        qualification='Yellow',unchanged_acquisition_files=len(original),unchanged_research_and_geo_input_pins=len(pins),
        candidate_frame=127,pilot_pairs=12,station_years=24,source_workbooks=26,raw_rows_independently_xml_verified=len(raw),
        exact_general_lane_native_checks=checked,all_64_lane_scope_differences_reconciled_as_known_subtotals=True,
        native_subtotal_rows_verified=sum(r['native_count_sum']!='' for r in native),
        no_blank_or_error_zero_imputation=True,no_sample_replacement=True,no_threshold_change=True,
        no_invented_survey_point=True,no_accident_outcome_read=True,no_network_or_model=True,formal_progress=87,P21_STOP=True,
        human_review='Pending',limits='Source identity / XML / arithmetic / selection invariants only; not official geography, physical counting truth, annual exposure or inferential validity')
    (OUT/'pilot_independent_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    files=[p for p in OUT.rglob('*') if p.is_file() and p.name!='pilot_output_manifest.json' and '__pycache__' not in p.parts]
    manifest=dict(scope='TV-P1 temporary pilot only; no formal research seal updated',self_excluded=True,
        files=[dict(path=p.relative_to(OUT).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(files)])
    (OUT/'pilot_output_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':verify()
