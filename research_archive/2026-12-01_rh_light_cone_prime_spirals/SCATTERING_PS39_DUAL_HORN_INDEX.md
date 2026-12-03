# PS39 — conserved shift charge and geometry-independent relative scattering phase in reciprocal horns
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for stated model identities; P1 OPEN. Manager audit requested. No routine notification.

Continuity: AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c; BOARD through M45 a088d721c39111b6366867c563628f835d7b2157; SCATTERING.md tail 9a87e9996518b22effdd7c7beec0081ad5611d57; PS38 9d964379565cb0eb9c571d693d032ca55abe2f10, commit 7191961efa9bb5bc02abc836229cb20266aa8a93. Followed PS38's geometry-dependent scattering invariant continuation rather than M45's older rotor task (reported completed in PS8/22/24 in prior lane records). No changes to other lanes or protected files. Earlier full transcripts and unrelated Cathedral ledgers not exhaustively recovered. Background: known supersymmetric scattering partner formulas, see https://link.springer.com/article/10.1140/epjc/s10052-026-16228-4 equations 45–46 (HTML checked); no claim of novelty of partner scattering. This investigation applies them to reciprocal mobile geometry and explicitly separates physical charge, phase convention and arithmetic specificity.

## Independent physical model and exact discriminator

Dimensionless x=x_phys/ell, t=c t_phys/ell; area A is normalized to a reference area, all wave fields rescaled. A positive scalar horn action has L_wave=1/2 integral A(x)(u_t²-u_x²) dx. This is an ideal one-dimensional lossless horn, or the axisymmetric sector of a prescribed warped metric, not a full hyperbolic quotient or exact 3D horn acoustics. Frozen eigenmode u satisfies -A^(-1)(A u')'=omega²u. Let q=(log A)'/2 and psi=sqrt(A)u, D=partial_x-q. The transformed operator H+=D*D=-partial_x²+q²+q'. Its dual H-=DD*=-partial_x²+q²-q' is the scalar operator of the reciprocal area 1/A. Both are nonnegative. A continuous piecewise exponential A has jumps in q: matching psi continuous and D psi continuous implies psi' jumps by Delta q psi; partner jumps are opposite. Equivalently use continuous pair (psi,D psi) with generator [[q,1],[-omega²,-q]]. These are exact interface conditions, not numerical smearing.

For q constant outside a finite interval, q_L,q_R in {+kappa,-kappa}, both continua begin at omega²=kappa² (essential spectrum from constant exterior operators and compact interior perturbation). Hyperbolic cusp magnitude kappa=1/2 corresponds to log A slope magnitude 1, not a unique arithmetic threshold. In physical units threshold angular frequency c*kappa/ell, eigenvalue kappa²/ell². At positive continuum wavenumber k=sqrt(omega²-kappa²), intertwining by D gives independently flux-normalized left-incident reflection r and transmission t (common reference planes):
r_minus = [(-ik-q_L)/(ik-q_L)] r_plus,
t_minus = [(ik-q_R)/(ik-q_L)] t_plus.
The modulus of each factor is 1. Conservation |r|²+|t|²=1 holds as both exterior k are identical. This is a statement for nonzero continuum k, not a gap bound on resonances. The signed change of a continuous branch of arg(t_minus/t_plus) as k runs from 0+ to infinity is pi*(q_L-q_R)/(2*kappa); for inward tapers +kappa,-kappa it is +pi, opposite for outward tapers, and zero for equal signs. At finite endpoints k0,k1 the inward change is 2[atan(k1/kappa)-atan(k0/kappa)]. This follows directly from the rational ratio; no choice of interior phases, primes or zeta. The zero-mode counts are ker D = span(sqrt A) when q_L>0>q_R, otherwise zero; ker D* = span(1/sqrt A) when q_L<0<q_R, otherwise zero (solve first-order equations and check L² tails). Thus the signed phase change/pi matches the difference of counts. It is a *relative* phase between prescribed dual systems, not a quantized absolute phase of an arbitrary horn. If measured as pressure vs velocity in the same acoustic horn, their relation is derivative conversion: normalized pressure psi and velocity chi obey psi_t=D*chi, chi_t=-D psi; harmonic chi=D psi/(i omega). The relative factor then follows from channel conventions and does not furnish an additional independent spectral observable. Independent reciprocal-horn transmission measurements with calibrated reference planes could instead test the formula. There is no generic assertion that all other poles or spectral features are determined by this index.

## Autonomous reciprocal deformation

Let log A(x,Q)=log A0(x)+Q f(x), compactly supported f, and let Q be a mechanical coordinate. Wave canonical momentum p=A u_t, geometry momentum P=I Qdot. Hamiltonian H=P²/(2I)+U(Q)+1/2 integral[p²/A+A u_x²]dx. Canonical forces u_t=p/A, p_t=(A u_x)_x, Qdot=P/I, Pdot=-U'(Q)+1/2 integral f[p²/A-A u_x²]dx. No externally imposed Q(t). Positive H is conserved, and independent shift charge J=integral p dx conserved for zero boundary flux. On finite-volume horn Cauchy–Schwarz gives H_wave >= J²/(2 integral A dx); nonzero charge is not generally a spatially constant velocity solution when A moves. For any finite Q the exterior slopes are unchanged, so the frozen zero-mode index and relative transmission phase remain invariant throughout the autonomous trajectory. This does not establish time-dependent scattering invariance: frequency mixing and probe backreaction are absent in frozen spectroscopy. Nor does it spontaneously produce the exterior slopes; those are specified geometry. Full moving-domain fluid dynamics not modeled.

Physical prediction: independently measure A(x), wave speed, generalized deformation inertia and restoring force, monitor p integrated over a closed horn and total wave+mechanical energy. At a series of stationary or paused geometries with lossless exterior taper ports, compare calibrated coherent scattering through A and reciprocal 1/A (separate devices). Phase difference follows only exterior slopes; same-sign power/random interior controls produce zero phase change even at identical continuum threshold. Finite ports, damping, pressure/velocity reference planes, nonaxisymmetric modes and finite deformation rate are explicit limitations; no claim of exact lab realization of infinite horns. A robust half threshold plus a discrete invariant can arise without arithmetic. This rules out their conjunction as a sufficient discriminator for prime physics, not the general hypothesis.

## Executed local certificate

Python NumPy/SciPy local container, OPENBLAS_NUM_THREADS=1; no CI or experiment in laboratory. 36 static configurations: 3 discretizations of finite interior, 3 declared profile classes (cosine, generic power, seeded independent random slopes), all 4 exterior sign pairs. At 61 logarithmically spaced positive k in [.02,20], independently solved both partner Schrödinger transfers and the original acoustic canonical-state transfer: 6,588 scattering solves. Max complex reflection identity discrepancy 1.27585108e-14, transmission 1.51219753e-14, flux residual 1.45061740e-12, determinant residual 1.45039536e-12, acoustic/Schrödinger match 1.39650269e-14. Inward phase changes range [3.0116456921053656,3.0116456921053807] radians; outward [-3.011645692105398,-3.0116456921053527]; same-sign abs <=2.583e-14. Finite interval is not exactly pi. Random controls are independent at different resolutions, not continuum convergence of a single random profile.

Three full reciprocal finite-horn ODE integrations N=32,64,128 with zero boundary flux, Q dynamical, I=1, U=Q²/2, same smooth compact profile and initial preparation. 9 frozen geometry snapshots per trajectory, 3 k each, 2 partners = 162 additional solves. N32 Q range [-.115718159,.115261742], max relative H drift 5.17752508e-12, abs J drift 5.55111512e-17, frozen phase-ratio residual 8.5460134e-15; N64 [-.115721819,.115264881], 4.53981297e-12, 8.32667268e-17, 1.11334115e-14; N128 [-.115722616,.115265126], 5.93503025e-12, 1.52655666e-16, 1.22879171e-14. All assertions passed. Finite closed horn dynamics and separate frozen extension to infinite tails are different preparations; no time-resolved open scattering or nonlinear continuum convergence established. No arithmetic-specific discovery.

Executed reproduction:
~~~python
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(391203)
kappa=.5
def scattering(q,l,k,sign):
    E=k*k+kappa*kappa
    M=np.eye(2);last=q[0]
    for v,h in zip(q[1:-1],l):
        J=np.array([[1.,0.],[sign*(v-last),1.]])
        P=expm(h*np.array([[0.,1.],[v*v-E,0.]]))
        M=P@J@M;last=v
    M=np.array([[1.,0.],[sign*(q[-1]-last),1.]])@M
    a=np.array([1,1j*k]); b=np.conj(a)
    r,t=np.linalg.solve(np.column_stack((M@b,-a)),-M@a)
    return r,t,np.linalg.det(M)
def acoustic(q,l,k):
    w=np.sqrt(k*k+kappa*kappa); M=np.eye(2)
    for v,h in zip(q[1:-1],l):
        M=expm(h*np.array([[v,1.],[-w*w,-v]]))@M
    a=np.array([1,1j*k-q[0]]);b=np.conj(a);c=np.array([1,1j*k-q[-1]])
    return np.linalg.solve(np.column_stack((M@b,-c)),-M@a)
rows=[]
for n in (8,16,32):
    x=(np.arange(n)+.5)/n;l=np.full(n,4/n)
    for typ in ('smooth','power','random'):
        if typ=='smooth':v=kappa*np.cos(np.pi*x)
        if typ=='power':v=kappa*np.sign(.5-x)*abs(1-2*x)**.5
        if typ=='random':v=rng.uniform(-.8,.8,n)
        for ends in ((.5,-.5),(.5,.5),(-.5,.5),(-.5,-.5)):
            q=np.r_[ends[0],v,ends[1]]
            errs=np.zeros(5);phase=[]
            for k in np.geomspace(.02,20,61):
                rp,tp,dp=scattering(q,l,k,1);rm,tm,dm=scattering(q,l,k,-1);ra,ta=acoustic(q,l,k)
                rf=(-1j*k-q[0])/(1j*k-q[0]);tf=(1j*k-q[-1])/(1j*k-q[0])
                errs=np.maximum(errs,[abs(rm-rf*rp),abs(tm-tf*tp),max(abs(abs(rp)**2+abs(tp)**2-1),abs(abs(rm)**2+abs(tm)**2-1)),max(abs(dp-1),abs(dm-1)),max(abs(ra-rp),abs(ta-tp))]);phase.append(np.angle(tm/tp))
            assert max(errs)<1e-9
            ph=np.unwrap(phase);rows.append((n,typ,ends,*errs,ph[-1]-ph[0]))
print('configurations',len(rows),'independent partner and acoustic solves',len(rows)*61*3)
print('max errors',np.max([r[3:8] for r in rows],axis=0))
for end in ((.5,-.5),(.5,.5),(-.5,.5),(-.5,-.5)):
    vals=[r[-1] for r in rows if r[2]==end];print(end,min(vals),max(vals))
for n in (32,64,128):
    x=np.linspace(-2,2,n+1);a=x[1]-x[0];w=np.full(n+1,a);w[[0,-1]]*=.5
    f=(1-(x/2)**2)**2; base=-.5*np.abs(x)*2
    def terms(y):
        Q,P=y[:2];u,p=y[2:].reshape(2,n+1);A=np.exp(base+Q*f);Ae=np.sqrt(A[:-1]*A[1:]);d=np.diff(u)/a
        K=.5*np.sum(p*p/(w*A));V=.5*a*np.dot(Ae,d*d)
        G=np.zeros(n+1);g=Ae*d;G[:-1]+=g;G[1:]-=g
        torque=.5*np.sum(f*p*p/(w*A))-.25*a*np.dot(Ae*(f[:-1]+f[1:]),d*d)-Q
        return K+V+.5*(P*P+Q*Q),np.r_[P,torque,p/(w*A),G]
    u=.2*np.cos(np.pi*x/2)+.1*np.sin(np.pi*x/4);p=.05*w*np.exp(base)
    y0=np.r_[0.,.12,u,p];ts=np.linspace(0,8,81)
    sol=solve_ivp(lambda t,y:terms(y)[1],(0,8),y0,t_eval=ts,rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
    H=np.array([terms(y)[0] for y in sol.y.T]);J=sol.y[n+3:].sum(axis=0);he=np.max(abs(H/H[0]-1));je=np.max(abs(J-J[0]));phaseerr=0
    for Q in sol.y[0,::10]:
        q=np.r_[.5,.5*np.diff(base+Q*f)/a,-.5];l=np.full(n,a)
        for k in (.05,.5,2.):
            _,tp,_=scattering(q,l,k,1);_,tm,_=scattering(q,l,k,-1);phaseerr=max(phaseerr,abs(tm/tp-(1j*k+.5)/(1j*k-.5)))
    assert he<1e-7 and je<1e-12 and phaseerr<1e-9
    print('dynamic',n,'Q range',min(sol.y[0]),max(sol.y[0]),'Hrel',he,'Jabs',je,'frozen ratio err',phaseerr)
~~~

RESUME HERE: manager audit interface matching, signed phase rotation, shift charge and pressure/velocity channel caveat. Retire fixed-slope index as sufficient evidence for arithmetic. Next candidate: derive and independently test the response of *open* time-dependent reciprocal geometry to an incident packet, separating actual frequency mixing from a frozen phase or a port-basis convention; require an independently measurable energy flux and no tuned zeta inputs. Previous research, gates and schedules unchanged. No notification warranted.
