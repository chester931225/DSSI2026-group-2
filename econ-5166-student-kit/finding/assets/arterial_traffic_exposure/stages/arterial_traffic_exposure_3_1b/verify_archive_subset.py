"""Read-only local subset verification. No research or Git commands."""
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
m=json.loads((p/'archive_subset_manifest.json').read_text(encoding='utf-8'))
assert m['task']=='ATER-3.1B-A' and m['subset_only']
seen=set()
for r in m['files']:
 f=(p/r['archive_stage_relative_path']).resolve()
 assert f.is_relative_to(p) and f.is_file() and str(f).casefold() not in seen
 seen.add(str(f).casefold());b=f.read_bytes()
 assert len(b)==r['archive_bytes'] and hashlib.sha256(b).hexdigest()==r['local_archive_sha256']
 if r['copy_kind']=='EXACT_BYTES':assert r['original_research_sha256']==r['local_archive_sha256']
print(json.dumps({'status':'PASS','members':len(seen),'scope':'Local subset only; not original replay, rights clearance, stage, commit or push'}))
