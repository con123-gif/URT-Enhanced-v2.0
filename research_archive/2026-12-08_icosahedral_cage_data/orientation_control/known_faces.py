"""Infer opposed faces from visible neighbors, then test all 30 legal spin layouts.

The source's summary.jpg is organized in the same rows and columns as summary.json.
A row lists shots with the same labelled top face. Each triple below records
one visible neighboring side in the named photograph. No sequence of outcomes
is used to choose either a geometric layout or a sign pattern.
"""
import argparse
import hashlib
import itertools
import json
import math
import re
from pathlib import Path
from urllib.request import urlopen

import networkx as nx
import numpy as np

COMMIT = 'ab1622f78d4b23c9e75aaabfa50b7f06db9685e0'
PHOTOS_SHA = '01c5ea9712a7c6d3c66e72159b7c67d1ed59a963215195c9473050c16fc40f6e'
URL = (f'https://raw.githubusercontent.com/markfickett/dicehistogram/{COMMIT}/'
       'data/151027d12chessexgeminicoppersteel/')


def source(name, digest):
    file = Path(__file__).resolve().parent / name
    if file.exists():
        data = file.read_bytes()
    else:
        with urlopen(URL + name, timeout=30) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f'{name} checksum differs')
    return data


# (top label, neighboring label, DSC frame number).
WITNESSES = [
    (1, 2, 4470), (1, 4, 4470), (1, 5, 4394), (1, 10, 4382),
    (2, 7, 4441), (2, 8, 4472), (2, 10, 4497), (2, 4, 4484),
    (3, 4, 4378), (3, 8, 4378), (3, 12, 4432), (3, 11, 4478),
    (4, 8, 4465), (5, 10, 4530), (5, 11, 4487),
    (6, 3, 4426), (6, 11, 4426), (6, 5, 4383), (6, 4, 4372),
    (7, 8, 4354), (7, 10, 4408), (8, 12, 4512), (9, 12, 4412),
    (9, 10, 4386), (9, 5, 4386), (11, 12, 4410), (12, 7, 4500),
]


def reconstruct_graph(top_at_frame):
    """Enumerate all completions of the observed adjacency to the ico graph."""
    partial = nx.Graph()
    for top, side, frame in WITNESSES:
        assert top_at_frame[frame] == top
        partial.add_edge(top, side)
    ico = nx.icosahedral_graph()
    matcher = nx.isomorphism.GraphMatcher(ico, partial)
    completions = set()
    num = 0
    for mapping in matcher.subgraph_monomorphisms_iter():
        num += 1
        completions.add(tuple(sorted(tuple(sorted((mapping[a], mapping[b]))) for a, b in ico.edges)))
    assert num == 120 and len(completions) == 1
    full = nx.Graph(completions.pop())
    opposite = {face: next(other for other, d in nx.single_source_shortest_path_length(full, face).items() if d == 3)
                for face in full}
    print('witness edges, labelled completions, embeddings:', len(partial.edges), 1, num)
    print('opposite pairs:', sorted((a,b) for a,b in opposite.items() if a<b))
    return full, opposite


def conditioned_score(segments, minority, upper):
    """Distribution up to upper of Nrepeat+2*Nopposite given the sign word.

    Under a stored sign law the port identities are independent uniform draws
    inside their observed sign classes when conditioned on the full sign word.
    The three classes group four faces each: plus with plus opposite, plus
    with minus opposite and minus with plus opposite. Track one face's mass
    per class. Discarding scores above upper is exact as increments are >= 0.
    """
    dist = np.zeros((3,upper+1))
    total = np.zeros(upper+1)
    total[0] = 1.
    opposite_class = [0, 2, 1]
    for seg in segments:
        for n, face in enumerate(seg):
            groups = [2] if face in minority else [0,1]
            denom = 4*len(groups)
            new = np.zeros_like(dist)
            for g in groups:
                new[g] = total
                if n:
                    same, opp = dist[g], dist[opposite_class[g]]
                    new[g] -= same + opp
                    new[g,1:] += same[:-1]
                    new[g,2:] += opp[:-2]
                new[g] /= denom
            dist = new
            total = 4*dist.sum(axis=0)
    return total


def verify_recurrence(minority, opposite):
    """Exhaustively enumerate four labelled rolls, including one missing gap."""
    # Each face of a sign has the same conditional probability.
    for segments in ([[1,2,3,4]], [[1,2],[3,4]], [[1],[2,3,4]], [[3,1,1,2]]):
        seq = [face for segment in segments for face in segment]
        allowed = [[x for x in opposite if (x in minority)==(v in minority)] for v in seq]
        upper = 2*(len(seq)-len(segments))
        counts = np.zeros(upper+1)
        cuts = set(itertools.accumulate(map(len,segments)))
        for path in itertools.product(*allowed):
            score = sum(int(a==b)+2*int(opposite[a]==b)
                        for step,(a,b) in enumerate(itertools.pairwise(path),1)
                        if step not in cuts)
            counts[score] += 1
        exact = counts/counts.sum()
        computed = conditioned_score(segments, minority, upper)
        assert np.allclose(exact, computed, rtol=0, atol=1e-14)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--drop-first', action='store_true',
                        help='Drop the first label of each segment to allow arbitrary starting faces.')
    args = parser.parse_args()
    summary = json.loads(source('summary.json', '16d5fa1b8aa09787c1eeb6f39e0e2e340052370792039f81a72a9db84362ad3c'))
    labels = source('labels.csv','844f63d1df14d6680b2ceb8fd497422c463ca64abd40a2036b7075583f53bfc6').decode().splitlines()
    source('summary.jpg', PHOTOS_SHA)
    groups = [int(v) for v in next(v for v in labels if 'were:' in v).split('were: ')[1].split()]
    frames = {int(re.fullmatch(r'DSC_(\d+)\.JPG', image).group(1)): sign
              for group, sign in zip(summary,groups,strict=True) for image in group}
    ids = sorted(frames)
    seq = [frames[i] for i in ids]
    assert seq == [int(v) for v in labels if not v.startswith('#')]
    cuts = [0, *[i for i in range(1,len(ids)) if ids[i]!=1+ids[i-1]], len(ids)]
    segments = [seq[i+int(args.drop_first):j] for i,j in itertools.pairwise(cuts)]
    graph, opposite = reconstruct_graph(frames)
    pairs = [v for seg in segments for v in itertools.pairwise(seg)]
    n = len(pairs)
    same = sum(i==j for i,j in pairs)
    opp = sum(opposite[i]==j for i,j in pairs)
    q = same + 2*opp
    assert 4*q > n
    # Four times score has mean n in every candidate model conditional on the
    # full sign word. Two-sided p uses distance from this same specified mean.
    lower = (n-2*q)//2
    print('pairs, repeat, opposite, mean-1 invariant:', n,same,opp,4*q/n)
    results = []
    for minority in itertools.combinations(sorted(graph),4):
        if len(graph.subgraph(minority).edges) != 1:
            continue
        if not results:
            verify_recurrence(minority, opposite)
        counts = [[0,0],[0,0]]
        for i,j in pairs:
            counts[i in minority][j in minority] += 1
        h = math.log(counts[0][0]*counts[1][1]/(counts[0][1]*counts[1][0]))/4
        prob = conditioned_score(segments,minority,q-1)
        pval = 1-prob.sum()+prob[:lower+1].sum()
        results.append((pval,h,minority))
    assert len(results)==30
    print('conditional two-sided P range:', min(x[0] for x in results),max(x[0] for x in results))
    print('possible empirical h range:',min(x[1] for x in results),max(x[1] for x in results))
    print('field-free composite P (supremum):', max(x[0] for x in results))


if __name__ == '__main__':
    main()
