"""Descriptive Feature Dependence and Correlation, Unit 3.3."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

import taipei_analytical_dataset_audit_support as audit
import taipei_univariate_distribution_support as prior

ASSETS = Path("finding/assets/taipei_feature_dependence_analysis")
HANDOFF32 = {
    "finding/taipei_univariate_distribution_analysis.ipynb": "a30117809094b2e03209fe834a08b21f30d5c60edf0ddf7be9969162a635ff22",
    "finding/taipei_univariate_distribution_support.py": "b4b3dfd0d8407427183f88b8d0008d02c28d60169c87c1d626138bde5f627f71",
    "finding/assets/taipei_univariate_distribution_analysis/distribution_tables.json": "c31f8dd0cd57362032ca1ca0663bdcfb697dc58152339d43c8453c91a592f225",
}
METHODS = ("pearson", "spearman")
THRESHOLDS = audit.THRESHOLDS
STRICT = "strict_intersection_ratio"
BROAD = "intersection_ratio"
INJURY = "multi_injury_ratio"
TOL = 1e-12
BLOCKS = {
    "Temporal": ["morning_peak_ratio","evening_peak_ratio","late_night_ratio","weekend_ratio"],
    "Location": [BROAD],
    "Collision": ["rear_end_ratio","side_collision_ratio","pedestrian_collision_ratio"],
    "Injury": [INJURY],
}
ABBR = dict(zip([c for block in BLOCKS.values() for c in block]+[STRICT],
                ["早尖峰","晚尖峰","深夜","週末","路口附近","追撞","側撞","人車代理","多人受傷","嚴格路口"]))


def load(root):
    root = Path(root)
    for path, expected in HANDOFF32.items():
        audit.require(audit.sha(root/path)==expected, f"Unit 3.2 version mismatch: {path}")
    validation, registry, frames, schemas, eligibility = prior.load(root)
    distributions = json.loads((root/next(reversed(HANDOFF32))).read_text("utf8"))["tables"]
    return validation, registry, frames, schemas, eligibility, distributions


def block_of(feature):
    name = BROAD if feature==STRICT else feature
    return next(key for key, values in BLOCKS.items() if name in values)


def relationship(a, b):
    pair = {a,b}
    temporal = set(BLOCKS["Temporal"][:3])
    if pair == {BROAD,STRICT}:
        return "套疊：嚴格位置碼1為寬鬆1–4的子集", "事故位置碼"
    if pair <= temporal:
        return "互斥時段，其他時段仍可出現", "事故發生時刻"
    if pair <= set(BLOCKS["Temporal"]):
        return "時段可與週末重疊", "發生時刻與星期由事故發生時間衍生"
    if pair <= set(BLOCKS["Collision"]):
        return "型態代碼互斥，另有其他型態", "事故型態碼"
    if INJURY in pair:
        return "多人受傷可與另一事故條件重疊", "受傷人數與另一來源欄位"
    return "定義容許同一事故符合兩條件", "不同事故來源欄位"


def definitions(groups, registry, contracts):
    entries = {e["column_name"]:e for e in registry["features"]}
    rows = []
    for c in contracts:
        name = c["ratio"]
        source = {"Temporal":"事故發生時刻","Location":"事故位置碼","Collision":"事故型態碼","Injury":"受傷人數"}[block_of(name)]
        if name=="weekend_ratio":
            source = "事故發生星期（由發生日期取得）"
        rows.append({**c,"definition":entries[name]["definition"],"source_field":source,
                    "block":block_of(name),"registry_source_dataset":entries[name]["source_dataset"],
                    "missing_rule":entries[name]["missing_policy"]})
    lookup = {c["ratio"]:c for c in contracts}
    for frame in groups.values():
        broad, strict = lookup[BROAD], lookup[STRICT]
        assert frame[broad["denominator"]].equals(frame[strict["denominator"]])
        assert frame[broad["numerator"]].ge(frame[strict["numerator"]]).all()
        for features in (BLOCKS["Temporal"][:3], BLOCKS["Collision"]):
            dens = [lookup[c]["denominator"] for c in features]
            assert all(frame[dens[0]].equals(frame[col]) for col in dens)
            assert frame[[lookup[c]["numerator"] for c in features]].sum(axis=1).le(frame[dens[0]]).all()
    paired = {}
    for a,b in combinations(lookup,2):
        ca,cb = lookup[a],lookup[b]
        relation, source = relationship(a,b)
        counts = {f"{s}/{p}":int(f[ca["denominator"]].eq(f[cb["denominator"]]).sum()) for (s,p),f in groups.items()}
        paired[frozenset((a,b))] = {"feature_a":a,"feature_b":b,"definition_dependence":relation,"source_relationship":source,
                                    "denominator_a":ca["denominator"],"denominator_b":cb["denominator"],
                                    "denominator_equal_rows_by_cohort":counts,
                                    "denominator_relationship":"各組逐里計數均相同" if all(n==456 for n in counts.values())
                                                               else "各自有效分母，部分里數值可不同"}
    return rows, paired


def matrix(frame, features, spec, period, missing="listwise"):
    values = frame[features].astype(float)
    selected = values.dropna() if missing=="listwise" else values
    valid = selected.notna().to_numpy(dtype=int)
    n = valid.T@valid
    result = {"specification":spec,"period":period,"features":features,
              "missing_policy":missing,"candidate_N":len(frame),"complete_N":int(values.notna().all(axis=1).sum()),
              "pairwise_N":n.tolist(),"weights":"equal village weight",
              "rows_in_ties":{c:int(selected[c].dropna().duplicated(keep=False).sum()) for c in features}}
    for method in METHODS:
        corr = selected.corr(method=method,min_periods=3).to_numpy()
        assert np.allclose(corr,corr.T,equal_nan=True,atol=TOL)
        assert (np.abs(corr[np.isfinite(corr)])<=1+TOL).all()
        expected = (valid.sum(axis=0)>=3)&(selected.nunique().to_numpy()>1)
        assert np.allclose(corr.diagonal()[expected],1,atol=TOL)
        assert np.isnan(corr.diagonal()[~expected]).all()
        result[method] = corr.tolist()
    return result


def band(x):
    if not np.isfinite(x):
        return None
    labels = ["<0.3","0.3–<0.5","0.5–<0.7","0.7–<0.9","≥0.9"]
    return labels[np.searchsorted([.3,.5,.7,.9], abs(x), side="right")]


def sign(x):
    return None if not np.isfinite(x) else 0 if abs(x)<=TOL else int(np.sign(x))


def pairs(record, dependence):
    rows = []
    feats = record["features"]
    for i,j in combinations(range(len(feats)),2):
        a,b = feats[i],feats[j]
        p,s = (record[m][i][j] for m in METHODS)
        info = dependence[frozenset((a,b))]
        rows.append({"feature_a":a,"feature_b":b,"block_a":block_of(a),"block_b":block_of(b),
                     "pearson":p,"spearman":s,"valid_N":record["pairwise_N"][i][j],
                     "abs_pearson":abs(p),"abs_spearman":abs(s),"pearson_minus_spearman":p-s,
                     "absolute_method_difference":abs(p-s),"sign_differs":sign(p)!=sign(s),
                     "pearson_band":band(p),"spearman_band":band(s),
                     "definition_dependence":info["definition_dependence"],
                     "denominator_relationship":info["denominator_relationship"],
                     "potential_redundancy":("候選高相關" if max(abs(p),abs(s))>=.7 else "未達高相關參考線"),
                     "interpretation_limit":"里層級描述。共同分母、定義與實際共現需分開解讀。"})
    return rows


def compare(first, second):
    assert len(first["features"])==len(second["features"])
    ij = list(combinations(range(len(first["features"])),2))
    layouts = {}
    for method in METHODS:
        a = np.array(first[method]); b = np.array(second[method])
        delta = b-a
        rows = [{"feature_a":second["features"][i],"feature_b":second["features"][j],"first":a[i,j],
                 "second":b[i,j],"difference":delta[i,j],"sign_changed":sign(a[i,j])!=sign(b[i,j])}
                for i,j in ij if np.isfinite(delta[i,j])]
        diffs = np.array([abs(r["difference"]) for r in rows])
        def high(mat, threshold):
            return {f"{second['features'][i]} / {second['features'][j]}" for i,j in ij
                    if abs(mat[i,j])>=threshold}
        high_sets = {}
        for threshold in (.7,.9):
            h1,h2 = high(a,threshold),high(b,threshold)
            high_sets[str(threshold)] = {"first":len(h1),"second":len(h2),"intersection":sorted(h1&h2),
                                         "lost":sorted(h1-h2),"gained":sorted(h2-h1)}
        layouts[method] = {"matrix_difference":delta.tolist(),"pairs":rows,"valid_pair_count":len(rows),
                           "mean_abs_difference":diffs.mean() if len(diffs) else None,
                           "max_abs_difference":diffs.max() if len(diffs) else None,
                           "sign_changes":sum(r["sign_changed"] for r in rows),"high_pairs":high_sets}
    return layouts


def redundancy(frame, features):
    values = frame[features].dropna().to_numpy(dtype=float)
    covariance = np.cov(values, rowvar=False,ddof=1)
    variance = np.diag(covariance)
    active = variance>TOL**2
    centered = values-values.mean(axis=0)
    standardized = centered[:,active]/np.sqrt(variance[active])
    corr = standardized.T@standardized/(len(values)-1)
    singular = np.linalg.svd(corr,compute_uv=False)
    tolerance = (max(corr.shape)*np.finfo(float).eps*singular[0]) if len(singular) else 0
    rank = int((singular>tolerance).sum())
    condition = singular[0]/singular[-1] if rank==len(features) else np.inf
    vif = []
    for k, name in enumerate(features):
        if not active[k]:
            vif.append({"feature":name,"VIF":None,"status":"constant_NA"})
            continue
        j = int(active[:k].sum())
        y = standardized[:,j]
        predictors = np.delete(standardized,j,axis=1)
        beta = np.linalg.lstsq(predictors,y,rcond=None)[0]
        residual = y-predictors@beta
        fraction = np.dot(residual,residual)/np.dot(y,y)
        vif.append({"feature":name,"VIF":None if fraction<=TOL else 1/fraction,
                    "status":"perfect_collinearity_infinite" if fraction<=TOL else "finite"})
    return {"N":len(values),"features":features,"covariance":covariance.tolist(),"variance":variance.tolist(),
            "correlation":frame[features].dropna().corr().to_numpy().tolist(),
            "variance_ratio_nonzero":variance[active].max()/variance[active].min() if active.any() else None,
            "correlation_rank":rank,"rank_tolerance":tolerance,
            "condition_number":condition,"condition_status":"finite" if np.isfinite(condition) else "singular_infinite",
            "vif":vif}


def distance(frame, features):
    values = frame[features].dropna()
    variation = values.var(ddof=1)
    labels = [block_of(c) for c in features]
    active = variation.gt(TOL**2)
    block_sizes = Counter(block_of(c) for c in features if active[c])
    scales = {"raw_equal":2*variation,
              "unit_variance_equal":2*active.astype(float),
              "unit_variance_equal_block":pd.Series([2/block_sizes[b] if active[c] else 0
                                                    for c,b in zip(features,labels)],index=features)}
    detail,aggregate = [],[]
    for design, contribution in scales.items():
        total = contribution.sum()
        for c,b in zip(features,labels):
            detail.append({"design":design,"feature":c,"block":b,"variance":variation[c],
                           "mean_squared_distance":contribution[c],"share":contribution[c]/total if total else None})
        for b in dict.fromkeys(labels):
            subtotal = contribution[[c for c in features if block_of(c)==b]].sum()
            aggregate.append({"design":design,"block":b,"mean_squared_distance":subtotal,"share":subtotal/total if total else None})
    return {"N":len(values),"unordered_pairs":len(values)*(len(values)-1)//2,"features":detail,"blocks":aggregate}


def block_dependence(pair_rows, features):
    blocks = list(dict.fromkeys(block_of(c) for c in features))
    rows = []
    for a,b in combinations_with_replacement(blocks,2):
        wanted = [r for r in pair_rows if {r["block_a"],r["block_b"]}=={a,b}]
        for method in METHODS:
            values = [abs(r[method]) for r in wanted if np.isfinite(r[method])]
            rows.append({"block_a":a,"block_b":b,"method":method,"pair_count":len(values),
                         "mean_absolute":float(np.mean(values)) if values else None,
                         "max_absolute":max(values) if values else None})
    return rows


def influence(frame, features, contracts, reference, fences):
    used = frame.dropna(subset=features).reset_index(drop=True)
    values = used[features].to_numpy(dtype=float)
    dims = len(features)
    ij = np.triu_indices(dims,1)
    baseline = {m:np.array(reference[m])[ij] for m in METHODS}
    observations = []
    for k,x in enumerate(values):
        remaining = np.delete(values,k,axis=0)
        p = np.corrcoef(remaining,rowvar=False)[ij]
        s = np.corrcoef(rankdata(remaining,axis=0,method="average"),rowvar=False)[ij]
        item = used.iloc[k]
        flags = {c["ratio"]:int(item[c["denominator"]]) for c in contracts if c["ratio"] in features}
        observations.append({"village_id":item.village_id,"district":item.district_name,"village":item.standard_village_name,
                             "denominators":flags,"boundary_features":[f for f,num in zip(features,x) if num in (0,1)],
                             "low_denominator_features":[f for f,den in flags.items() if 1<=den<=4],
                             "unit32_iqr_features":[f for f,num in zip(features,x) if fences[f]["fence_applicable"] and
                                                    (num<fences[f]["lower_fence"] or num>fences[f]["upper_fence"])],
                             "pearson_leave_out":p.tolist(),"spearman_leave_out":s.tolist(),
                             "pearson_delta":(p-baseline["pearson"]).tolist(),"spearman_delta":(s-baseline["spearman"]).tolist()})
    top = []
    for pair_num,(i,j) in enumerate(zip(*ij)):
        for method in METHODS:
            largest = max(observations,key=lambda r:abs(r[method+"_delta"][pair_num]))
            top.append({"feature_a":features[i],"feature_b":features[j],"method":method,
                        "village_id":largest["village_id"],"village":largest["village"],
                        "full":baseline[method][pair_num],"leave_out":largest[method+"_leave_out"][pair_num],
                        "delta":largest[method+"_delta"][pair_num]})
    return {"pair_order":[[features[i],features[j]] for i,j in zip(*ij)],"full_N":len(used),
            "removed_direction":"leave-out minus all villages", "village_results":observations,"largest_by_pair":top}


def external_matrices(groups, registry):
    sets = registry["candidate_feature_sets"]
    burden = [e["column_name"] for e in registry["features"] if e["analytical_role"]=="burden_outcome"]
    results = {}
    pooled = groups["S0","Pooled"]
    for name in ("B1_core_external","B2_supplementary_observed","B3_priority_external",
                 "B3_conditional_supplementary","B3_2026_current_supplementary"):
        results[name] = matrix(pooled, sets[name],"S0","Pooled","pairwise")
    historic = "historical_mean_annual_accidents_per_km2"
    for spec in ("S0","S2","S3"):
        features = [c for c in burden if c!=historic or spec in ("S2","S3")]
        f = groups[spec,"Pooled"]
        assert np.allclose(f.observed_accidents_per_fixed_km2.to_numpy(dtype=float),
                           2*f.mean_annual_observed_accidents_per_fixed_km2.to_numpy(dtype=float))
        results[f"C_{spec}_Pooled"] = matrix(f,features,spec,"Pooled","pairwise")
    overlap = []
    for period in ("Pooled","2024","2025"):
        f = groups["S0",period]
        injury_columns = [INJURY,"injuries_observed_sum","mean_injuries_per_accident",
                          "observed_accident_count","injuries_valid_accident_count"]
        record = matrix(f,injury_columns,"S0",period,"pairwise")
        results[f"injury_C_S0_{period}"] = record
        for i,name in enumerate(injury_columns[1:],1):
            overlap.append({"period":period,"feature":name,"valid_N":record["pairwise_N"][0][i],
                            **{m:record[m][0][i] for m in METHODS}})
    return results, overlap


def evaluate_methods(matrices, multivar, distances, sensitivity, cohort):
    cs = matrices[cohort]["A2"]
    pp = [(cs["features"][i],cs["features"][j],cs["pearson"][i][j])
          for i,j in combinations(range(len(cs["features"])),2)]
    injury = max(abs(r) for a,b,r in pp if INJURY in (a,b))
    a2 = multivar[cohort]["A2"]
    maxvif = max(r["VIF"] for r in a2["vif"] if r["VIF"] is not None)
    d = next(r for r in distances[cohort]["A2"]["blocks"] if r["design"]=="raw_equal" and r["block"]=="Location")
    highest = max(pp,key=lambda row:abs(row[2]))
    shifts = [r["comparison"]["pearson"]["max_abs_difference"] for r in sensitivity
              if r["cohort"]==cohort and r["feature_set"]=="A2" and r["definition"]=="B_min_denominator"]
    evidence = [
        ("A1",f"8 項，矩陣秩 {multivar[cohort]['A1']['correlation_rank']}。","可作結構基準。","缺少多人受傷面向。","比較各組合後續可解釋性。"),
        ("A2",f"多人受傷最大 |r| {injury:.3f}。","可評估新增面向。","與 C 受傷資料重疊。","另檢查低分母、穩定性及負擔解讀。"),
        ("A1-strict",f"最大 VIF {max(r['VIF'] for r in multivar[cohort]['A1-strict']['vif'] if r['VIF'] is not None):.3f}。","比較更窄路口口徑。","丟失其他位置碼資訊。","檢查地理涵蓋與定義解釋。"),
        ("A2-strict",f"秩 {multivar[cohort]['A2-strict']['correlation_rank']}。","比較路口替換與受傷面向並存。","路口與受傷口徑同時影響解讀。","對照寬鬆 A2。"),
        ("原始比例",f"路口區塊距離占比 {d['share']:.1%}。","保留比例解釋。","離散不同使平均距離不均。","對照備選尺度下穩定性。"),
        ("StandardScaler",f"最大／最小非零變異 {a2['variance_ratio_nonzero']:.2f} 倍。","評估等特徵平均平方差。","低變異或不穩定量可能被放大。","分年度估計及檢查極端值。"),
        ("RobustScaler",f"最大 VIF {maxvif:.2f}，離散與線性冗餘為不同問題。","以中位數與 IQR 評估尺度。","小 IQR 或大量同值可使縮放敏感。","查同一期間個別分布及零 IQR。"),
        ("Feature Block Weighting","單位變異下，A2 時段占四個特徵的份額。","比較面向等權概念。","候選區塊來自研究定義。","審查區塊設計並比較穩定性。"),
        ("低分母門檻",f"A2 門檻最大 |Δr| {max(shifts):.3f}。","檢查低分母敏感度。","樣本涵蓋同時改變。","比較地理保留率及統計不確定性。"),
        ("Empirical Bayes Smoothing",f"A2 門檻最大 |Δr| {max(shifts):.3f}。","小分母離散化可另比較收縮。","先驗及收縮可改變相對位置。","於 3.5 評估，Route B 僅使用 2024。"),
        ("PCA 候選",f"A2 條件數 {a2['condition_number']:.2f}。","可評估降維或保留原可解釋欄位。","分量可能混合概念，選維待定。","於 3.6 評估訓練期穩定與解讀。"),
        ("特徵冗餘",f"最高 |r| 組 {ABBR[highest[0]]}／{ABBR[highest[1]]}，r={highest[2]:.3f}。","優先核對定義及分母。","相關可受樣本組成及尺度影響。","比較秩、VIF、替換規格及圖形。"),
    ]
    route = "Route A S0 Pooled" if cohort.endswith("Pooled") else "Route B S0 2024-only"
    return [{"method":m,"evidence":v,"rationale":why,"drawback_and_limit":lim,
             "route":route,"next_validation":check} for m,v,why,lim,check in evidence]


def compute(registry, frames, eligibility, distributions):
    groups = audit.samples(frames)
    a1, a2 = (registry["candidate_feature_sets"][k] for k in ("A1","A2"))
    assert a1==[c for b in list(BLOCKS.values())[:3] for c in b] and a2==a1+[INJURY]
    feature_sets = {"A1":a1,"A2":a2,"A1-strict":[STRICT if c==BROAD else c for c in a1],
                    "A2-strict":[STRICT if c==BROAD else c for c in a2],"ten_diagnostic":a2+[STRICT]}
    contracts = audit.ratio_contracts(registry).to_dict("records")
    defs, dependence = definitions(groups, registry, contracts)
    cohorts = [("S0","Pooled"),("S0","2024"),("S0","2025"),("S1","Pooled"),("S2","Pooled"),("S3","Pooled")]
    matrices, pair_inventory, ranking, covariance, scales, blocks = {},{},{},{},{},{}
    var32 = {(r["specification"],r["period"],r["feature"]): r["variance"] for r in distributions["accident_distributions"]}
    for spec,period in cohorts:
        cohort = f"{spec}/{period}"
        frame = groups[spec,period]
        matrices[cohort],pair_inventory[cohort],ranking[cohort] = {},{},{}
        covariance[cohort],scales[cohort],blocks[cohort] = {},{},{}
        for label, names in feature_sets.items():
            record = matrix(frame,names,spec,period)
            matrices[cohort][label] = record
            pair_rows = pairs(record,dependence)
            assert len(pair_rows)==len(names)*(len(names)-1)//2
            pair_inventory[cohort][label] = pair_rows
            ranking[cohort][label] = {
                k:sorted(pair_rows,key=lambda r:-r[k])[:10] for k in
                ("abs_pearson","abs_spearman","absolute_method_difference")}
            ranking[cohort][label]["high_pairs"] = [r for r in pair_rows if max(r["abs_pearson"],r["abs_spearman"])>=.7]
            if label=="ten_diagnostic":
                continue
            cov = redundancy(frame,names)
            assert all(frame[c].notna().sum()==record["complete_N"] for c in names)
            assert np.allclose(cov["variance"],[var32[spec,period,c] for c in names],rtol=1e-11,atol=1e-14)
            cov["unit32_variance_match"] = True
            covariance[cohort][label] = cov
            scales[cohort][label] = distance(frame,names)
            blocks[cohort][label] = block_dependence(pair_rows,names)
        matrices[cohort]["ten_diagnostic_pairwise"] = matrix(frame,feature_sets["ten_diagnostic"],spec,period,"pairwise")

    sensitivities, replacements, injury_profiles, threshold_redundancy = [],[],[],[]
    old = {(r["specification"],r["period"],r["feature_set"],r["definition"],r["threshold"]):r for r in eligibility["eligibility"]}
    observed_counts = []
    for spec,period in cohorts[:4]:
        cohort = f"{spec}/{period}"
        frame = groups[spec,period]
        for label,names in list(feature_sets.items())[:4]:
            for threshold in THRESHOLDS:
                policy = {}
                for definition in ("A_count_valid","B_min_denominator"):
                    keep = audit.eligibility(frame,names,pd.DataFrame(contracts),threshold,definition)
                    selected = frame.loc[keep]
                    n, accidents = len(selected),int(selected.observed_accident_count.sum())
                    if label in ("A1","A2"):
                        previous = old[spec,period,label,definition,threshold]
                        assert (n,accidents)==(previous["retained_N"],previous["retained_accidents"])
                    policy[definition] = (selected, n, accidents)
                count,min_den = (policy[k][0] for k in ("A_count_valid","B_min_denominator"))
                ids_a,ids_b = set(count.village_id),set(min_den.village_id)
                raw_count = frame.observed_accident_count.ge(threshold)
                ids_raw = set(frame.loc[raw_count,"village_id"])
                if label in ("A1","A2"):
                    previous = old[spec,period,label,"A_count_only",threshold]
                    assert (len(ids_raw),int(frame.loc[raw_count,"observed_accident_count"].sum()))==(
                        previous["retained_N"],previous["retained_accidents"])
                observed_counts.append({"cohort":cohort,"feature_set":label,"threshold":threshold,
                    "count_only_N":len(ids_raw),"count_only_accidents":int(frame.loc[raw_count,"observed_accident_count"].sum()),
                    "count_only_ids":sorted(ids_raw),"count_only_equals_minimum":ids_raw==ids_b,
                    "count_valid_equals_minimum":ids_a==ids_b,"count_valid_only":sorted(ids_a-ids_b),
                    "minimum_only":sorted(ids_b-ids_a),"count_only_not_minimum":sorted(ids_raw-ids_b)})
                for definition,(selected,n,accidents) in policy.items():
                    current = matrix(selected,names,spec,period)
                    sensitivities.append({"cohort":cohort,"feature_set":label,"threshold":threshold,"definition":definition,
                       "retained_N":n,"retained_accidents":accidents,"source_candidate_N":len(frame),
                       "village_ids":sorted(selected.village_id),"matrix":current,
                       "comparison":compare(matrices[cohort][label],current)})
                    if label=="A2" and definition=="B_min_denominator":
                        injury_profiles.append({"cohort":cohort,"threshold":threshold,
                            "pairs":[r for r in pairs(current,dependence) if INJURY in (r["feature_a"],r["feature_b"])]})
                    if label in ("A1","A2") and definition=="B_min_denominator" and spec=="S0" and period in ("Pooled","2024") and threshold in (5,10,20):
                        threshold_redundancy.append({"cohort":cohort,"feature_set":label,"threshold":threshold,
                                                     **redundancy(selected,names)})
                    if label in ("A1","A2") and definition=="B_min_denominator":
                        common_names = list(dict.fromkeys(names+[STRICT]))
                        combined = matrix(selected,common_names,spec,period)
                        strict_names = [STRICT if c==BROAD else c for c in names]
                        assert selected[strict_names].notna().all().all()
                        replacements.append({"cohort":cohort,"feature_set":label,"threshold":threshold,
                            "retained_N":n,"with_both_definitions":combined,
                            "replacement_minus_broad":compare(current,matrix(selected,strict_names,spec,period))})

    changes_year, changes_spec = [],[]
    for label,names in feature_sets.items():
        y24,y25 = (groups["S0",year].set_index("village_id").sort_index() for year in ("2024","2025"))
        ids = y24.dropna(subset=names).index.intersection(y25.dropna(subset=names).index)
        for sample in ("annual_complete","common_valid"):
            first,second = (matrices["S0/2024"][label],matrices["S0/2025"][label]) if sample=="annual_complete" else (
                matrix(y24.loc[ids],names,"S0","2024"),matrix(y25.loc[ids],names,"S0","2025"))
            changes_year.append({"feature_set":label,"sample":sample,"direction":"2025 minus 2024",
                                 "common_village_ids":ids.tolist() if sample=="common_valid" else None,
                                 "first":first,"second":second,"comparison":compare(first,second)})
        base = groups["S0","Pooled"].set_index("village_id").sort_index()
        for spec in ("S1","S2","S3"):
            other = groups[spec,"Pooled"].set_index("village_id").sort_index()
            ids = base.dropna(subset=names).index.intersection(other.dropna(subset=names).index)
            first,second = (matrix(f.loc[ids],names,s,"Pooled") for f,s in [(base,"S0"),(other,spec)])
            changes_spec.append({"specification":spec,"feature_set":label,"direction":f"{spec} minus S0",
                                 "matched_N":len(ids),"ids":ids.tolist(),"comparison":compare(first,second)})
    fences = {r["feature"]:r for r in distributions["accident_distributions"]
              if r["specification"]=="S0" and r["period"]=="Pooled"}
    loo = influence(groups["S0","Pooled"],a2,contracts,matrices["S0/Pooled"]["A2"],fences)
    assert all(sum(name in r["unit32_iqr_features"] for r in loo["village_results"])==fences[name]["iqr_flag_N"]
               for name in a2 if fences[name]["fence_applicable"])
    assert len(loo["pair_order"])==36
    ext,overlap = external_matrices(groups,registry)
    return {"feature_sets":feature_sets,"candidate_blocks":BLOCKS,"definitions":defs,"definition_pairs":list(dependence.values()),
            "matrices":matrices,"pair_inventory":pair_inventory,"ranking":ranking,
            "covariance_and_redundancy":covariance,"threshold_redundancy":threshold_redundancy,
            "distance":scales,"block_dependence":blocks,"threshold_sensitivity":sensitivities,
            "eligibility_set_comparison":observed_counts,"leave_one_village_out":loo,
            "annual_changes":changes_year,"specification_changes":changes_spec,"intersection_replacements":replacements,
            "injury_A1_threshold_profiles":injury_profiles,"external_matrices":ext,"injury_C_pairs":overlap,
            "method_candidates":evaluate_methods(matrices,covariance,scales,sensitivities,"S0/Pooled")+
                               evaluate_methods(matrices,covariance,scales,sensitivities,"S0/2024")}


def save(root, validation, tables):
    directory = Path(root)/ASSETS
    directory.mkdir(parents=True,exist_ok=True)
    path = directory/"dependence_tables.json"
    payload = {"unit":"3.3","formal_inputs":validation["five_output_hashes"],"handoff":prior.HANDOFF|HANDOFF32,
               "methods":{"A_missing":"complete cases per feature set; ten-variable pairwise supplemental",
                 "minimum_valid_N":3,"weights":"equal villages","rank_ties":"average ranks, recomputed each sample",
                 "covariance_ddof":1,"rank":"SVD above dimension * machine epsilon * largest singular value",
                 "VIF":"centered columns (implicit intercept); least-squares projection of each active feature; residual/TSS <= 1e-12 -> infinite flag; constant -> null",
                 "sign_tolerance":TOL,"distance":"unordered distinct pairs; raw 2 * sample variance; unit variance 2 if nonconstant; equal-block uses 1 / active feature count in block; normalize shares by total; constants contribute zero",
                 "interpretation":"descriptive correlation, no tests or data-driven final policy"},
               "tables":tables}
    path.write_bytes((json.dumps(audit.clean(payload),ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n").encode("utf8"))
    return path


FIGURES = {
    "01_correlation_matrices.png":"十比例 Pearson、Spearman 與方法差",
    "02_pair_scatter.png":"相關最高與方法差最大的配對",
    "03_thresholds.png":"低有效分母門檻敏感度",
    "04_influence.png":"逐次省略一里的絕對最大係數變動",
    "05_annual_changes.png":"年度相關結構差",
    "06_specification_changes.png":"配對規格相關結構差",
    "07_intersection.png":"寬鬆與嚴格路口比較",
    "08_injury_overlap.png":"多人受傷與 A1 及 C",
    "09_block_dependence.png":"候選區塊內與區塊間依賴",
    "10_distance_contribution.png":"三種候選尺度的平均平方距離占比",
}


def plots(root, frames, tables):
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    available = {f.name for f in font_manager.fontManager.ttflist}
    font = next(f for f in ("Microsoft JhengHei","Noto Sans CJK TC") if f in available)
    plt.rcParams.update({"font.family":font,"axes.unicode_minus":False,"font.size":10})
    directory = Path(root)/ASSETS
    outputs = []
    pooled = audit.samples(frames)["S0","Pooled"]
    all_ten = tables["matrices"]["S0/Pooled"]["ten_diagnostic"]
    rank = tables["ranking"]["S0/Pooled"]
    full = tables["matrices"]["S0/Pooled"]["A2"]
    names = all_ten["features"]
    colors = ("#245d86","#a55423","#3f8b74","#7e638d")

    def finish(fig,name,context):
        height = fig.get_figheight()
        fig.suptitle(FIGURES[name], y=1-.08/height, va="top", fontsize=15)
        fig.text(.5,1-.37/height,context,va="top",ha="center",fontsize=10)
        fig.subplots_adjust(left=.08,right=.94,bottom=.16,top=1-1.00/height,wspace=.4,hspace=.48)
        if name in ("04_influence.png","08_injury_overlap.png","10_distance_contribution.png"):
            fig.subplots_adjust(left=.15)
        path = directory/name
        fig.savefig(path,dpi=135,bbox_inches="tight",pad_inches=.16)
        plt.show()
        plt.close(fig)
        outputs.append(path)

    def heat(ax,values,labels,title,limit,absolute=False,annotate=True):
        mat = np.array(values,dtype=float)
        cmap = "Blues" if absolute else "RdBu_r"
        im = ax.imshow(mat,vmin=0 if absolute else -limit,vmax=limit,cmap=cmap)
        ax.set(xticks=range(len(labels)),yticks=range(len(labels)),xticklabels=labels,yticklabels=labels,title=title)
        ax.tick_params(axis="x",labelrotation=42,labelsize=8)
        ax.tick_params(axis="y",labelsize=8)
        if annotate:
            for (i,j), v in np.ndenumerate(mat):
                ax.text(j,i,f"{v:.2f}" if np.isfinite(v) else "—",ha="center",va="center",
                        color="white" if np.isfinite(v) and abs(v)>limit*.72 else "#222222",fontsize=7.5)
        return im

    fig, axes = plt.subplots(1,3,figsize=(15,5.6))
    vals = np.array(all_ten["pearson"])-np.array(all_ten["spearman"])
    for ax, data, title, lim in zip(axes,[all_ten["pearson"],all_ten["spearman"],vals],
                                      ["Pearson r","Spearman ρ","Pearson 減 Spearman"],[1,1,.25]):
        im = heat(ax,data,[ABBR[c] for c in names],title,lim)
        fig.colorbar(im,ax=ax,fraction=.043)
    finish(fig,"01_correlation_matrices.png","S0 Pooled 十項診斷，456 完整有效里，等權。兩種相關共用 -1 至 1。")

    selected = [rank["ten_diagnostic"]["abs_pearson"][0],rank["A2"]["abs_pearson"][0],
                rank["ten_diagnostic"]["absolute_method_difference"][0]]
    fig, axes = plt.subplots(1,3,figsize=(13,4.8))
    for ax,r,title in zip(axes,selected,["十項最高 |r|","A2 最高 |r|","最大方法差"]):
        a,b = r["feature_a"],r["feature_b"]
        ax.scatter(pooled[a],pooled[b],s=14,alpha=.4,color=colors[0])
        ax.set(xlabel=ABBR[a]+"比例",ylabel=ABBR[b]+"比例",title=title+f"\nr={r['pearson']:.3f}，ρ={r['spearman']:.3f}")
    finish(fig,"02_pair_scatter.png","S0 Pooled 十比例及 A2 的完整有效樣本，各配對 456 里。點為同一行政里。")

    q = [r for r in tables["threshold_sensitivity"] if r["feature_set"]=="A2" and r["definition"]=="B_min_denominator"]
    fig, axes = plt.subplots(2,2,figsize=(12,7.6))
    for ax,cohort in zip(axes.flat,dict.fromkeys(r["cohort"] for r in q)):
        rows = [r for r in q if r["cohort"]==cohort]
        for method,color in zip(METHODS,colors):
            ax.plot([r["threshold"] for r in rows],[r["comparison"][method]["max_abs_difference"] for r in rows],
                    "o-",color=color,label=method)
        ax.set(title=cohort,xlabel="最小有效分母門檻（起）",ylabel="相對門檻 0 的最大 |Δ|")
        ax.annotate(f"N {rows[0]['retained_N']} → {rows[-1]['retained_N']} 里",(.03,.93),xycoords="axes fraction")
    axes[0,0].legend(fontsize=9,loc="lower right")
    finish(fig,"03_thresholds.png","A2 每組完整有效、等權。比較 36 個係數，門檻依共同最小分母。")

    loo = tables["leave_one_village_out"]
    fig, axes = plt.subplots(1,2,figsize=(14,5.5))
    for ax,method,color in zip(axes,METHODS,colors):
        qs = sorted((r for r in loo["largest_by_pair"] if r["method"]==method),key=lambda r:abs(r["delta"]))[-7:]
        ax.barh(range(len(qs)),[r["delta"] for r in qs],color=color)
        ax.set(yticks=range(len(qs)),yticklabels=[f"{ABBR[r['feature_a']]}／{ABBR[r['feature_b']]} · {r['village']}" for r in qs],
               title=method,xlabel="省略該里後係數減全樣本係數")
        ax.tick_params(axis="y",labelsize=8)
        ax.axvline(0,color="#777777",lw=.8)
    finish(fig,"04_influence.png","S0 Pooled A2，基準 456 里，逐次比較 455 里。每個配對取變動最大的個案。")

    years = [r for r in tables["annual_changes"] if r["feature_set"]=="A2"]
    specs = [r for r in tables["specification_changes"] if r["feature_set"]=="A2"]
    limit = max(r["comparison"][m]["max_abs_difference"] for r in years+specs for m in METHODS)
    limit = max(.05,np.ceil(limit*20)/20)
    labels = [ABBR[c] for c in full["features"]]
    for rows,nfile in [(years,"05_annual_changes.png"),(specs,"06_specification_changes.png")]:
        fig, axes = plt.subplots(2,len(rows),figsize=(5.1*len(rows),9.2),squeeze=False)
        for j,r in enumerate(rows):
            for i,method in enumerate(METHODS):
                sample = {"annual_complete":"各年完整","common_valid":"共同有效"}.get(r.get("sample"),r["direction"])
                im = heat(axes[i,j],r["comparison"][method]["matrix_difference"],labels,f"{method} · {sample}",limit)
                fig.colorbar(im,ax=axes[i,j],fraction=.042)
        context = ("S0 A2 等權，2025 減 2024。各年完整 N=456／455，共同有效 N=455／455。"
                   if rows is years else "Pooled A2 等權，同 456 里完整配對，替代規格減 S0。")
        finish(fig,nfile,context)

    fig,axes = plt.subplots(1,2,figsize=(11.7,5.1))
    axes[0].scatter(pooled[STRICT],pooled[BROAD],s=14,alpha=.4,color=colors[0])
    axes[0].plot([0,1],[0,1],ls=":",color="#777777")
    axes[0].set(xlim=(0,1),ylim=(0,1),xlabel="嚴格路口比例",ylabel="路口及附近比例",title="同里兩定義")
    qs = [r for r in tables["intersection_replacements"] if r["feature_set"]=="A2" and r["cohort"]=="S0/Pooled"]
    for method,color in zip(METHODS,colors):
        axes[1].plot([r["threshold"] for r in qs],[r["replacement_minus_broad"][method]["max_abs_difference"] for r in qs],
                     "o-",color=color,label=method)
    axes[1].set(xlabel="最小有效分母門檻（起）",ylabel="替代後最大 |Δ|",title="替換路口欄位對 A2 係數的影響")
    axes[1].legend(fontsize=9)
    finish(fig,"07_intersection.png","S0 Pooled A2 等權，完整有效 456 里。門檻 50 比較 333 里。")

    fig, axes = plt.subplots(1,2,figsize=(13,5.6))
    others = [r for r in tables["pair_inventory"]["S0/Pooled"]["A2"] if INJURY in (r["feature_a"],r["feature_b"])]
    overlap = [r for r in tables["injury_C_pairs"] if r["period"]=="Pooled"]
    for ax,rs,lab,title in [(axes[0],others,[ABBR[r["feature_a"]] for r in others],"多人受傷與 A1"),
                             (axes[1],overlap,["受傷總數","每起平均受傷","事故數","有效受傷事故數"],"多人受傷與 C")]:
        for i,(method,color) in enumerate(zip(METHODS,colors)):
            ax.barh(np.arange(len(rs))+(i-.5)*.34,[r[method] for r in rs],height=.32,label=method,color=color)
        ax.set(xlim=(-1,1),yticks=range(len(rs)),yticklabels=lab,xlabel="相關係數",title=title)
        ax.legend(fontsize=8,loc="lower right")
    finish(fig,"08_injury_overlap.png","S0 Pooled，等權。A2 完整有效，A–C 逐對有效，各配對 456 里。")

    fig,axes = plt.subplots(1,2,figsize=(10.8,5.1))
    block_rows = tables["block_dependence"]["S0/Pooled"]["A2"]
    block_labels = list(BLOCKS)
    for ax,method in zip(axes,METHODS):
        mat = np.full((4,4),np.nan)
        for r in block_rows:
            if r["method"]==method and r["pair_count"]:
                i,j = (block_labels.index(r[k]) for k in ("block_a","block_b"))
                mat[i,j]=mat[j,i]=r["mean_absolute"]
        im = heat(ax,mat,["時段","路口","碰撞","受傷"],method,1,absolute=True)
        fig.colorbar(im,ax=ax,fraction=.046)
    finish(fig,"09_block_dependence.png","S0 Pooled A2 完整有效 456 里。顯示不重複配對均值，單欄區塊內為不適用。")

    fig,axes=plt.subplots(2,2,figsize=(13,7.9),sharex=True)
    for ax,(key,d) in zip(axes.flat,tables["distance"]["S0/Pooled"].items()):
        labs=["原比例","各特徵單位變異","單位變異且等區塊"]
        ds=["raw_equal","unit_variance_equal","unit_variance_equal_block"]
        left=np.zeros(3)
        for b,color,name in zip(BLOCKS,colors,["時段","路口","碰撞","受傷"]):
            q=[next((r["share"] for r in d["blocks"] if r["design"]==s and r["block"]==b),0)*100 for s in ds]
            ax.barh(range(3),q,left=left,color=color,label=name)
            left+=q
        ax.set(yticks=range(3),yticklabels=labs,title=key,xlabel="平均平方距離占比 (%)",xlim=(0,100))
    handles,labels = axes[0,1].get_legend_handles_labels()
    fig.legend(handles,labels,fontsize=9,ncol=4,loc="lower center",bbox_to_anchor=(.55,.035))
    finish(fig,"10_distance_contribution.png","S0 Pooled 完整有效 456 里，不重複、無自身配對。呈現解析式候選尺度。")
    return outputs,font
