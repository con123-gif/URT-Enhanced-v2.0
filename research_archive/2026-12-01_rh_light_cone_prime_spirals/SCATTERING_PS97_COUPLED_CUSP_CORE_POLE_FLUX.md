# PS97 — nonseparable cusp/core: pole decay versus measured radiation and stored energy

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact reduced conservative model identities; numerical certificate local only. P1/G1 OPEN. No new fundamental law or RH proof. Manager audit requested, no routine notification.

Preflight: root AGENTS a45bff80, state 91e1c96f, research log 4fccb595 (head/tail), protocol ca67d897, continuity 61459cfd, CI summary e92f1236 (04:18, unrelated PASS), board c0dd0fc6 (M106 tail); PS96 source blob be3ceeebaa27333c3f1b2a0459daed6c14e45ef8, commit 1753962d21f02d230d195251c6b82b6ca4e67cdb. Read previous report and manager board. Recovered conversations Nov 30 cusp Fourier operator and trapping caveat; Dec 1 scattering/tail shift; Dec 5 I79/80 closed-channel mixing but no outgoing closed-channel flux; Dec 2 P-A14 long lifetime under barrier stiffness; PS91 equal threshold/perfect transmission with distinct bound energy; PS96 near-edge phase delay divergent while energy dwell vanishes. This calculation instead couples a finite core to the actual reduced hyperbolic cusp channels, comparing a pole width with direct boundary flux and independently integrated energy. Historical recovery incomplete, no novelty claim. Background: Petridis and Risager, Dissolving of cusp forms: higher-order Fermi's golden rules, DOI https://doi.org/10.1112/S0025579312001118 ; Levitin/Strohmaier cusp compact-core matching https://doi.org/10.1093/IMRN/RNZ157 . These establish that general resonance dissolution and boundary matching are known, not a new fundamental law. No old files, board, registry, gate or workflow changes.

## Model

Dimensionless curvature radius and wave speed 1 (restore length ell, time ell/c, frequency c/ell). Canonical real two-component scalar field obeys u_tt=-Hu, H=-d_r^2+V. Core -L<=r<=0, L=2, Neumann at -L, V=[[1/4,g c(r)],[g c(r),1]], real symmetric, four piecewise constant intervals. Cusp r>=0 has V=diag(1/4,1/4+a^2 exp(2r)), a=2pi, the exact two Fourier-channel canonical hyperbolic cusp potential, zero and first cosine mode; other channels omitted. Continuity of u,u' at 0. This is a designed reduced matrix waveguide, not the full modular surface nor an asserted geometric realization of the arbitrary core matrix. V positive definite for tested g, checked directly, so real wave energy H_field=(1/2) integral (|u_t|^2+|u_r|^2+u^T V u) is nonnegative and flux -u_t^T u_r. The essential spectrum begins at 1/4 (free open channel; closed channel confining; finite core cannot change essential spectrum). Below and above threshold refer to lambda=omega^2, not a time-decay exponent. No primes, zeta amplitudes, golden ratios or measured parameters supplied.

Use z=omega^2, k=sqrt(z-1/4) continued from positive real, positive Re omega. Closed decaying solution f=K_(ik)(a exp r); m=f'(0)/f(0). Let Q(z,g) be the 4x2 transfer matrix mapping arbitrary core left values with Neumann derivative to (u,u') at 0. B=Q_deriv-diag(ik,m)Q_value. Outgoing pole det B=0 (open exp(ikr), closed decay), while unit incident real-frequency exp(-ikr) solves Bv=(-2ik,0)^T, R=u0(0)-1. Conservation gives |R|=1 for real z>1/4. A pole can be arbitrarily close to real axis even though this threshold stays fixed.

## Exact pole-width / flux identity and perturbative prediction

For a pole, integrate the spatial equation on core plus closed cusp only (exclude the divergent outgoing open tail), multiply by conjugate field, and integrate by parts. Neumann left boundary, cancellation of closed-channel interface terms, vanishing closed tail, and outgoing u0'=ik u0 at interface give

Im z * N = -Re k |u0(0)|^2,
N = integral_core |u|^2 + integral_closed_cusp |u1|^2.
Gamma = -2 Im omega = Re k |u0(0)|^2 / (Re omega N).

This is an exact pole identity, not a global finite-energy eigenstate or proof that a pulse has pure exponential late-time decay. In particular, positive local energy with outgoing radiation does not fix Gamma=1/4 or any other constant. For the g=0 closed-channel bound mode lambda0 in (1,1.8), left amplitude 1, q=sqrt(lambda0-1), core u1=cos(q(r+L)), with closed cusp continuation. The scalar matching root is simple by the positive total norm (Wronskian derivative); the uncoupled open matching factor -k sin(kL)-ik cos(kL) is nonzero. Local analytic root exists by implicit function theorem, even in g by changing sign of open component. The uncoupled eigenvalue is embedded and invisible to the open channel. At first order in g integrate the open equation u0''+k0^2 u0=g c u1 against cos(k0(r+L)) and use boundary conditions:

u0(0) = g I/(ik0 cos(k0 L)+k0 sin(k0 L))+O(g^3),
I=integral_-L^0 c(r) cos(k0(r+L)) cos(q(r+L)) dr.
Gamma = g^2 I^2/(omega0 k0 N0)+O(g^4).

All variables calibrated from uncoupled physics; no fit. Nonzero overlap yields quadratic dissolution, zero overlap removes this leading term (higher terms not determined here). N0=L/2+sin(2qL)/(4q)+cos(qL)^2 integral_0^infty |f(r)/f(0)|^2 dr. Predicted coefficient is shape-dependent even at fixed cusp, bare core and RMS g. This is the usual golden-rule mechanism, now with explicit radiation identity; not evidence of an arithmetic law.

## Independent energy vs phase at real frequencies

N_s defined as above for a real scattering state. Differentiate the spatial equation with respect to omega; boundary Wronskian gives N_s omega/k = d arg R/d omega + omega Im R/k^2 (unit incident amplitude, reference plane 0). Integrating derivative plus potential energies separately gives integral(|u'|^2+u^*Vu)=omega^2 N_s-2k Im R. Canonical time-averaged localized energy divided by incident flux omega k/2 is therefore tau_E=omega N_s/k-Im R/omega. These distinguish real storage from reflection delay without using the latter as a proxy; unlike PS96, k stays nonzero and actual localized energy dwell diverges near the narrow resonance. They are canonical reduced-field energies; an actual geometric matching may contain additional interface terms. No time-domain pulse was evolved. Gamma is the energy envelope exponent of a pure pole contribution; the late-time continuum tail may dominate.

Falsifiable physical prediction: build or simulate a two-mode conservative guide with one open channel and a narrowing higher-mode cusp, independently calibrate uncoupled trapped frequency, spatial overlap and RMS mixing, vary the mixing strength at fixed thresholds, measure complex resonance frequency and integrated core/closed-channel energy, and compare with outgoing open radiation. Halving small g quarters the resonance width if overlap nonzero; changing mixing profile at same g changes its coefficient. Probe with bandwidth much smaller than width for monochromatic dwell measurement. Loss, imperfect matching, omitted modes, finite-length cusp, preparation and finite bandwidth are limitations. Full 2D modular surface, reciprocal shape dynamics and time-domain escape not implemented. Geometry, core lengths, material matrix, profiles, sampling and g chosen by investigator, not selected by nature. No claim of universal falsification of RH-as-physics.

## Execution receipt

Local container Python SciPy/NumPy/mpmath. 12 complex pole and corresponding real scattering calculations, 3 independent uncoupled overlap quadratures (constant, power-law, seeded random RMS normalized profiles), plus g=0 matching root. First run with direct Bessel quadratures timed out after six printed calculations; replaced tail sampling with independent backward ODE and exact Bessel endpoint derivative. Final run completed, all programmed assertions passed. No changed tolerances to disguise failed assertions. Tail cutoff 1.6, finite quadrature, observed error not rigorous error bound. No mesh/tail refinement or time trajectory; no CI claim.

lambda0=1.5341828489540166, N0=1.0748363187593517. Predicted Gamma/g^2: flat 0.36991792479428703; power 0.6842687781271407; random 0.47312011072279914. At g=.01 measured ratios respectively .36984255241958425, .6841549569018953, .4730405751495533; last pair exponents 1.999118146327626, 1.999279909850815, 1.9992723625468227. At g=.08 and .01 flat widths .002336855955534979 and .000036984255241958425; localized energy dwell 1716.2128111049576 and 108158.65782287758, respectively; phase delay 1716.058105016997 and 108158.46700869658. Max measured relative pole-flux mismatch 4.0325520700434936e-12; max abs(|R|-1) 7.771561172376096e-16. Real-frequency dwell and phase identities checked at relative tolerance 2e-6. No independent audit.

Replay final executed code as ps97.py, OPENBLAS_NUM_THREADS=1 python ps97.py:

~~~python
import numpy as np
from scipy.linalg import expm
from scipy.optimize import root,brentq
from scipy.integrate import simpson,solve_ivp
import mpmath as mp
mp.mp.dps=28
L=2.;a=2*np.pi; rng=np.random.default_rng(971206)
profiles={'flat':np.ones(4),'power':np.array([1/(1+x*x) for x in [.25,.75,1.25,1.75]]),'random':rng.uniform(.5,1.5,4)}
profiles={n:v/np.sqrt(np.mean(v*v)) for n,v in profiles.items()}
def cusp(z,r=0):
    x=mp.mpf(a)*mp.exp(r); nu=1j*mp.sqrt(complex(z)-.25)
    f=mp.besselk(nu,x); fp=-x*(mp.besselk(nu-1,x)+mp.besselk(nu+1,x))/2
    return complex(f),complex(fp)
def tail(z,rs):
    f,fp=cusp(z,rs[-1]);m=fp/f
    sol=solve_ivp(lambda r,y:[y[1],(.25+a*a*np.exp(2*r)-z)*y[0]],[rs[-1],0],[1+0j,m],rtol=1e-10,atol=1e-12,dense_output=True)
    assert sol.success
    return sol.sol(rs)/sol.y[0,-1]
def mat(z,g,p):
    A=[]
    for c in p:
        V=np.array([[.25,g*c],[g*c,1.]])
        assert np.linalg.eigvalsh(V)[0]>0
        A.append(np.block([[np.zeros((2,2)),np.eye(2)],[V-z*np.eye(2),np.zeros((2,2))]]))
    return A
def port(z,g,p):
    Q=np.vstack([np.eye(2),np.zeros((2,2))]).astype(complex)
    for A in mat(z,g,p): Q=expm(A*L/len(p))@Q
    f,fp=cusp(z); m=fp/f; k=np.sqrt(z-.25+0j)
    B=Q[2:]-np.diag([1j*k,m])@Q[:2]
    return B,Q,k,m

def pole(g,p,z0):
    def fun(x):
        B,*_=port(x[0]+1j*x[1],g,p); d=np.linalg.det(B);return [d.real,d.imag]
    sol=root(fun,[z0,-g*g*.1],tol=1e-11);z=complex(*sol.x)
    assert np.linalg.norm(fun(sol.x))<1e-9
    B,Q,k,m=port(z,g,p);_,_,vh=np.linalg.svd(B);v=vh[-1].conj();w=Q@v
    assert np.linalg.norm(B@v)<1e-8
    # core norms integrated independently by propagating the state at 101 nodes per segment
    N=0.;u=np.r_[v,[0j,0j]];h=L/len(p)
    for A in mat(z,g,p):
        step=expm(A*h/100); vals=[]
        for j in range(101):
            vals.append(np.vdot(u[:2],u[:2]).real)
            if j<100:u=step@u
        N+=simpson(vals,dx=h/100)
    # closed cusp norm from independent Bessel values (finite tail)
    rs=np.linspace(0,1.6,801)
    Nc=abs(w[1])**2*simpson(abs(tail(z,rs)[0])**2,x=rs)
    # use real-frequency scattering at Re z; unit incident amplitude
    Br,Qr,kr,mr=port(z.real,g,p);vsc=np.linalg.solve(Br,[-2j*kr,0]);wr=Qr@vsc;R=wr[0]-1
    # integrate independently norm and time-averaged canonical energy for real scattering
    Ns=0.;Es=0.;u=np.r_[vsc,[0j,0j]];h=L/len(p);om=np.sqrt(z.real)
    for A in mat(z.real,g,p):
        V=A[2:,:2]+z.real*np.eye(2);step=expm(A*h/100);ns=[];es=[]
        for j in range(101):
            y=u[:2];dy=u[2:];ns.append(np.vdot(y,y).real);es.append((z.real*np.vdot(y,y).real+np.vdot(dy,dy).real+np.vdot(y,V@y).real)/4)
            if j<100:u=step@u
        Ns+=simpson(ns,dx=h/100);Es+=simpson(es,dx=h/100)
    ys,ds=tail(z.real,rs)*wr[1]
    Ns+=simpson(abs(ys)**2,x=rs);Es+=simpson(((z.real+.25+a*a*np.exp(2*rs))*abs(ys)**2+abs(ds)**2)/4,x=rs)
    flux=om*kr.real/2; dwell=Es/flux
    def reflection(omega):
        B,Q,k,m=port(omega*omega,g,p);v=np.linalg.solve(B,[-2j*k,0]);return (Q@v)[0]-1
    d=1e-3*abs(np.sqrt(z).imag);delay=np.angle(reflection(om+d)/reflection(om-d))/(2*d)
    # Wronskian: norm dwell = phase derivative + Im R/(k^2)*omega
    normd=om/kr.real*Ns
    assert abs(normd-delay-om*R.imag/kr.real**2)/normd<2e-6
    assert abs(dwell-normd+R.imag/om)/normd<2e-6
    rate=-2*np.sqrt(z).imag; predicted=k.real/np.sqrt(z).real*abs(w[0])**2/(N+Nc)
    err=abs(rate/predicted-1)
    assert err<2e-6 and abs(abs(R)-1)<1e-8
    print('g',g,'z',z,'rate',rate,'ratio',rate/g**2,'fluxerr',err,'Rerr',abs(abs(R)-1),'energy dwell',dwell,'phase',delay,'norm',normd,'R',R,flush=True)
    return rate,err,abs(abs(R)-1),dwell,delay,normd,R,kr.real,om
p=profiles['flat'];z0=brentq(lambda z:port(z,0,p)[0][1,1].real,1.1,1.8)
print('z0',z0, 'profiles',profiles,flush=True)
for name,p in profiles.items():
    rows=[pole(g,p,z0) for g in [.08,.04,.02,.01]]
    assert abs(rows[-1][0]/rows[-2][0]*4-1)<.01
    print(name,'slope',np.log(rows[-2][0]/rows[-1][0])/np.log(2),flush=True)
print('all assertions passed')
~~~

Separate executed overlap check (execute definitions above before line p=profiles['flat']; then):
~~~python
z0=brentq(lambda z:port(z,0,profiles['flat'])[0][1,1].real,1.1,1.8);k=np.sqrt(z0-.25);q=np.sqrt(z0-1);w=np.sqrt(z0);rs=np.linspace(0,1.6,801);N=L/2+np.sin(2*q*L)/(4*q)+np.cos(q*L)**2*simpson(abs(tail(z0,rs)[0])**2,x=rs)
for name,p in profiles.items():
    I=0
    for j,c in enumerate(p):
        x=np.linspace(j*L/4,(j+1)*L/4,1001);I+=c*simpson(np.cos(k*x)*np.cos(q*x),x=x)
    print(name,'overlap',I,'coef',I**2/(w*k*N),'N',N)
~~~

Manager: audit flux sign, analytic root symmetry, first-order overlap and norm/phase identity; compare prior I79/80 and P-A14 scope. This is conventional Fermi golden rule rather than independent prime dynamics. RESUME HERE: stop repeating tunable single-mode resonances. Investigate whether a physically derived symmetry of multiple closed channels can force a collective radiation-null combination at fixed geometry, and whether a generic perturbation destroys it; compare actual overlap rank with arbitrary equal-threshold controls. Do not encode primes. Full modular core implementation still missing. No substantial discovery notification.
