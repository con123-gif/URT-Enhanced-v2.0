import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
p=Path(sys.argv[1]);raw=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
g={};exec('\n'.join(l for l in raw.decode().split('def hidden_source')[0].splitlines() if not l.startswith(('Delta=','eta='))),g)
N=g['N'];r=g['r'];K=g['Cbridge'].copy();idx=[]
for a in g['geom'].values():
 o,V,E,F=[a[k] for k in ('offset','V','E','F')];b1,b2=a['b1'],a['b2'];idx.extend(range(o,o+V));K[o:o+V,o:o+V]+=b1@b1.T;K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T;K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
# Original geom_energy contains no b1.T@b1 on edges. Check against direct quadratic form.
rng=np.random.default_rng(5);z=rng.normal(size=190)+1j*rng.normal(size=190);direct=np.vdot(z,g['Cbridge']@z).real
for a in g['geom'].values():
 o,V,E,F=[a[k] for k in ('offset','V','E','F')];direct+=sum(np.linalg.norm(x)**2 for x in (a['b1'].T@z[o:o+V],a['b2'].T@z[o+V:o+V+E],a['b2']@z[o+V+E:o+V+E+F]))
assert abs(direct-np.vdot(z,K@z).real)<1e-9
E=np.zeros((190,8));E[idx]=g['Eglobal'];w,U=eigh(K);cols=[];ms=[];dark=[]
for l in np.unique(np.round(w,9)):
 B=U[:,abs(w-l)<1e-8];u,s,_=np.linalg.svd(B.T@E,full_matrices=False);k=(s>1e-9).sum();cols.extend((B@u[:,:k]).T);ms.extend([l]*k);dark.extend([l]*(B.shape[1]-k))
A=np.array(cols).T;m=np.array(ms);R=g['C']@g['Plinear']@A[idx];assert np.linalg.norm(K@A-A*m)<2e-8 and np.linalg.norm(E-A@(A.T@E))<1e-10
V=[eigh(g['P'+str(s)])[1][:,-4:] for s in (3,5)];hd=list(np.round(eigh(g['Hbits'],eigvals_only=True),9));[hd.remove(s) for s in [18.]*4+[16.]*4];assert len(dark)+len(m)==190 and len(hd)==56
print('source',sha,'active',len(m),'dark nulls',sum(abs(np.array(dark))<1e-8),sum(abs(np.array(hd))<1e-8),'active residual',np.linalg.norm(K@A-A*m),flush=True)
# Exact Gaussian slab chain with boundary wavefunction exp(-a*x*x/2), per real component.
# P has nodes 0..L, no source at boundary nodes. Integrate all coordinates with P^-1.
def kernel(lam,q,path,d,a):
 L=len(path);freq=np.sqrt(np.maximum(np.asarray(lam)[:,None,None]+4*r*r*np.sin((2*np.pi*np.arange(N)[None,:,None]-q*path[None,None,:])/(2*N))**2,0));t=d*freq
 aa=np.divide(freq,np.tanh(t),out=np.full_like(freq,1/d),where=freq>1e-8);bb=np.divide(freq,np.sinh(t),out=np.full_like(freq,1/d),where=freq>1e-8)
 P=np.zeros((*freq.shape[:2],L+1,L+1));ii=np.arange(L);P[:,:,ii,ii]+=aa;P[:,:,ii+1,ii+1]+=aa;P[:,:,ii,ii+1]=-bb;P[:,:,ii+1,ii]=-bb;P[:,:,0,0]+=a;P[:,:,-1,-1]+=a
 C=np.linalg.inv(P);logz=np.log(2*a)+np.log(bb).sum(axis=-1)-np.linalg.slogdet(P)[1]
 return C[:,:,1:-1,1:-1],logz,P

def spec(lam,q,path,d,a):
 x,c=np.unique(np.round(lam,9),return_counts=True);_,l,_=kernel(x,q,path,d,a);return np.sum(l*c[:,None])

def model(path,d,a):
 C,l,P=kernel(m,1,path,d,a);Y,ly,Py=kernel([18.,16.],2,path,d,a);assert d*np.max(np.linalg.eigvalsh(Y))<.5
 # Orthogonal time-slice marginals preserve all 28 cyclic coordinates; no source discarded.
 ch=np.linalg.cholesky(C);logz=l.sum()+4*ly.sum()+spec(dark,1,path,d,a)+spec(hd,2,path,d,a)
 return ch,Y,logz

def sample(path,d,a,seed,nsteps,cubic=True):
 ch,Y,lz=model(path,d,a);J=len(path)-1;rng=np.random.default_rng(seed);shape=(len(m),N,J);xi=rng.normal(size=shape)+1j*rng.normal(size=shape)
 def evaluate(x):
  z=np.einsum('mkij,mkj->mki',ch,x,optimize=True);f=np.einsum('fm,mkj->fkj',R,z,optimize=True);f=np.fft.ifft(f,axis=1,norm='ortho')**2
  h=np.stack([np.fft.fft(np.einsum('fa,fkj->akj',v,f,optimize=True),axis=1,norm='ortho') for v in V]);mu=d*np.einsum('skij,sakj->saki',Y,h,optimize=True)
  power=np.sum(abs(h)**2,axis=(1,2,3));cross=np.sum((h.conj()*mu).real,axis=(1,2,3));logw=-d*.25*power.sum()+(.5*d*cross.sum() if cubic else 0)
  assert logw<=1e-9
  return logw,np.sum(abs(mu[:,:,:,J//2])**2,axis=(1,2)) if cubic else np.zeros(2),power
 cur=evaluate(xi);accepted=0;rows=[];eps=.25
 for i in range(nsteps+500):
  xx=np.sqrt(1-eps**2)*xi+eps*(rng.normal(size=shape)+1j*rng.normal(size=shape));proposal=evaluate(xx)
  if np.log(rng.random())<proposal[0]-cur[0]:xi=xx;cur=proposal;accepted+=1
  if i>=500:rows.append(np.r_[cur[0],cur[1],cur[2]])
 rows=np.array(rows);base=8*np.sum(Y[:,:,J//2,J//2],axis=1);means=rows.mean(axis=0);blocks=rows.reshape(10,-1,5).mean(axis=1);fra=blocks[:,2]/np.maximum(blocks[:,1]+blocks[:,2],1e-300);print('path',np.round(path,4),'d,a,seed,cubic',d,a,seed,cubic,'logZ0',lz,'accept',accepted/(nsteps+500),'source',means[1:3],'source_fraction',means[2]/max(means[1]+means[2],1e-300),'block_SE',fra.std(ddof=1)/np.sqrt(10),'raw_fraction',(base[1]+means[2])/(base.sum()+means[1:3].sum()),'base',base,flush=True)
 return rows
# exact simultaneous winding relabel check for nonconstant slab sequence
path=np.array([.1,.8,1.1,.4]);ch,Y,lz=model(path,.25,1);cc,YY,ll=model(path+2*np.pi,.25,1);assert abs(lz-ll)<1e-8 and np.max(abs(np.roll(ch,1,axis=1)-cc))<1e-9 and np.max(abs(np.roll(Y,2,axis=1)-YY))<1e-9
print('simultaneous winding seam verified',flush=True)
for L,d,a,seed,phi,cubic in [(4,.25,1,11,0,True),(4,.25,1,22,0,True),(8,.125,1,11,0,True),(8,.25,1,11,0,True),(4,.25,2,11,0,True),(4,.25,1,11,np.pi,True),(4,.25,1,11,0,False)]:sample(np.full(L,phi),d,a,seed,2000,cubic)
sample(np.linspace(0,2*np.pi,4,endpoint=False)+np.pi/4,.25,1,11,2000)
print('ALL PROGRAMMED ASSERTIONS PASSED',flush=True)
