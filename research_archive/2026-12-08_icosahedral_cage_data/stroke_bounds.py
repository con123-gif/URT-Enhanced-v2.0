"""Check parameter-free recorded stroke comparisons, adjusted for searching traces."""
import csv
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from persistence_test import integrated_factor

BASE = Path(__file__).resolve().parent


def bounds(folder):
    with (folder / "per_center.csv").open(newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if r["first_intact_seed"] == "1"]
    best = (Fraction(0),)
    for row in rows:
        centre, repeats, pairs = map(int,(row["center"],row["repeat"],row["pair_count"]))
        weight = Fraction(1,7*(centre+1)*(centre+2))
        e = weight*integrated_factor(repeats,pairs-repeats,Fraction(129,868))
        best = max(best, (e, row["source"], centre, repeats, pairs))
    return best


def make_witnesses(path, destination):
    import sys
    import numpy as np
    sys.path.insert(0,str(BASE/"weeks"))
    from mobile import load_positions

    all_rows = [r for r in map(json.loads, path.open()) if "first_intact_seed" in r["groups"]]
    best = {}
    for source in sorted({r["source"] for r in all_rows}):
        inputs = list(destination.rglob(source))
        raw, = [p for p in inputs if p.is_file()]
        t0, ids, xyz = load_positions(raw)
        for row in (r for r in all_rows if r["source"] == source):
            centre, seed, shell, steps = row["center"], row["seed"], row["shell"], row["strokes"]
            sites = xyz[seed-t0,np.searchsorted(ids,shell)]
            axes = np.abs(sites-sites.mean(axis=0)).argmax(axis=1)
            tally = Counter(s[2] for s in steps)
            # For fixed n the evidence is increasing in the number of visits.
            for group, permitted in (("all",list(shell)),("lateral",[k for k,ax in zip(shell,axes) if ax != 2])):
                if not permitted or not steps:
                    continue
                site = max(permitted,key=lambda j:tally[j])
                hits, n = tally[site], len(steps)
                w = Fraction(1,7*12*(centre+1)*(centre+2))
                e = w*integrated_factor(hits,n-hits)
                if group not in best or e > best[group][0]:
                    best[group]=(e,dict(source=source, centre=centre, seed=seed, site=site,
                         hits=hits, strokes=n, certified=row["groups"].count("first_intact_seed_if_certified")>0,
                         seed_dominant_axis="xyz"[axes[shell.index(site)]]))
    return {g:{**row,"simultaneous_upper_p_bound":float(min(1, 1/e))} for g,(e,row) in best.items()}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event-ledger", type=Path)
    parser.add_argument("--input-data", type=Path)
    args = parser.parse_args()
    best = bounds(BASE/"stroke_control")
    print("Current conditional repeat check:",best[1:], f"upper p-bound {float(min(1,1/best[0])):.8g}")
    if bool(args.event_ledger) != bool(args.input_data):
        parser.error("both --event-ledger and --input-data are required to replay the port scan")
    if args.event_ledger:
        print(json.dumps(make_witnesses(args.event_ledger, args.input_data),indent=2))
