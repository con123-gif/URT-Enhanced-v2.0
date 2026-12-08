"""Exact shell topology plus mutual-nearest linking across unlabelled Chen snapshots."""
from collections import Counter
from functools import reduce
from itertools import combinations
import json
from pathlib import Path
import sys

import networkx as nx
import numpy as np
from scipy.spatial import Delaunay,cKDTree
from check import sheet


def cages(x):
    tess=Delaunay(x); star=tess.simplices; n=len(x)
    table=np.concatenate([np.minimum(star[:,i],star[:,j])*n+np.maximum(star[:,i],star[:,j]) for i,j in combinations(range(4),2)])
    keys,k=np.unique(table,return_counts=True);v,w=keys//n,keys%n
    deg=np.bincount(np.r_[v,w],minlength=n)
    good=np.bincount(np.r_[v[k==5],w[k==5]],minlength=n)
    eligible=(deg==12)&(good==12)
    eligible[tess.convex_hull.ravel()]=False
    result={}
    for center in np.flatnonzero(eligible):
        incident=star[np.any(star==center,axis=1)]
        faces=incident[incident!=center].reshape(-1,3)
        g=nx.Graph()
        for a,b,c in faces:g.add_edges_from(((a,b),(b,c),(c,a)))
        assert nx.is_isomorphic(g,nx.icosahedral_graph())
        result[frozenset(map(int,g.nodes))]=int(center)
    return result


def count(frames,st,subtract_mean):
    results=[]
    for i,(a,b) in enumerate(zip(frames,frames[1:])):
        if subtract_mean:
            a=a-a.mean(axis=0);b=b-b.mean(axis=0)
        distances,forward=cKDTree(b).query(a,k=2)
        backdist,backward=cKDTree(a).query(b,k=2)
        accepted=(backward[forward[:,0],0]==np.arange(len(a)))&(distances[:,0]<distances[:,1])&(backdist[forward[:,0],0]<backdist[forward[:,0],1])
        c=Counter(matched_points=int(accepted.sum()),old_points=len(a),same_row_matches=int((accepted&(forward[:,0]==np.arange(len(a)))).sum()))
        for shell,center in st[i].items():
            old=np.array(sorted(shell))
            if not np.all(accepted[old]):continue
            c['all12_mutually_matched']+=1
            new=frozenset(int(v) for v in forward[old,0]);nextcenter=st[i+1].get(new)
            if nextcenter is None:continue
            c['both_frames_ico_same12']+=1
            if not accepted[center]:
                c['center_unlinked']+=1;continue
            if forward[center,0]==nextcenter:c['same_center']+=1
            else:c['different_center']+=1
        results.append(dict(c))
    return results


def run(path,static):
    r={}
    for key,name in [(1,'ICO-t'),(2,'FCC-t')]:
        a=sheet(path,'sheet'+str(key));frames=[a[a[:,3]==t,:3] for t in np.unique(a[:,3])]
        st=[cages(x) for x in frames]
        r[name]=dict(cages_per_frame=[len(j) for j in st],raw=count(frames,st,False),centered=count(frames,st,True))
    x=np.vstack([sheet(static,'sheet'+str(i)) for i in [1,2,3]])
    s=cages(x);dist=np.linalg.norm(x,axis=1);centers=np.array(list(s.values()),dtype=int)
    order=np.argsort(dist[centers])
    mid=int(centers[order[0]]) if len(centers) else None
    r['final_figure1']=dict(num_stars=len(s),nearest_star_center_x=x[mid].tolist() if mid is not None else None,
        radius_of_nearest_star_center=float(dist[mid]) if mid is not None else None,
        radius_rank_of_nearest_star_center=int(np.sum(dist<dist[mid]))+1 if mid is not None else None)
    return r

if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
