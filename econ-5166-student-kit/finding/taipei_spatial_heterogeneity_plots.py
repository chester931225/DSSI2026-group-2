"""Static, offline maps and charts for Unit 3.4."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.collections import LineCollection
from matplotlib.colors import Normalize, TwoSlopeNorm, to_rgba
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd

import taipei_spatial_heterogeneity_support as spatial

COLORS = {'缺失比例或資料': '#d8deea', '零有效分母': '#da986e', '地理不適用': '#f6eee8'}
STATUS = {'排除':'#ce6552','保留':'#26827a','缺失':'#d8deea','新增資格':'#2f9684',
          '失去資格':'#c7624c','兩年皆保留':'#4a5885','兩年皆排除':'#dddce2'}
LABEL = spatial.previous.ABBR | {'observed_accident_count':'觀測事故（起）','min_A1':'A1 最小有效分母（起）',
         'min_A2':'A2 最小有效分母（起）','population_density':'設籍人口密度（人/km²）',
         'elderly_ratio':'65 歲以上比例','children_ratio':'0–14 歲比例','osm_road_density':'道路密度（km/km²）',
         'osm_major_road_ratio':'主要道路長度比例','residential_observed_share':'辨識住宅區 / A',
         'commercial_observed_share':'辨識商業區 / A','industrial_observed_share':'辨識工業區 / A',
         'educational_observed_share':'辨識文教區 / A','park_green_observed_share':'辨識公園綠地 / A',
         'identified_zoning_coverage_share':'可靠辨識 I/A','uncertain_union_share':'不確定 Q/A',
         'injuries_observed_sum':'受傷觀測和（人）','mean_injuries_per_accident':'每起平均受傷（人/起）',
         'mean_annual_observed_accidents_per_fixed_km2':'年均固定地理密度（起/km²/年）',
         'fatalities_source_observed_sum':'原死亡欄觀測和（人）','fatalities_2_30d_observed_sum':'2–30 日死亡欄觀測和（人）'}
PUBLICATION = [
    ('01-framework','固定行政里、行政區及兩種接觸判定'),
    ('02-pooled-ratios','十項合併期比例'),
    ('03-intersection','寬鬆及嚴格路口'),
    ('04-district-profiles','行政區等權及分母加權比例'),
    ('05-district-variance','區內及區間描述性變異'),
    ('06-denominators','事故數、分母及極小分母里'),
    ('07-selection-pooled','合併期門檻地圖'),
    ('08-selection-2024','2024 獨立門檻地圖'),
    ('09-selection-2025','2025 描述性門檻地圖'),
    ('10-selection-coverage','各區與全市面積、事故保留率'),
    ('11-weights','空間鄰居數與 Queen 孤立里'),
    ('12-moran-comparison','權重、年度及配對規格的 Moran I'),
    ('13-lags','五項 Moran 散點圖'),
    ('14-threshold-moran','低分母門檻與 Moran I'),
    ('15-s1-minus-s0','S1−S0 逐里差值'),
    ('16-s2-minus-s0','S2−S0 歷史規格固定地理展示'),
    ('17-s3-minus-s0','S3−S0 歷史規格固定地理展示'),
    ('18-year-levels','主要事故比例年度對照'),
    ('19-year-deltas','年度逐里差值'),
    ('20-year-eligibility','年度門檻資格轉移'),
    ('21-external','B1 人口及 B3 道路環境'),
    ('22-zoning','B2 辨識分區及品質指標'),
    ('23-burden','C 觀測負擔及分立死亡欄'),
]


class Figures:
    def __init__(self, root, geography):
        font = Path('C:/Windows/Fonts/msjh.ttc')
        if font.is_file():
            font_manager.fontManager.addfont(font)
            plt.rcParams['font.family'] = [font_manager.FontProperties(fname=font).get_name(),'DejaVu Sans']
        plt.rcParams.update({'axes.unicode_minus':False,'font.size':11,'figure.facecolor':'white',
                             'axes.spines.top':False,'axes.spines.right':False})
        self.out = Path(root)/spatial.ASSETS
        self.out.mkdir(parents=True,exist_ok=True)
        self.geo = geography
        self.district = geography[['district','geometry']].dissolve(by='district')
        self.paths = []
        self.scales = {}
        # Keep the GeoPandas polygon paths, including rings, in their verified order.
        canvas, ax = plt.subplots()
        geography.geometry.plot(ax=ax)
        self.paths_geo = ax.collections[0].get_paths()
        self.path_rows = np.repeat(np.arange(len(geography)), [len(list(g.geoms)) if g.geom_type=='MultiPolygon' else 1 for g in geography.geometry])
        assert len(self.paths_geo)==len(self.path_rows)
        plt.close(canvas)

    def base(self, ax, colors, title):
        from matplotlib.collections import PatchCollection
        from matplotlib.patches import PathPatch

        polygons = PatchCollection([PathPatch(p) for p in self.paths_geo],facecolors=np.asarray(colors)[self.path_rows],
                                   edgecolor='#f8fafc',linewidth=.25)
        ax.add_collection(polygons)
        self.district.boundary.plot(ax=ax,color='#34465d',linewidth=.58)
        xmin,ymin,xmax,ymax = self.geo.total_bounds
        ax.set(xlim=(xmin-500,xmax+500),ylim=(ymin-450,ymax+450),aspect='equal',title=title)
        ax.set_axis_off()

    def numeric(self, fig, ax, values, title, units, bounds=None, denominator=None, key=None, cmap='viridis'):
        vals = np.asarray(values,dtype=float)
        finite = np.isfinite(vals)
        lo,hi = bounds if bounds is not None else (0.,float(np.nanmax(vals))) if finite.any() else (0.,1.)
        hi = hi if hi>lo else lo+1
        norm = TwoSlopeNorm(vmin=lo,vcenter=0,vmax=hi) if lo<0<hi else Normalize(lo,hi)
        sm = plt.cm.ScalarMappable(norm=norm,cmap=cmap)
        colors = sm.to_rgba(np.where(finite,vals,lo))
        colors[~finite] = to_rgba(COLORS['缺失比例或資料'])
        if denominator is not None:
            zero = (np.asarray(denominator,dtype=float)==0) & ~finite
            colors[zero] = to_rgba(COLORS['零有效分母'])
        self.base(ax,colors,f'{title}  |  n={finite.sum()}')
        fig.colorbar(sm,ax=ax,shrink=.58,pad=.015,aspect=20,label=units)
        self.scales[key or title] = {'min':float(lo),'max':float(hi),'units':units,'cmap':cmap,'valid_N':int(finite.sum())}

    def discrete(self, ax, values, title, palette=STATUS):
        self.base(ax,[to_rgba(palette[v]) for v in values],title)

    def finish(self, name, fig, title, note='', maps=False, legend=None):
        fig.suptitle(title,fontsize=17,y=.985)
        if legend:
            fig.legend(handles=[Patch(facecolor=color,label=label) for label,color in legend.items()],loc='lower center',
                       bbox_to_anchor=(.5,.037),ncol=min(5,len(legend)),frameon=False,fontsize=10)
        source = spatial.MAP_SOURCE if maps else 'Chapter 2 Mode A ＋本單元空間診斷'
        unit = '｜觀察單位 行政里' if maps else ''
        fig.text(.02,.012,f'{source}{unit}。{note}',ha='left',fontsize=9,color='#36465c')
        fig.tight_layout(rect=(.012,.075 if legend else .04,.99,.945))
        path = self.out/f'{name}.png'
        fig.savefig(path,dpi=120,bbox_inches='tight',pad_inches=.17)
        self.paths.append(path)
        plt.close(fig)


def plots(root, geography, groups, tables, weights):
    fx = Figures(root,geography)
    ids = geography.index
    pool = groups['S0','Pooled']; years = {p:groups['S0',p] for p in ('2024','2025')}
    metadata = tables['metadata']
    names = [r['feature'] for r in metadata['ratio_contracts']]
    den = {r['feature']:r['denominator'] for r in metadata['ratio_contracts']}
    to_num = spatial.array
    main_masks = {(r['period'],r['policy'],r['threshold']):ids.isin(r['retained_ids']) for r in tables['selection']}
    changes = pd.DataFrame(tables['deltas'])
    xy = np.array(weights['representative_points_m']); positions = dict(zip(ids,xy))
    ths=spatial.THRESHOLDS

    fig,axes=plt.subplots(1,2,figsize=(12,5.6))
    districts = fx.district.index.tolist()
    colors=dict(zip(districts,plt.colormaps['tab20'](np.linspace(0,1,len(districts)))))
    fx.base(axes[0],[colors[x] for x in geography.district],'456 里 / 12 區')
    for d,p in fx.district.representative_point().items():
        axes[0].text(p.x,p.y,d,ha='center',va='center',fontsize=9,bbox={'fc':'white','alpha':.8,'ec':'none','pad':1})
    fx.base(axes[1],[to_rgba('#e6ebf0')]*len(ids),'代表點連線：接觸與正面積重疊')
    for kind,col in [('line','#62798d'),('point','#d09638'),('overlap','#b83758'),('intersects_zero_area_without_touches','#772d83')]:
        axes[1].add_collection(LineCollection([[positions[i],positions[j]] for i,j in weights['pair_classification'][kind]],
                                             colors=col,linewidths=.53,alpha=.8))
    fx.finish('01-framework',fig,'臺北市固定行政框架與鄰接品質','共同固定展示框架；跨年度法定快照尚未認證。',True,
              {'共同邊界':'#62798d','點接觸':'#d09638','正面積重疊':'#b83758','零面積數值交集':'#772d83'})

    fig,axes=plt.subplots(2,5,figsize=(18,8.5))
    for ax,n in zip(axes.flat,names):
        fx.numeric(fig,ax,to_num(pool[n]),LABEL[n],'比例',(0,1),to_num(pool[den[n]]),f'Pooled/{n}')
    fx.finish('02-pooled-ratios',fig,'S0 2024–2025｜事故組成比例','共同 0–1 色階，色階下端代表有效零。',True,COLORS)

    fig,axes=plt.subplots(1,3,figsize=(14,5.6))
    broad,strict=spatial.BROAD,spatial.STRICT
    for ax,n in zip(axes[:2],[broad,strict]):
        fx.numeric(fig,ax,to_num(pool[n]),LABEL[n],'比例',(0,1),to_num(pool[den[n]]),f'Intersection/{n}')
    fx.numeric(fig,axes[2],to_num(pool[broad]-pool[strict])*100,'寬鬆減嚴格','百分點',(0,100),key='Intersection/delta',cmap='magma')
    fx.finish('03-intersection',fig,'S0 2024–2025｜路口定義對地理分布的影響','兩種定義共用有效分母；旗標中寬鬆包含嚴格。',True,COLORS)

    f=pd.DataFrame(tables['district_profiles']); f=f[f.period=='Pooled']
    fig,axes=plt.subplots(1,2,figsize=(15,6.5))
    for ax,key,title in zip(axes,['mean','weighted'],['里等權平均','事故分母加權']):
        d=f.pivot(index='district',columns='feature',values=key).loc[districts,names]
        m=ax.imshow(d,aspect='auto',vmin=0,vmax=1,cmap='Blues')
        ax.set(yticks=range(len(d)),yticklabels=d.index,xticks=range(len(names)),xticklabels=[LABEL[n] for n in names],title=title)
        ax.tick_params(axis='x',labelrotation=42)
        for i,j in np.ndindex(d.shape):
            x=d.iloc[i,j]; ax.text(j,i,f'{x:.0%}',ha='center',va='center',fontsize=8,color='white' if x>.62 else '#213449')
        fig.colorbar(m,ax=ax,shrink=.58,label='比例')
    fx.finish('04-district-profiles',fig,'S0 2024–2025｜臺北市十二行政區事故特徵')

    d=pd.DataFrame(tables['decomposition']); y=np.arange(len(d))
    fig,ax=plt.subplots(figsize=(10,5.5))
    ax.barh(y,1-d.between_share,label='區內 SS',color='#3d7c9f'); ax.barh(y,d.between_share,left=1-d.between_share,label='區間 SS',color='#d49d55')
    ax.set(yticks=y,yticklabels=[LABEL[n] for n in d.feature],xlim=(0,1),xlabel='占總平方和比例'); ax.invert_yaxis()
    ax.xaxis.set_major_formatter(PercentFormatter(1))
    fx.finish('05-district-variance',fig,'S0 2024–2025｜行政區內與區間變異拆解','行政里等權；區間平方和以有效里數加權。',
              legend={'區內 SS':'#3d7c9f','區間 SS':'#d49d55'})

    fig,axes=plt.subplots(1,3,figsize=(14,5.7))
    sets=metadata['candidate_sets']
    minima = {p:pool[[den[n] for n in sets[p]]].min(axis=1,skipna=False) for p in ('A1','A2')}
    for ax,n,vals in zip(axes,[spatial.COUNT,'min_A1','min_A2'],[pool[spatial.COUNT],*minima.values()]):
        fx.numeric(fig,ax,to_num(vals),LABEL[n],'起',(0,float(pool[spatial.COUNT].max())),key=f'Denominator/{n}',cmap='cividis')
        extreme = np.flatnonzero(vals.between(1,4))
        ax.scatter(xy[extreme,0],xy[extreme,1],s=30,facecolors='none',edgecolors='#c12b51',linewidths=1.4,zorder=5)
        for village,offset in [('6300300037',(9,-10)),('6301100044',(8,11))]:
            ax.annotate(geography.at[village,'village'],positions[village],xytext=offset,textcoords='offset points',fontsize=8,
                        color='#90223c',arrowprops={'arrowstyle':'-','color':'#90223c','linewidth':.65})
    fx.finish('06-denominators',fig,'S0 2024–2025｜觀測事故及最小有效分母','圓圈為 1–4；全年零有效分母與 1–4 的里碼另見統計表。',True,COLORS)

    for period,suffix in [('Pooled','07-selection-pooled'),('2024','08-selection-2024'),('2025','09-selection-2025')]:
        shared=all(np.array_equal(main_masks[period,'A1',t],main_masks[period,'A2',t]) for t in ths)
        policies=['A1'] if shared else ['A1','A2']
        fig,axes=plt.subplots(len(policies),6,figsize=(17,4.6*len(policies)),squeeze=False)
        for pi,policy in enumerate(policies):
            for ax,t in zip(axes[pi],ths):
                mask=main_masks[period,policy,t]
                label='A1/A2' if shared else policy
                fx.discrete(ax,np.where(mask,'保留','排除'),f'{label} {t} 起以上｜{mask.sum()} 里')
        fx.finish(suffix,fig,f'S0 {period}｜最小有效分母資格','0 為完整有效比例的無額外門檻。',True,{x:STATUS[x] for x in ('保留','排除')})

    d=pd.DataFrame(tables['selection_district']); d=d[(d.period=='Pooled')&(d.policy=='A2')]
    s=pd.DataFrame(tables['selection']); s=s[(s.period=='Pooled')&(s.policy=='A2')]
    fig,axes=plt.subplots(1,3,figsize=(16,6.2))
    for ax,key,title in zip(axes[:2],['village_share','accident_share'],['各區里數保留率','各區事故保留率']):
        m=d.pivot(index='district',columns='threshold',values=key).loc[districts,ths]
        im=ax.imshow(m,aspect='auto',vmin=0,vmax=1,cmap='YlGnBu'); fig.colorbar(im,ax=ax,label='比例',shrink=.59)
        ax.set(yticks=range(len(districts)),yticklabels=districts,xticks=range(len(ths)),xticklabels=ths,xlabel='最低分母',title=title)
        for i,j in np.ndindex(m.shape):
            value=m.iloc[i,j]; ax.text(j,i,f'{value:.0%}',ha='center',va='center',fontsize=8,color='white' if value>.75 else '#243349')
    for key,label in [('area_share','固定里面積'),('village_share','里數'),('accident_share','事故數')]:
        axes[2].plot(s.threshold,s[key],marker='o',label=label)
    axes[2].set(xlabel='最低分母',ylim=(0,1.05),title='全市三種保留率',xticks=ths); axes[2].yaxis.set_major_formatter(PercentFormatter(1))
    axes[2].legend(frameon=False,loc='lower left')
    fx.finish('10-selection-coverage',fig,'S0 2024–2025／A2｜樣本保留與地理涵蓋','面積為固定里的面積加總；分母套用前後皆維持原有里界。')

    fig,axes=plt.subplots(1,4,figsize=(16,5.4))
    for ax,(name,edges) in zip(axes,weights['undirected_edges'].items()):
        counts=pd.Series(np.asarray(edges).ravel()).value_counts().reindex(ids,fill_value=0)
        fx.numeric(fig,ax,to_num(counts),name,'鄰居數',key=f'Weight/{name}',cmap='plasma')
        zero=counts.eq(0).to_numpy(); ax.scatter(xy[zero,0],xy[zero,1],facecolors='white',edgecolor='#942245',s=26,zorder=5)
    fx.finish('11-weights',fig,'固定分析框架｜空間鄰居數','空心圓標示孤立里；各權重原始邊及元件另有完整表。',True)

    m=pd.DataFrame(tables['moran']); m['sample']=m.spec+'/'+m.period
    fig,axes=plt.subplots(1,2,figsize=(14,6))
    for ax,mask,columns,title in [(axes[0],m['sample']=='S0/Pooled','weight','S0 合併期的權重敏感度'),
                                   (axes[1],m.weight=='Queen','sample','Queen 的年度及規格敏感度')]:
        chosen=m[mask].pivot(index='feature',columns=columns,values='I').reindex(names)
        h=ax.imshow(chosen,aspect='auto',vmin=-.5,vmax=.5,cmap='RdBu'); fig.colorbar(h,ax=ax,shrink=.68,label='Moran I')
        ax.set(yticks=range(len(names)),yticklabels=[LABEL[n] for n in names],xticks=range(len(chosen.columns)),
               xticklabels=chosen.columns,title=title); ax.tick_params(axis='x',rotation=32)
        for i,j in np.ndindex(chosen.shape):
            number=chosen.iloc[i,j]; ax.text(j,i,f'{number:.3f}',ha='center',va='center',fontsize=8,color='white' if abs(number)>.28 else '#172b45')
    fx.finish('12-moran-comparison',fig,'全域 Moran I｜主分析與敏感度','空間權重先取有效樣本誘導子圖，排除孤立里後列標準化。')

    fig,axes=plt.subplots(2,3,figsize=(13,8.5))
    for ax,lag in zip(axes.flat,tables['lags']):
        x=np.asarray(lag['x'])-lag['center']; y=np.asarray(lag['lag'])-lag['center']
        bounds=np.array([x.min(),x.max()]); ax.scatter(x,y,s=10,alpha=.56,color='#286d87'); ax.plot(bounds,bounds*lag['slope'],color='#c05c59')
        ax.axhline(0,color='#9aaabc',lw=.6); ax.axvline(0,color='#9aaabc',lw=.6)
        ax.set(title=f"{LABEL[lag['feature']]}｜I={lag['slope']:.3f}，n={len(x)}",xlabel='里比例減全樣本均值',ylabel='相鄰平均減全樣本均值')
    axes.flat[-1].set_axis_off()
    fx.finish('13-lags',fig,'S0 2024–2025／Queen｜Moran 散點','直線為通過原點斜率，已核對 S_W = n 及同一中心。')

    t=pd.DataFrame(tables['threshold_moran']); t=t[(t.weight=='Queen')&(t.policy=='A2')]
    fig,axes=plt.subplots(1,2,figsize=(14,6),sharey=True)
    for ax,period in zip(axes,['Pooled','2024']):
        for n,h in t[t.period==period].groupby('feature',sort=False):
            ax.plot(h.threshold,h.I,marker='o',ms=3,lw=1.1,label=LABEL[n])
        ax.axhline(0,color='#8798ab',lw=.6); ax.set(xticks=ths,title=f'S0 {period}',xlabel='最低有效分母（起）',ylabel='Moran I')
    axes[-1].legend(ncol=2,fontsize=8,frameon=False,loc='best')
    fx.finish('14-threshold-moran',fig,'Queen／A2｜候選門檻的空間自相關','Pooled 與 2024 各自計算；保留圖為原鄰接圖的誘導子圖。')

    delta_columns=names+[spatial.COUNT,'min_A1','min_A2']
    maxdelta = changes[changes.comparison.isin(['S1-S0','S2-S0','S3-S0'])].groupby('feature').absolute.max().to_dict()
    for comparison,suffix in [('S1-S0','15-s1-minus-s0'),('S2-S0','16-s2-minus-s0'),('S3-S0','17-s3-minus-s0'),('2025-2024','19-year-deltas')]:
        fig,axes=plt.subplots(3,5,figsize=(18,12.1))
        current=changes[changes.comparison==comparison]
        for ax,n in zip(axes.flat,delta_columns):
            group=current[current.feature==n].set_index('village_id').reindex(ids)
            pp=100 if n in names else 1
            maxabs=max(1e-6,(maxdelta[n] if comparison!='2025-2024' else group.absolute.max())*pp)
            fx.numeric(fig,ax,group.delta.to_numpy()*pp,LABEL[n],'百分點' if pp==100 else '起',(-maxabs,maxabs),key=f'{comparison}/{n}',cmap='RdBu_r')
        for ax in list(axes.flat)[len(delta_columns):]: ax.set_axis_off()
        title='S0｜2025 減 2024' if comparison=='2025-2024' else f'2024–2025｜{comparison}'
        note='共同里碼將歷史規格數值置於固定展示地理。' if comparison.startswith(('S2','S3')) else '缺任一年或任一規格的比例差保留缺失。'
        fx.finish(suffix,fig,title,note,True,COLORS)

    fig,axes=plt.subplots(2,5,figsize=(18,8.6))
    for ri,period in enumerate(years):
        frame=years[period]
        for ax,n in zip(axes[ri],spatial.LAG_FEATURES):
            fx.numeric(fig,ax,to_num(frame[n]),f'{period} {LABEL[n]}','比例',(0,1),to_num(frame[den[n]]),f'{period}/{n}')
    fx.finish('18-year-levels',fig,'S0｜主要事故比例跨年度對照','共同色階；公館里 2025 為零有效分母。',True,COLORS)

    fig,axes=plt.subplots(1,6,figsize=(17,4.65))
    transitions=['兩年皆排除','新增資格','失去資格','兩年皆保留']
    policy_shared=all(np.array_equal(main_masks[p,'A1',t],main_masks[p,'A2',t]) for p in ('2024','2025') for t in ths)
    for ax,t in zip(axes,ths):
        old=main_masks['2024','A2',t]; new=main_masks['2025','A2',t]
        fx.discrete(ax,np.take(transitions,2*old.astype(int)+new.astype(int)),f'{t} 起以上｜變動 {(new^old).sum()} 里')
    fx.finish('20-year-eligibility',fig,f'S0 2024 至 2025｜{"A1/A2" if policy_shared else "A2"} 資格轉移',
              '區分兩年都有資格及年度單向變動。',True,{x:STATUS[x] for x in transitions})

    external=tables['external_fields']
    fig,axes=plt.subplots(1,5,figsize=(18,4.8))
    for ax,n in zip(axes,external[:5]):
        is_ratio=n.endswith('ratio'); fx.numeric(fig,ax,to_num(pool[n]),LABEL[n],'比例' if is_ratio else '密度',
                                                (0,1) if is_ratio else None,key=f'External/{n}')
    fx.finish('21-external',fig,'S0 2024–2025 固定地理｜B1 人口及 B3 OSM 道路','人口為設籍，OSM 為既有版本路網；2026 MRT 為另列補充快照。',True,COLORS)

    fig,axes=plt.subplots(2,4,figsize=(15,8.3))
    for ax,n in zip(axes.flat,external[5:]):
        fx.numeric(fig,ax,to_num(pool[n]),LABEL[n],'固定面積比例',(0,1),key=f'Zoning/{n}')
    axes.flat[-1].set_axis_off()
    fx.finish('22-zoning',fig,'S0 2024–2025 固定地理｜B2 分區辨識與品質','A 為固定里總面積；I=0 表示無可靠辨識面積。計畫分區與實際土地使用定義有別。',True,COLORS)

    fig,axes=plt.subplots(2,3,figsize=(13.5,8.6))
    for ax,n in zip(axes.flat,spatial.C_FIELDS):
        unit='起' if n==spatial.COUNT else '起/km²/年' if 'km2' in n else '人/起' if 'mean_' in n else '人'
        denom=to_num(pool.injuries_valid_accident_count) if n=='mean_injuries_per_accident' else None
        fx.numeric(fig,ax,to_num(pool[n]),LABEL[n],unit,denominator=denom,key=f'Burden/{n}',cmap='magma')
    fx.finish('23-burden',fig,'S0 2024–2025｜事故觀測與傷亡欄位','原死亡欄與 2–30 日死亡欄分列；死亡與受傷缺失與 R20 差異另有稽核；缺交通暴露量。',True,COLORS)
    tables['map_scales']=fx.scales
    tables['figures']=[{'file':f'{stem}.png','title':title} for stem,title in PUBLICATION]
    return sorted(fx.paths)
