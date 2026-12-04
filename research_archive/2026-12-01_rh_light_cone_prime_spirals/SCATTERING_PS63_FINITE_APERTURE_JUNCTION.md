# PS63 — finite physical aperture and junction-induced log harmonics
2026-12-04. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped continuum calculation); P1 OPEN. Manager audit requested. No claim of arithmetic-specific physics.

Preflight: root AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 6f69335ae673f020521cb2600495b01f8293698e, SCATTERING.md 9a87e9996518b22effdd7c7beec0081ad5611d57 and PS62 4186b0f18f4b6f863e85d86885c2e2912f882c16 read. PS62 established ideal asymptotic chiral displacement y=2k, not a finite-aperture coupling law. New delta: physically matched field and normal derivative at a finite cylindrical lead/hyperbolic horn junction, finite physical source width limit and its unavoidable prompt reflection and repeated logarithmic phase harmonics. Missing nested AGENTS and attempted PS33 path returned 404; older records and unrelated Cathedral queue/CI not exhaustively read. Separate user-directed lane; no shared board, protected gates, old files, schedules or workflows changed.

## Model derived independently of arithmetic
Metric ell²(dr²+a(r)² dtheta²), a(r)=a0 for r<0 and a0 exp(-r) for r>=0; theta period 2pi. Native horn curvature -1/ell²; cylindrical lead flat. Scalar massless wave equation at dimensionless frequency W=omega_phys ell/c=sqrt(k²+1/4), k>0. For channel m>0 set q=m/a0. Angular mode equation -(a f')'/a+m²/a² f=W² f. The weak equation forces f and a f' continuous at junction. Substituting u=sqrt(a) f gives horn equation -u''+(1/4+q² exp(2r))u=W²u, lead -u''+q²u=W²u, and u'_right-u'_left=-u/2. This follows from a'/a jumping from 0 to -1, not an assumed dissipative interface. The positive energy of the original wave equation is conserved; the jump is a coordinate consequence. The angular momentum sector is conserved by rotational symmetry. For propagating modes p=sqrt(W²-q²)>0, lead u=A exp(ipr)+B exp(-ipr), horn u proportional to K_(ik)(q exp r). Write U=K_(ik)(q), V=q K'_(ik)(q). Then exact physical reflection at junction is

R(q)=(ip U - V - U/2)/(ip U + V + U/2).

U,V real and cannot vanish simultaneously by ODE uniqueness; hence |R|=1. Source/receiver amplitudes normalized by sqrt(p) (and common W for energy flux); no missing mode-dependent incident flux. Work with q<=k/2, bounded away from both lead and horn reference cutoffs. A fixed angular Fourier window excludes m=0 by preparation. No primes or zeta amplitudes enter. Comparison matched engineering control: add lead mass squared 1/4 in dimensionless units and a positive surface delta potential of strength 1/2 in the original transformed equation to cancel derivative jump, giving p_m=sqrt(k²-q²) and M(q)=(ip_m U-V)/(ip_m U+V). It is a different conservative device, not a native smooth extension. Other control: circular Euclidean disk cap of radius ell*a0, attached to the same cylindrical lead. Native radius a(r)=a0-r, r in [0,a0], regular at the disk center; matching original f and f' gives R_disk=(ip J_m(W*a0)+W J'_m(W*a0))/(ip J_m(W*a0)-W J'_m(W*a0)). This power-law taper has different curvature and no horn threshold. Random control: multiply horn R by independent unit phases at fixed frequency, not an independently local wave geometry.

## Small-q junction expansion and repeated log-phase harmonics
From NIST DLMF 10.25.2 and 10.27.4 (checked https://dlmf.nist.gov/10.25 and https://dlmf.nist.gov/10.27), let B=Gamma(ik)(q/2)^(-ik)/2, A=conj(B). U=B F(q)+A conj(F(q)), with F(q)=sum_(j>=0) (q²/4)^j/[j! prod_(l=1)^j(l-ik)]. V=B(-ik F+q F')+A conj(-ik F+q F'). Bounds |F-1|<=exp(q²/4)-1 and |qF'|<= (q²/2)exp(q²/4) follow termwise since |l-ik|>=l and (j!)^-2 <= (j!)^-1. Thus U=A+B+O_k(q²), V=ik(A-B)+O_k(q²), uniformly in log phase (Gamma magnitude fixed for fixed k). Put r_h=B/A=Gamma(ik)/Gamma(-ik)*(q/2)^(-2ik). At q=0 in coefficients only, p0=sqrt(k²+1/4), d=1/2 and
a=i(p0-k)-d, b=i(p0+k)-d, c=i(p0+k)+d, e=i(p0-k)+d.
R0=(a+b r_h)/(c+e r_h), R(q)=R0+O_k(q²), M(q)=r_h+O_k(q²).
Proof of uniformity: |c+e r_h|>=|c|-|e|>0 on unit circle, matched denominator is nonzero 2ik times A. Compact q interval away from zero extends the bound with a larger constant, since exact reflections are unit magnitude. The fractional-linear function is an all-pass junction map, not an assumption about spectral poles. Its absolutely convergent Fourier expansion is
R0=sum_(n>=0) c_n r_h^n,
c_0=a/c, c_n=(bc-ae)c^(-2)(-e/c)^(n-1) for n>=1.
Prompt reflection magnitude |c0|=|e/c|=1/(sqrt(4k²+1)+2k); the latter follows by squaring and using p0²-k²=1/4. It is strictly positive for every finite k, so even a very wide aperture cannot remove the prompt term by taking the reference plane to infinity. These are repeated scattering harmonics of log transverse momentum, NOT temporal eigenfrequencies, primes, zeta zeros or resonance poles. The geometry alone does not fix the measured angular peak; the junction interferes coherently.

## Physical width limit and observable
Use PS62 flux weights w_m proportional to exp(-eps*m), 1<=m<=floor(k/(2*h*eps)), choose a0=1/(h*eps), and theta=eps*y. The dimensionless physical source-width scale a0*eps=1/h (physical ell/h). With x=eps*m, q=h*x, the aperture has a fixed transverse momentum cutoff k/(2h) in x units. At fixed h>0, eps→0, normalized overlap sum_m w_m R(h eps m) exp(i eps m y) converges uniformly on compact y to
V_h(y)= [integral_0^(k/(2h)) exp(-x) R(hx) exp(ixy) dx] / [1-exp(-k/(2h))].
Bounded integrable log oscillations at x=0 are handled by deleting a small initial interval before Riemann summation, just as in PS62. This is a finite physical width limit; finite total pulse energy is possible by using square integrable frequency envelope in a compact band with a common cutoff bounded away from propagation edges and unit total flux-normalized angular weights. Monochromatic calculations do not themselves simulate finite duration pulses.

As h→0, weighted small-q error is O_k(h²) since integral x² exp(-x)dx=2, and extension to x=infinity plus renormalization costs O(exp(-k/(2h))). Write C=Gamma(ik)/Gamma(-ik)*(h/2)^(-2ik). Then
V_h(y)=sum_(n>=0) c_n C^n Gamma(1-2ink)(1-iy)^(-1+2ink) + O_k(h²+exp(-k/(2h))).
The bound is uniform in real y for the continuum integral (absolute integrand control); finite eps limit is only uniform on compact y. Termwise integration justified by absolute geometric coefficient sum and |x^(-2ink)|=1. Individual n components have modulus peaked at y=2nk, including prompt n=0; the coherent sum need not peak there. In particular changing physical width h cyclically rotates C while keeping all intrinsic wave constants fixed. No unconditional universal peak position survives this junction: the overlap shape includes several nonzero, differently shaped components. Matched lead suppresses c0 and higher harmonics, recovering PS62's single component in the wide-width limit after common phase removal. This is an explicit falsifiable device prediction: at fixed k and same normalized source/receiver, vary h or replace native junction with matched interface, measure complex angular overlap and peak displacement; distinguish from lossless random scrambling and Euclidean disk. No empirical data claimed.

## Executed certificate, local container
OPENBLAS_NUM_THREADS=1 python /tmp/ps63.py exit 0: 18 parameter cases (k=.5,1,2; h=.1,.025,.00625; eps=.01,.0025), 481 local angular samples y=-4..20. All programmed assertions passed. Maximum unit-modulus discrepancy 4.44e-16; 12 versus 24 series term evaluations identical at reported precision. Independent 50-digit mpmath K and derivative at q=.0001,.01,k/2 for each k: maximum reflection discrepancy 7.61e-15. At eps=.0025 and h=.00625, weighted exact vs R0 errors 1.055e-4,6.091e-5,2.102e-5 and matched-vs-r_h errors 1.936e-4,4.271e-5,1.927e-5 respectively. Full continuum harmonic approximation sampled complex errors .001141,.001130,.001509; finite eps discretization included. At h=.1,k=.5, omitted aperture mass is exp(-2.5), so full untruncated continuum discrepancy .13083 is expected to be much larger; do not claim uniform accuracy there. 
For k=1 and eps=.0025, h=.1,.025,.00625, native local peaks y=4.30,2.30,1.00 (amplitudes .47303,.75659,.57904); matched y=1.85,2.00,2.00 (amplitudes .62776,.62717,.62720). For k=2 corresponding native y=5.60,6.25,3.40, matched y=4.05 for all three. For k=.5 native y=.80,.40,.55; matched y=1.45,1,1. Prompt amplitude |c0|=.414214,.236068,.123106. These are sampled local maxima, not global peak certification or multiple independently resolved beams. Disk maxima in the same LOCAL scan <=.00152 at eps=.0025, not a global maximum and disk radial length differs strongly. Random control is one seeded realization per channel count, not ensemble; maxima <=.073 at eps=.0025. The random and disk controls share input flux but not a matched geometry or travel time. No fit, no zeta inputs. Exact formulas plus numerical evaluation, not time-dependent PDE, not an interval proof or laboratory experiment.

Reproduction (executed script):
~~~python
import numpy as np
from scipy.special import loggamma, gamma, jv, jvp

def horn(k,q,N=24):
    z=np.exp(1j*loggamma(1j*k).imag-1j*k*np.log(q/2))
    term=np.ones_like(q,dtype=complex); F=term.copy(); D=0*term
    for j in range(1,N+1):
        term=term*q*q/(4*j*(j-1j*k)); F+=term; D+=2*j*term
    u=(z*F).real; v=(z*(D-1j*k*F)).real
    p=np.sqrt(k*k+.25-q*q)
    R=(1j*p*u-v-.5*u)/(1j*p*u+v+.5*u)
    pm=np.sqrt(k*k-q*q)
    M=(1j*pm*u-v)/(1j*pm*u+v)
    return R,M,z*z

def coeff(k):
    p=np.sqrt(k*k+.25); d=.5
    a=1j*(p-k)-d; b=1j*(p+k)-d; c=1j*(p+k)+d; e=1j*(p-k)+d
    return a,b,c,e

def run(k,h,eps):
    m=np.arange(1,int(np.floor(k/(2*h*eps)))+1); x=eps*m; q=h*x
    w=np.exp(-x); w/=w.sum(); R,M,r=horn(k,q)
    R2,M2,_=horn(k,q,12)
    a,b,c,e=coeff(k); R0=(a+b*r)/(c+e*r)
    disk_radius=1/(h*eps); W=np.sqrt(k*k+.25); p=np.sqrt(W*W-q*q)
    J=jv(m,W*disk_radius); V=-W*jvp(m,W*disk_radius)
    disk=(1j*p*J-V)/(1j*p*J+V)
    random=np.exp(1j*np.random.default_rng(6301).uniform(-np.pi,np.pi,len(m)))
    yy=np.linspace(-4,20,481); C=np.exp(2j*loggamma(1j*k).imag-2j*k*np.log(h/2)); target=np.zeros_like(yy,dtype=complex)
    target=np.zeros_like(yy,dtype=complex)
    for n in range(25):
        cj=a/c if n==0 else (b*c-a*e)/c**2*(-e/c)**(n-1)
        target+=cj*C**n*gamma(1-2*n*1j*k)*(1-1j*yy)**(-1+2*n*1j*k)
    out=[]
    for y in np.array_split(yy,16):
        out.append(np.exp(1j*y[:,None]*x)@np.stack([w*R,w*M,w*R0,w*disk,w*R*random],axis=1))
    V=np.concatenate(out); peak=yy[np.argmax(abs(V),axis=0)]; amps=np.max(abs(V),axis=0)
    err=np.max(abs(V[:,0]-target)); local=np.sum(w*abs(R-R0)); matched=np.sum(w*abs(M-r)); errseries=max(np.max(abs(R-R2)),np.max(abs(M-M2)))
    unit=max(np.max(abs(abs(z)-1)) for z in [R,M,disk]); assert unit<1e-12 and errseries<1e-11
    assert np.max(abs(V[:,0]-V[:,2]))<=local+1e-12
    print(k,h,eps,'N',len(m),'unit',f'{unit:.3g}','series',f'{errseries:.3g}','err',f'{err:.7g}','local',f'{local:.7g}','matched',f'{matched:.7g}','peak',peak,'amp',np.round(amps,5),flush=True)
    return err,local,matched,V
if __name__=='__main__':
 for k in [.5,1.,2.]:
    for h in [.1,.025,.00625]:
        a=run(k,h,.01); b=run(k,h,.0025)
        if h==.00625: assert b[1]<.002 and b[2]<.002
~~~
Independent executed spot-check (import horn from the above saved as ps63.py):
~~~python
import numpy as np, mpmath as mp
from ps63 import horn,coeff
mp.mp.dps=50
err=0
for k in [.5,1.,2.]:
 a,b,c,e=coeff(k); print('k',k,'junction',abs(a/c),'roundtrip',abs(e/c))
 for q in [.0001,.01,k/2]:
  u=mp.besselk(1j*k,q).real; v=q*mp.diff(lambda x: mp.besselk(1j*k,x),q).real; p=mp.sqrt(k*k+.25-q*q)
  r=(1j*p*u-v-.5*u)/(1j*p*u+v+.5*u)
  err=max(err,abs(complex(r)-horn(k,np.array([q]))[0][0]))
print('mpmath spot error',err);assert err<1e-12
~~~

RESUME HERE: finite physical aperture does not isolate arithmetic; native lead junction introduces ordinary logarithmic multiple-reflection harmonics and spoils a universal steering interpretation. Next concrete test: finite-band pulse, frequency-resolved Wigner delay and actual temporal separation of prompt and repeated returns, with pulse energy and lead cutoffs fixed; distinguish real echo peaks from Fourier harmonics of angular momentum. Manager audit requested on weak junction sign, transformed mass/delta matching, finite physical width and local scan limitations. No substantial arithmetic-specific discovery or decisive falsification of broader hypothesis. No routine notification.