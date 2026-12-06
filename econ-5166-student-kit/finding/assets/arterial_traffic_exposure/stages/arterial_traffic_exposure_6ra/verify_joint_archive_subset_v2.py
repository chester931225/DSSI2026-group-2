"""Read-only current joint archive plus immutable pre-6RA formal baseline."""
from pathlib import Path
import json,hashlib
here=Path(__file__).resolve().parent
root=next(p.parent for p in here.parents if p.name=='econ-5166-student-kit')
m=json.loads((here/'archive_joint_subset_manifest.v2.json').read_text(encoding='utf-8-sig'))
def check(e,pathkey='destination_relative_path',shakey='local_archive_sha256'):
 p=(root/e[pathkey]).resolve()
 assert p.is_relative_to(root.resolve()),'Unsafe member path'
 assert p.is_file() and p.stat().st_size==int(e['bytes']),e[pathkey]
 assert hashlib.sha256(p.read_bytes()).hexdigest()==e[shakey],e[pathkey]
for e in m['files']:check(e)
nav={e['path']:e for e in m['navigation_history']}
for e in m['pre_6RA_formal_baseline']:
 if e['path'] in nav:
  n=nav[e['path']];check(dict(destination_relative_path=n['before_snapshot'],bytes=e['bytes'],local_archive_sha256=e['sha256']))
  p=root/e['path'];old=(root/n['before_snapshot']).read_bytes()
  assert p.read_bytes().startswith(old),'Navigation must retain full before bytes as prefix'
 else:check(e,'path','sha256')
print('PASS',len(m['files']),'current members;',len(m['pre_6RA_formal_baseline']),'old formal identities (3 mapped before snapshots)')
