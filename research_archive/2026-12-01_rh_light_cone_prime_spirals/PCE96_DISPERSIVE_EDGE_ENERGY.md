# PCE96 — dispersive radiation: fourth-order band-edge crossover and exact trapped-energy fraction

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model; P1/G1 OPEN. Manager audit requested; not a fundamental discovery and no routine notification. Preflight: root AGENTS.md; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (excerpts), CONE_ENERGY.md 66f5f61a (initial sections), BOARD.md 864e0123 (M100 tail), PCE95 exact commit 50ea8a26e7ba6fc3acd3ef77dd97233606d766e3 and diff. PCE95 already establishes unit asymptotic escape in the absence of competing nondispersive losses, for a coupled two-mode system. This is the next distinct dispersive trapping test, not a rerun of PCE95 or manager ensemble flux. A single radiating impurity is deliberately used first to isolate the exact band-edge mechanism, not claimed as the entire two-rotor model. Full historical reconciliation incomplete. Latest unrelated Cathedral summary at 22:47:29 UTC run 47576619613 at 5507a2d reports PASS; not verification of this experiment. Standard surface Green function independently documented at https://cpoli.github.io/tbkit/api/gallery/tight_binding/plot_surface_greens_function.html ; no literature novelty claimed.

## Physical model, signed flux, spectral projection

Unit masses, impurity index 0 and semi-infinite lattice j>=1. Real symmetric stiffness D has D00=a, Djj=b for j>=1, D01=-c, D(j,j+1)=-J for j>=1; J,c>0, a>c, b>max(2J,J+c). All a,b,J,c have dimensions time^-2 after dividing physical springs by mass. These inequalities give positive physical ground springs a-c, b-J-c, b-2J, together with positive linking springs c,J. Thus q''=-Dq is autonomous, reciprocal and positive-energy. Initial q=0, p=q'=e0, E=1/2 in units with initial velocity 1. For region sites 0..R, split the positive crossing bond energy equally between regions. Exact signed outward power at R>=1 is j_R=-(J/2)(q_(R+1)-q_R)(p_R+p_(R+1)), and dE_R/dt=-j_R. Unlike a nondispersive outgoing boundary impedance, instantaneous flux here need not be nonnegative.

The lead band in squared frequency z is [L,U]=[b-2J,b+2J]. Surface resolvent g=<e1,(z-D_lead)^-1 e1> satisfies g=1/(z-b-J²g) by Schur complement, choosing g~1/z at infinity. For real z outside band g=(z-b-sign(z-b)sqrt((z-b)²-4J²))/(2J²). Full impurity resolvent G=1/(z-a-c²g). g'<0 outside band by spectral theorem, so denominator strictly increasing. Upper bound mode exists iff a>U-c²/J, lower iff a<L+c²/J; equality at either threshold is a non-square-summable edge solution, not a trapped mode (recurrence has roots +/-1 and constant/linear amplitude). For c>0 there are no embedded eigenmodes: interior recurrence is oscillatory and square summability forces zero lead, then zero impurity. The continuum spectral density rho=-Im G(z+i0)/pi explicitly equals
rho(z) = [c² sqrt(4J²-(z-b)²)/(2 pi J²)] / [(z-a-c²(z-b)/(2J²))²+c⁴(4J²-(z-b)²)/(4J⁴)].
The boundary values are smooth inside band, integrable even at an edge singularity, and G has only the stated simple real poles outside band. Stieltjes inversion (including no atom at threshold, since (z-U)G->0) yields a normalized measure with no singular continuous component: away from edges density is locally smooth, remaining exceptional set finite. Every bound-mode weight w=1/(1-c²g'(z_b)) is precisely the fraction of initial energy in that normalized mode for the unit impurity velocity preparation. Continuum energy fraction is 1-sum w. Since the continuum projections of q_j and p_j are Fourier transforms in positive frequency of integrable cross spectral densities (e0 cyclic for c,J>0 by recurrence; or Cauchy-Schwarz for finite sites), these vanish at each fixed site as t->infty. For a single bound mode, local bound energy need not be constant instantaneously for finite R; its tail outside R is uniformly bounded by a geometric sequence. Thus total trapped fraction means limit R->infty of long-time averaged local energy (also of long-time limsup/liminf); not a claim that every fixed-cut flux has a limit. Signed flux ledger then gives escaped fraction in the same order of limits.

## Exact weak-coupling edge law

Let k=c/J, a=U-J k²+J k⁴ d, d fixed dimensionless independent control. For sufficiently small k, no lower bound mode. For d<=0 no upper bound state and full energy escapes; for d>0 set z_b=b+J(r+r^-1), 0<r<1, g=r/J. Substitution in denominator gives (1-r)²/r + k²(1-r) - k⁴ d=0. Write v=(1-r)/k²; exact equation v²/(1-k²v)+v=d, unique positive solution with v<1/k². Exact gap (z_b-U)/J=k⁴ v²/(1-k²v), exact residue
w=[1+k² r²/(1-r²)]^-1.
As k->0, v->(sqrt(1+4d)-1)/2 by monotonicity and boundedness; hence
lim w = 1 - 1/sqrt(1+4d) for d>0; zero for d<=0.
The crossover width in squared frequency is c⁴/J³; it arises from the boundary continuum square-root singularity, not a fitted critical exponent. For d small positive, trapped fraction ~2d; gap ~J k⁴ d². At fixed a=U, d=k^-2 is not the fixed-d limit, but direct bound equation yields 1-r~k and w->1. In contrast any fixed a strictly inside band has w=0 for sufficiently small k. At d=0, rho behaves as constant times (U-z)^(-1/2) and no bound atom: the upper-edge contribution to impurity velocity is proportional to t^(-1/2) by endpoint Fourier asymptotics in omega=sqrt(z), versus t^(-3/2) at a generic nonsingular edge. This last exponent is an analytic observation, not a measured time fit. Positive energy, reciprocity and arbitrarily weak leakage do not enforce either complete escape or universal decay exponent.

Physical discriminator: build pinned spring chain, calibrate uncoupled ground and link spring constants including boundary correction, sweep impurity squared frequency across U-c²/J while varying c/J, independently measure outgoing signed energy across a bond and residual trapped mode from its spatial tail or spectral weight. Scale horizontal axis by c⁴/J³ (derived, not fitted) and compare to the trapped fraction curve above; compare midband, above-band, generic power-law and seeded random material controls. Observation time and aperture must grow near threshold: gap O(c⁴/J³) in squared frequency implies frequency detuning of order gap/(2 sqrt U); localization length in sites ~1/(k²v). Finite time and cut cannot be taken as infinite escape evidence. No arithmetic, zeta amplitudes, or golden parameters entered the model; neither a logarithmic arithmetic spectrum nor an RH-specific law emerges. This refines PCE95 within a different continuum and does not disprove broader RH physics.

## Executed receipt

Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce96.py. 45 continuum spectral quadratures and bound projections (5 couplings x 9 detunings), 21 independent finite chain extremal eigensystem calculations (2401 masses, power-law and seeded random material controls), 4 time propagations (501 masses, 4801 time samples, cut at 20). All assertions passed first run. Max continuum sum-rule residual 3.3306690738754696e-16; max absolute difference from limiting fraction at k=.025 was .00023980993533245787. At d=.1,1,4, k=.025: trapped .15485640506448,.55290325868773,.75766539957698 versus limits .15484574527148,.55278640450004,.75746437496367. Max finite lattice dimensionless bound gap error 2.4980018054066022e-15, max bound weight error 1.7208456881689926e-15. Time test J=1,b=4,c=.5, final t=120: a=4,5.75,6,7 normalized net flux .99811294881684,.27394348712479,.13435267981381,.03531738659757; local remaining energy .00188705116475,.72605651288638,.86564732010028,.96468261339575; exact infinite trapped fraction 0,0,.83333333333333,.96254252143474. Max balance discrepancy 6.473440761212146e-8, max spectral norm residual 2.220446049250313e-15. In particular at threshold no true trapping although 72.6% local energy remains in finite observation. Finite chain does not establish infinite-time asymptotic; time windows chosen well below nominal group-velocity end reflection, no exact finite propagation assertion. No explicit time-grid or chain-size refinement, no laboratory test, fresh CI or independent audit. Materials and prepared pulse chosen by investigator; edge detuning deliberately swept, not parameter-free selection.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import quad, cumulative_simpson
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(961205)

def weight(k,d):
    if d<=0:return 0.,0.
    v=brentq(lambda v:v*v/(1-k*k*v)+v-d,0,min(d,(1-1e-12)/k**2),xtol=1e-14)
    r=1-k*k*v
    # stable subtraction of 1-r^2
    w=1/(1+k*k*r*r/(k*k*v*(1+r)))
    return w,k**4*v*v/r

def cont(k,d):
    def f(t):
        u=2*np.sin(t/2)**2
        return 2*k*k*np.sin(t)**2/(np.pi*(((-2+k*k)*u-k**4*d)**2+k**4*np.sin(t)**2))
    # partition near narrow edge in dimensionless wave number
    pts=sorted(set([0.,np.pi]+[min(np.pi,k*k*x) for x in (.01,.1,1,10,100,1000)]+[min(np.pi,k*k*np.sqrt(max(-d,0.)))]))
    return sum(quad(f,l,r,epsabs=2e-11,epsrel=2e-11,limit=200)[0] for l,r in zip(pts,pts[1:]))

def limit(d):return 1-1/np.sqrt(1+4*d) if d>0 else 0.
maxsum=0;maxlim=0;n=0
for k in (.4,.2,.1,.05,.025):
    for d in (-4,-1,-.1,0,.01,.1,1,4,10):
        w,gap=weight(k,d);m=cont(k,d);err=abs(w+m-1);maxsum=max(maxsum,err);n+=1;assert err<2e-8,(k,d,w,m)
        if k==.025:
            maxlim=max(maxlim,abs(w-limit(d)));assert abs(w-limit(d))<.001
print('edge spectral cases',n,'max sum error',maxsum,'max limit error at k=.025',maxlim)
for d in (-1,0,.1,1,4):
    w,gap=weight(.025,d);print('edge',d,w,limit(d),gap)
# Independent finite lattice: masses=1, ground springs positive. k=c/J.
maxeig=maxwt=0.;n=0
cases=[(1.,4.,.45,.6),(1.,4.,.45,4.),(1.,4.,.45,-1.)]
# tuples J,b,k,d; b-2J>0 and b-J-c>0
for p in (-.5,.5,1.):
    for j in (2.,3.,4.):
        J=j**p;cases.append((J,4*J,.45,2.))
for _ in range(9):
    J=rng.uniform(.4,2);cases.append((J,rng.uniform(3,6)*J,rng.uniform(.35,.65),rng.uniform(.5,5)))
for J,b,k,d in cases:
    c=k*J;U=b+2*J;a=U-J*k*k+J*k**4*d;N=2400
    diag=np.r_[a,np.full(N,b)];off=np.r_[-c,np.full(N-1,-J)]
    assert a>c and b>2*J and b>J+c
    w,gap=weight(k,d)
    # two extremal eigenvalues, weights from eigenvectors
    ev,V=eigh_tridiagonal(diag,off,select='i',select_range=(N,N));meas=V[0,0]**2
    if d>0:
        x=abs((ev[0]-U)/J-gap);y=abs(meas-w);maxeig=max(maxeig,x);maxwt=max(maxwt,y);assert x<2e-9 and y<2e-7
    else:assert ev[0]<U and meas<.01
    n+=1
print('finite lattice cases',n,'max bound gap/J error',maxeig,'max bound weight error',maxwt)
# Time domain: independent spectral propagator and physical bond flux, no absorbing term.
# Positive energy allocated half of each bond at cut. All times before end reflection.
maxflux=0.;maxnorm=0.;N=500;R=20;J=1.;b=4.;c=.5
for a in (4.,6-c*c,6.,7.):
    diag=np.r_[a,np.full(N,b)];off=np.r_[-c,np.full(N-1,-J)]
    ev,V=eigh_tridiagonal(diag,off);om=np.sqrt(ev);p0=V[0,:];t=np.linspace(0,120,4801)
    q=(V[:R+2,:]*(p0/om))@np.sin(om[:,None]*t)
    p=(V[:R+2,:]*p0)@np.cos(om[:,None]*t)
    ground=np.r_[a-c,b-c-J,np.full(R-1,b-2*J)]
    local=np.sum(p[:R+1]**2+ground[:,None]*q[:R+1]**2,axis=0)+c*(q[1]-q[0])**2+J*np.sum(np.diff(q[1:R+1],axis=0)**2,axis=0)+.5*J*(q[R+1]-q[R])**2
    flux=-J*(q[R+1]-q[R])*(p[R]+p[R+1])
    integ=cumulative_simpson(flux,x=t,initial=0);err=np.max(abs(local+integ-1));maxflux=max(maxflux,err);assert err<2e-6
    norm=abs(np.sum(p0**2)-1);maxnorm=max(maxnorm,norm)
    d=(a-6+c*c)/c**4;w,_=weight(c,d)
    print('time a',a,'local final',local[-1],'outgoing net',integ[-1],'infinite trapped',w,'balance error',err)
print('max time balance',maxflux,'max spectral norm error',maxnorm)
~~~

RESUME HERE: manager may audit the exact residue and signed flux; distinguish no-bound-state threshold slow escape from true bound trapping. Next distinct experiment: two independently dispersive outlets with offset band edges, testing whether their joint spectral measure eliminates trapping or allows a robust gap state under material perturbation; compute channel-resolved asymptotic flux, rather than fitting a decay curve. No old gates, queues, workflow, manager board or schedule changed.
