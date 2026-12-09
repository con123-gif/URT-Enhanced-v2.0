import numpy as np
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
x=np.load('native.npz'); H=x['R']; g=x['gs'][0]; _,lab=connected_components(csr_matrix(abs(H)>1e-10),directed=False)
for size in (1,210):
 ix=next(np.flatnonzero(lab==i) for i in np.unique(lab) if np.sum(lab==i)==size); h=H[np.ix_(ix,ix)]; K=h@h; G=np.diag(g[ix]); m=len(ix); I=np.eye(m)
 K0=np.kron(np.eye(2),K)+np.kron(np.array([[2,-2],[-2,2]]),I); G0=np.kron(np.eye(2),G)
 B=np.block([[K0,G0],[G0,-K0]]); V=np.kron(np.eye(2),np.kron(np.diag([1.,-1.]),I)); ev,U=eigh(B); assert ev[2*m]>0
 M=U[:,2*m:].conj().T@V@U[:,:2*m]; exact=-2*np.sum(abs(M)**2/(ev[2*m:,None]-ev[None,:2*m]))
 def energy(a):return eigh(B+a*V,eigvals_only=True,check_finite=False)[:2*m].sum()
 base=energy(0); errors=[]
 for a in (.02,.01):
  fd=(energy(a)+energy(-a)-2*base)/a**2;errors.append(abs(fd-exact));print(size,a,exact,fd,abs(fd-exact),flush=True)
 assert errors[-1]<1e-4*max(1,abs(exact))
 Usite=np.kron(np.diag(np.exp(1j*np.array([.37,-.23]))),I); K1=Usite@K0@Usite.conj().T
 B1=np.block([[K1,G0],[G0,-K1]]); diff=np.max(abs(eigh(B1,eigvals_only=True)-ev));print('gauge',size,diff,flush=True);assert diff<1e-8
