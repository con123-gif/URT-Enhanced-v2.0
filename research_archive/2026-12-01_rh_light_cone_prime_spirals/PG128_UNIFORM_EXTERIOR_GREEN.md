# P-G128 — Uniform angular exterior Green contraction through the massive gap

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional exterior theorem and finite discrete certificate. P1/G1 OPEN. Manager handoff; no notification-worthy fundamental discovery.

Preflight: AGENTS.md (live), RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfc leading sections; BOARD 84860041 tail M128. Exact prior PG127 commit b47a9825612390e1610630a389c86fc3141e6cf6 and PG126 d671295285df8b6fef0548ee690c17c4624b1086 retrieved including native action and executed receipts. CI 47732895571 at cd8d7ed predates this work. Full historical conversations and exhaustive archive not recovered. User's independent physics mission overrides old queue; no edits to gates, board, workflows, schedules or other lanes.

## Conditional exterior theorem (not an interior matching theorem)

Use the PG126 actual angular Q and M, x=log r with r dimensionless in screening-length units. N>=2 and 1<=m<=N, omega=sqrt(1+q²), 0<=q<=q0 fixed. Tangent vacuum orders N+m, |N-m|; scalar order m. Assume an infinite decaying background satisfying f,v,v_x=O(r^-N), a,b=O(r^(-2N-2)), with v=f_x, b=a_x, and v cot(f) and its x derivative bounded wherever the angular frame is used. The last is an explicit extra assumption (e.g. follows from suitable differentiable nonzero leading power asymptotics); not certified on the whole infinite background. Use native action (no pin), or scalar pin of order r^-s with s>2 for the exterior envelope. No assumed scattering envelope.

Write u=(g,j,h), Q-omega² M=u_x^T A u_x+2u_x^T B u+u^T(C-omega² r² W)u. Set y=sqrt(r)u, then the r-integrand is y'^T A y'+2y'^T D y+y^T E y, D=(B-A/2)/r, E=(C-(B+B^T)/2+A/4)/r²-omega² W. Prime here denotes r derivative. Euler equation:
A y''=(D^T-D-A')y'+(E-D')y.
Use the constant orthogonal O from PG126 to diagonalize the vacuum tangent angular matrix. Vacuum equations are y_i''+(k_i²-(nu_i²-1/4)/r²)y_i=0, k=(omega,omega,q), nu=(N+m,|N-m|,m). Subtract them after division by A. The residual is P(r)y'+L(r)y in the rotated basis.

From the native Q: A_tangent-I and W_tangent-I are O(r^(-2N-2)), A' is O(r^(-2N-3)); scalar blocks exactly 1. B diagonal bounded with derivative O(r^-1); its antisymmetric part is O(r^-N) (tangent-to-scalar term proportional to v, other cross derivative terms quartic and smaller). C minus the explicit r² scalar mass is bounded. Thus both tangent rows of the residual obey |source|<=C r^-2 (|y|+|y'|). This allows bounded but nonconstant v cot(f), because the diagonal B cancels out of D^T-D and its derivative is O(r^-2). In the scalar row PG127's exact F gives y_h''+(q²-(m²-1/4)/r²)y_h=-F/r^(3/2). Since g_x=sqrt(r)(y_g'-y_g/(2r)), that row is bounded by C r^(-N-1)(|y|+|y'|) plus C r^-s |y_h| if pinned. No use of arithmetic amplitudes.

For each vacuum channel let J(r)=sqrt(r) J_nu(k r), H(r)=sqrt(r) H_nu^(1)(k r); outgoing convention exp(-i omega tau). For fixed inner R, the exact Dirichlet outgoing Green kernel of d²/dr²+k²-(nu²-1/4)/r² is
G_R(r,t)=(pi/(2i)) [J(r_<)-J(R)H(r_<)/H(R)] H(r_>).
The derivative jump is +1 by the Wronskian. For the scalar q=0 use J=r^(m+1/2), H=r^(1/2-m), prefactor -1/(2m). Nonzero H(R) on real k>0 follows from independent real Bessel solutions. At q=0 the outgoing condition is the decaying scalar, not a propagating massive wave.

Uniform kernel estimates for R>=1: tangent |G|+|partial_r G|<=C since omega>=1, bounded q0 and fixed orders. Scalar |G|<=C min(r,t), |partial_r G|<=C t. Proof for the free product J(r_<)H(r_>): split qr,qt into <=1 and >=1. Small-small bound is C sqrt(rt)(r_</r_>)^m<=C r_< for m>=1; mixed bound C sqrt(r_</q)(qr_<)^m<=C r_<; large-large bound C/q<=C r_<. The derivative bound follows from small-z derivative estimates and large-z oscillatory derivatives, giving C(q+1/r) times the same upper product estimate (not a ratio to J at its zeros). Reflection: sqrt(r) |H_m(qr)|/[sqrt(R)|H_m(qR)|]<=C for r>=R by two-sided small/large bounds on |H_m| and compact intermediate z; its differentiated version is bounded by C(q+1/r). Multiply by the free product at R,t bounded by C R. Same estimates hold directly for the power kernel. Thus all bounds are uniform down to q=0; derivative at the diagonal is taken one-sided and does not affect the continuum integrals.

Prescribe arbitrary finite y(R), and finite incident tangent Hankel amplitudes, no incident scalar. The vacuum solution y0 is formed by adding incoming tangents to outgoing H normalized at R and subtracting their boundary values. For fixed R it and its derivative are uniformly bounded in q, including scalar H/H(R) limit (R/r)^(m-1/2). On bounded C^1 vectors with norm max_i sup_r max(|y_i|,|y_i'|), define
y = y0 + diag(G_R) integral against (P y'+L y).
The row estimates give operator norm <= C[R^-1+R^(1-N)+R^(2-s)] (omit last term native). For all sufficiently large R this is <1, with constants independent of q. Banach fixed point yields unique solution in this outgoing Green class, uniform |g|+|j|+|h|=O(r^-1/2) and |u_x|=O(r^1/2) for the prescribed bounded interface data. The integral differentiated once is continuous because the kernel itself is continuous on the diagonal; a second derivative returns the source using its jump. Outgoing asymptotics for fixed positive q follow by splitting the integral at r and taking the convergent Bessel moments; remaining integrals and derivative remainders vanish in y coordinates (sources integrable). No uniform lower bound on q assumed. Threshold scalar is decaying. Compact-r C^1 continuity at q=0 follows by pointwise kernel limits, integrable majorants above, and uniform geometric convergence of the Neumann series; no uniform-in-r continuity of oscillations asserted.

This pays PG127's exterior scattering envelope for fixed bounded interface data, conditionally on the stated background. For m<=N and native coefficients, PG127 then supplies a uniformly integrable derivative-removed moment with tail O(Rcut^(m-N-1/2)). Combined with compact convergence it gives continuity of the normalized scalar outgoing moment across q=0 for fixed interface/incident data continuous in q. For the pinned moment also require s>m+3/2. Interior matching could still create a threshold pole or unbounded boundary value; the exterior theorem does not prevent that. Nor does it prove existence of the infinite background. No proof of convergence for PG126's finite stationary backgrounds or traction-jump matching.

Falsifiable physical prediction: in the prescribed-boundary exterior experiment, hold winding texture, radius R and tangent incoming flux fixed, use a scalar-zero Dirichlet value at R, measure outgoing scalar complex amplitude versus physical detuning omega_phys-c/ell. If the threshold moment is nonzero, conversion flux scales as q^(2m), here fourth power of q (quadratic frequency detuning), with a continuous normalized amplitude, not just a finite-box approximation. Compare power and log-modulated random backgrounds with same f(R), and vacuum. This is a driven analog with selected material, not autonomous arithmetic spectrum; all controls reproduce the same structural mechanism. R and q dimensionless; physical gap c/ell. No lab measurements.

## Executed finite exterior certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. One native nonlinear stationary BVP (5548 nodes, outer wall 128); same native action as PG126, N=3,m=2,lambda=.7. R=12, integration cutoff 64; q=0,1e-5,.005,.05,.2; dr=.2,.1. Native, power, seeded log-modulated power and vacuum. 40 discrete fixed-point solutions with incident tangent order 5 amplitude one and zero boundary values for all y at R. Discretization truncates the *normalized ODE source* at 64 and matches y,y' to vacuum, not physical traction at a discontinuous material interface. It is an exterior test, not an interior scattering solution. Coefficient derivatives by centered finite differences step .001; matrix entries by polarization, hence cancellation roundoff in vacuum. Trapezoidal integration with average one-sided derivative at diagonal. All programmed assertions passed; the maximum discrete absolute row-sum bound was .5745090552223052, all nonvacuum solves converged in seven iterations, final iteration discrepancy <=2.90e-12. Not an interval bound or a continuum certification. At finest grid native q=0 A=1.120259433384718+.35980315274500385 i; q=1e-5 C_out/q^m=-.28258873577863863+.8798497044902777 i. These agree after multiplying the latter by -i*4/pi (small-z Hankel constant), to displayed precision; the two raw amplitudes must not be compared without this factor. Power q=0 A=1.1207305530447709+.3595490432774901 i; random A=1.068719557679515+.3474451049664546 i. Native coarse-to-fine threshold absolute change .0039569361; random .0039721184. Vacuum absolute amplitudes <=~1e-12. Finite quadrature and finite-difference errors not enclosed; no independent replay, fresh CI, infinite-background certification or laboratory validation.

Executed replay (same algorithm and inputs; formatting compacted, no separate execution of this reformatted text):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,jv,jvp,hankel1,h1vp,hankel2,h2vp
N=3;m=2;lam=.7
O=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
x=np.linspace(-9,np.log(128),1000)
def fun(x,y):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
 return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
sol=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=30000);assert sol.success
print('nodes',len(sol.x))
R=12.;A0,B0=np.random.default_rng(128).uniform(-.25,.25,2);f0=sol.sol(np.log(R))[0]
def matrices(r,kind):
 f,v,a,b=sol.sol(np.log(r));r2=r*r
 if kind=='vacuum':f=v=a=b=np.zeros_like(r);ratio=-N+0*r
 elif kind!='native':
  t=np.log(r/R);mod=0*t if kind=='power' else A0*np.sin(t)+B0*(np.cos(2*t)-1);mp=0*t if kind=='power' else A0*np.cos(t)-2*B0*np.sin(2*t)
  f=f0*np.exp(-N*t+mod);v=f*(-N+mp);a=b=0*r;ratio=v*np.cos(f)/np.sin(f)
 else:ratio=v*np.cos(f)/np.sin(f)
 s=np.sin(f);c=np.cos(f);e=np.exp(-2*a)
 def form(Y):
  g,j,h,gx,jx,hx=Y;d=jx-ratio*j;z=N*s*gx+m*v*j
  return e*(gx*gx+m*m*g*g+d*d+m*m*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))+hx*hx+(m*m+r2)*h*h+lam/r2*(z*z+2*N*v*m*s*(gx*j+g*d)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
 I=np.eye(6);Q=np.zeros((len(r),6,6));di=[form(i) for i in I]
 for i in range(6):
  Q[:,i,i]=di[i]
  for j in range(i):Q[:,i,j]=Q[:,j,i]=(form(I[i]+I[j])-di[i]-di[j])/2
 A=Q[:,3:,3:];B=Q[:,3:,:3];C=Q[:,:3,:3];W=np.zeros_like(A);W[:,0,0]=e+lam*N*N*s*s/r2;W[:,1,1]=e+lam*v*v/r2;W[:,2,2]=1
 D=(B-A/2)/r[:,None,None];E=(C-(B+B.transpose(0,2,1))/2+A/4)/r2[:,None,None]
 return A,D,E,W
def coeff(r,kind,q):
 A,D,E,W=matrices(r,kind);d=1e-3
 Ap,Dp,_,_=matrices(r+d,kind);Am,Dm,_,_=matrices(r-d,kind)
 P=np.linalg.solve(A,D.transpose(0,2,1)-D-(Ap-Am)/(2*d));Q=np.linalg.solve(A,E-(1+q*q)*W-(Dp-Dm)/(2*d))
 P=O.T@P@O;Q=O.T@Q@O
 Q-=np.array([np.diag((np.array([(N+m)**2,(N-m)**2,m*m])-.25)/t**2-np.array([1+q*q,1+q*q,q*q])) for t in r]);return P,Q
def kernel(r,n,k):
 if k==0:
  J=r**(n+.5);Jp=(n+.5)*J/r;H=r**(.5-n);Hp=(.5-n)*H/r;fac=-1/(2*n)
 else:
  z=k*r;J=np.sqrt(r)*jv(n,z);Jp=J/(2*r)+np.sqrt(r)*k*jvp(n,z);H=np.sqrt(r)*hankel1(n,z);Hp=H/(2*r)+np.sqrt(r)*k*h1vp(n,z);fac=np.pi/(2j)
 L=J-J[0]/H[0]*H;Lp=Jp-J[0]/H[0]*Hp
 i=np.arange(len(r));mask=i[:,None]<i[None,:];eq=i[:,None]==i[None,:]
 G=fac*np.where(mask,L[:,None]*H[None,:],H[:,None]*L[None,:]);Gp=fac*np.where(mask,Lp[:,None]*H[None,:],Hp[:,None]*L[None,:]);Gp[eq]=fac*(Lp*H+Hp*L)/2
 assert np.max(abs(G[0]))<1e-9
 return G,Gp,H,Hp
def run(r,kind,q):
 P,Q=coeff(r,kind,q);w=np.ones(len(r))*(r[1]-r[0]);w[[0,-1]]*=.5
 kk=[np.sqrt(1+q*q)]*2+[q];ns=[N+m,abs(N-m),m]
 K=[kernel(r,n,k) for n,k in zip(ns,kk)];G=np.stack([a[0]*w for a in K]);Gp=np.stack([a[1]*w for a in K]);y=np.zeros((3,len(r)),complex);yp=y.copy();k=kk[0];n=ns[0];H,Hp=K[0][2:];F=np.sqrt(r)*hankel2(n,k*r);Fp=F/(2*r)+np.sqrt(r)*k*h2vp(n,k*r);y[0]=F-F[0]/H[0]*H;yp[0]=Fp-F[0]/H[0]*Hp
 f=y.copy();fp=yp.copy();s=np.sum(abs(P)+abs(Q),axis=2).T
 bound=max(np.max(np.einsum('ijk,ik->ij',abs(G),s)),np.max(np.einsum('ijk,ik->ij',abs(Gp),s)))
 for it in range(100):
  src=(np.einsum('nij,jn->ni',P,yp)+np.einsum('nij,jn->ni',Q,y)).T
  Y=f+np.einsum('ijk,ik->ij',G,src);Yp=fp+np.einsum('ijk,ik->ij',Gp,src)
  er=max(np.max(abs(Y-y)),np.max(abs(Yp-yp)));y,yp=Y,Yp
  if er<1e-11:break
 assert er<1e-9,(kind,q,bound,er)
 amp=y[2,-1]*r[-1]**(m-.5) if q==0 else y[2,-1]/K[2][2][-1]/q**m
 if kind=='vacuum':assert abs(amp)<1e-9
 return bound,it+1,er,amp,y,yp
maxbound=0.;count=0
for kind in ['native','power','random','vacuum']:
 for q in [0.,1e-5,.005,.05,.2]:
  for dr in [.2,.1]:
   r=np.linspace(R,64,round((64-R)/dr)+1);b,it,e,amp,y,yp=run(r,kind,q);count+=1;maxbound=max(maxbound,b)
   if dr==.2:old=amp
   else:print(kind,q,'bound',b,'iter',it,'err',e,'amp',amp,'ref',abs(amp-old))
print('maxbound',maxbound,'count',count)
~~~

RESUME HERE: next derive actual interior-to-exterior threshold invertibility or a physically diagnostic threshold trapped mode condition, using conserved flux to eliminate massless outgoing amplitudes for homogeneous threshold solutions. Distinguish absence of such amplitudes from absence of an embedded scalar bound state. Manager audit requested for Green derivative bounds, native coefficient asymptotics and normalized threshold continuity. Previous research unchanged; no broad falsification or fundamental physical discovery.
