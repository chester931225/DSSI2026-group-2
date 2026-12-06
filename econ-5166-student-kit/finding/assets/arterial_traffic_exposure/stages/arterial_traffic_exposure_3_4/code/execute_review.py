from common import *
import os
os.environ['MPLCONFIGDIR']=str(D/'runtime/matplotlib')
from review_tools import execute
def main():
 assert not (D/'evidence/notebook_execution.json').exists()
 save(D/'evidence/notebook_execution.json',dict(created=now(),**execute(D,'ATER3_4_Review.ipynb')))
 print('3.4 clean saved-output Review PASS')
if __name__=='__main__':main()
