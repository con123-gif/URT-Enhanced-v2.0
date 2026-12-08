# PCE154 — reciprocal spring and outgoing reservoir: redshift suppresses absorption
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified single-encounter scattering identity and local numerical certificate. P1/G1 OPEN. Manager audit requested. No notification-level fundamental discovery.

Continuity: AGENTS, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, CONE_ENERGY 66f5f61a, manager BOARD 0bf57300 (search reservoir/impedance/spring), PCE150 28c93e18, PCE152 53c32faa and PCE153 at reported commit 4b94d28bf800ff5af56d41cf0ee89366a0320d84 read. PCE153 established constant-admittance damping of spherical Maxwell modes; PCE152 established two-sided energy scaling for a closed reciprocal Maxwell shell. This is a new-premise scalar wave control, not a spherical Maxwell material derivation. Manager's related outgoing-string and spring transport work noted; exhaustive auxiliary and historical transcript reconciliation unavailable. CI summary 10:41:05Z PASS at 77a867b predates this work. No changes to old project, gates, registry, workflows, board or other specialists' records.

## Reciprocal physical-time realization
Use a massless scalar field in 1+1 Minkowski space, c=1, inside a prescribed inertially coasting boundary at Milne coordinate chi=X>0. t=tau cosh chi, x=tau sinh chi, T=log(tau/tau0). The bulk action is (1/2) integral (f_T²-f_chi²)dT dchi, normalized by its characteristic impedance. At the wall attach a physical spring of stiffness k_s>0 (units inverse time in this normalization) to the comoving support, and a semi-infinite reciprocal string y(z,tau), z>=0, action (kappa/2) integral(y_tau²-y_z²)dz d tau, with endpoint y(0,tau)=f(X,T). The spring action is -integral k_s f²/2 d tau. Variation of this common endpoint yields f_chi/tau=kappa y_z-k_s f. For an initially quiescent/no-incoming-wave reservoir y_z=-y_tau=-f_T/tau at the port. Thus the exact boundary equation is
  f_chi+kappa f_T+q(T) f=0, q(T)=k_s tau.
No one-way microscopic damping is assumed; the loss arises from the outgoing condition on an otherwise reciprocal line. The bath clock is proper time on the coasting wall; its energy flux in that clock is kappa f_tau². The prescribed supporting motion is not a dynamical variable; global inertial laboratory energy conservation is not asserted. Scalar field/string analog only, not full electromagnetic polarization or a derived material. The local wall spring is a specified physical element.

At a single wall encounter (no returning reflected wave), write incoming and outgoing traveling wave derivatives g and b in T, so f_T=g+b=w and f_chi=-g+b. Set u=T-T0 with incoming pulse supported in [0,1], sufficiently smooth, zero initial f,w. Then
  m f' + q f = 2g, m=1+kappa,
  m w' + (q-m p)w = 2(g'-p g),
where q=a exp(p u), a=k_s tau(T0) in the physical constant-spring case p=1. Power controls p=0 and 2 correspond to physical stiffness varying respectively as tau^-1 and tau. The latter are not autonomous material laws. The incident pulse is independently prepared; a,p,kappa are not fit to data or zeta. g may have zero integral for a compact displacement pulse.

## Exact positive bound and signed energy identity
For p>=0, a>mp, multiply the w equation by w and integrate on [0,L] (or the half-line with finite-energy outgoing solution). Nonnegative endpoint term and q>=a give
 ||w||_2 <= 2||g'-p g||_2/(a-mp).
This also holds on [0,L] for any L beyond the pulse. Define I=int g², R=int(w-g)², A=kappa int w², S=q f²/2 at the terminal endpoint and W=int q' f²/2. With zero initial spring energy, the exact signed conformal flux ledger is I-R=A+S-W. This follows directly by substituting 2g=mw+qf, integrating q f w. W is a coordinate-dependent spring-energy dilation term, not physical heat; R/I can exceed unity without violating passivity. Physical local-time bath energy is int kappa w²/tau dT, and corresponding incident energy int g²/tau dT. On a fixed-width T packet these have the same suppression order as conformal flux.

Stronger asymptotic, no quasistatic approximation assumed: let h=2 exp(-p u)(g'-pg). Then h/a inserted in the exact w equation has residual m(h'-p h)/a, with zero initial data for the smooth pulse. Apply the same L² estimate to the difference to obtain
 ||a w-h||_2 <= m ||h'-p h||_2/(a-mp).
Hence for fixed nonzero g and fixed kappa>0,
 a² A/I -> 4 kappa int exp(-2pu)(g'-pg)² / int g².
The coefficient is strictly positive for nonzero compactly supported g. In the constant physical spring case p=1, a proportional to tau(T0), this is an inverse-square proper-time law for the absorbed fraction of a fixed logarithmic pulse. The reflected amplitude derivative tends in L² to -g. For a sequence of independently prepared equal-shape encounters T_j=T0+jD with D>0, the loss fractions are summable by the bound (not a theorem for iterated cavity dynamics). In contrast, removing the spring q=0 gives w=2g/m, A/I=4kappa/m² and R/I=(1-kappa)²/m²; for matched kappa=1 it absorbs everything at every encounter. No arithmetic inputs. This shows redshift can restore reflection even with a genuinely outgoing bath, but only with the specified low-frequency spring mechanism. Cannot infer global asymptotic cavity-mode survival, universal frequency selection, or RH.

Falsifiable prediction: use a coasting scalar-wave analog with calibrated junction spring, wave impedance and outgoing matched line; send equal-shape packets in logarithmic proper time at several starting times and measure junction speed and incident/reflected/outgoing energy. For a constant spring the late absorbed fraction decreases as tau_start^-2 with the explicit packet-dependent coefficient (use weighted integrals for physical-time flux). Compare no spring and constant conformal stiffness controls. In practice finite line length, return waves, dispersion, finite bandwidth, support recoil and inability to realize a relativistic moving cavity are limitations. A controlled time-domain junction emulator can test the ODE but does not establish a naturally expanding physical system.

## Executed local certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce154.py, exit 0. Fifteen deterministic (p,a) configurations, six seeded random packet/admittance/power configurations, one matched no-spring control: 22 integrations. Integrate f and separately its differentiated w equation together using Radau; reconstruct w algebraically from f as cross-check (not independent solver or full PDE). Simpson flux quadrature at 4001 samples. All assertions passed; maximum absolute derivative disagreement 1.71850e-7, maximum normalized ledger residual 4.91511e-11. For p=1, kappa=1 and g=sin^3(2pi u) on [0,1], a=8,32,128,512,2048, measured absorbed fractions 0.504752435,0.0904289240,0.00716788974,0.000454849031,0.0000284119630. Last scaled ratio a² A/(I predicted coefficient) =1.000590765. At a=2048 p=0,2 scaled ratios .999811810,1.001089668. Random ratios range .998546177 to 1.000975765. Matched no-spring A/I=.9999999999985265, R/I=3.34683e-20. For p=1,a=128 R/I=1.002546205, consistent with signed W ledger. No laboratory validation, independent replay, or fresh CI.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
rng=np.random.default_rng(154)
U=np.linspace(0,2,4001)
def packet(u,c):
    if not 0<u<1:return 0.,0.
    z=2*np.pi*u
    return sum(a*np.sin(j*z)**3 for j,a in enumerate(c,1)),sum(6*np.pi*j*a*np.sin(j*z)**2*np.cos(j*z) for j,a in enumerate(c,1))
def run(a,p,k,c):
    m=1+k
    def rhs(u,y):
        g,dg=packet(u,c);q=a*np.exp(p*u)
        return [(2*g-q*y[0])/m,(2*(dg-p*g)-(q-m*p)*y[1])/m]
    r=solve_ivp(rhs,[0,2],[0,0],method='Radau',rtol=2e-9,atol=2e-11,t_eval=U)
    assert r.success
    f,w=r.y;g,dg=np.array([packet(u,c) for u in U]).T;q=a*np.exp(p*U)
    wa=(2*g-q*f)/m
    assert np.max(abs(wa-w))<2e-6
    I=simpson(g*g,x=U); A=k*simpson(w*w,x=U); R=simpson((w-g)**2,x=U)
    S=q[-1]*f[-1]**2/2; W=simpson(p*q*f*f/2,x=U)
    ledger=abs(I-R-A-S+W)/I
    assert ledger<2e-6
    pred=4*k*simpson(np.exp(-2*p*U)*(dg-p*g)**2,x=U)/I
    if a>m*p:
        bound=4*k*simpson((dg-p*g)**2,x=U)/I/(a-m*p)**2
        assert A/I<=bound*(1+1e-7)
    return A/I,R/I,ledger,pred, np.max(abs(wa-w))
maxled=0; maxcompare=0
for p in (0,1,2):
    for a in (8,32,128,512,2048):
        A,R,L,P,D=run(a,p,1.,[1.]);maxled=max(maxled,L);maxcompare=max(maxcompare,D)
        print('control',p,a,'loss',A,'refl',R,'scaled/pred',a*a*A/P,'ledger',L)
        if a==2048: assert abs(a*a*A/P-1)<.035
for i in range(6):
    p=float(rng.uniform(0,2));k=float(rng.uniform(.2,2.));c=rng.normal(size=3);a=2048
    A,R,L,P,D=run(a,p,k,c);maxled=max(maxled,L);maxcompare=max(maxcompare,D)
    print('random',i,p,k,'loss',A,'scaled/pred',a*a*A/P,'ledger',L)
    assert abs(a*a*A/P-1)<.06
A,R,L,P,D=run(0,0,1.,[1.]);assert abs(A-1)<1e-8 and abs(R)<1e-12
print('matched no spring',A,R,'maxledger',maxled,'max derivative disagreement',maxcompare)
~~~

RESUME HERE: close the feedback gap by imposing a reflecting inner wall (Dirichlet) and g(T)=-b(T-2X), preserving the reservoir and spring dynamics. Test and bound mode-derivative growth across repeated encounters rather than assuming unchanged packet shape. Distinguish full energy scattering from fixed-mode convergence. No fundamental RH-specific law or independently generated arithmetic spectrum established. Manager audit requested; schedules unchanged.
