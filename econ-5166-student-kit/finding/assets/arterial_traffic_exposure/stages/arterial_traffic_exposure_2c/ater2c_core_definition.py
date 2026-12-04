"""Freeze named corridor anchors before calculating core-area coverage; no polygons."""
from ater2c_common import *
def main():
 p=OUT/'central_urban_definition_protocol.json'
 if p.exists():raise RuntimeError('Already frozen')
 definitions=[
 ('信義計畫區附近',{'信義路':['EI048','SI023','SI024','SI022'],'忠孝東路':['EI036','I010','EI114'],'基隆路':['EI036','SI011','EI048']}),
 ('東區商圈走廊候選',{'忠孝東路':['EI033','EI034','EI035'],'敦化南路':['EI034','EI046','EI056','EI082'],'復興南路':['EI033','EI040','EI045','EI055','EI112'],'光復南路':['EI041','EI047','EI035']}),
 ('南京東路金融商辦走廊候選',{'南京東路':['EI020','EI021','EI022','EI023','EI024','EI025','EI026']}),
 ('民生敦化北商辦走廊候選',{'敦化北路':['EI006','EI015','EI024','EI081']}),
 ('中山松江商辦走廊候選',{'中山北路':None,'松江路':['EI021','EI073','EI074','NI034']}),
 ('臺北車站西區都市核心走廊候選',{'忠孝西路':['EI027','EI028','EI029','I003','SI028'],'中華路':['EI027','EI118']}),
 ('大安文教住宅走廊候選',{'和平東路':['EI052','EI053','EI054','EI055','EI056','EI057'],'仁愛路':['EI038','EI039','EI040','EI041','SI006'],'敦化南路':['EI046','EI056','EI083']})]
 save(p.name,dict(created=now(),definitions=[dict(core_name=n,road_endpoint_code_sets=d) for n,d in definitions],rule='Both exact site-proxy endpoints must be in the listed corridor anchor set. Codes are only filters AFTER exact site/year identities are preserved. None=all previously reviewed named-corridor pairs; no physical-site join by code. No arbitrary area polygons; compatible fixed villages arise from retained original proxy edges, not administrative-district substitution.',land_use_context='Existing planning labels only, no official commercial/legal boundary or activity intensity claim. Full zoning detail is not sufficient to delimit these cores; use explicit corridor/village fallback authorized by user.',qualification_independent=True,accident_or_cluster_inputs=False))
 log('core_definition','FROZEN','Named road/endpoint planning definitions, before core coverage arithmetic. Not official polygons or outcome-selected boundaries.')
if __name__=='__main__':main()
