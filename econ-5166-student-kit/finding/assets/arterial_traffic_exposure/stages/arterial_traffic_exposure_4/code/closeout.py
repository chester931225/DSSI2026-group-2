from common import *
if __name__=='__main__':
 assert read(D/'independent_verification.json')['status']=='PASS'
 cp(D,9,[D/'independent_verification.json',D/'ATER_4_Completion_Report.md',D/'ATER4_Review.ipynb'],'Seal ATER-4 then proceed to authorized ATER-5')
 seal(D,'ATER-4')
 print('CP09 PASS; ATER-4 local seal written; continue ATER-5')
