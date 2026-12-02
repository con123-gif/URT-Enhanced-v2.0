# PSI19 — 2026-12-02 — native hyperbolic continuum: logarithmic phase is not a discrete ladder

Manager handoff P-M24: native noncompact transverse spectral measure, localized source/detector overlap. Root AGENTS, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M24, main spiral record 8fe46437416b5146b5a8987461a0d40d8577d421 through PSI18 and supplied conversation read. PSI15–16 already address compact and intermediate logarithmic dispersion; PSI18 addresses local angular conversion. This is an open geometry with native continuous channels, not a replay of those mechanisms or compact barrier pole perturbation. Earlier complete conversations and unrelated Cathedral records were not freshly recovered. No old project, workflow, peer file, gate or schedule modifications.

## Native dynamics and flux

Let the spatial metric be ds²=R²(du²+exp(-2u)dx²), x,u real dimensionless, curvature -1/R². Physical time t=(R/c)tau. Use the conservative real massless scalar wave equation q_tau tau = R² Delta_g q; its positive quadratic energy is proportional to integral exp(-u)[q_tau²+q_u²+exp(2u)q_x²] dx du /2. Energy is conserved for finite-energy packets, with boundary flux accounted for in scattering states. The wave speed c is native; this is not a claim about actual spacetime curvature.

The metric Laplacian is R² Delta_g=partial_u²-partial_u+exp(2u)partial_x². The unitary substitution q=exp(u/2) psi removes the volume weight, and Fourier transform in x yields
  (-d²/du² + 1/4 + k² exp(2u)) psi_k = Omega² psi_k,
where Omega=omega R/c and k continuous with Lebesgue measure from Fourier-Plancherel. For nu=sqrt(Omega²-1/4)>0, k != 0, the decaying solution at u -> +infinity is K_(i nu)(|k| exp(u)). The positive potential above 1/4 forbids a lower eigenvalue; at and above the threshold the free-end asymptotic constant/linear or plane waves exclude square-integrable fiber states (at threshold the decaying solution K_0 is linear plus constant asymptotically). The k=0 exceptional channel is measure zero. The spectrum contains the full continuum above threshold, e.g. by translated Weyl sequences on the free end. The physical spectral threshold is Omega=1/2, not a zeta zero condition.

With time dependence exp(-i Omega tau), incoming exp(i nu u) and reflected exp(-i nu u), use DLMF https://dlmf.nist.gov/10.27 formula 10.27.4 and https://dlmf.nist.gov/10.30 (small argument I expansion) to derive the two leading terms of K. The resulting reflection multiplier is
  S(k,nu)=Gamma(i nu)/Gamma(-i nu) * exp[-2i nu log(|k|/2)].
The gamma ratio is unimodular. At fixed nu, all k have the same asymptotic incident flux normalization; the real energy flux is proportional to Omega nu times squared amplitude (the constant factor cancels). Thus S is exactly unitary on the full transverse L² space; a missing matched-detector signal is not energy destruction. A finite transverse box would discretize k externally, a different experiment.

The continuous variable v=log|k| creates the signed cross-phase exp[-2i nu(v-w)] between channels. Neither this identity nor the geometric half threshold forces a discrete prime spectrum. More generally replace exp(-2u) by exp(-2alpha u), alpha>0: curvature -alpha²/R², conjugated offset alpha²/4, wall k² exp(2alpha u), and phase gamma ratio at nu/alpha times exp[-2i(nu/alpha) log(|k|/(2alpha))]. The dimensional cutoff becomes c alpha/(2R). Thus the coefficient 1/2 is a curvature-normalized geometric scale, not independently identified with sigma in zeta.

## Localized source and detector discriminator

Prepare the incoming transverse profile as a normalized m-th spatial derivative of a Gaussian of dimensionless width a, m=0,1,2. Then on positive k the normalized squared Fourier weight is 2 a^(2m+1) k^(2m) exp(-a²k²)/Gamma(m+1/2). The signed k contribution is even for matched source/detector. It is not a selected spectrum or an arithmetic comb. In log k the measure has smooth density proportional to exp[(2m+1)v-a² exp(2v)].

After dividing out the common S phase Gamma(i nu)/Gamma(-i nu)*2^(2i nu), the matched detector amplitude is the Mellin integral
  C_m(nu,a)=a^(2i nu) Gamma(m+1/2-i nu)/Gamma(m+1/2).
For m=0 its intensity is sech(pi nu), using the gamma reflection identity. For m=1 multiply this intensity by (1+4nu²); m=2 has an additional factor (1+4nu²/9). This is dephasing of a continuum, not leakage through a barrier, loss, or discrete resonance. Width changes the phase but leaves matched intensity invariant; changing source shape changes intensity. At fixed m, two widths a,b yield reduced cross amplitude
  [2ab/(a²+b²)]^(m+1/2) * [(a²+b²)/2]^(i nu) * Gamma(m+1/2-i nu)/Gamma(m+1/2).
This follows by multiplying the two Fourier profiles, then applying the same Mellin integral. The phase difference of separate matched detectors at ratio b/a is 2nu log(b/a) for every positive ratio. Golden ratio does not have a privileged phase or intensity; matched-pair cross intensity is strictly maximal at equal widths. Any chosen interference null from an imposed relative phase depends continuously on width and nu.

Power-law Fourier intensity controls proportional to (1+k²)^(-r), r>1/2, are also normalizable real-space source profiles; for r=1,2,3 the reduced overlap is Gamma(1/2-i nu) Gamma(r-1/2+i nu) / [Gamma(1/2) Gamma(r-1/2)] by the beta integral. Their shapes are distinct; they do not replace the native wave operator. Random controls are real superpositions of translated Gaussians, not random Hamiltonians.

## Executed local numerical certificate

Python/NumPy/SciPy container, OPENBLAS_NUM_THREADS=1, final exit 0. 18 independently integrated decaying-wall ODE cases (6 nu, 3 k) and 18 refinements, starting with approximate large-wall logarithmic derivative rather than inserting exact Bessel wave. Max reflection complex error coarse 2.80450e-8, fine 3.82614e-11; each computed modulus within 1e-12 of unity. Since real initial data impose zero net standing-wave flux, this modulus check alone is not independent proof of the phase. The analytic phase comparison is the nontrivial check.

54 independent Gaussian log-coordinate quadratures, max complex error 8.15342e-14; 12 power-control quadratures and five cross-width quadratures agreed within 2e-10. First attempted run failed at power-control tail truncation v<=8; corrected upper limit to 40 and reran entire certificate, final exit 0. At nu=1, Gaussian derivative m=0,1,2 matched intensities .0862667383, .4313336917, .6230375546. Power r=1,2,3 intensities .00744195014, .03720975071, .05374741770. Cross width b/a=1,1.2,phi,2,3 intensities .0862667383,.0848525295,.0771593164,.0690133907,.0517600430. The golden ratio is merely a control.

32 seeded random localized profiles at nu=1 give matched intensity min/median/max .00773869077/.1182987271/.6562201907; max total reflected flux error 3.02e-14. This last check is discrete norm accounting using exact S, not a second wave solver. Midpoint k-grid Gaussian benchmark errors 2.54e-6 at N=65536 and 6.70e-6 at N=262144: not monotone due to oscillatory endpoint; exact log-coordinate quadrature above is the converged benchmark. Random controls are finite-grid approximate. No lab, CI or time-domain packet solver claimed.

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import loggamma, gammaln
rng=np.random.default_rng(20261202)
def phase(nu):
    return np.exp(loggamma(1j*nu)-loggamma(-1j*nu)+2j*nu*np.log(2))
def refl(k,nu):return phase(nu)*np.exp(-2j*nu*np.log(abs(k)))
def ode(nu,k,ul,ur,tol):
    z=k*np.exp(ur)
    sol=solve_ivp(lambda u,y:[y[1],(k*k*np.exp(2*u)-nu*nu)*y[0]],(ur,ul),[1.,-z-.5],rtol=tol,atol=tol,method='DOP853')
    assert sol.success
    y,d=sol.y[:,-1]; A=.5*(y+d/(1j*nu))*np.exp(-1j*nu*ul); B=.5*(y-d/(1j*nu))*np.exp(1j*nu*ul)
    return B/A
errs=[]; refin=[]
for nu in [.25,.5,1,2,4,8]:
    for k in [.35,1,2.7]:
        z=ode(nu,k,-10,np.log(25/k),1e-10); zz=ode(nu,k,-14,np.log(30/k),2e-12)
        errs.append(abs(zz-refl(k,nu))); refin.append(abs(z-refl(k,nu))); assert abs(abs(zz)-1)<1e-12
print('18 ODE pairs max coarse fine errors',max(refin),max(errs));assert max(errs)<1e-7
def cquad(f):return quad(lambda v:f(v).real,-40,40,epsabs=2e-12,limit=800)[0]+1j*quad(lambda v:f(v).imag,-40,40,epsabs=2e-12,limit=800)[0]
def gauss_weight(v,m,a):return 2*np.exp((2*m+1)*v-a*a*np.exp(2*v)+(2*m+1)*np.log(a)-gammaln(m+.5))
def exact(nu,m,a):return np.exp(loggamma(m+.5-1j*nu)-gammaln(m+.5)+2j*nu*np.log(a))
err=[]
for m in [0,1,2]:
    for a in [.6,1,1.618033988749895]:
        for nu in [.25,.5,1,2,4,8]:
            z=cquad(lambda v:gauss_weight(v,m,a)*np.exp(-2j*nu*v)); zz=exact(nu,m,a);err.append(abs(z-zz))
            assert abs(z-zz)<2e-10
    print('Gaussian derivative order',m,'visibility squared nu .5,1,2,4', [abs(exact(n,m,1))**2 for n in [.5,1,2,4]])
print('54 overlap max abs error',max(err))
for r in [1,2,3]:
    norm=np.exp(gammaln(r)-gammaln(.5)-gammaln(r-.5))*2
    out=[]
    for nu in [.5,1,2,4]:
        z=cquad(lambda v:norm*np.exp(v-r*np.logaddexp(0,2*v)-2j*nu*v)); zz=np.exp(loggamma(.5-1j*nu)+loggamma(r-.5+1j*nu)-gammaln(.5)-gammaln(r-.5));assert abs(z-zz)<2e-10;out.append(abs(z)**2)
    print('power control',r,out)
for N in [2**16,2**18]:
    k=(np.arange(N)+.5)*16/N; nu=1.; S=refl(k,nu);dk=16/N
    q=np.exp(-k*k);q/=q.sum(); print('grid',N,'Gaussian matched intensity',abs(np.sum(q*S))**2,'error',abs(abs(np.sum(q*S))**2-1/np.cosh(np.pi)))
    if N==2**18:
        vals=[]; flux=[]
        for i in range(32):
            a=rng.uniform(.6,1.6,4);d=rng.uniform(-3,3,4);c=rng.normal(size=4)
            f=np.sum(c[:,None]*np.exp(-.5*(a[:,None]*k)**2-1j*d[:,None]*k),axis=0);f/=np.sqrt(np.sum(abs(f)**2)); b=S*f
            vals.append(abs(np.vdot(f,b))**2);flux.append(abs(np.vdot(b,b).real-1))
        print('random localized profile visibility min median max',min(vals),np.median(vals),max(vals),'max total flux error',max(flux));assert max(flux)<1e-12
for a,b in [(1,1),(1,1.2),(1,(1+np.sqrt(5))/2),(1,2),(1,3)]:
    nu=1.;c=(a*a+b*b)/2
    zz=np.sqrt(2*a*b/(a*a+b*b))*np.exp(loggamma(.5-1j*nu)-gammaln(.5)+1j*nu*np.log(c))
    z=cquad(lambda v:2*np.sqrt(a*b)/np.sqrt(np.pi)*np.exp(v-c*np.exp(2*v)-2j*nu*v))
    assert abs(z-zz)<2e-10
    print('cross widths',a,b,'intensity',abs(z)**2)
print('all assertions passed')
~~~

## Physical test and manager decision

A scalar wave implementation of the exponential metric, e.g. independently calibrated anisotropic waveguide, should measure both full reflected flux and coherent matched projection from shaped incident beams. Vary transverse width, derivative order, frequency and calibrated curvature; distinguish spectral cutoff from log phase dispersion, and interference loss from true outgoing energy. Use power-law and random localized input controls, monitor finite transverse extent, lower-u port and upper-u termination, material damping and profile preparation. An instrument that measures only a single projection cannot infer missing physical energy or an arithmetic spectrum. No arithmetic amplitude, golden ratio, zeta modes or fitted constant enters the dynamics. The metric is a stipulated geometry; its emergence is not derived. This is a standard geometric wave mechanism with a specific source/detector prediction, not a priority claim or fundamental discovery.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional model and executed certificate. P1 OPEN; no routine notification. Manager handoff: native noncompact curvature provides both a half threshold and continuous log reflection phase, yet its actual transverse measure is smooth and physically observable attenuation is profile-dependent. Retire homogeneous noncompact logarithmic phase alone as an arithmetic selector. RESUME HERE: await distinct manager assignment; one possible next test is actual coherent conversion between noncompact transverse channels by a local dynamical perturbation, with total flux and translation-symmetry-breaking separately accounted, not another fixed-profile overlap sweep. Do not duplicate compact scattering lane.