"""Recompute the headline comparisons from the per-tracer and per-cage ledgers."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEEKS = ROOT / "weeks"


def read(path):
    return json.loads(path.read_text())


def count_tracers():
    by_dataset = read(WEEKS / "turning/summary.json")["datasets"]
    with (WEEKS / "turning/per_centre.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))
    columns = ["repeats", "neighbours", "two_edges", "antipodes"]
    for name, expected_sets in by_dataset.items():
        raw_name = name + (".zip" if name == "t19508i" else ".gz")
        for selection, expected in expected_sets.items():
            tracer_rows = [r for r in rows if r["file"] == raw_name and int(r[selection])]
            assert len({r["centre_id"] for r in tracer_rows}) == len(tracer_rows) == expected["centers"]
            counts = [sum(int(r[c]) for r in tracer_rows) for c in columns]
            first = [sum(r["first_distance"] == str(d) for r in tracer_rows) for d in range(4)]
            assert counts == expected["distance_histogram"] and first == expected["first_pair_histogram"]
            assert sum(int(r["frames"]) for r in tracer_rows) == expected["frames"]
            assert sum(int(r["n_peaks"]) for r in tracer_rows) == expected["peaks"]
            assert sum(counts) == expected["pairs"] and sum(first) == expected["centers_with_pair"]
            if selection == "first_intact_seed":
                assert 4*counts[0] > sum(counts) and 4*first[0] > sum(first)
    first_sets = [s["first_intact_seed"] for s in by_dataset.values()]
    counts = [sum(s["distance_histogram"][d] for s in first_sets) for d in range(4)]
    first = [sum(s["first_pair_histogram"][d] for s in first_sets) for d in range(4)]
    assert counts == [22420,11004,907,107] and first == [577,411,53,2]
    print(f"Repeated directions {counts[0]}/{sum(counts)}; first pair per tracer {first[0]}/{sum(first)}")


def check_cages():
    data = read(WEEKS / "results.json")
    assert len(data["samples"]) == len(read(WEEKS / "sources.json")) == 7
    assert sum(s["geometry"]["frames"] for s in data["samples"].values()) == 2172
    assert sum(s["geometry"]["counts"]["particles_processed"] for s in data["samples"].values()) == 8145879
    cells = [s["all_seeds"]["stats"]["all_intact_segments"] for s in data["samples"].values()]
    assert sum(c["tracked_frames"] for c in cells) == 180441
    assert sum(c["port_frames"] for c in cells) == 0
    relaxed = read(WEEKS / "relaxed_pairs.json")["pairs"]
    assert [sum(r["seed_graph_distance"] == d for r in relaxed) for d in range(4)] == [24,9,3,0]
    assert len({(r["file"], r["center"], *r["departure_frames"]) for r in relaxed}) == len(relaxed) == 36
    print("Seven recordings, 180441 intact cage/frame observations, zero observed port regions.")


if __name__ == "__main__":
    check_cages()
    count_tracers()
    with (ROOT/"stroke_control/per_center.csv").open(newline="") as src:
        strokes = [row for row in csv.DictReader(src) if row["first_intact_seed"]=="1"]
    assert (sum(int(r["repeat"]) for r in strokes), sum(int(r["pair_count"]) for r in strokes)) == (8394,33787)
    first = [r["first_distance"] for r in strokes if r["first_distance"] != ""]
    assert (first.count("0"),len(first)) == (222,976)
    print("Stroke vectors: 8394/33787 repeats, including 222/976 first pairs.")
