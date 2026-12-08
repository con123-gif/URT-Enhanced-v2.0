"""Independent residual-Krylov trial for neutral contact pair.
OPENBLAS_NUM_THREADS=1 python -u combined.py PATH_TO_ORIGINAL_REPO
native.py: unmodified geometry loader from exact_certification 200957Z.
Conditional canonical oscillator quantization; P5 unit gain is a hypothesis.
"""
from native import *
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.linalg import eigh

def model(H,c,sectors,shared):
 n=len(c);ev,Q=eigh(H[np.ix_(c,c)]);K=(Q*abs(ev))@Q.conj().T
 D=[];V=np.zeros(n);P=np.zeros((n,n));omegas=[]
 for i in sectors:
  h=(h3 if i==3 else h5)[c];om=np.sqrt(18 if i==3 else 16)
  _,_,vh=np.linalg.svd(h,full_matrices=False);g=h@vh[:4].T
  assert np.linalg.norm(g@g.T-h@h.T)<1e-10
  q=.25-.5/om**2;V+=q*np.sum(g*g,axis=1);P+=(2*q if shared else -1/om**2)*(g@g.T)
  D.append((g[None,:,:]-g[:,None,:])/np.sqrt(2*om**3));omegas.extend([om]*4)
 D=np.concatenate(D,axis=2);S=np.exp(-np.sum(D**2,axis=2)/2);d=len(omegas)+1;w=np.array([0]+omegas);F=np.empty((d,d,n,n));F[0,0]=S
 for a in range(1,d):
  F[a,0]=D[:,:,a-1]*S;F[0,a]=-F[a,0]
  for b in range(1,d):F[a,b]=((a==b)-D[:,:,a-1]*D[:,:,b-1])*S
 assert np.max(abs(F-F.transpose(1,0,3,2)))<1e-13
 A=F*K;P+=V[:,None]+V[None,:];A0=A[0,0];As=A0+np.diag(V);U=eigh(As,eigvals_only=True)[0]
 G=(K@K)*S-A0@A0;G=(G+G.conj().T)/2
 assert eigh(G,eigvals_only=True)[0]>-1e-10
 gap=min(omegas)+min(V)-U;assert gap>0
 lower=eigh(As-G/gap,eigvals_only=True)[0];static=eigh(K+np.diag(V),eigvals_only=True)[0]
 def vacuum(x):
  X=x.reshape(n,n);return (A0@X+X@A0+P*X).ravel()
 op=LinearOperator((n*n,n*n),matvec=vacuum,dtype=complex);e,Z=eigsh(op,k=1,which='SA',tol=2e-9,v0=np.exp(1j*np.arange(n*n)*np.sqrt(3)))
 def act(x):
  X=x.reshape(d,n,n);return (np.array([sum(A[a,b]@X[b]+X[b]@A[b,a] for b in range(d)) for a in range(d)])+(P[None]+w[:,None,None])*X).ravel()
 x=np.zeros((d,n,n),complex);x[0]=Z[:,0].reshape(n,n);x=x.ravel();x/=np.linalg.norm(x);basis=[];images=[];vals=[]
 for j in range(7):
  basis.append(x);y=act(x);images.append(y);B=np.stack(basis);Y=np.stack(images);small=B.conj()@Y.T
  assert np.max(abs(small-small.conj().T))<1e-10
  eig,vec=eigh(small);vals.append(eig[0]);assert j==0 or vals[-1]<=vals[-2]+1e-10
  coeff=vec[:,0];trial=coeff@B;Htrial=coeff@Y;x=Htrial-eig[0]*trial
  for _ in range(2):x-=(B.conj()@x)@B
  nr=np.linalg.norm(x)
  if nr<1e-10:break
  x/=nr
 direct=np.vdot(trial,act(trial)).real/np.vdot(trial,trial).real;assert abs(direct-vals[-1])<1e-10
 print('RESULT',{'sectors':sectors,'shared':shared,'static_lower':float(static),'schur_lower':float(lower),'single_upper':float(U),'pair_trials':[float(v) for v in vals],'direct':float(direct),'binding_margin':float(2*max(lower,static)-direct),'residual':float(np.linalg.norm(Htrial-vals[-1]*trial))},flush=True)
cs=[c for c in components if len(c)==210]
ci=int(sys.argv[2]) if len(sys.argv)>2 else 0
label=sys.argv[3] if len(sys.argv)>3 else 'L'
print('COMPONENT',ci,label,flush=True)
for s,sh in [((3,),True),((3,),False),((3,5),True),((3,5),False)]:model(Hs[1 if label=='L' else 0],cs[ci],s,sh)
