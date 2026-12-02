# P-U19 — spatially derived nonlinear string selection rules, 2026-12-02 UTC

P1 OPEN. URT Spiral Structure lane. Scoped analysis and finite experiments: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. No user notification warranted. Preflight: AGENTS.md; docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c); current BOARD.md (753a93f9cc893eb4eaebf903f7f386ee2b269f04, M21); U17/U18 exact branch records. U17 separated equilibria depend on separate adiabatic actions; U18 two-mode resonance cancellation depended on independently selectable material coefficients and frequency tuning. This cycle follows M21 and U18 spatial-overlap/third-mode/asymmetry handoff. U19 path was absent before write. Full historical transcripts, unrelated Cathedral ledgers and U9 raw data not reread. No alterations to prior records, board, gates, workflows or schedules.

## Hypothesis and physical models

Does the actual spatial overlap of nonlinear wave modes generate universal mode conversion without tuning a separate oscillator's stiffness? Compare two distinct conservative constitutive laws on the same fixed-end string. Neither is assumed fundamental; both are standard-type effective elastic models derived here from their energy functionals. No arithmetic, golden or zeta frequencies are supplied. Set x=pi X/L, dimensionless time=pi c t_phys/L, displacement normalized by independently specified U; c is the small-amplitude tension wave speed. Use inner product <f>=(2/pi) integral_0^pi f dx, u=sum_j q_j sin(jx), unit modal inertia. Energy unit rho L U^2 (pi c/L)^2/2 for line density rho. Let beta>=0 denote dimensionless bending stiffness; w_j^2=j^2+beta j^4, with simply supported ends for the bending control. Dimensionless nonlinear coefficient g>0 is independently measurable, not fitted to any arithmetic target.

Global stretching energy H_G=(sum_j(p_j^2+w_j^2 q_j^2))/2 + g (sum_j j^2 q_j^2)^2/4. This is the quasi-static uniform extra-tension model; longitudinal dynamics and retardation are omitted. Local strain energy H_L=(sum_j(p_j^2+w_j^2 q_j^2))/2 + g <(1+d cos x) u_x^4>/4, |d|<1. This is a separate local constitutive control, not a derivation of actual global string stretching. Both positive Hamiltonians give reciprocal dynamics and exactly conserved energy. No damping, externally prescribed pump or mode amplitudes after initialization.

### Exact global pure-mode invariance and small-amplitude transverse stability

At beta=0, H_G gives q_j''+j^2(1+g sum_k k^2 q_k^2)q_j=0. Every single-mode subspace is exactly invariant, so initial q1=A, p1=0 and all other modes exactly zero cannot excite any other mode for any amplitude in this model. Linearization for a nonzero transverse seed gives y_j''+j^2(1+g q1(t)^2)y_j=0. The exact first mode is A cn(sqrt(1+e)t | m), e=g A^2, m=e/[2(1+e)]. Its angular frequency Omega=1+3e/8+O(e^2) from the elliptic period. In phase theta=Omega t, transverse coefficient becomes j^2[1-e/4+(e/2)cos(2 theta)]+O(e^2).

For any fixed integer j>=2, over theta in [0,pi] the first-order interaction-picture matrix has only the constant detuning contribution: multiplication by cos(2 theta) integrates to zero against the constant and frequency-2j factors of the unperturbed fundamental solution. In coordinates (y,y_theta/j), the unperturbed evolution is exp(j theta J), J=[[0,1],[-1,0]]. After removing (-1)^j, the first-order integrated correction is -j*pi*e*J/8. Thus eigenvalues of the signed monodromy split with imaginary first derivatives +/- i j*pi/8. For fixed j and sufficiently small positive e, they are a nonreal conjugate pair; exact real determinant one implies unit modulus. Signed Floquet phase magnitude j*pi*e/8+O(e^2). This proves linear transverse stability for each fixed j, not uniform stability in infinitely many j, arbitrary multimode stability, or nonlinear Lyapunov stability. It is a physical obstruction to autonomous weak-pump conversion in this specific global constitutive law. Crucially, self-detuning is O(e), whereas higher parametric resonance gaps at bare integer j>=2 do not open at first order.

### Exact local overlap gives a different prediction without tuning

At beta=d=0, the local force from pure q1 is -g*j*q1^3 <cos(jx) cos^3 x>. Orthogonality and cos^3 x=(3cos x+cos3x)/4 yield only j=1 and j=3; self-force -3g q1^3/4 and direct third-mode force -3g q1^3/4. The first-mode-only subspace is not invariant. For fixed time and A->0 at fixed g (finite Galerkin dimension >=3), q1=A cos t+O(g A^3) and
 q3''+9 q3 = -(3g A^3/16)(3 cos t + cos 3t)+O(g^2 A^5).
With zero third-mode displacement and momentum initially, the resonant component is -(g A^3/32)t sin 3t; the nonresonant component is proportional to cos t-cos 3t. At t=2*pi*n, p3/(3A)=-g A^2 t/32+O(g^2 A^4) for fixed n, with n-dependent remainder. No long-time uniform approximation claimed; self-detuning and feedback matter. The independent physical observable is signed third-mode velocity at integer bare periods versus amplitude/material scaling, not merely a Fourier peak. Under d!=0, additional exact initial forces are F2=-g*d*A^3 and F4=-g*d*A^3/2, obtained from cos^4 x=(3+4cos2x+cos4x)/8. This asymmetry excites even modes; reflection flips their signs. Odd-only subspace remains invariant for d=0.

For beta>0, w3 != 3 w1, so at leading order the third-mode forcing harmonics w1 and 3w1 are off resonance. Their responses from zero initial conditions are bounded for fixed beta>0 at this order, unlike the secular nondispersive result; the perturbation is not uniform as beta->0. A generic higher-power constitutive control replaces quartic energy by g <u_x^6>/6. Since cos^5 x=(10cos x+5cos3x+cos5x)/16, it produces third and fifth resonant components -(25g A^5/512)t sin3t and -(g A^5/512)t sin5t, respectively. Both spatial and temporal overlaps contribute the same factors, so the leading normalized resonant amplitudes now scale as g A^4 t. No special irrational ratio or logarithmic phase law follows.

## Executed local experiment

Python NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. Final script exited zero. 16 global exact-orbit monodromies (4 amplitudes x 4 transverse modes), 30 quartic/global reduced dynamics (10 baseline, 12 control, 6 seeded randomized g/A, 2 matched long baseline), and six higher-power dynamics. Midpoint quadrature integrates the finite cosine polynomials exactly in exact arithmetic: M=4N+4, max harmonic 4N+1 for asymmetric quartic and 6N for sextic, all less than 2M. Two spatial cutoffs test Galerkin sensitivity, not rigorous continuum error or existence through shock formation. Energy measured on 1001 time samples. No externally measured data.

Global signed halftrace lies strictly inside (-1,1) in all 16 cases, determinant error <=3.411e-13. At e=.01 for j=2,3,4,5, absolute Floquet shift divided by j*pi*e/8 is .995131,.994874,.994802,.994771. At e=.08 ratios .96246,.96060,.96005,.95982. No inference for untested high modes.

Quartic local, N=15, rows (A, bare periods, tau=g A^2 t, signed p3 divided by leading value, peak phase-space amplitude3/A):
 .04,1,.0100531,1.00260292,.000314992318
 .04,4,.0402124,1.00182563,.00125991166
 .08,1,.0402124,1.00978913,.00126990791
 .08,4,.160850,.99732519,.00507498513
 .12,4,.361911,.95707801,.0115085709.
All symmetric even-mode peak amplitudes <6e-18 in these cases. Six independent seeded amplitude/material controls gave signed ratio 1.001317 to 1.003981. This is not evidence of a universal spectrum.

Matched A=.08, 12 first-mode periods, N=15, peak mode-3 and mode-2 amplitudes normalized by A:
 global null beta=d=0: 0,0
 local beta=d=0: .0151083142, <4e-18
 local d=+.4 or -.4, beta=0: .0150725479,.00101316455
 local beta=.03,d=0: .00178624214,<3e-18
 local beta=.1,d=0: .000778422044,<2e-18
 local beta=.03,d=.4: .00178306015,.000908218238.
Thus dispersion reduces the measured third-mode amplitude by factors ~8.46 and ~19.41 on this finite horizon; periods in physical time differ slightly with beta. Peak normalized amplitude is sqrt(q_j^2+p_j^2/w_j^2)/A, not energy fraction. Maximum paired-cutoff difference in the listed peak mode3 values below 5.1e-9. Maximum sampled relative total energy drift over all quartic/global dynamics 6.170e-9.

Sextic control N=15, one bare period, A=.15,.25,.35: signed p3/prediction 1.000446,1.003212,1.009386; p5/prediction 1.008338,1.059392,1.157938. The initial uniform 15% p5 tolerance failed at A=.35 (finite-amplitude deviation 15.8%); reran with the asymptotic assertion limited to A<=.25, retaining and reporting the larger amplitude rather than concealing it. Maximum energy drift <5.66e-10 in sextic tests. Leading perturbation is not a finite-amplitude bound.

## Reproduction (executed local Python; formatting only)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipj,ellipk
from math import pi
def global_test(e,j,rt=2e-12):
    m=e/(2*(1+e)); T=2*ellipk(m)/np.sqrt(1+e)
    def rhs(t,y):
        c=ellipj(np.sqrt(1+e)*t,m)[1]
        return (np.array([[0,1],[-j*j*(1+e*c*c),0]])@y.reshape(2,2)).ravel()
    s=solve_ivp(rhs,[0,T],np.eye(2).ravel(),method='DOP853',rtol=rt,atol=rt*.03)
    assert s.success
    M=s.y[:,-1].reshape(2,2);det=np.linalg.det(M);tr=np.trace(M)*(-1)**j/2
    return tr,np.arccos(np.clip(tr,-1,1))/(j*pi*e/8),abs(det-1)
for e in [.08,.04,.02,.01]:
    for j in [2,3,4,5]:
        tr,rat,err=global_test(e,j)
        print(e,j,tr,rat,err)
        assert abs(tr)<1 and err<1e-9
        if e<=.02: assert abs(rat-1)<.05
def local(A,g,d,b,N,cycles,rt=2e-10,kind='local'):
    j=np.arange(1,N+1);M=4*N+4;x=pi*(np.arange(M)+.5)/M
    D=j[:,None]*np.cos(j[:,None]*x);w=1+d*np.cos(x);w2=j*j+b*j**4
    def rhs(t,y):
        q,p=y[:N],y[N:];ux=q@D
        if kind=='local':force=-g*(2/M)*(D@(w*ux**3))
        else:force=-g*j*j*q*np.sum(j*j*q*q)
        return np.r_[p,-w2*q+force]
    def energy(y):
        q,p=y[:N],y[N:];ux=D.T@q
        if kind=='local':v=g/4*(2/M)*(w@(ux**4))
        else:v=g/4*np.sum(j[:,None]**2*q*q,axis=0)**2
        return np.sum(p*p+w2[:,None]*q*q,axis=0)/2+v
    T=cycles*2*pi/np.sqrt(w2[0]);y0=np.zeros(2*N);y0[0]=A
    force=rhs(0,y0)[N:]
    exp3=-3*g*A**3/4 if kind=='local' else 0
    exp2=-g*d*A**3 if kind=='local' else 0
    assert abs(force[2]-exp3)<1e-12 and abs(force[1]-exp2)<1e-12
    s=solve_ivp(rhs,[0,T],y0,method='DOP853',rtol=rt,atol=rt*.03,t_eval=np.linspace(0,T,1001))
    assert s.success
    E=energy(s.y);drift=max(abs(E/E[0]-1));q,p=s.y[:N],s.y[N:]
    amp=np.sqrt(q*q+p*p/w2[:,None])/A
    tau=g*A*A*T;rat=-p[2,-1]/(3*A*tau/32)
    peak3=max(amp[2]);peak2=max(amp[1]);tail=max(np.sqrt(np.sum(amp[3:]**2,axis=0)))
    assert drift<1e-7
    return tau,rat,peak3,peak2,tail,drift
for A,cycles in [(.04,1),(.04,4),(.08,1),(.08,4),(.12,4)]:
    for N in [7,15]:
        r=local(A,1,0,0,N,cycles);print(A,1,0,0,N,cycles,*r)
        if r[0]<.06:assert abs(r[1]-1)<.07
        assert r[3]<1e-10
for d,b,k in [(0,0,'global'),(.4,0,'local'),(-.4,0,'local'),(0,.03,'local'),(0,.1,'local'),(.4,.03,'local')]:
    for N in [7,15]:
        r=local(.08,1,d,b,N,12,kind=k);print(.08,1,d,b,N,12,k,*r)
        if k=='global':assert r[2]<1e-12
        if d!=0:assert r[3]>1e-5
rng=np.random.default_rng(20261202)
for _ in range(6):
    A=rng.uniform(.025,.065);g=rng.uniform(.4,1.6)
    r=local(A,g,0,0,9,1);print(A,g,*r);assert abs(r[1]-1)<.06
for N in [7,15]:print('matched baseline',N,*local(.08,1,0,0,N,12))
for A in [.15,.25,.35]:
    for N in [7,15]:
        j=np.arange(1,N+1);M=4*N+4;x=pi*(np.arange(M)+.5)/M;D=j[:,None]*np.cos(j[:,None]*x)
        def rhs(t,y):
            q,p=y[:N],y[N:];return np.r_[p,-j*j*q-(2/M)*(D@((q@D)**5))]
        y0=np.zeros(2*N);y0[0]=A;T=2*pi
        s=solve_ivp(rhs,[0,T],y0,t_eval=np.linspace(0,T,1001),method='DOP853',rtol=2e-10,atol=6e-12);assert s.success
        q,p=s.y[:N],s.y[N:];E=np.sum(p*p+j[:,None]**2*q*q,axis=0)/2+(2/M)*np.sum((D.T@q)**6,axis=0)/6
        dr=max(abs(E/E[0]-1));r3=-p[2,-1]/(3*A**5*T*25/512);r5=-p[4,-1]/(5*A**5*T/512)
        print(A,N,r3,r5,dr);assert dr<1e-7
        if A<=.25:assert abs(r3-1)<.1 and abs(r5-1)<.15
~~~

## Manager handoff / next

Actual spatial overlap and self-detuning overturn the generic two-mode exchange picture: global quasi-static stretching prevents exact pure-mode conversion and is linearly stable at sufficiently small amplitudes for each fixed transverse mode, whereas local quartic/sextic energy creates integer harmonic conversion with different material exponents. An asymmetric profile and dispersion independently alter the spectrum. These are ordinary elastic effects, not evidence of a new physical law, prime spectrum, or proof/disproof of RH. Retire this fixed-end weak-elastic-mode route as sufficient for universal occupation or geometry selection, without claiming a no-go for general waves. Independent audit: check signed first-order monodromy and spatial/temporal overlap constants. Next distinct investigation per U18: independently generated multiple propagation loops, with phase delays derived from actual energy-conserving geometry rather than prescribed logarithms; coordinate with manager to avoid marked-ring stress duplication (M21) and arithmetic-spectrum hopping lane. P1 remains OPEN; no notification.
