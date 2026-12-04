# PSI58 — 2026-12-04 — calibrated acoustic escape, noncommuting sonic limits

Preflight: root AGENTS.md (a45bff80), openings of docs/RESEARCH_STATE.md (91e1c96f), Cathedral research log (4fccb595), protocol (ca67d897), continuity (61459cfd), manager BOARD.md M68 tail (fac2ab39), SPIRAL_INTERACTIONS.md tail (63cdcb79), and PSI57 full commit diff 051e8834d011a8329e6958ca08aa5a95dba24b00. Previous result: finite-size weak-coupling residue divergence changes with recoil and cancellation order; not the finite-coupling dressed threshold. This extends the same Hamiltonian to independently calibrated acoustic branches, actual branch energy and physical time, rather than repeating susceptibility size sweeps. Full historical transcripts and other auxiliary notes not recovered. No native Cathedral operators claimed; no old gate, queue, registry, workflow or schedule changes.

## Model and exact weak-coupling energy prediction

Take the PSI57 mobile particle, dispersion epsilon(P)=-2J cos(P), and independent harmonic displacement chains labelled b, with masses and lattice spacing and hbar set to 1, spring constants c_b^2, hence acoustic frequencies omega_b(q)=c_b a(q), a(q)=2|sin(q/2)|. The local interaction is D_b times particle-conditioned weighted strain in chain b. Each branch has F_b(q)=sum_j w_bj exp(i q j). Hamiltonian autonomous, momentum conserved modulo 2pi, bounded below by elastic square completion. In fixed total momentum the single-phonon free gap is d_b(q)=a(q)[c_b-2J sign(q) sin(P-q/2)]. Matrix element squared is D_b^2 a(q)|F_b(q)|^2/(2Nc_b), NOT proportional to c_b (strain quantization at changed spring constant). All energies are in common units with J=.5 in numerical work; t is physical time in reciprocal energy units, not log time. Initial state bare particle momentum P and bath vacuum. Coupling is present in the time-independent evolution; this is a prepared bare state, not the interacting ground state.

For fixed finite time t the coefficient of D_b^2 in emitted branch energy in the infinite-ring limit is
B_b(t)=(1/(2pi)) integral_{-pi}^{pi} omega_b(q) a(q)|F_b(q)|^2/(2c_b) t^2 sinc^2(t d_b(q)/2) dq,
where sinc x=sin(x)/x. This is the Dyson first-order amplitude squared (b_q/g_q=(exp(-i d_q t)-1)/d_q in the relative Schrodinger picture). Different branches have orthogonal one-phonon final states and no cross terms at this order. The corresponding impurity bare energy change uses epsilon(P-q)-epsilon(P)=d_b-omega_b in place of omega_b, and the interaction expectation at order D_b^2 is minus the same integral with d_b in place of omega_b, since 2 Re(g* b)=-d_b|b|^2. Their sum vanishes identically. This is a perturbative ledger, not full nonperturbative propagation; take the small coupling coefficient first, continuum limit at fixed time next, large-time asymptotic last. No unlimited finite-D radiation implied.

For 0<P<=pi/2 and 0<c_b<2J sin P, precisely one nonzero root lies in (0,pi):
q*=2(P-arcsin(c_b/(2J))).
The negative branch has no root because sin(P+|q|/2)>=0. The positive root is simple, d'(q*)=a(q*) J cos(P-q*/2). The zero endpoint q=0 has vanishing energy weight O(q^2) and at fixed nonzero detuning contributes zero to B/t in the limit. The usual approximate identity t sinc^2(td/2)/(2pi) -> delta(d) gives the on-shell energy coefficient per time
L_b= a(q*) |F_b(q*)|^2/[2J cos(P-q*/2)]
and the nonzero-shell probability rate coefficient |F_b(q*)|^2/[2c_b J cos(P-q*/2)]. For c_b>2J sin P, B_b/t ->0 by bounded energy integral (d is linear near q=0, no other roots).

### Exact discontinuity at the maximal velocity

At P=pi/2, c_b<2J, L_b=|F_b(q*)|^2/J. If F_b(0)=S nonzero, this tends to S^2/J as c_b increases to 2J. At exactly c_b=2J=c, however, no nonzero shell exists and the gap on the positive branch is d=c a(q)2sin^2(q/4)~c q^3/8. The energy weight omega a/(2c)|F|^2 ~ S^2 q^2/2. Then B_b(t)/t -> 2 S^2/(3c)=S^2/(3J), exactly ONE THIRD of the limit from below. From above the limit is zero. Proof: for q small substitute x=c t q^3/16 in the leading term t S^2 q^2/(4pi) sinc^2(c t q^3/16); q^2 dq=16 dx/(3ct), and integral_0^infty sinc^2 x dx=pi/2. More formally use exact x=t d(q)/2 in a sufficiently small fixed interval; d is increasing there, ratio q^2/d'(q) has finite limit, dominated by a constant times sinc^2 x. Complement away from zero contributes O(1/t), and negative branch similarly since energy weight/d^2 is bounded. Thus the exact sonic value is not the delta-function rule for a simple shell, and the limits in detuning and time do not commute. At a generic P<pi/2, d~J cos(P) q^2 at c=2J sin P; for S nonzero B(t) is proportional to t^(1/2), not t. Hence no general sonic constant.

For F(q)~S(iq)^r, integer r>=0, the cubic gap yields B(t) proportional to t^((3-2r)/3) for r=0,1 (positive finite scaled integral from q=t^(-1/3)u; tail behaves as u^(2r-4), integrable for r=0,1). For r>=2 B(t) is bounded because energy weight/d^2~q^(2r-4) integrable. At generic quadratic threshold r=0 gives t^1/2; r>=1 bounded. For nonzero shell approaching maximal sonic speed, L_b~const*(2J-c_b)^r; for generic P<pi/2 the analogous exponent is 2r+1 because q* is linear in detuning. These are calibrated dispersion/coupling effects, not a prime-generated energy law. No fitted constants.

## Executed experiment and controls

Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 72 critical integrations (2 momenta, 6 patterns, 3 times, 2 resolutions), 96 off-critical integrations (2 momenta, 4 speeds, 6 patterns, 2 resolutions), one additional independent-channel integral. All assertions passed. Max normalized resolution discrepancy 6.43788182356579e-10; max normalized perturbative energy ledger residual 4.3703571758550235e-16. The latter checks implementation of an exact algebraic identity, not independent finite-coupling energy conservation. At J=.5, P=pi/2, c=1, S=1, B(2048)/2048=.66743725394, prediction 2/3. At c=.8, t=1024 ratio 2.00092467260, predicted 2; at c=1.2 ratio .00401723627, predicted limit zero. Critical late slopes from 512 to 2048 for r=0,1,2: .9987293,.3566317,.0219395. Generic P=pi/3 critical slopes .5517583,.0156822,.0030063. Normalized dipole envelope golden/generic power/random critical slopes .3918981,.3918612,.4342880, consistent with finite-time offsets (not precision exponent estimates); no unique golden advantage. At c=.8 and c=1.2 independent branches with single pattern equal D have B/t approximately 2.00092 and .00401724 respectively; opposite local couplings to the SAME field cancel identically, whereas same-speed independent fields with opposite signs at c=.8 yield B_total(1024)=4097.89372949 per common D^2, since probabilities add. This comparison is exact at this order, not a simulated nonlinear mixed bath. The prescribed velocities and weights are calibration/control inputs, not emergent arithmetic or fitted parameters. The code's shell function excludes c>=sin(P), so its zero return is the absence of a nonzero simple shell, not a prediction for the exact threshold (tested separately).

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import simpson
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(581204)
cases=[('single',0,[1]),('dipole',1,[1]),('quadrupole',2,[1]),('golden',1,[1,1/phi]),('power',1,[1,2**(-.7)]),('random',1,rng.uniform(.1,1,4))]
J=.5
def calc(P,c,r,w,t,N):
 q=np.linspace(-np.pi,np.pi,N+1); a=2*abs(np.sin(q/2)); om=c*a
 if P==np.pi/2:
  d=a*((c-1)+np.where(q>=0,2*np.sin(q/4)**2,2*np.cos(q/4)**2))
 else: d=a*(c-np.sign(q)*np.sin(P-q/2))
 w=np.array(w)/sum(w)
 F=np.expm1(1j*q)**r*np.polynomial.polynomial.polyval(np.exp(1j*q),w)
 g2=a*abs(F)**2/(2*c)
 b2=g2*(t*np.sinc(t*d/(2*np.pi)))**2
 fac=1/(2*np.pi)
 E=simpson(om*b2,x=q)*fac
 prob=simpson(b2,x=q)*fac
 kin=simpson((d-om)*b2,x=q)*fac
 interaction=simpson(2*g2*(-2*np.sin(t*d/2)**2)*np.divide(1.,d,out=np.zeros_like(d),where=d!=0),x=q)*fac
 assert abs(E+kin+interaction)<1e-8*max(1,E,abs(kin))
 return E,prob,kin,interaction
def shell(P,c,r,w):
 if c>=np.sin(P): return 0.,0.,0.
 q=2*(P-np.arcsin(c)); a=2*np.sin(q/2)
 w=np.array(w)/sum(w); F=np.expm1(1j*q)**r*np.polynomial.polynomial.polyval(np.exp(1j*q),w)
 rate=abs(F)**2/(c*np.sqrt(1-c*c))
 return q,rate,c*a*rate
max_res=0.;max_ledger=0.;n=0
for P in [np.pi/2,np.pi/3]:
 c=np.sin(P)
 for name,r,w in cases:
  vals=[]
  for t in [128,512,2048]:
   a=np.array(calc(P,c,r,w,t,2**17));b=np.array(calc(P,c,r,w,t,2**18));n+=2
   max_res=max(max_res,np.max(abs(a-b)/np.maximum(1,abs(b))))
   max_ledger=max(max_ledger,abs(b[0]+b[2]+b[3])/max(1,b[0]));vals.append(b[0])
  slope=np.log(vals[-1]/vals[-2])/np.log(4)
  print('critical',P,name,'E',vals,'slope',slope,'rate',vals[-1]/2048)
  if P==np.pi/2 and r==0: assert abs(vals[-1]/2048-2/3)<.025
  if P==np.pi/2 and r==1: assert abs(slope-1/3)<.14
  if P==np.pi/3 and r==0: assert abs(slope-.5)<.1
  if P==np.pi/3 and r>=1: assert abs(slope)<.15
for P in [np.pi/2,np.pi/3]:
 for c in [.65,.8,1.2,1/phi]:
  for name,r,w in cases:
   q,rate,power=shell(P,c,r,w)
   a=np.array(calc(P,c,r,w,1024,2**17));b=np.array(calc(P,c,r,w,1024,2**18));n+=2
   max_res=max(max_res,np.max(abs(a-b)/np.maximum(1,abs(b))))
   max_ledger=max(max_ledger,abs(b[0]+b[2]+b[3])/max(1,b[0]));observed=b[0]/1024
   assert abs(observed-power)<.07*max(1,power)
   if name in ('single','dipole'): print('shell',P,c,name,'q',q,'power',power,'observed',observed)
a=calc(np.pi/2,.8,0,[1],1024,2**18);print('independent opposite forces energy coefficient',2*a[0],'common exact zero')
print('n',n+1,'max_resolution',max_res,'max_ledger',max_ledger)
assert max_res<1e-4 and max_ledger<1e-8
~~~

Physical discriminator: calibrate particle curvature and sound speeds independently in a finite cold lattice, prepare a bare excitation and measure phonon energy resolved by polarization/momentum, extrapolating D to zero at each observation time before extending time; vary the acoustic speed through the maximum particle group velocity and compare with a nonzero-curvature preparation and matched low-q form factors. Exact one-third discontinuity is a model prediction not an experimental result. Finite coupling, dressing, decay of initial state, interaction between fields, and accessible observation window may mask it. Ordinary electron-phonon emission is established physics; no claim of literature novelty (search found standard golden-rule acoustic emission, not independent validation of this particular limit). No independently generated log-prime spectrum or RH-specific critical law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped weak-coupling coefficients and exact model asymptotic; P1/G1 OPEN. No substantial fundamental discovery notification. Manager handoff: a multichannel escape threshold can exhibit a discontinuous flux coefficient due solely to degenerate kinematics, despite no nonzero on-shell mode. Half-power return laws and channel-count arguments cannot identify the physical mechanism without an energy-resolved readout. Next distinct investigation: reciprocal finite-coupling two-branch emission with dynamic mode conversion or an autonomous structured receiver; distinguish threshold rounding from genuine generated frequency hierarchy, avoid further perturbative detuning sweeps. No CI replay, independent audit or lab validation.
