# P-Z75 — independently generated logarithmic reflection delay from a noncompact wave medium (2026-12-04)

Manager: please audit the exact reflection phase, compact-perturbation bound, and the scope of the pole mismatch below. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities and obstruction; numerical certificate executed locally, independent audit pending. P1/G1 OPEN. No fundamental discovery, no broad falsification, no notification. Resume P-Z74 commit 818ecb053611aa1e4e68285607dc0179def1040c (full patch retrieved). Preflight root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 8bf4d4d (old Cathedral PASS at 0b3f950, not this calculation), BOARD cbb2ef05 (opening and latest M77), ZERO_EXCLUSION 9dcabf1b Z1/Z2, SCATTERING 9a87e999 S1. Dedicated AGENTS path returned 404. Prior full conversation and all auxiliary records not retrieved. M77 suggests native degeneracy/free response; this run completes P-Z74's specifically stated noncompact delay continuation instead, distinct from the modular-cusp derivation and fixed-height barrier tests. No edit to existing notes, gates, registry, workflows or schedules. Ordinary exponential-wall scattering is established physics, not a literature novelty claim (e.g. https://qft.org/cft/liouville-spectrum/ , minisuperspace derivation).

## Native local field; physical dimensions and independently measured parameters

Consider real scalar displacement u with u_tt=c^2(u_xx-V(x)u), on the full line, V(x)=kappa^2 exp(2 a x), c>0 speed, a,kappa>0 inverse lengths. This is an ideal linear scalar wave with spatially varying positive restoring frequency c sqrt(V), not a Schrödinger particle with quadratic dispersion. A positive energy density is (u_t^2/c^2+u_x^2+V u^2)/2 (up to a constant stiffness), and the flux is -u_t u_x; the local conservation law follows by multiplying the wave equation by u_t/c^2. The physical propagation front speed is c, not the group delay computed below. A graded elastic or equivalent reactive medium would require independent calibration of c, a, kappa and loss. No arithmetic or golden frequencies enter construction; c=a=kappa=1 only in nondimensional tests.

For u=Re[psi(x) exp(-i omega t)], k=omega/c>0, the equation is psi''+(k^2-V)psi=0. Substitution z=(kappa/a)exp(a x) gives the modified Bessel equation of order i k/a. The decaying solution is K_(ik/a)(z); the growing solution is excluded by finite right-side energy. As x->-infty,
psi ~ (Gamma(-ik/a)/2)(kappa/(2a))^(ik/a) exp(ikx) + (Gamma(ik/a)/2)(kappa/(2a))^(-ik/a) exp(-ikx).
Thus outgoing/incoming amplitude
R(k)=Gamma(ik/a)/Gamma(-ik/a) * exp[-2ik/a log(kappa/(2a))]
    =-Gamma(1+ik/a)/Gamma(1-ik/a) * exp[-2ik/a log(kappa/(2a))].
The Wronskian current Im(conj(psi) psi') is constant and vanishes at the right end, so |R|=1 independently of the explicit Gamma formula. Reference plane is x=0 with asymptotic free-wave extrapolation; translating this plane adds a fixed delay. With exp(-i omega t) the reflected packet delay is derivative of arg R, not its negative. The exact group delay is
q(omega)=2/(ac) [Re digamma(1+i omega/(ac))-log(kappa/(2a))].
By differentiated Stirling, q(omega)=2/(ac) log(2omega/(c kappa))+O((ac)^(-1)(ac/omega)^2) for omega>>ac. Thus
lim_(omega->infty)[q(b omega)-q(omega)] = 2 log(b)/(ac), any fixed b>0.
Also the integrated phase is 2k/a [log(2k/kappa)-1]+O(1). The turning point x_t=log(k/kappa)/a grows logarithmically, independently explaining the leading round-trip delay scale. This directly provides an ordinary physical mechanism for the smooth logarithmic phase budget of P-Z74; it is not a mechanism for prime-specific oscillations. A finite physical sample can only test the frequency band with the turning region and evanescent tail inside the sample; beyond that truncation changes the law. No claim that laboratory delay grows indefinitely.

## Robustness to bounded, localized material disorder (analytic)

Let Vtilde=V+W, W real bounded with support [-L,0], Vtilde>=0 (positivity for physical energy; scattering proof does not need it). Both potentials have the same decaying solution at x=0, normalized to unit Euclidean norm in Y=(psi,psi'/k). On [-L,0] this real vector solves Y'=k J Y+(V/k) B Y, J=[[0,1],[-1,0]], B=[[0,0],[1,0]]. In interaction coordinates exp(-kxJ)Y, the free rotation drops out and the generator has norm <=|V|/k. Consequently each forward or backward evolution over an interval has norm <=exp(integral |V|/k), and inverse obeys the same bound. Duhamel bounds the difference of normalized initial states propagated to -L by (||W||_1/k) exp[(||V||_1+||Vtilde||_1)/k], norms on [-L,0]. Continuing both through the unchanged exponential left tail costs at most exp(integral_-infty^-L V/k), finite. Interaction coordinates converge at -infty because the tail generator is L1. Both limiting vectors have norms bounded below by exp(-integral_-infty^0 |V or Vtilde|/k). For nonzero real Y=(u,v) in free-wave interaction coordinates the reflected ratio is a unit-modulus smooth function (iu-v)/(iu+v); this map is uniformly Lipschitz on the bounded annulus given by the norm estimates for k>=1 in fixed units. Thus |Rtilde/R-1|=O(||W||_1/k) with finite constants depending on the fixed material profile. Its small principal relative phase tends to zero. This is a phase bound, NOT a bound on derivative of the phase; do not infer a pointwise delay bound without further estimates. The integrated high-frequency phase budget is unchanged up to an additive O(1) branch offset. No random-phase premise. It permits both arbitrary fixed power-law and random localized profiles.

## Arithmetic comparison, made after the native calculation

B(s)=(s+1)H(s)=xi(s)/xi(s+1) has unconditional scalar all-pass boundary; P-Z74 derives its phase loss ~ W log(W/(2pi))-W. Exponential-wall dynamics independently reproduces the type of smooth logarithmic mean phase, for suitable physical units, but has a rigorously distinct analytic structure. With exp(-i omega t) use B(-i tau omega) for a fixed positive time calibration tau. Any genuine nontrivial zero rho of xi gives a pole at -i tau omega=rho-1, i.e. omega=i(rho-1)/tau, off the imaginary omega axis because Im rho !=0. Z1 proves no numerator cancellation. Existence of nonreal nontrivial zeros is classical (does not require RH); no real nontrivial zero occurs, since eta(s)>0 on real 0<s<1 by alternating positive series, and zeta(s)=eta(s)/(1-2^(1-s)). In contrast the pure wall R(omega/c) has poles/zeros only on imaginary omega axis (Gamma poles at nonpositive integers), with removable origin. Equality over any open real frequency interval of these meromorphic functions, even after arbitrary constant phase and a fixed reference-plane delay factor exp(i omega d), would force equality globally by identity theorem, contradicted by the off-axis pole. This rules out the pure exponential wall as the full B, not all compact perturbations, noncompact multidimensional geometries, or the broad RH physical hypothesis. Do not use its imaginary-axis poles as a retarded instability claim: the reflection coefficient uses asymptotic reference plane and the medium has a nonzero tail arbitrarily far to the left. The phase comparison does not pay the H tail estimate or establish a physical zero-width law.

Power-law control: free x<0 with V=x for x>=0 in fixed dimensionless units (a dimensional slope would have units length^-3), decaying Airy solution Ai(x-k^2), R=(ik Ai(-k^2)-Ai'(-k^2))/(ik Ai(-k^2)+Ai'(-k^2)). With Z=ik A+A', R=-conj(Z)/Z and q=-2 Im(Z'/Z) for c=1. Airy asymptotics or direct WKB give integrated phase leading 4k^3/3, and q/k^2->4 (also directly from Z' and Ai asymptotics). Hard wall at x=1 gives R=-exp(2ik), q=2. Hence logarithmic delay is discriminating for this material family versus these two controls, not universal. No fitted model constants.

## Executed numerical experiment (local Python)

NumPy/SciPy/mpmath; seed 751204. 8193 exact exponential phase/digamma points, 8193 Airy scattering points, 36 finite-segment propagation calculations (6 frequencies, 3 profiles, 2 spatial resolutions), Bessel initial conditions computed at 35 decimal digits. Exponential q at k=2,4,8,16,32,64: 2.8154773919,4.1693669370,5.5477857109,6.9321231021,8.3179289430,9.7041012189. Doubling increments: 1.3538895451,1.3784187740,1.3843373911,1.3858058410,1.3861722759, target 2 log 2=1.3862943611. Numerical phase derivative max interior discrepancy 3.42349789e-5. Airy q/k^2 at same first five k: 3.9569244148,3.9863566294,3.9988492505,4.0000780550,3.9999737877. Max flux residual 8.881784197e-16 (algebraic unit-modulus check, not independent full-wave flux simulation); propagation refinement discrepancy 2.003032904e-6; baseline vs exact wall max discrepancy 5.298352061e-7. Localized random phase shifts [-1.871676699,-.879249723,-.445579147,-.223389101,-.112967537,-.056340511]; localized power profile [-1.433105235,-.651499736,-.326606818,-.164991920,-.083568394,-.041548607]. All programmed assertions passed. The finite-left matching at -8 ignores the tiny remaining exponential tail, so the baseline discrepancy includes both quadrature and tail approximation. Parameter choices are investigator-selected controls, not empirical data. No independent laboratory validation; no high-frequency proof based on finite numerics.

Replay:
~~~python
import numpy as np
from scipy.special import loggamma,digamma,airy
import mpmath as mp
rng=np.random.default_rng(751204)
k=np.linspace(.25,64,8193)
phase=2*np.imag(loggamma(1+1j*k))+2*k*np.log(2)
q=2*np.real(digamma(1+1j*k))+2*np.log(2)
print('exponential q',[(v,float(2*np.real(digamma(1+1j*v))+2*np.log(2))) for v in [2,4,8,16,32,64]])
print('doubling',[(v,float(2*np.real(digamma(1+2j*v)-digamma(1+1j*v)))) for v in [2,4,8,16,32]])
print('exp derivative check',max(abs(np.gradient(phase,k)[1:-1]-q[1:-1])))
kl=np.linspace(.25,32,8193); A,Ap,_,_=airy(-kl**2)
R=(1j*kl*A-Ap)/(1j*kl*A+Ap)
Z=1j*kl*A+Ap; Zp=1j*A-2j*kl**2*Ap+2*kl**3*A
ql=-2*np.imag(Zp/Z)
print('linear flux',max(abs(abs(R)**2-1)),'q/k^2',[(v,float((-2*np.imag((1j*airy(-v*v)[0]-2j*v*v*airy(-v*v)[1]+2*v**3*airy(-v*v)[0])/(1j*v*airy(-v*v)[0]+airy(-v*v)[1])))/v**2)) for v in [2.,4.,8.,16.,32.]])
print('hard wall q',2.)
mp.mp.dps=35
ks=np.array([2.,4.,8.,16.,32.,64.]); L=8.; levels=rng.uniform(0,1,8)
print('random levels',levels.tolist())
def state(k):
    nu=1j*mp.mpf(float(k)); y=mp.besselk(nu,1); yp=-(mp.besselk(nu-1,1)+mp.besselk(nu+1,1))/2
    v=np.array([float(mp.re(y)),float(mp.re(yp))/k]); return v/np.linalg.norm(v)
def propagate(k,y,n,mode):
    h=L/n; x=-(np.arange(n)+.5)*h
    f=np.exp(2*x)
    if mode=='random': f=f+levels[np.minimum(7,(-x).astype(int))]
    if mode=='power': f=f+(1+x/L)**2
    u,v=y.copy()
    for V in f:
        p=np.sqrt(k*k-V); C=np.cos(p*h); S=np.sin(p*h)
        u,v=C*u-k/p*S*v,p/k*S*u+C*v
    return (1j*u-v)/(1j*u+v)*np.exp(-2j*k*L)
maxflux=max(abs(abs(R)**2-1)); conv=0.; base=0.; vals={m:[] for m in ['random','power']}
for K in ks:
    y=state(K); exact=-np.exp(2j*(np.imag(loggamma(1+1j*K))+K*np.log(2)))
    for mode in ['none','random','power']:
        r1=propagate(K,y,2048,mode); r2=propagate(K,y,4096,mode); conv=max(conv,abs(r1-r2)); maxflux=max(maxflux,abs(abs(r2)**2-1))
        if mode=='none': base=max(base,abs(r2-exact))
        else: vals[mode].append(float(np.angle(r2/exact)))
print('max flux',maxflux,'grid convergence',conv,'baseline discrepancy',base,'perturbation phase',vals)
assert maxflux<1e-12 and conv<1e-5 and base<1e-5
assert max(abs(np.gradient(phase,k)[1:-1]-q[1:-1]))<1e-4
assert abs(2*np.real(digamma(1+64j)-digamma(1+32j))-2*np.log(2))<.001
assert abs(ql[-1]/kl[-1]**2-4)<.001
~~~

## Resume here

Calibrated graded medium: measure both reflected phase and flux across frequency doublings; independently determine a,c,kappa from material profile and compare hard wall, linear ramp, localized random/power perturbations. Test turning point location directly; compare predicted slope 2 log(2)/(ac) without fitting. This explains a nonarithmetic logarithmic delay, not prime statistics. Next investigate reciprocal symmetry-protected two-channel free response (manager M77), comparing perturbations preserving/breaking symmetry and an independent observable coupling, without placing arithmetic modes into the operator. Alternatively the remaining precise wall question is whether nonlocal or growing disorder can support persistent sidebands after subtracting the independently calibrated smooth phase. No change to H estimate status.
