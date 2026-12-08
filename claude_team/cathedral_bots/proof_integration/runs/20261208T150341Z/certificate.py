"""Native NOV7 transfer and conditional interacting Euclidean state.
Run OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/native_nov7.py.
No target rail, measured values, or fitted physical coefficients.
"""
import sys, subprocess, numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp
from pathlib import Path
source=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(source)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=source.read_text().split('def hidden_source')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')))
d={};exec(s,d)
N,r=d['N'],d['r']; geom=d['geom']; K=d['Cbridge'].copy(); E=d['Eglobal']; F=d['C']@d['Iico']; P=[d['P3'],d['P5']]; H=d['Hbits']; Uh=d['Uh']; idx=[]
for name in d['names']:
 g=geom[name]; o,v,e,f=[g[k] for k in ('offset','V','E','F')]; b1,b2=g['b1'],g['b2']; idx.extend(range(o,o+v)); K[o:o+v,o:o+v]+=b1@b1.T; K[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T; K[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
kv=K[np.ix_(idx,idx)]; ev,U=eigh(kv); pos=ev>1e-9; assert np.linalg.norm(U[:,~pos].T@E)<1e-11; ev=ev[pos]; W=U[:,pos].T@E
allk=eigh(K,eigvals_only=True); hk=eigh(H,eigvals_only=True); kp=allk[allk>1e-9]; hp=hk[hk>1e-9]; assert (len(kp),len(hp))==(143,62)
assert np.linalg.norm(Uh.T@Uh-d['Ph'])<1e-11
# Mehler kernel: normalized oscillator transfer eigenvalues exp(-n epsilon).
for lam in [ev.min(),ev.max(),16,18]:
 eps=np.arccosh(1+lam/(2*r*r)); width=r*r*np.sinh(eps); assert abs(width**2-lam*(lam+4*r*r)/4)<1e-10
 print('transfer pole lambda, gap, width',lam,eps,width)
print('positive complex carriers, flat',len(kp),len(hp),190-len(kp),64-len(hp))
m=2*np.pi*np.arange(N)/N
# Unitary FFT in clock index. At nonzero phase, covariance remains Hermitian.
def fft(x):return np.fft.fft(x,axis=0,norm='ortho')
def ifft(x):return np.fft.ifft(x,axis=0,norm='ortho')
def setup(phi):
 l1=2*r*r*(1-np.cos(m-phi/N)); l2=2*r*r*(1-np.cos(m-2*phi/N)); cov=np.einsum('ia,ki,ib->kab',W,1/(ev[None,:]+l1[:,None]),W); vals,u=np.linalg.eigh(cov); root=(u*np.sqrt(vals)[:,None,:])@u.transpose(0,2,1); inv=(u/vals[:,None,:])@u.transpose(0,2,1); A=1/(np.array([18,16])[:,None]+l2); B=.25-.5*A
 ld=np.log(vals).sum(); free=-np.log(kp[None,:]+l1[:,None]).sum()-np.log(hp[None,:]+l2[:,None]).sum()
 return root,inv,A,B,ld,free
base=setup(0); root,inv,A,B,ld,free=base

def apply(mat,x):return ifft(np.einsum('kab,kb->ka',mat,fft(x)))
def nonlin(w,B):
 f=w@F.T; hs=np.stack([(f*f)@p for p in P]); hf=np.fft.fft(hs,axis=1,norm='ortho'); bh=np.fft.ifft(B[:,:,None]*hf,axis=1,norm='ortho'); v=np.vdot(hs,bh).real; grad=4*(f.conj()*bh.sum(axis=0))@F
 return v,grad,hf

def potential(x):
 w=apply(root,x); v,g,h=nonlin(w,B);return .5*np.vdot(x,x).real+v,x+apply(root,g),w,h
rng=np.random.default_rng(20261208); x=rng.normal(size=(N,8))+1j*rng.normal(size=(N,8)); a,g,*_=potential(x); direction=rng.normal(size=x.shape)+1j*rng.normal(size=x.shape); direction/=np.linalg.norm(direction); fd=(potential(x+1e-5*direction)[0]-potential(x-1e-5*direction)[0])/2e-5; assert abs(fd-np.vdot(g,direction).real)<1e-6; print('gradient residual',abs(fd-np.vdot(g,direction).real))
# exact conditional Gaussian covariance of y (real component convention).
noise=8*A.sum(axis=1) # quartet x 2 real components
# small holonomy controls, free spectator factor deliberately excluded here.
phis=[.1,.2,.4,np.pi/2]; controls=[(setup(p),setup(-p)) for p in phis]
def obs(x):
 _,_,w,h=potential(x); coherent=np.sum(abs(h*A[:,:,None])**2,axis=(1,2)); source=np.sum(abs(h)**2,axis=(1,2)); v0=nonlin(w,B)[0]; wfft=fft(w); quad0=.5*np.vdot(w,apply(inv,w)).real; logs=[]
 for pair in controls:
  tmp=[]
  for _,iv,aa,bb,ld1,free1 in pair:
   v1=nonlin(w,bb)[0]; q1=.5*np.vdot(w,apply(iv,w)).real; tmp.append(-(v1-v0+q1-quad0)+free1-free-(ld1-ld))
  logs.append(np.logaddexp(*tmp)-np.log(2))
 return np.r_[source,coherent,logs]
# two independent HMC chains with fixed trajectory lengths, no target-dependent tuning.
def chain(seed,step,nsteps,count=8600):
 rng=np.random.default_rng(seed); x=np.zeros((N,8),complex); u,g,*_=potential(x); rows=[]; acc=0
 for k in range(count):
  p=rng.normal(size=x.shape)+1j*rng.normal(size=x.shape); p0=p.copy(); xx=x.copy(); gg=g.copy(); p-=step*gg/2
  for i in range(nsteps):
   xx+=step*p; uu,gg,*_=potential(xx); p-=step*gg*(.5 if i==nsteps-1 else 1)
  delta=uu-u+.5*(np.vdot(p,p).real-np.vdot(p0,p0).real)
  if np.log(rng.random()) < -delta: x,u,g=xx,uu,gg;acc+=1
  if k>=1600 and k%2==0:rows.append(obs(x))
 print('HMC seed acceptance samples',seed,acc/count,len(rows));assert acc/count>.6
 return np.asarray(rows)
results=[chain(12345,.075,9),chain(67890,.05,13)]
for i,R in enumerate(results):
 means=R.mean(axis=0); blocks=np.array_split(R,10); bm=np.array([b.mean(axis=0) for b in blocks]); se=bm.std(axis=0,ddof=1)/np.sqrt(len(bm)); coh=means[2:4]; print('chain',i,'source',means[:2],'coherent',coh,'block_SE',se[:4]); print('history noise',noise,'coherent P5 fraction',coh[1]/coh.sum(),'total P5 fraction',(noise[1]+coh[1])/sum(noise+coh))
 for j,phi in enumerate(phis):
  q=R[:,4+j]; f=-(logsumexp(q)-np.log(len(q))); bf=np.array([-(logsumexp(b[:,4+j])-np.log(len(b))) for b in blocks]); err=bf.std(ddof=1)/np.sqrt(len(bf)); ess=np.exp(2*logsumexp(q)-logsumexp(2*q)); print('phi, free energy change, block_SE, importance_ESS',phi,f,err,ess)
assert np.all(np.isfinite(np.concatenate(results)))
# Test exact free determinant twist formula in native positive carrier.
for phi, pair in zip(phis,controls):
 direct=pair[0][-1]-free; ex=0.
 for q,lams in [(1,kp),(2,hp)]:
  t=np.exp(-N*np.arccosh(1+lams/(2*r*r)));ex-=np.log1p(2*t*(1-np.cos(q*phi))/(1-t)**2).sum()
 assert abs(ex-direct)<1e-10
 print('free positive twist phi, log ratio',phi,ex)
# Full transfer free flat heat kernel evolves a normalized neutral Gaussian wave packet.
# Hflat = p^2/(2 r^2) in a real coordinate, wavepacket density variance sigma^2 + t^2/(4 sigma^2 r^4).
for t in [0,1,4,16]:
 sigma=1.; v=sigma**2+t*t/(4*sigma**2*r**4); print('flat wavepacket time, real-coordinate variance',t,v)
# Independent route: external-time canonical matter oscillator adiabatic inertia.
# Each complex flat spectator has instantaneous frequency 2r |sin((2pi m-q Phi)/(2N))|.
# The response is exact for these decoupled spectators; no claim of external-time selection.
for phi in [.2,.4,.8,1.6,2.4]:
 totalI=0;totalV=0; gap=np.inf
 for q,n in [(1,47),(2,2)]:
  a=(m-q*phi/N)/2; om=2*r*abs(np.sin(a)); dop=-q*r/N*np.cos(a)*np.sign(np.sin(a)); I=n*np.sum(dop*dop/(4*om**3)); totalI+=I;totalV+=n*om.sum();gap=min(gap,om.min())
  # numerical derivative of omega for all modes
  h=1e-6; df=(2*r*abs(np.sin((m-q*(phi+h)/N)/2))-2*r*abs(np.sin((m-q*(phi-h)/N)/2)))/(2*h);assert np.max(abs(df-dop))<1e-9
 print('spectator induced inertia, phi,gap,I,V',phi,gap,totalI,totalV)
# Validate exact low-frequency oscillator kernel and induced metric coefficient.
for omega,domega in [(1.2,.3),(.2,.1),(3.,.7)]:
 I=domega**2/(4*omega**3); g=2*omega*domega; # complex: determinant log of -d_t^2+omega^2
 # bubble B(nu)=1/(omega*(nu^2+4omega^2)); Hessian -g^2 B, subtract static.
 for nu in [.01*omega,.02*omega]:
  finite=g*g/(4*omega**3*(nu*nu+4*omega*omega)); assert abs(finite/I-1)<.00011
print('PASS')
