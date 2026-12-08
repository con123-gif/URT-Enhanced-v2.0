"""Certify complete Delaunay stars against any unobserved point outside the observed convex hull.

Take each distinct matched 13-ID cage at its first observed appearance. Each star tetrahedron's
empty circumball must lie inside the observed point cloud's convex hull. With the observed points
fixed, an additional point outside that hull cannot invalidate any certified tetrahedron.
"""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json
import sys

import numpy as np
from scipy.spatial import ConvexHull


def run(path):
    if path.suffix == '.zip':
        with ZipFile(path) as archive:
            with archive.open('t19508i.txt') as source:
                data = np.loadtxt(source)
    else:
        data = np.loadtxt(path)
    cages = json.loads(path.with_suffix('.cages.json').read_text())
    by_frame = defaultdict(list)
    for t, c, shell, edgelist in cages:
        by_frame[t].append((c,shell,edgelist))
    data = data[np.argsort(data[:,3],kind='stable')]
    frames = np.split(data,np.flatnonzero(np.diff(data[:,3]))+1)
    margins = []
    certified = []
    for frame in frames:
        tick = int(frame[0,3])
        if tick not in by_frame:
            continue
        positions = frame[:,:3]
        equations = ConvexHull(positions).equations
        points = dict(zip(frame[:,4].astype(int),positions))
        for c,shell,edgelist in by_frame[tick]:
            edges = set(map(tuple,edgelist))
            triangles = [triangle for triangle in combinations(shell,3)
                         if all(e in edges for e in combinations(triangle,2))]
            assert len(triangles) == 20
            center = points[c]
            delta = np.array([[points[i]-center for i in triangle] for triangle in triangles])
            rhs = np.sum(delta*delta,axis=-1)
            offsets = np.linalg.solve(2*delta,rhs[...,None])[...,0]
            radii = np.linalg.norm(offsets,axis=-1)
            sphere_centers = center + offsets
            # Qhull facet normals are unit length. A positive margin means every ball is inside all facets.
            distances = -(sphere_centers @ equations[:,:3].T + equations[:,3])
            margin = float(np.min(distances-radii[:,None]))
            margins.append(margin)
            if margin>0:
                certified.append([tick,c,shell])
    path.with_suffix('.certified.json').write_text(json.dumps(sorted(certified),separators=(',',':')))
    return dict(file=path.name, first_cages=len(cages),
                first_cages_with_empty_circumballs_strictly_inside_sample_hull=int(np.sum(np.array(margins)>0)),
                min_margin_um=float(min(margins)),median_margin_um=float(np.median(margins)),
                max_margin_um=float(max(margins)))


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
