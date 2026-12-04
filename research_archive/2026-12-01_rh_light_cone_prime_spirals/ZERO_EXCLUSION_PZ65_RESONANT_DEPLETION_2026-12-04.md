# P-Z65 — 2026-12-04 — logarithmic delay from reciprocal three-wave depletion

Manager audit requested. Read AGENTS.md, BOARD opening and ZERO_EXCLUSION.md (9dcabf1b), CONTINUITY_PROTOCOL (61459cfd), RESEARCH_STATE opening (91e1c96f), RESEARCH_LOG opening (4fccb595), RESEARCH_PROTOCOL (ca67d897). Exact predecessor commit 60b9d027051e19966f19f2d7c459cd0116018f5a read including executable receipt. P-Z64 found transient local submass margins but none at final observation. Full earlier transcripts, complete board tail and other specialist notes not retrieved this cycle; no priority claims or changes to other lanes. Existing echo equivalence remains conditional as documented. No new RH estimate claimed.

## Derivation: physical logarithm without arithmetic

Use P-Z64 reciprocal system u_tt-u_xx+u+|u|²u+|u|⁴u-2Mvu=0; v_tt-v_xx+M²v=M|u|², with complex u and real v, normalized primary mass and wave speed 1. Its potential is bounded below. Choose near-resonant asymptotic family M=2+epsilon delta, tau=epsilon t, X=sqrt(epsilon)x. Expand u=epsilon(A exp(-it)+conj(D) exp(it)); v=epsilon(C exp(-2it)+conj(C) exp(2it)), with higher-order nonresonant corrections. At order epsilon² the resonant coefficients yield (g=lim 2M=4):
i A_tau=-A_XX/2-g C conj(D)/2;
i D_tau=-D_XX/2-g C conj(A)/2;
i C_tau=-C_XX/4+delta C-g AD/8.
This is a formal multiple-scale derivation, not a uniform PDE approximation theorem. In particular the static v response is order epsilon²; the cubic u term is order epsilon³. Weighted Hamiltonian is integral [ (|A_X|²+|D_X|²)/2+|C_X|²+4delta|C|²-g Re(conj(C)AD) ]; C has symplectic weight 4. Direct differentiation gives separate conserved integrals |A|²+4|C|² and |D|²+4|C|² for periodic or decaying fields. Their difference encodes signed charge up to convention; their sum measures leading normalized energy. No dissipation, zeta frequencies, fitted constants or prime data.

Homogeneous exact resonance, initial A=a0>=D=d0>0 real, C=0. A=a,D=d,C=ic stay in real subspace, a'=-gc d/2, d'=-gc a/2, c'=g ad/8. Before first maximum c>=0, a²=a0²-4c², d²=d0²-4c². With c=(d0/2)sin(theta), the first complete depletion of the smaller pump takes tau_peak=4 K(m)/(g a0), m=d0²/a0², K(m)=int_0^(pi/2) (1-m sin² theta)^(-1/2)dtheta. For m approaching 1, K(m)~log(4/sqrt(1-m)) in the sense difference tends to zero. Exactly balanced: a=d=a0 sech(g a0 tau/4), c=(a0/2)tanh(g a0 tau/4); no finite turnover. Thus a logarithmic delay can arise independently in continuous conservative dynamics, but is a separatrix residence time controlled by continuous initial imbalance, not log n or quantized logarithmic frequency. For homogeneous detuning, initial Hamiltonian zero implies 4delta c²=g Re(conj(C)AD). Put x=4|C|²; x is bounded above by smaller root of (a0²-x)(d0²-x)=4delta² x/g², attained at the first turning point for nondegenerate initial data. Detuning and spatial dispersion limit full conversion. Known three-wave Manley–Rowe/elliptic physics, e.g. Armstrong et al. Phys Rev 127, 1918 (1962), https://doi.org/10.1103/PhysRev.127.1918. Not a claim of new fundamental physics.

## Executed local experiment

Five zero-detuning homogeneous delay checks (a0=1,d0=.5,.9,.99,.999,.9999): exact peak times 1.68575035, 2.28054914, 3.35660052, 4.49559640, 5.64514822; log approximants 1.53013540,2.21665996,3.34481213,4.49384847,5.64491596. Maximum invariant error 8.39e-12. Balanced solution checked against tanh². Five homogeneous envelope traces and 15 full original homogeneous oscillator evolutions for epsilon=.02,.01,.005, (delta,d0)=(0,1),(0,.9),(.5,1),(-.5,1),(2,1). Initial u=epsilon(1+d0), p=i epsilon(d0-1), v=w=0; no other source. Slow-time horizon 4. Demodulate C=e^(2it)(v+iw/2)/(2epsilon). Maximum absolute error in converted fraction 4|C|² relative to envelope, rows in same order, columns descending epsilon:
.0578414,.0139319,.00423829
.0225500,.00923949,.00415080
.0663325,.0324403,.0161487
.0618796,.0314457,.0158809
.0360424,.0179422,.00898281
Max relative full energy drift 2.421e-7, charge drift normalized by epsilon² 1.507e-9. At detuning .5 exact envelope cap .779304445, at 2 cap .381966011. Finite epsilon can exceed leading-order cap, as expected; no full-system inequality claimed.

Seven dispersive envelope packet trajectories, periodic box length 64 in X, initial A=D=f, C=0, peak-normalized independent shapes. Columns shape,width,dispersion,N,dt,peak converted energy fraction,final fraction at tau=6:
Gaussian 1 off 512 .01 .98793503 .98793503
Gaussian 1 on 512 .01 .81955701 .54174378
Gaussian 4 off 512 .01 .98793503 .98793503
Gaussian 4 on 512 .01 .96099393 .89897430
power 1 on 512 .01 .79746885 .79739062
random 1 on 512 .01 .80600882 .57104930
Gaussian 1 on 1024 .005 .81955400 .54173156
max integrated Manley–Rowe drift 3.04e-11. Peak fractions are normalized to each packet's own initial action, not matched total energy; profiles and material parameters investigator-selected. No spatial full PDE test this cycle, only homogeneous full-system checks and spatial envelope tests. Finite periodic domain, no asymptotic stability or rigorous PDE convergence claim. All programmed assertions passed in local Python/SciPy. This is a falsifiable material-specific logarithm: measure independent mass mismatch, initial counter-rotating amplitudes, mediator conversion peak and physical time (tau/epsilon in normalized units); vary imbalance continuously and test log delay and detuning cap. A generic power-law or random wave packet does not establish arithmetic hierarchy. No arithmetic spectrum or universal threshold discovered.

## Executed reproduction
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
g=4.
def env(t,z,delta):
 a,d,c=z
 return np.array([.5j*g*c*d.conjugate(),.5j*g*c*a.conjugate(),-1j*delta*c+.125j*g*a*d])
def full(t,z,M):
 u,p,v,w=z;r=abs(u)**2
 return [p,-u*(1+r+r*r-2*M*v.real),w,-M*M*v+M*r]
def pred(d,delta):
 b=1+d*d+4*delta*delta/g**2
 x=2*d*d/(b+np.sqrt(b*b-4*d*d)) if b*b>4*d*d else d*d
 return x
for d in [0.5,.9,.99,.999,.9999]:
 peak=4/(g)*ellipk(d*d)
 sol=solve_ivp(env,[0,peak],[1+0j,d+0j,0j],args=(0,),rtol=1e-11,atol=1e-13)
 a,b,c=sol.y;err=max(np.max(abs(abs(a)**2+4*abs(c)**2-1)),np.max(abs(abs(b)**2+4*abs(c)**2-d*d)))
 assert abs(4*abs(c[-1])**2-d*d)<1e-9 and err<1e-9
 print('delay',d,peak,np.log(4/np.sqrt(1-d*d)),err)
for delta,d in [(0,1),(0,.9),(.5,1),(-.5,1),(2,1)]:
 tau=np.linspace(0,4,801);ref=solve_ivp(env,[0,4],[1+0j,d+0j,0j],args=(delta,),t_eval=tau,rtol=2e-12,atol=1e-13).y
 if delta==0 and d==1: assert np.max(abs(4*abs(ref[2])**2-np.tanh(tau)**2))<1e-10
 print('envelope',delta,d,'peak',np.max(4*abs(ref[2])**2),'bound',pred(d,delta))
 for eps in [.02,.01,.005]:
  M=2+eps*delta;t=tau/eps;z=solve_ivp(full,[0,t[-1]],[eps*(1+d)+0j,1j*eps*(d-1),0j,0j],args=(M,),t_eval=t,rtol=2e-10,atol=1e-12).y
  u,p,v,w=z;aa=np.exp(1j*t)*(u+1j*p)/(2*eps);dd=np.conj(np.exp(-1j*t)*(u-1j*p)/(2*eps));cc=np.exp(2j*t)*(v+1j*w/2)/(2*eps)
  r=abs(u)**2;E=(abs(p)**2+abs(w)**2+r+M*M*abs(v)**2)/2+r*r/4+r**3/6-M*v.real*r
  err=np.max(abs(E/E[0]-1));q=np.imag(u.conj()*p);qe=np.max(abs(q-q[0]))/eps**2
  dif=np.max(abs(4*abs(cc)**2-4*abs(ref[2])**2));assert err<1e-6 and qe<1e-6 and dif<.2
  print('full',eps,'peak',np.max(4*abs(cc)**2),'conversion error',dif,'E,Q',err,qe)
def packet(shape,W,disp=True,N=512,dt=.01):
 L=64.;x=(np.arange(N)-N//2)*L/N;k=2*np.pi*np.fft.fftfreq(N,L/N);rng=np.random.default_rng(65)
 if shape=='gaussian': f=np.exp(-.5*(x/W)**2)
 elif shape=='power':f=(1+(x/W)**2)**-2
 elif shape=='random':f=np.exp(-.5*(x/W)**2)*(1+.25*np.cos(x*2+rng.uniform(0,2*np.pi))+.15*np.cos(x*3+rng.uniform(0,2*np.pi)))
 f=f/np.max(f);z=np.array([f,f,np.zeros(N)],complex);N0=np.sum(abs(z[0])**2);h=np.exp(-1j*dt/2*np.array([.5,.5,.25])[:,None]*k[None,:]**2) if disp else np.ones((3,N));err=0;peak=0
 for j in range(round(6/dt)):
  z=np.fft.ifft(np.fft.fft(z,axis=-1)*h,axis=-1);a=env(0,z,0);b=env(0,z+dt*a/2,0);c=env(0,z+dt*b/2,0);d=env(0,z+dt*c,0);z+=dt*(a+2*b+2*c+d)/6;z=np.fft.ifft(np.fft.fft(z,axis=-1)*h,axis=-1)
  v=4*np.sum(abs(z[2])**2)/N0;peak=max(peak,v);err=max(err,abs(np.sum(abs(z[0])**2)/N0+v-1),abs(np.sum(abs(z[1])**2)/N0+v-1))
 assert err<1e-6
 print('packet',shape,W,disp,N,dt,'peak,final,MRerr',peak,v,err)
for W in [1.,4.]:
 for disp in [False,True]:packet('gaussian',W,disp)
for shape in ['power','random']:packet(shape,1.)
packet('gaussian',1.,True,N=1024,dt=.005)
```

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact homogeneous reduced model and local numerical receipt; formal continuum approximation conditional. P1/G1 OPEN. No user notification warranted. RESUME HERE: logarithmic delay is nonarithmetic; next test if independently generated dispersive resonant networks yield a robust distribution of recurrence periods without chosen logarithmic mode spacings, with generic power-law/random controls. Do not use this three-wave logarithm as evidence of RH. No other files or gates changed.
