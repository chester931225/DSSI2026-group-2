"""Read-only subset byte verifier; no original research or Git access."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
m=json.loads((p/'archive_subset_manifest.json').read_text(encoding='utf-8'))
assert m['task']=='ATER-3.1C-A' and m['subset_only'] and m['self_excluded']
seen=set()
for r in m['files']:
    f=(p/r['archive_stage_relative_path']).resolve()
    assert f.is_relative_to(p) and str(f).casefold() not in seen
    seen.add(str(f).casefold());b=f.read_bytes()
    assert len(b)==r['archive_bytes'] and hashlib.sha256(b).hexdigest()==r['local_archive_sha256']
    if r['copy_kind']=='EXACT_BYTES':assert r['original_research_sha256']==r['local_archive_sha256']
print(json.dumps({'status':'PASS','members':len(seen),'scope':'Local subset bytes only; not research replay, rights clearance, stage, commit or push'}))
