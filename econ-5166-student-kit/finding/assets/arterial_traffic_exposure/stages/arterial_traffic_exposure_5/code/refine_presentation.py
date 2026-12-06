"""Unsealed ATER-5 presentation repair only; preserve prior PNG and Notebook bytes."""
from common5 import *
import shutil,nbformat

def main():
 assert not (D/'output_manifest.json').exists() and not (D/'evidence/CP16_presentation_revision.json').exists()
 old={}
 for name in ['figures/11_D_traffic_completeness.png','figures/15_case_evidence_matrix.png','ATER5_Review.ipynb']:
  p=D/name;q=D/'evidence/presentation_history'/name;q.parent.mkdir(parents=True,exist_ok=True)
  assert not q.exists();shutil.copyfile(p,q);old[name]=sha(p)
 plt=plots(D)
 fig,ax=plt.subplots(1,2,figsize=(10,4.8));dd=load(D/'case_D_actual_traffic_scopes.csv')
 ax[0].bar(['MAIN全範圍','其中STRICT'],[len(dd),int(dd.actual_STRICT_at_least_200m.sum())]);ax[0].set_ylabel('角色觀測列（非獨立樣本）')
 q=dd.groupby(['calendar_year','metric','window']).size().unstack();q.index=[str(y)+('\n普通機車' if 'MOTORCYCLE' in metric else '\n小型車') for y,metric in q.index]
 q.plot.bar(ax=ax[1],rot=0);ax[1].set(xlabel='年度／原生車種',ylabel='保存來源範圍列');ax[1].legend(title='固定窗')
 fig.suptitle('D：24筆MAIN，僅16筆原STRICT且有效長≥200m');fig.text(.01,.01,FOOT,fontsize=7);fig.tight_layout(rect=(0,.1,1,.94));fig.savefig(D/'figures/11_D_traffic_completeness.png',dpi=140);plt.close(fig)
 fig,ax=plt.subplots(figsize=(12,5));ax.axis('off')
 cells=[['A','空間敏感','全里差78可重現','道路分派仍以歧義為主\n10m選定候選差−1；20/30m差0'],
 ['B','背景限定','三項交通代理差異存在','AM全里背景反向\n未證同向／同車種道路關聯'],
 ['C1','混合證據','環境差及共享來源可追溯\n2024單年全里排序維持','仍有其他環境差異\n76日／年度組成及空間歧義'],
 ['D','樣本內描述','全里172接近保存條件平均\n24 MAIN／16 STRICT','不是控制組或低風險\n全里擬合不證道路機制']]
 tab=ax.table(cellText=cells,colLabels=['案例','證據資格','可支持','反證／限制'],cellLoc='left',loc='center',colWidths=[.06,.15,.36,.43]);tab.auto_set_font_size(False);tab.set_fontsize(11);tab.scale(1,4.2)
 fig.suptitle('四類案例互補；未建立交通活動與事故的直接關聯');fig.text(.01,.01,FOOT,fontsize=7);fig.tight_layout(rect=(0,.05,1,.94));fig.savefig(D/'figures/15_case_evidence_matrix.png',dpi=140);plt.close(fig)
 p=D/'ATER5_Review.ipynb';nb=nbformat.read(p,4)
 for c in nb.cells:
  if c.cell_type=='code':
   for name in old:
    if name.endswith('.png'):c.source=c.source.replace(old[name],sha(D/name))
   c.execution_count=None;c.outputs=[]
 nbformat.write(nb,p)
 save(D/'evidence/CP16_presentation_revision.json',dict(created=now(),prior_sha256=old,new_figure_sha256={n:sha(D/n) for n in old if n.endswith('.png')},
  change='Compact labels and wrapped zh-TW evidence cells only; all research CSVs / qualification unchanged',prior_bytes_preserved=True,next_step='Re-execute saved-output Review once for changed PNG hashes'))
 print('Two figure layout repairs; prior bytes preserved, Notebook prepared for saved-output refresh')
if __name__=='__main__':main()
