"""Clean existing DSSI kernel: saved new-package tables and images only."""
from control import *
import os
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['JUPYTER_RUNTIME_DIR']=str(OUT/'runtime/jupyter');os.environ['IPYTHONDIR']=str(OUT/'runtime/ipython');os.environ['PYTHONDONTWRITEBYTECODE']='1';os.environ['MPLCONFIGDIR']=str(OUT/'runtime/matplotlib')
for n in ['runtime/jupyter','runtime/ipython']:(OUT/n).mkdir(parents=True,exist_ok=True)
import nbformat
from nbclient import NotebookClient
import sys

def main():
 revision=len(sys.argv)>1 and sys.argv[1]=='final';checkpoint='evidence/notebook_execution_final.json' if revision else 'evidence/notebook_execution.json'
 assert not (OUT/checkpoint).exists()
 p=OUT/'ATER3_1_Review.ipynb';n=nbformat.read(p,as_version=4)
 NotebookClient(n,timeout=120,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(OUT)}}).execute()
 nbformat.write(n,p);save(checkpoint,{'created':NOW,'kernel':'dssi-urban-crash','clean_execution':True,'code_cells':sum(c.cell_type=='code' for c in n.cells),'error_outputs':sum(o.get('output_type')=='error' for c in n.cells if c.cell_type=='code' for o in c.get('outputs',[])),'scope':'Only saved ATER3.1 CSV and image review; no GIS/source/producer execution','final_material_source_caveat_included':revision})
 print('Clean saved-result notebook completed')

if __name__=='__main__':main()
