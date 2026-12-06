"""Read-only byte verifier; no research, Git, network or source-event access."""
from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent
m=json.loads((root/'archive_subset_manifest.json').read_text(encoding='utf-8-sig'))
for e in m['files']:
 p=(root/e['stage_relative_path']).resolve()
 assert p.is_relative_to(root.resolve()),'Unsafe member path'
 assert p.is_file() and p.stat().st_size==e['bytes'],str(p)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==e['local_archive_sha256'],str(p)
print('PASS',len(m['files']),'subset members; self and joint seal explicitly excluded')
