"""Execute only this package's saved CSV/image review with unchanged existing kernel."""
from common import *
import nbformat
from nbclient import NotebookClient
def main():
 assert not (O/'evidence/notebook_execution.json').exists()
 runtime=O/'runtime'
 for key,path in {'JUPYTER_PATH':K/'.venv/share/jupyter','JUPYTER_RUNTIME_DIR':runtime/'jupyter','IPYTHONDIR':runtime/'ipython','MPLCONFIGDIR':runtime/'matplotlib'}.items():path.mkdir(parents=True,exist_ok=True);os.environ[key]=str(path)
 os.environ['PYTHONDONTWRITEBYTECODE']='1';p=O/'ATER3_1C_Review.ipynb';n=nbformat.read(p,as_version=4);assert not any(c.get('outputs') for c in n.cells if c.cell_type=='code');NotebookClient(n,timeout=180,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(O)}}).execute();assert not any(x.get('output_type')=='error' for c in n.cells for x in c.get('outputs',[]));nbformat.write(n,p);save('evidence/notebook_execution.json',{'created':now(),'kernel':'dssi-urban-crash','executed_code_cells':sum(c.cell_type=='code' for c in n.cells),'errors':0,'scope':'Saved tables/images only, no raw source/GIS/research/network execution','security_disabled_or_config_changed':False});print('Saved-review notebook executed')
if __name__=='__main__':main()
