from pathlib import Path
import numpy as np
import sympy as sp
import networkx as nx
from scipy.linalg import expm,eigh
import itertools as it
# Reconstruct the original geometry without Delta, eta or golden clock input.
s=Path('nov7.py').read_text().split('# Original six-bit')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
g={};exec(s,g)
D,C,geom=g['D'],g['Cbridge'],g['geom']; K=D@D+C
V=[i for v in geom.values() for i in range(v['offset'],v['offset']+v['V'])]
K=K[np.ix_(V,V)]; ico=geom['icosahedron']; i0=ico['v_offset']; pts=ico['points']; L=ico['b1']@ico['b1'].T; A=5*np.eye(12)-L
assert len(V)==50
print('native vertex stiffness E6 multiplicity:',sum(abs(np.linalg.eigvalsh(K)-6)<1e-9))
w,U=eigh(K); W=U[:,abs(w-6)<1e-9]; R=g['Plinear']; print('native E6 portal rank:',np.linalg.matrix_rank(R@W,tol=1e-10))
assert W.shape==(50,8) and np.linalg.matrix_rank(R@W,tol=1e-10)==5
anti=[np.argmin(np.linalg.norm(pts+v,axis=1)) for v in pts]
for inds in it.combinations(range(12),6):
 if any(anti[i] not in inds for i in inds):continue
 sub=nx.from_numpy_array(A[np.ix_(inds,inds)]);
 if nx.is_connected(sub) and all(d==2 for _,d in sub.degree):break
order=[0]
while len(order)<6:order.append(next(i for i in sub.neighbors(order[-1]) if i not in order))
S=[i0+inds[i] for i in order]; out=sorted(set(range(50))-set(S)); others=list(range(i0)); ext=sorted(set(range(i0,i0+12))-set(S))
v=np.zeros(50,complex);v[S]=np.exp(2j*np.pi*np.arange(6)/3)/np.sqrt(6)
assert np.linalg.norm(K@v-6*v)<1e-11
rho=np.outer(v,v.conj()); diag=np.diag(np.diag(rho));
print('native coherent eigen residual:',np.linalg.norm(K@v-6*v))
for label,op in [('stiffness as Schrodinger generator (declared)',K),('positive frequency square root (declared)',(U*np.sqrt(np.maximum(w,0)))@U.T)]:
 c1=np.linalg.norm(op[np.ix_(ext,S)])**2/6;c2=np.linalg.norm(op[np.ix_(others,S)])**2/6
 print(label,'local/other/total:',c1,c2,c1+c2)
 for t in (0.001,0.01,.1,.5,1):
  e=expm(-1j*t*op); l=np.trace((e@diag@e.conj().T)[np.ix_(out,out)]).real; q=np.trace((e@rho@e.conj().T)[np.ix_(out,out)]).real
  assert abs(q)<1e-9; print('time/total-dephased leakage:',t,l)
exact=sp.Rational(21,5)-6/sp.sqrt(5)
assert abs(float(exact)-np.linalg.norm(K[np.ix_(out,S)])**2/6)<1e-12
print('exact native K coefficient:',exact, float(exact)); print('PASS; two kinetic alternatives, neither selected')
