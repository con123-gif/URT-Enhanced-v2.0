# P-Z88 — exact nonlinear regeneration selection rule
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-ring selection rule; P1/G1 OPEN. Manager audit requested via this note. No fundamental discovery or decisive broad falsification notification warranted.

Continuity: root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, ZERO_EXCLUSION Z1/Z2 and BOARD M90 retrieved. P-Z87 exact predecessor commit bfbc741554d61b2424578e98e584cc127b4677dc read with full patch; P-Z86 baseline is 39dddd7ac5aa34f9ce7d4115681ba414959ccc61. M90's distinct lanes preserved: this is microscopic local reciprocal exchange, not its envelope common-pump experiment or broadband mixing. Full historical transcripts and auxiliary notes not exhaustively retrieved. No old files, gates, registry or workflows edited, no schedule change.

## Exact result: nonlinear regeneration is constrained by a spatial/charge symmetry
Use the very same P-Z87 periodic complex two-displacement ring with E=(||p||²+||q||²+||Du||²+||Dv-G(Du)²||²)/2, p=u', q=v', D forward difference, G real. Write X=Du, Y=Dv-GX². Equations u''=-D†(X-2G conj(X)Y), v''=-D†Y. Unit lattice spacing, masses and harmonic stiffness. This is a selected model, not a derived theory of matter. Translation invariance and global phase symmetry u->exp(iθ)u, v->exp(2iθ)v give the exact conserved charge J=Im(sum conj(u)p+2conj(v)q). To verify directly, J'=Im[-<X,X-2G conj(X)Y>-2<Dv,Y>]=Im[-||X||²-2||Y||²]=0 using Dv=Y+GX². Energy conserved by the Hamiltonian equations. Finite-time global existence follows from energy bounding velocities and hence positions on any finite interval (including spatial means).

Let the initial donor support be l,m and receiver support l+m modulo N, including the corresponding velocities; set d=gcd(N,m-l), with gcd(N,0)=N. Define additive subgroup L=d Z/NZ. For all time donor support lies in l+L and receiver support in 2l+L. Proof: D,D† preserve support, multiplication adds Fourier indices, conjugation negates them. X² has support 2l+L, Y has support 2l+L, conj(X)Y has support l+L; the vector field is tangent to these linear subspaces, so uniqueness proves invariance for arbitrary amplitudes and any real coupling. Equivalently the initial data are fixed by the combined translation through N/d sites and inverse phase rotation θ=2πl/d. This exact nonlinear result does not use averaging, linear stability or finite observations.

In particular for equal daughters l=m (the P-Z87 strongest-pump preferred partition), L={0}; only u_l and v_2l can exist at ANY time, despite reciprocal regeneration. For 2l distinct from l and 0 modulo N, no regenerated receiver at half the pump's spatial wave number l can appear. For unequal daughters, all receivers obey j≡2l mod d; the set depends on preparation and can be the entire ring when d=1. Example N=48,l=5,m=9: receiver 7 (half original pump 14) is forbidden; u indices 1 mod4, v indices 2 mod4. Thus exact reversible conversion alone cannot establish a self-replicating universal logarithmic hierarchy in the protected equal-partition sector. It does not exclude other symmetry sectors, externally seeded modes, mode interactions between distinct sectors, or spontaneous symmetry breaking in a thermodynamic/noise limit.

Finite-time robustness: orthogonal Fourier projection P onto the combined sector commutes with the linear spatial operators. On a bounded position/velocity ball for 0<=t<=T, polynomial RHS f is Lipschitz with some finite L_T. Compare trajectory z(t) with the exact invariant trajectory starting at Pz(0). Gronwall gives ||(I-P)z(t)||<=exp(L_T t)||(I-P)z(0)||. Forbidden harmonic mode energy is bounded by max(1,||D||²)|| (I-P)z(t)||²/2. Therefore for fixed T leakage is O(seed amplitude²), not uniform in time and not a nonlinear stability theorem. Initial conditions need not be eigenstates. Forbidden harmonic energy is a diagnostic, not separately conserved physical energy, because the receiver strain includes nonlinear terms.

## Executed local certificate and measurement
NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pz88.py, exit 0. 24 full site-space integrations, N=48, G=.5, receiver amplitude .15, donor initial amplitudes .035 with second phase .3 radians; for equal indices the second assignment replaces the first. Pairs (3,3),(5,9),(3,9), 201 observation points through normalized time 100. Exact-sector runs at two tolerances; flat, inverse-index power and seeded random out-of-sector donor perturbations at amplitudes 1e-5 and 1e-6, fixed phases within each scaling comparison. Maximum forbidden harmonic energy fraction in unseeded sectors 1.734e-28 (floating leakage only); receiver harmonic energy fraction traversed ranges .812–.990, .525–.976, .460–.974 respectively, so nontrivial conversion occurs despite exact support constraint. Seeded maximum leakage at 1e-5 reached 2.9491e-7. Ratios of maximum leakage between amplitudes ranged 99.99992675–100.00603556. Max energy relative error 9.737e-10; max relative charge error 9.730e-10; refined exact-sector energy error <=8.504e-12; max receiver fraction refinement discrepancy 9.590e-10. All programmed assertions passed. No interval certification or laboratory test. The random control uses random amplitudes/phases, not random materials; no long-time seeded stability, generic arbitrary multi-mode state or exact continuum-limit claim. Parameters and window investigator-selected; no arithmetic targets. Physical discriminator: in a calibrated periodic two-polarization converter implementing this coupling, launch a spatially pure pump and its equal daughters, then measure the receiver's half-pump wave number with and without independent weak spatial symmetry breaking. In the ideal invariant sector its signal is identically absent despite depletion/regeneration; finite-time forbidden harmonic energy is at most quadratic in the small seed. Real disorder/boundaries/thermal noise may invalidate the sector. No claim of literature novelty.

## Exact executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import gcd
N=48; j=np.arange(N); G=.5; rng=np.random.default_rng(881205)
D=lambda u:np.roll(u,-1)-u
adj=lambda u:np.roll(u,1)-u
omega=2*abs(np.sin(np.pi*j/N))
F=np.exp(2j*np.pi*np.outer(j,j)/N)
def rhs(t,z):
 u,p,v,q=z.reshape(4,N); X=D(u);Y=D(v)-G*X*X
 return np.r_[p,-adj(X-2*G*X.conj()*Y),q,-adj(Y)]
def E(z):
 u,p,v,q=z.reshape(4,N);X=D(u);Y=D(v)-G*X*X
 return .5*np.sum(abs(p)**2+abs(q)**2+abs(X)**2+abs(Y)**2)
def charge(z):
 u,p,v,q=z.reshape(4,N);return np.imag(np.vdot(u,p)+2*np.vdot(v,q))
def run(l,m,kind,eps,tol):
 d=gcd(N,m-l); uok=(j-l)%d==0; vok=(j-2*l)%d==0
 U=np.zeros(N,complex); V=U.copy(); U[l]=.035; U[m]=.035*np.exp(.3j); V[(l+m)%N]=.15
 if kind!='none':
  bad=np.flatnonzero(~uok); bad=bad[bad!=0]; weights=np.ones(len(bad)) if kind=='flat' else (1/(1+bad.astype(float)) if kind=='power' else rng.uniform(.1,1,len(bad)))
  # fixed seed profiles between amplitudes, including random amplitudes
  local=np.random.default_rng(120+ l); weights=local.uniform(.1,1,len(bad)) if kind=='random' else weights
  U[bad]=eps*weights/np.linalg.norm(weights)*np.exp(1j*local.uniform(0,2*np.pi,len(bad)))
 z0=np.r_[U@F,(1j*omega*U)@F,V@F,(1j*omega*V)@F]
 t=np.linspace(0,100,201); sol=solve_ivp(rhs,(0,100),z0,t_eval=t,method='DOP853',rtol=tol,atol=tol*.01); assert sol.success
 a=np.fft.fft(sol.y.reshape(4,N,-1),axis=1)/N
 harmonic=(abs(a[1])**2+omega[:,None]**2*abs(a[0])**2+abs(a[3])**2+omega[:,None]**2*abs(a[2])**2)
 forbidden=(np.sum(abs(a[1,~uok])**2+omega[~uok,None]**2*abs(a[0,~uok])**2,axis=0)+np.sum(abs(a[3,~vok])**2+omega[~vok,None]**2*abs(a[2,~vok])**2,axis=0))*N/2/E(z0)
 energy=max(abs(np.array([E(z) for z in sol.y.T])/E(z0)-1));ch=max(abs(np.array([charge(z) for z in sol.y.T])-charge(z0)))/abs(charge(z0)); receiver=np.sum(abs(a[3])**2+omega[:,None]**2*abs(a[2])**2,axis=0)*N/2/E(z0)
 print(l,m,kind,eps,tol,'forbidden',max(forbidden),'initial',forbidden[0],'Eerr',energy,'Jerr',ch,'receiver range',min(receiver),max(receiver),flush=True)
 assert energy<2e-7 and ch<2e-7
 if kind=='none':assert max(forbidden)<1e-20
 return max(forbidden),receiver,energy,ch
if __name__=='__main__':
 for l,m in [(3,3),(5,9),(3,9)]:
  a=run(l,m,'none',0,2e-10);b=run(l,m,'none',0,2e-12); print('refinement',max(abs(a[1]-b[1])));assert max(abs(a[1]-b[1]))<1e-6
  for kind in ['flat','power','random']:
   a=run(l,m,kind,1e-5,2e-10);b=run(l,m,kind,1e-6,2e-10); ratio=a[0]/b[0]; print('scale ratio',ratio,flush=True);assert 90<ratio<110
~~~

RESUME HERE: exact symmetry forbids equal-partition regeneration at new receiver subharmonics even at full nonlinearity. Do not keep testing a closed two-mode cascade as universal arithmetic generator. Next test independently generated local symmetry-breaking channels and whether they have a scale-selection law that survives independent changes to amplitude and coupling; distinguish finite seed amplification from spontaneous hierarchy. P1/G1 open. Manager audit requested.
