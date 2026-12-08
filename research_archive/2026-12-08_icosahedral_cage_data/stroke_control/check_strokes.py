"""Measure trough-to-peak displacements on the original Weeks turning-point cohorts."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import sys

import numpy as np


def strokes(series, start, shell, graph, endpoint_frames):
    hub = series[:, 1:].mean(axis=1)
    rel = series[:, 0] - hub
    radius = np.linalg.norm(rel, axis=1)
    mid = radius[1:-1]
    peaks = np.flatnonzero((mid > radius[:-2]) & (mid > radius[2:])) + 1
    minima = np.flatnonzero((mid < radius[:-2]) & (mid < radius[2:])) + 1
    assert (peaks + start).tolist() == endpoint_frames
    hist = [0]*4
    first = None
    old_port = None
    events = []
    previous_peak = -1
    missed = 0
    for p in peaks:
        # The nearest previous strict minimum must belong to this rise.
        index = np.searchsorted(minima, p)-1
        if index < 0 or minima[index] <= previous_peak:
            missed += 1
            old_port = None
        else:
            trough = minima[index]
            stroke = rel[p] - rel[trough]
            outward = series[p, 1:] - hub[p]
            cosines = outward @ stroke / (np.linalg.norm(outward, axis=1)*np.linalg.norm(stroke))
            assert np.all(np.isfinite(cosines)) and sum(cosines == cosines.max()) == 1
            port = int(cosines.argmax())
            distance = int(graph[old_port, port]) if old_port is not None else None
            if distance is not None:
                hist[distance] += 1
                if first is None:
                    first = distance
            events.append([int(start+trough), int(start+p), shell[port], distance])
            old_port = port
        previous_peak = p
    return hist, first, missed, events


def totals(rows):
    hist = [sum(r['hist'][k] for r in rows) for k in range(4)]
    first = [sum(r['first']==k for r in rows) for k in range(4)]
    return dict(centers=len(rows), frames=sum(r['frames'] for r in rows),
                peaks=sum(r['peaks'] for r in rows), unpaired_peaks=sum(r['missed'] for r in rows),
                strokes=sum(len(r['strokes']) for r in rows), pairs=sum(hist), histogram=hist,
                centers_with_pair=sum(first), first_pair_histogram=first)


def measure(source, seeds_file, cert, turning):
    seeds = {turning.seed_key(s):s for s in json.loads(seeds_file.read_text())}
    original = turning.audit(source,seeds_file,cert)
    first_frame, ids, positions = turning.load_positions(source)
    output = {}
    cohorts = defaultdict(list)
    for group, rows in original['centers'].items():
        for r in rows:
            k = r['start'],r['center'],tuple(sorted(r['shell']))
            if k not in output:
                seed = seeds[k]
                series = turning.intact_start_segment(positions,first_frame,ids,seed)
                graph = turning.shell_distances(seed[2],seed[3])
                assert len(series) == r['frames']
                hist, first, missed, events = strokes(series,k[0],seed[2],graph,r['peak_frames'])
                output[k]=dict(seed=k[0],center=k[1],shell=seed[2],frames=len(series),
                               peaks=len(r['peak_frames']),missed=missed,strokes=events,
                               hist=hist,first=first,groups=[])
            output[k]['groups'].append(group)
            cohorts[group].append(output[k])
    return list(output.values()), {g:totals(rs) for g,rs in cohorts.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--weeks', type=Path, default=Path(__file__).resolve().parents[1]/'weeks')
    args=parser.parse_args()
    sys.path.insert(0,str((args.weeks/'turning').resolve()))
    import check_turning as turning
    args.output.mkdir(parents=True,exist_ok=True)
    all_cohorts=defaultdict(list)
    summaries={}
    records=[]
    for seeds in sorted(args.data.rglob('*.cages.json')):
        base=seeds.name.removesuffix('.cages.json')
        source=seeds.with_name(base+('.zip' if base=='t19508i' else '.gz'))
        rows, summaries[base]=measure(source,seeds,seeds.with_name(base+'.certified.json'),turning)
        for r in rows:
            for g in r['groups']:
                all_cohorts[g].append(r)
            records.append(dict(source=source.name,**r))
        print(base,summaries[base]['first_intact_seed'],flush=True)
    if not records:
        raise ValueError('No seed files found')
    results=dict(datasets=summaries,total={g:totals(rs) for g,rs in all_cohorts.items()})
    (args.output/'summary.json').write_text(json.dumps(results,indent=2)+'\n')
    names=['source','seed','center','frames','peaks','missed','stroke_count','pair_count',
           'repeat','adjacent','two_edges','antipode','first_distance',*all_cohorts]
    with (args.output/'per_center.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=names)
        writer.writeheader()
        for r in records:
            out={k:r[k] for k in names[:6]}
            writer.writerow(dict(**out,stroke_count=len(r['strokes']),pair_count=sum(r['hist']),
                            **dict(zip(names[8:12],r['hist'])),first_distance=r['first'],
                            **{g:int(g in r['groups']) for g in all_cohorts}))
    # Keep the underlying stroke records available for individual trajectory checks.
    with (args.output/'events.jsonl').open('w') as f:
        for r in records:
            f.write(json.dumps(r,separators=(',',':'))+'\n')
    print('TOTAL',results['total'],flush=True)


if __name__=='__main__':
    main()
