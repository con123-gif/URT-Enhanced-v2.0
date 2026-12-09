#!/usr/bin/env python3
"""All 8192 contact labels in the conditional neutral bond mediator model.
Use global spin flip quotient and exact onsite pruning, no Q124 barrier restriction.
Run: OPENBLAS_NUM_THREADS=1 python wall.py PATH_TO_Q101_SCRIPT
"""
import sys,runpy,hashlib,itertools
from pathlib import Path
import sympy as S,numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831'; d={};exec(compile(p.read_text().split('# Original 64-history partial isometry')[0],str(p),'exec'),d);rt=S.sqrt(5)
C=d['C'];Pl=d['Pl'];K=C*d['P5v']*C.T+d['P3']+d['P5']; den=int(S.ilcm(*[x.q for x in K]));Ki=np.array(K*den,dtype=np.int64);D0=den*60**4
A=np.array((60*Pl).applyfunc(lambda x:S.expand(x).coeff(rt,0)),dtype=np.int64);B=np.array((60*Pl).applyfunc(lambda x:S.expand(x).coeff(rt,1)),dtype=np.int64);assert 60*Pl==S.Matrix(A)+rt*S.Matrix(B)
C=np.array(C,dtype=np.int64);masks=np.arange(4096);words=1-2*((masks[:,None]>>np.arange(12))&1);ee=sum(words[:,i]*words[:,j] for i,j in d['edges']);mm=words.sum(axis=1)
# Site energy excess = (ga+gb sqrt5)/2. Centre spin +1 representatives.
ga=2*ee+mm+16;gb=mm+4
# Exact sign with integers, no tolerance.
def pos(a,b):
 a=int(a);b=int(b)
 if a>=0 and b>=0:return a+b>0
 if a<=0 and b<=0:return False
 return a*a>5*b*b if a>0 else 5*b*b>a*a
assert all((a==b==0) or pos(a,b) for a,b in zip(ga,gb));g=np.where((ga==0)&(gb==0))[0];assert len(g)==30
# Independent direct ground upper bound.
x=words@A.T@C.T;y=words@B.T@C.T;fa=x*x+5*y*y;fb=2*x*y

def metric(i,j):
 a=fa[i]-fa[j];b=fb[i]-fb[j];return int(a@Ki@a+5*(b@Ki@b)),int(2*(a@Ki@b))
def value(pair):return (pair[0]+np.sqrt(5)*pair[1])/(4*D0)
pairs=[metric(i,j) for i,j in itertools.combinations(g,2)];assert all(pos(a,b) for a,b in pairs);upper=min(pairs,key=value);assert all(z==upper or pos(z[0]-upper[0],z[1]-upper[1]) for z in pairs);assert upper[1]==0;U=S.Rational(upper[0],4*D0);assert U==S.Rational(32,5)
# Any path of cost <= U visits only vertices with onsite excess <= U;
# all bond/onsite terms nonnegative. Compare using exact common integer denominator.
keep=np.array([not pos(5*a-64,5*b) for a,b in zip(ga,gb)]); ids=np.where(keep)[0];print('all physical spin labels',8192,'flip quotient',4096,'eligible quotient states',len(ids),'direct upper',U)
fa=fa[ids];fb=fb[ids];ga=ga[ids];gb=gb[ids];g=np.where((ga==0)&(gb==0))[0]
assert 12*20*20*int(np.max(abs(Ki)))*int(max(np.max(abs(fa)),np.max(abs(fb))))**2+4*D0*int(max(np.max(abs(ga)),np.max(abs(gb))))<2**63
A=fa@Ki@fa.T+5*fb@Ki@fb.T; B=fa@Ki@fb.T
WA=A.diagonal()[:,None]+A.diagonal()[None,:]-2*A+D0*(ga[:,None]+ga[None,:]);WB=2*(B.diagonal()[:,None]+B.diagonal()[None,:]-B-B.T)+D0*(gb[:,None]+gb[None,:])
n=len(ids);rr,cc=np.where(~np.eye(n,dtype=bool));assert all((a==b==0) or pos(a,b) for a,b in zip(WA[rr,cc],WB[rr,cc]));weights=(WA+np.sqrt(5)*WB)/(4*D0)
# One source suffices by native A5 transitivity on centre-positive ground labels (Q101).
start=g[0];dist,pred=dijkstra(csr_matrix((weights[rr,cc],(rr,cc)),shape=(n,n)),indices=start,return_predecessors=True,directed=False);cache={int(start):(0,0)}
def pp(j):
 j=int(j)
 if j not in cache:
  k=int(pred[j]);a,b=pp(k);cache[j]=(a+int(WA[k,j]),b+int(WB[k,j]))
 return cache[j]
ps=[pp(j) for j in range(n)]
for i,j in zip(rr,cc):
 a=ps[i][0]+int(WA[i,j])-ps[j][0];b=ps[i][1]+int(WB[i,j])-ps[j][1];assert (a==b==0) or pos(a,b)
ends=[j for j in g if j!=start];end=min(ends,key=lambda j:dist[j]);best=ps[end];assert all(ps[j]==best or pos(ps[j][0]-best[0],ps[j][1]-best[1]) for j in ends);path=[end]
while path[-1]!=start:path.append(int(pred[path[-1]]))
print('Bellman inequalities',len(rr),'exact global min relaxed wall',S.simplify((S.Integer(best[0])+rt*S.Integer(best[1]))/(4*D0)),'path',ids[path[::-1]].tolist());print('PASS (conditional discrete mediator only)')
