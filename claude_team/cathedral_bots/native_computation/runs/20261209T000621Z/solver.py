"""NOV7 two-site Gauss tube with spatial propagation of both hidden species.
Run OPENBLAS_NUM_THREADS=1 python -u solver.py /path/to/nov7.py
"""
import sys,hashlib,itertools as it
from pathlib import Path
import numpy as np
from scipy.special import roots_laguerre,iv
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh
src=Path(sys.argv[1]).read_bytes();assert hashlib.sha1(('blob '+str(len(src))+'\0').encode()+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
E=ns['Eglobal'];V=(E[:,0]+E[:,3])/np.sqrt(2);inds=[]
for name in ns['names']:
 z=ns['geom'][name];inds+=list(range(z['offset'],z['offset']+z['V']))
D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(inds,inds)];F=ns['C']@ns['Plinear'];m=float(V@K@V);g=np.array([np.linalg.norm(ns[p]@(F@V)**2) for p in ['P3','P5']]);mu=np.array([18.,16.]);c=ns['r']**2;d=.5
print('m,g,mu,c,d',m,g.tolist(),mu.tolist(),c,d,flush=True)
def radial(n,a):
 u,w=roots_laguerre(n);return np.sqrt(u/a),w
def psroot(x):
 l,U=eigh(x);assert l[0]>-1e-12*max(1,l[-1]);return (U*np.sqrt(np.maximum(l,0)))@U.T
class Tube:
 def __init__(self,R,S,L,H,P,spatial=True):
  self.N,self.J=2*L+1,2*H+1;self.q=R*S*S;q=self.q;self.shape=(q,q,self.N,self.J,self.J,self.J,self.J);self.dim=int(np.prod(self.shape));cs=c if spatial else 0.
  a,w=radial(R,m/2+1.5*c);r3,w3=radial(S,mu[0]/2+c+cs/2);r5,w5=radial(S,mu[1]/2+c+cs/2);w*=np.exp(-(g@g/4)*a**4)
  loc=np.array(list(it.product(a,r3,r5)));self.loc=loc;roots=[]
  for wi,arg,kmax in zip([w,w3,w5],[c*np.outer(a,a),c*np.outer(r3,r3),c*np.outer(r5,r5)],[L+4*H,H,H]):
   roots.append(np.array([psroot(np.sqrt(np.outer(wi,wi))*iv(k,arg)) for k in range(kmax+1)]))
  flux=np.array(list(it.product(range(-L,L+1),*[range(-H,H+1)]*4)));n,h,j,k,l=flux.T;q1=n-2*h-2*j;q2=-n-2*k-2*l;assert np.all(q1+q2+2*(h+j+k+l)==0)
  def kron(A,B,C):return np.einsum('fij,fkl,fmn->fikmjln',A,B,C).reshape(-1,q,q)
  self.A=kron(roots[0][abs(q1)],roots[1][abs(h)],roots[2][abs(j)]);self.B=kron(roots[0][abs(q2)],roots[1][abs(k)],roots[2][abs(l)]);self.gc=iv(abs(n),d)/iv(0,d)
  self.n=np.broadcast_to(n.reshape(1,1,*self.shape[2:]),self.shape).ravel();self.terms=[]
  X=c*np.outer(loc[:,0],loc[:,0]);nd=np.subtract.outer(np.arange(self.N),np.arange(self.N));hd=np.subtract.outer(np.arange(self.J),np.arange(self.J));Y=[cs*np.outer(loc[:,s+1],loc[:,s+1]) for s in range(2)];self.X,self.Y=X,Y
  B=[g[s]*loc[:,0]**2*loc[:,s+1] for s in range(2)];self.Bloc=B
  for k,l in it.product(range(-P,P+1),repeat=2):
   if not spatial and (k or l):continue
   shifts=[2*(k+l),k,l,-k,-l];f=iv(k,Y[0])*iv(l,Y[1]);ndiff=nd-shifts[0];M0=iv(ndiff,X[:,:,None,None]);M=[M0]
   for side in (0,1):
    for s in (0,1):
     z=B[s][:,None] if side==0 else B[s][None,:];M.append(np.broadcast_to(iv(hd-shifts[1+2*side+s],z[:,:,None,None]),(q,q,self.J,self.J)))
   self.terms.append((k,l,f.reshape(q,q,1,1,1,1,1),M,ndiff))
 def root(self,v):
  q=self.q;x=v.reshape(q,q,-1).transpose(2,0,1);return ((self.A@x@self.B.transpose(0,2,1))*self.gc[:,None,None]).transpose(1,2,0).reshape(self.shape)
 def mult(self,v,kind='normal'):
  q=self.q;out=np.zeros(self.shape)
  for k,l,f,M,ndiff in self.terms:
   if (kind=='h3' and k==0) or (kind=='h5' and l==0):continue
   x=v
   for i,W in enumerate(M):
    if i==0 and kind=='vertex':W=W*ndiff
    y=np.moveaxis(x,i+2,2);sh=y.shape;x=np.moveaxis((W@y.reshape(q,q,sh[2],-1)).reshape(sh),2,i+2)
   factor=2*k if kind=='h3' else 2*l if kind=='h5' else 1
   out+=factor*f*x
  return out
 def apply(self,v,kind='normal'):return self.root(self.mult(self.root(v),kind)).ravel()
 def odd(self,v):
  x=v.reshape(self.q,self.q,-1);return ((x-x[:,:,::-1])/2).ravel()
 def quadrature(self):
  # Direct coordinate integration of sampled Fourier coefficients, independent of Bessel convolution.
  t=np.arange(13)*2*np.pi/13;A,b,j,k,l=np.meshgrid(*([t]*5),indexing='ij',sparse=True);i0=j0=0
  X=self.X[i0,j0];Y=[z[i0,j0] for z in self.Y];B=self.Bloc
  W=np.exp(X*np.cos(A)+B[0][i0]*np.cos(b)+B[1][i0]*np.cos(j)+B[0][j0]*np.cos(k)+B[1][j0]*np.cos(l)+Y[0]*np.cos(2*A+b-k)+Y[1]*np.cos(2*A+j-l))
  err=0.
  for ix in [(0,0,0,0,0),(1,1,0,0,0),(2,1,0,-1,0),(2,0,1,0,-1),(-1,0,1,1,0)]:
   d0=np.array(ix); direct=np.mean(W*np.cos(sum(i*x for i,x in zip(ix,[A,b,j,k,l]))));val=0.
   for k3,k5,f,M,ndiff in self.terms:
    sh=[2*(k3+k5),k3,k5,-k3,-k5];a=d0-sh;val+=iv(k3,Y[0])*iv(k5,Y[1])*iv(a[0],X)*np.prod([iv(a[ii+1],z) for ii,z in enumerate([B[0][i0],B[1][i0],B[0][j0],B[1][j0]])])
   err=max(err,abs(direct-val))
  return err
 def run(self):
  rng=np.random.default_rng(71);x=rng.normal(size=self.dim);y=rng.normal(size=self.dim);ax=self.apply(x);ay=self.apply(y);sym=abs(x@ay-y@ax)/max(1,abs(x@ay));assert sym<1e-10
  op=LinearOperator((self.dim,self.dim),matvec=self.apply,dtype=float)
  if self.dim<=250:
   A=np.column_stack([op@v for v in np.eye(self.dim)]);es,U=eigh(A);assert es[0]>-1e-11*es[-1];lam=es[-1];p=U[:,-1]
  else:
   es,U=eigsh(op,k=1,which='LA',tol=1e-12,v0=x);lam=es[0];p=U[:,0]
  p-=self.odd(p);p/=np.linalg.norm(p);err=np.linalg.norm(op@p-lam*p)/lam;assert err<1e-9
  def app(z):return self.odd(self.apply(z))/lam
  # Total current derived by commutator with Fourier flux index N.
  np0=self.n*p;v=np0-app(np0);parts=np.array([self.apply(p,k)/lam for k in ['vertex','h3','h5']]);res=np.linalg.norm(parts.sum(axis=0)-v);assert res<1e-10;assert np.max(abs(parts@p))<1e-10
  # Current-current matrix, independent spectral moment check using flux operator.
  C=parts@parts.T;z=v.copy();corr=[]
  for i in range(6):corr.append(float(v@z));z=app(z)
  assert min(corr)>0
  Q=[];z=v/np.linalg.norm(v)
  for i in range(18):
   Q.append(z);w=app(z);A=np.array(Q)
   for _ in range(2):w-=A.T@(A@w)
   norm=np.linalg.norm(w)
   if norm<1e-14:break
   z=w/norm
  A=np.array(Q);B=A@np.column_stack([app(z) for z in A]);ev,U=eigh((B+B.T)/2);wt=U[0]**2;k=np.flatnonzero((ev>0)&(wt>1e-9))[-1];z=A.T@U[:,k];ritz=np.linalg.norm(app(z)-ev[k]*z);spec=float(np.sum(wt*ev**3));assert abs(spec-corr[3]/corr[0])<1e-10
  # Static uniform link twist is exact unitary similarity; paramagnetic
  # susceptibility and diamagnetic curvature cancel in a finite Galerkin space.
  # Kubo sum over odd states = <Np,(1-S/lambda)Np> (ground mean zero).
  diam=2*float(np0@v); # direct double commutator in ground state
  # Evaluate inverse on current Krylov subspace, independent from diam expression.
  para=2*corr[0]*float(np.sum(wt/(1-ev)));assert abs(diam-para)<1e-9
  return dict(lam=float(lam),C=C.tolist(),total_C1=corr[0],late_gap=float(-np.log(corr[-1]/corr[-2])),gap=float(-np.log(ev[k])),residue=float(wt[k]),ritz=float(ritz),ground=float(err),ward=float(res),diamagnetic=diam,paramagnetic=para,quadrature_error=self.quadrature())
if __name__=='__main__':
 for case in [(1,1,1,1,2,True),(2,1,1,1,2,True),(2,2,1,1,1,True),(2,2,1,1,2,True),(3,2,1,1,2,True),(4,2,1,1,2,True),(2,2,2,1,2,True),(2,2,1,1,0,False),(4,2,1,1,0,False)]:
  T=Tube(*case);print('case',case,T.dim,T.run(),flush=True)
