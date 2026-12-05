"""Repair three new figure glyph/layout issues only; preserve first render."""
from common import *
import os,shutil
os.environ['MPLCONFIGDIR']=str(D/'runtime/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager,colors
import geopandas as gpd

def main():
 assert not (D/'evidence/figure_refinement.json').exists()
 names=['07_raw_residual_maps.png','09_quality_background_crosswalk.png','10_environment_model_gaps.png'];proof=[]
 folder=D/'evidence/figure_drafts';folder.mkdir(parents=True,exist_ok=True)
 for n in names:
  p=D/'figures'/n;shutil.copyfile(p,folder/n);proof.append({'figure':n,'initial_sha256':sha(p),'preserved':'evidence/figure_drafts/'+n})
 plt.rcParams.update({'font.family':[font_manager.FontProperties(fname='C:/Windows/Fonts/msjh.ttc').get_name(),'DejaVu Sans'],
  'axes.unicode_minus':False,'font.size':10,'figure.dpi':130})
 m=load_master();g=gpd.read_file(K/'data/raw/G97_A_CAVLGE_P.shp');g['village_id']=g.CPTVID.astype(str);g=g.merge(m,on='village_id',validate='one_to_one')
 foot='既有臺北市事故／交工處調查及固定456里；©OpenStreetMap contributors／ODbL。指定日原生代理不是完整交通暴露；未取得資格不是零流量。'
 labels={'RD':'道路密度km/km²','MR':'原Base6主要道路比例','JF':'普通交會節點/相容道路km',
  'observed_accident_count':'兩年觀測事故件數','raw_residual':'觀測 - 條件平均事故件數','observed_to_fitted_ratio':'觀測/條件平均'}
 fig=plt.figure(figsize=(12,9));axes=[fig.add_axes([.02,.20,.47,.72]),fig.add_axes([.51,.20,.47,.72])]
 bound=float(m.raw_residual.abs().max());norm=colors.TwoSlopeNorm(vmin=-bound,vcenter=0,vmax=bound)
 for ax,mask,title in [(axes[0],pd.Series(True,index=g.index),'全456：觀測 - 條件平均'),(axes[1],g.updated_114_flag,'固定114候選：觀測 - 條件平均')]:
  g.plot(ax=ax,color='#ececec',edgecolor='#c9c9c9',linewidth=.15);g.loc[mask].plot(column='raw_residual',ax=ax,cmap='RdBu_r',norm=norm)
  ax.set_title(title);ax.set_axis_off()
 cax=fig.add_axes([.24,.115,.52,.025]);fig.colorbar(plt.cm.ScalarMappable(norm=norm,cmap='RdBu_r'),cax=cax,orientation='horizontal',label='事故件數差；不是超額風險或因果效果')
 fig.suptitle('Raw Residual地圖：兩面板使用同一連續色階',fontsize=14);fig.text(.015,.012,foot,fontsize=8)
 fig.savefig(D/'figures'/names[0],dpi=140);plt.close(fig)
 fig,axes=plt.subplots(1,3,figsize=(15,5))
 for ax,col in zip(axes,['observed_accident_count','raw_residual','observed_to_fitted_ratio']):
  data=[m.loc[m.updated_114_flag&m['updated_Q'+str(q)],col] for q in range(1,8)]
  ax.boxplot(data,tick_labels=[f'Q{q}\nn={len(data[q-1])}' for q in range(1,8)]);ax.set_title(labels[col]);ax.set_ylabel('固定114內資格群體分布')
 fig.suptitle('Q1-Q7可重疊，不能相加；Q5/Q6不代表統計獨立',fontsize=14);fig.text(.015,.012,foot,fontsize=8);fig.tight_layout(rect=(0,.06,1,.93));fig.savefig(D/'figures'/names[1],dpi=140);plt.close(fig)
 fig,axes=plt.subplots(2,3,figsize=(14,8))
 for i,y in enumerate(['raw_residual','observed_to_fitted_ratio']):
  for j,x in enumerate(['RD','MR','JF']):
   ax=axes[i,j]
   for flag,label,color in [(False,'其餘342','#b3b3b3'),(True,'更新114','#9e3c77')]:
    a=m.loc[m.updated_114_flag.eq(flag)];ax.scatter(a[x],a[y],s=12,alpha=.6,label=label,color=color)
   ax.set_xlabel(labels[x]);ax.set_ylabel(labels[y]);ax.axhline(0 if y=='raw_residual' else 1,color='black',lw=.7,ls='--')
 axes[0,0].legend(fontsize=8);fig.suptitle('都市環境與模型差異的描述性散點；不擬合趨勢或解釋交通因果效果',fontsize=14)
 fig.text(.015,.012,foot,fontsize=8);fig.tight_layout(rect=(0,.06,1,.93));fig.savefig(D/'figures'/names[2],dpi=140);plt.close(fig)
 for r in proof:r['final_sha256']=sha(D/'figures'/r['figure'])
 save(D/'evidence/figure_refinement.json',{'reason':'First-render U+2212 glyph missing; residual-map colorbar overlaps polygon extent. ASCII minus/font fallback and dedicated colorbar axes; no values/normalization/sample changed',
   'files':proof,'no_original_source_changes':True,'no_new_GIS_overlay':True})
 print('Refined3figures; first renders retained')

if __name__=='__main__':main()
