"""Two-site triangular tube with two propagating NOV7 bright histories."""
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
pts=np.array([[0,0,0,0],[0,1,0,0],[1,.5,.5,.5],[1,1.5,.5,.5]])
for tr in [(0,1,2),(1,2,3)]:
 for i,j in it.combinations(tr,2):
  u=abs(pts[i]-pts[j]);assert (u[0]==0 and u[1:].sum()==1) or np.array_equal(u,[1,.5,.5,.5])
def radial(n,a):
 u,w=roots_laguerre(n);return np.sqrt(u/a),w
def psroot(x):
 l,U=eigh(x);assert l[0]>-1e-12*max(1,l[-1]);return (U*np.sqrt(np.maximum(l,0)))@U.T
class Tube:
 def __init__(self,R,S,L,H,hist=True,ann=False):
  self.N,self.J=2*L+1,2*H+1;self.q=R*S*S;q=self.q;self.shape=(q,q,self.N,self.J,self.J,self.J,self.J);self.dim=int(np.prod(self.shape));ct=c if hist else 0.
  rad,w=radial(R,m/2+1.5*c);r3,w3=radial(S,mu[0]/2+ct);r5,w5=radial(S,mu[1]/2+ct)
  b=float(g@g/4-(g*g/(2*mu)).sum()) if ann else float(g@g/4);w=w*np.exp(-b*rad**4);gg=np.zeros(2) if ann else g
  local=np.array(list(it.product(rad,r3,r5)));self.local=local;roots=[]
  for wi,arg,kmax in zip([w,w3,w5],[c*np.outer(rad,rad),ct*np.outer(r3,r3),ct*np.outer(r5,r5)],[L+4*H,H,H]):
   roots.append(np.array([psroot(np.sqrt(np.outer(wi,wi))*iv(k,arg)) for k in range(kmax+1)]))
  flux=np.array(list(it.product(range(-L,L+1),*[range(-H,H+1)]*4)));n,h,j,k,l=flux.T;q1=n-2*h-2*j;q2=-n-2*k-2*l;assert np.all(q1+q2+2*(h+j+k+l)==0)
  def kron(A,B,C):return np.einsum('fij,fkl,fmn->fikmjln',A,B,C).reshape(-1,q,q)
  self.A=kron(roots[0][abs(q1)],roots[1][abs(h)],roots[2][abs(j)]);self.B=kron(roots[0][abs(q2)],roots[1][abs(k)],roots[2][abs(l)]);self.gc=iv(abs(n),d)/iv(0,d)
  a=local[:,0];X=c*np.outer(a,a);diff=np.subtract.outer(np.arange(self.N),np.arange(self.N));X=X[:,:,None,None];self.W=[iv(diff,X)];self.Wcur=X*(iv(diff-1,X)-iv(diff+1,X))/2;self.Wcos=(iv(diff-1,X)+iv(diff+1,X))/2
  diff=np.subtract.outer(np.arange(self.J),np.arange(self.J))
  for side in (0,1):
   for s in (0,1):
    z=gg[s]*a*a*local[:,s+1];z=z[:,None] if side==0 else z[None,:];self.W.append(np.broadcast_to(iv(diff,z[:,:,None,None]),(q,q,self.J,self.J)))
 def root(self,v):
  q=self.q;x=v.reshape(q,q,-1).transpose(2,0,1);return ((self.A@x@self.B.transpose(0,2,1))*self.gc[:,None,None]).transpose(1,2,0).reshape(self.shape)
 def mult(self,v,kind):
  q=self.q;x=v
  for i,W in enumerate(self.W):
   if i==0:W={'current':self.Wcur,'cos':self.Wcos}.get(kind,W)
   y=np.moveaxis(x,i+2,2);sh=y.shape;x=np.moveaxis((W@y.reshape(q,q,sh[2],-1)).reshape(sh),2,i+2)
  if kind in ('p3','p5'):
   u=self.local[:,1 if kind=='p3' else 2]**2;x=x*((u[:,None]+u[None,:])/2).reshape(q,q,1,1,1,1,1)
  return x
 def apply(self,v,kind='normal'):return self.root(self.mult(self.root(v),kind)).ravel()
 def odd(self,v):
  x=v.reshape(self.q,self.q,-1);return ((x-x[:,:,::-1])/2).ravel()
 def run(self):
  rng=np.random.default_rng(71);x=rng.normal(size=self.dim);y=rng.normal(size=self.dim);ax=self.apply(x);ay=self.apply(y);assert abs(x@ay-y@ax)<1e-10*max(1,abs(x@ay));op=LinearOperator((self.dim,self.dim),matvec=self.apply,dtype=float)
  if self.dim<=250:
   A=np.column_stack([op@v for v in np.eye(self.dim)]);es,U=eigh(A);assert es[0]>-1e-11*es[-1];lam=es[-1];p=U[:,-1]
  else:
   es,U=eigsh(op,k=1,which='LA',tol=1e-12,v0=x);lam=es[0];p=U[:,0]
  p-=self.odd(p);p/=np.linalg.norm(p);err=np.linalg.norm(op@p-lam*p)/lam;assert err<1e-9;raw=self.apply(p,'current')/lam;assert abs(p@raw)<1e-10;v=self.odd(raw);assert np.linalg.norm(v-raw)<1e-10
  def app(z):return self.odd(self.apply(z))/lam
  z=v.copy();C=[]
  for i in range(8):C.append(float(v@z));z=app(z)
  assert min(C)>0;Q=[];z=v/np.linalg.norm(v)
  for i in range(16):
   Q.append(z);w=app(z);A=np.array(Q)
   for _ in range(2):w-=A.T@(A@w)
   norm=np.linalg.norm(w)
   if norm<1e-14:break
   z=w/norm
  A=np.array(Q);B=A@np.column_stack([app(z) for z in A]);ev,U=eigh((B+B.T)/2);wt=U[0]**2;k=np.flatnonzero((ev>0)&(wt>1e-9))[-1];z=A.T@U[:,k];res=np.linalg.norm(app(z)-ev[k]*z)
  return [float(lam),float(p@self.apply(p,'cos')/lam),float(p@self.apply(p,'p3')/lam),float(p@self.apply(p,'p5')/lam),C[0],float(-np.log(C[-1]/C[-2])),float(-np.log(ev[k])),float(wt[k]),float(res),float(err)]
if __name__=='__main__':
 print('columns lambda,cosA,mean |y3|^2,mean |y5|^2,C1,late gap,Krylov gap,residue,ritz residual,ground residual',flush=True)
 for R,S,L,H,hist,ann in [(1,1,1,1,True,False),(2,1,1,1,True,False),(2,2,1,1,True,False),(3,2,1,1,True,False),(4,2,1,1,True,False),(3,3,1,1,True,False),(3,2,2,1,True,False),(2,2,1,2,True,False),(2,2,1,0,False,False),(3,3,1,0,False,False),(4,4,1,0,False,False),(3,1,1,0,False,True),(4,1,1,0,False,True)]:
  T=Tube(R,S,L,H,hist,ann);print('case',R,S,L,H,hist,ann,T.dim,T.run(),flush=True)
