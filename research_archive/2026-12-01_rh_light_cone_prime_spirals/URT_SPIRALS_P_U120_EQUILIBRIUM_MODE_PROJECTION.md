# P-U120 — equilibrium-based unstable mode projection
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite simulation); P1/G1 OPEN. Manager handoff. Prior U119 (40d97fa) was retrieved with source, identifying differential-dispersion amplification but not its eigenbranch. U118 retired repeated prepared-spiral fidelity tests. U120 commit search returned no results. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD ec422494 (first 50 lines), CI a1ba3b22 reports PASS at unrelated 1c20671. Historical retrieval incomplete; current board tail not inspected. Dedicated physics-first lane, not a native Cathedral computation; no changes to protected files, schedules or gates.

Hypothesis: unequal dispersion makes a relative angular perturbation overlap with an unstable collective mode even on an independently calculated stationary background, rather than amplifying through radial breathing. Same screened model as U119: i d_t psi_j = [c_j(-Delta/2) - K rho] psi_j, c_j=1 +/- eps, K=(1-Delta)^(-1), rho=sum |psi_j|². Dimensionless time m0 L0²/hbar. No zeta, prime data, golden pitch or prescribed trajectory in operator. Investigator-selected component norm squared P=24 and mismatch. Norms and total Hamiltonian conserved. Distinct stationary m=1 radial profiles x_j solved simultaneously at fixed component norms, with distinct chemical potentials mu_j. In individual rotating frames the two equilibria are time independent. Linearize with angular sidebands m=3,-1: perturbation = u exp(3i theta)+conj(v) exp(-i theta). In radial quadrature-weighted representation, D_jk=diag(f_j) K_2 diag(f_k), f_j=x_j/sqrt(2pi r dr). A,B are diagonal component blocks of c_j T_m+V-mu_j for m=3,-1. Linear generator L=[[A-D,-D],[D,-B+D]]. Left eigenvector l normalized against unit Euclidean-norm right eigenvector gives scalar a=l y, with exact linear evolution a(t)=a(0)exp(-i lambda t). A relative seed u_1=-u_2, v_1=-v_2, has zero projection onto common unstable mode at exact exchange symmetry; nonzero mismatch changes eigenvectors and allows nonzero projection. No assumption about RH. A finite complex modal measurement uses phase-resolved imaging of two opposite small perturbations, Fourier angular selection and independently calculated left eigenvector. The projection is not a conserved population or physical energy.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/u120.py in local container plus the domain replay below. Nine paired runs (18 independently evolving fields of two components), with nonlinear angular pseudospectral evolution using the SAME radial discretization as the linear operator. Two different radial spacings, two timesteps, enlarged radial domain and increased angular resolution. Equilibrium residual <=6.75e-14. Baseline lambda=.6515687518+.5056887424i; refined .6468412080+.5036789580i; enlarged .6468412080+.5036789580i. Baseline projected amplitude at t=0,.00524289659, at t=10,.823186607 vs predicted .823663073; relative complex error .1012%. Refined t=10 .805820120 vs .805934522; complex error .02485%; enlarged .805820219 vs .805934522; .02484%. Equal-mass control projection remains below 2.3e-15 at sampled times (symmetry). Doubling mismatch gives .010484383 initial, t=10 1.64608943 (nearly twice baseline); growth rate unchanged to 4e-6. Golden, power and random phase seed projections (t=10): .70444934, .52457967, .29819057, .47869332 respectively; baseline nonspiral .82318661. Initial projection amplitudes .00448699,.00334143,.00189938,.00304895; their growth is all explained by same eigenvalue to relative complex error <.12%. No special golden growth exponent. Maximum energy error 1.47e-7, norm error 6.62e-11. All executed guards passed. No curve-fitting to trajectory. Predicted amplitude is measured in rotating-frame component units divided by seed amplitude 1e-5 and is NOT macroscopic nonlinear growth.

Scope: confirms specific unstable mode transfer within conventional screened wave physics, independent of background radial breathing to numerical accuracy. Discrete equilibrium and tangent share the same operator; this is not independent spatial-method validation. Time splitting error on background remains, but decreases under refinement. Phase controls use equal initial perturbation norms, not equal eigenmode overlap or kinetic moments; geometry affects overlap but not the computed linear eigenvalue. Fixed m=1 backgrounds, selected l=2 sector (not exhaustive stability analysis), finite radius/time, instantaneous material screening, only two random seeds; angular aliasing not rigorously bounded. No independently generated prime statistics, logarithmic spectrum, universal threshold or golden tunnel. No CI/lab replay. Not substantial fundamental discovery; no user notification.

## Executed replay
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eig
from scipy.optimize import root
from scipy.fft import fft,ifft

def run(N=80,R=16,M=24,eps=.01,dt=.025,end=10,kind='relative',seed=0):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(2*np.pi*r*h);c=np.array([1+eps,1-eps]);P=24
 d=np.full(N,2/h**2);d[-1]+=R/(r[-1]*h*h);e=-np.arange(1,N)/(h*np.sqrt(r[:-1]*r[1:])); off=np.diag(e,1)+np.diag(e,-1)
 def lap(m):return np.diag(d+m*m/r**2)+off
 def K(m):
  s,U=eigh_tridiagonal(d+m*m/r**2,e);return (U/(1+s))@U.T
 K0=K(0);T=lap(1)/2;x=np.tile(w*r*np.exp(-r*r/8),(2,1));x*=np.sqrt(P)/np.linalg.norm(x,axis=1)[:,None]
 def V(x):return -(K0@(np.sum(x*x,axis=0)/w))/w
 def H(x,j):return c[j]*T+np.diag(V(x))
 for _ in range(300):
  z=np.array([eigh_tridiagonal(c[j]*(d+1/r**2)/2+V(x),c[j]*e/2,select='i',select_range=(0,0))[1][:,0] for j in range(2)])*np.sqrt(P)
  z*=np.sign(np.sum(z*x,axis=1))[:,None];x=.6*x+.4*z
 mu=np.array([x[j]@H(x,j)@x[j]/P for j in range(2)])
 def fun(a):
  z=a[:-2].reshape(2,N);u=a[-2:];return np.r_[np.concatenate([H(z,j)@z[j]-u[j]*z[j] for j in range(2)]),(np.sum(z*z,axis=1)-P)/np.sqrt(P)]
 sol=root(fun,np.r_[x.ravel(),mu],tol=1e-10);assert np.linalg.norm(fun(sol.x))<1e-7
 x=sol.x[:-2].reshape(2,N);mu=sol.x[-2:];f=x/w;D=np.concatenate([np.concatenate([f[j,:,None]*K(2)*f[k,None,:] for k in range(2)],axis=1) for j in range(2)],axis=0)
 def block(m):
  a=[c[j]*lap(m)/2+np.diag(V(x)-mu[j]) for j in range(2)];z=np.zeros_like(a[0]);return np.block([[a[0],z],[z,a[1]]])
 A,B=block(3),block(-1);L=np.block([[A-D,-D],[D,-B+D]])
 lam,vl,vr=eig(L,left=True,right=True);i=lam.imag.argmax();growth=lam[i].imag;left=vl[:,i].conj()/np.vdot(vl[:,i],vr[:,i]);assert np.linalg.norm(left@L-lam[i]*left)<1e-7
 # relative seed in rotating frames, radial phase control; perturbation coefficients u,v
 q=np.log(np.sqrt(r*r+.25));phi=(1+np.sqrt(5))/2
 if kind=='relative':phase=np.zeros(N)
 elif kind=='gold':phase=np.pi*q/(2*np.log(phi))
 elif kind=='power':phase=r**1.5
 elif kind=='random':phase=sum(np.sin(j*q+b) for j,b in enumerate(np.random.default_rng(seed).uniform(0,2*np.pi,4),1))
 p=np.mean(x,axis=0)*r*r/(1+r*r)*np.exp(-1j*phase);p/=np.linalg.norm(p)
 # use same relative perturbation in upper/lower harmonics; in equal-mass system common projection exactly zero
 initial=np.r_[p,-p,p,-p]/2;alpha=left@initial
 # physical field is weighted by sqrt(2 pi r dr); angular quadrature average
 th=np.arange(M)*2*np.pi/M;z=x[:,:,None]*np.exp(1j*th);u=initial[:2*N].reshape(2,N);v=initial[2*N:].reshape(2,N)
 perturb=u[:,:,None]*np.exp(3j*th)+v.conj()[:,:,None]*np.exp(-1j*th);amp=1e-5
 state=np.array([z+amp*perturb,z-amp*perturb]);state*=np.sqrt(P/np.mean(np.sum(abs(state)**2,axis=2),axis=2))[:,:,None,None]
 modes=np.rint(np.fft.fftfreq(M)*M).astype(int);ks=np.array([K(m) for m in modes]);prop=[]
 for j in range(2):
  pp=[]
  for m in modes:
   s,U=eigh_tridiagonal(c[j]*(d+m*m/r**2)/2,c[j]*e/2);pp.append((U*np.exp(-.5j*dt*(s-mu[j])))@U.T)
  prop.append(pp)
 prop=np.array(prop)
 def kin(s):return ifft(np.einsum('jmrk,ajkm->ajrm',prop,fft(s,axis=-1),optimize=True),axis=-1)
 def potential(s):return -ifft(np.einsum('mrk,akm->arm',ks,fft(np.sum(abs(s)**2,axis=1)/w[:,None],axis=-1),optimize=True),axis=-1).real/w[:,None]
 def energy(s):
  b=fft(s,axis=-1)/M;ek=sum(c[j]*np.einsum('ar,rk,ak->a',b[:,j,:,k].conj(),lap(m)/2,b[:,j,:,k]).real for j in range(2) for k,m in enumerate(modes));return ek+.5*np.mean(np.sum(np.sum(abs(s)**2,axis=1)*potential(s),axis=1),axis=1)
 E=energy(state);err=0;nd=0;records=[]
 for n in range(round(end/dt)+1):
  if n%round(2/dt)==0:
   t=n*dt;a=fft((state[0]-state[1])/(2*amp),axis=-1)/M;y=np.r_[a[:,:,3].ravel(),a[:,:,-1].conj().ravel()];obs=left@y;pred=alpha*np.exp(-1j*lam[i]*t);records.append((t,abs(obs),abs(pred),abs(obs-pred)))
   err=max(err,np.max(abs(energy(state)-E)));nd=max(nd,np.max(abs(np.mean(np.sum(abs(state)**2,axis=2),axis=2)-P)))
  if n==round(end/dt):break
  state=kin(state);state*=np.exp(-1j*dt*potential(state)[:,None]);state=kin(state)
 print('case',N,R,M,eps,dt,kind,seed,'mu',mu,'res',np.linalg.norm(fun(sol.x)),'lambda',lam[i],'alpha',abs(alpha),'records',records,'energy',err,'norm',nd,flush=True)
 assert nd<1e-7 and err<.01
 if eps==0:assert max(a for t,a,b,e in records)<1e-6
 else:assert records[-1][3]/records[-1][2]<.08
 return growth,records[-1][1],records[-1][2]
if __name__=='__main__':
 a=run();b=run(N=120,dt=.0125);c=run(eps=0);d=run(eps=.02);e=run(kind='gold');f=run(kind='power');g=run(kind='random');h=run(kind='random',seed=1)
 assert abs(a[0]/b[0]-1)<.02
 print('all guards passed')
~~~
Supplementary run (executed):
~~~python
from u120 import run
run(N=150,R=20,M=32,dt=.0125)
~~~

Manager handoff / RESUME HERE: U119's suspected unstable branch is now explicitly isolated in an equilibrium-based model. Retire further infinitesimal seed overlap sweeps. Next distinct test: nonlinear saturation of the instability with genuinely unprescribed angular harmonics and measured energy redistribution across logarithmic radial bands; test whether any discrete scale ratio survives changing material length and norm. Compare matched non-golden and random controls, do not infer primes from an imposed log coordinate. This is conventional wave physics, not a verified physical RH connection. Prior evidence and schedules unchanged.
