# PS51 — 2026-12-04: continuum angular-momentum barrier with higher-mode transfer

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional conservation bound and finite variational model; P1/G1 OPEN. Manager independent audit requested. No arithmetic-specific discovery, no user notification.

Preflight: read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through M57, SCATTERING.md tail (PS7), PS50 at branch and prior reported commit 9230627cd45299ebfb1116e2829ce4440ded2fd5. PS48 finite doublet barrier, PS49 static continuum traction and PS50 one-coordinate mapped membrane are prior evidence, not new claims. Full historical conversation, old Cathedral queues and CI state not exhaustively recovered; no claim of literature novelty. M57 retains moving-geometry torque/work separatrix lane. All other records, gates, workflows, and schedules unchanged. PS50's missing refined m=4 single-coordinate runs not repeated; instead a new two-coordinate model includes m,3m,5m angular orders for every m. Earlier launch attempts failed tool argument validation/unsupported streaming before code execution; final nonstreaming local run completed.

## Exact conditional continuum exclusion, independent of modal truncation

Take a scalar Dirichlet wave in a planar cavity with moving boundary R(theta)=R0[1+q1 cos(r theta)+q2 sin(r theta)], r a positive integer, q dimensionless, rho=|q|<1, shape kinetic energy I |qdot|²/2 and potential I Omega² |q|²/2. Here I is an ideal constant shape inertia, not derived from an actual shell material. Below use units R0=c=1, energy unit E0, time R0/c, angular momentum E0 R0/c, shape inertia E0 R0²/c². Smooth invertible maps and sufficiently regular solutions assumed; no free-boundary well-posedness claim. The wave action is integral (u_t²-|grad u|²)/2 over the physical cavity; u_t at fixed physical position. Under active rotation by alpha, q rotates by r alpha and u(x) transforms as u(R_{-alpha}x). Consequently Noether gives exactly

J = Jw + Jm,
Jw = - integral u_t partial_theta u dA,
Jm = I r (q1 qdot2 - q2 qdot1).

Energy E = Ew + Em + U conserved by autonomous action, Ew=integral (u_t²+|grad u|²)/2, Em=I|qdot|²/2, U=I Omega² rho²/2. The physical angular momentum expression includes cancellation of map velocity in the combined rotation generator; a static projection of u_t is not sufficient.

Pointwise |partial_theta u| <= physical radius times |grad u|. Cauchy/2ab<=a²+b² yields |Jw| <= (1+rho) Ew. Restoring dimensions, |Jw| <= R0(1+rho) Ew/c. Also |Jm| <= r rho sqrt(2I Em). Thus at rho=0, Jm=0 and |J|<=E in dimensionless units. If |J|>E, exact rotationally invariant conservative continuum motion cannot reach the round shape, even when arbitrarily high radial/angular modes carry angular momentum. This is a conditional obstruction, independent of a two-mode approximation. In physical units the threshold is |J|>R0 E/c. It is a sufficient exclusion, not a sufficient crossing condition below threshold.

Sharper pointwise radius bound: A=E-U(rho), C=1+rho, B=r rho sqrt(2I), and A>=0 is necessary. Maximize C(A-e)+B sqrt(e) over 0<=e<=A (all possible allocations of kinetic shape energy). Set z=min(B/(2C),sqrt(A)). Then

|J| <= F(rho)=C(A-z²)+B z.

If |J|>E, continuity of F gives an excluded neighborhood of 0; first positive root F(rho)=|J| is a lower bound on accessible radii. Do not assume monotonicity globally. In cases below the reported root bracket [0,.04] is in the increasing portion: before saturation z=B/(2C), F=C A+B²/(4C), derivative A-C I Omega² rho + derivative of B²/(4C), positive on [0,.04] for these parameters (A>=.0038, last derivative >=0, or explicitly combine the rho terms since r>=4); in saturated portion F=B sqrt(A), derivative proportional to E-I Omega² rho²>0 for rho<=.04, E~.0056. The bound does not guarantee it is reached.

Sharpness of wave coefficient at round shape: traveling disk mode u=A0 J_m(j_{m,1} R) cos(m theta-omega t), omega=j_{m,1}, has Jw/Ew=m/j_{m,1}. This follows from equal kinetic/potential energies and partial_theta u=-(m/omega)u_t. Ratio approaches 1 as m grows. A direct proof uses the radial Rayleigh quotient: lambda>=m², and a smooth radial trial supported in [1-delta,1], vanishing at endpoints, has radial derivative quotient O(delta^-2) and angular quotient <=m²/(1-delta)². Take delta=m^(-2/3) to obtain lambda/m²->1. Thus the round-shape coefficient 1 cannot be universally lowered to the low-doublet m/omega. This does NOT imply efficient transfer to high m in finite time. Executed SciPy Bessel roots for m=2,3,4,12,40,100,300,1000: ratios .389436739,.470207504,.527124340,.718638183,.857478324,.918812227,.959762404,.981680968. This directly identifies the finite-doublet versus continuum distinction.

## Native moving-membrane Galerkin calculation

For reference polar coordinates (s,theta), map physical radius R=s+f(s)(q1 cos(r theta)+q2 sin(r theta)), f(1)=1. Define h_j=partial_qj R, A=partial_s R, B=R/s, S=partial_theta R/s. Physical gradients in orthonormal polar frame are X=Dr/A, Y=(Dt-S X)/B with Dr,Dt reference radial and angular/r derivatives of basis row Phi. Physical velocity u_t=Phi v-(h dot w)X a, w=qdot, v=adot. Jacobian AB. Kinetic metric G is Gram of rows [Phi,-h X a] with weight dmu=AB dA_ref, plus mechanical I on bottom block; positive definite. Canonical p=G(v,w), Hamiltonian H=p^T G^-1 p/2+wave gradient energy+U. Rotation generator on each real cos/sin pair is m[-a_s,a_c], and on q is r[-q2,q1]. Canonical J=p dot generator equals the physical J above, verified numerically. Exact continuum integration of any rotation-closed Galerkin subspace preserves J. Finite trapezoid angular quadrature breaks continuous rotation infinitesimally through aliasing of rational mapped integrands; conservation measured, not asserted exact for the quadrature.

Hamilton equations evaluated via Legendre transform: (adot,qdot)=G^-1 p; pdot=partial L/partial(a,q) at fixed velocities. For ux=Xa, uy=Ya, ut=Phi v-(h dot w)ux, p_a_dot=-integral [X^T((h dot w)ut+ux)+Y^T uy] dmu. For q derivatives, ux_j=-ux A_j/A, uy_j=(-S_j ux-S ux_j-uy B_j)/B, ut_j=-(h dot w)ux_j. Then p_qj_dot=integral [.5(ut²-ux²-uy²)(A_j/A+B_j/B)+ut ut_j-ux ux_j-uy uy_j] dmu - I Omega² qj. This is a reciprocal moving-boundary model, not a prescribed time-dependent stiffness. No zeta or prime frequencies in dynamics.

## Executed receipt (local NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

24 integrations completed, all per-case assertions and final PASS actually observed. m=2,3,4, r=2m; I=1, Omega=1.5, initial q=(.04,0), either w=(0,.06) tangential or (-.06,0) radial, initial wave strain energy .002. Modal velocities chosen to make retained canonical wave momentum zero (not zero pointwise physical u_t). Total E approximately .0056003, same up to small wave kinetic residual; radial and tangential starts are not exactly matched continuum fields. Four modes coarse (m,3m each cos/sin, one radial); twelve refined (m,3m,5m, two radial); time 0..2.4. Base f=s^(r+1), power f=s^(r+3), random f=s^(r+1)(1+b1(1-s²)+b2(1-s²)²), seed 512026. These are interior-coordinate controls of SAME physical shape, not independent randomized physical geometry; physical controls are launch angular momentum and prime/composite mode orders. No fitted targets.

All nine coarse tangential cases: bound floor .0240961-.0241383, sampled min radius .039331-.039408; radial sampled minima .000312-.000336, no positive radius exclusion. Refined base results (m, launch, J, floor, min sampled radius, wave J peak-to-peak):
2 tangential .0096020112 .0240959203 .0394162840 .0001756342
2 radial 8.62622e-8 0 .0003371404 .0002673128
3 tangential .0144024310 .0241375239 .0394072148 .0002638991
3 radial 1.46264e-7 0 .0003258086 .0003990847
4 tangential .0192027214 .0241369077 .0393957576 .0003461821
4 radial 2.09856e-7 0 .0003173216 .0005313225.
Across all 24: max relative energy drift 2.58929156e-9; max absolute J drift 1.94868833e-9; max physical/canonical J discrepancy 1.38777878e-17. All sampled wave and combined bounds satisfied. Refined J drifts <=4.181e-14. No exact radial crossing inferred from sampled minimum. The conservation bound, rather than these finite trajectories, provides the all-time conditional exclusion. Physical angular momentum was exchanged in all cases; no measurement of radiation or attribution of exchange to particular high modes. No full continuum convergence or external validation.

Laboratory discriminator: calibrate wave speed, R0 and effective shape inertia/stiffness, measure total wave+mechanical E and J, vary initial shape launch direction at fixed total E, and observe minimum deformation amplitude and angular momentum in all accessible field modes. Above |J|c/(R0 E)=1, a round shape would falsify the closed rotationally invariant positive scalar-wave model (or reveal external torque/unaccounted energy). Below threshold no prohibition predicted. Composite m=4 follows same law as 2 and 3. This is generic continuum conservation, not evidence of RH physics.

## Reproduction code (executed)

~~~python
import numpy as np
from scipy.special import jn_zeros,jv,jvp
from scipy.linalg import solve
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

def bound(rho,E,I,Omega,order):
 A=E-.5*I*Omega**2*rho**2
 if A<0:return -np.inf
 C=1+rho; B=order*rho*np.sqrt(2*I); z=min(B/(2*C),np.sqrt(A))
 return C*(A-z*z)+B*z

def run(m,profile,launch,N,nmax,tol):
 order=2*m; I=1.; Om=1.5
 x,wr=leggauss(16 if N==1 else 24);r=(x+1)/2;nt=96 if N==1 else 144;theta=2*np.pi*np.arange(nt)/nt
 R,T=np.meshgrid(r,theta,indexing='ij');R=R.ravel();T=T.ravel();W=np.repeat(wr*r/2,nt)*2*np.pi/nt
 U=[];Dr=[];Dt=[];freq=[]
 for ell in range(m,nmax*m+1,2*m):
  for z in jn_zeros(ell,N):
   norm=np.sqrt(np.pi/2)*abs(jv(ell+1,z))
   for j in range(2):
    C=np.cos(ell*T) if j==0 else np.sin(ell*T); S=-ell*np.sin(ell*T) if j==0 else ell*np.cos(ell*T)
    U.append(jv(ell,z*R)*C/norm);Dr.append(z*jvp(ell,z*R)*C/norm);Dt.append(jv(ell,z*R)*S/(R*norm));freq.append(ell)
 U,Dr,Dt=np.array(U).T,np.array(Dr).T,np.array(Dt).T;n=len(freq);freq=np.array(freq)
 k=order+1;b=np.array([1.])
 if profile=='power':k+=2
 if profile=='random':b=np.r_[1.,np.random.default_rng(512026).uniform(-.2,.2,2)]
 F=sum(bj*(1-R**2)**j for j,bj in enumerate(b));f=R**k*F;fp=k*R**(k-1)*F-2*R**(k+1)*sum(j*bj*(1-R**2)**(j-1) for j,bj in enumerate(b) if j)
 ct=np.cos(order*T);st=np.sin(order*T);H=np.stack([f*ct,f*st],axis=1);A1=np.stack([fp*ct,fp*st],axis=1);B1=H/R[:,None];S1=order*np.stack([-f*st,f*ct],axis=1)/R[:,None]
 def rot(a):return (a.reshape(-1,2)[:,::-1]*np.array([-1.,1.])).ravel()*freq
 def geom(q,a):
  A=1+A1@q;B=1+B1@q;S=S1@q;wt=W*A*B;assert min(A)>0 and min(B)>0
  X=Dr/A[:,None];Y=(Dt-S[:,None]*X)/B[:,None];ux=X@a;uy=Y@a;L=np.column_stack([U,-H*ux[:,None]]);G=L.T@(wt[:,None]*L);G[-2:,-2:]+=I*np.eye(2)
  return A,B,S,wt,X,Y,ux,uy,L,G
 def parts(y):
  a=y[:n];q=y[n:n+2];p=y[n+2:];A,B,S,wt,X,Y,ux,uy,L,G=geom(q,a);vel=solve(G,p,assume_a='pos');v=vel[:n];w=vel[-2:];ut=L@vel
  return a,q,p,A,B,S,wt,X,Y,ux,uy,L,G,v,w,ut
 def rhs(t,y):
  a,q,p,A,B,S,wt,X,Y,ux,uy,L,G,v,w,ut=parts(y);hw=H@w
  pa=-X.T@(wt*(hw*ut+ux))-Y.T@(wt*uy);uxj=-ux[:,None]*A1/A[:,None];uyj=(-S1*ux[:,None]-S[:,None]*uxj-uy[:,None]*B1)/B[:,None];utj=-hw[:,None]*uxj
  pq=(wt*(ut**2-ux**2-uy**2)/2)@(A1/A[:,None]+B1/B[:,None])+wt@(ut[:,None]*utj-ux[:,None]*uxj-uy[:,None]*uyj)-I*Om**2*q
  return np.r_[v,w,pa,pq]
 def obs(y):
  a,q,p,A,B,S,wt,X,Y,ux,uy,L,G,v,w,ut=parts(y);Ew=.5*np.dot(wt,ut**2+ux**2+uy**2);Em=.5*I*(w@w+Om**2*(q@q));E=Ew+Em
  Jw=-np.dot(wt,ut*R*B*uy);Jm=I*order*(q[0]*w[1]-q[1]*w[0]);J=Jw+Jm;Jcan=p[:n]@rot(a)+order*(-p[n]*q[1]+p[n+1]*q[0]);rho=np.linalg.norm(q)
  return np.array([E,J,Jcan,rho,Ew,Jw,Jm,abs(Jw)-(1+rho)*Ew,bound(rho,E,I,Om,order)-abs(J)])
 q=np.array([.04,0.]);w=np.array([0.,.06]) if launch=='tangential' else np.array([-.06,0.]);a=np.zeros(n);a[:2]=[.8,.6];_,_,_,wt,_,_,ux,uy,_,_=geom(q,a);a*=np.sqrt(.004/np.dot(wt,ux**2+uy**2));G=geom(q,a)[-1];v=solve(G[:n,:n],-G[:n,n:]@w,assume_a='pos');y0=np.r_[a,q,G@np.r_[v,w]];E,J=obs(y0)[:2]
 sol=solve_ivp(rhs,(0,2.4),y0,method='DOP853',rtol=tol,atol=tol*.01,max_step=.06,dense_output=True);assert sol.success
 O=np.array([obs(y) for y in sol.sol(np.linspace(0,2.4,241)).T]);ed=np.max(abs(O[:,0]/E-1));jd=np.max(abs(O[:,1]-J));jc=np.max(abs(O[:,1]-O[:,2]));ex=np.max(O[:,7]);sl=np.min(O[:,8]);floor=brentq(lambda rr:bound(rr,E,I,Om,order)-abs(J),0,.04) if abs(J)>E else 0.
 assert ed<1e-6 and jd<1e-7 and jc<1e-10 and ex<1e-10 and sl>-1e-9 and O[:,3].min()>=floor-1e-8
 print(m,profile,launch,N,nmax,'E/J',E,J,'floor/min',floor,O[:,3].min(),'Edrift/Jdrift/Jcheck',ed,jd,jc,'Jw excursion',np.ptp(O[:,5]),'min bound slack',sl,flush=True)
 return O
if __name__=='__main__':
 for m in [2,3,4]:
  for profile in ['base','power','random']:
   for launch in ['tangential','radial']:run(m,profile,launch,1,3,3e-8)
 for m in [2,3,4]:
  for launch in ['tangential','radial']:run(m,'base',launch,2,5,3e-10)
 print('PASS')
~~~

RESUME HERE: manager audit the rotation generator/physical momentum equality, universal bound and its sharpness. A stronger low-mode barrier is not universally valid; any improved dynamical restriction needs a quantitative high-mode transfer bound. Next: consider a shape with two independent harmonic representations (different r), retaining global rotation, and ask if cross-order transfer changes the approach to the universal floor; measure energy and angular momentum per shape and higher wave mode, include independent physical randomized controls rather than coordinate maps alone. No physical RH mechanism claimed; no routine notification.