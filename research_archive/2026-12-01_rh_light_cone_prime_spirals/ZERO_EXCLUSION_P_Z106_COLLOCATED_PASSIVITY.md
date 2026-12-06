# P-Z106 — certified negative-work obstruction to a collocated physical echo
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped passivity exclusion; P1/G1 OPEN. Manager audit requested. No fundamental physical discovery or notification milestone.

Preflight: root AGENTS a45bff80 (read), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, own main ZERO_EXCLUSION 9dcabf1b, BOARD 165ff213 through M110, SCATTERING and ARITHMETIC_SPECTRUM tails read. Exact P-Z105 commit a3bf14de0a2c22b3381a4a2b9a5f3651baddca6d read; it recommends retiring the oscillator-rail family for arithmetic generation. Searched main lane, scattering and board for collocated/sH(s)/positive-real echo; no exact prior match located. Prior Z1/Z2 transfer and M2 kernel retained. P-Z2 all-pass linewidth obstruction is different (passivity cannot select fixed linewidth). No full historical retrieval or claim of literature priority. No other lane, physical gate, workflow, schedule or old project changed.

## Independently derived physical law and discriminator
A passive linear reciprocal mechanical system with a genuine collocated force/displacement port has
M qdd+C qdot+K q=b f, x=b^T q, v=b^T qdot,
with real M,K symmetric positive definite and C symmetric positive semidefinite. H_mech=(qdot^T M qdot+q^T K q)/2 and Hdot=f v-qdot^T C qdot. Thus its force-to-velocity admittance Y(s)=s b^T(s²M+sC+K)^(-1)b is positive real for Re s>0. Derive this without assuming any arithmetic amplitudes: prepare two separate initially unenergized identical systems with real forces Re(F exp(st)), Im(F exp(st)) for t<=0, s=sigma+i omega, sigma>0. With q amplitudes Q=(s²M+sC+K)^(-1)b F and velocity s Q, the summed work is W=|F|² Re Y(s)/(2 sigma). Energy at t=0 plus cumulative dissipation equals W, hence nonnegative. For C=0, W=(|s|² Q* M Q+Q* K Q)/2 exactly. In modal coordinates each positive residue contributes Re[s/(s²+w²)]=sigma(|s|²+w²)/|s²+w²|²>0. The same work argument extends to any passive linear distributed port where the finite-energy causal response to these inputs exists, independent of geometry. No use of a fitted frequency or of RH.

Compare, only after deriving the physical law, the specific arithmetic target H(s)=xi(s)/((s+1)xi(s+1)), with xi(s)=s(s-1)pi^(-s/2)Gamma(s/2)zeta(s)/2. If H were a *collocated compliance* (displacement/force), its admittance would be sH(s). At s=1/4+14i, the interval certificate below gives
-0.391026 < Re[sH(s)] < -0.318432.
Hence this identification would require strictly negative net input work from an initially unenergized passive device. The two input quadratures give W/|F|² between -0.782052 and -0.636864 in dimensionless units. This is a direct physical sign obstruction, not a statistical resemblance. Positive gain or change of time unit cannot remove it (rescale the test frequency and growth rate together); negative compliance gain would contradict H(0)=1 and static positive stiffness. The frequency was selected as a simple witness after exploratory scan, not fitted as a physical constant. Physical clock t0 and compliance C0>0 can be calibrated separately: target x/F=C0 H(s_phys t0), Y_phys=(C0/t0) sH(s), test growth 0.25/t0 and frequency 14/t0. A real experiment may approximate the infinite-past exponential preparation by starting sufficiently far in the past, independently checking residual initial energy and losses; no arbitrary feedback or pumped system assumed. Measure total signed work in both quadratures and stored/dissipated energy. Negative work in the exact zero-initial passive model is impossible. This does not exclude H as a noncollocated cross-transfer, a filtered scattering amplitude, or an active/prepared system; the arithmetic echo is not automatically a compliance. No claim that H fails all passivity realizations. No inference about RH or the existence of arithmetic laws in other physics.

## Analytic finite error certificate for sign
For Re s>0,
sH(s)=[s(s-1)/(s+1)²] B(s/2,1/2) zeta(s)/zeta(s+1).
The Beta integral follows from u=e^(-2t), and equals 2 sum_(k>=0) c_k/(s+2k), c_k=binom(2k,k)/4^k. Exchange by absolute integrability for sigma>0; c_k<=1/sqrt(k+1) by induction using c_(k+1)/c_k=(2k+1)/(2k+2). For k>=N>=2 and sigma>0, |2c_k/(s+2k)|<=k^(-3/2), so tail modulus <=2/sqrt(N-1). For zeta use the trapezoid rule on each unit interval [n,n+1]. The signed error has kernel (x-n)(n+1-x)/2 bounded by 1/8 in modulus times f''(x) for f=x^(-s). Summing first on Re s>1 and analytically continuing the convergent residual to Re s>0 gives
zeta(s)=sum_(n=1)^(N-1)n^(-s)+N^(1-s)/(s-1)+N^(-s)/2+R,
|R|<=|s(s+1)| N^(-sigma-1)/(8(sigma+1)).
This excludes s=1; denominator at the witness is directly enclosed away from zero. These are conservative analytic error bounds, not an assumption about zero locations. Interval implementation mpmath.iv at 30 decimal digits includes outward real/imag arithmetic; rely on its interval backend, not a formal proof assistant. Error discs enlarged to rectangles. No approximate gamma evaluation or unbounded zeta evaluation needed.

## Executed certificate
Local Python container, mpmath.iv/NumPy, command OPENBLAS_NUM_THREADS=1 python /tmp/pz106.py exited 0. N=1024 both zeta sums, N=4096 Beta. Zeta(s) enclosure Re [-.187168540,-.180373302], Im [-.167634399,-.160839162]; zeta residual bound .003397618235, zeta(s+1) residual .000001866683; Beta enclosure Re [.420682017,.483189649], Im [-.509282183,-.446774551], residual .031253815396. sH(s) interval Re [-.391025753550146,-.318432962987040], Im [-.091055240023243,-.018467548474386] (printed endpoints rounded; use wider bounds for conclusion). Exploratory direct 40-digit mpmath scan, not certified, gave Re=-.3596972374432185 at same s; no reliance on scan for proof.

18 independent conservative coupled mechanical network forced-response checks, flat, generic power-law, 16 seeded random onsite/spring profiles, n=32, unit masses, positive stiffness, same unit static compliance normalized at port. Exact harmonic-exponential resolvent calculation rather than transient time integration; force quadrature energy/work identity tested separately. Re Y flat 1.70402848699, power .0602821131895, random min/max .0686211835570/162.706064877, all positive; max relative work/energy discrepancy 5.70e-16. Different material spectra not matched apart from compliance, no physical measurement or continuous broadband limit. Parameters, scale, controls and witness selection investigator decisions. No CI or independent laboratory execution. This rules out a narrowly specified echo realization even without attempting the unpaid arithmetic cancellation estimate. It does not constitute a new fundamental law.

Replay (the executed code; float conversion in box is unused diagnostic and can be removed):
~~~python
from mpmath import iv
import numpy as np
iv.dps=30
s=iv.mpc('0.25',14)
def box(r):
    return iv.mpc(iv.mpf([-r.b,r.b]),iv.mpf([-r.b,r.b]))
def zeta_bound(s,N):
    z=sum((iv.exp(-s*iv.ln(n)) for n in range(1,N)),iv.mpc(0))
    z+=iv.exp((1-s)*iv.ln(N))/(s-1)+iv.exp(-s*iv.ln(N))/2
    sig=s.real
    err=abs(s*(s+1))*iv.exp((-sig-1)*iv.ln(N))/(8*(sig+1))
    return z+box(err),err
def beta_bound(s,N):
    c=iv.mpf(1); b=iv.mpc(0)
    for k in range(N):
        b+=2*c/(s+2*k); c*=iv.mpf(2*k+1)/(2*k+2)
    err=2/iv.sqrt(N-1)
    return b+box(err),err
z,e=zeta_bound(s,1024); zz,ee=zeta_bound(s+1,1024); b,be=beta_bound(s,4096)
y=s*(s-1)/(s+1)**2*b*z/zz
print('Z',z,'errors',e,ee,'B',b,'err',be,'Y',y,flush=True)
assert y.real.b < iv.mpf('-.25')
rng=np.random.default_rng(106); n=32; k=np.arange(1,n+1); S=.25+14j
for typ in ['flat','power','random']:
    vals=[]
    for rep in range(1 if typ!='random' else 16):
        w=np.full(n,10.) if typ=='flat' else 4*(k**.35) if typ=='power' else rng.uniform(4,18,n)
        g=np.ones(n-1)*16 if typ=='flat' else 16*(k[:-1]**(-.4)) if typ=='power' else rng.uniform(4,28,n-1)
        D=np.diff(np.eye(n),axis=0); K=np.diag(w*w)+D.T@np.diag(g)@D
        f=np.eye(n)[0];f/=np.sqrt(f@np.linalg.solve(K,f))
        q=np.linalg.solve(K+S*S*np.eye(n),f);v=S*q
        Y=f@v
        E=(np.vdot(v,v)+np.vdot(q,K@q)).real/2
        W=Y.real/(2*S.real)
        error=abs(E-W)/max(E,1e-15)
        assert W>0 and error<1e-11
        vals.append((Y.real,W,error))
    print(typ,'min/max Y',min(a[0] for a in vals),max(a[0] for a in vals),'max error',max(a[2] for a in vals))
~~~

RESUME: manager audit requested of Beta factor, trapezoid bound, interval backend and physical port identification. P1/G1 OPEN. Distinguish scattering from collocated mechanical work; do not repeat generic oscillator sweeps or claim all passive realizations excluded. Next investigate whether a cross-port transfer with independently calibrated energy budget and causal delay can produce an arithmetic-sensitive observable without encoding the echo. Coordinate with Scattering and manager to avoid duplication. No user-facing routine notification.
