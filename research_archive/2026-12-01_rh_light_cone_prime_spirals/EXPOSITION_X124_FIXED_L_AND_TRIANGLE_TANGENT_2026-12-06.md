# X124 — ensemble variance versus actual shape dynamics at fixed angular momentum
2026-12-06. Research Synthesis lane, M123 exposition assignment; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped linear theorem and local finite-amplitude test). P1/G1 open. No novelty claim or arithmetic generator. No gates/schedules changed.
Preflight: AGENTS, leading state/log/protocol/continuity (91e1c96f,4fccb595,ca67d897,61459cfd), BOARD full retrieval including M121/122/123, prior X123 commit c4dbbacffbd0e39595dbeeedf55584ab75be921d. Latest unrelated Cathedral CI summary 62fe8811 at 21:49 UTC. Searched board for rotating triangle, gyroscopic, Jordan; earlier unrelated gyroscopic and Floquet tests but no matching rotating triangle result in board. Full historical auxiliary archives not exhaustively checked. No duplication of M123 coarea audit or quadrature lane, no new static shell integral.

## Physical hypothesis
Does the divergent angular momentum variance of the unrestricted ideal logarithmic three-body ensemble imply instability in an individual orbit? M122 and X123 concern energy-shell preparations over different conserved L. M123 conditions on L; fixed-L shell finite for max bond/G<2/3, unrestricted shell finite only for <1/2, and every finite unrestricted shell has divergent second moment of L. These statements concern different trajectories; along any collision-free trajectory the total L is constant, so its temporal variance is exactly zero. Neither the ensemble variance nor its divergence determines local linear stability. Test independently measured shape motion at fixed total L, not a further statistical moment.

For three planar unit masses with center of mass removed, potential V=sum g_ij log r_ij (reference length 1), choose any nondegenerate triangle with side lengths r_ij^2=3g_ij/G and normalize G=3. Then R^2=sum |Q_i|^2=1, angular speed w=sqrt(3), and pair force coefficient g_ij/r_ij^2=1. Thus gradient=3q in orthonormal Jacobi coordinates q, and the triangle rotates rigidly at w. This is an exact bounded solution, despite divergent ensemble variance in the tested log profiles. It is a prepared orbit, not spontaneously selected scale. General units: w^2=G/(mR_geom^2) for unit relative masses rescaled to m and R_geom the COM-relative length; choose G and R_geom independently. No primes/zeta.

Hessian H of V at that configuration has Hq=-w^2 q by homogeneity of gradient, HJq=w^2 Jq by rotation covariance, and trace H=0 since log r is harmonic in 2D away from coincidence. J rotates each plane. The two-dimensional shape complement S=(q,Jq)^perp is invariant under H and J; trace of H restricted there is zero, so eigenvalues are +/-d. With matched coefficients, H=3I-2B_edge^T B_edge on the COM-free space, where B_edge maps a displacement to its three unit-direction edge extensions (one row per edge). A nondegenerate triangle has only rotation in its COM-free kernel (elementary infinitesimal rigidity: fix an edge by translation/rotation, the remaining vertex velocity perpendicular to both nonparallel edges must vanish). Consequently on S, d<3, since its maximum eigenvalue is strictly less than 3. In rotating coordinates shape perturbation y obeys
    y''+2w J_S y'+(H_S-w^2 I)y=0.
The shape characteristic polynomial is (lambda^2+w^2)^2-d^2. For d>0 its four roots are distinct imaginary +/-i sqrt(w^2 +/- d); hence bounded linear shape perturbations, not a nonlinear stability theorem. For uniform couplings the equilateral triangle has H_S=0: the 120-degree cyclic permutation combined with opposite spatial rotation fixes q,Jq and acts as nontrivial 120-degree rotation on S, so any invariant symmetric 2x2 H_S is scalar, then trace zero. Alternatively each three-edge extension Gram has diagonal 2 and off-diagonal 1/2 in consistently outward length gradients, hence eigenvalues 3,1.5,1.5; radial eigenvalue of H=-3, shape zero. Then (d/dt+wJ_S)^2 y=0 and y(t)=exp(-wJ_S t)(a+bt), i.e. secular linear growth for generic initial shape velocity. Pure imaginary eigenvalues alone do not give bounded perturbations in the degenerate case. Exact rigid solution still exists. With y(0)=0, y'(0)=epsilon u (unit shape direction), |y(t)|/epsilon=t at all linear times. The perturbation changes angular momentum by exactly zero initially because Jq perpendicular to S; total L is conserved nonlinearly. Energy differs from circular preparation by epsilon^2/2, not exactly energy matched. No finite-amplitude instability theorem or asymptotic escape inference.

The power-law controls V=sum k_ij (r_ij^s-1)/s, s=.5,1.5, have coefficients k_ij=r_ij^(2-s) for identical prepared shape and w. These are matched force at the operating point, not fixed total energies or matched Hessians. Equal log vs equal positive power can therefore be distinguished by shape response even though same circular frequency. Unequal log shape responses can exhibit long beats as d tends to zero. At equal positive powers the two linear shape frequencies are w +/- sqrt(3s/2) in absolute value (H_S=3s/2 I), so a full-turn strobe can alias an oscillation to zero; particularly s=.5. We report stroboscopic displacement, NOT continuous peak gain. No inference about all possible perturbation directions in numerical experiment. A laboratory discriminator is a three-body mechanical analogue with independently calibrated pair laws and shape-sensitive measurement: prepare a rotating triangle at a fixed angular momentum, apply infinitesimal transverse-to-(q,Jq) velocity impulse (no torque to first order and exact L match for instantaneous velocity update), separately measure L, energy, shape response, and sidebands, compare near equal and perturbed bonds at matched orbit. In the ideal model the log uniform preparation predicts linear-in-time small-signal response; weakly unequal bonds produce split finite frequencies. This concerns stability of a prepared orbit, not arithmetic, zeta, or a selected universal clock.

## Executed certificate
Local Python NumPy/SciPy /tmp/x124.py. Nine configurations (uniform, inverse-index square-root, seeded random geometry; log, two power exponents), three nonlinear Cartesian-Jacobi integrations each (27), using DOP853 at two amplitudes and RK45 at smaller amplitude. 21 strobe times per trajectory. All assertions passed. Maximum normalized small-signal discrepancy 7.975429274693006e-6, normalized sampled energy error 8.188856999898538e-12, relative L error 8.188872501208194e-12, cross-solver normalized shape discrepancy 1.9675522512142993e-8. No independent CI or laboratory validation. Strobe displacement/epsilon at turns 1,5,10,20 (smaller epsilon DOP853):
- equal log: 3.62759897,18.13799486,36.27598915,72.55196245; frequencies 1.73205 twice (numerically defective eigensystem).
- power-bond log: 3.15045706,1.08174589,2.14427149,4.07566120; frequencies 1.56166254,1.88711688.
- random-bond log: 3.64782811,17.89323376,33.67604172,51.93505368; frequencies 1.71292020,1.75097242; finite window does not resolve entire beat.
- equal s=.5 power: near zero at strobe times (alias, not zero continuous response); equal s=1.5: .49722324,.58394795,.56345474,.60230881.
- power-bond s=.5: .04242528,.21187875,.41864640,.78537948; s=1.5: .45396767,.52592745,.54255969,.51144968.
- random s=.5: .00066161,.00330814,.00661622,.01323180; s=1.5: .50033501,.58748017,.56742629,.60549412.
Numerical precision reflects finite sampled time and selected tolerances, not rigorous interval bounds. Prepared triangles and chosen perturbation, force laws, scale, seed, amplitudes and time window are investigator choices. Nonlinear behavior beyond tested time, collision/regularization, global shape instability, recurrence and real field implementation untested. No arithmetic amplitudes.
Executed replay:
~~~python
import numpy as np
from scipy.linalg import null_space, expm
from scipy.integrate import solve_ivp
J2=np.array([[0.,-1],[1,0]]); J=np.kron(np.eye(2),J2)
B=np.kron(np.array([[1,-1,0],[1,1,-2]],float)/np.array([[np.sqrt(2)],[np.sqrt(6)]]),np.eye(2))
P=[(0,1),(0,2),(1,2)]
def model(g,s):
 g=3*np.asarray(g)/sum(g);a,b,c=np.sqrt(g);x=(a*a+b*b-c*c)/(2*a);Q=np.array([[0.,0.],[a,0.],[x,np.sqrt(b*b-x*x)]]);Q-=Q.mean(0);q=B@Q.ravel();H=np.zeros((6,6));coef=[]
 for (i,j),r in zip(P,np.sqrt(g)):
  v=Q[i]-Q[j];n=v/r;k=r**(2-s);coef.append(k);h=k*r**(s-2)*(np.eye(2)+(s-2)*np.outer(n,n));ix=np.r_[2*i:2*i+2,2*j:2*j+2];H[np.ix_(ix,ix)]+=np.block([[h,-h],[-h,h]])
 H=B@H@B.T;w=np.sqrt(3.);S=null_space(np.stack([q,J@q]));Hs=S.T@H@S;Js=S.T@J@S;A=np.block([[np.zeros((2,2)),np.eye(2)],[w*w*np.eye(2)-Hs,-2*w*Js]])
 assert np.linalg.norm(H@q-(s-1)*w*w*q)<1e-12 and np.linalg.norm(H@J@q-w*w*J@q)<1e-12
 def force(q):
  Q=(B.T@q).reshape(3,2);f=np.zeros_like(Q);V=0.
  for (i,j),k in zip(P,coef):
   d=Q[i]-Q[j];r=np.linalg.norm(d);v=k*r**(s-2)*d;f[i]-=v;f[j]+=v;V+=k*(np.log(r) if s==0 else (r**s-1)/s)
  return B@f.ravel(),V
 assert np.linalg.norm(force(q)[0]+3*q)<1e-12
 return q,Hs,A,w,S,force
rng=np.random.default_rng(124);profiles={'equal':np.ones(3),'power':np.arange(1,4.)**(-.5),'random':rng.uniform(.8,1.2,3)}
maxerr=0.;maxE=0.;maxL=0.;maxref=0.
for name,g in profiles.items():
 for s in [0,.5,1.5]:
  q,H,A,w,S,force=model(g,s);e=np.linalg.eigvals(A);times=np.arange(0,21)*2*np.pi/w;initial=np.r_[0.,0.,1.,0.];pred=np.array([(expm(A*t)@initial)[:2] for t in times]);prednorm=np.linalg.norm(pred,axis=1)
  if s==0:
   d=max(abs(np.linalg.eigvalsh(H)));expected=np.sort([np.sqrt(3-d),np.sqrt(3+d)]);assert np.max(abs(np.sort(e.imag[e.imag>0])-expected))<1e-7
  if s==0 and name=='equal': assert np.max(abs(prednorm-times))<1e-9
  vals=[]
  for eps,method in [(1e-6,'DOP853'),(5e-7,'DOP853'),(5e-7,'RK45')]:
   p=w*J@q+eps*S[:,0];z=np.r_[q,p];E=.5*p@p+force(q)[1];L=(J@q)@p
   sol=solve_ivp(lambda t,z:np.r_[z[4:],force(z[:4])[0]],(0,times[-1]),z,method=method,rtol=2e-13,atol=2e-14,t_eval=times);assert sol.success
   obs=[];er=0.;le=0.
   for t,z in zip(times,sol.y.T):
    Q,p=z[:4],z[4:];rot=np.cos(w*t)*np.eye(4)-np.sin(w*t)*J;obs.append(S.T@(rot@Q-q)/eps);er=max(er,abs(.5*p@p+force(Q)[1]-E)/3);le=max(le,abs((J@Q)@p-L)/abs(L))
   obs=np.array(obs);vals.append(obs);err=np.max(np.linalg.norm(obs-pred,axis=1))/(1+max(prednorm));maxerr=max(maxerr,err);maxE=max(maxE,er);maxL=max(maxL,le);assert err<.005 and er<1e-9 and le<1e-9
  ref=np.max(np.linalg.norm(vals[1]-vals[2],axis=1))/(1+max(prednorm));maxref=max(maxref,ref);assert ref<.001
  print(name,s,'shape eigenvalues',np.linalg.eigvalsh(H),'freq',np.sort(e.imag[e.imag>0]),'predicted displacement/eps at turns 1,5,10,20',prednorm[[1,5,10,20]],'observed',np.linalg.norm(vals[1],axis=1)[[1,5,10,20]],'max pred',max(prednorm),'ref',ref)
print('max normalized prediction error, energy error, L error, solver discrepancy',maxerr,maxE,maxL,maxref)
~~~
Manager handoff: M123 variance divergence is across preparations, not temporal fluctuation. Fixed-L uniform log rotating triangle has an exact nonsemisimple imaginary shape frequency and secular tangent response; unequal prepared triangles generically split the pair (when d>0). No automatic arithmetic hierarchy. This is conventional gyroscopic mechanics; do not promote to a substantial fundamental discovery. Supports retirement of static log-shell family as a sufficient arithmetic generator. Continue distinct manager-selected mechanism, retain evidence and other lanes.