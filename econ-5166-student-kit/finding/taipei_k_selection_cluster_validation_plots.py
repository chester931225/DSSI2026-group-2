"""Render the Unit 4.2 model diagnostics from the machine-readable artifacts."""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd
from matplotlib import font_manager as fm

import taipei_k_selection_cluster_validation_support as study

s, OUT = study.s, study.OUT
PIPES = ['B-M03', 'B-M04', 'A-M03', 'A-M04']
COLORS = ['#287c81', '#8257a0', '#12519b', '#b45315']
KS = range(2, 9)
FEATURES = ['早尖峰', '晚尖峰', '深夜', '週末', '路口附近', '追撞', '側撞', '人車代理']


def config():
    font = next((p for p in fm.fontManager.ttflist if p.name in ['Microsoft JhengHei', 'Noto Sans CJK TC', 'Microsoft YaHei']), None)
    if font is None:
        local = Path('C:/Windows/Fonts/msjh.ttc')
        if local.is_file():
            fm.fontManager.addfont(local)
            font = fm.FontProperties(fname=local)
    plt.rcParams.update({'font.family': font.get_name() if hasattr(font, 'get_name') else font.name if font is not None else 'sans-serif',
                        'axes.unicode_minus': False, 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
                        'axes.grid': True, 'grid.alpha': .20, 'savefig.dpi': 145, 'figure.facecolor': '#ffffff'})


def begin(nr, nc, figure_size, title, subtitle):
    fig, axs = plt.subplots(nr, nc, figsize=figure_size, layout='constrained', squeeze=False)
    fig.suptitle(title+'\n'+subtitle, x=.5, fontsize=13, fontweight='bold')
    return fig, list(axs.ravel())


def mark_k(ax, include_null=False):
    ax.set_xticks(range(1 if include_null else 2, 9))
    ax.set_xlabel('K')


def series(ax, x, y, pipe, **kwargs):
    ax.plot(x, y, color=COLORS[PIPES.index(pipe)], label=pipe, marker='o', markersize=4.5, **kwargs)


def finish(fig, out, name):
    path = out / name
    fig.savefig(path, facecolor='white')
    plt.close(fig)
    return name


def draw(root):
    out = Path(root) / OUT
    config()
    metrics = s.read(out / 'k_selection_metrics.json')
    choices = s.read(out / 'candidate_k_shortlist.json')['pipelines']
    rows = metrics['models']
    df = pd.read_csv(out / 'k_search_cluster_assignments.csv.gz', dtype={'village_id': str})
    captions = 'B 為 2024，A 為 2024–2025 合併。每組 456 里，S0／T0／A1。'
    files = []

    fig, axs = begin(2, 3, (14, 7), '群數與群內平方距離', captions+' 分別使用 M03／M04 原尺度。')
    for ax, field, title in zip(axs, ['inertia', 'normalized_inertia', 'inertia_reduction', 'partition_share', 'delta_r', 'delta_relative_previous'],
                                ['原始 Inertia', '相對於 K=1 的 Inertia', '相對 K=1 的累積下降', '群間變異占比 BSS/TSS', '邊際改善 ΔW / W(1)', '邊際改善占前一 K 的 Inertia']):
        for pipe in PIPES:
            values = metrics['curves'][pipe]['points']
            series(ax, [r['k'] for r in values], [r[field] for r in values], pipe)
        if field != 'inertia':
            ax.yaxis.set_major_formatter(mtick.PercentFormatter(1))
        mark_k(ax, True)
        ax.set_title(title)
    axs[0].legend(ncol=2)
    files.append(finish(fig, out, '01-inertia-marginal.png'))

    fig, axs = begin(2, 2, (11, 7), '內部評估指標隨群數變化', captions+' 各模型使用自身擬合空間。')
    for ax, fetch, title in zip(
            axs, [lambda d: d['silhouette']['mean'], lambda d: d['ch'], lambda d: d['db'], lambda d: d['silhouette']['negative_share']],
            ['平均 Silhouette（較高）', 'Calinski–Harabasz（較高）', 'Davies–Bouldin（較低）', '負 Silhouette 占比']):
        for pipe in PIPES:
            series(ax, KS, [fetch(rows[f'{pipe}-K{k}']) for k in KS], pipe)
        ax.set_title(title)
        mark_k(ax)
    axs[-1].yaxis.set_major_formatter(mtick.PercentFormatter(1))
    axs[0].legend(ncol=2)
    files.append(finish(fig, out, '02-native-internal-validation.png'))

    for route in ('B', 'A'):
        ks = []
        pipes = [p for p in PIPES if p.startswith(route)]
        for pipe in pipes:
            c = choices[pipe]
            top = c['best']['silhouette']
            chosen = {c['elbow_heuristic'], top, *(k for k in (top-1, top+1) if k in KS), *[x['k'] for x in c['shortlist']]}
            ks.append(sorted(chosen))
        fig, axs = begin(2, max(map(len, ks)), (15, 7), f'Route {route} 逐群 Silhouette', captions+' 各模型擬合空間，色帶厚度代表里數。')
        for i, (pipe, candidates) in enumerate(zip(pipes, ks)):
            count = max(map(len, ks))
            for j in range(count):
                ax = axs[i*count+j]
                if j >= len(candidates):
                    ax.set_axis_off()
                    continue
                k = candidates[j]
                mid = f'{pipe}-K{k}'
                vr = df[df.model_id == mid]
                offset = 0
                for g, group in vr.groupby('original_label'):
                    scores = np.sort(group.silhouette.dropna().to_numpy())
                    ax.fill_betweenx(np.arange(offset, offset+len(scores)), 0, scores, alpha=.86, color=plt.cm.tab10(g % 10))
                    ax.text(-.22, offset + len(scores)/2, str(g), fontsize=8, va='center')
                    offset += len(scores) + 5
                ax.axvline(0, color='#555555', linewidth=.8)
                ax.axvline(vr.silhouette.mean(), linestyle='--', color='#2b2723', linewidth=1)
                ax.set(xlim=(-.27, .67), ylim=(0, 456+k*5), yticks=[], title=f'{mid}', xlabel='Silhouette')
        files.append(finish(fig, out, f'03-{route.lower()}-per-cluster-silhouette.png'))

    fig, axs = begin(2, 2, (12, 7), '群組規模、低分母與群中心距離', captions+' 點或分布依原模型空間。')
    for pipe, color in zip(PIPES, COLORS):
        diags = [rows[f'{pipe}-K{k}'] for k in KS]
        for k, row in zip(KS, diags):
            axs[0].scatter(np.repeat(k+(PIPES.index(pipe)-1.5)*.12, k), row['sizes'], color=color, alpha=.65, s=16)
        series(axs[1], KS, [d['smallest'] for d in diags], pipe)
        series(axs[2], KS, [max(g.get('denominator_lt10_mean', 0) for g in d['groups'].values()) for d in diags], pipe)
        xx = np.array(list(KS))
        p25 = np.array([d['relative_margin']['p25'] for d in diags])
        p75 = np.array([d['relative_margin']['p75'] for d in diags])
        series(axs[3], KS, [d['relative_margin']['median'] for d in diags], pipe)
        axs[3].fill_between(xx, p25, p75, color=color, alpha=.07)
    for ax, title in zip(axs, ['各模型所有群組規模', '每模型最小群的里數', '群組中最高的分母 <10 占比', '相對 margin 中位數與四分位距']):
        ax.set_title(title)
        mark_k(ax)
    for threshold in (5, 10, 20):
        axs[1].axhline(threshold, color='#999', alpha=.5, linestyle=':')
    for ax in axs[2:]:
        ax.yaxis.set_major_formatter(mtick.PercentFormatter(1))
    axs[1].legend(ncol=2)
    files.append(finish(fig, out, '04-size-denominator-margin.png'))

    fig, axs = begin(2, 2, (11, 7.3), '分群成員一致性', captions+' 各模型於自身 M03／M04 空間擬合。')
    for r, color in [('B', COLORS[0]), ('A', COLORS[2])]:
        subset = [e for e in metrics['equal_k'] if e['route'] == r]
        for ax, field, title in zip(axs[:2], ['ari','nmi'], ['同 K 的 M03／M04 調整蘭德指數', '同 K 的 M03／M04 正規化互資訊']):
            ax.plot(KS, [d[field] for d in subset], marker='o', color=color, label='Route '+r)
            ax.set_title(title)
            mark_k(ax)
    axs[0].legend()
    for pipe in PIPES:
        source, cand = pipe.split('-')
        population = [e for e in metrics['adjacent_k'] if e['route'] == source and e['candidate_id'] == cand]
        for ax, field in zip(axs[2:], ('ari', 'nmi')):
            series(ax, list(KS)[:-1], [e[field] for e in population], pipe)
    for ax, title in zip(axs[2:], ['相鄰 K 的 ARI', '相鄰 K 的 NMI']):
        ax.set_title(title)
        ax.set_xticks(list(KS)[:-1], [f'{k}→{k+1}' for k in list(KS)[:-1]])
        ax.set_xlabel('相鄰群數')
    axs[2].legend(ncol=2)
    for ax in axs:
        ax.set_ylim(0, 1)
    files.append(finish(fig, out, '05-partition-agreement.png'))

    fig, axs = begin(2, 2, (12, 7.8), '代表性模型的原始事故組成輪廓', captions+' 模型以各自標準化、相容平滑空間擬合，圖中顯示等里原始比例。')
    for ax, pipe in zip(axs, PIPES):
        candidate = choices[pipe]['best']['silhouette']
        d = rows[f'{pipe}-K{candidate}']
        ax.grid(False)
        raw = np.array([v['raw_mean'] for v in d['profiles'].values()])
        image = ax.imshow(raw, aspect='auto', vmin=0, vmax=.8, cmap='YlGnBu')
        ax.set_xticks(range(8), FEATURES, rotation=28, ha='right')
        ax.set_yticks(range(candidate), [f'{g}（{n} 里）' for g, n in zip(d['profiles'], d['sizes'])])
        for (i, j), value in np.ndenumerate(raw):
            ax.text(j, i, f'{100*value:.0f}%', ha='center', va='center', color='white' if value > .45 else '#142434', fontsize=8)
        ax.set_title(f'{pipe} · K={candidate}')
    fig.colorbar(image, ax=axs, shrink=.72, label='原始比例')
    files.append(finish(fig, out, '06-raw-profile-contrasts.png'))

    fig, axs = begin(2, 3, (13, 7.2), '共同特徵空間的固定標籤評估', captions+' 虛線為跨空間。')
    schemes = [('M03','M03'),('M04','M04'),('M03','M04'),('M04','M03')]
    for i, route in enumerate(('B','A')):
        for j, (field, title) in enumerate([('silhouette','平均 Silhouette'),('ch','CH'),('db','DB')]):
            ax = axs[3*i+j]
            for (source, target), color in zip(schemes, COLORS):
                batch = [d for d in metrics['cross_space'] if (d['route'],d['label_source'],d['evaluation_space'])==(route,source,target)]
                values = [d[field]['mean'] if field=='silhouette' else d[field] for d in batch]
                ax.plot(KS, values, color=color, marker='o', markersize=4, linestyle='-' if source==target else '--', label=f'{source} 標籤 → {target} 空間')
            mark_k(ax)
            ax.set_title(f'{route}　{title}')
    axs[0].legend(fontsize=7, loc='best')
    files.append(finish(fig, out, '07-common-space.png'))

    fig, axs = begin(2, 3, (13, 7), '各事故特徵區塊的群間變異', captions+' 固定標籤，全部使用共同未加權 M03 空間。')
    for i, field in enumerate(('partition_share','share_of_full_bss')):
        for j, block in enumerate(study.BLOCKS):
            ax = axs[i*3+j]
            for pipe in PIPES:
                route, cand = pipe.split('-')
                batch = [r for r in metrics['feature_blocks'] if (r['route'],r['label_source'],r['block'])==(route,cand,block)]
                series(ax, KS, [r[field] for r in batch], pipe)
            ax.set_title(f'{block} · '+('區塊 BSS/TSS' if i==0 else '占全體 BSS'))
            ax.yaxis.set_major_formatter(mtick.PercentFormatter(1))
            ax.set_ylim(0, 1)
            mark_k(ax)
    axs[0].legend(ncol=2, fontsize=8)
    files.append(finish(fig, out, '08-block-diagnostics.png'))

    fig, axs = begin(2, 2, (12, 6), '供穩定性檢查的候選群數', captions+' 各 Pipeline 診斷，不加總指標。')
    for ax, pipe in zip(axs, PIPES):
        c = choices[pipe]
        winners = [c['best'][f] for f in ('silhouette','CH','DB')] + [c['elbow_heuristic']]
        possible = [j['k'] for j in c['shortlist']]
        for k in possible:
            ax.axvspan(k-.21, k+.21, color='#e0f1ec')
        ax.scatter(winners, np.arange(3,-1,-1), c=['#12519b','#8257a0','#b45315','#287c81'], s=58, zorder=4)
        ax.set(yticks=np.arange(3,-1,-1), yticklabels=['最高 Silhouette','最高 CH','最低 DB','弦距提示'])
        ax.set_xlim(1.6,8.4)
        mark_k(ax)
        ax.set_title(pipe+'　短名單 '+', '.join(map(str, possible)))
    files.append(finish(fig, out, '09-shortlist.png'))
    return files


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    print('\n'.join(draw(args.root)))
