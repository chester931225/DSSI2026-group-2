"""Source-metadata-only local PBF search envelope, before path qualification."""
from ater2c_common import *
from pyproj import Transformer
p=OUT/'central_local_extract_bounds.json';assert not p.exists()
selection=rows(OUT/'central_corridor_selection.csv');ss={r['site_proxy'] for r in selection};nn=[r for r in rows(A1/'original_node_candidate_inventory.csv') if r['site_proxy'] in ss];xx=[float(n['x']) for n in nn];yy=[float(n['y']) for n in nn];box=[min(xx)-150,min(yy)-150,max(xx)+150,max(yy)+150];tr=Transformer.from_crs(3826,4326,always_xy=True);ll=tr.transform(box[0],box[1]);ur=tr.transform(box[2],box[3]);save(p.name,dict(created=now(),EPSG3826_bbox=box,lonlat_bbox=[*ll,*ur],bound_basis='All frozen selected original Node candidate envelopes +150m, metadata only; bounds are read search extent, not station coordinate or core-area polygon',selected_site_proxies=sorted(ss),original_candidate_node_count=len(nn)))
print(read(p))
