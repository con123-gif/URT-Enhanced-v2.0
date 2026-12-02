# PS11 — 2026-12-02: massive scalar vacuum backreaction does not universally select the arithmetic twist

Status: exact conditional model comparison, internal numerical certificate executed; physical identification pending, P1 OPEN. Manager audit requested. No claim of a new fundamental law, RH result, or measured laboratory force. No routine notification.

Continuity: fetched AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md (blob 7b17a2e90ceea8d3722d742a3ea8949e73d852e7), SCATTERING_PS8.md and SCATTERING_PS10.md (commit 4f43cea141eac890c50725160f09a071a9570730). Board still lists the earlier PS8 experiment, now completed; PS10 explicitly calls for genuine global-gluing wave-induced force. Prior notes unchanged. The user redirects this separate physics-first lane, so no old Cathedral queue, state or protected workflows edited. Full older chat and Cathedral-specific ledgers not reread. PS8 was a classical prepared single-mode cavity; this is a different physical mechanism, the vacuum energy of the full free scalar on the matched punctured-torus family.

## Model, units, and exact result

Take the PS10 complete hyperbolic one-cusp torus X_q, curvature -1/ell^2, area 2 pi ell^2, with A=[[2,1],[1,1]], B=[[2,-1],[-1,1]], B_q=B A^q, h=acosh(3/2). Twist q is dimensionless modulo 1 on unmarked surfaces. Same cusp geometry and topology, no primes/zeta input to the field Hamiltonian; the baseline gluing is deliberately arithmetic, not emergent. Consider one real, minimally coupled, massive scalar with positive-frequency operator (c/ell) sqrt(D_q+m^2), D_q the nonnegative dimensionless scalar Laplacian, m=ell times the inverse Compton length (for a relativistic particle m=mass*c*ell/hbar). m>0 is a physical tunable test parameter, not a fitted fundamental constant. The static classical field energy is positive; the original continuous spectral threshold of D_q is 1/4, while the massive physical wave cutoff is (c/ell)*sqrt(m^2+1/4). No inference to resonance pole widths or RH.

A bare sum of zero-point frequencies on this open manifold is not defined. Use a matched-cusp relative vacuum energy, with the same local counterterms and reference cusp for all q. Its geometry-dependent part V(q) in units hbar*c/ell is obtained from the hyperbolic part of the regularized heat trace (Jorgenson–Lundelius, Definition 1.2 and Theorem 1.3, p.642, https://ems.press/content/serial-article-files/42786 ; DOI 10.1007/S000140050039, formula checked against page image). Equal area and cusp number cancel the identity and reference-cusp parts in differences. In particular the continuum scattering density is included through the regularized trace; the discrete cusp eigenvalues alone would not give this functional. This assumes the matched-cusp renormalization and no extra twist-dependent mechanical or material energy.

For u>0, H_q(u) = exp(-u/4)/sqrt(16 pi u) * sum_[g] sum_(n>=1) L_g/sinh(n L_g/2) exp(-(n L_g)^2/(4u)). Primitive conjugacy classes [g] are oriented (both inverse classes counted); L_g is the dimensionless primitive closed geodesic length. The standard positive square-root difference identity sqrt(a)-sqrt(b) = -1/(2 sqrt(pi)) integral_0^infty u^(-3/2)(exp(-au)-exp(-bu)) du gives

V(q)-V(0) = -1/(4 sqrt(pi)) integral_0^infty u^(-3/2) exp(-m^2 u) [H_q(u)-H_0(u)] du.

Write M=sqrt(m^2+1/4). The integral for each positive orbit term converges and equals integral u^(-2)exp(-M^2 u-(nL)^2/(4u)) du = 4M/(nL) K_1(M nL). Thus (up to a q-independent constant)

V(q) = -M/(4 pi) sum_[g] sum_(n>=1) K_1(M n L_g)/(n sinh(n L_g/2)).

Absolute convergence for M>1/2 follows from the exponential geodesic growth upper bound O(exp(R)) on each fixed finite-area surface, a positive systole, and K_1(x)=O(x^(-1/2)exp(-x)) for x large; grouping repeats does not worsen the exponential rate. Equivalently this is the positive hyperbolic heat trace Mellin transform, so Tonelli applies before taking differences. Bessel integral and asymptotic references: https://dlmf.nist.gov/10.32 and https://dlmf.nist.gov/10.40. This formula is a known trace-formula application, not a claim of literature novelty.

**Exact large-mass discriminator.** At q=0 every hyperbolic group matrix has integer trace of absolute value >=3, and A realizes 3. The systole is L0=2h=1.9248473002384139. For every fixed q in (0,1), B_q is primitive (its word is a free generator) and its trace is 3 cosh(h(q-.5))/cosh(h/2). It lies strictly between 2 and 3. Thus its geodesic length L_B(q)<L0; at q=.5 it is 2 acosh(3/sqrt(5))=log(5)=1.6094379124341003.

All terms in -V are positive. For the baseline, use K_1(Mx)<=exp(-(M-1)x)K_1(x) for M>=1, following from K_1(x)=integral_0^infty exp(-x cosh v) cosh v dv. Since every repeated length >=L0, -V(0;M)<=M C0 exp(-(M-1)L0), C0 finite (the absolutely convergent sum at M=1 divided by 4 pi). The single B_q term gives -V(q;M)>=c_q sqrt(M)exp(-M L_B(q)) for sufficiently large M. Their ratio diverges, so V(q;M)<V(0;M) for every fixed interior q at sufficiently large mass. No finite numerics or assumptions on Riemann zeros enter this inequality. The comparison excludes universal global energy minimization at the arithmetic gluing by this particular scalar vacuum mechanism. It does NOT by itself exclude a metastable local minimum at any fixed mass, or determine the sign of the massless force.

## Nearby deformations (stronger asymptotic)

The two trace coordinates of B_q and A B_q are interchanged by q -> -q (x=tr A fixed). The free-basis replacement B -> B^-1 A^-1 effects this interchange at the character level; the Fricke coordinates determine the unmarked hyperbolic metric up to isometry including orientation reversal. Therefore the entire length multiset is even under q -> -q.

Let S be the finite set of oriented systolic classes at q=0, with lengths smooth near 0. Its slope multiset d_g=L'_g(0) is symmetric by the isometry; at least one slope is nonzero since |L'_B(0)|=3h tanh(h/2)/sinh(h)=1.1549083801430484. No assertion that there are exactly three unoriented systoles is needed. Non-systolic primitive lengths at q=0 are >= 2 acosh(2), and repeated systolic lengths >=2L0. There is a strict length gap Lgap>L0. Smooth compact-core twist deformations, identical in the cusp, give a uniform (1 +/- eta) bilipschitz length bound near 0. Choose eta small enough that (1-eta)Lgap>L0. This gives exponential suppression of all nonsystolic/repeated terms uniformly near q=0: use the fixed baseline convergent geodesic sum at M=1, the K1 integral inequality, and sinh((1-eta)x/2)^(-1) <= C_eta exp(eta x/2)/sinh(x/2) for x>=L0. Absorb the exp(eta x/2) in the large M exponential bound. For q=kappa/M with fixed nonzero kappa, each systolic term divided by its q=0 counterpart tends to exp(-kappa d_g), by smooth length expansion and the standard K1 asymptotic. Hence

lim_(M->infty) V(kappa/M;M)/V(0;M) = (1/|S|) sum_(g in S) exp(-kappa d_g) > 1.

The strict inequality follows from symmetry and the nonzero B slope, or strict Jensen. There are thus lower-energy twists at distances O(1/M) from the arithmetic metric in the large mass regime. This does not assert the exact Hessian sign at each fixed M. Absolute energy differences are exponentially small, so any competing material elasticity or mechanical term may dominate.

## Physical prediction and controls

If a slow mechanical twist coordinate with inertia I_q (units energy*time^2) is coupled to the ground state of this scalar field, in a quasistatic Born–Oppenheimer approximation the relative potential is (hbar*c/ell) V(q). The generalized torque is its negative q derivative; the reduced autonomous Hamiltonian P_q^2/(2 I_q)+(hbar*c/ell)V(q) conserves total reduced energy. The field must stay adiabatically in its ground state (mass gap m>0; motion slow, no particle production). This is not a full moving-boundary quantum simulation. For a physical realization compare the work to twist a static matched-cusp wave system from q=0 to q=.5, after subtracting the independently measured bare mechanical work. For a sufficiently massive free scalar with the same reference subtraction, the field contribution is negative, not stabilizing. Cusp cutoff and UV regulator convergence must be checked, and the vacuum force must be distinguished from driven classical radiation pressure. Test at several independent masses and static twists, with q=1 isometry as exact null control, matched area/curvature/topology/cusp, and no field as bare-work control. Generic power-law geometry is not a matched quotient here; the more discriminating control is the same geometry class with a continuous twist. Earlier PS8 tested a power-law cavity. No claim of an experimental force measurement, autonomous arithmetic selection, or a proof about all fields.

## Executed local numerical certificate

Three explicit primitive unoriented classes A, B_q, A B_q and their inverses only, with 12 and 24 repeats. This is NOT the full vacuum sum and cannot determine the actual crossover mass. It is a controlled partial sum and quadrature check of the derived formula. Dimensionless energies in hbar*c/ell units:

m, V3(0), V3(.5), ratio V3(.5)/V3(0):
1, -0.055512109611710735, -0.059936069485348416, 1.0796936002717579
2, -0.01142272384025276, -0.014409578000938532, 1.2614835307635064
4, -0.0003459606470902916, -0.0006856385491905184, 1.981839711993529
8, -2.2278936272546542e-7, -1.3521791010329606e-6, 6.069316256805303
16, -6.486015555477487e-14, -4.638909893610862e-12, 71.52172013669116
32, -3.871587256685566e-27, -4.2753717878447726e-23, 11042.94312484354.

Maximum relative repeat-truncation change 4.45e-16 within these 3 classes. Independent log-u quadrature vs analytic Bessel expression at m=1,4,16 gives relative discrepancies -4.44e-16, 0, -9.99e-16. At q=1/M and m=4,8,16,32,64 the partial-sum ratios are 1.45703894,1.49469767,1.49927037,1.49860922,1.49763652; the three-class limiting ratio (1+2 cosh(|d_B|))/3=1.49627301. No full-spectrum numerical certification, laboratory work, or CI execution claimed. The exact inequality for the full sum is independent of the partial-sum calculations.

Reproduction (executed local Python NumPy/SciPy):
~~~python
import numpy as np
from scipy.special import k1
from scipy.integrate import quad
from math import acosh,cosh,sinh,sqrt,pi,exp
h=acosh(1.5)
def lengths(q):
    return np.array([2*h]+[2*acosh(1.5*cosh(h*(q+d))/cosh(h/2)) for d in [-.5,.5]])
def energy(q,m,N=12):
    M=sqrt(m*m+.25)
    L=lengths(q)[:,None];n=np.arange(1,N+1)[None,:]
    return -2*M/(4*pi)*np.sum(k1(M*n*L)/(n*np.sinh(n*L/2)))
for m in [1,2,4,8,16,32]:
    print(m,energy(0,m),energy(.5,m),energy(.5,m)/energy(0,m),energy(.5,m,24)/energy(.5,m)-1)
print("lengths", lengths(0),lengths(.5))
print("slope", 3*h*np.tanh(h/2)/np.sinh(h))
for m in [4,8,16,32,64]:
    M=sqrt(m*m+.25)
    print("scaled",m,energy(1/M,m)/energy(0,m))
print("scaled limit", (1+2*cosh(3*h*np.tanh(h/2)/np.sinh(h)))/3)
for m in [1,4,16]:
    M=sqrt(m*m+.25);L=lengths(.5)[1]
    val=quad(lambda v:exp(-v-M*M*exp(v)-L*L/(4*exp(v))),-30,10,epsabs=1e-35,epsrel=1e-11)[0]
    rhs=4*M/L*k1(M*L)
    print("quadrature",m,val/rhs-1)
~~~

RESUME HERE: P1 OPEN. This is a model-specific exclusion of universal massive scalar vacuum selection of the arithmetic point, not a universal no-go. Manager to audit relative heat-trace convention, signs, and uniform length bound. Next discriminating step: test whether a physically independent boundary channel can measure primitive-return correlations directly (rather than algebraically taking a scattering logarithm), or whether linear passivity excludes the signed prime-only response. Do not simply add a tuned restoring potential to the twist.
