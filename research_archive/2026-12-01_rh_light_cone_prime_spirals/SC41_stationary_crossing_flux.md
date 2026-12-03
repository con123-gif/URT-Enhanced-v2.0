# SC41 — invariant crossing-flux law for repeated conservative excursions

2026-12-03, Spiral Computation lane. Preflight: root AGENTS.md; docs/CONTINUITY_PROTOCOL.md, docs/RESEARCH_STATE.md, research protocol (relevant excerpts); BOARD through M38 (blob b0acfa7311558aa69b75f1947d553aaaec4d2fdd); SPIRAL_COMPUTATION.md tail; SC40 full patch at c15613f802951ae1c7cabcdd381bfc0097b54a04. SC40 corrected action excludes ballistic escape, leaves slow exceptional escape open; predicts first-turn maximum at fixed initial partition. SC37 earlier statistical displacement tail is for an earlier Hamiltonian, not this crossing flux. New result concerns the distribution of entire excursions and almost-everywhere recurrence, not another first-turn amplitude sweep. Old queue/CI, full historical conversations and exhaustive peer auxiliary files not retrieved; old assignments superseded. No changes to board (manager owns), workflows, gates or schedule.

## Model and exact derivation

Use SC40 unchanged: N>=3 complex transverse z_i, real receiver u_i, momenta p_i=z_i', r_i=u_i', ring Laplacian L, k>=0,c>0. H=sum[(|p|²+r²)/2+|z|⁴/4+u²|z|²/2]+k z*Lz/2+c² u^T L u/2. All terms nonnegative; c,k fixed, nondimensional model, not a derivation from physical spacetime. H and total planar angular charge conserved. Let U=mean u, v=u-U1; energy ceiling H<=E>0 implies ||v||<=B=sqrt(2E/(c² lambda_2)), bounded momenta and z. Polynomial flow exists globally (bounded velocities on finite intervals). Use full Liouville volume restricted to sublevel H<=E, NOT a fixed charge surface or assertion of ergodicity.

For U>B, change transverse position coordinates to y_i=u_i z_i (two real coordinates each). Jacobian prod_i (U+v_i)^(-2), no momentum change. Use orthonormal receiver mean position x=sqrt(N)U and momentum P=sqrt(N)U', and orthonormal relative position/momentum coordinates v,w. At fixed U the limiting quadratic energy is
H0=(||p||²+||y||²+||w||²+P²+c² v^T L v)/2.
The remaining positive energy is quartic sum |y_i/u_i|^4/4 plus k/2 (y/u)*L(y/u), uniformly O(U^-2) on H0<=E as U->infinity. Since sum v_i=0, U^(2N) prod_i (U+v_i)^(-2)=1+O(U^-2) uniformly on this compact ellipsoid. Thus the section density and crossing flux are asymptotically proportional to U^(-2N), with positive constants. Dominated convergence applies; the boundary H0=E has zero Lebesgue measure. A sandwich between H0<=E and H0<=E-O(U^-2) yields relative O(U^-2) errors for both integrals at fixed E,N,c,k. The marginal Liouville volume in U includes constant sqrt(N) factor. Bounded U region has finite volume by bounded z,p,r,v. Both tails are integrable. Therefore the whole H<=E sublevel has finite nonzero volume invariant under the exact Hamiltonian flow. Poincare recurrence applied to time-one map excludes U(t)-> +/-infinity for Lebesgue-almost every initial state, including slow escape. This does NOT exclude exceptional trajectories (e.g. z=p=0), prove pointwise boundedness, establish ergodicity, or address an exactly fixed charge shell.

Define outgoing flux F(a) across U=a>B by integrating P_+ 1_{H<=E} over transverse coordinates and P (section x=sqrt(N)a; physical normal speed P). Then
F(a)=C(E,N,c) a^(-2N)[1+O(a^-2)], C=int P_+ 1_{H0<=E} d(y,p,v,w,P)>0.
For U>a>B, U''=-sum_i u_i |z_i|²/N<=0, strictly decreasing velocity on each nontrivial interval for z,p not identically zero. A positive excursion crosses any larger level b>a at most once outward. Almost every outgoing crossing returns to a: otherwise U is eventually increasing above a or asymptotes above it; in either case strict concavity and recurrence rule out recurrent motion. More explicitly, a flow box of nonreturning transverse crossings would have positive Liouville volume if the nonreturning flux were positive, contradicting a.e. recurrence; grazing P=0 has zero flux. The inverse argument for almost every outgoing crossing of b traces back to a. Section-to-section Hamiltonian transport preserves flux (Liouville volume of infinitesimal tubes = section flux times elapsed time). Therefore for maximum M of an excursion launched with normalized outgoing flux at a:
Pr(M>=b)=F(b)/F(a), b>=a>B,
lim_{a->infinity} Pr(M/a>=R)=R^(-2N), R>=1 fixed.
Equivalently log(M/a) tends to an exponential distribution of rate 2N, not a discrete golden or prime spacing. Doubling the threshold suppresses crossing flux by 2^(-2N) asymptotically (e.g. N=6 gives 1/4096). This is a dimensional geometric mechanism, not a new universal physical law. The ensemble is flux-weighted, not uniform time sampling, and does not assume trajectory ergodicity. Conditional maximum ratio independent derivation from SC40: in the limiting flux, transverse energy e=(||y||²+||p||²)/2 has radial exponent 2N-1; relative receiver energy exponent N-2; outward mean kinetic K=P²/2 has flat measure P dP=dK; leftover energy has Dirichlet shape 1. Thus (e,K,relative,slack)/E ~ Dirichlet(2N,1,N-1,1). Ratio 1+K/e obeys the same tail because K/e is ratio of independent Gamma(1) and Gamma(2N). SC40 first-turn formula gives M/a->1+K/e for fixed nonsingular initial energy partitions. No primes needed. Positive excursions with z=p=0 are zero-measure.

A second general consequence: outgoing section first-return time (to same outward section) has finite flux-ensemble mean whenever F(a)>0. Flow-tube coordinates until next return inject into the finite energy sublevel up to null sets; integrating time gives mean <= volume(H<=E)/F(a). Section return holds a.e. by recurrence/flow boxes; return map preserves normalized flux. In particular for any q>1, stationarity and Markov give sum_j Pr(tau_j>q^j) <= mean(tau) sum_j q^-j < infinity. Borel-Cantelli excludes eventually sustained geometric growth of consecutive inter-return durations in this stationary ensemble, without independence or mixing. This is NOT a theorem excluding log-spaced Fourier peaks, finite rare runs, specially prepared exceptional states or other Hamiltonians.

Physical discriminator: at fixed total-energy ceiling, independently calibrate N, c, k, measure upward threshold crossings and maximum excursion of each, compare F(b)/F(a) to the conditional excursion tail. Vary N (real phase-space dimension), not spiral constants. The flux weighting matters; recording displacement at random times instead measures a different tail with integrated exponent 2N-1. Adding a quadratic confining term b sum u²/2 yields strict cutoff |U|<=sqrt(2E/(Nb)), a nongolden mechanism control. No measured inputs or calibration to arithmetic. A real device would require validation of the Hamiltonian, preparation measure and detector sampling.

## Executed local certificate

Python/NumPy/Numba in current sandbox. 32 long trajectories (8 paired spatial preparations, two Hamiltonians b=0 and b=.0625, two timesteps, T=240); N=6, k=.7,c=1, same initial receiver field, mean velocity .6, transverse energy 1.5 by exact positive quadratic rescale, zero initial total charge. Golden and scrambled share envelope and temporal phases; nongolden, power, flat and 3 random controls. b>0 control uses identical initial states, hence higher total energy (not a matched-energy comparison); b chosen independently, not a fit. Count upward U=0 crossings (not high-threshold ensemble) and exploratory slope of log consecutive intervals against return index, no significance claim. Chaotic long-run counts are not timestep converged: e.g. gold b=0 coarse/fine counts 8/17, median intervals 23.74987/10.33101; scramble 4/6, 60.04097/29.07269. Fine b=0 slopes gold .009814, scramble -.156560, nongold -.348905, power .105740, flat -.088382, random0 -.073113, random1 -.248086, random2 -.122897. Fine b>0 slopes all negative (-.074785 to -.003689). Coarse/fine disagreement prohibits interpreting these as reliable long-run statistics, let alone a spectrum. Largest sampled energy drift among long runs .000146254, charge drift 3.864e-14. A small energy error does not certify phase accuracy. This is a negative/inconclusive numerical phase-coherence diagnostic, not a decisive test of all logarithmic spectra.

Independent flux integration: 100000 iid quadratic-flux proposals each for N=3,6,12 (300000 total), reused across four U levels. Weighted integrand w=prod(U/u)^2 times indicator that positive quartic/hopping correction <= slack; exact importance representation at U>B, no fitted scaling. Means (Monte Carlo standard errors, not systematic bounds):
N=3 U=4,8,16,32: .78283743(.00131635), .93772083(.00077054), .98422472(.00039726), .99576442(.00020693).
N=6: .61299578(.00155947), .88036065(.00103656), .96776004(.00056375), .99195861(.00028505).
N=12: .37603841(.00155683), .77604959(.00133314), .93870896(.00076626), .98462929(.00039299).
Scaled flux ratios 2^(2N) F(32)/F(16): 1.01172466 +/- .00035007, 1.02500472 +/- .00051939, 1.04891860 +/- .00074690 respectively; +/- one paired MC SE. Finite-threshold corrections remain larger than sampling errors, as predicted. Limiting Dirichlet maximum tail at R=1.05,1.1,1.2: N=3 observed .74497,.56383,.33438 vs .7462154,.5644739,.3348980; N=6 .55794,.31811,.11176 vs .5568374,.3186308,.1121567; N=12 .31232,.10356,.01334 vs .3100679,.1015256,.0125791. All within 5 sample SE plus .0001 (largest ~2.11 SE). These are independently generated statistical model samples, not physical data.

72 short excursion trajectories (3 N x 2 U x 6 accepted proposals x 2 dt); picked first six accepted within specified energy partition window, not independent normalized weighted flux draws; this tests SC40's individual prediction, not empirical excursion-tail frequency. At U=8 and 16 mean/max absolute excursion-ratio errors: N3 .00403253/.01188583 and .00100889/.00302121; N6 .00237738/.00338170 and .00063118/.00110050; N12 .00106938/.00157941 and .00031733/.00047297. Max coarse/fine excursion difference .000172015, max fine energy drift .000053024. All executed assertions succeeded; no independent CI, audit or physical validation. No claim of rigorous numerical integration bounds. No claim that an arbitrarily chosen trajectory samples the flux ensemble.

Exact executed script:
~~~python
import numpy as np
from numba import njit
@njit
def lap(x):return 2*x-np.roll(x,1)-np.roll(x,-1)
@njit
def force(z,u,b):return -(np.abs(z)**2+u*u)*z-.7*lap(z),-lap(u)-np.abs(z)**2*u-b*u
@njit
def energy(z,p,u,r,b):return np.sum((np.abs(p)**2+r*r+u*u*np.abs(z)**2+b*u*u)/2+np.abs(z)**4/4)+.35*np.sum(np.abs(np.roll(z,-1)-z)**2)+.5*np.sum((np.roll(u,-1)-u)**2)
@njit
def run(z,p,u,r,b,dt,T):
 z=z.copy();p=p.copy();u=u.copy();r=r.copy();E=energy(z,p,u,r,b);J=np.sum(np.imag(np.conj(z)*p));prev=np.mean(u);dr=0.;jd=0.;mx=abs(prev);events=[]
 f,g=force(z,u,b)
 for it in range(round(T/dt)):
  p+=dt/2*f;r+=dt/2*g;z+=dt*p;u+=dt*r;f,g=force(z,u,b);p+=dt/2*f;r+=dt/2*g
  m=np.mean(u)
  if prev<0 and m>=0:events.append((it+1)*dt-dt-dt*prev/(m-prev))
  prev=m;mx=max(mx,abs(m))
  if it%100==0 or it==round(T/dt)-1:
   dr=max(dr,abs(energy(z,p,u,r,b)/E-1));jd=max(jd,abs(np.sum(np.imag(np.conj(z)*p))-J))
 return np.array(events),dr,jd,mx

def repeated():
 N=6;j=np.arange(N);phi=(1+np.sqrt(5))/2; rng=np.random.default_rng(41);eta=rng.uniform(0,2*np.pi,N);u=4+.3*np.cos(2*np.pi*j/N)+.15*np.sin(6*np.pi*j/N);r=.6+.2*np.sin(4*np.pi*j/N)+.1*np.cos(6*np.pi*j/N);e0=1.5
 patterns={'gold':(phi**(-j/(N-1)),2*np.pi*j/phi**2),'scramble':(phi**(-j/(N-1)),rng.permutation(2*np.pi*j/phi**2)),'nongold':(1.7**(-j/(N-1)),2*np.pi*j/1.7**2),'power':((1+j/N)**(-1),2*np.pi*j/3),'flat':(np.ones(N),np.zeros(N))}
 for i in range(3):patterns['random'+str(i)]=(rng.uniform(.7,1.3,N),rng.uniform(0,2*np.pi,N))
 for name,(a,phase) in patterns.items():
  a=a/np.linalg.norm(a);z=a*np.cos(eta)*np.exp(1j*phase)/u;p=a*np.sin(eta)*np.exp(1j*phase)
  q=np.abs(z)**2;h2=np.sum((np.abs(p)**2+u*u*q)/2)+.35*np.sum(np.abs(np.roll(z,-1)-z)**2);h4=np.sum(q*q)/4
  x=2*e0/(h2+np.sqrt(h2*h2+4*h4*e0));z*=np.sqrt(x);p*=np.sqrt(x)
  for b in [0.,.0625]:
   for dt in [.004,.002]:
    events,dr,jd,mx=run(z,p,u,r,b,dt,240.);d=np.diff(events)
    slope=np.polyfit(np.arange(len(d)),np.log(d),1)[0] if len(d)>=3 else np.nan
    print('repeat',name,b,dt,len(events),np.median(d) if len(d) else np.nan,slope,dr,jd,mx,flush=True);assert dr<.003 and jd<1e-9

def flux():
 rng=np.random.default_rng(410);M=100000
 for N in [3,6,12]:
  d=rng.dirichlet([2*N,N-1,1,1],M)
  T=rng.normal(size=(M,4*N));T*=np.sqrt(2*d[:,0]/np.sum(T*T,axis=1))[:,None]
  y=T[:,:N]+1j*T[:,N:2*N];p=T[:,2*N:3*N]+1j*T[:,3*N:]
  L=2*np.eye(N)-np.roll(np.eye(N),1,axis=1)-np.roll(np.eye(N),-1,axis=1);lam,B=np.linalg.eigh(L);B=B[:,1:];lam=lam[1:]
  V=rng.normal(size=(M,2*N-2));V*=np.sqrt(2*d[:,1]/np.sum(V*V,axis=1))[:,None]
  v=(V[:,:N-1]/np.sqrt(lam))@B.T;rr=V[:,N-1:]@B.T+np.sqrt(2*d[:,2]/N)[:,None]
  ratio=1+d[:,2]/d[:,0]
  for a in [1.05,1.1,1.2]:
   obs=np.mean(ratio>=a);pred=a**(-2*N);se=np.sqrt(obs*(1-obs)/M);print('tail',N,a,obs,pred,se,flush=True);assert abs(obs-pred)<5*se+.0001
  ws=[]
  for U in [4.,8.,16.,32.]:
   u=U+v;assert np.min(u)>0;z=y/u
   extra=np.sum(np.abs(z)**4,axis=1)/4+.35*np.sum(np.abs(np.roll(z,-1,axis=1)-z)**2,axis=1)
   w=np.prod((U/u)**2,axis=1)*(extra<=d[:,3]);ws.append(w)
   print('flux',N,U,w.mean(),w.std(ddof=1)/np.sqrt(M),flush=True)
   if U in [8.,16.]:
    ids=np.flatnonzero((w>0)&(d[:,0]>.15)&(d[:,2]>.015)&(d[:,2]<.4))[:6];errs=[];ref=[];dr=[]
    for j in ids:
     Tend=1.5*U*np.sqrt(2*d[j,2]*N)/d[j,0];args=(z[j],p[j],u[j],rr[j],0.)
     a=run(*args,.02/U,Tend);b=run(*args,.01/U,Tend);target=1+d[j,2]/(d[j,0]+extra[j]);errs.append(abs(b[3]/U-target));ref.append(abs(a[3]-b[3])/U);dr.append(b[1])
    print('excursion',N,U,len(errs),np.mean(errs),max(errs),max(ref),max(dr),flush=True);assert max(dr)<.001
  for j in range(3):
   a,b=ws[j:j+2];rat=b.mean()/a.mean();se=np.std(b-rat*a,ddof=1)/np.sqrt(M)/a.mean();print('scaledratio',N,4*2**j,rat,se,flush=True)
  assert abs(ws[-1].mean()-1)<.03
if __name__=='__main__':
 repeated();flux()
~~~

## Manager handoff / RESUME HERE

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Liouville/flux results, independent audit requested (in particular section recurrence and finite mean). Long trajectory diagnostics INCONCLUSIVE due to timestep sensitivity; do not promote as discovery. P1/G1 OPEN. Results do not identify arithmetic or zeta modes. This closes the particular proposed stationary geometric return-duration growth mechanism almost everywhere, not log frequency spectra generally. No user-facing discovery notification warranted. No further repeated-return scans: next examine independently generated multiplicative phase transport in a conservative interacting wave network, specifically whether a hierarchy of relaxation or propagation lengths exists without preparing it in the initial state. Check board and other lanes first; no duplication of scattering separatrix, prime-geometry periodic orbits or cone-energy rotor work. Seek independent scale and frequency observables and generic randomized controls. No old research or schedules changed.
