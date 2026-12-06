# PS110 — 2026-12-06 — exact nonlinear charge-protected shape stability with arbitrary detuning

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this reduced model at fixed nonzero charges; P1 OPEN. Manager audit requested. No notification-level fundamental discovery. 

Preflight: AGENTS.md, state 91e1c96f (head), log 4fccb595 (head), protocol ca67d897 (head), continuity 61459cfd, BOARD 0636966a (M121), PS108 blob daeeddbef, PS109 commit 64089444ad7afe493c40a9101f59f29a610ba156. Dedicated AGENTS absent (404). Recovered conversation records include Dec 2 P-Z27 quadrature stress cancellation, Dec 5 P-Z79 polarization-dependent transfer and P-Z98 angular-momentum energy floor, and Dec 6 detuning/metric transfer. These are precursors, not claimed new here; the new target is nonlinear shape confinement for the PS108 hyperbolic moduli energy with detuned circular sectors. Full historical records and those other lanes' original certificates, unrelated CI and auxiliary archives not exhaustively recovered. User's separate-project correction supersedes old queue; no board, gate, registry, old files or schedule changes.

## Exact derivation and scope

In PS109 coherent real wave modes gave an exact weak-coupling linear instability of a balanced periodic shape. Now take each independent real scalar oscillator sector to be a two-component isotropic oscillator (e.g. a complex scalar with global phase symmetry, or two independent identical real fields), with no interactions breaking its separate O(2) symmetry. The leading shape-dependent frequency is omega_i sqrt(f_i), where f_i=q_i/q_i(tau0), q_i=a_i^2 y+(a_i x-b_i)^2/y on marked hyperbolic shape space. PS108 establishes Hess f_i=f_i g_H, |grad log f_i|=1 for g_H=(dx^2+dy^2)/y^2. Arbitrary positive omega_i may differ across sectors, by choosing period magnitudes; no imposed zeta frequencies or fitted constants. Time, amplitude and inertia units are as in PS109. Positive shape inertia M is chosen, not a derived gravitational inertia.

Hamiltonian H= y^2(p_x^2+p_y^2)/(2M) + sum_i (|P_i|^2 + omega_i^2 f_i |Q_i|^2)/2. For each planar Q_i,P_i the signed Noether charge J_i=Q_i1 P_i2-Q_i2 P_i1 is conserved exactly by the full reciprocal equations: Qdot=P, Pdot=-omega_i^2 f_i Q. This conservation does not require slow variation or equal frequencies between sectors. For nonzero J_i, polar reduction (R_i=|Q_i|>0) gives
H=K_shape+sum_i [Rdot_i^2/2+J_i^2/(2R_i^2)+omega_i^2 f_i R_i^2/2].
By AM-GM, U(tau)=sum_i |J_i| omega_i sqrt(f_i) <= H, equality exactly at vanishing shape and radial momenta and R_i^2=|J_i|/(omega_i sqrt(f_i)). Let n_i=grad f_i(tau0) in the orthonormal tangent frame. Choose charges satisfying sum_i |J_i| omega_i n_i=0 (balanced stress). Then tau0 is a critical point of U; actual circular solutions Q_i=A_i(cos(omega_i t+theta_i), sign(J_i) sin(omega_i t+theta_i)) with A_i^2=|J_i|/omega_i and fixed tau0 have identically zero total force, even if omega_i are irrationally related. No common period or phase synchronization is needed.

Since Hess sqrt(f_i)=sqrt(f_i)[g_H/2-d log(f_i) tensor d log(f_i)/4] >= sqrt(f_i) g_H/4, the weighted U is geodesically strictly convex on the full marked upper half-plane; tau0 is its unique global minimizer and along any unit geodesic from tau0, U''>=U/4>=U0/4, U'(0)=0. Integrate twice to get U(tau)-U0 >= U0 d_H(tau,tau0)^2/8, where U0=sum |J_i| omega_i. Thus every exact nonlinear solution of this reduced autonomous model with those charges satisfies

d_H(tau(t),tau0) <= sqrt(8*(H-U0)/U0).

Moreover H-U bounds all nonnegative radial kinetic and centrifugal-square deviations, since J_i^2/(2R_i^2)+omega_i^2 f_i R_i^2/2 - |J_i|omega_i sqrt(f_i) = (|J_i|/R_i-omega_i sqrt(f_i)R_i)^2/2. Compact shape balls and nonzero charges bound all radii away from zero/infinity and momenta; exact solutions extend globally at finite H. This establishes nonlinear orbital stability modulo independent phase rotations on fixed-charge leaves, not phase locking or asymptotic attraction. Zero charges lose this mechanism; PS109 is not contradicted because its real coherent pump has no such protected charges. Pairing with opposite orientation across sectors still works since weights are absolute charges. If only one total charge survives interspecies mixing, the separate fixed-charge bound does not automatically apply. No full hyperbolic time-dependent metric PDE or gravity identification, no proof of stability at finite holonomy beyond leading truncation. On an actual complex wave the global U(1) charge is exact under phase-invariant interactions, but separate sector charges require independent symmetries and radiation may redistribute charge among soft/hard modes; the reduced inequality cannot silently be transferred to a full PDE without identifying its lowest eigenvalues and a closed-system energy. 

Physical prediction: calibrate shape inertia, frequency slopes, and the individual conserved circular wave charges in a variable-modulus waveguide. Independently measure total energy above the balanced circular minimum, then bound maximum shape displacement by the square-root law above, regardless of frequency detuning and initial phases. Compare equal-energy real standing-wave preparations (zero charge; PS109 unstable at weak coupling), circular equal-frequency preparation, circular detuned power-law and random profiles at nonarithmetic shapes. The charge state, sector strengths, reference modulus and M are prepared, not selected dynamically. This decisively excludes the conjecture that the PS109 coherent instability must persist under all physically different wave preparations; it does not exclude RH-as-physics or establish arithmetic geometry preference. The same confinement holds for any modulus with independently balanced directions. Ordinary Noether/energy mechanics, no novelty claim beyond this scoped derivation. No logarithmic spectrum generated.

## Executed nonlinear controls

Local Python/SciPy (not CI), 12 independent integrations: three shapes/frequency profiles, two perturbation scales, two tolerances; 200 dimensionless time units and 1001 observation points each. All programmed assertions passed. Frequency profiles: uniform (1,1,1), power (1,0.7071067811865476,0.5773502691896257), seeded random (1.8270267816750836,1.0175653819630028,1.346532356059118). The latter two use nonarithmetic reference shapes (.1,1.2),(-.27,1.4) as generic controls, not a proof that their exact uniformizing groups are nonarithmetic. Equal stress weights omega_i^2 A_i^2=1 chosen for balance, not dynamically generated. 

Profile | perturbation | bound | sampled max displacement (tight tolerance)
---|---|---|---
uniform | .003 | .0081121716465 | .00302148687936
uniform | .03 | .08085784493 | .03034668930182
power | .003 | .0081376488510 | .00303533744655
power | .03 | .0811134457826 | .03047341773068
random | .003 | .0081567964804 | .00302967958232
random | .03 | .0813055415499 | .03043748911568

Maximum absolute energy error 2.1006751893537512e-10, individual charge error 1.0672362993346951e-10 across both tolerances. These are sampled conservation discrepancies, not certified numerical error enclosures. The rigorous bound is analytic; finite integration does not establish infinite-time stability. No laboratory validation.

Replay executed:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
def cert(tol=1e-10):
    out=[]
    for name,ref,w in [('uniform',(.5,np.sqrt(3)/2),np.ones(3)),('power',(.1,1.2),np.arange(1.,4.)**-.5),('random',(-.27,1.4),np.exp(np.random.default_rng(110).uniform(-.7,.7,3)))]:
        x0,y0=ref
        th=2*np.pi*np.arange(3)/3
        a=np.cos(th/2)/np.sqrt(y0); b=a*x0-np.sqrt(y0)*np.sin(th/2)
        A=1/w; J=w*A*A; M=20.
        def geo(x,y):
            z=a*x-b
            return a*a*y+z*z/y,2*a*z/y,a*a-z*z/y**2
        def values(Y):
            x,y,px,py=Y[:4]
            Q=Y[4:10].reshape(3,2); P=Y[10:16].reshape(3,2)
            f,fx,fy=geo(x,y)
            H=y*y*(px*px+py*py)/(2*M)+.5*np.sum(P*P+w[:,None]**2*f[:,None]*Q*Q)
            L=Q[:,0]*P[:,1]-Q[:,1]*P[:,0]
            d=2*np.arcsinh(np.sqrt(((x-x0)**2+(y-y0)**2)/(4*y*y0)))
            return H,L,d
        def fun(t,Y):
            x,y,px,py=Y[:4];Q=Y[4:10].reshape(3,2);P=Y[10:16].reshape(3,2)
            f,fx,fy=geo(x,y);W=w*w*np.sum(Q*Q,axis=1)/2
            return np.r_[y*y*px/M,y*y*py/M,-W@fx,-y*(px*px+py*py)/M-W@fy,P.ravel(),(-w[:,None]**2*f[:,None]*Q).ravel()]
        for e in [.003,.03]:
            R=A*(1+e*np.array([1,-.5,.25]))
            Y=np.r_[x0+e*y0,y0,0.,e, np.c_[R,np.zeros(3)].ravel(),np.c_[np.zeros(3),J/R].ravel()]
            H0,L0,_=values(Y); U0=np.sum(w*J); bound=np.sqrt(8*(H0-U0)/U0)
            sol=solve_ivp(fun,[0,200],Y,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,200,1001),max_step=.15)
            assert sol.success
            vals=[values(v) for v in sol.y.T]
            dmax=max(v[2] for v in vals);herr=max(abs(v[0]-H0) for v in vals); jerr=max(np.max(abs(v[1]-J)) for v in vals)
            assert dmax<=bound+1e-6 and herr<1e-7 and jerr<1e-7
            out.append((name,e,w.tolist(),bound,dmax,herr,jerr))
    return out
if __name__=='__main__':
    for v in cert()+cert(1e-12):print(v)
~~~

Manager audit: compare P-Z27/P-Z98 prior precursors, verify Hessian bound and fixed-charge scope; note distinct from PS109 single-real-field instability. RESUME HERE: derive whether the full covariant complex scalar wave energy at fixed global Noether charge obeys a sharp spectral lower bound even with cusp continuum and mode mixing; investigate failure of shape confinement when individual charges can exchange, not another prepared balance sweep. P1 remains open. No notification-level fundamental discovery.
