"""Time-uniform, label-adjusted test of the proposed turning-point interpretation."""
import csv
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent


def integrated_factor(repeats, others, null=Fraction(1, 4)):
    odds = (1-null)/null
    # Integral on [0,1] of (1+odds*t)^repeats (1-t)^others.
    # Expand the first factor. Consecutive terms have the ratio below.
    term = Fraction(1, others+1)
    total = term
    for k in range(repeats):
        term *= odds * Fraction(repeats-k, others+k+2)
        total += term
    return total


def evaluate(rows, group):
    best = None
    for r in rows:
        if r[group] != "1":
            continue
        tag = int(r["centre_id"])
        assert tag >= 0
        repeats = int(r["repeats"])
        other = sum(int(r[key]) for key in ("neighbours","two_edges","antipodes"))
        # Fixed before identifying the strongest track: equal mass by recording,
        # telescoping weights over EVERY possible nonnegative numeric track ID.
        weight = Fraction(1, 7*(tag+1)*(tag+2))
        evidence = weight*integrated_factor(repeats, other)
        if best is None or evidence > best[0]:
            best = (evidence, r["file"], tag, repeats, other)
    return min(Fraction(1), 1/best[0]), best[1:]


def main():
    with (BASE/"weeks/turning/per_centre.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len({r["file"] for r in rows}) == 7
    assert integrated_factor(0,0)==1 and integrated_factor(1,1)==1
    for group in ("first_intact_seed","first_intact_seed_if_certified"):
        prob, witness = evaluate(rows, group)
        print(group, witness, "simultaneous upper p-bound", f"{float(prob):.8g}")


if __name__ == "__main__":
    main()
