"""Two-vertex charge-one/charge-two Gauss-projected transfer; conditional truncation."""
import sys, hashlib, numpy as np
from pathlib import Path
from scipy.special import roots_laguerre, iv
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh, LinearOperator, cg
from scipy.fft import fftn, ifftn
src=Path(sys.argv[1]).read_text(); sha=hashlib.sha1(('blob '+str(len(src.encode()))+'\0').encode()+src.encode()).hexdigest();assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in src.split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
E=ns['Eglobal']; v=(E[:,0]+E[:,3])/np.sqrt(2); inds=[]
for name in ns['names']:
 g=ns['geom'][name];inds+=list(range(g['offset'],g['offset']+g['V']))
D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(inds,inds)]; F=ns['C']@ns['Plinear'];c=ns['r']**2;m=float(v@K@v); g2=np.array([np.linalg.norm(ns[s]@(F@v)**2)**2 for s in ['P3','P5']]);b=g2.sum()/4
print('m,c,g2,b',m,c,g2,b,flush=True)
# Keep one aligned bright history ray. Its orthogonal complement is omitted, not annealed.
class Model:
 def __init__(self,R,L,G,mu,g,cth):
  self.R=R; self.L=L;self.G=G; self.s=2*L+1; self.nf=self.s**3;self.nr=R**4;self.dim=self.nf*self.nr
  u,w=roots_laguerre(R); a=np.sqrt(u/(m/2+c/2+c));h=np.sqrt(u/(mu/2+cth)); self.a=a;self.h=h
  def roots(rad,ct,kmax):
   out=[]
   for k in range(kmax+1):
    B=np.sqrt(w[:,None]*w[None,:])*iv(k,ct*rad[:,None]*rad[None,:]); e,V=eigh(B);assert e.min()>-1e-13;out.append((V*np.sqrt(np.maximum(e,0)))@V.T)
   return np.array(out)
  fl=np.array(np.meshgrid(*([np.arange(-L,L+1)]*3),indexing='ij')).reshape(3,-1).T;n,h1,h2=fl.T;m1=n-2*h1;m2=-n-2*h2
  assert np.all(m1+m2+2*h1+2*h2==0)
  A=roots(a,c,3*L);H=roots(h,cth,L);self.rt=(A[abs(m1)],A[abs(m2)],H[abs(h1)],H[abs(h2)]);self.gc=iv(abs(n),.5)/iv(0,.5)
  rr=np.array(np.meshgrid(a,a,h,h,indexing='ij')).reshape(4,-1).T;R1,R2,H1,H2=rr.T
  q=np.arange(G)*2*np.pi/G;aa,p1,p2=np.meshgrid(q,q,q,indexing='ij');ex=lambda x:x[:,None,None,None]
  self.W=np.exp(ex(c*R1*R2)*np.cos(aa)+g*(ex(R1**2*H1)*np.cos(p1)+ex(R2**2*H2)*np.cos(p2))-ex(b*(R1**4+R2**4)))
  self.seagull=ex(c*R1*R2)*np.cos(aa)
  self.O=[ex(c*R1*R2)*np.sin(aa),g*(ex(R1**2*H1)*np.sin(p1)-ex(R2**2*H2)*np.sin(p2)),ex(H1**2+H2**2)]
  ix=np.arange(-L,L+1)%G;self.idx=np.ix_(ix,ix,ix)
 def root(self,v):
  R=self.R;x=v.reshape(self.nf,R,R,R,R);A,B,C,D=self.rt
  x=np.einsum('fai,fijkl->fajkl',A,x,optimize=True);x=np.einsum('fbj,fajkl->fabkl',B,x,optimize=True);x=np.einsum('fck,fabkl->fabcl',C,x,optimize=True);x=np.einsum('fdl,fabcl->fabcd',D,x,optimize=True)
  return (x.reshape(self.nf,self.nr)*self.gc[:,None]).ravel()
 def apply(self,v,O=1):
  z=np.zeros((self.nr,self.G,self.G,self.G),complex);z[(slice(None),)+self.idx]=self.root(v).reshape(self.nf,self.nr).T.reshape((self.nr,)+(self.s,)*3)
  zz=fftn(ifftn(z,axes=(1,2,3))*self.W*O,axes=(1,2,3));return self.root(zz[(slice(None),)+self.idx].reshape(self.nr,self.nf).T.ravel())
 def parity(self,v,sign):
  x=v.reshape(self.nf,self.nr);return ((x+sign*x[::-1])/2).ravel()
 def run(self):
  op=LinearOperator((self.dim,self.dim),matvec=lambda x:self.apply(x).real,dtype=float); rng=np.random.default_rng(13);x=rng.normal(size=self.dim);y=rng.normal(size=self.dim);assert abs(x@(op@y)-y@(op@x))<1e-10*max(1,abs(x@(op@y)))
  if self.dim<=125:
   full=np.column_stack([op@e for e in np.eye(self.dim)]);ev,V=eigh(full);assert ev.min()>-1e-12*ev.max();lam=ev[-1];p=V[:,-1]
  else:
   ev,V=eigsh(op,k=2,which='LA',v0=x,tol=1e-11);lam=ev[-1];p=V[:,-1]
  p=self.parity(p,1);p/=np.linalg.norm(p);res=np.linalg.norm(op@p-lam*p)/lam;assert res<1e-8
  obs=[]
  for O in self.O[:2]:
   raw=self.apply(p,O)/lam;assert np.linalg.norm(raw.real)<1e-10;obs.append(self.parity(raw.imag,-1))
  def T(x):return self.parity(op@x,-1)/lam
  u=obs[0]; norm=u@u;z=u.copy();corr=[];cross=[]
  for _ in range(7):corr.append(float(u@z));cross.append(float(obs[1]@z));z=T(z)
  assert min(corr)>0
  Q=[];x=u/np.sqrt(norm)
  for _ in range(18):
   Q.append(x);y=T(x);M=np.array(Q)
   for _ in range(2):y-=M.T@(M@y)
   if np.linalg.norm(y)<1e-14:break
   x=y/np.linalg.norm(y)
  M=np.array(Q);H=M@np.column_stack([T(x) for x in M]);ev,V=eigh((H+H.T)/2);weights=V[0]**2;sel=np.where((weights>1e-8)&(ev>0))[0][-1];pole=-np.log(ev[sel]);pr=np.linalg.norm(T(M.T@V[:,sel])-ev[sel]*(M.T@V[:,sel]));sus=float(2*norm*np.sum(weights/(1-ev))) # k>=1, both directions, not equal time
  hmean=float(np.vdot(p,self.apply(p,self.O[2])/lam).real)
  equal=float(np.vdot(p,self.apply(p,self.O[0]**2)/lam).real);dia=float(np.vdot(p,self.apply(p,self.seagull)/lam).real)
  cross_equal=float(np.vdot(p,self.apply(p,self.O[0]*self.O[1])/lam).real)
  cross_sum=float(2*np.sqrt(norm)*((obs[1]@M.T)@V)@(V[0]/(1-ev)))
  ward=equal+sus-dia;cross_ward=cross_equal+cross_sum
  assert abs(ward)<2e-6 and abs(cross_ward)<2e-6
  # Dynamic response after the exact zero-frequency Ward subtraction.
  mat=LinearOperator((self.dim,self.dim),matvec=lambda x:x-T(x),dtype=float)
  kap=np.zeros((2,2)); mx=0.
  for j,v in enumerate(obs):
   if np.linalg.norm(v)==0:continue
   x=v
   sols=[]
   for k in range(3):
    y,info=cg(mat,x,rtol=1e-12,atol=0);assert info==0
    mx=max(mx,np.linalg.norm(mat@y-x)/np.linalg.norm(x));sols.append(y);x=y
   kap[:,j]=np.array(obs)@(2*sols[2]-sols[1])
  spec_k=float(norm*np.sum(weights*(1+ev)/(1-ev)**3))
  assert abs(kap[0,0]-spec_k)<1e-11 and np.max(abs(kap-kap.T))<1e-11
  assert np.linalg.eigvalsh(kap).min()>-1e-12
  return dict(lambda0=lam,res=res,pole=pole,pole_res=pr,late=-np.log(corr[-1]/corr[-2]),C1=norm,cross1=cross[0],cross2=cross[1],positive_time_sus=sus,hmean=hmean,weight=weights[sel],ward=ward,cross_ward=cross_ward,diamagnetic=dia,equal_current=equal,cross_equal=cross_equal,cross_sum=cross_sum,kappa=kap.tolist(),kappa_res=mx)
if __name__=='__main__':
 for name,mu,g,ct in [('P3',18,np.sqrt(g2[0]),c),('P5',16,np.sqrt(g2[1]),c),('P3_static',18,np.sqrt(g2[0]),0),('P3_decoupled',18,0,c)]:
  for R,L,G in [(1,1,10),(1,2,12),(2,1,10),(3,1,10),(2,2,12),(3,2,12)]:
   a=Model(R,L,G,mu,g,ct);print(name,R,L,G,a.dim,a.run(),flush=True)
