# P-U35 — self-generated nonlocal optical internal spectrum (2026-12-03)

P1 OPEN. Manager handoff: read root AGENTS.md, live BOARD M38 (tail), P-U34 at bedf22d1fdf2c2dee4e43e7df324aaf22bd1105b. Retain screened optical lane, no other lane edits. Follow U34 next step, using one transverse dimension (slab waveguide) to isolate internal spectroscopy, not a rotating two-dimensional solution. Full historical archive and Cathedral-only preflight not reread; no novelty claim or CI claim. Background: Ouyang et al Phys Rev E 74 036622 (2006), https://doi.org/10.1103/PhysRevE.74.036622, exponential vs Gaussian nonlocal solitons; Kivshar and Sukhorukov https://arxiv.org/abs/nlin/0008004 on internal modes and stability. Abstract-level check only.

## Hypothesis and independent discriminator
Can a wave generate a universal normalized frequency ladder through its own reciprocal self-induced guide without prescribed frequencies or arithmetic? Model i psi_z = -psi_xx/2 - g (K_ell * |psi|^2)psi, real even normalized response K_ell with Fourier multiplier (1+ell^2 k^2)^(-p), native screened p=1; g>0. x in transverse reference lengths a0, z in diffraction lengths, normalized power Q=1; dimensional propagation frequency is b/z0. z is propagation distance, not physical time, material response quasistatic. Hamiltonian H=integral |psi_x|^2/2 - (g/2) integral rho(K*rho); Q and H conserved. Stationary psi=e^(-i mu z)u, u positive real; solve (-dxx/2 - g K*u^2)u=mu u with mu<0, not an imposed guide. b=-mu. For real perturbations a+i c in rotating frame, a_z=Lminus c, c_z=-Lplus a, Lminus=-dxx/2-g(K*u^2)-mu, Lplus=Lminus-2g u K*(u .). Far-field continuum onset omega=b on line, from free dispersion b+k^2/2. Phase null Lminus u=0; translation Lplus u'=0 in continuum. Positive nodeless state makes Lminus nonnegative by ground-state ordering; restrict to u-perp for nonzero modes. Squared frequencies from symmetric Lminus^(1/2)Lplus Lminus^(1/2) on positive subspace. A mode below b must also remain localized as domain expands; finite box eigenvalues alone insufficient. No proof of full nonlinear stability.

Exact scale covariance: for a>0, u_a(x)=a^(-1/2)u(x/a), ell_a=a ell, g_a=g/a, mu_a=mu/a^2. K_{a ell}(x)=a^-1 K_ell(x/a), so both terms scale a^-2 in the normalized field equation; z_a=a^2 z. All normal-mode frequencies scale a^-2, ratios omega/b unchanged for fixed g ell and response shape. Thus any universal normalized ladder cannot follow from scale covariance alone: it is allowed to depend on g ell and K shape. In local limit u=(sqrt(g)/2) sech(g x/2) solves exactly with b=g^2/8; the control computed b=2.025389288 at g=4 vs continuum 2 (finite differences). No assumed prime or golden parameters. Physical test: independently measure material response and nonlinear strength, prepare guided wave at fixed power, perturb its width without a periodic drive, measure width oscillations and far-field diffraction onset vs independently measured propagation constant. For fixed response shape and g ell, compare scaled specimens; vary g ell to discriminate from universal frequency ratios. Random mixtures are admissible positive reciprocal response controls, not random matrix surrogates.

## Executed receipts (local Python NumPy/SciPy)
18 distinct baseline/refinement/control parameter solves, plus 2 scaling solves (one duplicated), and 6 width perturbation integrations with repeated background solves (one failed numerical control explicitly rejected). Grid periodic centered finite differences and circular response convolution; each stationary state computed via normalized imaginary time and constrained Newton correction. Numerical residual below 6.2e-12 for the 18 cases, tolerance 1e-8. Listed positive squared eigenvalues below .995 b^2, excluding omega/b<=.001 symmetry zero; both parities separately, first 16 squared eigenvalues in each parity, highest tested above threshold in every case. Tiny negative translation-related values down to -3.32e-9 are not interpreted as physical instability. Table values are rounded omega/b; E/O even/odd. Edge is largest real perturbation fraction outside central half box among listed modes, not a bound-mode certificate.

|ell,g,p or control|b|omega/b in ascending order|edge max|
|---|---:|---|---:|
|0,4,1 local|2.025389288|none|0|
|.5,4,1|1.108484945|.9763483 E|.000198|
|1,4,1|.748053717|.9001189 E|.00000108|
|2,4,1|.468595533|.7840287 E, .9792858 O|.01772|
|4,4,1|.277833612|.6585493 E, .8766813 O, .9742651 E|.15107|
|8,4,1|.158212108|.5413195 E, .7458313 O, .8699022 E, .9488272 O, .9781111 E|.88159|
|2 refined|.468553121|.7841228 E, .9793167 O|.00455|
|4 refined|.277824964|.6585930 E, .8767177 O, .9744038 E|.04628|
|8 refined|.158187884|.5415100 E, .7461665 O, .8706258 E, .9481204 O, .9851837 E|.83001|
|4,4,.5|.438015222|.7779287 E, .9537823 O|.00563|
|4,4,1.5|.217056423|.5911373 E, .8165014 O, .9415234 E|.10751|
|4,4,2|.183865087|.5465897 E, .7702608 O, .9091344 E, .9869268 O|.52617|
|4,4,seed1|.373979052|.7627154 E, .9455576 O, .9890030 E|.36229|
|4,4,seed2|.356863662|.7246479 E, .9326791 O, .9949525 E|.43167|
|4,4,seed3|.335482473|.7403711 E, .9212330 O, .9786815 E|.21647|
|4,2,1|.117126805|.7842241 E, .9811127 O|.22507|
|4,8,1|.632805074|.5413589 E, .7460121 O, .8705159 E, .9479481 O, .9884925 E|.25116|
|4,4,Gaussian|.292129108|.6445660 E, .9007097 O|.00190|

Default L=80 N=640; refined L=100 N=1000. In matched-scale test (ell,g,L)=(2,4,80) vs (4,2,160), b .468595533 vs .117148883, all listed ratios match to 7 decimals; asserted b/4 discrepancy <1e-9 and ratio discrepancies <1e-7. Lowest native ratio moves from .9001 to .5413 as screening increases 1 to 8. Not a universal golden or arithmetic ladder. Near-threshold candidates at ell=8 and some random controls are poorly localized; counts not asserted as infinite-line bound-state counts. Power-law controls vary spatial multiplier exponent, not fit a spectral power law; no arithmetic comparison or zeta target fitting because too few robust modes. No direct interacting RH/golden spiral geometry in slab model.

Dynamics: independent norm-preserving width stretch eps=.005, no prescribed oscillation frequency. Hann-windowed full-domain second moment FFT with parabolic log-peak interpolation; search .1b<omega<1.2b. Values:
- ell=2, dt=.05,zmax=800: peak/b .7837865943 vs eigen .7840287, bin spacing/b .0167502, H relative drift 3.46e-7.
- ell=4 same: .6589912429 vs .6585493, spacing .0282510, H drift 5.66e-8.
- ell=4 eps=.0025,dt=.025: .6589988530, spacing .0282598, H drift 7.13e-9.
- local dt=.05,zmax=800: energy error 156.08 (rejected numerical instability, not physical). Local reruns dt=.005 and .0025,zmax=200 give peak/b .9996498073 and .9997093998, bin spacings .0155072 and .0155091, H drift 1.26e-6 and 3.22e-7. Local peak consistent with continuum edge, not a demonstrated bound mode. Accepted power drift <=7.7e-12. Finite box radiation recurrences and finite frequency resolution limit peak interpretation; interpolation is not an accuracy certificate. Refined static ell=2 and 4 first ratios change by <.0001; no full dynamical domain refinement. Local H normalization uses nonzero initial H. These are simulations, not empirical physical observations.

## Exact reproduction of executed calculations
Run in Python with NumPy/SciPy, single BLAS thread. First local dynamics intentionally reproduces failed control; reject it by energy error as above. Final two runs reproduce successful local reruns. 
```python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import eigh,eigh_tridiagonal,solve

def run(ell,g=4,p=1,seed=None,L=80,N=640,kind='power'):
 h=L/N;x=(np.arange(N)-(N-1)/2)*h;k=2*np.pi*np.fft.fftfreq(N,h)
 K=(1+(ell*k)**2)**(-p) if kind=='power' else np.exp(-.5*(ell*k)**2)
 if seed is not None:
  rng=np.random.default_rng(seed);a=rng.uniform(.2,2,4);w=rng.dirichlet(np.ones(4));K=sum(wi/(1+(ai*ell*k)**2) for wi,ai in zip(w,a))
 conv=lambda q: np.fft.ifft(K*np.fft.fft(q)).real
 C=np.fft.ifft(K).real[(np.arange(N)[:,None]-np.arange(N)[None,:])%N]
 T=np.eye(N)/h**2;ii=np.arange(N);T[ii,(ii+1)%N]=T[ii,(ii-1)%N]=-.5/h**2
 V=np.eye(N)[:,:N//2];V=(V+V[::-1,:])/np.sqrt(2)
 w=max(.6,(ell/g)**(1/3));u=np.exp(-x*x/(2*w*w));u/=np.linalg.norm(u)*np.sqrt(h)
 phase=np.exp(-.04*(1-np.cos(k*h))/h**2)
 for j in range(5000):
  v=np.exp(.02*g*conv(u*u))*u;v=np.fft.ifft(phase*np.fft.fft(v)).real;v*=np.exp(.02*g*conv(v*v));v/=np.linalg.norm(v)*np.sqrt(h)
  d=np.linalg.norm(v-u)*np.sqrt(h);u=v
  if d<1e-9:break
 mu=h*u@(T@u-g*conv(u*u)*u)
 for j in range(12):
  lm=T-np.diag(g*conv(u*u)+mu);lp=lm-2*g*(u[:,None]*C*u[None,:]);res=lm@u;norm=h*u@u-1
  if max(np.linalg.norm(res)*np.sqrt(h),abs(norm))<2e-11:break
  B=V.T@lp@V;v=V.T@u
  mat=np.block([[B,-v[:,None]],[2*h*v[None,:],np.zeros((1,1))]])
  d=solve(mat,-np.r_[V.T@res,norm]);u+=V@d[:-1];mu+=d[-1]
 lm=T-np.diag(g*conv(u*u)+mu);lp=lm-2*g*(u[:,None]*C*u[None,:]);res=np.linalg.norm(lm@u)*np.sqrt(h)
 assert res<1e-8 and abs(h*u@u-1)<1e-9 and mu<0
 vals=[];edge=[];neg=[]
 for sign in [1,-1]:
  P=(np.eye(N)[:,:N//2]+sign*np.eye(N)[::-1,:N//2])/np.sqrt(2)
  d,U=eigh(P.T@lm@P);assert d[0]>-1e-8
  use=d>1e-8;W=U[:,use]*np.sqrt(d[use]);A=W.T@(P.T@lp@P)@W
  ev,Z=eigh(A,subset_by_index=[0,min(15,A.shape[0]-1)]);neg.append(ev[0])
  for e,z in zip(ev,Z.T):
   if e>1e-6*mu*mu and e<.995*mu*mu:
    a=P@W@z;ratio=np.sqrt(e)/(-mu);vals.append((sign,ratio))
    edge.append(h*np.sum(a[abs(x)>L/4]**2)/(h*np.sum(a*a)))
  assert ev[-1]>.995*mu*mu
 vals.sort(key=lambda t:t[1]);print('case',ell,g,p,seed,kind,L,N,'b',round(-mu,9),'rms',round(np.sqrt(h*np.sum(x*x*u*u)),7),'res',format(res,'.2g'),'minsq',np.array(neg),'modes',[(s,round(v,7)) for s,v in vals],'edge',max(edge,default=0),flush=True)
 return -mu,vals,(x,u,k,K)

def dynamics(ell,eps=.005,L=80,N=640,dt=.05,zmax=800):
 b,vals,(x,u,k,K)=run(ell,L=L,N=N);h=L/N;g=4
 u=np.interp(x/(1+eps),x,u,left=0,right=0).astype(complex);u/=np.linalg.norm(u)*np.sqrt(h)
 kin=(1-np.cos(k*h))/h**2;ph=np.exp(-1j*dt*kin)
 conv=lambda q:np.fft.ifft(K*np.fft.fft(q)).real
 def obs(u):
  q=abs(u)**2;return h*np.sum(q*x*x),h*np.sum(q),h*np.sum(kin*abs(np.fft.fft(u))**2)/N-g*h*np.sum(q*conv(q))/2
 r=[];q0,H0=obs(u)[1:];err=0;qe=0
 for j in range(int(zmax/dt)+1):
  if j%10==0:
   w,q,H=obs(u);r.append(w);err=max(err,abs(H-H0)/abs(H0));qe=max(qe,abs(q-q0))
  u*=np.exp(.5j*dt*g*conv(abs(u)**2));u=np.fft.ifft(ph*np.fft.fft(u));u*=np.exp(.5j*dt*g*conv(abs(u)**2))
 r=np.array(r);t=np.arange(len(r))*dt*10
 y=r-r.mean();amp=abs(np.fft.rfft(y*np.hanning(len(y))));freq=2*np.pi*np.fft.rfftfreq(len(y),dt*10);sel=(freq>.1*b)&(freq<1.2*b);ind=np.where(sel)[0][np.argmax(amp[sel])];delta=0.5*(np.log(amp[ind-1])-np.log(amp[ind+1]))/(np.log(amp[ind-1])-2*np.log(amp[ind])+np.log(amp[ind+1]));peak=(ind+delta)*(freq[1]-freq[0]);print('dynamics',ell,eps,L,N,dt,zmax,'peak/b',peak/b,'resolution/b',freq[1]/b,'energy',err,'Q',qe,flush=True)

if __name__=='__main__':
 for ell in [0,.5,1,2,4,8]:run(ell)
 for ell in [2,4,8]:run(ell,L=100,N=1000)
 for p in [.5,1.5,2]:run(4,p=p)
 for seed in [1,2,3]:run(4,seed=seed)
 for g in [2,8]:run(4,g=g)
 run(4,kind='gauss')
 b,v,_=run(2);c,w,_=run(4,g=2,L=160,N=640);assert abs(b/4-c)<1e-9 and len(v)==len(w) and max(abs(a[1]-d[1]) for a,d in zip(v,w))<1e-7
 for ell in [0,2,4]:dynamics(ell)
 dynamics(4,eps=.0025,dt=.025,zmax=800)
 dynamics(0,dt=.005,zmax=200)
 dynamics(0,dt=.0025,zmax=200)
```

## Manager handoff and resume
Scoped scale covariance exact, locally executed numerical spectroscopy and width response; independent audit pending, no physical identification. This supplies a concrete falsifiable optical frequency shift and measured internal mode, but standard nonlocal soliton physics and no substantial fundamental discovery. Retire a universal ladder from this particular normalized slab model; do not exclude all nonlinear optical systems. Do not elevate weakly localized edge states. Next distinct test: derive large-screening asymptotic internal-mode spacing from the self-consistent guide's near-core response (exponential vs smooth kernel) and compare independently generated modes and controls, not another parameter scan. If asymptotics yield generic Airy/harmonic spacing rather than arithmetic, retire this family; retain geometry lane. No RH solved, no old workflows, gates or schedules touched.
