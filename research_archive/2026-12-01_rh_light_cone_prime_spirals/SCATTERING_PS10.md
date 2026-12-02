# PS10 — 2026-12-02: continuous twist destroys integer echo locking at fixed curvature, topology and area

Status: exact conditional physical-model result / internal numerical checks executed locally; physical identification pending. P1 remains OPEN. Manager audit requested. This is not an RH proof or a newly established law of nature. No user notification required: a sharper controlled exclusion of a mechanism already challenged in PS9.

Continuity: read AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4) and SCATTERING_PS9.md (previous commit 707ef89cd5fb5ad1ae4eb5712e76a723752395ab). PS8 trapping has already been executed and retired as arithmetic evidence; PS9 compares distinct orbifold types; this run implements PS9's continuous-moduli next step, controlling the previously uncontrolled area and topology. Board still lists older PS8 handoff. Old Cathedral queue, gates and protected files untouched; full older chat and Cathedral archive not reread for this separate task. No schedule change.

## Exact matched family

In dimensionless curvature -1, take A=[[2,1],[1,1]], B=[[2,-1],[-1,1]]. A,B have determinant 1, traces tr A=tr B=tr AB=3, commutator ABA^-1B^-1=-[[1,6],[0,1]]. This is the Fricke (3,3,3) once-punctured torus, an index-six modular subgroup. For references to the Fricke/Keen coordinates and the modular example, see https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1118-1.pdf (Theorem 1 and Example 1), and Goldman https://arxiv.org/abs/math/0305096. Standard Fenchel–Nielsen deformation supplies discrete faithful representations, not just a trace constraint. Alternatively use the positive trace Fricke characterization for the family below.

Set h=acosh(3/2) and define B_t=B A^t for real twist fraction 0<=t<=1, where A^t=cosh(ht)I+sinh(ht)(A-1.5I)/sinh h. This is the holonomy deformation obtained by cutting along the A simple closed geodesic and twisting by physical distance 2 ell h t (orientation sign convention arbitrary). The commutator is IDENTICAL for every t because A commutes with A^t. The cusp stabilizer remains the primitive translation x->x+6. Every member has the same one-cusp torus topology, curvature -1/ell^2 and area 2 pi ell^2 by Gauss–Bonnet, with fixed A length 2 ell h. All three traces exceed 2 along this interval: tr B_t=3 cosh(h(t-.5))/cosh(h/2)>=6/sqrt(5)>2; tr AB_t=tr B_(t+1)>=3. Thus the deformation stays in Fricke space. No primes or zeta values enter the wave equation, although the arithmetic baseline gluing is deliberately chosen from the modular group. t=0 and t=1 are the same unmarked surface (integer Dehn twist); t=.5 is a genuinely different metric. h happens to equal 2 log(phi) because of the specified baseline A, not a spontaneously selected golden law.

For a horocycle at Y=6H with H=3 fixed across the family, write c_g for the lower-left matrix entry of a group element g, nonzero. Its double-coset return length is L_g=2 log(Y |c_g|). The embedded horoball follows from the cusp Shimizu inequality |c_g|>=1/6; hence H=3 is safely beyond the bound. The constant-channel coefficient per double coset after cusp averaging and radial conjugation is a_g=1/(6 |c_g|). This is the PS9 derivation with cusp width 6. At t=0, every matrix has integer entries, so every nontrivial return has |c_g|>=1; A realizes equality. In fact the baseline is the modular commutator subgroup: A=T U and B=T^-1 U^-1 with T the unit translation and U=S T^-1 S^-1. Both lie in the modular derived subgroup; the punctured torus area establishes index six, hence equality. With one cusp, modular cosets are represented by subgroup cosets, so the unnormalized Eisenstein sum agrees with the modular one; cusp width changes the reference radial normalization, not the arithmetic coefficient. This gives the same arithmetic scattering starting point without cone points.

The new exact result, directly from the matrix product, is

|c_(B_t)| = cosh(h t) - sinh(h t)/sqrt(5) = cosh(h(t-.5))/cosh(h/2).

The A return stays fixed while the B_t return moves forward in physical time by
Delta tau(t) = (2 ell/c_wave) log[cosh(h(t-.5))/cosh(h/2)].

For EVERY interior t, 2/sqrt(5)<=|c_(B_t)|<1. In particular at half twist, the relative delay is (ell/c_wave) log(4/5) = -0.2231435513142098 ell/c_wave. No return this early exists in the baseline (even without enumerating its full spectrum). Both cusp thresholds remain omega_phys=c_wave/(2 ell). An absolutely continuous random twist in (0,1) destroys this integer lower-entry lock with probability one, not just at a special selected deformation. This is a stricter comparison than PS9: curvature, topology, area, cusp circumference ell/H, fixed A length, wave speed, and positive wave energy all match. Only the internal gluing changes. No new physical constants or fitted amplitudes. The arithmetic property is not locally protected against geometry deformation.

## Stable time-domain channel, not shifted unstable dynamics

Use physical time tau_phys=(ell/c_wave) tau and the unshifted scalar equation u_tau_tau=Delta_g u. The conserved energy is (1/2) integral (u_tau^2+|grad_g u|^2)dvol_g for finite-energy initial data. The radial cusp equation after conjugating by y^(1/2) has mass m=1/2. For Laplace frequency P (dimensionless), set z=sqrt(P^2+m^2), with branch Re z>0 for Re P>0. The exact per-return scattering factor on Re z>1/2 is a_g exp(-L_g z) B(z,1/2), derived from the Eisenstein constant term as in PS9. Unlike the shifted wave equation, the original complete-manifold operator -Delta is nonnegative. A return factor need not itself be unitary; complete one-channel real-frequency scattering has flux modulus 1 for propagating waves. No imaginary-time or z-plane pole is identified with a physical decay exponent.

For one return let f(v)=a_g (1-exp(-(v-L_g)))^(-1/2) for v>L_g, zero otherwise. Its stable temporal response is the Laplace composition F(sqrt(P^2+m^2)). The standard causal Klein–Gordon transform of Theta(t-v) J0(m sqrt(t^2-v^2)) is exp(-v sqrt(P^2+m^2))/sqrt(P^2+m^2) (e.g. derive from the retarded constant-coefficient Klein–Gordon equation and its Laplace Green function). Differentiating in v and taking the negative yields the delta front and smooth interior Bessel tail. Consequently the exact stable response for one path, at tau>L_g, is

r_g(tau)= f(tau)-m integral_(L_g)^tau f(v) v J1(m sqrt(tau^2-v^2))/sqrt(tau^2-v^2) dv,

and zero for tau<L_g. The bounded Bessel ratio at the upper endpoint makes the integral O(sqrt(tau-L_g)), while f(tau)~a_g/sqrt(tau-L_g). Therefore the singular onset cannot be canceled by smooth earlier tails or coincident returns (coincident leading coefficients add positively). Local finiteness of cusp double coset lengths follows from discreteness and bounded normalized lower row/column after left and right parabolic reduction. For each compact interval there are only finitely many contributing terms, so the per-path conclusion applies to the full response on that interval. This is an exact ideal linear-wave front prediction, not a numerical peak or an assertion about the entire late echo. Stable threshold and conserved energy do not protect the integer timing grid.

At t=.5, H=3, the B_t front at 5.55759996447812 precedes the earliest baseline front 5.780743515792329; its single-path singular coefficient is 0.18633899812498245 instead of the baseline path's 1/6. Absolute physical delay scales with ell/c_wave. In a wave analogue preserving these quotient boundary conditions, compare stationary geometries before and after twist, use fixed cusp circumference and curvature, launch broadband angularly uniform pulses, subtract calibrated incident signal, and measure onset rather than peak. Pulse duration and instrument timing uncertainty should be substantially less than 0.223 ell/c_wave. Measure incoming/outgoing flux and cutoff independently, and account for apparatus loss and imperfect scalar geometry. At times between these fronts the baseline reflected response from these paths is identically zero; at least one earlier singular onset must exist in the twisted model. This is not a claim that a real actuator has been constructed, or that the twisted first return is necessarily B_t (others can occur earlier). An experiment with a moving twist would additionally need mechanical work and energy bookkeeping; this run compares static shapes, not autonomous selection.

## Executed numerical checks (local Python NumPy/SciPy, exit 0)

Nine regular twists, 1000 seeded uniform random twist controls, independent direct matrix versus closed formula and fixed parabolic checks. Regular twist (t, |c|, relative dimensionless delay):
0,1,0
.125,.9533141453926024,-.09562158249892083
.25,.9204420652599261,-.16580243725528987
.375,.9009074344538945,-.20870552621343444
.5,.894427190999916,-.22314355131420957
.625,.9009074344538947,-.20870552621343444
.75,.9204420652599261,-.16580243725528987
.875,.9533141453926023,-.09562158249892107
1,1,0.
Random |c| min/max .8944272937328988/.9999721360647872; max parabolic entry residual 5.329070518200751e-15. Every random sample strictly below 1. This is a geometric random control, not random matrix substitution or a power-law cavity. Prior PS6–PS8 used power-law controls; the present control matches even topology and curvature.

Stable single-path response from the quadrature formula, reported r(L+d)*sqrt(d)/a (should tend to 1):
d=.1,.01,.001,.0001
baseline: .8820426241213183,.9880636296076706,.998804968879689,.9998804829607334
half twist: .8874048528293659,.9886193185475831,.9988607330620352,.9998860613324552.
At midpoint time 5.669171740135225, baseline single path exactly zero, twisted B path .48787871089633206. Do NOT equate this latter amplitude to the complete multi-return signal. No full PDE or laboratory execution, no numerical energy-conservation receipt asserted; conservation is analytic. Numerical tests check formulas only.

Reproduction (executed locally):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import j1
from math import acosh,cosh,sinh,sqrt,log,expm1
A=np.array([[2.,1.],[1.,1.]])
B=np.array([[2.,-1.],[-1.,1.]])
I=np.eye(2);h=acosh(1.5);H=3.;Y=6*H;m=.5
P=np.array([[1.,6.],[0.,1.]])
def Ap(t):return cosh(h*t)*I+sinh(h*t)/sinh(h)*(A-1.5*I)
def measure(t):
    C=B@Ap(t)
    err=np.max(abs(-A@C@np.linalg.inv(A)@np.linalg.inv(C)-P))
    c=abs(C[1,0]); pred=cosh(h*(t-.5))/cosh(h/2)
    assert abs(c-pred)<1e-13 and err<1e-12
    return c,2*log(c),err
for t in [0,.125,.25,.375,.5,.625,.75,.875,1]:print('twist',t,*measure(t))
rng=np.random.default_rng(20261202)
vs=np.array([measure(t) for t in rng.random(1000)])
print('random min max c',vs[:,0].min(),vs[:,0].max(),'max parabolic error',vs[:,2].max())
assert np.all(vs[:,0]<1)
def response(t,L,a):
    d=t-L
    if d<=0:return 0.
    f=a/sqrt(-expm1(-d))
    def integrand(u):
        v=L+u*u;w=sqrt(max(0,(t-v)*(t+v)))
        fw=2*a if u==0 else 2*u*a/sqrt(-expm1(-u*u))
        b=m/2 if w==0 else j1(m*w)/w
        return m*v*fw*b
    return f-quad(integrand,0,sqrt(d),epsabs=1e-12,epsrel=1e-12)[0]
for q in [0,.5]:
    c,shift,_=measure(q);L=2*log(Y*c);a=1/(6*c)
    print('front',q,L,a)
    for d in [.1,.01,.001,.0001]:
        r=response(L+d,L,a);print('scaled',d,r*sqrt(d)/a)
        if d==.0001:assert abs(r*sqrt(d)/a-1)<.001
L0=2*log(Y);c=measure(.5)[0];L1=2*log(Y*c);tm=(L0+L1)/2
print('midpoint time',tm,'base',response(tm,L0,1/6),'twisted individual',response(tm,L1,1/(6*c)))
~~~

RESUME HERE: P1 OPEN. Retire local curvature/topological area/threshold alone as a mechanism forcing the integer echo grid; this does not exclude a separate dynamical selection of arithmetic gluing. Next: evaluate whether a physical wave-induced generalized force on twist can stabilize the arithmetic point rather than the continuously displaced alternatives. Avoid duplicating PS8: the modulus is now genuine global gluing of matched hyperbolic surfaces, not imposed cavity angular phase. If a convergent independent energy or stress functional cannot be identified, state the obstruction rather than postulate a prime-weighted potential; alternatively investigate causality/passivity of an independently motivated detector of the scattering logarithm. No assertion of literature novelty, universal physical law, or RH closure.