"""Run only the new saved-results notebook with the unchanged existing kernel."""
from common import *
import os
runtime=O/'runtime';runtime.mkdir(exist_ok=True)
for k,v in {'JUPYTER_PATH':K/'.venv/share/jupyter','JUPYTER_RUNTIME_DIR':runtime/'jupyter','IPYTHONDIR':runtime/'ipython','MPLCONFIGDIR':runtime/'matplotlib'}.items():
 Path(v).mkdir(parents=True,exist_ok=True);os.environ[k]=str(v)
os.environ['PYTHONDONTWRITEBYTECODE']='1'
import nbformat
from nbclient import NotebookClient

def main():
 assert not (O/'evidence/notebook_execution.json').exists()
 p=O/'ATER3_1B_Review.ipynb';n=nbformat.read(p,as_version=4)
 assert not any(c.get('outputs') for c in n.cells if c.cell_type=='code')
 client=NotebookClient(n,timeout=180,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(O)}})
 client.execute()
 assert not any(z.get('output_type')=='error' for c in n.cells for z in c.get('outputs',[]))
 nbformat.write(n,p)
 save('evidence/notebook_execution.json',{'created':NOW,'kernel':'dssi-urban-crash','executed_code_cells':sum(c.cell_type=='code' for c in n.cells),'errors':0,'saved_outputs_only':True,'new_GIS_or_traffic_or_Outcome_reads':False,'security_disabled':False})
 print('Saved-results review notebook executed')
if __name__=='__main__':main()
