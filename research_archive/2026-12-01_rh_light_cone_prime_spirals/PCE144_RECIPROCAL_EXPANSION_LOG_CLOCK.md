# PCE144 — reciprocal expansion generates a stable logarithmic clock at fixed total energy
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite model and local tests; P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: AGENTS root, native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 727dd291 (00:40 PASS for unrelated a8f042e), BOARD dfd032f0 (M150 zero-energy homogeneous attraction), CONE_ENERGY 66f5f61a, PRIME_GEOMETRY c633efb8, LOG_TIME 59aeeff7, MANUSCRIPT searched, PCE143 at 17816aaec8c52488a6d697aa97b51d0c38b212ff. Checked relevant excerpts and board keywords (inverse-square, expanding, acoustic, ballistic, log oscillator); not exhaustive historical archive, registry or conversations. M63–M66 concern acoustic return in expansion; M150 concerns homogeneous attractive zero-energy particles; current model instead has positive energy and reciprocal variable stiffness, with no imposed time dependence. Integration was asked to test wave medium with conserved action; here the model does not assume conserved internal action. PCE143 showed ideal vortex phase depends on shape and requires exact signed moment; current question is whether a different system has an asymptotically stable log frequency insensitive to internal preparation. Arithmetic and golden labels not inserted.

## Exact autonomous positive-energy model
Mass-normalized coordinates R>0 and vector q (all length units), conjugate velocities v and p. Choose constant symmetric positive definite matrix K (velocity squared units), e.g. linear elastic mode stiffness varying inversely with squared geometric scale. Physical realization would require calibrating this constitutive law and a reciprocal scale degree of freedom; neither derives from fundamental matter in this note. Hamiltonian
H=(v²+|p|²+q^T K q/R²)/2=E.
Equations Rdot=v, vdot=q^T K q/R³, qdot=p, pdot=-Kq/R². Positive energy exact, no pump or prescribed R(t). For R0>0,v0>0 the solution exists forward, R grows at least linearly; v<=sqrt(2E), all velocities bounded, no singularity. Define z=log(R/R0), u=q/R. Then
u_z=p/v-u, p_z=-Ku/v, v_z=u^T K u/v.
On this autonomous system the energy bounds u,p,v; v is monotone, v>=v0. Its omega-limit set is nonempty compact and invariant (smooth dynamics away from v=0); v constant there implies u=0 by strict positive K, and invariance of u=0 implies p=0. Thus u,p tend to zero and v tends to V=sqrt(2E). In particular all initial internal energy is asymptotically transferred to expansion in this model, no thermodynamic dissipation. R/t tends to V by integration. This is not an assumption of equipartition or an externally specified expanding geometry.

For each eigenvalue lambda>0 of K, the limiting (u,p) matrix is [[-1,1/V],[-lambda/V,0]]. Eigenvalues -1/2 +/- sqrt(1/4-lambda/V²) have strictly negative real parts, including repeated root. The full finite collection is Hurwitz. Since v→V, a positive definite quadratic Lyapunov function solving the constant limiting matrix Lyapunov equation bounds the nonautonomous (u,p) dynamics exponentially for sufficiently late z (coefficient perturbation tends to zero). Thus v_z=O(exp(-c z)) and v-V=O(exp(-c z)) for some c>0; in particular the coefficient error is integrable. For an individual supercritical mode lambda>V²/4, rescale y=e^(z/2)u, w=e^(z/2)p. These have limiting generator B=[[ -1/2,1/V],[-lambda/V,1/2]], B²=-(lambda/V²-1/4)I. Its exponential and inverse are bounded at all z. In the rotating frame X=e^(-Bz)(y,w), the equation is X'=C(z)X with integrable norm of C. Both fundamental matrix and inverse are bounded by Gronwall and converge (inverse derivative integrable as well); limit is invertible. Thus for any nonzero initial mode,
q_j/R = exp(-z/2)[A_j cos(nu_j z)+B_j sin(nu_j z)+o(1)],
nu_j=sqrt(lambda_j/(2E)-1/4)>0,
with nonzero limiting amplitude. Degeneracy of K is harmless in any fixed real eigenbasis. Because z=log(Vt/R0)+o(1), same log-time frequency and asymptotic relative exponent 1/2 in physical time. Absolute q grows as sqrt R, its fractional displacement shrinks; modal energy goes to zero at O(1/R) for the supercritical modes, so this is not a sustained finite physical power oscillator. For lambda below threshold the limiting roots are real, at threshold repeated; this note does not assert a uniform asymptotic critical expansion or exclude finite transient zero crossings. No RH analogy promoted to theorem.

New scoped positive result relative to PCE143: stable nonzero normalized oscillation and a preparation-independent log frequency at fixed E and K, without exact collapse geometry, externally prescribed expansion or dissipative feedback. But frequency depends continuously on both stiffness and total energy, and choice of K is unrestricted SPD: any finite positive log frequencies can be produced by choosing lambda_j=2E(nu_j²+1/4). Thus neither reciprocal energy conversion nor exact one-half normalization selects arithmetic. At fixed K, the invariant laboratory diagnostic is E(4nu²+1)=2lambda; increasing E can cross the critical value 2lambda from the oscillatory side. The exponent is a property of this inverse-square stiffness model, not RH.

## Executed receipt and replay
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 24 integrations (12 profiles, DOP853 and RK45). All programmed assertions passed; max relative energy discrepancy 2.0667645372896004e-10. R0=1, dimensionless variables; modal coordinates diagonal K. Three E values .7,1,1.4 with two preparations each; stiffness .9,1.7,3.1. At E=1 both preparations reproduce .44721360,.77459667,1.14017543, but amplitudes differ. At E=.7 first frequency .62678317 and E=1.4 .26726124. Three seeded random stiffness/initial amplitude profiles reproduce their independent targets, not the same frequencies. Mixed subcritical/critical/supercritical lambda=.2,.5,.8 tests above-threshold frequency .38729835 vs .38729833 at z=60; no assertions of subcritical asymptotic formula. Alternative powers alpha=1,3 in potential q^T K q/(2R^alpha), nondimensional with R0=1, matched initial energy/geometry/velocities: final-quarter phase slopes for alpha=1 are 22.74192434,31.35870249,42.31794506; alpha=3 .04001423,-.00176240,-.00276259. These are slopes of the inverse-square normalized phase diagnostic, not stationary frequencies or asymptotic proofs. alpha=1,3 stop z=8; inverse square z=32 or 60. No long-window comparison across powers beyond this. Both solvers integrate the same scale-coordinate equations and share implementation; not independent physical-time integration. Chosen K, E, amplitudes, powers and random seed are test inputs, not fitted physical constants. No external numerical measurements, interval certification, laboratory, or fresh CI for this note. Inverse-square stiffness is imposed as constitutive input, not independently generated; no arithmetic frequencies encoded or demonstrated. No literature novelty claim.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(144)
def run(lam,y0,w0,E,alpha,zmax,method,tol):
    lam=np.array(lam); y0=np.array(y0);w0=np.array(w0); n=len(lam)
    v0=np.sqrt(2*E-np.dot(w0,w0)-np.dot(lam,y0*y0))
    def rhs(z,Y):
        y,w,v=Y[:n],Y[n:2*n],Y[-1]; k=lam*np.exp((2-alpha)*z)
        return np.r_[w/v-y/2,w/2-k*y/v,alpha*np.exp(-z)*np.dot(k,y*y)/(2*v)]
    z=np.linspace(0,zmax,3001)
    sol=solve_ivp(rhs,[0,zmax],np.r_[y0,w0,v0],t_eval=z,method=method,rtol=tol,atol=tol*.01);assert sol.success
    y,w,v=sol.y[:n],sol.y[n:2*n],sol.y[-1];k=lam[:,None]*np.exp((2-alpha)*z);energy=(v*v+np.exp(-z)*np.sum(w*w+k*y*y,axis=0))/2
    err=max(abs(energy-E))/E;assert err<1e-8 and np.min(np.diff(v))>-1e-9
    nu=np.sqrt(np.maximum(lam/(2*E)-.25,0)); slope=[]; amps=[]
    for i in range(n):
        if nu[i]>0:
            dz=w[i]/v-y[i]/2; phase=np.unwrap(np.angle(y[i]-1j*dz/nu[i]));sel=z>=zmax*.75
            slope.append(np.polyfit(z[sel],phase[sel],1)[0]);amps.append(np.hypot(y[i],dz/nu[i])[-1])
        else:slope.append(np.nan);amps.append(np.nan)
    slope=np.array(slope);mask=nu>0
    if alpha==2:
        assert abs(v[-1]/np.sqrt(2*E)-1)<2e-6
        assert max(abs(slope[mask]-nu[mask]),default=0)<2e-5
        assert min(np.array(amps)[mask],default=1)>1e-7
    print('alpha,E,lambda',alpha,E,lam,'z',zmax,'freq',slope,'target',nu,'amp',amps,'v',v[-1],'energy err',err)
    return slope,err,v[-1]
profiles=[]
for E in [0.7,1.,1.4]:
    for a in [0.1,0.3]:profiles.append(([.9,1.7,3.1],[a,-.6*a,.5*a],[.3*a,a,-.2*a],E,2,32))
for j in range(3):
    l=np.exp(rng.uniform(np.log(.65),np.log(4),4));profiles.append((l,rng.uniform(-.2,.2,4),rng.uniform(-.2,.2,4),1.,2,32))
profiles += [([.2,.5,.8],[.2,.1,.1],[.1,-.1,.2],1.,2,60),([.9,1.7,3.1],[.2,-.12,.1],[.06,.2,-.04],1.,1,8),([.9,1.7,3.1],[.2,-.12,.1],[.06,.2,-.04],1.,3,8)]
errs=[]
for args in profiles:
    a=run(*args,'DOP853',2e-11);b=run(*args,'RK45',2e-10);errs.extend([a[1],b[1]]);assert np.nanmax(abs(a[0]-b[0]))<2e-6
print('runs',2*len(profiles),'max energy error',max(errs))
~~~

Physical discriminator: reciprocal variable-length mechanical oscillator with independently calibrated k(R)∝1/R², measure R, relative displacement and expansion speed; change initial internal preparation at fixed total energy and then vary total energy at fixed stiffness. Compare predicted normalized phase frequency, amplitude envelope and asymptotic expansion speed; controls with k(R)∝R^-1,R^-3. Real mechanism must justify that constitutive scaling, positive kinetic metric and small losses; not an existing device claim. Very large scale changes used for asymptotic numerical checks are not implied achievable in the laboratory.

RESUME HERE: P1/G1 OPEN. Manager audit compact omega-limit, exponential stability and rotating-frame nonzero amplitude. Stable log clock obtained in model but arbitrary stiffness/energy allows arbitrary frequency. Next investigate a physical symmetry that could enforce a stiffness-to-energy ratio independently of preparation and constitutive design (first check peer work and exact finite model controls); do not merely resweep current K. No changes to board, native gates, workflows, prior archive or schedules. No fundamental discovery or decisive falsification of broad hypothesis; private checkpoint only.
