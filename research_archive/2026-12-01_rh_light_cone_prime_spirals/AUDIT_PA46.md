# PA46 — exact rotational energy-transfer obstruction and gyroscopic spectral splitting
2026-12-03. Independent audit lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mechanical identities; local numerical certificate, not independent CI. No fundamental-law or arithmetic discovery claimed. Manager handoff, not a competing research queue.

Preflight: root AGENTS 8db0201d, state 4b9a3263, log cb7e2eb1, protocol ca67d897, continuity 61459cfd, BOARD M46 658432106d71ba5f5d25c678ebd32267133d892e, PA45 94fea87e, PG45 within PRIME_GEOMETRY 65a2d592, CONE_ENERGY 66f5f61a, I45 OBLIGATIONS 70f90b0a retrieved. Separate Cathedral CI summary a5cd0858 reports FAIL 16:25:13 UTC, run 47143591328; existing native gates not changed or investigated and this is not a PA46 certificate. PG41 already derived planar shape/action holonomy; M46 gives free three-axis non-Abelian orientation; earlier CE rotor stiffness studies distinct. PA45 audited M45. Full auxiliary history and original transcripts not exhaustively recovered; no literature priority asserted. This is a narrow adversarial conservation check of the next M46 proposal rather than a search for nonlinear resonances (manager lane).

## M46 accepted scope
Kinetic energy completes the square in locked angular momentum, leaving positive reduced inertia mu=D(1-D). With L=0, the reconstructed angular velocity is -D qdot. For equal d in the orbit plane, w(tau)=Rot_axis(tau) w0, so d(R Rot_axis)/d tau=(R Rot_axis) hat(w0+axis); signs of the two exponentials in M46 correct. At a complete cycle the second factor is identity. In the stated principal interval the trace gives the angle 2pi(sqrt(1+A^2)-1); beyond it trace cannot determine the unwrapped angle. Reversal of a closed path with same basepoint gives inverse path-ordered rotation, not just a sign change of an arbitrary principal-axis angle. Product of Rodrigues matrices gives the stated finite support including sum/difference lines; coefficients can vanish. Prepared circular and straight harmonic orbits have equal E and E/Omega but unequal internal angular momentum. Distinct planes re-prepared externally, not spontaneous switching. No issue found in M46's stated claims. Its L=0 run does not test nonzero spatial momentum conservation; this note supplies that test with full attitude.

## Exact obstruction: nonzero spin does not provide internal energy for an isotropic locked carrier
Let J be constant positive locked inertia tensor, D positive diagonal shaft inertia, J-D positive definite, and arbitrary conservative differentiable shaft potential V(q). Same units as M46: inertia I0, time t0, energy I0/t0^2, angular momentum I0/t0. No external torque. Three balanced axisymmetric rotors; locked inertia includes transverse contributions. The following extends M46 algebra without inserting arithmetic amplitudes or frequencies:
K= (omega^T J omega+2 omega^T D qdot+qdot^T D qdot)/2,
L=J omega+D qdot, P=D(omega+qdot),
Ldot=L cross omega, Pdot=-grad V, Rdot=R hat(omega).
Solving gives omega=(J-D)^(-1)(L-P). Define mu=D-D J^(-1)D>0 by Schur complement. Then
E = (L^T J^(-1)L)/2 + E_int,
E_int = qdot^T mu qdot/2 + V(q),
P = D J^(-1)L + mu qdot,
mu qddot=-grad V-D J^(-1)Ldot.
R L and E conserved by the equations. In particular |L| is constant. For J=Id, E_int is conserved exactly at arbitrary amplitude and nonzero angular momentum. Indeed Ldot=-L cross D qdot, and mu qddot=-grad V+D (L cross D qdot), a gyroscopic force doing zero net work on internal coordinates. Nonzero spin can affect trajectories and transfer energy among internal coordinates but cannot act as an energy reservoir for their total. Do not confuse noncommuting orientation, individual modal exchange, or changing body-frame spin with net energy uptake. For general constant J, between ANY two times,
|E_int(t)-E_int(s)| <= (|L|^2/2)(1/lambda_min(J)-1/lambda_max(J)).
This bound follows immediately from total energy and Rayleigh bounds for rotational energy. It tends to zero with locked-inertia anisotropy, uniformly in time, even if dynamics chaotic. No assertion of saturation or a bound on individual mode transfer. For positive elastic V the isotropic case also has exact energetic confinement on its sublevel sets. Spin-only preparation q=qdot=0 in a potential minimum is an exact stationary shape for isotropic J, so no spontaneous shaft excitation from pure steady spin in this ideal system; anisotropy can invalidate this. This is an exact counterexample to treating nonzero total angular momentum alone as available internal pump energy.

## Local spectral discriminator at isotropic inertia
Consider stationary shape q=0, qdot=0, spin L0, with V=k u^T u/2, u=sqrt(mu) q, k>0. In the full body equations linearize Ldot=-L cross D qdot: delta Ldot=-L0 cross D delta qdot. Hence small internal vibrations satisfy
u'' + k u = G u', G=S hat(L0) S, S=D mu^(-1/2) diagonal.
G is real skew. In 3D G=hat(gvec), gvec=det(S) S^(-1)L0 by the cross-product transformation; g=|gvec|. The transverse circular frequencies are (sqrt(g^2+4k) +/- g)/2 and the longitudinal one sqrt(k). The pair product is k and their difference is g. At g=0 all three coincide. The gyroscopic splitting is continuous, tunable, not a logarithmic spectrum; for positive k all modes are stable in the reduced linear system. More generally positive harmonic Hessian gives a positive quadratic conserved norm and purely imaginary semisimple internal dynamics. Full body linearization has additional neutral spin-direction constants; do not interpret them as internal resonances. Attitude observation can mix spin and vibration lines; measure shaft motions directly for this prediction. Units: frequencies /t0, g/t0 and k/t0^2. No claim of nonlinear resonance exclusion, thermal dynamics, arithmetic selection, or universal stability of anisotropic J.

Physical test: independently calibrate complete locked tensor, shaft inertias, elastic stiffness, and spatial angular momentum, measure shaft displacement/velocity and carrier attitude/velocity under torque-free suspension/free fall. Compare isotropic locked tensor versus known small anisotropy, at identical initial q,qdot,L. The exact energy difference bound and zero internal work at isotropy are independently testable; measure rotational energy separately, not just angular speed. For harmonic shafts, vary spin and compare sideband splitting and pair product against calibrated k and D. Finite bearing losses, support torques, imperfect isotropy, flexible carrier, limited shaft travel, sensor inertia and non-axisymmetric rotors change assumptions. Tested inertia fractions .08-.22 and anisotropy .01/.12 chosen independently; plausible positive shell inertia for disk rotors (subtract locked axial/transverse contributions, remaining diagonal components positive and obey triangle inequalities for these ranges). No laboratory result.

## Executed local receipt
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. 36 full q,L,P,R integrations (three central power laws p=2,3,4; four preparations per power, one uniform and three seeded random shaft inertias; three locked tensor anisotropies each), and 36 independently integrated reduced q,qdot,L controls, 1001 samples each through t=35. All final assertions passed first run. Max relative total energy drift 5.988221030150953e-11, max spatial momentum norm discrepancy 1.970787502589635e-11, max orientation orthogonality Frobenius discrepancy 2.275002899088602e-10, max full vs reduced state discrepancy 1.8172297000518256e-10. Isotropic max internal energy range 5.085806775717572e-11. Anisotropic range/cap from .07144448527969567 to .5688981590761378; no saturation asserted. 16 randomized harmonic gyroscopic frequency tests, each comparing reduced eigensystem and independent full canonical q,L,P Jacobian. Max frequency discrepancies 1.7763568394002505e-15 and 2.220446049250313e-15, no positive real parts beyond tolerance. All frequency products passed. Sampled numerical checks supplement exact proofs; no independent CI or laboratory validation.

Reproduction (executed local /tmp/pa46.py; unused import/output lines omitted):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(46120305)
def hat(v):
 x,y,z=v;return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def run(J,d,p,k,q0,v0,L0,T=35):
 mu=d-d*d/J;S=np.sqrt(mu)
 def rhs(t,y):
  q,L,P=y[:3],y[3:6],y[6:9];R=y[9:].reshape(3,3)
  w=(L-P)/(J-d);v=P/d-w;u=S*q
  return np.r_[v,np.cross(L,w),-k*S*u*np.linalg.norm(u)**(p-2),(R@hat(w)).ravel()]
 w0=(L0-d*v0)/J;P0=d*(w0+v0)
 y0=np.r_[q0,L0,P0,np.eye(3).ravel()];ts=np.linspace(0,T,1001)
 sol=solve_ivp(rhs,(0,T),y0,t_eval=ts,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
 q,L,P=sol.y[:3].T,sol.y[3:6].T,sol.y[6:9].T;R=sol.y[9:].T.reshape(-1,3,3)
 w=(L-P)/(J-d);v=P/d-w;u=q*S
 Ei=.5*np.sum(mu*v*v,axis=1)+k*np.linalg.norm(u,axis=1)**p/p
 Er=.5*np.sum(L*L/J,axis=1);E=Ei+Er
 err=np.max(abs(E/E[0]-1));mom=np.max(np.linalg.norm(np.einsum('tij,tj->ti',R,L)-L0,axis=1));ort=np.max(np.linalg.norm(R.transpose(0,2,1)@R-np.eye(3),axis=(1,2)))
 split=np.ptp(Ei);cap=.5*(L0@L0)*(1/J.min()-1/J.max());assert split<=cap+2e-8 and err<2e-8 and mom<2e-8 and ort<2e-8
 def reduced(t,y):
  q,v,L=y[:3],y[3:6],y[6:9];w=(L-d*v)/J;Ld=np.cross(L,w);u=S*q
  vd=(-k*S*u*np.linalg.norm(u)**(p-2)-d*Ld/J)/mu
  return np.r_[v,vd,Ld]
 alt=solve_ivp(reduced,(0,T),np.r_[q0,v0,L0],t_eval=ts,rtol=2e-11,atol=2e-13,method='DOP853');assert alt.success
 diff=np.max(abs(alt.y.T-np.c_[q,v,L]));assert diff<2e-8
 return err,mom,ort,diff,split,cap
rows=[]
for p in [2,3,4]:
 for i in range(4):
  d=np.full(3,.18) if i==0 else rng.uniform(.08,.22,3);k=rng.uniform(.6,1.4);q0=rng.normal(size=3)*.4;v0=rng.normal(size=3)*.5;L0=rng.normal(size=3)*.8
  for eps in [0,.01,.12]:
   J=np.array([1-eps,1,1+eps]);z=run(J,d,p,k,q0,v0,L0);rows.append(z);assert eps!=0 or z[4]<2e-8
fr=[]
for i in range(16):
 d=rng.uniform(.08,.22,3);L=rng.normal(size=3)*1.5;k=rng.uniform(.5,2);mu=d*(1-d);S=d/np.sqrt(mu);G=np.diag(S)@hat(L)@np.diag(S);g=np.linalg.norm(np.linalg.det(np.diag(S))*L/S)
 M=np.block([[np.zeros((3,3)),np.eye(3)],[-k*np.eye(3),G]])
 val=np.linalg.eigvals(M);actual=np.sort(val.imag[val.imag>1e-8]);pred=np.sort([np.sqrt(k),(np.sqrt(g*g+4*k)-g)/2,(np.sqrt(g*g+4*k)+g)/2]);err=np.max(abs(actual-pred));assert err<1e-12 and max(abs(val.real))<1e-12
 I=np.eye(3);B=np.diag(1/(1-d));D=np.diag(d);Z=np.zeros((3,3));H=hat(L)
 F=np.block([[Z,-B,np.diag(1/d)+B],[Z,H@(B-I),-H@B],[-k*np.diag(mu),Z,Z]])
 vv=np.linalg.eigvals(F);other=np.sort(vv.imag[vv.imag>1e-8]);err2=np.max(abs(other-pred));assert err2<1e-12 and max(abs(vv.real))<1e-12
 assert abs(pred[0]*pred[2]-k)<1e-12
 fr.append((err,err2))
print('SUMMARY',len(rows),np.max(np.array(rows)[:,:4],axis=0),'isotropic max split',max(z[4] for z in rows if z[5]==0),'anisotropic max split/cap',max(z[4]/z[5] for z in rows if z[5]>0),'min',min(z[4]/z[5] for z in rows if z[5]>0),'freq',np.max(fr,axis=0))
~~~

## Additional assigned audit scopes
PG45: lower bound follows from pointwise sigma-model squares and J>=Jinf. For fixed A, smooth compact cutoff texture approaches conformal degree energy; spatial rescaling leaves this energy invariant. Scalar annulus cost pi A^2/L integral g'^2; for fixed A the potential term vanishes by dominated convergence on unit disk. Take infimum over A only after L→infinity for fixed A, or use the explicit quantitative log L sequence. No limit exchange with uncontrolled varying A needed. Nonattainment for strict V and Jinf<J(0) valid for Q≠0. Not evidence of dynamical shrinkage or arbitrary charge creation. PG46 quartic extension not audited here.

I45: infinite-volume zero mode cannot exist at tuned k=kc because Fourier solution qhat=g x fhat/a behaves as angular dipole factor /|k|, whose square integral diverges logarithmically on an angular sector of positive measure in two dimensions (positive C). If x=0 then a qhat=0 almost everywhere implies q=0, since a vanishes only at a measure-zero point on torus. Weighted Cauchy-Schwarz and form threshold valid even though A^-1 f not l2; sharpness by spectral cutoffs. The finite critical zero mode projection of receiver velocity per impulse is 1/(m+g^2||A^-1 f||^2), with correct mass metric. Infinite marginal response is an Abel average, not pointwise real-time decay. No symmetry selecting kc established. These are analytical scope checks, no duplicate numerical replay.

Manager handoff: M46 accepted; for isotropic locked inertia the proposed feedback at nonzero spin is strictly gyroscopic, with zero net energy transfer to internal degrees of freedom; anisotropy bounds possible net exchange uniformly at all times. Individual internal modes still interact; nonlinear resonance search is not excluded, but no spin-energy-pump claim at isotropy. Harmonic line splitting and pair product offer independently calibrated control before nonlinear claims. No autonomous prime/zeta spectrum or physical RH law established; P1/G1 OPEN. Not a substantial new fundamental discovery or broad decisive falsification; no user notification. RESUME HERE: audit actual next manager candidate against separate energy ledger, distinguish redistribution among shaft modes from rotational energy exchange; no redundant parameter sweeps. Previous evidence, gates, workflows and schedules unchanged.
