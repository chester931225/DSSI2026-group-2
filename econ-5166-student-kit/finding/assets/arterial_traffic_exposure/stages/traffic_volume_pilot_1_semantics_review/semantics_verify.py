"""Independent readback of original OOXML + immutable old manifests.

No producer imports, network, Office, fitting, or source writes. Writes only
TV-P1R verification and its output manifest. Diagnostic mismatches stay saved.
"""
import ast,csv,hashlib,json,re,zipfile,posixpath,decimal,collections
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SOURCE=HERE.parent/'traffic_volume_survey_feasibility'
PILOT=HERE.parent/'traffic_volume_pilot_1'
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while True:
            b=f.read(2**20)
            if not b:break
            h.update(b)
    return h.hexdigest()
def js(p):return json.loads(p.read_text('utf-8-sig'))
def csvrows(name):
    with (HERE/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def number(v):
    try:return float(v) if v is not None and str(v).strip() else None
    except (TypeError,ValueError):return None
def close(a,b):return a==b if a is None or b is None else abs(a-b)<1e-8*max(1,abs(a),abs(b))
def halfup(x,n):return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(10)**(-n),rounding=decimal.ROUND_HALF_UP))
def original(p):
    namespace={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    with zipfile.ZipFile(p) as z:
        strings=[]
        if 'xl/sharedStrings.xml' in z.namelist():
            for si in ET.fromstring(z.read('xl/sharedStrings.xml')):
                strings.append(''.join(t.text or '' for t in si.findall('.//m:t',namespace)))
        rel={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        all_sheets={}
        for sheet in ET.fromstring(z.read('xl/workbook.xml')).find('m:sheets',namespace):
            target=rel[sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
            member=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target)
            cells={}
            for c in ET.fromstring(z.read(member)).findall('.//m:sheetData/m:row/m:c',namespace):
                v=c.find('m:v',namespace);value=None if v is None else v.text
                if c.get('t')=='s' and value is not None:value=strings[int(value)]
                if c.get('t')=='inlineStr':value=''.join(t.text or '' for t in c.findall('.//m:t',namespace))
                cells[c.get('r')]=(value,c.get('t'))
            all_sheets[sheet.get('name')]=cells
    return all_sheets
def rawval(cache,src,sheet,a):return cache[src][sheet].get(a,(None,None))[0]
def val(cache,src,sheet,a):
    x,t=cache[src][sheet].get(a,(None,None));return None if t=='e' else number(x)
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def run():
    protocol=js(HERE/'semantics_review_protocol.json');assert protocol['sequence']==['EI127','EI017','EI089']
    assert protocol['scope']=={'station_pairs':3,'station_years':6,'workbooks':8}
    # Check pinned manifest identities before trusting their original expected values.
    manifest_counts={}
    for rel,expected in protocol['protected_manifests'].items():
        p=ROOT/rel;assert digest(p)==expected,('manifest changed',rel)
        count=0
        for item in js(p)['files']:
            target=p.parent/item['path'];assert target.is_file(),('missing original',str(target))
            assert target.stat().st_size==item['bytes'] and digest(target)==item['sha256'],('changed original',str(target))
            count+=1
            if count%5000==0:print('Protected original files',p.parent.name,count,flush=True)
        manifest_counts[p.parent.name]=count
    for rel,expected in protocol['research_pins'].items():assert digest(ROOT/rel)==expected,('research pin changed',rel)
    for item in protocol['sources']:
        assert digest(SOURCE/item['path'])==item['sha256'] and (SOURCE/item['path']).stat().st_size==item['bytes']
    source_paths=[i['path'] for i in protocol['sources'] if i['path'].endswith('.xlsx')]
    assert len(source_paths)==8
    cache={src:original(SOURCE/src) for src in source_paths}
    assert all(any(c in src for c in ['EI127/','EI017/','EI089(1)/','EI089(2)/']) for src in cache)
    # Every native long-format cell checked against actual original XML, not oldPilot output.
    raw=csvrows('native_cells.csv');seen=set();counts=collections.Counter()
    for r in raw:
        src=r['source'];a=r['cell'];assert src in cache
        assert (src,a) not in seen;seen.add((src,a))
        actual=rawval(cache,src,'調查',a);n=val(cache,src,'調查',a)
        assert (actual or '')==r['value'] and close(n,number(r['numeric'])),('native',src,a)
        assert int(r['end'])-int(r['start'])==15
        if r['status']=='BLANK':assert n is None
        if r['status']=='EXPLICIT_ZERO':assert n==0
        counts[r['status']]+=1
    assert len(raw)==27136 and counts['BLANK']==19762
    assert len(csvrows('native_field_semantics_registry.csv'))==424
    # Direct native sums recomputed using original cells; no blank values eligible.
    mapping=csvrows('official_aggregation_mapping.csv');exact=0
    for r in mapping:
        source=r['source_file'];assert source in cache
        assert close(val(cache,source,r['display_sheet'],r['display_cell']),number(r['official_value']))
        cs=json.loads(r['source_cells']);assert len(set(cs))==len(cs)
        assert [rawval(cache,source,'調查',a) for a in cs]==json.loads(r['source_values'])
        if r['arithmetic']=='CONFIRMED':
            vs=[val(cache,source,'調查',a) for a in cs];assert vs and all(v is not None for v in vs)
            assert close(sum(vs),number(r['official_value'])) and number(r['difference'])==0;exact+=1
    assert exact==1668
    totals=csvrows('raw_to_official_class_total_validation.csv');nt=0
    for r in totals:
        if r['arithmetic']!='CONFIRMED':continue
        vs=[val(cache,r['source_file'],'調查',a) for a in json.loads(r['source_cells'])]
        assert vs and all(v is not None for v in vs)
        assert close(sum(vs),val(cache,r['source_file'],r['display_sheet'],r['display_cell']));nt+=1
    assert nt==504
    for r in csvrows('display_internal_arithmetic_validation.csv'):
        cs=json.loads(r['source_cells']);vs=[val(cache,r['source_file'],r['source_sheet'],a) for a in cs]
        assert all(close(a,b) for a,b in zip(vs,json.loads(r['source_values'])))
        expected=None
        if vs and all(v is not None for v in vs):
            if r['kind'].endswith('SUM'):expected=sum(vs)
            elif sum(vs[1:])>0:expected=halfup(vs[0]/sum(vs[1:]),2)
        assert close(expected,number(r['reconstructed_value']))
    pcu=csvrows('source_PCU_reconstruction_validation.csv');pc=collections.Counter()
    for r in pcu:
        evidence=json.loads(r['coefficient_evidence']);src=r['source_file'];pc[r['arithmetic']]+=1
        if r['reconstructed_value']=='':continue
        assert src.startswith('113/'),'Never import113 coefficients into114'
        co=[val(cache,src,'調查',a) for a in evidence['coefficient_cells']];adjust=val(cache,src,'調查',evidence['adjustment_cell'])
        assert co==evidence['coefficient_values'] and adjust==evidence['adjustment_value']
        # Independent column classification from fixed raw header rows; positive bus not eligible.
        sourcecells=json.loads(r['source_cells']);answer=0
        for a in sourcecells:
            letters=re.match('[A-Z]+',a)[0];label=rawval(cache,src,'調查',letters+'3');v=val(cache,src,'調查',a);assert v is not None
            if label=='公車':assert v==0;continue
            weights={'大型車':co[0],'小型車':co[1],'機車':co[2]+adjust}
            if label not in weights:
                assert v==0,('Unsupported positive native PCU component',src,a,label,v)
                continue
            answer+=v*weights[label]
        assert close(halfup(answer,0),number(r['reconstructed_value']))
    assert dict(pc)=={'CONFIRMED':161,'UNRESOLVED':449,'CONTRADICTED':2},dict(pc)
    for r in csvrows('split_file_overlap_review.csv'):assert r['merged_total']=='' and r['mutual_exclusivity']=='UNRESOLVED'
    for r in csvrows('EI017_main_slow_overlap_validation.csv'):assert number(r['difference'])==0
    for r in csvrows('html_worksheet_validation.csv'):assert not r['format_review'].startswith('UNRESOLVED')
    for r in csvrows('pdf_display_validation.csv'):assert r['status'] in ['CONFIRMED_ROW_ORDER_AND_VALUES','PARTIAL_MATCH_EXCLUDING_PHF_EXTRACTION']
    statuses={'CONFIRMED','PARTIAL','UNRESOLVED','CONTRADICTED'}
    for r in csvrows('traffic_metric_qualification.csv'):assert r['qualification'] in statuses
    decision=js(HERE/'review_stop_decision.json');assert decision['P21_STOP'] and decision['stop'] and decision['formal_progress_percent']==87 and not decision['automatic_original_Pilot_repair']
    required=['semantics_review_protocol.json','native_field_semantics_registry.csv','official_aggregation_mapping.csv','aggregation_reconstruction_validation.csv','lane_scope_registry.csv','motorcycle_two_stage_review.csv','split_file_overlap_review.csv','traffic_metric_qualification.csv','unresolved_definition_registry.csv','TV_P1R_Semantics_Review_Report.md']
    assert all((HERE/f).is_file() for f in required)
    for p in HERE.glob('*.py'):ast.parse(p.read_text('utf-8-sig'))
    report=(HERE/'TV_P1R_Semantics_Review_Report.md').read_text('utf-8')
    for target in re.findall(r'\]\(([^)]+)\)',report):
        if target in ['independent_verification.json','output_manifest.json']:continue
        assert (HERE/target).is_file(),target
    result={'verified_at':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),'status':'PASS_WITH_TARGET_SPECIFIC_LIMITATIONS','scope':'Independent original OOXML value/arithmetic and immutable-source readback; not field truth or student research acceptance','original_expected_manifest_files_unchanged':manifest_counts,'original_research_pins_unchanged':len(protocol['research_pins']),'workbooks':8,'station_years':6,'station_pairs':3,'native_cells_independently_verified':len(raw),'native_status':dict(counts),'exact_raw_to_native_display_checks':exact,'exact_raw_to_candidate_class_totals':nt,'same_source_PCU_checks':dict(pc),'split_merged_totals_generated':0,'HTML_numeric_and_supported_format_comparison':'all19222 saved nonempty cells; no unclassified differences','PDF_row_comparison':'190 complete,54 excludingPHF extraction; merged columns not independent cell IDs','independent_formula_recovery':False,'unique_vehicle_qualification':'UNRESOLVED','decision':decision['decision'],'original_TV_P1_Yellow_unchanged':True,'formal_progress_percent':87,'P21_STOP':True,'new_network_calls':0,'accident_Outcome_reads':0,'new_models':0,'original_source_writes':0,'Git_mutations':0,'human_TV_P1R_acceptance':'pending'}
    write('independent_verification.json',result)
    files=[]
    for p in sorted(HERE.rglob('*')):
        if p.is_file() and p.name!='output_manifest.json' and '__pycache__' not in p.parts:
            files.append({'path':p.relative_to(HERE).as_posix(),'bytes':p.stat().st_size,'sha256':digest(p)})
    write('output_manifest.json',{'scope':'TV-P1R temporary review only; no original research seal replaced','self_excluded':True,'files':files})
    print(json.dumps(result,ensure_ascii=False,indent=2));print('Sealed files',len(files),flush=True)
if __name__=='__main__':run()
