"""Two presentation-only repairs after actual visual review; no fits/diagnostics."""
from unit65a_delivery import *

fig,ax=plt.subplots(figsize=(9,4));ax.bar(['F1：停止訊息且Score未達門檻','F2：支持精度限制（非唯一原因）'],[48,48],color=['#b65d33','#6687a1']);ax.set_ylim(0,60)
title(ax,'原48案：F1確認、F2支持證據；原因不互斥','不能相加為96案','模型數')
ax.text(.02,.98,'原line-search完整紀錄未保存，不能推定每次停止的唯一原因',transform=ax.transAxes,va='top',fontsize=9,bbox={'facecolor':'white','alpha':.9,'edgecolor':'none'})
save(fig,1,'failure-classes')
sp=read(ROOT/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');ix={v:i for i,v in enumerate(sp['village_id_order'])};coords=np.array(sp['representative_points_m'])
fig,axs=plt.subplots(1,3,figsize=(15,5));fig.subplots_adjust(left=.07,right=.84,bottom=.14,top=.9,wspace=.4)
bound=max(max(abs(effective(mid)[1]['residual_Pearson'])) for mid in PRIMARY)
for ax,mid in zip(axs,PRIMARY):
    m,a,p,_=effective(mid);c=coords[[ix[v] for v in a['sample_ids']]];sc=ax.scatter(c[:,0]/1000,c[:,1]/1000,c=a['residual_Pearson'],cmap='RdBu_r',vmin=-bound,vmax=bound,s=17);ax.set_aspect('equal');title(ax,mid,'EPSG3826 東向 km','北向 km')
cax=fig.add_axes([.89,.2,.015,.6]);fig.colorbar(sc,cax=cax,label='Pearson 殘差；原代表點，非面積插值')
fig.savefig(OUT/'10-residual-maps.png',dpi=150,bbox_inches='tight');plt.close(fig)
registry=read(OUT/'figure_registry.json')
for r in registry:r['SHA']=sha(OUT/r['path'])
write(OUT/'figure_registry.json',registry)
write(OUT/'visual_review.json',{'figures_reviewed':16,'actual_contact_sheets':'data/temp/unit65a_review/contact0.jpg and contact1.jpg; local QA, not delivery','fixes':['Log ticks use ASCII scientific notation, preventing missing U+2212 glyph','Figure01 note on white background above bars','Figure10 colorbar placed in separate axis outside map panels'],'data_or_numeric_changes':False,'fit_calls':0,'new_diagnostic_evaluations':0})
print('Presentation-only fixes01/10 saved;16 figure hashes refreshed')
