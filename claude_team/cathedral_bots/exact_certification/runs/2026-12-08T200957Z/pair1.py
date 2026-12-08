from native import *
from scipy.sparse.linalg import eigsh,LinearOperator
c=next(c for c in components if len(c)==210);g=h3[c];n=len(c);norm=np.sum(g*g,axis=1);dot=g@g.T;omega=np.sqrt(18.);_,s,Vh=np.linalg.svd(g,full_matrices=False);g=g@Vh[:4].T;assert np.linalg.norm(g@g.T-dot)<1e-10
D=(g[None,:,:]-g[:,None,:])/np.sqrt(2*omega**3);S=np.exp(-np.sum(D**2,axis=-1)/2);F=np.empty((5,5,n,n));F[0,0]=S
for a in range(4):
 F[a+1,0]=D[:,:,a]*S;F[0,a+1]=-F[a+1,0]
 for b in range(4):F[a+1,b+1]=((a==b)-D[:,:,a]*D[:,:,b])*S
assert np.max(abs(F-F.transpose(1,0,3,2)))<1e-14
for label,H in zip(('R','L'),Hs):
 ev,u=eigh(H[np.ix_(c,c)]);K=(u*abs(ev))@u.conj().T
 V=2/9*norm;L=eigh(K+np.diag(V),eigvals_only=True)[0];A=F*K
 if label=='L':
  Y=u*np.sqrt(abs(ev));Kpos=Y@Y.conj().T;Hc=H[np.ix_(c,c)];err=np.linalg.norm(Kpos@Kpos-Hc@Hc);C=np.linalg.cholesky(Kpos+np.diag(V)-.76*np.eye(n));chol=np.linalg.norm(Kpos+np.diag(V)-.76*np.eye(n)-C@C.conj().T);print('static lower diagnostic',.76-np.sqrt(err)-chol,'sqrt residual',err,'Cholesky residual',chol,flush=True)

 for typ,coef in [('shared',4/9),('additive',-1/18)]:
  P=V[:,None]+V[None,:]+coef*dot
  def act0(x):
   z=x.reshape(n,n);return (A[0,0]@z+z@A[0,0]+P*z).ravel()
  op=LinearOperator((n*n,n*n),matvec=act0,dtype=complex);e,vec=eigsh(op,k=1,which='SA',tol=1e-9,v0=np.exp(1j*np.arange(n*n)*np.sqrt(2)));Z=vec[:,0].reshape(n,n);r=np.array([A[a,0]@Z+Z@A[0,a] for a in range(1,5)])
  rnorm=np.linalg.norm(r);r/=rnorm
  R=np.array([sum(A[a,b]@r[b-1]+r[b-1]@A[b,a] for b in range(1,5))+(P+omega)*r[a-1] for a in range(1,5)])
  h=float(np.vdot(r,R).real);ritz=eigh([[e[0],rnorm],[rnorm,h]],eigvals_only=True)[0];print(label,typ,'static single',L,'pair0',e[0],'coupling',rnorm,'excited diag',h,'ritz',ritz,'binding lower',2*L-ritz,flush=True)
  if label=='L' and typ=='shared':
   def act(x):
    z=x.reshape(5,n,n);return np.array([sum(A[a,b]@z[b]+z[b]@A[b,a] for b in range(5))+(P+(omega if a else 0))*z[a] for a in range(5)]).ravel()
   rng=np.random.default_rng(1);x=rng.normal(size=5*n*n)+1j*rng.normal(size=5*n*n);y=rng.normal(size=5*n*n)+1j*rng.normal(size=5*n*n);assert abs(np.vdot(x,act(y))-np.vdot(act(x),y))<1e-7
   _,vritz=eigh([[e[0],rnorm],[rnorm,h]]);trial=np.concatenate([vritz[0,0]*Z[None],vritz[1,0]*r]).ravel();direct=np.vdot(trial,act(trial)).real/np.vdot(trial,trial).real;print('direct Ritz',direct,'normalization',np.linalg.norm(trial),flush=True);assert abs(direct-ritz)<1e-10 and direct<1.42
   op=LinearOperator((5*n*n,5*n*n),matvec=act,dtype=complex);ini=np.concatenate([Z[None],-0.1*r]).ravel();e1,vec1=eigsh(op,k=1,which='SA',tol=1e-7,maxiter=500,v0=ini,ncv=16);print('FULL',e1[0], 'res',np.linalg.norm(act(vec1[:,0])-e1[0]*vec1[:,0]),'binding lower',2*L-e1[0],flush=True)
