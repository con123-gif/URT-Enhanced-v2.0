"""Trace the relaxed successive departures on the first observed graph of each cage."""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from zipfile import ZipFile

import networkx as nx
import numpy as np


def get_positions(source):
    if source.suffix == ".zip":
        with ZipFile(source) as archive, archive.open("t19508i.txt") as records:
            x = np.loadtxt(records)
    else:
        with gzip.open(source, "rt") as records:
            x = np.loadtxt(records)
    frames = x[:, 3].astype(int)
    labels, indices = np.unique(x[:, 4].astype(int), return_inverse=True)
    first = int(min(frames))
    positions = np.full((int(max(frames)) - first + 1, len(labels), 3), np.nan)
    positions[frames - first, indices] = x[:, :3]
    return positions, first, labels


def extract(source):
    positions, first, labels = get_positions(source)
    certified = {
        (time, center, tuple(shell))
        for time, center, shell in json.loads(source.with_suffix(".certified.json").read_text())
    }
    pairs = []
    for time, center, shell, edges in json.loads(source.with_suffix(".cages.json").read_text()):
        seq = positions[time - first:, np.searchsorted(labels, [center, *shell])]
        missing = np.flatnonzero(~np.isfinite(seq).all(axis=(1, 2)))
        if len(missing):
            seq = seq[:missing[0]]
        tracer, outer = seq[:, 0, :], seq[:, 1:, :]
        hub = np.linalg.norm(tracer - outer.mean(axis=1), axis=1)
        ports = np.linalg.norm(tracer[:, None, :] - outer, axis=2)
        word = np.argmin(np.column_stack((hub, ports)), axis=1)
        exits = np.flatnonzero((word[:-1] == 0) & (word[1:] != 0)) + 1
        returns = np.flatnonzero((word[:-1] != 0) & (word[1:] == 0)) + 1
        # All seeds start at the centroid region. Any last unmatched departure is censored.
        assert word[0] == 0 and len(exits) - len(returns) in (0, 1)
        completed = list(zip(exits, returns))
        if len(completed) < 2:
            continue
        graph = nx.Graph()
        graph.add_edges_from(edges)
        for (out0, in0), (out1, in1) in zip(completed, completed[1:]):
            assert out0 < in0 < out1 < in1
            port0, port1 = shell[word[out0]-1], shell[word[out1]-1]
            pairs.append(dict(file=source.name, seed_frame=time, center=center,
                              seed_shell=shell, certified_seed=(time, center, tuple(shell)) in certified,
                              departure_frames=[time+int(out0), time+int(out1)],
                              return_frames=[time+int(in0), time+int(in1)],
                              departure_port_ids=[port0, port1],
                              seed_graph_distance=nx.shortest_path_length(graph, port0, port1)))
    return pairs


def summarize(pairs):
    counts = Counter(row["seed_graph_distance"] for row in pairs)
    return dict(pairs_by_original_graph_distance=[counts[d] for d in range(4)],
                distinct_tagged_particles=len({(row["file"], row["center"]) for row in pairs}),
                distinct_tag_and_departure_time_pairs=len({
                    (row["file"], row["center"], *row["departure_frames"]) for row in pairs
                }))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="Working directory from a full replay.py run")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    records = json.loads((here / "results.json").read_text())
    pairs = []
    for name in sorted(records["samples"]):
        rows = extract(args.work / name / name)
        sample = records["samples"][name]
        for group, subset in (("all_seeds", rows), ("certified_seeds", [r for r in rows if r["certified_seed"]])):
            assert len(subset) == sample[group]["stats"]["original_ids_only"]["successive_complete_pairs"]
        pairs.extend(rows)
    output = dict(all_seeds=summarize(pairs), certified_seeds=summarize([r for r in pairs if r["certified_seed"]]),
                  pairs=pairs)
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
