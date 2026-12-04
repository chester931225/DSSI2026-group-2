"""Independent final read-back: source links, manifests, counts, hashes and boundaries.

No acquisition, production helper calls, formula evaluation, or model imports.
"""
from pathlib import Path
import ast
import collections
import csv
import hashlib
import json
import re
import unicodedata
from datetime import datetime
import pymupdf

OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[2]
assert OUT==ROOT/'data/temp/traffic_volume_survey_feasibility'

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
    return h.hexdigest()

def read_csv(name):
    with (OUT/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def j(name): return json.loads((OUT/name).read_text(encoding='utf-8'))

def verify():
    status=j('audit_status.json'); assert status['status']=='completed_pending_human_research_review'
    assert status['models_fit']==status['paid_API_calls']==status['formal_VKT']==0 and status['P21_STOP'] is True
    manifest=read_csv('download_manifest.csv'); sources=read_csv('source_registry.csv'); failures=read_csv('download_failures.csv')
    assert len({r['source_url'] for r in manifest})==len(manifest)
    assert {r['source_url'] for r in manifest}=={r['source_url'] for r in sources}
    assert {r['source_url'] for r in failures}=={r['source_url'] for r in manifest if r['download_status']!='success'}
    successes=[r for r in manifest if r['download_status']=='success']
    for row in successes:
        path=OUT/row['local_path']; assert path.resolve().is_relative_to(OUT)
        assert path.is_file() and path.stat().st_size==int(row['bytes']) and digest(path)==row['sha256'],row['local_path']
        assert int(row['http_status']) in (200,206) and row['downloaded_at'] and row['original_filename']
    plan=j('acquisition_plan.json'); primary=[r for r in manifest if r['source_role']=='primary_station_data']
    assert len(plan)==len(primary)==1575
    assert {r['url'] for r in plan}=={r['source_url'] for r in primary}
    # Re-derive published station/file counts from the actual eight saved PDFs.
    catalogue=j('catalogue_registry.json'); expected=collections.Counter(); station_codes=collections.defaultdict(set)
    for record in catalogue:
        document=pymupdf.open(OUT/record['local_path'])
        file_urls=[]
        for page in document:
            for link in page.get_links():
                target=link.get('uri') or link.get('file')
                if target:
                    file_urls.append(target)
                    station_codes[(record['year'],record['category'])].add(re.match(r'[A-Z]+\d{3}',Path(target).stem)[0])
        assert len(file_urls)==record['links']
        expected[(str(record['year']),record['category'])]=len(set(file_urls))
    counts=collections.Counter((r['year'],r['category']) for r in primary)
    assert counts==expected and sum(expected.values())==1575
    inventory=read_csv('survey_station_inventory.csv'); assert len(inventory)==525
    assert len({r['station_key'] for r in inventory})==525
    groups=read_csv('coverage_quality_summary.csv')
    for group in groups:
        rows=[r for r in inventory if r['year']==group['year'] and r['category']==group['category']]
        assert len(rows)==int(group['catalogue_record_count'])
        assert len({r['physical_station_code'] for r in rows})==int(group['physical_station_code_count'])
        assert int(group['expected_primary_files'])==sum(int(r['expected_primary_files']) for r in rows)
        assert int(group['successful_primary_files'])==sum(int(r['downloaded_primary_files']) for r in rows)
        assert int(group['not_attempted_primary_files'])==0
    expected_113={'intersections':206,'roundabouts':5,'road_sections':23,'pedestrians':17}
    assert all(len(station_codes[(113,k)])==n for k,n in expected_113.items())
    qa=j('analysis/station_audit.json')
    assert all(r['longitude'] is None and r['latitude'] is None and r['confirmed_village_id'] is None for r in qa)
    for row in qa:
        for date in row['dates']: datetime.fromisoformat(date)
        for left,right in row['raw_intervals_minutes']: assert 0<=left<right<=1440
        assert row['expected_primary_files']==row['downloaded_primary_files']+row['failed_primary_files']
    html=j('html_dependency_plan.json'); summary=j('html_dependency_summary.json')
    assert summary['roots']==summary['roots_seen']==525
    assert len({r['url'] for r in html})==len(html)==summary['dependencies']
    dep_urls={r['source_url'] for r in manifest if r['source_role']=='html_supporting_resource'}
    assert dep_urls=={r['url'] for r in html}
    support_rows=read_csv('supporting_resource_inventory.csv')
    assert {r['source_url'] for r in support_rows}==dep_urls
    support_summary=j('analysis/supporting_resource_summary.json')
    assert len(support_rows)==len(html)
    by_url={r['source_url']:r for r in manifest}
    for row in support_rows:
        if row['download_status']=='success':
            original=by_url[row['source_url']]
            assert row['sha256']==original['sha256'] and row['local_path']==original['local_path']
    error_rows=read_csv('excel_error_inventory.csv')
    assert len(error_rows)==sum(r['excel_error_count'] for r in qa)
    assert len({r['station_key'] for r in read_csv('date_weekday_conflicts.csv')})==sum(bool(r['printed_weekday_conflicts']) for r in qa)
    assert all(r['download_status'] in ('success','failed') for r in manifest)
    pins=j('protected_inputs.json')
    assert all(digest(ROOT/name)==value for name,value in pins.items())
    file_quality=read_csv('file_quality_inventory.csv')
    assert {r['local_path'] for r in file_quality}=={r['local_path'] for r in primary if r['download_status']=='success'}
    assert all(r['read_status']=='success' for r in file_quality)
    for code in OUT.glob('*.py'): ast.parse(code.read_text(encoding='utf-8'))
    report=(OUT/'Traffic_Volume_Survey_Acquisition_and_Feasibility_Report.md').read_text(encoding='utf-8')
    readme=(OUT/'README.md').read_text(encoding='utf-8')
    for text in (report,readme):
        for target in re.findall(r'\]\(([^)]+)\)',text):
            if not target.startswith(('https:','http:')) and '(' not in target:
                assert (OUT/target).exists(),target
    result=dict(verified_at=datetime.now().astimezone().isoformat(),status='PASS_WITH_DOCUMENTED_SOURCE_FAILURES_AND_FEASIBILITY_LIMITS',
        manifest_unique_sources=len(manifest),download_successes=len(successes),download_failures=len(failures),
        all_successful_source_bytes_sha_verified=True,primary_expected=1575,primary_success=sum(r['download_status']=='success' for r in primary),
        primary_failures=sum(r['download_status']=='failed' for r in primary),station_catalogue_records=525,
        html_dependency_sources=len(html),all_eight_source_pdf_link_counts_independently_verified=True,
        supporting_content_read_failures=len(support_summary['content_read_failures']),
        no_invented_survey_coordinates=True,protected_input_hashes_unchanged=len(pins),formal_research_writes=0,
        models_fit=0,paid_API_calls=0,P21_STOP=True,human_research_review='Pending',
        qualification='Read-back/structure and source identity only; not proof of numerical data truth, reliable geography or exposure inference')
    (OUT/'independent_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    files=[p for p in OUT.rglob('*') if p.is_file() and p.name!='audit_output_manifest.json' and '__pycache__' not in p.parts]
    output=dict(scope='Temporary acquisition package only, not a formal research seal',self_excluded=True,
        files=[dict(path=p.relative_to(OUT).as_posix(),bytes=p.stat().st_size,sha256=digest(p)) for p in sorted(files)])
    (OUT/'audit_output_manifest.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__': verify()
