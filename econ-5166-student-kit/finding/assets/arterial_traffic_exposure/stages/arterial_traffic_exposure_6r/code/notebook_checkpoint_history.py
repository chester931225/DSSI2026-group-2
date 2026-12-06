"""Recover exact pre-execution notebook checkpoint bytes, never rerun a kernel.
Checkpoint records describe output at that phase; saved executed results have a
different identity. Preserve both, without editing completed4R/5R or expectedSHA.
"""
from common6R import *
import nbformat,copy

def main():
 transitions=[]
 for root,num,name in [(D4,8,'ATER4R_Review.ipynb'),(D5,16,'ATER5R_Review.ipynb'),(D6,23,'ATER6R_Review.ipynb')]:
  cpfile=root/f'evidence/RCP{num:02}.json';expected=next(x['sha256'] for x in read(cpfile)['outputs'] if x['path']==name)
  nb=nbformat.read(root/name,4);nb.metadata.pop('language_info',None)
  for cell in nb.cells:
   if cell.cell_type=='code':cell.outputs=[];cell.execution_count=None;cell.metadata.pop('execution',None)
  raw=nbformat.writes(nb).encode('utf-8')
  if not raw.endswith(b'\n'):raw+=b'\n'
  raw=raw.replace(b'\n',b'\r\n') # original nbformat.write used Windows text-mode CRLF
  actual=hashlib.sha256(raw).hexdigest();assert actual==expected,('Unable to exactly reconstruct checkpoint',root.name,actual,expected)
  p=D6/'evidence/checkpoint_notebook_execution_history'/name;p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write(raw)
  transitions.append(dict(stage=root.name,checkpoint=f'RCP{num:02}',path=name,unexecuted_snapshot_sha256=expected,
   reconstructed_snapshot=p.relative_to(D6).as_posix(),executed_notebook_sha256=sha(root/name),
   execution_record_sha256=sha(root/'evidence/notebook_execution.json'),original_checkpoint_unchanged=True,
   explanation='Presentation checkpoint precedes authorized clean-kernel execution. Exact earlier bytes recovered by removing execution-only state; executed version protected by final seal.'))
 save(D6/'evidence/checkpoint_notebook_execution_transition.json',dict(status='PASS',transitions=transitions,original_seals_and_expected_SHA_unchanged=True))
 print('Three exact pre-execution checkpoint snapshots recovered; executed notebooks and seals unchanged')
if __name__=='__main__':main()
