# Independent low-dimensional spectral replay, no fits.
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,expm
from math import sqrt
s=Path('nov7.py').read_text().split('# Canonical normalized')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
g={};exec(s,g)
D,C,geom=g['D'],g['Cbridge'],g['geom']; K=D@D+C
V=[i for v in geom.values() for i in range(v['offset'],v['offset']+v['V'])]; K=K[np.ix_(V,V)]
ico=geom['icosahedron']; i0=ico['v_offset']; L=ico['b1']@ico['b1'].T; A=5*np.eye(12)-L
from itertools import combinations
import networkx as nx
anti=[np.argmin(np.linalg.norm(ico['points']+v,axis=1)) for v in ico['points']]
for inds in combinations(range(12),6):
 if all(anti[i] in inds for i in inds):
  G=nx.from_numpy_array(A[np.ix_(inds,inds)])
  if nx.is_connected(G) and all(d==2 for _,d in G.degree): break
S=[i0+i for i in inds]; outside=sorted(set(range(i0,i0+12))-set(S)); others=list(range(i0)); R=sorted(set(range(12))-set(inds)); H=2*np.eye(12)+2*A
L5=5*np.eye(5)-np.ones((5,5)); dip=np.array([4,2,4,3-sqrt(5),5-sqrt(5)]); Hd=np.diag(dip)+L5
for i,v in enumerate(geom.values()):
 assert np.linalg.norm((v['b1']@v['b1'].T)@v['Pdip']-dip[i]*v['Pdip'])<1e-10

def evalop(M,p):
 w,U=eigh(M); return (U*np.maximum(w,0)**p)@U.T
for t in (.001,.01,.1,.5,1.,2.):
 U=expm(-1j*t*H); exact=np.sin(6*t)**2/6+3*np.sin(2*sqrt(5)*t)**2/10
 measured=np.linalg.norm(U[np.ix_(R,inds)])**2/6;assert abs(measured-exact)<1e-12
 print('lift t, closed form, exact matrix:',t,exact,measured)
for p in (1.,.5):
 full=evalop(K,p); small=evalop(Hd,p)
 for t in (.001,.01,.1,.5,1.,2.):
  c=(1+4*np.exp(-1j*t*5**p))/5; d=expm(-1j*t*small)[4,4]
  a=(c-np.exp(-1j*t*6**p))/12; b=(d-np.exp(-1j*t*(5+sqrt(5))**p))/(4*sqrt(5))
  local=6*(abs(a)**2+abs(b)**2); other=(1-abs(c)**2)/12+(1-abs(d)**2)/4
  U=expm(-1j*t*full); lm=np.linalg.norm(U[np.ix_(outside,S)])**2/6; om=np.linalg.norm(U[np.ix_(others,S)])**2/6
  assert abs(lm-local)<1e-12 and abs(om-other)<1e-12
  print('native power, t, local, intersolid, residual:',p,t,local,other,max(abs(lm-local),abs(om-other)))
print('PASS analytic leakage, no physical clock selected')
