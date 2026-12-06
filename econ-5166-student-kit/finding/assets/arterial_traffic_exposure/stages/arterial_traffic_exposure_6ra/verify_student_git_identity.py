"""Student-invoked read-only staged or committed path/blob verification. No Git writes."""
import argparse,csv,subprocess
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--allowlist',required=True);ap.add_argument('--mode',choices=['staged','commit'],required=True);ap.add_argument('--commit',default='HEAD');a=ap.parse_args()
expected=list(csv.DictReader(Path(a.allowlist).open(encoding='utf-8-sig',newline='')))
def git(*args):return subprocess.run(['git','--no-optional-locks',*args],check=True,stdout=subprocess.PIPE).stdout
paths={e['destination_relative_path'] for e in expected}
if a.mode=='staged':
 actual=set(git('diff','--cached','--name-only','-z').decode('utf-8').strip(chr(0)).split(chr(0)))
 index={}
 for line in git('ls-files','--stage','-z').split(b'\0'):
  if not line:continue
  meta,p=line.split(b'\t',1);mode,oid,stage=meta.split();assert stage==b'0','Unmerged index'
  index[p.decode('utf-8')]=oid.decode()
else:
 actual=set(git('diff-tree','--root','--no-commit-id','--name-only','-r','-z',a.commit).decode('utf-8').strip(chr(0)).split(chr(0)))
 index={e['destination_relative_path']:git('rev-parse',a.commit+':'+e['destination_relative_path']).decode().strip() for e in expected}
assert actual==paths,dict(missing=sorted(paths-actual),extra=sorted(actual-paths))
for e in expected:assert index[e['destination_relative_path']]==e['expected_git_blob_oid'],e['destination_relative_path']
print('PASS',a.mode,len(expected),'exact paths and Git blobs. This does not verify remote push.')
