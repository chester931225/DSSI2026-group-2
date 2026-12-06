from common import *
from review_tools import execute
def main():
 assert not (D/'evidence/notebook_execution.json').exists()
 save(D/'evidence/notebook_execution.json',dict(created=now(),**execute(D,'ATER3_3_Review.ipynb')))
 print('Clean Review Notebook PASS')
if __name__=='__main__':main()
