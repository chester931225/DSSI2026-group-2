from common import *
if __name__=='__main__':
 root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D
 name=sys.argv[2] if len(sys.argv)>2 else 'ATER4_Review.ipynb'
 execute(root,name)
 print('Clean saved-result Notebook review PASS')
