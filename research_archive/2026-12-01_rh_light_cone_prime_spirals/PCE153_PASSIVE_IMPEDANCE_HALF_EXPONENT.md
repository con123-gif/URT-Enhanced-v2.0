# PCE153 — passive wall impedance breaks the half-exponent protection
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified coasting Maxwell boundary model and executed finite-grid comparisons. P1/G1 OPEN. Manager audit requested; no notification-level fundamental discovery or general RH falsification.

Preflight: AGENTS, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD (searched Maxwell/impedance/conductivity), CONE_ENERGY 66f5f61a. PCE150 28c93e18, PCE151 3b830f8b, PCE152 at commit 4c3929de000d85a375abd8b9a0566668bdf45452 read. PCE152 established the perfect-conductor reciprocal-shell two-sided half exponent and fixed-mode convergence, not full energy scattering. This session tests its alternative next step: finite wall loss. Manager's matched passive transport and outgoing-string models are adjacent, not this coasting spherical TE boundary calculation. Historical/auxiliary retrieval incomplete, no claim of literature priority. Native CI summary at 09:43:43Z reported PASS at e052811 (not this work). No peer files, gates, old queue, registry or workflows edited.

## Physical model and signed ledger

Retain PCE150's c=1 Milne coordinates t=tau cosh chi, r=tau sinh chi, T=log(tau/tau0), fixed wall chi=X=atanh(beta), prescribed constant 0<beta<1. Maxwell conformal invariance and the l=1 coexact spherical vector harmonic give f_TT=f_chichi-Q f with Q=2/sinh²chi, regular center f=O(chi²). Replace perfect electric conduction by local passive impedance in the comoving orthonormal frame, f_chi(T,X)=-kappa f_T(T,X), 0<kappa<infinity. Here kappa is surface admittance times the vacuum impedance; equivalently normalized surface impedance 1/kappa. Tangential electric and magnetic fields in this polarization share the same conformal and angular scale, so the relation has no additional radius factor. This is a phenomenological real, frequency-independent boundary valid only where an appropriate absorber or outgoing reservoir realizes it; not a derivation from finite-thickness material electrodynamics. The wall is prescribed and its absorbed energy is not included in the interior field ledger. No autonomous shell conclusion for this boundary.

Econf=1/2 integral_0^X (|f_T|²+|f_chi|²+Q|f|²)dchi.
Exact energy identity dEconf/dT=-kappa |f_T(T,X)|². Integrate to obtain Econf(T)+kappa integral_0^T |f_T(u,X)|² du=Econf(0). The second term is the positive conformal outward work/absorption ledger, not conserved inertial heat energy. Normalized kappa and X are dimensionless, proper local time carries units; physical integrated energy on the Milne proper-time slice for local comoving observers is proportional to Econf/tau, by Maxwell scaling (fields tau^-2 and volume tau³). This is not an inertial laboratory energy integral.

For a complex separated mode f=e^(sT) F(chi), exact eigenfunction identity 2 Re(s) E_F=-kappa |sF(X)|², E_F=1/2 integral(|sF|²+|F'|²+Q|F|²)>0. Any nontrivial mode has s!=0: the static Neumann problem has positive quadratic form. If Re(s)=0 then F(X)=0 and the boundary also forces F'(X)=0, impossible by ODE uniqueness. Thus all nontrivial separated modes are strictly damped in logarithmic time for every finite positive kappa. For a nonreal mode, its real physical waveform has positive periodic conformal energy factor after removing exp(2 Re(s)T); the factor cannot vanish since zero energy would imply zero Cauchy data, contradicting nonzero mode uniqueness. Bounded periodic factor therefore gives a precise asymptotic logarithmic slope of physical energy-amplitude, namely -1/2+Re(s), rather than -1/2. For a real mode the factor is constant. Perfect conductor Dirichlet and magnetic Neumann endpoints are lossless and have neutral s. This is a decisive scoped counterexample to extending the half exponent from energy positivity to arbitrary passive boundaries, not a falsification of PCE152 or RH generally.

## Exact eigencondition and high-frequency discriminator

Apply D=d/dchi-coth(chi) to sinh(s chi): F=s cosh(s chi)-coth(chi)sinh(s chi). This is regular, with leading term s(s²-1)chi²/3; the formula degenerates at s=0,+/-1 and those cases require a normalized limit. The numerical experiment uses only nonreal roots, hence none of these degeneracies. Let c=coth X, d=csch² X. Direct differentiation gives
  [(1+kappa)s(s-c)+d] exp(2sX) + [(kappa-1)s(s+c)-d]=0.
For fixed finite positive kappa !=1 and large |s|, the rational ratio giving exp(2sX) tends to r=(1-kappa)/(1+kappa), with O(1/s) correction. There is a sequence of roots s_n=(log|r|+i(arg r+2pi n))/(2X)+O(1/n). Proof: near these unperturbed roots choose a local analytic log of the rational ratio divided by r; it is O(1/n) and its derivative O(1/n²). The map s->s_n^0+(2X)^-1 log(rational_ratio(s)/r) contracts a disk of radius C/n for sufficiently large n, giving exactly one fixed point therein. No claim of exhaustive spectral expansion or completeness. Consequently the high radial-mode physical amplitude exponent tends to -1/2+log|r|/(2X), continuously tunable by independently measured admittance. The matched case kappa=1 is excluded from this asymptotic because r=0. The reflection coefficient here is signed amplitude, not energy. A physical discriminator is to measure wall admittance and beta independently, excite individual TE radial modes, demodulate against log proper time and measure stored comoving energy and outgoing power. The measured energy-amplitude slope and high-mode spacing pi/X are predicted by the above model, without fitting. No arithmetic inputs or universal arithmetic frequencies. Actual dispersion, finite thickness, moving-wall work, exterior fields, deformation and backreaction require additional modeling; a constant admittance across the entire chirp is an assumption. The specified relativistically coasting sphere is not asserted to be a practical apparatus.

## Executed local numerical certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 for both scripts. 12 configurations x 4 positive-imaginary selected roots, independently assembled linear finite-element quadratic eigenproblem at N=80,160, then compared to direct analytical boundary equation; includes Dirichlet and Neumann controls, three seeded randomized geometry/admittance pairs. Maximum fine-grid relative complex-root discrepancy 0.00270810111, maximum continuum mode energy-ledger relative residual 1.95959297e-14. At matched admittance kappa=1, coarse ordered-root discrepancy 0.747656 (large; no coarse quantitative convergence asserted), fine discrepancy 0.0027081. Ordering by imaginary part on coarse grid can mix spurious/displaced modes; no exhaustive eigenvalue count or rigorous numerical intervals. All programmed assertions passed, but coarse matched result must not be reported as accurate. Three generic power-law potential controls (not spherical Maxwell fields) at two grids gave max paired relative discrepancy 0.000652295 and max fine discrete energy-ledger residual 8.33755e-12. No time-domain or experimental validation, no fresh CI. Cases and first nonreal roots:
X=.7 kappa=0: 0+3.8386365i; infinity: 0+6.3688713i; .2: -.39376761+3.8519204i; .5: -1.0585604+3.9379347i; 1: -2.8778621+5.9319597i; 2: -.78940511+6.3696974i; 5: -.29368345+6.3691393i.
X=.4 kappa=.5: -1.8512933+6.9948123i; X=1.2 kappa=.5: -.61722006+2.2095055i.
Seed 153 cases: (1.148143,1.7005381) -.60239152+3.8384029i; (.48878502,2.5913017) -.83461467+9.1575902i; (.70572577,2.8572262) -.52373487+6.3171065i.
Power control p=0,1,2 first roots respectively -.77243413+2.99140794i, -.85897436+3.34300924i, -1.03221837+3.84871552i.

Replay (combined two scripts; exact tested algorithms):
~~~python
import numpy as np
from scipy.linalg import eig, eigh
from scipy.optimize import root
from scipy.special import roots_legendre
from scipy.integrate import quad

def matrices(N,X):
    h=X/N; M=np.zeros((N,N)); K=M.copy(); D=M.copy(); D[-1,-1]=1
    q,w=roots_legendre(8); z=(q+1)/2; w=w/2; B=np.array([1-z,z])
    for j in range(N):
        x=(j+z)*h
        km=np.array([[1,-1],[-1,1]])/h+(B*(w*h*2/np.sinh(x)**2))@B.T
        mm=h*np.array([[2,1],[1,2]])/6
        for a in range(2):
            for b in range(2):
                if j+a>0 and j+b>0:
                    K[j+a-1,j+b-1]+=km[a,b]; M[j+a-1,j+b-1]+=mm[a,b]
    return M,K,D

def spectrum(N,X,kappa):
    M,K,D=matrices(N,X); I=np.eye(N); O=np.zeros_like(I)
    if np.isinf(kappa):
        return 1j*np.sqrt(eigh(K[:-1,:-1],M[:-1,:-1],eigvals_only=True))[:4]
    s=eig(np.block([[O,I],[-K,-kappa*D]]),np.block([[I,O],[O,M]]),right=False)
    s=s[(s.imag>1e-5)&np.isfinite(s)]; return s[np.argsort(s.imag)][:4]

def shape(s,x):
    c=1/np.tanh(x); F=s*np.cosh(s*x)-c*np.sinh(s*x)
    dF=s*s*np.sinh(s*x)-s*c*np.cosh(s*x)+np.sinh(s*x)/np.sinh(x)**2
    return F,dF

def exact(s0,X,kappa):
    def fun(z):
        s=complex(*z); F,dF=shape(s,X); e=F if np.isinf(kappa) else dF+kappa*s*F
        e=e/(1+abs(s)**2); return [e.real,e.imag]
    rr=root(fun,[s0.real,s0.imag],tol=1e-10); s=complex(*rr.x)
    assert np.linalg.norm(fun(rr.x))<1e-8 and abs(s.imag)>1e-4
    return s

def energy_check(s,X,kappa):
    def integ(x):
        F,dF=shape(s,x); return abs(s*F)**2+abs(dF)**2+2*abs(F)**2/np.sinh(x)**2
    e=quad(integ,0,X,epsabs=1e-8,epsrel=1e-10)[0]/2
    F,_=shape(s,X); return abs(2*s.real*e+kappa*abs(s*F)**2)/e

rng=np.random.default_rng(153)
cases=[(.7,0),(.7,np.inf),(.7,.2),(.7,.5),(.7,1),(.7,2),(.7,5),(.4,.5),(1.2,.5)]+[(float(rng.uniform(.4,1.2)),float(rng.uniform(.15,3))) for _ in range(3)]
maxerr=0; maxledger=0
for X,k in cases:
    coarse=spectrum(80,X,k); fine=spectrum(160,X,k); true=np.array([exact(s,X,k) for s in fine])
    ec=np.max(abs(coarse-true)/abs(true)); ef=np.max(abs(fine-true)/abs(true))
    assert ef<ec and ef<.006, (X,k,ec,ef)
    if np.isfinite(k):
        led=max(energy_check(s,X,k) for s in true); assert led<1e-6; maxledger=max(maxledger,led)
    if k>0 and np.isfinite(k): assert np.all(true.real<0)
    else: assert max(abs(true.real))<1e-8
    maxerr=max(maxerr,ef)
    print(X,k,true[:2],ec,ef)
print('maxerr',maxerr,'maxledger',maxledger)

def power_run(N,X,p,k):
    h=X/N; M,K,D=matrices(N,X); q,w=roots_legendre(8); z=(q+1)/2; w=w/2; B=np.array([1-z,z])
    for j in range(N):
        x=(j+z)*h; d=2/np.sinh(X)**2*(x/X)**(-p)-2/np.sinh(x)**2
        dk=(B*(w*h*d))@B.T
        for a in range(2):
            for b in range(2):
                if j+a>0 and j+b>0: K[j+a-1,j+b-1]+=dk[a,b]
    I=np.eye(N); O=np.zeros_like(I)
    vals,vec=eig(np.block([[O,I],[-K,-k*D]]),np.block([[I,O],[O,M]]))
    ix=np.flatnonzero((vals.imag>1e-5)&np.isfinite(vals)); ix=ix[np.argsort(vals[ix].imag)][:4]; s=vals[ix]; err=[]
    for i in ix:
        f=vec[:N,i]; u=vals[i]; E=(abs(u)**2*(f.conj()@M@f).real+(f.conj()@K@f).real)/2
        err.append(abs(2*u.real*E+k*abs(u*f[-1])**2)/E)
    return s,max(err)
for p in [0,1,2]:
    a,ea=power_run(80,.7,p,.5); b,eb=power_run(160,.7,p,.5); rel=max(abs(a-b)/abs(b))
    assert rel<.004 and np.all(b.real<0) and eb<1e-7
    print(p,b[0],rel,eb)
~~~

RESUME HERE: half exponent is protected by conformal closed energy in PCE150–152, not positivity alone in open passive systems. Next investigate frequency-dependent admittance from an explicit reciprocal wall reservoir, testing whether losses become integrable as the physical frequency redshifts or whether a nonzero limiting logarithmic damping survives. Need separate mechanical recoil if asserting autonomous expansion. PCE152 full energy scattering remains open. No fundamental RH-specific law or independently generated arithmetic spectrum. Manager audit requested; schedules unchanged.
