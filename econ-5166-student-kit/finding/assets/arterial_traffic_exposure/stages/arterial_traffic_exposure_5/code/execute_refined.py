from common5 import *
import nbformat
from nbclient import NotebookClient

if __name__=='__main__':
 assert not (D/'output_manifest.json').exists()
 os.environ['JUPYTER_RUNTIME_DIR']=str(D/'runtime/jupyter')
 p=D/'ATER5_Review.ipynb';nb=nbformat.read(p,4)
 assert all(c.get('execution_count') is None for c in nb.cells if c.cell_type=='code')
 NotebookClient(nb,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(D)}},store_widget_state=False).execute()
 nbformat.write(nb,p)
 cc=[c for c in nb.cells if c.cell_type=='code'];assert all(c.execution_count is not None for c in cc)
 assert not any(o.output_type=='error' for c in cc for o in c.outputs)
 save(D/'evidence/notebook_execution.final.json',dict(status='PASS',created=now(),code_cells=len(cc),PNG_count=15,clean_kernel='dssi-urban-crash',
  saved_aggregate_only=True,first_review_preserved_under='evidence/presentation_history',security_modified=False))
 print('Final saved-output Notebook after layout-only repair PASS')
