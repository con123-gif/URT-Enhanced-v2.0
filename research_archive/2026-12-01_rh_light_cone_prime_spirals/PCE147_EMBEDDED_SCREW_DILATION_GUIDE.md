# PCE147 — embedded screw-dilation guide, calibrated pitch law and passive-membrane obstruction
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped guide model; P1/G1 OPEN. Manager audit requested, no routine notification.

Preflight: AGENTS a45bff80; RESEARCH_STATE 91e1c96f; native log 4fccb595 (topic extracts); research protocol ca67d897; continuity 61459cfd; BOARD 2e3d347d (M153); PRIME_GEOMETRY relevant extracts and PG41/49/50; PCE146 at 34d9c867ac90e3542bde7684fa04576064547a99. Native CI summary 03:53:49Z PASS on 41c1b53, unrelated to this new result. PCE146 already establishes prescribed intrinsic kinetic focusing; new premise here is an actual Euclidean embedding, an independent Cartesian constraint solver and a static tension-only membrane obstruction. M153 collision unfolding is distinct. Full historical transcripts/auxiliary records not exhaustively recovered. Separate physics project, no native queue, gate, peer or registry edits.

## Exact realization and obstruction
A smooth fixed ideal constraint surface in ordinary Euclidean 3-space, r>0, with latitude theta in a neighborhood of zero:
X(r,theta)=r(cos(theta) cos(f(z)), cos(theta) sin(f(z)), sin(theta)), z=log(r/r0).
Let B(z)=f'(z), dimensionless. Direct dot products give induced metric ds²=A dr²+r² dtheta² with A=1+B² cos²(theta). No potential, workless constraint, unit particle mass. This embeds the PCE146 intrinsic metric for f=bz, with k=2b². The embedding is invariant under combined dilation and rotation by b log(scale), NOT ordinary dilation alone. Along theta=0 the particle follows an exact outward logarithmic spiral of pitch b, constant physical speed v_phys. At the equator s=sqrt(1+b²)r is arclength measured from the limiting apex for constant b. The particle transverse angle obeys the exact shape equations (w=dtheta/dz):
theta_z=w,
w_z=A_theta/2-w-w*(w²-A_theta*w-A_z/2)/A.
These follow from conservation E=(A rdot²+r² thetadot²)/2 and the radial/angular Euler-Lagrange equations; no external drive. In particular the linearized transverse equation on the equator is
theta_zz+[1-B B_z/(1+B²)]theta_z+B² theta=0.
For constant b, PCE146's basin theorem applies near the strict maximum A(0); nonzero nearby orbits for |b|>1/2 asymptotically have theta proportional to exp(-z/2) times a sinusoid with log-frequency nu=sqrt(b²-1/4). This is a pitch-to-sideband prediction, not an independently selected pitch. Both b and nu are dimensionless; speed affects physical elapsed time but not log-radius frequency. Adjacent late latitude-zero crossings have log-radius gap pi/nu; physical transverse displacement r sin(theta) grows as sqrt(r), despite angle decay.

Geometric invariant cross-check: at theta=0 write e=(cos f,sin f,0), e_phi=(-sin f,cos f,0). X_r=e+b e_phi, X_theta=r e_z. Choose unit normal n=(b e-e_phi)/sqrt(1+b²). Then X_rr=(b/r)(e_phi-b e), X_rtheta=e_z, X_thetatheta=-r e. Second fundamental form diagonal gives both principal curvatures -b/s. Thus K=b²/s² and signed H=-b/s (H is the average of principal curvatures). Equatorial normal reaction per unit mass has magnitude v_phys² |b|/s. A tension-only soap film in static equilibrium with no pressure difference, bending stresses or distributed body forces is minimal (first area variation H=0); its Gaussian curvature is nonpositive at every regular point. Therefore this guide cannot be a free equilibrium of that model for b!=0, and more generally a minimal membrane cannot furnish positive inverse-square Jacobi focusing along a geodesic. For a static membrane of constant isotropic surface tension gamma the required local pressure magnitude on the equator would be 2 gamma |b|/s (Young-Laplace); this is not a claim that such pressure alone realizes the entire surface. This is an explicit physical support cost, not simply a freely assigned metric.

Separate exact no-go: any smooth Euclidean submanifold invariant under *pure* positive dilations about the origin is locally parametrized X=r u(y) with |u|=1; induced mass metric is dr²+r² g_link (also after mass-weighted coordinates in flat many-particle configuration space). Along outward radial geodesics the second fundamental form has II(partial_r,.)=0 (differentiate X=r u), so radial sectional curvature is exactly zero by the Gauss equation. Transverse Jacobi equation in parallel frames is j''=0, with j=a+bs; angular displacements freeze or decay as 1/r, never oscillate logarithmically about the radial ray. This excludes a passive freely moving holonomically constrained radial ray on an ordinary Euclidean cone as a realization of PCE146, but not nonradial paths, screw-dilation geometries, dynamic constraints, elastic forces, or general kinetic metrics. No arithmetic assumption anywhere.

Physical test: independently measure geometric pitch from the equatorial guide, release frictionless small-latitude perturbations at several speeds with identical normalized direction, record logarithmic radius at successive equator crossings, and normal support load. Compare pure cone b=0, subthreshold b, pitch-reversed guide (same nu), and slowly varying power-law B=b(r/r0)^a. At fixed b>1/2 the sideband squared must satisfy nu²=b²-1/4, independent of launch energy. With variable pitch the above linear equation predicts drift rather than a single universal line. Real implementation requires bilateral constraints or confinement, friction control, finite guide length and sufficient radial dynamic range; no hardware provided. A pressure-free tension-only surface is a negative control, not a candidate self-generated geometry.

## Executed local physical-model experiment
Python/NumPy/SciPy in container, OPENBLAS_NUM_THREADS=1, exit 0 on final command. Cartesian constrained Newton equations integrated in scaled coordinates q=X/(1+t), tau=log(1+t), with velocity V=dX/dt (physical velocity), using DOP853. Constraint F(X)=n_phi(f) dot X=0; acceleration is -grad F*(V^T Hess F V)/|grad F|². The scaled implementation evaluates phase at z=tau+log|q| with all radius factors included. Independently integrated the intrinsic shape ODE in log radius with RK45; shared physical model, not shared RHS. 17 paired cases = 34 integrations. Four random pitches seeded 147, zero/subthreshold/threshold cases and variable power-law controls. Three fixed pitches at energies .125 and 8 (64-fold). Maximum sampled relative energy discrepancy 5.70334446e-10, max normalized constraint violation 1.63897613e-10, max absolute latitude disagreement 9.26189681e-12. At b=.75 measured nu=.5590169942708-.55901699427095; b=1 gives .8660254036760; b=2 gives 1.936491673063-1.936491673064. Zero/subthreshold/threshold b=0,.3,.5 have zero crossings over sampled interval. At b=2 and a=-.04 gaps increase from 1.76652015 to 4.29839832; a=0 late gaps near 1.62231; a=.04 gaps decrease from 1.50305835 to .60747843. All final programmed assertions passed. Initial power control b=1,a=-.08 yielded fewer than two crossings, causing an indexing failure in the gap comparison; retained this qualitative observation, changed the power comparison preparations to b=2,a=±.04 to obtain multiple intervals, not a relaxation of the original residual tolerances. Selected pitches/initial conditions, no fitted prime data. Finite double precision/time, no independent external replay, no measured guide or CI; the analytic support-load relation was derived, not directly numerically measured. Random control varies pitch, not arbitrary random geometry. No independent arithmetic emergence.

Exact final replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(147)
def twist(z,b,a):
    return (b*z,b,0.) if a==0 else (b*np.expm1(a*z)/a,b*np.exp(a*z),a*b*np.exp(a*z))
def run(b,a,E,th,w):
    c,s=np.cos(th),np.sin(th); x=np.array([c,0,s]); v0=np.sqrt(2*E/(1+b*b*c*c+w*w)); V=v0*np.array([c-w*s,b*c,s+w*c])
    def rhs(tau,Y):
        q=Y[:3]; v=Y[3:]; R=np.linalg.norm(q); z=tau+np.log(R); f,B,D=twist(z,b,a)
        n=np.array([-np.sin(f),np.cos(f),0]); e=np.array([np.cos(f),np.sin(f),0]); h=q@v; g=n-(e@q)*B*q/R**2
        fp=B*h/R**2; fpp=(D-2*B)*h*h/R**4+B*(v@v)/R**2
        hv=-2*fp*(e@v)-(e@q)*fpp-(n@q)*fp**2
        return np.r_[v-q,-g*hv/(g@g)]
    t=np.linspace(0,26,5201); sol=solve_ivp(rhs,[0,26],np.r_[x,V],t_eval=t,method='DOP853',rtol=2e-12,atol=1e-14); assert sol.success
    q,v=sol.y[:3].T,sol.y[3:].T; R=np.linalg.norm(q,axis=1); z=t+np.log(R); theta=np.arcsin(q[:,2]/R); h=np.sum(q*v,axis=1); W=(v[:,2]*R**2/h-q[:,2])/np.sqrt(R**2-q[:,2]**2)
    f,B,D=twist(z,b,a);F=(-np.sin(f)*q[:,0]+np.cos(f)*q[:,1])/R
    err=np.max(abs(np.sum(v*v,axis=1)/(2*E)-1)); con=np.max(abs(F)); assert err<2e-8 and con<2e-8 and np.min(h)>0
    def shape(z,Y):
        th,w=Y; _,B,D=twist(z,b,a); A=1+B*B*np.cos(th)**2; At=-B*B*np.sin(2*th); Az=2*B*D*np.cos(th)**2
        return [w,At/2-w-w*(w*w-At*w-Az/2)/A]
    ss=solve_ivp(shape,[0,z[-1]],[th,w],t_eval=z[z>=0],method='RK45',rtol=2e-11,atol=1e-14);assert ss.success
    delta=np.max(abs(ss.y[0]-theta[z>=0]));assert delta<2e-7
    freq=np.nan; nu2=b*b-.25
    if a==0 and nu2>0:
        nu=np.sqrt(nu2); y=np.exp(z/2)*theta; dy=np.exp(z/2)*(W+theta/2);phase=np.unwrap(np.angle(y-1j*dy/nu));sel=(z>15)&(z<23);freq=np.polyfit(z[sel],phase[sel],1)[0];assert abs(freq-nu)<3e-4
    ix=np.where(theta[1:]*theta[:-1]<0)[0]; cross=z[ix]-theta[ix]*(z[ix+1]-z[ix])/(theta[ix+1]-theta[ix]);
    return err,con,delta,freq,cross
rows=[]
for b in [0,.3,.5,.75,1,1.5,2,*rng.uniform(.6,1.8,4)]:
    for E in [.125,8] if b in [.75,1,2] else [1]:
        r=run(b,0,E,.12,.04);rows.append(r);print('log',b,E,*r[:4],len(r[4]),flush=True)
        if b<=.5:assert len(r[4])<=1
for a in [-.04,0,.04]:
    r=run(2,a,1,.12,.04);rows.append(r);d=np.diff(r[4]);print('power',a,*r[:4],d,flush=True)
    if a<0:assert d[-1]>d[0]*1.5
    if a>0:assert d[-1]<d[0]*.6
print('SUMMARY',len(rows),np.max(np.array([r[:3] for r in rows]),axis=0),flush=True)
~~~

RESUME HERE: manager audit embedding, sign conventions, curvature/support-load and pure-cone obstruction. This closes the ordinary embedding question, not self-generated pitch or arithmetic selection. Next explore a reciprocal elastic/torsional degree of freedom with its own independently derived inertia and stress, where pitch becomes an output rather than fixed geometry, checking existing cone inertia and PG41 overlap. If no suitable passive mechanism, derive the conserved angular momentum obstruction for a finite-inertia expanding constraint. No new fundamental law or decisive broad falsification; no notification; prior research and schedules unchanged.
