# P-G145 — Trace-dependent dynamic exterior majorants
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conditional inequalities and local finite test. P1/G1 OPEN. Manager handoff; no notification.
 
Preflight: root AGENTS read, leading state/log/protocol/continuity, PRIME_GEOMETRY opening, BOARD tail M145. Exact PG144 f176ea9a6f7b64db94bc1bf878ffbcc4d3f916d7 and PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b recovered. PG144 supplies actual infinite exterior envelopes conditional on membership in PG134 class; PG131 supplies canonical action and conditional dark-line theorem, not certified core matching. Previous CI PASS 8ff35a0, run 47898059077 at 19:25:45Z, predates this work. Historical conversations, full claim ledgers and unrelated archives not exhaustively recovered. Separate redirected lane, no protected changes or peer-file edits.

## Explicit dynamic bound, conditional on PG144

Use native constant screening, N=3, m=2, R=32 screening lengths, p=8, q=R/r, x=log r, lambda as in PG144. Let background a,f, v=f_x, b=a_x, z=v/sin(f)+N, w=z-N. PG144 returns exact trace-dependent bounds A,B,Z such that |a|<=A q^p, |b|<=B q^p, |z|<=Z q^p. Use only exact traces and its infinite exterior membership hypothesis for the theorem. Put
 E=exp(2A), S=2u0 exp(Z/p), W=N+Z, V=W S, k=lambda/R²,
 H=k N² S² E, G=2W B+2H W(1+W), Zx=(2N+Z)Z+G, Vx=Zx S+W V.
Then |sin f|<=S q^N, |v|<=V q^N, |z_x|<=Zx q^p, |v_x|<=Vx q^N. This follows from PG144 exact z equation and v=w sin f. Also |cos f-1|<=S² q^(2N)/2, |ratio+N|<=(Z+N S²/2)q^(2N), |ratio_x|<=(Zx+W S V)q^(2N) where ratio=w cos f. The estimates use |sin f_x|<=|v| (derivative of sin f), |(cos f)_x|<=S V q^(2N).

Write the threshold canonical action of PG131 as u_x^T A_mat u_x+2u_x^T B_mat u+u^T C_mat u. Define D=A_mat^-1(A_mat,x+B_mat-B_mat^T), Ctilde=C_mat+r² A_mat diag(1,1,0), Hvac=[[m²+N²,2Nm,0],[2Nm,m²+N²,0],[0,0,m²]]. For y=sqrt(r)u, exact normalized equation
 y''=[-diag(1,1,0)+(Hvac-I/4)/r²]y - (D/r)y' + (F/r²)y,
 F=A_mat^-1(Ctilde-B_mat,x)-Hvac+D/2.
Primes here radial derivatives. Derivation: canonical EL is A_mat u_xx+(A_mat,x+B_mat-B_mat^T)u_x+(B_mat,x-C_mat)u=0; u_x=r^-1/2(ry'-y/2), u_xx=r^-1/2(r²y''+y/4). In Ctilde the -lambda N² sin² f term in C00 cancels exactly against the extra kinetic term times r². Do not perform this cancellation numerically at huge r. A_mat^-1 has diagonal tangent entries <=E, scalar 1.

For block induced infinity norms with t=two tangents, h=scalar, bounds for D are Ptt q^p,Pth q^N,Pht q^N, Phh=0. Bounds for F are Ltt q^(2N), Lth q^N,Lht q^N,Lhh q^(2N). Explicit constants:
 Ax=2EB+k N²(2S²+2SV)
 B00x=2k N²(2VS+S² V²+Vx S+V²)
 B01x=2k Nm(2VS+Vx S+V²)
 B11x=E(2BW+Zx+W S V)
 B02x=2E(2BV+Vx)
 Ptt=E(Ax+k Nm V S), Pth=2E² V, Pht=2E V.
 C00=2E N² S²+k N² V²+k N² S²(m²+N²)
 C11=E(W+N)(Z+N S²/2)+lambda V²+k m² V²
 C01=E Nm S²+k(N V m S W+2Nm V²)
 Ltt=E max(C00+C01+2Nm k N² S²+B00x+B01x, C11+C01+B01x/2+B11x)+Ptt/2
 Lth=E(max(2E N² S,2E Nm S)+B02x)+Pth/2
 Lht=2E(N²+Nm)S+Pht/2
 Lhh=2E(V²+N² S²).
Proof: Ax bounds both tangent diagonal derivatives; the offdiagonal skew B01-B10=k(r)Nm v sin f. B entries are PG131, their differentiated product bounds are shown above, using q<=1. C constants bound Ctilde-A_mat Hvac, diagonal and common offdiagonal; first row needs the additional 2Nm k N² S² because A00=e+k(r)N² sin² f. C00 uses |cos(2f)-1|<=2 sin² f. B_x scalar row is exactly zero. Scalar potential remains 2e(v²+N² sin² f), no artificial pin included. Thus row sums yield the stated bounds. This is an exact conditional full exterior coefficient enclosure, not a sample-fit.

## Explicit Volterra contraction at R32

Rotate tangent by orthogonal 45-degree matrix into vacuum orders |N-m|,N+m. Multiplying tangent blocks on both sides costs at most 2 in infinity norm; mixed one-side also bounded by 2. Scalar unchanged. For a vacuum tangent kernel K(r,t), t>=r, use terminal data K(t,t)=0, K_r(t,t)=-1. The equation K_rr+K=(nu²-1/4)/r² K and Euclidean two-component oscillator energy inequality give max(|K|,|K_r|)<=exp((nu²-1/4)/R), since nu=1,5. This follows by variation of constants around the norm-preserving free oscillator and Gronwall backward. Set K0=exp(((N+m)²-1/4)/R). Scalar kernel at threshold uses aexp=m-1/2=1.5, |K|<=r^-aexp t^(aexp+1)/(2m); derivative bounded by (2aexp+1) r^(-aexp-1)t^(aexp+1)/(2m), hence no larger than the same bound for r>=2m. For each block use weighted norm sup r^aexp max(|y|_inf,|y'|_inf). Integrating the explicit coefficients gives the nonnegative contraction matrix Q:
 Qtt=2K0[Ptt/(aexp+p)+Ltt/(R(aexp+2N+1))]
 Qth=2K0[Pth/(aexp+N)+Lth/(R(aexp+N+1))]
 Qht=2/(2m)[Pht R/(N-1)+Lht/N]
 Qhh=Lhh/(2m*2N).
For example the scalar mixed derivative integral is integral_R^infty q^N dt=R/(N-1); other entries follow direct power integrals. If rho(Q)<1 choose a positive block weight vector (I-Q)^-1 1, then induced weighted norm <1. The unique PG131 backward dark solution normalized by scalar seed r^-aexp therefore exists with explicit conditional constants already at R32. Its two-component weighted norm is bounded by (I-Q)^-1 (0,1)^T since R>aexp. This establishes neither nontrapping at the core nor the exact stationary trace of an infinite-core solution.

Physical prediction: with calibrated screening length and independently measured stationary trace at R, this gives a conservative absolute envelope for a scalar-seeded threshold dark displacement in the exterior. Tangent/scalar mixing depends on boundary amplitude, winding, stiffness and screening, not on prime-log phases. Generic trace controls obey the same estimates. No claim of arithmetic specificity.

## Local execution (container Python, NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

Three nonlinear exterior BVPs on r=32..128, 401 coefficient evaluations each, using the PG144 scaled equations and independent complex-step differentiation of the PG131 canonical matrices along the exact stationary ODE vector field. All assertions passed, exit 0. Controls are power-scaled and randomized boundary traces, NOT varying spatial material screening. Each line lists u,a0,lambda; mesh nodes; spectral radius of Q; max sampled weighted D and F block matrices. Ordinary floating-point computations, not outward-rounded interval bounds.
 native .00154,1.7e-7,.7: 713; rho .0585426436101736; D [[2.943822532e-6,.0184799988439],[.0184799988438,0]]; F [[.000287948286722,.0369599976878],[.101639993577,.000341510358860]].
 power .001,7.03125e-8,1: 719; rho .0380014392036570; D [[1.260568100e-6,.0119999997131],[.0119999997131,0]]; F [[.000132565819507,.0239999994262],[.0659999984043,.000143999994184]].
 random seeded 145 (code below): 744; rho .0562176238353727; D [[2.698341317e-6,.0177477906616],[.0177477906616,0]]; F [[.000266472756486,.0354955813233],[.0976128485816,.000314984074447]].
 Native Q=[[.0000980112104561,.0207587121424],[.164782458640,.0000142298863096]]. Native P=[[.000155512394490,.0184803077637],[.0184802949061,0]], L=[[.00169799974610,.120128966120],[.101640596351,.000341517271430]]. All sampled weighted coefficients below analytic majorants (comparison tolerance 1e-14 D,1e-10 F). Controls similarly passed. The tests used finite BVP walls with asymptotically informed BC, selected parameters and random seed. No interval certificate, independent replay, empirical data or arithmetic modes. No new fundamental discovery. 

## Reproduction (local executed operations, compacted using exact previous PG144 helper)
Use PG144 bounds(u,a0,lam) unchanged (returns A,B,Z,Sx) and its exterior BVP fun/bc, with cases below and L=128 only. Replace the final loop measurement by the following. Formulas are identical to executed /tmp/pg145.py; reformatted assembly has not separately been run.
~~~python
import numpy as np
R=32.; N=3; m=2; p=8; aexp=m-.5
def dyn(u,a0,lam):
 A,B,Z,_=bounds(u,a0,lam)
 E=np.exp(2*A); S=2*u*np.exp(Z/p); W=N+Z; V=W*S; k=lam/R**2
 H=k*N*N*S*S*E; G=2*W*B+2*H*W*(1+W); Zx=(2*N+Z)*Z+G; Vx=Zx*S+W*V
 Ax=2*E*B+k*N*N*(2*S*S+2*S*V)
 B00x=2*k*N*N*(2*V*S+S*V*V*S+Vx*S+V*V)
 B01x=2*k*N*m*(2*V*S+Vx*S+V*V); B11x=E*(2*B*W+Zx+W*S*V); B02x=2*E*(2*B*V+Vx)
 Ptt=E*(Ax+k*N*m*V*S); Pth=2*E*E*V; Pht=2*E*V
 C00=2*E*N*N*S*S+k*N*N*V*V+k*N*N*S*S*(m*m+N*N)
 C11=E*(W+N)*(Z+N*S*S/2)+lam*V*V+k*m*m*V*V
 C01=E*N*m*S*S+k*(N*V*m*S*W+2*N*m*V*V)
 Ltt=E*max(C00+C01+2*N*m*k*N*N*S*S+B00x+B01x,C11+C01+B01x/2+B11x)+Ptt/2
 Lth=E*(max(2*E*N*N*S,2*E*N*m*S)+B02x)+Pth/2
 Lht=2*E*(N*N+N*m)*S+Pht/2; Lhh=2*E*(V*V+N*N*S*S)
 P=np.array([[Ptt,Pth],[Pht,0.]]); L=np.array([[Ltt,Lth],[Lht,Lhh]])
 K=np.exp(((N+m)**2-.25)/R)
 Q=np.array([[2*K*(Ptt/(aexp+p)+Ltt/(R*(aexp+7))),2*K*(Pth/(aexp+N)+Lth/(R*(aexp+N+1)))],[2/(2*m)*(Pht*R/(N-1)+Lht/N),Lhh/(2*m*2*N)]])
 assert max(abs(np.linalg.eigvals(Q)))<1
 return P,L,Q
def core(x,Y,lam):
 f,v,a,b=Y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
 return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
def mats(x,Y,lam):
 f,v,a,b=Y;r2=np.exp(2*x);s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);ratio=v*c/s;k=lam/r2
 A=np.array([e+k*N*N*s*s,e,1.+0*x]);B=np.zeros((3,3),dtype=np.result_type(x,Y))
 B[0,0]=2*k*c*N*N*v*s;B[0,1]=2*k*N*v*m*s;B[1,0]=k*N*v*m*s;B[1,1]=-e*ratio;B[0,2]=-2*e*v
 C=np.zeros_like(B); C[0,0]=e*(m*m+N*N*np.cos(2*f))+k*np.cos(2*f)*N*N*v*v;C[1,1]=e*(ratio*ratio+m*m)-lam*v*v+k*m*m*v*v
 C[0,1]=2*e*N*c*m+k*(-N*v*m*s*ratio+2*c*N*m*v*v);C[0,2]=-2*e*N*N*s*c;C[1,2]=-2*e*N*s*m;C[2,2]=m*m+2*e*(v*v+N*N*s*s)
 return A,B,C+np.triu(C,1).T
Hvac=np.array([[m*m+N*N,2*N*m,0],[2*N*m,m*m+N*N,0],[0,0,m*m]])
def measured(x,Y,lam):
 A,B,C=mats(x,Y,lam)
 Ax,Bx,_=mats(x+1e-25j,Y+1e-25j*core(x,Y,lam),lam)
 Ax=Ax.imag/1e-25;Bx=Bx.imag/1e-25
 D=(np.diag(Ax)+B-B.T)/A[:,None];F=(C-Bx)/A[:,None]-Hvac+D/2
 def block(M):return np.array([[np.linalg.norm(M[:2,:2],np.inf),np.linalg.norm(M[:2,2:],np.inf)],[np.linalg.norm(M[2:,:2],np.inf),abs(M[2,2])]])
 return block(D),block(F)
rng=np.random.default_rng(145)
cases=[('native',.7,.00154,1.7e-7),('power-trace',1.,.001,8*N*N*.001**2/R**2),('random-trace',.7,.00154*rng.uniform(.6,1.2),1.7e-7*rng.uniform(.6,1.2))]
# for each name,lam,u,a0 use PG144 exterior fun/bc and solve_bvp with L=128,500 starting nodes,tol=1e-6,max_nodes=30000. Assert sol.success.
def inspect(sol,u,a0,lam):
 P,L,Q=dyn(u,a0,lam);d0=u*u/R**2;mp=np.zeros((2,2));ml=mp.copy()
 for x in np.linspace(0,np.log(128/R),401):
  y,z0,a,b=sol.sol(x);q=np.exp(-x);d=d0*q**p;f=2*np.arctan(u*q**N*np.exp(y))
  Y=np.array([f,(d*z0-N)*np.sin(f),d*a,d*b]);pp,ff=measured(x+np.log(R),Y,lam)
  mp=np.maximum(mp,pp/np.array([[q**p,q**N],[q**N,1.]]))
  ml=np.maximum(ml,ff/np.array([[q**(2*N),q**N],[q**N,q**(2*N)]]))
 assert np.all(mp<=P+1e-14) and np.all(ml<=L+1e-10)
 print(len(sol.x),P,L,Q,max(abs(np.linalg.eigvals(Q))),mp,ml)
~~~

RESUME HERE: independently audit the cancellation in Ctilde and block Green integrals. Use the explicit Q and PG143 asymptotic seed to bound tail truncation at an actual matching radius, then certify the core trace and propagation using validated error rather than finite point samples. No claim of universal law; do not repeat radius sweeps. Manager should evaluate whether to retire this generic model as arithmetic generator, regardless of its remaining conventional scattering certificate. No schedule changes.
