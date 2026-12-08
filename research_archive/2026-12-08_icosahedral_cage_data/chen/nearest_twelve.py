"""Repeat the Chen point-cloud match with a local twelve-closest convex-hull graph."""
from pathlib import Path
from collections import Counter
import json,sys
from scipy.spatial import ConvexHull,cKDTree
import numpy as np
import networkx as nx
from check import sheet
from link_frames import count


def make_cages(points):
    tree=cKDTree(points)
    distance,ids=tree.query(points,k=14)
    shells={}
    for c in range(len(points)):
        if distance[c,12] == distance[c,13]:
            continue
        s=ids[c,1:13]
        cloud=points[s]
        if np.any(np.min(cloud,axis=0)>=points[c]) or np.any(np.max(cloud,axis=0)<=points[c]):
            continue
        h=ConvexHull(cloud)
        if len(h.simplices)!=20 or np.any(np.bincount(h.simplices.ravel(),minlength=12)!=5):
            continue
        if np.max(h.equations[:,:3]@points[c]+h.equations[:,3])>=0:continue
        g=nx.Graph()
        for a,b,d in h.simplices:g.add_edges_from([(a,b),(b,d),(d,a)])
        assert nx.is_isomorphic(g,nx.icosahedral_graph())
        k=frozenset(s.tolist()); assert k not in shells
        shells[k]=c
    return shells


def run(path):
    r={}
    for j,name in [(1,'ICO-t'),(2,'FCC-t')]:
        a=sheet(path,'sheet'+str(j));frames=[a[a[:,3]==t,:3] for t in np.unique(a[:,3])]
        st=[make_cages(x) for x in frames]
        r[name]=dict(cages_per_frame=[len(j) for j in st],raw=count(frames,st,False),centered=count(frames,st,True))
    return r

if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
