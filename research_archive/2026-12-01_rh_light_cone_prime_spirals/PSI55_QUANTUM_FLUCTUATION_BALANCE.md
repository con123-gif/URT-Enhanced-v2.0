# PSI55 — 2026-12-04 — operator-level signed balance versus zero-mean quantum fluctuations

Preflight: root AGENTS, continuity protocol, research state/log/protocol openings, manager BOARD tail M64, owned SPIRAL_INTERACTIONS tail, PSI54 (blob 4627f620eccf3424998412cc8172708dbe813ca2), PSI31 and PSI44 dynamic compact mode read. Prior PSI54 commit hash quoted in previous chat was truncated and failed lookup; recovered exact branch file instead. Dedicated AGENTS absent. Full older conversation and peer histories not recovered. M64 retains microscopic mediator lane. This extends PSI54 threshold transparency to inelastic oscillator scattering, not PSI31's bound-state threshold or PSI44's classical moving compact state. Related prior art: quantum motional waveguide scattering, https://doi.org/10.1103/PhysRevA.102.013726 (2020); not a priority claim. No old archive/gate/workflow/schedule edits.

## Conservative model
Infinite main chain hopping -J, onsite 0, semi-infinite receiver hopping -J onsite -J. An internal quantized oscillator with energy Omega N, X=a+a† dimensionless. One wave excitation, Hamiltonian in units J; t units hbar/J, Omega in units J, oscillator zero point removed. Main contact at adjacent sites 0,1, orthonormal contact vectors e=(1,1)/sqrt(2), o=(1,-1)/sqrt(2). Coupling from main to receiver endpoint is C=(gI+hX)<o|+eps X<e|, with its Hermitian conjugate. Real g,h,eps independently chosen controls, no fitted or arithmetic data. This is local cubic oscillator-wave interaction (not a full electromagnetic material derivation). Total wave number and Hamiltonian conserved, oscillator energy changes in inelastic scattering. In infinite oscillator space the linear X perturbation is infinitesimally N-bounded, so the full self-adjoint Hamiltonian is bounded below by completing the oscillator square or using relative form bounds. A constant carrier shift of the conserved wave number makes energies positive. Lattice is fixed, not a free momentum-conserving recoil model.

Two physically distinct controls have identical vacuum mean signed coupling g<o|. (A) eps=0, h!=0: even spatial modes decouple for every oscillator state, exactly, since <o|uniform>=0; reflection about midpoint with receiver sign reversal is a symmetry. (B) h=0, eps!=0: combined symmetry reflection with receiver sign reversal AND oscillator parity (-1)^N is still exact, but even main vacuum waves couple to receiver one-phonon states. Thus mean signed balance and even existence of a full combined parity are insufficient: the dark condition must hold on the accessible joint channels, not merely the oscillator expectation. This is not spontaneous selection of a spatial parity, which remains a microscopic design premise.

## Exact threshold calculation in finite oscillator truncation
Incoming main vacuum momentum k>0, E=-2 cos k. Assume 0<Omega<1, k small enough that n>=1 main channels are closed and receiver n=0,1 open; avoid exact receiver thresholds n Omega=1. Let s(x) be the retarded surface Green function of a unit hopping chain: (x-i sqrt(4-x²))/2 for |x|<2, 2/(x+sgn(x)sqrt(x²-4)) outside. Q_n=s(E-n Omega+1), main finite-region inverse outgoing G_n has diagonal E-n Omega-s(E-n Omega), offdiag +1. Define M=direct sum of these 2x2 inverse blocks; Q diagonal; A=M-C^T Q C. With source b_00=2i sin k, u=A^-1 b, receiver endpoint w=Q C u. Exact flux amplitudes r=u_00-1, t=u_01 exp(-ik); L_n=-Im Q_n |(C u)_n|²/sin k. Thus |r|²+|t|²+sum L_n=1. Multiplying each channel fraction by total incoming physical energy (carrier+E) gives the total-energy current, split in receiver n into wave energy carrier+E-n Omega and oscillator energy n Omega per scattering event. Oscillator is local, so its deposited energy is not a propagating current. No separate independent experimental energy check. Local spectral density of |0,0> is -Im(A^-1)_00/pi. No main inelastic channels in this threshold window; receiver closed channels carry no flux.

Free main projected retarded contact functions B_e=(1+exp(ik))/(2i sin k)=-i/k+O(1), B_o=(1-exp(ik))/(2i sin k)=-1/2+O(k); incident overlaps F_e=(1+exp(ik))/sqrt(2), F_o=(1-exp(ik))/sqrt(2). For case A the Schur complement after eliminating receiver and higher main oscillator channels is scalar on o (on main vacuum). Provided this reduced self-energy is finite and there is no threshold resonance in the odd subproblem, F_o=O(k), r=O(k), t=1+O(k), all open L_n=O(k) and the scaled local vacuum DOS 2 pi sin(k) rho->1. Nonzero inelastic coefficient occurs generically, not by forcing phases. At sufficiently weak couplings and finite cutoff, regularity follows from continuity and a Neumann series because all eliminated main channels have a gap and receiver endpoint functions are bounded. Exact decoupling of even spatial sector holds also without truncation; no general infinite-oscillator asymptotic claimed.

Case B separates elastic even/odd by combined parity. After eliminating the closed main channels and the receiver, the elastic even self-energy is eps² times the dressed receiver n=1 diagonal resolvent. At eps=0 this equals
A0=Q_1/(1-g² Q_1 B_o(-2-Omega)),
B_o(x)=s(x)/(1-s(x)).
Q_1 is open, B_o real, so Im A0<0, specifically Im Q_1/|1-g²Q_1 B_o|². For each fixed finite oscillator cutoff >=1, analyticity near eps=0 and E=-2 follows by block inversion of uncoupled phonon sectors at eps=0 provided no closed-sector pole. This holds for the small g controls here: B_e of the eliminated main channels is finite, only odd couples when eps=0, |B_o|<=1/2 at x<=-2 and |Q|<=1; g²/2<1. Consequently a_e=eps²(A0+o(1)) near (k,eps)=(0,0), with strictly negative imaginary part for small fixed nonzero eps. The odd self-energy stays finite. The even rank-one amplitude is a_e F_e²/(2i sin k(1-a_e B_e)), and its transmission contribution replaces F_e² by |F_e|². Therefore at fixed sufficiently small eps!=0, k->0 gives r->-1, t->0, scaled vacuum DOS->0 and receiver leakage->0 (reflective, not transparent). For k=c eps², c>0 fixed,
r_c=-i A0/(c+i A0), t_c=1+r_c,
L_c=1-|r_c|²-|t_c|² = -2c Im A0/|c+i A0|².
At leading order L_c is entirely receiver n=1 (inelastic), since at eps=0 the dressed sector n=1 has no coupling to other phonon numbers. The scaled local vacuum DOS tends to Re(t_c). Thus even with exactly zero mean imbalance the crossover energy is J O(eps^4), due to fluctuations coupling into a physically distinguishable channel. The formula is a finite-cutoff analytic result, not a uniform infinite-channel theorem. The ordinary half-power DOS singularity is present in A; its loss in B cannot be interpreted as a universal critical exponent. No prime data or frequency law emerges.

## Numerical certificate
Local Python/NumPy, OPENBLAS_NUM_THREADS=1. 15 static/odd/even controls (prepared golden ratio, generic power-law, four matched seeded random pairs), four incident k values at oscillator cutoffs 12 and 20, plus 9 joint scaling points, 129 evaluations. Independent full block vs eliminated solve, norm flux ledger. Initial run failed conservation tolerance 1e-7 (3.3205e-7), traced to cancellation computing the open-channel surface self-energy from E near edge; replaced vacuum diagonal by exact -exp(-ik) and reran whole experiment, all assertions passed. Final max independent amplitude discrepancy 1.4991864592997046e-12, max flux conservation residual 3.5149660959632456e-13, max cut difference in reported observables 0 at displayed floating precision (not a rigorous infinite cutoff estimate), max joint limit discrepancy at eps=.003 8.96912966801553e-6. At k=.00008, g=.25, Omega=.35, h or eps=.18: odd fluct T=.999996566182, inelastic L=1.0936564684e-6, scaled DOS=1.00000171699; even fluct R=.996361788713, T=5.5913778496e-6, inelastic L=.00363030310269, scaled DOS=.00182178632108. At c=1 and eps=.003 predicted L=.428227375457, measured .428229219625, inelastic .428228968449. Golden and generic controls show the same effect. Exact executed script follows.

~~~python
import numpy as np
from numpy.linalg import solve, inv
rng=np.random.default_rng(551204)
phi=(1+np.sqrt(5))/2
ve=np.array([1.,1.])/np.sqrt(2); vo=np.array([1.,-1.])/np.sqrt(2)
def surf(x):
 if abs(x)<2: return (x-1j*np.sqrt(4-x*x))/2
 return 2/(x+np.copysign(np.sqrt(x*x-4),x))
def calc(k,O,g,h,eps,N):
 E=-2*np.cos(k); s=np.sin(k); n=np.arange(N+1); d=len(n)
 X=np.diag(np.sqrt(n[1:]),1); X+=X.T
 C=np.kron(g*np.eye(d)+h*X,vo[:,None].T)+np.kron(eps*X,ve[:,None].T)
 # C maps main two sites for each phonon to receiver endpoint per phonon
 Q=np.array([surf(E-j*O+1) for j in n]); q=np.array([surf(E-j*O) for j in n]);
 # use q=-exp(ik) in open band, main inverse outgoing block
 M=np.zeros((2*d,2*d),complex)
 for j in n:
  M[2*j:2*j+2,2*j:2*j+2]=[[E-j*O-q[j],1],[1,E-j*O-q[j]]]
 M[0,0]=M[1,1]=-np.exp(-1j*k)
 # left source: 2 i sin(k), because incoming amplitude 1 at site 0
 b=np.zeros(2*d,complex);b[0]=2j*s
 A=M-C.T@(Q[:,None]*C)
 u=solve(A,b); w=Q*(C@u)
 r=u[0]-1;t=u[1]*np.exp(-1j*k)
 L=-Q.imag*abs(C@u)**2/s
 dos=-inv(A)[0,0].imag*2*s
 # independent full coupled matrix with explicit receiver endpoint unknowns
 z=solve(np.block([[M,-C.T],[-C,np.diag(1/Q)]]),np.r_[b,np.zeros(d)])
 err=max(np.max(abs(z[:2*d]-u)),np.max(abs(z[2*d:]-w)))
 cons=abs(abs(r)**2+abs(t)**2+sum(L)-1)
 return np.array([r,t,sum(L),sum(L[1:]),dos,err,cons],complex),L

def Bodd(E):
 q=surf(E); return q/(1-q) # free projected inverse (E-q-1)^-1 = 1/(1/q-1)
# symmetry preserving vs zero-mean breaking; all open receiver sidebands measured
models=[('static',.35,.25,0,0),('odd fluct',.35,.25,.18,0),('golden odd',.35,.25,.25/phi,0),('power odd',.35,.25,.25/2**.7,0),('even fluct',.35,.25,0,.18),('golden even',.35,.25,0,.25/phi),('power even',.35,.25,0,.25/2**.7)]
for j in range(4):
 O=rng.uniform(.26,.43);g=rng.uniform(.16,.3);h=rng.uniform(.08,.2);models.extend([(f'random odd {j}',O,g,h,0),(f'random even {j}',O,g,0,h)])
count=0; maxerr=maxcons=maxcut=0
for name,O,g,h,eps in models:
 vals=[]
 for k in [.01,.002,.0004,.00008]:
  z,L=calc(k,O,g,h,eps,12);zz,_=calc(k,O,g,h,eps,20);count+=2
  maxcut=max(maxcut,max(abs(z[:5]-zz[:5])));maxerr=max(maxerr,z[5].real,zz[5].real);maxcons=max(maxcons,z[6].real,zz[6].real);vals.append(zz)
 if eps==0:
  assert abs(vals[-1][1]-1)<.002 and abs(vals[-1][4]-1)<.002
  if h: assert abs((vals[-1][3]/vals[-2][3]).real-.2)<.002
 else:
  assert abs(vals[-1][0]+1)<.05 and abs(vals[-1][1])<.05 and abs(vals[-1][4])<.05
  assert abs((vals[-1][3]/vals[-2][3]).real-.2)<.025
 print(name, 'R,T,L,Linel,DOS',abs(zz[0])**2,abs(zz[1])**2,*zz[2:5].real)
# threshold A_e computed before looking at scattering: n1 receiver with g to closed main odd n1
O=.35;g=.25;Q=surf(-2-O+1);A0=Q/(1-g*g*Q*Bodd(-2-O)); print('A0',A0)
maxjoint=0
for c in [.1,1,10]:
 r0=-1j*A0/(c+1j*A0);t0=1+r0;L0=1-abs(r0)**2-abs(t0)**2
 for eps in [.03,.01,.003]:
  z,L=calc(c*eps**2,O,g,0,eps,20); count+=1; maxerr=max(maxerr,z[5].real);maxcons=max(maxcons,z[6].real)
  er=max(abs(z[0]-r0),abs(z[1]-t0),abs(z[2]-L0),abs(z[3]-L0),abs(z[4]-t0.real))
  if eps==.003: maxjoint=max(maxjoint,er);assert er<.003
 print('c',c,'pred L',L0,'actual',z[2].real,'inelastic',z[3].real,'err',er)
print('count,maxerr,maxcons,maxcut,maxjoint',count,maxerr,maxcons,maxcut,maxjoint)
assert maxerr<1e-7 and maxcons<1e-7 and maxcut<1e-6
~~~

Physical discriminator: independently calibrate differential and common-mode modulation matrix elements of a local vibrating coupler, measure low-k complex reflection/transmission, sideband-resolved receiver spectrum and local spectral response, keeping oscillator vacuum preparation and gap fixed. Compare equal-mean coupling with differential vs common-mode fluctuations. Optical/phonon energy split, finite linewidth, oscillator thermal state, finite leads and nonlocal interactions could change the prediction. No lab, CI or independent replay. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-channel scoped threshold and numerical certificate; P1/G1 open. No substantial fundamental discovery or decisive falsification of RH-as-physics.

Manager handoff: combined parity and mean signed balance do not imply threshold protection once the accessible environmental states distinguish the final channels. This is a conventional inelastic symmetry-selection mechanism; do not promote to a new natural law. Next distinct question: a genuinely gapless dynamical mediator with independently determined spectral density, where the finite gap used to eliminate higher main channels vanishes; test whether operator-level protection still fixes a physically measurable half-power law or whether infrared emission changes it. Check existing PSI and SC records for overlap; no further prepared-weight sweeps. 
