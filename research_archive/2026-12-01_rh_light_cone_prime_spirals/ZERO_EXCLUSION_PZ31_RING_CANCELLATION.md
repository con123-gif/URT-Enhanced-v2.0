# P-Z31 — 2026-12-03 — native reciprocal lattice: exact third-harmonic cancellation and commensurate mode torque

Manager audit requested. Preflight AGENTS 8db0201d, continuity 61459cfd, protocol ca67d897, opening RESEARCH_STATE ad1c5ad3, BOARD 54756110 (P-M31), ZERO_EXCLUSION 9dcabf1b, prior P-Z29 commit 53da984af1dc9fce4841b14dddf745828802323f. P-Z29 used a three-mass receiver; this uses a many-site dispersive ring and competing local bond/onsite nonlinear forces. First create attempt at PZ30 filename was rejected 422 because another record existed; fetched that file (112be22b), which treats a distinct Dirac receiver and logarithmic marginality. Preserved it; this file is separate. Full older discussion transcripts and separate peer notes not exhaustively recovered. No literature priority asserted. No old queues, gates, schedules or workflows changed.

## Exact physical prediction

N equal guided masses on periodic chain, q_j displacement, d_j=q_(j+1)-q_j. Hamiltonian H=sum_j [v_j^2/2 + m2*q_j^2/2 + K*d_j^2/2 + alpha*q_j^4/4 + beta*d_j^4/4], m2,K>0, alpha,beta>=0. Units mass M, displacement ell, time sqrt(M/K0), energy K0 ell^2. alpha,beta are physical cubic force coefficients times ell^2/K0; m2,K are harmonic stiffnesses divided by K0. Equations q''=-m2*q-alpha*q^3+g_j-g_(j-1), g_j=K*d_j+beta*d_j^3; summation by parts proves H'=0. Onsite supports exchange momentum. Native doublets arise from discrete translation, with frequency w^2=m2+4K sin^2(theta/2), theta=2pi*k/N, 0<k<N/2. No primes, zeta, golden ratios or fits.

Substitute q_j=a cos(j theta-Omega t-phase), h=theta/2. Cubic force fundamental coefficient is -a^3*(3alpha/4+12beta sin^4 h); third harmonic is a^3*(16beta sin^3 h sin(3h)-alpha)/4 by cubic trig expansion. Hence exact pure traveling sinusoid of arbitrary amplitude requires

 alpha_star=16 beta sin^3 h sin(3h), 
 Omega^2=w^2+(3alpha_star/4+12beta sin^4 h)*a^2.

Sufficient by direct substitution, necessary within this particular ansatz since the temporal third harmonic differs even for spatial aliasing. For beta>0 and 0<theta<pi, positive alpha_star requires theta<2pi/3. Set y=sin^2 h: alpha_star/beta=16y^2(3-4y), max 4 at y=1/2. For alpha>4beta no such pure wave; 0<alpha<4beta has two continuum wavenumbers subject to lattice quantization. At alpha=4beta, alpha_star=4beta-48beta(y-1/2)^2-64beta(y-1/2)^3; initial third harmonic acceleration for k=N/4 plus/minus 1 is O(a^3/N^2). No uniform-in-time leakage theorem follows. The cancellation requires a wavenumber-specific independently measurable material relation, not spontaneous selection.

At k=N/4, repeating (x,y,-x,-y) is exactly invariant. Divide the four-site energy by two: H_red=(xdot^2+ydot^2+w^2(x^2+y^2))/2+(alpha+2beta)(x^4+y^4)/4+3beta*x^2*y^2. Mode action L=x*ydot-y*xdot obeys L'=(alpha-4beta)*x*y*(x^2-y^2). L is not total physical momentum. At alpha=4beta the reduced potential is radial, L conserved exactly; other ratios preserve H and the same harmonic degeneracy but break L conservation. Initial circular phase phi gives L'=a^4*(alpha-4beta)*sin(4phi)/4. For other 0<k<N/2 the discrete Fourier sums at 2theta and 4theta vanish, so the restricted doublet quartic potential is radial and L'(0)=0 for any pure doublet. Nonlinear evolution can nevertheless leak to other modes; no exact invariance asserted. No rotating-wave approximation.

## Executed certificate (local NumPy/SciPy, not CI or experiment)

27 uniform trajectories N=32,64,128, k=N/4 +/-1 and N/4, alpha=2,4,8, beta=1; six same-mean power/random onsite controls; 12 amplitude/phase cases; six additional trajectories for three refinement comparisons; 18 cancellation/offset tests at six (N,k). Total 69 final trajectories including repetitions. Energy drift max 1.2419373307537285e-9, cancellation scan 1.2216875289183804e-9; max refinement difference 1.9511157012958025e-9. Initial cancellation scan failed because exact floating equality treated 3.999999999999999 as different from 4; changed only branch classification tolerance to 1e-12, reran all 18 cases, assertions passed. Numerical consistency checks, not rigorous error intervals.

N=64,k=16,a=.2,phase=.31, alpha=2,4,8: L'(0)=-7.566272e-4,~0,+1.5132544e-3; max normalized L drift .00211875,1.10582e-9,.00397699; leakage beyond pair <3e-14. Matched-mean power profile at alpha=4 gives L drift .0995711 and leakage .322543; random .0307876 and .196241. At alpha=4, near-quarter left neighbor N=32,64,128 leakage .000950593,.000273187,.0000668936; right neighbor .00240137,.000364221,.0000762494. Finite-time maxima, not scaling proof. All six tuned branches waveform error <2.12e-9 and leakage <4e-14; nonquarter ±20% coefficient offsets leakage >1e-5. Quarter detuning modifies within-pair dynamics, not spatial leakage. Derived alpha_star values .3025364356 (32,3),4 (32,8),1.794299158 (32,10),2.171432366 (64,11),2.793130517 (64,19),2.332180820 (128,39). Spectrum remains lattice dispersion, not prime/log frequencies.

Reproduction (executed two scripts combined, original random seed; columns energy drift, measured and predicted initial torque, normalized leakage, normalized action drift, waveform error):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
def run(N,k,alpha,beta,a,phase,profile='uniform',tol=2e-10,T=40):
 j=np.arange(N);th=2*np.pi*k*j/N;c=np.cos(th);s=np.sin(th);m2=1.;K=1.
 assert 0<k<N/2
 if profile=='uniform':u=np.full(N,alpha)
 elif profile=='power':u=alpha*(1+j/N)**2;u*=alpha/u.mean()
 else:u=alpha*rng.uniform(.3,1.7,N);u*=alpha/u.mean()
 w2=m2+4*K*np.sin(np.pi*k/N)**2
 A=(alpha+2*beta+6*beta)/2 if 4*k==N else .75*(alpha+beta*(2*np.sin(np.pi*k/N))**4)
 w=np.sqrt(w2+A*a*a)
 q=a*(c*np.cos(phase)+s*np.sin(phase));v=a*w*(-c*np.sin(phase)+s*np.cos(phase))
 def f(t,z):
  q,v=np.split(z,2);d=np.roll(q,-1)-q;g=K*d+beta*d**3
  return np.r_[v,-m2*q-u*q**3+g-np.roll(g,1)]
 def energy(q,v):
  d=np.roll(q,-1,axis=0)-q
  return np.sum(.5*v*v+.5*m2*q*q+.5*K*d*d+u[:,None]*q**4/4+beta*d**4/4,axis=0)
 z=np.r_[q,v];times=np.linspace(0,T,801)
 sol=solve_ivp(f,(0,T),z,t_eval=times,rtol=tol,atol=tol/50,method='DOP853');assert sol.success
 q,v=np.split(sol.y,2);x,y=2/N*c@q,2/N*s@q;xd,yd=2/N*c@v,2/N*s@v
 L=x*yd-y*xd;E=energy(q,v);relE=max(abs(E/E[0]-1));assert relE<2e-7
 ff=f(0,z)[N:];Ldot=x[0]*(2/N*s@ff)-y[0]*(2/N*c@ff)
 pred=(alpha-4*beta)*x[0]*y[0]*(x[0]**2-y[0]**2) if 4*k==N else 0.
 leak=np.max(np.linalg.norm(q-c[:,None]*x-s[:,None]*y,axis=0)/np.sqrt(N/2)/a)
 drift=max(abs(L/L[0]-1));circ=np.max(abs(q-a*np.cos(th[:,None]-phase-w*times)))/a
 if profile=='uniform':assert abs(Ldot-pred)<1e-11
 if profile=='uniform' and 4*k==N:
  assert leak<1e-8
  if abs(alpha-4*beta)<1e-12:assert drift<1e-7 and circ<1e-7
  else:assert drift>1e-5
 return np.array([relE,Ldot,pred,leak,drift,circ])
rows=[]
for N in [32,64,128]:
 for k in [N//4-1,N//4,N//4+1]:
  for alpha in [2.,4.,8.]:
   d=run(N,k,alpha,1.,.2,.31);rows.append(d);print('uniform',N,k,alpha,d)
for profile in ['power','random']:
 for N in [32,64,128]:
  d=run(N,N//4,4.,1.,.2,.31,profile);rows.append(d);print(profile,N,d)
for a in [.05,.1,.2,.4]:
 for ph in [.13,.31,.57]:
  d=run(64,16,2.,1.,a,ph);rows.append(d);print('amplitude',a,ph,d)
for k in [15,16,17]:
 d=run(64,k,4.,1.,.2,.31,tol=2e-10);e=run(64,k,4.,1.,.2,.31,tol=2e-12)
 assert max(abs(d[1:]-e[1:]))<2e-6;print('refine',k,max(abs(d[1:]-e[1:])))
print('cases',len(rows),'max energy error',max(d[0] for d in rows))
rows=[]
for N,k in [(32,3),(32,8),(32,10),(64,11),(64,19),(128,39)]:
 h=np.pi*k/N;alpha=16*np.sin(h)**3*np.sin(3*h);assert alpha>0
 for fac in [.8,1.,1.2]:
  d=run(N,k,fac*alpha,1.,.2,.31);print('cancel',N,k,fac,alpha,d);rows.append(d)
  if fac==1.:assert d[-1]<1e-7 and d[3]<1e-7
  elif 4*k!=N:assert d[3]>1e-5
print('max energy error',max(d[0] for d in rows))
~~~

Physical protocol: independently calibrate local cubic onsite/bond forces, excite native traveling doublet in a periodic guided mechanical/electrical analog, release drive and record all displacements/velocities, projected L and third-harmonic acceleration. Match harmonic coefficients and mean onsite coefficient in disorder controls. Prepared phase/amplitude and constitutive ratio are inputs, not spontaneous emergence. Damping, higher local forces and long-range interactions can spoil cancellation; transverse stability, continuum scaling, laboratory validation and independent arithmetic selection unestablished. Decision: many-site reciprocal model chosen instead of another wall threshold or product array. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact branch and finite numerical tests. No fundamental discovery or decisive general RH falsification; P1/G1 remain open. No user notification warranted. No old files modified.

RESUME HERE: do not repeat the material sweeps. A new question, only with manager coordination, is whether an autonomous material degree of freedom could enforce the cancellation relation via independently derived energy minimization, rather than externally set it. Require genuinely discriminating observable before any further simulation.