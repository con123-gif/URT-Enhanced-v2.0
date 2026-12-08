"""Identify parameter-free icosahedral Delaunay links in the published Weeks trajectories."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import networkx as nx
import numpy as np
from scipy.spatial import Delaunay

KNOWN = {
    "t20156q.txt.gz": (0.459, 10),
    "t19813q.txt.gz": (0.517, 18),
    "t19603q.txt.gz": (0.562, 18),
    "t19823q.txt.gz": (0.528, 60),
    "t19607i.txt.gz": (0.596, 120),
    "t19615i.txt.gz": (0.611, 120),
    "t19508i.zip": (0.617, 120),
}

def analyze(path):
    if path.suffix == ".zip":
        with ZipFile(path) as archive:
            names = [name for name in archive.namelist() if name.lower().endswith(".txt") and not name.startswith("__MACOSX")]
            assert len(names) == 1, names
            with archive.open(names[0]) as raw:
                x = np.loadtxt(raw)
    else:
        x = np.loadtxt(path)
    assert x.shape[1] == 5 and np.all(x[:,3:] == x[:,3:].astype(int))
    x = x[np.argsort(x[:,3],kind='stable')]
    frames = np.split(x, np.flatnonzero(np.diff(x[:,3]))+1)
    ref = nx.icosahedral_graph()
    sets = defaultdict(list)
    shell_ids = defaultdict(list)
    centers = set()
    first_cages = []
    observations = []
    frame_numbers = {int(frame[0,3]):frame for frame in frames}
    assert len(frame_numbers) == len(frames)
    assert np.all(np.diff(sorted(frame_numbers))==1)
    radial_cv = []
    edge_cv = []
    previous = {}
    previous_shells = {}
    stats = Counter()
    for frame in frames:
        pos, ids = frame[:,:3], frame[:,4].astype(int)
        assert len(np.unique(ids))==len(ids)
        tick = int(frame[0,3])
        n = len(pos)
        dt = Delaunay(pos)
        itets=dt.simplices
        edges_all = np.concatenate([np.minimum(itets[:,i],itets[:,j])*n+
                    np.maximum(itets[:,i],itets[:,j]) for i,j in combinations(range(4),2)])
        encoded, order = np.unique(edges_all,return_counts=True)
        left,right = encoded//n,encoded%n
        degree = np.bincount(np.r_[left,right],minlength=n)
        five = np.bincount(np.r_[left[order==5],right[order==5]],minlength=n)
        eligible = (degree==12)&(five==12)
        eligible[dt.convex_hull.ravel()] = False
        current, current_shells = {},{}
        for c in np.flatnonzero(eligible):
            star = itets[np.any(itets==c,axis=1)]
            assert len(star)==20
            triangles=star[star != c].reshape(20,3)
            graph=nx.Graph()
            for a,b,d in triangles:
                graph.add_edges_from(((a,b),(b,d),(d,a)))
            assert nx.is_isomorphic(graph,ref)
            outside = np.array(sorted(graph),dtype=int)
            cpid=int(ids[c])
            ss=tuple(sorted(map(int,ids[outside])))
            whole=tuple(sorted((cpid,*ss)))
            assert whole not in current and ss not in current_shells
            current[whole]=cpid
            current_shells[ss]=cpid
            centers.add(cpid)
            observations.append([tick, cpid, list(ss)])
            if whole not in sets:
                # Keep slot order fixed at the first appearance of the 13-ID group.
                edges = sorted(sorted((int(ids[a]), int(ids[b]))) for a,b in graph.edges)
                first_cages.append([tick, cpid, list(ss), edges])
            sets[whole].append((tick,cpid))
            shell_ids[ss].append((tick,cpid))
            rr=np.linalg.norm(pos[outside]-pos[c],axis=1)
            ee=np.array([np.linalg.norm(pos[a]-pos[b]) for a,b in graph.edges])
            radial_cv.append(rr.std()/rr.mean())
            edge_cv.append(ee.std()/ee.mean())
        for mapping,old,kind in [(current,previous,"all13"),(current_shells,previous_shells,"shell12")]:
            for key in old.keys() & mapping.keys():
                stats[kind+"_persist_adjacent"]+=1
                stats[kind+"_center_change_adjacent"]+=int(old[key]!=mapping[key])
        previous,previous_shells=current,current_shells
        stats['particles_processed']+=n
        stats['ico_frame_instances']+=len(current)
        stats['frames_with_ico']+=bool(current)
    for kind,coll in [('all13',sets),('shell12',shell_ids)]:
        stats[kind+'_distinct_sets']=len(coll)
        stats[kind+'_different_centers_any_lag']=sum(len({c for t,c in obs})>1 for obs in coll.values())
        stats[kind+'_seen_at_multiple_frames']=sum(len(obs)>1 for obs in coll.values())
    first_cages.sort()
    manifest = path.with_suffix('.cages.json')
    manifest.write_text(json.dumps(first_cages, separators=(',',':')))
    import gzip
    with gzip.open(path.with_suffix('.observations.json.gz'), 'wt') as out:
        json.dump(observations,out,separators=(',',':'))
    gap_changes = []
    for shell, sightings in shell_ids.items():
        for (t0,old_center), (t1,new_center) in zip(sightings, sightings[1:]):
            if old_center == new_center:
                continue
            oldtrack = x[x[:,4] == old_center]
            newtrack = x[x[:,4] == new_center]
            before, after = frame_numbers[t0], frame_numbers[t1]
            old_xyz = before[before[:,4] == old_center,:3][0]
            new_xyz = after[after[:,4] == new_center,:3][0]
            def shell_offsets(frame, center_xyz):
                shell_xyz = frame[np.isin(frame[:,4],shell),:3]
                return center_xyz - shell_xyz.mean(axis=0)
            delta = np.linalg.norm(shell_offsets(before,old_xyz) - shell_offsets(after,new_xyz))
            overlap = np.intersect1d(oldtrack[:,3],newtrack[:,3])
            gap_changes.append(dict(shell=list(shell), old_center=old_center, new_center=new_center,
                old_frame=t0, new_frame=t1, gap_frames=t1-t0,
                old_track_range=[int(oldtrack[0,3]),int(oldtrack[-1,3])],
                new_track_range=[int(newtrack[0,3]),int(newtrack[-1,3])],
                coobserved_frames=len(overlap), old_present_at_new=bool(t1 in oldtrack[:,3]),
                new_present_at_old=bool(t0 in newtrack[:,3]),
                relative_position_difference_um=float(delta)))
    gap_changes.sort(key=lambda row:(row['old_frame'],row['old_center']))
    return {'file':path.name, 'changed_occupants':gap_changes, 'sha256':sha256(path.read_bytes()).hexdigest(),
            'phi_time_s':KNOWN[path.name],'frames':len(frames),'central_particles':len(centers),
            'radial_cv_median':float(np.median(radial_cv)) if radial_cv else None,
            'shell_edge_cv_median':float(np.median(edge_cv)) if edge_cv else None,
            'counts':dict(stats)}

if __name__=="__main__":
    result=analyze(Path(sys.argv[1]))
    print(json.dumps(result,indent=2))
