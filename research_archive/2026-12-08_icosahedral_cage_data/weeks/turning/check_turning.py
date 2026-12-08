"""Count directions at strict radial maxima of tagged centres in measured cages."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mobile import load_positions, supporting_frames


def seed_key(seed):
    start, central, shell = seed[:3]
    return start, central, tuple(sorted(shell))


def intact_start_segment(positions, first_frame, ids, seed):
    start, central, shell, edges = seed
    labels = [central, *shell]
    idx = np.searchsorted(ids, labels)
    if len(set(labels)) != 13 or len(edges) != 30 or not np.array_equal(ids[idx], labels):
        raise ValueError("Invalid seed particle IDs or edges")
    series = positions[start-first_frame:, idx]
    missing = np.flatnonzero(~np.isfinite(series).all(axis=(1, 2)))
    if len(missing):
        series = series[:missing[0]]
    if not len(series):
        raise ValueError("Seed lacks coordinates")
    intact = supporting_frames(series[:, 1:], shell, edges)
    broken = np.flatnonzero(~intact)
    return series[:broken[0]] if len(broken) else series


def shell_distances(shell, edges):
    dist = np.full((12, 12), 20)
    np.fill_diagonal(dist, 0)
    for a, b in edges:
        i, j = shell.index(a), shell.index(b)
        dist[i, j] = dist[j, i] = 1
    for k in range(12):
        dist = np.minimum(dist, dist[:, k, None] + dist[None, k, :])
    assert all(np.array_equal(np.bincount(row), [1, 5, 5, 1]) for row in dist)
    return dist


def peak_record(seed, series):
    start, central, shell, edges = seed
    dist = shell_distances(shell, edges)
    hub = series[:, 1:].mean(axis=1)
    relative = series[:, 0] - hub
    radius = np.linalg.norm(relative, axis=1)
    peaks = np.flatnonzero((radius[1:-1] > radius[:-2]) & (radius[1:-1] > radius[2:])) + 1
    outward = series[peaks, 1:] - hub[peaks, None]
    lengths = np.linalg.norm(outward, axis=2)
    assert np.all(lengths > 0) and np.all(radius[peaks] > 0)
    cosines = np.einsum('tvi,ti->tv', outward, relative[peaks])/(lengths*radius[peaks, None])
    ports = np.argmax(cosines, axis=1)
    if np.any((cosines == cosines.max(axis=1, keepdims=True)).sum(axis=1) != 1):
        raise ValueError("Angular assignment tie; define censoring before running")
    pairs = dist[ports[:-1], ports[1:]]
    hist = np.bincount(pairs, minlength=4)
    return dict(start=start, center=central, shell=shell, frames=len(series),
                peak_frames=(start+peaks).tolist(), peak_ports=[shell[i] for i in ports],
                distance_histogram=hist.tolist(),
                first_pair_distance=(int(pairs[0]) if len(pairs) else None))


def summarize(rows):
    hist = np.zeros(4, dtype=int)
    first_hist = np.zeros(4, dtype=int)
    for r in rows:
        hist += r['distance_histogram']
        if r['first_pair_distance'] is not None:
            first_hist[r['first_pair_distance']] += 1
    return dict(centers=len(rows), frames=sum(r['frames'] for r in rows),
                peaks=sum(len(r['peak_frames']) for r in rows),
                pairs=int(hist.sum()), distance_histogram=hist.tolist(),
                centers_with_pair=int(first_hist.sum()), first_pair_histogram=first_hist.tolist())


def audit(source, seeds, certified_file):
    first_frame, ids, positions = load_positions(source)
    certified = {seed_key(r) for r in json.loads(certified_file.read_text())}
    all_rows, certified_rows = {}, {}
    skipped = set()
    for seed in sorted(json.loads(seeds.read_text()), key=seed_key):
        key = seed_key(seed)
        center = key[1]
        is_certified = key in certified
        if center in all_rows and (center in certified_rows or not is_certified):
            continue
        series = intact_start_segment(positions, first_frame, ids, seed)
        if not len(series):
            skipped.add(key)
            continue
        row = peak_record(seed, series)
        row['certified'] = is_certified
        all_rows.setdefault(center, row)
        if is_certified:
            certified_rows.setdefault(center, row)
    groups = {
        'first_intact_seed': list(all_rows.values()),
        'first_intact_seed_if_certified': [r for r in all_rows.values() if r['certified']],
        'first_intact_certified_seed': list(certified_rows.values())
    }
    return {'source': source.name, 'nonintact_seeds_examined': len(skipped),
            'summaries': {k: summarize(rows) for k, rows in groups.items()}, 'centers': groups}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    rows = {}
    for seeds in sorted(args.data.rglob('*.cages.json')):
        base = seeds.name.removesuffix('.cages.json')
        name = base + ('.zip' if base == 't19508i' else '.gz')
        if base in rows:
            raise ValueError(f'Duplicate seed file for {base}')
        obj = audit(seeds.parent/name, seeds, seeds.with_name(base+'.certified.json'))
        # Reproducible output, including full per-center data without copying shared records.
        groups = obj.pop('centers')
        unique = {}
        membership = defaultdict(list)
        for group, records in groups.items():
            for record in records:
                key = record['start'], record['center'], tuple(record['shell'])
                unique[key] = record
                membership[key].append(group)
        obj['center_rows'] = [dict(record, groups=membership[key])
                              for key, record in unique.items()]
        (args.output/(base+'.turning.json')).write_text(json.dumps(obj,separators=(',',':'))+'\n')
        rows[base] = obj['summaries']
        print(base, obj['summaries']['first_intact_seed'], flush=True)
    if not rows:
        raise ValueError('No cage seed files found')
    totals = {}
    for group, template in next(iter(rows.values())).items():
        totals[group] = {k:np.sum([r[group][k] for r in rows.values()],axis=0).tolist()
                         for k in template}
    (args.output/'summary.json').write_text(json.dumps({'datasets':rows,'total':totals}, indent=2)+'\n')
    print('total',totals,flush=True)


if __name__ == '__main__':
    main()
