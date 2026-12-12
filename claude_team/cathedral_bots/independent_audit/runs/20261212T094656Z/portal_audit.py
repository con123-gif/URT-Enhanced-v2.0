from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from itertools import combinations
import networkx as nx
s=Path('nov7.py').read_text().split('# The same 64 histories')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
g={};exec(s,g)
E=g['Eraw']; C=g['C']; P3=g['P3']; P5=g['P5']; Iico=g['Iico']; white=g['whiten']; ico=g['ico']; pts=ico['points']; off=ico['v_offset']; A=5*np.eye(12)-ico['b1']@ico['b1'].T
# Compare native simultaneous whitening to two explicit no-fit orthogonal flags.
D=white(E[:,:3]); Q=white(E[:,3:]); Qd=white(E[:,3:]-D@(D.T@E[:,3:])); Dq=white(E[:,:3]-Q@(Q.T@E[:,:3]))
ports={'native':g['Plinear'],'dipole-first':Iico@np.column_stack((D,Qd)).T,'quadrupole-first':Iico@np.column_stack((Dq,Q)).T}
for p in ports.values(): assert np.linalg.norm(p.T@p-g['Plinear'].T@g['Plinear'])<1e-12
print('raw dipole-quadrupole cross Gram norm:',np.linalg.norm(E[:,:3].T@E[:,3:]))
print('whitening changes portal but not input projector:',{k:float(np.linalg.norm(p-ports['native'])) for k,p in ports.items()})
anti=[int(np.argmin(np.linalg.norm(pts+v,axis=1))) for v in pts]; belts=[]
for S in combinations(range(12),6):
 if any(anti[i] not in S for i in S):continue
 graph=nx.from_numpy_array(A[np.ix_(S,S)])
 if not nx.is_connected(graph) or not all(d==2 for _,d in graph.degree):continue
 order=[0]
 while len(order)<6:order.append(next(i for i in graph.neighbors(order[-1]) if i not in order))
 belts.append([off+S[i] for i in order])
assert len(belts)==10
for k,port in ports.items():
 R=C@port; powers=[]; measured=[]; odd=[]
 for S in belts:
  for sign in (-1,1):
   v=np.zeros(50,complex);v[S]=np.exp(sign*2j*np.pi*np.arange(6)/3)/np.sqrt(6)
   f=(R@v)**2; p3=np.linalg.norm(P3@f)**2;p5=np.linalg.norm(P5@f)**2;powers.append((p3,p5));odd.append(np.linalg.norm((port@v)[:0]))
   # Complete which-site collapse is a classical ensemble of unit field preparations;
   # this is not the expectation of a linear quantum observable of rho.
   measured.append([sum(np.linalg.norm(P@(R[:,i]**2))**2 for i in S)/6 for P in (P3,P5)])
 a=np.array(powers);b=np.array(measured);print(k,'coherent powers min/max:',a.min(0),a.max(0),'site-prepared ensemble min/max:',b.min(0),b.max(0))
 if k=='dipole-first':assert a[:,0].max()<1e-25
 if k=='native':assert a[:,0].min()>1e-7
 # Check raw source response through unforced-history poles with equal unit gains at flat clock.
 # Fixed clock winding m is a diagnostic preparation, not physical time selection.
 ratios=[]
 for m in range(24):
  ell=2*(np.pi/np.e)**2*(1-np.cos(4*np.pi*m/24))
  x=a/np.array([(18+ell)**2,(16+ell)**2]);ratios.extend(x[:,1]/x.sum(1))
 print(k,'equal-gain conditional history P5 power fraction min/max:',min(ratios),max(ratios))
print('PASS: portal orthogonal flag changes channel even though input subspace fixed; no Delta, fitted inputs, physical channel ID')
