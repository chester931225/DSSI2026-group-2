"""Verify the copied baseline subset only; no original data, Git writes or research execution."""
import argparse,hashlib,json
from pathlib import Path
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def main():
 a=argparse.ArgumentParser();a.add_argument('--repo-root',type=Path,default=Path.cwd());args=a.parse_args()
 repo=args.repo_root.resolve();kit=repo/'econ-5166-student-kit'
 manifest=kit/'finding/assets/arterial_traffic_exposure/archive_subset_manifest.json'
 d=json.loads(manifest.read_text(encoding='utf-8'));assert d['subset_only'] is True
 paths=set()
 for r in d['files']:
  rel=r['archive_relative_path'];p=(repo/rel).resolve()
  assert p.is_relative_to(repo) and p.is_file(),rel
  assert p.stat().st_size==r['archive_bytes'] and digest(p)==r['archive_sha256'],rel
  assert r['publication_review_status']=='READY_FOR_STUDENT_APPROVAL'
  assert rel.casefold() not in paths;paths.add(rel.casefold())
  if r['exact_copy']:assert r['source_sha256']==r['archive_sha256']
 print(json.dumps({'subset_files_verified':len(paths),'status':'PASS','scope':'Subset identity only; not complete source replay, legal clearance, student approval, a commit or a push.'}))
if __name__=='__main__':main()
