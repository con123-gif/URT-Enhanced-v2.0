# PCE146 — energy-independent logarithmic focusing from a kinetic metric
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model and locally executed controls. P1/G1 OPEN. Manager audit requested; no routine notification.

Preflight: read AGENTS.md, RESEARCH_STATE, native log (searched relevant extracts), research and continuity protocols, BOARD (M152 latest), relevant cone/prime-geometry/log-time extracts, PCE145 at commit 16653367a04571c95fef63d4b4d551bb45607814. Native CI summary 2026-12-08 02:35:38Z PASS on unrelated e64f0f7, not this result. PCE145 showed that degree-zero potential does not lock frequency against launch energy; PG40 concerns unstable periodic geodesics and PG41 reciprocal breathing metrics, not the following expanding radial ray with positive inverse-square curvature. Historical full transcripts and auxiliary files not exhaustively reconciled. This separate RH project supersedes native queue; no gate/registry/peer edits.

## Exact signed focusing identity
Consider a unit-mass free particle in a fixed intrinsic kinetic metric on a punctured plane or angular chart, ds²=A(theta) dr²+r² dtheta², A>0 dimensionless smooth, r a length. The metric is spatially homothetic but not generally a metric cone in the stricter sense dr²+r²g. No potential or explicit time dependence. E=(A v²+u²)/2, v=rdot, u=r thetadot, is exactly conserved. Homothetic impulse J=r A v satisfies Jdot=2E, by Euler-Lagrange r A vdot=u²-A' u v and r udot=A'v²/2-vu. For v>0 define z=log(r/r0), w=u/v. Then
theta_z=w,
w_z=A'/2-w-w(w²-A'w)/A.
No energy appears in this exact shape equation. Moreover Q=(J/r)²/(2E)=A²/(A+w²) obeys Q_z=2Q w²/A>=0. This is signed, not a claim that full energy dissipates. At a strict local maximum theta=0 with A''(0)=-k<0, choose an interval containing no other critical point and Q0 strictly above the maximum of the two boundary A values. Since Q<=A, trajectories stay within the interval, w bounded by Q>=Q0, v bounded above and away from zero by E, r grows indefinitely, and z->infinity. Compactness and monotonicity imply every omega-limit orbit has constant Q, hence w=0, then A'=0, so theta,w->0. This is a basin condition, not global convergence. J remains positive since Jdot=2E, so v never changes sign. Since v->sqrt(2E/A(0)), r/t approaches that speed.

Linearization theta_zz+theta_z+(k/2)theta=0 has exponents -1/2 +/- sqrt(1/4-k/2). For k>1/2 the relative angle is asymptotically exp(-z/2) times a nonzero sinusoid of frequency nu=sqrt(k/2-1/4) for every nonzero shape orbit in the specified basin. Proof: local Hurwitz stability gives exponential convergence; the smooth nonlinear remainder is O(|X|²) for X=(theta,w), hence along orbit X'=(B+C(z))X with C integrable. In oscillatory case exp((B+I/2)z) and inverse are bounded; the interaction-picture fundamental matrix and inverse converge by Gronwall, so nonzero limiting amplitude. This also gives same frequency in log physical time asymptotically (log r=log t+constant+o(1)). At k=1/2 repeated root and k<1/2 real roots; no global zero-count assertion. Velocity rescaling changes E but leaves the exact unparametrized shape unchanged. This escapes PCE145's energy dependence, without encoding zeta or external frequency. However k is freely variable geometry, not determined by homothety or conservation. For A constant, w decays and angle generally freezes; usual Euclidean metric cone lacks this angular restoring effect. No claim that every possible metric cone has the same global dynamics.

## Gauge-invariant optical/mechanical test
Gaussian curvature of this diagonal metric is K=-(sqrt(A))''/(sqrt(A) r²), from the orthogonal-coordinate curvature formula (or direct Christoffel computation). On radial equilibrium ray, arclength s=sqrt(A(0))r from the apex, K(s)=k/(2s²). The transverse Jacobi displacement j=r delta-theta satisfies d²j/ds²+K(s)j=0, i.e. j=s^(1/2) times a sinusoid in log(s/s0) if k>1/2. Therefore the observed one-half relative exponent is NOT a physical absolute decay: absolute transverse displacement grows as sqrt(s). The invariant parameter is s²K, independent of coordinate label or launch speed. For same calibrated geometry and normalized launch direction, compare different speeds; log radial separation of adjacent late nodes tends to pi/nu, independent of speed, while changing measured s²K changes that separation continuously. At s²K<=1/4 the linearized oscillatory branch is absent. This is a concrete experimental distinction from fixed potential PCE145. Requires an effective kinetic metric or constrained guide; no physical implementation, embedding or measured geometry provided.

Power-law control: replace angular metric factor r² by r0²(r/r0)^(2p), keeping A unchanged. Linearization about radial ray yields theta_zz+(2p-1)theta_z+(k/2)exp(2(1-p)z)theta=0, from the angular Euler-Lagrange equation; the exact log-frequency plateau is special to p=1. Radial launch speeds still cancel in geodesic path. Generic p controls do not identify a universal p or a universal k.

## Execution receipt
Local container Python, NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Thirty full shape trajectories (15 profiles twice), plus three linear radial-warp controls. Distinct implementations: reduced log-radius ODE DOP853, and full physical-time equations in tau=log(1+t) with q=r/(1+t), independently evolved v,u, RK45. They share the Lagrangian and library but not the reduced ODE; reduced energy is reconstructed by design, so the independent full solver energy test is the meaningful one. Max sampled relative energy discrepancy 8.031353360138382e-13, max relative homothetic impulse discrepancy 4.1406567717907864e-12. For fixed k=1, E=.125,1,8 (64-fold energy range), two preparations each, predicted nu=.5, full-solver observed .50000000126556 to .500000003965626. Four seeded random Fourier profiles with identical k and local quartic control matched .5; third harmonic matched .5; changing k to 1.5 gives .70710678. k=.25 real roots, constant A freezes angle near .05028676. All programmed assertions passed. Power p=.9 node spacings decreased from 2.99434057 to 1.03616305; p=1 node spacing 6.28318533; p=1.1 no crossings over z=0..16. These are finite sampled numerical checks, not certified interval errors. Local polynomial profile not a global positive metric; it is used only near the maximum. Inputs investigator-selected, random controls normalized to chosen curvature; no prime data or target fit. No independent external replay, fresh CI, laboratory evidence or derivation of the metric from matter.

Replay (exact local script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(146)

def metric(a):
    if isinstance(a,str):
        return lambda x: 2-x*x/2-x**4,lambda x:-x-4*x**3,1.
    a=np.array(a);j=np.arange(1,len(a)+1);k=np.dot(a,j*j)
    return lambda x:2+np.dot(a,np.cos(j*x)-1),lambda x:-np.dot(a*j,np.sin(j*x)),k

def run(a,E,theta0,w0,cart):
    A,G,k=metric(a);v0=np.sqrt(2*E/(A(theta0)+w0*w0));u0=w0*v0
    if not cart:
        def rhs(z,Y):
            th,w=Y;return [w,G(th)/2-w-w*(w*w-G(th)*w)/A(th)]
        z=np.linspace(0,32,4001);s=solve_ivp(rhs,[0,32],[theta0,w0],t_eval=z,method='DOP853',rtol=1e-11,atol=1e-14);assert s.success
        th,w=s.y; aa=np.array([A(x) for x in th]);v=np.sqrt(2*E/(aa+w*w));u=w*v
    else:
        def rhs(tau,Y):
            q,th,v,u=Y;return [v-q,u/q,(u*u-G(th)*u*v)/(A(th)*q),(G(th)*v*v/2-v*u)/q]
        tau=np.linspace(0,32,4001);s=solve_ivp(rhs,[0,32],[1,theta0,v0,u0],t_eval=tau,method='RK45',rtol=1e-11,atol=1e-14);assert s.success
        q,th,v,u=s.y;z=tau+np.log(q);w=u/v;aa=np.array([A(x) for x in th])
    en=(aa*v*v+u*u)/2;err=max(abs(en-E))/E;assert err<1e-8
    Q=aa*aa*v*v/(2*E);assert min(np.diff(Q))>-2e-9
    je=0.
    if cart:
        J=q*np.exp(tau)*aa*v;target=A(theta0)*v0+2*E*np.expm1(tau);je=max(abs(J-target)/target);assert je<1e-8
    nu2=k/2-.25;obs=ratio=np.nan
    if nu2>0:
        nu=np.sqrt(nu2);y=np.exp(z/2)*th;dy=np.exp(z/2)*(w+th/2);amp=np.hypot(y,dy/nu);phase=np.unwrap(np.angle(y-1j*dy/nu));sel=(z>18)&(z<29);obs=np.polyfit(z[sel],phase[sel],1)[0];ratio=max(amp[sel])/min(amp[sel]);assert abs(obs-nu)<3e-5;assert ratio<1.001
    elif k==0:
        assert abs(th[-1])>.01
    return obs,err,je,ratio,th[-1]
profiles=[]
for E in [.125,1,8]:
    for th,w in [(.12,.08),(-.22,.14)]:profiles.append(([1.],E,th,w))
for _ in range(4):
    a=rng.dirichlet(np.ones(3))/np.arange(1,4)**2;profiles.append((a,1,.17,-.12))
profiles.extend([('power',1,.17,-.12),([0,0,1/9],1,.17,-.12),([.25],1,.17,-.12),([0],1,.17,-.12),([1.5],1,.17,-.12)])
errs=[];jes=[];runs=[]
for pr in profiles:
    a=run(*pr,False);b=run(*pr,True);errs.extend([a[1],b[1]]);jes.append(b[2]);runs.append(a[0]);print(pr,a,b,flush=True)
    if np.isfinite(a[0]):assert abs(a[0]-b[0])<2e-5
assert max(runs[:6])-min(runs[:6])<2e-5
for p in [.9,1.,1.1]:
    def rhs(z,Y):return [Y[1],-(2*p-1)*Y[1]-.5*np.exp(2*(1-p)*z)*Y[0]]
    z=np.linspace(0,16,8001);s=solve_ivp(rhs,[0,16],[1.,0.],t_eval=z,rtol=1e-11,atol=1e-13);assert s.success
    th=s.y[0];ix=np.where(th[1:]*th[:-1]<0)[0];cross=z[ix]-th[ix]*(z[ix+1]-z[ix])/(th[ix+1]-th[ix]);print('power',p,'crossings',cross,'spacings',np.diff(cross),flush=True)
    if p==1: assert max(abs(np.diff(cross)-2*np.pi))<1e-5
    if p==.9:assert np.diff(cross)[-1]<np.diff(cross)[0]*.7
    if p==1.1:assert len(cross)<3
print('runs',len(profiles)*2,'linear controls 3','max energy error',max(errs),'max impulse error',max(jes))
~~~

RESUME HERE: manager audit exact shape and invariant curvature relation. This is genuine kinetic energy cancellation but conventional geodesic focusing in a prescribed metric; no arithmetic or universal curvature selected. Next test physically self-generated kinetic geometry with a symmetry forcing invariant curvature rather than a chosen A, or establish a precise obstruction for freely embedded ordinary scale-invariant mechanical constraints; check peer overlap first. No fundamental discovery or decisive broad falsification, no notification. All old records and schedules preserved.
