"""Conditional NOV7 matter on native v61 square tube, joint transfer.
Usage: OPENBLAS_NUM_THREADS=1 python joint.py /path/to/original_nov7.py
No frozen rail or measured input in this candidate.
"""
import sys, hashlib, itertools, numpy as np
from pathlib import Path
from scipy.special import roots_laguerre, iv
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, eigsh
from scipy.fft import fftn, ifftn
src=Path(sys.argv[1]).read_text()
assert hashlib.sha1(('blob '+str(len(src.encode()))+'\0').encode()+src.encode()).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
prefix=src.split('# For any 50-component complex vertex scalar')[0]
prefix='\n'.join(l for l in prefix.splitlines() if not l.startswith(('Delta=','eta=')))
ns={};exec(prefix,ns)
E=ns['Eglobal']; V=(E[:,0]+E[:,3])/np.sqrt(2); inds=[]
for name in ns['names']:
 g=ns['geom'][name]; inds+=list(range(g['offset'],g['offset']+g['V']))
D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(inds,inds)];F=ns['C']@ns['Plinear'];r=ns['r']; c=r*r
m=float(V@K@V); g2=np.array([np.linalg.norm(ns[s]@(F@V)**2)**2 for s in ['P3','P5']]); b=float(g2@np.array([.25-.5/18,.25-.5/16]));print('native m,g2,b,c',m,g2,b,c,flush=True)
bottom=np.array([[0,0,0,0],[0,1,0,0],[0,1,1,0],[0,0,1,0]],float);pts=np.vstack([bottom,bottom+[1,.5,.5,.5]])
tris=[]
for i in range(4):
 j=(i+1)%4
 if np.array_equal(abs(pts[j+4]-pts[i]),[1,.5,.5,.5]):tris.extend([(i,j,j+4),(i,j+4,i+4)])
 else:tris.extend([(i,j,i+4),(j,j+4,i+4)])
from collections import Counter
edges=Counter(tuple(sorted((i,j))) for tr in tris for i,j in zip(tr,tr[1:]+tr[:1]))
assert len(tris)==8 and Counter(edges.values())=={1:8,2:8}
assert all(edges[(i,i+4)]==2 for i in range(4))
a=d=.5
class Joint:
 def __init__(self,R,L,G,quartic,temporal):
  self.R,self.L,self.G=R,L,G;self.sz=2*L+1;self.nf=self.sz**4;self.nr=R**4; self.dim=self.nf*self.nr
  ct=c if temporal else 0.; u,w=roots_laguerre(R); rad=np.sqrt(u/(m/2+c+ct));self.rad=rad
  weight=w*np.exp(-quartic*rad**4);arg=ct*np.outer(rad,rad)
  roots=[]
  for k in range(2*L+1):
   B=np.sqrt(np.outer(weight,weight))*iv(k,arg); vals,vec=eigh(B);assert vals[0]>-1e-13
   roots.append((vec*np.sqrt(np.maximum(vals,0)))@vec.T)
  self.flux=np.array(list(itertools.product(range(-L,L+1),repeat=4)))
  self.charges=self.flux-np.roll(self.flux,1,axis=1)
  self.rt=np.array(roots)[abs(self.charges)]
  self.gc=np.prod(iv(abs(self.flux),d)/iv(0,d),axis=1)
  q=np.arange(G)*2*np.pi/G; angles=np.array(np.meshgrid(q,q,q,q,indexing='ij'))
  total=angles.sum(axis=0); self.sin=np.sin(total);self.cos=np.cos(total)
  radcoords=np.array(list(itertools.product(rad,repeat=4)))
  self.W=np.exp(a*self.cos[None,...]+np.einsum('ri,ixyzw->rxyzw',c*radcoords*np.roll(radcoords,-1,axis=1),np.cos(angles)))
  idx=np.arange(-L,L+1)%G; self.idx=np.ix_(idx,idx,idx,idx)
 def root(self,v):
  x=v.reshape(self.nf,self.R,self.R,self.R,self.R);A,B,C,D=self.rt.transpose(1,0,2,3)
  y=np.einsum('fai,fijkl->fajkl',A,x,optimize=True)
  y=np.einsum('fbj,fajkl->fabkl',B,y,optimize=True)
  y=np.einsum('fck,fabkl->fabcl',C,y,optimize=True)
  y=np.einsum('fdl,fabcl->fabcd',D,y,optimize=True)
  return (y.reshape(self.nf,self.nr)*self.gc[:,None]).ravel()
 def mult(self,v,O=1):
  z=np.zeros((self.nr,self.G,self.G,self.G,self.G),complex)
  z[(slice(None),)+self.idx]=v.reshape(self.nf,self.nr).T.reshape((self.nr,)+(self.sz,)*4)
  zz=fftn(ifftn(z,axes=(1,2,3,4))*self.W*O,axes=(1,2,3,4))
  return zz[(slice(None),)+self.idx].reshape(self.nr,self.nf).T.ravel()
 def apply(self,v,O=1):return self.root(self.mult(self.root(v),O))
 def run(self):
  rng=np.random.default_rng(42); x=rng.normal(size=self.dim);y=rng.normal(size=self.dim)
  ax=self.apply(x);ay=self.apply(y);assert np.linalg.norm(ax.imag)<1e-11*max(1,np.linalg.norm(ax));assert abs(x@ay-y@ax)<1e-10*max(1,abs(x@ay))
  op=LinearOperator((self.dim,self.dim),matvec=lambda v:self.apply(v).real,dtype=float)
  if self.dim<=100:
   full=np.column_stack([op@v for v in np.eye(self.dim)]); vals,vec=eigh(full);vals=vals[::-1];vec=vec[:,::-1];assert vals[-1]>-1e-12*vals[0]
  else:
   vals,vec=eigsh(op,k=10,which='LA',tol=2e-11,v0=x); vals=vals[::-1];vec=vec[:,::-1]
  lam=vals[0];p=vec[:,0];assert np.linalg.norm(op@p-lam*p)<1e-9*lam
  # Inversion exact: odd current is imaginary and reverses the four flux indices.
  p=(p.reshape(self.nf,self.nr)+p.reshape(self.nf,self.nr)[::-1]).ravel()/2;p/=np.linalg.norm(p)
  raw=self.apply(p,self.sin)/lam; assert abs(np.vdot(p,raw))<1e-10
  def odd(x):
   v=x.reshape(self.nf,self.nr);return ((v-v[::-1])/2).ravel()
  current=odd(raw.imag);assert np.linalg.norm(raw.real)<1e-10
  def app(v):return odd(self.apply(v).real)/lam
  z=current.copy();corr=[]
  for k in range(7):
   corr.append(float(current@z));z=app(z)
  assert min(corr)>0
  gaps=-np.log(np.array(corr[1:])/corr[:-1]);
  # Current-seeded, fully reorthogonalized Krylov projection, independent of power ratio.
  Q=[];v=current/np.linalg.norm(current)
  for i in range(20):
   Q.append(v); w=app(v); M=np.array(Q)
   for _ in range(2):w-=M.T@(M@w)
   norm=np.linalg.norm(w)
   if norm<1e-15:break
   v=w/norm
  M=np.array(Q);H=M@np.column_stack([app(v) for v in M]);ev,ec=eigh((H+H.T)/2)
  weights=ec[0]**2; ids=np.flatnonzero((weights>1e-8)&(ev>0)); k=ids[-1];spec=-np.log(ev[k]); residual=np.linalg.norm(app(M.T@ec[:,k])-ev[k]*(M.T@ec[:,k]))
  assert np.all(self.charges.sum(axis=1)==0)
  return [float(lam),float(np.vdot(p,self.apply(p,self.cos)/lam).real),float(corr[0]),float(gaps[-1]),float(spec),float(weights[k]),float(gaps[0]),float(residual)]
if __name__=='__main__':
 print('columns lambda0 (radial convention), Wilson mean, C1, late pole, current-Krylov pole, residue fraction, first ratio gap, eigen-residual',flush=True)
 for qt,tem in [(b,False),(0.,True),(b,True)]:
  for R,L,G in [(1,1,10),(2,1,10),(3,1,10),(3,1,12),(4,1,10)]:
   j=Joint(R,L,G,qt,tem);res=j.run();print('case',qt,tem,'RLG',R,L,G,'dim',j.dim,'out',repr(res),flush=True)
