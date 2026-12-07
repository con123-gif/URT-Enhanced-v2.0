# P-G140 — Explicit core-envelope and interface transport certificate
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional bounds and finite local calculations; P1/G1 OPEN. Manager handoff; no notification-worthy fundamental discovery.

Preflight: AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (leading sections), PRIME_GEOMETRY c633efb8, BOARD a2939a99d (M140). Exact PG139 a9947926dbd876ee73ba690864b2f0545f8f2801, PG138 6525087ad7be1def21599a4e1faea3b27bc97560, PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b recovered. CI existing PASS at 31b2f9f, run 47835669709, 14:23:04Z, predates this result. Earlier conversation summaries, not full transcripts or exhaustive archive. No old files, workflows, gates or other lanes changed.

## Conditional explicit bound (not a certified actual background)
Same canonical A,B,C and K as PG131/138, x=log r, u=pi-f, v=u_x, e=exp(-2a). Fix 0<r<=R<=1, integer N>=2, 0<m<N, lambda>0. Assume |u|<=U r^N, |v|<=V r^N, |a-a_c|<=L r², |v cot(u)-N|<=Z r². PG139 proves existence of finite such constants on some left interval, but not the numerical values or radius used here. Use no additional scalar pin in the quadratic form; controls change background screening profile only. Put e0=exp(-2a_c), em=e0 exp(2 L R²), emin=e0 exp(-2 L R²), E=2 em L. Then |e-e0|<=E r² by mean value, |sin u|<=U r^N, |1-cos u|<=U² r^(2N)/2, |1-cos(2u)|<=2 U² r^(2N). Let p=R^(2N-4), q=R^(2N-2), h=R^(N-2). These powers retain the small-radius improvement rather than uniformly replacing them by one.

The following replay gives entrywise nonnegative matrices a,b,c bounding |A-A0|/r² (diagonal), |B-B0|/r², |C-C0|/r². Direct termwise triangle inequality applied to PG131 coefficients proves each entry. Let I=diag(1/emin,1/emin,1), I0=diag(1/e0,1/e0,1), Babs0=|B0|, Babs=Babs0+R² b. Inverse difference identity gives |A^-1-A0^-1|<=r² di, di=I diag(a) I0. Then |A^-1 B-A0^-1 B0|<=r² db, db=I b+di Babs0. Expanding B^T A^-1 B-B0^T A0^-1 B0 as (B-B0)^T A^-1 B+B0^T(A^-1-A0^-1) B+B0^T A0^-1(B-B0) gives lower-left bound dc=c+b^T I Babs+Babs0 di Babs+Babs0 I0 b. All inequalities entrywise. The full canonical difference is bounded by r² dk with blocks [db,di;dc,db^T]. Thus for PG139 eigenbasis W, ||W^-1(K-K0)W||_2 <= kappa r² with kappa=|| |W^-1| dk |W| ||_2. This is a computable sufficient majorant, not an optimal constant. The norm monotonicity follows by applying the nonnegative matrix to componentwise absolute vectors. PG139 graph contraction now applies when g=2 kappa R²/(2+2 nu0)<=1/4 and kappa R²<=nu0/4, nu0=min(N-m,N+m,m). At X=log R and finite cutoff x0<=X the graph error is bounded by delta=2 kappa exp(2x0)/(2+2 nu0) exp(-nu0(X-x0)).

## Propagate *graph errors*, not arbitrary canonical vector errors
Let Phi be exact canonical propagator from X to chosen interface, and split Phi W=[Fplus,Fminus]. Exact and initialized regular frames are F=Fplus+Fminus G and Fh=Fplus+Fminus Gh. Since ||G-Gh||<=delta and Fh full rank, choose thin QR Fh=Qh Rh. Every unit vector Qh z can be approximated by F Rh^-1 z in the exact subspace with error <=||Fminus|| delta / sigma_min(Fh). Equal-dimensional subspaces have equal directed gaps (principal angles); hence projector norm gap <= min(1,that bound). This avoids multiplying by condition number of the entire canonical propagator and retains the direction of the known graph error. Exact same-background propagator assumed. A validated numerical Phi would require separate enclosures of Fminus norm and smallest singular value, and a perturbation bound for the approximate Phi; this is not supplied by a solver tolerance. In particular no guarantee for actual infinite nonlinear background from an approximate finite wall solution. Dark-line error is independent and still unpaid. Use PG138 matching criterion only after both errors certified.

## Executed physical-model test
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pg140.py, exit 0 twice (second run added interface transport). N=3,m=2,lambda=.7. Native M=1, power M=1+.25/(1+r²)^.5, random positive M=exp(c exp(-r²/16)+d/(1+r²)), c,d drawn by default_rng(140).uniform(-.25,.25,2). Three nonlinear stationary BVPs, inner log cutoff -9, outer radius 48, plus 15 Riccati graph integrations and three full canonical transfer integrations in final run. All programmed assertions passed. Set U=.1,V=.3,L=.2,Z=.2,R=.02, ac approximate left trace. Sample envelope on 401 log-spaced points from -8 to log R. Native maxima (.04239706,.12719216,.03819464,.05729269), power (.03597219,.10791735,.03576875,.05365402), random (.03665293,.10995956,.03552172,.05328342). Sampled transformed matrix majorants 1.051003,1.037995,1.036746 compared to kappa 43.972887,43.972668,43.972715; contraction g about .008795 in each. Reference initialized at -8, NOT exact infinite graph. At cutoffs -5,-6,-7 respectively, native differences to reference 5.2122e-7,9.5470e-9,1.7216e-10; conditional graph bounds 3.3629e-4,1.6743e-5,8.3357e-7. Power/random give nearly identical results. At interface r=1, graph-to-projector factors 391.07976,382.00243,377.33255; multiplying by conditional delta at -7 gives .000325991,.000318423,.000314531. Observed finite-reference projector gaps 7.8103e-14,7.0110e-14,6.7403e-14 (near numerical precision, do not interpret as true errors). Max sampled Lagrangian defect at interface 2.342e-14. Nodes 7955,8527,8150. No independent replay, interval computation, actual infinite-background enclosures, fresh CI verdict or laboratory data. These chosen envelopes are verified only at finite sampled points, not proven hypotheses for the numerical values; the calculated error budget is illustrative. No arithmetic-specific spectrum. Generic material controls reproduce the mechanism. Physical observable: independently measure near-core tilt and scalar field with calibrated action and length units, enclose U,V,L,Z across core, propagate measured canonical displacement/force response to interface, and compare with exterior dark response. Sensor and material uncertainty must enter actual bounds; finite sample alone cannot certify.

## Compact reproduction
Use PG139 solve with N=3, L(inner cutoff)=9, R(outer radius)=48, no continuation; replace seed 139 with 140. Use PG131 A,B,C formula with f=pi-u, f_x=-v, but evaluate sin(f)=sin(u), cos(f)=-cos(u), cos(2f)=cos(2u) directly for precision; no extra pin for any kind. The following compact replay of the executed algorithm assumes sol from that BVP, mats(x,sol) as specified. Full loop used three kinds native,power,random. Reformatting not separately executed.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=3;m=2;lam=.7
O=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
nu=np.array([N-m,N+m,m]);D=np.diag(np.r_[nu,-nu])
J=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3),np.zeros((3,3))]])
def canon(A,B,C):
 I=np.diag(1/np.diag(A))
 return np.block([[-I@B,I],[C-B.T@I@B,B.T@I]])
def bound(ac,U,V,L,Z,R):
 e0=np.exp(-2*ac);em=e0*np.exp(2*L*R**2);emin=e0*np.exp(-2*L*R**2);E=2*em*L
 p=R**(2*N-4);q=R**(2*N-2);h=R**(N-2)
 a=np.array([E+lam*N*N*U*U*p,E,0])
 b=np.array([[2*lam*N*N*V*U*p,2*lam*N*m*V*U*p,2*em*V*h],[lam*N*m*V*U*p,em*Z+N*E,0],[0,0,0]])
 c=np.array([[(m*m+N*N)*E+2*em*N*N*U*U*q+em+lam*N*N*U*U*q+lam*N*N*V*V*p,2*N*m*E+em*N*m*U*U*q+lam*N*m*(V*U*(N+Z*R**2)+2*V*V)*p,2*em*N*N*U*h],[0,(m*m+N*N)*E+em*Z*(2*N+Z*R**2)+em+lam*V*V*q+lam*m*m*V*V*p,2*em*N*m*U*h],[0,0,2*em*(V*V+N*N*U*U)*q]])
 c=c+np.triu(c,1).T
 I=np.diag([1/emin,1/emin,1]);I0=np.diag([1/e0,1/e0,1]);di=I@np.diag(a)@I0
 B0=np.diag([0,N*e0,0]);Babs=B0+b*R**2
 db=I@b+di@B0;dc=c+b.T@I@Babs+B0@di@Babs+B0@I0@b
 dk=np.block([[db,di],[dc,db.T]])
 A0=np.diag([e0,e0,1]);B0=np.diag([0,-N*e0,0])
 C0=np.array([[e0*(m*m+N*N),-2*e0*N*m,0],[-2*e0*N*m,e0*(m*m+N*N),0],[0,0,m*m]])
 W=np.hstack([np.vstack([O,A0@O@np.diag(sign*nu)+B0@O]) for sign in (1,-1)])
 Wi=np.linalg.inv(W);assert np.linalg.norm(Wi@canon(A0,B0,C0)@W-D)<1e-12
 return np.linalg.norm(abs(Wi)@dk@abs(W),2),W
def graph(sol,W,x0,X):
 Wi=np.linalg.inv(W)
 def rhs(x,g):
  g=g.reshape(3,3);F=Wi@canon(*mats(x,sol))@W-D
  return (D[3:,3:]@g-g@D[:3,:3]+F[3:,:3]+F[3:,3:]@g-g@F[:3,:3]-g@F[:3,3:]@g).ravel()
 z=solve_ivp(rhs,(x0,X),np.zeros(9),rtol=2e-12,atol=1e-17,method='DOP853',max_step=.04)
 assert z.success;return z.y[:,-1].reshape(3,3)
def check(sol):
 ac=sol.y[2,0];R=.02;X=np.log(R);U,V,L,Z=.1,.3,.2,.2
 xs=np.linspace(-8,X,401);rr=np.exp(xs);u,v,a,b=sol.sol(xs)
 vals=np.array([np.max(abs(u)/rr**N),np.max(abs(v)/rr**N),np.max(abs(a-ac)/rr**2),np.max(abs(v/np.tan(u)-N)/rr**2)])
 assert np.all(vals<np.array([U,V,L,Z]))
 kap,W=bound(ac,U,V,L,Z,R);Wi=np.linalg.inv(W);g=2*kap/(2+2*min(nu))*R**2
 assert g<=.25 and kap*R**2<=min(nu)/4
 rat=max(np.linalg.norm(Wi@canon(*mats(x,sol))@W-D,2)/np.exp(2*x) for x in xs)
 assert rat<kap
 ref=graph(sol,W,-8,X);print(vals,kap,rat,g,np.linalg.norm(ref,2))
 for x0 in (-5.,-6.,-7.):
  gh=graph(sol,W,x0,X);obs=np.linalg.norm(gh-ref,2)
  delta=2*kap/(2+2*min(nu))*np.exp(2*x0)*np.exp(-min(nu)*(X-x0))
  assert obs<delta;print(x0,obs,delta)
 def trans(x,Y):return (canon(*mats(x,sol))@Y.reshape(6,6)).ravel()
 T=solve_ivp(trans,(X,0.),W.ravel(),rtol=1e-11,atol=1e-12,method='DOP853',max_step=.03)
 assert T.success
 Fp,Fm=np.hsplit(T.y[:,-1].reshape(6,6),2)
 gh=graph(sol,W,-7.,X);Fr=Fp+Fm@ref;Fh=Fp+Fm@gh
 Qr=np.linalg.qr(Fr)[0];Qh,Rh=np.linalg.qr(Fh)
 factor=np.linalg.norm(Fm,2)/np.linalg.svd(Fh,compute_uv=False)[-1];eps=factor*delta
 obs=np.linalg.norm(Qr@Qr.T-Qh@Qh.T,2)
 print(factor,eps,obs,np.linalg.norm(Qh.T@J@Qh,2))
 assert obs<=eps+1e-10
~~~

RESUME HERE: actual infinite background envelope and exterior error constants remain unpaid; core conditional budget is now explicit. Next obtain validated coefficient and propagator bounds or derive stronger exterior estimates without exponentially ill-conditioned transfer. Do not promote sampled numerical constants to certification. No substantial fundamental RH-as-physics discovery; no notification.
