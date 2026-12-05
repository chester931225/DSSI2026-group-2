"""Repair one missing font glyph in this new package only; no source calculations."""
from control import *
import os,csv
os.environ['MPLCONFIGDIR']=str(OUT/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

def main():
 assert not (OUT/'evidence/presentation_complete.json').exists()
 plt.rcParams['font.family']='Microsoft JhengHei';plt.rcParams['axes.unicode_minus']=False
 s=pd.read_csv(OUT/'village_length_threshold_sensitivity.csv');fig,ax=plt.subplots(figsize=(9,6))
 for ver,label in [('Base6','Base6'),('Expanded8','Expanded8'),('Urban_surface_candidate','Urban平面候選')]:
  r=s[(s.version==ver)&(s.metric=='ANY_NATIVE')&(s.comparison=='NATIVE_GEOMETRY')].sort_values('threshold_m');ax.plot(r.threshold_m,r.villages_456,marker='o',label=label)
 ax.set_xticks([10,50,100,200],['>10','>=50','>=100','>=200']);ax.set_xlabel('有效線聯集長度警示（m）；不是案例篩選門檻');ax.set_ylabel('里數／456');ax.legend()
 fig.suptitle('長度口徑敏感度；不依結果調整門檻',fontsize=14);fig.text(.02,.015,'來源：臺北市交工處既有調查；固定里界；© OpenStreetMap contributors (ODbL) | openstreetmap.org/copyright\n限定原生動作代理；灰色＝本有限資料無合格幾何／未審，不表示真實交通量為0。',fontsize=8)
 fig.tight_layout(rect=(0,.085,1,.94));fig.savefig(OUT/'figures/04_length_sensitivity.png',dpi=160);plt.close(fig)
 rr=rows(OUT/'figure_registry.csv')
 for r in rr:
  if r['figure']=='figures/04_length_sensitivity.png':r['sha256']=sha(OUT/r['figure'])
 with (OUT/'figure_registry.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
 p=OUT/'processing_attempt_log.json';log=load(p);log.append({'time':NOW,'phase':'presentation','correction':'Figure04 missing >= glyph changed to ASCII >= labels, same numeric data/thresholds. No research or qualification recomputation.'});p.write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 save('evidence/presentation_complete.json',{'created':NOW,'figure04_font_fixed':True,'data_changed':False})

if __name__=='__main__':main()
