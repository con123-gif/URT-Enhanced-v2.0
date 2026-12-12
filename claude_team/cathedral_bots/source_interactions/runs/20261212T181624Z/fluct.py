import sys,runpy,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
root=Path(sys.argv[1]); src=root/'research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
print('Q125 sha256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
d=runpy.run_path(str(src)); C=np.array(d['C'],int); W=np.array(d['W'],int)
D=d['D']; A=np.array(d['A'],np.int64); B=np.array(d['B'],np.int64)
words=np.array([s for _,s in d['states']],np.int64); N=len(words); links=np.array(d['links']); ii,jj=links[:,:2].T
axes=d['axis']; S=d['S']; line=np.linalg.eigh(S)[1][:,:,1]; phase=[]
for i,j,_ in links:
 u=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+axes[i]@axes[j])); phase.append(np.vdot(line[i],u@line[j]))
phase=np.array(phase); assert max(abs(abs(phase)-1))<1e-10
Ca=C@A; Cb=C@B; P=(Ca+np.sqrt(5)*Cb)/D; X=words@P.T
p=1009;sqrt5=244;assert sqrt5**2%p==5
Pm=(Ca+sqrt5*Cb)*pow(int(D),-1,p)%p; Xm=words@Pm.T%p
# Each b is native projected ambient axis. Reuse Q125 wedge, hold Q124 transports fixed.
def jvals(F,G): return np.einsum('ni,ni->n',F[ii]@W,G[jj])
def coeff(X,b):
 F0=X*X; F1=2*X*b; F2=np.broadcast_to(b*b,X.shape)
 return [jvals(F0,F0),jvals(F1,F0)+jvals(F0,F1),jvals(F2,F0)+jvals(F1,F1)+jvals(F0,F2),jvals(F2,F1)+jvals(F1,F2)]
def mat(v,ph=None):
 H=np.zeros((N,N),complex if ph is not None else float)
 if ph is None: H[ii,jj]=v;H[jj,ii]=-v
 else: H[ii,jj]=1j*v*ph;H[jj,ii]=H[ii,jj].conj()
 return H
base=coeff(X,P[:,0])[0]/2
assert max(abs(base-np.array([float(a)+np.sqrt(5)*float(b) for a,b in d['jfield'].values()])))<1e-9
H=[mat(base),mat(base,phase)]; G=[h.conj().T@h for h in H]; G0=[g.copy() for g in G]
basis={}
def add(v):
 for r in mat(v).astype(np.int64)%p:
  while True:
   nz=np.flatnonzero(r)
   if not len(nz):break
   k=int(nz[0]);v=int(r[k])
   if k not in basis: basis[k]=r*pow(v,-1,p)%p;break
   r=(r-v*basis[k])%p
 return len(basis)
# Exact rank from modular arithmetic; avoid overflowing cubic products by reducing b and X.
add(coeff(Xm,Pm[:,0])[0]);print('base modular rank',len(basis),flush=True)
def show(label):
 print(label,'modular R rank',len(basis),flush=True)
 for g in G:
  e=eigvalsh(g);print('zero/min/max',sum(e<1e-7),e[0],e[-1],flush=True)
show('base')
for a in range(12):
 add(coeff(Xm,Pm[:,a])[1]); v=coeff(X,P[:,a])[1]/2
 for k,h in enumerate([mat(v),mat(v,phase)]):G[k]+=h.conj().T@h
show('base+first derivative')
for a in range(12):
 for n in (2,3):
  add(coeff(Xm,Pm[:,a])[n]); v=coeff(X,P[:,a])[n]/2
  for k,h in enumerate([mat(v),mat(v,phase)]):G[k]+=h.conj().T@h
show('plus pure higher coefficients')
for a in range(12):
 for b in range(a):
  add(coeff(Xm,Pm[:,a]+Pm[:,b])[2]-coeff(Xm,Pm[:,a])[2]-coeff(Xm,Pm[:,b])[2]);v=(coeff(X,P[:,a]+P[:,b])[2]-coeff(X,P[:,a])[2]-coeff(X,P[:,b])[2])/2
  for k,h in enumerate([mat(v),mat(v,phase)]):G[k]+=h.conj().T@h
show('plus mixed quadratic')
