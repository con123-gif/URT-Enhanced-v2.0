# PCE145 — exact spatial scale symmetry does not lock logarithmic frequency to conserved energy
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model and executed numerical controls, independent manager audit pending. P1/G1 OPEN. No notification requested.

Preflight: root AGENTS, native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 890803a6 (01:38 PASS on unrelated 0a020f6), BOARD 5e597627 (M151 latest), cone 66f5f61a, geometry c633efb8, log-time 59aeeff7 (searched relevant excerpts), PCE144 at 9e3b70ccef2a465a6b32b593b3f2e10d77658e4d. Earlier PCE144 inverse-square oscillator gives continuous stiffness/energy frequency and requests symmetry test; M150/M151 focus on attractive pair forces and finite binding scales. Here use a true degree-zero potential on a cone, rather than PCE144's quadratic Cartesian mode with imposed inverse-square coefficient. Not exhaustive older conversations, auxiliary archive, or registry. No native gates or old workflows touched.

## Exact signed shape-energy identity
For a particle of unit mass on a Euclidean plane away from the origin, R>0, angle theta, take a smooth fixed angular potential U(theta), with U(0)=0, U'(0)=0, U''(0)=k>0. It is degree zero in Cartesian position, so the actual tangential force scales as 1/R. Units: U and k are energy per unit mass, theta dimensionless. Exact conserved H=(Rdot^2+R^2 thetadot^2)/2+U(theta)=E. In particular the system has the exact solution symmetry x(t) -> a x(t/a) for every a>0, with the SAME E. No moving walls, imposed expansion, or input log frequencies. Define v=Rdot, w=R thetadot, z=log(R/R0). The exact equations are
theta_z=w/v, w_z=-w-U'(theta)/v, v_z=w^2/v.
Shape energy F=w^2/2+U obeys F_z=-w^2, with v^2/2=E-F. Hence F is a Lyapunov function even though the complete system is conservative. On a sufficiently small closed angular well containing only the minimum as a critical point, choose F0 strictly below its boundary potential and v0>0. The well is invariant, v increases, R grows at least linearly; compactness in (theta,w,v) and the invariance principle give w->0, theta->0, v->V=sqrt(2E). To see the invariance step explicitly, every omega-limit orbit has constant F, so w=0 throughout that orbit and w_z=0 implies U'=0. No assumption on a stable basin beyond this specified invariant well. The free U=0 control instead has w=w0 exp(-z) and a generally nonzero limiting angle.

The shape matrix at equilibrium is A=[[0,1/V],[-k/V,-1]]. Its two roots are -1/2 +/- sqrt(1/4-k/(2E)). In the oscillatory case k/(2E)>1/4, for a nonzero shape initial state,
theta = exp(-z/2)[A0 cos(nu z)+B0 sin(nu z)+o(1)], nu=sqrt(k/(2E)-1/4).
Proof of nonzero limiting amplitude: local asymptotic stability gives |(theta,w)|=O(exp(-b z)) for some b>0 by a quadratic Lyapunov function for the Hurwitz linearization. Energy relation gives v-V=O(|(theta,w)|^2). Taylor expansion U'=k theta+O(theta^2) lets the actual orbit solve X'=(A+C(z))X where ||C||=O(|X|) is integrable, using the smooth quotient at theta=0. Since exp((A+I/2)z) and inverse are bounded in the oscillatory case, the interaction-picture equation for exp(-Az)X has integrable coefficient. Its fundamental solution and inverse converge by Gronwall, so the limiting vector is nonzero for nonzero initial shape. The first coordinate has nonzero sinusoidal amplitude since the eigenmode couples to w. R/t->V implies the same frequency in log physical time. For k/(2E)<1/4 the linearization has real negative roots; no claim of general nonlinear node-crossing count. At k/(2E)=1/4 repeated root; no uniform critical asymptotics asserted.

## What symmetry does and does not enforce
Exact spatial dilation at unchanged velocities preserves E, NOT maps between different energies. A fixed potential permits arbitrary positive radial launch speed and therefore any E>F0. The threshold E=2k and the frequency relation E(4nu^2+1)=2k are exact consequences of the local well, not fixed universal energy. In particular even same Hamiltonian, same scale symmetry, same angular initial state, same k, different radial velocity produces continuously different logarithmic frequencies or removes the oscillatory linear regime. This is stronger than simply changing the constitutive coefficient in PCE144: exact configuration/time similarity is present in a nonlinear shape model and still fails to tie k to E. Conversely for U constant (no intrinsic velocity scale), the free kinetic equations are invariant under independent time-speed scaling but have no restoring angular curvature; for an arbitrary fixed nonconstant U, the transformation x(t)->a x(bt/a) scales acceleration by b^2/a and force by 1/a, requiring b^2=1 on nonzero-force orbits. Thus a time-rescaling symmetry that actually rescales energy is unavailable in this class unless the force vanishes. Not a no-go for all Hamiltonian systems, velocity-dependent forces or interacting matter. On a general metric cone dr^2+r^2 g_shape the same argument holds locally with Hessian eigenvalues in the shape metric and covariant angular acceleration; no experimental tests of that extension in this note. A flat Euclidean angular potential may require an external anisotropic static apparatus in a physical realization; autonomous here means no explicit time dependence, not a self-generated material interaction. No arithmetic data were used or recovered.

## Executed numerical experiment
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0, final experiment 32 trajectories (16 profiles twice); earlier 30 trajectory subset also executed. Two distinct coordinate implementations: exact log-radius polar equations DOP853, Cartesian force in scaled physical-time variable tau=log(1+t), RK45. The latter evolves Q=x/(1+t), P=dx/dt, Q_tau=P-Q and P_tau=-U'(theta)e_theta/|Q|. Thus it does not reuse the transformed polar equations. Same force profile and library in both. E=.7,1,1.4 at k=1 produce predicted nu=.6813851439,.5,.3273268354, respectively; two preparations each. E=2.4 at k=1 gives real roots. Four seeded random Fourier potential mixtures constrained to same k=1 and pure third harmonic / quadratic-plus-quartic local angular power control all reproduce .5 at E=1. At k=2,E=1 nu=.8660254038; zero force freezes angle at .08504503155. Maximum normalized energy discrepancy 6.102261553207557e-12; all programmed assertions passed (sampled monotonic v, energy, frequency tolerance, nonzero normalized amplitude and amplitude ratio, cross-implementation phase slope). Most final-window frequencies agree within 1e-8 absolute, not certified interval bounds. Sample window z in (18,29), integration endpoint 32 in respective time coordinates, tolerances 2e-11 and 2e-14. Fixed inputs, seeded controls, no fits to experiment or primes. The power potential is only local in angle; preparations stay near its minimum, not a globally periodic law. No lab apparatus, independent external replay, or fresh CI.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(145)
def run(coef,E,theta0,w0,method,cart):
    if isinstance(coef,str):
        k=1.
        def U(th):return th*th/2+th**4
        def G(th):return th+4*th**3
    else:
        a=np.array(coef); j=np.arange(1,len(a)+1); k=np.dot(a,j*j)
        def U(th):return np.dot(a,1-np.cos(j*th))
        def G(th):return np.dot(a*j,np.sin(j*th))
    v0=np.sqrt(2*(E-U(theta0))-w0*w0);V=np.sqrt(2*E)
    if cart:
        er=np.array([np.cos(theta0),np.sin(theta0)]);et=np.array([-er[1],er[0]])
        def rhs(tau,Y):
            Q,P=Y[:2],Y[2:];r=np.linalg.norm(Q);th=np.arctan2(Q[1],Q[0]);et=np.array([-Q[1],Q[0]])/r
            return np.r_[P-Q,-G(th)*et/r]
        tau=np.linspace(0,32,4001);s=solve_ivp(rhs,[0,32],np.r_[er,v0*er+w0*et],t_eval=tau,method=method,rtol=2e-11,atol=2e-14);assert s.success
        Q,P=s.y[:2],s.y[2:];r=np.linalg.norm(Q,axis=0);z=tau+np.log(r);th=np.arctan2(Q[1],Q[0]);v=np.sum(Q*P,axis=0)/r;w=(Q[0]*P[1]-Q[1]*P[0])/r
    else:
        def rhs(z,Y):
            th,w,v=Y;return [w/v,-w-G(th)/v,w*w/v]
        z=np.linspace(0,32,4001);s=solve_ivp(rhs,[0,32],[theta0,w0,v0],t_eval=z,method=method,rtol=2e-11,atol=2e-14);assert s.success
        th,w,v=s.y
    en=(v*v+w*w)/2+np.array([U(x) for x in th]);err=max(abs(en-E))/E;assert err<2e-8
    assert np.min(np.diff(v))>-1e-9
    nu2=k/(2*E)-.25
    if nu2>0:
        nu=np.sqrt(nu2);y=np.exp(z/2)*th;dy=np.exp(z/2)*(w/v+th/2);phase=np.unwrap(np.angle(y-1j*dy/nu));sel=(z>18)&(z<29);obs=np.polyfit(z[sel],phase[sel],1)[0];amp=np.hypot(y,dy/nu);assert abs(obs-nu)<3e-5;assert min(amp[sel])>1e-6;ratio=np.max(amp[sel])/np.min(amp[sel]);assert ratio<1.001
    else:nu=obs=ratio=float('nan')
    return nu,obs,err,ratio,th[-1],v[-1],k
profiles=[]
for E in [.7,1.,1.4,2.4]:
    for th,w in [(.12,.08),(-.22,.14)]:profiles.append(([1.],E,th,w))
for _ in range(4):
    x=rng.dirichlet(np.ones(3));profiles.append((x/np.arange(1,4)**2,1.,.17,-.12))
profiles.extend([([0,0,1/9],1.,.17,-.12),([2.],1.,.17,-.12),([0.],1.,.17,-.12),("power",1.,.17,-.12)])
errs=[]
for pr in profiles:
    a=run(*pr,'DOP853',False);b=run(*pr,'RK45',True);errs.extend([a[2],b[2]])
    if np.isfinite(a[0]):assert abs(a[1]-b[1])<2e-5
    print('profile',pr,'polar',a,'Cartesian',b,flush=True)
print('runs',2*len(profiles),'max energy error',max(errs))
~~~

Physical prediction: independently calibrate an angular restoring potential and verify radial dependence of the tangential force. At a fixed angular preparation increase radial launch energy across 2k; logarithmic oscillation rate changes continuously, then linear mode roots become real; at fixed E compare differently shaped wells of same curvature, which share asymptotic rate but not amplitudes. Measure R, theta, v, w and signed loss in F per log-radius, with total E conserved. Limits of static apparatus, losses, finite radial range and angular well must be assessed; no device or laboratory data claimed.

RESUME HERE: manager audit invariance and symmetry no-go scope. Degree-zero shape symmetry alone cannot fix energy ratio; retire simple fixed angular-potential or radial stiffness scans. Next test kinetic (velocity-dependent) interactions where the restoring coefficient might scale with kinetic energy rather than a material potential, with physical geodesic/Jacobi controls and a gauge-invariant receiver; check peer work before choosing. No arithmetic spectrum or RH-specific law, no fundamental discovery or decisive broad falsification, no routine notification. Prior research and schedules unchanged.