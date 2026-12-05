# P-I86 — propagation phase, delay, and source detuning (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact resolvent and asymptotic prediction; local certificate executed; manager audit requested. P1/G1 OPEN. Sources: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 028cba40602ee97af11c58cb1c79acebed547875 (M86 accepts I85 and assigns finite separation), manuscript 40de6260, I85 8eccb9c1 (commit 1064654ca6dda1f89ff95fbe58783fcda29f6b3d). Latest CI summary 5cbd38cb run 47499591738 f038290 predates this experiment. Prior I85 contact model and I84 fixed mediator detuning retrieved; manuscript search found finite separation as open obligation. Not all auxiliary files or original conversations retrieved; no priority claim.

Physical model: I85 positive real stiffness H_op on two full infinite grounded chains and a three-site source, except optical contact moved to acoustic site L>=0 and mediator v diagonal shifted by h. Acoustic diagonal 3, optical diagonal Delta+2, nearest-neighbor hopping -1, Delta=2.1, source and mediator u diagonal Delta, couplings g,g,D and receiver gf as in I85. Positive for small g uniformly in L by bounded perturbation of g=0 positive operator for 0<D<Delta and sufficiently small |h|. Units reference stiffness/mass, E=omega²; unit source momentum and zero displacements give energy 1/2, no input spectrum. No arithmetic encoded.

For z in upper half plane near Delta, free acoustic Green G=1/sqrt((z-3)^2-4), branch ~1/z, off-diagonal G r^|j| with r=(-z+3+sqrt((z-3)^2-4))/2, |r|<1. Optical local Green B_o=1/sqrt((z-Delta-2)^2-4). Define t=g²f² B_o, R=tG/(1-tG). Rank-one Dyson formula gives source-contact A=G(1+R r^(2L)), remote contact response to unit source J_0=G r^L/(1-tG). Write delta=z-Delta, U=delta-h-g² A, B=delta U-D², F=delta B-g²U. Source Green m=B/F and effective acoustic injection J=g²D/F up to common sign. No reflection-free approximation.

At real E in acoustic band, v=sqrt(4-(E-3)^2), r=e^(ik), E=3-2 cos k. The stationary left and right outgoing amplitudes, up to irrelevant phases, are J A and J G(1+R), respectively (L=0 included). The optical contact response is gf B_o J J_0. Thus partial energy densities rho_a=v |J|² (|A|²+|G(1+R)|²)/(2 pi) and rho_b=(-Im t)|J J_0|²/pi, zero for closed optical band. Their sum equals -Im m/pi by the imaginary resolvent identity or flux conservation; each direction has half the corresponding full-line velocity weight. Use I85 audited finite-rank scattering interpretation for actual outgoing energy. No finite-time ringdown or finite-lead claim.

New scale: let delta=g^4 w, h=g² H (H scalar detuning, not stiffness operator), g^4 L -> ell>=0 and exp(2 i k0 L)->exp(i theta), k0=acos((3-Delta)/2), v0=2 sin k0. Since dk/dE=1/v0, r^(2L)->exp(i theta+2i ell w/v0), locally in upper half plane. In this scaling t->t_*=-f²/(2 sqrt(-w)) with sqrt positive for negative real w, approached from above. G_*=-i/v0, R_*=t_*G_*/(1-t_*G_*). Then
 A_*(w)=G_*[1+R_* exp(i theta+2 i ell w/v0)],
 g^4 m(Delta+g^4 w) -> M(w)=1/[w-(H+A_*(w))/D²].
Here ell is a dimensionless distance in lattice sites times dimensionless g^4; phase delay is in squared-frequency variable. Physical roundtrip group delay in time units is 4 sqrt(Delta) L/v0, because dE/domega=2omega. Product with O(g^4) frequency linewidth is O(g^4 L). A finite separation L already changes theta even for ell=0; at L~g^-4, delay varies across the emitted spectrum, and different phase subsequences give distinct limiting transforms (for f>0). There is no distance-only universal line shape. For finite ell, |R_*|<1 on real x!=0 (including closed optical side), so Im A_*<0 there. At x=0 R_*->-1, A_* finite nonzero imaginary part unless theta=0 mod 2pi; in that case A_*=O(sqrt(-w)) with nonzero leading coefficient for finite f>0, giving at worst O(w^-1/2) in M when H=0. No atom. At imaginary infinity A_* bounded, iY M(iY)->1, so probability limit is entirely absolutely continuous (analytic boundary off zero), and compact exhaustion gives channel fractions as in I85. Partial scaled densities obtained from displayed flux formulas replacing J*g² by M/D up to sign, t by t_*, G by G_*, and r^(2L) by limiting phase; |r^L|=1 on real acoustic band. This argument requires finite ell and convergent phase subsequence, not an arbitrary diverging-distance limit.

Fixed drift obstruction stronger than delay correction: take h fixed nonzero with positive g=0 stiffness, z=Delta+g² w, Im w>0. Then t=O(g), G bounded uniformly on compact upper w sets, |r|<=1 for every L, so A=G+O(g) uniformly for ANY separation L(g). B->-D², F/g²->-D² w+h, and g² m->1/(w-h/D²). This is the Stieltjes transform of a point mass at h/D². Weak convergence implies that the source energy in any fixed window |E-Delta|<=C g^4 tends to zero (apply closed-set bound in g²-scaled variable around 0, disjoint from limiting atom). Propagation cannot compensate a fixed mediator imbalance in this model. This excludes only this architecture, not broader autonomous threshold-locking mechanisms. For h=g²H the shift remains in the scaled response and is not automatically canceled. No RH implication.

Executed local NumPy certificate below, OPENBLAS_NUM_THREADS=1 python /tmp/i86.py, exit 0. 13 profiles, three g, three quadrature/limit evaluations per profile and g; 1,597,440 vectorized density evaluations. Fixed separation, common contact, golden coupling, growing power-law distance, signed drift and four seeded random controls. Exact finite-g and limiting densities integrated over x in [-16,16], not full emitted fractions. Maximum normalized independent directional flux vs source-density residual 3.2246313031083175e-12, max midpoint refinement discrepancy 4.414379450867756e-8, max absolute finite-g vs corresponding phase-dependent limit discrepancy at g=.025 0.0012098771972143263. All assertions passed. At fixed D=.8,f=1,H=0, limiting compact optical fractions for L=0,1,3,8 approximately .184729,.059724,.136792,.112022. At ell=.25, H=0, phase-dependent compact optical predictions for g=.1,.05,.025 are .067387,.167233,.060135; no convergent-phase subsequence was selected, so this is a comparison to the current phase, not proof of oscillation in the limit. For ell=.25, H=+1,-1 at g=.025 corresponding predictions .104015,.019548. Finite g compact mass near .95-.98; do not call compact fraction full transfer. Fixed nonzero h result is analytic only, not numerically tested here. No interval-certified quadrature, hardware validation, time-domain replay or independent CI replay.

Exact replay:
~~~python
import numpy as np
Dlt=2.1; v0=np.sqrt(4-(Dlt-3)**2); k0=np.arccos((3-Dlt)/2)
rng=np.random.default_rng(861205); phi=(1+np.sqrt(5))/2
profiles=[(.8,1.,0,0,0),(.8,1.,0,0,1),(.8,1.,0,0,3),(.8,1.,0,0,8),(.8,phi,0,0,5),(.8,1.,.25,0,-1),(.8,1.,1.,0,-1),(.8,1.,.25,1.,-1),(.8,1.,.25,-1.,-1)]
profiles += [(rng.uniform(.6,1.1),rng.uniform(.6,1.6),rng.uniform(.1,1.),rng.uniform(-1,1),-1) for _ in range(4)]
def calc(x,g,D,f,L,H,limit):
 d=g**4*x; va=np.sqrt(4-(Dlt+d-3)**2); G=-1j/va
 t=np.where(x>0,-1j,-1)*f*f/np.sqrt(abs(x)*(4-d))
 dk=2*np.arctan2(d/2, np.sin(k0)+np.sin(np.arccos((3-Dlt-d)/2)))
 if limit:
  G=-1j/v0;va=v0;t=np.where(x>0,-1j,-1)*f*f/(2*np.sqrt(abs(x)));dk=d/v0
 R=t*G/(1-t*G); phase=np.exp(1j*(np.remainder(2*k0*L,2*np.pi)+2*L*dk)); A=G*(1+R*phase)
 if limit:
  m=1/(x-(H+A)/D**2); J=m/D
 else:
  U=d-g*g*(H+A); B=d*U-D*D; F=d*B-g*g*U; m=g**4*B/F; J=g**4*D/F
 ra=va*abs(J)**2*(abs(A)**2+abs(G*(1+R))**2)/(2*np.pi)
 rb=(-t.imag)*abs(J*G/(1-t*G))**2/np.pi
 return -m.imag/np.pi,ra,rb
maxledger=0; maxref=0; maxasym=0; count=0
for D,f,ell,H,fixed in profiles:
 vals=[]
 for g in [.1,.05,.025]:
  L=fixed if fixed>=0 else round(ell/g**4)
  def integrate(N,lim):
   global maxledger,count
   u=(np.arange(N)+.5)*4/N; x=np.r_[-u*u,u*u]; w=np.tile(2*u*4/N,2)
   a,b,c=calc(x,g,D,f,L,H,lim); count+=len(x)
   maxledger=max(maxledger,np.max(abs(a-b-c)/(1+abs(a))))
   assert np.min(a)>-1e-12 and np.min(b)>=0 and np.min(c)>=0
   return np.array([w@a,w@c])
  a=integrate(4096,False);b=integrate(8192,False);p=integrate(8192,True)
  maxref=max(maxref,np.max(abs(a-b))); vals.append((g,L,*b,*p))
  if g==.025:maxasym=max(maxasym,np.max(abs(b-p)))
 print('profile',D,f,ell,H,fixed,'results',vals)
print('evaluations',count,'ledger',maxledger,'refinement',maxref,'asymptotic',maxasym)
assert maxledger<1e-9 and maxref<.002 and maxasym<.003
~~~

Physical discriminator: prepare localized source kinetic energy, vary receiver position by single lattice steps and then by distances comparable to inverse linewidth, measure directional acoustic and optical outgoing energy spectrum, independently measure dispersion, material stiffness and mediator detuning. Compare spectra in fixed scaled window, not only total energy. Vary fixed mediator offset independently; predict loss of source energy in the near-edge window uniformly in receiver distance in this architecture. Parameters and grounding chosen, no independent physical alignment, no prime statistics. Manager audit requested: directional flux weights, complex phase limit, fixed-drift uniform-in-L statement. Next obligation: derive a separate positive mechanical architecture with a shared structural origin for source resonance and optical edge (rather than another prescribed detuning sweep), and test whether allowed native perturbations split them. Previous research, gates, protected workflows and schedules unchanged. No substantial new fundamental physical discovery or decisive broad falsification.
