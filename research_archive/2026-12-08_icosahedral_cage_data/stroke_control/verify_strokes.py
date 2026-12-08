"""Recount observed displacements sequentially and compare endpoint directions on the same pairs."""
import argparse
from collections import Counter,defaultdict
import json
from pathlib import Path
import sys

import numpy as np


def records(data, results, weeks):
    sys.path.insert(0,str((weeks/'turning').resolve()))
    from check_turning import load_positions
    by_archive = defaultdict(list)
    for line in (results/'events.jsonl').read_text().splitlines():
        row = json.loads(line)
        by_archive[row['source']].append(row)
    answer = {}
    for name,selected in sorted(by_archive.items()):
        path, = (item for item in data.rglob(name) if item.is_file())
        first_frame,ids,positions = load_positions(path)
        seeds = {(r[0],r[1],tuple(r[2])):r[3] for r in json.loads(path.with_suffix('.cages.json').read_text())}
        counted=defaultdict(Counter)
        for row in selected:
            start,center,shell=row['seed'],row['center'],row['shell']
            t0=start-first_frame
            ix=np.searchsorted(ids,[center,*shell])
            series=positions[t0:t0+row['frames'],ix]
            trajectory=series[:,0]-series[:,1:].mean(axis=1)
            edges={tuple(sorted(e)) for e in seeds[start,center,tuple(shell)]}
            last_trough=None
            last_sector=None
            last_endpoint=None
            pair_counts=Counter()
            observed=[]
            for t in range(1,len(series)-1):
                triple=trajectory[t-1:t+2]
                a,b,c=np.einsum('ij,ij->i',triple,triple)
                if b<a and b<c:
                    last_trough=t
                if b<=a or b<=c:
                    continue
                if last_trough is None:
                    last_sector=None
                    last_endpoint=None
                    continue
                arms=series[t,1:]-series[t,1:].mean(axis=0)
                axes=arms/np.sqrt((arms*arms).sum(axis=1))[:,None]
                sector=shell[int(np.argmax(axes@(trajectory[t]-trajectory[last_trough])))]
                endpoint=shell[int(np.argmax(axes@trajectory[t]))]
                d=None
                if last_sector is not None:
                    if sector==last_sector:
                        d=0
                    elif tuple(sorted((sector,last_sector))) in edges:
                        d=1
                    elif any(tuple(sorted((sector,j))) in edges and
                             tuple(sorted((last_sector,j))) in edges for j in shell):
                        d=2
                    else:
                        d=3
                    pair_counts['pairs']+=1
                    pair_counts['endpoint_repeat']+=int(last_endpoint==endpoint)
                    pair_counts['stroke_repeat']+=int(d==0)
                    if pair_counts['pairs']==1:
                        pair_counts['centers_with_pair']+=1
                        pair_counts['first_endpoint_repeat']+=int(last_endpoint==endpoint)
                        pair_counts['first_stroke_repeat']+=int(d==0)
                observed.append([int(start+last_trough),int(start+t),sector,d])
                last_sector, last_endpoint, last_trough=sector,endpoint,None
            assert observed==row['strokes'], (name,start,center)
            assert sum(row['hist'])==pair_counts['pairs']
            for g in row['groups']:
                counted[g].update(pair_counts)
        answer[name]={g:dict(v) for g,v in counted.items()}
    total=defaultdict(Counter)
    for groups in answer.values():
        for group,counts in groups.items():
            total[group].update(counts)
    return {'datasets':answer,'total':{k:dict(v) for k,v in total.items()}}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--weeks',type=Path,default=Path(__file__).resolve().parents[1]/'weeks')
    args=parser.parse_args()
    measured=records(args.data,args.output,args.weeks)
    (args.output/'matched_endpoints.json').write_text(json.dumps(measured,indent=2)+'\n')
    print(json.dumps(measured['total'],indent=2))
