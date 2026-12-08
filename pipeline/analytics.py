#!/usr/bin/env python3
"""Rank what works and recommend the next content mix.

Input: a CSV in the shape of templates/performance-log.csv (one row per video
per platform, filled from YouTube/TikTok/Instagram analytics exports, e.g. by
the n8n WF7 workflow).

Score per video (0-100) blends the signals that drive recommendations:
  retention 35% | shares/view 20% | comments/view 15% | subs/view 15% |
  likes/view 10% | CTR 5% (long-form only; Shorts use retention instead)
Each signal is turned into a percentile within the same platform+format, so Shorts
and long-form are never compared directly.

Usage: python3 pipeline/analytics.py templates/performance-log.csv [--min 3]
"""
import argparse
import csv
import sys
from collections import defaultdict
from statistics import mean

WEIGHTS = {"retention": .35, "share_rate": .20, "comment_rate": .15,
           "sub_rate": .15, "like_rate": .10, "ctr": .05}
DIMENSIONS = ("pillar", "cast", "twist_type", "hook_type")
TARGET_MIX = {  # brand-bible default shares; recommendations shift from these
    "daily-life": .25, "office": .20, "tech": .20, "travel": .10,
    "friendship": .10, "motivation": .05, "parody": .10}


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def load(path):
    rows = []
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            v = f(r["views"])
            if v <= 0:
                continue
            r["retention"] = f(r["avg_pct_viewed"])
            r["ctr"] = f(r["ctr"])
            for k, col in (("share_rate", "shares"), ("comment_rate", "comments"),
                           ("sub_rate", "subs_gained"), ("like_rate", "likes")):
                r[k] = f(r[col]) / v
            rows.append(r)
    return rows


def percentile_scores(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[(r["platform"], r["format"])].append(r)
    for grp in groups.values():
        for sig in WEIGHTS:
            vals = sorted(x[sig] for x in grp)
            n = len(vals)
            for x in grp:
                below = sum(1 for v in vals if v < x[sig])
                equal = sum(1 for v in vals if v == x[sig])
                x[f"p_{sig}"] = 100 * (below + 0.5 * equal) / n
        for x in grp:
            w = dict(WEIGHTS)
            if x["format"] == "short":  # CTR is not meaningful for Shorts feed
                w["retention"] += w.pop("ctr")
            x["score"] = sum(x[f"p_{s}"] * wt for s, wt in w.items())


def by_dimension(rows, dim, min_n):
    agg = defaultdict(list)
    for r in rows:
        for val in (r.get(dim) or "").split("|"):
            if val.strip():
                agg[val.strip()].append(r["score"])
    out = [(k, mean(v), len(v)) for k, v in agg.items() if len(v) >= min_n]
    return sorted(out, key=lambda t: -t[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--min", type=int, default=3,
                    help="minimum videos before a category is ranked (default 3)")
    a = ap.parse_args()
    rows = load(a.csv)
    if not rows:
        sys.exit("No rows with views > 0.")
    percentile_scores(rows)

    print(f"# Performance report ({len(rows)} video-platform rows)\n")
    top = sorted(rows, key=lambda r: -r["score"])
    print("## Top 5")
    for r in top[:5]:
        print(f"- {r['video_id']} [{r['platform']}/{r['format']}] score {r['score']:.0f} "
              f"| {r['pillar']} | ret {r['retention']:.0f}% | {r['title']}")
    print("\n## Bottom 3")
    for r in top[-3:]:
        print(f"- {r['video_id']} [{r['platform']}/{r['format']}] score {r['score']:.0f} "
              f"| {r['pillar']} | ret {r['retention']:.0f}% | {r['title']}")

    for dim in DIMENSIONS:
        ranked = by_dimension(rows, dim, a.min)
        if ranked:
            print(f"\n## By {dim}")
            for k, s, n in ranked:
                print(f"- {k:<14} score {s:5.1f}  (n={n})")

    pillars = dict((k, s) for k, s, _ in by_dimension(rows, "pillar", a.min))
    print("\n## Recommended pillar mix for next 2 weeks (needs owner approval)")
    if not pillars:
        print(f"- Not enough data yet (need >= {a.min} videos per pillar). Keep the default mix.")
    else:
        avg = mean(pillars.values())
        mix = {}
        for p, base in TARGET_MIX.items():
            s = pillars.get(p)
            # shift up to +/-50% from the default share, by relative score; keep exploring
            mix[p] = base * (1 + max(-.5, min(.5, (s - avg) / avg))) if s else base
        total = sum(mix.values())
        for p, m in sorted(mix.items(), key=lambda t: -t[1]):
            tag = "" if p in pillars else "  (no data yet - keep testing)"
            print(f"- {p:<12} {100 * m / total:4.0f}%{tag}")

    twists = by_dimension(rows, "twist_type", a.min)
    hooks = by_dimension(rows, "hook_type", a.min)
    print("\n## Next-content suggestions")
    if twists:
        print(f"- Lean on twist type '{twists[0][0]}'; rest '{twists[-1][0]}' for a week.")
    if hooks:
        print(f"- Open more Shorts with hook type '{hooks[0][0]}'.")
    low_ret = [r for r in rows if r["format"] == "short" and r["retention"] < 70]
    if low_ret:
        print(f"- {len(low_ret)} Short(s) under 70% avg viewed: check the first 2 s "
              f"(start on the problem, not the setup).")


if __name__ == "__main__":
    main()
