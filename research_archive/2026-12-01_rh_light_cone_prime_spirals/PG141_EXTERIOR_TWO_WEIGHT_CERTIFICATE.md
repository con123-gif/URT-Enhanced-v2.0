# P-G141 — Explicit two-weight exterior dark-mode cutoff budget
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional analytic estimates and local finite computations. P1/G1 OPEN. Manager handoff; no notification-worthy fundamental discovery.

Preflight: root AGENTS, leading state/log/protocol/continuity, PRIME_GEOMETRY tail, BOARD (M141, blob 4886325004fdb5a361d7d313b2dc2ad3ac8dbf60), exact PG140 b6b8e8348a49654a75cc9e7e38ec0009a54eb1cb, PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b, PG138 6525087ad7be1def21599a4e1faea3b27bc97560 and PG137 91412a69701534502d83469309b6241726561785 read. Existing CI PASS 5facf75, 2026-12-07 15:01:53Z run 47843061854 predates this work. Full original historical transcripts and exhaustive archive not recovered. User-directed separate lane; no protected or other specialist file edits.

## Explicit conditional theorem
Use PG131 normalized displacement y=sqrt(r) O^T u, N=3,m=2, a=m-1/2, vacuum tangent orders N+m,N-m. Let t denote tangent pair, h scalar, E_t=(y_t,y_t'), E_h=(y_h,r y_h'), with Euclidean norms. Suppose the exact infinite background gives source S in y''=vacuum*y+S and pointwise inequalities
|S_t|<=A r^-2 |E_t| + B r^-4 |E_h|;
|S_h|<=C r^-4 |E_t| + D r^-s |E_h|, s=8 native, 4 pinned.
Here A,B,C,D nonnegative numerical majorants, NOT original canonical matrices. The hypotheses are compatible with PG131/137 decay (scalar derivative in E_h is scaled by r). Do not infer numerical values from asymptotic big-O.

For each tangent vacuum channel use backward homogeneous propagator for (y,y') on [r,t]. Generator equals free skew rotation plus a matrix of operator norm (nu²-1/4)/r²; Duhamel in rotating frame and Gronwall bound its Euclidean norm by k=exp(max(nu²-1/4)/R), r>=R. This applies to both channels simultaneously and bounds the kernel from source to the pair, without any unknown Bessel constant. Scalar vacuum kernel is [r^-a t^(a+1)-r^(a+1)t^-a]/(2m), t>=r, with pair norm |(K,r K_r)| <= j r^-a t^(a+1), j=sqrt(1+(2m)^-2), by triangle inequality and 2a+1=2m. Seed y_h=r^-a has pair weighted norm H0=sqrt(1+a²).

Use two componentwise weighted sup norms. Strong: U_t=sup r^(a+3)|E_t|, U_h=sup r^a |E_h|. Weak: both powers r^a. Integrating the four source powers explicitly gives the nonnegative matrix bounds on the linear backward Volterra operators:
Gstrong=[[k A/((a+4)R), k B/(a+3)],
         [j C/(5 R^5), j D/((s-2)R^(s-2))]].
Gweak=[[k A/((a+1)R), k B/((a+3)R^3)],
       [j C/(2R²), j D/((s-2)R^(s-2))]].
In particular the strong scalar-to-tangent entry need not be small; a scalar maximum-norm contraction could miss this result. If spectral radii of both matrices <1, then either matrix defines a contraction in the weighted component norm obtained from positive vector w=(I-G)^-1 (1,1)^T, since G w=w-1. This proves existence and uniqueness within each class, and the strong solution equals the weak solution since strong embeds in weak for R>=1. Component bound U<=(I-Gstrong)^-1 (0,H0)^T. Positivity follows by the Neumann series. Same bounds apply to cutoffs with perturbation suppressed beyond L>=R.

Cutoff error: subtract full and truncated equations, place truncated operator on the error and full solution in the discarded tail. For r<=L integrate t>=L and use r^a<=L^a in tangent rows; for r>=L integrate t>=r. Scalar weighted kernel cancels r^-a. Thus weak error vector bounded by
(I-Gweak)^-1 [ k (A U_t/((a+4)L^4)+B U_h/((a+3)L^3)),
              j (C U_t/(5L^5)+D U_h/((s-2)L^(s-2))) ]^T.
This yields explicit native O(L^-3) and pinned O(L^-2) bounds without uncomputed Green constants; also applies to a pair of finite cutoffs on the same background when the envelopes hold up to the larger cutoff. It does not validate the background, or floating point integrations. At any fixed R the physical canonical trace (u,p) is a bounded linear map of (y,y',r h'), because u=r^-1/2 O y and p=A_can r^-1/2 O(r y'-y/2)+B_can u. If the resulting unnormalized vector error is <=e, the Euclidean normalized line vector error is <=2e/||d_approx||, provided both vectors nonzero (triangle inequality after normalizing). This can feed PG138's matching criterion after certified propagation and core/background errors are added. No assertion that the actual infinite background obeys the sample constants below.

## Executed model experiment
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pg141.py exit 0. Three nonlinear stationary BVPs, N=3,m=2,lambda=.7, log inner -7, outer 128. Native constant screening, power M=1+.25/sqrt(1+r²), randomized M=exp(c exp(-r²/16)+d/(1+r²)), seed 141 uniform[-.25,.25]. For the latter two also add PG131 positive scalar pins .12*r²*(1+r²/4)^-2 (random multiplier exp(c sin x+d cos 2x)). These are deliberately selected independent controls; no primes, zeta or fitted physical targets. Sample normalized coefficient blocks on 401 log-spaced radii [36,128]; choose 20% padded rounded envelopes. This is NOT interval certification, not evidence for beyond-wall behavior. Complex-step derivatives taken along stationary ODE, not differentiated interpolants. Numerical cancellation is possible in small coefficient differences.

Rows kind, nodes, maxima A B C D:
native 6840 (.000136531381,34.9553045,608.862276,366123.520)
power 7537 (.000165766716,38.5289835,671.109709,2.17303178)
random 7504 (.000187189357,40.9300158,712.931621,2.42294753).
Chosen envelopes native (.1,42,730.7,439348.3), power (.1,46.3,805.4,2.7), random (.1,49.2,855.6,3). At R36 strong spectral radii .007337,.008535,.009063; weak .011929,.013507,.014304. Calculated strong solution bound (t,h) respectively (33.4987,1.80292),(36.9671,1.80482),(39.2875,1.80504).

15 backward normalized ODE trajectories: L=48,64,96,128 with tol 2e-11, plus reference L128 tol 2e-12, per background. At L64, weighted tangent/scalar observed differences to finite L128 reference, followed by conditional cutoff budgets:
native (6.65578e-7,4.20339e-7), (1.28031e-4,4.38850e-5)
power (7.32310e-7,8.26943e-5), (1.41560e-4,6.64930e-4)
random (7.78311e-7,6.12824e-5), (1.50480e-4,7.39910e-4).
At L96 max observed tangent 4.92e-8, scalar 2.08e-5; max conditional budget tangent 4.47e-5, scalar 3.20e-4. Maximum tighter tolerance change in weighted trace 2.02e-15 (not true error). All programmed assertions passed for finite comparisons. Strong/weak envelope hypotheses still unverified over continuum and infinity, no core-to-R36 validated propagation, no independent replay or laboratory data. Finite stationary solutions have asymptotically informed Robin conditions. No autonomous arithmetic spectrum or RH physical law.

## Reproduction
Compact replay of final executed algorithm; exact PG131 mats coefficients, replacing global sol with input state, use complex-compatible numpy arrays (dtype=np.result_type(x,Y)), and for controls use seed 141 coefficients for both background and pin. PG137 stationary solve with N=3,m=2,lambda=.7, L=7,R=128, 1200 initial grid points, tol=1e-9, max_nodes=40000; random and power profiles as above. Let fun(x,Y,kind) be the PG137 stationary right-hand side (no clipping of exponential), mats(x,Y,kind) PG131 canonical coefficients with corresponding pin. The executed algorithm below uses these exact operations; compact wrapper not separately replayed.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=3;m=2;a=m-.5
O=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
nu=np.array([N+m,N-m,m])
def vacuum(r):return np.diag((nu**2-.25)/r**2-np.array([1,1,0]))
def coeff(r,sol,kind):
 x=np.log(r);Y=sol.sol(x);A,B,C=mats(x,Y,kind);h=1e-25
 Ah,Bh,_=mats(x+1j*h,Y+1j*h*fun(x,Y,kind),kind)
 Ax=Ah.imag/h;Bx=Bh.imag/h;I=np.diag(1/np.diag(A))
 E=I@(B.T-B-Ax);D=I@(C-Bx)
 return O.T@E@O/r,O.T@(D-E/2-np.eye(3)/4)@O/r**2-vacuum(r)
def envelopes(r,sol,kind):
 P,L=coeff(r,sol,kind);s=8 if kind=='native' else 4
 return np.array([np.linalg.norm(np.hstack([L[:2,:2],P[:2,:2]]),2)*r**2,
 np.linalg.norm(np.hstack([L[:2,2:],P[:2,2:]/r]),2)*r**4,
 np.linalg.norm(np.hstack([L[2:,:2],P[2:,:2]]),2)*r**4,
 np.linalg.norm(np.hstack([L[2:,2:],P[2:,2:]/r]),2)*r**s])
def bound(R,C,s,strong):
 k=np.exp((max(nu[:2])**2-.25)/R);j=np.hypot(1/(2*m),1.)
 A,B,Cc,D=C
 if strong:return np.array([[k*A/(a+4)/R,k*B/(a+3)],[j*Cc/5/R**5,j*D/(s-2)/R**(s-2)]])
 return np.array([[k*A/(a+1)/R,k*B/(a+3)/R**3],[j*Cc/2/R**2,j*D/(s-2)/R**(s-2)]])
def err(R,L,C,s):
 gs=bound(R,C,s,True);gw=bound(R,C,s,False)
 assert max(abs(np.linalg.eigvals(gs)))<1 and max(abs(np.linalg.eigvals(gw)))<1
 U=np.linalg.solve(np.eye(2)-gs,[0,np.hypot(1,a)])
 k=np.exp((max(nu[:2])**2-.25)/R);j=np.hypot(1/(2*m),1.);A,B,Cc,D=C
 tail=np.array([k*(A*U[0]/(a+4)/L**4+B*U[1]/(a+3)/L**3),j*(Cc*U[0]/5/L**5+D*U[1]/(s-2)/L**(s-2))])
 return U,np.linalg.solve(np.eye(2)-gw,tail)
def dark(sol,kind,L,R,tol):
 def rhs(r,Y):
  y,yp=Y[:3],Y[3:];P,S=coeff(r,sol,kind)
  return np.r_[yp,P@yp+(S+vacuum(r))@y]
 y=np.array([0.,0.,L**(-a)]);yp=-a/L*y
 z=solve_ivp(rhs,(L,R),np.r_[y,yp],rtol=tol,atol=tol*1e-5,method='DOP853',max_step=.4)
 assert z.success
 y,yp=z.y[:3,-1],z.y[3:,-1]
 return R**a*np.r_[y,yp[:2],R*yp[2]]
for kind in ['native','power','random']:
 sol=solve(kind);s=8 if kind=='native' else 4;R=36.
 maxima=np.max([envelopes(r,sol,kind) for r in np.geomspace(R,128,401)],axis=0)
 C=np.maximum(1e-6,np.ceil(maxima*1.2*10)/10)
 ref=dark(sol,kind,128,R,2e-11)
 for L in (48.,64.,96.):
  dif=dark(sol,kind,L,R,2e-11)-ref
  obs=np.array([np.linalg.norm(dif[[0,1,3,4]]),np.linalg.norm(dif[[2,5]])])
  U,bd=err(R,L,C,s);print(kind,L,obs,bd);assert np.all(obs<=bd+1e-9)
 fine=dark(sol,kind,128,R,2e-12)
 assert np.linalg.norm(fine-ref)<1e-7
~~~
Derivation of normalized coefficients: u_xx=D u+E u_x, D=A_can^-1(C_can-B_can,x), E=A_can^-1(B_can^T-B_can-A_can,x). Under u=r^-1/2 O y, u_xx=r^-1/2 O(r² y''+y/4), giving the P,L formula above; no finite differences for x derivatives in this run.

RESUME HERE: explicit conditional core (PG140) and exterior (PG141) bounds now exist; obtain analytical envelopes for actual infinite background and certified transfer, not more radius sweeps. For a physical measurement independently calibrate winding, scalar gap, displacement and traction, then compare aperture dependence at fixed common interface. Generic controls reproduce the mechanism, so no RH-specific physical inference. Previous research, protected workflows and schedules unchanged. No user notification.
