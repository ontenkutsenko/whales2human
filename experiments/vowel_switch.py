"""NEW. Does another whale's coda change the tag wearer's next coda vowel?

Plan: theories/current/vowel-switch.md (first commit on the branch, frozen before scoring).
Standard library only. Inputs (checksums verified):
  --vowels  Project CETI coda-vowel-phonology codamd.csv (commit be751b8)
  --timing  S14 dswp-2014-2016-retagged-maor-2025.csv (commit 01abf1b)

    python3 -I experiments/vowel_switch.py --vowels "$D/V/codamd.csv" --timing "$D/S14/dswp-2014-2016-retagged-maor-2025.csv"
"""
import argparse
import csv
import hashlib
import random
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import mean

SHA = {
    "timing": "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856",
}
DEV = {"sw106": "2014-04-16", "sw114": "2014-04-24", "sw119": "2014-04-29", "sw061": "2015-03-02",
       "sw078": "2015-03-19", "sw085": "2015-03-26", "sw090": "2015-03-31"}
HOLDOUT = {"sw103": "2016-04-12"}
MAX_GAP, GUARD_S = 60.0, 1.0


def check(path, key, expected):
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if expected and got != expected:
        raise ValueError(f"{path.name}: SHA-256 {got} differs from the release recorded in SOURCES.md")


def load(vowels, timing):
    vm = {}
    with vowels.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            vm[int(r["codanum"])] = r
    recs = defaultdict(list)
    with timing.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            tag5 = r["Tag"][:5]
            date = DEV.get(tag5) or HOLDOUT.get(tag5)
            if not date or r["Focal"] == "":
                continue
            num = int(float(r["codaNUM2018"])) if r["codaNUM2018"] else None
            recs[r["REC"]].append(dict(
                date=date, split="dev" if tag5 in DEV else "holdout", rec=r["REC"],
                focal=r["Focal"].startswith("1"), t=float(r["TsTo"]), dur=float(r["Duration"]), num=num,
                vowel=(vm[num]["handv"] if num in vm else ""), ctype=(vm[num]["codatype"] if num in vm else None),
            ))
    return recs


def pairs(recs):
    out, counts = [], defaultdict(int)
    for rec in sorted(recs):
        seq = sorted(recs[rec], key=lambda c: c["t"])
        foc = [c for c in seq if c["focal"]]
        for a, b in zip(foc, foc[1:]):
            counts["consecutive wearer pairs"] += 1
            gap = b["t"] - a["t"]
            if gap > MAX_GAP:
                counts["gap > 60 s"] += 1
                continue
            if a["vowel"] not in ("a", "i") or b["vowel"] not in ("a", "i"):
                counts["a vowel unlabelled or not in vowel table"] += 1
                continue
            others = [c for c in seq if not c["focal"] and a["t"] < c["t"] < b["t"]]
            near = any(c["t"] < b["t"] + b["dur"] and c["t"] + c["dur"] > b["t"] - GUARD_S for c in others)
            out.append(dict(date=a["date"], split=a["split"], rec=rec, gap=gap, exposed=bool(others),
                            ambiguous=near, switch=a["vowel"] != b["vowel"], same_type=a["ctype"] == b["ctype"],
                            first=a["vowel"], rows=(a["num"], b["num"])))
    return out, counts


def quintile_edges(gaps):
    s = sorted(gaps)
    return [s[int(len(s) * q / 5)] for q in range(1, 5)]


def stratum(p, edges):
    return (p["date"], sum(p["gap"] > e for e in edges))


def mh_rd(ps, edges):
    """Mantel-Haenszel risk difference exposed - unexposed over date x gap-quintile strata."""
    st = defaultdict(lambda: [0, 0, 0, 0])  # exposed switches, exposed n, unexposed switches, unexposed n
    for p in ps:
        s = st[stratum(p, edges)]
        if p["exposed"]:
            s[0] += p["switch"]; s[1] += 1
        else:
            s[2] += p["switch"]; s[3] += 1
    num = den = 0.0
    used = dropped = 0
    for a, n1, c, n0 in st.values():
        if n1 == 0 or n0 == 0:
            dropped += 1
            continue
        w = n1 * n0 / (n1 + n0)
        num += w * (a / n1 - c / n0)
        den += w
        used += 1
    return (num / den if den else float("nan")), used, dropped


def signflip(v):
    obs = abs(mean(v))
    return sum(abs(mean(s * x for s, x in zip(sg, v))) >= obs - 1e-12
               for sg in product((1, -1), repeat=len(v))) / 2 ** len(v)


def analyse(ps, edges, label, perm=False):
    dates = sorted({p["date"] for p in ps})
    rd, used, dropped = mh_rd(ps, edges)
    e = [p for p in ps if p["exposed"]]; u = [p for p in ps if not p["exposed"]]
    print(f"\n== {label}: {len(ps)} pairs ({len(e)} exposed, {len(u)} unexposed) on {len(dates)} dates ==")
    print(f"  raw switch rate exposed {sum(p['switch'] for p in e)}/{len(e)}, "
          f"unexposed {sum(p['switch'] for p in u)}/{len(u)}")
    print(f"  MH risk difference (date x gap quintile) {rd:+.4f}  [strata used {used}, dropped {dropped}]")
    per = []
    for d in dates:
        g = [p for p in ps if p["date"] == d]
        r, us, _ = mh_rd(g, edges)
        ne = sum(p["exposed"] for p in g)
        print(f"    {d}: n={len(g):4d} exposed={ne:4d} switch={sum(p['switch'] for p in g):3d}  RD={r:+.3f}" if us else
              f"    {d}: n={len(g):4d} exposed={ne:4d}  no comparable strata")
        if us:
            per.append((d, r))
    if len(per) >= 2:
        vals = [r for _, r in per]
        print(f"  dates with RD > 0: {sum(v > 0 for v in vals)}/{len(vals)}, date sign-flip p = {signflip(vals):.4f}")
        rng = random.Random(0)
        boots = []
        for _ in range(2000):
            pick = [rng.choice(dates) for _ in dates]
            sample = [p for d in pick for p in ps if p["date"] == d]
            r, us, _ = mh_rd(sample, edges)
            if us:
                boots.append(r)
        boots.sort()
        print(f"  date-cluster bootstrap 95% [{boots[int(.025 * len(boots))]:+.4f}, {boots[int(.975 * len(boots)) - 1]:+.4f}]")
        print("  drop one date: " + ", ".join(f"{d[2:]} {mh_rd([p for p in ps if p['date'] != d], edges)[0]:+.3f}" for d in dates))
    if perm:
        rng = random.Random(0)
        groups = defaultdict(list)
        for p in ps:
            groups[stratum(p, edges)].append(p)
        hits = 0
        for _ in range(5000):
            shuffled = []
            for g in groups.values():
                labels = [p["exposed"] for p in g]
                rng.shuffle(labels)
                shuffled += [dict(p, exposed=l) for p, l in zip(g, labels)]
            hits += abs(mh_rd(shuffled, edges)[0]) >= abs(rd) - 1e-12
        print(f"  within-stratum permutation p = {(hits + 1) / 5001:.4f}")
    return rd


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--vowels", type=Path, required=True)
    ap.add_argument("--timing", type=Path, required=True)
    a = ap.parse_args()
    check(a.vowels, "vowels", VOWELS_SHA)
    check(a.timing, "timing", SHA["timing"])
    ps, counts = pairs(load(a.vowels, a.timing))
    for k, v in counts.items():
        print(f"{k}: {v}")
    dev = [p for p in ps if p["split"] == "dev"]
    hold = [p for p in ps if p["split"] == "holdout"]
    edges = quintile_edges([p["gap"] for p in dev])
    print("gap quintile edges (s): " + ", ".join(f"{e:.2f}" for e in edges))
    analyse(dev, edges, "PRIMARY development", perm=True)
    guard = [p for p in dev if not (p["exposed"] and p["ambiguous"])]
    analyse(guard, edges, f"ARTEFACT GUARD (dropped {len(dev) - len(guard)} exposed pairs with another coda overlapping or within 1 s of the second)")
    analyse([p for p in dev if p["same_type"]], edges, "TYPE GUARD (same coda type)")
    analyse(hold, edges, "HOLDOUT sw103a 2016 (descriptive)")


VOWELS_SHA = "e3fc6b402eeafa94a168ed215255255ed3d3acbeef2d65abe54312526b42a899"

if __name__ == "__main__":
    main()
