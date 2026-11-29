"""Unit 3.2, descriptive distributions of frozen Mode A inputs."""
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

import taipei_analytical_dataset_audit_support as audit

HANDOFF = {
    "finding/taipei_analytical_dataset_audit.ipynb": "0ae8afb2a3dc248d0b5eeea4fb417cce9033a4a99b5069e40a942ae07993aaad",
    "finding/taipei_analytical_dataset_audit_support.py": "bf44251d292b54dcbcf462c481b556a9b9eb7741fdf0b1e294a80eaac215a1d9",
    "finding/assets/taipei_analytical_dataset_audit/audit_tables.json": "14a5e2a99e1a6c436665c00c1095cd098da1aa98573fee6e3ff2bc74044eaedb",
}
ASSETS = Path("finding/assets/taipei_univariate_distribution_analysis")
PERIODS = ["Pooled", "2024", "2025"]
BINS = [0, 1, 5, 10, 20, 30, 50, 100, np.inf]
BIN_LABELS = ["0", "1–4", "5–9", "10–19", "20–29", "30–49", "50–99", "100+"]
QUANTILES = [.01, .05, .10, .25, .50, .75, .90, .95, .99]


def distribution(series, count_ones=True):
    values = series.dropna().astype(float)
    n = len(values)
    q = values.quantile(QUANTILES, interpolation="linear")
    zero = int(values.eq(0).sum())
    one = int(values.eq(1).sum()) if count_ones else None
    iqr = q[.75] - q[.25]
    lower, upper = q[.25] - 1.5 * iqr, q[.75] + 1.5 * iqr
    fence = iqr > 0
    return {
        "candidate_N": len(series), "valid_N": n, "missing_N": len(series) - n,
        "zero_N": zero, "zero_share": zero / n if n else None,
        "one_N": one, "one_share": one / n if n and one is not None else None,
        "boundary_share": (zero + one) / n if n and one is not None else None,
        "mean": values.mean(), "median": q[.50], "sd": values.std(ddof=1),
        "variance": values.var(ddof=1), "min": values.min(), "max": values.max(),
        **{f"P{round(p * 100)}": q[p] for p in QUANTILES},
        "IQR": iqr, "MAD": (values - q[.50]).abs().median(),
        "skewness": values.skew() if n >= 3 and values.nunique() > 1 else None,
        "excess_kurtosis": values.kurt() if n >= 4 and values.nunique() > 1 else None,
        "unique_N": values.nunique(), "P95_minus_P5": q[.95] - q[.05],
        "lower_fence": lower, "upper_fence": upper, "fence_applicable": bool(fence),
        "iqr_flag_N": int((values.lt(lower) | values.gt(upper)).sum()) if fence else None,
    }


def flag_count(series, reference):
    if not reference["fence_applicable"]:
        return None
    return int((series.lt(reference["lower_fence"]) | series.gt(reference["upper_fence"])).sum())


def load(root):
    root = Path(root)
    for relative, expected in HANDOFF.items():
        if audit.sha(root / relative) != expected:
            raise ValueError(f"Unit 3.1 version differs: {relative}")
    _, validation, registry, frames, schemas = audit.load(root)
    prior = json.loads((root / next(reversed(HANDOFF))).read_text(encoding="utf8"))["tables"]
    return validation, registry, frames, schemas, prior


def feature_summary(frame, contract):
    name = contract["ratio"]
    return {"feature": name, "label": contract["label"], **distribution(frame[name])}


def compare_specs(groups, contracts):
    rows = []
    base = groups["S0", "Pooled"].set_index("village_id")
    for spec in ["S1", "S2", "S3"]:
        alt = groups[spec, "Pooled"].set_index("village_id").reindex(base.index)
        for c in contracts:
            name = c["ratio"]
            diff = (alt[name] - base[name]).dropna()
            absolute = diff.abs()
            rows.append({"specification": spec, "feature": name, "matched_N": len(diff),
                         "mean_difference": diff.mean(), "median_difference": diff.median(),
                         "mean_absolute_difference": absolute.mean(),
                         "P95_absolute_difference": absolute.quantile(.95),
                         "max_absolute_difference": absolute.max(),
                         "changed_N": int(absolute.gt(1e-12).sum())})
    return rows


def summarize_external(groups, registry):
    entries = {e["column_name"]: e for e in registry["features"]}
    sets = registry["candidate_feature_sets"]
    b2 = sets["B2_supplementary_observed"] + ["identified_zoning_coverage_share", "uncertain_union_share"]
    pooled = groups["S0", "Pooled"]
    for feature in sets["B2_supplementary_observed"]:
        stem = feature.removesuffix("_observed_share")
        b2 += [stem + suffix for suffix in ("_conditional_lower_bound", "_conditional_upper_bound", "_conditional_bound_width")]
    b3 = sum([sets[key] for key in ["B3_priority_external", "B3_conditional_supplementary",
                                  "B3_2026_current_supplementary"]], [])
    burden = [name for name, entry in entries.items() if entry["analytical_role"] == "burden_outcome"]
    assert len(burden) == 9
    rows = []
    for (spec, period), frame in groups.items():
        lists = {"C": burden}
        if spec == "S0":
            lists["B1"] = sets["B1_core_external"]
        if (spec, period) == ("S0", "Pooled"):
            lists.update(B2=b2, B3=b3)
        for family, features in lists.items():
            for name in features:
                entry = entries[name]
                applicable = name != "historical_mean_annual_accidents_per_km2" or spec in ("S2", "S3")
                if not applicable:
                    assert frame[name].isna().all()
                variant = entry["dataset_variants"]["pooled" if period == "Pooled" else "annual"]
                rows.append({"family": family, "specification": spec, "period": period,
                             "feature": name, "definition": variant["definition"], "unit": variant["unit"],
                             "role": entry["analytical_role"], "readiness": entry["readiness"],
                             "temporal_reference": variant["temporal_reference"],
                             "geographic_reference": entry["geographic_reference"],
                             "missing_policy": entry["missing_policy"], "applicable": applicable,
                             **(distribution(frame[name], count_ones=entry["unit"] == "fraction")
                                if applicable else {"candidate_N": len(frame), "structural_NA_N": len(frame)})})
    flags = ["population_geographic_comparability_flag", "population_geographic_comparability_note", "identified_zoning_coverage_share",
             "uncertain_union_share", "annotated_road_width_no_valid_samples"]
    cases = [("中正區", "龍福里"), ("中正區", "幸福里"), ("北投區", "湖田里"),
             ("北投區", "湖山里"), ("士林區", "平等里")]
    case_records = []
    for district, village in cases:
        case = pooled.loc[pooled.district_name.eq(district) & pooled.standard_village_name.eq(village)]
        assert len(case) == 1
        case_records.extend(case[["village_id", "district_name", "standard_village_name"] + flags].to_dict("records"))
    quality = []
    for (spec, period), frame in groups.items():
        for stem in ("injuries", "fatalities_source", "fatalities_2_30d"):
            d, m = frame[stem+"_valid_accident_count"], frame[stem+"_missing_accident_count"]
            quality.append({"specification": spec, "period": period, "source": stem,
                            "effective_accidents": int(d.sum()), "missing_accidents": int(m.sum()),
                            "zero_effective_N": int(d.eq(0).sum()),
                            "partial_missing_villages": int(frame[stem+"_partial_missing_flag"].sum()),
                            "all_missing_villages": int(frame[stem+"_all_missing_flag"].sum()),
                            "effective_denominator_distribution": distribution(d, False)})
    return rows, quality, case_records


def compute(registry, frames, prior):
    groups = audit.samples(frames)
    contracts_table = audit.ratio_contracts(registry)
    contracts = contracts_table.to_dict("records")
    features = [c["ratio"] for c in contracts]
    sets = registry["candidate_feature_sets"]
    main, weighted, tails, bins, yearly, intersection = [], [], [], [], [], []
    reference = {}
    for spec, period in groups:
        if spec != "S0" and period != "Pooled":
            continue
        frame = groups[spec, period]
        for c in contracts:
            name, den, num = c["ratio"], c["denominator"], c["numerator"]
            series, denominator = frame[name], frame[den]
            row = feature_summary(frame, c)
            main.append({"specification": spec, "period": period, **row})
            if (spec, period) == ("S0", "Pooled"):
                reference[name] = row
            if spec != "S0":
                continue
            valid = series.notna()
            assert valid.equals(denominator.gt(0).astype(bool))
            n, d = int(frame.loc[valid, num].sum()), int(denominator[valid].sum())
            weighted.append({"period": period, "feature": name, "valid_villages": int(valid.sum()),
                             "numerator_total": n, "effective_accidents": d,
                             "village_mean": row["mean"], "accident_weighted": n/d,
                             "difference_weighted_minus_village": n/d - row["mean"]})
            columns = ["village_id", "district_name", "standard_village_name", name, num, den,
                       "observed_accident_count", c["coverage"]]
            flags = [name.removesuffix("_ratio")+f"_denominator_lt_{t}" for t in audit.THRESHOLDS[1:]]
            for high in (False, True):
                ranked = frame.loc[valid].sort_values([name, "village_id"], ascending=[not high, True])
                cutoff = ranked[name].iloc[4]
                for rank, item in enumerate(ranked[columns+flags].head(5).to_dict("records"), 1):
                    tails.append({"period": period, "feature": name, "tail": "high" if high else "low",
                                  "rank": rank, "cutoff_tie_N": int(series.eq(cutoff).sum()),
                                  "village_id": item["village_id"], "district": item["district_name"],
                                  "village": item["standard_village_name"], "ratio": item[name],
                                  "numerator": item[num], "denominator": item[den],
                                  "observed_accidents": item["observed_accident_count"], "coverage": item[c["coverage"]],
                                  **{f"denominator_lt_{t}": item[f] for t, f in zip(audit.THRESHOLDS[1:], flags)}})
            bucket = pd.cut(denominator, BINS, labels=BIN_LABELS, right=False)
            assert bucket.notna().all()
            for label in BIN_LABELS:
                segment = series[bucket.eq(label)]
                bins.append({"period": period, "feature": name, "denominator_group": label,
                             **distribution(segment), "fixed_period_iqr_flag_N": flag_count(segment, row)})
        if spec == "S0":
            broad, strict = contracts_table.set_index("ratio").loc[["intersection_ratio", "strict_intersection_ratio"]].to_dict("index").values()
            assert frame[broad["denominator"]].equals(frame[strict["denominator"]])
            assert frame[strict["numerator"]].le(frame[broad["numerator"]]).all()
            delta = frame["intersection_ratio"] - frame["strict_intersection_ratio"]
            assert delta.dropna().ge(0).all()
            intersection.append({"period": period, **distribution(delta)})

    pair_differences = []
    for period in PERIODS:
        f = groups["S0", period]
        for village_id, broad, strict in f[["village_id", "intersection_ratio", "strict_intersection_ratio"]].itertuples(index=False, name=None):
            pair_differences.append({"period": period, "village_id": village_id, "broad": broad,
                                     "strict": strict, "difference_broad_minus_strict": broad-strict})
    a, b = (groups["S0", year].set_index("village_id").sort_index() for year in PERIODS[1:])
    for c in contracts:
        name, den = c["ratio"], c["denominator"]
        common = a[name].notna() & b[name].notna()
        for period, f in zip(PERIODS[1:], [a, b]):
            for cohort, chosen in [("all", f), ("common_valid", f.loc[common])]:
                yearly.append({"period": period, "cohort": cohort, **feature_summary(chosen, c),
                               "denominator_statistics": distribution(chosen[den], False)})

    thresholds, eligibility = [], []
    baseline = {(r["feature_set"], r["definition"], r["threshold"]): r
                for r in prior["eligibility"] if r["specification"] == "S0" and r["period"] == "Pooled"}
    frame = groups["S0", "Pooled"]
    for (feature_set, definition, threshold), previous in baseline.items():
        mask = audit.eligibility(frame, sets[feature_set], contracts_table, threshold, definition)
        subset = frame.loc[mask]
        key = {"feature_set": feature_set, "definition": definition, "threshold": threshold}
        n, accidents = len(subset), int(subset.observed_accident_count.sum())
        assert (n, accidents) == (previous["retained_N"], previous["retained_accidents"])
        eligibility.append({**key, "retained_N": n, "retained_accidents": accidents})
        for c in contracts:
            name = c["ratio"]
            summary = feature_summary(subset, c)
            fixed = reference[name]
            thresholds.append({**key, **summary, "retained_accidents": accidents,
                               "mean_change_vs_no_threshold": summary["mean"] - fixed["mean"],
                               "fixed_lower_fence": fixed["lower_fence"], "fixed_upper_fence": fixed["upper_fence"],
                               "fixed_iqr_flag_N": flag_count(subset[name], fixed),
                               "within_threshold_iqr_flag_N": summary["iqr_flag_N"]})

    external, quality, cases = summarize_external(groups, registry)
    interpretation = audit.feature_dictionary(registry, contracts_table)
    return {"accident_distributions": main, "weighted_means": weighted, "extreme_villages": tails,
            "denominator_groups": bins, "threshold_eligibility": eligibility, "threshold_distributions": thresholds,
            "year_cohorts": yearly, "specification_pairs": compare_specs(groups, contracts),
            "strict_intersection_summary": intersection, "strict_intersection_pairs": pair_differences,
            "external_and_burden": external, "burden_source_quality": quality, "external_special_cases": cases,
            "ratio_contracts": contracts, "feature_dictionary": interpretation.to_dict("records"),
            "samples": [{"specification": spec,"period": period,"candidate_N": len(f),
                         "observed_accidents": int(f.observed_accident_count.sum())} for (spec, period), f in groups.items()]}


def asset_dir(root):
    return Path(root) / (Path("data/temp/unit32_distribution/verification_assets")
                         if os.environ.get("UNIT32_VERIFY_ONLY") == "1" else ASSETS)


def save(root, validation, tables):
    path = asset_dir(root) / "distribution_tables.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"unit": "3.2", "formal_inputs": validation["five_output_hashes"], "handoff": HANDOFF,
               "methods": {"ddof": 1, "quantiles": "linear", "MAD": "unscaled",
                           "skewness": "adjusted Fisher-Pearson, n>=3 and nonconstant",
                           "excess_kurtosis": "bias-corrected Fisher, n>=4 and nonconstant",
                           "zero_one_denominator": "valid observations",
                           "IQR": "strict outside 1.5 x IQR fences; NA flags if IQR=0 or undefined",
                           "tails": "five rows per direction; ties ordered by ascending village_id"},
               "tables": tables}
    path.write_bytes((json.dumps(audit.clean(payload), ensure_ascii=False, allow_nan=False, indent=2)+"\n").encode("utf8"))
    return path


FIGURE_NAMES = {
    "01_histograms.png": "十項事故比例直方圖",
    "02_ecdf.png": "十項事故比例經驗累積分布",
    "03_boxplots.png": "箱形圖及離散程度",
    "04_boundaries.png": "精確零與一的集中情形",
    "05_ratio_denominator.png": "比例與各自有效分母",
    "06_denominator_groups.png": "有效分母分組的比例分布",
    "07_thresholds.png": "候選門檻下的中位數及四分位距",
    "08_annual_cohorts.png": "各年度全部及共同有效樣本的分布",
    "09_specification.png": "S1 相對 S0 的逐里差值",
    "10_intersection.png": "寬鬆及嚴格路口分布與差值",
    "11_B1.png": "B1 設籍人口特徵分布",
    "12_B2.png": "B2 觀測分區分布及辨識品質",
    "13_B3.png": "B3 交通設施分布",
    "14_C.png": "C 事故負擔分布",
}


def plots(root, frames, tables):
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    from matplotlib.ticker import PercentFormatter

    directory = asset_dir(root)
    directory.mkdir(parents=True, exist_ok=True)
    available = {font.name for font in font_manager.fontManager.ttflist}
    font = next(name for name in ["Microsoft JhengHei", "Noto Sans CJK TC"] if name in available)
    plt.rcParams.update({"font.family": font, "axes.unicode_minus": False, "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})
    groups = audit.samples(frames)
    contracts = tables["ratio_contracts"]
    specs = pd.DataFrame(tables["specification_pairs"])
    main = pd.DataFrame(tables["accident_distributions"])
    eligibility = pd.DataFrame(tables["threshold_distributions"])
    colors = ["#204c77", "#ae5c23", "#347968"]
    period_labels = ["合併", "2024", "2025"]
    outputs = []

    def panel_grid(count, ncol=3):
        nrow = (count + ncol - 1)//ncol
        fig, axes = plt.subplots(nrow, ncol, figsize=(3.6*ncol, 2.8*nrow+1.2), squeeze=False)
        flat = list(axes.flat)
        for ax in flat[count:]:
            ax.axis("off")
        return fig, flat[:count]

    def finish(fig, name, context):
        height = fig.get_figheight()
        fig.suptitle(FIGURE_NAMES[name], y=1-.08/height, va="top", fontsize=15)
        fig.text(.5, 1-.37/height, context, va="top", ha="center", fontsize=10)
        fig.tight_layout(rect=(0, .015, 1, 1-.66/height))
        path = directory / name
        fig.savefig(path, dpi=133, bbox_inches="tight")
        plt.show()
        plt.close(fig)
        outputs.append(path)

    def valid(series):
        return series.dropna().to_numpy(dtype=float)

    def ecdf(ax, series, **kw):
        x = np.sort(valid(series))
        if len(x):
            ax.step(x, np.arange(1, len(x)+1)/len(x), where="post", **kw)

    def probability_axis(ax, axis="x"):
        if axis == "x":
            ax.set(xlim=(-.012, 1.012), xticks=[0,.25,.5,.75,1])
        else:
            ax.set(ylim=(-.025,1.025), yticks=[0,.25,.5,.75,1])

    def a_grid():
        return panel_grid(len(contracts), 5)

    for index, filename in enumerate(list(FIGURE_NAMES)[:3]):
        fig, axes = a_grid()
        for ax, c in zip(axes, contracts):
            name = c["ratio"]
            series = [groups["S0", period][name] for period in PERIODS]
            if index == 0:
                for label, values, color in zip(period_labels, series, colors):
                    ax.hist(valid(values), bins=np.linspace(0,1,21),
                            weights=np.ones(values.notna().sum())/values.notna().sum(),
                            histtype="step", lw=1.5, color=color, label=label)
                ax.yaxis.set_major_formatter(PercentFormatter(1))
                ax.set(xlabel="事故比例", ylabel="有效里占比／每格")
                probability_axis(ax)
            elif index == 1:
                for label, values, color in zip(period_labels, series, colors):
                    ecdf(ax, values, label=label, color=color)
                ax.set(xlabel="事故比例", ylabel="有效里累積比例", ylim=(0,1.04))
                probability_axis(ax)
            else:
                ax.boxplot([valid(values) for values in series], tick_labels=period_labels,
                           flierprops={"markersize": 2}, medianprops={"color": "#ae5c23"})
                probability_axis(ax, "y")
                ax.set(ylabel="事故比例", xlabel="期間")
            ax.set_title(c["label"].removesuffix("：比例"))
        if index < 2:
            axes[0].legend(fontsize=9)
        finish(fig, filename, "S0 各期間候選456里，合併／2024有效456里，2025有效455里。事故比例依各項有效分母計算。")

    fig, axes = plt.subplots(1,3,figsize=(14,6), sharey=True, sharex=True)
    for ax, period in zip(axes, PERIODS):
        q = main.query("specification=='S0' and period==@period")
        y = np.arange(len(q))
        ax.barh(y, q.zero_share*100, label="精確0", color=colors[0], height=.35)
        ax.barh(y+.35, q.one_share*100, label="精確1", color=colors[1], height=.35)
        ax.set(yticks=y+.17, yticklabels=q.label.str.replace("：比例",""), xlabel="占有效里比例 (%)", title=period)
    axes[0].invert_yaxis()
    axes[-1].legend()
    finish(fig, "04_boundaries.png", "S0 各期間候選456里，柱形分母為各項有效里。缺失里不計入0或1。")

    pooled = groups["S0", "Pooled"]
    fig, axes = a_grid()
    for ax, c in zip(axes, contracts):
        ax.scatter(pooled[c["denominator"]], pooled[c["ratio"]], s=10, alpha=.38, color=colors[0])
        ax.set(xscale="log", xlabel="有效事故數（對數座標）", ylabel="事故比例",
               title=c["label"].removesuffix("：比例"))
        probability_axis(ax,"y")
    finish(fig, "05_ratio_denominator.png", "S0 Pooled 每項456里，分母從1起。對數只用於座標，比例及正式變數維持原尺度。")

    fig, axes = a_grid()
    for ax, c in zip(axes, contracts):
        bins = pd.cut(pooled[c["denominator"]], BINS, right=False, labels=BIN_LABELS)
        positions, values = [], []
        for i, label in enumerate(BIN_LABELS):
            x = valid(pooled.loc[bins.eq(label), c["ratio"]])
            if len(x):
                positions.append(i)
                values.append(x)
        ax.boxplot(values, positions=positions, manage_ticks=False, widths=.55, flierprops={"markersize":2})
        ax.set(xticks=range(8), xticklabels=BIN_LABELS, xlabel="互斥有效分母組（起）", ylabel="事故比例",
               title=c["label"].removesuffix("：比例"))
        ax.tick_params(axis="x", labelrotation=32)
        probability_axis(ax, "y")
    finish(fig, "06_denominator_groups.png", "S0 Pooled 各項候選456里。空白組無可繪有效比例，各組里數與邊界占比見診斷表。")

    fig, axes = a_grid()
    for ax, c in zip(axes, contracts):
        name = c["ratio"]
        for (key, subset), color in zip(
            [(("A1","B_min_denominator"), "A1 最小分母"), (("A2","B_min_denominator"), "A2 最小分母"),
             (("A1","A_count_only"), "事故總數")], colors
        ):
            q = eligibility.loc[(eligibility.feature==name)&(eligibility.feature_set==key[0])&
                                (eligibility.definition==key[1])].sort_values("threshold")
            ax.plot(q.threshold, q["median"], "o-", color=color, label=subset, ms=3, alpha=.8)
            if key == ("A1","B_min_denominator"):
                ax.fill_between(q.threshold, q.P25, q.P75, color=color, alpha=.15, label="A1 P25–P75")
        ax.set(xlabel="候選門檻（起）", ylabel="比例中位數", title=c["label"].removesuffix("：比例"))
        probability_axis(ax,"y")
    axes[0].legend(fontsize=8)
    finish(fig, "07_thresholds.png", "S0 Pooled 候選456里，門檻0／5／10／20／30／50保留456／453／450／434／404／333里。陰影為觀測分位距。")

    fig, axes = a_grid()
    a,b = (groups["S0", y].set_index("village_id").sort_index() for y in PERIODS[1:])
    for ax,c in zip(axes, contracts):
        name=c["ratio"]
        common = a[name].notna() & b[name].notna()
        for i, (period, series) in enumerate(zip(PERIODS[1:], [a[name],b[name]])):
            ecdf(ax, series, color=colors[i], label=period+" 全部")
            ecdf(ax, series[common], color=colors[i], linestyle="--", label=period+" 共同")
        probability_axis(ax)
        ax.set(xlabel="事故比例", ylabel="有效里累積比例", title=c["label"].removesuffix("：比例"))
    axes[0].legend(fontsize=8)
    finish(fig, "08_annual_cohorts.png", "S0 2024全部有效456里、2025全部有效455里。兩年共同有效455里，逐項依里碼配對。")

    fig, axes = a_grid()
    alt = groups["S1","Pooled"].set_index("village_id")
    base = pooled.set_index("village_id")
    limit = max(5, 5*np.ceil(specs.loc[specs.specification.eq("S1"),"max_absolute_difference"].max()*20))
    for ax,c in zip(axes,contracts):
        name=c["ratio"]
        delta=valid(alt[name]-base[name])
        ax.hist(delta*100,bins=np.linspace(-limit,limit,62),color=colors[0])
        ax.set(xlim=(-limit,limit),xlabel="S1 − S0（百分點）", ylabel="配對行政里數", title=c["label"].removesuffix("：比例"))
        q=specs.query("specification=='S1' and feature==@name").iloc[0]
        ax.text(.04,.91,f"變動 {q.changed_N}/{q.matched_N}",transform=ax.transAxes)
    finish(fig,"09_specification.png","合併期共456個可配對行政里。差值採同一里、同一特徵，所有比例原值保留。")

    fig, axes=panel_grid(3)
    for ax,period in zip(axes,PERIODS):
        g=groups["S0",period]
        ecdf(ax,g.intersection_ratio,label="寬鬆路口",color=colors[0])
        ecdf(ax,g.strict_intersection_ratio,label="嚴格路口",color=colors[1])
        ecdf(ax,g.intersection_ratio-g.strict_intersection_ratio,label="逐里寬鬆減嚴格",color=colors[2])
        probability_axis(ax)
        ax.set(xlabel="比例或比例差",ylabel="有效里累積比例",title=period)
    axes[0].legend(fontsize=8)
    finish(fig,"10_intersection.png","S0 合併／2024有效456里，2025有效455里。使用同一有效分母，寬鬆符合數逐里大於或等於嚴格。")

    external=pd.DataFrame(tables["external_and_burden"])
    for family, filename in zip(["B1","B2","B3","C"],list(FIGURE_NAMES)[10:]):
        q=external.loc[(external.family==family)&(external.period=="Pooled")]
        q=q.loc[q.specification.eq("S0") | (q.feature.eq("historical_mean_annual_accidents_per_km2")&q.specification.eq("S2"))]
        q=q[q.applicable]
        if family=="B2":
            q=q.loc[q.feature.str.endswith("_observed_share") | q.feature.isin(["identified_zoning_coverage_share","uncertain_union_share"])]
        fig,axes=panel_grid(len(q))
        c_titles=["觀測事故數","受傷原始計數","死亡原始計數","2–30日死亡原始計數","每起平均受傷人數",
                  "正值死亡事故比例","固定面積累計密度","固定面積年平均密度","歷史面積年密度"]
        for i,(ax,row) in enumerate(zip(axes,q.itertuples())):
            series=groups[row.specification,"Pooled"][row.feature]
            ecdf(ax,series,color=colors[0])
            title=(c_titles[i] if family=="C" else audit.LABELS[row.feature])
            ax.set(title=title, xlabel=row.unit, ylabel="有效里累積比例")
            ax.text(.98,.05,f"{row.specification}  有效 {row.valid_N:.0f}\n零 {row.zero_N:.0f}，NA {row.missing_N:.0f}",
                    transform=ax.transAxes,ha="right",fontsize=9,
                    bbox={"facecolor":"white","alpha":.83,"edgecolor":"none"})
        context={"B1":"S0 Pooled 456里。設籍人口代表人口存量。",
                 "B2":"固定快照 S0 456里。觀測零可與分區辨識不完整並存。",
                 "B3":"固定快照 S0 456里。各來源時點不同，MRT為2026，無路寬標註維持NA。",
                 "C":"合併期每規格456里。歷史地理密度單獨使用S2，完整S2／S3摘要見表。"}[family]
        finish(fig,filename,context)
    return outputs,font
