# P-Z34 — 2026-12-03 — equal conserved energy, charge, and pressure do not select a continuum critical spectrum

Manager audit requested. P-M33 assigns native degeneracy and reciprocal closed local energy exchange. Prior sources inspected: AGENTS.md 8db0201d, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_PROTOCOL ca67d897, RESEARCH_STATE ad1c5ad3 (opening section), BOARD P-M33, ZERO_EXCLUSION.md 9dcabf1b (opening transform audit), P-Z29 (53da984af1dc9fce4841b14dddf745828802323f), P-Z30 (many-site Dirac marginality and matched contact), recent tails of SPIRAL_INTERACTIONS, CONE_ENERGY, ARITHMETIC_SPECTRUM. P-Z31 through P-Z33 paths did not resolve (404); not evidence they never existed. Full historical transcripts and all separate specialist notes not exhaustively retrieved. This is a distinct continuum nonlinear local field with independently conserved charge, not another three-site model, prescribed redshift spectrum, or a product array. No literature priority claimed: rotating scalar condensate fragmentation is established physics, e.g. https://arxiv.org/abs/hep-ph/0204086 (Jokinen, 2002); see also https://arxiv.org/abs/1710.10486 for scalar dispersion with gravity, not included here. User-directed separate lane, no modifications to old records, protected workflows, schedules or gates.

## Independently defined dynamics and exact discriminator

Two real displacement fields f=(f1,f2) on a periodic one-dimensional medium of length L; common wave speed c0, common reference frequency omega0, field unit F0. Dimensionless time tau=omega0*t, coordinate x=omega0*x_phys/c0, f=physical displacement/F0; energy scale for a mass-per-length rho0 is rho0*c0*omega0*F0^2. For a reciprocal local medium with isotropic onsite energy U(s), s=|f|^2, the Lagrangian density is (|f_tau|^2-|f_x|^2)/2-U(s). Euler-Lagrange equation f_tt=f_xx-2U'(s)f (dimensionless t hereafter). Conserved energy H=integral[(|f_t|^2+|f_x|^2)/2+U]dx and O(2) Noether charge Q=integral Jf dot f_t dx, J(f1,f2)=(-f2,f1). Q has physical units energy scale/omega0. Energy and charge currents are -f_t dot f_x and -Jf dot f_x. The local force is radial so charge exchange via spatial flux is reciprocal, and no external pump is used. Energy is positive for the family below. Momentum is also conserved in continuum by translation invariance (not asserted for the finite spatial lattice). Global O(2) symmetry, not local electromagnetic gauge symmetry.

Choose the control family, independently of any arithmetic target,
U(s)=s[1/2+a(s-1)^2/4+b(s-1)^4/8+d(s-1)^6/12], b>0,d>=0, |a|<2 sqrt(b).
For s>=0, completing the square in (s-1)^2 bounds the bracket below by 1/2-a^2/(8b)>0. The real parameters are constitutive controls, not inferred constants. At s=1 all members satisfy U=U'=1/2 and U''=a/2. Thus f=(cos t,sin t) is an exact unforced solution of *every* member; same carrier frequency 1, amplitude 1, energy density 1, charge density 1, momentum density 0, and longitudinal pressure |f_t|^2/2-U=0. They also have the same small-signal polarization degeneracy at the origin within each model (its numerical bare frequency can vary with b,d,a; this latter frequency is not claimed equal across controls). The background stress-energy and charge cannot tell these materials apart. Their response to perturbation can.

Write f=exp(t J)[(1,0)+(u,v)]. Exact rotating-frame equation for q=exp(-t J)f is q_tt=q_xx-2J q_t+(1-2U'(|q|^2))q. Linearization yields u_tt=u_xx+2v_t-2a u and v_tt=v_xx-2u_t. A Fourier mode exp(i k x-i Omega t) satisfies
 (k^2+2a-Omega^2)(k^2-Omega^2)-4 Omega^2=0.
Hence
 Omega_±^2=k^2+(2a+4)/2 ± sqrt((2a+4)^2+16 k^2)/2.
For the tested range a> -2 the upper branch is positive and the lower branch has sign equal to k^2(k^2+2a) for k!=0, by product of roots. Therefore a>0 yields positive frequencies for k!=0; a<0 yields exponential instability precisely for 0<k^2<-2a, while short waves remain spectrally stable. On a finite ring the first unstable mode requires a< -(2pi/L)^2/2; equality is marginal and not asserted bounded. Uniform k=0 includes the phase zero mode and possible secular drift; no nonlinear orbital stability claim. The long-wave stable sound speed in c0 units is sqrt(2a/(2a+4)); at a=0 the exact low branch is Omega_-=sqrt(1+k^2)-1~k^2/2, not a log spectrum. The instability growth gamma=sqrt(-Omega_-^2) is controlled by local compressibility curvature and wave number. Threshold-detection delay in the linear regime is gamma^-1 log(A_detect/A_seed) for a growing eigenmode, with calibrated amplitude ratio, not a new clock or a prime mode. It is a consequence of exponential linear growth. No dissipative convergence.

This is an exact scoped obstruction: even identical carrier, energy density, charge density, pressure and momentum do not force the same critical exponent, stability, or critical spectrum. A constitutive curvature measurement is indispensable. It does not falsify RH, nor a law involving extra independent physics that fixes curvature. The parameters and uniform circular preparation were selected by investigator, not derived from URT or zeta. No prime/log arithmetic entered the dynamics. Physical angular frequencies and growth rates are dimensionless values multiplied by omega0; physical k is k*omega0/c0.

## Executed local certificate

Local container Python NumPy/SciPy. Two initial adaptive-integration attempts timed out; their incomplete trajectories are not counted as a completed test. Final fixed-step RK4 run completed with exit 0; 18 primary nonlinear trajectories (a=-.4,0,.4; uniform higher-order coefficient, a smaller power coefficient, one seeded randomized higher-power profile; modes j=1,6; L=32,N=64,t in [0,12]), plus 9 rerun/refinement trajectories at a=-.4,0,.4,j=1 (base, half time step, doubled spatial mesh). Six coefficient profiles were checked for background equality and positivity for five a values, 30 algebraic numerical controls. For discrete periodic nearest-neighbor gradient replace k^2 by K=4 sin^2(k dx/2)/dx^2; exact semidiscrete energy and Noether charge use forward difference. Full nonlinear equations in rotating frame, initial perturbation 1e-6 in low-branch eigenvector direction times cos(kx). Real part chosen after arbitrary eigenvector phase normalization. Compare full measured four-component cosine projection to exp(tM)v independently computed from constant linearization. This is a small-amplitude finite-time check, not a nonlinear stability proof or high-frequency continuum enclosure.

Max eigenvalue matching residual 3.306382950e-15; max relative Fourier trajectory discrepancy 4.19909279e-9; max relative energy/charge drift 1.11022302e-15 (dominated by background, not a bound on perturbation relative energy). Halving time step changes scaled projection by <=1.46745521e-9; doubling mesh changes real growth rate by <=2.62851959e-5. All final assertions passed. Uniform profile a=-.4,j=1 gives gamma=.0944826805824 and gain 3.10741803562 at t=12, versus predicted 3.10741803327; j=6 has gamma=0. At a=0 both tested modes have gamma=0. Marginal continuum Omega/k^2 at k=1e-4,1e-3,1e-2,1e-1 is [.5,.49999988,.4999875,.49875621]. No arbitrary fitted constants: chosen controls and numerical tolerances are disclosed, not inferred material parameters.

Reproduce the final run (unused imports removed; names unchanged):
~~~python
import numpy as np
from scipy.linalg import eig,expm
from itertools import product
rng=np.random.default_rng(20261203)
L=32.; eps=1e-6
profiles=[('flat',1.,0.),('power',.5,0.),('power',1.5,0.)]+[('random',b,c) for b,c in zip(rng.uniform(.5,1.5,3),rng.uniform(.1,.6,3))]
def potential(s,a,b,c):
 y=s-1;P=.5+a*y*y/4+b*y**4/8+c*y**6/12
 return s*P, P+s*(a*y/2+b*y**3/2+c*y**5/2)
def run(a,b,c,j,N=64,tol=2e-10):
 dx=L/N;x=dx*np.arange(N);k=2*np.pi*j/L;K=4*np.sin(k*dx/2)**2/dx**2
 M=np.array([[0,0,1,0],[0,0,0,1],[-K-2*a,0,0,2],[0,-K,-2,0.]])
 ev,V=eig(M);O=np.sqrt((2*a+4)**2+16*K);w2=np.array([K+(2*a+4-O)/2,K+(2*a+4+O)/2]);expected=np.r_[np.sqrt(-w2.astype(complex)),-np.sqrt(-w2.astype(complex))]
 err=max(min(abs(z-expected)) for z in ev);assert err<1e-10
 lam=expected[0];idx=np.argmin(abs(ev-lam));v=V[:,idx];v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]));v=v.real;v/=np.linalg.norm(v)
 cos=np.cos(k*x);q=np.vstack((1+eps*v[0]*cos,eps*v[1]*cos));p=eps*v[2:,None]*cos
 def J(q):return np.array([-q[1],q[0]])
 def rhs(t,y):
  q,p=y.reshape(2,2,N);s=np.sum(q*q,axis=0);_,d=potential(s,a,b,c)
  lap=(np.roll(q,1,axis=1)+np.roll(q,-1,axis=1)-2*q)/dx**2
  return np.r_[p.ravel(),(lap-2*J(p)+(1-2*d)*q).ravel()]
 ts=np.linspace(0,12,31);y=np.r_[q.ravel(),p.ravel()];Y=[y.copy()];sub=16 if tol>1e-12 else 32;dt=.4/sub
 for _ in range(30):
  for _ in range(sub):
   A=rhs(0,y);B=rhs(0,y+dt*A/2);C=rhs(0,y+dt*B/2);D=rhs(0,y+dt*C);y=y+dt*(A+2*B+2*C+D)/6
  Y.append(y.copy())
 Y=np.array(Y).reshape(-1,4,N);measured=2*np.mean(Y*cos,axis=2)/eps
 pred=np.array([expm(t*M)@v for t in ts]);rel=np.max(np.linalg.norm(measured-pred,axis=1))/np.max(np.linalg.norm(pred,axis=1));assert rel<3e-4
 q=Y[:,:2];p=Y[:,2:];Jq=np.stack((-q[:,1],q[:,0]),axis=1);vel=p+Jq;s=np.sum(q*q,axis=1);U,_=potential(s,a,b,c)
 H=dx*np.sum(.5*np.sum(vel*vel,axis=1)+.5*np.sum(((np.roll(q,-1,axis=2)-q)/dx)**2,axis=1)+U,axis=1)
 Q=dx*np.sum(np.sum(Jq*vel,axis=1),axis=1);drift=max(np.max(abs(H/H[0]-1)),np.max(abs(Q/Q[0]-1)));assert drift<1e-9
 gain=np.linalg.norm(measured[-1]);predgain=np.linalg.norm(pred[-1]);assert abs(gain-predgain)/max(1,predgain)<3e-4
 return np.array([err,rel,drift,gain,predgain,lam.real]),measured
rows=[]
for a,(name,b,c),j in product([-.4,0.,.4],profiles[:2]+profiles[-1:],[1,6]):
 out,_=run(a,b,c,j);rows.append(out)
 if name=='flat': print(a,j,*out)
ref=[]
for a,j in product([-.4,0.,.4],[1]):
 x,u=run(a,1.,0.,j);y,v=run(a,1.,0.,j,tol=2e-13);z,w=run(a,1.,0.,j,N=128);ref.append([np.max(abs(u-v))/max(1,np.max(abs(v))),abs(z[5]-y[5])]);assert ref[-1][0]<1e-5
for a,(name,b,c) in product([-.4,-.15,0.,.15,.4],profiles):
 U,d=potential(np.array([1.]),a,b,c);assert U[0]==.5 and d[0]==.5
 assert .5-a*a/(8*b)>0
ks=np.geomspace(1e-4,1e-1,4);om=ks**2/(np.sqrt(1+ks**2)+1);print('marginal ratios',om/ks**2)
print('cases',len(rows),'max errors',np.max(np.array(rows)[:,:3],axis=0),'ref',np.max(ref,axis=0))
~~~

Physical test: use two-component guided mechanical displacement array with identical transverse masses and gradient springs and isotropic nonlinear onsite potential. Measure radial force and its derivative at the circular orbit before release; prepare matching circular amplitude/frequency, check energy and angular momentum balance, perturb a calibrated spatial wavelength, compare growth rate and the wavelength cut-off under independently varied curvature. Higher-order coefficients can be varied without changing the linear response of this prepared orbit. Measure perturbation energy separately, damping, anisotropy and lattice dispersion; continuum prediction needs wavelength much larger than spacing. No experimental hardware, CI, nonlinear asymptotic stability or physical arithmetic identification established. Higher powers used as constitutive controls, not a generic random spatial material test.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic discriminator and finite numerical reproduction. P1/G1 OPEN. Known condensate mechanism; not a fundamental discovery, no notification warranted. Retire generic equal-charge/energy balance as a sufficient arithmetic selector. Do not repeat curvature scans. RESUME HERE: if manager identifies a distinct payoff, examine a reciprocal *local* coupling between two independently conserved charges where relative exchange produces a constitutive constraint rather than assuming it; first check all prior peer work for overlap. Otherwise move away from homogeneous prepared rotations, which cannot independently select the arithmetic spectrum. No claim on the echo signed-tail estimate.