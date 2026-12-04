"""Execute only the new saved-result review notebook with the original kernel."""
from ater2_common import *
import os
for key,sub in [('JUPYTER_RUNTIME_DIR','jupyter'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','matplotlib')]:
 p=OUT/'runtime'/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter')
def main():
 import nbformat
 from nbclient import NotebookClient
 p=OUT/'ATER2_Review.ipynb';n=nbformat.read(p,as_version=4)
 NotebookClient(n,timeout=180,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(OUT)}}).execute()
 nbformat.write(n,p)
 assert not [o for c in n.cells if c.cell_type=='code' for o in c.get('outputs',[]) if o.output_type=='error']
 save('notebook_execution.json',dict(completed=now(),kernel='dssi-urban-crash',code_cells=sum(c.cell_type=='code' for c in n.cells),embedded_png=sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),producer_calls=0,GIS_recalculations=0,traffic_reparse=0,model_calls=0))
 print(read(OUT/'notebook_execution.json'))
if __name__=='__main__':main()
