# P-Z102 — soft reciprocal contact destabilizes an above-gap dark orbit

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped weak-coupling instability and numerical root certificate; P1/G1 OPEN. Manager audit requested. No notification milestone: model-specific rather than independent arithmetic law.

Preflight: read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (relevant opening sections), ZERO_EXCLUSION 9dcabf1b, BOARD 1264e117 latest M104 handoff, and exact P-Z101 commit 15d544bb9a89b2dfeda700987d98bd0ea319c36e. Cathedral CI summary 02:01:41Z run 47594252733 PASS, unrelated to this calculation, physical gates remain open. Full historical conversations and every specialist file not recovered. No old research, board, registry, gates, workflow or schedule edited.

## Exact weak-contact result

Use P-Z101 Hamiltonian and units without changing its reciprocal square contact. Identical resonators w<m, alpha>0, g>0, shared contact beta>0, field gap m>0 and wave speed one. Dark orbit q1=-q2=A exp(i Omega t), A²=(Omega²-w²)/alpha, u=0. Take Omega>m, a=Omega²-w², b=sqrt(2)g, kappa=sqrt(Omega²-m²). In rotating coordinates let z be the symmetric perturbation (delta q1+delta q2)exp(-i Omega t)/sqrt(2), U=delta u exp(-i Omega t). The first-order bright equations are

z''+2i Omega z'+a(z+conj z)+beta b(bz-U(0))=0,
U''+2i Omega U'+(m²-Omega²)U-U_xx+beta(U(0)-bz)delta_0=0.

These follow from differentiating the quartic force; the conjugate term cannot be dropped. The first variations of both conserved H and J vanish on the bright sector (antisymmetric background, zero field), though exact finite perturbations generally change H,J at second order.

Complexify z and conj z independently, likewise U and conj U, with time dependence exp(lambda t). For Re lambda>0 select k_plus/minus=sqrt(m²+(lambda +/- i Omega)²) with Re k>0. Eliminate both fields via decaying solutions U_±(x)=beta b z_± exp(-k_±|x|)/(beta+2k_±). With f(k)=2 beta k/(beta+2k), the exact secular determinant is

D(lambda,b)=[lambda²+2i Omega lambda+a+b² f(k_plus)] [lambda²-2i Omega lambda+a+b² f(k_minus)]-a².

A zero in Re lambda>0 is a genuine exponentially growing finite-energy eigenmode on the whole rail, not a finite-box return; the physical real perturbation follows by pairing conjugate-swapped eigenvectors. At b=0 D=lambda²(lambda²+C), C=2a+4 Omega²; the uncoupled modes have no exponential growth. The zero pair is the focus here, not the high-frequency pair.

The square-root germs near lambda=0 on the outgoing sheet have k_±(0)=±i kappa and derivative Omega/kappa for both. For fixed Omega>m and beta>0 they are analytic near zero. Define F=f(i kappa), F1=(2 beta² Omega/kappa)/(beta+2i kappa)². Expand D with lambda=b y:

D(b y,b)/b²=C y²+2a Re F+b y L+O(b²),
L=2a Re F1+4 Omega Im F.

The remainder is analytic locally in (y,b); Re F>0. At b=0 the roots y=±i v, v=sqrt(2a Re F/C), are simple, so the analytic implicit-function theorem gives

lambda_±=±i b v-b² L/(2C)+O(b³).

Set d0=m²-w²>0. Direct expansion shows L has the sign of

Q=beta²(d0+3 kappa²)+4 kappa²(kappa²-d0).

Indeed L=[4 beta² Omega/(kappa (beta²+4 kappa²)²)]Q. Thus the above-gap dark orbit has an actual growing pair for sufficiently small nonzero b whenever 0<kappa²<d0 and beta²<4 kappa²(d0-kappa²)/(d0+3 kappa²). For Q>0 these two outgoing poles instead move into Re lambda<0 on the continued sheet; they are NOT proved to be physical decaying eigenmodes, nor is the entire orbit proved stable. Q=0 needs higher order; the expansion is not uniform as kappa->0. Instability is compatible with positive lab-frame energy: the rotating constrained quadratic energy can be indefinite, and the orbit supplies energy and charge. This is a radiation-sideband selection mechanism, not a proof of universal non-trapping. It strengthens P-Z101's non-minimization observation by giving a sufficient spectral-instability condition, not a necessary condition for all possible modes.

Prediction: use independently calibrated w,m,beta,g, prepare a dark rotating pair at Omega>m, add small symmetric perturbations with opposite dark-background signs removed. For weak b, measure bright envelope growth and sideband split in physical angular-rate units (restore the common reference rate), expecting Re lambda/b² -> -L/(2C), Im lambda/b -> v. Sweep beta across Q=0 at fixed w,Omega; hold b small. Compare disconnected control, hard contact, and higher detuning kappa²>=d0. The onset inequality is dimensionally consistent in the scaled rail units (beta and kappa are inverse rail lengths with speed one; b carries the port normalization). No zeta frequency, arithmetic weight or prime input. No identification of H(s) with this secular determinant.

## Executed local root certificate

NumPy/SciPy in container: seed 102, m=1; three identical-pair bare-frequency controls w=.6, .6*2**.25 and one uniform random draw in [.45,.8] (=.5059969007515063). These are samples from flat/power/random frequency prescriptions, NOT broadband ensembles or matched-energy statistical comparisons. Three detunings kappa²=.12,.25,.8; two contacts beta=.1,1; four b=.04,.02,.01,.005. 72 root solves. All residual and sign assertions passed; positive roots additionally checked on the physical square-root sheet and with both decay constants having positive real part. At b=.005 maximum relative growth-coefficient error 1.30119965e-4; maximum relative sideband-coefficient error 4.96360721e-5. Flat control at kappa²=.12: beta=.1 lambda=2.540885398159022e-7+0.0007876590212757378i; beta=1 lambda=-8.722512758655806e-6+0.001433137465835494i (continued pole). At kappa²=.8 and beta=.1 the flat pole has real part -3.91654101769126e-9. Disconnected control analytic only. No independent time evolution, nonlinear saturation, high-frequency root exclusion, laboratory measurement or arithmetic spectrum. Parameter choices and root seeds are investigator-selected. Finite tests do not certify global stability or all roots. No fundamental RH physical law or decisive broad falsification.

Replay (executed):
~~~python
import numpy as np
from scipy.optimize import root
m=1.;rng=np.random.default_rng(102)
ws={'flat':.6,'power':.6*2**.25,'random':rng.uniform(.45,.8)}
def branch(w,O,beta,b):
 a=O*O-w*w;k=np.sqrt(O*O-m*m);C=2*a+4*O*O
 f=lambda z:2*beta*z/(beta+2*z)
 fp=f(1j*k);df=2*beta**2*O/k/(beta+2j*k)**2
 L=2*a*df.real+4*O*fp.imag
 v=np.sqrt(2*a*fp.real/C);d=-L/(2*C)
 def det(l):
  kp=1j*k*np.sqrt(1-(l*l+2j*O*l)/k**2)
  km=-1j*k*np.sqrt(1-(l*l-2j*O*l)/k**2)
  return (l*l+2j*O*l+a+b*b*f(kp))*(l*l-2j*O*l+a+b*b*f(km))-a*a
 def eq(x):
  z=det(b*(x[0]+1j*x[1]))/b**2;return [z.real,z.imag]
 sol=root(eq,[b*d,v],tol=1e-10);l=b*complex(*sol.x)
 assert np.linalg.norm(eq(sol.x))<2e-7
 if l.real>0:
  kp=np.sqrt(m*m+(l+1j*O)**2);km=np.sqrt(m*m+(l-1j*O)**2)
  assert min(kp.real,km.real)>0
  assert abs((l*l+2j*O*l+a+b*b*f(kp))*(l*l-2j*O*l+a+b*b*f(km))-a*a)<1e-10
 return l,v,d
errs=[]
for name,w in ws.items():
 for k2 in [.12,.25,.8]:
  O=np.sqrt(1+k2)
  for beta in [.1,1.]:
   for b in [.04,.02,.01,.005]:
    l,v,d=branch(w,O,beta,b)
    assert np.sign(l.real)==np.sign(d)
    if b==.005:
     er=abs(l.real/b**2-d)/abs(d);ei=abs(l.imag/b-v)/v;errs.append([er,ei]);assert er<.015 and ei<.001
     print(name,k2,beta,'w',w,'lambda',l,'d',d,'ratio error',er)
print('max small-b errors',np.max(errs,axis=0))
~~~

RESUME: P1/G1 OPEN. P-Z102 proves a weak-coupling instability region in an above-gap dark rotating state. Next distinguish threshold crossing Q=0 from other high-frequency instabilities and determine whether a conserved-charge radiation trajectory can leave the orbit and approach the gap; choose direct time evolution only if domain/time scales resolve the predicted slow growth. Otherwise use an analytically justified outgoing memory boundary. Do not mistake pole continuation for a stable eigenvalue or claim spontaneous arithmetic spectrum. Manager audit requested via this owned file.
