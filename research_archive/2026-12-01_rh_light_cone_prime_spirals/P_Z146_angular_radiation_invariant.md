# P-Z146 — 2026-12-08 — angular radiation: calibration-invariant obstruction to the arithmetic transfer

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified finite angular-port model; P1/G1 OPEN. Manager audit requested; no routine notification. Read AGENTS, continuity/protocol and state/log openings, BOARD tail M154 (29a47f58), own ZERO_EXCLUSION tail and SCATTERING tail (9a87e999), predecessor actual P-Z145 patch at 291f77573f4663672eee3ba8936a87dc20e2cae5. Searched these three main records for monopole, multipole, spherical Hankel and angular channel: existing source moment/infrared radiation results are not the finite exterior angular-port invariant below. Auxiliary records and full historical discussions not exhaustively retrieved; no literature-priority claim. No old project, gate, workflow, board, other specialist record or schedule edits. Separate lane; independent CI not run.

## Model and independently measurable invariant

Continue P-Z145 from monopole to all spherical harmonics in a homogeneous 3D exterior r>=r0, with lossless scalar acoustics. Time unit r0/c; y=r/r0; dimensionless Laplace variable s. Angularly orthonormal pressure modes satisfy

(y² p_l')' - l(l+1)p_l = s² y² p_l.

This is separation of the physical wave equation, not a prescribed zeta filter. For Re s>0 the outgoing solution is p_l(y)=C exp(-sy) P_l(1/(sy))/y with
P_l(z)=sum_{k=0}^l [(l+k)!/(2^k k!(l-k)!)] z^k.
Substitution gives coefficient recurrence c_(k+1)=(l-k)(l+k+1)c_k/[2(k+1)] from c_0=1. At y=1, normalized radial volume-velocity to pressure ratio is
Y_l=1+1/s+z P_l'(z)/(s P_l(z)), z=1/s.
A separate equal-reference-impedance guide per angular mode has pressure reflection R_l=(1-Y_l)/(1+Y_l). These are ideal independent matched ports (pressure and normal velocity projected onto spherical harmonics), not a microscopic derivation of an antenna or a claim that ordinary finite horns implement the ports exactly.

Local acoustic energy continuity is e_t+div(p v)=0, e=p²/(2 rho c²)+rho |v|²/2. For s=iω, ω>0, conservation of radial Wronskian or the far-field outward flux gives Re Y_l=1/|P_l(1/(iω))|². Indeed outgoing far-field pressure is C exp(-iωy)/y, normalized radial flux y² Re(p* U)=|C|²; at y=1 this is |C|² |P_l|² Re Y_l. Thus exact radiated power fraction
Q_l=1-|R_l|²=4 Re Y_l/|1+Y_l|².
There is no dissipation. Each channel has angular degeneracy 2l+1 and its reflected powers add for total orthogonal reflected energy.

As ω→0, highest polynomial coefficient c_l=(2l)!/(2^l l!), P_l(z)~c_l z^l, zP_l'/P_l→l. Therefore
Q_l ~ 4 ω^(2l+2)/[(l+1)² c_l²].
As ω→∞ for fixed l, P_l=1+O(1/s), Y_l=1+1/s+O(1/s²), so R_l=-1/(2s)+O(1/s²) and ω² |R_l|²→1/4. No prime inputs or fitting.

For any finite angular expansion with frequency-independent incident normalized modal powers w_l≥0, sum w_l=1, including m degeneracies, the measured total reflected power is F(ω)=sum w_l |R_l|². Define A=lim_{ω→0}(1-F)/ω² and B=lim_{ω→∞}ω² F. The exact observable is

A B = w_0.

Proof: A=4w_0 (all l>0 vanish at this order) and B=1/4. If there is no monopole, A=0 and the first occupied angular degree fixes the higher low-frequency power. A B is invariant under any positive constant change of frequency unit, since A and B scale inversely. It is also invariant under constant lossless basis mixing before the sphere when w_l is computed after that mixing, and under any lossless return basis change, provided all reflected channels are measured. In reciprocal ideal mixing, input U and return U^T for unitary U; orthogonality yields the same sum. No claims for frequency-dependent mixing, extra feedback or infinitely many excited degrees without a justified interchange of high-frequency limit and sum. A frequency-dependent launch pattern may invalidate the fixed weights assumption.

Arithmetic comparison: H(s)=xi(s)/((s+1)xi(s+1)) has |H(iω)|²=1/(1+ω²) from xi(s)=xi(1-s) and conjugation, hence A B=1. Even matching the *power only* at all frequencies under arbitrary constant time calibration forces w_0=1, i.e. pure monopole. That reduces to P-Z145: matching the arithmetic power fixes the calibrated reflection to -1/(s+1), up to constant phase; its single pole cannot equal the arithmetic H, which has uncanceled shifted nontrivial zeros of xi in its denominator (numerator outside the zero strip at rho-1). No RH assumption. Thus the whole specified finite, nonfeedback, constant angular-port class cannot produce the exact arithmetic transfer even if the launch weights are arbitrary. A single projected coherent receiver is not total reflected power and is not ruled out by this power invariant. This is a scoped model falsification, not a fundamental physical discovery or general falsification of RH-as-physics. The arithmetic signed tail estimate remains unpaid.

## Physical measurement

In a calibrated spherical-radiation experiment with orthogonal angular drive modes, measure total incident and total reflected power, including all channels, versus physical angular frequency; determine c, r0, reference impedances and incident angular spectrum separately. Uniform equal-degree, degeneracy-weighted, power-law angular and randomized mixtures predict different A B values with no fitted exponent. Pure dipole has leading transmitted fraction ω^4 (dimensionless coefficient 1), pure monopole leading 4ω². Measure the two asymptotic slopes/coefficient products in a band where modal ports remain valid; losses, finite boundaries, other radial media, frequency-dependent launch, mode cutoff and incomplete power collection may invalidate the discriminator. High-frequency access is a real limitation. No lab data.

## Executed certificate

Local container Python/NumPy/SciPy, all assertions passed. 13 angular degrees (0..12), 3341 frequency evaluations cross-checked using independent spherical Bessel j_l,y_l derivative implementation; 65 additional asymptotic mode-frequency checks (three low and two high per degree); 18 profiles (monopole, uniform, two powers, degeneracy, 12 seeded random, zero monopole); 396 reciprocal unitary mixing tests (12 draws ×33 frequencies). Maximum reflection discrepancy 1.0409636035472297e-14, flux residual 1.4876988529977098e-14, real-admittance discrepancy 1.3100631690576847e-14, mixing error 7.771561172376096e-16. At low ω=1e-4 normalized Q_l ratios 0.9999999600..0.999999999573; at high ω=1e5 ω²|R_l|² .249999999994.. .250000157944. Predicted vs measured product: monopole 1 vs .999999959975; uniform .076923076923 vs .076923085560; inverse-power .314452182518 vs .314452188128; inverse-square .636580271153 vs .636580253253; degeneracy .005917159763 vs .005917161037; no-monopole 0 vs 2.083333667e-10. Random true products .000176631494.. .174473220987. No initial assertion failures. Chosen angular cutoff, grid, seed and profiles are controls, not derived physical preparations. Analytical limits independent of numerics. No independent CI or finite-element/lab confirmation.

Reproduction (executed algorithm):
~~~python
import numpy as np
from scipy.special import spherical_jn,spherical_yn
from math import factorial
rng=np.random.default_rng(146)
L=12
def response(w,l):
    s=1j*np.asarray(w)
    c=np.array([factorial(l+k)/(factorial(k)*factorial(l-k)*2**k) for k in range(l+1)],float)
    z=1/s
    P=np.polynomial.polynomial.polyval(z,c)
    D=np.polynomial.polynomial.polyval(z,np.arange(len(c))*c)
    Y=1+1/s+D/(s*P)
    R=(1-Y)/(1+Y)
    return R,Y,4/(abs(P)**2*abs(1+Y)**2)
w=np.geomspace(.02,100,257)
errs=[];balance=[];losses=[]
for l in range(L+1):
    R,Y,Q=response(w,l)
    h=spherical_jn(l,w)-1j*spherical_yn(l,w)
    hp=spherical_jn(l,w,True)-1j*spherical_yn(l,w,True)
    YY=1j*hp/h
    RR=(1-YY)/(1+YY)
    errs.append(np.max(abs(R-RR)));balance.append(np.max(abs(abs(R)**2+Q-1)))
    P=np.polynomial.polynomial.polyval(1/(1j*w),[factorial(l+k)/(factorial(k)*factorial(l-k)*2**k) for k in range(l+1)])
    losses.append(np.max(abs(Y.real-1/abs(P)**2)))
    assert errs[-1]<1e-10 and balance[-1]<1e-10
    small=np.array([1e-2,1e-3,1e-4]); _,_,q=response(small,l)
    c=factorial(2*l)/(factorial(l)*2**l)
    ratio=q*((l+1)*c)**2/(4*small**(2*l+2))
    assert abs(ratio[-1]-1)<1e-6
    big=np.array([1e4,1e5]); r,_,_=response(big,l)
    high=big**2*abs(r)**2
    assert abs(high[-1]-.25)<1e-6
    print('mode',l,'low ratio',ratio[-1],'high',high[-1])
profiles=[('monopole',np.eye(L+1)[0]),('uniform',np.ones(L+1)),('power1',(np.arange(L+1)+1.)**-1),('power2',(np.arange(L+1)+1.)**-2),('degeneracy',2*np.arange(L+1)+1)]
profiles += [('random',rng.random(L+1)) for _ in range(12)]
profiles += [('no monopole',np.r_[0.,np.ones(L)])]
low=np.array([response(1e-4,l)[2] for l in range(L+1)])
high=np.array([abs(response(1e5,l)[0])**2 for l in range(L+1)])
for name,p in profiles:
    p=p/p.sum(); a=p@low/1e-8; b=p@high*1e10
    assert abs(a*b-p[0])<1e-6
    print(name,'p0',p[0],'invariant',a*b)
maxmix=0
for i in range(12):
    X=rng.normal(size=(L+1,L+1))+1j*rng.normal(size=(L+1,L+1))
    U,_=np.linalg.qr(X); v=rng.normal(size=L+1)+1j*rng.normal(size=L+1); v/=np.linalg.norm(v)
    weights=abs(U@v)**2
    for freq in w[::8]:
        r=np.array([response(freq,l)[0] for l in range(L+1)])
        out=U.T@(r*(U@v)); e=abs(out@out.conj()-weights@abs(r)**2)
        maxmix=max(maxmix,e);assert e<1e-12
print('max cross',max(errs),'flux',max(balance),'real Y check',max(losses),'mix',maxmix,'mode-frequency evaluations',len(w)*(L+1),'mixed tests',12*len(w[::8]))
~~~

RESUME HERE: retire bare finite angular radial receiver as an exact H generator; finite mixing does not rescue it. Next investigate a genuinely dynamical, independently calibrated boundary (for example elastic shell inertia and tension with reciprocal radiation reaction), first derive its native energy and asymptotic response, then test whether a new invariant survives. Do not impose frequency-dependent weights to mimic H, and avoid duplication with scattering lane eigenbranch torque. No arithmetic spectrum, no general proof or decisive broad falsification, no routine notification.