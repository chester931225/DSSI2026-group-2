"""Read-only subset verification; never run original research or write Git objects."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
m=json.loads((p/'archive_subset_manifest.json').read_text(encoding='utf-8'))
assert m['subset_only'] and m['task']=='ATER-3.1A'
seen=set()
for r in m['files']:
 f=(p/r['archive_stage_relative_path']).resolve()
 assert f.is_relative_to(p) and f.is_file()
 assert str(f).casefold() not in seen;seen.add(str(f).casefold())
 b=f.read_bytes();assert len(b)==r['archive_bytes'] and hashlib.sha256(b).hexdigest()==r['local_archive_sha256']
 if r['copy_kind']=='EXACT_BYTES':assert r['original_research_sha256']==r['local_archive_sha256']
print(json.dumps({'subset_files_verified':len(seen),'status':'PASS','scope':'Local subset bytes only; not source replay, legal release, stage, commit or push.'}))
