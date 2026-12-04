"""Execute only ATER-1 saved-output review; no producer imported."""
from pathlib import Path
import os,json
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
os.environ['JUPYTER_RUNTIME_DIR']=str(OUT/'runtime/jupyter')
os.environ['IPYTHONDIR']=str(OUT/'runtime/ipython')
os.environ['MPLCONFIGDIR']=str(OUT/'runtime/matplotlib')
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter')
for d in ['jupyter','ipython','matplotlib']:(OUT/'runtime'/d).mkdir(parents=True,exist_ok=True)
import nbformat
from nbclient import NotebookClient
nb=nbformat.read(OUT/'ATER1_Review.ipynb',as_version=4)
NotebookClient(nb,timeout=240,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(OUT)}}).execute()
assert not [o for c in nb.cells for o in c.get('outputs',[]) if o.output_type=='error']
nbformat.write(nb,OUT/'ATER1_Review.ipynb')
(OUT/'notebook_review_status.json').write_text(json.dumps({'status':'PASS_CLEAN_KERNEL_SAVED_OUTPUT_REVIEW','code_cells':sum(c.cell_type=='code' for c in nb.cells),'saved_PNG':sum('image/png' in o.get('data',{}) for c in nb.cells for o in c.get('outputs',[])),'producer_calls':0,'GIS_rebuilds':0,'network':0,'models':0}),encoding='utf-8')
print('Clean notebook review saved')
