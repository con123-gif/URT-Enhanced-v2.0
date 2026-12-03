# P-Z41 — 2026-12-03 — nonlinear spatial transfer through an exactly flat harmonic band

Manager audit requested. Scoped analytic result with executed local checks; physical identification pending. P1/G1 OPEN. No substantial fundamental discovery or user notification warranted. Preflight read root AGENTS.md 8db0201d, BOARD.md d1ba6f15 through P-M40, ZERO_EXCLUSION.md 9dcabf1b through P-Z25, previous P-Z40 commit a5c5286ba829b133b98b8071d6b4394bd0e7250c; searched own record, BOARD, SCATTERING and SPIRAL_INTERACTIONS for phonon/grating/three-wave overlap. Earlier P-Z17 compact dark motion and P-Z40 prescribed Bragg paths are distinct: this is a spatial array of exactly degenerate local harmonic oscillations, with transfer entirely nonlinear. Auxiliary records/full historical conversations not exhaustively retrieved; separate Cathedral queue, CI, protected gates and workflows not consulted or changed. Related established mechanical flat-band/compacton physics: Perchikov and Gendelman, Phys Rev E 96, 052208 (2017), https://doi.org/10.1103/PhysRevE.96.052208 . No priority claim.

## Exact mechanical model and transfer law

Odd N=9 periodic cells, two equal masses per cell, real displacements x_j,y_j. Use common mass M, displacement unit L, time unit sqrt(M/K_ref); all stiffnesses below in K_ref, energy in K_ref L². Each mass has positive grounding K0; all four pairwise springs between adjacent cells have stiffness K. Each same-leg neighbor pair additionally has positive even-power potential g_j (delta displacement)^(p+1)/(p+1), p odd >=3; same coefficient on both legs. Set g_j=2^((p-1)/2) k_j, k_j>0. No prime or zeta input, no imposed spectral amplitudes, no external forcing.

Orthogonal coordinates s=(x+y)/sqrt(2), q=(x-y)/sqrt(2). The intercell harmonic energy is K[(s_(j+1)-s_j)^2+q_j²+q_(j+1)²]. The harmonic q band is therefore exactly flat at omega0²=K0+4K regardless of k_j, while s is dispersive. The joint leg exchange and global sign reversal fixes s=0; Hamiltonian uniqueness makes s=sdot=0 an exact invariant manifold, not a stability claim for perturbations off it. Its reduced conserved energy and equations are

H= sum (qdot_j²+omega0² q_j²)/2 + sum k_j (q_(j+1)-q_j)^(p+1)/(p+1);
qddot_j=-omega0² q_j+k_j(q_(j+1)-q_j)^p-k_(j-1)(q_j-q_(j-1))^p.

Prepare q_0=A>0, other q_j=0, all velocities zero. Let d be graph distance from 0 along the unique shortest path on odd ring, and k_(d-1) the coefficient of its last edge (positive-index path notation; reverse direction analogous). Exact leading local displacement is

q_d(t)=c_d t^r_d+O(t^(r_d+2)), r_0=0, c_0=A,
r_d=p r_(d-1)+2=2(p^d-1)/(p-1),
c_d=k_(d-1)c_(d-1)^p/[r_d(r_d-1)].

Proof: solutions of the polynomial finite ODE are analytic locally and even in time by zero initial velocities. Assign distance weights r_d. In the coefficient recursion for qddot_j, the product of p Taylor series from any neighboring difference has minimal weight p r_(d-1), attained only by the inward neighbor along the shortest path. Induction on Taylor order establishes vanishing of all coefficients of q_j below r_d: at order n<r_d, the equation uses displacement coefficients only up to n-2, and nonzero product coefficients require n-2>=p min(r_j,r_neighbor)>=p r_(d-1). At n=r_d exactly one neighbor attains the lower weight, all p factors must use its leading coefficient, and the inward force has positive sign because p is odd. The linear onsite term cannot contribute at this order. Even parity gives the remainder. At the furthest cell the outward neighbor has the same distance, not smaller, so the proof still applies. Positive coefficients exclude cancellation. This produces multiplicative growth of Taylor order with distance from purely local dynamics, but the base p is material-dependent and the effect is NOT a logarithmic long-time front, frequency spectrum, prime factorization or RH law. The displacement power in A of c_d is p^d. For quartic vs sextic materials (same harmonic spectrum), distances 1,2,3 give powers (2,8,26) versus (2,12,62). A fixed displacement sensor threshold therefore cannot be interpreted as a universal propagation speed.

## Local energy-current discriminator

In the reduced storage convention e_j=.5(qdot²+omega0²q²)+half of each incident nonlinear bond energy, exact current J_red,j=-k_j(q_(j+1)-q_j)^p(qdot_(j+1)+qdot_j)/2; e'_j=J_(j-1)-J_j. For actual physical cell storage with half of all incident harmonic bond energies as well, e_full=e_red+K/2(q_(j-1)²-2q_j²+q_(j+1)²) on s=0. Direct pairwise force-work gives
J_full,j=J_red,j-K(q_(j+1)qdot_(j+1)-q_j qdot_j).
The last term is an exact time derivative of -K(q_(j+1)²-q_j²)/2, even with no nonlinear transport. Thus a nonzero measured harmonic bond current alone does not imply transfer between independently excitable flat-band coordinates. Its integral vanishes when endpoint coordinate squares return; otherwise the local storage difference must be retained. No steady or irreversible transport claim.

## Executed receipt

Local Python/NumPy, N=9, K=.15,K0=.4 (omega0=1), uniform, mean-matched power-law and seeded positive random nonlinear spring profiles. 36 RK4 short-time runs and 6 independent step refinements. Max sampled relative total-energy drift 8.881784197001252e-15; max relative fine/coarse displacement change at d=1..3 1.0498070857067887e-8. At t=.025 all leading coefficient ratios within .025 of 1. For uniform A=1 the three ratios at t=.025: p=3 (.99932337,.99873034,.99672747); p=5 (.99890766,.99604067,.98156544). At t=.1 the corresponding third-distance ratios .94910244 and .74458989, so the Taylor asymptotic is not an exact finite-time power law. 60 randomized full-coordinate local balance/invariant-manifold force checks: max local residual 9.094947017729282e-13. Additional 200 randomized full/reduced current identity comparisons: max abs residual 1.0697553953775696e-12. Four long-time fourth-order symplectic runs to t=20: noncentral fraction of quadratic reduced energy for (p,A)=(3,.5),(3,1),(5,.5),(5,1) respectively .73073408,.68193319,.23683572,.12622179; maximum energy drift 1.5824868082603416e-9. Quadratic energy fraction is not full local energy (nonlinear bond storage excluded). No asymptotic inference. All assertions passed, no CI or lab execution.

Reproduction of executed calculations (the extra 200 checks use a separate seed as in the second executed script):

~~~python
import numpy as np
from math import sqrt
N=9; K=.15; K0=.4
rng=np.random.default_rng(20261203)
def force(q,p,k):
 d=np.roll(q,-1)-q; f=k*d**p
 return -q+f-np.roll(f,1)
def energy(q,v,p,k):
 d=np.roll(q,-1)-q
 return .5*(q@q+v@v)+sum(k*d**(p+1))/(p+1)
def run(p,A,k,t,steps,sym=False):
 q=np.zeros(N);q[0]=A;v=np.zeros(N);h=t/steps
 E0=energy(q,v,p,k);err=0.
 for i in range(steps):
  if sym:
   for c in [1/(2-2**(1/3)),-2**(1/3)/(2-2**(1/3)),1/(2-2**(1/3))]:
    v+=.5*c*h*force(q,p,k);q+=c*h*v;v+=.5*c*h*force(q,p,k)
  else:
   a=force(q,p,k);b=force(q+h*v/2,p,k);c=force(q+h*(v+h*a/2)/2,p,k);d=force(q+h*(v+h*b/2),p,k)
   q=q+h*(v+2*(v+h*a/2)+2*(v+h*b/2)+(v+h*c))/6
   v=v+h*(a+2*b+2*c+d)/6
  if i%64==0 or i==steps-1:err=max(err,abs(energy(q,v,p,k)/E0-1))
 return q,v,err
def coeff(p,A,k,d):
 c=A;r=0
 for j in range(d):
  r=p*r+2;c=k[j]*c**p/(r*(r-1))
 return c,r
def full(x,v,p,k):
 f=-K0*x.copy();u=np.roll(x,-1,axis=0);w=np.roll(x,1,axis=0)
 f+=K*(u.sum(1)[:,None]+w.sum(1)[:,None]-4*x)
 d=u-x;g=2**((p-1)/2)*k[:,None]*d**p;f+=g-np.roll(g,1,axis=0)
 J=-K/2*np.sum((u[:,None,:]-x[:,:,None])*(np.roll(v,-1,axis=0)[:,None,:]+v[:,:,None]),axis=(1,2))-np.sum(g*(np.roll(v,-1,axis=0)+v)/2,axis=1)
 bdot=K*np.sum((u[:,None,:]-x[:,:,None])*(np.roll(v,-1,axis=0)[:,None,:]-v[:,:,None]),axis=(1,2))+np.sum(g*(np.roll(v,-1,axis=0)-v),axis=1)
 edot=np.sum(v*(f+K0*x),axis=1)+.5*(bdot+np.roll(bdot,1))
 return f,J,edot
mx=0
for p in [3,5]:
 for _ in range(30):
  x=rng.normal(size=(N,2));v=rng.normal(size=(N,2));k=rng.uniform(.2,1.8,N)
  f,J,edot=full(x,v,p,k);mx=max(mx,np.max(abs(edot-(np.roll(J,1)-J))))
  q=rng.normal(size=N);xx=np.stack([q,-q],axis=1)/sqrt(2);ff,*_=full(xx,np.zeros_like(xx),p,k)
  assert np.max(abs(ff[:,0]*sqrt(2)-force(q,p,k)))<1e-11 and np.max(abs(ff.sum(1)))<1e-11
print('local balance',mx);assert mx<1e-10
maxerr=0;maxref=0;count=0
for p in [3,5]:
 profiles=[np.ones(N),np.arange(1,N+1)**(-.5),rng.uniform(.5,1.5,N)]
 for j,k in enumerate(profiles):
  k=k/k.mean()
  for A in [.5,1.]:
   for t in [.1,.05,.025]:
    q,v,e=run(p,A,k,t,1024);count+=1;maxerr=max(maxerr,e)
    ratios=[q[d]/(coeff(p,A,k,d)[0]*t**coeff(p,A,k,d)[1]) for d in [1,2,3]]
    print(p,j,A,t,ratios)
    if t==.025:assert np.max(abs(np.array(ratios)-1))<.08
    if t==.05 and A==1:
     qq,vv,ee=run(p,A,k,t,2048);count+=1;maxerr=max(maxerr,ee)
     r=max(abs(qq[1:4]/q[1:4]-1));maxref=max(maxref,r);assert r<.001
print('runs',count,'energy relative',maxerr,'ref max',maxref)
for p in [3,5]:
 for A in [.5,1.]:
  q,v,e=run(p,A,np.ones(N),20,4096,True)
  print('long',p,A,sum(q[1:]**2+v[1:]**2)/sum(q*q+v*v),e);assert e<1e-5
rng=np.random.default_rng(41);mx=0
for p in (3,5):
 for _ in range(100):
  q,v=rng.normal(size=(2,9));k=rng.uniform(.2,1.8,9)
  x=np.stack([q,-q],1)/sqrt(2);w=np.stack([v,-v],1)/sqrt(2)
  _,J,_=full(x,w,p,k)
  Jr=-k*(np.roll(q,-1)-q)**p*(v+np.roll(v,-1))/2
  mx=max(mx,np.max(abs(J-Jr+K*(np.roll(q*v,-1)-q*v))))
print('current identity',mx);assert mx<1e-10
~~~

## Physical test and limits

Use a symmetric paired-mass periodic mechanical array; independently calibrate masses, linear spring constants, nonlinear differential force law, and amplitude. Release one antisymmetric cell from rest, measure differential displacements at successively distant cells and signed work on each bond. Compare materials with the same measured harmonic band and different nonlinear force order, and repeat at lower amplitude/time. Correct the harmonic reactive current by endpoint storage. The third-distance sextic signal is extremely small in the asymptotic regime; finite sensor noise, parasitic linear leg asymmetry and other lower-order nonlinearities can dominate. No claim of physically achievable ideal pure sextic springs without engineering verification. Exact invariant subspace requires leg symmetry, not generic preparation or robustness. No independently emerging prime statistics, critical energy threshold, or zeta modes. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic identities and reported finite checks; independent audit outstanding. No fundamental discovery or general falsification.

RESUME HERE: P-Z40 fixed Bragg paths and P-Z41 native flat-band nonlinear paths both give material/geometry-dependent exchange, not universal arithmetic selection. Retire further parameter sweeps of these families. Manager should consider testing a genuinely different local composition mechanism (e.g., scattering of finite wave packets with independently conserved action labels) after overlap check. No old files, gates, protected workflows or schedules changed.
