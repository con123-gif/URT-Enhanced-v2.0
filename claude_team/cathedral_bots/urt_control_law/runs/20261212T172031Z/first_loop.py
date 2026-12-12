# Independent A1 alternative: first reduced cycle on native face adjacency.
import sys, hashlib, json
from fractions import Fraction as Fr
from functools import lru_cache
from pathlib import Path
import numpy as np
src=Path(sys.argv[1]).read_text().split('# For any 50-component')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
adj=[tuple(map(int,np.flatnonzero(row))) for row in face_adj]
primal=[set(map(int,np.flatnonzero(row))) for row in Aico]
@lru_cache(None)
def area(edges):
 blocked=set(edges);seen={0};todo=[0]
 while todo:
  u=todo.pop()
  for v in primal[u]:
   if v not in seen and tuple(sorted((u,v))) not in blocked:seen.add(v);todo.append(v)
 assert 0<len(seen)<12
 return min(len(seen),12-len(seen))
def loop_area(path,v):
 i=path.index(v);cyc=path[i:]+(v,);edges=tuple(sorted(tuple(sorted(set(faces[a])&set(faces[b]))) for a,b in zip(cyc,cyc[1:])))
 assert all(len(e)==2 for e in edges)
 return area(edges),len(cyc)-1
counts=[0]*21;absorb=[0]*21
def rec(path):
 counts[len(path)]+=1;child=[];g=[Fr(0)]*8;g[-1]=1
 for v in adj[path[-1]]:
  if len(path)>1 and v==path[-2]:continue
  if v not in path:child.append(rec(path+(v,)))
  else:
   a,n=loop_area(path,v);g[a-1]+=1;g[6]+=int(n==5);absorb[n]+=1
 m=g.copy();m[-1]=3
 denom=Fr(3)-sum((x[1] for x in child),Fr(0))
 A=tuple((m[i]+sum((x[0][i] for x in child),Fr(0)))/denom for i in range(8))
 b=1/denom
 nden=3 if len(path)==1 else 2
 nb=tuple((g[i]+sum((x[2][i] for x in child),Fr(0)))/nden if i<7 else Fr(1)+sum((x[2][i] for x in child),Fr(0))/nden for i in range(8))
 return A,b,nb
A,_,NB=rec((0,))
assert sum(A[:6])==sum(NB[:6])==1
cos=[Fr(1,2),Fr(-1,2),Fr(-1),Fr(-1,2),Fr(1,2),Fr(1)]
for name,vec in [('memoryless',A),('nonbacktracking',NB)]:
 vals=list(vec)+[sum(a*b for a,b in zip(vec,cos))]
 print(name,'area probabilities, pentagon, mean steps, mean cos:',[float(x) for x in vals])
 for x in vals:
  n,d=x.numerator,x.denominator
  print(' exact',str(x) if max(n.bit_length(),d.bit_length())<200 else f'bits {n.bit_length()}/{d.bit_length()} sha256 '+hashlib.sha256(f'{n:x}/{d:x}'.encode()).hexdigest())
print('path counts',counts,'absorbing edge counts by length',absorb,'unique cycles',area.cache_info())
from collections import defaultdict
live={(0,):1};total=1
for t in range(1,13):
 nxt=defaultdict(int);hit=0;pent=0
 for path,w in live.items():
  for v in adj[path[-1]]:
   if len(path)>1 and v==path[-2]:nxt[path[:-1]]+=w
   elif v not in path:nxt[path+(v,)]+=w
   else:
    hit+=w;pent+=w*int(len(path)-path.index(v)==5)
 assert sum(nxt.values())+hit==3*total
 print('hazard',t,Fr(hit,3*total),'pentagon unconditional',Fr(pent,3**t),'survival',Fr(sum(nxt.values()),3**t));live=nxt;total=sum(live.values())
