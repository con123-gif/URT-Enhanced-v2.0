"""Follow a tagged centre relative to the same twelve, independently tracked shell sites.

Each distinct 13-particle cage is seeded once at its earliest topological detection.
The moving virtual centre is the centroid of the twelve outer particles alone.
The nearest of centroid/12 sites assigns a spatial region to the tagged particle,
including when the tracer is away from the centre. A region is not a literal lattice
occupation or a microscopic exit. No distance threshold or fit is used.
"""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import numpy as np


def load_positions(source):
    if source.suffix == '.zip':
        from zipfile import ZipFile
        with ZipFile(source) as archive:
            member, = [n for n in archive.namelist() if n.endswith('.txt') and not n.startswith('__MACOSX')]
            with archive.open(member) as f:
                points = np.loadtxt(f)
    else:
        points = np.loadtxt(source)
    frames, labels = points[:,3].astype(int), points[:,4].astype(int)
    # Multiple tracks can start at large ID numbers; compress observed ID indices.
    ids = np.unique(labels)
    positions = np.full((int(frames.max()-frames.min())+1,len(ids),3),np.nan)
    positions[frames-frames.min(),np.searchsorted(ids,labels)] = points[:,:3]
    return int(frames.min()), ids, positions


def supporting_frames(outer, shell, edges):
    """Whether all twenty oriented seed faces support the moving shell."""
    hub = outer.mean(axis=1)
    endpoints={tuple(sorted((shell.index(i),shell.index(j)))) for i,j in edges}
    faces=np.asarray([a for a in combinations(range(12),3)
                      if all(pair in endpoints for pair in combinations(a,2))])
    assert len(faces)==20
    # Every original face must still be a supporting plane of the twelve
    # measured points. This guard does not depend on the tracer's location.
    vertices=outer[:,faces[:,0],:]
    normals=np.cross(outer[:,faces[:,1],:]-vertices,outer[:,faces[:,2],:]-vertices)
    offsets=np.einsum('tfi,tfi->tf',normals,vertices)
    inside=np.einsum('tfi,ti->tf',normals,hub)-offsets
    dots=np.einsum('tfi,tji->tfj',normals,outer)-offsets[:,:,None]
    # Ignore the defining face vertices; their residual is zero up to roundoff.
    for f,abc in enumerate(faces):
        dots[:,f,abc]=inside[:,f,None]
    supporting=np.all(dots*inside[:,:,None]>0,axis=(1,2))
    return supporting


def audit(source, seeds, certified_only=False):
    first_frame, ids, positions = load_positions(source)
    results = {}
    examples = []
    for lab in ('same_labelled_hull','all_intact_segments','original_ids_only'):
        results[lab] = Counter()
    ratio_max = dict.fromkeys(results,0.0)
    certified = None
    if certified_only:
        cert = Path(str(seeds).replace('.cages.json','.certified.json'))
        certified = {(int(t),int(c),tuple(out)) for t,c,out in json.loads(cert.read_text())}
    for start,central,shell,edges in json.loads(seeds.read_text()):
        if certified is not None and (start,central,tuple(shell)) not in certified:
            continue
        if len(set(shell))!=12 or len(edges)!=30:
            raise ValueError("Seed is not an icosahedral shell")
        idx = np.searchsorted(ids,[central,*shell])
        seq=positions[start-first_frame:,idx]
        missing=np.flatnonzero(~np.isfinite(seq).all(axis=(1,2)))
        if missing.size:
            seq=seq[:missing[0]]
        if not len(seq):
            raise ValueError("Seed references unseen vertices")
        particle = seq[:,0,:]
        outer = seq[:,1:,:]
        hub = outer.mean(axis=1)
        hub_distance=np.linalg.norm(particle-hub,axis=1)
        port_distances=np.linalg.norm(outer-particle[:,None,:],axis=2)
        ratio=hub_distance/port_distances.min(axis=1)
        nearest=np.argmin(np.c_[hub_distance,port_distances],axis=1)
        supporting = supporting_frames(outer, shell, edges)
        first_change=np.flatnonzero(~supporting)
        n_intact=int(first_change[0]) if first_change.size else len(seq)
        segments = [('same_labelled_hull',0,n_intact),('original_ids_only',0,len(seq))]
        boundaries = np.flatnonzero(np.diff(np.r_[False,supporting,False].astype(int)))
        segments.extend(('all_intact_segments',int(l),int(r)) for l,r in boundaries.reshape(-1,2))
        for counter in results.values():
            counter['seeded_cages']+=1
        for label, left, right in segments:
            c=results[label]
            if left==right:
                c['seed_nonconvex_link']+=1
                continue
            word=nearest[left:right]
            c['segments']+=1
            c['tracked_frames']+=len(word)
            c['tracked_intervals']+=len(word)-1
            c['port_frames']+=int(np.count_nonzero(word))
            ratio_max[label]=max(ratio_max[label],float(max(ratio[left:right])))
            c['segments_start_at_hub']+=int(word[0]==0)
            departures=np.flatnonzero((word[:-1]==0)&(word[1:]!=0))+1
            arrivals=np.flatnonzero((word[:-1]!=0)&(word[1:]==0))+1
            c['outward_region_crossings']+=len(departures)
            completed=0
            for v in departures:
                k=np.searchsorted(arrivals,v)
                if k==len(arrivals):
                    continue
                back=arrivals[k]
                c['complete_region_excursions']+=1
                completed+=1
                c['same_port_on_return']+=int(word[v]==word[back-1])
                if label=='all_intact_segments' and len(examples)<10:
                    examples.append([int(start),int(central),int(start+left+v),int(start+left+back),int(word[v]),int(word[back-1])])
            c['successive_complete_pairs']+=max(completed-1,0)
    return dict(file=source.name,stats={k:{key:int(val) for key,val in v.items()} for k,v in results.items()},
                max_hub_distance_over_nearest_port_distance=ratio_max,
                example_intact_region_excursions=examples)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path)
    p.add_argument('seeds',type=Path)
    p.add_argument('--certified-only',action='store_true')
    a=p.parse_args()
    print(json.dumps(audit(a.source,a.seeds,a.certified_only),indent=2))
