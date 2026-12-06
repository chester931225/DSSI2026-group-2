"""Read-only jointsubset and historicalnavigation check. No producer/Git/network."""
from pathlib import Path
import json,hashlib
here=Path(__file__).resolve().parent
K=next(p for p in here.parents if (p/'AGENTS.md').is_file() and (p/'finding').is_dir());R=K.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
m=load(here/'archive_joint_subset_manifest.json')
for r in m['files']:
 p=(R/r['archive_relative_path']).resolve();assert p.is_relative_to(R.resolve())
 assert p.stat().st_size==r['bytes'] and sha(p)==r['local_archive_sha256'],r['archive_relative_path']
transition=load(here/'historical_navigation_seal_transition.json')
nav={r['navigation_path']:r for r in transition['navigation_before']}
checked=0
for seal in m['historical_formal_subset_seals']:
 path=R/seal['path'];assert sha(path)==seal['sha256']
 for r in load(path)['files']:
  oldpath=r['archive_relative_path'];p=R/nav[oldpath]['archived_before_snapshot'] if oldpath in nav else R/oldpath
  expected=r.get('local_archive_sha256',r.get('archive_sha256'))
  assert sha(p)==expected,oldpath
  checked+=1
print('PASS',len(m['files']),'new/currentmembers;',checked,'historicalmembers including originalnav snapshots; no claim of fullreplay/studentGit')
