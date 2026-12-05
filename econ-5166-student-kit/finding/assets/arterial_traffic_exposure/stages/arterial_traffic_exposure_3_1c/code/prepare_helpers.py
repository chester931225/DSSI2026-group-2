"""Copy pure OOXML/restriction helper modules only, never execute old producers."""
from common import *
def main():
 assert not (O/'evidence/helper_provenance.json').exists()
 out=[]
 for old,new in [('ater2c_ooxml.py','ooxml.py'),('ater2c_restrictions.py','restrictions.py')]:
  p=C/old;pinned(p);data=p.read_text(encoding='utf-8');adapted=data.replace('from ater2c_common import *','from common import *')
  write('code/'+new,adapted);out.append({'source':p.relative_to(K).as_posix(),'source_sha256':sha(p),'new_helper':'code/'+new,'new_sha256':sha(O/'code'/new),'change':'Only local helper import; no old producer invoked'})
 save('evidence/helper_provenance.json',out)
if __name__=='__main__':main()
