"""Execute only this package's saved-output review in original DSSI kernel."""
from ater2b_common import *
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter')
os.environ['JUPYTER_RUNTIME_DIR']=str(OUT/'runtime/jupyter')
os.environ['IPYTHONDIR']=str(OUT/'runtime/ipython')
os.environ['PYTHONDONTWRITEBYTECODE']='1'
os.environ['MPLCONFIGDIR']=str(OUT/'runtime/matplotlib')
for p in ['runtime/jupyter','runtime/ipython']: (OUT/p).mkdir(parents=True,exist_ok=True)
import nbformat
from nbclient import NotebookClient
file=OUT/'ATER2B_Review.ipynb';n=nbformat.read(file,as_version=4)
NotebookClient(n,timeout=120,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(OUT)}}).execute()
nbformat.write(n,file);save('notebook_review_execution.json',dict(completed=now(),kernel='dssi-urban-crash',mode='saved-output review only',executed_code_cells=sum(c.cell_type=='code' for c in n.cells),error_outputs=sum(o.get('output_type')=='error' for c in n.cells if c.cell_type=='code' for o in c.get('outputs',[]))))
print('Clean saved-output Notebook review completed')
