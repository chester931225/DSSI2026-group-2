from common6 import *
if __name__=='__main__':
 assert read(D/'independent_verification.json')['status']=='PASS'
 members=[dict(relative_path=p.relative_to(D).as_posix(),sha256=sha(p),bytes=p.stat().st_size) for p in sorted(D.rglob('*')) if p.is_file() and not p.is_relative_to(D/'runtime') and '__pycache__' not in p.parts]
 save(D/'research_core_manifest.json',dict(stage='ATER-6 research core before CP25',created=now(),files=members,self_excluded=True,
  post_core_scope='CP24 record, CP25 archival proposal, final Completion and closeout verification added separately; final output_manifest seals all. No core member or seal may be overwritten.',status='PASS_WITH_RESEARCH_LIMITATIONS'))
 cp(D,24,[D/'independent_verification.json',D/'research_core_manifest.json'],'CP25 proposal / final Completion only; no new research or Git writes')
 print('CP24 PASS, research core sealed; now final proposal-only closeout')
