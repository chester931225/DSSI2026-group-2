"""ATER-4 metadata-only preflight. No accident CSV rows or spatial outcomes read."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import csv, hashlib, json, subprocess, zipfile, io

D = Path(__file__).resolve().parents[1]
K = D.parents[2]
R = K.parent
OLD = K / 'data/temp/arterial_traffic_exposure_3_4ra'

def now(): return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''): h.update(b)
    return h.hexdigest()
def read(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def put(p, obj):
    p = D / p
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
def table(p, records):
    p = D / p
    p.parent.mkdir(parents=True, exist_ok=True)
    f = io.StringIO(newline='')
    w = csv.DictWriter(f, list(dict.fromkeys(k for r in records for k in r)), lineterminator='\n')
    w.writeheader(); w.writerows(records)
    b = f.getvalue().encode('utf-8-sig')
    if p.exists():
        assert p.read_bytes() == b, 'Existing partial output differs; refuse overwrite'
    else:
        with p.open('xb') as out: out.write(b)
def git(*args):
    p = subprocess.run(['git', '--no-optional-locks', *args], cwd=R, capture_output=True)
    assert p.returncode == 0, p.stderr.decode('utf-8', 'replace')[:300]
    return p.stdout.decode('utf-8').strip()

def main():
    assert not (D / 'evidence/CP00.json').exists(), 'Completed preflight refuses overwrite'
    commit = '0af02e5c164d46e58818705a32e98cdcd7134dda'
    assert git('branch', '--show-current') == 'main'
    assert not git('diff', '--name-only') and not git('diff', '--cached', '--name-only')
    assert not git('ls-files', '--unmerged')
    assert subprocess.run(['git', 'merge-base', '--is-ancestor', commit, 'HEAD'], cwd=R).returncode == 0
    with (OLD / 'final_git_archive_allowlist.csv').open(encoding='utf-8-sig', newline='') as f:
        allow = list(csv.DictReader(f))
    assert len(allow) == 451
    actual_changes = git('diff-tree', '--no-commit-id', '--name-status', '-r', commit).splitlines()
    statuses = [x.split('\t')[0] for x in actual_changes]
    assert len(statuses) == 451 and statuses.count('A') == 448 and statuses.count('M') == 3
    assert {x.split('\t', 1)[1] for x in actual_changes} == {r['destination_relative_path'] for r in allow}
    identity = []
    for row in allow:
        path = row['destination_relative_path']
        actual_oid = git('rev-parse', commit + ':' + path)
        assert actual_oid == row['expected_git_blob_oid'], path
        local = sha(R / path)
        assert local == row['local_archive_sha256'], path
        identity.append(dict(path=path, original_expected_blob_oid=row['expected_git_blob_oid'],
                             actual_commit_blob_oid=actual_oid, local_sha256=local, status='PASS'))
    table('evidence/supporting_commit_identity_review.csv', identity)
    baseline = read(OLD / 'protection_baseline.json')
    ext = read(OLD / 'source_protection_extension.json')
    expected = dict(baseline['files'])
    for group in ['files', 'source_pins']:
        items = ext[group].items() if isinstance(ext[group], dict) else [(r['path'], r['sha256']) for r in ext[group]]
        for path, h in items:
            assert path not in expected or expected[path] == h
            expected[path] = h
    # Authorized three navigation changes and supporting Git commit are explicit transitions.
    # Original baseline / expected identities remain untouched.
    nav_transitions = []
    for row in allow:
        path = row['destination_relative_path']
        if path in baseline['navigation_before']:
            nav_transitions.append(dict(path=path, previous_expected_sha256=expected[path],
                                        authorized_current_sha256=row['local_archive_sha256'],
                                        evidence='ATER-3.4RA allowlist + verified student commit'))
        expected[path] = row['local_archive_sha256']
    assert len(nav_transitions) == 3
    # Preserve the complete archival diagnostic package as a source, not just its report.
    seal = read(OLD / 'output_manifest.json')
    for row in seal['files']:
        path = (OLD / row['relative_path']).relative_to(R).as_posix()
        assert path not in expected or expected[path] == row['sha256']
        expected[path] = row['sha256']
    expected[(OLD / 'output_manifest.json').relative_to(R).as_posix()] = sha(OLD / 'output_manifest.json')
    protected = []
    for path, h in sorted(expected.items()):
        actual = sha(R / path)
        assert actual == h, ('Protected identity mismatch; never replace expected', path)
        protected.append(dict(path=path, expected_sha256=h, actual_sha256=actual, status='PASS'))
    table('evidence/protected_source_identity_review.csv', protected)
    meta = {n: sha(R / '.git' / n) for n in baseline['Git_metadata'] if (R / '.git' / n).is_file()}
    asset_root = K / 'finding/assets/arterial_traffic_exposure'
    formal = [p for p in asset_root.rglob('*') if p.is_file()]
    formal += [K / x for x in ['data/code/arterial_traffic_exposure/README.md',
                               'data/processed/arterial_traffic_exposure/README.md',
                               'report/arterial-traffic-exposure-archival-index.md']]
    # The fourth non-assets file in the old baseline is explicitly identified there.
    extras = [R / p for p in baseline['files'] if '/arterial_traffic_exposure/' in p
              and '/data/temp/' not in p and not (R / p).is_relative_to(asset_root)]
    formal = sorted(set(formal + extras))
    old_formal = [p for p in formal if p.is_file()]
    summary = dict(created=now(), supporting_commit=commit, current_HEAD=git('rev-parse', 'HEAD'),
                   commit_subject=git('show', '-s', '--format=%s', commit), added=448, modified=3, deleted=0,
                   commit_files_verified=451, actual_blob_matches=451, local_archive_hash_matches=451,
                   remote_main_observed='0af02e5c164d46e58818705a32e98cdcd7134dda',
                   remote_evidence='Successful read-only git ls-remote --heads origin main in this turn; no fetch',
                   remote_verification_scope='Start-of-task observation, not perpetual current state',
                   protected_identity_count=len(protected), formal_file_count=len(old_formal),
                   formal_bytes=sum(p.stat().st_size for p in old_formal),
                   navigation_transitions=nav_transitions, tracked_diff=[], staged_diff=[], conflicts=0,
                   Git_writes=False, original_analysis_executed=False)
    put('git_preflight.json', summary)
    put('protection_baseline.json', dict(created=now(), expected_files=expected,
        Git_metadata=meta, HEAD=git('rev-parse', 'HEAD'), authorized_transition=nav_transitions,
        previous_baseline_sha256=sha(OLD / 'protection_baseline.json'),
        original_expected_records_not_modified=True))
    put('evidence/CP00.json', dict(checkpoint='CP00', created=now(), status='PASS',
        input_sha256=sha(OLD / 'final_git_archive_allowlist.csv'),
        outputs={'git_preflight.json':sha(D/'git_preflight.json'),
                 'protection_baseline.json':sha(D/'protection_baseline.json')},
        next_step='Metadata and dictionary audit before any micro accident outcome read', progress=87, P21='STOP'))
    print(json.dumps({k: summary[k] for k in ['supporting_commit','commit_files_verified',
                       'protected_identity_count','formal_file_count','formal_bytes']}, ensure_ascii=False))

if __name__ == '__main__': main()
