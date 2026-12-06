"""Read-only byte verification of this stage subset; no inputs/producers/Git/network."""
from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent
m=json.loads((root/'archive_subset_manifest.json').read_text(encoding='utf-8'))
for r in m['files']:
 p=(root/r['stage_relative_path']).resolve()
 assert p.is_relative_to(root.resolve())
 assert p.stat().st_size==r['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==r['local_archive_sha256'],r['stage_relative_path']
print('PASS',len(m['files']),'members; manifestself/jointseal excluded explicitly; not fullreplay/publication/studentacceptance')
