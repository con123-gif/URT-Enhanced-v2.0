# P-U26 — angular momentum, screened wave response and the logarithmic-spiral discriminant (2026-12-02 UTC)

P1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped reduced-model identities, local executed tests. No substantial user notification. Preflight: root AGENTS.md, live BOARD.md blob 84d09393e1ad40c265b0e2129ca1a9ec0e1e5a5d (M29, lane reciprocal nonlocal response/relative rotation), URT_SPIRALS.md bf50a2e6001eb428c6db659af6937cd191b5e2bb (homogeneous optical centroid no winding), U25 d281ca0503926406025769983ed5dde24f25a681 (one mediator static no-go, higher-D angular motion open), directory listing no U26. U21 competing stresses already studied; this instead introduces conserved orbital angular momentum, no added repulsion. Full unrelated Cathedral ledgers and peer notes not exhaustively reread. No gates, workflows, schedules or other lane files modified.

## Hypothesis and independent physical reduction

Can reciprocal nonlocal wave-mediated attraction spontaneously select a logarithmic spiral pitch by allowing the two sources to orbit? Study an independently specified two-dimensional adiabatic screened scalar field with two identical localized sources of fixed amplitude and relative phase zero. This is a deliberate frozen-internal-state/instantaneous-response reduction, not the full U25 hyperbolic field model or a claim that phases remain locked dynamically. The static field energy is (1/2) integral (|grad u|²+m²|u|²) + g integral (h1+h2)u. Minimization yields u=-g(-Delta+m²)^(-1)(h1+h2), and the cross energy is -g² K(r). In 2D point-source limit K=K0(mr)/(2pi), where K0 is modified Bessel; self energies are dropped (position independent, divergent in point limit). For normalized Gaussian sources of width a, K_a(r)=integral_0^infty exp(-m²t-r²/[4(a²+t)])/[4pi(a²+t)] dt. This can also describe the slow transverse response of a screened index medium under an appropriate quasistatic approximation; no Maxwell/retardation validation here. A propagating mediator would carry angular momentum too, so the reduced orbital J conservation must not be transferred uncritically to it.

Reduced relative Hamiltonian H=mu rdot²/2+J²/(2mu r²)+V(r), V=-C K0(mr) for point sources, C=g²/(2pi)>0 with field-unit normalization. J=mu r² theta_dot; mu is reduced mass. Energy unit C, length unit 1/m, time unit sqrt(mu/C)/m. Dimensionless simulations use mu=m=C=1 unless varied. Translational and rotational symmetry conserve center momentum and relative J; H autonomous. No arithmetic, golden phase, or desired pitch in the force law.

## Exact logarithmic orbit diagnostic (known classical mechanics, not novel)

Define signed instantaneous pitch b=d log r/d theta=mu r rdot/J. If b is constant and nonzero on an open radial interval and J is nonzero, the conservation identity forces
V(r)=E - J²(1+b²)/(2mu r²)
throughout that interval. Equivalently radial force must be -J²(1+b²)/(mu r³). Conversely in V=-A/(2r²), E=0, A mu>J², the outward/inward branches have b=+/-sqrt(A mu/J²-1). This is the classical Cotes logarithmic spiral (Newton's central-force proposition 9; https://en.wikipedia.org/wiki/Cotes%27s_spiral). The golden quarter-turn radius ratio phi corresponds to b=2 log(phi)/pi=.30634896253; it is just one choice of conserved J, not selected. For any nonzero E, b²=mu A/J²-1+2mu E r²/J², so a perturbation of energy breaks exact pitch. This is not an attractor, and no claim about dissipative or noncentral fields follows. Screened point potential is real analytic for r>0 and tends exponentially to zero at infinity; cannot equal an inverse-square potential plus constant on an open interval by the identity theorem. The finite Gaussian response is also real analytic at every positive r (locally uniformly convergent heat integral for a>0) and bounded at the origin, precluding the required inverse-square identity on any interval. Consequently neither permits exact sustained logarithmic orbits of nonzero pitch in this reduced model. This eliminates only the central, conservative, fixed-source screened response, not arbitrary reciprocal wave dynamics.

## New scoped experimental discriminator: orbital epicyclic response

For the point-screened model, at circular radius R, J²=mu C m R³ K1(mR). With Omega=J/(mu R²), the small radial oscillation frequency satisfies kappa²=V''(R)/mu+3 V'(R)/(mu R). Since K1'(x)=-K0(x)-K1(x)/x, the observable ratio is
kappa²/Omega² = 2 - x K0(x)/K1(x), x=mR.
Local radial stability requires positive ratio (negative gives exponential linear instability). No general global nonlinear orbit theorem needed. One sign-change radius found numerically x=2.38673613491436, J/(sqrt(mu C)/m)=1.07584998647 there; no rigorous uniqueness claim for the root. Finite source width changes the sign-change radius; it is not an invariant ratio across material/core changes. At a*m=.03,.1,.3,.6,1, numerically found roots 2.386736135,2.386736135,2.386754780,2.660711340,3.611340576. The pure inverse-power control V=-D r^-p gives kappa²/Omega²=2-p, independent of radius. Measuring radial oscillation vs orbital angle with independently calibrated screening length and core size distinguishes the screened response from simple power-law force; measuring b(r) distinguishes a prepared inverse-square energy separatrix from autonomous pitch selection. No zeta modes, prime statistics, or critical-line inference from this ordinary classical effect.

## Executed local certificate

Python/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Five finite-core roots plus point root; 27 DOP853 trajectory integrations (5 point circles perturbed by +0.1% in radius at fixed J, 4 inverse-square prepared pitches, 6 force-matched power laws, 12 randomized screened controls). J fixed by reduction, not an independently measured conservation check. Max absolute energy drift normalized by max(1,|H0|) <3.8e-14; no timestep-refinement series or rigorous error bound. At point radii .4,1,2 predicted kappa²/Omega²=1.79590691,1.30051606,.37138448; measured kappa/Omega via angular maxima=1.33928895,1.14155214,.60975807. At radii 3,4 predicted negative ratio -.59531313,-1.57581674, trajectories left the prepared orbit outward (max radius 81.3084,134.8260 over eight initial orbital periods; not an asymptotic proof). Four prepared inverse-square b=.30634896253,.15,.6,1.2 retained b to 1.34e-13, demonstrating any chosen pitch survives in that exactly prepared model. All powers matched initial force and velocity: p=.5,1,1.5,2,2.5,3 gave terminal b=-.30315791,-.24107073,-.01022973,.30634896,.63457172,.93605980 at T=3. Random screened m=.4..2 and prepared b=.1..9 (seed below), terminal b differed from initial in every case (range -.7524049 to .3921435; not a statistical proof). No physical lab experiment, radiation, reciprocal internal charge transfer, long-time convergence, or full propagating field simulated. Code below exactly executed; radial solver stops at r=.05 if reached, not physical collision continuation.

~~~python
import numpy as np
from scipy.special import k0,k1
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
xcrit=brentq(lambda x:2-x*k0(x)/k1(x),.1,10)
print('point critical radius',xcrit,'Jmax',np.sqrt(xcrit**3*k1(xcrit)))
def gauss(r,a,m=1):
    def q(j):
        return quad(lambda t: np.exp(-m*m*t-r*r/(4*(a*a+t)))/(2*(a*a+t))*(1/(2*(a*a+t)))**j,0,np.inf,epsabs=1e-10)[0]
    q0,q1,q2=[q(j) for j in range(3)]
    return -q0,r*q1,q1-r*r*q2
for a in [.03,.1,.3,.6,1.]:
    rc=brentq(lambda r:gauss(r,a)[2]+3*gauss(r,a)[1]/r,.05,15)
    print('core',a,rc,np.sqrt(rc**3*gauss(rc,a)[1]))
def run(V,r0,J,vr0,T,rtol=1e-10):
    def rhs(t,y):
        r,v,th=y;return v,J*J/r**3-V(r)[1],J/r**2
    def lo(t,y):return y[0]-.05
    lo.terminal=True;lo.direction=-1
    sol=solve_ivp(rhs,[0,T],[r0,vr0,0],rtol=rtol,atol=rtol/100,method='DOP853',events=lo,max_step=.05,dense_output=True)
    assert sol.success
    t=np.linspace(0,sol.t[-1],1001);r,v,th=sol.sol(t)
    E=.5*(v*v+J*J/r**2)+np.array([V(x)[0] for x in r]);err=np.max(abs(E-E[0]))/max(1,abs(E[0]));assert err<1e-7
    b=r*v/J
    return r,th,b,err
V=lambda r:(-k0(r),k1(r))
for r in [.4,1.,2.,3.,4.]:
    J=np.sqrt(r**3*k1(r));ratio2=2-r*k0(r)/k1(r);T=8*2*np.pi*r*r/J
    rr,th,b,err=run(V,r*1.001,J,0,T)
    if ratio2>0:
        idx=np.where((rr[1:-1]>rr[:-2])&(rr[1:-1]>rr[2:]))[0]+1
        meas=2*np.pi/np.mean(np.diff(th[idx]))
    else:meas=float('nan')
    print('orbit',r,ratio2,meas,rr.min(),rr.max(),err)
phi=(1+np.sqrt(5))/2; gold=2*np.log(phi)/np.pi
for b in [gold,.15,.6,1.2]:
    J=1/np.sqrt(1+b*b);P=lambda r:(-.5/r**2,1/r**3)
    rr,th,bb,err=run(P,1,J,b*J,8)
    fit=np.polyfit(th,np.log(rr),1)[0];print('cotes',b,fit,max(abs(bb-b)),err);assert max(abs(bb-b))<1e-8
for p in [.5,1.,1.5,2.,2.5,3.]:
    J=1/np.sqrt(1+gold*gold);P=lambda r:(-r**(-p)/p,r**(-p-1))
    rr,th,bb,err=run(P,1,J,gold*J,3)
    print('power',p,bb[-1],max(abs(bb-gold)),err)
rng=np.random.default_rng(20261202)
for i in range(12):
    m=rng.uniform(.4,2);b0=rng.uniform(.1,.9);J=1/np.sqrt(1+b0*b0);C=1/(m*k1(m));P=lambda r:(-C*k0(m*r),C*m*k1(m*r))
    rr,th,bb,err=run(P,1,J,b0*J,3)
    print('random',i,m,b0,bb[-1],err)
~~~

## Manager handoff / RESUME HERE

The U25 static obstruction does not forbid finite-angular-momentum orbital stability in a frozen-phase model, but the U26 exact pitch diagnostic eliminates universal logarithmic pitch within this screened, conservative central class. The classical inverse-square separatrix is a control, not a discovery. Do not promote the dimensionless radius 2.3867 to a fundamental constant (finite core changes it). No independent arithmetic or golden selection. Next concrete step, if manager wants this lane continued: test genuinely retarded 2D mediator with circulating sources and quantify whether radiative energy/angular momentum transfer maintains or destroys any approximately constant pitch; distinguish field flux from orbital flux, compare massive vs gapless and phase controls. If overlap with other lanes, pivot to a topology-constrained wave transport observable rather than another central-force sweep. Independent audit requested of reduced scope and epicyclic identity. No CI claim, P1 OPEN.
