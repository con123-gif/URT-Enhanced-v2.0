# P-I85 — autonomous source–receiver feedback and outgoing energy partition (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic limit and executed local certificate; manager audit requested. P1/G1 OPEN. Sources: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 1ba824b6 (M85 accepts I84), manuscript 2b612d7a, I84 51fbca6f (commit 9b827bb72413330ccab9653c1eb28d4e64c44a8e), I83 a1fa02fb. Existing CI summary run 47494675010 at 9078225 is not a replay of I85. Manuscript keyword check found prior source-receiver obligation but not this exact calculation. Historical conversations and hundreds of auxiliary records incompletely retrieved; no priority claim.

Native system: autonomous real unit-mass oscillator stiffness H, energy (||p||²+q^T H q)/2. Two full infinite discrete chains a,b with hopping -1 and diagonals 3, Delta+2, respectively; Delta=2.1 is the prescribed optical bottom and lies inside acoustic band [1,5]. Source s, mediator u,v have diagonals Delta; s-u and v-a0 couplings g, u-v coupling D, a0-b0 coupling gf. D>0, f>0. All reciprocal signed elastic couplings, independent of primes; grounded chains as in I84, not the earlier ungrounded mass-redistribution receiver. Strict positive stiffness for sufficiently small g by perturbation of positive g=0 operator when D<Delta (tested profiles satisfy elementary row-sum bounds). Time unit sqrt(M/K), E=omega². Initial q=0, p=e_s; conserved total energy 1/2. No prescribed incident spectrum, no external driving. Receiver placed at the source's lead attachment point; no separation or reflection-free assumption. The shared Delta and mediator balance are chosen and not dynamically generated.

For upper half-plane z, G_a0(z)=1/sqrt((z-3)^2-4), G_b0(z)=1/sqrt((z-Delta-2)^2-4) with branches ~1/z. After attaching receiver, acoustic contact resolvent A=(G_a0^-1-g²f²G_b0)^-1. With delta=z-Delta, U=delta-g²A, B=delta U-D², F=delta B-g²U, source m=B/F. Contact cross-resolvent from s to a is g²D A/F (overall sign immaterial); b contact is gf G_b0 times that. At energies inside both bands let v_a=sqrt(4-(E-3)^2), v_b=sqrt(4-(E-Delta-2)^2). Partial spectral densities associated with outgoing a and b energy are rho_a=v_a|g²D A/F|²/pi and rho_b=g²f²|g²D A/F|²/(pi v_b). Below b edge rho_b=0, and outside a band the first density is zero. The exact ledger -Im m/pi=rho_a+rho_b holds on open bands, excluding poles. These are summed over both directions of each infinite chain. To identify with outgoing energy, use finite-rank scattering relative to decoupled leads plus isolated coordinates: wave operators exist and are complete on absolutely continuous subspace by trace-class scattering theorem; invariance principle transfers to sqrt(H) since positive H. The complex energy coordinate p-i sqrt(H)q evolves unitarily by exp(-it sqrt(H)), and its initial value is e_s. The stationary outgoing scattering transform of e_s is the contact Green amplitude times lead coupling, with free local density -Im G_j0/pi; equivalently the acoustic effective source is G_a0^-1 times its contact amplitude. This gives the two displayed partial densities (stationary resolvent identity/standard finite-rank scattering representation). Real reciprocal H ensures direction-independent total partition for either time sign. Bound-state energy is retained, not counted as emitted; possible finite-g poles require separate treatment. Not a direct time-domain simulation.

Put z=Delta+g^4 w, Im w>0, v0=sqrt(4-(Delta-3)^2). Then g²G_b0 -> -1/(2 sqrt(-w)) with branch positive for w<0 approached from above. Hence A -> A_*(w)=[i v0+f²/(2 sqrt(-w))]^-1. Since B->-D², F/g^4->-D² w+A_*, the scaled source Stieltjes transform tends to M(w)=[w-A_*/D²]^-1. This is a negative-imaginary Herglotz transform as limit of probability transforms. Since iY M(iY)->1, the limiting measure has mass one (standard Stieltjes continuity theorem). For finite real x!=0, the boundary values are continuous with no real poles, since Im A_*<0. At x=0, M is O(|w|^-1/2) for f>0, so no atom. Thus the limit is entirely absolutely continuous. For x>0, A_*=1/[i(v0+f²/(2 sqrt(x)))]; x<0, A_*=1/[i v0+f²/(2 sqrt(-x))]. Limiting total density r=-Im M/pi. Partial densities r_a=v0 |M A_*/D|²/pi and r_b=1_(x>0) f² |M A_*/D|²/(2 pi sqrt(x)). Sum r_a+r_b=r. Their finite-g scaled counterparts converge locally uniformly off x=0. Integrate on compact intervals away from zero and then exhaust R; probability normalization of full source measure and unit limiting total mass imply convergence of each channel's total outgoing energy fraction, with vanishing total bound-state fraction in the g->0 limit. No assumption of separately prepared Cauchy packet. Optical channel fraction P_b(D,f)=integral_0^infinity r_b dx. If f=0, the I84 source Cauchy law is recovered and no optical emission. For f>0, receiver changes the source's leading line shape itself. Energy fraction above Delta is no longer constrained to one half. A measured receiver fraction >1/2 does not violate reciprocal energy conservation, because this is an initially localized source with feedback, not a monochromatic beam incident from one port. No universal RH critical line follows.

Executed local Python/NumPy/SciPy certificate, command OPENBLAS_NUM_THREADS=1 python -W error /tmp/i85.py, exit 0. Twelve profiles, 36 finite-g compact quadratures, 36 limiting full/compact optical or total-side quadratures plus 216 pointwise ledger comparisons (12*3*6); actual adaptive evaluation count not instrumented. Independent control of total normalized limiting density using -Im M vs split contact identities. Maximum ledger error 6.661338147750939e-16, limiting mass error 4.04121180963557e-14, finite-g .03 compact optical fraction error 0.0011073186128948143. All assertions passed. Initial adaptive integration warnings caused by subtracting Delta from E in near-edge optical square root; corrected using exact detuning d=g^4 x and reran with warnings fatal. No certified interval quadrature, no time-domain or hardware replay. Full limiting optical fractions for (D,f): (.6,1) .1436817229; (.9,1) .2053217669; (1.2,1) .2610715038; (.8,phi) .3981457588; (.8,.25) .01311667838; (.8,.5) .05116474718; (.8,2) .5221036072; (.8,4) .8723979986; four random profiles .03932349725,.06256211795,.09185014818,.3223745355. Chosen power-of-two and golden control values, no fitting. Finite-g integration tests compact x in [0,30], not full finite-g outgoing fractions. Numerical full limiting fractions >1/2 are not interval-certified.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import quad
Dlt=2.1; v0=np.sqrt(4-(Dlt-3)**2)
def lead(E,c):
 d=E-c
 return -1j/np.sqrt(4-d*d) if abs(d)<2 else np.sign(d)/np.sqrt(d*d-4)
def calc(x,g,D,f,h=0):
 E=Dlt+g**4*x; d=g**4*x
 A=lead(E,3); B=(-1j/np.sqrt(d*(4-d)) if d>0 else -1/np.sqrt((-d)*(4-d)))
 Ga=1/(1/A-g*g*f*f*B)
 U=d-h-g*g*Ga; b=d*U-D*D; F=d*b-g*g*U
 m=g**4*b/F
 cross=Ga*g*g*D/F
 ra=g**4*abs(cross)**2*(1/A).imag/np.pi
 rb=g**4*abs(cross*g*f)**2*(-B.imag)/np.pi
 return -m.imag/np.pi,ra,rb
def lim(x,D,f):
 if x>0: G=1/(1j*(v0+f*f/(2*np.sqrt(x)))); W=f*f/(2*np.sqrt(x))
 else: G=1/(1j*v0+f*f/(2*np.sqrt(-x))); W=0
 m=1/(x-G/D**2)
 w=abs(m*G/D)**2/np.pi
 return -m.imag/np.pi,w*v0,w*W
def integ(fun,j,sign,R):
 return quad(lambda t: 2*t*fun(sign*t*t)[j],0,np.sqrt(R),epsabs=2e-9,epsrel=2e-8,limit=400)[0]
rng=np.random.default_rng(851205)
profiles=[(.6,1.),(.9,1.),(1.2,1.),(.8,(1+np.sqrt(5))/2)]+[(.8,f) for f in [.25,.5,2,4]]+list(zip(rng.uniform(.5,1.2,4),rng.uniform(.4,2,4)))
err=0;diff=0;normerr=0;result=[]
for D,f in profiles:
 def inf(j,s):return quad(lambda t:2*t*lim(s*t*t,D,f)[j],0,np.inf,epsabs=1e-9,limit=400)[0]
 po=inf(2,1); mass=inf(0,1)+inf(0,-1); normerr=max(normerr,abs(mass-1)); assert abs(mass-1)<1e-7
 R=30; pred=integ(lambda x:lim(x,D,f),2,1,R); vals=[]
 for g in [.12,.06,.03]:
  fun=lambda x:calc(x,g,D,f)
  val=integ(fun,2,1,R); vals.append(val)
  for x in [-25,-2,-.1,.1,2,25]:
   a,b,c=fun(x); err=max(err,abs(a-b-c)); assert min(a,b,c)>=-1e-10
 diff=max(diff,abs(vals[-1]-pred)); result.append((D,f,po,pred,*vals))
print('profiles',len(profiles),'ledger',err,'mass',normerr,'compact error',diff)
for row in result:print(' '.join(f'{x:.10g}' for x in row))
assert err<1e-9 and diff<.003
~~~

Physical discriminator: initialize one oscillator with fixed kinetic energy and no incident wave, independently calibrate optical cutoff and mediator detunings, vary receiver cross coupling f at fixed g. Collect time-integrated outgoing energy in both directions of each lead and residual localized energy; compare against the coupled spectral partition rather than multiplying I84 spectrum by I83 conversion coefficient. Required observation time grows near edge; optical velocity O(g²) and linewidth O(g^4), finite lead return time must be controlled. Next obligation: derive finite separation feedback and scaling with optical propagation distance, test whether alignment survives physically generated detuning rather than a selected common stiffness. Manager audit requested, especially scattering-transform interpretation and limiting no-atom argument. No new arithmetic spectrum, fundamental discovery or decisive broad falsification; prior gates, workflows, schedules unchanged.
