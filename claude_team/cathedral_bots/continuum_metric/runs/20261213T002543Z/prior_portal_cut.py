"""Geometry prefix used by prior L1 checkpoint. No Delta or data.
Only prefix consumed by current replay; prior unrelated tests omitted.
"""
import sys,hashlib
import numpy as np
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
from itertools import product
from pathlib import Path
p=Path(sys.argv[1]); src=p.read_text(); print('NOV7 sha256',hashlib.sha256(p.read_bytes()).hexdigest())
pre=src.split('# The same 64 histories')[0]
pre='\n'.join(l for l in pre.splitlines() if not l.startswith(('Delta=','eta=','r=','theta=','N=')))
g={};exec(pre,g)
K=g['Cbridge'].copy(); R=np.zeros((50,190))
for v in g['geom'].values():
 o,n,e,f,v0=(v[k] for k in ('offset','V','E','F','v_offset')); b1,b2=v['b1'],v['b2']
 K[o:o+n,o:o+n]+=b1@b1.T
 K[o+n:o+n+e,o+n:o+n+e]+=b2@b2.T
 K[o+n+e:o+n+e+f,o+n+e:o+n+e+f]+=b2.T@b2
 R[v0:v0+n,o:o+n]=np.eye(n)
L=g['C']@g['Plinear']@R
w,U=eigh(K); bands=[]
for i in range(len(w)):
 if not bands or abs(w[i]-w[bands[-1][0]])>1e-9:bands.append([i])
 else:bands[-1].append(i)
active=[]
for ids in bands:
 V=U[:,ids]; M=(L@V)@(L@V).T
 if np.linalg.norm(M)>1e-9:active.append((np.mean(w[ids]),V,M))
print('all bands',[(round(float(w[i[0]]),9),len(i)) for i in bands]);print('active',[(float(m),int(np.linalg.matrix_rank(M,tol=1e-9))) for m,V,M in active])
P=[g['P3'],g['P5']]; hidden=[18.,16.]; hE=np.arccosh(1+np.array(hidden)/2)
C=np.array([[[np.sum(s*a[2]*b[2]) for b in active] for a in active] for s in P])
assert C.min()>-1e-10
C[abs(C)<1e-10]=0
print('tensor weights total',C.sum(axis=(1,2)))
print('hidden rest energies',hE)
def eval_band(m,k):
 A=m+2+1.5*np.sum(1-np.cos(k),axis=-1); B=2*np.prod(np.cos(k/2),axis=-1)
 D=np.sqrt((A-B)*(A+B)); E=np.arccosh(A/np.maximum(B,1e-300)); r=B/(A+D)
 return A,B,D,E,r
