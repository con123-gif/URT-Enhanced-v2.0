"""Full 0+1 oscillator Schur certificate; no complement truncation."""
from native import *
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh,LinearOperator
c=next(c for c in components if len(c)==210);n=len(c)
for label,H in [('R',Hs[0]),('L',Hs[1])]:
 ev,Q=eigh(H[np.ix_(c,c)]);K=(Q*abs(ev))@Q.conj().T;K2=K@K
 for sectors in [(3,), (3,5)]:
  D=[];V=np.zeros(n);omegas=[]
  for i in sectors:
   h=(h3 if i==3 else h5)[c];om=np.sqrt(18 if i==3 else 16);_,_,vh=np.linalg.svd(h,full_matrices=False);g=h@vh[:4].T
   V+=(.25-.5/om**2)*np.sum(g*g,axis=1);D.append((g[None,:,:]-g[:,None,:])/np.sqrt(2*om**3));omegas.extend([om]*4)
  D=np.concatenate(D,axis=2);S=np.exp(-np.sum(D**2,axis=2)/2);d=len(omegas)+1;w=np.array([0]+omegas);F=np.empty((d,d,n,n));F[0,0]=S
  for a in range(1,d):
   F[a,0]=D[:,:,a-1]*S;F[0,a]=-F[a,0]
   for b in range(1,d):F[a,b]=((a==b)-D[:,:,a-1]*D[:,:,b-1])*S
  A=(F*K).transpose(0,2,1,3).reshape(d*n,d*n);P=(F*K2).transpose(0,2,1,3).reshape(d*n,d*n);G=P-A@A;G=(G+G.conj().T)/2
  A+=np.diag((V[None]+w[:,None]).ravel());assert np.max(abs(A-A.conj().T))<1e-12
  U=eigh(A,subset_by_index=[0,0],eigvals_only=True)[0];gap=2*min(omegas)+min(V)-U;assert gap>0
  L=eigh(A-G/gap,subset_by_index=[0,0],eigvals_only=True)[0];print('SINGLE',label,sectors,'lower',L,'upper',U,'gap',gap,flush=True)
