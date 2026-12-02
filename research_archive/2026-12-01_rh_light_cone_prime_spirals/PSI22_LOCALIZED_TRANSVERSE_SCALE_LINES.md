# PSI22 — 2026-12-02 — localized noncompact channels restore persistent log lines, but not prime-log rank

Preflight: root AGENTS.md and continuity protocol (61459cfd) read; manager BOARD dc0758a7 (P-M23); SPIRAL_INTERACTIONS 8fe46437; PSI19 f7e0815a, PSI20 f50268de, PSI21 b30158cc read from directory listing. PSI19 finite scale channels and PSI20 finite active angular rank are distinct from PSI21 absolutely continuous transverse momentum, which removes all persistent lines from fixed L² ports. PSI22 explicitly tests PSI21's suggested escape: independently generated localized transverse bound states on an unbounded configuration space. Earlier full conversations and unrelated Cathedral state not freshly recovered; latest direct user mission takes priority. No prior files, project gates, workflows, or schedules altered.

## Physical model and spectral measure

Use the noncompact half-cover r>=a, y>0, metric dr²+r²dy², Dirichlet boundaries r=a and y=0. y is dimensionless. Consider a nonrelativistic Hamiltonian H=(hbar²/2M)[-partial_r²-r^-1 partial_r + r^-2 A + g²/a²], with transverse local operator A=-partial_y²-2g/y, g>0. The Coulomb potential is independently stipulated, not inferred from data or fitted to zeta. A has Friedrichs realization bounded below by -g² (factorization using the ground state y exp(-gy), or standard Coulomb spectrum); hence H has a nonnegative closed Friedrichs form and conserved energy/norm. The radial energy above the constant offset is hbar² q²/(2Ma²). This is a separable analog configuration space, not a claim of actual spacetime geometry or microscopic derivation of the material potential.

The standard half-line Coulomb bound eigenvalues are lambda_n=-g²/n², n>=1, with normalized u_n(y)=2g^(3/2)n^(-5/2) y exp(-gy/n) L_(n-1)^1(2gy/n). The remaining spectrum is nonnegative. To derive the negative eigenvalues, substitute u=y exp(-s y) f(2s y) into A u=-s² u: x f''+(2-x)f'+(g/s-1)f=0. Regularity at zero chooses the regular Kummer solution; square integrability at infinity requires termination at n-1=g/s-1. Laguerre orthogonality and its multiplication recurrence fix the normalization. Standard reference for the same radial Coulomb formulas: https://qm.qft.org/reference/hydrogen-radial-wavefunctions/ ; polynomial convention NIST DLMF https://dlmf.nist.gov/18. . No priority claim for Coulomb spectrum.

For an independently prepared normalized transverse source and coherent return detector v(y)=2 alpha^(3/2) y exp(-alpha y), alpha>g, define w_n=|<u_n,v>|². The Laplace identity integral y exp(-beta y)L_(n-1)^1(c y)dy=n(beta-c)^(n-1)/beta^(n+1) follows from the Laguerre generating function (or finite expansion). Differentiating in beta, then beta=alpha+g/n, c=2g/n, gives exactly

 <u_n,v>=8(alpha g)^(3/2)(alpha-g) n^(-3/2) (alpha-g/n)^(n-2)/(alpha+g/n)^(n+2).
 w_n ~ C n^-3, C=[8(alpha g)^(3/2)(alpha-g) alpha^-4 exp(-2g/alpha)]² >0.

Thus infinitely many bound channels have nonzero fixed-port overlap without imposing arithmetic channel weights. Choosing alpha=g instead excites only n=1; finite source preparation matters. This is not a universal source law.

## Coherent scale lines with ALL repeats and signed degeneracies

In the transverse spectral decomposition the radial channel after removing r^-1/2 is -u''+(lambda-1/4)u/r²=(q/a)²u. Each negative lambda_n has s_n=g/n. Applying the unit-flux hard-core scattering calculation of PSI21, with T=-log q (scale coordinate, not laboratory time), b_n=exp(-pi s_n), z_n=exp(2i[s_n(T+log 2)+arg Gamma(1+i s_n)]), gives

 S_n(T)=i(z_n-b_n)/(1-b_n z_n)+o(1)
       =-i b_n + i(1-b_n²) sum_(m>=1) b_n^(m-1) z_n^m + o(1).

Pointwise exact scattering is unitary; the o(1) can be integrated by dominated convergence since the exact and leading factors have modulus one. The lambda>=0 sector converges pointwise to its constant reflection phase (including the critical endpoint by order-zero Hankel asymptotics), hence contributes a constant to any fixed coherent port. Total elastic flux remains one, not just the projected return intensity. The negative spectral contribution has absolutely and uniformly convergent double Fourier series, because sum_m (1-b_n²)b_n^(m-1)=1+b_n<=2 and sum_n w_n<=1. This establishes an almost periodic leading response B(T) plus a vanishing error and a constant. The scale Fourier (long-window Cesaro) coefficient at 2g/N, N positive integer, is the coherent sum over ALL matching pairs n=mN:

 c_N=i sum_(m>=1) w_(mN)(1-b_(mN)²)b_(mN)^(m-1)
           exp(2im[s_(mN) log 2+arg Gamma(1+i s_(mN))]).

No diagonal or incoherent approximation used. As N->infty, N^4 c_N -> i 2pi g C sum_(m>=1)m^-4 = i 2pi g C pi^4/90. Proof: N^3 w_(mN) -> C/m³; N(1-b²)->2pi g/m; remaining factors ->1 for each m. Uniform majorant const/m^4 follows from w_n=O(n^-3) and 1-exp(-x)<=x. Thus infinitely many lines are rigorously nonzero, with amplitude asymptotic N^-4 and squared individual line power N^-8. The sum of fourth reciprocal powers appears from degenerate repeats, not from encoded zeta modes or nontrivial zeros. Unlike PSI21 continuum dephasing, localized states generate genuine persistent scale oscillations in a fixed physical port. Unlike a single finite set of commensurate oscillators, the frequency support can be dense; nevertheless every frequency belongs to 2g Q. The additive Q-vector-space rank is one; the prime logarithms have infinite Q-rank by unique prime factorization. No global frequency rescaling can identify these spectra. Squared intensity adds frequency differences, still in 2g Q by absolute convergence. No ratio of nonzero lines can equal the irrational golden ratio exactly. This obstruction applies only to the unperturbed separable Coulomb model; local potential perturbations alter eigenvalues and need not retain rational rank. The dense line set is not a discrete zeta-zero spectrum. No critical-line law follows.

## Executed local CPU certificate and controls

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, final exit 0. g=1, alpha=2. Six direct overlap quadratures matched formula within 1e-11. Sum first 100000 bound weights .7664807433500687; asymptotic remaining-weight estimate 1.3533528323661272e-11 (estimate, not interval certificate). C=.27067056647322546. n³w_n at n=10,100,1000,10000,100000 = .27293831,.27069312,.27067079,.27067057,.27067057. The other port weight is continuum.

For N=1,2,5,10,30,100,300,1000 the normalized line amplitude |c_N|N^4/(2pi g C pi^4/90) was .3859436744,.3668017988,.5853380138,.7475966634,.9029105549,.9692981932,.9896082785,.9968656592; 10000 versus 20000 matching repeats agreed relatively <1e-11. Complex examples c_1=-.4983719509+.5062518146i, c_1000=-4.2544893e-16+1.8349089e-12i. Independent finite-window Fourier integration of a 10-channel truncation using its exact common period agreed with the corresponding finite signed sums to absolute 2.76e-13 or better for N=1,2,5. Initial 60-channel arbitrary window failed the N=5 2e-5 tolerance (error .000160918); no false convergence claim. Final check uses exact common period only for the truncated model. Exact Hankel series versus leading bound-sector projected response at T=2,4,8,16 differed .003117538,5.58914e-5,1.89305e-8,2.13718e-15; every sampled individual flux error <1e-12. Analytic infinite-series result does not rely on this truncation.

Independent local finite-difference transverse eigensolves: Dirichlet boxes L=64,128,256,512 and h=.05,.025 for Coulomb; negative eigenmode counts 6,9,14,20 respectively, unchanged by tested mesh refinement. First 4 relative eigenvalue errors <=.000157 at h=.025. Softened alternative potentials -2/(1+y)^p at p=1.5,2,3,4 in boxes L=64,256,512 at h=.05 produce respective negative counts (3,5,6),(1,2,2),(0,0,0),(0,0,0); these are finite-box observations only, not continuum count proofs; softening differs as well as power. Eight smooth seeded random local perturbations of Coulomb potential, each in L=256 at two resolutions, preserve negative bound channels but change s1/s2 from exact 2 to observed range 1.5983443..2.3968801. First three eigenvalues agree absolutely <.002 on refinement. These are physical local-potential controls, not arbitrary random matrices. They demonstrate nonuniversality of the exact rational ratio, not statistical claims about prime logs or infinite perturbed spectra. No laboratory or CI execution.

Executed code (comment-only cleanup; final passing version):
~~~python
import numpy as np
from scipy.special import loggamma, eval_genlaguerre, zeta
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
rng=np.random.default_rng(20261202)
g=1.; alpha=2.
def overlap(n,alpha=alpha):
    n=np.asarray(n,dtype=float)
    return 8*(alpha*g)**1.5*(alpha-g)*n**(-1.5)*(alpha-g/n)**(n-2)/(alpha+g/n)**(n+2) if n.ndim==0 else 8*(alpha*g)**1.5*(alpha-g)*n**(-1.5)*np.exp((n-2)*np.log1p(-g/(alpha*n))-(n+2)*np.log1p(g/(alpha*n)))/alpha**4
for n in [1,2,3,5,12,30]:
    u=lambda y:2*g**1.5*n**(-2.5)*y*np.exp(-g*y/n)*eval_genlaguerre(n-1,1,2*g*y/n)
    v=lambda y:2*alpha**1.5*y*np.exp(-alpha*y)
    q=quad(lambda y:u(y)*v(y),0,np.inf,epsabs=1e-12)[0]
    assert abs(q-overlap(n))<1e-11 and abs(q-overlap(np.array([n]))[0])<1e-11
n=np.arange(1,100001,dtype=float); w=overlap(n)**2
C=(8*(alpha*g)**1.5*(alpha-g)/alpha**4*np.exp(-2*g/alpha))**2
print('bound weight partial',w.sum(),'tail estimate',C/(2*n[-1]**2),'C',C,'w_n n^3',w[[9,99,999,9999,99999]]*n[[9,99,999,9999,99999]]**3)
assert w.sum()<1 and abs(w[-1]*n[-1]**3/C-1)<1e-8
asym=2*np.pi*g*C*zeta(4,1)
def coeff(N,M=10000):
    m=np.arange(1,M+1,dtype=float); j=m*N;s=g/j;b=np.exp(-np.pi*s)
    return np.sum(1j*overlap(j)**2*(-np.expm1(-2*np.pi*s))*np.exp(-np.pi*s*(m-1)+2j*m*(s*np.log(2)+loggamma(1+1j*s).imag)))
for N in [1,2,5,10,30,100,300,1000]:
    a=coeff(N); b=coeff(N,20000)
    assert abs(a-b)<1e-11*abs(b)
    print('line',N,a,'scaled',abs(a)*N**4/asym)
assert abs(abs(coeff(1000))*1000**4/asym-1)<.005
def B(T,J=60,exact=False):
    j=np.arange(1,J+1);s=g/j; b=np.exp(-np.pi*s); weights=overlap(j)**2;ga=loggamma(1+1j*s).imag
    theta=-s*(np.asarray(T)[...,None]+np.log(2))-ga
    z=np.exp(1j*theta)
    if exact:
        term=z.copy();q2=np.exp(-2*np.asarray(T)[...,None])/4
        for m in range(1,15):
            term=term*(-q2)/(m*(m+1j*s));z+=term
    A=np.exp(1j*np.pi/4)*(z-b*z.conj());S=-A.conj()/A
    assert np.max(abs(abs(S)-1))<1e-12
    return (S+1j*b)@weights
for T in [2,4,8,16]:print('reflection diff',T,abs(B(T,exact=True)-B(T)))
for N in [1,2,5]:
    t=np.linspace(0,2520*np.pi,131072,endpoint=False);a=np.mean(B(t,J=10)*np.exp(-2j*g*t/N));target=coeff(N,10//N)
    print('finite average',N,a,target,abs(a-target));assert abs(a-target)<1e-10
def fd(L,h,p=1,random=None):
    y=np.arange(1,round(L/h))*h
    V=-2/y**p if p==1 else -2/(1+y)**p
    if random is not None:
        V=V+np.exp(-y/8)*sum(c*np.cos((i+1)*y/4) for i,c in enumerate(random))
    vals=eigh_tridiagonal(2/h**2+V,np.full(len(y)-1,-1/h**2),select='v',select_range=(-10,-1e-9),eigvals_only=True)
    return vals
for L in [64,128,256,512]:
    a=fd(L,.05);b=fd(L,.025)
    print('coulomb box',L,len(a),len(b),'first',b[:4],'first 4 rel error',np.max(abs(b[:4]*np.arange(1,5)**2+1)))
    assert max(abs(b[:3]*np.arange(1,4)**2+1))<.001
for p in [1.5,2,3,4]:
    for L in [64,256,512]:
        a=fd(L,.05,p);print('soft power',p,L,len(a),a[:3])
for j in range(8):
    c=rng.normal(0,.15,4); a=fd(256,.05,1,c); b=fd(256,.025,1,c)
    print('random local',j,len(a),len(b),'s',np.sqrt(-b[:4]),'s1/s2',np.sqrt(b[0]/b[1]));assert np.max(abs(a[:3]-b[:3]))<.002
print('all assertions passed')
~~~

## Physical discriminator and handoff

Independently calibrate transverse bound-state energies and physical source profile in a separable inverse-square radial analog, with known cutoff and total elastic flux. Compare coherent scale-return spectrum to transverse spectroscopy; the asymptotic line at 2g/N receives phase-coherent contributions from all channels mN. Vary the source localization (ground-state preparation eliminates excited bound contributions), soften the transverse force, and compare smooth local disorder. Finite transverse width cuts off high-n Coulomb states (extent grows as n²); finite radial scale range and finite logarithmic energy resolution severely limit resolving weak high-N lines. Infinite log-window coefficients are mathematical predictions, not existing measurements. No arithmetic frequency fit and no phi input.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact spectral/port theorem and executed finite certificate; P1 OPEN. Manager handoff: PSI21's continuum dephasing is not universal: independently quantized noncompact localization restores infinitely many persistent scale lines with a measurable source-dependent N^-4 coherent amplitude, but this exact Coulomb model has rank-one rational frequency group rather than infinite-rank prime logarithms. Random local perturbations change the ratios, not evidence of arithmetic. Neither a new fundamental law nor decisive falsification of RH as physics; no notification. Next distinct mechanism only if assigned: a nonseparable physical coupling of localized and continuous channels, measuring whether persistent pure-point response survives leakage into other channels; distinguish bound-state protection from a resonant artifact, not additional Coulomb parameter sweeps. Coordinate with scattering lane before any overlap. Preserve prior results and schedules.
