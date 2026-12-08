"""Check complete empty circumballs inside observation hull at each time, keeping all six core tests."""
from collections import defaultdict, Counter
from pathlib import Path
from zipfile import ZipFile
import gzip,json,sys

import numpy as np
from scipy.spatial import ConvexHull,Delaunay


def run(path):
    if path.suffix == '.zip':
        with ZipFile(path) as archive, archive.open('t19508i.txt') as source:
            x = np.loadtxt(source)
    else:
        x = np.loadtxt(path)
    x = x[np.argsort(x[:,3],kind='stable')]
    frames=np.split(x,np.flatnonzero(np.diff(x[:,3]))+1)
    by_frame=defaultdict(list)
    with gzip.open(path.with_suffix('.observations.json.gz'),'rt') as src:
        for t,c,s in json.load(src):
            by_frame[t].append((c,tuple(s)))
    counts=Counter()
    cgroups=defaultdict(set)
    sgroups=defaultdict(set)
    last={}
    rcv=[]
    ecv=[]
    for frame in frames:
        tick=int(frame[0,3])
        pos=frame[:,:3]
        eq=ConvexHull(pos).equations
        positions=dict(zip(frame[:,4].astype(int),pos))
        current={}
        for c,shell in by_frame[tick]:
            pts=np.array([positions[i] for i in (c,*shell)])
            # Each incident tetrahedron in the full Delaunay triangulation survives removing
            # exterior points. The center's link is closed, so these are all central tetrahedra.
            simplexes=Delaunay(pts).simplices
            star=simplexes[np.any(simplexes==0,axis=1)]
            assert len(star)==20
            faces=star[star!=0].reshape(20,3)
            delta=pts[faces]-pts[0]
            rhs=np.sum(delta**2,axis=-1)[...,None]
            offsets=np.linalg.solve(2*delta,rhs)[...,0]
            clearance=-((pts[0]+offsets)@eq[:,:3].T+eq[:,3])-np.linalg.norm(offsets,axis=-1)[:,None]
            if np.min(clearance)<=0:
                continue
            counts['certified_cage_frames']+=1
            current[shell]=c
            whole=tuple(sorted((c,*shell)))
            cgroups[whole].add(c)
            sgroups[shell].add(c)
            if shell in last:
                counts['certified_shell_pairs_adjacent']+=1
                counts['certified_center_changed_adjacent']+=int(last[shell]!=c)
            radial=np.linalg.norm(pts[1:]-pts[0],axis=1)
            edges=np.unique(np.sort(np.concatenate([faces[:,[0,1]],faces[:,[1,2]],faces[:,[0,2]]]),axis=1),axis=0)
            assert edges.shape==(30,2)
            lengths=np.linalg.norm(pts[edges[:,0]]-pts[edges[:,1]],axis=1)
            rcv.append(radial.std()/radial.mean())
            ecv.append(lengths.std()/lengths.mean())
        last=current
    counts['certified_distinct_13']=len(cgroups)
    counts['certified_distinct_12']=len(sgroups)
    counts['certified_different_center_same_13_anytime']=sum(len(v)>1 for v in cgroups.values())
    counts['certified_different_center_same_12_anytime']=sum(len(v)>1 for v in sgroups.values())
    return dict(file=path.name,counts=dict(counts),radial_cv_median=float(np.median(rcv)),
                shell_edge_cv_median=float(np.median(ecv)))

if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
